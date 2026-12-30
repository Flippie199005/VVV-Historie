# Tegenstanders zonder logo

Gegenereerd door `pipeline/beelden/logos_ontbrekend.py` (rol E) uit `site/data.json` en `site/clublogos.json`;
niet met de hand bewerken. De kolom *Gevonden (bron/licentie)* komt uit `pipeline/beelden/logos_gevonden.json`.
Zet een gevonden logo in `pipeline/clublogos.json` + `site/logos/`; daarna valt de club bij de volgende run van de lijst.

**Hoe de lijst gemaakt is.** Tabel 1 telt precies zoals `build_stats.py` (`stats.json` → `dekking.logo.zonder_logo`,
dat alleen de top 25 geeft): tegenstanders in officiële duels (competitie, KNVB-beker, nacompetitie; de Intertoto van 1961 en 1978 is een zomertoernooi en telt niet mee) in het
betaald voetbal die geen logo hebben in `clublogos.json` en ook geen moederclub met logo (Jong X en X 2 krijgen het logo
van de moederclub, besluit Dave 10-12-2026). Tabel 2: alle andere tegenstanders zonder logo (amateurtijd vóór 1954,
oefenduels, niet meegetelde duels en duels van onbekend type), voor zover ze niet al in tabel 1 staan. De clubnaam is
de naam zoals in `data.json`. *Plaats*: uit de clubnaam tussen haakjes, anders de speelplaats als minstens twee uitduels
met bekende speelplaats alle in dezelfde plaats waren (dat is de speelplaats, niet per se de thuisplaats van de club); leeg = niet bekend uit de data.
*Land en status*: alleen als `pipeline/clubs_meta.txt` het zegt; leeg = niet bekend (niet gegokt).
*Naamovereenkomst met logo*: er is een logo onder een naam die met deze clubnaam begint (bijv. MVV → MVV Maastricht).
Dat is alleen een signaal, niet nagegaan: het kan dezelfde club zijn (dan is een alias in `pipeline/club_aliassen.json`
of een logoperiode genoeg), maar ook een andere club met een gelijke naam. Dave beslist.

**Regel (docs/MEDIA.md, AFSPRAKEN *Inhoud en media*).** Logo's uit andere bronnen alleen met een vrije licentie
(bijv. Wikimedia Commons, vaak `PD-textlogo` of public domain wegens ouderdom) en met naamsvermelding; anders levert
Dave het logo aan. Logo's van tegenstanders zijn site-assets (`site/logos/`, `pipeline/clublogos.json`), niet de beeldbank.

**Stap 2, opzoeken (20-12-2026).** Voor alle clubs van tabel 1: het nl.wikipedia-artikel en zijn infobox, de Commons-categorieën
met Nederlandse voetballogo's en (voor de top 40) bestandsnamen op Commons. Opgenomen alleen bij een vrije licentie of publiek domein
volgens Commons en als het logo bij de club en de tijd van de duels past; een veel later logo is niet opgenomen. Een SVG van Commons
staat als PNG van 500 px in `site/logos/` (Commons-weergave; het originele bestand was niet te downloaden). Tabel 2 is nog niet doorzocht.

**Totalen.** Tegenstanders in de data: 642; met logo (of moederclub met logo): 160. Betaald voetbal officieel: 122 tegenstanders, waarvan 46 zonder logo (152 duels). Overige tegenstanders zonder logo: 436 (1128 duels).

## Opgenomen logo's uit een vrije bron

Staan in `pipeline/clublogos.json` met `bron`, `licentie` en `auteur` (naamsvermelding) en vallen daarom niet meer onder de tabellen.

| Club | Bestand | Periode | Licentie | Auteur | Bron |
|---|---|---|---|---|---|
| AGOVV Apeldoorn | `logos/agovv-apeldoorn.png` | standaard (periode onbekend) | Publiek domein (PD-textlogo; CC0) | Dennis Terwel (uploader Wikimedia Commons) | https://commons.wikimedia.org/wiki/File:Agovv_logo.png |
| Blauw Wit | `logos/blauw-wit.png` | standaard (periode onbekend) | Publiek domein (PD-textlogo) | onbekend (gevectoriseerd door Wikimedia Commons-gebruiker) | https://commons.wikimedia.org/wiki/File:FC_Blauw-Wit_Amsterdam.svg |
| Borussia Neunkirchen | `logos/borussia-neunkirchen.png` | standaard (periode onbekend) | Publiek domein (PD-textlogo) | onbekend | https://commons.wikimedia.org/wiki/File:Borussia_Neunkirchen_od_26.07.1951.gif |
| DWS | `logos/dws.png` | standaard (periode onbekend) | Publiek domein (PD-textlogo) | DWS Amsterdam | https://commons.wikimedia.org/wiki/File:DWS_Amsterdam_%28logo%2C_60s%29.svg |
| De Volewijckers | `logos/de-volewijckers.png` | standaard (periode onbekend) | Publiek domein (PD-textlogo) | onbekend (gevectoriseerd door Wikimedia Commons-gebruiker) | https://commons.wikimedia.org/wiki/File:De_Volewijckers.svg |
| EBOH | `logos/eboh.png` | standaard (periode onbekend) | CC0 | Kai de Jong (uploader Wikimedia Commons) | https://commons.wikimedia.org/wiki/File:EBOH_logo.png |
| Elinkwijk | `logos/elinkwijk.png` | standaard (periode onbekend) | Publiek domein (PD-textlogo) | onbekend, waarschijnlijk USV Elinkwijk | https://commons.wikimedia.org/wiki/File:USV_Elinkwijk.svg |
| FC Grenchen | `logos/fc-grenchen.png` | standaard (periode onbekend) | Publiek domein | onbekend | https://commons.wikimedia.org/wiki/File:FC_Grenchen.svg |
| Rapid JC | `logos/rapid-jc.png` | standaard (periode onbekend) | Publiek domein (PD-textlogo) | onbekend | https://commons.wikimedia.org/wiki/File:Rapid_JC.svg |
| Roda Sport | `logos/roda-sport.png` | standaard (periode onbekend) | Publiek domein (PD-textlogo) | onbekend | https://commons.wikimedia.org/wiki/File:Roda_Sport.svg |
| Velox | `logos/velox.png` | standaard (periode onbekend) | Publiek domein (PD-textlogo) | onbekend | https://commons.wikimedia.org/wiki/File:Velox_Utrecht.svg |
| ZFC | `logos/zfc.png` | standaard (periode onbekend) | Publiek domein (PD-textlogo) | Zaankantertje75 (uploader Wikimedia Commons) | https://commons.wikimedia.org/wiki/File:ZFC_logo.jpg |

## Aangeleverde logo's (na stap 2)

Logo's die na het opzoeken zijn aangeleverd; ze staan in `pipeline/clublogos.json` en vallen daarom niet meer onder de tabellen.

| Club | Gevonden (bron/licentie) |
|---|---|
| Ajax | aangeleverd (22-12-2026): logo-overzicht van Ajax; rode clubembleem met voetballer 1911-12 t/m 1927-28, klassieke kop (bestaande SVG) 1928-29 t/m 1990-91 en vanaf 2025-26, lijnlogo (bestaand) 1991-92 t/m 2024-25; het embleem 1900-1911 niet opgenomen (geen duels vóór 1912-13) (opgenomen) |
| Almere City FC | aangeleverd (22-12-2026): logo FC Omniworld voor de seizoenen t/m 2009-10, daarna het logo van Almere City FC (opgenomen) |
| Baronie | aangeleverd (22-12-2026): schild Baronie (opgericht 1926), als standaardlogo zonder periode (opgenomen); niet voor "De Baronie" (1936-37) en "Baronie-DNL" (1946-47) |
| Bleijerheide | aangeleverd (22-12-2026): vlag SV Bleijerheide ('B'), uitgeknipt uit 'De stamboom van Roda JC' (clubafbeelding Roda JC), aangeleverd door de beheerder 22-12-2026; standaardlogo zonder periode; 80×53 px; de zwarte vlag staat op een zwarte achtergrond, de omtrek is daarom afgeleid van de witte delen (opgenomen) |
| FC Amsterdam | aangeleverd (22-12-2026): schild F.C. Amsterdam, als standaardlogo zonder periode (opgenomen); niet voor "Amsterdam" (BVC Amsterdam 1954-58) |
| FC Vlaardingen | aangeleverd (21-12-2026): logo FC Vlaardingen '74, periode vanaf 1974-75 (opgenomen); daarvoor (Fortuna) nog geen logo |
| FC Wageningen | aangeleverd (21-12-2026): logo WVV, als standaardlogo zonder periode (opgenomen) |
| Ferencváros | aangeleverd (21-12-2026): logo Ferencvárosi Torna Club, standaardlogo (keuze Dave 21-12-2026; vermoedelijk het huidige logo, de duels waren in 1977-78) |
| Heracles Almelo | aangeleverd (22-12-2026, bron Logopedia logos.fandom.com/wiki/Heracles_Almelo): AVC Heracles t/m 1959-60, AVC Heracles 1960-61 t/m 1973-74, SC Heracles '74 1974-75 t/m 1998-99, Heracles Almelo (hart) 1999-00 t/m 2014-15, bestaande SVG (schild) vanaf 2015-16; wissel 1999 volgens de club (Logopedia noemt 1998) (opgenomen) |
| Juliana | aangeleverd (22-12-2026): wimpel JULIANA, uitgeknipt uit 'De stamboom van Roda JC' (clubafbeelding Roda JC), aangeleverd door de beheerder 22-12-2026; standaardlogo zonder periode (de stamboom dateert het niet); 70×69 px, achtergrond transparant (opgenomen) |
| Limburgia | aangeleverd (22-12-2026): embleem Sportvereniging Limburgia, als standaardlogo zonder periode (opgenomen) |
| NAC | aangeleverd (22-12-2026): schild N.A.C. (zelfde als NAC Breda tot 1968), voor de duels 1915-1944 (opgenomen) |
| NAC Breda | aangeleverd (22-12-2026): overzicht van alle NAC-logo's; schild N.A.C. (bestaande SVG) t/m 1967-68 en vanaf 2012-13, 'nac' 1968-69 t/m 1973-74, ringen met kroon 1974-75 t/m 1978-79, ringen-variant 1979-80 t/m 1995-96, leeuwenschild 1996-97 t/m 2011-12 (opgenomen) |
| NOAD | aangeleverd (21-12-2026): logo N.O.A.D. (Tilburg), als standaardlogo zonder periode (opgenomen); alleen alias 'NOAD Tilburg' |
| PSV | aangeleverd (22-12-2026): logo-overzicht van PSV, twaalf periodelogo's van Philips-sport (t/m 1932-33) tot EST 1913 (2014-15 t/m 2015-16), daarna de bestaande SVG; PH-sport 1913-1917 niet opgenomen (geen duels vóór 1922-23) (opgenomen) |
| Racing Club Heemstede | aangeleverd (21-12-2026): logo Racing-Club Heemstede, als standaardlogo zonder periode (opgenomen) |
| SC Amersfoort | aangeleverd (21-12-2026): logo SC Amersfoort, periode vanaf 1973-74 (opgenomen); daarvoor (HVC) nog geen logo |
| SC Genemuiden | aangeleverd (21-12-2026): logo Sportclub Genemuiden, als standaardlogo zonder periode (opgenomen) |
| SC Gooiland | aangeleverd (22-12-2026): nagetekend logo, aangeleverd door de beheerder (22-12-2026); geen scan van het origineel. Standaardlogo zonder periode (opgenomen) |
| SV Meerssen | aangeleverd (22-12-2026): schild SV Meerssen 1918, als standaardlogo zonder periode (opgenomen); achtergrond was al transparant, alleen bijgesneden |
| SVV | aangeleverd (21-12-2026): logo SVV (Schiedam), als standaardlogo zonder periode (opgenomen); SVV/Dordrecht'90 valt in de data onder FC Dordrecht en krijgt dit logo niet |
| Xerxes | aangeleverd (21-12-2026): logo R.F.C. Xerxes als standaardlogo (opgenomen); daarnaast logo Xerxes/DHC '66 als periode vanaf 1966-67 (opgenomen). In de data is het laatste duel tegen Xerxes op 13-3-1966 (1965-66); Xerxes/DHC komt als tegenstander niet voor |

## Logo's per periode van Logopedia (22-12-2026)

Op verzoek van Dave opgezocht op Logopedia (logos.fandom.com); geen naamsvermelding op de site (besluit Dave), wel per
bestand de bestandspagina hieronder. Logopedia-jaar J (wissel) = nieuw logo vanaf seizoen J/J+1. Alleen periodes met
duels van VVV; periodes zonder jaartal of met tegenstrijdige gegevens zijn niet opgenomen en staan in de toelichting.

| Club | Gevonden (bron/periodes) |
|---|---|
| Alkmaar '54 | Logopedia (22-12-2026, logos.fandom.com/wiki/Alkmaar_'54): standaard alkmaar-54-1962.png (https://logos.fandom.com/wiki/File:Alkmaar_'54_logo_1960s.png); alkmaar-54-1954.png t/m 1961-1962 (https://logos.fandom.com/wiki/File:Alkmaar_'54_logo_1950s.png) (opgenomen). Alkmaar '54 (1954-1967, daarna AZ '67) |
| Excelsior | Logopedia (22-12-2026, logos.fandom.com/wiki/SBV_Excelsior): excelsior-1902.svg t/m 1984-1985 (https://logos.fandom.com/wiki/File:SBV_Excelsior_1902_logo.svg); excelsior-1985.png 1985-1986 t/m 2001-2002 (https://logos.fandom.com/wiki/File:SBV_Excelsior_1985_logo.png); excelsior-2002.svg 2002-2003 t/m 2020-2021 (https://logos.fandom.com/wiki/File:SBV_Excelsior_logo.svg) (opgenomen). Jubileumlogo 2017-18 niet opgenomen |
| FC Dordrecht | Logopedia (22-12-2026, logos.fandom.com/wiki/FC_Dordrecht): fc-dordrecht-1992.png 1992-1993 t/m 1995-1996 (https://logos.fandom.com/wiki/File:Dordrecht_'90_logo.gif); fc-dordrecht-1996.svg 1996-1997 t/m 2001-2002 (https://logos.fandom.com/wiki/File:Dordrecht_'90_logo.svg) (opgenomen). Witte achtergrond van het 1992-logo transparant gemaakt; logo's van DS'79 en SVV/Dordrecht'90 staan niet op Logopedia (seizoenen vóór 1992-93 houden het standaardlogo) |
| FC Emmen | Logopedia (22-12-2026, logos.fandom.com/wiki/FC_Emmen): fc-emmen-1985.png t/m 2005-2006 (https://logos.fandom.com/wiki/File:FC_Emmen_logo.png) (opgenomen). Witte achtergrond van het 1985-logo transparant gemaakt |
| FC Groningen | Logopedia (22-12-2026, logos.fandom.com/wiki/FC_Groningen): fc-groningen-1996.png 1996-1997 t/m 2004-2005 (https://logos.fandom.com/wiki/File:FC-Groningen2.-old-logo.png) (opgenomen). 1971-1993 ('seeklogo') en 1993-1996 (Pegasus, bestandsnaam '80's') niet opgenomen: bestandsnaam en periode spreken elkaar tegen; GVAV-logo 1964-1971 niet opgenomen (geen duels in die jaren); de GVAV-duels 1956-57 en 1960-61 houden het standaardlogo |
| FC Twente | Logopedia (22-12-2026, logos.fandom.com/wiki/FC_Twente): fc-twente-1965.png t/m 1973-1974 (https://logos.fandom.com/wiki/File:fc_twente_1965-1970s.png); fc-twente-1995.svg 1995-1996 t/m 2005-2006 (https://logos.fandom.com/wiki/File:FC_Twente_logo_(1995-2006).svg) (opgenomen). 1974-198? en 198?-1995 niet opgenomen (geen jaartal); 1976-77 t/m 1994-95 houden het standaardlogo; de SVG van 1995 had Illustrator-entiteiten, die zijn verwijderd |
| Feyenoord | Logopedia (22-12-2026, logos.fandom.com/wiki/Feyenoord): feyenoord-1930.png t/m 1955-1956 (https://logos.fandom.com/wiki/File:Logo_RV&AV_Feijenoord_(1930s).svg.png); feyenoord-1973.png 1973-1974 t/m 1977-1978 (https://logos.fandom.com/wiki/File:Feyenoord_Rotterdam_(1973-1978).gif); feyenoord-1990.png 1990-1991 t/m 1996-1997 (https://logos.fandom.com/wiki/File:Feyenoord-logo-90's.png); feyenoord-1997.svg 1997-1998 t/m 2007-2008 (https://logos.fandom.com/wiki/File:Feyenoord_logo_(1997-2008).svg) (opgenomen). Niet opgenomen: 'Feyenoord 1953-73' (1956-1973) naast een '60s'-logo (1960s-1973) (overlap, onzeker), 'late 70s-early 80s' (1978-1980s, geen eindjaar) en het jubileumlogo 2008-09; die seizoenen houden het standaardlogo (logo 2009-2024) |
| Foggia | Logopedia (22-12-2026, logos.fandom.com/wiki/Foggia_Calcio): standaard foggia-1974.png (https://logos.fandom.com/wiki/File:Logo_US_Foggia_74-84.png) (opgenomen). U.S. Foggia, logo 1974-1984 (duels mei 1978) |
| Fortuna '54 | Logopedia (22-12-2026, logos.fandom.com/wiki/Fortuna_'54): standaard fortuna-54-1958.png (https://logos.fandom.com/wiki/File:Fortuna_54_logo.png); fortuna-54-1954.png t/m 1957-1958 (https://logos.fandom.com/wiki/File:Fortuna_54.png) (opgenomen). Fortuna '54 (Geleen, 1954-1968), niet Fortuna Sittard |
| Fortuna Sittard | Logopedia (22-12-2026, logos.fandom.com/wiki/Fortuna_Sittard): fortuna-sittard-1968.svg t/m 1978-1979 (https://logos.fandom.com/wiki/File:Fortuna_Sittard_1968.svg); fortuna-sittard-1979.svg 1979-1980 t/m 1989-1990 (https://logos.fandom.com/wiki/File:Fortuna_Sittard_1979.svg); fortuna-sittard-1990.svg 1990-1991 t/m 2013-2014 (https://logos.fandom.com/wiki/File:Fortuna_Sittard_1990.svg) (opgenomen) |
| Go Ahead Eagles | Logopedia (22-12-2026, logos.fandom.com/wiki/Go_Ahead_Eagles): go-ahead-eagles-1905.png t/m 1964-1965 (https://logos.fandom.com/wiki/File:Go_Ahead_1905-1965.png); go-ahead-eagles-1973.png 1973-1974 t/m 1987-1988 (https://logos.fandom.com/wiki/File:Go_Ahead_Eagles_logo_1973-1988.png); go-ahead-eagles-1988.png 1988-1989 t/m 1993-1994 (https://logos.fandom.com/wiki/File:Go_Ahead_Eagles_logo_1988-1994.png); go-ahead-eagles-1994.png 1994-1995 t/m 2001-2002 (https://logos.fandom.com/wiki/File:Go_Ahead_Eagles_logo_1994-2002.png) (opgenomen). Logo's 1965-1973 niet opgenomen (geen duels met VVV in die jaren) |
| NEC | Logopedia (22-12-2026, logos.fandom.com/wiki/Nijmegen_Eendracht_Combinatie): nec-1910.png t/m 1959-1960 (https://logos.fandom.com/wiki/File:NEC_(1910-1960).png); nec-1960.png 1960-1961 t/m 1964-1965 (https://logos.fandom.com/wiki/File:NEC_60s.png); nec-1965.png 1965-1966 t/m 1969-1970 (https://logos.fandom.com/wiki/File:Nec_Nijmegen_old_logo_1.png); nec-1970.png 1970-1971 t/m 1981-1982 (https://logos.fandom.com/wiki/File:NEC_Nijmegen.png) (opgenomen). Niet opgenomen: 'NEC_Nijmegen_logo_(1982-1998)' (1982-1998) en 'NEC (1998-2001)', dat Logopedia als 1990-2001 opgeeft (periodes overlappen); 1982-83 t/m 2000-01 houden het standaardlogo (logo 2001) |
| Olympique Lyon | Logopedia (22-12-2026, logos.fandom.com/wiki/Olympique_Lyonnais): standaard olympique-lyon-1977.svg (https://logos.fandom.com/wiki/File:Logo_Olympique_Lyonnais_-_1977.svg) (opgenomen). Olympique Lyonnais, logo 1977-1980 (duels mei 1978) |
| PEC Zwolle | Logopedia (22-12-2026, logos.fandom.com/wiki/PEC_Zwolle): pec-zwolle-1971.svg 1971-1972 t/m 1981-1982 (https://logos.fandom.com/wiki/File:PEC_Zwolle.svg); pec-zwolle-1982.png 1982-1983 t/m 1989-1990 (https://logos.fandom.com/wiki/File:PEC_Zwolle_'82_Logo.png); pec-zwolle-1990.png 1990-1991 t/m 2004-2005 (https://logos.fandom.com/wiki/File:FC_Zwolle_1990-2005.png); pec-zwolle-2005.png 2005-2006 t/m 2011-2012 (https://logos.fandom.com/wiki/File:FC_Zwolle_logo.svg) (opgenomen). Periode 1950-1971 niet opgenomen: Logopedia geeft 'PEC 1910-1971.png' als 1910-1950 en 'PEC 1950s.png' als 1950-1971 (bestandsnaam en periode spreken elkaar tegen); voor 1966-67 t/m 1970-71 blijft het standaardlogo |
| RKC Waalwijk | Logopedia (22-12-2026, logos.fandom.com/wiki/RKC_Waalwijk): rkc-waalwijk-1984.png t/m 1999-2000 (https://logos.fandom.com/wiki/File:RKC_Waalwijk.png); rkc-waalwijk-2000.svg 2000-2001 t/m 2014-2015 (https://logos.fandom.com/wiki/File:RKC_Waalwijk_logo.svg) (opgenomen). Logo 1940-1984 ontbreekt op Logopedia (geen duels met VVV vóór 1984-85) |
| Roda JC Kerkrade | Logopedia (22-12-2026, logos.fandom.com/wiki/Roda_JC_Kerkrade): roda-jc-kerkrade-1971.png 1971-1972 t/m 1984-1985 (https://logos.fandom.com/wiki/File:Roda_JC.png); roda-jc-kerkrade-1985.png 1985-1986 t/m 2010-2011 (https://logos.fandom.com/wiki/File:Roda_JC_logo.png) (opgenomen). Vóór 1971 geen logo op Logopedia; 1962-63 t/m 1970-71 houden het standaardlogo |
| SC Heerenveen | Logopedia (22-12-2026, logos.fandom.com/wiki/SC_Heerenveen): sc-heerenveen-1920.png t/m 1976-1977 (https://logos.fandom.com/wiki/File:VV_Heerenveen_logo.png); sc-heerenveen-1977.svg 1977-1978 t/m 1989-1990 (https://logos.fandom.com/wiki/File:SC_Heerenveen.svg); sc-heerenveen-1990.svg 1990-1991 t/m 2006-2007 (https://logos.fandom.com/wiki/File:SC_Heerenveen_logo.svg) (opgenomen) |
| Sparta Rotterdam | Logopedia (22-12-2026, logos.fandom.com/wiki/Sparta_Rotterdam): sparta-rotterdam-1906.png t/m 1975-1976 (https://logos.fandom.com/wiki/File:sparta-rotterdam-1906-1976-logo.png); sparta-rotterdam-1976.png 1976-1977 t/m 1990-1991 (https://logos.fandom.com/wiki/File:sparta-rotterdam-1976-1991-logo.png); sparta-rotterdam-1991.png 1991-1992 t/m 1996-1997 (https://logos.fandom.com/wiki/File:sparta-rotterdam-1991-1997-logo.png); sparta-rotterdam-1997.svg 1997-1998 t/m 2012-2013 (https://logos.fandom.com/wiki/File:Sparta_Rotterdam_logo.svg) (opgenomen). Jubileumlogo 2013 niet opgenomen |
| TOP Oss | Logopedia (22-12-2026, logos.fandom.com/wiki/TOP_Oss): top-oss-2009.png 2009-2010 t/m 2017-2018 (https://logos.fandom.com/wiki/File:FC_Oss_logo.png); top-oss-2018.png 2018-2019 e.v. (https://logos.fandom.com/wiki/File:TOP_Oss_logo.png) (opgenomen). 'TOP Oss.svg' (????-2009) niet opgenomen: geen beginjaar; het bestaande standaardlogo blijft voor de seizoenen t/m 2008-09 |
| Telstar | Logopedia (22-12-2026, logos.fandom.com/wiki/SC_Telstar): telstar-1963.svg 1963-1964 t/m 2000-2001 (https://logos.fandom.com/wiki/File:SC_Telstar_logo.svg) (opgenomen). 2001-2008 heeft op Logopedia geen logo; die seizoenen (en 1955-56, vóór de oprichting van Telstar in 1963) houden het standaardlogo |
| Vitesse | Logopedia (22-12-2026, logos.fandom.com/wiki/Vitesse): vitesse-1984.svg 1984-1985 t/m 2011-2012 (https://logos.fandom.com/wiki/File:Vitesse_logo.svg) (opgenomen). 1892-1984 ontbreekt op Logopedia; seizoenen vóór 1984-85 houden het standaardlogo |
| Willem II | Logopedia (22-12-2026, logos.fandom.com/wiki/Willem_II): willem-ii-1896.png t/m 1951-1952 (https://logos.fandom.com/wiki/File:Willem-II-Tilburg-1928_logo.png); willem-ii-1983.png 1983-1984 t/m 1994-1995 (https://logos.fandom.com/wiki/File:Willem-II-Tilburg-1983-2007.png); willem-ii-1995.png 1995-1996 t/m 2006-2007 (https://logos.fandom.com/wiki/File:Willem_II_1995_logo.png); willem-ii-2007.png 2007-2008 t/m 2020-2021 (https://logos.fandom.com/wiki/File:Willem_II.png) (opgenomen). 'Willem II 1982 logo' (1952-1983) en een '50s logo' (19??-19??) niet opgenomen: de periodes zijn onzeker; 1952-53 t/m 1982-83 houden het standaardlogo; jubileumlogo 2021-22 niet opgenomen |

## 1. Betaald voetbal, officiële duels

| # | Club | Duels officieel | Alle duels | Eerste seizoen | Laatste seizoen | Plaats | Land en status | Naamovereenkomst met logo | Gevonden (bron/licentie) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | SC Enschede | 15 | 17 | 1954-1955 | 1962-1963 |  | Nederland; bestaat (betaald voetbal opgegaan in FC Twente (1965), amateurclub bestaat nog) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 2 | DOS | 14 | 17 | 1955-1956 | 1961-1962 |  | Nederland; opgeheven/opgegaan (opgegaan in FC Utrecht (1970)) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 3 | Holland Sport | 12 | 13 | 1958-1959 | 1967-1968 |  | Nederland; opgeheven/opgegaan (opgegaan in FC Den Haag (1971)) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 4 | EDO | 9 | 10 | 1966-1967 | 1987-1988 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons; 'EDO Logo.png' op Commons is van de Amerikaanse marine, niet van de club |
| 5 | Sittardia | 9 | 18 | 1959-1960 | 1965-1966 |  | Nederland; opgeheven/opgegaan (opgegaan in Fortuna Sittard (1968)) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 6 | DHC | 8 | 9 | 1962-1963 | 1965-1966 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 7 | Hermes DVS | 8 | 12 | 1966-1967 | 1970-1971 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 8 | Amsterdam | 7 | 7 | 1954-1955 | 1957-1958 |  | Nederland; opgeheven/opgegaan (BVC Amsterdam, opgegaan in FC Amsterdam (1972)) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 9 | Enschedese Boys | 7 | 7 | 1958-1959 | 1964-1965 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 10 | SC Drente | 7 | 7 | 1958-1959 | 1970-1971 |  | Nederland; opgeheven/opgegaan (opgeheven in 1971) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 11 | Zwolsche Boys | 5 | 7 | 1964-1965 | 1968-1969 |  | Nederland; opgeheven/opgegaan (opgegaan in PEC Zwolle (1971)) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 12 | Gemert | 3 | 4 | 1998-1999 | 2002-2003 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 13 | VCV Zeeland | 3 | 3 | 1986-1987 | 1990-1991 |  | Nederland; bestaat (nu VC Vlissingen) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 14 | Wilhelmina | 3 | 39 | 1965-1966 | 1966-1967 |  | Nederland; onbekend | Wilhelmina '08 | twijfel over de club: 'Wilhelmina' is op nl.wikipedia een doorverwijspagina en de naam staat in data.json voor meer clubs (Vught 1913, profduels 1965-67); eerst vaststellen welke club (A/B) |
| 15 | BVC Rotterdam | 2 | 2 | 1954-1955 | 1954-1955 |  | Nederland; onbekend |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 16 | Be Quick | 2 | 2 | 1954-1955 | 1954-1955 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons (artikel Be Quick 1887); 'Be Quick '28 (logo).svg' is een andere club |
| 17 | Bennekom | 2 | 2 | 1996-1997 | 2001-2002 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 18 | DOVO | 2 | 2 | 1988-1989 | 1999-2000 |  | Nederland; bestaat |  | niet opgenomen: op Commons alleen de logo's vanaf 2024 en 2025 (publiek domein resp. CC BY-SA 4.0), veel later dan de duels (1988-2000) |
| 19 | Hilversum | 2 | 2 | 1966-1967 | 1966-1967 |  | Nederland; onbekend |  | twijfel over de club: nl.wikipedia 'FC Hilversum' zonder logo; niet zeker dat dit de 'Hilversum' van 1966-67 is |
| 20 | OJC Rosmalen | 2 | 2 | 2003-2004 | 2005-2006 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 21 | Rigtersbleek | 2 | 2 | 1955-1956 | 1955-1956 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 22 | SV TOP | 2 | 2 | 2000-2001 | 2001-2002 |  | Nederland; bestaat (amateurclub uit Oss; niet hetzelfde als TOP Oss) |  |  |
| 23 | Tubantia | 2 | 2 | 1966-1967 | 1966-1967 |  | Nederland; onbekend |  | twijfel over de club: nl.wikipedia 'HVV Tubantia' zonder logo; niet zeker dat dit de 'Tubantia' van 1966-67 is |
| 24 | VSV | 2 | 2 | 1954-1955 | 1954-1955 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 25 | BVC Den Haag | 1 | 1 | 1954-1955 | 1954-1955 |  | Nederland; onbekend |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 26 | BVC Utrecht | 1 | 1 | 1954-1955 | 1954-1955 |  | Nederland; onbekend |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 27 | Caesar | 1 | 4 | 1981-1982 | 1981-1982 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 28 | De Valk | 1 | 41 | 1960-1961 | 1960-1961 | Valkenswaard (speelplaats uitduels) | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 29 | EHC | 1 | 7 | 2000-2001 | 2000-2001 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 30 | Excelsior Maassluis | 1 | 1 | 2005-2006 | 2005-2006 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 31 | Geldrop | 1 | 9 | 1993-1994 | 1993-1994 |  | Nederland; onbekend (amateurclub uit Geldrop (VV Geldrop; in het clubarchief "Geldrop / AEK"); niet AEK Athene) |  |  |
| 32 | IJsselmeervogels | 1 | 1 | 1984-1985 | 1984-1985 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 33 | Kozakken Boys | 1 | 1 | 1992-1993 | 1992-1993 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 34 | OSS '20 | 1 | 1 | 1958-1959 | 1958-1959 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 35 | Oldenzaal | 1 | 1 | 1956-1957 | 1956-1957 |  | Nederland; bestaat |  | niet opgenomen: op Commons alleen het wapen versie 2022 (CC BY 4.0), veel later dan het duel (1957) |
| 36 | Oranje Nassau | 1 | 1 | 1983-1984 | 1983-1984 |  | Nederland; onbekend |  | twijfel over de club: 'Oranje Nassau (voetbalclub)' is een doorverwijspagina (Groningen, Almelo …); welke club speelde in 1983? |
| 37 | Quick '20 | 1 | 1 | 1991-1992 | 1991-1992 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 38 | Rapid '54 | 1 | 1 | 1954-1955 | 1954-1955 |  | Nederland; opgeheven/opgegaan (opgericht 01-07-1954; ging op 14-11-1954 met Juliana samen in Rapid JC, de voorloper van Roda JC (bron: Roda JC, De stamboom van Roda JC)) |  | niet opgenomen: geen eigen artikel, nl.wikipedia verwijst naar Rapid JC (latere fusieclub); het logo van Rapid JC hoort niet bij Rapid '54 (1954-55) |
| 39 | Rheden | 1 | 2 | 1991-1992 | 1991-1992 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 40 | Rijnsburgse Boys | 1 | 1 | 2004-2005 | 2004-2005 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 41 | Rohda Raalte | 1 | 1 | 1982-1983 | 1982-1983 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 42 | Schijndel | 1 | 2 | 2002-2003 | 2002-2003 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 43 | Spijkenisse | 1 | 1 | 1990-1991 | 1990-1991 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 44 | Standaard | 1 | 3 | 1962-1963 | 1962-1963 |  | Nederland; onbekend |  | twijfel over de club: 'Standaard' is een doorverwijspagina; welke club speelde in 1962 (beker)? |
| 45 | Twentse Profs | 1 | 1 | 1954-1955 | 1954-1955 |  | Nederland; onbekend |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 46 | Westlandia | 1 | 1 | 2018-2019 | 2018-2019 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |

Seizoenen in tabel 1: eerste en laatste seizoen met een officieel duel in het betaald voetbal.

## 2. Amateurtijd, oefenduels en overige duels

Duels: A = officieel in de amateurtijd, V = oefenduel, X/O = niet meegeteld of type onbekend.

| # | Club | Duels | A | V | X/O | Eerste seizoen | Laatste seizoen | Plaats | Land en status | Naamovereenkomst met logo | Gevonden (bron/licentie) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Helmond | 60 | 50 | 10 | 0 | 1911-1912 | 1951-1952 | Helmond (speelplaats uitduels) | Nederland; onbekend | Helmond Sport |  |
| 2 | VOS | 39 | 25 | 14 | 0 | 1922-1923 | 2013-2014 |  | Nederland; onbekend |  |  |
| 3 | Tegelen | 35 | 32 | 3 | 0 | 1926-1927 | 1941-1942 | Tegelen (speelplaats uitduels) | Nederland; onbekend |  |  |
| 4 | Helmondia | 33 | 23 | 10 | 0 | 1908-1909 | 1953-1954 | Helmond (speelplaats uitduels) | Nederland; onbekend |  |  |
| 5 | RFC Roermond | 25 | 15 | 10 | 0 | 1922-1923 | 1951-1952 | Roermond (speelplaats uitduels) | Nederland; onbekend |  |  |
| 6 | Brabantia | 24 | 22 | 2 | 0 | 1941-1942 | 1953-1954 |  | Nederland; onbekend |  |  |
| 7 | Velocitas | 19 | 19 | 0 | 0 | 1913-1914 | 1947-1948 | Breda (speelplaats uitduels) | Nederland; onbekend |  |  |
| 8 | Picus | 18 | 16 | 1 | 1 | 1931-1932 | 1939-1940 | Eindhoven (speelplaats uitduels) | Nederland; onbekend |  |  |
| 9 | Longa | 17 | 13 | 4 | 0 | 1923-1924 | 1953-1954 | Tilburg (speelplaats uitduels) | Nederland; onbekend |  |  |
| 10 | Volharding | 16 | 0 | 16 | 0 | 1964-1965 | 2004-2005 |  |  |  |  |
| 11 | Gudok | 14 | 14 | 0 | 0 | 1925-1926 | 1932-1933 | Tilburg (speelplaats uitduels) | Nederland; onbekend |  |  |
| 12 | Middelburg | 14 | 14 | 0 | 0 | 1916-1917 | 1932-1933 | Middelburg (speelplaats uitduels) | Nederland; onbekend |  |  |
| 13 | Maurits | 12 | 11 | 1 | 0 | 1940-1941 | 1953-1954 |  | Nederland; onbekend |  |  |
| 14 | Boxtel | 11 | 11 | 0 | 0 | 1922-1923 | 1929-1930 | Boxtel (speelplaats uitduels) | Nederland; onbekend |  |  |
| 15 | MSV | 11 | 11 | 0 | 0 | 1912-1913 | 1917-1918 | Maastricht (speelplaats uitduels) | Nederland; onbekend | MSV Duisburg |  |
| 16 | Quick (Nijmegen) | 11 | 0 | 11 | 0 | 1913-1914 | 1951-1952 | Nijmegen | Nederland; onbekend |  |  |
| 17 | VVV '03 | 11 | 0 | 11 | 0 | 1974-1975 | 2014-2015 |  | Nederland; onbekend |  |  |
| 18 | ESV | 10 | 10 | 0 | 0 | 1935-1936 | 1939-1940 | Eindhoven (speelplaats uitduels) | Nederland; onbekend |  |  |
| 19 | Sittard | 10 | 6 | 4 | 0 | 1927-1928 | 1940-1941 | Sittard (speelplaats uitduels) | Nederland; onbekend |  |  |
| 20 | TAC | 10 | 10 | 0 | 0 | 1928-1929 | 1933-1934 | Tilburg (speelplaats uitduels) | Nederland; onbekend |  |  |
| 21 | Belfeldia | 9 | 0 | 9 | 0 | 1970-1971 | 1999-2000 |  | Nederland; onbekend |  |  |
| 22 | GSC (Roermond) | 9 | 8 | 1 | 0 | 1910-1911 | 1913-1914 | Roermond | Nederland; onbekend |  |  |
| 23 | WSC | 9 | 9 | 0 | 0 | 1932-1933 | 1939-1940 | Waalwijk (speelplaats uitduels) | Nederland; onbekend |  |  |
| 24 | Bredania | 8 | 8 | 0 | 0 | 1919-1920 | 1926-1927 |  | Nederland; onbekend |  |  |
| 25 | Hero | 8 | 8 | 0 | 0 | 1930-1931 | 1938-1939 | Breda (speelplaats uitduels) | Nederland; onbekend |  |  |
| 26 | Nevelo | 8 | 8 | 0 | 0 | 1939-1940 | 1943-1944 |  | Nederland; onbekend |  |  |
| 27 | RFC | 8 | 0 | 8 | 0 | 1964-1965 | 1993-1994 |  |  |  |  |
| 28 | HBS | 7 | 6 | 1 | 0 | 1951-1952 | 2016-2017 |  | Nederland; onbekend |  |  |
| 29 | Roermond | 7 | 3 | 4 | 0 | 1927-1928 | 1999-2000 |  | Nederland; onbekend |  |  |
| 30 | Sittardsche Boys | 7 | 6 | 1 | 0 | 1940-1941 | 1949-1950 | Sittard (speelplaats uitduels) | Nederland; onbekend |  |  |
| 31 | Emma (Dordrecht) | 6 | 6 | 0 | 0 | 1951-1952 | 1953-1954 | Dordrecht | Nederland; onbekend |  |  |
| 32 | Emma (Treebeek) | 6 | 6 | 0 | 0 | 1945-1946 | 1950-1951 | Treebeek | Nederland; onbekend |  |  |
| 33 | HEC | 6 | 5 | 0 | 1 | 1928-1929 | 1930-1931 | Waalwijk (speelplaats uitduels) | Nederland; onbekend |  |  |
| 34 | Kolping SDW | 6 | 5 | 1 | 0 | 1940-1941 | 1943-1944 |  | Nederland; onbekend |  |  |
| 35 | TSC | 6 | 6 | 0 | 0 | 1937-1938 | 1948-1949 | Oosterhout (speelplaats uitduels) | Nederland; onbekend |  |  |
| 36 | Tivoli | 6 | 6 | 0 | 0 | 1937-1938 | 1943-1944 |  | Nederland; onbekend |  |  |
| 37 | VIOST | 6 | 6 | 0 | 0 | 1941-1942 | 1943-1944 |  | Nederland; onbekend |  |  |
| 38 | VfB 1903 Kleve | 6 | 0 | 6 | 0 | 1909-1910 | 1912-1913 | Kleve (speelplaats uitduels) | Duitsland; onbekend |  |  |
| 39 | Vlissingen | 6 | 6 | 0 | 0 | 1916-1917 | 1947-1948 |  | Nederland; onbekend |  |  |
| 40 | Almania | 5 | 2 | 3 | 0 | 1940-1941 | 1980-1981 |  | Nederland; onbekend |  |  |
| 41 | Concordia (Maastricht) | 5 | 4 | 0 | 1 | 1909-1910 | 1910-1911 | Maastricht | Nederland; onbekend |  |  |
| 42 | TAC (Tegelen) | 5 | 4 | 1 | 0 | 1920-1921 | 1923-1924 | Tegelen | Nederland; onbekend |  |  |
| 43 | Venlo | 5 | 0 | 5 | 0 | 1968-1969 | 1989-1990 |  |  |  |  |
| 44 | Wilhelmina (Roermond) | 5 | 0 | 3 | 2 | 1905-1906 | 1908-1909 | Roermond | Nederland; onbekend |  |  |
| 45 | 't Zesde | 4 | 4 | 0 | 0 | 1913-1914 | 1919-1920 |  | Nederland; onbekend |  |  |
| 46 | Alliance | 4 | 3 | 0 | 1 | 1922-1923 | 1924-1925 | Roosendaal (speelplaats uitduels) | Nederland; onbekend |  |  |
| 47 | DOSKO | 4 | 4 | 0 | 0 | 1920-1921 | 1921-1922 |  | Nederland; onbekend |  |  |
| 48 | De Spechten | 4 | 4 | 0 | 0 | 1945-1946 | 1948-1949 |  | Nederland; onbekend |  |  |
| 49 | Deurne | 4 | 0 | 4 | 0 | 1973-1974 | 2009-2010 |  | Nederland; onbekend |  |  |
| 50 | Duits Militair Elftal | 4 | 0 | 4 | 0 | 1972-1973 | 1976-1977 |  |  |  |  |
| 51 | FCV | 4 | 0 | 4 | 0 | 1978-1979 | 2016-2017 |  |  |  |  |
| 52 | HBS (Maastricht) | 4 | 4 | 0 | 0 | 1909-1910 | 1910-1911 | Maastricht | Nederland; onbekend |  |  |
| 53 | Kaldenkirchen | 4 | 0 | 4 | 0 | 1964-1965 | 1967-1968 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 54 | Leonidas | 4 | 0 | 4 | 0 | 1981-1982 | 1997-1998 |  |  |  |  |
| 55 | Lierse SK | 4 | 0 | 4 | 0 | 1976-1977 | 2011-2012 |  | België; onbekend |  |  |
| 56 | Montagnards | 4 | 0 | 4 | 0 | 1965-1966 | 1983-1984 |  |  |  |  |
| 57 | Patronaat (Maastricht) | 4 | 4 | 0 | 0 | 1909-1910 | 1910-1911 | Maastricht | Nederland; onbekend |  |  |
| 58 | Preussen (Krefeld) | 4 | 0 | 4 | 0 | 1911-1912 | 1939-1940 | Krefeld | Duitsland; onbekend |  |  |
| 59 | RVV | 4 | 2 | 2 | 0 | 1915-1916 | 1996-1997 |  | Nederland; onbekend |  |  |
| 60 | SV Lottum | 4 | 0 | 4 | 0 | 1988-1989 | 2000-2001 |  | Nederland; onbekend |  |  |
| 61 | SVN | 4 | 0 | 4 | 0 | 1978-1979 | 1990-1991 |  |  |  |  |
| 62 | Theole | 4 | 2 | 2 | 0 | 1934-1935 | 1952-1953 |  | Nederland; onbekend |  |  |
| 63 | VCH | 4 | 0 | 4 | 0 | 1989-1990 | 2011-2012 |  |  |  |  |
| 64 | Waalwijk | 4 | 4 | 0 | 0 | 1926-1927 | 1927-1928 | Waalwijk (speelplaats uitduels) | Nederland; onbekend |  |  |
| 65 | Weert'08 | 4 | 4 | 0 | 0 | 1941-1942 | 1942-1943 |  | Nederland; onbekend |  |  |
| 66 | Willem I | 4 | 2 | 2 | 0 | 1937-1938 | 1940-1941 |  | Nederland; onbekend |  |  |
| 67 | 1. FC Viersen 05 | 3 | 0 | 3 | 0 | 1978-1979 | 1989-1990 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 68 | Bevo | 3 | 0 | 3 | 0 | 1969-1970 | 1974-1975 |  |  |  |  |
| 69 | Duisburger SpV | 3 | 0 | 3 | 0 | 1909-1910 | 1955-1956 |  | Duitsland; onbekend |  |  |
| 70 | Enschede | 3 | 0 | 3 | 0 | 1937-1938 | 1949-1950 |  | Nederland; onbekend |  |  |
| 71 | FC Oda | 3 | 0 | 3 | 0 | 1985-1986 | 1997-1998 |  |  |  |  |
| 72 | GRVC Rolduc | 3 | 0 | 3 | 0 | 1907-1908 | 1909-1910 |  | Nederland; onbekend |  |  |
| 73 | Helmond 2 (HVV Helmond) | 3 | 2 | 1 | 0 | 1906-1907 | 1906-1907 | Helmond (speelplaats uitduels) | Nederland; onbekend |  |  |
| 74 | Hoensbroek | 3 | 3 | 0 | 0 | 1929-1930 | 1948-1949 |  | Nederland; onbekend |  |  |
| 75 | KFC Turnhout | 3 | 0 | 3 | 0 | 1978-1979 | 2001-2002 |  | België; onbekend |  |  |
| 76 | OFI Kreta | 3 | 0 | 3 | 0 | 1991-1992 | 2013-2014 |  | Griekenland; onbekend |  |  |
| 77 | Palemig | 3 | 2 | 1 | 0 | 1929-1930 | 1938-1939 | Palemig (speelplaats uitduels) | Nederland; onbekend |  |  |
| 78 | Philips SV | 3 | 2 | 1 | 0 | 1919-1920 | 1921-1922 |  | Nederland; onbekend |  |  |
| 79 | Quick Boys | 3 | 0 | 3 | 0 | 1989-1990 | 2010-2011 |  | Nederland; onbekend |  |  |
| 80 | RK SVO | 3 | 0 | 3 | 0 | 1990-1991 | 1998-1999 |  | Nederland; onbekend |  |  |
| 81 | Rheydter SV | 3 | 0 | 3 | 0 | 1953-1954 | 1989-1990 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 82 | SV Heythuysen | 3 | 0 | 3 | 0 | 1984-1985 | 2012-2013 |  | Nederland; onbekend |  |  |
| 83 | SVVH | 3 | 0 | 3 | 0 | 1981-1982 | 1988-1989 |  |  |  |  |
| 84 | THOR Waterschei | 3 | 0 | 3 | 0 | 1958-1959 | 1978-1979 |  | België; onbekend |  |  |
| 85 | TSV | 3 | 2 | 1 | 0 | 1922-1923 | 1957-1958 |  | Nederland; onbekend |  |  |
| 86 | VSC (Tilburg) | 3 | 3 | 0 | 0 | 1925-1926 | 1925-1926 | Tilburg | Nederland; onbekend |  |  |
| 87 | Zaltbommel | 3 | 3 | 0 | 0 | 1925-1926 | 1926-1927 |  | Nederland; onbekend |  |  |
| 88 | 't Gooi | 2 | 1 | 1 | 0 | 1916-1917 | 1951-1952 |  | Nederland; onbekend |  |  |
| 89 | 't Tweede | 2 | 2 | 0 | 0 | 1922-1923 | 1922-1923 |  | Nederland; onbekend |  |  |
| 90 | Al Jazira | 2 | 0 | 2 | 0 | 2004-2005 | 2005-2006 |  | Verenigde Arabische Emiraten; onbekend |  |  |
| 91 | Bahia | 2 | 0 | 2 | 0 | 1956-1957 | 1956-1957 |  | Brazilië; onbekend |  |  |
| 92 | Baronie-DNL | 2 | 2 | 0 | 0 | 1946-1947 | 1946-1947 |  | Nederland; onbekend |  |  |
| 93 | Beerschot | 2 | 0 | 2 | 0 | 1987-1988 | 1990-1991 |  | België; onbekend |  |  |
| 94 | Bismarck (Krefeld) | 2 | 0 | 2 | 0 | 1908-1909 | 1908-1909 | Krefeld | Duitsland; onbekend |  |  |
| 95 | Blackburn Rovers | 2 | 0 | 2 | 0 | 1956-1957 | 1959-1960 |  | Engeland; onbekend |  |  |
| 96 | Borussia (Mönchengladbach) | 2 | 0 | 2 | 0 | 1907-1908 | 1909-1910 | Mönchengladbach | Duitsland; onbekend |  |  |
| 97 | Breda | 2 | 2 | 0 | 0 | 1935-1936 | 1935-1936 |  | Nederland; onbekend |  |  |
| 98 | DEVO | 2 | 2 | 0 | 0 | 1926-1927 | 1926-1927 |  | Nederland; onbekend |  |  |
| 99 | Dongen | 2 | 2 | 0 | 0 | 1931-1932 | 1931-1932 |  | Nederland; onbekend |  |  |
| 100 | Egchel | 2 | 0 | 2 | 0 | 1968-1969 | 1969-1970 |  | Nederland; onbekend |  |  |
| 101 | Excelsior (4e kl. am.) | 2 | 0 | 2 | 0 | 1983-1984 | 1985-1986 |  |  |  |  |
| 102 | FC Dülken | 2 | 0 | 2 | 0 | 1985-1986 | 1991-1992 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 103 | FC Müllheim | 2 | 0 | 2 | 0 | 1972-1973 | 1973-1974 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 104 | FC Neuss 2 | 2 | 0 | 2 | 0 | 1964-1965 | 1964-1965 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 105 | GFC '33 | 2 | 0 | 2 | 0 | 1973-1974 | 1984-1985 |  | Nederland; onbekend |  |  |
| 106 | Garnizoen Venlo | 2 | 0 | 2 | 0 | 1915-1916 | 1948-1949 |  |  |  |  |
| 107 | Germania (Hilden) | 2 | 0 | 2 | 0 | 1911-1912 | 1912-1913 | Hilden | Duitsland; onbekend |  |  |
| 108 | Getafe | 2 | 0 | 2 | 0 | 2007-2008 | 2011-2012 |  | Spanje; onbekend |  |  |
| 109 | Goes | 2 | 2 | 0 | 0 | 1943-1944 | 1943-1944 |  | Nederland; onbekend |  |  |
| 110 | Grashoek | 2 | 0 | 2 | 0 | 1984-1985 | 1994-1995 |  | Nederland; onbekend |  |  |
| 111 | HRC '27 | 2 | 0 | 2 | 0 | 1976-1977 | 2000-2001 |  | Nederland; onbekend |  |  |
| 112 | Hapoel Kfar Saba | 2 | 0 | 2 | 0 | 2001-2002 | 2006-2007 |  | Israël; onbekend |  |  |
| 113 | Helden | 2 | 0 | 2 | 0 | 1989-1990 | 1997-1998 |  | Nederland; onbekend |  |  |
| 114 | KSV Horn | 2 | 0 | 2 | 0 | 1985-1986 | 2016-2017 |  |  |  |  |
| 115 | Kerkrade | 2 | 2 | 0 | 0 | 1949-1950 | 1949-1950 |  | Nederland; onbekend |  |  |
| 116 | Kimbria | 2 | 2 | 0 | 0 | 1940-1941 | 1940-1941 |  | Nederland; onbekend |  |  |
| 117 | Limburgsch elftal | 2 | 0 | 2 | 0 | 1909-1910 | 1920-1921 |  | Nederland; onbekend |  |  |
| 118 | Limburgse Jagers | 2 | 0 | 2 | 0 | 1951-1952 | 1951-1952 |  |  |  |  |
| 119 | Linne | 2 | 0 | 2 | 0 | 1980-1981 | 1981-1982 |  | Nederland; onbekend |  |  |
| 120 | Megacles | 2 | 0 | 2 | 0 | 1982-1983 | 1982-1983 |  |  |  |  |
| 121 | Meidericher SpV | 2 | 0 | 2 | 0 | 1911-1912 | 1911-1912 |  | Duitsland; onbekend |  |  |
| 122 | Olympia | 2 | 0 | 2 | 0 | 1982-1983 | 1992-1993 |  |  |  |  |
| 123 | Pope | 2 | 2 | 0 | 0 | 1927-1928 | 1927-1928 |  | Nederland; onbekend |  |  |
| 124 | Preussen (Duisburg) | 2 | 0 | 2 | 0 | 1913-1914 | 1924-1925 | Duisburg | Duitsland; onbekend |  |  |
| 125 | RKMSV | 2 | 0 | 2 | 0 | 1989-1990 | 1992-1993 |  | Nederland; onbekend |  |  |
| 126 | RKTVV | 2 | 2 | 0 | 0 | 1946-1947 | 1946-1947 |  | Nederland; onbekend |  |  |
| 127 | RWD Molenbeek | 2 | 0 | 2 | 0 | 1977-1978 | 1979-1980 |  | België; onbekend |  |  |
| 128 | Rhenania (Krefeld) | 2 | 0 | 2 | 0 | 1906-1907 | 1907-1908 | Krefeld | Duitsland; onbekend |  |  |
| 129 | Roodborstjes | 2 | 2 | 0 | 0 | 1924-1925 | 1924-1925 |  | Nederland; onbekend |  |  |
| 130 | SCH | 2 | 0 | 2 | 0 | 1936-1937 | 1942-1943 |  | Nederland; onbekend |  |  |
| 131 | SVC 2000 | 2 | 0 | 2 | 0 | 2003-2004 | 2005-2006 |  |  |  |  |
| 132 | Schwarz-Weiss Essen | 2 | 0 | 2 | 0 | 1980-1981 | 1981-1982 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 133 | Sevenum | 2 | 1 | 1 | 0 | 1942-1943 | 1943-1944 |  | Nederland; onbekend |  |  |
| 134 | Sint Niklaas SK | 2 | 0 | 2 | 0 | 1991-1992 | 1992-1993 |  | België; onbekend |  |  |
| 135 | Sparta (Eindhoven) | 2 | 2 | 0 | 0 | 1906-1907 | 1906-1907 | Eindhoven | Nederland; onbekend |  |  |
| 136 | Sportverein Gelsenkirchen | 2 | 0 | 2 | 0 | 1909-1910 | 1910-1911 |  | Duitsland; onbekend |  |  |
| 137 | Stormvogels | 2 | 0 | 2 | 0 | 1953-1954 | 1981-1982 |  | Nederland; onbekend |  |  |
| 138 | Susteren | 2 | 0 | 2 | 0 | 1976-1977 | 1977-1978 |  | Nederland; onbekend |  |  |
| 139 | Swalmen | 2 | 0 | 2 | 0 | 1994-1995 | 1995-1996 |  | Nederland; onbekend |  |  |
| 140 | TOP | 2 | 2 | 0 | 0 | 1939-1940 | 1939-1940 |  | Nederland; onbekend | TOP Oss |  |
| 141 | UEFA Jeugd (16-18 jaar) | 2 | 0 | 2 | 0 | 1975-1976 | 1979-1980 |  |  |  |  |
| 142 | Union Düsseldorf | 2 | 0 | 2 | 0 | 1910-1911 | 1910-1911 |  | Duitsland; onbekend |  |  |
| 143 | VV Heerlen '16 | 2 | 2 | 0 | 0 | 1953-1954 | 1953-1954 |  | Nederland; onbekend |  |  |
| 144 | VVA (Amsterdam) | 2 | 0 | 2 | 0 | 1910-1911 | 1911-1912 | Amsterdam | Nederland; onbekend |  |  |
| 145 | Valkenburg | 2 | 2 | 0 | 0 | 1912-1913 | 1912-1913 |  | Nederland; onbekend |  |  |
| 146 | Verbroedering Geel | 2 | 0 | 2 | 0 | 2002-2003 | 2003-2004 |  | België; onbekend |  |  |
| 147 | Vitesse '08 | 2 | 0 | 2 | 0 | 1973-1974 | 1997-1998 |  | Nederland; onbekend |  |  |
| 148 | Vitesse (Maastricht) | 2 | 0 | 0 | 2 | 1904-1905 | 1904-1905 | Maastricht | Nederland; onbekend |  |  |
| 149 | Wanssum | 2 | 0 | 2 | 0 | 1981-1982 | 1982-1983 |  | Nederland; onbekend |  |  |
| 150 | Waregem | 2 | 0 | 2 | 0 | 1988-1989 | 1989-1990 |  | België; onbekend |  |  |
| 151 | West Ham United Development Squad | 2 | 0 | 2 | 0 | 2015-2016 | 2016-2017 |  | Engeland; onbekend |  |  |
| 152 | Westfalia Herne | 2 | 0 | 2 | 0 | 1952-1953 | 1953-1954 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 153 | Wilhelmina (Maastricht) | 2 | 2 | 0 | 0 | 1910-1911 | 1910-1911 | Maastricht | Nederland; onbekend |  |  |
| 154 | Wormatia Worms | 2 | 0 | 2 | 0 | 1959-1960 | 1959-1960 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 155 | Zeelandia | 2 | 2 | 0 | 0 | 1913-1914 | 1913-1914 |  | Nederland; onbekend |  |  |
| 156 | Örgryte IS | 2 | 0 | 2 | 0 | 1960-1961 | 1960-1961 |  | Zweden; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 157 | (selectie) Walsberg | 1 | 0 | 1 | 0 | 2000-2001 | 2000-2001 |  |  |  |  |
| 158 | 1. FC Köln (comb.) | 1 | 0 | 1 | 0 | 1992-1993 | 1992-1993 |  | Duitsland; onbekend |  |  |
| 159 | 1. FC Mönchengladbach | 1 | 0 | 1 | 0 | 2015-2016 | 2015-2016 |  | Duitsland; onbekend |  |  |
| 160 | ADO | 1 | 0 | 1 | 0 | 1952-1953 | 1952-1953 |  | Nederland; onbekend | ADO Den Haag |  |
| 161 | ADS | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  |  |  |  |
| 162 | AFC (Amsterdam) | 1 | 1 | 0 | 0 | 1911-1912 | 1911-1912 | Amsterdam | Nederland; onbekend |  |  |
| 163 | Achilles 1894 | 1 | 0 | 1 | 0 | 1991-1992 | 1991-1992 |  | Nederland; onbekend |  |  |
| 164 | Al Massary | 1 | 0 | 1 | 0 | 2000-2001 | 2000-2001 |  |  |  |  |
| 165 | Al Shabab (SAU) | 1 | 0 | 1 | 0 | 2016-2017 | 2016-2017 |  | Saoedi-Arabië; onbekend |  |  |
| 166 | Alexandria (Apeldoorn) | 1 | 0 | 1 | 0 | 1983-1984 | 1983-1984 | Apeldoorn | Nederland; onbekend |  |  |
| 167 | Arnhemse Boys | 1 | 0 | 1 | 0 | 1996-1997 | 1996-1997 |  | Nederland; onbekend |  |  |
| 168 | Athletic de Bilbao | 1 | 0 | 1 | 0 | 1988-1989 | 1988-1989 |  | Spanje; onbekend |  |  |
| 169 | Avenir (België) | 1 | 0 | 1 | 0 | 1910-1911 | 1910-1911 |  | België; onbekend |  |  |
| 170 | BSC Unisson | 1 | 0 | 1 | 0 | 2004-2005 | 2004-2005 |  |  |  |  |
| 171 | BSV Südwest Nürnberg | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 172 | Baarlo | 1 | 0 | 1 | 0 | 1981-1982 | 1981-1982 |  | Nederland; onbekend |  |  |
| 173 | Ballspielverein Altenessen | 1 | 0 | 1 | 0 | 1920-1921 | 1920-1921 |  |  |  |  |
| 174 | Barmer FK | 1 | 0 | 1 | 0 | 1909-1910 | 1909-1910 |  | Duitsland; onbekend |  |  |
| 175 | Barmer FV | 1 | 0 | 1 | 0 | 1909-1910 | 1909-1910 |  | Duitsland; onbekend |  |  |
| 176 | Bayer Leverkusen | 1 | 0 | 1 | 0 | 1957-1958 | 1957-1958 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 177 | Be Quick (Zutphen) | 1 | 0 | 1 | 0 | 1910-1911 | 1910-1911 | Zutphen | Nederland; onbekend |  |  |
| 178 | Benrath (Düsseldorf) | 1 | 0 | 1 | 0 | 1909-1910 | 1909-1910 | Düsseldorf | Duitsland; onbekend |  |  |
| 179 | Berchem Sport | 1 | 0 | 1 | 0 | 1989-1990 | 1989-1990 |  | België; onbekend |  |  |
| 180 | Besiktas | 1 | 0 | 1 | 0 | 1992-1993 | 1992-1993 |  | Turkije; onbekend |  |  |
| 181 | Bieslo | 1 | 0 | 1 | 0 | 2009-2010 | 2009-2010 |  |  |  |  |
| 182 | Blackpool | 1 | 0 | 1 | 0 | 1959-1960 | 1959-1960 |  | Engeland; onbekend |  |  |
| 183 | Blauw Geel (2e kl. am.) | 1 | 0 | 1 | 0 | 1988-1989 | 1988-1989 |  |  |  |  |
| 184 | Blauw-Wit (Amsterdam) | 1 | 0 | 1 | 0 | 1917-1918 | 1917-1918 | Amsterdam |  |  |  |
| 185 | Boekoel | 1 | 0 | 1 | 0 | 1989-1990 | 1989-1990 |  |  |  |  |
| 186 | Born | 1 | 0 | 1 | 0 | 1984-1985 | 1984-1985 |  | Nederland; onbekend |  |  |
| 187 | Borussia Dortmund | 1 | 0 | 1 | 0 | 1952-1953 | 1952-1953 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 188 | Botev Plodviv | 1 | 0 | 1 | 0 | 1994-1995 | 1994-1995 |  | Bulgarije; onbekend |  |  |
| 189 | Braunfelds | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 190 | Brevendia | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  |  |  |  |
| 191 | Bristol Rovers | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 |  | Engeland; onbekend |  |  |
| 192 | Burgsolms | 1 | 0 | 1 | 0 | 1970-1971 | 1970-1971 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 193 | Cadetten (garnizoen Venlo) | 1 | 0 | 1 | 0 | 1908-1909 | 1908-1909 |  | Nederland; onbekend |  |  |
| 194 | Cercle Brugge | 1 | 0 | 1 | 0 | 1973-1974 | 1973-1974 |  | België; onbekend |  |  |
| 195 | Charleroi | 1 | 0 | 1 | 0 | 2012-2013 | 2012-2013 |  | België; onbekend |  |  |
| 196 | Chicago Sting | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 |  | Verenigde Staten; onbekend |  |  |
| 197 | Comb. Arnhem | 1 | 0 | 1 | 0 | 1983-1984 | 1983-1984 |  | Nederland; onbekend |  |  |
| 198 | Comb. Venray - Wittenhorst | 1 | 0 | 1 | 0 | 1958-1959 | 1958-1959 |  | Nederland; onbekend |  |  |
| 199 | Combinatie Irene/Blerick | 1 | 0 | 1 | 0 | 1952-1953 | 1952-1953 |  |  |  |  |
| 200 | Cruzeiro | 1 | 0 | 1 | 0 | 1959-1960 | 1959-1960 |  | Brazilië; onbekend |  |  |
| 201 | DESM Weert | 1 | 0 | 1 | 0 | 1984-1985 | 1984-1985 |  | Nederland; onbekend |  |  |
| 202 | DIS | 1 | 0 | 1 | 0 | 1977-1978 | 1977-1978 |  |  |  |  |
| 203 | DJCK Leuth | 1 | 0 | 1 | 0 | 1980-1981 | 1980-1981 |  | Nederland; onbekend |  |  |
| 204 | DJK Giesenkirchen | 1 | 0 | 1 | 0 | 1992-1993 | 1992-1993 |  | Duitsland; onbekend |  |  |
| 205 | De Ster | 1 | 0 | 1 | 0 | 1982-1983 | 1982-1983 |  | Nederland; onbekend |  |  |
| 206 | Derby County | 1 | 0 | 1 | 0 | 1956-1957 | 1956-1957 |  | Engeland; onbekend |  |  |
| 207 | Dynamo Dresden | 1 | 0 | 1 | 0 | 2011-2012 | 2011-2012 |  | Duitsland; onbekend |  |  |
| 208 | Düsseldorf SV | 1 | 0 | 1 | 0 | 1911-1912 | 1911-1912 |  | Duitsland; onbekend |  |  |
| 209 | EMM (oud) | 1 | 1 | 0 | 0 | 1912-1913 | 1912-1913 |  | Nederland; onbekend |  |  |
| 210 | EWC | 1 | 0 | 1 | 0 | 1985-1986 | 1985-1986 |  |  |  |  |
| 211 | Eicken (Mönchengladbach) | 1 | 0 | 1 | 0 | 1923-1924 | 1923-1924 | Mönchengladbach |  |  |  |
| 212 | Eindse Boys | 1 | 0 | 1 | 0 | 1969-1970 | 1969-1970 |  | Nederland; onbekend |  |  |
| 213 | Eintracht Mönchengladbach | 1 | 0 | 1 | 0 | 1922-1923 | 1922-1923 |  |  |  |  |
| 214 | Enter | 1 | 0 | 1 | 0 | 1986-1987 | 1986-1987 |  | Nederland; onbekend |  |  |
| 215 | Essen (3e kl. am.) | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 |  |  |  |  |
| 216 | Essener TV | 1 | 0 | 1 | 0 | 1911-1912 | 1911-1912 |  | Duitsland; onbekend |  |  |
| 217 | Excellent | 1 | 0 | 1 | 0 | 1999-2000 | 1999-2000 |  |  |  |  |
| 218 | Excelsior '18 (Broekhuizenvorst) | 1 | 0 | 1 | 0 | 1981-1982 | 1981-1982 | Broekhuizenvorst | Nederland; onbekend |  |  |
| 219 | Excelsior (3e kl. am.) | 1 | 0 | 1 | 0 | 1986-1987 | 1986-1987 |  |  |  |  |
| 220 | Excelsior (Brussel) | 1 | 0 | 1 | 0 | 1912-1913 | 1912-1913 | Brussel | België; onbekend |  |  |
| 221 | FC Bad Neuenahr | 1 | 0 | 1 | 0 | 1962-1963 | 1962-1963 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 222 | FC Bayer 05 Uerdingen | 1 | 0 | 1 | 0 | 1980-1981 | 1980-1981 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 223 | FC Herzogenaurach | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 224 | FC München-Gladbach | 1 | 0 | 1 | 0 | 1911-1912 | 1911-1912 |  | Duitsland; onbekend |  |  |
| 225 | FC Neuss | 1 | 0 | 1 | 0 | 1929-1930 | 1929-1930 |  | Duitsland; onbekend |  |  |
| 226 | FC Porto | 1 | 0 | 1 | 0 | 2014-2015 | 2014-2015 |  | Portugal; onbekend |  |  |
| 227 | FC Steyl | 1 | 0 | 1 | 0 | 1981-1982 | 1981-1982 |  | Nederland; onbekend |  |  |
| 228 | FC VVV (B) | 1 | 0 | 1 | 0 | 1967-1968 | 1967-1968 |  | Nederland; onbekend (reserves van FC VVV (Jong VVV), intern duel) |  |  |
| 229 | FC VVV (C) | 1 | 0 | 1 | 0 | 1977-1978 | 1977-1978 |  | Nederland; onbekend |  |  |
| 230 | FC Vaslui | 1 | 0 | 1 | 0 | 2008-2009 | 2008-2009 |  | Roemenië; onbekend |  |  |
| 231 | FCRIA | 1 | 0 | 1 | 0 | 1984-1985 | 1984-1985 |  |  |  |  |
| 232 | FK. Slavia Sofia | 1 | 0 | 1 | 0 | 1988-1989 | 1988-1989 |  | Bulgarije; onbekend |  |  |
| 233 | Fortuna (Vlaardingen) | 1 | 1 | 0 | 0 | 1926-1927 | 1926-1927 | Vlaardingen | Nederland; onbekend |  |  |
| 234 | Friesland | 1 | 0 | 1 | 0 | 1948-1949 | 1948-1949 |  | Nederland; onbekend |  |  |
| 235 | GFC Goor | 1 | 0 | 1 | 0 | 2004-2005 | 2004-2005 |  | Nederland; onbekend |  |  |
| 236 | GSV | 1 | 0 | 1 | 0 | 1996-1997 | 1996-1997 |  |  |  |  |
| 237 | Gazi Osman Pasa | 1 | 0 | 1 | 0 | 2003-2004 | 2003-2004 |  | Turkije; onbekend |  |  |
| 238 | Germania (Ratingen) | 1 | 0 | 1 | 0 | 1906-1907 | 1906-1907 | Ratingen | Duitsland; onbekend |  |  |
| 239 | Germanicus (Roermond) | 1 | 0 | 1 | 0 | 1908-1909 | 1908-1909 | Roermond | Nederland; onbekend |  |  |
| 240 | Grathem | 1 | 0 | 1 | 0 | 1984-1985 | 1984-1985 |  | Nederland; onbekend |  |  |
| 241 | Grenzland-Auswahl | 1 | 0 | 1 | 0 | 2013-2014 | 2013-2014 |  |  |  |  |
| 242 | Groesbeekse Boys | 1 | 0 | 1 | 0 | 1986-1987 | 1986-1987 |  | Nederland; onbekend |  |  |
| 243 | Groot Helden | 1 | 0 | 1 | 0 | 2001-2002 | 2001-2002 |  | Nederland; onbekend |  |  |
| 244 | HMS | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  |  |  |  |
| 245 | HVV | 1 | 0 | 1 | 0 | 2007-2008 | 2007-2008 |  |  |  |  |
| 246 | HVV (Den Haag) | 1 | 0 | 1 | 0 | 1947-1948 | 1947-1948 | Den Haag | Nederland; onbekend |  |  |
| 247 | HVV Te Werve | 1 | 0 | 1 | 0 | 2016-2017 | 2016-2017 |  | Nederland; onbekend |  |  |
| 248 | Halmstads BK | 1 | 0 | 1 | 0 | 1980-1981 | 1980-1981 |  | Zweden; onbekend |  |  |
| 249 | Hapert | 1 | 0 | 1 | 0 | 1977-1978 | 1977-1978 |  | Nederland; onbekend |  |  |
| 250 | Hapoel Haifa | 1 | 0 | 1 | 0 | 2000-2001 | 2000-2001 |  | Israël; onbekend |  |  |
| 251 | Heel | 1 | 0 | 1 | 0 | 1984-1985 | 1984-1985 |  | Nederland; onbekend |  |  |
| 252 | Heer | 1 | 0 | 1 | 0 | 1965-1966 | 1965-1966 |  | Nederland; onbekend |  |  |
| 253 | Heerlen Sport | 1 | 1 | 0 | 0 | 1937-1938 | 1937-1938 |  | Nederland; onbekend |  |  |
| 254 | Heerlen Sport (oud) | 1 | 1 | 0 | 0 | 1927-1928 | 1927-1928 |  | Nederland; onbekend |  |  |
| 255 | Helden Combinatie | 1 | 0 | 1 | 0 | 1974-1975 | 1974-1975 |  | Nederland; onbekend |  |  |
| 256 | Helders Elftal | 1 | 0 | 1 | 0 | 2011-2012 | 2011-2012 |  | Nederland; onbekend |  |  |
| 257 | Helderse Amateur Selectie | 1 | 0 | 1 | 0 | 1987-1988 | 1987-1988 |  | Nederland; onbekend |  |  |
| 258 | Helmond (HVV Helmond) | 1 | 0 | 1 | 0 | 1906-1907 | 1906-1907 |  | Nederland; onbekend |  |  |
| 259 | Hereford United | 1 | 0 | 1 | 0 | 1950-1951 | 1950-1951 |  | Engeland; onbekend |  |  |
| 260 | Hildener FC 1908 | 1 | 0 | 1 | 0 | 1910-1911 | 1910-1911 |  | Duitsland; onbekend |  |  |
| 261 | Hochfelder FC | 1 | 0 | 1 | 0 | 1911-1912 | 1911-1912 |  | Duitsland; onbekend |  |  |
| 262 | Hochfelder SpV (Duisburg) | 1 | 0 | 0 | 1 | 1905-1906 | 1905-1906 | Duisburg | Duitsland; onbekend |  |  |
| 263 | Holland | 1 | 0 | 1 | 0 | 1988-1989 | 1988-1989 |  |  |  |  |
| 264 | Horn | 1 | 0 | 1 | 0 | 1974-1975 | 1974-1975 |  |  |  |  |
| 265 | Ingolstadt | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 266 | Inter Bratislava | 1 | 0 | 1 | 0 | 1985-1986 | 1985-1986 |  | Tsjechoslowakije; onbekend (land ten tijde van het duel (1985)) |  |  |
| 267 | Juventino | 1 | 0 | 1 | 0 | 1985-1986 | 1985-1986 |  |  |  |  |
| 268 | KACM (Marrakech) | 1 | 0 | 1 | 0 | 1986-1987 | 1986-1987 | Marrakech | Marokko; onbekend |  |  |
| 269 | KEV | 1 | 0 | 1 | 0 | 1975-1976 | 1975-1976 |  |  |  |  |
| 270 | KFC | 1 | 0 | 1 | 0 | 1964-1965 | 1964-1965 |  |  | KFC Uerdingen 05 |  |
| 271 | KV Mechelen | 1 | 0 | 1 | 0 | 1981-1982 | 1981-1982 |  | België; onbekend |  |  |
| 272 | KVC | 1 | 0 | 1 | 0 | 1993-1994 | 1993-1994 |  |  | KVC Westerlo |  |
| 273 | Kempense Combinatie | 1 | 0 | 1 | 0 | 1969-1970 | 1969-1970 |  |  |  |  |
| 274 | Kinheim (oud) | 1 | 1 | 0 | 0 | 1917-1918 | 1917-1918 |  | Nederland; onbekend |  |  |
| 275 | Kreis Elftal Moers | 1 | 0 | 1 | 0 | 1960-1961 | 1960-1961 |  |  |  |  |
| 276 | Kreis Koblenz | 1 | 0 | 1 | 0 | 1959-1960 | 1959-1960 |  |  |  |  |
| 277 | Kring Horst | 1 | 0 | 1 | 0 | 1969-1970 | 1969-1970 |  | Nederland; onbekend |  |  |
| 278 | LVVV | 1 | 0 | 1 | 0 | 1969-1970 | 1969-1970 |  |  |  |  |
| 279 | Laar | 1 | 0 | 1 | 0 | 1981-1982 | 1981-1982 |  |  |  |  |
| 280 | Leeuwarden | 1 | 0 | 1 | 0 | 1957-1958 | 1957-1958 |  | Nederland; onbekend |  |  |
| 281 | Leicester City | 1 | 0 | 1 | 0 | 1974-1975 | 1974-1975 |  | Engeland; onbekend |  |  |
| 282 | Limburgs (Olympisch) Amateur Elftal | 1 | 0 | 1 | 0 | 1982-1983 | 1982-1983 |  | Nederland; onbekend |  |  |
| 283 | Limburgs Amateur Elftal | 1 | 0 | 1 | 0 | 1975-1976 | 1975-1976 |  | Nederland; onbekend |  |  |
| 284 | Limburgsch bondselftal | 1 | 0 | 1 | 0 | 1912-1913 | 1912-1913 |  | Nederland; onbekend |  |  |
| 285 | Limburgse amateurs | 1 | 0 | 1 | 0 | 1958-1959 | 1958-1959 |  | Nederland; onbekend |  |  |
| 286 | Llanelly | 1 | 0 | 1 | 0 | 1950-1951 | 1950-1951 |  | Wales; onbekend |  |  |
| 287 | Lobberich | 1 | 0 | 1 | 0 | 1923-1924 | 1923-1924 |  |  |  |  |
| 288 | Loenermark | 1 | 0 | 1 | 0 | 1988-1989 | 1988-1989 |  | Nederland; onbekend |  |  |
| 289 | Lokomotiv Plovdiv | 1 | 0 | 1 | 0 | 1993-1994 | 1993-1994 |  | Bulgarije; onbekend |  |  |
| 290 | Lommel United | 1 | 0 | 1 | 0 | 2015-2016 | 2015-2016 |  | België; onbekend |  |  |
| 291 | Ludvika | 1 | 0 | 1 | 0 | 1949-1950 | 1949-1950 |  | Zweden; onbekend |  |  |
| 292 | MGS | 1 | 0 | 1 | 0 | 1937-1938 | 1937-1938 |  | Nederland; onbekend |  |  |
| 293 | Maasbracht | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  | Nederland; onbekend |  |  |
| 294 | Maccabi Petah Tikva | 1 | 0 | 1 | 0 | 2005-2006 | 2005-2006 |  | Israël; onbekend |  |  |
| 295 | Maccabi Tel Aviv | 1 | 0 | 1 | 0 | 2008-2009 | 2008-2009 |  | Israël; onbekend |  |  |
| 296 | Marburg | 1 | 0 | 1 | 0 | 1956-1957 | 1956-1957 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 297 | Merefeldia | 1 | 0 | 1 | 0 | 1982-1983 | 1982-1983 |  | Nederland; onbekend |  |  |
| 298 | Merselo | 1 | 0 | 1 | 0 | 1989-1990 | 1989-1990 |  | Nederland; onbekend |  |  |
| 299 | Merthyr Tydfil | 1 | 0 | 1 | 0 | 1950-1951 | 1950-1951 |  | Wales; onbekend |  |  |
| 300 | Montignies Olympic (Charleroi) | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 | Charleroi | België; onbekend |  |  |
| 301 | Myhl | 1 | 0 | 1 | 0 | 1970-1971 | 1970-1971 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 302 | NES (Nijmegen) | 1 | 0 | 1 | 0 | 1909-1910 | 1909-1910 | Nijmegen | Nederland; onbekend |  |  |
| 303 | NVB (Hattem) | 1 | 0 | 1 | 0 | 1988-1989 | 1988-1989 | Hattem | Nederland; onbekend |  |  |
| 304 | Nederlands Amateur Elftal | 1 | 0 | 1 | 0 | 1963-1964 | 1963-1964 |  | Nederland; onbekend |  |  |
| 305 | Nederlands Elftal | 1 | 0 | 1 | 0 | 1984-1985 | 1984-1985 |  | Nederland; onbekend |  |  |
| 306 | Nederlands militair elftal | 1 | 0 | 1 | 0 | 1951-1952 | 1951-1952 |  |  |  |  |
| 307 | Neeroeteren | 1 | 0 | 1 | 0 | 1993-1994 | 1993-1994 |  | België; onbekend |  |  |
| 308 | Neptunus | 1 | 0 | 1 | 0 | 1948-1949 | 1948-1949 |  | Nederland; onbekend |  |  |
| 309 | Nieuw Weerdinge | 1 | 0 | 1 | 0 | 1977-1978 | 1977-1978 |  | Nederland; onbekend |  |  |
| 310 | Nieuwenhoorn | 1 | 0 | 1 | 0 | 1996-1997 | 1996-1997 |  | Nederland; onbekend |  |  |
| 311 | Nijmeegs elftal | 1 | 0 | 1 | 0 | 1910-1911 | 1910-1911 |  | Nederland; onbekend |  |  |
| 312 | Nijmeegse combinatie | 1 | 0 | 1 | 0 | 1910-1911 | 1910-1911 |  | Nederland; onbekend |  |  |
| 313 | Noord-Limburgs Elftal | 1 | 0 | 1 | 0 | 1955-1956 | 1955-1956 |  | Nederland; onbekend |  |  |
| 314 | Noord-Limburgse Selectie | 1 | 0 | 1 | 0 | 1956-1957 | 1956-1957 |  | Nederland; onbekend |  |  |
| 315 | Nord Club Foresta | 1 | 0 | 1 | 0 | 2000-2001 | 2000-2001 |  |  |  |  |
| 316 | Norwich City | 1 | 0 | 1 | 0 | 2005-2006 | 2005-2006 |  | Engeland; onbekend |  |  |
| 317 | ODC | 1 | 0 | 1 | 0 | 1987-1988 | 1987-1988 |  |  |  |  |
| 318 | ONS | 1 | 0 | 1 | 0 | 1922-1923 | 1922-1923 |  | Nederland; onbekend |  |  |
| 319 | OSV | 1 | 1 | 0 | 0 | 1931-1932 | 1931-1932 |  | Nederland; onbekend |  |  |
| 320 | OVC '85 | 1 | 0 | 1 | 0 | 1996-1997 | 1996-1997 |  | Nederland; onbekend |  |  |
| 321 | Odra Opole | 1 | 0 | 1 | 0 | 2007-2008 | 2007-2008 |  |  |  |  |
| 322 | Olympia (Boxmeer) | 1 | 0 | 1 | 0 | 1981-1982 | 1981-1982 | Boxmeer | Nederland; onbekend |  |  |
| 323 | Osasuna | 1 | 0 | 1 | 0 | 2012-2013 | 2012-2013 |  | Spanje; onbekend |  |  |
| 324 | Overpelt | 1 | 0 | 1 | 0 | 2000-2001 | 2000-2001 |  | België; onbekend |  |  |
| 325 | PSV '35 | 1 | 0 | 1 | 0 | 1983-1984 | 1983-1984 |  | Nederland; onbekend |  |  |
| 326 | PSV (comb.) | 1 | 0 | 1 | 0 | 1985-1986 | 1985-1986 |  | Nederland; onbekend |  |  |
| 327 | Paris Saint-Germain | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  | Frankrijk; onbekend |  |  |
| 328 | Purmersteijn | 1 | 1 | 0 | 0 | 1919-1920 | 1919-1920 |  | Nederland; onbekend |  |  |
| 329 | Quick (Amersfoort) | 1 | 0 | 1 | 0 | 1911-1912 | 1911-1912 | Amersfoort | Nederland; onbekend |  |  |
| 330 | Quick 2 (Nijmegen) | 1 | 0 | 1 | 0 | 1910-1911 | 1910-1911 | Nijmegen | Nederland; onbekend |  |  |
| 331 | Quick Boys (Katwijk) | 1 | 0 | 1 | 0 | 1983-1984 | 1983-1984 | Katwijk | Nederland; onbekend |  |  |
| 332 | RK Urmondia | 1 | 0 | 1 | 0 | 1980-1981 | 1980-1981 |  | Nederland; onbekend |  |  |
| 333 | RKC Waalwijk (comb.) | 1 | 0 | 1 | 0 | 2003-2004 | 2003-2004 |  | Nederland; onbekend |  |  |
| 334 | RKDSO | 1 | 0 | 1 | 0 | 1980-1981 | 1980-1981 |  | Nederland; onbekend |  |  |
| 335 | RKMV | 1 | 0 | 1 | 0 | 1973-1974 | 1973-1974 |  | Nederland; onbekend |  |  |
| 336 | RKVV Sint Joost | 1 | 0 | 1 | 0 | 1981-1982 | 1981-1982 |  | Nederland; onbekend |  |  |
| 337 | RVC | 1 | 0 | 1 | 0 | 1972-1973 | 1972-1973 |  |  |  |  |
| 338 | Racing Gent (3e nat. klasse) | 1 | 0 | 1 | 0 | 1996-1997 | 1996-1997 |  | België; onbekend |  |  |
| 339 | Raja Casablanca | 1 | 0 | 1 | 0 | 1986-1987 | 1986-1987 |  | Marokko; onbekend |  |  |
| 340 | Real Madrid | 1 | 0 | 1 | 0 | 1987-1988 | 1987-1988 |  | Spanje; onbekend |  |  |
| 341 | Regioteam Garderen | 1 | 0 | 1 | 0 | 2008-2009 | 2008-2009 |  | Nederland; onbekend |  |  |
| 342 | Resia | 1 | 0 | 1 | 0 | 1991-1992 | 1991-1992 |  |  |  |  |
| 343 | Reünie | 1 | 0 | 1 | 0 | 1986-1987 | 1986-1987 |  |  |  |  |
| 344 | Rhenania (Duisburg) | 1 | 0 | 1 | 0 | 1908-1909 | 1908-1909 | Duisburg | Duitsland; onbekend |  |  |
| 345 | Rhenania (Kempen) | 1 | 0 | 1 | 0 | 1950-1951 | 1950-1951 | Kempen | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 346 | Robur et Velocitas | 1 | 0 | 1 | 0 | 1912-1913 | 1912-1913 |  | Nederland; onbekend |  |  |
| 347 | Roda JC (comb.) | 1 | 0 | 1 | 0 | 2002-2003 | 2002-2003 |  | Nederland; onbekend |  |  |
| 348 | Roermond (Germanicus-combinatie) | 1 | 0 | 1 | 0 | 1909-1910 | 1909-1910 |  | Nederland; onbekend |  |  |
| 349 | Rood Wit (St. Willebrord) | 1 | 0 | 1 | 0 | 1983-1984 | 1983-1984 |  | Nederland; onbekend |  |  |
| 350 | Royal Racing Heirnis Gent | 1 | 0 | 1 | 0 | 1998-1999 | 1998-1999 |  | België; onbekend |  |  |
| 351 | SC Hasselt | 1 | 0 | 1 | 0 | 1971-1972 | 1971-1972 |  | België; onbekend |  |  |
| 352 | SC Lokeren | 1 | 0 | 1 | 0 | 1995-1996 | 1995-1996 |  | België; onbekend |  |  |
| 353 | SC Teutonia | 1 | 0 | 1 | 0 | 1971-1972 | 1971-1972 |  |  |  |  |
| 354 | SK Beveren | 1 | 0 | 1 | 0 | 1995-1996 | 1995-1996 |  | België; onbekend |  |  |
| 355 | SK Lommel | 1 | 0 | 1 | 0 | 1996-1997 | 1996-1997 |  | België; onbekend |  |  |
| 356 | SK Tongeren | 1 | 0 | 1 | 0 | 1991-1992 | 1991-1992 |  | België; onbekend |  |  |
| 357 | SSS '18 | 1 | 0 | 1 | 0 | 1993-1994 | 1993-1994 |  | Nederland; onbekend |  |  |
| 358 | SV 08 Rheydt | 1 | 0 | 1 | 0 | 1998-1999 | 1998-1999 |  | Duitsland; onbekend |  |  |
| 359 | SV EMS | 1 | 0 | 1 | 0 | 1997-1998 | 1997-1998 |  |  |  |  |
| 360 | SV Herkenbosch | 1 | 0 | 1 | 0 | 1984-1985 | 1984-1985 |  | Nederland; onbekend |  |  |
| 361 | SV Herkenbosch '39 | 1 | 0 | 1 | 0 | 1985-1986 | 1985-1986 |  | Nederland; onbekend |  |  |
| 362 | SV Mönchengladbach | 1 | 0 | 1 | 0 | 1926-1927 | 1926-1927 |  | Duitsland; onbekend |  |  |
| 363 | SVH '39 | 1 | 0 | 1 | 0 | 1989-1990 | 1989-1990 |  | Nederland; onbekend |  |  |
| 364 | Shendyan Dind | 1 | 0 | 1 | 0 | 2004-2005 | 2004-2005 |  |  |  |  |
| 365 | Sparta | 1 | 0 | 1 | 0 | 1995-1996 | 1995-1996 |  |  | Sparta '18, Sparta (Sevenum), Sparta Rotterdam |  |
| 366 | Sparta (4e kl. am.) | 1 | 0 | 1 | 0 | 1973-1974 | 1973-1974 |  |  |  |  |
| 367 | Spfg. Jahn Forchheim | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 368 | Spiel und Sport (Bochum) | 1 | 0 | 1 | 0 | 1911-1912 | 1911-1912 | Bochum | Duitsland; onbekend |  |  |
| 369 | Sportclub Doesburg '65 | 1 | 0 | 1 | 0 | 1986-1987 | 1986-1987 |  | Nederland; onbekend |  |  |
| 370 | Sportclub Emma | 1 | 0 | 1 | 0 | 1948-1949 | 1948-1949 |  | Nederland; onbekend |  |  |
| 371 | Sportfreunde Siegen | 1 | 0 | 1 | 0 | 1960-1961 | 1960-1961 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 372 | Sporting Lissabon | 1 | 0 | 1 | 0 | 1993-1994 | 1993-1994 |  | Portugal; onbekend |  |  |
| 373 | Staatsmijn Emma | 1 | 0 | 1 | 0 | 1937-1938 | 1937-1938 |  | Nederland; onbekend |  |  |
| 374 | Staatsmijn Maurits | 1 | 1 | 0 | 0 | 1937-1938 | 1937-1938 |  | Nederland; onbekend |  |  |
| 375 | Stade Leuven | 1 | 0 | 1 | 0 | 1962-1963 | 1962-1963 |  | België; onbekend (in de krant Stade Louvain) |  |  |
| 376 | Stein | 1 | 1 | 0 | 0 | 1935-1936 | 1935-1936 |  | Nederland; onbekend |  |  |
| 377 | Stork (Boxmeer) | 1 | 0 | 1 | 0 | 1987-1988 | 1987-1988 | Boxmeer | Nederland; onbekend |  |  |
| 378 | Streekelftal | 1 | 0 | 1 | 0 | 1983-1984 | 1983-1984 |  |  |  |  |
| 379 | Streekelftal Breyell | 1 | 0 | 1 | 0 | 1977-1978 | 1977-1978 |  |  |  |  |
| 380 | Streekelftal Horst / Venray | 1 | 0 | 1 | 0 | 1970-1971 | 1970-1971 |  | Nederland; onbekend |  |  |
| 381 | Streekelftal Meerlo | 1 | 0 | 1 | 0 | 1974-1975 | 1974-1975 |  | Nederland; onbekend |  |  |
| 382 | Suriname | 1 | 0 | 1 | 0 | 2008-2009 | 2008-2009 |  | Suriname; onbekend |  |  |
| 383 | Swift | 1 | 0 | 1 | 0 | 1976-1977 | 1976-1977 |  | Nederland; onbekend |  |  |
| 384 | Swift '36 | 1 | 0 | 1 | 0 | 1998-1999 | 1998-1999 |  | Nederland; onbekend |  |  |
| 385 | TEC | 1 | 0 | 1 | 0 | 1953-1954 | 1953-1954 |  |  |  |  |
| 386 | THOR 2 (Venlo) | 1 | 0 | 0 | 1 | 1904-1905 | 1904-1905 | Venlo | Nederland; onbekend |  |  |
| 387 | TOP '27 | 1 | 0 | 1 | 0 | 2001-2002 | 2001-2002 |  | Nederland; onbekend |  |  |
| 388 | TROS Elftal | 1 | 0 | 1 | 0 | 1974-1975 | 1974-1975 |  | Nederland; onbekend |  |  |
| 389 | TSV Altenfurth | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 390 | TSV Giesen | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 391 | TUS Grevenbroich | 1 | 0 | 1 | 0 | 1983-1984 | 1983-1984 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 392 | Tegels Elftal | 1 | 0 | 1 | 0 | 1992-1993 | 1992-1993 |  | Nederland; onbekend |  |  |
| 393 | Tongeren | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  | België; onbekend |  |  |
| 394 | Tottenham Hotspur | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  | Engeland; onbekend |  |  |
| 395 | UDI '19 | 1 | 0 | 1 | 0 | 1992-1993 | 1992-1993 |  | Nederland; onbekend |  |  |
| 396 | USC Bardolino | 1 | 0 | 1 | 0 | 1985-1986 | 1985-1986 |  | Italië; onbekend |  |  |
| 397 | UVV | 1 | 0 | 1 | 0 | 1936-1937 | 1936-1937 |  | Nederland; onbekend |  |  |
| 398 | Union Hamborn | 1 | 0 | 1 | 0 | 1926-1927 | 1926-1927 |  | Duitsland; onbekend |  |  |
| 399 | Union Krefeld | 1 | 0 | 1 | 0 | 1955-1956 | 1955-1956 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 400 | Urk | 1 | 0 | 1 | 0 | 1999-2000 | 1999-2000 |  | Nederland; onbekend |  |  |
| 401 | VSCO | 1 | 0 | 1 | 0 | 1988-1989 | 1988-1989 |  |  |  |  |
| 402 | VV Boekel | 1 | 0 | 1 | 0 | 2005-2006 | 2005-2006 |  | Nederland; onbekend |  |  |
| 403 | VVOP | 1 | 0 | 1 | 0 | 1988-1989 | 1988-1989 |  |  |  |  |
| 404 | VVV Oude Glorie | 1 | 0 | 1 | 0 | 1963-1964 | 1963-1964 |  | Nederland; onbekend |  |  |
| 405 | VVV-Venlo (uitshirt) | 1 | 0 | 1 | 0 | 2024-2025 | 2024-2025 |  | Nederland; onbekend |  |  |
| 406 | Valkenswaard | 1 | 0 | 1 | 0 | 1969-1970 | 1969-1970 |  | Nederland; onbekend |  |  |
| 407 | Velbert | 1 | 0 | 1 | 0 | 1970-1971 | 1970-1971 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 408 | Venloosch elftal | 1 | 0 | 1 | 0 | 1920-1921 | 1920-1921 |  |  |  |  |
| 409 | Venlosche Selectie | 1 | 0 | 1 | 0 | 1989-1990 | 1989-1990 |  | Nederland; onbekend |  |  |
| 410 | Vesta | 1 | 0 | 1 | 0 | 1969-1970 | 1969-1970 |  |  |  |  |
| 411 | VfB Stuttgart II | 1 | 0 | 1 | 0 | 2011-2012 | 2011-2012 |  | Duitsland; onbekend |  |  |
| 412 | VfB Wissen | 1 | 0 | 1 | 0 | 1960-1961 | 1960-1961 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 413 | Vianen Vooruit | 1 | 0 | 1 | 0 | 1994-1995 | 1994-1995 |  | Nederland; onbekend |  |  |
| 414 | Victoria | 1 | 0 | 1 | 0 | 1983-1984 | 1983-1984 |  |  |  |  |
| 415 | Viktoria Berlijn | 1 | 0 | 1 | 0 | 1958-1959 | 1958-1959 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 416 | Viktoria Goch | 1 | 0 | 1 | 0 | 1985-1986 | 1985-1986 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 417 | Vitesse (3e kl. am.) | 1 | 0 | 1 | 0 | 1975-1976 | 1975-1976 |  |  |  |  |
| 418 | Vriendenschaar (Tiel) | 1 | 1 | 0 | 0 | 1906-1907 | 1906-1907 | Tiel | Nederland; onbekend |  |  |
| 419 | Vroomshoopse Boys | 1 | 0 | 1 | 0 | 1986-1987 | 1986-1987 |  | Nederland; onbekend |  |  |
| 420 | Wacker Wien | 1 | 0 | 1 | 0 | 1956-1957 | 1956-1957 |  | Oostenrijk; onbekend |  |  |
| 421 | Waubachse Boys | 1 | 1 | 0 | 0 | 1949-1950 | 1949-1950 |  | Nederland; onbekend |  |  |
| 422 | West Bromwich Albion | 1 | 0 | 1 | 0 | 2010-2011 | 2010-2011 |  | Engeland; onbekend |  |  |
| 423 | Westlands Elftal | 1 | 0 | 1 | 0 | 2015-2016 | 2015-2016 |  | Nederland; onbekend |  |  |
| 424 | Wetzlar | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 425 | Wiener Sportklub | 1 | 0 | 1 | 0 | 1954-1955 | 1954-1955 |  | Oostenrijk; onbekend |  |  |
| 426 | Willem II 2 (Tilburg) | 1 | 1 | 0 | 0 | 1906-1907 | 1906-1907 | Tilburg | Nederland; onbekend |  |  |
| 427 | Winterslag | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  | België; onbekend |  |  |
| 428 | Winterswijk | 1 | 0 | 1 | 0 | 1977-1978 | 1977-1978 |  | Nederland; onbekend |  |  |
| 429 | Wit Groen (Vaals) | 1 | 0 | 1 | 0 | 1977-1978 | 1977-1978 | Vaals | Nederland; onbekend |  |  |
| 430 | Wit-Zwart | 1 | 1 | 0 | 0 | 1942-1943 | 1942-1943 |  | Nederland; onbekend |  |  |
| 431 | Witten 07 | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 |  | West-Duitsland; onbekend (land ten tijde van de duels) |  |  |
| 432 | Wuustwezel | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  | België; onbekend |  |  |
| 433 | Wylre | 1 | 0 | 1 | 0 | 1995-1996 | 1995-1996 |  | Nederland; onbekend |  |  |
| 434 | ZFC Zeilberg | 1 | 0 | 1 | 0 | 1985-1986 | 1985-1986 |  | Nederland; onbekend |  |  |
| 435 | Zagreb | 1 | 0 | 1 | 0 | 1955-1956 | 1955-1956 |  | Joegoslavië; onbekend (land ten tijde van het duel (1956); een club uit Zagreb, welke club staat niet vast) |  |  |
| 436 | Zamalek | 1 | 0 | 1 | 0 | 2000-2001 | 2000-2001 |  | Egypte; onbekend |  |  |
