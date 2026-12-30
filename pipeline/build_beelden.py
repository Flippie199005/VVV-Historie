"""Beeldendatabank bouwen.

Bron (de database):  beelden/catalogus.json   – één record per beeld, met koppelingen
Uitvoer:             site/beelden.json        – beelden + opzoek-indexen per persoon/wedstrijd/seizoen/club
                     site/media.json          – oud formaat (één hoofdbeeld per onderwerp) voor de huidige index.html

Controleert als een database: unieke ID's, bestaande bestanden, en elke koppeling moet naar
een bestaande persoon, wedstrijd, seizoen of club wijzen. Bij een fout stopt het script.
Draaien vanuit pipeline/:  python3 build_beelden.py
"""
import json, os, re, sys, collections
import wedstrijd_ids as _wid

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', 'site')
CAT = os.path.join(HERE, 'beelden', 'catalogus.json')
OPSLAG = os.path.join(HERE, 'beelden', 'opslag.json')
CLUBLOGOS = os.path.join(HERE, 'clublogos.json')
NIET_PUBLICEREN = {'sha256', 'aangeleverd_als', 'origineel', 'status', 'opslag', 'aanlevering', 'fragment_uit', 'vervangen', 'draai', 'uitsnede', 'alleen_prive'}
# status: 'te_beschrijven' = net uit de inbox, niet gecontroleerd, niet publiceren;
#         'wacht_op_rechten' = beschreven en gecontroleerd, maar de rechten zijn nog niet geregeld: wel
#         alle controles, niet publiceren (zie docs/BEELDEN.md, Rechten en bronvermelding);
#         'afgewezen' = hoort niet in de beeldbank (geen VVV, of dubbel: `dubbel_van`); met `reden`. Blijft in de
#         catalogus zodat de inbox hetzelfde bestand herkent en niet opnieuw opneemt; nooit gepubliceerd;
#         'offline' = beschreven en eerder gepubliceerd, maar voorlopig van de site gehaald (bijv. profielfoto's van de oude
#         historiesite, besluit Dave 24-12-2026); wel alle controles, niet publiceren; bestand blijft op R2 (met
#         `alleen_prive: true` alleen in de privébucket, zie pipeline/r2_prive.py)
STATUSSEN = {'te_beschrijven', 'wacht_op_rechten', 'afgewezen', 'offline'}
PRIVENAAM = re.compile(r'\bDave\b', re.I)
# vaste rijnamen in koppelingen[].positie "<rij>, <n>e van links" (docs/BEELDEN.md, Personen op teamfoto's)
HOUDING, PLEK = r'(?:staand|zittend|gehurkt|geknield|liggend)', r'(?:achter|midden|voor|\d+e rij van achteren|voorste rij)'
RIJNAAM = re.compile(rf'{HOUDING}|{PLEK}|{HOUDING}, {PLEK}')
POSITIE_RIJ = re.compile(r'^(?:(.+), )?\d+e van links$')   # geen persoonlijke naam in bron of bijschrift (AFSPRAKEN, Bronvermelding)

SOORTEN = {'portret', 'teamfoto', 'wedstrijdfoto', 'poster', 'logo', 'krantenknipsel',
           'document', 'programmaboekje', 'stadion', 'video', 'audio', 'overig'}
TYPES = ('persoon', 'wedstrijd', 'seizoen', 'club')   # vaste volgorde: uitvoer moet reproduceerbaar zijn


def wedstrijd_ids(matches):
    """Vaste wedstrijd-ID's: het veld `wid` uit data.json (zie wedstrijd_ids.py en docs/DATAMODEL.md)."""
    return _wid.ids_van(matches)


def main():
    data = json.load(open(os.path.join(SITE, 'data.json'), encoding='utf-8'))
    cat = json.load(open(CAT, encoding='utf-8'))
    opslag = json.load(open(OPSLAG, encoding='utf-8')) if os.path.exists(OPSLAG) else {}
    r2_url = (opslag.get('web_basis_url') or '').rstrip('/')
    personen = {}
    for p in data['players']: personen[p['id']] = p['n']
    for s in data['staff']: personen.setdefault(s['id'], s['n'])
    wids = wedstrijd_ids(data['matches'])
    wset = set(wids)
    seizoenen = set(data['levels']) | set(data['squads']['s']) | set(data['tables'])
    clubs = set(data['clubs']) | {m['o'] for m in data['matches']} | {'VVV-Venlo'}

    errors = []
    cl = json.load(open(CLUBLOGOS, encoding='utf-8')) if os.path.exists(CLUBLOGOS) else {'clubs': {}}
    # logo onder een oude clubnaam (data.json clubaliassen, bijv. samengevoegde clubs, besluit Dave 30-12-2026): hoort bij de club
    # onder de vaste naam; heeft die al logo's, dan gelden die (chat C, 30-12-2026; opruimen in clublogos.json: chat E)
    _al = data.get('clubaliassen') or {}
    for _oud in [c for c in cl['clubs'] if c not in clubs and _al.get(c) in clubs]:
        _l = cl['clubs'].pop(_oud)
        cl['clubs'].setdefault(_al[_oud], _l)
    ids = set(); files = set()
    index = {t: collections.defaultdict(list) for t in TYPES}
    hoofd = {t: {} for t in TYPES}
    clublogo = {}   # club -> [{beeld, van, tot}] logo's per periode
    publiek = []
    te_doen = wacht = afgewezen = offline = 0
    for b in cat['beelden']:
        bid = b.get('id', '?')
        if not re.fullmatch(r'b\d{4,}', bid): errors.append(f'{bid}: id moet b0001-vorm hebben')
        if bid in ids: errors.append(f'{bid}: dubbele id')
        ids.add(bid)
        if b.get('soort') == 'logo' and not any(k.get('id') == 'VVV-Venlo' for k in b.get('koppelingen', [])):
            errors.append(f'{bid}: logo van een tegenstander hoort in pipeline/clublogos.json, niet in de beeldbank')
        if b.get('draai') not in (None, 0, 90, 180, 270): errors.append(f"{bid}: draai moet 90, 180 of 270 zijn (graden met de klok mee)")
        if b.get('uitsnede') is not None:
            _u = b['uitsnede']
            try: assert 0 <= float(_u['x']) < 1 and 0 <= float(_u['y']) < 1 and float(_u['b']) >= 0.02 and float(_u['h']) >= 0.02 and float(_u['x']) + float(_u['b']) <= 1.0001 and float(_u['y']) + float(_u['h']) <= 1.0001
            except Exception: errors.append(f"{bid}: uitsnede moet {{x, y, b, h}} zijn (fracties tussen 0 en 1, binnen het beeld)")
        st = b.get('status')
        if st and st not in STATUSSEN: errors.append(f'{bid}: onbekende status {st}')
        if b.get('alleen_prive') and st != 'offline': errors.append(f'{bid}: alleen_prive kan alleen bij status offline (de bestanden staan niet meer in de publieke bucket)')
        if st == 'te_beschrijven':
            te_doen += 1; continue          # nog niet beschreven: niet controleren, niet publiceren
        if st == 'afgewezen':
            afgewezen += 1
            if not b.get('reden'): errors.append(f'{bid}: afgewezen zonder reden')
            dv = b.get('dubbel_van')
            if dv and dv not in {x.get('id') for x in cat['beelden'] if x.get('status') != 'afgewezen'}:
                errors.append(f'{bid}: dubbel_van {dv} bestaat niet of is zelf afgewezen')
            continue
        if st == 'wacht_op_rechten': wacht += 1
        elif st == 'offline': offline += 1
        else: publiek.append(b)
        # namen van gekoppelde personen tellen niet (speler Dave Joosten is geen persoonlijke naam)
        eigen = [personen[k['id']] for k in b.get('koppelingen', []) if k.get('type') == 'persoon' and k.get('id') in personen]
        for veld in ('bron', 'bijschrift'):
            tekst = b.get(veld) or ''
            for n in eigen: tekst = tekst.replace(n, '')
            if PRIVENAAM.search(tekst): errors.append(f'{bid}: persoonlijke naam in {veld} (zie AFSPRAKEN, Bronvermelding)')
        r2 = b.get('opslag') == 'r2'
        if r2 and not r2_url: errors.append(f'{bid}: staat op R2 maar web_basis_url in opslag.json is leeg')
        if b.get('soort') not in SOORTEN: errors.append(f"{bid}: onbekende soort {b.get('soort')}")
        if b.get('soort') in ('video', 'audio'):
            if not b.get('url') and not b.get('bestand'): errors.append(f"{bid}: {b['soort']} zonder url of bestand")
            fr = b.get('fragment')
            if fr is not None:
                v_, t_ = fr.get('van'), fr.get('tot')
                if not isinstance(v_, (int, float)) or v_ < 0 or (t_ is not None and (not isinstance(t_, (int, float)) or t_ <= v_)):
                    errors.append(f'{bid}: fragment {fr} ongeldig (van/tot in seconden, tot > van)')
                elif t_ and b.get('formaat', {}).get('duur_s') and t_ > b['formaat']['duur_s'] + 1:
                    errors.append(f"{bid}: fragment eindigt na de video ({b['formaat']['duur_s']} s)")
        elif b.get('fragment'):
            errors.append(f'{bid}: fragment alleen bij video of audio')
        else:
            for k in ('bestand', 'thumb'):
                f = b.get(k)
                if k == 'bestand' and not f: errors.append(f'{bid}: geen bestand')
                if f and not r2 and not os.path.exists(os.path.join(SITE, f)): errors.append(f'{bid}: bestand {f} bestaat niet')
            if b.get('bestand') in files: errors.append(f"{bid}: bestand {b['bestand']} staat al in een ander record")
            files.add(b.get('bestand'))
        if not b.get('bron'): errors.append(f'{bid}: bron ontbreekt')
        if not b.get('koppelingen'): errors.append(f'{bid}: geen koppelingen')
        for k in b.get('koppelingen', []):
            t, i = k.get('type'), k.get('id')
            ok = (t == 'persoon' and i in personen) or (t == 'wedstrijd' and i in wset) or \
                 (t == 'seizoen' and i in seizoenen) or (t == 'club' and i in clubs)
            if not ok:
                errors.append(f'{bid}: koppeling {t}:{i} bestaat niet'); continue
            m_ = POSITIE_RIJ.match(k.get('positie') or '')
            if m_ and m_.group(1) and not RIJNAAM.fullmatch(m_.group(1)):
                errors.append(f"{bid}: positie {k['positie']!r} heeft geen vaste rijnaam (zie docs/BEELDEN.md)")
            if st: continue                 # wacht op rechten: wel controleren, niet in de index
            index[t][i].append(bid)
            if k.get('rol') == 'clublogo':
                # logo van een club (ook VVV-Venlo) voor een reeks seizoenen: van/tot = 'JJJJ-JJJJ'
                van, tot = k.get('van'), k.get('tot')
                if t != 'club': errors.append(f'{bid}: rol clublogo hoort bij type club')
                elif not van or not re.fullmatch(r'\d{4}-\d{4}', van) or (tot and not re.fullmatch(r'\d{4}-\d{4}', tot)):
                    errors.append(f'{bid}: clublogo {i} heeft van/tot nodig als seizoen JJJJ-JJJJ (tot mag leeg = tot nu)')
                else:
                    clublogo.setdefault(i, []).append({'beeld': bid, 'bestand': b.get('bestand'), 'van': van, 'tot': tot, '_r2': b.get('opslag') == 'r2'})
            if k.get('hoofd'):
                if i in hoofd[t]: errors.append(f'{bid}: {t}:{i} heeft al hoofdbeeld {hoofd[t][i][0]}')
                hoofd[t][i] = (bid, k)
    # logo's van tegenstanders (sitebestanden)
    for club, lijst in cl['clubs'].items():
        if club not in clubs: errors.append(f'clublogos.json: club {club} komt niet voor in data.json')
        for e in lijst:
            if not os.path.exists(os.path.join(SITE, e['bestand'])): errors.append(f"clublogos.json: {e['bestand']} bestaat niet")
            # logo uit een andere bron (bijv. Wikimedia Commons): bron, licentie en auteur samen, voor de naamsvermelding
            if any(e.get(k) for k in ('bron', 'licentie', 'auteur')) and not all(e.get(k) for k in ('bron', 'licentie', 'auteur')):
                errors.append(f"clublogos.json: {e['bestand']} heeft bron, licentie en auteur nodig (alle drie)")
            if e.get('van') or e.get('tot'):
                clublogo.setdefault(club, []).append({'bestand': e['bestand'], 'van': e.get('van'), 'tot': e.get('tot')})
    for club, lijst in clublogo.items():
        lijst.sort(key=lambda x: x['van'] or '')
        for a_, b_ in zip(lijst, lijst[1:]):
            if not a_['tot'] or a_['tot'] >= b_['van']:
                errors.append(f"clublogo {club}: periodes van {a_.get('beeld') or a_['bestand']} en {b_.get('beeld') or b_['bestand']} overlappen")
    if errors:
        print('\n'.join('FOUT: ' + e for e in errors)); sys.exit(1)

    # Portret als hoofdbeeld (wens Dave 15-12-2026): heeft een persoon geen hoofdbeeld met `hoofd: true`, dan wordt
    # zijn mooiste portret het hoofdbeeld: een gepubliceerd beeld met soort `portret` waarop alleen hij gekoppeld is,
    # het grootste (breed x hoog) eerst. Een met de hand gekozen hoofdbeeld gaat altijd voor.
    auto_hoofd = 0
    kandidaat = {}
    for b in publiek:
        if b.get('soort') != 'portret' or not b.get('bestand'): continue
        ps = [k for k in b.get('koppelingen', []) if k.get('type') == 'persoon']
        if len(ps) != 1: continue
        f = b.get('formaat') or {}
        score = (f.get('breed', 0) * f.get('hoog', 0), b['id'])
        i = ps[0]['id']
        if i not in hoofd['persoon'] and (i not in kandidaat or score > kandidaat[i][0]):
            kandidaat[i] = (score, b['id'], ps[0])
    for i, (_, bid_, k) in kandidaat.items():
        hoofd['persoon'][i] = (bid_, k); auto_hoofd += 1

    def afspeel_url(x):
        """Kant-en-klaar adres om (een fragment van) een video af te spelen.
        YouTube -> embed-adres met start/end; eigen mp4 op R2 -> media fragment '#t=van,tot'."""
        fr = x.get('fragment') or {}
        v_, t_ = int(fr.get('van') or 0), fr.get('tot')
        m = re.search(r'(?:youtu\.be/|youtube\.com/(?:watch\?(?:.*&)?v=|embed/|shorts/|live/))([A-Za-z0-9_-]{11})', x.get('url') or '')
        if m:
            q = [f'start={v_}'] if v_ else []
            if t_: q.append(f'end={int(round(t_))}')
            return f'https://www.youtube-nocookie.com/embed/{m.group(1)}' + ('?' + '&'.join(q) if q else '')
        if fr and x.get('bestand', '').endswith('.mp4'):
            return x['bestand'] + f'#t={v_}' + (f',{t_:g}' if t_ else '')
        return None

    def url(b, k):
        v = b.get(k)
        if v and b.get('opslag') == 'r2': return f'{r2_url}/{v}'
        return v
    pub = []
    for b in publiek:
        x = {k: v for k, v in b.items() if k not in NIET_PUBLICEREN}
        for k in ('bestand', 'thumb'):
            if x.get(k): x[k] = url(b, k)
        bu = b.get('bron_url') or b.get('gav_url') or b.get('na_url') or (b.get('url') if b.get('soort') in ('video', 'audio') else None)
        if bu: x['bron_url'] = bu   # één veld voor 'bekijk het origineel bij de bron'
        afspeel = afspeel_url(x) if x.get('insluitbaar', True) else None   # insluitbaar: false = alleen op YouTube zelf
        if afspeel: x['afspeel_url'] = afspeel
        pub.append(x)
    B = {b['id']: b for b in pub}
    out = {'fmt': 1, 'beelden': pub,
           'index': {t: dict(sorted(v.items())) for t, v in index.items()},
           'hoofd': {t: {i: h[0] for i, h in v.items()} for t, v in hoofd.items()},
           }
    import publicatie; out = publicatie.publiceer(out, 'beelden.json')   # interne opmerkingen eruit (chat C, besluit Dave 29-12-2026)
    json.dump(out, open(os.path.join(SITE, 'beelden.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, separators=(',', ':'))

    # compatibel media.json (formaat dat de huidige index.html leest)
    def item(h):
        bid, k = h; b = B[bid]; it = {'src': b['bestand']}
        th = k.get('thumb', b.get('thumb'))
        if th: it['thumb'] = th
        cap = k.get('bijschrift', b.get('bijschrift'))
        if cap: it['caption'] = cap
        if b.get('bron'): it['bron'] = b['bron']
        if b.get('bron_url'): it['bron_url'] = b['bron_url']
        return it
    wd = dict(zip(wids, (m['d'] for m in data['matches'])))
    media = {'_uitleg': cat.get('_media_uitleg', ''),
             'clubs': {c: {'logo': B[h[0]]['bestand']} for c, h in hoofd['club'].items()}
                      | {c: {'logo': l[0]['bestand']} for c, l in cl['clubs'].items()
                         if any(not e.get('van') and not e.get('tot') for e in l)},
             'persons': {personen[p]: [item(b)] for p, b in hoofd['persoon'].items() if B[b[0]].get('bestand') and B[b[0]].get('soort') not in ('video', 'audio')},
             'matches': {wd[w]: [item(b)] for w, b in hoofd['wedstrijd'].items() if B[b[0]].get('bestand') and B[b[0]].get('soort') not in ('video', 'audio')},
             'seasons': {s: [item(b)] for s, b in hoofd['seizoen'].items() if B[b[0]].get('bestand') and B[b[0]].get('soort') not in ('video', 'audio')}}   # video's (zonder bestand) alleen in beelden.json
    # site/clublogos.json: per club het standaardlogo en eventuele periodes (VVV uit de beeldbank)
    logos = {}
    for c, h in hoofd['club'].items():
        logos.setdefault(c, {})['standaard'] = B[h[0]]['bestand']
    for c, l in cl['clubs'].items():
        std = [e['bestand'] for e in l if not e.get('van') and not e.get('tot')]
        if std: logos.setdefault(c, {})['standaard'] = std[0]
    for c, l in cl['clubs'].items():
        nv = {e['bestand']: {k: e[k] for k in ('bron', 'licentie', 'auteur')} for e in l if e.get('licentie')}
        if nv: logos.setdefault(c, {})['naamsvermelding'] = nv
    for c, l in clublogo.items():
        logos.setdefault(c, {})['periodes'] = [
            {k: (f"{r2_url}/{v}" if k == 'bestand' and e.get('_r2') else v) for k, v in e.items() if v and k != '_r2'} for e in l]
    json.dump(dict(sorted(logos.items())), open(os.path.join(SITE, 'clublogos.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, separators=(',', ':'))
    import publicatie; media = publicatie.publiceer(media, 'media.json')
    json.dump(media, open(os.path.join(SITE, 'media.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    n = collections.Counter(b['soort'] for b in pub)
    print(f"beelden: {len(pub)} gepubliceerd, {te_doen} nog te beschrijven, {wacht} wachten op rechten, {afgewezen} afgewezen, {offline} offline, {auto_hoofd} portretten als hoofdbeeld {dict(n)}; koppelingen: " +
          ', '.join(f'{t} {sum(len(v) for v in index[t].values())}' for t in sorted(TYPES)))


if __name__ == '__main__':
    main()
