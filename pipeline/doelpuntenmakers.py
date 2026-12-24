"""Doelpuntenmakers zonder minuten (chat C; besluit Dave 24-12-2026: letterlijke tekst van de oude historiesite niet publiceren).

Bij duels zonder scoreverloop (`ev`) gaf de bouw de doelpuntentekst van het clubarchief letterlijk door als `raw`
("Coy Koopal (2 goals) Valk (e.d.)"). Dit module zet die tekst om in een lijst feiten, `doelpuntenmakers`:
  {"i": speler-index, "n": 2}            VVV-speler, n doelpunten (n weg = 1)
  {"i": ..., "f": "pen"}                 strafschop
  {"i": ..., "n": 3, "pen": 1}           drie doelpunten, waarvan één strafschop
  {"p": "Valk", "f": "ed"}               eigen doelpunt van een tegenstander (in het voordeel van VVV)
en haalt `raw` weg. Namen worden gezocht in de opstelling van het duel, dan bij alle spelers (langste naam eerst).
Wat niet te ontleden is, blijft als {"p": naam} staan (zonder letterlijke zinnen: alleen een naam).
Aangeroepen aan het eind van build_data.py (na de weergavenamen)."""
import difflib, re
import unicodedata

PROZA = re.compile(r"(Stand na|Bijzonderheid|wint\b|verliest|na verlenging|strafschoppen|penalty|rode kaart|gestaakt)", re.I)


def naam_deel(sv):
    """Doelpuntenveld van het clubarchief (lijst, gesplitst op ';;') → het deel met alleen doelpuntenmakers, of None."""
    for x in sv or []:
        x = x.strip()
        if x and x != '--' and not PROZA.search(x):
            x = re.sub(r'(^|\s)\d+\.\s*', ' ', x)        # losse minuut ("22. Maurice Graef 0-1")
            x = re.sub(r'\s\d+\s*-\s*\d+(?=\s|$)', ' ', x)    # tussenstand
            x = re.sub(r'\s+', ' ', x).strip(' -')
            if x: return x
    return None


QUAL = re.compile(r'\s*\((pen\.?|e\.?\s?d\.?|(\d+) goals?(?:,\s*(\d+) pen\.?)?)\)', re.I)


def _kaal(s):
    s = unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9 ]+', ' ', s).strip()


def ontleed(tekst, kandidaten):
    """tekst + [(index, naam)] → lijst of None als er niets bruikbaars in staat."""
    t = re.sub(r'\s+', ' ', tekst or '').strip(' -')
    if not t: return None
    namen = sorted(((i, n) for i, n in kandidaten if n), key=lambda x: -len(x[1]))
    uit, pos = [], 0
    while pos < len(t):
        while pos < len(t) and t[pos] in ' ,;': pos += 1
        if pos >= len(t): break
        rest = t[pos:]
        hit = None
        for i, n in namen:
            if rest.lower().startswith(n.lower()) and (len(rest) == len(n) or not rest[len(n)].isalnum()):
                hit = (i, n); break
        if hit:
            item, pos = {'i': hit[0]}, pos + len(hit[1])
        else:        # naam die niet bij VVV hoort: woorden tot het volgende kenmerk tussen haakjes of het einde
            m = re.match(r'([^()]+?)(?=\s*\(|$)', rest)
            if not m: return None
            naam = m.group(1).strip()
            bijna = [(i, n) for i, n in namen if difflib.SequenceMatcher(None, _kaal(n), _kaal(naam)).ratio() >= 0.9]
            item = {'i': bijna[0][0]} if len(bijna) == 1 else {'p': naam}     # spelvariant (Akkerman/Akkermans)
            pos += m.end()
        q = QUAL.match(t, pos)
        if q:
            pos = q.end()
            k = q.group(1).lower().replace(' ', '')
            if k.startswith('pen'): item['f'] = 'pen'
            elif k.startswith('e'): item['f'] = 'ed'
            else:
                if q.group(2) and int(q.group(2)) > 1: item['n'] = int(q.group(2))
                if q.group(3): item['pen'] = int(q.group(3))     # waarvan zoveel uit een strafschop
        uit.append(item)
    return uit or None


def zet(matches, players):
    """`raw` → `doelpuntenmakers` voor alle duels; geeft (omgezet, met een naam buiten de spelerslijst)."""
    alle = [(i, p['n']) for i, p in enumerate(players)]
    n = los = 0
    for m in matches:
        r = m.pop('raw', None)
        if not r or m.get('ev'): continue          # met scoreverloop is de tekst overbodig
        lu = [(l[0], players[l[0]]['n']) for l in m.get('lu') or []]
        dm = ontleed(r, lu)
        if dm and any('p' in x and x.get('f') != 'ed' for x in dm):   # niet in de opstelling: alle spelers proberen
            dm2 = ontleed(r, lu + alle)
            if dm2: dm = dm2
        if not dm: continue
        m['doelpuntenmakers'] = dm
        n += 1
        los += any('p' in x and x.get('f') != 'ed' for x in dm)
    print(f'doelpuntenmakers (zonder minuten, uit de tekst van het clubarchief): {n} duels, {los} met een naam buiten de spelerslijst')
    return n, los
