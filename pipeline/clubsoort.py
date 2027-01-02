"""Soort club (besluit Dave 2-1-2027, chat C): moederclub van een jeugd-, jong-, U23-, tweede of reserve-elftal.

Jong X, X U19/U21/U23, X II, X 2, X 2 (plaats) → X (plaats) of X, als dat een tegenstander is. Gebruikt door build_data.py
(soort van de moederclub overnemen) en build_controle.py (lijst zonder soort: bij welke club de soort in te vullen is).
"""
import re

_REGELS = ((r'^Jong (.+)$', r'\1'), (r'^(.+) U\d\d$', r'\1'), (r'^(.+) II$', r'\1'),
           (r'^(.+) 2 (\(.+\))$', r'\1 \2'), (r'^(.+) 2 \(.+\)$', r'\1'), (r'^(.+) 2$', r'\1'))
GECOMBINEERD = re.compile(r'comb|combinatie|elftal|selectie|streek|team\b|/', re.I)


def moeder_van(n, tegen, naam=lambda x: x):
    """Moederclub van elftal n (een naam uit tegen, na naam()), of None."""
    for p, r in _REGELS:
        if re.match(p, n):
            x = naam(re.sub(p, r, n))
            if x in tegen and x != n: return x
    return None
