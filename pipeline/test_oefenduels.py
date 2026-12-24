"""Test van oefenduels_invoeren.py op de opgeslagen Wikipedia-pagina van 2026/27 (geen netwerk)."""
import copy, json, os, sys
from datetime import datetime
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import oefenduels_invoeren as oi, wedstrijd_invoeren as wi

fouten = []
def eis(naam, ok, info=''):
    print(('ok   ' if ok else 'FOUT ') + naam + ('' if ok else f'  ({info})'))
    if not ok: fouten.append(naam)

PAD = os.path.join(HERE, 'wikipedia', 'VVV-Venlo in het seizoen 2026_27.txt')
tekst = open(PAD, encoding='utf-8').read()
url = tekst.split('\n', 1)[0].replace('# bron: ', '').strip()
tab = oi.oefentabel(tekst)
eis('oefentabel: negen oefenduels van het eerste elftal (niet de competitie, niet O21)', len(tab) == 9, len(tab))
eis('oefentabel: tegenstander zonder vlag, thuis/uit', [oi.tegenstander(p) for p in tab][:3] ==
    [('Borussia Mönchengladbach U23', True), ('VfL Bochum U23', True), ('De Treffers', False)], [oi.tegenstander(p) for p in tab][:3])
eis('oefentabel: aanvangstijd uit de datumregel', oi.aanvang(tab[0]) == '12:00' and oi.aanvang(tab[-1]) is None)
eis('oefentabel: pagina zonder sectie geeft niets', oi.oefentabel('== Wedstrijden ==\n{{Tabel voetbalwedstrijd\n| datum = 1 juli 2026\n}}') == [])

d = json.load(open(os.path.join(HERE, '..', 'site', 'data.json'), encoding='utf-8'))
d['matches'] = [m for m in d['matches'] if not (m['d'] == '2026-11-23' and m['c'] == 'V')]
TZ = wi.TZ
nu = datetime(2026, 12, 24, 10, 0, tzinfo=TZ)
items = oi.voorstellen(d, {'wijzigingen': []}, tekst, url, nu, club=lambda f: None, nr=100)
eis('alleen Wikipedia: alleen het ontbrekende duel (MVV 23-11-2026) als voorstel', [(x['doel'], x['status']) for x in items]
    == [('2026-11-23|MVV Maastricht', 'voorstel')], [(x['doel'], x['status']) for x in items])
v = items[0]['velden'] if items else {}
eis('voorstel: c V, thuis, 2-0, geen toeschouwers bij 0 (achter gesloten deuren)', {k: v.get(k) for k in ('c', 'h', 'gf', 'ga', 'a')}
    == {'c': 'V', 'h': 1, 'gf': 2, 'ga': 0, 'a': None}, v)
eis('voorstel: id doorgenummerd, bron Wikipedia, door automatisch', items and items[0]['id'] == 'w0101'
    and items[0]['bronnen'][0]['naam'].startswith('Wikipedia') and items[0]['door'].startswith('automatisch'))

rij = {'wijzigingen': [dict(items[0], status='afgewezen')]}
eis('afgewezen voorstel komt niet terug', oi.voorstellen(d, rij, tekst, url, nu, club=lambda f: None) == [])
eis('vóór de invoertijd (op de speeldag om 20:00) niets', oi.voorstellen(d, {'wijzigingen': []}, tekst, url,
    datetime(2026, 11, 23, 20, 0, tzinfo=TZ), club=lambda f: None) == [])

def club(fix):
    return {'bron': 'vvv-venlo.nl', 'url': 'https://www.vvv-venlo.nl/nieuws/x', 'titel': 'VVV wint oefenduel', 'thuis': 2, 'uit': 0,
            'vvv_thuis': True, 'ht': (1, 0), 'a': None, 'rf': None, 'goals': [], 'kaarten': [], 'wissels': [], 'basis': [], 'bank': []}
gevraagd = []
it2 = oi.voorstellen(d, {'wijzigingen': []}, tekst, url, datetime(2026, 11, 24, 10, 0, tzinfo=TZ), club=lambda f: gevraagd.append(f) or club(f))
eis('Wikipedia + clubverslag: ingevoerd (status nieuw) met twee bronnen', [(x['status'], len(x['bronnen'])) for x in it2] == [('nieuw', 2)], it2)
eis('Wikipedia + clubverslag: clubverslag alleen gezocht voor recente duels', [f['d'] for f in gevraagd] == ['2026-11-23'], gevraagd)
fout_club = lambda f: dict(club(f), thuis=1)
it3 = oi.voorstellen(d, {'wijzigingen': []}, tekst, url, datetime(2026, 11, 24, 10, 0, tzinfo=TZ), club=fout_club)
eis('clubverslag met een andere uitslag: genegeerd, dan voorstel', [x['status'] for x in it3] == ['voorstel'], it3)
eis('bestaand duel met een andere schrijfwijze telt als bekend', oi.bekend({'matches': [{'d': '2026-07-18', 'o': 'Oud-Heverlee Leuven U23', 'c': 'V'}]},
    {'wijzigingen': []}, '2026-07-18', 'OH Leuven U23'))

print('\n' + ('alles ok' if not fouten else f'{len(fouten)} fout(en)'))
sys.exit(1 if fouten else 0)
