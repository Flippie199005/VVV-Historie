"""Seizoensstatus: per seizoen hoe compleet en hoe goed gecontroleerd de wedstrijddata is, en waar de
meeste winst te halen valt. Schrijft docs/SEIZOENSTATUS.md (gegenereerd, niet met de hand bewerken).

Draai na build_data.py (leest site/data.json en pipeline/amateur/wedstrijden.json).

Winstpunten (hoe hoger, hoe meer er te verbeteren valt):
  ontbrekend competitieduel (amateurtijd, volgens de eindstand)  5
  officieel duel zonder opstelling                                3 (amateurtijd 1)
  uitslag alleen uit het clubarchief                              2
  uitslag met maar één bron (geen clubarchief)                    1
  VVV-doelpunt zonder maker                                       1 (oefenduel 0,25)
  officieel duel zonder toeschouwers of scheidsrechter            0,5 per ontbrekend gegeven (alleen betaald voetbal)
'Gecontroleerd' = elk duel heeft de uitslag in minstens twee onafhankelijke bronnen buiten het clubarchief (alle Wikipedia-artikelen
samen één) en geen open verschillen.
"""
import collections, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from herkomst import herkomst

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
d = json.load(open(os.path.join(ROOT, 'site', 'data.json'), encoding='utf-8'))
am = json.load(open(os.path.join(ROOT, 'pipeline', 'amateur', 'wedstrijden.json'), encoding='utf-8'))


def seizoen(m):
    if m.get('s'): return m['s']
    y, mm = int(m['d'][:4]), int(m['d'][5:7])
    return f'{y}-{y + 1}' if mm >= 7 else f'{y - 1}-{y}'


def bronnen_uitslag(m):
    # een bron met het scoreverloop bevestigt ook de uitslag; per herkomst (alle Wikipedia-artikelen samen één, herkomst.py)
    return list(dict.fromkeys(herkomst(b['naam']) for b in m.get('bronnenlijst', []) if {'uitslag', 'doelpunten'} & set(b.get('velden', []))
            and not b['naam'].startswith('Clubarchief')))


per = collections.defaultdict(list)
for m in d['matches']:
    per[seizoen(m)].append(m)

# verwacht aantal competitieduels in de amateurtijd uit de eindstand
verwacht = {}
for s, st in (am.get('standen') or {}).items():
    if st.get('tussenstand') or st.get('berekend'): continue   # geen (volledige) eindstand: aantal duels niet bekend (23-12-2026, berekend 1-1-2027)
    for r in st.get('rows', []):
        if r[9] == 1: verwacht[s] = r[2]
alle = sorted(set(per) | set(verwacht))

rijen = []
for s in alle:
    ms = per.get(s, [])
    amateur = s < '1954-1955' or all(m.get('tp') == 'A' for m in ms) and ms
    off = [m for m in ms if m['c'] != 'V']
    comp = [m for m in ms if m['c'] == 'C']
    ontbreekt = max(0, verwacht.get(s, 0) - len(comp)) if amateur else 0
    alleen_ca = sum(1 for m in ms if 'uitslag' in (m.get('broncontrole') or {}).get('alleen_clubarchief', []) or not bronnen_uitslag(m))
    een_bron = sum(1 for m in ms if len(bronnen_uitslag(m)) == 1)
    twee = sum(1 for m in ms if len(bronnen_uitslag(m)) >= 2)
    zonder_lu = sum(1 for m in off if not m.get('lu'))
    def zm(lijst):
        g = [e for m in lijst for e in (m.get('ev') or []) if e.get('v') == 1]
        return sum(1 for e in g if 'i' not in e and not e.get('p')) + sum(max(0, m['gf'] - sum(1 for e in (m.get('ev') or []) if e.get('v') == 1)) for m in lijst)
    zonder_maker = zm(off)
    zonder_maker_v = zm([m for m in ms if m['c'] == 'V'])
    verschil = sum((m.get('broncontrole') or {}).get('verschillen', 0) for m in ms)
    extra = 0 if amateur else sum((not m.get('a')) + (not m.get('rf')) for m in off) * 0.5
    winst = 5 * ontbreekt + (1 if amateur else 3) * zonder_lu + 2 * alleen_ca + een_bron + zonder_maker + 0.25 * zonder_maker_v + extra
    gecontroleerd = bool(ms) and twee == len(ms) and not ontbreekt and not verschil
    rijen.append(dict(s=s, n=len(ms), comp=len(comp), verwacht=verwacht.get(s), ontbreekt=ontbreekt, twee=twee,
                      een_bron=een_bron, alleen_ca=alleen_ca, zonder_lu=zonder_lu, zonder_maker=zonder_maker, zonder_maker_v=zonder_maker_v,
                      verschil=verschil, winst=round(winst, 1), ok=gecontroleerd, amateur=bool(amateur)))

def tab(rs):
    out = ['| seizoen | duels | competitie (verwacht) | uitslag ≥2 bronnen | 1 bron | alleen clubarchief of geen bron | officieel zonder opstelling | doelpunt zonder maker (officieel / oefen) | verschillen | winst |',
           '|---|---|---|---|---|---|---|---|---|---|']
    for r in rs:
        c = f"{r['comp']}" + (f" ({r['verwacht']})" if r['verwacht'] and r['amateur'] else '')
        out.append(f"| {r['s']}{' ✔' if r['ok'] else ''} | {r['n']} | {c} | {r['twee']} | {r['een_bron']} | {r['alleen_ca']} | {r['zonder_lu']} | {r['zonder_maker']} / {r['zonder_maker_v']} | {r['verschil']} | {r['winst']:g} |")
    return out

ok = [r for r in rijen if r['ok']]
top = sorted([r for r in rijen if not r['ok'] and not r['amateur']], key=lambda r: -r['winst'])
top_am = sorted([r for r in rijen if not r['ok'] and r['amateur']], key=lambda r: -r['winst'])
LOPEND = max(r['s'] for r in rijen)
top = [r for r in top if r['s'] != LOPEND]   # lopend seizoen wordt wekelijks bijgewerkt
uit = ['# Seizoensstatus', '',
       '_Gegenereerd door `pipeline/build_seizoenstatus.py` – niet met de hand bewerken._', '',
       'Per seizoen hoe compleet en hoe goed gecontroleerd de wedstrijden zijn. ✔ = gecontroleerd: elk duel heeft de uitslag in minstens twee bronnen buiten het clubarchief, er ontbreken geen competitieduels en er staan geen verschillen open.', '',
       'Winstpunten: ontbrekend competitieduel 5, officieel duel zonder opstelling 3 (amateurtijd 1), uitslag alleen uit het clubarchief of zonder bron 2, uitslag met één bron 1, VVV-doelpunt zonder maker 1 (oefenduel 0,25), ontbrekende toeschouwers/scheidsrechter 0,5 (betaald voetbal).', '',
       f'## Gecontroleerd ({len(ok)})', ''] + ([', '.join(r['s'] for r in ok)] if ok else ['Nog geen.']) + ['',
       '## Werklijst betaald voetbal (gaat voor), meeste winst eerst', '', f'Het lopende seizoen ({LOPEND}) staat er niet in.', ''] + tab(top) + ['',
       '## Werklijst amateurtijd, meeste winst eerst', ''] + tab(top_am) + ['', '## Alle seizoenen', ''] + tab(rijen) + ['']
open(os.path.join(ROOT, 'docs', 'SEIZOENSTATUS.md'), 'w', encoding='utf-8').write('\n'.join(uit))
print('seizoensstatus:', len(rijen), 'seizoenen,', len(ok), 'gecontroleerd; top betaald voetbal:', ', '.join(f"{r['s']} ({r['winst']:g})" for r in top[:5]))
