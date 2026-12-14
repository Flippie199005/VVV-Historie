#!/usr/bin/env python3
"""Verwerkt pipeline/amateur/voetbalarchieven.json in pipeline/amateur/wedstrijden.json.

- Bestaande duels 1945-1954 (RSSSF): datum en scoreverloop aanvullen, voetbalarchieven.nl als tweede bron.
- Ontbrekende duels (1e klasse 1913-1922, KNVB-beker t/m 1950, het gestaakte duel van 1946): nieuw, status 'één bron'.
- Eindstanden per seizoen onder 'standen'.
Idempotent: opnieuw draaien geeft hetzelfde resultaat.
"""
import json, re, difflib, collections, sys

VA_F = 'pipeline/amateur/voetbalarchieven.json'
AM_F = 'pipeline/amateur/wedstrijden.json'
VA = json.load(open(VA_F, encoding='utf-8'))
AM = json.load(open(AM_F, encoding='utf-8'))
BASE = VA['bron']

COMP = {  # competitienaam per paginatype
    '1e-klasse-zuid-ii': '1e Klasse Zuid II', '1e-klasse-zuid-i': '1e Klasse Zuid I', '1e-klasse-zuid': '1e Klasse Zuid',
    '1e-klasse-e': '1e Klasse E', '1e-klasse-d': '1e Klasse D', '1e-klasse-c': '1e Klasse C', 'knvb-beker': 'KNVB-beker',
}
# duels die volgens de bron niet meetellen (overgespeeld); sleutel (datum, thuis)
ONGELDIG = {('19/12/1915', 'VVV'): 'Wedstrijd telde niet en werd op 24-04-1916 overgespeeld (stand en kruistabel tellen 0-4).'}
NOTA = {
    ('03/02/1946', 'VVV'): ('Een kwartier voor tijd gestaakt wegens hevige regenval; het restant werd niet uitgespeeld. De stand bij staken (1-3) werd de uitslag.', (1, 3)),
    ('24/04/1916', 'VVV'): ('Overgespeelde wedstrijd (het duel van 19-12-1915, 1-1, telde niet).', None),
    ('05/12/1920', 'MVV'): ('MVV protesteerde tegen deze wedstrijd; het protest werd afgewezen.', None),
    ('26/03/1922', 'VVV'): ('Voetnoot bij de uitslag in de bron.', None),
    ('28/10/1951', 'VVV'): ('Voetnoot bij de uitslag in de bron.', None),
}


def schoon(n):
    n = re.sub(r'\s*\((?:I|II|III|IV|Afd\.|Venlo)\)$', '', n.strip())
    n = re.sub(r'\s*\((?:I|II|III|IV|Afd\.)\)$', '', n)
    n = re.sub(r'[*#¹²³ᴿᴷ]+', '', n).strip()
    return {'t Zesde': "'t Zesde", 'Philips': 'Philips SV', 'Velocitas (Br.)': 'Velocitas', 'Vlissingen': 'VC Vlissingen'}.get(n, n)


def comp_van(slug):
    base = re.sub(r'-\d{4}-\d{4}$', '', slug)
    return COMP.get(base)


def seizoen(slug):
    return re.search(r'(\d{4}-\d{4})$', slug).group(1)


def isodate(d):
    return '-'.join(reversed(d.split('/'))) if re.match(r'\d\d/\d\d/\d{4}$', d) else None


# ---------- wedstrijdrijen ----------
rijen = []
for slug, r in VA['paginas'].items():
    s = seizoen(slug)
    if s >= '1954-1955': continue
    for row in r['m']:
        row = list(row)
        if row and row[0] == '' and len(row) > 4 and (re.match(r'\d\d/', row[1]) or row[1] == ''): row = row[1:]
        if not re.match(r'\d\d/\d\d/\d{4}$', row[0]) and row[0] != '': row = [''] + row
        d, h, a, u = row[:4]
        if 'VVV' not in (schoon(h), schoon(a)) and not (h.startswith('VVV') or a.startswith('VVV')): continue
        rest = [x for x in row[4:] if x]
        rijen.append(dict(slug=slug, s=s, d=d, h=h, a=a, u=u.strip(), rest=rest))


def score(u):
    m = re.match(r'(\d+)\s*-\s*(\d+)', u)
    return (int(m.group(1)), int(m.group(2))) if m else None


def verloop(txt, thuis_vvv):
    """'0-1 Deckers, 1-1 Dahlmans, 3-1 en 4-1 Nass' -> ev-lijst, of None als het niet sluitend te lezen is."""
    if not txt or 'geen scoreverloop' in txt: return None
    ev = []
    for part in re.split(r',\s*(?=\d+-\d+)', txt.replace('. ', ', ')):
        part = part.strip().rstrip(',')
        m = re.match(r'((?:\d+-\d+(?:,\s*|\s+en\s+))*\d+-\d+)\s*(.*)$', part)
        if not m: return None
        standen = re.findall(r'\d+-\d+', m.group(1))
        naam = m.group(2).strip()
        f = None
        if re.search(r'\(pen\)', naam): f = 'pen'; naam = re.sub(r'\s*\(pen\)', '', naam).strip()
        if naam in ('(e.d.)', 'e.d.'): f = 'ed'; naam = ''
        if naam.lower() == 'onbekend': naam = ''
        for st in standen:
            a, b = map(int, st.split('-'))
            ev.append((a, b, naam, f))
    out, prev = [], (0, 0)
    for a, b, naam, f in ev:
        if (a, b) == (prev[0] + 1, prev[1]): kant = 0
        elif (a, b) == (prev[0], prev[1] + 1): kant = 1
        else: return None
        vvv = 1 if (kant == 0) == thuis_vvv else 0
        e = {'v': vvv, 's': [a, b]}
        if naam: e['p'] = naam
        if f: e['f'] = f
        out.append(e)
        prev = (a, b)
    return out


bron_va = lambda slug: {'naam': f"voetbalarchieven.nl – {comp_van(slug) or slug} {seizoen(slug)}", 'url': BASE + slug + '/'}

W = AM['wedstrijden']
gebruikt = set()
stats = collections.Counter()
for w in W:
    s = w.get('seizoen')
    if not s or s < '1945' or w.get('c') == 'B': continue
    if all('voetbalarchieven' in (b.get('url') or '') for b in w.get('bronnen', [])): continue
    kand = []
    for i, x in enumerate(rijen):
        if x['s'] != s or 'beker' in x['slug'] or i in gebruikt: continue
        thuis = schoon(x['h']) == 'VVV'
        if thuis != bool(w['h']): continue
        sc = score(x['u'])
        gfga = (sc if thuis else sc[::-1]) if sc else None
        opp = schoon(x['a'] if thuis else x['h'])
        a_, b_ = re.sub(r'\W', '', opp.lower()), re.sub(r'\W', '', w['o'].lower())
        r = 1.0 if (a_ in b_ or b_ in a_) else difflib.SequenceMatcher(None, a_, b_).ratio()
        kand.append(((gfga == (w['gf'], w['ga'])) * 2 + r, i, x))
    if not kand: stats['geen kandidaat'] += 1; print('GEEN', s, w['o']); continue
    kand.sort(key=lambda k: -k[0])
    sc_, i, x = kand[0]
    if sc_ < 2.4: stats['twijfel'] += 1; print('TWIJFEL', s, w['o'], x); continue
    gebruikt.add(i)
    dd = isodate(x['d'])
    if dd and not w.get('d'):
        w['d'] = dd; stats['datum'] += 1
    elif dd and w['d'] != dd:
        n = f"Voetbalarchieven.nl geeft {x['d'].replace('/', '-')} als datum."
        if n not in w.get('datum_notitie', ''): w['datum_notitie'] = (w.get('datum_notitie', '') + ' ' + n).strip()
        stats['datum afwijkend'] += 1
    b = bron_va(x['slug'])
    if not any(bb.get('url') == b['url'] for bb in w.get('bronnen', [])): w.setdefault('bronnen', []).append(b)
    if w.get('status') == 'datum ontbreekt' and w.get('d'): w['status'] = 'bevestigd'
    if not w.get('ev') and x['rest']:
        ev = verloop(x['rest'][-1], bool(w['h']))
        if ev and len(ev) == w['gf'] + w['ga'] and ev[-1]['s'] == ([w['gf'], w['ga']] if w['h'] else [w['ga'], w['gf']]):
            w['ev'] = ev; w.setdefault('src', {})['ev'] = 'voetbalarchieven.nl'; stats['scoreverloop'] += 1
        elif x['rest'][-1] and 'geen scoreverloop' not in x['rest'][-1]:
            stats['scoreverloop onleesbaar/onvolledig'] += 1

# ---------- nieuwe duels ----------
bestaand = {(w.get('d'), w.get('o')) for w in W}
# zonder datum (of met een later toegevoegde datum) herkennen we een bestaand duel aan seizoen + soort + thuis/uit
# + tegenstander + uitslag, bijv. VVV–Stein 1935-36 (bij ons 13-10-1935, bij voetbalarchieven.nl zonder datum)
_zonder_datum = lambda w: (w.get('seizoen'), w.get('c'), int(bool(w.get('h'))), w.get('o'), w.get('gf'), w.get('ga'))
bestaand_zd = {_zonder_datum(w) for w in W}
# met datum: VVV speelt één duel per dag, dus dezelfde datum + soort + thuis/uit + uitslag is hetzelfde duel, ook
# als de clubnaam anders gespeld is (Fortuna / Fortuna (Vlaardingen), Maurits / Staatsmijn Maurits, Palemig (nw.))
_op_datum = lambda w: (w.get('d'), w.get('c'), int(bool(w.get('h'))), w.get('gf'), w.get('ga'))
bestaand_od = {_op_datum(w) for w in W if w.get('d')}
for i, x in enumerate(rijen):
    if i in gebruikt: continue
    thuis = schoon(x['h']) == 'VVV' or x['h'].startswith('VVV')
    beker = 'beker' in x['slug']
    if not beker and x['s'] >= '1945' and (x['d'], x['h']) not in NOTA: continue
    key = (x['d'], schoon(x['h']))
    if key in ONGELDIG: continue
    sc = score(x['u'])
    nota, forceer = NOTA.get(key, (None, None))
    if forceer: sc = forceer
    opp = schoon(x['a'] if thuis else x['h'])
    rec = {'seizoen': x['s'], 'competitie': comp_van(x['slug']) or 'KNVB-beker', 'tp': 'A', 'c': 'B' if beker else 'C',
           'h': 1 if thuis else 0, 'o': opp}
    dd = isodate(x['d'])
    if dd: rec['d'] = dd
    if sc:
        rec['gf'], rec['ga'] = (sc if thuis else sc[::-1])
    notes = [nota] if nota else []
    for extra in x['rest']:
        if re.search(r'\d+-\d+', extra) and len(rec.get('ev', [])) == 0 and sc:
            ev = verloop(extra, thuis)
            if ev and len(ev) == sum(sc) and ev[-1]['s'] == list(sc): rec['ev'] = ev
        elif extra: notes.append(extra.rstrip('.') + '.')
    if re.search(r'reg', x['u']): notes.append('Reglementaire uitslag.')
    if notes: rec['note'] = ' '.join(notes)
    rec['bronnen'] = [bron_va(x['slug'])]
    rec['status'] = 'één bron' if dd and sc else 'datum ontbreekt'
    if (rec.get('d'), rec['o']) in bestaand: continue
    if not rec.get('d') and _zonder_datum(rec) in bestaand_zd: stats['al bekend (zonder datum)'] += 1; continue
    if rec.get('d') and _op_datum(rec) in bestaand_od: stats['al bekend (andere clubnaam)'] += 1; continue
    W.append(rec); bestaand.add((rec.get('d'), rec['o'])); bestaand_zd.add(_zonder_datum(rec))
    if rec.get('d'): bestaand_od.add(_op_datum(rec))
    stats['nieuw ' + rec['c']] += 1

# ---------- eindstanden ----------
def stand_rijen(tab):
    rows = []
    for row in tab:
        cells = [c for c in row if c not in ('', 'hlkamp', 'hlprom', 'hldegr', 'hlhand', 'hltussen', 'hlnivo')]
        if len(cells) < 9 or not cells[0].isdigit(): continue
        club = schoon(cells[1])
        nums = cells[2:9]
        if not all(re.match(r'^-?\d+$', n) for n in nums): continue
        P, Wn, D, L, pts, GF, GA = map(int, nums)
        rows.append([cells[0], club, P, Wn, D, L, GF, GA, str(pts), 1 if club == 'VVV' else 0])
    return rows


standen = {}
for slug, r in VA['paginas'].items():
    s = seizoen(slug)
    if 'beker' in slug or s >= '1954-1955': continue
    beste = None
    for tab in r['s']:
        kop = next((row[2] for row in tab if row and row[0] == 'hltussen'), None)
        rows = stand_rijen(tab)
        if not any(x[9] for x in rows): continue
        n = max(x[2] for x in rows)
        if beste is None or n > beste[0]: beste = (n, rows, kop)
    if beste:
        standen[s] = {'competitie': comp_van(slug) or (beste[2] or '').replace('/b>', '').strip(), 'rows': beste[1],
                      'bron': bron_va(slug)}
AM['standen'] = dict(sorted(standen.items()))
W.sort(key=lambda w: (w.get('d') or (w.get('seizoen') or '9999')[:4] + '-12-31'))
json.dump(AM, open(AM_F, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(dict(stats), 'standen:', len(standen))
