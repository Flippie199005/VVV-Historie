#!/usr/bin/env python3
"""Beelden van de oude historiesite uit de publieke R2-bucket halen en privé bewaren (rol E).

Besluit Dave 24-12-2026: de foto's van de oude historiesite (`aanlevering: clubarchief (oude historiesite)`) staan
niet meer publiek. Alleen via de workflow "Beelden naar privé" (.github/workflows/beelden-prive.yml), die de
R2-geheimen heeft. Dit script verwijdert NOOIT een origineel (r2_verwijderen.py doet dat wel: niet gebruiken).

Selectie, uitsluitend uit pipeline/beelden/catalogus.json (geen prefix, geen wildcard): records met
`aanlevering: clubarchief (oude historiesite)`, `status: offline`, `alleen_prive: true` en `opslag: r2`.
Optioneel een deelverzameling met --ids (die moet ook aan de selectie voldoen).

Per beeld:
  a. het origineel in de privébucket (R2_BUCKET_ORIGINELEN) bestaat, is niet leeg en de sha256 klopt met de
     catalogus (de sha256 is die van het origineel: zo is hij bij het ophalen berekend);
  b. de web- en thumbsleutels (`bestand`, `thumb`, `web/<id>.jpg`, `thumb/<id>.jpg` en eerdere versies uit
     `vervangen`; alleen sleutels onder web/ of thumb/ waarvan de bestandsnaam met het ID begint) worden uit de
     publieke bucket (R2_BUCKET_WEB) gekopieerd naar de privébucket onder `prive-web/…` en `prive-thumb/…`, en de
     kopie wordt teruggelezen en vergeleken (grootte en sha256);
  c. pas als a en b voor álle sleutels van dat beeld gelukt zijn, gaan die sleutels uit de publieke bucket.
Mislukt a of b: het beeld wordt overgeslagen en gemeld; er wordt dan niets van dat beeld verwijderd.
Idempotent: staat een sleutel al alleen privé (met een kopie), dan telt het beeld als al verplaatst.
Daarna (alleen melden): sleutels in de publieke bucket die bij een van deze ID's lijken te horen maar niet in het plan
staan (kopieën onder een andere naam).

Standaard droog: alleen lezen en tonen. Echt kopiëren en verwijderen alleen met --echt.
Schrijft niets in de repository.

    python3 pipeline/r2_prive.py                    # droog, alle geselecteerde beelden
    python3 pipeline/r2_prive.py --ids b2136,b2137  # droog, deelverzameling
    python3 pipeline/r2_prive.py --echt             # echt
"""
import argparse, hashlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CATALOGUS = os.path.join(HERE, 'beelden', 'catalogus.json')
HIST = 'clubarchief (oude historiesite)'
PRIVE = {'web/': 'prive-web/', 'thumb/': 'prive-thumb/'}


def geselecteerd(b):
    return (b.get('aanlevering') == HIST and b.get('status') == 'offline' and b.get('alleen_prive') is True
            and b.get('opslag') == 'r2')


def sleutels(b):
    """Publieke sleutels (web/…, thumb/…) van dit beeld, zonder dubbele."""
    bid = b['id']
    kand = [b.get('bestand'), b.get('thumb'), f'web/{bid}.jpg', f'thumb/{bid}.jpg']
    for v in b.get('vervangen') or []: kand += [v.get('bestand'), v.get('thumb')]
    uit = []
    for k in kand:
        if not k or k in uit or '*' in k: continue
        if not any(k.startswith(p) for p in PRIVE): continue
        if not re.match(re.escape(bid) + r'(\D|$)', os.path.basename(k)): continue
        uit.append(k)
    return uit


def plan(cat, ids=None):
    """([records], [fouten]) uit de catalogus."""
    per = {b.get('id'): b for b in cat['beelden']}
    if not ids: return [b for b in cat['beelden'] if geselecteerd(b)], []
    uit, fouten = [], []
    for bid in ids:
        if not re.fullmatch(r'b\d{4}', bid): fouten.append(f'{bid}: geen geldig beeld-ID'); continue
        b = per.get(bid)
        if not b: fouten.append(f'{bid}: staat niet in de catalogus'); continue
        if not geselecteerd(b): fouten.append(f'{bid}: voldoet niet aan de selectie (historiesite, offline, alleen_prive, r2)'); continue
        uit.append(b)
    return uit, fouten


def lees(s3, bucket, key):
    """bytes of None als de sleutel niet bestaat."""
    try:
        return s3.get_object(Bucket=bucket, Key=key)['Body'].read()
    except Exception as e:  # noqa: BLE001
        code = (getattr(e, 'response', None) or {}).get('Error', {}).get('Code')
        if code in ('NoSuchKey', '404', 'NotFound') or type(e).__name__ == 'NoSuchKey': return None
        raise


def sha(x): return hashlib.sha256(x).hexdigest()


def doe_beeld(s3, b, b_org, b_web, echt):
    """(uitkomst, melding, [verwijderde sleutels]); uitkomst: verplaatst / al / zou / overgeslagen."""
    bid = b['id']
    try:
        org = lees(s3, b_org, b['origineel']) if b.get('origineel') else None
    except Exception as e:  # noqa: BLE001
        return 'overgeslagen', f'origineel niet te lezen ({e})', []
    if org is None: return 'overgeslagen', f"origineel {b.get('origineel')} ontbreekt", []
    if not org: return 'overgeslagen', 'origineel is leeg', []
    if b.get('sha256') and sha(org) != b['sha256']: return 'overgeslagen', 'sha256 van het origineel klopt niet met de catalogus', []
    te_wissen, al = [], 0
    for k in sleutels(b):
        doel = PRIVE[k.split('/')[0] + '/'] + k.split('/', 1)[1]
        try:
            pub = lees(s3, b_web, k)
            prv = lees(s3, b_org, doel)
        except Exception as e:  # noqa: BLE001
            return 'overgeslagen', f'{k}: niet te lezen ({e})', []
        if pub is None:
            if prv is not None: al += 1
            continue                      # bestond niet (bijv. nooit gedraaid) of is al verplaatst
        if prv is not None and len(prv) == len(pub) and sha(prv) == sha(pub):
            te_wissen.append(k); continue  # kopie al goed (eerdere run onderbroken)
        if not echt:
            te_wissen.append(k); continue
        try:
            s3.put_object(Bucket=b_org, Key=doel, Body=pub, ContentType='image/jpeg')
            terug = lees(s3, b_org, doel)
        except Exception as e:  # noqa: BLE001
            return 'overgeslagen', f'kopie {doel} mislukt ({e})', []
        if terug is None or len(terug) != len(pub) or sha(terug) != sha(pub):
            return 'overgeslagen', f'kopie {doel} klopt niet (grootte/sha256)', []
        te_wissen.append(k)
    if not te_wissen:
        return ('al', f'al alleen privé ({al} sleutel(s))', []) if al else ('overgeslagen', 'geen web- of thumbbestand gevonden, ook niet privé', [])
    if not echt: return 'zou', 'zou kopiëren en verwijderen: ' + ', '.join(te_wissen), te_wissen
    for k in te_wissen: s3.delete_object(Bucket=b_web, Key=k)
    return 'verplaatst', 'naar privé: ' + ', '.join(te_wissen), te_wissen


def kopieen(s3, b_web, recs, gepland):
    """Sleutels in de publieke bucket die bij deze ID's lijken te horen maar niet gepland zijn (alleen melden)."""
    ids = {b['id'] for b in recs}
    rx = re.compile(r'(?:^|/)(b\d{4})(?:\D|$)')
    gevonden, token = [], None
    while True:
        kw = {'Bucket': b_web, **({'ContinuationToken': token} if token else {})}
        r = s3.list_objects_v2(**kw)
        for o in r.get('Contents', []):
            m = rx.search(o['Key'])
            if m and m.group(1) in ids and o['Key'] not in gepland: gevonden.append(o['Key'])
        if not r.get('IsTruncated'): break
        token = r.get('NextContinuationToken')
    return gevonden


def run(s3, cat, b_org, b_web, echt=False, ids=None, uit=print):
    recs, fouten = plan(cat, ids)
    if fouten:
        for f in fouten: uit('FOUT ' + f)
        return {'fouten': fouten}
    tel = {'verplaatst': 0, 'al': 0, 'zou': 0, 'overgeslagen': 0}
    over, gepland = {}, set()
    for b in recs:
        gepland.update(sleutels(b))
        u, msg, _ = doe_beeld(s3, b, b_org, b_web, echt)
        tel[u] += 1
        if u == 'overgeslagen': over[b['id']] = msg
        uit(f"{b['id']}: {u}: {msg}")
    extra = kopieen(s3, b_web, recs, gepland)
    uit('')
    uit(f"{'ECHT' if echt else 'DROOG (niets gekopieerd of verwijderd)'}: {len(recs)} beeld(en) geselecteerd; "
        f"verplaatst {tel['verplaatst']}, al privé {tel['al']}, " + (f"zou verplaatsen {tel['zou']}, " if not echt else '')
        + f"overgeslagen {tel['overgeslagen']}")
    if over: uit('Overgeslagen: ' + ', '.join(f'{k} ({v})' for k, v in over.items()))
    if extra: uit(f'Andere publieke sleutels bij deze ID\'s (niet aangeraakt, alleen gemeld): {len(extra)}: ' + ', '.join(extra[:50]))
    else: uit('Geen andere publieke sleutels bij deze ID\'s gevonden.')
    return {**tel, 'overgeslagen_ids': over, 'extra': extra, 'geselecteerd': len(recs)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--ids', default='', help="optioneel: komma-gescheiden beeld-ID's (moeten aan de selectie voldoen)")
    ap.add_argument('--echt', action='store_true', help='echt kopiëren en verwijderen (zonder: droog)')
    a = ap.parse_args()
    ids = [x.strip() for x in a.ids.split(',') if x.strip()]
    cat = json.load(open(CATALOGUS, encoding='utf-8'))
    sys.path.insert(0, HERE)
    from verwerk_inbox import client
    r = run(client(), cat, os.environ['R2_BUCKET_ORIGINELEN'], os.environ['R2_BUCKET_WEB'], echt=a.echt, ids=ids)
    if r.get('fouten'): sys.exit(1)


if __name__ == '__main__':
    main()
