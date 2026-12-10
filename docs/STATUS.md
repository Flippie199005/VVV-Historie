# Status per chat

Elke chat werkt alleen zijn eigen kopje bij. Wat een andere chat moet oppakken, staat onder
**Klaar voor andere chat**, met de naam van die chat erbij. De regels staan in [`AFSPRAKEN.md`](AFSPRAKEN.md).

_Beginstand 10-12-2026, opgemaakt uit de repository (commit `51a8c6d`)._

## A – Data-prof

**Af**
- 2814 officiële duels betaald voetbal in `site/data.json` (fmt 2), met `stats.json` (debuut,
  afscheid, eerste doelpunt, trainers, scheidsrechters, tijdlijn).
- Seizoen 1954-55 in drie delen, de extra competitie van 1983 als oefenduels, nacompetities en
  periodetitels (1982-83).
- Bronnenlijst per wedstrijd (`wedstrijd_bronnen.json`), controlelijst en seizoensstatus.

**Openstaand**
- Punten uit `docs/CONTROLE.md`, onder andere:
  - 56 uitslagen die alleen uit het clubarchief komen;
  - 240 bronnen die afwijken van de site;
  - 27 scoreverlopen van voetbalarchieven.nl die afwijken van de opstelling;
  - 9 duels waarvan de doelpunten in de opstelling niet kloppen met de uitslag;
  - 8 officiële duels zonder opstelling;
  - 70 spelers zonder positie.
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

**Klaar voor andere chat**
- —

## B – Data-amateur

**Af**
- Amateurduels in `pipeline/amateur/wedstrijden.json`, aangevuld met voetbalarchieven.nl
  (eindstanden 1911-12 t/m 1953-54). De 9 KNVB-duels van najaar 1954 als amateurduel.

- Blok 1936-1938 (10-12-2026):
  - speelplaats (`plaats`) ingevuld bij 9 duels uit 1936-37, op basis van de krantenkoppen en
    verslagen (Venlo, Tilburg, Eindhoven, Breda, Valkenswaard);
  - bronvermelding van de 5 bekerduels uit 1938 opgeschoond: bestandsnamen en de naam van Dave
    verwijderd, alleen krant + datum;
  - gecontroleerd: per speler is `totaal` = `betaald` + `amateur` (geen afwijkingen), `check.py`
    geeft 0 fouten.

**Openstaand**
- Werklijst amateurtijd in `docs/SEIZOENSTATUS.md` (meeste winst eerst). Het profvoetbal gaat voor.
- Seizoenen zonder stand: 1911-13, 1914-15 en 1922-23 t/m 1943-44 (zie `DATAMODEL.md`, *Stand*).
- Blok 1936-1938:
  - 1937-38: alle 18 competitieduels (2e klasse B, VVV 2e, 66-25) ontbreken nog, net als
    oefenduels uit het najaar van 1937. Wacht op knipsels (Delpher is vanuit deze omgeving niet
    bereikbaar, en voetbalarchieven.nl heeft voor dit seizoen alleen de eindstand).
  - 1936-37: geen enkel duel heeft een opstelling. Bij VVV–De Baronie (25-10-1936) staat de
    opstelling wel in de notitie, maar er spelen twee Hegers in (half en voorhoede). Welke is
    Jan Heger? Pas daarna `spelers` invullen.
  - Spellingvarianten in dit blok: Grosfeld/Grosveld, Van der Horst/v.d. Horst,
    Holthuysen/Holthuijzen. In `spelers` steeds de bestaande naam gebruiken.
- Buiten dit blok: de bron van 24-12-1905 (Wilhelmina Roermond) heeft nog `bestanden` en
  `aangeleverd_door`.

**Klaar voor andere chat**
- **A (Data-prof), `build_data.py`:** het amateurblok zet `een_bron` alleen als er minder dan
  twee bronregels zijn. VVV–Sittard (30-1-1938) heeft in de brondata `een_bron: true`, maar twee
  regels uit dezelfde krant (aankondiging + verslag), en krijgt op de site dus geen markering.
  Voorstel: neem `een_bron` uit de brondata over als die is gezet.
- **A/C, stadion bij amateurduels:** het amateurblok geeft alleen `plaats` door. Het stadion
  (bijv. De Kraal, dat in notities wordt genoemd) kan nu niet als `st`/`stadion` worden opgenomen.
  Graag een veld in `DATAMODEL.md` (C) en het doorgeven in `build_data.py` (A).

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

**Openstaand**
- Uitbreidingen, één voor één met Dave: sponsors (`seizoensinfo`), personen op teamfoto's, het ene automatische updatemechanisme.
- Reeksen en minuten nog naar `stats.json` (verzoek 1).
- `README.md` en `AGENTS.md` noemen `site/claude/` nog niet bij de mappen en verantwoordelijkheden.
- `CLAUDE.md` noemt bij de bronnen nog niet dat voetbalarchieven.nl een volwaardige bron is en dat
  video's heel mogen (besluiten 10-12-2026).

**Klaar voor andere chat**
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
  `style.css`). De pagina "Vergelijk" blijft voorlopig weg en er staan geen bronlabels (TM/VB).

**Openstaand**
- Verzoeken 2 t/m 10 uit `docs/VERZOEKEN.md` (de data staat klaar), voor zover ze in `site/claude/`
  nog niet gebouwd zijn.

**Klaar voor andere chat**
- —

## E – Beeldbank

**Af**
- 1413 beelden in `pipeline/beelden/catalogus.json`, waarvan 410 video's. Geen records meer met
  `te_beschrijven`.
- Beeldbank op Cloudflare R2 met een inbox, logo's per periode (`clublogos.json`) en de inventaris
  van het Gemeentearchief.

**Openstaand**
- YouTube-samenvattingen toevoegen bij duels zonder ESPN- of KKD-samenvatting:
  - van `@TheOfficialVVVVenlo` liggen 157 kandidaten klaar;
  - van `@EredivisieArchiefVVVVenlo` nog 2 video's;
  - daarna mogelijk andere kanalen.
- Video's mogen heel of als fragment (besluit 10-12-2026). Een `fragment` is dus niet verplicht.
- Persoonlijke naam uit de bronvermelding halen: in `beelden.json` en `media.json` staat
  "collectie Dave" bij bijschriften en bronnen. Vervangen door de werkelijke herkomst (krant,
  boek, uitgever), of de herkomst open laten.
- De OneDrive-collectie verder beschrijven en naar R2 overzetten.

**Klaar voor andere chat**
- —

## F – Beheersite

**Af**
- `beheer/beheer.html` beheert beelden, amateurduels, profwedstrijden, selecties en personen.
  Profwedstrijden, selecties en personen gaan via de wachtrij. De bronregel staat erin: wat Dave
  invoert, mag op één bron rusten.

**Openstaand**
- Het scherm moet de workflow `beheer-bouwen.yml` starten. Volgens `LEESMIJ.md` bestond die nog
  niet, maar het bestand staat nu in `.github/workflows/`. Nagaan of starten werkt.

**Klaar voor andere chat**
- —

## Gemeld aan het ontwerp (ChatGPT, buiten de chats A–F)
- `site/index.html` bevat nog 4 links naar historie.vvv-venlo.nl (melding van `scripts/check.py`), onder andere:
  - de bronregel in de voettekst (regel ~205);
  - het spelersprofiel (regel ~730);
  - Clubmensen (regel ~780).
- Verzoeken 2 t/m 12 in `docs/VERZOEKEN.md` staan open. Bij verzoek 11: ook `site/index.html` moet
  het startscherm uit `week.json` halen in plaats van zelf te rekenen (besluit 10-12-2026).
