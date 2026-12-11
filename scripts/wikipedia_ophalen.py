"""Haalt de wikitekst op van de Nederlandstalige Wikipedia-pagina's over de competities waarin VVV speelde
(Eredivisie, Eerste divisie, Tweede divisie, met de deelpagina /Wedstrijden) en de pagina's 'VVV-Venlo in het
seizoen JJJJ/JJ'. Bewaart ze als pipeline/wikipedia/<titel>.txt (eerste regel: '# bron: <url>').
Draait in GitHub Actions (bronnen-ophalen.yml, bron wikipedia); de werkruimte van Claude kan Wikipedia niet bereiken.
Gebruik: python3 scripts/wikipedia_ophalen.py 1955 2027  (eindjaren)
         python3 scripts/wikipedia_ophalen.py               (alleen het lopende seizoen)
         --opnieuw: ook bestaande bestanden opnieuw ophalen.
Bestaande bestanden worden overgeslagen, behalve die van het lopende seizoen: die worden altijd ververst,
want daar komen elke week uitslagen bij (chat C, 11-12-2026)."""
import datetime, json, os, sys, time, urllib.parse, urllib.request
uit = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline', 'wikipedia')
os.makedirs(uit, exist_ok=True)
API = 'https://nl.wikipedia.org/w/api.php'
UA = {'User-Agent': 'VVV-historie/1.0 (https://github.com/Flippie199005/VVV-Historie)'}


def wikitekst(titel):
    q = urllib.parse.urlencode({'action': 'parse', 'page': titel, 'prop': 'wikitext', 'format': 'json',
                                'formatversion': 2, 'redirects': 1})
    j = json.load(urllib.request.urlopen(urllib.request.Request(f'{API}?{q}', headers=UA), timeout=60))
    if 'error' in j: return None, None
    return j['parse']['title'], j['parse']['wikitext']


args = [a for a in sys.argv[1:] if not a.startswith('--')]
opnieuw = '--opnieuw' in sys.argv
vandaag = datetime.date.today()
lopend = vandaag.year + 1 if vandaag.month >= 7 else vandaag.year     # eindjaar van het lopende seizoen
van, tot = (int(args[0]), int(args[1])) if len(args) >= 2 else (lopend, lopend)
for j in range(van, tot + 1):
    sz = f'{j - 1}/{j % 100:02d}'
    titels = [f'VVV-Venlo in het seizoen {sz}']
    for comp in ('Eredivisie', 'Eerste divisie', 'Tweede divisie'):
        titels += [f'{comp} {sz}', f'{comp} {sz}/Wedstrijden', f'{comp} {sz} (nacompetitie)', f'{comp} {sz} (nacompetitie)/Wedstrijden']
    titels += [f'KNVB beker {sz}', f'KNVB beker {sz}/Wedstrijden', f'Play-offs om promotie/degradatie {sz}'.replace(f' {sz}', f' {j}') ]
    for t in titels:
        pad = os.path.join(uit, t.replace('/', '_') + '.txt')
        if os.path.exists(pad) and not (opnieuw or j == lopend): continue
        try:
            echt, tekst = wikitekst(t)
        except Exception as e:  # noqa: BLE001
            print('mislukt', t, e); continue
        if tekst and 'VVV' in tekst:
            url = 'https://nl.wikipedia.org/wiki/' + urllib.parse.quote(echt.replace(' ', '_'))
            open(pad, 'w', encoding='utf-8').write(f'# bron: {url}\n' + tekst)
            print('ok', t)
        time.sleep(0.3)
