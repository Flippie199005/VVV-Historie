"""Herkomst van een bron voor de twee-bronnenregel (chat C, besluit 29-12-2026).

Twee onafhankelijke bronnen: alle Wikipedia-artikelen (elke taal; de naam begint met "Wikipedia") zijn samen één herkomst,
per onderdeel (uitslag, doelpunten, opstelling, ...). Ze blijven allebei in de bronnenlijst staan; alleen de telling in
`broncontrole` (en het filter "nog niet door twee bronnen bevestigd", CONTROLE.md, SEIZOENSTATUS.md) telt ze één keer.
"""
import collections


def herkomst(naam):
    naam = str(naam or '')
    return 'Wikipedia' if naam.startswith('Wikipedia') else naam


def tel_per_veld(bronnen):
    """{veld: aantal verschillende herkomsten met dat veld} voor een bronnenlijst [{naam, velden}]."""
    per = collections.defaultdict(set)
    for e in bronnen:
        for v in e.get('velden') or []: per[v].add(herkomst(e.get('naam')))
    return collections.Counter({v: len(h) for v, h in per.items()})
