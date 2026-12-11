"""Foto's van VVV uit de fotocollectie van het Nationaal Archief ophalen (draait in GitHub Actions,
zie .github/workflows/archieffotos.yml, archief nationaal-archief; de werkruimte van Claude kan het Nationaal Archief niet bereiken).

- zoekt via de open API van het Nationaal Archief (hub3) op VVV-zoektermen
- houdt alleen voetbalfoto's van VVV met vrije rechten (CC0 / publiek domein / rechtenvrij)
- haalt het origineel op via IIIF, maakt web- en thumbversie en zet die op R2 (net als de inbox)
- zet een beschreven record in pipeline/beelden/catalogus.json, met koppelingen aan
  wedstrijd (zelfde datum + tegenstander in het bijschrift), seizoen en spelers (naam exact gelijk)
- een foto die al in de catalogus staat (na_id) wordt overgeslagen

Omgevingsvariabelen: zie verwerk_inbox.py. NA_DROOG=1 = niets uploaden of opslaan, alleen tonen.
"""
import collections, hashlib, json, os, re, sys, unicodedata
from datetime import date, timedelta
from urllib.parse import quote
from urllib.request import Request, urlopen

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
CAT = os.path.join(HERE, 'beelden', 'catalogus.json')
DATA = os.path.join(HERE, '..', 'site', 'data.json')
API = 'https://hub3.nationaalarchief.nl/api/photo/v1/search'
ZOEK = ['Alkmaar Venlo', 'Sportclub Venlo', 'VVV', 'VVV-Venlo', 'FC VVV', 'VVV Venlo', 'Venlo voetbal', 'Klaassens', 'De Kraal Venlo', 'De Koel Venlo']
VRIJ = re.compile(r'CC0|Publiek Domein|Rechtenvrij', re.I)
DROOG = os.environ.get('NA_DROOG') == '1'


def haal(url, binair=False):
    with urlopen(Request(url, headers={'User-Agent': 'VVV-historie (github.com/Flippie199005/VVV-Historie)'}), timeout=120) as r:
        b = r.read()
    return b if binair else json.loads(b)


def veld(f, k):
    return [t.strip() for t in (f.get('metaData', {}).get(k, {}).get('text') or []) if t and t.strip()]


def datum(s):
    s = (s or '').strip()
    m = re.match(r'(\d{4})-(\d{2})-(\d{2})', s) or None
    if m: return s[:10]
    m = re.match(r'(\d{2})-(\d{2})-(\d{4})', s)
    if m: return f'{m[3]}-{m[2]}-{m[1]}'
    m = re.match(r'(\d{4})', s)
    return m[1] if m else None


def norm(s):
    s = unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9 ]', ' ', s)


STOP = {'fc', 'sc', 'vv', 'sv', 'bv', 'rkc', 'afc', 'the', 'de', 'den', 'go', 'jong'}


def tokens(club):
    return [t for t in norm(club).split() if len(t) >= 3 and t not in STOP]


def seizoen(d):
    y, m = int(d[:4]), int(d[5:7]) if len(d) >= 7 else 1
    return f'{y}-{y + 1}' if m >= 7 else f'{y - 1}-{y}'


def main():
    data = json.load(open(DATA, encoding='utf-8'))
    perdag = collections.defaultdict(list)
    for i, m in enumerate(data['matches']):
        perdag[m['d']].append(m)
    spelers = collections.defaultdict(set)
    for p in data['players']:
        if p.get('n') and p.get('id'): spelers[norm(p['n']).strip()].add(p['id'])
    cat = json.load(open(CAT, encoding='utf-8'))
    bekend = {b.get('na_id') for b in cat['beelden'] if b.get('na_id')}
    nr = max([int(b['id'][1:]) for b in cat['beelden']] + [cat.get('_hoogste_id_ooit', 0)])
    hoofd = {}
    for b in cat['beelden']:
        for k in b.get('koppelingen', []):
            if k['type'] == 'wedstrijd' and k.get('hoofd'): hoofd[k['id']] = (b, k)

    gevonden = {}
    for q in ZOEK:
        for p in range(1, 20):
            r = haal(f'{API}?q={quote(q)}&rows=200&page={p}')
            fs = (r.get('viewResponse') or {}).get('files') or []
            for f in fs: gevonden.setdefault(f.get('filename'), f)
            if len(fs) < 200: break
    print('gevonden (alle zoektermen):', len(gevonden))

    s3 = b_org = b_web = None
    if not DROOG:
        from verwerk_inbox import client, verklein
        from PIL import Image
        import io
        s3 = client(); b_org, b_web = os.environ['R2_BUCKET_ORIGINELEN'], os.environ['R2_BUCKET_WEB']
    stats = collections.Counter()
    for fid, f in sorted(gevonden.items(), key=lambda x: datum((veld(x[1], 'dcterms_date') or [''])[0]) or ''):
        besch = ' '.join(veld(f, 'dc_description'))
        org = '; '.join(veld(f, 'nao_trefwoordOrganisatie'))
        alg = '; '.join(veld(f, 'nao_trefwoordAlgemeen'))
        rechten = '; '.join(veld(f, 'dcterms_rightsHolder'))
        tekst = f'{besch} {org} {alg}'
        d0 = datum((veld(f, 'dcterms_date') or [''])[0]) or ''
        sportclub = '1954-08-01' <= d0 <= '1954-11-30' and re.search(r'\bVenlo\b', besch) and re.search(r'voetbal|profwedstrijd', tekst, re.I)
        if not sportclub and not re.search(r'\bVVV\b|VVV-Venlo', tekst): stats['geen VVV'] += 1; continue
        if not re.search(r'voetbal|elftal|wedstrijd|keeper|doelman|speler|trainer', tekst, re.I): stats['geen voetbal'] += 1; continue
        if re.search(r'toeris|vreemdelingenverkeer|VVV-kantoor|informatiebureau|VVV te (?!Venlo)|deputatie van de VVV', tekst, re.I): stats['toerisme'] += 1; continue
        if not VRIJ.search(rechten): stats['rechten niet vrij'] += 1; continue
        if fid in bekend: stats['al in catalogus'] += 1; continue
        d = datum((veld(f, 'dcterms_date') or [''])[0])
        if not d: stats['geen datum'] += 1; continue
        # wedstrijd: zelfde dag (of een dag eerder/later) en tegenstander in de beschrijving
        wed = None
        if len(d) == 10:
            kand = []
            for delta in (0, -1, 1):
                dd = (date.fromisoformat(d) + timedelta(days=delta)).isoformat()
                for j, m in enumerate(perdag.get(dd, [])):
                    wid = dd if j == 0 else f'{dd}-{j + 1}'
                    if any(t in norm(besch) for t in tokens(m['o'])): kand.append((abs(delta), wid, m))
            if not kand and len(perdag.get(d, [])) == 1 and re.search(r'tegen|wedstrijd|spelmoment|doelpunt', besch, re.I):
                kand = [(0, d, perdag[d][0])]
            if kand: wed = sorted(kand, key=lambda x: x[0])[0]
        pers = []
        for n in veld(f, 'nao_trefwoordPersoon'):
            a, _, v = n.partition(',')
            ids = spelers.get(norm(f'{v.strip()} {a.strip()}').strip()) or set()
            if len(ids) == 1: pers.append(next(iter(ids)))
        soort = 'teamfoto' if re.search(r'elftal|team|groepsportret|selectie', tekst, re.I) and not re.search(r'spelmoment', besch, re.I) else \
                'portret' if re.search(r'portret', tekst, re.I) and not wed else 'wedstrijdfoto'
        koppel = []
        if wed:
            k = {'type': 'wedstrijd', 'id': wed[1]}
            h = hoofd.get(wed[1])
            if h is None or (h[0] is not None and h[0].get('soort') in ('video', 'audio')):
                if h: h[1].pop('hoofd', None)
                k['hoofd'] = True; hoofd[wed[1]] = (None, k)
            koppel.append(k)
        koppel.append({'type': 'seizoen', 'id': (wed[2].get('s') if wed and wed[2].get('s') else seizoen(d))})
        koppel += [{'type': 'persoon', 'id': p} for p in dict.fromkeys(pers)]
        fotograaf = '; '.join(veld(f, 'dcterms_creator'))
        collectie = '; '.join(veld(f, 'nao_titelFotocollectie')) or 'Fotocollectie'
        inv = '/'.join(x for x in ('; '.join(veld(f, 'nao_toegangsnummer')), '; '.join(veld(f, 'nao_inventarisnummer')), '; '.join(veld(f, 'nao_bestanddeelnummer'))) if x)
        nr += 1; bid = f'b{nr:04d}'
        rec = {'id': bid, 'opslag': 'r2', 'bestand': f'web/{bid}.jpg', 'thumb': f'thumb/{bid}.jpg', 'origineel': f'originelen/{bid}.jpg',
               'soort': soort, 'datum': d, 'bijschrift': besch,
               'bron': f'Nationaal Archief, {collectie}' + (f', fotograaf {fotograaf}' if fotograaf else '') + (f' (inv. {inv})' if inv else ''),
               'fotograaf': fotograaf or None, 'toestemming': rechten, 'na_id': fid,
               'na_url': ('; '.join(veld(f, 'edm_isShownAt')) or None), 'toegevoegd': date.today().isoformat(), 'koppelingen': koppel}
        rec = {k: v for k, v in rec.items() if v not in (None, '')}
        stats['nieuw'] += 1; stats['met wedstrijd'] += bool(wed); stats['spelers gekoppeld'] += len(pers)
        print(bid, d, (wed[1] if wed else '-'), soort, besch[:90])
        if DROOG: continue
        iiif = (f.get('deepzoomURI') or '').replace('info.json', '')
        raw = haal(iiif + 'full/max/0/default.jpg', binair=True)
        img = Image.open(io.BytesIO(raw)); img.load()
        web, _ = verklein(img, 2000); thumb, _ = verklein(img, 480)
        rec['sha256'] = hashlib.sha256(raw).hexdigest(); rec['formaat'] = {'breed': img.width, 'hoog': img.height}
        s3.put_object(Bucket=b_org, Key=rec['origineel'], Body=raw, ContentType='image/jpeg')
        for key, body in ((rec['bestand'], web), (rec['thumb'], thumb)):
            s3.put_object(Bucket=b_web, Key=key, Body=body, ContentType='image/jpeg', CacheControl='public, max-age=31536000, immutable')
        cat['beelden'].append(rec); cat['_hoogste_id_ooit'] = nr
        json.dump(cat, open(CAT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(dict(stats))
    if os.environ.get('GITHUB_OUTPUT'):
        open(os.environ['GITHUB_OUTPUT'], 'a').write(f"nieuw={stats['nieuw'] if not DROOG else 0}\n")


if __name__ == '__main__':
    sys.exit(main())
