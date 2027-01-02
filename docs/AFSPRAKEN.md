# Afspraken

Vaste regels voor de historiesite van VVV-Venlo. De site wordt gemaakt in opdracht van
VVV-Venlo en gaat de oude historiesite van de club op termijn vervangen. Deze regels gelden voor elke chat
en elke AI die aan de repository werkt. Bij twijfel beslist Dave. Leg een nieuw besluit hier vast,
met de datum.

De voortgang per chat staat in [`STATUS.md`](STATUS.md).

## Structuur

De site draait zonder server op GitHub Pages. Er is geen SQL-database: de "database" bestaat uit
JSON-bestanden in `pipeline/`, en de bouwscripts maken daar de sitebestanden van. Bij elke push
controleren `scripts/check.py` en `build_beelden.py` de data. Gaat een controle fout, dan wordt
de site niet gepubliceerd.

```
pipeline/                    bronbestanden en bouwscripts (data)
  build_data.py              → site/data.json + site/version.json
  build_stats.py             → site/stats.json (afgeleide waarden, ook stadiongeschiedenis)
  build_week.py              → site/week.json (startscherm: jubilea, mijlpalen, weetjes)
  stadions.json              stadions, thuisstadions per periode, afwijkende speelplaatsen
  tijdlijn.json              losse gebeurtenissen voor de tijdlijn (met bron)
  build_controle.py          → docs/CONTROLE.md
  build_seizoenstatus.py     → docs/SEIZOENSTATUS.md
  build_beelden.py           → site/beelden.json, site/media.json, site/clublogos.json
  amateur/wedstrijden.json   amateurduels vóór 1954
  sportclub_venlo54.json     NBVB-duels Sportclub Venlo '54 (1954)
  knvb_najaar1954.json       9 KNVB-duels najaar 1954 (amateur)
  wedstrijd_bronnen.json     bronnen per wedstrijd: wat elke bron bevestigt en waar ze afwijkt
  personen_ids.tsv           vaste persoons-ID's: alleen aanvullen, nooit wijzigen
  wedstrijd_ids.json         vaste wedstrijd-ID's op dagen met meer dan één duel: alleen aanvullen (door de bouw)
  aftraptijden.json          aanvangstijden, twee bronnen per tijd (chat A)
  aftrap.json                aanvangstijden van komende duels die aftraptijden.json nog mist (ESPN, door scripts/aftrap_ophalen.py; niet met de hand)
  aftrap.py                  tijdregels voor de automatische invoer: afloop = aanvang + 115 min, invoer een uur later; aanvullen met Wikipedia
  wedstrijd_invoeren.py      voert een gespeeld duel in uit ESPN + clubverslag (of Wikipedia) via de wachtrij; test: test_club.py
  verwerk_wachtrij.py        verwerkt de wachtrij in de brondata (beheer-bouwen.yml)
  beelden/catalogus.json     de beeldbank (records, koppelingen)
  beheer/wijzigingen.json    wachtrij uit het beheerscherm
site/                        wat gepubliceerd wordt
  index.html, assets/,
  verhalen/                  de site (rol D; één site, besluit Dave 20-12-2026)
  claude/                    alleen een doorverwijzing voor oude links
  data.json, stats.json,
  week.json,
  beelden.json, media.json,
  clublogos.json             gegenereerd, nooit met de hand bewerken
  foto/, logos/              beelden in de repository (nieuwe beelden staan op Cloudflare R2)
beheer/beheer.html           beheerscherm van Dave (schrijft alleen naar pipeline/)
docs/                        afspraken, datamodel, updateprocedure, controlelijsten
scripts/                     controles en ophaalscripts
.github/workflows/           publiceren (pages), beheer bouwen, wedstrijd automatisch invoeren, beelden-inbox, OneDrive-inbox,
                             beelden draaien, ophalen van Wikipedia/RSSSF en archieffoto's (zie UPDATE.md)
```

Het **schema** staat in [`DATAMODEL.md`](DATAMODEL.md). Dat is het contract tussen de data
(`site/data.json` fmt 2, `site/stats.json`) en de site. De beeldbank staat beschreven in
[`BEELDEN.md`](BEELDEN.md). Een paar hoofdpunten:
- `data.json` op het hoogste niveau: `players`, `staff`, `matches`, `fixtures`, `squads`/`squad`,
  `tables`, `levels`, `labels`, `seizoen_delen`, `extra_competitie`, `nacompetitie`,
  `periodetitels`, `clubnamen`, `oprichting`, `clubs`, `clubaliassen`, `ccol`, `types`, `fmt`.
- Wedstrijdtype `c`: `C` competitie, `B` beker, `P` play-offs/nacompetitie tellen
  mee (`E` Europees bestaat sinds 28-12-2026 niet meer). `V` oefenduel, `X` niet meegeteld en `O` type onbekend tellen niet mee.
- `tp: "A"` = amateurduel, `een_bron: true` = rust op één bron, `src` = bron per veld,
  `bronnenlijst` = alle bronnen van een wedstrijd.
- Een ontbrekend veld betekent *onbekend*, niet 0.
- Vaste ID's: persoon `id` (bijv. `huub-vercoulen`), wedstrijd = datum (`-2` voor een tweede duel
  op dezelfde dag), als veld `wid` in `data.json`. Een wedstrijd-ID verandert nooit: dagen met meer dan één
  duel liggen vast in `pipeline/wedstrijd_ids.json` en de volgorde in de brondata doet er niet meer toe
  (besluit Dave 14-12-2026).

## Telregels

- Vriendschappelijke wedstrijden (`c: "V"`) worden getoond, maar tellen niet mee voor jubilea,
  mijlpalen en records.
- Oefenduels die zijn afgelast of niet doorgingen komen niet op de site (besluit Dave 24-12-2026).
- De KNVB-beker telt mee.
- De Intertoto van 1961 en 1978 telt **niet** mee als officieel (besluit Dave 28-12-2026, vervangt de eerdere regel dat hij als
  officieel Europees telde): de UEFA rekent hem niet als officieel; het was een zomertoernooi dat de UEFA pas in 1995 overnam.
  De 12 duels zijn `c: "V"` met toernooi "Zomertoernooi (Intertoto)": zichtbaar, maar nergens in totalen, records, jubilea of
  mijlpalen. De nacompetities om een UEFA Cup-plaats (1987, 1988; `P`) tellen wel mee.
- De extra competitie van de Eerste divisie in 1983 blijft vriendschappelijk (`c: "V"`). Het gaat
  om SC Cambuur–VVV op 29-1-1983 en VVV–SVV op 3-5-1983 (besluit 07-12-2026).
- PSV 2 en Jong PSV zijn dezelfde tegenstander.
- De finale om de Limburgse beker (LVB), MSV – VVV 7-0 op 3-9-1916, telt als **officieel** duel, met "Limburgse beker (LVB)"
  zichtbaar als competitie/toernooi; het is niet de KNVB-beker en telt niet mee in KNVB-bekertellingen (besluit Dave 30-12-2026).
  Het besluit geldt alleen deze finale; andere duels om een beker van de LVB liggen nog bij Dave. Het duel heeft type `c: "R"`
  (regionale beker, zie DATAMODEL), met de naam in `competitie`.

### Seizoen 1954-55 in drie delen (`seizoen_delen`)
1. **NBVB**: Sportclub Venlo '54, aug–nov 1954. Telt als profvoetbal (veld `ploeg`).
2. **KNVB najaar 1954**: 9 wedstrijden van VVV in de afgebroken KNVB-competitie. Telt als
   amateurvoetbal (`tp: "A"`) (besluit 05-12-2026).
3. **KNVB na de fusie** (26-11-1954): telt als profvoetbal.

### Amateurtijd (vóór 1954)
- Wedstrijden uit de amateurtijd tellen per speler apart. Daarnaast is er een veld dat beide
  tijdperken samen telt.
- Spelerspagina's en het palmares tonen beide tijdperken.
- Seizoen 1944-1945 (oorlogswinter, geen competitie) onderbreekt een periode niet (besluit Dave 29-12-2026): wie ervoor en erna
  speelde, bleef waarschijnlijk bij de club. Is 1944-1945 het enige ontbrekende seizoen tussen twee seizoenen van dezelfde persoon, dan
  toont de site één periode (Harry Kliphuis: 1942–1947, niet 1942–1944, 1945–1947). Elk ander gat blijft een gat. Alleen de weergave:
  1944-1945 komt niet in de lijst per seizoen, telt niet mee bij aantallen seizoenen en hoort niet bij de selectie van 1944-45
  (`BRUG_SEIZOENEN` in `site/assets/logic.js`).
- Periode van een speler in de amateurtijd (besluit Dave 2-1-2027: "in de amateur tijd mag je oefenduels meenemen in de periode, zeker
  omdat sommige seizoenen geen competitie hadden"): seizoenen waarin hij alleen in de opstelling van een oefenduel stond, horen bij zijn
  periode (`stats.json` → `spelers[id].seizoenen_amateur`). Officiële duels, doelpunten, aantallen seizoenen in ranglijsten, records,
  debuut en laatste officiële duel tellen alleen officiële duels. In het betaald voetbal niet (proefspelers in oefenduels).
- Soort club per tegenstander (besluit Dave 2-1-2027): een profclub is een club die ooit betaald voetbal speelde ("je aanname van profclubs is voor mij correct"); de bouw leidt dat af uit de duels in een profcompetitie of nacompetitie in de proftijd, de rest (amateur, of prof met bron) staat in `pipeline/clubsoort.json`. Jeugd-, jong-, U23-, tweede en reserve-elftallen krijgen de soort van hun club ("jeugd mag prof blijven als profclub is": Jong PSV is prof, het tweede van een amateurclub amateur). `overig` alleen voor elftallen die geen club zijn: militair, nationaal, bonds-, gelegenheids- en gecombineerd elftal; een combinatie van alleen profclubs geldt als profclub (besluit Dave 2-1-2027: "ja die mogen als profclub"); een combinatie met amateurclubs of een gelegenheidselftal blijft `overig`. Lijn voor Nederland (rol A, 2-1-2027): prof is een club op de Wikipedia-lijst van betaaldvoetbalclubs in Nederland, ook onder een eerdere naam van dezelfde club (Baronie-DNL = Baronie, HVV = Helmond, ADO = ADO Den Haag); een Nederlandse club die er niet op staat is amateur, met die lijst als bron. Naamgenoten (Velocitas uit Breda, Wilhelmina uit Roermond of Maastricht, Emma uit Treebeek) zijn niet de profclub. Een club die vóór het betaald voetbal in een fusie opging (Sittard en Sittardsche Boys in Sittardia 1950, Kerkrade en Bleijerheide in Roda Sport 1954, Bredania en 't Zesde in Baronie 1929) is zelf geen profclub; twijfel (de fusieclub nam naam of oprichtingsdatum over, zoals Helmondia in 1955) gaat naar Dave. Oefenduels per tegenstander staan apart (`oefen_tegenstanders`); de officiële tellingen per tegenstander blijven ongewijzigd.
- Jubilea, mijlpalen, records, trainers en scheidsrechters tellen alleen het profvoetbal.
- Toernooien uit de amateurtijd (LVB-wisselschild, Venlo-beker, Zilveren Bal 1954) zijn geen
  officiële duels (type `V`, `soort: "toernooi"`). Gewonnen toernooien en de kampioenschappen uit
  de amateurtijd horen wel in de prijzenkast (erelijst/palmares), gemarkeerd als amateurtijd
  (besluit 10-12-2026).
- Staat een speler alleen in de aangekondigde opstelling (voorbeschouwing) en noemt het verslag hem
  niet, dan geldt hij voorlopig als speler van die wedstrijd, tot een bron iets anders zegt. Dat staat
  dan in `spelers_notitie` (besluit Dave 16-12-2026, bij het onderzoek naar Gijs Nass).
- Noemt een verslag een doelman, dan stond die in het doel, ook als een ander toen de vaste keeper was. Alleen een
  verslag van hetzelfde duel dat uitdrukkelijk een andere doelman noemt, geeft twijfel (besluit Dave 30-12-2026, bij
  VVV – Helmond 20-1-1924).

### Selecties en jubilea
- Iedereen die in een seizoen voor VVV speelde, hoort bij de selectie van dat seizoen, ook als
  hij op geen enkele officiële selectielijst staat.
- Het debuut is het eerste officiële duel; oefen- en toernooiduels tellen daarvoor niet. Staat een speler
  eerder in een oefen- of toernooiduel, dan toont de site dat apart als "eerste wedstrijd" (besluit Dave
  10-12-2026).
- Persoonlijke jubilea en mijlpalen (duels, goals, debuut, ranglijst passeren) alleen voor mensen die nu
  bij de club zijn (huidige selectie en staf). Verjaardagen ("jarig deze week") voor iedereen, ook
  oud-spelers en clubmensen (besluit Dave 10-12-2026).
  Wie met een bekende geboortedatum maar zonder sterfdatum 110 jaar of ouder zou zijn, geldt als overleden, datum onbekend (`ovl`,
  berekend bij de bouw; nooit een verzonnen datum; zonder geboortedatum niet; besluit Dave 29-12-2026).
- Jeugd- en tweede elftallen (Jong PSV, FC Neuss 2 …) krijgen het logo van de moederclub (besluit Dave
  10-12-2026).

## Bronnen

- **Profvoetbal:** gegevens altijd controleren met minimaal twee onafhankelijke bronnen. Uitzondering: het aantal toeschouwers (besluit Dave 12-12-2026), de scheidsrechter (14-12-2026) en de kaarten (besluit Dave 19-12-2026) mogen uit één bron komen; latere bronnen dienen als controle (bij kaarten uit één bron toont de site "één bron", `een_bron_velden`).
  Voorbeelden: Wikipedia, Delpher, voetbal.com, Transfermarkt, RSSSF, voetbalarchieven.nl,
  kranten en boeken.
  Alle Wikipedia-artikelen (elke taal) tellen samen als één herkomst, per gegeven (uitslag, doelpunten, opstelling enz.);
  twee Wikipedia-artikelen zijn dus geen twee onafhankelijke bronnen. Ze blijven allebei in de bronnenlijst staan
  (uitwerking van deze regel, 29-12-2026; telling in `pipeline/herkomst.py`).
- **Amateurtijd:** één bron mag (`een_bron: true`).
- **Beheerscherm:** wat Dave zelf via het beheerscherm invoert, mag op één bron rusten
  (besluit 07-12-2026). Het krijgt dan de markering voor één bron.
- **Voetbalarchieven.nl** is een volwaardige bron. Alle gegevens mogen gebruikt worden, ook
  scoreverlopen, en zo krijgt een wedstrijd er een bronvermelding bij (besluit 10-12-2026).
  Voor de twee-bronnenregel telt voetbalarchieven.nl als één van de bronnen. Alleen ontbrekende
  toeschouwers en scheidsrechters bij profwedstrijden mag deze bron in zijn eentje aanvullen,
  zonder markering voor één bron (besluit 06-12-2026).
  Elke week controleert de automatische invoer achteraf de duels van het lopende seizoen met voetbalarchieven.nl
  (`pipeline/controle_va.py`): die bron mag dan een onbesliste waarde beslissen, en bij verschil volgt een melding.
  Invoer van Dave blijft winnen (besluit Dave 20-12-2026).
- **Toeschouwers en doelpuntminuten** (besluit Dave 15-12-2026): de site volgt Transfermarkt en het clubarchief,
  tenzij twee bronnen iets anders aangeven. Een afwijkend aantal toeschouwers of een afwijkende doelpuntminuut in
  één bron geldt als beoordeeld; `build_data.py` zet die beoordeling automatisch. Geven twee bronnen een andere
  waarde, dan volgt de site die twee (in `match_fix.json`, met de bronnen in `wedstrijd_bronnen.json`).
  **Aanvulling 26-12-2026** (besluit Dave: "Ja je mag minuut van andere bron gebruiken" en "Blessure tijd mag je wel bijv 92
  zeggen natuurlijk dat is gewoon"):
  - *Blessuretijd:* staat bij ons 45, 90, 105 of 120 en geeft een andere bron 45+2, 90+3 enzovoort, dan neemt de site die
    blessuretijd over. Schrijfwijze "90+2", niet "92" (92 is de verlenging in een bekerduel); een "92" in een duel zonder
    verlenging is 90+2. Dit geldt bij elk doelpunt; een bron die gewoon 90 zegt, spreekt het niet tegen. Staat bij ons al 90+2
    en zegt een bron 90, dan blijft het 90+2.
  - *Eén minuut verschil:* steunt alleen het clubarchief onze minuut en geeft een andere bron een minuut eerder of later, dan
    neemt de site de minuut van die bron over. Dit vervangt de regel hierboven alleen bij precies één minuut verschil.
  - Verschillen de bronnen onderling: Transfermarkt gaat voor; anders de minuut van de meeste onafhankelijke herkomsten (de
    kranten met het persbureaulijstje tellen samen als één); anders Wikipedia, dan voetbal.com, dan een krant. Zwakke bronnen
    (statarea.com, soccerpunter.com) tellen niet.
  - Niet bij twee of meer minuten verschil, niet als een andere bron onze minuut steunt, niet bij duels waarover Dave het
    scoreverloop al besliste, niet bij een doelpunt met een open verschil in maker, volgorde of soort, en niet als de
    volgorde van de standen of het aantal doelpunten per helft dan niet meer klopt.
  - De keuze per doelpunt (was, wordt, bron) staat in `pipeline/minuten_andere_bron.json`, gemaakt door
    `pipeline/minutenregel.py`, met de overgeslagen gevallen en hun reden onder `niet_toegepast`.
- Elke bron die een wedstrijd met gegevens noemt, telt mee.
- **Clubarchief** (de oude historiesite) telt alleen als bron voor wedstrijden die echt van de
  historiesite komen. Op termijn verdwijnt het als bron, omdat deze site de historiesite opvolgt.
  Werklijst: "Uitslag alleen uit het clubarchief" in [`CONTROLE.md`](CONTROLE.md).
- **Wikipedia-seizoenspagina's** (besluit Dave 24-12-2026): de tabellen met oefenwedstrijden op de seizoenspagina's van VVV
  ("VVV in het seizoen …", "FC VVV in het seizoen …", "VVV-Venlo in het seizoen …") tellen als tweede bron naast het clubarchief,
  ook al noemen ze zelf geen bron.
- **Geboorte- en sterfdatums** (besluit Dave 24-12-2026): een bidprentje en een overlijdensbericht gaan boven voetbal.com en
  Wikidata. Geven alleen voetbal.com en Wikidata samen een andere datum, dan is dat geen reden om onze datum te wijzigen: het
  verschil wordt gemeld en eerst gezocht naar een bidprentje of overlijdensbericht. Aanleiding: bij 3 van de 5 onderzochte
  gevallen gaf het bidprentje onze datum gelijk. Correcties en bronwissels staan in `pipeline/persoon_correcties.json`.

### Per wedstrijd
- Elke wedstrijd krijgt een lijst van bronnen. Per bron staat erbij wat die bron bevestigt
  (`velden`) en waar ze afwijkt van de site (`verschillen`). Bronbestand:
  `pipeline/wedstrijd_bronnen.json`, op de site `bronnenlijst`.
- Is een verschil beoordeeld, dan komt de uitkomst als `beoordeling` bij die bron. Het verschil
  geldt dan niet meer als open punt.

### Weergavenaam
- Is de volledige naam van een persoon bekend, dan is de weergavenaam de (eerste) voornaam met de achternaam, niet voorletters of
  alleen de achternaam; de oude vorm komt in `schrijfwijzen`, het ID blijft gelijk (besluit Dave 29-12-2026). Voetbalnamen als
  Luizinho blijven.
- Een roepnaam uit een bron die VVV noemt (bijvoorbeeld een overlijdensbericht) gaat voor de eerste doopnaam (besluit Dave 29-12-2026).

### Levensdata met waarschijnlijke koppeling
- Passen naam en leeftijd bij een akte of bidprentje, maar noemt geen bron de persoon en deze gegevens samen, dan mogen de levensdata
  erin met een notitie dat de koppeling waarschijnlijk is (besluit Dave 29-12-2026). Zet dan ook de vlag `koppeling: "waarschijnlijk"`
  in `pipeline/personen_extra.json` (in data.json `kop`); de site toont bij die persoon één keer de vaste regel "Levensdata
  waarschijnlijk: naam en leeftijd passen, maar geen bron noemt de speler en deze gegevens samen." in nl/de/en (besluit Dave
  30-12-2026). Is de koppeling later bewezen (bijv. een overlijdensbericht dat VVV noemt), dan gaat de vlag eraf. `scripts/check.py`
  waarschuwt als een notitie "koppeling … waarschijnlijk" zegt en de vlag ontbreekt. Een uitleg die alleen bij één persoon hoort,
  komt in `toelichting` (nl/de/en).

### Bronvermelding
- Houd bronvermeldingen schoon: geen naam van Dave en geen bestandsnamen. Noem de krant met de
  datum, bijvoorbeeld "Venlosche Courant 1954-09-06". Knipsels van Dave komen meestal uit het
  Noord-Limburgs Dagblad of de Venlosche Courant.
- Doelpuntminuten uit kranten worden als concrete minuut ingevoerd, ook als ze bij benadering zijn.
- Interne opmerkingen staan niet op de site (besluit Dave 29-12-2026): besluiten met de naam van Dave, verwijzingen naar werkdocumenten
  en bestanden, "historiesite"/"oude site" (op de site: "clubarchief") en "beheerder" (op de site: "redactie"). De brondata mag ze
  houden; de bouw haalt ze er bij publicatie uit (`pipeline/publicatie.py`, zie DATAMODEL, Publicatiefilter). Wat alleen intern is,
  kan in de brondata tussen `[[intern: …]]`. Uitleg voor de lezer ("één bron", "koppeling waarschijnlijk, niet rechtstreeks
  bewezen") blijft staan.

### Delpher (via de shell)
Data-chats mogen zelf krantenverslagen zoeken in Delpher via de SRU-API van de KB, met curl vanuit
de shell (getest 10-12-2026). Gebruik niet WebFetch op delpher.nl: de zoekpagina's draaien op
JavaScript.

**Zoeken.** Query altijd URL-encoden, bijv. met
`python3 -c 'import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))' '<QUERY>'`:

```
https://jsru.kb.nl/sru/sru?operation=searchRetrieve&version=1.2&x-collection=DDD_artikel&recordSchema=ddd&maximumRecords=50&startRecord=1&query=<QUERY>
```

- `operation` en `version` zijn verplicht. Zonder die twee geeft de API een foutmelding
  ("Mandatory parameter not supplied").
- Het aantal treffers staat in `<srw:numberOfRecords>`. Bladeren gaat met `startRecord`
  (51, 101, …).
- De resultaten staan **niet** op datum gesorteerd. Sorteer zelf op `dc:date`.

**Query-syntax (CQL).** Voorbeelden:

```
VVV AND date within "01-09-1937 31-12-1937"
VVV AND papertitle="Nieuwe Venlosche courant" AND date within "01-01-1937 31-12-1937"
VVV AND (Tegelen OR Blerick) AND date within "10-10-1937 12-10-1937"
```

- Datums in de query als `DD-MM-JJJJ`. In de resultaten staat `dc:date` als
  `JJJJ/MM/DD 00:00:00`.
- Zoek op `VVV` zonder punten. `"V.V.V."` tussen aanhalingstekens geeft 0 treffers. `V.V.V.`
  zonder aanhalingstekens vindt elke losse "V" (duizenden onbruikbare treffers). Wil je ook de
  OCR-schrijfwijze met spaties meenemen, gebruik dan `(VVV OR "V V V")`.

**Kranten**
- In Delpher: "Nieuwe Venlosche courant" (beste lokale bron), "Limburger koerier", en landelijke
  bladen (De Telegraaf, De Tijd, De Volkskrant) voor uitslagen en standen.
- Niet in Delpher: Noord-Limburgs Dagblad (zoeken op die titel geeft 0 treffers). Die knipsels
  levert Dave zelf aan.

**Velden per record:** `dc:title`, `dc:date`, `ddd:papertitle`, `dc:identifier` (OCR-URL),
`ddd:metadataKey`.

**Volledige tekst.** `curl -sSL "<dc:identifier>"` geeft XML met de kop in `<title>` en de tekst in
`<p>`-alinea's. De URL wijst naar resolver.kb.nl en eindigt op `:ocr`. `-L` is nodig, omdat de
`http://`-link doorverwijst naar `https://`.

**Werkwijze**
- Zoek rond de wedstrijddatum: de dag ervoor tot en met twee dagen erna.
- Haal uitslag, opstelling, doelpuntenmakers en stadion uit de OCR-tekst.
- Ruwe zoekresultaten en OCR-tekst horen in een werkmap buiten de repo, nooit in de repo.
- OCR bevat fouten in namen en cijfers. Controleer namen tegen bestaande spelers in de data.
  Twijfelgevallen meld je in [`STATUS.md`](STATUS.md); niet gokken.
- Bij tegenstrijdige bronnen gaat aangeleverd materiaal (de boeken "75 jaar V.V.V. '03" en "Van
  Gijs tot Mikan", en knipsels) voor op Delpher.
- Neem gegevens over, geen lappen artikeltekst.
- Houd het netjes: korte pauze tussen requests (bijv. `sleep 1`), geen massale downloads.

**Bronvermelding:** krantentitel + datum, net als bij aangeleverde knipsels (zie
*Bronvermelding*), eventueel met de link
`https://www.delpher.nl/nl/kranten/view?identifier=<ddd:metadataKey>`.

## Inhoud en media

- Geen links naar de oude historiesite, niet in data, media en de site, en het adres ook niet in scripts en documentatie; geen letterlijke tekst van die site in gepubliceerde velden (besluit Dave 24-12-2026).
- Video's (YouTube, eigen wedstrijdbeelden, dvd's) mogen heel of als fragment op de site. Een
  fragment staat in `fragment: {van, tot?}` (besluit 10-12-2026).
- Eigen video's (wedstrijdbeelden, dvd's) worden alleen als **fragment** opgeslagen, nooit heel: de inbox
  knipt elk fragment los en bewaart de rest niet. YouTube en Beeld en Geluid worden alleen gelinkt
  (besluit Dave 11-12-2026). Uitzondering (besluit Dave 23-12-2026): de uitgesplitste dvd-video's in
  `pipeline/beelden/videos_aanlevering.json` staan heel op de site, ook de volledige wedstrijden en films.
- Interviews en reacties na een duel (tag `interview`), volledige wedstrijden (tag `volledige wedstrijd`) en
  losse doelpunten (tag `doelpunt`) worden altijd aan de wedstrijd gekoppeld, ook als
  die al een samenvatting heeft: meer beelden kan geen kwaad (besluit Dave 16-12-2026). Voor
  samenvattingen blijft gelden: één per duel; heeft een duel al een ESPN- of KKD-samenvatting, dan geen
  tweede (besluit 15-12-2026). Seizoensoverzichten, documentaires, kampioens- en promotiereportages en
  huldigingen krijgen alleen een seizoenskoppeling, geen wedstrijd (besluit Dave 17-12-2026).
- Foto's waarvan de rechten nog niet geregeld zijn, staan beschreven in
  de beeldbank met status `wacht_op_rechten` en komen pas op de site als de toestemming er is
  (Dave, Delpher-concept 11-12-2026: lege toestemming = rechten nog niet geregeld).
- De beeldbank bevat alleen VVV's eigen logo's. Logo's van tegenstanders zijn site-assets
  (`site/logos/`, `pipeline/clublogos.json`).
- Foto's van VVV-Venlo en Voetbal International mogen gebruikt worden (er is toestemming).
- Krantenfoto's via Delpher mogen gebruikt worden (toestemming Delpher, contact Dave 11-12-2026), met
  krant en datum als bron. Het jubileumboek "75 jaar V.V.V. '03" (1978) mag gebruikt worden (goedgekeurd
  door VVV '03, 11-12-2026).
- De site is in het Nederlands, Duits en Engels (zie Talen).

### Talen

Besluit Dave 23-12-2026: de site is Nederlands, Duits en Engels. Alles wat vanaf nu wordt toegevoegd, komt
in alle drie de talen.
- Vaste siteteksten (menu, knoppen, kopjes, labels, filters, meldingen): rol D zet ze direct in het
  Nederlands, Duits en Engels (`$t()` in `site/assets/app.js`, vertalingen in `site/assets/i18n/de.js` en
  `en.js`). `pipeline/test_claude.js` faalt als een tekst in het Duits of Engels ontbreekt.
- Teksten uit de data (notities, verhalen, tijdlijn, bijschriften, weetjes en zinnen uit `week.json` en
  `stats.json`) blijven voorlopig Nederlands. Ze krijgen een Duitse en Engelse versie zodra er
  vertaalvelden voor zijn (laag 2, rollen C/A/B/E; het datamodel krijgt die velden eerst in `docs/DATAMODEL.md`).
- Namen van personen, clubs, kranten en stadions en citaten worden niet vertaald. Namen van competities,
  toernooien en bonden ook niet; waar nodig staat een korte uitleg tussen haakjes (`KNVB Beker (Pokal)`).
- Vaste termen (akkoord Dave 23-12-2026; zo staan ze in menu en titels):

  | Nederlands | Duits | Engels |
  |---|---|---|
  | W-G-V | S-U-N | W-D-L |
  | Trainer | Trainer | Manager |
  | Oefenduel | Freundschaftsspiel | Friendly |
  | Nacompetitie | Nacompetitie (Play-offs) | Play-offs |
  | KNVB Beker | KNVB Beker (Pokal) | KNVB Beker (cup) |
  | Eerste / Tweede Divisie | naam blijft; alleen in de legenda van de seizoenen "(2. Liga)" / "(3. Liga)" | idem, "(second tier)" / "(third tier)" |
  | Periodetitel | Periodentitel | Period title |
  | Amateurtijd | Amateurzeit | Amateur era |
  | Betaald voetbal | Profifußball | Professional football |
  | Gestaakt / teruggetrokken | abgebrochen / zurückgezogen | abandoned / withdrawn |
  | Palmares (menu: Records en palmares) | Titel (Rekorde und Titel) | Honours (Records and honours) |
  | Spelers en clubmensen | Spieler und Vereinsleute | Players and club people |
  | Historie VVV-Venlo (merknaam) | Geschichte VVV-Venlo | VVV-Venlo history |
- Functies van clubmensen en omschrijvende terreinnamen ("Sportpark in Wanssum") uit de data gaan via `$tv()`: alleen de omschrijving
  wordt vertaald, niet de plaatsnaam; echte stadionnamen blijven staan. `pipeline/test_claude.js` faalt als een functie of zo'n
  terreinnaam in het Duits of Engels ontbreekt.
- De taal staat niet in de adressen (`#/...`); de bezoeker kiest NL / DE / EN rechtsboven (bewaard in de
  browser), anders geldt de browsertaal als die Duits of Engels is, anders Nederlands.

## Taakverdeling

- **Claude:** research, data en backend (`pipeline/`, gegenereerde sitebestanden, beeldbank,
  `docs/`, `scripts/`).
- **De site** in `site/` (`index.html`, `assets/`, `verhalen/`) is van rol D. Er is één site, gemaakt door Claude; de
  ChatGPT-versie is verwijderd en `site/claude/` is alleen nog een doorverwijzing (besluit Dave 20-12-2026). Andere AI's werken
  alleen in opdracht van Dave ([`AGENTS.md`](../AGENTS.md)).
- **Dave:** eindredactie, keuzes, contact met de club en het beheerscherm.
- Er is **één automatisch updatemechanisme** (besluit Dave 12-12-2026): na elke wedstrijd voert
  `wedstrijd-invoeren.yml` het duel in uit twee bronnen (ESPN + het clubverslag op vvv-venlo.nl, of
  ESPN + Wikipedia als die er eerder is; alleen wat beide gelijk geven; Wikipedia vult kaarten, scheidsrechter en toeschouwers
  daarna aan) als item in de wachtrij van het beheerscherm; `beheer-bouwen.yml` verwerkt, bouwt en
  publiceert. Dezelfde weg dus als Daves eigen invoer. Wat de automatische invoer openlaat
  (één bron, verschil tussen bronnen), vult Dave of een datachat aan via het beheerscherm of
  [`UPDATE.md`](UPDATE.md) (handmatige terugvaloptie). Er komt geen tweede route bij.
  **Moment van invoer** (besluit Dave 14-12-2026): een uur na afloop van het duel. Afloop = aanvang
  + 115 minuten; de aanvangstijden komen uit `pipeline/fx_override.txt`, `pipeline/aftraptijden.json` (chat A, twee bronnen)
  of, voor wat daar nog ontbreekt, uit ESPN (`pipeline/aftrap.json`, `scripts/aftrap_ophalen.py`), in die volgorde. De regels staan op één plek: `pipeline/aftrap.py`.
  **Tweede bron** (besluit Dave 14-12-2026, "club tweede en dan wiki aanvulling"): het clubverslag op vvv-venlo.nl/nieuws is de
  tweede bron bij de eerste invoer (sneller dan Wikipedia); Wikipedia vult daarna aan (`wedstrijd_invoeren.aanvulling`).

### Chatverdeling

| Chat | Terrein |
|---|---|
| **A** Data-prof | profwedstrijden vanaf 1954: `pipeline/` (bronbestanden, `build_data.py`, `build_controle.py`), `wedstrijd_bronnen.json`, `docs/CONTROLE.md`, `docs/SEIZOENSTATUS.md`, `docs/ONDERZOEK.md` |
| **B** Data-amateur | amateurtijd vóór 1954 en KNVB najaar 1954: `pipeline/amateur/`, `knvb_najaar1954.json`, `scripts/merge_voetbalarchieven.py` |
| **C** Schema & automatisering | `docs/DATAMODEL.md`, `docs/UPDATE.md`, `.github/workflows/`, `scripts/check.py`, `fmt`, de regelbestanden (`CLAUDE.md`, `AGENTS.md`, `README.md`, de rolbestanden in `.claude/agents/` en de teamopdracht in `.claude/skills/team/`), en alle afgeleide waarden: `build_stats.py` → `site/stats.json`, `build_week.py` → `site/week.json` (jubilea, mijlpalen, weetjes), `stadions.py` (stadion per wedstrijd), de automatische verwerking van het beheerscherm (`verwerk_wachtrij.py`, `beheer_laag.py`, `pipeline/beheer/beheer_data.json`, `beheer-bouwen.yml`) |
| **D** Frontend | de site: `site/index.html`, `site/assets/`, `site/verhalen/`, `site/claude/` (doorverwijzing) |
| **E** Beeldbank | `pipeline/beelden/`, `build_beelden.py`, `site/foto/`, `site/logos/`, `site/clublogos.json`, R2-inbox, `docs/BEELDEN.md`, `docs/MEDIA.md`, `docs/BEELDBANK-R2.md`, `docs/GEMEENTEARCHIEF.md` |
| **F** Beheersite | `beheer/`, `pipeline/beheer/` (formaat van de wachtrij) |

- **Ruwe data en afgeleide waarden zijn gescheiden** (besluit 10-12-2026). A en B leveren de
  ruwe gegevens (wedstrijden, opstellingen, personen, stadions). C rekent daar alles uit af:
  tellingen, debuut/afscheid, jubilea, mijlpalen, records, weetjes, trainers, scheidsrechters,
  tijdlijn en stadiongeschiedenis. Afgeleide waarden worden **niet** in de site berekend: de site leest
  ze uit `stats.json` en `week.json`.
- **Geen tellingen in de html-site** (besluit Dave 10-12-2026). Alle tellingen en statistieken
  (aantallen duels, W-G-V, doelpunten, minuten, kaarten, gemiddelden, ranglijsten, records,
  reeksen, leeftijden, jubilea, mijlpalen) staan in de scripts. Wordt de data aangevuld, dan komt
  het resultaat zo vanzelf op de site. De site toont, filtert, sorteert en zoekt alleen.
  Uitzondering (besluit Dave 10-12-2026): bij een lijst die de bezoeker zelf gefilterd of gezocht
  heeft, mag de site de **zichtbare rijen** optellen: het aantal, W-G-V en doelpunten voor en
  tegen (bijv. "37 wedstrijden, 15-10-12, 52-48"). Dat is optellen wat er op het scherm staat,
  zonder telregels: welke duels officieel zijn, staat al in de data. Al het andere (ranglijsten,
  records, gemiddelden, leeftijden, minuten, jubilea) blijft in de scripts. Mist de site een
  getal, dan vraagt D het aan chat C (STATUS.md) en rekent hij het niet zelf uit.
- **Invoer uit het beheerscherm wint** (besluit Dave 10-12-2026). Wat Dave in `beheer/beheer.html`
  invoert, wordt automatisch verwerkt (`pipeline/verwerk_wachtrij.py` → `pipeline/beheer/beheer_data.json`,
  workflow `beheer-bouwen.yml`) en gaat bij de bouw boven alle andere bronnen, ook boven gegevens met
  twee bronnen. Eén bron is genoeg. Geen datachat verwerkt de wachtrij nog met de hand. Vindt een
  datachat een bron die afwijkt van Daves invoer, dan overschrijft hij die niet, maar meldt hij het
  verschil in STATUS.md; Dave beslist. Welke invoer van Dave afwijkt van de andere bronnen, staat in
  `pipeline/beheer/overschreven.json` (gegenereerd).
  **Aanscherping (besluit Dave 16-12-2026):** "beheer wint" geldt alleen voor wat Dave zelf invoert (`door: "Dave"`,
  via `beheer.html`) en voor items die een chat invoert op een uitdrukkelijk besluit van Dave over die waarde.
  Automatische invoer (`door: "automatisch"`, `wedstrijd_invoeren.py`) en items waarbij een chat zelf tussen bronnen
  kiest, zijn gewone brondata: daarvoor geldt de regel voor toeschouwers en doelpuntminuten hierboven (twee bronnen
  anders → de site volgt die twee; bevestigen twee of meer bronnen de automatische waarde, dan blijft die staan, besluit Dave 16-12-2026). Uitvoering: `pipeline/gezag.py` (zie UPDATE.md en DATAMODEL.md, Beheerlaag).
- Elke chat wijzigt alleen zijn eigen terrein. Heeft hij iets nodig van een ander terrein, dan
  meldt hij dat onder "Klaar voor andere chat" in [`STATUS.md`](STATUS.md). Voor verzoeken van de
  site (D) aan de data blijft [`VERZOEKEN.md`](VERZOEKEN.md) bestaan.
- Ieder werkt alleen zijn eigen kopje in `STATUS.md` bij. Iedereen leest `AFSPRAKEN.md`, maar
  alleen Dave (of een chat in zijn opdracht) past het aan.

### Rollen als team (besluit Dave 19-12-2026)

De zes chats werken ook als team: een coördinator verdeelt het werk over de rollen en zet
meldingen door naar de juiste rol. Je start het team in een sessie op claude.ai/code met
`/team <opdracht>` (zonder opdracht pakt het team de open punten uit `STATUS.md` op); de
coördinator staat in `.claude/skills/team/SKILL.md`. Zodra Projects op claude.ai/code beschikbaar
is, kan hetzelfde team daar als project draaien. Elke rol heeft een rolbestand in
`.claude/agents/`:

| Rol | Rolbestand |
|---|---|
| A Data-prof | `data-prof` |
| B Data-amateur | `data-amateur` |
| C Schema & automatisering | `schema-automatisering` |
| D Frontend | `frontend-claude` |
| E Beeldbank | `beeldbank` |
| F Beheersite | `beheersite` |

- De rolbestanden vatten samen en verwijzen hierheen. Dit document blijft leidend; het terrein
  per rol is de tabel onder *Chatverdeling*.
- Een thread of subagent neemt precies één rol en houdt zich aan dat terrein.
- De overdracht blijft lopen via "Klaar voor andere chat" in [`STATUS.md`](STATUS.md).
