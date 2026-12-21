"""Scheidsrechter uit Wikipedia overnemen waar `rf` leeg is (chat C; besluit Dave 21-12-2026: "bouwscript mag
scheidsrechter overnemen"; voor de scheidsrechter is één bron genoeg, AFSPRAKEN).

build_data.py roept vul(m, w, bekend) aan bij het vergelijken met de Wikipedia-wedstrijdtabellen (pipeline/wikipedia.py),
vóór de bronnenlijst. Alleen officiële profduels (c ≠ V, geen amateurduel) zonder `rf`; een bestaande `rf` blijft altijd
staan (een afwijking wordt een verschil in de bronnenlijst). Naam: de volledige naam uit de link (`scheidsrechter_vol`, de
hoofdscheidsrechter; een vervanger na een wissel telt niet). Zonder bruikbare link alleen als de achternaam eenduidig
bij één scheidsrechter hoort die al in de data staat (`bekend`). src.rf = "Wikipedia".
"""
import collections
import wikipedia as _wiki

SRC = 'Wikipedia'


def bekende(matches):
    """achternaam -> set van volledige scheidsrechtersnamen in de officiële profduels."""
    idx = collections.defaultdict(set)
    for m in matches:
        if m.get('rf') and m.get('tp') != 'A' and m.get('c') != 'V':
            idx[_wiki.achternaam(m['rf'])].add(m['rf'])
    return idx


def vul(m, w, bekend):
    if m.get('rf') or m.get('c') == 'V' or m.get('tp') == 'A' or not w.get('scheidsrechter'):
        return False
    naam = w.get('scheidsrechter_vol')
    if not naam:
        kand = bekend.get(_wiki.achternaam(w['scheidsrechter'])) or set()
        if len(kand) != 1: return False
        naam = next(iter(kand))
    m['rf'] = naam
    m.setdefault('src', {})['rf'] = SRC
    return True
