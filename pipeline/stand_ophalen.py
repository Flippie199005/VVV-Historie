"""Stand van het lopende seizoen automatisch bijwerken uit twee bronnen (chat C, 20-12-2026).

  bron 1  ESPN        site.api.espn.com/apis/v2/sports/soccer/<liga>/standings
  bron 2  Wikipedia   de tabel onder "== Stand ==" op de competitiepagina (pipeline/wikipedia/<Competitie> JJJJ_JJ.txt,
                      opgehaald door scripts/wikipedia_ophalen.py in dezelfde run)

Twee-bronnenregel (AFSPRAKEN, profvoetbal): alleen als ESPN en Wikipedia voor elke club precies hetzelfde geven
(gespeeld, W, G, V, doelpunten voor en tegen, punten) komt de stand als item `stand` in de wachtrij
(pipeline/beheer/wijzigingen.json). verwerk_wachtrij.py zet hem in beheer_data.json → `standen`, en beheer_laag.py legt
hem over tables[seizoen] in data.json zolang de brondata (standings_vb.txt) niet verder is.
De plaats volgt uit die getallen met de regels voor tijdens het seizoen (meeste punten, minste verliespunten,
doelsaldo, doelpunten voor); waar ESPN of Wikipedia een andere volgorde geeft, staat dat in de samenvatting.
De clubnamen worden gekoppeld aan de namen in de bestaande stand van het seizoen (of de tegenstanders van VVV);
lukt dat niet voor elke club, dan gebeurt er niets (melding in de log).

Gebruik: python3 stand_ophalen.py [--droog]
"""
import json, os, re, sys, unicodedata, urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'site', 'data.json')
WACHTRIJ = os.path.join(HERE, 'beheer', 'wijzigingen.json')
WIKI = os.path.join(HERE, 'wikipedia')
ESPN = 'https://site.api.espn.com/apis/v2/sports/soccer/{lg}/standings'
UA = {'User-Agent': 'VVV-Historie/1.0 (https://github.com/Flippie199005/VVV-Historie; stand_ophalen.py)'}
TZ = ZoneInfo('Europe/Amsterdam')
# niveau in data.json (levels) → ESPN-liga en titel van de Wikipedia-pagina
COMPETITIES = {'Eerste Divisie': ('ned.2', 'Eerste divisie'), 'Eredivisie': ('ned.1', 'Eredivisie')}
VELDEN = ('gp', 'W', 'G', 'V', 'gf', 'ga', 'pts')


def kaal(n):
    n = re.sub(r'\s*\(.*?\)', '', n or '')
    n = unicodedata.normalize('NFKD', n.lower()).encode('ascii', 'ignore').decode()
    n = re.sub(r'[^a-z0-9 ]', ' ', n)
    n = re.sub(r'^(.*?)\s+(ii|2|u21|u23|o21|o23)$', r'jong \1', n.strip())       # "FC Utrecht II" → "jong fc utrecht"
    return ' '.join(n.split())


def _score(a, b):
    ta, tb = set(kaal(a).split()), set(kaal(b).split())
    if not ta or not tb: return 0
    if ta == tb: return 3
    if ('jong' in ta) != ('jong' in tb): return 0          # Jong PSV is niet PSV en niet FC Eindhoven
    s = len(ta & tb) / len(ta | tb)
    if ta <= tb or tb <= ta: s += 1
    return s


def koppel(bron_namen, doel_namen):
    """Koppelt elke bronnaam aan precies één naam uit de site (beste overeenkomst, één op één): (koppeling, niet gekoppeld)."""
    paren = sorted(((_score(a, b), a, b) for a in bron_namen for b in doel_namen), reverse=True)
    uit, bezet = {}, set()
    for s, a, b in paren:
        if s < 1 or a in uit or b in bezet: continue
        uit[a] = b; bezet.add(b)
    return uit, [a for a in bron_namen if a not in uit]


# ---------------------------------------------------------------- Wikipedia
def _param(blok, naam):
    m = re.search(r'\|\s*' + re.escape(naam) + r'\s*=\s*((?:\[\[[^\]]*\]\]|\{\{[^}]*\}\}|[^|\n])*)', blok)
    return m.group(1).strip() if m else None


def _ontlink(t):
    m = re.search(r'\[\[([^|\]]+)(?:\|([^\]]+))?\]\]', t or '')
    return (m.group(2) or re.sub(r'\s*\(.*?\)', '', m.group(1))).strip() if m else (t or '').strip()


def wikipedia_stand(tekst):
    """De tabel onder "== Stand ==" ({{#invoke:Sports table|main|style=WDL ...}}): {'bijgewerkt', 'volgorde', 'rijen'}."""
    i = tekst.find('== Stand ==')
    if i < 0: return None
    j = tekst.find('{{#invoke:Sports table', i)
    if j < 0: return None
    diepte, k = 0, j
    while k < len(tekst) - 1:                     # einde van het sjabloon: de bijbehorende }}
        if tekst.startswith('{{', k): diepte += 1; k += 2; continue
        if tekst.startswith('}}', k):
            diepte -= 1; k += 2
            if diepte == 0: break
            continue
        k += 1
    blok = re.sub(r'<!--.*?-->', '', tekst[j:k], flags=re.S)
    volgorde = [x.strip() for x in (_param(blok, 'team_order') or '').split(',') if x.strip()]
    if not volgorde: return None
    rijen, namen = {}, []
    for c in volgorde:
        try:
            w, g, v, gf, ga = (int((_param(blok, f'{s}_{c}') or 'x').strip()) for s in ('win', 'draw', 'loss', 'gf', 'ga'))
        except ValueError:
            print(f'  Wikipedia: getallen van {c} niet te lezen'); return None
        adj = _param(blok, f'adjust_points_{c}')
        adj = int(re.sub(r'[^\d-]', '', adj) or 0) if adj else 0
        naam = _ontlink(_param(blok, f'name_{c}') or c)
        namen.append(naam)
        rijen[naam] = {'gp': w + g + v, 'W': w, 'G': g, 'V': v, 'gf': gf, 'ga': ga, 'pts': 3 * w + g + adj}
    m = re.search(r'(\d{1,2})-(\d{1,2})-(\d{4})', _param(blok, 'update') or '')
    return {'bijgewerkt': f'{m.group(3)}-{int(m.group(2)):02d}-{int(m.group(1)):02d}' if m else None,
            'volgorde': namen, 'rijen': rijen}


# ---------------------------------------------------------------- ESPN
def espn_stand(js):
    """ESPN-standings: {'volgorde', 'rijen'} (volgorde op ESPN-plaats)."""
    entries = []
    def zoek(x):
        if isinstance(x, dict):
            if isinstance(x.get('standings'), dict) and x['standings'].get('entries'): entries.extend(x['standings']['entries'])
            for c in x.get('children') or []: zoek(c)
    zoek(js)
    if not entries: return None
    rijen, plaats = {}, {}
    for e in entries:
        st = {}
        for s in e.get('stats') or []:
            k = s.get('name') or s.get('type')
            if k is not None and s.get('value') is not None: st[k] = s['value']
        naam = (e.get('team') or {}).get('displayName') or (e.get('team') or {}).get('name')
        try:
            r = {'gp': int(st['gamesPlayed']), 'W': int(st['wins']), 'G': int(st['ties']), 'V': int(st['losses']),
                 'gf': int(st['pointsFor']), 'ga': int(st['pointsAgainst']), 'pts': int(st['points'])}
        except KeyError as ke:
            print(f'  ESPN: veld {ke} ontbreekt bij {naam} (velden: {", ".join(sorted(st))})'); return None
        rijen[naam] = r
        plaats[naam] = int(st.get('rank') or 0)
    return {'volgorde': sorted(rijen, key=lambda n: (plaats[n] or 999, n)), 'rijen': rijen}


def haal(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return json.loads(r.read())


# ---------------------------------------------------------------- stand
def rangschik(rijen):
    """Plaats volgens de regels tijdens het seizoen: meeste punten, minste verliespunten, doelsaldo, doelpunten voor, naam."""
    return sorted(rijen, key=lambda n: (-rijen[n]['pts'], 3 * rijen[n]['gp'] - rijen[n]['pts'],
                                        -(rijen[n]['gf'] - rijen[n]['ga']), -rijen[n]['gf'], n))


def vergelijk(e, w):
    """Verschillen tussen twee standen met dezelfde (gekoppelde) clubnamen; lege lijst = gelijk."""
    vs = []
    for n in sorted(set(e) | set(w)):
        if n not in e or n not in w: vs.append(f'{n}: alleen in {"ESPN" if n in e else "Wikipedia"}'); continue
        for k in VELDEN:
            if e[n][k] != w[n][k]: vs.append(f'{n} {k}: ESPN {e[n][k]}, Wikipedia {w[n][k]}')
    return vs


def bevestigde_stand(e, w, doel_namen):
    """Twee-bronnenregel: (rows, samenvatting) als ESPN en Wikipedia gelijk zijn, anders (None, redenen)."""
    ke, mis_e = koppel(list(e['rijen']), doel_namen)
    kw, mis_w = koppel(list(w['rijen']), doel_namen)
    if mis_e or mis_w:
        return None, [f"clubnaam niet te koppelen: {', '.join(mis_e + mis_w)}"]
    re_ = {ke[n]: r for n, r in e['rijen'].items()}
    rw = {kw[n]: r for n, r in w['rijen'].items()}
    vs = vergelijk(re_, rw)
    if vs: return None, ['ESPN en Wikipedia verschillen (niets ingevoerd, twee-bronnenregel): ' + '; '.join(vs[:8])]
    orde = rangschik(rw)
    sam = []
    for bron, o in (('ESPN', [ke[n] for n in e['volgorde']]), ('Wikipedia', [kw[n] for n in w['volgorde']])):
        if o != orde: sam.append(f"volgorde {bron} wijkt af bij: {', '.join(n for n, m in zip(orde, o) if n != m)}")
    rows = [[str(i + 1), n, rw[n]['gp'], rw[n]['W'], rw[n]['G'], rw[n]['V'], rw[n]['gf'], rw[n]['ga'], rw[n]['pts']] for i, n in enumerate(orde)]
    return rows, sam


def als_getallen(rows):
    return {r[1]: tuple(int(x) for x in r[2:9]) for r in rows}


def main():
    droog = '--droog' in sys.argv
    d = json.load(open(DATA, encoding='utf-8'))
    rij = json.load(open(WACHTRIJ, encoding='utf-8'))
    sz = (d.get('squads') or {}).get('cur') or d['squad']['s']
    niveau = d['levels'].get(sz)
    if niveau not in COMPETITIES: print(f'stand {sz}: geen bron voor niveau "{niveau}"'); return
    lg, comp = COMPETITIES[niveau]
    pad = os.path.join(WIKI, f'{comp} {sz[:4]}_{sz[7:]}.txt')
    if not os.path.exists(pad): print(f'stand {sz}: geen Wikipedia-pagina ({os.path.basename(pad)})'); return
    tekst = open(pad, encoding='utf-8').read()
    wurl = tekst.split('\n', 1)[0].replace('# bron:', '').strip()
    w = wikipedia_stand(tekst)
    if not w: print(f'stand {sz}: geen stand op Wikipedia gevonden'); return
    try: e = espn_stand(haal(ESPN.format(lg=lg)))
    except Exception as ex: print(f'stand {sz}: ESPN niet bereikbaar ({ex})'); return
    if not e: print(f'stand {sz}: geen stand bij ESPN'); return
    huidig = (d.get('tables') or {}).get(sz) or {'rows': []}
    doel_namen = [r[1] for r in huidig['rows']] or sorted({m['o'] for m in d['matches'] if m.get('s') == sz} | {'VVV-Venlo'})
    print(f"stand {sz}: ESPN {sum(r['gp'] for r in e['rijen'].values())} duels, Wikipedia {sum(r['gp'] for r in w['rijen'].values())}"
          f" duels (bijgewerkt {w['bijgewerkt'] or '?'}), site {sum(int(r[2]) for r in huidig['rows'])}")
    rows, sam = bevestigde_stand(e, w, doel_namen)
    for s in sam: print('  ', s)
    if not rows: return
    nieuw, oud = als_getallen(rows), (als_getallen(huidig['rows']) if huidig['rows'] else {})
    if nieuw == oud: print('  stand is al actueel'); return
    if oud and sum(x[0] for x in nieuw.values()) < sum(x[0] for x in oud.values()):
        print('  de stand op de site is verder dan de bronnen; niets gedaan'); return
    if any(x.get('type') == 'stand' and x.get('doel') == sz and x.get('status') in ('nieuw', 'verwerkt')
           and als_getallen(x['velden']['rows']) == nieuw for x in rij['wijzigingen']):
        print('  deze stand staat al in de wachtrij'); return
    nr = max((int(x['id'][1:]) for x in rij['wijzigingen'] if re.match(r'w\d+$', x['id'])), default=0) + 1
    vvv_namen = {x[1] for x in huidig['rows'] if len(x) > 9 and x[9]}
    vvv = next((r for r in rows if r[1] in vvv_namen or re.match(r'^(FC )?VVV(-Venlo)?$', r[1])), None)
    item = {'id': f'w{nr:04d}', 'type': 'stand', 'doel': sz, 'label': f'Stand {sz}',
            'velden': {'rows': rows, **({'bijgewerkt': w['bijgewerkt']} if w['bijgewerkt'] else {})},
            'bronnen': [{'naam': 'ESPN', 'url': f'https://www.espn.com/soccer/standings/_/league/{lg.upper()}'},
                        {'naam': 'Wikipedia', 'url': wurl}],
            'door': 'automatisch',
            'samenvatting': [f"stand na {max(x[0] for x in nieuw.values())} duels, ESPN en Wikipedia gelijk"
                             + (f"; VVV {vvv[0]}e met {vvv[8]} punten" if vvv else '')] + sam,
            'op': datetime.now(TZ).strftime('%Y-%m-%dT%H:%M'), 'status': 'nieuw'}
    if droog: print(json.dumps(item, ensure_ascii=False, indent=1)); return
    rij['wijzigingen'].append(item)
    with open(WACHTRIJ, 'w', encoding='utf-8') as fh:
        json.dump(rij, fh, ensure_ascii=False, indent=1); fh.write('\n')
    print(f"  in de wachtrij gezet: {item['id']}")


if __name__ == '__main__':
    main()
