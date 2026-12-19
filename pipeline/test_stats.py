"""Test van afgeleide waarden in build_stats.py die geen frontend nodig hebben (geen netwerk).
Draaien: python3 pipeline/test_stats.py"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_stats as b

fouten = []
def eis(naam, ok, extra=''):
    print(('ok   ' if ok else 'FOUT ') + naam + (f'  {extra}' if not ok else ''))
    if not ok: fouten.append(naam)

# amateurtijd: klasse en bond uit de competitienaam; een wissel van bond is geen promotie of degradatie (besluit Dave 19-12-2026)
eis('klasse: afdeling 2e klasse', b.klasse_amateur('afdeling 2e klasse Noord-Brabantsche Voetbalbond') == 2)
eis('klasse: 1e Klasse Zuid', b.klasse_amateur('1e Klasse Zuid') == 1)
eis('klasse: zonder cijfer', b.klasse_amateur('Zuid - afdeling D') is None)
eis('bond: Noord-Brabantsche Voetbalbond', b.bond_amateur('afdeling 2e klasse Noord-Brabantsche Voetbalbond') == 'NBVB')
eis('bond: Limburgsche Voetbalbond (LVB)', b.bond_amateur('1e klasse Limburgsche Voetbalbond (LVB)') == 'LVB')
eis('bond: NVB (voetbalarchieven.nl)', b.bond_amateur('2e klasse Zuid B') == 'NVB')
eis('seizoensbond: NVB tot en met 1928-29', b.bond_seizoen('1928-1929', '2e klasse B') == 'NVB')
eis('seizoensbond: KNVB vanaf 1929-30', b.bond_seizoen('1929-1930', '2e klasse B') == 'KNVB')
eis('seizoensbond: LVB blijft LVB', b.bond_seizoen('1909-1910', '1e klasse Limburgsche Voetbalbond (LVB)') == 'LVB')
eis('niveau: zonder NBVB-naam', b.niveau_amateur('afdeling 2e klasse Noord-Brabantsche Voetbalbond') == '2e klasse')
eis('niveau: Afdeling D blijft', b.niveau_amateur('Afdeling D') == 'Afdeling D')
eis('niveau: zonder LVB-naam', b.niveau_amateur('1e klasse Limburgsche Voetbalbond (LVB)') == '1e klasse')
eis('niveau: zonder bond ongewijzigd', b.niveau_amateur('2e klasse Zuid B') == '2e klasse Zuid B')
st = json.load(open(os.path.join(HERE, '..', 'site', 'stats.json'), encoding='utf-8'))
pd = [(e['d'], e['soort']) for e in st['tijdlijn'] if e.get('tijdperk') == 'A' and e['soort'] in ('promotie', 'degradatie')]
eis('tijdlijn: geen degradatie bij de overstap naar de NVB (1911-12)', ('1911-1912', 'degradatie') not in pd, pd)
eis('tijdlijn: geen promotie bij de overstap naar de LVB (1909-10)', ('1909-1910', 'promotie') not in pd, pd)

print('\n' + ('alles ok' if not fouten else f'{len(fouten)} fout(en)'))
sys.exit(1 if fouten else 0)
