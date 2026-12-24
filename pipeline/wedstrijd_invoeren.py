"""Gespeelde wedstrijd automatisch invoeren uit twee bronnen (chat C; besluit Dave 12-12-2026).

Voor elk duel uit het programma (data.json → fixtures) dat gespeeld is maar nog niet in data.json staat:
  bron 1  ESPN        site.api.espn.com (scoreboard + summary; meteen na de wedstrijd beschikbaar)
  bron 2  Wikipedia   pipeline/wikipedia/ (seizoenspagina VVV, opgehaald door scripts/wikipedia_ophalen.py)
Alleen wat béide bronnen gelijk geven, gaat erin (tweebronnenregel). Het resultaat wordt een item
`nieuwe_wedstrijd` in de wachtrij (pipeline/beheer/wijzigingen.json); verwerk_wachtrij.py en beheer-bouwen.yml
doen de rest, net als bij invoer uit het beheerscherm. Onbekende VVV-spelers die beide bronnen noemen, worden
een item `nieuwe_persoon`.

Regels per veld:
  uitslag      moet in beide gelijk zijn, anders wordt er niets ingevoerd (melding)
  ruststand    als beide hem geven en hij gelijk is
  toeschouwers en scheidsrechter: één bron is genoeg (besluit Dave 12/14-12-2026); geven beide een ander aantal, dan ESPN + melding
  scheidsrechter  als beide hem geven (ESPN geeft hem meestal niet) en hij gelijk is
  doelpunten   alleen als elk doelpunt in beide bronnen staat (zelfde minuut ±1, zelfde VVV-speler); anders leeg
  opstelling   alleen als de basiself van VVV in beide gelijk is; wissels met minuut als beide ze geven
  kaarten      één bron is genoeg (besluit Dave 19-12-2026): ESPN, anders de tweede bron; latere bronnen controleren (waarnemingen 'cd';
               de bouw zet `een_bron_velden: ["kaarten"]` zolang maar één bron ze geeft); bij Wikipedia-aanvulling ook zonder Wikipedia
Wacht op Wikipedia zolang daar de uitslag nog niet staat. Draaien vanuit pipeline/:
  python3 wedstrijd_invoeren.py            alle gespeelde, nog niet ingevoerde duels
  python3 wedstrijd_invoeren.py --droog    alleen tonen wat er ingevoerd zou worden
  python3 wedstrijd_invoeren.py --datum 2026-12-08 --droog   ook een al ingevoerd duel (ter controle)
"""
import difflib, glob, json, os, re, sys, unicodedata, urllib.parse, urllib.request
from html.parser import HTMLParser
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
import wikipedia as wp
import aftrap
import gezag as gz

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'site', 'data.json')
WACHTRIJ = os.path.join(HERE, 'beheer', 'wijzigingen.json')
TZ = ZoneInfo('Europe/Amsterdam')
ESPN = 'https://site.api.espn.com/apis/site/v2/sports/soccer/{lg}/{wat}'
LIGA = ['ned.2', 'ned.1', 'ned.cup']
UA = {'User-Agent': 'VVV-Historie/1.0 (https://github.com/Flippie199005/VVV-Historie; wedstrijd_invoeren.py)'}
MELDINGEN = []
WAARN = {}          # per bron wat die gaf (toeschouwers, doelpuntminuten), door samenvoegen() gevuld; gaat als `waarnemingen` mee in het item (gezag.py)


def meld(t): MELDINGEN.append(t); print('  !', t)


def kaal(n):
    n = re.sub(r'\s*\(.*?\)', '', n or '')
    return re.sub(r'[^a-z ]', '', unicodedata.normalize('NFKD', n.lower()).encode('ascii', 'ignore').decode()).strip()


def minuut(s):
    """"90'+2'" / "90+2" / "45" → ("90+2", 92)."""
    s = str(s or '').replace("'", '').strip()
    m = re.match(r'(\d+)(?:\s*\+\s*(\d+))?', s)
    if not m: return None, None
    basis, extra = int(m.group(1)), int(m.group(2) or 0)
    return (f'{basis}+{extra}' if extra else str(basis)), basis + extra


def haal(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return json.loads(r.read())


# ---------------------------------------------------------------- ESPN
def espn(fix):
    datum = fix['d'].replace('-', '')
    for lg in LIGA:
        try: sb = haal(ESPN.format(lg=lg, wat=f'scoreboard?dates={datum}'))
        except Exception as e: print(f'  ESPN {lg}: {e}'); continue
        for e in sb.get('events', []):
            if 'VVV' not in e.get('name', ''): continue
            if not e['status']['type'].get('completed'): return None
            s = haal(ESPN.format(lg=lg, wat=f"summary?event={e['id']}"))
            return lees_espn(s, lg, e['id'])
    return None


def lees_espn(s, lg, eid):
    hc = s['header']['competitions'][0]
    comp = {c['homeAway']: c for c in hc['competitors']}
    vvv_thuis = 'VVV' in comp['home']['team']['displayName']
    teamid_vvv = (comp['home'] if vvv_thuis else comp['away'])['team']['id']
    def ls(c, k):
        try: return int(c['linescores'][k]['displayValue'])
        except Exception: return None
    uit = {'bron': 'ESPN', 'url': f'https://www.espn.com/soccer/match/_/gameId/{eid}', 'vvv_thuis': vvv_thuis,
           'thuis': int(comp['home']['score']), 'uit': int(comp['away']['score']),
           'ht': (ls(comp['home'], 0), ls(comp['away'], 0)),
           'a': (s.get('gameInfo') or {}).get('attendance') or None,
           'rf': next((o.get('displayName') for o in (s.get('gameInfo') or {}).get('officials', []) if o), None),
           'goals': [], 'kaarten': [], 'wissels': [], 'basis': [], 'bank': []}
    for k in s.get('keyEvents', []):
        tt = (k.get('type') or {}).get('text') or ''
        mi = minuut((k.get('clock') or {}).get('displayValue'))
        deel = [(p.get('athlete') or {}).get('displayName') for p in k.get('participants') or []]
        vvv = (k.get('team') or {}).get('id') == teamid_vvv
        if k.get('scoringPlay') or tt.startswith('Goal') or tt.startswith('Penalty - Scored') or tt == 'Own Goal':
            soort = 'pen' if 'Penalty' in tt else 'ed' if 'Own' in tt else None
            # bij een eigen doelpunt staat het team van de begunstigde ploeg
            uit['goals'].append({'m': mi, 'naam': deel[0] if deel else None, 'vvv': vvv, 'f': soort})
        elif 'Card' in tt:
            uit['kaarten'].append({'m': mi, 'naam': deel[0] if deel else None, 'vvv': vvv,
                                   'k': 'r' if tt.startswith('Red') else 'y'})
        elif tt == 'Substitution' and vvv:
            uit['wissels'].append({'m': mi, 'namen': deel})
    for r in s.get('rosters', []):
        if r['team']['id'] != teamid_vvv: continue
        for p in r.get('roster', []):
            n = p['athlete'].get('displayName')
            (uit['basis'] if p.get('starter') else uit['bank']).append({'naam': n, 'in': bool(p.get('subbedIn')), 'uit': bool(p.get('subbedOut'))})
    # wissel: welke deelnemer kwam erin? die staat in de selectie als niet-basis met subbedIn
    ingevallen = {x['naam'] for x in uit['bank'] if x['in']}
    for w in uit['wissels']:
        a, b = (w['namen'] + [None, None])[:2]
        w['in'], w['uit'] = (a, b) if a in ingevallen or b not in ingevallen else (b, a)
    return uit


# ---------------------------------------------------------------- Wikipedia
def _naam(t):
    m = re.search(r'\[\[([^|\]]+)', t or '')
    return re.sub(r'\s*\(.*?\)', '', m.group(1)).strip() if m else wp._ontlink(t)


def wikipedia(fix):
    """Zoekt het duel in de opgehaalde seizoenspagina('s). None als de uitslag er nog niet staat."""
    for pad in sorted(glob.glob(os.path.join(HERE, 'wikipedia', '*.txt'))):
        t = open(pad, encoding='utf-8').read()
        if fix['d'][:4] not in pad and str(int(fix['d'][:4]) - 1) not in pad: continue
        url = t.split('\n', 1)[0].replace('# bron: ', '').strip()
        for _, p in wp._sjablonen(t):
            if wp._datum(p.get('datum') or p.get('date') or '') != fix['d']: continue
            t1, t2 = wp._ontlink(p.get('thuisploeg') or p.get('team1') or ''), wp._ontlink(p.get('uitploeg') or p.get('team2') or '')
            if not (wp.VVV.search(t1) or wp.VVV.search(t2)): continue
            return lees_tabel(p, url)
    return None


def lees_tabel(p, url):
    """Eén {{Tabel voetbalwedstrijd}} met VVV → dezelfde vorm als espn()/club_parse(); None zonder eindstand."""
    t1 = wp._ontlink(p.get('thuisploeg') or p.get('team1') or '')
    sc = wp._stand(p.get('eindstand') or p.get('score') or '')
    if not sc: return None
    thuis = bool(wp.VVV.search(t1))
    ht = wp._stand(p.get('ruststand') or p.get('half time score') or '')
    ts = re.sub(r'[^\d]', '', wp._ontlink(p.get('toeschouwers') or p.get('attendance') or '').split('(')[0])
    sr = re.sub(r'\s*\(.*?\)', '', _naam((p.get('scheidsrechter') or p.get('referee') or '').replace('Arbiter:', ''))).strip()
    def goals(veld, vvv):
        return [{'m': minuut(mi), 'naam': _naam_uit_regel(n, p.get(veld) or ''), 'vvv': vvv, 'f': so}
                for n, mi, so in wp._goals(p.get(veld) or '', True)]
    uit = {'bron': 'Wikipedia', 'url': url, 'vvv_thuis': thuis, 'thuis': sc[0], 'uit': sc[1], 'ht': ht or (None, None),
           'a': int(ts) if ts and int(ts) > 0 else None, 'rf': sr or None,
           'goals': goals('doelpuntenthuis', thuis) + goals('doelpuntenuit', not thuis),
           'kaarten': [], 'wissels': [], 'basis': [], 'bank': []}
    kant = 'thuis' if thuis else 'uit'
    for k in range(1, 12):
        v = p.get(f'{kant}speler{k}') or ''
        if not v: continue
        delen = re.split(r'\{\{\s*Wissel uit-in\s*\|\s*([^}|]*)[^}]*\}\}', v)
        basis = _naam(delen[0])
        uit['basis'].append({'naam': basis})
        kaarten_van(delen[0], basis, uit)
        if len(delen) >= 3:
            inv = _naam(delen[2]); m_ = minuut(delen[1])
            uit['wissels'].append({'m': m_, 'in': inv, 'uit': basis})
            uit['bank'].append({'naam': inv, 'in': True, 'uit': False})
            kaarten_van(delen[2], inv, uit)
    # kaarten van de tegenstander
    for k in range(1, 12):
        v = p.get(f"{'uit' if thuis else 'thuis'}speler{k}") or ''
        for deel in re.split(r'\{\{\s*Wissel uit-in[^}]*\}\}', v):
            if deel.strip(): kaarten_van(deel, _naam(deel), uit, vvv=False)
    return uit


def _naam_uit_regel(korte, veld):
    """Wikipedia-doelpunten tonen vaak de korte naam; zoek de linkdoel-naam erbij."""
    for doel, toon in re.findall(r'\[\[([^|\]]+)\|?([^\]]*)\]\]', veld):
        if kaal(toon or doel) == kaal(korte) or kaal(doel) == kaal(korte):
            return re.sub(r'\s*\(.*?\)', '', doel).strip()
    return korte


def kaarten_van(tekst, naam, uit, vvv=True):
    for sj, args in re.findall(r'\{\{\s*(Gele kaart|Rode kaart)\s*((?:\|[^{}]*)?)\}\}', tekst):
        a = [x.strip() for x in args.split('|')[1:] if x.strip()]
        if sj == 'Gele kaart' and a:
            uit['kaarten'].append({'m': minuut(a[0]), 'naam': naam, 'vvv': vvv, 'k': 'y'})
        elif sj == 'Rode kaart':
            if len(a) >= 3 and a[0] == '2':          # {{Rode kaart|2|geel|rood}}: tweede gele kaart
                uit['kaarten'].append({'m': minuut(a[1]), 'naam': naam, 'vvv': vvv, 'k': 'y'})
                uit['kaarten'].append({'m': minuut(a[2]), 'naam': naam, 'vvv': vvv, 'k': 'yr'})
            elif a:
                uit['kaarten'].append({'m': minuut(a[-1]), 'naam': naam, 'vvv': vvv, 'k': 'r'})


# ---------------------------------------------------------------- clubverslag (vvv-venlo.nl)
CLUB = 'https://www.vvv-venlo.nl'
OPNIEUW = 75             # exitcode: nog geen (tweede) bron, binnen het venster; de workflow probeert het in dezelfde run opnieuw
MAANDEN = {m: i + 1 for i, m in enumerate('januari februari maart april mei juni juli augustus september oktober november december'.split())}


class _Tekst(HTMLParser):
    """HTML → platte tekst met een regel per blok (p, br, li, h1-h6, div)."""
    BLOK = {'p', 'br', 'li', 'div', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'tr', 'section', 'article'}

    def __init__(self):
        super().__init__(); self.d = []; self.skip = 0
    def handle_starttag(self, tag, a):
        if tag in ('script', 'style'): self.skip += 1
        if tag in self.BLOK: self.d.append('\n')
    def handle_endtag(self, tag):
        if tag in ('script', 'style'): self.skip = max(0, self.skip - 1)
        if tag in self.BLOK: self.d.append('\n')
    def handle_data(self, s):
        if not self.skip: self.d.append(s)


def html_tekst(h):
    p = _Tekst(); p.feed(h)
    return [re.sub(r'\s+', ' ', r.replace('\xa0', ' ')).strip() for r in ''.join(p.d).split('\n') if r.strip()]


def haal_tekst(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return r.read().decode('utf-8', 'replace')


def _min(s, extra):
    """Minuut uit het clubverslag: een kaal getal; de schrijfwijze (90+2) komt van de andere bron."""
    return (None, int(s) + int(extra or 0))


def _splits(s, scheiders):
    """Splitst op de tekens in scheiders, maar niet binnen haakjes."""
    delen, diep, huidig = [], 0, ''
    for ch in s:
        if ch == '(': diep += 1
        elif ch == ')': diep -= 1
        if diep == 0 and ch in scheiders: delen.append(huidig); huidig = ''
        else: huidig += ch
    return delen + [huidig]


def _speler(tok):
    """'Naam' of 'Naam (59. Invaller)' of 'Naam (59. Invaller (80. Tweede))' → (basis, [(minuut, in, uit), ...])."""
    m = re.match(r'^(.*?)\s*\((.*)\)\s*$', tok.strip())
    if not m: return tok.strip(), []
    naam, inner = m.group(1).strip(), m.group(2)
    w = re.match(r'^(\d+)(?:\+(\d+))?\.\s*(.+)$', inner.strip())
    if not w: return naam, []
    nxt_naam, vervolg = _speler(w.group(3))
    return naam, [(_min(w.group(1), w.group(2)), nxt_naam, naam)] + vervolg


def club_parse(regels, url, titel='', reden=None):
    """Regels van een clubverslag → dezelfde vorm als espn()/wikipedia(); None als de vaste blokken ontbreken.
    Blokken: kopregel 'Thuis – Uit: 6-2 (2-1)', doelpuntenlijst 'minuut. Naam stand', 'Opstelling VVV-Venlo: ...'.
    reden: lijst waarin bij None kort de reden komt (voor de log van club())."""
    def nee(t):
        if reden is not None: reden.append(t)
        return None
    kop = None
    for k, r in enumerate(regels):
        m = re.match(r'^\**\s*(.+?)\s+[–—]\s+(.+?)\s*:\s*(\d+)\s*-\s*(\d+)\s*(?:\(\s*(\d+)\s*-\s*(\d+)\s*\))?\s*\**$', r)
        if m: kop = (k, m); break
    if not kop: return nee('geen uitslagregel "Thuis – Uit: x-y"')
    k0, m = kop
    thuis, uit, sh, su = m.group(1).strip(' *'), m.group(2).strip(' *'), int(m.group(3)), int(m.group(4))
    vvv_thuis = 'vvv' in thuis.lower()
    if vvv_thuis == ('vvv' in uit.lower()): return nee('VVV niet (of twee keer) in de uitslagregel')
    out = {'bron': 'vvv-venlo.nl', 'url': url, 'titel': titel, 'thuis_naam': thuis, 'uit_naam': uit, 'vvv_thuis': vvv_thuis,
           'thuis': sh, 'uit': su, 'ht': (int(m.group(5)), int(m.group(6))) if m.group(5) else (None, None),
           'a': None, 'rf': None, 'goals': [], 'kaarten': [], 'wissels': [], 'basis': [], 'bank': []}
    ph = pu = 0
    for r in regels[k0 + 1:]:
        g = re.match(r'^(\d{1,3})(?:\+(\d{1,2}))?\.\s+(.+?)\s+(\d+)-(\d+)$', r)
        if not g: continue
        h, a = int(g.group(4)), int(g.group(5))
        if (h, a) == (ph + 1, pu): thuis_scoort = True
        elif (h, a) == (ph, pu + 1): thuis_scoort = False
        else: return nee(f'doelpuntenlijst loopt niet op bij {h}-{a}')   # stand loopt niet netjes op: niet vertrouwen
        ph, pu = h, a
        out['goals'].append({'m': _min(g.group(1), g.group(2)), 'naam': g.group(3).strip(), 'vvv': thuis_scoort == vvv_thuis, 'f': None})
    if (ph, pu) != (sh, su): return nee(f'doelpuntenlijst ({ph}-{pu}) klopt niet met de uitslag ({sh}-{su})')
    for k, r in enumerate(regels[k0 + 1:]):
        if re.match(r'^\**\s*Opstelling\s+VVV', r, re.I):
            tekst = r.split(':', 1)[1].strip() if ':' in r else ''
            if not tekst.strip(' *'):
                rest = regels[k0 + 1 + k + 1:]; tekst = rest[0] if rest else ''
            tekst = tekst.strip(' *.')
            for groep in _splits(tekst, ';'):
                if ':' in re.sub(r'\([^)]*\)', '', groep): groep = groep.rsplit(':', 1)[1]
                for tok in _splits(groep, ','):
                    if not tok.strip(): continue
                    naam, wissels = _speler(tok)
                    out['basis'].append({'naam': naam})
                    for mm, i, u in wissels: out['wissels'].append({'m': mm, 'in': i, 'uit': u})
            break
    return out


CLUB_MAX_LINKS = 12      # zoveel nieuwsberichten van het overzicht worden hoogstens bekeken
_MND_KORT = {'jan': 1, 'feb': 2, 'mrt': 3, 'maa': 3, 'apr': 4, 'mei': 5, 'jun': 6, 'jul': 7, 'aug': 8, 'sep': 9, 'okt': 10, 'oct': 10,
             'nov': 11, 'dec': 12}
_ISO = r'(\d{4})-(\d{2})-(\d{2})'


def _iso_dag(t):
    m = re.search(_ISO, t or '')
    try: return datetime(int(m.group(1)), int(m.group(2)), int(m.group(3))).date() if m else None
    except ValueError: return None


def club_datum(h, regels):
    """Publicatiedatum van een nieuwsbericht op vvv-venlo.nl, in volgorde van betrouwbaarheid:
    1. <meta property="article:published_time"> (of itemprop/name datePublished, name="date");
    2. JSON-LD "datePublished";
    3. <time datetime="..."> (het eerste);
    4. een element met "date" in de klasse (nu: <div class="title-date"><span>19 December 2026</span>, ná het menu, dus voorbij
       de eerste regels), en anders tekst in de eerste 60 regels: "zaterdag 19 december 2026", "19 december 2026", "19 dec. 2026", "19-12-2026", "19/12/2026", "19.12.2026".
    None als niets te vinden is. (De oude opmaak had alleen vorm 4 met een weekdag; 19-12-2026 bleek die niet meer te werken.)"""
    for m in re.finditer(r'<meta\b[^>]*>', h, re.I):
        tag = m.group(0)
        if re.search(r'(?:property|name|itemprop)\s*=\s*["\'](?:article:published_time|datePublished|date|og:published_time|pubdate)["\']', tag, re.I):
            c = re.search(r'content\s*=\s*["\']([^"\']+)', tag, re.I)
            dag = _iso_dag(c.group(1) if c else '')
            if dag: return dag
    m = re.search(r'"datePublished"\s*:\s*"([^"]+)"', h)
    if m and _iso_dag(m.group(1)): return _iso_dag(m.group(1))
    m = re.search(r'<time\b[^>]*\bdatetime\s*=\s*["\']([^"\']+)', h, re.I)
    if m and _iso_dag(m.group(1)): return _iso_dag(m.group(1))
    # een element met "date" in de klasse (clubsite 19-12-2026: <div class="title-date"><span>19 December 2026</span>), dan de tekst
    blok = [re.sub(r'<[^>]+>', ' ', b) for b in re.findall(r'<(?:div|span|p|small|time)\b[^>]*class\s*=\s*["\'][^"\']*date[^"\']*["\'][^>]*>(.*?)</(?:div|span|p|small|time)>', h, re.I | re.S)]
    return _tekst_datum([re.sub(r'\s+', ' ', b).strip() for b in blok] + regels[:60])


def _tekst_datum(regels):
    for r in regels:
        m = re.search(r'\b(\d{1,2})\s+([A-Za-z]{3,9})\.?\s+(\d{4})\b', r)
        if m:
            w_ = m.group(2).lower(); mnd = MAANDEN.get(w_) or _MND_KORT.get(w_) or (9 if w_ == 'sept' else None)
            if mnd:
                try: return datetime(int(m.group(3)), mnd, int(m.group(1))).date()
                except ValueError: pass
        m = re.search(r'\b(\d{1,2})[-/.](\d{1,2})[-/.](\d{4})\b', r)
        if m:
            try: return datetime(int(m.group(3)), int(m.group(2)), int(m.group(1))).date()
            except ValueError: pass
    return None


def club_opmaak(h):
    """Kort, veilig beeld van de opmaak rond de kop van een bericht, voor de log als er geen datum te vinden is: alleen tagnamen met
    class/datetime/property/itemprop/name (geen tekst), en de vorm (niet de inhoud) van datum-achtige stukjes tekst."""
    i = max(0, h.lower().find('<h1') - 1500)
    stuk = h[i:i + 4000]
    tags = []
    for m in re.finditer(r'<([a-zA-Z][a-zA-Z0-9]*)\b([^>]*)>', stuk):
        at = ' '.join(f'{a}="{v[:40]}"' for a, v in re.findall(r'\b(class|datetime|property|itemprop|name)\s*=\s*["\']([^"\']*)', m.group(2)))
        tags.append(f'<{m.group(1)}{" " + at if at else ""}>')
    metas = sorted({x for x in re.findall(r'<meta\b[^>]*(?:property|name|itemprop)\s*=\s*["\']([^"\']+)', h, re.I) if 'date' in x.lower() or 'time' in x.lower()})
    vormen = sorted({re.sub(r'\d', '9', x) for x in re.findall(r'\b\d{1,4}[-/. ][0-9A-Za-z]{1,9}\.?[-/. ]\d{2,4}\b', re.sub(r'<[^>]+>', ' ', stuk))})[:8]
    return [f'opmaak: {" ".join(tags[:40])[:900]}', f'meta met datum/tijd: {metas or "geen"}', f'datum-achtige tekst (vorm): {vormen or "geen"}',
            f'time-element: {"ja" if "<time" in h.lower() else "nee"}, JSON-LD datePublished: {"ja" if "datePublished" in h else "nee"}']


def club_links(index):
    """Links naar nieuwsberichten uit het nieuwsoverzicht van vvv-venlo.nl, in volgorde, zonder dubbele."""
    links = []
    for u in re.findall(r'href="((?:https://www\.vvv-venlo\.nl)?/nieuws/[^"#?]+)"', index):
        u = u if u.startswith('http') else CLUB + u
        if u.rstrip('/') != f'{CLUB}/nieuws' and u not in links: links.append(u)
    return links


def club_kies(fix, index, haal, opmaak=False):
    """Kiest het verslag van dit duel uit het nieuwsoverzicht (`index` = html, `haal(url)` → html). Een verslag telt alleen als de
    kop de juiste tegenstander en de juiste thuis/uit-verdeling heeft en de datum boven het verslag 0 tot 3 dagen na de speeldatum ligt
    (voorkomt het verslag van de heen- of terugwedstrijd). Geeft (verslag of None, logregels): per bekeken link waarom hij wel of niet
    telt. Zonder netwerk te testen (test_club.py)."""
    links = club_links(index)
    log = [f'club: {min(len(links), CLUB_MAX_LINKS)} van {len(links)} nieuwsberichten bekeken']
    speel = datetime.fromisoformat(fix['d']).date()
    opmaak_getoond = False          # opmaak=True: bij het eerste bericht zonder datum de opmaak rond de kop in de log (club_opmaak)
    for u in links[:CLUB_MAX_LINKS]:
        kort = u.rstrip('/').rsplit('/', 1)[-1][:60]
        try: h = haal(u)
        except Exception as ex: log.append(f'  {kort}: niet op te halen ({type(ex).__name__})'); continue
        regels = html_tekst(h)
        dag = club_datum(h, regels)
        if not dag:
            log.append(f'  {kort}: geen datum boven het bericht')
            if opmaak and not opmaak_getoond: opmaak_getoond = True; log.extend('    ' + x for x in club_opmaak(h))
            continue
        if not (0 <= (dag - speel).days <= 3): log.append(f'  {kort}: datum {dag:%d-%m-%Y} niet 0-3 dagen na het duel'); continue
        tm = re.search(r'<h1[^>]*>(.*?)</h1>', h, re.S)
        titel = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', tm.group(1))).strip() if tm else ''
        reden = []
        c = club_parse(regels, u, titel, reden)
        if not c: log.append(f'  {kort}: geen verslag te lezen ({reden[0] if reden else "onbekend"})'); continue
        tegen = c['uit_naam'] if c['vvv_thuis'] else c['thuis_naam']
        a, b = kaal(tegen), kaal(fix['o'])
        if c['vvv_thuis'] != bool(fix['h']): log.append(f'  {kort}: thuis/uit past niet ({c["thuis_naam"]} – {c["uit_naam"]})'); continue
        if not (a in b or b in a or difflib.SequenceMatcher(None, a, b).ratio() >= 0.8):
            log.append(f'  {kort}: tegenstander "{tegen}" past niet bij "{fix["o"]}"'); continue
        log.append(f'  {kort}: verslag gevonden ({c["thuis"]}-{c["uit"]})')
        return c, log
    log.append('  geen passend verslag')
    return None, log


def club(fix):
    """Zoekt het verslag van dit duel op vvv-venlo.nl/nieuws (zie club_kies) en schrijft in de log welke links zijn bekeken en
    waarom ze wel of niet tellen. None als het er niet staat, niet te lezen is of niet klopt."""
    try: index = haal_tekst(f'{CLUB}/nieuws')
    except Exception as ex: print(f'  club: nieuwsoverzicht niet bereikbaar ({type(ex).__name__})'); return None
    c, log = club_kies(fix, index, haal_tekst, opmaak=True)
    for r in log: print('  ' + r)
    return c


# ---------------------------------------------------------------- personen
class Personen:
    def __init__(self, d):
        self.P = d['players']
        sz = d['squad']['s']
        recent = {l[0] for m in d['matches'] if m['d'] >= f"{int(sz[:4]) - 1}-07-01" for l in m.get('lu') or []}
        self.kandidaten = {p['i'] for p in d['squad']['p']} | recent
        self.op_naam = {}
        for i, p in enumerate(self.P):
            self.op_naam.setdefault(kaal(p['n']), []).append(i)
            if p.get('fn'): self.op_naam.setdefault(kaal(p['fn']), []).append(i)
        self.nieuw = {}

    def zoek(self, naam):
        """naam → speler-index, of None. Exacte naam eerst (bij twee: de huidige selectie), dan achternaam + voorletter
        binnen de huidige selectie en spelers van vorig seizoen."""
        k = kaal(naam)
        if not k: return None
        hits = self.op_naam.get(k, [])
        if len(hits) == 1: return hits[0]
        hits = [i for i in hits if i in self.kandidaten]
        if len(hits) == 1: return hits[0]
        delen = k.split()
        c = [i for i in self.kandidaten if kaal(self.P[i]['n']).split()[-1:] == delen[-1:] and kaal(self.P[i]['n'])[:1] == k[:1]]
        if len(c) == 1: return c[0]
        c = [i for i in self.kandidaten if kaal(self.P[i]['n']).endswith(' ' + ' '.join(delen[1:])) and len(delen) > 1]
        return c[0] if len(c) == 1 else None


# ---------------------------------------------------------------- samenvoegen
def gelijk_min(a, b, marge=1):
    return a[1] is not None and b[1] is not None and abs(a[1] - b[1]) <= marge


def samenvoegen(fix, e, w, pers):
    """e = eerste bron (ESPN; bij oefenduels Wikipedia, zie oefenduels_invoeren.py), w = tweede bron."""
    WAARN.clear()
    ne = e.get('bron', 'ESPN')     # naam van de eerste bron in de meldingen
    h = 1 if e['vvv_thuis'] else 0
    bron_e, bron_w = (f"ESPN {fix['d']}" if e.get('bron', 'ESPN') == 'ESPN' else bron_van(e)['naam']), bron_van(w)['naam']
    if (e['thuis'], e['uit']) != (w['thuis'], w['uit']) or e['vvv_thuis'] != w['vvv_thuis']:
        meld(f"{fix['d']} {fix['o']}: uitslag verschilt ({ne} {e['thuis']}-{e['uit']}, {w['bron']} {w['thuis']}-{w['uit']}); niets ingevoerd")
        return None, []
    gf, ga = (e['thuis'], e['uit']) if h else (e['uit'], e['thuis'])
    v = {'d': fix['d'], 'c': fix['c'], 'h': h, 'o': fix['o'], 'gf': gf, 'ga': ga}
    if fix.get('t'): v['t'] = fix['t']
    if None not in e['ht'] and tuple(e['ht']) == tuple(w['ht']): v['ht'] = f"{e['ht'][0]}-{e['ht'][1]}"
    elif None not in w['ht'] or None not in e['ht']: meld(f"{fix['d']}: ruststand alleen in één bron of verschillend ({ne} {e['ht']}, {w['bron']} {w['ht']})")
    # toeschouwers: één bron is genoeg (besluit Dave 12-12-2026); bij verschil staat ESPN er voorlopig in en beslist de bouw
    # (twee bronnen met dezelfde waarde winnen, zie gezag.py), zodra er meer bronnen zijn
    if e['a'] or w['a']:
        v['a'] = e['a'] or w['a']
        WAARN['a'] = [{'bron': b, 'w': x} for b, x in ((bron_e, e['a']), (bron_w, w['a'])) if x]
        if e['a'] and w['a'] and e['a'] != w['a']: meld(f"{fix['d']}: toeschouwers verschillen: {ne} {e['a']}, {w['bron']} {w['a']}; voorlopig {ne}, de bouw kiest de waarde die twee bronnen geven")
        elif not (e['a'] and w['a']): meld(f"{fix['d']}: toeschouwers alleen bij {ne if e['a'] else w['bron']} ({v['a']}); ingevoerd (één bron is genoeg)")
    # scheidsrechter: één bron is genoeg (besluit Dave 14-12-2026); Wikipedia geeft meestal de volledige naam
    if e['rf'] or w['rf']:
        v['rf'] = w['rf'] or e['rf']
        if e['rf'] and w['rf'] and kaal(e['rf']) != kaal(w['rf']): meld(f"{fix['d']}: scheidsrechter {ne} {e['rf']}, {w['bron']} {w['rf']}; {w['bron']} ingevoerd")
        elif not (e['rf'] and w['rf']): meld(f"{fix['d']}: scheidsrechter alleen bij {w['bron'] if w['rf'] else ne} ({v['rf']}); ingevoerd (één bron is genoeg)")
    nieuwe = []

    def pid(naam_e, naam_w):
        """VVV-speler die in beide bronnen staat → persoons-ID (of een nieuwe persoon)."""
        i1, i2 = pers.zoek(naam_e), pers.zoek(naam_w)
        if i1 is not None and i1 == i2:
            # minstens één bron moet de volledige naam of de juiste voorletter + achternaam geven
            echt = kaal(pers.P[i1]['n'])
            if any(kaal(n) == echt or (kaal(n)[:1] == echt[:1] and kaal(n).split()[-1:] == echt.split()[-1:]) for n in (naam_e, naam_w)):
                return pers.P[i1]['id']
            meld(f"speler {naam_e} / {naam_w}: alleen op achternaam te koppelen aan {pers.P[i1]['n']}; niet ingevoerd")
            return None
        if i1 is None and i2 is None and kaal(naam_e) == kaal(naam_w):
            nid = re.sub(r'\s+', '-', kaal(naam_w))
            if nid not in pers.nieuw: pers.nieuw[nid] = naam_w; nieuwe.append((nid, naam_w))
            return nid
        if (i1 is None) != (i2 is None):
            i = i1 if i1 is not None else i2
            a, b = kaal(naam_e).split(), kaal(naam_w).split()
            # zelfde voornaam en (bijna) dezelfde achternaam: spelvariant (bijv. Hendrix / Hendrikx)
            if a[:1] == b[:1] and difflib.SequenceMatcher(None, ' '.join(a[1:]), ' '.join(b[1:])).ratio() >= 0.8:
                return pers.P[i]['id']
        return None

    # doelpunten
    eg, wg = sorted(e['goals'], key=lambda x: x['m'][1] or 0), list(w['goals'])
    ev, ok = [], len(eg) == len(wg) == gf + ga
    paren = []                         # (minuut ESPN, minuut andere bron) per doelpunt, in volgorde van ESPN
    for g in eg:
        kand = [x for x in wg if x['vvv'] == g['vvv'] and gelijk_min(x['m'], g['m'])]
        voorlopig = False
        if not kand:                   # minuut verschilt 2-3 minuten: ESPN voorlopig, de bouw beslist met meer bronnen (gezag.py)
            kand = sorted((x for x in wg if x['vvv'] == g['vvv'] and gelijk_min(x['m'], g['m'], marge=3)), key=lambda x: abs(x['m'][1] - g['m'][1]))
            voorlopig = bool(kand)
        if not kand: ok = False; break
        x = kand[0]; wg.remove(x)
        paren.append((g['m'][1], x['m'][1]))
        if voorlopig: meld(f"{fix['d']}: doelpunt {len(paren)} ({g['naam'] or x['naam']}): minuut verschilt, {ne} {g['m'][1]}', {w['bron']} {x['m'][1]}'; voorlopig {ne}, de bouw kiest de minuut die twee bronnen geven")
        item = {'m': (g['m'][0] or x['m'][0]) if voorlopig else (x['m'][0] or g['m'][0]), 'v': 1 if g['vvv'] else 0}
        if g['f'] or x['f']: item['f'] = g['f'] or x['f']
        if g['vvv'] and item.get('f') != 'ed':
            i = pid(g['naam'], x['naam'])
            if not i: ok = False; break
            item['id'] = i
        else:
            item['p'] = x['naam'] or g['naam']
        ev.append(item)
    if ok:
        th = ui = 0
        for item in ev:
            if (item['v'] == 1) == bool(h): th += 1
            else: ui += 1
            item['s'] = [th, ui]
        v['ev'] = ev
        WAARN['ev'] = [{'bron': bron_e, 'w': [p[0] for p in paren]}, {'bron': bron_w, 'w': [p[1] for p in paren]}]
    else:
        meld(f"{fix['d']}: doelpunten niet in beide bronnen gelijk ({ne} {[(g['m'][0], g['naam']) for g in e['goals']]}, "
             f"{w['bron']} {[(g['m'][0], g['naam']) for g in w['goals']]}); niet ingevoerd")

    # opstelling
    def zelfde(a, b):
        ia = pers.zoek(a)
        if (ia is not None and ia == pers.zoek(b)) or kaal(a) == kaal(b): return True
        x, y = kaal(a).split(), kaal(b).split()
        return x[:1] == y[:1] and difflib.SequenceMatcher(None, ' '.join(x[1:]), ' '.join(y[1:])).ratio() >= 0.8
    eb = set()
    for x in e['basis']:
        y = next((y for y in w['basis'] if zelfde(x['naam'], y['naam'])), None)
        eb.add(pid(x['naam'], y['naam']) if y else None)
    if len(eb) == 11 and len(e['basis']) == len(w['basis']) == 11 and None not in eb:
        lu = {i: {'id': i, 'basis': 1, 'goals': 0, 'geel': 0, 'rood': 0, 'wissel': ''} for i in eb}
        wissels_ok = True
        for x in e['wissels']:
            y = next((y for y in w['wissels'] if gelijk_min(y['m'], x['m']) and y['uit'] and x['uit'] and zelfde(x['uit'], y['uit'])), None)
            if not y: wissels_ok = False; continue
            inn, uitt = pid(x['in'], y['in']), pid(x['uit'], y['uit'])
            if not inn or uitt not in lu: wissels_ok = False; continue
            mw = y['m'][0] or x['m'][0]              # minuut van Wikipedia (rustwissel = 46)
            lu[uitt]['wissel'] = (lu[uitt]['wissel'] + '/' if lu[uitt]['wissel'] else '') + f"U{mw}"
            lu.setdefault(inn, {'id': inn, 'basis': 0, 'goals': 0, 'geel': 0, 'rood': 0, 'wissel': ''})
            lu[inn]['wissel'] = (f"I{mw}/" + lu[inn]['wissel']).rstrip('/') if lu[inn]['wissel'] else f"I{mw}"
        if len(e['wissels']) != len(w['wissels']): wissels_ok = False
        if not wissels_ok: meld(f"{fix['d']}: wissels niet in beide bronnen gelijk ({ne} {[(x['m'][0], x['in'], x['uit']) for x in e['wissels']]}, "
                                f"{w['bron']} {[(x['m'][0], x['in'], x['uit']) for x in w['wissels']]}); alleen de basis (zonder wissels) ingevoerd")
        if not wissels_ok:
            lu = {i: x for i, x in lu.items() if x['basis']}
            for x in lu.values(): x['wissel'] = ''
        for item in v.get('ev', []):
            if item.get('id') in lu: lu[item['id']]['goals'] += 1
        v['lu'] = list(lu.values())
    else:
        meld(f"{fix['d']}: basiself van VVV niet in beide bronnen gelijk; opstelling niet ingevoerd")

    # kaarten: één bron is genoeg (besluit Dave 19-12-2026); de andere bron controleert via de waarnemingen
    cd, waarn = kaarten(fix, e, w, pers)
    if cd:
        v['cd'] = cd
        if 'lu' in v:
            per = {l['id']: l for l in v['lu']}
            for k in cd:
                r = per.get(k.get('id'))
                if not r: continue
                if k['k'] in ('y', 'yr'): r['geel'] += 1
                else: r['rood'] = 1
    if waarn: WAARN['cd'] = waarn
    return v, nieuwe


def _kaart_item(x, pers, fix):
    """Kaart van een bron ({m, naam, vvv, k}) → de vorm van de wachtrij ({m, v, k, id|p}); None bij een onbekende VVV-speler."""
    item = {'m': x['m'][0] or (str(x['m'][1]) if x['m'][1] is not None else None), 'v': 1 if x['vvv'] else 0, 'k': x['k']}
    if x['vvv']:
        i = pers.zoek(x['naam'] or '')
        if i is None: meld(f"{fix['d']}: kaart van {x['naam']} ({x['m'][1]}'): speler niet gevonden; niet ingevoerd"); return None
        item['id'] = pers.P[i]['id']
    else:
        item['p'] = x['naam']
    return item


def kaarten(fix, e, w, pers):
    """Kaarten uit ESPN (e) en de tweede bron (w). Besluit Dave 19-12-2026: kaarten mogen op één bron rusten, net als toeschouwers en
    scheidsrechter; latere bronnen dienen als controle. ESPN gaat voor; geeft ESPN geen kaarten, dan de tweede bron. Een kaart van de
    tweede bron die bij een kaart van ESPN past (zelfde ploeg, minuut ±1, zelfde speler), krijgt dezelfde sleutel, zodat beide bronnen
    in de waarnemingen gelijk tellen. Een bron zonder kaarten (het clubverslag noemt ze nooit) is geen waarneming.
    → (kaarten in de vorm van de wachtrij, waarnemingen [{bron, w: kaartsleutels}])"""
    bron_e = f"ESPN {fix['d']}"
    e_cd = [c for c in (_kaart_item(x, pers, fix) for x in e['kaarten']) if c]
    # tweede bron: pas elke kaart aan een kaart van ESPN als die erbij past, anders in eigen vorm
    w_items, gebruikt = [], set()
    for y in (w or {}).get('kaarten') or []:
        eigen = _kaart_item(y, pers, fix) if not y['vvv'] or pers.zoek(y['naam'] or '') is not None else None
        paar = next((c for n, c in enumerate(e_cd) if n not in gebruikt and c['v'] == (1 if y['vvv'] else 0)
                     and gelijk_min((None, gz.minuut_getal(c['m'])), y['m'])
                     and ((eigen or {}).get('id') == c.get('id') if y['vvv'] else gz._achternaam(y['naam']) == gz._achternaam(c.get('p')))), None)
        if paar is not None:
            gebruikt.add(next(n for n, c in enumerate(e_cd) if c is paar))
            if paar['k'] == 'r' and y['k'] == 'yr': paar['k'] = 'yr'          # de tweede bron noemt het een tweede gele kaart
        w_items.append(paar or eigen or {'m': y['m'][0], 'v': 1 if y['vvv'] else 0, 'k': y['k'], 'p': y['naam']})
    waarn = []
    if e_cd: waarn.append({'bron': bron_e, 'w': gz.kaarten_w(e_cd)})
    if w_items: waarn.append({'bron': bron_van(w)['naam'], 'w': gz.kaarten_w(w_items)})
    cd = e_cd or [c for c in w_items if c.get('id') or not c['v']]
    if cd and len(waarn) == 1:
        meld(f"{fix['d']}: {len(cd)} kaart(en) alleen bij {'ESPN' if e_cd else w['bron']}; ingevoerd (één bron is genoeg, besluit Dave 19-12-2026)")
    elif len(waarn) == 2 and waarn[0]['w'] != waarn[1]['w']:
        meld(f"{fix['d']}: kaarten verschillen (ESPN {len(e_cd)}, {w['bron']} {len(w_items)}); voorlopig ESPN, latere bronnen controleren")
    return cd, waarn



# ---------------------------------------------------------------- aanvullen met Wikipedia
def _lu_dicts(m, players):
    """Opstelling uit data.json ([speler-index, basis, goals, geel, rood, wissel]) → de vorm van de wachtrij (persoons-ID's)."""
    uit = []
    for r in m.get('lu') or []:
        r = list(r) + [None, 0, 0, 0, 0, ''][len(r):]
        uit.append({'id': players[r[0]]['id'], 'basis': r[1], 'goals': r[2], 'geel': r[3], 'rood': r[4], 'wissel': r[5]})
    return uit


def _cd_dicts(m, players):
    """Kaarten uit data.json ({m, v, k, i?, p?}) → de vorm van de wachtrij (persoons-ID's)."""
    uit = []
    for k in m.get('cd') or []:
        x = {a: b for a, b in k.items() if a != 'i'}
        if 'i' in k: x['id'] = players[k['i']]['id']
        uit.append(x)
    return uit


def aanvulling(m, d, pers):
    """Duel dat met het clubverslag is ingevoerd: haal wat het verslag niet geeft (kaarten, toeschouwers, scheidsrechter, en wat
    ESPN en het verslag niet gelijk hadden) uit ESPN + Wikipedia, alleen wat die twee gelijk geven. → (velden, nieuwe personen,
    bronnen) of None als er nog niets te halen valt."""
    fix = {'d': m['d'], 'o': m['o'], 'h': m['h'], 'c': m['c'], 't': m.get('t'),
           'n': f"VVV-Venlo - {m['o']}" if m['h'] else f"{m['o']} - VVV-Venlo"}
    w = wikipedia(fix)
    e = espn(fix)
    if not w:
        print('  Wikipedia: nog niet bijgewerkt')
        # kaarten mogen op één bron rusten (besluit Dave 19-12-2026): ontbreken ze nog, neem dan die van ESPN alvast
        if not e or m.get('cd') or not e['kaarten']: return None
        del MELDINGEN[:]; WAARN.clear()
        cd, wn = kaarten(fix, e, None, pers)
        if not cd: return None
        WAARN['cd'] = wn
        v, nieuwe, w = {'cd': cd}, [], None
    else:
        if not e: return None
        del MELDINGEN[:]
        v, nieuwe = samenvoegen(fix, e, w, pers)
        if not v: return None
    vel = {k: v[k] for k in ('a', 'rf', 'ht') if v.get(k) and not m.get(k)}
    if v.get('ev') and not m.get('ev'): vel['ev'] = v['ev']
    controle = False
    if v.get('cd') and not m.get('cd'): vel['cd'] = v['cd']
    elif m.get('cd') and 'kaarten' in (m.get('een_bron_velden') or []) and len(WAARN.get('cd') or []) == 2:
        # controle van kaarten uit één bron: de kaarten van de site, met wat ESPN en Wikipedia elk gaven (de bouw telt de bronnen)
        vel['cd'] = _cd_dicts(m, d['players']); controle = True
    if m.get('lu') and (('cd' in vel and not controle) or 'ev' in vel):          # kaarten en doelpunten ook in de opstelling
        lu = _lu_dicts(m, d['players']); per = {x['id']: x for x in lu}
        if 'cd' in vel and not controle:
            for x in lu: x['geel'] = x['rood'] = 0
            for k in vel['cd']:
                if k['v'] == 1 and k.get('id') in per:
                    if k['k'] in ('y', 'yr'): per[k['id']]['geel'] += 1
                    else: per[k['id']]['rood'] = 1
        if 'ev' in vel:
            for x in lu: x['goals'] = 0
            for g in vel['ev']:
                if g.get('id') in per: per[g['id']]['goals'] += 1
        vel['lu'] = lu
    waarn = {k: [dict(x) for x in lijst] for k, lijst in WAARN.items()}
    if not vel and not waarn: return None
    bronnen = [{'naam': f"ESPN {fix['d']}", 'url': e['url']}] + ([bron_van(w)] if w else [])
    return vel, nieuwe, bronnen, fix, waarn


def bron_van(x):
    if x['bron'] == 'Wikipedia':     # paginatitel uit de url (na /wiki/; de titel kan zelf een / bevatten, bijv. "… 2026/27")
        titel = urllib.parse.unquote(x['url'].split('/wiki/', 1)[-1]).replace('_', ' ')
        return {'naam': f"Wikipedia – {titel}", 'url': x['url']}
    return {'naam': f"{aftrap.CLUB_BRON} – {x.get('titel') or 'wedstrijdverslag'}", 'url': x['url']}


# ---------------------------------------------------------------- hoofdprogramma
def main():
    droog = '--droog' in sys.argv
    forceer = sys.argv[sys.argv.index('--datum') + 1] if '--datum' in sys.argv else None
    d = json.load(open(DATA, encoding='utf-8'))
    rij = json.load(open(WACHTRIJ, encoding='utf-8'))
    nu = datetime.now(TZ)
    if forceer: te_doen = [f for f in d.get('fixtures', []) if f['d'] == forceer and not f.get('af')]
    else: te_doen = aftrap.wachtend(d, rij, nu)          # invoertijd = een uur na afloop (aftrap.py)
    aan_te_vullen = aftrap.aanvullend(d, rij, nu) if not forceer else \
        ([m for m in d['matches'] if m['d'] == forceer] if droog else [])    # --datum --droog: ook de aanvulling tonen (ter controle)
    if forceer and not te_doen:          # al gespeeld en uit het programma: maak het programma-item na (controle)
        m = next((m for m in d['matches'] if m['d'] == forceer), None)
        if m: te_doen.append({'d': m['d'], 'o': m['o'], 'h': m['h'], 'c': m['c'], 't': m.get('t'),
                              'n': f"VVV-Venlo - {m['o']}" if m['h'] else f"{m['o']} - VVV-Venlo"})
    if not te_doen and not aan_te_vullen: print('geen gespeelde, nog niet ingevoerde wedstrijden'); return
    pers = Personen(d)
    nieuw_items = []
    nr = max((int(w['id'][1:]) for w in rij['wijzigingen'] if re.match(r'w\d+$', w['id'])), default=0)
    op = nu.strftime('%Y-%m-%dT%H:%M')

    def personen_items(nieuwe, bronnen, f):
        nonlocal nr
        for nid, naam in nieuwe:
            nr += 1
            nieuw_items.append({'id': f'w{nr:04d}', 'type': 'nieuwe_persoon', 'doel': nid, 'label': naam,
                                'velden': {'n': naam, 'rol': 'speler'}, 'bronnen': bronnen, 'door': 'automatisch',
                                'samenvatting': [f'nieuwe speler, in beide bronnen bij {f["n"]} ({f["d"]})'], 'op': op, 'status': 'nieuw'})

    # fase 1: ESPN + clubverslag (snel); staat Wikipedia er al, dan ESPN + Wikipedia in één keer (die geeft ook kaarten)
    opnieuw = []          # duels zonder (tweede) bron die nog binnen het venster voor extra pogingen vallen (aftrap.opnieuw_proberen)
    for f in te_doen:
        print(f"{f['d']} {f['n']}")
        del MELDINGEN[:]
        e = espn(f)
        if not e:
            print('  ESPN: nog geen eindstand')
            if not forceer and aftrap.opnieuw_proberen(f, nu): opnieuw.append(f)
            continue
        print(f"  ESPN: eindstand {e['thuis']}-{e['uit']}")
        w = wikipedia(f)
        c = None if w else club(f)
        if c and (c['thuis'], c['uit'], c['vvv_thuis']) != (e['thuis'], e['uit'], e['vvv_thuis']):
            meld(f"{f['d']} {f['o']}: clubverslag geeft {c['thuis']}-{c['uit']}, ESPN {e['thuis']}-{e['uit']}; clubverslag genegeerd"); c = None
        tweede = w or c
        if not tweede:
            print('  noch Wikipedia noch clubverslag geeft de uitslag; niets ingevoerd (twee-bronnenregel)')
            if not forceer and aftrap.opnieuw_proberen(f, nu): opnieuw.append(f)
            continue
        v, nieuwe = samenvoegen(f, e, tweede, pers)
        if not v: continue
        bronnen = [{'naam': f"ESPN {f['d']}", 'url': e['url']}, bron_van(tweede)]
        personen_items(nieuwe, bronnen, f)
        nr += 1
        sam = [f"{f['n']} {v['gf'] if v['h'] else v['ga']}-{v['ga'] if v['h'] else v['gf']} (tweede bron: {tweede['bron']})"] + \
              [f"{k}: {'ja' if k in v else 'nee'}" for k in ('ht', 'a', 'rf', 'ev', 'lu', 'cd')]
        nieuw_items.append({'id': f'w{nr:04d}', 'type': 'nieuwe_wedstrijd', 'doel': f"{f['d']}|{f['o']}", 'label': f['n'],
                            'velden': v, 'bronnen': bronnen, 'door': 'automatisch', 'samenvatting': sam + MELDINGEN[:],
                            **({'waarnemingen': {k: [dict(x) for x in lijst] for k, lijst in WAARN.items()}} if WAARN else {}),
                            'op': op, 'status': 'nieuw'})
        print('  ingevoerd:', ', '.join(sam))

    # fase 2: een duel dat met het clubverslag is ingevoerd, aanvullen zodra Wikipedia is bijgewerkt
    for m in aan_te_vullen:
        print(f"aanvullen {m['d']} {m['o']}")
        r = aanvulling(m, d, pers)
        if not r: continue
        vel, nieuwe, bronnen, f, waarn = r
        personen_items(nieuwe, bronnen, f)
        nr += 1
        sam = [f"aanvulling na het clubverslag: {', '.join(k for k in vel if k != 'lu') or 'alleen waarnemingen van de bronnen (twee-bronnenregel)'}"] + MELDINGEN[:]
        nieuw_items.append({'id': f'w{nr:04d}', 'type': 'wedstrijd', 'doel': m['wid'], 'label': f['n'], 'velden': vel,
                            'bronnen': bronnen, 'door': 'automatisch', 'samenvatting': sam,
                            **({'waarnemingen': waarn} if waarn else {}), 'op': op, 'status': 'nieuw'})
        print('  aangevuld:', ', '.join(vel) or 'alleen waarnemingen')
    if droog:
        print(json.dumps(nieuw_items, ensure_ascii=False, indent=1)); return
    if nieuw_items:
        rij['wijzigingen'].extend(nieuw_items)
        with open(WACHTRIJ, 'w', encoding='utf-8') as fh:
            json.dump(rij, fh, ensure_ascii=False, indent=1); fh.write('\n')
        print(f'{len(nieuw_items)} item(s) in de wachtrij gezet')
    if opnieuw:      # de workflow probeert het binnen dezelfde run opnieuw (aftrap.NAPOGINGEN, aftrap.NAPOGING_PAUZE_MIN)
        print('opnieuw proberen:', ', '.join(f"{f['n']} {f['d']}" for f in opnieuw))
        sys.exit(OPNIEUW)


if __name__ == '__main__':
    main()
