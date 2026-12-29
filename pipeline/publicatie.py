"""Publicatiefilter (chat C, besluit Dave 29-12-2026: "verplaats de interne opmerkingen").

De brondata houdt alles; de gepubliceerde bestanden (site/data.json, stats.json, week.json, beelden.json, media.json) krijgen
de tekst zonder interne opmerkingen. `schoon_alles(obj)` past `schoon(tekst)` toe op elke tekst, behalve op sleutels als id,
url en link (zie NIET_SLEUTELS) en op waarden die met http beginnen. Wat het weghaalt:
  - [[intern: ...]] in de brondata (altijd weggelaten; voor losse gevallen);
  - besluiten, opdrachten en bevestigingen van de beheerder met zijn naam ("besluit Dave 13-12-2026", "(bevestigd door Dave)");
  - verwijzingen naar interne bestanden en werkdocumenten ("(docs/antwoorden)", "(Hendrix_19961005_114794.pdf)", "in stadions.json");
  - de vertaalopmerking en een persoons-ID tussen haakjes in notities.
Wat het vervangt: "de (oude) historiesite"/"de oude site" door "het clubarchief" (zoals bij de bronnen), "beheerder" door
"redactie" ("opgave aan de redactie"). Uitleg voor de lezer ("één bron", "koppeling waarschijnlijk, niet rechtstreeks bewezen")
blijft staan. Het filter verandert geen tellingen: het werkt alleen op tekst, na alle berekeningen (zie check.py en test_publicatie.py).
"""
import re

NIET_SLEUTELS = {'id', 'url', 'link', 'src', 'bron_url', 'w', 'wid', 'd', 'b', 'dd', 'dj', 'i', 'pid', 'f', 'c', 'bestand', 'pad',
                 'thumb', 'img', 'foto', 'logo', 'video', 'poster', 'n', 'p'}
# namen van spelers en clubmensen met de voornaam Dave blijven altijd staan (Dave Eveleens, Dave Bulthuis, ...)
DATUM = r'\d{1,2}-\d{1,2}-\d{4}'
_DV = (r'(?:(?:een\s+)?(?:besluit|beslissing|opdracht|aanwijzing|akkoord|opgave|wens|bevestiging)(?:\s+van)?|bevestigd\s+door|beslist\s+door)'
       r'\s+Dave(?:\s+' + DATUM + r'|\s*\(' + DATUM + r'\))?')
_REGELS = [
    (re.compile(r'\s*\[\[intern:.*?\]\]', re.S), ''),
    # werkdocumenten en bestandsnamen
    (re.compile(r'[;,]?\s*(?:rest)?onderzoek(?:\s+personen)?\s+' + DATUM + r'\s*\(docs/[^)]*\)'), ''),
    (re.compile(r'\s*\(docs/[^)]*\)'), ''),
    (re.compile(r'\s*\([^()]*\.pdf\)'), ''),
    (re.compile(r'\s+in\s+[\w/.-]+\.(?:json|txt|py|tsv)\b'), ''),
    # veldnamen van de brondata in een notitie ("In `pen` dus 3-0.")
    (re.compile(r'\s*In `pen` dus (\d+-\d+)\.'), r' Strafschoppen \1.'),
    (re.compile(r'\s*In `pen` staat de beslissende derde serie\.'), ' De strafschoppenstand is die van de derde serie.'),
    (re.compile(r'\bna het besluit van ' + DATUM + r'\s*\(([^()]+)\)'), r'na de keuze voor \1'),
    # vertaalopmerking en persoons-ID tussen haakjes
    (re.compile(r'\s*\([^()]*(?:Duitse en Engelse vertaling|in het Duits en Engels)[^()]*\)'), ''),
    # de redactie (beheerder) zonder naam
    (re.compile(r'\bis\s+een\s+besluit\s+van\s+Dave(?:\s+' + DATUM + r'|\s*\(' + DATUM + r'\))?'), 'is een keuze van de redactie'),
    (re.compile(r'\(\s*open punt voor Dave:\s*'), '(open punt: '),
    (re.compile(r'\s*\(Dave bekijkt ze\)'), ''),
    (re.compile(r'\s*\(Dave\)'), ''),
    (re.compile(r'\bbevestigd\s+door\s+Dave\b(?!\s*\(?\d)'), 'bevestigd'),
    (re.compile(r'\s*(?:[;,]\s*)?\b[Pp]ublicatie\s+op\s+' + _DV + r'\.?'), ''),
    # besluit Dave <datum> als geheel weg, met haakjes en leestekens
    (re.compile(r'\(\s*' + _DV + r'\s*\)'), ''),
    (re.compile(r'\(\s*' + _DV + r'\s*[;:,]\s*'), '('),
    (re.compile(r'\s*[;,]\s*' + _DV + r'(?=\s*(?:[).;:]|$))'), ''),
    (re.compile(r'\s+(?:op|bij|na|volgens)\s+' + _DV), ''),
    (re.compile(r'(?:(?<=^)|(?<=[.!?]\s))' + _DV + r'\s*(?:[.:;,]\s*|$)', re.I), ''),
    (re.compile(r'\s*' + _DV), ''),
    # beheerder → redactie
    (re.compile(r'\(\s*wens\s+beheerder(?:\s+' + DATUM + r')?\s*\)'), ''),
    (re.compile(r'\bopgave\s+(?:van\s+de\s+)?beheerder\b'), 'opgave aan de redactie'),
    (re.compile(r'\b(aangeleverd|opgegeven|ingestuurd|gemeld)\s+door\s+de\s+beheerder\b'), r'\1 aan de redactie'),
    (re.compile(r'^beheerder\b'), 'opgave aan de redactie'),
    (re.compile(r'\bde\s+beheerder\b'), 'de redactie'),
    (re.compile(r'\bbeheerder\b'), 'redactie'),
    # oude site → clubarchief
    (re.compile(r'Clubarchief VVV-Venlo \(historiesite\)'), 'Clubarchief VVV-Venlo'),
    (re.compile(r'\b[Oo]p\s+de\s+(?:oude\s+)?historiesite\b'), 'In het clubarchief'),
    (re.compile(r'\b[Dd]e\s+oude\s+(?:historie)?site\b|\b[Dd]e\s+historiesite\b'), 'het clubarchief'),
    (re.compile(r'\b(?:oude\s+)?historiesite\b|\boude\s+site\b'), 'clubarchief'),
]
_NETJES = [
    (re.compile(r'\(\s*[;:,]?\s*\)'), ''),
    (re.compile(r'\(\s*[;:,]\s*'), '('),
    (re.compile(r'\s*[;:,]\s*\)'), ')'),
    (re.compile(r'\s+([,.;:)])'), r'\1'),
    (re.compile(r'([;,:])\s*([;,.])'), r'\2'),
    (re.compile(r'\.\s*\.(?!\.)'), '.'),
    (re.compile(r'[ \t]{2,}'), ' '),
    (re.compile(r'^\s*[;,.:]\s*'), ''),
    (re.compile(r'\s*[;,:]\s*$'), ''),
]


IDS = set()   # persoons-ID's; een ID tussen haakjes in een notitie verdwijnt (zet build_data.py / zet_ids)


def zet_ids(ids):
    IDS.clear(); IDS.update(ids)


_ID_HAAKJES = re.compile(r'\s*\(([a-z0-9]+(?:-[a-z0-9]+)+)\)')


def _hoofdletter(oud, nieuw):
    """Begon de oude tekst met een hoofdletter of na een weggehaalde zin, dan de nieuwe ook."""
    if nieuw and oud[:1].isupper() and nieuw[:1].islower(): return nieuw[0].upper() + nieuw[1:]
    return nieuw


def _zinnen_hoofdletter(t):
    return re.sub(r'([.!?]\s+)([a-z])', lambda m: m.group(1) + m.group(2).upper(), t)


def _dubbel_weg(t):
    """Gelijke opeenvolgende delen tussen puntkomma's maar één keer ('alleen de OCR-tekst gelezen; alleen de OCR-tekst gelezen')."""
    delen = t.split('; ')
    uit = [x for i, x in enumerate(delen) if x.strip() and x not in delen[:i]]
    return '; '.join(uit)


def schoon(t):
    """Tekst zonder interne opmerkingen (zie de uitleg bovenaan)."""
    if not isinstance(t, str) or not t or t.startswith(('http://', 'https://')): return t
    n = t
    for r, v in _REGELS: n = r.sub(v, n)
    if IDS: n = _ID_HAAKJES.sub(lambda m: '' if m.group(1) in IDS else m.group(0), n)
    if n == t: return t
    for _ in range(2):
        for r, v in _NETJES: n = r.sub(v, n)
    n = _dubbel_weg(n.strip())
    zin_weg = re.search(r'(?:^|[.!?]\s)' + _DV, t, re.I)
    n = _hoofdletter(t, n)
    if zin_weg: n = _zinnen_hoofdletter(n)
    if t.rstrip().endswith('.') and n and not n.endswith(('.', '!', '?', ')')): n += '.'
    return n


def publiceer(o, naam, ids=None):
    """Voor de bouwscripts: schoon_alles op een heel bestand, met een regel per bestand in de bouwlog."""
    from collections import Counter
    if ids is not None: zet_ids(ids)
    tel = Counter(); uit = schoon_alles(o, tel=tel)
    print(f'publicatie {naam}: {sum(tel.values())} teksten zonder interne opmerkingen', dict(tel.most_common(6)) if tel else '')
    return uit


def schoon_alles(o, sleutel=None, tel=None):
    """Kopie van o met schoon() op elke tekst (niet op NIET_SLEUTELS). tel: Counter voor sleutel → aantal gewijzigd."""
    if isinstance(o, dict): return {k: schoon_alles(v, k, tel) for k, v in o.items()}
    if isinstance(o, list): return [schoon_alles(v, sleutel, tel) for v in o]
    if isinstance(o, str) and sleutel not in NIET_SLEUTELS:
        n = schoon(o)
        if o and not n: n = 'Uitgezocht door de redactie.'   # nooit een tekst die leeg wordt: een frontend toetst op aanwezigheid
        if n != o and tel is not None: tel[sleutel] += 1
        return n
    return o


# voor check.py: wat er na het filter niet meer in een gepubliceerd bestand mag staan
INTERN = re.compile(r'\bbesluit\s+(?:van\s+)?Dave\b|\b(?:door|voor|aan|van)\s+Dave\b(?!\s+[A-Z])|\(Dave\)|\bbeheerder\b|historiesite|'
                    r'\boude\s+site\b|\[\[intern|\bdocs/|`\w+`|\w_\d{8}_\d+\.pdf|\b[\w-]+\.(?:json|py|tsv)\b|Duitse en Engelse vertaling', re.I)


def interne_resten(o, sleutel=None, pad='', uit=None):
    """[(pad, tekst)] van teksten die na het filter nog een interne term bevatten."""
    uit = [] if uit is None else uit
    if isinstance(o, dict):
        for k, v in o.items(): interne_resten(v, k, f'{pad}.{k}' if pad else k, uit)
    elif isinstance(o, list):
        for v in o: interne_resten(v, sleutel, pad + '[]', uit)
    elif isinstance(o, str) and sleutel not in NIET_SLEUTELS and not o.startswith(('http://', 'https://')):
        if INTERN.search(o): uit.append((pad, o))
    return uit
