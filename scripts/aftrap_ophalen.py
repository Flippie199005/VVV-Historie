"""Haalt de aanvangstijden van de komende VVV-duels op bij ESPN en bewaart ze in pipeline/aftrap.json (chat C,
besluit Dave 14-12-2026). build_data.py zet ze als `t` bij de duels in data.json → fixtures; pipeline/aftrap.py
rekent daarmee uit wanneer een gespeeld duel automatisch wordt ingevoerd (een uur na afloop).

Alleen duels uit het programma (data.json → fixtures) van vandaag t/m 28 dagen vooruit. Een tijd die ESPN als niet
vastgesteld markeert (timeValid false) of buiten 11:00-22:00 Nederlandse tijd valt, wordt genegeerd (placeholder).
Een tijd met de hand in pipeline/fx_override.txt wint van deze (zie build_data.py). Bestaande tijden blijven staan
als ESPN even niets geeft; alleen een andere tijd van ESPN overschrijft. Draait in GitHub Actions
(wedstrijd-invoeren.yml); de werkruimte van Claude kan ESPN niet bereiken.

  python3 scripts/aftrap_ophalen.py           ophalen en bewaren
  python3 scripts/aftrap_ophalen.py --droog   alleen tonen
"""
import json, os, sys
from datetime import date, datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'pipeline'))
import aftrap as _af
from wedstrijd_invoeren import haal, ESPN, LIGA          # één ESPN-definitie voor alle scripts

PAD = os.path.join(HERE, '..', 'pipeline', 'aftrap.json')
DATA = os.path.join(HERE, '..', 'site', 'data.json')
VOORUIT_DAGEN = 28
UITLEG = ('Aanvangstijden van komende duels, opgehaald bij ESPN door scripts/aftrap_ophalen.py. Sleutel = speeldatum. '
          'Niet met de hand bewerken: een tijd met de hand komt in fx_override.txt en wint hiervan.')


def tijd_uit_event(e):
    """ESPN-event → 'UU:MM' in Nederlandse tijd, of None als de tijd niet bruikbaar is."""
    comp = (e.get('competitions') or [{}])[0]
    if comp.get('timeValid') is False: return None
    ruw = e.get('date') or comp.get('date')
    if not ruw: return None
    try: t = datetime.fromisoformat(ruw.replace('Z', '+00:00'))
    except ValueError: return None
    if t.tzinfo is None: t = t.replace(tzinfo=timezone.utc)
    lokaal = t.astimezone(_af.TZ)
    if not (11 <= lokaal.hour < 22 or (lokaal.hour == 22 and lokaal.minute == 0)): return None
    return lokaal.strftime('%H:%M')


def datum_uit_event(e):
    ruw = e.get('date') or (e.get('competitions') or [{}])[0].get('date') or ''
    try: return datetime.fromisoformat(ruw.replace('Z', '+00:00')).astimezone(_af.TZ).date().isoformat()
    except ValueError: return None


def tijd_voor(datum):
    """Tijd van het VVV-duel op deze datum (ESPN-scoreboard, alle competities), of None."""
    for lg in LIGA:
        try: sb = haal(ESPN.format(lg=lg, wat=f"scoreboard?dates={datum.replace('-', '')}"))
        except Exception as ex: print(f'  ESPN {lg} {datum}: {ex}'); continue
        for e in sb.get('events', []):
            if 'VVV' in e.get('name', '') and datum_uit_event(e) == datum:
                return tijd_uit_event(e)
    return None


def main():
    droog = '--droog' in sys.argv
    d = json.load(open(DATA, encoding='utf-8'))
    huidig = json.load(open(PAD, encoding='utf-8')) if os.path.exists(PAD) else {}
    tijden = dict(huidig.get('tijden', {}))
    vandaag = date.today(); tot = (vandaag + timedelta(days=VOORUIT_DAGEN)).isoformat()
    gespeeld = {(m['d'], m['o']) for m in d['matches']}
    wijzig = []
    for f in d.get('fixtures', []):
        if f.get('af') or (f['d'], f['o']) in gespeeld or not (vandaag.isoformat() <= f['d'] <= tot): continue
        t = tijd_voor(f['d'])
        print(f"{f['d']} {f['n']}: {t or 'geen bruikbare tijd bij ESPN'}")
        if t and tijden.get(f['d'], {}).get('t') != t:
            tijden[f['d']] = {'t': t, 'bron': 'ESPN'}; wijzig.append(f"{f['d']} {t}")
    grens = (vandaag - timedelta(days=60)).isoformat()                  # oude datums vallen weg
    tijden = {k: v for k, v in sorted(tijden.items()) if k >= grens}
    uit = {'_uitleg': UITLEG, 'tijden': tijden}
    if droog or uit == huidig:
        print('droog: ' if droog else '', 'wijzigingen:', wijzig or 'geen'); return
    with open(PAD, 'w', encoding='utf-8') as fh:
        json.dump(uit, fh, ensure_ascii=False, indent=1); fh.write('\n')
    print('opgeslagen:', wijzig or 'alleen opgeschoond')


if __name__ == '__main__':
    main()
