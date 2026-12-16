"""Beelden draaien en uitsnijden (draait in GitHub Actions: beelden-draaien.yml).

Zet in pipeline/beelden/catalogus.json bij het beeld `"draai": 90` (graden met de klok mee: 90, 180 of 270)
en/of `"uitsnede": {"x": 0.1, "y": 0.05, "b": 0.8, "h": 0.9}` (fracties van het beeld NA het draaien: linkerbovenhoek
x,y en breedte b, hoogte h; alles tussen 0 en 1).
Dit script maakt dan uit het origineel op R2 een nieuwe webversie en thumbnail, gedraaid en uitgesneden, onder een
nieuwe naam (web/<id>-r90-u1a2b3c4d.jpg), zodat browsers niet de oude versie uit hun cache blijven tonen. Het origineel
zelf blijft ongewijzigd. Haal je `draai` en `uitsnede` weg (of zet je `draai` op 0), dan wijst het record weer naar de
oude webversie. `formaat.breed/hoog` krijgt de afmetingen van de nieuwe webversie.

Werkt alleen voor beelden met opslag r2; beelden in site/foto/ worden gemeld en overgeslagen.
"""
import hashlib, io, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
CAT = os.path.join(HERE, 'beelden', 'catalogus.json')
GELDIG = {0, 90, 180, 270}


def uitsnede(b):
    """Gecontroleerde uitsnede {x, y, b, h} (fracties) of None."""
    u = b.get('uitsnede')
    if not u: return None
    try: x, y, w, h = (float(u[k]) for k in ('x', 'y', 'b', 'h'))
    except (KeyError, TypeError, ValueError): raise ValueError(f"{b['id']}: uitsnede moet x, y, b en h (getallen) hebben")
    if not (0 <= x < 1 and 0 <= y < 1 and w >= 0.02 and h >= 0.02 and x + w <= 1.0001 and y + h <= 1.0001):
        raise ValueError(f"{b['id']}: uitsnede x={x} y={y} b={w} h={h} ligt niet binnen het beeld (fracties, b en h minstens 0,02)")
    return {'x': x, 'y': y, 'b': w, 'h': h}


def doel(b):
    d = int(b.get('draai') or 0)
    if d not in GELDIG: raise ValueError(f"{b['id']}: draai moet 0, 90, 180 of 270 zijn, niet {b.get('draai')}")
    u = uitsnede(b)
    suf = (f'-r{d}' if d else '') + (('-u' + hashlib.sha1(json.dumps(u, sort_keys=True).encode()).hexdigest()[:8]) if u else '')
    return d, u, f"web/{b['id']}{suf}.jpg", f"thumb/{b['id']}{suf}.jpg"


def bewerk(img, d, u):
    """Eerst draaien (met de klok mee), dan uitsnijden op fracties van het gedraaide beeld."""
    if d: img = img.rotate(-d, expand=True)          # PIL draait tegen de klok in; -d = met de klok mee
    if u:
        W, H = img.size
        img = img.crop((round(u['x'] * W), round(u['y'] * H), min(W, round((u['x'] + u['b']) * W)), min(H, round((u['y'] + u['h']) * H))))
    return img


def main():
    cat = json.load(open(CAT, encoding='utf-8'))
    werk = []
    for b in cat['beelden']:
        if 'draai' not in b and 'uitsnede' not in b and not re.search(r'-(r(90|180|270)|u[0-9a-f]{8})', b.get('bestand') or ''): continue
        d, u, web, thumb = doel(b)
        if b.get('bestand') == web and b.get('thumb') == thumb: continue
        if b.get('opslag') != 'r2':
            print(f"{b['id']}: staat niet op R2 ({b.get('bestand')}), niet gedraaid"); continue
        werk.append((b, d, u, web, thumb))
    print(f'{len(werk)} beeld(en) te draaien')
    if werk:
        from PIL import Image, ImageOps
        from verwerk_inbox import client, verklein
        s3 = client(); b_org, b_web = os.environ['R2_BUCKET_ORIGINELEN'], os.environ['R2_BUCKET_WEB']
        for b, d, u, web, thumb in werk:
            if d or u:
                raw = s3.get_object(Bucket=b_org, Key=b['origineel'])['Body'].read()
                img = ImageOps.exif_transpose(Image.open(io.BytesIO(raw)))
                img = bewerk(img, d, u)
                for key, maxpx in ((web, 2000 if b.get('soort') != 'portret' else 1200), (thumb, 480)):
                    body, afm = verklein(img, maxpx)
                    if key == web: b['formaat'] = {**(b.get('formaat') or {}), 'breed': afm[0], 'hoog': afm[1]}
                    s3.put_object(Bucket=b_web, Key=key, Body=body, ContentType='image/jpeg',
                                  CacheControl='public, max-age=31536000, immutable')
            b['bestand'], b['thumb'] = web, thumb
            if not d: b.pop('draai', None)
            if not u: b.pop('uitsnede', None)
            wat = ' en '.join(x for x in (f'gedraaid {d}° met de klok mee' if d else '', 'uitgesneden' if u else '') if x)
            print(f"{b['id']}: {wat or 'terug naar de oorspronkelijke stand'} → {web}")
        json.dump(cat, open(CAT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if os.environ.get('GITHUB_OUTPUT'):
        open(os.environ['GITHUB_OUTPUT'], 'a').write(f'nieuw={len(werk)}\n')


if __name__ == '__main__':
    main()
