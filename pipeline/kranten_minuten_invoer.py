"""Zet deel 5 van het krantenonderzoek naar doelpuntminuten (kranten_minuten_deel5.json) om naar match_fix.json
(lege doelpuntminuten, lege ruststand, een_bron_velden, een paar makers met lu) en wedstrijd_bronnen.json (de kranten per duel).

Draaien vanuit pipeline/ ná een bouw (leest site/data.json) en ná kranten_scoreverloop_invoer.py (dat schrijft het hele scoreverloop
van zijn eigen duels opnieuw); daarna opnieuw bouwen. Opnieuw draaien geeft hetzelfde resultaat.

Regels (opdracht 22-12-2026):
- alleen lege minuten vullen; een minuut met een_bron (één krant, of kranten die elkaar tegenspreken) → een_bron_velden ["doelpunten"];
  een minuut die al in de data staat blijft staan (een verschil komt in het rapport, niet in de data);
- ruststand alleen waar die leeg is;
- makers alleen anders waar minstens twee onafhankelijke kranten het zeggen zonder gelijkwaardige tegenspraak (MAKER), dan ook lu;
- uitslagen veranderen niet.
"""
import json, os, re

HIER = os.path.dirname(os.path.abspath(__file__))
BRON = os.path.join(HIER, 'kranten_minuten_deel5.json')
MF = os.path.join(HIER, 'match_fix.json')
WB = os.path.join(HIER, 'wedstrijd_bronnen.json')
DATA = os.path.join(HIER, '..', 'site', 'data.json')
MERK = 'kranten_minuten_deel5.json'

# (datum, stand thuis-uit) → velden van het doelpunt die vast worden gezet (p = tegenstander, pn = VVV-speler; None = weg)
MAKER = {
    ('1964-04-19', '0-1'): {'p': 'Verhagen'},              # DNL, AD, De Waarheid, De Tijd; alleen De Telegraaf: Schuurman
    ('1964-10-18', '1-0'): {'p': 'Paul Amara'},            # alle geraadpleegde kranten (hattrick voor rust)
    ('1967-09-17', '0-1'): {'p': 'Ben Tinus', 'm': '53'},  # DNL 53, LD 54
    ('1967-09-17', '0-2'): {'p': 'Jan Hoefs', 'm': '78'},  # DNL 78, LD 75
    ('1968-06-03', '0-1'): {'p': 'Dekker'},                # DNL, De Tijd, AD, De Telegraaf; alleen De Volkskrant: Tijm
    ('1971-04-12', '2-0'): {'pn': 'Jan Verbong', 'v': 1, 'f': None, 'p': None},   # vijf kranten; alleen DNL: eigen doelpunt Eijden
    ('1971-04-12', '4-2'): {'f': None},                    # gewoon doelpunt; alleen de 4-3 was een strafschop
}
REDEN = {
    '1964-04-19': 'Maker 0-1 Verhagen volgens De Nieuwe Limburger, AD, De Waarheid en De Tijd (alleen De Telegraaf: Schuurman).',
    '1964-10-18': 'Maker 1-0 Paul Amara volgens alle geraadpleegde kranten.',
    '1967-09-17': 'Volgorde volgens De Nieuwe Limburger en Limburgsch Dagblad: 0-1 Tinus (53), 0-2 Hoefs (78).',
    '1968-06-03': 'Maker 0-1 Dekker volgens De Nieuwe Limburger, De Tijd, AD en De Telegraaf (alleen De Volkskrant: Tijm).',
    '1971-04-12': 'Maker 2-0 Verbong volgens vijf kranten (alleen De Nieuwe Limburger: eigen doelpunt Van Eijden, gehinderd door '
                  'Verbong); 4-2 geen strafschop, alleen de 4-3.',
}
LU = {'1971-04-12': {'Jan Verbong': 1}}   # doelpunten in de opstelling (absolute aantallen)
NOTE = {   # notitie bijwerken waar die nu iets anders zegt
    '1977-01-16|NEC': 'Marijnissen scoorde ongeveer tien minuten voor rust.',
}


def main():
    bron = json.load(open(BRON, encoding='utf-8'))['wedstrijden']
    d = json.load(open(DATA, encoding='utf-8'))
    P = d['players']
    REG = dict(l.rstrip('\n').split('\t')[:2] for l in open(os.path.join(HIER, 'personen_ids.tsv'), encoding='utf-8')
               if not l.startswith('#') and '\t' in l)
    bouwnaam = lambda i: REG.get(P[i].get('id'), P[i]['n'])
    mf_raw = open(MF, encoding='utf-8').read(); mf = json.loads(mf_raw)
    wb_raw = open(WB, encoding='utf-8').read(); wb = json.loads(wb_raw)
    tel = {'twee': 0, 'een': 0, 'ht_twee': 0, 'ht_een': 0, 'anders': []}
    for x in bron:
        dt = x['datum']
        m = [m for m in d['matches'] if m['d'] == dt and m.get('tp') != 'A']
        assert len(m) == 1, dt
        m = m[0]; sleutel = f"{dt}|{m['o']}"
        # match_fix-sleutel: de datum en tegenstander van vóór een correctie in match_fix zelf
        mfk = next((k for k, v in mf.items() if isinstance(v, dict) and v.get('d') == dt and k.split('|', 1)[1] == m['o']), None) \
            or next((k for k, v in mf.items() if k.startswith(dt + '|') and isinstance(v, dict) and v.get('o') == m['o']), sleutel)
        f = mf.get(mfk, {})
        oud_ev = f.get('_minuten_ev_voor')   # scoreverloop van vóór deze invoer (zodat het script opnieuw kan draaien)
        if oud_ev is None:
            oud_ev = []
            for e in m.get('ev') or []:
                e = dict(e)
                if 'i' in e: e['pn'] = bouwnaam(e.pop('i'))
                oud_ev.append(e)
        ev = [dict(e) for e in oud_ev]
        assert len(ev) == m['gf'] + m['ga'], (sleutel, len(ev))
        per_stand = {tuple(e['s']): e for e in ev}
        een, gevuld = False, 0
        for g in x['doelpunten']:
            e = per_stand[tuple(map(int, g['stand'].split('-')))]
            for k, v in MAKER.get((dt, g['stand']), {}).items():
                if v is None: e.pop(k, None)
                else: e[k] = v
            if g['minuut'] is None: continue
            if e.get('m') and str(e['m']) != str(g['minuut']) and (dt, g['stand']) not in MAKER:
                tel['anders'].append(f"{sleutel} {g['stand']}: data {e['m']}', kranten {g['minuut']}'"); continue
            if not e.get('m'):
                e['m'] = str(g['minuut']); gevuld += 1
                tel['een' if g.get('een_bron') else 'twee'] += 1
            if g.get('een_bron') and e['m'] == str(g['minuut']): een = True
        veranderd = ev != oud_ev
        if veranderd:
            f['_minuten_ev_voor'] = oud_ev
            f['ev'] = ev
        if not m.get('ht') or f.get('_minuten_ht'):
            if x.get('ruststand'):
                f['ht'] = x['ruststand']; f['_minuten_ht'] = 1
                tel['ht_een' if x.get('een_bron') else 'ht_twee'] += 1
        if een:
            ebv = f.get('een_bron_velden', [])
            if 'doelpunten' not in ebv: f['een_bron_velden'] = ebv + ['doelpunten']
        if dt in LU:
            lu = [[bouwnaam(l[0])] + list(l[1:]) for l in m['lu']]
            for l in lu:
                while len(l) < 3: l.append(0)
            namen = [P[l[0]]['n'] for l in m['lu']]
            for naam, aantal in LU[dt].items():
                lu[namen.index(naam)][2] = aantal
            f['lu'] = [l[:2] if len(l) == 3 and l[2] == 0 else l for l in lu]
        if sleutel in NOTE: f['note'] = NOTE[sleutel]
        uitleg = f"Doelpuntminuten uit het krantenonderzoek ({MERK}): {x.get('opmerking') or ''}".strip()
        if dt in REDEN: uitleg += ' ' + REDEN[dt]
        tegen = [f"{g['stand']}: {g['maker_volgens_bronnen']}" for g in x['doelpunten'] if g.get('maker_volgens_bronnen')]
        if tegen: uitleg += ' Makers volgens de kranten: ' + '; '.join(tegen) + '.'
        if f:
            f['_minuten_bron'] = uitleg
            mf[mfk] = f
        # bronnen
        wk = next((k for k in (sleutel, dt) if k in wb), sleutel)
        andere = [e for e in wb.get(wk, []) if e.get('_bron') != MERK]
        al = {(e.get('naam'), e.get('datum')) for e in andere}
        nieuw = []
        for b in x['bronnen']:
            if (b['krant'], b.get('datum')) in al: continue
            e = {'naam': b['krant']}
            if b.get('datum'): e['datum'] = b['datum']
            mm = re.search(r'identifier=([^&]+)', b.get('link') or '')
            if mm: e['delpher'] = mm.group(1)
            elif b.get('link'): e['link'] = b['link']
            e['velden'] = ['doelpunten', 'ruststand']
            notitie = [f"p. {b['pagina']}"] if b.get('pagina') else []
            if not nieuw: notitie.append(uitleg.replace(f' ({MERK})', ''))
            if notitie: e['notitie'] = '; '.join(notitie)
            e['_bron'] = MERK
            nieuw.append(e)
        for b in m.get('bronnenlijst', []):   # Wikipedia volgt het clubarchief: verschil in makers/minuten beoordeeld
            if dt in REDEN and b['naam'].startswith('Wikipedia') and b.get('verschillen'):
                nieuw.append({'bron': b['naam'], 'beoordeling': 'Makers volgens de meerderheid van de kranten (krantenonderzoek '
                              'doelpuntminuten 22-12-2026); Wikipedia volgt het clubarchief. Waar de minuten verschillen, staat de minuut '
                              'van de kranten met de markering één bron.', '_bron': MERK})
        wb[wk] = andere + nieuw
        print(sleutel, 'minuten', gevuld, 'een_bron' if een else '', 'ht' if f.get('_minuten_ht') else '')
    open(MF, 'w', encoding='utf-8').write(json.dumps(mf, ensure_ascii=False, indent=1) + ('\n' if mf_raw.endswith('\n') else ''))
    open(WB, 'w', encoding='utf-8').write(json.dumps(wb, ensure_ascii=False, indent=1) + ('\n' if wb_raw.endswith('\n') else ''))
    print(tel)


if __name__ == '__main__':
    main()
