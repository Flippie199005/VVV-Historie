"""Test van de clubverslag-parser (wedstrijd_invoeren.club_parse) op de vaste opmaak van vvv-venlo.nl/nieuws.
Draaien: python3 pipeline/test_club.py   (geen netwerk nodig)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wedstrijd_invoeren as w

fouten = []
def eis(naam, ok, extra=''):
    print(('ok   ' if ok else 'FOUT ') + naam + (f'  {extra}' if not ok else ''))
    if not ok: fouten.append(naam)

ALMERE = """Vrijdag 11 December 2026
VVV-Venlo lijdt ruime nederlaag tegen Almere City
Almere City – VVV-Venlo: 6-2 (2-1)
11. Edhy Zuliani 0-1
19. Marley Dors 1-1
40. Ferdy Druijf 2-1
48. Emanuel Poku 3-1
61. Marley Dors 4-1
81. Olivier de Nijs 5-1
88. Jamie Jacobs 6-1
90+2. Edhy Zulinani 6-2
Opstelling VVV-Venlo: Raf Vullers; Youri Schoonderwaldt, Jordy de Wijs, Sven Kum, Tim Hoeben (59. Luis Görlich); Mike Wesseling, Devy Hendrix (74. Devy Hendrikx), Joel Cotterill; Edhy Zuliani, Pepijn Vleeshouwers (46. Nico Voeten (80. Piet Pietersen)), Ruben Roosken""".split('\n')

r = w.club_parse(ALMERE, 'https://www.vvv-venlo.nl/nieuws/x', 'titel')
eis('kop herkend', r is not None)
eis('uit, 6-2, rust 2-1', r and (r['vvv_thuis'], r['thuis'], r['uit'], r['ht']) == (False, 6, 2, (2, 1)))
eis('8 doelpunten, VVV scoort bij 11 en 90+2', r and len(r['goals']) == 8 and [g['vvv'] for g in r['goals']] == [True] + [False] * 6 + [True])
eis('minuut 90+2 = 92', r and r['goals'][-1]['m'] == (None, 92))
eis('11 basisspelers', r and len(r['basis']) == 11, r and len(r['basis']))
eis('wissels met geneste invaller', r and [(x['m'][1], x['in'], x['uit']) for x in r['wissels']] ==
    [(59, 'Luis Görlich', 'Tim Hoeben'), (74, 'Devy Hendrikx', 'Devy Hendrix'), (46, 'Nico Voeten', 'Pepijn Vleeshouwers'), (80, 'Piet Pietersen', 'Nico Voeten')],
    r and [(x['m'][1], x['in'], x['uit']) for x in r['wissels']])

RKC = """Zaterdag 5 December 2026
VVV-Venlo – RKC Waalwijk: 0-3 (0-1)
24. Jordy de Wijs 0-1
55. Kaj Sierhuis 0-2
70. Kaj Sierhuis 0-3
Opstelling VVV-Venlo: Raf Vullers; Youri Schoonderwaldt, Sven Kum, Tim Hoeben, Joel Cotterill; Mike Wesseling, Devy Hendrikx, Luis Görlich; Edhy Zuliani, Pepijn Vleeshouwers, Ruben Roosken (74. Devy Hendrikx)""".split('\n')
r = w.club_parse(RKC, 'u')
eis('thuisduel 0-3: tegenstander scoort', r and r['vvv_thuis'] and [g['vvv'] for g in r['goals']] == [False] * 3)

eis('stand loopt niet op → None', w.club_parse(['A – VVV-Venlo: 1-1', '10. X 1-0', '20. Y 1-2'], 'u') is None)
eis('eindstand ≠ doelpuntenlijst → None', w.club_parse(['A – VVV-Venlo: 2-0', '10. X 1-0'], 'u') is None)
eis('geen VVV in de kop → None', w.club_parse(['A – B: 1-0', '10. X 1-0'], 'u') is None)
eis('geen kopregel → None', w.club_parse(['Gewoon nieuws zonder uitslag'], 'u') is None)
eis('0-0 zonder doelpunten', (w.club_parse(['VVV-Venlo – Roda JC: 0-0 (0-0)'], 'u') or {}).get('goals') == [])
# aanvullen met Wikipedia: meerdere pogingen zolang toeschouwers of scheidsrechter ontbreken
import aftrap
from datetime import datetime
nu = datetime(2026, 12, 12, 10, 5, tzinfo=aftrap.TZ)
def rijen(n, status='verwerkt'):
    r = [{'id': 'w1', 'type': 'nieuwe_wedstrijd', 'door': 'automatisch', 'status': 'verwerkt', 'doel': '2026-12-11|Almere City FC',
          'bronnen': [{'naam': f'{aftrap.CLUB_BRON} – verslag'}]}]
    return {'wijzigingen': r + [{'id': f'w{i + 2}', 'type': 'wedstrijd', 'door': 'automatisch', 'status': status, 'doel': '2026-12-11'} for i in range(n)]}
def duel(**v): return {'matches': [dict({'d': '2026-12-11', 'o': 'Almere City FC', 'wid': '2026-12-11'}, **v)]}
eis('aanvullen: nog geen aanvulling → ja', len(aftrap.aanvullend(duel(), rijen(0), nu)) == 1)
eis('aanvullen: één aanvulling, toeschouwers en scheidsrechter gevuld → klaar', aftrap.aanvullend(duel(a=3000, rf='X'), rijen(1), nu) == [])
eis('aanvullen: één aanvulling, scheidsrechter nog leeg → opnieuw', len(aftrap.aanvullend(duel(a=3000), rijen(1), nu)) == 1)
eis('aanvullen: drie aanvullingen gehad → stop', aftrap.aanvullend(duel(a=3000), rijen(3), nu) == [])
eis('aanvullen: te laat (meer dan drie dagen) → stop', aftrap.aanvullend(duel(), rijen(0), datetime(2026, 12, 15, 10, 5, tzinfo=aftrap.TZ)) == [])
eis('aanvullen: buiten het eerste kwartier → niets', aftrap.aanvullend(duel(), rijen(0), datetime(2026, 12, 12, 10, 30, tzinfo=aftrap.TZ)) == [])
# redenen bij een afgewezen verslag (log van club())
r = []; w.club_parse(['Gewoon nieuws zonder uitslag'], 'u', '', r)
eis('reden: geen uitslagregel', r and 'uitslagregel' in r[0], r)
r = []; w.club_parse(['A – VVV-Venlo: 2-0', '10. X 1-0'], 'u', '', r)
eis('reden: doelpuntenlijst klopt niet met de uitslag', r and 'klopt niet' in r[0], r)

# club_kies: kiezen uit het nieuwsoverzicht, zonder netwerk
def pagina(datum, kop, extra=''):
    return f"<html><body><h1>Verslag</h1><p>{datum}</p><p>{kop}</p>{extra}</body></html>"
INDEX = ('<a href="/nieuws/transfer-x">x</a><a href="/nieuws/heen-almere">x</a><a href="/nieuws/oud">x</a>'
         '<a href="/nieuws/stuk">x</a><a href="/nieuws/fout-ploeg">x</a><a href="/nieuws/verslag-almere">x</a><a href="/nieuws/">x</a>')
PAG = {'transfer-x': pagina('Zaterdag 12 December 2026', 'Nieuwe spits tekent contract'),
       'heen-almere': pagina('Vrijdag 11 December 2026', 'VVV-Venlo – Almere City: 1-0', '<p>10. A 1-0</p>'),
       'oud': pagina('Vrijdag 1 December 2026', 'Almere City – VVV-Venlo: 6-2'),
       'fout-ploeg': pagina('Zaterdag 12 December 2026', 'Roda JC – VVV-Venlo: 1-0', '<p>10. A 1-0</p>'),
       'verslag-almere': pagina('Zaterdag 12 December 2026', 'Almere City – VVV-Venlo: 1-0 (0-0)', '<p>50. B 1-0</p>')}
def haal(u):
    k = u.rstrip('/').rsplit('/', 1)[-1]
    if k == 'stuk': raise OSError('weg')
    return PAG[k]
fx = {'d': '2026-12-11', 'o': 'Almere City FC', 'h': 0}
c, log = w.club_kies(fx, INDEX, haal)
eis('club_kies: juiste verslag gekozen', c is not None and (c['thuis'], c['uit']) == (1, 0) and c['url'].endswith('verslag-almere'), log)
tekst = '\n'.join(log)
eis('club_kies: log noemt het aantal bekeken links', '6 van 6' in log[0], log[0])
eis('club_kies: log bij een bericht zonder uitslag', 'transfer-x: geen verslag te lezen (geen uitslagregel' in tekst, tekst)
eis('club_kies: log bij thuis/uit verkeerd', 'heen-almere: thuis/uit past niet' in tekst, tekst)
eis('club_kies: log bij datum buiten 0-3 dagen', 'oud: datum 01-12-2026 niet 0-3 dagen' in tekst, tekst)
eis('club_kies: log bij een link die niet te halen is', 'stuk: niet op te halen' in tekst, tekst)
eis('club_kies: log bij een andere tegenstander', 'fout-ploeg: tegenstander' in tekst, tekst)
c2, log2 = w.club_kies(dict(fx, o='NAC Breda'), INDEX, haal)
eis('club_kies: geen passend verslag → None', c2 is None and log2[-1].strip() == 'geen passend verslag', log2)

# extra pogingen (aftrap.py): venster, wachten tot de invoertijd, en geen lus buiten het venster
f = {'d': '2026-12-19', 't': '16:30', 'o': 'Jong FC Utrecht', 'h': 1, 'n': 'VVV-Venlo - Jong FC Utrecht'}
it = aftrap.invoertijd(f)                                   # 19:25
eis('invoertijd 16:30 → 19:25', it.strftime('%H:%M') == '19:25', it)
eis('opnieuw: vlak na de invoertijd → ja', aftrap.opnieuw_proberen(f, it + aftrap.timedelta(minutes=5)))
eis('opnieuw: vóór de invoertijd → nee', not aftrap.opnieuw_proberen(f, it - aftrap.timedelta(minutes=5)))
eis('opnieuw: na het verse venster → nee', not aftrap.opnieuw_proberen(f, it + aftrap.timedelta(hours=aftrap.VERS_UREN, minutes=1)))
leeg = {'wijzigingen': []}
data = {'matches': [], 'fixtures': [f]}
eis('binnenkort: 30 min te vroeg → wachten tot de invoertijd', aftrap.binnenkort(data, leeg, it - aftrap.timedelta(minutes=30)) == 31 * 60)
eis('binnenkort: 2 uur te vroeg → niet wachten', aftrap.binnenkort(data, leeg, it - aftrap.timedelta(hours=2)) is None)
eis('binnenkort: al aan de beurt → geen wachttijd', aftrap.binnenkort(data, leeg, it + aftrap.timedelta(minutes=1)) is None)
eis('binnenkort: al gespeeld → niets', aftrap.binnenkort({'matches': [{'d': f['d'], 'o': f['o']}], 'fixtures': [f]}, leeg, it - aftrap.timedelta(minutes=30)) is None)
eis('extra pogingen begrensd', 1 <= aftrap.NAPOGINGEN <= 12 and aftrap.NAPOGINGEN * aftrap.NAPOGING_PAUZE_MIN + aftrap.VOORUIT_MIN < 240)
# datum van een bericht in de nieuwe opmaak van de clubsite (19-12-2026: de oude vorm met weekdag werkte niet meer)
from datetime import date as _date
D19 = _date(2026, 12, 19)
eis('datum: meta article:published_time', w.club_datum('<meta property="article:published_time" content="2026-12-19T18:40:00+01:00">', []) == D19)
eis('datum: JSON-LD datePublished', w.club_datum('<script type="application/ld+json">{"@type":"NewsArticle","datePublished":"2026-12-19T18:40:00+01:00"}</script>', []) == D19)
eis('datum: time-element', w.club_datum('<h1>Kop</h1><time class="date" datetime="2026-12-19">19 dec</time>', []) == D19)
eis('datum: tekst zonder weekdag', w.club_datum('', ['19 december 2026']) == D19)
eis('datum: tekst met afkorting', w.club_datum('', ['za 19 dec. 2026']) == D19)
eis('datum: tekst als 19-12-2026', w.club_datum('', ['Gepubliceerd op 19-12-2026']) == D19)
eis('datum: oude vorm met weekdag', w.club_datum('', ['Zaterdag 19 December 2026']) == D19)
MENU = ''.join(f'<li><a>menu {i}</a></li>' for i in range(80))
eis('datum: clubsite 19-12-2026 (title-date na een lang menu)', w.club_datum(f'<ul>{MENU}</ul><article class="news-header"><div class="title-date"><span>19 December 2026</span></div></article><h1>Kop</h1>',
    w.html_tekst(f'<ul>{MENU}</ul><div class="title-date"><span>19 December 2026</span></div><h1>Kop</h1>')) == D19)
eis('datum: geen datum → None', w.club_datum('<h1>Kop</h1>', ['Geen datum hier', 'decent 2026']) is None)
NIEUW = ('<html><head><meta property="article:published_time" content="2026-12-19T19:10:00+01:00"></head><body>'
         '<h1 class="article__title">VVV-Venlo verliest laatste thuiswedstrijd van 2026 tegen Jong FC Utrecht</h1>'
         '<p>VVV-Venlo – Jong FC Utrecht: 2-3 (1-1)</p><p>12. A 1-0</p><p>30. B 1-1</p><p>55. C 1-2</p><p>70. D 2-2</p><p>88. E 2-3</p></body></html>')
c3, log3 = w.club_kies({'d': '2026-12-19', 'o': 'Jong FC Utrecht', 'h': 1}, '<a href="/nieuws/vvv-venlo-verliest-laatste-thuiswedstrijd">x</a>', lambda u: NIEUW)
eis('club_kies: verslag in de nieuwe opmaak (datum uit meta) gevonden, 2-3', c3 is not None and (c3['thuis'], c3['uit']) == (2, 3), log3)
c4, log4 = w.club_kies({'d': '2026-12-19', 'o': 'Jong FC Utrecht', 'h': 1}, '<a href="/nieuws/x">x</a>', lambda u: '<div class="kop"><h1>Kop</h1></div>', opmaak=True)
eis('club_kies: opmaak in de log bij een bericht zonder datum', any('opmaak: ' in r for r in log4) and not any('Kop' in r for r in log4 if 'opmaak' in r), log4)
# hoofdprogramma: ESPN-eindstand zonder tweede bron → niets in de wachtrij, exitcode 75 (de workflow probeert het opnieuw)
import json, tempfile
from datetime import timedelta
nu2 = datetime.now(aftrap.TZ) - timedelta(minutes=aftrap.DUUR_MIN + aftrap.WACHT_MIN + 10)
fx2 = {'d': nu2.strftime('%Y-%m-%d'), 't': nu2.strftime('%H:%M'), 'o': 'Jong FC Utrecht', 'h': 1, 'c': 'C', 'n': 'VVV-Venlo - Jong FC Utrecht'}
tmp = tempfile.mkdtemp()
w.DATA, w.WACHTRIJ = os.path.join(tmp, 'data.json'), os.path.join(tmp, 'wijzigingen.json')
json.dump({'matches': [], 'fixtures': [fx2], 'players': [], 'squad': {'s': '2026-2027', 'p': []}}, open(w.DATA, 'w'))
json.dump({'wijzigingen': []}, open(w.WACHTRIJ, 'w'))
w.espn = lambda f: {'thuis': 2, 'uit': 1, 'vvv_thuis': True, 'url': 'espn'}
w.wikipedia = lambda f: None
w.club = lambda f: None
def draai():
    oud = sys.argv; sys.argv = ['wedstrijd_invoeren.py']
    try: w.main(); return 0
    except SystemExit as ex: return ex.code
    finally: sys.argv = oud
eis('main: ESPN zonder tweede bron → exitcode 75', draai() == w.OPNIEUW)
eis('main: zonder tweede bron niets in de wachtrij', json.load(open(w.WACHTRIJ))['wijzigingen'] == [])
w.espn = lambda f: None
eis('main: nog geen ESPN-eindstand → exitcode 75', draai() == w.OPNIEUW)
fx2['d'] = (nu2 - timedelta(hours=aftrap.VERS_UREN + 1)).strftime('%Y-%m-%d'); fx2['t'] = (nu2 - timedelta(hours=aftrap.VERS_UREN + 1)).strftime('%H:%M')
json.dump({'matches': [], 'fixtures': [fx2], 'players': [], 'squad': {'s': '2026-2027', 'p': []}}, open(w.DATA, 'w'))
eis('main: buiten het verse venster → geen extra pogingen (exitcode 0)', draai() == 0)
sys.exit(1 if fouten else 0)
