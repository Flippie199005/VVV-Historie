"""Test van de clubverslag-parser (wedstrijd_invoeren.club_parse) op de vaste opmaak van vvv-venlo.nl/nieuws.
Draaien: python3 pipeline/test_club.py   (geen netwerk nodig)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wedstrijd_invoeren as w

fouten = []
def eis(naam, ok, extra=''):
    print(('ok   ' if ok else 'FOUT ') + naam + (f'  {extra}' if not ok else ''))
    if not ok: fouten.append(naam)

ALMERE = """Vrijdag 11 December 2026
VVV-Venlo lijdt ruime nederlaag tegen Almere City
Almere City – VVV-Venlo: 6-2 (2-1)
11. Edhy Zuliani 0-1
19. Marley Dors 1-1
40. Ferdy Druijf 2-1
48. Emanuel Poku 3-1
61. Marley Dors 4-1
81. Olivier de Nijs 5-1
88. Jamie Jacobs 6-1
90+2. Edhy Zulinani 6-2
Opstelling VVV-Venlo: Raf Vullers; Youri Schoonderwaldt, Jordy de Wijs, Sven Kum, Tim Hoeben (59. Luis Görlich); Mike Wesseling, Devy Hendrix (74. Devy Hendrikx), Joel Cotterill; Edhy Zuliani, Pepijn Vleeshouwers (46. Nico Voeten (80. Piet Pietersen)), Ruben Roosken""".split('\n')

r = w.club_parse(ALMERE, 'https://www.vvv-venlo.nl/nieuws/x', 'titel')
eis('kop herkend', r is not None)
eis('uit, 6-2, rust 2-1', r and (r['vvv_thuis'], r['thuis'], r['uit'], r['ht']) == (False, 6, 2, (2, 1)))
eis('8 doelpunten, VVV scoort bij 11 en 90+2', r and len(r['goals']) == 8 and [g['vvv'] for g in r['goals']] == [True] + [False] * 6 + [True])
eis('minuut 90+2 = 92', r and r['goals'][-1]['m'] == (None, 92))
eis('11 basisspelers', r and len(r['basis']) == 11, r and len(r['basis']))
eis('wissels met geneste invaller', r and [(x['m'][1], x['in'], x['uit']) for x in r['wissels']] ==
    [(59, 'Luis Görlich', 'Tim Hoeben'), (74, 'Devy Hendrikx', 'Devy Hendrix'), (46, 'Nico Voeten', 'Pepijn Vleeshouwers'), (80, 'Piet Pietersen', 'Nico Voeten')],
    r and [(x['m'][1], x['in'], x['uit']) for x in r['wissels']])

RKC = """Zaterdag 5 December 2026
VVV-Venlo – RKC Waalwijk: 0-3 (0-1)
24. Jordy de Wijs 0-1
55. Kaj Sierhuis 0-2
70. Kaj Sierhuis 0-3
Opstelling VVV-Venlo: Raf Vullers; Youri Schoonderwaldt, Sven Kum, Tim Hoeben, Joel Cotterill; Mike Wesseling, Devy Hendrikx, Luis Görlich; Edhy Zuliani, Pepijn Vleeshouwers, Ruben Roosken (74. Devy Hendrikx)""".split('\n')
r = w.club_parse(RKC, 'u')
eis('thuisduel 0-3: tegenstander scoort', r and r['vvv_thuis'] and [g['vvv'] for g in r['goals']] == [False] * 3)

eis('stand loopt niet op → None', w.club_parse(['A – VVV-Venlo: 1-1', '10. X 1-0', '20. Y 1-2'], 'u') is None)
eis('eindstand ≠ doelpuntenlijst → None', w.club_parse(['A – VVV-Venlo: 2-0', '10. X 1-0'], 'u') is None)
eis('geen VVV in de kop → None', w.club_parse(['A – B: 1-0', '10. X 1-0'], 'u') is None)
eis('geen kopregel → None', w.club_parse(['Gewoon nieuws zonder uitslag'], 'u') is None)
eis('0-0 zonder doelpunten', (w.club_parse(['VVV-Venlo – Roda JC: 0-0 (0-0)'], 'u') or {}).get('goals') == [])
# aanvullen met Wikipedia: meerdere pogingen zolang toeschouwers of scheidsrechter ontbreken
import aftrap
from datetime import datetime
nu = datetime(2026, 12, 12, 10, 5, tzinfo=aftrap.TZ)
def rijen(n, status='verwerkt'):
    r = [{'id': 'w1', 'type': 'nieuwe_wedstrijd', 'door': 'automatisch', 'status': 'verwerkt', 'doel': '2026-12-11|Almere City FC',
          'bronnen': [{'naam': f'{aftrap.CLUB_BRON} – verslag'}]}]
    return {'wijzigingen': r + [{'id': f'w{i + 2}', 'type': 'wedstrijd', 'door': 'automatisch', 'status': status, 'doel': '2026-12-11'} for i in range(n)]}
def duel(**v): return {'matches': [dict({'d': '2026-12-11', 'o': 'Almere City FC', 'wid': '2026-12-11'}, **v)]}
eis('aanvullen: nog geen aanvulling → ja', len(aftrap.aanvullend(duel(), rijen(0), nu)) == 1)
eis('aanvullen: één aanvulling, toeschouwers en scheidsrechter gevuld → klaar', aftrap.aanvullend(duel(a=3000, rf='X'), rijen(1), nu) == [])
eis('aanvullen: één aanvulling, scheidsrechter nog leeg → opnieuw', len(aftrap.aanvullend(duel(a=3000), rijen(1), nu)) == 1)
eis('aanvullen: drie aanvullingen gehad → stop', aftrap.aanvullend(duel(a=3000), rijen(3), nu) == [])
eis('aanvullen: te laat (meer dan drie dagen) → stop', aftrap.aanvullend(duel(), rijen(0), datetime(2026, 12, 15, 10, 5, tzinfo=aftrap.TZ)) == [])
eis('aanvullen: buiten het eerste kwartier → niets', aftrap.aanvullend(duel(), rijen(0), datetime(2026, 12, 12, 10, 30, tzinfo=aftrap.TZ)) == [])
sys.exit(1 if fouten else 0)
