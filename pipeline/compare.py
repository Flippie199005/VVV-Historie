import re, unicodedata, json, sys, collections
from datetime import date, timedelta

MON = {'jan':1,'feb':2,'mrt':3,'apr':4,'mei':5,'jun':6,'jul':7,'aug':8,'sep':9,'okt':10,'nov':11,'dec':12}

def norm(s):
    s = unicodedata.normalize('NFKD', s or '').encode('ascii','ignore').decode().lower().replace('ij', 'y')
    return re.sub(r'[^a-z ]', ' ', s).split()

PARTICLES = {'van','de','der','den','het','ter','ten','te','la','le','da','dos','el','al'}
def surname(name):
    w = [x for x in norm(name) if x not in PARTICLES]
    return w[-1] if w else ''

def same_person(a, b):
    if not a or not b: return False
    sa, sb = surname(a), surname(b)
    if sa and sa == sb: return True
    import difflib as _d
    if sa and sb and len(sa) > 3 and _d.SequenceMatcher(None, sa, sb).ratio() >= 0.85: return True
    na, nb = ' '.join(norm(a)), ' '.join(norm(b))
    return bool(na) and bool(nb) and (na in nb or nb in na)

def num(s):
    s = (s or '').replace('.', '').strip()
    return int(s) if s.isdigit() else None

def score_of(s, sep):
    m = re.search(r'(\d+)\s*%s\s*(\d+)' % sep, s or '')
    return (int(m.group(1)), int(m.group(2))) if m else None

# ---------- load Transfermarkt ----------
TM = []
for line in open('tm.txt', encoding='utf-8').read().splitlines():
    f = line.split('¦')
    i, y, rnd, ds, home, away, trainer, att, res, mid, zi, goals, cards = f
    m = re.search(r'(\d+) (\w+)\.? (\d{4})', ds)
    d = date(int(m.group(3)), MON[m.group(2)[:3]], int(m.group(1))) if m else None
    if not d:
        m2 = re.search(r'(\d{1,2})[-/.](\d{1,2})[-/.](\d{2,4})', ds)
        if m2:
            yy = int(m2.group(3)); yy = yy if yy > 100 else (2000 + yy if yy < 50 else 1900 + yy)
            d = date(yy, int(m2.group(2)), int(m2.group(1)))
    home = re.sub(r'\s*\(\d+\.\)', '', home).strip(); away = re.sub(r'\s*\(\d+\.\)', '', away).strip()
    zatt = re.search(r'([\d.]+) toeschouwers', zi)
    g = []
    for x in filter(None, goals.split(';')):
        p = x.split('|')
        if len(p) < 4: continue
        side, mn, sc, who = p[0], p[1], p[2], '|'.join(p[3:])
        g.append({'side': side, 'min': mn, 'score': score_of(sc, ':'), 'who': who})
    c = []
    for x in filter(None, cards.split(';')):
        p = x.split('|')
        if len(p) < 4: continue
        c.append({'side': p[0], 'min': p[1], 'type': p[2], 'who': '|'.join(p[3:])})
    vvv_home = 'VVV' in home
    TM.append(dict(i=int(i), y=int(y), rnd=rnd, date=d, home=home, away=away, trainer=trainer,
                   att=num(att) if num(att) else (num(zatt.group(1)) if zatt else None),
                   res=res, score=score_of(res, ':'), id=mid, ref=re.sub(r'.*Scheidsrechter:\s*', '', zi).strip(),
                   goals=g, cards=c, vvv_home=vvv_home, used=False))

def tm_min(m):
    m = str(m)
    mm = re.match(r'^(\d+)(?:\.0)?(\+\d+)?$', m)
    if not mm: return None, '?'
    base = int(mm.group(1)); extra = mm.group(2) or ''
    return base, f"{base}{extra}"

# corrected card types (gelbrot) for re-fetched reports
CFIX = {}
import os
if os.path.exists('card_fix.txt'):
    for line in open('card_fix.txt', encoding='utf-8').read().splitlines():
        mid, cs = line.split('¦', 1)
        CFIX[mid] = [dict(side=p[0], min=p[1], type=p[2], who='|'.join(p[3:])) for p in (x.split('|') for x in cs.split(';') if x) if len(p) >= 4]
for t in TM:
    if t['id'] in CFIX: t['cards'] = CFIX[t['id']]
# season coverage of TM cards/goals
cov = collections.defaultdict(lambda: [0, 0, 0])
for t in TM:
    cov[t['y']][0] += 1
    if t['cards']: cov[t['y']][1] += 1
    if t['goals'] or (t['score'] and sum(t['score']) == 0): cov[t['y']][2] += 1
card_cov = {y: v[1] / v[0] >= 0.6 for y, v in cov.items()}

# ---------- load historiesite ----------
H = []
for fn in sys.argv[1:]:
    for line in open(fn, encoding='utf-8').read().splitlines():
        f = line.split('¦')
        if len(f) != 12: continue
        i, s, typ, ds, fix, sc, href, tsch, tr, info, sv, pl = f
        dd, mm, yy = map(int, ds.split('-'))
        parts = fix.split(' - ')
        vvv_home = 'VVV' in parts[0]
        players = []
        for p in filter(None, pl.split(';;')):
            q = p.split('~')
            if len(q) == 6:
                players.append(dict(nr=q[0], name=q[1], goals=int(q[2]) if q[2].isdigit() else 0,
                                    yellow=int(q[3]) if q[3].isdigit() else 0, red=int(q[4]) if q[4].isdigit() else 0, sub=q[5]))
        H.append(dict(i=int(i), season=s, type=typ, date=date(yy, mm, dd), fix=fix, score=score_of(sc, '-'), score_txt=sc,
                      href=href, tsch=num(tsch), tsch_txt=tsch, trainer=tr, info=info,
                      sv=[x for x in sv.split(';;') if x and x != '--'], players=players, vvv_home=vvv_home))
H.sort(key=lambda h: h['date'])

# ---------- matching ----------
by_date = collections.defaultdict(list)
for t in TM: by_date[t['date']].append(t)

def find_tm(h):
    c = [t for t in by_date[h['date']] if not t['used']]
    if c: return c[0], 0
    for delta in range(1, 11):
        for sgn in (1, -1):
            for t in by_date[h['date'] + timedelta(days=delta * sgn)]:
                if t['used']: continue
                if t['score'] == h['score'] and t['vvv_home'] == h['vvv_home']:
                    return t, delta * sgn
                if t['score'] and h['score'] and t['score'] == h['score'][::-1] and t['vvv_home'] != h['vvv_home']:
                    return t, delta * sgn
    return None, None

SV_RE = re.compile(r'^(\d+)(?:\s*\+\s*(\d+))?(?:\.{1,2}|,)?\s*(.*?)\s+(\d+)\s*-\s*(\d+)\s*$')
def parse_sv(sv):
    out = []
    items = []
    KW = re.compile(r"(Stand na|Bijzonderheid|wint na|wint\b|verliest|na verlenging|strafschoppen|penalty)", re.I)
    for x in sv:
        k = KW.search(x)
        if k:
            ends = [m.end() for m in re.finditer(r'\d+\s*-\s*\d+', x[:k.start()])]
            x = x[:ends[-1]] if ends else ''
        if not x.strip(): continue
        items += [y for y in re.split(r'(?:(?<=\d-\d)|(?<=\d-\d\d))\s+(?=\d+\s*(?:\+\s*\d+)?(?:\.{1,2}|,)?\s*[^\d\s])', x.strip()) if y]
    for x in items:
        m = SV_RE.match(x.strip())
        if not m: return None
        out.append({'min': int(m.group(1)), 'extra': m.group(2), 'who': m.group(3), 'score': (int(m.group(4)), int(m.group(5)))})
    return out

def clean_who(w):
    return re.sub(r'\((pen\.?|e\.?d\.?|eigen doelpunt|strafschop|penalty)\)', '', w, flags=re.I).strip()

def fmt_goals(goals):
    out = []
    for g in goals:
        _, mn = tm_min(g['min'])
        sc = f"{g['score'][0]}-{g['score'][1]}" if g['score'] else '?'
        out.append(f"{mn}. {g['who']} {sc}")
    return ' | '.join(out)

HOST = 'https://historie.vvv-venlo.nl'
afw, aan_tsch, aan_sv, aan_kaart, unmatched_h = [], [], [], [], []
stats = collections.Counter()

for h in H:
    t, delta = find_tm(h)
    base = dict(seizoen=h['season'], datum=h['date'], wedstrijd=h['fix'], uitslag=h['score_txt'], type=h['type'],
                link=HOST + h['href'].replace(' ', '%20'))
    if not t:
        unmatched_h.append(base); stats['niet gevonden'] += 1; continue
    t['used'] = True
    base['tm'] = f"https://www.transfermarkt.nl/spielbericht/index/spielbericht/{t['id']}"
    stats['gekoppeld'] += 1
    def add(cat, site, tmv, note='', prio='middel'):
        afw.append({**base, 'cat': cat, 'site': site, 'tmv': tmv, 'note': note, 'prio': prio})
    import difflib
    opp_h = h['href'].split('/')[-1]
    opp_t = t['away'] if t['vvv_home'] else t['home']
    sim = max(difflib.SequenceMatcher(None, ' '.join(norm(opp_h)), ' '.join(norm(opp_t))).ratio(),
              difflib.SequenceMatcher(None, ' '.join(norm(h['fix'])), ' '.join(norm(opp_t))).ratio())
    base['tm_tegenstander'] = opp_t
    if delta:
        add('Datum', h['date'].strftime('%d-%m-%Y'), t['date'].strftime('%d-%m-%Y'), f'{delta:+d} dag(en); TM-tegenstander: {opp_t}' + ('' if sim > 0.45 else ' (naam wijkt af, controleren)'), 'hoog' if abs(delta) > 1 else 'middel')
    # orientation & score
    if t['vvv_home'] != h['vvv_home']:
        add('Thuis/uit', h['fix'], f"{t['home']} - {t['away']}", 'Thuis- en uitploeg omgedraaid', 'hoog')
    tsc = t['score']
    if tsc and t['vvv_home'] != h['vvv_home']: tsc = tsc[::-1]
    if tsc and h['score'] and tsc != h['score']:
        pen = re.search(r'(i\.?E|n\.?E|n\.?s|pen|strafsch)', t['res'], re.I)
        if pen: stats['strafschoppen (geen fout)'] += 1
        else: add('Uitslag', h['score_txt'], t['res'], '', 'hoog')
    # attendance
    if t['att']:
        if h['tsch'] is None:
            aan_tsch.append({**base, 'tm_att': t['att']})
        elif h['tsch'] != t['att']:
            diff = h['tsch'] - t['att']
            add('Toeschouwers', h['tsch'], t['att'], f'verschil {diff:+d}', 'laag' if abs(diff) <= 0.1 * t['att'] else 'middel')
    # goals
    vvv_side = 'H' if t['vvv_home'] else 'A'
    tg = t['goals']
    flip = t['vvv_home'] != h['vvv_home']
    total = sum(t['score']) if t['score'] else None
    tm_goals_complete = bool(tg) and total is not None and len(tg) == total
    sv = parse_sv(h['sv']) if h['sv'] else []
    if tm_goals_complete:
        if not h['sv'] or sv is None:
            # site has no (timed) score progression -> offer TM's
            aan_sv.append({**base, 'site_sv': ' | '.join(h['sv']), 'tm_sv': fmt_goals(tg if not flip else tg)})
        else:
            if len(sv) != len(tg):
                add('Scoreverloop', ' | '.join(h['sv']), fmt_goals(tg), 'Aantal doelpunten verschilt', 'hoog')
            else:
                probs = []
                for k, (a, b) in enumerate(zip(sv, tg)):
                    bmin, bstr = tm_min(b['min'])
                    bs = b['score'][::-1] if (b['score'] and flip) else b['score']
                    if bs and a['score'] != bs: probs.append(f"#{k+1} stand {a['score'][0]}-{a['score'][1]} vs {bs[0]}-{bs[1]}")
                    if bmin is not None and abs(a['min'] - bmin) > 1 and not (a['min'] >= 90 and bmin >= 90) and not (45 <= a['min'] <= 46 and 45 <= bmin <= 46):
                        probs.append(f"#{k+1} minuut {a['min']} vs {bstr}" + (' (klein)' if abs(a['min'] - bmin) <= 3 else ''))
                    if not same_person(clean_who(a['who']), b['who']):
                        probs.append(f"#{k+1} {clean_who(a['who'])} vs {b['who']}")
                if probs:
                    minor = all(('minuut' not in p and 'stand' not in p) or '(klein)' in p for p in probs)
                    add('Scoreverloop', ' | '.join(h['sv']), fmt_goals(tg), '; '.join(probs), 'laag' if minor else 'middel')
        # VVV goalscorers in lineup vs TM
        tm_vvv = collections.Counter(surname(g['who']) for g in tg if g['side'] == vvv_side)
        site_vvv = collections.Counter()
        for p in h['players']:
            if p['goals']: site_vvv[surname(p['name'])] += p['goals']
        vvv_goals = (h['score'][0] if h['vvv_home'] else h['score'][1]) if h['score'] else None
        if sum(site_vvv.values()) != vvv_goals and vvv_goals is not None:
            add('Doelpunten opstelling', f"{sum(site_vvv.values())} goals bij spelers", f"VVV scoorde {vvv_goals}",
                'Som doelpunten in opstelling klopt niet met uitslag (eigen doelpunten tegenstander?)', 'laag')
        import difflib as _d
        canon = collections.Counter()
        for n, v in tm_vvv.items():
            k = next((sn for sn in site_vvv if sn == n or (len(sn) > 3 and _d.SequenceMatcher(None, sn, n).ratio() >= 0.85)), n)
            canon[k] += v
        tm_vvv = canon
        diffs = [n for n in set(tm_vvv) | set(site_vvv) if tm_vvv[n] != site_vvv[n]]
        if diffs and sum(tm_vvv.values()) == sum(site_vvv.values()) and site_vvv:
            add('Doelpuntenmakers', ', '.join(f"{n} {site_vvv[n]}" for n in sorted(site_vvv)),
                ', '.join(f"{n} {tm_vvv[n]}" for n in sorted(tm_vvv)), 'Andere VVV-doelpuntenmaker(s)', 'middel')
    # cards (VVV players only; only seasons where TM records cards)
    if card_cov.get(t['y']) and h['players']:
        tmc = collections.defaultdict(lambda: [0, 0])
        seen_y = collections.Counter()
        for c in t['cards']:
            if c['side'] != vvv_side: continue
            sn = c['who']
            if c['type'] == 'gelb':
                seen_y[sn] += 1
                tmc[sn][0] += 1   # site convention: second yellow recorded as yellow=2, red=0
            elif c['type'] == 'gelbrot':
                tmc[sn][0] = 2    # TM lists only the second yellow; site records yellow=2
            else:
                tmc[sn][1] += 1
        site_has_cards = any(p['yellow'] or p['red'] for p in h['players'])
        probs = []
        matched = set()
        for p in h['players']:
            tk = next((k for k in tmc if same_person(k, p['name'])), None)
            ty, tr_ = tmc[tk] if tk else (0, 0)
            if tk: matched.add(tk)
            if p['yellow'] != ty or p['red'] != tr_:
                probs.append(f"{p['name']}: site geel {p['yellow']} rood {p['red']} / TM geel {ty} rood {tr_}")
        for k in tmc:
            if k not in matched: probs.append(f"{k} (niet in opstelling site): TM geel {tmc[k][0]} rood {tmc[k][1]}")
        if probs:
            if not site_has_cards:
                aan_kaart.append({**base, 'tm_kaarten': '; '.join(f"{k}: {'geel' if v[0] else ''}{' + ' if v[0] and v[1] else ''}{'rood' if v[1] else ''}" for k, v in tmc.items())})
            else:
                # second-yellow convention: site may record 2 yellows instead of yellow+red
                add('Kaarten', '', '', '; '.join(probs), 'middel')

# ---------- internal checks on the site itself ----------
for h in H:
    base = dict(seizoen=h['season'], datum=h['date'], wedstrijd=h['fix'], uitslag=h['score_txt'], type=h['type'],
                link=HOST + h['href'].replace(' ', '%20'), tm='')
    joined = ' '.join(h['sv'])
    if re.search(r'\d+\.\s*(Geel|Rood|Gele kaart|Rode kaart)\b', joined):
        afw.append({**base, 'cat': 'Scoreverloop (site intern)', 'site': joined, 'tmv': '', 'note': 'Kaart staat tussen de doelpunten in het scoreverloop', 'prio': 'middel'})
    if re.search(r"\d+\.\s+[A-Z][\w'\-]+(?: [A-Z][\w'\-]+)* [A-Z]\.\s+\d+-\d+", joined):
        afw.append({**base, 'cat': 'Scoreverloop (site intern)', 'site': joined, 'tmv': '', 'note': "Afwijkende naamnotatie ('Achternaam V.' i.p.v. 'Voornaam Achternaam')", 'prio': 'laag'})
    if re.search(r'\d+\.\.|\b\d+,\s|\d+\.[A-Za-z]', joined):
        afw.append({**base, 'cat': 'Scoreverloop (site intern)', 'site': joined, 'tmv': '', 'note': "Typefout in minuutnotatie (bijv. '44..', '45,' of geen spatie)", 'prio': 'laag'})
    sv = parse_sv(h['sv']) if h['sv'] else None
    if h['sv'] and sv is None and not re.search(r'\d+\.\s*(Geel|Rood)', joined) and re.search(r'\b\d+\.\s*\D+\s\d+-\d+', joined):
        afw.append({**base, 'cat': 'Scoreverloop (site intern)', 'site': joined, 'tmv': '', 'note': 'Doelpunt zonder minuut of onleesbare regel in scoreverloop', 'prio': 'middel'})
    if sv and h['score']:
        last = sv[-1]['score']
        if last != h['score']:
            afw.append({**base, 'cat': 'Scoreverloop (site intern)', 'site': joined, 'tmv': '', 'note': f"Laatste stand in scoreverloop ({last[0]}-{last[1]}) wijkt af van uitslag {h['score_txt']}", 'prio': 'hoog'})
        prev = (0, 0)
        for g in sv:
            if sum(g['score']) != sum(prev) + 1:
                afw.append({**base, 'cat': 'Scoreverloop (site intern)', 'site': joined, 'tmv': '', 'note': f"Stand springt van {prev[0]}-{prev[1]} naar {g['score'][0]}-{g['score'][1]}", 'prio': 'middel'}); break
            prev = g['score']
    if h['score'] and h['players']:
        vg = h['score'][0] if h['vvv_home'] else h['score'][1]
        pg = sum(p['goals'] for p in h['players'])
        og = len(re.findall(r'eigen doelpunt|e\.d\.', joined, re.I))
        if pg > vg:
            afw.append({**base, 'cat': 'Doelpunten opstelling', 'site': f'{pg} goals bij spelers', 'tmv': f'VVV scoorde {vg}', 'note': 'Meer doelpunten bij spelers dan VVV scoorde', 'prio': 'hoog'})
    if h['score'] and sum(h['score']) > 0 and not h['sv'] and h['date'].year >= 1990:
        stats['geen scoreverloop (vanaf 1990)'] += 1

# second pass: same score/orientation and similar opponent within 60 days
import difflib as _dl
still = []
for u in unmatched_h:
    h = next(x for x in H if x['date'] == u['datum'] and x['fix'] == u['wedstrijd'])
    best = None
    for t in TM:
        if t['used'] or not t['date'] or abs((t['date'] - h['date']).days) > 60: continue
        if t['score'] != h['score'] or t['vvv_home'] != h['vvv_home']: continue
        opp_t = t['away'] if t['vvv_home'] else t['home']
        if _dl.SequenceMatcher(None, ' '.join(norm(h['fix'])), ' '.join(norm(opp_t))).ratio() < 0.3 and surname(opp_t) not in ' '.join(norm(h['fix'] + ' ' + h['href'])): continue
        best = t; break
    if best:
        best['used'] = True
        afw.append({**u, 'tm': f"https://www.transfermarkt.nl/spielbericht/index/spielbericht/{best['id']}", 'cat': 'Datum',
                    'site': h['date'].strftime('%d-%m-%Y'), 'tmv': best['date'].strftime('%d-%m-%Y'),
                    'note': f"{(best['date']-h['date']).days:+d} dagen; zelfde uitslag en tegenstander", 'prio': 'hoog'})
        stats['gekoppeld (2e ronde)'] += 1
    else:
        still.append(u)
unmatched_h = still
unmatched_tm = [t for t in TM if not t['used']]
json.dump(dict(stats=stats), open('stats.json', 'w'), default=str)
if __name__ == '__main__':
    print(stats, 'afw', len(afw), collections.Counter(a['cat'] for a in afw), 'aan_tsch', len(aan_tsch), 'aan_sv', len(aan_sv), 'aan_kaart', len(aan_kaart), 'unmatched_tm', len(unmatched_tm))
