"""Beelden uit site/foto/ naar Cloudflare R2 verhuizen (draait in GitHub Actions: beelden-naar-r2.yml).

Waarom: een beeld dat in site/foto/ staat kan het beheerscherm niet draaien of uitsnijden (daarvoor is het origineel op R2
nodig, zie beelden_draaien.py). Dit script zet ze op R2, op dezelfde manier als de inbox (docs/BEELDBANK-R2.md):

  bucket ORIGINELEN (privé):  originelen/<id>.jpg   het bestand uit de repository (de enige versie die er is;
                                                    de echte originelen staan buiten Git)
  bucket WEB (publiek):       web/<id>.jpg          dezelfde bytes als site/foto/<naam>.jpg
                              thumb/<id>.jpg        dezelfde bytes als site/foto/<naam>_t.jpg (bij portretten een
                                                    uitsnede van 360x480; die blijft zoals ze was)

Per record in pipeline/beelden/catalogus.json zonder `opslag` en met `bestand` onder foto/ (logo's in logos/ blijven site-assets):
  1. upload naar de drie plekken en controle met head_object (grootte);
  2. pas daarna het record aan: opslag=r2, bestand=web/<id>.jpg, thumb=thumb/<id>.jpg, origineel=originelen/<id>.jpg,
     sha256 (van de bytes), formaat {breed, hoog}, aangeleverd_als = het oude pad (bijv. foto/theo-breukers.jpg).
Tweede keer draaien kan geen kwaad: wat al `opslag: r2` heeft wordt overgeslagen. Mislukt een upload, dan blijft dat
record ongemoeid en gaat het script door met de rest; de afloop is dan niet 0.

Met --verwijder worden de verhuisde bestanden uit site/foto/ gehaald (alleen als het record naar R2 wijst en niets anders in
de catalogus nog naar dat bestand verwijst). Standaard blijven ze staan, zodat de site eerst gecontroleerd kan worden.

Gebruik (vanuit de hoofdmap):  python3 pipeline/foto_naar_r2.py [--droog] [--verwijder] [--max N]
Omgevingsvariabelen: R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY, R2_BUCKET_ORIGINELEN, R2_BUCKET_WEB
(R2_ENDPOINT alleen voor tests).
"""
import hashlib, io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', 'site')
CAT = os.path.join(HERE, 'beelden', 'catalogus.json')
CACHE = 'public, max-age=31536000, immutable'


def te_verhuizen(cat):
    """Records in site/foto/ die nog niet op R2 staan."""
    return [b for b in cat['beelden']
            if b.get('opslag') != 'r2' and (b.get('bestand') or '').startswith('foto/') and not b.get('url')]


def lees(pad):
    with open(os.path.join(SITE, pad), 'rb') as f:
        return f.read()


def upload(s3, bucket, key, body, ctype=None):
    kw = {'Bucket': bucket, 'Key': key, 'Body': body}
    if ctype: kw.update(ContentType=ctype, CacheControl=CACHE)
    s3.put_object(**kw)
    kop = s3.head_object(Bucket=bucket, Key=key)
    if kop['ContentLength'] != len(body):
        raise IOError(f'{bucket}/{key}: grootte {kop["ContentLength"]} na upload, verwacht {len(body)}')


def main(argv=None, s3=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    droog, verwijder = '--droog' in argv, '--verwijder' in argv
    maxn = int(argv[argv.index('--max') + 1]) if '--max' in argv else None
    cat = json.load(open(CAT, encoding='utf-8'))
    werk = te_verhuizen(cat)[:maxn]
    print(f'{len(werk)} beeld(en) uit site/foto/ te verhuizen' + (' (droog: er wordt niets geschreven)' if droog else ''))
    gelukt, mislukt = 0, []
    if werk and not droog:
        from PIL import Image
        if s3 is None:
            from verwerk_inbox import client
            s3 = client()
        b_org, b_web = os.environ['R2_BUCKET_ORIGINELEN'], os.environ['R2_BUCKET_WEB']
    for b in werk:
        bid, oud = b['id'], b['bestand']
        try:
            body = lees(oud)
            thumb = lees(b['thumb']) if b.get('thumb') else None
            img = Image.open(io.BytesIO(body)) if not droog else None
            if droog:
                print(f'{bid}: {oud} ({len(body) // 1024} kB)' + (f' + {b["thumb"]}' if thumb else ''))
                continue
            if (img.format or '').upper() != 'JPEG': raise ValueError(f'{oud} is geen JPEG ({img.format})')
            upload(s3, b_org, f'originelen/{bid}.jpg', body)
            upload(s3, b_web, f'web/{bid}.jpg', body, 'image/jpeg')
            if thumb: upload(s3, b_web, f'thumb/{bid}.jpg', thumb, 'image/jpeg')
        except Exception as e:  # noqa: BLE001
            print(f'{bid}: MISLUKT ({e}); record blijft ongemoeid'); mislukt.append(bid); continue
        b.update({'opslag': 'r2', 'bestand': f'web/{bid}.jpg', 'origineel': f'originelen/{bid}.jpg',
                  'sha256': hashlib.sha256(body).hexdigest(), 'formaat': {'breed': img.width, 'hoog': img.height},
                  'aangeleverd_als': oud})
        if thumb: b['thumb'] = f'thumb/{bid}.jpg'
        else: b.pop('thumb', None)
        gelukt += 1
        print(f'{bid}: {oud} -> web/{bid}.jpg')
    if gelukt:
        json.dump(cat, open(CAT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if verwijder and not droog:
        # alleen wat nergens meer in de catalogus voorkomt
        nog = {x for b in cat['beelden'] for x in (b.get('bestand'), b.get('thumb'), *[v.get('bestand') for v in b.get('vervangen', [])]) if x}
        weg = 0
        for b in cat['beelden']:   # ook wat in een eerdere run is verhuisd
            oud = b.get('aangeleverd_als') or ''
            if b.get('opslag') != 'r2' or not oud.startswith('foto/'): continue
            for p in (oud, oud.replace('.jpg', '_t.jpg')):
                f = os.path.join(SITE, p)
                if p not in nog and os.path.exists(f): os.remove(f); weg += 1
        print(f'{weg} bestand(en) uit site/foto/ verwijderd')
    if os.environ.get('GITHUB_OUTPUT'):
        open(os.environ['GITHUB_OUTPUT'], 'a').write(f'nieuw={gelukt}\n')
    print(f'{gelukt} verhuisd, {len(mislukt)} mislukt')
    return 1 if mislukt else 0


if __name__ == '__main__':
    sys.path.insert(0, HERE)
    sys.exit(main())
