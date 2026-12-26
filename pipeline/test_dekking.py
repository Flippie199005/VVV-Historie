"""Tests voor dekking_doelpunten.py (rol A): per doelpunt en per eigenschap (maker, minuut, soort) een andere bron dan
het clubarchief. Geen netwerk nodig. Draaien: python3 pipeline/test_dekking.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dekking_doelpunten as dk

fouten = []
def eis(naam, ok, extra=''):
    print(('ok   ' if ok else 'FOUT ') + naam + (f'  {extra}' if not ok else ''))
    if not ok: fouten.append(naam)

naam = lambda e: e.get('p') or ''
zelfde = lambda a, b: a.split()[-1].lower() == b.split()[-1].lower()
def dek(ev, bronnen, **kw):
    gf = sum(1 for e in ev if e.get('v') == 1); ga = len(ev) - gf
    return dk.dekking(ev, gf, ga, [{'naam': 'Clubarchief VVV-Venlo (historiesite)', 'velden': ['doelpunten']}] + bronnen, naam, zelfde, **kw)
TM = lambda **x: dict({'naam': 'Transfermarkt', 'velden': ['uitslag', 'doelpunten']}, **x)
VA = lambda **x: dict({'naam': 'voetbalarchieven.nl', 'velden': ['uitslag', 'doelpunten']}, **x)
KR = lambda **x: dict({'naam': 'Limburgsch Dagblad 1990-01-01', 'velden': ['uitslag', 'doelpunten']}, **x)

# D310, VVV - Heracles Almelo 3-2 (28-10-1995): Transfermarkt geeft makers en minuten, voetbalarchieven.nl de strafschop
# en het eigen doelpunt maar geen minuten. Samen dekken ze alles.
d310 = [{'m': '3', 'p': 'Klaas Vink', 'v': 0}, {'m': '8', 'p': 'Gerald Sibon', 'v': 1}, {'m': '43', 'p': 'Gerald Sibon', 'v': 1, 'f': 'pen'},
        {'m': '60', 'p': 'Hendrie Krüzen', 'v': 0}, {'m': '90', 'p': 'Hendrie Krüzen', 'v': 1, 'f': 'ed'}]
eis('D310: Transfermarkt (minuten) + voetbalarchieven.nl (soort) dekken alles', dek(d310, [TM(), VA()])[0] == set())
r, per = dek(d310, [TM()])
eis('Transfermarkt steunt geen strafschop en geen eigen doelpunt', r == {'strafschop', 'eigen doelpunt'} and set(per) == {2, 4}, (r, per))
r, per = dek(d310, [VA()])
eis('voetbalarchieven.nl steunt geen minuut', 'minuut' in r and all('minuut' in x for x in per.values()) and len(per) == 5, (r, per))
eis('voetbalarchieven.nl noemt bij een eigen doelpunt geen naam', per[4] == {'minuut', 'maker'} and per[2] == {'minuut'}, per)
eis("'soort': false (voetbalarchieven.nl 1997-98) steunt de soort niet", dek(d310, [TM(), VA(_soort=-1)])[0] == {'strafschop', 'eigen doelpunt'})

# Minuten
ev = [{'m': '12', 'p': 'Jan Peters', 'v': 1}, {'m': '70', 'p': 'Piet Smit', 'v': 0}]
eis('krant zonder kenmerk minuten steunt de maker, niet de minuut', dek(ev, [KR()])[0] == {'minuut'})
eis("krant met 'noemt_minuten' steunt de minuut", dek(ev, [KR(_noemt_minuten=True)])[0] == set())
eis("krant met 'minuten' (hele lijst gelijk) steunt de minuut", dek(ev, [KR(_minuten=True)])[0] == set())
tm_b = TM(verschillen=['doelpunt Jan Peters in minuut 13 (site: 12)'], beoordeling='Regel doelpuntminuten')
r, per = dek(ev, [tm_b])
eis('beoordeeld minuutverschil is geen steun voor onze minuut', r == {'minuut beoordeeld'} and per == {0: {'minuut beoordeeld'}}, (r, per))
eis('... maar een andere bron met dezelfde minuut steunt hem wel', dek(ev, [tm_b, KR(_noemt_minuten=True)])[0] == set())
tm_o = TM(verschillen=['doelpunt Jan Peters in minuut 13 (site: 12)'])
eis('open minuutverschil blokkeert het duel niet; andere bron steunt de minuut', dek(ev, [tm_o, KR(_minuten=True)])[0] == set())
kr_v = KR(_noemt_minuten=True, verschillen=['1-0 van Peters in de 11e minuut (site: 12e)'], beoordeling='x')
eis("minuutverschil in vrije vorm ('1-0 van X in de 11e minuut') geldt per doelpunt", dek([dict(ev[0], s=[1, 0]), dict(ev[1], s=[1, 1])], [kr_v])[1] == {0: {'minuut beoordeeld'}})

# Makers, volgorde en soort
kr_m = KR(_minuten=True, verschillen=["doelpuntenmakers: 12' Polman (site: Jan Peters 12')"])
eis('open verschil in maker blokkeert het hele duel', dek(ev, [TM(), kr_m])[0] == {'open verschil'})
kr_mb = dict(kr_m, beoordeling='besluit')
eis('beoordeeld makerverschil: die bron steunt niets, een andere bron wel', dek(ev, [TM(), kr_mb])[0] == set() and dek(ev, [kr_mb])[0] == {'maker', 'minuut'})
pen = [{'m': '12', 'p': 'Jan Peters', 'v': 1, 'f': 'pen'}]
eis('krant met kenmerk soort steunt de strafschop', dek(pen, [TM(), KR(_soort=1)])[0] == set())
eis('krant zonder kenmerk soort steunt de strafschop niet', dek(pen, [TM(), KR()])[0] == {'strafschop'})
va_s = VA(verschillen=["strafschop: 12' Jan Peters: strafschop (wij: geen)"], beoordeling='besluit')
eis('zwijgen is geen steun voor een gewoon doelpunt als een bron een strafschop noemt', dek(ev, [TM(), va_s])[0] == {'soort'})
eis('... een bron met het kenmerk soort steunt het gewone doelpunt dan wel', dek(ev, [TM(), va_s, KR(_soort=1)])[0] == set())
eis('scoreverloop onvolledig: clubarchief blijft', dk.dekking(ev, 3, 1, [TM()], naam, zelfde)[0] == {'scoreverloop onvolledig'})
eis('geen andere bron met doelpunten', dek(ev, [{'naam': 'RSSSF', 'velden': ['uitslag']}])[0] == {'geen andere bron'})

# Eigen lijsten van Wikipedia en voetbal.com
WP = {'naam': 'Wikipedia – VVV in het seizoen 1995/96', 'velden': ['doelpunten']}
VB = {'naam': 'voetbal.com', 'velden': ['doelpunten']}
eis('Wikipedia per doelpunt: maker, minuut en strafschop', dek(pen, [WP], wp=([('Peters', '12', 'pen')], []))[0] == set())
eis('Wikipedia met minuut 13 (wij 12) steunt de minuut niet', dek(pen, [WP], wp=([('Peters', '13', 'pen')], []))[0] == {'minuut'})
eis('Wikipedia zonder strafschopteken steunt de strafschop niet', dek(pen, [WP], wp=([('Peters', '12', None)], []))[0] == {'strafschop'})
eis('Wikipedia op een andere datum telt niet', dek(pen, [WP], wp_ander=True)[0] == {'maker', 'minuut', 'strafschop'})
eis('voetbal.com: maker en minuut, nooit de strafschop', dek(pen, [VB], vb=([('Jan Peters', '12', None)], []))[0] == {'strafschop'})
eis('voetbal.com met een ander aantal doelpunten steunt niets', dek(pen, [VB], vb=([], []))[0] == {'maker', 'minuut', 'strafschop'})

# Minutenregel (besluit Dave 26-12-2026): kies_minuut en de controles van minutenregel.py
km = dk.kies_minuut
eis('blessuretijd: 90 en Transfermarkt 90+2 wordt 90+2', km('90', {'Transfermarkt': '90+2'}, False) == ('blessuretijd', '90+2', 'Transfermarkt'))
eis('blessuretijd ook als een andere bron gewoon 90 zegt (die telt niet als tegenspraak)', km('90', {'Wikipedia – X': '90+1'}, False)[1] == '90+1')
eis("blessuretijd: '92' zonder verlenging is 90+2", km('90', {'Algemeen Dagblad 2000-01-01': '92'}, True) == ('blessuretijd', '90+2', 'Algemeen Dagblad 2000-01-01'))
eis("blessuretijd: '92' in een duel met verlenging is geen blessuretijd", km('90', {'Algemeen Dagblad 2000-01-01': '92'}, True, verlenging=True) is None)
eis('blessuretijd 45+1', km('45', {'Transfermarkt': '45+1'}, False)[1] == '45+1')
eis('blessuretijd: bronnen onderling 90+2 en 90+3, Transfermarkt gaat voor', km('90', {'Wikipedia – X': '90+3', 'Transfermarkt': '90+2'}, False)[1] == '90+2')
eis('blessuretijd: al 90+2 bij ons en een bron zegt 90: niets', km('90+2', {'Transfermarkt': '90'}, True) is None)
eis('blessuretijd: statarea.com telt niet', km('90', {'statarea.com': '90+2'}, False) is None)
eis('een minuut: Transfermarkt 19, wij 20, alleen het clubarchief steunt 20', km('20', {'Transfermarkt': '19'}, True) == ('een minuut', '19', 'Transfermarkt'))
eis('een minuut: steunt een andere bron onze minuut, dan niets', km('20', {'Transfermarkt': '19'}, False) is None)
eis('twee minuten verschil: niets', km('20', {'Transfermarkt': '18'}, True) is None)
eis('een minuut: Transfermarkt gaat voor de kranten', km('54', {'Transfermarkt': '53', 'De Volkskrant 1987-09-14': '55', 'Algemeen Dagblad 1987-09-14': '55'}, True)[1] == '53')
eis('een minuut: Transfermarkt twee minuten anders: niets, ook als een krant een minuut scheelt', km('20', {'Transfermarkt': '22', 'Limburgsch Dagblad 1990-01-01': '21'}, True) is None)
eis('een minuut: zonder Transfermarkt de meeste herkomsten (persbureaukranten samen één)',
    km('20', {'De Volkskrant 1990-01-01': '21', 'Trouw 1990-01-01': '21', 'Limburgsch Dagblad 1990-01-01': '19', 'voetbal.com': '19'}, True)[1] == '19')
eis('een minuut: gelijke stand, Wikipedia gaat voor de krant', km('20', {'Wikipedia – X': '21', 'Limburgsch Dagblad 1990-01-01': '19'}, True)[1] == '21')
ev2 = [{'m': '44', 'p': 'Jan Peters', 'v': 1, 's': [1, 0]}, {'m': '50', 'p': 'Piet Bos', 'v': 0, 's': [1, 1]}]
eis('bron_minuten leest de minuut uit een verschil', dk.bron_minuten(ev2, [TM(verschillen=['doelpunt Jan Peters in minuut 45 (site: 44)'])], naam, zelfde) == {0: {'Transfermarkt': '45'}})
eis('bron_minuten per stand', dk.bron_minuten(ev2, [KR(verschillen=['1-1 van Bos in de 49e minuut (site: 50e)'])], naam, zelfde) == {1: {'Limburgsch Dagblad 1990-01-01': '49'}})
import minutenregel as mr
def kand(ev, anders, **x):
    d = {'k|X': dict({'ev': [dict(e, naam=e['p'], f=None) for e in ev], 'ca': True, 'open': ['minuut beoordeeld'],
                      'per': {str(i): ['minuut beoordeeld'] for i in range(len(ev))}, 'anders': anders, 'verlenging': False,
                      'duur': None, 'open_vs': []}, **x)}
    return mr.kandidaten(d, set(), set())
toe, niet = kand(ev2, {'0': {'Transfermarkt': '45'}})
eis('ruststand: 44 wordt 45, blijft in de eerste helft', [t['wordt'] for t in toe] == ['45'] and not niet, (toe, niet))
toe, niet = kand([dict(ev2[0], m='45'), ev2[1]], {'0': {'Transfermarkt': '46'}})
eis('ruststand: 45 wordt geen 46 (andere helft)', not toe and 'andere helft' in niet[0]['reden'], (toe, niet))
toe, niet = kand([dict(ev2[0], m='45'), ev2[1]], {'0': {'Transfermarkt': '45+2'}})
eis('ruststand: 45+2 hoort bij de eerste helft', [t['wordt'] for t in toe] == ['45+2'], (toe, niet))
ev3 = [{'m': '89', 'p': 'Jan Peters', 'v': 1, 's': [1, 0]}, {'m': '90', 'p': 'Piet Bos', 'v': 0, 's': [1, 1]}]
toe, niet = kand(ev3, {'0': {'Transfermarkt': '90'}, '1': {'Transfermarkt': '90+1'}})
eis('volgorde: 89 wordt 90 en 90 wordt 90+1, de volgorde klopt', [t['wordt'] for t in toe] == ['90', '90+1'] and not niet, (toe, niet))
toe, niet = kand([dict(ev3[0], m='90'), dict(ev3[1], m='90')], {'0': {'Transfermarkt': '90+3'}, '1': {'Transfermarkt': '90+2'}})
eis('volgorde: 90+3 voor de 1-0 en 90+2 voor de 1-1 kan niet', not toe and len(niet) == 2, (toe, niet))
toe, niet = kand(ev2, {'0': {'Transfermarkt': '45'}}, open=['open verschil'], open_vs=[('Trouw', 'doelpunten: volgorde anders')])
eis('open verschil in maker of volgorde: niet toepassen', not toe and 'open verschil' in niet[0]['reden'], (toe, niet))
eis('verschil verdwijnt als de bron nu gelijk is', mr.werk_verschil('doelpunt Jan Peters in minuut 45 (site: 44)', [((1, 0), 'Jan Peters', '44', '45')]) is None)
eis('verschil krijgt de nieuwe site-minuut', mr.werk_verschil('doelpunt Jan Peters in minuut 46 (site: 44)', [((1, 0), 'Jan Peters', '44', '45')]) == 'doelpunt Jan Peters in minuut 46 (site: 45)')
eis('verschil van een andere speler in dezelfde minuut blijft', mr.werk_verschil('doelpunt Piet Bos in minuut 48 (site: 45)', [((1, 0), 'Jan Peters', '45', '44')],
    [{'m': '45'}, {'m': '45'}]) == 'doelpunt Piet Bos in minuut 48 (site: 45)')

print(f'{len(fouten)} fouten' if fouten else 'alle tests geslaagd')
sys.exit(1 if fouten else 0)
