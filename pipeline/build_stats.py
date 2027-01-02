"""Kant-en-klare statistieken voor de site: site/stats.json

Leest site/data.json (draai eerst build_data.py) en berekent:
  spelers       debuut, afscheid, eerste doelpunt (met rol, minuut, leeftijd), eerste duel per type, totalen
  records       jongste/oudste debutanten, oudste spelers, jongste doelpuntenmakers (betaald voetbal)
  trainers      resultaten per trainer (betaald voetbal); trainers_amateur: idem voor de amateurtijd (telt nergens mee)
  scheidsrechters  hoeveel VVV-wedstrijden elke scheidsrechter floot, met resultaten
  tijdlijn      clubgeschiedenis in beide tijdperken: uitslagen, seizoenen, eindstanden amateurtijd, oprichting en
                jubilea, stadions, trainers, en losse gebeurtenissen uit pipeline/tijdlijn.json
  amateur_en_betaald  spelers die in beide tijdperken voor VVV speelden
  logo_per_seizoen  logo van VVV en van elke tegenstander per seizoen (bron site/clublogos.json)
  stadions      stadion per wedstrijd en stadiongeschiedenis (bron pipeline/stadions.json, zie stadions.py)

Beheer: chat C (Schema & automatisering). Ruwe data komt van chat A en B; hier alleen afgeleide waarden.

Telregels (zie CLAUDE.md): officieel = competitie (C), KNVB-beker (B), play-offs/nacompetitie (P).
De Intertoto (1961, 1978) is een zomertoernooi en een oefenduel (besluit Dave 28-12-2026). Oefenduels (V) en niet-meegetelde duels (X) tellen nergens mee.
Draaien vanuit pipeline/:  python3 build_stats.py
"""
import json, os, re, collections
from datetime import date
from stadions import Stadions
import wedstrijd_ids as _wid

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', 'site')
OFFICIEEL = set('CBPER')   # R = regionale beker (officieel amateurduel, geen KNVB-beker; besluit Dave 30-12-2026)
NAAM_VVV = {0: 'VVV-Venlo', 1: 'VVV', 2: 'FC VVV'}


def seizoen_van(m):
    if m.get('s'): return m['s']
    y, mo = int(m['d'][:4]), int(m['d'][5:7])
    return f'{y}-{y + 1}' if mo >= 7 else f'{y - 1}-{y}'


def wedstrijd_ids(matches):
    """Vaste wedstrijd-ID's: het veld `wid` uit data.json (pipeline/wedstrijd_ids.py, besluit Dave 14-12-2026)."""
    return _wid.ids_van(matches)


GRENS_BETAALD = '1954-08-01'   # start betaald voetbal; de negen duels van najaar 1954 volgen nog (Dave)


def tijdperk(m):
    """'A' = amateurtijd (voor het betaald voetbal), 'B' = betaald voetbal. Veld tp in data.json wint."""
    return m.get('tp') or ('A' if m['d'] < GRENS_BETAALD else 'B')


def uitslag(m):
    return 'W' if m['gf'] > m['ga'] else ('V' if m['gf'] < m['ga'] else 'G')


def wedstrijd_naam(m, ploeg=None):
    vvv = ploeg or NAAM_VVV[m.get('k', 0)]
    if m.get('n'): return m['n']
    return f"{vvv} - {m['o']}" if m['h'] else f"{m['o']} - {vvv}"


def stand(m):
    return f"{m['gf']}-{m['ga']}" if m['h'] else f"{m['ga']}-{m['gf']}"


def ref(m, wid):
    r = {'w': wid, 'd': m['d'], 'naam': wedstrijd_naam(m), 'uitslag': stand(m), 'c': m['c']}
    if m.get('pen'):   # strafschoppen, in dezelfde volgorde als de uitslag (thuis-uit)
        a, b = m['pen']; r['strafschoppen'] = f'{a}-{b}' if m['h'] else f'{b}-{a}'
    return r


def lidwoord(prijs):
    """'het' bij een schild of toernooi (het LVB-wisselschild, het MGS-toernooi), anders 'de' (de Zilveren Bal, de beker)."""
    return 'het' if prijs.lower().endswith(('schild', 'toernooi')) else 'de'   # het MGS-toernooi


# notitie die een verlenging noemt: het losse woord "verlenging" (niet na "geen"/"zonder") of het losse "n.v." (kleine letters, dus niet
# "K.N.V.B."); wijkt een notitie af (bijv. een verlenging in een ander duel van hetzelfde toernooi), zet dan `verlenging: 0` in de brondata.
from speelduur import VERLENGING_NOTITIE, noemt_verlenging   # de regel staat in pipeline/speelduur.py (ook voor scripts/check.py)


def speelminuten(m):
    """Speelminuten per lu-regel: speelduur = veld duur (standaard 90) + verlenging (veld verlenging, of 30 bij
    notitie 'verlenging'/'n.v.' of een wisselminuut na de reguliere tijd + 5). Basis vanaf 0, invaller vanaf zijn minuut,
    eruit bij U<minuut>. Iemand die rood kreeg (of een tweede gele) zonder gewisseld te worden, ging eruit op de minuut van die
    kaart (`cd`: k 'r' of 'yr', v 1, i = speler). Onbekend (None) als een minuut ontbreekt, ook als die kaartminuut ontbreekt."""
    lu = m.get('lu') or []
    def num(t, k):
        r = re.search(k + r'\s*\*?(\d+)', t)
        return min(int(r.group(1)), 120) if r else None
    def code(l): return str(l[5]) if len(l) > 5 and l[5] else ''
    # speelduur: veld duur (reguliere minuten, standaard 90) + verlenging (minuten; zonder veld 30 als de
    # notitie 'verlenging'/'n.v.' noemt of als een wisselminuut na de reguliere tijd + 5 valt)
    duur = int(m.get('duur') or 90)
    verl = m.get('verlenging')
    if verl is None:
        verl = 30 if noemt_verlenging(m.get('note')) else 0
        for l in lu:
            if (num(code(l), 'I') or 0) > duur + 5 or (num(code(l), 'U') or 0) > duur + 5: verl = 30
        for e in (m.get('ev') or []) + (m.get('cd') or []):      # doelpunt of kaart na de reguliere tijd + 5
            r = re.match(r'\s*(\d+)', str(e.get('m') or ''))
            if r and duur + 5 < int(r.group(1)) <= duur + 35: verl = 30
    L = duur + int(verl)

    def kaartminuut(speler):
        """Minuut van de rode kaart (of tweede gele) van deze speler uit cd; blessuretijd '90+2' telt als 92. None als die ontbreekt."""
        for c in m.get('cd') or []:
            if c.get('v') == 1 and c.get('i') == speler and c.get('k') in ('r', 'yr'):
                r = re.match(r'\s*(\d+)(?:\s*\+\s*(\d+))?', str(c.get('m') or ''))
                if r: return int(r.group(1)) + int(r.group(2) or 0)
        return None
    out = []
    for l in lu:
        t = code(l); basis = (l[1] if len(l) > 1 else 0) == 1; uit = 'U' in t
        st = 0 if basis else num(t, 'I'); en = num(t, 'U') if uit else L
        geel = l[3] if len(l) > 3 else 0; rood = l[4] if len(l) > 4 else 0
        if not uit and (rood > 0 or geel >= 2): en = kaartminuut(l[0])      # eruit gestuurd: speeltijd tot de kaart
        if st is None or en is None: out.append(None)
        else: out.append(max(0, min(en, L) - min(st, L)))
    return out


def klasse_amateur(comp):
    """Klasse uit de competitienaam van een amateurstand: "1e …" → 1, "2e …" (ook "afdeling 2e klasse …") → 2, anders None."""
    c = (comp or '').lower().removeprefix('afdeling ').strip()
    return 1 if c.startswith('1e') else 2 if c.startswith('2e') else None


def bond_amateur(comp):
    """Bond uit de competitienaam van een amateurstand: 'LVB' (Limburgsche Voetbalbond), 'NBVB' (Brabantsche of Noord-Brabantsche
    Voetbalbond) of 'NVB' (alles zonder regionale bond in de naam, zoals "2e klasse Zuid B" van voetbalarchieven.nl)."""
    c = (comp or '').lower()
    if 'limburg' in c or 'lvb' in c: return 'LVB'
    if 'brabant' in c: return 'NBVB'
    return 'NVB'


# De NVB kreeg op 8-12-1929 het predicaat Koninklijk en heet sindsdien KNVB (besluit Dave 20-12-2026). Het seizoen 1929-30 liep
# toen al; het staat onder de nieuwe naam, dus 1929-30 is het eerste KNVB-seizoen. De namen van voetbalarchieven.nl
# ("KNVB-beker 1912-1913") gebruiken de huidige naam en zijn dus geen bron voor de grens.
EERSTE_KNVB_SEIZOEN = '1929-1930'


MAANDEN = ['januari', 'februari', 'maart', 'april', 'mei', 'juni', 'juli', 'augustus', 'september', 'oktober',
           'november', 'december']


def dag_uit_notitie(van, notitie):
    """Een clubnaam met alleen een maand ('1955-08') krijgt de dag uit de datum_notitie als die precies één datum
    in die maand noemt ('… woensdag 10 augustus 1955 …' -> '1955-08-10'); anders blijft `van` staan."""
    if not re.fullmatch(r'\d{4}-\d{2}', van or '') or not notitie: return van
    gevonden = {f"{j}-{MAANDEN.index(m.lower()) + 1:02d}-{int(dg):02d}"
                for dg, m, j in re.findall(r'\b(\d{1,2})\s+(' + '|'.join(MAANDEN) + r')\s+(\d{4})\b', notitie, re.I)}
    gevonden = {x for x in gevonden if x.startswith(van)}
    return gevonden.pop() if len(gevonden) == 1 else van


def clubnaam_regels(clubnamen, eerste_officieel):
    """Tijdlijnregels voor de clubnamen (data.json → clubnamen). Vóór 1954 alleen de oprichting; vanaf 1954 elke
    naamswijziging, ook terug naar een eerdere naam ('Naam wordt weer VVV', aug. 1955 en 1985)."""
    uit, eerder = [], set()
    for c in clubnamen:
        if c['van'] < eerste_officieel[:len(c['van'])] and c['van'][:4] < '1954':
            uit.append({'d': c['van'], 'soort': 'naam', 'tekst': f"Oprichting als {c['volledig']} ({c['naam']})"})
        elif c['van'][:4] >= '1954':
            if c['naam'] in eerder: tekst = f"Naam wordt weer {c['naam']}"
            else: tekst = f"Naam wordt {c['naam']}" + (f" ({c['volledig']})" if c['volledig'] != c['naam'] else '')
            x = {'d': dag_uit_notitie(c['van'], c.get('datum_notitie')), 'soort': 'naam', 'tekst': tekst}
            if c.get('zeker') is False: x['zeker'] = False
            if c.get('datum_notitie'): x['notitie'] = c['datum_notitie']
            uit.append(x)
        eerder.add(c['naam'])
    return uit


def seizoen_notities(pad=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'seizoen_notities.json')):
    """pipeline/seizoen_notities.json: seizoen -> {nl, de, en, bronnen[{naam, link?}]} (chat C, 1-1-2027). Alle drie de talen en
    minstens één bron met naam verplicht, anders stopt de bouw."""
    if not os.path.exists(pad): return {}
    uit = {}
    for s_, x in json.load(open(pad, encoding='utf-8')).get('seizoenen', {}).items():
        if not re.match(r'^\d{4}-\d{4}$', s_): raise SystemExit(f'seizoen_notities.json: {s_!r} is geen seizoen JJJJ-JJJJ')
        mis = [t for t in ('nl', 'de', 'en') if not (x.get(t) or '').strip()]
        if mis: raise SystemExit(f'seizoen_notities.json: {s_} mist de taal {", ".join(mis)}')
        if not x.get('bronnen') or not all(b.get('naam') for b in x['bronnen']): raise SystemExit(f'seizoen_notities.json: {s_} zonder bron')
        uit[s_] = {t: x[t].strip() for t in ('nl', 'de', 'en')} | {'bronnen': [{k: b[k] for k in ('naam', 'link') if b.get(k)} for b in x['bronnen']]}
    return uit


def selectie_extra(pid, pad=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'selectie_extra.json'), delen=None):
    """pipeline/selectie_extra.json: seizoen -> [{id, bron, notitie?, deel?}] (chat C, 22-12-2026). Spelers die volgens een bron (bijv.
    een kampioensplaat) bij de selectie horen, ook zonder bekend duel. Onbekende persoons-ID of ontbrekende bron stopt de bouw.
    `deel` (29-12-2026): sleutel uit `delen` (= data.json seizoen_delen); het deel moet in dat seizoen bestaan, en meerdere regels
    van dezelfde speler in een seizoen mogen geen verschillend deel hebben."""
    if not os.path.exists(pad): return {}
    sz = json.load(open(pad, encoding='utf-8')).get('seizoenen', {})
    for s, L in sz.items():
        gezien = {}
        for x in L:
            if x.get('id') not in pid: raise SystemExit(f"selectie_extra.json: onbekende persoons-ID {x.get('id')!r} ({s})")
            if not x.get('bron'): raise SystemExit(f"selectie_extra.json: {x['id']} ({s}) zonder bron")
            if 'deel' in x:
                if x['deel'] not in [y.get('deel') for y in (delen or {}).get(s, [])]:
                    raise SystemExit(f"selectie_extra.json: {x['id']} ({s}) deel {x['deel']!r} bestaat niet in dat seizoen")
                if gezien.get(x['id'], x['deel']) != x['deel']:
                    raise SystemExit(f"selectie_extra.json: {x['id']} ({s}) tegenstrijdige delen {gezien[x['id']]!r} en {x['deel']!r}")
                gezien[x['id']] = x['deel']
    return sz


def vvv_eindplaats(t):
    """Eindplaats van VVV uit een stand (tables[s]): `eindplaats` {plaats, clubs, bron} gaat voor; bij `tussenstand` (datum: geen
    eindstand) of `berekend` (onvolledig) geen afgeleide plaats; anders de VVV-regel (r[9]). Geeft {plaats, van, bron?} of None (chat C, 23-12-2026)."""
    if not t: return None
    e = t.get('eindplaats')
    if e: return {'plaats': e['plaats'], 'van': e.get('clubs'), **({'bron': e['bron']} if e.get('bron') else {})}
    if t.get('tussenstand') or t.get('berekend'): return None   # berekend {duels, van}: onvolledige, door ons berekende stand (1-1-2027)
    r9 = next((r for r in t['rows'] if r[9]), None)
    return {'plaats': r9[0], 'van': sum(1 for r in t['rows'] if r[0])} if r9 else None


def met_doelsaldo(x):
    """Zet `doelsaldo` (voor − tegen) in elk blok van stats.json dat `voor` en `tegen` heeft (zelfde telregels als die velden)."""
    if isinstance(x, dict):
        if isinstance(x.get('voor'), int) and isinstance(x.get('tegen'), int) and not isinstance(x.get('voor'), bool):
            x['doelsaldo'] = x['voor'] - x['tegen']
        for v in x.values(): met_doelsaldo(v)
    elif isinstance(x, list):
        for v in x: met_doelsaldo(v)
    return x


def bond_seizoen(sz, comp):
    """Bond voor het seizoensoverzicht van een amateurseizoen: 'LVB', 'NBVB', 'NVB' (tot en met 1928-29) of 'KNVB' (vanaf 1929-30)."""
    b = bond_amateur(comp)
    return 'KNVB' if b == 'NVB' and sz >= EERSTE_KNVB_SEIZOEN else b


BONDSNAAM = re.compile(r'\s*(?:(?:Noord-)?Brabantsche|Limburgsche) Voetbalbond(?:\s*\((?:N?BVB|LVB)\))?|\s*\((?:LVB|N?BVB|K?NVB)\)')


def niveau_amateur(comp):
    """Klasse van een amateurstand zonder de bondsnaam (de bond staat apart in seizoenen[s].bond): "afdeling 2e klasse Noord-Brabantsche
    Voetbalbond" -> "2e klasse", "1e klasse Limburgsche Voetbalbond (LVB)" -> "1e klasse"; "2e klasse Zuid B" blijft gelijk."""
    # "afdeling " voor een klasse valt weg (besluit Dave 19-12-2026); "Afdeling D" en "Zuid - afdeling D" (geen klasse erna) blijven staan
    return re.sub(r'^afdeling\s+(?=\d)', '', BONDSNAAM.sub('', comp or '').strip(), flags=re.I) or None


def leeg_resultaat():
    return {'wedstrijden': 0, 'W': 0, 'G': 0, 'V': 0, 'W_ns': 0, 'V_ns': 0, 'voor': 0, 'tegen': 0}


def tel(r, m):
    r['wedstrijden'] += 1; r[uitslag(m)] += 1; r['voor'] += m['gf']; r['tegen'] += m['ga']
    # strafschoppen: de wedstrijd blijft officieel gelijk (G); W_ns/V_ns zeggen hoe de serie afliep, alleen bij een gelijke reguliere
    # stand. In de extra competitie van 1983 was de serie los van de uitslag (extra doelpunten; Cambuur – VVV 2-0, VVV – SVV 4-2,
    # correctie Dave 19-12-2026) en telt dus nooit; een gelijke serie (VVV – SVV, 4-4) heeft geen winnaar en telt evenmin
    if m.get('pen') and m['gf'] == m['ga'] and m['pen'][0] != m['pen'][1]:
        r['W_ns' if m['pen'][0] > m['pen'][1] else 'V_ns'] += 1


def main():
    d = json.load(open(os.path.join(SITE, 'data.json'), encoding='utf-8'))
    P, M = d['players'], d['matches']
    wids = wedstrijd_ids(M)
    off = [(i, m) for i, m in enumerate(M) if m['c'] in OFFICIEEL]
    # trainers, scheidsrechters en records: alleen betaald voetbal (amateurtijd telt apart, alleen bij spelers)
    offB = [(i, m) for i, m in off if tijdperk(m) == 'B']
    zonder_lu = [m['d'] for _, m in offB if not m.get('lu')]          # betaald voetbal
    zonder_lu_A = [m['d'] for _, m in off if tijdperk(m) == 'A' and not m.get('lu')]
    huidig = {p['i'] for p in d['squad']['p']}

    def gat_rond(datum, richting):
        """Is er binnen een jaar voor (richting -1) of na (+1) deze datum een officieel duel zonder opstelling
        (in hetzelfde tijdperk)?"""
        lijst = zonder_lu_A if datum < GRENS_BETAALD else zonder_lu
        y = int(datum[:4])
        grens = f'{y + richting:04d}{datum[4:]}'
        if richting < 0:
            return any(grens <= z < datum for z in lijst)
        return any(datum < z <= grens for z in lijst)

    # ---------- spelers ----------
    # Per tijdperk apart (betaald voetbal / amateurtijd) en gecombineerd (totaal).
    MIN = {}                     # id(lu-regel) -> speelminuten (of None)
    for m in M:
        for l, mn in zip(m.get('lu') or [], speelminuten(m)): MIN[id(l)] = mn

    def blok(rijen):
        """rijen: lijst (wedstrijd-index, lu-regel) van één speler, chronologisch."""
        s = {'wedstrijden': 0, 'basis': 0, 'invaller': 0, 'goals': 0, 'seizoenen': set(), 'goal1': None,
             'minuten': 0, 'minuten_bekend': 0, 'geel': 0, 'rood': 0,
             'per_seizoen': {}, 'per_tegenstander': {}}
        for i, l in rijen:
            m = M[i]
            basis = (l[1] if len(l) > 1 else 0) == 1
            goals = l[2] if len(l) > 2 else 0
            geel = l[3] if len(l) > 3 else 0; rood = 1 if (l[4] if len(l) > 4 else 0) else 0
            mn = MIN.get(id(l))
            s['wedstrijden'] += 1; s['basis' if basis else 'invaller'] += 1; s['goals'] += goals
            s['geel'] += geel; s['rood'] += rood
            if mn is not None: s['minuten'] += mn; s['minuten_bekend'] += 1
            sz = seizoen_van(m); s['seizoenen'].add(sz)
            ps = s['per_seizoen'].setdefault(sz, {'wedstrijden': 0, 'basis': 0, 'invaller': 0, 'goals': 0, 'minuten': 0, 'minuten_bekend': 0, 'geel': 0, 'rood': 0})
            ps['wedstrijden'] += 1; ps['basis' if basis else 'invaller'] += 1; ps['goals'] += goals
            ps['geel'] += geel; ps['rood'] += rood
            if mn is not None: ps['minuten'] += mn; ps['minuten_bekend'] += 1
            pt = s['per_tegenstander'].setdefault(m['o'], {'wedstrijden': 0, 'W': 0, 'G': 0, 'V': 0, 'goals': 0})
            pt['wedstrijden'] += 1; pt[uitslag(m)] += 1; pt['goals'] += goals
            if goals and s['goal1'] is None: s['goal1'] = i
        return s

    def leeftijd(geb, op):
        """{jaren, dagen} op datum `op`; None als de geboortedatum onvolledig is."""
        if not geb or len(geb) != 10: return None
        b, x = date.fromisoformat(geb), date.fromisoformat(op[:10])
        j = x.year - b.year - ((x.month, x.day) < (b.month, b.day))
        try: laatste = b.replace(year=b.year + j)
        except ValueError: laatste = date(b.year + j, 3, 1)      # 29 februari
        return {'jaren': j, 'dagen': (x - laatste).days}

    def wissel(code):
        """Wisselcode uit lu[5] ('U70' eruit 70e min, 'I46' erin, 'I46/U87' beide, 'U' minuut onbekend)
        → {erin?, eruit?}: de minuut als tekst, of '?' als de minuut onbekend is."""
        out = {}
        for kant, minuut in re.findall(r'([IU])(\d+(?:\+\d+)?)?', str(code or '')):
            out['erin' if kant == 'I' else 'eruit'] = minuut or '?'
        return out

    def speler_ref(pi, i, l, zeker):
        """Wedstrijdverwijzing met wat de speler in die wedstrijd deed."""
        r = ref(M[i], wids[i]) | {'zeker': zeker, 'rol': 'basis' if (l[1] if len(l) > 1 else 0) == 1 else 'invaller'}
        r |= wissel(l[5] if len(l) > 5 else None)
        if len(l) > 2 and l[2]: r['goals'] = l[2]
        lf = leeftijd(P[pi].get('b'), M[i]['d'])
        if lf: r['leeftijd'] = lf
        return r

    def uitwerken(pi, rijen, met_afscheid):
        s = blok(rijen)
        (ie, le), (il, ll) = rijen[0], rijen[-1]
        rec = {'wedstrijden': s['wedstrijden'], 'basis': s['basis'], 'invaller': s['invaller'],
               'goals': s['goals'], 'minuten': s['minuten'], 'minuten_bekend': s['minuten_bekend'],
               'geel': s['geel'], 'rood': s['rood'], 'seizoenen': sorted(s['seizoenen']),
               'per_seizoen': dict(sorted(s['per_seizoen'].items())),
               'per_tegenstander': dict(sorted(s['per_tegenstander'].items(), key=lambda x: (-x[1]['wedstrijden'], x[0]))),
               'debuut': speler_ref(pi, ie, le, not gat_rond(M[ie]['d'], -1))}
        if met_afscheid:
            rec['afscheid'] = speler_ref(pi, il, ll, not gat_rond(M[il]['d'], +1))
        if s['goal1'] is not None:
            g = M[s['goal1']]
            eg = ref(g, wids[s['goal1']])
            eigen = [e2 for e2 in g.get('ev', []) if e2.get('i') == pi and e2.get('v') == 1]
            if eigen and eigen[0].get('m'): eg['minuut'] = eigen[0]['m']
            if eigen and eigen[0].get('f') == 'pen': eg['strafschop'] = True
            eg['zeker'] = not gat_rond(g['d'], -1)
            lf = leeftijd(P[pi].get('b'), g['d'])
            if lf: eg['leeftijd'] = lf
            rec['eerste_doelpunt'] = eg
        per_type = {}
        for i, l in rijen:
            c = M[i]['c']
            if c in 'BEP' and c not in per_type: per_type[c] = speler_ref(pi, i, l, True)
        if per_type: rec['eerste_per_type'] = dict(sorted(per_type.items()))
        rec['_laatste'] = (il, ll)      # alleen voor de records hieronder; wordt niet weggeschreven
        return rec

    per = collections.defaultdict(lambda: collections.defaultdict(list))   # speler -> tijdperk -> [(i, lu)]
    for i, m in off:
        for l in m.get('lu', []):
            per[l[0]][tijdperk(m)].append((i, l))
    spelers = {}
    for pi, tp in per.items():
        p = P[pi]; huidig_speler = pi in huidig
        rec = {'naam': p['n']}
        for code, sleutel in (('B', 'betaald'), ('A', 'amateur')):
            if tp.get(code):
                # afscheid in het betaald voetbal alleen als de speler niet meer bij de selectie hoort;
                # in de amateurtijd is er altijd een laatste duel
                rec[sleutel] = uitwerken(pi, tp[code], met_afscheid=(code == 'A' or not huidig_speler))
        alles = sorted(tp.get('A', []) + tp.get('B', []), key=lambda x: x[0])
        if tp.get('A') and tp.get('B'):
            rec['totaal'] = uitwerken(pi, alles, met_afscheid=not huidig_speler)
        else:
            # één tijdperk: totaal = dat blok, zonder de uitsplitsingen (die staan al in het tijdperkblok)
            bron_blok = rec['betaald'] if tp.get('B') else rec['amateur']
            rec['totaal'] = {k: v for k, v in bron_blok.items() if k not in ('per_seizoen', 'per_tegenstander')}
        spelers[p['id']] = rec

    # spelers die alleen in oefen-, toernooi- of niet-meegetelde duels staan: geen betaald/amateur/totaal,
    # wel naam, eerste_wedstrijd en carriere (overig), gemarkeerd met alleen_niet_officieel (B, 15-12-2026)
    for m in M:
        if m['c'] in OFFICIEEL: continue
        for l in m.get('lu') or []:
            if P[l[0]]['id'] not in spelers:
                spelers[P[l[0]]['id']] = {'naam': P[l[0]]['n'], 'alleen_niet_officieel': True}

    # ---------- eerste wedstrijd ooit (ook oefen- en toernooiduels; besluit Dave 10-12-2026) ----------
    # Het debuut blijft het eerste officiële duel (telt voor jubilea/records). Staat een speler eerder in de
    # opstelling van een oefen- of toernooiduel, dan komt dat als eerste_wedstrijd naast het debuut.
    eerste_ooit = {}
    for i, m in enumerate(M):
        for l in m.get('lu') or []:
            if l[0] not in eerste_ooit: eerste_ooit[l[0]] = (i, l)
    for pi, (i, l) in eerste_ooit.items():
        rec = spelers.get(P[pi]['id'])
        if not rec or M[i]['c'] in OFFICIEEL: continue
        deb = (rec.get('totaal') or {}).get('debuut')
        if deb and deb['d'] <= M[i]['d']: continue
        rec['eerste_wedstrijd'] = speler_ref(pi, i, l, True) | {'tijdperk': tijdperk(M[i])}
        for k in ('toernooi', 'soort'):
            if M[i].get(k): rec['eerste_wedstrijd'][k] = M[i][k]

    # ---------- carrière per seizoen: elk seizoen waarin een speler in een opstelling staat (besluit Dave 10-12-2026) ----------
    # officieel = de cijfers uit per_seizoen (tellen mee); overig = oefen-, toernooi- en niet-meegetelde duels
    # (alleen getoond, tellen nergens mee).
    overig = collections.defaultdict(lambda: collections.defaultdict(lambda: {'wedstrijden': 0, 'goals': 0, 'soorten': set()}))
    for i, m in enumerate(M):
        if m['c'] in OFFICIEEL: continue
        for l in m.get('lu') or []:
            x = overig[P[l[0]]['id']][(seizoen_van(m), tijdperk(m))]
            x['wedstrijden'] += 1; x['goals'] += l[2] if len(l) > 2 else 0
            x['soorten'].add(m.get('toernooi') or {'V': 'oefenduel', 'O': 'type onbekend', 'X': 'telt niet mee'}.get(m['c'], m['c']))
    for pid, rec in spelers.items():
        rijen = {}
        for blok_naam, tp_ in (('amateur', 'A'), ('betaald', 'B')):
            for sz, x in (rec.get(blok_naam) or {}).get('per_seizoen', {}).items():
                rijen[(sz, tp_)] = {'seizoen': sz, 'tijdperk': tp_, 'officieel': x}
        for (sz, tp_), x in overig.get(pid, {}).items():
            r = rijen.setdefault((sz, tp_), {'seizoen': sz, 'tijdperk': tp_})
            r['overig'] = {'wedstrijden': x['wedstrijden'], 'goals': x['goals'], 'soort': sorted(x['soorten'])}
        rec['carriere'] = [rijen[k] for k in sorted(rijen, key=lambda k: (k[0], k[1]))]

    # ---------- periode in de amateurtijd met oefenduels (besluit Dave 2-1-2027) ----------
    # seizoenen_amateur = de officiële amateurseizoenen (amateur.seizoenen) plus de seizoenen van de amateurtijd waarin de speler alleen
    # in de opstelling (`lu`) van een oefenduel (c V) stond. Alleen voor de periode op de site; tellingen, ranglijsten, debuut en
    # afscheid blijven officieel. Betaald voetbal niet (proefspelers).
    oefen_A = collections.defaultdict(set)
    for m in M:
        if m['c'] == 'V' and tijdperk(m) == 'A':
            for l in m.get('lu') or []: oefen_A[P[l[0]]['id']].add(seizoen_van(m))
    for pid, rec in spelers.items():
        sa = set((rec.get('amateur') or {}).get('seizoenen', [])) | oefen_A.get(pid, set())
        if sa: rec['seizoenen_amateur'] = sorted(sa)

    # ---------- records rond leeftijd (alleen betaald voetbal) ----------
    def lf_key(x): return (x['leeftijd']['jaren'], x['leeftijd']['dagen'])
    deb, doel, oud = [], [], []
    for pid, rec in spelers.items():
        b = rec.get('betaald')
        if not b: continue
        basis = {'id': pid, 'naam': rec['naam']}
        if b['debuut'].get('leeftijd'): deb.append(basis | {'leeftijd': b['debuut']['leeftijd'], 'wedstrijd': b['debuut']})
        if (b.get('eerste_doelpunt') or {}).get('leeftijd'):
            doel.append(basis | {'leeftijd': b['eerste_doelpunt']['leeftijd'], 'wedstrijd': b['eerste_doelpunt']})
        il, ll = b['_laatste']; pi = ll[0]
        lr = speler_ref(pi, il, ll, not gat_rond(M[il]['d'], +1))
        if lr.get('leeftijd'): oud.append(basis | {'leeftijd': lr['leeftijd'], 'wedstrijd': lr, **({'huidige_selectie': True} if pi in huidig else {})})
    def strip(x):   # leeftijd staat al op de regel zelf, niet nog eens in de wedstrijdverwijzing
        return x | {'wedstrijd': {k: v for k, v in x['wedstrijd'].items() if k != 'leeftijd'}}
    records = {'jongste_debutanten': [strip(x) for x in sorted(deb, key=lf_key)[:10]],
               'oudste_debutanten': [strip(x) for x in sorted(deb, key=lf_key, reverse=True)[:10]],
               'oudste_spelers': [strip(x) for x in sorted(oud, key=lf_key, reverse=True)[:10]],
               'jongste_doelpuntenmakers': [strip(x) for x in sorted(doel, key=lf_key)[:10]],
               'zonder_geboortedatum': sorted(pid for pid, rec in spelers.items() if rec.get('betaald') and not rec['betaald']['debuut'].get('leeftijd'))}
    for rec in spelers.values():
        for k in ('betaald', 'amateur', 'totaal'):
            if k in rec: rec[k].pop('_laatste', None)

    # ---------- trainers ----------
    # Betaald voetbal (telt voor records/ranglijst) en amateurtijd apart (eigen lijst, telt nergens mee).
    staff_id = {s['n']: s['id'] for s in d['staff']}
    def trainer_lijst(duels):
        tr = collections.defaultdict(lambda: {'totaal': leeg_resultaat(), 'per_type': collections.defaultdict(leeg_resultaat),
                                              'per_seizoen': collections.defaultdict(leeg_resultaat),
                                              'seizoenen': set(), 'eerste': None, 'laatste': None, 'periodes': [],
                                              'spelers': collections.Counter(), 'goals': collections.Counter(),
                                              'debutanten': [], 'duels': []})
        zonder = 0; gezien = set(); vorige = None; volgorde = []     # volgorde: (trainer, periode-index) over alle trainers
        for i, m in duels:
            n = m.get('tr')
            for l in m.get('lu') or []:                  # debutant = eerste duel van de speler in dit tijdperk
                if l[0] not in gezien:
                    gezien.add(l[0])
                    if n: tr[n]['debutanten'].append(P[l[0]]['id'])
            if not n: zonder += 1; continue
            t = tr[n]; tel(t['totaal'], m); tel(t['per_type'][m['c']], m); tel(t['per_seizoen'][seizoen_van(m)], m)
            t['seizoenen'].add(seizoen_van(m)); t['duels'].append(i)
            if t['eerste'] is None: t['eerste'] = i
            t['laatste'] = i
            if vorige != n:
                t['periodes'].append([i, i, leeg_resultaat()])   # nieuwe aaneengesloten periode
                volgorde.append((n, len(t['periodes']) - 1))
            t['periodes'][-1][1] = i; tel(t['periodes'][-1][2], m); vorige = n
            for l in m.get('lu') or []:
                t['spelers'][l[0]] += 1
                if len(l) > 2 and l[2]: t['goals'][l[0]] += l[2]
        # interim: korter dan 10 duels én ingeklemd tussen twee periodes van dezelfde andere trainer
        interim = set()
        for k in range(1, len(volgorde) - 1):
            n, pi_ = volgorde[k]; a, z = volgorde[k - 1][0], volgorde[k + 1][0]
            per = tr[n]['periodes'][pi_]
            if a == z != n and per[2]['wedstrijden'] < 10: interim.add((n, pi_))
        lijst = []
        for n, t in tr.items():
            tot = t['totaal']
            if not tot['wedstrijden']: continue
            def top(c, k, aantal): return [{'id': P[pi]['id'], 'naam': P[pi]['n'], k: x} for pi, x in sorted(c.items(), key=lambda y: (-y[1], P[y[0]]['n']))[:aantal]]
            best = max(t['duels'], key=lambda i: (M[i]['gf'] - M[i]['ga'], M[i]['gf']))
            slechtst = max(t['duels'], key=lambda i: (M[i]['ga'] - M[i]['gf'], M[i]['ga']))
            lijst.append({'naam': n, 'id': staff_id.get(n), **tot,
                          'winst_pct': round(100 * tot['W'] / tot['wedstrijden'], 1),
                          'per_type': dict(sorted(t['per_type'].items())),
                          'per_seizoen': {sz: r | {'saldo': r['voor'] - r['tegen']} for sz, r in sorted(t['per_seizoen'].items())},
                          'periodes': [{'van': ref(M[a], wids[a]), 'tot': ref(M[b], wids[b]), **r,
                                        **({'interim': True} if (n, k) in interim else {})}
                                       for k, (a, b, r) in enumerate(t['periodes'])],
                          'seizoenen': sorted(t['seizoenen']),
                          'eerste': ref(M[t['eerste']], wids[t['eerste']]),
                          'laatste': ref(M[t['laatste']], wids[t['laatste']]),
                          'meest_gebruikt': top(t['spelers'], 'wedstrijden', 10),
                          'topscorers': top(t['goals'], 'goals', 5),
                          'debutanten': len(t['debutanten']),
                          **({'grootste_zege': ref(M[best], wids[best])} if uitslag(M[best]) == 'W' else {}),
                          **({'zwaarste_nederlaag': ref(M[slechtst], wids[slechtst])} if uitslag(M[slechtst]) == 'V' else {})})
        lijst.sort(key=lambda x: (-x['wedstrijden'], x['naam']))
        return lijst, zonder
    trainers, zonder_trainer = trainer_lijst(offB)
    trainers_amateur, _ = trainer_lijst([(i, m) for i, m in off if tijdperk(m) == 'A'])

    # ---------- scheidsrechters ----------
    sr = collections.defaultdict(lambda: {'totaal': leeg_resultaat(), 'thuis': 0, 'uit': 0, 'eerste': None, 'laatste': None})
    zonder_sr = 0
    for i, m in offB:
        n = m.get('rf')
        if not n: zonder_sr += 1; continue
        r = sr[n]; tel(r['totaal'], m); r['thuis' if m['h'] else 'uit'] += 1
        if r['eerste'] is None: r['eerste'] = i
        r['laatste'] = i
    scheidsrechters = sorted(({'naam': n, **r['totaal'], 'thuis': r['thuis'], 'uit': r['uit'],
                               'eerste': ref(M[r['eerste']], wids[r['eerste']]),
                               'laatste': ref(M[r['laatste']], wids[r['laatste']])} for n, r in sr.items()),
                             key=lambda x: (-x['wedstrijden'], x['naam']))

    # ---------- tijdlijn ----------
    tl = []
    def ev(datum, soort, tekst, w=None):
        x = {'d': datum, 'soort': soort, 'tekst': tekst}
        if w: x['w'] = w
        tl.append(x)
    i0, m0 = offB[0]
    # eerste profwedstrijd (ook als het een oefenduel was): 14-08-1954 Alkmaar '54 - Sportclub Venlo '54
    prof = next(((i, m) for i, m in enumerate(M) if m['d'] >= GRENS_BETAALD and m['c'] != 'X'), None)
    if prof and prof[1]['c'] not in OFFICIEEL:
        ip, mp_ = prof
        x = {'d': mp_['d'], 'soort': 'begin', 'w': wids[ip],
             'tekst': f"Eerste profwedstrijd in Nederland: {wedstrijd_naam(mp_)} {stand(mp_)} (oefenduel onder de NBVB" + (f", aanvang {mp_['t']}" if mp_.get('t') else '') + ')'}
        tl.append(x)
    ev(m0['d'], 'begin', f"Eerste officiële duel in het betaald voetbal: {wedstrijd_naam(m0)} {stand(m0)}", wids[i0])
    # Clubnamen uit data.json/clubnamen (onderzocht), NIET uit het veld k (schrijfwijze per wedstrijd).
    tl += clubnaam_regels(d.get('clubnamen', []), m0['d'])
    # seizoenen: niveau en labels
    per_seizoen = collections.defaultdict(list)
    for i, m in off: per_seizoen[seizoen_van(m)].append(i)
    vorig_niveau = None
    for s in sorted(per_seizoen):
        idx = per_seizoen[s]; eerste, laatste = M[idx[0]], M[idx[-1]]
        niv = d['levels'].get(s)
        if niv and niv != vorig_niveau and vorig_niveau is not None:
            ev(eerste['d'], 'niveau', f"Seizoen {s}: VVV speelt in de {niv}", wids[idx[0]])
        vorig_niveau = niv or vorig_niveau
        for lab in (d['labels'].get(s) or '').split('|'):
            if not lab: continue
            if lab == 'Bekerwinnaar':
                fin = [j for j in idx if M[j]['c'] == 'B' and (M[j].get('rd') or '').lower() == 'finale' and M[j]['gf'] > M[j]['ga']]
                j = fin[0] if fin else idx[-1]
                ev(M[j]['d'], 'prijs', f"VVV wint de KNVB-beker: {wedstrijd_naam(M[j])} {stand(M[j])}", wids[j])
            elif lab == 'Kampioen':
                ev(laatste['d'], 'prijs', f"Kampioen van de {niv or 'competitie'} ({s})", wids[idx[-1]])
            elif lab == 'Periodetitel':
                ev(laatste['d'], 'prijs', f"Periodetitel in seizoen {s}")
            elif lab == 'Promotie':
                ev(laatste['d'], 'promotie', f"Promotie aan het eind van seizoen {s}")
            elif lab == 'Degradatie':
                ev(laatste['d'], 'degradatie', f"Degradatie aan het eind van seizoen {s}")
    for i, m in enumerate(M):   # prijzen uit losse toernooien (veld prijs), bijv. Zilveren Bal 1954
        if m.get('prijs'): ev(m['d'], 'prijs', f"VVV wint {lidwoord(m['prijs'])} {m['prijs']}: {wedstrijd_naam(m)} {stand(m)}", wids[i])
    grootste_w = max(offB, key=lambda x: (x[1]['gf'] - x[1]['ga'], x[1]['gf']))
    grootste_v = max(offB, key=lambda x: (x[1]['ga'] - x[1]['gf'], x[1]['ga']))
    publiek = max((x for x in offB if x[1].get('a')), key=lambda x: x[1]['a'])
    for (i, m), soort, t in [(grootste_w, 'record', 'Grootste overwinning'), (grootste_v, 'record', 'Grootste nederlaag'),
                             (publiek, 'record', f"Meeste publiek ({publiek[1]['a']:,} toeschouwers)".replace(',', '.'))]:
        ev(m['d'], soort, f"{t}: {wedstrijd_naam(m)} {stand(m)}", wids[i])
    tl.sort(key=lambda x: x['d'].ljust(10, '0'))

    # ---------- doelpunten: minuten, invallers, ruststand ----------
    def mnum(x):
        """'45+2' -> (45, 2); None als onbekend."""
        try:
            b, _, e = str(x).partition('+'); return (int(b), int(e or 0))
        except ValueError:
            return None
    def ht_vvv(m):
        """ruststand vanuit VVV als (voor, tegen), of None."""
        if not m.get('ht'): return None
        h, a = map(int, m['ht'].split('-')); return (h, a) if m['h'] else (a, h)
    goals_vvv = []   # (minuut-tuple, wedstrijd-index, ev)
    for i, m in offB:
        for e in m.get('ev') or []:
            if e.get('v') == 1 and mnum(e.get('m')): goals_vvv.append((mnum(e['m']), i, e))
    def goal_ref(t):
        (mi, pl), i, e = t
        r = {'minuut': e['m'], 'wedstrijd': ref(M[i], wids[i])}
        if 'i' in e: r['id'] = P[e['i']]['id']; r['naam'] = P[e['i']]['n']
        elif e.get('p'): r['naam'] = e['p']
        if e.get('f') == 'ed': r['eigen_doelpunt_tegenstander'] = True
        return r
    snelste = [goal_ref(g) for g in sorted(goals_vvv, key=lambda g: (g[0], M[g[1]]['d']))[:15]]
    blessuretijd = [goal_ref(g) for g in sorted(goals_vvv, key=lambda g: M[g[1]]['d']) if g[0][0] == 90 and g[0][1] > 0]   # 90+x
    # late beslissers: doelpunt vanaf de 85e minuut (geen verlenging) dat de laatste goal was en de uitslag veranderde
    late = []
    for i, m in offB:
        ev = [e for e in (m.get('ev') or []) if mnum(e.get('m'))]
        if not ev or len(ev) != m['gf'] + m['ga']: continue
        ev = sorted(ev, key=lambda e: mnum(e['m']))
        e = ev[-1]; mi = mnum(e['m'])
        if e.get('v') != 1 or not (85 <= mi[0] <= 90): continue
        if m['gf'] == m['ga'] + 1: soort = 'winnende goal'
        elif m['gf'] == m['ga']: soort = 'gelijkmaker'
        else: continue
        late.append(goal_ref((mi, i, e)) | {'soort': soort})
    # per kwartier (alleen duels met compleet scoreverloop)
    blokken = ['1-15', '16-30', '31-45+', '46-60', '61-75', '76-90+', 'verlenging']
    def blok_van(mi):
        b = mi[0]
        if b > 90: return 'verlenging'
        if b <= 45: return blokken[min(2, (b - 1) // 15)] if b > 0 else blokken[0]
        return blokken[3 + min(2, (b - 46) // 15)]
    kw = {b: {'voor': 0, 'tegen': 0} for b in blokken}
    for i, m in offB:
        ev = m.get('ev') or []
        if len(ev) != m['gf'] + m['ga'] or not all(mnum(e.get('m')) for e in ev): continue
        for e in ev: kw[blok_van(mnum(e['m']))]['voor' if e.get('v') == 1 else 'tegen'] += 1
    # invallers die scoorden (uit de opstelling: doelpunten van spelers die niet in de basis begonnen)
    inv = collections.defaultdict(lambda: {'goals': 0, 'invalbeurten': 0})
    for i, m in offB:
        for l in m.get('lu', []):
            if (l[1] if len(l) > 1 else 0) == 0:
                inv[l[0]]['invalbeurten'] += 1; inv[l[0]]['goals'] += l[2] if len(l) > 2 else 0
    invallers = sorted(({'id': P[k]['id'], 'naam': P[k]['n'], **v} for k, v in inv.items() if v['goals']),
                       key=lambda x: (-x['goals'], x['invalbeurten'], x['naam']))[:25]
    # ruststand en eindstand
    rust = {'met_ruststand': 0, 'achter_bij_rust_gewonnen': [], 'voor_bij_rust_verloren': [],
            'achter_bij_rust_gelijk': 0, 'voor_bij_rust_gelijk': 0,
            'bij_rust': {'voor': {'W': 0, 'G': 0, 'V': 0}, 'gelijk': {'W': 0, 'G': 0, 'V': 0}, 'achter': {'W': 0, 'G': 0, 'V': 0}}}
    for i, m in offB:
        hv = ht_vvv(m)
        if not hv: continue
        rust['met_ruststand'] += 1
        st = 'voor' if hv[0] > hv[1] else ('achter' if hv[0] < hv[1] else 'gelijk')
        u = uitslag(m); rust['bij_rust'][st][u] += 1
        r = ref(M[i], wids[i]) | {'rust': m['ht']}
        if st == 'achter' and u == 'W': rust['achter_bij_rust_gewonnen'].append(r)
        if st == 'voor' and u == 'V': rust['voor_bij_rust_verloren'].append(r)
        if st == 'achter' and u == 'G': rust['achter_bij_rust_gelijk'] += 1
        if st == 'voor' and u == 'G': rust['voor_bij_rust_gelijk'] += 1
    doelpunten = {'uitleg': 'Officiële duels, betaald voetbal. Minuten alleen waar het scoreverloop bekend is; '
                            'per_kwartier alleen duels met compleet scoreverloop. invallers komt uit de opstellingen.',
                  'met_minuut': len(goals_vvv), 'snelste': snelste, 'blessuretijd': blessuretijd,
                  'late_beslissers': late, 'per_kwartier': kw, 'invallers': invallers, 'rust': rust}

    # ---------- tegenstanders ----------
    def tegen_blok(lijst):
        r = leeg_resultaat(); thuis, uit = leeg_resultaat(), leeg_resultaat()
        per_type = collections.defaultdict(int); scorers = collections.Counter(); publiek = None
        for i, m in lijst:
            tel(r, m); tel(thuis if m['h'] else uit, m); per_type[m['c']] += 1
            for l in m.get('lu', []):
                if len(l) > 2 and l[2]: scorers[l[0]] += l[2]
            if m.get('a') and (publiek is None or m['a'] > M[publiek]['a']): publiek = i
        zege = max(lijst, key=lambda x: (x[1]['gf'] - x[1]['ga'], x[1]['gf']))
        nederlaag = max(lijst, key=lambda x: (x[1]['ga'] - x[1]['gf'], x[1]['ga']))
        b = {**r, 'thuis': thuis, 'uit': uit, 'per_type': dict(sorted(per_type.items())),
             'eerste': ref(M[lijst[0][0]], wids[lijst[0][0]]), 'laatste': ref(M[lijst[-1][0]], wids[lijst[-1][0]]),
             'topscorers': [{'id': P[k]['id'], 'naam': P[k]['n'], 'goals': v} for k, v in
                            sorted(scorers.items(), key=lambda x: (-x[1], P[x[0]]['n']))[:5]]}
        if zege[1]['gf'] > zege[1]['ga']: b['grootste_zege'] = ref(M[zege[0]], wids[zege[0]])
        if nederlaag[1]['ga'] > nederlaag[1]['gf']: b['grootste_nederlaag'] = ref(M[nederlaag[0]], wids[nederlaag[0]])
        if publiek is not None: b['meeste_publiek'] = ref(M[publiek], wids[publiek]) | {'a': M[publiek]['a']}
        return b
    per_club = collections.defaultdict(lambda: {'B': [], 'A': []})
    for i, m in off: per_club[m['o']][tijdperk(m)].append((i, m))
    tegenstanders = {}
    for club, tp in sorted(per_club.items()):
        rec = {}
        if tp['B']: rec['betaald'] = tegen_blok(tp['B'])
        if tp['A']: rec['amateur'] = tegen_blok(tp['A'])
        land = d.get('clubs', {}).get(club)
        if land: rec['land'] = land[0]
        tegenstanders[club] = rec

    # oefenduels per tegenstander (wens Dave 2-1-2027): apart van `tegenstanders` (dat blijft officieel), per tijdperk; ook clubs met
    # alleen oefenduels. Alleen c V (gestaakte duels zijn X en tellen niet); een duel zonder uitslag telt in `zonder_uitslag`.
    def oefen_blok(lijst):
        r = leeg_resultaat(); zu = 0
        met = [(i, m) for i, m in lijst if m.get('gf') is not None and m.get('ga') is not None]
        for _, m in met: tel(r, m)
        b = {k: r[k] for k in ('wedstrijden', 'W', 'G', 'V', 'voor', 'tegen')}
        b['eerste'] = ref(M[lijst[0][0]], wids[lijst[0][0]]); b['laatste'] = ref(M[lijst[-1][0]], wids[lijst[-1][0]])
        if len(met) < len(lijst): b['zonder_uitslag'] = len(lijst) - len(met)
        return b
    per_oefen = collections.defaultdict(lambda: {'B': [], 'A': []})
    for i, m in enumerate(M):
        if m['c'] == 'V': per_oefen[m['o']][tijdperk(m)].append((i, m))
    oefen_tegenstanders = {}
    for club, tp in sorted(per_oefen.items()):
        rec = {}
        if tp['B']: rec['betaald'] = oefen_blok(tp['B'])
        if tp['A']: rec['amateur'] = oefen_blok(tp['A'])
        land = d.get('clubs', {}).get(club)
        if land: rec['land'] = land[0]
        if club not in tegenstanders: rec['alleen_oefen'] = True
        oefen_tegenstanders[club] = rec

    # ---------- stadions: stadion per wedstrijd en stadiongeschiedenis (bron pipeline/stadions.json) ----------
    ST = Stadions()
    if ST.fouten: raise SystemExit('stadions.json: ' + '; '.join(ST.fouten))
    stadion_per_wedstrijd, per_stadion = {}, collections.defaultdict(lambda: {'B': [], 'A': [], 'oefen': 0})
    zonder_stadion = {'officieel_betaald': 0, 'officieel_amateur': 0, 'afgeleid_officieel': 0}
    for i, m in enumerate(M):
        x = ST.voor(m, wids[i])
        if x is None:
            if m['c'] in OFFICIEEL: zonder_stadion['officieel_betaald' if tijdperk(m) == 'B' else 'officieel_amateur'] += 1
            continue
        kort = {'st': x['st']}
        if x['naam'] != ST.reg[x['st']]['naam']: kort['naam'] = x['naam']
        if x.get('afgeleid'): kort['afgeleid'] = True
        if x.get('neutraal'): kort['neutraal'] = True
        stadion_per_wedstrijd[wids[i]] = kort
        if m['c'] in OFFICIEEL:
            per_stadion[x['st']][tijdperk(m)].append((i, m))
            if x.get('afgeleid'): zonder_stadion['afgeleid_officieel'] += 1
        elif m['c'] == 'V':
            per_stadion[x['st']]['oefen'] += 1

    def stadion_blok(lijst):
        r = leeg_resultaat(); r['thuis'] = r['uit'] = 0; publiek = None
        for i, m in lijst:
            tel(r, m); r['thuis' if m['h'] else 'uit'] += 1
            if m.get('a') and (publiek is None or m['a'] > M[publiek]['a']): publiek = i
        r['eerste'] = ref(M[lijst[0][0]], wids[lijst[0][0]]); r['laatste'] = ref(M[lijst[-1][0]], wids[lijst[-1][0]])
        if publiek is not None: r['meeste_publiek'] = ref(M[publiek], wids[publiek]) | {'a': M[publiek]['a']}
        return r

    stadions = {}
    for sid, s in sorted(ST.reg.items()):
        rec = {k: s[k] for k in ('naam', 'plaats', 'geopend', 'gesloten', 'namen', 'bronnen', 'notitie') if s.get(k)}
        if s.get('uit_wedstrijddata'): rec['uit_wedstrijddata'] = True
        thuis_vvv = [{k: r[k] for k in ('van', 'tot') if r.get(k)} for r in ST.thuis.get('VVV-Venlo', []) if r['st'] == sid]
        if thuis_vvv: rec['thuisstadion_vvv'] = thuis_vvv
        clubs = sorted(c for c, rijen in ST.thuis.items() if c != 'VVV-Venlo' and any(r['st'] == sid for r in rijen))
        if clubs: rec['clubs'] = clubs
        ps = per_stadion.get(sid)
        if ps:
            if ps['B']: rec['betaald'] = stadion_blok(ps['B'])
            if ps['A']: rec['amateur'] = stadion_blok(ps['A'])
            if ps['oefen']: rec['oefenduels'] = ps['oefen']
        stadions[sid] = rec

    # ---------- tijdlijn, deel 2: beide tijdperken, stadions, trainers, jubilea, spelers ----------
    # Deel 1 (hierboven) leidt het betaald voetbal af uit uitslagen, labels en clubnamen.
    # tijdperk: bij een moment met een wedstrijd geldt het tijdperk van die wedstrijd (bijv. de Zilveren Bal 1954
    # was een amateurtoernooi), anders de datum
    tp_van = {wids[i]: tijdperk(m) for i, m in enumerate(M)}
    for x in tl: x['tijdperk'] = tp_van.get(x.get('w')) or ('A' if x['d'] < GRENS_BETAALD[:len(x['d'])] else 'B')
    opr = d.get('oprichting') or {}
    bron_naam = {b['id']: f"{b['krant']} {b['datum']}" for b in opr.get('bronnen', [])}
    bron_naam |= {b['id']: f"{b['titel']} ({b['jaar']})" if b.get('jaar') else b['titel'] for b in opr.get('boeken', [])}
    def bronnen(ids): return [bron_naam.get(b, b) for b in ids or []]
    def ev2(datum, soort, tekst, tp, w=None, bron=None, **extra):
        x = {'d': datum, 'soort': soort, 'tekst': tekst, 'tijdperk': tp}
        if w: x['w'] = w
        if bron: x['bronnen'] = bron
        x.update({k: v for k, v in extra.items() if v is not None})
        tl.append(x)
    wid_van = {wids[i]: i for i in range(len(M))}
    def wid_op(datum, tegen=None):
        """wedstrijd-ID op een datum (eventueel met tegenstander), of None."""
        for i, m in enumerate(M):
            # oude clubnaam (data.json clubaliassen, samengevoegde clubs 30-12-2026) en de naam van toen (`ot`) tellen ook
            if m['d'] == datum and (tegen is None or any(t.lower() in (n or '').lower() for t in {tegen, d.get('clubaliassen', {}).get(tegen, tegen)}
                                                        for n in (m['o'], m.get('ot')))): return wids[i]
        return None

    # oprichting en vroege geschiedenis (data.json → oprichting.tijdlijn, Delpher en het jubileumboek)
    tl[:] = [x for x in tl if not (x['soort'] == 'naam' and x['d'] == (opr.get('datum') or '')[:10])]
    jub_jaren = {str(j['jaar']) for j in opr.get('jubilea', [])}
    for x in opr.get('tijdlijn', []):
        if re.match(r'^\d+ jaar VVV', x['tekst']) and x['datum'][:4] in jub_jaren:
            continue   # staat al als jubileum (met dezelfde wedstrijd) in de tijdlijn
        soort = 'oprichting' if x['datum'] == (opr.get('datum') or '')[:10] else 'club'
        ev2(x['datum'], soort, x['tekst'], 'A', bron=bronnen(x.get('bronnen')))
    for j in opr.get('jubilea', []):
        w = j.get('wedstrijd') or {}
        ev2(j['datum'][:10], 'jubileum', f"VVV {j['bestaan']} jaar: {j['tekst']}", 'A' if j['jaar'] < 1954 else 'B',
            w=wid_op(w['d'], w.get('o')) if w.get('d') else None, bron=bronnen(j.get('bronnen')))

    # amateurtijd: afdeling, klasse en kampioenschappen uit de eindstanden; bron = de bron van die stand (tables[s].src,
    # meestal voetbalarchieven.nl, soms een krant), met voetbalarchieven.nl als terugval als src ontbreekt
    # Een wissel van bond (Brabantsche/Noord-Brabantsche Voetbalbond, Limburgsche Voetbalbond (LVB), NVB) is geen promotie of degradatie
    # (besluit Dave 19-12-2026): dan geen regel; de overstap zelf staat in de tijdlijn (tijdlijn.json/oprichting.json, bijv. 1911-12 naar de NVB).
    vorige = vorige_bond = vorige_comp = vorige_sz = None
    for sz in sorted(t for t in d['tables'] if d['tables'][t].get('amateur')):
        t = d['tables'][sz]; comp = t.get('competitie'); k = klasse_amateur(comp); bnd = bond_amateur(comp)
        ep = vvv_eindplaats(t)
        jaar = sz[:4]
        tbron = [t.get('src') or 'voetbalarchieven.nl']
        if vorige_bond and bnd != vorige_bond: vorige = None          # andere bond: niveaus niet te vergelijken
        vorige_bond = bnd
        if k and vorige and k != vorige:
            # de promotie/degradatie volgt uit het vorige seizoen: zo formuleren (melding B 22-12-2026; 1922-23 kampioen na degradatie)
            ev2(sz, 'promotie' if k < vorige else 'degradatie',
                f"Seizoen {sz}: VVV speelt in de {comp}, na {'promotie' if k < vorige else 'degradatie'} uit de {vorige_comp} ({vorige_sz})", 'A',
                bron=tbron)
        if ep and str(ep['plaats']) == '1':
            ev2(sz, 'prijs', f"Kampioen van de {comp} ({sz})", 'A', bron=tbron)
        if k: vorige_comp, vorige_sz = comp, sz
        vorige = k or vorige

    # stadions (pipeline/stadions.json): alleen wat bij de VVV-geschiedenis hoort. Een VVV-stadion (thuisstadions["VVV-Venlo"], of een
    # stadion waar VVV op de datum van de opening/sluiting speelde) krijgt een tijdlijnmoment; openings- en sluitdatums van andere
    # stadions staan dan in het register (geopend/gesloten) zonder dat ze de tijdlijn van VVV vullen. Naamswissels: alleen VVV-stadions.
    vvv_st = {r['st'] for r in ST.thuis.get('VVV-Venlo', [])}
    for sid, s_ in ST.reg.items():
        if s_.get('uit_wedstrijddata'): continue
        tp = lambda dd: 'A' if dd[:4] < '1954' else 'B'
        for veld, tekst in (('geopend', 'Eerste wedstrijd in'), ('gesloten', 'Laatste wedstrijd in')):
            dd = s_.get(veld)
            if not dd: continue
            w_ = wid_op(dd)
            if sid in vvv_st or w_:
                ev2(dd, 'stadion', f"{tekst} {s_['naam']} ({s_['plaats']})", tp(dd), w=w_, bron=s_.get('bronnen'), stadion=sid)
        if sid in vvv_st:
            for n in s_.get('namen', []):
                ev2(n['van'], 'stadion', f"{s_['naam']} heet voortaan {n['naam']}", tp(n['van']), bron=s_.get('bronnen'), stadion=sid)

    # trainers: begin van elke periode (aaneengesloten reeks officiële duels onder dezelfde trainer)
    staff_id = {x['n']: x['id'] for x in d.get('staff', []) if x.get('f') == 'T'}
    for lijst, tp in ((offB, 'B'), ([x for x in off if tijdperk(x[1]) == 'A'], 'A')):
        vorige_tr = None
        for i, m in lijst:
            tr = m.get('tr')
            if tr and tr != vorige_tr:
                ev2(m['d'], 'trainer', f"{tr} trainer van VVV (eerste duel: {wedstrijd_naam(m)} {stand(m)})", tp,
                    w=wids[i], id=staff_id.get(tr))
            if tr: vorige_tr = tr

    # spelers die van de amateurtijd meegingen naar het betaald voetbal
    beide = []
    for pid, rec in spelers.items():
        a, b = rec.get('amateur'), rec.get('betaald')
        if a and b:
            rec['beide_tijdperken'] = True
            beide.append({'id': pid, 'naam': rec['naam'],
                          'amateur': {k: a[k] for k in ('wedstrijden', 'goals')} | {'van': a['debuut']['d'], 'tot': (a.get('afscheid') or {}).get('d')},
                          'betaald': {k: b[k] for k in ('wedstrijden', 'goals')} | {'van': b['debuut']['d'], 'tot': (b.get('afscheid') or {}).get('d')},
                          'totaal': {k: rec['totaal'][k] for k in ('wedstrijden', 'goals')}})
    beide.sort(key=lambda x: (-x['totaal']['wedstrijden'], x['naam']))
    for x in beide:
        x['amateur'] = {k: v for k, v in x['amateur'].items() if v is not None}
        x['betaald'] = {k: v for k, v in x['betaald'].items() if v is not None}
    if beide:
        ev2(m0['d'], 'spelers', f"{len(beide)} spelers uit de amateurtijd spelen ook in het betaald voetbal voor VVV",
            'B', w=wids[i0], ids=[x['id'] for x in beide])

    # losse gebeurtenissen (pipeline/tijdlijn.json, chat A en B)
    for x in json.load(open(os.path.join(HERE, 'tijdlijn.json'), encoding='utf-8')).get('gebeurtenissen', []):
        if not x.get('bronnen'): raise SystemExit(f"tijdlijn.json: gebeurtenis {x.get('d')} zonder bronnen")
        if x.get('w') and x['w'] not in wid_van: raise SystemExit(f"tijdlijn.json: onbekende wedstrijd {x['w']}")
        ev2(x['d'], x.get('soort', 'overig'), x['tekst'], x.get('tijdperk') or ('A' if x['d'][:4] < '1954' else 'B'),
            w=x.get('w'), bron=x['bronnen'], zeker=x.get('zeker'), notitie=x.get('notitie'))

    def tl_sleutel(x):
        """Sorteersleutel voor JJJJ-MM-DD, JJJJ-MM, JJJJ, seizoen JJJJ-JJJJ en '1908 of 1909'."""
        dd = x['d']
        if re.match(r'^\d{4}-\d{4}$', dd): return dd[:4] + '-07-01'   # seizoen: begin juli
        mm = re.match(r'^(\d{4})(-\d{2})?(-\d{2})?', dd)
        return mm.group(1) + (mm.group(2) or '-01') + (mm.group(3) or '-01') + ('~' if not mm.group(3) else '')
    VOLGORDE = ['oprichting', 'naam', 'club', 'begin', 'stadion', 'niveau', 'trainer', 'spelers', 'europa', 'record',
                'jubileum', 'prijs', 'promotie', 'degradatie', 'bestuur', 'overig']
    # Een kampioensregel met alleen een seizoen ('Kampioen van de … (1906-1907)') is het eindresultaat: na de gebeurtenissen van dat
    # seizoen, direct na het laatste competitieduel van VVV (c C). Viert of noemt een losse gebeurtenis van dat seizoen (soort club/overig)
    # het kampioenschap van die klasse eerder ('kampioenschap van de <klasse>'), dan direct daarvóór (1941-42: feest 8-4-1942, laatste duel 19-4-1942). Regels over het begin van een
    # seizoen (promotie/degradatie 'Seizoen …: VVV speelt in de …', 'in de nieuwe eerste klasse') blijven op begin juli (melding D 30-12-2026).
    def eind_sleutel(x):
        sz = x['d']
        laatste = max((m['d'] for m in M if m.get('c') == 'C' and seizoen_van(m) == sz), default=None)
        if not laatste: return None
        mc = re.match(r'^Kampioen van de (.+) \(\d{4}-\d{4}\)$', x['tekst']); comp = mc.group(1) if mc else None
        feest = min((y['d'] for y in tl if y is not x and y['soort'] in ('club', 'overig') and re.match(r'^\d{4}-\d{2}-\d{2}$', y['d'])
                     and sz[:4] + '-07-01' <= y['d'] < laatste and comp and f'kampioenschap van de {comp}'.lower() in y['tekst'].lower()), default=None)
        return (feest, -1) if feest else (laatste + '~', 0)
    _eind = {id(x): eind_sleutel(x) for x in tl if x['soort'] == 'prijs' and re.match(r'^\d{4}-\d{4}$', x['d'])}
    tl.sort(key=lambda x: _eind.get(id(x)) or (tl_sleutel(x), VOLGORDE.index(x['soort']) if x['soort'] in VOLGORDE else 99))

    # ---------- clublogo per seizoen (bron site/clublogos.json, gebouwd door build_beelden.py, chat E) ----------
    # Regel: het logo uit `periodes` waarvan van <= seizoen <= tot (seizoenen JJJJ-JJJJ), anders `standaard`.
    logos = json.load(open(os.path.join(SITE, 'clublogos.json'), encoding='utf-8'))
    def moederclub(club):
        """Jeugdploeg → moederclub (besluit Dave 10-12-2026: 'Jong PSV' en 'FC Neuss 2' krijgen het logo van de moederclub)."""
        kaal = club[5:] if club.startswith('Jong ') else club[:-2] if club.endswith(' 2') else None
        if not kaal: return None
        if kaal in logos: return kaal
        return next((k for k in logos if kaal in k or k in kaal), None)
    def logo_voor(club, sz):
        L = logos.get(club) or logos.get(moederclub(club) or '')
        if not L: return None
        for per in L.get('periodes', []):
            if (not per.get('van') or per['van'] <= sz) and (not per.get('tot') or sz <= per['tot']): return per['bestand']
        return L.get('standaard')
    logo_per_seizoen = {}
    clubs_per_seizoen = collections.defaultdict(set)
    for m in M:
        sz = seizoen_van(m); clubs_per_seizoen[sz].add(m['o']); clubs_per_seizoen[sz].add(m.get('ploeg') or 'VVV-Venlo')
    for sz in sorted(clubs_per_seizoen):
        rij = {c: logo_voor(c, sz) for c in sorted(clubs_per_seizoen[sz])}
        logo_per_seizoen[sz] = {c: l for c, l in rij.items() if l}
    zonder_logo = collections.Counter(m['o'] for _, m in offB if not (logos.get(m['o']) or moederclub(m['o'])))
    dekking_logo = {'tegenstanders_betaald': len({m['o'] for _, m in offB}),
                    'zonder_logo': len(zonder_logo),
                    'zonder_logo_meeste_duels': [{'club': c, 'duels': n} for c, n in
                                                 sorted(zonder_logo.items(), key=lambda x: (-x[1], x[0]))[:25]],
                    'vvv_periodes': len(logos.get('VVV-Venlo', {}).get('periodes', []))}

    # ---------- seizoenen, ranglijsten per niveau, reeksen, niveaus, totalen, minuten per wedstrijd ----------
    # Alles wat de frontends voorheen zelf telden (besluit 10-12-2026: geen tellingen in de html-site).
    def wgv(lijst):
        r = leeg_resultaat()
        for _, m in lijst: tel(r, m)
        return r

    def mref(i): return ref(M[i], wids[i])

    # minuten per wedstrijd: wedstrijd-ID -> lijst in de volgorde van lu (null = onbekend)
    # gestaakte duels: geen minuten (het duel duurde korter dan 90 minuten en telt nergens mee; melding A 22-12-2026)
    minuten_per_wedstrijd = {wids[i]: speelminuten(m) for i, m in enumerate(M) if m.get('lu') and not m.get('gestaakt')}

    # seizoenen
    tabellen = d.get('tables', {})
    PID = {p['id']: i for i, p in enumerate(P)}
    SELECTIE_EXTRA = selectie_extra(PID, delen=d.get('seizoen_delen', {}))
    SZ_NOTITIE = seizoen_notities()
    _zonder = set(SZ_NOTITIE) - {seizoen_van(m) for m in M}
    if _zonder: raise SystemExit(f'seizoen_notities.json: seizoen zonder duels: {sorted(_zonder)}')
    squads_s = (d.get('squads') or {}).get('s', {}); cur_s = (d.get('squads') or {}).get('cur') or d['squad']['s']
    per_sz = collections.defaultdict(list)
    for i, m in enumerate(M): per_sz[seizoen_van(m)].append(i)
    seizoenen = {}
    for sz in sorted(per_sz):
        idx = per_sz[sz]
        offi = [(i, M[i]) for i in idx if M[i]['c'] in OFFICIEEL]
        offi_B = [(i, m) for i, m in offi if tijdperk(m) == 'B']; offi_A = [(i, m) for i, m in offi if tijdperk(m) == 'A']
        comp_B = [(i, m) for i, m in offi_B if m['c'] == 'C']
        rec = {'niveau': d['levels'].get(sz), 'label': d['labels'].get(sz) or None}
        if offi_B: rec['betaald'] = wgv(offi_B) | {'competitie': wgv(comp_B)}
        if offi_A: rec['amateur'] = wgv(offi_A) | {'competitie': wgv([(i, m) for i, m in offi_A if m['c'] == 'C'])}
        rec['oefenduels'] = sum(1 for i in idx if M[i]['c'] == 'V')
        thuis = [m['a'] for _, m in comp_B if m['h'] and m.get('a')]
        if thuis: rec['thuispubliek'] = {'gemiddeld': round(sum(thuis) / len(thuis)), 'duels': len(thuis)}
        trs = list(dict.fromkeys(m['tr'] for _, m in offi if m.get('tr')))
        if trs: rec['trainers'] = trs
        if any(m['c'] == 'P' for _, m in offi): rec['nacompetitie'] = True
        t = tabellen.get(sz)
        if t:
            ep = vvv_eindplaats(t)
            if ep: rec['plek'] = ep
            # bond van de amateurstand (1954-55 niet: daar staat de bond per deel in seizoen_delen)
            if sz < '1954-1955':
                rec['bond'] = bond_seizoen(sz, t.get('competitie'))
                # niveau voor de kolom Niveau: de klasse zonder bondsnaam (tables[s].competitie houdt de volledige naam)
                if not rec.get('niveau'): rec['niveau'] = niveau_amateur(t.get('competitie'))
        # selectie: officiële lijst (squads) aangevuld met wie speelde (zelfde regel als voorheen in de frontend)
        agg = {}
        for i, m in offi:
            for l, mn in zip(m.get('lu') or [], speelminuten(m)):
                a = agg.setdefault(l[0], {'wedstrijden': 0, 'basis': 0, 'goals': 0, 'minuten': 0, 'minuten_bekend': 0})
                a['wedstrijden'] += 1; a['basis'] += 1 if (l[1] if len(l) > 1 else 0) else 0; a['goals'] += l[2] if len(l) > 2 else 0
                if mn is not None: a['minuten'] += mn; a['minuten_bekend'] += 1
        lijst = squads_s.get(sz) or (d['squad']['p'] if d['squad'].get('s') == sz else None)
        nul = {'wedstrijden': 0, 'basis': 0, 'goals': 0, 'minuten': 0, 'minuten_bekend': 0}
        sel = []
        if lijst:
            op_lijst = {x['i'] for x in lijst}
            for x in lijst:
                r = {'id': P[x['i']]['id'], 'naam': P[x['i']]['n'], **{k: x[k] for k in ('nr', 'pos', 'via') if x.get(k)}, **agg.get(x['i'], nul)}
                sel.append(r)
            for pi, a in sorted(agg.items(), key=lambda x: (-x[1]['wedstrijden'], P[x[0]]['n'])):
                if pi not in op_lijst:
                    sel.append({'id': P[pi]['id'], 'naam': P[pi]['n'], **({'pos': P[pi]['pos']} if P[pi].get('pos') else {}),
                                'niet_op_lijst': True, **({'vertrokken': True} if sz == cur_s else {}), **a})
            rec['selectie_officieel'] = True
        else:
            sel = [{'id': P[pi]['id'], 'naam': P[pi]['n'], **a} for pi, a in sorted(agg.items(), key=lambda x: (-x[1]['wedstrijden'], -x[1]['goals'], P[x[0]]['n']))]
        # aanvulling met bron (pipeline/selectie_extra.json): spelers zonder (bekend) duel, bijv. van een kampioensplaat
        for x in SELECTIE_EXTRA.get(sz, []):
            r = next((y for y in sel if y['id'] == x['id']), None)
            if r:
                r.setdefault('bronnen', []).append(x['bron'])
                if x.get('deel'):   # deel alleen bij spelers zonder duel; meerdere regels: één deel (gecontroleerd in selectie_extra)
                    if not r.get('zonder_duel'): raise SystemExit(f"selectie_extra.json: {x['id']} ({sz}) speelde al; deel alleen bij spelers zonder duel")
                    r['deel'] = x['deel']
                continue
            pi = PID.get(x['id'])
            sel.append({'id': x['id'], 'naam': P[pi]['n'], **({'pos': P[pi]['pos']} if P[pi].get('pos') else {}), **nul,
                        'zonder_duel': True, 'bronnen': [x['bron']], **({'notitie': x['notitie']} if x.get('notitie') else {}),
                        **({'deel': x['deel']} if x.get('deel') else {})})
        # (na selectie_extra: wie daar al staat, blijft zoals hij was)
        # amateurtijd: wie alleen in oefenduels speelde (in `lu`, niet alleen `genoemd`) hoort ook bij de selectie (telregel "wie in een
        # seizoen voor VVV speelde"; melding D 1-1-2027): 0 officiële duels, `oefenduels` = aantal, `alleen_oefen: true`. Telt nergens mee.
        # Betaald voetbal niet (proefspelers in oefenduels). Een combinatie-elftal van VVV staat niet apart in het model en telt dus mee.
        oefen = collections.Counter()
        for i in idx:
            m = M[i]
            if m['c'] == 'V' and tijdperk(m) == 'A':
                for pi_ in dict.fromkeys(l[0] for l in m.get('lu') or []): oefen[pi_] += 1
        in_sel = {r['id'] for r in sel}
        for pi_, n_ in sorted(oefen.items(), key=lambda x: (-x[1], P[x[0]]['n'])):
            if P[pi_]['id'] in in_sel: continue
            sel.append({'id': P[pi_]['id'], 'naam': P[pi_]['n'], **({'pos': P[pi_]['pos']} if P[pi_].get('pos') else {}), **nul,
                        'alleen_oefen': True, 'oefenduels': n_})
        if sel: rec['selectie'] = sel
        if sz in SZ_NOTITIE: rec['notitie'] = SZ_NOTITIE[sz]   # korte regel met bron (pipeline/seizoen_notities.json, 1-1-2027)
        top = sorted(((r['goals'], r['naam'], r['id']) for r in sel if r['goals']), key=lambda x: (-x[0], x[1]))[:5]
        if top: rec['topscorers'] = [{'id': i_, 'naam': n_, 'goals': g_} for g_, n_, i_ in top]
        # seizoensdelen (1954-55: NBVB, KNVB-najaar, KNVB na de fusie): een W-G-V-blok en topscorers per deel
        delen = []
        for deel in d.get('seizoen_delen', {}).get(sz, []):
            ids_ = set(deel.get('wedstrijden') or [])
            dm_ = [(i, M[i]) for i in idx if wids[i] in ids_ and M[i]['c'] in OFFICIEEL]
            if not dm_: continue
            g_ = collections.Counter()
            for _, m in dm_:
                for l in m.get('lu') or []:
                    if len(l) > 2 and l[2]: g_[l[0]] += l[2]
            x = {'deel': deel['deel'], 'ploeg': deel.get('ploeg'), 'tijdperk': tijdperk(dm_[0][1]), **wgv(dm_)}
            if g_:
                x['topscorers'] = [{'id': P[pi]['id'], 'naam': P[pi]['n'], 'goals': n_} for pi, n_ in sorted(g_.items(), key=lambda y: (-y[1], P[y[0]]['n']))[:5]]
            elif deel.get('doelpuntenmakers'):          # KNVB-najaar: alleen totalen per speler bekend
                x['topscorers'] = [{'naam': n_, 'goals': g} for n_, g in sorted(deel['doelpuntenmakers'].items(), key=lambda y: (-y[1], y[0]))[:5]]
            delen.append(x)
        if delen: rec['delen'] = delen
        seizoenen[sz] = {k: v for k, v in rec.items() if v is not None}

    # ranglijsten: alle officiële profduels en per niveau
    LEEFTIJD_ONBEKEND = None
    def lf(geb, op):
        if not geb or len(geb) != 10: return LEEFTIJD_ONBEKEND
        b, x = date.fromisoformat(geb), date.fromisoformat(op)
        j = x.year - b.year - ((x.month, x.day) < (b.month, b.day))
        try: laatste = b.replace(year=b.year + j)
        except ValueError: laatste = date(b.year + j, 3, 1)
        return {'jaren': j, 'dagen': (x - laatste).days}
    def reeks(lijst, ok):
        best = (0, None, None); cur = 0; a = None
        for i, m in lijst:
            if ok(m):
                if not cur: a = i
                cur += 1
                if cur > best[0]: best = (cur, a, i)
            else: cur = 0
        return {'wedstrijden': best[0], 'van': mref(best[1]), 'tot': mref(best[2])} if best[0] else None
    def ranglijst(lijst):
        ag = {}
        for i, m in lijst:
            for l, mn in zip(m.get('lu') or [], speelminuten(m)):
                a = ag.setdefault(l[0], {'wedstrijden': 0, 'invaller': 0, 'goals': 0, 'minuten': 0, 'eerste': i, 'laatste': i})
                a['wedstrijden'] += 1; a['invaller'] += 0 if (l[1] if len(l) > 1 else 0) else 1
                a['goals'] += l[2] if len(l) > 2 else 0; a['minuten'] += mn or 0; a['laatste'] = i
        def top(sleutel, n=25):
            rij = sorted(((pi, a) for pi, a in ag.items() if a[sleutel]), key=lambda x: (-x[1][sleutel], P[x[0]]['n']))[:n]
            return [{'id': P[pi]['id'], 'naam': P[pi]['n'], sleutel: a[sleutel], **({'wedstrijden': a['wedstrijden']} if sleutel != 'wedstrijden' else {'goals': a['goals']})} for pi, a in rij]
        def top_duels(key, n=10, filt=lambda m: True, extra=None):
            rij = sorted([(i, m) for i, m in lijst if filt(m)], key=key)[:n]
            return [mref(i) | (extra(m) if extra else {}) for i, m in rij]
        per_sz_goals = collections.Counter()
        for i, m in lijst:
            for l in m.get('lu') or []:
                if len(l) > 2 and l[2]: per_sz_goals[(seizoen_van(m), l[0])] += l[2]
        jong, oud = [], []
        for pi, a in ag.items():
            g = P[pi].get('b')
            x = lf(g, M[a['eerste']]['d']); y = lf(g, M[a['laatste']]['d'])
            if x: jong.append({'id': P[pi]['id'], 'naam': P[pi]['n'], 'leeftijd': x, 'wedstrijd': mref(a['eerste'])})
            if y: oud.append({'id': P[pi]['id'], 'naam': P[pi]['n'], 'leeftijd': y, 'wedstrijd': mref(a['laatste'])})
        k_lf = lambda z: (z['leeftijd']['jaren'], z['leeftijd']['dagen'])
        tr = {}
        for i, m in lijst:
            if not m.get('tr'): continue
            t_ = tr.setdefault(m['tr'], {**leeg_resultaat(), 'van': m['d'], 'tot': m['d']}); tel(t_, m); t_['tot'] = m['d']
        trainers_lijst = [{'naam': n_, **({'id': staff_id[n_]} if n_ in staff_id else {}), 'van': t_['van'], 'tot': t_['tot'],
                           **{k: t_[k] for k in ('wedstrijden', 'W', 'G', 'V')}, 'winst_pct': round(100 * t_['W'] / t_['wedstrijden'])}
                          for n_, t_ in sorted(tr.items(), key=lambda x: -x[1]['wedstrijden']) if t_['wedstrijden'] >= 20]
        return {'duels': len(lijst), 'seizoenen': len({seizoen_van(m) for _, m in lijst}),
                'topscorers': top('goals'), 'meeste_wedstrijden': top('wedstrijden'),
                'meeste_minuten': top('minuten'), 'vaakst_ingevallen': top('invaller'),
                'grootste_zeges': top_duels(lambda x: (-(x[1]['gf'] - x[1]['ga']), -x[1]['gf'], x[1]['d'])),
                'zwaarste_nederlagen': top_duels(lambda x: (-(x[1]['ga'] - x[1]['gf']), -x[1]['ga'], x[1]['d'])),
                'meeste_doelpunten_duel': top_duels(lambda x: (-(x[1]['gf'] + x[1]['ga']), x[1]['d'])),
                'meeste_publiek_thuis': top_duels(lambda x: (-x[1]['a'], x[1]['d']), filt=lambda m: m.get('a') and m['h'], extra=lambda m: {'a': m['a']}),
                'meeste_goals_seizoen': [{'id': P[pi]['id'], 'naam': P[pi]['n'], 'seizoen': sz_, 'goals': g_}
                                         for (sz_, pi), g_ in sorted(per_sz_goals.items(), key=lambda x: (-x[1], x[0][0]))[:10]],
                'reeksen': {k: v for k, v in (('zonder_nederlaag', reeks(lijst, lambda m: uitslag(m) != 'V')),
                                              ('overwinningen', reeks(lijst, lambda m: uitslag(m) == 'W')),
                                              ('zonder_overwinning', reeks(lijst, lambda m: uitslag(m) != 'W')),
                                              ('nederlagen', reeks(lijst, lambda m: uitslag(m) == 'V'))) if v},
                'jongste_debutanten': sorted(jong, key=k_lf)[:10], 'oudste_spelers': sorted(oud, key=k_lf, reverse=True)[:10],
                'trainers': trainers_lijst}
    NIVEAUS = ['Eredivisie', 'Eerste Divisie', 'Tweede Divisie']
    ranglijsten = {'alle': ranglijst(offB)}
    for niv in NIVEAUS:
        ranglijsten[niv] = ranglijst([(i, m) for i, m in offB if d['levels'].get(seizoen_van(m)) == niv])

    # duels per niveau (tabel "Duels per niveau", met het volgende jubileum in de competitie)
    def volgend_jubileum(n):
        stap = 50 if n < 500 else 100
        return (n // stap + 1) * stap
    niveaus = []
    for niv in NIVEAUS + ['Overig']:
        sel_ = [(i, m) for i, m in offB if (d['levels'].get(seizoen_van(m)) if d['levels'].get(seizoen_van(m)) in NIVEAUS else 'Overig') == niv]
        if not sel_: continue
        comp_ = [(i, m) for i, m in sel_ if m['c'] == 'C']
        szs = sorted({seizoen_van(m) for _, m in sel_})
        niveaus.append({'niveau': niv, 'seizoenen': len(szs), 'van': szs[0], 'tot': szs[-1], 'competitie': wgv(comp_),
                        'officieel': wgv(sel_), 'volgend_jubileum_competitie': volgend_jubileum(len(comp_))})
    huidig_niveau = d['levels'].get(seizoen_van(offB[-1][1]))

    # leeftijd bij overlijden (spelers en clubmensen met volledige geboorte- en overlijdensdatum; een onvolledige sterfdatum (dj) geeft geen exacte leeftijd)
    overlijdensleeftijd = {}
    for p in list(P) + list(d.get('staff', [])):
        if p.get('dd') and len(p['dd']) == 10 and p.get('id'):
            x = lf(p.get('b'), p['dd'])
            if x: overlijdensleeftijd[p['id']] = x

    # totalen voor de overzichtspagina's
    alle = ranglijsten['alle']
    eerste_bekend = next((i for i, m in enumerate(M) if m.get('gf') is not None), None)
    totalen = {'betaald': wgv(offB), 'amateur': wgv([(i, m) for i, m in off if tijdperk(m) == 'A']),
               'amateurduels': sum(1 for m in M if tijdperk(m) == 'A'), 'oefenduels': sum(1 for m in M if m['c'] == 'V'),
               'seizoenen_betaald': len({seizoen_van(m) for _, m in offB}),
               'seizoenen_per_niveau': {x['niveau']: x['seizoenen'] for x in niveaus},
               'huidig_niveau': huidig_niveau,
               'spelers_betaald': sum(1 for r in spelers.values() if r.get('betaald')),
               'trainers_betaald': len(trainers),
               'eerste_bekende_wedstrijd': mref(eerste_bekend) if eerste_bekend is not None else None,
               'eerste_officiele_betaald': mref(offB[0][0]),
               'meeste_wedstrijden': alle['meeste_wedstrijden'][0], 'topscorer': alle['topscorers'][0],
               'meeste_minuten': alle['meeste_minuten'][0],
               'meeste_publiek': alle['meeste_publiek_thuis'][0] if alle['meeste_publiek_thuis'] else None,
               'grootste_zege': alle['grootste_zeges'][0]}
    if trainers: totalen['trainer_meeste_wedstrijden'] = {k: trainers[0][k] for k in ('naam', 'id', 'wedstrijden') if k in trainers[0]}

    # ---------- erelijst: prijzen uit labels per seizoen en uit toernooien (veld prijs) ----------
    erelijst = []
    for s in sorted(d['labels']):
        for lab in (d['labels'][s] or '').split('|'):
            if lab in ('Kampioen', 'Bekerwinnaar', 'Periodetitel'):
                x = {'seizoen': s, 'prijs': {'Kampioen': f"Kampioen {d['levels'].get(s, '')}".strip(), 'Bekerwinnaar': 'KNVB-beker', 'Periodetitel': 'Periodetitel'}[lab], 'soort': lab.lower(), 'tijdperk': 'B'}
                if lab == 'Bekerwinnaar':
                    fin = [j for j in per_seizoen.get(s, []) if M[j]['c'] == 'B' and (M[j].get('rd') or '').lower() == 'finale']
                    if fin: x['wedstrijd'] = ref(M[fin[0]], wids[fin[0]])
                erelijst.append(x)
    for i, m in enumerate(M):
        if m.get('prijs'):
            erelijst.append({'seizoen': seizoen_van(m), 'prijs': m['prijs'] + ' ' + m['d'][:4], 'soort': 'toernooi', 'wedstrijd': ref(M[i], wids[i]), 'tijdperk': tijdperk(m)})
    # kampioenschappen uit de amateurtijd: eindstand met VVV op plaats 1 (bron: die van de stand, tables[s].src; besluit 10-12-2026)
    for sz in sorted(t for t in d['tables'] if d['tables'][t].get('amateur')):
        tab = d['tables'][sz]; ep = vvv_eindplaats(tab)
        if ep and str(ep['plaats']) == '1':
            erelijst.append({'seizoen': sz, 'prijs': f"Kampioen {tab.get('competitie') or ''}".strip(), 'soort': 'kampioen', 'tijdperk': 'A'})
    erelijst.sort(key=lambda x: (x['seizoen'], x.get('wedstrijd', {}).get('d', '')))

    # voorzitters per seizoen: bij iemand met `rollen` tellen alleen de seizoenen van een rol met f "Z" (zoals build_controle.py),
    # anders de hoofdfunctie f "Z" met s. Volgorde binnen een seizoen = volgorde in data.json → staff.
    voorzitters = collections.defaultdict(list)
    for x in d.get('staff', []):
        if x.get('rollen'):
            paren = [(sz, r.get('rol') or 'voorzitter') for r in x['rollen'] if r.get('f') == 'Z' for sz in r.get('s') or []]
        elif x.get('f') == 'Z':
            paren = [(sz, 'voorzitter') for sz in x.get('s') or []]
        else:
            paren = []
        for sz, rol in paren:
            if not any(v['id'] == x['id'] for v in voorzitters[sz]):
                voorzitters[sz].append({'id': x['id'], 'naam': x['n'], 'rol': rol})
    voorzitters = dict(sorted(voorzitters.items()))

    out = {'fmt': 2, 'generated': d['generated'],
           'uitleg': 'Officiële duels = competitie, KNVB-beker en play-offs/nacompetitie. '
                     'zeker=false: rond deze datum ontbreekt van een officieel duel de opstelling.',
           'grens_betaald_voetbal': GRENS_BETAALD,
           'dekking': {'officieel': len(off), 'officieel_betaald': len(offB), 'officieel_amateur': len(off) - len(offB), 'zonder_opstelling': len(zonder_lu), 'zonder_opstelling_amateur': len(zonder_lu_A),
                       'zonder_trainer': zonder_trainer, 'zonder_scheidsrechter': zonder_sr,
                       'zonder_stadion': zonder_stadion, 'logo': dekking_logo},
           'logo_per_seizoen': logo_per_seizoen,
           'totalen': totalen, 'niveaus': niveaus, 'seizoenen': seizoenen, 'ranglijsten': ranglijsten,
           'minuten_per_wedstrijd': minuten_per_wedstrijd, 'overlijdensleeftijd': overlijdensleeftijd,
           'stadions': stadions, 'stadion_per_wedstrijd': stadion_per_wedstrijd,
           'spelers': dict(sorted(spelers.items())), 'trainers': trainers, 'trainers_amateur': trainers_amateur,
           'scheidsrechters': scheidsrechters, 'tijdlijn': tl, 'records': records, 'amateur_en_betaald': beide,
           'doelpunten': doelpunten, 'tegenstanders': tegenstanders, 'oefen_tegenstanders': oefen_tegenstanders, 'erelijst': erelijst, 'voorzitters': voorzitters}
    met_doelsaldo(out)   # wens Dave 21-12-2026: overal sorteren, ook op doelsaldo (de site rekent het niet zelf uit)
    import publicatie; out = publicatie.publiceer(out, 'stats.json')   # interne opmerkingen eruit (besluit Dave 29-12-2026)
    json.dump(out, open(os.path.join(SITE, 'stats.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(f"stats: {len(spelers)} spelers, {len(trainers)} trainers, {len(scheidsrechters)} scheidsrechters, "
          f"{len(tl)} tijdlijnmomenten; officieel {len(off)}, zonder opstelling {len(zonder_lu)}")


if __name__ == '__main__':
    main()
