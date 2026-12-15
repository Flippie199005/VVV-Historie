from datetime import date
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo
V="VVV-Venlo"
def link(d,opp): return f"https://historie.vvv-venlo.nl/nl/wedstrijden/{d.strftime('%d-%m-%Y')}/{opp}"
rows=[]  # seizoen,date,type,home,away,score,opm,bron
ESPN="ESPN team results 2025-26 (espn.com/soccer/team/results/_/id/3731/league/NED.2/season/2025), gecontroleerd met fcupdate.nl/keukenkampioendivisie.nl"
# ESPN-weergave was omgedraaid (thuis/uit + score); hier gecorrigeerd
espn=[("2026-04-24","Almere City FC","1-3"),("2026-04-17",None,"0-2","Helmond Sport"),]
# explicit actual fixtures 2025-26 from 3-10-2025 (home, away, score)
s2526=[
("2025-10-03","FC Dordrecht",V,"2-0"),
("2025-10-17",V,"FC Emmen","4-0"),
("2025-10-21",V,"Jong FC Utrecht","0-1"),
("2025-10-24","FC Eindhoven",V,"0-1"),
("2025-10-31",V,"Vitesse","1-2"),
("2025-11-07","Jong AZ",V,"0-2"),
("2025-11-21",V,"Willem II","0-2"),
("2025-11-24","Almere City FC",V,"3-0"),
("2025-11-28",V,"ADO Den Haag","0-3"),
("2025-12-05","RKC Waalwijk",V,"1-2"),
("2025-12-12","FC Den Bosch",V,"0-1"),
("2025-12-19",V,"FC Dordrecht","3-1"),
("2026-01-16",V,"Jong AZ","1-3"),
("2026-01-23","Willem II",V,"2-1"),
("2026-01-26","Roda JC Kerkrade",V,"2-2"),
("2026-02-02","Jong FC Utrecht",V,"2-2"),
("2026-02-07",V,"FC Eindhoven","1-0"),
("2026-02-14","Vitesse",V,"2-2"),
("2026-02-20",V,"TOP Oss","1-1"),
("2026-02-27","ADO Den Haag",V,"1-0"),
("2026-03-06",V,"RKC Waalwijk","0-3"),
("2026-03-13","MVV Maastricht",V,"2-1"),
("2026-03-17",V,"Jong Ajax","0-1"),
("2026-03-20","FC Emmen",V,"2-2"),
("2026-04-03",V,"SC Cambuur","3-0"),
("2026-04-06","Jong PSV",V,"1-0"),
("2026-04-11",V,"De Graafschap","3-3"),
("2026-04-17","Helmond Sport",V,"2-0"),
("2026-04-24",V,"Almere City FC","3-1"),
]
for d,h,a,sc in s2526: rows.append(("2025-2026",d,"Competitie",h,a,sc,"",ESPN))
rows.append(("2025-2026","2025-10-28","KNVB Beker",V,"SC Heerenveen","0-3","1e ronde","ESPN wedstrijd 759209 / Sofascore / VI.nl"))
TOTO="toto.nl uitslagen VVV-Venlo 2026/27 + hollandsevelden.nl, fcupdate.nl, keukenkampioendivisie.nl"
s2627=[
("2026-08-07",V,"Heracles Almelo","3-4"),("2026-08-14","NAC Breda",V,"0-2"),("2026-08-23",V,"De Graafschap","2-1"),
("2026-08-30",V,"FC Emmen","4-0"),("2026-09-04","Helmond Sport",V,"4-2"),("2026-09-11",V,"TOP Oss","3-1"),
("2026-09-18","Jong FC Utrecht",V,"1-3"),("2026-09-26","FC Volendam",V,"3-2"),("2026-10-04",V,"Roda JC Kerkrade","2-0"),
("2026-10-09","Jong Ajax",V,"0-3"),("2026-10-16",V,"Jong AZ","4-4"),("2026-10-24","FC Dordrecht",V,"2-4"),
("2026-10-31","MVV Maastricht",V,"1-2"),("2026-11-06",V,"Jong PSV","1-1"),("2026-11-14",V,"FC Eindhoven","1-2"),
("2026-11-20","FC Den Bosch",V,"1-0"),("2026-12-04","Vitesse",V,"2-3"),
("2026-12-08",V,"RKC Waalwijk","0-3"),("2026-12-11","Almere City FC",V,"6-2")]
for d,h,a,sc in s2627: rows.append(("2026-2027",d,"Competitie",h,a,sc,"",TOTO))
rows.append(("2026-2027","2026-10-28","KNVB Beker",V,"Vitesse","0-2","1e ronde; uitgeschakeld",TOTO))
rows.append(("2022-2023","2023-01-11","KNVB Beker",V,"FC Emmen","2-3","2e ronde","ESPN wedstrijd 655619"))
rows.append(("2022-2023","2023-06-03","Play-offs/Nacompetitie","Almere City FC",V,"1-1","Halve finale return, n.v.; Almere wint 2-0 na strafschoppen","ESPN 669400 / FBref / NOS"))
rows.append(("2023-2024","2023-10-31","KNVB Beker","SC Heerenveen",V,"5-1","1e ronde","ESPN 688311 / voetbalkrant.com"))
for d,h,a,sc in [("1978-05-06","FC VVV","Ferencváros","4-3"),("1978-05-13","FC VVV","Foggia","2-2"),("1978-05-16","Olympique Lyon","FC VVV","1-0"),
                  ("1978-05-20","Foggia","FC VVV","3-0"),("1978-05-23","FC VVV","Olympique Lyon","1-0"),("1978-05-28","Ferencváros","FC VVV","2-1")]:
    rows.append(("1977-1978",d,"Europees voetbal",h,a,sc,"Intertoto 1978, groep 10. Nagaan of de site deze wil opnemen (Intertoto 1960-61 en 1986-88 staan er wel op)","Transfermarkt spielplan 1978"))
rows.append(("1967-1968","1968-06-23","Play-offs/Nacompetitie","Racing Club Heemstede","FC VVV","3-3","Beslissingswedstrijd degradatie, n.v., neutraal terrein (HVC of Vitesse)","Transfermarkt (datum/uitslag) + Wikipedia Eerste Divisie 1967-68"))
rows.append(("1967-1968","1968-06-26","Play-offs/Nacompetitie","FC VVV","Racing Club Heemstede","3-4","Replay n.v., neutraal terrein; VVV degradeert. Transfermarkt noemt VVV als thuisploeg, Wikipedia RCH","Transfermarkt (datum/uitslag) + Wikipedia Eerste Divisie 1967-68"))

# sanity: record 2025-26 league
w=dr=l=gf=ga=0
for r in rows:
    if r[0]=="2025-2026" and r[2]=="Competitie": pass
allc=[("2025-08-08","De Graafschap",V,"3-2"),("2025-08-15",V,"Jong PSV","0-2"),("2025-08-24",V,"Roda JC Kerkrade","3-1"),("2025-08-31","SC Cambuur",V,"3-1"),("2025-09-13",V,"Helmond Sport","2-1"),("2025-09-16","TOP Oss",V,"2-1"),("2025-09-21",V,"MVV Maastricht","1-0"),("2025-09-26","Jong Ajax",V,"2-4"),("2025-09-30",V,"FC Den Bosch","0-1")]+s2526
def rec(lst):
    w=d=l=f=a=0
    for _,h,aw,sc in lst:
        x,y=map(int,sc.split("-")); vf,va=(x,y) if h==V else (y,x); f+=vf;a+=va
        w+=vf>va; d+=vf==va; l+=vf<va
    return w,d,l,f,a
print("2025-26",len(allc),rec(allc)); print("2026-27",len(s2627),rec(s2627))
opps={}
for _,h,a,_s in allc: o=a if h==V else h; opps.setdefault(o,[]).append(h==V)
print({k:v for k,v in opps.items() if sorted(v)!=[False,True]})

wb=Workbook()
F="Arial"; hdr=Font(name=F,bold=True,color="FFFFFF"); hfill=PatternFill("solid",fgColor="1F3864")
body=Font(name=F); yel=PatternFill("solid",fgColor="FFF2CC")
def style_header(ws,ncol):
    for c in range(1,ncol+1):
        x=ws.cell(1,c); x.font=hdr; x.fill=hfill; x.alignment=Alignment(vertical="center",wrap_text=True)
    ws.freeze_panes="A2"; ws.row_dimensions[1].height=30
# Sheet 1
ws=wb.active; ws.title="Toevoegen"
H=["Seizoen","Datum","Competitie (wedstrijdtype)","Thuis","Uit","Uitslag","Opmerking","Verwachte link op historiesite","Bron","Ingevoerd? (ja/nee)"]
ws.append(H); style_header(ws,len(H))
rows.sort(key=lambda r:(r[0],r[1] or "0"))
for r in rows:
    d=date.fromisoformat(r[1]) if r[1] else None
    opp=r[4] if r[3] in (V,"FC VVV") else r[3]
    ws.append([r[0],d,r[2],r[3],r[4],r[5],r[6],link(d,opp) if d else "",r[7],""])
n=ws.max_row
for row in ws.iter_rows(min_row=2,max_row=n):
    for c in row: c.font=body
    row[1].number_format="d-m-yyyy"; row[5].number_format="@"
    row[9].fill=yel
    if not row[1].value:
        for c in row[:7]: c.fill=PatternFill("solid",fgColor="FCE4D6")
widths=[11,11,22,22,22,8,48,62,48,14]
for i,wd in enumerate(widths,1): ws.column_dimensions[get_column_letter(i)].width=wd
t=Table(displayName="Toevoegen",ref=f"A1:J{n}"); t.tableStyleInfo=TableStyleInfo(name="TableStyleLight9",showRowStripes=True); ws.add_table(t)
ws[f"L1"]="Telling"; ws["L1"].font=Font(name=F,bold=True)
labels=[("Totaal toe te voegen",f'=COUNTA(A2:A{n})'),("w.v. 2025-2026",f'=COUNTIF(A2:A{n},"2025-2026")'),("w.v. 2026-2027",f'=COUNTIF(A2:A{n},"2026-2027")'),("Overige seizoenen",f'=L3-L4-L5'),("Al ingevoerd",f'=COUNTIF(J2:J{n},"ja")'),("Nog in te voeren",f'=L3-L7')]
labels=[("Totaal toe te voegen",f'=COUNTA(A2:A{n})'),("w.v. 2025-2026",f'=COUNTIF(A2:A{n},"2025-2026")'),("w.v. 2026-2027",f'=COUNTIF(A2:A{n},"2026-2027")'),("Overige seizoenen",'=M2-M3-M4'),("Al ingevoerd",f'=COUNTIF(J2:J{n},"ja")'),("Nog in te voeren",'=M2-M6')]
for i,(lab,f) in enumerate(labels,2):
    ws.cell(i,12,lab).font=body; ws.cell(i,13,f).font=body
ws.column_dimensions["L"].width=22
ws.cell(9,12,"Geel = invullen na invoeren. Oranje regel = datum nog onbekend.").font=Font(name=F,italic=True,size=9)

# Sheet 2 corrections
ws2=wb.create_sheet("Corrigeren")
H2=["Seizoen","Datum","Wedstrijd zoals op site","Uitslag op site","Probleem","Voorstel","Effect op seizoensbalans","Bron"]
ws2.append(H2); style_header(ws2,len(H2))
corr=[
("2018-2019",date(2018,11,4),"Feyenoord - VVV-Venlo","0-0","Wedstrijd werd na enkele minuten gestaakt (lichtmasten uitgevallen) en op 6-12-2018 opnieuw gespeeld (4-1, staat ook op de site). Nu telt Feyenoord uit 2x mee als competitieduel.","Verwijderen als competitieduel, of wedstrijdtype wijzigen naar 'gestaakt' zodat hij niet meetelt.","Site: 11W 9G 15V 47-63 → correct 11W 8G 15V 47-63","Sporza 4-11-2018; VI.nl; Sportsmole/worldfootball (6-12-2018)"),
("1992-1993",date(1993,5,9),"SC Heracles - VVV","0-1","Gestaakt na de eerste helft bij 0-1 en later uitgespeeld; het uitgespeelde duel (12-5-1993, 0-2) staat er ook. Heracles uit telt nu 2x mee.","Verwijderen als apart duel of markeren als gestaakt.","Site: 25W 2G 8V 85-46 → officieel 24W 2G 8V 84-46 (50 pnt)","RSSSF ned93 (eindstand + notitie gestaakte wedstrijd)"),
("1967-1968",date(1968,1,21),"Achilles '29 - FC VVV","0-0","Staat als 'Competitie', maar Achilles '29 speelde in 1967-68 niet in de Eerste Divisie (19 clubs, 36 duels). Zonder dit duel klopt de VVV-balans precies met de officiële eindstand. Matchpagina vermeldt al 'goal telt niet mee'.","Wedstrijdtype wijzigen (oefen-/andere wedstrijd) na controle in archief.","Site 37 competitieduels → 36; balans 9W 5G 22V 47-81 klopt dan","Wikipedia/RSSSF Eerste Divisie 1967-68"),
("1967-1968",None,"–","–","Twee beslissingswedstrijden tegen degradatie vs Racing Club Heemstede ontbreken (23-6-1968 3-3 n.v. en replay 26-6-1968 3-4 n.v.).","Toevoegen (zie tabblad Toevoegen).","+2 nacompetitieduels","Wikipedia Eerste Divisie 1967-68"),
("2025-2026",None,"Seizoenspagina","–","Eindstand toont 'Het seizoen is nog niet ten einde'; slechts 9 van 38 competitieduels ingevoerd.","Overige 29 duels + beker toevoegen; eindstand invullen.","Eindbalans: 13W 6G 19V 50-58, 45 punten","ESPN eindstand 2025-26"),
("2026-2027",None,"Seizoenspagina","–","Seizoen 2026-2027 bestaat nog niet op de site.","Seizoenspagina aanmaken en 17 duels toevoegen.","Stand na 16 duels: 9W 2G 5V 38-25, 29 punten","365scores / hollandsevelden.nl"),
("algemeen",None,"Homepage, link 'Huidige seizoen'","–","Verwijst naar 2020-2021.","Laten verwijzen naar het lopende seizoen (2026-2027).","–","historie.vvv-venlo.nl homepage"),
]
for r in corr: ws2.append(list(r))
for row in ws2.iter_rows(min_row=2):
    for c in row: c.font=body; c.alignment=Alignment(wrap_text=True,vertical="top")
    row[1].number_format="d-m-yyyy"
for i,wd in enumerate([11,11,24,10,60,45,38,40],1): ws2.column_dimensions[get_column_letter(i)].width=wd

# Sheet 3 per season
ws3=wb.create_sheet("Controle per seizoen")
summ="""1954-1955|1e Klasse D|26|0|0|0
1955-1956|Hoofdklasse A|34|0|0|0
1956-1957|Eredivisie|34|5|0|0
1957-1958|Eredivisie|34|2|0|0
1958-1959|Eredivisie|34|7|0|0
1959-1960|Eredivisie|34|0|0|0
1960-1961|Eredivisie|34|6|0|6
1961-1962|Eredivisie|34|1|0|0
1962-1963|Eerste Divisie|30|3|0|0
1963-1964|Eerste Divisie|30|2|0|0
1964-1965|Eerste Divisie|30|2|0|0
1965-1966|Eerste Divisie|28|3|0|0
1966-1967|Tweede Divisie|44|0|0|0
1967-1968|Eerste Divisie|37|3|0|0
1968-1969|Tweede Divisie|34|1|0|0
1969-1970|Tweede Divisie|32|1|0|0
1970-1971|Tweede Divisie|32|1|0|0
1971-1972|Eerste Divisie|40|1|0|0
1972-1973|Eerste Divisie|38|2|0|0
1973-1974|Eerste Divisie|38|2|0|0
1974-1975|Eerste Divisie|36|2|0|0
1975-1976|Eerste Divisie|36|2|6|0
1976-1977|Eredivisie|34|1|0|0
1977-1978|Eredivisie|34|1|0|0
1978-1979|Eredivisie|34|1|0|0
1979-1980|Eerste Divisie|36|1|0|0
1980-1981|Eerste Divisie|36|3|0|0
1981-1982|Eerste Divisie|34|2|6|0
1982-1983|Eerste Divisie|30|3|6|0
1983-1984|Eerste Divisie|32|2|6|0
1984-1985|Eerste Divisie|34|2|0|0
1985-1986|Eredivisie|34|1|0|0
1986-1987|Eredivisie|34|3|0|6
1987-1988|Eredivisie|34|5|0|6
1988-1989|Eredivisie|34|2|0|0
1989-1990|Eerste Divisie|36|2|0|0
1990-1991|Eerste Divisie|38|2|6|0
1991-1992|Eredivisie|34|4|0|0
1992-1993|Eerste Divisie|35|2|0|0
1993-1994|Eredivisie|34|2|6|0
1994-1995|Eerste Divisie|34|4|6|0
1995-1996|Eerste Divisie|34|6|6|0
1996-1997|Eerste Divisie|34|4|6|0
1997-1998|Eerste Divisie|34|3|0|0
1998-1999|Eerste Divisie|34|4|0|0
1999-2000|Eerste Divisie|34|3|0|0
2000-2001|Eerste Divisie|34|6|0|0
2001-2002|Eerste Divisie|34|5|0|0
2002-2003|Eerste Divisie|34|5|0|0
2003-2004|Eerste Divisie|36|2|6|0
2004-2005|Eerste Divisie|36|2|6|0
2005-2006|Eerste Divisie|38|4|2|0
2006-2007|Eerste Divisie|38|1|6|0
2007-2008|Eredivisie|34|1|3|0
2008-2009|Eerste Divisie|38|1|0|0
2009-2010|Eredivisie|34|2|0|0
2010-2011|Eredivisie|34|1|4|0
2011-2012|Eredivisie|34|1|4|0
2012-2013|Eredivisie|34|1|2|0
2013-2014|Eerste Divisie|38|2|2|0
2014-2015|Eerste Divisie|38|3|4|0
2015-2016|Eerste Divisie|36|1|2|0
2016-2017|Eerste Divisie|38|2|0|0
2017-2018|Eredivisie|34|3|0|0
2018-2019|Eredivisie|35|2|0|0
2019-2020|Eredivisie|26|1|0|0
2020-2021|Eredivisie|34|5|0|0
2021-2022|Eerste Divisie|38|1|0|0
2022-2023|Eerste Divisie|38|1|3|0
2023-2024|Eerste Divisie|38|0|0|0
2024-2025|Eerste Divisie|38|1|0|0
2025-2026|Eerste Divisie|9|0|0|0"""
notes={"1960-1961":"6 Intertoto-duels","1986-1987":"6 Europees voetbal (Intertoto)","1987-1988":"6 Europees voetbal (Intertoto)",
"1967-1968":"Zie Corrigeren: Achilles '29 geen competitieduel; nacompetitie vs Racing Club Heemstede ontbreekt",
"1992-1993":"Zie Corrigeren: gestaakt duel Heracles dubbel geteld","2018-2019":"Zie Corrigeren: gestaakt duel Feyenoord dubbel geteld",
"2019-2020":"26 duels klopt (competitie afgebroken door corona)","2022-2023":"Ontbreekt: beker 2e ronde vs FC Emmen + play-off return bij Almere City",
"2023-2024":"Ontbreekt: beker 1e ronde bij SC Heerenveen (5-1)","2025-2026":"Ontbreekt: 29 competitieduels + beker vs SC Heerenveen; eindstand"}
H3=["Seizoen","Niveau (site)","Competitie op site","Beker op site","Play-offs/Nacomp. op site","Overig op site","Totaal op site","Toe te voegen (tab Toevoegen)","Totaal na aanvulling","Status","Bevinding"]
ws3.append(H3); style_header(ws3,len(H3))
for i,line in enumerate(summ.split("\n"),2):
    s,niv,c,b,p,o=line.split("|")
    st="Aandacht" if s in notes and not s.startswith(("1960","1986","1987","2019")) else "OK"
    ws3.append([s,niv,int(c),int(b),int(p),int(o),f"=SUM(C{i}:F{i})",f'=COUNTIF(Toevoegen!$A:$A,A{i})',f"=G{i}+H{i}",st,notes.get(s,"")])
i=ws3.max_row+1
ws3.append(["2026-2027","Eerste Divisie",0,0,0,0,f"=SUM(C{i}:F{i})",f'=COUNTIF(Toevoegen!$A:$A,A{i})',f"=G{i}+H{i}","Aandacht","Seizoenspagina ontbreekt; 17 competitieduels + beker vs Vitesse. VVV-RKC (27-11-2026) afgelast, nog niet invoeren"])
last=ws3.max_row
ws3.append(["Totaal","",f"=SUM(C2:C{last})",f"=SUM(D2:D{last})",f"=SUM(E2:E{last})",f"=SUM(F2:F{last})",f"=SUM(G2:G{last})",f"=SUM(H2:H{last})",f"=SUM(I2:I{last})","",""])
for row in ws3.iter_rows(min_row=2):
    for c in row: c.font=body
    if row[9].value=="Aandacht":
        for c in row: c.fill=PatternFill("solid",fgColor="FCE4D6")
for c in ws3[ws3.max_row]: c.font=Font(name=F,bold=True)
for i,wd in enumerate([11,16,12,10,14,10,11,14,12,10,80],1): ws3.column_dimensions[get_column_letter(i)].width=wd

# Sheet 4
ws4=wb.create_sheet("Toelichting")
txt=[("Controle historie.vvv-venlo.nl – stand 30-11-2026",True),
("",False),
("Wat is gecontroleerd",True),
("• Alle 72 seizoenspagina's (1954-1955 t/m 2025-2026) zijn uitgelezen: 2.747 officiële wedstrijden (oefenduels niet meegenomen).",False),
("• Per seizoen gecontroleerd: datum valt binnen seizoen, uitslagnotatie, dubbele wedstrijden, datum in link = wedstrijddatum, chronologische volgorde, en of elke competitietegenstander precies 1x thuis en 1x uit voorkomt.",False),
("• Afwijkingen zijn uitgezocht in externe bronnen (RSSSF, Wikipedia, ESPN, NOS e.a.). Recente bekerdeelnames (2005-heden) zijn nagelopen.",False),
("",False),
("Wat NIET is gecontroleerd",True),
("• Uitslagen van oudere seizoenen zijn niet één voor één tegen een externe bron gelegd; wel kloppen aantallen en thuis/uit-verdeling overal behalve de genoemde gevallen.",False),
("• Bekerduels vóór 2005, opstellingen, doelpuntenmakers, toeschouwers en spelerstatistieken.",False),
("",False),
("Tabbladen",True),
("• Toevoegen – ontbrekende wedstrijden, in het formaat van de site (wedstrijdtypes Competitie / KNVB Beker / Play-offs/Nacompetitie, clubnamen zoals de site ze gebruikt). Kolom J (geel) kun je bijhouden met 'ja' na invoeren.",False),
("• Corrigeren – bestaande records die aangepast moeten worden.",False),
("• Controle per seizoen – aantallen per seizoen op de site, plus wat er bijkomt.",False),
("",False),
("Let op",True),
("• VVV-Venlo – RKC Waalwijk (27-11-2026) is afgelast; nog niet invoeren.",False),


]
for i,(t_,b) in enumerate(txt,1):
    c=ws4.cell(i,1,t_); c.font=Font(name=F,bold=b,size=13 if i==1 else 11)
ws4.column_dimensions["A"].width=140
wb.move_sheet("Toelichting",offset=-3)
wb.active=1
wb.save("base_v1.xlsx")
