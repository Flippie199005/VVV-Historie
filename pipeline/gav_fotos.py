"""Foto's van VVV uit de beeldbank van het Gemeentearchief Venlo ophalen (draait in GitHub Actions,
zie .github/workflows/archieffotos.yml, archief gemeentearchief-venlo; de werkruimte van Claude kan collecties.venlo.nl niet bereiken).

De selectie en beschrijving staan in pipeline/beelden/gemeentearchief.json (samengesteld uit de
beeldbank, zie docs/GEMEENTEARCHIEF.md). Per record:
- haalt het beeld op via de IIIF-server van het archief (grootste publieke formaat)
- maakt web- en thumbversie en zet die op R2 (net als de inbox en het Nationaal Archief)
- zet het record in pipeline/beelden/catalogus.json; is er bij de wedstrijd nog geen hoofdfoto
  (of alleen een video/audio), dan wordt deze foto het hoofdbeeld
- een foto die al in de catalogus staat (gav_id) wordt overgeslagen

Rechten: gebruik toegestaan voor deze niet-commerciële site met bronvermelding (Gemeentearchief Venlo),
besluit Dave 06-12-2026 na overleg met de gemeente.
Omgevingsvariabelen: zie verwerk_inbox.py. GAV_DROOG=1 = niets uploaden of opslaan, alleen testen.
"""
import collections, hashlib, json, os, sys
from datetime import date
from urllib.request import Request, urlopen

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
CAT = os.path.join(HERE, 'beelden', 'catalogus.json')
LIJST = os.path.join(HERE, 'beelden', 'gemeentearchief.json')
IIIF = 'https://collecties.venlo.nl/IIIF/image/2.0/'
DROOG = os.environ.get('GAV_DROOG') == '1'
UA = 'Mozilla/5.0 (VVV-historie; github.com/Flippie199005/VVV-Historie)'


def haal(url):
    with urlopen(Request(url, headers={'User-Agent': UA}), timeout=120) as r:
        return r.read()


def main():
    cat = json.load(open(CAT, encoding='utf-8'))
    lijst = json.load(open(LIJST, encoding='utf-8'))['beelden']
    bekend = {b.get('gav_id') for b in cat['beelden'] if b.get('gav_id')}
    nr = max([int(b['id'][1:]) for b in cat['beelden']] + [cat.get('_hoogste_id_ooit', 0)])
    hoofd = {}
    for b in cat['beelden']:
        for k in b.get('koppelingen', []):
            if k['type'] == 'wedstrijd' and k.get('hoofd'): hoofd[k['id']] = (b, k)
    s3 = None
    if not DROOG:
        from verwerk_inbox import client, verklein
        from PIL import Image
        import io
        s3 = client(); b_org, b_web = os.environ['R2_BUCKET_ORIGINELEN'], os.environ['R2_BUCKET_WEB']
    stats = collections.Counter()
    for g in lijst:
        if g['gav_id'] in bekend: stats['al in catalogus'] += 1; continue
        try:
            raw = haal(f"{IIIF}{g['media']}/full/full/0/default.jpg")
        except Exception as e:
            print('MISLUKT', g['gav_id'], e); stats['mislukt'] += 1
            if DROOG or stats['mislukt'] >= 5 and not stats['nieuw']: break
            continue
        if raw[:2] != b'\xff\xd8':
            print('GEEN JPEG', g['gav_id'], raw[:120]); stats['mislukt'] += 1
            if stats['mislukt'] >= 5 and not stats['nieuw']: break
            continue
        if DROOG:
            print('ok', g['gav_id'], len(raw), 'bytes'); stats['test ok'] += 1
            if stats['test ok'] >= 3: break
            continue
        koppel = [dict(k) for k in g.get('koppelingen', [])]
        for k in koppel:
            if k['type'] != 'wedstrijd': continue
            h = hoofd.get(k['id'])
            if h is None or (h[0] is not None and h[0].get('soort') in ('video', 'audio')):
                if h: h[1].pop('hoofd', None)
                k['hoofd'] = True; hoofd[k['id']] = (None, k)
        nr += 1; bid = f'b{nr:04d}'
        img = Image.open(io.BytesIO(raw)); img.load()
        web, _ = verklein(img, 2000); thumb, _ = verklein(img, 480)
        rec = {'id': bid, 'opslag': 'r2', 'bestand': f'web/{bid}.jpg', 'thumb': f'thumb/{bid}.jpg', 'origineel': f'originelen/{bid}.jpg',
               'soort': g['soort'], 'datum': g.get('datum'), 'bijschrift': g['bijschrift'],
               'bron': g['bron'], 'fotograaf': g.get('fotograaf'),
               'toestemming': 'Gemeentearchief Venlo – niet-commercieel gebruik met bronvermelding',
               'gav_id': g['gav_id'], 'gav_url': f"https://collecties.venlo.nl/detail.php?id={g['gav_id']}",
               'sha256': hashlib.sha256(raw).hexdigest(), 'formaat': {'breed': img.width, 'hoog': img.height},
               'toegevoegd': date.today().isoformat(), 'koppelingen': koppel}
        rec = {k: v for k, v in rec.items() if v not in (None, '')}
        s3.put_object(Bucket=b_org, Key=rec['origineel'], Body=raw, ContentType='image/jpeg')
        for key, body in ((rec['bestand'], web), (rec['thumb'], thumb)):
            s3.put_object(Bucket=b_web, Key=key, Body=body, ContentType='image/jpeg', CacheControl='public, max-age=31536000, immutable')
        cat['beelden'].append(rec); cat['_hoogste_id_ooit'] = nr; stats['nieuw'] += 1
        print(bid, g['gav_id'], g.get('datum'), g['bijschrift'][:80])
        json.dump(cat, open(CAT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(dict(stats))
    if os.environ.get('GITHUB_OUTPUT'):
        open(os.environ['GITHUB_OUTPUT'], 'a').write(f"nieuw={stats['nieuw']}\n")
    return 1 if stats['mislukt'] and not stats['nieuw'] and not stats['test ok'] else 0


if __name__ == '__main__':
    sys.exit(main())
