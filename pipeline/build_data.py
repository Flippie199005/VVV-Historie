"""Build one consistent dataset (data.json) for the VVV history website."""
import sys, os, re, json, collections, unicodedata
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo
import openpyxl
import herkomst as _hk   # chat C: herkomst van een bron (twee-bronnenregel)
import overlijden as _ovl   # chat C: onvolledige sterfdatum (dj)
import beheer_laag, berekende_stand   # beheerlaag (chat C): amateur_overlay voor de brondata van de amateurtijd, toepassen() later

sys.argv = ['x', 'hist_all.txt']
exec(open('compare.py').read().split("if __name__")[0])
exec(open('wf3.py').read())
judge, confirm_att, confirm_sv, WF = setup(H, TM, same_person, surname, parse_sv, norm)
for a in afw:
    a['wf'], a['oordeel'] = judge(a)

if not os.path.exists('base_v1.xlsx'): sys.exit('base_v1.xlsx ontbreekt: draai eerst build.py (UPDATE.md, 0. Werkmap)')
wb = openpyxl.load_workbook('base_v1.xlsx')
LEVEL = {r[0]: r[1] for r in wb['Controle per seizoen'].iter_rows(min_row=2, values_only=True) if r[0] and '-' in str(r[0])}
LEVEL.setdefault('2026-2027', 'Eerste Divisie')
LABEL = {'1958-1959': 'Bekerwinnaar', '1992-1993': 'Kampioen', '2008-2009': 'Kampioen', '2016-2017': 'Kampioen',
         '1966-1967': 'Promotie', '2006-2007': 'Promotie'}
for s in ['1961-1962', '1965-1966', '1967-1968', '1978-1979', '1988-1989', '1991-1992', '1993-1994', '2007-2008', '2012-2013']:
    LABEL[s] = 'Degradatie'
PERIODE = ['1975-1976', '1981-1982', '1982-1983', '1983-1984', '1984-1985', '1990-1991', '1994-1995', '2003-2004', '2004-2005', '2013-2014', '2008-2009']   # 2008-09: 2e periode (Wikipedia Eerste Divisie 2008-09; FC Update 10-10-2008 'Tweede periodetitel prooi voor VVV Venlo')
_RANK = {'eredivisie': 4, 'eerste divisie': 3, 'tweede divisie': 2, 'hoofdklasse': 2, '1e klasse': 1}
def _rk(lv):
    l = str(lv).lower()
    return next((v for k, v in _RANK.items() if l.startswith(k)), None)
_ks = sorted(LEVEL)
for a, b in zip(_ks, _ks[1:]):
    ra, rb = _rk(LEVEL[a]), _rk(LEVEL[b])
    if ra is None or rb is None or ra == rb: continue
    cur = LABEL.get(a)
    if rb > ra and cur not in ('Kampioen', 'Promotie'): LABEL[a] = (cur + '|' if cur else '') + 'Promotie'
    if rb < ra and cur != 'Degradatie': LABEL[a] = 'Degradatie'
for s in PERIODE:
    LABEL[s] = (LABEL[s] + '|' if s in LABEL else '') + 'Periodetitel'

# Intertoto 1961 en 1978: zomertoernooi, niet door de UEFA georganiseerd (die nam het pas in 1995 over) → oefenduel met
# soort toernooi; telt nergens mee als officieel (besluit Dave 28-12-2026, vervangt "Intertoto telt als officieel Europees"; fmt 4)
TYPE = {'Competitie': 'C', 'KNVB Beker': 'B', 'Play-offs/Nacompetitie': 'P', 'Nacompetitie Europees voetbal': 'P',
        'Intertoto': 'V', 'Europees voetbal': 'V'}
ZOMER = 'Zomertoernooi (Intertoto)'
ZOMER_NOTE = 'Zomertoernooi, niet door de UEFA georganiseerd; telt niet mee.'
ZOMER_DATA = {}   # datum → jaar, gevuld bij het inlezen; toegepast vlak voor beheer_laag.toepassen
def _zomer(rec, jaar):
    rec['soort'], rec['toernooi'] = 'toernooi', ZOMER
    rec['note'] = f'Intertoto {jaar}' + (', groep 10' if jaar == 1978 else '') + '. ' + ZOMER_NOTE + ((' ' + rec['note']) if rec.get('note') else '')
TYPENAME = {'V': 'Oefenduel', 'C': 'Competitie', 'B': 'KNVB Beker', 'P': 'Play-offs/nacompetitie', 'X': 'Niet meegeteld',
            'R': 'Regionale beker'}   # R: officiële beker van een regionale bond, geen KNVB-beker (Limburgse beker 1916; besluit Dave 30-12-2026)

# ---------- players ----------
def fix_link_name(t):
    t = re.sub(r"(?<=[a-zà-ÿ])(?=(van|de|den|der|te|ter|El|Da|'t)\b)", ' ', t)
    return re.sub(r'^--\s*', '', t).strip()
BIRTH = {}
for line in open('players_bd.txt', encoding='utf-8').read().splitlines():
    href, names = line.split('~', 1)
    bd = href.rstrip('/').split('/')[-1]
    raw = re.sub(r'^--\s*', '', names.split('|')[0]).strip()
    for nm in {fix_link_name(raw), raw}:
        if re.match(r'\d{2}-\d{2}-\d{4}$', bd) and not bd.endswith('1900'):
            dd, mm, yy = bd.split('-'); BIRTH[nm] = f'{yy}-{mm}-{dd}'
        else:
            BIRTH.setdefault(nm, None)

players = {}      # name -> id
plist = []
PKEY = {}
def zoek_exact_eerst(items, naam_van, who):
    """Eerste item waarvan de naam gelijk is aan `who` (volledige naam); anders eerste met dezelfde achternaam/overeenkomst.
    Voorkomt dat bij twee spelers met dezelfde achternaam (twee Janssens) steeds de eerste de kaart of het doelpunt krijgt."""
    n = ' '.join(norm(who))
    ex = next((x for x in items if ' '.join(norm(naam_van(x))) == n), None)
    return ex if ex is not None else next((x for x in items if same_person(naam_van(x), who)), None)

def _pkey(n):
    import unicodedata
    return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', n).encode('ascii', 'ignore').decode().lower())
def pid(name):
    name = re.sub(r'\s+', ' ', name).strip()
    name = {'Gène Hanssen': 'Eugène Hanssen', 'Vito van Crooy': 'Vito van Crooij', 'Delano van Crooy': 'Delano van Crooij', 'Janus van Rooy': 'Janus van Rooij', 'Michel van Grunsven': 'Michael van Grunsven', "Ismaïl Oulad M'hand": "Ismail Oulad M'Hand"}.get(name, name)
    if name not in players:
        k0 = _pkey(name)
        if k0 in PKEY:
            players[name] = PKEY[k0]; return PKEY[k0]
        players[name] = len(plist); PKEY[k0] = players[name]
        bd = BIRTH.get(name)
        if bd is None:
            k = next((k for k in BIRTH if BIRTH[k] and same_person(k, name) and norm(k)[0:1] == norm(name)[0:1]), None)
            bd = BIRTH.get(k) if k else None
        plist.append({'n': name, 'b': bd})
    return players[name]

# ---------- verdict lookups ----------
V = collections.defaultdict(dict)
for a in afw:
    V[(a['datum'], a['wedstrijd'])][a['cat']] = a
tm_by_id = {t['id']: t for t in TM}
wf_by_date = collections.defaultdict(list)
for w in WF: wf_by_date[w['date']].append(w)

def tm_for(h):
    for a in afw:
        pass
    c = [t for t in TM if t['date'] == h['date']]
    return c[0] if c else None
TM_BY_DATE = collections.defaultdict(list)
for t in TM:
    if t['date']: TM_BY_DATE[t['date']].append(t)

def side_score(sc, flip):
    return (sc[::-1] if flip and sc else sc)

def tm_events(t, vvv_home_site):
    flip = t['vvv_home'] != vvv_home_site
    vs = 'H' if t['vvv_home'] else 'A'
    ev = []
    for g in t['goals']:
        mm = re.match(r'^(\d+)(?:\.0)?(\+\d+)?$', str(g['min']))
        mn = (mm.group(1) + (mm.group(2) or '')) if mm else None
        sc = side_score(g['score'], flip)
        ev.append({'m': mn, 'p': g['who'], 'v': 1 if g['side'] == vs else 0, 's': list(sc) if sc else None})
    return ev

def wf_events(w, vvv_home_site):
    flip = w['vvv_home'] != vvv_home_site
    vs = 'H' if w['vvv_home'] else 'A'
    return [{'m': g['minstr'] if g['min'] is not None else None, 'p': g['who'], 'v': 1 if g['side'] == vs else 0,
             's': list(side_score(g['score'], flip)) if g['score'] else None} for g in w['goals']]

from doelpuntenmakers import naam_deel as _dpm_naam   # chat C
NOTE_RE = re.compile(r"(Stand na[^.]*\.|[\w\-' ]*wint na[^.]*\.?|[\w\-' ]*verliest na[^.]*\.?|Bijzonderheid:[^|]*|na verlenging[^.]*\.?)", re.I)

def site_events(h):
    sv = parse_sv(h['sv']) if h['sv'] else None
    if not sv: return None
    out = []
    for g in sv:
        who = g['who']; fl = ''
        if re.search(r'\(pen\.?\)|strafschop', who, re.I): fl = 'pen'
        if re.search(r'eigen doelpunt|\(e\.?d\.?\)', who, re.I): fl = 'ed'
        who = re.sub(r'\s*\((pen\.?|e\.?d\.?|eigen doelpunt|strafschop|penalty)\)', '', who, flags=re.I).strip()
        m = f"{g['min']}" + (f"+{g['extra']}" if g['extra'] else '')
        out.append({'m': m, 'p': who, 's': list(g['score']), 'f': fl})
    # which side scored: score increase
    prev = (0, 0)
    for e in out:
        s = tuple(e['s'])
        home_scored = s[0] > prev[0]
        e['v'] = 1 if (home_scored == h['vvv_home']) else 0
        prev = s
    return out

M = []
corrections = []
def corr(mid, what):
    corrections.append([mid, what])

hkey = {}
for h in H:
    t, _ = None, None
    vv = V.get((h['date'], h['fix']), {})
    rec = {'d': h['date'].isoformat(), 's': h['season'], 'c': TYPE.get(h['type'], 'C'), 'h': 1 if h['vvv_home'] else 0,
           'o': h['href'].split('/')[-1], 'n': h['fix'], 'gf': None, 'ga': None, 'a': h['tsch'], 'tr': h['trainer'],
           'src': {}, 'note': ''}
    if h['type'] == 'Intertoto': ZOMER_DATA[rec['d']] = h['date'].year
    if h['score']:
        rec['gf'], rec['ga'] = (h['score'] if h['vvv_home'] else h['score'][::-1])
    mid = len(M)
    # known excluded matches
    if (h['date'], h['fix']) in {(date(1968, 1, 21), "Achilles '29 - FC VVV")}:
        # besluit Dave 22-12-2026: het clubarchief koppelde dit duel aan Achilles '29, maar het was HVC - FC VVV
        # (speelronde 21 van de eerste divisie); gestaakt bij 1-1 en op 7-4-1968 in zijn geheel overgespeeld
        rec['c'] = 'X'; rec['o'] = 'SC Amersfoort'; rec['n'] = 'HVC - FC VVV'; rec['h'] = 0; rec['gf'], rec['ga'] = 1, 1
        rec['note'] = 'Bij 1-1 gestaakt wegens mist, na ongeveer een uur (De Tijd: rond de 65e minuut; De Nieuwe Limburger: na precies een uur; het clubarchief: na 55 minuten; besluit Dave 26-12-2026); op 7-4-1968 in zijn geheel overgespeeld. De doelpunten tellen niet mee.'
    if (h['date'], h['fix']) in {(date(1993, 5, 9), 'SC Heracles - VVV'), (date(2018, 11, 4), 'Feyenoord - VVV-Venlo')}:
        rec['c'] = 'X'; rec['note'] = 'Gestaakt en later opnieuw (uit)gespeeld; telt niet mee'
    # TM record
    tm = None
    tid = None
    for cat in vv.values():
        if cat.get('tm'): tid = cat['tm'].rstrip('/').split('/')[-1]; break
    if tid: tm = tm_by_id.get(tid)
    if not tm:
        c = TM_BY_DATE.get(h['date'], [])
        tm = c[0] if c else None
    wf = (wf_by_date.get(h['date']) or [None])[0]
    # date / home-away corrections
    a = vv.get('Datum')
    if a and a['oordeel'].startswith('Transfermarkt klopt') and tm:
        corr(mid, f"Datum {h['date'].strftime('%d-%m-%Y')} → {tm['date'].strftime('%d-%m-%Y')} (Transfermarkt + voetbal.com)")
        rec['d'] = tm['date'].isoformat(); rec['src']['d'] = 'TM+VB'
        wf = (wf_by_date.get(tm['date']) or [wf])[0]
    a = vv.get('Thuis/uit')
    if a and a['oordeel'].startswith('Transfermarkt klopt'):
        rec['h'] = 1 - rec['h']; rec['src']['h'] = 'TM+VB'
        parts = h['fix'].split(' - '); rec['n'] = f"{parts[1]} - {parts[0]}"
        corr(mid, 'Thuis/uit omgedraaid (Transfermarkt + voetbal.com)')
    vh = bool(rec['h'])
    # attendance
    a = vv.get('Toeschouwers')
    if a and a['oordeel'].startswith('Transfermarkt klopt'):
        rec['a'] = a['tmv']; rec['src']['a'] = 'TM+VB'
    elif rec['a'] is None and tm and tm['att']:
        rec['a'] = tm['att']; rec['src']['a'] = 'TM'
    # score note (penalties / extra time)
    raw = ' '.join(h['sv'])
    nm = NOTE_RE.findall(raw)
    if nm: rec['note'] = (rec['note'] + ' ' + ' '.join(x.strip() for x in nm)).strip()
    # events
    ev = None; esrc = None
    a_sv = vv.get('Scoreverloop'); a_in = vv.get('Scoreverloop (site intern)')
    tm_ok = tm and tm['goals'] and tm['score'] and len(tm['goals']) == sum(tm['score'])
    if a_in and a_in['oordeel'].startswith('Gebruik voetbal.com') and wf and wf['goals']:
        ev = wf_events(wf, vh); esrc = 'VB'; corr(mid, 'Scoreverloop gecorrigeerd volgens voetbal.com')
    elif a_sv and a_sv['oordeel'].startswith('Transfermarkt klopt') and tm_ok:
        ev = tm_events(tm, vh); esrc = 'TM+VB'; corr(mid, 'Scoreverloop gecorrigeerd (Transfermarkt + voetbal.com)')
    else:
        se = site_events(h)
        if se and h['score'] and tuple(se[-1]['s']) == tuple(h['score']) and len(se) == sum(h['score']):
            ev = se; esrc = 'site'
        elif tm_ok and h['score'] and sum(h['score']) == sum(tm['score']):
            # TM timeline only when VVV scorers agree with the site's lineup
            vs = 'H' if tm['vvv_home'] else 'A'
            tmc = collections.Counter(surname(g['who']) for g in tm['goals'] if g['side'] == vs)
            sc = collections.Counter()
            for p in h['players']:
                if p['goals']: sc[surname(p['name'])] += p['goals']
            if fuzzy_eq_c(tmc, sc) if 'fuzzy_eq_c' in globals() else None: pass
            import difflib as _d
            ok = sum(tmc.values()) == sum(sc.values()) and all(any(k == x or _d.SequenceMatcher(None, k, x).ratio() >= .85 for x in sc) for k in tmc)
            if ok or not h['players']:
                ev = tm_events(tm, vh); esrc = 'TM'
    if ev is not None:
        for e in ev: e.setdefault('f', '')
    rec['ev'] = ev; rec['src']['ev'] = esrc
    if ev is None and _dpm_naam(h['sv']):   # alleen de doelpuntenmakers, niet de bijzonderheden erna
        rec['raw'] = _dpm_naam(h['sv'])      # tijdelijk: wordt aan het eind `doelpuntenmakers` (doelpuntenmakers.py, chat C)
    # lineup
    def _lu_idx(lu, who):   # volledige naam eerst (twee Janssens in één opstelling), anders achternaam/overeenkomst
        _n = ' '.join(norm(who))
        j = next((i for i, l in enumerate(lu) if ' '.join(norm(plist[l[0]]['n'])) == _n), None)
        return j if j is not None else next((i for i, l in enumerate(lu) if same_person(plist[l[0]]['n'], who)), None)
    lu = []
    for p in h['players']:
        sub = p['sub'] if p['sub'] not in ('0', '') else ''
        lu.append([pid(p['name']), 0 if p['nr'] == 'W' else 1, p['goals'], p['yellow'], p['red'], sub])
    # goal corrections in lineup (TM+VB agree)
    a = vv.get('Doelpunten opstelling') or vv.get('Doelpuntenmakers')
    if a and a['oordeel'].startswith('Transfermarkt klopt') and tm:
        vs = 'H' if tm['vvv_home'] else 'A'
        tmc = collections.Counter(g['who'] for g in tm['goals'] if g['side'] == vs)
        newg = {i: 0 for i in range(len(lu))}
        okc = True
        for who, n in tmc.items():
            j = _lu_idx(lu, who)
            if j is None: okc = False; break
            newg[j] += n
        if okc:
            for i in newg: lu[i][2] = newg[i]
            rec['src']['lu_g'] = 'TM+VB'; corr(mid, 'Doelpunten in opstelling gecorrigeerd (Transfermarkt + voetbal.com)')
    a = vv.get('Kaarten')
    if a and a['oordeel'].startswith('Transfermarkt klopt') and tm:
        vs = 'H' if tm['vvv_home'] else 'A'
        tmap = collections.defaultdict(lambda: [0, 0])
        for c in tm['cards']:
            if c['side'] != vs: continue
            if c['type'] == 'gelbrot': tmap[c['who']][0] = 2
            elif c['type'] == 'gelb': tmap[c['who']][0] += 1
            else: tmap[c['who']][1] += 1
        okc = all(_lu_idx(lu, k) is not None for k in tmap)
        if okc:
            _kj = {k: _lu_idx(lu, k) for k in tmap}   # elke kaart bij precies één speler van de opstelling
            for i, l in enumerate(lu):
                k = next((k for k in tmap if _kj[k] == i), None)
                l[3], l[4] = (tmap[k] if k else [0, 0])
            rec['src']['lu_k'] = 'TM+VB'; corr(mid, 'Kaarten gecorrigeerd (Transfermarkt + voetbal.com)')
    rec['lu'] = lu
    # map VVV scorers in events to lineup player ids
    if rec['ev']:
        for e in rec['ev']:
            if e['v'] == 1 and e.get('f') != 'ed':
                _l = zoek_exact_eerst(lu, lambda l: plist[l[0]]['n'], e['p']); j = _l[0] if _l else None
                if j is not None: e['i'] = j
    M.append(rec)

# ---------- added matches (tab Toevoegen) ----------
for r in wb['Toevoegen'].iter_rows(min_row=2, values_only=True):
    if not r[1]: continue
    d = r[1].date(); home, away = r[3], r[4]
    vh = 'VVV' in home
    gh, ga_ = map(int, r[5].split('-'))
    opp = away if vh else home
    canon = {'Almere City FC': 'Almere City FC', 'Racing Club Heemstede': 'Racing Club Heemstede'}.get(opp, opp)
    rec = {'d': d.isoformat(), 's': r[0], 'c': {'Competitie': 'C', 'KNVB Beker': 'B', 'Play-offs/Nacompetitie': 'P', 'Europees voetbal': 'V'}[r[2]],
           'h': 1 if vh else 0, 'o': canon, 'n': f'{home} - {away}', 'gf': gh if vh else ga_, 'ga': ga_ if vh else gh,
           'a': None, 'tr': '', 'src': {'m': 'toegevoegd'}, 'note': ('' if r[2] == 'Europees voetbal' else (r[6] or '')), 'lu': [], 'ev': None}
    if r[2] == 'Europees voetbal': ZOMER_DATA[rec['d']] = d.year
    t = (TM_BY_DATE.get(d) or [None])[0]
    if t:
        rec['a'] = t['att']
        if t['att']: rec['src']['a'] = 'TM'   # alleen als Transfermarkt een aantal geeft
        rec['tr'] = t['trainer'] or ''
        if t['goals'] and t['score'] and len(t['goals']) == sum(t['score']):
            rec['ev'] = tm_events(t, vh); rec['src']['ev'] = 'TM'
            for e in rec['ev']:
                e['f'] = ''
                if e['v'] == 1:
                    nn = ' '.join(norm(e['p']))
                    j = next((k for k, p in enumerate(plist) if ' '.join(norm(p['n'])) == nn), None)
                    if j is not None: e['i'] = j
    if 'strafschoppen' in (r[6] or ''): pass
    M.append(rec)

# ---------- lineups from voetbal.com for matches without one ----------
LUVB = {}
for line in open('lu_vb.txt', encoding='utf-8').read().splitlines():
    f = line.split('¦')
    if len(f) == 3: LUVB[f[0]] = (f[1], f[2])
def parse_lu(txt):
    out = []
    for e in filter(None, txt.split(';;')):
        q = e.split('~')
        if len(q) < 5: continue
        st, nm, g, c, pl = q[:5]
        pls = [x for x in pl.split(',') if x]
        if st == 'B' and not pls: continue          # unused substitute
        goals = len([x for x in g.split(',') if x])
        y = r = 0
        for cc in filter(None, c.split(',')):
            if cc == 'yellow': y += 1
            elif cc == 'yellow-red': y = 2
            elif cc == 'red': r += 1
        sub = ''
        if st == 'S' and pls: sub = 'U' + pls[0].rstrip('.').replace('.', '')
        if st == 'B': sub = 'I' + pls[0].rstrip('.').replace('.', '') + ((', U' + pls[1].rstrip('.').replace('.', '')) if len(pls) > 1 else '')
        out.append([pid(nm), 1 if st == 'S' else 0, goals, y, r, sub])
    return out
for m in M:
    if m['lu'] or m['d'] not in LUVB: continue
    H_, A_ = LUVB[m['d']]
    lu = parse_lu(H_ if m['h'] else A_)
    if len(lu) >= 11:
        m['lu'] = lu; m['src']['lu'] = 'VB'
        if m.get('ev'):
            for e in m['ev']:
                if e['v'] == 1:
                    _l = zoek_exact_eerst(lu, lambda l: plist[l[0]]['n'], e['p']); j = _l[0] if _l else None
                    if j is not None: e['i'] = j
                    else:
                        e.pop('i', None)
                        if e['p'] in (A_ if m['h'] else H_): e['f'] = 'ed'   # eigen doelpunt tegenstander
# player names from different sources: merge obvious duplicates (same normalized name)
canon = {}
for i, p in enumerate(plist):
    k = ' '.join(norm(p['n']))
    canon.setdefault(k, i)
remap = {i: canon[' '.join(norm(p['n']))] for i, p in enumerate(plist)}
for m in M:
    for l in m['lu']: l[0] = remap[l[0]]
    for e in m.get('ev') or []:
        if 'i' in e: e['i'] = remap[e['i']]

# ---------- fixtures (rest of current season, Transfermarkt) ----------
FX = []
today = date.today()
import aftrap as _aftrap
for t in TM:
    if t['y'] == 2026 and t['date'] and not t['score'] and t['date'] >= date(2026, 11, 27):
        vh = t['vvv_home']; opp = t['away'] if vh else t['home']
        FX.append({'d': t['date'].isoformat(), 'h': 1 if vh else 0, 'o': opp, 'n': f"{t['home']} - {t['away']}", 'c': 'C' if re.match(r'^\d+$', t['rnd']) else 'B'})
ALLO = sorted({m['o'] for m in M}, key=len)
for f in FX:
    if f['o'] not in ALLO:
        k = next((o for o in ALLO if o.startswith(f['o']) or f['o'].startswith(o)), None)
        if k: f['o'] = k
    # een duel dat nog niet is ingevoerd blijft AF_NA_DAGEN dagen 'aan de beurt' (automatische invoer, "uitslag volgt"); daarna
    # geldt het als verplaatst/afgelast en vraagt het om een regel in fx_override.txt (scripts/check.py meldt het)
    if f['d'] < (today - timedelta(days=_aftrap.AF_NA_DAGEN)).isoformat(): f['af'] = 1
# verplaatste/afgelaste duels: fx_override.txt  (oude datum|nieuwe datum|aftrap|deel van tegenstandernaam|notitie)
if os.path.exists('fx_override.txt'):
    for _l in open('fx_override.txt', encoding='utf-8'):
        if _l.startswith('#') or not _l.strip(): continue
        _a, _n, _t, _o, _note = (_l.rstrip('\n').split('|') + ['', '', '', '', ''])[:5]
        for f in FX:
            if f['d'] == _a and _o.lower() in f['o'].lower():
                f['d'] = _n; f.pop('af', None)
                if _t: f['t'] = _t
                if _note: f['note'] = _note
_AFT_ESPN = _aftrap.lees_aftrap()      # aanvangstijden uit ESPN (scripts/aftrap_ophalen.py); toegepast bij 'aanvangstijden' verderop
FX.sort(key=lambda x: x['d'])

# ---------- friendlies ----------
import friendlies as FR
fs, _ = FR.parse_site()
for x in FR.parse_wiki():
    if not any(f['d'] == x['d'] for f in fs): fs.append(x)
OFF = {m['d'] for m in M}
for f in fs:
    if f['d'] in OFF and 'Intertoto' in f['note']: continue   # Intertoto 1978 counted as official (type E)
    M.append({'d': f['d'], 's': f['s'], 'c': 'V', 'h': f['h'], 'o': f['o'], 'n': f['n'], 'gf': f['gf'], 'ga': f['ga'],
              'a': None, 'tr': '', 'src': {'m': 'oefen', 'b': f['src']}, 'note': f['note'], 'lu': [], 'ev': None})
# ---------- krantenverslagen oefenduels 1955-1965 (oefen_kranten.json): ontbrekende duels toevoegen, datums rechtzetten ----------
# 'toevoegen': duels die niet op de clubsite of in Wikipedia staan, alleen uit Delpher-kranten (minimaal twee kranten);
# 'corrigeren': oefenduels van de clubsite waarvan de krant een andere datum/plaats/notitie geeft (sleutel 'datum|tegenstander').
_OK = {}
if os.path.exists('oefen_kranten.json'):
    _OK = json.load(open('oefen_kranten.json', encoding='utf-8'))
    for _w in _OK.get('toevoegen', []):
        _y, _mo = int(_w['d'][:4]), int(_w['d'][5:7])
        assert not any(m['d'] == _w['d'] and m['o'] == _w['o'] for m in M), f"oefen_kranten: {_w['d']} {_w['o']} staat al in de data"
        _r = {'d': _w['d'], 's': f'{_y}-{_y+1}' if _mo >= 7 else f'{_y-1}-{_y}', 'c': _w.get('c', 'V'), 'h': _w['h'], 'o': _w['o'],
              'n': (f"VVV - {_w['o']}" if _w['h'] else f"{_w['o']} - VVV"), 'gf': _w['gf'], 'ga': _w['ga'],
              'a': _w.get('a'), 'tr': '', 'src': {'m': 'oefen', 'b': 'delpher'}, 'note': _w.get('note', ''), 'lu': [], 'ev': None}
        for _k in ('ht', 'rf', 'plaats', 'stadion'):
            if _w.get(_k): _r[_k] = _w[_k]
        M.append(_r)
    for _w in _OK.get('corrigeren', []):
        _mm = [m for m in M if f"{m['d']}|{m['o']}" == _w['van']]
        assert len(_mm) == 1, f"oefen_kranten: {_w['van']} niet gevonden"
        for _k in ('d', 'plaats', 'note', 'stadion', 'a', 'rf', 'ht'):
            if _w.get(_k): _mm[0][_k] = _w[_k]
        if _w.get('d'): _mm[0]['s'] = (lambda y, mo: f'{y}-{y+1}' if mo >= 7 else f'{y-1}-{y}')(int(_w['d'][:4]), int(_w['d'][5:7]))
REN = {'PSV 2': 'Jong PSV', 'Feyenoord 2': 'Jong Feyenoord'}
for m in M:
    for a_, b_ in REN.items():
        if m['o'] == a_: m['o'] = b_
        m['n'] = re.sub(r'(?<![\w])' + re.escape(a_) + r'(?![\w])', b_, m['n'])
# ---------- Sportclub Venlo '54 (NBVB, aug-nov 1954; fuseerde op 26-11-1954 met VVV) ----------
if os.path.exists('sportclub_venlo54.json'):
    _SV = json.load(open('sportclub_venlo54.json', encoding='utf-8'))
    for _sp in _SV['spelers']:
        _i = pid(_sp['n'])
        if _sp.get('b') and not plist[_i].get('b'): plist[_i]['b'] = _sp['b']
    for _w in _SV['wedstrijden']:
        _naam = f"{_SV['ploeg']} - {_w['o']}" if _w['h'] else f"{_w['o']} - {_SV['ploeg']}"
        _ev, _st = [], [0, 0]
        for _g in sorted(_w['goals'], key=lambda g: int(g[0])):
            _vvv = _g[1] == 1
            _st[0 if _vvv == bool(_w['h']) else 1] += 1
            _e = {'m': _g[0], 's': list(_st), 'v': 1 if _vvv else 0, 'f': _g[3] if len(_g) > 3 else ''}
            if _vvv and _e['f'] != 'ed': _e['i'] = pid(_g[2])
            else: _e['p'] = _g[2]
            _ev.append(_e)
        _eind = [_w['gf'], _w['ga']] if _w['h'] else [_w['ga'], _w['gf']]
        assert _st == _eind, (_w['d'], _st, _eind)
        _lu = [[pid(l[0])] + list(l[1:]) for l in _w['lu']]
        assert sum(l[2] for l in _lu if len(l) > 2) == _w['gf'] - sum(1 for g in _w['goals'] if g[1] == 1 and len(g) > 3 and g[3] == 'ed'), _w['d']
        _rec = {'d': _w['d'], 's': '1954-1955', 'c': _w['c'], 'h': _w['h'], 'o': _w['o'], 'n': _naam, 'gf': _w['gf'], 'ga': _w['ga'],
                'a': _w.get('a'), 'tr': _SV['trainer'], 'src': {'m': 'sportclub_venlo54', 'lu': 'nl.wikipedia (één bron)'},
                'note': ' '.join(x for x in (_w.get('note'), (_w.get('datum_notitie') or '').capitalize() + ('.' if _w.get('datum_notitie') else '')) if x),
                'lu': _lu, 'ev': _ev, 'ploeg': _SV['ploeg'], 'competitie': 'NBVB' if _w['c'] == 'C' else 'Oefenduel (NBVB)',
                'stadion': _w['stadion'], 'bronnen': _SV['bronnen']}
        for _k in ('ht', 'rf', 'rd'):
            if _w.get(_k): _rec[_k] = _w[_k]
        if _w.get('t'): _rec['t'] = _w['t']
        if _w.get('lu_bron'): _rec['src']['lu'] = _w['lu_bron']
        if _w.get('extra_bron'): _rec['bronnen'] = _rec['bronnen'] + [_w['extra_bron']]
        _rec['bronnen'] = _rec['bronnen'] + [b for b in _w.get('kranten', []) if b not in _rec['bronnen']]
        if _w.get('kranten_notitie'): _rec['note'] = (_rec['note'] + ' ' + _w['kranten_notitie']).strip()
        M.append(_rec)
    print("Sportclub Venlo '54:", len(_SV['wedstrijden']), 'wedstrijden')
# ---------- VVV in de KNVB-competitie najaar 1954 (afgebroken; pipeline/knvb_najaar1954.json) ----------
if os.path.exists('knvb_najaar1954.json'):
    _KN = json.load(open('knvb_najaar1954.json', encoding='utf-8'))
    for _w in _KN['wedstrijden']:
        # amateurcompetitie (KNVB vóór de fusie): telt als amateurduel (tp A), niet als betaald voetbal (besluit Dave 05-12-2026)
        M.append({'d': _w['d'], 's': '1954-1955', 'c': 'C', 'tp': 'A', 'h': _w['h'], 'o': _w['o'],
                  'n': f"VVV - {_w['o']}" if _w['h'] else f"{_w['o']} - VVV", 'gf': _w['gf'], 'ga': _w['ga'],
                  'a': None, 'tr': _KN.get('trainer', ''), 'src': {'m': 'knvb_najaar1954'}, 'note': '', 'lu': [], 'ev': None,
                  'rd': _w['rd'], 'competitie': _KN['competitie'], 'bronnen': _KN['bronnen'] + ([_w['extra_bron']] if _w.get('extra_bron') else [])})
        _kr = M[-1]
        if _w.get('goals'):   # krantenverslag: doelpunten [minuut, VVV?, naam, f?], opstelling [naam, basis, wissel?], kaarten
            _ev, _st = [], [0, 0]
            for _g in _w['goals']:
                _v = _g[1] == 1
                _st[0 if _v == bool(_w['h']) else 1] += 1
                _e = {'m': _g[0], 's': list(_st), 'v': 1 if _v else 0}
                if len(_g) > 3 and _g[3]: _e['f'] = _g[3]
                if _v and _e.get('f') != 'ed': _e['i'] = pid(_g[2])
                elif _g[2]: _e['p'] = _g[2]
                _ev.append(_e)
            assert _st == ([_w['gf'], _w['ga']] if _w['h'] else [_w['ga'], _w['gf']]), _w['d']
            _kr['ev'] = _ev
        if _w.get('lu'):
            _kr['lu'] = []
            for _l in _w['lu']:
                _g = sum(1 for _x in _w.get('goals', []) if _x[1] == 1 and _x[2] == _l[0] and (len(_x) < 4 or _x[3] != 'ed'))
                _row = [pid(_l[0]), _l[1], _g, 0, 0, _l[2] if len(_l) > 2 else '']
                while len(_row) > 2 and not _row[-1]: _row.pop()
                _kr['lu'].append(_row)
            if _w.get('lu_bron'): _kr['src']['lu'] = _w['lu_bron']
        for _k in ('ht', 'rf', 'cd', 'note', 'plaats', 'a'):
            if _w.get(_k): _kr[_k] = _w[_k]
        for _b in ([_w['extra_bron2']] if _w.get('extra_bron2') else []) + _w.get('extra_bronnen', []):
            if _b not in _kr['bronnen']: _kr['bronnen'] = _kr['bronnen'] + [_b]
    _ZB = _KN.get('zilveren_bal')
    for _w in (_ZB or {}).get('wedstrijden', []):
        _ev, _st = [], [0, 0]
        for _g in _w['goals']:
            _v = _g[1] == 1
            _st[0 if _v == bool(_w['h']) else 1] += 1
            _e = {'m': _g[0], 's': list(_st), 'v': 1 if _v else 0, 'f': ''}
            if _v: _e['i'] = pid(_g[2])
            else: _e['p'] = _g[2]
            _ev.append(_e)
        if _ev: assert _st == ([_w['gf'], _w['ga']] if _w['h'] else [_w['ga'], _w['gf']]), _w['d']
        # Zilveren Bal 1954: VVV was nog amateur (vóór de fusie van 26-11-1954) -> tp A (besluit 10-12-2026)
        _rec = {'d': _w['d'], 's': '1954-1955', 'c': 'V', 'tp': 'A', 'h': _w['h'], 'o': _w['o'],
                'n': f"VVV - {_w['o']}" if _w['h'] else f"{_w['o']} - VVV", 'gf': _w['gf'], 'ga': _w['ga'],
                'a': _w.get('a'), 'tr': _w.get('tr', ''), 'src': {'m': 'zilveren_bal_1954'}, 'note': _w.get('note', ''), 'lu': [[pid(_n), 1] + ([sum(1 for _g in _w['goals'] if _g[1] == 1 and _g[2] == _n)] if any(_g[1] == 1 and _g[2] == _n for _g in _w['goals']) else []) for _n in _w.get('lu', [])], 'ev': _ev or None,
                'rd': _w['rd'], 'competitie': _ZB['competitie'], 'bronnen': _ZB['bronnen'][:1] if _w.get('een_bron') else _ZB['bronnen']}
        _rec['soort'] = _ZB.get('soort', 'toernooi'); _rec['toernooi'] = 'Zilveren Bal'
        for _k in ('ht', 'rf', 'stadion', 'prijs', 'pen', 'duur', 'verlenging'):   # duur/verlenging: speelduur (besluit 10-12-2026)
            if _w.get(_k): _rec[_k] = _w[_k]
        if _w.get('een_bron'): _rec['een_bron'] = True
        if _w.get('lu_bron'): _rec['src']['lu'] = _w['lu_bron']
        M.append(_rec)
    print('KNVB najaar 1954:', len(_KN['wedstrijden']), 'wedstrijden; Zilveren Bal:', len((_ZB or {}).get('wedstrijden', [])))
# zelfde dag: het duel van Sportclub Venlo '54 (ploeg) eerst, zodat vaste wedstrijd-ID's (datum, tweede duel datum-2)
# van de NBVB-duels niet verspringen nu de KNVB-duels van VVV op dezelfde dagen erbij staan
M.sort(key=lambda m: (m['d'], 0 if m.get('ploeg') else 1, m['n']))
for i, m in enumerate(M): m['id'] = i

# ---------- overlijdensdata spelers (historiesite) ----------
import os
P2N = {}
for line in open('players_bd.txt', encoding='utf-8').read().splitlines():
    href, names = line.split('~', 1)
    P2N[href.replace('/nl/spelers/', '')] = fix_link_name(names.split('|')[0])
DEATH = {}
if os.path.exists('deaths.txt'):
    for line in open('deaths.txt', encoding='utf-8').read().splitlines():
        if '¦' not in line: continue
        pth, dt = line.split('¦')
        if re.match(r'\d{2}-\d{2}-\d{4}$', dt) and pth in P2N:
            d_, m_, y_ = dt.split('-'); DEATH[P2N[pth]] = f'{y_}-{m_}-{d_}'
def _iso(x):
    if not x: return ''
    if '.' in x: d_, m_, y_ = x.split('.'); return f'{y_}-{m_}-{d_}'
    return x
def _toks(n): return set(t for t in norm(n) if len(t) > 2) if isinstance(norm(n), (list, tuple)) else set(re.findall(r'[a-z]{3,}', n.lower()))
OTHER = []   # (bron, naam, geboren, overleden)
for line in open('deaths_vb.txt', encoding='utf-8').read().splitlines():
    f = line.split('¦'); OTHER.append(('voetbal.com', f[0], _iso(f[1]), _iso(f[2])))
WPB = {}
for line in open('deaths_wp.txt', encoding='utf-8').read().splitlines():
    f = line.split('¦')
    WPB[f[0]] = f[1]
    if f[2]: OTHER.append(('Wikipedia', f[0], f[1], '' if f[2] == '?' else f[2]))
for line in open('deaths_wd.txt', encoding='utf-8').read().splitlines():
    f = line.split('¦'); OTHER.append(('Wikidata', f[0], f[1], f[2]))
def _surn(n): return re.sub(r'[^a-z]', '', unicodedata.normalize('NFKD', n.split()[-1].lower()).encode('ascii', 'ignore').decode())
import unicodedata
# correcties op gegevens van de oude site (pipeline/persoon_correcties.json, besluit Dave; rol A)
_PCOR = {}
if os.path.exists('persoon_correcties.json'):
    _idnaam = {l.split('\t')[0]: l.rstrip('\n').split('\t')[1] for l in open('personen_ids.tsv', encoding='utf-8') if l.strip() and not l.startswith('#')}
    for _k, _v in json.load(open('persoon_correcties.json', encoding='utf-8'))['correcties'].items():
        assert _k in _idnaam, f'persoon_correcties.json: onbekende persoons-ID {_k}'
        _PCOR[_idnaam[_k]] = _v
for p in plist:
    _c = _PCOR.get(p['n'], {}).get('b')
    if _c:
        assert p['b'] == _c['was'], f"persoon_correcties.json: {p['n']} geboortedatum is {p['b']}, verwacht {_c['was']}"
        p['b'] = _c['waarde']
    for _f in ('gp', 'dp', 'fn'):
        _c = _PCOR.get(p['n'], {}).get(_f)
        if _c:
            assert (p.get(_f) or '') == _c['was'], f"persoon_correcties.json: {p['n']} {_f} is {p.get(_f)}, verwacht {_c['was']!r}"
            p[_f] = _c['waarde']
for p in plist:
    if not p['b'] and WPB.get(p['n']): p['b'] = WPB[p['n']]
BX = {l.split('¦')[0]: l.split('¦')[1] for l in open('births_extra.txt', encoding='utf-8').read().splitlines() if l}
for p in plist:
    if not p['b'] and BX.get(p['n']): p['b'] = BX[p['n']]
DCONF = []
BCONF = []
def _naamsleutel(n): return re.sub(r'[^a-z ]', '', unicodedata.normalize('NFKD', n.lower()).encode('ascii', 'ignore').decode()).strip()
_ANDERE_NAMEN = {_naamsleutel(p['n']) for p in plist}      # namen van alle spelers, voor de terugval op voorletter
VOORLETTER_NIET = {                                         # (speler, bronnaam): nooit via de voorletter koppelen
    ('Wiel Heger', 'Willy Heger'), ('Wiel Heger', 'Wilhelmus J. Heger'),   # twee personen (Dave 11-12-2026)
}
o_log = [] if os.environ.get('VOORLETTER_LOG') else None
if o_log is not None:
    import atexit; atexit.register(lambda: [print('VOORLETTER', *x) for x in o_log])
for p in plist:
    d = DEATH.get(p['n']) or DEATH.get({'Janus van Rooij': 'Janus van Rooy', 'Michael van Grunsven': 'Michel van Grunsven'}.get(p['n'], '')); src = 'historiesite' if d else ''
    if not d:
        k = next((k for k in DEATH if same_person(k, p['n']) and BIRTH.get(k) and BIRTH.get(k) == p['b']), None)
        if k: d = DEATH[k]; src = 'historiesite'
    cands = [o for o in OTHER if (p['b'] and o[2] == p['b'] and (_surn(o[1]) == _surn(p['n']) or same_person(o[1], p['n']))) or (not p['b'] and o[1] == p['n'])]
    if not cands:
        def _fi(n): return re.sub(r'[^a-z]', '', unicodedata.normalize('NFKD', n.lower()).encode('ascii','ignore').decode())[:1]
        # Terugval achternaam + eerste letter. Niet koppelen als de bronnaam exact de naam van een ándere speler is
        # (bijv. Wiel Heger ≠ Willy Heger, bevestigd door Dave 11-12-2026) of als het paar in VOORLETTER_NIET staat.
        cands = [o for o in OTHER if _surn(o[1]) == _surn(p['n']) and _fi(o[1]) == _fi(p['n']) and (not p['b'] or abs(int(o[2][:4]) - int(p['b'][:4])) <= 1)
                 and not (_naamsleutel(o[1]) in _ANDERE_NAMEN and _naamsleutel(o[1]) != _naamsleutel(p['n']))
                 and (p['n'], o[1]) not in VOORLETTER_NIET
                 and not (o[2] and any(q is not p and q['b'] == o[2] and _surn(q['n']) == _surn(p['n']) for q in plist))]   # geboortedatum hoort al bij een andere speler
        if cands and o_log is not None: o_log.append((p['n'], p['b'], [(c[0], c[1], c[2]) for c in cands]))
        if cands and p['b'] and cands[0][2] != p['b']: BCONF.append((p['n'], p['b'], cands[0][2]))
        if cands and not p['b']: p['b'] = cands[0][2]; BCONF.append((p['n'], None, cands[0][2]))
    if cands and not p['b'] and cands[0][2]: p['b'] = cands[0][2]; BCONF.append((p['n'], None, cands[0][2]))
    dates = {o[3] for o in cands if o[3]}
    if not d and cands:
        vb = [o for o in cands if o[0] == 'voetbal.com' and o[3]]; wd = [o for o in cands if o[0] == 'Wikidata' and o[3]]
        wp = [o for o in cands if o[0] == 'Wikipedia' and o[3]]
        if vb: d, src = vb[0][3], 'voetbal.com'
        elif wp: d, src = wp[0][3], 'Wikipedia'
        elif wd: d, src = wd[0][3], 'Wikidata'
        else: src = cands[0][0]
    if d or cands:
        p['dd'] = d or ''; p['ds'] = src
        alld = ({d} if d else set()) | dates
        if len(alld) > 1: p['dn'] = 'Bronnen verschillen: ' + ', '.join(sorted(alld)); DCONF.append((p['n'], sorted(alld)))
        if not d: p['du'] = 1
for p in plist:
    _c = _PCOR.get(p['n'], {}).get('dd')
    if _c:
        assert p.get('dd') == _c['was'], f"persoon_correcties.json: {p['n']} overlijdensdatum is {p.get('dd')}, verwacht {_c['was']}"
        p['ds'] = _c['bronnen'][0]['naam']; p.pop('du', None)
        if _c['waarde'] == _c['was']: continue      # alleen de bron verandert; "Bronnen verschillen" blijft zoals het was
        p['dd'] = _c['waarde']
        _anders = sorted({o[3] for o in OTHER if o[3] and o[3] != _c['waarde'] and o[2] == p['b'] and _surn(o[1]) == _surn(p['n'])})
        if _anders: p['dn'] = 'Bronnen verschillen: ' + ', '.join(sorted(set(_anders) | {_c['waarde']}))
        else: p.pop('dn', None); DCONF[:] = [x for x in DCONF if x[0] != p['n']]
# Bron van de overlijdensdatum: de oude site vervalt zodra persoonsbronnen.json een andere bron met dezelfde datum
# heeft (besluit Dave 25-12-2026: bron schrappen waar een andere bron staat). Zonder andere bron blijft 'historiesite'.
_PBR = json.load(open('persoonsbronnen.json', encoding='utf-8'))['personen'] if os.path.exists('persoonsbronnen.json') else {}
_naamid = {v: k for k, v in _idnaam.items()}
_nds = [0, 0]
for p in plist:
    if p.get('ds') != 'historiesite': continue
    _b = (_PBR.get(_naamid.get(p['n'], '')) or {}).get('dd')
    if _b: p['ds'] = _b[0]['naam']; _nds[0] += 1
    else: _nds[1] += 1
print('bron overlijdensdatum: oude site vervangen', _nds[0], 'blijft (geen andere bron)', _nds[1])
print('deaths', sum(1 for p in plist if 'dd' in p), 'conflicts', DCONF, 'birth', BCONF)
json.dump({'geboorte': [list(x) for x in BCONF if x[1] and x[2] and x[1] != x[2]], 'overlijden': [list(x) for x in DCONF]},
          open('controle_bronnen.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---------- clubmensen (pipeline/club.txt: alle trainers, voorzitters en bestuur op één plek) ----------
STAFF = []
FMAP = {'Trainer': 'T', 'Voorzitter': 'Z', 'Bestuur & Management': 'B', 'Ondersteunende staf': 'S'}
for line in open('club.txt', encoding='utf-8').read().splitlines():
    if not line.strip() or line.startswith('#'): continue
    f = line.split('¦')
    assert len(f) in (14, 15), f'club.txt: verwacht 14 of 15 kolommen: {line[:80]}'
    u, n, fn, geb, gp, ovl, dp, fu, land, sz, bnote, notitie, note, src = f[:14]
    rollen = f[14].strip() if len(f) > 14 else ''
    rec = {'n': n, 'b': geb if len(geb) == 10 else '', 'dd': ovl, 'f': FMAP.get(fu, fu), 'l': land,
           's': [x for x in sz.split(',') if x], 'u': u}
    if len(geb) == 4: rec['by'] = geb
    for k, v in (('fn', fn), ('gp', gp), ('dp', dp), ('bnote', bnote), ('notitie', notitie), ('note', note)):
        if v: rec[k] = v
    if rollen:    # 15e kolom: rol|soort|seizoen,seizoen ;; rol|soort|seizoenen
        rec['rollen'] = []
        for x in rollen.split(' ;; '):
            r_, f_, s_ = (x.split('|') + ['', ''])[:3]
            assert r_.strip() and f_.strip() in ('T', 'Z', 'B', 'S') and s_.strip(), f'club.txt: rollen "{x}" klopt niet (rol|soort T/Z/B/S|seizoenen): {n}'
            rec['rollen'].append({'rol': r_.strip(), 'f': f_.strip(), 's': [z for z in s_.split(',') if z.strip()]})
    if src:
        rec['src'] = [tuple((x.split(' | ', 1) + [''])[:2]) for x in src.split(' ;; ')]
    STAFF.append(rec)

# ---------- coach dates ----------
# ---------- eindstanden competitie ----------
TABLES = {}
for fn, src in [('standings_vb.txt', 'voetbal.com'), ('standings_wp.txt', 'Wikipedia')]:
    cur = None
    for line in open(fn, encoding='utf-8').read().splitlines():
        if line.startswith('#'):
            cur = line[1:]; TABLES[cur] = {'src': src, 'rows': []}; continue
        f = line.split('|')
        gf, ga = f[6].split(':')
        pos = f[0].rstrip('.')
        team = {'FC Utrecht (J)': 'Jong FC Utrecht', 'AZ Alkmaar (J)': 'Jong AZ'}.get(f[1], f[1])
        isv = 1 if re.match(r'^(FC )?VVV(-Venlo)?$', team) else 0
        TABLES[cur]['rows'].append([pos if pos != '--' else '', team, int(f[2]), int(f[3]), int(f[4]), int(f[5]), int(gf), int(ga), f[7], isv])
# ---------- kaarten met minuut (voetbal.com) ----------
import os, unicodedata
def _nk(n): return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', n).encode('ascii', 'ignore').decode().lower())
if os.path.exists('cards_raw.txt'):
    KM = {'y': 'y', 'z': 'yr', 'r': 'r'}
    CR = {}
    for tok in open('cards_raw.txt', encoding='utf-8').read().split():
        d, _, rest = tok.partition(':')
        dd = ('19' if d[:2] > '50' else '20') + d[:2] + '-' + d[2:4] + '-' + d[4:6]
        lst = []
        for c in rest.split(','):
            mm = re.match(r'^(\d+)(?:p(\d+))?([yzrYZR])(.*)$', c)
            if not mm: continue
            mi = mm.group(1) + ('+' + mm.group(2) if mm.group(2) else '')
            lst.append({'m': mi, 'v': mm.group(3).islower(), 'k': KM[mm.group(3).lower()], 'p': mm.group(4)})
        if lst: CR[dd] = lst
    hit = 0; miss = 0
    for m in M:
        if m['c'] in 'VX' or m['d'] not in CR: continue
        lu = m.get('lu', [])
        last = {}
        for l in lu:
            last.setdefault(_nk(plist[l[0]]['n'].split()[-1]), []).append(l[0])
        crd = {l[0] for l in lu if len(l) > 4 and (l[3] or l[4])}
        def find(sur):
            k = {'crooij': 'crooy'}.get(_nk(sur), _nk(sur))
            L = last.get(k) or [i for kk, v in last.items() for i in v if kk.endswith(k) or _nk(plist[i]['n']).endswith(k) or _nk(plist[i]['n'].split()[0]) == k]
            L = list(dict.fromkeys(L))
            if len(L) > 1: L = [i for i in L if i in crd] or L
            return L[0] if len(L) == 1 else None
        cd = []
        for c in CR[m['d']]:
            e = {'m': c['m'], 'v': 1 if c['v'] else 0, 'k': c['k']}
            if c['v']:
                i = find(c['p'])
                if i is not None: e['i'] = i
                else: e['p'] = c['p']; miss += 1
            cd.append(e)
        m['cd'] = cd; hit += 1
    print('kaarten met minuut gekoppeld aan', hit, 'wedstrijden; VVV-namen niet gevonden:', miss)
# ---------- oudere duels: kaartenlijst uit de opstelling, minuut uit Transfermarkt ----------
# Vóór 2007 hebben voetbal.com en Transfermarkt meestal geen kaartminuten (TM: 121.27... = onbekend).
# Alle kaarten uit de opstelling komen in cd (de site toont dan alleen cd); de minuut alleen als Transfermarkt
# dezelfde kaart voor dezelfde speler noemt mét minuut.
_WFK = collections.defaultdict(list)   # voetbal.com (wf.txt kolom 14): kaarten met minuut, per datum
for _l in open('wf.txt', encoding='utf-8'):
    _f = _l.rstrip('\n').split('¦')
    if len(_f) < 15 or not _f[14]: continue
    _mm = re.match(r'(\d\d)\.(\d\d)\.(\d{4})', _f[3])
    if not _mm: continue
    _dd = f'{_mm.group(3)}-{_mm.group(2)}-{_mm.group(1)}'
    for _k in _f[14].split(';'):
        _p = _k.split('|')
        if len(_p) >= 4 and _p[1].strip() and _p[0] == _f[5]:   # alleen kaarten van VVV (kolom 5 = H/A van VVV)
            _WFK[_dd].append((_p[1].strip().rstrip('.').replace('.+', '+'), {'yellow': 'y', 'yellow-red': 'yr', 'red': 'r'}.get(_p[2], _p[2]), '|'.join(_p[3:])))
_ntm = _ntm_min = 0
for m in M:
    if m['c'] in 'VX' or m.get('cd') or not m.get('lu'): continue
    _kaarten = []
    for _l in m['lu']:
        _geel, _rood = (_l[3] if len(_l) > 3 else 0), (_l[4] if len(_l) > 4 else 0)
        if _geel >= 2: _kaarten += [(_l[0], 'y'), (_l[0], 'yr')]
        else:
            if _geel: _kaarten.append((_l[0], 'y'))
            if _rood: _kaarten.append((_l[0], 'r'))
    if not _kaarten: continue
    _t = next((x for x in TM_BY_DATE.get(date.fromisoformat(m['d']), []) if x.get('cards')), None)
    _vs = ('H' if _t['vvv_home'] else 'A') if _t else None
    _cd = []
    for _i, _k in _kaarten:
        _mi = ''
        if _t:
            _tk = {'y': 'gelb', 'yr': 'gelbrot', 'r': 'rot'}[_k]
            _c = zoek_exact_eerst([c for c in _t['cards'] if c['side'] == _vs and c['type'] == _tk], lambda c: c['who'], plist[_i]['n'])
            if _c and _c.get('min') and not str(_c['min']).startswith('121'): _mi = str(_c['min']).split('.')[0]
        if not _mi:
            _w = zoek_exact_eerst([x for x in _WFK.get(m['d'], []) if x[1] == _k], lambda x: x[2], plist[_i]['n'])
            if _w: _mi = _w[0]
        _cd.append({'m': _mi, 'v': 1, 'k': _k, 'i': _i}); _ntm_min += bool(_mi)
    m['cd'] = _cd; m.setdefault('src', {})['cd'] = 'opstelling' + ('+minuut TM/voetbal.com' if any(x['m'] for x in _cd) else ''); _ntm += 1
print('oudere duels: kaarten uit opstelling in cd:', _ntm, '| met minuut (Transfermarkt/voetbal.com):', _ntm_min)
# ---------- namen bij kaarten van de tegenstander (kaarten_tegenstander.txt) ----------
# Regels: datum¦minuut¦soort (y/yr/r)¦naam, verzameld uit de wedstrijdverslagen van voetbal.com.
# Een naam wordt alleen gezet als minuut én soort precies één kaart van de tegenstander in de data raken
# (de kaarten zelf kwamen al uit een andere bron; minuut + soort is de controle).
if os.path.exists('kaarten_tegenstander.txt'):
    _KT = collections.defaultdict(list)
    for _l in open('kaarten_tegenstander.txt', encoding='utf-8').read().splitlines():
        if not _l or _l.startswith('#'): continue
        _f = _l.split('¦'); _KT[_f[0]].append((_f[1], _f[2], _f[3]))
    _nkt = _nkt_mis = 0
    for _m in M:
        # kaarten met dezelfde minuut en soort zijn onderling gelijk: n kaarten in de data + n namen = koppelen
        _groep = collections.defaultdict(list)
        for _e in _m.get('cd') or []:
            if _e['v'] == 0 and not _e.get('p'): _groep[(_e['m'], _e['k'])].append(_e)
        for (_mi, _k), _es in _groep.items():
            _c = sorted(x[2] for x in _KT.get(_m['d'], []) if x[0] == _mi and x[1] == _k)
            if len(_c) == len(_es):
                for _e, _n in zip(_es, _c): _e['p'] = _n; _nkt += 1
            else: _nkt_mis += len(_es)
    print('kaarten tegenstander met naam:', _nkt, 'zonder:', _nkt_mis)
# ---------- clubnamen gelijktrekken (vooral oefenduels) ----------
ONAME = {'Barcelona': 'FC Barcelona', 
    'Borusia Mönchengladbach O23': 'Borussia Mönchengladbach U23', 'Borussia Mönchengladbach O23': 'Borussia Mönchengladbach U23',
    'Borussia Mönchengladbach 2': 'Borussia Mönchengladbach U23', 'Wuppertaler SV Borussia': 'Wuppertaler SV',
    'OH Leuven O23': 'OH Leuven U23', 'Schalke 04 O23': 'Schalke 04 U23',
    'MVV': 'MVV Maastricht', 'NAC': 'NAC Breda', 'Roda JC': 'Roda JC Kerkrade', 'RKC': 'RKC Waalwijk', 'RBC': 'RBC Roosendaal',
    'AGOVV': 'AGOVV Apeldoorn', 'Go Ahead': 'Go Ahead Eagles', 'TOP': 'TOP Oss', 'RKDEV': 'RK DEV',
    'Schwarz Weiss Essen': 'Schwarz-Weiss Essen', 'RCH': 'Racing Club Heemstede', ' AEK': 'AEK Athene', 'Westerlo': 'KVC Westerlo', 'FC Viktoria Köln 1904': 'Viktoria Köln',
}
for m in M:
    new = ONAME.get(m['o'])
    if new:
        parts = m['n'].split(' - ')
        if len(parts) == 2:
            i = 1 if m['h'] else 0
            if parts[i] == m['o']: parts[i] = new; m['n'] = ' - '.join(parts)
        m['o'] = new
for _t in TABLES.values():
    for _r in _t['rows']:
        if _r[1] in ONAME: _r[1] = ONAME[_r[1]]
CLUBS = {}
for line in open('clubs_meta.txt', encoding='utf-8').read().splitlines():
    if not line.strip() or line.startswith('#'): continue
    f = line.split('|')
    # een naam die in het betaald voetbal via ONAME wordt gelijkgetrokken, kan in de amateurtijd als tegenstander blijven staan
    # (MVV, NAC, TOP); daarom geen regel overslaan
    CLUBS[f[0]] = [f[1], f[2]] + ([f[3]] if len(f) > 3 and f[3] else [])
CCOL = {}
for line in open('club_colors.txt', encoding='utf-8').read().splitlines():
    if line.strip() and not line.startswith('#'):
        f = line.split('|'); CCOL[f[0]] = [f[1], f[2]]
# posities (voetbal.com selecties): sleutel achternaam.voorletter
import unicodedata as _ud
def _pk(n):
    w = re.sub(r'[^a-z ]', '', _ud.normalize('NFD', n).encode('ascii', 'ignore').decode().lower()).split()
    return (w[-1] + '.' + w[0][0]) if w else ''
POSV = {}
if os.path.exists('pos_vb.txt'):
    for tok in open('pos_vb.txt', encoding='utf-8').read().split():
        k, _, v = tok.rpartition(':'); POSV[k] = v
npos = 0
PALIAS = {'Eugène Hanssen': 'hanssen.g', 'Youssef El-Akchaoui': 'akchaoui.y', 'Pesqueira Josué': 'josue.j', 'Gonzalo García': 'gonzalo.g'}
_sur = collections.defaultdict(set)
for k, v in POSV.items(): _sur[k.rsplit('.', 1)[0]].add(v[0])
for p in plist:
    v = POSV.get(PALIAS.get(p['n'], _pk(p['n'])))
    if v: p['pos'] = v[0]; npos += 1
_pf = {l.split('|')[0]: l.split('|')[1].strip() for l in open('pos_fix.txt', encoding='utf-8').read().splitlines() if '|' in l and not l.startswith('#')} if os.path.exists('pos_fix.txt') else {}
for p in plist:
    if p['n'] in _pf: p['pos'] = _pf[p['n']]
print('posities gekoppeld:', npos, 'van', len(plist))
print('handmatige posities:', len(_pf))
SQUAD = []
for line in open('squad.txt', encoding='utf-8').read().splitlines():
    if line.strip() and not line.startswith('#'):
        f = line.split('|'); _i = pid(f[1])
        if not plist[_i].get('b') and BX.get(f[1]): plist[_i]['b'] = BX[f[1]]
        SQUAD.append({'i': pid(f[1]), 'nr': f[0], 'pos': (f[2:3] or [''])[0], 'k': 1 if f[2:3] == ['K'] else 0})

# ---------- bekerronde per wedstrijd (Transfermarkt, anders voetbal.com) ----------
def _rnorm(r):
    r = r.strip()
    r = re.sub(r'(\d)e Ronde', r'\1e ronde', r).replace('Halve Finale', 'Halve finale')
    if r.startswith('Groep '): r = 'Groepsfase (groep ' + r[6:] + ')'
    return r
_MON = {'jan': 1, 'feb': 2, 'mrt': 3, 'apr': 4, 'mei': 5, 'jun': 6, 'jul': 7, 'aug': 8, 'sep': 9, 'okt': 10, 'nov': 11, 'dec': 12}
_RD = {}
if os.path.exists('wf.txt'):
    for l in open('wf.txt', encoding='utf-8'):
        f = l.rstrip('\n').split('¦')
        if len(f) > 4 and 'eker' in f[2]:
            mm = re.match(r'(\d\d)\.(\d\d)\.(\d{4})', f[3])
            if mm: _RD[f'{mm.group(3)}-{mm.group(2)}-{mm.group(1)}'] = _rnorm(f[4])
if os.path.exists('tm.txt'):
    for l in open('tm.txt', encoding='utf-8'):
        f = l.rstrip('\n').split('¦')
        if len(f) < 4: continue
        mm = re.search(r'(\d+) (\w+)\.? (\d{4})', f[3])
        if mm and _MON.get(mm.group(2)[:3]): _RD[f'{mm.group(3)}-{_MON[mm.group(2)[:3]]:02d}-{int(mm.group(1)):02d}'] = _rnorm(f[2])
_nrd = 0
for _m in M:
    if _m['c'] == 'B' and _m['d'] in _RD: _m['rd'] = _RD[_m['d']]; _nrd += 1
print('bekerrondes:', _nrd)
if os.path.exists('match_fix.json'):
    _mf = json.load(open('match_fix.json', encoding='utf-8'))
    _pidx = {p['n']: i for i, p in enumerate(plist)}
    for _m in M:
        _f = _mf.get(_m['d'] + '|' + _m['o'])
        if not _f: continue
        for k, v in _f.items():
            if k.startswith('_'): continue   # toelichting/bron, niet exporteren
            if k == 'lu':
                v = [[pid(e[0])] + e[1:] for e in v]
            if k == 'src_lu':
                _m.setdefault('src', {})['lu_k'] = 'krant'; continue
            if k in ('ev', 'cd'):
                v = [dict(e) for e in v]
                for e in v:
                    if 'pn' in e: e['i'] = _pidx[e.pop('pn')]
            _m[k] = v
        _m.setdefault('src', {})['fix'] = 'handmatig'
    print('wedstrijdaanvullingen:', len(_mf))
# Doelpuntminuten van een andere bron (besluit Dave 26-12-2026): minuten_andere_bron.json, gegenereerd door minutenregel.py
# (regel in dekking_doelpunten.kies_minuut). Alleen als het doelpunt met die stand nog de oude minuut heeft.
_MAB_BRON = {}   # (datum, stand, minuut) -> bron(nen) van de overgenomen minuut; die steunen de minuut (dekking_doelpunten)
if os.path.exists('minuten_andere_bron.json'):
    _MAB = collections.defaultdict(list)
    for _t in json.load(open('minuten_andere_bron.json', encoding='utf-8'))['doelpunten']:
        _MAB[_t['datum'] + '|' + _t['tegenstander']].append(_t)
    _nmab, _mab_oud = 0, []
    for _m in M:
        for _t in _MAB.pop(_m['d'] + '|' + _m['o'], []):
            _g = [e for e in _m.get('ev') or [] if '-'.join(map(str, e.get('s') or [])) == _t['stand']]
            if len(_g) == 1 and str(_g[0].get('m')) == _t['was']:
                _g[0]['m'] = _t['wordt']; _nmab += 1
                _MAB_BRON[_m['d'], _t['stand'], _t['wordt']] = _t['bron']
            elif not (len(_g) == 1 and str(_g[0].get('m')) == _t['wordt']):
                _mab_oud.append(f"{_t['datum']} {_t['tegenstander']} {_t['stand']}")
    _mab_oud += [k for k, v in _MAB.items() if v]
    print('doelpuntminuten van een andere bron:', _nmab, '| niet meer van toepassing:', _mab_oud or 'geen')
if os.path.exists('mp.txt'):
    _pix = {p['n']: i for i, p in enumerate(plist)}
    _nmp = 0
    for _l in open('mp.txt', encoding='utf-8'):
        if _l.startswith('#') or not _l.strip(): continue
        _dt, _o, _mi, _pl, _v, _k = _l.strip().split('|')
        _D = date.fromisoformat(_dt)
        for _m in M:
            try: _md = date.fromisoformat(_m['d'])
            except Exception: continue
            if abs((_md - _D).days) <= 1 and _o.lower() in _m['o'].lower():
                _e = {'m': _mi, 'v': int(_v), 'k': 's' if _k == 'gestopt' else 'm'}
                if _v == '1' and _pl in _pix: _e['i'] = _pix[_pl]
                else: _e['p'] = _pl
                _m.setdefault('mp', []).append(_e); _nmp += 1; break
    print('gemiste strafschoppen:', _nmp)
_nref = 0
for _m in M:
    if _m.get('rf'): continue
    try: _dd = date.fromisoformat(_m['d'])
    except Exception: continue
    _c = [t for t in TM_BY_DATE.get(_dd, []) if t.get('ref') and t['ref'] != 'open']
    if len(_c) == 1: _m['rf'] = {'Martin Peréz': 'Martin Pérez'}.get(_c[0]['ref'], _c[0]['ref']); _m.setdefault('src', {})['rf'] = 'TM'; _nref += 1
print('scheidsrechters TM:', _nref)
for _m in M:
    _t = _m.get('note')
    if isinstance(_t, str) and _t:
        _r = re.search(r'Scheidsrechter:\s*([^.]+?)\.(\s|$)', _t)
        if _r and not _m.get('rf'): _m['rf'] = _r.group(1).strip()
        if _m.get('rf'): _t = re.sub(r'Scheidsrechter:\s*[^.]+?\.(\s|$)', '', _t)
        if _m.get('a'): _t = re.sub(r'Toeschouwers:\s*[\d.]+\.(\s|$)', '', _t)
        _t = _t.strip()
        if _t: _m['note'] = _t
        else: _m.pop('note', None)
# ---------- strafschoppenseries ----------
# Bijzonderheden als "VVV wint na strafschoppen (4-3)" worden het veld pen = [VVV, tegenstander].
# De winnaar staat met naam in de zin; het hoogste getal hoort bij de winnaar, zodat de volgorde in de
# bron (thuis-uit of winnaar eerst) niet uitmaakt. De zin zelf (met eventuele losse doelpuntmakers die
# de historiesite ervoor plakte) verdwijnt uit de bijzonderheden.
_PEN = re.compile(r"(?P<wie>[^.;]*?)\s+wint\s+(?:na\s+(?:strafschoppen|penalty'?s)\s*[:(]?\s*(?P<a>\d+)\s*-\s*(?P<b>\d+)\)?|(?P<a2>\d+)-(?P<b2>\d+)\s+na\s+strafschoppen)\.?")
_npen = 0
for _m in M:
    _t = _m.get('note')
    if not isinstance(_t, str): continue
    _r = _PEN.search(_t)
    if not _r: continue
    a, b = int(_r.group('a') or _r.group('a2')), int(_r.group('b') or _r.group('b2'))
    wie = _r.group('wie').strip()
    vvv_wint = bool(re.search(r'\bVVV(-Venlo)?$', wie))
    if not vvv_wint and not wie.endswith(_m['o'].split()[0]) and _m['o'].split()[0] not in wie:
        raise SystemExit(f"strafschoppen: winnaar onduidelijk in {_m['d']}: {_t}")
    _m['pen'] = [max(a, b), min(a, b)] if vvv_wint else [min(a, b), max(a, b)]
    rest = (_t[:_r.start()] + _t[_r.end():]).strip(' ;')
    if rest.startswith('en '):   # "... wint na penalty's (8-9) en speelt de derde wedstrijd thuis."
        rest = ('VVV' if vvv_wint else _m['o']) + ' ' + rest[3:]
    rest = re.sub(r'\s+', ' ', rest).strip()
    if rest: _m['note'] = rest
    else: _m.pop('note', None)
    _npen += 1
print('strafschoppenseries:', _npen)
_SV = json.load(open('strafschoppen.json', encoding='utf-8'))['series'] if os.path.exists('strafschoppen.json') else {}
_ids = collections.Counter()
for _m in M:
    _ids[_m['d']] += 1
    _k = _m['d'] if _ids[_m['d']] == 1 else f"{_m['d']}-{_ids[_m['d']]}"
    if _k not in _SV: continue
    _s = _SV[_k]
    if 'pen' not in _m: raise SystemExit(f'strafschoppen.json: {_k} heeft geen strafschoppenserie')
    _tel = [sum(x['r'] for x in _s['vvv']), sum(x['r'] for x in _s['tegen'])]
    if _tel != _m['pen']: raise SystemExit(f"strafschoppen.json: {_k} telt {_tel}, bijzonderheden zeggen {_m['pen']}")
    _m['pv'] = {'begin': _s.get('begin'), 'vvv': _s['vvv'], 'tegen': _s['tegen']}
    _m.setdefault('src', {})['pv'] = [b.get('url') or b['naam'] for b in _s.get('bronnen', [])]
for _m in M:
    for _e in (_m.get('ev') or []):
        if isinstance(_e.get('p'), str): _e['p'] = _e['p'].replace('van Crooy', 'van Crooij')
    if isinstance(_m.get('note'), str): _m['note'] = _m['note'].replace('van Crooy', 'van Crooij')
EAL = {'Quin Kruysen': 'Quin Kruijsen', 'Joeri Schroyen': 'Joeri Schroijen', 'Lucas Zima': 'Lukáš Zima', 'Jay Graef': 'Jay de Graef', 'Devy Hendrix': 'Devy Hendrikx', "Ismail M'Hand": "Ismail Oulad M'Hand", 'Michail Kosidis': 'Michalis Kosidis', 'Micheal Timisela': 'Michael Timisela', 'Mitchell Paulissen': 'Mitchel Paulissen', 'Leon Franciscus Emanuel Kantelberg': 'Leon Kantelberg', 'Jonas Hubert Theuerzeit': 'Jonas Theuerzeit'}
SQUADS = collections.OrderedDict()
if os.path.exists('espn_squads.txt'):
    for line in open('espn_squads.txt', encoding='utf-8').read().splitlines():
        if not line.strip() or line.startswith('#'): continue
        sn, nr, nm, ps = line.split('|')
        nm = EAL.get(nm, nm)
        SQUADS.setdefault(sn, []).append({'i': pid(nm), 'nr': nr, 'pos': ps, 'k': 1 if ps == 'K' else 0})
SQSRC = {}
if os.path.exists('own_squads.txt'):
    for line in open('own_squads.txt', encoding='utf-8').read().splitlines():
        if line.startswith('#src '):
            a, b = line[5:].split('|', 1); SQSRC[a] = b; continue
        if not line.strip() or line.startswith('#'): continue
        sn, nr, nm, ps = line.split('|')
        _i = pid(nm)
        SQUADS.setdefault(sn, []).append({'i': _i, 'nr': nr, 'pos': ps or plist[_i].get('pos', ''), 'k': 1 if (ps or plist[_i].get('pos')) == 'K' else 0})
SQUADS['2026-2027'] = SQUAD
# handmatige posities (pos_fix.txt) ook voor spelers die pas na de koppeling hierboven zijn geregistreerd
# (via match_fix.json of own_squads.txt, bijv. T. Hol)
for p in plist:
    if not p.get('pos') and p['n'] in _pf: p['pos'] = _pf[p['n']]
print('selecties ESPN:', {k: len(v) for k, v in SQUADS.items()})

# ---------- spelers uit krantenverslagen in de amateurtijd (amateur/wedstrijden.json, veld spelers) ----------
# Vooraf registreren, zodat ze een vaste persoons-ID krijgen; de opstelling zelf wordt in het amateurblok gemaakt.
if os.path.exists('amateur/wedstrijden.json'):
    for _w in beheer_laag.amateur_overlay(json.load(open('amateur/wedstrijden.json', encoding='utf-8')))['wedstrijden']:
        if _w.get('status') in ('één bron', 'bevestigd') and _w.get('d'):
            for _n in _w.get('spelers', []): pid(_n)
            for _x in _w.get('invallers', []): pid(_x['naam'])
# ---------- vaste persoons-ID's (personen_ids.tsv) ----------
# Een persoon (speler en/of clubmens) krijgt eenmalig een leesbare, vaste ID (slug van de naam).
# Het register wordt alleen aangevuld, nooit hernummerd: de beeldendatabank en URL's verwijzen hiernaar.
import unicodedata as _ud
def _slug(s):
    s = _ud.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')
_REG = 'personen_ids.tsv'
_reg = {}          # naam -> id
_used = set()
if os.path.exists(_REG):
    for _line in open(_REG, encoding='utf-8'):
        if _line.startswith('#') or not _line.strip(): continue
        _id, _nm = _line.rstrip('\n').split('\t')[:2]
        _reg[_nm] = _id; _used.add(_id)
def _person_id(name, bd=''):
    if name in _reg: return _reg[name]
    base = _slug(name) or 'persoon'
    cand = base if base not in _used else f"{base}-{(bd or '')[:4]}".rstrip('-')
    n = 2
    while cand in _used: cand = f'{base}-{n}'; n += 1
    _reg[name] = cand; _used.add(cand)
    return cand
_live = set()
for _p in plist:
    _p['id'] = _person_id(_p['n'], _p.get('b', '')); _live.add(_p['id'])
for _s in STAFF:
    _s['id'] = _person_id(_s['n'], _s.get('b', '')); _live.add(_s['id'])
# spelers die alleen via pipeline/selectie_extra.json (bron, zonder duel) bij VVV horen: ook in players, achteraan (indexen
# blijven gelijk), zodat er een spelerspagina is (chat C, 22-12-2026). Naam uit personen_ids.tsv; telt nergens mee (geen duels).
if os.path.exists('selectie_extra.json'):
    _naam_van = {_i: _nm for _nm, _i in _reg.items()}
    for _sz, _L in json.load(open('selectie_extra.json', encoding='utf-8')).get('seizoenen', {}).items():
        for _x in _L:
            if _x.get('id') in _live: continue
            assert _x.get('id') in _naam_van, f"selectie_extra.json: onbekende persoons-ID {_x.get('id')!r} (eerst in personen_ids.tsv)"
            plist.append({'n': _naam_van[_x['id']], 'b': None, 'id': _x['id'], 'zonder_duel': True}); _live.add(_x['id'])
# aanvullende persoonsgegevens (personen_extra.json, o.a. uit het beheerscherm)
if os.path.exists('personen_extra.json'):
    _PX = json.load(open('personen_extra.json', encoding='utf-8'))['personen']
    # één ID kan zowel speler als clubmens zijn (bijv. jeu-lommen): vul dan beide records aan
    _byid = {}
    for _p in list(plist) + list(STAFF): _byid.setdefault(_p['id'], []).append(_p)
    _onb = [k for k in _PX if k not in _byid]
    assert not _onb, f'personen_extra.json: onbekende persoons-ID {_onb}'
    for _k, _v in _PX.items():
        # minstens twee bronnen; een_bron: true = bewust op één (primaire) bron, bijv. een bidprentje (zie DATAMODEL)
        _alleen_bijn = set(_v) <= {'bijnamen', 'schrijfwijzen', 'notitie', 'koppeling', 'toelichting'}   # alleen bijnamen/schrijfwijzen: bron in bijnaam of notitie
        assert _alleen_bijn or len(_v.get('bronnen', [])) >= (1 if _v.get('een_bron') else 2), f'personen_extra.json: {_k} heeft te weinig bronnen'
        for _r in _byid[_k]:
            for _f in ('fn', 'gp', 'dp', 'l'):
                if _v.get(_f) and not _r.get(_f): _r[_f] = _v[_f]
            if _v.get('b') and not _r.get('b'):     # geboortedatum alleen aanvullen, nooit overschrijven
                _r['b'] = _v['b']
            if _v.get('dd') and not _r.get('dd'):   # overlijdensdatum alleen aanvullen, nooit overschrijven
                _r['dd'] = _v['dd']; _r['ds'] = _v.get('ds', _v['bronnen'][0]['naam'])
            # onvolledige sterfdatum (dj: "JJJJ" of "JJJJ-MM", besluit Dave 29-12-2026): nooit samen met dd, met bron (zie overlijden.py)
            _ovl.zet_jaar(_r, _v, _v['bronnen'][0]['naam'] if _v.get('bronnen') else None)
            # toelichting (chat C, 30-12-2026): bewust publieke uitleg bij een persoon, in alle drie de talen; `notitie` blijft intern
            if _v.get('toelichting') is not None:
                _tl = _v['toelichting']
                assert isinstance(_tl, dict) and set(_tl) == {'nl', 'de', 'en'} and all(isinstance(x, str) and x.strip() for x in _tl.values()), \
                    f'personen_extra.json: {_k} toelichting heeft precies nl, de en en nodig, alle drie ingevuld'
                _r['toel'] = {t: _tl[t].strip() for t in ('nl', 'de', 'en')}
            if _v.get('bronnen'): _r['pbron'] = [b['naam'] for b in _v['bronnen']]
            if _v.get('een_bron'): _r['pbron_een'] = 1
            # koppeling met akte of bidprentje waarschijnlijk, niet bewezen (besluit Dave 30-12-2026): vlag; de site toont de vaste regel
            if _v.get('koppeling') is not None:
                assert _v['koppeling'] == 'waarschijnlijk', f"personen_extra.json: {_k} koppeling kent alleen 'waarschijnlijk'"
                assert _r.get('b') or _r.get('dd') or _r.get('dj'), f'personen_extra.json: {_k} koppeling waarschijnlijk zonder levensdata'
                _r['kop'] = 'waarschijnlijk'
            # bijnamen (besluit Dave 29-12-2026): elk met bron, niet de weergavenaam of de voornaam daarin, geen dubbele
            if _v.get('bijnamen'):
                _wn = _v.get('naam') or _r['n']
                _bn = []
                for _bj in _v['bijnamen']:
                    _nm = (_bj.get('naam') or '').strip()
                    assert _nm and _bj.get('bronnen'), f'personen_extra.json: {_k} bijnaam zonder naam of bron'
                    assert _nm.lower() not in (_wn.lower(), _wn.split()[0].lower()), f'personen_extra.json: {_k} bijnaam {_nm!r} is de weergavenaam of de voornaam daarin'
                    assert _nm.lower() not in [x.lower() for x in _bn], f'personen_extra.json: {_k} bijnaam {_nm!r} dubbel'
                    _bn.append(_nm)
                    for _b in _bj['bronnen']:
                        if _b['naam'] not in _r.setdefault('pbron', []): _r['pbron'].append(_b['naam'])
                _r['bijn'] = _bn
            # andere schrijfwijzen (besluit Dave 29-12-2026): alleen om op te zoeken, nooit tonen; geen dubbele, niet de naam,
            # de volledige naam of een bijnaam
            if _v.get('schrijfwijzen'):
                _niet = {x.lower() for x in [_v.get('naam') or _r['n'], _r.get('fn') or ''] + list(_r.get('bijn') or []) if x}
                _sw = []
                for _x in _v['schrijfwijzen']:
                    _x = _x.strip() if isinstance(_x, str) else ''
                    assert _x, f'personen_extra.json: {_k} lege of ongeldige schrijfwijze'
                    assert _x.lower() not in _niet, f'personen_extra.json: {_k} schrijfwijze {_x!r} is de naam, volledige naam of een bijnaam'
                    assert _x.lower() not in [y.lower() for y in _sw], f'personen_extra.json: {_k} schrijfwijze {_x!r} dubbel'
                    _sw.append(_x)
                _r['sw'] = _sw
    print('personen_extra:', len(_PX))
with open(_REG, 'w', encoding='utf-8') as _f:
    _f.write('# id\tnaam  (alleen aanvullen, nooit een bestaande id wijzigen of hergebruiken)\n')
    for _nm, _id in sorted(_reg.items(), key=lambda x: x[1]):
        _f.write(f'{_id}\t{_nm}\n')

# ---------- clubnamen (clubnamen.json, onderzocht met minstens twee bronnen) ----------
CLUBNAMEN = []
if os.path.exists('clubnamen.json'):
    def _grens(v):   # jaartal zonder datum: geldt vanaf het seizoen dat in dat jaar begint
        return None if v is None else (v if len(v) == 10 else f'{v}-07-01')
    for _c in json.load(open('clubnamen.json', encoding='utf-8'))['namen']:
        _v, _t = _grens(_c['van']), _grens(_c.get('tot'))
        _c = dict(_c)
        _c['seizoenen'] = [s for s in sorted(LEVEL) if _v <= f'{s[:4]}-07-01' and (_t is None or f'{s[:4]}-07-01' < _t)]
        CLUBNAMEN.append(_c)

# ---------- clubkleuren (clubkleuren.json): tenuekleur per periode, los van de clubnaam ----------
CLUBKLEUREN = []
if os.path.exists('clubkleuren.json'):
    # alle seizoenen, ook de amateurtijd: vanaf het eerste seizoen in de data (1904-05) t/m het laatste profseizoen
    _KSZ = [f'{_j}-{_j + 1}' for _j in range(1904, int(max(LEVEL)[:4]) + 1)]
    for _k in json.load(open('clubkleuren.json', encoding='utf-8'))['perioden']:
        _k = dict(_k)
        _k['seizoenen'] = [s for s in _KSZ if _k['van'] <= s and (not _k.get('tot') or s <= _k['tot'])]
        CLUBKLEUREN.append(_k)
    # optioneel `deel` (= seizoen_delen[s][].deel): de periode geldt alleen voor dat deel van het seizoen; een periode zonder
    # `deel` geldt voor de rest (chat C, 22-12-2026). Overlap telt per seizoen en deel.
    _dubbel = sorted({f"{s}{'/' + _k['deel'] if _k.get('deel') else ''}" for s in _KSZ for _k in CLUBKLEUREN
                      if s in _k['seizoenen'] and sum(s in _x['seizoenen'] and _x.get('deel') == _k.get('deel') for _x in CLUBKLEUREN) > 1})
    assert not _dubbel, f'clubkleuren.json: perioden overlappen in {_dubbel}'

out = {
    'clubnamen': CLUBNAMEN,
    'clubkleuren': CLUBKLEUREN,
    'squads': {'src': 'ESPN', 'srcs': SQSRC, 'cur': '2026-2027', 's': SQUADS},
    'squad': {'s': '2026-2027', 'src': 'ESPN, 1 december 2026', 'p': SQUAD},
    'generated': date.today().isoformat(),
    'levels': LEVEL, 'labels': LABEL, 'types': TYPENAME,
    'players': plist,
    'matches': M,
    'fixtures': FX,
    'staff': STAFF,
    'clubs': CLUBS,
    'ccol': CCOL,
    'tables': TABLES,
}
s = json.dumps(out, ensure_ascii=False, separators=(',', ':'))
open('site/data.json', 'w', encoding='utf-8').write(s)
print('matches', len(M), 'players', len(plist), 'with birth', sum(1 for p in plist if p['b']), 'size', len(s))
print('corrections', len(corrections), collections.Counter(c[1].split(' (')[0].split(' 1')[0].split(' 2')[0] for c in corrections))
print('events src', collections.Counter(m['src'].get('ev') for m in M), 'att src', collections.Counter(m['src'].get('a') for m in M))
print('att missing', sum(1 for m in M if not m['a']))

# compact: drop empty values
_d = json.load(open('site/data.json', encoding='utf-8'))
def _cl(x):
    if isinstance(x, dict): return {k: _cl(v) for k, v in x.items() if v not in (None, '', [], {})}
    if isinstance(x, list): return [_cl(v) for v in x]
    return x
# ---------- één naam per club (club_aliassen.json) ----------
_CA = json.load(open('club_aliassen.json', encoding='utf-8'))
# samengevoegde clubs (besluit Dave 30-12-2026): werken als `overal`; naam_toen → het duel houdt de naam van toen (ot, n)
_CA_SV = _CA.get('samengevoegd', {})
for _k, _v in _CA_SV.items():
    assert _k not in _CA['overal'] and _v['wordt'] not in _CA_SV and _v.get('reden'), f'club_aliassen.json samengevoegd {_k}: dubbel, keten of zonder reden'
    _CA['overal'][_k] = _v['wordt']
def _seiz(dd):
    y, mo = int(dd[:4]), int(dd[5:7]); return f'{y}-{y+1}' if mo >= 7 else f'{y-1}-{y}'
def clubnaam(n, seizoen=None):
    """Vaste clubnaam; seizoen (JJJJ-JJJJ) voor namen die alleen in een bepaalde periode iets anders betekenen."""
    n = _CA['overal'].get(n, n)
    if seizoen:
        for _r in _CA['per_seizoen']:
            if n == _r['naam'] and seizoen <= _r['tm'] and seizoen >= _r.get('van', '0000'): return _r['wordt']
    return _CA['overal'].get(n, n)
_nca = collections.Counter()
for _m in _d['matches']:
    _o = clubnaam(_m['o'], _m.get('s') or _seiz(_m['d']))
    if _o != _m['o']:
        _nca['wedstrijden'] += 1
        if _CA_SV.get(_m['o'], {}).get('naam_toen'):
            _m['ot'] = _m['o']; _nca['naam van toen'] += 1   # `n` houdt de naam van toen (zie onder, na de VVV-naam)
        elif _m.get('n'): _m['n'] = _m['n'].replace(_m['o'], _o)
        _m['o'] = _o
for _s, _t in _d['tables'].items():
    for _row in _t['rows']:
        _n = clubnaam(_row[1], _s)
        if _n != _row[1] and _row[1] not in ('VVV', 'FC VVV', 'VVV-Venlo'): _row[1] = _n; _nca['standen'] += 1
# naam van VVV zelf per periode (clubnamen.json): standen op de einddatum van het seizoen, wedstrijden op de speeldatum
def _vvvnaam(dt):
    for _c in CLUBNAMEN:
        _v = _c['van'] if len(_c['van']) == 10 else (f"{_c['van']}-01" if len(_c['van']) == 7 else f"{_c['van']}-07-01")
        _t = _c.get('tot')
        _t = None if _t is None else (_t if len(_t) == 10 else (f'{_t}-10' if len(_t) == 7 else f'{_t}-07-01'))
        if _v <= dt and (_t is None or dt < _t): return _c['naam']
    return None
_VVVN = ('VVV', 'FC VVV', 'VVV-Venlo', "SC VVV '03")
for _s, _t in _d['tables'].items():
    if _t.get('amateur') or _s < '1954-1955': continue
    _vn = _vvvnaam(f'{_s[5:]}-06-30')
    for _row in _t['rows']:
        if _row[9] and _vn and _row[1] in _VVVN and _row[1] != _vn: _row[1] = _vn; _nca['vvv-naam standen'] += 1
for _m in _d['matches']:
    if _m.get('ploeg') or _m['d'] < '1954-08-01': continue
    _vn = _vvvnaam(_m['d']); _pp = _m['n'].split(' - ')
    if _vn and len(_pp) == 2:
        _i = 0 if _m.get('h') else 1
        if _pp[_i] in _VVVN and _pp[_i] != _vn:
            _pp[_i] = _vn; _m['n'] = ' - '.join(_pp); _nca['vvv-naam wedstrijden'] += 1
for _f in _d['fixtures']:
    _n = clubnaam(_f['o'], _seiz(_f['d']))
    if _n != _f['o']:
        if _f.get('n'): _f['n'] = _f['n'].replace(_f['o'], _n)
        _f['o'] = _n; _nca['programma'] += 1
for _k in list(_d['clubs']):
    _n = clubnaam(_k)
    if _n != _k:
        _v = _d['clubs'].pop(_k); _d['clubs'].setdefault(_n, _v); _nca['clubs'] += 1
_d['clubaliassen'] = dict(sorted(_CA['overal'].items()))
print('clubnamen gelijkgetrokken:', dict(_nca))
_d['matches'] = [_cl(m) for m in _d['matches']]
json.dump(_d['matches'], open('/tmp/precompact.json','w'), ensure_ascii=False)
# compact (uitgepakt in index.html: unpack())
def _so(dd):
    y, mo = int(dd[:4]), int(dd[5:7]); return f'{y}-{y+1}' if mo >= 7 else f'{y-1}-{y}'
_K = {'VVV-Venlo': 0, 'VVV': 1, 'FC VVV': 2}
for i, m in enumerate(_d['matches']):
    assert m.pop('id') == i
    if m.get('s') == _so(m['d']): del m['s']
    if m['d'] < '1954-08-01': m['tp'] = 'A'   # amateurtijd (voor het betaald voetbal); ontbreekt = betaald voetbal
    parts = m['n'].split(' - ')
    if len(parts) == 2:
        k = parts[0 if m.get('h') else 1]; o2 = parts[1 if m.get('h') else 0]
        if k in _K and o2 == m['o']:
            del m['n']
            if _K[k]: m['k'] = _K[k]
    if 'lu' in m:
        for l in m['lu']:
            while len(l) > 2 and not l[-1]: l.pop()
    for e in m.get('ev', []):
        if 'i' in e and _d['players'][e['i']]['n'] == e.get('p'): del e['p']
_d['fmt'] = 4   # 4 sinds 28-12-2026: type E vervalt (Intertoto = zomertoernooi); 3: matches[].raw verdwenen (docs/DATAMODEL.md, Versies)

# ---------- oprichting en jubilea (pipeline/oprichting.json, Delpher) ----------
if os.path.exists('oprichting.json'):
    _opr = json.load(open('oprichting.json', encoding='utf-8'))
    _opr.pop('_uitleg', None)
    for _b in _opr.get('bronnen', []):
        if _b.get('urn'): _b['url'] = 'https://resolver.kb.nl/resolve?urn=' + _b['urn']
    _d['oprichting'] = _opr
    print('oprichting:', len(_opr.get('oprichters', [])), 'oprichters,', len(_opr.get('jubilea', [])), 'jubilea,', len(_opr.get('bronnen', [])), 'bronnen')

# ---------- krantenverslagen 1954-55 (kranten_1954_55.json): alleen lege velden vullen ----------
if os.path.exists('kranten_1954_55.json'):
    _KR = json.load(open('kranten_1954_55.json', encoding='utf-8'))['wedstrijden']
    if os.path.exists('kranten_oefen_1955_59.json'):   # oefenduels 1955-59 (opstellingen voor Gijs Nass, 16-12-2026)
        _KR = {**_KR, **json.load(open('kranten_oefen_1955_59.json', encoding='utf-8'))['wedstrijden']}
    _PN = {p['n']: i for i, p in enumerate(_d['players'])}
    _nkr = 0
    for _m in _d['matches']:
        _w = _KR.get(f"{_m['d']}|{_m['o']}")
        if not _w: continue
        _nkr += 1
        _src = _m.setdefault('src', {})
        for _k in ('ht', 'rf', 'a'):
            if _w.get(_k) and not _m.get(_k): _m[_k] = _w[_k]; _src[_k] = 'kranten'
        for _e in (_m.get('ev') or []):
            _t = f"{_e['s'][0]}-{_e['s'][1]}"
            if _t in _w.get('m', {}) and not _e.get('m'): _e['m'] = _w['m'][_t]
        if _w.get('lu') and not _m.get('lu'):
            # naam, of [naam, basis, wissel] (bijv. ["Gijs Nass", 0, "I46"])
            _m['lu'] = [[_PN[_n], 1] if isinstance(_n, str) else [_PN[_n[0]], _n[1], 0, 0, 0, _n[2]] if len(_n) > 2 and _n[2] else [_PN[_n[0]], _n[1]] for _n in _w['lu']]
            _src['lu'] = 'kranten (onvolledig)'
        if _w.get('ev') and not _m.get('ev'):
            _ev, _st = [], [0, 0]
            for _g in _w['ev']:
                _v = _g[1] == 1
                _st[0 if _v == bool(_m['h']) else 1] += 1
                _e = {'m': _g[0], 's': list(_st), 'v': 1 if _v else 0}
                if len(_g) > 3: _e['f'] = _g[3]
                if _v and _e.get('f') != 'ed': _e['i'] = _PN[_g[2]]
                else: _e['p'] = _g[2]
                _ev.append(_e)
            assert _st == ([_m['gf'], _m['ga']] if _m['h'] else [_m['ga'], _m['gf']]), _m['d']
            _m['ev'] = _ev; _src['ev'] = 'kranten'
            _gc = collections.Counter(_e['i'] for _e in _ev if 'i' in _e)
            for _l in (_m.get('lu') or []):
                if _gc.get(_l[0]):
                    while len(_l) < 3: _l.append(0)
                    if not _l[2]: _l[2] = _gc[_l[0]]
        for _naam, _g in _w.get('lu_doelpunten', {}).items():
            for _l in (_m.get('lu') or []):
                if _l[0] == _PN[_naam]:
                    while len(_l) < 3: _l.append(0)
                    _l[2] = _g
                    while len(_l) > 2 and not _l[-1]: _l.pop()
        for _naam, _min in _w.get('wissels', []):
            _lu = _m.get('lu') or []
            _uit = [l for l in _lu if l[0] == _PN[_naam] and len(l) > 5 and l[5] == 'U']
            _in = [l for l in _lu if len(l) > 5 and l[5] == 'I']
            if len(_uit) == 1:
                _uit[0][5] = 'U' + _min
                if len(_in) == 1: _in[0][5] = 'I' + _min
        if _w.get('cd') and not _m.get('cd'):
            _m['cd'] = [{k: (v if k != 'i_naam' else None) for k, v in c.items() if k != 'i_naam'} | ({'i': _PN[c['i_naam']]} if 'i_naam' in c else {}) for c in _w['cd']]
            _src['cd'] = 'kranten'
        if _w.get('note') and _w['note'] not in (_m.get('note') or ''):
            _m['note'] = ((_m.get('note') or '') + ' ' + _w['note']).strip()
        for _b in _w.get('bronnen', []):
            _m.setdefault('bronnen', [])
            if _b not in _m['bronnen']: _m['bronnen'].append(_b)
    print('krantenverslagen 1954-55 toegepast:', _nkr)

# ---------- voetbalarchieven.nl: ontbrekende toeschouwers, scheidsrechters en scoreverlopen (profperiode) ----------
# Toeschouwers en scheidsrechter: één bron volstaat (besluit Dave 06-12-2026). Scoreverloop: alleen als de
# VVV-doelpuntenmakers per speler kloppen met de doelpunten in de opstelling (tweede bron).
_VPF = 'voetbalarchieven_prof.json'
if os.path.exists(_VPF):
    import unicodedata as _ud, difflib as _dl
    def _asc(s): return _ud.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower().strip()
    def _verloop(txt, thuis_vvv):
        if not txt or not re.search(r'\d+-\d+', txt): return None
        txt = re.sub(r'\((?:sr|ts)[^)]*\)', '', txt).replace('(e.d)', '(e.d.)').strip().rstrip(',')
        ev, prev = [], (0, 0)
        for part in re.split(r',\s*(?=\d+-\d+)', txt.replace('. ', ', ')):
            mm = re.match(r'((?:\d+-\d+(?:\s*\(pen\))?(?:,\s*|\s+en\s+))*\d+-\d+)\s*(.*)$', part.strip().rstrip(','))
            if not mm: return None
            naam, f = mm.group(2).strip(), None
            pens = re.findall(r'(\d+-\d+)\s*\(pen\)', mm.group(1))
            if '(pen)' in naam: f = 'pen'; naam = naam.replace('(pen)', '').strip()
            if '(e.d.)' in naam: f = 'ed'; naam = naam.replace('(e.d.)', '').strip()
            if naam.lower() in ('onbekend', '?'): naam = ''
            for st in re.findall(r'\d+-\d+', mm.group(1)):
                a, b = map(int, st.split('-'))
                if (a, b) == (prev[0] + 1, prev[1]): kant = 0
                elif (a, b) == (prev[0], prev[1] + 1): kant = 1
                else: return None
                e = {'v': 1 if (kant == 0) == thuis_vvv else 0, 's': [a, b]}
                ff = 'pen' if st in pens else f
                if ff: e['f'] = ff
                if naam and ff != 'ed': e['p'] = naam
                elif naam: e['p_ed'] = naam
                ev.append(e); prev = (a, b)
        return ev
    _vrows = []
    for _r in json.load(open(_VPF, encoding='utf-8'))['rijen']:
        _rest = _r[5:]
        _ref = _att = None
        if len(_r) == 8: _ref, _att, _vl = _rest
        elif len(_r) == 7: _att, _vl = _rest
        else: _vl = _rest[-1] if _rest else ''
        _vrows.append({'d': date(*map(int, reversed(_r[1].split('/')))), 'h': _r[2], 'u': _r[4].replace(' ', ''), 'ref': _ref, 'att': _att, 'vl': _vl})
    _scheids = collections.defaultdict(lambda: collections.defaultdict(list))   # achternaam -> naam -> jaren
    for _m in _d['matches']:
        if _m.get('rf'): _scheids[_asc(_m['rf']).split()[-1]][_m['rf']].append(int(_m['d'][:4]))
    def _scheidsnaam(n, jaar):
        n = re.sub(r'([A-Z]\.)\s+(?=[A-Z]\.)', r'\1', n.strip()).replace('v. ', 'van ')
        sur = _asc(n).split()[-1] if n else ''
        kand = {k: v for k, v in _scheids.get(sur, {}).items() if any(abs(j - jaar) <= 4 for j in v)}
        if len(kand) == 1: return next(iter(kand))
        return n
    _nvp = collections.Counter(); _vp_afwijk = []
    for _m in _d['matches']:
        if _m.get('tp') == 'A' or _m['c'] in 'VX' or _m['d'] < '1954-08': continue
        _need_ev = len(_m.get('ev') or []) < _m['gf'] + _m['ga']
        if _m.get('a') and _m.get('rf') and not _need_ev: continue
        _md = date.fromisoformat(_m['d'])
        _sc = f"{_m['gf']}-{_m['ga']}" if _m['h'] else f"{_m['ga']}-{_m['gf']}"
        _x = next((x for x in _vrows if abs((x['d'] - _md).days) <= 1 and ('VVV' in x['h']) == bool(_m['h']) and x['u'].startswith(_sc)), None)
        if not _x: continue
        _m.setdefault('src', {})
        if not _m.get('a') and _x['att'] and re.fullmatch(r'[\d.]+', _x['att']):
            _m['a'] = int(_x['att'].replace('.', '')); _m['src']['a'] = 'voetbalarchieven'; _nvp['toeschouwers'] += 1
        if not _m.get('rf') and _x['ref'] and _x['ref'] not in ('-', '?'):
            _m['rf'] = _scheidsnaam(_x['ref'], _md.year); _m['src']['rf'] = 'voetbalarchieven'; _nvp['scheidsrechters'] += 1
        if _need_ev and _m.get('lu'):
            _ev = _verloop(_x['vl'], bool(_m['h']))
            if not _ev or len(_ev) != _m['gf'] + _m['ga']: continue
            _lug = {l[0]: (l[2] if len(l) > 2 else 0) for l in _m['lu']}
            _ok = True; _gebruikt = collections.Counter()
            for e in _ev:
                if e['v'] != 1 or e.get('f') == 'ed': continue
                _n = _asc(e.get('p', ''))
                _sur = _n.split()[-1] if _n else ''
                _hits = [i for i in _lug if _sur and _dl.SequenceMatcher(None, _asc(_d['players'][i]['n']).split()[-1], _sur).ratio() >= 0.8]
                if len(_hits) != 1: _ok = False; break
                e['i'] = _hits[0]; _gebruikt[_hits[0]] += 1
            if _ok and all(_gebruikt[i] == g for i, g in _lug.items()) and sum(_gebruikt.values()) == sum(_lug.values()):
                for e in _ev:
                    if 'i' in e: e.pop('p', None)
                    if 'p_ed' in e: e['p'] = e.pop('p_ed')
                _m['ev'] = _ev; _m['src']['ev'] = 'voetbalarchieven+opstelling'; _nvp['scoreverlopen'] += 1
            else:
                _vp_afwijk.append(f"{_m['d']} {_m['o']}: voetbalarchieven {_x['vl']}")
    print('voetbalarchieven aangevuld:', dict(_nvp), '| scoreverloop wijkt af van opstelling:', len(_vp_afwijk))
    open('voetbalarchieven_afwijkingen.txt', 'w', encoding='utf-8').write('\n'.join(_vp_afwijk) + '\n')

# ---------- amateurtijd (pipeline/amateur/wedstrijden.json) ----------
# Voor de amateurtijd is één bron voldoende (afspraak met Dave); zulke duels krijgen een_bron=true.
_AM = 'amateur/wedstrijden.json'
if os.path.exists(_AM):
    _am = []
    _AMJ = beheer_laag.amateur_overlay(json.load(open(_AM, encoding='utf-8')))   # Daves invoer uit het beheerscherm gaat voor
    for _w in _AMJ['wedstrijden']:
        if _w.get('status') not in ('één bron', 'bevestigd'): continue
        if not _w.get('d'): continue
        _r = {k: _w[k] for k in ('d', 'h', 'o', 'gf', 'ga', 'ht', 'rf', 'rd', 'a', 'plaats', 'stadion', 'competitie', 'soort', 'toernooi', 'prijs', 'duur', 'verlenging', 'pen', 'na_protest') if _w.get(k) not in (None, '')}   # soort/toernooi/prijs: toernooien (besluit 10-12-2026); pen = [VVV, tegenstander] (chat C 29-12-2026)
        if _CA_SV.get(_r['o'], {}).get('naam_toen'): _r['ot'] = _r['o']   # naam van toen bij een samengevoegde club
        _r['o'] = clubnaam(_r['o'], _w.get('seizoen'))
        if _r.get('ot') == _r['o']: del _r['ot']
        _trn = _AMJ.get('trainers', {}).get(_w.get('seizoen', ''))
        if _w.get('seizoen') == '1947-1948' and _w.get('d', '') >= '1948-01-01': _trn = 'Toon van Beek'   # vermoedelijk opvolger van Davis
        if _trn: _r['tr'] = _trn
        if _w.get('seizoen'): _r['s'] = _w['seizoen']
        _r['tp'] = 'A'
        _r['c'] = _w.get('c') or 'O'
        if _w.get('ev'): _r['ev'] = [{k: v for k, v in e.items() if k != 'notitie'} for e in _w['ev']]
        if _w.get('spelers'):
            _goals = collections.Counter(e.get('p') for e in _w.get('ev', []) if e.get('v') == 1 and e.get('f') != 'ed')
            _r['lu'] = [[players[_n], 1, _goals.get(_n, 0), 0, 0, ''] for _n in _w['spelers']]
            # wissels (schema: docs/DATAMODEL.md, Brondata amateurtijd): invallers {naam, voor?, m?} en
            # uitgevallen {naam, m?} (eruit zonder vervanger) -> de wisselcodes I<m>/U<m> van lu[5]
            _rij = {_n: _l for _n, _l in zip(_w['spelers'], _r['lu'])}
            def _wissel(_l, _code):
                _l[5] = f"{_l[5]}/{_code}" if _l[5] else _code
            for _x in _w.get('invallers', []):
                if _x['naam'] in _rij:
                    raise SystemExit(f"amateur {_w['d']}: invaller {_x['naam']} staat al in spelers of is dubbel")
                _l = [players[_x['naam']], 0, _goals.get(_x['naam'], 0), 0, 0, '']
                _wissel(_l, 'I' + str(_x.get('m', '')))
                if _x.get('voor'):
                    if _x['voor'] not in _rij:
                        raise SystemExit(f"amateur {_w['d']}: {_x['naam']} valt in voor {_x['voor']}, die niet in spelers/invallers staat")
                    _wissel(_rij[_x['voor']], 'U' + str(_x.get('m', '')))
                _rij[_x['naam']] = _l; _r['lu'].append(_l)
            for _x in _w.get('uitgevallen', []):
                if _x['naam'] not in _rij:
                    raise SystemExit(f"amateur {_w['d']}: uitgevallen speler {_x['naam']} staat niet in spelers/invallers")
                _wissel(_rij[_x['naam']], 'U' + str(_x.get('m', '')))
            for _l in _r['lu']:
                while len(_l) > 2 and not _l[-1]: _l.pop()
            for e in _r.get('ev', []):
                if e.get('v') == 1 and e.get('f') != 'ed' and e.get('p') in _rij: e['i'] = players[e.pop('p')]
            _r.setdefault('src', {})['lu'] = 'krantenverslag (onvolledig)'
        if _w.get('mp'): _r['mp'] = [{k: v for k, v in e.items() if k != 'notitie'} for e in _w['mp']]
        _notes = [x for x in (_w.get('note'), _w.get('datum_notitie'), _w.get('c_notitie')) if x]
        if _notes: _r['note'] = ' '.join(_notes)
        _r['bronnen'] = [f"{b['naam']} {b.get('datum', '')}".strip() for b in _w.get('bronnen', [])]
        # één bron: minder dan twee bronregels, of zo gemarkeerd in de brondata (een_bron/status), ook als
        # er twee regels uit dezelfde krant zijn (aankondiging + verslag)
        if len(_r['bronnen']) < 2 or _w.get('een_bron') or _w.get('status') == 'één bron': _r['een_bron'] = True
        _r.setdefault('src', {})
        _am.append(_r)
    if _am:
        _d['types'].setdefault('O', 'Type onbekend')
        _d['matches'] = sorted(_am, key=lambda m: m['d']) + _d['matches']
        print('amateurduels:', len(_am))
    # eindstanden amateurtijd (meestal voetbalarchieven.nl, via scripts/merge_voetbalarchieven.py; anders de krant uit bron.naam)
    for _s, _st in _AMJ.get('standen', {}).items():
        if _s in _d['tables']: continue
        _bn = (_st.get('bron') or {}).get('naam', '')
        _d['tables'][_s] = {'src': _bn if _bn and not _bn.startswith('voetbalarchieven.nl') else 'voetbalarchieven.nl',
                            'competitie': _st['competitie'], 'amateur': True,
                            'rows': [[_r[0], _r[1] if _r[9] else clubnaam(_r[1], _s)] + _r[2:] for _r in _st['rows']]}
        if _st.get('notitie'): _d['tables'][_s]['notitie'] = _st['notitie']
        # tussenstand (datum: de stand is geen eindstand) en eindplaats van VVV met bron, los van de stand (chat C, 23-12-2026)
        # berekend {duels, van}: door ons uit de bekende uitslagen berekende, onvolledige stand (chat C, 1-1-2027; berekende_stand.py)
        for _k in ('tussenstand', 'eindplaats', 'berekend'):
            if _st.get(_k): _d['tables'][_s][_k] = _st[_k]
        _bf = berekende_stand.fouten(_d['tables'][_s])
        assert not _bf, f'standen {_s}: ' + '; '.join(_bf)
        _bl_ = (_st.get('bron') or {}).get('url') or (f"https://resolver.kb.nl/resolve?urn={_st['bron']['delpher']}" if (_st.get('bron') or {}).get('delpher') else None)
        if _bl_: _d['tables'][_s]['link'] = _bl_
# ---------- eigen doelpunten van VVV-spelers ----------
# Staat een doelpunt van de tegenstander op naam van een VVV-speler uit de opstelling, en heeft die speler in
# de opstelling een doelpunt dat de uitslag te hoog maakt, dan is het een eigen doelpunt: niet meetellen bij
# de speler, in het scoreverloop f="ed" (eigen doelpunt) met de speler-index.
_ned = 0
for _m in _d['matches']:
    _lu, _ev = _m.get('lu') or [], _m.get('ev') or []
    if not _lu or len(_ev) != _m['gf'] + _m['ga']: continue
    _ed_t = sum(1 for e in _ev if e.get('v') == 1 and e.get('f') == 'ed')
    _over = sum(l[2] for l in _lu if len(l) > 2) - (_m['gf'] - _ed_t)
    if _over <= 0: continue
    _kand = []
    for e in _ev:
        if e.get('v') != 0 or e.get('f') == 'ed' or not e.get('p'): continue
        l = next((l for l in _lu if _d['players'][l[0]]['n'] == e['p'] and len(l) > 2 and l[2] > 0), None)
        if l: _kand.append((e, l))
    if len(_kand) != _over: continue   # niet eenduidig: blijft op de controlelijst
    for e, l in _kand:
        l[2] -= 1; e['f'] = 'ed'; e['i'] = l[0]; del e['p']
        while len(l) > 2 and not l[-1]: l.pop()
        _m.setdefault('src', {})['ed'] = 'afgeleid'; _ned += 1
print('eigen doelpunten VVV-spelers gecorrigeerd:', _ned)
# ---------- ruststand uit het scoreverloop ----------
# Alleen als het scoreverloop compleet is (aantal doelpunten = uitslag, elk met minuut) en de laatste
# stand gelijk is aan de eindstand. Een doelpunt in "45+2" telt voor de eerste helft. src.ht = "berekend".
def _min(x):
    try: return int(str(x).split('+')[0])
    except ValueError: return None
_nht = 0
for _m in _d['matches']:
    if _m.get('ht'): continue
    _ev = _m.get('ev') or []
    _eind = [_m['gf'], _m['ga']] if _m['h'] else [_m['ga'], _m['gf']]
    if _m['gf'] + _m['ga'] == 0:
        _ht = [0, 0]
    else:
        if len(_ev) != _m['gf'] + _m['ga'] or any(_min(e.get('m')) is None or 's' not in e for e in _ev): continue
        _ev = sorted(_ev, key=lambda e: (_min(e['m']), int(str(e['m']).split('+')[1]) if '+' in str(e['m']) else 0))
        if list(_ev[-1]['s']) != _eind: continue
        _eh = [e for e in _ev if _min(e['m']) <= 45]
        _ht = list(_eh[-1]['s']) if _eh else [0, 0]
        if len(_eh) != sum(_ht): continue   # volgorde klopt niet met de standen
    if _m['gf'] + _m['ga'] == 0 and _m['c'] == 'V' and not _ev and not _m.get('lu'): continue  # oefenduel zonder gegevens
    _m['ht'] = f'{_ht[0]}-{_ht[1]}'; _m.setdefault('src', {})['ht'] = 'berekend'; _nht += 1
print('ruststanden berekend:', _nht)
# ---------- seizoensdelen (één seizoen, twee clubs: 1954-55 NBVB/KNVB) ----------
# Een seizoen met seizoen_delen heeft per deel een eigen club, bond, competitie, selectie en stand.
def _sz(m):
    if m.get('s'): return m['s']
    y, mo = int(m['d'][:4]), int(m['d'][5:7]); return f'{y}-{y+1}' if mo >= 7 else f'{y-1}-{y}'
def _selectie(ms):
    sel = {}
    for m in ms:
        off = m['c'] in 'CBPER'
        for l in m.get('lu', []):
            r = sel.setdefault(l[0], {'i': l[0], 'id': _d['players'][l[0]]['id'], 'naam': _d['players'][l[0]]['n'],
                                      'pos': _d['players'][l[0]].get('pos', ''), 'officieel': 0, 'oefen': 0, 'goals': 0})
            if off: r['officieel'] += 1; r['goals'] += l[2] if len(l) > 2 else 0
            else: r['oefen'] += 1
    return sorted(sel.values(), key=lambda r: ({'K': 0, 'V': 1, 'M': 2, 'A': 3}.get(r['pos'], 4), -r['officieel'], r['naam']))
_d['seizoen_delen'] = {}
# Vaste wedstrijd-ID's (chat C, 14-12-2026): veld `wid` per duel, vastgelegd in wedstrijd_ids.json; duels van
# dezelfde dag staan in de volgorde van hun ID. Nieuwe duels via het beheerscherm komen verderop (zie onderaan).
import wedstrijd_ids
wedstrijd_ids.zet(_d['matches'])
_WID = {id(_m): _m['wid'] for _m in _d['matches']}
if os.path.exists('sportclub_venlo54.json'):
    _SV = json.load(open('sportclub_venlo54.json', encoding='utf-8'))
    _sz0 = '1954-1955'
    _ms_sv = [m for m in _d['matches'] if m.get('ploeg') == _SV['ploeg']]
    _KN = json.load(open('knvb_najaar1954.json', encoding='utf-8')) if os.path.exists('knvb_najaar1954.json') else None
    _kn_d = {w['d'] for w in _KN['wedstrijden']} if _KN else set()
    # KNVB-najaar = elk duel van VVV zelf (geen `ploeg`) in 1954-55 vóór de fusie van 26-11-1954: de competitieduels, de Zilveren Bal
    # en de oefenduels van de voorbereiding (zoals Borussia Mönchengladbach 8-8-1954; chat C, 30-12-2026). Sportclub Venlo '54 heeft `ploeg`.
    _ms_kn = [m for m in _d['matches'] if not m.get('ploeg') and ((m['d'] in _kn_d and m.get('competitie', '').startswith('Eerste Klasse C')) or (m.get('src') or {}).get('m') == 'zilveren_bal_1954'
                                                                  or (_KN and _sz(m) == _sz0 and m['d'] < '1954-11-26'))]
    _ms_vvv = [m for m in _d['matches'] if not m.get('ploeg') and _sz(m) == _sz0 and m not in _ms_kn and m['d'] >= '1954-11-26']
    _rows = []
    for _r in _SV['stand']['rijen']:
        _pt = 2 * _r[3] + _r[4]
        _rows.append([str(_r[0]), clubnaam(_r[1], _sz0), _r[2], _r[3], _r[4], _r[5], _r[6], _r[7], f'{_pt}:{2 * _r[2] - _pt}', 1 if _r[1] == _SV['ploeg'] else 0])
    _off_vvv = [m['d'] for m in _ms_vvv if m['c'] in 'CBPER']
    def _rijen(rijen, eigen):
        out = []
        for _r in rijen:
            _pt = 2 * _r[3] + _r[4]
            out.append([str(_r[0]), clubnaam(_r[1], _sz0), _r[2], _r[3], _r[4], _r[5], _r[6], _r[7], f'{_pt}:{2 * _r[2] - _pt}', 1 if _r[1] == eigen else 0])
        return out
    _d['seizoen_delen'][_sz0] = [
        {'deel': 'NBVB', 'fase': 'najaar 1954 (afgebroken)', 'ploeg': _SV['ploeg'], 'bond': 'NBVB', 'competitie': _SV['stand']['competitie'],
         'van': min(m['d'] for m in _ms_sv), 'tot': max(m['d'] for m in _ms_sv), 'trainer': _SV['trainer'],
         'stand': {'src': ', '.join(_SV['stand']['bronnen']), 'notitie': _SV['stand']['notitie'], 'rows': _rows},
         'wedstrijden': [_WID[id(m)] for m in _ms_sv], 'selectie': _selectie(_ms_sv)},
        {'deel': 'KNVB-najaar', 'fase': 'najaar 1954 (afgebroken)', 'amateur': True, 'ploeg': 'VVV', 'bond': 'KNVB', 'competitie': _KN['competitie'], 'trainer': _KN.get('trainer'),
         'van': min(m['d'] for m in _ms_kn if m['c'] == 'C'), 'tot': max(m['d'] for m in _ms_kn),
         'stand': {'src': ', '.join(_KN['stand']['bronnen']), 'rows': _rijen(_KN['stand']['rijen'], 'VVV')},
         'notitie': 'Geen opstellingen per wedstrijd bekend; doelpuntenmakers alleen als totaal.',
         'doelpuntenmakers': {k: v for k, v in _KN['doelpuntenmakers'].items() if not k.startswith('_')},
         'wedstrijden': [_WID[id(m)] for m in _ms_kn], 'selectie_bron': _KN['selectie']['_uitleg'],
         'selectie': [dict({'naam': _sp[0], 'officieel': _sp[1], 'goals': _sp[2]}, **({'notitie': _sp[3]} if len(_sp) > 3 else {}),
                           **({'i': _pi, 'id': _d['players'][_pi]['id'], 'pos': _d['players'][_pi].get('pos', '')} if _pi is not None else {}))
                      for _sp in _KN['selectie']['spelers'] for _pi in [next((j for j, q in enumerate(_d['players']) if q['n'] == _sp[0] or q['n'] == _sp[0].replace(' sr.', '')), None)]]} if _KN else None,
        {'deel': 'KNVB', 'fase': 'na de fusie', 'ploeg': "Sportclub VVV '03", 'bond': 'KNVB', 'competitie': _d['levels'].get(_sz0, ''),
         'van': min(_off_vvv), 'tot': max(_off_vvv), 'stand': 'tables',
         'notitie': "Na de fusie van NBVB en KNVB (25-11-1954) en van Sportclub Venlo '54 met VVV (26-11-1954): nieuwe competitie vanaf 28-11-1954.",
         'wedstrijden': [_WID[id(m)] for m in _ms_vvv], 'selectie': _selectie(_ms_vvv)}]
    _d['seizoen_delen'][_sz0] = [x for x in _d['seizoen_delen'][_sz0] if x]
    print('seizoensdelen:', {k: [x['deel'] + ':' + str(len(x['selectie'])) for x in v] for k, v in _d['seizoen_delen'].items()})
# clubkleuren met `deel`: het deel moet in elk seizoen van die periode bestaan (chat C, 22-12-2026)
for _k in _d.get('clubkleuren', []):
    if _k.get('deel'):
        _mis = [s for s in _k['seizoenen'] if _k['deel'] not in {x['deel'] for x in _d['seizoen_delen'].get(s, [])}]
        assert not _mis, f"clubkleuren.json: deel {_k['deel']!r} bestaat niet in seizoen {_mis} (seizoen_delen)"
# ---------- standen: punten altijd als los getal; verliespunten apart (tweepuntentijd t/m 1994-95) ----------
# Bronnen schrijven in de tweepuntentijd soms "39:13" (punten:verliespunten). Kolom 8 wordt overal alleen
# de punten (tekst, zoals al bij de andere seizoenen); kolom 10 = verliespunten (getal) tot en met 1994-95.
def _punten(rows, seizoen):
    for _r in rows:
        _p = str(_r[8]).split(':')[0].strip()
        _r[8] = _p
        if seizoen <= '1994-1995' and _p.isdigit() and isinstance(_r[2], int):
            _vp = 2 * _r[2] - int(_p)
            while len(_r) < 11: _r.append(None)
            _r[10] = _vp
for _s0, _t0 in _d['tables'].items(): _punten(_t0['rows'], _s0)
for _s0, _delen in _d.get('seizoen_delen', {}).items():
    for _dl in _delen:
        if isinstance(_dl.get('stand'), dict): _punten(_dl['stand']['rows'], _s0)
# ---------- aanvangstijden (pipeline/aftraptijden.json, twee bronnen per tijd) ----------
# Zet t bij wedstrijden en programmaduels die nog geen t hebben; een andere t (match_fix, fx_override) wint en wordt gemeld.
# Bronnen komen later in de bronnenlijst met het veld 'aftrap'. Niet gevonden sleutels (bijv. verplaatst duel) geven alleen
# een melding, zodat de automatische bouw niet stukgaat.
_AFT, _AFT_BR = {}, {}
_aft_pad = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'aftraptijden.json')
if os.path.exists(_aft_pad):
    _aj = json.load(open(_aft_pad, encoding='utf-8'))
    _AFT_BR = _aj['bronnen']
    for _k, _v in _aj['wedstrijden'].items():
        assert re.match(r'^([01]\d|2[0-3]):[0-5]\d$', _v['t']), f'aftraptijden.json {_k}: tijd {_v["t"]}'
        assert len(set(_v['bronnen'])) >= 2 and all(b in _AFT_BR for b in _v['bronnen']), f'aftraptijden.json {_k}: minstens twee bekende bronnen nodig'
        _AFT[_k] = _v
_aft_gebruikt, _aft_n = set(), 0
for _x in _d['matches'] + _d['fixtures']:
    _k = f"{_x['d']}|{_x['o']}"
    if _k not in _AFT: continue
    _aft_gebruikt.add(_k)
    if _x.get('t') and _x['t'] != _AFT[_k]['t']:
        print(f"  let op: aanvangstijd {_k}: {_x['t']} in de data, {_AFT[_k]['t']} in aftraptijden.json (data blijft)")
        continue
    if not _x.get('t'): _x['t'] = _AFT[_k]['t']; _aft_n += 1
print('aanvangstijden:', _aft_n, 'gezet;', 'niet gevonden:', sorted(set(_AFT) - _aft_gebruikt) or 'geen')
# ESPN (één bron) vult alleen wat aftraptijden.json (twee bronnen), match_fix en fx_override leeg laten; bij een verschil wint de
# verificatie en komt er een melding, zodat een verplaatsing (die ESPN eerder weet) niet ongezien blijft: zet die dan in fx_override.txt
_espn_n = 0
for _x in _d['fixtures']:
    _te = _AFT_ESPN.get(_x['d'])
    if not _te: continue
    if not _x.get('t'): _x['t'] = _te; _espn_n += 1
    elif _x['t'] != _te: print(f"  let op: aanvangstijd {_x['d']} {_x['o']}: {_x['t']} in de data, {_te} bij ESPN (data blijft; verplaatst? zet het in fx_override.txt)")
print('aanvangstijden uit ESPN:', _espn_n, 'gezet')
# ---------- bronnenlijst per wedstrijd ----------
# Eén lijst per wedstrijd met welke bron welke gegevens levert: afgeleid uit src (per veld) en bronnen
# (krantenverslagen), aangevuld met pipeline/wedstrijd_bronnen.json (handmatig, met verschillen per bron).
_BRNAAM = {'TM': ('Transfermarkt', 'https://www.transfermarkt.nl'), 'VB': ('voetbal.com', 'https://www.voetbal.com'),
           'site': ('Clubarchief VVV-Venlo (historiesite)', None), 'WP': ('Wikipedia', 'https://nl.wikipedia.org'),
           'voetbalarchieven': ('voetbalarchieven.nl', 'https://www.voetbalarchieven.nl')}
_VELD = {'m': 'uitslag', 'b': 'uitslag', 'd': 'datum', 'h': 'thuis/uit', 'a': 'toeschouwers', 'ev': 'doelpunten',
         'lu': 'opstelling', 'lu_k': 'kaarten in de opstelling', 'lu_g': 'doelpunten in de opstelling', 'cd': 'kaarten',
         'rf': 'scheidsrechter', 'ht': 'ruststand', 'pv': 'penalty\'s'}
_WB = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wedstrijd_bronnen.json'), encoding='utf-8'))
for _k in [k for k in _WB if '|' in k]:   # sleutel met een oude clubnaam (club_aliassen.json): naar de naam in data.json (chat C, 30-12-2026)
    _kd, _ko = _k.split('|', 1); _kn = f'{_kd}|{clubnaam(_ko, _seiz(_kd))}'
    if _kn != _k: _WB.setdefault(_kn, []).extend(_WB.pop(_k)) if isinstance(_WB[_k], list) else _WB.setdefault(_kn, _WB.pop(_k))
_wb_gebruikt = set()
for _w in (_OK.get('toevoegen', []) + _OK.get('corrigeren', [])):   # bronnen van oefen_kranten.json horen bij de wedstrijd (nieuwe datum)
    if _w.get('bronnen'):
        _WB.setdefault(_w.get('sleutel') or f"{_w.get('d') or _w['van'].split('|')[0]}|{_w.get('o') or _w['van'].split('|')[1]}", []).extend(_w['bronnen'])
_AMLINK = {}
for _w in beheer_laag.amateur_overlay(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'amateur', 'wedstrijden.json'), encoding='utf-8')))['wedstrijden']:   # met de beheerlaag: bronnen uit de wachtrij houden link en velden
    for _b in _w.get('bronnen', []):
        _nm = f"{_b['naam']} {_b.get('datum', '')}".strip()
        _ln = _b.get('url') or (f"https://resolver.kb.nl/resolve?urn={_b['delpher']}" if _b.get('delpher') else None)
        if _w.get('d'): _AMLINK[(_w['d'], _nm)] = (_ln, _b.get('rubriek'), _b.get('velden'))
# RSSSF-kruistabellen/wedstrijdlijsten (pipeline/rsssf/) als tweede bron voor de uitslag van competitieduels
import rsssf as _rsssf
_RS = {}
_rs_per = collections.defaultdict(list)
for _m in _d['matches']:
    if _m.get('c') in ('C', 'P') and _m.get('tp') != 'A' and not _m.get('ploeg'): _rs_per[_m.get('s') or _seiz(_m['d'])].append(_m)
for _sz, _ms in _rs_per.items():
    _RS.update(_rsssf.controleer(_sz, _ms))
# Wikipedia (pipeline/wikipedia/): wedstrijdtabellen en kruistabellen, veld voor veld vergeleken
import wikipedia as _wiki
from datetime import timedelta as _td
_WPW = collections.defaultdict(list)
for _w in _wiki.wedstrijden(): _WPW[_w['datum']].append(_w)
_WPK = _wiki.kruistabellen()
def _wp_naam(e):
    if 'i' in e and isinstance(e['i'], int) and e['i'] < len(_d['players']):
        _pp = _d['players'][e['i']]
        return _pp['n'] + ('|' + ' '.join(_pp['fn'].split()[1:]) if _pp.get('fn') else '')   # volledige naam ook proberen
    return e.get('p') or ''
import scheidsrechter_wp as _srwp   # chat C: scheidsrechter uit Wikipedia waar rf leeg is (besluit Dave 21-12-2026)
_SRBEKEND = _srwp.bekende(_d['matches']); _nsrwp = 0
# Clubarchief per gegeven schrappen (besluit Dave 25-12-2026): de bron 'Clubarchief VVV-Venlo (historiesite)' vervalt
# voor een veld zodra een andere vastgelegde bron precies dat gegeven bevestigt. Voor 'doelpunten': per doelpunt en per
# eigenschap, zie hieronder en dekking_doelpunten.py.
_WFG = collections.defaultdict(list)   # voetbal.com (wf.txt): datum -> [(tegenstander, VVV-doelpunten, tegendoelpunten)]
if os.path.exists('wf.txt'):
    for _l in open('wf.txt', encoding='utf-8'):
        _f = _l.rstrip('\n').split('¦')
        if len(_f) < 14 or not _f[13]: continue
        _mm = re.match(r'(\d\d)\.(\d\d)\.(\d{4})', _f[3])
        if not _mm: continue
        _gv, _gt = [], []
        for _g in _f[13].split(';'):
            _p = _g.split('|')
            if len(_p) < 4: continue
            (_gv if _p[0] == _f[5] else _gt).append((_p[3], _p[1].rstrip('.').replace('.', ''), None))
        _WFG[f'{_mm.group(3)}-{_mm.group(2)}-{_mm.group(1)}'].append((_f[6], _gv, _gt))
_WPSTRENG = {}
from dekking_doelpunten import vs_veld as _vs_veld   # None: onbekend, telt voor elk veld als verschil
# Doelpunten: per doelpunt en per eigenschap (maker, minuut, soort) gedekt door een andere bron; regel en kenmerken in
# dekking_doelpunten.py (besluit Dave 26-12-2026, "mag bron schrappen waar andere bron staat").
import dekking_doelpunten as _dek
_WPC = {}   # id(wedstrijd) -> gekoppelde Wikipedia-wedstrijd (zelfde datum)
def _dp_open(m, bl):
    _vb = [x for x in _WFG.get(m['d'], []) if _rsssf.score(x[0], m['o']) >= 2]
    _w = _WPC.get(id(m))
    r, per = _dek.dekking(m.get('ev') or [], m.get('gf'), m.get('ga'), list(bl.values()),
                          lambda e: _wp_naam(e) if e.get('v') else (e.get('p') or ''), _wiki._zelfde_naam,
                          wp=(_w['goals_vvv'], _w['goals_tegen']) if _w else None, wp_ander=id(m) in _WPSTRENG and not _w,
                          vb=(_vb[0][1], _vb[0][2]) if len(_vb) == 1 else None, minuut_bron=_mab_bron(m))
    for i, x in per.items(): _DP_DOELPUNT[(id(m), i)] = x
    return r
_MR = {}
def _mr_dump(m, bl):
    _vb = [x for x in _WFG.get(m['d'], []) if _rsssf.score(x[0], m['o']) >= 2]
    _w = _WPC.get(id(m))
    _nm = lambda e: _wp_naam(e) if e.get('v') else (e.get('p') or '')
    _a = dict(naam=_nm, zelfde=_wiki._zelfde_naam, wp=(_w['goals_vvv'], _w['goals_tegen']) if _w else None,
              vb=(_vb[0][1], _vb[0][2]) if len(_vb) == 1 else None)
    r, per = _dek.dekking(m['ev'], m.get('gf'), m.get('ga'), list(bl.values()), wp_ander=id(m) in _WPSTRENG and not _w,
                          negeer_open=True, minuut_bron=_mab_bron(m), **_a)
    ev = m['ev']
    return {'ev': [{'m': e.get('m'), 's': e.get('s'), 'v': e.get('v'), 'f': e.get('f'), 'naam': _nm(e).split('|')[0]} for e in ev],
            'ca': any(b['naam'].startswith('Clubarchief') and 'doelpunten' in (b.get('velden') or []) for b in bl.values()),
            'open': sorted(r), 'per': {i: sorted(x) for i, x in per.items()},
            'anders': _dek.bron_minuten(ev, list(bl.values()), **_a),
            'verlenging': bool(m.get('verlenging')), 'duur': m.get('duur'), 'ht': m.get('ht'), 'src_ht': (m.get('src') or {}).get('ht'),
            'open_vs': [(b['naam'], v) for b in bl.values() if not b.get('beoordeling') for v in b.get('verschillen') or []
                        if _dek.dp_vs(v) and _dek.min_vs(v, ev, _nm, _wiki._zelfde_naam) is None]}
def _mab_bron(m):
    _k = lambda e: (m['d'], '-'.join(map(str, e.get('s') or [])), str(e.get('m')))
    return {i: _MAB_BRON[_k(e)] for i, e in enumerate(m.get('ev') or []) if _k(e) in _MAB_BRON}
_DP_OPEN = {}
_DP_DOELPUNT = {}   # (id(wedstrijd), index in ev) -> wat bij dat doelpunt alleen op het clubarchief rust
def _ca_gedekt(m, bl, veld):
    if veld == 'doelpunten':
        _DP_OPEN[id(m)] = _dp_open(m, bl)
        return not _DP_OPEN[id(m)]
    for e in bl.values():
        if e['naam'].startswith('Clubarchief') or veld not in (e.get('velden') or []): continue
        if any(_vs_veld(v) in (veld, None) for v in (e.get('verschillen') or [])): continue
        if e['naam'].startswith('Wikipedia – ') and id(m) in _WPSTRENG:
            if veld == 'uitslag' and not _WPSTRENG[id(m)][0]: continue          # Wikipedia op een andere datum gekoppeld
        return True
    return False
_CA_TEL = collections.Counter()
_WP = {}
for _m in _d['matches']:
    if _m.get('tp') == 'A' or _m.get('ploeg'): continue
    try: _dd = date.fromisoformat(_m['d'])
    except Exception: continue
    _c = [w for k in (0, -1, 1) for w in _WPW.get(str(_dd + _td(k)), []) if _rsssf.score(w['tegen'], _m['o']) >= 2]
    if _c:
        _nsrwp += _srwp.vul(_m, _c[0], _SRBEKEND)
        _vl, _vs = _wiki.vergelijk(_m, _c[0], _wp_naam)
        _WP[id(_m)] = (f"Wikipedia – {_c[0]['titel']}", _c[0]['url'], _vl, _vs)
        _WPSTRENG[id(_m)] = (_c[0]['datum'] == _m['d'],)
        if _c[0]['datum'] == _m['d']: _WPC[id(_m)] = _c[0]
    elif _m['c'] == 'C':
        _t = _WPK.get(_m.get('s') or _seiz(_m['d']), {})
        _nms = [n for n in _t if _rsssf.score(n, _m['o']) >= 8] or [n for n in _t if _rsssf.score(n, _m['o']) >= 2]
        _r = [(n, _t[n][bool(_m['h'])]) for n in _nms if bool(_m['h']) in _t[n]]
        if _r:
            _ok = any(x == (_m['gf'], _m['ga']) for _, x in _r)
            _x = _r[0][1]
            _WP[id(_m)] = (f"Wikipedia – kruistabel {_seiz(_m['d'])[:4]}/{_seiz(_m['d'])[-2:]}", _t[_r[0][0]]['url'], ['uitslag'],
                           [] if _ok else [f"uitslag {_x[0] if _m['h'] else _x[1]}-{_x[1] if _m['h'] else _x[0]} (site: {_m['gf'] if _m['h'] else _m['ga']}-{_m['ga'] if _m['h'] else _m['gf']})"])
print('scheidsrechter uit Wikipedia:', _nsrwp)
for _m in _d['matches']:
    _bl = collections.OrderedDict()
    def _voeg(naam, link=None, veld=None, **x):
        e = _bl.setdefault(naam, {'naam': naam, **({'link': link} if link else {}), 'velden': []})
        if veld and veld not in e['velden']: e['velden'].append(veld)
        e.update({k: v for k, v in x.items() if v})
    for _k, _v in (_m.get('src') or {}).items():
        _veld = _VELD.get(_k)
        if not _veld or not isinstance(_v, str): continue
        for _c in re.split(r'\+|/', _v.split(' ')[0]):
            if _c in _BRNAAM: _voeg(*_BRNAAM[_c], veld=_veld)
        if _v.startswith('voetbalarchieven'): _voeg(*_BRNAAM['voetbalarchieven'], veld=_veld)
        if _v == 'oefen' and _k == 'm':   # oefenduels: src.b zegt waar de wedstrijd vandaan komt (site of WP)
            _ob = (_m.get('src') or {}).get('b', 'site')
            if _ob != 'delpher': _voeg(*_BRNAAM.get(_ob, _BRNAAM['site']), veld='uitslag')   # 'delpher': bronnen via oefen_kranten.json
        if re.match(r'(kranten|krant|krantenverslag|Dagblad|Gazet|Krantenknipsel|Limburg)', _v):
            _voeg('Krantenverslagen (Delpher)', 'https://www.delpher.nl', veld=_veld)
        if _v.startswith('nl.wikipedia'): _voeg(*_BRNAAM['WP'], veld=_veld)
    for _e in _bl.values():   # een bron die de wedstrijd (met gegevens) noemt, noemt ook de uitslag
        if not _e['naam'].startswith('Clubarchief') and _e['velden'] and 'uitslag' not in _e['velden']:
            _e['velden'].insert(0, 'uitslag')
    for _b in _m.get('bronnen') or []:
        if isinstance(_b, str):
            _ln, _rb, _vl = _AMLINK.get((_m['d'], _b), (None, None, None))
            for _v in (_vl or ['verslag']): _voeg(_b, _ln, veld=_v, notitie=_rb)
    _wp = _WP.get(id(_m))
    if _wp:
        _oud = _bl.pop('Wikipedia', None)
        _bl[_wp[0]] = {k: v for k, v in {'naam': _wp[0], 'link': _wp[1], 'velden': list(dict.fromkeys(_wp[2] + ((_oud or {}).get('velden') or []))),
                                         'verschillen': _wp[3] or None}.items() if v}
    _rs = _RS.get(id(_m))
    if _rs and _rs[0] != 'onbekend':
        _sz = _m.get('s') or _seiz(_m['d'])
        _voeg(f"RSSSF – Nederland {_sz[:4]}/{_sz[-2:]}", _rs[3], veld='uitslag',
              verschillen=[f"uitslag {_rs[2][0] if _m['h'] else _rs[2][1]}-{_rs[2][1] if _m['h'] else _rs[2][0]} (site: {_m['gf'] if _m['h'] else _m['ga']}-{_m['ga'] if _m['h'] else _m['gf']})"] if _rs[0] == 'verschil' else None)
    _sl = [k for k in (f"{_m['d']}|{_m['o']}", _m['d']) if k in _WB]
    for _e in (_WB[_sl[0]] if _sl else []):
        if 'bron' in _e and 'naam' not in _e:   # beoordeling van een verschil bij een andere bron
            _doel = _bl.get(_e['bron'])
            assert _doel, f"wedstrijd_bronnen.json {_sl[0]}: bron '{_e['bron']}' staat niet bij deze wedstrijd"
            if _doel.get('verschillen'): _doel['beoordeling'] = _e['beoordeling']   # zonder verschil: al opgelost in de data
            _wb_gebruikt.add(_sl[0]); continue
        _link = _e.get('link') or (f"https://resolver.kb.nl/resolve?urn={_e['delpher']}" if _e.get('delpher') else None)
        _nm = _e['naam'] + (f" {_e['datum']}" if _e.get('datum') else '')
        if _e.get('aanvullen') and _nm in _bl:   # aanvullen: velden en verschillen bij de bron die er al staat (bijv. Transfermarkt)
            _oud = _bl[_nm]
            _bl[_nm] = {k: v for k, v in {'naam': _nm, 'link': _link or _oud.get('link'),
                                           'velden': list(dict.fromkeys((_oud.get('velden') or []) + _e.get('velden', []))),
                                           'verschillen': ((_oud.get('verschillen') or []) + (_e.get('verschillen') or [])) or None,
                                           'notitie': ' '.join(x for x in (_oud.get('notitie'), _e.get('notitie')) if x) or None,
                                           'beoordeling': _oud.get('beoordeling'),
                                           '_minuten': _e.get('minuten') or _oud.get('_minuten'),
                                           '_noemt_minuten': _e.get('noemt_minuten') or _oud.get('_noemt_minuten'),
                                           '_soort': {True: 1, False: -1}.get(_e.get('soort')) or _oud.get('_soort')}.items() if v}
            _wb_gebruikt.add(_sl[0]); continue
        _bl.pop(_nm, None)
        _bl[_nm] = {k: v for k, v in {'naam': _nm, 'link': _link, 'velden': _e.get('velden', []),
                                       'verschillen': _e.get('verschillen'), 'notitie': _e.get('notitie'),
                                       '_minuten': _e.get('minuten'), '_noemt_minuten': _e.get('noemt_minuten'),
                                       '_soort': {True: 1, False: -1}.get(_e.get('soort'))}.items() if v}   # minuten: bron geeft de hele doelpuntenlijst met minuten
        _wb_gebruikt.add(_sl[0])
    for _bk in (_AFT.get(f"{_m['d']}|{_m['o']}") or {}).get('bronnen', []):   # bronnen van de aanvangstijd
        _bn = _AFT_BR[_bk]['naam']
        if _bn.startswith('Wikipedia') and _bn not in _bl:   # Wikipedia staat er al onder een andere naam
            _bn = next((k for k in _bl if k.startswith('Wikipedia')), _bn)
        if _bn in _bl: _bl[_bn]['velden'] = list(_bl[_bn].get('velden') or [])   # kopie: lijst uit wedstrijd_bronnen.json niet wijzigen
        _voeg(_bn, _AFT_BR[_bk].get('link'), veld='aftrap')
    if any(k.startswith('RSSSF (') for k in _bl):   # handmatige RSSSF-regel gaat voor de automatische
        for k in [k for k in _bl if k.startswith('RSSSF – ')]: _bl.pop(k)
    # Regel toeschouwers en doelpuntminuten (besluit Dave 15-12-2026): de site volgt Transfermarkt en het clubarchief,
    # tenzij twee bronnen iets anders aangeven. Een bron waarvan alle verschillen zulke afwijkingen zijn, en die daarin
    # niet door een tweede bron wordt gesteund, krijgt automatisch een beoordeling. Geven twee bronnen bij hetzelfde
    # gegeven een andere waarde dan de site, dan blijft het verschil open (CONTROLE.md) en beslist een datachat.
    _RA = re.compile(r'^[\d.]+ toeschouwers \(site: [\d.]+\)$')
    _RM = re.compile(r'^doelpunt (.+) in minuut \S+ \(site: (\S+)\)$')
    def _regelsleutel(v):
        if _RA.match(v): return 'toeschouwers'
        _x = _RM.match(v)
        return ('minuut', _x.group(1).split()[-1].lower(), _x.group(2)) if _x else None
    _rtel = collections.Counter(_regelsleutel(v) for e in _bl.values() for v in (e.get('verschillen') or []) if _regelsleutel(v))
    for _e in _bl.values():
        _vs = _e.get('verschillen') or []
        if _vs and not _e.get('beoordeling') and all(_regelsleutel(v) and _rtel[_regelsleutel(v)] < 2 for v in _vs):
            _e['beoordeling'] = ('Regel toeschouwers en doelpuntminuten (besluit Dave 15-12-2026): de site volgt '
                                 'Transfermarkt en het clubarchief, tenzij twee bronnen iets anders aangeven.')
    if _m.get('tp') != 'A':   # amateurtijd: één bron is genoeg, daar blijft het clubarchief staan (rol B)
        for _k in [k for k in _bl if k.startswith('Clubarchief')]:
            _ca = _bl[_k]
            _blijft = [v for v in _ca.get('velden') or [] if not _ca_gedekt(_m, _bl, v)]
            for v in _ca.get('velden') or []: _CA_TEL[(v, v in _blijft, _m['c'] == 'V')] += 1
            if _blijft: _bl[_k] = dict(_ca, velden=_blijft)
            elif _ca.get('velden'): _bl.pop(_k)
    if os.environ.get('MR_DUMP') and _m.get('tp') != 'A' and _m.get('ev'):   # MR_DUMP=<pad>: invoer voor minutenregel.py
        _MR[f"{_m['d']}|{_m['o']}"] = _mr_dump(_m, _bl)
    for _e in _bl.values():
        for _x in ('_minuten', '_noemt_minuten', '_soort'): _e.pop(_x, None)
    if _bl:
        _bc = _hk.tel_per_veld(_bl.values())   # alle Wikipedia-artikelen samen één herkomst (herkomst.py)
        _m['broncontrole'] = {k: v for k, v in {'uitslag': _bc.get('uitslag', 0), 'opstelling': _bc.get('opstelling', 0),
                              'doelpunten': _bc.get('doelpunten', 0),
                              'verschillen': sum(len(e.get('verschillen') or []) for e in _bl.values() if not e.get('beoordeling')),
                              'verschillen_beoordeeld': sum(len(e.get('verschillen') or []) for e in _bl.values() if e.get('beoordeling')),
                              'alleen_clubarchief': [k for k in dict.fromkeys(_VELD.values()) if _bc.get(k) and all(
                                  (k not in e.get('velden', [])) or e['naam'].startswith('Clubarchief') for e in _bl.values())]}.items() if v}
        _m['bronnenlijst'] = [dict(e, velden=e['velden']) if e.get('velden') else {k: v for k, v in e.items() if k != 'velden'} for e in _bl.values()]
if os.environ.get('DP_DEBUG'):   # DP_DEBUG=<pad>: per duel wat er bij de doelpunten nog alleen op het clubarchief rust (voor docs/prompts/laatste_doelpunten.md)
    json.dump({f"{m['d']}|{m['o']}": {'open': sorted(_DP_OPEN[id(m)]), 'doelpunten': {i: sorted(_DP_DOELPUNT[(id(m), i)]) for i in range(len(m.get('ev') or [])) if (id(m), i) in _DP_DOELPUNT}}
               for m in _d['matches'] if _DP_OPEN.get(id(m))}, open(os.environ['DP_DEBUG'], 'w'), ensure_ascii=False, indent=0)
if os.environ.get('MR_DUMP'): json.dump(_MR, open(os.environ['MR_DUMP'], 'w'), ensure_ascii=False, indent=0)
print('clubarchief per gegeven (veld, blijft, oefenduel):', dict(sorted(_CA_TEL.items())))
_wb_los = [k for k in _WB if not k.startswith('_') and k not in _wb_gebruikt]
assert not _wb_los, f'wedstrijd_bronnen.json: geen wedstrijd voor {_wb_los}'
print('bronnenlijst:', sum(1 for m in _d['matches'] if m.get('bronnenlijst')), 'wedstrijden,',
      sum(1 for m in _d['matches'] for b in m.get('bronnenlijst', []) if b.get('verschillen')), 'bronnen met verschillen')

# ---------- extra competitie en periodetitels ----------
for _fn, _key in (('extra_competitie.json', 'extra_competitie'), ('periodetitels.json', 'periodetitels')):
    if os.path.exists(_fn):
        _x = json.load(open(_fn, encoding='utf-8')); _x.pop('_uitleg', None)
        if _key == 'extra_competitie':
            for _sz, _e in _x.items():
                for _v in _e.get('vvv', []):
                    _mm = [m for m in _d['matches'] if m['d'] == _v['d'] and m['o'] == _v['o']]
                    assert len(_mm) == 1, f'extra_competitie: wedstrijd {_v} niet gevonden'
                    _v['w'] = _mm[0]['wid']   # wedstrijd-ID (vast, zie wedstrijd_ids.py)
        _d[_key] = _x
# ---------- nacompetitie (poules) ----------
# Bron: pipeline/nacompetitie.json (uitslagen per groep, twee bronnen per seizoen). De stand wordt hier
# berekend (2 punten per zege t/m 1994-95, daarna 3) en de uitslagen van VVV worden gecontroleerd tegen
# de eigen P-duels. Vorm van de stand gelijk aan tables[s].
_NC = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'nacompetitie.json'), encoding='utf-8'))
_d['nacompetitie'] = {}
_ncfout = []
for _s, _nc in sorted(_NC.items()):
    _vn = _vvvnaam(f'{_s[5:]}-06-30') or 'VVV'
    _nm = lambda t: _vn if t == 'VVV' else clubnaam(t, _s)
    _pw = 2 if _s <= '1994-1995' else 3
    _pm = [m for m in _d['matches'] if m.get('c') == 'P' and (m.get('s') or _seiz(m['d'])) == _s]
    _groepen = []
    for _g in _nc['groepen']:
        _u = [[_nm(u[0]), _nm(u[1]), u[2], u[3]] for u in _g['uitslagen']]   # optioneel 5e element: datum (chat C, 14-12-2026)
        _ids = []
        for a, b, x, y, *_dat in _g['uitslagen']:
            if 'VVV' not in (a, b): continue
            _h = a == 'VVV'; _o = clubnaam(b if _h else a, _s)
            _gf, _ga = (x, y) if _h else (y, x)
            _m = [m for m in _pm if bool(m.get('h')) == _h and clubnaam(m['o'], _s) == _o]
            if _dat: _m = [m for m in _m if m['d'] == _dat[0]]          # datum kiest bij meer treffers
            if len(_m) != 1:
                _ncfout.append(f'{_s}: geen eigen duel voor {a}-{b}' if not _m else
                               f'{_s}: meer eigen duels voor {a}-{b} ({", ".join(m["d"] for m in _m)}); geef de datum als 5e element'); continue
            _m = _m[0]; _ids.append(_m['wid'])
            if (_m['gf'], _m['ga']) != (_gf, _ga): _ncfout.append(f"{_s} {_m['d']}: bron {_gf}-{_ga}, eigen {_m['gf']}-{_m['ga']}")
        _gr = {'naam': _g['naam'], 'uitslagen': _u, 'wedstrijden': sorted(_ids)}
        if _g.get('finale'):
            _gr['finale'] = True
        else:
            _t = collections.OrderedDict()
            for a, b, x, y in _u:
                for k, gf, ga in ((a, x, y), (b, y, x)):
                    r = _t.setdefault(k, [0, 0, 0, 0, 0, 0])
                    r[0] += 1; r[4] += gf; r[5] += ga
                    r[1 if gf > ga else (2 if gf == ga else 3)] += 1
            _rij = sorted(_t.items(), key=lambda kv: (-(kv[1][1] * _pw + kv[1][2]), -(kv[1][4] - kv[1][5]), -kv[1][4]))
            _rows = []
            for i, (k, r) in enumerate(_rij):
                _p = r[1] * _pw + r[2]
                _rows.append([str(i + 1), k, r[0], r[1], r[2], r[3], r[4], r[5], str(_p), 1 if k == _vn else 0,
                              2 * r[0] - _p if _pw == 2 else None])
            _gr['stand'] = {'src': 'berekend uit de uitslagen; ' + ', '.join(_nc['bronnen']), 'rows': _rows}
            # eindstand uit de krant als niet alle groepsduels bekend zijn (chat C, 30-12-2026): `stand_krant` {rijen [club, gs, w, g, v,
            # voor, tegen, punten], bronnen, notitie}; de rij van VVV moet kloppen met de eigen duels, en de stand met zichzelf
            if _g.get('stand_krant'):
                _sk = _g['stand_krant']; _kr = []
                for i, (k, gs, w, g, v, vo, te, p) in enumerate(_sk['rijen']):
                    _k = _nm(k)
                    if gs != w + g + v or p != w * _pw + g: _ncfout.append(f'{_s}: stand_krant {k}: gespeeld of punten kloppen niet')
                    _kr.append([str(i + 1), _k, gs, w, g, v, vo, te, str(p), 1 if _k == _vn else 0, 2 * gs - p if _pw == 2 else None])
                if sum(r[3] for r in _kr) != sum(r[5] for r in _kr) or sum(r[6] for r in _kr) != sum(r[7] for r in _kr):
                    _ncfout.append(f'{_s}: stand_krant: winst/verlies of doelpunten voor/tegen niet gelijk')
                _eigen = [r for r in _rows if r[9]]; _krv = [r for r in _kr if r[9]]
                if not _eigen or not _krv or _eigen[0][2:9] != _krv[0][2:9]:
                    _ncfout.append(f'{_s}: stand_krant VVV {_krv[0][2:9] if _krv else None} past niet bij de eigen duels {_eigen[0][2:9] if _eigen else None}')
                _gr['stand'] = {'src': ', '.join(_sk['bronnen']), 'notitie': _sk['notitie'], 'rows': _kr}
        _groepen.append(_gr)
    _alle = sorted(i for g in _groepen for i in g['wedstrijden'])
    _los = [m['wid'] for m in _pm if m['wid'] not in _alle]
    if _los: _ncfout.append(f'{_s}: eigen P-duels niet in nacompetitie: {_los}')
    _d['nacompetitie'][_s] = {k: v for k, v in {
        'naam': _nc['naam'], 'opzet': _nc['opzet'], 'punten_winst': _pw, 'groepen': _groepen,
        'wedstrijden': _alle, 'van': _alle[0] if _alle else None, 'tot': _alle[-1] if _alle else None,
        'bronnen': _nc['bronnen'], 'notitie': _nc.get('notitie')}.items() if v is not None}
print('nacompetitie:', {s: [g['naam'] + ':' + str(len(g['wedstrijden'])) for g in v['groepen']] for s, v in _d['nacompetitie'].items()})
assert not _ncfout, _ncfout
# ---------- beheerlaag (pipeline/beheer/beheer_data.json, chat C): Daves invoer uit het beheerscherm wint ----------
# Als laatste bron toegepast, vóór het aanvullen van trainerseizoenen en selecties (besluit Dave 10-12-2026).
import beheer_laag
_nz = 0
for _m in _d['matches']:   # Intertoto = zomertoernooi (besluit Dave 28-12-2026)
    if _m['d'] in ZOMER_DATA and _m['c'] == 'V' and not _m.get('ploeg') and _m.get('tp') != 'A':
        _zomer(_m, ZOMER_DATA[_m['d']]); _nz += 1
if _nz != len(ZOMER_DATA): raise SystemExit(f'zomertoernooi: {_nz} duels gemarkeerd, {len(ZOMER_DATA)} verwacht')
print('zomertoernooi (Intertoto, telt niet mee):', _nz)
beheer_laag.toepassen(_d)
# ---------- trainerseizoenen automatisch aanvullen uit de wedstrijden ----------
# Staat een trainer bij een officieel duel (veld tr) in een seizoen dat niet in zijn staf-seizoenen staat,
# dan komt dat seizoen erbij. Zo blijven trainerspagina, seizoenspagina en wedstrijden met elkaar in lijn.
def _sz_van(m):
    if m.get('s'): return m['s']
    _y, _mm = int(m['d'][:4]), int(m['d'][5:7])
    return f'{_y}-{_y + 1}' if _mm >= 7 else f'{_y - 1}-{_y}'
_tr_sz = collections.defaultdict(set)
for _m in _d['matches']:
    if _m.get('tr') and _m.get('c') in ('C', 'B', 'P', 'R'): _tr_sz[_m['tr']].add(_sz_van(_m))
_bij = {}
for _st in _d['staff']:
    if _st.get('f') == 'T' and _st['n'] in _tr_sz:
        _nieuw = _tr_sz[_st['n']] - set(_st.get('s') or [])
        if _nieuw:
            _st['s'] = sorted(set(_st.get('s') or []) | _nieuw); _bij[_st['n']] = sorted(_nieuw)
print('trainerseizoenen aangevuld uit wedstrijden:', _bij)
beheer_laag.oefen_trainers(_d)   # chat C: trainer bij oefenduels uit de staf-seizoenen (besluit Dave 22-12-2026)
# ---------- seizoensselecties aanvullen uit de opstellingen ----------
# Telregel: wie in een seizoen voor VVV speelde, hoort bij de selectie van dat seizoen. Ontbreekt zo iemand
# in een bestaande selectielijst, dan komt hij erbij met via='opstelling' (kopie; de huidige selectie blijft ongemoeid).
_lu_sz = collections.defaultdict(list)
for _m in _d['matches']:
    if _m.get('c') in ('C', 'B', 'P', 'R') and not _m.get('ploeg'):
        for _l in _m.get('lu') or []:
            if _l[0] not in _lu_sz[_sz_van(_m)]: _lu_sz[_sz_van(_m)].append(_l[0])
_aangevuld = {}
for _sn, _lst in list(_d['squads']['s'].items()):
    _in = {x['i'] for x in _lst}
    _extra = [i for i in _lu_sz.get(_sn, []) if i not in _in]
    if _extra:
        _pl = _d['players']
        _d['squads']['s'][_sn] = list(_lst) + [{'i': i, 'nr': '', 'pos': _pl[i].get('pos', ''), 'k': 1 if _pl[i].get('pos') == 'K' else 0,
                                                'via': 'opstelling'} for i in _extra]
        _aangevuld[_sn] = len(_extra)
print('selecties aangevuld uit opstellingen:', _aangevuld)
beheer_laag.selecties_na_aanvullen(_d)   # acties voor spelers die alleen via een opstelling in de lijst staan
# ---------- vaste wedstrijd-ID's: duels die de beheerlaag nog toevoegde ----------
# Eerder gegeven ID's mogen niet verschuiven (beelden en verwijzingen hangen eraan); een nieuw duel op een dag
# met al een duel krijgt het volgende nummer en wordt vastgelegd in wedstrijd_ids.json.
wedstrijd_ids.zet(_d['matches'])
for _m in _d['matches']:
    assert id(_m) not in _WID or _m['wid'] == _WID[id(_m)], f"wedstrijd-ID verschoven: {_WID[id(_m)]} -> {_m['wid']}"
# ---------- posities uit pos_fix.txt voor alle spelers (chat C, verzoek B 29-12-2026) ----------
# Ook spelers die pas in het amateurblok of via selectie_extra.json (zonder_duel) geregistreerd zijn. Op naam zoals in de bouw
# (nog vóór de weergavenamen) of via het ID uit personen_ids.tsv. Een bestaande positie verandert niet; een verschil wordt gemeld.
_pid_naam = {}
for _l in open('personen_ids.tsv', encoding='utf-8').read().splitlines():
    if _l and not _l.startswith('#') and '\t' in _l:
        _k, _nm = _l.split('\t')[:2]; _pid_naam.setdefault(_nm.strip(), []).append(_k)
_npf, _pf_anders = 0, []
for _p in _d['players']:
    _v = _pf.get(_p['n'])
    if _v is None:
        _hits = [_nm for _nm, _ks in _pid_naam.items() if _p.get('id') in _ks and _nm in _pf]
        _v = _pf[_hits[0]] if len(_hits) == 1 else None
    if _v is None: continue
    if not _p.get('pos'): _p['pos'] = _v; _npf += 1
    elif _p['pos'] != _v: _pf_anders.append(f"{_p['n']}: {_p['pos']} (pos_fix {_v})")
print('posities uit pos_fix.txt erbij (amateurtijd/selectie):', _npf, '; afwijkend, niet gewijzigd:', _pf_anders)
# ---------- weergavenaam (personen_extra.json, veld 'naam'): de naam waaronder iemand op de site staat ----------
# Pas helemaal aan het eind: tijdens de bouw koppelen de bronnen nog op de oude naam (bijv. 'Jozef Theuws' bij
# voetbalarchieven.nl); het persoons-ID blijft gelijk. Ook de doelpuntentekst (`raw`) gaat mee.
if os.path.exists('personen_extra.json'):
    _WN = {_k: _v['naam'] for _k, _v in json.load(open('personen_extra.json', encoding='utf-8'))['personen'].items() if _v.get('naam')}
    _oud = {}
    for _p in list(_d['players']) + list(_d['staff']):
        if _p.get('id') in _WN and _p['n'] != _WN[_p['id']]:
            _oud[_p['n']] = _WN[_p['id']]; _p['n'] = _WN[_p['id']]
    print('weergavenamen:', _oud)
# ---------- doelpuntenmakers zonder minuten (chat C, besluit Dave 24-12-2026): de letterlijke tekst `raw` wordt een lijst feiten ----------
import doelpuntenmakers as _dpm
_dpm.zet(_d['matches'], _d['players'])
# ---------- levensloop per persoon (pipeline/personen_tijdlijn.json): gebeurtenissen uit het leven, ook buiten VVV ----------
# Schema: {d, tekst, bronnen[], een_bron?, notitie?} per persoons-ID; komt als `levensloop` bij `players` en `staff`, op datum gesorteerd.
if os.path.exists('personen_tijdlijn.json'):
    _PT = json.load(open('personen_tijdlijn.json', encoding='utf-8')).get('personen', {})
    _byid = {_p['id']: _p for _p in list(_d['players']) + list(_d['staff']) if _p.get('id')}
    def _lsleutel(g):
        _r = re.search(r'\d{4}(?:-\d{2})?(?:-\d{2})?', g['d']); return (_r.group(0) + '-00-00')[:10] if _r else '9999-99-99'
    _LS = {}
    for _pid, _evs in _PT.items():
        assert _pid in _byid, f'personen_tijdlijn.json: onbekende persoon {_pid}'
        for _g in _evs:
            assert _g.get('d') and _g.get('tekst'), f'personen_tijdlijn.json {_pid}: elke gebeurtenis heeft d en tekst nodig'
            assert _g.get('bronnen'), f'personen_tijdlijn.json {_pid} {_g["d"]}: bronnen ontbreken'
        _byid[_pid]['levensloop'] = [{k: v for k, v in dict(_g, een_bron=True if (_g.get('een_bron') or len(_g['bronnen']) < 2) else None).items() if v not in (None, '', [])}
                                     for _g in sorted(_evs, key=_lsleutel)]
        _LS[_pid] = len(_evs)
    print('levensloop:', _LS)
# ---------- overleden zonder sterfdatum (chat C, besluit Dave 29-12-2026): 110 jaar of ouder op de dag van de bouw → ovl: 1 ----------
_ovl_peil = date.fromisoformat(os.environ['PEILDATUM']) if os.environ.get('PEILDATUM') else datetime.now(ZoneInfo('Europe/Amsterdam')).date()
_ovl_n = _ovl.markeer_ovl(list(_d['players']) + list(_d.get('staff', [])), _ovl_peil)
print('overleden zonder sterfdatum (ovl, 110+):', len(_ovl_n))
# ---------- samengevoegde personen (chat C, 29-12-2026): oud ID → nieuw ID, zodat een oude link doorstuurt ----------
_sv = json.load(open('personen_samengevoegd.json', encoding='utf-8'))['samengevoegd']
_sv_reg = {l.split('\t')[0] for l in open('personen_ids.tsv', encoding='utf-8') if l.strip() and not l.startswith('#')}
_sv_ids = {p['id'] for p in list(_d['players']) + list(_d.get('staff', []))}
for _o, _x in _sv.items():
    assert _o in _sv_reg, f'personen_samengevoegd.json: {_o} staat niet in personen_ids.tsv'
    assert _o not in _sv_ids, f'personen_samengevoegd.json: {_o} is nog in gebruik (speler of clubmens)'
    assert _x.get('id') and _x.get('reden'), f'personen_samengevoegd.json {_o}: id en reden zijn verplicht'
    _n, _pad = _x['id'], [_o]
    while _n in _sv:   # keten volgen tot het ID dat bestaat; een kring stopt de bouw
        assert _n not in _pad, f'personen_samengevoegd.json: kring {" → ".join(_pad + [_n])}'
        _pad.append(_n); _n = _sv[_n]['id']
    assert _n in _sv_ids, f'personen_samengevoegd.json {_o}: nieuw ID {_n} bestaat niet'
    _d.setdefault('id_samengevoegd', {})[_o] = {k: v for k, v in (('id', _n), ('reden', _x['reden']), ('datum', _x.get('datum'))) if v}
print('samengevoegde personen (id_samengevoegd):', len(_sv))
# ---------- oprichters als persoon (chat C, wens Dave 2-1-2027): oprichting.json oprichters[].persoon → opr op speler en clubmens ----------
# persoon_grond is intern en gaat nooit mee; persoon alleen bij persoon_koppeling zeker of waarschijnlijk; twijfel niet publiceren.
# opr: 1 = oprichter (zeker), 2 = waarschijnlijk dezelfde persoon. Een oud ID volgt personen_samengevoegd.json.
_opr_n = collections.Counter()
_opr_per = {}
for _x in (_d.get('oprichting') or {}).get('oprichters', []):
    _x.pop('persoon_grond', None)
    _kp, _pid = _x.get('persoon_koppeling'), _x.get('persoon')
    assert _kp in (None, 'zeker', 'waarschijnlijk', 'twijfel'), f"oprichting.json {_x.get('naam')}: persoon_koppeling {_kp!r} onbekend"
    if _pid and not _kp: raise SystemExit(f"oprichting.json {_x.get('naam')}: persoon zonder persoon_koppeling")
    if _kp not in ('zeker', 'waarschijnlijk') or not _pid:
        _x.pop('persoon', None); _x.pop('persoon_koppeling', None); _opr_n['niet gekoppeld'] += 1; continue
    _pid = (_d.get('id_samengevoegd') or {}).get(_pid, {}).get('id', _pid); _x['persoon'] = _pid
    assert _pid in _sv_ids, f"oprichting.json {_x.get('naam')}: persoon {_pid} bestaat niet"
    _opr_per[_pid] = min(_opr_per.get(_pid, 9), 1 if _kp == 'zeker' else 2)
    _opr_n[_kp] += 1
for _p in list(_d['players']) + list(_d.get('staff', [])):
    if _p['id'] in _opr_per: _p['opr'] = _opr_per[_p['id']]
print('oprichters gekoppeld (opr):', dict(_opr_n))
# ---------- soort club per tegenstander (besluit Dave 2-1-2027): prof automatisch, de rest uit clubsoort.json ----------
# prof = heeft ooit betaald voetbal gespeeld; automatisch voor wie in de proftijd een competitie- of nacompetitieduel (c C/P, niet tp A)
# tegen VVV speelde (ook NBVB, Sportclub Venlo '54). clubsoort.json: {soort: prof|amateur|overig, bron} of {moeder, bron}; amateur tegen
# automatisch prof stopt de bouw. Jeugd-, jong-, U23-, tweede en reserve-elftallen krijgen de soort van hun moederclub (Jong PSV = prof,
# het tweede van een amateurclub = amateur); overig alleen voor elftallen die geen club zijn (militair, nationaal, bonds-, gelegenheids-
# en gecombineerd elftal).
_tegen = {m['o'] for m in _d['matches']}
_cs = {m['o']: {'s': 'prof'} for m in _d['matches'] if m.get('tp') != 'A' and m.get('c') in ('C', 'P')}
_csj = json.load(open('clubsoort.json', encoding='utf-8')).get('clubs', {})
_moeder, _csj_bron = {}, {}
for _k, _v in _csj.items():
    _n = clubnaam(_k)
    assert _n in _tegen, f'clubsoort.json: {_k} is geen tegenstander'
    assert (_v.get('bron') or '').strip(), f'clubsoort.json {_k}: bron verplicht'
    if _v.get('moeder'):
        assert 'soort' not in _v and clubnaam(_v['moeder']) in _tegen, f'clubsoort.json {_k}: moeder moet een tegenstander zijn (en geen soort erbij)'
        _moeder[_n] = clubnaam(_v['moeder']); _csj_bron[_n] = _v['bron'].strip(); continue
    assert _v.get('soort') in ('prof', 'amateur', 'overig'), f'clubsoort.json {_k}: soort prof/amateur/overig (of moeder)'
    assert not (_v['soort'] == 'amateur' and _cs.get(_n, {}).get('s') == 'prof'), f'clubsoort.json {_k}: amateur, maar speelde in de proftijd een profcompetitie tegen VVV'
    _cs[_n] = {'s': _v['soort'], 'bron': _v['bron'].strip()}
from clubsoort import moeder_van as _mv   # chat C
for _n in sorted(_tegen):
    _x = _moeder.get(_n) or _mv(_n, _tegen, clubnaam)
    if not _x or _x not in _cs: continue
    if _n in _cs: _cs[_n]['moeder'] = _x                      # soort al bekend (automatisch prof of eigen regel): alleen de moederclub erbij
    else: _cs[_n] = {'s': _cs[_x]['s'], 'moeder': _x, **({'bron': _csj_bron[_n]} if _n in _csj_bron else {})}
_d['clubsoort'] = dict(sorted(_cs.items()))
print('soort club:', dict(collections.Counter(v['s'] for v in _cs.values())), 'via moederclub:', sum(1 for v in _cs.values() if v.get('moeder')), 'zonder soort:', len(_tegen - set(_cs)))
# ---------- naam van toen bij samengevoegde clubs (besluit Dave 30-12-2026): `ot` + `n` met de oude naam; `o` = de clubpagina ----------
_K = ['VVV-Venlo', 'VVV', 'FC VVV']   # zelfde volgorde als K in site/assets/logic.js (unpack)
for _m in _d['matches']:
    if not _m.get('ot'): continue
    if _m.get('n'): _m['n'] = _m['n'].replace(_m['o'], _m['ot'])
    else:
        _vk = _K[_m.get('k') or 0]; _m['n'] = f"{_vk} - {_m['ot']}" if _m.get('h') else f"{_m['ot']} - {_vk}"
# ---------- clubnamen in de standen (club_aliassen.json `standen`, chat C 30-12-2026): de naam uit de wedstrijden van dat seizoen ----------
def _standnaam(n, sz):
    for _r in _CA.get('standen', []):
        if n == _r['naam'] and _r.get('van', '0000') <= sz <= _r['tm']: return _r['wordt']
    return n
_nst = collections.Counter()
def _standrijen(rows, sz, waar):
    for _row in rows or []:
        if len(_row) > 9 and _row[9]: continue   # VVV zelf
        _n = _standnaam(_row[1], sz)
        if _n != _row[1]: _row[1] = _n; _nst[waar] += 1
for _s, _t in _d['tables'].items(): _standrijen(_t.get('rows'), _s, 'tables')
for _s, _v in _d.get('nacompetitie', {}).items():
    for _g in _v['groepen']: _standrijen((_g.get('stand') or {}).get('rows'), _s, 'nacompetitie')
for _s, _v in _d.get('seizoen_delen', {}).items():
    for _x in _v:
        if isinstance(_x.get('stand'), dict): _standrijen(_x['stand'].get('rows'), _s, 'seizoen_delen')
print('clubnamen in standen gelijkgetrokken:', dict(_nst))
# ---------- publicatiefilter (chat C, besluit Dave 29-12-2026): interne opmerkingen niet in het gepubliceerde bestand ----------
import publicatie as _pub
_d = _pub.publiceer(_d, 'data.json', ids={p['id'] for p in list(_d['players']) + list(_d.get('staff', []))})
_s = json.dumps(_d, ensure_ascii=False, separators=(',', ':'))
open('site/data.json', 'w', encoding='utf-8').write(_s)
import hashlib
json.dump({'v': hashlib.sha1(_s.encode()).hexdigest()[:12], 'generated': _d['generated']}, open('site/version.json', 'w'))
