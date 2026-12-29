"""Overlijden zonder volledige datum (chat C, besluit Dave 29-12-2026).

`dd` is altijd een volledige datum (JJJJ-MM-DD). Is alleen het jaar of de maand bekend, dan staat dat in `dj` (tekst:
"1976" of "1976-05"), met de bron in `ds`. `dj` en `dd` komen nooit samen voor. Wie `dd` of `dj` heeft, geldt overal als overleden:
geen leeftijd nu, geen sterfdag in een kalender, geen exacte leeftijd bij overlijden (die vraagt `b` en `dd`).
Wie geen van beide heeft maar op de dag van de bouw 110 jaar of ouder zou zijn, krijgt `ovl: 1` (overleden, datum onbekend;
besluit Dave 29-12-2026); zonder geboortedatum niet.
"""
import re
from datetime import date

VERMOEDELIJK_OVERLEDEN = 110   # jaren: wie zonder dd/dj zo oud zou zijn, geldt als vermoedelijk overleden (besluit Dave 29-12-2026)
JAAR = re.compile(r'^\d{4}(-(0[1-9]|1[0-2]))?$')   # JJJJ of JJJJ-MM


def is_speler(p):
    """Spelersrecord (data.json players): geen functie `f`, die hebben alleen clubmensen (staff)."""
    return 'f' not in p


def is_overleden(p):
    """True als de persoon een overlijdensdatum (`dd`) of alleen een onvolledige sterfdatum (`dj`) heeft, of als speler `dd: ""`
    (een bron noemt hem overleden zonder datum; bij clubmensen is een lege `dd` gewoon onbekend; 29-12-2026)."""
    return bool(p.get('dd') or p.get('dj')) or (is_speler(p) and p.get('dd') == '')


def zou_zijn(p, peil):
    """Leeftijd in hele jaren op `peil` (date) uit een volledige geboortedatum `b`, of None."""
    b = p.get('b') or ''
    try: g = date.fromisoformat(b)
    except ValueError: return None
    return peil.year - g.year - ((peil.month, peil.day) < (g.month, g.day))


def geldt_als_overleden(p, peil):
    """Overleden (dd of dj), of vermoedelijk overleden: zonder bekende sterfdatum op `peil` VERMOEDELIJK_OVERLEDEN jaar of
    ouder (data.json: `ovl`, zie markeer_ovl). Nooit een verzonnen sterfdatum."""
    if is_overleden(p) or p.get('ovl'): return True
    j = zou_zijn(p, peil)
    return j is not None and j >= VERMOEDELIJK_OVERLEDEN


def markeer_ovl(personen, peil):
    """Veld `ovl: 1` (besluit Dave 29-12-2026) bij wie geen `dd`/`dj` heeft, wel een volledige geboortedatum, en op `peil` (datum
    van de bouw) VERMOEDELIJK_OVERLEDEN jaar of ouder is. Nooit een datum, jaar of leeftijd: alleen de markering. Zonder
    geboortedatum niets (daar beslist Dave nog). Geeft de lijst gemarkeerde personen."""
    uit = []
    for p in personen:
        p.pop('ovl', None)
        if is_overleden(p): continue
        j = zou_zijn(p, peil)
        if j is not None and j >= VERMOEDELIJK_OVERLEDEN:
            p['ovl'] = 1; uit.append(p)
    return uit


def fout_in(p):
    """Eerste fout in de overlijdensvelden van persoon p (dict), of None."""
    dj = p.get('dj')
    if p.get('ovl') and (p.get('dd') or dj is not None or (is_speler(p) and p.get('dd') == '')): return 'ovl staat samen met een sterfdatum (dd of dj)'
    if p.get('ovl') and zou_zijn(p, date.today()) is None: return 'ovl zonder volledige geboortedatum'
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
