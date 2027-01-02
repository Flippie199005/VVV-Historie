"""Test van afgeleide waarden in build_stats.py die geen frontend nodig hebben (geen netwerk).
Draaien: python3 pipeline/test_stats.py"""
import collections, json, os, sys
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

# zonder publiek door coronamaatregelen (besluit Dave 21-12-2026; pipeline/zonder_publiek.py)
import zonder_publiek as zp
dd = json.load(open(os.path.join(HERE, '..', 'site', 'data.json'), encoding='utf-8'))
zpm = [m for m in dd['matches'] if m.get('zonder_publiek')]
eis('zonder publiek: 44 officiële coronaduels', len(zpm) == 44, len(zpm))
eis('zonder publiek: allemaal a = 0, officieel, betaald voetbal, in de periodes',
    all(m.get('a') == 0 and m['c'] != 'V' and m.get('tp') != 'A' and zp.in_periode(m['d']) for m in zpm))
eis('zonder publiek: Sparta – VVV 24-4-2021 (2.000, proefevent) niet gemarkeerd',
    not any(m['d'] == '2021-04-24' for m in zpm))
def _nul_a(x):
    if isinstance(x, dict): return x.get('a') == 0 or any(_nul_a(v) for v in x.values())
    if isinstance(x, list): return any(_nul_a(v) for v in x)
    return False
eis('zonder publiek: geen 0 toeschouwers in de records', not _nul_a(st.get('records', {})))
_t = {'matches': [{'d': '2021-01-10', 'c': 'C', 'a': 0}, {'d': '2021-01-11', 'c': 'V'}, {'d': '2021-01-12', 'c': 'C', 'a': 500},
                              {'d': '2022-03-01', 'c': 'C'}]}
zp.markeer(_t)
eis('zonder publiek: regel (officieel ja, oefen nee, aantal wint, buiten periode nee)',
    [m.get('zonder_publiek') for m in _t['matches']] == ['coronamaatregelen', None, None, None])

# scheidsrechter uit Wikipedia waar rf leeg is (besluit Dave 21-12-2026; pipeline/scheidsrechter_wp.py)
import scheidsrechter_wp as srwp, wikipedia as wiki
_ww = {(x['datum'], x['scheidsrechter']): x for x in wiki.wedstrijden()}
eis('wikipedia: hoofdscheidsrechter uit de link bij een wissel (Van Beek, 46\' Blom)',
    (_ww.get(('2001-10-25', 'Van Beek')) or {}).get('scheidsrechter_vol') == 'Harry van Beek')
_bk = {'janssen': {'Wim Janssen'}, 'cox': {'Jan Cox', 'Piet Cox'}}
_t = [({'c': 'C', 'rf': 'Jef Dorpmans'}, {'scheidsrechter': 'Horn', 'scheidsrechter_vol': 'Leo Horn'}),
      ({'c': 'C'}, {'scheidsrechter': 'Horn', 'scheidsrechter_vol': 'Leo Horn'}),
      ({'c': 'V'}, {'scheidsrechter': 'Horn', 'scheidsrechter_vol': 'Leo Horn'}),
      ({'c': 'C', 'tp': 'A'}, {'scheidsrechter': 'Horn', 'scheidsrechter_vol': 'Leo Horn'}),
      ({'c': 'B'}, {'scheidsrechter': 'W. Janssen', 'scheidsrechter_vol': None}),
      ({'c': 'B'}, {'scheidsrechter': 'Cox', 'scheidsrechter_vol': None})]
for _m, _w in _t: srwp.vul(_m, _w, _bk)
eis('scheidsrechter_wp: bestaande rf blijft, oefen/amateur nee, link, eenduidige achternaam, dubbelzinnig nee',
    [m.get('rf') for m, _ in _t] == ['Jef Dorpmans', 'Leo Horn', None, None, 'Wim Janssen', None]
    and _t[1][0]['src']['rf'] == 'Wikipedia', [m.get('rf') for m, _ in _t])
_wpm = [m for m in dd['matches'] if (m.get('src') or {}).get('rf') == 'Wikipedia']
eis('scheidsrechter_wp: elk ingevuld duel heeft een Wikipedia-bron met veld scheidsrechter',
    all(any(b['naam'].startswith('Wikipedia') and 'scheidsrechter' in b['velden'] for b in m.get('bronnenlijst', [])) for m in _wpm) and _wpm, len(_wpm))

# doelsaldo overal naast voor/tegen (wens Dave 21-12-2026)
_mis = []
def _ds(x, p=''):
    if isinstance(x, dict):
        if isinstance(x.get('voor'), int) and isinstance(x.get('tegen'), int) and x.get('doelsaldo') != x['voor'] - x['tegen']: _mis.append(p)
        for k, v in x.items(): _ds(v, p + '.' + str(k))
    elif isinstance(x, list):
        for i, v in enumerate(x): _ds(v, f'{p}[{i}]')
_ds(st)
eis('doelsaldo: elk blok met voor en tegen heeft doelsaldo = voor - tegen', not _mis, _mis[:5])
eis('doelsaldo: trainers en tegenstanders hebben het veld',
    all('doelsaldo' in t for t in st['trainers']) and all('doelsaldo' in v['betaald'] for v in st['tegenstanders'].values() if v.get('betaald')))
eis('doelsaldo: met_doelsaldo rekent', b.met_doelsaldo({'a': [{'voor': 3, 'tegen': 5}]}) == {'a': [{'voor': 3, 'tegen': 5, 'doelsaldo': -2}]})

# trainer uit de staf bij een automatisch ingevoerd duel (22-12-2026; beheer_laag.trainer_uit_staf)
import beheer_laag as bl
_m19 = [m for m in dd['matches'] if m['d'] == '2026-12-19' and m['o'] == 'Jong FC Utrecht']
eis('trainer uit staf: VVV – Jong FC Utrecht 19-12-2026 = Marinus Dijkhuizen',
    _m19 and _m19[0].get('tr') == 'Marinus Dijkhuizen' and _m19[0]['src'].get('tr') == 'staf', _m19 and _m19[0].get('tr'))
_staf = [{'n': 'A', 'f': 'T', 's': ['2025-2026']}, {'n': 'B', 'f': 'T', 's': ['2025-2026']}, {'n': 'C', 'f': 'T', 's': ['2024-2025']}]
_M = [{'d': '2025-09-01', 'c': 'C', 'tr': 'B'}, {'d': '2025-09-08', 'c': 'C'}, {'d': '2024-09-08', 'c': 'C'},
      {'d': '2024-09-09', 'c': 'C', 'tr': 'Z'}, {'d': '2025-08-01', 'c': 'C', 'o': 'X'}]
_r = [bl.trainer_uit_staf(x, [_M[0]] + [x], _staf) for x in (_M[1], _M[2], _M[3], _M[4])]
eis('trainer uit staf: regel (vorige trainer bij twee, enige trainer, bestaande tr blijft, geen vorige = leeg)',
    _r == ['B', 'C', None, None] and _M[3]['tr'] == 'Z' and 'tr' not in _M[4], _r)

# trainer bij oefenduels uit de staf-seizoenen (besluit Dave 22-12-2026; beheer_laag.oefen_trainers)
_od = {'staff': [{'n': 'A', 'f': 'T', 's': ['2000-2001']}, {'n': 'B', 'f': 'T', 's': ['2001-2002']}, {'n': 'C', 'f': 'T', 's': ['2001-2002']},
                 {'n': 'S', 'f': 'Z', 's': ['2002-2003']}],
       'matches': [{'d': '2000-07-10', 'c': 'V'}, {'d': '2000-08-01', 'c': 'V', 'tr': 'X'},
                   {'d': '2001-07-05', 'c': 'V'}, {'d': '2001-08-10', 'c': 'C', 'tr': 'B'}, {'d': '2001-11-01', 'c': 'C', 'tr': 'C'},
                   {'d': '2001-12-01', 'c': 'V'}, {'d': '2002-07-01', 'c': 'V'}, {'d': '1920-05-01', 'c': 'V', 'tp': 'A'}]}
bl.oefen_trainers(_od)
eis('oefentrainers: één trainer, bestaande tr blijft, zomer = eerste duel erna, winter = duel ervóór, geen staf = leeg',
    [m.get('tr') for m in _od['matches'] if m['c'] == 'V'] == ['A', 'X', 'B', 'C', None, None], [m.get('tr') for m in _od['matches']])
_vo = [m for m in dd['matches'] if m['c'] == 'V']
eis('oefentrainers: elk oefenduel in het betaald voetbal heeft een trainer', all(m.get('tr') for m in _vo if m.get('tp') != 'A'),
    sum(1 for m in _vo if m.get('tp') != 'A' and not m.get('tr')))
eis('oefentrainers: geen trainer uit de staf bij amateuroefenduels zonder staf-trainer (geen gissingen)',
    not any((m.get('src') or {}).get('tr') == 'staf' and m.get('tp') == 'A' for m in _vo))

# tijdlijn: kampioensregel met alleen een seizoen staat na de gebeurtenissen van dat seizoen tot het laatste competitieduel
# (of direct vóór de gebeurtenis die het kampioenschap van die klasse viert); begin-van-seizoenregels blijven vooraan (melding D 30-12-2026)
import re as _re
_T = st['tijdlijn']; _fout = []
for _i, _x in enumerate(_T):
    if _x['soort'] != 'prijs' or not _re.match(r'^\d{4}-\d{4}$', _x['d']): continue
    _sz = _x['d']; _lc = max((m['d'] for m in dd['matches'] if m.get('c') == 'C' and (m.get('s') or b.seizoen_van(m)) == _sz), default=None)
    if not _lc: continue
    _comp = _re.match(r'^Kampioen van de (.+) \(', _x['tekst']).group(1).lower()
    _fs = [y['d'] for y in _T if y['soort'] in ('club', 'overig') and len(y['d']) == 10 and _sz[:4] + '-07-01' <= y['d'] < _lc
           and f'kampioenschap van de {_comp}' in y['tekst'].lower()]
    _grens = min(_fs) if _fs else _lc + '~'
    _voor = [y['d'] for y in _T[:_i] if _re.match(r'^\d{4}-\d{2}', y['d']) and y['d'] >= _grens]
    _na = [y['d'] for y in _T[_i + 1:] if _re.match(r'^\d{4}-\d{2}', y['d']) and _sz[:4] + '-07' <= y['d'] < _grens]
    _seiz_na = [y['d'] for y in _T[_i + 1:] if y['d'] == _sz and y['soort'] in ('promotie', 'degradatie', 'club')]
    if _voor or _na or _seiz_na: _fout.append((_sz, _voor[:3], _na[:3], _seiz_na))
eis('tijdlijn: kampioen met alleen een seizoen na de gebeurtenissen van dat seizoen (1906-07 na januari 1907)', not _fout, _fout)

# berekende, onvolledige stand (tables[s].berekend, 1-1-2027; berekende_stand.py en build_stats.vvv_eindplaats)
import berekende_stand as _bst
def _rij(pl, club, w, g, v, voor, tegen, vvv=0): return [str(pl), club, w + g + v, w, g, v, voor, tegen, str(2 * w + g), vvv]
_br = [_rij(1, 'A', 2, 0, 0, 5, 1), _rij(2, 'VVV', 1, 0, 1, 3, 3, 1), _rij(3, 'B', 0, 0, 2, 1, 5)]   # 3 duels: A-VVV, A-B, VVV-B
eis('berekend: sluitende stand zonder fouten', _bst.fouten({'rows': _br, 'berekend': {'duels': 3, 'van': 6}}) == [])
eis('berekend: geen afgeleide eindplaats, wel eindplaats met bron', b.vvv_eindplaats({'rows': _br, 'berekend': {'duels': 3, 'van': 6}}) is None
    and b.vvv_eindplaats({'rows': _br, 'berekend': {'duels': 3, 'van': 6}, 'eindplaats': {'plaats': 1, 'clubs': 3, 'bron': 'krant'}})['plaats'] == 1)
eis('berekend: fout bij meer duels dan van, bij een open som en samen met tussenstand',
    _bst.fouten({'rows': _br, 'berekend': {'duels': 3, 'van': 2}}) and _bst.fouten({'rows': _br, 'berekend': {'duels': 4, 'van': 6}})
    and _bst.fouten({'rows': _br, 'berekend': {'duels': 3, 'van': 6}, 'tussenstand': '1911-05-28'})
    and _bst.fouten({'rows': [_br[0][:8] + ['3', 0]] + _br[1:], 'berekend': {'duels': 3, 'van': 6}}))
_bt = {s_: t_ for s_, t_ in dd['tables'].items() if t_.get('berekend')}
eis('berekend: elke berekende stand in data.json sluit en geeft geen eindplaats tenzij met bron',
    all(not _bst.fouten(t_) and (b.vvv_eindplaats(t_) is None) == (not t_.get('eindplaats')) for t_ in _bt.values()), sorted(_bt))

# uitslag na een toegewezen protest (matches[].na_protest, besluit Dave 1-1-2027): alleen weergave, telt niet mee
eis('na_protest: goed, gelijk aan de uitslag, geen getallen',
    _bst.na_protest_fouten({'h': 0, 'gf': 1, 'ga': 2, 'na_protest': [2, 2]}) == [] and _bst.na_protest_fouten({'h': 0, 'gf': 1, 'ga': 2, 'na_protest': [2, 1]})
    and _bst.na_protest_fouten({'h': 1, 'gf': 1, 'ga': 2, 'na_protest': ['2', 2]}) and _bst.na_protest_fouten({'h': 1, 'gf': 1, 'ga': 2, 'na_protest': [2]}))
_np = [m for m in dd['matches'] if 'na_protest' in m]
eis('na_protest: elk duel met na_protest is in orde en is een amateurduel', all(not _bst.na_protest_fouten(m) and m.get('tp') == 'A' for m in _np), [m['d'] for m in _np])
eis('na_protest: telt niet mee (resultaat en stand volgen gf/ga)',
    all(b.uitslag(m) == b.uitslag({k: v for k, v in m.items() if k != 'na_protest'}) and b.stand(m) == b.stand({k: v for k, v in m.items() if k != 'na_protest'})
        for m in _np + [{'d': '1910-11-13', 'h': 0, 'gf': 1, 'ga': 2, 'c': 'C', 'na_protest': [2, 2]}]))

# selectie amateurtijd met spelers die alleen in oefenduels speelden (1-1-2027); seizoensnotitie in drie talen (seizoen_notities.json)
_fa = []
for _s, _r in st['seizoenen'].items():
    for _x in _r.get('selectie', []):
        if _x.get('alleen_oefen'):
            if _s >= '1954-1955' and not any(m.get('tp') == 'A' and (m.get('s') or b.seizoen_van(m)) == _s for m in dd['matches']): _fa.append((_s, _x['id'], 'betaald'))
            if _x['wedstrijden'] or _x['goals'] or _x['minuten'] or not _x.get('oefenduels'): _fa.append((_s, _x['id'], 'telt mee'))
    _ids = [x['id'] for x in _r.get('selectie', [])]
    if len(_ids) != len(set(_ids)): _fa.append((_s, 'dubbel'))
eis('selectie: alleen-oefenspelers alleen in de amateurtijd, met 0 officiële duels en een aantal oefenduels, niemand dubbel', not _fa, _fa[:5])
_lu_v = {(b.seizoen_van(m), dd['players'][l[0]]['id']) for m in dd['matches'] if m['c'] == 'V' and m.get('tp') == 'A' for l in m.get('lu') or []}
eis('selectie: wie in de amateurtijd in een oefenduel in de opstelling stond, staat in de selectie van dat seizoen',
    all(p_ in {x['id'] for x in st['seizoenen'].get(s_, {}).get('selectie', [])} for s_, p_ in _lu_v))
_sn = json.load(open(os.path.join(HERE, 'seizoen_notities.json'), encoding='utf-8'))['seizoenen']
eis('seizoensnotitie: elk seizoen uit seizoen_notities.json heeft nl, de, en en bronnen in stats.json',
    all(all((st['seizoenen'][s_].get('notitie') or {}).get(t) for t in ('nl', 'de', 'en', 'bronnen')) for s_ in _sn), sorted(_sn))

# periode amateurtijd met oefenduels (spelers[id].seizoenen_amateur, besluit Dave 2-1-2027)
_oefA = collections.defaultdict(set)
for m in dd['matches']:
    if m['c'] == 'V' and m.get('tp') == 'A':
        for l in m.get('lu') or []: _oefA[dd['players'][l[0]]['id']].add(b.seizoen_van(m))
_pf = [p_ for p_, r_ in st['spelers'].items() if (r_.get('seizoenen_amateur') or []) != sorted(set((r_.get('amateur') or {}).get('seizoenen', [])) | _oefA.get(p_, set()))
       and (r_.get('seizoenen_amateur') or (r_.get('amateur') or {}).get('seizoenen') or _oefA.get(p_))]
eis('periode amateurtijd: officiële amateurseizoenen plus seizoenen met alleen oefenduels, niets anders', not _pf, _pf[:5])
eis('periode amateurtijd: geen seizoen van het betaald voetbal', all(all(s_ < '1955-1956' for s_ in r_.get('seizoenen_amateur', [])) for r_ in st['spelers'].values()))
eis('periode amateurtijd: ook spelers met alleen oefenduels uit de amateurtijd krijgen een periode',
    all(st['spelers'][p_].get('seizoenen_amateur') for p_ in _oefA if p_ in st['spelers']))

# oprichters als persoon (oprichting.json oprichters[].persoon → opr, wens Dave 2-1-2027)
_obron = json.load(open(os.path.join(HERE, 'oprichting.json'), encoding='utf-8'))['oprichters']
_odata = dd['oprichting']['oprichters']
_sam = {k: v['id'] for k, v in (dd.get('id_samengevoegd') or {}).items()}
_ids = {p_['id'] for p_ in dd['players'] + dd.get('staff', [])}
eis('oprichters: zelfde lijst, geen persoon_grond in data.json', len(_obron) == len(_odata) and not any('persoon_grond' in x for x in _odata))
eis('oprichters: twijfel of zonder koppeling nooit met persoon gepubliceerd; zeker/waarschijnlijk wel (via samengevoegd)',
    all(((y.get('persoon') == _sam.get(x['persoon'], x['persoon'])) if x.get('persoon') and x.get('persoon_koppeling') in ('zeker', 'waarschijnlijk')
         else not y.get('persoon') and not y.get('persoon_koppeling')) for x, y in zip(_obron, _odata)))
eis('oprichters: elk gepubliceerd persoon-ID bestaat en draagt opr (1 zeker, 2 waarschijnlijk); niemand anders heeft opr',
    all(y['persoon'] in _ids for y in _odata if y.get('persoon'))
    and {p_['id']: p_['opr'] for p_ in dd['players'] + dd.get('staff', []) if p_.get('opr')}
        == {y['persoon']: min(1 if z['persoon_koppeling'] == 'zeker' else 2 for z in _odata if z.get('persoon') == y['persoon']) for y in _odata if y.get('persoon')})

# soort club (data.json clubsoort) en oefenduels per tegenstander (stats.json oefen_tegenstanders), wens Dave 2-1-2027
_csd = dd.get('clubsoort') or {}
_prof_auto = {m['o'] for m in dd['matches'] if m.get('tp') != 'A' and m.get('c') in ('C', 'P')}
eis('clubsoort: elke club die in de proftijd een profcompetitie tegen VVV speelde is prof (tenzij overig met bron)',
    all(_csd.get(c_, {}).get('s') == 'prof' or (_csd.get(c_, {}).get('s') == 'overig' and _csd[c_].get('bron')) for c_ in _prof_auto))
eis('clubsoort: alleen prof/amateur/overig, amateur en overig altijd met bron of moederclub, alleen tegenstanders',
    all(v_['s'] in ('prof', 'amateur', 'overig') and (v_['s'] == 'prof' or v_.get('bron') or v_.get('moeder')) for v_ in _csd.values())
    and set(_csd) <= {m['o'] for m in dd['matches']})
eis('clubsoort: jeugd- en tweede elftallen hebben de soort van hun moederclub (Jong PSV = prof, besluit Dave 2-1-2027)',
    _csd.get('Jong PSV', {}).get('moeder') == 'PSV' and all(v_['s'] == _csd[v_['moeder']]['s'] for v_ in _csd.values() if v_.get('moeder') and not v_.get('bron') and v_['moeder'] in _csd))
_ot = st['oefen_tegenstanders']
_vc = collections.Counter((m['o'], m.get('tp') or ('A' if m['d'] < '1954-08-01' else 'B')) for m in dd['matches'] if m['c'] == 'V')
eis('oefen_tegenstanders: per club en tijdperk alle oefenduels (met of zonder uitslag), W+G+V sluit',
    all((_ot.get(c_, {}).get({'A': 'amateur', 'B': 'betaald'}[t_]) or {}).get('wedstrijden', -1) + (_ot[c_][{'A': 'amateur', 'B': 'betaald'}[t_]].get('zonder_uitslag') or 0) == n_
        for (c_, t_), n_ in _vc.items())
    and all(b_['W'] + b_['G'] + b_['V'] == b_['wedstrijden'] for r_ in _ot.values() for k_, b_ in r_.items() if k_ in ('betaald', 'amateur')))
eis('oefen_tegenstanders: alleen_oefen precies bij clubs zonder officieel duel; tegenstanders houdt alleen officiële clubs',
    all(bool(r_.get('alleen_oefen')) == (c_ not in st['tegenstanders']) for c_, r_ in _ot.items())
    and set(st['tegenstanders']) == {m['o'] for m in dd['matches'] if m['c'] in b.OFFICIEEL})

# gestaakte duels (besluit Dave 22-12-2026; pipeline/gestaakte_duels.json, gestaakt.py)
import gestaakt as gst, tempfile
_g = [m for m in dd['matches'] if m.get('gestaakt')]
_w = {m.get('wid') or m['d']: m for m in dd['matches']}
_gd = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gestaakte_duels.json'), encoding='utf-8'))['duels']
eis('gestaakt: precies de duels uit gestaakte_duels.json (datum|tegenstander), met hun c_orig',
    sorted(f"{m['d']}|{m['o']}" for m in _g) == sorted(_gd) and all(m['c_orig'] == _gd[f"{m['d']}|{m['o']}"]['c_orig'] for m in _g),
    sorted(f"{m['d']}|{m['o']}" for m in _g))
eis('gestaakt: c blijft X, c_orig gezet, overgespeeld wijst naar een geteld duel',
    all(m['c'] == 'X' and m.get('c_orig') for m in _g) and all(_w[m['overgespeeld']]['c'] != 'X' for m in _g if m.get('overgespeeld')))
eis('gestaakt: geen vaste notitie meer, eigen notities blijven', not any(m.get('note') == gst.VASTE_NOTITIE for m in _g)
    and all(m.get('note') for m in _g if m['d'] in ('1929-03-31', '1956-11-18')))
eis('gestaakt: restant alleen bij Heracles 9-5-1993', [m['d'] for m in _g if m.get('restant')] == ['1993-05-09'])
eis('gestaakt: andere X-duels niet gemarkeerd', not any(m.get('gestaakt') for m in dd['matches'] if m['d'] in ('1907-04-14', '1910-02-20', '1911-02-12', '1923-05-21', '1934-05-13')))
with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as _f:
    json.dump({'duels': {'2000-01-01|Q': {'c_orig': 'C'}}}, _f)
try:
    gst.markeer({'matches': [{'d': '2000-01-01', 'o': 'Q', 'c': 'C'}]}, _f.name); _stop = False
except SystemExit: _stop = True
eis('gestaakt: een duel dat geen X is stopt de bouw', _stop)

# geschrapte duels (besluit Dave 24-12-2026; sectie geschrapt in gestaakte_duels.json)
_gs = [m for m in dd['matches'] if m.get('geschrapt')]
eis('geschrapt: SC Amersfoort - FC VVV 17-10-1982, c X, c_orig C, met eindstand, niet gestaakt',
    [(m['d'], m['o'], m['c'], m.get('c_orig'), m['gf'], m['ga']) for m in _gs] == [('1982-10-17', 'SC Amersfoort', 'X', 'C', 0, 2)]
    and not any(m.get('gestaakt') for m in _gs), _gs and {k: _gs[0].get(k) for k in ('d', 'c', 'c_orig', 'gestaakt')})
eis('geschrapt: trainer van het seizoen ingevuld (uit de staf)', all(m.get('tr') for m in _gs), [m.get('tr') for m in _gs])
eis('geschrapt: telt niet mee in seizoen 1982-1983', st['seizoenen']['1982-1983']['betaald']['wedstrijden']
    == sum(1 for m in dd['matches'] if m['c'] in b.OFFICIEEL and b.seizoen_van(m) == '1982-1983'))
with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as _f:
    json.dump({'duels': {}, 'geschrapt': {'2000-01-01|Q': {'c_orig': 'C'}}}, _f)
try:
    gst.markeer({'matches': [{'d': '2000-01-01', 'o': 'Q', 'c': 'C'}]}, _f.name); _stop = False
except SystemExit: _stop = True
eis('geschrapt: een duel dat geen X is stopt de bouw', _stop)
_xd = {'staff': [{'n': 'A', 'f': 'T', 's': ['1982-1983']}],
       'matches': [{'d': '1982-10-17', 'c': 'X', 'c_orig': 'C'}, {'d': '1982-10-20', 'c': 'X'}]}
bl.oefen_trainers(_xd)
eis('trainer: gestaakt/geschrapt duel krijgt de trainer, een gewoon X-duel niet', [m.get('tr') for m in _xd['matches']] == ['A', None])

# selectie aanvullen met een bron (pipeline/selectie_extra.json, 22-12-2026)
import tempfile as _tf
def _se(inhoud, delen=None):
    with _tf.NamedTemporaryFile('w', suffix='.json', delete=False) as f: json.dump(inhoud, f)
    try: return b.selectie_extra({'a-b': 0}, f.name, delen=delen)
    except SystemExit: return 'stop'
eis('selectie_extra: bekende ID met bron gaat door', _se({'seizoenen': {'1922-1923': [{'id': 'a-b', 'bron': 'plaat'}]}}) == {'1922-1923': [{'id': 'a-b', 'bron': 'plaat'}]})
eis('selectie_extra: onbekende ID stopt de bouw', _se({'seizoenen': {'1922-1923': [{'id': 'x', 'bron': 'plaat'}]}}) == 'stop')
eis('selectie_extra: zonder bron stopt de bouw', _se({'seizoenen': {'1922-1923': [{'id': 'a-b'}]}}) == 'stop')
# deel per regel (29-12-2026): eigen testgeval, los van de data
_DL = {'1954-1955': [{'deel': 'NBVB'}, {'deel': 'KNVB-najaar'}, {'deel': 'KNVB'}]}
_r1 = {'id': 'a-b', 'bron': 'x', 'deel': 'KNVB-najaar'}; _r2 = {'id': 'a-b', 'bron': 'y'}
eis('selectie_extra: bestaand deel gaat door, ook met een tweede regel zonder deel',
    _se({'seizoenen': {'1954-1955': [_r1, _r2]}}, _DL) == {'1954-1955': [_r1, _r2]})
eis('selectie_extra: onbekend deel stopt de bouw', _se({'seizoenen': {'1954-1955': [dict(_r1, deel='KNVB najaar 1954')]}}, _DL) == 'stop'
    and _se({'seizoenen': {'1953-1954': [_r1]}}, _DL) == 'stop')
eis('selectie_extra: tegenstrijdige delen van één speler stoppen de bouw', _se({'seizoenen': {'1954-1955': [_r1, dict(_r2, deel='KNVB')]}}, _DL) == 'stop')
_dz = [r for sz_, r_ in st['seizoenen'].items() for r in r_.get('selectie', []) if r.get('deel')]
eis('selectie_extra: deel in stats.json alleen bij zonder_duel en een bestaand deel van dat seizoen',
    all(r.get('zonder_duel') and any(r['deel'] == y.get('deel') for sz_ in st['seizoenen'] if r in st['seizoenen'][sz_].get('selectie', []) for y in dd.get('seizoen_delen', {}).get(sz_, [])) for r in _dz))
_tl = [e['tekst'] for e in st['tijdlijn'] if e.get('tijdperk') == 'A' and e['soort'] in ('promotie', 'degradatie')]
eis('tijdlijn: degradatie/promotie met het vorige seizoen erbij (niet los "(degradatie)")',
    _tl and all(', na ' in x and ' uit de ' in x for x in _tl) and any(x.startswith('Seizoen 1922-1923') and 'degradatie uit de 1e klasse' in x.lower() for x in _tl), _tl[:3])

# spelers alleen via selectie_extra.json staan in players (22-12-2026)
_zd = {p['id'] for p in dd['players'] if p.get('zonder_duel')}
# zonder vaste namen (29-12-2026): wie zonder duel in players staat, komt uit selectie_extra.json en staat zonder_duel in die selectie
import json as _json
_sx = {(sz, x['id']) for sz, L in _json.load(open('selectie_extra.json', encoding='utf-8')).get('seizoenen', {}).items() for x in L}
_sel_zd = {(sz, x['id']) for sz, r in st['seizoenen'].items() for x in r.get('selectie', []) if x.get('zonder_duel')}
eis('selectie_extra: spelers zonder duel komen uit selectie_extra.json en staan zonder_duel in die selectie',
    bool(_zd) and all(any(i == pid for _, i in _sx) and any((sz, pid) in _sel_zd for sz, i in _sx if i == pid) for pid in _zd), sorted(_zd)[:5])
_pidx = {p['id']: i for i, p in enumerate(dd['players'])}
eis('selectie_extra: spelers zonder duel staan in geen opstelling', not any(l[0] in {_pidx[i] for i in _zd} for m in dd['matches'] for l in (m.get('lu') or [])))

# clubkleuren per seizoensdeel (22-12-2026): per seizoen en deel hoogstens één periode, deel bestaat in seizoen_delen
_ck = dd.get('clubkleuren', [])
_cnt = collections.Counter((s, k.get('deel')) for k in _ck for s in k['seizoenen'])
eis('clubkleuren: geen overlap per seizoen en deel', all(v == 1 for v in _cnt.values()), [k for k, v in _cnt.items() if v > 1][:3])
eis('clubkleuren: elk deel bestaat in seizoen_delen', all(k['deel'] in {x['deel'] for x in dd['seizoen_delen'].get(s, [])}
    for k in _ck if k.get('deel') for s in k['seizoenen']))

# teruggetrokken (besluit Dave 22-12-2026; pipeline/niet_gespeeld.json) en geen minuten bij gestaakte duels
_tt = sorted(m['d'] for m in dd['matches'] if m.get('teruggetrokken'))
eis('teruggetrokken: vier duels (1907 Willem II 2, 1910 Patronaat, 1918 Kinheim, 1920 Purmersteijn)',
    _tt == ['1907-04-14', '1910-02-20', '1918-04-14', '1920-04-18'], _tt)
eis('teruggetrokken: uitslag is een nederlaag', all(m['gf'] < m['ga'] for m in dd['matches'] if m.get('teruggetrokken')))
eis('gestaakt: geen minuten in minuten_per_wedstrijd', not any((m.get('wid') or m['d']) in st['minuten_per_wedstrijd'] for m in _g))

# tussenstand en eindplaats (23-12-2026; build_stats.vvv_eindplaats)
_rows = [['1', 'A', 8, 0, 0, 0, 0, 0, '0', 0], ['2', 'VVV', 8, 0, 0, 0, 0, 0, '0', 1], ['3', 'B', 8, 0, 0, 0, 0, 0, '0', 0]]
eis('eindplaats: uit de VVV-regel van de stand', b.vvv_eindplaats({'rows': _rows}) == {'plaats': '2', 'van': 3})
eis('eindplaats: bij een tussenstand geen afgeleide plaats', b.vvv_eindplaats({'rows': _rows, 'tussenstand': '1911-01-08'}) is None)
eis('eindplaats: eindplaats met bron gaat voor', b.vvv_eindplaats({'rows': _rows, 'tussenstand': '1911-01-08', 'eindplaats': {'plaats': 1, 'clubs': 6, 'bron': 'krant'}})
    == {'plaats': 1, 'van': 6, 'bron': 'krant'})

# clubnamen op de tijdlijn: terug naar VVV in augustus 1955 (dag uit de datum_notitie), geen dubbele regels
_cn = [{'naam': 'VVV', 'volledig': 'Venlosche Voetbal Vereniging', 'van': '1903-02-07'},
       {'naam': "SC VVV '03", 'volledig': "Sportclub VVV '03", 'van': '1954-11-26', 'zeker': True},
       {'naam': 'VVV', 'volledig': 'Venlosche Voetbal Vereniging', 'van': '1955-08',
        'datum_notitie': 'aangenomen op de ledenvergadering van woensdag 10 augustus 1955 (De Volkskrant 08-08-1955)'},
       {'naam': 'FC VVV', 'volledig': 'Football Club VVV', 'van': '1966-07-01'},
       {'naam': 'VVV', 'volledig': 'Venlosche Voetbal Vereniging', 'van': '1985'},
       {'naam': 'VVV-Venlo', 'volledig': 'Venlose Voetbal Vereniging Venlo', 'van': '2003', 'datum_notitie': '1 januari 2003 volgens venlonaren.net'}]
_r = [(x['d'], x['tekst']) for x in b.clubnaam_regels(_cn, '1954-09-12')]
eis('clubnamen: oprichting, SC VVV, weer VVV (10-8-1955), FC VVV, weer VVV (1985), VVV-Venlo', _r == [
    ('1903-02-07', 'Oprichting als Venlosche Voetbal Vereniging (VVV)'), ('1954-11-26', "Naam wordt SC VVV '03 (Sportclub VVV '03)"),
    ('1955-08-10', 'Naam wordt weer VVV'), ('1966-07-01', 'Naam wordt FC VVV (Football Club VVV)'), ('1985', 'Naam wordt weer VVV'),
    ('2003', 'Naam wordt VVV-Venlo (Venlose Voetbal Vereniging Venlo)')], _r)
eis('clubnamen: notitie als subtekst', b.clubnaam_regels(_cn, '1954-09-12')[2]['notitie'].startswith('aangenomen'))
eis('clubnamen: geen dag als de notitie twee datums in die maand noemt', b.dag_uit_notitie('1955-08', '1 augustus 1955 of 10 augustus 1955') == '1955-08')
_w = [x for x in st['tijdlijn'] if x['soort'] == 'naam' and x['tekst'] == 'Naam wordt weer VVV']
eis('tijdlijn: "Naam wordt weer VVV" op 1955-08-10', any(x['d'] == '1955-08-10' and x.get('notitie') for x in _w), _w)

print('\n' + ('alles ok' if not fouten else f'{len(fouten)} fout(en)'))
sys.exit(1 if fouten else 0)
