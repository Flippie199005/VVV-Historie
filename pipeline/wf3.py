# Three-way check: historiesite vs Transfermarkt vs voetbal.com (worldfootball database)
import re, collections
from datetime import date, datetime, timedelta

def load_wf(path='wf.txt'):
    WF = []
    for line in open(path, encoding='utf-8').read().splitlines():
        f = line.split('¦')
        if len(f) != 15: continue
        i, s, comp, ds, rnd, ha, opp, wl, rtxt, rmain, url, att, res, goals, cards = f
        d = datetime.strptime(ds, '%d.%m.%Y').date()
        g = []
        for x in filter(None, goals.split(';')):
            p = x.split('|')
            if len(p) >= 4:
                m = re.match(r'(\d+)\.?(?:\+(\d+))?', p[1])
                sc = re.match(r'(\d+):(\d+)', p[2])
                g.append({'side': p[0], 'min': int(m.group(1)) if m else None, 'minstr': p[1].rstrip('.') if p[1] else '?',
                          'score': (int(sc.group(1)), int(sc.group(2))) if sc else None, 'who': '|'.join(p[3:])})
        c = []
        for x in filter(None, cards.split(';')):
            p = x.split('|')
            if len(p) >= 4: c.append({'side': p[0], 'min': p[1], 'type': p[2], 'who': '|'.join(p[3:])})
        # placeholder minutes (1,2,3.. / 46,47..) mean the minute is unknown
        fh = [x['min'] for x in g if x['min'] is not None and x['min'] < 46]
        sh = [x['min'] for x in g if x['min'] is not None and x['min'] >= 46]
        if g and fh == list(range(1, len(fh) + 1)) and sh == list(range(46, 46 + len(sh))):
            for x in g: x['min'] = None; x['minstr'] = '?'
        vvv_home = ha.strip().upper() == 'H'
        score = None
        m = re.match(r'(\d+):(\d+)', res or '')
        if m: score = (int(m.group(1)), int(m.group(2)))
        else:
            m = re.match(r'(\d+):(\d+)', rmain or rtxt or '')
            if m:
                a, b = int(m.group(1)), int(m.group(2))   # team page: VVV goals first
                score = (a, b) if vvv_home else (b, a)
        attn = int(att.replace('.', '')) if att.replace('.', '').isdigit() else None
        WF.append(dict(i=int(i), season=s, comp=comp, date=d, rnd=rnd, vvv_home=vvv_home, ha=ha, opp=opp, score=score,
                       url=('https://www.voetbal.com' + url) if url else '', att=attn, goals=g, cards=c,
                       has_report=bool(g or c or attn)))
    return WF

def setup(H, TM, same_person, surname, parse_sv, norm):
    import difflib
    WF = load_wf()
    byd = collections.defaultdict(list)
    for w in WF: byd[w['date']].append(w)
    tm_by_id = {t['id']: t for t in TM}
    h_by_key = {(h['date'], h['fix']): h for h in H}

    def opp_sim(h, w):
        return max(difflib.SequenceMatcher(None, ' '.join(norm(h['fix'])), ' '.join(norm(w['opp']))).ratio(),
                   difflib.SequenceMatcher(None, ' '.join(norm(h['href'].split('/')[-1])), ' '.join(norm(w['opp']))).ratio())

    def find_wf(h, extra_dates=(), window=0):
        for d in [h['date'], *extra_dates]:
            for w in byd.get(d, []):
                return w
        if window:
            best = None
            for w in WF:
                dd = abs((w['date'] - h['date']).days)
                if dd <= window and w['vvv_home'] == h['vvv_home'] and w['score'] == h['score'] and opp_sim(h, w) > 0.35:
                    if not best or dd < abs((best['date'] - h['date']).days): best = w
            return best
        return None

    def wf_goals_str(w):
        return ' | '.join(f"{g['minstr']}. {g['who']} {g['score'][0]}-{g['score'][1]}" if g['score'] else f"{g['minstr']}. {g['who']}" for g in w['goals'])

    def agree(seq_a, wfg):
        # seq_a: list of (min, who, score) ; returns number of goals agreeing with voetbal.com
        n = 0
        for a, b in zip(seq_a, wfg):
            ok = True
            if a[0] is not None and b['min'] is not None and abs(a[0] - b['min']) > 1 and not (a[0] >= 90 and b['min'] >= 90): ok = False
            if a[1] and b['who'] and not same_person(a[1], b['who']): ok = False
            if a[2] and b['score'] and tuple(a[2]) != tuple(b['score']): ok = False
            n += ok
        return n - abs(len(seq_a) - len(wfg))

    def vvv_scorers(goals, side, key='who'):
        c = collections.Counter()
        for g in goals:
            if g['side'] == side: c[surname(g[key])] += 1
        return c

    def fuzzy_eq(c1, c2):
        import difflib as d
        a = dict(c1); b = dict(c2)
        for k in list(a):
            m = next((x for x in b if x == k or (len(k) > 3 and d.SequenceMatcher(None, k, x).ratio() >= 0.85)), None)
            if m and a[k] == b[m]: del a[k]; del b[m]
        return not a and not b

    def card_map(cards, side, typmap):
        m = collections.defaultdict(lambda: [0, 0])
        for c in cards:
            if c['side'] != side: continue
            y, r = typmap(c['type'])
            if y == 'set2': m[c['who']][0] = 2
            else: m[c['who']][0] += y
            m[c['who']][1] += r
        return m

    def wf_typ(t):
        t = t.lower()
        if 'yellow-red' in t or 'yellowred' in t or 'gelb-rot' in t: return ('set2', 0)
        if 'red' in t: return (0, 1)
        if 'yellow' in t: return (1, 0)
        return (0, 0)

    def judge(a):
        h = h_by_key.get((a['datum'], a['wedstrijd']))
        tid = (a.get('tm') or '').rstrip('/').split('/')[-1]
        t = tm_by_id.get(tid)
        cat = a['cat']
        if not h: return '', 'geen 3e bron'
        extra = (t['date'],) if t and t.get('date') else ()
        w = find_wf(h, extra, window=40 if cat == 'Datum' else 0)
        if not w: return '', 'Geen 3e bron (voetbal.com heeft deze wedstrijd niet)'
        url = w['url']
        if cat == 'Datum':
            wd = w['date']; s = f"voetbal.com: {wd.strftime('%d-%m-%Y')}"
            if wd == h['date']: return s, 'Site klopt'
            if t and wd == t['date']: return s, 'Transfermarkt klopt (datum op site aanpassen)'
            return s, 'Beide bronnen wijken af van voetbal.com'
        if cat == 'Thuis/uit':
            s = f"voetbal.com: VVV {'thuis' if w['vvv_home'] else 'uit'}"
            return s, 'Site klopt' if w['vvv_home'] == h['vvv_home'] else 'Transfermarkt klopt (thuis/uit op site omdraaien)'
        if cat == 'Toeschouwers':
            if not w['att']: return '', 'Geen toeschouwersaantal op voetbal.com'
            s = f"voetbal.com: {w['att']:,}".replace(',', '.')
            if w['att'] == h['tsch']: return s, 'Site klopt'
            if t and w['att'] == t['att']: return s, 'Transfermarkt klopt'
            return s, 'Alle drie verschillend'
        if cat in ('Scoreverloop', 'Scoreverloop (site intern)'):
            if not w['goals']: return '', 'Geen doelpunten op voetbal.com'
            s = 'voetbal.com: ' + wf_goals_str(w)
            flip = w['vvv_home'] != h['vvv_home']
            wfg = [dict(g, score=(g['score'][::-1] if (flip and g['score']) else g['score'])) for g in w['goals']]
            sv = parse_sv(h['sv']) or []
            if cat == 'Scoreverloop (site intern)':
                return s, 'Gebruik voetbal.com als correctie' if len(wfg) == (sum(h['score']) if h['score'] else -1) else 'Controleren'
            site_seq = [(g['min'], re.sub(r'\(.*?\)', '', g['who']).strip(), g['score']) for g in sv]
            tm_seq = []
            if t:
                tflip = t['vvv_home'] != h['vvv_home']
                for g in t['goals']:
                    mm = re.match(r'(\d+)', str(g['min'])); tm_seq.append((int(mm.group(1)) if mm else None, g['who'], (g['score'][::-1] if (tflip and g['score']) else g['score'])))
            sa, ta = agree(site_seq, wfg), agree(tm_seq, wfg)
            n = len(wfg)
            if sa == n and ta < n: return s, 'Site klopt'
            if ta == n and sa < n: return s, 'Transfermarkt klopt'
            if sa == n and ta == n: return s, 'Beide komen overeen met voetbal.com (verschil is klein)'
            return s, f"Onbeslist (site {max(sa,0)}/{n}, TM {max(ta,0)}/{n} doelpunten gelijk)"
        if cat in ('Doelpuntenmakers', 'Doelpunten opstelling'):
            if not w['goals']: return '', 'Geen doelpunten op voetbal.com'
            side = 'H' if w['vvv_home'] else 'A'
            wc = vvv_scorers(w['goals'], side)
            sc = collections.Counter()
            for p in h['players']:
                if p['goals']: sc[surname(p['name'])] += p['goals']
            tc = vvv_scorers(t['goals'], 'H' if t['vvv_home'] else 'A') if t else collections.Counter()
            s = 'voetbal.com: ' + ', '.join(f"{k} {v}" for k, v in sorted(wc.items()))
            if fuzzy_eq(wc, sc) and not fuzzy_eq(wc, tc): return s, 'Site klopt'
            if fuzzy_eq(wc, tc) and not fuzzy_eq(wc, sc): return s, 'Transfermarkt klopt (opstelling site aanpassen)'
            if fuzzy_eq(wc, sc) and fuzzy_eq(wc, tc): return s, 'Geen verschil volgens voetbal.com'
            return s, 'Onbeslist'
        if cat == 'Kaarten':
            if not w['cards']: return '', 'Geen kaarten op voetbal.com'
            side = 'H' if w['vvv_home'] else 'A'
            wm = card_map(w['cards'], side, wf_typ)
            s = 'voetbal.com: ' + '; '.join(f"{k}: geel {v[0]} rood {v[1]}" for k, v in wm.items())
            # compare per player
            def eq_site():
                for p in h['players']:
                    k = next((x for x in wm if same_person(x, p['name'])), None)
                    v = wm[k] if k else [0, 0]
                    if [p['yellow'], p['red']] != list(v): return False
                return all(any(same_person(k, p['name']) for p in h['players']) for k in wm)
            def eq_tm():
                if not t: return False
                tmap = collections.defaultdict(lambda: [0, 0])
                for c in t['cards']:
                    if c['side'] != ('H' if t['vvv_home'] else 'A'): continue
                    if c['type'] == 'gelbrot': tmap[c['who']][0] = 2
                    elif c['type'] == 'gelb': tmap[c['who']][0] += 1
                    else: tmap[c['who']][1] += 1
                ks = set()
                for k, v in wm.items():
                    kk = next((x for x in tmap if same_person(x, k)), None)
                    if not kk or list(tmap[kk]) != list(v): return False
                    ks.add(kk)
                return set(tmap) == ks
            es, et = eq_site(), eq_tm()
            if es and not et: return s, 'Site klopt'
            if et and not es: return s, 'Transfermarkt klopt'
            if es and et: return s, 'Geen verschil volgens voetbal.com'
            return s, 'Onbeslist'
        return '', ''

    def confirm_att(a):
        h = h_by_key.get((a['datum'], a['wedstrijd']))
        w = find_wf(h) if h else None
        if not w or not w['att']: return ''
        return 'bevestigd door voetbal.com' if w['att'] == a['tm_att'] else f"voetbal.com: {w['att']:,}".replace(',', '.')

    def confirm_sv(a):
        h = h_by_key.get((a['datum'], a['wedstrijd']))
        w = find_wf(h) if h else None
        if not w or not w['goals']: return ''
        tid = (a.get('tm') or '').rstrip('/').split('/')[-1]; t = tm_by_id.get(tid)
        if not t: return ''
        seq = []
        for g in t['goals']:
            mm = re.match(r'(\d+)', str(g['min'])); seq.append((int(mm.group(1)) if mm else None, g['who'], g['score']))
        flip = w['vvv_home'] != t['vvv_home']
        wfg = [dict(g, score=(g['score'][::-1] if (flip and g['score']) else g['score'])) for g in w['goals']]
        return 'bevestigd door voetbal.com' if agree(seq, wfg) == len(wfg) else 'voetbal.com wijkt af: ' + wf_goals_str(w)

    return judge, confirm_att, confirm_sv, WF
