"""Wekelijkse controleronde met voetbalarchieven.nl (chat C, 20-12-2026; akkoord Dave, zie docs/BRONNEN-ONDERZOEK.md).

Achteraf, niets nieuws invullen. voetbalarchieven.nl is een volwaardige bron (AFSPRAKEN) maar loopt weken tot maanden achter.
Per competitieduel van VVV in het lopende seizoen dat daar is ingevuld:
  - toeschouwers      → waarneming `a` (kan een onbesliste waarde beslissen, gezag.besluit_getal)
  - rode kaarten      → deelwaarneming `cd` (`deel: true`; alleen een rode kaart die ook op de site staat, met de sleutel van de site:
                        voetbalarchieven.nl geeft geen minuut)
  - uitslag, scheidsrechter (alleen achternaam), volgorde van de doelpuntenmakers → alleen een melding bij verschil
Een item (type `wedstrijd`, velden leeg, gezag `bron`) komt alleen in de wachtrij als het iets toevoegt: een waarneming die de bouw
gebruikt (het veld staat in de beheerlaag en heeft nog geen twee bronnen, of voetbalarchieven.nl geeft iets anders), of een melding.
Hetzelfde item komt geen tweede keer. Daves invoer wint altijd (beheer_laag.py gebruikt waarnemingen alleen bij velden met gezag `bron`).

Netjes voor de site: robots.txt wordt gevolgd, één pagina per run, minstens 1 s tussen verzoeken, vaste user-agent.
Gebruik: python3 controle_va.py [--droog] [--html bestand]   (--html: lees de competitiepagina uit een bestand, voor de test)
"""
import difflib, json, os, re, sys, time, unicodedata, urllib.request, urllib.robotparser
from datetime import datetime
from zoneinfo import ZoneInfo
import gezag as gz

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'site', 'data.json')
WACHTRIJ = os.path.join(HERE, 'beheer', 'wijzigingen.json')
LAAG = os.path.join(HERE, 'beheer', 'beheer_data.json')
BASIS = 'https://www.voetbalarchieven.nl'
UA = 'VVV-Historie-controle/1.0 (+https://github.com/Flippie199005/VVV-Historie)'
BRON = 'voetbalarchieven.nl'
SLUG = {'Eerste Divisie': 'eerste-divisie', 'Eredivisie': 'eredivisie'}
TZ = ZoneInfo('Europe/Amsterdam')
VVV = re.compile(r'^(FC )?VVV(-Venlo)?$')
_laatst = [0.0]


def haal(url):
    wacht = 1.0 - (time.time() - _laatst[0])
    if wacht > 0: time.sleep(wacht)
    _laatst[0] = time.time()
    with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=30) as r:
        return r.read().decode('utf-8', 'replace')


def mag(url):
    rp = urllib.robotparser.RobotFileParser()
    try: rp.parse(haal(BASIS + '/robots.txt').splitlines())
    except Exception as e: print(f'robots.txt niet te lezen ({e}); niets opgehaald'); return False
    return rp.can_fetch(UA, url)


def kaal(t):
    t = unicodedata.normalize('NFKD', str(t or '')).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z ]', ' ', t).split()


def achternaam(t):
    w = kaal(t)
    return w[-1] if w else ''


def zelfde_naam(a, b):
    """Achternamen gelijk, op een kleine spellingsvariant na (Hendrix/Hendrikx)."""
    x, y = achternaam(a), achternaam(b)
    return x == y or (len(x) > 3 and difflib.SequenceMatcher(None, x, y).ratio() >= 0.8)


def _tekst(h):
    return re.sub(r'\s+', ' ', re.sub(r'<br\s*/?>', ' ', re.sub(r'<(?!br)[^>]+>', '', h or ''))).strip()


def lees_pagina(h):
    """Rijen van de competitietabel: {datum, thuis, uit, uitslag (t, u) of None, rf, a, details}."""
    uit = []
    for r in re.findall(r'<tr class="row-\d+">(.*?)</tr>', h, re.S):
        c = {k: v for k, v in re.findall(r'<td class="column-(\d+)">(.*?)</td>', r, re.S)}
        m = re.match(r'(\d\d)/(\d\d)/(\d{4})$', _tekst(c.get('3')))
        if not m: continue
        u = re.match(r'(\d+)-(\d+)$', _tekst(c.get('6')))
        a = _tekst(c.get('8')).replace('.', '')
        uit.append({'datum': f'{m.group(3)}-{m.group(2)}-{m.group(1)}', 'thuis': _tekst(c.get('4')), 'uit': _tekst(c.get('5')),
                    'uitslag': (int(u.group(1)), int(u.group(2))) if u else None, 'rf': _tekst(c.get('7')) or None,
                    'a': int(a) if a.isdigit() else None, 'details': _tekst(c.get('9'))})
    return uit


def lees_details(t):
    """'1-0 A, 1-1 en 1-2 B (pen); R: C (Vit)' → (doelpunten [(thuis, uit, naam, soort)], rode kaarten [(naam, clubafkorting)])."""
    deel, _, rood = t.partition('R:')
    goals, vorige = [], (0, 0)
    for stuk in re.split(r',\s*(?=\d+-\d+)', deel.strip().rstrip(';').strip()):
        m = re.match(r'((?:\d+-\d+\s*(?:en\s*)?)+)(.*)$', stuk.strip())
        if not m: continue
        naam = m.group(2).strip()
        soort = 'pen' if '(pen' in naam else 'ed' if 'e.d.' in naam else None
        naam = re.sub(r'\s*\(.*?\)', '', naam).strip()
        for s in re.findall(r'(\d+)-(\d+)', m.group(1)):
            goals.append((int(s[0]), int(s[1]), naam, soort)); vorige = (int(s[0]), int(s[1]))
    rode = [(re.sub(r'\s*\(.*?\)', '', x).strip(), (re.search(r'\(([^)]*)\)', x) or [None, ''])[1])
            for x in re.split(r',\s*', rood.strip()) if x.strip()]
    return goals, rode


def zoek_rij(rijen, m):
    for r in rijen:
        if r['datum'] != m['d']: continue
        thuis, uit_ = (r['thuis'], r['uit'])
        tegen = uit_ if VVV.match(thuis) else thuis if VVV.match(uit_) else None
        if tegen is None: continue
        if bool(VVV.match(thuis)) != bool(m['h']): continue
        if set(kaal(tegen)) & set(kaal(m['o'])): return r
    return None


def controleer(m, r, P, laag_recs):
    """→ (waarnemingen, meldingen, bevestigt) voor één duel. `laag_recs` = de records van dit duel in de beheerlaag."""
    meld, wn, bev = [], {}, []
    eigen = (m['gf'], m['ga']) if m['h'] else (m['ga'], m['gf'])          # thuis-uit
    if r['uitslag'] != eigen:
        meld.append(f"uitslag: voetbalarchieven.nl {r['uitslag'][0]}-{r['uitslag'][1]}, site {eigen[0]}-{eigen[1]}")
        return wn, meld, bev                                               # verder niets vergelijken
    bev.append('uitslag')
    velden_laag, gezag_laag = {}, {}
    alle_wn = gz.voeg_waarnemingen_samen(*[x.get('waarnemingen') for x in laag_recs])
    for x in laag_recs:
        velden_laag.update(x.get('velden') or {}); gezag_laag.update(x.get('gezag') or {})
    def uit_bronnen(k): return k in velden_laag and gezag_laag.get(k, 'dave') == 'bron'
    # toeschouwers
    if r['a'] is not None:
        wa = [x for x in alle_wn.get('a', []) if x['bron'] != BRON]
        if m.get('a') is not None and r['a'] != m['a']:
            meld.append(f"toeschouwers: voetbalarchieven.nl {r['a']}, site {m['a']}")
        else: bev.append('toeschouwers')
        if uit_bronnen('a') and not any(x['bron'] == BRON for x in alle_wn.get('a', [])):
            if r['a'] != m.get('a') or gz.tel(m.get('a'), wa) < 2: wn['a'] = [{'bron': BRON, 'w': r['a']}]
    # scheidsrechter: alleen achternaam
    if r['rf'] and m.get('rf'):
        if not zelfde_naam(r['rf'], m['rf']): meld.append(f"scheidsrechter: voetbalarchieven.nl {r['rf']}, site {m['rf']}")
        else: bev.append('scheidsrechter')
    # doelpunten: volgorde en makers
    goals, rode = lees_details(r['details'])
    ev = m.get('ev') or []
    if goals and ev:
        if len(goals) != len(ev): meld.append(f'doelpunten: voetbalarchieven.nl noemt {len(goals)} doelpunten, site {len(ev)}')
        else:
            vvv_thuis = bool(m['h']); vorige = (0, 0); verschil = []
            for i, (g, e) in enumerate(zip(goals, ev)):
                thuis_scoort = g[0] > vorige[0]; vorige = (g[0], g[1])
                vvv_scoort = thuis_scoort == vvv_thuis
                naam_site = P[e['i']]['n'] if e.get('i') is not None else e.get('p') or ''
                if vvv_scoort != bool(e['v']): verschil.append(f"{i + 1}e doelpunt voor {'VVV' if vvv_scoort else 'de tegenstander'} (site andersom)")
                elif g[3] != 'ed' and e.get('f') != 'ed' and naam_site and g[2] and not zelfde_naam(g[2], naam_site):
                    verschil.append(f"{i + 1}e doelpunt: {g[2]} (site {naam_site})")
            if verschil: meld.append('doelpunten: ' + '; '.join(verschil))
            else: bev.append('doelpunten')
    # rode kaarten: deelwaarneming met de sleutel van de site
    if rode:
        site_rood = [c for c in m.get('cd') or [] if c.get('k') in ('r', 'yr')]
        sleutels = []
        for naam, club in rode:
            vvv = 'vvv' in club.lower()
            hit = next((c for c in site_rood if bool(c.get('v')) == vvv and zelfde_naam(P[c['i']]['n'] if c.get('i') is not None else c.get('p'), naam)), None)
            if not hit: meld.append(f"rode kaart voor {naam} ({club}) staat niet op de site"); continue
            k = {**hit, **({'id': P[hit['i']]['id']} if hit.get('i') is not None else {})}
            sleutels.append(gz.kaart_sleutel(k))
        if sleutels: bev.append('kaarten')
        cd_wn = alle_wn.get('cd', [])
        if sleutels and uit_bronnen('cd') and not any(x['bron'] == BRON for x in cd_wn):
            if any(sum(1 for x in cd_wn if s in (x.get('w') or [])) < 2 for s in sleutels):
                wn['cd'] = [{'bron': BRON, 'w': sorted(sleutels), 'deel': True}]
    return wn, meld, bev


def main():
    droog = '--droog' in sys.argv
    d = json.load(open(DATA, encoding='utf-8'))
    rij = json.load(open(WACHTRIJ, encoding='utf-8'))
    laag = json.load(open(LAAG, encoding='utf-8')) if os.path.exists(LAAG) else {}
    sz = (d.get('squads') or {}).get('cur') or d['squad']['s']
    slug = SLUG.get(d['levels'].get(sz))
    if not slug: print(f'controle {sz}: geen pagina voor niveau "{d["levels"].get(sz)}"'); return
    url = f'{BASIS}/competitie/{slug}-{sz}/'
    if '--html' in sys.argv: h = open(sys.argv[sys.argv.index('--html') + 1], encoding='utf-8').read()
    else:
        if not mag(url): print(f'robots.txt staat {url} niet toe; niets gedaan'); return
        try: h = haal(url)
        except Exception as e: print(f'{url}: {e}'); return
    rijen = lees_pagina(h)
    P = d['players']
    ms = [m for m in d['matches'] if m.get('s', '') == sz and m['c'] == 'C' and not m.get('ploeg')] or \
         [m for m in d['matches'] if m['d'] >= f'{sz[:4]}-07-01' and m['d'] < f'{sz[5:]}-07-01' and m['c'] == 'C' and not m.get('ploeg')]
    ingevuld = 0; items = []
    nr = max((int(x['id'][1:]) for x in rij['wijzigingen'] if re.match(r'w\d+$', x['id'])), default=0)
    op = datetime.now(TZ).strftime('%Y-%m-%dT%H:%M')
    for m in ms:
        r = zoek_rij(rijen, m)
        if not r or not r['uitslag']: continue
        ingevuld += 1
        sleutel = f"{m['d']}|{m['o']}"
        recs = [laag.get(deel, {}).get(sleutel) for deel in ('nieuwe_wedstrijden', 'wedstrijden')]
        wn, meld, bev = controleer(m, r, P, [x for x in recs if x])
        print(f"{m['d']} {m['o']}: bevestigt {', '.join(bev) or '-'}" + (f"; waarnemingen {', '.join(wn)}" if wn else '') + ''.join(f'\n   ! {x}' for x in meld))
        if not wn and not meld: continue
        vingerafdruk = json.dumps([wn, meld], sort_keys=True, ensure_ascii=False)
        if any(x.get('controle') == vingerafdruk and x.get('doel') == m['wid'] for x in rij['wijzigingen']): print('   (staat al in de wachtrij)'); continue
        nr += 1
        items.append({'id': f'w{nr:04d}', 'type': 'wedstrijd', 'doel': m['wid'], 'label': m.get('n') or (f"VVV-Venlo - {m['o']}" if m['h'] else f"{m['o']} - VVV-Venlo"), 'velden': {},
                      'bronnen': [{'naam': BRON, 'url': url, 'velden': sorted(bev)}],
                      **({'waarnemingen': wn} if wn else {}), 'door': 'automatisch (controle voetbalarchieven.nl)',
                      'samenvatting': [f"controleronde voetbalarchieven.nl: bevestigt {', '.join(bev) or 'niets'}"] + meld,
                      'controle': vingerafdruk, 'op': op, 'status': 'nieuw'})
    print(f'controle {sz}: {len(rijen)} rijen op de pagina, {ingevuld} van {len(ms)} competitieduels van VVV ingevuld, {len(items)} item(s)')
    if droog:
        if items: print(json.dumps(items, ensure_ascii=False, indent=1))
        return
    if items:
        rij['wijzigingen'].extend(items)
        with open(WACHTRIJ, 'w', encoding='utf-8') as fh:
            json.dump(rij, fh, ensure_ascii=False, indent=1); fh.write('\n')
        print(f'{len(items)} item(s) in de wachtrij gezet')


if __name__ == '__main__':
    main()
