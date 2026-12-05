"""Beeldendatabank bouwen.

Bron (de database):  beelden/catalogus.json   – één record per beeld, met koppelingen
Uitvoer:             site/beelden.json        – beelden + opzoek-indexen per persoon/wedstrijd/seizoen/club
                     site/media.json          – oud formaat (één hoofdbeeld per onderwerp) voor de huidige index.html

Controleert als een database: unieke ID's, bestaande bestanden, en elke koppeling moet naar
een bestaande persoon, wedstrijd, seizoen of club wijzen. Bij een fout stopt het script.
Draaien vanuit pipeline/:  python3 build_beelden.py
"""
import json, os, re, sys, collections

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', 'site')
CAT = os.path.join(HERE, 'beelden', 'catalogus.json')

SOORTEN = {'portret', 'teamfoto', 'wedstrijdfoto', 'poster', 'logo', 'krantenknipsel',
           'document', 'programmaboekje', 'stadion', 'video', 'overig'}
TYPES = {'persoon', 'wedstrijd', 'seizoen', 'club'}


def wedstrijd_ids(matches):
    """Vaste wedstrijd-ID: de datum; een tweede wedstrijd op dezelfde dag krijgt '-2', enz."""
    seen = collections.Counter(); out = []
    for m in matches:
        seen[m['d']] += 1
        out.append(m['d'] if seen[m['d']] == 1 else f"{m['d']}-{seen[m['d']]}")
    return out


def main():
    data = json.load(open(os.path.join(SITE, 'data.json'), encoding='utf-8'))
    cat = json.load(open(CAT, encoding='utf-8'))
    personen = {}
    for p in data['players']: personen[p['id']] = p['n']
    for s in data['staff']: personen.setdefault(s['id'], s['n'])
    wids = wedstrijd_ids(data['matches'])
    wset = set(wids)
    seizoenen = set(data['levels']) | set(data['squads']['s']) | set(data['tables'])
    clubs = set(data['clubs']) | {m['o'] for m in data['matches']} | {'VVV-Venlo'}

    errors = []
    ids = set(); files = set()
    index = {t: collections.defaultdict(list) for t in TYPES}
    hoofd = {t: {} for t in TYPES}
    for b in cat['beelden']:
        bid = b.get('id', '?')
        if not re.fullmatch(r'b\d{4,}', bid): errors.append(f'{bid}: id moet b0001-vorm hebben')
        if bid in ids: errors.append(f'{bid}: dubbele id')
        ids.add(bid)
        if b.get('soort') not in SOORTEN: errors.append(f"{bid}: onbekende soort {b.get('soort')}")
        if b.get('soort') == 'video':
            if not b.get('url'): errors.append(f'{bid}: video zonder url')
        else:
            for k in ('bestand', 'thumb'):
                f = b.get(k)
                if k == 'bestand' and not f: errors.append(f'{bid}: geen bestand')
                if f and not os.path.exists(os.path.join(SITE, f)): errors.append(f'{bid}: bestand {f} bestaat niet')
            if b.get('bestand') in files: errors.append(f"{bid}: bestand {b['bestand']} staat al in een ander record")
            files.add(b.get('bestand'))
        if not b.get('bron'): errors.append(f'{bid}: bron ontbreekt')
        for k in b.get('koppelingen', []):
            t, i = k.get('type'), k.get('id')
            ok = (t == 'persoon' and i in personen) or (t == 'wedstrijd' and i in wset) or \
                 (t == 'seizoen' and i in seizoenen) or (t == 'club' and i in clubs)
            if not ok:
                errors.append(f'{bid}: koppeling {t}:{i} bestaat niet'); continue
            index[t][i].append(bid)
            if k.get('hoofd'):
                if i in hoofd[t]: errors.append(f'{bid}: {t}:{i} heeft al hoofdbeeld {hoofd[t][i][0]}')
                hoofd[t][i] = (bid, k)
    if errors:
        print('\n'.join('FOUT: ' + e for e in errors)); sys.exit(1)

    B = {b['id']: b for b in cat['beelden']}
    out = {'fmt': 1, 'beelden': cat['beelden'],
           'index': {t: dict(sorted(v.items())) for t, v in index.items()},
           'hoofd': {t: {i: h[0] for i, h in v.items()} for t, v in hoofd.items()}}
    json.dump(out, open(os.path.join(SITE, 'beelden.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, separators=(',', ':'))

    # compatibel media.json (formaat dat de huidige index.html leest)
    def item(h):
        bid, k = h; b = B[bid]; it = {'src': b['bestand']}
        th = k.get('thumb', b.get('thumb'))
        if th: it['thumb'] = th
        cap = k.get('bijschrift', b.get('bijschrift'))
        if cap: it['caption'] = cap
        return it
    wd = dict(zip(wids, (m['d'] for m in data['matches'])))
    media = {'_uitleg': cat.get('_media_uitleg', ''),
             'clubs': {c: {'logo': B[h[0]]['bestand']} for c, h in hoofd['club'].items()},
             'persons': {personen[p]: [item(b)] for p, b in hoofd['persoon'].items()},
             'matches': {wd[w]: [item(b)] for w, b in hoofd['wedstrijd'].items()},
             'seasons': {s: [item(b)] for s, b in hoofd['seizoen'].items()}}
    json.dump(media, open(os.path.join(SITE, 'media.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    n = collections.Counter(b['soort'] for b in cat['beelden'])
    print(f"beelden: {len(cat['beelden'])} {dict(n)}; koppelingen: " +
          ', '.join(f'{t} {sum(len(v) for v in index[t].values())}' for t in sorted(TYPES)))


if __name__ == '__main__':
    main()
