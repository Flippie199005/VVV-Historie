"""Een gedeelde OneDrive-link (bestand, zip of hele map) rechtstreeks naar de R2-inbox kopiëren.

Bedoeld voor grote aanleveringen: het Cloudflare-dashboard neemt maar 300 MB per bestand, en op
Daves werklaptop mag geen software (rclone) geïnstalleerd worden. Dave maakt in OneDrive een
deellink ("Iedereen met de koppeling kan weergeven") en start de workflow
"OneDrive-link naar inbox" met die link. Dit script draait in GitHub Actions:
  - map    -> alle bestanden (recursief) naar inbox/<mapnaam>/<submappen>/<bestand>
  - bestand (ook .zip) -> inbox/<bestandsnaam>  (zips pakt verwerk_inbox.py daarna zelf uit)
Er wordt niets gewijzigd op OneDrive. Daarna verwerkt de workflow "Beelden-inbox verwerken" alles.

Omgevingsvariabelen: ONEDRIVE_LINK, R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY,
                     R2_BUCKET_ORIGINELEN, ONEDRIVE_DROOG=1 (alleen tonen)
"""
import base64, json, os, sys, tempfile, urllib.parse, urllib.request

SKIP = {'desktop.ini', 'thumbs.db', '.ds_store'}
FOTO_EXT = {'.jpg', '.jpeg', '.png', '.tif', '.tiff', '.webp', '.heic', '.bmp', '.gif', '.txt'}
VIDEO_EXT = {'.mp4', '.mov', '.m4v', '.webm', '.avi', '.mkv', '.mpg', '.mpeg', '.wmv', '.vob', '.ifo', '.bup', '.mxf'}
# ONEDRIVE_ALLEEN: fotos -> inbox/ (worden verwerkt); overig -> archief/ (pdf, docx, ...); alles = beide.
# Video's: alleen FRAGMENTEN worden opgeslagen, nooit hele video's (besluit Dave 11-12-2026). Een video gaat
# dus alleen mee als hij via ONEDRIVE_PAD gekozen is, naar inbox/, met een .txt met 'Fragment: van-tot'
# ernaast; verwerk_inbox.py knipt de fragmenten eruit en bewaart de rest niet. Niet naar archief/.
UA = {'User-Agent': 'Mozilla/5.0 (VVV-historie)'}
BASES = ['https://api.onedrive.com/v1.0', 'https://graph.microsoft.com/v1.0']
# Nieuwe OneDrive-links (1drv.ms/f/c/...) openen alleen met het anonieme 'badger'-token dat de
# OneDrive-website zelf ook gebruikt voor bezoekers zonder account.
BADGER_APP = '5cbed6ac-a083-4e14-b191-b4ba07653de2'
PC_BASE = 'https://my.microsoftpersonalcontent.com/_api/v2.0'
AUTH = {}


def badger():
    req = urllib.request.Request('https://api-badgerp.svc.ms/v1.0/token', method='POST',
                                 data=json.dumps({'appId': BADGER_APP}).encode(),
                                 headers={**UA, 'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)['token']


def share_token(link):
    return 'u!' + base64.urlsafe_b64encode(link.strip().encode()).decode().rstrip('=')


def get_json(url):
    req = urllib.request.Request(url, headers={**UA, **AUTH, 'Accept': 'application/json', 'Prefer': 'autoredeem'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def download(url, pad):
    req = urllib.request.Request(url, headers={**UA, **(AUTH if PC_BASE in url or 'api.onedrive' in url else {})})
    n = 0
    with urllib.request.urlopen(req, timeout=300) as r, open(pad, 'wb') as f:
        if 'text/html' in (r.headers.get('Content-Type') or ''):
            raise RuntimeError('kreeg een webpagina in plaats van het bestand')
        while True:
            blok = r.read(1 << 22)
            if not blok: break
            f.write(blok); n += len(blok)
    return n


def children(base, item):
    """Alle kinderen van een map (met paginering)."""
    drive = item.get('parentReference', {}).get('driveId') or item.get('remoteItem', {}).get('parentReference', {}).get('driveId')
    url = f"{base}/drives/{drive}/items/{item['id']}/children?$top=200"
    while url:
        d = get_json(url)
        yield from d.get('value', [])
        url = d.get('@odata.nextLink')


def bestanden(base, item, pad):
    """(relatief pad, item) voor elk bestand, recursief."""
    if 'folder' in item or 'bundle' in item:
        kids = item['children'] if 'children' in item and not item.get('children@odata.nextLink') else children(base, item)
        for k in kids:
            yield from bestanden(base, k, f"{pad}/{k['name']}" if pad else k['name'])
    elif 'file' in item:
        yield pad, item


def main():
    link = os.environ.get('ONEDRIVE_LINK', '').strip()
    if not link.startswith('http'):
        print('Geen geldige link opgegeven.'); return 1
    droog = os.environ.get('ONEDRIVE_DROOG') == '1'
    tok = share_token(link)
    root, base, fouten = None, None, []
    for b in BASES:
        try:
            root = get_json(f'{b}/shares/{tok}/driveItem?$expand=children'); base = b; break
        except Exception as e:  # noqa: BLE001
            fouten.append(f'{b}: {e}')
    if not root:
        try:
            AUTH['Authorization'] = 'Badger ' + badger()
            root = get_json(f'{PC_BASE}/shares/{tok}/driveItem?$expand=children'); base = PC_BASE
        except Exception as e:  # noqa: BLE001
            fouten.append(f'{PC_BASE} (badger): {e}')
    if not root:
        print('Kon de deellink niet openen. Staat hij op "Iedereen met de koppeling"?'); print('\n'.join(fouten)); return 1
    print(f"gedeeld item: {root.get('name')} ({'map' if ('folder' in root or 'bundle' in root) else 'bestand'}, {root.get('size', 0) / 1e6:.0f} MB) via {base}")
    if 'folder' in root or 'bundle' in root:
        # een bundel ('Items gedeeld op ...') heeft geen zinvolle naam: dan de mappen eronder gebruiken
        voor = '' if 'bundle' in root else f"{root['name']}/"
        lijst = [(f"{voor}{p}", it) for p, it in bestanden(base, root, '')]
    else:
        lijst = [(root['name'], root)]
    lijst = [(p, it) for p, it in lijst if os.path.basename(p).lower() not in SKIP]
    alleen = os.environ.get('ONEDRIVE_ALLEEN') or 'alles'
    def soort(p):
        e = os.path.splitext(p)[1].lower()
        return 'fotos' if e in FOTO_EXT else ('videos' if e in VIDEO_EXT else 'overig')
    if alleen != 'alles': lijst = [(p, it) for p, it in lijst if soort(p) == alleen]
    # ONEDRIVE_PAD: alleen deze mappen/bestanden (begin van het pad, meerdere gescheiden door ';');
    # wat zo gekozen is gaat altijd naar inbox/, ook video's (Dave heeft ze dan uitgezocht)
    paden = [x.strip().strip('/') for x in (os.environ.get('ONEDRIVE_PAD') or '').split(';') if x.strip()]
    if paden: lijst = [(p, it) for p, it in lijst if any(p == x or p.startswith(x + '/') for x in paden)]
    print(f'{len(lijst)} bestanden, samen {sum(it.get("size", 0) for _, it in lijst) / 1e6:.0f} MB')
    if droog:
        import collections
        per_ext, per_map = collections.Counter(), collections.defaultdict(lambda: [0, 0])
        for p, it in lijst:
            mb = it.get('size', 0) / 1e6
            per_ext[os.path.splitext(p)[1].lower() or '(geen)'] += mb
            m = '/'.join(p.split('/')[:2]) if '/' in p else p
            per_map[os.path.dirname(m) or m][0] += 1; per_map[os.path.dirname(m) or m][1] += mb
        print('per soort (MB):', {k: round(v) for k, v in per_ext.most_common()})
        print('aantal per soort:', dict(collections.Counter(os.path.splitext(p)[1].lower() for p, _ in lijst).most_common()))
        for m, (n, mb) in sorted(per_map.items()): print(f'  MAP {m}: {n} bestanden, {mb:.0f} MB')
        if alleen != 'alles':
            for p, it in sorted(lijst): print(f'  LIJST {p}|{it.get("size", 0) / 1e6:.1f}')
        for p, it in sorted(lijst, key=lambda x: -x[1].get('size', 0))[:40]: print(f'  GROOT {p}  ({it.get("size", 0) / 1e6:.0f} MB)')
        return 0

    import boto3
    s3 = boto3.client('s3', endpoint_url=f"https://{os.environ['R2_ACCOUNT_ID']}.r2.cloudflarestorage.com",
                      region_name='auto', aws_access_key_id=os.environ['R2_ACCESS_KEY_ID'],
                      aws_secret_access_key=os.environ['R2_SECRET_ACCESS_KEY'])
    bucket = os.environ['R2_BUCKET_ORIGINELEN']
    ok, mis = 0, []
    for p, it in lijst:
        urls = [it.get('@content.downloadUrl'), it.get('@microsoft.graph.downloadUrl')]
        if p == root['name']: urls.append(f'{base}/shares/{tok}/driveItem/content')
        else:
            drive = it.get('parentReference', {}).get('driveId')
            urls.append(f"{base}/drives/{drive}/items/{it['id']}/content")
        if soort(p) == 'videos' and not paden:
            print(f'  video overgeslagen (alleen fragmenten via pad + Fragment-regel): {p}'); continue
        doel = f'inbox/{p}' if (paden or soort(p) == 'fotos') else f'archief/{p}'
        try:
            s3.head_object(Bucket=bucket, Key=doel); print(f'  al aanwezig {doel}'); ok += 1; continue
        except Exception:  # noqa: BLE001
            pass
        with tempfile.TemporaryDirectory() as t:
            lokaal = os.path.join(t, 'f')
            for u in filter(None, urls):
                try:
                    n = download(u, lokaal); break
                except Exception as e:  # noqa: BLE001
                    fout = e
            else:
                mis.append(f'{p}: {fout}'); continue
            s3.upload_file(lokaal, bucket, doel)   # boto3 gebruikt zelf multipart bij grote bestanden
            ok += 1; print(f'  ok  {p}  ({n / 1e6:.1f} MB)')
    print(f'klaar: {ok} naar inbox/, {len(mis)} mislukt')
    for m in mis: print('  MISLUKT', m)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
