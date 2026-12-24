#!/usr/bin/env python3
"""Overzicht van de profielfoto's uit de oude historiesite → docs/PROFIELFOTOS.md (rol E, beeldbank).

Besluit Dave 24-12-2026: minder profielfoto's van de oude historiesite (`aanlevering: clubarchief (oude historiesite)`).
Per persoon met zo'n portret:
  - vervangen: het hoofdbeeld is nu een ander los portret (Gemeentearchief, 1954-bladen, Delpher, VI, privécollectie);
  - offline:   het historiesite-portret heeft `status: offline` (persoon had geen ander beeld) → zoeklijst;
  - groepsfoto: de persoon staat ook op een groeps-, elftal- of wedstrijdfoto; het historiesite-portret blijft online
    tot er een uitsnede is (alleen als bijschrift of bron de persoon bij positie aanwijst);
  - overig:    alleen historiesite-portretten, of een ander beeld dat geen bruikbaar portret is.
Alleen lezen uit pipeline/beelden/catalogus.json en site/data.json; geen netwerk.

    python3 pipeline/beelden/profielfotos_lijst.py
"""
import collections, json, os, sys

HIER = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HIER, '..', '..')
HIST = 'clubarchief (oude historiesite)'
sys.path.insert(0, os.path.join(ROOT, 'pipeline'))
from build_stats import seizoen_van  # noqa: E402


# Waarom een persoon met een positie op een groepsfoto (nog) geen uitsnede heeft (ronde 24-12-2026, zelf bekeken).
GEEN_UITSNEDE = {
    'arie-de-oude': 'b1838: krantenfoto te wazig',
    'hans-gobbels': 'b1838: krantenfoto te wazig',
    'guido-kopp': 'b0057: zittende rij heeft 7 personen en 6 namen; b0058: middelste rij 12 gezichten, 11 namen',
    'harrie-winkelmolen': 'b0058: middelste rij 12 gezichten, 11 namen',
    'wim-jacobs': 'b0058: middelste rij 12 gezichten, 11 namen',
    'harrie-schreurs': 'b0074: gezicht te klein (± 40 px); b2122: rijen op de tribune niet eenduidig',
    'klaus-zedler': 'b0074: gezicht te klein (± 40 px)',
    'jochen-vieten': 'b2122: rijen niet eenduidig; b0549/b0771: gezicht te klein',
    'kurt-rettkowski': 'b2122: rijen niet eenduidig; b0549/b0771: gezicht te klein',
    'lorenz-hilkes': 'b2122: rijen niet eenduidig',
    'peter-franken': 'b2122: rijen niet eenduidig',
    'rob-monnee': 'b2122: rijen niet eenduidig; b0549: gezicht te klein',
    'mat-teeuwen': 'b0066 en b2104 tonen op de aangewezen plek twee verschillende mensen',
    'jan-van-dijk': 'koppeling twijfelachtig (masseur jaren 70 op een ID met seizoenen 2008-11); b0979 te klein',
}


def main():
    cat = json.load(open(os.path.join(HIER, 'catalogus.json'), encoding='utf-8'))['beelden']
    d = json.load(open(os.path.join(ROOT, 'site', 'data.json'), encoding='utf-8'))
    naam, seiz, rol = {}, collections.defaultdict(set), collections.defaultdict(set)
    for i, p in enumerate(d['players']): naam[p['id']] = p['n']
    for sz, rij in d['squads']['s'].items():
        for r in rij: seiz[d['players'][r['i']]['id']].add(sz); rol[d['players'][r['i']]['id']].add('speler')
    for m in d['matches']:
        for i in m.get('lu') or []:
            i = i[0] if isinstance(i, list) else i
            if isinstance(i, int): rol[d['players'][i]['id']].add('speler'); seiz[d['players'][i]['id']].add(seizoen_van(m))
    for s in d['staff']:
        naam.setdefault(s['id'], s['n']); rol[s['id']].add('staf')
        ss = s.get('s') or []
        if isinstance(ss, str): ss = json.loads(ss.replace("'", '"'))
        seiz[s['id']].update(ss)

    def pers(b): return [k for k in b.get('koppelingen', []) if k.get('type') == 'persoon']
    gepubliceerd = [b for b in cat if not b.get('status')]
    per = collections.defaultdict(list)
    for b in gepubliceerd:
        for k in pers(b): per[k['id']].append(b)
    hoofd = {k['id']: b for b in gepubliceerd for k in pers(b) if k.get('hoofd')}
    hist = collections.defaultdict(list)
    for b in cat:
        if b.get('aanlevering') == HIST and b.get('status') in (None, 'offline'):
            for k in pers(b): hist[k['id']].append(b)

    def sz_txt(pid):
        s = sorted(seiz.get(pid, ()))
        if not s: return ''
        jaren = [int(x[:4]) for x in s]; blokken = []; a = b = jaren[0]
        for j in jaren[1:]:
            if j == b + 1: b = j
            else: blokken.append((a, b)); a = b = j
        blokken.append((a, b))
        return ', '.join(f'{a}-{str(a + 1)[2:]}' if a == b else f'{a}-{str(a + 1)[2:]} t/m {b}-{str(b + 1)[2:]}' for a, b in blokken)

    vervangen, offline, groep, overig = [], [], [], []
    for pid in sorted(hist, key=lambda x: naam.get(x, x)):
        hb = hist[pid]
        if all(b.get('status') == 'offline' for b in hb):
            offline.append(pid); continue
        h = hoofd.get(pid)
        if h and h.get('aanlevering') != HIST:
            vervangen.append((pid, h)); continue
        anders = [b for b in per[pid] if b.get('aanlevering') != HIST]
        if any(b.get('soort') != 'portret' or len(pers(b)) > 1 for b in anders): groep.append((pid, anders))
        else: overig.append((pid, anders))

    R = []
    w = R.append
    w('# Profielfoto\'s uit de oude historiesite')
    w('')
    w('Gegenereerd door `pipeline/beelden/profielfotos_lijst.py` (rol E) uit `pipeline/beelden/catalogus.json` en `site/data.json`;')
    w('niet met de hand bewerken. Besluit Dave 24-12-2026: minder profielfoto\'s van de oude historiesite; personen zonder ander')
    w('beeld gaan voorlopig offline (`status: offline`, zie `docs/BEELDEN.md`) en krijgen een zoeklijst; wie ook op een groeps- of')
    w('wedstrijdfoto staat, krijgt waar mogelijk een uitsnede (alleen als bijschrift of bron hem bij positie aanwijst).')
    w('')
    w(f'**Totalen.** Personen met een historiesite-portret: {len(hist)}. Vervangen door een ander portret: {len(vervangen)}. '
      f'Offline (zoeklijst): {len(offline)}. Ook op een groeps-/wedstrijdfoto (historiesite-portret blijft voorlopig online): '
      f'{len(groep)}. Overig (historiesite-portret blijft online): {len(overig)}.')
    w('')
    w(f'## 1. Vervangen ({len(vervangen)})')
    w('')
    w('Het hoofdbeeld is nu een ander los portret; het historiesite-portret blijft als extra beeld staan.')
    w('')
    w('| Persoon | Nieuw hoofdbeeld | Bron |')
    w('|---|---|---|')
    for pid, h in vervangen: w(f"| {naam.get(pid, pid)} | `{h['id']}` | {h.get('bron', '')} |")
    w('')
    w(f'## 2. Zoeklijst: offline, geen ander beeld ({len(offline)})')
    w('')
    w('Gezocht: een portret (spelersfoto, persfoto, programmablad, krant) van deze personen, liefst uit hun VVV-tijd.')
    w('')
    w('| Persoon | Rol | Seizoenen bij VVV | Beeld (offline) |')
    w('|---|---|---|---|')
    for pid in offline:
        w(f"| {naam.get(pid, pid)} | {', '.join(sorted(rol.get(pid, ()))) or '?'} | {sz_txt(pid)} | {', '.join('`' + b['id'] + '`' for b in hist[pid])} |")
    w('')
    w(f'## 3. Ook op een groeps- of wedstrijdfoto ({len(groep)})')
    w('')
    w('Historiesite-portret blijft voorlopig online. Uitsnede alleen waar bijschrift of bron de persoon bij positie aanwijst')
    w('en het gezicht herkenbaar is (liefst ≥ 150 px). *Positie* = er is een koppeling met `positie` (kandidaat voor een uitsnede).')
    w('')
    w('| Persoon | Seizoenen bij VVV | Andere beelden | Met positie | Waarom geen uitsnede |')
    w('|---|---|---|---|---|')
    for pid, anders in groep:
        pos = [b['id'] for b in anders for k in pers(b) if k['id'] == pid and k.get('positie')]
        w(f"| {naam.get(pid, pid)} | {sz_txt(pid)} | {', '.join('`' + b['id'] + '`' for b in anders[:8])}{' …' if len(anders) > 8 else ''} | {', '.join('`' + x + '`' for x in pos)} | {GEEN_UITSNEDE.get(pid, '')} |")
    w('')
    w(f'## 4. Overig ({len(overig)})')
    w('')
    w('Alleen historiesite-portretten of een ander portret dat niet als profielfoto geschikt is (bijv. een huwelijks- of')
    w('huldigingsfoto, interview, twee personen); het historiesite-portret blijft online.')
    w('')
    w('| Persoon | Seizoenen bij VVV | Andere beelden |')
    w('|---|---|---|')
    for pid, anders in overig:
        w(f"| {naam.get(pid, pid)} | {sz_txt(pid)} | {', '.join('`' + b['id'] + '`' for b in anders) or '–'} |")
    w('')
    uit = os.path.join(ROOT, 'docs', 'PROFIELFOTOS.md')
    open(uit, 'w', encoding='utf-8').write('\n'.join(R))
    print(f'{uit}: vervangen {len(vervangen)}, offline {len(offline)}, groepsfoto {len(groep)}, overig {len(overig)}')


if __name__ == '__main__':
    main()
