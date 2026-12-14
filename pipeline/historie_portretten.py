"""Portretfoto's van de oude historiesite (historie.vvv-venlo.nl, clubarchief VVV-Venlo) overzetten naar
de beeldbank en koppelen aan de juiste personen. Draait in GitHub Actions (archieffotos.yml, archief
historie-vvv-venlo); de werkruimte van Claude kan de historiesite niet bereiken.

Werkwijze
1. Leest alle spelerspagina's (/nl/spelers/zoeken/A..Z) en clubmensen (/nl/club). Een persoon heet
   daar <Achternaam>/<Voornaam>/<DD-MM-JJJJ> (01-01-1900 = geboortedatum onbekend, -- = geen voornaam).
2. Haalt per persoon het grote portret op (de link rond de _300crop-thumbnail; anders de thumbnail
   zelf). Het algemene icoon (speler-icon.png / persoon-icon.png) wordt overgeslagen.
3. Koppelt aan een persoon in site/data.json:
   - handmatig: regel in beelden/historie_portretten_koppel.tsv (gaat altijd voor);
   - 'adres':   clubmens met hetzelfde adres (veld u in data.json → staff);
   - 'geboortedatum': zelfde geboortedatum en zelfde achternaam of voornaam;
   - 'naam':    zelfde voornaam + achternaam (zonder tussenvoegsels), precies één persoon,
                en geen tegenstrijdige geboortedatum.
   Lukt dat niet, dan komt het beeld toch op R2 en in de catalogus, maar met status te_beschrijven
   (niet gepubliceerd); het staat dan in de lijst 'nog koppelen' in de samenvatting van de run.
4. Een persoon zonder hoofdbeeld (of met alleen video/audio als hoofdbeeld) krijgt dit portret als
   hoofdbeeld; anders komt het er als extra beeld bij.

Bron en rechten: clubarchief VVV-Venlo, gebruik met toestemming van VVV-Venlo (de site wordt in
opdracht van de club gemaakt). Geen link naar de historiesite in de catalogus (AFSPRAKEN); het
interne adres van de oude pagina staat alleen in beelden/historie_portretten.json, om een tweede
run niets dubbel te laten doen.

Omgevingsvariabelen: zie verwerk_inbox.py. HS_DROOG=1 = alleen lezen en koppelen, niets opslaan
(de samenvatting laat zien wat er zou gebeuren). HS_MAX=<n> = hoogstens n nieuwe beelden (proef).
"""
import collections, hashlib, html, io, json, os, re, sys, time, unicodedata
from datetime import date
from urllib.parse import unquote, urljoin
from urllib.request import Request, urlopen

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
CAT = os.path.join(HERE, 'beelden', 'catalogus.json')
STAAT = os.path.join(HERE, 'beelden', 'historie_portretten.json')
KOPPEL = os.path.join(HERE, 'beelden', 'historie_portretten_koppel.tsv')
DATA = os.path.join(HERE, '..', 'site', 'data.json')
BASIS = 'https://historie.vvv-venlo.nl'
DROOG = os.environ.get('HS_DROOG') == '1'
MAX = int(os.environ.get('HS_MAX') or 0)
UA = 'Mozilla/5.0 (VVV-historie; github.com/Flippie199005/VVV-Historie)'
BRON, TOESTEMMING = 'VVV-Venlo', 'VVV-Venlo'
TUSSEN = {'van', 'der', 'den', 'de', 'het', 't', "'t", 'te', 'ter', 'ten', 'in', 'op', 'v', 'vd', 'la', 'le',
          'du', 'di', 'da', 'dos', 'do', 'el', 'al', 'von', 'zu', 'del', 'della', 'mc'}
ICOON = re.compile(r'(speler|persoon)-icon', re.I)
ADRES = re.compile(r'/nl/(spelers|club)/([^/"\s?#]+)/([^/"\s?#]+)/(\d{2}-\d{2}-\d{4})')


# ---------- ophalen ----------
def haal(url, pogingen=3):
    for p in range(pogingen):
        try:
            with urlopen(Request(url.replace(' ', '%20'), headers={'User-Agent': UA}), timeout=60) as r:
                return r.read()
        except Exception as e:
            if getattr(e, 'code', 0) == 404 or p == pogingen - 1: raise
            time.sleep(3 * (p + 1))


def pagina(url):
    time.sleep(0.3)                     # beleefd: één verzoek tegelijk, korte pauze
    return haal(url).decode('utf-8', 'replace')


def personen_op_site():
    """Alle persoonsadressen: {(soort, achternaam, voornaam, datum)}."""
    gevonden = set()
    for letter in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
        try: t = pagina(f'{BASIS}/nl/spelers/zoeken/{letter}')
        except Exception as e: print('letter', letter, 'niet gelezen:', e); continue
        gevonden |= {(s, unquote(a), unquote(v), d) for s, a, v, d in ADRES.findall(t) if s == 'spelers'}
    t = pagina(f'{BASIS}/nl/club')
    gevonden |= {(s, unquote(a), unquote(v), d) for s, a, v, d in ADRES.findall(t) if s == 'club'}
    return sorted(gevonden)


def portret_url(t, paginaurl):
    """Groot portret op een persoonspagina (link rond de _300crop-thumbnail), anders de thumbnail."""
    t = html.unescape(t)
    crops = [s for s in re.findall(r'<img[^>]+src="([^"]+)"', t) if '_300crop' in s and not ICOON.search(s)]
    if not crops: return None, None
    crop = crops[0]
    groot = None
    stam = os.path.basename(crop).replace('_300crop', '').lower()
    for h in re.findall(r'<a[^>]+href="([^"]*assets/image/[^"]+)"', t):
        if os.path.basename(h).lower() == stam: groot = h; break
    return (urljoin(paginaurl, groot) if groot else None), urljoin(paginaurl, crop)


# ---------- koppelen ----------
def norm(s):
    s = unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z ]', '', s.replace('-', ' ').replace('.', ' ')).strip()


def kern(achternaam):
    w = [x for x in norm(achternaam).split() if x not in TUSSEN]
    return ''.join(w)


def naam_delen(n):
    w = norm(n).split()
    if len(w) == 1: return '', w[0]
    return w[0], kern(' '.join(w[1:]))


def iso(d):
    dd, mm, jj = d.split('-')
    return None if jj == '1900' else f'{jj}-{mm}-{dd}'


class Personen:
    def __init__(self, data):
        self.p = {}                                 # id -> (naam, geb, voor, achter, is_staf)
        for s in ('players', 'staff'):
            for x in data[s]:
                v, a = naam_delen(x['n'])
                oud = self.p.get(x['id'])
                self.p[x['id']] = (x['n'], x.get('b') or (oud and oud[1]) or None, v, a, s == 'staff')
        self.adres = {x['u']: x['id'] for x in data['staff'] if x.get('u')}

    def zoek(self, soort, achter, voor, datum):
        geb = iso(datum)
        a = kern(achter); v = norm(voor).replace(' ', '') if voor != '--' else ''
        if soort == 'club':
            u = f'{achter}/{voor}/{datum}'
            if u in self.adres: return self.adres[u], 'adres'
        if geb:
            kand = [i for i, (_, b, pv, pa, _) in self.p.items() if b == geb and (pa == a or (v and pv == v) or (not v and pa == a))]
            if len(kand) == 1: return kand[0], 'geboortedatum'
            if len(kand) > 1:
                kand2 = [i for i in kand if self.p[i][3] == a and (not v or self.p[i][2] == v)]
                if len(kand2) == 1: return kand2[0], 'geboortedatum'
        kand = []
        for i, (_, b, pv, pa, staf) in self.p.items():
            if pa != a: continue
            if v and not (pv == v or (len(v) == 1 and pv[:1] == v)): continue
            if not v and pv: continue
            if geb and b and b != geb: continue        # tegenstrijdige geboortedatum
            kand.append(i)
        if len(kand) == 1: return kand[0], 'naam'
        return None, ('meerdere' if kand else 'geen')


def lees_koppel():
    k = {}
    if os.path.exists(KOPPEL):
        for r in open(KOPPEL, encoding='utf-8'):
            r = r.rstrip('\n')
            if not r.strip() or r.startswith('#'): continue
            slug, _, pid = r.partition('\t')
            k[slug.strip()] = pid.strip()
    return k


# ---------- hoofdprogramma ----------
def main():
    data = json.load(open(DATA, encoding='utf-8'))
    cat = json.load(open(CAT, encoding='utf-8'))
    staat = json.load(open(STAAT, encoding='utf-8')) if os.path.exists(STAAT) else {
        '_uitleg': 'Bijgehouden door pipeline/historie_portretten.py: welke portretten van de oude historiesite al '
                   'in de beeldbank staan (sleutel = <spelers|club>/<achternaam>/<voornaam>/<datum>). Niet publiceren.',
        'personen': {}}
    pers = Personen(data); handmatig = lees_koppel()
    shas = {b.get('sha256'): b for b in cat['beelden'] if b.get('sha256')}
    per_id = {b['id']: b for b in cat['beelden']}
    nr = max([int(b['id'][1:]) for b in cat['beelden']] + [cat.get('_hoogste_id_ooit', 0)])
    hoofd = {}
    for b in cat['beelden']:
        for k in b.get('koppelingen', []):
            if k['type'] == 'persoon' and k.get('hoofd'): hoofd[k['id']] = (b, k)

    s3 = None
    if not DROOG:
        from verwerk_inbox import client, verklein
        from PIL import Image
        s3 = client(); b_org, b_web = os.environ['R2_BUCKET_ORIGINELEN'], os.environ['R2_BUCKET_WEB']

    def koppeling(pid):
        k = {'type': 'persoon', 'id': pid}
        h = hoofd.get(pid)
        if h is None or h[0].get('soort') in ('video', 'audio'):
            if h: h[1].pop('hoofd', None)
            k['hoofd'] = True; hoofd[pid] = ({'soort': 'portret'}, k)
        return k

    def bewaar():
        if DROOG: return
        json.dump(cat, open(CAT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        json.dump(staat, open(STAAT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

    stats = collections.Counter(); open_lijst = []; regels = []
    for soort, achter, voor, datum in personen_op_site():
        slug = f'{soort}/{achter}/{voor}/{datum}'
        weergave = f"{'' if voor == '--' else voor + ' '}{achter} ({'?' if datum.endswith('1900') else datum})"
        st = staat['personen'].get(slug)
        # koppeling bepalen
        if slug in handmatig:
            pid, hoe = (handmatig[slug], 'handmatig') if handmatig[slug] not in ('', '-') else (None, 'overslaan')
            if pid and pid not in pers.p: print('FOUT koppeltabel: onbekende persoon', pid, 'bij', slug); pid, hoe = None, 'geen'
        else:
            pid, hoe = pers.zoek(soort, achter, voor, datum)

        # al eerder opgeslagen: alleen een nieuwe handmatige koppeling verwerken
        if st and st.get('beeld'):
            b = per_id.get(st['beeld'])
            if b and b.get('status') == 'te_beschrijven' and pid:
                b['koppelingen'] = [koppeling(pid)]; b.pop('status', None)
                b['bijschrift'] = f'{pers.p[pid][0]} · Foto: VVV-Venlo'
                st.update(persoon=pid, match=hoe); stats['alsnog gekoppeld'] += 1
                regels.append(f'| {weergave} | {pers.p[pid][0]} (`{pid}`) | {hoe} | {b["id"]} |')
            else:
                stats['al in beeldbank'] += 1
            continue
        if st and st.get('geen_portret'): stats['geen portret'] += 1; continue
        if hoe == 'overslaan': stats['overgeslagen (koppeltabel)'] += 1; continue
        if MAX and stats['nieuw'] >= MAX: continue

        url = f'{BASIS}/nl/{soort}/{achter}/{voor}/{datum}'
        try: t = pagina(url)
        except Exception as e: print('MISLUKT pagina', slug, e); stats['mislukt'] += 1; continue
        groot, klein = portret_url(t, url)
        if not klein:
            staat['personen'][slug] = {'geen_portret': True}; stats['geen portret'] += 1; continue
        raw = None
        for u in (groot, klein):
            if not u: continue
            try:
                raw = haal(u)
                if raw[:2] == b'\xff\xd8' or raw[:4] == b'\x89PNG': break
                raw = None
            except Exception: raw = None
        if not raw: print('MISLUKT beeld', slug); stats['mislukt'] += 1; continue
        sha = hashlib.sha256(raw).hexdigest()
        if sha in shas:
            b = shas[sha]
            if pid and not any(k['type'] == 'persoon' and k['id'] == pid for k in b.get('koppelingen', [])) and not b.get('status'):
                b.setdefault('koppelingen', []).append(koppeling(pid)); stats['bestaand beeld extra gekoppeld'] += 1
            else:
                stats['al in beeldbank (zelfde bestand)'] += 1
            staat['personen'][slug] = {'beeld': b['id'], 'persoon': pid, 'match': hoe}; bewaar(); continue

        if pid:
            regels.append(f'| {weergave} | {pers.p[pid][0]} (`{pid}`) | {hoe} | |')
        else:
            open_lijst.append(f'| `{slug}` | {weergave} | {hoe} |')
        if DROOG:
            stats['zou nieuw zijn'] += 1; stats[f'koppeling: {hoe}'] += 1; continue

        nr += 1; bid = f'b{nr:04d}'
        ext = 'png' if raw[:4] == b'\x89PNG' else 'jpg'
        img = Image.open(io.BytesIO(raw)); img.load()
        web, _ = verklein(img, 1200); thumb, _ = verklein(img, 480)
        rec = {'id': bid, 'opslag': 'r2', 'bestand': f'web/{bid}.jpg', 'thumb': f'thumb/{bid}.jpg',
               'origineel': f'originelen/{bid}.{ext}', 'soort': 'portret',
               'bijschrift': f'{pers.p[pid][0] if pid else weergave} · Foto: VVV-Venlo',
               'bron': BRON, 'toestemming': TOESTEMMING, 'aanlevering': 'clubarchief (oude historiesite)',
               'sha256': sha, 'formaat': {'breed': img.width, 'hoog': img.height},
               'toegevoegd': date.today().isoformat(),
               'koppelingen': [koppeling(pid)] if pid else []}
        if not pid: rec['status'] = 'te_beschrijven'
        s3.put_object(Bucket=b_org, Key=rec['origineel'], Body=raw, ContentType=f'image/{"png" if ext == "png" else "jpeg"}')
        for key, body in ((rec['bestand'], web), (rec['thumb'], thumb)):
            s3.put_object(Bucket=b_web, Key=key, Body=body, ContentType='image/jpeg', CacheControl='public, max-age=31536000, immutable')
        cat['beelden'].append(rec); per_id[bid] = rec; shas[sha] = rec; cat['_hoogste_id_ooit'] = nr
        staat['personen'][slug] = {'beeld': bid, 'persoon': pid, 'match': hoe}
        stats['nieuw'] += 1; stats[f'koppeling: {hoe}'] += 1
        print(bid, slug, '→', pid or 'NOG KOPPELEN', f'({hoe})')
        bewaar()
    bewaar()

    # samenvatting (zichtbaar in de run op GitHub)
    uit = ['## Portretten van de historiesite' + (' (proefrun, niets opgeslagen)' if DROOG else ''), '',
           '| | aantal |', '|---|---|'] + [f'| {k} | {v} |' for k, v in sorted(stats.items())]
    if open_lijst:
        uit += ['', f'### Nog koppelen ({len(open_lijst)})',
                'Zet per regel `<sleutel><TAB><persoons-id>` in `pipeline/beelden/historie_portretten_koppel.tsv` '
                '(of `-` als het geen VVV-persoon is) en draai de workflow opnieuw.', '',
                '| sleutel | op de historiesite | reden |', '|---|---|---|'] + open_lijst
    if regels:
        uit += ['', f'### Gekoppeld ({len(regels)})', '', '| op de historiesite | persoon | hoe | beeld |', '|---|---|---|---|'] + regels
    tekst = '\n'.join(uit) + '\n'
    print(tekst)
    if os.environ.get('GITHUB_STEP_SUMMARY'): open(os.environ['GITHUB_STEP_SUMMARY'], 'a').write(tekst)
    if os.environ.get('GITHUB_OUTPUT'):
        open(os.environ['GITHUB_OUTPUT'], 'a').write(f"nieuw={stats['nieuw'] + stats['alsnog gekoppeld'] + stats['bestaand beeld extra gekoppeld']}\n")
    return 1 if stats['mislukt'] and not stats['nieuw'] and not DROOG else 0


if __name__ == '__main__':
    sys.exit(main())
