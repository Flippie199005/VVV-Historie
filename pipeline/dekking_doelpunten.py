"""Doelpunten per doelpunt en per eigenschap gedekt door een andere bron dan het clubarchief (rol A, build_data.py).

Regel (besluit Dave 25-12-2026 en 26-12-2026, "mag bron schrappen waar andere bron staat"): het clubarchief vervalt als
bron voor de doelpunten van een duel zodra bij elk doelpunt de maker, de minuut en de soort (strafschop, eigen doelpunt
of gewoon) elk door minstens één andere bron zonder verschil op dat punt gesteund worden. Dat mogen verschillende bronnen
zijn. Kenmerken van een bron:

- maker: elke bron met 'doelpunten' in `velden` en geen verschil in maker, volgorde of soort; Wikipedia en voetbal.com
  per doelpunt uit hun eigen lijst. voetbalarchieven.nl noemt bij een eigen doelpunt geen naam en steunt die maker niet.
- minuut: alleen een bron die de minuten noemt: Transfermarkt, 'minuten' (hele lijst gelijk) of 'noemt_minuten' in
  wedstrijd_bronnen.json, en Wikipedia en voetbal.com per doelpunt (precies dezelfde minuut). voetbalarchieven.nl noemt
  geen minuten. Een minuutverschil, ook een beoordeeld verschil, is geen steun voor onze minuut.
- soort: alleen een bron die strafschoppen en eigen doelpunten aangeeft: voetbalarchieven.nl, de wedstrijdlijsten van
  Wikipedia en een bron met 'soort': true; 'soort': false zegt dat een bron het bij dit duel niet doet (voetbalarchieven.nl
  in 1997-98). Transfermarkt en voetbal.com nooit. Een gewoon doelpunt is gesteund door elke bron die de maker steunt,
  behalve als een bron bij dat duel (ook beoordeeld) een strafschop of eigen doelpunt anders noemt: zwijgen is dan geen
  steun, en een bron met het kenmerk soort moet het gewone doelpunt steunen.
- een open verschil in maker, volgorde of soort blokkeert het hele duel.

Een bron is een dict zoals in de bronnenlijst (naam, velden, verschillen, beoordeling) met de kenmerken uit
wedstrijd_bronnen.json als `_minuten`, `_noemt_minuten` en `_soort` (1 = ja, -1 = nee)."""
import re

SOORTBRON = ('voetbalarchieven.nl',)          # geeft strafschoppen en eigen doelpunten aan
GEENSOORT = ('Transfermarkt', 'voetbal.com')  # geeft ze nooit aan
GEENNAAM_ED = ('voetbalarchieven.nl',)        # noemt bij een eigen doelpunt geen naam

_RVS = [(re.compile(r'^(uitslag|thuis/uit|datum|tegenstander)'), 'uitslag'), (re.compile(r'^[\d.]+ toeschouwers \(site'), 'toeschouwers'),
        (re.compile(r'^scheidsrechter'), 'scheidsrechter'), (re.compile(r'^ruststand'), 'ruststand'),
        (re.compile(r'^(doelpunt|strafschop)'), 'doelpunten'), (re.compile(r'^(basis|opstelling|wissel)'), 'opstelling')]
_RMIN1 = re.compile(r'^doelpunt (.+) in minuut (\S+) \(site: (\S+)\)$')
_RMINL = re.compile(r'^doelpunten in de (.+) minuut \(site: (.+)\)$')
_RMINS = re.compile(r"^(\d+-\d+(?:(?:, | en )\d+-\d+)*)(?: van [^(),;]+?)? in de ([\de, ]+?(?: en \d+e)?) minuut \(site: ([\de, ]+?(?: en \d+e)?)\)$")


def vs_veld(v):
    """Veld waar een verschil over gaat; None: onbekend (vrije tekst)."""
    return next((n for r, n in _RVS if r.match(v)), None)


def mn(x): return str(x or '').replace('.', '').replace("'", '').replace(' ', '')


def soort_vs(v): return bool(re.search(r'strafschop|\(e\.d\.\)|eigen doelpunt', v))


def dp_vs(v):
    """Gaat dit verschil over de doelpunten? Verschillen in een vrije vorm alleen als ze een stand, doelpunt of strafschop noemen."""
    k = vs_veld(v)
    if k is not None: return k == 'doelpunten'
    return bool(re.search(r'\b\d+-\d+ (van|door|en|in de)\b|doelpunt|strafschop', v)) and 'eindstand' not in v


def min_vs(v, ev, naam, zelfde):
    """Doelpunten (index in ev) waarvan de minuut volgens dit verschil anders is; None als het geen minuutverschil is."""
    x = _RMIN1.match(v)
    if x:
        if ':' in x.group(1): return None          # 'doelpunt VVV in minuut 90: voetbal.com noemt ...' is een makerverschil
        k = [i for i, e in enumerate(ev) if mn(e.get('m')) == mn(x.group(3))]
        kn = [i for i in k if zelfde(naam(ev[i]), x.group(1))]
        return set(kn or k)
    x = _RMINL.match(v)
    if x:
        mins = {mn(t.rstrip('e')) for t in re.split(r', | en ', x.group(2))}
        return {i for i, e in enumerate(ev) if mn(e.get('m')) in mins}
    x = _RMINS.match(v)   # '1-0 en 3-1 in de 9e en 45e minuut (site: 10e en 44e)': per stand
    if x:
        st = [tuple(int(y) for y in t.split('-')) for t in re.split(r', | en ', x.group(1))]
        return {i for i, e in enumerate(ev) if tuple(e.get('s') or ()) in st}
    return None


def lijst_steun(ev, gv, gt, naam, zelfde):
    """Per doelpunt (maker, minuut, soort) uit een eigen lijst [(naam, minuut, soort)] van een bron, voor VVV (gv) en de
    tegenstander (gt). Een kant met een ander aantal doelpunten steunt niets."""
    st = {}
    for kant, wl in ((1, gv), (0, gt)):
        idx = [i for i, e in enumerate(ev) if e.get('v') == kant]
        if len(wl) != len(idx): continue
        rest = list(wl)
        for i in sorted(idx, key=lambda i: not any(g[1] and mn(g[1]) == mn(ev[i].get('m')) for g in wl)):
            e = ev[i]
            k = next((g for g in rest if g[0] and g[1] and mn(g[1]) == mn(e.get('m')) and zelfde(naam(e), g[0])), None) \
                or next((g for g in rest if g[0] and zelfde(naam(e), g[0])), None)
            if k is None: continue
            rest.remove(k)
            st[i] = (True, bool(k[1]) and mn(k[1]) == mn(e.get('m')), (k[2] or None) == {'pen': 'pen', 'ed': 'ed'}.get(e.get('f')))
    return st


def dekking(ev, gf, ga, bronnen, naam, zelfde, wp=None, wp_ander=False, vb=None):
    """Wat er bij de doelpunten nog alleen op het clubarchief rust.

    ev: scoreverloop; bronnen: alle bronnen van het duel (ook het clubarchief, dat telt niet); naam(e): naam van de maker;
    zelfde(a, b): zelfde speler; wp/vb: eigen lijst (VVV, tegenstander) van Wikipedia en voetbal.com, of None;
    wp_ander: de Wikipedia-wedstrijd staat op een andere datum.
    Geeft (redenen voor het duel, {index: redenen per doelpunt}); lege redenen: alles gedekt."""
    if len(ev) != (gf or 0) + (ga or 0): return {'scoreverloop onvolledig'}, {}
    eigen = [e for e in bronnen if not e['naam'].startswith('Clubarchief') and 'doelpunten' in (e.get('velden') or [])]
    if not eigen: return {'geen andere bron'}, {}
    soortvs = False
    for e in bronnen:
        for v in e.get('verschillen') or []:
            if not dp_vs(v): continue
            soortvs = soortvs or soort_vs(v)
            if min_vs(v, ev, naam, zelfde) is None and not e.get('beoordeling'): return {'open verschil'}, {}
    steun, afw = [], []   # per bron: {i: (maker, minuut, soort)} en de doelpunten met een andere minuut
    for e in eigen:
        mis = [min_vs(v, ev, naam, zelfde) for v in e.get('verschillen') or [] if dp_vs(v)]
        if any(x is None for x in mis): continue                       # verschil in maker, volgorde of soort: geen steun
        weg = set().union(*mis) if mis else set()
        if e['naam'].startswith('Wikipedia – ') and wp:                # eigen lijst van Wikipedia, per doelpunt
            st = lijst_steun(ev, wp[0], wp[1], naam, zelfde)
        elif e['naam'].startswith('Wikipedia – ') and wp_ander and not e.get('_minuten'):
            continue                                                   # Wikipedia op een andere datum gekoppeld
        elif e['naam'] == 'voetbal.com':
            st = {i: (a, b, False) for i, (a, b, _) in lijst_steun(ev, vb[0], vb[1], naam, zelfde).items()} if vb else {}
        else:
            ks = (e.get('_soort') or (1 if e['naam'] in SOORTBRON else 0)) > 0 and e['naam'] not in GEENSOORT
            gm = bool(e.get('_minuten') or e.get('_noemt_minuten') or e['naam'] == 'Transfermarkt')
            st = {i: (not (g.get('f') == 'ed' and e['naam'] in GEENNAAM_ED), gm, ks) for i, g in enumerate(ev)}
        steun.append({i: (a, b and i not in weg, c) for i, (a, b, c) in st.items()})
        afw.append(weg)
    per = {}
    for i, g in enumerate(ev):
        s = [x[i] for x in steun if i in x]
        r = set()
        if not any(a for a, _, _ in s): r.add('maker')
        if g.get('m') and not any(b for _, b, _ in s):
            r.add('minuut beoordeeld' if any(i in x for x in afw) else 'minuut')   # beoordeeld: een bron geeft een andere minuut
        if (g.get('f') or soortvs) and not any(c for _, _, c in s):
            r.add({'pen': 'strafschop', 'ed': 'eigen doelpunt'}.get(g.get('f'), 'soort'))
        if r: per[i] = r
    return set().union(*per.values()) if per else set(), per
