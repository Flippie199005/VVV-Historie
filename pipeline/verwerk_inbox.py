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
  - video: alleen FRAGMENTEN worden opgeslagen, nooit een hele video (besluit Dave 11-12-2026).
    'Fragment: 1:23-2:10' (meerdere: '1:23-2:10; 5:00-5:40') knipt elk fragment los; origineel en webversie
    bevatten alleen dat stuk. Een video zonder Fragment-regel blijft in de inbox staan en wordt gemeld.
    Uitzondering (besluit Dave 23-12-2026): staat de bestandsnaam in beelden/videos_aanlevering.json, dan gaat de
    video heel en ongewijzigd naar web/<id>.mp4, met de beschrijving en koppelingen uit dat bestand.
  - machinevelden in het .txt-bestand (bijv. uit scripts/delpher_inbox_pakket.py): 'Koppelingen:
    wedstrijd:1937-04-18; seizoen:1936-1937; persoon:faas-wilkes', 'Bron:', 'Bron-url:', 'Datum:',
    'Rechten:', 'Delpher-id:' en 'Status:' worden direct in het record gezet. Alleen als elke koppeling
    bestaat; anders blijft het record 'te_beschrijven'. 'Status: gecontroleerd' (alleen foto's met bron,
    rechten, bijschrift en koppelingen, vooraf door Claude gemaakt) publiceert meteen; 'Status:
    wacht_op_rechten' bewaart zonder te publiceren. Zonder Status-regel blijft het 'te_beschrijven'.
  - 'Vervangt: b0057' in het .txt: het beeld vervangt het bestand van dat bestaande record (bijv. een betere scan
    van dezelfde poster). ID, beschrijving en koppelingen blijven; origineel, web- en thumbversie worden nieuw
    (op R2), het oude bestand staat in `vervangen`. Andere velden uit het .txt worden dan niet gebruikt, behalve
    een Fotograaf als het record er nog geen heeft.
  - een .zip (bijv. een OneDrive-download van een hele map) wordt eerst uitgepakt in inbox/,
    met behoud van de mappenstructuur; daarna verdwijnt de zip
Daarna beschrijft Claude het beeld en legt de koppelingen.

Omgevingsvariabelen: R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY,
                     R2_BUCKET_ORIGINELEN, R2_BUCKET_WEB  (R2_ENDPOINT alleen voor tests)
"""
import hashlib, io, json, os, re, sys, tempfile, unicodedata, zipfile
from datetime import date

import boto3
from PIL import Image, ImageOps, ExifTags
try:  # iPhone-foto's (HEIC)
    import pillow_heif; pillow_heif.register_heif_opener()
except ImportError:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
CAT = os.path.join(HERE, 'beelden', 'catalogus.json')
VIDEOS = os.path.join(HERE, 'beelden', 'videos_aanlevering.json')   # vooraf beschreven video's, die heel op de site mogen
BEELD_EXT = {'.jpg', '.jpeg', '.png', '.tif', '.tiff', '.webp', '.heic', '.bmp', '.gif'}
VIDEO_EXT = {'.mp4', '.mov', '.m4v', '.webm', '.avi', '.mkv', '.mpg', '.mpeg', '.wmv'}
WEB_MAX, THUMB_MAX = 2000, 480
VIDEO_MAX = 1280   # webversie van een video: H.264, langste zijde max. 1280 px


def video_fragment(raw, ext, van, tot):
    """Eén fragment uit een video -> (origineel-fragment, webversie mp4, thumbnail jpg, breed, hoog, duur in s).
    Het origineel-fragment is een kopie zonder hercodering (begint op het keyframe vlak vóór 'van');
    de webversie is precies van 'van' tot 'tot', H.264, max. 1280 px. De rest van de video wordt niet bewaard."""
    import subprocess, tempfile
    with tempfile.TemporaryDirectory() as t:
        src, org, web, frame = (os.path.join(t, n) for n in ('in' + ext, 'org' + ext, 'web.mp4', 'frame.jpg'))
        open(src, 'wb').write(raw)
        info = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                                          'stream=width,height:format=duration', '-of', 'json', src],
                                         capture_output=True, check=True).stdout)
        w, h = info['streams'][0]['width'], info['streams'][0]['height']
        totaal = float(info.get('format', {}).get('duration') or 0)
        if totaal and van >= totaal: raise ValueError(f'fragment begint na het einde ({totaal:.0f} s)')
        tot = min(tot, totaal) if totaal else tot
        rng = ['-ss', f'{van:.2f}', '-to', f'{tot:.2f}']
        subprocess.run(['ffmpeg', '-v', 'error', '-y', *rng, '-i', src, '-map', '0', '-c', 'copy', org], check=True)
        schaal = f"scale='if(gt(iw,ih),min({VIDEO_MAX},iw),-2)':'if(gt(iw,ih),-2,min({VIDEO_MAX},ih))'"
        subprocess.run(['ffmpeg', '-v', 'error', '-y', *rng, '-i', src, '-vf', schaal, '-c:v', 'libx264', '-preset', 'veryfast',
                        '-crf', '24', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', web], check=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{van + min((tot - van) * 0.1, 5):.2f}', '-i', src,
                        '-frames:v', '1', frame], check=True)
        thumb, _ = verklein(Image.open(frame), THUMB_MAX)
        return open(org, 'rb').read(), open(web, 'rb').read(), thumb, w, h, round(tot - van, 1)


def video_heel(pad):
    """Een kant-en-klare webvideo (H.264, max. 1440 px breed) -> (thumbnail jpg, breed, hoog, duur in s).
    Wordt niet opnieuw samengeperst: dat kost alleen kwaliteit. Niet geschikt: ValueError."""
    import subprocess
    info = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                                      'stream=codec_name,pix_fmt,width,height:format=duration', '-of', 'json', pad],
                                     capture_output=True, check=True).stdout)
    v, duur = info['streams'][0], float(info['format']['duration'])
    if v['codec_name'] != 'h264' or v['pix_fmt'] != 'yuv420p' or v['width'] > 1440:
        raise ValueError(f"geen webvideo: {v['codec_name']} {v['pix_fmt']} {v['width']} px breed")
    with tempfile.TemporaryDirectory() as t:
        frame = os.path.join(t, 'frame.jpg')
        # het meest kenmerkende beeld uit een stukje vanaf 20% (geen zwart of titelbeeld)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{duur * 0.2:.2f}', '-t', '12', '-i', pad,
                        '-vf', 'thumbnail=300', '-frames:v', '1', frame], check=True)
        thumb, _ = verklein(Image.open(frame), THUMB_MAX)
    return thumb, v['width'], v['height'], round(duur, 1)


def hele_videos():
    """{bestandsnaam: beschrijving} uit beelden/videos_aanlevering.json (namen in vaste Unicode-vorm)."""
    if not os.path.exists(VIDEOS): return {}
    lijst = json.load(open(VIDEOS, encoding='utf-8'))['videos']
    return {unicodedata.normalize('NFC', v['bestandsnaam']): {k: w for k, w in v.items() if k != 'bestandsnaam'} for v in lijst}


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
          'fragment': 'fragment', 'van-tot': 'fragment', 'fragmenten': 'fragment',
          'koppelingen': 'koppelingen', 'bron-url': 'bron-url', 'status': 'status', 'delpher-id': 'delpher-id',
          'vervangt': 'vervangt'}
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


def lees_fragmenten(t):
    """'1:23-2:10; 5:00-5:40' -> [{'van','tot'}, ...]; alleen fragmenten met begin én einde (tot > van)."""
    uit = []
    for deel in re.split(r'[;,]', t or ''):
        fr = lees_fragment(deel)
        if fr and fr.get('tot') and fr['tot'] > fr['van']: uit.append(fr)
    return uit


_GELDIG = None
def geldige_ids():
    """Bestaande personen, wedstrijden, seizoenen en clubs (zelfde regels als build_beelden.py)."""
    global _GELDIG
    if _GELDIG is None:
        sys.path.insert(0, HERE)
        from build_beelden import wedstrijd_ids
        d = json.load(open(os.path.join(HERE, '..', 'site', 'data.json'), encoding='utf-8'))
        _GELDIG = {'persoon': {p['id'] for p in d['players']} | {s['id'] for s in d['staff']},
                   'wedstrijd': set(wedstrijd_ids(d['matches'])),
                   'seizoen': set(d['levels']) | set(d['squads']['s']) | set(d['tables']),
                   'club': set(d['clubs']) | {m['o'] for m in d['matches']} | {'VVV-Venlo'}}
    return _GELDIG


def lees_koppelingen(t):
    """'wedstrijd:1937-04-18; seizoen:1936-1937; persoon:faas-wilkes (staand, 2e van links)' -> (koppelingen, onbekend).
    Een positie tussen haakjes achter een persoon komt in de koppeling als `positie`."""
    kop, mis = [], []
    for deel in (t or '').split(';'):
        typ, _, i = deel.strip().partition(':')
        typ, i = typ.strip().lower(), i.strip()
        if not typ or not i: continue
        pos = re.match(r'^(.*?)\s*\((.+)\)$', i)
        if pos: i = pos.group(1).strip()
        if i in geldige_ids().get(typ, ()):
            k = {'type': typ, 'id': i}
            if pos and typ == 'persoon': k['positie'] = pos.group(2).strip()
            kop.append(k)
        else: mis.append(f'{typ}:{i}')
    return kop, mis


def toepassen(rec, velden, bijschrift):
    if velden: rec['aanlevering'] = velden
    if bijschrift: rec['bijschrift'] = bijschrift
    s = velden.get('soort', '').lower()
    if s in SOORT_OK and rec.get('soort') != 'video': rec['soort'] = s
    # machinevelden: direct in het record (de inbox publiceert nooit zelf, zie status)
    if re.fullmatch(r'\d{4}(-\d{2}(-\d{2})?)?', velden.get('datum', '')): rec['datum'] = velden['datum']
    for veld, doel in (('bron', 'bron'), ('bron-url', 'bron_url'), ('rechten', 'toestemming'), ('delpher-id', 'delpher_id'),
                      ('fotograaf', 'fotograaf')):
        if velden.get(veld): rec[doel] = velden[veld]
    if velden.get('koppelingen'):
        kop, mis = lees_koppelingen(velden['koppelingen'])
        rec['koppelingen'] = kop
        if mis: rec.setdefault('aanlevering', {})['_onbekende_koppelingen'] = mis
        elif kop and rec.get('bron') and velden.get('status') == 'wacht_op_rechten':
            rec['status'] = 'wacht_op_rechten'   # beschreven, maar nog niet publiceren
        elif kop and rec.get('bron') and rec.get('toestemming') and rec.get('bijschrift') \
                and velden.get('status') == 'gecontroleerd' and rec.get('soort') != 'video':
            rec.pop('status', None)              # vooraf door Claude beschreven en gecontroleerd (bijv. Delpher-pakket)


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
    delpher = {b['delpher_id'] for b in cat['beelden'] if b.get('delpher_id')}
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
    nieuw, dubbel, overgeslagen, vervangen = 0, 0, [], 0
    per_id = {b['id']: b for b in cat['beelden']}
    heel = hele_videos()
    def opslaan():
        json.dump(cat, open(CAT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

    for key in sorted(objs):
        stam, ext = os.path.splitext(key)
        is_video = ext.lower() in VIDEO_EXT
        if ext.lower() not in BEELD_EXT and not is_video:
            if ext.lower() != '.txt': overgeslagen.append(key)
            continue
        # beschrijving: map.txt van de map, daarboven een eigen .txt
        velden, bijschrift = dict(mappen.get(os.path.dirname(key), ({}, ''))[0]), mappen.get(os.path.dirname(key), ({}, ''))[1]
        if stam in teksten:
            v2, b2 = lees_txt(s3.get_object(Bucket=b_org, Key=teksten[stam])['Body'].read().decode('utf-8', 'replace'))
            velden.update(v2); bijschrift = b2 or bijschrift
        vooraf = heel.get(unicodedata.normalize('NFC', os.path.basename(key))) if is_video else None
        if vooraf:
            # vooraf beschreven video: heel en ongewijzigd naar web/ (geen kopie in originelen/: het origineel is hetzelfde bestand)
            with tempfile.TemporaryDirectory() as t:
                lokaal = os.path.join(t, 'video' + ext.lower())
                s3.download_file(b_org, key, lokaal)
                h = hashlib.sha256()
                with open(lokaal, 'rb') as f:
                    for blok in iter(lambda: f.read(1 << 22), b''): h.update(blok)
                sha = h.hexdigest()
                if sha in bekend:
                    s3.delete_object(Bucket=b_org, Key=key); dubbel += 1; continue
                try:
                    thumb, vb, vh, duur = video_heel(lokaal)
                except Exception as e:  # noqa: BLE001
                    overgeslagen.append(f'{key} ({e})'); continue
                nr += 1; bid = f'b{nr:04d}'
                s3.upload_file(lokaal, b_web, f'web/{bid}.mp4', ExtraArgs={
                    'ContentType': 'video/mp4', 'CacheControl': 'public, max-age=31536000, immutable'})
            s3.put_object(Bucket=b_web, Key=f'thumb/{bid}.jpg', Body=thumb, ContentType='image/jpeg',
                          CacheControl='public, max-age=31536000, immutable')
            rec = {'id': bid, 'opslag': 'r2', 'bestand': f'web/{bid}.mp4', 'thumb': f'thumb/{bid}.jpg', 'soort': 'video',
                   'aangeleverd_als': key[len('inbox/'):], 'toegevoegd': date.today().isoformat(), 'sha256': sha,
                   'formaat': {'breed': vb, 'hoog': vh, 'duur_s': duur}, **vooraf}
            cat['beelden'].append(rec); bekend[sha] = rec; nieuw += 1; cat['_hoogste_id_ooit'] = nr
            s3.delete_object(Bucket=b_org, Key=key); opslaan()
            print(f'  heel  {bid}  {os.path.basename(key)}', flush=True); continue
        raw = s3.get_object(Bucket=b_org, Key=key)['Body'].read()
        sha_bestand = hashlib.sha256(raw).hexdigest()

        if is_video:
            # alleen fragmenten opslaan, nooit de hele video (besluit Dave 11-12-2026)
            frs = lees_fragmenten(velden.get('fragment', ''))
            if not frs:
                overgeslagen.append(f"{key} (video zonder 'Fragment: van-tot' in een .txt: niet opgeslagen, blijft in de inbox)")
                continue
            for fr in frs:
                sha = hashlib.sha256(f"{sha_bestand}:{fr['van']}-{fr['tot']}".encode()).hexdigest()
                if sha in bekend: dubbel += 1; continue
                try:
                    org, web, thumb, vb, vh, duur = video_fragment(raw, ext.lower(), fr['van'], fr['tot'])
                except Exception as e:  # noqa: BLE001
                    overgeslagen.append(f'{key} (fragment {fr}: {e})'); continue
                nr += 1; bid = f'b{nr:04d}'
                s3.put_object(Bucket=b_org, Key=f'originelen/{bid}{ext.lower()}', Body=org)
                s3.put_object(Bucket=b_web, Key=f'web/{bid}.mp4', Body=web, ContentType='video/mp4',
                              CacheControl='public, max-age=31536000, immutable')
                s3.put_object(Bucket=b_web, Key=f'thumb/{bid}.jpg', Body=thumb, ContentType='image/jpeg',
                              CacheControl='public, max-age=31536000, immutable')
                rec = {'id': bid, 'opslag': 'r2', 'bestand': f'web/{bid}.mp4', 'thumb': f'thumb/{bid}.jpg',
                       'origineel': f'originelen/{bid}{ext.lower()}', 'soort': 'video',
                       'status': 'te_beschrijven', 'aangeleverd_als': key[len('inbox/'):],
                       'fragment_uit': {'van': fr['van'], 'tot': fr['tot']},   # plek in de aangeleverde video
                       'toegevoegd': date.today().isoformat(), 'sha256': sha,
                       'formaat': {'breed': vb, 'hoog': vh, 'duur_s': duur}, 'koppelingen': []}
                toepassen(rec, velden, bijschrift)
                cat['beelden'].append(rec); bekend[sha] = rec; nieuw += 1
                cat['_hoogste_id_ooit'] = nr; opslaan()
            if stam in teksten: s3.delete_object(Bucket=b_org, Key=teksten[stam])
            s3.delete_object(Bucket=b_org, Key=key)
            continue

        sha = sha_bestand
        if velden.get('delpher-id') in delpher and sha not in bekend:
            # zelfde Delpher-foto al in de beeldbank (andere scan): niet nog eens opslaan
            overgeslagen.append(f"{key} (Delpher {velden['delpher-id']} staat al in de catalogus)")
            if stam in teksten: s3.delete_object(Bucket=b_org, Key=teksten[stam])
            s3.delete_object(Bucket=b_org, Key=key); continue
        if sha in bekend:
            # zelfde beeld nog eens aangeleverd: een meegeleverd bijschrift alsnog gebruiken
            if stam in teksten:
                if velden and not bekend[sha].get('aanlevering'): bekend[sha]['aanlevering'] = velden
                if bijschrift and not bekend[sha].get('bijschrift'): bekend[sha]['bijschrift'] = bijschrift
                opslaan()
                s3.delete_object(Bucket=b_org, Key=teksten[stam])
            s3.delete_object(Bucket=b_org, Key=key); dubbel += 1; continue
        try:
            img = Image.open(io.BytesIO(raw)); img.load()
        except Exception as e:  # noqa: BLE001
            overgeslagen.append(f'{key} ({e})'); continue
        web, size = verklein(img, WEB_MAX)
        thumb, _ = verklein(img, THUMB_MAX)
        doel = per_id.get(velden.get('vervangt', '').strip())
        if velden.get('vervangt'):
            # betere versie van een bestaand beeld: zelfde ID en koppelingen, nieuw bestand (docs/BEELDBANK-R2.md)
            if not doel or doel.get('soort') in ('video', 'audio') or not doel.get('bestand'):
                overgeslagen.append(f"{key} (Vervangt: {velden['vervangt']} bestaat niet of is geen beeld)"); continue
            bid = doel['id']
            n = len(doel.get('vervangen', [])) + 1
            sfx = f'-v{n + 1}' if doel.get('opslag') == 'r2' else ''   # nieuwe sleutel: oude versie staat 'immutable' in caches
            s3.put_object(Bucket=b_org, Key=f'originelen/{bid}{sfx}{ext.lower()}', Body=raw)
            s3.put_object(Bucket=b_web, Key=f'web/{bid}{sfx}.jpg', Body=web, ContentType='image/jpeg',
                          CacheControl='public, max-age=31536000, immutable')
            s3.put_object(Bucket=b_web, Key=f'thumb/{bid}{sfx}.jpg', Body=thumb, ContentType='image/jpeg',
                          CacheControl='public, max-age=31536000, immutable')
            doel.setdefault('vervangen', []).append({k: v for k, v in (
                ('datum', date.today().isoformat()), ('bestand', doel.get('bestand')), ('thumb', doel.get('thumb')),
                ('opslag', doel.get('opslag')), ('origineel', doel.get('origineel')), ('sha256', doel.get('sha256'))) if v})
            doel.update({'opslag': 'r2', 'bestand': f'web/{bid}{sfx}.jpg', 'thumb': f'thumb/{bid}{sfx}.jpg',
                         'origineel': f'originelen/{bid}{sfx}{ext.lower()}', 'sha256': sha,
                         'aangeleverd_als': key[len('inbox/'):], 'formaat': {'breed': img.width, 'hoog': img.height}})
            if velden.get('fotograaf') and not doel.get('fotograaf'): doel['fotograaf'] = velden['fotograaf']
            bekend[sha] = doel; vervangen += 1
            if stam in teksten: s3.delete_object(Bucket=b_org, Key=teksten[stam])
            s3.delete_object(Bucket=b_org, Key=key)
            opslaan(); continue
        nr += 1; bid = f'b{nr:04d}'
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
        toepassen(rec, velden, bijschrift)
        if stam in teksten: s3.delete_object(Bucket=b_org, Key=teksten[stam])
        cat['beelden'].append(rec); bekend[sha] = rec; nieuw += 1
        if rec.get('delpher_id'): delpher.add(rec['delpher_id'])
        cat['_hoogste_id_ooit'] = nr
        s3.delete_object(Bucket=b_org, Key=key)
        opslaan()   # na elk beeld opslaan, zodat een afgebroken run niets kwijtraakt
    # map.txt opruimen als er in die map geen beelden meer in de inbox staan
    for m in mappen:
        rest = [o['Key'] for page in s3.get_paginator('list_objects_v2').paginate(Bucket=b_org, Prefix=m + '/') for o in page.get('Contents', [])
                if os.path.dirname(o['Key']) == m and os.path.splitext(o['Key'])[1].lower() in BEELD_EXT | VIDEO_EXT]
        if not rest: s3.delete_object(Bucket=b_org, Key=m + '/map.txt')
    print(f'nieuw: {nieuw}, vervangen: {vervangen}, dubbel (al bekend): {dubbel}, overgeslagen: {len(overgeslagen)}')
    for o in overgeslagen: print('  overgeslagen:', o)
    if os.environ.get('GITHUB_OUTPUT'):
        open(os.environ['GITHUB_OUTPUT'], 'a').write(f'nieuw={nieuw + vervangen}\n')   # >0 = catalogus opslaan


if __name__ == '__main__':
    sys.exit(main())
