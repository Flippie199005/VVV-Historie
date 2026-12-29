"""Startscherm van de week: site/week.json (chat C).

Leest site/data.json en site/stats.json (draai eerst build_data.py en build_stats.py) en berekent
voor de week van de peildatum:
  jubilea        ronde jubilea in de komende 8 weken: de club, bijzondere wedstrijden, en
                 persoonlijk alleen voor de huidige selectie en de huidige trainer
  mijlpalen      wat er bij de komende wedstrijden te halen valt (duels, goals, ranglijsten, clubtellers)
  deze_week      officiële wedstrijden uit deze kalenderweek in eerdere jaren
  weetjes        een vaste lijst feiten + drie voor deze week (vaste keuze per weeknummer)
  jarigen        iedereen (spelers en clubmensen, ook oud-spelers) die deze week (ma-zo) jarig is
  jarigen_nu     dezelfde mensen, alleen gisteren, vandaag en morgen (korte lijst voor het startscherm; `dag` = label)
  club, tellers  jaren sinds de oprichting; tellers officiële profduels (volgende wedstrijd nr. N, doelpunt nr. N …)
  achterstand    duels uit het programma met een datum vóór de peildatum die nog niet in data.json staan
  uitslag_volgt  duels waarvan de aftrap voorbij is maar die nog niet in data.json staan ("uitslag volgt")

Telregels (docs/AFSPRAKEN.md): alleen officiële duels (C, B, P, E) uit het betaald voetbal.
Oefenduels, niet-meegetelde duels, duels van onbekend type en de amateurtijd tellen niet mee.

Teksten zijn platte tekst zonder HTML. Verwijzingen staan apart (`w` = wedstrijd-ID, `id` = persoon-ID,
`club` = clubnaam), zodat elke frontend zelf de links maakt.

Draaien vanuit pipeline/:  python3 build_week.py [JJJJ-MM-DD]   (zonder datum: vandaag in Venlo)
De publicatie-workflow (pages.yml) draait dit bij elke publicatie en elke ochtend en avond.
"""
import json, os, sys, collections
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo
from build_stats import OFFICIEEL, seizoen_van, wedstrijd_ids, tijdperk, uitslag, wedstrijd_naam, stand, ref
import aftrap as _aftrap
from overlijden import geldt_als_overleden

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', 'site')
OPRICHTING = date(1903, 2, 7)
VENSTER_WEKEN = 8
JARIGEN_TERUG = 1      # jarigen_nu: dagen terug (1 = gisteren erbij; 0 = alleen vandaag en morgen)
JARIGEN_VOORUIT = 1    # jarigen_nu: dagen vooruit (1 = morgen erbij)
DAGLABEL = {-2: 'eergisteren', -1: 'gisteren', 0: 'vandaag', 1: 'morgen', 2: 'overmorgen'}
DREMPEL_DUELS = [25, 50, 75, 100, 125, 150, 175, 200, 250, 300, 350, 400, 450, 500]
DREMPEL_GOALS = [10, 25, 50, 75, 100, 125, 150]
DREMPEL_TRAINER = [25, 50, 75, 100, 150, 200, 250, 300]
MAANDEN = ['januari', 'februari', 'maart', 'april', 'mei', 'juni', 'juli', 'augustus', 'september',
           'oktober', 'november', 'december']


def rond_jaar(n):
    """Jaren die als jubileum gelden: veelvouden van 10 en 25, en 65/75/85/95."""
    return n > 0 and (n % 25 == 0 or n % 10 == 0 or n in (65, 75, 85, 95))


def pd(s): return date.fromisoformat(s[:10])
def dm(d): return f'{d.day} {MAANDEN[d.month - 1]} {d.year}'
def nf(n): return f'{n:,}'.replace(',', '.')


def op_jaar(md, jaar):
    """Datum met maand-dag `md` (MM-DD) in `jaar`; 29 februari valt in een gewoon jaar op 28 februari."""
    m, d = int(md[:2]), int(md[3:5])
    try: return date(jaar, m, d)
    except ValueError: return date(jaar, 2, 28)


def feiten_tegenstander(f, d, st, M, wids, cm, sel_ids, P):
    """Weetjes over de tegenstander van de volgende wedstrijd: [{kop, tekst, w?, id?, ws?}] (officiële profduels)."""
    tegen = f['o']; items = []
    def add(kop, tekst, **v): items.append({'kop': kop, 'tekst': tekst, **{k: x for k, x in v.items() if x is not None}})
    ms = [(i, m) for i, m in cm if m['o'] == tegen]
    tab = d.get('tables', {}).get(max(d.get('tables', {}) or ['']))
    if tab:
        pos = {r[1]: r for r in tab['rows']}
        pv, po = pos.get('VVV-Venlo'), pos.get(tegen)
        if pv and po:
            a, b = int(pv[8]), int(po[8]); v = abs(a - b)
            add('Stand', f"VVV staat {pv[0]}e met {a} punten, {tegen} {po[0]}e met {b} punten ({v} punt{'' if v == 1 else 'en'} {'voorsprong' if a >= b else 'achterstand'}).")
    oefen = sum(1 for m in M if m['c'] == 'V' and m['o'] == tegen)
    if not ms:
        add('Primeur', f"Dit wordt de eerste officiële wedstrijd ooit tegen {tegen}." + (f" Wel {oefen} keer eerder in een oefenduel." if oefen else ''))
        return items
    c = collections.Counter(uitslag(m) for _, m in ms); voor = sum(m['gf'] for _, m in ms); tg = sum(m['ga'] for _, m in ms)
    add(f'{len(ms) + 1}e duel', f"Het wordt de {len(ms) + 1}e officiële ontmoeting. Tot nu toe {c['W']} keer gewonnen, {c['G']} keer gelijk en {c['V']} keer verloren ({voor}-{tg}).")
    zelfde = [m for _, m in ms if m['h'] == (1 if f.get('h') else 0)]
    if zelfde:
        z = collections.Counter(uitslag(m) for m in zelfde)
        add('In Venlo' if f.get('h') else 'Uit', f"{'Thuis tegen' if f.get('h') else 'Bij'} {tegen}: {len(zelfde)} duels, {z['W']} gewonnen, {z['G']} gelijk, {z['V']} verloren.")
    li, lm = ms[-1]
    add('Vorige keer', f"{wedstrijd_naam(lm)} {stand(lm)} op {dm(pd(lm['d']))} ({d['types'].get(lm['c'], lm['c'])}).", w=wids[li])
    add('Laatste duels', 'Uitslagen van de laatste officiële duels (oudste eerst).',
        ws=[{'w': wids[i], 'uitslag': stand(m), 'resultaat': uitslag(m)} for i, m in ms[-5:]])
    res = [uitslag(m) for _, m in ms]
    def achter(ok):
        n = 0
        for r in reversed(res):
            if not ok(r): break
            n += 1
        return n
    un, nw, k = achter(lambda r: r != 'V'), achter(lambda r: r != 'W'), achter(lambda r: r == res[-1])
    if un >= 3: add('Reeks', f"VVV is al {un} officiële duels ongeslagen tegen {tegen}.")
    elif nw >= 3: add('Reeks', f"VVV won de laatste {nw} officiële duels niet van {tegen}.")
    elif k >= 2: add('Reeks', f"De laatste {k} duels eindigden allemaal in {dict(W='winst', G='een gelijkspel', V='verlies')[res[-1]]}.")
    bi, bm = max(ms, key=lambda x: (x[1]['gf'] - x[1]['ga'], x[1]['gf']))
    wi, wm = max(ms, key=lambda x: (x[1]['ga'] - x[1]['gf'], x[1]['ga']))
    if uitslag(bm) == 'W': add('Grootste zege', f"{wedstrijd_naam(bm)} {stand(bm)} ({bm['d'][:4]}).", w=wids[bi])
    if uitslag(wm) == 'V': add('Zwaarste nederlaag', f"{wedstrijd_naam(wm)} {stand(wm)} ({wm['d'][:4]}).", w=wids[wi])
    goals = collections.Counter()
    for _, m in ms:
        for l in m.get('lu') or []:
            if len(l) > 2 and l[2]: goals[l[0]] += l[2]
    if goals:
        tp_, tg_ = max(goals.items(), key=lambda x: (x[1], -x[0]))
        if tg_ > 1: add('Topscorer', f"{P[tp_]['n']} scoorde het vaakst tegen {tegen}: {tg_} keer.", id=P[tp_]['id'])
        sel_i = {i for i, p in enumerate(P) if p['id'] in set(sel_ids)}
        cs = [(pi, g) for pi, g in goals.items() if pi in sel_i]
        if cs:
            ci, cg = max(cs, key=lambda x: (x[1], -x[0]))
            if not (tg_ > 1 and ci == tp_): add('Huidige selectie', f"{P[ci]['n']} scoorde al {cg} keer tegen {tegen}.", id=P[ci]['id'])
    fi, fm = ms[0]
    add('Eerste keer', f"{wedstrijd_naam(fm)} {stand(fm)} op {dm(pd(fm['d']))}.", w=wids[fi])
    thuis_a = [(i, m) for i, m in ms if m['h'] and m.get('a')]
    if thuis_a and f.get('h'):
        ai, am = max(thuis_a, key=lambda x: x[1]['a'])
        add('Publiek', f"Best bezocht thuisduel tegen {tegen}: {nf(am['a'])} toeschouwers ({am['d'][:4]}).", w=wids[ai])
    return items


def main():
    if len(sys.argv) > 1: peil = date.fromisoformat(sys.argv[1]); nu = datetime.combine(peil, datetime.min.time()).replace(tzinfo=ZoneInfo('Europe/Amsterdam'))
    else: nu = datetime.now(ZoneInfo('Europe/Amsterdam')); peil = nu.date()
    d = json.load(open(os.path.join(SITE, 'data.json'), encoding='utf-8'))
    st = json.load(open(os.path.join(SITE, 'stats.json'), encoding='utf-8'))
    P, M = d['players'], d['matches']
    wids = wedstrijd_ids(M)
    # alleen officiële duels uit het betaald voetbal, tot en met de peildatum
    cm = [(i, m) for i, m in enumerate(M) if m['c'] in OFFICIEEL and tijdperk(m) == 'B' and m['d'] <= peil.isoformat()]
    laatste_i, laatste = cm[-1]

    maandag = peil - timedelta(days=peil.weekday())
    zondag = maandag + timedelta(days=6)
    eind = zondag + timedelta(weeks=VENSTER_WEKEN)
    jaar, weeknr, _ = peil.isocalendar()
    week_md = {(maandag + timedelta(days=k)).strftime('%m-%d') for k in range(7)}

    def in_venster(md):
        for j in (maandag.year, maandag.year + 1):
            x = op_jaar(md, j)
            if maandag <= x <= eind: return x
        return None

    # ---------- huidige selectie en staf ----------
    sel_ids = [P[p['i']]['id'] for p in d['squad']['p']]
    sp = st['spelers']
    def betaald(pid): return (sp.get(pid) or {}).get('betaald') or {}
    pers = {p['id']: p for p in P}
    trainer = laatste.get('tr')
    trainer_rec = next((t for t in st['trainers'] if t['naam'] == trainer), None)

    # ---------- jubilea ----------
    jub = []
    def jub_add(datum, soort, jaren, tekst, **verw):
        jub.append({'d': datum.isoformat(), 'soort': soort, 'jaren': jaren, 'tekst': tekst, **verw})

    x = in_venster(OPRICHTING.strftime('%m-%d'))
    if x: jub_add(x, 'club', x.year - OPRICHTING.year, f'VVV bestaat {x.year - OPRICHTING.year} jaar (opgericht 7 februari 1903)')

    # bijzondere wedstrijden (zelfde keuze als voorheen in de frontend, nu alleen betaald voetbal)
    bijzonder = [(cm[0][0], 'eerste officiële wedstrijd in het betaald voetbal')]
    ere = next(((i, m) for i, m in cm if d['levels'].get(seizoen_van(m)) == 'Eredivisie'), None)
    if ere: bijzonder.append((ere[0], 'eerste wedstrijd ooit in de Eredivisie'))
    for s, lab in sorted(d['labels'].items()):
        if 'Bekerwinnaar' in (lab or ''):
            fin = [i for i, m in cm if seizoen_van(m) == s and m['c'] == 'B' and (m.get('rd') or '').lower() == 'finale']
            if fin: bijzonder.append((fin[0], f'bekerfinale: VVV wint de KNVB-beker ({s})'))
        if lab == 'Kampioen' or 'Promotie' in (lab or ''):
            c = [i for i, m in cm if seizoen_van(m) == s and m['c'] == 'C']
            if c: bijzonder.append((c[-1], f"laatste competitieduel van het {'kampioensseizoen' if lab == 'Kampioen' else 'promotieseizoen'} {s}"))
    for i, _ in sorted(cm, key=lambda x: (-(x[1]['gf'] - x[1]['ga']), -x[1]['gf']))[:8]:
        bijzonder.append((i, 'een van de grootste overwinningen ooit'))
    for i, _ in sorted([x for x in cm if x[1].get('a') and x[1]['h']], key=lambda x: -x[1]['a'])[:6]:
        bijzonder.append((i, 'een van de best bezochte thuiswedstrijden'))
    top = sorted((k for k in sp if betaald(k)), key=lambda k: -betaald(k)['wedstrijden'])[:10] + \
          sorted((k for k in sp if betaald(k)), key=lambda k: -betaald(k)['goals'])[:10]
    for k in dict.fromkeys(top):
        deb = betaald(k).get('debuut')
        if deb: bijzonder.append((wids.index(deb['w']), f"debuut van {sp[k]['naam']}"))
    gezien = set()
    for i, reden in bijzonder:
        m = M[i]; x = in_venster(m['d'][5:])
        if not x: continue
        j = x.year - int(m['d'][:4])
        if rond_jaar(j) and (i, reden) not in gezien:
            gezien.add((i, reden))
            jub_add(x, 'wedstrijd', j, f"{j} jaar geleden: {reden} – {wedstrijd_naam(m)} {stand(m)}", w=wids[i])

    for pid in sel_ids:
        p = pers.get(pid, {}); b = betaald(pid)
        if p.get('b'):
            x = in_venster(p['b'][5:])
            if x and (x.year - int(p['b'][:4])) % 5 == 0:
                j = x.year - int(p['b'][:4])
                jub_add(x, 'verjaardag', j, f"{p['n']} wordt {j} jaar", id=pid)
        deb = b.get('debuut')
        if deb:
            x = in_venster(deb['d'][5:])
            if x and x.year > int(deb['d'][:4]):
                j = x.year - int(deb['d'][:4])
                jub_add(x, 'debuut', j, f"{j} jaar geleden debuut voor VVV: {deb['naam']} {deb['uitslag']}", id=pid, w=deb['w'])
    if trainer:
        # begin van de huidige periode van deze trainer (aaneengesloten reeks tot nu)
        k = len(cm) - 1
        while k > 0 and cm[k - 1][1].get('tr') == trainer: k -= 1
        eerste = cm[k][1]; x = in_venster(eerste['d'][5:])
        if x and x.year > int(eerste['d'][:4]):
            j = x.year - int(eerste['d'][:4])
            jub_add(x, 'trainer', j, f"{j} jaar trainer van VVV: {trainer} (eerste duel {dm(pd(eerste['d']))})",
                    id=(trainer_rec or {}).get('id'), w=wids[cm[k][0]])
    seen = set(); jubilea = []
    for j in sorted(jub, key=lambda x: (x['d'], x['soort'])):
        if j['tekst'] in seen: continue
        seen.add(j['tekst']); jubilea.append({k: v for k, v in j.items() if v is not None})

    # ---------- mijlpalen bij de komende wedstrijden ----------
    gespeeld = {(m['d'], m['o']) for m in M}
    aftrap = _aftrap.aanvang
    # komend = nog niet afgetrapt; is de aftrap voorbij en staat het duel nog niet in data.json: "uitslag volgt"
    fx = sorted([f for f in d.get('fixtures', []) if not f.get('af') and aftrap(f) > nu and (f['d'], f['o']) not in gespeeld],
                key=lambda f: f['d'] + (f.get('t') or ''))
    uitslag_volgt = [{k: f[k] for k in ('d', 't', 'h', 'o', 'n', 'c') if f.get(k) is not None} for f in d.get('fixtures', [])
                     if not f.get('af') and aftrap(f) <= nu and (f['d'], f['o']) not in gespeeld]
    achterstand = [{'d': f['d'], 'o': f['o'], 'n': f['n']} for f in d.get('fixtures', [])
                   if not f.get('af') and f['d'] < peil.isoformat() and (f['d'], f['o']) not in gespeeld]
    def fref(k):
        f = fx[min(k, len(fx) - 1)]; return {'d': f['d'], 'n': f['n'], 'o': f['o'], **({'t': f['t']} if f.get('t') else {})}
    mp = []
    def mp_add(k, soort, label, tekst, **verw):
        mp.append({'afstand': k, 'soort': soort, 'label': label, 'tekst': tekst, 'bij': fref(int(k)) if fx else None, **verw})
    if fx:
        alle = [k for k in sp if betaald(k)]
        op_duels = sorted(alle, key=lambda k: (-betaald(k)['wedstrijden'], sp[k]['naam']))
        op_goals = sorted(alle, key=lambda k: (-betaald(k)['goals'], sp[k]['naam']))
        for pid in sel_ids:
            b = betaald(pid); n = b.get('wedstrijden', 0); g = b.get('goals', 0); naam = sp.get(pid, {}).get('naam') or pers[pid]['n']
            na = next(x for x in DREMPEL_DUELS if x > n); da = na - n
            if da <= 3:
                mp_add(da - 1, 'duels', f'{na} duels', f'{naam} kan zijn {na}e officiële duel voor VVV spelen (nu {n}).' if da == 1
                       else f'{naam} staat op {n} duels: nog {da} tot {na}.', id=pid)
            ng = next(x for x in DREMPEL_GOALS if x > g); dg = ng - g
            if g >= 5 and dg <= 2:
                mp_add(dg - 1 + .5, 'goals', f'{ng} goals', f'{naam} staat op {g} goals voor VVV: nog {dg} tot {ng}.', id=pid)
            if pid in op_duels:
                r = op_duels.index(pid)
                if 0 < r < 100:
                    up = op_duels[r - 1]; v = betaald(up)['wedstrijden'] - n + 1
                    if v <= 3: mp_add(v, 'ranglijst', 'ranglijst', f"{naam} passeert met nog {v} duel{'s' if v > 1 else ''} {sp[up]['naam']} ({betaald(up)['wedstrijden']}) op de ranglijst meeste wedstrijden (nu nr. {r + 1}).", id=pid, ander=up)
                r = op_goals.index(pid)
                if 0 < r < 60 and g > 0:
                    up = op_goals[r - 1]; v = betaald(up)['goals'] - g + 1
                    if v <= 2: mp_add(v + .2, 'ranglijst', 'ranglijst', f"{naam} passeert met nog {v} goal{'s' if v > 1 else ''} {sp[up]['naam']} ({betaald(up)['goals']}) op de topscorersranglijst (nu nr. {r + 1}).", id=pid, ander=up)
        niveau = d['levels'].get(seizoen_van(laatste))
        n_alle = len(cm); n_niv = sum(1 for _, m in cm if m['c'] == 'C' and d['levels'].get(seizoen_van(m)) == niveau)
        n_thuis = sum(1 for _, m in cm if m['h'])
        tegen = st['tegenstanders']; lk = hk = 0
        for k, f in enumerate(fx[:10]):
            a = n_alle + k + 1
            if a % 100 == 0: mp_add(k, 'club', f'{nf(a)}e duel', f"VVV speelt zijn {nf(a)}e officiële wedstrijd: {f['n']}.")
            if f.get('c') == 'C':
                lk += 1; l = n_niv + lk
                if l % 100 == 0: mp_add(k, 'club', f'{nf(l)}e in {niveau}', f"{nf(l)}e competitieduel in de {niveau}: {f['n']}.")
            if f.get('h'):
                hk += 1; h = n_thuis + hk
                if h % 100 == 0: mp_add(k, 'club', f'{nf(h)}e thuisduel', f"{nf(h)}e officiële thuiswedstrijd: {f['n']}.")
            o = (tegen.get(f['o']) or {}).get('betaald')
            nth = (o['wedstrijden'] if o else 0) + sum(1 for x in fx[:k] if x['o'] == f['o']) + 1
            if nth % 25 == 0 or (nth >= 10 and nth % 10 == 0):
                mp_add(k, 'ontmoeting', f'{nth}e ontmoeting', f"De {nth}e ontmoeting met {f['o']}: {f['n']}" +
                       (f" (tot nu {o['W']} gewonnen, {o['G']} gelijk, {o['V']} verloren)." if o else '.'), club=f['o'])
        tot_gf = sum(m['gf'] for _, m in cm); tot_w = sum(1 for _, m in cm if uitslag(m) == 'W')
        recent = [m for _, m in cm[-38:]]
        gpm = sum(m['gf'] for m in recent) / len(recent); wpm = sum(1 for m in recent if uitslag(m) == 'W') / len(recent)
        ng = (tot_gf // 100 + 1) * 100; dg = ng - tot_gf
        if dg <= 25:
            k = min(len(fx) - 1, max(0, -(-dg // max(gpm, .1)) - 1))
            mp_add(k, 'club', f'goal {nf(ng)}', f"Nog {dg} doelpunten tot VVV-doelpunt nummer {nf(ng)}. Met {str(round(gpm, 1)).replace('.', ',')} per duel valt dat rond {fref(int(k))['n']}.")
        nw = (tot_w // 50 + 1) * 50; dw = nw - tot_w
        if dw <= 10:
            k = min(len(fx) - 1, max(0, -(-dw // max(wpm, .1)) - 1))
            mp_add(k, 'club', f'zege {nf(nw)}', f'Nog {dw} zeges tot overwinning nummer {nf(nw)}.')
        if trainer_rec:
            n = trainer_rec['wedstrijden']; t = next((x for x in DREMPEL_TRAINER if x > n), None)
            if t and t - n <= 3:
                mp_add(t - n - 1, 'trainer', f'trainer {t}', f'Trainer {trainer} staat op {n} officiële duels: nog {t - n} tot {t}.', id=trainer_rec.get('id'))
    mijlpalen = [{k: v for k, v in x.items() if v is not None} for x in sorted(mp, key=lambda x: x['afstand'])]
    for x in mijlpalen: x['afstand'] = int(x['afstand'])

    # ---------- deze week in de geschiedenis ----------
    wk = [(i, m, jaar - int(m['d'][:4])) for i, m in cm if m['d'][5:] in week_md and int(m['d'][:4]) < jaar]
    wk.sort(key=lambda x: (-rond_jaar(x[2]), -(x[1]['gf'] - x[1]['ga']), x[1]['d']))
    deze_week = [ref(m, wids[i]) | {'jaren': j, **({'rond': True} if rond_jaar(j) else {})} for i, m, j in wk[:15]]

    # ---------- weetjes ----------
    W = []
    def wtj(kop, tekst, **verw): W.append({'kop': kop, 'tekst': tekst, **verw})
    ms = [m for _, m in cm]; wi = {id(m): wids[i] for i, m in cm}
    big = max(cm, key=lambda x: (x[1]['gf'] - x[1]['ga'], x[1]['gf']))[1]
    wtj(f"{big['gf']}-{big['ga']}", f"De grootste overwinning ooit: {wedstrijd_naam(big)} {stand(big)} op {dm(pd(big['d']))}.", w=wi[id(big)])
    bad = max(cm, key=lambda x: (x[1]['ga'] - x[1]['gf'], x[1]['ga']))[1]
    wtj(f"{bad['gf']}-{bad['ga']}", f"De zwaarste nederlaag: {wedstrijd_naam(bad)} {stand(bad)} op {dm(pd(bad['d']))}.", w=wi[id(bad)])
    alle = [k for k in sp if betaald(k)]
    ts = max(alle, key=lambda k: betaald(k)['goals'])
    wtj(f"{betaald(ts)['goals']} goals", f"{sp[ts]['naam']} is topscorer aller tijden in officiële wedstrijden.", id=ts)
    ma = max(alle, key=lambda k: betaald(k)['wedstrijden'])
    wtj(f"{betaald(ma)['wedstrijden']} duels", f"Niemand speelde vaker voor VVV dan {sp[ma]['naam']}.", id=ma)
    att = max((m for m in ms if m.get('a') and m['h']), key=lambda m: m['a'])
    wtj(nf(att['a']), f"toeschouwers bij {wedstrijd_naam(att)} ({att['d'][:4]}): het hoogste aantal bij een thuiswedstrijd.", w=wi[id(att)])
    fo = max(st['tegenstanders'].items(), key=lambda x: (x[1].get('betaald') or {}).get('wedstrijden', 0))
    b = fo[1]['betaald']; wtj(f"{b['wedstrijden']}×", f"Vaakste tegenstander: {fo[0]} ({b['W']} gewonnen, {b['G']} gelijk, {b['V']} verloren).", club=fo[0])
    rec = st.get('records', {})
    if rec.get('jongste_debutanten'):
        y = rec['jongste_debutanten'][0]; l = y['leeftijd']
        wtj(f"{l['jaren']} jaar", f"{y['naam']} is de jongste debutant: {l['jaren']} jaar en {l['dagen']} dagen.", id=y['id'], w=y['wedstrijd']['w'])
    if rec.get('oudste_spelers'):
        o = rec['oudste_spelers'][0]; l = o['leeftijd']
        wtj(f"{l['jaren']} jaar", f"{o['naam']} is de oudste speler in een officieel duel: {l['jaren']} jaar en {l['dagen']} dagen.", id=o['id'], w=o['wedstrijd']['w'])
    if rec.get('jongste_doelpuntenmakers'):
        g = rec['jongste_doelpuntenmakers'][0]; l = g['leeftijd']
        wtj(f"{l['jaren']} jaar", f"{g['naam']} is de jongste doelpuntenmaker: {l['jaren']} jaar en {l['dagen']} dagen.", id=g['id'], w=g['wedstrijd']['w'])
    def reeks(ok):
        best = (0, None, None); cur = 0; a = None
        for m in ms:
            if ok(m):
                if not cur: a = m
                cur += 1
                if cur > best[0]: best = (cur, a, m)
            else: cur = 0
        return best
    n, a, z = reeks(lambda m: uitslag(m) != 'V')
    wtj(f'{n} duels', f"De langste reeks zonder nederlaag, van {dm(pd(a['d']))} tot {dm(pd(z['d']))}.", w=wi[id(a)])
    n, a, z = reeks(lambda m: uitslag(m) == 'W')
    wtj(f'{n} zeges', f"Zoveel officiële wedstrijden op rij gewonnen, vanaf {dm(pd(a['d']))}.", w=wi[id(a)])
    per_s = collections.defaultdict(list)
    for m in ms: per_s[seizoen_van(m)].append(m)
    bs = max(per_s, key=lambda s: sum(m['gf'] for m in per_s[s]))
    wtj(f"{sum(m['gf'] for m in per_s[bs])} goals", f"In seizoen {bs} scoorde VVV het vaakst.", seizoen=bs)
    veel = [(i, m, l) for i, m in cm for l in m.get('lu', []) if len(l) > 2 and l[2] >= 4]
    if veel:
        i, m, l = max(veel, key=lambda x: (x[2][2], x[1]['d']))
        wtj(f'{l[2]} goals', f"{P[l[0]]['n']} in één wedstrijd: {wedstrijd_naam(m)} {stand(m)} ({m['d'][:4]}).", id=P[l[0]]['id'], w=wids[i])
    fr = [(i, m) for i, m in enumerate(M) if m['c'] == 'V' and m.get('gf') is not None]
    if fr:
        i, m = max(fr, key=lambda x: (x[1]['gf'] - x[1]['ga'], x[1]['gf']))
        wtj(f"{m['gf']}-{m['ga']}", f"De grootste zege in een oefenduel: {wedstrijd_naam(m)} {stand(m)} ({m['d'][:4]}). In totaal staan er {nf(len(fr))} oefenwedstrijden in de database.", w=wids[i])
    wtj(str(len(st['trainers'])), 'trainers stonden in officiële wedstrijden in het betaald voetbal langs de lijn bij VVV.')
    wtj(str(len(alle)), 'spelers kwamen minstens één keer in actie in een officieel duel in het betaald voetbal.')
    gem = [(s, sum(m['a'] for m in L if m['c'] == 'C' and m['h'] and m.get('a')) / max(1, sum(1 for m in L if m['c'] == 'C' and m['h'] and m.get('a'))))
           for s, L in per_s.items() if sum(1 for m in L if m['c'] == 'C' and m['h'] and m.get('a')) > 5]
    if gem:
        s, a = max(gem, key=lambda x: x[1])
        wtj(nf(round(a)), f'gemiddeld publiek bij thuiswedstrijden in {s}, het best bezochte seizoen.', seizoen=s)
    pool = list(range(len(W))); keuze = []; seed = jaar * 100 + weeknr
    for _ in range(min(3, len(pool))):
        seed = seed * 16807 % 2147483647; keuze.append(pool.pop(seed % len(pool)))

    # ---------- volgende wedstrijd ----------
    volgende = None
    if fx:
        f = fx[0]; o = (st['tegenstanders'].get(f['o']) or {}).get('betaald')
        volgende = {k: f[k] for k in ('d', 't', 'h', 'o', 'n', 'c', 'note') if f.get(k) is not None}
        if o: volgende['eerdere'] = {k: o[k] for k in ('wedstrijden', 'W', 'G', 'V', 'voor', 'tegen')}
        else: volgende['eerdere'] = {'wedstrijden': 0}
        volgende['dagen'] = (date.fromisoformat(f['d']) - peil).days
        volgende['feiten'] = feiten_tegenstander(f, d, st, M, wids, cm, sel_ids, P)

    # ---------- jarig deze week: iedereen (spelers en clubmensen), ook oud-spelers (besluit Dave 10-12-2026) ----------
    sel_set = set(sel_ids)
    staf_rol = {'T': 'trainer', 'Z': 'voorzitter', 'B': 'bestuur'}

    def jarigen_van(dagen):
        """Iedereen die op een van `dagen` jarig is: [{id, naam, d, jaren, rol, ...}], per dag gesorteerd op aantal duels."""
        uit = []
        for p in list(P) + list(d.get('staff', [])):
            b = p.get('b') or ''
            if len(b) != 10 or not p.get('id'): continue
            for dag in dagen:
                if op_jaar(b[5:], dag.year) == dag and dag.year > int(b[:4]):
                    x = {'id': p['id'], 'naam': p['n'], 'd': dag.isoformat(), 'jaren': dag.year - int(b[:4]),
                         'rol': staf_rol.get(p.get('f'), 'speler') if 'f' in p else 'speler'}
                    if geldt_als_overleden(p, dag): x['overleden'] = True   # dd, dj of 110+ zonder sterfdatum (overlijden.py)
                    if p['id'] in sel_set: x['huidige_selectie'] = True
                    if x['rol'] == 'speler' and betaald(p['id']).get('wedstrijden'): x['wedstrijden'] = betaald(p['id'])['wedstrijden']
                    uit.append(x)
        uit = list({(x['id'], x['d']): x for x in uit}.values())
        uit.sort(key=lambda x: (x['d'], -x.get('wedstrijden', 0), x['naam']))
        return uit

    jarigen = jarigen_van([maandag + timedelta(days=k) for k in range(7)])
    # korte lijst voor het startscherm: gisteren, vandaag en morgen (JARIGEN_TERUG/JARIGEN_VOORUIT), met `dag` als label
    jarigen_nu = jarigen_van([peil + timedelta(days=k) for k in range(-JARIGEN_TERUG, JARIGEN_VOORUIT + 1)])
    for x in jarigen_nu:
        x['dag'] = DAGLABEL.get((date.fromisoformat(x['d']) - peil).days, x['d'])

    # ---------- club: jaren sinds de oprichting en tellers (officiële profduels) ----------
    opr = pd((d.get('oprichting') or {}).get('datum') or OPRICHTING.isoformat())
    jaren_opr = peil.year - opr.year - ((peil.month, peil.day) < (opr.month, opr.day))
    gf_tot = sum(m['gf'] for _, m in cm); w_tot = sum(1 for _, m in cm if uitslag(m) == 'W')
    niveau_nu = d['levels'].get(seizoen_van(laatste))
    tellers = {'officiele_duels': len(cm), 'volgende_officiele_wedstrijd': len(cm) + 1,
               'competitieduels_niveau': sum(1 for _, m in cm if m['c'] == 'C' and d['levels'].get(seizoen_van(m)) == niveau_nu),
               'niveau': niveau_nu, 'thuisduels': sum(1 for _, m in cm if m['h']),
               'doelpunten': gf_tot, 'volgend_rond_doelpunt': (gf_tot // 100 + 1) * 100, 'doelpunten_nog': (gf_tot // 100 + 1) * 100 - gf_tot,
               'overwinningen': w_tot, 'volgende_ronde_overwinning': (w_tot // 50 + 1) * 50, 'overwinningen_nog': (w_tot // 50 + 1) * 50 - w_tot}
    tellers['volgend_competitieduel_niveau'] = tellers['competitieduels_niveau'] + 1

    out = {'fmt': 1, 'peildatum': peil.isoformat(), 'gebouwd_met': d['generated'],
           'club': {'oprichting': opr.isoformat(), 'jaren_sinds_oprichting': jaren_opr}, 'tellers': tellers, 'jarigen': jarigen, 'jarigen_nu': jarigen_nu,
           'uitleg': 'Startscherm van de week. Alleen officiële duels uit het betaald voetbal. Persoonlijke jubilea '
                     'alleen voor de huidige selectie en de huidige trainer. Teksten zonder HTML; links via w, id, club, seizoen.',
           'week': {'jaar': jaar, 'nr': weeknr, 'van': maandag.isoformat(), 'tot': zondag.isoformat(), 'venster_tot': eind.isoformat()},
           'laatste_wedstrijd': ref(laatste, wids[laatste_i]),
           'volgende_wedstrijd': volgende, 'jubilea': jubilea, 'mijlpalen': mijlpalen,
           'deze_week': deze_week, 'weetjes': W, 'weetjes_week': keuze, 'achterstand': achterstand,
           'uitslag_volgt': uitslag_volgt}
    import publicatie; out = publicatie.publiceer(out, 'week.json')   # interne opmerkingen eruit (besluit Dave 29-12-2026)
    json.dump(out, open(os.path.join(SITE, 'week.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f"week {jaar}-{weeknr} (peil {peil}): {len(jubilea)} jubilea, {len(mijlpalen)} mijlpalen, "
          f"{len(deze_week)} duels deze week, {len(W)} weetjes, {len(jarigen)} jarigen ({len(jarigen_nu)} nu); achterstand {len(achterstand)}")


if __name__ == '__main__':
    main()
