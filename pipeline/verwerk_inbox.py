"""Nieuwe beelden uit de inbox verwerken (draait in GitHub Actions, zie .github/workflows/beelden-inbox.yml).

Opslag (Cloudflare R2, S3-compatibel):
  bucket ORIGINELEN (privé):  inbox/<bestand>            <- hier zet Dave nieuwe beelden neer
                              originelen/<id>.<ext>       volwaardige originelen, ongewijzigd
  bucket WEB (publiek):       web/<id>.jpg               max. 2000 px, voor de site
                              thumb/<id>.jpg             max. 480 px

Per beeld in inbox/:
  - dubbelcheck op inhoud (sha256); een al bekend beeld wordt alleen uit de inbox gehaald
  - origineel ongewijzigd naar originelen/, web- en thumbversie maken en uploaden
  - record toevoegen aan pipeline/beelden/catalogus.json met status "te_beschrijven"
  - een tekstbestand met dezelfde naam (foto.jpg + foto.txt) wordt het bijschrift
Daarna beschrijft Claude het beeld en legt de koppelingen.

Omgevingsvariabelen: R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY,
                     R2_BUCKET_ORIGINELEN, R2_BUCKET_WEB  (R2_ENDPOINT alleen voor tests)
"""
import hashlib, io, json, os, re, sys
from datetime import date

import boto3
from PIL import Image, ImageOps, ExifTags
try:  # iPhone-foto's (HEIC)
    import pillow_heif; pillow_heif.register_heif_opener()
except ImportError:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
CAT = os.path.join(HERE, 'beelden', 'catalogus.json')
BEELD_EXT = {'.jpg', '.jpeg', '.png', '.tif', '.tiff', '.webp', '.heic', '.bmp', '.gif'}
WEB_MAX, THUMB_MAX = 2000, 480


def client():
    endpoint = os.environ.get('R2_ENDPOINT') or f"https://{os.environ['R2_ACCOUNT_ID']}.r2.cloudflarestorage.com"
    return boto3.client('s3', endpoint_url=endpoint, region_name='auto',
                        aws_access_key_id=os.environ['R2_ACCESS_KEY_ID'],
                        aws_secret_access_key=os.environ['R2_SECRET_ACCESS_KEY'])


def exif_datum(img):
    try:
        ex = img.getexif()
        tags = {ExifTags.TAGS.get(k, k): v for k, v in ex.items()}
        sub = ex.get_ifd(0x8769) if hasattr(ex, 'get_ifd') else {}
        tags.update({ExifTags.TAGS.get(k, k): v for k, v in sub.items()})
        d = tags.get('DateTimeOriginal') or tags.get('DateTime')
        if d and re.match(r'\d{4}:\d{2}:\d{2}', d):
            return d[:10].replace(':', '-')
    except Exception:  # noqa: BLE001
        pass
    return None


def verklein(img, maxpx):
    im = ImageOps.exif_transpose(img)
    if im.mode not in ('RGB', 'L'):
        im = im.convert('RGB')
    im.thumbnail((maxpx, maxpx), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, 'JPEG', quality=82, optimize=True, progressive=True)
    return buf.getvalue(), im.size


def main():
    s3 = client()
    b_org, b_web = os.environ['R2_BUCKET_ORIGINELEN'], os.environ['R2_BUCKET_WEB']
    cat = json.load(open(CAT, encoding='utf-8'))
    bekend = {b['sha256']: b for b in cat['beelden'] if b.get('sha256')}
    # nooit een ID hergebruiken, ook niet van verwijderde records
    nr = max([int(b['id'][1:]) for b in cat['beelden']] + [cat.get('_hoogste_id_ooit', 0)])

    objs = []
    for page in s3.get_paginator('list_objects_v2').paginate(Bucket=b_org, Prefix='inbox/'):
        objs += [o['Key'] for o in page.get('Contents', [])]
    teksten = {os.path.splitext(k)[0]: k for k in objs if k.lower().endswith('.txt')}
    nieuw, dubbel, overgeslagen = 0, 0, []
    for key in sorted(objs):
        stam, ext = os.path.splitext(key)
        if ext.lower() not in BEELD_EXT:
            if ext.lower() != '.txt': overgeslagen.append(key)
            continue
        raw = s3.get_object(Bucket=b_org, Key=key)['Body'].read()
        sha = hashlib.sha256(raw).hexdigest()
        if sha in bekend:
            # zelfde beeld nog eens aangeleverd: een meegeleverd bijschrift alsnog gebruiken
            if stam in teksten:
                txt = s3.get_object(Bucket=b_org, Key=teksten[stam])['Body'].read().decode('utf-8', 'replace').strip()
                if txt and not bekend[sha].get('bijschrift'):
                    bekend[sha]['bijschrift'] = txt
                    json.dump(cat, open(CAT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
                s3.delete_object(Bucket=b_org, Key=teksten[stam])
            s3.delete_object(Bucket=b_org, Key=key); dubbel += 1; continue
        try:
            img = Image.open(io.BytesIO(raw)); img.load()
        except Exception as e:  # noqa: BLE001
            overgeslagen.append(f'{key} ({e})'); continue
        nr += 1; bid = f'b{nr:04d}'
        web, size = verklein(img, WEB_MAX)
        thumb, _ = verklein(img, THUMB_MAX)
        s3.put_object(Bucket=b_org, Key=f'originelen/{bid}{ext.lower()}', Body=raw)
        s3.put_object(Bucket=b_web, Key=f'web/{bid}.jpg', Body=web, ContentType='image/jpeg',
                      CacheControl='public, max-age=31536000, immutable')
        s3.put_object(Bucket=b_web, Key=f'thumb/{bid}.jpg', Body=thumb, ContentType='image/jpeg',
                      CacheControl='public, max-age=31536000, immutable')
        rec = {'id': bid, 'opslag': 'r2', 'bestand': f'web/{bid}.jpg', 'thumb': f'thumb/{bid}.jpg',
               'origineel': f'originelen/{bid}{ext.lower()}', 'soort': 'overig',
               'status': 'te_beschrijven', 'aangeleverd_als': key[len('inbox/'):],   # incl. mappen (seizoen/wedstrijd)
               'toegevoegd': date.today().isoformat(), 'sha256': sha,
               'formaat': {'breed': img.width, 'hoog': img.height}, 'koppelingen': []}
        d = exif_datum(img)
        if d: rec['datum_exif'] = d
        if stam in teksten:
            rec['bijschrift'] = s3.get_object(Bucket=b_org, Key=teksten[stam])['Body'].read().decode('utf-8', 'replace').strip()
            s3.delete_object(Bucket=b_org, Key=teksten[stam])
        cat['beelden'].append(rec); bekend[sha] = rec; nieuw += 1
        cat['_hoogste_id_ooit'] = nr
        s3.delete_object(Bucket=b_org, Key=key)
        # na elk beeld opslaan, zodat een afgebroken run niets kwijtraakt
        json.dump(cat, open(CAT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'nieuw: {nieuw}, dubbel (al bekend): {dubbel}, overgeslagen: {len(overgeslagen)}')
    for o in overgeslagen: print('  overgeslagen:', o)
    if os.environ.get('GITHUB_OUTPUT'):
        open(os.environ['GITHUB_OUTPUT'], 'a').write(f'nieuw={nieuw}\n')


if __name__ == '__main__':
    sys.exit(main())
