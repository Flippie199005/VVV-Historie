"""Gestaakte duels markeren (chat C; besluit Dave 22-12-2026). Bron: pipeline/gestaakte_duels.json.

Een gestaakt duel houdt c "X" (telt nergens mee, fmt ongewijzigd) en krijgt gestaakt: true, c_orig (de soort waarin het
gespeeld werd) en optioneel overgespeeld (wid van het overgespeelde duel of het restant). Wordt aangeroepen aan het eind van
beheer_laag.toepassen(). Een sleutel die niet bestaat geeft een melding; een duel dat geen X is of een onbekende wid stopt de bouw.
"""
import json, os

VASTE_NOTITIE = 'Gestaakt en later opnieuw (uit)gespeeld; telt niet mee'   # uit build_data.py; bij een gestaakt duel overbodig (besluit Dave 22-12-2026)
BESTAND = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gestaakte_duels.json')
NIET_GESPEELD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'niet_gespeeld.json')


def markeer_niet_gespeeld(_d, pad=NIET_GESPEELD):
    """niet_gespeeld.json (besluit Dave 22-12-2026): teruggetrokken: true (VVV trok zich terug of kwam niet opdagen). Alleen een
    label: c blijft zoals de brondata hem geeft en het duel telt mee als nederlaag. Staat het duel nog op c "X" of "V", dan een
    melding (de soort hoort in de brondata); een duel dat niet bestaat geeft ook een melding."""
    if not os.path.exists(pad): return 0
    r = json.load(open(pad, encoding='utf-8'))
    per = {f"{m['d']}|{m['o']}": m for m in _d['matches']}
    n = 0
    for sleutel, x in r.get('teruggetrokken', {}).items():
        m = per.get(sleutel)
        if not m: print(f'LET OP: niet_gespeeld.json: duel {sleutel} niet gevonden'); continue
        if m.get('c') in ('X', 'V'):
            print(f"LET OP: niet_gespeeld.json: teruggetrokken {sleutel} staat nog op c {m.get('c')!r}; telt pas als nederlaag als de brondata de soort geeft ({x.get('_soort', '?')})")
        m['teruggetrokken'] = True; n += 1
    print('teruggetrokken:', n)
    return n


def markeer(_d, pad=BESTAND):
    regels = json.load(open(pad, encoding='utf-8'))['duels']
    per = {f"{m['d']}|{m['o']}": m for m in _d['matches']}
    wids = {m.get('wid') or m['d'] for m in _d['matches']}
    for sleutel, r in regels.items():
        m = per.get(sleutel)
        if not m:   # bijv. in een test met een kleine dataset; in de echte bouw ziet test_stats.py dat er vier zijn
            print(f'LET OP: gestaakte_duels.json: duel {sleutel} niet gevonden'); continue
        if m.get('c') != 'X': raise SystemExit(f'gestaakte_duels.json: {sleutel} heeft c {m.get("c")!r}, verwacht "X"')
        if r.get('overgespeeld') and r['overgespeeld'] not in wids:
            raise SystemExit(f"gestaakte_duels.json: overgespeeld {r['overgespeeld']} bij {sleutel} is geen wid")
        if (m.get('note') or '').strip() == VASTE_NOTITIE: m['note'] = ''   # het oormerk is genoeg; eigen notities blijven
        m['gestaakt'] = True
        m['c_orig'] = r['c_orig']
        if r.get('overgespeeld'): m['overgespeeld'] = r['overgespeeld']
        if r.get('restant'): m['restant'] = True   # het overgespeelde duel is het restant, geen volledige overspeling
    print('gestaakte duels:', len(regels))
    markeer_geschrapt(_d, pad)
    return len(regels)


def markeer_geschrapt(_d, pad=BESTAND):
    """Geschrapte duels (besluit Dave 24-12-2026, sectie `geschrapt` in gestaakte_duels.json): het duel is uitgespeeld en heeft
    een eindstand, maar de uitslag werd achteraf geschrapt. Verschil met gestaakt: gestaakt = geen eindstand (afgebroken),
    geschrapt = wel een eindstand die niet telt. Beide houden c "X" en krijgen c_orig."""
    regels = json.load(open(pad, encoding='utf-8')).get('geschrapt', {})
    per = {f"{m['d']}|{m['o']}": m for m in _d['matches']}
    n = 0
    for sleutel, r in regels.items():
        m = per.get(sleutel)
        if not m: print(f'LET OP: gestaakte_duels.json: geschrapt duel {sleutel} niet gevonden'); continue
        if m.get('c') != 'X': raise SystemExit(f'gestaakte_duels.json: geschrapt {sleutel} heeft c {m.get("c")!r}, verwacht "X"')
        if m.get('gestaakt'): raise SystemExit(f'gestaakte_duels.json: {sleutel} staat zowel bij gestaakt als bij geschrapt')
        m['geschrapt'] = True
        m['c_orig'] = r['c_orig']
        n += 1
    print('geschrapte duels:', n)
    return n
