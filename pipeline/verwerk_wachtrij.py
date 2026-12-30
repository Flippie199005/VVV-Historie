"""Wachtrij uit het beheerscherm automatisch verwerken (chat C; besluit Dave 10-12-2026).

Leest pipeline/beheer/wijzigingen.json (items met status 'nieuw'), controleert elk item en zet het
in pipeline/beheer/beheer_data.json. Daarna:
  goedgekeurd → status 'verwerkt', reactie "Automatisch verwerkt …"
  fout        → status 'afgewezen', reactie met de reden (Dave ziet die in het tabblad Wachtrij)
build_data.py past beheer_data.json als laatste laag toe (beheer_laag.py): Daves eigen invoer wint; automatische invoer en invoer
uit bronnen (gezag 'bron', zie gezag.py) valt onder de twee-bronnenregel voor toeschouwers en doelpuntminuten.

Draaien vanuit pipeline/ vóór build_data.py:  python3 verwerk_wachtrij.py
Formaat van de wachtrij: beheer/LEESMIJ.md. Formaat van beheer_data.json: docs/DATAMODEL.md (Beheerlaag).
"""
import json, os, re, sys
from datetime import datetime
from zoneinfo import ZoneInfo
import wedstrijd_ids as _wid
import gezag as _gezag
from beheer_laag import naamloos   # geen naam van de beheerder in een bron (AFSPRAKEN): "Dave (beheerder)" → "beheerder"

HERE = os.path.dirname(os.path.abspath(__file__))
WACHTRIJ = os.path.join(HERE, 'beheer', 'wijzigingen.json')
LAAG = os.path.join(HERE, 'beheer', 'beheer_data.json')
DATA = os.path.join(HERE, '..', 'site', 'data.json')
REG = os.path.join(HERE, 'personen_ids.tsv')

WEDSTRIJDVELDEN = {'a', 'rf', 'tr', 't', 'ht', 'stadion', 'rd', 'note', 'ev', 'cd', 'lu', 'gf', 'ga', 'bronnen_weg', 'duur', 'verlenging'}
NIEUWE_WEDSTRIJD_VERPLICHT = {'d', 'c', 'h', 'o', 'gf', 'ga'}
PERSOONSVELDEN = {'n', 'fn', 'b', 'gp', 'dd', 'dp', 'pos', 'l'}
AMATEUR = os.path.join(HERE, 'amateur', 'wedstrijden.json')
# velden van een duel in de brondata van de amateurtijd (zie `_uitleg` in amateur/wedstrijden.json en DATAMODEL); tp en src zet de bouw zelf
AMATEURVELDEN = {'seizoen', 'd', 'c', 'h', 'o', 'plaats', 'gf', 'ga', 'ht', 'rf', 'rd', 'competitie', 'note', 'spelers', 'spelers_notitie', 'genoemd',
                 'ev', 'een_bron', 'status', 'soort', 'toernooi', 'prijs', 'duur', 'verlenging', 'stadion', 'invallers', 'uitgevallen', 'bronnen',
                 'datum_notitie', 'mp', 'c_notitie'}
AMATEUR_NIEUW_VERPLICHT = {'d', 'o', 'h', 'seizoen', 'status'}
AMATEURSTATUS = {'één bron', 'bevestigd', 'datum ontbreekt', 'uitslag ontbreekt'}
ROLLEN = {'speler', 'trainer', 'voorzitter', 'bestuur', 'ondersteunend', 'overig'}
WISSEL = re.compile(r'^([IU](\d+(\+\d+)?)?)(/[IU](\d+(\+\d+)?)?)?$')
DATUM = re.compile(r'^\d{4}(-\d{2}(-\d{2})?)?$')
TYPES = {'C', 'B', 'P', 'R', 'V', 'O', 'X'}   # geen E meer (Intertoto = zomertoernooi, besluit Dave 28-12-2026)
ZONDER_BRON = 'beheerder (geen bron opgegeven)'

LEEG_LAAG = {
    '_uitleg': ['Beheerlaag: alles wat Dave via beheer/beheer.html invoert, automatisch overgezet door verwerk_wachtrij.py.',
                'build_data.py past dit als laatste laag toe (beheer_laag.py): Daves invoer wint van alle andere bronnen (besluit 10-12-2026).',
                'Niet met de hand bewerken behalve om een fout te herstellen; schema in docs/DATAMODEL.md (Beheerlaag).',
                'Sleutel wedstrijden: "datum|tegenstander" (zoals in data.json). Personen: persoons-ID. Selecties: seizoen.'],
    'wedstrijden': {}, 'nieuwe_wedstrijden': {}, 'amateur': {}, 'personen': {}, 'nieuwe_personen': {}, 'selecties': {}, 'standen': {}}


class Afgewezen(Exception):
    pass


def lees(pad, standaard=None):
    if not os.path.exists(pad): return standaard
    return json.load(open(pad, encoding='utf-8'))


def schrijf(pad, obj):
    # zelfde formaat als het beheerscherm (json.dump(..., ensure_ascii=False, indent=1))
    with open(pad, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write('\n')


def wedstrijd_ids(M):
    """Vaste wedstrijd-ID's: het veld `wid` uit data.json (zie wedstrijd_ids.py)."""
    return _wid.ids_van(M)


def herbereken_gezag(laag, items):
    """Zet bij elk duel in de laag per veld het gezag (`rec['gezag']`) en de samengevoegde `waarnemingen`, afgeleid uit de items
    die erbij horen (`rec['wijzigingen']`, in volgorde: een later item over hetzelfde veld bepaalt het gezag). Draait elke keer
    opnieuw, dus ook oudere invoer krijgt het goed."""
    per_id = {x['id']: x for x in items}
    for deel in ('wedstrijden', 'nieuwe_wedstrijden'):
        for rec in laag.get(deel, {}).values():
            gz, wn = {}, []
            for i in rec.get('wijzigingen', []):
                it = per_id.get(i)
                if not it: continue
                g = _gezag.gezag_van(it)
                for k in (it.get('velden') or {}):
                    if k not in (it.get('overgeslagen') or []): gz[k] = g
                if it.get('waarnemingen'): wn.append(it['waarnemingen'])
            rec['gezag'] = gz
            if wn: rec['waarnemingen'] = _gezag.voeg_waarnemingen_samen(*wn)
            else: rec.pop('waarnemingen', None)


def main():
    rij = lees(WACHTRIJ)
    if not rij: print('geen wachtrij'); return
    nieuw = [w for w in rij['wijzigingen'] if w.get('status') == 'nieuw']
    if not nieuw:
        laag = lees(LAAG)
        if laag:                                   # ook zonder nieuwe items: gezag en waarnemingen bijwerken (oudere invoer)
            voor = json.dumps(laag, sort_keys=True)
            herbereken_gezag(laag, rij['wijzigingen'])
            if json.dumps(laag, sort_keys=True) != voor: schrijf(LAAG, laag); print('wachtrij: niets nieuw; gezag in de laag bijgewerkt'); return
        print('wachtrij: niets nieuw'); return
    laag = lees(LAAG) or json.loads(json.dumps(LEEG_LAAG))
    for k, v in LEEG_LAAG.items(): laag.setdefault(k, json.loads(json.dumps(v)))
    d = lees(DATA)
    M = d['matches']
    per_wid = dict(zip(wedstrijd_ids(M), M))
    bestaand_dko = {f"{m['d']}|{m['o']}" for m in M}
    am_bron = lees(AMATEUR, {'wedstrijden': []})['wedstrijden']
    am_sleutels = {f"{x.get('d')}|{x['o']}" for x in am_bron if x.get('d')}
    ids_reg = set()
    for regel in open(REG, encoding='utf-8'):
        if regel.startswith('#') or not regel.strip(): continue
        ids_reg.add(regel.split('\t')[0].strip())
    spelers = {p['id'] for p in d['players']}
    personen = spelers | {s['id'] for s in d['staff']} | ids_reg | set(laag['nieuwe_personen'])
    spelers_nu = spelers | {k for k, v in laag['nieuwe_personen'].items() if v['velden'].get('rol') == 'speler'}
    nu = datetime.now(ZoneInfo('Europe/Amsterdam'))

    def bronnen_van(w):
        b = [x for x in (w.get('bronnen') or []) if re.search(r'[A-Za-z0-9]', x.get('naam') or '')]   # '-' of "'" telt niet als bron
        b = [{**x, 'naam': naamloos(x['naam'])} if isinstance(x, dict) else x for x in b]   # kopie: de wachtrij zelf blijft ongewijzigd
        # Geen bron: toch verwerken (Daves invoer wint), met een vaste bronvermelding en een waarschuwing
        return b or [{'naam': ZONDER_BRON}]

    def check_persoon_id(pid, wat):
        if pid not in personen: raise Afgewezen(f'{wat}: onbekende persoon "{pid}"')

    def check_lijsten(v, gf, ga):
        def wat(e, soort): return f"{soort} {e['m']}'" if e.get('m') else f"{soort} {'-'.join(map(str, e.get('s') or []))}".strip()
        for e in v.get('ev') or []:          # doelpuntenmaker of minuut onbekend mag (geen id/p, geen m)
            if e.get('v') not in (0, 1): raise Afgewezen(f"{wat(e, 'doelpunt')}: v moet 0 of 1 zijn")
            if e.get('id') and (e['v'] == 1 or e.get('f') == 'ed'): check_persoon_id(e['id'], wat(e, 'doelpunt'))
            if e.get('f') not in (None, '', 'pen', 'ed'): raise Afgewezen(f"{wat(e, 'doelpunt')}: onbekende soort {e['f']}")
        if v.get('ev') is not None and gf is not None and ga is not None:
            v1 = sum(1 for e in v['ev'] if e['v'] == 1); v0 = sum(1 for e in v['ev'] if e['v'] == 0)
            if (v1, v0) != (gf, ga):
                raise Afgewezen(f'de doelpunten ({v1} voor VVV, {v0} tegen) passen niet bij de uitslag ({gf}-{ga} voor VVV-tegen)')
        for k in v.get('cd') or []:
            if k.get('k') not in ('y', 'yr', 'r'): raise Afgewezen(f"{wat(k, 'kaart')}: soort moet y, yr of r zijn")
            if not (k.get('id') or k.get('p')): raise Afgewezen(f"{wat(k, 'kaart')}: geen speler")
            if k.get('id') and k.get('v') == 1: check_persoon_id(k['id'], wat(k, 'kaart'))
        gezien = set()
        for l in v.get('lu') or []:
            if not l.get('id'): raise Afgewezen('opstelling: een regel zonder speler')
            if l['id'] not in spelers_nu: raise Afgewezen(f"opstelling: \"{l['id']}\" is geen bekende VVV-speler")
            if l['id'] in gezien: raise Afgewezen(f"opstelling: {l['id']} staat er twee keer in")
            gezien.add(l['id'])
            if l.get('basis') not in (0, 1, True, False): raise Afgewezen(f"opstelling {l['id']}: basis moet 0 of 1 zijn")
            if l.get('wissel') and not WISSEL.match(str(l['wissel'])):
                raise Afgewezen(f"opstelling {l['id']}: wisselcode \"{l['wissel']}\" klopt niet (bijv. U62, I62, I30/U75)")

    def check_amateur(v, nieuw):
        onbekend = set(v) - AMATEURVELDEN
        if onbekend: raise Afgewezen(f"onbekende velden: {', '.join(sorted(onbekend))}")
        if not nieuw and ({'d', 'o'} & set(v)): raise Afgewezen('datum en tegenstander wijzig je niet (die vormen de sleutel); voer het duel opnieuw in als ze niet kloppen')
        if v.get('d') is not None and not (DATUM.match(v['d']) and len(v['d']) == 10): raise Afgewezen(f"datum {v['d']} klopt niet (JJJJ-MM-DD)")
        if v.get('seizoen') is not None and not re.match(r'^\d{4}-\d{4}$', v['seizoen']): raise Afgewezen(f"seizoen {v['seizoen']} klopt niet (JJJJ-JJJJ)")
        if v.get('status') is not None and v['status'] not in AMATEURSTATUS: raise Afgewezen(f"status moet een van {', '.join(sorted(AMATEURSTATUS))} zijn")
        if v.get('h') is not None and v['h'] not in (0, 1): raise Afgewezen('thuis/uit (h) moet 0 of 1 zijn')
        if v.get('c') is not None and v['c'] not in TYPES: raise Afgewezen(f"onbekend wedstrijdtype {v['c']}")
        for k in ('gf', 'ga'):
            if v.get(k) is not None and not (isinstance(v[k], int) and v[k] >= 0): raise Afgewezen(f'{k} moet een geheel getal zijn')
        for k in ('spelers', 'genoemd'):
            if v.get(k) is not None and not (isinstance(v[k], list) and all(isinstance(x, str) and x.strip() for x in v[k])): raise Afgewezen(f'{k} moet een lijst namen zijn')
        for e in v.get('ev') or []:
            if not isinstance(e, dict) or e.get('v') not in (0, 1): raise Afgewezen('doelpunten (ev): elk doelpunt is een object met v = 0 of 1')
        for b in v.get('bronnen') or []:
            if not isinstance(b, dict) or not b.get('naam'): raise Afgewezen('bronnen: elke bron heeft een naam (en liefst datum en rubriek)')
        if v.get('duur') is not None and not (isinstance(v['duur'], int) and 10 <= v['duur'] <= 120): raise Afgewezen('speelduur (duur) moet 10 tot 120 minuten zijn')
        if v.get('verlenging') is not None and not (isinstance(v['verlenging'], int) and 0 <= v['verlenging'] <= 30): raise Afgewezen('verlenging moet 0 tot 30 minuten zijn')

    def check_stand(v):
        """Item `stand` (stand_ophalen.py: ESPN + Wikipedia gelijk): rows = [plaats, club, gespeeld, W, G, V, voor, tegen, punten]."""
        onbekend = set(v) - {'rows', 'bijgewerkt'}
        if onbekend: raise Afgewezen(f"onbekende velden: {', '.join(sorted(onbekend))}")
        rows = v.get('rows')
        if not isinstance(rows, list) or len(rows) < 2: raise Afgewezen('stand: rows ontbreekt')
        clubs = set()
        for i, r in enumerate(rows):
            if not (isinstance(r, list) and len(r) == 9 and str(r[0]) == str(i + 1) and isinstance(r[1], str) and r[1].strip()
                    and all(isinstance(x, int) and x >= 0 for x in r[2:9])):
                raise Afgewezen(f'stand: regel {i + 1} klopt niet (plaats, club, gespeeld, W, G, V, voor, tegen, punten)')
            if r[3] + r[4] + r[5] != r[2]: raise Afgewezen(f'stand: {r[1]} W+G+V is niet gelijk aan het aantal duels')
            if r[1] in clubs: raise Afgewezen(f'stand: {r[1]} staat er twee keer in')
            clubs.add(r[1])
        if v.get('bijgewerkt') is not None and not (DATUM.match(v['bijgewerkt']) and len(v['bijgewerkt']) == 10):
            raise Afgewezen(f"bijgewerkt {v['bijgewerkt']} klopt niet (JJJJ-MM-DD)")

    def samenvoegen(doel, w, velden, bronnen):
        doel.setdefault('velden', {}).update(velden)          # latere wijziging van hetzelfde veld wint
        lijst = doel.setdefault('bronnen', [])
        for b in bronnen:
            if not any(x['naam'] == b['naam'] for x in lijst): lijst.append({k: b[k] for k in ('naam', 'url', 'velden', 'notitie') if b.get(k)})
        if any(x['naam'] != ZONDER_BRON for x in lijst):      # een echte bron vervangt de vaste tekst "geen bron opgegeven"
            lijst[:] = [x for x in lijst if x['naam'] != ZONDER_BRON]
        doel.setdefault('wijzigingen', []).append(w['id'])
        doel['op'] = w.get('op') or nu.strftime('%Y-%m-%dT%H:%M')

    def wedstrijd_samenvoegen(rec, w, v, bronnen):
        """Voegt een wedstrijd-item samen met het duel in de laag. Een item uit bronnen (gezag 'bron') overschrijft nooit een veld dat
        Daves eigen invoer is (gezag 'dave'): zo'n veld blijft staan en wordt in `overgeslagen` en de reactie genoemd."""
        g = _gezag.gezag_van(w)
        if g == 'bron':
            dave = {k for k, x in (rec.get('gezag') or {}).items() if x == 'dave' and k in (rec.get('velden') or {})}
            weg = sorted(k for k in v if k in dave)
            if weg:
                v = {k: x for k, x in v.items() if k not in dave}
                w['overgeslagen'] = weg
                w.setdefault('samenvatting', []).append(f"niet overgenomen, want Daves eigen invoer: {', '.join(weg)}")
        samenvoegen(rec, w, v, bronnen)
        rec.setdefault('gezag', {}).update({k: g for k in v})

    verwerkt = afgewezen = 0
    herbereken_gezag(laag, rij['wijzigingen'])
    for w in nieuw:
        try:
            typ, doel, v = w.get('type'), w.get('doel'), dict(w.get('velden') or {})
            bronnen = bronnen_van(w)
            if w.get('gezag') not in (None, *_gezag.GEZAGEN): raise Afgewezen('gezag moet "dave" of "bron" zijn')
            if w.get('besluit_dave') not in (None, True, False): raise Afgewezen('besluit_dave moet true of false zijn')
            if w.get('waarnemingen') is not None:
                if typ not in ('wedstrijd', 'nieuwe_wedstrijd'): raise Afgewezen('waarnemingen kan alleen bij een wedstrijd')
                fout = _gezag.check_waarnemingen(w['waarnemingen'])
                if fout: raise Afgewezen(fout)
            w['gezag'] = _gezag.gezag_van(w)
            if typ == 'wedstrijd':
                m = per_wid.get(doel)
                if not m: raise Afgewezen(f'wedstrijd {doel} bestaat niet (meer)')
                onbekend = set(v) - WEDSTRIJDVELDEN - {'geen_selectielijst'}
                if onbekend: raise Afgewezen(f"onbekende velden: {', '.join(sorted(onbekend))}")
                sleutel = f"{m['d']}|{m['o']}"
                eerder = laag['wedstrijden'].get(sleutel, {}).get('velden', {})
                gf = v.get('gf', eerder.get('gf', m.get('gf'))); ga = v.get('ga', eerder.get('ga', m.get('ga')))
                check_lijsten(v, gf, ga)
                if v.get('duur') is not None and not (isinstance(v['duur'], int) and 10 <= v['duur'] <= 120):
                    raise Afgewezen(f"speelduur {v['duur']} klopt niet (minuten reguliere speeltijd, bijv. 60 of 90)")
                if v.get('verlenging') is not None and not (isinstance(v['verlenging'], int) and 0 <= v['verlenging'] <= 30):
                    raise Afgewezen(f"verlenging {v['verlenging']} klopt niet (0 tot 30 minuten)")
                wedstrijd_samenvoegen(laag['wedstrijden'].setdefault(sleutel, {}), w, v, bronnen)
            elif typ == 'amateur_wedstrijd':          # wijziging in een duel uit de brondata van de amateurtijd; doel = "datum|tegenstander"
                if doel not in am_sleutels and not laag['amateur'].get(doel, {}).get('nieuw'): raise Afgewezen(f'amateurduel {doel} staat niet in de brondata (datum|tegenstander)')
                check_amateur(v, False)
                samenvoegen(laag['amateur'].setdefault(doel, {}), w, v, bronnen)
            elif typ == 'nieuwe_amateur_wedstrijd':   # nieuw duel in de amateurtijd (tp A); doel = "datum|tegenstander"
                mis = AMATEUR_NIEUW_VERPLICHT - set(k for k in v if v[k] not in (None, ''))
                if mis: raise Afgewezen(f"nieuw amateurduel mist: {', '.join(sorted(mis))}")
                if doel != f"{v['d']}|{v['o']}": raise Afgewezen(f"doel moet \"{v['d']}|{v['o']}\" zijn (datum|tegenstander)")
                if doel in am_sleutels and not laag['amateur'].get(doel, {}).get('nieuw'):
                    raise Afgewezen(f"amateurduel {doel} bestaat al; wijzig het in plaats van het nieuw in te voeren")
                if v['d'] >= '1955-01-01': raise Afgewezen('na 1954 is dit geen amateurduel meer; voer het in als gewone wedstrijd')
                check_amateur(v, True)
                if not v.get('bronnen') and not [b for b in (w.get('bronnen') or []) if re.search(r'[A-Za-z0-9]', b.get('naam') or '')]:
                    raise Afgewezen('een nieuw amateurduel heeft minstens één bron nodig (krant en datum)')
                laag['amateur'].setdefault(doel, {})['nieuw'] = True
                samenvoegen(laag['amateur'][doel], w, v, bronnen)
            elif typ == 'nieuwe_wedstrijd':
                mis = NIEUWE_WEDSTRIJD_VERPLICHT - set(k for k in v if v[k] not in (None, ''))
                if mis: raise Afgewezen(f"nieuwe wedstrijd mist: {', '.join(sorted(mis))}")
                if not DATUM.match(v['d']) or len(v['d']) != 10: raise Afgewezen(f"datum {v['d']} klopt niet (JJJJ-MM-DD)")
                if v['c'] not in TYPES: raise Afgewezen(f"onbekend wedstrijdtype {v['c']}")
                sleutel = f"{v['d']}|{v['o']}"
                if sleutel in bestaand_dko and sleutel not in laag['nieuwe_wedstrijden']:
                    raise Afgewezen(f"deze wedstrijd ({v['d']} tegen {v['o']}) bestaat al; wijzig hem in plaats van hem nieuw in te voeren")
                check_lijsten(v, v['gf'], v['ga'])
                wedstrijd_samenvoegen(laag['nieuwe_wedstrijden'].setdefault(sleutel, {}), w, v, bronnen)
            elif typ == 'persoon':
                check_persoon_id(doel, 'persoon')
                onbekend = set(v) - PERSOONSVELDEN
                if onbekend: raise Afgewezen(f"onbekende velden: {', '.join(sorted(onbekend))}")
                for k in ('b', 'dd'):
                    if v.get(k) and not DATUM.match(v[k]): raise Afgewezen(f'datum {v[k]} klopt niet (JJJJ-MM-DD)')
                samenvoegen(laag['personen'].setdefault(doel, {}), w, v, bronnen)
            elif typ == 'nieuwe_persoon':
                if not re.match(r'^[a-z0-9]+(-[a-z0-9]+)*$', doel or ''): raise Afgewezen(f'ID "{doel}" klopt niet (kleine letters en koppeltekens)')
                if doel in personen and doel not in laag['nieuwe_personen']: raise Afgewezen(f'persoon "{doel}" bestaat al; vul hem aan in plaats van hem nieuw in te voeren')
                if not v.get('n'): raise Afgewezen('naam (n) ontbreekt')
                if v.get('rol') not in ROLLEN: raise Afgewezen(f"rol moet een van {', '.join(sorted(ROLLEN))} zijn")
                samenvoegen(laag['nieuwe_personen'].setdefault(doel, {}), w, v, bronnen)
                personen.add(doel)
                if v['rol'] == 'speler': spelers_nu.add(doel)
            elif typ == 'selectie':
                if not re.match(r'^\d{4}-\d{4}$', doel or ''): raise Afgewezen(f'seizoen "{doel}" klopt niet (JJJJ-JJJJ)')
                acties = []
                for x in v.get('toevoegen') or []:
                    if x.get('id') not in spelers_nu: raise Afgewezen(f"selectie: \"{x.get('id')}\" is geen bekende speler")
                    acties.append({'actie': 'toevoegen', **{k: x[k] for k in ('id', 'nr', 'pos') if x.get(k) not in (None,)}})
                for x in v.get('wijzigen') or []:
                    check_persoon_id(x.get('id'), 'selectie')
                    acties.append({'actie': 'wijzigen', **{k: x[k] for k in ('id', 'nr', 'pos', 'vertrokken') if k in x}})
                for x in v.get('vertrokken') or []:
                    check_persoon_id(x.get('id'), 'selectie')
                    acties.append({'actie': 'vertrokken', 'id': x['id'], **({'per': x['per']} if x.get('per') else {})})
                for x in v.get('weghalen') or []:
                    pid = x if isinstance(x, str) else x.get('id')
                    check_persoon_id(pid, 'selectie')
                    acties.append({'actie': 'weghalen', 'id': pid})
                if not acties: raise Afgewezen('geen selectiewijziging gevonden')
                s = laag['selecties'].setdefault(doel, {'acties': []})
                s['acties'].extend(acties)
                samenvoegen(s, w, {}, bronnen); s.pop('velden', None)
            elif typ == 'stand':                      # stand van een seizoen uit twee bronnen; vervangt de vorige stand in de laag
                if not re.match(r'^\d{4}-\d{4}$', doel or ''): raise Afgewezen(f'seizoen "{doel}" klopt niet (JJJJ-JJJJ)')
                check_stand(v)
                oud = laag['standen'].get(doel, {})
                if w['gezag'] == 'bron' and oud.get('gezag') == 'dave' and sum(r[2] for r in v['rows']) <= sum(r[2] for r in oud['velden']['rows']):
                    raise Afgewezen('de stand van Dave is even ver of verder; niet overschreven')
                laag['standen'][doel] = {'velden': v, 'bronnen': [{k: b[k] for k in ('naam', 'url') if b.get(k)} for b in bronnen],
                                         'gezag': w['gezag'], 'wijzigingen': oud.get('wijzigingen', []) + [w['id']],
                                         'op': w.get('op') or nu.strftime('%Y-%m-%dT%H:%M')}
            else:
                raise Afgewezen(f'onbekend type "{typ}"')
            w['status'] = 'verwerkt'
            w['reactie'] = f"Automatisch verwerkt op {nu.strftime('%d-%m-%Y %H:%M')} (beheer_data.json); staat na de bouw op de site."
            if w.get('overgeslagen'):
                w['reactie'] += f" Niet overgenomen, want Daves eigen invoer wint: {', '.join(w['overgeslagen'])}."
            if bronnen == [{'naam': ZONDER_BRON}]:
                w['reactie'] += ' Er stond geen bron bij: vul die nog aan als je hem hebt.'
            verwerkt += 1
        except Afgewezen as e:
            w['status'] = 'afgewezen'
            w['reactie'] = f'Afgewezen: {e}. Pas het aan en zet het opnieuw in de wachtrij.'
            afgewezen += 1
        w['verwerkt_op'] = nu.strftime('%Y-%m-%dT%H:%M')
    herbereken_gezag(laag, rij['wijzigingen'])
    for deel in laag.values():                                # ook oudere invoer: een echte bron vervangt "geen bron opgegeven"
        if not isinstance(deel, dict): continue
        for rec in deel.values():
            bl = rec.get('bronnen') if isinstance(rec, dict) else None
            if bl and any(x.get('naam') != ZONDER_BRON for x in bl): rec['bronnen'] = [x for x in bl if x.get('naam') != ZONDER_BRON]
    schrijf(LAAG, laag)
    schrijf(WACHTRIJ, rij)
    print(f'wachtrij: {verwerkt} verwerkt, {afgewezen} afgewezen')
    for w in nieuw:
        print(f"  {w['id']} {w.get('type')} {w.get('doel')}: {w['status']} – {w['reactie']}")


if __name__ == '__main__':
    main()
