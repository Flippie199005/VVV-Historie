"""Controlelijst van de data -> docs/CONTROLE.md (gegenereerd, niet met de hand bewerken).

Zoekt tegenstrijdigheden en gaten die met onderzoek opgelost moeten worden. Draait na build_data.py
(leest site/data.json en pipeline/controle_bronnen.json). Een punt verdwijnt vanzelf als de data klopt.
"""
import json, os, re, collections, unicodedata

HIER = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HIER)
d = json.load(open(os.path.join(ROOT, 'site', 'data.json'), encoding='utf-8'))
P, M = d['players'], d['matches']
bron = json.load(open(os.path.join(HIER, 'controle_bronnen.json'), encoding='utf-8'))
OFF = 'CBPER'


def naam(m):
    vvv = 'VVV'
    return f"{vvv} - {m['o']}" if m['h'] else f"{m['o']} - {vvv}"


def uitslag(m):
    return f"{m['gf']}-{m['ga']}" if m['h'] else f"{m['ga']}-{m['gf']}"


def mn(x):
    try: return int(str(x).split('+')[0])
    except (ValueError, TypeError): return None


secties = []   # (titel, uitleg, regels)

# 1. geboortedata
r = [f"- {n}: {a} of {b}" for n, a, b in sorted(bron['geboorte'])]
secties.append(('Geboortedatum verschilt per bron', 'Eerste datum staat nu in de data; de tweede komt uit een andere bron.', r))

# 2. overlijdensdata
r = [f"- {n}: {', '.join(ds)}" for n, ds in sorted(bron['overlijden'])]
secties.append(('Overlijdensdatum verschilt per bron', 'Op de site staat bij deze spelers "Bronnen verschillen".', r))

# 2b. overleden zonder sterfdatum (ovl: 110 jaar of ouder, besluit Dave 29-12-2026): de sterfdatum blijft een onderzoekspunt
# en spelers met dd "" (een bron noemt ze overleden zonder datum, 29-12-2026)
r = [f"- {p['n']} ({p['id']}), geboren {p['b'] or 'onbekend'}: " + ('110 jaar of ouder (ovl)' if p.get('ovl') else f"overleden volgens {p.get('ds') or 'een bron'}, datum onbekend")
     for p in sorted([x for x in P if x.get('ovl') or x.get('dd') == ''] + [x for x in d.get('staff', []) if x.get('ovl')], key=lambda x: (x.get('b') or '9999', x['n']))]
r = list(dict.fromkeys(r))
secties.append(('Sterfdatum ontbreekt (geldt als overleden)', 'Overleden zonder datum: een bron noemt de speler overleden maar geeft geen datum (dd leeg), of geen dd/dj en een geboortedatum van 110 jaar of langer geleden (veld ovl). De site toont ze als overleden zonder datum; de sterfdatum zoeken blijft open.', r))

# 3. mogelijk dubbele spelers (zelfde geboortedatum en achternaam)
def kaal(s): return re.sub(r'[^a-z]', '', unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode())
groep = collections.defaultdict(list)
for p in P:
    if p.get('b'): groep[(p['b'], kaal(p['n'].split()[-1]))].append(p)
r = [f"- {' / '.join(p['n'] + ' (' + p['id'] + ')' for p in ps)}, geboren {b}" for (b, _), ps in sorted(groep.items()) if len(ps) > 1]
secties.append(('Mogelijk dubbele spelers', 'Zelfde geboortedatum en achternaam, maar twee personen in de data.', r))

# 4-7 per wedstrijd
rust, verloop, opst, basis = [], [], [], []
for m in M:
    if m['c'] not in OFF: continue
    ev = m.get('ev') or []
    tag = f"{m['d']} {naam(m)} {uitslag(m)}"
    # scoreverloop compleet en consistent?
    if ev and len(ev) != m['gf'] + m['ga']:
        verloop.append(f"- {tag}: {len(ev)} doelpunten in het scoreverloop, uitslag telt {m['gf'] + m['ga']}")
    # sorteren op minuut alleen als elk doelpunt een minuut heeft; anders de volgorde van ev aanhouden
    # (een onbekende minuut als 0 gaf valse meldingen, bijv. Concordia–VVV 21-5-1911)
    elif ev and ev[-1].get('s') and list((sorted(ev, key=lambda e: mn(e.get('m'))) if all(mn(e.get('m')) for e in ev) else ev)[-1]['s']) != ([m['gf'], m['ga']] if m['h'] else [m['ga'], m['gf']]):
        verloop.append(f"- {tag}: laatste stand in het scoreverloop is niet de eindstand")
    # bekende ruststand tegen scoreverloop
    if m.get('ht') and m.get('src', {}).get('ht') != 'berekend' and ev and len(ev) == m['gf'] + m['ga'] and all(mn(e.get('m')) for e in ev):
        eh = [e for e in ev if mn(e['m']) <= 45]
        h = sum(1 for e in eh if (e.get('v') == 1) == bool(m['h']))
        if f"{h}-{len(eh) - h}" != m['ht']:
            rust.append(f"- {tag}: ruststand {m['ht']}, volgens het scoreverloop {h}-{len(eh) - h}")
    # doelpunten in de opstelling tegen de uitslag (eigen doelpunten van de tegenstander tellen niet bij een speler)
    lu = m.get('lu') or []
    if lu:
        g = sum(l[2] for l in lu if len(l) > 2)
        ed = sum(1 for e in ev if e.get('v') == 1 and e.get('f') == 'ed')
        if ev and len(ev) == m['gf'] + m['ga'] and g != m['gf'] - ed:
            opst.append(f"- {tag}: spelers samen {g} doelpunten, VVV scoorde {m['gf']}" + (f" (waarvan {ed} eigen doelpunt tegenstander)" if ed else ''))
        nb = sum(1 for l in lu if len(l) > 1 and l[1] == 1)
        if nb != 11 and m.get('tp') != 'A':
            basis.append(f"- {tag}: {nb} basisspelers")
secties.append(('Ruststand klopt niet met het scoreverloop', 'De ruststand komt uit een bron; het scoreverloop zegt iets anders.', rust))
secties.append(('Scoreverloop onvolledig of tegenstrijdig', 'Officiële duels. Bij deze duels kan geen ruststand berekend worden.', verloop))
secties.append(('Doelpunten in de opstelling kloppen niet met de uitslag', 'Officiële duels met compleet scoreverloop.', opst))
secties.append(('Geen 11 basisspelers', 'Officiële duels in het betaald voetbal.', basis))

# 8. gaten
offB = [m for m in M if m['c'] in OFF and m.get('tp') != 'A']
zonder = lambda f: [m for m in offB if not f(m)]
r = [f"- {m['d']} {naam(m)} {uitslag(m)}" for m in zonder(lambda m: m.get('lu'))]
secties.append(('Officiële duels zonder opstelling', '', r))

# speelminuten onbekend: veroorzaakt het sterretje bij de minuten van een speler (stats.json -> minuten_per_wedstrijd)
_pad = os.path.join(ROOT, 'site', 'stats.json')
r = []
if os.path.exists(_pad):
    _mpw = json.load(open(_pad, encoding='utf-8')).get('minuten_per_wedstrijd') or {}
    _n = 0; _per = collections.defaultdict(list); _red = collections.Counter()
    for m in sorted(offB, key=lambda x: x['d']):
        mins = _mpw.get(m.get('wid'))
        if not mins: continue
        _d = []
        for l, x in zip(m.get('lu') or [], mins):
            if x is not None: continue
            t = str(l[5]) if len(l) > 5 and l[5] else ''
            basis = (l[1] if len(l) > 1 else 0) == 1
            rood = (l[4] if len(l) > 4 else 0) > 0 or (l[3] if len(l) > 3 else 0) >= 2
            if rood and 'U' not in t: why = 'rode kaart zonder minuut in de kaartgegevens'
            elif not basis and not re.search(r'I\s*\*?\d', t): why = 'reserve zonder wissel in de opstelling'
            else: why = 'wisselminuut ontbreekt'
            _d.append(f"{P[l[0]]['n']} ({why})"); _per[P[l[0]]['n']].append(f"{m['d']} {m['o']}"); _red[why] += 1
        if _d:
            _n += len(_d)
            r.append(f"- {m['d']} {naam(m)} {uitslag(m)}: " + '; '.join(_d))
_tel = ' '.join(f'{k}: {v}.' for k, v in _red.most_common())
r = [f"Totaal {sum(_red.values())} spelers in {len(r)} duels. {_tel}", ''] + r
secties.append(('Speelminuten onbekend (sterretje bij de minuten)', 'Per duel de spelers waarvan de speelminuten niet te bepalen zijn; hun totaal op de spelerspagina krijgt daardoor een sterretje ("bekend van x duels"). Oplossen: de minuut van de rode kaart bij `cd` aanvullen, of de wissels (`I`/`U` met minuut) bij de opstelling zetten. Een duel waarvan de opstelling ontbreekt staat hierboven. Per speler: zie de sectie hieronder.', r))
secties.append(('Speelminuten onbekend per speler', 'Spelers met een sterretje bij de minuten, met de duels die dat veroorzaken (meeste eerst).',
                [f"- {n} ({len(v)}): " + '; '.join(v) for n, v in sorted(_per.items(), key=lambda kv: (-len(kv[1]), kv[0]))] if os.path.exists(_pad) else []))
r = [f"- {p['n']}" for p in sorted(P, key=lambda p: p['n']) if not p.get('pos')
     and any(l[0] == i for i, p2 in [(P.index(p), p)] for m in offB for l in m.get('lu', []))]
secties.append(('Spelers zonder positie', 'Spelers met minstens één officieel duel in het betaald voetbal. Aanvullen in pipeline/pos_fix.txt.', r))

_vaf = os.path.join(HIER, 'voetbalarchieven_afwijkingen.txt')
if os.path.exists(_vaf):
    r = ['- ' + x for x in open(_vaf, encoding='utf-8').read().splitlines() if x.strip()]
    secties.append(('Scoreverloop voetbalarchieven.nl wijkt af van de opstelling',
                    'Het scoreverloop is niet overgenomen omdat de VVV-doelpuntenmakers niet kloppen met de doelpunten in de opstelling. Uitzoeken welke bron gelijk heeft (Delpher).', r))

# ---------- clubmensen ----------
_vz = collections.defaultdict(list)
for _st in d['staff']:
    if _st.get('rollen'):    # per functie bekend: alleen de seizoenen als voorzitter tellen
        for _r in _st['rollen']:
            if _r.get('f') == 'Z':
                for _x in _r.get('s') or []: _vz[_x].append(_st['n'])
    elif _st.get('f') == 'Z':
        for _x in _st.get('s') or []: _vz[_x].append(_st['n'])
r = [f"- {k}: {', '.join(v)}" for k, v in sorted(_vz.items()) if len(v) > 1]
secties.append(('Meerdere voorzitters in één seizoen', 'Kan kloppen bij een wissel halverwege het seizoen; anders staan de seizoenen in pipeline/club.txt verkeerd.', r))
_alle = sorted({m.get('s') or (f"{int(m['d'][:4])}-{int(m['d'][:4]) + 1}" if int(m['d'][5:7]) >= 7 else f"{int(m['d'][:4]) - 1}-{int(m['d'][:4])}") for m in offB})
r = [f'- {x}' for x in _alle if x not in _vz]
secties.append(('Seizoenen zonder voorzitter', 'Betaald voetbal. Aanvullen in pipeline/club.txt.', r))
_tr = collections.Counter()
for m in offB:
    if not m.get('tr'): _tr[m['d'][:4]] += 1
r = [f'- {j}: {n} duels' for j, n in sorted(_tr.items())]
secties.append(('Officiële duels zonder trainer', 'Per kalenderjaar.', r))
r = [f"- {naam(m)}: {b['naam']}: {'; '.join(b['verschillen'])}" for m in d['matches'] for b in m.get('bronnenlijst', []) if b.get('verschillen') and not b.get('beoordeling')]
_ca = collections.Counter()
for m in d['matches']:
    if 'uitslag' in (m.get('broncontrole') or {}).get('alleen_clubarchief', []):
        _ca[m.get('s') or (f"{int(m['d'][:4])}-{int(m['d'][:4]) + 1}" if int(m['d'][5:7]) >= 7 else f"{int(m['d'][:4]) - 1}-{int(m['d'][:4])}")] += 1
r2 = [f'- {k}: {v} duels' for k, v in sorted(_ca.items())]
secties.append(('Uitslag alleen uit het clubarchief', 'Het clubarchief (historiesite) verdwijnt als bron, want deze site wordt de opvolger. Per seizoen het aantal duels waarvan de uitslag nog door geen andere bron is bevestigd.', r2))
secties.append(('Bronnen die afwijken van de site', 'Uit pipeline/wedstrijd_bronnen.json. Ter informatie: de site volgt de meeste/betrouwbaarste bronnen; nazoeken waar dat nog niet vaststaat.', r))

# soort club onbekend (wens Dave 2-1-2027; chat C): tegenstanders zonder soort, meeste duels eerst; aanvullen in pipeline/clubsoort.json
_cs = d.get('clubsoort') or {}
_nd = collections.Counter(m['o'] for m in M)
_land = lambda c: (d.get('clubs', {}).get(c) or ['?'])[0]
from clubsoort import moeder_van as _mv, GECOMBINEERD as _GC
def _hint(c):
    x = _mv(c, set(_nd))
    if x: return f' – jeugd- of tweede elftal: soort bij {x} invullen, dan volgt dit elftal'
    if _GC.search(c): return ' – geen club? overig (bij een combinatie van alleen profclubs: voorleggen aan Dave)'
    return ''
r = [f"- {c} ({_land(c)}): {n} duels{_hint(c)}" for c, n in sorted(_nd.items(), key=lambda x: (-x[1], x[0])) if c not in _cs]
secties.append(('Tegenstanders zonder soort club', 'Besluit Dave 2-1-2027. Prof (heeft ooit betaald voetbal gespeeld), amateur, of overig (alleen elftallen die geen club zijn: militair, nationaal, bonds-, gelegenheids- en gecombineerd elftal), met bron, in pipeline/clubsoort.json. Prof vult de bouw zelf in voor clubs die in de proftijd een profcompetitie of nacompetitie tegen VVV speelden; jeugd-, jong-, U23-, tweede en reserve-elftallen krijgen vanzelf de soort van hun moederclub (of geef `moeder` op).', r))

tellers = {
    'officiële duels (betaald voetbal)': len(offB),
    'zonder toeschouwers': len(zonder(lambda m: m.get('a') or m.get('zonder_publiek'))),   # zonder publiek (corona) is niet onbekend
    'zonder scheidsrechter': len(zonder(lambda m: m.get('rf'))),
    'zonder compleet scoreverloop': len(zonder(lambda m: (m['gf'] + m['ga'] == 0) or (m.get('ev') and len(m['ev']) == m['gf'] + m['ga']))),
    'zonder ruststand': len(zonder(lambda m: m.get('ht'))),
    'zonder kaarten-gegevens': len(zonder(lambda m: m.get('cd'))),
}

uit = ['# Controlelijst data', '',
       '_Gegenereerd door `pipeline/build_controle.py` – niet met de hand bewerken. Een punt verdwijnt vanzelf zodra de data klopt._', '',
       '## Dekking', '', '| | aantal |', '|---|---|'] + [f'| {k} | {v} |' for k, v in tellers.items()] + ['']
uit += ['## Overzicht', '', '| controle | aantal |', '|---|---|'] + [f'| {t} | {len(r)} |' for t, _, r in secties] + ['']
for t, u, r in secties:
    uit += [f'## {t} ({len(r)})', '']
    if u: uit += [u, '']
    uit += (r or ['Niets gevonden.']) + ['']
open(os.path.join(ROOT, 'docs', 'CONTROLE.md'), 'w', encoding='utf-8').write('\n'.join(uit))
print('controle:', ', '.join(f'{t.lower()}: {len(r)}' for t, _, r in secties))

# seizoensstatus meteen bijwerken
import runpy
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_seizoenstatus.py'))
