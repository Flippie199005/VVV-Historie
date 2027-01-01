"""Controle van een berekende, onvolledige stand en van `matches[].na_protest` (tables[s].berekend = {duels, van}; chat C, 1-1-2027).

Een berekende stand is door ons opgemaakt uit de bekende uitslagen en is niet compleet: `duels` van de `van` duels van de
competitie zijn bekend. Er volgt geen eindplaats, kampioenschap of record uit (build_stats.vvv_eindplaats), alleen uit
`eindplaats` als die er is. `berekend` gaat niet samen met `tussenstand` (de datum van een gedrukte stand).
Rij: [plaats, club, gs, w, g, v, voor, tegen, punten ('13' of '13:3'), vvv, ...]. Gebruikt door build_data.py (stopt) en
scripts/check.py (FOUT)."""


def _punten(p):
    try:
        return int(str(p).split(':')[0])
    except ValueError:
        return None


def fouten(t):
    """→ lijst met fouten (leeg = in orde) voor een stand met `berekend`; een stand zonder `berekend` geeft [] ."""
    b = t.get('berekend')
    if b is None: return []
    f = []
    if t.get('tussenstand'): f.append('berekend gaat niet samen met tussenstand')
    if not isinstance(b, dict) or set(b) != {'duels', 'van'} or not all(isinstance(b.get(k), int) and b[k] > 0 for k in ('duels', 'van')):
        return f + [f'berekend moet {{duels, van}} met positieve gehele getallen zijn, niet {b!r}']
    if b['duels'] > b['van']: f.append(f"berekend: {b['duels']} duels is meer dan {b['van']}")
    rows = t.get('rows') or []
    if sum(r[2] for r in rows) != 2 * b['duels']:
        f.append(f"berekend: som gespeeld {sum(r[2] for r in rows)} is niet 2 × {b['duels']} duels")
    for r in rows:
        if r[3] + r[4] + r[5] != r[2]: f.append(f'{r[1]}: gespeeld {r[2]} is niet w+g+v ({r[3]}+{r[4]}+{r[5]})')
        if _punten(r[8]) != 2 * r[3] + r[4]: f.append(f'{r[1]}: {r[8]} punten, verwacht {2 * r[3] + r[4]} (2 per zege, 1 per gelijkspel)')
    if sum(r[3] for r in rows) != sum(r[5] for r in rows): f.append('berekend: aantal zeges is niet gelijk aan aantal nederlagen')
    if sum(r[4] for r in rows) % 2: f.append('berekend: aantal gelijke spelen is oneven')
    if sum(r[6] for r in rows) != sum(r[7] for r in rows): f.append('berekend: doelpunten voor en tegen sluiten niet')
    return f


def na_protest_fouten(m):
    """`matches[].na_protest` = [thuis, uit] (1-1-2027): twee hele getallen (>= 0), anders dan de uitslag [thuis, uit]; [] = in orde."""
    np_ = m.get('na_protest')
    if np_ is None: return []
    if not (isinstance(np_, list) and len(np_) == 2 and all(isinstance(v, int) and not isinstance(v, bool) and v >= 0 for v in np_)):
        return [f'na_protest moet [thuis, uit] met twee hele getallen zijn, niet {np_!r}']
    if m.get('gf') is None or m.get('ga') is None: return ['na_protest zonder uitslag (gf/ga)']
    veld = [m['gf'], m['ga']] if m.get('h') else [m['ga'], m['gf']]
    return [f'na_protest {np_} is gelijk aan de uitslag'] if np_ == veld else []
