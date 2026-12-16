"""Eén plek voor de regel waarmee een wedstrijdnotitie een verlenging noemt (build_stats.py en scripts/check.py)."""
import re

# Alleen het losse woord "verlenging" (niet na "geen"/"zonder") of het losse "n.v." in kleine letters; "K.N.V.B." telt niet.
VERLENGING_NOTITIE = re.compile(r"(?<![\w.])(?-i:n\.v\.)(?!\w)|(?<!geen )(?<!zonder )\bverlenging", re.I)


def noemt_verlenging(notitie):
    return bool(VERLENGING_NOTITIE.search(notitie or ''))
