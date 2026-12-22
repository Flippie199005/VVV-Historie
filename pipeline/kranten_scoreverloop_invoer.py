"""Zet het krantenonderzoek naar het scoreverloop 1955-1993 (kranten_scoreverloop_1955_1993.json) om naar
match_fix.json (ev, ht, een_bron_velden, zo nodig lu) en wedstrijd_bronnen.json (de kranten per duel).

Eenmalig of opnieuw te draaien (idempotent): een eerder door dit script gezet item wordt overschreven.
Draaien vanuit pipeline/ ná een bouw (leest site/data.json voor de opstellingen en de bronnenlijst):
    python3 kranten_scoreverloop_invoer.py && python3 build_data.py ...

Telregels (opdracht 22-12-2026):
- minuten die maar in één bron staan, of een duel met een_bron: true → een_bron_velden ["doelpunten"];
- een andere doelpuntenmaker dan het clubarchief alleen als minstens twee onafhankelijke bronnen hem geven; anders blijft
  de maker van het clubarchief staan (HOUDEN);
- verandert een maker, dan gaan de doelpunten in de opstelling (lu) mee (LU);
- uitslagen worden niet gewijzigd; ruststand alleen waar die leeg is.
"""
import json, os, re, unicodedata

HIER = os.path.dirname(os.path.abspath(__file__))
BRON = os.path.join(HIER, 'kranten_scoreverloop_1955_1993.json')
MF = os.path.join(HIER, 'match_fix.json')
WB = os.path.join(HIER, 'wedstrijd_bronnen.json')
DATA = os.path.join(HIER, '..', 'site', 'data.json')
MERK = 'kranten_scoreverloop_1955_1993.json'

# datum in het clubarchief wijkt af van de kranten: match_fix (sleutel met de datum van het clubarchief) zet de goede datum
# (besluit Dave 22-12-2026: AGOVV – VVV op tweede Pinksterdag 26-5-1969). wedstrijd_bronnen gebruikt de goede datum.
DATUM = {'1969-05-26': '1969-05-27'}
DATUM_BRON = {'1969-05-26': 'Gespeeld op maandag 26-5-1969 (tweede Pinksterdag) volgens de kranten (aankondiging Alg. Dagblad 24-5-1969; verslagen van 27-5-1969: '
              '"gistermiddag"), Wikipedia (Tweede divisie 1968/69) en voetbalarchieven.nl; het clubarchief '
              'had 27-5-1969. Besluit Dave 22-12-2026.'}

# (datum, stand) → maker volgens het clubarchief blijft staan, met de reden (maker, soort, reden). Nu leeg: bij elk verschil
# geven minstens twee onafhankelijke kranten én voetbalarchieven.nl de andere maker (zie voetbalarchieven_afwijkingen.txt
# vóór 22-12-2026); het clubarchief wordt alleen door Wikipedia gesteund.
HOUDEN = {}
# (datum, stand) → maker op besluit van Dave, anders dan in de aanlevering (maker, soort, reden)
KEUZE = {
    ('1970-08-16', '1-1'): ('Jan Verbong', 'gewoon', 'Verbong volgens Limburgsch Dagblad, Telegraaf, Vrije Volk, Handelsblad, De Waarheid en '
                            'Leeuwarder Courant; De nieuwe Limburger, Rotterdamsch Parool en Het Parool noemden Burhenne (besluit Dave 22-12-2026)'),
}
# duels waarvan een maker verandert (twee of meer bronnen): (oude maker, nieuwe maker) in de opstelling
LU = {   # doelpunten in de opstelling (absolute aantallen, zodat het script opnieuw kan draaien)
    '1955-09-18': {'Hay Lamberts': 0, 'Coy Koopal': 2},
    '1968-03-03': {'Frans Derix': 1},          # was eigen doelpunt Arnthof; Derix volgens drie kranten
    '1969-10-05': {'Wiel Rouleaux': 0, 'Peter Thonen': 1},
    '1970-08-23': {'Huub Schuurs': 0, 'Don Burhenne': 1},
    '1969-05-26': {'Frans Derix': 0, 'Tiny van Elst': 0, 'Piet Kooiman': 1, 'Wim Weijs': 1},
    '1970-03-15': {'Jac Weeres': 0},            # eigen doelpunt Brouwers
    '1974-02-10': {'Mikan Jovanovic': 1, 'Joop de Klerk': 1},
    '1975-04-06': {'Joop de Klerk': 2},         # 5-0 eigen doelpunt De Keizer
    '1978-03-04': {'Albert van der Weide': 0},  # 1-1 eigen doelpunt Stevens
    # opstelling volgde een andere bron dan het scoreverloop; makers uit de kranten aanhouden (besluit Dave 22-12-2026)
    '1957-01-13': {'Leo Snijders': 0, 'Hans Sleven': 1},
    '1957-05-19': {'Hans Sleven': 0, 'Pierre Janse': 1},
    # Sparta 16-8-1970 niet: zes kranten noemen Verbong als maker van de 1-1, drie Burhenne
}


def _asc(s):
    return unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()


def main():
    bron = json.load(open(BRON, encoding='utf-8'))['wedstrijden']
    d = json.load(open(DATA, encoding='utf-8'))
    P = d['players']
    # match_fix verwijst naar personen met de naam waaronder de bouw ze kent (personen_ids.tsv), niet met de getoonde naam
    REG = dict(l.rstrip('\n').split('\t')[:2] for l in open(os.path.join(HIER, 'personen_ids.tsv'), encoding='utf-8') if not l.startswith('#') and '\t' in l)
    bouwnaam = lambda i: REG.get(P[i].get('id'), P[i]['n'])
    mf_raw = open(MF, encoding='utf-8').read(); mf = json.loads(mf_raw)
    wb_raw = open(WB, encoding='utf-8').read(); wb = json.loads(wb_raw)
    verslag = []
    for x in bron:
        dt = x['datum']; dt_arch = DATUM.get(dt, dt)
        m = [m for m in d['matches'] if m['d'] in (dt, dt_arch) and m.get('tp') != 'A']
        assert len(m) == 1, dt
        m = m[0]; sleutel = f"{dt}|{m['o']}"; mf_sleutel = f"{dt_arch}|{m['o']}"
        # match_fix werkt op de tegenstander van vóór een correctie in match_fix zelf (bijv. AEK Athene → Geldrop)
        mfk = next((k for k, v in mf.items() if k.startswith(dt_arch + '|') and isinstance(v, dict) and v.get('o') == m['o']), mf_sleutel)
        if mfk != mf_sleutel and mf.get(mf_sleutel, {}).get('_scoreverloop_bron') == MERK: mf.pop(mf_sleutel)
        namen = [P[l[0]]['n'] for l in m.get('lu', [])]
        _idx = {P[l[0]]['n']: l[0] for l in m.get('lu', [])}

        def vvv_naam(sp):
            c = [n for n in namen if n == sp] or [n for n in namen if _asc(n.split()[-1]) == _asc(sp.split()[-1])]
            if len(c) == 1: return bouwnaam(_idx[c[0]])
            k = [i for i, p in enumerate(P) if p['n'] == sp]
            if len(k) == 1: return bouwnaam(k[0])
            raise SystemExit(f'{sleutel}: speler {sp} niet eenduidig ({c})')

        ev, gehouden, gekozen = [], [], []
        zonder_stand = any(g['stand'] is None for g in x['doelpunten'])   # volgorde niet zeker: geen scoreverloop, wel de bronnen
        for g in ([] if zonder_stand else x['doelpunten']):
            sp, soort = g['speler'], g['soort']
            h = HOUDEN.get((x['datum'], g['stand']))
            if h:
                sp, soort = h[0], h[1]; gehouden.append(f"{g['stand']}: {h[2]}")
            kz = KEUZE.get((x['datum'], g['stand']))
            if kz:
                sp, soort = kz[0], kz[1]; gekozen.append(f"{g['stand']} {kz[0]}: {kz[2]}")
            th, ui = map(int, g['stand'].split('-'))
            e = {'m': None if g['minuut'] is None else str(g['minuut']), 's': [th, ui]}
            eigen = soort == 'eigen doelpunt'
            vvv_doelpunt = g['ploeg'] == 'VVV' if not h else True
            e['v'] = 1 if vvv_doelpunt else 0
            if vvv_doelpunt != eigen: e['pn'] = vvv_naam(sp)        # maker is een VVV-speler
            else: e['p'] = sp
            if eigen: e['f'] = 'ed'
            elif soort == 'strafschop': e['f'] = 'pen'
            ev.append(e)
        assert zonder_stand or len(ev) == m['gf'] + m['ga'], (sleutel, len(ev), m['gf'], m['ga'])
        f = mf.get(mfk, {})
        if ev: f['ev'] = ev
        if dt != dt_arch: f['d'] = dt; f['_datum_bron'] = DATUM_BRON[dt]
        if x.get('ruststand') and not (m.get('ht') and (m.get('src') or {}).get('ht') not in (None, 'berekend')):
            f['ht'] = x['ruststand']
        if 'n.v.' in x['uitslag'] and not m.get('verlenging') and 'verlenging' not in f:   # na verlenging (kranten + notitie clubarchief)
            f['verlenging'] = 30
            f['_verlenging_bron'] = f"Na verlenging volgens de kranten ({MERK}) en de notitie van het clubarchief (stand na 90 minuten)."
        een = bool(ev) and (x.get('een_bron') or 'één bron' in (x.get('opmerking') or ''))
        ebv = [v for v in f.get('een_bron_velden', []) if v != 'doelpunten'] + (['doelpunten'] if een else [])
        if ebv: f['een_bron_velden'] = ebv
        else: f.pop('een_bron_velden', None)
        uitleg = f"Krantenonderzoek scoreverloop ({MERK}): {x.get('opmerking') or ''}".strip()
        if zonder_stand: uitleg += ' Volgorde van de doelpunten niet zeker: geen scoreverloop ingevuld, de doelpuntenmakers blijven zoals ze waren.'
        if gekozen: uitleg += ' Maker: ' + '; '.join(gekozen) + '.'
        if gehouden: uitleg += ' Maker van het clubarchief behouden (geen twee bronnen tegen twee): ' + '; '.join(gehouden) + '.'
        if x['datum'] in LU:
            lu = [[P[l[0]]['n']] + list(l[1:]) for l in m['lu']]   # getoonde naam (LU), daarna de bouwnaam
            for l in lu:
                while len(l) < 3: l.append(0)
            for naam, aantal in LU[x['datum']].items():
                next(l for l in lu if l[0] == naam)[2] = aantal
            for l, o in zip(lu, m['lu']): l[0] = bouwnaam(o[0])
            f['lu'] = [l[:2] if len(l) == 3 and l[2] == 0 else l for l in lu]
            uitleg += ' Doelpunten in de opstelling aangepast: ' + ', '.join(f"{k} {v}" for k, v in LU[x['datum']].items()) + '.'
        f['_ev_bron'] = uitleg
        f['_scoreverloop_bron'] = MERK
        mf[mfk] = f
        # bronnen
        for k in (f"{dt_arch}|{m['o']}", dt_arch):   # oude sleutel (vóór de datumcorrectie) opruimen
            if dt != dt_arch and k in wb: wb.setdefault(sleutel, []).extend(wb.pop(k))
        wk = next((k for k in (sleutel, dt) if k in wb), sleutel)
        oud = [e for e in wb.get(wk, []) if e.get('_bron') != MERK]
        bestaand = {b['naam']: b for b in m.get('bronnenlijst', [])}
        nieuw = []
        for i, b in enumerate(x['bronnen']):
            naam, dat, link = b['krant'], b.get('datum'), b.get('link') or ''
            if naam.startswith('Wikipedia'):
                if any(k.startswith('Wikipedia') for k in bestaand): continue   # staat er al (lokale kopie, met verschillen)
                naam = 'Wikipedia – ' + naam.split(',', 1)[-1].strip(); dat = None
            vol = naam + (f' {dat}' if dat else '')
            velden = ['doelpunten', 'ruststand']
            for v in (bestaand.get(vol) or {}).get('velden', []):
                if v not in velden: velden.append(v)
            e = {'naam': naam}
            if dat: e['datum'] = dat
            mm = re.search(r'identifier=([^&]+)', link)
            if 'delpher.nl' in link and mm: e['delpher'] = mm.group(1)
            elif link: e['link'] = link
            e['velden'] = velden
            notitie = [f"p. {b['pagina']}"] if b.get('pagina') else []
            if not nieuw: notitie.append(uitleg.replace(f' ({MERK})', ''))
            if notitie: e['notitie'] = '; '.join(notitie)
            e['_bron'] = MERK
            nieuw.append(e)
        for b in m.get('bronnenlijst', []):   # Wikipedia volgt het clubarchief: verschil in de makers is beoordeeld
            if x['datum'] in LU and b['naam'].startswith('Wikipedia') and any(v.startswith('doelpunten VVV') for v in b.get('verschillen') or []):
                nieuw.append({'bron': b['naam'], 'beoordeling': 'Doelpuntenmakers: minstens twee onafhankelijke kranten en voetbalarchieven.nl '
                              'geven de makers op de site; Wikipedia volgt het clubarchief (krantenonderzoek 22-12-2026). Minuten en '
                              'toeschouwers volgens de vaste regel.', '_bron': MERK})
        wb[wk] = oud + nieuw
        verslag.append((sleutel, 'zonder volgorde' if zonder_stand else len(ev), sum(1 for e in ev if e['m'] is None), een, bool(gehouden), x['datum'] in LU))
    ind = lambda raw: 1 if raw.startswith('{\n "') else 2
    open(MF, 'w', encoding='utf-8').write(json.dumps(mf, ensure_ascii=False, indent=ind(mf_raw)) + ('\n' if mf_raw.endswith('\n') else ''))
    open(WB, 'w', encoding='utf-8').write(json.dumps(wb, ensure_ascii=False, indent=ind(wb_raw)) + ('\n' if wb_raw.endswith('\n') else ''))
    for r in verslag: print(*r)


if __name__ == '__main__':
    main()
