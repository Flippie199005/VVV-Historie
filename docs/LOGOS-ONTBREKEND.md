# Tegenstanders zonder logo

Gegenereerd door `pipeline/beelden/logos_ontbrekend.py` (rol E) uit `site/data.json` en `site/clublogos.json`;
niet met de hand bewerken. De kolom *Gevonden (bron/licentie)* komt uit `pipeline/beelden/logos_gevonden.json`.
Zet een gevonden logo in `pipeline/clublogos.json` + `site/logos/`; daarna valt de club bij de volgende run van de lijst.

**Hoe de lijst gemaakt is.** Tabel 1 telt precies zoals `build_stats.py` (`stats.json` → `dekking.logo.zonder_logo`,
dat alleen de top 25 geeft): tegenstanders in officiële duels (competitie, KNVB-beker, nacompetitie, Europees) in het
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

**Totalen.** Tegenstanders in de data: 642; met logo (of moederclub met logo): 156. Betaald voetbal officieel: 128 tegenstanders, waarvan 56 zonder logo (223 duels). Overige tegenstanders zonder logo: 430 (1136 duels).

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
| FC Vlaardingen | aangeleverd (21-12-2026): logo FC Vlaardingen '74, periode vanaf 1974-75 (opgenomen); daarvoor (Fortuna) nog geen logo |
| FC Wageningen | aangeleverd (21-12-2026): logo WVV, als standaardlogo zonder periode (opgenomen) |
| Ferencváros | aangeleverd (21-12-2026): logo Ferencvárosi Torna Club, standaardlogo (keuze Dave 21-12-2026; vermoedelijk het huidige logo, de duels waren in 1977-78) |
| NAC | aangeleverd (22-12-2026): schild N.A.C. (zelfde als NAC Breda tot 1968), voor de duels 1915-1944 (opgenomen) |
| NAC Breda | aangeleverd (22-12-2026): overzicht van alle NAC-logo's; schild N.A.C. (bestaande SVG) t/m 1967-68 en vanaf 2012-13, 'nac' 1968-69 t/m 1973-74, ringen met kroon 1974-75 t/m 1978-79, ringen-variant 1979-80 t/m 1995-96, leeuwenschild 1996-97 t/m 2011-12 (opgenomen) |
| NOAD | aangeleverd (21-12-2026): logo N.O.A.D. (Tilburg), als standaardlogo zonder periode (opgenomen); alleen alias 'NOAD Tilburg' |
| PSV | aangeleverd (22-12-2026): logo-overzicht van PSV, twaalf periodelogo's van Philips-sport (t/m 1932-33) tot EST 1913 (2014-15 t/m 2015-16), daarna de bestaande SVG; PH-sport 1913-1917 niet opgenomen (geen duels vóór 1922-23) (opgenomen) |
| Racing Club Heemstede | aangeleverd (21-12-2026): logo Racing-Club Heemstede, als standaardlogo zonder periode (opgenomen) |
| SC Amersfoort | aangeleverd (21-12-2026): logo SC Amersfoort, periode vanaf 1973-74 (opgenomen); daarvoor (HVC) nog geen logo |
| SC Genemuiden | aangeleverd (21-12-2026): logo Sportclub Genemuiden, als standaardlogo zonder periode (opgenomen) |
| SVV | aangeleverd (21-12-2026): logo SVV (Schiedam), als standaardlogo zonder periode (opgenomen); SVV/Dordrecht'90 valt in de data onder FC Dordrecht en krijgt dit logo niet |
| Xerxes | aangeleverd (21-12-2026): logo R.F.C. Xerxes als standaardlogo (opgenomen); daarnaast logo Xerxes/DHC '66 als periode vanaf 1966-67 (opgenomen). In de data is het laatste duel tegen Xerxes op 13-3-1966 (1965-66); Xerxes/DHC komt als tegenstander niet voor |

## 1. Betaald voetbal, officiële duels

| # | Club | Duels officieel | Alle duels | Eerste seizoen | Laatste seizoen | Plaats | Land en status | Naamovereenkomst met logo | Gevonden (bron/licentie) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fortuna '54 | 17 | 19 | 1954-1955 | 1965-1966 |  | Nederland; opgeheven/opgegaan (opgegaan in Fortuna Sittard (1968)) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 2 | SC Enschede | 15 | 17 | 1954-1955 | 1962-1963 |  | Nederland; bestaat (betaald voetbal opgegaan in FC Twente (1965), amateurclub bestaat nog) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 3 | DOS | 14 | 17 | 1955-1956 | 1961-1962 |  | Nederland; opgeheven/opgegaan (opgegaan in FC Utrecht (1970)) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 4 | Holland Sport | 12 | 13 | 1958-1959 | 1967-1968 |  | Nederland; opgeheven/opgegaan (opgegaan in FC Den Haag (1971)) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 5 | Limburgia | 12 | 35 | 1955-1956 | 1970-1971 | Brunssum (speelplaats uitduels) | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons; 'Limburgia Logo.png' op Commons is van een bakkerij, niet van de club |
| 6 | FC Amsterdam | 10 | 10 | 1976-1977 | 1981-1982 |  | Nederland; opgeheven/opgegaan (opgeheven in 1982) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 7 | Baronie | 9 | 9 | 1963-1964 | 1970-1971 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 8 | EDO | 9 | 10 | 1966-1967 | 1987-1988 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons; 'EDO Logo.png' op Commons is van de Amerikaanse marine, niet van de club |
| 9 | Sittardia | 9 | 18 | 1959-1960 | 1965-1966 |  | Nederland; opgeheven/opgegaan (opgegaan in Fortuna Sittard (1968)) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 10 | Alkmaar '54 | 8 | 10 | 1954-1955 | 1965-1966 |  | Nederland; opgeheven/opgegaan (opgegaan in AZ '67 (1967)) |  | niet gevonden: geen eigen nl.wikipedia-artikel (verwijst naar Geschiedenis van AZ), niet op Commons |
| 11 | DHC | 8 | 9 | 1962-1963 | 1965-1966 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 12 | Hermes DVS | 8 | 11 | 1966-1967 | 1970-1971 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 13 | SC Gooiland | 8 | 9 | 1966-1967 | 1970-1971 |  | Nederland; opgeheven/opgegaan (opgeheven in 1971) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 14 | Amsterdam | 7 | 7 | 1954-1955 | 1957-1958 |  | Nederland; opgeheven/opgegaan (BVC Amsterdam, opgegaan in FC Amsterdam (1972)) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 15 | Enschedese Boys | 7 | 7 | 1958-1959 | 1964-1965 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 16 | SC Drente | 7 | 7 | 1958-1959 | 1970-1971 |  | Nederland; opgeheven/opgegaan (opgeheven in 1971) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 17 | Zwolsche Boys | 5 | 7 | 1964-1965 | 1968-1969 |  | Nederland; opgeheven/opgegaan (opgegaan in PEC Zwolle (1971)) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 18 | Gemert | 3 | 4 | 1998-1999 | 2002-2003 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 19 | VCV Zeeland | 3 | 3 | 1986-1987 | 1990-1991 |  | Nederland; bestaat (nu VC Vlissingen) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 20 | Wilhelmina | 3 | 38 | 1965-1966 | 1966-1967 |  | Nederland; onbekend | Wilhelmina '08, Wilhelmina'08 | twijfel over de club: 'Wilhelmina' is op nl.wikipedia een doorverwijspagina en de naam staat in data.json voor meer clubs (Vught 1913, profduels 1965-67); eerst vaststellen welke club (A/B) |
| 21 | BVC Rotterdam | 2 | 2 | 1954-1955 | 1954-1955 |  |  |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 22 | Be Quick | 2 | 2 | 1954-1955 | 1954-1955 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons (artikel Be Quick 1887); 'Be Quick '28 (logo).svg' is een andere club |
| 23 | Bennekom | 2 | 2 | 1996-1997 | 2001-2002 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 24 | DOVO | 2 | 2 | 1988-1989 | 1999-2000 |  | Nederland; bestaat |  | niet opgenomen: op Commons alleen de logo's vanaf 2024 en 2025 (publiek domein resp. CC BY-SA 4.0), veel later dan de duels (1988-2000) |
| 25 | Foggia | 2 | 2 | 1977-1978 | 1977-1978 |  | Italië; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 26 | Hilversum | 2 | 2 | 1966-1967 | 1966-1967 |  | Nederland; onbekend |  | twijfel over de club: nl.wikipedia 'FC Hilversum' zonder logo; niet zeker dat dit de 'Hilversum' van 1966-67 is |
| 27 | OJC Rosmalen | 2 | 2 | 2003-2004 | 2005-2006 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 28 | Olympique Lyon | 2 | 2 | 1977-1978 | 1977-1978 |  | Frankrijk; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 29 | Rigtersbleek | 2 | 2 | 1955-1956 | 1955-1956 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 30 | SV TOP | 2 | 2 | 2000-2001 | 2001-2002 |  | Nederland; bestaat (amateurclub uit Oss; niet hetzelfde als TOP Oss) |  |  |
| 31 | Tubantia | 2 | 2 | 1966-1967 | 1966-1967 |  | Nederland; onbekend |  | twijfel over de club: nl.wikipedia 'HVV Tubantia' zonder logo; niet zeker dat dit de 'Tubantia' van 1966-67 is |
| 32 | VSV | 2 | 2 | 1954-1955 | 1954-1955 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 33 | Örgryte IS | 2 | 2 | 1960-1961 | 1960-1961 |  | Zweden; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 34 | BVC Den Haag | 1 | 1 | 1954-1955 | 1954-1955 |  |  |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 35 | BVC Utrecht | 1 | 1 | 1954-1955 | 1954-1955 |  |  |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 36 | Caesar | 1 | 4 | 1981-1982 | 1981-1982 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 37 | De Valk | 1 | 41 | 1960-1961 | 1960-1961 | Valkenswaard (speelplaats uitduels) | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 38 | EHC | 1 | 7 | 2000-2001 | 2000-2001 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 39 | Excelsior Maassluis | 1 | 1 | 2005-2006 | 2005-2006 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 40 | Geldrop | 1 | 9 | 1993-1994 | 1993-1994 |  | Nederland; onbekend (amateurclub uit Geldrop (VV Geldrop; in het clubarchief "Geldrop / AEK"); niet AEK Athene) |  |  |
| 41 | IJsselmeervogels | 1 | 1 | 1984-1985 | 1984-1985 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 42 | Kozakken Boys | 1 | 1 | 1992-1993 | 1992-1993 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 43 | OSS '20 | 1 | 1 | 1958-1959 | 1958-1959 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 44 | Oldenzaal | 1 | 1 | 1956-1957 | 1956-1957 |  | Nederland; bestaat |  | niet opgenomen: op Commons alleen het wapen versie 2022 (CC BY 4.0), veel later dan het duel (1957) |
| 45 | Oranje Nassau | 1 | 1 | 1983-1984 | 1983-1984 |  | Nederland; onbekend |  | twijfel over de club: 'Oranje Nassau (voetbalclub)' is een doorverwijspagina (Groningen, Almelo …); welke club speelde in 1983? |
| 46 | Quick '20 | 1 | 1 | 1991-1992 | 1991-1992 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 47 | Rapid '54 | 1 | 1 | 1954-1955 | 1954-1955 |  |  |  | niet opgenomen: geen eigen artikel, nl.wikipedia verwijst naar Rapid JC (latere fusieclub); het logo van Rapid JC hoort niet bij Rapid '54 (1954-55) |
| 48 | Rheden | 1 | 2 | 1991-1992 | 1991-1992 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 49 | Rijnsburgse Boys | 1 | 1 | 2004-2005 | 2004-2005 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 50 | Rohda Raalte | 1 | 1 | 1982-1983 | 1982-1983 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 51 | SV Meerssen | 1 | 3 | 1994-1995 | 1994-1995 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 52 | Schijndel | 1 | 2 | 2002-2003 | 2002-2003 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 53 | Spijkenisse | 1 | 1 | 1990-1991 | 1990-1991 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 54 | Standaard | 1 | 3 | 1962-1963 | 1962-1963 |  | Nederland; onbekend |  | twijfel over de club: 'Standaard' is een doorverwijspagina; welke club speelde in 1962 (beker)? |
| 55 | Twentse Profs | 1 | 1 | 1954-1955 | 1954-1955 |  |  |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 56 | Westlandia | 1 | 1 | 2018-2019 | 2018-2019 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |

Seizoenen in tabel 1: eerste en laatste seizoen met een officieel duel in het betaald voetbal.

## 2. Amateurtijd, oefenduels en overige duels

Duels: A = officieel in de amateurtijd, V = oefenduel, X/O = niet meegeteld of type onbekend.

| # | Club | Duels | A | V | X/O | Eerste seizoen | Laatste seizoen | Plaats | Land en status | Naamovereenkomst met logo | Gevonden (bron/licentie) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Helmond | 54 | 46 | 8 | 0 | 1911-1912 | 1951-1952 | Helmond (speelplaats uitduels) |  | Helmond Sport |  |
| 2 | VOS | 39 | 25 | 14 | 0 | 1922-1923 | 2013-2014 |  |  |  |  |
| 3 | Tegelen | 35 | 32 | 3 | 0 | 1926-1927 | 1941-1942 | Tegelen (speelplaats uitduels) |  |  |  |
| 4 | MVV | 32 | 24 | 8 | 0 | 1909-1910 | 1944-1945 |  |  | MVV Maastricht |  |
| 5 | Helmondia | 28 | 23 | 5 | 0 | 1908-1909 | 1950-1951 | Helmond (speelplaats uitduels) |  |  |  |
| 6 | Brabantia | 22 | 22 | 0 | 0 | 1941-1942 | 1953-1954 |  |  |  |  |
| 7 | RFC Roermond | 22 | 13 | 9 | 0 | 1922-1923 | 1950-1951 | Roermond (speelplaats uitduels) |  |  |  |
| 8 | Velocitas | 19 | 19 | 0 | 0 | 1913-1914 | 1947-1948 | Breda (speelplaats uitduels) |  |  |  |
| 9 | Picus | 18 | 16 | 1 | 1 | 1931-1932 | 1939-1940 | Eindhoven (speelplaats uitduels) |  |  |  |
| 10 | Volharding | 16 | 0 | 16 | 0 | 1964-1965 | 2004-2005 |  |  |  |  |
| 11 | Bleijerheide | 15 | 13 | 2 | 0 | 1926-1927 | 1953-1954 |  |  |  |  |
| 12 | Juliana | 14 | 8 | 6 | 0 | 1924-1925 | 1990-1991 |  |  |  |  |
| 13 | Middelburg | 14 | 14 | 0 | 0 | 1916-1917 | 1932-1933 | Middelburg (speelplaats uitduels) |  |  |  |
| 14 | Gudok | 13 | 13 | 0 | 0 | 1925-1926 | 1932-1933 | Tilburg (speelplaats uitduels) |  |  |  |
| 15 | TAC | 12 | 12 | 0 | 0 | 1922-1923 | 1933-1934 |  |  |  |  |
| 16 | Boxtel | 11 | 11 | 0 | 0 | 1922-1923 | 1929-1930 | Boxtel (speelplaats uitduels) |  |  |  |
| 17 | Maurits | 11 | 11 | 0 | 0 | 1940-1941 | 1951-1952 |  |  |  |  |
| 18 | VVV '03 | 11 | 0 | 11 | 0 | 1974-1975 | 2014-2015 |  |  |  |  |
| 19 | ESV | 10 | 10 | 0 | 0 | 1935-1936 | 1939-1940 | Eindhoven (speelplaats uitduels) |  |  |  |
| 20 | Sittard | 10 | 6 | 4 | 0 | 1927-1928 | 1940-1941 | Sittard (speelplaats uitduels) |  |  |  |
| 21 | Belfeldia | 9 | 0 | 9 | 0 | 1970-1971 | 1999-2000 |  |  |  |  |
| 22 | GSC (Roermond) | 9 | 8 | 1 | 0 | 1910-1911 | 1913-1914 | Roermond |  |  |  |
| 23 | MSV | 9 | 8 | 1 | 0 | 1912-1913 | 1917-1918 |  |  | MSV Duisburg |  |
| 24 | WSC | 9 | 9 | 0 | 0 | 1932-1933 | 1939-1940 | Waalwijk (speelplaats uitduels) |  |  |  |
| 25 | Bredania | 8 | 8 | 0 | 0 | 1919-1920 | 1926-1927 |  |  |  |  |
| 26 | Hero | 8 | 8 | 0 | 0 | 1930-1931 | 1938-1939 | Breda (speelplaats uitduels) |  |  |  |
| 27 | LONGA | 8 | 8 | 0 | 0 | 1946-1947 | 1953-1954 |  |  |  |  |
| 28 | Nevelo | 8 | 8 | 0 | 0 | 1939-1940 | 1943-1944 |  |  |  |  |
| 29 | Quick (Nijmegen) | 8 | 0 | 8 | 0 | 1913-1914 | 1951-1952 | Nijmegen |  |  |  |
| 30 | RFC | 8 | 0 | 8 | 0 | 1964-1965 | 1993-1994 |  |  |  |  |
| 31 | HBS | 7 | 6 | 1 | 0 | 1951-1952 | 2016-2017 |  |  |  |  |
| 32 | Roermond | 7 | 3 | 4 | 0 | 1927-1928 | 1999-2000 |  |  |  |  |
| 33 | Sittardsche Boys | 7 | 6 | 1 | 0 | 1940-1941 | 1949-1950 | Sittard (speelplaats uitduels) |  |  |  |
| 34 | Emma (Dordrecht) | 6 | 6 | 0 | 0 | 1951-1952 | 1953-1954 | Dordrecht |  |  |  |
| 35 | Emma (Treebeek) | 6 | 6 | 0 | 0 | 1945-1946 | 1950-1951 | Treebeek |  |  |  |
| 36 | HEC | 6 | 5 | 0 | 1 | 1928-1929 | 1930-1931 | Waalwijk (speelplaats uitduels) |  |  |  |
| 37 | Kolping SDW | 6 | 5 | 1 | 0 | 1940-1941 | 1943-1944 |  |  |  |  |
| 38 | Longa | 6 | 4 | 2 | 0 | 1923-1924 | 1938-1939 |  |  |  |  |
| 39 | TSC | 6 | 6 | 0 | 0 | 1937-1938 | 1948-1949 | Oosterhout (speelplaats uitduels) |  |  |  |
| 40 | Tivoli | 6 | 6 | 0 | 0 | 1937-1938 | 1943-1944 |  |  |  |  |
| 41 | VIOST | 6 | 6 | 0 | 0 | 1941-1942 | 1943-1944 |  |  |  |  |
| 42 | VfB 1903 Kleve | 6 | 0 | 6 | 0 | 1909-1910 | 1912-1913 | Kleve (speelplaats uitduels) |  |  |  |
| 43 | Almania | 5 | 2 | 3 | 0 | 1940-1941 | 1980-1981 |  |  |  |  |
| 44 | Concordia (Maastricht) | 5 | 4 | 0 | 1 | 1909-1910 | 1910-1911 | Maastricht |  |  |  |
| 45 | Venlo | 5 | 0 | 5 | 0 | 1968-1969 | 1989-1990 |  |  |  |  |
| 46 | Wilhelmina (Roermond) | 5 | 0 | 3 | 2 | 1905-1906 | 1908-1909 | Roermond |  |  |  |
| 47 | 't Zesde | 4 | 4 | 0 | 0 | 1913-1914 | 1919-1920 |  |  |  |  |
| 48 | DOSKO | 4 | 4 | 0 | 0 | 1920-1921 | 1921-1922 |  |  |  |  |
| 49 | De Spechten | 4 | 4 | 0 | 0 | 1945-1946 | 1948-1949 |  |  |  |  |
| 50 | Deurne | 4 | 0 | 4 | 0 | 1973-1974 | 2009-2010 |  |  |  |  |
| 51 | Duits Militair Elftal | 4 | 0 | 4 | 0 | 1972-1973 | 1976-1977 |  |  |  |  |
| 52 | FCV | 4 | 0 | 4 | 0 | 1978-1979 | 2016-2017 |  |  |  |  |
| 53 | HBS (Maastricht) | 4 | 4 | 0 | 0 | 1909-1910 | 1910-1911 | Maastricht |  |  |  |
| 54 | Leonidas | 4 | 0 | 4 | 0 | 1981-1982 | 1997-1998 |  |  |  |  |
| 55 | Lierse SK | 4 | 0 | 4 | 0 | 1976-1977 | 2011-2012 |  |  |  |  |
| 56 | Montagnards | 4 | 0 | 4 | 0 | 1965-1966 | 1983-1984 |  |  |  |  |
| 57 | Patronaat (Maastricht) | 4 | 3 | 0 | 1 | 1909-1910 | 1910-1911 | Maastricht |  |  |  |
| 58 | Preussen (Krefeld) | 4 | 0 | 4 | 0 | 1911-1912 | 1939-1940 | Krefeld |  |  |  |
| 59 | RVV | 4 | 2 | 2 | 0 | 1915-1916 | 1996-1997 |  |  |  |  |
| 60 | SV Lottum | 4 | 0 | 4 | 0 | 1988-1989 | 2000-2001 |  |  |  |  |
| 61 | SVN | 4 | 0 | 4 | 0 | 1978-1979 | 1990-1991 |  |  |  |  |
| 62 | VCH | 4 | 0 | 4 | 0 | 1989-1990 | 2011-2012 |  |  |  |  |
| 63 | Vlissingen | 4 | 4 | 0 | 0 | 1946-1947 | 1947-1948 |  |  |  |  |
| 64 | Waalwijk | 4 | 4 | 0 | 0 | 1926-1927 | 1927-1928 | Waalwijk (speelplaats uitduels) |  |  |  |
| 65 | Weert'08 | 4 | 4 | 0 | 0 | 1941-1942 | 1942-1943 |  |  |  |  |
| 66 | Willem I | 4 | 2 | 2 | 0 | 1937-1938 | 1940-1941 |  |  |  |  |
| 67 | 1. FC Viersen 05 | 3 | 0 | 3 | 0 | 1978-1979 | 1989-1990 |  |  |  |  |
| 68 | Bevo | 3 | 0 | 3 | 0 | 1969-1970 | 1974-1975 |  |  |  |  |
| 69 | Duisburger SpV | 3 | 0 | 3 | 0 | 1909-1910 | 1955-1956 |  |  |  |  |
| 70 | Enschede | 3 | 0 | 3 | 0 | 1937-1938 | 1949-1950 |  |  |  |  |
| 71 | FC Oda | 3 | 0 | 3 | 0 | 1985-1986 | 1997-1998 |  |  |  |  |
| 72 | GRVC Rolduc | 3 | 0 | 3 | 0 | 1907-1908 | 1909-1910 |  |  |  |  |
| 73 | Helmond 2 (HVV Helmond) | 3 | 2 | 1 | 0 | 1906-1907 | 1906-1907 | Helmond (speelplaats uitduels) |  |  |  |
| 74 | Hoensbroek | 3 | 3 | 0 | 0 | 1929-1930 | 1948-1949 |  |  |  |  |
| 75 | Kaldenkirchen | 3 | 0 | 3 | 0 | 1964-1965 | 1967-1968 |  |  |  |  |
| 76 | OFI Kreta | 3 | 0 | 3 | 0 | 1991-1992 | 2013-2014 |  |  |  |  |
| 77 | Palemig | 3 | 2 | 1 | 0 | 1929-1930 | 1938-1939 | Palemig (speelplaats uitduels) |  |  |  |
| 78 | Quick Boys | 3 | 0 | 3 | 0 | 1989-1990 | 2010-2011 |  |  |  |  |
| 79 | RK SVO | 3 | 0 | 3 | 0 | 1990-1991 | 1998-1999 |  |  |  |  |
| 80 | SVVH | 3 | 0 | 3 | 0 | 1981-1982 | 1988-1989 |  |  |  |  |
| 81 | THOR Waterschei | 3 | 0 | 3 | 0 | 1958-1959 | 1978-1979 |  |  |  |  |
| 82 | TSV | 3 | 2 | 1 | 0 | 1922-1923 | 1957-1958 |  |  |  |  |
| 83 | Theole | 3 | 2 | 1 | 0 | 1937-1938 | 1952-1953 |  |  |  |  |
| 84 | VSC (Tilburg) | 3 | 3 | 0 | 0 | 1925-1926 | 1925-1926 | Tilburg |  |  |  |
| 85 | Zaltbommel | 3 | 3 | 0 | 0 | 1925-1926 | 1926-1927 |  |  |  |  |
| 86 | 't Gooi | 2 | 1 | 1 | 0 | 1916-1917 | 1951-1952 |  |  |  |  |
| 87 | 't Tweede | 2 | 2 | 0 | 0 | 1922-1923 | 1922-1923 |  |  |  |  |
| 88 | Al Jazira | 2 | 0 | 2 | 0 | 2004-2005 | 2005-2006 |  |  |  |  |
| 89 | Alliance | 2 | 1 | 0 | 1 | 1922-1923 | 1922-1923 |  |  |  |  |
| 90 | Bahia | 2 | 0 | 2 | 0 | 1956-1957 | 1956-1957 |  |  |  |  |
| 91 | Baronie-DNL | 2 | 2 | 0 | 0 | 1946-1947 | 1946-1947 |  |  |  |  |
| 92 | Beerschot | 2 | 0 | 2 | 0 | 1987-1988 | 1990-1991 |  |  |  |  |
| 93 | Bismarck (Krefeld) | 2 | 0 | 2 | 0 | 1908-1909 | 1908-1909 | Krefeld |  |  |  |
| 94 | Blackburn Rovers | 2 | 0 | 2 | 0 | 1956-1957 | 1959-1960 |  |  |  |  |
| 95 | Borussia (Mönchengladbach) | 2 | 0 | 2 | 0 | 1907-1908 | 1909-1910 | Mönchengladbach |  |  |  |
| 96 | Breda | 2 | 2 | 0 | 0 | 1935-1936 | 1935-1936 |  |  |  |  |
| 97 | DEVO | 2 | 2 | 0 | 0 | 1926-1927 | 1926-1927 |  |  |  |  |
| 98 | De Baronie | 2 | 2 | 0 | 0 | 1936-1937 | 1936-1937 |  |  |  |  |
| 99 | Dongen | 2 | 2 | 0 | 0 | 1931-1932 | 1931-1932 |  |  |  |  |
| 100 | Egchel | 2 | 0 | 2 | 0 | 1968-1969 | 1969-1970 |  |  |  |  |
| 101 | Excelsior (4e kl. am.) | 2 | 0 | 2 | 0 | 1983-1984 | 1985-1986 |  |  |  |  |
| 102 | FC Müllheim | 2 | 0 | 2 | 0 | 1972-1973 | 1973-1974 |  |  |  |  |
| 103 | Feijenoord | 2 | 0 | 2 | 0 | 1947-1948 | 1951-1952 |  |  |  |  |
| 104 | GFC '33 | 2 | 0 | 2 | 0 | 1973-1974 | 1984-1985 |  |  |  |  |
| 105 | Germania (Hilden) | 2 | 0 | 2 | 0 | 1911-1912 | 1912-1913 | Hilden |  |  |  |
| 106 | Getafe | 2 | 0 | 2 | 0 | 2007-2008 | 2011-2012 |  |  |  |  |
| 107 | Goes | 2 | 2 | 0 | 0 | 1943-1944 | 1943-1944 |  |  |  |  |
| 108 | Grashoek | 2 | 0 | 2 | 0 | 1984-1985 | 1994-1995 |  |  |  |  |
| 109 | HRC '27 | 2 | 0 | 2 | 0 | 1976-1977 | 2000-2001 |  |  |  |  |
| 110 | Hapoel Kfar Saba | 2 | 0 | 2 | 0 | 2001-2002 | 2006-2007 |  |  |  |  |
| 111 | Helden | 2 | 0 | 2 | 0 | 1989-1990 | 1997-1998 |  |  |  |  |
| 112 | Heythuysen | 2 | 0 | 2 | 0 | 1984-1985 | 1991-1992 |  |  |  |  |
| 113 | KFC Turnhout | 2 | 0 | 2 | 0 | 1990-1991 | 2001-2002 |  |  |  |  |
| 114 | KSV Horn | 2 | 0 | 2 | 0 | 1985-1986 | 2016-2017 |  |  |  |  |
| 115 | Kerkrade | 2 | 2 | 0 | 0 | 1949-1950 | 1949-1950 |  |  |  |  |
| 116 | Kimbria | 2 | 2 | 0 | 0 | 1940-1941 | 1940-1941 |  |  |  |  |
| 117 | Linne | 2 | 0 | 2 | 0 | 1980-1981 | 1981-1982 |  |  |  |  |
| 118 | Megacles | 2 | 0 | 2 | 0 | 1982-1983 | 1982-1983 |  |  |  |  |
| 119 | Meidericher SpV | 2 | 0 | 2 | 0 | 1911-1912 | 1911-1912 |  |  |  |  |
| 120 | Nuenen | 2 | 0 | 2 | 0 | 1986-1987 | 2004-2005 |  |  |  |  |
| 121 | Olympia | 2 | 0 | 2 | 0 | 1982-1983 | 1992-1993 |  |  |  |  |
| 122 | Philips SV | 2 | 2 | 0 | 0 | 1921-1922 | 1921-1922 |  |  |  |  |
| 123 | Pope | 2 | 2 | 0 | 0 | 1927-1928 | 1927-1928 |  |  |  |  |
| 124 | RKMSV | 2 | 0 | 2 | 0 | 1989-1990 | 1992-1993 |  |  |  |  |
| 125 | RKTVV | 2 | 2 | 0 | 0 | 1946-1947 | 1946-1947 |  |  |  |  |
| 126 | RWD Molenbeek | 2 | 0 | 2 | 0 | 1977-1978 | 1979-1980 |  |  |  |  |
| 127 | Rhenania (Krefeld) | 2 | 0 | 2 | 0 | 1906-1907 | 1907-1908 | Krefeld |  |  |  |
| 128 | Rheydter SV | 2 | 0 | 2 | 0 | 1987-1988 | 1989-1990 |  |  |  |  |
| 129 | SCH | 2 | 0 | 2 | 0 | 1936-1937 | 1942-1943 |  |  |  |  |
| 130 | SVC 2000 | 2 | 0 | 2 | 0 | 2003-2004 | 2005-2006 |  |  |  |  |
| 131 | Schwarz-Weiss Essen | 2 | 0 | 2 | 0 | 1980-1981 | 1981-1982 |  |  |  |  |
| 132 | Sevenum | 2 | 1 | 1 | 0 | 1942-1943 | 1943-1944 |  |  |  |  |
| 133 | Sint Niklaas SK | 2 | 0 | 2 | 0 | 1991-1992 | 1992-1993 |  |  |  |  |
| 134 | Sparta (Eindhoven) | 2 | 2 | 0 | 0 | 1906-1907 | 1906-1907 | Eindhoven |  |  |  |
| 135 | Sportverein Gelsenkirchen | 2 | 0 | 2 | 0 | 1909-1910 | 1910-1911 |  |  |  |  |
| 136 | Stormvogels | 2 | 0 | 2 | 0 | 1953-1954 | 1981-1982 |  |  |  |  |
| 137 | Susteren | 2 | 0 | 2 | 0 | 1976-1977 | 1977-1978 |  |  |  |  |
| 138 | Swalmen | 2 | 0 | 2 | 0 | 1994-1995 | 1995-1996 |  |  |  |  |
| 139 | TAC (Tegelen) | 2 | 2 | 0 | 0 | 1920-1921 | 1923-1924 | Tegelen |  |  |  |
| 140 | TOP | 2 | 2 | 0 | 0 | 1939-1940 | 1939-1940 |  |  | TOP Oss |  |
| 141 | UEFA Jeugd (16-18 jaar) | 2 | 0 | 2 | 0 | 1975-1976 | 1979-1980 |  |  |  |  |
| 142 | Union Düsseldorf | 2 | 0 | 2 | 0 | 1910-1911 | 1910-1911 |  |  |  |  |
| 143 | VV Heerlen '16 | 2 | 2 | 0 | 0 | 1953-1954 | 1953-1954 |  |  |  |  |
| 144 | VVA (Amsterdam) | 2 | 0 | 2 | 0 | 1910-1911 | 1911-1912 | Amsterdam |  |  |  |
| 145 | Valkenburg | 2 | 2 | 0 | 0 | 1912-1913 | 1912-1913 |  |  |  |  |
| 146 | Verbroedering Geel | 2 | 0 | 2 | 0 | 2002-2003 | 2003-2004 |  |  |  |  |
| 147 | Vitesse '08 | 2 | 0 | 2 | 0 | 1973-1974 | 1997-1998 |  |  |  |  |
| 148 | Vitesse (Maastricht) | 2 | 0 | 0 | 2 | 1904-1905 | 1904-1905 | Maastricht |  |  |  |
| 149 | Wanssum | 2 | 0 | 2 | 0 | 1981-1982 | 1982-1983 |  |  |  |  |
| 150 | Waregem | 2 | 0 | 2 | 0 | 1988-1989 | 1989-1990 |  |  |  |  |
| 151 | West Ham United Development Squad | 2 | 0 | 2 | 0 | 2015-2016 | 2016-2017 |  |  |  |  |
| 152 | Wilhelmina (Maastricht) | 2 | 2 | 0 | 0 | 1910-1911 | 1910-1911 | Maastricht |  |  |  |
| 153 | Wormatia Worms | 2 | 0 | 2 | 0 | 1959-1960 | 1959-1960 |  |  |  |  |
| 154 | Zeelandia | 2 | 2 | 0 | 0 | 1913-1914 | 1913-1914 |  |  |  |  |
| 155 | (selectie) Walsberg | 1 | 0 | 1 | 0 | 2000-2001 | 2000-2001 |  |  |  |  |
| 156 | 1. FC Köln (comb.) | 1 | 0 | 1 | 0 | 1992-1993 | 1992-1993 |  |  |  |  |
| 157 | 1. FC Mönchengladbach | 1 | 0 | 1 | 0 | 2015-2016 | 2015-2016 |  |  |  |  |
| 158 | ADO | 1 | 0 | 1 | 0 | 1952-1953 | 1952-1953 |  |  | ADO Den Haag |  |
| 159 | ADS | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  |  |  |  |
| 160 | AFC (Amsterdam) | 1 | 1 | 0 | 0 | 1911-1912 | 1911-1912 | Amsterdam |  |  |  |
| 161 | Achilles 1894 | 1 | 0 | 1 | 0 | 1991-1992 | 1991-1992 |  |  |  |  |
| 162 | Al Massary | 1 | 0 | 1 | 0 | 2000-2001 | 2000-2001 |  |  |  |  |
| 163 | Al Shabab (SAU) | 1 | 0 | 1 | 0 | 2016-2017 | 2016-2017 |  |  |  |  |
| 164 | Alexandria (Apeldoorn) | 1 | 0 | 1 | 0 | 1983-1984 | 1983-1984 | Apeldoorn |  |  |  |
| 165 | Arnhemse Boys | 1 | 0 | 1 | 0 | 1996-1997 | 1996-1997 |  |  |  |  |
| 166 | Athletic de Bilbao | 1 | 0 | 1 | 0 | 1988-1989 | 1988-1989 |  |  |  |  |
| 167 | Avenir (België) | 1 | 0 | 1 | 0 | 1910-1911 | 1910-1911 |  |  |  |  |
| 168 | BSC Unisson | 1 | 0 | 1 | 0 | 2004-2005 | 2004-2005 |  |  |  |  |
| 169 | BSV Südwest Nürnberg | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 |  |  |  |  |
| 170 | Baarlo | 1 | 0 | 1 | 0 | 1981-1982 | 1981-1982 |  |  |  |  |
| 171 | Barmer FK | 1 | 0 | 1 | 0 | 1909-1910 | 1909-1910 |  |  |  |  |
| 172 | Barmer FV | 1 | 0 | 1 | 0 | 1909-1910 | 1909-1910 |  |  |  |  |
| 173 | Bayer Leverkusen | 1 | 0 | 1 | 0 | 1957-1958 | 1957-1958 |  |  |  |  |
| 174 | Be Quick (Zutphen) | 1 | 0 | 1 | 0 | 1910-1911 | 1910-1911 | Zutphen |  |  |  |
| 175 | Benrath (Düsseldorf) | 1 | 0 | 1 | 0 | 1909-1910 | 1909-1910 | Düsseldorf |  |  |  |
| 176 | Berchem Sport | 1 | 0 | 1 | 0 | 1989-1990 | 1989-1990 |  |  |  |  |
| 177 | Besiktas | 1 | 0 | 1 | 0 | 1992-1993 | 1992-1993 |  |  |  |  |
| 178 | Bieslo | 1 | 0 | 1 | 0 | 2009-2010 | 2009-2010 |  |  |  |  |
| 179 | Blackpool | 1 | 0 | 1 | 0 | 1959-1960 | 1959-1960 |  |  |  |  |
| 180 | Blauw Geel (2e kl. am.) | 1 | 0 | 1 | 0 | 1988-1989 | 1988-1989 |  |  |  |  |
| 181 | Boekoel | 1 | 0 | 1 | 0 | 1989-1990 | 1989-1990 |  |  |  |  |
| 182 | Born | 1 | 0 | 1 | 0 | 1984-1985 | 1984-1985 |  |  |  |  |
| 183 | Botev Plodviv | 1 | 0 | 1 | 0 | 1994-1995 | 1994-1995 |  |  |  |  |
| 184 | Braunfelds | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  |  |  |  |
| 185 | Brevendia | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  |  |  |  |
| 186 | Bristol Rovers | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 |  |  |  |  |
| 187 | Burgsolms | 1 | 0 | 1 | 0 | 1970-1971 | 1970-1971 |  |  |  |  |
| 188 | Cadetten (garnizoen Venlo) | 1 | 0 | 1 | 0 | 1908-1909 | 1908-1909 |  |  |  |  |
| 189 | Cercle Brugge | 1 | 0 | 1 | 0 | 1973-1974 | 1973-1974 |  |  |  |  |
| 190 | Charleroi | 1 | 0 | 1 | 0 | 2012-2013 | 2012-2013 |  |  |  |  |
| 191 | Chicago Sting | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 |  |  |  |  |
| 192 | Comb. Arnhem | 1 | 0 | 1 | 0 | 1983-1984 | 1983-1984 |  |  |  |  |
| 193 | Comb. Venray - Wittenhorst | 1 | 0 | 1 | 0 | 1958-1959 | 1958-1959 |  |  |  |  |
| 194 | Cruzeiro | 1 | 0 | 1 | 0 | 1959-1960 | 1959-1960 |  |  |  |  |
| 195 | DESM Weert | 1 | 0 | 1 | 0 | 1984-1985 | 1984-1985 |  |  |  |  |
| 196 | DIS | 1 | 0 | 1 | 0 | 1977-1978 | 1977-1978 |  |  |  |  |
| 197 | DJCK Leuth | 1 | 0 | 1 | 0 | 1980-1981 | 1980-1981 |  |  |  |  |
| 198 | DJK Giesenkirchen | 1 | 0 | 1 | 0 | 1992-1993 | 1992-1993 |  |  |  |  |
| 199 | De Ster | 1 | 0 | 1 | 0 | 1982-1983 | 1982-1983 |  |  |  |  |
| 200 | Derby County | 1 | 0 | 1 | 0 | 1956-1957 | 1956-1957 |  |  |  |  |
| 201 | Dynamo Dresden | 1 | 0 | 1 | 0 | 2011-2012 | 2011-2012 |  |  |  |  |
| 202 | Dülken | 1 | 0 | 1 | 0 | 1991-1992 | 1991-1992 |  |  |  |  |
| 203 | Düsseldorf SV | 1 | 0 | 1 | 0 | 1911-1912 | 1911-1912 |  |  |  |  |
| 204 | EMM (oud) | 1 | 1 | 0 | 0 | 1912-1913 | 1912-1913 |  |  |  |  |
| 205 | EWC | 1 | 0 | 1 | 0 | 1985-1986 | 1985-1986 |  |  |  |  |
| 206 | Eindse Boys | 1 | 0 | 1 | 0 | 1969-1970 | 1969-1970 |  |  |  |  |
| 207 | Enter | 1 | 0 | 1 | 0 | 1986-1987 | 1986-1987 |  |  |  |  |
| 208 | Essen (3e kl. am.) | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 |  |  |  |  |
| 209 | Essener TV | 1 | 0 | 1 | 0 | 1911-1912 | 1911-1912 |  |  |  |  |
| 210 | Excellent | 1 | 0 | 1 | 0 | 1999-2000 | 1999-2000 |  |  |  |  |
| 211 | Excelsior '18 (Broekhuizenvorst) | 1 | 0 | 1 | 0 | 1981-1982 | 1981-1982 | Broekhuizenvorst |  |  |  |
| 212 | Excelsior (3e kl. am.) | 1 | 0 | 1 | 0 | 1986-1987 | 1986-1987 |  |  |  |  |
| 213 | Excelsior (Brussel) | 1 | 0 | 1 | 0 | 1912-1913 | 1912-1913 | Brussel |  |  |  |
| 214 | FC Bad Neuenahr | 1 | 0 | 1 | 0 | 1962-1963 | 1962-1963 |  |  |  |  |
| 215 | FC Bayer 05 Uerdingen | 1 | 0 | 1 | 0 | 1980-1981 | 1980-1981 |  |  |  |  |
| 216 | FC Dülken | 1 | 0 | 1 | 0 | 1985-1986 | 1985-1986 |  |  |  |  |
| 217 | FC Herzogenaurach | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 |  |  |  |  |
| 218 | FC München-Gladbach | 1 | 0 | 1 | 0 | 1911-1912 | 1911-1912 |  |  |  |  |
| 219 | FC Neuss | 1 | 0 | 1 | 0 | 1929-1930 | 1929-1930 |  |  |  |  |
| 220 | FC Neuss 2 | 1 | 0 | 1 | 0 | 1964-1965 | 1964-1965 |  |  |  |  |
| 221 | FC Porto | 1 | 0 | 1 | 0 | 2014-2015 | 2014-2015 |  |  |  |  |
| 222 | FC Steyl | 1 | 0 | 1 | 0 | 1981-1982 | 1981-1982 |  |  |  |  |
| 223 | FC VVV (C) | 1 | 0 | 1 | 0 | 1977-1978 | 1977-1978 |  |  |  |  |
| 224 | FC Vaslui | 1 | 0 | 1 | 0 | 2008-2009 | 2008-2009 |  |  |  |  |
| 225 | FCRIA | 1 | 0 | 1 | 0 | 1984-1985 | 1984-1985 |  |  |  |  |
| 226 | FK. Slavia Sofia | 1 | 0 | 1 | 0 | 1988-1989 | 1988-1989 |  |  |  |  |
| 227 | Fortuna (Vlaardingen) | 1 | 1 | 0 | 0 | 1926-1927 | 1926-1927 | Vlaardingen |  |  |  |
| 228 | Friesland | 1 | 0 | 1 | 0 | 1948-1949 | 1948-1949 |  |  |  |  |
| 229 | GFC Goor | 1 | 0 | 1 | 0 | 2004-2005 | 2004-2005 |  |  |  |  |
| 230 | GSV | 1 | 0 | 1 | 0 | 1996-1997 | 1996-1997 |  |  |  |  |
| 231 | Gazi Osman Pasa | 1 | 0 | 1 | 0 | 2003-2004 | 2003-2004 |  |  |  |  |
| 232 | Germania (Ratingen) | 1 | 0 | 1 | 0 | 1906-1907 | 1906-1907 | Ratingen |  |  |  |
| 233 | Germanicus (Roermond) | 1 | 0 | 1 | 0 | 1908-1909 | 1908-1909 | Roermond |  |  |  |
| 234 | Grathem | 1 | 0 | 1 | 0 | 1984-1985 | 1984-1985 |  |  |  |  |
| 235 | Grenzland-Auswahl | 1 | 0 | 1 | 0 | 2013-2014 | 2013-2014 |  |  |  |  |
| 236 | Groene Ster | 1 | 1 | 0 | 0 | 1935-1936 | 1935-1936 |  |  |  |  |
| 237 | Groesbeekse Boys | 1 | 0 | 1 | 0 | 1986-1987 | 1986-1987 |  |  |  |  |
| 238 | Groot Helden | 1 | 0 | 1 | 0 | 2001-2002 | 2001-2002 |  |  |  |  |
| 239 | HMS | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  |  |  |  |
| 240 | HVV | 1 | 0 | 1 | 0 | 2007-2008 | 2007-2008 |  |  |  |  |
| 241 | HVV (Den Haag) | 1 | 0 | 1 | 0 | 1947-1948 | 1947-1948 | Den Haag |  |  |  |
| 242 | HVV Te Werve | 1 | 0 | 1 | 0 | 2016-2017 | 2016-2017 |  |  |  |  |
| 243 | Halmstads BK | 1 | 0 | 1 | 0 | 1980-1981 | 1980-1981 |  |  |  |  |
| 244 | Hapert | 1 | 0 | 1 | 0 | 1977-1978 | 1977-1978 |  |  |  |  |
| 245 | Hapoel Haifa | 1 | 0 | 1 | 0 | 2000-2001 | 2000-2001 |  |  |  |  |
| 246 | Heel | 1 | 0 | 1 | 0 | 1984-1985 | 1984-1985 |  |  |  |  |
| 247 | Heer | 1 | 0 | 1 | 0 | 1965-1966 | 1965-1966 |  |  |  |  |
| 248 | Heerlen Sport | 1 | 1 | 0 | 0 | 1937-1938 | 1937-1938 |  |  |  |  |
| 249 | Heerlen Sport (oud) | 1 | 1 | 0 | 0 | 1927-1928 | 1927-1928 |  |  |  |  |
| 250 | Helden Combinatie | 1 | 0 | 1 | 0 | 1974-1975 | 1974-1975 |  |  |  |  |
| 251 | Helders Elftal | 1 | 0 | 1 | 0 | 2011-2012 | 2011-2012 |  |  |  |  |
| 252 | Helderse Amateur Selectie | 1 | 0 | 1 | 0 | 1987-1988 | 1987-1988 |  |  |  |  |
| 253 | Helmond (HVV Helmond) | 1 | 0 | 1 | 0 | 1906-1907 | 1906-1907 |  |  |  |  |
| 254 | Hereford United | 1 | 0 | 1 | 0 | 1950-1951 | 1950-1951 |  |  |  |  |
| 255 | Hildener FC 1908 | 1 | 0 | 1 | 0 | 1910-1911 | 1910-1911 |  |  |  |  |
| 256 | Hochfelder FC | 1 | 0 | 1 | 0 | 1911-1912 | 1911-1912 |  |  |  |  |
| 257 | Hochfelder SpV (Duisburg) | 1 | 0 | 0 | 1 | 1905-1906 | 1905-1906 | Duisburg |  |  |  |
| 258 | Holland | 1 | 0 | 1 | 0 | 1988-1989 | 1988-1989 |  |  |  |  |
| 259 | Horn | 1 | 0 | 1 | 0 | 1974-1975 | 1974-1975 |  |  |  |  |
| 260 | Ingolstadt | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 |  |  |  |  |
| 261 | Inter Bratislava | 1 | 0 | 1 | 0 | 1985-1986 | 1985-1986 |  |  |  |  |
| 262 | Juventino | 1 | 0 | 1 | 0 | 1985-1986 | 1985-1986 |  |  |  |  |
| 263 | KACM (Marrakech) | 1 | 0 | 1 | 0 | 1986-1987 | 1986-1987 | Marrakech |  |  |  |
| 264 | KEV | 1 | 0 | 1 | 0 | 1975-1976 | 1975-1976 |  |  |  |  |
| 265 | KFC | 1 | 0 | 1 | 0 | 1964-1965 | 1964-1965 |  |  | KFC Uerdingen 05 |  |
| 266 | KV Mechelen | 1 | 0 | 1 | 0 | 1981-1982 | 1981-1982 |  |  |  |  |
| 267 | KVC | 1 | 0 | 1 | 0 | 1993-1994 | 1993-1994 |  |  | KVC Westerlo |  |
| 268 | Kaldenkirchen I | 1 | 0 | 1 | 0 | 1964-1965 | 1964-1965 |  |  |  |  |
| 269 | Kempense Combinatie | 1 | 0 | 1 | 0 | 1969-1970 | 1969-1970 |  |  |  |  |
| 270 | Kinheim (oud) | 1 | 1 | 0 | 0 | 1917-1918 | 1917-1918 |  |  |  |  |
| 271 | Kreis Elftal Moers | 1 | 0 | 1 | 0 | 1960-1961 | 1960-1961 |  |  |  |  |
| 272 | Kreis Koblenz | 1 | 0 | 1 | 0 | 1959-1960 | 1959-1960 |  |  |  |  |
| 273 | Kring Horst | 1 | 0 | 1 | 0 | 1969-1970 | 1969-1970 |  |  |  |  |
| 274 | LVVV | 1 | 0 | 1 | 0 | 1969-1970 | 1969-1970 |  |  |  |  |
| 275 | Laar | 1 | 0 | 1 | 0 | 1981-1982 | 1981-1982 |  |  |  |  |
| 276 | Leeuwarden | 1 | 0 | 1 | 0 | 1957-1958 | 1957-1958 |  |  |  |  |
| 277 | Leicester City | 1 | 0 | 1 | 0 | 1974-1975 | 1974-1975 |  |  |  |  |
| 278 | Limburgs (Olympisch) Amateur Elftal | 1 | 0 | 1 | 0 | 1982-1983 | 1982-1983 |  |  |  |  |
| 279 | Limburgs Amateur Elftal | 1 | 0 | 1 | 0 | 1975-1976 | 1975-1976 |  |  |  |  |
| 280 | Limburgsch bondselftal | 1 | 0 | 1 | 0 | 1912-1913 | 1912-1913 |  |  |  |  |
| 281 | Limburgsch elftal | 1 | 0 | 1 | 0 | 1909-1910 | 1909-1910 |  |  |  |  |
| 282 | Limburgse amateurs | 1 | 0 | 1 | 0 | 1958-1959 | 1958-1959 |  |  |  |  |
| 283 | Llanelly | 1 | 0 | 1 | 0 | 1950-1951 | 1950-1951 |  |  |  |  |
| 284 | Loenermark | 1 | 0 | 1 | 0 | 1988-1989 | 1988-1989 |  |  |  |  |
| 285 | Lokomotiv Plovdiv | 1 | 0 | 1 | 0 | 1993-1994 | 1993-1994 |  |  |  |  |
| 286 | Lommel United | 1 | 0 | 1 | 0 | 2015-2016 | 2015-2016 |  |  |  |  |
| 287 | Ludvika | 1 | 0 | 1 | 0 | 1949-1950 | 1949-1950 |  |  |  |  |
| 288 | MGS | 1 | 0 | 1 | 0 | 1937-1938 | 1937-1938 |  |  |  |  |
| 289 | Maasbracht | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  |  |  |  |
| 290 | Maccabi Petah Tikva | 1 | 0 | 1 | 0 | 2005-2006 | 2005-2006 |  |  |  |  |
| 291 | Maccabi Tel Aviv | 1 | 0 | 1 | 0 | 2008-2009 | 2008-2009 |  |  |  |  |
| 292 | Marburg | 1 | 0 | 1 | 0 | 1956-1957 | 1956-1957 |  |  |  |  |
| 293 | Merefeldia | 1 | 0 | 1 | 0 | 1982-1983 | 1982-1983 |  |  |  |  |
| 294 | Merselo | 1 | 0 | 1 | 0 | 1989-1990 | 1989-1990 |  |  |  |  |
| 295 | Merthyr Tydfil | 1 | 0 | 1 | 0 | 1950-1951 | 1950-1951 |  |  |  |  |
| 296 | Montignies Olympic (Charleroi) | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 | Charleroi |  |  |  |
| 297 | Myhl | 1 | 0 | 1 | 0 | 1970-1971 | 1970-1971 |  |  |  |  |
| 298 | NES (Nijmegen) | 1 | 0 | 1 | 0 | 1909-1910 | 1909-1910 | Nijmegen |  |  |  |
| 299 | NVB (Hattem) | 1 | 0 | 1 | 0 | 1988-1989 | 1988-1989 | Hattem |  |  |  |
| 300 | Nederlands Elftal | 1 | 0 | 1 | 0 | 1984-1985 | 1984-1985 |  |  |  |  |
| 301 | Neeroeteren | 1 | 0 | 1 | 0 | 1993-1994 | 1993-1994 |  |  |  |  |
| 302 | Neptunus | 1 | 0 | 1 | 0 | 1948-1949 | 1948-1949 |  |  |  |  |
| 303 | Nieuw Weerdinge | 1 | 0 | 1 | 0 | 1977-1978 | 1977-1978 |  |  |  |  |
| 304 | Nieuwenhoorn | 1 | 0 | 1 | 0 | 1996-1997 | 1996-1997 |  |  |  |  |
| 305 | Nijmeegs elftal | 1 | 0 | 1 | 0 | 1910-1911 | 1910-1911 |  |  |  |  |
| 306 | Nijmeegse combinatie | 1 | 0 | 1 | 0 | 1910-1911 | 1910-1911 |  |  |  |  |
| 307 | Noord-Limburgs Elftal | 1 | 0 | 1 | 0 | 1955-1956 | 1955-1956 |  |  |  |  |
| 308 | Noord-Limburgse Selectie | 1 | 0 | 1 | 0 | 1956-1957 | 1956-1957 |  |  |  |  |
| 309 | Nord Club Foresta | 1 | 0 | 1 | 0 | 2000-2001 | 2000-2001 |  |  |  |  |
| 310 | Norwich City | 1 | 0 | 1 | 0 | 2005-2006 | 2005-2006 |  |  |  |  |
| 311 | ODC | 1 | 0 | 1 | 0 | 1987-1988 | 1987-1988 |  |  |  |  |
| 312 | ONS | 1 | 0 | 1 | 0 | 1922-1923 | 1922-1923 |  |  |  |  |
| 313 | OSV | 1 | 1 | 0 | 0 | 1931-1932 | 1931-1932 |  |  |  |  |
| 314 | OVC '85 | 1 | 0 | 1 | 0 | 1996-1997 | 1996-1997 |  |  |  |  |
| 315 | Olympia (Boxmeer) | 1 | 0 | 1 | 0 | 1981-1982 | 1981-1982 | Boxmeer |  |  |  |
| 316 | Osasuna | 1 | 0 | 1 | 0 | 2012-2013 | 2012-2013 |  |  |  |  |
| 317 | Overpelt | 1 | 0 | 1 | 0 | 2000-2001 | 2000-2001 |  |  |  |  |
| 318 | PSV '35 | 1 | 0 | 1 | 0 | 1983-1984 | 1983-1984 |  |  |  |  |
| 319 | PSV (comb.) | 1 | 0 | 1 | 0 | 1985-1986 | 1985-1986 |  |  |  |  |
| 320 | Paris Saint-Germain | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  |  |  |  |
| 321 | Preussen (Duisburg) | 1 | 0 | 1 | 0 | 1913-1914 | 1913-1914 | Duisburg |  |  |  |
| 322 | Purmersteijn | 1 | 1 | 0 | 0 | 1919-1920 | 1919-1920 |  |  |  |  |
| 323 | Quick (Amersfoort) | 1 | 0 | 1 | 0 | 1911-1912 | 1911-1912 | Amersfoort |  |  |  |
| 324 | Quick 2 (Nijmegen) | 1 | 0 | 1 | 0 | 1910-1911 | 1910-1911 | Nijmegen |  |  |  |
| 325 | Quick Boys (Katwijk) | 1 | 0 | 1 | 0 | 1983-1984 | 1983-1984 | Katwijk |  |  |  |
| 326 | RK Urmondia | 1 | 0 | 1 | 0 | 1980-1981 | 1980-1981 |  |  |  |  |
| 327 | RKC Waalwijk (comb.) | 1 | 0 | 1 | 0 | 2003-2004 | 2003-2004 |  |  |  |  |
| 328 | RKDSO | 1 | 0 | 1 | 0 | 1980-1981 | 1980-1981 |  |  |  |  |
| 329 | RKMV | 1 | 0 | 1 | 0 | 1973-1974 | 1973-1974 |  |  |  |  |
| 330 | RKVV Sint Joost | 1 | 0 | 1 | 0 | 1981-1982 | 1981-1982 |  |  |  |  |
| 331 | RVC | 1 | 0 | 1 | 0 | 1972-1973 | 1972-1973 |  |  |  |  |
| 332 | Racing Gent (3e nat. klasse) | 1 | 0 | 1 | 0 | 1996-1997 | 1996-1997 |  |  |  |  |
| 333 | Raja Casablanca | 1 | 0 | 1 | 0 | 1986-1987 | 1986-1987 |  |  |  |  |
| 334 | Real Madrid | 1 | 0 | 1 | 0 | 1987-1988 | 1987-1988 |  |  |  |  |
| 335 | Regioteam Garderen | 1 | 0 | 1 | 0 | 2008-2009 | 2008-2009 |  |  |  |  |
| 336 | Resia | 1 | 0 | 1 | 0 | 1991-1992 | 1991-1992 |  |  |  |  |
| 337 | Reünie | 1 | 0 | 1 | 0 | 1986-1987 | 1986-1987 |  |  |  |  |
| 338 | Rhenania (Duisburg) | 1 | 0 | 1 | 0 | 1908-1909 | 1908-1909 | Duisburg |  |  |  |
| 339 | Robur et Velocitas | 1 | 0 | 1 | 0 | 1912-1913 | 1912-1913 |  |  |  |  |
| 340 | Roda JC (comb.) | 1 | 0 | 1 | 0 | 2002-2003 | 2002-2003 |  |  |  |  |
| 341 | Roermond (Germanicus-combinatie) | 1 | 0 | 1 | 0 | 1909-1910 | 1909-1910 |  |  |  |  |
| 342 | Rood Wit (St. Willebrord) | 1 | 0 | 1 | 0 | 1983-1984 | 1983-1984 |  |  |  |  |
| 343 | Roodborstjes | 1 | 1 | 0 | 0 | 1924-1925 | 1924-1925 |  |  |  |  |
| 344 | Royal Racing Heirnis Gent | 1 | 0 | 1 | 0 | 1998-1999 | 1998-1999 |  |  |  |  |
| 345 | SC Hasselt | 1 | 0 | 1 | 0 | 1971-1972 | 1971-1972 |  |  |  |  |
| 346 | SC Lokeren | 1 | 0 | 1 | 0 | 1995-1996 | 1995-1996 |  |  |  |  |
| 347 | SC Teutonia | 1 | 0 | 1 | 0 | 1971-1972 | 1971-1972 |  |  |  |  |
| 348 | SK Beveren | 1 | 0 | 1 | 0 | 1995-1996 | 1995-1996 |  |  |  |  |
| 349 | SK Lommel | 1 | 0 | 1 | 0 | 1996-1997 | 1996-1997 |  |  |  |  |
| 350 | SK Tongeren | 1 | 0 | 1 | 0 | 1991-1992 | 1991-1992 |  |  |  |  |
| 351 | SSS '18 | 1 | 0 | 1 | 0 | 1993-1994 | 1993-1994 |  |  |  |  |
| 352 | SV 08 Rheydt | 1 | 0 | 1 | 0 | 1998-1999 | 1998-1999 |  |  |  |  |
| 353 | SV EMS | 1 | 0 | 1 | 0 | 1997-1998 | 1997-1998 |  |  |  |  |
| 354 | SV Herkenbosch | 1 | 0 | 1 | 0 | 1984-1985 | 1984-1985 |  |  |  |  |
| 355 | SV Herkenbosch '39 | 1 | 0 | 1 | 0 | 1985-1986 | 1985-1986 |  |  |  |  |
| 356 | SV Heythuysen | 1 | 0 | 1 | 0 | 2012-2013 | 2012-2013 |  |  |  |  |
| 357 | SV Mönchengladbach | 1 | 0 | 1 | 0 | 1926-1927 | 1926-1927 |  |  |  |  |
| 358 | SVH '39 | 1 | 0 | 1 | 0 | 1989-1990 | 1989-1990 |  |  |  |  |
| 359 | Shendyan Dind | 1 | 0 | 1 | 0 | 2004-2005 | 2004-2005 |  |  |  |  |
| 360 | Sparta | 1 | 0 | 1 | 0 | 1995-1996 | 1995-1996 |  |  | Sparta '18, Sparta (Sevenum), Sparta Rotterdam |  |
| 361 | Sparta (4e kl. am.) | 1 | 0 | 1 | 0 | 1973-1974 | 1973-1974 |  |  |  |  |
| 362 | Spfg. Jahn Forchheim | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 |  |  |  |  |
| 363 | Spiel und Sport (Bochum) | 1 | 0 | 1 | 0 | 1911-1912 | 1911-1912 | Bochum |  |  |  |
| 364 | Sportclub Doesburg '65 | 1 | 0 | 1 | 0 | 1986-1987 | 1986-1987 |  |  |  |  |
| 365 | Sportclub Emma | 1 | 0 | 1 | 0 | 1948-1949 | 1948-1949 |  |  |  |  |
| 366 | Sportfreunde Siegen | 1 | 0 | 1 | 0 | 1960-1961 | 1960-1961 |  |  |  |  |
| 367 | Sporting Lissabon | 1 | 0 | 1 | 0 | 1993-1994 | 1993-1994 |  |  |  |  |
| 368 | Staatsmijn Emma | 1 | 0 | 1 | 0 | 1937-1938 | 1937-1938 |  |  |  |  |
| 369 | Staatsmijn Maurits | 1 | 1 | 0 | 0 | 1937-1938 | 1937-1938 |  |  |  |  |
| 370 | Stein | 1 | 1 | 0 | 0 | 1935-1936 | 1935-1936 |  |  |  |  |
| 371 | Stork (Boxmeer) | 1 | 0 | 1 | 0 | 1987-1988 | 1987-1988 | Boxmeer |  |  |  |
| 372 | Streekelftal | 1 | 0 | 1 | 0 | 1983-1984 | 1983-1984 |  |  |  |  |
| 373 | Streekelftal Breyell | 1 | 0 | 1 | 0 | 1977-1978 | 1977-1978 |  |  |  |  |
| 374 | Streekelftal Horst / Venray | 1 | 0 | 1 | 0 | 1970-1971 | 1970-1971 |  |  |  |  |
| 375 | Streekelftal Meerlo | 1 | 0 | 1 | 0 | 1974-1975 | 1974-1975 |  |  |  |  |
| 376 | Suriname | 1 | 0 | 1 | 0 | 2008-2009 | 2008-2009 |  |  |  |  |
| 377 | Swift | 1 | 0 | 1 | 0 | 1976-1977 | 1976-1977 |  |  |  |  |
| 378 | Swift '36 | 1 | 0 | 1 | 0 | 1998-1999 | 1998-1999 |  |  |  |  |
| 379 | THOR 2 (Venlo) | 1 | 0 | 0 | 1 | 1904-1905 | 1904-1905 | Venlo |  |  |  |
| 380 | TOP '27 | 1 | 0 | 1 | 0 | 2001-2002 | 2001-2002 |  |  |  |  |
| 381 | TROS Elftal | 1 | 0 | 1 | 0 | 1974-1975 | 1974-1975 |  |  |  |  |
| 382 | TSV Altenfurth | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 |  |  |  |  |
| 383 | TSV Giesen | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  |  |  |  |
| 384 | TUS Grevenbroich | 1 | 0 | 1 | 0 | 1983-1984 | 1983-1984 |  |  |  |  |
| 385 | Tegels Elftal | 1 | 0 | 1 | 0 | 1992-1993 | 1992-1993 |  |  |  |  |
| 386 | Tongeren | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  |  |  |  |
| 387 | Tottenham Hotspur | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  |  |  |  |
| 388 | UDI '19 | 1 | 0 | 1 | 0 | 1992-1993 | 1992-1993 |  |  |  |  |
| 389 | USC Bardolino | 1 | 0 | 1 | 0 | 1985-1986 | 1985-1986 |  |  |  |  |
| 390 | UVV | 1 | 0 | 1 | 0 | 1936-1937 | 1936-1937 |  |  |  |  |
| 391 | Union Hamborn | 1 | 0 | 1 | 0 | 1926-1927 | 1926-1927 |  |  |  |  |
| 392 | Union Krefeld | 1 | 0 | 1 | 0 | 1955-1956 | 1955-1956 |  |  |  |  |
| 393 | Urk | 1 | 0 | 1 | 0 | 1999-2000 | 1999-2000 |  |  |  |  |
| 394 | VSCO | 1 | 0 | 1 | 0 | 1988-1989 | 1988-1989 |  |  |  |  |
| 395 | VV Boekel | 1 | 0 | 1 | 0 | 2005-2006 | 2005-2006 |  |  |  |  |
| 396 | VVOP | 1 | 0 | 1 | 0 | 1988-1989 | 1988-1989 |  |  |  |  |
| 397 | VVV Oude Glorie | 1 | 0 | 1 | 0 | 1963-1964 | 1963-1964 |  |  |  |  |
| 398 | VVV-Venlo (uitshirt) | 1 | 0 | 1 | 0 | 2024-2025 | 2024-2025 |  |  |  |  |
| 399 | Valkenswaard | 1 | 0 | 1 | 0 | 1969-1970 | 1969-1970 |  |  |  |  |
| 400 | Velbert | 1 | 0 | 1 | 0 | 1970-1971 | 1970-1971 |  |  |  |  |
| 401 | Venlosche Selectie | 1 | 0 | 1 | 0 | 1989-1990 | 1989-1990 |  |  |  |  |
| 402 | Venray | 1 | 0 | 1 | 0 | 1972-1973 | 1972-1973 |  |  |  |  |
| 403 | Vesta | 1 | 0 | 1 | 0 | 1969-1970 | 1969-1970 |  |  |  |  |
| 404 | VfB Stuttgart II | 1 | 0 | 1 | 0 | 2011-2012 | 2011-2012 |  |  |  |  |
| 405 | VfB Wissen | 1 | 0 | 1 | 0 | 1960-1961 | 1960-1961 |  |  |  |  |
| 406 | Vianen Vooruit | 1 | 0 | 1 | 0 | 1994-1995 | 1994-1995 |  |  |  |  |
| 407 | Victoria | 1 | 0 | 1 | 0 | 1983-1984 | 1983-1984 |  |  |  |  |
| 408 | Viktoria Berlijn | 1 | 0 | 1 | 0 | 1958-1959 | 1958-1959 |  |  |  |  |
| 409 | Viktoria Goch | 1 | 0 | 1 | 0 | 1985-1986 | 1985-1986 |  |  |  |  |
| 410 | Vitesse (3e kl. am.) | 1 | 0 | 1 | 0 | 1975-1976 | 1975-1976 |  |  |  |  |
| 411 | Vriendenschaar (Tiel) | 1 | 1 | 0 | 0 | 1906-1907 | 1906-1907 | Tiel |  |  |  |
| 412 | Vroomshoopse Boys | 1 | 0 | 1 | 0 | 1986-1987 | 1986-1987 |  |  |  |  |
| 413 | Wacker Wien | 1 | 0 | 1 | 0 | 1956-1957 | 1956-1957 |  |  |  |  |
| 414 | Waubachse Boys | 1 | 1 | 0 | 0 | 1949-1950 | 1949-1950 |  |  |  |  |
| 415 | West Bromwich Albion | 1 | 0 | 1 | 0 | 2010-2011 | 2010-2011 |  |  |  |  |
| 416 | Westlands Elftal | 1 | 0 | 1 | 0 | 2015-2016 | 2015-2016 |  |  |  |  |
| 417 | Wetzlar | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  |  |  |  |
| 418 | Wiener Sportklub | 1 | 0 | 1 | 0 | 1954-1955 | 1954-1955 |  |  |  |  |
| 419 | Wilhelmina ('s-Hertogenbosch) | 1 | 0 | 1 | 0 | 1927-1928 | 1927-1928 |  |  |  |  |
| 420 | Willem II 2 (Tilburg) | 1 | 0 | 0 | 1 | 1906-1907 | 1906-1907 | Tilburg |  |  |  |
| 421 | Winterslag | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  |  |  |  |
| 422 | Winterswijk | 1 | 0 | 1 | 0 | 1977-1978 | 1977-1978 |  |  |  |  |
| 423 | Wit Groen (Vaals) | 1 | 0 | 1 | 0 | 1977-1978 | 1977-1978 | Vaals |  |  |  |
| 424 | Wit-Zwart | 1 | 1 | 0 | 0 | 1942-1943 | 1942-1943 |  |  |  |  |
| 425 | Witten 07 | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 |  |  |  |  |
| 426 | Wuustwezel | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  |  |  |  |
| 427 | Wylre | 1 | 0 | 1 | 0 | 1995-1996 | 1995-1996 |  |  |  |  |
| 428 | ZFC Zeilberg | 1 | 0 | 1 | 0 | 1985-1986 | 1985-1986 |  |  |  |  |
| 429 | Zagreb | 1 | 0 | 1 | 0 | 1955-1956 | 1955-1956 |  |  |  |  |
| 430 | Zamalek | 1 | 0 | 1 | 0 | 2000-2001 | 2000-2001 |  |  |  |  |
