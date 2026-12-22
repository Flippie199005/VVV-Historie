"""Gestaakte duels markeren (chat C; besluit Dave 22-12-2026). Bron: pipeline/gestaakte_duels.json.

Een gestaakt duel houdt c "X" (telt nergens mee, fmt ongewijzigd) en krijgt gestaakt: true, c_orig (de soort waarin het
gespeeld werd) en optioneel overgespeeld (wid van het overgespeelde duel of het restant). Wordt aangeroepen aan het eind van
beheer_laag.toepassen(). Een sleutel die niet bestaat geeft een melding; een duel dat geen X is of een onbekende wid stopt de bouw.
"""
import json, os

VASTE_NOTITIE = 'Gestaakt en later opnieuw (uit)gespeeld; telt niet mee'   # uit build_data.py; bij een gestaakt duel overbodig (besluit Dave 22-12-2026)
BESTAND = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gestaakte_duels.json')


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
    print('gestaakte duels:', len(regels))
    return len(regels)
