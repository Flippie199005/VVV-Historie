"""Maakt pipeline/beelden/gemeentearchief.json uit pipeline/beelden/gemeentearchief.tsv: zoekt wedstrijd, seizoen en personen bij elke foto (zie docs/GEMEENTEARCHIEF.md)."""
import collections, json, re, sys, unicodedata, glob
from datetime import date, timedelta

import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
d = json.load(open(R + 'site/data.json'))
P = d['players']; S = d['staff']


def norm(s):
    s = unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower()
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]', ' ', s))


rec = {}
COL = {'D': 'Dagblad voor Noord-Limburg, negatievencollectie', 'A': 'Fotocollectie Algemene', 'W': 'Aanwinsten vanaf 1984', 'G': 'Grote Formaten Collectie', 'T': 'Tegelen gemeente Fotocollectie', 'S': 'Dia-collectie'}
for l in open(R + 'pipeline/beelden/gemeentearchief.tsv', encoding='utf-8'):
    if not re.match(r'\d', l): continue
    g, off, dt, w, c, t = l.rstrip('\n').split('|', 5)
    rec[g] = (str(int(g) + int(off)), dt, w, COL[c], t)
EX = re.compile(r'VVV-kantoor|VVV kantoor|Vreemdelingenverkeer|toerist|Muziekschool|restaurant van Mikan|Joegoslavisch restaurant|Vader Klaassens|Sur Meuse|La Station|Engelse bus|hondenvereniging|Canida|woonwagenkamp|Spel binnen grenzen|foutief geparkeerd|Volksuniversiteit|Kapelaan in Venlo|De Groote Heide|vanuit de richting Kaldenkerken|Werklust|Bruidsreportage|parkeerterrein|Paradefeesten|Restaurant "De Koel"|Café "De Kraal"\.|Café "de Kraal" van|Sportclub "?Irene"? bij|Tiglieja|kienavond', re.I)
INC = re.compile(r'\bVVV\b|Sportclub Venlo|Jan Klaassens|Gijs Nass', re.I)

def seizoen(dt):
    y = int(dt[:4]); m = int(dt[5:7]) if len(dt) >= 7 else 1
    return f'{y}-{y+1}' if m >= 7 else f'{y-1}-{y}'


perdag = collections.defaultdict(list)
for m in d['matches']: perdag[m['d']].append(m)
# seizoensspelers
seiz = collections.defaultdict(set)
for m in d['matches']:
    for l in m.get('lu') or []: seiz[m.get('s') or seizoen(m['d'])].add(l[0])
for s, l in d['squads']['s'].items():
    for x in l: seiz[s].add(x['i'])
vol = collections.defaultdict(set)
for i, p in enumerate(P):
    if p.get('id'): vol[norm(p['n']).strip()].add(('p', i))
for i, p in enumerate(S):
    if p.get('id'): vol[norm(p['n']).strip()].add(('s', i))
ALIAS = {'dr p tjen': 'pico tjen tjauw min', 'dr tjen': 'pico tjen tjauw min', 'jacky cordang': 'jacques cordang', 'eddie sobczak': 'eddy sobczak', 'eddy sobczak': 'eddy sobczak'}


def pid(k): return (P if k[0] == 'p' else S)[k[1]]['id']


STOP = {'fc', 'sc', 'vv', 'sv', 'the', 'de', 'den', 'go', 'jong', 'venlo', 'vvv'}
def tokens(c): return [t for t in norm(c).split() if len(t) >= 3 and t not in STOP]

# handmatige datumcorrecties (archief vs data, zie docs/GEMEENTEARCHIEF.md)
WED_HAND = {'1156414': '1948-03-07', '1156539': '1948-03-07', '2598204': '1952-10-05', '2974267': '1957-01-27', '3057376': '1959-11-08',
            '3085439': None, '9128519': None, '9128633': None, '3414686': None, '3415003': None, '3415026': None}
out = []; stats = collections.Counter()
for gid, (media, dt, wh, col, besch) in sorted(rec.items(), key=lambda x: int(x[0])):
    dt = dt or None
    wed = None
    zs = None; club = False
    if wh == '-': wed = None
    elif wh == 'C': club = True
    elif wh.startswith('S:'): zs = wh[2:]
    elif wh: wed = wh
    elif dt and len(dt) == 10 and not zs:
        kand = []
        for delta in (0, -1, 1):
            dd = (date.fromisoformat(dt) + timedelta(days=delta)).isoformat()
            for j, mm in enumerate(perdag.get(dd, [])):
                if any(tk in norm(besch) for tk in tokens(mm['o'])): kand.append((abs(delta), dd if j == 0 else f'{dd}-{j+1}'))
        if kand: wed = sorted(kand)[0][1]
        else: print('GEEN WEDSTRIJD', gid, dt, besch[:60], file=sys.stderr)
    mt = None
    if wed:
        dd = wed[:10]; j = int(wed[11:]) - 1 if len(wed) > 10 else 0; mt = perdag[dd][j]
    sz = zs or (mt.get('s') if mt and mt.get('s') else (seizoen(mt['d']) if mt else (seizoen(dt) if dt and len(dt) >= 7 else None)))
    if not sz and dt and len(dt) == 4 and gid in ('172866', '634307', '633542', '1056798', '2046155', '890041', '890087', '1134547', '1097233', '1412351', '4171342', '4147817', '3711052', '3711128', '3956009', '4010185', '4010239', '4033525', '3848636', '3677912', '3678032', '3678074', '9128519', '9128633', '4908368', '4328262', '4328413', '4339561'):
        sz = {'172866': '1958-1959', '634307': '1977-1978', '633542': '1943-1944'}.get(gid)
    pers = []
    for k, ids in vol.items():
        if len(ids) == 1 and len(k.split()) >= 2 and re.search(r'\b' + re.escape(k) + r'\b', norm(besch)): pers.append(next(iter(ids)))
    for a_, b_ in ALIAS.items():
        if re.search(r'\b' + a_ + r'\b', norm(besch)) and len(vol.get(b_, ())) == 1: pers.append(next(iter(vol[b_])))
    if sz and sz in seiz:
        cand = collections.defaultdict(set)
        for i in seiz[sz]:
            nm = norm(P[i]['n']).split()
            for n in range(1, min(3, len(nm)) + 1): cand[' '.join(nm[-n:])].add(i)
        for k, ids in cand.items():
            if len(ids) == 1 and len(k) >= 4 and re.search(r'\b' + re.escape(k) + r'\b', norm(besch)):
                i = next(iter(ids))
                ini = re.findall(r'\b([A-Z])\.\s*(?:v\.\s*d\.\s*|van\s+|de\s+)?' + re.escape(P[i]['n'].split()[-1]), besch)
                if ini and P[i]['n'][0] not in ini: continue
                if any(pid(p).endswith('-' + k.replace(' ', '-')) for p in pers): continue
                if ('p', i) not in pers: pers.append(('p', i))
    tl = besch.lower()
    soort = 'teamfoto' if re.search(r'elftal|teamfoto|team van|bestuur|voetbalteam|^vvv met|^vvv in het seizoen|^fc vvv in seizoen|^voetbalvereniging|veteranen', tl) and not re.search(r'spelmoment|nederlands elftal', tl) else \
            'wedstrijdfoto' if wed or re.search(r' – |spelmoment|wedstrijd', besch) else \
            'portret' if len(set(pers)) == 1 else 'overig'
    kop = []
    if wed: kop.append({'type': 'wedstrijd', 'id': wed})
    if sz: kop.append({'type': 'seizoen', 'id': sz})
    if club or not kop: kop.append({'type': 'club', 'id': 'VVV-Venlo'})
    for p in dict.fromkeys(pers): kop.append({'type': 'persoon', 'id': pid(p)})
    out.append({'gav_id': gid, 'media': media, 'soort': soort, 'datum': dt, 'bijschrift': besch,
                'bron': f'Gemeentearchief Venlo, {col}', 'koppelingen': kop})
    stats['opgenomen'] += 1; stats['met wedstrijd'] += bool(wed); stats['personen'] += len(set(pers))
    print(gid, dt, soort, wed or '', sz or '', ','.join(pid(p) for p in dict.fromkeys(pers)), '|', besch[:50])
print(dict(stats), file=sys.stderr)
json.dump({'_uitleg': 'Gegenereerd uit gemeentearchief.tsv (selectie uit de beeldbank van het Gemeentearchief Venlo, zie docs/GEMEENTEARCHIEF.md); '
           'opgehaald door pipeline/gav_fotos.py. Gebruik toegestaan voor deze niet-commerciële site met bronvermelding (besluit Dave 06-12-2026).',
           'beelden': out}, open(R + 'pipeline/beelden/gemeentearchief.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
