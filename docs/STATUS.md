# Status per chat

Elke chat werkt alleen zijn eigen kopje bij. Wat een andere chat moet oppakken, staat onder
**Klaar voor andere chat**, met de naam van die chat erbij. De regels staan in [`AFSPRAKEN.md`](AFSPRAKEN.md).

_Beginstand 10-12-2026, opgemaakt uit de repository (commit `51a8c6d`)._

## A – Data-prof

**Af**
- **Persoonsgegevens via de wachtrij** (15-12-2026, opgave Dave): w0015 Hans Soentjens (algemeen directeur), geboren
  24-02-1956 (bron: Dave; Dave schreef "Soentjes"). w0016 Peter Thonen (speler 1969-71) overleden 08-10-2025, 74 jaar,
  volgens de overlijdensadvertentie op Belfeld.nu (16-10-2025); leeftijd klopt met geboortedatum 02-03-1951.
  Overlijdensplaats staat niet in de advertentie en is niet ingevuld. Proefbouw: beide komen goed in `data.json`.
- 2814 officiële duels betaald voetbal in `site/data.json` (fmt 2), met `stats.json` (debuut,
  afscheid, eerste doelpunt, trainers, scheidsrechters, tijdlijn).
- Seizoen 1954-55 in drie delen, de extra competitie van 1983 als oefenduels, nacompetities en
  periodetitels (1982-83).
- Bronnenlijst per wedstrijd (`wedstrijd_bronnen.json`), controlelijst en seizoensstatus.
- Blok "wedstrijd van afgelopen dinsdag" (10-12-2026): **VVV-Venlo – RKC Waalwijk 0-3 (0-1)**, inhaalduel
  van speelronde 17 op di 8-12-2026 (was 27-11). Ingevoerd volgens `UPDATE.md`: uitslag, ruststand,
  opstelling met basis/invallers en wisselminuten, doelpunten met minuut (De Wijs 24', Stokkers 81',
  Varela 83'), kaarten met minuut (Clancy geel 32' en tweede geel 38', Verstraeten 63'; RKC: Van
  Gelderen 38', Kuijpers 52'), 4.305 toeschouwers, scheidsrechter Niels Boel, stadion De Koel
  (afgeleid), stand na 18 duels (VVV 3e). Bronnen: Transfermarkt en voetbal.com (alles gelijk),
  Wikipedia als derde bron in `wedstrijd_bronnen.json`, met beoordeelde verschillen (4.306
  toeschouwers, RKC-wissels 71'/87', kopieerfout bij de doelman van RKC). Selectie 2026-27 is compleet
  (alle 26 spelers met een officieel duel staan erin, geen nieuwe spelers). `week.json` →
  `achterstand` is leeg; `check.py` 0 fouten, `node test.js` zonder fouten. Het punt "A – achterstand"
  bij C is hiermee afgehandeld.
- **"Intertoto" 1987 en 1988 was een nacompetitie** (12-12-2026, opdracht Dave). De 12 duels van juni 1987 en
  mei 1988 (alleen Nederlandse tegenstanders) stonden als `E` (Europees), omdat het clubarchief ze "Nacompetitie
  Europees voetbal" noemt. Wikipedia, RSSSF en de kranten: dit was de nacompetitie om één plaats in de UEFA Cup,
  geen Intertoto. Nu type `P` via `match_fix.json`, met `note`; `nacompetitie.json` heeft beide groepen (stand
  klopt met de kranten). Europese duels zijn er nu alleen nog in 1961 en 1978, zoals de telregels zeggen. Per duel
  bronnen in `wedstrijd_bronnen.json`: Limburgsch Dagblad, Algemeen Dagblad, De Telegraaf, Het Parool/ANP,
  Nieuwsblad van het Noorden (Delpher), Transfermarkt, RSSSF, Wikipedia. Uitslagen, ruststanden en
  scheidsrechters kloppen overal; stadion bij de 6 uitduels in `stadions.json` (5 nieuwe stadions).
  - **1986-87** (Roda JC, FC Utrecht, FC Twente; VVV 4e): toeschouwers VVV–Twente 10.000 → 9.800, Twente–VVV
    16.600 → 15.000; doelpunt Lammers bij Roda–VVV in de opstelling gezet. RSSSF geeft VVV 3 punten; het zijn er 4
    (kranten, Wikipedia). Selectie compleet (17 spelers, allemaal al in de selectie).
  - **1987-88** (Willem II, FC Twente, FC Groningen; VVV 4e): VVV–Willem II gecorrigeerd: Lammers (niet
    Libregts) ging er in de rust uit voor Berghuis, François in de 80e voor Valckx (LD + AD). Wissels Nijssen 24'
    (VVV–Groningen) en Burhenne 78' (VVV–Twente), 2-1 van Keur 44', strafschop Van Straalen (Willem II–VVV).
    Toeschouwers Twente–VVV 7.000, Willem II–VVV 5.000, Groningen–VVV 3.702 (Nieuwsblad van het Noorden: exact
    aantal, "diepterecord"; AD en Transfermarkt 3.500). Selectie compleet (16 spelers).
  - Nog open: wissel Coort–De Krijger bij Twente–VVV 28-6-1987 (LD 55', AD 58', clubarchief 62'); staat in
    CONTROLE. `check.py` 0 fouten, `node test.js` zonder fouten.
- **Nieuw veld `clubkleuren`** (11-12-2026, opdracht Dave): tenuekleur per periode, los van de clubnaam
  (bron `pipeline/clubkleuren.json`, in `data.json` met gegenereerde `seizoenen`; `DATAMODEL.md` bijgewerkt).
  Eerste periode: rood-wit **1967-68 t/m 1981-82**. De splitsing van FC VVV in `clubnamen.json` is
  teruggedraaid (weer één regel 1966-1985), dus de dubbele "Naam wordt FC VVV" in de tijdlijn is weg.
  `clubnamen[].kleuren` is verouderd en blijft staan tot D is omgezet. Nog open: kleur 1966-67, 1982-83 t/m
  1984-85, blauw-wit (1954-55) en de geel-zwarte periodes. `check.py` 0 fouten.
- **VVV-logo 1982-83 t/m 1985-86** (10-12-2026, in opdracht van Dave; terrein van E): aangeleverd SVG als
  `site/logos/vvv-venlo-1982-1986.svg`, beeld `b1486` (soort `logo`, rol `clublogo`, `van` 1982-1983, `tot`
  1985-1986). `build_beelden.py` en `build_stats.py` gedraaid: `logo_per_seizoen` geeft deze vier seizoenen
  het nieuwe logo, de overige het standaardlogo. `check.py` 0 fouten.

- Seizoen 1922-23 via de Sportkroniek en Delpher (10-12-2026, avond):
  - alle 18 competitieduels 2e klasse Zuid B (VVV kampioen, 13-3-2, 44-18: klopt met de
    eindstand), met scheidsrechter uit de uitslagenlijsten van de Sportkroniek (bij 3 duels alleen
    de aangewezen scheidsrechter, in de notitie). Bronnen: Sportkroniek (Delpher-tijdschriften,
    leesbaar via de resolver per artikel), Nieuwe Venlosche Courant en Limburger Koerier;
  - De Valk–VVV 17-12-1922 gecorrigeerd: scheidsrechter W. v.d. Hoek (J. Konings was aangewezen),
    0-2 door Klarenbeek;
  - TAC–VVV (15-4-1923, 1-6, titelduel) was een overgespeeld duel; het eerste duel in Tegelen werd
    bij 2-0 voor VVV gestaakt (datum nog onbekend; staat in de notitie);
  - nieuwe spelers: Delsing, Paes, Spreeuwenberg, Klarenbeek, Vallen, Ramaekers, Mansvelders.

- **Kaarten en doelpunten bij spelers met dezelfde achternaam (14-12-2026, melding Dave):** bij MVV – VVV (13-10-2024)
  stonden geel en rood bij Roel én Simon Janssen; beide kaarten waren van Roel (Transfermarkt, voetbal.com). Oorzaak:
  `build_data.py` zette de kaarten/doelpunten van Transfermarkt/voetbal.com op achternaam in de opstelling. Nu
  eerst op de volledige naam. Daardoor kloppen ook 23 andere duels, waar een Janssen of Van Crooij de kaart van een
  ploeggenoot kreeg (o.a. 2023-24 en 2024-25, 2016-17, 2006-03-31); bij Go Ahead Eagles – VVV (17-12-1977) staat
  het doelpunt nu bij Huib in plaats van Henk Janssen (voetbal.com).
  Dezelfde achternaam-fout zat ook bij het koppelen van doelpuntenmakers aan de opstelling en bij de kaartminuten:
  `build_data.py` gebruikt nu overal `zoek_exact_eerst()` (volledige naam eerst). Nog eens 21 duels kregen daardoor de
  juiste doelpuntenmaker: Wiel (niet Jan) Teeuwen 1962, Frans (niet Ed) Derix 1968-69, Hay (niet Joop) Hendrickx 1972,
  Vito (niet Delano) van Crooij 2016-20 en Simon (niet Roel) Janssen 2023 en 2024.
- **Profseizoenen 1955-56 t/m 1964-65: volledigheidscontrole (14-12-2026, opdracht Dave).** Alle officiële duels
  zijn compleet: de competitiedelen kloppen met de stand van elk seizoen (34 of 30 duels), de beker- en
  Intertoto-duels (1956-57 t/m 1965-66) met voetbalarchieven.nl en RSSSF (in 1955-56 en 1959-60 was er geen
  beker). Voor de oefenduels zijn de Delpher-kranten doorzocht (Dagblad voor Noord-Limburg tot dec 1960, daarna De
  nieuwe Limburger/Limburgsch dagblad, plus landelijke kranten). Nieuw in `pipeline/oefen_kranten.json`
  (toegepast in `build_data.py`; geen nieuw veld in `data.json`, `DATAMODEL.md` bij `bronnenlijst` aangevuld):
  - **1955-56:** Duisburger SpV – VVV 4-3 (10-5-1956, rust 2-0, 2.000 toeschouwers; 5 kranten).
  - **1956-57:** Vitesse – VVV 4-0 (26-8-1956, rust 2-0, ca. 10.000; 2 kranten + aankondiging); het
    **afgebroken competitieduel VVV – SC Enschede op 18-11-1956** (mist, gestaakt bij 1-3, 15.000 toeschouwers,
    scheidsrechter Bronkhorst; 4 kranten) als type `X` (telt niet mee; het herspeelde duel van 26-12 staat al
    als competitie); Marburg – VVV 1-1 (12-5-1957; 5 kranten).
  - **1960-61:** VfB Wissen – VVV 3-2 (30-7-1960) en Sportfreunde Siegen – VVV 7-3 (31-7-1960); beide uit het ANP-bericht
    in drie kranten + aankondiging van de tocht.
  - **1962-63:** FC Bad Neuenahr – VVV 4-1 (4-8-1962, rust 1-1) en Rot-Weiss Essen – VVV 8-4 (12-8-1962, rust 4-1).
  - **Datums/plaatsen rechtgezet** (clubarchief-datum afwijkend; krant is leidend, met `beoordeling` bij de bron):
    Helmondia (30-6 → **29-6-1957**, in Venray, ca. 3.000), SV Blerick (14-8 → **9-8-1958**, in Blerick), combinatie
    Venray–Wittenhorst (18-3 → **17-3-1959**, ruststand 1-3, ca. 1.000); Feyenoord 15-8-1957 werd in Nijmegen
    (Goffert) gespeeld, datum klopt.
  - 1957-58, 1958-59, 1959-60, 1961-62, 1963-64, 1964-65: geen ontbrekende duels gevonden. Selecties van deze
    seizoenen zijn niet gewijzigd: de nieuwe duels hebben geen opstelling, dus geen nieuwe spelers.

- **Aanvangstijden seizoen 2026-27** (14-12-2026, opdracht Dave). Nieuw bronbestand `pipeline/aftraptijden.json`
  (sleutel `datum|tegenstander`, per tijd minstens twee bronnen), toegepast in `build_data.py` op `matches` én
  `fixtures` (veld `t`, bestond al); de bronnen komen in `bronnenlijst` met het veld `aftrap` (`DATAMODEL.md` bijgewerkt).
  Een tijd die al in de data staat (match_fix, fx_override, beheerscherm) wint; een verschil wordt bij de bouw gemeld,
  een niet gevonden sleutel (bijv. verplaatst duel) ook, zonder dat de bouw stopt.
  - **Oefenduels** (7): Gladbach U23 12:00, Bochum U23 16:00, De Treffers 12:00 (eerst 15:00 gepland), OH Leuven U23
    13:00, Viktoria Köln 14:00, Fortuna Köln 19:00, KAS Eupen 18:00. Bronnen: Wikipedia + FR12 matchcenter / Sports Mole /
    KAS Eupen.
  - **Competitie en beker** (20): alle duels t/m Almere City (11-12); Wikipedia + KNVB definitief competitieprogramma,
    beker (28-10, 20:00) Wikipedia + Pouletips + Sport-Flash, RKC inhaalduel (8-12, 18:45) Wikipedia + Futbol24.
    Vitesse–VVV (4-12) staat op de geplande 20:00; de ca. 45 minuten vertraging staat al in de notitie.
  - **Programma** (19 duels vanaf 19-12): Wikipedia + vvv-venlo.nl/wedstrijden + KNVB-programma, alle drie gelijk.
    Afwijkend van vrijdag 20:00: Jong FC Utrecht za 19-12 16:30, MVV za 17-4 16:30, Helmond Sport za 1-5 16:30,
    Jong AZ ma 15-3 20:00. `week.json` → `volgende_wedstrijd` heeft nu `t`.
  - `check.py` 0 fouten; stats ongewijzigd.

- **CONTROLE-lijst, ronde 15-12-2026 (opdracht Dave).** Alles via de Delpher-API; bronnen per duel in
  `wedstrijd_bronnen.json`, correcties in `match_fix.json`.
  - **Uitslagen alleen uit het clubarchief:** 220 oefenduels 1955-1995 bevestigd met krantenuitslagen (167 automatisch
    gevonden met VVV, tegenstander en de juiste stand in hetzelfde zinsdeel, 53 met de hand nagelezen). 777 → 557.
  - **Uitslagverschillen met Wikipedia/RSSSF:** alle 16 officiële duels beoordeeld. In elk geval geven twee kranten
    (of Transfermarkt + RSSSF) de uitslag van de site; Wikipedia (meestal de kruistabel) wijkt af.
  - **Doelpuntenmakers aangepast** (meerderheid van de kranten tegen Transfermarkt/voetbalarchieven): Xerxes – VVV
    12-12-1954 2-2 van Middeldorp (was Van Bommel); VVV – SC Amersfoort 26-8-1981 0-1 van Piet Struik (was Visee) en
    6.500 toeschouwers (was 5.500); VVV – FC Amsterdam 26-9-1981 Hartman Kok en Roosblad (was twee keer Royé) en
    3.700 toeschouwers (was 4.100); RKC – VVV 6-11-2015 0-1 is een eigen doelpunt van Maikel Verkoelen (Transfermarkt +
    Wikipedia; clubarchief: Opoku). Bevestigd en beoordeeld: Tubantia 1966, Haarlem 1966, Hermes DVS 1969, Fortuna
    1981 en acht duels 2012-2023 (Transfermarkt + voetbal.com of clubarchief); bij vier duels was Wikipedia alleen
    onvolledig (Elinkwijk 1964, Veendam 1966, Tubantia 1967, AZ 1995).
  - **RCH – VVV 1968 (beslissingswedstrijden):** gespeeld op het HVC-terrein in Amersfoort (23-6) en het
    Vitesseterrein in Arnhem (26-6), in de notitie. 26-6: 2.500 toeschouwers (Limburgsch Dagblad, De Volkskrant, De Tijd;
    was 2.000). Geen volledige opstelling in de kranten; de aangekondigde opstelling van 26-6 staat in de notitie.
  - **Intertoto 1978:** opstellingen VVV – Foggia (13-5) en VVV – Olympique Lyon (23-5) uit het Limburgsch Dagblad
    (één bron; Harrie Wolter staat er als "Wolters"). VVV – Ferencváros/Vasas (6-5): scoreverloop, ruststand 1-1 en
    2.500 toeschouwers (Limburgsch Dagblad + Het Vrije Volk; was 1.700); interim-trainer Jan Reker bevestigd. Bij alle
    zes duels staan nu krantenbronnen voor de uitslag (er was er maar één: Transfermarkt).
  - **Posities:** 36 spelers in `pos_fix.txt` (70 → 34), uit krantenverslagen ("doelman Van Tankeren", "rechtsbinnen
    Blum"), de selectielijsten in de Wikipedia-seizoensartikelen en worldfootball.net/Wikipedia, steeds naast de plek in
    de opstellingen gelegd.
  - `check.py` 0 fouten, `node test.js` zonder fouten.
- **Regel toeschouwers en doelpuntminuten** (besluit Dave 15-12-2026, in `AFSPRAKEN.md`): `build_data.py` beoordeelt
  een bron automatisch als al haar verschillen toeschouwers ("4.700 toeschouwers (site: 5.000)") of doelpuntminuten
  ("doelpunt X in minuut 43 (site: 25)") zijn en geen tweede bron hetzelfde gegeven anders geeft. 163 bronnen
  beoordeeld; CONTROLE 220 → 55. Twee kranten tegen de site: VVV – Rohda Raalte 9-10-1982 is nu 1.400 toeschouwers
  en 4-0 in de 83e minuut (Algemeen Dagblad + Leeuwarder Courant; was 1.600 en 84e).

**Openstaand**
  - **2026-27, aanvangstijden:** VVV – Fortuna Sittard (22-9, besloten, Horst) heeft geen tijd: geen enkele bron noemt
    er een. Wijzigt de KNVB later een tijd in het programma, dan `aftraptijden.json` bijwerken (of `fx_override.txt`).
  - **2026-27, ontbrekend oefenduel:** Wikipedia noemt VVV – MVV Maastricht 2-0 op ma 23-11-2026 (besloten, Sportpark
    't Ven, Kelpen-Oler); staat nog niet in de data. Tweede bron zoeken.
  - **2026-27, thuis/uit:** Viktoria Köln – VVV (21-7, 5-3) staat als uitduel; FR12 noemt VVV als thuisploeg, VI en
    oddslot Viktoria Köln. Data niet gewijzigd.
  - 1922-23, promotiecompetitie en oefenduels ingevoerd (10-12-2026): RFC Roermond–VVV 2-1
    (29-4), Alliance–VVV 0-3 (21-5, ongeldig verklaard omdat Mansfelders toen geschorst was; VVV
    kwam niet op bij de overspeling op 17-6 en Alliance promoveerde; staat als type X, niet
    meegeteld), VVV–Alliance 1-2 (27-5, protest VVV zonder resultaat), VVV–RFC Roermond 1-0 (3-6,
    op het veld 1-1, protest VVV toegewezen; het eerste duel van 13-5 werd in de rust gestaakt).
    Oefenduels: Roermondia 3-2 (26-12-1922), ONS 6-1 (28-1), VOS 2-2 (18-3), Eindhoven 1-4 (10-5).
    "VVV–Alcides 2-2" in de Sportkroniek was VVV Groningen. De stand in de Nieuwe Tilburgsche
    Courant van 22-5 heeft de regels van VVV en Roermondia verwisseld (geen ontbrekend duel).
    De reglementaire nederlaag van 17-6 is niet als duel opgenomen (niet gespeeld), alleen in de
    notitie. Gemeld aan A/C: type X bij een amateurduel (ongeldig verklaarde promotiewedstrijd).
  - promotiecompetitie 1923 staat nu ook in `pipeline/nacompetitie.json` (seizoen 1922-1923,
    5 gespeelde uitslagen), zodat `data.json` → `nacompetitie` de stand geeft: Alliance 6, VVV 2,
    Roermondia 2. Het ongeldig verklaarde duel en de reglementaire nederlaag staan in de notitie.
    Voor C: `DATAMODEL.md` noemt bij `nacompetitie` nog "11 seizoenen"; het zijn er nu 12 (eerste
    uit de amateurtijd). Voor D: controleren of de nacompetitie-weergave een amateurseizoen toont.
  - 1922-23, twee spelers Delsing? De verslagen noemen een doelman Delsing en een aanvaller Delsing
    die scoort. In `spelers` staat alleen de doelpuntenmaker als "Delsing". Graag voornamen.
  - 1922-23: opstellingen ontbreken nog bij alle duels; alleen genoemde doelpuntenmakers staan erin.
- Punten uit `docs/CONTROLE.md` (stand 15-12-2026, na de ronde hieronder):
  - **557 oefenduels** (55 seizoenen) met een uitslag die alleen uit het clubarchief komt (was 777). Ruim 350
    daarvan gaf Delpher geen treffer (vooral amateurtegenstanders en alles na 1995, waar Delpher bijna geen kranten
    meer heeft). Voor 1996-2025 is een andere bron nodig (clubsite, voetbal.com, Transfermarkt).
  - **55 bronnen die afwijken van de site** (was 241). Toeschouwers en doelpuntminuten die in één bron afwijken,
    worden nu automatisch beoordeeld (zie *Af*). Wat overblijft zijn bronnen met ook een ander soort verschil
    (scheidsrechter, basisspeler, doelpuntenmaker) of met een eigen tekst. VVV – Heracles 27-1-2008 (5.860
    toeschouwers bij voetbal.com en Wikipedia, site 6.000) blijft open: dat punt staat al in `ONDERZOEK.md`.
  - 27 scoreverlopen van voetbalarchieven.nl die afwijken van de opstelling;
  - 25 duels waarvan de doelpunten in de opstelling niet kloppen met de uitslag;
  - **6 officiële duels zonder opstelling** (was 8): RCH 23-6 en 26-6-1968 en de Intertoto-duels van 6-5, 16-5,
    20-5 en 28-5-1978. Delpher heeft geen volledige opstelling (zie *Af*).
  - **34 spelers zonder positie** (was 70), onder wie Henk Speijcken, Kees Jansen, Hans Mulder, Gerrit Schencke,
    Hay Nijholt, Dieter Janssen, Mat van Tienen, Peter Thonen, Rini van den Bergh, Piet Vossen, Karel Faasen
    (staat 3× op plek 1 in de opstelling, dus vermoedelijk doelman, maar geen bron gevonden) en Boban Lazic.
    Delpher-zoekacties op achternaam geven bij veelvoorkomende namen te veel ruis.
- **Gevonden afwijkingen in oefenduels (krant ≠ clubarchief), nog niet aangepast** (één krant, tweede bron nodig):
  - Rot-Weiss Essen 12-3-1958: Algemeen Dagblad 3-1 (site 3-0);
  - Borussia Mönchengladbach – VVV 25-7-1964: De Telegraaf 3-0 (site 5-0);
  - VVV – Reuver 26-7-1972: De Waarheid 1-0 (site 4-0);
  - De Treffers – VVV 9-8-1978: NRC Handelsblad 0-1, dus VVV won (site 1-0 voor De Treffers);
  - Sint-Truiden – VVV 31-10-1978: Limburgsch Dagblad schrijft dat VVV met 2-0 won (site: Sint-Truiden won 2-0);
  - Wilhelmina '08 – VVV 1-8-1990: Algemeen Dagblad 0-4 (site 0-5).
  - Thuis/uit anders dan op de site (uitslag klopt; staat als verschil in de bronnenlijst): Alkmaar '54 15-6-1958,
    PSV 8-2-1987, Slavia Sofia 31-7-1988, Berchem Sport 28-10-1989, Fortuna Sittard 25-7-1992 (Limburg Cup).
- **Nog open bij de nagekeken verschillen:**
  - VVV – PEC Zwolle 13-10-1968, 4-3: Carelsz (De Volkskrant, Het Parool, Limburgsch Dagblad, Wikipedia) of Van der
    Horst (Algemeen Dagblad, De nieuwe Limburger, De Tijd; site)? Kranten 3-3 verdeeld; site niet gewijzigd.
  - Seizoen 1954-55: verschillen in de basisploeg met Wikipedia (Klaassens/Sijbers/Schencke bij DFC 13-3 en De
    Volewijckers 11-4-1955, Heger sr./Lamberts bij Ajax 6-3-1955). De kranten noemen Klaassens én Sijbers bij DFC en
    Lamberts bij Ajax; een volledige opstelling heb ik niet gevonden. Scheidsrechter De Graafschap – VVV 12-6-1955:
    "Kiewiet uit Winschoten" (Deventer Dagblad, Zutphens Dagblad, Wikipedia) tegen "Keeweek" (Dagblad voor
    Noord-Limburg, site); niet gewijzigd omdat de andere verschillen bij die bron nog open zijn.
  - FC Den Bosch – VVV 1983: Het Parool van **zaterdag 4-6-1983** heeft het verslag al; de speeldatum was mogelijk
    vrijdag 3-6. Nakijken.
  - Wikipedia-oefenduels zonder derde bron: Maccabi Tel Aviv 19-7-2008 en Fortuna Sittard 14-7-2012 (thuis/uit),
    KSV Horn 23-7-2016 (1-20 of 1-21).
  - AZ – VVV 17-6-1995: de site schrijft "Bernard Ayree"; juist is Aryee.
- Ontbrekende gegevens: toeschouwers (52 duels), scheidsrechter (80), compleet scoreverloop (37)
  en ruststand (291).
- Geen enkel seizoen staat nog op "gecontroleerd" (`docs/SEIZOENSTATUS.md`). Werk de seizoenen af
  met de meeste winst eerst.
- Verschillen met Wikipedia per seizoen nalopen; periodetitels per seizoen.
- Open vragen uit `docs/ONDERZOEK.md`:
  - de naam Ton van den Hurk/van der Hurk;
  - de wissel Heger–Driessen bij Ajax–VVV op 28-11-1954;
  - de toeschouwers bij Excelsior–VVV (26-9-2007) en VVV–Heracles (27-1-2008);
  - de spellingen uit de seizoensgids 1977-78.
- Persoonlijke naam uit de bronvermelding halen: `data.json` bevat "Dave (beheerder)" en
  "beelden bekeken door Dave". Vervangen door een schone bron (krant + datum, of "beheerscherm").
- 9 nieuwe wedstrijdwijzigingen en 1 nieuwe persoon in de wachtrij `pipeline/beheer/wijzigingen.json`
  verwerken.
- Voetbalarchieven.nl is nu een volwaardige bron (besluit 10-12-2026). Ook de gegevens van deze
  bron die nu niet gebruikt worden, mogen als bronvermelding in `bronnenlijst` worden opgenomen.
- Jubilea, mijlpalen, weetjes, reeksen en minuten verhuizen van `site/index.html` naar de pipeline
  (verzoek 1).

- **Profseizoenen 1955-65, nog uit te zoeken:**
  - Patro Eisden – VVV 2-0 (oefenduel in België, 24-8-1960, rust 1-0): staat alleen in het Dagblad voor
    Noord-Limburg van 25-8-1960; nog niet ingevoerd (tweede bron ontbreekt).
  - VVV – Schaag/Grenzland-Auswahl (14-8-1955): alleen aangekondigd (Sp. VVV '03), uitslag niet gevonden.
  - Vitesse – VVV (cup, 3e ronde 1961-62): voetbalarchieven.nl zegt 28-4-1962, onze data 29-4-1962 (zelfde
    uitslag 1-2); derde bron nodig. Ronde-aanduidingen verschillen ook (Roda Sport 29-4-1961 "1e ronde" bij ons,
    "2e ronde" bij voetbalarchieven.nl).
  - Helmondia 29-6-1957: het krantenverslag breekt af bij 0-4; de eindstand 1-4 staat alleen in het clubarchief.
  - De ANP-berichten (Wissen/Siegen, Marburg, Duisburg) zijn geen onafhankelijke verslagen; de aankondigingen
    in het Dagblad voor Noord-Limburg zijn de tweede bron voor het bestaan van het duel.
  - Doelpunten met minuut, opstellingen en scheidsrechters ontbreken bij vrijwel alle oefenduels 1955-65:
    de kranten hebben ze alleen bij Vitesse 1956, Enschede 1956 en Venray 1959 (staan in de `note`).
  - Voorbereiding 1957-58 t/m 1964-65 is met woordzoekacties gescand (trefwoorden als oefenwedstrijd/
    vriendschappelijk), niet maand voor maand gelezen; volledige zekerheid voor oefenduels is er dus niet.

**Klaar voor andere chat**
- **D – afgebroken duel type `X`:** VVV – SC Enschede van 18-11-1956 (`c: "X"`, 1-3 bij staking, 15.000 toeschouwers)
  staat nu in `data.json` en moet als "niet meegeteld" getoond worden (zoals `TYPENAME`). Graag controleren dat
  het niet in seizoenstotalen of recordlijsten opduikt. Oefenduels met `plaats` (Venray, Nijmegen, Blerick)
  hebben `h` 1 of 0 zoals het clubarchief, ook als het duel op neutraal terrein werd gespeeld; de plaats staat
  in `plaats` en in de `note`.
- **C – `bronnenlijst`:** oefenduels met `src.b = "delpher"` (nieuw, alleen `pipeline/oefen_kranten.json`) krijgen geen
  clubarchief-bron; de afleiding staat in `build_data.py` bij de bronnenlijst.
- **C – `node test.js`:** in een verse clone ontbreekt jsdom; `cd pipeline && npm i` is nodig vóór de test.
- **C – `base_v1.xlsx`:** `build.py` schrijft het bestand elke keer opnieuw (alleen metadata verandert); dat vervuilt
  de diff. Overweeg het bestand niet meer te laten wegschrijven als de inhoud gelijk is.
- **C – nacompetitie 1987 en 1988 (12-12-2026):** `DATAMODEL.md` → `nacompetitie` noemt de seizoenen; 1986-87 en
  1987-88 (UEFA-nacompetitie, geen promotie) horen erbij. In `build_data.py` staat nog
  `'Nacompetitie Europees voetbal': 'E'` (overschreven door `match_fix.json`, kan `'P'` worden) en in `build.py`
  (regel 62 en 209) de tekst "Intertoto 1986-88". De tegenstanders hebben nog geen `thuisstadions`; de 6 uitduels
  staan daarom per wedstrijd onder `stadions.json` → `wedstrijden` (de uitleg noemt dat blok alleen voor afwijkende
  speelplaatsen).
- **D – nacompetitie:** 1986-87 en 1987-88 hebben nu een `nacompetitie` om de UEFA Cup (niet om promotie). Graag
  controleren of de weergave dat goed toont (naam en opzet staan in de data).
- **D – kleur per seizoen uit `clubkleuren`:** laat `kleurS` in `site/claude/assets/app.js` de kleur halen uit
  `data.json` → `clubkleuren` in plaats van `clubnamen[].kleuren`, met dezelfde vorm:
  `const kleurS=sn=>{const c=(D.clubkleuren||[]).find(x=>(x.seizoenen||[]).includes(sn));return c?c.tekst:''};`
  Rood-wit geldt dan alleen voor 1967-68 t/m 1981-82; een seizoen zonder periode heeft geen vastgelegde
  kleur (standaard geel-zwart). Pas ook het commentaar op regel 283 aan. De naamtabel is weer één rij FC VVV.
- **C – na D:** `clubnamen[].kleuren` weghalen (verdwijnend veld, dus `fmt` verhogen volgens de regels).
- **E – logo's:** het VVV-logo voor 1982-83 t/m 1985-86 staat er nu (`b1486`, zie *Af*). Bij punt 1 van je
  logo-werklijst ontbreken dus nog de andere periodes; het bestaande logo `b0079` heeft nog geen periode.
- **C – Wikipedia-kopie verouderd:** in `pipeline/wikipedia/VVV-Venlo in het seizoen 2026_27.txt` staat
  VVV–RKC (8-12-2026) nog als "Nog te spelen", zonder uitslag. `scripts/wikipedia_ophalen.py` slaat
  bestaande bestanden over (`if os.path.exists(pad): continue`), dus `wikipedia.yml` ververst het
  lopende seizoen nooit. Voorstel: het lopende seizoen altijd opnieuw ophalen (of een optie
  `--opnieuw`). Tot dan staat Wikipedia bij dit duel handmatig in `wedstrijd_bronnen.json` onder
  dezelfde naam, zodat het samenvalt met de automatische vergelijking zodra de kopie ververst is.

## B – Data-amateur

**Af**
- Amateurduels in `pipeline/amateur/wedstrijden.json`, aangevuld met voetbalarchieven.nl
  (eindstanden 1911-12 t/m 1953-54). De 9 KNVB-duels van najaar 1954 als amateurduel.

- Blok Gijs Nass 1937-38 en 1938-39 (15-12-2026), bron Nieuwe Venlosche Courant (NVC) via Delpher:
  - **PR #3 (1938-39) gecontroleerd en gemerged.** Geen botsing met eerdere wijzigingen (main had `amateur/` sinds de basis van
    de PR niet aangeraakt). Nagekeken tegen de OCR: Nass 17 officiële duels, 16 doelpunten (5 tegen Hero 18-9-1938) klopt.
    Drie correcties na de merge: **WSC–VVV 22-1-1939** "Sef Heger" → **S. Heger** (de NVC schrijft "S. Heger" en in het verslag
    "de oude Heger", invaller-kanthalf; dat is "Mondje", niet de jonge Sef); **Helmondia–VVV 29-1-1939** "Heger" viel in voor
    Schreurs (De Zuid-Willemsvaart) → in `genoemd`; **RFC Roermond 30-4-1939** de losse "Heger" uit `genoemd` gehaald (de enige
    Heger in het verslag is Sef Heger, al in `spelers`). Bij 6 duels uit de PR en bij Willem I 7-5-1939 staat
    nu `ruststand` in `velden` van de NVC (nagekeken in de OCR); bij WSC–VVV 22-1-1939 volgt de ruststand alleen uit het scoreverloop.
  - **Correctie beker 30-4-1939:** VVV–RFC Roermond 1-2 is een **thuisduel** aan De Kraal (NVC 1-5-1939), `h: 1`, `plaats` Venlo,
    stadion in `stadions.json`. Scoreverloop toegevoegd (0-1 52', 1-1 Tusveld 82', 1-2 83', minuten bij benadering). voetbalarchieven.nl
    zet het duel als uitduel; dat staat in de notitie. Status `bevestigd` (voetbalarchieven.nl + NVC).
  - **Nass in 1937-38:** VVV–PSV 15-8-1937: opstelling aangevuld uit het verslag (NVC 16-8: Simons, Everaerts, Jan Hofstede) en
    `invallers` Gijs Nass voor Jan Hofstede (46'); scoreverloop met PSV-gelijkmaker. VVV–Eindhoven 28-11-1937: Gijs Nass en Van Oyen
    (vervangers van Jan Heger en Schreurs), plus Niessen, Van der Horst, Jans, Sef Heger (maker van de 1-1); 3-2 viel in de 85e
    minuut. VVV–Rheden 27-3-1938: Nass in de basis, `invallers` Sef Heger voor Gijs Nass (47', bij benadering); makers 2-2 Holthuysen
    en 3-2 Jans (strafschop). Picus–VVV 5-12-1937: Nass **niet** in de opstelling; beide lezingen in de notitie (Eindhovensch Dagblad:
    "Nas" verving J. Heger; NVC: Jan Hofstede), ED als bron toegevoegd. Uit hetzelfde NVC-verslag ook Van Oyen (invaller-linkshalf voor
    Schreurs) in `spelers`. VVV–UVV 25-4-1937: Nass niet in de opstelling; de albumfoto, de aangekondigde opstelling (NVC 24-4, als
    bron toegevoegd) en het verslag staan in de notitie.
  - **Zes nieuwe duels:** VVV–Sittard 21-8-1938 (oefenduel De Kraal, alleen aangekondigde opstelling, "Heger" in `genoemd`; status
    `uitslag ontbreekt`); Sittard–VVV 3-0 11-9-1938 (LVB-wisselschild, `soort: "toernooi"`, alleen de uitslag); **MGS-toernooi**
    (tweede lustrum MGS): VVV–Willem I 6-0 7-5-1939 (eerste ronde, op het MGS-terrein aan de Casinoweg, scheidsrechter Polak, volledige
    opstelling, scoreverloop Nass, Bouten 2, Jans, Holthuysen, Tusveld) en de finale VVV–Helmondia 2-1 29-5-1939 (Pinkstermaandag, aan
    De Kraal, rust 0-0, beide VVV-doelpunten van Nass, `prijs: "MGS-toernooi"`, staat in de erelijst); VVV–Longa 4-6 20-5-1939
    (zaterdag 18 uur, De Kraal, aangekondigde opstelling); combinatie VOS/Tegelen–VVV 22-7-1939 (Oude Wielerbaan, aangekondigde
    opstelling, `uitslag ontbreekt`). Het duel van 22-7-1939 staat bij **seizoen 1939-1940** (juli = voorbereiding, zoals Theole
    4-7-1937) en als **uitduel**, omdat de krant de combinatie voorop zet en op het VOS-terrein speelde.
  - `stadions.json`: nieuw terrein `terrein-mgs-casinoweg`; `wedstrijden` 1939-04-30 en 1939-05-29 (De Kraal) en 1939-05-07 (MGS-terrein).
  - Nieuwe personen (door de bouw in `personen_ids.tsv`): **Huskens** (ook "Huskes") en **Gaal**. Gaal is niet gekoppeld aan Hay Gaal
    (geb. 1947). Hofstede is Jan Hofstede, Idink de bestaande Idink.
  - Gijs Nass nu: amateur 24 officiële duels (17 in 1938-39), 17 doelpunten; debuut VVV–Hero 18-9-1938, eerste wedstrijd 27-6-1937.
    Lokaal gebouwd: `check.py` 0 fouten; per speler `totaal` = `betaald` + `amateur` (762 spelers, geen afwijkingen); `node test.js`
    zonder fouten; `test_claude.js` 257/260 (twee vaste verwachtingen van D, zie *Klaar voor andere chat*; de trainertest faalde al).

- Blok VVV – Southall, 10-6-1946 (14-12-2026):
  - **Klaargezet, nog niet op de site.** Het duel staat in `amateur/wedstrijden.json` met status `uitslag ontbreekt`
    (oefenduel `V`, thuis, Pinkstermaandag, stadion De Kraal, `een_bron: true`). Bron: Gemeentearchief Venlo,
    fotoarchief Dagblad voor Noord-Limburg (5 foto's: opkomst VVV, beide elftallen, aftrap door burgemeester Berger,
    spelmoment, afscheid van Jan Idink); in de notitie. `build_data.py` laat het duel nog weg; `check.py` 0 fouten,
    gegenereerde bestanden onveranderd.
  - **Delpher geeft niets:** de Venlose krant van 1946 staat er niet in, en ook Limburgsch Dagblad, Gazet van Limburg,
    Eindhovensch Dagblad en de landelijke bladen (8–14 juni 1946) noemen Southall of VVV – Southall niet (ook niet met
    OCR-varianten). Engelse bronnen over de tournee van Southall ook niet gevonden.
  - **Nodig van Dave:** het knipsel (Noord-Limburgs Dagblad of Venlosche Courant van 11-6-1946) of de gegevens uit
    "75 jaar V.V.V. '03" / "Van Gijs tot Mikan": uitslag, ruststand, opstelling, doelpuntenmakers, eventueel
    toeschouwers en scheidsrechter. Daarna gaat de status naar `één bron`.
  - Jan Idink staat niet in de opstelling: de foto noemt alleen zijn afscheid, niet dat hij meespeelde.
  - **Engelse bronnen (aanvulling 14-12-2026):** twee aankondigingen erbij als bron: Evening News (Londen) 10-5-1946
    (Southall uitgenodigd voor **twee** wedstrijden in Venlo met Pinksteren; tegenbezoek begin volgend seizoen) en
    Middlesex County Times 1-6-1946 (vertrek vrijdag, wedstrijd in Venlo op **zondag** 9-6, terug woensdag).
    **Open: de datum.** De foto's zijn gedateerd 10-6 (Pinkstermaandag), de aankondiging noemt zondag. Mogelijk speelde
    Southall op beide dagen; welke van de twee tegen VVV was (of beide), is nog niet vastgesteld. `d` blijft 1946-06-10 (foto's).
  - **Tegenbezoek VVV in Engeland:** volgens de Evening News van 11-9-1946 was "Southall's match with the Dutch team,
    Venlo" uitgesteld (Southall speelde toen tegen Dulwich Hamlet). Of en wanneer VVV later in 1946-47 alsnog bij Southall
    speelde, is onbekend. Zoektip: BNA op "Southall" + "Dutch"/"Venlo", seizoen 1946-47.
  - Zoektip voor het verslag: Middlesex County Times van za 15-6-1946 en Evening News van 10/11-6-1946 (BNA, gratis
    zoeken; zoek ook op "Southall" + "Holland"/"Dutch", want de OCR mist "Venlo" soms).

- Blok 1936-1938 (10-12-2026):
  - speelplaats (`plaats`) ingevuld bij 9 duels uit 1936-37, op basis van de krantenkoppen en
    verslagen (Venlo, Tilburg, Eindhoven, Breda, Valkenswaard);
  - bronvermelding van de 5 bekerduels uit 1938 opgeschoond: bestandsnamen en de naam van Dave
    verwijderd, alleen krant + datum;
  - gecontroleerd: per speler is `totaal` = `betaald` + `amateur` (geen afwijkingen), `check.py`
    geeft 0 fouten.
- Blok 1936-1938, seizoen 1937-38 via Delpher (10-12-2026, tweede ronde):
  - alle 18 competitieduels 2e klasse B ingevoerd (VVV 2e, 14-2-2, 66-25: klopt met de eindstand).
    Helmond–VVV (10-10-1937) staat als 3-3: op het veld 3-2, maar de protestcommissie kende op
    27-11-1937 een afgekeurd doelpunt van J. Heger alsnog toe;
  - 7 overige duels: oefenduels tegen PSV (15-8-1937), Longa (29-8), Eindhoven (28-11) en Rheden
    (27-3-1938), en het LVB-schild 1938 (4e ronde RFC Roermond 12-6, halve finale Staatsmijn Emma
    19-6, finale Willem I 26-6: VVV wint het schild);
  - per duel: speelplaats, ruststand, scheidsrechter en doelpuntenmakers waar bekend; opstellingen
    alleen met namen die het verslag met zekerheid noemt (volledig bij o.a. De Valk thuis en uit en
    Helmond thuis). Bronnen: Nieuwe Venlosche Courant en Limburger Koerier, aangevuld met
    Eindhovensch Dagblad, Limburgsch Dagblad en De Zuid-Willemsvaart (Delpher-sleutel per bron);
  - oefenduels en toernooien in de brondata (op verzoek van Dave): het label
    `competitie: "Vriendschappelijk"` is weg bij de 6 gewone oefenduels. LVB-wisselschild (4 duels)
    en Venlo-beker (1 duel) hebben `soort: "toernooi"` + `toernooi`; de finale van 26-6-1938 heeft
    `prijs: "LVB-wisselschild"`. Type blijft `V` (geen officiële duels, besluit in AFSPRAKEN).
    De build geeft deze velden voor amateurduels nog niet door: zie *Klaar voor andere chat*;
  - wissels ingevoerd met de nieuwe velden van chat C: Picus–VVV 5-12-1937 `invallers`
    (Jan Hofstede voor Jan Heger, ca. 60'), VVV–De Valk 21-11-1937 `uitgevallen` (Jan Heger, 85');
  - nieuwe spelers: Everaerts, Sef Heger, Pannemans, Nass. `check.py`: 0 fouten; per speler
    `totaal` = `betaald` + `amateur`.
- Blok 1910-1911 via Delpher (10-12-2026): seizoen stond nog leeg, nu 23 duels.
  - VVV speelde in de **1e klasse van de Limburgsche Voetbalbond** (6 clubs: Concordia en Patronaat
    (P.V.C.) uit Maastricht, HBS (Houdt Braef Stand) en de Militaire S.V. Wilhelmina uit Maastricht,
    GSC (Roermond) en VVV). Alle 10 competitieduels staan erin: 6-1-3, 30-20. Het duel Concordia–VVV
    van 12-2-1911 (10-3) liet de bond overspelen; het staat als type X (niet meegeteld). Het
    overgespeelde duel van 21-5-1911 (2-1) was de beslissende wedstrijd: Concordia kampioen, VVV
    vermoedelijk tweede (past bij "tweede achter Concordia" in `oprichting.json`);
  - 12 oefenduels: Quick 2 (Nijmegen), Union Düsseldorf (thuis en uit), een Nijmeegs elftal, Be
    Quick (Zutphen), VfB 1903 Kleve (uit en thuis), NEC, een Nijmeegse combinatie, Hildener FC 1908,
    Avenir (België) en VVA (Amsterdam);
  - per duel ruststand, scheidsrechter (uit de programma's van de bond in het Sportblad), speelplaats
    en scoreverloop waar bekend; opstellingen (onvolledig) bij 8 duels. Bronnen: Nieuwe Venlosche
    Courant, Limburger Koerier en Het Sportblad 1910 (Delpher-tijdschriften; de jaargang 1911 is in
    Delpher afgeschermd);
  - 19 nieuwe spelers (o.a. Leenen, Faessen, Fr. Paes, Tieleman, v. Dijck, Dielen, v.d. Water,
    Vullinghs, Buskes, M. van Gasselt, Chr. van Gasselt). `check.py`: 0 fouten; `node test.js` en
    `test_claude.js` zonder fouten; per speler `totaal` = `betaald` + `amateur`.
- Blok 1903-1905 via Delpher (10-12-2026): kranten (Venloosch Nieuwsblad, Venloosche Courant, Limburger
  Koerier, Brabantse bladen) en tijdschriften (Het Sportblad, Nederlandsche Sport, Sportkroniek) doorzocht.
  Nu 5 duels in 1905, het oudste blijft VVV–Vitesse (Maastricht) op 14-5-1905. Uit 1903 en 1904 is geen duel
  onder de naam VVV gevonden.
  - **nieuw:** Vitesse (Maastricht)–VVV 7-1 (11-6-1905, ruststand 3-1, scheidsrechter "v. A."), de return in
    Maastricht. De eindstand volgt uit het verloop in het verslag (Limburger Koerier 1905-06-15) en staat niet
    letterlijk in de krant; dat staat in de notitie. `een_bron: true`;
  - VVV–THOR 28-5-1905: de tegenstander was **THOR 2** (advertentie Venloosche Courant 1905-05-28: "het tweede
    elftal van T.H.O.R. en het eerste van V.V.V."), `o` aangepast naar "THOR 2 (Venlo)";
  - Wilhelmina–VVV 24-12-1905: `seizoen` ingevuld (1905-1906) en de bronvermelding opgeschoond
    (`bestanden` en `aangeleverd_door` weg);
  - Delpher-links (`url`) bij de bronnen van alle duels uit 1905;
  - speelplaatsen in `stadions.json` (`wedstrijden`): De Kraal bij 14-5, 28-5 en 20-8-1905 (met bron), en twee
    nieuwe terreinen: het terrein van Vitesse achter de Céramique (Maastricht) en het terrein aan de
    Mijnheerkens (Roermond). Bij `thuisstadions` → VVV-Venlo staat in `open` de oudste vondst (14-5-1905);
  - geen opstellingen: de verslagen uit 1905 noemen bij VVV geen spelersnamen. `check.py` 0 fouten,
    `node test.js` en `test_claude.js` zonder fouten.
- Blok 1913-1914 via Delpher (10-12-2026), opgevat als **seizoen 1913-14** (augustus 1913 t/m mei 1914). Kranten
  (Nieuwe Venlosche Courant, Limburger Koerier, Nieuwe Tilburgsche Courant, Bredasche Courant, Middelburgsche
  Courant, Provinciale Noordbrabantsche Courant, Algemeen Handelsblad, De Courant) en tijdschriften (Officieele
  Mededeelingen van de NVB 1913, met uitslag en scheidsrechter per duel) doorzocht. Nu 19 duels (was 11).
  - **Degradatiecompetitie 1914** (`c: "P"`, competitie "Degradatiecompetitie 1e klasse Zuid"): VVV (laatste van de
    1e klasse Zuid) tegen de kampioenen van de 2e klasse Zuid, Zeelandia en GSC, om twee plaatsen. VVV–Zeelandia 2-3
    (12-4), VVV–GSC 2-0 (19-4, 2× Paes), Zeelandia–VVV 2-2 (3-5; op het veld 3-2, protest VVV toegewezen),
    GSC–VVV 1-2 (10-5, Breuers en Dielen). Eindstand VVV 5 pt (8-6), Zeelandia 5 (11-10), GSC 2: VVV blijft in
    de 1e klasse. Ook in `pipeline/nacompetitie.json` (seizoen 1913-1914), zodat `data.json` → `nacompetitie` de
    stand geeft; de build controleert de vier VVV-uitslagen (klopt);
  - alle 10 competitieduels 1e klasse Zuid aangevuld (uitslagen van voetbalarchieven.nl kloppen alle tien):
    speelplaats, ruststand (9×), scheidsrechter (9×), scoreverloop waar bekend, opstelling volledig bij
    VVV–Velocitas (11-1-1914) en VVV–'t Zesde (1-3-1914), deels bij 6 andere; doelpuntenmakers Paes (2× bij
    Wilhelmina–VVV), Dielen, Vink. Status nu `bevestigd` (voetbalarchieven.nl + krant);
  - bekerduel Haarlem–VVV 11-0 aangevuld (ruststand 4-0, scheidsrechter W. Rauch Czn.);
  - nieuw, oefenduels/toernooi: Zilveren Beker NBLO aan De Kraal (24-8-1913, VVV–Alemannia Aachen 0-3,
    `soort: "toernooi"`), liefdadigheidswedstrijd VVV–Quick Nijmegen 0-8 (28-9-1913), VVV–MVV 0-1 (5-4-1914),
    VVV–Preussen Duisburg 1-3 (2e paasdag 13-4-1914);
  - gemiste strafschoppen (`mp`) bij VVV–'t Zesde en VVV–GSC (L. van Gasselt);
  - nieuwe spelers: H. Paes, L. van Gasselt (Leo), H. van Gasselt, Breuers, Soetekouw, Vink, J. Drost, L. Kersten;
  - `stadions.json`: bij het open punt over De Kraal toegevoegd dat de Nieuwe Tilburgsche Courant VVV–Willem II
    (12-10-1913) "te Venlo aan den Kaldenkirchschen weg" plaatst;
  - `check.py` 0 fouten, `node test.js` en `test_claude.js` zonder fouten; per speler `totaal` = `betaald` +
    `amateur` (61 amateurspelers, geen afwijkingen).
- Blok 1926-1927 via Delpher (11-12-2026). Seizoen stond op 5 bekeruitslagen (alleen voetbalarchieven.nl); nu 35 duels.
  Bronnen: Nieuwe Venlosche Courant (aug–dec 1926), Limburger Koerier, Tilburgsche en Nieuwe Tilburgsche Courant,
  Limburgsch Dagblad, Dagblad van Noord-Brabant, De Zuid-Willemsvaart, Nieuwe Vlaardingsche Courant, De Limburger,
  Algemeen Handelsblad, De Volkskrant, De Tijd, Eindhovensch Dagblad (Delpher-sleutel en -link per bron).
  - **Competitie 2e klasse B Zuid:** alle 18 duels; VVV ongeslagen kampioen (15-3-0, 49-20: klopt met de eindstand). Per
    duel speelplaats, ruststand, scheidsrechter (14×) en scoreverloop; volledige opstelling bij 8 duels (aankondiging
    of verslag, steeds vermeld in `spelers_notitie`), deels bij 9. Klarenbeek: 22 doelpunten op naam, de Limburger
    Koerier spreekt na het laatste duel van zijn 25e competitiedoelpunt;
  - **Promotiecompetitie 1927** (`c: "P"`): 6 duels tegen Longa, Bredania en Bleijerheide (4-0-2, 14-8, tweede achter
    Longa); volledige opstelling bij de twee duels met Bleijerheide. Ook in `pipeline/nacompetitie.json` (seizoen
    1926-1927, alle 12 uitslagen van de groep); de build controleert de VVV-uitslagen (klopt);
  - **KNVB-beker:** de 5 duels aangevuld met krantenverslagen. NOAD–VVV 9-2 (8-5-1927) speelde VVV met het
    reserve-elftal, omdat het eerste dezelfde dag de promotiewedstrijd tegen Bleijerheide speelde (in de notitie).
    Tegenstander "Fortuna" is Fortuna uit Vlaardingen (`o` nu "Fortuna (Vlaardingen)");
  - **Oefenduels zomer 1926:** BVV (2-3), Union Hamborn (2-2, in Hamborn), Tegelen (2-4), SV Mönchengladbach (3-4) en
    tweemaal Quick Nijmegen (0-1 uit, 6-4 thuis);
  - gemiste strafschoppen (`mp`) bij VOS–VVV, Tegelen–VVV, Helmond–VVV en VVV–Bleijerheide; wissels bij De Valk–VVV
    (beker), Waalwijk–VVV (doelman Heger uit in de rust) en drie oefenduels;
  - nieuwe spelers: A. Heger (doelman), S. Heger, J. Tilmans, Van de Perre, De Lauwere, Karel Paes, H. Pannemans,
    H. van de Ven, Heidens, Tax, Luther, C. Schlüter, P. Schatorjé, K. Brüll, Broossens. Klarenbeek, Delsing,
    Mansvelders en Vallen zijn gekoppeld aan de bestaande spelers uit 1922-23;
  - op 8-5-1927 speelde VVV twee duels; het promotieduel staat in de brondata vóór het bekerduel, zodat het de ID
    `1927-05-08` krijgt en de nacompetitie goed koppelt (zie *Klaar voor andere chat*);
  - `check.py` 0 fouten, `node test.js` en `test_claude.js` (256/256) zonder fouten; per speler `totaal` = `betaald` +
    `amateur` (732 spelers, geen afwijkingen).
  - **Tip voor andere blokken:** de Limburger Koerier staat in Delpher tot eind 1926 onder de titel
    `papertitle="Limburger koerier : provinciaal dagblad"` en vanaf 1927 als "Limburger koerier". De Nieuwe Venlosche
    Courant van januari t/m juni 1927 ontbreekt in Delpher.
- Personen Heger nagelopen (11-12-2026). Gevraagd was om Wiel/Willy Heger en S./Sef Heger samen te voegen,
  maar in beide paren staan de twee namen in dezelfde opstelling. Na overleg met Dave blijven ze los:
  - **Willy Heger sr. en Wiel Heger** (de jonge Heger) zijn twee spelers: allebei in de opstelling bij
    VVV–Limburgia (12-9-1954) en VVV–EBOH (19-9-1954). Wikipedia telt ze ook apart (9 en 4 duels). In
    `knvb_najaar1954.json` staat dat nu in `lu_notitie` bij beide duels. Wiel Heger heeft in de build ten
    onrechte de geboorte- en sterfdatum van Willy Heger (26-8-1928 / 21-6-2004): zie *Klaar voor andere chat*.
  - **S. Heger ("Mondje", 1926-27 en 1937) en Sef Heger** (jonge voorhoedespeler 1937-38) zijn twee spelers:
    allebei in de opstelling bij ESV–VVV (17-10-1937) en VVV–Wilhelmina (7-11-1937). Niets gewijzigd.
  - `check.py` 0 fouten; de gegenereerde bestanden veranderen niet (alleen notitievelden).
- Blok 1931-1935 via Delpher (11-12-2026). Het blok is opgevat als **de seizoenen 1930-31 t/m 1935-36**, zodat elk
  kalenderjaar 1931-1935 helemaal gedekt is. Er stonden 6 duels in deze seizoenen; nu staan er 120. Bronnen: vooral de Nieuwe
  Venlosche Courant en de Limburger Koerier, en voor ontbrekende uitslagen landelijke en Brabantse bladen. Bij elke
  bron staan een Delpher-sleutel en een link. Geen knipsels of boeken gebruikt.
  - **Competitie 2e klasse B Zuid:** alle duels van zes seizoenen (18+18+18+18+17+18). Per seizoen kloppen W-G-V en
    het doelsaldo precies met de eindstand in `standen`: 1930-31 6-4-8 41-50, 1931-32 10-3-5 42-30, 1932-33 11-6-1
    43-26 (kampioen), 1933-34 4-5-9 21-30, 1934-35 9-4-4 42-36 (VVV–WSC niet gespeeld), 1935-36 5-4-9 37-50;
  - **Promotiecompetitie 1933** (`c: "P"`): de 6 duels van VVV, onder meer Juliana–VVV 2-1 op Hemelvaartsdag 25-5-1933. Ook in
    `pipeline/nacompetitie.json` (seizoen 1932-1933, alle 12 uitslagen); W-G-V en doelsaldo kloppen met de eindstand
    (Middelburg 9, Juliana 8, VVV 4, Hero 3). De build controleert de VVV-uitslagen (klopt);
  - **KNVB-beker:** de 2 duels uit 1931-32 en de 3 uit 1935-36 aangevuld met krantenbronnen. VVV–Stein (2e ronde) heeft
    nu een datum (13-10-1935, was "datum ontbreekt"). De bron voetbalarchieven.nl is behouden;
  - per duel waar het verslag het geeft: speelplaats, ruststand, scheidsrechter, scoreverloop (alleen als het
    volledig is; anders de bekende makers in de notitie) en de opstelling. **Opstellingen bij 16 duels** (12 volledig, 4 met
    10 namen plus een "Bouten" in `genoemd`), allemaal uit verslagen of aankondigingen, met `spelers_notitie`;
  - opgeloste verschillen: VVV–RFC 28-9-1930 is 2-5 (de OCR van de Limburger Koerier geeft 5-5), Hero–VVV 3-5-1931 is 5-3
    (de NVC geeft 5-2), TAC–VVV 30-11-1930 is 4-1 (de LK geeft 2-1). WSC–VVV 30-9-1934 werd in Waalwijk gespeeld (de NVC
    zet VVV voorop). Het verschil staat steeds in de notitie;
  - **Hero** speelde in Breda ("Bredanaars", "het voetbaldrama in Breda"); HEC kwam uit Waalwijk;
  - nieuwe spelers: Holla (doelman), Alberts, Driessen, Ruijssenaars, P. Haenen, Raijmakers, Vijgenboom, Van Deursen,
    Jo van Elswijck, Beerenschot, H. en P. Bouten, Van de Ven, Van Wijlick, Timmermans, Inderhees, Nuchter, Van Beek,
    A. Kuys, Kueter, Tiggelers, Weber, Idink. Gekoppeld aan bestaande spelers: S. Heger, Jan Heger, Tax, Van de Perre,
    Pannemans, Grosveld, v.d. Horst, Jans en Simons;
  - `check.py` 0 fouten, `node test.js` en `test_claude.js` (257/257) zonder fouten; per speler `totaal` = `betaald` +
    `amateur` (755 spelers, geen afwijkingen).
- Geboorte- en overlijdensplaats (11-12-2026, opgave Dave) in `pipeline/personen_extra.json`: Jan Schatorjé (geboren en
  overleden in Horst) en Pierre Janse (geboren in Heythuysen, overleden in Venlo). Hun geboorte- en sterfdatum stonden er al
  en kloppen met de opgave. De geboorteplaatsen worden bevestigd door worldfootball.net/statscrew. De overlijdensplaatsen
  komen uit de bidprentjes (bron "bidprentje"). Het zijn spelers uit het betaald voetbal (terrein van A); ingevoerd
  in opdracht van Dave.

- Blok 1938-1944 (13-12-2026), via Delpher:
  - 113 competitieduels ingevoerd, alleen uitslag en bron(nen) (krant + datum + Delpher-sleutel):
    1938-39 (2e klasse B, 18: 13-2-3, 65-25), 1939-40 (Afdeling D, 18: 16-1-1, 76-25),
    1940-41 (2e klasse B, 24: 13-1-10, 61-61), 1941-42 (2e klasse C, 18: 13-3-2, 52-22),
    1942-43 (2e klasse C, 18) en 1943-44 (2e klasse C, 17 van 18). Voor elk seizoen klopt de som
    met de eindstand, behalve de twee punten onder Openstaand;
  - promotieduels 1944 tegen De Valk (2, `c: "P"`) en promotiecompetitie 1942 (5 duels, `c: "P"`: Maurits uit 2-1, Bleijerheide thuis 1-3, uit 2-2,
    Maurits thuis 0-0, beslissing in Roermond 0-0);
  - uitslagen die twee kranten bevestigen staan op `bevestigd`, de rest op `één bron`;
  - `plaats` alleen bij thuisduels (Venlo) en bij uitduels waarvan de speelplaats zeker is;
    geen opstellingen, doelpuntenmakers, scheidsrechters of ruststanden ingevoerd (verslagen niet
    stuk voor stuk gelezen).

- Blok 1927-1930 (14-12-2026), via Delpher (nog geen knipsels of boekgegevens ontvangen; die gaan bij binnenkomst voor):
  - 49 competitieduels 2e klasse B Zuid (plus het gestaakte HEC-duel, zie onder) ingevoerd, telkens met uitslag, thuis/uit, speelplaats en minstens twee kranten
    (krant + datum + Delpher-sleutel; vooral Limburger Koerier, Nieuwe Venlosche Courant, Nieuwe Tilburgsche Courant,
    De Zuid-Willemsvaart): 1927-28 (18: 11-1-6, 44-35), 1928-29 (15: 10-2-3, 41-15) en 1929-30 (16: 11-4-1, 61-16).
    Voor elk seizoen klopt de som met de eindstand in `standen`;
  - ruststand, scheidsrechter en (waar de verslagen die geven) het scoreverloop met makers en geschatte minuten
    ingevoerd; waar de volgorde van de doelpunten niet is te achterhalen (bijv. Helmond–VVV 4-1, 16-10-1927, en VVV–Boxtel 8-1,
    28-4-1929) staan de bekende makers in de notitie en is geen `ev` ingevoerd;
  - **HEC–VVV 3-3 (31-3-1929)** staat als type X: de uitslagenlijsten van 2-4-1929 melden "gest." (gestaakt), de eindstand
    telt het duel niet mee (VVV 15 gespeeld) en het is niet overgespeeld;
  - **bekerduels gecorrigeerd:** voetbalarchieven.nl had de twee bekerduels van april 1928 een week te laat. Heerlen Sport–VVV
    2-3 is gespeeld op 15-4-1928 (derde ronde, NVC 16-4; opstelling en scoreverloop ingevoerd) en Eindhoven–VVV 7-2 op 22-4-1928
    (meerdere kranten 23-4); daarmee vervalt de botsing met de competitiewedstrijd VVV–Gudok van 29-4-1928. Palemig–VVV 0-2
    (30-3-1930, tweede ronde) is met Het Volk bevestigd;
  - vriendschappelijk VVV–VOS 3-2 (19-5-1929, Limburger Koerier 21-5, `één bron`), gespeeld toen de fusie VVV–VOS ("VV Venlo")
    werd besproken; de VVV-jaarvergadering verwierp die fusie (Limburger Koerier 22-5-1929);
  - `check.py` 0 fouten, `node test.js` en `test_claude.js` (260/260) zonder fouten.

- Blok "ontbrekende duels 1937-38" (14-12-2026, opgave Dave), via Delpher. Er waren nog geen knipsels of boekgegevens; die gaan
  bij binnenkomst voor. 8 duels erbij, allemaal type `V`; per bron staan krant, datum en Delpher-sleutel erbij:
  - **VVV–Juliana 4-3** (27-6-1937, seizoen 1936-37, De Kraal; rust 2-2). Volledig scoreverloop met Bakhuys 2, Pannemans en
    Holthuysen. Bronnen: NVC 25, 26 en 28-6 en LK 30-6;
  - **Theole–VVV 1-8** (4-7-1937, Tiel; jubileumduel 25 jaar Theole). VVV-doelpunten: Bakhuys 4, Holthuysen 2, Pannemans 1 en
    Bouten 1. Alleen de eerste drie doelpunten staan in `ev`, want de volgorde daarna is onbekend; de rest staat in de notitie.
    Bronnen: NVC 5-7, De Graafschap-bode 5-7 en Nieuwe Winterswijksche Courant 6-7;
  - **PSV–VVV 6-2** (Eindhoven; rust 3-2; afscheid van Jan van den Broek). Ingevoerd op **21-8-1937**, niet 22-8: zie
    Openstaand. Het scoreverloop is compleet, maar de makers van de twee VVV-doelpunten zijn niet bekend. Opstelling: alleen
    Simons en Everaerts (NVC 25-8);
    **Aangevuld (14-12-2026, opgave Dave):** het verslag in de NVC van 24-8-1937 (`MMGAVL01:000023523:mpeg21:a0051`, onder
    het wielerartikel "Van de Vijver's kampioenschap") geeft de volledige opstelling: Johan Niessen; Simons, Everaerts; Grosveld,
    v.d. Horst, S. Heger; Pannemans, Jan Heger, Schreurs, Jans, Pierre Bouten (de krant schrijft "Pannemens", "Everaedts",
    "Grosfeldt"). Schreurs was invaller-midvoor, Jans–Bouten één vleugel, S. Heger ("Mondje", na zijn afscheid van 15-8 "nog gauw
    even van stal gehaald") linkshalf. Scoreverloop nu met makers: 1-0 Oomens (15'), 2-0 Drouen (16'), 2-1 en 2-2 Schreurs
    (2-1 uit een pass van Jan Heger), 3-2 Drouen (40', buitenspel), 4-2 Van den Broek (strafschop, 46'), 5-2 Oomens, 6-2 Drouen
    (89'); minuten bij benadering. Scheidsrechter Geenen. VVV speelde met 4 reserves, zonder Bakhuys en Holthuysen; voor Niessen
    was het zijn eerste wedstrijd voor VVV (`stats.json` → `eerste_wedstrijd` is nu 21-8-1937). Ruststand 3-2 klopt.
    Status `bevestigd` (uitslag in twee bronnen), `een_bron` weg. Verschil met het Eindhovensch Dagblad: dat noemt "Drouen en
    Oomens" voor de eerste twee doelpunten zonder volgorde; de NVC-volgorde (1-0 Oomens, 2-0 Drouen) is gevolgd. De NVC schrijft
    "Dronen", het ED "Drouen"; in `ev` blijft "Drouen" staan (beide in de notitie). `check.py` 0 fouten, `node test.js` en
    `test_claude.js` (260/260) zonder fouten.
  - **VVV–MGS 5-1** (5-9-1937, De Kraal, LVB-wisselschild): `soort: "toernooi"`, `rd: "3e ronde"` zoals in de bondsuitslagen
    (LK 15-9); de voorbeschouwingen noemen het de 2e ronde (staat in de notitie). Er is geen verslag; de uitslag staat in
    NVC 11-9 en LK 15-9;
  - **VVV–VOS 7-0** (12-9-1937, De Kraal; rust 3-0). Volledig scoreverloop: Schreurs, Holthuysen 4 en Jans 2. Twee
    strafschoppen werden bewust niet benut (`mp`). Bronnen: NVC 11-9 (opstelling), NVC 13-9 en LK 14-9;
  - **VVV–Rest van Venlo** (31-10-1937, combinatie VOS–MGS): alleen de aankondiging met beide opstellingen (NVC 30-10). Er is
    geen uitslag gevonden: op 1-11 (Allerheiligen) verscheen geen krant, en die van 2 en 3-11 zwijgen. Het duel staat met de
    nieuwe status `uitslag ontbreekt` in de brondata (uitgelegd in `_uitleg`) en gaat daardoor nog niet naar de site;
  - **VOS-bokaal 1938** (jubileumtoernooi 25 jaar VOS, `soort: "toernooi"`, `toernooi: "VOS-bokaal"`). De halve finale
    **VVV–Tegelen 4-2** (26-5-1938, Hemelvaart, scheidsrechter Van der Veer: alle vier de VVV-doelpunten van Jans) was niet
    opgegeven, maar is bij het zoeken gevonden. De finale **VVV–Picus 9-1** (29-5-1938, rust 4-0) heeft een volledig
    scoreverloop: Holthuysen 4, Nass 2, Jans, Jan Heger en een eigen doelpunt van Picus (`f: "ed"`). De finale heeft
    `prijs: "VOS-bokaal"` en staat nu in de erelijst (amateurtijd);
  - `stadions.json`: nieuw stadion `oude-wielerbaan-venlo` (terrein van VOS) en de finale van 29-5-1938 bij `wedstrijden`
    (`neutraal`). Bij de halve finale staat de speelplaats niet in het verslag, dus daar is geen stadion ingevuld (afgeleid:
    De Kraal);
  - **LVB-wisselschild juni 1938** (RFC Roermond, Staatsmijn Emma en Willem I): deze duels staan al als toernooiduel in de
    brondata en in `data.json` (`soort: "toernooi"`, `toernooi: "LVB-wisselschild"`, type `V` volgens de afspraak). De
    `site/claude/`-frontend toont ze zo, maar `site/index.html` (ChatGPT) toont elk `V`-duel als "oefen". Zie *Gemeld aan het
    ontwerp*;
  - nieuwe speler **Beb Bakhuys** (de "nationale midvoor"; de NVC van 6-9-1937 noemt "E. H. Bakhuijs, wonende te Venlo"). Gijs Nass
    heeft nu als eerste wedstrijd VVV–Juliana van 27-6-1937;
  - `check.py` 0 fouten, `node test.js` zonder fouten. `test_claude.js` geeft 258/260: twee vaste verwachtingen kloppen niet meer
    door de nieuwe data (zie *Klaar voor andere chat*, D). Per speler is `totaal` = `betaald` + `amateur` (759 spelers, geen
    afwijkingen).
  - **Valse verlenging (14-12-2026, melding Dave):** bij VVV–Alemannia (24-8-1913) kreeg v. Dijck 120 minuten, omdat de notitie
    een verlenging in een ander toernooiduel noemt. Ook "K.N.V.B." in een notitie telde als "n.v.". `verlenging: 0` gezet bij
    24-8-1913, 26-5-1927, 21-8-1937 en 12-9-1937; nu overal 90 minuten. Oorzaak gemeld bij C.
  - **Besluiten Dave (14-12-2026), verwerkt:**
    - De doelman Weber van 1937 is dezelfde als Weber uit 1935-36 (`weber`). Hij staat nu in `spelers` bij Juliana (27-6),
      Theole (4-7) en PSV (15-8-1937) en niet meer in `genoemd`.
    - De Bouten van 1937-38 is P. Bouten, Pierre Bouten. Alle 28 duels (1933-10-01 en de 27 uit 1937-38) staan nu op
      "Pierre Bouten" (nieuwe ID `pierre-bouten`), ook zijn doelpunten in `ev`. Hetzelfde gebeurde eerder met Nass → Gijs Nass.
      De oude ID's `bouten` en `p-bouten` staan nog in `personen_ids.tsv`, maar zijn niet meer in gebruik en worden niet
      hergebruikt. H. (Herman) Bouten blijft apart. Een "Bouten" zonder voorletter uit 1934-36 in `genoemd` is niet aangepast.
    - `check.py` 0 fouten; per speler `totaal` = `betaald` + `amateur` (758 spelers, geen afwijkingen); `test_claude.js` 258/260
      (dezelfde twee vaste verwachtingen als hierboven).

**Openstaand**
- Blok Gijs Nass 1937-39 (15-12-2026, voor Dave):
  - **S. Heger en Sef Heger samenvoegen? (besluit Dave).** In `personen_ids.tsv` zijn het twee personen (`s-heger`, `sef-heger`);
    in de opdracht stond dat het waarschijnlijk dezelfde speler is. **Niet samengevoegd.** De bronnen wijzen op twee spelers: ze
    staan samen in de opstelling van ESV–VVV 17-10-1937 en VVV–Wilhelmina 7-11-1937 (zie *Drie Hegers* hieronder, bevestigd
    11-12-2026), de NVC noemt Sef "de jongste Heger" (Picus–VVV 5-12-1937), en bij WSC–VVV 22-1-1939 is "S. Heger" volgens het
    verslag "de oude Heger". De regel "S. Heger wordt Sef Heger" is daarom bij 22-1-1939 niet toegepast.
  - **Nog niet gevonden:** de uitslagen van VVV–Sittard 21-8-1938 en VOS/Tegelen–VVV 22-7-1939 (Delpher 21–24-8-1938 en 22–26-7-1939
    opnieuw doorzocht, niets), en de opstellingen van VVV–SCH 6-5-1937, Theole–VVV 4-7-1937, VVV–MGS 5-9-1937 en Staatsmijn Emma
    19-6-1938. Een knipsel of de boeken kunnen dit aanvullen.
  - **Kleine twijfels:** de ronde van Sittard–VVV 11-9-1938 (LVB-wisselschild) is niet bekend. Gaal (Longa 20-5-1939, en in die maand
    in VVV 2) en Huskens hebben geen voornaam.
- Blok ontbrekende duels 1937-38 (vragen aan Dave; knipsels en boeken kunnen dit beslechten):
  - **Datum PSV–VVV:** opgegeven als 22-8-1937. Het Eindhovensch Dagblad (23-8) schrijft "Zaterdagnamiddag", De Telegraaf
    (zondag 22-8) schrijft "gisteravond", en Holthuysen speelde op zondag 22-8 met het Limburgse elftal tegen Feyenoord. Daarom
    is 21-8-1937 ingevoerd. Komt 22-8 uit een van de boeken, dan graag de bron; dan beslist Dave. (De NVC van 24-8 noemt geen
    dag, maar meldt wel dat Holthuysen ontbrak.)
  - **Drouen of Dronen (PSV):** het Eindhovensch Dagblad schrijft "Drouen", de NVC "Dronen"; beide consequent. Nu "Drouen"
    (krant van PSV's eigen stad). Een PSV-bron of opstelling uit 1937 kan dit beslechten.
  - **Rest van Venlo 31-10-1937:** dit duel komt uit eerder onderzoek naar Gijs Nass (Dave, 14-12-2026); er is geen knipsel of
    boekgegeven. De uitslag is in Delpher niet te vinden (NVC en LK van 30-10 t/m 13-11-1937 doorzocht, ook op Nass/Jansen).
    Daarom blijft de status `uitslag ontbreekt`. Wordt de uitslag gevonden, dan gaat de status naar `één bron`.
  - **Schreurs:** in 1937 speelt er ook een Schreurs bij VOS (linksbuiten; ook in de combinatie Rest van Venlo). De maker van de
    1-0 tegen VOS is volgens beide verslagen de VVV-er Schreurs (`schreurs`).
  - **Bakhuys als trainer:** de NVC van 25-6-1937 zegt dat "de training door Bakhuys" gebeurt. Is hij in 1936-37/1937-38 trainer
    van VVV geweest? `trainers` is voor beide seizoenen leeg; niets ingevuld.
  - **Niet gezocht:** de overige duels van het VOS-toernooi (Roermond–Picus, 22-5-1938) en verdere oefenduels in de zomer van 1937
    (de NVC van 25-6 noemt ook NOAD, Eindhoven en Borussia als tegenstanders).
- Blok 1931-1935 (twijfelgevallen; boeken en knipsels kunnen dit beslechten):
  - **VVV–Picus, twee keer thuis (vraag aan Dave).** Op 13-5-1934 (2-4, "laatste competitiewedstrijd" volgens de Limburger
    Koerier) en op tweede pinksterdag 21-5-1934 (1-3). De NVC kondigt het tweede duel aan met "Nog eens: VVV–Picus". Picus–VVV
    (1-10-1933, 3-1) is wel gespeeld. Volgens de eindstand (18 duels, 21-30) telt alleen het duel van 21-5. Het duel van 13-5
    staat daarom als type X (niet meegeteld), met de uitleg in `c_notitie`. Waarom het werd overgespeeld, is niet gevonden.
  - **Hegers.** Volgens het verslag van De Valk–VVV (20-1-1935) speelden de "Gebr. Heger", Mondje en Jan. Daarom zijn
    "M. Heger"/"Mondje" en de half "Heger" ingevoerd als S. Heger, en "J. Heger" en de aanvaller "Heger" als Jan Heger
    (de Jan Heger uit 1937-38). Dat Jan Heger ook de "J. Heger" van 1931-1933 is, staat niet vast. Een "Heger" zonder plaats in
    het elftal staat alleen in de notitie of in het scoreverloop (1930-31). W. Heger (invaller 9-10-1932) en A. Heger
    (doelman 19-2-1933) staan alleen in de notitie.
  - **Van de Ven** (1930-1935, aanvaller, ook back) is als nieuwe speler ingevoerd, naast H. van de Ven uit 1926-27. Mogelijk
    is het dezelfde persoon. **Pannemans** (spil/binnenspeler 1931-1935) is gekoppeld aan "Pannemans" uit 1937-38, niet aan
    H. Pannemans (1926-27). **Bouten**: H. (Herman) en P. (Pierre) Bouten zijn broers. Een "Bouten" zonder voorletter staat in
    `genoemd`. De Bouten uit 1937-38 is Pierre (P.) Bouten (besluit Dave 14-12-2026, verwerkt).
  - **Weber** (doelman 1935-36) is ingevoerd als speler. De doelman Weber van 1937 is dezelfde (besluit Dave 14-12-2026,
    verwerkt).
  - **Spellingen:** Alberts/Albers, Ruijssenaars/Ruyssenaers/Rijssenaars, Raijmakers/Raaymakers/Damakers (OCR), Van
    Deursen/Van Deurzen, Van Wijlick/Van Wylick, Tiggelers/Tiggelaars, Haenen/Haanen. In `spelers` staat steeds één naam.
  - **Makers en opstellingen:** bij veel duels geeft het verslag de makers alleen als positie, of het verslag is in
    Delpher afgebroken. De bekende makers staan dan in de notitie. Opstellingen ontbreken bij de meeste duels van
    1930-1933. Knipsels uit het Noord-Limburgs Dagblad en de boeken kunnen dit aanvullen.
  - **Toeschouwers** staan alleen in de notitie: VVV–Helmond 12-3-1933 (meer dan 3000), Tegelen–VVV 7-1-1934 (ruim 3000).
    Zie het bestaande verzoek aan A over `a` bij amateurduels.
  - **Niet ingevoerd:** oefenduels uit deze seizoenen. Gevonden maar niet gecontroleerd: Quick–VVV 2-7 (aug. 1931),
    Palemig–VVV 1-5 (aug. 1931), VVV–Maastrichtsch XI 7-2 (6-9-1931), VVV–Theole 5-3 (aug. 1932), St. Hendrik–VVV 6-2 (aug. 1932),
    VVV–MVV 1-2 (11-9-1932), Sittard–VVV 2-0 (15-10-1933), VVV–EMM 2-2 (4-3-1934), VVV–Theole 3-1 (26-8-1934), VVV–Juliana 1-2
    (2-9-1934), VVV–Quick Nijmegen 5-4 (28-10-1934), VVV–Bleijerheide 1-2 (1-9-1935) en VVV–VV Duisburg 3-0 (8-9-1935). In de
    uitslagenlijsten van de R.K. Federatie staat ook een "V.V.V."; dat is niet onze club.
- Blok 1926-1927 (twijfelgevallen; boeken/knipsels kunnen dit beslechten):
  - **Hegers.** In de opstellingen staan doelman A. Heger en halfspeler S. Heger. S. Heger is volgens Dave dezelfde als
    de oudere linkshalf "Mondje" Heger uit 1937 (11-12-2026, verwerkt: zie blok 1936-1938). In de aankondiging van
    VVV–De Valk (17-10-1926) staat twee keer "S. Heger"; de doelman is als A. Heger ingevoerd.
  - **Pannemans en Paes.** H. Pannemans (midvoor 1926-27) staat los van "Pannemans" uit 1937-38; Karel Paes ("K. Paes")
    los van "Paes" (1922-23), Fr. Paes en H. Paes. Mogelijk telkens dezelfde persoon; graag bevestigen of samenvoegen.
  - **Luther** staat alleen in de twee opstellingen van het Limburgsch Dagblad tegen Bleijerheide (OCR ook "lint-her");
    mogelijk een OCR-fout voor een bekende naam (Schlüter?).
  - **Makers onbekend:** VVV-doelpunten bij DEVO–VVV (2), Tegelen–VVV (2), Helmond–VVV (4), VVV–Boxtel (3-0),
    VVV–PSV (1-0), Zwolsche Boys–VVV (0-5), Bredania–VVV (twee keer "de linksbinnen", en de 1-3), VVV–Fortuna (alle 5),
    en de strafschop van VVV in het oefenduel tegen Tegelen. Drie van de onbekende competitiedoelpunten zijn
    vermoedelijk van Klarenbeek (25 volgens de krant, 22 op naam).
  - **VVV–Bleijerheide 8-5-1927:** de 2-1 is volgens het Limburgsch Dagblad en de Tilburgsche Courant van Klarenbeek,
    volgens de Nieuwe Tilburgsche Courant van Paes (Klarenbeek ingevoerd).
  - **SV Mönchengladbach–VVV:** aangekondigd voor 22-8-1926, verslag pas op 30-8; ingevoerd op 29-8 in Mönchengladbach,
    niet zeker. Een eerder oefenduel De Valk–VVV (2-1, zomer 1926) wordt genoemd maar is niet gevonden.
  - **Bekerrondes niet ingevuld:** De Valk–VVV was de eerste ronde voor de tweedeklassers; de Limburger Koerier noemt
    Zwolsche Boys–VVV de vierde ronde, De Tijd VVV–Fortuna ook; NOAD–VVV was de vijfde ronde. Zwolsche Boys–VVV staat
    (zoals bij voetbalarchieven.nl) met Zwolsche Boys als thuisclub, gespeeld in Venlo; de Limburger Koerier noemt VVV
    eerst.
  - **Waalwijk–VVV 23-1-1927:** VVV speelde met drie invallers (voor Delsing, Mansvelders en S. Heger); hun namen staan
    niet in het verslag.
  - **Voorjaar 1927 zonder NVC:** knipsels uit het Noord-Limburgs Dagblad of de Venlosche Courant kunnen de opstellingen
    van januari–mei 1927 aanvullen (nu meestal alleen de spelers die de Limburger Koerier noemt).
  - **Niet ingevoerd:** duels van VVV 2 (reserve 2e klasse B, tweede in de stand) en VVV 3/4 (Limburgsche Voetbalbond).
- Blok 1913-1914 (twijfelgevallen; boeken/knipsels kunnen dit beslechten):
  - **Van Dijck (vraag aan Dave).** De doelman Van Dijck van 1913-14 is ingevoerd als de bestaande "v. Dijck"
    (K. v. Dijck, halfspeler in 1910-11). Aanwijzing: in het verslag GSC–VVV (10-5-1914) redt "Karel" bij het
    doel. Zeker is het niet; graag bevestigen of splitsen.
  - **Paes:** de linksbuiten/middenvoor van 1913-14 is H. Paes (zo genoemd in het Limburgse elftal, NVC
    15-11-1913), nieuw ingevoerd naast Fr. Paes (1910-11) en "Paes" (1922-23). Of "Paes" uit 1922-23 H. Paes is,
    is onbekend.
  - **Van Gasselts:** in 1913-14 L. (Leo, back), M. (back/half), H. (half) en C. van Gasselt (rechtsbuiten).
    "C. v. Gasselt" is ingevoerd als de bestaande Chr. van Gasselt (ook aanvaller in 1910-11). "Jeu" (GSC–VVV) is
    vermoedelijk M. (Mathieu) van Gasselt: bij VVV–Velocitas vormen "Jeu en Leo" het backpaar (staat in genoemd).
  - **Vullinghs:** er spelen F. Vullinghs (spil; in `spelers` als "Vullinghs") en A. Vullinghs. Waar de krant
    alleen "Vullings" schrijft zonder duidelijke plaats, staat de naam in genoemd (Velocitas–VVV).
  - **Janssen:** de rechtsbuiten "Janssen" van april–mei 1914 is waarschijnlijk J. Janssen van het reserve-elftal
    (niet W. Janssen, de spil van de reserves); staat in genoemd. Ook J. Drost en L. Kersten (in de Bredasche
    Courant "Drost" en "Kerste") zijn op grond van de reserve-opstellingen van dit seizoen met voorletter ingevoerd.
  - **Onbekende makers:** VVV-doelpunt bij Velocitas–VVV 8-1 (de rechtsbinnen), bij MVV–VVV 3-1 en de 2-2 bij
    't Zesde–VVV (de rechtsbuiten). De doelpunten van VVV–Zeelandia 2-3 en Zeelandia–VVV 2-2 en de opstellingen
    in die duels zijn niet gevonden. Bij Velocitas–VVV beschrijven de Bredase en Tilburgse krant het verloop na
    rust verschillend.
  - **Willem II–VVV 10-0:** de NVC spreekt van vijf invallers, de Nieuwe Tilburgsche Courant van twee.
  - **GSC–Zeelandia (26-4-1914):** uitslag 2-0 afgeleid uit de eindstand, geen verslag gevonden.
  - **Niet gevonden:** uitslagen van de oefenduels VVV–Helmond (17-8-1913) en Kleve–VVV (31-8-1913), en van
    een VVV-combinatie (1e en 2e elftal) bij Helmond (22-3-1914). MVV–VVV (8-3-1914) ging niet door.
  - **Niet ingevoerd:** de duels van VVV 2 ("V.V.V. res.") in de 2e klasse Zuid B van de NVB (tweede elftal).
  - **Hoe VVV in de 1e klasse kwam:** VVV werd in 1912-13 tweede in de 2e klasse Zuid B, maar werd "bij keuze"
    (aanwijzing door de bond, NVC 13-6-1914) voor 1913-14 in de 1e klasse Zuid opgenomen, net als Willem II.
  - **Tijdschriften:** de jaargang 1914 van Sportkroniek en de Officieele Mededeelingen staat niet in Delpher;
    het Voetbal-jaarboekje 1914 (118 pagina's) wel, nog niet doorzocht.
  - **Buiten dit blok:** van het voorjaar van 1913 (seizoen 1912-13) ontbreken nog de 10 competitieduels in de
    2e klasse Zuid B; de herfst van 1914 (1914-15) is niet bekeken.
- Blok 1903-1905:
  - **Concordia (vraag aan Dave).** In 1904 speelt in Venlo de club Concordia ("de V. V. V. Concordia",
    Venloosche Courant 1904-12-21). Gevonden: Concordia–Helmondia (aangekondigd voor 17-1-1904, op de kleine
    heide achter 't Casino), Concordia–Wilhelmina Roermond 3-0 (paasmaandag 4-4-1904, Limburger Koerier
    1904-04-06), Concordia–Helmondia 0-3 (december 1904) en Concordia–Willem II (aangekondigd voor 26-12-1904,
    uitslag niet gevonden). Niet ingevoerd zolang niet vaststaat dat Concordia VVV is (zie ook
    `oprichting.json`). "75 jaar V.V.V. '03" kan dit beslechten.
  - **Niet onze VVV:** de V.V.V. in Maastricht (Villaparksche Voetbal Vereeniging) speelde in 1905 o.a.
    Patronaat St. Mathias–V.V.V. 3-1 (3-9-1905) en een duel op 31-12-1905; in Den Haag/Amsterdam bestond ook
    een V.V.V. Niet ingevoerd.
  - **Brabantsche Voetbalbond 1905-06:** volgens `oprichting.json` speelde VVV dit seizoen voor het eerst
    competitie (en werd kampioen 2e klasse). In Delpher geen enkele uitslag gevonden van augustus t/m december
    1905; de duels met Wilhelmina (20-8 en 24-12) noemen geen competitie. Knipsels of de boeken nodig.
  - **Krefeld:** de wedstrijd in Krefeld waarin Jac. Drost een been brak (uit de jubileumartikelen) is niet
    gevonden; datum onbekend.
  - **Vitesse–VVV 11-6-1905:** eindstand 7-1 afgeleid uit het verloop (zie *Af*); een tweede bron met de
    uitslag zou welkom zijn.
- Blok 1905-1906 (proef, 14-12-2026): kranten uit Delpher (Venloosche Courant, Venloosch Nieuwsblad, Limburger Koerier per
  maand/kwartaal, plus Brabantse en Gelderse bladen voor 1906-07). Nu 11 duels erbij in 1906-07 (seizoen stond leeg);
  in 1905 en 1906 tot 1-11 zijn geen nieuwe VVV-duels gevonden.
  - **Belangrijk: de eerste competitie was 1906-07, niet 1905-06.** VVV speelde in de 2e klasse van de
    Noord-Brabantsche (Brabantsche) Voetbalbond: Helmond 2, Sparta (Eindhoven), daarna de beslissing om het kampioenschap
    van de 2e klasse. In 1905-06 is in drie kranten geen competitie gevonden. Het jubileumboek en de krantenstukken van Dave
    noemen 1905-06; bij tegenspraak gaan zijn boeken voor, maar de krantenstukken uit 1907 zijn eenduidig (Venloosche Courant
    1907-01-13: "eersten competitie-wedstrijd"; 1907-03-27: kampioen 2e klasse). Dave beslist; `oprichting.json` is niet aangepast.
  - **Ingevoerd 1906-07:** 11-11-1906 Helmond 2–VVV 3-0 (oefen); 6-1-1907 VVV–Sparta 5-5 (competitie, eerste); 13-1 Helmond 2–VVV 1-5;
    20-1 VVV–Germania Ratingen 1-0 (oefen); 24-2 Sparta–VVV 1-6 (kranten 6-1, Venloosche Courant 6-0); 10-3 VVV–Helmond 2 1-1;
    24-3 Vriendenschaar (Tiel)–VVV 1-4 te Nijmegen (afdelingsfinale, type P); 1-4 VVV–Rhenania Krefeld 3-5 (oefen, plaats Venlo afgeleid);
    14-4 Willem II 2–VVV 0-5 (VVV kwam niet opdagen, type X) en dezelfde dag Helmond–VVV 4-3 (oefen, zie vraag hieronder).
  - **Aangevuld 1905-06:** Hochfelder SpV–VVV (22-4-1906) nu met vier extra krantenverslagen (4-5 bevestigd, geen `een_bron` meer);
    THOR–VVV 5-1 (28-5-1905) met Venloosch Nieuwsblad 1905-05-31. Vitesse–VVV 11-6-1905 (1-7): nog steeds alleen Limburger Koerier.
  - **Concordia (antwoord op vraag aan Dave):** Venloosche Courant 1905-03-19: voetbalclub Concordia is gereorganiseerd tot
    voetbalclub T.H.O.R. (bestuur Jean Enis, K. de Heer, Math. Op de Laak). Concordia is dus THOR en niet VVV; niet ingevoerd. VVV en THOR spelen in mei 1905 als aparte clubs.
  - **Krefeld, beenbreuk:** Venloosch Nieuwsblad 1907-05-22: bij een voetbalwedstrijd in de diergaarde te Krefeld brak "J. D.", lid van de
    Venlosche Voetbal Vereeniging, "verleden Zondag" (19-5-1907) een been. Waarschijnlijk Jac. Drost, maar hij is niet met naam genoemd en
    de oprichtingsverhalen plaatsen het in de beginjaren: Dave, klopt dit? Tegenstander en uitslag niet genoemd, dus niet ingevoerd.
  - **Vitos:** Venlose club Vitos (ontbonden 4-11-1906) speelde tegen het 2e elftal van VVV (25-2-1906 aangekondigd, 29-4-1906 2-2); tweede elftal, niet ingevoerd.
    Tonido/Sparta/Wilhelmina (Venlo) zijn eigen Venlose clubs; Wilhelmina Roermond is een andere club.
  - **Niet onze VVV:** Villaparksche V.V. Maastricht (Patronaat–V.V.V. 1-3 op 3-9-1905; V.V.V.–S.V.C. Sittard 5-0 op 22-4-1906).
  - **Lacunes (aangekondigd, geen uitslag gevonden):** 2-12-1906 Hildener FC (Hilden); 23-12-1906 Neudorfer Duisburger FK; 26-12-1906 Helmond
    (bij VVV); 19-5-1907 Krefeld; 20-5-1907 (2e Pinksterdag) bij RVV Roermond; 21-7-1907 Cadetten bij De Kraal. Geen opstellingen en geen
    spelersnamen in 1906-07 (alleen "Konings" van Helmond). Twijfel: Helmond–VVV 14-4-1907 (4-3): speelde VVV zelf mee?
  - **Stand:** geen volledige stand 1906-07 gevonden, dus niets in `standen`.
  - **Terrein:** in 1905 en 1906 speelt VVV bij café De Kraal (terrein aan de Kaldenkerkerweg/kleine heide); Vitos had er ook een terrein. Kleuren: alleen
    een mogelijke vermelding "groen-wit" bij supporters in 1907 (niet ingevoerd).
- Bronnen getest 1905-1906:
  - Delpher kranten (KB SRU, DDD_artikel): Venloosche Courant, Venloosch Nieuwsblad, Limburger Koerier: hoofdbron, alle duels hierboven; ook
    De Zuid-Willemsvaart, De Noord Brabanter, De Peel- en Kempenbode, Provinciale Geldersche en Nijmeegsche Courant, Arnhemsche Courant,
    Nieuwe Tilburgsche Courant: elk een of enkele uitslagen 1907. Het Nieuws van den Dag, De Tijd, De Maasbode, Algemeen Handelsblad, Telegraaf: wel treffers op "VVV" maar alleen andere clubs; niets voor Venlo.
  - Delpher tijdschriften (DTS_document): Sportkroniek, Officiële mededeelingen NVB, De Sport Illustratie bestaan voor 1905-07; treffers niet per datum
    doorzocht (de SRU geeft hier geen datum), dus nog niets opgeleverd.
  - voetbalarchieven.nl, RSSSF (rsssf.org), archief.venlo.nl: niet bereikbaar in deze sessie (403 van de proxy). RSSSF via zoekresultaat: alleen kampioenen Tweede Klasse Zuid van de NVB (1906-07 N.O.A.D.), niet de Brabantsche Voetbalbond.
  - Wikipedia: niets voor de Brabantsche Voetbalbond 1906-07 gevonden.
  - Duitse bronnen (Zeitungsportal), Stadsarchief Duisburg/Krefeld, Gemeentearchief Roermond, RHCL, Regionaal Archief Tilburg, BHIC, jubileumboeken van de tegenstanders: niet geprobeerd/niet bereikbaar; tip voor Dave: de uitslagen van de Duitse duels en Hildener FC.
- Blok 1907-1913 (14-12-2026): Venloosche Courant (1907-08), Nieuwe Venlosche Courant en Limburger Koerier (1908-13) uit Delpher.
  Nu 79 duels erbij (1907-08: 5, 1908-09: 8, 1909-10: 20, 1910-11: 1, 1911-12: 25, 1912-13: 20); 36 met twee kranten (`bevestigd`),
  43 met één krant (`een_bron: true`, amateurtijd). Tweede en derde elftallen zijn niet ingevoerd.
  - **1907-08:** VVV was nauwelijks actief (Venloosche Courant 14-12-1907, ingezonden: "Bestaat er dan nog een V.V.V.?"). Vijf duels, onder meer het
    seriewedstrijden-toernooi van de Limburgsche Voetbalbond in Roermond (20-4-1908, `soort: toernooi`) en de eerste wedstrijden in nieuwe kleuren (26-4-1908).
  - **1909-10, eerste competitie van de Limburgsche Voetbalbond (1e klasse, vijf clubs):** 8 duels, 3 gewonnen, 5 verloren, 17-28, 6 punten.
    Dat komt uit met de standen in het Limburger Koerier. De wedstrijd Patronaat–VVV 20-2-1910 (0-5) is door de bond toegewezen "wegens niet
    opkomen"; ingevoerd als type X (niet gespeeld, niet geteld). In de bondsstand telt hij wel mee. Zonder dit duel telt de site dus 7 duels, 17-23.
  - **1911-12 en 1912-13 (NVB, 2e klasse Zuid B):** de ingevoerde duels sluiten aan op `standen`: 1911-12 8 gespeeld, 2-2-4, 16-24; 1912-13 10 gespeeld, 5-1-4, 13-11.
    De beker-1e ronde tegen AFC (3-9-1911) is type B. Uitgestelde wedstrijden staan met hun werkelijke speeldatum (Helmond–VVV 28-1-1912; VVV–Valkenburg 30-3-1913).
  - **Vragen aan Dave:**
    1. VVV–Roermond 8-8-1909: Nieuwe Venlosche Courant 3-2, Limburger Koerier 4-2 en "Onafhankelijke I" als tegenstander. Nu 3-2 gevolgd; wat zeggen de boeken?
    2. Rolduc 2-2 (zaterdagverslag 1-8-1908): de krant noemt de dag niet; zondag 26-7-1908 aangenomen. Klopt dat?
    3. Rhenania (Krefeld) 3-5-1908 (0-7) en Wilhelmina (Roermond) 31-5-1908 (4-3): de plaats staat niet in de krant; Krefeld is afgeleid uit de krant van 4-6-1910, Venlo is aangenomen.
    4. VVV–Kleve 3-10-1909: OCR "5--8", gelezen als 3-5 voor Kleve (kop NVC 5-10-1909). Klopt dat met de boeken?
    5. Patronaat–VVV 20-2-1910: waarom bleef VVV weg? De kranten noemen het niet.
    6. Kerst 1911: de drie duels (24, 25 en 26 december) staan alleen in de NVC van 28-12-1911.
  - **Lacunes (aangekondigd of gemeld, geen uitslag gevonden of OCR onleesbaar):** 1907-05-20 KVV Roermond (2e Pinksterdag); 1907-07-21 Cadetten; 1908-10-25 Roermond (serie van Wilhelmina);
    1908-11-29 Patronaat; 1909-03-21 Kleve; 1909-04-25 Gladbach BK; 1909-09-12 Krefeld (sportfeesten, 1e prijs; geen uitslag per duel); 1909-12-26 Wesel (OCR "B—1");
    1910-02-13 VV Gladbach (bij de rust gestaakt na een beenbreuk van een VVV-speler); 1910-06-05 Rhenania Krefeld (door Rhenania gestaakt na een geschil); 1910-07-31 Eintracht Gladbach (OCR "B—2");
    1911-08-27 Eintracht Gladbach; 1912-06-02 Borussia Gladbach (VVV won "4-?"); 1913-05-18 Helmond. Aanvullen kan met de bondsbladen of Dave's knipsels.
  - **Eerste wedstrijd op het nieuwe terrein:** VVV–Germania Hilden 9-6-1912 (0-3; NVC 11-6-1912) is wel ingevoerd; de officiële opening was op 21-7-1912 (Ajax).
- Standen en seizoensoverzicht amateurtijd (14-12-2026, vraag van Dave: geen standen en geen begin in het overzicht):
  - **Nieuw:** eindstand 1909-10 (1e klasse Limburgsche Voetbalbond, 5 clubs, 8 duels per club) uit het Limburger Koerier van 7-5-1910: MVV 13, Patronaat 10,
    Concordia 9, VVV 6 (plaats 4 van 5), HBS 2. Klopt met de tussenstanden van 12-4 en 21-4 en met de goaltotalen (95-95). Staat nu in `standen`.
  - **Wel een bondscompetitie, geen eindstand gevonden:** 1906-07 (Brabantsche Voetbalbond, 2e klasse; VVV kampioen) en 1910-11 (1e klasse LVB, 6 clubs; laatste stand die we hebben is 11-2-1911: Concordia 8 gesp.,
    VVV 8 gesp. 11 punten). Voor 1910-11 staat VVV zelf op 10 competitieduels, 6-1-3, 30-20, 13 punten; de uitslagen van de andere clubs in maart-mei 1911 ontbreken in Delpher
    (Limburger Koerier maart-juni 1911 nauwelijks doorzoekbaar). Tip: bondsorgaan of knipsels van Dave.
  - **Geen competitie, dus geen stand:** 1904-05, 1905-06, 1907-08 en 1908-09 (alleen vriendschappelijke duels en toernooien).
  - **Oprichtingsseizoen en 1903-04:** VVV is opgericht op 7-2-1903, maar er is geen duel gevonden vóór 14-5-1905. `build_stats.py` maakt seizoenen alleen uit duels, daarom beginnen de seizoenen
    in `stats.json` pas bij 1904-05. Wil Dave 1902-03 en 1903-04 ook in het overzicht (zonder duels, met tekst), dan is dat een aanpassing van chat C.
- Bronnen getest 1907-1913:
  - Delpher kranten (KB SRU, DDD_artikel): Nieuwe Venlosche Courant en Limburger Koerier zijn de hoofdbronnen; per week is er één verslag in de NVC (rubriek "Sport" of "Sport en Spel").
    Venloosche Courant alleen 1907-08. Het Venloosch Nieuwsblad bestaat voor deze jaren niet meer in Delpher. Andere kranten (Zuid-Willemsvaart, Peel- en Kempenbode, De Tijd, Het Nieuws van den Dag):
    alleen losse treffers voor andere clubs.
  - Delpher tijdschrift Sportkroniek (DTS_document, 15 afleveringen 1906-1913 doorzocht via de pagina-OCR): niets over VVV Venlo (treffers zijn de Amsterdamse V.V.V.). De stand 2e klasse Zuid B van 15-4-1913 was al bekend.
  - Het Sportblad en Officiële mededeelingen NVB: niet uitputtend doorzocht; kunnen standen en beslissingen over uitgestelde wedstrijden bevatten.
  - voetbalarchieven.nl, RSSSF, archief.venlo.nl: nog steeds 403 van de proxy; niet opnieuw geprobeerd.
- Werklijst amateurtijd in `docs/SEIZOENSTATUS.md` (meeste winst eerst). Het profvoetbal gaat voor.
- Seizoenen zonder stand: 1911-13, 1914-15 en 1922-23 t/m 1943-44 (zie `DATAMODEL.md`, *Stand*).
- Blok 1936-1938:
  - **Drie Hegers (vraag aan Dave).** In 1937-38 spelen Jan Heger, de jonge voorhoedespeler
    Sef/Sjef Heger (de NVC schrijft ook "Jos. Heger"; nu ingevoerd als "Sef Heger") en de oudere
    linkshalf "S. Heger", die op 15-8-1937 afscheid nam maar nog invalt (de NVC noemt hem bij
    VVV–Wilhelmina 7-11-1937 "Mondje"/"M. Heger", oud-aanvoerder). Die laatste staat nog niet in
    `spelers`, net als elke "Heger"/"J. Heger" zonder duidelijke voornaam (staan in `genoemd`).
    Graag: de juiste naam van S./M. Heger, en of "Sef Heger" de goede naam is.
    **Deels opgelost (11-12-2026):** volgens Dave is de oudere linkshalf dezelfde als S. Heger uit 1926-27. Hij staat
    nu als "S. Heger" in de opstelling bij PSV–VVV 15-8-1937 (afscheid; samen met doelpuntenmaker Bouten), ESV–VVV
    17-10-1937, VVV–Wilhelmina 7-11-1937 en Helmondia–VVV 14-11-1937. Open: zijn voornaam (S.? "Mondje" is een bijnaam,
    de NVC schrijft ook "M. Heger"); de rechtshalf "Heger" bij Picus–VVV (3-10-1937) en de half bij VVV–De Baronie
    (25-10-1936) blijven in `genoemd`, omdat de bron de man niet aanwijst.
    **Bevestigd (11-12-2026):** S. Heger en Sef Heger zijn twee verschillende spelers (staan samen in de opstelling
    van 17-10 en 7-11-1937). Nog open: de voornamen van S./"Mondje" Heger en of "Sef" (ook "Sjef"/"Jos.") de goede naam is.
  - 1936-37: geen enkel duel heeft een opstelling. Bij VVV–De Baronie (25-10-1936) spelen twee
    Hegers (half en voorhoede). Waarschijnlijk is de half de oudere S./M. Heger (zie hierboven) en
    de voorhoedespeler Jan of Sef Heger. Dat staat niet vast, dus `spelers` blijft leeg.
  - 1937-38, twijfelgevallen:
    - VVV–Wilhelmina 7-11: de NVC geeft de 5-2 aan Jans, de Limburger Koerier aan Holthuyzen
      (Jans ingevoerd).
    - VVV–ESV 26-12: de makers wijken per krant af (NVC gevolgd, verschil in de notitie).
    - Onvolledig: VVV–Tegelen 19-9 (OCR slecht, alleen makers in de notitie), Tivoli–VVV en
      TSC–VVV (makers alleen als positie), VVV–Helmondia 20-2 (geen verslag gevonden).
      Knipsels uit het Noord-Limburgs Dagblad kunnen dit aanvullen.
    - Het oefenduel PSV–VVV in Eindhoven (eind augustus 1937) en mogelijke oefenduels in het
      voorjaar van 1938 zijn nog niet gevonden.
    - Spellingen in de bronnen: Everaerts/Everaerdts/Everaets/Everarts, Grosveld/Grosfeld(t),
      Holthuysen/Holthuyzen/Holthuijzen. In `spelers` staat steeds één naam.
    - Doelman Weber (oefenduel PSV) staat nu in `spelers` (besluit Dave 14-12-2026).
  - Spellingvarianten in dit blok: Grosfeld/Grosveld, Van der Horst/v.d. Horst,
    Holthuysen/Holthuijzen. In `spelers` steeds de bestaande naam gebruiken.
- Blok 1910-1911 (twijfelgevallen; boeken/knipsels kunnen dit beslechten):
  - **Van Gasselts (vraag aan Dave).** De bronnen noemen M. van Gasselt, Ch./Chr. van Gasselt,
    "v. Gasselt sr." en "v. Gasselt jr."; vaak staan er twee of drie Van Gasselts in één opstelling.
    Alleen M. en Chr. (met voorletter, Union–VVV 5-2-1911) staan in `spelers`; sr./jr. en elke
    "v. Gasselt" zonder voorletter staan in `genoemd`. Graag: wie zijn sr. en jr.?
  - **Paes:** Fr. Paes (back, ook in het Noord-Limburgse elftal) is ingevoerd als "Fr. Paes". Er zijn ook
    H. Paes (nieuw lid nov. 1910) en "Paes jr." Of "Paes" uit 1913 en 1922-23 dezelfde is als Fr. Paes, is
    onbekend (nu twee personen).
  - **Dielen:** de bond noemt een L. Dielen, de verslagen en het Noord-Limburgse elftal een W. Dielen
    (mogelijk een OCR-fout). Ingevoerd als "Dielen".
  - **Faessen** (H. Faessen, oudste speler) staat los van "Faassen" (1922-23) en "Pierre Faessen".
  - **"Wielke"** is een bijnaam van een doelpuntenmaker (3 duels); de speler is niet geïdentificeerd.
  - **Wilhelmina–VVV 13-11-1910 (2-1):** het protest van VVV tegen een afgekeurd doelpunt werd op
    8-4-1911 toegewezen. Niet gevonden of het doelpunt alsnog telde (2-2) of dat er werd overgespeeld.
  - **Concordia–VVV 12-2-1911 (10-3):** ruststand 6-2 volgens de NVC, 5-1 volgens de Limburger
    Koerier (niet ingevuld).
  - **Scheidsrechter VVV–Concordia 9-10-1910:** OCR "Nedoikorver", vermoedelijk Nederkoorn (niet
    ingevuld).
  - **Datums afgeleid:** NEC–VVV (26-3-1911), de paasduels 16 en 17-4-1911, VVV–Kleve (28-5-1911).
  - **Niet ingevoerd:** een gecombineerd VVV-elftal tegen SV Victoria Duisburg op 23-4-1911 (geen
    uitslag gevonden) en VVV 2 (versterkt) – Kleve 2 op 14-5-1911 (4-3, tweede elftal).
  - **Eindstand 1e klasse LVB 1910-11 ontbreekt** (voetbalarchieven.nl begint bij 1911-12). Tussenstanden
    staan in de bronnen (o.a. Limburger Koerier 14-2-1911). Een eindstand kan uit "75 jaar V.V.V. '03"
    komen.
  - Gevonden buiten het blok (1909-10): VVV – SV Gelsenkirchen 5-2 op 3-7-1910 (Limburger Koerier
    5-7-1910), en een eerdere 0-5-nederlaag in Gelsenkirchen.

- Blok Promotie 1944 en oorlogsjaren (14-12-2026), via RSSSF, voetbalarchieven.nl, Voetbalkroniek en krantenzoekresultaten
  (Delpher-SRU was niet bereikbaar, dus Delpher-sleutels en OCR zijn niet allemaal gecontroleerd):
  - 8 duels in de promotiecompetitie 1e klasse Zuid ingevoerd (26-3 t/m 28-5-1944: Sittardsche Boys, TSC, Goes,
    Limburgia, elk thuis en uit; VVV werd 3e met 10 punten, 21-12). Ze zijn `tp: "A"`, `c: "P"`; 2 duels
    (2-4 en 6-5) hebben één bron (RSSSF).
  - `pipeline/nacompetitie.json` 1943-1944: twee groepen, de beslissingswedstrijden tegen De Valk (`finale`) en de
    poule met alle 20 uitslagen; de berekende stand klopt met Dagblad Noord-Holland 30-5-1944. Label van de twee
    De Valk-duels is nu "Beslissingswedstrijden 2e klasse C".
  - Seizoen 1944-45: VVV speelde geen officiële duels (Geel-Bruin–VVV 3-9-1944 uitgesteld, competitie stilgelegd,
    voetbal verboden); tijdlijn-gebeurtenis 1944-09 toegevoegd.
  - 4-11-1945 VVV–Roermond 0-2: gespeeld op De Kraal in Venlo (`plaats`), eerste officiële duel na de oorlog;
    gebeurtenis in `tijdlijn.json`. venlonaren.net noemt het een vriendschappelijk duel, RSSSF en voetbalarchieven.nl
    een competitieduel (staat in de `note`).
  - Nog open: VVV–Kolping SDW 11-0 (thuis, 1943-44) ontbreekt; `node test.js` en `test_claude.js` niet gedraaid.

- Blok Promotiecompetitie 1942 (14-12-2026), via RSSSF en de krantenbronnen bij de vijf duels:
  - `pipeline/nacompetitie.json` 1941-1942: groep A (Helmond, Baronie-DNL, Vlissingen), groep B (Maurits, VVV,
    Bleijerheide; alle drie 4 punten, Maurits eerste op doelgemiddelde), beslissingsronde en finale (Helmond–Maurits
    1-5, Roermond); de berekende standen kloppen met RSSSF. Maurits promoveerde, VVV bleef in de 2e klasse C.
  - De vijf VVV-duels heten nu "Promotiecompetitie naar de 1e klasse Zuid"; de twee Maurits-duels zijn met een datum
    als 5e element gekoppeld (zie DATAMODEL). Tijdlijn 8-4-1942: krant meldde de promotie al na het kampioenschap.
  - Nog open: datum en speelplaats van de duels zonder VVV (alleen RSSSF); de krantenbron van 8-4-1942 is als
    "Venlosche Courant" opgenomen (exacte krantennaam en pagina bevestigen).

- Blok 1938-1944 (twijfelgevallen; boeken en knipsels kunnen dit beslechten):
  - **1942-43: doelpuntensom 51-15, eindstand zegt 50-15.** Een uitslag in de tweede seizoenshelft
    (of Tivoli–VVV 25-10-1942, 3-6) is waarschijnlijk één doelpunt te hoog gelezen door OCR.
  - **1943-44: VVV–Kolping SDW (thuis) ontbreekt.** Uit de eindstand (14-4-0, 73-20) volgt een
    thuisoverwinning van 11-0, maar de datum en uitslag zijn niet in een krant teruggevonden; niet
    ingevoerd.
  - **1943-44: VVV–Helmondia 28-11-1943** is 5-3 (meerderheid van de bronnen, besluit Dave 13-12-2026); de 6-3 uit de
    Nieuwe Venlosche Courant van 30-11-1943 staat als verschil bij de bronnen (`wedstrijd_bronnen.json`). Opgelost.
  - **Promotie 1944:** De Valk–VVV 12-3-1944 (4-2 voor VVV) en VVV–De Valk 19-3-1944 (3-1) zijn ingevoerd.
    Tegenspraak (staat ook in de `note` van het duel): De Telegraaf meldt 2-1 (rust 1-1) voor het eerste duel,
    voetbalarchieven.nl noemt "3-1 en 4-1"; De Zuid-Willemsvaart en de Nieuwe Venlosche Courant melden 2-4 uit.
    De 8 groepsduels daarna zijn ingevoerd (zie blok Promotie 1944 hieronder). Onzeker blijft de exacte datum van
    VVV–TSC 4-1 (2-4-1944, afgeleid; ook 10-4 is mogelijk, één bron: RSSSF) en van VVV–Sittardsche Boys 2-2
    (28-5-1944, pinksterweekend; 28 of 29 mei).
  - **Beker 1943 (NVB):** Roermond–VVV 2-2 (7-3-1943), SVB–VVV 2-3 (4-4) en VVV–Wit-Zwart 3-2 (11-4) zijn
    in kranten gezien maar niet ingevoerd (herhaling tegen Roermond niet opgezocht); "VVV–Wit Zwart 2-3"
    (30-5-1943) is onduidelijk.
  - **Oefenduels/toernooien niet ingevoerd:** o.a. VOS–VVV 2-5 (LVB-schild, sept. 1938), VVV–Willem I 6-0
    en VVV–Helmond 2-1 (mei 1939), VVV–MVV 1-0 (27-8-1939), Nijmegen–VVV 6-6 (sept. 1939), VVV–Helmond 2-4
    (juni 1940), VVV–Bleijerheide 2-3 (aug. 1940), VVV–Helmondia 3-3 (7-9-1941), Helmondia–VVV 2-0
    (14-9-1941), WSV–VVV 4-6 en VVV–Bredasche Boys 7-6 (okt. 1942).
  - **1940-41:** Kimbria–VVV (8-12-1940) werd uitgesteld en is op 6-4-1941 gespeeld; Wilhelmina (Weert)
    – VVV 22-9-1940 is competitie, geen oefenduel. De bij `plaats` onbekende uitduels hebben geen speelplaats.
  - **Opstellingen en doelpuntenmakers** van 1938-44 ontbreken (alleen uitslagen); namen als Heger,
    Holthuysen/Holthuijzen, Grosveld/Grosfeld, van Leersum, Tusveld en Weber moeten bij invoer tegen
    de bestaande spelers worden gecontroleerd. De promotie 1942 staat nu in `nacompetitie.json` (zie blok Promotiecompetitie 1942).

- Blok 1927-1930 (aanvullingen; knipsels en boeken kunnen dit beslechten):
  - **Opstellingen** ontbreken bij alle competitieduels (alleen uitslag, scoreverloop en soms namen in de notitie);
    alleen bij Heerlen Sport–VVV (15-4-1928) staat de opstelling erin. Daar zijn maar twee van de drie VVV-doelpunten aan
    een speler toe te wijzen (Vallen, Tax); het derde (na een actie van Brüll) heeft geen maker, daarom staat dit duel in
    `docs/CONTROLE.md` onder "doelpunten in de opstelling kloppen niet met de uitslag". "Tax" komt uit het OCR-verslag;
    Alberts, Laumen, Veroliemeulen en Maquiné zijn nieuwe namen in het amateurblok.
  - **Namen uit OCR:** Driessen ("Duissen"), A. Nagtzaem, Van Stiphout, Julicher, Stikkelbroek (bij VOS; in 1928 als doelman,
    in 1929 als doelpuntenmaker) en "de oudste Heger" (welke Heger is niet vastgelegd). Scheidsrechters staan zoals de krant
    ze noemt (v.d. Dungen, v.d. Hove); P. Straus, H.W.J. Colen en J.A. Plasmeijer komen uit het programma.
  - **Van de Perre en Heger** gingen begin 1928 naar Staatsmijn Emma (verslag VVV–Tegelen 29-1-1928); Van de Perre ontbrak
    ook in de verslagen van 16-9-1928 en 24-3-1929 en speelde in 1929-30 weer mee. Dit staat alleen in de notities; de
    seizoenselftallen zijn niet aangepast.
  - **Rode kaart:** Pannemans werd op 14-10-1928 (VVV–Sittard 6-1) na een trap uit het veld gestuurd; staat alleen in de notitie.
  - **Toeschouwers** staan alleen in de notities (Tegelen 29-1-1928 ca. 3000, Tegelen 24-3-1929 ca. 2800, De Valk 8-12-1929 ruim
    1000), want het amateurblok geeft `a` niet door (zie hieronder).
  - **HEC–VVV 3-3 (31-3-1929, gestaakt):** reden niet gevonden; een verslag uit een Waalwijkse of Tilburgse krant van 1-4-1929
    kan de reden aanvullen en zeggen of de 3-3 bij de staking al telde.
  - **Oefenduels niet ingevoerd** (alleen Limburger Koerier, één bron): RFC–VVV 3-1 en VVV–RFC 3-2 (zomer 1927), VVV–Quick
    (Nijmegen) 2-7 (circa 23-8-1927), het Heidsieck-toernooi in Tilburg (mei 1928; "ADO–VVV 4-1", onduidelijk of het VVV Venlo
    is). De zomerprogramma's van 1928 en 1929 en overige vriendschappelijke duels zijn niet doorzocht.
  - **Bekerduels:** van Eindhoven–VVV (22-4-1928) en Palemig–VVV (30-3-1930) is alleen de uitslag uit lijsten bekend (geen verslag
    gelezen); de ronde van het Eindhoven-duel is niet vastgesteld.
  - Noord-Limburgs Dagblad staat niet in Delpher; verslagen daaruit (vooral voor de volgorde van doelpunten en opstellingen)
    kunnen de gegevens van dit blok aanvullen of corrigeren.

**Klaar voor andere chat**
- **Afgehandeld door B in opdracht van Dave (15-12-2026), buiten het eigen terrein:**
  - **C, `build_stats.py`:** `lidwoord()` geeft nu ook "het" bij een prijs op "toernooi" (tijdlijn: "VVV wint het MGS-toernooi").
    Spelers met alleen niet-officiële duels krijgen nu een blok in `stats.json` → `spelers` met `naam`, `eerste_wedstrijd`,
    `carriere` (`overig`) en het nieuwe veld `alleen_niet_officieel: true`, zonder `betaald`/`amateur`/`totaal` (10 spelers, o.a.
    Beb Bakhuys, Huskens, Gaal). `DATAMODEL.md` bijgewerkt. Daarmee is ook het oudere punt hieronder afgehandeld.
  - **A, `build_data.py`:** het amateurblok zet `een_bron` nu ook als de brondata `een_bron: true` of status `één bron` hebben,
    niet alleen bij minder dan twee bronregels (o.a. VVV–Sittard 30-1-1938, VOS-bokaal 1938, MGS-toernooi en Longa 1939; 290
    amateurduels met markering). `DATAMODEL.md` bijgewerkt. De twee oudere `een_bron`-punten hieronder zijn daarmee afgehandeld.
  - **D, `pipeline/test_claude.js`:** de twee vaste verwachtingen (Nass "overig apart", zoeken op "LVB wisselbeker") lezen het
    aantal nu uit `stats.json`/`data.json`. Resultaat 259/260; alleen de al bestaande trainertest faalt nog.
- **E / A, VVV – Southall 10-6-1946 (14-12-2026):** het duel staat nu in `amateur/wedstrijden.json` (status
  `uitslag ontbreekt`, dus nog niet in `data.json`). Zodra de uitslag erin staat: E kan de vijf foto's (b0560 e.v.,
  nu alleen gekoppeld aan seizoen 1945-1946) aan de wedstrijd `1946-06-10` koppelen en het punt uit "Duels die
  (nog) niet in onze data staan" in `GEMEENTEARCHIEF.md` halen; A het punt 16(b) in `ONDERZOEK.md` bijwerken
  (voor de amateurtijd is één bron genoeg, een tweede bron is niet nodig).
- **A/C, `personen_ids.tsv` (blok 1927-1930, 14-12-2026):** `build.py` heeft de nieuwe spelers Laumen, Maquiné en Veroliemeulen
  toegevoegd (alleen aanvullingen). Of ze al in een ander blok onder een andere spelling staan, is niet nagegaan.
- **C, `build_controle.py`:** de bekerwedstrijd Heerlen Sport–VVV (15-4-1928) staat onder "doelpunten in de opstelling kloppen niet
  met de uitslag" omdat de maker van het derde doelpunt niet bekend is. Een manier om "maker onbekend" aan te geven zou die
  melding kunnen onderdrukken.
- **A, `build_data.py`, geboortedatum via voorletter (11-12-2026):** Wiel Heger (`wiel-heger`, alleen amateurduels
  najaar 1954) krijgt in `data.json` de geboorte- en sterfdatum van Willy Heger (1928-08-26 / 2004-06-21). Oorzaak: de
  terugval in het blok *overlijdensdata spelers* koppelt bij een speler zonder geboortedatum op achternaam + eerste
  letter van de voornaam (Heger + W) aan de Wikidata-regel van Willy Heger. Het zijn twee personen (Willy Heger sr. en
  de jonge Wiel Heger, bevestigd door Dave). Voorstel: die terugval niet gebruiken als een andere speler in `plist`
  exact de naam uit de bron heeft (hier "Willy Heger"), of een uitzonderingenlijst. Controleer ook andere spelers met
  dezelfde achternaam en voorletter.
- **A/C, Delpher-link bij amateurbronnen:** bronnen in `amateur/wedstrijden.json` hebben nu soms een `url`
  (Delpher-link, o.a. alle duels uit 1905). Het amateurblok in `build_data.py` geeft alleen "krant + datum"
  door. Voorstel: de `url` meegeven in `bronnen`/`bronnenlijst`, zodat de site naar het krantenartikel kan
  linken (veld in `DATAMODEL.md` door C).
- **A (Data-prof), `build_data.py`:** het amateurblok zet `een_bron` alleen als er minder dan
  twee bronregels zijn. VVV–Sittard (30-1-1938) heeft in de brondata `een_bron: true`, maar twee
  regels uit dezelfde krant (aankondiging + verslag), en krijgt op de site dus geen markering.
  Voorstel: neem `een_bron` uit de brondata over als die is gezet.
- **A/C, stadion bij amateurduels:** het amateurblok geeft alleen `plaats` door. Het stadion
  (bijv. De Kraal, dat in notities wordt genoemd) kan nu niet als `st`/`stadion` worden opgenomen.
  Graag een veld in `DATAMODEL.md` (C) en het doorgeven in `build_data.py` (A).
- **A, toeschouwers bij amateurduels:** het amateurblok in `build_data.py` geeft `a` niet door.
  Bij De Valk–VVV (13-3-1938, ca. 7500) en VVV–De Valk (21-11-1937, ca. 3000) staat het aantal
  nu alleen in de notitie. Voorstel: `a` uit de brondata overnemen.
- **D, carrière per seizoen (vraag Dave 10-12-2026):** in `site/claude/` toont "Carrière per
  seizoen" alleen het betaald voetbal (amateurduels krijgen in `prepMetAmateur` `cnt=false`); de
  amateurseizoenen staan in het aparte blok "Amateurtijd" lager op de spelerspagina. De data zijn
  compleet (`stats.json` → `spelers[id].amateur.seizoenen`, duels met `tp: "A"` in `data.json`).
  Wens: amateurseizoenen ook in de seizoenstabel tonen, gemarkeerd als amateurtijd, zonder dat ze
  meetellen in de profcijfers.
- **C, `build_controle.py`:** bij "laatste stand in het scoreverloop is niet de eindstand" sorteert het
  script de doelpunten op minuut, met een onbekende minuut als 0. Bij een scoreverloop waarin alleen
  sommige doelpunten een minuut hebben, geeft dat een valse melding (nu bij Concordia–VVV 21-5-1911:
  1-0 na 5 minuten, de andere twee zonder minuut). Voorstel: de volgorde van `ev` aanhouden als niet elk
  doelpunt een minuut heeft.
- **A/C, degradatiecompetitie 1914 (blok 1913-1914):** B heeft in `pipeline/nacompetitie.json` het seizoen
  1913-1914 toegevoegd (alleen brondata, zelfde vorm als 1922-1923). Voor C: `DATAMODEL.md` noemt bij
  `nacompetitie` nog "11 seizoenen"; het zijn er nu 13 (twee uit de amateurtijd). Voor D: de naam is
  "Degradatiecompetitie 1914", geen promotiecompetitie; controleren of de weergave dat goed toont.
- **C, `build_controle.py` (aanvulling op het punt hieronder):** door de sortering met een onbekende minuut als 0
  staan nu ook 1913-10-19, 1913-11-23, 1914-03-01 en 1914-04-19 onterecht onder "scoreverloop onvolledig of
  tegenstrijdig" (de volgorde in `ev` klopt).
- **A, toeschouwers amateurduels (aanvulling):** ook GSC–VVV (10-5-1914, ca. 1200) en VVV–Alemannia (24-8-1913,
  ca. 1500) hebben het aantal alleen in de notitie.
- **A, `build_data.py` (nacompetitie, blok 1926-1927):** de koppeling van P-duels zet `_m['d']` in `wedstrijden`, terwijl
  de site een tweede duel op dezelfde dag als `<datum>-2` kent. Op 8-5-1927 speelde VVV zowel NOAD–VVV (beker) als
  VVV–Bleijerheide (promotie); B heeft dat opgelost door de volgorde in de brondata, maar het blijft kwetsbaar. Voorstel:
  bij de nacompetitie de wedstrijd-ID (met `-2`) gebruiken.
- **A, toeschouwers amateurduels (aanvulling 1926-27):** ook Tegelen–VVV (16-1-1927, ca. 2000), Helmond–VVV (13-2-1927,
  ca. 2500) en Longa–VVV (10-4-1927, bijna 3500) hebben het aantal alleen in de notitie.
- **C, promotiecompetitie 1933 (blok 1931-1935):** `pipeline/nacompetitie.json` heeft nu ook het seizoen 1932-1933. Er
  staan nu 14 seizoenen in, drie uit de amateurtijd plus 1913-1914. `DATAMODEL.md` noemt nog "11 seizoenen".
- **B zelf / C, `scripts/merge_voetbalarchieven.py`:** het bekerduel VVV–Stein (1935-36) heeft nu de datum 13-10-1935.
  Bij voetbalarchieven.nl staat het zonder datum. Het script herkent bestaande duels aan (datum, tegenstander). Een nieuwe run
  zou dit duel dus opnieuw toevoegen, met status "datum ontbreekt". Nog niet aangepast; let erop bij een nieuwe run.
  **→ C, klaar (14-12-2026):** het script herkent een bestaand duel nu ook zonder datum (seizoen + soort + thuis/uit +
  tegenstander + uitslag) en bij dezelfde datum met een andere clubnaam (datum + soort + thuis/uit + uitslag). Proefrun: VVV–Stein
  en vijf bekerduels uit 1927/1938 (o.a. Fortuna/Fortuna (Vlaardingen), Maurits/Staatsmijn Maurits) komen niet meer dubbel; 0 nieuwe duels.
- **C, niveau 1910-1911:** VVV speelde dit seizoen in de 1e klasse van de Limburgsche Voetbalbond, niet
  in de NVB. Zodra B de eindstand in `standen` zet, is mogelijk een niveaulabel voor regionale bonden
  nodig (ook voor de Brabantsche Voetbalbond in 1905-06).
- **B, `nacompetitie.json` / `build_data.py` (promotie 1942):** 1943-44 staat erin (alleen de twee duels met De Valk,
  `finale: true`, dus zonder stand). De vijf duels van 1942 (Maurits, Bleijerheide; `c: "P"`) staan wel in
  `wedstrijden.json` maar nog niet in `nacompetitie.json`: VVV speelde twee keer uit bij Maurits (10-5 en 24-6, de
  beslissing in Roermond), en de koppeling in `build_data.py` (regel ~1535, op thuis/uit + tegenstander) vindt dan twee
  duels. Voorstel: een optioneel vijfde element (datum) in `uitslagen` om te kiezen als er meer dan één treffer is.
  **→ C, klaar (14-12-2026):** een uitslag in `nacompetitie.json` mag nu een 5e element `"JJJJ-MM-DD"` hebben
  (bijv. `["Maurits", "VVV", 1, 2, "1942-05-10"]` en `["Maurits", "VVV", 0, 0, "1942-06-24"]`). Alleen nodig bij meer
  treffers; zonder datum komt er dan de melding "meer eigen duels … geef de datum als 5e element". Getest met de vijf
  duels van 1942: alle vijf gekoppeld. **B:** 1941-1942 kan nu in `nacompetitie.json`. Zie DATAMODEL (`nacompetitie`).
- **D, `pipeline/test_claude.js` (blok 1937-38, 14-12-2026):** twee vaste verwachtingen passen niet meer bij de aangevulde data,
  waardoor het resultaat 258/260 is. De data zelf kloppen:
  - regel 72, Gijs Nass: "2 duels (LVB-wisselschild)". Nass heeft nu ook niet-officiële duels in 1936-37 (Juliana) en 1937-38
    (oefenduel VOS, VOS-bokaal);
  - regel 94, zoeken op "LVB wisselbeker": 4 verwacht, nu 5 (VVV–MGS 5-9-1937 erbij).
- **C, spelers met alleen niet-officiële duels:** `stats.json` → `spelers` geeft geen blok voor spelers zonder officieel duel. Daardoor
  hebben ze geen `carriere` met `overig` en geen `eerste_wedstrijd`. Het gaat nu om 8 spelers, onder wie de nieuwe Beb Bakhuys
  (alleen Juliana en Theole 1937), v. Gasselt, Faassen en Goudt. Voorstel: ook voor hen een blok met alleen `carriere.overig` en
  `eerste_wedstrijd`.
- **C, brondata-status `uitslag ontbreekt`:** nieuw in `amateur/wedstrijden.json` (uitleg in `_uitleg`). `build_data.py` laat zo'n duel al
  weg, omdat alleen `één bron` en `bevestigd` meegaan. Graag in `DATAMODEL.md` (brondata amateurtijd) noemen als dat gewenst is, en
  nagaan of `scripts/merge_voetbalarchieven.py` er niets mee doet (het script kijkt alleen naar `datum ontbreekt`).
- **A, `een_bron` (aanvulling op het bestaande punt):** VVV–Picus (29-5-1938) heeft in de brondata `een_bron: true`, maar meer
  bronregels (aankondiging uit een andere krant). Daardoor krijgt het duel op de site geen markering. VVV–Tegelen (26-5-1938) heeft
  hetzelfde: aankondiging plus verslag. (PSV–VVV 21-8-1937 is afgehandeld: de uitslag staat nu in twee verslagen, status
  `bevestigd`.)

## C – Schema & automatisering

**Af**
- `DATAMODEL.md` (fmt 2), `UPDATE.md` als enige updateprocedure, en de controle bij elke push
  (`pages.yml`, `scripts/check.py`).
- Workflows voor de beelden-inbox (elke nacht), OneDrive, Gemeentearchief, Nationaal Archief,
  Wikipedia, RSSSF en het beheerscherm.
- Verwijzing naar `docs/AFSPRAKEN.md` in `CLAUDE.md`, `AGENTS.md` en `README.md` (10-12-2026).
- **C beheert alle afgeleide waarden** (besluit 10-12-2026, in AFSPRAKEN.md): `build_stats.py` →
  `stats.json`, nieuw `build_week.py` → `week.json`, nieuw `stadions.py`. Frontends rekenen niets
  meer zelf uit.
- **Stadion per wedstrijd definitief** (10-12-2026): bronbestand `pipeline/stadions.json` (register,
  thuisstadions per periode, afwijkende speelplaatsen), afleiding in `stadions.py`, uitvoer in
  `stats.json` → `stadions` en `stadion_per_wedstrijd`. Gevuld: De Kraal (t/m 6-2-1972), De Koel
  (vanaf 19-3-1972, met de sponsornamen Seacon/Covebo per jaar) en de 13 stadions bij Sportclub
  Venlo '54. Stand: 1978 duels met stadion; 1406 officiële profduels nog zonder (uitduels).
- **Jubilea en mijlpalen in de pipeline** (10-12-2026): `site/week.json` met jubilea (8 weken
  vooruit), mijlpalen bij de komende duels, deze week in de geschiedenis, weetjes, volgende wedstrijd
  en `achterstand` (gespeelde duels uit het programma die nog niet in data.json staan). Telt alleen
  officiële profduels, persoonlijk alleen huidige selectie en trainer. De oude frontendcode telde
  ook amateurduels en type `O` mee.
- **Debuut, afscheid en eerste doelpunt uitgebreid** (10-12-2026, akkoord Dave): bij debuut en
  afscheid nu `rol`, `erin`/`eruit` (ontleed uit de wisselcode), `goals` en `leeftijd`; bij het eerste
  doelpunt `leeftijd` en `strafschop`; nieuw `eerste_per_type` (eerste beker-, Europese en
  play-offwedstrijd) en `records` (jongste/oudste debutanten, oudste spelers, jongste
  doelpuntenmakers). `week.json` haalt de leeftijdsweetjes nu uit `records`. DATAMODEL beschrijft
  ook de wisselcode in `lu[5]` correct (was: "wisselminuut").
- `pages.yml`: publiceert niet als `stats.json` niet klopt met `build_stats.py`; bouwt `week.json`
  bij elke publicatie en elke maandag om 04:23 UTC. `check.py` controleert stats.json en week.json.

- **Delpher-afspraken** staan nu in `AFSPRAKEN.md` (*Bronnen → Delpher (via de shell)*), getest
  op 10-12-2026: de SRU-API van de KB werkt vanuit de shell. Data-chats mogen Delpher zo gebruiken.

- **Tijdlijn over beide tijdperken** (10-12-2026, akkoord Dave): 151 momenten in `stats.json` →
  `tijdlijn` (was 66, alleen betaald voetbal). Erbij: oprichting en vroege geschiedenis en de
  lustra (uit `oprichting`, met leesbare bronnen), promotie/degradatie en kampioenschappen in de
  amateurtijd (uit de eindstanden), stadions, het begin van elke trainersperiode (ook amateur), en
  de spelers die van de amateurtijd meegingen naar het betaald voetbal. Elk moment heeft `tijdperk`.
  Nieuw bronbestand `pipeline/tijdlijn.json` voor losse gebeurtenissen (met bron).
- **Spelers in beide tijdperken:** `stats.json` → `amateur_en_betaald` en `beide_tijdperken: true`
  per speler. Nu 10 spelers (o.a. Jan Klaassens: 8 amateurduels vanaf 1948, 261 profduels); dat
  aantal groeit met elke opstelling uit de amateurtijd.

- **Clublogo's per seizoen definitief** (10-12-2026, akkoord Dave): `clublogos.json` staat in
  DATAMODEL als vast schema met de regel `van` ≤ seizoen ≤ `tot`, anders `standaard`. `stats.json` →
  `logo_per_seizoen` geeft per seizoen het logo van VVV en van elke tegenstander. `check.py` meldt
  wat er ontbreekt (`dekking.logo`).

- **Wissels in amateurduels** (10-12-2026, op verzoek van B, in opdracht van Dave): in
  `amateur/wedstrijden.json` kunnen nu `invallers` (`{naam, voor?, m?}`) en `uitgevallen`
  (`{naam, m?}`) staan; `build_data.py` zet die om naar `I60`/`U60` in `lu`. Getest met Picus–VVV
  (5-12-1937): Jan Hofstede telt dan als invaller. Schema in DATAMODEL (*Opstelling `lu`*).

- **Toernooien en prijzenkast amateurtijd** (10-12-2026, overdracht van B, besluit in AFSPRAKEN):
  `build_data.py` geeft `soort`, `toernooi` en `prijs` van amateurduels door (LVB-wisselschild,
  Venlo-beker) en de Zilveren Bal 1954 krijgt `tp: "A"`. `stats.json` → `erelijst` heeft nu een veld
  `tijdperk` en bevat ook de 7 amateurkampioenschappen en het LVB-wisselschild 1938. In de tijdlijn
  geldt bij een moment met een wedstrijd het tijdperk van die wedstrijd (Zilveren Bal = A), en het
  is "VVV wint **het** LVB-wisselschild".

- **Geen tellingen in de html-site** (besluit Dave 10-12-2026, in AFSPRAKEN): alles wat de
  frontends zelf telden staat nu in de scripts. `stats.json`: per speler `minuten`, `geel`, `rood`,
  `per_seizoen`, `per_tegenstander`; nieuw `seizoenen`, `ranglijsten` (alle + per niveau, met
  reeksen en trainers), `niveaus`, `totalen`, `minuten_per_wedstrijd`. `week.json` →
  `volgende_wedstrijd.feiten` (weetjes over de tegenstander). Nagerekend tegen de huidige site
  (o.a. 1958-59: 41 duels 20-10-11, 111-71; Frans Swinkels 31.996 minuten). `stats.json` is nu
  3,2 MB (347 kB gecomprimeerd).

- **Beheerscherm automatisch verwerkt** (10-12-2026, besluit Dave: zijn invoer wint): de wachtrij
  gaat bij elke opslag via `beheer-bouwen.yml` door `verwerk_wachtrij.py` naar
  `pipeline/beheer/beheer_data.json`; `build_data.py` past die laag als laatste toe (`beheer_laag.py`).
  Afgewezen items krijgen een reden. De 9 wachtende items zijn verwerkt (w0003–w0011); w0009 en
  w0011 hadden geen bron (`check.py` waarschuwt). Afwijkingen van andere bronnen staan in
  `pipeline/beheer/overschreven.json`. De workflow probeert het bij een gelijktijdige push tot 3 keer.
- **Uitzondering filterlijsten** (besluit Dave 10-12-2026): een frontend mag bij een door de bezoeker
  gefilterde lijst de zichtbare rijen optellen (aantal, W-G-V, doelpunten). In AFSPRAKEN.

- **Getallen die D miste** (10-12-2026): trainers met `per_seizoen`, `periodes` (met `interim`),
  `meest_gebruikt`, `topscorers`, `debutanten`, grootste zege/zwaarste nederlaag; `seizoenen[1954-1955].delen`
  (W-G-V en topscorers per deel); `overlijdensleeftijd`; `week.json` → `club` (jaren sinds de
  oprichting), `tellers` (volgende officiële wedstrijd nr., doelpunt nr. …) en `jarigen`.
- **Besluiten Dave 10-12-2026:** jarig deze week voor iedereen; persoonlijke jubilea/mijlpalen alleen
  huidige selectie en staf; jeugdploegen krijgen het logo van de moederclub (in `logo_per_seizoen`;
  nu nog 87 tegenstanders zonder logo). In AFSPRAKEN en CLAUDE.md.
- Werkaantekeningen in `stadions.json` staan nu in een apart veld `open` (niet op de site).

- **Speelduur per wedstrijd** (10-12-2026, besluit Dave): velden `duur` (standaard 90) en
  `verlenging` in `data.json`; de speelminuten rekenen ermee, `check.py` meldt minuten na de
  speelduur. Doorgegeven vanuit `amateur/wedstrijden.json`, `knvb_najaar1954.json` (Zilveren Bal) en
  het beheerscherm. Eenmalig in opdracht van Dave ingevuld: `duur: 60` bij de Zilveren Bal 1954
  voorronde t/m halve finale (finale 90).

- **Eerste wedstrijd naast het debuut** (10-12-2026, besluit Dave): `spelers[id].eerste_wedstrijd`
  bij 31 spelers die eerder in een oefen- of toernooiduel speelden (o.a. Zilveren Bal 1954, Sportclub
  Venlo '54 op 14-8-1954). Het debuut blijft het eerste officiële duel. In AFSPRAKEN.

- **Carrière per seizoen compleet** (10-12-2026, besluit Dave): `spelers[id].carriere` met elk seizoen
  waarin iemand in een opstelling staat, ook seizoenen met alleen oefen- of toernooiduels (bijv. Gijs
  Nass 1937-1938, LVB-wisselschild). Officieel en overig apart; de officiële cijfers veranderen niet.

- **Punten voor C uit STATUS afgehandeld** (11-12-2026):
  - `clubnamen[].kleuren` weggehaald (D leest `clubkleuren`). `fmt` blijft 2: beide frontends ontleden
    `data.json` alleen bij `fmt` 2, en geen enkele frontend las het veld; toegelicht in DATAMODEL.
  - `scripts/wikipedia_ophalen.py` ververst het lopende seizoen altijd (optie `--opnieuw` voor alles);
    `wikipedia.yml` haalt het lopende seizoen elke maandag om 03:47 UTC vanzelf op.
  - Stadion bij amateurduels: veld `stadion` in `amateur/wedstrijden.json` wordt doorgegeven en aan het
    stadionregister gekoppeld (DATAMODEL). De Delpher-link stond al in `bronnenlijst[].link`.
  - `build_controle.py`: scoreverloop alleen op minuut sorteren als elk doelpunt een minuut heeft;
    6 valse meldingen weg (1911-05-21, 1913-10-19, 1913-11-23, 1914-03-01, 1914-04-19, 1977-01-16).
  - DATAMODEL `nacompetitie`: geen vast aantal seizoenen meer (al op 10-12-2026).

- **Geboortedatum via voorletter** (11-12-2026, opdracht Dave, melding van B): de terugval in
  `build_data.py` (blok *overlijdensdata spelers*) koppelt niet meer als de bronnaam exact de naam van een
  andere speler is, als de geboortedatum al bij een andere speler met dezelfde achternaam hoort, of als het
  paar in `VOORLETTER_NIET` staat. Wiel Heger heeft daardoor geen datums meer van Willy Heger (ook niet via
  "Wilhelmus J. Heger" bij voetbal.com). Nagekeken: alle 16 paren met dezelfde achternaam en voorletter
  delen verder geen datums; de enige andere terugvalkoppeling op een andere voornaam, Arie de Oude ←
  "Age de Oude" (voetbal.com), klopt (zelfde geboorte- en overlijdensdatum). Log: `VOORLETTER_LOG=1`.

- **Workflows opgeruimd** (12-12-2026, opdracht Dave): van 8 naar 6. `gav-fotos.yml` + `na-fotos.yml` →
  `archieffotos.yml` (keuze archief); `wikipedia.yml` + `rsssf.yml` → `bronnen-ophalen.yml` (keuze bron;
  maandag vanzelf Wikipedia lopend seizoen, daarna volledige bouw). Opslaan via één script
  `scripts/opslaan.sh` met 3 pogingen. `pages.yml` slaat pushes over die alleen `pipeline/`, `docs/`,
  `beheer/` of `.md` raken (minder dubbele runs) en zet de cacheversie over alle jsonbestanden.
  `beheer-bouwen.yml` start bij elke wijziging in `pipeline/` (niet alleen een vaste lijst bestanden).
  Overzicht in `docs/UPDATE.md` (*Workflows*). Ook afgehandeld: omschrijving `alleen` in
  `onedrive-inbox.yml`, `wacht_op_rechten` in `CLAUDE.md` en DATAMODEL, cacheversie (`version.json`).

- **Wedstrijden automatisch invoeren** (12-12-2026, besluit Dave): `wedstrijd-invoeren.yml` +
  `pipeline/wedstrijd_invoeren.py`. Bronnen ESPN (API) en Wikipedia (seizoenspagina); getest welke bronnen
  vanuit GitHub bereikbaar zijn: FotMob (401), Sofascore, voetbal.com/worldfootball en TheSportsDB (403)
  niet. Alleen wat beide gelijk geven gaat als `nieuwe_wedstrijd` in de wachtrij; daarna `beheer-bouwen.yml`.
  Proefrun op VVV–RKC (8-12) gaf exact de opgeslagen gegevens (uitslag, rust, doelpunten, 16 spelers met
  wissels, kaarten); toeschouwers en scheidsrechter stonden maar in één bron. Almere–VVV (11-12): ESPN
  heeft hem, Wikipedia nog niet; de workflow probeert het vanzelf opnieuw. Startscherm: `uitslag_volgt`
  na de aftrap, en het wordt elke ochtend en avond opnieuw gebouwd.
- Almere City–VVV (11-12-2026, 6-2, rust 2-1) eenmalig op verzoek van Dave via de wachtrij ingevoerd (w0012),
  bronnen ESPN + clubsite vvv-venlo.nl (Wikipedia was nog leeg). Uitslag, doelpunten, VVV-opstelling en wissels
  kwamen in beide overeen; minuten van 3 tegengoals verschillen 1–2 min (clubsite gevolgd). Kaarten en
  toeschouwers niet ingevoerd. Schmidt klopt (Dave: hij heet Leon Gino Schmidt; `fn` toegevoegd).
  Toeschouwers 3281 (ESPN) toegevoegd. **Chat A:** vul kaarten aan zodra een tweede bron ze heeft. De workflow slaat deze wedstrijd nu over (staat al in de data).
- **Vaste wedstrijd-ID's** (14-12-2026, akkoord Dave): elk duel heeft nu het veld `wid` in `data.json`
  (DATAMODEL bijgewerkt). Voor dagen met meer dan één duel (nu 11) liggen de ID's vast in
  `pipeline/wedstrijd_ids.json`; `pipeline/wedstrijd_ids.py` vult dat bestand bij de bouw vanzelf aan en
  zet duels van één dag in de volgorde van hun ID. Een bestaand ID verandert dus nooit, ook niet bij een
  andere wedstrijdnaam, een andere volgorde in een bronbestand of een hernoemde tegenstander.
  `nacompetitie`, `extra_competitie` en `seizoen_delen` nemen het ID uit `wid` (eerst: de datum, wat fout
  was bij een tweede duel op een dag); `build_stats.py` en `verwerk_wachtrij.py` lezen `wid`.
  `check.py` geeft een FOUT als een duel op zo'n dag niet in het register staat; `beheer-bouwen.yml`
  commit het register mee. Veldnaam `wid` en niet `id`: beide frontends zetten `m.id` bij het laden op de
  index. Gecontroleerd tegen de bouw van vóór de wijziging: `stats.json`, `week.json`, `beelden.json`,
  `media.json`, `clublogos.json` en `docs/` zijn identiek, `data.json` verschilt alleen door `wid`;
  `check.py` 0 fouten, `node test.js` en `test_claude.js` (260/260) zonder fouten. Nagespeeld in een
  kopie: een tweede duel via de wachtrij op een dag met al een duel krijgt `-2`, geen bestaand ID
  verschuift en een tweede bouw voegt niets toe. `test_upd.js` (oud test-script) is bij de opruiming vervallen.
- **Invoer een uur na afloop** (14-12-2026, opdracht Dave): `pipeline/aftrap.py` is de enige plek met de tijdregels (afloop =
  aanvang + 115 min, invoer = afloop + 60 min); `build_data.py` (fixtures), `build_week.py` ("uitslag volgt") en
  `wedstrijd_invoeren.py` gebruiken het. `wedstrijd-invoeren.yml` heeft nu een poort-job (elk kwartier, alleen `data.json`),
  de invoer-job (alleen als een duel aan de beurt is) en een job voor de aanvangstijden (`scripts/aftrap_ophalen.py` → ESPN →
  `pipeline/aftrap.json` → `fixtures[].t`; een tijd in `fx_override.txt` wint). Gevonden en opgelost: alleen 2 van de 28 duels
  dit seizoen hadden een aanvangstijd in `data.json`, en `build_data.py` zette een duel van een voorbije dag meteen op `af`,
  waarna de automatische invoer het oversloeg als Wikipedia er pas de dag erna bij stond. `af` geldt nu pas 7 dagen na de
  speeldatum; `check.py` meldt een duel zonder tijd binnen 14 dagen en een duel dat te lang niet is ingevoerd. Daarvoor: de
  oude vaste momenten (7 per dag, 2u15 na aftrap met een standaardtijd van 20:00) zijn vervallen.
- **Clubverslag als tweede bron** (14-12-2026, Dave: "club tweede en dan wiki aanvulling"): `wedstrijd_invoeren.py` leest het
  verslag op vvv-venlo.nl/nieuws (`club()`, parser `club_parse()`: kopregel `Thuis – Uit: 6-2 (2-1)`, doelpuntenlijst `minuut. Naam stand`,
  `Opstelling VVV-Venlo:` met wissels) en voert het duel in uit ESPN + clubverslag, zodra de invoertijd er is. Een verslag telt alleen als
  de datum 0-3 dagen na de speeldatum ligt, de tegenstander en thuis/uit kloppen, de stand in de lijst netjes oploopt en de eindstand
  haalt; anders wordt het genegeerd en geldt als vroeger: wachten op Wikipedia. Fase 2 (`aanvulling()`, `aftrap.aanvullend()`): zodra
  Wikipedia het duel heeft, volgt één automatisch item `wedstrijd` met kaarten, scheidsrechter, toeschouwers en de kaarten in de
  opstelling (om het uur, tot 3 dagen na de speeldatum, alleen voor duels die automatisch met het clubverslag zijn ingevoerd;
  Daves eigen invoer wint altijd). `samenvoegen()` is bronnaam-neutraal. Test: `python3 pipeline/test_club.py` (12 controles, geen
  netwerk). **Nog niet live getest**: mijn omgeving komt niet bij vvv-venlo.nl of ESPN; de eerste echte run
  (workflow *Wedstrijd automatisch invoeren*, `datum` + `droog=1`) moet laten zien of de HTML-opbouw van de club-pagina klopt
  (datumregel boven het verslag, `<h1>`, links `/nieuws/<slug>`).
- **Speelminuten bij rood** (14-12-2026, melding Dave: sterretje bleef staan bij spelers met alleen rode kaarten): een speler die rood
  (of een tweede gele) kreeg zonder te worden gewisseld, telde als "minuten onbekend", ook als de minuut van de kaart in `cd` stond.
  `build_stats.speelminuten()` neemt nu de minuut van die kaart (`k` r/yr, `v` 1; blessuretijd 90+2 = 92) als moment van eruit.
  93 spelers hebben daardoor een volledige minutentelling (geen `*` meer in `site/claude`); `stats.json` is het enige bestand dat
  verandert. Nog onbekend omdat de kaartminuut in `cd` ontbreekt: Sandro Calabro (FC Twente, 15-12-2007), Roel en Simon Janssen
  (MVV Maastricht, 13-10-2024) — voor A: kaartminuut aanvullen.
- **`test_claude.js`, twee vaste getallen bijgewerkt** (14-12-2026): na de nieuwe duels van chat B (VOS-bokaal 1938, 8 duels 1937-38)
  gaf Gijs Nass "5 duels (LVB-wisselschild, VOS-bokaal, oefenduel)" bij 1937-1938 en leverde "LVB wisselbeker" 5 in plaats van 4
  zoekresultaten. Het is datagroei, geen fout in `site/claude/`; het testbestand is van D. Bij nieuwe amateurduels kunnen zulke
  vaste aantallen weer verschuiven.
- **Valse verlenging in `speelminuten`** (14-12-2026, melding B/Dave): de notitieterugval gaf bij VVV–Alemannia (24-8-1913) 120 minuten
  omdat `n\.v\.` hoofdletterongevoelig ook "K.N.V.B." vond en "verlenging" ook een verlenging in een ander toernooiduel. Nu telt alleen
  het losse woord "verlenging" (niet na "geen"/"zonder") of het losse "n.v." in kleine letters (`VERLENGING_NOTITIE` in
  `build_stats.py`; `scripts/check.py` gebruikt dezelfde regel; DATAMODEL bijgewerkt). `stats.json` en `data.json` veranderen er niet
  door: B had de vier getroffen duels al op `verlenging: 0` gezet, en de negen duels waar de notitie een echte verlenging noemt blijven op
  30. Blijft de notitie van een duel een verlenging noemen die er niet was (bijv. over een ander duel), zet dan `verlenging: 0` in de brondata.
- **Nagekeken voor E** (14-12-2026): `archieffotos.yml` met de keuze `historie-vvv-venlo` klopt (script, `HS_DROOG`, uitvoer `nieuw`, het
  extra bestand `historie_portretten.json` wordt mee opgeslagen). Het script zet geen link naar historie.vvv-venlo.nl in `catalogus.json`,
  `beelden.json` of `media.json` (0 treffers). Oude punten voor C bij E/F (wedstrijd-ID's, DATAMODEL/CLAUDE.md voor `wacht_op_rechten`,
  tekst van `onedrive-inbox.yml`) waren al gedaan en zijn uit "Klaar voor andere chat" gehaald.
- **Opruiming** (14-12-2026, opdracht Dave): verwijderd uit `pipeline/`: `build2.py`, `gaps.py`, `extract.py`, `espn_match.py`
  (losse analyse-scripts), `test2.js`, `test_chk.js`, `test_live.js`, `test_upd.js` en `pipeline/test/` (testen van het
  uitgeschakelde `updates.json`), `card_ids.json`, `lu_need.json`, `wf_refetch.json`, `tm.tsv`, `hist_A-D.txt`,
  `VVV_historie_controle_aanvullingen.xlsx` (door niets gelezen) en `stats.json` (bijproduct van `compare.py` met dezelfde naam als
  `site/stats.json`). `base_v1.xlsx` (tussenbestand van `build.py`, veranderde bij elke bouw) staat niet meer in git; de workflow
  hoeft het niet meer terug te zetten. Gecontroleerd: `data.json`, `stats.json`, `week.json`, `beelden.json`, `media.json`,
  `clublogos.json` en `docs/` zijn na de opruiming gelijk aan de bouw ervoor.
- **Sponsors** (besluit Dave 14-12-2026): voorlopig niet registreren. `seizoensinfo` blijft "gepland" in
  DATAMODEL; er is niets voor gebouwd.

**Openstaand**
- **Aanvangstijden, twee mechanismen** (14-12-2026): chat A zette `pipeline/aftraptijden.json` neer (twee bronnen per tijd, ook
  19-12 = 16:30); dat gaat voor op mijn ESPN-tijden (`aftrap.json`), die alleen gaten vullen en bij een verschil een "let op" in de bouw
  geven (`build_data.py`, blok "aanvangstijden"). Zo geldt de tweebronnenregel ook voor tijden.
- **Eerste run van `scripts/aftrap_ophalen.py`** (ESPN-aanvangstijden): ESPN is vanuit de werkruimte van Claude niet
  bereikbaar, dus de verwerking is getest op voorbeeldgegevens (UTC → Nederlandse tijd, placeholdertijden, zomer/winter)
  en de koppeling `aftrap.json` → `data.json` → `week.json` met een proefbestand, maar nog niet op echte ESPN-uitvoer.
  Start de workflow *Wedstrijd automatisch invoeren* één keer met de hand (zonder datum, `droog` = 1 om alleen te zien;
  daarna zonder). `aftrap.json` vult dan de duels die `aftraptijden.json` nog mist (bijv. een nieuwe bekerronde).
- **Eerste echte run met het clubverslag** (`club()` / `club_parse()`): getest op nagemaakte verslagen in de opmaak van de twee
  verslagen die ik las (Almere 6-2, RKC 0-3), niet op de live pagina (vvv-venlo.nl is vanuit de werkruimte van Claude niet bereikbaar).
  Controleer na het eerstvolgende duel (19-12-2026) in de uitvoer van de workflow of het verslag is gevonden; zo niet, dan valt de
  invoer terug op wachten op Wikipedia en staat de reden in de log ("clubverslag"). De kopregel, de datumregel boven het verslag en de
  links `/nieuws/<slug>` zijn de punten die kunnen afwijken.
- **Aanvulling met Wikipedia** (fase 2) vult kaarten, scheidsrechter en toeschouwers één keer aan: staat Wikipedia dan nog maar
  half bij, dan komt de rest niet vanzelf meer (Dave of een datachat vult aan, zie de `samenvatting`).
- Uitbreidingen, één voor één met Dave: **personen op teamfoto's** is de volgende (voorstel volgt). Sponsors: voorlopig niet
  (besluit Dave 14-12-2026).
- **Twee frontends** (keuze van Dave): `site/index.html` (ChatGPT) rekent nog zelf (`unpack`, `applyUpdates` is dode code
  sinds `updates.json` uit staat), toont nog geen `week.json` en linkt op 4 plekken naar historie.vvv-venlo.nl (`check.py`
  meldt dat); `site/claude/` doet dat allemaal wel (VERZOEKEN: "site/index.html nog open"). Zolang beide bestaan moet elke
  nieuwe afgeleide waarde twee keer worden aangesloten.

**Klaar voor andere chat**
- **A en B – tweede duel op één dag:** niets bijzonders meer te doen. `build_data.py` legt het ID vast in
  `pipeline/wedstrijd_ids.json`; commit dat bestand mee als je lokaal bouwt (de workflow doet het zelf). De
  volgorde in de brondata doet er niet meer toe: het promotieduel van 8-5-1927 hoeft niet meer vóór het
  bekerduel te staan.
- **D, E en F – wedstrijd-ID (gedaan door C op opdracht van Dave, 14-12-2026):** niemand leidt het ID nog uit de volgorde af;
  allemaal lezen ze `matches[].wid` uit `data.json`. Aangepast: `site/claude/assets/app.js` (`buildIds`; BUILD in
  `site/claude/index.html` is `2026-12-14-1`), `pipeline/build_beelden.py` (`wedstrijd_ids()` roept `wedstrijd_ids.ids_van()`
  aan, ook voor `verwerk_inbox.py`), `pipeline/na_fotos.py`, `scripts/onedrive_beschrijf.py`, `scripts/gemeentearchief_lijst.py`
  en `beheer/beheer.html`. `site/index.html` (ChatGPT) is niet aangeraakt; die gebruikt de plek in `matches` (`m.id`) als wedstrijdverwijzing en dus geen vast ID (zie Openstaand). Nieuwe code:
  gebruik `wid`, leid het niet opnieuw af.
- **A – wedstrijden na de laatste speelronde:** worden voortaan automatisch ingevoerd (zie AFSPRAKEN,
  UPDATE.md). Voer een gespeeld duel niet meer met de hand in, tenzij `week.json` → `achterstand` het na
  een paar dagen nog noemt; vul wel aan wat de automatische invoer openliet (zie de `samenvatting` van het
  wachtrij-item).
- **D – startscherm:** nieuw veld `week.json` → `uitslag_volgt` (afgetrapt, nog niet ingevoerd): toon
  "uitslag volgt" in plaats van het duel als komende wedstrijd. `volgende_wedstrijd` is al het eerste duel
  dat nog niet is afgetrapt.
- **E – workflows:** "Foto's Gemeentearchief Venlo ophalen" en "Foto's Nationaal Archief ophalen" zijn nu
  één workflow, "Archieffoto's ophalen", met een keuze voor het archief. Een proefrun (droog = 1) slaat
  niets meer op (dat deed de oude workflow voor het Gemeentearchief wel). Je punten voor C over
  `onedrive-inbox.yml`, `CLAUDE.md`, `DATAMODEL` (beelden) en de cacheversie zijn afgehandeld.
- **A – Wikipedia/RSSSF:** de workflows heten nu samen "Bronpagina's ophalen" (keuze bron). Na het
  ophalen start de volledige bouw vanzelf, zodat de vergelijking in `CONTROLE.md` bijblijft.
- **A en B – geboortedatum via voorletter:** afgehandeld door C in opdracht van Dave (zie *Af* bij C);
  het punt in het kopje van B kan weg. Een nieuwe uitzondering zet je in `VOORLETTER_NIET` in
  `build_data.py`.
- **A – punten voor C afgehandeld** (zie *Af* bij C): `clubnamen[].kleuren` is weg (ook uit
  `pipeline/clubnamen.json`), de Wikipedia-kopie van het lopende seizoen wordt voortaan elke maandag
  ververst. Je mag de handmatige Wikipedia-regel voor VVV–RKC in `wedstrijd_bronnen.json` laten staan tot
  de kopie is ververst. In `build_data.py` (amateurblok) geeft C nu ook `stadion` door; `a` en `een_bron`
  uit de brondata blijven jouw punt. In `build_controle.py` heeft C de sortering van het scoreverloop
  aangepast (melding van B).
- **B – punten voor C afgehandeld:** stadion bij amateurduels mag nu als `stadion` in de brondata (wordt
  doorgegeven en gekoppeld aan `stadions.json`); de Delpher-link komt al door als `bronnenlijst[].link`;
  de valse meldingen over het scoreverloop zijn weg; de tekst over de nacompetitie in DATAMODEL noemt
  geen aantal meer. Je punten "voor C" kunnen weg.
- **B – nacompetitie in DATAMODEL:** aangepast (geen vast aantal seizoenen meer; 1922-23 staat erbij als
  voorbeeld). Je punt "voor C" hierover kan weg.
- **D – carrière per seizoen:** bouw de tabel uit `spelers[id].carriere` in plaats van uit
  `per_seizoen`: elk seizoen waarin de speler speelde, ook met alleen oefen- of toernooiduels (Gijs
  Nass 1937-1938). Toon `overig` apart (bijv. een kolom of regel "2 toernooiduels (LVB-wisselschild)"),
  niet opgeteld bij de officiële cijfers.
- **D – eerste wedstrijd:** toon `spelers[id].eerste_wedstrijd` (als die er is) naast het debuut,
  bijv. "Eerste wedstrijd: oefenduel 14-8-1954 · officieel debuut: 12-9-1954".
- **A – verlenging vastleggen** (veld `verlenging: 30` in de brondata) bij 10 bekerduels met een
  doelpunt of kaart na de 90e minuut: 1977-11-20 FC Wageningen, 1980-09-07 Heracles, 1988-04-26 Roda
  JC, 1988-11-19 FC Groningen, 1989-12-09 FC Den Bosch, 1992-01-05 Rheden, 1992-02-26 Sparta,
  1993-11-10 NAC, 2012-09-25 Go Ahead Eagles, 2019-10-30 RKSV Groene Ster. De speelminuten leiden het
  nu al af; `check.py` blijft waarschuwen tot het veld er staat.
- **B – speelduur:** je wens is afgehandeld (veld `duur`, zie DATAMODEL); de Zilveren Bal heeft
  `duur: 60` (eenmalig door C, opdracht Dave). Gebruik `duur` voortaan zelf bij amateurduels met een
  afwijkende speelduur; het punt in jouw kopje kan weg.
- **D – speelduur tonen:** bij `duur` ≠ 90 bijv. "Speelduur 2x30"; bij `verlenging` "na verlenging".
- **F – beheerscherm:** invoervakken `duur` en `verlenging` bij een wedstrijd (het verwerkscript
  accepteert ze al: `duur` 10–120, `verlenging` 0–30).
- **D – je lijst "getallen die de frontend nu mist"** is afgehandeld (zie hierboven en DATAMODEL):
  `trainers[].per_seizoen/periodes/meest_gebruikt/topscorers/debutanten/grootste_zege/zwaarste_nederlaag`,
  `seizoenen['1954-1955'].delen`, `overlijdensleeftijd`, `week.json` → `club`, `tellers`, `jarigen`
  (iedereen; bij `overleden` "zou … jaar zijn geworden"). Jeugdploegen hebben nu een logo via
  `logo_per_seizoen`. Je punt in jouw kopje kan weg.
- **A en B – wachtrij:** de wachtrij van het beheerscherm wordt niet meer met de hand verwerkt; dat
  gebeurt automatisch. Daves invoer wint van alle andere bronnen. Vind je een afwijkende bron,
  overschrijf het dan niet maar meld het hier (zie `pipeline/beheer/overschreven.json`).
  `personen_extra.json` blijft bestaan voor jullie eigen aanvullingen met twee bronnen.
- **A – let op bij een volledige bouw:** draai altijd eerst `build.py` en dan `build_data.py` (zoals
  UPDATE.md en de workflow doen); `build_data.py` alleen geeft een foutmelding over het duel van
  8-12-2026.
- **D – filterlijsten:** bij een door de bezoeker gefilterde lijst mag je de zichtbare rijen optellen
  (aantal, W-G-V, doelpunten voor en tegen); zie AFSPRAKEN.
- **F – beheerscherm:** `LEESMIJ.md` is bijgewerkt (automatische verwerking, bronregel). In het scherm
  zelf hoeft niets te veranderen; de tekst "de datachat verwerkt…" kan, als die er staat, worden
  vervangen door "wordt automatisch verwerkt".
- **D – geen tellingen meer in `site/claude/`:** verzoek 16 in VERZOEKEN.md (welk veld vervangt
  welke functie). Let op: de frontend telde ook amateurduels en type `O` mee als officieel; de
  scriptcijfers volgen de telregels, dus sommige getallen veranderen een beetje.
- **B – toernooien/prijzenkast:** je overdracht (A/C, toernooien uit de amateurtijd) is
  afgehandeld; dat punt in jouw kopje kan weg. Let op: amateurduels hebben geen `k`, dus de
  wedstrijdnaam wordt "VVV-Venlo - Willem I" (1938). Zet `k: 1` ("VVV") in de brondata als je de
  naam van toen wilt.
- **D – prijzenkast:** `erelijst` heeft nu `tijdperk` (A/B): toon de amateurprijzen apart of
  gemarkeerd als amateurtijd.
- **B – wissels amateurduels:** het veld is er (zie DATAMODEL, *Wissels in de brondata van de
  amateurtijd*). Zet bij Picus–VVV (5-12-1937) `"invallers": [{"naam": "Jan Hofstede", "voor": "Jan
  Heger", "m": "60"}]` en haal hem uit `genoemd`; vul ook het `_uitleg`-blok van
  `amateur/wedstrijden.json` aan. Je verzoek hierover in jouw kopje kan weg.
- **A – `build_data.py`:** in het amateurblok staat nu de omzetting van `invallers`/`uitgevallen`
  naar wisselcodes (gedaan door C in opdracht van Dave). Zonder die velden verandert er niets aan
  `data.json`.
- **E – logo's** (werklijst, ook in `stats.json` → `dekking.logo`):
  1. VVV-logo's per periode in de beeldbank (soort `logo`, rol clublogo, met `van`/`tot` als
     seizoen). Nu is er één VVV-logo zonder periode.
  2. Tegenstanders zonder logo: 93 van de 127 in het betaald voetbal. Meeste duels eerst: SC Veendam
     (68), Haarlem (57), FC Wageningen (30), SVV (27), SC Amersfoort (26), FC Vlaardingen (24),
     AGOVV Apeldoorn (21), De Volewijckers, Elinkwijk en Jong PSV (20), Jong Ajax (19), NOAD (18),
     Fortuna '54 (17), Blauw Wit (16).
  3. Oude logo's van bestaande clubs als `periodes` (nu alleen Ajax 1991-2025).
- **B – spelers in beide tijdperken:** pas 10 spelers staan zowel in de amateurtijd als in het
  betaald voetbal, omdat de meeste amateuropstellingen nog ontbreken. Vooral opstellingen uit
  1946-47 t/m 1953-54 (en de 9 KNVB-duels najaar 1954) laten zien wie als amateur begon. Delpher
  kan daarbij helpen.
- **A en B – tijdlijn:** losse gebeurtenissen die niet uit de data volgen (bestuur, tribune, brand,
  licentie, bijzondere besluiten) in `pipeline/tijdlijn.json`, altijd met bron. Voorzitters komen
  er nog niet automatisch in: in `club.txt` overlappen de periodes van de voorzitters (bijv. Jeu
  Sprengers 1977-1990 naast Jan Gerits, Jan Hovers en Jan Vlaminckx). Graag nakijken (chat A).
- **A en B – Delpher:** is vanuit de shell bereikbaar via de SRU-API; zie `AFSPRAKEN.md` →
  *Delpher (via de shell)*. B: daarmee kan het wachten op knipsels voor 1937-38 deels vervallen
  (zoek met `VVV`, niet met `"V.V.V."`).
- **A – stadions (betaald voetbal)** in `pipeline/stadions.json`:
  - `thuisstadions` voor elke tegenstander in het betaald voetbal (stadion-ID + periode), zodat
    uitduels een stadion krijgen. Nu ontbreekt het bij 1406 officiële profduels;
  - `wedstrijden`: afwijkende speelplaatsen met bron, vooral in 1954-55 na de fusie (VVV speelde
    om beurten op De Kraal en De Berckt), bekerfinales, neutrale terreinen en uitgeweken duels;
  - exacte datums van de naamswissels van De Koel (nu alleen jaartallen 2005, 2019 en 2025).
- **A – opschonen:** in jouw kopje kan "Jubilea, mijlpalen, weetjes, reeksen en minuten verhuizen
  (verzoek 1)" weg. Dat is nu werk van C. `build_stats.py` is van C: geef ruwe gegevens aan, geen
  rekenregels.
- **A – geboortedatums** van 10 profspelers (staan in `stats.json` → `records.zonder_geboortedatum`:
  Gert Blum, Harry Kleijntjes, Jo van den Wildenberg, John Janssen, Lex van Brakel, Nico Burhenne,
  Peter Kepser, Theo Peeters, Werner Linssen, Wolfgang Anderheggen). Zonder datum tellen ze niet mee
  in de leeftijdsrecords.
- **A – vreemde wisselcodes** in `lu[5]`: `Iu2` (2015-04-10), `U*1` (2022-02-04), `I/U`
  (1969-11-16), `I46, U` (1954-10-10), en op 1994-06-02 lijken `I21` en `U21` verwisseld (de
  basisspeler heeft `I21`, de invaller `U21`). Verder hebben 36 eerste doelpunten nog geen minuut, en
  16 debuten staan op `zeker: false` door de 8 officiële duels zonder opstelling.
- **A – achterstand:** VVV-Venlo – RKC Waalwijk (8-12-2026) staat in het programma maar nog niet in
  `data.json` (zie `week.json` → `achterstand`).
- **B – stadions (amateurtijd):** vanaf wanneer VVV op De Kraal speelde en waar daarvoor
  (`thuisstadions` → `VVV-Venlo`), en de thuisvelden van tegenstanders vóór 1954. Nu zijn 202
  officiële amateurduels zonder stadion.
- **D – frontend:** verzoek 11 (startscherm uit `week.json`, eigen rekenregels eruit) en verzoek 12
  (stadion per wedstrijd en stadionpagina) verzoek 13 (debuutdetails en leeftijdsrecords) en verzoek 14 (tijdlijn en spelers in beide tijdperken) en verzoek 15 (logo per seizoen) in
  `docs/VERZOEKEN.md`.

## D – Frontend site/claude

**Af**
- Alternatieve frontend in `site/claude/` (`index.html`, `assets/app.js`, `logic.js`,
  `style.css`). De pagina "Vergelijk" blijft weg en er staan geen bronlabels (TM/VB).
- **Geen tellingen meer in `site/claude/`** (verzoek 16, 10-12-2026). Alle rekenfuncties zijn weg
  (`prep`-tellingen, `mins`, `aggP`, `squadFor`, `records`, `streak`, `nextMatch`, `notable`,
  `milestones`, `factPool`, `homeCalc`, de telling in `palmares`, ook de eigen amateurtelling en de
  kaartminuten). Alle getallen komen uit `stats.json` en `week.json`; de site telt alleen nog de rijen
  van een lijst die de bezoeker zelf filtert. Ontbreekt een veld, dan laat de pagina het weg.
- **Startscherm uit `week.json`** (verzoek 11): volgende wedstrijd met `feiten` en `dagen`,
  deze week, weetjes van de week, mijlpalen en jubilea (links via `w`/`id`/`club`/`seizoen`;
  `achterstand` wordt niet getoond). De intro volgt de opzet van het startscherm in `site/index.html`
  (grote titel, kerncijfers uit `totalen`, seizoensband), nu over beide tijdperken en in de stijl
  van `site/claude/`.
- **Startpagina = ontdekpagina** (wens Dave 10-12-2026): opzet van de ontdekpagina van het
  ChatGPT-ontwerp in de stijl van `site/claude/`: hero met zoeken in het hele archief
  (`#/zoeken/<tekst>`), volgende wedstrijd (met het nummer van het officiële duel uit `tellers`),
  vijf deuren, verhalen, beelden van de dag, deze week in de historie met **jarig deze week**
  (`jarigen`), oprichting en "verras me", onlangs toegevoegde beelden. De vorige startinhoud staat
  in het uitklapblok onderaan. "Mijn archief" / "ga verder waar je bleef" is weggelaten (besluit Dave).
- **Verhalen** (wens Dave 10-12-2026): artikelen over mooie momenten, in
  `site/claude/verhalen/verhalen.json` (uitleg in `LEESMIJ.md` daarnaast). Overzicht `#/verhalen`,
  artikel `#/verhaal/<id>` met links in de tekst, beelden, kerncijfers uit `stats.json` in de
  kantlijn, de wedstrijden en de mensen. Eerste drie: Barcelona 1976, het bekerjaar 1959, De Kraal.
- Nieuwe velden van C verwerkt: trainers (`per_seizoen`, `periodes`, `meest_gebruikt`, `topscorers`,
  `debutanten`, grootste zege/zwaarste nederlaag), `seizoenen['1954-1955'].delen`,
  `overlijdensleeftijd`, `week.json` → `club`, `tellers`, `jarigen`.
- Verzoek 12: stadion bij elke wedstrijd (naam op die datum, "vermoedelijk" bij `afgeleid`, link) en
  stadionpagina's (`#/stadion/<id>`, overzicht onder Over VVV → Stadions).
- Verzoek 13: debuut, eerste doelpunt, eerste beker-/Europese/play-offduel en laatste duel met rol,
  wisselminuut, goals, strafschop en leeftijd; recordpagina uit `ranglijsten`, `records` en
  `doelpunten` (ook oudste debutanten, jongste doelpuntenmakers, snelste goals).
- Verzoek 14: tijdlijnpagina (`#/vvv/tijdlijn`, filter op tijdperk en soort, bronnen zichtbaar),
  spelers in beide tijdperken (betaald, amateur en totaal) en het overzicht "Van amateur naar prof"
  (`#/personen/amateur-prof`). Ook de wens van B (vraag Dave): de carrièretabel per seizoen toont de
  amateurseizoenen, gemarkeerd, zonder dat ze in de profcijfers meetellen.
- Verzoek 15: logo per seizoen uit `logo_per_seizoen` (wedstrijden, standen, lijsten); zonder seizoen
  (clubpagina) het huidige logo.
- Prijzenkast uit `erelijst`: betaald voetbal en, apart en gemarkeerd, de amateurprijzen (`tijdperk` A).
- Verzoeken 2 t/m 10 waren al gebouwd en zijn nagelopen (`pipeline/test_claude.js`).
- `pipeline/test_claude.js` toetst de frontend nu tegen `stats.json`/`week.json` (190 controles);
  de vergelijking met de oude rekenregels van `site/index.html` is vervallen.

- Afgehandeld uit "Klaar voor andere chat" van C (10-12-2026): carrière per seizoen uit
  `spelers[id].carriere` (ook seizoenen met alleen oefen- of toernooiduels; die staan in een eigen
  kolom "Niet officieel" en tellen nergens mee), `eerste_wedstrijd` naast het officiële debuut,
  speelduur bij de wedstrijd (`duur` ≠ 90 → "2x30", `verlenging` → "na verlenging") en bij
  wedstrijdlijsten die de bezoeker filtert de optelling van de zichtbare rijen (aantal, W-G-V,
  doelpunten), volgens AFSPRAKEN.

- Nacompetitie in de amateurtijd gecontroleerd (vraag B, 10-12-2026): de promotiecompetitie 1923
  (`#/seizoen/1922-1923/nacompetitie`) toont opzet, notitie, stand (tweepuntensysteem), uitslagen en de
  duels van VVV. Aangevuld: een regel dat amateurduels apart tellen, en het ongeldig verklaarde duel
  Alliance–VVV (21-5-1923, type X, `competitie` = naam van de groep) staat nu bij de nacompetitie in
  plaats van bij de competitie.

- Uit "Klaar voor andere chat" (11-12-2026): de shirtkleur per seizoen komt nu uit `data.json` →
  `clubkleuren` (niet meer uit `clubnamen[].kleuren`), dus rood-wit alleen 1967-68 t/m 1981-82; de
  legenda en de regel op de seizoenspagina volgen de perioden uit de data. **C kan `clubnamen[].kleuren`
  weghalen.** De degradatiecompetitie 1914 is gecontroleerd: de tab heet nu naar de naam
  ("Degradatiecompetitie", "Promotiecompetitie", anders "Nacompetitie"), met stand en de 4 duels van VVV.

**Openstaand**
- —

**Klaar voor andere chat**
- **A – trainer Zilveren Bal 1954:** volgens Dave (10-12-2026) was de trainer bij de Zilveren Bal
  dezelfde als in het KNVB-najaar 1954: Arend Koolen. Graag `tr: "Arend Koolen"` bij de vier duels van
  de Zilveren Bal (15, 22 (2x) en 29 augustus 1954). De palmares van `site/claude/` toont hem nu al via
  het deel KNVB-najaar; met het veld erbij staat hij ook bij de wedstrijden.

## E – Beeldbank

**Af**
- **Teamfoto 1980-81 (`b0074`) gespiegeld rechtgezet** (15-12-2026, melding Dave): de VI-poster benoemt "Staand v.r.n.l." en
  "Zittend v.r.n.l." (masseur Van Veggel staat helemaal rechts), het bijschrift zei "v.l.n.r."; bijschrift en 17 posities
  gecorrigeerd (bijv. Verlijsdonk staand 1e van links, Zedler zittend 1e van links). `koppel_teamfoto.py` herkent nu
  "v.r.n.l.", "van rechts naar links" en "vanaf rechts" (en "van links naar rechts", "vanaf links") en rekent om naar "van links".
  Alle andere posters waarvan het beeld hier beschikbaar is (scans en `site/foto/`) met OCR en op het oog nagelopen: die
  benoemen van links naar rechts. Beelden die alleen op R2 staan kon ik niet bekijken; hun bijschriften (uit Delpher en het
  Gemeentearchief) noemen nergens "v.r.n.l.".
- **Portret als hoofdbeeld van een persoon** (15-12-2026, wens Dave): heeft een persoon geen `hoofd: true`, dan kiest
  `build_beelden.py` zijn grootste gepubliceerde portret (soort `portret`, alleen hij gekoppeld) als hoofdbeeld, in
  `beelden.json` → `hoofd.persoon` en `media.json` → `persons`. Met de hand gekozen hoofdbeelden gaan voor. Nu 32 personen
  extra met een foto (94 in totaal), o.a. Harrie Heijnen, Jan Verbong en Josef Gesell (VI-posters), Coy Koopal, Dick Schenkel.
  Frontends hoeven niets te veranderen.
- **Jozef Theuws gekoppeld** op de elftalfoto's 1958-59 in de VI-artikelen `b2134` (zittend, 1e van links) en `b2108`
  (gehurkt, 1e van links); eerder ten onrechte als "geen ID" gemeld.
- **383 → 6 te beschrijven** (15-12-2026, verzoek Dave). Oorzaak: Daves zips "Delpher knipsels VVV tot/vanaf 1955" (alleen
  beelden) kwamen in dezelfde run vóór `delpher-2.zip`; de beschreven .txt's van dat pakket hoorden bij al bekende beelden en
  belandden alleen in `aanlevering`. Nu:
  - 302 Delpher-foto's beschreven en gepubliceerd met hun eigen aanlevering (`toepassen`, zoals de inbox had moeten doen);
  - `b2041` (Jong Oranje – Jong IJsland in De Koel, 1983) gepubliceerd als stadionfoto;
  - 74 op de nieuwe status `afgewezen` (met `reden`, bij dubbelen `dubbel_van`): 9 geen VVV (besluiten in
    `delpher_besluiten.json`), 9 hetzelfde Delpher-artikel als een bestaand record, 56 dezelfde persfoto uit een andere krant
    (onderschrift via de KB-resolver vergeleken met de foto's van dezelfde wedstrijd; grensgevallen op de tekst nagelezen).
    `afgewezen` blijft in de catalogus, zodat de inbox die bestanden herkent; nooit gepubliceerd. De bestanden staan nog op
    R2 (`originelen/`, `web/`, `thumb/` met die ID's) en mogen daar weg.
  - Over: `b1601` (doelman Kraay, kop over VVV én Limburgia, 15-11-1954: is dit VVV – Excelsior 2-3 of een duel van
    Limburgia?), `b1833` (portret Bart Carlier, 1962: uit de VVV-jeugd, nooit in het eerste; houden of afwijzen?) en de 4
    VI-scans zonder namen (`b2109`, `b2110`, `b2111`, `b2114`). Allemaal vragen aan Dave (zie *Openstaand*).
- **Inboxrun 15-12-2026** (Dave): 410 nieuw (o.a. de Delpher-pakketten en beide scanpakketten), 4 vervangen (`b0057`, `b0058`,
  `b0071`, `b0067` nu op R2 met de scans), 0 fouten. Dave had de pakketversies van vóór zijn besluit "alles is VI" gebruikt:
  12 scans stonden daardoor op `wacht_op_rechten`. Rechtgezet in de catalogus: bron en toestemming Voetbal International,
  `status` weg (gepubliceerd), ook bij de 4 `te_beschrijven`-scans de bron VI, en Huub Schuurs gekoppeld op het elftal 1970-71
  (`b2104`, staand 3e van links). Nu 0 beelden die op rechten wachten.
- **Scans van VI-posters en tijdschriftartikelen** (15-12-2026, PDF van Dave, 19 pagina's): per scan gesplitst (300 dpi, zodat
  de onderschriften scherp blijven). Pagina 8 en 13 waren dubbel gescand. Pagina 3, 11 en 12 zijn dezelfde VI-posters als
  `b0057` (1984-85), `b0058` (1985-86) en `b0071` (1983-84): die kregen het volledige onderschrift met rijen in het bijschrift,
  de fotograaf (Charles Ruys jr., Allart Blaauboer) en 67 personen met positie (`koppel_teamfoto.py --schrijf`, plus Piet
  Hogenhout met de hand: de poster schrijft "Hoogenhout"). De andere 14 staan beschreven in het inboxpakket
  `scans-vi-2026-12-15.zip` (41 MB, buiten de repo, bij Dave), in hetzelfde formaat als het Delpher-pakket: bijschrift met rijen,
  `Koppelingen: seizoen:…; persoon:<id> (rij, n-e van links)`, fotograaf. Daarvan 9 VI-posters (1977-78, 1988-89, 1989-90,
  2005-06, 2006-07, 2008-09, 2010-11, 2011-12, 2012-13) met `Status: gecontroleerd` en 5 stukken met `wacht_op_rechten`, omdat
  het tijdschrift onbekend is. Seizoen per poster bepaald uit de opstellingen in `data.json` (het seizoen waarin alle genoemde
  spelers samen speelden; 2005-06 door Luwamo Garcia, die alleen tot dat seizoen speelde). Getest op een kopie van de
  catalogus: alle 14 komen goed binnen, 182 personen met positie, `build_beelden.py` 0 fouten. Een positie telt iedereen uit
  het onderschrift mee, ook wie geen ID heeft (gecontroleerd tegen `koppel_teamfoto.py`: gelijk).
- **Selectiefoto's 1983-84, 1984-85 en 1985-86 worden vervangen door Daves scans** (15-12-2026, wens Dave): de scans tonen de
  hele poster met onderschrift, hebben ±30% meer pixels en bij 1984-85 geen nietjesgaten (de oude foto had er twee door een
  shirt en een hoofd); ze zijn iets donkerder. Nieuw in de inbox: `Vervangt: <id>` in het .txt vervangt alleen het bestand van
  een bestaand record (origineel + web + thumb op R2; ID, bijschrift en koppelingen blijven; oud bestand in `vervangen`). Getest
  met een nagebootste R2 (moto): 3 vervangen, een gewone foto ernaast normaal verwerkt, een onbekende ID gemeld en in de inbox
  gelaten. Pakket `vervang-selectiefotos-2026-12-15.zip` (bijgesneden tot de posterrand) staat bij Dave.
- **Alle scans van 15-12-2026 komen uit Voetbal International** (besluit Dave 15-12-2026): beide pakketten opnieuw gemaakt;
  alle 28 beschreven scans hebben nu bron en toestemming Voetbal International en komen direct gepubliceerd binnen
  (`Status: gecontroleerd`), ook de artikelen, portretposters, de elftalfoto 1970-71 en de voetbalplaatjes. De 4 scans zonder
  namen komen binnen als `te_beschrijven` (bron VI). Getest (moto): 32 nieuw, 4 vervangen, 28 gepubliceerd, 0 fouten.
- **Tweede en derde scan-pdf** (15-12-2026, 11 + 18 pagina's): nieuw pakket `scans-vi-2026-12-15-deel2.zip` (bij Dave) met
  - 6 stukken van VI, direct gepubliceerd: elftalposters 2007-08 (Orange Pictures) en 2009-10 (Pro Shots), de spelersposters
    Stevan Kurcinak en PSV – FC VVV met Mikan Jovanovic (Piet van der Klooster), het VI-artikel "Piepjong VVV snakt naar
    routinier" (week 42, 2002; aan VVV – FC Eindhoven 1-0, Amstel Cup, 11-10-2002) en de VI-reportage "Venlo is weer trots op
    VVV" (week 41, 2004; aan VVV – FC Eindhoven 5-2, 1-10-2004);
  - 8 met `wacht_op_rechten` (tijdschrift of plaatjesalbum onbekend): elftal 1970-71 uit een blad met logo "1-0", de artikelen
    "Vergeten voetballers" (Kurcinak) en "We are the champions" (beker 1959), portretposters Jan Verbong en "Jan Gesell", en
    drie voetbalplaatjes (Bothmer/Verlijsdonk, Piet Pala, Jovanovic);
  - 4 als `te_beschrijven`, zonder koppelingen: een oud elftalkaartje met gestreept tenue, een kaart met geel kader en
    VVV-schild, een elftalfoto uit de jaren vijftig met handtekening en een collage met namen in pen op de shirts;
  - `Vervangt: b0067`: de VI/Goal-poster 1971-72 stond erin als scheve foto uit een plakboek; nu de platte scan.
  Niet opgenomen: dubbel gescande pagina's (Heijnen, Verbong, Kurcinak, PSV – VVV, de posters 1983-84 en 1985-86), de posters
  1980-81 en 1981-82 (de scans missen de linkerrand; `b0074` en `b0073` blijven) en een halve poster 1976-77 (alleen de
  rechterhelft).
  Pakket 1 is opnieuw gemaakt: de teamposter 1986-87 blijkt van VI (logo en "Foto: Focko van Dantzig" op de tweede scan) en
  komt nu met die betere scan direct gepubliceerd binnen. Beide pakketten samen getest op een kopie van de catalogus (moto):
  32 nieuw, 4 vervangen, 0 onbekende koppelingen, `build_beelden.py` 0 fouten.
- **Inbox: `Fotograaf:` uit het .txt komt nu in het record** (`fotograaf`), niet alleen in `aanlevering`.
- **Delpher-concept van 15-12-2026** (588 foto's, vervangt dat van 11-12). Alle records gelezen (onderschrift, koppelingen),
  twijfelgevallen op het beeld zelf bekeken. 219 stonden al in de catalogus; van de 369 nieuwe:
  - **304 in een nieuw inboxpakket** (`delpher-2.zip`, 108 MB, buiten de repo): 302 komen direct beschreven en gepubliceerd
    binnen (`Status: gecontroleerd`), 2 als `te_beschrijven` (zie *Openstaand*);
  - 7 afgewezen, geen VVV: Venlosche Boys – RKTVV (1934), de VVV (toeristenbureau) van Roermond, SVB – Sittard (1941), DWS/A –
    Elinkwijk, volleybal in het VVV-gebouw in Drachten, Blauw Wit – SHS en Alkmaar – Sittardia onder een kop over VVV;
  - 41 dubbel: dezelfde persfoto uit een andere krant staat al in de catalogus; 15 dubbel binnen het concept (kleinere scan).
  - **Koppelingen nagelopen tegen de opstellingen.** Portretten, huwelijken, afscheid, trainingen en persdagen hangen nu aan
    persoon en seizoen in plaats van aan een willekeurige wedstrijd in de buurt; 4 wedstrijden rechtgezet (VVV – De Valk
    7-4-1940, VVV – SC Enschede 18-11-1956 (gestaakt), Ajax – VVV 29-10-1977, MVV – VVV 29-7-1978) en een herdrukte foto van
    Alkmaar – Venlo (14-8-1954) aan die wedstrijd. Personen uit het onderschrift die niet in de opstelling staan eruit gehaald
    (Seelen speelde bij Ajax, Koopal in 1957 bij Willem II, Swinkels bij DOS – VVV 20-11-1960 waar Cordang keepte, een Driessen,
    Nijssen en Arie de Oude); Teeuwen 1961-62 is Wiel, niet Herman; doelman Schroemges en clubmensen (Kment, Horesj, Rob Baan,
    Croon, Reker, Körver, Vlaminckx, voorzitter Tjen Tjauw Min) gekoppeld waar het onderschrift ze noemt. Drie teamfoto's met
    posities (VVV 1964-65, nieuwe spelers 1963, Sportclub Venlo '54).
  - Besluiten in `pipeline/beelden/delpher_besluiten.json`; `scripts/delpher_inbox_pakket.py` kan nu ook een datum aanpassen,
    posities meegeven, slaat dubbelen met de catalogus over en meldt personen die niet in de opstelling staan.
- **`b1631` rechtgezet:** de foto toont Roda Sport – VVV (2-1), niet VVV – Limburgia; nu gekoppeld aan `1956-01-29`.
- **Personen op teamfoto's** (koppeltabel, afgestemd met C, zie *Klaar voor andere chat*): `koppel_teamfoto.py` leest nu ook
  "Gehurkt:" zonder v.l.n.r., Boven/Beneden, Staande/Knielend, "vlnr." en een slotzin als "Rob Monnée ontbreekt."; nieuwe optie
  `--alle`. Daarmee 60 posities aangevuld en 1 persoon gekoppeld op de 10 teamfoto's met rijen in het bijschrift. De inbox leest
  `persoon:<id> (staand, 2e van links)`. Uitleg en contract voor de frontends in `docs/BEELDEN.md`.
- **Bekerfoto 1958-59 (`b0065`) gecorrigeerd** (14-12-2026, melding Dave): zittend derde van links ("..") is Willy
  Erkens; uiterst rechts (stond als Erkens) is keeper Jacky Cordang (geen Jac Cordang: die speelde alleen in
  1963-64). Koppeling `jacky-cordang` toegevoegd; het Gemeentearchief noemt "J. Cordang" ook op de Esso-foto van
  dit elftal (172866).
- **Portretten van de oude historiesite** (14-12-2026, verzoek Dave): `pipeline/historie_portretten.py`,
  workflow "Archieffoto's ophalen" → archief `historie-vvv-venlo`. Leest alle spelers (A–Z) en clubmensen,
  haalt per persoon het grote portret (anders de thumbnail), zet het op R2 en koppelt het aan een persoon:
  clubmens via `u`, verder op geboortedatum + naam, of op unieke volledige naam. Niet te koppelen = toch
  opgeslagen met `te_beschrijven` en vermeld onder "Nog koppelen" in de samenvatting van de run; koppelen via
  `pipeline/beelden/historie_portretten_koppel.tsv` en de workflow opnieuw draaien. Voortgang in
  `beelden/historie_portretten.json`; een tweede run doet niets dubbel. Bron/toestemming `VVV-Venlo`. Getest
  met een nagebootste site; de echte run (eerst met droog = 1) moet nog. Personen die op de historiesite staan
  maar niet in `data.json` (bijv. Petteri Korkala) verschijnen in "Nog koppelen": zie *Klaar voor andere chat*.
- 1414 beelden in `pipeline/beelden/catalogus.json`, waarvan 410 video's. Geen records meer met
  `te_beschrijven`.
- Beeldbank op Cloudflare R2 met een inbox, logo's per periode (`clublogos.json`) en de inventaris
  van het Gemeentearchief.
- **Oude logo's ADO Den Haag** (11-12-2026, aangeleverd door Dave): site-assets, niet in de beeldbank.
  In `pipeline/clublogos.json` als periodes: t/m 1970-71 (ADO), 1971-72 t/m 1975-76 en 1976-77 t/m
  1991-92 (FC Den Haag), 1992-93 t/m 1993-94 en 1994-95 t/m 2003-04 (HFC ADO Den Haag); vanaf 2004-05
  het huidige logo. FC Den Haag valt via `clubaliassen` onder ADO Den Haag. `build_beelden.py` en
  `build_stats.py` gedraaid: `logo_per_seizoen` geeft de 43 seizoenen met ADO het juiste logo.
  `check.py` 0 fouten.
- **Oude logo's MVV Maastricht** (11-12-2026, aangeleverd door Dave): periodes 1978-79 t/m 2005-06,
  2006-07 t/m 2007-08 en 2008-09 t/m 2009-10 (webp omgezet naar png). Vóór 1978-79 en vanaf 2010-11
  nu het huidige logo; een logo van vóór 1978 ontbreekt nog. `check.py` 0 fouten.
- **Opzet opslag en migratieplan** (11-12-2026): in `docs/BEELDBANK-R2.md` staan nu de dienst (R2), de
  mappen per bucket, de naamgeving (alles op R2 heet naar de vaste beeld-ID; oorspronkelijke map en naam in
  `aangeleverd_als`) en een migratieplan voor de OneDrive-collectie per seizoensmap, zonder software op de
  werklaptop (dashboard, zip, of de workflow "OneDrive-link naar inbox"). Het advies om Cyberduck of rclone
  te gebruiken is eruit.
- **Koppeltabel en rechten** (11-12-2026): `docs/BEELDEN.md` beschrijft de koppeltabel (veel-op-veel,
  personen op teamfoto's met `positie` "<rij>, <n>e van links") en per herkomst de bronvermelding en
  toestemming. Nieuwe status `wacht_op_rechten`: beschreven en gecontroleerd, niet gepubliceerd.
  `build_beelden.py` controleert zulke records volledig en houdt ze uit `beelden.json` en de index.
- **Persoonlijke naam uit de bronvermelding** (11-12-2026): 307 records hadden "collectie Dave" in `bron`.
  Vervangen door de werkelijke herkomst waar die uit de map- of bestandsnaam blijkt (Limburger Koerier,
  Dagblad voor Noord-Limburg en Venlose kranten via Delpher, ANP), anders "Privécollectie, herkomst nog aan
  te vullen". `build_beelden.py` weigert voortaan een persoonlijke naam in `bron` of `bijschrift`.
- **Video's: alleen fragmenten opslaan** (besluit Dave 11-12-2026, in AFSPRAKEN): `verwerk_inbox.py` knipt
  elk fragment uit `Fragment: 1:23-2:10; 5:00-5:40` los (origineel en webversie alleen dat stuk, `fragment_uit`
  in het record); een video zonder Fragment-regel blijft in de inbox staan. `onedrive_naar_inbox.py` zet geen
  hele video's meer in `archief/`. Getest met een nagebootste R2 (moto).
- **Delpher-krantenfoto's** (11-12-2026): het concept van Dave (335 records, 290 bestanden) verwerkt met
  `scripts/delpher_inbox_pakket.py` en `pipeline/beelden/delpher_besluiten.json`. Twijfelgevallen op het beeld
  zelf bekeken. Resultaat: een zip van 238 foto's met per foto een `.txt` (soort, datum, bijschrift, bron
  "krant datum (via Delpher)", Delpher-link, koppelingen). Delpher gaf toestemming (Dave, 11-12-2026): 237
  komen na de inbox direct beschreven én gepubliceerd binnen (`Status: gecontroleerd`), 1 als
  `te_beschrijven` (wedstrijd onduidelijk). Niet in het pakket:
  - 10 afgewezen: de foto toont geen VVV (o.a. Telegraaf-koppen over VVV boven een foto van een andere
    wedstrijd, de Haagse VVV/toeristenbureau, een jaaroverzicht van de Peeldorpen);
  - 43 dubbel: dezelfde persfoto in een andere krant; de grootste scan is gebruikt;
  - 44 zonder beeldbestand (Nieuwe Tilburgsche courant 16, Algemeen Dagblad 13, Arnhemsche courant 6,
    overige 9); de meeste zijn dubbelen van een foto die wel in het pakket zit.
  Correcties op het concept: de foto's van Bep Bakhuys (aankomst in Venlo, april 1937) en de feestavond
  35 jaar VVV (1938) hangen nu aan het seizoen in plaats van aan een wedstrijd; drie foto's van Coy Koopal
  en Harrie Steegh in het Bondselftal of Nederlands elftal hangen aan speler en seizoen.

- **Delpher-pakket verwerkt** (11-12-2026, run 48787811742): 238 records (`b1487`–`b1724`), 237
  gepubliceerd; 1651 beelden op de site.
- **Samenvatting VVV-Venlo – RKC Waalwijk (0-3), 8 december 2026** (11-12-2026): `b1725`, YouTube-link,
  gekoppeld aan wedstrijd `2026-12-08` en seizoen 2026-27. Kanaal afgeleid uit de vaste omschrijving van de
  ESPN-samenvattingen; lengte en uploaddatum nog aanvullen (de pagina was niet op te halen).

**Openstaand**
- **Vragen aan Dave over de laatste 6 te beschrijven:** `b1601` (welke wedstrijd: VVV – Excelsior 2-3 op 14-11-1954 of een
  duel van Limburgia; "doelman Kraay"), `b1833` (Bart Carlier: houden als oud-jeugdspeler of afwijzen), en wie/wanneer op de 4
  VI-scans zonder namen (oud elftalkaartje met gestreept tenue, kaart met geel kader en VVV-schild, elftalfoto jaren vijftig
  met handtekening, collage met namen in pen op de shirts).
- **Dave:** `scans-vi-2026-12-15.zip` (de nieuwste versie, 42 MB), `scans-vi-2026-12-15-deel2.zip` (33 MB) en
  `vervang-selectiefotos-2026-12-15.zip` in `inbox/` slepen. Daarna staan 28 nieuwe VI-stukken op de site.
- (gedaan 15-12-2026) De oude selectiefoto's 1971-72, 1983-84, 1984-85 en 1985-86 zijn uit `site/foto/` gehaald; `b0067`, `b0071`,
  `b0057` en `b0058` staan op R2 met de scans.
- **Vragen bij de scans (Dave):**
  - Herkomst opgelost: alles is Voetbal International (Dave, 15-12-2026). Nog onbekend: nummer en jaargang van de artikelen
    (Teeuwen, "40 jaar geleden", "Clubhelden", "Vergeten voetballers", "We are the champions"); welkom, niet nodig.
  - Gekoppeld bij een andere schrijfwijze in het onderschrift, graag bevestigen: Harry Lamberts → Hay Lamberts, Hay Schreurs →
    Harrie Schreurs, Jacques Cordang → Jacky Cordang (keeper 1958-59), Jos Hutten → Jos Rutten (poster 1986-87), Marcel
    Peeters → Marcel Peters, Antoon/Toon van der Hurk → Ton van den Hurk, Luwama → Luwamo Garcia, Josue → Pesqueira Josué.
  - Niet gekoppeld: "Jan Herkens" op de poster 1986-87 (Jos Hermkes?) en "Van Veggo" (masseur Ton van Veggel).
  - Bevestigd door Dave (15-12-2026): "Huub Schreurs" op het elftal 1970-71 (pakket deel 2) is Huub Schuurs; gekoppeld. Joop
    Hendriks en verzorger Jan van Beek op die foto hebben geen ID.
- **Dave:** `delpher-2.zip` in `inbox/` van `vvv-historie-orginelen` slepen (één bestand, 108 MB) en "Beelden-inbox verwerken"
  starten. Daarna komen er ±302 krantenfoto's op de site.
- Twee foto's uit dat pakket blijven `te_beschrijven` tot Dave beslist: een portret van Bart Carlier (januari 1962; hij staat in
  1949 op de VVV-teamfoto `b0567` maar heeft geen persoons-ID) en de interland Jong Oranje – Jong IJsland in De Koel (1983;
  alleen houden als stadionfoto?).
- **19 gepubliceerde Delpher-foto's staan niet meer in het concept van 15-12** (`b1492`, `b1509`, `b1532`, `b1546`, `b1549`,
  `b1551`, `b1609`, `b1614`, `b1616`, `b1624`, `b1652`, `b1656`, `b1664`, `b1673`, `b1712`, `b1714`, `b1715`, `b1719`, `b1721`).
  Bewust weggelaten, of alleen niet meegekomen? Niets verwijderd; Dave beslist.
- Eigen domein voor de publieke bucket: `opslag.json` wijst nog naar het r2.dev-testadres (afgeremd bij veel verkeer).
- Teamfoto's: 114 van de 139 hebben nog geen personen (na het scanpakket 9 meer met personen), omdat het bijschrift geen namen per rij geeft. Koppelen kan pas als een
  bron (poster, boek, krant) de namen noemt.
- Delpher-record `b1601` (`te_beschrijven`): welke wedstrijd toont de foto (kop over VVV en Limburgia,
  november 1954)? Daarna koppelen en `status` weghalen.
- Rechten geregeld (11-12-2026, in AFSPRAKEN en `BEELDEN.md`): Delpher-krantenfoto's (toestemming via
  Delpher) en het jubileumboek "75 jaar V.V.V. '03" (goedgekeurd door VVV '03).
- **Hele video's die al op R2 staan:** `b0140` (8:49 min), `b1258` (2:35), `b1259` (5:56) en `b1260` (6:36)
  zijn hele filmbestanden, en in `archief/` kunnen nog hele video's staan uit eerdere OneDrive-runs (niet
  vanuit hier te zien). Dave kiest per film de fragmenten; daarna knip ik ze opnieuw via de inbox en gaan de
  hele bestanden weg.
- De OneDrive-collectie per seizoensmap overzetten volgens het migratieplan (`BEELDBANK-R2.md`) en beschrijven.
- YouTube-samenvattingen toevoegen bij duels zonder ESPN- of KKD-samenvatting:
  - van `@TheOfficialVVVVenlo` liggen 157 kandidaten klaar;
  - van `@EredivisieArchiefVVVVenlo` nog 2 video's;
  - daarna mogelijk andere kanalen.
- 258 records hebben nu "Privécollectie, herkomst nog aan te vullen": waar Dave de herkomst weet (krant,
  boek, fotograaf), aanvullen.

**Klaar voor andere chat**
- **C – personen op teamfoto's (afstemming koppeltabel):** voorstel van E, graag bevestigen of aanvullen. De structuur staat in de
  beeldbank en niet in `data.json`: per persoon een koppeling `{type: "persoon", id, positie?}` in `site/beelden.json` →
  `beelden[].koppelingen`, met `positie` als `"<rij>, <n>e van links"` (rijen staand/zittend/gehurkt/liggend of
  achter/midden/voor; bij één rij alleen `"<n>e van links"`), en alle beelden van een persoon via `index.persoon[id]`. Geen
  afgeleide waarden nodig in `stats.json`. Graag in `DATAMODEL.md` (kopje *Beelden*) `koppelingen[].positie` noemen. Wil je
  toch iets afleiden (bijv. "teamfoto per seizoen per speler"), dan lees je het uit `beelden.json`, niet uit het bijschrift.
- **D – posities tonen:** bij een teamfoto in `site/claude/` de gekoppelde personen per rij tonen (uit `koppelingen[].positie`),
  met een link naar de persoon; nu gevuld bij 11 teamfoto's (14 na het Delpher-pakket, 23 na het scanpakket). Toon ook
  `fotograaf` naast de `bron` ("Foto: Charles Ruys jr. / Voetbal International").
- **A – datum Roda Sport – VVV:** het Limburgsch Dagblad van **26-1-1956** (twee edities) meldt al "Rodasport zette tegen VVV
  bliksemopmars voort (2-1)"; in de data staat het duel op 29-1-1956. Datum nakijken (de foto `b1631` hangt aan `1956-01-29`).
- **A – personen zonder ID op de VI-posters** (15-12-2026): Leslie Gilkes, Pieter Berkers en Wil van den Beek (1985-86), Hugo
  Lenskens (1989-90) en Alex Nkume (2010-11). Speelden ze een officieel duel, dan horen ze in
  `data.json`; anders blijven ze alleen in het bijschrift. Clubmensen zonder ID: masseur Ton van Veggel (op 7 posters,
  1977-1990), leider Ger Janssen (1985-86), grensrechter Mon Heger (Ajax – VVV 1954). Uit de tweede pdf: Joop Hendriks
  (elftal 1970-71). (Jozef Theuws staat er wel in als `jozef-theuws`; gekoppeld.)
- **A/B – personen zonder ID op teamfoto's:** `b0567` (VVV – Limburgia, 2-10-1949) noemt Bèr Schreurs, Jan Sampers, Leon Deckers,
  Bart Carlier, Sjraar Brinkman, Jan Holthuysen en Boy Joosten; `b0066`/`b0067` (1970-72) noemen A. Burhenne, S. Jacobs en een
  J. Simons (Jos of Jan?). Zodra ze een persoons-ID hebben, koppelt `koppel_teamfoto.py --alle --schrijf` ze.
- **C/D – `test_claude.js`:** in deze stand 259/260; "trainer: periodes, meest gebruikt, debutanten" faalt, ook zonder de
  wijzigingen van E (commit `c573ef1`).
- **A:** de lijst "Nog koppelen" van de portrettenrun laat zien welke spelers van de historiesite nog niet in
  `data.json` staan (eerste voorbeeld: Petteri Korkala, geb. 19-12-1966).
- **Ontwerp (ChatGPT), `site/index.html`:** de clubbadge haalt één logo per club uit `media.json` →
  `clubs[club].logo` en kent geen periodes. Oude logo's (ADO Den Haag, MVV Maastricht, Ajax) verschijnen daar
  dus niet. Voorstel: bij een wedstrijd of seizoen het logo uit `stats.json` → `logo_per_seizoen[seizoen][club]`
  nemen, zoals `site/claude/` al doet (verzoek 15).
- **D – logo's op de clubpagina (wens Dave 11-12-2026):** `#/club/<naam>` toont nu alleen het huidige logo.
  Toon daar ook de oude logo's met hun periode, uit `clublogos.json` → `[club].periodes` (`bestand`, `van`,
  `tot`; zonder `van` = vanaf het begin) plus `standaard` als huidig logo. Nu gevuld bij ADO Den Haag (5 oude),
  MVV Maastricht (3) en Ajax (1).
- **C – versie voor de browsercache:** `site/version.json` → `v` is alleen een hash van `data.json`
  (`build_data.py`, regel ~1593). Beide frontends laden `stats.json`, `clublogos.json`, `beelden.json` enz. met
  `?v=<v>`; verandert alleen `stats.json` of `clublogos.json` (zoals bij de oude logo's van ADO en MVV), dan blijft
  `v` gelijk en toont de browser de oude versie uit de cache. Voorstel: `v` over alle gepubliceerde jsonbestanden
  berekenen (of bij de publicatie in `pages.yml` opnieuw zetten).

## F – Beheersite

**Af**
- `beheer/beheer.html` beheert beelden, amateurduels, profwedstrijden, selecties en personen.
  Profwedstrijden, selecties en personen gaan via de wachtrij. De bronregel staat erin: wat Dave
  invoert, mag op één bron rusten.

**Openstaand**
- Het scherm moet de workflow `beheer-bouwen.yml` starten. Volgens `LEESMIJ.md` bestond die nog
  niet, maar het bestand staat nu in `.github/workflows/`. Nagaan of starten werkt. (C, 10-12-2026: de
  workflow start ook vanzelf bij elke push van `wijzigingen.json`.)

**Klaar voor andere chat**
- —

## Gemeld aan het ontwerp (ChatGPT, buiten de chats A–F)
- `site/index.html` bevat nog 4 links naar historie.vvv-venlo.nl (melding van `scripts/check.py`), onder andere:
  - de bronregel in de voettekst (regel ~205);
  - het spelersprofiel (regel ~730);
  - Clubmensen (regel ~780).
- **Toernooiduels als "oefen" (B, 14-12-2026):** `site/index.html` zet bij elk duel met `fr` het label "oefen" en leest
  `soort`/`toernooi` niet. Daardoor staan de toernooiduels (LVB-wisselschild 1936 en 1937-38, VOS-bokaal 1938, Venlo-beker
  1936, Zilveren Bal 1954) als oefenduel op de site, terwijl `data.json` ze als toernooi geeft (`soort: "toernooi"`, naam in
  `toernooi`, type `V`). Wens van Dave: tonen als toernooiduel, zoals `site/claude/` al doet.
- Verzoeken 2 t/m 16 in `docs/VERZOEKEN.md` staan open. Besluit 10-12-2026: ook `site/index.html` mag
  niets meer zelf tellen; alle getallen komen uit `stats.json` en `week.json` (verzoeken 11 en 16).
