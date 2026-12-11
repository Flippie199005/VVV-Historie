"""Haalt de RSSSF-seizoenspagina's van het Nederlandse betaald voetbal op (tablesn/nedYY.html) en
bewaart ze als tekst in pipeline/rsssf/nedYY.txt. Draait in GitHub Actions (bronnen-ophalen.yml, bron rsssf); de werkruimte
van Claude kan rsssf.org niet bereiken. Gebruik: python3 scripts/rsssf_ophalen.py 1957 2026  (eindjaren)."""
import html, os, re, sys, time, urllib.request
uit = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline', 'rsssf')
os.makedirs(uit, exist_ok=True)
van, tot = int(sys.argv[1]), int(sys.argv[2])
for j in range(van, tot + 1):
    yy = f'{j % 100:02d}'
    pad = os.path.join(uit, f'ned{yy}.txt')
    if os.path.exists(pad): continue
    raw = None
    for url in (f'https://www.rsssf.org/tablesn/ned{yy}.html', f'https://www.rsssf.org/tablesn/ned{j}.html'):  # vanaf 2010 vier cijfers
        try:
            raw = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (VVV-historie)'}), timeout=60).read(); break
        except Exception as e:  # noqa: BLE001
            print('mislukt', url, e)
    if raw is None: continue
    t = raw.decode('latin-1')
    t = re.sub(r'(?is)<(script|style).*?</\1>', '', t)
    t = re.sub(r'(?i)<br\s*/?>|</p>|</h\d>', '\n', t)
    t = html.unescape(re.sub(r'<[^>]+>', '', t))
    open(pad, 'w', encoding='utf-8').write(f'# bron: {url}\n' + t)
    print('ok', url, len(t)); time.sleep(1)
