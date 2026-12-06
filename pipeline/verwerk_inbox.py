"""Nieuwe beelden uit de inbox verwerken (draait in GitHub Actions, zie .github/workflows/beelden-inbox.yml).

Opslag (Cloudflare R2, S3-compatibel):
  bucket ORIGINELEN (privé):  inbox/<bestand>            <- hier zet Dave nieuwe beelden neer
                              originelen/<id>.<ext>       volwaardige originelen, ongewijzigd
  bucket WEB (publiek):       web/<id>.jpg               max. 2000 px, voor de site
                              web/<id>.mp4               video's: H.264, max. 1280 px (ffmpeg)
                              thumb/<id>.jpg             max. 480 px

Per beeld in inbox/:
  - dubbelcheck op inhoud (sha256); een al bekend beeld wordt alleen uit de inbox gehaald
  - origineel ongewijzigd naar originelen/, web- en thumbversie maken en uploaden
  - record toevoegen aan pipeline/beelden/catalogus.json met status "te_beschrijven"
  - een tekstbestand met dezelfde naam (foto.jpg + foto.txt) geeft de beschrijving: regels
    'Sleutel: waarde' (zie docs/foto-sjabloon.txt) worden velden, overige tekst wordt het bijschrift
  - map.txt in een map geldt voor alle beelden in die map; een eigen foto.txt gaat voor
  - bij een video geeft 'Fragment: 1:23-2:10' het deel dat de site afspeelt (het hele bestand blijft bewaard)
  - een .zip (bijv. een OneDrive-download van een hele map) wordt eerst uitgepakt in inbox/,
    met behoud van de mappenstructuur; daarna verdwijnt de zip
Daarna beschrijft Claude het beeld en legt de koppelingen.

Omgevingsvariabelen: R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY,
                     R2_BUCKET_ORIGINELEN, R2_BUCKET_WEB  (R2_ENDPOINT alleen voor tests)
"""
import hashlib, io, json, os, re, sys, tempfile, zipfile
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
VIDEO_EXT = {'.mp4', '.mov', '.m4v', '.webm', '.avi', '.mkv', '.mpg', '.mpeg', '.wmv'}
WEB_MAX, THUMB_MAX = 2000, 480
VIDEO_MAX = 1280   # webversie van een video: H.264, langste zijde max. 1280 px


def video_verwerk(raw, ext):
    """Video -> (webversie mp4, thumbnail jpg, breed, hoog, duur in s) met ffmpeg."""
    import subprocess, tempfile
    with tempfile.TemporaryDirectory() as t:
        src, web, frame = os.path.join(t, 'in' + ext), os.path.join(t, 'web.mp4'), os.path.join(t, 'frame.jpg')
        open(src, 'wb').write(raw)
        info = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                                          'stream=width,height:format=duration', '-of', 'json', src],
                                         capture_output=True, check=True).stdout)
        w, h = info['streams'][0]['width'], info['streams'][0]['height']
        duur = float(info.get('format', {}).get('duration') or 0)
        schaal = f"scale='if(gt(iw,ih),min({VIDEO_MAX},iw),-2)':'if(gt(iw,ih),-2,min({VIDEO_MAX},ih))'"
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', schaal, '-c:v', 'libx264', '-preset', 'veryfast',
                        '-crf', '24', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', web], check=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(round(min(duur * 0.1, 10), 2)), '-i', src,
                        '-frames:v', '1', frame], check=True)
        thumb, _ = verklein(Image.open(frame), THUMB_MAX)
        return open(web, 'rb').read(), thumb, w, h, round(duur, 1)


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


# ---------- beschrijving uit .txt (docs/foto-sjabloon.txt) ----------
VELDEN = {'soort': 'soort', 'datum': 'datum', 'seizoen': 'seizoen', 'wedstrijd': 'wedstrijd',
          'personen': 'personen', 'spelers': 'personen', 'wie': 'personen', 'club': 'club',
          'bron': 'bron', 'fotograaf': 'fotograaf', 'rechten': 'rechten', 'publiceren': 'publiceren',
          'bijschrift': 'bijschrift', 'omschrijving': 'bijschrift', 'opmerking': 'opmerking', 'plaats': 'plaats',
          'fragment': 'fragment', 'van-tot': 'fragment'}
RIJEN = ('staand', 'zittend', 'gehurkt', 'liggend', 'boven', 'midden', 'onder', 'achter', 'voor', 'v.l.n.r')
SOORT_OK = {'portret', 'teamfoto', 'wedstrijdfoto', 'poster', 'logo', 'krantenknipsel', 'document',
            'programmaboekje', 'stadion', 'video', 'audio', 'overig'}


def lees_txt(tekst):
    """'Sleutel: waarde'-regels -> velden; rijen v.l.n.r. en losse tekst -> bijschrift. # = commentaar."""
    velden, vrij = {}, []
    for regel in tekst.replace('\r', '').split('\n'):
        r = regel.strip()
        if not r or r.startswith('#'): continue
        sleutel, dp, waarde = r.partition(':')
        k = sleutel.strip().lower()
        if dp and k in VELDEN and waarde.strip():
            v = waarde.strip()
            if VELDEN[k] == 'bijschrift': vrij.insert(0, v)
            else: velden[VELDEN[k]] = v
        elif dp and k in VELDEN:
            continue                                  # leeg sjabloonveld
        else:
            vrij.append(r)                            # o.a. 'Staand v.l.n.r.: ...' blijft in het bijschrift
    return velden, '\n'.join(vrij).strip()


def tijd(t):
    """'1:23' / '1:02:03' / '83' -> seconden."""
    d = [float(x) for x in t.strip().split(':')]
    return sum(v * 60 ** i for i, v in enumerate(reversed(d)))


def lees_fragment(t):
    """'1:23-2:10' (of '1:23 tot 2:10', of alleen '1:23' = vanaf) -> {'van': 83, 'tot': 130}."""
    m = re.match(r'^\s*([\d:.]+)\s*(?:-|–|tot)?\s*([\d:.]+)?\s*$', t or '')
    if not m: return None
    fr = {'van': round(tijd(m.group(1)), 1)}
    if m.group(2): fr['tot'] = round(tijd(m.group(2)), 1)
    return fr


def toepassen(rec, velden, bijschrift):
    if velden: rec['aanlevering'] = velden
    if rec.get('soort') == 'video' and velden.get('fragment'):
        fr = lees_fragment(velden['fragment'])
        if fr: rec['fragment'] = fr
    if bijschrift: rec['bijschrift'] = bijschrift
    s = velden.get('soort', '').lower()
    if s in SOORT_OK: rec['soort'] = s


ZIP_SKIP = {'desktop.ini', 'thumbs.db', '.ds_store'}


def pak_zips_uit(s3, b_org):
    """Elke .zip in inbox/ uitpakken naar inbox/ (mappen blijven behouden) en de zip verwijderen.
    Staat alles in de zip onder één bovenmap (zoals bij een OneDrive-download), dan wordt die map
    gebruikt; anders komt de inhoud in een map met de naam van de zip."""
    zips = [o['Key'] for page in s3.get_paginator('list_objects_v2').paginate(Bucket=b_org, Prefix='inbox/')
            for o in page.get('Contents', []) if o['Key'].lower().endswith('.zip')]
    for zk in zips:
        with tempfile.TemporaryDirectory() as t:
            lokaal = os.path.join(t, 'in.zip')
            s3.download_file(b_org, zk, lokaal)
            try:
                zf = zipfile.ZipFile(lokaal)
            except zipfile.BadZipFile:
                print('  kapotte zip, blijft staan:', zk); continue
            leden = [z for z in zf.infolist() if not z.is_dir() and '__MACOSX/' not in z.filename
                     and os.path.basename(z.filename).lower() not in ZIP_SKIP]
            top = {z.filename.split('/')[0] for z in leden}
            basis = os.path.dirname(zk)
            if not (len(top) == 1 and all('/' in z.filename for z in leden)):
                basis = os.path.join(basis, os.path.splitext(os.path.basename(zk))[0])
            for z in leden:
                with zf.open(z) as f, tempfile.TemporaryFile() as buf:
                    while True:
                        blok = f.read(1 << 20)
                        if not blok: break
                        buf.write(blok)
                    buf.seek(0)
                    s3.upload_fileobj(buf, b_org, f'{basis}/{z.filename}')
            zf.close()
            print(f'zip uitgepakt: {zk} -> {len(leden)} bestanden in {basis}/')
            s3.delete_object(Bucket=b_org, Key=zk)


def main():
    s3 = client()
    b_org, b_web = os.environ['R2_BUCKET_ORIGINELEN'], os.environ['R2_BUCKET_WEB']
    pak_zips_uit(s3, b_org)
    cat = json.load(open(CAT, encoding='utf-8'))
    bekend = {b['sha256']: b for b in cat['beelden'] if b.get('sha256')}
    # nooit een ID hergebruiken, ook niet van verwijderde records
    nr = max([int(b['id'][1:]) for b in cat['beelden']] + [cat.get('_hoogste_id_ooit', 0)])

    objs = []
    for page in s3.get_paginator('list_objects_v2').paginate(Bucket=b_org, Prefix='inbox/'):
        objs += [o['Key'] for o in page.get('Contents', [])]
    teksten = {os.path.splitext(k)[0]: k for k in objs if k.lower().endswith('.txt') and os.path.basename(k).lower() != 'map.txt'}
    mappen = {}
    for k in objs:
        if os.path.basename(k).lower() == 'map.txt':
            mappen[os.path.dirname(k)] = lees_txt(s3.get_object(Bucket=b_org, Key=k)['Body'].read().decode('utf-8', 'replace'))
    nieuw, dubbel, overgeslagen = 0, 0, []
    for key in sorted(objs):
        stam, ext = os.path.splitext(key)
        is_video = ext.lower() in VIDEO_EXT
        if ext.lower() not in BEELD_EXT and not is_video:
            if ext.lower() != '.txt': overgeslagen.append(key)
            continue
        raw = s3.get_object(Bucket=b_org, Key=key)['Body'].read()
        sha = hashlib.sha256(raw).hexdigest()
        if sha in bekend:
            # zelfde beeld nog eens aangeleverd: een meegeleverd bijschrift alsnog gebruiken
            if stam in teksten:
                v2, txt = lees_txt(s3.get_object(Bucket=b_org, Key=teksten[stam])['Body'].read().decode('utf-8', 'replace'))
                if v2 and not bekend[sha].get('aanlevering'): bekend[sha]['aanlevering'] = v2
                if txt and not bekend[sha].get('bijschrift'):
                    bekend[sha]['bijschrift'] = txt
                    json.dump(cat, open(CAT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
                s3.delete_object(Bucket=b_org, Key=teksten[stam])
            s3.delete_object(Bucket=b_org, Key=key); dubbel += 1; continue
        if is_video:
            try:
                web, thumb, vb, vh, duur = video_verwerk(raw, ext.lower())
            except Exception as e:  # noqa: BLE001
                overgeslagen.append(f'{key} (video: {e})'); continue
            img = None
        else:
            try:
                img = Image.open(io.BytesIO(raw)); img.load()
            except Exception as e:  # noqa: BLE001
                overgeslagen.append(f'{key} ({e})'); continue
            web, size = verklein(img, WEB_MAX)
            thumb, _ = verklein(img, THUMB_MAX)
        nr += 1; bid = f'b{nr:04d}'
        webkey = f'web/{bid}.mp4' if is_video else f'web/{bid}.jpg'
        s3.put_object(Bucket=b_org, Key=f'originelen/{bid}{ext.lower()}', Body=raw)
        s3.put_object(Bucket=b_web, Key=webkey, Body=web, ContentType='video/mp4' if is_video else 'image/jpeg',
                      CacheControl='public, max-age=31536000, immutable')
        s3.put_object(Bucket=b_web, Key=f'thumb/{bid}.jpg', Body=thumb, ContentType='image/jpeg',
                      CacheControl='public, max-age=31536000, immutable')
        rec = {'id': bid, 'opslag': 'r2', 'bestand': webkey, 'thumb': f'thumb/{bid}.jpg',
               'origineel': f'originelen/{bid}{ext.lower()}', 'soort': 'video' if is_video else 'overig',
               'status': 'te_beschrijven', 'aangeleverd_als': key[len('inbox/'):],   # incl. mappen (seizoen/wedstrijd)
               'toegevoegd': date.today().isoformat(), 'sha256': sha,
               'formaat': {'breed': vb, 'hoog': vh, 'duur_s': duur} if is_video else {'breed': img.width, 'hoog': img.height},
               'koppelingen': []}
        d = exif_datum(img) if img else None
        if d: rec['datum_exif'] = d
        velden, bijschrift = dict(mappen.get(os.path.dirname(key), ({}, ''))[0]), mappen.get(os.path.dirname(key), ({}, ''))[1]
        if stam in teksten:
            v2, b2 = lees_txt(s3.get_object(Bucket=b_org, Key=teksten[stam])['Body'].read().decode('utf-8', 'replace'))
            velden.update(v2); bijschrift = b2 or bijschrift
            s3.delete_object(Bucket=b_org, Key=teksten[stam])
        toepassen(rec, velden, bijschrift)
        cat['beelden'].append(rec); bekend[sha] = rec; nieuw += 1
        cat['_hoogste_id_ooit'] = nr
        s3.delete_object(Bucket=b_org, Key=key)
        # na elk beeld opslaan, zodat een afgebroken run niets kwijtraakt
        json.dump(cat, open(CAT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    # map.txt opruimen als er in die map geen beelden meer in de inbox staan
    for m in mappen:
        rest = [o['Key'] for page in s3.get_paginator('list_objects_v2').paginate(Bucket=b_org, Prefix=m + '/') for o in page.get('Contents', [])
                if os.path.dirname(o['Key']) == m and os.path.splitext(o['Key'])[1].lower() in BEELD_EXT | VIDEO_EXT]
        if not rest: s3.delete_object(Bucket=b_org, Key=m + '/map.txt')
    print(f'nieuw: {nieuw}, dubbel (al bekend): {dubbel}, overgeslagen: {len(overgeslagen)}')
    for o in overgeslagen: print('  overgeslagen:', o)
    if os.environ.get('GITHUB_OUTPUT'):
        open(os.environ['GITHUB_OUTPUT'], 'a').write(f'nieuw={nieuw}\n')


if __name__ == '__main__':
    sys.exit(main())
