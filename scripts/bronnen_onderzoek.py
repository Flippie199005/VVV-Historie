"""Onderzoek naar extra bronnen voor de automatische invoer (chat C, 20-12-2026; toestemming Dave). Slaat niets op.

Bekijkt vanuit GitHub Actions: robots.txt, bereikbaarheid en wat er per duel staat bij
  - voetbalarchieven.nl (competitiepagina Eerste divisie van het lopende seizoen, wedstrijdpagina's van VVV)
  - keukenkampioendivisie.nl (officiële competitiesite) en knvb.nl
Gebruik: python3 scripts/bronnen_onderzoek.py   (uitvoer alleen in de log)
"""
import re, sys, time, urllib.parse, urllib.request
from html.parser import HTMLParser

UA = {'User-Agent': 'Mozilla/5.0 (compatible; historie-onderzoek/1.0)'}
DUELS = ['2026-12-19', '2026-12-12', '2026-12-05', '2026-11-28']


class Tekst(HTMLParser):
    def __init__(self):
        super().__init__(); self.uit = []; self.skip = 0; self.links = []; self.scripts = []
    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag in ('script', 'style'): self.skip += 1
        if tag == 'script' and a.get('src'): self.scripts.append(a['src'])
        if tag == 'a' and a.get('href'): self.links.append(a['href'])
    def handle_endtag(self, tag):
        if tag in ('script', 'style') and self.skip: self.skip -= 1
        if tag in ('p', 'div', 'tr', 'li', 'br', 'h1', 'h2', 'h3', 'td', 'th'): self.uit.append('\n')
    def handle_data(self, s):
        if not self.skip and s.strip(): self.uit.append(s.strip() + ' ')


def haal(url, n=400000):
    t0 = time.time()
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
            b = r.read(n); return r.status, b.decode('utf-8', 'replace'), time.time() - t0, r.headers.get('Content-Type')
    except urllib.error.HTTPError as e:
        return e.code, '', time.time() - t0, None
    except Exception as e:  # noqa: BLE001
        return f'fout: {e}', '', time.time() - t0, None


def ontleed(h):
    p = Tekst(); p.feed(h)
    tekst = re.sub(r'\n\s*\n+', '\n', ''.join(p.uit))
    return tekst, p.links, p.scripts


def kop(t): print('\n' + '=' * 8, t, '=' * 8)


def robots(host):
    st, h, dt, _ = haal(f'https://{host}/robots.txt', 20000)
    print(f'robots.txt {host}: {st} ({dt:.1f}s)')
    for r in h.splitlines()[:40]:
        if r.strip(): print('   ', r)


def toon(url, zoek=('VVV',), regels=60, rond=2):
    st, h, dt, ct = haal(url)
    print(f'{url}: {st} ({dt:.1f}s, {len(h)} tekens, {ct})')
    if not h: return None, [], []
    tekst, links, scripts = ontleed(h)
    r = tekst.splitlines()
    idx = [i for i, x in enumerate(r) if any(z.lower() in x.lower() for z in zoek)]
    gezien = set()
    n = 0
    for i in idx:
        for j in range(max(0, i - rond), min(len(r), i + rond + 1)):
            if j in gezien: continue
            gezien.add(j); print('   |', r[j][:200]); n += 1
            if n >= regels: break
        if n >= regels: break
    api = sorted(set(re.findall(r'https?://[a-z0-9.-]*(?:api|data|opta|sportradar|statsperform|hudl|wyscout|dataproject|sportlink)[a-z0-9.-]*\.[a-z]{2,}[^"\'\s<>]{0,60}', h, re.I)))
    if api: print('   api/data-hosts in de pagina:', api[:15])
    hosts = sorted({urllib.parse.urlparse(urllib.parse.urljoin(url, s)).netloc for s in scripts})
    if hosts: print('   script-hosts:', hosts[:20])
    return h, links, scripts


def voetbalarchieven():
    kop('voetbalarchieven.nl')
    robots('www.voetbalarchieven.nl')
    base = 'https://www.voetbalarchieven.nl'
    for pad in ('/competitie/eerste-divisie-2026-2027/', '/competitie/keuken-kampioen-divisie-2026-2027/', '/club/vvv-venlo/', '/team/vvv-venlo/'):
        h, links, _ = toon(base + pad, zoek=('VVV',), regels=40, rond=1)
        if h:
            wl = sorted({urllib.parse.urljoin(base, l) for l in links if re.search(r'/(wedstrijd|match|duel)', l) and 'vvv' in l.lower()})
            print('   wedstrijdlinks met vvv:', len(wl)); [print('     ', x) for x in wl[-6:]]
            for x in wl[-2:]:
                toon(x, zoek=('VVV', 'Scheids', 'Toeschouw', 'Opstelling', 'Wissel', 'Gele', 'Rode', 'kaart', "'", 'Rust'), regels=80, rond=1)
                time.sleep(2)
        time.sleep(2)


def kkd():
    kop('keukenkampioendivisie.nl')
    robots('keukenkampioendivisie.nl')
    base = 'https://keukenkampioendivisie.nl'
    for pad in ('/', '/programma', '/uitslagen', '/klassement'):
        h, links, _ = toon(base + pad, zoek=('VVV',), regels=25, rond=1)
        if h and pad in ('/uitslagen', '/programma', '/'):
            wl = sorted({urllib.parse.urljoin(base, l) for l in links if re.search(r'(wedstrijd|match|duel)', l, re.I)})
            print('   wedstrijdlinks:', len(wl)); [print('     ', x) for x in wl[:8]]
            vl = [x for x in wl if 'vvv' in x.lower()]
            for x in vl[:2]:
                toon(x, zoek=('VVV', 'Scheids', 'Toeschouw', 'Opstelling', 'Wissel', 'Gele', 'Rode', 'kaart', 'Rust', "'"), regels=80, rond=1)
                time.sleep(2)
        time.sleep(2)
    kop('knvb.nl')
    robots('www.knvb.nl')
    toon('https://www.knvb.nl/', zoek=('wedstrijd', 'divisie'), regels=10, rond=0)


def va_html():
    """Ruwe html rond de duels van VVV op de competitiepagina: welke velden en links per duel."""
    kop('voetbalarchieven.nl: html rond de duels van december')
    st, h, dt, _ = haal('https://www.voetbalarchieven.nl/competitie/eerste-divisie-2026-2027/', 2000000)
    print('status', st, len(h))
    for d in ('19/12/2026', '12/12/2026', '07/08/2026'):
        for m in list(re.finditer(re.escape(d), h))[:3]:
            stuk = h[max(0, m.start() - 300): m.start() + 2500]
            if 'VVV' not in stuk: continue
            print(f'--- {d} @ {m.start()}')
            print(re.sub(r'\s+', ' ', stuk)[:2800]); break
    links = sorted(set(re.findall(r'href="(https://www\.voetbalarchieven\.nl/[^"]+)"', h)))
    soorten = {}
    for l in links:
        k = l.split('/')[3]; soorten.setdefault(k, []).append(l)
    for k, v in sorted(soorten.items()): print(f'linksoort /{k}/: {len(v)}  bv. {v[:3]}')
    kand = [l for l in links if '2026' in l and ('vvv' in l.lower() or 'utrecht' in l.lower())]
    print('kandidaten:', kand[:10])
    for l in kand[:3]:
        toon(l, zoek=('VVV', 'Scheids', 'Toeschouw', 'Opstelling', 'Wissel', 'Gele', 'Rode', 'kaart', 'Rust', "'"), regels=90, rond=1)
        time.sleep(2)


def va_vulling():
    """Per speelronde: hoeveel duels hebben uitslag, scheidsrechter, toeschouwers en details (hoe snel vult de site bij?)."""
    kop('voetbalarchieven.nl: vulling per speelronde')
    st, h, dt, _ = haal('https://www.voetbalarchieven.nl/competitie/eerste-divisie-2026-2027/', 2000000)
    rijen = re.findall(r'<tr class="row-\d+">(.*?)</tr>', h, re.S)
    per = {}
    for r in rijen:
        c = dict(re.findall(r'<td class="column-(\d+)">(.*?)</td>', r, re.S))
        if not c.get('2', '').strip().isdigit(): continue
        rd = int(c['2']); x = per.setdefault(rd, [0, 0, 0, 0, 0, c.get('3')])
        x[0] += 1
        for i, k in enumerate(('6', '7', '8', '9')):
            if c.get(k, '').strip(): x[i + 1] += 1
        if 'VVV' in c.get('4', '') + c.get('5', '') and rd >= 14:
            print('VVV', rd, c.get('3'), c.get('4'), '-', c.get('5'), '|', c.get('6'), '|', c.get('7'), '|', c.get('8'), '|', re.sub('<[^>]+>', ' ', c.get('9', ''))[:200])
    for rd, x in sorted(per.items()):
        print(f'ronde {rd:2d} (vanaf {x[5]}): {x[0]} duels, uitslag {x[1]}, scheidsrechter {x[2]}, toeschouwers {x[3]}, details {x[4]}')
    m = re.search(r'(dateModified|article:modified_time)["\s:=content]*"?([0-9T:+\-]{10,25})', h)
    print('pagina laatst gewijzigd:', m.group(2) if m else '?')


def extra():
    """voetbal.com (al bron in de repo) en een tweede poging bij keukenkampioendivisie.nl na een minuut."""
    kop('voetbal.com')
    robots('www.voetbal.com')
    h, links, _ = toon('https://www.voetbal.com/match-report/co50/nederland-eerste-divisie/ma12136438/almere-city-fc_vvv-venlo/',
                       zoek=('VVV', 'Scheids', 'Toeschouw', 'Gele', 'Rode', "'", 'Wissel', 'Opstelling'), regels=70, rond=0)
    ml = sorted({l for l in links if '/match-report/' in l})
    print('   match-report-links:', len(ml), ml[:5])
    time.sleep(3)
    toon('https://www.voetbal.com/teams/vvv-venlo/2027/3/', zoek=('Utrecht', '19.12', '19/12'), regels=20, rond=1)
    kop('keukenkampioendivisie.nl (na 60 s opnieuw)')
    time.sleep(60)
    for u in ('https://keukenkampioendivisie.nl/robots.txt', 'https://keukenkampioendivisie.nl/klassement'):
        st, h, dt, ct = haal(u); print(u, st, f'{dt:.1f}s', len(h))


if __name__ == '__main__':
    if '--extra' in sys.argv: extra(); sys.exit()
    if '--vulling' in sys.argv: va_vulling(); sys.exit()
    if '--va' in sys.argv: va_html(); sys.exit()
    voetbalarchieven()
    kkd()
