"""Delpher-krantenfoto's klaarzetten voor de R2-inbox (chat E, beeldbank).

Invoer (buiten de repo, want het concept bevat OCR-tekst):
  - concept-JSON met per foto delpher_id, bestand_lokaal, soort, datum, bron, bron_url en voorgestelde
    koppelingen (gemaakt door een datachat, door Dave als VVV aangemerkt);
  - de map met de uitgeknipte foto's (bestand_lokaal).
Plus pipeline/beelden/delpher_besluiten.json (afwijzen / controleren / aanpassen).

Uitvoer: één zip met per foto het beeld + een .txt in het formaat van docs/foto-sjabloon.txt, met
machinevelden (Koppelingen, Bron-url, Delpher-id, Status). Dave sleept die zip in inbox/ van de bucket
vvv-historie-orginelen; pipeline/verwerk_inbox.py zet de records dan meteen beschreven en gepubliceerd in
de catalogus (Status: gecontroleerd; Delpher gaf toestemming, 11-12-2026).

Dezelfde persfoto in meerdere kranten gaat er één keer in: de grootste scan. De rest staat in het rapport.
Staat dezelfde persfoto (andere krant) al in de catalogus, dan gaat hij er niet nog eens in.

Koppelingen in 'aanpassen' (delpher_besluiten.json): 'wedstrijd:1959-06-17; seizoen:1958-1959;
persoon:gijs-nass (staand, 6e van links)'. De positie tussen haakjes is optioneel (zie BEELDEN.md).
Een persoon die bij een wedstrijdfoto niet in de opstelling van die wedstrijd staat, wordt in het rapport gemeld.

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

    def zelfde_foto(a, b):
        return sleutel(a) == sleutel(b) and difflib.SequenceMatcher(
            None, norm(a['onderschrift_ocr']), norm(b['onderschrift_ocr'])).ratio() > 0.55

    los = bes.get('los_houden', {})
    in_cat = [r for r in con if r['delpher_id'] in al]
    cat_id = {b['delpher_id']: b['id'] for b in cat if b.get('delpher_id')}
    opstelling = {w: {data['players'][e[0]]['id'] for e in m.get('lu', [])} for w, m in W.items()}

    rap = collections.defaultdict(list)
    kandidaten = []
    for r in con:
        did = r['delpher_id']
        if did in bes['afwijzen']: rap['afgewezen'].append((did, r['bron'], bes['afwijzen'][did])); continue
        if did in al: rap['al in de catalogus'].append((did, r['bron'], cat_id[did])); continue
        if not px(r): rap['geen beeldbestand (nog ophalen)'].append((did, r['bron'], r.get('bron_url', ''))); continue
        al_dubbel = next((x for x in in_cat if did not in los and x['delpher_id'] not in los and zelfde_foto(x, r)), None)
        if al_dubbel:
            rap['dubbel (zelfde foto staat al in de catalogus)'].append(
                (did, r['bron'], f"{cat_id[al_dubbel['delpher_id']]} ({al_dubbel['bron']})")); continue
        kandidaten.append(r)
    # zelfde persfoto in meerdere kranten: zelfde wedstrijd/datum en vrijwel hetzelfde onderschrift
    groepen = []
    for r in kandidaten:
        if r['delpher_id'] in los:
            groepen.append([r]); continue
        for g in groepen:
            if g[0]['delpher_id'] in los: continue
            if zelfde_foto(g[0], r):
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
                kop = []
                for x in aan['koppelingen'].split(';'):
                    if not x.strip(): continue
                    t, i = x.strip().split(':', 1)
                    m_pos = re.match(r'^(.*?)\s*\((.+)\)$', i)
                    kop.append((t, m_pos.group(1), m_pos.group(2)) if m_pos else (t, i.strip(), ''))
            else:
                kop = [(k['type'], k['id'], '') for k in r['koppelingen']]
            fout = [f'{t}:{i}' for t, i, _ in kop if not ((t == 'wedstrijd' and i in W) or (t == 'persoon' and i in P)
                                                          or (t == 'seizoen' and i in seizoenen))]
            if fout: raise SystemExit(f'{did}: onbekende koppeling {fout}')
            ws = [i for t, i, _ in kop if t == 'wedstrijd']
            pers = [P[i] for t, i, _ in kop if t == 'persoon']
            for t, i, _ in kop:
                if t == 'persoon' and ws and opstelling.get(ws[0]) and i not in opstelling[ws[0]]:
                    rap['persoon niet in de opstelling (nakijken)'].append((did, ws[0], i))
            if aan.get('bijschrift'):
                bijschrift = aan['bijschrift']
            elif ws:
                wd = W[ws[0]]['d']
                lead = {'wedstrijdfoto': 'Spelmoment uit', 'krantenknipsel': 'Krantenfoto bij'}.get(soort, 'Bij')
                bijschrift = f'{lead} {match_tekst(ws[0])}, {datum_lang(wd)}.'
                if pers: bijschrift += ' Op de foto onder anderen ' + (', '.join(pers[:-1]) + ' en ' + pers[-1] if len(pers) > 1 else pers[0]) + '.'
            else:
                raise SystemExit(f'{did}: geen wedstrijd en geen bijschrift in delpher_besluiten.json')
            seizoen = next((i for t, i, _ in kop if t == 'seizoen'), 'zonder-seizoen')
            controleren = did in bes['controleren']
            regels = [f'Soort: {soort}', f'Datum: {aan.get("datum", r["datum"])}', f'Bijschrift: {bijschrift}',
                      f'Bron: {krant(r["bron"])} (via Delpher)', f'Bron-url: {r["bron_url"]}', f'Delpher-id: {did}',
                      'Rechten: toestemming via Delpher (KB), 11-12-2026',
                      'Koppelingen: ' + '; '.join(f'{t}:{i}' + (f' ({p})' if p else '') for t, i, p in kop)]
            if controleren: regels.append(f'Opmerking: controleren: {bes["controleren"][did]}')
            else: regels.append('Status: gecontroleerd')
            stam = f"delpher/{seizoen}/{os.path.splitext(r['bestand_lokaal'])[0]}"
            z.write(os.path.join(map_, r['bestand_lokaal']), stam + os.path.splitext(r['bestand_lokaal'])[1])
            z.writestr(stam + '.txt', '\n'.join(regels) + '\n')
            n['controleren' if controleren else 'gecontroleerd'] += 1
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
