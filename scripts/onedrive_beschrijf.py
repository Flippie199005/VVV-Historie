"""Beschrijft de beelden uit Daves OneDrive-collectie (status te_beschrijven) op basis van de mappenstructuur
en pipeline/beelden/onedrive.tsv (handmatige aanvulling na bekijken).

Mapnamen: '1976-77/76-08-07 VVV - Barcelona/foto.jpg' -> seizoen 1976-1977, wedstrijd op 7-8-1976 (±1 dag);
jaartalmappen ('1905/05-12-29 ...') -> seizoen uit de datum; 'Elftal foto's 1970-/1984-85.jpg' -> teamfoto van dat seizoen.
Bron uit de bestandsnaam: Delpher (ddd_, ABCDDD_, KBPERS..., MMKB...), Anefo/Nationaal Archief (NL-HaNA_2.24.01.05_0_...).

onedrive.tsv: id|soort|datum|bijschrift|personen (komma's, persoons-ID's)|wedstrijd (ID, '-' = geen)
Een leeg veld = automatisch voorstel houden. Regel met soort 'weg' = record verwijderen (dubbel/geen VVV).
Gebruik: python3 scripts/onedrive_beschrijf.py [--schrijf]
"""
import collections, json, os, re, sys
from datetime import date, timedelta

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
CAT = R + 'pipeline/beelden/catalogus.json'
d = json.load(open(R + 'site/data.json'))
perdag = collections.defaultdict(list)
for m in d['matches']: perdag[m['d']].append(m)
PIDS = {p['id'] for p in d['players'] if p.get('id')} | {s['id'] for s in d['staff'] if s.get('id')}
PIDS |= {l.split('\t')[0] for l in open(R + 'pipeline/personen_ids.tsv', encoding='utf-8') if '\t' in l}

MND = ['januari', 'februari', 'maart', 'april', 'mei', 'juni', 'juli', 'augustus', 'september', 'oktober', 'november', 'december']
def lang(dt):
    if not dt: return ''
    if len(dt) == 4: return dt
    if len(dt) == 7: return f'{MND[int(dt[5:7]) - 1]} {dt[:4]}'
    return f'{int(dt[8:])} {MND[int(dt[5:7]) - 1]} {dt[:4]}'


def seizoen(dt):
    y = int(dt[:4]); m = int(dt[5:7]) if len(dt) >= 7 else 8
    return f'{y}-{y + 1}' if m >= 7 else f'{y - 1}-{y}'


def map_seizoen(top):
    m = re.match(r'(\d{4})-(\d{2})\b', top)
    if m:
        a = int(m.group(1)); return f'{a}-{a + 1}'
    return None


def norm(s): return re.sub(r'[^a-z0-9 ]', ' ', (s or '').lower())


def zoek_wedstrijd(dt, hint):
    kand = []
    for delta in (0, -1, 1):
        dd = (date.fromisoformat(dt) + timedelta(days=delta)).isoformat()
        for j, m in enumerate(perdag.get(dd, [])):
            mid = dd if j == 0 else f'{dd}-{j + 1}'
            toks = [t for t in norm(m['o']).split() if len(t) >= 3 and t not in ('vvv', 'venlo')]
            score = sum(t in norm(hint) for t in toks)
            kand.append((-score, abs(delta), mid, m))
    if not kand: return None, None
    kand.sort(key=lambda x: (x[0], x[1]))
    if kand[0][0] == 0 and kand[0][1] != 0: return None, None   # andere dag én geen naamtreffer: niet gokken
    return kand[0][2], kand[0][3]


def titel(m):
    vvv = 'VVV'
    a, b = (vvv, m['o']) if m['h'] else (m['o'], vvv)
    ga, gb = (m['gf'], m['ga']) if m['h'] else (m['ga'], m['gf'])
    return f"{a} – {b} ({ga}-{gb}), {lang(m['d'])}"


def bron(naam):
    f = os.path.basename(naam)
    if re.match(r'(ddd|ABCDDD|KBPERS\d*|MMKB\d+|KBDDD\d+|MMRHCE\d+)_', f, re.I):
        return 'Delpher (KB), krantenpagina ' + re.sub(r'_(image)?\.\w+$', '', f).replace('_', ':'), 'krantenknipsel'
    m = re.match(r'NL-HaNA_(2\.24\.[\d.]+)_0_([\d-]+)', f) or re.search(r'Bestanddeelnr_([\d-]+)', f)
    if m and m.re.pattern.startswith('NL'): return f'Anefo / Nationaal Archief, {m.group(1)}, bestanddeel {m.group(2)}', 'wedstrijdfoto'
    if m: return f'Anefo / Nationaal Archief, bestanddeel {m.group(1)}', 'wedstrijdfoto'
    m = re.match(r'urn-gvn-ANP01-(\d+)', f)
    if m: return f'ANP (Nationaal Archief / Geheugen van Nederland), urn:gvn:ANP01:{m.group(1)}', 'wedstrijdfoto'
    m = re.search(r'urn=anp_(\d{4})_(\d\d)_(\d\d)_(\d+)', f)
    if m: return f'ANP-radiobulletin {m.group(3)}-{m.group(2)}-{m.group(1)}, nr. {m.group(4)} (Delpher)', 'document'
    if 'resolver.kb.nl' in f: return 'Delpher (KB), ' + f.replace('http___', '').replace('_', ' '), 'krantenknipsel'
    return 'Collectie Dave (OneDrive), herkomst nog aan te vullen', None


def voorstel(b):
    pad = b['aangeleverd_als']
    if pad.startswith('OneDrive_1_'): pad = pad.split('/', 1)[1]
    delen = pad.split('/'); top = delen[0]; mappen = delen[1:-1]; fn = delen[-1]
    sz = '1954-1955' if '26-nov KNVB' in top else map_seizoen(top); dt = None; wid = None; mt = None
    for mp in mappen + [fn]:
        m = re.match(r'(\d{2})-(\d{2})-(\d{2})\b', mp)
        if m:
            yy = int(m.group(1)); eeuw = 1900 if (sz and int(sz[:4]) >= 1910) or yy >= 10 else 1900
            y = eeuw + yy
            try: dt = date(y, int(m.group(2)), int(m.group(3))).isoformat()
            except ValueError: dt = None
            if dt: wid, mt = zoek_wedstrijd(dt, mp)
            break
    if not sz and re.fullmatch(r'\d{4}', top):
        sz = seizoen(dt) if dt else None
    br, srt = bron(fn)
    kop = []
    if wid: kop.append({'type': 'wedstrijd', 'id': wid})
    s2 = (mt.get('s') if mt and mt.get('s') else (seizoen(mt['d']) if mt else None)) or sz
    if top.startswith('Elftal foto'):
        m = re.match(r'(\d{2})-(\d{2})', fn)
        if m:
            a = 1900 + int(m.group(1)); s2 = f'{a}-{a + 1}'; srt = 'teamfoto'
    if s2: kop.append({'type': 'seizoen', 'id': s2})
    if not kop: kop.append({'type': 'club', 'id': 'VVV-Venlo'})
    onderwerp = titel(mt) if mt else (' / '.join(mappen) if mappen else top)
    srt = srt or ('wedstrijdfoto' if mt else 'overig')
    if srt == 'document' and 'ANP' in br: bs0 = f'ANP-radiobulletin over {onderwerp}.'
    else: bs0 = None
    bs = bs0 or {'krantenknipsel': f'Krantenpagina over {onderwerp}.', 'teamfoto': f'Elftalfoto van VVV, seizoen {s2}.',
          'wedstrijdfoto': f'{onderwerp}.'}.get(srt, f'{onderwerp}.')
    return {'soort': srt, 'datum': (mt['d'] if mt else dt) or (top if re.fullmatch(r'\d{4}', top) else None),
            'bron': br, 'bijschrift': bs, 'koppelingen': kop, '_wedstrijd': wid}


def main():
    cat = json.load(open(CAT, encoding='utf-8'))
    hand = {}
    p = R + 'pipeline/beelden/onedrive.tsv'
    if os.path.exists(p):
        for l in open(p, encoding='utf-8'):
            if not re.match(r'b\d', l): continue
            v = (l.rstrip('\n').split('|') + [''] * 6)[:6]
            hand[v[0]] = v[1:]
    weg, n = set(), 0
    for b in cat['beelden']:
        if b.get('status') != 'te_beschrijven' or 'aangeleverd_als' not in b: continue
        v = voorstel(b)
        h = hand.get(b['id'])
        if h:
            srt, dt, bs, pers, wed = h
            if srt == 'weg': weg.add(b['id']); continue
            if srt: v['soort'] = srt
            if dt: v['datum'] = dt
            if bs: v['bijschrift'] = bs
            if wed.startswith('S:'):
                v['koppelingen'] = [k for k in v['koppelingen'] if k['type'] not in ('seizoen', 'club')] + [{'type': 'seizoen', 'id': wed[2:]}]
            elif wed == '-': v['koppelingen'] = [k for k in v['koppelingen'] if k['type'] != 'wedstrijd']
            elif wed:
                v['koppelingen'] = [k for k in v['koppelingen'] if k['type'] != 'wedstrijd']
                v['koppelingen'].insert(0, {'type': 'wedstrijd', 'id': wed})
                if not any(k['type'] == 'seizoen' for k in v['koppelingen']):
                    m = perdag[wed[:10]][0]; v['koppelingen'].append({'type': 'seizoen', 'id': m.get('s') or seizoen(m['d'])})
            for pid in [x.strip() for x in pers.split(',') if x.strip()]:
                assert pid in PIDS, f"{b['id']}: onbekende persoon {pid}"
                v['koppelingen'].append({'type': 'persoon', 'id': pid})
        print(b['id'], v['soort'], v['datum'], ','.join(f"{k['type'][0]}:{k['id']}" for k in v['koppelingen']), '|', v['bijschrift'][:80], '|', v['bron'][:40])
        if '--schrijf' in sys.argv and h is not None:
            v.pop('_wedstrijd')
            b.update({k: x for k, x in v.items() if x is not None}); b.pop('status'); n += 1
    if '--schrijf' in sys.argv:
        cat['beelden'] = [b for b in cat['beelden'] if b['id'] not in weg]
        json.dump(cat, open(CAT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(f'beschreven: {n}, verwijderd: {len(weg)}', file=sys.stderr)


if __name__ == '__main__':
    main()
