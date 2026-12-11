"""Delpher-krantenfoto's klaarzetten voor de R2-inbox (chat E, beeldbank).

Invoer (buiten de repo, want het concept bevat OCR-tekst):
  - concept-JSON met per foto delpher_id, bestand_lokaal, soort, datum, bron, bron_url en voorgestelde
    koppelingen (gemaakt door een datachat, door Dave als VVV aangemerkt);
  - de map met de uitgeknipte foto's (bestand_lokaal).
Plus pipeline/beelden/delpher_besluiten.json (afwijzen / controleren / aanpassen).

Uitvoer: één zip met per foto het beeld + een .txt in het formaat van docs/foto-sjabloon.txt, met
machinevelden (Koppelingen, Bron-url, Delpher-id, Status). Dave sleept die zip in inbox/ van de bucket
vvv-historie-orginelen; pipeline/verwerk_inbox.py zet de records dan meteen beschreven in de catalogus,
met status 'wacht_op_rechten' (niet gepubliceerd tot de rechten geregeld zijn).

Dezelfde persfoto in meerdere kranten gaat er één keer in: de grootste scan. De rest staat in het rapport.

Gebruik:  python3 scripts/delpher_inbox_pakket.py CONCEPT.json FOTOMAP UIT.zip [RAPPORT.md]
"""
import collections, difflib, json, os, re, sys, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.join(HERE, '..', 'pipeline')
sys.path.insert(0, PIPE)
from build_beelden import wedstrijd_ids  # noqa: E402

MAANDEN = 'januari februari maart april mei juni juli augustus september oktober november december'.split()


def datum_lang(d):
    j, m, dd = d.split('-')
    return f'{int(dd)} {MAANDEN[int(m) - 1]} {j}'


def krant(bron):
    """'De Tĳd : godsdienstig-staatkundig dagblad 1955-04-12' -> 'De Tijd 1955-04-12'."""
    m = re.match(r'^(.*?)\s+(\d{4}-\d{2}-\d{2})$', bron.strip())
    titel, dag = (m.group(1), m.group(2)) if m else (bron, '')
    titel = titel.split(' : ')[0].replace('ĳ', 'ij').replace('Ĳ', 'IJ').strip()
    return f'{titel} {dag}'.strip()


def norm(t):
    t = t.split(' — ', 1)[-1] if ' — ' in t else t
    return re.sub(r'[^a-z]', '', t.lower())[:220]


def main(concept, map_, uit, rapport=None):
    con = json.load(open(concept, encoding='utf-8'))['beelden']
    bes = json.load(open(os.path.join(PIPE, 'beelden', 'delpher_besluiten.json'), encoding='utf-8'))
    data = json.load(open(os.path.join(HERE, '..', 'site', 'data.json'), encoding='utf-8'))
    W = dict(zip(wedstrijd_ids(data['matches']), data['matches']))
    P = {p['id']: p['n'] for p in data['players']}
    P.update({s['id']: s['n'] for s in data['staff']})
    seizoenen = set(data['levels']) | set(data['squads']['s']) | set(data['tables'])
    cat = json.load(open(os.path.join(PIPE, 'beelden', 'catalogus.json'), encoding='utf-8'))['beelden']
    al = {b.get('delpher_id') for b in cat if b.get('delpher_id')}

    def px(r):
        f = r.get('bestand_lokaal')
        if not f or not os.path.exists(os.path.join(map_, f)): return 0
        from PIL import Image
        w, h = Image.open(os.path.join(map_, f)).size
        return w * h

    def sleutel(r):
        w = [k['id'] for k in r['koppelingen'] if k['type'] == 'wedstrijd']
        return w[0] if w else r['datum']

    rap = collections.defaultdict(list)
    kandidaten = []
    for r in con:
        did = r['delpher_id']
        if did in bes['afwijzen']: rap['afgewezen'].append((did, r['bron'], bes['afwijzen'][did])); continue
        if did in al: rap['al in de catalogus'].append((did, r['bron'], '')); continue
        if not px(r): rap['geen beeldbestand (nog ophalen)'].append((did, r['bron'], r.get('bron_url', ''))); continue
        kandidaten.append(r)
    # zelfde persfoto in meerdere kranten: zelfde wedstrijd/datum en vrijwel hetzelfde onderschrift
    groepen = []
    for r in kandidaten:
        if r['delpher_id'] in bes.get('los_houden', {}):
            groepen.append([r]); continue
        for g in groepen:
            if g[0]['delpher_id'] in bes.get('los_houden', {}): continue
            if sleutel(g[0]) == sleutel(r) and difflib.SequenceMatcher(
                    None, norm(g[0]['onderschrift_ocr']), norm(r['onderschrift_ocr'])).ratio() > 0.55:
                g.append(r); break
        else:
            groepen.append([r])

    def match_tekst(w):
        m = W[w]; vvv, tg = 'VVV', m['o']
        if m['h']: t = f"{vvv} – {tg} ({m['gf']}-{m['ga']})"
        else: t = f"{tg} – {vvv} ({m['ga']}-{m['gf']})"
        return t

    n = collections.Counter()
    with zipfile.ZipFile(uit, 'w', zipfile.ZIP_STORED) as z:
        for g in groepen:
            g.sort(key=lambda r: -px(r))
            r, dubbel = g[0], g[1:]
            for x in dubbel: rap['dubbel (zelfde foto, kleinere scan)'].append((x['delpher_id'], x['bron'], 'gebruikt: ' + r['delpher_id']))
            did, aan = r['delpher_id'], bes['aanpassen'].get(r['delpher_id'], {})
            soort = aan.get('soort', r['soort'])
            if 'koppelingen' in aan:
                kop = [tuple(x.strip().split(':', 1)) for x in aan['koppelingen'].split(';') if x.strip()]
            else:
                kop = [(k['type'], k['id']) for k in r['koppelingen']]
            fout = [f'{t}:{i}' for t, i in kop if not ((t == 'wedstrijd' and i in W) or (t == 'persoon' and i in P)
                                                       or (t == 'seizoen' and i in seizoenen))]
            if fout: raise SystemExit(f'{did}: onbekende koppeling {fout}')
            ws = [i for t, i in kop if t == 'wedstrijd']
            pers = [P[i] for t, i in kop if t == 'persoon']
            if aan.get('bijschrift'):
                bijschrift = aan['bijschrift']
            elif ws:
                wd = W[ws[0]]['d']
                lead = {'wedstrijdfoto': 'Spelmoment uit', 'krantenknipsel': 'Krantenfoto bij'}.get(soort, 'Bij')
                bijschrift = f'{lead} {match_tekst(ws[0])}, {datum_lang(wd)}.'
                if pers: bijschrift += ' Op de foto onder anderen ' + (', '.join(pers[:-1]) + ' en ' + pers[-1] if len(pers) > 1 else pers[0]) + '.'
            else:
                raise SystemExit(f'{did}: geen wedstrijd en geen bijschrift in delpher_besluiten.json')
            seizoen = next((i for t, i in kop if t == 'seizoen'), 'zonder-seizoen')
            controleren = did in bes['controleren']
            regels = [f'Soort: {soort}', f'Datum: {r["datum"]}', f'Bijschrift: {bijschrift}',
                      f'Bron: {krant(r["bron"])} (via Delpher)', f'Bron-url: {r["bron_url"]}', f'Delpher-id: {did}',
                      'Rechten: nog niet geregeld (krantenfoto via Delpher)',
                      'Koppelingen: ' + '; '.join(f'{t}:{i}' for t, i in kop)]
            if controleren: regels.append(f'Opmerking: controleren: {bes["controleren"][did]}')
            else: regels.append('Status: wacht_op_rechten')
            stam = f"delpher-1926-1958/{seizoen}/{os.path.splitext(r['bestand_lokaal'])[0]}"
            z.write(os.path.join(map_, r['bestand_lokaal']), stam + os.path.splitext(r['bestand_lokaal'])[1])
            z.writestr(stam + '.txt', '\n'.join(regels) + '\n')
            n['controleren' if controleren else 'wacht_op_rechten'] += 1
            rap['in het pakket'].append((did, krant(r['bron']), bijschrift))
    print(f"pakket: {sum(n.values())} foto's ({dict(n)}); " + ', '.join(f'{k}: {len(v)}' for k, v in rap.items() if k != 'in het pakket'))
    if rapport:
        with open(rapport, 'w', encoding='utf-8') as f:
            f.write('# Delpher-krantenfoto\'s: pakket voor de R2-inbox\n\n')
            for k, v in rap.items():
                f.write(f'\n## {k} ({len(v)})\n\n')
                for x in v: f.write('- `' + x[0] + '` ' + ' | '.join(s for s in x[1:] if s) + '\n')


if __name__ == '__main__':
    main(*sys.argv[1:])
