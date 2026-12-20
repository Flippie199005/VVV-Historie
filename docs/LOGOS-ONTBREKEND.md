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

**Totalen.** Tegenstanders in de data: 641; met logo (of moederclub met logo): 146. Betaald voetbal officieel: 127 tegenstanders, waarvan 64 zonder logo (359 duels). Overige tegenstanders zonder logo: 431 (1158 duels).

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

## 1. Betaald voetbal, officiële duels

| # | Club | Duels officieel | Alle duels | Eerste seizoen | Laatste seizoen | Plaats | Land en status | Naamovereenkomst met logo | Gevonden (bron/licentie) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | FC Wageningen | 30 | 35 | 1966-1967 | 1990-1991 |  | Nederland; opgeheven/opgegaan (opgeheven in 1992) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 2 | SVV | 27 | 34 | 1967-1968 | 1989-1990 |  | Nederland; opgeheven/opgegaan (opgegaan in SVV/Dordrecht'90 (1990)) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 3 | SC Amersfoort | 26 | 26 | 1954-1955 | 1981-1982 |  | Nederland; opgeheven/opgegaan (opgeheven in 1982) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 4 | FC Vlaardingen | 24 | 24 | 1962-1963 | 1980-1981 |  | Nederland; opgeheven/opgegaan (opgeheven in 1981) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons (artikel Fortuna (Vlaardingen)) |
| 5 | NOAD | 18 | 37 | 1955-1956 | 1970-1971 |  | Nederland; opgeheven/opgegaan (opgegaan in FC Tilburg (2017)) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 6 | Fortuna '54 | 17 | 19 | 1954-1955 | 1965-1966 |  | Nederland; opgeheven/opgegaan (opgegaan in Fortuna Sittard (1968)) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 7 | SC Enschede | 15 | 17 | 1954-1955 | 1962-1963 |  | Nederland; bestaat (betaald voetbal opgegaan in FC Twente (1965), amateurclub bestaat nog) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 8 | DOS | 14 | 17 | 1955-1956 | 1961-1962 |  | Nederland; opgeheven/opgegaan (opgegaan in FC Utrecht (1970)) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 9 | Holland Sport | 12 | 13 | 1958-1959 | 1967-1968 |  | Nederland; opgeheven/opgegaan (opgegaan in FC Den Haag (1971)) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 10 | Limburgia | 12 | 35 | 1955-1956 | 1970-1971 | Brunssum (speelplaats uitduels) | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons; 'Limburgia Logo.png' op Commons is van een bakkerij, niet van de club |
| 11 | FC Amsterdam | 10 | 10 | 1976-1977 | 1981-1982 |  | Nederland; opgeheven/opgegaan (opgeheven in 1982) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 12 | Baronie | 9 | 9 | 1963-1964 | 1970-1971 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 13 | EDO | 9 | 10 | 1966-1967 | 1987-1988 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons; 'EDO Logo.png' op Commons is van de Amerikaanse marine, niet van de club |
| 14 | Sittardia | 9 | 18 | 1959-1960 | 1965-1966 |  | Nederland; opgeheven/opgegaan (opgegaan in Fortuna Sittard (1968)) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 15 | Alkmaar '54 | 8 | 10 | 1954-1955 | 1965-1966 |  | Nederland; opgeheven/opgegaan (opgegaan in AZ '67 (1967)) |  | niet gevonden: geen eigen nl.wikipedia-artikel (verwijst naar Geschiedenis van AZ), niet op Commons |
| 16 | DHC | 8 | 9 | 1962-1963 | 1965-1966 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 17 | Hermes DVS | 8 | 11 | 1966-1967 | 1970-1971 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 18 | SC Gooiland | 8 | 9 | 1966-1967 | 1970-1971 |  | Nederland; opgeheven/opgegaan (opgeheven in 1971) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 19 | Amsterdam | 7 | 7 | 1954-1955 | 1957-1958 |  | Nederland; opgeheven/opgegaan (BVC Amsterdam, opgegaan in FC Amsterdam (1972)) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 20 | Enschedese Boys | 7 | 7 | 1958-1959 | 1964-1965 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 21 | SC Drente | 7 | 7 | 1958-1959 | 1970-1971 |  | Nederland; opgeheven/opgegaan (opgeheven in 1971) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 22 | Racing Club Heemstede | 6 | 6 | 1967-1968 | 1970-1971 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 23 | Zwolsche Boys | 5 | 7 | 1964-1965 | 1968-1969 |  | Nederland; opgeheven/opgegaan (opgegaan in PEC Zwolle (1971)) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 24 | Xerxes | 4 | 10 | 1954-1955 | 1965-1966 |  | Nederland; opgeheven/opgegaan (opgegaan in Xerxes/DHC (1967)) |  | niet gevonden: nl.wikipedia verwijst naar XerxesDZB (latere fusieclub, ander logo); geen logo van Xerxes op Commons |
| 25 | Gemert | 3 | 4 | 1998-1999 | 2002-2003 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 26 | VCV Zeeland | 3 | 3 | 1986-1987 | 1990-1991 |  | Nederland; bestaat (nu VC Vlissingen) |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 27 | Wilhelmina | 3 | 38 | 1965-1966 | 1966-1967 |  | Nederland; onbekend | Wilhelmina '08, Wilhelmina'08 | twijfel over de club: 'Wilhelmina' is op nl.wikipedia een doorverwijspagina en de naam staat in data.json voor meer clubs (Vught 1913, profduels 1965-67); eerst vaststellen welke club (A/B) |
| 28 | BVC Rotterdam | 2 | 2 | 1954-1955 | 1954-1955 |  |  |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons |
| 29 | Be Quick | 2 | 2 | 1954-1955 | 1954-1955 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's, ook niet via bestandsnamen op Commons (artikel Be Quick 1887); 'Be Quick '28 (logo).svg' is een andere club |
| 30 | Bennekom | 2 | 2 | 1996-1997 | 2001-2002 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 31 | DOVO | 2 | 2 | 1988-1989 | 1999-2000 |  | Nederland; bestaat |  | niet opgenomen: op Commons alleen de logo's vanaf 2024 en 2025 (publiek domein resp. CC BY-SA 4.0), veel later dan de duels (1988-2000) |
| 32 | Ferencváros | 2 | 2 | 1977-1978 | 1977-1978 |  | Hongarije; bestaat |  | niet opgenomen: Commons 'Ferencvarosi TC.svg' (publiek domein) is het logo 'zoals in gebruik per 2023', niet uit 1977-78 |
| 33 | Foggia | 2 | 2 | 1977-1978 | 1977-1978 |  | Italië; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 34 | Hilversum | 2 | 2 | 1966-1967 | 1966-1967 |  | Nederland; onbekend |  | twijfel over de club: nl.wikipedia 'FC Hilversum' zonder logo; niet zeker dat dit de 'Hilversum' van 1966-67 is |
| 35 | OJC Rosmalen | 2 | 2 | 2003-2004 | 2005-2006 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 36 | Olympique Lyon | 2 | 2 | 1977-1978 | 1977-1978 |  | Frankrijk; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 37 | Rigtersbleek | 2 | 2 | 1955-1956 | 1955-1956 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 38 | Tubantia | 2 | 2 | 1966-1967 | 1966-1967 |  | Nederland; onbekend |  | twijfel over de club: nl.wikipedia 'HVV Tubantia' zonder logo; niet zeker dat dit de 'Tubantia' van 1966-67 is |
| 39 | VSV | 2 | 2 | 1954-1955 | 1954-1955 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 40 | Örgryte IS | 2 | 2 | 1960-1961 | 1960-1961 |  | Zweden; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 41 | AEK Athene | 1 | 1 | 1993-1994 | 1993-1994 |  | Griekenland; bestaat |  | niet gevonden: nl.wikipedia-infobox toont een kleurvlak, geen clublogo |
| 42 | BVC Den Haag | 1 | 1 | 1954-1955 | 1954-1955 |  |  |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 43 | BVC Utrecht | 1 | 1 | 1954-1955 | 1954-1955 |  |  |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 44 | Caesar | 1 | 4 | 1981-1982 | 1981-1982 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 45 | De Valk | 1 | 41 | 1960-1961 | 1960-1961 | Valkenswaard (speelplaats uitduels) | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 46 | EHC | 1 | 7 | 2000-2001 | 2000-2001 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 47 | Excelsior Maassluis | 1 | 1 | 2005-2006 | 2005-2006 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 48 | IJsselmeervogels | 1 | 1 | 1984-1985 | 1984-1985 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 49 | Kozakken Boys | 1 | 1 | 1992-1993 | 1992-1993 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 50 | OSS '20 | 1 | 1 | 1958-1959 | 1958-1959 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 51 | Oldenzaal | 1 | 1 | 1956-1957 | 1956-1957 |  | Nederland; bestaat |  | niet opgenomen: op Commons alleen het wapen versie 2022 (CC BY 4.0), veel later dan het duel (1957) |
| 52 | Oranje Nassau | 1 | 1 | 1983-1984 | 1983-1984 |  | Nederland; onbekend |  | twijfel over de club: 'Oranje Nassau (voetbalclub)' is een doorverwijspagina (Groningen, Almelo …); welke club speelde in 1983? |
| 53 | Quick '20 | 1 | 1 | 1991-1992 | 1991-1992 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 54 | Rapid '54 | 1 | 1 | 1954-1955 | 1954-1955 |  |  |  | niet opgenomen: geen eigen artikel, nl.wikipedia verwijst naar Rapid JC (latere fusieclub); het logo van Rapid JC hoort niet bij Rapid '54 (1954-55) |
| 55 | Rheden | 1 | 2 | 1991-1992 | 1991-1992 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 56 | Rijnsburgse Boys | 1 | 1 | 2004-2005 | 2004-2005 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 57 | Rohda Raalte | 1 | 1 | 1982-1983 | 1982-1983 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 58 | SC Genemuiden | 1 | 1 | 1989-1990 | 1989-1990 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 59 | SV Meerssen | 1 | 3 | 1994-1995 | 1994-1995 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 60 | Schijndel | 1 | 2 | 2002-2003 | 2002-2003 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 61 | Spijkenisse | 1 | 1 | 1990-1991 | 1990-1991 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 62 | Standaard | 1 | 3 | 1962-1963 | 1962-1963 |  | Nederland; onbekend |  | twijfel over de club: 'Standaard' is een doorverwijspagina; welke club speelde in 1962 (beker)? |
| 63 | Twentse Profs | 1 | 1 | 1954-1955 | 1954-1955 |  |  |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |
| 64 | Westlandia | 1 | 1 | 2018-2019 | 2018-2019 |  | Nederland; bestaat |  | niet gevonden: nl.wikipedia-infobox zonder logo, niet in de Commons-categorieën met Nederlandse voetballogo's (bestandsnamen op Commons niet doorzocht: zoekfunctie Commons overbelast) |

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
| 12 | NAC | 15 | 14 | 1 | 0 | 1915-1916 | 1943-1944 |  |  | NAC Breda |  |
| 13 | Juliana | 14 | 8 | 6 | 0 | 1924-1925 | 1990-1991 |  |  |  |  |
| 14 | Middelburg | 14 | 14 | 0 | 0 | 1916-1917 | 1932-1933 | Middelburg (speelplaats uitduels) |  |  |  |
| 15 | Gudok | 13 | 13 | 0 | 0 | 1925-1926 | 1932-1933 | Tilburg (speelplaats uitduels) |  |  |  |
| 16 | TAC | 12 | 12 | 0 | 0 | 1922-1923 | 1933-1934 |  |  |  |  |
| 17 | Boxtel | 11 | 11 | 0 | 0 | 1922-1923 | 1929-1930 | Boxtel (speelplaats uitduels) |  |  |  |
| 18 | Maurits | 11 | 11 | 0 | 0 | 1940-1941 | 1951-1952 |  |  |  |  |
| 19 | VVV '03 | 11 | 0 | 11 | 0 | 1974-1975 | 2014-2015 |  |  |  |  |
| 20 | ESV | 10 | 10 | 0 | 0 | 1935-1936 | 1939-1940 | Eindhoven (speelplaats uitduels) |  |  |  |
| 21 | Sittard | 10 | 6 | 4 | 0 | 1927-1928 | 1940-1941 | Sittard (speelplaats uitduels) |  |  |  |
| 22 | Belfeldia | 9 | 0 | 9 | 0 | 1970-1971 | 1999-2000 |  |  |  |  |
| 23 | GSC (Roermond) | 9 | 8 | 1 | 0 | 1910-1911 | 1913-1914 | Roermond |  |  |  |
| 24 | MSV | 9 | 8 | 1 | 0 | 1912-1913 | 1917-1918 |  |  | MSV Duisburg |  |
| 25 | WSC | 9 | 9 | 0 | 0 | 1932-1933 | 1939-1940 | Waalwijk (speelplaats uitduels) |  |  |  |
| 26 | Bredania | 8 | 8 | 0 | 0 | 1919-1920 | 1926-1927 |  |  |  |  |
| 27 | Geldrop | 8 | 0 | 8 | 0 | 1970-1971 | 1992-1993 |  |  |  |  |
| 28 | Hero | 8 | 8 | 0 | 0 | 1930-1931 | 1938-1939 | Breda (speelplaats uitduels) |  |  |  |
| 29 | LONGA | 8 | 8 | 0 | 0 | 1946-1947 | 1953-1954 |  |  |  |  |
| 30 | Nevelo | 8 | 8 | 0 | 0 | 1939-1940 | 1943-1944 |  |  |  |  |
| 31 | Quick (Nijmegen) | 8 | 0 | 8 | 0 | 1913-1914 | 1951-1952 | Nijmegen |  |  |  |
| 32 | RFC | 8 | 0 | 8 | 0 | 1964-1965 | 1993-1994 |  |  |  |  |
| 33 | HBS | 7 | 6 | 1 | 0 | 1951-1952 | 2016-2017 |  |  |  |  |
| 34 | Roermond | 7 | 3 | 4 | 0 | 1927-1928 | 1999-2000 |  |  |  |  |
| 35 | Sittardsche Boys | 7 | 6 | 1 | 0 | 1940-1941 | 1949-1950 | Sittard (speelplaats uitduels) |  |  |  |
| 36 | Emma (Dordrecht) | 6 | 6 | 0 | 0 | 1951-1952 | 1953-1954 | Dordrecht |  |  |  |
| 37 | Emma (Treebeek) | 6 | 6 | 0 | 0 | 1945-1946 | 1950-1951 | Treebeek |  |  |  |
| 38 | HEC | 6 | 5 | 0 | 1 | 1928-1929 | 1930-1931 | Waalwijk (speelplaats uitduels) |  |  |  |
| 39 | Kolping SDW | 6 | 5 | 1 | 0 | 1940-1941 | 1943-1944 |  |  |  |  |
| 40 | Longa | 6 | 4 | 2 | 0 | 1923-1924 | 1938-1939 |  |  |  |  |
| 41 | TSC | 6 | 6 | 0 | 0 | 1937-1938 | 1948-1949 | Oosterhout (speelplaats uitduels) |  |  |  |
| 42 | Tivoli | 6 | 6 | 0 | 0 | 1937-1938 | 1943-1944 |  |  |  |  |
| 43 | VIOST | 6 | 6 | 0 | 0 | 1941-1942 | 1943-1944 |  |  |  |  |
| 44 | VfB 1903 Kleve | 6 | 0 | 6 | 0 | 1909-1910 | 1912-1913 | Kleve (speelplaats uitduels) |  |  |  |
| 45 | Almania | 5 | 2 | 3 | 0 | 1940-1941 | 1980-1981 |  |  |  |  |
| 46 | Concordia (Maastricht) | 5 | 4 | 0 | 1 | 1909-1910 | 1910-1911 | Maastricht |  |  |  |
| 47 | Venlo | 5 | 0 | 5 | 0 | 1968-1969 | 1989-1990 |  |  |  |  |
| 48 | Wilhelmina (Roermond) | 5 | 0 | 3 | 2 | 1905-1906 | 1908-1909 | Roermond |  |  |  |
| 49 | 't Zesde | 4 | 4 | 0 | 0 | 1913-1914 | 1919-1920 |  |  |  |  |
| 50 | DOSKO | 4 | 4 | 0 | 0 | 1920-1921 | 1921-1922 |  |  |  |  |
| 51 | De Spechten | 4 | 4 | 0 | 0 | 1945-1946 | 1948-1949 |  |  |  |  |
| 52 | Deurne | 4 | 0 | 4 | 0 | 1973-1974 | 2009-2010 |  |  |  |  |
| 53 | Duits Militair Elftal | 4 | 0 | 4 | 0 | 1972-1973 | 1976-1977 |  |  |  |  |
| 54 | FCV | 4 | 0 | 4 | 0 | 1978-1979 | 2016-2017 |  |  |  |  |
| 55 | HBS (Maastricht) | 4 | 4 | 0 | 0 | 1909-1910 | 1910-1911 | Maastricht |  |  |  |
| 56 | Leonidas | 4 | 0 | 4 | 0 | 1981-1982 | 1997-1998 |  |  |  |  |
| 57 | Lierse SK | 4 | 0 | 4 | 0 | 1976-1977 | 2011-2012 |  |  |  |  |
| 58 | Montagnards | 4 | 0 | 4 | 0 | 1965-1966 | 1983-1984 |  |  |  |  |
| 59 | Patronaat (Maastricht) | 4 | 3 | 0 | 1 | 1909-1910 | 1910-1911 | Maastricht |  |  |  |
| 60 | Preussen (Krefeld) | 4 | 0 | 4 | 0 | 1911-1912 | 1939-1940 | Krefeld |  |  |  |
| 61 | RVV | 4 | 2 | 2 | 0 | 1915-1916 | 1996-1997 |  |  |  |  |
| 62 | SV Lottum | 4 | 0 | 4 | 0 | 1988-1989 | 2000-2001 |  |  |  |  |
| 63 | SVN | 4 | 0 | 4 | 0 | 1978-1979 | 1990-1991 |  |  |  |  |
| 64 | VCH | 4 | 0 | 4 | 0 | 1989-1990 | 2011-2012 |  |  |  |  |
| 65 | Vlissingen | 4 | 4 | 0 | 0 | 1946-1947 | 1947-1948 |  |  |  |  |
| 66 | Waalwijk | 4 | 4 | 0 | 0 | 1926-1927 | 1927-1928 | Waalwijk (speelplaats uitduels) |  |  |  |
| 67 | Weert'08 | 4 | 4 | 0 | 0 | 1941-1942 | 1942-1943 |  |  |  |  |
| 68 | Willem I | 4 | 2 | 2 | 0 | 1937-1938 | 1940-1941 |  |  |  |  |
| 69 | 1. FC Viersen 05 | 3 | 0 | 3 | 0 | 1978-1979 | 1989-1990 |  |  |  |  |
| 70 | Bevo | 3 | 0 | 3 | 0 | 1969-1970 | 1974-1975 |  |  |  |  |
| 71 | Duisburger SpV | 3 | 0 | 3 | 0 | 1909-1910 | 1955-1956 |  |  |  |  |
| 72 | Enschede | 3 | 0 | 3 | 0 | 1937-1938 | 1949-1950 |  |  |  |  |
| 73 | FC Oda | 3 | 0 | 3 | 0 | 1985-1986 | 1997-1998 |  |  |  |  |
| 74 | GRVC Rolduc | 3 | 0 | 3 | 0 | 1907-1908 | 1909-1910 |  |  |  |  |
| 75 | Helmond 2 (HVV Helmond) | 3 | 2 | 1 | 0 | 1906-1907 | 1906-1907 | Helmond (speelplaats uitduels) |  |  |  |
| 76 | Hoensbroek | 3 | 3 | 0 | 0 | 1929-1930 | 1948-1949 |  |  |  |  |
| 77 | Kaldenkirchen | 3 | 0 | 3 | 0 | 1964-1965 | 1967-1968 |  |  |  |  |
| 78 | OFI Kreta | 3 | 0 | 3 | 0 | 1991-1992 | 2013-2014 |  |  |  |  |
| 79 | Palemig | 3 | 2 | 1 | 0 | 1929-1930 | 1938-1939 | Palemig (speelplaats uitduels) |  |  |  |
| 80 | Quick Boys | 3 | 0 | 3 | 0 | 1989-1990 | 2010-2011 |  |  |  |  |
| 81 | RK SVO | 3 | 0 | 3 | 0 | 1990-1991 | 1998-1999 |  |  |  |  |
| 82 | SVVH | 3 | 0 | 3 | 0 | 1981-1982 | 1988-1989 |  |  |  |  |
| 83 | THOR Waterschei | 3 | 0 | 3 | 0 | 1958-1959 | 1978-1979 |  |  |  |  |
| 84 | TSV | 3 | 2 | 1 | 0 | 1922-1923 | 1957-1958 |  |  |  |  |
| 85 | Theole | 3 | 2 | 1 | 0 | 1937-1938 | 1952-1953 |  |  |  |  |
| 86 | VSC (Tilburg) | 3 | 3 | 0 | 0 | 1925-1926 | 1925-1926 | Tilburg |  |  |  |
| 87 | Zaltbommel | 3 | 3 | 0 | 0 | 1925-1926 | 1926-1927 |  |  |  |  |
| 88 | 't Gooi | 2 | 1 | 1 | 0 | 1916-1917 | 1951-1952 |  |  |  |  |
| 89 | 't Tweede | 2 | 2 | 0 | 0 | 1922-1923 | 1922-1923 |  |  |  |  |
| 90 | Al Jazira | 2 | 0 | 2 | 0 | 2004-2005 | 2005-2006 |  |  |  |  |
| 91 | Alliance | 2 | 1 | 0 | 1 | 1922-1923 | 1922-1923 |  |  |  |  |
| 92 | Bahia | 2 | 0 | 2 | 0 | 1956-1957 | 1956-1957 |  |  |  |  |
| 93 | Baronie-DNL | 2 | 2 | 0 | 0 | 1946-1947 | 1946-1947 |  |  |  |  |
| 94 | Beerschot | 2 | 0 | 2 | 0 | 1987-1988 | 1990-1991 |  |  |  |  |
| 95 | Bismarck (Krefeld) | 2 | 0 | 2 | 0 | 1908-1909 | 1908-1909 | Krefeld |  |  |  |
| 96 | Blackburn Rovers | 2 | 0 | 2 | 0 | 1956-1957 | 1959-1960 |  |  |  |  |
| 97 | Borussia (Mönchengladbach) | 2 | 0 | 2 | 0 | 1907-1908 | 1909-1910 | Mönchengladbach |  |  |  |
| 98 | Breda | 2 | 2 | 0 | 0 | 1935-1936 | 1935-1936 |  |  |  |  |
| 99 | DEVO | 2 | 2 | 0 | 0 | 1926-1927 | 1926-1927 |  |  |  |  |
| 100 | De Baronie | 2 | 2 | 0 | 0 | 1936-1937 | 1936-1937 |  |  |  |  |
| 101 | Dongen | 2 | 2 | 0 | 0 | 1931-1932 | 1931-1932 |  |  |  |  |
| 102 | Egchel | 2 | 0 | 2 | 0 | 1968-1969 | 1969-1970 |  |  |  |  |
| 103 | Excelsior (4e kl. am.) | 2 | 0 | 2 | 0 | 1983-1984 | 1985-1986 |  |  |  |  |
| 104 | FC Müllheim | 2 | 0 | 2 | 0 | 1972-1973 | 1973-1974 |  |  |  |  |
| 105 | Feijenoord | 2 | 0 | 2 | 0 | 1947-1948 | 1951-1952 |  |  |  |  |
| 106 | GFC '33 | 2 | 0 | 2 | 0 | 1973-1974 | 1984-1985 |  |  |  |  |
| 107 | Germania (Hilden) | 2 | 0 | 2 | 0 | 1911-1912 | 1912-1913 | Hilden |  |  |  |
| 108 | Getafe | 2 | 0 | 2 | 0 | 2007-2008 | 2011-2012 |  |  |  |  |
| 109 | Goes | 2 | 2 | 0 | 0 | 1943-1944 | 1943-1944 |  |  |  |  |
| 110 | Grashoek | 2 | 0 | 2 | 0 | 1984-1985 | 1994-1995 |  |  |  |  |
| 111 | HRC '27 | 2 | 0 | 2 | 0 | 1976-1977 | 2000-2001 |  |  |  |  |
| 112 | Hapoel Kfar Saba | 2 | 0 | 2 | 0 | 2001-2002 | 2006-2007 |  |  |  |  |
| 113 | Helden | 2 | 0 | 2 | 0 | 1989-1990 | 1997-1998 |  |  |  |  |
| 114 | Heythuysen | 2 | 0 | 2 | 0 | 1984-1985 | 1991-1992 |  |  |  |  |
| 115 | KFC Turnhout | 2 | 0 | 2 | 0 | 1990-1991 | 2001-2002 |  |  |  |  |
| 116 | KSV Horn | 2 | 0 | 2 | 0 | 1985-1986 | 2016-2017 |  |  |  |  |
| 117 | Kerkrade | 2 | 2 | 0 | 0 | 1949-1950 | 1949-1950 |  |  |  |  |
| 118 | Kimbria | 2 | 2 | 0 | 0 | 1940-1941 | 1940-1941 |  |  |  |  |
| 119 | Linne | 2 | 0 | 2 | 0 | 1980-1981 | 1981-1982 |  |  |  |  |
| 120 | Megacles | 2 | 0 | 2 | 0 | 1982-1983 | 1982-1983 |  |  |  |  |
| 121 | Meidericher SpV | 2 | 0 | 2 | 0 | 1911-1912 | 1911-1912 |  |  |  |  |
| 122 | Nuenen | 2 | 0 | 2 | 0 | 1986-1987 | 2004-2005 |  |  |  |  |
| 123 | Olympia | 2 | 0 | 2 | 0 | 1982-1983 | 1992-1993 |  |  |  |  |
| 124 | Philips SV | 2 | 2 | 0 | 0 | 1921-1922 | 1921-1922 |  |  |  |  |
| 125 | Pope | 2 | 2 | 0 | 0 | 1927-1928 | 1927-1928 |  |  |  |  |
| 126 | RKMSV | 2 | 0 | 2 | 0 | 1989-1990 | 1992-1993 |  |  |  |  |
| 127 | RKTVV | 2 | 2 | 0 | 0 | 1946-1947 | 1946-1947 |  |  |  |  |
| 128 | RWD Molenbeek | 2 | 0 | 2 | 0 | 1977-1978 | 1979-1980 |  |  |  |  |
| 129 | Rhenania (Krefeld) | 2 | 0 | 2 | 0 | 1906-1907 | 1907-1908 | Krefeld |  |  |  |
| 130 | Rheydter SV | 2 | 0 | 2 | 0 | 1987-1988 | 1989-1990 |  |  |  |  |
| 131 | SCH | 2 | 0 | 2 | 0 | 1936-1937 | 1942-1943 |  |  |  |  |
| 132 | SVC 2000 | 2 | 0 | 2 | 0 | 2003-2004 | 2005-2006 |  |  |  |  |
| 133 | Schwarz-Weiss Essen | 2 | 0 | 2 | 0 | 1980-1981 | 1981-1982 |  |  |  |  |
| 134 | Sevenum | 2 | 1 | 1 | 0 | 1942-1943 | 1943-1944 |  |  |  |  |
| 135 | Sint Niklaas SK | 2 | 0 | 2 | 0 | 1991-1992 | 1992-1993 |  |  |  |  |
| 136 | Sparta (Eindhoven) | 2 | 2 | 0 | 0 | 1906-1907 | 1906-1907 | Eindhoven |  |  |  |
| 137 | Sportverein Gelsenkirchen | 2 | 0 | 2 | 0 | 1909-1910 | 1910-1911 |  |  |  |  |
| 138 | Stormvogels | 2 | 0 | 2 | 0 | 1953-1954 | 1981-1982 |  |  |  |  |
| 139 | Susteren | 2 | 0 | 2 | 0 | 1976-1977 | 1977-1978 |  |  |  |  |
| 140 | Swalmen | 2 | 0 | 2 | 0 | 1994-1995 | 1995-1996 |  |  |  |  |
| 141 | TAC (Tegelen) | 2 | 2 | 0 | 0 | 1920-1921 | 1923-1924 | Tegelen |  |  |  |
| 142 | TOP | 2 | 2 | 0 | 0 | 1939-1940 | 1939-1940 |  |  | TOP Oss |  |
| 143 | UEFA Jeugd (16-18 jaar) | 2 | 0 | 2 | 0 | 1975-1976 | 1979-1980 |  |  |  |  |
| 144 | Union Düsseldorf | 2 | 0 | 2 | 0 | 1910-1911 | 1910-1911 |  |  |  |  |
| 145 | VV Heerlen '16 | 2 | 2 | 0 | 0 | 1953-1954 | 1953-1954 |  |  |  |  |
| 146 | VVA (Amsterdam) | 2 | 0 | 2 | 0 | 1910-1911 | 1911-1912 | Amsterdam |  |  |  |
| 147 | Valkenburg | 2 | 2 | 0 | 0 | 1912-1913 | 1912-1913 |  |  |  |  |
| 148 | Verbroedering Geel | 2 | 0 | 2 | 0 | 2002-2003 | 2003-2004 |  |  |  |  |
| 149 | Vitesse '08 | 2 | 0 | 2 | 0 | 1973-1974 | 1997-1998 |  |  |  |  |
| 150 | Vitesse (Maastricht) | 2 | 0 | 0 | 2 | 1904-1905 | 1904-1905 | Maastricht |  |  |  |
| 151 | Wanssum | 2 | 0 | 2 | 0 | 1981-1982 | 1982-1983 |  |  |  |  |
| 152 | Waregem | 2 | 0 | 2 | 0 | 1988-1989 | 1989-1990 |  |  |  |  |
| 153 | West Ham United Development Squad | 2 | 0 | 2 | 0 | 2015-2016 | 2016-2017 |  |  |  |  |
| 154 | Wilhelmina (Maastricht) | 2 | 2 | 0 | 0 | 1910-1911 | 1910-1911 | Maastricht |  |  |  |
| 155 | Wormatia Worms | 2 | 0 | 2 | 0 | 1959-1960 | 1959-1960 |  |  |  |  |
| 156 | Zeelandia | 2 | 2 | 0 | 0 | 1913-1914 | 1913-1914 |  |  |  |  |
| 157 | (selectie) Walsberg | 1 | 0 | 1 | 0 | 2000-2001 | 2000-2001 |  |  |  |  |
| 158 | 1. FC Köln (comb.) | 1 | 0 | 1 | 0 | 1992-1993 | 1992-1993 |  |  |  |  |
| 159 | 1. FC Mönchengladbach | 1 | 0 | 1 | 0 | 2015-2016 | 2015-2016 |  |  |  |  |
| 160 | ADO | 1 | 0 | 1 | 0 | 1952-1953 | 1952-1953 |  |  | ADO Den Haag |  |
| 161 | ADS | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  |  |  |  |
| 162 | AFC (Amsterdam) | 1 | 1 | 0 | 0 | 1911-1912 | 1911-1912 | Amsterdam |  |  |  |
| 163 | Achilles 1894 | 1 | 0 | 1 | 0 | 1991-1992 | 1991-1992 |  |  |  |  |
| 164 | Al Massary | 1 | 0 | 1 | 0 | 2000-2001 | 2000-2001 |  |  |  |  |
| 165 | Al Shabab (SAU) | 1 | 0 | 1 | 0 | 2016-2017 | 2016-2017 |  |  |  |  |
| 166 | Alexandria (Apeldoorn) | 1 | 0 | 1 | 0 | 1983-1984 | 1983-1984 | Apeldoorn |  |  |  |
| 167 | Arnhemse Boys | 1 | 0 | 1 | 0 | 1996-1997 | 1996-1997 |  |  |  |  |
| 168 | Athletic de Bilbao | 1 | 0 | 1 | 0 | 1988-1989 | 1988-1989 |  |  |  |  |
| 169 | Avenir (België) | 1 | 0 | 1 | 0 | 1910-1911 | 1910-1911 |  |  |  |  |
| 170 | BSC Unisson | 1 | 0 | 1 | 0 | 2004-2005 | 2004-2005 |  |  |  |  |
| 171 | BSV Südwest Nürnberg | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 |  |  |  |  |
| 172 | Baarlo | 1 | 0 | 1 | 0 | 1981-1982 | 1981-1982 |  |  |  |  |
| 173 | Barmer FK | 1 | 0 | 1 | 0 | 1909-1910 | 1909-1910 |  |  |  |  |
| 174 | Barmer FV | 1 | 0 | 1 | 0 | 1909-1910 | 1909-1910 |  |  |  |  |
| 175 | Bayer Leverkusen | 1 | 0 | 1 | 0 | 1957-1958 | 1957-1958 |  |  |  |  |
| 176 | Be Quick (Zutphen) | 1 | 0 | 1 | 0 | 1910-1911 | 1910-1911 | Zutphen |  |  |  |
| 177 | Benrath (Düsseldorf) | 1 | 0 | 1 | 0 | 1909-1910 | 1909-1910 | Düsseldorf |  |  |  |
| 178 | Berchem Sport | 1 | 0 | 1 | 0 | 1989-1990 | 1989-1990 |  |  |  |  |
| 179 | Besiktas | 1 | 0 | 1 | 0 | 1992-1993 | 1992-1993 |  |  |  |  |
| 180 | Bieslo | 1 | 0 | 1 | 0 | 2009-2010 | 2009-2010 |  |  |  |  |
| 181 | Blackpool | 1 | 0 | 1 | 0 | 1959-1960 | 1959-1960 |  |  |  |  |
| 182 | Blauw Geel (2e kl. am.) | 1 | 0 | 1 | 0 | 1988-1989 | 1988-1989 |  |  |  |  |
| 183 | Boekoel | 1 | 0 | 1 | 0 | 1989-1990 | 1989-1990 |  |  |  |  |
| 184 | Born | 1 | 0 | 1 | 0 | 1984-1985 | 1984-1985 |  |  |  |  |
| 185 | Botev Plodviv | 1 | 0 | 1 | 0 | 1994-1995 | 1994-1995 |  |  |  |  |
| 186 | Braunfelds | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  |  |  |  |
| 187 | Brevendia | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  |  |  |  |
| 188 | Bristol Rovers | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 |  |  |  |  |
| 189 | Burgsolms | 1 | 0 | 1 | 0 | 1970-1971 | 1970-1971 |  |  |  |  |
| 190 | Cadetten (garnizoen Venlo) | 1 | 0 | 1 | 0 | 1908-1909 | 1908-1909 |  |  |  |  |
| 191 | Cercle Brugge | 1 | 0 | 1 | 0 | 1973-1974 | 1973-1974 |  |  |  |  |
| 192 | Charleroi | 1 | 0 | 1 | 0 | 2012-2013 | 2012-2013 |  |  |  |  |
| 193 | Chicago Sting | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 |  |  |  |  |
| 194 | Comb. Arnhem | 1 | 0 | 1 | 0 | 1983-1984 | 1983-1984 |  |  |  |  |
| 195 | Comb. Venray - Wittenhorst | 1 | 0 | 1 | 0 | 1958-1959 | 1958-1959 |  |  |  |  |
| 196 | Cruzeiro | 1 | 0 | 1 | 0 | 1959-1960 | 1959-1960 |  |  |  |  |
| 197 | DESM Weert | 1 | 0 | 1 | 0 | 1984-1985 | 1984-1985 |  |  |  |  |
| 198 | DIS | 1 | 0 | 1 | 0 | 1977-1978 | 1977-1978 |  |  |  |  |
| 199 | DJCK Leuth | 1 | 0 | 1 | 0 | 1980-1981 | 1980-1981 |  |  |  |  |
| 200 | DJK Giesenkirchen | 1 | 0 | 1 | 0 | 1992-1993 | 1992-1993 |  |  |  |  |
| 201 | De Ster | 1 | 0 | 1 | 0 | 1982-1983 | 1982-1983 |  |  |  |  |
| 202 | Derby County | 1 | 0 | 1 | 0 | 1956-1957 | 1956-1957 |  |  |  |  |
| 203 | Dynamo Dresden | 1 | 0 | 1 | 0 | 2011-2012 | 2011-2012 |  |  |  |  |
| 204 | Dülken | 1 | 0 | 1 | 0 | 1991-1992 | 1991-1992 |  |  |  |  |
| 205 | Düsseldorf SV | 1 | 0 | 1 | 0 | 1911-1912 | 1911-1912 |  |  |  |  |
| 206 | EMM (oud) | 1 | 1 | 0 | 0 | 1912-1913 | 1912-1913 |  |  |  |  |
| 207 | EWC | 1 | 0 | 1 | 0 | 1985-1986 | 1985-1986 |  |  |  |  |
| 208 | Eindse Boys | 1 | 0 | 1 | 0 | 1969-1970 | 1969-1970 |  |  |  |  |
| 209 | Enter | 1 | 0 | 1 | 0 | 1986-1987 | 1986-1987 |  |  |  |  |
| 210 | Essen (3e kl. am.) | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 |  |  |  |  |
| 211 | Essener TV | 1 | 0 | 1 | 0 | 1911-1912 | 1911-1912 |  |  |  |  |
| 212 | Excellent | 1 | 0 | 1 | 0 | 1999-2000 | 1999-2000 |  |  |  |  |
| 213 | Excelsior '18 (Broekhuizenvorst) | 1 | 0 | 1 | 0 | 1981-1982 | 1981-1982 | Broekhuizenvorst |  |  |  |
| 214 | Excelsior (3e kl. am.) | 1 | 0 | 1 | 0 | 1986-1987 | 1986-1987 |  |  |  |  |
| 215 | Excelsior (Brussel) | 1 | 0 | 1 | 0 | 1912-1913 | 1912-1913 | Brussel |  |  |  |
| 216 | FC Bad Neuenahr | 1 | 0 | 1 | 0 | 1962-1963 | 1962-1963 |  |  |  |  |
| 217 | FC Bayer 05 Uerdingen | 1 | 0 | 1 | 0 | 1980-1981 | 1980-1981 |  |  |  |  |
| 218 | FC Dülken | 1 | 0 | 1 | 0 | 1985-1986 | 1985-1986 |  |  |  |  |
| 219 | FC Herzogenaurach | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 |  |  |  |  |
| 220 | FC München-Gladbach | 1 | 0 | 1 | 0 | 1911-1912 | 1911-1912 |  |  |  |  |
| 221 | FC Neuss | 1 | 0 | 1 | 0 | 1929-1930 | 1929-1930 |  |  |  |  |
| 222 | FC Neuss 2 | 1 | 0 | 1 | 0 | 1964-1965 | 1964-1965 |  |  |  |  |
| 223 | FC Porto | 1 | 0 | 1 | 0 | 2014-2015 | 2014-2015 |  |  |  |  |
| 224 | FC Steyl | 1 | 0 | 1 | 0 | 1981-1982 | 1981-1982 |  |  |  |  |
| 225 | FC VVV (C) | 1 | 0 | 1 | 0 | 1977-1978 | 1977-1978 |  |  |  |  |
| 226 | FC Vaslui | 1 | 0 | 1 | 0 | 2008-2009 | 2008-2009 |  |  |  |  |
| 227 | FCRIA | 1 | 0 | 1 | 0 | 1984-1985 | 1984-1985 |  |  |  |  |
| 228 | FK. Slavia Sofia | 1 | 0 | 1 | 0 | 1988-1989 | 1988-1989 |  |  |  |  |
| 229 | Fortuna (Vlaardingen) | 1 | 1 | 0 | 0 | 1926-1927 | 1926-1927 | Vlaardingen |  |  |  |
| 230 | Friesland | 1 | 0 | 1 | 0 | 1948-1949 | 1948-1949 |  |  |  |  |
| 231 | GFC Goor | 1 | 0 | 1 | 0 | 2004-2005 | 2004-2005 |  |  |  |  |
| 232 | GSV | 1 | 0 | 1 | 0 | 1996-1997 | 1996-1997 |  |  |  |  |
| 233 | Gazi Osman Pasa | 1 | 0 | 1 | 0 | 2003-2004 | 2003-2004 |  |  |  |  |
| 234 | Germania (Ratingen) | 1 | 0 | 1 | 0 | 1906-1907 | 1906-1907 | Ratingen |  |  |  |
| 235 | Germanicus (Roermond) | 1 | 0 | 1 | 0 | 1908-1909 | 1908-1909 | Roermond |  |  |  |
| 236 | Grathem | 1 | 0 | 1 | 0 | 1984-1985 | 1984-1985 |  |  |  |  |
| 237 | Grenzland-Auswahl | 1 | 0 | 1 | 0 | 2013-2014 | 2013-2014 |  |  |  |  |
| 238 | Groene Ster | 1 | 1 | 0 | 0 | 1935-1936 | 1935-1936 |  |  |  |  |
| 239 | Groesbeekse Boys | 1 | 0 | 1 | 0 | 1986-1987 | 1986-1987 |  |  |  |  |
| 240 | Groot Helden | 1 | 0 | 1 | 0 | 2001-2002 | 2001-2002 |  |  |  |  |
| 241 | HMS | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  |  |  |  |
| 242 | HVV | 1 | 0 | 1 | 0 | 2007-2008 | 2007-2008 |  |  |  |  |
| 243 | HVV Te Werve | 1 | 0 | 1 | 0 | 2016-2017 | 2016-2017 |  |  |  |  |
| 244 | Halmstads BK | 1 | 0 | 1 | 0 | 1980-1981 | 1980-1981 |  |  |  |  |
| 245 | Hapert | 1 | 0 | 1 | 0 | 1977-1978 | 1977-1978 |  |  |  |  |
| 246 | Hapoel Haifa | 1 | 0 | 1 | 0 | 2000-2001 | 2000-2001 |  |  |  |  |
| 247 | Heel | 1 | 0 | 1 | 0 | 1984-1985 | 1984-1985 |  |  |  |  |
| 248 | Heer | 1 | 0 | 1 | 0 | 1965-1966 | 1965-1966 |  |  |  |  |
| 249 | Heerlen Sport | 1 | 1 | 0 | 0 | 1937-1938 | 1937-1938 |  |  |  |  |
| 250 | Heerlen Sport (oud) | 1 | 1 | 0 | 0 | 1927-1928 | 1927-1928 |  |  |  |  |
| 251 | Helden Combinatie | 1 | 0 | 1 | 0 | 1974-1975 | 1974-1975 |  |  |  |  |
| 252 | Helders Elftal | 1 | 0 | 1 | 0 | 2011-2012 | 2011-2012 |  |  |  |  |
| 253 | Helderse Amateur Selectie | 1 | 0 | 1 | 0 | 1987-1988 | 1987-1988 |  |  |  |  |
| 254 | Helmond (HVV Helmond) | 1 | 0 | 1 | 0 | 1906-1907 | 1906-1907 |  |  |  |  |
| 255 | Hereford United | 1 | 0 | 1 | 0 | 1950-1951 | 1950-1951 |  |  |  |  |
| 256 | Hildener FC 1908 | 1 | 0 | 1 | 0 | 1910-1911 | 1910-1911 |  |  |  |  |
| 257 | Hochfelder FC | 1 | 0 | 1 | 0 | 1911-1912 | 1911-1912 |  |  |  |  |
| 258 | Hochfelder SpV (Duisburg) | 1 | 0 | 0 | 1 | 1905-1906 | 1905-1906 | Duisburg |  |  |  |
| 259 | Holland | 1 | 0 | 1 | 0 | 1988-1989 | 1988-1989 |  |  |  |  |
| 260 | Horn | 1 | 0 | 1 | 0 | 1974-1975 | 1974-1975 |  |  |  |  |
| 261 | Ingolstadt | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 |  |  |  |  |
| 262 | Inter Bratislava | 1 | 0 | 1 | 0 | 1985-1986 | 1985-1986 |  |  |  |  |
| 263 | Juventino | 1 | 0 | 1 | 0 | 1985-1986 | 1985-1986 |  |  |  |  |
| 264 | KACM (Marrakech) | 1 | 0 | 1 | 0 | 1986-1987 | 1986-1987 | Marrakech |  |  |  |
| 265 | KEV | 1 | 0 | 1 | 0 | 1975-1976 | 1975-1976 |  |  |  |  |
| 266 | KFC | 1 | 0 | 1 | 0 | 1964-1965 | 1964-1965 |  |  | KFC Uerdingen 05 |  |
| 267 | KV Mechelen | 1 | 0 | 1 | 0 | 1981-1982 | 1981-1982 |  |  |  |  |
| 268 | KVC | 1 | 0 | 1 | 0 | 1993-1994 | 1993-1994 |  |  | KVC Westerlo |  |
| 269 | Kaldenkirchen I | 1 | 0 | 1 | 0 | 1964-1965 | 1964-1965 |  |  |  |  |
| 270 | Kempense Combinatie | 1 | 0 | 1 | 0 | 1969-1970 | 1969-1970 |  |  |  |  |
| 271 | Kinheim (oud) | 1 | 1 | 0 | 0 | 1917-1918 | 1917-1918 |  |  |  |  |
| 272 | Kreis Elftal Moers | 1 | 0 | 1 | 0 | 1960-1961 | 1960-1961 |  |  |  |  |
| 273 | Kreis Koblenz | 1 | 0 | 1 | 0 | 1959-1960 | 1959-1960 |  |  |  |  |
| 274 | Kring Horst | 1 | 0 | 1 | 0 | 1969-1970 | 1969-1970 |  |  |  |  |
| 275 | LVVV | 1 | 0 | 1 | 0 | 1969-1970 | 1969-1970 |  |  |  |  |
| 276 | Laar | 1 | 0 | 1 | 0 | 1981-1982 | 1981-1982 |  |  |  |  |
| 277 | Leeuwarden | 1 | 0 | 1 | 0 | 1957-1958 | 1957-1958 |  |  |  |  |
| 278 | Leicester City | 1 | 0 | 1 | 0 | 1974-1975 | 1974-1975 |  |  |  |  |
| 279 | Limburgs (Olympisch) Amateur Elftal | 1 | 0 | 1 | 0 | 1982-1983 | 1982-1983 |  |  |  |  |
| 280 | Limburgs Amateur Elftal | 1 | 0 | 1 | 0 | 1975-1976 | 1975-1976 |  |  |  |  |
| 281 | Limburgsch bondselftal | 1 | 0 | 1 | 0 | 1912-1913 | 1912-1913 |  |  |  |  |
| 282 | Limburgsch elftal | 1 | 0 | 1 | 0 | 1909-1910 | 1909-1910 |  |  |  |  |
| 283 | Limburgse amateurs | 1 | 0 | 1 | 0 | 1958-1959 | 1958-1959 |  |  |  |  |
| 284 | Llanelly | 1 | 0 | 1 | 0 | 1950-1951 | 1950-1951 |  |  |  |  |
| 285 | Loenermark | 1 | 0 | 1 | 0 | 1988-1989 | 1988-1989 |  |  |  |  |
| 286 | Lokomotiv Plovdiv | 1 | 0 | 1 | 0 | 1993-1994 | 1993-1994 |  |  |  |  |
| 287 | Lommel United | 1 | 0 | 1 | 0 | 2015-2016 | 2015-2016 |  |  |  |  |
| 288 | Ludvika | 1 | 0 | 1 | 0 | 1949-1950 | 1949-1950 |  |  |  |  |
| 289 | MGS | 1 | 0 | 1 | 0 | 1937-1938 | 1937-1938 |  |  |  |  |
| 290 | Maasbracht | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  |  |  |  |
| 291 | Maccabi Petah Tikva | 1 | 0 | 1 | 0 | 2005-2006 | 2005-2006 |  |  |  |  |
| 292 | Maccabi Tel Aviv | 1 | 0 | 1 | 0 | 2008-2009 | 2008-2009 |  |  |  |  |
| 293 | Marburg | 1 | 0 | 1 | 0 | 1956-1957 | 1956-1957 |  |  |  |  |
| 294 | Merefeldia | 1 | 0 | 1 | 0 | 1982-1983 | 1982-1983 |  |  |  |  |
| 295 | Merselo | 1 | 0 | 1 | 0 | 1989-1990 | 1989-1990 |  |  |  |  |
| 296 | Merthyr Tydfil | 1 | 0 | 1 | 0 | 1950-1951 | 1950-1951 |  |  |  |  |
| 297 | Montignies Olympic (Charleroi) | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 | Charleroi |  |  |  |
| 298 | Myhl | 1 | 0 | 1 | 0 | 1970-1971 | 1970-1971 |  |  |  |  |
| 299 | NES (Nijmegen) | 1 | 0 | 1 | 0 | 1909-1910 | 1909-1910 | Nijmegen |  |  |  |
| 300 | NVB (Hattem) | 1 | 0 | 1 | 0 | 1988-1989 | 1988-1989 | Hattem |  |  |  |
| 301 | Nederlands Elftal | 1 | 0 | 1 | 0 | 1984-1985 | 1984-1985 |  |  |  |  |
| 302 | Neeroeteren | 1 | 0 | 1 | 0 | 1993-1994 | 1993-1994 |  |  |  |  |
| 303 | Neptunus | 1 | 0 | 1 | 0 | 1948-1949 | 1948-1949 |  |  |  |  |
| 304 | Nieuw Weerdinge | 1 | 0 | 1 | 0 | 1977-1978 | 1977-1978 |  |  |  |  |
| 305 | Nieuwenhoorn | 1 | 0 | 1 | 0 | 1996-1997 | 1996-1997 |  |  |  |  |
| 306 | Nijmeegs elftal | 1 | 0 | 1 | 0 | 1910-1911 | 1910-1911 |  |  |  |  |
| 307 | Nijmeegse combinatie | 1 | 0 | 1 | 0 | 1910-1911 | 1910-1911 |  |  |  |  |
| 308 | Noord-Limburgs Elftal | 1 | 0 | 1 | 0 | 1955-1956 | 1955-1956 |  |  |  |  |
| 309 | Noord-Limburgse Selectie | 1 | 0 | 1 | 0 | 1956-1957 | 1956-1957 |  |  |  |  |
| 310 | Nord Club Foresta | 1 | 0 | 1 | 0 | 2000-2001 | 2000-2001 |  |  |  |  |
| 311 | Norwich City | 1 | 0 | 1 | 0 | 2005-2006 | 2005-2006 |  |  |  |  |
| 312 | ODC | 1 | 0 | 1 | 0 | 1987-1988 | 1987-1988 |  |  |  |  |
| 313 | ONS | 1 | 0 | 1 | 0 | 1922-1923 | 1922-1923 |  |  |  |  |
| 314 | OSV | 1 | 1 | 0 | 0 | 1931-1932 | 1931-1932 |  |  |  |  |
| 315 | OVC '85 | 1 | 0 | 1 | 0 | 1996-1997 | 1996-1997 |  |  |  |  |
| 316 | Olympia (Boxmeer) | 1 | 0 | 1 | 0 | 1981-1982 | 1981-1982 | Boxmeer |  |  |  |
| 317 | Osasuna | 1 | 0 | 1 | 0 | 2012-2013 | 2012-2013 |  |  |  |  |
| 318 | Overpelt | 1 | 0 | 1 | 0 | 2000-2001 | 2000-2001 |  |  |  |  |
| 319 | PSV '35 | 1 | 0 | 1 | 0 | 1983-1984 | 1983-1984 |  |  |  |  |
| 320 | PSV (comb.) | 1 | 0 | 1 | 0 | 1985-1986 | 1985-1986 |  |  |  |  |
| 321 | Paris Saint-Germain | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  |  |  |  |
| 322 | Preussen (Duisburg) | 1 | 0 | 1 | 0 | 1913-1914 | 1913-1914 | Duisburg |  |  |  |
| 323 | Purmersteijn | 1 | 1 | 0 | 0 | 1919-1920 | 1919-1920 |  |  |  |  |
| 324 | Quick (Amersfoort) | 1 | 0 | 1 | 0 | 1911-1912 | 1911-1912 | Amersfoort |  |  |  |
| 325 | Quick 2 (Nijmegen) | 1 | 0 | 1 | 0 | 1910-1911 | 1910-1911 | Nijmegen |  |  |  |
| 326 | Quick Boys (Katwijk) | 1 | 0 | 1 | 0 | 1983-1984 | 1983-1984 | Katwijk |  |  |  |
| 327 | RK Urmondia | 1 | 0 | 1 | 0 | 1980-1981 | 1980-1981 |  |  |  |  |
| 328 | RKC Waalwijk (comb.) | 1 | 0 | 1 | 0 | 2003-2004 | 2003-2004 |  |  |  |  |
| 329 | RKDSO | 1 | 0 | 1 | 0 | 1980-1981 | 1980-1981 |  |  |  |  |
| 330 | RKMV | 1 | 0 | 1 | 0 | 1973-1974 | 1973-1974 |  |  |  |  |
| 331 | RKVV Sint Joost | 1 | 0 | 1 | 0 | 1981-1982 | 1981-1982 |  |  |  |  |
| 332 | RVC | 1 | 0 | 1 | 0 | 1972-1973 | 1972-1973 |  |  |  |  |
| 333 | Racing Gent (3e nat. klasse) | 1 | 0 | 1 | 0 | 1996-1997 | 1996-1997 |  |  |  |  |
| 334 | Raja Casablanca | 1 | 0 | 1 | 0 | 1986-1987 | 1986-1987 |  |  |  |  |
| 335 | Real Madrid | 1 | 0 | 1 | 0 | 1987-1988 | 1987-1988 |  |  |  |  |
| 336 | Regioteam Garderen | 1 | 0 | 1 | 0 | 2008-2009 | 2008-2009 |  |  |  |  |
| 337 | Resia | 1 | 0 | 1 | 0 | 1991-1992 | 1991-1992 |  |  |  |  |
| 338 | Reünie | 1 | 0 | 1 | 0 | 1986-1987 | 1986-1987 |  |  |  |  |
| 339 | Rhenania (Duisburg) | 1 | 0 | 1 | 0 | 1908-1909 | 1908-1909 | Duisburg |  |  |  |
| 340 | Robur et Velocitas | 1 | 0 | 1 | 0 | 1912-1913 | 1912-1913 |  |  |  |  |
| 341 | Roda JC (comb.) | 1 | 0 | 1 | 0 | 2002-2003 | 2002-2003 |  |  |  |  |
| 342 | Roermond (Germanicus-combinatie) | 1 | 0 | 1 | 0 | 1909-1910 | 1909-1910 |  |  |  |  |
| 343 | Rood Wit (St. Willebrord) | 1 | 0 | 1 | 0 | 1983-1984 | 1983-1984 |  |  |  |  |
| 344 | Roodborstjes | 1 | 1 | 0 | 0 | 1924-1925 | 1924-1925 |  |  |  |  |
| 345 | Royal Racing Heirnis Gent | 1 | 0 | 1 | 0 | 1998-1999 | 1998-1999 |  |  |  |  |
| 346 | SC Hasselt | 1 | 0 | 1 | 0 | 1971-1972 | 1971-1972 |  |  |  |  |
| 347 | SC Lokeren | 1 | 0 | 1 | 0 | 1995-1996 | 1995-1996 |  |  |  |  |
| 348 | SC Teutonia | 1 | 0 | 1 | 0 | 1971-1972 | 1971-1972 |  |  |  |  |
| 349 | SK Beveren | 1 | 0 | 1 | 0 | 1995-1996 | 1995-1996 |  |  |  |  |
| 350 | SK Lommel | 1 | 0 | 1 | 0 | 1996-1997 | 1996-1997 |  |  |  |  |
| 351 | SK Tongeren | 1 | 0 | 1 | 0 | 1991-1992 | 1991-1992 |  |  |  |  |
| 352 | SSS '18 | 1 | 0 | 1 | 0 | 1993-1994 | 1993-1994 |  |  |  |  |
| 353 | SV 08 Rheydt | 1 | 0 | 1 | 0 | 1998-1999 | 1998-1999 |  |  |  |  |
| 354 | SV EMS | 1 | 0 | 1 | 0 | 1997-1998 | 1997-1998 |  |  |  |  |
| 355 | SV Herkenbosch | 1 | 0 | 1 | 0 | 1984-1985 | 1984-1985 |  |  |  |  |
| 356 | SV Herkenbosch '39 | 1 | 0 | 1 | 0 | 1985-1986 | 1985-1986 |  |  |  |  |
| 357 | SV Heythuysen | 1 | 0 | 1 | 0 | 2012-2013 | 2012-2013 |  |  |  |  |
| 358 | SV Mönchengladbach | 1 | 0 | 1 | 0 | 1926-1927 | 1926-1927 |  |  |  |  |
| 359 | SVH '39 | 1 | 0 | 1 | 0 | 1989-1990 | 1989-1990 |  |  |  |  |
| 360 | Shendyan Dind | 1 | 0 | 1 | 0 | 2004-2005 | 2004-2005 |  |  |  |  |
| 361 | Sparta | 1 | 0 | 1 | 0 | 1995-1996 | 1995-1996 |  |  | Sparta '18, Sparta (Sevenum), Sparta Rotterdam |  |
| 362 | Sparta (4e kl. am.) | 1 | 0 | 1 | 0 | 1973-1974 | 1973-1974 |  |  |  |  |
| 363 | Spfg. Jahn Forchheim | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 |  |  |  |  |
| 364 | Spiel und Sport (Bochum) | 1 | 0 | 1 | 0 | 1911-1912 | 1911-1912 | Bochum |  |  |  |
| 365 | Sportclub Doesburg '65 | 1 | 0 | 1 | 0 | 1986-1987 | 1986-1987 |  |  |  |  |
| 366 | Sportclub Emma | 1 | 0 | 1 | 0 | 1948-1949 | 1948-1949 |  |  |  |  |
| 367 | Sportfreunde Siegen | 1 | 0 | 1 | 0 | 1960-1961 | 1960-1961 |  |  |  |  |
| 368 | Sporting Lissabon | 1 | 0 | 1 | 0 | 1993-1994 | 1993-1994 |  |  |  |  |
| 369 | Staatsmijn Emma | 1 | 0 | 1 | 0 | 1937-1938 | 1937-1938 |  |  |  |  |
| 370 | Staatsmijn Maurits | 1 | 1 | 0 | 0 | 1937-1938 | 1937-1938 |  |  |  |  |
| 371 | Stein | 1 | 1 | 0 | 0 | 1935-1936 | 1935-1936 |  |  |  |  |
| 372 | Stork (Boxmeer) | 1 | 0 | 1 | 0 | 1987-1988 | 1987-1988 | Boxmeer |  |  |  |
| 373 | Streekelftal | 1 | 0 | 1 | 0 | 1983-1984 | 1983-1984 |  |  |  |  |
| 374 | Streekelftal Breyell | 1 | 0 | 1 | 0 | 1977-1978 | 1977-1978 |  |  |  |  |
| 375 | Streekelftal Horst / Venray | 1 | 0 | 1 | 0 | 1970-1971 | 1970-1971 |  |  |  |  |
| 376 | Streekelftal Meerlo | 1 | 0 | 1 | 0 | 1974-1975 | 1974-1975 |  |  |  |  |
| 377 | Suriname | 1 | 0 | 1 | 0 | 2008-2009 | 2008-2009 |  |  |  |  |
| 378 | Swift | 1 | 0 | 1 | 0 | 1976-1977 | 1976-1977 |  |  |  |  |
| 379 | Swift '36 | 1 | 0 | 1 | 0 | 1998-1999 | 1998-1999 |  |  |  |  |
| 380 | THOR 2 (Venlo) | 1 | 0 | 0 | 1 | 1904-1905 | 1904-1905 | Venlo |  |  |  |
| 381 | TOP '27 | 1 | 0 | 1 | 0 | 2001-2002 | 2001-2002 |  |  |  |  |
| 382 | TROS Elftal | 1 | 0 | 1 | 0 | 1974-1975 | 1974-1975 |  |  |  |  |
| 383 | TSV Altenfurth | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 |  |  |  |  |
| 384 | TSV Giesen | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  |  |  |  |
| 385 | TUS Grevenbroich | 1 | 0 | 1 | 0 | 1983-1984 | 1983-1984 |  |  |  |  |
| 386 | Tegels Elftal | 1 | 0 | 1 | 0 | 1992-1993 | 1992-1993 |  |  |  |  |
| 387 | Tongeren | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  |  |  |  |
| 388 | Tottenham Hotspur | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  |  |  |  |
| 389 | UDI '19 | 1 | 0 | 1 | 0 | 1992-1993 | 1992-1993 |  |  |  |  |
| 390 | USC Bardolino | 1 | 0 | 1 | 0 | 1985-1986 | 1985-1986 |  |  |  |  |
| 391 | UVV | 1 | 0 | 1 | 0 | 1936-1937 | 1936-1937 |  |  |  |  |
| 392 | Union Hamborn | 1 | 0 | 1 | 0 | 1926-1927 | 1926-1927 |  |  |  |  |
| 393 | Union Krefeld | 1 | 0 | 1 | 0 | 1955-1956 | 1955-1956 |  |  |  |  |
| 394 | Urk | 1 | 0 | 1 | 0 | 1999-2000 | 1999-2000 |  |  |  |  |
| 395 | VSCO | 1 | 0 | 1 | 0 | 1988-1989 | 1988-1989 |  |  |  |  |
| 396 | VV Boekel | 1 | 0 | 1 | 0 | 2005-2006 | 2005-2006 |  |  |  |  |
| 397 | VVOP | 1 | 0 | 1 | 0 | 1988-1989 | 1988-1989 |  |  |  |  |
| 398 | VVV Oude Glorie | 1 | 0 | 1 | 0 | 1963-1964 | 1963-1964 |  |  |  |  |
| 399 | VVV-Venlo (uitshirt) | 1 | 0 | 1 | 0 | 2024-2025 | 2024-2025 |  |  |  |  |
| 400 | Valkenswaard | 1 | 0 | 1 | 0 | 1969-1970 | 1969-1970 |  |  |  |  |
| 401 | Velbert | 1 | 0 | 1 | 0 | 1970-1971 | 1970-1971 |  |  |  |  |
| 402 | Venlosche Selectie | 1 | 0 | 1 | 0 | 1989-1990 | 1989-1990 |  |  |  |  |
| 403 | Venray | 1 | 0 | 1 | 0 | 1972-1973 | 1972-1973 |  |  |  |  |
| 404 | Vesta | 1 | 0 | 1 | 0 | 1969-1970 | 1969-1970 |  |  |  |  |
| 405 | VfB Stuttgart II | 1 | 0 | 1 | 0 | 2011-2012 | 2011-2012 |  |  |  |  |
| 406 | VfB Wissen | 1 | 0 | 1 | 0 | 1960-1961 | 1960-1961 |  |  |  |  |
| 407 | Vianen Vooruit | 1 | 0 | 1 | 0 | 1994-1995 | 1994-1995 |  |  |  |  |
| 408 | Victoria | 1 | 0 | 1 | 0 | 1983-1984 | 1983-1984 |  |  |  |  |
| 409 | Viktoria Berlijn | 1 | 0 | 1 | 0 | 1958-1959 | 1958-1959 |  |  |  |  |
| 410 | Viktoria Goch | 1 | 0 | 1 | 0 | 1985-1986 | 1985-1986 |  |  |  |  |
| 411 | Vitesse (3e kl. am.) | 1 | 0 | 1 | 0 | 1975-1976 | 1975-1976 |  |  |  |  |
| 412 | Vriendenschaar (Tiel) | 1 | 1 | 0 | 0 | 1906-1907 | 1906-1907 | Tiel |  |  |  |
| 413 | Vroomshoopse Boys | 1 | 0 | 1 | 0 | 1986-1987 | 1986-1987 |  |  |  |  |
| 414 | Wacker Wien | 1 | 0 | 1 | 0 | 1956-1957 | 1956-1957 |  |  |  |  |
| 415 | Waubachse Boys | 1 | 1 | 0 | 0 | 1949-1950 | 1949-1950 |  |  |  |  |
| 416 | West Bromwich Albion | 1 | 0 | 1 | 0 | 2010-2011 | 2010-2011 |  |  |  |  |
| 417 | Westlands Elftal | 1 | 0 | 1 | 0 | 2015-2016 | 2015-2016 |  |  |  |  |
| 418 | Wetzlar | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  |  |  |  |
| 419 | Wiener Sportklub | 1 | 0 | 1 | 0 | 1954-1955 | 1954-1955 |  |  |  |  |
| 420 | Wilhelmina ('s-Hertogenbosch) | 1 | 0 | 1 | 0 | 1927-1928 | 1927-1928 |  |  |  |  |
| 421 | Willem II 2 (Tilburg) | 1 | 0 | 0 | 1 | 1906-1907 | 1906-1907 | Tilburg |  |  |  |
| 422 | Winterslag | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  |  |  |  |
| 423 | Winterswijk | 1 | 0 | 1 | 0 | 1977-1978 | 1977-1978 |  |  |  |  |
| 424 | Wit Groen (Vaals) | 1 | 0 | 1 | 0 | 1977-1978 | 1977-1978 | Vaals |  |  |  |
| 425 | Wit-Zwart | 1 | 1 | 0 | 0 | 1942-1943 | 1942-1943 |  |  |  |  |
| 426 | Witten 07 | 1 | 0 | 1 | 0 | 1979-1980 | 1979-1980 |  |  |  |  |
| 427 | Wuustwezel | 1 | 0 | 1 | 0 | 1978-1979 | 1978-1979 |  |  |  |  |
| 428 | Wylre | 1 | 0 | 1 | 0 | 1995-1996 | 1995-1996 |  |  |  |  |
| 429 | ZFC Zeilberg | 1 | 0 | 1 | 0 | 1985-1986 | 1985-1986 |  |  |  |  |
| 430 | Zagreb | 1 | 0 | 1 | 0 | 1955-1956 | 1955-1956 |  |  |  |  |
| 431 | Zamalek | 1 | 0 | 1 | 0 | 2000-2001 | 2000-2001 |  |  |  |  |
