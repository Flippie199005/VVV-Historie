import json, re, collections
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo
D = json.load(open('site/data.json')); MED = json.load(open('site/media.json'))
M, P, ST = D['matches'], D['players'], D['staff']
TY = D['types']
def season(m):
    if m.get('s'): return m['s']
    y, mo = int(m['d'][:4]), int(m['d'][5:7])
    return f'{y}-{y+1}' if mo >= 7 else f'{y-1}-{y}'
def name(m):
    if m.get('n'): return m['n']
    return ('VVV-Venlo - ' + m['o']) if m['h'] else (m['o'] + ' - VVV-Venlo')
def fd(s): return f'{int(s[8:10])}-{int(s[5:7])}-{s[:4]}' if s and len(s) == 10 else (s or '')
OFF = [m for m in M if m['c'] in 'CBPE']
FR = [m for m in M if m['c'] == 'V']
# player apps
apps = collections.Counter(); first = {}; last = {}
for m in OFF:
    for l in m.get('lu', []):
        apps[l[0]] += 1; first.setdefault(l[0], season(m)); last[l[0]] = season(m)
F = Font(name='Arial', size=10); FB = Font(name='Arial', size=10, bold=True); FH = Font(name='Arial', size=10, bold=True, color='000000')
HF = PatternFill('solid', fgColor='FDE100'); YF = PatternFill('solid', fgColor='FDE100')
wb = Workbook()
def sheet(title, headers, rows, widths, tname):
    ws = wb.create_sheet(title)
    ws.append(headers)
    for r in rows: ws.append(r)
    for c in ws[1]: c.font = FH; c.fill = HF; c.alignment = Alignment(vertical='center')
    for row in ws.iter_rows(min_row=2):
        for c in row: c.font = F
    for i, w in enumerate(widths, 1): ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = 'A2'
    ws.auto_filter.ref = f'A1:{get_column_letter(len(headers))}{len(rows)+1}'
    ws.row_dimensions[1].height = 30
    for c in ws[1]: c.alignment = Alignment(vertical='center', wrap_text=True)
    return ws
X = 'ontbreekt'
# --- Spelers
sp = []
for i, p in enumerate(P):
    if not apps[i]: continue
    per = f'{first[i]} t/m {last[i]}'
    if not p['b']: sp.append([p['n'], 'Geboortedatum', apps[i], per, 'Hoog', 'Krantenarchief (Delpher), Wikipedia, familie/oud-spelersvereniging'])
    if p.get('dd') == '': sp.append([p['n'], 'Overlijdensdatum (wel bekend dát hij overleden is)', apps[i], per, 'Middel', 'Overlijdensadvertenties (Delpher, online-familieberichten)'])
    if p['b'] and p['b'] < '1940' and p.get('dd') is None:
        sp.append([p['n'], f"Controleren of nog in leven (geboren {fd(p['b'])}, geen overlijdensdatum)", apps[i], per, 'Laag', 'Online-familieberichten, oud-spelersvereniging'])
sp.sort(key=lambda r: ({'Hoog': 0, 'Middel': 1, 'Laag': 2}[r[4]], r[0]))
# --- Officiële wedstrijden
wr = []
cardsmiss = 0
for m in OFF:
    lu = m.get('lu', []); ev = m.get('ev') or []
    flags = []
    no_lu = not lu
    vg = [e for e in ev if e.get('v')]
    no_sc = m['gf'] > 0 and len(vg) < m['gf']
    no_min = bool(ev) and any(not e.get('m') for e in ev) or (m['gf'] + m['ga'] > 0 and not ev and bool(m.get('raw')))
    no_ev_any = (m['gf'] + m['ga'] > 0) and not ev and not m.get('raw')
    no_att = not m.get('a')
    no_tr = not m.get('tr')
    hascard = any(len(l) > 4 and (l[3] or l[4]) for l in lu)
    no_cd = hascard and not m.get('cd')
    subs_unk = sum(1 for l in lu if len(l) > 5 and re.search(r'[IU](?!\d)', str(l[5])))
    row = [m['d'], season(m), TY[m['c']], name(m), f"{m['gf']}-{m['ga']}" if m['h'] else f"{m['ga']}-{m['gf']}",
           X if no_lu else '', X if (no_sc or no_ev_any) else '', X if (no_min or no_ev_any) else '', X if no_att else '', X if no_tr else '',
           X if no_cd else '', subs_unk or '']
    if any(row[5:]): wr.append(row)
wr.sort(key=lambda r: r[0])
for r in wr: r[0] = fd(r[0])
# --- Oefenduels per seizoen
fs = collections.OrderedDict()
for m in sorted(FR, key=lambda m: m['d']):
    s = season(m); r = fs.setdefault(s, [s, 0, 0, 0, 0])
    r[1] += 1; r[2] += 0 if m.get('lu') else 1; r[3] += 1 if (m['gf'] > 0 and not m.get('ev')) else 0; r[4] += 0 if m.get('a') else 1
fr = [r for r in fs.values()]
# --- Trainers & bestuur
SPN = collections.defaultdict(list)
for x in ST: SPN[x['n']].append(x)
trn = sorted({m['tr'] for m in OFF if m.get('tr')})
tb = []
fmap = {'T': 'Trainer', 'Z': 'Voorzitter', 'B': 'Bestuur & management'}
for n in trn:
    rec = next((x for x in SPN.get(n, []) if x['f'] == 'T'), None)
    if not rec: tb.append([n, 'Trainer', 'Geen persoonsgegevens (geboortedatum, land)', 'Hoog']); continue
    if not rec.get('b') and not rec.get('by'): tb.append([n, 'Trainer', 'Geboortedatum', 'Hoog'])
    if not rec.get('l'): tb.append([n, 'Trainer', 'Nationaliteit', 'Laag'])
for x in ST:
    if x['f'] == 'T': continue
    if not x.get('b') and not x.get('by'): tb.append([x['n'], fmap.get(x['f'], x['f']), 'Geboortedatum', 'Middel'])
    if not x['s']: tb.append([x['n'], fmap.get(x['f'], x['f']), 'Periode / seizoenen in functie', 'Middel'])
tb.sort(key=lambda r: ({'Hoog': 0, 'Middel': 1, 'Laag': 2}[r[3]], r[1], r[0]))
# --- Clubs
LAL = {'AZ Alkmaar': 'AZ', 'AFC Ajax': 'Ajax', 'Heerenveen': 'SC Heerenveen', 'Sc Heerenveen': 'SC Heerenveen', 'sc Heerenveen': 'SC Heerenveen', 'Cambuur Leeuwarden': 'SC Cambuur', 'SC Cambuur-Leeuwarden': 'SC Cambuur', 'Stormvogels Telstar': 'Telstar'}
logos = set(MED['clubs'])
def haslogo(n):
    return n in logos or LAL.get(n) in logos or (n.startswith('Jong ') and n[5:] in logos)
opp = collections.Counter(m['o'] for m in OFF)
cl = []
for n, k in sorted(opp.items(), key=lambda x: -x[1]):
    meta = D['clubs'].get(n, ['', '?'])
    miss = []
    if meta[1] == '?' or not meta[1]: miss.append('bestaat de club nog?')
    if not meta[0]: miss.append('land')
    lg = haslogo(n)
    cl.append([n, k, meta[0], {'b': 'ja', 'o': 'nee', '?': 'onbekend'}.get(meta[1], 'onbekend'), 'ja' if lg else X, 'ja' if (n in D['ccol'] or n.replace('Jong ', '') in D['ccol']) else '', '; '.join(miss)])
cl = [r for r in cl if r[4] == X or r[6]]
# --- Seizoenen
ssn = sorted({season(m) for m in OFF})
se = []
for s in ssn:
    miss = []
    if s not in D['tables']: miss.append('eindstand competitie')
    if s not in D['levels']: miss.append('niveau/klasse')
    if not any(season(m) == s for m in FR): miss.append('geen oefenduels bekend')
    if miss: se.append([s, '; '.join(miss)])
# --- Overzicht
ws = wb.active; ws.title = 'Overzicht'
ws['A1'] = 'Historie VVV-Venlo — wat nog uitgezocht moet worden'; ws['A1'].font = Font(name='Arial', size=14, bold=True)
ws['A2'] = 'Stand van de gegevens op 30-11-2026. De aantallen tellen automatisch mee als je regels op de andere tabbladen weghaalt of afvinkt.'; ws['A2'].font = F
hdr = ['Onderdeel', 'Wat ontbreekt', 'Aantal', 'Prioriteit', 'Mogelijke bron']
ws.append([]); ws.append(hdr)
for c in ws[4]: c.font = FH; c.fill = HF
n_wr = len(wr) + 1
lines = [
 ('Spelers', 'Geboortedatum onbekend', '=COUNTIF(Spelers!B:B,"Geboortedatum")', 'Hoog', 'Delpher-krantenarchief, Wikipedia, oud-spelers'),
 ('Spelers', 'Overleden, maar datum onbekend', '=COUNTIF(Spelers!B:B,"Overlijdensdatum*")', 'Middel', 'Overlijdensadvertenties'),
 ('Spelers', 'Geboren vóór 1940 zonder overlijdensinfo (controleren)', '=COUNTIF(Spelers!B:B,"Controleren*")', 'Laag', 'Familieberichten, oud-spelersvereniging'),
 ('Officiële wedstrijden', 'Opstelling ontbreekt', f'=COUNTIF(Wedstrijden!F2:F{n_wr},"{X}")', 'Hoog', 'Wedstrijdverslagen in Venlose kranten, clubarchief'),
 ('Officiële wedstrijden', 'Doelpuntenmakers (deels) onbekend', f'=COUNTIF(Wedstrijden!G2:G{n_wr},"{X}")', 'Hoog', 'Krantenverslagen (Delpher)'),
 ('Officiële wedstrijden', 'Doelpuntminuten / scoreverloop onbekend', f'=COUNTIF(Wedstrijden!H2:H{n_wr},"{X}")', 'Middel', 'Krantenverslagen'),
 ('Officiële wedstrijden', 'Toeschouwersaantal onbekend', f'=COUNTIF(Wedstrijden!I2:I{n_wr},"{X}")', 'Middel', 'Krantenverslagen, clubarchief'),
 ('Officiële wedstrijden', 'Trainer onbekend', f'=COUNTIF(Wedstrijden!J2:J{n_wr},"{X}")', 'Middel', 'Clubarchief, seizoensoverzichten'),
 ('Officiële wedstrijden', 'Kaarten bekend, maar zonder minuut', f'=COUNTIF(Wedstrijden!K2:K{n_wr},"{X}")', 'Laag', 'Krantenverslagen (vóór ±2007 vrijwel niet online)'),
 ('Officiële wedstrijden', 'Spelers met onbekende wisselminuut', f'=SUM(Wedstrijden!L2:L{n_wr})', 'Laag', 'Krantenverslagen'),
 ('Oefenduels', 'Opstelling ontbreekt', f'=SUM(Oefenduels!C2:C{len(fr)+1})', 'Laag', 'Krantenverslagen'),
 ('Oefenduels', 'Doelpuntenmakers ontbreken', f'=SUM(Oefenduels!D2:D{len(fr)+1})', 'Laag', 'Krantenverslagen'),
 ('Oefenduels', 'Toeschouwers ontbreken', f'=SUM(Oefenduels!E2:E{len(fr)+1})', 'Laag', 'Krantenverslagen'),
 ('Trainers & bestuur', 'Persoonsgegevens / periode', f'=COUNTA(\'Trainers & bestuur\'!A2:A{len(tb)+1})', 'Middel', 'Clubarchief, jubileumboeken'),
 ('Clubs', 'Logo ontbreekt (officiële tegenstanders)', f'=COUNTIF(Clubs!E2:E{len(cl)+1},"{X}")', 'Middel', 'Zelf aanleveren (SVG/PNG)'),
 ('Clubs', 'Onbekend of club nog bestaat', f'=COUNTIF(Clubs!G2:G{len(cl)+1},"*bestaat*")', 'Laag', 'Wikipedia, KNVB-verenigingszoeker'),
 ('Seizoenen', 'Eindstand of niveau ontbreekt', (f'=COUNTA(Seizoenen!A2:A{len(se)+1})' if se else 0), 'Middel', 'RSSSF, krantenarchief'),
 ('Foto\'s', 'Nog geen foto\'s gekoppeld aan spelers en wedstrijden', 'n.v.t.', 'Middel', 'Eigen OneDrive-collectie (media.json)'),
]
for r in lines: ws.append(list(r))
for row in ws.iter_rows(min_row=5, max_row=4 + len(lines)):
    for c in row: c.font = F
    row[2].alignment = Alignment(horizontal='right')
for i, w in enumerate([24, 52, 10, 11, 48], 1): ws.column_dimensions[get_column_letter(i)].width = w
r0 = 6 + len(lines)
ws.cell(r0, 1, 'Toelichting').font = FB
notes = ['Officieel = competitie, KNVB-beker, play-offs/nacompetitie en Intertoto.',
         'Tabblad Wedstrijden: alleen duels waar iets ontbreekt; "ontbreekt" = nog uitzoeken.',
         'Spelers: alleen spelers met minstens één officieel duel.',
         'Controleren of nog in leven: geen overlijdensdatum betekent niet dat iemand nog leeft.']
for j, t in enumerate(notes): ws.cell(r0 + 1 + j, 1, t).font = F
sheet('Spelers', ['Speler', 'Wat ontbreekt', 'Officiële duels', 'Periode', 'Prioriteit', 'Mogelijke bron'], sp, [28, 52, 14, 24, 11, 50], 'tSpelers')
sheet('Wedstrijden', ['Datum', 'Seizoen', 'Soort', 'Wedstrijd', 'Uitslag', 'Opstelling', 'Doelpuntmakers', 'Doelpuntminuten', 'Toeschouwers', 'Trainer', 'Kaartminuten', 'Onbekende wisselminuten (aantal)'], wr, [11, 11, 22, 40, 8, 11, 14, 15, 13, 10, 13, 16], 'tWedstrijden')
sheet('Oefenduels', ['Seizoen', 'Oefenduels', 'Zonder opstelling', 'Zonder doelpuntmakers', 'Zonder toeschouwers'], fr, [12, 12, 17, 21, 19], 'tOefen')
sheet('Trainers & bestuur', ['Naam', 'Functie', 'Wat ontbreekt', 'Prioriteit'], tb, [28, 22, 44, 11], 'tStaf')
sheet('Clubs', ['Club', 'Officiële duels', 'Land', 'Bestaat nog', 'Logo', 'Clubkleuren bekend', 'Uit te zoeken'], cl, [30, 15, 16, 12, 11, 18, 30], 'tClubs')
sheet('Seizoenen', ['Seizoen', 'Wat ontbreekt'], se or [['—', 'niets']], [12, 50], 'tSeizoenen')
wb.save('out/VVV-historie_uitzoeklijst.xlsx')
print(len(sp), len(wr), len(fr), len(tb), len(cl), len(se))
