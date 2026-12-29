"""Overlijden zonder volledige datum (chat C, besluit Dave 29-12-2026).

`dd` is altijd een volledige datum (JJJJ-MM-DD). Is alleen het jaar of de maand bekend, dan staat dat in `dj` (tekst:
"1976" of "1976-05"), met de bron in `ds`. `dj` en `dd` komen nooit samen voor. Wie `dd` of `dj` heeft, geldt overal als overleden:
geen leeftijd nu, geen sterfdag in een kalender, geen exacte leeftijd bij overlijden (die vraagt `b` en `dd`).
"""
import re
from datetime import date

VERMOEDELIJK_OVERLEDEN = 110   # jaren: wie zonder dd/dj zo oud zou zijn, geldt als vermoedelijk overleden (besluit Dave 29-12-2026)
JAAR = re.compile(r'^\d{4}(-(0[1-9]|1[0-2]))?$')   # JJJJ of JJJJ-MM


def is_overleden(p):
    """True als de persoon een overlijdensdatum (`dd`) of alleen een onvolledige sterfdatum (`dj`) heeft."""
    return bool(p.get('dd') or p.get('dj'))


def zou_zijn(p, peil):
    """Leeftijd in hele jaren op `peil` (date) uit een volledige geboortedatum `b`, of None."""
    b = p.get('b') or ''
    try: g = date.fromisoformat(b)
    except ValueError: return None
    return peil.year - g.year - ((peil.month, peil.day) < (g.month, g.day))


def geldt_als_overleden(p, peil):
    """Overleden (dd of dj), of vermoedelijk overleden: zonder bekende sterfdatum op `peil` VERMOEDELIJK_OVERLEDEN jaar of
    ouder. Alleen voor week.json, jarigen en leeftijden; in data.json komt geen sterfdatum en geen kruisje."""
    if is_overleden(p): return True
    j = zou_zijn(p, peil)
    return j is not None and j >= VERMOEDELIJK_OVERLEDEN


def fout_in(p):
    """Eerste fout in de overlijdensvelden van persoon p (dict), of None."""
    dj = p.get('dj')
    if dj is None: return None
    if not isinstance(dj, str) or not JAAR.match(dj):
        return f'dj {dj!r} is geen "JJJJ" of "JJJJ-MM" (tekst)'
    if p.get('dd'): return 'dj staat samen met dd (dd is de volledige datum; dan geen dj)'
    b = p.get('b') or ''
    if b[:4].isdigit() and dj < b[:len(dj)]: return f'dj {dj} ligt voor de geboortedatum {b}'
    if not p.get('ds'): return 'dj zonder bron (ds)'
    return None


def zet_jaar(p, v, bron):
    """Vul de onvolledige sterfdatum `v['dj']` uit personen_extra.json aan bij persoon p. Overschrijft nooit; een bestaande `dd`
    of een ander `dj` is een fout (SystemExit), zodat de brondata eerst rechtgezet wordt."""
    if 'dj' not in v: return
    if p.get('dd'):
        raise SystemExit(f"personen_extra.json: {p.get('id')} heeft al een overlijdensdatum {p['dd']}; haal dj {v['dj']} weg")
    if v.get('dd'):
        raise SystemExit(f"personen_extra.json: {p.get('id')} heeft dd en dj tegelijk; kies er een")
    if p.get('dj') not in (None, v['dj']):
        raise SystemExit(f"personen_extra.json: {p.get('id')} overlijdensjaar {v['dj']} wijkt af van {p['dj']}")
    namen = [b['naam'] for b in v.get('bronnen', [])]
    if len(namen) > 1 and v.get('ds') not in namen:
        raise SystemExit(f"personen_extra.json: {p.get('id')} dj {v['dj']}: zet in ds welke van de bronnen de sterfdatum geeft")
    p['dj'] = v['dj']
    p['ds'] = v.get('ds') or bron
    f = fout_in(p)
    if f: raise SystemExit(f"personen_extra.json: {p.get('id')}: {f}")


def na_volledige_datum(p):
    """Krijgt iemand (bijv. via het beheerscherm) een volledige `dd`, dan vervalt `dj`."""
    if p.get('dd'): p.pop('dj', None)
