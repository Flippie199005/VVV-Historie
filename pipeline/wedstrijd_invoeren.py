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
  kaarten      die in beide staan (zelfde speler, minuut ±1)
Wacht op Wikipedia zolang daar de uitslag nog niet staat. Draaien vanuit pipeline/:
  python3 wedstrijd_invoeren.py            alle gespeelde, nog niet ingevoerde duels
  python3 wedstrijd_invoeren.py --droog    alleen tonen wat er ingevoerd zou worden
  python3 wedstrijd_invoeren.py --datum 2026-12-08 --droog   ook een al ingevoerd duel (ter controle)
"""
import difflib, glob, json, os, re, sys, unicodedata, urllib.request
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
import wikipedia as wp

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'site', 'data.json')
WACHTRIJ = os.path.join(HERE, 'beheer', 'wijzigingen.json')
TZ = ZoneInfo('Europe/Amsterdam')
ESPN = 'https://site.api.espn.com/apis/site/v2/sports/soccer/{lg}/{wat}'
LIGA = ['ned.2', 'ned.1', 'ned.cup']
UA = {'User-Agent': 'VVV-Historie/1.0 (https://github.com/Flippie199005/VVV-Historie; wedstrijd_invoeren.py)'}
MELDINGEN = []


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
    return None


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
    h = 1 if e['vvv_thuis'] else 0
    if (e['thuis'], e['uit']) != (w['thuis'], w['uit']) or e['vvv_thuis'] != w['vvv_thuis']:
        meld(f"{fix['d']} {fix['o']}: uitslag verschilt (ESPN {e['thuis']}-{e['uit']}, Wikipedia {w['thuis']}-{w['uit']}); niets ingevoerd")
        return None, []
    gf, ga = (e['thuis'], e['uit']) if h else (e['uit'], e['thuis'])
    v = {'d': fix['d'], 'c': fix['c'], 'h': h, 'o': fix['o'], 'gf': gf, 'ga': ga}
    if fix.get('t'): v['t'] = fix['t']
    if None not in e['ht'] and tuple(e['ht']) == tuple(w['ht']): v['ht'] = f"{e['ht'][0]}-{e['ht'][1]}"
    elif None not in w['ht'] or None not in e['ht']: meld(f"{fix['d']}: ruststand alleen in één bron of verschillend (ESPN {e['ht']}, Wikipedia {w['ht']})")
    # toeschouwers: één bron is genoeg (besluit Dave 12-12-2026); bij verschil wint ESPN
    if e['a'] or w['a']:
        v['a'] = e['a'] or w['a']
        if e['a'] and w['a'] and e['a'] != w['a']: meld(f"{fix['d']}: toeschouwers ESPN {e['a']}, Wikipedia {w['a']}; ESPN ingevoerd")
        elif not (e['a'] and w['a']): meld(f"{fix['d']}: toeschouwers alleen bij {'ESPN' if e['a'] else 'Wikipedia'} ({v['a']}); ingevoerd (één bron is genoeg)")
    # scheidsrechter: één bron is genoeg (besluit Dave 14-12-2026); Wikipedia geeft meestal de volledige naam
    if e['rf'] or w['rf']:
        v['rf'] = w['rf'] or e['rf']
        if e['rf'] and w['rf'] and kaal(e['rf']) != kaal(w['rf']): meld(f"{fix['d']}: scheidsrechter ESPN {e['rf']}, Wikipedia {w['rf']}; Wikipedia ingevoerd")
        elif not (e['rf'] and w['rf']): meld(f"{fix['d']}: scheidsrechter alleen bij {'Wikipedia' if w['rf'] else 'ESPN'} ({v['rf']}); ingevoerd (één bron is genoeg)")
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
    for g in eg:
        kand = [x for x in wg if x['vvv'] == g['vvv'] and gelijk_min(x['m'], g['m'])]
        if not kand: ok = False; break
        x = kand[0]; wg.remove(x)
        item = {'m': x['m'][0] or g['m'][0], 'v': 1 if g['vvv'] else 0}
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
    else:
        meld(f"{fix['d']}: doelpunten niet in beide bronnen gelijk (ESPN {[(g['m'][0], g['naam']) for g in e['goals']]}, "
             f"Wikipedia {[(g['m'][0], g['naam']) for g in w['goals']]}); niet ingevoerd")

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
        if not wissels_ok: meld(f"{fix['d']}: wissels niet in beide bronnen gelijk (ESPN {[(x['m'][0], x['in'], x['uit']) for x in e['wissels']]}, "
                                f"Wikipedia {[(x['m'][0], x['in'], x['uit']) for x in w['wissels']]}); alleen de basis (zonder wissels) ingevoerd")
        if not wissels_ok:
            lu = {i: x for i, x in lu.items() if x['basis']}
            for x in lu.values(): x['wissel'] = ''
        for item in v.get('ev', []):
            if item.get('id') in lu: lu[item['id']]['goals'] += 1
        v['lu'] = list(lu.values())
    else:
        meld(f"{fix['d']}: basiself van VVV niet in beide bronnen gelijk; opstelling niet ingevoerd")

    # kaarten
    cd = []
    for x in e['kaarten']:
        y = next((y for y in w['kaarten'] if y['vvv'] == x['vvv'] and gelijk_min(y['m'], x['m'])
                  and (pers.zoek(y['naam']) == pers.zoek(x['naam']) if x['vvv'] else kaal(y['naam']).split()[-1:] == kaal(x['naam']).split()[-1:])), None)
        if not y: continue
        k = y['k'] if x['k'] == 'r' and y['k'] == 'yr' else x['k']
        item = {'m': y['m'][0] or x['m'][0], 'v': 1 if x['vvv'] else 0, 'k': k}
        if x['vvv']:
            i = pid(x['naam'], y['naam'])
            if not i: continue
            item['id'] = i
            if 'lu' in v:
                r = next((l for l in v['lu'] if l['id'] == i), None)
                if r:
                    if k == 'y': r['geel'] += 1
                    elif k == 'yr': r['geel'] += 1
                    else: r['rood'] = 1
        else:
            item['p'] = y['naam']
        cd.append(item)
    if cd: v['cd'] = cd
    if len(cd) < max(len(e['kaarten']), len(w['kaarten'])):
        meld(f"{fix['d']}: {max(len(e['kaarten']), len(w['kaarten'])) - len(cd)} kaart(en) niet in beide bronnen; niet ingevoerd")
    return v, nieuwe


# ---------------------------------------------------------------- hoofdprogramma
def main():
    droog = '--droog' in sys.argv
    forceer = sys.argv[sys.argv.index('--datum') + 1] if '--datum' in sys.argv else None
    d = json.load(open(DATA, encoding='utf-8'))
    rij = json.load(open(WACHTRIJ, encoding='utf-8'))
    al = {f"{w['velden'].get('d')}|{w['velden'].get('o')}" for w in rij['wijzigingen']
          if w.get('type') == 'nieuwe_wedstrijd' and w.get('status') in ('nieuw', 'verwerkt')}
    gespeeld = {(m['d'], m['o']) for m in d['matches']}
    nu = datetime.now(TZ)
    te_doen = []
    for f in d.get('fixtures', []):
        if f.get('af'): continue
        if forceer:
            if f['d'] == forceer: te_doen.append(f)
            continue
        aftrap = datetime.fromisoformat(f"{f['d']}T{f.get('t') or '20:00'}").replace(tzinfo=TZ)
        if nu < aftrap + timedelta(hours=2, minutes=15): continue          # nog niet afgelopen
        if (f['d'], f['o']) in gespeeld or f"{f['d']}|{f['o']}" in al: continue
        te_doen.append(f)
    if forceer and not te_doen:          # al gespeeld en uit het programma: maak het programma-item na (controle)
        m = next((m for m in d['matches'] if m['d'] == forceer), None)
        if m: te_doen.append({'d': m['d'], 'o': m['o'], 'h': m['h'], 'c': m['c'], 't': m.get('t'),
                              'n': f"VVV-Venlo - {m['o']}" if m['h'] else f"{m['o']} - VVV-Venlo"})
    if not te_doen: print('geen gespeelde, nog niet ingevoerde wedstrijden'); return
    pers = Personen(d)
    nieuw_items = []
    nr = max((int(w['id'][1:]) for w in rij['wijzigingen'] if re.match(r'w\d+$', w['id'])), default=0)
    for f in te_doen:
        print(f"{f['d']} {f['n']}")
        e = espn(f)
        if not e: print('  ESPN: nog geen eindstand'); continue
        w = wikipedia(f)
        if not w: print('  Wikipedia: nog geen uitslag; volgende run opnieuw'); continue
        v, nieuwe = samenvoegen(f, e, w, pers)
        if not v: continue
        bronnen = [{'naam': f"ESPN {f['d']}", 'url': e['url']}, {'naam': f"Wikipedia – {os.path.basename(w['url']).replace('_', ' ')}", 'url': w['url']}]
        op = nu.strftime('%Y-%m-%dT%H:%M')
        for nid, naam in nieuwe:
            nr += 1
            nieuw_items.append({'id': f'w{nr:04d}', 'type': 'nieuwe_persoon', 'doel': nid, 'label': naam,
                                'velden': {'n': naam, 'rol': 'speler'}, 'bronnen': bronnen, 'door': 'automatisch',
                                'samenvatting': [f'nieuwe speler, in beide bronnen bij {f["n"]} ({f["d"]})'], 'op': op, 'status': 'nieuw'})
        nr += 1
        sam = [f"{f['n']} {v['gf'] if v['h'] else v['ga']}-{v['ga'] if v['h'] else v['gf']}"] + \
              [f"{k}: {'ja' if k in v else 'nee'}" for k in ('ht', 'a', 'rf', 'ev', 'lu', 'cd')]
        nieuw_items.append({'id': f'w{nr:04d}', 'type': 'nieuwe_wedstrijd', 'doel': f"{f['d']}|{f['o']}", 'label': f['n'],
                            'velden': v, 'bronnen': bronnen, 'door': 'automatisch', 'samenvatting': sam + MELDINGEN[:],
                            'op': op, 'status': 'nieuw'})
        print('  ingevoerd:', ', '.join(sam))
    if droog:
        print(json.dumps(nieuw_items, ensure_ascii=False, indent=1)); return
    if nieuw_items:
        rij['wijzigingen'].extend(nieuw_items)
        with open(WACHTRIJ, 'w', encoding='utf-8') as fh:
            json.dump(rij, fh, ensure_ascii=False, indent=1); fh.write('\n')
        print(f'{len(nieuw_items)} item(s) in de wachtrij gezet')


if __name__ == '__main__':
    main()
