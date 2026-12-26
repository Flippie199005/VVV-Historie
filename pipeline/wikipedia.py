"""Leest de Wikipedia-pagina's in pipeline/wikipedia/ (opgehaald door scripts/wikipedia_ophalen.py) en vergelijkt
ze veld voor veld met de wedstrijden in data.json.

wedstrijden() -> lijst dicts per VVV-duel: {datum, thuis(bool, VVV thuis), tegen, gf, ga, ht?, goals_vvv[(naam, minuut, soort)],
                 goals_tegen[...], toeschouwers?, scheidsrechter?, scheidsrechter_vol? (volledige naam uit de link), opstelling[namen basis], titel, url}
                 (uit {{Footballbox2}}, {{Footballbox}} en {{Tabel voetbalwedstrijd}})
kruistabellen() -> {seizoen: {tegenstander: {True: (gf, ga), False: (gf, ga)}}}  (uit de tabellen 'Uitslagen')
vergelijk(m, w, spelersnamen) -> (velden, verschillen)
"""
import os, re, glob, unicodedata, collections

MAP = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wikipedia')
MAANDEN = {m: i + 1 for i, m in enumerate('januari februari maart april mei juni juli augustus september oktober november december'.split())}
VVV = re.compile(r'(?<![A-Za-z])(FC |SBV )?VVV(-Venlo| Venlo)?(?![A-Za-z])')


def _ontlink(s):
    s = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', s or '')
    s = re.sub(r'<ref[^>]*/>|<ref.*?</ref>', '', s)
    s = re.sub(r'<[^>]+>', ' ', s)
    s = re.sub(r"'''?", '', s)
    s = re.sub(r'\{\{[^{}]*\}\}', ' ', s)
    return ' '.join(s.split()).strip(' ,')


def _sjablonen(t):
    """Geeft (naam, {param: waarde}) voor elke wedstrijdtabel; waarden zijn ruwe wikitekst."""
    for m in re.finditer(r'\{\{\s*(Footballbox2|Footballbox|Tabel voetbalwedstrijd)\s*\n?', t):
        i, diep = m.end(), 2
        j = i
        while j < len(t) and diep:
            if t.startswith('{{', j): diep += 2; j += 2; continue
            if t.startswith('}}', j): diep -= 2; j += 2; continue
            j += 1
        body = t[i:j - 2]
        # splits op | op het hoogste niveau
        delen, buf, d2, k = [], '', 0, 0
        while k < len(body):
            if body.startswith('{{', k) or body.startswith('[[', k): d2 += 1; buf += body[k:k + 2]; k += 2; continue
            if body.startswith('}}', k) or body.startswith(']]', k): d2 -= 1; buf += body[k:k + 2]; k += 2; continue
            if body[k] == '|' and d2 == 0: delen.append(buf); buf = ''; k += 1; continue
            buf += body[k]; k += 1
        delen.append(buf)
        p = {}
        for d in delen:
            if '=' in d:
                a, b = d.split('=', 1)
                p[a.strip().lower()] = b.strip()
        yield m.group(1), p


def _datum(s):
    s = _ontlink(s).lower()
    m = re.search(r'(\d{1,2})\s+([a-z]+)\s+(\d{4})', s)
    if m and m.group(2) in MAANDEN: return f'{m.group(3)}-{MAANDEN[m.group(2)]:02d}-{int(m.group(1)):02d}'
    m = re.search(r'(\d{4})-(\d{2})-(\d{2})', s)
    return m.group(0) if m else None


def _stand(s):
    m = re.search(r'(\d+)\s*[-–—]\s*(\d+)', _ontlink(s or '').replace('&ndash;', '–'))
    return (int(m.group(1)), int(m.group(2))) if m else None


def _goals(s, thuis):
    """'[[A]] {{goal|12|pen.}}<br>...' -> [(naam, minuut|None, soort|None)] in volgorde van de tekst."""
    uit = []
    for regel in re.split(r'<br\s*/?>|\n', s or ''):
        sj = re.findall(r'\{\{\s*[Gg]oal\s*((?:\|[^{}]*)?)\}\}', regel)
        if not sj: continue
        naam = _ontlink(re.sub(r'\{\{[^{}]*\}\}', ' ', regel))
        # strafschop of eigen doelpunt als tekst bij de naam, ervoor of erna: '([[Strafschop (voetbal)|pen.]]) [[X]]', 'X (e.d.)'
        tk = re.findall(r'\(\s*(pen|str|e\.?\s?d|e\.?\s?g|eigen)[^)]*\)', naam, flags=re.I)
        naam = re.sub(r'\(\s*(pen|str|e\.?\s?d|e\.?\s?g|eigen)[^)]*\)', ' ', naam, flags=re.I)
        naam = ' '.join(re.sub(r'\s*\((pen|str|e\.?d|eigen).*$', '', naam, flags=re.I).split()).strip(' ,;()')
        tsoort = ({'pen': 'pen', 'str': 'pen'}.get(tk[0][:3].lower(), 'ed')) if len(tk) == 1 and len(sj) == 1 else None
        for g in sj:
            args = [a.strip() for a in g.split('|')[1:]]
            minuten = []
            for a in args:
                if re.fullmatch(r"\d{1,3}(\+\d{1,2})?'?", a): minuten.append([a.rstrip("'"), None])
                elif a.lower() in ('pen.', 'p', 'pen', 'str.'):
                    if minuten: minuten[-1][1] = 'pen'
                    else: minuten.append([None, 'pen'])
                elif a.lower() in ('e.d.', 'ed', 'e.g.', 'og'):
                    if minuten: minuten[-1][1] = 'ed'
                    else: minuten.append([None, 'ed'])
            if not minuten: minuten = [[None, None]] * max(1, sum(1 for a in args if a in ('–', '-')))
            for mi, so in minuten: uit.append((naam, mi, so or tsoort))
    return uit


def _basis(p, kant):
    namen = []
    for k in range(1, 12):
        v = p.get(f'{kant}speler{k}')
        if not v: continue
        v = re.sub(r'\{\{\s*Wissel uit-in.*', '', v)   # alles na de wissel is de invaller
        namen.append(_ontlink(re.sub(r'\[\[(Bestand|File):[^\]]*\]\]', '', re.sub(r'\{\{[^{}]*\}\}', '', v))).strip(' ()'))
    return [n for n in namen if n]


def wedstrijden():
    uit, gezien = [], set()
    for pad in sorted(glob.glob(os.path.join(MAP, '*.txt'))):
        t = open(pad, encoding='utf-8').read()
        url = t.split('\n', 1)[0].replace('# bron: ', '').strip()
        titel = os.path.basename(pad)[:-4].replace('_', '/')
        for soort, p in _sjablonen(t):
            t1 = _ontlink(p.get('team1') or p.get('thuisploeg') or p.get('home') or '')
            t2 = _ontlink(p.get('team2') or p.get('uitploeg') or p.get('away') or '')
            v1, v2 = bool(VVV.search(t1)) and 'Jong' not in t1, bool(VVV.search(t2)) and 'Jong' not in t2
            if v1 == v2: continue
            d = _datum(p.get('date') or p.get('datum') or '')
            sc = _stand(p.get('score') or p.get('eindstand') or p.get('result') or '')
            if not d or not sc: continue
            thuis = v1
            ht = _stand(p.get('half time score') or p.get('ruststand') or '')
            g1 = _goals(p.get('goals1') or p.get('doelpuntenthuis') or '', True)
            g2 = _goals(p.get('goals2') or p.get('doelpuntenuit') or '', False)
            ts = re.sub(r'[^\d]', '', _ontlink(p.get('attendance') or p.get('toeschouwers') or '').split('(')[0])
            sr = re.sub(r'\{\{\s*Wissel uit-in.*', '', p.get('referee') or p.get('scheidsrechter') or '')   # vervanger weglaten
            srl = re.match(r'\s*(?:Arbiter:\s*)?\[\[([^|\]]+)(?:\|([^\]]*))?\]\]', sr)   # volledige naam uit de link (hoofdscheidsrechter)
            srv = re.sub(r'\s*\(.*?\)', '', srl.group(1)).strip() if srl else None
            if srv and achternaam(srv) != achternaam(srl.group(2) or srv): srv = None   # link en getoonde naam moeten dezelfde persoon zijn
            sr = _ontlink(sr).replace('Arbiter:', '').strip()
            sr = re.sub(r'\s*\(.*?\)', '', sr).strip()
            w = {'datum': d, 'thuis': thuis, 'tegen': t2 if thuis else t1,
                 'gf': sc[0] if thuis else sc[1], 'ga': sc[1] if thuis else sc[0],
                 'ht': (ht if thuis else (ht[1], ht[0])) if ht else None,
                 'goals_vvv': g1 if thuis else g2, 'goals_tegen': g2 if thuis else g1,
                 'toeschouwers': int(ts) if ts and int(ts) > 0 else None, 'scheidsrechter': sr or None, 'scheidsrechter_vol': srv,
                 'opstelling': _basis(p, 'thuis' if thuis else 'uit'), 'titel': titel, 'url': url}
            k = (d, w['tegen'], w['gf'], w['ga'])
            if k in gezien:   # zelfde duel op twee pagina's: rijkste houden
                continue
            gezien.add(k); uit.append(w)
    return uit


def kruistabellen():
    """Uitslagen uit de kruistabellen ('=== Uitslagen ===') van de competitiepagina's."""
    res = collections.defaultdict(dict)
    for pad in sorted(glob.glob(os.path.join(MAP, '*.txt'))):
        nm = os.path.basename(pad)
        m = re.match(r'(Eredivisie|Eerste divisie|Tweede divisie) (\d{4})_(\d{2})\.txt$', nm)
        if not m: continue
        sz = f'{m.group(2)}-{int(m.group(2)) + 1}'
        t = open(pad, encoding='utf-8').read()
        url = t.split('\n', 1)[0].replace('# bron: ', '').strip()
        for tab in re.findall(r'\{\|.*?\n\|\}', t, re.S):
            regels = tab.split('\n|-')
            kop = [r for r in regels if '\n!' in r or r.lstrip().startswith('!')]
            if not kop: continue
            koppen = re.findall(r'\[\[([^|\]]+)(?:\|[^\]]*)?\]\]', kop[0])
            if len(koppen) < 6: continue
            rijen = [r for r in regels if r is not kop[0] and '[[' in r]
            ploeg = lambda s: bool(VVV.search(s)) and 'Jong' not in s
            if not any(ploeg(k) for k in koppen): continue
            vi = next(i for i, k in enumerate(koppen) if ploeg(k))
            cellen = {}
            for r in rijen:
                r = r.strip().lstrip('\n')
                mt = re.search(r'\[\[([^|\]]+)(?:\|[^\]]*)?\]\]', r)
                if not mt: continue
                c = re.split(r'\|\||\n\|', r[mt.end():])
                c = [x.split('|')[-1].strip() for x in c]
                if c and c[0] in ("'''", "''", ''): c = c[1:]
                cellen[mt.group(1)] = c
            vrij = [k for k in cellen if ploeg(k)]
            if not vrij: continue
            rv = cellen[vrij[0]]
            for ri, (team, c) in enumerate(cellen.items()):
                if ploeg(team) or team not in koppen: continue
                ci = koppen.index(team)
                def cel(rij, j):
                    # rijen beginnen bij de eerste kolom; de diagonaal is soms leeg en dan weggevallen
                    return rij[j] if j < len(rij) else None
                h, a = cel(rv, ci), cel(c, vi)
                for thuis, x in ((True, h), (False, a)):
                    s = _stand(x or '')
                    if s and len(rv) >= len(koppen) - 1:
                        d = res[sz].setdefault(team, {'url': url})
                        d[thuis] = (s[0], s[1]) if thuis else (s[1], s[0])
    return res


def _norm(s):
    s = unicodedata.normalize('NFKD', (s or '').replace('ĳ', 'ij')).encode('ascii', 'ignore').decode().lower().replace('ij', 'y')
    return re.sub(r'[^a-z ]', ' ', s).split()


def achternaam(s):
    s = re.sub(r'\(.*?\)', ' ', s or '')
    w = [x for x in _norm(s) if x not in ('van', 'de', 'der', 'den', 'het', 'ter', 'ten', 'jr', 'sr')]
    return w[-1] if w else ''


def _zelfde_naam(a, b):
    if '|' in (a or '') or '|' in (b or ''):   # meerdere namen (bijv. volledige naam): één treffer is genoeg
        return any(_zelfde_naam(x, y) for x in (a or '').split('|') for y in (b or '').split('|'))
    a, b = achternaam(a), achternaam(b)
    if not a or not b: return False
    import difflib
    return a == b or a.startswith(b) or b.startswith(a) or difflib.SequenceMatcher(None, a, b).ratio() >= 0.75


def _vergelijk_goals(wiki, site, wie):
    """wiki/site: [(naam, minuut, soort)]. Geeft verschillen als tekst."""
    v = []
    wn = [g for g in wiki if g[0]]
    if not wn or len(wn) != len(wiki): return v, False   # Wikipedia noemt de makers niet (volledig)
    sn = [g for g in site if g[0]]
    if len(sn) == len(site) and site:
        rest = [g[0] for g in site]
        los = []
        for g in wiki:
            k = next((x for x in rest if _zelfde_naam(x, g[0])), None)
            if k is None: los.append(g[0])
            else: rest.remove(k)
        if los or rest:
            v.append(f"doelpunten {wie}: {', '.join(g[0] for g in wiki)} (site: {', '.join(g[0].split('|')[0] for g in site)})")
            return v, True
    # minuten per maker in volgorde vergelijken
    over = list(site)
    for g in wiki:
        k = next((s for s in over if _zelfde_naam(s[0], g[0])), None)
        if not k: continue
        over.remove(k)
        if g[1] and k[1] and str(k[1]).split('+')[0].isdigit() and abs(int(g[1].split('+')[0]) - int(str(k[1]).split('+')[0])) > 1:
            v.append(f"doelpunt {g[0]} in minuut {g[1]} (site: {k[1]})")
    return v, True


def vergelijk(m, w, naam_van):
    """m: wedstrijd uit data.json, w: uit wedstrijden(), naam_van(ev) -> spelersnaam of ''."""
    velden, versch = ['uitslag'], []
    hs = lambda a, b, h: f'{a}-{b}' if h else f'{b}-{a}'
    if (w['gf'], w['ga']) != (m['gf'], m['ga']) or w['thuis'] != bool(m['h']):
        versch.append(f"uitslag {hs(w['gf'], w['ga'], w['thuis'])}{'' if w['thuis'] == bool(m['h']) else (' (VVV thuis)' if w['thuis'] else ' (VVV uit)')} (site: {hs(m['gf'], m['ga'], m['h'])})")
    if w['ht']:
        velden.append('ruststand')
        if m.get('ht') and m['ht'].replace(' ', '') != (f"{w['ht'][0]}-{w['ht'][1]}" if m['h'] else f"{w['ht'][1]}-{w['ht'][0]}"):
            versch.append(f"ruststand {hs(w['ht'][0], w['ht'][1], m['h'])} (site: {m['ht']})")
    ev = m.get('ev') or []
    site_v = [(naam_van(e), e.get('m'), e.get('f')) for e in ev if e.get('v') == 1]
    site_t = [(e.get('p') or '', e.get('m'), e.get('f')) for e in ev if e.get('v') == 0]
    if not versch or not versch[0].startswith('uitslag'):
        v1, b1 = _vergelijk_goals(w['goals_vvv'], site_v, 'VVV')
        v2, b2 = _vergelijk_goals(w['goals_tegen'], site_t, m['o'])
        if b1 or b2: velden.append('doelpunten')
        versch += v1 + v2
    if w['toeschouwers']:
        velden.append('toeschouwers')
        if m.get('a') and abs(int(m['a']) - w['toeschouwers']) > 0.01 * max(int(m['a']), w['toeschouwers']):
            versch.append(f"{w['toeschouwers']:,} toeschouwers (site: {int(m['a']):,})".replace(',', '.'))
    if w['scheidsrechter']:
        velden.append('scheidsrechter')
        if m.get('rf') and not _zelfde_naam(m['rf'], w['scheidsrechter']):
            versch.append(f"scheidsrechter {w['scheidsrechter']} (site: {m['rf']})")
    if len(w['opstelling']) >= 11:
        velden.append('opstelling')
        basis = [naam_van({'i': r[0]}) for r in (m.get('lu') or []) if len(r) > 1 and r[1] == 1]
        if len(basis) >= 11:
            mis = [n for n in w['opstelling'] if not any(_zelfde_naam(n, b) for b in basis)]
            extra = [b for b in basis if not any(_zelfde_naam(n, b) for n in w['opstelling'])]
            if mis or extra:
                versch.append(f"basis: Wikipedia noemt {', '.join(mis) or '–'}, site {', '.join(x.split('|')[0] for x in extra) or '–'}")
    return velden, versch
