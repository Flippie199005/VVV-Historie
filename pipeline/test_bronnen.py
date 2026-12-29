"""Test van gezag en de twee-bronnenregel (pipeline/gezag.py), de herkomst van wachtrij-items (verwerk_wachtrij.herbereken_gezag)
en het vastleggen van waarnemingen bij de automatische invoer (wedstrijd_invoeren.samenvoegen). Geen netwerk nodig.
Draaien: python3 pipeline/test_bronnen.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gezag as g
import verwerk_wachtrij as vw
import wedstrijd_invoeren as wi

fouten = []
def eis(naam, ok, extra=''):
    print(('ok   ' if ok else 'FOUT ') + naam + (f'  {extra}' if not ok else ''))
    if not ok: fouten.append(naam)

W = lambda *x: [{'bron': f'b{i}', 'w': v} for i, v in enumerate(x)]
# gezag van een item
eis('gezag: beheerscherm (naam) = dave', g.gezag_van({'door': 'Dave'}) == 'dave' and g.gezag_van({'door': 'Dave Joosten'}) == 'dave')
eis('gezag: automatisch = bron', g.gezag_van({'door': 'automatisch'}) == 'bron')
eis('gezag: chat = bron, met besluit_dave = dave', g.gezag_van({'door': 'chat C'}) == 'bron' and g.gezag_van({'door': 'chat C', 'besluit_dave': True}) == 'dave')
eis('gezag: uitdrukkelijk gezag wint', g.gezag_van({'door': 'automatisch', 'gezag': 'dave'}) == 'dave')
# twee-bronnenregel, één getal
eis('twee bronnen tegen één: andere waarde wint', g.besluit_getal(40, W(40, 38, 38)) == (38, 'twee_bronnen'))
eis('item bevestigd door twee, één afwijkende bron: blijft', g.besluit_getal(38, W(38, 38, 40)) == (38, None))
eis('één tegen één: onbeslist', g.besluit_getal(38, W(38, 40)) == (38, 'onbeslist'))
eis('twee tegen twee: onbeslist', g.besluit_getal(38, W(38, 38, 40, 40)) == (38, 'onbeslist'))
eis('zonder waarnemingen: niets te beslissen', g.besluit_getal(38, [], 2) == (38, None))
# doelpuntminuten (Almere: club 40/81/88, ESPN en Wikipedia 38/80/87)
ev, wijz = g.besluit_ev([{'m': '40'}, {'m': '81'}, {'m': '88'}], [{'bron': 'E', 'w': [38, 80, 87]}, {'bron': 'W', 'w': [38, 80, 87]}, {'bron': 'C', 'w': [40, 81, 88]}], 1)
eis('ev: twee bronnen verbeteren alle drie de minuten', [x['m'] for x in ev] == ['38', '80', '87'] and len(wijz) == 3)
ev, wijz = g.besluit_ev([{'m': 38}, {'m': '90+2'}], [{'bron': 'E', 'w': [38, 92]}, {'bron': 'W', 'w': [38, 92]}], 2)
eis('ev: minuut met extra tijd blijft staan', [x['m'] for x in ev] == [38, '90+2'] and not wijz)
ev, wijz = g.besluit_ev([{'m': 38}], [{'bron': 'E', 'w': [38, 50]}, {'bron': 'W', 'w': [40, 50]}], 1)
eis('ev: bron met een ander aantal doelpunten telt niet mee', [x['m'] for x in ev] == [38] and wijz == [])
eis('waarnemingen: onbekend veld wordt afgewezen', g.check_waarnemingen({'xx': []}) is not None)
eis('waarnemingen: geldig', g.check_waarnemingen({'a': [{'bron': 'ESPN', 'w': 3000}], 'ev': [{'bron': 'ESPN', 'w': [11, 90]}]}) is None)
eis('waarnemingen: negatief aantal wordt afgewezen', g.check_waarnemingen({'a': [{'bron': 'ESPN', 'w': -1}]}) is not None)
# gezag per veld uit de items (herbereken_gezag): een later item bepaalt het veld, een overgeslagen veld telt niet
items = [{'id': 'w1', 'door': 'automatisch', 'velden': {'ev': [], 'a': 1}, 'waarnemingen': {'a': [{'bron': 'E', 'w': 1}]}},
         {'id': 'w2', 'door': 'chat C', 'besluit_dave': True, 'velden': {'a': 2}},
         {'id': 'w3', 'door': 'automatisch', 'velden': {'a': 3, 'rf': 'X'}, 'overgeslagen': ['a'], 'waarnemingen': {'a': [{'bron': 'F', 'w': 3}]}}]
laag = {'wedstrijden': {'2026-12-11|X': {'wijzigingen': ['w1', 'w2', 'w3']}}, 'nieuwe_wedstrijden': {}}
vw.herbereken_gezag(laag, items)
r = laag['wedstrijden']['2026-12-11|X']
eis('gezag per veld: a blijft dave na een overgeslagen bron-item', r['gezag'] == {'ev': 'bron', 'a': 'dave', 'rf': 'bron'}, r['gezag'])
eis('waarnemingen van alle items samengevoegd', [x['bron'] for x in r['waarnemingen']['a']] == ['E', 'F'])
# automatische invoer: waarnemingen van ESPN en het clubverslag, minuut 2 minuten anders → ESPN voorlopig
class Pers:
    P = {}; nieuw = {}
    def zoek(self, n): return None
fix = {'d': '2026-12-11', 'o': 'Almere City FC', 'h': 0, 'c': 'C', 't': '20:00', 'n': 'Almere City - VVV-Venlo'}
espn_g = lambda m, v, n: {'m': (str(m), m), 'naam': n, 'vvv': v, 'f': None}
club_g = lambda m, v, n: {'m': (None, m), 'naam': n, 'vvv': v, 'f': None}
e = {'vvv_thuis': False, 'thuis': 2, 'uit': 1, 'ht': (2, 0), 'a': 3281, 'rf': None, 'url': 'u', 'bron': 'ESPN', 'kaarten': [], 'wissels': [], 'basis': [],
     'goals': [espn_g(11, True, 'Edhy Zuliani'), espn_g(19, False, 'Marley Dors'), espn_g(38, False, 'Ferdy Druijf')]}
c = {'vvv_thuis': False, 'thuis': 2, 'uit': 1, 'ht': (2, 0), 'a': 3300, 'rf': None, 'url': 'https://x/nieuws/y', 'bron': 'vvv-venlo.nl', 'titel': 't', 'kaarten': [], 'wissels': [], 'basis': [],
     'goals': [club_g(11, True, 'Edhy Zuliani'), club_g(19, False, 'Marley Dors'), club_g(40, False, 'Ferdy Druijf')]}
v, _ = wi.samenvoegen(fix, e, c, Pers())
eis('invoer: bij 2 minuten verschil staat ESPN er voorlopig in', v and [x['m'] for x in v['ev']] == ['11', '19', '38'] and v['a'] == 3281)
eis('invoer: waarnemingen per bron voor ev en a', wi.WAARN.get('ev') == [{'bron': 'ESPN 2026-12-11', 'w': [11, 19, 38]}, {'bron': 'vvv-venlo.nl – t', 'w': [11, 19, 40]}]
    and [x['w'] for x in wi.WAARN.get('a', [])] == [3281, 3300], wi.WAARN)
eis('invoer: beide waarden staan in de meldingen', any('38' in m and '40' in m for m in wi.MELDINGEN) and any('3281' in m and '3300' in m for m in wi.MELDINGEN))
c['goals'][2] = club_g(45, False, 'Ferdy Druijf')
v, _ = wi.samenvoegen(fix, e, c, Pers())
eis('invoer: 7 minuten verschil → doelpunten niet ingevoerd', v and 'ev' not in v)

# kaarten uit één bron (besluit Dave 19-12-2026)
class Pers2:
    P = [{'id': 'alex-schalk', 'n': 'Alex Schalk'}]; nieuw = {}
    def zoek(self, n): return 0 if 'schalk' in (n or '').lower() else None
fx = {'d': '2026-12-19', 'o': 'Jong FC Utrecht', 'h': 1, 'c': 'C', 't': '16:30', 'n': 'VVV-Venlo - Jong FC Utrecht'}
kaart = lambda m, v, n, k='y': {'m': (str(m), m), 'naam': n, 'vvv': v, 'k': k}
e2 = {'vvv_thuis': True, 'thuis': 2, 'uit': 3, 'ht': (1, 0), 'a': 4934, 'rf': None, 'url': 'u', 'bron': 'ESPN', 'goals': [], 'wissels': [], 'basis': [],
      'kaarten': [kaart(44, False, 'Massien Ghaddari'), kaart(58, True, 'Alex Schalk')]}
club2 = {'vvv_thuis': True, 'thuis': 2, 'uit': 3, 'ht': (1, 0), 'a': None, 'rf': None, 'url': 'https://x/nieuws/y', 'bron': 'vvv-venlo.nl', 'titel': 't',
         'goals': [], 'wissels': [], 'basis': [], 'kaarten': []}
v, _ = wi.samenvoegen(fx, e2, club2, Pers2())
eis('kaarten: ESPN alleen (clubverslag noemt ze niet) → toch ingevoerd', v and len(v.get('cd') or []) == 2 and v['cd'][1].get('id') == 'alex-schalk', v and v.get('cd'))
eis('kaarten: één waarneming (ESPN)', [x['bron'] for x in wi.WAARN.get('cd', [])] == ['ESPN 2026-12-19'], wi.WAARN.get('cd'))
eis('kaarten: melding "één bron is genoeg"', any('kaart(en) alleen bij ESPN' in m and 'één bron is genoeg' in m for m in wi.MELDINGEN), wi.MELDINGEN)
een = wi.WAARN['cd']
wiki2 = dict(club2, bron='Wikipedia', url='https://nl.wikipedia.org/wiki/VVV-Venlo_in_het_seizoen_2026/27',
             kaarten=[{'m': ('45', 45), 'naam': 'M. Ghaddari', 'vvv': False, 'k': 'y'}, {'m': ('58', 58), 'naam': 'Alex Schalk', 'vvv': True, 'k': 'y'}])
v, _ = wi.samenvoegen(fx, e2, wiki2, Pers2())
eis('kaarten: Wikipedia bevestigt (minuut ±1) → twee gelijke waarnemingen', len(wi.WAARN['cd']) == 2 and wi.WAARN['cd'][0]['w'] == wi.WAARN['cd'][1]['w'], wi.WAARN.get('cd'))
eis('kaarten: bevestigd → besluit_cd telt twee bronnen', g.besluit_cd(v['cd'], wi.WAARN['cd']) == (2, None))
wiki3 = dict(wiki2, kaarten=wiki2['kaarten'][:1])
v3, _ = wi.samenvoegen(fx, e2, wiki3, Pers2())
eis('kaarten: afwijking → ESPN voorlopig, beide waarnemingen', len(v3['cd']) == 2 and len(wi.WAARN['cd']) == 2 and wi.WAARN['cd'][0]['w'] != wi.WAARN['cd'][1]['w'])
eis('kaarten: één tegen één → onbeslist', g.besluit_cd(v3['cd'], wi.WAARN['cd']) == (1, 'onbeslist'))
eis('kaarten: melding bij afwijking', any('kaarten verschillen' in m for m in wi.MELDINGEN), wi.MELDINGEN)
eis('waarnemingen: cd geldig', g.check_waarnemingen({'cd': een}) is None)

# de bouw (beheer_laag): markering een_bron_velden ["kaarten"] bij één bron, weg na bevestiging
import json, tempfile, beheer_laag as bl
def bouw(waarnemingen):
    tmp = tempfile.mkdtemp()
    bl.LAAG, bl.OVERSCHREVEN, bl.REG = (os.path.join(tmp, x) for x in ('laag.json', 'over.json', 'reg.tsv'))
    open(bl.REG, 'w').write('alex-schalk\tAlex Schalk\n')
    velden = {'d': '2026-12-19', 'c': 'C', 'h': 1, 'o': 'Jong FC Utrecht', 'gf': 2, 'ga': 3, 'cd': v['cd']}
    json.dump({'nieuwe_wedstrijden': {'2026-12-19|Jong FC Utrecht': {'velden': velden, 'bronnen': [{'naam': 'ESPN 2026-12-19'}, {'naam': 'vvv-venlo.nl – t'}],
               'gezag': {k: 'bron' for k in velden}, 'waarnemingen': {'cd': waarnemingen}, 'wijzigingen': ['w1']}}}, open(bl.LAAG, 'w'))
    d = {'players': [{'id': 'alex-schalk', 'n': 'Alex Schalk'}], 'staff': [], 'matches': [], 'squads': {}}
    bl.toepassen(d)
    return d['matches'][0], json.load(open(bl.OVERSCHREVEN))
v, _ = wi.samenvoegen(fx, e2, club2, Pers2())
m1, o1 = bouw(wi.WAARN['cd'])
eis('bouw: kaarten uit één bron → een_bron_velden ["kaarten"]', m1.get('een_bron_velden') == ['kaarten'] and len(m1.get('cd') or []) == 2, m1)
v2, _ = wi.samenvoegen(fx, e2, wiki2, Pers2())
m2, o2 = bouw(wi.WAARN['cd'])
eis('bouw: bevestigd door een tweede bron → markering weg', 'een_bron_velden' not in m2 and len(m2['cd']) == 2, m2)
wi.samenvoegen(fx, e2, wiki3, Pers2())
m3, o3 = bouw(wi.WAARN['cd'])
eis('bouw: afwijking → kaarten blijven, markering blijft, onbeslist', m3.get('een_bron_velden') == ['kaarten'] and len(m3['cd']) == 2
    and any(x['veld'] == 'cd (kaarten)' for x in o3.get('onbeslist', [])), o3.get('onbeslist'))

# aanvulling (fase 2) van een duel dat al zonder kaarten is ingevoerd: ESPN alleen is genoeg; met Wikipedia een controle
oud_wiki, oud_espn = wi.wikipedia, wi.espn
wi.wikipedia, wi.espn = (lambda f: None), (lambda f: e2)
dd = {'players': [{'id': 'alex-schalk', 'n': 'Alex Schalk'}]}
m0 = {'d': '2026-12-19', 'o': 'Jong FC Utrecht', 'h': 1, 'c': 'C', 'wid': '2026-12-19', 'lu': [[0, 1, 0, 0, 0, '']]}
r = wi.aanvulling(m0, dd, Pers2())
eis('aanvulling zonder Wikipedia: kaarten van ESPN', r and len(r[0].get('cd') or []) == 2 and r[4].get('cd') and r[0]['lu'][0]['geel'] == 1, r and r[0])
m1 = dict(m0, cd=[{'m': '44', 'v': 0, 'k': 'y', 'p': 'Massien Ghaddari'}, {'m': '58', 'v': 1, 'k': 'y', 'i': 0}], een_bron_velden=['kaarten'])
eis('aanvulling zonder Wikipedia: kaarten staan er al → niets', wi.aanvulling(m1, dd, Pers2()) is None)
wi.wikipedia = lambda f: wiki2
r = wi.aanvulling(dict(m1, a=4934, rf='X'), dd, Pers2())
eis('aanvulling met Wikipedia: controle van de kaarten (site + twee waarnemingen, opstelling ongemoeid)', r and len(r[0].get('cd') or []) == 2
    and 'lu' not in r[0] and len(r[4]['cd']) == 2 and r[4]['cd'][0]['w'] == r[4]['cd'][1]['w'], r and (r[0], r[4]))
eis('aanvulling: geen kaarten zonder markering één bron (bijv. invoer van Dave)', 'cd' not in (wi.aanvulling(dict(m1, a=1, rf='X', een_bron_velden=[]), dd, Pers2()) or [{}])[0])
wi.wikipedia, wi.espn = oud_wiki, oud_espn

# deelwaarneming (20-12-2026): een bron die alleen één kaart bevestigt (krantenverslag), geen volledige lijst
_site = [{'m': '7', 'v': 0, 'k': 'y', 'p': 'Goes'}, {'m': '19', 'v': 1, 'k': 'y', 'id': 'ismail-oulad-m-hand'}]
_fp = g.kaarten_w(_site)
_wn = [{'bron': 'ESPN', 'w': _fp}, {'bron': 'Wikipedia', 'w': [_fp[0]]}]
eis('kaarten: volledige lijst mist een kaart → onbeslist', g.besluit_cd(_site, _wn) == (1, 'onbeslist'))
_k19 = [x for x in _fp if '|19|' in x]
eis('kaarten: deelbron bevestigt de ontbrekende kaart → beslist, twee bronnen per kaart',
    g.besluit_cd(_site, _wn + [{'bron': 'De Stentor', 'w': _k19, 'deel': True}]) == (2, None))
eis('kaarten: deelbron alleen telt niet als volledige lijst',
    g.besluit_cd(_site, [{'bron': 'ESPN', 'w': _fp}, {'bron': 'De Stentor', 'w': _k19, 'deel': True}]) == (1, None))
eis('kaarten: extra kaart in een andere bron blijft een tegenspraak',
    g.besluit_cd(_site, [{'bron': 'ESPN', 'w': _fp}, {'bron': 'Wikipedia', 'w': _fp + ['0|geel|50|x']}, {'bron': 'S', 'w': _k19, 'deel': True}])[1] == 'onbeslist')
eis('waarnemingen: deel alleen bij cd', g.check_waarnemingen({'a': [{'bron': 'x', 'w': 1, 'deel': True}]}) is not None)
eis('bron_van: Wikipedia-titel met / in de url',
    wi.bron_van({'bron': 'Wikipedia', 'url': 'https://nl.wikipedia.org/wiki/VVV-Venlo_in_het_seizoen_2026/27'})['naam'] == 'Wikipedia – VVV-Venlo in het seizoen 2026/27')

# herkomst: alle Wikipedia-artikelen samen één herkomst, per gegeven (29-12-2026)
import herkomst as hk, beheer_laag as bl
_L = [{'naam': 'Wikipedia – VVV-Venlo in het seizoen 2010/11', 'velden': ['uitslag']},
      {'naam': 'Wikipedia – Herman & Wiel Teeuwen Memorial', 'velden': ['uitslag', 'doelpunten']},
      {'naam': 'Wikipedia (de) – Fortuna Köln', 'velden': ['uitslag']}]
eis('herkomst: drie Wikipedia-artikelen (ook Duits) tellen als één', hk.tel_per_veld(_L) == {'uitslag': 1, 'doelpunten': 1})
eis('herkomst: Transfermarkt erbij maakt twee', hk.tel_per_veld(_L + [{'naam': 'Transfermarkt', 'velden': ['uitslag']}])['uitslag'] == 2)
_m = {'bronnenlijst': [dict(x) for x in _L]}; bl._broncontrole(_m)
eis('herkomst: beheerlaag telt hetzelfde en laat de bronnenlijst staan', _m['broncontrole'].get('uitslag') == 1 and len(_m['bronnenlijst']) == 3)

print('\n' + ('alles ok' if not fouten else f'{len(fouten)} fout(en)'))
sys.exit(1 if fouten else 0)
