"""Tests voor overlijden.py (chat C): overlijdensjaar zonder volledige datum (dj); geen netwerk."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import overlijden as o

fout = 0
def ok(c, t):
    global fout
    print(('ok   ' if c else 'FOUT ') + t)
    fout += not c

def stopt(f, *a):
    try: f(*a)
    except SystemExit as e: return str(e)
    return None

# testgeval (geen echte persoon): alleen een overlijdensjaar uit personen_extra.json
p = {'id': 'test-persoon', 'n': 'Test Persoon', 'b': '1914-03-02', 'dd': ''}
o.zet_jaar(p, {'dj': '1976-05', 'dp': 'Amsterdam', 'bronnen': [{'naam': 'Het Parool'}]}, 'Het Parool')
ok(p['dj'] == '1976-05' and p['ds'] == 'Het Parool' and not p['dd'], 'dj gezet met bron in ds, dd blijft leeg')
ok(o.is_overleden(p) and o.fout_in(p) is None, 'met alleen dj geldt de persoon als overleden, zonder fout')
ok(o.is_overleden({'dd': '1994-05-03'}) and not o.is_overleden({'dd': '', 'b': '1950-01-01'}), 'dd telt als overleden, lege dd niet')

# validatie
ok('samen met dd' in (o.fout_in({'dj': '1976', 'dd': '1976-05-18', 'ds': 'x'}) or ''), 'dj samen met dd is een fout')
ok(o.fout_in({'dj': '1976', 'ds': 'x'}) is None and o.fout_in({'dj': '1976-12', 'ds': 'x'}) is None, 'dj als "JJJJ" en als "JJJJ-MM" is goed')
ok(all('JJJJ-MM' in (o.fout_in({'dj': x, 'ds': 'x'}) or '') for x in (1976, '76', '1976-13', '1976-5', '1976-05-18')),
   'dj moet tekst "JJJJ" of "JJJJ-MM" zijn (geen getal, geen volledige datum)')
ok('geboortedatum' in (o.fout_in({'dj': '1900', 'b': '1914-03-02', 'ds': 'x'}) or ''), 'dj voor het geboortejaar is een fout')
ok('geboortedatum' in (o.fout_in({'dj': '1914-02', 'b': '1914-03-02', 'ds': 'x'}) or '') and o.fout_in({'dj': '1914-03', 'b': '1914-03-02', 'ds': 'x'}) is None,
   'dj-maand voor de geboortemaand is een fout, dezelfde maand niet')
ok('zet in ds' in (stopt(o.zet_jaar, {'id': 'x'}, {'dj': '1976-05', 'bronnen': [{'naam': 'Akte'}, {'naam': 'Het Parool'}]}, 'Akte') or ''),
   'meer bronnen zonder ds: stoppen (anders wordt de eerste bron ten onrechte de bron van de sterfdatum)')
q = {'id': 'x'}; o.zet_jaar(q, {'dj': '1976-05', 'ds': 'Het Parool', 'bronnen': [{'naam': 'Akte'}, {'naam': 'Het Parool'}]}, 'Akte')
ok(q.get('ds') == 'Het Parool', 'ds uit personen_extra wijst de bron van de sterfdatum aan')
ok('zonder bron' in (o.fout_in({'dj': '1976'}) or ''), 'dj zonder bron is een fout')
ok('al een overlijdensdatum' in (stopt(o.zet_jaar, {'id': 'x', 'dd': '1976-05-18'}, {'dj': '1976'}, 'b') or ''), 'bestaande dd: dj niet aanvullen maar stoppen')
ok('tegelijk' in (stopt(o.zet_jaar, {'id': 'x'}, {'dj': '1976', 'dd': '1976-05-18'}, 'b') or ''), 'dd en dj tegelijk in personen_extra: stoppen')
ok('wijkt af' in (stopt(o.zet_jaar, {'id': 'x', 'dj': 1975, 'ds': 'b'}, {'dj': '1976'}, 'b') or ''), 'ander overlijdensjaar: stoppen')
q = {'id': 'x'}; o.zet_jaar(q, {'naam': 'X'}, 'b')
ok('dj' not in q, 'zonder dj verandert er niets')

# beheerscherm: een volledige datum vervangt het jaar
r = {'id': 'x', 'dj': '1976-05', 'ds': 'Het Parool', 'dd': '1976-05-18'}; o.na_volledige_datum(r)
ok('dj' not in r and r['dd'] == '1976-05-18', 'volledige dd uit het beheerscherm vervangt dj')

# vermoedelijk overleden: zonder dd/dj 110 jaar of ouder (los van de data)
from datetime import date
P = date(2026, 12, 29)
ok(o.geldt_als_overleden({'b': '1902-04-11', 'dd': ''}, P) and o.geldt_als_overleden({'b': '1890-10-25'}, P), 'geboren 1890/1902, geen sterfdatum: vermoedelijk overleden')
ok(o.geldt_als_overleden({'b': '1916-12-29'}, P) and not o.geldt_als_overleden({'b': '1916-12-30'}, P), 'grens: op de 110e verjaardag wel, de dag ervoor niet')
ok(not o.geldt_als_overleden({'b': '1950-01-01'}, P) and not o.geldt_als_overleden({'b': ''}, P) and not o.geldt_als_overleden({'b': '1890'}, P),
   'jonger dan 110 of zonder volledige geboortedatum: niet')
ok(o.geldt_als_overleden({'b': '1980-01-01', 'dd': '2020-01-01'}, P) and o.geldt_als_overleden({'b': '1916-01-25', 'dj': '1976-05', 'ds': 'x'}, P), 'dd of dj blijft overleden')
ok(not o.is_overleden({'b': '1890-10-25'}), 'is_overleden (data.json, kruisje) blijft alleen dd/dj')

# gebouwde data (als die er is): nergens dj samen met dd, overal een geldige "JJJJ" of "JJJJ-MM"; week.json markeert dj als overleden
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
if os.path.exists(os.path.join(root, 'data.json')):
    d = json.load(open(os.path.join(root, 'data.json'), encoding='utf-8'))
    pp = d['players'] + d.get('staff', [])
    ok(all(o.fout_in(x) is None for x in pp), 'data.json: alle overlijdensjaren (dj) geldig')
    st = json.load(open(os.path.join(root, 'stats.json'), encoding='utf-8'))
    ok(not any(x.get('dj') and x['id'] in st.get('overlijdensleeftijd', {}) for x in pp), 'stats.json: geen exacte leeftijd bij overlijden met alleen dj')
    wk = json.load(open(os.path.join(root, 'week.json'), encoding='utf-8'))
    met_dj = {x['id'] for x in pp if x.get('dj')}
    ok(all(x.get('overleden') for x in wk.get('jarigen', []) + wk.get('jarigen_nu', []) if x['id'] in met_dj), 'week.json: jarigen met dj staan als overleden')
    oud = {x['id'] for x in pp if not o.is_overleden(x) and (o.zou_zijn(x, date.today()) or 0) >= o.VERMOEDELIJK_OVERLEDEN + 1}
    ok(all(x.get('overleden') for x in wk.get('jarigen', []) + wk.get('jarigen_nu', []) if x['id'] in oud), 'week.json: jarigen van 111+ zonder sterfdatum staan als overleden')

print(f"{'FOUT' if fout else 'ok'}: test_overlijden.py, {fout} fout(en)")
sys.exit(1 if fout else 0)
