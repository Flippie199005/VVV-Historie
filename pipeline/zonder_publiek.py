"""Officiële profduels zonder publiek (chat C; besluit Dave 21-12-2026: "de 44 corona mag markeer zonder publiek").

Tijdens de coronamaatregelen speelde VVV zonder toeschouwers: het hele seizoen 2020-21 (vanaf 3-10-2020, ook de
beker) en de tweede lockdown 14-11-2021 t/m 21-01-2022. De bronnen geven daar 0 toeschouwers. Officiële duels
(c ≠ V, geen amateurduel) in die periodes zonder aantal krijgen a = 0 en zonder_publiek = "coronamaatregelen".
Een duel met wel publiek (VVV – Sparta 24-4-2021, proefevent met 2.000 man) houdt zijn aantal. Oefenduels blijven
ongemoeid (geen bron voor hun publiek). Wordt aangeroepen aan het eind van beheer_laag.toepassen(), dus na
Daves invoer: geeft Dave of een bron een aantal, dan vervalt de markering.
"""
PERIODES = [('2020-10-03', '2021-05-16'), ('2021-11-14', '2022-01-21')]
REDEN = 'coronamaatregelen'


def in_periode(d):
    return any(van <= d <= tot for van, tot in PERIODES)


def markeer(_d):
    n = 0
    for m in _d['matches']:
        if m.get('c') == 'V' or m.get('tp') == 'A' or not in_periode(m.get('d', '')):
            continue
        if m.get('a'):
            m.pop('zonder_publiek', None)
            continue
        m['a'] = 0
        m['zonder_publiek'] = REDEN
        n += 1
    print('zonder publiek (coronamaatregelen):', n)
    return n
