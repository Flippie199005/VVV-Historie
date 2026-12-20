"""Test van stand_ophalen.py en de beheerlaag voor standen (geen netwerk). Draaien: python3 pipeline/test_stand.py"""
import copy, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import stand_ophalen as s
import beheer_laag as bl

fouten = []
def eis(naam, ok, extra=''):
    print(('ok   ' if ok else 'FOUT ') + naam + (f'  {extra}' if not ok else ''))
    if not ok: fouten.append(naam)

WIKI = """== Stand ==
{{#invoke:Sports table|main|style=WDL
|source=[https://example.org bron]
<!--plaatsen-->
|team_order=HER, VVV, GRA, JUT
|update={{datum|19-12-2026}}
|win_HER=3 |draw_HER=0 |loss_HER= 0 |gf_HER=9 |ga_HER=1
|win_VVV=1 |draw_VVV=1 |loss_VVV= 1 |gf_VVV=4 |ga_VVV=4
|win_GRA=1 |draw_GRA=1 |loss_GRA= 1 |gf_GRA=3 |ga_GRA=4
|win_JUT=0 |draw_JUT=0 |loss_JUT= 3 |gf_JUT=1 |ga_JUT=8
|group_VVV={{verlies}}
|name_HER=[[Heracles Almelo]]
|name_VVV=[[VVV-Venlo]]
|name_GRA=[[De Graafschap (voetbalclub)|De Graafschap]]
|name_JUT=[[Jong FC Utrecht]]
}}
== Periodestanden =="""
w = s.wikipedia_stand(WIKI)
eis('wikipedia: datum', w and w['bijgewerkt'] == '2026-12-19', w and w['bijgewerkt'])
eis('wikipedia: naam uit link met weergavenaam', w and 'De Graafschap' in w['rijen'])
eis('wikipedia: getallen', w and w['rijen']['VVV-Venlo'] == {'gp': 3, 'W': 1, 'G': 1, 'V': 1, 'gf': 4, 'ga': 4, 'pts': 4})

def espn_js(rijen, namen):
    return {'children': [{'standings': {'entries': [
        {'team': {'displayName': namen.get(n, n)}, 'stats': [{'name': k, 'value': v} for k, v in (
            ('gamesPlayed', r['gp']), ('wins', r['W']), ('ties', r['G']), ('losses', r['V']), ('pointsFor', r['gf']),
            ('pointsAgainst', r['ga']), ('points', r['pts']), ('rank', i + 1))]} for i, (n, r) in enumerate(rijen.items())]}}]}

ESPN_NAMEN = {'Jong FC Utrecht': 'FC Utrecht II', 'Heracles Almelo': 'Heracles'}
e = s.espn_stand(espn_js(w['rijen'], ESPN_NAMEN))
SITE = ['Heracles Almelo', 'VVV-Venlo', 'De Graafschap', 'Jong FC Utrecht']
k, mis = s.koppel(list(e['rijen']), SITE)
eis('koppel: ESPN-namen (II, korte naam)', not mis and k['FC Utrecht II'] == 'Jong FC Utrecht' and k['Heracles'] == 'Heracles Almelo', (k, mis))
k2, mis2 = s.koppel(['Jong PSV'], ['PSV', 'FC Eindhoven'])
eis('koppel: Jong PSV niet aan PSV', mis2 == ['Jong PSV'], k2)

rows, sam = s.bevestigde_stand(e, w, SITE)
eis('twee bronnen gelijk: stand', rows and rows[1] == ['2', 'VVV-Venlo', 3, 1, 1, 1, 4, 4, 4], rows)
eis('plaats op saldo bij gelijke punten', rows and [r[1] for r in rows] == SITE, rows)
e2 = copy.deepcopy(e); e2['rijen']['Heracles']['gf'] = 10
rows2, sam2 = s.bevestigde_stand(e2, w, SITE)
eis('twee bronnen verschillend: niets', rows2 is None and 'verschillen' in sam2[0], sam2)

# beheerlaag: stand over tables[s] als hij minstens zo ver is
d = {'tables': {'2026-2027': {'src': 'voetbal.com', 'rows': [['1', 'Heracles Almelo', 2, 2, 0, 0, 6, 1, '6', 0], ['2', 'VVV-Venlo', 2, 1, 1, 0, 4, 2, '4', 1],
                                                              ['3', 'De Graafschap', 2, 0, 1, 1, 1, 2, '1', 0], ['4', 'Jong FC Utrecht', 2, 0, 0, 2, 0, 6, '0', 0]]}}}
laag = {'standen': {'2026-2027': {'velden': {'rows': rows, 'bijgewerkt': '2026-12-19'},
                                  'bronnen': [{'naam': 'ESPN', 'url': 'https://espn'}, {'naam': 'Wikipedia', 'url': 'https://wp'}]}}}
d1 = copy.deepcopy(d); bl.standen(d1, laag); t = d1['tables']['2026-2027']
eis('laag: stand vervangen', t['src'] == 'ESPN, Wikipedia' and t['bijgewerkt'] == '2026-12-19' and t['rows'][1] == ['2', 'VVV-Venlo', 3, 1, 1, 1, 4, 4, '4', 1], t)
d2 = copy.deepcopy(d)
for r in d2['tables']['2026-2027']['rows']: r[2] = 4
bl.standen(d2, laag)
eis('laag: brondata verder, brondata wint', d2['tables']['2026-2027']['src'] == 'voetbal.com')

print('alles ok' if not fouten else f'{len(fouten)} fout(en)')
sys.exit(1 if fouten else 0)
