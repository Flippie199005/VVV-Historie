"""Personen op een teamfoto koppelen op basis van de namen in het bijschrift.

Gebruik (vanuit pipeline/):  python3 koppel_teamfoto.py b0074 [--schrijf]

Het bijschrift moet rijen bevatten als "Staand v.l.n.r.: A, B, C en D." (ook Zittend, Gehurkt,
Achter, Midden, Voor). Elke naam wordt gezocht onder de mensen die in DAT seizoen bij VVV waren:
spelers met een opstelling in dat seizoen, de selectielijst, en clubmensen met dat seizoen.
Alleen een eenduidige match wordt gekoppeld; twijfelgevallen worden gemeld en niet gekoppeld.
Zonder --schrijf wordt alleen getoond wat er zou gebeuren.

Rijen: Staand/Staande, Achter/Boven, Midden, Zittend, Gehurkt, Geknield/Knielend, Voor/Beneden/Onder, met of zonder
"v.l.n.r." (ook "vlnr.", "van l.n.r.", "van links naar rechts", "vanaf links"). "v.r.n.l.", "van rechts naar links" en
"vanaf rechts" tellen van rechts; de positie wordt omgerekend naar "van links". Een rij eindigt bij de volgende rij of bij een zin die geen naam meer is
("Rob Monnée ontbreekt.").

--alle (met of zonder --schrijf): alle teamfoto's met zo'n bijschrift. Een persoon die al gekoppeld is maar
nog geen positie heeft, krijgt de positie erbij; nieuwe personen alleen bij een eenduidige match.
"""
import json, os, re, sys, unicodedata, collections

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', 'site')
CAT = os.path.join(HERE, 'beelden', 'catalogus.json')
RIJEN = {'staande': 'staand', 'staand': 'staand', 'achter': 'achter', 'boven': 'achter', 'midden': 'midden',
         'zittend': 'zittend', 'gehurkt': 'gehurkt', 'geknield': 'geknield', 'knielend': 'geknield', 'voor': 'voor', 'beneden': 'voor', 'onder': 'voor'}
FUNCTIE = re.compile(r'\b(keeper|doelman|oefenmeester|trainer|hoofdtrainer|verzorger|masseur|manager|elftalleider|reserve-doelman|aanvoerder)\b', re.I)
TUSSEN = {'van', 'de', 'der', 'den', 'dén', 'het', 'ter', 'te', 'la', 'le', 'du', 'v', 'd', 'vd'}


def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z ]', ' ', s).split()


def achternaam(tokens):
    """Laatste woord zonder tussenvoegsels; 'van rosmalen' -> 'rosmalen'."""
    t = [x for x in tokens if x not in TUSSEN]
    return t[-1] if t else ''


def variant(a, b):
    """Kleine spellingsverschillen (Heynen/Heijnen, Nunumete) toestaan."""
    f = lambda x: re.sub(r'c$', 'k', x.replace('ij', 'y').replace('ph', 'f').replace('ck', 'k').replace('isaak', 'izak').replace('isaac', 'izak').replace('izac', 'izak'))
    return f(a) == f(b)


RICHTING = (r'(?:(?:v|van)\.?\s*(?P<a>[lr])\.?\s*n\.?\s*(?P<b>[lr])\.?|van\s+(?P<c>links|rechts)\s+naar\s+(?:links|rechts)'
            r'|vanaf\s+(?P<d>links|rechts))?\s*:')


def rijen(tekst):
    """(rij, [namen], van_rechts) per rij. 'v.r.n.l.', 'van rechts naar links' en 'vanaf rechts' tellen van rechts
    (poster 1980-81 'Staand v.r.n.l.: ...', melding Dave 15-12-2026); de positie wordt dan omgerekend naar 'van links'."""
    tekst = tekst.split(' · ')[0]
    pat = re.compile(r'\b(?P<rij>' + '|'.join(sorted(RIJEN, key=len, reverse=True)) + r')\s*' + RICHTING, re.I)
    koppen = list(pat.finditer(tekst))
    for n, m in enumerate(koppen):
        rij = RIJEN[m.group('rij').lower()]
        richting = (m.group('a') or m.group('c') or m.group('d') or 'l').lower()[0]
        inhoud = tekst[m.end(): koppen[n + 1].start() if n + 1 < len(koppen) else len(tekst)]
        # einde van de rij: een punt na een gewoon woord (geen voorletter, geen 'v.d.') gevolgd door een nieuwe zin
        for e in re.finditer(r'\.\s+(?=[A-ZÀ-Ý])', inhoud):
            woord = re.search(r'(\S+)$', inhoud[:e.start()]).group(1)
            if len(woord) >= 2 and '.' not in woord:
                inhoud = inhoud[:e.start()]; break
        inhoud = inhoud.strip().rstrip('.;')
        namen = [x.strip() for x in re.split(r',\s*|;\s*|\s+en\s+', inhoud) if x.strip()]
        yield rij, namen, richting == 'r'


def seizoen_van(m):
    if m.get('s'): return m['s']
    y, mo = int(m['d'][:4]), int(m['d'][5:7])
    return f'{y}-{y + 1}' if mo >= 7 else f'{y - 1}-{y}'


def koppel(b, d, alle, kand_cache):
    """Geeft (gekoppeld, twijfel) voor beeld b: [(pid, plek, ruw, naam)], [(ruw, plek, kandidaten)]."""
    seizoen = next((k['id'] for k in b['koppelingen'] if k['type'] == 'seizoen'), None)
    if not seizoen: return [], []
    if seizoen not in kand_cache:
        kand = {}   # persoon-id -> naam
        for m in d['matches']:
            if seizoen_van(m) == seizoen:
                for l in m.get('lu', []): kand[d['players'][l[0]]['id']] = d['players'][l[0]]['n']
        for p in d['squads']['s'].get(seizoen, []): kand[d['players'][p['i']]['id']] = d['players'][p['i']]['n']
        for s in d['staff']:
            if seizoen in s.get('s', []): kand[s['id']] = s['n']
        kand_cache[seizoen] = kand
    kand = kand_cache[seizoen]
    gekoppeld, twijfel = [], []
    for rij, namen, van_rechts in rijen(b.get('bijschrift', '')):
        for pos, ruw in enumerate(namen, 1):
            if van_rechts: pos = len(namen) + 1 - pos   # omrekenen naar 'van links'
            naam = re.sub(r'\(.*?\)', '', FUNCTIE.sub('', ruw)).strip()
            tok = norm(naam)
            if not tok: continue
            voorl = tok[0][0] if len(tok) > 1 and tok[0] not in TUSSEN else None
            an = achternaam(tok)
            hits = [pid for pid, n in kand.items() if variant(achternaam(norm(n)), an)
                    and (voorl is None or norm(n)[0][0] == voorl)]
            if len(tok) > 1 and len(tok[0]) > 1 and tok[0] not in TUSSEN:   # volledige voornaam: die moet ook kloppen
                vol = [pid for pid in hits if variant(norm(kand[pid])[0], tok[0])]
                hits = vol or hits
            buiten_seizoen = False
            if not hits and len(tok) > 1 and len(tok[0]) > 1 and tok[0] not in TUSSEN:
                # volledige naam, maar niet in de seizoensdata: alleen koppelen als precies één persoon
                # in de hele database zo heet (bijv. selectiespeler zonder officieel duel dat seizoen)
                hits = [pid for pid, n in alle.items() if variant(achternaam(norm(n)), an) and variant(norm(n)[0], tok[0])]
                buiten_seizoen = bool(hits)
            plek = f'{rij}, {pos}e van links' if len(namen) > 1 or rij != 'staand' else f'{pos}e van links'
            if len(hits) == 1:
                gekoppeld.append((hits[0], plek, ruw, alle[hits[0]] + (' [niet in seizoensdata]' if buiten_seizoen else '')))
            else:
                twijfel.append((ruw, plek, [alle[h] for h in hits]))
    return gekoppeld, twijfel


def toepassen(b, gekoppeld):
    """Nieuwe personen erbij; bestaande koppeling zonder positie krijgt de positie. Geeft (nieuw, positie)."""
    nieuw = pos = 0
    bestaand = {k['id']: k for k in b['koppelingen'] if k['type'] == 'persoon'}
    for pid, plek, _, _ in gekoppeld:
        if pid not in bestaand:
            b['koppelingen'].append({'type': 'persoon', 'id': pid, 'positie': plek}); nieuw += 1
        elif not bestaand[pid].get('positie'):
            bestaand[pid]['positie'] = plek; pos += 1
    return nieuw, pos


def main():
    schrijf = '--schrijf' in sys.argv
    d = json.load(open(os.path.join(SITE, 'data.json'), encoding='utf-8'))
    cat = json.load(open(CAT, encoding='utf-8'))
    alle = {p['id']: p['n'] for p in d['players']} | {s['id']: s['n'] for s in d['staff']}
    if '--alle' in sys.argv:
        doel = [b for b in cat['beelden'] if b.get('soort') == 'teamfoto' and list(rijen(b.get('bijschrift', '')))]
    else:
        doel = [next(x for x in cat['beelden'] if x['id'] == sys.argv[1])]
    cache, tot = {}, [0, 0]
    for b in doel:
        gekoppeld, twijfel = koppel(b, d, alle, cache)
        print(f"{b['id']} ({next((k['id'] for k in b['koppelingen'] if k['type'] == 'seizoen'), '?')})")
        for pid, plek, ruw, n in gekoppeld: print(f'  OK   {ruw:32s} -> {n} ({pid}), {plek}')
        for ruw, plek, h in twijfel: print(f'  ??   {ruw:32s} {plek}: {"geen kandidaat" if not h else "meerdere: " + ", ".join(h)}')
        if schrijf:
            n, p = toepassen(b, gekoppeld); tot[0] += n; tot[1] += p
            print(f"  -> {n} personen nieuw gekoppeld, {p} kregen een positie, {len(twijfel)} niet gekoppeld")
    if schrijf:
        json.dump(cat, open(CAT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(f'totaal: {tot[0]} nieuwe koppelingen, {tot[1]} posities aangevuld')


if __name__ == '__main__':
    main()
