"""Test van controle_va.py (controleronde voetbalarchieven.nl) met een vaste html-uitsnede, geen netwerk.
Draaien: python3 pipeline/test_controle_va.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import controle_va as c
import gezag as gz

fouten = []
def eis(naam, ok, extra=''):
    print(('ok   ' if ok else 'FOUT ') + naam + (f'  {extra}' if not ok else ''))
    if not ok: fouten.append(naam)

# uitsnede van https://www.voetbalarchieven.nl/competitie/eerste-divisie-2026-2027/ (20-12-2026); de rij van 19/12 is verzonnen
HTML = """<table><tbody class="row-striping row-hover">
<tr class="row-2"> <td class="column-1"></td><td class="column-2">1</td><td class="column-3">07/08/2026</td><td class="column-4">Vitesse</td><td class="column-5">RKC Waalwijk</td><td class="column-6">1-1</td><td class="column-7">Gerrets</td><td class="column-8">16.698</td><td class="column-9">1-0 Naoufal Bannis, 1-1 Finn Stokkers (pen); R: <br /> Connor van den Berg (Vit)</td> </tr>
<tr class="row-3"> <td class="column-1"></td><td class="column-2">1</td><td class="column-3">07/08/2026</td><td class="column-4">VVV-Venlo</td><td class="column-5">Heracles Almelo</td><td class="column-6">3-4</td><td class="column-7">Vd Kerkhof</td><td class="column-8">6.309</td><td class="column-9">0-1 Tristan van Gilst (pen), 0-2 David Vicente, 0-3 <br /> Jean-Paul N'Djoli, 1-3 en 2-3 Dean Zandbergen, <br /> 3-3 Devy Hendrix, 3-4 Jean-Paul N'Djoli</td> </tr>
<tr class="row-200"> <td class="column-1"></td><td class="column-2">20</td><td class="column-3">19/12/2026</td><td class="column-4">VVV-Venlo</td><td class="column-5">Jong FC Utrecht</td><td class="column-6">2-3</td><td class="column-7">Gerrets</td><td class="column-8">4.934</td><td class="column-9">1-0 Alex Schalk, 1-1 Ghaddari, 1-2 Sbai, 2-2 Alex Schalk, 2-3 Van Ommeren; R: Jan Jansen (VVV)</td> </tr>
<tr class="row-201"> <td class="column-1"></td><td class="column-2">20</td><td class="column-3">21/12/2026</td><td class="column-4">Jong PSV</td><td class="column-5">FC Eindhoven</td><td class="column-6"></td><td class="column-7"></td><td class="column-8"></td><td class="column-9"></td> </tr>
</tbody></table>"""
rijen = c.lees_pagina(HTML)
eis('pagina: vier rijen, lege rij zonder uitslag', len(rijen) == 4 and rijen[3]['uitslag'] is None, rijen)
eis('pagina: toeschouwers zonder punt', rijen[1]['a'] == 6309 and rijen[1]['rf'] == 'Vd Kerkhof')
g, r = c.lees_details(rijen[1]['details'])
eis('details: "1-3 en 2-3" = twee doelpunten', [x[:2] for x in g] == [(0, 1), (0, 2), (0, 3), (1, 3), (2, 3), (3, 3), (3, 4)], g)
eis('details: strafschop herkend', g[0][3] == 'pen' and g[0][2] == 'Tristan van Gilst')
g2, r2 = c.lees_details(rijen[0]['details'])
eis('details: rode kaart met club', r2 == [('Connor van den Berg', 'Vit')], r2)
eis('naam: kleine spellingsvariant telt als gelijk', c.zelfde_naam('Devy Hendrix', 'Devy Hendrikx') and not c.zelfde_naam('Jansen', 'Pietersen'))

P = [{'n': 'Alex Schalk', 'id': 'alex-schalk'}, {'n': 'Jan Jansen', 'id': 'jan-jansen'}]
m = {'d': '2026-12-19', 'o': 'Jong FC Utrecht', 'h': 1, 'gf': 2, 'ga': 3, 'a': 4934, 'rf': 'Laurens Gerrets', 'wid': '2026-12-19',
     'ev': [{'m': '2', 'v': 1, 'i': 0}, {'m': '46', 'v': 0, 'p': 'Massien Ghaddari'}, {'m': '49', 'v': 0, 'p': 'Yousri Sbai'},
            {'m': '60', 'v': 1, 'i': 0}, {'m': '70', 'v': 0, 'p': 'Jaygo van Ommeren'}],
     'cd': [{'m': '80', 'v': 1, 'k': 'r', 'i': 1}]}
eis('rij: duel van VVV gevonden', c.zoek_rij(rijen, m) is rijen[2])
rij = c.zoek_rij(rijen, m)
sleutel = gz.kaart_sleutel({'m': '80', 'v': 1, 'k': 'r', 'id': 'jan-jansen'})
laag = [{'velden': {'a': 4934, 'cd': []}, 'gezag': {'a': 'bron', 'cd': 'bron'},
         'waarnemingen': {'a': [{'bron': 'ESPN', 'w': 4934}], 'cd': [{'bron': 'ESPN', 'w': [sleutel]}]}}]
wn, meld, bev = c.controleer(m, rij, P, laag)
eis('controle: alles gelijk, geen melding', meld == [], meld)
eis('controle: toeschouwers als waarneming (veld uit bronnen, maar één bron)', wn.get('a') == [{'bron': 'voetbalarchieven.nl', 'w': 4934}], wn)
eis('controle: rode kaart als deelwaarneming met de sleutel van de site', wn.get('cd') == [{'bron': 'voetbalarchieven.nl', 'w': [sleutel], 'deel': True}], wn)
eis('controle: bevestigt', set(bev) == {'uitslag', 'toeschouwers', 'scheidsrechter', 'doelpunten', 'kaarten'}, bev)
laag2 = [{'velden': {'a': 4934}, 'gezag': {'a': 'bron'}, 'waarnemingen': {'a': [{'bron': 'ESPN', 'w': 4934}, {'bron': 'club', 'w': 4934}]}}]
wn2, _, _ = c.controleer(m, rij, P, laag2)
eis('controle: al twee bronnen gelijk → geen waarneming (geen spam)', 'a' not in wn2, wn2)
laag3 = [{'velden': {'a': 4934}, 'gezag': {'a': 'dave'}}]
wn3, _, _ = c.controleer(m, rij, P, laag3)
eis('controle: veld van Dave → geen waarneming', wn3 == {}, wn3)
m4 = dict(m, rf='Kevin Blom', a=5000)
wn4, meld4, _ = c.controleer(m4, rij, P, [])
eis('controle: andere scheidsrechter en toeschouwers → melding, geen waarneming buiten de laag',
    any('scheidsrechter' in x for x in meld4) and any('toeschouwers' in x for x in meld4) and wn4 == {}, (meld4, wn4))
m5 = dict(m, gf=3)
_, meld5, bev5 = c.controleer(m5, rij, P, laag)
eis('controle: andere uitslag → alleen die melding', len(meld5) == 1 and 'uitslag' in meld5[0] and bev5 == [], meld5)

print('alles ok' if not fouten else f'{len(fouten)} fout(en)')
sys.exit(1 if fouten else 0)
