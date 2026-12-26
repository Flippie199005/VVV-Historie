"""Minutenregel (rol A; besluit Dave 26-12-2026): doelpuntminuten van een andere bron overnemen.

"Ja je mag minuut van andere bron gebruiken" en "Blessure tijd mag je wel bijv 92 zeggen natuurlijk dat is gewoon".
De regel zelf staat in dekking_doelpunten.kies_minuut (getest in test_dekking.py):

- blessuretijd: staat bij ons 45, 90, 105 of 120 en geeft een andere bron 45+x, 90+x enz., dan wordt het 90+x (een '92'
  in een duel zonder verlenging is 90+2). Bij elk doelpunt; een bron die gewoon 90 zegt, spreekt het niet tegen.
- één minuut verschil, alleen waar nu alleen het clubarchief onze minuut steunt: de minuut van de andere bron
  (Transfermarkt; anders de meeste onafhankelijke herkomsten; anders Wikipedia, voetbal.com, krant).

Dit script schrijft de keuze per doelpunt naar minuten_andere_bron.json (was, wordt, regel, bron) en past de verschillen
in wedstrijd_bronnen.json aan (een verschil dat verdwijnt gaat eruit; "site: X" krijgt de nieuwe minuut). build_data.py
past minuten_andere_bron.json toe vlak na match_fix.json, dus alle vergelijkingen en stats.json gebruiken de nieuwe minuut.
Draai daarna de gewone bouw (docs/UPDATE.md). Opnieuw draaien voegt alleen nieuwe gevallen toe; wat er al staat blijft.

Niet toegepast (staat onder niet_toegepast, met de reden): duels met een besluit van Dave over het scoreverloop
(match_fix.json, _ev_besluit), D309 (ADO Den Haag – VVV 25-10-1995), duels met doelpunten uit het beheerscherm, doelpunten
die onder een open verschil in maker, volgorde of soort vallen, en wijzigingen waarbij de volgorde van de standen of het
aantal doelpunten per helft niet meer klopt.

Gebruik: python3 minutenregel.py [--droog]
"""
import json, os, re, subprocess, sys, tempfile
import dekking_doelpunten as dk

HERE = os.path.dirname(os.path.abspath(__file__))
UIT = os.path.join(HERE, 'minuten_andere_bron.json')
WB = os.path.join(HERE, 'wedstrijd_bronnen.json')
MF = os.path.join(HERE, 'match_fix.json')
BEHEER = os.path.join(HERE, 'beheer', 'beheer_data.json')

# eerder besloten (bronnen_doelpunten_en_oefenduels.md): D309; D113, D243, D248 en D310 staan als besluit in match_fix.json
BESLOTEN = {'1995-10-25|ADO Den Haag': 'D309, besloten 25-12-2026'}
# duels met een open verschil in maker, volgorde of soort: doelpunten waarvan de minuut er los van staat (beoordeeld 26-12-2026)
OPEN_LOS = {'2004-11-26|Fortuna Sittard': {1},   # open: maker 54' volgens voetbalarchieven.nl; Bas Jacobs 21' staat er los van
            '2008-08-22|FC Eindhoven': {0}}      # open: volgorde van de drie doelpunten in de 90e; Van Kouwen 45' staat er los van

# doelpunten waarvan een bron zonder minutenlijst onze minuut steunt volgens een eerdere beoordeling
STEUNT = {('1988-05-26|FC Twente', '4-1'): 'De Telegraaf en het Algemeen Dagblad geven ook de 60e minuut (beoordeling in wedstrijd_bronnen.json)'}

UITLEG = ('Doelpuntminuten van een andere bron (besluit Dave 26-12-2026, regel in dekking_doelpunten.kies_minuut, '
          'gegenereerd door minutenregel.py, niet met de hand bewerken). Per doelpunt: datum, tegenstander, stand (thuis-uit), '
          'maker, was (minuut van het clubarchief of de eerdere bron), wordt, regel (blessuretijd of een minuut) en bron. '
          'build_data.py zet de minuut alleen om als het doelpunt met die stand nog de minuut van was heeft. '
          'niet_toegepast: gevallen die de regel zou raken maar die bewust zijn overgeslagen, met de reden.')


def _sleutel(m):
    b, x = (str(m).split('+') + ['0'])[:2]
    return (int(b), int(x or 0))


def _helft(m, verl):
    b = _sleutel(m)[0]
    return 0 if b <= 45 else 1 if b <= 90 or not verl else 2 if b <= 105 else 3


def kandidaten(dump, besluit, beheer):
    toe, niet = [], []
    for k, x in sorted(dump.items()):
        ev = x['ev']
        if x.get('duur'): continue                                   # andere speelduur dan 90 minuten
        nieuw = {}
        for i, g in enumerate(ev):
            per = set(x['per'].get(str(i)) or [])
            aca = x['ca'] and bool(per & {'minuut', 'minuut beoordeeld'})
            r = dk.kies_minuut(g['m'], x['anders'].get(str(i)) or {}, aca, x['verlenging'])
            if not r: continue
            item = {'datum': k.split('|')[0], 'tegenstander': k.split('|')[1], 'stand': '-'.join(map(str, g['s'])),
                    'maker': g['naam'] or None, 'was': g['m'], 'wordt': r[1], 'regel': r[0], 'bron': r[2]}
            item = {a: b for a, b in item.items() if b is not None}
            if (k, item['stand']) in STEUNT:
                niet.append(dict(item, reden='een andere bron steunt onze minuut: ' + STEUNT[(k, item['stand'])]))
            elif k in besluit or k in BESLOTEN:
                niet.append(dict(item, reden='scoreverloop eerder besloten (' + (BESLOTEN.get(k) or 'match_fix.json') + ')'))
            elif k in beheer:
                niet.append(dict(item, reden='doelpunten uit het beheerscherm'))
            elif 'open verschil' in x['open'] and i not in OPEN_LOS.get(k, set()):
                niet.append(dict(item, reden='open verschil in maker, volgorde of soort; ' + '; '.join(f'{b}: {v}' for b, v in x['open_vs'])))
            elif _helft(g['m'], x['verlenging']) != _helft(r[1], x['verlenging']):
                niet.append(dict(item, reden='andere helft: de ruststand zou niet meer kloppen'))
            else:
                nieuw[i] = item
        if not nieuw: continue
        mins = [nieuw[i]['wordt'] if i in nieuw else g['m'] for i, g in enumerate(ev)]
        orde = sorted(range(len(ev)), key=lambda i: sum(ev[i]['s']))
        oud_ok = all(_sleutel(ev[a]['m']) <= _sleutel(ev[b]['m']) for a, b in zip(orde, orde[1:]) if ev[a]['m'] and ev[b]['m'])
        nw_ok = all(_sleutel(mins[a]) <= _sleutel(mins[b]) for a, b in zip(orde, orde[1:]) if mins[a] and mins[b])
        if oud_ok and not nw_ok:
            niet += [dict(v, reden='volgorde van de standen klopt dan niet meer') for v in nieuw.values()]
            continue
        toe += nieuw.values()
    return toe, niet


# ---------- verschillen in wedstrijd_bronnen.json bijwerken ----------
def _e(x): return f"{x}e"


def werk_verschil(v, ch, ev=()):
    """ch: lijst (stand-tuple, maker, was, wordt) van één duel; ev: het scoreverloop vóór de wijziging. Geeft de nieuwe
    tekst, None (verschil weg) of v."""
    x = dk._RMIN1.match(v)
    if x and ':' not in x.group(1):
        c = [c for c in ch if dk.mn(c[2]) == dk.mn(x.group(3)) and c[1] and _zelfde(c[1], x.group(1))]
        if not c and sum(1 for g in ev if dk.mn(g['m']) == dk.mn(x.group(3))) == 1:   # naam anders gespeld: enige doelpunt in die minuut
            c = [c for c in ch if dk.mn(c[2]) == dk.mn(x.group(3))]
        if len(c) != 1: return v
        if dk.mn(x.group(2)) == dk.mn(c[0][3]): return None
        return f'doelpunt {x.group(1)} in minuut {x.group(2)} (site: {c[0][3]})'
    x = dk._RMINL.match(v)
    if x:
        bm = [t.rstrip('e') for t in re.split(r', | en ', x.group(1))]
        sm = [t.rstrip('e') for t in re.split(r', | en ', x.group(2))]
        if len(bm) != len(sm): return v
        sm2 = [next((c[3] for c in ch if dk.mn(c[2]) == dk.mn(s)), s) for s in sm]
        paren = [(a, s) for a, s in zip(bm, sm2) if dk.mn(a) != dk.mn(s)]
        if not paren: return None
        if sm2 == sm: return v
        lijst = lambda l: ', '.join(map(_e, l[:-1])) + (' en ' if len(l) > 1 else '') + _e(l[-1])
        return f'doelpunten in de {lijst([a for a, _ in paren])} minuut (site: {lijst([s for _, s in paren])})'
    x = dk._RMINS.match(v)
    if x:
        st = [tuple(int(y) for y in t.split('-')) for t in re.split(r', | en ', x.group(1))]
        bm = [t.rstrip('e') for t in re.split(r', | en ', x.group(2))]
        sm = [t.rstrip('e') for t in re.split(r', | en ', x.group(3))]
        if not (len(st) == len(bm) == len(sm)): return v
        sm2 = [next((c[3] for c in ch if c[0] == s), m) for s, m in zip(st, sm)]
        if sm2 == sm: return v
        if all(dk.mn(a) == dk.mn(s) for a, s in zip(bm, sm2)) and len(st) == 1: return None
        if len(st) == 1: return v.replace(f'(site: {_e(sm[0])})', f'(site: {_e(sm2[0])})')
        return v   # meer standen in één tekst: komt bij deze wijzigingen niet voor
    # vrije tekst die de minuut van het clubarchief noemt, bv. "(site: Frank van Kouwen 45', ...)"
    for c in ch:
        if c[1]:
            v = v.replace(f"{c[1]} {c[2]}'", f"{c[1]} {c[3]}'")
    return v


def _zelfde(a, b):
    a, b = a.lower().split(), b.lower().split()
    return bool(a and b and a[-1] == b[-1])


def werk_wb(wb, toe, dump=None):
    per = {}
    for t in toe: per.setdefault(f"{t['datum']}|{t['tegenstander']}", []).append(t)
    n = 0
    for k, ts in per.items():
        sl = k if k in wb else k.split('|')[0] if k.split('|')[0] in wb else None
        if not sl: continue
        ch = [(tuple(int(y) for y in t['stand'].split('-')), t.get('maker'), t['was'], t['wordt']) for t in ts]
        leeg = set()
        for e in wb[sl]:
            if not e.get('verschillen') or 'naam' not in e: continue
            oud = e['verschillen']
            nw = [y for y in (werk_verschil(v, ch, ((dump or {}).get(k) or {}).get('ev', ())) for v in oud) if y is not None]
            if nw != oud:
                n += sum(1 for a, b in zip(oud, nw) if a != b) + len(oud) - len(nw)
                if nw: e['verschillen'] = nw
                else:
                    e.pop('verschillen'); leeg.add(e['naam'])
        # beoordeling van een bron zonder verschillen meer: vervalt (alleen als de bron hier in wedstrijd_bronnen.json staat)
        wb[sl] = [e for e in wb[sl] if not ('bron' in e and 'naam' not in e and e['bron'] in leeg
                                            and not any(x.get('naam') == e['bron'] and x.get('verschillen') for x in wb[sl]))]
    return n


def main():
    droog = '--droog' in sys.argv
    with tempfile.TemporaryDirectory() as td:
        pad = os.path.join(td, 'mr.json')
        subprocess.run([sys.executable, 'build_data.py'], cwd=HERE, env=dict(os.environ, MR_DUMP=pad), check=True,
                       stdout=subprocess.DEVNULL)
        dump = json.load(open(pad, encoding='utf-8'))
    mf = json.load(open(MF, encoding='utf-8'))
    besluit = {k for k, v in mf.items() if isinstance(v, dict) and any(a.startswith('_ev_besluit') for a in v)}
    beheer = {k for k, v in json.load(open(BEHEER, encoding='utf-8')).get('wedstrijden', {}).items() if isinstance(v, dict) and 'ev' in v}
    oud = json.load(open(UIT, encoding='utf-8')) if os.path.exists(UIT) else {'doelpunten': [], 'niet_toegepast': []}
    toe, niet = kandidaten(dump, besluit, beheer)
    bekend = {(t['datum'], t['tegenstander'], t['stand']) for t in oud['doelpunten']}
    toe = [t for t in toe if (t['datum'], t['tegenstander'], t['stand']) not in bekend]
    niet_oud = {(t['datum'], t['tegenstander'], t['stand']): t for t in oud.get('niet_toegepast', [])}
    for t in niet: niet_oud[(t['datum'], t['tegenstander'], t['stand'])] = t
    print('nieuw toe te passen:', len(toe), '| niet toegepast:', len(niet_oud))
    for t in toe: print(' ', t['datum'], t['tegenstander'], t['stand'], t.get('maker'), t['was'], '->', t['wordt'], f"({t['regel']}; {t['bron']})")
    if droog: return
    raw = open(WB, encoding='utf-8').read()
    wb = json.loads(raw)
    print('verschillen in wedstrijd_bronnen.json bijgewerkt:', werk_wb(wb, toe, dump))
    open(WB, 'w', encoding='utf-8').write(json.dumps(wb, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
    s = lambda t: (t['datum'], t['tegenstander'], t['stand'])
    uit = {'_uitleg': UITLEG, 'doelpunten': sorted(oud['doelpunten'] + toe, key=s),
           'niet_toegepast': sorted((t for k, t in niet_oud.items() if k not in bekend and k not in {s(x) for x in toe}), key=s)}
    open(UIT, 'w', encoding='utf-8').write(json.dumps(uit, ensure_ascii=False, indent=1) + '\n')


if __name__ == '__main__':
    main()
