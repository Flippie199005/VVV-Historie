"""Beheerlaag toepassen bij de bouw (chat C; besluit Dave 10-12-2026: Daves invoer wint).

build_data.py roept toepassen(_d) aan vlak vóór het aanvullen van trainerseizoenen en selecties,
dus nadat alle andere bronnen verwerkt zijn. Bron: pipeline/beheer/beheer_data.json (gevuld door
verwerk_wachtrij.py). Schrijft pipeline/beheer/overschreven.json: waar Daves invoer afwijkt van wat de
andere bronnen gaven (voor de datachats; die overschrijven dat niet, maar melden het aan Dave).
"""
import bisect, json, os, re
import gezag as _gz
import zonder_publiek as _zp
import gestaakt as _gst
import besloten as _bsl
import overlijden as _ovl
import herkomst as _hk

HERE = os.path.dirname(os.path.abspath(__file__))
LAAG = os.path.join(HERE, 'beheer', 'beheer_data.json')
OVERSCHREVEN = os.path.join(HERE, 'beheer', 'overschreven.json')
REG = os.path.join(HERE, 'personen_ids.tsv')
ROL_F = {'trainer': 'T', 'voorzitter': 'Z', 'bestuur': 'B', 'ondersteunend': 'S', 'overig': 'B'}
VELDLABEL = {'a': 'toeschouwers', 'rf': 'scheidsrechter', 'tr': 'trainer', 't': 'aftrap', 'ht': 'ruststand',
             'stadion': 'stadion', 'rd': 'ronde', 'note': 'bijzonderheden', 'ev': 'doelpunten', 'cd': 'kaarten',
             'lu': 'opstelling', 'duur': 'speelduur', 'verlenging': 'speelduur', 'gf': 'uitslag', 'ga': 'uitslag', 'c': 'type', 'h': 'thuis/uit', 'o': 'tegenstander'}


# AFSPRAKEN (bronvermeldingen): geen naam van Dave in een bron. Het beheerscherm en oudere wachtrij-items geven soms
# "Dave (beheerder)" of "Dave" als bron; in data.json wordt dat "beheerder". De wachtrij (wijzigingen.json) blijft zoals hij is.
_DAVE = re.compile(r"\bDave\b(\s*\(beheerder\))?")


def naamloos(naam):
    """Bronnaam zonder de naam van de beheerder: "Dave (beheerder)" en "Dave" → "beheerder"."""
    if not isinstance(naam, str) or 'Dave' not in naam: return naam
    return re.sub(r'\s+', ' ', _DAVE.sub('beheerder', naam)).strip()


def _naamloze_bronnen(x):
    """Zet in de hele beheerlaag elke `bronnen`-lijst met `{naam}` om met naamloos()."""
    if isinstance(x, dict):
        for k, v in x.items():
            if k == 'bronnen' and isinstance(v, list):
                for b in v:
                    if isinstance(b, dict) and 'naam' in b: b['naam'] = naamloos(b['naam'])
            else: _naamloze_bronnen(v)
    elif isinstance(x, list):
        for v in x: _naamloze_bronnen(v)
    return x


def _lees_laag():
    return _naamloze_bronnen(json.load(open(LAAG, encoding='utf-8')))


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
        # een bron met eigen `velden` (gewone woorden, bijv. ["kaarten"]) bevestigt alleen die; anders alle velden van het duel in de laag
        lb = sorted(b['velden']) if isinstance(b.get('velden'), list) and all(isinstance(x, str) for x in b['velden']) else labels
        bestaand = next((x for x in bl if x.get('naam') == b['naam']), None)
        if bestaand:
            bestaand['velden'] = sorted(set(bestaand.get('velden', [])) | set(lb))
            if b.get('notitie'): bestaand['notitie'] = b['notitie']
        else:
            bl.append({'naam': b['naam'], **({'link': b['url']} if b.get('url') else {}), 'velden': lb,
                       **({'notitie': b['notitie']} if b.get('notitie') else {}), 'beheer': True})
    _broncontrole(m)


def _broncontrole(m):
    """Telt de bronnen van een duel opnieuw (zelfde regels als build_data.py bij 'broncontrole'), ook voor bronnen die de
    beheerlaag erbij zet. Zonder dit mist een duel dat via de wachtrij binnenkomt `broncontrole` en lijkt het zonder bronnen."""
    bl = m.get('bronnenlijst') or []
    if not bl: return
    tel = _hk.tel_per_veld(bl)   # alle Wikipedia-artikelen samen één herkomst (herkomst.py)
    alle = list(dict.fromkeys(v for e in bl for v in e.get('velden') or []))
    bc = {'uitslag': tel.get('uitslag', 0), 'opstelling': tel.get('opstelling', 0), 'doelpunten': tel.get('doelpunten', 0),
          'verschillen': sum(len(e.get('verschillen') or []) for e in bl if not e.get('beoordeling')),
          'verschillen_beoordeeld': sum(len(e.get('verschillen') or []) for e in bl if e.get('beoordeling')),
          'alleen_clubarchief': [k for k in alle if all((k not in (e.get('velden') or [])) or str(e.get('naam', '')).startswith('Clubarchief') for e in bl)]}
    bc = {k: v for k, v in bc.items() if v}
    if bc: m['broncontrole'] = bc
    else: m.pop('broncontrole', None)


def _selecties(_d, laag, idx, zonder_effect=None):
    """Past de selectie-acties uit de beheerlaag toe op `squads.s[seizoen]` en de huidige selectie. Idempotent: het draait
    vóór en na het aanvullen uit de opstellingen, zodat een actie voor een speler die alleen via een opstelling in de lijst
    komt (`via: "opstelling"`) ook werkt. `zonder_effect` krijgt acties die niets deden (speler staat niet in de lijst)."""
    P = _d['players']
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
                elif zonder_effect is not None and lst is lijsten[0] and a['actie'] in ('wijzigen', 'vertrokken', 'weghalen'):
                    zonder_effect.append({'seizoen': sz, 'speler': a['id'], 'actie': a['actie']})


def selecties_na_aanvullen(_d):
    """Tweede ronde van de selectie-acties, na het aanvullen uit de opstellingen (build_data.py). Acties die dan nog niets doen,
    komen in `overschreven.json` → `zonder_effect` en geven een waarschuwing in `scripts/check.py`."""
    if not os.path.exists(LAAG):
        return
    laag = _lees_laag()
    idx = {p['id']: i for i, p in enumerate(_d['players'])}
    zonder = []
    _selecties(_d, laag, idx, zonder)
    if os.path.exists(OVERSCHREVEN):
        o = json.load(open(OVERSCHREVEN, encoding='utf-8'))
        o['zonder_effect'] = zonder
        with open(OVERSCHREVEN, 'w', encoding='utf-8') as f:
            json.dump(o, f, ensure_ascii=False, indent=1); f.write('\n')
    print(f"selectie-acties zonder effect: {len(zonder)}")


AM_AFWIJKINGEN = {}      # (sleutel, veld) → afwijking; toepassen() zet ze in overschreven.json
ZONDER_BRON = 'beheerder (geen bron opgegeven)'


def amateur_overlay(brondata):
    """Legt de amateurinvoer uit de beheerlaag (`beheer_data.json` → `amateur`) over de brondata van de amateurtijd
    (`pipeline/amateur/wedstrijden.json`, al ingelezen als `brondata`). Daves invoer wint: een veld uit de laag vervangt het veld in
    het bronbestand (een lijst als `spelers` of `bronnen` helemaal); `None` haalt het veld weg. Nieuwe duels (`nieuw`) komen erbij met
    `tp: "A"`. Bronnen van de wachtrij zonder eigen bronregel komen als `{naam, link?}` in `bronnen`. Het bronbestand zelf blijft ongewijzigd."""
    if not os.path.exists(LAAG): return brondata
    laag = _lees_laag().get('amateur') or {}
    if not laag: return brondata
    W = brondata['wedstrijden']
    per = {f"{w.get('d')}|{w['o']}": w for w in W if w.get('d')}
    for sleutel, rec in laag.items():
        w = per.get(sleutel)
        if w is None:
            d, o = sleutel.split('|', 1)
            w = {'d': d, 'o': o, 'tp': 'A', 'c': 'O', 'bronnen': []}
            W.append(w); per[sleutel] = w
        for k, v in rec['velden'].items():
            if w.get(k) not in (None, '') and w.get(k) != v and not rec.get('nieuw'):
                AM_AFWIJKINGEN[(sleutel, k)] = {'soort': 'amateurduel', 'sleutel': sleutel, 'veld': k, 'was': w.get(k), 'nu': v}
            if v is None: w.pop(k, None)
            else: w[k] = v
        namen = {b.get('naam') for b in w.get('bronnen') or []}
        for b in rec.get('bronnen', []):
            if b['naam'] != 'beheerder (geen bron opgegeven)' and b['naam'] not in namen:
                # velden: wat de bron levert (uit de wachtrij, anders afgeleid); een bron die het duel met uitslag noemt telt ook voor de uitslag
                vl = [v for v in (b.get('velden') or []) if isinstance(v, str)] or (['uitslag', 'verslag'] if isinstance(w.get('gf'), int) and isinstance(w.get('ga'), int) else ['verslag'])
                w.setdefault('bronnen', []).append({'naam': b['naam'], **({'url': b['url']} if b.get('url') else {}), 'velden': vl}); namen.add(b['naam'])
        w['via_beheer'] = True
    return brondata


def standen(_d, laag):
    """Stand uit de wachtrij (`standen[seizoen]`, uit stand_ophalen.py: ESPN en Wikipedia gelijk) over tables[seizoen].
    Alleen als die stand minstens zo ver is als de brondata (som van het aantal gespeelde duels); is standings_vb.txt
    verder, dan wint die. VVV-rij (kolom 10) volgt de naam van VVV in de bestaande stand."""
    for sz, rec in sorted(laag.get('standen', {}).items()):
        rows = rec['velden']['rows']
        t = _d['tables'].get(sz)
        if t and sum(int(r[2]) for r in t['rows']) > sum(r[2] for r in rows): continue
        vvv = {r[1] for r in (t or {}).get('rows', []) if len(r) > 9 and r[9]}
        nieuw = {'src': ', '.join(b['naam'] for b in rec['bronnen']),
                 'rows': [[str(r[0]), r[1], *r[2:8], str(r[8]), 1 if (r[1] in vvv or re.match(r'^(FC )?VVV(-Venlo)?$', r[1])) else 0] for r in rows]}
        if rec['velden'].get('bijgewerkt'): nieuw['bijgewerkt'] = rec['velden']['bijgewerkt']
        links = [b['url'] for b in rec['bronnen'] if b.get('url')]
        if links: nieuw['link'] = links[0]
        if t and t.get('notitie'): nieuw['notitie'] = t['notitie']
        _d['tables'][sz] = nieuw


def _seizoen(m):
    if m.get('s'): return m['s']
    j, mnd = int(m['d'][:4]), int(m['d'][5:7])
    return f'{j}-{j + 1}' if mnd >= 7 else f'{j - 1}-{j}'


def trainer_uit_staf(m, M, staf):
    """Trainer bij een via de beheerlaag/automatische invoer toegevoegd duel zonder `tr` (22-12-2026; Dave: "dat was toch
    Marinus Dijkhuizen gewoon"). Eén hoofdtrainer (staf `f: "T"`) in het seizoen: die. Meer: de trainer van het vorige officiële
    duel in hetzelfde seizoen als dat een van hen is. Anders leeg laten en melden. `src.tr = "staf"`. Bestaande `tr` blijft."""
    if m.get('tr') or m.get('c') == 'V' or m.get('tp') == 'A': return None
    sz = _seizoen(m)
    namen = [s['n'] for s in staf if s.get('f') == 'T' and sz in (s.get('s') or [])]
    naam = namen[0] if len(namen) == 1 else None
    if len(namen) > 1:
        vorige = [x for x in M if x is not m and x['d'] < m['d'] and x.get('c') != 'V' and x.get('tp') != 'A' and _seizoen(x) == sz and x.get('tr')]
        if vorige and vorige[-1]['tr'] in namen: naam = vorige[-1]['tr']
    if not naam:
        print(f"LET OP: geen trainer voor {m['d']} {m['o']} uit de staf ({len(namen)} hoofdtrainers in {sz}); vul tr in via het beheerscherm")
        return None
    m['tr'] = naam
    m.setdefault('src', {})['tr'] = 'staf'
    return naam


def oefen_trainers(_d):
    """Trainer bij oefenduels (c "V") zonder `tr` uit de staf-seizoenen (besluit Dave 22-12-2026). build_data.py roept dit aan
    ná het aanvullen van de trainerseizoenen uit de officiële duels. Eén hoofdtrainer (staf `f: "T"`) in het seizoen: die.
    Meer: de trainer van het dichtstbijzijnde officiële duel ervóór in hetzelfde seizoen, anders (zomeroefenduels) die van het
    eerste officiële duel erna, mits dat een van de hoofdtrainers van dat seizoen is. Geen hoofdtrainer in de staf: leeg.
    De staf heeft geen datums, alleen seizoenen (juli hoort bij het nieuwe seizoen). `src.tr = "staf"`. Bestaande `tr` blijft.
    Ook bij gestaakte en geschrapte duels (c "X" met `c_orig`; besluit Dave 24-12-2026), met dezelfde regel."""
    per_sz = {}
    for s in _d['staff']:
        if s.get('f') == 'T':
            for sz in s.get('s') or []: per_sz.setdefault(sz, []).append(s['n'])
    off = {}
    for x in _d['matches']:
        if x.get('c') not in ('V', 'X') and x.get('tr') and not x.get('ploeg'): off.setdefault(_seizoen(x), []).append(x)
    telling = {'ingevuld': 0, 'geen_trainer_in_staf': 0, 'niet_eenduidig': 0}
    for m in _d['matches']:
        niet_tellend = m.get('c') == 'X' and m.get('c_orig')   # gestaakt of geschrapt
        if (m.get('c') != 'V' and not niet_tellend) or m.get('tr') or m.get('ploeg'): continue
        sz = _seizoen(m)
        namen = per_sz.get(sz, [])
        naam = namen[0] if len(namen) == 1 else None
        if len(namen) > 1:
            L = off.get(sz, [])
            voor = [x for x in L if x['d'] <= m['d']]
            na = [x for x in L if x['d'] > m['d']]
            kand = voor[-1] if voor else (na[0] if na else None)
            if kand and kand['tr'] in namen: naam = kand['tr']
        if not naam:
            telling['geen_trainer_in_staf' if not namen else 'niet_eenduidig'] += 1
            continue
        m['tr'] = naam
        m.setdefault('src', {})['tr'] = 'staf'
        telling['ingevuld'] += 1
    print('trainers bij oefenduels (en gestaakte/geschrapte duels) uit de staf:', telling)
    return telling


def toepassen(_d):
    _toepassen(_d)
    _zp.markeer(_d)   # duels zonder publiek (coronamaatregelen, besluit Dave 21-12-2026), na Daves invoer
    _gst.markeer(_d)  # gestaakte duels: gestaakt, c_orig, overgespeeld (besluit Dave 22-12-2026)
    _gst.markeer_niet_gespeeld(_d)   # teruggetrokken (besluit Dave 22-12-2026)
    _bsl.markeer(_d)  # besloten oefenduels volgens Wikipedia (verzoek Dave 24-12-2026)


def _toepassen(_d):
    if not os.path.exists(LAAG):
        return
    laag = _lees_laag()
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
        _ovl.na_volledige_datum(p)   # een volledige dd uit het beheerscherm vervangt een onvolledige sterfdatum (dj)
        p['pbron'] = sorted({naamloos(x) for x in p.get('pbron', [])} | {b['naam'] for b in rec['bronnen']})

    # wedstrijden
    M = _d['matches']
    per_sleutel = {f"{m['d']}|{m['o']}": m for m in M}
    bron_keuzes, onbeslist = [], []

    # waarnemingen per duel uit alle records van dat duel (nieuwe_wedstrijden + wedstrijden): een latere controle (aanvulling,
    # controleronde voetbalarchieven.nl) staat in `wedstrijden`, het veld vaak in `nieuwe_wedstrijden` (20-12-2026)
    wn_alle = {}
    for _deel in ('nieuwe_wedstrijden', 'wedstrijden'):
        for _s, _r in laag.get(_deel, {}).items():
            if _r.get('waarnemingen'): wn_alle[_s] = _gz.voeg_waarnemingen_samen(wn_alle.get(_s), _r['waarnemingen'])

    def twee_bronnen(m, k, waarde, rec, sleutel):
        """Twee-bronnenregel (gezag.py) voor `a` en `ev` bij invoer uit bronnen: bevestigen twee of meer bronnen een andere waarde dan
        het item, dan staat die; staat er al een waarde uit andere brondata, dan wint het item alleen met twee bronnen.
        → de waarde die erin komt, of None als de bestaande waarde blijft."""
        wn = ((wn_alle.get(sleutel) if sleutel in wn_alle else rec.get('waarnemingen')) or {}).get(k) or []
        n_rec = len([b for b in rec.get('bronnen', []) if b['naam'] != ZONDER_BRON])
        if k == 'cd':
            # kaarten: één bron is genoeg (besluit Dave 19-12-2026); de waarde blijft, latere bronnen controleren. Eén bron → markering
            # `een_bron_velden: ["kaarten"]`; twee bronnen met dezelfde kaarten → markering weg; andere kaarten → melding in overschreven.json
            if not wn: return waarde
            n_item, reden = _gz.besluit_cd(rec['velden'].get('cd') or [], wn)      # de kaarten van het item (met persoons-ID's)
            if reden:
                onbeslist.append({'sleutel': sleutel, 'veld': 'cd (kaarten)', 'was': f'{len(waarde)} kaart(en) op de site',
                                  'nu': 'twee bronnen geven andere kaarten' if reden == 'twee_bronnen' else 'een andere bron geeft andere kaarten',
                                  'waarnemingen': [{'bron': x['bron'], 'w': x['w']} for x in wn]})
            if m.get('cd') not in (None, [], '') and m.get('cd') != waarde and n_item < 2:   # andere brondata blijft staan
                onbeslist.append({'sleutel': sleutel, 'veld': 'cd (kaarten)', 'was': 'andere brondata (blijft staan)', 'nu': f'lijst van {len(waarde)}'})
                return None
            ebv = [x for x in m.get('een_bron_velden') or [] if x != 'kaarten']
            if n_item < 2: ebv.append('kaarten')
            if ebv: m['een_bron_velden'] = ebv
            else: m.pop('een_bron_velden', None)
            return waarde
        if k == 'ev':
            waarde, wijz = _gz.besluit_ev(waarde, wn, n_rec)
            for w in wijz:
                (bron_keuzes if w['reden'] == 'twee_bronnen' else onbeslist).append(
                    {'sleutel': sleutel, 'veld': f"ev (doelpunt {w['nr']})", 'was': w['was'], 'nu': w['nu'],
                     **({'bronnen': w['bronnen']} if w['reden'] == 'twee_bronnen' else {'waarnemingen': [{'bron': x['bron'], 'w': x['w'][w['nr'] - 1]} for x in wn if len(x['w']) == len(waarde)]})})
            n_item = n_rec if not wn else sum(1 for x in wn if _gz.minuten(waarde) == x['w'])
        else:
            nieuw, reden = _gz.besluit_getal(waarde, wn, n_rec)
            if reden:
                (bron_keuzes if reden == 'twee_bronnen' else onbeslist).append(
                    {'sleutel': sleutel, 'veld': k, 'was': waarde, 'nu': nieuw,
                     **({'bronnen': sorted(x['bron'] for x in wn if x['w'] == nieuw)} if reden == 'twee_bronnen' else {'waarnemingen': wn})})
            waarde = nieuw
            n_item = n_rec if not wn else _gz.tel(waarde, wn)
        oud = m.get(k)
        if oud not in (None, '', []) and oud != waarde and n_item < 2:
            onbeslist.append({'sleutel': sleutel, 'veld': k, 'was': 'andere brondata (blijft staan)', 'nu': waarde if not isinstance(waarde, list) else f'lijst van {len(waarde)}'})
            return None
        return waarde

    def zet_velden(m, velden, sleutel, rec=None):
        gz = (rec or {}).get('gezag') or {}
        for k, waarde in velden.items():
            if k in ('bronnen_weg', 'geen_selectielijst'): continue
            if k == 'lu' and waarde is not None: waarde = [_lu_regel(l, idx) for l in waarde]
            elif k in ('ev', 'cd') and waarde is not None: waarde = [_gebeurtenis(e, idx) for e in waarde]
            van_dave = gz.get(k, 'dave') == 'dave'          # zonder gezag (oude invoer) geldt het als Daves invoer
            if not van_dave and k in _gz.TWEEBRONNEN_VELDEN and waarde is not None:
                waarde = twee_bronnen(m, k, waarde, rec, sleutel)
                if waarde is None: continue
            oud = m.get(k)
            if van_dave and oud not in (None, '', []) and oud != waarde:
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
        zet_velden(m, {k: x for k, x in rec['velden'].items() if k not in ('d', 'o')}, sleutel, rec)
        _bronnenlijst(m, rec['bronnen'], rec['velden'])
        trainer_uit_staf(m, M, _d['staff'])

    for sleutel, rec in laag.get('wedstrijden', {}).items():
        m = per_sleutel.get(sleutel)
        if not m: raise SystemExit(f'beheer_data.json: wedstrijd {sleutel} bestaat niet meer (tegenstander of datum gewijzigd?)')
        zet_velden(m, rec['velden'], sleutel, rec)
        weg = set(rec['velden'].get('bronnen_weg') or [])
        if weg: m['bronnenlijst'] = [b for b in m.get('bronnenlijst', []) if b.get('naam') not in weg]
        _bronnenlijst(m, rec['bronnen'], rec['velden'])
    # selecties (nogmaals na het aanvullen uit de opstellingen: selecties_na_aanvullen)
    _selecties(_d, laag, idx)
    # bronnen van een selectie (krant + datum, boek, De Sloef): `squads.bronnen[seizoen]` = [{naam, link?}]
    for sz, rec in laag.get('selecties', {}).items():
        br = [{'naam': b['naam'], **({'link': b['url']} if b.get('url') else {})} for b in rec.get('bronnen', [])
              if b.get('naam') and b['naam'] != 'beheerder (geen bron opgegeven)']
        if br: _d['squads'].setdefault('bronnen', {})[sz] = br

    standen(_d, laag)

    overschreven.extend(AM_AFWIJKINGEN.values())
    with open(OVERSCHREVEN, 'w', encoding='utf-8') as f:
        json.dump({'_uitleg': 'Gegenereerd door beheer_laag.py: waar Daves invoer (beheer_data.json) afwijkt van wat de andere '
                              'bronnen gaven. Daves eigen invoer (beheerscherm, of een chat op uitdrukkelijk besluit van Dave) wint (besluit 10-12-2026; '
                              'aangescherpt 16-12-2026). `afwijkingen` = alleen die invoer. Automatische invoer en invoer uit bronnen valt onder de '
                              'twee-bronnenregel voor toeschouwers en doelpuntminuten (pipeline/gezag.py): `bron_keuzes` = waar twee of meer bronnen '
                              'een andere waarde gaven en de site die volgt, `onbeslist` = één bron tegen één bron. Datachats overschrijven dit niet; '
                              'twijfel je, meld het in STATUS.md.',
                   'afwijkingen': overschreven, 'bron_keuzes': bron_keuzes, 'onbeslist': onbeslist}, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print(f"beheerlaag: {len(laag.get('wedstrijden', {}))} wedstrijden, {len(laag.get('nieuwe_wedstrijden', {}))} nieuwe wedstrijden, "
          f"{len(laag.get('personen', {}))} personen, {len(laag.get('nieuwe_personen', {}))} nieuwe personen, "
          f"{len(laag.get('selecties', {}))} selecties; {len(overschreven)} afwijkingen van andere bronnen door Daves invoer, "
          f"{len(bron_keuzes)} bronkeuzes, {len(onbeslist)} onbeslist")
