"""Leest de RSSSF-seizoenspagina's (pipeline/rsssf/nedYY.txt, opgehaald door scripts/rsssf_ophalen.py)
en geeft per seizoen de competitie-uitslagen van VVV uit de kruistabellen.

vvv_uitslagen('1983-1984') -> {'url': ..., 'tabellen': [{'kop': 'Eerste divisie 1983-1984',
    'uitslagen': [(rsssf_naam, thuis_voor_vvv(bool), doelpunten_vvv, doelpunten_tegenstander), ...]}]}
"""
import os, re

MAP = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rsssf')
RES = re.compile(r'^(\d{1,2}-\d{1,2}|\*{3}|x+|-+|n/p|awd|\?-\?)$', re.I)


def _bestand(seizoen):
    eind = int(seizoen[-4:])
    if eind < 1955: return ''   # RSSSF-bestanden beginnen bij 1954-55; nedYY.txt van na 2009 is een ander jaar
    pad = os.path.join(MAP, f'ned{seizoen[-2:]}.txt')
    if os.path.exists(pad) and eind >= 2010:
        kop = open(pad, encoding='utf-8').readline()
        if f'ned{eind}.html' not in kop: return ''
    return pad


def vvv_uitslagen(seizoen):
    pad = _bestand(seizoen)
    if not os.path.exists(pad): return None
    regels = open(pad, encoding='utf-8').read().splitlines()
    url = regels[0].replace('# bron: ', '').strip() if regels and regels[0].startswith('# bron') else None
    tabellen, kop, blok = [], '', []

    def sluit():
        if not blok: return
        TOK = r'\d{1,2}\s?-\s?\d{1,2}|\*{3}|\bx{1,3}\b|(?<![\w-])-{1,3}(?![\w-])'
        rijen = []
        for r in blok:
            r = re.sub(r'\*\s?\*\s?\*', lambda m: '***'.ljust(len(m.group())), r)
            ms = list(re.finditer(TOK, r))
            if not ms or ms[0].start() < 3: continue
            nm = r[:ms[0].start()].strip()
            cellen, vorige = [], ms[0].start()
            for t in ms:
                if re.search(r'[A-Za-z]', r[vorige:t.start()]): break   # tabel ernaast
                cellen.append(((t.start() + t.end()) / 2, t.group().replace(' ', ''))); vorige = t.end()
            rijen.append((nm, cellen))
        n = len(rijen)
        vvv = [i for i, (nm, _) in enumerate(rijen) if re.search(r'V\.?\s?V\.?\s?V', nm)]
        if not vvv or n < 4: return
        # kolomposities: in rij i staat *** in kolom i
        kol = []
        for nm, cel in rijen:
            st = [x for x, t in cel if t == '***']
            kol.append(st[0] if st else None)
        if None in kol: return

        def cel(i, j):   # uitslag rij i (thuis) tegen kolom j
            x0 = kol[j]
            kand = [(abs(x - x0), t) for x, t in rijen[i][1]]
            if not kand: return None
            d, t = min(kand)
            return t if d <= 2.5 else None

        vi = vvv[0]
        uit = []
        for i, (nm, _) in enumerate(rijen):
            if i == vi: continue
            for thuis, r in ((True, cel(vi, i)), (False, cel(i, vi))):
                m = re.match(r'^(\d+)-(\d+)$', r or '')
                if not m: continue
                x, y = int(m.group(1)), int(m.group(2))
                uit.append((nm, thuis, x if thuis else y, y if thuis else x))
        tabellen.append({'kop': kop, 'uitslagen': uit})

    for r in regels:
        if re.search(r'\*\s?\*\s?\*', r):
            blok.append(r); continue
        if blok:
            sluit(); blok = []
        s = r.strip()
        if re.search(r'(Eredivisie|Eerste [Dd]ivisie|Tweede [Dd]ivisie|Hoofdklasse|Divisie|Competitie)\b.*\d{4}', s) and len(s) < 80:
            kop = s
    sluit()
    # wedstrijdlijsten ('Thuisploeg   2-1 Uitploeg'), vanaf 2004-05 de vorm van de RSSSF-pagina's
    VV = re.compile(r'^(FC\s)?V\.?V\.?V\.?([- ]Venlo)?$')
    lijst = []
    for r in regels:
        m = re.match(r'^\s{0,3}(\S.*?)\s+(\d{1,2})-(\d{1,2})\s+(\S.*?)(\s{2,}.*|\s*\[.*)?$', r)
        if not m: continue
        a, x, y, b = m.group(1).strip(), int(m.group(2)), int(m.group(3)), m.group(4).strip()
        if VV.match(a) and not VV.match(b): lijst.append((b, True, x, y))
        elif VV.match(b) and not VV.match(a): lijst.append((a, False, y, x))
    if lijst: tabellen.append({'kop': 'wedstrijdlijst', 'uitslagen': lijst})
    return {'url': url, 'tabellen': tabellen}


ALIAS = {  # onze clubnaam (genormaliseerd) -> mogelijke RSSSF-namen (genormaliseerd)
    'feyenoord': ['feijenoord'], 'groningen': ['gvav', 'groningen'], 'den bosch': ['bvv', 'den bosch', 'bosch'],
    'holland sport': ['shs', 'holland sport'], 'vlaardingen': ['fortuna vlrd', 'vlaardingen', 'fcvlaardingen'],
    'telstar': ['stormvogels', 'telstar', 'stormv telst', 'stormvtelst'], 'dordrecht': ['dfc', 'dordrecht', 'dordrecht 90', 'svv dordr 90', 'svv dordr90', 'svvdordr90', 'ds 79'], 'amersfoort': ['amersfoort', 'hvc'],
    'go ahead eagles': ['go ahead', 'go ahead eag', 'gae'], 'enschedese boys': ['enschedese b'],
    'fortuna sittard': ['fortuna sitt', 'fortuna sittard', 'fortuna 54'], 'az': ['az67', 'az 67', 'az'],
    'roda jc kerkrade': ['roda jc', 'roda', 'rapid jc'], 'mvv maastricht': ['mvv'], 'cambuur': ['cambuur', 'cambuur lwrd'],
    'heracles almelo': ['heracles', 'heracles almelo', 'heracles alm'], 'twente': ['twente'], 'sparta rotterdam': ['sparta'], 'nac breda': ['nac'],
    'rbc roosendaal': ['rbc', 'rbc roosend', 'rbcroosend'], 'helmond sport': ['helmond sport', 'helmond', 'helmondia 55'], 'top oss': ['top', 'top oss', 'oss'], 'gooiland': ['gooiland', 'spclgooiland'], 'zeeland': ['vc vlissingen', 'vlissingen'],
    'excelsior': ['excelsior'], 'almere city': ['omniworld', 'almere city'], 'eindhoven': ['eindhoven'], 'psv': ['psv'], 'ajax': ['ajax'], 'utrecht': ['utrecht'],
}


def norm(s):
    s = s.lower().replace('ĳ', 'ij').replace('&', ' ')
    s = re.sub(r"['’`.]", '', s)
    s = re.sub(r'\b(fc|sc|sv|vv|rkvv|bv|spcl|sbv|afc|cs|ns)\b', ' ', s)
    s = re.sub(r'[^a-z0-9 ]', ' ', s)
    return ' '.join(s.split())


def score(rsssf_naam, onze_naam):
    a, b = norm(rsssf_naam), norm(onze_naam)
    if a == b: return 10
    if a and b and (b.startswith(a + ' ') or a.startswith(b + ' ')): return 8
    for k, opties in ALIAS.items():
        if b == k or b.startswith(k + ' ') or b.endswith(' ' + k):
            if a in opties: return 10
    A, B = set(a.split()), set(b.split())
    s = len(A & B) * 2
    if any(x[:4] == y[:4] for x in A for y in B if len(x) >= 4 and len(y) >= 4): s += 1
    if a.replace(' ', '') == ''.join(w[0] for w in b.split()): s += 2
    return s


def controleer(seizoen, wedstrijden):
    """Vergelijkt competitieduels (dicts met o, h, gf, ga) met de RSSSF-kruistabellen van dat seizoen.
    Geeft {id(m): (status, rsssf_naam, rsssf_uitslag_of_None, url)}; status 'ok', 'verschil' of 'onbekend'.
    Een duel is 'ok' als één van de tabellen (reguliere competitie of nacompetitie) dezelfde uitslag heeft."""
    r = vvv_uitslagen(seizoen)
    if not r or not any(t['uitslagen'] for t in r['tabellen']): return {}
    uit = {}
    for m in wedstrijden:
        beste = None
        for t in r['tabellen']:
            namen = {u[0] for u in t['uitslagen']}
            if not namen: continue
            nacomp = m.get('c') == 'P'
            if nacomp and t['kop'] != 'wedstrijdlijst' and len(namen) > 6: continue   # reguliere kruistabel
            if not nacomp and t['kop'] != 'wedstrijdlijst' and len(namen) <= 6: continue  # nacompetitiepoule
            top = max(score(n, m['o']) for n in namen)
            if top < 2: continue
            nms = sorted(n for n in namen if score(n, m['o']) >= min(top, 8)); nm = max(nms, key=lambda n: score(n, m['o']))
            c = [(u[2], u[3]) for u in t['uitslagen'] if u[0] in nms and u[1] == bool(m['h'])]
            if (m['gf'], m['ga']) in c:
                beste = ('ok', nm, (m['gf'], m['ga'])); break
            if t['kop'] == 'wedstrijdlijst':   # lijst bevat ook beker; alleen bij exacte naam een verschil melden
                c = [(u[2], u[3]) for u in t['uitslagen'] if score(u[0], m['o']) >= 10 and u[1] == bool(m['h'])]
            if nacomp and t['kop'] == 'wedstrijdlijst': continue   # lijst mengt competitie en nacompetitie
            if c and beste is None:
                beste = ('verschil', nm, c[0])
        if beste is None: uit[id(m)] = ('onbekend', None, None, r['url'])
        else: uit[id(m)] = (beste[0], beste[1], beste[2], r['url'])
    return uit
