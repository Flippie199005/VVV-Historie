"""Besloten oefenduels (chat C; verzoek Dave 24-12-2026: "wedstrijden die besloten zijn bij toeschouwers zetten Besloten").

Bron: de opgeslagen Wikipedia-seizoenspagina's (pipeline/wikipedia/, opgehaald door scripts/wikipedia_ophalen.py). Een
oefenduel in de sectie Oefenwedstrijden met toeschouwers "0 (niet toegankelijk voor publiek)" of "0 (besloten)" krijgt
besloten: true en src.besloten = de pagina. Koppelen op datum + tegenstander zoals oefenduels_invoeren.bekend (lijkt de naam,
of is het het enige oefenduel van die dag). Geen duel gevonden (bijv. afgelast) → overslaan en melden; een duel met een
toeschouwersaantal > 0 → niet markeren en melden. `a` blijft leeg: tellingen en gemiddelden veranderen niet.
Anders dan zonder_publiek (officiële duels in de coronatijd); een oefenduel uit die tijd dat Wikipedia besloten noemt, wordt
wel besloten. Nieuwe seizoenspagina's worden bij elke bouw meegenomen, dus ook nieuwe oefenduels uit oefenduels_invoeren.py.
Wordt aangeroepen aan het eind van beheer_laag.toepassen()."""
import glob, os, re
import wikipedia as wp
import oefenduels_invoeren as oi

HERE = os.path.dirname(os.path.abspath(__file__))
BESLOTEN = re.compile(r'^\s*0\s*\((niet toegankelijk voor publiek|besloten)\)', re.I)


def uit_pagina(tekst):
    """Wikitekst van een seizoenspagina → [(datum, tegenstander)] van de besloten oefenduels."""
    uit = []
    for p in oi.oefentabel(tekst):
        if not BESLOTEN.match(wp._ontlink(p.get('toeschouwers') or '')): continue
        datum = wp._datum(p.get('datum') or '')
        o, _ = oi.tegenstander(p)
        if datum and o: uit.append((datum, o))
    return uit


def markeer(_d, paginas=None, stil=False):
    """→ (gemarkeerd, meldingen). paginas: {url: tekst} (tests); standaard alle opgeslagen seizoenspagina's."""
    if paginas is None:
        paginas = {}
        for pad in sorted(glob.glob(os.path.join(HERE, 'wikipedia', '*seizoen*.txt'))):
            t = open(pad, encoding='utf-8').read()
            paginas[t.split('\n', 1)[0].replace('# bron: ', '').strip() if t.startswith('# bron:') else os.path.basename(pad)] = t
    n, meld = 0, []
    for url, tekst in paginas.items():
        for datum, o in uit_pagina(tekst):
            dag = [m for m in _d['matches'] if m['d'] == datum and m.get('c') == 'V']
            ms = [m for m in dag if oi._lijkt(m['o'], o)] or (dag if len(dag) == 1 else [])
            if len(ms) != 1:
                meld.append(f'{datum} {o}: geen (eenduidig) oefenduel in data.json; overgeslagen'); continue
            m = ms[0]
            if m.get('a'):
                meld.append(f"{datum} {o}: Wikipedia zegt besloten, maar het duel heeft {m['a']} toeschouwers; niet gemarkeerd"); continue
            if not m.get('besloten'): n += 1
            m['besloten'] = True
            m.setdefault('src', {})['besloten'] = url
    if not stil:
        print('besloten oefenduels:', n)
        for x in meld: print('  let op (besloten):', x)
    return n, meld
