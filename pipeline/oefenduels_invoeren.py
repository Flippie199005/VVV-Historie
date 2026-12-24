"""Oefenduels van het lopende seizoen voorstellen of invoeren (chat C; besluit Dave 24-12-2026).

ESPN heeft geen oefenduels, dus wedstrijd_invoeren.py pakt ze nooit op. Dit script leest de oefentabel
('== Oefenwedstrijden ==') van de Wikipedia-seizoenspagina van het lopende seizoen (pipeline/wikipedia/, opgehaald door
scripts/wikipedia_ophalen.py) en zoekt elk gespeeld oefenduel dat nog niet in data.json en niet in de wachtrij staat:
  - geeft ook het clubverslag op vvv-venlo.nl dezelfde uitslag (alleen tot AANVUL_DAGEN dagen na het duel; ouder staat het
    niet meer in het nieuwsoverzicht), dan wordt het duel ingevoerd als c "V": item `nieuwe_wedstrijd` met status 'nieuw',
    samengevoegd met dezelfde regels als bij competitieduels (wedstrijd_invoeren.samenvoegen, tweebronnenregel per veld);
  - anders (alleen Wikipedia) wordt het een VOORSTEL: item `nieuwe_wedstrijd` met status 'voorstel'. verwerk_wachtrij.py
    verwerkt alleen status 'nieuw'; Dave keurt een voorstel goed in het beheerscherm (status 'nieuw', dan is het zijn invoer)
    of wijst het af. Een afgewezen voorstel komt niet terug.
Onbekende VVV-spelers (bijv. proefspelers) worden geen nieuwe persoon: dan blijven opstelling en doelpunten leeg.
Tijdregel: een duel komt pas in aanmerking een uur na afloop (aftrap.invoertijd; zonder aanvangstijd 20:00).
Draaien vanuit pipeline/:  python3 oefenduels_invoeren.py [--droog]
"""
import difflib, json, os, re, sys
from datetime import datetime
import wikipedia as wp
import aftrap
import wedstrijd_invoeren as wi

HERE = os.path.dirname(os.path.abspath(__file__))
KOP = re.compile(r'^==\s*Oefen(wedstrijden|duels)\s*==\s*$', re.M | re.I)


def oefentabel(tekst):
    """Wikitekst van een seizoenspagina → de {{Tabel voetbalwedstrijd}}-parameters in de sectie Oefenwedstrijden (niveau 2,
    inclusief de ondersecties Voorbereiding / Tijdens het seizoen; niet die van een jeugdteam zoals VVV-Venlo O21)."""
    m = KOP.search(tekst)
    if not m: return []
    rest = tekst[m.end():]
    eind = re.search(r'^==[^=].*?[^=]==\s*$', rest, re.M)
    sectie = rest[:eind.start()] if eind else rest
    return [p for _, p in wp._sjablonen(sectie)]


def tegenstander(p):
    t1, t2 = wp._ontlink(p.get('thuisploeg') or ''), wp._ontlink(p.get('uitploeg') or '')
    thuis = bool(wp.VVV.search(t1))
    naam = t2 if thuis else t1
    naam = re.sub(r'\{\{[^}]*\}\}', '', naam)                     # vlagsjablonen
    return re.sub(r'\s+', ' ', naam).strip(), thuis


def aanvang(p):
    m = re.search(r'(\d{1,2})[:.](\d{2})', wp._ontlink(p.get('datum') or ''))
    return f'{int(m.group(1)):02d}:{m.group(2)}' if m else None


def _lijkt(a, b):
    a, b = wi.kaal(a), wi.kaal(b)
    return a in b or b in a or difflib.SequenceMatcher(None, a, b).ratio() >= 0.7


def bekend(d, rij, datum, o):
    """Staat het duel al in data.json, of is het al eens voorgesteld/ingevoerd/afgewezen in de wachtrij?"""
    zelfde_dag = [m for m in d['matches'] if m['d'] == datum]
    if any(_lijkt(m['o'], o) for m in zelfde_dag) or sum(m['c'] == 'V' for m in zelfde_dag) == 1: return True
    for w in rij['wijzigingen']:
        if w.get('type') != 'nieuwe_wedstrijd': continue
        dd, _, oo = (w.get('doel') or '').partition('|')
        if dd == datum and _lijkt(oo, o): return True
    return False


def voorstellen(d, rij, tekst, url, nu, club=None, pers=None, nr=None):
    """→ lijst wachtrij-items. club(fix) → clubverslag of None (geen netwerk in tests)."""
    pers = pers or wi.Personen(d)
    nr = nr if nr is not None else max((int(w['id'][1:]) for w in rij['wijzigingen'] if re.match(r'w\d+$', w['id'])), default=0)
    op = nu.strftime('%Y-%m-%dT%H:%M')
    items = []
    for p in oefentabel(tekst):
        datum = wp._datum(p.get('datum') or '')
        w = wi.lees_tabel(p, url)
        if not datum or not w: continue                          # nog niet gespeeld (geen eindstand)
        o, thuis = tegenstander(p)
        if not o: continue
        fix = {'d': datum, 'o': o, 'h': 1 if thuis else 0, 'c': 'V', 'n': f'VVV-Venlo - {o}' if thuis else f'{o} - VVV-Venlo'}
        t = aanvang(p)
        if t: fix['t'] = t
        if nu < aftrap.invoertijd(fix) or bekend(d, rij, datum, o): continue
        del wi.MELDINGEN[:]
        c = None
        if club and 0 <= (nu.date() - datetime.fromisoformat(datum).date()).days <= aftrap.AANVUL_DAGEN:
            c = club(fix)
            if c and (c['thuis'], c['uit'], c['vvv_thuis']) != (w['thuis'], w['uit'], w['vvv_thuis']):
                wi.meld(f"{datum} {o}: clubverslag geeft {c['thuis']}-{c['uit']}, Wikipedia {w['thuis']}-{w['uit']}; clubverslag genegeerd"); c = None
        bronnen = [wi.bron_van(w)]
        if c:
            v, nieuwe = wi.samenvoegen(fix, w, c, pers)
            if not v: continue
            if nieuwe:      # proefspelers e.d.: geen nieuwe persoon aanmaken vanuit een oefenduel
                v.pop('lu', None); v.pop('ev', None)
                wi.meld(f"{datum}: onbekende speler(s) {', '.join(n for _, n in nieuwe)}; opstelling en doelpunten niet ingevoerd")
            bronnen.append(wi.bron_van(c))
            status, sam0 = 'nieuw', f"oefenduel {fix['n']} {w['thuis']}-{w['uit']} (Wikipedia + clubverslag)"
        else:
            gf, ga = (w['thuis'], w['uit']) if thuis else (w['uit'], w['thuis'])
            v = {'d': datum, 'c': 'V', 'h': fix['h'], 'o': o, 'gf': gf, 'ga': ga}
            if t: v['t'] = t
            if None not in w['ht']: v['ht'] = f"{w['ht'][0]}-{w['ht'][1]}"
            if w['a']: v['a'] = w['a']
            if w['rf']: v['rf'] = w['rf']
            status = 'voorstel'
            sam0 = (f"voorstel: oefenduel {fix['n']} {w['thuis']}-{w['uit']}, alleen Wikipedia (geen clubverslag gevonden); "
                    "goedkeuren in het beheerscherm (dan telt het als invoer van de beheerder) of afwijzen")
        if re.match(r'\s*0\s*\((niet toegankelijk voor publiek|besloten)\)', wp._ontlink(p.get('toeschouwers') or ''), re.I):
            wi.meld(f"{datum}: besloten volgens Wikipedia; de bouw zet besloten: true (pipeline/besloten.py)")
        nr += 1
        items.append({'id': f'w{nr:04d}', 'type': 'nieuwe_wedstrijd', 'doel': f'{datum}|{o}', 'label': fix['n'], 'velden': v,
                      'bronnen': bronnen, 'door': 'automatisch (oefenduel)', 'samenvatting': [sam0] + wi.MELDINGEN[:],
                      **({'waarnemingen': {k: [dict(x) for x in L] for k, L in wi.WAARN.items()}} if c and wi.WAARN else {}),
                      'op': op, 'status': status})
    return items


def seizoenspagina(d):
    """Pad van de Wikipedia-pagina van het lopende seizoen (data.json → squad.s, bijv. '2026-2027')."""
    sz = d['squad']['s']
    for naam in (f'VVV-Venlo in het seizoen {sz[:4]}_{sz[-2:]}.txt', f'VVV in het seizoen {sz[:4]}_{sz[-2:]}.txt'):
        pad = os.path.join(HERE, 'wikipedia', naam)
        if os.path.exists(pad): return pad
    return None


def main():
    droog = '--droog' in sys.argv
    d = json.load(open(wi.DATA, encoding='utf-8'))
    rij = json.load(open(wi.WACHTRIJ, encoding='utf-8'))
    pad = seizoenspagina(d)
    if not pad: print('oefenduels: geen Wikipedia-pagina van het lopende seizoen'); return
    tekst = open(pad, encoding='utf-8').read()
    url = tekst.split('\n', 1)[0].replace('# bron: ', '').strip()
    items = voorstellen(d, rij, tekst, url, datetime.now(wi.TZ), club=wi.club)
    for x in items: print(f"  {x['status']}: {x['label']} ({x['velden']['d']})")
    if not items: print('oefenduels: niets nieuws'); return
    if droog: print(json.dumps(items, ensure_ascii=False, indent=1)); return
    rij['wijzigingen'].extend(items)
    with open(wi.WACHTRIJ, 'w', encoding='utf-8') as fh:
        json.dump(rij, fh, ensure_ascii=False, indent=1); fh.write('\n')
    print(f'oefenduels: {len(items)} item(s) in de wachtrij gezet')


if __name__ == '__main__':
    main()
