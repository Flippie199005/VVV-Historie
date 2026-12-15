"""Beelden draaien die scheef of op hun kant staan (draait in GitHub Actions: beelden-draaien.yml).

Zet in pipeline/beelden/catalogus.json bij het beeld `"draai": 90` (graden met de klok mee: 90, 180 of 270).
Dit script maakt dan uit het origineel op R2 een nieuwe webversie en thumbnail, gedraaid, onder een nieuwe
naam (web/<id>-r90.jpg), zodat browsers niet de oude versie uit hun cache blijven tonen. Het origineel zelf
blijft ongewijzigd. Haal je `draai` weg of zet je hem op 0, dan wijst het record weer naar de oude webversie.

Werkt alleen voor beelden met opslag r2; beelden in site/foto/ worden gemeld en overgeslagen.
"""
import io, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
CAT = os.path.join(HERE, 'beelden', 'catalogus.json')
GELDIG = {0, 90, 180, 270}


def doel(b):
    d = int(b.get('draai') or 0)
    if d not in GELDIG: raise ValueError(f"{b['id']}: draai moet 0, 90, 180 of 270 zijn, niet {b.get('draai')}")
    suf = f'-r{d}' if d else ''
    return d, f"web/{b['id']}{suf}.jpg", f"thumb/{b['id']}{suf}.jpg"


def main():
    cat = json.load(open(CAT, encoding='utf-8'))
    werk = []
    for b in cat['beelden']:
        if 'draai' not in b and not re.search(r'-r(90|180|270)\.jpg$', b.get('bestand') or ''): continue
        d, web, thumb = doel(b)
        if b.get('bestand') == web and b.get('thumb') == thumb: continue
        if b.get('opslag') != 'r2':
            print(f"{b['id']}: staat niet op R2 ({b.get('bestand')}), niet gedraaid"); continue
        werk.append((b, d, web, thumb))
    print(f'{len(werk)} beeld(en) te draaien')
    if werk:
        from PIL import Image, ImageOps
        from verwerk_inbox import client, verklein
        s3 = client(); b_org, b_web = os.environ['R2_BUCKET_ORIGINELEN'], os.environ['R2_BUCKET_WEB']
        for b, d, web, thumb in werk:
            if d:
                raw = s3.get_object(Bucket=b_org, Key=b['origineel'])['Body'].read()
                img = ImageOps.exif_transpose(Image.open(io.BytesIO(raw)))
                img = img.rotate(-d, expand=True)          # PIL draait tegen de klok in; -d = met de klok mee
                for key, maxpx in ((web, 2000 if b.get('soort') != 'portret' else 1200), (thumb, 480)):
                    body, _ = verklein(img, maxpx)
                    s3.put_object(Bucket=b_web, Key=key, Body=body, ContentType='image/jpeg',
                                  CacheControl='public, max-age=31536000, immutable')
            b['bestand'], b['thumb'] = web, thumb
            if not d: b.pop('draai', None)
            print(f"{b['id']}: {'gedraaid ' + str(d) + '° met de klok mee' if d else 'terug naar de oorspronkelijke stand'} → {web}")
        json.dump(cat, open(CAT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if os.environ.get('GITHUB_OUTPUT'):
        open(os.environ['GITHUB_OUTPUT'], 'a').write(f'nieuw={len(werk)}\n')


if __name__ == '__main__':
    main()
