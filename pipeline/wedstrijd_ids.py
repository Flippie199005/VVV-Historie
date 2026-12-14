"""Vaste wedstrijd-ID's (chat C, besluit Dave 14-12-2026).

Regel: een wedstrijd-ID is de datum; een tweede duel op dezelfde dag krijgt `-2`, een derde `-3`.
Vroeger werd dat nummer uit de volgorde in `matches` afgeleid, op meerdere plekken. Verschoof de volgorde
(een nieuwe naam, een duel eerder in een bronbestand), dan wezen beelden en verwijzingen stil naar een
ander duel. Nu staat elk duel op een dag met meer dan één duel vast in `pipeline/wedstrijd_ids.json`
(sleutel `datum|tegenstander`, zoals in `data.json`), en `build_data.py` zet het resultaat als veld `wid`
bij elk duel in `data.json`.

Eigenschappen:
- Een bestaand ID verandert nooit: het bestand wordt alleen aangevuld (nooit gewijzigd of opgeruimd).
- Duels van dezelfde dag staan in `matches` altijd in de volgorde van hun ID. De oude afleiding uit de
  volgorde (die `site/claude/` en `build_beelden.py` nog gebruiken) geeft dus hetzelfde ID als `wid`.
- Een nieuw duel op een dag waar al een duel staat, krijgt het eerstvolgende vrije nummer en wordt
  vastgelegd. Een duel dat alleen van tegenstandersnaam veranderde (alias), neemt het ID over van de
  vastgelegde regel die op die dag geen duel meer heeft.
"""
import json
import os
import collections

REGISTER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wedstrijd_ids.json')

UITLEG = ('Vaste wedstrijd-ID\'s voor dagen met meer dan één duel (chat C, besluit Dave 14-12-2026). Sleutel: '
          '"datum|tegenstander" zoals in data.json; waarde: het ID (de datum, of datum-2, datum-3). '
          'Alleen aanvullen, nooit wijzigen: build_data.py (wedstrijd_ids.py) doet dat vanzelf bij een nieuw '
          'tweede duel op een dag. Een duel dat niet in dit bestand staat, krijgt het eerstvolgende vrije '
          'nummer van die dag. Staan duels op een dag in een andere volgorde dan hun ID, dan zet de bouw ze '
          'op volgorde van het ID.')


def lees(pad=REGISTER):
    if not os.path.exists(pad):
        return {}
    return json.load(open(pad, encoding='utf-8')).get('ids', {})


def schrijf(ids, pad=REGISTER):
    with open(pad, 'w', encoding='utf-8') as f:
        json.dump({'_uitleg': UITLEG, 'ids': dict(sorted(ids.items()))}, f, ensure_ascii=False, indent=1)
        f.write('\n')


def volgnummer(wid, datum):
    """1 voor het ID `datum`, 2 voor `datum-2`, enz."""
    if wid == datum:
        return 1
    assert wid.startswith(datum + '-') and wid[len(datum) + 1:].isdigit(), f'ongeldig wedstrijd-ID {wid} voor {datum}'
    n = int(wid[len(datum) + 1:])
    assert n >= 2, f'ongeldig wedstrijd-ID {wid}'
    return n


def ids_van(matches):
    """De wedstrijd-ID's van `matches` uit het veld `wid` van data.json. Ontbreekt dat veld (een oude data.json),
    dan de oude afleiding uit de volgorde: datum, en bij een tweede duel op een dag datum-2, enz."""
    if all('wid' in m for m in matches):
        return [m['wid'] for m in matches]
    tel = collections.Counter()
    uit = []
    for m in matches:
        tel[m['d']] += 1
        uit.append(m['d'] if tel[m['d']] == 1 else f"{m['d']}-{tel[m['d']]}")
    return uit


def zet(matches, register=None, opslaan=True, meld=print):
    """Geeft elk duel in `matches` het veld `wid` en zet duels van dezelfde dag op volgorde van hun ID
    (op de plek van die duels in de lijst; de rest blijft staan). `register` = dict `datum|tegenstander` → ID
    (standaard het bestand). Nieuwe vastleggingen gaan, als `opslaan`, aan het bestand toe. Geeft de lijst
    van nieuw vastgelegde sleutels terug."""
    eigen_bestand = register is None
    reg = lees() if eigen_bestand else dict(register)
    per_dag = collections.OrderedDict()
    for i, m in enumerate(matches):
        per_dag.setdefault(m['d'], []).append(i)
    reg_per_dag = collections.defaultdict(dict)
    for k, v in reg.items():
        reg_per_dag[k.split('|', 1)[0]][k] = v

    nieuw = []
    ids = {}
    for datum, idx in per_dag.items():
        sleutels = [f"{datum}|{matches[i]['o']}" for i in idx]
        vast = {i: reg[s] for i, s in zip(idx, sleutels) if s in reg}
        los = [(i, s) for i, s in zip(idx, sleutels) if s not in reg]
        gebruikt = list(vast.values())
        assert len(set(gebruikt)) == len(gebruikt), f'{datum}: twee duels met hetzelfde vaste ID: {gebruikt}'
        for w in gebruikt:
            volgnummer(w, datum)
        if los and (len(idx) > 1 or reg_per_dag.get(datum)):
            # vastgelegde regels van deze dag zonder duel (tegenstander hernoemd?) worden eerst hergebruikt
            aanwezig = set(sleutels)
            wees = sorted((v for k, v in reg_per_dag.get(datum, {}).items() if k not in aanwezig and v not in gebruikt),
                          key=lambda w: volgnummer(w, datum))
            for i, s in los:
                if wees:
                    w = wees.pop(0)
                    meld(f'wedstrijd-ID: {s} neemt {w} over van een vastgelegde regel zonder duel (naam gewijzigd?)')
                else:
                    n = 1
                    while (datum if n == 1 else f'{datum}-{n}') in gebruikt:
                        n += 1
                    w = datum if n == 1 else f'{datum}-{n}'
                vast[i] = w
                gebruikt.append(w)
                reg[s] = w
                nieuw.append(s)
        elif los:
            for i, s in los:
                vast[i] = datum
        ids.update(vast)
        if len(idx) > 1:
            # vastleggen voor alle duels van een dag met meer dan één duel (ook de eerste)
            for i, s in zip(idx, sleutels):
                if s not in reg:
                    reg[s] = vast[i]
                    nieuw.append(s)

    # dezelfde dag op volgorde van het ID
    nieuwe_volgorde = list(matches)
    for datum, idx in per_dag.items():
        if len(idx) < 2:
            continue
        gesorteerd = sorted(idx, key=lambda i: (volgnummer(ids[i], datum), i))
        for plek, i in zip(idx, gesorteerd):
            nieuwe_volgorde[plek] = matches[i]
    oud_ids = {id(matches[i]): w for i, w in ids.items()}
    matches[:] = nieuwe_volgorde
    for m in matches:
        m['wid'] = oud_ids[id(m)]
    assert len({m['wid'] for m in matches}) == len(matches), 'wedstrijd-ID\'s zijn niet uniek'

    if nieuw and opslaan and eigen_bestand:
        schrijf(reg)
        meld(f'wedstrijd-ID\'s vastgelegd in wedstrijd_ids.json: {len(nieuw)} ({", ".join(sorted(set(nieuw))[:4])}'
             f'{", …" if len(set(nieuw)) > 4 else ""})')
    return nieuw
