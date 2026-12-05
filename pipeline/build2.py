import sys, collections
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

sys.argv = ['compare.py'] + sys.argv[1:]
exec(open('compare.py').read().split("if __name__")[0])

SRC = 'base_v1.xlsx'
exec(open('wf3.py').read())
judge, confirm_att, confirm_sv, WF = setup(H, TM, same_person, surname, parse_sv, norm)
OORDEEL_PRIO = {'Site klopt': 'laag', 'Geen verschil': 'laag', 'Beide komen': 'laag'}
for a in afw:
    a['wf'], a['oordeel'] = judge(a)
    if a['oordeel'].startswith(('Site klopt', 'Geen verschil', 'Beide komen')):
        a['prio'] = 'laag'
    elif a['oordeel'].startswith(('Transfermarkt klopt', 'Gebruik voetbal.com')) and a['prio'] == 'laag':
        a['prio'] = 'middel'
for a in aan_tsch: a['wfc'] = confirm_att(a)
for a in aan_sv: a['wfc'] = confirm_sv(a)
OUT = 'VVV_historie_controle_aanvullingen.xlsx'
wb = load_workbook(SRC)
for name in ['Afwijkingen', 'Toeschouwers verschil', 'Toeschouwers aanvullen', 'Scoreverloop aanvullen', 'Kaarten aanvullen', 'Niet gekoppeld']:
    if name in wb.sheetnames: del wb[name]

F = 'Arial'
HDR = Font(name=F, bold=True, color='FFFFFF'); HFILL = PatternFill('solid', fgColor='1F3864'); BODY = Font(name=F)
LINK = Font(name=F, color='0563C1', underline='single')
PRIO_FILL = {'hoog': PatternFill('solid', fgColor='F8CBAD'), 'middel': PatternFill('solid', fgColor='FFF2CC'), 'laag': None}

def sheet(name, headers, rows, widths, date_cols=(), link_cols=(), wrap_cols=(), table=True, prio_col=None):
    ws = wb.create_sheet(name)
    ws.append(headers)
    for c in range(1, len(headers) + 1):
        x = ws.cell(1, c); x.font = HDR; x.fill = HFILL; x.alignment = Alignment(wrap_text=True, vertical='center')
    for r in rows: ws.append(r)
    for row in ws.iter_rows(min_row=2):
        for j, c in enumerate(row):
            c.font = BODY
            if j in date_cols: c.number_format = 'd-m-yyyy'
            if j in wrap_cols: c.alignment = Alignment(wrap_text=True, vertical='top')
            if j in link_cols and c.value:
                c.hyperlink = c.value; c.font = LINK
        if prio_col is not None:
            f = PRIO_FILL.get(row[prio_col].value)
            if f: row[prio_col].fill = f
    for i, w in enumerate(widths, 1): ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = 'A2'; ws.row_dimensions[1].height = 30
    if table and rows:
        t = Table(displayName=name.replace(' ', '_'), ref=f"A1:{get_column_letter(len(headers))}{len(rows)+1}")
        t.tableStyleInfo = TableStyleInfo(name='TableStyleLight9', showRowStripes=True); ws.add_table(t)
    return ws

PO = {'hoog': 0, 'middel': 1, 'laag': 2}
for a in afw:
    if a['cat'] == 'Datum' and str(a['datum']) == '2006-02-13':
        a['note'] += ' | Gecontroleerd: worldfootball.net geeft ook 13-02-2006 -> site klopt, Transfermarkt fout'; a['prio'] = 'laag'
A = [a for a in afw if a['cat'] != 'Toeschouwers']
A.sort(key=lambda a: (PO[a['prio']], a['cat'], a['datum']))
ws_a = sheet('Afwijkingen',
      ['Prioriteit', 'Categorie', 'Seizoen', 'Datum', 'Wedstrijd (site)', 'Uitslag site', 'Op historiesite', 'Transfermarkt', 'voetbal.com (3e bron)', 'Oordeel', 'Toelichting', 'Link historiesite', 'Link Transfermarkt', 'Afgehandeld? (ja/nee)'],
      [[a['prio'], a['cat'], a['seizoen'], a['datum'], a['wedstrijd'], a['uitslag'], str(a['site']), str(a['tmv']), a['wf'], a['oordeel'], a['note'], a['link'], a.get('tm', ''), ''] for a in A],
      [10, 18, 11, 11, 30, 9, 40, 40, 40, 30, 45, 30, 30, 12], date_cols=(3,), link_cols=(11, 12), wrap_cols=(6, 7, 8, 9, 10), prio_col=0)
GREEN = PatternFill('solid', fgColor='E2EFDA'); ORANGE = PatternFill('solid', fgColor='FCE4D6')
for row in ws_a.iter_rows(min_row=2):
    v = row[9].value or ''
    if v.startswith(('Site klopt', 'Geen verschil', 'Beide komen')): row[9].fill = GREEN
    elif v.startswith(('Transfermarkt klopt', 'Gebruik voetbal.com')): row[9].fill = ORANGE

T = [a for a in afw if a['cat'] == 'Toeschouwers']
T.sort(key=lambda a: a['datum'])
ws = sheet('Toeschouwers verschil',
      ['Seizoen', 'Datum', 'Wedstrijd (site)', 'Toeschouwers site', 'Toeschouwers Transfermarkt', 'Verschil', 'Verschil %', 'voetbal.com (3e bron)', 'Oordeel', 'Link historiesite', 'Link Transfermarkt'],
      [[a['seizoen'], a['datum'], a['wedstrijd'], a['site'], a['tmv'], None, None, a['wf'], a['oordeel'], a['link'], a.get('tm', '')] for a in T],
      [11, 11, 32, 14, 14, 11, 11, 22, 28, 30, 30], date_cols=(1,), link_cols=(9, 10))
for r in range(2, len(T) + 2):
    ws.cell(r, 6).value = f'=D{r}-E{r}'; ws.cell(r, 6).number_format = '#,##0;-#,##0;0'
    ws.cell(r, 7).value = f'=IF(E{r}=0,"",F{r}/E{r})'; ws.cell(r, 7).number_format = '0.0%'
    ws.cell(r, 4).number_format = '#,##0'; ws.cell(r, 5).number_format = '#,##0'

S = sorted(aan_tsch, key=lambda a: a['datum'])
ws = sheet('Toeschouwers aanvullen', ['Seizoen', 'Datum', 'Wedstrijd (site)', 'Uitslag', 'Toeschouwers (Transfermarkt)', 'Controle voetbal.com', 'Link historiesite', 'Link Transfermarkt', 'Ingevoerd? (ja/nee)'],
      [[a['seizoen'], a['datum'], a['wedstrijd'], a['uitslag'], a['tm_att'], a['wfc'], a['link'], a.get('tm', ''), ''] for a in S],
      [11, 11, 32, 9, 16, 26, 30, 30, 12], date_cols=(1,), link_cols=(6, 7))
for r in range(2, len(S) + 2): ws.cell(r, 5).number_format = '#,##0'

SV = sorted(aan_sv, key=lambda a: a['datum'])
sheet('Scoreverloop aanvullen', ['Seizoen', 'Datum', 'Wedstrijd (site)', 'Uitslag', 'Scoreverloop nu op site', 'Scoreverloop Transfermarkt (minuut. speler stand)', 'Controle voetbal.com', 'Link historiesite', 'Link Transfermarkt', 'Ingevoerd? (ja/nee)'],
      [[a['seizoen'], a['datum'], a['wedstrijd'], a['uitslag'], a['site_sv'], a['tm_sv'], a['wfc'], a['link'], a.get('tm', ''), ''] for a in SV],
      [11, 11, 30, 9, 40, 60, 40, 30, 30, 12], date_cols=(1,), link_cols=(7, 8), wrap_cols=(4, 5, 6))

K = sorted(aan_kaart, key=lambda a: a['datum'])
sheet('Kaarten aanvullen', ['Seizoen', 'Datum', 'Wedstrijd (site)', 'Uitslag', 'Kaarten VVV volgens Transfermarkt', 'Link historiesite', 'Link Transfermarkt', 'Ingevoerd? (ja/nee)'],
      [[a['seizoen'], a['datum'], a['wedstrijd'], a['uitslag'], a['tm_kaarten'], a['link'], a.get('tm', ''), ''] for a in K],
      [11, 11, 30, 9, 60, 30, 30, 12], date_cols=(1,), link_cols=(5, 6), wrap_cols=(4,))

loaded_seasons = {h['season'] for h in H}
complete_seasons = loaded_seasons if len(H) >= 2747 else loaded_seasons - {max(loaded_seasons)}
toevoegen_dates = {r[1].date() for r in wb['Toevoegen'].iter_rows(min_row=2, values_only=True) if r[1]}
NG = [['Op historiesite, niet bij Transfermarkt', u['seizoen'], u['datum'], u['wedstrijd'], u['uitslag'], u['type'], u['link'], 'Zie tabblad Corrigeren'] for u in unmatched_h]
for t in unmatched_tm:
    s = f"{t['y']}-{t['y']+1}"
    if s not in complete_seasons: continue
    if t['date'] in toevoegen_dates: continue
    NG.append(['Bij Transfermarkt, niet op historiesite', s, t['date'], f"{t['home']} - {t['away']}", t['res'], t['rnd'],
               f"https://www.transfermarkt.nl/spielbericht/index/spielbericht/{t['id']}",
               'Competitie vóór de fusie KNVB/NBVB; in november 1954 afgebroken en opnieuw gestart (RSSSF). Telt niet mee: site klopt' if t['date'] and t['date'] < date(1954,11,28) else
               ('Niet gespeeld: SC Amersfoort op 15-12-1982 uit de competitie gehaald, resultaten geannuleerd (RSSSF). Site klopt' if t['res'].strip().startswith('-') else '')])
NG.sort(key=lambda r: (r[0], r[2]))
sheet('Niet gekoppeld', ['Soort', 'Seizoen', 'Datum', 'Wedstrijd', 'Uitslag', 'Type/ronde', 'Link', 'Opmerking'], NG, [36, 11, 11, 34, 10, 16, 50, 60], date_cols=(2,), link_cols=(6,), wrap_cols=(7,))

ws4 = wb['Toelichting']
r = ws4.max_row + 2
extra = [("Vergelijking met Transfermarkt (tabbladen Afwijkingen t/m Niet gekoppeld)", True),
 (f"• Alle {len(H)} wedstrijden op de site (1954-55 t/m 2025-26) zijn uitgelezen; {stats['gekoppeld'] + stats['gekoppeld (2e ronde)']} daarvan zijn gekoppeld aan een wedstrijd op Transfermarkt.", False),
 ("• Per wedstrijd vergeleken: datum, thuis/uit, uitslag, toeschouwers, scoreverloop (minuut, speler, stand), VVV-doelpuntenmakers in de opstelling en kaarten van VVV-spelers.", False),
 ("• Kaarten alleen vergeleken in seizoenen waarin Transfermarkt kaarten bijhoudt (ruwweg vanaf eind jaren 80/90).", False),
 ("• Prioriteit: hoog = waarschijnlijk fout (datum, uitslag, thuis/uit, aantal goals); middel = inhoudelijk verschil om na te kijken; laag = vaak spelling of eigen doelpunt.", False),
 ("• Transfermarkt is niet foutloos: bij een verschil is het een signaal om na te kijken (bijv. krantenarchief Delpher), geen automatische correctie.", False),
 ("• Toeschouwersaantallen in de jaren 50-70 zijn vaak schattingen; kleine verschillen zijn daar normaal.", False),
 ("• Uitslagen na strafschoppen: Transfermarkt telt strafschoppen mee in de uitslag; die zijn niet als afwijking gemeld.", False),
 ("• Kaarten: de site noteert een tweede gele kaart als 'geel 2, rood 0'; Transfermarkt is op dezelfde manier geteld.", False),
 ("• Uitslagen: buiten de bekende gevallen (Achilles '29 1968, gestaakte duels 1993 en 2018) komt elke uitslag op de site overeen met Transfermarkt.", False),
 ("• De wedstrijden op het tabblad Toevoegen zijn ook tegen Transfermarkt gelegd: alle 52 kloppen (Almere 2023: TM telt strafschoppen mee).", False),
 ("", False),
 ("Derde bron: voetbal.com (database van worldfootball.net)", True),
 ("• Elke afwijking is ook naast voetbal.com gelegd. Kolom 'Oordeel': Site klopt (groen, geen actie nodig) / Transfermarkt klopt (oranje, site aanpassen) / Onbeslist / Geen 3e bron.", False),
 ("• voetbal.com heeft alle Eredivisie-seizoenen en de Eerste Divisie vanaf ca. 1996; oudere Eerste-Divisieseizoenen ontbreken daar grotendeels.", False),
 ("• Let op: voetbal.com en Transfermarkt zijn niet altijd onafhankelijk van elkaar (deels dezelfde bronnen). 'Transfermarkt klopt' is daarom een sterk signaal, geen bewijs.", False),
 ("• Waar geen derde bron is (vooral 1-daagse datumverschillen in de jaren 60-90): nakijken in krantenarchief Delpher (delpher.nl).", False),
 ("• 1954: Transfermarkt-duels uit sept.-nov. 1954 horen bij de afgebroken competitie van vóór de fusie (RSSSF) en tellen niet mee.", False),
 ("• 1982: SC Amersfoort - FC VVV is nooit gespeeld; Amersfoort werd in december 1982 uit de competitie gehaald.", False)]
for i, (t_, b_) in enumerate(extra):
    ws4.cell(r + i, 1, t_).font = Font(name=F, bold=b_)
wb.save(OUT)
print('afw', len(A), 'tsch verschil', len(T), 'tsch aanvullen', len(S), 'sv', len(SV), 'kaart', len(K), 'niet gekoppeld', len(NG))
