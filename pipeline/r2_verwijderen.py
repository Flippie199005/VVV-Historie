#!/usr/bin/env python3
"""Losse beelden van R2 verwijderen (rol E). Alleen via de workflow "Beelden van R2 verwijderen"
(.github/workflows/beelden-verwijderen.yml), die de R2-geheimen heeft.

Veilig opgezet:
- je geeft een expliciete lijst beeld-ID's (b0001,b0002); geen prefix, geen wildcard;
- elk ID moet in pipeline/beelden/catalogus.json staan met `status: afgewezen` en `r2_verwijderen: true`
  (dat zet rol E in de catalogus, met de reden);
- alleen de sleutels uit dat record worden verwijderd: `origineel` (bucket originelen) en `bestand` en
  `thumb` (bucket web), en alleen als de bestandsnaam het beeld-ID bevat;
- standaard droog: alleen tonen wat er weg zou gaan (met grootte). Verwijderen alleen met --echt.

Het record blijft in de catalogus staan (status afgewezen, reden): zo herkennen de inbox (sha256) en de
import van het Nationaal Archief (na_id) het beeld en halen ze het niet opnieuw binnen. Het beeld-ID wordt
niet hergebruikt.

    python3 pipeline/r2_verwijderen.py --ids b0437,b0438            # droog
    python3 pipeline/r2_verwijderen.py --ids b0437,b0438 --echt     # echt verwijderen
"""
import argparse, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CATALOGUS = os.path.join(HERE, 'beelden', 'catalogus.json')


def plan(ids, cat):
    """[(bucket-soort, sleutel, beeld-ID)] of een foutmelding; leest alleen de catalogus."""
    rec = {b.get('id'): b for b in cat['beelden']}
    uit, fouten = [], []
    for bid in ids:
        if not re.fullmatch(r'b\d{4}', bid): fouten.append(f'{bid}: geen geldig beeld-ID'); continue
        b = rec.get(bid)
        if not b: fouten.append(f'{bid}: staat niet in de catalogus'); continue
        if b.get('status') != 'afgewezen' or not b.get('r2_verwijderen'):
            fouten.append(f'{bid}: niet gemarkeerd (nodig: status afgewezen en r2_verwijderen: true)'); continue
        if b.get('opslag') != 'r2': fouten.append(f'{bid}: staat niet op R2'); continue
        for veld, bucket in (('origineel', 'originelen'), ('bestand', 'web'), ('thumb', 'web')):
            k = b.get(veld)
            if not k: continue
            if '*' in k or not re.match(re.escape(bid) + r'(\D|$)', os.path.basename(k)):
                fouten.append(f'{bid}: sleutel {k!r} hoort niet bij dit beeld'); continue
            uit.append((bucket, k, bid))
    return uit, fouten


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--ids', required=True, help='komma-gescheiden beeld-ID\'s, bijv. b0437,b0438')
    ap.add_argument('--echt', action='store_true', help='echt verwijderen (zonder: droog)')
    a = ap.parse_args()
    ids = [x.strip() for x in a.ids.split(',') if x.strip()]
    if not ids: sys.exit('geen beeld-ID\'s opgegeven')
    cat = json.load(open(CATALOGUS, encoding='utf-8'))
    uit, fouten = plan(ids, cat)
    if fouten:
        print('\n'.join('FOUT ' + f for f in fouten)); sys.exit(1)
    from verwerk_inbox import client
    s3 = client()
    buckets = {'originelen': os.environ['R2_BUCKET_ORIGINELEN'], 'web': os.environ['R2_BUCKET_WEB']}
    weg = 0
    for soort, k, bid in uit:
        try:
            h = s3.head_object(Bucket=buckets[soort], Key=k); grootte = h.get('ContentLength')
        except Exception:
            print(f'{bid}: {soort}/{k} staat niet (meer) op R2'); continue
        if a.echt:
            s3.delete_object(Bucket=buckets[soort], Key=k); weg += 1
            print(f'{bid}: verwijderd {soort}/{k} ({grootte} bytes)')
        else:
            print(f'{bid}: zou verwijderen {soort}/{k} ({grootte} bytes)')
    print(f"{'verwijderd' if a.echt else 'droog, niets verwijderd'}: {weg if a.echt else len(uit)} sleutel(s) voor {len(ids)} beeld(en)")


if __name__ == '__main__':
    sys.path.insert(0, HERE)
    main()
