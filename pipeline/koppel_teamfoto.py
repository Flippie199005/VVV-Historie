"""Personen op een teamfoto koppelen op basis van de namen in het bijschrift.

Gebruik (vanuit pipeline/):  python3 koppel_teamfoto.py b0074 [--schrijf]

Het bijschrift moet rijen bevatten als "Staand v.l.n.r.: A, B, C en D." (ook Zittend, Gehurkt,
Achter, Midden, Voor). Elke naam wordt gezocht onder de mensen die in DAT seizoen bij VVV waren:
spelers met een opstelling in dat seizoen, de selectielijst, en clubmensen met dat seizoen.
Alleen een eenduidige match wordt gekoppeld; twijfelgevallen worden gemeld en niet gekoppeld.
Zonder --schrijf wordt alleen getoond wat er zou gebeuren.
"""
import json, os, re, sys, unicodedata, collections

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', 'site')
CAT = os.path.join(HERE, 'beelden', 'catalogus.json')
RIJEN = ['Staand', 'Achter', 'Midden', 'Zittend', 'Gehurkt', 'Voor']
FUNCTIE = re.compile(r'\b(oefenmeester|trainer|hoofdtrainer|verzorger|masseur|manager|elftalleider|reserve-doelman|aanvoerder)\b', re.I)
TUSSEN = {'van', 'de', 'der', 'den', 'dén', 'het', 'ter', 'te', 'la', 'le', 'du'}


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


def rijen(tekst):
    tekst = tekst.split(' · ')[0]
    pat = r'(' + '|'.join(RIJEN) + r')(?:end)? v\.l\.n\.r\.:'
    delen = re.split(pat, tekst)
    for i in range(1, len(delen) - 1, 2):
        rij, inhoud = delen[i], delen[i + 1].strip().rstrip('.')
        namen = [n.strip() for n in re.split(r',\s*|\s+en\s+', inhoud) if n.strip()]
        yield rij.lower(), namen


def seizoen_van(m):
    if m.get('s'): return m['s']
    y, mo = int(m['d'][:4]), int(m['d'][5:7])
    return f'{y}-{y + 1}' if mo >= 7 else f'{y - 1}-{y}'


def main():
    bid = sys.argv[1]; schrijf = '--schrijf' in sys.argv
    d = json.load(open(os.path.join(SITE, 'data.json'), encoding='utf-8'))
    cat = json.load(open(CAT, encoding='utf-8'))
    b = next(x for x in cat['beelden'] if x['id'] == bid)
    seizoen = next(k['id'] for k in b['koppelingen'] if k['type'] == 'seizoen')
    alle = {p['id']: p['n'] for p in d['players']} | {s['id']: s['n'] for s in d['staff']}
    kand = {}   # persoon-id -> naam
    for m in d['matches']:
        if seizoen_van(m) == seizoen:
            for l in m.get('lu', []): kand[d['players'][l[0]]['id']] = d['players'][l[0]]['n']
    for p in d['squads']['s'].get(seizoen, []): kand[d['players'][p['i']]['id']] = d['players'][p['i']]['n']
    for s in d['staff']:
        if seizoen in s.get('s', []): kand[s['id']] = s['n']

    gekoppeld, twijfel = [], []
    for rij, namen in rijen(b.get('bijschrift', '')):
        for pos, ruw in enumerate(namen, 1):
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
            plek = f'{rij}, {pos}e van links'
            if len(hits) == 1:
                gekoppeld.append((hits[0], plek, ruw, alle[hits[0]] + (' [niet in seizoensdata]' if buiten_seizoen else '')))
            else:
                twijfel.append((ruw, plek, [alle[h] for h in hits]))
    for pid, plek, ruw, n in gekoppeld: print(f'  OK   {ruw:32s} -> {n} ({pid}), {plek}')
    for ruw, plek, h in twijfel: print(f'  ??   {ruw:32s} {plek}: {"geen kandidaat" if not h else "meerdere: " + ", ".join(h)}')
    if schrijf:
        bestaand = {(k['type'], k['id']) for k in b['koppelingen']}
        for pid, plek, _, _ in gekoppeld:
            if ('persoon', pid) not in bestaand:
                b['koppelingen'].append({'type': 'persoon', 'id': pid, 'positie': plek})
        json.dump(cat, open(CAT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(f'{bid}: {len(gekoppeld)} personen gekoppeld, {len(twijfel)} niet')


if __name__ == '__main__':
    main()
