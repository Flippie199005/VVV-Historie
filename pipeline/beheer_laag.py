"""Beheerlaag toepassen bij de bouw (chat C; besluit Dave 10-12-2026: Daves invoer wint).

build_data.py roept toepassen(_d) aan vlak vóór het aanvullen van trainerseizoenen en selecties,
dus nadat alle andere bronnen verwerkt zijn. Bron: pipeline/beheer/beheer_data.json (gevuld door
verwerk_wachtrij.py). Schrijft pipeline/beheer/overschreven.json: waar Daves invoer afwijkt van wat de
andere bronnen gaven (voor de datachats; die overschrijven dat niet, maar melden het aan Dave).
"""
import bisect, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
LAAG = os.path.join(HERE, 'beheer', 'beheer_data.json')
OVERSCHREVEN = os.path.join(HERE, 'beheer', 'overschreven.json')
REG = os.path.join(HERE, 'personen_ids.tsv')
ROL_F = {'trainer': 'T', 'voorzitter': 'Z', 'bestuur': 'B', 'overig': 'B'}
VELDLABEL = {'a': 'toeschouwers', 'rf': 'scheidsrechter', 'tr': 'trainer', 't': 'aftrap', 'ht': 'ruststand',
             'stadion': 'stadion', 'rd': 'ronde', 'note': 'bijzonderheden', 'ev': 'doelpunten', 'cd': 'kaarten',
             'lu': 'opstelling', 'duur': 'speelduur', 'verlenging': 'speelduur', 'gf': 'uitslag', 'ga': 'uitslag', 'c': 'type', 'h': 'thuis/uit', 'o': 'tegenstander'}


def _lu_regel(l, idx):
    r = [idx[l['id']], 1 if l.get('basis') else 0, int(l.get('goals') or 0), int(l.get('geel') or 0),
         int(l.get('rood') or 0), str(l.get('wissel') or '')]
    while len(r) > 2 and not r[-1]: r.pop()
    return r


def _gebeurtenis(e, idx):
    x = {k: v for k, v in e.items() if k not in ('id', 'notitie')}
    if e.get('id'):
        if e['id'] in idx: x['i'] = idx[e['id']]
        else: x['p'] = e['id']           # geen VVV-speler (bijv. eigen doelpunt tegenstander met ID): naam blijft staan
    return x


def _bronnenlijst(m, bronnen, velden):
    labels = sorted({VELDLABEL.get(k, k) for k in velden if k not in ('bronnen_weg', 'geen_selectielijst', 'd')})
    bl = m.setdefault('bronnenlijst', [])
    for b in bronnen:
        bestaand = next((x for x in bl if x.get('naam') == b['naam']), None)
        if bestaand:
            bestaand['velden'] = sorted(set(bestaand.get('velden', [])) | set(labels))
        else:
            bl.append({'naam': b['naam'], **({'link': b['url']} if b.get('url') else {}), 'velden': labels, 'beheer': True})


def toepassen(_d):
    if not os.path.exists(LAAG):
        return
    laag = json.load(open(LAAG, encoding='utf-8'))
    overschreven = []
    P = _d['players']

    # nieuwe personen eerst, zodat opstellingen en selecties ze kunnen gebruiken
    reg_ids = set()
    for regel in open(REG, encoding='utf-8'):
        if not regel.startswith('#') and regel.strip(): reg_ids.add(regel.split('\t')[0].strip())
    nieuw_reg = []
    for pid, rec in laag.get('nieuwe_personen', {}).items():
        v = rec['velden']
        basis = {k: v[k] for k in ('fn', 'b', 'gp', 'dd', 'dp', 'pos', 'l') if v.get(k)}
        if v['rol'] == 'speler':
            if not any(p['id'] == pid for p in P):
                P.append({'n': v['n'], 'b': v.get('b', ''), 'id': pid, **basis, 'pbron': [b['naam'] for b in rec['bronnen']]})
        elif not any(s['id'] == pid for s in _d['staff']):
            _d['staff'].append({'n': v['n'], 'b': v.get('b', ''), 'dd': v.get('dd', ''), 'f': ROL_F[v['rol']],
                                'l': v.get('l', ''), 's': [], 'u': '', 'id': pid, **{k: basis[k] for k in ('fn', 'gp', 'dp') if k in basis}})
        if pid not in reg_ids: nieuw_reg.append(f"{pid}\t{v['n']}\n")
    if nieuw_reg:
        with open(REG, 'a', encoding='utf-8') as f: f.writelines(nieuw_reg)
    idx = {p['id']: i for i, p in enumerate(P)}

    # persoonsgegevens: beheer overschrijft
    alle = {p['id']: p for p in P} | {s['id']: s for s in _d['staff']}
    for pid, rec in laag.get('personen', {}).items():
        p = alle.get(pid)
        if not p: raise SystemExit(f'beheer_data.json: onbekende persoon {pid}')
        for k, waarde in rec['velden'].items():
            if p.get(k) not in (None, '') and p.get(k) != waarde:
                overschreven.append({'soort': 'persoon', 'sleutel': pid, 'veld': k, 'was': p[k], 'nu': waarde})
            if waarde in (None, ''): p.pop(k, None)
            else: p[k] = waarde
        p['pbron'] = sorted(set(p.get('pbron', [])) | {b['naam'] for b in rec['bronnen']})

    # wedstrijden
    M = _d['matches']
    per_sleutel = {f"{m['d']}|{m['o']}": m for m in M}
    def zet_velden(m, velden, sleutel):
        for k, waarde in velden.items():
            if k in ('bronnen_weg', 'geen_selectielijst'): continue
            if k == 'lu' and waarde is not None: waarde = [_lu_regel(l, idx) for l in waarde]
            elif k in ('ev', 'cd') and waarde is not None: waarde = [_gebeurtenis(e, idx) for e in waarde]
            oud = m.get(k)
            if oud not in (None, '', []) and oud != waarde:
                overschreven.append({'soort': 'wedstrijd', 'sleutel': sleutel, 'veld': k,
                                     'was': oud if not isinstance(oud, list) else f'lijst van {len(oud)}',
                                     'nu': waarde if not isinstance(waarde, list) else f'lijst van {len(waarde)}'})
            if waarde is None: m.pop(k, None)
            else: m[k] = waarde
            if k not in ('d', 'o', 'c', 'h'): m.setdefault('src', {})[k] = 'beheer'
    # eerst nieuwe wedstrijden, dan wijzigingen: een wijziging kan een via het beheer ingevoerde wedstrijd betreffen
    for sleutel, rec in laag.get('nieuwe_wedstrijden', {}).items():
        if sleutel in per_sleutel:            # inmiddels ook uit een andere bron binnen: beheer wint per veld
            m = per_sleutel[sleutel]
        else:
            v = rec['velden']; m = {'d': v['d'], 'c': v['c'], 'h': int(v['h']), 'o': v['o']}
            datums = [x['d'] for x in M]
            pos = bisect.bisect_right(datums, v['d'])
            if pos and M[pos - 1].get('k') is not None: m['k'] = M[pos - 1]['k']   # clubnaam van toen
            M.insert(pos, m); per_sleutel[sleutel] = m
            m['src'] = {'beheer': 'nieuw'}
        zet_velden(m, {k: x for k, x in rec['velden'].items() if k not in ('d', 'o')}, sleutel)
        _bronnenlijst(m, rec['bronnen'], rec['velden'])

    for sleutel, rec in laag.get('wedstrijden', {}).items():
        m = per_sleutel.get(sleutel)
        if not m: raise SystemExit(f'beheer_data.json: wedstrijd {sleutel} bestaat niet meer (tegenstander of datum gewijzigd?)')
        zet_velden(m, rec['velden'], sleutel)
        weg = set(rec['velden'].get('bronnen_weg') or [])
        if weg: m['bronnenlijst'] = [b for b in m.get('bronnenlijst', []) if b.get('naam') not in weg]
        _bronnenlijst(m, rec['bronnen'], rec['velden'])
    # selecties
    huidig = _d.get('squad') or {}
    for sz, rec in laag.get('selecties', {}).items():
        lijsten = [_d['squads']['s'].setdefault(sz, [])]
        if huidig.get('s') == sz: lijsten.append(huidig['p'])
        for lst in lijsten:
            for a in rec['acties']:
                i = idx.get(a['id'])
                if i is None: continue
                x = next((y for y in lst if y['i'] == i), None)
                if a['actie'] == 'toevoegen' and x is None:
                    lst.append({'i': i, 'nr': str(a.get('nr') or ''), 'pos': a.get('pos') or P[i].get('pos', ''),
                                'k': 1 if (a.get('pos') or P[i].get('pos')) == 'K' else 0, 'via': 'beheer'})
                elif a['actie'] == 'wijzigen' and x is not None:
                    if 'nr' in a: x['nr'] = str(a['nr'] or '')
                    if 'pos' in a: x['pos'] = a['pos']; x['k'] = 1 if a['pos'] == 'K' else 0
                    if a.get('vertrokken') is False: x.pop('vertrokken', None)
                elif a['actie'] == 'vertrokken' and x is not None:
                    x['vertrokken'] = a.get('per') or True
                elif a['actie'] == 'weghalen' and x is not None:
                    lst.remove(x)

    with open(OVERSCHREVEN, 'w', encoding='utf-8') as f:
        json.dump({'_uitleg': 'Gegenereerd door beheer_laag.py: waar Daves invoer (beheer_data.json) afwijkt van wat de andere '
                              'bronnen gaven. Daves invoer wint (besluit 10-12-2026). Datachats overschrijven dit niet; '
                              'twijfel je, meld het in STATUS.md.',
                   'afwijkingen': overschreven}, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print(f"beheerlaag: {len(laag.get('wedstrijden', {}))} wedstrijden, {len(laag.get('nieuwe_wedstrijden', {}))} nieuwe wedstrijden, "
          f"{len(laag.get('personen', {}))} personen, {len(laag.get('nieuwe_personen', {}))} nieuwe personen, "
          f"{len(laag.get('selecties', {}))} selecties; {len(overschreven)} afwijkingen van andere bronnen")
