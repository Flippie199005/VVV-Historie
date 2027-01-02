# Status per chat

Elke chat werkt alleen zijn eigen kopje bij. Wat een andere chat moet oppakken, staat onder
**Klaar voor andere chat**, met de naam van die chat erbij. De regels staan in [`AFSPRAKEN.md`](AFSPRAKEN.md).

_Beginstand 10-12-2026, opgemaakt uit de repository (commit `51a8c6d`)._

## A – Data-prof

**Af**
- **Soort club voor de tegenstanders (2-1-2027, besluit Dave).** `pipeline/clubsoort.json`: 405 van de 560 tegenstanders zonder soort
  ingevuld (prof 123 plus 6 via `moeder`, amateur 230, overig 52); nog 149 zonder soort (CONTROLE.md). `stats.json` ongewijzigd.
  - Nederland: bron is de Wikipedia-lijst van betaaldvoetbalclubs in Nederland; een Nederlandse club die er niet op staat is amateur.
    Per geval nagelezen: HVV Helmond (= Helmond, prof), VV Baronie (Baronie-DNL, prof), SV DOSKO (prof), RKSV Sittardia, Roda Sport,
    Rapid JC (Sittard, Sittardsche Boys, Kerkrade, Bleijerheide en Juliana gingen in een fusie op: amateur), SC Helmondia. Naamgenoten
    (Velocitas uit Breda, Wilhelmina uit Roermond en Maastricht, Emma uit Treebeek) zijn amateur. De lijn staat in AFSPRAKEN (*Telregels*).
  - Combinaties van profclubs (PSV, Roda JC, RKC Waalwijk, 1. FC Köln) via `moeder`, besluit Dave 2-1-2027; combinaties met amateurs,
    gelegenheids-, militaire, bonds- en nationale elftallen `overig`. FC VVV (B) en (C) prof (eigen elftallen van VVV).
  - Buitenland: prof voor clubs die in een profdivisie speelden (Bundesliga, 2. Bundesliga, 3. Liga, Oberliga West; Belgische eerste klasse;
    Football League; buitenlandse topdivisies), met het Wikipedia-artikel van de club als bron. Die artikelen zijn niet elk afzonderlijk
    opgehaald: Wikipedia liet door de limiet op verzoeken maar een tiental pagina's toe. Dorps- en regionale clubs en vooroorlogse Duitse
    clubs zonder latere profclub zijn onbekend gebleven.
  - **Correctie (2-1-2027):** bij de clubs waarvan het artikel niet is gelezen staat nu als bron "algemeen bekend als profclub; nog niet
    nagekeken" (103 buitenlandse profclubs en ADO); Jong Genk en RSCA Futures: "beloftenelftal van de profclub; nog niet nagekeken". De soort
    blijft staan. Alleen de Nederlandse lijst en de zeven gelezen artikelen (HVV Helmond, VV Baronie, SV DOSKO, RKSV Sittardia, Roda Sport,
    Rapid JC, SC Helmondia) staan als bron.
- **1960-61, besluit Dave 1-1-2027 ("je mag de krant volgen dat is bron die we hebben").** `match_fix.json`, `wedstrijd_bronnen.json`,
  `stadions.json`:
  - Feyenoord – VVV 8-1-1961 (3-3): verloop volgens de kranten, 0-1 Teeuwen, 1-1 Schouten (8), 2-1 Van der Gijp (24), rust, 2-2 Frans de
    Bruin, 3-2 Moulijn (67), 3-3 Sleven (89); 0-1 en 2-2 zonder minuut (5/6 en 55/56 staan gelijk). Notitie: De Gooi- en Eemlander en het
    spelverloop in het Limburgsch Dagblad noemen Sleven (verschil beoordeeld). Sleven 1 doelpunt minder (116), De Bruin 1 meer (16);
    verder geen totaal veranderd (stats.json per speler vergeleken).
  - Strafschoppen gemarkeerd: Van den Hurk (NOAD, 8-1), Smeets (Rapid JC, 2-4), Hanek (DOS, 0-1), Rutten (MVV, 3-2), Moulijn (Feyenoord
    thuis, 1-2).
  - Minuten volgens de kranten: Willem II – VVV 4-9-1960 Koopal 63 en 67 (was 77 en 80; drie en twee kranten); VVV – PSV beker 25-5-1961
    1-0 De Meulemeester 57 (was 46): 56 (Limburgsch Dagblad, "11e minuut van de tweede helft") en 57 (De Nieuwe Limburger, "57ste
    minuut") staan gelijk, de letterlijk genoemde minuut gaat voor (één bron, `een_bron_velden`).
  - VVV – PSV beker: `plaats` Eindhoven, stadion Philips Stadion via `stadions.json` → `wedstrijden` ("op eigen terrein" van PSV,
    Limburgsch Dagblad; "op het terrein van de Eindhovense ploeg", De Volkskrant), met notitie.
  - Blijven zo: NOAD – VVV 0-1 De Meulemeester, Alkmaar '54 – VVV 0-3 Sleven, scheidsrechter Lau van Ravens (Elinkwijk).
- **Krantenonderzoek 1960-61 (1-1-2027, opdracht Dave).** Alle 243 artikelen uit de aanlevering zelf nagelezen (OCR via de KB-resolver);
  ingevoerd via `match_fix.json` en `wedstrijd_bronnen.json` (kranten met `velden`, `noemt_minuten` en verschillen). In de 40 officiële
  duels: ruststand ontbrak bij 28, nu bij 0; doelpunten zonder minuut 112 van 145 (29 duels), nu 28 (15 duels); scheidsrechter ontbrak
  bij 5, nu bij 1 (Roda Sport: alleen "de Eindhovense referee"); toeschouwers HVC 4.000 (Het Parool).
  - Volgorde van de doelpunten volgens de kranten in 15 duels (ADO uit en thuis, DOS uit en thuis, NOAD thuis en uit, MVV thuis en uit,
    Rapid JC, NAC, Willem II thuis, Fortuna '54 uit, Alkmaar '54 uit, DWS uit, Feyenoord thuis); telkens minstens twee onafhankelijke
    kranten, gelijk aan de ruststand. Makers en aantallen gelijk: `stats.json` per speler vóór en na vergeleken, duels en doelpunten
    van alle 859 spelers ongewijzigd.
  - Minuten: bestaande minuten (TM, clubarchief) blijven staan; een nieuwe minuut alleen als de meeste onafhankelijke herkomsten
    dezelfde minuut geven (persbureaulijstjes samen één herkomst, twee artikelen uit één krant één bron). Bij een gelijke stand geen
    minuut. Op één krant: De Valk 0-1, Fortuna '54 beker 1-3 en MVV thuis 5-2 (`een_bron_velden`). HVC 3-2 (verlenging) zonder minuut:
    107 en 108 staan gelijk.
  - Scheidsrechters: De Valk Gerard van Oostrom, Sittardia Cees Arkenbout, Fortuna '54 (beker) Jan Bronkhorst, HVC Dries van Leeuwen
    (de kranten noemen alleen de achternaam; de enige scheidsrechter met die naam in deze jaren).
  - Wisselminuten: Willem II uit (Cordang voor Swinkels, 80), Sittardia (46), Sparta (Steegh voor Teeuwen, 40).
  - Rode kaarten VVV – GVAV 9-4-1961: Tardy 85, Willy Erkens 86 (Het Vrije Volk, De Nieuwe Limburger; `een_bron_velden` kaarten).
  - Gemiste strafschoppen in de notitie: PSV uit 3-4-1961 (Van der Kuil), GVAV thuis (Kuiper), Roda Sport (Kikken), MVV thuis
    (Van den Hurk).
  - Oefenduels: Kreis Elftal Moers (verloop, rust 0-0, 2.000 toeschouwers) en NEC uit (verloop, rust 1-2, avondwedstrijd in De Goffert;
    datum en uitslag nu met twee kranten). Wissen, Siegen en Patro Eisden: niets nieuws. VVV – SC Irene blijft onbevestigd.
- **Buskes en Drost (29-12-2026, door B):** Th. Buskes ook erevoorzitter (genoemd september 1948, seizoen 1948-1949), Jac. Drost als
  2e penningmeester (juni 1914).
- **Bestuur 1914 en Th. Buskes (29-12-2026, besluit Dave, ingevoerd door B in opdracht):** `club.txt`, artikelen zelf gelezen
  (Nieuwe Venlosche Courant 16-5-1914, Limburger Koerier 13-6-1914). Theo Spreuwenberg (penningmeester, gekozen mei 1914; * 22-3-1890
  Venlo, † 5-2-1956 Venlo, geboorte- en overlijdensakte) en Th. Buskes (1e secretaris mei 1914, voorzitter genoemd februari 1928;
  * 29-9-1890 Venlo, † 23-11-1974 Venlo, bidprentje), met de interne notitie "Koppeling waarschijnlijk, niet letterlijk bewezen" en de
  familieband (broer en zwager van Ben Spreuwenberg). Verder met de naam zoals in de krant, zonder levensdata: Van Straeten (voorzitter,
  "president"), Reijntjes (tweede secretaris), Jac. Drost (als bestuurslid; de krant: 2e penningmeester), W. Dielen (commissaris).
  Alleen het seizoen 1914-1915 (Buskes ook 1927-1928); geen einddatums.
  - Buskes als erevoorzitter (Dagblad voor Noord-Limburg 24-9-1948) staat alleen in de notitie, en "2e penningmeester" is "bestuurslid":
    die functienamen kent de site nog niet in het Duits en Engels (test faalde). Zie B, *Klaar voor andere chat* (D).
  - **Niet ingevoerd: H. Paes (commissaris 1914).** `build_data.py` koppelt clubmensen op naam aan spelers, dus "H. Paes" zou meteen de speler
    `h-paes` worden (Henri Willem Paes, * 1893). Dat is een samenvoeging zonder bewijs. Voor Dave: invoeren als dezelfde persoon, of met een
    afwijkende naam?
  - Th. Buskes (`th-buskes`, nieuw ID) is niet samengevoegd met speler `buskes` (één duel, 1910-11); advies onder B.
- **Drie clubmensen (29-12-2026, opgave Dave, ingevoerd door B in opdracht):** `club.txt` + `persoonsbronnen.json`, bidprentjes
  Gemeentearchief Venlo zelf gelezen via Open Archieven. Sjraar Braem 24-10-1929 Lottum – 15-11-1988 Hout-Blerick; Sten van de Walle
  9-2-1935 Hulst – 21-11-2001 Venlo; Geert Beusker 9-4-1928 – 27-5-1990 (het prentje noemt geen plaatsen, dus overlijdensplaats Venlo
  uit de opgave niet ingevuld). Notitie: koppeling met het bidprentje waarschijnlijk, niet rechtstreeks bewezen.
- **22 geboorte- en sterfdatums (29-12-2026, opgave Dave).** `personen_extra.json` + `persoonsbronnen.json`: geboortedatum bij 18 jonge spelers (Vilters, Oomen, Custers, Kochanowski, Rijkers, Bogaerts, Van Rijswijk, Verbong, Schrick, Bartu, Vosselman, Thier, Matondo, Horsten, Koops, Vallen, Korsten, Van der Sterren). Wikipedia-selectielijsten zelf nagelezen en gelijk; voetbal.com, Voetbalzone, ESPN, weltfussball.de en worldfootball.net waren hier niet bereikbaar ("door ons niet zelf gelezen"). Roy Oomen staat met deze datum in de Wikipedia-pagina 2016/17 (de pagina 2015/16 bestaat niet); die is als bron genoemd. Bram Verbong en Slone Matondo hebben geen Wikipedia-bron. Beau Vilters: overleden 14-6-2015 te Roermond, ds L1 Nieuws; de tweede bron heet op de site "1Limburg 17-6-2015" (titel en doodsoorzaak nergens gepubliceerd). Jeu Lommen: overleden 11-1-1994, geboren en overleden te Venlo, volgens het bidprentje (zelf gelezen via Open Archieven; geboortedatum gelijk). `club.txt`: H. van Strien geboren 15-8-1903 te Rotterdam (bidprentje zelf gelezen; sterfdatum en Venlo gelijk), Loek Huibers (12-3-1950 / 19-9-2018) en Jos Rutten (11-11-1962) overgenomen van hun spelersrecord; notitie en bron aangevuld. Niet ingevoerd (opgave): Tissen, Verstappen, Verlijsdonk, Tabakis, Lars Joosten, Stijn Brinkman, Dzurlic, Nabbe, Roel van den Broek, Ramadhani en Klicic. Bouwfix `build_data.py`: `personen_extra.json` vult nu beide records als een ID zowel speler als clubmens is (alleen jeu-lommen; zijn spelersrecord miste de geboortedatum). Niet ingevoerd maar gezien: Wikipedia noemt Bree als geboorteplaats van Jelle van Rijswijk (niet gevraagd, één herkomst).
- **Kees Jansen overleden (29-12-2026, opgave Dave).** `personen_extra.json`: overleden 17-12-2026 te Grubbenvorst, geboren in Den Haag (b 9-1-1952 stond er al; 74 jaar). Bronnen: VVV-Venlo 24-12-2026 (datum, leeftijd, Den Haag) en Haaglanden Voetbal (datum, Grubbenvorst, Den Haag); beide alleen via zoekresultaten gelezen. Grubbenvorst heeft één bron (opgave Dave). Club noemt 75 competitieduels, 5 doelpunten, debuut 12-8-1973: gelijk aan ons. In stats.json alleen overlijdensleeftijd erbij.
- **Herman & Wiel Teeuwen Memorial apart (29-12-2026, besluit Dave).** De 22 gespeelde edities (2004-2026, 2022 geschrapt) hebben nu `soort: "toernooi"` en `toernooi: "Herman & Wiel Teeuwen Memorial"` via `match_fix.json`; `c` blijft `V`, telt nergens mee (stats.json en week.json ongewijzigd). Notitie per duel: oude naam tot 2024 (Herman Teeuwen Memorial), editienummer en winnaar; "w.n.s." vervangen door "winnaar … na strafschoppen". Strafschoppenseries in `pen`: 2007 PSV 7-8, 2008 4-2, 2009 Feyenoord 4-1, 2012 Osasuna 1-4, 2021 Panathinaikos 3-5. Scoreverloop met minuten uit Wikipedia (Herman & Wiel Teeuwen Memorial) ingevuld; geen van de 22 had er een, dus geen afwijkingen. Datum en uitslag van alle edities gelijk aan Wikipedia. 8e editie VVV – Getafe 2-0 (30-7-2011) had geen notitie, nu wel. Balans: VVV won 10 edities (2 na strafschoppen), verloor 12 (3 na strafschoppen). Voor D: het soortfilter toont "Toernooi – Herman & Wiel Teeuwen Memorial" vanzelf; deze duels staan daardoor niet meer onder "Betaald voetbal – Oefenduel".
- **Geert ten Berge (29-12-2026, opgave Dave).** Aangevuld in `personen_extra.json`: geboorteplaats Emmen, overleden 2-8-2000 in
  Assen, met Wikipedia als enige bron (`een_bron`, besluit Dave 29-12-2026); geboortedatum 14-8-1916 klopt al. Vergelijking met
  Wikipedia (Sportclub Venlo '54, NBVB: 8 duels, 4 doelpunten): bij ons ook 8 competitieduels en 4 doelpunten (18-9, 26-9, 2-10 en
  7-11-1954), plus het oefenduel tegen Alkmaar '54 (14-8-1954) dat Wikipedia niet telt. Wikipedia geeft alleen totalen, geen
  duels; geen verschil, niets gewijzigd.
- **Cor de Meulemeester (29-12-2026, opdracht deel 3-5).** Data blijven 25-8-1936 en 7-3-2018; geboorte- en overlijdensplaats Venlo
  (`personen_extra.json`; overlijdensplaats alleen Wikipedia, één bron). Bronnen in `persoonsbronnen.json`: geboortedatum ook
  Dagblad voor Noord-Limburg 29-8-1959 (23e verjaardag die week) en de burgerlijke stand van Venlo (aangiften 21-27 augustus 1936),
  beide zelf gelezen (OCR) maar zonder de dag; voetbalstats.nl, de Floddergats-blog en Omroep Venlo staan als "door ons niet zelf
  gelezen". Loopbaan (Quick Boys, 22-2-1959 VVV, 1962 Sittardia, 1963 DOS, 1964 VVV, 1965 aanvraag Quick Boys) in de notitie, uit vijf
  zelf gelezen artikelen; de fouten "twee seizoenen DOS" (1964) en "38-jarige" (1965) niet overgenomen. Titel en datum van de
  krantjes 1962-1965 niet gecontroleerd (de metadata van Delpher was niet bereikbaar): bronnaam "Krant (Delpher)" met maand en jaar.
  Onze data passen: seizoenen 1959-60 t/m 1961-62 en 1964-65; competitie 96 duels/46 goals (1959-62) en 14/6 (1964-65), gelijk aan
  Wikipedia; profdebuut 23-8-1959. Het debuut in het eerste elftal in een oefenduel tegen Wormatia Worms (augustus 1959, De Kraal)
  staat niet in zijn opstellingen: de twee Wormatia-duels (4 en 9-8-1959) hebben geen opstelling. stats.json ongewijzigd.
- **Mikan Jovanovic, geboortedatum 28-9-1946 (was 20-10-1947; besluit Dave 28-12-2026, S017 verwerkt).** Bron: Persoonlijke
  kring, in `persoon_correcties.json` en `persoonsbronnen.json`; Wikipedia (20-10-1947) en StatsCrew (27-11-1947) staan als
  beoordeelde afwijking. Eén persoon met die naam in `personen_ids.tsv`; geen geboorteplaats ingevuld (niet toegevoegd).
  stats.json: alleen zijn eigen leeftijden (debuut 26 → 27 jaar, afscheid 32 → 33, eerste doelpunt en eerste duel per type);
  geen record of ranglijst verandert. week.json: geen verschil door Mikan (zijn verjaardag valt niet in het venster).
- **Minutenregel: doelpuntminuten van een andere bron (besluit Dave 26-12-2026, "Ja je mag minuut van andere bron gebruiken"
  en "Blessure tijd mag je wel bijv 92 zeggen natuurlijk dat is gewoon").** Vastgelegd in AFSPRAKEN (Bronnen, Toeschouwers en
  doelpuntminuten, aanvulling 26-12-2026).
  - **Regel:** `dekking_doelpunten.kies_minuut`; de keuze per doelpunt (datum, tegenstander, stand, maker, was, wordt, regel, bron)
    staat in het gegenereerde `pipeline/minuten_andere_bron.json` (door `pipeline/minutenregel.py`, dat ook de verschillen in
    `wedstrijd_bronnen.json` bijwerkt). `build_data.py` past de lijst toe vlak na `match_fix.json`, alleen als het doelpunt met die
    stand nog de oude minuut heeft; de bron van de overgenomen minuut steunt daarna die minuut (`minuut_bron` in `dekking`).
  - **Toegepast:** 233 doelpunten in 163 duels: 155 met één minuut verschil, 78 blessuretijd (90 → 90+x, 45 → 45+x, 120 → 120+1).
    Bron: Transfermarkt 202, Wikipedia 21, Limburgsch Dagblad 5, Algemeen Dagblad 3, ESPN 2.
  - **Niet toegepast (15, onder `niet_toegepast` met reden):** 6 in duels met een besluit over het scoreverloop (Ajax 8-9-1985 ×3,
    PSV 12-4-1986, Roda JC 29-1-1989, De Graafschap 13-9-2013); 8 onder een open verschil in maker of volgorde (MVV 7-10-1988,
    SC Veendam 6-5-1995, TOP Oss 30-8-1995 ×4, FC Eindhoven 22-8-2008 ×2); 1 waar De Telegraaf en het AD onze minuut steunen
    (FC Twente 26-5-1988, 4-1 Rutten 60'). Geen geval sneuvelde op de volgorde of de ruststand; een overgang naar de andere helft
    (45 → 46) en een volgorde die niet meer klopt worden door het script tegengehouden.
  - **Gevolgen:** `ev` alleen de minuut; `lu`, ruststanden, wissels en speelminuten ongewijzigd. Verschillen in
    `wedstrijd_bronnen.json`: 293 tekstregels weg of met de nieuwe "site:"-minuut; 136 beoordelingen "verschil van één minuut"
    vervielen met hun verschil. CONTROLE "bronnen die afwijken" 275 → 265 (o.a. VVV – Ajax 13-12-1987, Spijkenisse – VVV
    13-10-1990, Panningen – VVV 20-8-1994 en Haarlem – VVV 9-4-2004 niet meer open).
  - **Clubarchief bij de doelpunten:** officiële duels 246 → 120; alle duels met het clubarchief 292 → 166. Van de 120: 77 in de
    prompt, 26 open verschil, 16 alleen een beoordeelde minuut (twee of meer minuten verschil), 1 al onderzocht (M11, Gemert).
  - **stats.json:** `doelpunten.blessuretijd` 17 → 50 VVV-goals (33 erbij, 2008-2025, o.a. Venema 90+6 bij ADO 4-11-2022 en
    Ketting 90+8 bij Jong AZ 3-2-2023); `late_beslissers` blijft 130 duels, bij 18 staat nu de blessuretijdminuut of een minuut eerder;
    `per_kwartier` schuift met een paar goals over een kwartiergrens; `eerste_doelpunt.minuut` verandert bij 22 spelers (zelfde
    duel). `snelste`, records en weetjes blijven gelijk.
  - **Prompt `laatste_doelpunten.md`:** M45, M46 en M47 vervallen (5 minuutvragen); 12 duels met het nieuwe scoreverloop; bij M34,
    M55 en M56 de nieuwe minuut in de vraag; verder ID's, rondes en vragen gelijk (77 duels, 40 + 37). Antwoorden met de oude
    minuten blijven te verwerken (per stand).
  - **Tests:** 27 gevallen erbij in `pipeline/test_dekking.py` (blessuretijd, 92 = 90+2, één minuut, twee minuten, voorrang
    Transfermarkt en herkomsten, ruststand, volgorde, open verschil, verschilteksten).
- **Clubarchief bij doelpunten per doelpunt geschrapt (26-12-2026, volgt "mag bron schrappen waar andere bron staat").**
  Geen waarden gewijzigd; alleen `bronnenlijst` en `broncontrole` veranderen (data.json: alleen die twee velden; stats.json,
  CONTROLE.md en de verschillen blijven gelijk, CONTROLE "bronnen die afwijken" 275).
  - **Regel:** `pipeline/dekking_doelpunten.py` (gebruikt door `build_data.py`). Maker, minuut en soort (strafschop, eigen doelpunt,
    gewoon) moeten elk door een andere bron gesteund zijn; dat mogen verschillende bronnen zijn.
    - Minuut: alleen Transfermarkt, bronnen met `minuten`/`noemt_minuten`, en Wikipedia en voetbal.com per doelpunt (precies
      dezelfde minuut). Een minuutverschil, ook een beoordeeld verschil, is geen steun.
    - Soort: alleen voetbalarchieven.nl, de wedstrijdlijsten van Wikipedia en bronnen met `soort: true`; Transfermarkt en
      voetbal.com nooit. Is er bij het duel een strafschop- of eigen-doelpuntverschil, dan moet ook een gewoon doelpunt door zo'n
      bron gesteund zijn.
    - voetbalarchieven.nl: geen minuten en geen naam bij een eigen doelpunt; in 1997-98 geen strafschoppen (`soort: false`,
      32 duels, uit de antwoorden D363-D392).
    - Een open verschil in maker, volgorde of soort blokkeert het duel, zoals voorheen; een minuutverschil in vrije vorm
      ("1-0 van X in de 11e minuut (site: 12e)") geldt nu per doelpunt.
  - **Kenmerken in `wedstrijd_bronnen.json`** (uitleg in `_uitleg`), eenmalig afgeleid uit de antwoorden in `docs/antwoorden/`:
    - `noemt_minuten: true` bij 438 krantenbronnen (`bevestigt: minuten` in het antwoord D001-D660, of een volledige lijst met
      minuten in het restonderzoek); niet bij 2 bronnen met de notitie "minuten niet of anders";
    - `soort: true` bij 181 bronnen: kranten bij de 18 D-duels waar het antwoord de ontbrekende strafschop meldde (D003 … D270),
      en de bronnen uit het restonderzoek die een strafschop of eigen doelpunt noemen;
    - Algemeen Dagblad bij D317 (1996-01-22) en D444 (2000-01-31): ook `doelpunten`, met `soort` (D317 ook `noemt_minuten`).
  - **`wikipedia.py`:** "([[Strafschop (voetbal)|pen.]]) [[X]]" en "X (e.d.)" als tekst bij de naam gaven een lege naam en geen
    soort. Nu herkend. Gevolg: Wikipedia steunt meer doelpunten; twee nieuwe verschillen: Almere – VVV 3-11-2006 (Derksen 23',
    wij 29'; vanzelf beoordeeld) en Ajax – VVV 30-9-2007 (Wikipedia: eigen doelpunt Begois 32', wij Rommedahl 31'; Transfermarkt
    en voetbal.com geven Rommedahl; staat open in CONTROLE).
  - **Tellingen voor → na (officiële duels met het clubarchief bij de doelpunten):** 373 → 246; alle duels met het clubarchief
    419 → 292. Weg: 147 duels; terug: 20 duels die eerder door een krant of Transfermarkt zonder aangegeven strafschop of eigen
    doelpunt gedekt leken (19), en PSV – VVV 9-1-1983, waar een open makerverschil in vrije vorm (Leeuwarder Courant) nu blokkeert.
  - **Wat bij de 246 overblijft:** 136 alleen een beoordeelde minuut (afgehandeld); 26 een open verschil (CONTROLE); 4 al onderzocht
    (D025, D248, D338, M11); 80 naar de nieuwe prompt.
  - **Steekproef:** 15 geschrapte duels met de hand nagelezen (1988-2022, 14 met een strafschop); alle 15 terecht. Daarna nog 4 van
    de duels die door de verbetering in `wikipedia.py` vervallen; ook terecht.
  - **Prompt:** `docs/prompts/laatste_doelpunten.md`: 76 strafschoppen en eigen doelpunten in 65 duels en 44 minuten of makers in
    20 duels, 80 duels in 2 rondes; nieuwe ID's M18-M69 (register in `bronnen_doelpunten_en_oefenduels.md`).
  - **Tests:** `pipeline/test_dekking.py` (26 gevallen, o.a. D310 Sibon), opgenomen in `scripts/tests.sh`.
  - **FC Twente – VVV 17-6-1987 (opstelling):** het Limburgsch Dagblad van 18-6 geeft de opstelling en wissels, maar de wissel
    Nijssen–Janssen in de 68e minuut (wij: 69e, beoordeeld). De andere kranten in de lijst noemen geen opstelling. Het clubarchief
    blijft dus bron voor die wisselminuut.
- **Lijst "Advies: overnemen" verwerkt (besluit Dave 26-12-2026, "Alles overnemen").**
  - Makers, in `match_fix.json` (`ev` en `lu`, met `_ev_besluit_2612`):
    - D150: Marcel Peters (Polman −1, Peters +1);
    - D317: eigen doelpunt Sinkgraven (Polman −1);
    - D444: Leferink (Hofstede −1, Leferink +1);
    - D529: Ben Mbemba (Geebelen −1, Mbemba +1).
  - Strafschoppen: D122, D270, D459, D491, D495, D509 (87') en D654.
  - Minuten: M02 73', M08 99', D248 Graef 90' en M13 66'; de volgorde blijft.
  - Oefenduels:
    - O30: 2-9;
    - O33: Roda JC – VVV 0-1 in Kerkrade;
    - O31, O39 en O42: neutraal in Wanssum, Sittard en Zeeland (Noord-Brabant), met nieuwe terreinen in `stadions.json`.
  - Personen:
    - Viana 22-2-1990 (`persoon_correcties.json`);
    - Speijcken en Thonen: overlijdensbericht en in memoriam als bron. "historiesite" staat bij geen enkele speler meer als bron
      van de overlijdensdatum.
  - Bestuur: rollen en seizoenen in `club.txt` voor 17 personen, plus Gruber (overleden in Wenen) en Van Strien (overleden 2-7-1968
    in Venlo, één bron). Wie al rollen heeft, krijgt voor de overige seizoenen de rol "bestuurslid", zodat er geen seizoen wegvalt.
  - OP1: in de notitie staat nu "na ongeveer een uur" (in `build_data.py`).
  - Verouderde verschillen in `wedstrijd_bronnen.json` zijn opgeruimd: 48 weg, 13 minuten kloppen nu, 4 beoordelingen.
  - **Tellingen voor → na:**
    - duels met het clubarchief: 426 → 419 (officieel 377 → 374, oefen 49 → 45);
    - minuten zonder bron buiten het clubarchief: 18 in 7 duels → 15 in 4 duels;
    - CONTROLE "bronnen die afwijken": 329 → 275.
  - **stats.json:**
    - Doelpunten: Polman 13 → 11, Hofstede 63 → 62, Geebelen 6 → 5, Peters 7 → 8, Leferink 6 → 7, Mbemba 2 → 3.
    - Het eerste doelpunt van Hofstede is nu 11-3-2000 tegen FC Groningen.
    - In 1989-1990 is Peters tweede topscorer, voor Boere.
    - Viana is twee dagen jonger.
    - Er zijn doelpunten in een ander kwartier terechtgekomen.
    - Strafschoppen per speler staan niet in `stats.json`.
- **Onderzoek personen verwerkt (antwoord Dave 26-12-2026).** De antwoorden staan in `docs/antwoorden/personen_ronde1.json` en
  `personen_ronde2.json`. `klopt` is niet overgenomen; bij afwijkingen heeft rol A de nl.wikipedia-artikelen zelf gelezen
  (en.wikipedia is niet bereikbaar).
  - **`persoonsbronnen.json`:**
    - 35 bronnen bij geboortedata en 11 bij sterfdata, met leeswijze (artikel zelf gelezen, zoekresultaat of OCR);
    - 29 bronnen bij functie en seizoenen voor 21 bestuursleden; die staan ook in de bronnenkolom van `club.txt`.
    - 9 eerder vastgelegde Wikipedia-afwijkingen kloppen niet en zijn vervallen: Jovanovic, Ringels, R. Janssen, Van den Belt,
      Van Galen, Gerritsen, Kolder, Elito en Darfalou. Het artikel geeft steeds onze datum.
    - 4 nieuwe afwijkingen: StatsCrew bij Jovanovic, R. Janssen en Viana, 11v11 bij Ajah.
  - **Gevolg in `data.json`:**
    - bij 7 spelers is de bron van de overlijdensdatum nu Wikipedia in plaats van de oude site; "historiesite" staat nog bij 1 speler
      (Speijcken, was 8);
    - bij 21 clubmensen staan meer bronnen;
    - bij HVC – VVV 21-1-1968 vervalt het clubarchief als bron voor de opstelling. De Nieuwe Limburger van 20-1 gaf dezelfde elf als
      verwachte opstelling; volgens het besluit van 16-12-2026 geldt die voorlopig.
    - `stats.json` verandert niet.
  - **Tellingen voor → na:**
    - geboortedata 29: 23 bevestigd, 6 wijken af;
    - sterfdata 9: 7 bevestigd, 2 voorgesteld (S015, S016);
    - trainers 5: 4 bevestigd (Van Stee alleen via de Engelse Wikipedia), 1 wijkt af (Hulshuizen);
    - bestuur 51: 21 met bron vastgelegd, 10 gevonden maar zwak of in andere jaren, 20 niet gevonden;
    - opstelling 1: verwerkt.
  - **Voorgelegd aan Dave:** `VOORLEGGEN.md`, deel "Personen 26-12-2026". Niets daarvan is gewijzigd. Daarin staan ook de punten
    hieronder.
    - 2008-2009 ontbreekt bij Soentjens, Zanders en Wienen.
    - Braem was volgens het Limburgsch Dagblad in 1979 voorzitter.
    - In `personen_ids.tsv` staan zowel `robert-bohm` als `robert-bohme`.
- **Restonderzoek verwerkt (antwoord Dave 26-12-2026).** De antwoorden staan in `docs/antwoorden/bronnen_rest_ronde1.json` (44 duels)
  en `bronnen_rest_ronde2.json` (42 oefenduels). Elke bron is apart vergeleken; `klopt` is niet overgenomen.
  - **Vastgelegd in `wedstrijd_bronnen.json`:**
    - deel 1+2: 67 bronregels (49 nieuw, 18 bijgewerkt), waarvan 13 met de hele lijst gelijk (`minuten: true`);
    - oefenduels: 25 bronregels (15 nieuw, 10 bijgewerkt).
    - statarea.com en het supportersblog zijn zonder velden opgenomen (zwak, alleen steun).
    - De oude datumverschillen "zaterdag 3-8" bij O10 zijn weg: geen krant noemt de dag.
  - **Minuten gewijzigd (`match_fix.json`, `_minuten_bron_2612`):** 10 doelpunten in 6 duels. Steeds geven twee herkomsten buiten
    Transfermarkt en het clubarchief dezelfde minuut:
    - D241 Derix 79';
    - M04 Smeets 100';
    - D113 Boere 3', Slagboom 21', Selfhout 62' en Spelbos 81';
    - M05 Coumans 42';
    - D236 Graef 25' en Driessen 63';
    - D243 Braem 77'.
    - Verouderde minuutverschillen in bestaande bronregels van die duels zijn bijgewerkt.
  - **stats.json:** alleen de minuut van het eerste doelpunt van Boere (2 → 3) en Slagboom (20 → 21) verandert.
  - **Voorgelegd aan Dave** (`VOORLEGGEN.md`, deel "Rest 26-12-2026"): makers, strafschoppen en volgorde (26 regels), minuten (10)
    en oefenduels (14 regels plus 29 niet gevonden). Niets daarvan is gewijzigd.
  - **Tellingen voor → na:**
    - duels met het clubarchief in de bronnenlijst: 436 → 426 (officieel 383 → 377, oefenduels 53 → 49);
    - doelpuntminuten zonder bron buiten het clubarchief: 58 in 22 duels → 18 in 7 duels (D025, M08, D248, D317, D338, M11, M13);
    - CONTROLE "bronnen die afwijken": 288 → 328. De nieuwe open verschillen zijn de punten van de lijst.
  - Bij O47 en O48 leverde één zoekpoging op het web niets op.
- **D310 verwerkt (besluit Dave 25-12-2026: "Neem Sibon over").** VVV – Heracles Almelo 3-2 (28-10-1995): de 1-1 in de 8e minuut is
  nu van Gerald Sibon, niet van Klaas Vink. Bronnen zijn Transfermarkt en voetbalarchieven.nl; de wijziging staat in
  `match_fix.json`, met `_ev_besluit` en `_ev_besluit_voor`.
  - De 0-1 van Vink (3', Heracles) blijft staan. Vink stond niet in de VVV-opstelling en is geen VVV-speler.
  - Sibon had in de opstelling al 2 doelpunten. Daardoor verandert `stats.json` niet: de tellingen per speler komen uit de
    opstelling.
  - **Hele lijst volgens Transfermarkt:** 3' Vink (Heracles), 8' Sibon, 43' Sibon, 60' Krüzen (Heracles), 90' Krüzen (voor VVV, dus
    een eigen doelpunt). Makers en minuten zijn gelijk aan de site. Transfermarkt geeft geen strafschoppen aan.
  - **Volgens voetbalarchieven.nl** (zonder minuten): 0-1 Vink, 1-1 Sibon, 2-1 Sibon uit een strafschop, 2-2 Krüzen, 3-2 eigen
    doelpunt. Dat is ook gelijk.
  - De twee "strafschop"-verschillen die eerder bij voetbalarchieven.nl stonden, kwamen uit een fout in mijn vergelijking van 24-12.
    Ze zijn weg.
  - Het clubarchief blijft voor de doelpunten van dit duel staan. Alleen het clubarchief geeft de minuten met de strafschop: de
    strafschop staat ook bij voetbalarchieven.nl, maar die noemt geen minuten.
- **Correctie op de schrapregel van 25-12:**
  - Transfermarkt (`tm.txt`) geeft geen strafschoppen aan. `minuten: true` van Transfermarkt dekt de doelpunten dus niet meer bij
    duels met een strafschop.
  - Daardoor vervalt het clubarchief voor de doelpunten nu bij 1104 van de 1485 duels in plaats van 1223, en blijft het bij 381.
  - Bij die extra 119 duels zijn de minuten wel bevestigd; alleen de strafschop rust nog op het clubarchief.
- **Prompts:**
  - `docs/prompts/restonderzoek.md` is de prompt om uit te zetten voor doelpunten en oefenduels. Die staat zo in OVERZICHT.
  - `bronnen_doelpunten_en_oefenduels.md` blijft het register van de ID's. Nieuwe vaste ID's: M15 = FC Eindhoven – VVV 22-8-2008,
    M16 = VVV – Helmond Sport 23-8-2013, M17 = VVV – TOP Oss 19-8-2016.
  - D310 is uit *Eerst zoeken* gehaald; de minutentabel is nu 58 doelpunten in 22 duels.
  - O30: Wikipedia geeft 2-7, niet 2-8. Dat is verbeterd in de prompt en in VOORLEGGEN.
- **Doelpuntminuten vergeleken met Transfermarkt (Dave 25-12-2026: "zoek de doelpunt minuten").** `pipeline/tm.txt` is per
  doelpunt vergeleken: maker, ploeg en minuut, met beide datumvormen. Minuten als 121.27 zijn ongeldig en tellen niet.
  - **Vastgelegd:** Transfermarkt staat in `wedstrijd_bronnen.json` (met `aanvullen: true`, bij de Transfermarkt-regel die er al
    stond) bij 731 duels waar een doelpuntgegeven nog op het clubarchief rustte, of waar op 24-12 een minuut is gewijzigd.
    - 495 duels: hele lijst gelijk (`minuten: true`);
    - 223 duels: andere minuten;
    - 13 duels: makers of volgorde anders.
    - Niet vergeleken: 20 waar Transfermarkt geen doelpunten geeft, 12 zonder eenduidig duel bij Transfermarkt op die datum, en 6
      waar uitslag of thuis/uit anders is.
  - **Is Transfermarkt onafhankelijk?** Onze doelpunten bij deze duels komen uit de lijst van de oude site (`src.ev` "site"), niet
    uit `tm.txt`. Alleen de duels met `src.ev` "TM" of "TM+VB" komen uit Transfermarkt; die vallen hier buiten. Over alle 1407 duels
    met dezelfde makers is de hele lijst bij 1083 gelijk aan die van de oude site. Bij 322 doelpunten wijkt Transfermarkt één minuut
    af, vaak in dezelfde richting. Dat wijst op een eigen telling, maar of de oude site Transfermarkt ooit heeft overgenomen (of
    andersom), is niet te bewijzen.
  - **Beoordeling:**
    - 1 minuut verschil: beoordeeld volgens de regel doelpuntminuten. Dat geldt voor 166 duels; ook 8 andere bronnen met hetzelfde
      verschil van 1 minuut zijn beoordeeld.
    - Meer dan 1 minuut, alleen Transfermarkt wijkt af: beoordeeld als "site houdt voorlopig het clubarchief" (11 duels). Die staan
      in de doelpuntenprompt onder Eerst zoeken.
    - Op 24-12 gewijzigde minuut waar Transfermarkt de oude geeft: beoordeeld met die uitleg. Er is geen geval waar Transfermarkt
      én voetbal.com de oude minuut geven.
    - D243: Transfermarkt noemt Hasselbaink. Dat is beoordeeld met het besluit van 24-12 (Linger).
  - **Open (CONTROLE, bronnen die afwijken 263 → 290), ligt bij Dave:**
    - **Makers anders bij Transfermarkt (12 duels):**
      - D055 (volgorde Groningen-makers);
      - M09 (TOP Oss 30-8-1995: Transfermarkt zonder Van de Heuvel);
      - D310 (Sibon 8', ook bij voetbalarchieven.nl; verwerkt 25-12-2026);
      - D317 (Sinkgraven, eigen doelpunt?, ook bij voetbalarchieven.nl);
      - D364 (Nico van der Meer 57');
      - D399 (eerst Pieren, ook bij voetbalarchieven.nl; voetbal.com steunt ons);
      - D441 (Rorije 70');
      - D444 (Leferink, ook bij voetbalarchieven.nl; voetbal.com steunt ons);
      - D538 (eerst Cairo, ook bij voetbalarchieven.nl);
      - FC Eindhoven 22-8-2008 (volgorde);
      - Helmond Sport 23-8-2013 (Jannenga);
      - TOP Oss 19-8-2016 (Opoku).
    - **Twee bronnen met een andere minuut (Transfermarkt plus Wikipedia, RSSSF of voetbal.com), 7 duels:**
      - Roda JC 26-4-1988;
      - Spijkenisse 13-10-1990;
      - FC Dordrecht 25-5-1991 (Graef 70');
      - Panningen 20-8-1994;
      - Haarlem 9-4-2004;
      - TOP Oss 20-2-2009 (Calabro 65');
      - De Graafschap 13-9-2013 (Parzyszek 7' en 66').
      - Niet gewijzigd: de opdracht vraagt twee bronnen buiten Transfermarkt en het clubarchief, en Wikipedia kan Transfermarkt
        volgen.
  - **Zwak bewijs bij de wijzigingen van 24-12:**
    - één krant: D005 (2 minuten) en D042;
    - Limburgsch Dagblad plus één OCR-krant: D007;
    - alleen OCR-kranten van dezelfde dag, waarschijnlijk één persbureauverslag: D161 en D167;
    - alleen RSSSF: D642 en D655 (1 minuut).
  - **Schrapregel opnieuw gedraaid:** het clubarchief vervalt nu voor de doelpunten van 1223 van de 1485 duels (was 756). Bij 262
    blijft het staan (later bijgesteld naar 1104 en 381, zie hierboven).
  - **Wat er nog op de oude site rust:** van de doelpunten in die 262 duels hebben 794 een minuut die een andere bron bevestigt en
    168 een minuut die er hoogstens één afwijkt. 60 doelpunten in 23 duels hebben geen bron buiten het clubarchief: D025, D113,
    D236, D243, D248, D310, D317, D338, D407 en M01-M14 (bekerduels, nacompetitie en een paar competitieduels buiten de
    D-lijst). Die staan in de doelpuntenprompt onder Eerst zoeken.
  - **Nieuwe prompt:** `docs/prompts/opstelling_en_personen.md` (OP1 en de personen zonder enige bron). Die staat in OVERZICHT als
    eerste om uit te zetten; `personen_andere_bron.md` blijft voor de tweede bron.
  - **Gecontroleerd:** de waarden in `data.json` zijn gelijk (alleen `bronnenlijst` en `broncontrole` veranderen), en `stats.json`
    is gelijk op `generated` na.
- **Clubarchief (oude historiesite) als bron per gegeven geschrapt waar een andere bron staat (besluit Dave 25-12-2026).** Dit is
  een regel in `build_data.py` (`_ca_gedekt`). De bron "Clubarchief VVV-Venlo (historiesite)" vervalt voor een veld zodra een andere
  vastgelegde bron precies dat gegeven bevestigt, zonder eigen verschil daarin. Wordt later een bron vastgelegd, dan vervalt het
  clubarchief vanzelf. Amateurduels vallen hier buiten (rol B, één bron genoeg).
  - **Wanneer telt een veld als gedekt:**
    - uitslag: een bron met dezelfde uitslag, thuis/uit en datum. Wikipedia telt alleen als die op dezelfde datum is gekoppeld.
    - doelpunten: de hele doelpuntenlijst van beide ploegen met minuten moet gelijk zijn. Dat kan op drie manieren:
      - Wikipedia, strikt vergeleken op maker, minuut en strafschop/e.d.;
      - voetbal.com (`wf.txt`), op maker en minuut, en alleen bij duels zonder strafschop of eigen doelpunt, omdat voetbal.com
        die niet aangeeft;
      - een bron in `wedstrijd_bronnen.json` met `minuten: true`. Die markering staat nu bij 567 krantenbronnen uit het antwoord
        van 24-12, waarvan de lijst gelijk is aan de site.
      - Daarnaast mag er geen open verschil zijn in makers of strafschoppen.
  - **Resultaat per veld, profduels en oefenduels** (vóór de vergelijking met Transfermarkt):
    - doelpunten: 1485 duels; bij 756 vervalt het clubarchief, bij 729 blijft het. Daarvan 699 omdat de minuten nergens anders
      gelijk staan, en 30 met een open verschil in makers of strafschop.
    - uitslag van oefenduels: 1003; vervalt bij 950, blijft bij 53.
    - opstelling: 9; vervalt bij 7, blijft bij 2 (HVC – FC VVV 21-1-1968 en één nacompetitieduel).
    - toeschouwers: vervalt bij alle 5. Uitslag van een officieel duel: vervalt bij 1.
    - Per duel: bij 1707 is het clubarchief weg, bij 8 beperkt tot de niet-gedekte velden en bij 775 ongewijzigd.
  - **Personen:** bij 41 van de 49 is de bron van de overlijdensdatum (`ds` "historiesite") vervangen door de eerste bron uit
    `persoonsbronnen.json` met dezelfde datum. Bij 8 blijft "historiesite": er is geen andere bron. In `club.txt` staat het
    clubarchief alleen nog bij de functies 1998-99 (bestuur & management); daarvoor is er geen andere bron, dus het blijft.
  - **Clubnamen:** de drie regels "historiesite VVV-Venlo – door de jaren heen" zijn weg uit `clubnamen.json`; de andere bronnen
    dekken naam en jaren.
  - **Gecontroleerd:** in `data.json` veranderen alleen `bronnenlijst`, `broncontrole`, `ds` (41 spelers) en de bronnen bij
    `clubnamen`. `stats.json` is gelijk op `generated` na, `week.json` op `gebouwd_met` na. CONTROLE.md en SEIZOENSTATUS.md zijn
    ongewijzigd; die telden het clubarchief al niet mee.
  - **Herkomst intern:** `hist_all.txt` (en `fr_site.txt`) blijven de bouwbasis van wedstrijden, opstellingen en doelpunten. Die
    lijsten komen van de oude historiesite. Waar geen andere bron een gegeven bevestigt, rust het daar dus nog op.
  - **Test:** in `pipeline/test_claude.js` verwacht de test voor 1976-08-07 nu "Uitslag: 4 bronnen" (was 5, met het clubarchief).
  - **Gevolg voor de weergave (D):**
    - De bronchips tellen het clubarchief niet meer mee. Bij 842 duels gaat "Uitslag" van 2 naar 1 bron ("!"), vooral oefenduels
      met alleen Wikipedia.
    - Bij 442 duels gaat "Doelpunten" van 2 of meer naar 1.
    - Bij 843 duels staat nog maar één bron in het bronvak (704 oefenduels met alleen Wikipedia).
    - Het bronvak wordt nergens leeg.
    - De filter "Uitslag nog niet door twee bronnen bevestigd" vindt deze duels nu ook. Dat klopt met de regel (de oude site telt
      niet), maar het is nieuw zichtbaar.
- **Besluit Dave 24-12-2026 verwerkt ("Ja alles advies overnemen mag"), uit `docs/antwoorden/VOORLEGGEN.md`.** Bron en "besluit Dave
  24-12-2026" staan bij elke wijziging. Het gaat om `match_fix.json` (`_ev_besluit`, `_ev_besluit_voor`, `_lu_besluit`, `_uitslag_bron`),
  `wedstrijd_bronnen.json` (velden, verschillen en beoordelingen bijgewerkt) en `stadions.json`.
  - **Al besloten:**
    - D005: 1-0 Reynierse (strafschop) 2', 3-1 Harrie Heine 74', volgens het Limburgsch Dagblad. De ruststand blijft 3-0.
    - D007: Lenssen 46'.
    - D113: 0-2 Slagboom in plaats van Boere; de opstelling is aangepast. De DOVO-makers zijn nu Ritik en Selfhout, en de 3-5 van Spelbos
      is geen strafschop: Limburgsch Dagblad en persbureau-kranten, twee herkomsten.
  - **A:**
    - D010: Leeuwerik 75' en Booy 78'; de ruststand wordt 0-3.
    - D030: Harry Reuvekamp.
    - D133: Luhukay in plaats van een eigen doelpunt van Söllner; de opstelling is aangepast.
    - D243: Linger; minuut 59 blijft, volgens het Limburgsch Dagblad.
  - **B, 15 strafschoppen:** D003, D039, D042, D052, D064, D067, D079, D099, D105, D111, D131, D136, D174, D213, D227.
  - **C:**
    - O05: uitslag 1-0 (was 4-0). Het duel had geen doelpunten of makers in de data, en Wikipedia geeft ook 0-1.
    - O02: neutraal terrein, nieuw stadion `terrein-bracht`.
    - O29: neutraal terrein, nieuw stadion `terrein-kronenberg`.
    - Geen coördinaten. `h` blijft gelijk; in de weergave telt het duel nu als neutraal en niet meer bij De Kraal of Harga.
  - **Gevolgen in `stats.json`** (vergeleken met de vorige versie):
    - Boere 35→34 (1988-89: 4→3); hij valt in de topscorers van 1988-89 en van trainer [31] één plek terug.
    - Slagboom 3→4, met een nieuw eerste doelpunt: DOVO – VVV, 20'.
    - Luhukay 35→36 (1988-89: 11→12). Hij passeert Faas Wilkes in de eredivisie-topscorers (31 tegen 30).
    - De topscorers van DOVO als tegenstander veranderen.
    - Het eerste doelpunt van Lenssen valt nu in minuut 46; de doelpunten per kwartier verschuiven een beetje.
    - Stadions: De Kraal en Harga elk één oefenduel minder.
    - stats.json heeft geen hattrick- of strafschoppenlijst; er verandert dus niets aan, ook niet aan `snelste`.
    - De ruststand van D010 verandert, maar de rust-statistieken niet: VVV stond bij rust al voor.
  - CONTROLE, bronnen die afwijken van de site: 346 → 263.
  - Open (eerst zoeken, met een vraag per duel bovenaan de prompt): D122, D150, D241, D261, D270, D290, D310, D441, D459, D491, D495,
    D501, D509, D529, D654, en O10, O13, O20, O30, O36. Laten staan (ongewijzigd): D158, D297, D317, D324, D388, D399, D411, D427,
    D444, D445, D462, D528, D538, D599 en O16.
- **Antwoord op `docs/prompts/bronnen_doelpunten_en_oefenduels.md` verwerkt (opdracht Dave 24-12-2026).** Het antwoord komt van branch
  `claude/bronnen-doelpunten-oefenduels` (`docs/antwoorden/OVERDRACHT.md` en twee JSON-bestanden). Formaat, ID's en datums zijn gecontroleerd
  tegen de prompt en `data.json`. Er staan geen links naar de oude site of goodoldvenlo.nl in.
  - **Bronnen per duel** staan in `pipeline/wedstrijd_bronnen.json`: 1796 regels voor D001-D660 en 29 voor de oefenduels.
    - Per bron heb ik zelf de makers en minuten vergeleken. Ik heb `klopt` niet overgenomen.
    - `velden` krijgt "doelpunten" alleen als de makers, eigen doelpunten en volgorde gelijk zijn. Een afwijking komt in `verschillen`:
      `doelpunten: …`, `strafschop: …` of een minuutverschil.
    - In de `notitie` staat "pagina gelezen" of "alleen de OCR-tekst gelezen". D657 (Maxifoot, ESPN) is alleen in een zoekresultaat gezien
      en telt niet als bevestiging.
    - Kranten met een vrijwel gelijk lijstje tellen samen als één herkomst (vermoedelijk het persbureau): VK, Trouw, NRC, LC, NvhN, Parool,
      Telegraaf en AD. Waar alleen zij een andere minuut geven, staat dat als beoordeeld verschil.
  - **Makers en strafschoppen niet gewijzigd.** Ze staan als lijst bij Dave in `docs/antwoorden/VOORLEGGEN.md`:
    - A: 25 duels met een andere maker, een eigen doelpunt of een andere volgorde;
    - B: 25 strafschoppen;
    - C: de oefenduels;
    - apart, ter bevestiging: D005, D007 en D113, volgens de overdracht al besloten.
    - Bij elk punt staat een advies.
    - Het zijn verschillen in `wedstrijd_bronnen.json`; ze staan dus in CONTROLE (bronnen die afwijken: 93 → 346).
  - **85 doelpuntminuten gewijzigd, in 49 duels** (`pipeline/match_fix.json`, met `_minuten_ev_voor` en `_minuten_bron`). Regel: twee
    onafhankelijke herkomsten geven dezelfde andere minuut. Voetbal.com uit de repo telt mee als herkomst, voor en tegen.
    **Correctie 25-12-2026:** eerder stond hier "en geen even sterke bron steunt de onze". Dat klopt niet. Transfermarkt (`tm.txt`)
    was toen niet vergeleken. Van de 91 gewijzigde minuten (de 85, plus die van D005, D007 en D113) geeft Transfermarkt bij 70 de
    oude minuut en bij 14 de nieuwe. De regel staat de wijziging toe, dus ze blijft staan; Transfermarkt staat erbij als beoordeeld
    verschil.
    - Niet gewijzigd: lijst A en de besloten duels (10), één herkomst (123, waarvan 76 alleen persbureau-kranten), voetbal.com met onze
      minuut (14 doelpunten), en onze minuut bij een andere bron genoemd (26 doelpunten).
    - Nog een open minuutverschil met 2+ herkomsten in 26 duels: D007, D066, D082, D093, D094, D096, D107, D112, D114, D118, D129, D135,
      D138, D141, D147, D149, D159, D161, D164, D165, D167, D169, D171, D188, D210, D262.
    - Ruststanden, uitslagen, makers en opstellingen zijn ongewijzigd (gecontroleerd tegen de vorige data.json).
    - Lijst: D037 (21-08-1985): Wouters 75->74; D042 (05-10-1985): Kopp 89->90; D047 (22-12-1985): Corbijn 20->21; D055 (27-04-1986): Mason 33->32, Berg 35->36; D068 (28-11-1986): Lammers 59->58; D074 (11-04-1987): Luhukay 66->67, Lens 75->76; D089 (31-10-1987): Lammers 41->40; D094 (18-12-1987): Luhukay 46->47, Eijer 79->80; D099 (05-03-1988): Viscaal 31->32, Viscaal 44->45, Koeman 72->73; D104 (04-04-1988): Luhukay 53->52; D106 (01-05-1988): François 65->67, Lammers 82->85; D118 (06-11-1988): Duren 77->78; D135 (15-05-1989): Henegouwen 30->29, Stewart 80->76; D138 (26-08-1989): Stewart 19->9; D140 (16-09-1989): Bleuming 35->34; D141 (30-09-1989): Rutten 34->33, Stewart 69->68; D142 (07-10-1989): Boere 70->71, Peters 80->79, Bijsterveld 89->90; D146 (02-12-1989): Peters 21->20, Mierlo 50->49, Peters 67->66; D147 (16-12-1989): Derix 74->75; D149 (13-01-1990): Smak 24->23, Verberne 31->30; D151 (27-01-1990): Gall 33->35; D155 (17-03-1990): Straalen 80->85; D157 (07-04-1990): Driessen 54->53, Alkemade 72->70; D159 (05-05-1990): Stewart 12->14; D160 (18-08-1990): Driessen 36->37, Driessen 47->46, Gerestein 86->85; D161 (22-08-1990): Driessen 90->89; D162 (25-08-1990): Boere 7->6, Driessen 26->25, Minten 51->54; D165 (22-09-1990): Oosterhuis 61->60, Aerts 90->89; D167 (10-10-1990): Janssen 18->17; D168 (20-10-1990): Venetiaan 89->90; D169 (27-10-1990): Venetiaan 19->18; D171 (11-11-1990): Wiel 41->43; D173 (04-12-1990): Wouden 12->14, Gerestein 19->21, Langerak 22->24, Wouden 41->43, Wouden 66->67, Molenaar 69->70, Fok 71->72; D175 (22-12-1990): Braem 16->13, Graef 26->25; D176 (13-01-1991): Boere 81->80, Driessen 86->85; D179 (16-03-1991): Vanderbroeck 26->25, Piqué 53->52, Buisman 74->73; D180 (23-03-1991): Venetiaan 40->41; D182 (09-04-1991): Driessen 34->36, Vanderbroeck 90->89; D190 (04-09-1991): Clayton 36->35; D194 (28-09-1991): Meijer 13->14; D204 (18-01-1992): Steur 47->46; D219 (12-09-1992): Laros 72->73; D244 (17-04-1993): Babangida 19->18, Graef 83->81; D252 (08-09-1993): Torken 39->29; D258 (12-12-1993): Verberne 6->5, Boogers 15->13; D260 (30-01-1994): Graef 63->64, Pastoor 66->69; D263 (17-04-1994): Graef 8->4, Roest 41->43, Graef 53->50, Net 89->90; D642 (13-01-2006): Garcia 72->71; D655 (07-04-2006): Janssen 49->50
  - **Gevolgen in stats.json:**
    - de minuut van het eerste doelpunt bij 7 spelers: Laros 72→73, Paul Janssen 18→17, Minten 51→54, Vanderbroeck 26→25,
      Van Straalen 80→85, Torken 39→29, Gerestein 86→85;
    - `late_beslissers` +1: Van Straalen 85', Heracles – VVV 1-2, 17-3-1990;
    - kleine verschuivingen in `per_kwartier`.
    - Hattricks, snelste doelpunt, topscorers en strafschoppen blijven gelijk.
  - **Telling voor → na** (D001-D660):
    - makers alleen uit het clubarchief: 462 → 16, en die 16 liggen allemaal bij Dave (lijst A);
    - makers met 1 onafhankelijke herkomst buiten het clubarchief: 188 → 215; met 2 of meer: 10 → 429;
    - minuten alleen uit het clubarchief, of door geen enkele bron gelijk gegeven: 473 → 306.
    - Oefenduels: 3 bevestigd (O01, O26, O34); 9 bij Dave; 37 nog zoeken.
  - **Prompt bijgewerkt:** bovenaan staat wat nog openstaat (202 D-duels, per al aanwezige herkomst), wat bij Dave ligt en wat niet meer
    gezocht hoeft te worden. De nummering blijft gelijk. `docs/prompts/OVERZICHT.md` is bijgewerkt.
  - **Kanttekening:** het antwoord geeft één doelpuntenlijst per duel, niet per bron. Aangenomen is dat een bron met "makers" ook de
    strafschop of het eigen doelpunt uit die lijst noemt, en met "minuten" ook de minuten. Verschillen tussen bronnen onderling zijn alleen
    uit de opmerking af te lezen.
- **Persoonsgegevens: alleen Theo Appeldoorn gewijzigd; bidprentjes per gegeven vastgelegd (besluiten Dave 24-12-2026).**
  - **Nieuw bestand `pipeline/persoon_correcties.json`.** Per persoons-ID en veld staan erin: was, waarde, bronnen, besluit en notitie.
    `build_data.py` past het toe en controleert de oude waarde. Is was gelijk aan waarde, dan blijft de datum en verandert alleen de bron
    (`ds`). Persoons-ID's en koppelingen blijven gelijk, want de ID's gaan op naam.
  - **Werkregel in AFSPRAKEN (Bronnen):** bij geboorte- en sterfdatums gaan een bidprentje en een overlijdensbericht boven voetbal.com en
    Wikidata. Die twee samen zijn geen reden om een datum te wijzigen.
  - **Theo Appeldoorn, gewijzigd.**
    - Geboren 4-9-1943 te Arcen (was 4-3-1943, zonder plaats). Overleden 23-4-2021 te Venlo (de plaats is nieuw). Volledige naam
      Theodorus H. Appeldoorn.
    - Bronnen: het overlijdensbericht in De Limburger (via Mensenlinq) en vvv-venlo.nl (koppeling aan de oud-speler). Die kennen we via
      onderzoek van de beheerder; niet zelf gelezen, links onbekend.
    - Verder voetbal.com en het nl.wikipedia-artikel. Dat artikel heb ik zelf gelezen: het noemt 4-9-1943, Arcen, 23-4-2021, Venlo en de
      volledige naam. De volledige naam rust alleen op Wikipedia.
    - Wikidata (4-3-1943, Lomm, volgens hetzelfde onderzoek) staat als beoordeelde afwijking: het overlijdensbericht gaat voor.
  - **Jean Thans, niet gewijzigd:** blijft 26-9-1942 en 4-7-2006.
    - Bron voor beide datums: het bidprentje uit de bidprentjesverzameling van Heemkundevereniging Roerstreek (bestelcode T-08183,
      beschrijving op Open Archieven). Via onderzoek van de beheerder; prentje en pagina hebben wij niet gezien.
    - Volgens die beschrijving overleed hij op 63-jarige leeftijd; dat past bij 1942.
    - De afwijking van voetbal.com en Wikidata (1943) staat als beoordeeld. De naam van de echtgenote is niet opgenomen.
  - **John Taihuttu, niet gewijzigd:** blijft 8-11-1954 en 18-1-2016.
    - Bron: "bidprentje (opgave beheerder 24-12-2026)". Wij hebben het niet gezien; archief en bestand zijn onbekend.
    - De afwijkingen (voetbal.com en Wikidata 18-11; Wikidata 17-1) staan als beoordeeld.
    - **Nog open:** de vindplaats van het prentje.
  - **Harrie Heijnen, niet gewijzigd:** blijft overleden 17-3-2015.
    - Bron: het nl.wikipedia-artikel, zelf gelezen (17 maart 2015, in de infobox en in de inleiding); `ds` is nu Wikipedia.
    - Volledige naam Harrie L. L. Heijnen, zelf gelezen in de infobox.
    - 18-3-2015 komt ook voor: bij voetbal.com en Wikidata, en volgens onderzoek van de beheerder bij en.wikipedia en Sport in Venlo.
      VVV maakte het nieuws op 18-3 bekend; dat kan dus de berichtdatum zijn.
    - ADOfans (de nacht van dinsdag) en Omroep Venlo (74 jaar) zijn steun, geen bewijs. Beide kennen we via onderzoek van de beheerder,
      niet zelf gelezen en niet geteld.
    - De afwijking blijft open tot er een bidprentje of overlijdensbericht is. Hij blijft op de zoeklijst (S009, tweede bron).
  - **Herman Teeuwen, niet gewijzigd:** het bidprentje (Gemeentearchief Venlo) noemt 9-10-2003, gelijk aan onze datum.
    - `ds` is nu het bidprentje en de afwijking (10-10) staat als beoordeeld.
    - Op de site blijft "Bronnen verschillen" staan bij Teeuwen, Taihuttu en Heijnen, want de bronnen verschillen echt.
  - **Bidprentjes nagelopen:** in personen_extra.json (24 records) en club.txt (12).
    - 52 geboorte- en sterfdata uit de notitie of de archiefnaam van het prentje zijn gelijk aan de onze. Ze staan nu als bron per
      gegeven in persoonsbronnen.json. Er zijn geen afwijkingen.
    - De datums van prentjes zonder eigen datumveld in personen_extra (zoals Teeuwen) hadden nog geen bron gekregen.
  - **Tellingen** (persoonsgegevens zonder bron buiten de oude site):

    | Gegeven | Voor | Na |
    |---|---|---|
    | Geboortedatum spelers | 32 | 29 |
    | Overlijdensdatum spelers | 13 | 9 |
    | Trainers (persoonsgegevens) | 5 | 5 |
    | Bestuur (persoonsgegevens) | 52 | 52 |
    | Bestuur (functie en seizoenen) | 50 | 50 |

    - Afwijkingen in persoonsbronnen.json: 38, waarvan 9 beoordeeld.
    - Spelers met `ds` = historiesite: 53 → 49.
  - **Prompt `docs/prompts/personen_andere_bron.md`, tweede uitgave:** ID's ongewijzigd, 618 spelers open. Onder "Al gevonden" staan
    S010 Appeldoorn, S048 Thans, S051 Taihuttu en S071 Jos Theuws.
  - **Gevolgen op de site** (alleen door Appeldoorn):
    - Zijn verjaardag verschuift van 4-3 naar 4-9.
    - Zijn leeftijden bij debuut en afscheid en zijn overlijdensleeftijd veranderen (77 in plaats van 78).
    - **Record:** met 18 jaar en 20 dagen bij zijn debuut op 24-9-1961 komt hij op plaats 10 van de jongste Eredivisie-debutanten;
      Evert Linthorst valt uit die top-10.
    - Verder zijn stats.json en week.json ongewijzigd.
    - CONTROLE: "Geboortedatum verschilt per bron" gaat van 3 naar 2 (Thans en Taihuttu, beoordeeld); "Overlijdensdatum verschilt" blijft 6.
  - **Mogelijk vervolg (niet gedaan):** bij andere spelers met een bidprentje dat dezelfde sterfdatum noemt `ds` van "historiesite" naar
    het bidprentje zetten. Dat kan met dezelfde regel in persoon_correcties.json.
- **Prompts: één per onderwerp (besluit Dave 24-12-2026).** `docs/prompts/bronnen_doelpunten_en_oefenduels.md` (D001-D660 en O01-O49,
  ID's vast; het adres van de oude site eruit) vervangt de 16 prompts `doelpunten_clubarchief_deel*.md` en de 3
  `oefenduels_clubarchief_deel*.md` (verwijderd); bovenaan staat de lijst van 198 D-ID's die vervallen en de 3 afwijkende (D114, D160,
  D236). Nieuw: `docs/prompts/personen_andere_bron.md` met vaste ID's: 622 spelers (S001-S622; eerst 45 zonder enige bron, dan 8 met een
  afwijking, dan 569 met alleen één herkomst, meestal Wikipedia), 43 trainers (T001-T043) en 78 bestuurders, voorzitters en managers
  (B001-B078), met onze waarde, wat precies ontbreekt, bronnen, regels (oude site en goodoldvenlo.nl tellen niet, niets gokken,
  privacy: bij levenden alleen geboortedatum, geboorteplaats en functie) en een vast JSON-antwoord, in rondes van 40. Koppeling ID →
  persoons-ID staat in de tabel (kolom Persoons-ID). `docs/prompts/OVERZICHT.md` bijgewerkt (ontbrekende_oefenduels_deel3 is bij een
  andere chat). Spelers zonder geboortedatum (169) staan niet in de prompt: daar is geen gegeven van de oude site te vervangen.
- **Doelpunten alleen uit het clubarchief: 660 → 462 officiële duels (24-12-2026).** De VVV-makers van 198 duels (1983-84 t/m
  2013-14) zijn bevestigd met bronnen die al in de repo stonden maar nog niet op makers waren vergeleken: voetbal.com (worldfootball.net,
  `pipeline/raw/wf_*.txt`, 195 duels) en voetbalarchieven.nl (`voetbalarchieven_prof.json`, 13; 10 duels hebben beide). Alleen bevestigd als de VVV-makers
  gelijk zijn; een eigen doelpunt van de tegenstander staat bij voetbal.com onder de naam van de maker (11 keer, zelfde minuut, naam
  niet in de VVV-opstelling: als notitie bij de bron). 10 minuutverschillen staan als `verschillen` en zijn volgens de regel automatisch
  beoordeeld. Vastgelegd in `wedstrijd_bronnen.json` (veld doelpunten bij de bron). **Afwijkend: 3** — VVV – MVV 7-10-1988 (D114):
  voetbal.com noemt Rob Delahaye als maker van de 1-1, wij Jos Rutten (nu in CONTROLE); Eindhoven – VVV 18-8-1990 (D160) en VVV – Emmen
  5-2-1993 (D236): het scoreverloop van voetbalarchieven.nl mist een doelpunt (Driessen resp. Graef), dus geen bevestiging.
  Geprobeerde routes zonder resultaat: Wikipedia-seizoenspagina's van de tegenstander (steekproef 1989-90 en 1990-91: 8 van 30 pagina's
  bestaan; ze geven alleen een kruistabel en wedstrijdverslagen van nacompetitie en beker, geen VVV-competitieduels; gestopt), lu_vb.txt
  (geen overlap), de bijschriften van wedstrijdvideo's (77 video's bij open duels, maar zonder makers; de beelden zelf kunnen wel
  helpen). De bekerpagina's waren al gedaan; nacompetitie komt in de lijst niet voor. **Oefenduels (49): geen nieuwe bron** (voetbal.com
  en Transfermarkt in de repo hebben die duels niet). Stats en officiële tellingen ongewijzigd.
- **Personen: bronnen per gegeven buiten de oude site (opdracht Dave 24-12-2026).** Nieuw brondatabestand
  `pipeline/persoonsbronnen.json`: per persoons-ID en per veld (b, gp, dd, dp, fn, l; bij clubmensen `seizoenen`) de bronnen die
  dezelfde waarde geven als data.json, plus een lijst `afwijkingen`. Gevonden in: de Wikipedia-seizoenspagina's van VVV (selectie- en
  statistiektabellen met geboortedatum, 1954-55 t/m 2026-27; infobox trainer, voorzitter en assistent-trainer per seizoen), de al
  aanwezige bestanden `deaths_vb.txt` (voetbal.com), `deaths_wp.txt`, `deaths_wd.txt`, `births_extra.txt`, `personen_extra.json`, het
  boek Van Gijs tot Mikan (trainers 1954-1981) en nl.wikipedia-artikelen van 33 trainers en bestuurders (alleen als het artikel VVV
  noemt en de geboortedatum gelijk is). Koppeling uit een seizoenspagina alleen als de speler dat seizoen voor VVV speelde (naam, of
  achternaam + voorletter en uniek in die selectie); alle Wikipedia-pagina's samen tellen als één herkomst. wikidata.org is hier niet
  geprobeerd. **Telling** (herkomsten buiten de oude site per gegeven):
  - vóór: per gegeven was niets vastgelegd. Alleen `pbron` bij 46 spelers (per persoon, niet per gegeven); `ds` bij 98 overlijdensdata,
    waarvan 53 "historiesite"; `src` bij 54 van de 140 clubmensen (86 zonder: 58 bestuur, 28 trainers).
  - na, spelers: geboortedatum (664 bekend) 0 bronnen 32, 1 bron 542 (bijna alle alleen Wikipedia), 2+ 90; overlijdensdatum (94) 13 / 54 / 27;
    geboorteplaats (29) 0 / 19 / 10; overlijdensplaats (23) 0 / 18 / 5.
  - na, clubmensen (persoonsgegevens / functie en seizoenen): trainers (47) 0 bronnen 5 en 0, 1 bron 34 en 17, 2+ 8 en 30;
    voorzitters (14) 1 bron 4 en 0, 2+ 10 en 14; bestuur & management (79) 0 bronnen 52 en 50, 1 bron 21 en 24, 2+ 6 en 5.
  - **Afwijkingen voor Dave: 38 regels bij 32 personen** (niets gewijzigd), in `persoonsbronnen.json` → `afwijkingen`, o.a. geboortedatum
    Willy Heger (wij 26-8-1928, Wikipedia 24-8), Theo Appeldoorn (4-3-1943; Wikipedia en voetbal.com 4-9), Mikan Jovanovic (20-10-1947;
    Wikipedia 31-8-1950), Jean Thans (1942; voetbal.com en Wikidata 1943), André Oostrom (1952; Wikipedia en Wikidata 1953), John Taihuttu
    (8-11-1954; voetbal.com en Wikidata 18-11), Levi Smans (2004; Wikipedia 2003), Levi Titulaer (2002; Wikipedia 2003), Marnix Kolder
    (1981; Wikipedia 1983), Lasse Wehmeyer, Medy Elito, Maiky Fecunda, Ennio van der Gouw, Simon Janssen, Robert Janssen en Norbert Ringels
    (Wikipedia geeft een heel andere datum: mogelijk een naamgenoot), Doeke Hulshuizen, Henk van Stee en Mario Captein (Wikipedia-artikel);
    overlijdensdatum Herman Teeuwen (wij 9-10-2003; voetbal.com en Wikidata 10-10), Harrie Heijnen, Frans Derix, Willy Heesakkers, Eddy
    Krieger, John Taihuttu.
  - Wat overblijft staat in de prompt `docs/prompts/personen_andere_bron.md` (zie hieronder).
- **VVV-Venlo – MVV Maastricht 2-0 (23-11-2026) ingevoerd (opgave beheer 24-12-2026):** oefenduel (`c` V) op sportpark 't Ven in
  Kelpen-Oler, achter gesloten deuren (in de notitie; `zonder_publiek` is alleen voor officiële duels), via `oefen_kranten.json` en
  `match_fix.json` (`src` toegevoegd/wikipedia, zoals SC Amersfoort 1982). Bronnen: Wikipedia (VVV-Venlo in het seizoen 2026/27) en
  "Instagram-bericht over VVV – MVV" (instagram.com/p/DgGO3W_jEm1), als tweede bron opgegeven door de beheerder; door ons **niet
  gelezen** (Instagram is hier niet bereikbaar) en afzender onbekend, zo staat het ook in de notitie bij de bron. Geen opstelling of
  makers: volgens de beheerder speelde er een jeugdspeler mee, naam nog onbekend. Samengevoegd met de invoer van een andere chat (één duel, stadion `t-ven-kelpen-oler`).
  `oefenduels_invoeren.py --droog` geeft nu "niets nieuws" (eerst: voorstel voor dit duel). stats.json: alleen oefenduels +1 en het
  stadion; officiële tellingen gelijk. ONTBREKENDE_DUELS_WIKIPEDIA, prompt deel 3 (nr 14) en OVERZICHT (734 open) bijgewerkt.
- **Antwoorden ontbrekende oefenduels deel 1 en 2 verwerkt (opgave beheer 24-12-2026):** tien oefenduels (`c` V) ingevoerd met
  Wikipedia (seizoenspagina) plus minstens één krant: PSV 25-5-1955 (2-4, Vitesse-terrein Gennep, neutraal, 3.000), Alemannia Aachen
  1-8-1956 (1-2, Kellen, neutraal, 5.000), GVAV 11-8-1956 (1-1, Be Quick-terrein Zutphen, neutraal; bij ons `FC Groningen` met naam
  "GVAV - VVV"), Patro Eisden 24-8-1960 (0-2), Stade Leuven 1-11-1962 (3-1; ANP-bericht in twee kranten = één bron), Nederlands Amateur
  Elftal 18-12-1963 (0-0, KNVB-sportcentrum Zeist), FC Neuss 8-5-1965 (2-5; als `FC Neuss 2`, zoals de return van 23-5-1965; Wikipedia
  zegt VfR Neuss; datum alleen Wikipedia, notitie "ruim 14 dagen"), FC VVV (A) – FC VVV (B) 15-10-1967 (4-2, intern, zoals FC VVV (C)
  in 1977), KFC Turnhout 22-5-1979 (3-3) en Wilhelmina '08 31-10-1991 (2-0). Via `oefen_kranten.json` (`toevoegen`) en `match_fix.json`
  (opstelling en makers met `een_bron_velden`, onvolledig en deels aangekondigd: `src.lu`); drie nieuwe stadions in `stadions.json`
  (Vitesse-terrein Gennep, Be Quick-terrein Zutphen, KNVB-sportcentrum Zeist; Gennep en Zutphen als neutraal) en drie clubs in
  `clubs_meta.txt`. Niet ingevuld bij twijfel: scheidsrechter PSV (beschadigd, "nog controleren"), maker GVAV (Lacroix/Kruger/Kroeze),
  scheidsrechter Florin bij GVAV (alleen achternaam; een losse "Florin" maakte de koppeling van Gerard Florin in een competitieduel
  onzeker, dus in de notitie), Janssen/Jansen in 1956 (niet aan een speler gekoppeld; Janssen staat als maker van de 1-0 zonder ID).
  Koppelingen op achternaam binnen de selectie: Heger = Willy Heger, Sleven = Hans Sleven, Theeuws = Jozef Theuws, Vic Jansen = Victor
  Janssen, De Bruyn = Frans de Bruin, Heinen = Harrie Heijnen. Geen nieuwe personen. stats.json: alleen oefenduels (+10) en "overig"-regels
  bij spelers; officiële tellingen, scheidsrechters en records gelijk. `test_claude.js` r.208: KNVB-deel 1954-55 heeft nu 29 duels
  (het oefenduel tegen PSV erbij), verwachting van 28 naar 29 gezet. Niet ingevoerd: deel 1 nrs 4, 8, 11-15, 17, 18 en deel 2 nrs 9, 12
  (open, met zoektips); voetbal-hockey (VHC 1967, 1993) en zaalvoetbal (deel 2 nrs 3, 4, 5, 7, 8) bewust niet (besluit Dave 24-12-2026).
  `docs/ONTBREKENDE_DUELS_WIKIPEDIA.md` en `docs/prompts/OVERZICHT.md` bijgewerkt (nu 735 openstaande duels).
- **Nog open met alleen het clubarchief (opdracht 24-12-2026):** telling klopte (doelpunten 805 officiële duels, 1983-84 t/m 2014-15;
  uitslag 49 oefenduels; opstelling 1 duel, HVC – FC VVV 21-1-1968). Doelpuntenmakers vergeleken met Wikipedia (seizoenspagina's van VVV
  en de wedstrijdpagina's per competitie, waarvan voor 1983-2015 alleen 1984/85, 1989/90, 1990/91, Eredivisie 1986/87, 1991/92, 1993/94,
  2011/12 en 2012/13 bestaan; de beker-pagina's noemen geen makers bij VVV). **Bevestigd: 145** (120 via de seizoenspagina, 25 via een
  wedstrijdpagina): makers van VVV gelijk, tegenstander gelijk of door Wikipedia niet genoemd. 38 daarvan hebben minuutverschillen; die
  staan als `verschillen` en zijn volgens de regel van 15-12-2026 automatisch beoordeeld. **Afwijkend: 1** (DOVO – VVV 1-10-1988: Wikipedia
  noemt Slagboom waar wij een derde goal van Boere hebben; in CONTROLE). Bij 113 duels geeft Wikipedia de doelpunten zonder namen, bij
  546 helemaal niet. **Nu open: doelpunten 660**, uitslag 49, opstelling 1. Prompts: `docs/prompts/doelpunten_clubarchief_deel1.md` t/m
  `deel16.md` (31-60 duels per deel, per seizoen), `docs/prompts/opstelling_clubarchief_1968.md`, en het overzicht van alle open prompts in
  `docs/prompts/OVERZICHT.md` (23 prompts, 754 duels).
- **SC Amersfoort – FC VVV 2-0 (17-10-1982) als niet-tellend duel (besluit Dave 24-12-2026):** toegevoegd via `oefen_kranten.json`
  (`toevoegen`, met `c` "X") en `match_fix.json`: rust 0-0, Wim van 't Land 53' en 81', 750 toeschouwers, scheidsrechter Bouke Draaisma,
  notitie "Uitslag geschrapt: SC Amersfoort ging op 15 december 1982 failliet en werd uit de competitie genomen; de gespeelde duels telden
  niet mee." Bronnen: Wikipedia FC VVV in het seizoen 1982/83, Eerste divisie 1982/83/Wedstrijden (doelpunten, toeschouwers, arbiter) en
  SC Amersfoort, met het besluit. Geen `c_orig` (dat veld hoort volgens DATAMODEL alleen bij `gestaakt`); zie verzoek aan C. Geen
  trainer gezet. stats.json: tellingen, stand 1982-83 en records gelijk; alleen `logo_per_seizoen` en `stadion_per_wedstrijd` (Birkhoven)
  kregen een regel. CONTROLE ongewijzigd.
- **Ontbrekende oefenduels deel 3 (2000-2026), 14 duels nagezocht (24-12-2026):**
  - Ingevoerd via `pipeline/oefen_kranten.json`: Odra Opole – VVV 1-0 (21-2-2008; WP SportoweFakty + Wikipedia) en VVV – MVV Maastricht
    2-0 (23-11-2026; Instagram VVV-Venlo O17 + Wikipedia, bronkeuze Dave; het bericht zelf is niet ingezien).
  - Vraagteken, geen tweede bron: 7 duels uit 2004-2007. Afgelast, niet invoeren: 5. Zie `docs/ONTBREKENDE_DUELS_WIKIPEDIA.md`.
- **Uitgezocht uit de lijst ontbrekende duels (24-12-2026):**
  - SC Amersfoort – FC VVV 2-0 (17-10-1982): geschrapt duel. Wikipedia (FC VVV in het seizoen 1982/83: doorgestreept, "uitslag geschrapt
    na faillissement SC Amersfoort op 15 december 1982"; Eerste divisie 1982/83/Wedstrijden: "de gespeelde wedstrijden telden niet mee")
    en de eindstand (VVV 30 duels, 16 clubs) zeggen hetzelfde; onze data heeft 30 competitieduels van VVV in 1982-83 en klopt met de
    stand. Besluit Dave 24-12-2026: ingevoerd als niet-tellend duel, zie hieronder.
  - VVV – MVV Maastricht 2-0 (oefenduel, maandag 23-11-2026, Kelpen-Oler, zonder publiek, makers onbekend): alleen Wikipedia. ESPN en
    vvv-venlo.nl zijn vanuit deze omgeving niet bereikbaar; niet ingevoerd. (Later op 24-12-2026 ingevoerd met een tweede bron van de beheerder, zie boven.)
  - Prompts voor de overige 44 duels (39 waarschijnlijk ontbrekend + 5 zonder uitslag, inclusief MVV):
    `docs/prompts/ontbrekende_oefenduels_deel1.md` (1954-1966, 18), `deel2.md` (1967-1999, 12), `deel3.md` (2000-2026, 14).
- **Duels op Wikipedia die niet bij ons staan (vraag Dave 24-12-2026):** alle Wikipedia-seizoenspagina's (1954-55 t/m 2026-27)
  vergeleken met data.json (zelfde dag ±1). Lijst in `docs/ONTBREKENDE_DUELS_WIKIPEDIA.md`; niets ingevoerd (een oefenduel uit de
  proftijd heeft twee bronnen nodig). Waarschijnlijk echt ontbrekend: 1954-1979 24, 1980-1999 7, 2000-2026 9 (bijna alle oefenduels;
  één competitieduel: SC Amersfoort – FC VVV 0-2 op 17-10-1982, mogelijk geschrapt). Daarnaast 16 varianten van een bestaand duel
  (andere datum, vaak uitgesteld) en 5 zonder uitslag (nagaan). Niet meegeteld: 26 duels die nog gespeeld moeten worden of in 2019-20
  zijn afgelast, en 4 van de reservecompetitie. Opvallend recent: VVV – MVV Maastricht 2-0 (oefenduel 23-11-2026) ontbreekt bij ons.
- **Oefenduels met alleen het clubarchief als bron (opdracht 24-12-2026):** het waren er 554 (alle `c` "V", 1954-55 t/m 2024-25).
  Tweede bron gezocht in de oefenwedstrijdtabellen van de Wikipedia-seizoenspagina's ("VVV in het seizoen …", "FC VVV in het seizoen
  …", "VVV-Venlo in het seizoen …"): 28 stonden al in `pipeline/wikipedia/`, 47 zijn via nl.wikipedia.org opgehaald (werkmap buiten de
  repo). Delpher (jsru.kb.nl) is vanuit deze omgeving geblokkeerd.
  - **Bevestigd: 505**, uitslag en datum gelijk; bron in `wedstrijd_bronnen.json` (velden uitslag). Per paginareeks: VVV 253, FC VVV 192,
    VVV-Venlo 60. Bij 24 daarvan noemt Wikipedia de tegenstander anders, maar duidelijk dezelfde club (bv. SHS/Holland Sport,
    1. FC Mülheim, RKVB/Baexem); dat staat in de notitie.
  - **Afwijkend: 42**, niets aangepast. De bron staat in `wedstrijd_bronnen.json` met `verschillen` (zonder velden), dus in CONTROLE onder
    "Bronnen die afwijken van de site": thuis/uit 18, uitslag 8, datum 7, tegenstander 9 (bv. 6-8-1979 Witten 07 volgens het clubarchief,
    VOS volgens Wikipedia).
  - **Open: 7**, geen tweede bron: 27-2-1955 Fortuna '54, 16-5-1974 Duits Militair Elftal, 1-8-1980 Schwarz-Weiss Essen, 28-8-1982
    Leonidas, 6-1-1985 SV Herkenbosch, 20-7-2012 RK DEV, 29-7-2024 VVV-Venlo (uitshirt) (intern duel).
  - ~~**Kanttekening voor Dave:** de oefentabellen op Wikipedia geven geen bron.~~ Besluit Dave 24-12-2026: ze tellen als tweede bron
    (vastgelegd in AFSPRAKEN, Bronnen).
  - **Onderzoeksprompts** voor de 49 afwijkende en open duels (Delpher en andere bronnen, JSON-antwoordformaat):
    `docs/prompts/oefenduels_clubarchief_deel1.md` (1954-1979, 16), `…deel2.md` (1980-1994, 18), `…deel3.md` (1995-2024, 15).
  Oefenduels tellen niet mee; stats.json is ongewijzigd.
- **Tijdlijn 1954-55 (opdracht 23-12-2026):** de `datum_notitie` over de terugkeer naar VVV (10-8-1955) stond bij de naam SC VVV '03 en
  verscheen daardoor op 26-11-1954; ze staat nu bij de naam VVV vanaf 1955-08 ("Naamswijziging terug naar VVV aangenomen op de
  buitengewone ledenvergadering van woensdag 10 augustus 1955, samen met de reorganisatie met Sportclub Venlo '54 (De Volkskrant 08-08 en
  Limburgsch Dagblad 11-08-1955)."). SC VVV '03 heeft geen `datum_notitie` meer (`van` 1954-11-26 is al exact). De bestuursregel
  10-8-1955 (`tijdlijn.json`) en de regel bij Jo van Daalen (`personen_tijdlijn.json`) noemen niet meer "volledige fusie" en "Sportclub
  VVV '03": in de repo staat geen krantentekst van 11-8-1955 die dat letterlijk zegt, en Delpher is hier niet bereikbaar. Nieuwe
  bron bij de bestuursregel: Limburgsch Dagblad 1955-08-11. Een regel "Naam wordt weer VVV" op 10-8-1955 vraagt een bouwwijziging van C
  (zie Klaar voor andere chat).
- **Opstelling Blackburn Rovers – VVV 5-4-1960 (oefenduel, opgave beheer 23-12-2026):** aangekondigde opstelling uit het wedstrijdprogramma
  van Blackburn Rovers (rugnummers 1-11; wissels onbekend) in `match_fix.json`, met `een_bron_velden` ["opstelling"], `src.lu`
  "wedstrijdprogramma (aangekondigd)" en de notitie over old gold and black; bron in `wedstrijd_bronnen.json`. Het beeld staat niet in de
  beeldbank. Gekoppeld: J. Cordang → Jacky Cordang (keeper 1955-1961; Jac Cordang speelde alleen in 1963), H. Lamberts → Hay Lamberts,
  H. Steegh → Harrie Steegh, H. Teeuwen → Herman Teeuwen, A. v.d. Hurk → Ton van den Hurk, G. Nass → Gijs Nass, J. Theuws → Jos (Jozef)
  Theuws, G. Edwards → Graham Edwards, C. de Meulemeester → Cor de Meulemeester (niet A. de Meulemeester), J. Schatorje → Jan Schatorjé;
  alle tien speelden in 1958-61 voor VVV. **Niet gekoppeld: P. Sleven** (nr. 11). Hans Sleven speelde toen bij VVV, maar de voorletter
  wijkt af en Wikipedia geeft als volledige naam alleen "Hans Sleven". Besluit Dave 23-12-2026: voorlopig gekoppeld aan Hans Sleven,
  met de notitie "Op het programma 'P. Sleven'; voorlopig gekoppeld aan Hans Sleven, nog na te gaan". Het ID `p-sleven` blijft in
  `personen_ids.tsv` staan maar wordt nergens gebruikt; er is geen apart profiel meer. Scheidsrechter "J. Parkinson (Blackburn)" uit
  hetzelfde programma: `rf` "J. Parkinson" (één bron, mag bij scheidsrechters). Officiële tellingen in stats.json zijn gelijk; er komt
  alleen per speler een regel "oefenduel" bij.
- **Open – P. Sleven of Hans Sleven?** Het programma van 5-4-1960 noemt "P. Sleven"; ook het bijschrift van de elftalfoto 1958-59 in
  de beeldbank noemt "P. Sleven". Voorlopig gekoppeld aan Hans Sleven; nog na te gaan.
- **Gestaakt duel 21-1-1968 (besluit Dave 22-12-2026):** het clubarchief zette dit duel bij Achilles '29 (0-0), maar het was HVC - FC VVV
  (uit), speelronde 21 van de eerste divisie 1967-68 (Wikipedia: andere duels van ronde 21 op 21-1-1968, HVC - FC VVV op 7-4-1968).
  `o` "SC Amersfoort", `n` "HVC - FC VVV", `h` 0, stand 1-1 bij de staking, `c` "X"; wid blijft "1968-01-21". C zette `gestaakt`,
  `c_orig` en `overgespeeld` (f9ff90f). Aanvulling uit voetbalarchieven.nl en Delpher (opgave beheer 22-12-2026), in `match_fix.json`:
  38' Burhenne 0-1, 43' Temming 1-1 (De Tijd: "ongeveer"), 3.000 toeschouwers, scheidsrechter Klopper; ruststand 1-1 volgt daaruit
  (berekend; De Tijd zet beide goals vóór rust). Notitie: gestaakt rond de 65e minuut volgens De Tijd, met de vermelding dat het
  clubarchief 55 minuten geeft. Bronnen in `wedstrijd_bronnen.json`: clubarchief, Wikipedia, voetbalarchieven.nl, De Tijd (artikel
  "22 jan.", Delpher dateert 31-1), Friese Koerier, Het Parool, De Telegraaf 22-1-1968. De Telegraaf lijkt "Nouta" als scheidsrechter
  te geven (slecht gescand): beoordeeld, Klopper blijft. De VVV-opstelling (11 spelers, alleen clubarchief) is op besluit Dave 22-12-2026 opgenomen met `een_bron_velden` ["opstelling"]; De Tijd bevestigt Swinkels op doel. Alle 11 hadden al een ID. In stats.json blijven wedstrijden, minuten en goals gelijk; er komt per speler alleen een regel "telt niet mee" bij, en `minuten_per_wedstrijd` krijgt 11× 90 (zoals bij 1956-11-18; zie Klaar voor andere chat, C). Het duel staat niet meer
  in CONTROLE "Uitslag alleen uit het clubarchief". Achilles '29 houdt 11 andere duels.
- **7-4-1968 HVC - FC VVV 3-1:** voetbalarchieven.nl (Wisse, Van Elst, Wisse, Temming; 2.500; Keizer) en De Tijd 8-4-1968 (3-1, 2.500)
  bevestigen wat er stond; niets veranderd, alleen de twee bronnen toegevoegd. Ruststand 2-1 blijft berekend uit de minuten van
  Transfermarkt; geen bron geeft de ruststand zelf.
- **West-Duitsland (besluit Dave 22-12-2026, het land ten tijde van de duels):** 33 Duitse tegenstanders met alle duels tussen 23-5-1949 en
  2-10-1990 staan nu als West-Duitsland, met de toelichting "land ten tijde van de duels". Een daarvan is Borussia Neunkirchen
  (Intertoto 1961, het enige officiële duel), dus het landfilter van de tegenstanderslijst toont "West-Duitsland" als eigen keuze.
  Acht clubs speelden vóór én na 1990 en blijven Duitsland, met de toelichting "speelde vóór en na de Duitse eenwording (1990)":
  Alemannia Aachen, Borussia Mönchengladbach, Borussia Mönchengladbach U23, Fortuna Düsseldorf, MSV Duisburg, Rot-Weiss Essen,
  SV Straelen en Wuppertaler SV. Niet omgezet; besluit Dave 22-12-2026: deze blijven Duitsland (afgehandeld):
  - de 25 clubs met alleen duels vóór 1949 (1906-1929), want toen bestond West-Duitsland nog niet;
  - Duisburger SpV, met duels in 1909 en 1956.
  20 clubs met alleen duels na 1990 blijven Duitsland.
- **Ploegnaam 1954-55 deel KNVB (besluit Dave 22-12-2026):** `seizoen_delen["1954-1955"]` deel KNVB heeft nu als ploeg "Sportclub VVV '03"
  (`build_data.py`; bron: clubnamen.json SC VVV '03). Alleen dat veld veranderde, in data.json en stats.json; tellingen zijn gelijk. De
  deelpagina toont nog 28 duels (test_claude.js). Legenda en kleurregel tonen de naam via `deelPloeg`.
- **Clubkleuren 1954-55 per deel (besluit Dave 22-12-2026, veld `deel` van C):**
  - NBVB (Sportclub Venlo '54): rood-blauw. Bronnen: de opgave van het beheer, en als tweede bron het bijschrift bij een foto van het
    Nationaal Archief over de eerste profwedstrijd in Alkmaar (staat in `sportclub_venlo54.json`).
  - KNVB (Sportclub VVV '03): blauw-wit. Bronnen: de opgave van het beheer en de bronnen bij de clubnaam SC VVV '03 (Dagblad voor
    Noord-Limburg 1954-11-27, venlonaren.net). Welke van die twee de kleur noemt, kon ik niet nagaan.
  - KNVB-najaar (de amateurs) valt onder de geel-zwarte periode zonder `deel`.
  De geel-zwarte notities verwijzen nu naar deze periodes in plaats van naar een "nog niet gevonden" blauw-wit. `pipeline/test_claude.js`
  (r.104, test van D) telde de rood-blauwe deelperiode mee als rood-wit seizoen; aangepast naar `!x.deel`.
- **Landen die niet meer bestaan (besluit Dave 22-12-2026: het land ten tijde van de duels):** Inter Bratislava (1985) heeft nu
  Tsjechoslowakije. Zagreb (1956) heeft Joegoslavië, met in de toelichting dat het een club uit Zagreb is maar dat niet vaststaat welke.
  Verder geen tegenstanders uit Joegoslavië, de Sovjet-Unie, de DDR of Tsjechoslowakije; Dynamo Dresden speelde pas in 2012 tegen VVV.
  West-Duitsland is niet doorgevoerd: 67 Duitse tegenstanders speelden vóór 3-10-1990 tegen VVV, en 8 daarvan ook daarna. Dave beslist.
- **Land bij alle tegenstanders (opdracht 22-12-2026):** 446 clubs nieuw in `clubs_meta.txt`, allemaal met status "?" (geen bron in de
  repo voor opgegaan/opgeheven), zonder toelichting. Per land: Nederland 268, Duitsland 86, België 39, Engeland 10, Spanje 6, Griekenland 4, Israël 4, Bulgarije 3, Qatar 3, Wales 2, Portugal 2, Turkije 2, Oostenrijk 2, Zweden 2, Brazilië 2, Marokko 2, Egypte 1, Saoedi-Arabië 1, Verenigde Arabische Emiraten 1, Verenigde Staten 1, Frankrijk 1, Italië 1, Roemenië 1, Slowakije 1, Suriname 1.
  `build_data.py` sloeg regels over waarvan de naam in ONAME staat. Daardoor kregen MVV, NAC en TOP (namen uit de amateurtijd) geen
  clubgegevens; dat is opgelost. Nu hebben nog 70 tegenstanders geen land:
  - afkorting of korte naam zonder plaats; geen bron in de repo die het land geeft: ADS, Al Massary, Bevo, BSC Unisson, DIS, EWC, Excellent, FC Oda, FCRIA, GSV, HBSV, HMS, Holland, Horn, HVV, Juventino, KEV, KFC, KSV Horn, KVC, Laar, Leonidas, LVVV, Megacles, Montagnards, MVC, Nord Club Foresta, ODC, Olympia, Resia, Reünie, RFC, RVC, SC Teutonia, Shendyan Dind, Sparta, Sporting ST, SV EMS, SVC 2000, SVEB, SVN, SVVH, VCH, Vesta, Victoria, Volharding, VSCO, VVOP.
  - aanduiding met amateurklasse maar zonder plaats (Nederlands of Belgisch niet zeker): Blauw Geel (2e kl. am.), Essen (3e kl. am.), Excelsior (3e kl. am.), Excelsior (4e kl. am.), Sparta (4e kl. am.), Vitesse (3e kl. am.).
  - selectie- of gelegenheidsteam zonder eenduidig land: (selectie) Walsberg, Duits Militair Elftal, Grenzland-Auswahl, Kempense Combinatie, Kreis Elftal Moers, Kreis Koblenz, Streekelftal, Streekelftal Breyell, UEFA Jeugd (16-18 jaar), Venlo.
  - Zagreb (1956): club en land (Joegoslavië/Kroatië) niet eenduidig: Zagreb.
  - korte naam zonder plaats; geen bron in de repo die het land geeft: Bieslo, Boekoel, Brevendia, FCV, Veritas.
- **Stamboom Roda JC (besluit Dave 22-12-2026, één bron: Roda JC, "De stamboom van Roda JC"):** `clubs_meta.txt` heeft nu de volgende
  toelichtingen, met datums:
  - Rapid JC: 14-11-1954, uit Juliana en Rapid '54.
  - Roda Sport: 10-11-1954, uit SV Bleijerheide en SV Kerkrade Minor.
  - Roda JC Kerkrade: 27-06-1962, uit Rapid JC en Roda Sport.
  Nieuw toegevoegd: Juliana (opgericht 20-07-1910), Bleijerheide (27-07-1914) en Rapid '54 (01-07-1954). Juliana en Bleijerheide hebben
  status "?", omdat de stamboom niets zegt over een voortgezette amateurclub. VVV speelde tot 1990 nog tegen Juliana; dat staat in de
  notitie. "Kerkrade" (twee duels in de 1e Klasse Zuid I 1949-50) is niet gekoppeld: niet zeker of dat SV Kerkrade Minor is.
- **Periodetitel 1983-84 (besluit Dave 22-12-2026):** vierde periode, beslist op 6-5-1984 (VVV – FC Twente 4-2), in `periodetitels.json`
  met `een_bron: true`. Bron: de tv-beelden met de periodestand na afloop. nl.wikipedia (Eerste divisie 1983/84) noemt geen
  periodekampioenen. Klopt met de data: in de vierde periode (31-3 t/m 12-5-1984) won VVV 6 duels en speelde het 1 keer gelijk, dus 13
  punten na 7 duels. Het label "Periodetitel" en de erelijst gaan samen. DATAMODEL `periodetitels` aangevuld met `een_bron?`.
- **Clubkleuren VVV en naamgeschiedenis Heracles (besluit Dave 22-12-2026):** `clubkleuren.json` heeft nu drie perioden zonder overlap:
  geel-zwart 1904-05 t/m 1966-67, rood-wit 1967-68 t/m 1981-82 en geel-zwart vanaf 1982-83. Geel-zwart is voorlopig ("opgave beheer
  22-12-2026"; er was ergens een periode blauw-wit, die nog niet gevonden is). De notitie bij rood-wit zegt nu dat 1966-67 nog geel was.
  `build_data.py` vult `seizoenen` nu ook voor de amateurtijd (alle 123 seizoenen vanaf 1904-05, voorheen alleen de profseizoenen) en
  stopt de bouw als perioden overlappen. Heracles Almelo kreeg in `clubs_meta.txt` een toelichting over de namen (Hercules 1903, Heracles
  1906, SC Heracles '74 in 1974, Heracles Almelo in 1999). Bron: de clubsite. Wikipedia zegt hetzelfde, maar haalt het van de clubsite,
  dus het telt als één bron.
- **Doelpuntminuten deel 5 (49 profduels 1964-1981, krantenonderzoek aangeleverd 22-12-2026):** brondata in `pipeline/kranten_minuten_deel5.json`,
  verwerkt door `pipeline/kranten_minuten_invoer.py`. Dat script draait na `kranten_scoreverloop_invoer.py` en geeft bij opnieuw draaien
  hetzelfde resultaat. Gevuld zijn 153 lege minuten: 104 met twee bronnen, 49 met één bron of met kranten die elkaar tegenspreken
  (`een_bron_velden: ["doelpunten"]` bij 19 duels). De ruststand is gevuld bij 47 duels, waarvan 19 duels op één bron rusten; daar is
  geen markering voor (`een_bron_velden` kent geen "ruststand").
  Geen bestaande minuut overschreven, geen uitslag gewijzigd. Profduels met een lege doelpuntminuut: 253 → 211 (lege minuten 916 → 763);
  zonder ruststand 244 → 197. Makers aangepast (meerderheid van de kranten):
  - DHC 19-4-1964: 0-1 door Verhagen.
  - Alkmaar '54 18-10-1964: 1-0 door Paul Amara.
  - Den Bosch 17-9-1967: volgorde 0-1 Tinus (53), 0-2 Hoefs (78).
  - AZ 3-6-1968: 0-1 door Dekker.
  - RCH 12-4-1971: 2-0 door Verbong in plaats van een eigen doelpunt (lu: Verbong 1); de 4-2 was geen strafschop.
  DFC 1972, Den Bosch 1974, Vlaardingen 1979 en Excelsior 1981 bleven ongewijzigd; de afwijkende krant staat in de notitie. NEC 16-1-1977:
  notitie aangepast (de minuut van het eigen doelpunt is nu bekend).
- **Gerrit Schencke, volledige naam en positie (besluit Dave 22-12-2026):** `fn` "Gerhard Schenke" en de SKV Regensburg-PDF als tweede
  bronregel in `personen_extra.json`. Het blijft `een_bron`, want Wikipedia noemt die PDF zelf als bron. `pos` A ("Halbstürmer") via `pos_fix.txt`;
  er stond geen positie, en Wikipedia zegt middenvelder. De PDF is vanaf hier niet bereikbaar en heb ik niet gelezen.
- **Gerrit Schencke, geboorteplaats (besluit Dave 22-12-2026):** `gp` "Breslau (nu Wrocław, Polen)" in `personen_extra.json`, één bron
  (Wikipedia – Gerrit Schencke, dat de SKV Regensburg aanhaalt), `een_bron`. Geboortedatum 18-8-1926 klopt met Wikipedia. Eerste plaats in de
  vorm "oude naam (nu …)"; tot nu toe stond er alleen "Bandung (Indonesië)" e.d.
- **Sparta – VVV 16-8-1970 (beker), 1-1 door Verbong (besluit Dave 22-12-2026):** scoreverloop op Verbong (48'), via `KEUZE` in
  `kranten_scoreverloop_invoer.py`. Zes kranten noemen Verbong, en de opstelling had hem al. De nieuwe Limburger, het Rotterdamsch Parool en
  Het Parool noemden Burhenne, net als het clubarchief. Uitslag ongewijzigd.
- **Makers in de opstelling naar de kranten en de notities bij Heracles 1993 weg (besluiten Dave 22-12-2026):** Sparta 13-1-1957: het
  doelpunt staat nu bij Sleven, niet meer bij Snijders. NAC 19-5-1957: bij Janse, niet bij Sleven. Sparta 16-8-1970 (beker) blijft zoals het
  was: zes kranten (Limb. Dagblad, Telegraaf, Vrije Volk, Handelsblad, De Waarheid, Leeuwarder Courant) noemen Verbong als maker van de 1-1,
  drie (De nieuwe Limburger, Rotterdamsch Parool, Het Parool) Burhenne. Het scoreverloop blijft Burhenne, de opstelling Verbong; dat verschil
  blijft staan tot Dave kiest. De notities die A bij Heracles 9-5 en 12-5-1993 had toegevoegd zijn weg. Bij 9-5 staat nog de oude
  notitie uit `build_data.py` ("Gestaakt en later opnieuw (uit)gespeeld; telt niet mee"), net als bij Feyenoord 4-11-2018. Het
  invoerscript gebruikt nu bij `lu`/`ev` de bouwnaam uit `personen_ids.tsv` (een getoonde naam zoals "Jos Theuws" maakte anders een
  nieuwe persoon aan).
- **AGOVV – VVV naar 26-5-1969 en Heracles – VVV 1993 (besluiten Dave 22-12-2026):** AGOVV via `d` in `match_fix.json` (sleutel blijft de
  clubarchiefdatum 1969-05-27, met `_datum_bron`); de kranten staan nu onder `1969-05-26|AGOVV Apeldoorn` in `wedstrijd_bronnen.json`.
  Wedstrijd-ID wordt `1969-05-26`; het duel stond niet in `wedstrijd_ids.json` (geen dag met twee duels), en verder verwees niets
  (beelden, beheer, verhalen, aftrap) naar 1969-05-27. Heracles: het gestaakte deel van 9-5-1993 blijft `X` en het restant van
  12-5-1993 blijft het officiële competitieduel (eindstand 0-2). Dat is net zo geregeld als Feyenoord 4-11-2018 / 6-12-2018 en voorkomt dat
  het duel dubbel telt. Beide kregen een notitie die het competitieduel uitlegt; de 0-1 op 12-5 staat nu in minuut 23 (alle kranten).
  1992-93 klopt met de stand: 34 duels, 24-2-8, 84-46.
- **Scoreverloop 36 profduels 1955-1993 uit krantenonderzoek (aangeleverd 22-12-2026):** brondata in
  `pipeline/kranten_scoreverloop_1955_1993.json`, verwerkt door `pipeline/kranten_scoreverloop_invoer.py` (idempotent) in `match_fix.json`
  (`ev`, `ht`, `een_bron_velden`, zo nodig `lu`, `verlenging`) en `wedstrijd_bronnen.json` (de kranten met Delpher-link, velden doelpunten
  en ruststand; de opmerking van het onderzoek in de notitie van de eerste krant). Delpher-links niet nagekeken (vanaf hier onbereikbaar).
  Resultaat: 35 van de 36 hebben nu een compleet scoreverloop; 17 daarvan met `een_bron_velden: ["doelpunten"]` (minuten uit één bron of
  `een_bron`), 5 met een of meer doelpunten zonder minuut. Ruststand bij 35 ingevuld (overal was hij leeg). Geen uitslag gewijzigd.
  Zonder compleet scoreverloop (CONTROLE): 34 → 1 (Tiglieja 26-12-1957: volgorde na rust niet zeker, alleen bronnen); zonder ruststand
  278 → 244. 1961-06-01 en 1980-11-16 kregen `verlenging: 30` (n.v. in de kranten en de notitie van het clubarchief).
  **Andere makers** (twee of meer onafhankelijke kranten én voetbalarchieven.nl; het clubarchief alleen door Wikipedia gesteund), ook in
  `lu`: Fortuna '54 18-9-1955 Koopal 2× (niet Lamberts); Heracles 3-3-1968 Derix (niet eigen doelpunt Arnthof); AGOVV 26/27-5-1969
  Kooiman (strafschop) en Weijs (niet Derix en Tiny van Elst, die volgens de opstelling niet invalt); FC Wageningen 5-10-1969 Thonen
  (niet Rouleaux); Baronie 15-3-1970 eigen doelpunt Brouwers (niet Weeres); RBC 23-8-1970 Burhenne (niet Schuurs); FC Dordrecht
  10-2-1974 De Klerk de 3-3 (niet Jovanovic 2×); FC Dordrecht 6-4-1975 eigen doelpunt De Keizer de 5-0 (niet De Klerk 3×); PSV 4-3-1978
  eigen doelpunt Stevens (niet Van der Weide). Wikipedia-verschillen bij AGOVV, Baronie en RBC beoordeeld.
- **Trainer en tegenstander 9-10-1993 (opdracht Dave 22-12-2026):** het bekerduel (2e ronde, 5-3) was niet tegen AEK Athene maar tegen
  de amateurclub **Geldrop** (clubarchief "VVV - Geldrop / AEK"; Transfermarkt, voetbalarchieven.nl en Wikipedia – KNVB beker 1993/94:
  Geldrop). De fout kwam uit de link van het clubarchief (".../Geldrop / AEK" → " AEK" → `ONAME` AEK Athene). Via `match_fix.json`:
  `o` Geldrop, `tr` Frans Körver (Transfermarkt + zijn staf-periode 1992-94; het clubarchief gaf geen trainer, daarom ontbrak hij).
  Nieuwe regel `Geldrop` in `clubs_meta.txt`; Wikipedia en voetbalarchieven.nl in `wedstrijd_bronnen.json`. ID ongewijzigd (datum).
  **SC Enschede 18-11-1956** (gestaakt, `X`): `tr` Willy Kment via `match_fix.json`, op basis van zijn trainersperiode en de duels van
  11-11 en 25-11-1956; geen bron voor dit duel zelf (besluit Dave 22-12-2026).
- **Toeschouwers VVV-Venlo – Heracles Almelo 7-8-2026: 6.309 (besluit Dave 21-12-2026):** via `match_fix.json` (`a` en `src` met
  alleen `a: voetbalarchieven`; de rest van `src` gelijk aan de automatische invoer). Twee bronnen: voetbalarchieven.nl en Wikipedia
  (seizoen 2026/27); Transfermarkt gaf 6.500. `match_fix` gaat in de bouw voor op Transfermarkt; de beheerlaag heeft voor dit duel
  geen velden. Wachtrij-item w0023 stond al op `verwerkt` (automatisch, alleen bronnen); niet aangeraakt (beheerlaag, C/F).
- **Scheidsrechters bekerduels 2000-03 en SV TOP (opgave beheerder 21-12-2026):** de 15 open duels hebben nu `rf` (`match_fix.json`).
  Bron: nl.wikipedia "VVV in het seizoen 2000/01", "2001/02" en "2002/03" (titel zonder "-Venlo"; wedstrijdtabellen met "Arbiter",
  voornaam uit de link). Alle 15 namen kloppen met de opgave. De drie artikelen staan nu ook in `pipeline/wikipedia/`, zodat de bouw
  ze per veld vergelijkt (16 bekerduels kregen die bron in `bronnenlijst`; nieuwe verschillen alleen bij toeschouwers en
  doelpuntminuten, zie CONTROLE). FC Den Bosch 25-10-2001: `rf` Harry van Beek, in de notitie dat Kevin Blom hem na 46 minuten verving;
  `wikipedia.py` laat de vervanger ({{Wissel uit-in}}) nu weg uit de scheidsrechter. Zonder scheidsrechter: 69 → 54 profduels.
  Tegenstander 21-9-2000 en 21-8-2001 van TOP Oss naar **SV TOP** (amateurclub uit Oss; via `o` in `match_fix.json`, nieuwe regel in
  `clubs_meta.txt`, geen alias van TOP Oss). Bronnen: 21-9-2000 Wikipedia + voetbalarchieven.nl ("SV TOP"), 21-8-2001 Wikipedia +
  clubarchief ("SV TOP - VVV"). 11-8-2001 blijft TOP Oss (Wikipedia). Wedstrijd-ID's zijn de datum, dus ongewijzigd.
- **`src.a = 'TM'` alleen bij een aantal van Transfermarkt (melding C, 21-12-2026):** in `build_data.py` (duels uit het tabblad
  Toevoegen) werd `src.a` op `TM` gezet ook als Transfermarkt geen toeschouwers had. Nu alleen als `t['att']` er is, zoals al bij de
  andere tak. Gevolg in `data.json`: alleen VVV-Venlo – SC Heerenveen 28-10-2025 verandert (`src.a` weg, Transfermarkt niet meer met
  "toeschouwers" in `bronnenlijst`; de 3.692 komt uit Wikipedia via `match_fix.json`). Geen aantallen veranderd. Bij een `a` uit
  `match_fix.json` blijft `src.a` leeg (geen nieuwe waarde in het datamodel); de bron staat in `bronnenlijst`.
- **Toeschouwers VVV-Venlo – SC Heerenveen 28-10-2025 (beker, 0-3; opdracht Dave 21-12-2026):** 3.692 in `match_fix.json`, uit de
  wedstrijdtabel van nl.wikipedia "VVV-Venlo in het seizoen 2025/26" (lokale kopie en de actuele pagina; één bron volstaat). De
  coronaduels zonder publiek zijn niet aangeraakt (wacht op Dave).
- **Scheidsrechters profduels vanaf 2000 (opdracht Dave 21-12-2026; één bron volstaat):** van de 25 officiële duels zonder `rf` er 10
  aangevuld in `match_fix.json` uit de wedstrijdtabellen ("Arbiter") van nl.wikipedia, VVV-Venlo in het seizoen …: Excelsior 23-9-2003
  Dick van Egmond, Rijnsburgse Boys 7-8-2004 Richard Liesveld, Jong Feyenoord 21-9-2004 Hessel Steegstra, OJC Rosmalen 9-8-2005 Peter van
  Dongen, Excelsior Maassluis 20-9-2005 Don Heins (nieuw als scheidsrechter), De Graafschap 19-9-2006 Dick van Egmond, Excelsior 26-9-2007
  Kevin Blom, Achilles '29 13-12-2014 Allard Lindhout, Feyenoord 4-11-2018 (gestaakt, `X`) Bas Nijhuis, FC Eindhoven 22-3-2025 Clay Ruperti.
  Volledige namen uit de link van Wikipedia. Bron: de Wikipedia-seizoensbron stond al in `bronnenlijst` (met `scheidsrechter`), behalve
  bij Feyenoord 2018 (geen lokale kopie 2018/19): daar via `wedstrijd_bronnen.json`.
  **Niet gevonden (15):** de bekerduels 2000-01 t/m 2002-03 (EHC, MVV, Panningen, TOP Oss ×4, SC Heerenveen, Bennekom, FC Den Bosch,
  Gemert, Fortuna Sittard, Schijndel, FC Eindhoven, AGOVV). De Wikipedia-pagina's KNVB Beker 2000/01–2002/03 geven geen scheidsrechters
  (alleen bij de finale), er zijn geen seizoensartikelen VVV-Venlo 2000/01–2002/03, de bekerrijen in `voetbalarchieven_prof.json` hebben
  geen scheidsrechter, en voetbalarchieven.nl, Transfermarkt en voetbal.com waren vanuit deze sessie geblokkeerd. Delpher dekt die jaren
  niet. Mogelijke bron: knipsels van Dave of de clubverslagen.
  Opgemerkt: `build_data.py` vult `rf` niet uit Wikipedia, ook als de wedstrijdtabel een arbiter geeft (alleen vergelijken). Een
  algemene aanvulling (met de volledige naam uit de link) zou ook oudere duels kunnen vullen; niet gedaan, eerst overleggen.
- **Besluit Dave 20-12-2026 over `een_bron_velden`:** het veld blijft in `data.json` (niet naar de beheerlaag), en de site hoeft het
  niet te tonen. Het punt voor C, D en ontwerp (16-12-2026) onder *Klaar voor andere chat* is daarmee afgehandeld.
- **Geboorte Hai Berden (aangeleverd 20-12-2026; één bron):** geboren 21-1-1950 in Hout-Blerick (gemeente Venlo), bron
  "Wikipedia – Hai Berden" (nl.wikipedia.org/wiki/Hai_Berden). De VI-bronnen bij hem en Geraeds noemen geen geboortedatum; geen tweede bron
  in de repo. Sleutel `01-01-1900` en ID `hai-berden` ongewijzigd.
- **Twan Hol (`t-hol`, één bron, besluit Dave 20-12-2026):** in `personen_extra.json` weergavenaam "Twan Hol" (was "T. Hol"),
  geboren 5-12-1958 in Venlo, bron "Wikipedia – Twan Hol" (nl.wikipedia.org/wiki/Twan_Hol), `een_bron: true`. ID ongewijzigd.
- **Geboorte en overlijden Chris Wekking (aangeleverd door Dave 20-12-2026; één bron):** geboren 26-5-1914, overleden 31-5-2004
  (bron "Gemeentearchief Venlo, bidprentje (via openarchieven.nl)"). Geen plaatsen: het record noemt ze niet. Sleutel `01-01-1900` en
  ID `chris-wekking` ongewijzigd. Koppeling aan het bestuurslid: besluit Dave (20-12-2026).
- **Geboorte en overlijden Wiel Bruens (aangeleverd door Dave 20-12-2026; één bron):** geboren 27-1-1913, overleden 4-11-1971
  (bron "Grafgegevens begraafplaats Venlo (Wiel Bruens)"). Geen plaatsen ingevuld: een graf in Venlo zegt niets zeker over geboorte- of
  overlijdensplaats. Sleutel `01-01-1900` en ID `wiel-bruens` ongewijzigd. Koppeling aan het bestuurslid: besluit Dave (20-12-2026).
- **Geboorte en overlijden Sef Schreurs (aangeleverd door Dave 20-12-2026; één bron):** geboren 10-3-1927 te Maastricht, overleden
  8-7-2023 te Venlo (bron "mensenlinq.nl, overlijdensbericht Sef Schreurs (2023)", zonder URL). De sleutel `Schreurs/Sef/01-01-1900`
  bleef staan, zoals bij andere regels met een later gevonden datum (Van Aken, Bogers, Hendrix (I)); ID `sef-schreurs` ongewijzigd.
  Het bericht noemt VVV niet; de koppeling aan het bestuurslid is een besluit van Dave (20-12-2026).
- **Overlijden Wil Dusch (aangeleverd door Dave 20-12-2026; één bron):** overlijdensdatum 29-6-2015 uit een overlijdensbericht
  (bron "Overlijdensbericht Wil Dusch (2015)"). Belfeld staat niet als overlijdensplaats maar in de notitie ("woonde in Belfeld"):
  het is de plaats in de kop van het bericht. Geen geboortedatum; notitie: 90 jaar, dus geboren 1924 of 1925. Het bericht noemt
  VVV niet; de koppeling aan de oud-voorzitter (1966-1973) is een besluit van Dave (20-12-2026).
- **Bestuur 1998-99 uit het clubarchief (aangeleverd door Dave 20-12-2026; één bron):** het kopje *Bestuur & management* van seizoen
  1998-1999 in het clubarchief. Bron als naam zonder link: "Clubarchief VVV-Venlo, seizoen 1998-1999 (bestuur & management)".
  - Nico van Knippenberg: rollen `waarnemend voorzitter|Z|1998-1999` (notitie: tot 25-3-1999) en `juridische zaken|B|1998-1999` terug/erbij.
    De Wikipedia-bron (voorzitterslijst 1998–1999) is niet teruggezet: nl.wikipedia is vanuit deze sessie niet bereikbaar en de lijst
    die bij Geraeds als bron staat, laat Geraeds in 1999 beginnen; dat Wikipedia Van Knippenberg noemt, is dus niet bevestigd.
  - Gerard Geraeds: seizoen 1998-1999 erbij, rollen `voorzitter|Z|1998-1999 … 2002-2003` en `commerciële zaken|B|1998-1999`; notitie
    "voorzitter vanaf 25-3-1999" (datum uit één bron; Wikipedia noemt 1999).
  - Rol 1998-1999 (alleen dat seizoen, verder niets gewijzigd): Jos Daanen secretaris, Louis Maessen penningmeester, Marco Bogers sponsor en
    marketing support (per 1-6-1999, in de notitie), Wim Snijders bestuursadviseur, Frans Nijssen algemeen manager, Twan Hendrix (II)
    commercieel manager (tot 1-4-1999, in de notitie). Bij Bogers is de beheer-invoer van Dave alleen aangevuld, niet overschreven.
  - `stats.json` → `voorzitters["1998-1999"]`: Van Knippenberg (waarnemend voorzitter) en Geraeds. `CONTROLE.md`: 0 seizoenen zonder
    voorzitter; 1998-99 staat nu bij *Meerdere voorzitters in één seizoen* (wissel 25-3-1999, klopt). Check 0 FOUT, tests groen.
- **1906-07 eerste competitie en eerste kampioenschap (besluit Dave 19-12-2026):** in `oprichting.json` (samenvatting, verhaal
  "Eerste wedstrijden en competitie", tijdlijn) staat niet meer 1905-06 maar 1906-07: afdeling 2e klasse van de Noord-Brabantsche
  Voetbalbond, eerste competitiewedstrijd VVV – Sparta (Eindhoven) 6-1-1907 (Venloosche Courant 1907-01-13), afdelingskampioen
  (Venloosche Courant 1907-03-27; beide als bron toegevoegd). De tijdlijnregel "1905-1906: eerste competitie … kampioen" is vervangen
  door de eerste competitiewedstrijd; het kampioenschap 1906-07 komt alleen nog uit de stand. Notitie: latere terugblikken (1943, 1953,
  jubileumboek 1978) noemen 1905-06; volgens de kranten van 1907 was het 1906-07.
- **Besluiten Dave 19-12-2026 (be945a0; herbouw door C in 4eb1687: check 0 FOUT, tests groen):**
  - VVV – SVV 3-5-1983 (extra competitie): `pen` [4, 4], alleen voor dit duel. **Correctie Dave 19-12-2026 (aa5e2a7):**
    de strafschoppen na elk duel van de extra competitie 1983 waren voor extra doelpunten, zonder invloed op de uitslag;
    VVV won van SVV met 4-2. Notities bij SVV en Cambuur – VVV 29-1-1983 en `extra_competitie` aangepast.
  - Nico van Knippenberg: rol waarnemend voorzitter 1998-99 verwijderd (geen bron, besluit Dave 19-12-2026; cc01d98), ook uit de
    notitie, met de bron die alleen die rol droeg (Wikipedia, voorzitterslijst 1998–1999). Seizoen 1998-99 heeft nu geen voorzitter.
  - **Raad van commissarissen 2026-27 (correctie Dave 19-12-2026, 1f3846e):** "Finance bij raad van bestuur" is ingetrokken.
    Volgens de clubsite (december 2026; één bron, besluit Dave) is Nico van Knippenberg voorzitter van de raad van
    commissarissen (rol Z, 2026-27) en zijn Jeroen Oehlen, Jos Rutten, Jan Peters en Niki Benders lid (rol B, 2026-27).
    Oehlen kreeg rollen (voorzitter RvC 2023-24 t/m 2025-26, lid 2026-27); de zin over Van Knippenberg als voorzitter staat
    weer in zijn notitie. Nieuwe ID's: `jan-peters` en `niki-benders`. Jos Rutten is dezelfde als de oud-speler
    `jos-rutten` (bevestigd door Dave 19-12-2026): de clubmensregel hangt nu aan dat ID, één profiel. Het eerder
    aangemaakte `jos-rutten-ii` blijft ongebruikt in `personen_ids.tsv` (ID's worden nooit gewijzigd of hergebruikt).
    Zijn officiële duels lopen volgens de opstellingen van 1981-82 tot en met 1992-93 (laatste duel 26-8-1992), niet t/m 1993-94.
- **Ronde 1 en 2 van 19-12-2026 (87aaeb2, b9067eb; herbouw door C in e47223a: check 0 FOUT, tests groen):**
  - Naam van Dave uit de bronvermeldingen: periodetitels 1982-1983 (tweede bron nu nl.wikipedia – Eerste divisie 1982/83
    (nacompetitie), die bevestigt dat VVV een van de vier periodekampioenen was), `wedstrijd_bronnen.json` (Helmond Sport
    1-3-2024 "volgens de beelden", FC Volendam 24-9-2008, PSV 31-3-1957), `sportclub_venlo54.json`, `clubnamen.json`
    (seizoensgids 1977-78) en `own_squads.txt` (`#src` 1977-1978).
  - Amateurblok in `build_data.py` (verzoeken B): toeschouwers `a` gaan mee; bij standen is `src` de `bron.naam` als die
    bron niet voetbalarchieven.nl is, met `tables[s].notitie` en `tables[s].link` (uit `bron.url` of `bron.delpher`). De
    Delpher-link per wedstrijdbron ging al via `bronnenlijst[].link`.
  - Zilveren Bal 1954: trainer `tr` uit de brondata (Arend Koolen bij de vier duels, besluit Dave 10-12-2026; melding B).
- **"-- Luizinho" en "-- Marilia" opgeschoond (opdracht Dave 18-12-2026).** Op de oude historiesite betekent "-- " "voornaam
  onbekend"; de jarigenlijst toonde het rechtstreeks (Luizinho is op 21-12 jarig). Het waren de enige twee namen met "-- " (ook
  gezocht in staf, scheidsrechters, tegenstanders, beeldbank). Persoons-ID's `luizinho` en `marilia` en de gescrapete bronbestanden
  (`hist_all.txt`, `players_bd.txt`, `personen_ids.tsv`, `match_fix.json`) blijven ongewijzigd; de weergavenaam loopt via
  `personen_extra.json` (veld `naam`, zoals bij Jos Theuws), dus overal gelijk in data, stats, week en media.
  - **Luizinho** = Luiz Fernando Pontes Ribeiro, geboren 21-12-1982 in Rio de Janeiro, Braziliaans middenvelder (Transfermarkt,
    Wikipedia nl; naam en datum ook worldfootball.net). De Engelse Wikipedia zegt nu 21-12-1977 en geeft een verkeerde loopbaan
    (in de notitie). 34 officiële duels, 5 doelpunten (2005-06: 22 competitie + 3 beker, 4 goals; 2006-07: 8 + 1, 1 goal): klopt met
    clubarchief, worldfootball.net en Wikipedia; de vijf doelpunten en zijn wissels ook in de Transfermarkt-verslagen. Kleine
    wisselminuten wijken af (21-8-2006 TM 46, site 45; 1-9-2006 TM 8, site 7), niet aangepast.
  - **Marilia** = Reginaldo de Santana, geboren 22-07-1975 in Umuarama, Braziliaans verdediger (Transfermarkt, Wikipedia nl/en,
    BDFutbol; 11v11 zegt São Paulo). Positie **V** in `pos_fix.txt`; spelers zonder positie 34 → 33. 7 duels, 1 doelpunt (RBC 6-10-2006,
    77'): alle zeven duels met wissels gelijk bij Transfermarkt.
  - **MVV – VVV 18-8-2006:** Transfermarkt en de oude historiesite: Fleuren in de basis, Marilia in de 77e voor Fleuren; Wikipedia draait
    het om. De site volgt de twee bronnen; beoordeling in `wedstrijd_bronnen.json`. Bronnen die afwijken 50 → 49.
  - Geboorteplaats, volledige naam en land (`gp`, `fn`, `l`) erbij; geen nieuw veld, DATAMODEL ongewijzigd.
  - Bouw groen (`check.py` 0 fouten), `scripts/tests.sh` alles ok; `grep -- '"-- ' site/*.json` geeft niets meer.
  - **E:** bijschriften van portretten b2430 en b2436 in `catalogus.json` aangepast ("-- Luizinho/Marilia · Foto: VVV-Venlo" →
    zonder "-- "); koppelingen wezen al naar de juiste persoon.
- **VVV – PSV 1-5, 31-3-1957** (18-12-2026, tip Dave: psvstats.nl). Volgorde gecorrigeerd (de data had Buenen 0-4 en Fransen 0-5 vóór de 1-5 van Sleven; werkelijk: Dillen 1, 5, 34 – Sleven 59 – Fransen 70 – Buenen 75), minuten erbij, rust 0-3, toeschouwers 11.000 → 12.000 (zes kranten). Bronnen: AD, Nieuwsblad van het Zuiden, DvNL, Eindhovensch Dagblad, De Nieuwe Limburger, Limburgsch Dagblad (Delpher) en psvstats.nl. DvNL noemt de 1-3 via Van Tuijl; de rest geeft hem aan Sleven.
- **Clublogo's van Dave (18-12-2026, terrein E, rechtstreeks aangeleverd in chat A):** Haarlem (`logos/haarlem.png`), Tiglieja
  (`logos/tiglieja.png`, witte achtergrond transparant gemaakt) en Patro Eisden (`logos/patro-eisden.png`), elk zonder periode in
  `pipeline/clublogos.json`. Later ook **BVV** (`logos/bvv.png`): standaard voor BVV, en bij FC Den Bosch voor de seizoenen t/m 1964-65 (de profclub heette tot de fusie van 1965 BVV). Profclubs zonder logo 83 → 80. Daarna **SV Blerick** (`logos/sv-blerick.png`, ook bij de namen SVB en Blerick 1948) en **Veritas** (`logos/veritas.png`, ook VV Veritas). Ook **RKVB** (`logos/rkvb.png`, ook bij Baexem 1986) en **Panningen** (`logos/panningen.png`). Ook **Sparta '18** (Sevenum, `logos/sparta-18.png`, ook bij "Sparta (Sevenum)" 1985) en **Blauw Geel '38** (`logos/blauw-geel-38.png`); "Sparta" 1995, "Sparta (4e kl. am.)" en "Blauw Geel (2e kl. am.)" niet gekoppeld (club onzeker). Ook **1. FC Monheim** (`logos/monheim.png`, buiten het schild transparant via de omhullende, het witte vlak in het schild blijft). Ook **JVC Cuijk** (`logos/jvc-cuijk.png`, was al transparant). Ook **Real Sociedad** (`logos/real-sociedad.png`). Ook **IVO** (Velden, `logos/ivo-velden.png`), **SV VELO** (`logos/sv-velo.png`) en **PAOK Saloniki** (`logos/paok.png`). Ook **HBSV** (`logos/hbsv.png`), **Wilhelmina '08** (`logos/wilhelmina-08.png`, ook "Wilhelmina'08"; de 38 duels tegen "Wilhelmina" zonder toevoeging niet, dat is een andere club) en **RK DEV** (Arcen, `logos/rk-dev-arcen.png`). Ook **SC Irene** (`logos/sc-irene.png`) en **RKVV Haelen** (`logos/rkvv-haelen.png`, ook "Haelen"). Ook **BV Veendam** (`logos/bv-veendam.png`) bij SC Veendam als standaardlogo voor alle seizoenen (besluit Dave 18-12-2026: club failliet, dit logo mag overal). Bij alle aangeleverde logo's is de witte achtergrond rondom verwijderd. Controle van alle logo's in `site/logos/` (18-12, verzoek Dave): witte achtergrond verwijderd bij achilles-29, ado-den-haag-1905-1971, -1992-1994, -1994-2004, mvv-maastricht-2006-2008 en team-vvcs (Achilles '29 daarna op verzoek van Dave in een witte cirkel gezet, leesbaar op donker); rksv-nuenen (rechthoekig logo met eigen groene rand) en de wit gevulde schilden/cirkels in de SVG's zijn deel van het logo en bleven. **Alias `FC Oss` → `TOP Oss`** (`club_aliassen.json`): de oefenduels van 2009, 2015 en 2017 stonden onder FC Oss en kregen daardoor geen logo. **E:** graag nagaan of Haarlem en Tiglieja andere logo's per periode hadden, en of dit BVV-logo ook vóór 1965 zo was.
- **Intertoto 1978: opstellingen van de laatste vier duels (opdracht Dave 18-12-2026, aanleiding Ger van Rosmalen 399 vs
  404 op de clubsite).** Ger van Rosmalen speelde alle zes Intertoto-duels; zijn totaal is nu **403** (de clubsite zegt 404;
  het laatste verschil zit niet in deze duels). Bronnen: Wikipedia "FC VVV in het seizoen 1977/78" (opstellingen van alle
  zes duels, noemt zelf geen bron) en de Népsport van 29-5-1978 (knipsel op tempofradi.hu, met beide opstellingen).
  - **28-5 Ferencváros/Vasas – VVV 2-1:** opstelling, wissel Bothmer voor De Jonge (78'), doelpunten, scheidsrechter Kuti en
    2.500 toeschouwers in de Népsport en op Wikipedia, gelijk: **twee bronnen**. Stadion Üllői út.
  - **6-5 VVV – Ferencváros/Vasas 4-3:** volledige elf alleen op Wikipedia (één bron, in de notitie). Dat Van Rosmalen (eigen
    doelpunt), Sobczak, Hilkes, Henk Janssen, Jovanovic en Van der Weide speelden, staat ook in Limburgsch Dagblad, Het
    Parool, De Volkskrant en de Leeuwarder Courant (8-5-1978). Doelpuntminuten Janssen 49 → 50, Van der Weide 66 → 65,
    Magyar 74 → 73 (Het Vrije Volk, Het Parool, Wikipedia tegen alleen het Limburgsch Dagblad; regel 15-12-2026).
  - **16-5 Olympique Lyon – VVV 1-0** en **20-5 Foggia – VVV 3-0:** opstelling alleen op Wikipedia (één bron, in de notitie);
    de kranten noemen geen VVV-spelers. Wissels 16-5 zonder minuut. 20-5: Wikipedia geeft andere doelpuntenmakers (Bordon 25'
    en 81', Genzano 89'), 7.000 toeschouwers en scheidsrechter Affatato; de site houdt Transfermarkt aan (open punt in CONTROLE).
    Invaller "Hol" (20-5) gekoppeld aan de bestaande `t-hol` (T. Hol, selectie 1976-77; Wikipedia: Twan Hol, 5-12-1958, één bron).
  - 13-5 en 23-5: Wikipedia geeft dezelfde opstelling als het Limburgsch Dagblad (nu twee bronnen).
  - Stadions Gerland (16-5), Pino Zaccheria (20-5) en Üllői út (28-5) in `stadions.json`; profduels zonder stadion 45 → 42.
  - Officiële duels zonder opstelling 5 → 1 (RCH 23-6-1968); debuten `zeker: false` 16 → 8.
- **RCH – VVV 23-6-1968 en positie T. Hol (opdracht Dave 18-12-2026).** Opstelling 23-6 uit Wikipedia "FC VVV in het seizoen
  1967/68" (één bron, in de notitie); acht basisspelers en invaller Verbong (na rust voor Vercoulen) staan ook in De nieuwe
  Limburger en De Tijd (24-6-1968). Doelpuntminuten 30 → 29 (De Goede), 32 → 42 en 87 → 86 (Derix): De nieuwe Limburger en
  Wikipedia (AD ook "drie minuten voor rust") tegen Transfermarkt. Officiële duels zonder opstelling 1 → 0, debuten
  `zeker: false` 8 → 0. Aanvulling: Haarlem's Dagblad 22-6-1968 (Noord-Hollands Archief, nha.courant.nu) geeft dezelfde elf als
  aangekondigde opstelling, dus 23-6 rust nu op twee bronnen. **26-6-1968, doelpuntminuten (besluit Dave 18-12-2026, meerderheid
  telt):** 8, 14 en 48 blijven (Limburgsch Dagblad, De Volkskrant, Transfermarkt tegen Haarlem's Dagblad en Wikipedia); 55 → 53
  en 57 → 64 (Haarlem's Dagblad, Wikipedia); 85 → 79 (Haarlem's Dagblad; Wikipedia 78). T. Hol: positie V (`pos_fix.txt`; selectielijst Wikipedia 1977/78 en invaller voor verdediger Bours);
  `build_data.py` past `pos_fix.txt` nu ook toe op spelers die pas later in de bouw geregistreerd worden. Spelers zonder
  positie 35 → 34.
  - Geprobeerd zonder resultaat voor de opstellingen: Delpher (Limburgsch Dagblad, Het Parool, De Volkskrant, Leeuwarder
    Courant, NRC, Trouw, De Telegraaf, Nieuwsblad van het Noorden, 8–30 mei), it.wikipedia (Foggia), olweb/ol.fr, clubarchief
    (alleen uitslagen). Delpher gaf deze middag een tijd lang HTTP 429 (Retry-After 30 min).
- **Extra competitie eerste divisie 1983: SC Cambuur – VVV 2-0 (29-1) en VVV – SVV 4-2 (3-5)** (18-12-2026, opdracht Dave). Beide blijven
  `c: "V"` (`telt_mee: false`); geen bron noemt ze officieel. Bronnen via Delpher in `wedstrijd_bronnen.json`.
  - **Cambuur – VVV:** opstelling uit de Leeuwarder Courant 31-1 (enige bron, `src_lu` → `lu_k: "krant"`, in de notitie): Vooys; Bours, Strik,
    Verlijsdonk, Rutten (Nunumete); Bothmer, **Ger van Rosmalen**, Versleeuwen; Taihuttu, Verbeek, Henk Janssen (Goulding). Wisselminuten onbekend.
    "Glenn Golding" = `glenn-goulding`, "Isaac Nunumete" = `izac-nunumete`, "Gerry van Rosmalen" = `ger-van-rosmalen`; geen nieuwe personen.
    Ressel en Mostert geschorst, Nijssen, Coort en Riether geblesseerd. Scheidsrechter **Hobe** (persbureau: Volkskrant, Trouw, NRC, Waarheid),
    trainer Vergoossen. **Strafschoppenserie 2-4 voor VVV** (LC, NvhN, persbureau) als `pen` [4, 2] + nemers in `strafschoppen.json`
    (alleen LC; volgorde onbekend). **2-0 van Groote: 60 → 75** (persbureau in vier kranten; uit het LC-verslag volgt de 60e, beoordeeld via de regel).
    Toeschouwers blijven 3.000 (LC, NvhN); het persbureau noemt 2.500, volgens het AD de betalende: handmatig beoordeeld.
  - **VVV – SVV:** gepland za. 26-3-1983 19.30 uur (AD, Parool 19-3, LD 26-3), **afgelast** (LD en Telegraaf 28-3), gespeeld di. 3-5-1983 (AD "gisteravond",
    LC "dinsdagavond"; Parool 2-5 noemt het "woensdag 3 mei"). Doelpunten in volgorde bevestigd door AD, LD, Het Vrije Volk en Trouw; minuut alleen
    Verlijsdonk 87' (LD, "drie minuten voor tijd", in de notitie). Strafschoppen 4-4 (AD, LC, HVV, NvhN); SVV-nemers uit HVV in de notitie, VVV-nemers
    nergens gevonden. **Opstelling niet gevonden** (geen verslag met opstelling in Delpher; Noord-Limburgs Dagblad zit er niet in). HVV: 600
    toeschouwers (site 500, beoordeeld). Het ene verschil uit de broncontrole was de Sloef-datum (gepland 26 maart): geen echt verschil, beoordeeld.
  - **Twee duels klopt:** VVV staat twee keer in het programma, alle krantenprogramma's en uitslagen van jan.–mei 1983 noemen geen ander VVV-duel.
    `extra_competitie.json`: strafschoppen bij Cambuur – VVV, "afgelast" bij VVV – SVV, Wageningen – Vitesse 6-6 (AD 2-5 en HVV 4-5) in het programma,
    uitleg: na élk duel vijf strafschoppen (NvhN 31-1). Een volledige eindstand is niet gevonden (AD 16-5 noemt alleen Veendam 11 en Eindhoven 9).
  - Bouw groen (`check.py` 0 fouten, `scripts/tests.sh` alles ok). `stats.json`: alleen `overig` (oefenduels) en `eerste_wedstrijd` (Versleeuwen)
    veranderen; Ger van Rosmalen betaald blijft **403** (stand na het Intertoto-werk van vandaag; deze duels tellen niet mee).
- **VVV – SC Cambuur 4-3 en SC Cambuur – VVV 0-0, play-offs 2012 (besluit Dave 18-12-2026).** Winnend doelpunt Uchebo
  90 → 90+3 (beelden b1426/b2729, Venlonaren; FCUpdate, Wikipedia en soccerpunter geven 90+2, beoordeeld). Alle zeven
  doelpunten niet langer alleen clubarchief: NOS, Venlonaren, FCUpdate, VI en Wikipedia in `wedstrijd_bronnen.json`.
  Heenduel: Fleuren kwam in de 80e in voor Timisela, niet voor Leiwakabessy (Venlonaren, FCUpdate en worldfootball.net);
  `lu` via `match_fix.json`.
- **Takenlijst A, ronde 16-12-2026 (opdracht Dave).** Bouw: `check.py` 0 fouten (4 waarschuwingen; die over minuten na de
  speelduur is weg), `scripts/tests.sh` alles groen.
  - **Verlenging** (`verlenging: 30` in `match_fix.json`) bij de 10 bekerduels: Wageningen 1977, Heracles 1980, Roda JC en
    FC Groningen 1988, FC Den Bosch 1989, Rheden en Sparta 1992, NAC 1993 (Transfermarkt "n.v." + twee krantenverslagen
    via Delpher per duel, in `wedstrijd_bronnen.json`), Go Ahead Eagles 2012 en Groene Ster 2019 (Transfermarkt + Wikipedia).
  - **Stadions** (`stadions.json`): 65 tegenstanders met `thuisstadions`, 66 nieuwe stadions in het register; zonder stadion
    1401 → 130 officiële profduels. Bron per periode: de clubtabel in de Wikipedia-seizoensartikelen Eredivisie/Eerste divisie
    plus het stadion in het Transfermarkt-verslag per duel (bij 2003+ ook de VVV-seizoensartikelen); waar Transfermarkt een
    latere naam van hetzelfde terrein noemt, telt dat als hetzelfde stadion. Verhuizingen met datum: ADO (28-7-2007),
    Heracles (10-9-1999), Roda JC (15-8-2000), FC Groningen (22-12-2005/13-1-2006), MVV (1961), Volendam (1975); bij de andere
    verhuizingen liggen de grenzen tussen de laatste en eerste bekende VVV-duels, met een `open`-notitie. Afwijkende
    speelplaatsen: bekerfinale ADO – VVV 17-6-1959 in het Zuiderpark (zes kranten; in de data staat VVV als thuisploeg),
    RCH 23-6-1968 (HVC-terrein Amersfoort) en 26-6-1968 (Vitesseterrein Arnhem), AZ 1-12-2019 (Den Haag), NEC 17-2-2021
    (Almelo), Jong PSV 21-4-2014 (Philips Stadion). Openings- en sluitdatums van stadions van tegenstanders staan in de
    `notitie`, niet in `geopend`/`gesloten`: die velden worden in `stats.json` VVV-tijdlijnmomenten (zie C hieronder).
    **De Koel:** Covebo vanaf 14-1-2019 (Wikipedia, VI), Seacon weer vanaf 1-7-2025 (aangekondigd juni 2025); 2005 nog zonder dag.
  - **Kaarten:** FC Twente – VVV 15-12-2007: de rode kaart (90e) was van Karim Soltani, niet van Sandro Calabro (Wikipedia en
    de kaartgegevens; Transfermarkt zet in de 90+1e een kaart bij Soltani); `lu` via `match_fix.json`. Minuut aangevuld (twee
    kranten of meer): Spee 88' (1991-08-21), Rayer 74' (1992-08-22) en 20' (1992-10-17), Koenen 39' (1995-08-19), Vito van
    Crooij 12' geel en 60' tweede geel (2014-11-09). MVV 2024 (Janssen), Veendam 2006 en Almere 2008 (Fleuren) waren al
    opgelost. Speelminuten onbekend: 522 → 514 duels; rode kaart zonder minuut 29 → 23.
  - **Wisselcodes:** Maksimenko `I82` (2015-04-10), El Azrak `U81` (2022-02-04), Polman `U21`/Smits `I21` (1994-06-02,
    codes waren verwisseld). **Doelpunten:** 3-0 van Ogechukwu Wilson Ajah (1993-02-27, naam stond omgedraaid), Ammi
    23' en 55' voor VVV (Gemert 2002, hingen aan de tegenstander), 2-1 van Emenike (Roda JC 2010; "Alex Nkume").
  - **Roda Sport – VVV:** 29-1-1956 klopt: voorbeschouwing De Zuid-Limburger 27-1 en verslagen 30-1 (Zuid-Limburger,
    Dagblad voor Noord-Limburg, De Tijd). Delpher dateert het LD-verslag ten onrechte op 26-1. Foto `b1631` blijft goed.
  - **Personen op de VI-posters:** "Alex Nkume" = `alexander-emenike` (zelfde geboortedatum, Wikipedia-naam); "Joop Hendriks"
    (1970-71) = `joop-hendricks`. Gilkes, Berkers, Van den Beek, Lenskens en de clubmensen Van Veggel, Ger Janssen en Mon
    Heger hebben geen officieel duel in de bronnen: geen persoon in `data.json`. Petteri Korkala (Finse doelman, geb. 19-12-1966
    Tampere, Alemannia Aachen 1988-89; statscrew) staat alleen in de selectielijst van voetbal.com, zonder officieel duel: niet opgenomen.
  - **Voorzitters** (`club.txt`, Delpher): Hovers tot 1-8-1978 en weer vanaf juni 1979; Gerits alleen aug. 1978 – jan. 1979
    (was 1978-83); Sprengers t/m 1989-90 (1977-80 eraf); Vlaminckx vanaf 1-7-1990 (was secretaris; 1987-90 eraf). Vier
    bestuursmomenten in `tijdlijn.json`. Meerdere voorzitters in één seizoen: 15 → 7.
- **Jo van Daalen, oud-voorzitter** (16-12-2026, opdracht Dave). Onderzoek in archieven en Delpher; `pipeline/club.txt`
  bijgewerkt: volledige naam Johannes Wilhelmus Albertus van Daalen, geboren **15-12-1895 te Rhenen** (geboorteakte Rhenen,
  gezinskaart Rotterdam, comportementboeken Kweekschool voor de Zeevaart; overlijdensadvertentie 'bijna 84 jaar'),
  overleden 06-12-1979 in het ziekenhuis van Venlo (Limburgsch Dagblad 1979-12-07; enige bron voor de plaats).
  Voorzitterseizoenen nu 1936-1937 t/m 1958-1959 en 1964-1965, 1965-1966 (was alleen 1955-59 en 1964-66). Schorsingen
  1937-38 en 30-11-1953 t/m okt. 1954 (D. Barendsen nam waar) staan in de notitie; de seizoenen tellen mee omdat hij in
  die seizoenen voorzitter was. Acht bestuursgebeurtenissen (1936–1966) in `pipeline/tijdlijn.json`, elk met twee
  bronnen. Levensloop voor het profiel in het nieuwe bestand `pipeline/personen_tijdlijn.json` (nog niet in de bouw,
  zie C hieronder). Bouw: `check.py` 0 fouten, `node test.js` zonder fouten; in `data.json` verandert alleen dit clubmens.
  *Open:* D. Barendsen (waarnemend voorzitter 1953-54) en Delsing (voorzitter tot 1936) staan nog niet in `club.txt`.
- **Blok VVV – RKC (8-12) en Almere City – VVV (11-12-2026)** (15-12-2026, opdracht Dave). Bronnen naast elkaar:
  Transfermarkt, voetbal.com, ESPN, Wikipedia (live pagina via Chrome) en het clubverslag op vvv-venlo.nl.
  - **Almere City – VVV 6-2 (2-1)**: stond er al via de wachtrij (w0012/w0013, ESPN + clubverslag). Nu ook langs de gewone
    route ingevoerd (`build.py`, `tm.txt`, `wf.txt`, `lu_vb.txt`, stand na 19 duels in `standings_vb.txt`, VVV 4e), zodat
    het duel de velden krijgt die de wachtrij openliet: **scheidsrechter Marc Nagtegaal** (Transfermarkt, voetbal.com,
    Wikipedia), **trainer Marinus Dijkhuizen** (Transfermarkt, voetbal.com), toeschouwers 3.281 nu door vier bronnen
    bevestigd. **Geen kaarten** (Transfermarkt, ESPN en Wikipedia hebben er geen); in `match_fix.json` een notitie, ook over de
    schorsing van Clancy (clubverslag + Wikipedia). Opstelling, wissels (59' en 81') en doelpuntenmakers in alle vijf bronnen
    gelijk. "Gino Schmidt" (Transfermarkt, clubsite) is Leon Gino Schmidt: `leon-schmidt` klopt. Bronnen per duel in
    `wedstrijd_bronnen.json`. Selectie 2026-27 compleet (alle spelers uit de officiële duels staan erin, geen nieuwe).
  - **VVV – RKC 0-3**: ESPN en het clubverslag als vierde en vijfde bron toegevoegd; alles gelijk, op één wissel na (clubverslag
    De Blok–Hendrikx 74', de andere drie 75'; beoordeeld). Wikipedia heeft de toeschouwers (4.305) en de doelman van RKC
    inmiddels rechtgezet; alleen de RKC-wissels 71'/87' wijken daar nog af (beoordeeld).
  - Bouw: `check.py` 0 fouten, `node test.js` zonder fouten, `week.json` → `achterstand` 0. CONTROLE: zonder scheidsrechter
    80 → 79, zonder trainer 2 → 1, afwijkende bronnen 55 → 59 (de vier Almere-bronnen hieronder bij *Openstaand*).
- **Samenvattingen officieel kanaal `@TheOfficialVVVVenlo` gekoppeld** (16-12-2026, opdracht Dave: "je mag alles koppelen"): 56 video's
  `b2678`–`b2733` bij duels uit 2017-18 t/m 2022-23 (en 2023-09-09) die nog geen enkele video hadden; alle insluitbaar
  (`playableInEmbed`). Duel bepaald op tegenstander, thuis/uit en uploaddatum (alle uploads 0–3 dagen na het duel, behalve
  Telstar – VVV 9-9-2023, `b2697`, 11 dagen: enige Telstar-uitduel in die periode zonder video, dus waarschijnlijk juist).
  Overgeslagen: video's bij duels die al een ESPN- of KKD-samenvatting hebben (besluit 15-12-2026). Wel toegevoegd bij duels met alleen een Beeld en Geluid-link (`b2728`–`b2733`, o.a. de twee van `@EredivisieArchiefVVVVenlo`: VVV – Feyenoord 22-1-2012 en VVV – Cambuur 13-5-2012); `b2730` (VVV – PSV 2012) staat insluiten niet toe → `insluitbaar: false`. Bewust niet gekoppeld
  omdat die duels al een video hebben: o.a. VVV – Jong FC Utrecht 2-9-2022, ADO – VVV 27-10-2023. Nagelopen: de kanaalzoekopdracht "samenvatting" (61 resultaten) en de eerste ± 30 van "highlights"; de
  "highlights"-video's uit 2023-24 hebben vrijwel allemaal al een KKD-samenvatting. Nog niet nagelopen: andere zoektermen (recap, wedstrijd, beker), de kanaaltab Video's en andere kanalen (*Openstaand*).
- **Strafschop Reynierse 2-6-1985** (17-12-2026, vraag Dave): `b3215`, YouTube `VY6hHdJEBt0` (kanaal venlonaren, geüpload 1-9-2007, titel "Remy Reynierse scoort voor VVV"), gekoppeld aan FC VVV – Eindhoven 2-6-1985, seizoen 1984-1985 en Remy Reynierse; staat ook in het verhaal `promotie-1985` (`[[b:b3215]]`). Gevonden als ingesloten video bij Wat Rob Zegt. Video zelf niet kunnen afspelen (YouTube vroeg om inloggen): bijschrift volgt titel en beschrijving, duur nog onbekend (*Openstaand*: Dave kijkt of de beelden kloppen).
- **Seizoensbeelden** (18-12-2026, besluit Dave: koppelen aan het seizoen, niet aan een wedstrijd): 54 video's (`b3216`–`b3269`), alleen met seizoenskoppeling. Documentaires (kampioen 2009, promotie 2007, 50 jaar De Koel → seizoen 2022-23, het jubileumseizoen, op aanwijzing van Dave), huldigingen en kampioensfeesten 1993/2009/2017, promotie 1985/2007, seizoensoverzichten en Club TV (2012-13, 2015-16, 2018-19), jaaroverzichten (gekoppeld aan beide seizoenen van dat kalenderjaar), alle goals per seizoen, 100 en 120 jaar VVV en de bekerwinst 1959. Niet gekoppeld: DOCU 'D'n Twellefde Man' (geen seizoen), dubbele uploads van de documentaires (venlonaren1903) en de 8-delige kampioensreeks 2009 van LuisEnriqueNo2 (zelfde materiaal), jeugdteams.
- **SV Straelen** (17-12-2026, vraag Dave): `b3214` oefenduel 15-01-2019 (video noemt SV Straelen – VVV, data heeft VVV thuis: controleren). Niet gekoppeld: penalty Jason Oost VVV – SV Straelen (`tfQ78s4LRcc`, geüpload 11-09-2007); er staat geen duel tegen Straelen in 2006–2007 in de data.
- **Jaren 90 en begin 2000** (17-12-2026, vraag Dave): per duel zonder video uit 1990–2005 (564 duels) op YouTube gezocht; 27 video's gekoppeld (`b3187`–`b3213`), vooral kleine kanalen (Ruppert Cambuur, FC Dordrecht, Gert-Jan Lagas, psvglory, SFCANK1981, ADOfans), plus de volledige kampioenswedstrijd VVV – ADO 0-3 (23-05-2003, Omroep West). Koppeling alleen bij een datum, seizoen of uitslag in titel/beschrijving die bij precies één duel past. Uit deze periode is weinig op YouTube te vinden.
- **Oude beelden jaren 60–90 en Eredivisie Archief** (17-12-2026, vraag Dave): 63 video's (`b3124`–`b3186`; `b3186` DS'79 – VVV 18-11-1979, het enige duel in 1979). Wedstrijdbeelden van archiefkanalen (PSV in Beeld, rodatvnl, inthewinningmood, Rob Zegeling, MediaArchiefCambuur, Fanzine De Rat, galgenwaard1, AZ Video Archief e.a.) bij duels zonder video; uit kanaal VriendenLoterij Eredivisie Archief 7 volledige wedstrijden, 17 losse doelpunten en samenvattingen (o.a. Volewijckers – VVV 1962, VVV – MVV 1-7 1993). Niet gekoppeld (datum onduidelijk): Roda – VVV 1986-87 (Incognitum), Cambuur – VVV derde nacompetitieduel 1982-83, Helmond – VVV 1998 (2-1), VVV – Haarlem 24-03-1997 (geen duel op die datum), Haarlem – VVV 0-4, Kor's archief Twente – VVV, Sparta – VVV (Duplan).
- **VVV – Ajax in de sneeuw** (16-12-2026, vraag Dave): `b3102` (3-0, 15-02-1987, kanaal venlonaren1903), `b3103` (korte sneeuwbeelden, kanaal venlonaren, vrijwel zeker hetzelfde duel), `b3104` (3-1, 13-12-1987). Daarna het hele kanaal venlonaren1903 doorgelopen: 18 wedstrijdvideo's 1981–1991 gekoppeld (`b3105`–`b3122`). Fortuna – VVV 1-1 '1986-87' (`RSRP6kNHemA`) is Fortuna – VVV 31-10-1987 (omhaal Lammers, enige 1-1 in Sittard met goal Lammers) → `b3123`. Niet gekoppeld: goals Fortuna – VVV 2004 (datum onduidelijk) en clips bij duels die al een video hebben.
- **Interviews gekoppeld** (16-12-2026, besluit Dave: interviews ook bij duels die al beelden hebben): 122 video's (`b2980`–`b3101`, tag `interview`). 42 "Reacties na afloop"/interviews van het VVV-kanaal (2012–2014; `B4M0xEqTS-I` 'Cambuur L. 27-05-2012' op aanwijzing van Dave gekoppeld aan VVV – Cambuur 13-05-2012) en 79 ESPN NL-interviews (2009–2011, plus Ten Hag e.a. na VVV–Ajax 0-13). Namen in het bijschrift zoals in de videotitel; geen persoonskoppelingen gelegd.
- **YouTube-beelden andere kanalen 2005–2012 en 2017–2026** (16-12-2026, opdracht Dave): 160 video's gekoppeld (`b2820`–`b2979`), zelfde werkwijze als `b2734`–`b2819`. 2017–2022 vooral clubkanalen (Eredivisie-samenvattingen), KKD en KNVB (beker); 2005–2009 vooral supportersopnames (tag `supportersbeelden`), plus Ajax, Willem II, ESPN (2011, niet insluitbaar), RTV Drenthe en HaarlemTV. Interviews niet gekoppeld (o.a. ESPN-interviews na VVV–RKC 2009 en Roda–VVV 2010).
- **YouTube-beelden andere kanalen 2013–2017** (16-12-2026, opdracht Dave): 86 video's gekoppeld (`b2734`–`b2819`), één per duel zonder video. Bronnen: KKD/Jupiler League NL, clubkanalen (AFC Ajax, PSV, FC Twente, PEC Zwolle, FC Emmen, Almere City FC, FC Eindhoven, sc Heerenveen, Go Ahead Showtime), KNVB, Omroep Gelderland en supporterskanalen (o.a. Chefdoek). Supportersopnames: tag `supportersbeelden` en "Amateuropname van een supporter" in het bijschrift. Koppeling op tegenstander, thuis/uit en uploaddatum 0–10 dagen na het duel; interviews/reacties niet gekoppeld.
- **YouTube-beelden Almere City – VVV (11-12-2026)** (15-12-2026, in opdracht van Dave; terrein van E): `b2659` samenvatting
  ESPN NL (5:49, insluiten niet toegestaan → `insluitbaar: false`), gekoppeld aan wedstrijd `2026-12-11` en seizoen 2026-2027.
  **Besluit Dave (15-12-2026): bij een wedstrijd alleen de ESPN-samenvatting**, geen interviews en geen verslagen van regionale
  omroepen; de eerder toegevoegde records `b2660`–`b2663` (Omroep Flevoland, interviews KKD Interviews) zijn weer weggehaald
  (ID's niet hergebruiken). Het kanaal Keuken Kampioen Divisie plaatst sinds juni 2026 geen samenvattingen meer.
  `build_beelden.py` en `check.py` zonder fouten.
- **Insluitbaarheid ESPN-video's nagekeken** (15-12-2026, opdracht Dave): alle 90 ESPN-samenvattingen op YouTube opgevraagd
  (`playableInEmbed`). Alle 90 staan nog online bij ESPN NL; 89 hadden de juiste `insluitbaar`. Fout was alleen `b1725`
  (VVV – RKC, 8-12-2026): ESPN staat insluiten niet toe → nu `insluitbaar: false`, met duur en uploaddatum. Stand: 58 spelen
  op de site, 32 alleen als link. `b1363` (Helmond Sport – VVV 2024, clipro.tv) is altijd een link; die pagina werkt nog.
  ESPN kan dit per video later veranderen; een periodieke controle zou bij E of C passen.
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

- **Open punten nagezocht en ingevoerd op besluit van Dave (16-12-2026, tweede ronde):**
  - **Voorzitters** (`club.txt`): Van Daalen tot 28-9-1959, Tjen Tjauw Min 1959-60 t/m 1962-63 (was 1955–1959 commissaris amateurvoetbal),
    Van Stokkum vanaf 2-2-1963, Vlaminckx t/m 1994-95, Wintels 1995-96 t/m 1997-98, Van Knippenberg waarnemend 1998-99 (later verwijderd, zie *Af* 19-12-2026), Geraeds
    1999-2000 t/m 2002-03, Berden 2003-04 t/m 2017-18 (25-6-2003 tot 1-7-2018). Vanaf 2018 geldt de voorzitter van de raad van
    commissarissen als voorzitter: Gutterswijk-Luiten (1-7-2018 tot maart 2024), Oehlen (tot en met 2025-26), Van Knippenberg (2026-27,
    één bron: clubsite; datum van de wissel onbekend). Sprengers begint nu in 1981-82, Beusker houdt 1980-81 (alleen Wikipedia).
    Van Knippenberg heeft `rollen`; `build_controle.py` telt bij iemand met `rollen` alleen de seizoenen met soort `Z` als voorzitter.
  - **Rode kaarten** (`match_fix.json`): 12 minuten ingevuld, 23 → 11 zonder minuut. Twee kranten: Sibon 43' (1995), Rayer 62' (1995),
    Van Aerts 44' (1991, besluit Dave). Eén bron (`een_bron_velden: ["kaarten"]`): Braem 58', Van der Meer 51', Bakboord 33' (1997),
    Nederkoorn 70', Rayer 79' (1999, besluit Dave), Van Raalte 90', Leijsten 88', Derksen 55', De Regt 90'.
  - **Scoreverlopen met minuten** (`match_fix.json`, 23 duels 1954–1977): eerste doelpunt zonder minuut 31 → 4. Volgorde aangepast aan de
    kranten bij VVV–PSV 1957, VVV–Elinkwijk 1957, Fortuna '54–VVV 1957 en 1960, Volendam–VVV 1959; NOAD–VVV 1956: Teeuwen 2, Koopal 1
    (kranten en voetbalarchieven.nl). Minuten uit één krant hebben `een_bron_velden: ["doelpunten"]`; de bron per duel staat in `_ev_bron`.
  - **Stadions** (`stadions.json`): zonder stadion 130 → 45. Per duel vastgelegd (twee bronnen) in `wedstrijden`; voorstellen uit één bron
    als periode van één dag in `thuisstadions` (komt als `afgeleid`, "vermoedelijk"). 25 stadions erbij in het register. Vitesse: Nieuw-Monnikenhuize
    vanaf 1950, GelreDome vanaf 25-3-1998; Koning Willem II Stadion geopend 31-5-1995; naam Seacon Stadion bekendgemaakt in de week van 14–20-3-2005.
  - **Wissels en opstelling:** NBVB 10-10-1954: Smit `I46, U83`, Schreurs `I83` (Gazet van Limburg, één bron). VVV–RCH 26-6-1968: de aangekondigde
    elf als voorlopige opstelling, Don Burhenne (maker 3-2) als invaller zonder minuut (`een_bron_velden: ["opstelling"]`).
  - **Nieuw veld `een_bron_velden`** bij profduels (DATAMODEL bijgewerkt); zie "Klaar voor andere chat".

**Openstaand**
  - **Soort club: 106 bronnen nog niet nagekeken (2-1-2027).** 103 buitenlandse profclubs, ADO (= ADO Den Haag) en de beloftenelftallen
    Jong Genk en RSCA Futures hebben de bron "… nog niet nagekeken". De coördinator haalt de Wikipedia-artikelen in rustig tempo op;
    daarna per club de bron invullen of de soort herzien.
  - **Wacht op Dave: soort club (2-1-2027).**
    - Helmondia (33 duels, 1909-1954) en Kolping SDW: gingen in 1955 op in Helmondia '55, dat betaald voetbal speelde (1955-1967) en de
      oprichtingsdatum van Helmondia aanhield. Advies: prof (zelfde club onder nieuwe naam), maar de duels van 1909-1915 liggen vóór de
      oprichting van SC Helmondia (1916); eerst nagaan welke Helmondia dat was.
    - TOP (1939-40) en SV TOP (beker 2000-01): TOP Oss staat op de lijst; Wikipedia-artikel niet op te halen (limiet). Advies: TOP prof
      als het TOP uit Oss is; SV TOP nakijken (amateurtak?).
    - Stormvogels (Zilveren Bal 1953 in Rotterdam, oefenduel 1982): IJmuiden (prof 1954-1963) of een naamgenoot; niet vast te stellen.
    - Heerlen Sport en Heerlen Sport (oud): niet op de lijst; nagaan of een van beide een voorloper van een profclub is.
    - VVV-Venlo (uitshirt) (intern duel 2024) en Friesland (VDZ-toernooi 1949, club of selectie?): nog leeg.
    - 't Zesde en Wilhelmina (Maastricht) waren militaire verenigingen in de bondscompetitie; als club ingevuld (amateur).
    - Schrijfvarianten (niet samengevoegd): Tongeren en SK Tongeren; Borussia (Mönchengladbach) en Borussia Mönchengladbach; Meidericher SpV
      en MSV Duisburg, FC Bayer 05 Uerdingen en KFC Uerdingen 05 (oude namen); Swift en Swift '36; SV Herkenbosch en SV Herkenbosch '39;
      Dongen en VV Dongen; Veritas en VV Veritas; HVV en HVV (Den Haag); Maurits en Staatsmijn Maurits; Quick (Sittard) en Sittard.
    - Nog 149 zonder soort, vooral clubs zonder land ("?", 65), kleine Duitse (56) en Belgische clubs (15).
  - **Krantenonderzoek 1960-61, lijst a-e: afgehandeld (besluit Dave 1-1-2027, "je mag de krant volgen dat is bron die we hebben"),
    zie *Af*.** Nog open: 75 kleine minuutverschillen (1-3 minuten) met TM in CONTROLE.md, op besluit niet nu.
  - **Uitzetten: `docs/prompts/laatste_doelpunten.md` (26-12-2026).** 80 duels in 2 rondes; het antwoord voert rol A in.
  - **Wacht op Dave: Ajax – VVV 30-9-2007, de 4-1 (31').** Wikipedia (VVV-Venlo in het seizoen 2007/08) noemt een eigen doelpunt van
    Begois in de 32e minuut; wij, Transfermarkt en voetbal.com noemen Rommedahl. Verschil kwam boven na de verbetering in
    `wikipedia.py`; niets aangepast. Advies: Rommedahl laten staan (twee bronnen) en het verschil beoordelen, of eerst een verslag zoeken.
  - **Wacht op Dave: betwiste makers uit het minutenonderzoek deel 5 (22-12-2026); niets aangepast.**
    - Volendam – VVV 26-9-1965, 2-1: Derix (De Nieuwe Limburger, Limburgsch Dagblad, Algemeen Handelsblad, Het Parool) of Orval (Nieuwe
      Haarlemsche Courant, De Tijd, Het Vrije Volk; database); AD noemt Schenkel.
    - VVV – Zwolsche Boys 23-4-1967, 1-0: Nijholt (De Nieuwe Limburger, De Waarheid) of Verbong (De Volkskrant, AD, Het Parool; database).
      2-1: Henstra (De Nieuwe Limburger, De Waarheid) of Ras (De Volkskrant, AD, Het Parool; database).
    - ZFC – VVV 1-12-1968, 1-1: Burhenne (De Nieuwe Limburger, De Volkskrant, Het Vrije Volk; database) of Wijnands (Limburgsch Dagblad, AD,
      Trouw).
    - VVV – Heerenveen 16-3-1975, 1-1: Visser (De Telegraaf, Trouw, Het Vrije Volk, Tubantia; database) of Zmiric (Leeuwarder Courant,
      Nieuwsblad van het Noorden).
  - **Wacht op Dave: periodetitel 1982-83.** Het nummer (3e periode) en de datum (5-3-1983) rusten alleen op de Leeuwarder
    Courant van 7-3-1983; Wikipedia bevestigt alleen het periodekampioenschap. Een tweede krant zoeken in Delpher (was in de
    sessie van 19-12-2026 niet bereikbaar), of is dit genoeg?
  - **Persoonsnaam `remy-reynierse` (melding E, 19-12-2026):** de site schrijft "Reynierse", voetbalarchieven.nl,
    Transfermarkt en de VI-poster "Reijnierse" (120 keer). Nakijken; bij twijfel aan Dave voorleggen.
  - **Extra competitie 1983 (18-12-2026):** opstelling en VVV-strafschopnemers van VVV – SVV 3-5-1983 ontbreken (niet in Delpher; mogelijk in een
    knipsel van het Noord-Limburgs Dagblad 4-5-1983 of de Sloef van het volgende thuisduel). Tweede bron voor de opstelling van Cambuur – VVV
    29-1-1983 ontbreekt ook (alleen Leeuwarder Courant).
  - **Na de tweede ronde van 16-12-2026 nog open:**
    - Stadions: 45 profduels. Tegenstrijdig: FC Dordrecht 1967/1971 (Transfermarkt Reeweg-Oost, Wikipedia Krommedijk) en Velox 1963–65
      (Transfermarkt Galgenwaard/Koningsweg, geen krant). Alleen Transfermarkt of niets: zie de lijst van `check.py`.
    - Rode kaart zonder minuut (11): Bakboord 1996, Kemble 1997, Rayer 2000, Linssen 2000 en 2002, Hoekstra 2001, Grootaert 2001, Leemans 2003,
      Jans 2003, Opoku 2016 en Evers 25-10-2001 (Algemeen Dagblad tegenstrijdig: rood in de 58e, doelpunt in de 67e; Dave: open laten).
    - Eerste doelpunt zonder minuut (4): Zorgvliet (Tiglieja 1957), Koppers (Standaard 1962: 48' in twee kranten, maar het scoreverloop is niet
      compleet te maken en daarom niet ingevoerd), Derix (Sittardia 1964), Van Elst (AGOVV 27-5-1969).
    - Opstellingen RCH 23-6-1968 en Intertoto 1978: ingevoerd 18-12-2026 (zie *Af*). RCH 23-6-1968 heeft nu twee bronnen (Wikipedia +
      aankondiging Haarlem's Dagblad 22-6). Intertoto 6-5, 16-5 en 20-5 rusten op één bron (Wikipedia) voor de volledige elf; tweede bron gezocht (Dagblad voor Noord-Limburg, knipsels Dave,
      Népsport 8-5-1978 in Arcanum, Franse/Italiaanse kranten). Niet in Delpher (alle beschikbare kranten nagelopen).
    - **RCH – VVV 26-6-1968, opstelling (besluit Dave 18-12-2026: laten staan tot er echte bronnen zijn):** de site houdt de aangekondigde elf (De nieuwe Limburger) met Van Elst
      en Burhenne als invaller zonder minuut; Limburgsch Dagblad 27-6 noemt Burhenne "invaller". Wikipedia zet Burhenne in de basis
      (zonder Van Elst en Vercoulen); Haarlem's Dagblad 27-6 noemt Vercoulen als maker van de 3-2 (vijf andere kranten: Burhenne).
      Van Elst staat in geen verslag. Doelpuntminuten: opgelost, zie *Af*.
    - Wisselminuten AGOVV–VVV 16-11-1969: geen verslag. Geboortedatums van de 10 profspelers: niets gevonden (Anderheggen: 23 jaar in augustus 1965).
    - Voorzitters: begin van Sprengers/1980-81 (de opvolger van Oehlen: zie "voorzitter 2026-27" hierboven).
    - De voorzitterslijst en de kaartminuten van Derksen en De Regt uit de Nederlandse Wikipedia zijn overgenomen uit zoekresultaten (de pagina
      was niet te openen); nog op de pagina zelf nalopen.
  - **Uit de ronde van 16-12-2026:**
    - Stadions: 130 profduels zonder stadion, vooral bekerduels bij amateurclubs (één bron: Transfermarkt) en vroege seizoenen
      (Ajax 1954/55, Vitesse 1956/62, RBC 1955, Helmond 1958/66, Dordrecht 1967/71 (Transfermarkt: Reeweg-Oost), PEC 1966–70,
      Velox 1963–65, FC Vlaardingen (Wikipedia Floreslaan, Transfermarkt Marathonweg), Willem II 1995-08). Exacte verhuisdatums
      staan als `open` in `stadions.json`.
    - Rode kaart zonder minuut (23), o.a. Braem 1992-03-14 (geen minuut in de kranten), Sibon 1995-05-13 en Rayer 1995-09-08
      (alleen De Volkskrant: 43' en 62'), De Regt 2007-05-09 (alleen Wikipedia: 90'), Derksen 2006-04-21 (alleen Wikipedia: 55').
      **Beslissing Dave:** Van Aerts 1991-05-18: uitslagenblokken (Volkskrant, Telegraaf, Transfermarkt) 54', de verslagen
      (Parool/Leeuwarder Courant, Telegraaf) "pal voor rust", bij 1-0 (gelijkmaker 47'). Opoku 2016-01-22: twee keer geel, maar
      volgens Wikipedia vergat de scheidsrechter rood te geven (Transfermarkt: geel-rood 90+5); de data kunnen "twee gele, geen
      rood" niet uitdrukken.
    - Wisselcodes 1969-11-16 (`I/U`, AGOVV) en 1954-10-10 (`I46, U`, NBVB, alleen Wikipedia): geen wisselminuten in de kranten.
    - 32 eerste doelpunten zonder minuut (1954–1965, plus 1969 en 1977 zonder scoreverloop): per duel Delpher nodig.
    - 10 profspelers zonder geboortedatum (Burhenne, Kepser, Linssen, Blum, Anderheggen, Van Brakel, Peeters, John Janssen,
      Kleijntjes, Van den Wildenberg): webzoeken leverde niets; familieberichten in Delpher of het gemeentearchief nodig.
    - Voorzitters: begin van Sprengers (1980-81 naast Beusker), Van Daalen/Tjen Tjauw Min (1955-59), Geraeds/Wintels (1997-98)
      en Berden/Geraeds (2002-04); 14 seizoenen zonder voorzitter (2008-09, 2014-15 t/m nu).
  - **Almere City – VVV 11-12-2026, doelpuntminuten (beslissing Dave):** de wachtrij-invoer (w0012) nam de minuten van het
    clubverslag: Druijf 40', De Nijs 81', Jacobs 88'. Transfermarkt, ESPN en Wikipedia geven 38', 80', 87'; voetbal.com 38',
    80', 88'. Volgens de regel van 15-12-2026 (twee bronnen tegen → die volgen) wordt het 38', 80', 87', maar beheerinvoer wint
    en een datachat overschrijft die niet. Dave: aanpassen in het beheerscherm (doelpunten bij dit duel)? Staat in
    `overschreven.json` en als 4 open bronnen in CONTROLE. Klein punt: de wachtrij schrijft "Emanuel Poku" (ESPN, voetbal.com),
    Transfermarkt "Emmanuel Poku".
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
  - **Geen officiële duels meer zonder opstelling** (was 8, stand 18-12-2026): RCH 23-6-1968 en de Intertoto-duels van 1978
    hebben er nu een (Wikipedia; Intertoto 28-5 ook Népsport), zie *Af*.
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
- Voetbalarchieven.nl is nu een volwaardige bron (besluit 10-12-2026). Ook de gegevens van deze
  bron die nu niet gebruikt worden, mogen als bronvermelding in `bronnenlijst` worden opgenomen.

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
- **C – `beheer_laag.py:95` (26-12-2026, ter info):** `_broncontrole` telt de bronnen opnieuw, maar schrapt het clubarchief niet,
  en de beheerlaag draait in `build_data.py` ná het schrappen. Een bron die Dave in het beheerscherm bij een duel zet, telt dus
  niet mee om het clubarchief bij de doelpunten te laten vervallen. Wil C dat wel, dan kan `_broncontrole` daarna
  `dekking_doelpunten.dekking()` aanroepen (zelfde regel; de beheerbronnen hebben geen kenmerken `noemt_minuten`/`soort`, dus
  alleen makers). Niet dringend: het gaat om enkele duels.
- **D – vertaling van functienamen (26-12-2026):** rollen in `staff[].rollen[].rol` gaan door `$tv()`, maar alleen "voorzitter"
  staat in `site/assets/i18n/en.js` en `de.js`. Graag toevoegen:
  - nieuw: vicevoorzitter, technisch directeur, directeur voetbalzaken, commissaris betaald voetbal, tweede secretaris,
    commissaris, secretaris-penningmeester, algemeen directeur, bestuurslid marketing;
  - al in gebruik, nog zonder vertaling: secretaris, penningmeester, bestuurslid, lid raad van commissarissen, voorzitter raad van
    commissarissen, waarnemend voorzitter, juridische zaken, commerciële zaken, commercieel manager, algemeen manager,
    bestuursadviseur, sponsor en marketing support.
  - De nieuwe terreinnamen in `stadions.json` zijn Nederlands: "Sportpark in Wanssum", "Speelveld in Sittard", "Sportpark in Zeeland".
    Dat geldt ook voor de bestaande "Terrein van Kronenberg" en "Sportveld Bracht". Vertalen als ze op de site als tekst staan.
- **D – bronchips na het schrappen van het clubarchief (25-12-2026):** `broncontrole.uitslag` en `.doelpunten` tellen het clubarchief
  niet meer mee. Bij 842 duels (vooral oefenduels met alleen Wikipedia) toont de chip nu "1 bron", en de filter "Uitslag nog niet door
  twee bronnen bevestigd" vindt ze. Graag beslissen of oefenduels een eigen tekst krijgen. `app.js` en `logic.js` noemen nog
  "historiesite" in commentaar en in het opbouwen van het oude adres (regel 359); dat is aan D.
- **C – bronnen per persoonsgegeven tonen:** `pipeline/persoonsbronnen.json` (rol A, 24-12-2026) geeft per persoons-ID en per veld
  (`b`, `gp`, `dd`, `dp`, `fn`, `l`, bij clubmensen `seizoenen`) de bronnen buiten de oude site (`[{naam, link?}]`). Voorstel: een nieuw veld
  `pbronnen` (`{veld: [bronnaam]}`) bij `players` en `staff` in data.json, en in CONTROLE/SEIZOENSTATUS een telling "persoonsgegevens met
  minder dan twee bronnen". `ds` = "historiesite" zou dan kunnen vervallen waar een andere bron dezelfde datum geeft. DATAMODEL is van C.
- **B – twee duels uit de zomer van 1954 (antwoord ontbrekende_oefenduels_deel1, nrs 1 en 2):** VVV – Wilhelmina '08 7-1 (31-7-1954) en
  VVV – Borussia Mönchengladbach 1-6 (8-8-1954, om de West-Duitse bokaal) staan op Wikipedia (VVV-Venlo in het seizoen 1954/55) en zijn
  door de beheerder in kranten teruggevonden, met aangekondigde opstellingen en minuten. Ze vallen vóór het betaald voetbal en zijn dus
  door A niet ingevoerd. Het antwoord (met krantenlinks) staat in het aangeleverde bestand `ontbrekende_oefenduels_deel1.json` (nrs 1 en 2).
- **D – ter info:** in `pipeline/test_claude.js` r.208 heeft A de verwachting voor het KNVB-deel van 1954-55 van 28 naar 29 duels gezet
  (nieuw oefenduel VVV – PSV 25-5-1955). Graag controleren of dat zo bedoeld is.
- ~~**C – kenmerk "geschrapt":** SC Amersfoort – FC VVV 2-0 (17-10-1982) is een competitieduel waarvan de uitslag is geschrapt
  (faillissement SC Amersfoort, 15-12-1982); het staat nu als `c` "X" zonder label. Graag, net als bij gestaakte duels, een kenmerk
  `geschrapt: true` met `c_orig` "C" (bv. via een eigen lijst of `gestaakte_duels.json` uitgebreid), zodat de site "eerste divisie ·
  geschrapt" kan tonen. Sleutel: `1982-10-17|SC Amersfoort`.~~ (gedaan door C, 24-12-2026)
- ~~**C – automatische invoer mist oefenduels:** `wedstrijd_invoeren.py` verwerkt alleen duels uit `data.json → fixtures`, en dat
  programma komt van ESPN (`LIGA = ['ned.2', 'ned.1', 'ned.cup']`). Oefenduels staan daar niet in, dus ze worden nooit opgepakt; Wikipedia
  vult alleen bestaande duels aan. Voorbeeld: VVV – MVV Maastricht 2-0 (23-11-2026, achter gesloten deuren) staat op Wikipedia maar niet
  bij ons. Graag bekijken of oefenduels uit de Wikipedia-seizoenspagina (sectie "Tijdens het seizoen"/"Voorbereiding") plus het
  clubverslag als tweede bron automatisch kunnen worden voorgesteld.~~ (gedaan door C, 24-12-2026; zie C *Af*)
- ~~**C – tijdlijn: "Naam wordt weer VVV" op 10-8-1955:** `build_stats.py` (r.~495) slaat clubnamen "VVV" vanaf 1954 over (behalve 1985),
  dus de terugkeer naar VVV in 1955 verschijnt niet. Graag een regel "Naam wordt weer VVV" (soort naam) voor de naam VVV met `van`
  "1955-08", gedateerd 10-8-1955 (staat in de `datum_notitie`; `van` blijft "1955-08" omdat maar één bron de vergadering na afloop meldt),
  met de `datum_notitie` als subtekst. Bronnen: De Volkskrant 1955-08-08 en Limburgsch Dagblad 1955-08-11 (in `clubnamen.json`).~~ (gedaan door C, 23-12-2026)
- ~~**D – clubkleuren per deel (22-12-2026):** 1954-55 heeft nu deelperiodes: NBVB rood-blauw en KNVB blauw-wit. In `app.js` zoekt
  `kleurP` de eerste periode van een seizoen (voor 1954-55 is dat geel-zwart), en de legenda in het seizoensoverzicht toont elke periode
  met "rood", dus ook rood-blauw, als rood-wit. Graag rekening houden met `deel`. In `test_claude.js` r.104 heeft A de rood-wit-test
  beperkt tot periodes zonder `deel`.~~ (gedaan door D, 22-12-2026)
- ~~**D – clubkleuren (22-12-2026):** `clubkleuren` dekt nu alle seizoenen (geel-zwart voorlopig). In het kleurenblok op de VVV-pagina klopt de
  zin "Andere periodes nog niet vastgelegd." niet meer, en ook "geel-zwart of nog niet vastgelegd" in de legenda van het seizoensoverzicht
  niet. Blauw-wit volgt zodra die periode gevonden is.~~ (gedaan door D, 22-12-2026)
- **E – logo SV TOP:** nieuwe tegenstander in het betaald voetbal (bekerduels 21-9-2000 en 21-8-2001), amateurclub uit Oss; heeft
  nog geen logo. Niet het logo van TOP Oss gebruiken.
- **C – kaart Oulad M'Hand bij VVV-Venlo – Jong FC Utrecht 19-12-2026 (besluit Dave 20-12-2026):** ESPN geeft 6 gele kaarten,
  Wikipedia 5 (mist Oulad M'Hand 19'). Dave: kaart laten staan, De Stentor noemt deze kaart ook. A kan dit niet vastleggen: het duel
  staat alleen in de beheerlaag (`pipeline/beheer/beheer_data.json` → `nieuwe_wedstrijden["2026-12-19|Jong FC Utrecht"]`), en
  `build_data.py` weigert een sleutel in `wedstrijd_bronnen.json` zonder wedstrijd in de brondata ("geen wedstrijd voor …").
  Nodig van C: (1) bron "De Stentor (verslag VVV-Venlo – Jong FC Utrecht, december 2026)" bij die wedstrijd, zonder URL, notitie
  "De Stentor noemt de gele kaart van Oulad M'Hand (19'), die Wikipedia mist (besluit Dave 20-12-2026)"; (2) het verschil als beslist
  markeren zodat `overschreven.json` → `onbeslist` en de check-waarschuwing "twee-bronnenregel onbeslist (1)" verdwijnen. Let op:
  `gezag.besluit_cd` vergelijkt volledige kaartlijsten; De Stentor bevestigt alleen die ene kaart, dus geen volledige waarneming voor
  De Stentor verzinnen. Een beoordeling/besluit-markering per wedstrijd (of een waarneming die alleen de ontbrekende kaart telt) is
  een keuze voor C. Of `een_bron_velden: ["kaarten"]` blijft (de overige 5 kaarten hebben wel twee bronnen, die van Oulad M'Hand nu
  ook ESPN + De Stentor), ook.
- **E – logo's:** het VVV-logo voor 1982-83 t/m 1985-86 staat er (`b1486`, met periode). De andere periodes ontbreken nog; het bestaande logo
  `b0079` heeft nog geen periode.

## B – Data-amateur

**Af**
- **Joechem Goud gekoppeld aan speler `goudt` (2-1-2027, besluit Dave "ja koppel goudt maar"):** `persoon_koppeling: waarschijnlijk` in `oprichting.json`; weergavenaam Joechem Goudt (spelling van de krant van 1906 en de lijst van 27-4-1953), schrijfwijze "J. Goudt". Geen levensdata. Let op: `oprichting.json` noemt ook "café Joechem Goud" als oprichtingsplek; die vermelding is niet gekoppeld.
- **Oprichters gekoppeld (2-1-2027, opdracht coördinator):** in `oprichting.json` per oprichter `persoon`, `persoon_koppeling` en
  `persoon_grond` (intern). Waarschijnlijk: Theij Breuers → `th-breuers`, Louis Lebesque → `lebesque`; twijfel (niet gekoppeld): Harrij Drost,
  Joechem Goud, Sjaak en Sjang Truyen, Toën Haanen, M. Toebosch; geen kandidaat: de andere tien. De publieke notitie bij Louis Lebesque is
  intern gemaakt (het label zegt hetzelfde); het vertaalpunt voor D is vervallen. Correctie: "W. Dielen" (17-1-1909) stond op het ID van
  bestuurder W. Dielen (`w-dielen`) en staat nu op Wilhelm Dielen (`dielen`), zoals in de latere opstellingen.
- **Lebesque gekoppeld aan oprichter Louis Lebesque (2-1-2027, onderzoek van Dave):** `lebesque` heet nu Louis Lebesque (Louis
  Corneille Hubert, geboren Venlo 15-9-1890, overleden Venlo 22-6-1961), `koppeling: waarschijnlijk`, schrijfwijze "L. Lebesque". Grond:
  de ledenopgave van VVV in Het Sportblad 31-1-1907 (nagelezen) kent één Lebesque, L.; oprichter Louis Lebesque in het Dagblad voor
  Noord-Limburg 20-4-1953 (nagelezen). De levensdata komen van Genealogie Online: **niet door ons nagelezen** (site geblokkeerd); het
  profiel van 1960 en de berichten van 1961 ook niet (geen vindplaats). Oprichter Louis Lebesque kreeg een notitie over de koppeling.
- **Faassen samengevoegd met H. Faessen (1-1-2027, besluit Dave: "als jij genoeg sterkte punten hebt om samen te voegen, dan mag je het samenvoegen"):** blijvend ID `faessen` (H. Faessen, schrijfwijze "Faassen"), `faassen` in `personen_samengevoegd.json`. Basis: Het Sportblad 19-5-1910 "Achter: F. v. Oppen en H. Faessen" en Nieuwe Venlosche Courant 21-5-1910 "De V. V. V. spelers Faassen en Buskes spelen in het Limb. Elftal" (beide nagelezen: dezelfde speler in hetzelfde Limburgsch elftal); huldiging bij 10 jaar VVV (1913) van Faessen als oudste speler die alle jaren voor VVV speelde; ledenopgaven H. Faassen (1907) en H. Faessen (1909); beide achterin. Drie duels erbij: 22-4-1906, 6-1-1907 (officieel) en 17-1-1909. J. Faessen (ledenlijst 1909), Karel Faasen en Pierre Faessen blijven apart; "Faassen" komt na 1909 nergens in de data voor.
- **Stand 1906-07 omgezet (1-1-2027, opdracht coördinator):** rijen, bron en notitie volgens Het Sportblad 14-3-1907 (p. 16): VVV 4 2-2-0 17-8 6, Sparta 2 0-1-1 6-11 1, Helmond 2 2 0-1-1 2-6 1. Helmond 2 – Sparta 5-2 (ongeldig verklaard) telt niet meer mee. Notitie gelijk aan de vertaalde tekst van D.
- **VVV 1903 – juli 1910, krantenonderzoek van Dave (1-1-2027, opdracht coördinator):** alle Delpher-citaten uit het onderzoek
  nagelezen via resolver.kb.nl (138 citaten; twee verwijzingen naar een hele pagina waren niet op te halen). De Duitse kranten op
  zeitpunkt.nrw zijn hier niet bereikbaar en **niet door ons nagelezen**.
  - spelers (uit verslag of bondsbericht, niet uit aankondigingen): VVV – Sparta 6-1-1907 tien namen (bondsbericht, Het Sportblad
    17-1-1907), Helmond 2 – VVV 13-1-1907 Poos en Th. Buskes ("Bushes"), Germanicus 15-11-1908 Th. Buskes ("Buskus") en Chr. van Gasselt,
    Helmondia 17-1-1909 M. van Gasselt, Faassen, W. Dielen (drie doelpunten) en Chr. van Gasselt, HBS 3-4-1910 Th. Buskes ("Busker"),
    Barmer FK 10-4-1910 v. Gasselt, Limburgsch elftal 22-5-1910 Toebosch, Chr. van Gasselt ("C.") en Faessen. Spelers vóór augustus 1910:
    3 → 18. Nieuwe personen (9): Carman, Lebesque, Th. Breuers, Jansen, L. v. Wijlick, Frits Wille, Drost, Hutgens, Poos.
    Niet geteld: de drie namen bij Borussia 28-3-1910 (aankondiging), keeper Dielen 3-4-1910 (alleen in genoemd, voorletter onbekend),
    Faessen bij Bismarck 28-3-1909 (prijs in de seriewedstrijden, niet in de match) en Buskes op 22-5-1910 (niet met zoveel woorden).
  - ruststand erbij bij 16 duels (7 → 23 tot en met juli 1910), scoreverloop bij 12 duels, scheidsrechter bij 10 duels (alleen wie
    floot, niet wie "aangewezen" was). Toeschouwers geven de kranten niet als getal.
  - nieuw: VVV – Weseler FV 8-1 (26-12-1909, LK 28-12-1909; OCR "B—l"), Eintracht Mönchengladbach – VVV 6-2 (13-3-1910; alleen
    Westdeutsche Landeszeitung, niet nagelezen), VVV – Rhenania (Krefeld) 1-1 gestaakt (5-6-1910, LK 7-6-1910), VVV – Eintracht
    Mönchengladbach 2-8 (31-7-1910, LK 2-8-1910, seizoen 1910-11). Duels tot en met juli 1910: 50 → 54.
  - VVV – Wilhelmina 23-5-1909 is nu gestaakt (3-1, `c` X, `gestaakte_duels.json`), met een neutrale notitie over het verschil van
    mening tussen de clubs.
  - Willem II 2 – VVV 14-4-1907: Het Sportblad 18-4-1907 meldt dat VVV niet voor promotie in aanmerking wenste te komen (in de notitie).
  - stand 1906-07 vergeleken met Het Sportblad 14-3-1907 (zie Klaar voor D); aan de stand zelf is nog niets veranderd.
- **LVB 1e klasse 1910-11, eindstand-onderzoek van Dave (1-1-2027, opdracht coördinator):** in `pipeline/amateur/lvb_1910_11.json`
  (wordt niet door de bouw gelezen):
  - erbij: HBS – Patronaat 1-1 (2-4-1911) en GSC – Patronaat 5-1 (28-5-1911, "waarschijnlijk competitieduel": de krant noemt het
    "eene match"). Beide alleen uit De Nieuwe Koerier op archieven.nl, die hier niet bereikbaar is: **die citaten zijn niet door ons
    nagelezen**, alleen overgenomen. De Delpher-bronnen (NVC 23-2, 15-4 en 24-5-1911; LK 25-3 en 27-5-1911; Het Sportblad 23-2 en
    8-6-1911; Limburgsch Dagblad 30-4-1938) zijn wel nagelezen en kloppen.
  - nieuw `open_duels`: Patronaat – Wilhelmina, Wilhelmina – HBS en Concordia – HBS, status onbekend, met bronnen.
  - nieuw `berekende_stand` (27 van 30 duels, zelf nagerekend uit alle uitslagen, gelijk aan Dave's tabel): Concordia 9 7-1-1 31-14 15;
    VVV 10 6-1-3 30-20 13; GSC 10 6-1-3 34-22 13; HBS 8 1-3-4 11-19 5; Patronaat 9 1-3-5 10-24 5; Wilhelmina 8 1-1-6 11-28 3.
    Uitgangspunten: Wilhelmina – VVV 2-1, zonder de ongeldige 10-3, met GSC – Patronaat 5-1.
  - **De stand op de site is nog niet vervangen.** Elke standnotitie moet DE/EN hebben (`test_claude.js`), en de huidige notitie klopt
    niet meer bij de nieuwe tabel: daar staat dat de 10-3 nog meetelt. Daarom blijft de gedrukte stand van 14-2-1911 staan, met zijn
    notitie, tot D de vertaling heeft gezet (zie Klaar voor andere chat). Daarna zet B de tabel over. VVV's 10 duels en totalen zijn
    niet veranderd; eindplaats 2 van 6 (Het Sportblad 8-6-1911) blijft.
  - Twijfelpunten bijgewerkt; de boeken op papier staan in `docs/ONDERZOEK.md`.
- **Voetbal-jaarboekje 1910-1911, pagina Limburgsche Voetbalbond (1-1-2027, opdracht coördinator, zelf nagelezen op Delpher):**
  - LVB "Opgericht 8 Maart 1908": tijdlijnregel in `oprichting.json` nu gedateerd 1908-03-08 (was "1908 of 1909"), bron toegevoegd
    (`boeken`: `vjb-1910`). De tijdlijntekst zelf is niet gewijzigd, omdat de DE/EN-vertaling op de tekst sleutelt (voorstel voor D
    onder Klaar voor andere chat). Verhaaltekst "Limburgsche Voetbalbond (LVB)" en het open punt over het oprichtingsjaar bijgewerkt:
    8 maart 1908 (jaarboekje 1910 en Gazet van Limburg 1953), maart 1909 alleen in latere jubileumartikelen. Geen toetredingsdatum
    van VVV: het boekje zegt alleen dat VVV in 1910 (als eerste) op de ledenlijst staat.
  - Louis Dielen (oprichter): "Louis Dielen, 2e Commissaris, Venlo" in het bondsbestuur. Toegevoegd als rol in `oprichting.json`
    (`personen`, periode 1910) en in de toelichting bij de oprichters. Gekoppeld op volledige naam en woonplaats; het boekje noemt
    VVV niet bij zijn naam. Niet W. Dielen of Sef Dielen.
  - A. Berendsen: nieuw in `club.txt`, Bestuur & Management 1910-1911, zonder functie, met de afgesproken notitie; nieuw ID
    `a-berendsen` (door de bouw aangevuld). Niet gekoppeld aan Toon Berendsen (zie Openstaand).
- **Seizoen 1943-44 aangevuld (1-1-2027, opdracht coördinator; onderzoek van Dave, elke bron zelf herlezen):**
  - Nieuw: **VVV – Kolping SDW 11-0 (zondag 4-6-1944, De Kraal, rust 7-0)**, NVC 5-6-1944 en zes andere kranten. Makers: Van Oyen 5
    (de eerste vier), Rouleaux 3, Willems 2, Schreurs 1; na de 4-0 is de volgorde onbekend, die doelpunten staan zonder stand. Op 30-4
    kwam Kolping niet opdagen (Dagblad van het Zuiden 1-5). 2e klasse C klopt nu met de stand: 18 duels, 14-4-0, 73-20, 32 punten
    (NVC 28-2-1944: 17 duels 13-4-0 62-20, plus deze 11-0). Dit is nu het laatste officiële duel vóór de oorlogsstop; die zin is
    weggehaald bij Sittardsche Boys.
  - Nieuw oefenduel: VVV – Sittardsche Boys 3-3 (15-8-1943, NVC 16-8; alleen W. Carlier genoemd).
  - **VVV – Sittardsche Boys 2-2 verplaatst van 28-5 naar maandag 29-5-1944** (2e pinksterdag, eerst op zaterdag 27-5 gezet; NVC en
    LK 26-5). Het wedstrijd-ID is nu `1944-05-29`; een oude link naar `1944-05-28` werkt niet meer (zie Klaar voor andere chat, C/D).
  - **Sevenum – VVV: 3-2 voor Sevenum, niet 0-11** (NVC 15-6-1944, "Sevenum—V.V.V. I (3—2)", volledig verslag; Nass 3-1 en 3-2).
    Het LK-bericht van 16-6-1944 dat als bron voor de 0-11 stond, gaat over "haar laatsten competitiewedstrijd" (11-0, Van Oyen
    midvoor, Nass spil), dus over Kolping; die bron is bij Sevenum weggehaald en bij Kolping gezet. Het blijft een oefenduel (`V`);
    het was een combinatie-elftal (eerste-elftalspelers plus jongeren, NVC 9-6), het andere speelde in Venray.
  - Alle overige duels: ruststanden, scheidsrechters, toeschouwers waar bekend, opstellingen volgens verslag (aankondiging alleen
    als het verslag er niet tegenin gaat; Kliphuis staat niet in 3-10-1943) en het scoreverloop. Volledige elftallen: 0 → 4; ev-regels
    24 → 141 (van 154 doelpunten); VVV-makers bekend 102 van 111. Bestaande makers zijn nergens gewijzigd; tegengestelde lezingen staan
    met naam in de duelnotitie.
  - Doelpunten Gijs Nass 1943-44: competitie 13, promotie 9 (officieel 22, ongewijzigd), oefen 4 (was 2; de twee in Sevenum). Topscorers officieel (C+P): Nass 22, Carlier 12,
    Jan Heger 12, Kliphuis 11, Sef Heger 8, Rouleaux 5, Van Oyen 5.
  - Nieuwe personen: `martin-driessen` (Martin Driessen, midvoor, debuut 16-1-1944) en `willems` (Willems, rechtsbinnen juni 1944; niet
    samengevoegd met H. Willems van 1948-50). Namen: "Jos."/"Sef" Heger = Sef Heger, "de Grieze" = Jan Heger (NVC), M. Holthuyzen =
    Jeu Holthuijsen, G. Brinkman ingevoerd als Hay Brinkman (zoals de rest van de jaren veertig; zie Openstaand). Alleen in genoemd:
    Van Roy/Van Roij/Van Rooy, Buskes, Peetjens, Pietje, Berg, "Heger" (21-11), W. Heger (29-5), Wittelings, "Den Dieke".
    Scheidsrechter Joosten (Venlo, 6-2-1944) is niet aan de speler gekoppeld.
  - VVV – Helmondia 5-3: notitie aangevuld met de standen (32-12 vóór, 38-16 na Helmond – VVV).
- **Wilhelmina – VVV 13-12-1936 officieel 2-2 (1-1-2027, opdracht coördinator):** op het veld 2-3; Wilhelmina protesteerde tegen de
  derde VVV-goal (Pannemans, vermeend buitenspel; NVC 14-12-1936) en het protest werd toegewezen: "De uitslag … wordt daardoor 2—2,
  inplaats van 2—3" (NVC 25-1-1937). Zoals bij Helmond – VVV 10-10-1937 en RFC 3-6-1923 volgt het scoreverloop de officiële uitslag:
  de afgekeurde 2-3 staat niet meer in het verloop (Pannemans heeft één doelpunt minder, blijft in de opstelling); de veldstand en
  het protest staan in de notitie. Seizoen klopt nu met de kranten: na 14 duels 5-2-7, 30-31 (Limburger Koerier 8-2-1937) en
  eindstand 18, 5-4-9, 36-41 (Limburger Koerier 26-4-1937). De notitie bij VVV – ESV 7-2-1937 noemt nu deze oorzaak. Geen andere
  tekst (weetjes, records, standnotitie, tijdlijn) noemt de zege; `stats.json` is opnieuw gebouwd.
- **VVV – Tivoli 14-2-1943 is 5-0 (1-1-2027):** de krantenstanden van 1942-43 kloppen met onze optelling tot en met 1-2-1943 (16
  duels, 40-15; ook 14-9, 21-9, 12-10, 27-10, 23-11, 14-12 en 25-1). Het verschil zat in 14-2: het verslag in de NVC van 15-2-1943
  geeft het hele verloop tot 5-0 (Joosten, drie keer Nass, 5-0 zonder maker), de uitslagenlijst in dezelfde krant 5-0, en De
  Zuid-Willemsvaart van 22-2-1943 geeft VVV na 18 duels 11-3-4, 50-15. Alleen het Algemeen Handelsblad geeft 6-0 (in de notitie).
  Aangepast naar 5-0, met ruststand 1-0 en het verloop; seizoen nu 18, 11-3-4, 50-15. Tivoli – VVV 25-10-1942 (3-6) klopt met de
  stand van 27-10 (8 duels, 20-9) en is niet gewijzigd.
- **Seizoen 1925-26 (1-1-2027, opdracht coördinator, onderzoek Dave):** zeven competitieduels erbij (20-9 TSV – VVV 1-2, 25-10 VVV – VOS
  5-2, 1-11 Boxtel – VVV 0-2, 13-12 VVV – Longa 6-0, 10-1 VVV – Boxtel 2-0, 14-2 VVV – TSV 2-0, 21-3 Zaltbommel – VVV 1-3), de elf
  bestaande aangevuld met ruststand, scheidsrechter, verloop en spelers. Controle: 18 duels, 12-2-4, 41-21, 26 punten; gelijk aan de
  krantenstanden van 2-11-1925 (6 4-0-2 15-9), 31-1 (10 7-1-2 26-10), 14-2 (12 8-1-3 29-14) en 28-3-1926 (17 12-1-4 41-21).
  - Gestaakt Helmond – VVV 20-12-1925 (1-1, regen; `c` X, regel `1925-12-20|Helmond` in `gestaakte_duels.json`), overgespeeld 28-2-1926.
  - NVB-beker: VSC – VVV 2-4 (11-4-1926) gespeeld in Venlo; zoals Zwolsche Boys – VVV (18-4-1927) blijft `h` 0 (officiële thuisclub),
    met `plaats` Venlo en de uitleg in de notitie. Klarenbeek maakte alle vier. Helmond – VVV 1-0 (18-4) is de tweede ronde.
  - Twaalf oefenduels erbij (2-8, 9-8, 16-8, 23-8, 30-8, 6-9, 13-9, 26-12-1925; 28-3, 5-4, 24-5, 13-6-1926), NOAD 6-6 aangevuld.
    Het "V.V.V.-comb." – M.Gladbach (2-5-1926) niet ingevoerd: combinatie-elftal.
  - Ruststand thuis-uit hersteld: Longa – VVV 11-10-1925 is 3-1 (stond 1-3); De Valk – VVV 19-9-1926 is 0-1 (stond 1-0; eigen verloop:
    0-1 na 25 minuten, De Valk draaide de stand pas na rust om). Alle andere amateurduels met verloop en ruststand zijn nagelopen: geen
    andere ruststand of stand die aantoonbaar is omgedraaid (RFC Roermond 3-6-1923, 1-1 op het veld en 1-0 na protest, is geen fout).
  - Makers Longa – VVV 11-10 niet gewijzigd (zie Openstaand). VVV – Longa 13-12: NVC en Limburger Koerier spreken elkaar tegen over vijf
    van de zes makers; alleen de 4-0 (Schlüter) heeft een naam, beide lezingen per doelpunt. Volgens dezelfde werkwijze heeft de 2-0 bij
    VVV – Zaltbommel 7-3-1926 geen maker meer (NVC Van de Ven, Limburger Koerier Heger); VVV – VOS 25-10: 5-2 zonder maker (NVC eigen
    doelpunt Van de Perre, Limburger Koerier Wolf); PSV – VVV 7-2: 2-0 zonder maker (ED Hermans, NVC eigen doelpunt Heger).
  - Ruststand niet ingevoerd bij VVV – Boxtel 10-1 (NVC tweemaal 2-0, Limburger Koerier 1-0) en Helmond – VVV 28-2 (NVC 2-0,
    De Zuid-Willemsvaart 3-0); beide lezingen in de notitie.
  - Personen: A. Heger doelman, S. Heger halfspeler; "M. Heger" (NVC) = S. Heger (Simon, bijnaam Mondje). De aankondiging NTC 10-10-1925
    wisselt A. en S.; onze verdeling blijft, met de tegenspraak in de notitie. Nieuw: Derix (ook "Derckx"; niet gekoppeld aan L. Derkx
    uit 1923-24, geen bewijs), De Wit en Janssen (zonder voorletter). "Van Gasselt" zonder voornaam = Joe van Gasselt, zoals al bij 18-10
    (aannemelijk). H. Brull en H. Vassen (aankondiging Emma 24-5-1926) staan onder genoemd; Kessler (alleen aangekondigd 13-8-1925) niet.
  - Volledige elftallen in officiële duels: was 0, nu 4 (11-10 met aankondiging, 25-10, 1-11 via "elftal ongewijzigd", 31-1).
    Bekende VVV-makers in officiële duels: was 13 van 23, nu 38 van 45. Topscorer officieel: Klarenbeek 13 (alle duels 24).
- **Zilveren Bal 1924 apart gekenmerkt (31-12-2026, besluit Dave: "Dan niet op erelijst, en wel kenmerk apart regionaal toernooi
  was"):** 6-4-1924 (Eicken) en 22-6-1924 (NOAD) hebben nu `toernooi`/`competitie` "Zilveren Bal (regionaal)", geen `prijs` (niet op de
  erelijst, niet als prijs in de tijdlijn). Notitie bij beide: apart regionaal toernooi met vier clubs, niet de Zilveren Bal in
  Rotterdam. Finale: de aanvoerder van VVV kreeg na afloop de Zilveren Bal overhandigd (Limburger Koerier 24-6-1924); na het ingetrokken
  protest van NOAD reikte het comité de prijzen uit: VVV de zilveren bal, NOAD de zilveren eikentak (NVC 28-6-1924).
- **Philips SV samengevoegd met PSV (31-12-2026, opdracht coördinator na "Voeg clubs samen"):** de vijf duels tegen "Philips SV"
  (18-1-1920, 20-11-1921, 26-2-1922, 19-8-1923, 1-6-1924) zijn PSV. Wikipedia PSV: Philips Sport Vereniging, opgericht 31-8-1913; het
  Philips Elftal (1910) sloot zich in 1913 aan en droeg die naam tot 1916; PSV speelde in 1921-22 voor het eerst in de hoogste klasse.
  Kranten: "Philips I" in de Philips-voetbalbeker (Eindhovensch Dagblad 20-1-1920), V.V.V.—Philips in de 1e klasse Zuid tegen "de
  Eindhovenaren" (NVC 27-2-1922), "een le klasser" uit Eindhoven (NVC 2-6-1924). Geen duel valt vóór 1913. In `club_aliassen.json` →
  `samengevoegd` `Philips SV` → PSV met `naam_toen` (de duels houden de naam Philips SV). Het combinatie-elftal van 19-8-1923 staat zo
  in de notitie. De notitie van 4-10-1925 ("Eerste competitieduel tussen VVV en PSV") is nu: eerste competitieduel tegen het eerste
  elftal van PSV sinds 1921-22 (toen als "Philips" in de 1e klasse Zuid); in 1922-25 speelde VVV tegen PSV 2. Geen andere tekst noemt
  een eerste duel tegen PSV. VVV-totalen, wedstrijd-ID's en spelerscijfers gelijk; alleen de sleutel "Philips SV" → "PSV" in
  `per_tegenstander` van J. Delsing.
- **Seizoen 1923-24 aangevuld (31-12-2026, onderzoek Dave, elke bron in de OCR nagelezen):**
  - Elf competitieduels erbij (7-10, 14-10, 28-10, 4-11, 11-11, 18-11, 25-11-1923, 3-2, 10-2, 17-2, 9-3-1924), zeven aangevuld.
    Controle klopt: 18 duels, 6-7-5, 23-20, 19 punten (gelijk aan de eindstand in Nieuwsblad van het Zuiden 24-3-1924 en Nieuwe
    Tilburgsche Courant 1-4-1924, en aan voetbalarchieven.nl).
  - Gestaakt: VVV – VOS 27-1-1924 bij rust (1-0, slecht terrein), `c: "X"`, regel in `gestaakte_duels.json` (`c_orig` C, `overgespeeld`
    1924-03-09); het overgespeelde duel van 9-3-1924 (2-0) telt.
  - Oefen- en toernooiduels erbij (V): Sittard – VVV 2-4 (5-8-1923); bekertoernooi van Roermondia in Roermond op 19-8-1923: halve
    finale VVV – Philips SV (combinatie-elftal) 2-0 en finale Roermondia – VVV 4-2 na verlenging (`rd`, `verlenging`); MVV – VVV 3-1
    (26-8, Graaf Florisbeker, combinatie-elftal van MVV); Dülken – VVV 0-4 (18-5-1924); VVV – Philips SV 1-0 (1-6); VVV – HVC 1-3 (9-6).
    Aangevuld: 13-4, 27-4, 11-5 (datums nu bevestigd door de krant), 6-4 (plaats Blerick, `rd` halve finale) en 22-6 (`rd` finale).
    12-8-1923 had niets nieuws. Zilveren Bal 1924: vier clubs, halve finales VVV – Eicken en NOAD – Lobberich (2-1, 21-4), finale
    VVV – NOAD; uitgeloofd door "enkele sportliefhebbers", georganiseerd door een eigen commissie.
  - De zinnen "De krant noemt dit Tweede klasse C" (9-12-1923, 16-3 en 23-3-1924) zijn weg: VVV speelde in de 2e klasse B; het kopje
    "Tweede klasse C" in De Nieuwe Koerier staat direct na de VVV-uitslag als begin van het volgende blok.
  - Doelman: Van Deutekom op 23-9 en 30-9-1923 (verslag en aankondiging; de OCR las "Van Deuteborn"), vanaf 7-10 A. Heger (NVC 6-10:
    "De keeper is op de eerste plaats vervangen"). 20-1-1924 niet gewijzigd (zie Openstaand).
  - Namen: nieuw Van Deutekom en L. Derkx (aankondiging 6-10-1923 "L. Derkx"; daarna Derks/Derkx als speler en maker op 25-11, 9-12,
    17-2 en 9-3: één persoon, dezelfde naam in één seizoen). Van Keeken (7-10 linkshalf, 3-2 en 10-2) en Martens (7-10 spil) bestaan al.
    Delsing is dit seizoen steeds de back M. Delsing (`delsing`). Paes als Karel Paes, Tilmans als J. Tilmans, Deltrap als J. Deltrap.
    Niet gekoppeld, onder `genoemd`: Schmidt (4-11) en Schmidtz (17-2), Holthuyzen/Holthuijzen (27-4, 11-5, 1-6), en Heger zonder
    voorletter als veldspeler (21-10, 13-4). Wel gekoppeld: de "midvoor Heger" van 7-10 (aankondiging S. Heger midvoor) als S. Heger.
  - 7-10 (TAC uit) en 3-2/10-2 (Volt, TSV): volledig elftal uit de aankondiging; 10-2 "De samenstelling is 't zelfde als tegen Volt" en
    beide ploegen compleet. 14-10 niet overgenomen van 7-10: VVV had een invaller.
- **Seizoen 1924-25 aangevuld (31-12-2026, onderzoek Dave, elke bron in de OCR nagelezen):**
  - Twaalf competitieduels erbij (5-10, 12-10, 2-11, 9-11, 16-11, 30-11, 7-12, 21-12-1924, 25-1, 1-2, 15-2, 1-3-1925), zes aangevuld.
    Controle klopt: 18 duels, 14-2-2, 34-9; na 22-2-1925 17 duels en 31-9. Kampioenschap (15-2-1925, 2-0 op VSC, huldiging en optocht)
    staat in de notitie van dat duel.
  - Datum: Eindhoven – VVV 2-4 is van vrijdag 15-8-1924 (NVC 16-8 "Gisteren"; Eindhovensch Dagblad 13-8: "Op 15 Augustus"), niet 17-8.
    Op 17-8 speelde VVV thuis 6-1 tegen SV Mönchengladbach. Beide dagen hebben één duel, dus het ID is de datum; een oude link
    `1924-08-17` wijst nu naar het Gladbach-duel (geen verwijzingen in andere bestanden gevonden).
  - Oefenduels erbij (V): 3-8-1924 SV Mönchengladbach – VVV 4-5, 17-8 VVV – SV Mönchengladbach 6-1 (bestaande clubnaam van 1926), 8-2-1925
    Bredania 2-2, 22-3 De Valk 3-1, 13-4 "Düsseldorf 04" 0-1. VVV – Stralen (Pinksteren 1925) niet ingevoerd.
  - Gestaakt: VVV – Middelburg 8-3-1925 bij 0-0 (sneeuwjacht), `c: "X"`, regel in `gestaakte_duels.json` met `c_orig` P en
    `overgespeeld` 1925-05-03. Er is geen promotiestand 1924-25 in de data, dus er verandert niets aan een stand.
  - VVV – Alliance 7-6-1925: 1-0 nu op naam van Delsing. De NVC (8-6) en het verslag "(M.m.)" in de Tilburgsche Courant (8-6) zijn twee
    eigen teksten (de TC heeft gegevens die de NVC mist: ontbrekende Alliance-spelers, afgekeurde goal van Klarenbeek, doelman Vermeeren);
    de Limburger Koerier (Spreuwenberg) staat in de notitie. Het eerdere "open laten" (besluit Dave 29-12-2026) is daarmee vervangen.
  - Opstellingen volgens onze regel (verslag voor aankondiging; aangekondigd telt tot een bron iets anders zegt): volledig elftal nu bij
    28-9, 12-10, 23-11-1924, 3-5 en 10-5-1925 (Breuers voor Paes). 30-11-1924 bewust niet overgenomen van 23-11: het verslag zegt
    "dezelfde opstelling", maar ook dat VVV een invaller had; alleen de vier genoemde spelers. 12-10: Schluter speelde, Van Gasselt niet;
    Delsing alleen uit de aankondiging. "D. Heger" (12-10) is als S. Heger gelezen (halfplaats, weggestuurd), geen nieuwe speler.
  - Makers: waar de kranten een andere VVV-maker noemen, staat de goal zonder naam met beide versies in de notitie (28-9 3-0, 12-10 1-0,
    26-10 1-0, 23-11 1-0 en 4-0, 7-12 1-0, 10-5 1-1). Roermond-makers 10-5 ingevuld (4-1 tegenstrijdig, zonder naam).
  - "Karel" op 15-3-1925 niet als Karel Paes ingevoerd: het verslag noemt hem in de middenlinie, niet als rechtshalf, en K. Brüll
    (Karel Brüll) speelde ook in dat voorjaar; onder `genoemd`.
  - Nieuwe speler: Van Keeken (`van-keeken`; NVC 11-8-1924 en LK 4-5-1925 "van Keeken", OCR 8-6-1925 "Van Kecken"). Heger zonder
    voorletter als veldspeler (9-11-1924 maker, 14-9 eigen doelpunt) onder `genoemd`; Van Gasselt zonder voorletter idem.
  - TSV is TSV uit Tegelen: 1922-12-10 in Tegelen, uitslagenlijsten "Tegelen: T.S.V.—V.V.V." (6-10-1924), "de Tegelsche club" (NVC
    4-11-1924), TSV II in de 3e klasse D in Tegelen. De twee duels van 1922 en de vier nieuwe heten nu "TSV (Tegelen)", ook in de standen
    1922-23 t/m 1925-26 (1923-24 en 1925-26 niet apart bewezen, maar dezelfde 2e klasse B; met "TSV" zou de stand naar de TSV van het
    oefenduel van 11-8-1957 linken). Zoeken op "TSV" vindt beide.
  - Stand thuis-uit hersteld (scan over de hele brondata): 15-8-1924 (ht en ev stonden VVV-eerst), 19-4-1925 (gelijkmaker van Roermond
    stond als VVV-goal), 26-4-1925 (ht en ev), 10-5-1925 (ht en ev), 1922-10-29 TAC (0-1 was een goal van TAC) en DOS – VVV 9-7-1949.
  - 3-5-1925: scheidsrechter Hakker (verslag NVC 4-5), aangekondigd was J. v.d. Dungen.
- **EVV gesplitst (31-12-2026, opdracht coördinator na "Voeg clubs samen"):** onder "EVV" stonden twee clubs.
  - De drie duels van 1916-17 (24-9-1916, 9-9-1917, 7-10-1917) zijn E.V.V. uit Eindhoven, de latere FC Eindhoven: Eindhovensch Dagblad
    11-9-1917 ("E. V. V.—V. V. V. I. Venlo") en 8-10-1917 ("Eindhoven E. V. V. II"); Wikipedia FC Eindhoven: opgericht 16-11-1909 als
    E.V.V., "1909 – 1921: EVV", in 1916 en 1917 in de 2e klasse. In de brondata nu `o: "E.V.V."`, in `club_aliassen.json` → `samengevoegd`
    `E.V.V.` → FC Eindhoven met `naam_toen` (zoals MVV en NAC). Sleutel in `gestaakte_duels.json` wordt `1917-10-07|FC Eindhoven`.
  - De elf duels vanaf 1983 zijn EVV uit Echt: de Wikipedia-seizoenspagina's linken alle elf naar [[EVV (Echt)]] (1983/84 en 1984/85,
    en de lokale kopieën 2006/07 t/m 2020/21 met sportpark In de Bandert in Echt bij de uitduels). `overal` "EVV" → "EVV (Echt)", dus oude
    links en zoeken op "EVV" gaan naar Echt; de bronbestanden van A (`fr_site.txt`, `wedstrijd_bronnen.json`) zijn niet gewijzigd.
  - Logo: evv-echt.png (vanaf 1926-27) staat nu bij EVV (Echt); de duels van 1916-17 krijgen het logo van FC Eindhoven (geen apart
    oud logo). VVV-totalen, wedstrijd-ID's en spelerscijfers gelijk; alleen de duelnaam "VVV-Venlo - E.V.V." bij Beltjens en Van Dal.
  - Heerlen 1918 (halve finale LVB-beker 3-2-1918) niet gekoppeld: geen bewijs dat V.V. Heerlen dezelfde is als VV Heerlen '16 of Heerlen Sport.
- **Seizoen 1917-18 aangevuld (31-12-2026, onderzoek Dave, elke bron in de OCR nagelezen):**
  - Zestien competitieduels: ruststand nu bij 15 van de 16 (10-2-1918 leeg: 1-1 volgens NVC en Dagblad van Noord-Brabant, 2-1 volgens
    NRC en Het Nieuws van den Dag), scheidsrechter bij 15 (aangewezen namen met "De scheidsrechter is alleen aangekondigd."; 20-1-1918 niet
    gevonden), makers van VVV met naam 3 → 11 (van 19 doelpunten; 4 daarvan "Vullinghs" zonder voorletter), tegenstander-makers erbij.
    Uitslagen en eindstand (3-4-9, 19-35) ongewijzigd. Volledig gekoppelde elf: 1 (NAC – VVV 20-1-1918); elf namen, waarvan één zonder
    voorletter, bij 16-9, 23-9 en 10-2-1918.
  - **A. Schmitz** gekoppeld in alle duels van 1917-18 en op 18-8-1918: de lijst van eerste elftallen voor oktober 1917 (Dagblad van
    Noord-Brabant 13-10-1917) en de aankondiging van 17-8-1918 noemen "A. Schmits". 1916-17 (8-10-1916, 20-5-1917) niet aangeraakt.
  - 10-2-1918: F. en A. Vullinghs gekoppeld; Deltrap blijft in genoemd. 14-10-1917: M. van Gasselt en Lamberts stonden er al niet in.
  - **Jeu = M. van Gasselt:** bewezen door NVC en De Courant van 16-10-1917 (zelfde duel, zelfde twee afwezigen). Bijnaam "Jeu" in
    `personen_extra.json` (nieuw record `m-van-gasselt`, alleen bijnaam en notitie); M. van Gasselt daardoor ook op 18-11-1917.
  - **Baas:** `fn` "J.R.A. Baas" (Dagblad van Noord-Brabant 13-10-1917, ook in `persoonsbronnen.json`); niet samengevoegd met Paes/Paas.
  - Zes duels erbij: EVV – VVV 2-3 (9-9-1917, datum afgeleid), VVV – EVV 0-0 bij rust gestaakt (7-10-1917, `c: "X"` en een regel in
    `gestaakte_duels.json`; de test van C is inmiddels datagestuurd en slaagt), Heerlen – VVV 3-0 (3-2-1918, halve finale Limburgse beker,
    type R zoals 3-9-1916), VVV – RVV 3-0 (1-4-1918, datum_notitie: ook 14-4 mogelijk), VVV – Quick (Nijmegen) 1-4 (12-5-1918, verslag
    1-4, lijst 1-3) en VVV – Officieren (Venlo) 12-0 (11-8-1918, seizoen 1918-19 zoals 18-8-1918). Nieuwe spelers Eggen (K) en Haanen (V).
  - Blauw-Wit 19-5-1918: ruststand, scheidsrechter Boas en vijf doelpunten met minuten. Kinheim – VVV 14-4-1918 ongewijzigd (zie Openstaand).
- **Paes 1914-15 = Henri Paes (besluit Dave 31-12-2026):** in de tien duels van 1914-15 van `genoemd` naar `spelers` als H. Paes, met zijn
  vier doelpunten (MSV – VVV 22-11-1914, VVV – GSC 27-12-1914 drie keer). Henri Paes nu 15 officiële amateurduels en 8 doelpunten (was 8 en 4).
  Niet doorgetrokken naar 1917-18/1918 of naar Baas. F. Vullinghs alleen op 24-1-1915 (stond al zo).
- **1905-06: zes duels van type onbekend naar oefenduel `V` (31-12-2026, onderzoek Dave):** VVV – Vitesse (Maastricht) 14-5-1905, THOR 2 – VVV
  28-5-1905, Vitesse – VVV 11-6-1905, VVV – Wilhelmina (Roermond) 20-8-1905, Wilhelmina – VVV 24-12-1905, VVV – Hochfelder SpV 22-4-1906.
  Notitie: competitie uitgesloten (eerste competitieduel 6-1-1907, Venloosche Courant 13-1-1907); "vriendschappelijk" staat niet bij de duels
  zelf, wel in de terugblik op het gedenkboek (Limburger Koerier 12-5-1923). Bronnen aangevuld (Venloosch Nieuwsblad 16-5-1905 en 19-8-1905,
  Venloosche Courant 28-5-1905, Delpher-id's bij de Limburger Koerier 19-8-1905, 21-4 en 25-4-1906). Rust en scoreverloop stonden er al en
  kloppen met het onderzoek; 22-4-1906: 1-5 door de middenvoor zonder naam. Datumnotitie 24-12-1905 aangevuld. Er zijn nu geen duels met type
  `O` meer. Officiële totalen ongewijzigd.
- **Oprichting, eerste bond (31-12-2026):** drie gebeurtenissen in de tijdlijn van `oprichting.json`: september 1906 indeling in de
  NVB-competitie (4e district, 2e klasse B), begin oktober 1906 teruggetrokken, december 1906 toegetreden tot de Brabantsche Voetbalbond
  (competitie 2 C); Het Sportblad 13-9, 4-10, 20-12 en 28-12-1906, op de resolver nagelezen ("W.V." op 20-12 is de Venlose club van C. v. d. Berg).
- **Seizoen 1914-15 (30-12-2026, onderzoek Dave):** twaalf competitieduels (`C`, "Noodcompetitie NVB, Zuidelijke afdeling D"),
  acht oefen- en toernooiduels (`V`: militairen 30-8 en 6-9-1914 en 14-2-1915, Helmond 8-11, Steun-elftal 13-12, Hercules (Utrecht)
  24-5-1915, seriewedstrijden Valkenswaard 16-5-1915: Sparta (Gestel) en De Valk) en VVV – Roode Kruis-elftal 5-2 (15-11-1914,
  voortijdig gestaakt: `c: "X"`, stand bij het staken). VVV – Vitesse 1-7 aangevuld (rust 1-3, Seewald, scoreverloop, bronnen).
  Controle: 7-2-3, 18-8, 16 punten, en de twaalf andere duels geven samen alle vier de regels van de eindstand (gelijk aan de stand
  van voetbalarchieven.nl). Standnotitie 1914-15 en competitienaam in de stand. Nieuwe spelers: Seewald, F. Latour, Detiger, Rooswinkel,
  Van der Zanden, P. Janssen, J. Janssen (posities in `pos_fix`); "S. v. Oijen" = de bestaande `v-oeijen`. Tegenstanders met de naam
  uit de krant (niet samengevoegd). Combinaties, lagere elftallen en alleen aangekondigde duels niet ingevoerd (zie Openstaand).
- **MVV – VVV 3-3 (18-8-1918, bekerwedstrijden Heerlen):** rust 1-3, 0-1 Leo van Gasselt (strafschop), verdere stand uit het verslag;
  volledige opstelling van de NVC (met N.N.) en de aankondiging van de Limburger Koerier in de spelersnotitie. Schmitz, Vullinghs en
  Paes blijven in `genoemd` (niet eenduidig).
- **Enschede = SC Enschede** (`samengevoegd`, naam van toen): Twentsch Dagblad Tubantia 12-2-1938 en 14-2-1938 ("Sportclub-V.V.V."),
  19-4-1949 ("Sportclub Enschede"); 21-8-1949 dezelfde ploeg (doelman Gerberink, De Maasbode 22-8-1949). Tubantia als bron bij de duels.
- **Dubbele clubnamen nagelopen (30-12-2026, besluit Dave "Controleer en voeg samen", punt van C):**
  - Samengevoegd via `samengevoegd` in `club_aliassen.json`: Blauw-Wit (Amsterdam) → Blauw Wit (19-5-1918, Philips-wedstrijden in
    Maastricht; NVC 22-5-1918: "Blauw-Wit uit Amsterdam"; met naam van toen, anders kreeg het duel in Maastricht het afgeleide
    Olympisch Stadion) en Helmond (HVV Helmond) → Helmond (14-4-1907; Venloosche Courant 20-4-1907: "de H.V.V. 'Helmond'").
  - Roermond per duel: 7-3-1943 (De Nieuwe Koerier 8-3-1943: "RFC"), 4-11-1945 en 24-3-1946 (de stand van 1945-46 noemt RFC Roermond)
    en 15-8-1946 (Helmondsche Courant 19-8-1946: "R.F.C., Roermond") nu "RFC Roermond" in de brondata; standenregel RFC Roermond →
    Roermond 1945-46 weg. Wedstrijd-ID's, VVV-totalen en spelerstotalen gelijk (alleen per-tegenstander-cijfers verschoven).
- **1916 en 1922, onderzoek Dave (30-12-2026):**
  - Nieuwe oefenduels (`V`): VVV – NEC 1-0 (14-5-1916, Grosfeld; nieuwe spelers `verduin` en `w-deltrap`, J. Deltrap invaller), seriewedstrijden
    van Avanti in Ophoven (Sittard) 6-8-1916: VVV – Tegelen 4-1 en Quick (Sittard) – VVV 1-5 (`wid` 1916-08-06 en 1916-08-06-2, één bron,
    voorbehoud eerste elftal in de notitie; nieuwe clubnaam "Quick (Sittard)"), Eindhoven – VVV 5-1 (20-5-1922, "V.V.V. I"; via de
    alias als FC Eindhoven).
  - Aangevuld: VVV – Wilhelmina 0-4 (24-4-1916: gespeeld in 's-Hertogenbosch, overgespeeld duel, `h` blijft thuis; rust, scheidsrechter Katoen,
    makers van Wilhelmina), Wilhelmina – VVV 2-0 (17-4-1922), NAC – VVV 5-0 (23-4-1922), NOAD – VVV 1-1 (30-4-1922, scheidsrechter Leemhorst):
    rust, makers, plaats en bronnen. MSV – VVV 7-0 (3-9-1916): niets nieuws voor VVV (alleen de opstelling van MSV).
  - Uitleg als `standen[s].notitie` (wordt bij de stand getoond) bij 1915-1916 (geen degradatie door de NVB-regeling van 12-10-1915,
    promotiecompetitie NAC/MSV/Helmond/RVV, Middelburg via fusie met Zeelandia, terugtrekking 22-8 herroepen 28-8) en 1921-1922
    (Philips – NOAD 1-2 na protest 1-1, VVV op doelgemiddelde laatste, herziening zonder resultaat). Geen personen genoemd.
- **Clubnamen TAC, MVV, Standaard (30-12-2026, punt van C):**
  - TAC gesplitst: VVV – TAC 4-1 (29-10-1922, 2e klasse Zuid B), TAC – VVV 1-6 (15-4-1923, in Tegelen) en de finale van het
    VVV-bekertoernooi VVV – TAC 2-1 n.v. (12-8-1923; Limburger Koerier 16-8-1923: "Na de thee valt Tegelen beter aan") heten nu
    "TAC (Tegelen)", zoals 3-4-1921 en 9-12-1923 al. De tien duels van 1928-34 (in Tilburg en Venlo, 2e Klasse B Zuid) blijven "TAC"
    (Tilburg, de club met de meeste duels). Uitzondering `1922-1923|TAC (Tegelen)` uit `standen_uitzonderingen`; de wedstrijd-ID's
    zijn gelijk (de bouw legde 1923-08-12|TAC (Tegelen) vast op het bestaande -2) en de totalen van VVV ook.
  - MVV niet gesplitst: alle duels tot 1945 zijn MVV uit Maastricht. MVV – VVV 0-1 in Nijmegen (27-8-1939) was het Zilveren
    Vos-toernooi van Quick; de Provinciale Geldersche en Nijmeegsche Courant (28-8-1939) spreekt van "de Maastrichtenaren".
  - Standaard 1940-41 (VVV – Standaard 2-4 en Standaard – VVV 8-3) is de Limburgse club uit de 2e klasse B (in de stand
    "Standaard (I)"). In de amateurdata is er maar één Standaard, dus geen splitsing. Het bekerduel van 16-12-1962 is proftijd (zie A).
  - Uitduels van dezelfde naam in twee plaatsen (alleen gemeld, geen splitsing): 't Gooi in Hilversum (1916) en Rotterdam (1951, Zilveren
    Bal, toernooi); Bleijerheide in Kerkrade en Bleijerheide (wijk van Kerkrade); Wilhelmina in Vught (2-11-1913) en 's-Hertogenbosch
    (1932-38), dezelfde Bossche club, die in 1913 in Vught speelde; MVV in Nijmegen (toernooi, zie boven).
- **Makers 1916-17 (30-12-2026, besluit Dave):** VVV – Velocitas 2-2 (12-11-1916), 2-0 J. Tilmans (notitie: Nieuwe Tilburgsche
  Courant noemt "Lambers"); Vlissingen – VVV 0-4 (29-4-1917), 0-1 blijft Breuers. AFSPRAKEN: Limburgse beker staat nu als type `R`.
- **Seizoen 1916-17 (30-12-2026, onderzoek Dave):** promotie-/degradatiecompetitie 1917 compleet met VVV – Vlissingen 0-0 (13-5, aangekondigde
  opstelling, scheidsrechter De Jongh aangekondigd) en MSV – VVV 2-0 (17-5, Hemelvaartsdag; drie invallers zonder naam, alleen Delsing en
  Vullinghs genoemd): `P` 6 duels, 3-2-1, 11-6; de zin "twee duels nog niet gevonden" is uit de notities. Bij de andere duels van 1916-17
  rust, scoreverloop (makers waar genoemd), scheidsrechter (Zoetjes 3-9 en 8-10, De Jongh 5-11 en 8-4, Katoen 18-3, Van Bel 29-4),
  toeschouwers (20-5: `a` 1500; 7-1: "misschien een 150tal betalende" alleen in de notitie) en bronnen aangevuld. Nieuw in opstellingen:
  VVV – NAC 11-3-1917 uit het verslag (doelman Thomassen, nieuwe speler `thomassen`, positie K), Van Polvliet (`van-polvliet`, inviel voor
  Lamberts, 10-12-1916), genoemde spelers 12-11-1916, 7-1-1917, 29-10-1916 (Tilmans). NAC – VVV 25-2-1917: aangekondigde opstelling niet
  overgenomen (twee of drie invallers zonder naam), staat in `spelers_notitie`. Het advies-elftal (NVC 21-9-1916) is niet gebruikt.
  Doelpunten van "Tilmans" telden niet mee (naam niet eenduidig); nu `J. Tilmans` (8-10, 29-10, 3-12-1916, 8-4-1917). 20-5-1917: de
  Limburger Koerier (23-5) als tweede bron voor Beltjens. MSV – VVV 7-0 (3-9-1916): finale om de Limburgse beker (LVB), datum
  bevestigd; toernooi "Limburgse beker (LVB)", `rd` Finale, nog `c: "V"` (zie Klaar voor andere chat). Besluit Dave in AFSPRAKEN (Telregels).
  Competitie 1916-17 ongewijzigd: 14 duels, 0-3-11, 13-60.
- **Dr. Jos. Quaedvlieg (`quaedvlieg`, 30-12-2026, opgave Dave):** weergavenaam, volledige naam, geboren 6-11-1891 Gronsveld, overleden
  25-12-1921 Eckelrade (akte: gemeente Gronsveld), bronnen per gegeven; toelichting (nl/de/en): arts, reserveofficier van gezondheid
  2e klasse (1917), schoolarts Maastricht (1920), middenhalf en aanvoerder 1917-18, van Hercules, Zuidelijk elftal 26-5-1918, in 1918 en
  1919 aangekondigd bij MVV. Koppeling speler–akte gesloten via een keten van kranten (geen `koppeling`-vlag). Duels 1917-18 aangevuld met
  opstellingen, makers, rust en scheidsrechter: 16-9 en 23-9 (doelman Pennarts, nieuw; ook Baas nieuw), 14-10 (M. van Gasselt eruit: hij
  ontbrak volgens het verslag; Hellings naar genoemd), 28-10, 20-1-1918 (aanvoerder). 3-11-1918 MVV: aangekondigde opstelling ingevoerd.
  NOAD – VVV 10-8-1919: "Quavlieg" naar genoemd (niet vastgesteld dat hij het is).
- **Promotie-/degradatiecompetitie 1917 (30-12-2026, besluit Dave):** vier duels als `c: "P"`: VVV – MSV 3-1 (8-4), VVV – Helmond 3-2
  (22-4, was `V`), Vlissingen – VVV 0-4 (29-4, één bron), Helmond – VVV 1-1 (20-5, scheidsrechter Bomer), met opstelling, rust en
  scoreverloop uit de verslagen; eindstand (ook Vlissingen 3-9, in De Zuid-Willemsvaart leesbaar; doelpunten kloppen op 32-32) in de
  notitie, want een tweede stand bij een seizoen bestaat niet en `nacompetitie.json` rekent uit alle uitslagen. Vullinghs en Schmitz in
  genoemd. De 0-1 op 20-5 is van Beltjens (NVC; De Zuid-Willemsvaart noemt Breuers; besluit Dave 30-12-2026). Open: 29-4 de volgorde van de drie doelpunten na rust (2x Breuers, 1x Dielen) onbekend. De competitiestand 1916-17 (14 duels) blijft gelijk.
- **VVV – Helmond 0-2 (20-1-1924) en doelmannen uit verslagen (30-12-2026, besluit Dave):**
  - Competitieduel (2e klasse B) ingevoerd: thuis verloren, rust 0-1, scheidsrechter Van Eggelen; bronnen Limburger Koerier en
    Nieuwe Venlosche Courant 21-1-1924, Eindhovensch Dagblad 22-1-1924. Geen opstelling gevonden (ook niet in NVC/LK). Doelman Delsing →
    Joep Delsing Sr. De rechtsback heet Tieleman (ED) of Tilmans (LK): in genoemd. 0-2 C. Zeeuwen (89'). De 0-1 zonder maker en minuut:
    ED zegt C. Zeeuwen tien minuten voor rust, LK de rechtshalf twee minuten voor rust (voorgelegd aan Dave). Helmond-speler v.d. Reek
    zestien minuten voor tijd van het veld gestuurd (in de notitie). Eindstand 1923-24 (18 6 7 5, 23-20, 19 pt) is niet in strijd met
    de 7 bekende duels (2-1-4, 6-12), maar door 11 ontbrekende duels niet volledig te controleren.
  - Nieuwe regel in AFSPRAKEN (doelman uit een verslag geldt). Nagelopen en alsnog gekoppeld: Gudok – VVV 0-0 (9-5-1926, "Delsing in
    't V.V.V.-doel") → Joep Delsing Sr.; VVV – Patronaat 1-2 (8-1-1911, debuut nieuwe doelman Leenen) → Leenen.
- **Joep Delsing Sr. en Jr., doelmannen 1914-1923 en 1953-54 (30-12-2026, opdracht en besluiten Dave):**
  - Drie commits: 0c2bc18 (1953-54), cf8f981 (1914-1923), en deze (persoon en clubfuncties).
  - 1953-54: opstellingen en doelmannen van 25-5-1953 tot 19-6-1954, Joep Delsing in de duels van 9, 16 en 23 mei 1954, J.H. Delsing
    in vier duels van augustus/september 1953; nieuw oefenduel VVV – Borussia Mönchengladbach 1-6 (8-8-1954, seizoen 1954-1955, trainer
    Arend Koolen in `trainers`). `steeghs` samengevoegd met `harrie-steegh`.
  - 1914-1923: doelman Delsing gekoppeld aan `j-delsing` in 98 duels (83 officiële) van het eerste elftal (12-4-1914 t/m 3-6-1923), met de volledige
    opstellingen uit de kranten. Namen zonder voorletter die bij meer spelers passen (Van Gasselt, Schmitz, Deltrap, Paes, Heger, Vullinghs,
    de veldspeler Delsing vóór 1922-23) staan in `genoemd`. 19 nieuwe spelers (achternaam, zoals de krant). Bij 22-9-1918 en 2-1-1921 alleen de
    doelman (VVV speelde met invallers); bij 22-2-1920 alleen op achternaam gekoppeld (plaats voorletters in de scan onzeker).
  - Twaalf duels erbij (`V`, één bron): 12-9-1915 Helmond 3-2, 1-11-1915 Helmond-VVV 2-1, 19-3-1916 Garnizoen Venlo 4-2,
    19-5-1918 Blauw-Wit 1-4 (Philips-wedstrijden, toernooi), 18-8-1918 MVV 3-3 (bekerwedstrijden Heerlen, toernooi), 10-8-1919 NOAD 1-3,
    18-1-1920 Philips SV 1-1 (Philips-voetbalbeker, toernooi), 6-4-1920 Quick (N) 1-1, 15-8-1920 BV Altenessen 2-3,
    5-5-1921 Limburgsch elftal 6-1, 12-6-1921 Venloosch elftal 4-2, 20-8-1922 Eintracht Mönchengladbach 3-1.
  - `j-delsing` heet "Joep Delsing Sr." (schrijfwijzen J. Delsing, Jos. Delsing), `joep-delsing` "Joep Delsing Jr." (besluit Dave
    30-12-2026). "Joep Delsing" staat niet als schrijfwijze: het is een deel van beide weergavenamen (de test eist dat een schrijfwijze niet
    op de personenpagina staat) en zoeken vindt hem daardoor al. Sr.: bronnen overlijdensbericht LD 30-10-1959, DvNL 29-10-1959,
    bidprentje, NVC 4-2-1943 en 27-11-1931; `een_bron` weg; notitie zonder voorbehoud, LVB kort. Jr.: geboren 22-5-1931 Venlo volgens de
    dagtekening van de geboorteadvertentie (NVC 26-5-1931), `een_bron`. Beide: "waarschijnlijk vader/zoon; geen bron zegt het letterlijk".
  - Clubmens in `club.txt`: nieuwe regel "J. Delsing" (koppelt op ID aan de spelerspagina): secretaris 1922-23 en 1927-28, voorzitter
    1928-29 t/m 1936-37 (januari 1929 tot december 1936), erelid 1937-38, 1953-54 en 1954-55 (alleen de seizoenen waarin een bron
    hem zo noemt: september 1937, juli 1953, juli 1954; gezet na de vertaling door D).
- **Drost samengevoegd, Helmond 1914 ingevoerd (29-12-2026, besluiten Dave):**
  - Speler J. Drost en clubmens Jac. Drost (2e penningmeester juni 1914) zijn één persoon: `jac-drost`, weergavenaam "Jac. Drost"
    (roepnaam uit het VVV-bestuursbericht, Limburger Koerier 13-6-1914), fn Jacob Simon Maria, 1891–1935. De speler heet in `wedstrijden.json`
    nu "Jac. Drost"; personen_extra- en persoonsbronnen-record verhuisd van `j-drost` naar `jac-drost`; `j-drost` → `jac-drost` in
    `personen_samengevoegd.json` (regel in `personen_ids.tsv` ongewijzigd). Notities in personen_extra en club.txt: waarschijnlijk dezelfde
    man, geen bron noemt speler en penningmeester samen. Geen beeld verwees naar `j-drost`. Het gebroken been uit de beginjaren niet gekoppeld.
  - Helmond–VVV-combinatie 1-2 (22-3-1914, `V`, telt niet mee) ingevoerd: gemengd elftal van eerste- en tweede-elftalspelers (NVC 21-3 en
    24-3-1914). Opstelling zoals de krant: v. Dijck; "Kees" (onder genoemd), Berendsen; Mulders, Ebus, J. Ariaens; Soetekouw, Faessen,
    Breuers, Vink, Dielen. Makers en ruststand staan niet in de krant. Nieuwe ID's `mulders` en `j-ariaens`.
  - Officiële totalen: alleen de verhuizing van Drost (1 duel van `j-drost` naar `jac-drost`); alle anderen gelijk.
- **Vullinghs gesplitst en Buskes samengevoegd (29-12-2026, besluiten Dave):**
  - Nieuwe spelers Frans Vullinghs (`f-vullinghs`, Francis Joannes Leonard, Sevenum 7-12-1890 – Amsterdam 21-1-1946) en Alphons
    Vullinghs (`a-vullinghs`, Alphons Hendrik Hubert, Sevenum 10-11-1892 – Horst 24-11-1969). De akten en het bidprentje zijn zelf
    gecontroleerd; de notitie zegt "Koppeling waarschijnlijk". Roepnaam Frans uit NVC 2-3-1920.
  - F. alleen waar de krant de voorletter geeft: Union Düsseldorf 5-2-1911 (V), VVV–Willem II 12-10-1913 en NOAD–VVV 29-2-1920.
    Het verslag van 14-10-1913 slaat op het duel van 12-10: F. speelde spil, A. ontbrak juist ("V.V.V. mist ... A. Vullings").
    A. heeft dus geen duel met voorletter; hij staat zonder duel in de selectie 1913-1914 (`selectie_extra.json`, bron NVC 14-10-1913).
  - Al het andere blijft bij `vullinghs`, met de notitie dat niet vaststaat wie van de twee het was. Bij Velocitas–VVV 19-10-1913 staan
    twee keer "Vullings" (onder genoemd); waarschijnlijk de twee broers, maar er staat geen voorletter, dus niet gekoppeld.
  - Buskes: de speler heet in `wedstrijden.json` nu "Th. Buskes" en krijgt zo het ID van de clubmens (`th-buskes`), zoals bij Jan Tilmans
    en H. Paes. Theodorus Buskes is nu speler (4 duels in 1910-11, 1 officieel) en clubmens. `personen_extra`: fn, b, dd, bronnen (ook
    NVC 22-9-1914) en een notitie met het voorbehoud voor 1911. In `personen_ids.tsv` blijft `buskes` staan; daar hoort nu niemand meer bij.
  - `oprichting.json` noemt Th. Buskes zonder ID (o.a. LVB-secretaris ca. 1909 en speler in 1911-12 volgens het jubileumboek); niets
    gekoppeld en niets gewijzigd (bestand niet van B).
  - Totalen: vullinghs 7 → 5, f-vullinghs 2, th-buskes 1 (was buskes 1); alle andere gelijk.
- **Opstellingen ingevoerd (29-12-2026, vervolg geb45):** vijf duels uit de krant aangevuld in `wedstrijden.json` (opstelling, scoreverloop,
  makers, ruststand, bronnen); namen zonder voorletter die op meer spelers passen (twee Delsings, twee Deltraps, Lamberts, Paes) onder `genoemd`.
  - VVV–Willem II 1-1 (1-12-1918, NVC 3-12): 7 spelers + 4 genoemd; 0-1 na een kwartier, 1-1 Tilmans. Status nu bevestigd.
  - NOAD–VVV 1-1 (29-2-1920, NVC 2-3): 7 spelers + 4 genoemd (F. Vullinghs als `vullinghs`, niet gesplitst); 1-1 Martens (kopbal).
  - VVV–Longa 0-3 (30-9-1923): aangekondigde opstelling NVC 29-9 (8 spelers; doelman "Van Deuteborn" onzeker in de OCR, Paes en Delsing
    onder genoemd); makers Konings 10', Jansen 20', Pallandt (Nieuwe Tilburgsche Courant 1-10), scheidsrechter Mathyssen. Niet meer één bron.
  - VVV–Wilhelmina 0-2 (12-2-1928, `V`): aangekondigde opstelling NVC 11-2 (11), invaller Maquiné na rust voor Tilmans (NVC 13-2).
  - VVV–Helmond 2-1 (19-1-1930): aangekondigde opstelling NVC 16-1 (10; J. Heger als Jan Heger, K. Schluter onder genoemd want of hij
    C. Schlüter is staat niet vast); 1-0 na 10 minuten (maker in de kranten alleen "de middenvoor", niet ingevuld).
  - Nieuwe ID's: `h-lamberts`, `hovens`, `j-heynen`, `j-smeets`. Geen tegenspraak over VVV-makers.
  - **Niet ingevoerd:** de aangekondigde opstelling van 16-11-1913 hoort bij VVV II–MVV II (2e klasse, 4-2, Limburger Koerier 17-11-1913),
    niet bij het eerste; het eerste speelde op 23-11 bij MVV. Helmond I–VVV-combinatie 2-1 (22-3-1914) was een vriendschappelijk duel van
    een combinatie van eerste- en tweede-elftalspelers (NVC 21-3 en 24-3-1914): **voor Dave**, invoeren als `V` of niet?
- **Geboortedatums 45 spelers, personen (29-12-2026, antwoord op de prompt van Dave):** van 4 bewezen en 14 waarschijnlijk elke akte,
  elk bidprentje en het beslissende krantenstuk zelf gelezen (Open Archieven, Delpher); alles klopte met de aanlevering. Ingevoerd in
  `personen_extra.json` (fn, b, gp, dd/dj, dp, ds, bronnen) en per gegeven in `persoonsbronnen.json`:
  - bewezen (de bron noemt VVV): Hubertus Tax (1906 Simpelveld – 1940 Roermond), Wiep Holla (1906–1970), Toon Berendsen (1894 Bergen (L.) –
    nov. 1954 Rotterdam, `dj` 1954-11), Johannes Ebus (1890 Blerick – 1954 Venlo);
  - waarschijnlijk, met de vaste zin "Koppeling speler-akte waarschijnlijk, ..." en het voorbehoud: Wim Klarenbeek (20-11-1903; akte-index
    20-12), Johannes van de Perre, Hermanus Alberts (`dj` 1987: 5-4 of 4-5), Carel van Dijck (broer Henri), Wilhelm Dielen, Herman Vallen
    (vroege duels), Gerard Breuers, J. Delsing (Joseph Peter Antoon), Jac. Deltrap (broer Jan), Hendrik Leenen, Pierre Schatorjé, Wim
    Vijgenboom, Jacob Drost, Henri Laumen. Van de Perre, Leenen en Laumen hebben geen sterfdatum en krijgen `ovl` (110+).
  - Weergavenaam volgens de regel; oude vorm in `schrijfwijzen` (niet waar die al in de naam staat). Roepnaam alleen uit een bron die VVV
    noemt: Wim, Wiep, Toon, Herman, Jac. (Deltrap). Ebus heet Johannes: "Jean" uit de aanlevering staat niet in de gelezen krant (het
    overlijdensbericht geeft J. H. Th.). Drost heet Jacob: "Jac." komt uit een bericht zonder VVV.
  - Voorletter uit een VVV-opstelling als weergavenaam: Piet Ramakers (roepnaam, jubileum 1928), G. Peetjens, H. Faessen, A. de Lauwere,
    J. Martens, H. Staal, J. Stoot, S. v.d. Water, P. Tieleman. Broossens niet: "J. Broossens" staat alleen als atleet van S.V.V.
  - Twijfel en niet gevonden: geen datums; kandidaten in `docs/ONDERZOEK.md`.
  - Correctie (29-12-2026): de negen voorletternamen stonden wel in `personen_extra.json` maar niet in `data.json`, omdat B na de
    laatste bouw nog had gewijzigd (geen scriptfout). Opnieuw gebouwd; alle negen kloppen nu, totalen gelijk.
  - Spelerstotalen ongewijzigd (alleen leeftijden erbij); check 0 fouten, tests 781/781.
  - **Voor Dave:**
    - **J. Delsing:** volgens de regel wordt de weergavenaam "Joep Delsing", maar die naam heeft al `joep-delsing` (selectie 1953-54, een
      ander persoon). Weergavenaam nu "J. Delsing"; graag een besluit (bijv. "Joep Delsing (1896)").
    - **Drost:** speler `j-drost` en 2e penningmeester `jac-drost` (1914) niet gekoppeld: geen bron zegt dat de speler penningmeester was.
      Advies: open laten.
    - **Buskes:** niet ingevoerd. Nieuw: "Th. Buskes" staat op 22-9-1914 in een VVV-elftal (NVC). Advies: speler `buskes` samenvoegen met
      clubmens Theodorus Buskes (`th-buskes`); de Buskes van 1911 heeft geen voorletter, dus bij samenvoegen een voorbehoud in de notitie.
    - **Vullinghs:** het verslag van Willem II–VVV (NVC 14-10-1913) noemt F. en A. Vullings. Advies: twee spelers (F. = Francis, A. =
      Alphons, broers uit Sevenum), per duel volgens de voorletter; duels zonder voorletter bij F. (die staat in 1911 in de opstelling).
      Niet uitgevoerd.
- **Geboortedatums 45 spelers, wedstrijden (29-12-2026):** niets gewijzigd in `wedstrijden.json`.
  - `luther`: het Limburgsch Dagblad schrijft bij Bleijerheide 8-5-1927 "Luther" en op 30-5-1927 (OCR "lint-her") weer dezelfde
    naam, steeds als halfspeler tussen De Lauwere/Heger en Paes. De krant toont geen Schlüter (die was aanvaller); blijft Luther.
  - `meijer`: Roodborstjes 23-11-1924 (NVC 24-11: "scoort Meijer zeer fraai nummer drie") en RFC 19-4-1925 (NVC 20-4 "Meijer", Limburger
    Koerier 20-4 "Meyer", naast doelman Heger) noemen hem los van Heger. Geen verschrijving voor Heger; blijft Meijer.
  - **Opstellingen gevonden bij duels zonder (volledige) opstelling, nog niet ingevoerd (wacht op opdracht):**
    - Willem II–VVV 1-12-1918 (NVC 3-12-1918): Delsing; L. v. Gasselt, Schmitz; Lamberts, M. v. Gasselt, Delsing; Paes, Tilmans,
      Breuers, Hovens, Dielen.
    - NOAD–VVV 29-2-1920 (NVC 2-3-1920, met 10 man en invallers): Delsing; De Lauwere, Schmitz; Deltrap, F. Vullinghs, Delsing;
      Ramakers, Deltrap, Martens, Peetjens, Dielen.
    - VVV–Longa 30-9-1923 (NVC 29-9-1923, aangekondigd): Van Deuteborn (OCR, naam na te kijken), J. Tilmans, A. Schmitz, Jac. Deltrap,
      H. Lamberts, S. Heger, Paes, Klarenbeek, Mansfelders, Delsing, Spreeuwenberg; reserve Martens, v.d. Ven.
    - VVV–Wilhelmina 12-2-1928, erewedstrijd en afscheid van Tilmans (NVC 11-2-1928, aangekondigd; VVV-deel slecht gescand).
    - VVV–Helmond 19-1-1930 (NVC 16-1-1930, aangekondigd): J. Holla; J. Heynen, J. v.d. Perre; K. Schluter, S. Heger, P. Haenen;
      W. Vijgenboom, A. de Lauwere, J. Heger, H. v.d. Ven, J. Driessen.
    - VVV–Helmond (NVC 15-11-1913, aangekondigd voor zondag 16-11): Delsing; Soetekouw, L. v. Gasselt; Kersten, W. Janssen, W. Dielen;
      Bongaerts, J. Janssen, Breuers, Ariaens, J. Drost. In de data staat het eerstvolgende duel op 23-11-1913: datum nagaan.
    - Helmond–VVV-combinatie 1-2 (zondag 22-3-1914, NVC 24-3-1914): Van Dijck; "Kees", Berendsen; Mulders, J. Ebus, J. Ariaens;
      Soetekouw, Faessen, Breuers, Vink, Dielen. Dit duel staat niet in de data.
    - Limburger Koerier 16-9-1921 geeft het elftal voor het hele seizoen (geen duel).
- **Jan Tilmans (29-12-2026, besluit Dave "Maak er Jan van"):** `j-tilmans` heet nu Jan Tilmans (roepnaam uit het overlijdensbericht,
  Dagblad voor Noord-Limburg 17-6-1957); fn blijft Jean Henri Hubert Tilmans, ID gelijk, "J. Tilmans" en "Jean Tilmans" in `schrijfwijzen`,
  totalen ongewijzigd (geen koppeling met Sef Tilmans). Regel in AFSPRAKEN: een roepnaam uit een bron die VVV noemt gaat voor de eerste
  doopnaam. Ook clubmens in `club.txt` (regel "J. Tilmans", dus hetzelfde ID): technische commissie, bestuur en lid van verdienste (1953)
  alleen in de notitie, want het bericht geeft geen jaartallen; "technische commissie" en "lid van verdienste" hebben ook nog geen
  vertaling (zie *Klaar voor andere chat*, D).
  - De prompt om de geboortedatum van de 45 spelers zonder geboortedatum uit te zoeken ligt bij Dave; zij krijgen geen `ovl` (besluit
    Dave 29-12-2026).
- **René Pijnenburg (29-12-2026, opgave Dave: KNVB-competitie najaar 1954, na de fusie weg):** één gerichte ronde in Delpher (Dagblad voor
  Noord-Limburg en andere kranten, aug–dec 1954; Pijnenburg, Pijnenburgh, Pynenburg): geen VVV-opstelling of verslag met zijn naam (wel
  een Pijnenburg bij SSS, 24-10-1954, en niet-sportberichten). Geen duels ingevoerd; in `selectie_extra.json` de notitie "KNVB-deel najaar
  1954; opgave beheerder, krant nog te bevestigen". Zie *Klaar voor andere chat* (C).
- **Weergavenaam = voornaam (29-12-2026, besluit Dave "die H. blijft staan en niet de naam"):** regel in AFSPRAKEN (*Weergavenaam*).
  `personen_extra.json` `naam`: Henri Paes, Franciscus Paes, Jean Tilmans, Mathieu Delsing, Karel Brüll, Henri Pannemans, Leo
  Veroliemeulen, Simon Kueter, Karel Rouleaux en (clubmens) Theodorus Buskes. De oude vorm staat in `schrijfwijzen` (bij Veroliemeulen
  niet: die staat al in de naam). Script nagelopen op alle spelers en clubmensen met `fn`: verder alleen Luizinho en Marilia (blijven);
  Jan Idink was al goed. ID's gelijk, geen dubbele namen, alle spelerstotalen ongewijzigd; clubmensen blijven op hun eigen ID (de
  weergavenaam wordt pas aan het eind van de bouw gezet). "Voornaam nog onbekend" uit de notities van Kueter en Rouleaux gehaald.
  - **Jean Tilmans overleden 15-6-1957 Venlo:** het overlijdensbericht in het Dagblad voor Noord-Limburg van 17-6-1957 ("Jan Tilmans",
    zaterdagavond overleden, juist 60, oud-back van VVV, later technische commissie en bestuur, in 1953 lid van verdienste) is de eerste
    bron, Genealogie Online (stamboom) de tweede. Dit bericht noemt VVV, dus de koppeling met de akte is nu bevestigd. "Jan Tilmans" staat
    in `schrijfwijzen`. ~~Voor Dave: roepnaam Jan als weergavenaam?~~ Besluit Dave 29-12-2026: ja, zie hierboven.
- **Promotie 1925 compleet, toernooi 1923, Preussen (29-12-2026):** alles gelezen in Delpher.
  - Alliance–VVV 1-0 (26-4-1925, Roosendaal, promotie `P`): NVC en Limburger Koerier 28-4, Dagblad van Noord-Brabant en Limburgsch
    Dagblad 27-4-1925. Maker Schotsman uit een vrije trap (NVC: strafschop van ca. 25 m; minuut verschilt: 20' of vijf minuten voor rust,
    dus geen minuut). Onvolledige opstelling (6). Daarmee zijn alle zes promotieduels van 1925 ingevoerd (1-3-2, 7-11, gelijk aan de NVC).
  - VVV-bekertoernooi 12-8-1923 op De Kraal (`V`, toernooi): VVV–Lobberich 1-0 (v. d. Ven, als H. van de Ven) en finale VVV–TAC 2-1 n.v.
    (verlenging 2x7,5 min; 1-1 Spreeuwenberg). Datum uit de aankondiging (Limburger Koerier 10-8-1923), verslag Limburger Koerier 16-8-1923.
  - VVV–Preussen 2-0 (15-3-1925): tegenstander is Preussen (Duisburg) volgens de aankondiging in de NVC van 12-3-1925; de OCR van de Limburger
    Koerier leek op Düsseldorf. Gecorrigeerd.
  - Maker van de 1-0 bij VVV–Alliance 3-0 (7-6-1925) blijft open (besluit Dave 29-12-2026).
  - Nieuwe totalen: Ben Spreuwenberg 16 officiële duels (9 goals), Delsing 27, H. Pannemans 22, H. van de Ven 24, J. Tilmans 18,
    Van de Perre 25. Seizoen 1924-25 nu 12 amateurduels; de competitiestand verandert niet.
- **RFC Roermond–VVV 7-1 (10-5-1925) is promotieduel (besluit Dave 29-12-2026):** `c` V → P, competitie "Promotiecompetitie 1e klasse
  Zuid", plaats Roermond, notitie met de eindstand van de NVC van 8-6-1925 (zes duels, 1-3-2, 7-11). Invallers bij rust zoals in het
  verslag: Holla voor doelman A. Heger, K. Brüll voor Ben Spreuwenberg. Wedstrijd-ID ongewijzigd; de competitiestand 1924-25 verandert
  niet (alleen het amateurtotaal van het seizoen: 11 duels, 1 nederlaag erbij, oefenduels 5 → 4).
  - Nieuwe totalen (officiële amateurduels): Ben Spreuwenberg 15 (9 goals), A. Heger 23, H. van de Ven 23 (14 goals), Delsing 26,
    S. Heger 44, Van de Perre 24, J. Tilmans 17, C. Schlüter 8, Holla 21 (1 als invaller), K. Brüll 4 (1 als invaller).
  - ~~Nog open: Alliance–VVV 0-1 en de maker van de 1-0 bij VVV–Alliance 3-0~~: zie hierboven (Alliance–VVV 26-4-1925 ingevoerd; maker blijft open).
- **Afronding Spreeuwenberg (29-12-2026):** A. Schmitz en J. Deltrap staan nu in de opstellingen waar de kranten ze noemen (Schmitz:
  24-9-1922 en 29-4-1923; Deltrap ook 2-10-1921 en 22-6-1924): A. Schmitz 2 officiële duels, J. Deltrap 3 (plus de Zilveren Bal-finale
  1924). `schrijfwijzen` (alleen zoeken, vormen uit de notities): Grothausen ("J. Grothausen"), Ramaekers, Mansvelders, Lamberights
  ("J. Lamberights"), Grosveld ("Grosfeld", "Grosfeldt"). Bestandsnaam van het bidprentje uit de notitie van `grothausen` gehaald.
  RFC–VVV 10-5-1925: inmiddels promotieduel (zie boven).
  - **Test faalt (D):** `test_claude.js` "zonder duel: selectiekaart rene-pijnenburg"; de data klopt (`stats.json`: `zonder_duel` met bron
    in de selectie 1954-1955). Zie *Klaar voor andere chat* (D).
- **Ben Spreuwenberg, wedstrijden (29-12-2026, opdracht Spreeuwenberg):** alle artikelen zelf gelezen in Delpher; speeldatum uit de krant
  of afgeleid (staat in `datum_notitie`). `amateur/wedstrijden.json`:
  - Nieuw, officieel: VVV–Eindhoven 2 4-0 (28-9-1924, NVC), VVV–Roodborstjes 4-0 (23-11-1924, NVC), VVV–RFC Roermond 1-1 (19-4-1925,
    promotie, Limburger Koerier, volledige opstelling), VVV–Alliance 3-0 (7-6-1925, promotie; NVC, Limburger Koerier, Limburgsch Dagblad).
  - Nieuw, vriendschappelijk/toernooi (`V`): Zilveren Bal 1924, VVV–Eicken (Mönchengladbach) 1-0 (6-4-1924) en de finale VVV–NOAD 3-2
    (22-6-1924, `soort: toernooi`); VVV–Eindhoven 2-1 (11-5-1924, datum afgeleid), Eindhoven–VVV 2-4 (17-8-1924), VVV–Preussen (Duisburg)
    2-0 (15-3-1925; eerst als Düsseldorf ingevoerd, gecorrigeerd).
  - Aangevuld (scoreverloop, ruststand, opstelling, bron): TAC 29-10-1922, VOS 19-10-1924, Roodborstjes 22-2-1925, RFC 10-5-1925,
    Zaltbommel 7-3-1926, Gudok 14-3-1926; opstellingen DOSKO 2-10-1921 (verslag), 't Tweede 24-9-1922 (aangekondigd) en RFC 29-4-1923
    (Limburger Koerier 1-5-1923).
  - **Ben nu:** 14 officiële duels (was 2), 9 doelpunten; debuut DOSKO–VVV 2-10-1921 (17 jaar), laatste Gudok 14-3-1926. Plus 6 V-duels.
  - Nieuwe ID's (namen zoals in de krant): Peetjens (ook Peetjes), Meijer (ook Meyer), Rietman, Schampers, Staal, Stoot, Martens
    ('Mártens'), J. van Vlodrop.
  - **Heger:** doelman Heger is alleen A. Heger geworden waar het verslag hem als doelman naast de half S. Heger zet of "(doel)" schrijft;
    "Heger" in de voorhoede (1922-23, op de kampioensplaat alleen S. Heger: als S. Heger; 22-2-1925: onder genoemd). "Van Gasselt" zonder
    voorletter staat steeds onder genoemd; "L. v. Gasselt" (17-8-1924) is L. van Gasselt.
  - Niet ingevuld (besluit Dave 29-12-2026: open laten, beide namen in de notitie): de maker van de 1-0 tegen Alliance (7-6-1925): Limburger Koerier zegt Spreuwenberg, NVC zegt Delsing.
  - ~~**Voor Dave: RFC–VVV 7-1 (10-5-1925) is een promotieduel.** Advies: `c` van V naar P. Bewijs: de NVC noemt het VVV's laatste kans;
    de eindstand van de promotiecompetitie (NVC 8-6-1925) geeft VVV 6 duels, 1-3-2, 7-11. Met 1-1, 1-1, 1-1, 1-7 en 3-0 ontbreekt dan
    alleen een nederlaag 0-1 tegen Alliance (uit; datum nog niet gevonden).~~ Besluit Dave 29-12-2026: promotieduel, `c` is nu P (zie boven).
  - Niet ingevoerd: TAC-toernooi augustus 1923 (finale VVV–TAC 2-1 na verlenging, gelijkmaker Spreeuwenberg; speeldatum onzeker) en de
    duels van VVV 2 (1920-21).
  - A. Schmitz en J. Deltrap staan in de opstellingen van 1921-1924 nu onder `genoemd`, zie *Klaar voor andere chat* (C/D).
- **Ben Spreuwenberg, persoonsgegevens (29-12-2026, besluit Dave):** `spreeuwenberg` heet nu Ben Spreuwenberg (officiële spelling; de
  kranten en de kampioensplaat schrijven Spreeuwenberg; het id blijft). Volledige naam Bernard Johan Maria Simon Spreuwenberg,
  * 8-2-1904 Venlo (geboorteakte), † 6-6-1989 Venlo (bidprentje Gemeentearchief Venlo), beide zelf gelezen via Open Archieven;
  `persoonsbronnen.json`, `pos_fix` linksbuiten (A). Notitie: koppeling waarschijnlijk, niet letterlijk bewezen; familieband; onderwijzer
  (één zin); in 1953 door VVV onderscheiden. Geen gegevens van ouders of echtgenote.
  - **Zoeken op "Spreeuwenberg" vindt hem niet meer:** de zoekfunctie kijkt alleen naar `n` en `bijn`. Zie *Klaar voor andere chat* (C/D).
  - Afwijking van de opgave: het examenbericht van 31-7-1934 (hoofdakte) noemt "J. M. S. Spreeuwenberg", niet B. J. M. S.; waarschijnlijk
    een zetfout, maar daarom niet als bron opgenomen.
  - Buskes: speler `buskes` (één duel, 1910-11, alleen achternaam) en bestuurder Th. Buskes (`th-buskes`) zijn niet samengevoegd. Advies aan
    Dave: wel samenvoegen is verdedigbaar (het jubileumboek noemt "Th. Buskes" in het eerste NVB-elftal 1911-12, en de bestuurder was toen 20),
    maar geen bron noemt speler en secretaris samen. Of de LVB-secretaris van ca. 1909 (18 jaar) dezelfde was, is niet bewezen.
- **1925-26 aangevuld (29-12-2026, knipsel Dave):** Longa–VVV 4-3 (11-10-1925, uit), bronnen Tilburgsche Courant 12-10-1925 (het
  knipsel), Nieuwe Tilburgsche Courant 12-10 en Nieuwe Venlosche Courant 13-10-1925, alle drie gelezen; ruststand 3-1. Onvolledige
  opstelling (9): A. Heger (doelman, "Heger"), Van de Perre, Karel Paes, K. Brüll, H. Pannemans, H. van de Ven, C. Schlüter, Klarenbeek
  en Joe van Gasselt (nieuw ID). Ook Gudok–VVV 0-0 (9-5-1926, uit; Tilburgsche Courant en NTC 10-5-1926), doelman Delsing onder `genoemd`.
  `spreeuwenberg` heet nu Ben Spreeuwenberg (Tilburgsche Courant 12-10-1925).
  - VVV-makers volgens de Tilburgsche Courant (besluit Dave 29-12-2026): 1-1 en 4-2 C. Schlüter, 4-3 Klarenbeek (alleen die krant);
    varianten van NTC en NVC in de notitie.
  - **Voor Dave:** Joe van Gasselt is een nieuw ID (`joe-van-gasselt`). Mogelijk dezelfde als M. ("Jeu") van Gasselt (1918) of als
    J van Gasselt (bestuur 1962-63); niet gekoppeld.
  - VVV–Helmond 3-0 (18-10-1925) ingevoerd: Limburger Koerier en Nieuwe Venlosche Courant 19-10-1925; 1-0 H. van de Ven, 2-0 Klarenbeek
    (alleen Limburger Koerier noemt de maker), 3-0 eigen doelpunt; onvolledige opstelling (8). Nu 11 competitieduels.
  - Nog ontbrekend na één zoekronde (Delpher, okt 1925 – mei 1926): Longa thuis, VOS thuis, TSV thuis en uit, Zaltbommel uit.
- **Waarschijnlijke levensdata (29-12-2026, opgave Dave):** alle akten en bidprentjes zelf gelezen via Open Archieven; data en plaatsen
  gelijk aan de opgave. `personen_extra.json` + `persoonsbronnen.json`, `een_bron`, vaste notitie (koppeling niet rechtstreeks bewezen):
  Idink, Kueter (Simon; site blijft S. Kueter), Jo van Elswijck, Veroliemeulen, H. Paes, K. Brüll (overleden Sittard), Rouleaux
  (Karel; site blijft C. Rouleaux), en alleen geboorte bij Karel Paes, Fr. Paes, M. Delsing, H. Pannemans en J. Tilmans ("Overlijden
  niet gevonden"). Bij H. Paes geen overlijdensplaats: het bidprentje noemt er geen. Weergavenamen niet gewijzigd.
  - ~~**Klaar voor andere chat (C/D):** de vijf zonder sterfdatum (geboren 1890-1902) gelden als levend. Op de personenpagina komt
    geen leeftijd, maar `week.json` → `jarigen`/`jarigen_nu` geeft ze bij hun verjaardag zonder `overleden`, en de site toont dan
    "{jaren} jaar" (bijv. 136 jaar voor Fr. Paes). Voorstel: geen leeftijd (of geen vermelding) bij wie meer dan bijv. 110 jaar zou
    worden en geen sterfdatum heeft.~~ (gedaan door C, 29-12-2026: 110+ zonder sterfdatum krijgt `overleden: true` in `week.json`;
    D hoeft niets te doen, `jarigenBlok` toont dan geen leeftijd)
- Boy Joosten (`joosten`): `dd` 1994-11-15, bron "Bidprentje" voor geboorte- en sterfdatum (opgave Dave 29-12-2026; Wikipedia blijft
  tweede bron bij de geboortedatum). Het bidprentje zelf hebben wij niet gezien; vindplaats, volledige naam en plaatsen ontbreken.
- Rütt van der Horst (`v-d-horst`, besluit Dave 29-12-2026): `dj` "1976-05", `dp` Amsterdam, bron en `ds` Het Parool 20-5-1976
  (Burgerlijke stand Amsterdam, nagelezen: onder Overleden "Rudolf van der Horst, m."). Koppeling aannemelijk, niet bewezen.
  - **Open: overlijdensakte nakijken** (Stadsarchief Amsterdam, archief 5009, akten 1976 openbaar vanaf 2027): geboren 25-1-1916
    Blerick/Maasbree moet kloppen; daarna `dj` door `dd` vervangen. Niet de Rudolf van der Horst die op 6-10-1983 in Nijmegen overleed (geb. 1935).
- Beb Bakhuijs (`beb-bakhuys`, opdracht Dave 29-12-2026): weergavenaam "Beb Bakhuijs", Elisa Hendrik Bakhuijs, 16-4-1909 Pekalongan –
  7-7-1982 Den Haag, aanvaller. Bronnen: Wikipedia en het geboortebericht in De Locomotief 21-4-1909 (nagelezen: zoon Bakhuys,
  Pekalongan 16 april 1909). Overlijden alleen volgens Wikipedia. Opstellingen ("Bakhuys") blijven aan hetzelfde id hangen.
  Geen bijnaam gebruikt (opdracht); zoeken op "Bakhuys" vindt hem weer (ij = y bij zoeken, D 29-12-2026).
- Seizoen 1934-1935 aangevuld (opdracht Dave 29-12-2026): opstellingen bij RFC thuis 7-10, VOS uit 14-10, Picus uit 11-11,
  Helmond uit 25-11 (nieuwe bron De Zuid-Willemsvaart 26-11-1934), Picus thuis 9-12-1934 en Helmond thuis 24-3-1935, plus het
  oefenduel VVV–Theole 3-1 (26-8-1934). Nu hebben 10 van de 17 competitieduels een opstelling. Van der Horst viel op 7-10-1934 in
  voor Van Elswijck (80e minuut). Gaal (11-11, 25-11, 24-3) staat onder `genoemd`, niet gekoppeld aan de speler Gaal van 1939-1942.
  - Nog zonder opstelling, niet gegokt: WSC uit 30-9-1934, De Valk thuis 18-11-1934, RFC uit 16-12-1934, Hero uit 30-12-1934,
    De Valk uit 20-1-1935, Tegelen uit 24-2-1935, Wilhelmina uit 17-3-1935.
  - Niet ingevoerd: een "v. d. Horst" in het Nedinsco-elftal (Nieuwe Venlosche Courant 3-5-1935 en 24-7-1935). Niet bewezen dat
    het Rütt van der Horst is.
  - Doelman tegen Theole blijft A. Heger (besluit Dave 29-12-2026): de krant schrijft alleen "Heger (doel)"; aannemelijk, niet bewezen.
- Van Gasselt (29-12-2026, opdracht Dave): `chr-van-gasselt` = Chrit van Gasselt (Willem Christiaan, 10-10-1890 – 22-4-1970 Venlo),
  `h-van-gasselt` = Henri van Gasselt (Henri Marie, 22-12-1894 – 3-7-1948 Venlo), `l-van-gasselt` = Leo van Gasselt (Leonard Marie Henri,
  21-12-1894 – 17-8-1968 Venlo, bijnaam Lei), zoals aangeleverd. Krantentitels via Delpher bevestigd: Limburgsch Dagblad 19-10-1955,
  Dagblad voor Noord-Limburg 5-7-1948, Nieuwe Venlosche Courant 4-11-1932 en 31-12-1920. Nagelezen: de vijf krantenbronnen en de
  geboorteakte van Henri (Open Archieven). Niet nagelezen (archief.venlo.nl niet bereikbaar): de akten van Chrit en Leo, de
  overlijdensakten en de bidprentjesindex. Geen wedstrijden of opstellingen gewijzigd; `v-gasselt` en `j-van-gasselt` niet gekoppeld.
  - **Open, voor Dave: M. van Gasselt** (`m-van-gasselt`, leeg gelaten). Twee kandidaten: Jacob Mathijs "Tjeu", Venlo 22-09-1893 –
    15-05-1964, broer van Chrit en Henri (voorkeur); Antonius Johannes Mathijs "Mathieu", Venlo 13-10-1887 – 25-09-1960, broer van
    Leo. Mathieu Jacques Hubert (1894-1918) valt af: M. ("Jeu") speelde in december 1918 nog. De M. van Gasselt die in 1903 voorzitter
    was, is niet vanzelf dezelfde als de speler.
  - **Open: bidprentjes nog nakijken** zodra het gemeentearchief ze weer toont: Chrit node 203342, Henri 203318, Leo 203332.
  - Opgevallen: de rouwadvertentie van 4-11-1932 noemt ook een Henri en een Mathieu van Gasselt onder de kinderen (dus neven van onze
    Henri). En de opstelling van 31-12-1920 noemt naast "Lei van Gasselt" een "Dr. ... M. v. Gasselt" (OCR onduidelijk; mogelijk
    H. M., de veearts). Niets mee gedaan.
- Namenronde 2 (29-12-2026, opdracht Dave; overschrijvingslijsten in [`KNVB-OVERSCHRIJVINGEN.md`](KNVB-OVERSCHRIJVINGEN.md), 36 regels over VVV):
  - `schreurs` → **Bèr Schreurs**, geb. 18-9-1920 (Wikipedia 1949/50 en 1950/51, één bron). De VVV-opstellingen van 1938-1951 schrijven
    steeds "L. Schreurs" (back). H. Schreurs is Heini (geb. 1929, `heini-schreurs`), een andere speler.
    **Voor Dave:** de Schreurs van 1937-38 (o.a. invaller-midvoor met twee doelpunten, PSV 21-8-1937) kan een ander zijn: Bèr was toen 16
    en "L." staat er pas vanaf februari 1938. En het doelpunt "H Schreurs" (voetbalarchieven.nl) bij Kerkrade–VVV 18-9-1949 is
    waarschijnlijk van Heini; niet omgezet.
  - `backus` → **Karel Backus**, geb. 31-3-1924 (Wikipedia 1949/50 en 1950/51). Alle VVV-opstellingen van 1942-1953 schrijven "K. Backus"
    (ook het duel van 1943), het Limburgsch Dagblad van 4-4-1950 "Karel Backus". Sjeng Backus (1916) komt in deze duels niet voor.
  - Voorletter uit een bron bij VVV: Rouleaux → C. Rouleaux (eerste elftal 1942-1944), Alberts → H. Alberts (overschrijving
    VVV–ESV 1936, H.H.J.), Heidens → H. Heidens (overschrijving Hamborn–VVV 1928).
  - `huys` → **P. Huys** (besluit Dave 29-12-2026): P. J. Huijs vroeg in december 1935 overschrijving van Tegelen naar VVV
    (Limburger Koerier 2-12-1935); "Pr. Huijs" bij de VVV-reserves (NVC 13-11-1942). In 1943 staat één keer "T. Huys".
  - **Voorstel (niet ingevoerd):** `everaerts`: P. Everaerts speelde in
    1936 bij SVB en VVV-bronnen geven geen voorletter.
  - Heger: de S. Heger van 1938-39 (WSC 22-1-1939) is volgens de NVC "de oude Heger", dus Simon. "J. Heger" bij BVV 17-11-1946 is een
    back en de krant geeft geen voornaam; Jan of Sef blijft open.
  - Nog zonder voornaam: 45 met alleen voorletters, 53 met alleen een achternaam.
- Strafschoppenseries toernooiduels (29-12-2026, opdracht Dave), veld `pen` [VVV, tegenstander]:
  - 24-8-1947 Feijenoord 2-2 (Zilveren Bal): pen 3-2. Het Binnenhof 25-8-1947: Feijenoord begon, Brandes miste, Rijshouwer en
    Steenbergen scoorden; VVV drie uit drie (ook De Tijd en de Bredasche Courant).
  - 18-4-1949 Enschede 0-0 (Zilveren Steen, halve finale): pen 4-3, de derde serie van vijf; de eerste was 4-4, de tweede ook gelijk
    (DvNL 19-4-1949). Uitleg in de notitie.
  - 9-7-1949 DOS 3-3 (Barneveld): pen 3-0; Brinkman stopte de eerste van DOS (DvNL 11-7-1949). Carlier 1-0 en 2-0, Klaassens 3-3,
    ruststand 1-0; Brinkman, Carlier en Klaassens bij de spelers.
  - 21-8-1949 Enschede 1-1 (Zilveren Bal): pen 2-0 (DvNL 22-8-1949). Opstelling uit De Maasbode 22-8-1949, Sampers na rust voor
    Holthuijsen, 0-1 Moddejonge sr. (7'), 1-1 Nass uit een pass van Backus, ruststand 0-1. Doelman Simons was een 'nieuweling' (niet
    M. Simons) en staat met Heger (geen voorletter) in genoemd. **Voor Dave:** wie was deze Simons?
  - Nagelopen: de andere gelijke toernooiduels hebben een serie (Sparta 1948, Heracles 1952) of geen serie nodig: Venlo-beker
    VOS 16-8-1936 (competitievorm) en de Simons-toernooifinale tegen Juliana 8-8-1953 (later opnieuw gespeeld).
- Andreas (Drees) Heger (29-12-2026, besluit Dave "ja voer drees in"): `a-heger` heet nu Andreas Heger, fn Andreas Lambertus Heger,
  14-1-1902 – 22-11-1978 Venlo (akte en bidprentje op Open Archieven gecontroleerd), positie K, bijnaam "Drees" (bidprentje).
  Bronnen: geboorteakte, bidprentje, familiebericht NVC 8-7-1933. Koppeling speler-akte waarschijnlijk, niet rechtstreeks bewezen.
- Namenronde 1 (29-12-2026, opdracht Dave "spelers met alleen een letter"):
  - Voorletter uit VVV-opstellingen in Delpher als weergavenaam (`personen_extra`, één bron per krant): Weber → M. Weber, Tax → H. Tax,
    Jans → M. Jans, Simons → M. Simons, Grosveld → J. Grosveld, Tusveld → W. Tusveld, Kueter → S. Kueter, Pleunis → P. Pleunis,
    Gaal → H. Gaal, Kluitenberg → J. Kluitenberg. Geen voornamen, geen levensdata, niets samengevoegd.
  - **Voorstellen voor Dave (niet ingevoerd):**
    - `schreurs` → "L. Schreurs": NVC 1940, 1942 (2x), 1943 en 1951, en een foto uit 1949 met "Bèr". Maar voetbalarchieven.nl heeft
      "H Schreurs" (1949), en de reeks 1937-1951 kan uit twee mannen bestaan.
    - `backus` → "K. Backus" (Karel, 31-3-1924): K. Backus staat ook in de reserves-opstelling van de NVC van 13-11-1942
      (ddd:010309726:mpeg21:a0078), en in 1951 en 1953. Sjeng Backus (1916, bidprentje met VVV) zit in de weg.
    - `rouleaux`: C. Rouleaux (NVC 5-9-1942, eerste elftal) en J. Rouleaux (reserves, NVC 13-11-1942).
    - `huys`: Pr. Huijs (reserves, 1942) en T. Huys (1943); bij Tegelen speelden ook een H. en een P. Huys.
    - `everaerts`: P. Everaerts speelde in juli 1936 nog bij SVB (Limburger Koerier en NVC 18-7-1936). Er is geen VVV-bron met een
      voorletter.
    - Niet dezelfde: J. Tilmans (1926-27) en Sef Tilmans (geb. 1928); Vallen (1922-28) en Piet Vallen (geb. 1915). L. Driessen en
      Driessen: onbekend.
  - Nog zonder voornaam in data.json: 43 met alleen voorletters, 58 met alleen een achternaam.
- Simon Heger, Deckers, SVB 1942 en Henk (29-12-2026, opdracht Dave):
  - `s-heger` heeft nu de weergavenaam Simon Heger (fn Jan Simon Heger, akte); "Mondje" staat alleen als bijnaam in de notitie.
    Familiebericht NVC 8-7-1933 (roepnaam Simon) erbij als bron. In mijn eigen spelersnotities is "ingevoerd als S. Heger" nu
    "Simon Heger"; opstellingen en krantencitaten met "S. Heger" zijn gebleven.
  - `a-de-meulemeester`: fn is nu "A.A.H. de Meulemeester" (Gazet van Limburg 13-3-1950 als bron erbij; A.A. in de overschrijving
    van 1951). Het bidprentje noemt alleen "Henk"; een geboorteakte van 1928 is nog niet openbaar. Doopnamen dus nog onbekend.
  - Leen/Leon Deckers: niet hernoemd. Hij had maar 3 officiële duels omdat de verslagen hem wel noemden ("spil Deckers"), maar hij
    nooit was ingevuld. Nu toegevoegd aan 23 officiële duels uit verslagen of aankondigingen (1948-1952): 26 officiële duels in
    totaal. "Deckers" in `genoemd` bij 2-1-1949 en 10-9-1950 is nu Leen Deckers (DvNL 9-9-1950: "Leon Deckers" als spil).
    Hij ontbrak volgens de kranten op 12-12-1948, 4-9-1949, 5-3-1950 en 2-4-1950. Een doopnaam vond ik niet: de zoekpagina van
    Open Archieven werkt niet zonder JavaScript. Advies blijft: Leon (Dagblad voor Noord-Limburg 2-11-1948, 3-4-1950, 15-6-1950,
    4-9-1950, 9-9-1950, 14-9-1950 en 8-12-1951).
  - VVV–SVB 6-4-1942: de Limburger Koerier van 8-4-1942 erbij. Volgens dat verslag en de NVC van 7-4 scoorde Tusveld de 1-0 en de 2-0.
    Het fotobijschrift in de NVC van 8-4 geeft het winnende doelpunt aan Th. Holthuysen. De Zuid-Willemsvaart, de Noordbrabantsche
    courant en De Tijd geven alleen de uitslag. De tegenspraak staat in de notitie; het scoreverloop is niet veranderd.
  - BVV–VVV 12-10-1952: de zin "Verschil voorgelegd aan Dave" is uit de notitie gehaald. Het punt voor Dave hieronder blijft open.
  - `piet-gubbels`: de bestandsnaam is uit de notitie gehaald.
- Henk de Meulemeester (29-12-2026, opdracht Dave, delen 1, 2, 4 en 5; deel 3 Cor is voor A):
  - `a-de-meulemeester` heeft nu de weergavenaam Henk de Meulemeester: 10-2-1928 – 4-6-2010 Venlo (bidprentje op Open Archieven gecontroleerd).
    De voorletters A.A.H. staan in de notitie, samen met broer Cor. `henk-de-meulemeester` in de tsv is niet aangeraakt.
  - Duels gekoppeld:
    - Uit verslagen: 16-3-1952 Emma (2-2, debuut als 'nieuweling'), 14-4-1952 Fortuna, 20-4-1952 Xerxes (1-2), 12-10-1952 BVV (1-1),
      12-4-1953 Brabantia (3-2) en 14-5-1953 Fortuna.
    - Uit aankondigingen: 27-4-1952 Hermes, 2-11-1952 Brabantia, 22-2-1953 Theole, 8-3-1953 Juliana, 15-11-1953 Heracles en
      26-9-1954 BVV (KNVB). De andere eenduidige spelers uit die opstellingen zijn ook ingevuld.
    - Selectie 1953-54 via `selectie_extra` (alleen een oefenduel).
  - Nu 10 officiële duels en 4 doelpunten; debuut 16-3-1952, laatste duel 26-9-1954.
  - Vergelijking met Wikipedia: 1951/52 bij ons 3 duels en 2 goals (Wikipedia 5 en 2); 1952/53 5 duels en 2 goals (Wikipedia 11 en 2);
    1954/55 2 duels en 0 goals (gelijk). Niet aangevuld op grond van alleen de totalen.
  - **Voor Dave, BVV–VVV 12-10-1952 (1-1):** Het Huisgezin ("Het leek ongevaarlijk omdat De Meulemeester ... een hard schot loste")
    en Het Parool ("Meulemeester schoot hard langs Saris (1—1)") tegenover de doelpuntenlijst van het Limburgsch Dagblad ("60e min.
    Nass 1 1"). Advies: De Meulemeester (twee verslagen tegen één lijst). Ingevoerd staat De Meulemeester, met het verschil in de notitie.
- Gubbels en Deckers 1951 (29-12-2026, knipsel uit het Dagblad voor Noord-Limburg van 8-12-1951, ook in Delpher):
  - NEC–VVV 4-11-1951: verslag De Tijd erbij; Gubbels, Tilmans, Sijbers en Carlier ingevuld (Verberk staat in genoemd), ruststand 1-0.
    De Tijd geeft de 1-1 aan Van Rhee in de 57e minuut, Het Huisgezin aan Nass. Het knipsel schrijft "V.V.V.—N.E.C.", maar dit
    uitduel was het enige tegen NEC.
  - VVV–Maurits 9-12-1951: Leen Deckers als invaller-spil (aankondiging plus Gazet van Limburg 10-12: "invaller-spil Deckers"), samen
    met de andere spelers uit de verslagen; ruststand 0-0; minuut van de 0-2.
  - `piet-gubbels`: "Pierre" en "P. H. Gubbels" (KNVB-overschrijving van Irene, 1951) staan in de notitie. Niets wijst op een andere
    persoon.
  - **Leen of Leon Deckers (advies voor Dave):** in Delpher met VVV erbij staat "Leon Deckers" 7 keer (1948-1951) en "Leen Deckers" 1
    keer (aankondiging 4-9-1948). Advies: Leon. Niet hernoemd (zie boven: nu 26 officiële duels).
- Holthuysen (29-12-2026, besluit Dave "voer Jeu en Thei in"; het eerdere "nog niet samenvoegen" vervalt voor hen):
  - Personen:
    - `holthuysen` is Thei Holthuysen: Theodorus Hubertus, 12-12-1911 – 17-3-1992 Venlo. Koppeling speler-akte waarschijnlijk.
    - Nieuw id `jeu-holthuijsen` voor Jeu Holthuijsen: Mathijs Hubertus Hendrikus, 8-1-1918 Venlo – 6-7-2004 Maastricht.
    - Akten en bidprentjes zijn op Open Archieven gecontroleerd. `jan-holthuysen` blijft in de tsv staan maar heeft geen duels meer
      (het duel van 2-10-1949 staat nu bij Jeu).
  - Duels:
    - Uit de onderzoekslijst (208 data) gekoppeld: alleen Thei 87, alleen Jeu 89, beiden 26.
    - Niet gekoppeld, want aangekondigd maar volgens het verslag niet gespeeld: 2-6-1940 Jeu, 28-7-1940 Jeu ("beide backs Simons en
      Holthuysen ontbraken"), 10-11-1940 beiden, 16-8-1942 Jeu.
    - Doelpunten: alle bestaande Holthuysen-makers van 1937-39 gaan naar Thei; de 5-0 tegen Brabantia op 12-9-1948 gaat naar Jeu.
  - Controle: de gescande tekst van alle 81 twijfeldata (beide spelers, geen voorletter in 1939-43, alleen een aankondiging) is gelezen,
    plus een steekproef van 34 overige regels. Alles klopt. Bij 1937-09-12, 1937-12-19 en 1938-01-16 staat de eerste treffer in de
    SVB-opstelling (M. Holthuijzen als spil van SVB), maar het VVV-verslag op dezelfde pagina noemt Thei.
  - SVB–VVV 4-4-1943: "in doel" is weg. Jeu speelde als verdediger; het verslag noemt geen VVV-keeper en spreekt van een massaal publiek.
  - Voor Dave:
    - Bij VVV–SVB 6-4-1942 noemt een fotobijschrift (NVC 8-4-1942) het winnende doelpunt van Th. Holthuysen, maar volgens het verslag
      maakte Tusveld de 1-0 en de 2-0. Het scoreverloop volgt het verslag.
    - De lijst heeft 21-5-1939, 23-7-1939 en 14-7-1940; wij hebben 20-5-1939 Longa, 22-7-1939 VOS/Tegelen en 13-7-1940 Helmond. Mogelijk
      hetzelfde duel met een andere datum; nog niet gewijzigd.
    - Niet bij ons: 19-11-1939, 26-1-1941 en 3-5-1942 (Thei maakte daar volgens het verslag de voorzet voor de 1-0 van Kliphuis).
    - In de verslagen van 1940-43 staan doelpunten van Holthuysen die bij ons nog geen maker hebben, bijv. 6-10-1940, 13-10-1940 en
      2-3-1941. Die zijn niet ingevoerd.
  - Uit de onderzoekslijst zijn geen andere spelers uit de volledige opstellingen overgenomen.
- Herstel Hegers (29-12-2026, op verzoek): `a-heger` staat weer uit `personen_extra.json`: een record zonder bron laat de bouw niet toe. Krantenbronnen bij Heger, Holthuysen en Van der Horst hebben nu de datum in de naam, zodat de site geen
  dubbele "Nieuwe Venlosche Courant" meer toont.
- Hegers (29-12-2026, opdracht Dave). Akten en bidprentjes op Open Archieven gecontroleerd; de data kloppen. Elke notitie zegt
  "Koppeling speler-akte waarschijnlijk, niet rechtstreeks bewezen." Weergavenamen en duels zijn niet gewijzigd, en er is niemand samengevoegd.
  - `s-heger` = Jan Simon Heger (26-4-1903 – 20-1-1969 Venlo), roepnaam Mondje. Het afscheid tegen PSV op 15-8-1937 na 19 jaar staat
    in Mooi Limburg van 21-8-1937; in november 1937 viel hij nog in. "Gebr. Heger, Mondje of Jan" staat in de NVC van 21-1-1935.
  - `jan-heger` = Johannes Bernardus Hubertus Heger (5-10-1909 – 1-10-1991 Venlo).
  - `sef-heger` = Joseph Hubertus Heger (18-10-1919 Venlo – 6-4-1986 Sevenum). Het fotobijschrift "Sef Heger" staat in Mooi Limburg van
    6-4-1940. De notitie noemt de neef als andere kandidaat.
  - Een familiebericht in de NVC van 8-7-1933 noemt Andries, Simon, Jean en Jos. Heger als broers. Het staat als bron vermeld; namen van
    ouders staan nergens in de repo.
  - Open, voor Dave: S. Heger speelt in onze data nog tot 1939, maar Mondje nam in 1937 afscheid. De S. Heger van 1938-39 kan Sef
    zijn. Welke Heger in januari 1928 naar Staatsmijn Emma ging, zegt de krant (Limburger Koerier 30-1-1928) niet. Of Wiel familie
    is van Willy, is niet gevonden (alleen 2 treffers, IVO 1969 en Venlosche Boys 1990, niet doorgelezen).
  - Weergavenaam: besluit Dave 29-12-2026 is "Simon Heger" (de opgezochte naam); Mondje is alleen een bijnaam. Uitgevoerd.
- Rütt van der Horst (`v-d-horst`, 29-12-2026, opdracht Dave; gescande tekst van alle kranten gelezen):
  - Persoon: weergavenaam Rütt van der Horst (roepnaam uit Mooi Limburg 1-1-1938), volledige naam Rudolf van der Horst, geboren
    25-1-1916 in Blerick (geboorteakte gecontroleerd), positie M (spil). De notitie noemt de Limburgse elftallen (geen VVV-duels),
    SVB in 1944 en "overlijden nog niet bewezen" (akte 1976, openbaar 2027).
  - Hij staat er nu in 12 extra officiële duels: 59 officieel, 4 doelpunten. Zijn eerste doelpunt is nu 25-10-1936 (De Baronie). De
    strafschop 2-2 bij Wilhelmina 13-12-1936 staat in twee kranten.
  - Bij de duels uit de opdracht zijn ook de andere spelers ingevuld die eenduidig bij één persoon horen; de rest staat in `genoemd`.
    Waar het verslag het hele scoreverloop gaf, staat het er nu in: 9-2-1936, 20-9-1936, 8-11-1936, 13-12-1936, 25-4-1937,
    6-4-1942, 12-4-1942, 30-8-1942 en 6-9-1942.
  - VVV–SVB stond op 5-4-1942, maar werd op Tweede Paasdag 6-4-1942 gespeeld: datum gecorrigeerd. Het duel van 11-1-1942 tegen SVB
    ging niet door (blijft `uitslag ontbreekt`); de NVC van 12-1-1942 noemt het nog als te spelen.
  - VVV–LONGA 12-4-1942 (huldiging): uitslag 1-2 uit de NVC van 13-4-1942, met de opstelling volgens het verslag.
  - Juliana 27-6-1937 niet aangevuld: volgens het verslag speelde Jans in de middenlinie, dus de aangekondigde halflinie klopt niet.
  - Voorletters alleen vastgelegd, niets omgehangen: M. en Th. Holthuijzen (1942-43), G. Brinkman (3-10-1943), J. Lamberights,
    Th. van Roij, P. van Oijen en J. Heger (1943) staan in de opstellingsnotities en in `genoemd`.
- Wikipedia 1948/49-1953/54 ingevoerd (besluit Dave 29-12-2026, "voer in uit wiki, als wij al uitslag hebben check welke bron"):
  - 39 ontbrekende duels ingevoerd als oefenduel (c V, één bron: de Wikipedia-seizoenspagina, `een_bron`), met de bestaande
    clubnamen. Zilveren Bal Sparta 22-8-1948 (3-3, strafschoppen 1-2) en Heracles 17-8-1952 (1-1, strafschoppen 0-3) als
    toernooiduel met duur 60. Geen plaats ingevuld, want Wikipedia geeft die niet.
  - De vier duels die binnen drie dagen van een ander duel vallen: Wikipedia noemt dat andere duel steeds apart, dus het zijn
    verschillende duels.
  - Vijf duels die `uitslag ontbreekt` hadden, kregen de uitslag van Wikipedia:
    - VVV–Bleijerheide 2-4 (5-9-1948), Irene–VVV 2-2 (17-6-1950), VVV–Irene 1-2 (20-8-1950), Vitesse–VVV 2-3 (3-6-1951) en
      VVV–Fortuna Düsseldorf 3-1 (25-5-1952).
    - De aangekondigde opstelling telt nu als gespeeld (besluit 16-12-2026). Onduidelijke namen staan in `genoemd`: Holthuysen,
      Heger, Deckers, H. Deckers, Dekkers, Verberk en Gubbels. Brinkman is Hay Brinkman, Tilmans is Sef Tilmans.
  - Afwijkingen van Wikipedia in de notitie, niet gewijzigd: Eindhoven–VVV 28-8-1949 (2-1), VVV–DHC 29-4-1951 (3-3) en
    Hoensbroek 7-5-1949.
  - Controle: 44 duels erbij in `data.json`, geen dubbele. Officiële duels, seizoensblokken, records, ranglijsten en de officiële
    amateurtotalen van alle spelers zijn ongewijzigd.
- Helmondia–VVV 1-3, 4-1-1948 (29-12-2026, krantenknipsel 5-1-1948, titel nog te bevestigen, als bron erbij):
  - Scoreverloop compleet: 0-1 Van den Berg, 1-1 Verschuren 15', 1-2 Carlier 25', rust 1-2, 1-3 Nass. De minuut van de 1-3 is leeg:
    het ene verslag zegt 70', het andere 65'.
  - Spelers erbij: Hay Brinkman (de werkwijze voor Brinkman zonder voornaam), nieuwe persoon `van-den-berg`, Bart Carlier en
    Harry Kliphuis. Opstelling 5 van 11.
  - Van den Berg is niet gekoppeld aan Berg/J. Berg/v.d. Berg van 1940-1943, en ook niet aan de Van den Berg die op 5-10-1947 tegen
    Vlissingen scoorde (staat alleen in de notitie): **Dave beslist**.
  - In de wedstrijdnotitie: Kliphuis brak voor rust een been. Dit was zijn laatste officiële duel.
- VVV–Garnizoen Venlo 6-3, oefenduel ten bate van een militair tehuis (Dagblad voor Noord-Limburg 14-6-1949):
  - Datum 9-6-1949 alleen uit Wikipedia (`datum_notitie`); scheidsrechter Timmermans; rust 3-0.
  - Doelpunten: 1-0 Carlier 15', 2-0 en 3-0 Klaassens, 4-0 Nass en 5-0 Kliphuis (de volgorde is aangenomen), 5-1 strafschop en 5-2
    Garnizoen. Van de laatste twee doelpunten zijn maker en volgorde onbekend.
  - Spelers: Hay Brinkman, Holthuysen, Carlier, Jan Klaassens, Gijs Nass en Kliphuis. Heger speelde mee bij het Garnizoen.
  - In de notitie: afscheid van Kliphuis voor de aftrap, en een afgekeurd doelpunt wegens buitenspel.
- Harry Kliphuis, persoonsgegevens:
  - Volledige naam Henry Ferdinand Kliphuis, geboren in Hengelo, overleden 21-9-1985 in Velsen (70 jaar), uit de Stamboom Kliphuis
    (noordelingen.nl, zonder link). De exacte sterfdag heeft één bron; een tweede stamboom bevestigt september 1985 (niet zelf gelezen).
  - Afwijking vastgelegd: een krant uit 1950 noemt Zwolle als geboorteplaats.
  - Loopbaan uit het Dagblad voor Noord-Limburg van 23-3-1953 (alleen het knipsel gelezen): rechtsbuiten, in 1941 van PEC naar VVV,
    tot juni 1949. Er is geen veld voor de vorige club, dus dat staat alleen in de notitie.
  - Tegenstrijdigheid, beide lezingen in de notitie: volgens dat artikel was Helmondia–VVV zijn laatste wedstrijd, terwijl het
    verslag van juni 1949 hem in het afscheidsduel laat scoren.
  - Seizoenen op de site: 1942–1948. Oefenduels tellen niet voor de seizoenen of de selectie, dus 1948-49 komt er niet bij, en
    1941-42 ook niet (geen duel bekend).
- Inventarisatie Wikipedia 1948/49-1953/54 (oefenduels, Zilveren Bal, beker) in `docs/ONTBREKENDE_DUELS_AMATEUR.md`: 79 duels,
  waarvan 32 gelijk, 39 ontbrekend, 7 met een andere uitslag en 1 met een andere datum. Niets ingevoerd: **Dave beslist**.
- SVB–VVV 2-3, 4-4-1943 (29-12-2026, opgave Dave uit het verslag, krant nog te bevestigen):
  - Ruststand 0-3. Het volledige scoreverloop staat erin; Teuws van SVB maakte de 1-3 (niet gekoppeld). De makers van de 0-2 en de 2-3
    zijn onbekend.
  - Holthuysen staat er nu als speler bij. Volgens de opgave stond hij op doel, maar elders is hij back, dus geen positie K.
    Opstelling 3 van 11.
  - Tweede opgave: Kliphuis maakte de 0-2 en Teuws ook de 2-3, dus het scoreverloop is compleet. Nol Verbruggen speelde mee; de
    krant geeft geen voornaam, dus de koppeling aan Nol is een aanname (zoals bij 14-3-1943). Opstelling nu 4 van 11.
  - Dave bevestigt dat alles in het verslag van de Nieuwe Venlosche Courant van 5-4-1943 staat (de bron die er al bij stond, door
    ons niet zelf gelezen). "Opgave beheerder, krant nog te bevestigen" is weg, ook bij Kliphuis. De bron heeft nu ook het veld
    ruststand. De wedstrijdnotitie zegt niet meer dat de eindstand is afgeleid. Het duel blijft één bron.
  - origin/main (nachtelijke herbouw 09fb3d9) is in de branch gemerged; de gegenereerde bestanden zijn opnieuw gebouwd.
- Onderzoek Holthuysen 1943-1950 (niets gewijzigd, **wacht op Dave**):
  - 10 duels hebben hem alleen in `genoemd`: 6 officieel, 4 vriendschappelijk. Daarnaast noemt de tekst hem in 3 duels die op de site
    staan (19-1-1947, 12-9-1948 met de 5-0 van voetbalarchieven.nl, 29-4-1945 V).
  - Voorletter in die jaren alleen "M.". "Jan" staat alleen in het fotobijschrift van 2-10-1949. Wikipedia 1949/50 kent alleen Jeu
    Holthuijsen (geb. 8-1-1918).
  - Twee Holthuysens in één opstelling komen alleen voor in 1940-1941 (M., Th./T., F., H., J.).
  - Advies: de Holthuysen van 1943-1950 en Jan Holthuysen zijn Jeu Holthuijsen. De 54 duels van 1937-1939 onder `holthuysen` liever
    niet zonder bron meenemen.
- Lamberichts, Holthuysen en Kliphuis (29-12-2026, opgave Dave):
  - `lamberights` heet nu J. Lamberichts (ID ongewijzigd), positie K (`pos_fix.txt`). Hij staat als eerste in beide opstellingen,
    24-1-1943 en 14-3-1943.
  - In de persoonsnotitie staan beide schrijfwijzen: "Lamberichts" (NVC 25-1-1943) en "J. Lamberights" (NVC 13-3-1943), met de
    aanname dat het dezelfde man is.
  - Zoeken op "Lamberights" vindt hem niet meer: er is geen alias-mechanisme voor personen, alleen voor clubs. Niet gebouwd.
  - "M. Holthuysen" (aankondiging 14-3-1943) stond al in de spelers_notitie en in `genoemd` van dat duel. De voorletter staat nu ook in
    de notitie van `holthuysen`; naam en koppeling zijn niet gewijzigd.
  - Kliphuis staat erbij in SVB–VVV 4-4-1943. De krant schrijft "Kliphuys": opgave van de beheerder, de krant moet het nog bevestigen.
    Opstelling 2 van 11; de maker van de 0-2 blijft onbekend.
  - Persoonsnotities uit `personen_extra.json` komen niet in `data.json`; het zijn alleen brondata.
- Willy Carlier (`willy-carlier`, 29-12-2026, opgave Dave). Uit Oorlogsbronnen.nl (Oorlogsdoden Gemeente Venlo):
  - Volledige naam Wilhelm Johannes Carlier, geboren 13-11-1924 in Venlo, positie A (`pos_fix.txt`; linksbuiten in het eerste elftal).
  - Nieuwe notitie in eigen woorden: acht jaar lid, één keer in het Limburgse jeugdelftal van tweedeklassers, omgekomen bij het
    bombardement op het vliegveld van Venlo. De Nieuwe Venlosche Courant blijft als bron staan.
  - Bronnen erbij: Oorlogsbronnen.nl, met link. Door Oorlogsbronnen genoemd en door ons niet gelezen: Beurskens (1947), blz. 61, en
    Kontakt nr. 5 (1998), blz. 13.
  - stats.json: leeftijd bij het eerste duel 18 (23-5-1943) en bij het laatste officiële duel 19 (23-4-1944).
  - Persoonsnotities hebben nog geen vertaalvelden, dus de tekst is alleen Nederlands.
- Wikipedia-selectielijsten VVV 1948/49 t/m 1953/54 (29-12-2026, opgave Dave). 1945/46 gaf opnieuw 429; 1946/47 en 1947/48 bestaan niet.
  - **Geboortedata** (`personen_extra.json`, bron de seizoenspagina, één bron): Boy Joosten 17-1-1920, Jan Sampers 23-8-1922, Jeu Lommen
    9-11-1927, Nol Verbruggen 12-8-1924, Sef Tilmans 14-12-1928, Sjraar Brinkman 4-5-1920, Jacques Gubbels 16-10-1928, Harry Kliphuis
    13-12-1914 (`kliphuis`, weergavenaam nu Harry Kliphuis), Piet Vallen 17-2-1915 (nieuw) en Jan Verberk 8-5-1923 (nieuw). `jacobs` heet
    nu Leo Jacobs: hij was de enige Jacobs bij VVV in 1952-53.
  - **Niet ingevoerd, twijfel:**
    - Bèr Schreurs 18-9-1920. `schreurs` loopt van 1937 tot 1951; met deze datum was hij 16 bij zijn eerste duel, en in 1951 staat er
      "L. Schreurs". Mogelijk zijn het twee personen.
    - Karel Backus 31-3-1924. `backus` heeft ook een duel in 1942-43, en Sjeng Backus (1916) speelde volgens zijn bidprentje ook bij VVV;
      "K. Backus" (1951) past wel bij Karel.
    - ~~Henk de Meulemeester: de voorletter verschilt.~~ Opgelost op 29-12-2026: A. de Meulemeester is Henk (besluit Dave).
  - **Willy Heger:** onze datum 26-8-1928 komt van het bidprentje. Wikipedia geeft 24-8-1928; die afwijking staat in zijn notitie en de
    datum is niet gewijzigd.
  - **Selecties** (`selectie_extra.json`, wie volgens Wikipedia minstens één duel speelde; tellingen alleen uit onze eigen duels):
    1948-49 van 9 naar 18 spelers, 1949-50 van 13 naar 21, 1950-51 van 10 naar 18, 1951-52 van 8 naar 19, 1952-53 van 11 naar 22,
    1953-54 van 12 naar 20.
    - Nieuwe ID's: `gunter-de-kok`, `l-driessen`, `paul-hermans`, `h-willems`, `trines`, `m-leijten`, `piet-vallen`, `kuppers`,
      `willy-westerveld`, `jan-verberk`, `j-maas`, `p-delsing` en `joep-delsing`.
    - Niet opgenomen, twijfel: Jeu Holthuijsen. Wij hebben `holthuysen` (1937-39) en `jan-holthuysen` (foto 1949 "Jan Holthuysen").
    - Niet opgenomen: Jo Simons (mogelijk `simons`, 1935-40), A. Luit (mogelijk Kluitenberg) en C. Faessen (mogelijk Pierre Faessen).
    - Hay Brinkman staat in onze data in 1948-49 en 1952-53, terwijl Sjraar volgens Wikipedia in die seizoenen keeper was. Mogelijk is
      dat dezelfde persoon; niet samengevoegd.
    - "Verberk" uit de kranten van 1951 staat nog in `genoemd`; dat is vermoedelijk Jan Verberk.
  - **Posities** (`pos_fix.txt`, linie uit de Wikipedia-tabel, waar hij de meeste seizoenen stond): 29 spelers.
    - Effect nu alleen bij spelers die ook in het betaald voetbal speelden (Tilmans K, Lommen V, Verbruggen A, J. Gubbels A). Voor de rest
      past de bouw `pos_fix.txt` niet toe, zie C.
    - Afwijkingen, niet gewijzigd: Willy Heger (wij V, Wikipedia M), Herman Teeuwen (A tegen V), Piet Gubbels (V tegen M) en Heini
      Schreurs (M tegen A).
    - Wisselende linie: Backus A in 3 seizoenen en M in 2, Janus van Rooij V 2 en A 1, Leen Deckers M 4 en V 1, Lommen V 5 en A 1; steeds
      de meerderheid genomen. Geen gelijkspel.
  - **stats.json:** alleen de selecties per seizoen, de spelers (nieuw, met naam en geboortedatum) en in `tegenstanders` de volgorde
    van gelijke topscorers (door de naam Leo Jacobs). Records, debuutleeftijden en amateurtotalen blijven gelijk. `week.json`: geen
    van de nieuwe verjaardagen valt deze week.
- VVV – Willem II 1-0, 10-10-1948 (28-12-2026, opgave Dave): Jeu Lommen, Jeu Sijbers, Jan Sampers (`sampers`) en Schreurs (`schreurs`)
  staan nu in `spelers`, naast Nass en Carlier (6 van 11). Bron: De Volkskrant 11-10-1948, die al bij het duel stond; die krant heb ik niet
  zelf gelezen. Ze speelden alle vier in 1948-49, ook samen op 2-1-1949, en in onze data pleit niets ervoor dat het Willem II-spelers
  waren. stats.json: elk van de vier speelt één amateurduel meer (Sampers 6, Lommen 15, Sijbers 42, Schreurs 53). Sampers' debuut wordt
  10-10-1948 (was 2-1-1949). Verder veranderen de selectie van 1948-49, `minuten_per_wedstrijd`, `trainers_amateur` en
  `amateur_en_betaald` (Sijbers totaal 78). `week.json` bleef gelijk: 10 oktober valt niet in deze week, en debuutjubilea gelden
  alleen voor betaald voetbal.
- Willy en Bart Carlier (27-12-2026, vraag Dave). **Nieuwe persoon `willy-carlier`**; de regel `carlier` in `personen_ids.tsv` is niet
  gewijzigd.
  - Willy is de Carlier van 1942-43 en 1943-44. Ingevoerd in 12 duels: 9 officieel, 3 oefenduels.
    - De vijf duels met een opstelling gaan van `carlier` naar `willy-carlier`: NOAD 22-8, Nevelo 26-9, De Valk 12-3, Goes 23-4 en
      Sevenum 11-6.
    - In zeven duels noemt de krant hem in het spel. Hij staat daar nu als speler, zoals bij Nass: Weert'08 23-5-1943, Helmondia 12-9,
      VIOST 19-9 ("Willy (Carlier)"), Tivoli 17-10, SVB 24-10, De Valk 21-11 en MVV 26-12-1943.
  - Maurits 13-8-1944 is alleen aangekondigd. Er is geen uitslag of verslag en het duel staat niet in `data.json`, dus het telt niet;
    `spelers_notitie` zegt dat Carlier hier Willy is.
  - Geen vermelding van vóór 1943. De notitie noemt Weert'08 – VVV 23-5-1943 als vroegste vermelding, zonder dat een bron dat zijn debuut
    noemt.
  - Overleden 15-8-1944 in Venlo, 19 jaar. Bron: de Nieuwe Venlosche Courant 17-8-1944 (overlijdensbericht en advertentie van het
    VVV-bestuur: "noodlottig ongeval", "eersten elftalspeler"). Wikipedia (artikel Bart Carlier) noemt het bombardement van vliegveld
    Venlo-Herongen en dat Willy de oudere broer was. Geen geboortedatum en geen andere familiegegevens.
  - Bart (`carlier`): geboren 23-6-1929 in Venlo en overleden 4-5-2017 in Straatsburg, volledige naam Anthonius Hubertus Carlier.
    Bron: nl.wikipedia "Bart Carlier (voetballer)" (zelf gelezen; zelfde linksbuiten, VVV tot 1952, daarna Fortuna '54 en AS Monaco,
    debuut in het eerste op zijn 17e). Vanaf 1946-47 staat hij er in 16 duels bij waar het verslag hem in het spel noemt (o.a. Willem II
    19-1-1947); 24-8-1947 Feijenoord stond er al.
  - stats.json: Bart heeft nu 40 amateurduels (was 31: −3 van 1943-44 naar Willy, +12 officiële duels erbij, 30 goals ongewijzigd); Willy
    9. De amateurtotalen (819 duels) blijven gelijk. Verder veranderen de selecties van 1942-43, 1943-44, 1946-47 t/m 1949-50 en 1951-52,
    `minuten_per_wedstrijd`, `overlijdensleeftijd` (Bart 87) en `trainers_amateur` (spelers per trainer).
  - Geen vertaalvelden voor persoonsnotities, dus de notities zijn alleen Nederlands. De schermafbeelding staat niet op de site.
  - Niet uitgezocht: of er na de oorlog nog een andere Carlier bij VVV speelde. Alle Carliers vanaf 1946-47 staan als Bart, linksbuiten
    zoals hij.
  - Bron van Barts overlijdensdatum (`ds`) is Wikipedia; het bijschrift van b0567 is alleen bron voor de voornaam.
- Clubnaam VVV 1903-1954, notitie (23-12-2026, besluit Dave): "De Gouden Leeuw" en "Valuas" zijn eruit. Geen bron in pipeline/ of docs/
  noemt ze; alleen de notitie zelf deed dat. THOR en Vitos staan er nu in volgens de kranten van toen. THOR ging tussen juni en december
  1905 op in VVV (VC 31-5-1905, LK 29-12-1905). Vitos speelde op 2-5-1906 nog als eigen club (LK 2-5-1906). Het jaar 1909 staat in geen
  bron in de repo: de jubileumartikelen van 1953 zeggen "kort na de oprichting". Daarom noemt de notitie geen jaar voor Vitos. De drie
  krantenbronnen staan in `bronnen`. In `oprichting.json` is de open vraag Vitos/THOR hierop aangepast. Quick (1910) is niet opgenomen
  (nog geen bron).
- LVB 1e klasse 1910-11, stand ingevoerd (23-12-2026, na C 993ffbd; het punt voor C/D is af en stond al niet meer bij *Klaar voor andere
  chat*): `standen["1910-1911"]` is de tussenstand van de Limburger Koerier van 14-2-1911 (zes clubs, VVV 3e na 9 duels, inclusief de later
  ongeldige 10-3), met `tussenstand: "1911-02-14"`. `eindplaats` is 2e van 6 (Het Sportblad 8-6-1911, dts:2322021:mpeg21:0009). De notitie
  zegt dat er geen volledige eindstand is, geeft de eindvolgorde Concordia, VVV, GSC en noemt MVV-HBS. In `stats.json` zijn alleen `niveau`,
  `bond` en `plek` van 1910-11 nieuw (plek 2 van 6 met bron, geen kampioenschap); de rest bleef gelijk.
- LVB 1e klasse 1910-11, krantenonderzoek verwerkt (23-12-2026, aangeleverd door Dave): een volledige eindstand is er niet. Het Sportblad
  8-6-1911 geeft alleen de volgorde 1 Concordia, 2 VVV, 3 GSC. Er zijn drie tussenstanden (Het Sportblad 1-12-1910, NVC 12-1-1911,
  LK 14-2-1911) en 26 uitslagen. Het hele onderzoek staat als bronbestand in `pipeline/amateur/lvb_1910_11.json` (nog niet gelezen door de
  bouw). In `wedstrijden.json`:
  - VVV – HBS 18-12-1910 krijgt als tweede bron de Limburger Koerier 20-12-1910 en is nu `bevestigd`.
  - HBS – VVV 30-10-1910: de bondslijst in Het Sportblad (5-0 voor HBS) staat in de notitie; 0-5 blijft.
  - Wilhelmina – VVV 13-11-1910: notitie over het afgekeurde VVV-doelpunt (buitenspel). Het protest werd op 8-4-1911 toegewezen (NVC
    15-4-1911); het gevolg is niet gevonden.
  - Concordia – VVV 12-2-1911: de bondslijst meldt 'niet gesp.'.
  - Concordia – VVV 21-5-1911: geen bron noemt een extra beslissingswedstrijd; Concordia speelde daarna nog tegen MVV-HBS.
  - Andere VVV-duels: de genoemde kranten stonden er al als bron bij.
  - **Geen stand ingevoerd**, zie *Klaar voor andere chat* (C).
- LVB 1e klasse 1910-11, eindstand (23-12-2026, verzoek Dave): **niet ingevoerd, wacht op bron.** In de repository staan alleen
  VVV's eigen duels (9 competitieduels, het ongeldige 10-3 van 12-2-1911 als X en het overgespeelde, beslissende duel van 21-5-1911).
  Geen uitslag of stand van de andere clubs (Concordia, GSC, HBS, Patronaat, Wilhelmina) is overgenomen. Vanaf hier niet bereikbaar:
  Delpher, resolver.kb.nl en voetbalarchieven.nl (proxy 403). Wikipedia wel, maar daar staat niets over 1910-11. Een stand uit alleen de
  VVV-duels is niet genoeg, dus ik heb niets samengesteld. Gericht zoeken in Delpher:
  - **Eindstand (het belangrijkst):** Limburger Koerier en Nieuwe Venlosche Courant van ongeveer 23-5 tot 10-6-1911 (na het beslissende
    duel van 21-5) en Het Sportblad van 25-5 en 1-6-1911 (rubriek Limburgsche Voetbalbond, "stand der competitie"). Of Concordia en VVV na
    10 duels gelijk stonden en 21-5 dus ook een beslissingsduel was, of dat het alleen het overgespeelde duel was, moet daaruit blijken.
  - **Tussenstanden, al als bron genoemd, maar zonder de andere clubs overgenomen:** Het Sportblad 1-12-1910 (stand na 27-11),
    Nieuwe Venlosche Courant 12-1-1911 (stand na 8-1: VVV 3e, 8 duels, 11 punten, 26-17), Limburger Koerier 14-2-1911 (stand na 12-2).
  - **Ontbrekende uitslagen van de anderen:** de rubrieken "uitslagen LVB" in Het Sportblad van 13-10-1910 tot en met april 1911
    (wekelijks, donderdag).
  - **Open punt:** het protest van VVV tegen Wilhelmina – VVV 2-1 (13-11-1910) werd op 8-4-1911 toegewezen (Nieuwe Venlosche Courant
    15-4-1911). Wat dat voor de uitslag betekende, staat nog niet vast. Een eindstand kan het laten zien (VVV 2-1 verloren, 2-2 of
    overgespeeld).
- 1908-09, LVB-kampioen Germanicus (23-12-2026, vraag Dave): **VVV zat in 1908-09 niet in de LVB-competitie.** Zo staat het in de bronnen
  in de repo. VVV speelde dat seizoen alleen oefenduels, waaronder VVV – Germanicus 5-4 (15-11-1908, Nieuwe Venlosche Courant). Het eerste
  competitieduel was 31-10-1909 bij Concordia ("eerste competitiewedstrijd van VVV in de 1e klasse"). De Limburger Koerier van 27-5-1911
  noemt Germanicus kampioen 1908-09, MVV 1909-10 en Concordia 1910-11. Dat strookt met Dave. Een stand voor 1908-09 hoort niet bij VVV,
  daarom heb ik niets gewijzigd.
- Notities bij niet opgekomen duels vereenvoudigd (23-12-2026, opgave Dave): Willem II 2 14-4-1907 en Patronaat 20-2-1910 eindigen nu op
  "VVV kwam niet opdagen; ... met 5-0 toegewezen ... Telt als nederlaag.", zonder type X, "niet meegeteld", de bondsstand of "besluit
  Dave". Bij 24-3-1907 staat nu "(14-4-1907, VVV kwam niet opdagen)". De notitie bij de stand 1909-10 noemt de 0-5 niet meer: de eindstand
  bevat hem gewoon. Het besluit (22-12-2026) staat in AFSPRAKEN en bij C (`niet_gespeeld.json`).
- Blerick – VVV 25-4-1948 (3-1) is een bekerduel (23-12-2026, opgave Dave): `c` O → B, KNVB-beker 1948, voorcompetitie district 6.
  Bewijs bij de bestaande bron Maas- en Roerbode 26-4-1948 (rubriek "De K.N.V.B.-resultaten waren", onder "Om de KNVB beker, District 6";
  velden uitslag en competitie). Daar staan ook Veloc–De Valk 2-2 en Wilhelmina–Eindhoven 3-1. Die duels zonder VVV staan niet in onze data,
  en voor deze bekergroep is er geen stand (ook niet in de nacompetitie of in voetbalarchieven). Er valt dus niets tegen te controleren of
  bij te werken. VVV speelde in deze groep vijf duels (Wilhelmina 1-1, De Valk 1-2, Eindhoven 2-1, Blerick 1-3, Velocitas 2-1): 2 W, 1 G,
  2 V. Amateur 1947-48 wordt 25 duels (was 24), 15 V, 40-50; amateurtotaal 819 duels, 291 V, 1767-1557.
- Teruggetrokken duels tellen als nederlaag (22-12-2026, besluit Dave; punt van C): Willem II 2 – VVV 14-4-1907 `c` X → P en
  Patronaat – VVV 20-2-1910 `c` X → C, beide 5-0 toegewezen. In de notities is "niet gespeeld, dus niet meegeteld (type X)" vervangen
  door "telt als nederlaag (besluit Dave 22-12-2026)". De melding van de bouw is weg. Amateurcijfers zoals C voorspelde: 1906-07 6 duels,
  1 V, 14 tegen; 1909-10 8 duels, 5 V, 28 tegen; totaal 818 duels, 290 V, 1554 tegen. De zin "(14-4-1907, niet gespeeld)" bij 24-3-1907
  blijft staan: hij klopt.
- RFC Roermond 1923, onderzocht en niet gewijzigd: de notitie bij VVV – Roermondia 3-6-1923 noemt een eerste duel op 13-5-1923 dat in de
  rust werd gestaakt. Dat duel staat niet in `wedstrijden.json`, `voetbalarchieven.json`, `gestaakte_duels.json` of de nacompetitie, en in
  de repository staat geen bron met de stand bij rust of de opstelling. Opnemen kan pas met een krant van 14/15-5-1923 (Limburger Koerier,
  Nieuwe Venlosche Courant). Daarna wordt het duel gestaakt (C, `gestaakte_duels.json`, `overgespeeld` 1923-06-03). Wacht op een bron.
- René Pijnenburg (22-12-2026, vraag Dave): staat in geen enkele opstelling van de Zilveren Bal 1954, de KNVB-competitie najaar 1954,
  Sportclub Venlo of na de fusie (ook niet als Pynenburg). Nieuwe ID `rene-pijnenburg`; geboren 10-10-1935 (`personen_extra.json`, één bron:
  Wikipedia "VVV-Venlo in het seizoen 1954/55", selectie, uit de VVV-jeugd, 0 duels); geen plaats, geen sterfdatum (leefde in 2024 nog).
  Via `selectie_extra.json` in de selectie 1954-1955 (`zonder_duel`) met twee bronnen: de Wikipedia-selectie en L1 Nieuws (in 2023 met
  Wiel Heger geëerd als lid van het Zilveren Bal-team 1954). 1954-55 is één seizoenslijst; de notitie zegt dat hij geen duel speelde.
- Wiel Heger (`wiel-heger`, 22-12-2026, opgave Dave): overleden 14-09-2025, 90 jaar oud (`personen_extra.json`: `dd`, `ds` "Venlonaren,
  overlijdensbericht Wiel Heger (2025)"; tweede bron L1 Nieuws "Oud-VVV'er Wiel Heger overleden": "afgelopen weekend", 90 jaar, Zilveren Bal
  1954; de exacte dag staat alleen bij Venlonaren, daarom geen markering "één bron" meer). Het bericht noemt de Zilveren Bal 1954, dus Heger II van 1954, niet Willy Heger.
  Geen geboortedatum: 90 jaar bij overlijden en 19 jaar bij de Zilveren Bal 1954 (beheerder) geven geboren tussen 15-9-1934 en
  29-8-1935 (uiterlijk 15-8-1935 als hij het hele toernooi al 19 was) en geen plaats: het bericht noemt Velden, maar niet of
  dat geboorte- of sterfplaats is (staat in de notitie).
- Zilveren Bal 1947 (22-12-2026, opgave Dave):
  - VVV–Feijenoord 24-8-1947: scoreverloop Nass 1-0, Van Kilsdonk 1-1 en Brandes 1-2 (Feijenoord; Het Rotterdamsch Parool, Delpher MMSARO02:164869048:mpeg21:a00045, vermoedelijk 25-8-1947, besluit Dave 22-12-2026), Backus 2-2 (`backus`, dezelfde als in de
    opstelling van dit duel); ruststand `ht` "1-2" (thuis-uit, VVV thuis). Bron erbij: Bredasche Courant (Delpher MMSAB03:000068161:mpeg21:a0051),
    datum alleen "1947-08" (Delpher niet bereikbaar; graag de dag). VVV benutte 3 strafschoppen in de serie; dat staat in de `note`, want het
    aantal van Feijenoord is onbekend en het amateurblok geeft `pen` niet door. Maasbode en Volkskrant blijven staan.
  - Nieuw duel HVV (Den Haag)–VVV 1-0 op 31-8-1947 (Zilveren Bal 2e ronde, voorwedstrijden 's morgens, Rotterdam), bron Het vrije
    volk (Delpher ddd:010949785:mpeg21:a0033), datum "1947-09" (vermoedelijk 1-9-1947). Tweede bron De Volkskrant (ABCDDD:010936337:mpeg21:a0072, "1947-09"):
    HVV is HVV uit Den Haag; doelpunt 1-0 Van Heeswijk, minuut onbekend (besluit Dave 22-12-2026). `een_bron` weg, status bevestigd.
  - `duur: 60` (2x30, zoals bij de Zilveren Bal 1954 t/m de halve finale) bij alle Zilveren Bal-duels van VVV 1947-1953: 24-8 en 31-8-1947,
    21-8 en 28-8-1949, 19-8 en 26-8-1951, 16-8-1953. Bevestigd: een Zilveren Bal-duel duurde 2x30 minuten (besluit Dave 22-12-2026).
- Delsings en selectie 1922-23 (22-12-2026, besluit Dave: "J Delsing is inderdaad de keeper en M Delsing de doelpunten maker"):
  - `delsing` (doelpuntenmaker 1922-28) heet nu **M. Delsing** (`personen_extra.json`, plaat als bron). Nieuwe ID **`j-delsing`** (J. Delsing,
    doelman) in de drie duels waar het verslag "doelman Delsing" noemt: VVV–Boxtel 8-4-1923, VVV–MVV 6-5-1923 (was `genoemd`) en
    RFC Roermond–VVV 3-6-1923. Niet gekoppeld: Alliance–VVV 27-5-1923 (alleen "de VVV-doelman", zonder naam). De J. Delsing die in april
    1914 als doelman werd aangekondigd (Preussen Duisburg, `genoemd`) is niet samengevoegd: geen bron die dat zegt.
  - Twijfel: bij VVV–Gudok 5-12-1926 staat "Delsing linksback"; die staat op `delsing` (M.), zoals de andere duels uit 1926-28.
  - Nieuwe ID's `a-schmitz` (A. Schmitz) en `j-deltrap` (J. Deltrap) in `personen_ids.tsv`. **Gedaan door C (22-12-2026):** de bouw
    neemt ID's uit `selectie_extra.json` nu ook op in `players` (`zonder_duel: true`), en C zette beide in "1922-1923" met de plaat als bron.
    Ook de tijdlijnregel 1922-23 is aangepast door C ("na degradatie uit de 1e Klasse Zuid (1921-1922)").
  - `selectie_extra.json` "1922-1923": de plaat als bron bij j-tilmans en s-heger (nu `zonder_duel`) en bij de zeven die er al via een duel
    in stonden (j-delsing, ramaekers, karel-paes, klarenbeek, mansvelders, delsing, spreeuwenberg).
- Kampioensplaat 1922-23 (22-12-2026, opdracht Dave; bron: "Kampioensplaat Eerste elftal VVV 1922-'23", privécollectie): "Eerste elftal VVV
  kampioen 1922-'23 IIe klas Zuid NVB afd. B", 11 portretten met gedrukte naam en handtekening.
  - **Gekoppeld:** J. Tilmans = `j-tilmans` (gedrukt "J. Tilmans", handtekening "J. Tilmans"), S. Heger = `s-heger`, K. Paes = `karel-paes`
    (handtekening "H. K. Paes"), W. Klarenbeek = `klarenbeek`, J. Mansvelder = `mansvelders`, B. Spreeuwenberg = `spreeuwenberg`,
    P. Ramakers = `ramaekers`. Weergavenamen in `personen_extra.json` (één bron): W. Klarenbeek, J. Mansvelder (zo gesigneerd),
    B. Spreeuwenberg, P. Ramakers.
  - **"Paes" 1922-23 is Karel Paes** (de plaat noemt alleen K. Paes): BVV 2–VVV 3-12-1922 en VVV–Eindhoven 10-5-1923 staan nu op
    `karel-paes`; `paes` is niet meer in gebruik. Daarmee is de vraag "Karel Paes los van Paes (1922-23)" (blok 1926-27) beantwoord; of
    H. Paes (1913-14) dezelfde is ("H. K." in de handtekening), blijft open.
  - VVV–MVV 6-5-1923: Klarenbeek en Ramakers (= Ramaekers) uit `genoemd` naar `spelers`; "Delsing (doel)" blijft in `genoemd`.
  - **Niet gekoppeld:** J. Delsing en M. Delsing (de plaat bevestigt twee Delsings; welke de doelpuntenmaker `delsing` is, staat
    nergens. Aanwijzing, geen bewijs: J. Delsing draagt als enige een effen shirt (keeper?) en een J. Delsing stond in 1914 in het doel;
    dan is `delsing` M. Delsing. Vraag aan Dave). A. Schmitz en J. Deltrap komen in geen enkel duel voor en hebben geen persoons-ID.
  - **Selectie:** J. Tilmans, S. Heger, A. Schmitz, J. Deltrap en J. Delsing staan niet in de selectie 1922-23: die komt alleen uit
    gespeelde duels. Een selectie zonder duel kan alleen via het beheerscherm (selectie-actie "toevoegen", `pipeline/beheer/`), en daar
    alleen voor bestaande persoons-ID's. Niets kunstmatigs toegevoegd.
  - **Tijdlijn 1922-23:** de regel "Kampioen van de 2e klasse Zuid B" staat er al. De regel "Seizoen 1922-1923: VVV speelt in de 2e klasse
    Zuid B (degradatie)" klopt inhoudelijk: VVV werd 11e van 11 in de 1e klasse Zuid 1921-22. Plaat als notitie bij de stand 1922-23.
- Namen en opstellingen uit fotobijschriften (20-12-2026, opdracht Dave; klaargezet door E onder *Klaar voor andere chat*, daarmee afgehandeld):
  - **Weergavenamen** in `personen_extra.json` (ID ongewijzigd, `een_bron: true`, bron = bijschrift met beeld-id): `carlier` = Bart Carlier
    (b0567; kranten "B. Carlier" 1948 en 1951, verder geen andere voorletter in 1943-52), `sampers` = Jan Sampers (b0567), `joosten` = Boy
    Joosten (b0567, b0569), `idink` = Jan Idink (b0559), `van-oyen` = "P. van Oyen" (b0546 "P. van Ooyen" en NOAD–VVV 22-8-1943 "P. van Oyen").
  - **`schreurs` niet aangevuld (twijfel):** de kranten geven twee keer de voorletter **L.** (Almania–VVV 29-9-1940, FC Eindhoven–VVV
    8-4-1951) en voetbalarchieven.nl heeft bij Kerkrade–VVV 18-9-1949 een doelpunt van "H Schreurs". "Bèr" (b0567) kan Lambèr zijn,
    maar dat blijkt nergens uit; ook of de Schreurs van 1937-38 dezelfde is als die van 1950-51 staat niet vast. Vraag aan Dave.
  - **Opstellingen uit een foto bij een met name genoemd duel** (foto als extra bron met `velden: ["opstelling"]`, in `spelers_notitie`
    "één bron"): VVV–Limburgia 2-10-1949 volledig (b0567, 11 namen; Leon Deckers = Leen Deckers, nieuwe personen `sjraar-brinkman` en
    `jan-holthuysen`), VVV–PSV 7-3-1948 Herman Teeuwen in het doel (b0575), BVV–VVV 12-10-1952 Van Rhee, Sijbers, Sef Tilmans, Jan
    Klaassens, Piet Gubbels (b0385; Gubbels = Piet, besluit Dave), "Ommen" in `genoemd` (mogelijk Lommen). Het duel zelf kreeg geen
    `een_bron: true`: de uitslag heeft al meerdere bronnen en dat veld geldt voor het hele duel.
  - **Bewust niet:** Jan Idink bij VVV–Southall 10-6-1946 (de foto toont zijn afscheid, niet dat hij speelde; duel heeft nog geen uitslag),
    J. Tilmans 1927-28 (b0551, geen duel), teamfoto's zonder duel (b0544 1913, b0546 1943-44, b1351 1930-31).
  - **Spelfouten:** "Albers" op b1351 is `alberts` (de NVC van 24-10-1931 schrijft ook Albers bij dezelfde ploeg, in de data Alberts);
    "P. Annemans" (b1351) niet eenduidig (data: H. Pannemans 1926-28, Pannemans 1931-37); "Ommen" niet eenduidig; Leon/Leen Deckers zie boven.
- Sjeng Backus (bidprentje, geb. 1916) niet gekoppeld: de krant van 7-4-1951 noemt K. Backus (Dave, 20-12-2026).
- Opstellingen amateurtijd aangevuld (20-12-2026, vraag Dave: "in de krant van Eindhoven staan meer namen dan in de selectie").
  Oorzaak: bij het onderzoek naar Gijs Nass is per duel alleen Nass in `spelers` gezet; de aangekondigde opstellingen stonden
  alleen als tekst in `spelers_notitie`, en de doelpuntenmakers van voetbalarchieven.nl alleen als naam in `ev`.
  - **Aangekondigde opstellingen (23 duels)** omgezet naar `spelers` volgens AFSPRAKEN (aangekondigd telt voorlopig als gespeeld,
    besluit 16-12-2026): 1913-08-24, 1914-04-05, 1914-04-13, 1939-08-13, 1939-08-27, 1940-03-17, 1940-07-28, 1940-08-04,
    1940-08-11, 1940-08-25, 1940-09-29, 1943-03-14, 1944-04-23, 1944-06-11, 1949-01-02, 1950-09-10, 1951-04-08 (FC Eindhoven,
    Eindhovensch Dagblad 7-4-1951: nu 10 spelers, W. Heger in `genoemd`), 1951-09-16, 1953-04-12, 1953-05-10, 1953-08-08,
    1953-12-20, 1954-04-25. Wie volgens het verslag ontbrak, is weggelaten (bijv. Niessen 13-8-1939, Weber stond in doel).
    Koppelingen zoals bij het blok Nass, plus: J. Tilmans (1951) = Sef Tilmans, H. Theeuwen/Teeuwen (1951-54) = Herman Teeuwen,
    Schatorjé (1953) = Jan Schatorjé, Van Rooij (1953) = Janus van Rooij, Klaassens = Jan Klaassens, Van Rhee = Pierre van Rhee,
    Jacq. Gubbels = Jacques Gubbels. In `genoemd` (niet eenduidig): Heger/W. Heger (Willy of Wiel), Gubbels (Piet of Jacques),
    Deckers (Leen of H.), De Meulemeester, Delsing (1953), J. Delsing (1914), Verberk/Verberkt, alle Holthuysens.
    Nieuwe personen (alleen achternaam): Jacobs, Rouleaux, Sampers, Steeghs, Vaessen, Van Alkemade.
    Bij Weert'08–VVV 14-3-1943 staat Gijs Nass nu ook in `spelers` (alleen aangekondigd, geen verslag met namen).
  - **Doelpuntenmakers als speler (103 duels, 164 spelers, 1945-46 t/m 1953-54):** wie volgens het scoreverloop van
    voetbalarchieven.nl scoorde, staat nu in `spelers` en het doelpunt is aan hem gekoppeld (vermeld in `spelers_notitie`).
    Alleen eenduidige namen (Van Rhee, Sijbers, Carlier, Schatorjé, Klaassens, Verbruggen, Backus, Kliphuis, Joosten, Sampers,
    Van der Veen, Nass, Schreurs, Jacobs, Van Rooy 1953, Jacq Gubbels). Niet gekoppeld: Heger, Gubbels, J Gubbels, Deckers,
    (De) Meulemeester, Klaassen (1949), Verberk(t), H Schreurs, Driessen, Nijhof, Penders, Lommers, Hermans, Willems, Jäger.
  - Selectie (`stats.json`) nu o.a. 1950-51 10, 1951-52 8, 1952-53 9, 1953-54 12 spelers (was 1-2). Controlelijst: "doelpunten in
    de opstelling kloppen niet met de uitslag" van 139 naar 64.
  - **Werklijst voor Dave:** `docs/OPSTELLINGEN-AMATEUR.md`, per seizoen 1945-46 t/m 1953-54 de 242 duels zonder of met een
    onvolledige opstelling, met de krant die al is gebruikt. Delpher (jsru.kb.nl) was in deze sessie geblokkeerd; knipsels van de
    voorbeschouwingen (aangekondigde opstelling) vullen het snelst aan.
- Ronde 1 (19-12-2026):
  - **Trainer Zilveren Bal 1954:** de vier duels (15-8, 22-8 twee keer, 29-8-1954) hebben in `knvb_najaar1954.json` nu
    `tr: "Arend Koolen"`, dezelfde als in de KNVB-competitie najaar 1954 (besluit Dave 10-12-2026). A geeft het veld door.
  - **Naam van Dave uit bronnotities** (AFSPRAKEN: geen naam en geen bestandsnamen in bronvermeldingen): "aangeleverd door
    Dave" en "opgave Dave" zijn nu "krantenknipsel(s)" en "opgave redactie"; "verwachting Dave" is "verwachting redactie". In
    drie notities (r.873, r.1062, r.1339 van `amateur/wedstrijden.json`) stond "vraag aan / voorgelegd aan Dave, zie STATUS.md";
    nu "nog niet bevestigd" of "nog niet opgehelderd". Besluiten met datum ("besluit Dave …", "bevestigd door Dave …") staan er nog.
  - **Stand 1906-1907:** `bron.naam` is nu kort ("kranten 1907 (uitslagen januari–maart)"); de krantennamen staan in de notitie.
    De Delpher-link (`bron.delpher`) was er al. 1909-1910 hoefde niet te veranderen.
  - **Limburgsche Voetbalbond (LVB) als vaste naam** (opmerking Dave 19-12-2026): competitienaam nu "1e klasse Limburgsche Voetbalbond
    (LVB)" (duels 1909-10 en 1910-11, stand 1909-1910); "Limburgse Voetbalbond" in notities is "Limburgsche Voetbalbond (LVB)". Brontitels
    en krantenrubrieken ("L.V.B.-schild", "Stand der competities (Limburgsche Voetbalbond)") ongewijzigd. Plekken in `oprichting.json` en
    `tijdlijn.json` doorgegeven aan A.
  - **Eerste kampioenschap:** in de bronnen uit 1905-06 zelf geen competitie of kampioenschap (drie vriendschappelijke duels); de
    kranten van 1907 noemen 1906-07 de eerste competitie. Besluit Dave 19-12-2026: alleen 1906-07 is het eerste kampioenschap
    (verwerkt door A). De tijdlijnpunten over de bondswissel 1911-12 (C) en de dubbele kampioensregel (A) zijn afgehandeld.

- Amateurduels in `pipeline/amateur/wedstrijden.json`, aangevuld met voetbalarchieven.nl
  (eindstanden 1911-12 t/m 1953-54). De 9 KNVB-duels van najaar 1954 als amateurduel.

- Stand 1906-07 (19-12-2026, opdracht Dave: "publiceer deze stand, zodat we een ranglijst hebben"): in `standen` van
  `amateur/wedstrijden.json` staat nu de stand van de afdeling van VVV in de 2e klasse van de Noord-Brabantsche Voetbalbond,
  opgemaakt uit de uitslagen (een stand is in de kranten niet gevonden): VVV 4 duels 6 punten (17-8), Helmond 2 3 duels 3 punten (7-8),
  Sparta (Eindhoven) 3 duels 1 punt (8-16). Op de site: eindstand bij het seizoen, plek 1 van 3, en via `build_stats.py` een regel in de
  erelijst en de tijdlijn ("Kampioen afdeling 2e klasse Noord-Brabantsche Voetbalbond").
  - **Nieuw gevonden (Delpher):** Helmond 2 – Sparta 5-2 op 3-3-1907 (De Zuid-Willemsvaart 6-3-1907, Provinciale Noordbrabantsche en
    's Hertogenbossche Courant 5-3-1907, Het Nieuws van den Dag 11-3-1907). Sparta – Helmond 2 was aangekondigd voor 17-3-1907
    (De Noord Brabanter 18-3-1907); **uitslag niet gevonden**, dus plaats 2 en 3 zijn voorlopig. De eerste plaats van VVV staat vast.
  - **Opzet van de 2e klasse:** drie afdelingen (Nieuwe Tilburgsche Courant 16-4-1907: Willem II 2 won zijn afdeling ongeslagen met 31-8 en
    sloeg daarna "Tiel en Venlo, die de eerste plaats in de andere afdeelingen innamen" met 12-4 en 5-0; totaal 48-12). VVV was dus al
    afdelingskampioen na 10-3-1907; Vriendenschaar (Tiel) was de kampioen van de derde afdeling en 24-3-1907 was een duel tussen twee
    afdelingskampioenen, geen beslissing binnen de afdeling van VVV. De notitie en het veld `competitie` bij 24-3-1907 zijn **niet** aangepast
    (vraag aan Dave/B). Datum en plaats van Willem II 2 – Vriendenschaar 12-4 niet gevonden.
  - De naam van de competitie in de stand begint met "afdeling" en niet met "2e": anders maakt `build_stats.py` van 1909-10 (1e klasse
    Limburgsche Voetbalbond) ten onrechte een promotie. De wedstrijden houden "2e klasse Noord-Brabantsche Voetbalbond".
  - Bouw: `check.py` 0 fouten. Geen bouwscript aangepast; zie *Klaar voor andere chat* (A en C).

- Krantenarchief Gemeentearchief Roermond (17-12-2026, opdracht Dave): de uitslagen van VVV in de Roermondse kranten 1903-1950
  (De Nieuwe Koerier, Maas- en Roerbode; OCR "V V V", "V.V.V." enz.) doorzocht en vergeleken met de brondata. **33 nieuwe duels** in
  `amateur/wedstrijden.json`, allemaal alleen uitslag, `één bron`, met de krantendatum en de archiefscan als bron. De datum van
  de wedstrijd is afgeleid (de krant van maandag/dinsdag meldt de uitslag van de zondag ervoor; bij donderdag- en vrijdagkranten staat
  dat in `datum_notitie`). Gaten die hiermee zijn gevuld: seizoen 1923-24 en 1924-25 (competitie 2e klasse B, nog bijna leeg),
  1925-26 (6 duels), vriendschappelijke duels 1916-17, 1924-1927, 1929, 1932 en Blerick–VVV 25-4-1948.
  Gecontroleerd tegen de eindstanden: 1915-16, 1916-17 en 1931-32 waren al volledig (een duel dat daar niet in paste is
  vriendschappelijk ingevoerd of weggelaten); 1923-24, 1924-25 en 1925-26 blijven binnen de punten en doelpunten van de eindstand.
  - **Niet ingevoerd (twijfel over datum, opponent of soort), open voor B:** TSV–VVV 0-1 (krant 16-2-1924, zaterdag; datum
    onzeker), MVV II–VVV 2-2 (7-9-1924), VVV–Middelburg 0-0 gestaakt (15-3-1925) ~~en VVV–Preussen Duisburg 2-0 (15-3-1925)~~ (ingevoerd),
    VVV–De Valk 3-1 (krant donderdag 26-3-1925), VVV–ZAC 1-5 (29-3-1925), L. Spielverein–VVV 1-4 (12-4-1925, Pasen),
    ~~Alliance–VVV 1-0 (26-4-1925), toernooi 12-8-1923 (VVV–Lobberich 1-0, finale VVV–TAC 2-1 n.v.)~~ (ingevoerd 29-12-2026), ADO–VVV 4-1 (13-5-1928),
    VVV–Wilhelmina 1-1 (19-12-1915), VVV–R.T.V. 8-0 (20-2-1916), VVV–Willem II 2-2 (krant 3-11-1921), VVV–Noad 0-0 (krant 9-2-1922),
    Vlissingen–VVV 0-1 en VVV–Vlissingen 0-0 (mei 1917), juni-toernooi 1947 (Sparta, finale Theole 7-2). Voor deze duels is een
    tweede bron of de scan nodig.
  - **Afwijkingen die niet zijn aangepast:** TAC–VVV 4-1 (krant 19-2-1934) tegenover 1-1 op 18-2-1934 in de brondata; Feyenoord–VVV
    2-2 (25-8-1947) staat in de brondata als thuisduel; de OCR van VVV–Wilhelmina 1-9 (25-11-1940) is waarschijnlijk 1-3.

- Oefen- en toernooiduels 1937–1940 (15-12-2026, opdracht Dave, uit het onderzoek "alle oefenwedstrijden 1937 t/m 1940"
  via de KB SRU-API: NVC, Limburgsch Dagblad, De Limburger, Limburger Koerier, De Zuid-Willemsvaart, Prov. Geldersche,
  Prov. Noordbrabantsche). **21 nieuwe duels** in `amateur/wedstrijden.json`, alle `c: "V"`, zonder opstellingen (alleen
  uitslag, ruststand waar bekend, notitie en Delpher-bronnen):
  - oefenduels: Sittard–VVV 5-6 (8-8-1937), Enschede–VVV 1-1 (13-2-1938), Palemig–VVV 2-6 (28-8-1938), VVV–HVV Den Haag
    (8-4-1939, `uitslag ontbreekt`), VVV–BVV 2-4 (16-4-1939), VVV–Preussen Krefeld 4-7 (13-8-1939), VVV–Staatsmijn Maurits
    (15-8-1939, `uitslag ontbreekt`), Sittard–VVV 3-2 (20-8-1939), Quick–VVV 6-6 (10-9-1939), VVV–Quick 4-2 (17-9-1939),
    VVV–Helmond 2-4 (2-6-1940, Rode Kruis), Helmond–VVV 4-2 (za 13-7-1940), VVV–MVV 1-2 (28-7-1940), VVV–Bleijerheide 2-3
    (4-8-1940), VVV–Eindhoven 1-4 (11-8-1940), VVV–Tegelen 5-2 (15-8-1940), PSV–VVV 7-6 (18-8-1940), VVV–PSV 3-4 (25-8-1940),
    MVV–VVV 7-3 (1-9-1940);
  - toernooiduels (`soort: "toernooi"`): VOS–VVV 2-5 (4-9-1938, LVB-wisselschild 1e ronde) en MVV–VVV 0-1 (27-8-1939,
    Zilveren Vos-toernooi Nijmegen; 2e ronde 3-9-1939 niet gevonden, mobilisatie).
  - **Open voor B:** opstellingen en doelpuntenmakers uit de genoemde verslagen; uitslagen van VVV–HVV en VVV–Staatsmijn
    Maurits; aankondigde maar niet teruggevonden duels: VVV–PSV en VVV–Eindhoven (april 1939, verzet), Zilvervostoernooi 1940.
    Twijfel: VVV–VOS 7-0 (12-9-1937) heet in de NVC "oefenwedstrijd", maar de NVC van 10-6-1938 noemt VOS als vorige
    tegenstander in het LVB-wisselschild 1937-38.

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
    Schreurs) in `spelers`. VVV–UVV 25-4-1937: Nass niet in de opstelling; de aangekondigde opstelling (NVC 24-4, als bron toegevoegd)
    en het verslag staan in de notitie. (16-12-2026: de eerder genoemde "albumfoto" is uit de notitie gehaald; de bron
    daarvan is niet terug te vinden en de club heeft zo'n album niet.)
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
- Jozef Theuws (16-12-2026, opgave Dave: bidprentje) in `pipeline/personen_extra.json`: volledige naam Joseph Marie
  Lambertus Theuws (roepnaam Jos, 'Juupke'), geboren in Blerick (ook voetbal.com), overleden in Venlo. Geboorte- en
  sterfdatum (15-12-1934, 4-5-2006) stonden er al en kloppen met het bidprentje; Wikidata (15-09-1934) wijkt af en is fout.
- Weergavenaam (16-12-2026, besluit Dave): `jozef-theuws` heet op de site **Jos Theuws** (roepnaam volgens het bidprentje).
  Nieuw veld `naam` in `personen_extra.json`; `build_data.py` zet die naam pas aan het eind (spelers, staf en de
  doelpuntentekst `raw`), zodat bronnen nog op 'Jozef Theuws' koppelen en het ID gelijk blijft. Bijschriften in
  `catalogus.json` en de gemeentearchieflijst ('Jozef'/'Josef Theuws') ook naar Jos Theuws. Volledige bouw: alleen de naam verandert.
- Janus van Rooij (16-12-2026, opgave Dave: bidprentje): geboren en overleden in Venlo (`personen_extra.json`). Geboorte- en
  sterfdatum (7-10-1930, 4-8-1996) stonden er al en kloppen; de geboortedatum ook bij Wikipedia (seizoen 1954/55).
  Volledige naam Janus van Rooij: Janus was zijn echte voornaam, geen roepnaam (bevestigd door Dave).
- Jan van Overdijk (bestuur, 16-12-2026, opgave Dave: bidprentje) in `pipeline/club.txt`: geboren 30-11-1923 en overleden
  18-3-2011, beide in Venlo; notitie: begin jaren zestig penningmeester van VVV, daarna 44 jaar lid van VVV'03. Bestuursseizoenen
  (1964-1967, historiesite) ongewijzigd.
- Bidprentjes Gemeentearchief Venlo (16-12-2026, verzoek Dave): 35 personen gevonden; plaatsen, 8 sterfdatums en 2 geboortedatums
  aangevuld (spelers in `personen_extra.json` met `een_bron: true`, clubmensen in `club.txt`). `build_data.py`: `personen_extra`
  accepteert nu `een_bron` en vult een ontbrekende `dd` aan (nieuw veld `pbron_een`). Werkwijze en open punten: `docs/GEMEENTEARCHIEF.md`.

- Grothausen = Jo Grothauzen (besluit Dave 16-12-2026, bidprentje: * Venlo 27-03-1919, † Venlo 20-03-1996, 'vroeger actief gevoetbald bij
  V.V.V.'); weergavenaam via `personen_extra.json`, dat nu ook een ontbrekende geboortedatum `b` aanvult. Willy Heger: prentje bevestigt 1928.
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

- Blok Gijs Nass 1939-40 t/m 1953-54 (16-12-2026, opdracht Dave: "voer alle wedstrijden en opstellingen in, ook de oefenwedstrijden").
  Bron: het seizoensonderzoek in Dave's Sheet (Delpher, SRU-API; per duel het bewijs en de krant), alle seizoenen 1939-40 t/m 1953-54.
  - **Nass in 294 duels ingevoerd** (252 officieel, 42 oefen/toernooi), alleen waar de krant bevestigt dat hij speelde ("Ja").
    Alleen aangekondigd ("waarschijnlijk wel", 11 duels) of onbekend: niet in `spelers`, wel in `spelers_notitie`. Niet gespeeld
    (7 duels, bijv. Sittardsche Boys 17-11-1940, De Valk 21-9-1941, BVV 1-12-1946): reden in `spelers_notitie`.
  - **Opstellingen** uit 32 verslagen (vooral 1939-44). Namen die niet eenduidig bij één persoon horen (`Heger`, `J. Heger`, `Jos. Heger`,
    `W. Heger`, alle Holthuysens, `Berg`/`v.d. Berg`, `Van Rooij`/`Van Roy` in de jaren '40, `Jansen`, `Willems`) staan in `genoemd`.
    Koppelingen: Bouten = Pierre Bouten, Brinkman = Hay Brinkman, Verbruggen = Nol Verbruggen, Tilmans (1951) = Sef Tilmans,
    Lommen/Sijbers (M.) = Jeu Lommen/Jeu Sijbers. Nieuwe personen (alleen achternaam): Backus, Carlier, Groenendaal, Grothausen, Huys,
    Joosten, Keizers, Kliphuis, Kluitenberg, Lamberights, Palmen, Pleunis, Pollux, Van der Veen, en Leen Deckers.
  - **Doelpunten:** bestaand scoreverloop (voetbalarchieven) met maker "Nass"/"Nas"/"Nan" gekoppeld aan Gijs Nass. Bij 89 duels zonder
    scoreverloop staan alleen de doelpunten van Nass in `ev` (stand en minuut waar de krant ze geeft; in `spelers_notitie` vermeld).
    **Drie verschillen** met voetbalarchieven niet aangepast, alleen als `notitie` bij het doelpunt: Limburgia–VVV 23-9-1951 (0-1
    Carlier; De Tijd: Nass), NEC–VVV 4-11-1951 (1-1 Van Rhee; Het Huisgezin: Nass), BVV–VVV 12-10-1952 (1-1 De Meulemeester;
    Limburgsch Dagblad: Nass). Besluit Dave.
  - **55 nieuwe duels:** KNVB-beker 1943 voorcompetitie (Roermond, Weert, SVB, Wit-Zwart) en 1948 (Wilhelmina'08, De Valk, Eindhoven,
    Velocitas); toernooien VVV-Cup 1946, Zilveren Bal 1947/1949/1951, Gouden Bleijerheide-beker 1948, Zilveren Steen 1949 (prijs),
    VDZ-toernooi 1949 (prijs), Festival of Britain 1951 (Wales), Mgr. Simons-toernooi 1953; en oefenduels 1941-1953. Negen zonder
    uitslag (`uitslag ontbreekt`). Waubachse Boys (beker) kreeg de datum 7-5-1950.
  - Nass nu: amateur 276 officiële duels, 148 doelpunten; totaal 541 duels, 161 doelpunten. `check.py` 0 fouten; `test_claude.js`
    260/260 (de vaste verwachting "4 duels Zilveren Bal" leest nu het aantal uit de data).
  - **Oefenduels 1955-59 (16-12-2026):** de 45 oefenduels van 1-7-1954 t/m 8-11-1959 zonder opstelling uitgezocht in Delpher, omdat de club
    Nass op 8-11-1959 (VVV–NAC) zijn 600ste wedstrijd liet spelen (telling secretaris W. Bruens, Het Parool 7-11-1959) en de data er
    toen 512 had. Nieuw bestand `pipeline/kranten_oefen_1955_59.json` (zelfde vorm als `kranten_1954_55.json`, plus `lu`-regels
    `[naam, basis, wissel]` en per duel de verantwoording `nass`): **Ja 21** (volledige opstelling bij SC Enschede 18-11-1956 en THOR
    Waterschei 15-8-1958; invaller bij Bahia 18-5-1957 en Ajax 3-8-1957; 4 doelpunten), Nee 2 (TSV 11-8-1957, Limburgse amateurs
    14-6-1959), alleen aangekondigd 7, onbekend 15. Delpher-bronnen in `wedstrijd_bronnen.json`. Nass t/m 8-11-1959 nu 533.
    De foto in de beeldbank met '8 okt 1959' hoort bij 8-11-1959 (alle kranten).
  - **77 onbekende officiële amateurduels opnieuw nagezocht (16-12-2026)**, nu in alle kranten in Delpher (niet alleen de regionale):
    Ja 5 (Helmond 7-11-1943, Helmond 16-1-1949, LONGA 16-9-1951, LONGA 19-4-1954, Bleijerheide 25-4-1954), Nee 1 (Helmondia 15-5-1938,
    opstelling in de Helmondsche Courant zonder Nass), en bij 9 duels uit 1940-43 alleen de aangekondigde opstelling met Nass (notitie,
    niet ingevoerd). Helmond–VVV 16-1-1949: de 1-3 staat bij Schreurs (voetbalarchieven), het DvNL geeft hem aan Nass (notitie bij het
    doelpunt, niet aangepast). Nass t/m 8-11-1959 nu 538 duels in de data.
  - **Besluit Dave 16-12-2026: alleen aangekondigd telt voorlopig als gespeeld** (vastgelegd in AFSPRAKEN). Gijs Nass toegevoegd aan
    `spelers` bij 19 amateurduels (14 officieel, waaronder ESV 19-2-1939 'VVV stelde zich volledig op', en 5 oefen/toernooi 1940) en
    aan 7 oefenduels 1957-59 in `kranten_oefen_1955_59.json`. Nass t/m 8-11-1959 nu 564 duels; amateur 295 officieel, totaal 560.
  - **Ontbrekende oefenduels gezocht (16-12-2026)**: Delpher per seizoen 1940-41 t/m 1955-56 (VVV + Venlo + vriendschappelijk/toernooi/
    ten bate e.d.). Zeven nieuwe duels: VVV–Helmondia 0-2 (14-9-1941, Verheggen-trofee, Blerick), MVV–VVV 6-1 (29-4-1945, ten bate van
    Venlo), Helmond–VVV 6-3 (30-9-1945, om een beker), VVV–Sportclub Emma 1-3 (15-5-1949), RFC Roermond–VVV 0-0 (za 26-8-1950),
    Hereford United–VVV 5-1 (14-5-1951, Festival of Britain; Nass speelde) en Stormvogels–VVV 4-1 (16-8-1953, Zilveren Bal). Alleen bij
    Hereford is Nass bevestigd; bij de andere zes is de opstelling onbekend. Jeugdtoernooien (1942, 1946, 1948, 1951, 1952) niet
    ingevoerd. Voor 1954-56 geen ontbrekende oefenduels gevonden. Nass t/m 8-11-1959: 565.
  - VVV–UVV 25-4-1937: de 'foto uit het album van Gijs Nass' is uit de notitie gehaald (bron niet terug te vinden; Dave: zo'n album
    is er niet bij de club).
  - **Open:** Kolping–VVV 31-10-1943: NVC 0-6, database 0-5 (niet aangepast). Datum bij benadering: Merthyr Tydfil 1951, ADO 1952,
    Juliana 1953 (beslissende finale). Kolping 8-6-1941 in Venray: vermoedelijk Kolping SDW.

**Openstaand**
- **Oprichters, twijfelgevallen voor Dave (2-1-2027):** niet gekoppeld, met advies:
  - ~~Joechem Goud – speler Goudt (22-4-1906): enige Goudt, maar geen voorletter bij de speler. Advies: waarschijnlijk koppelen.~~ Besluit Dave 2-1-2027 "ja koppel goudt maar": gekoppeld (waarschijnlijk), speler heet nu Joechem Goudt.
  - Harrij Drost – speler Drost (6-1-1907): in januari 1907 waren er J. en H. Drost. Advies: niet koppelen.
  - Sjaak en Sjang Truyen – speler Truijen (1910-11): twee kandidaten. Advies: niet koppelen.
  - Toën Haanen – speler Haanen (1917-18): A. Haanen is lid in 1907 en 1909, de speler tien jaar later zonder voorletter. Advies: niet
    koppelen tot een opstelling de voorletter geeft.
  - M. Toebosch – speler Toebosch (1910-11): de ledenopgave van 1909 heeft "H. Coebosch" (vermoedelijk H. Toebosch). Advies: niet koppelen.
  - zonder kandidaat in de data: Louis Dielen (speler Dielen is Wilhelm), Sjarel Hendrickx, Bér Janssen (speler Jansen 1907 is H.), Sef
    Laemers, Tiesum Lebesque, Handrie en Sjaak Winters, Louis Engels, Jeu en Jep Geominy.
- **Lebesque en de eerste voorzitter, voor Dave (2-1-2027):**
  - Tiesum Lebesque: de lijst van gehuldigde oprichters (Dagblad voor Noord-Limburg 27-4-1953, nagelezen) heeft "Al. Lebesque" en daarnaast
    "L. Lebesque"; de "M." uit De Sportkroniek 27-4-1953 kon ik niet nalezen (Delpher-zoeken via SRU en delpher.nl is vanuit de pipeline
    geblokkeerd, zonder vindplaats kan ik het artikel niet ophalen). `naam_1953` en `koppeling_onzeker` daarom ongewijzigd. Geboorte en
    overlijden kent het oprichtersmodel niet; niets ingevuld. Met de Delpher-identifier van De Sportkroniek zet ik "M. Lebesque" om.
  - eerste voorzitter: de kranten van 1938 en april 1963 die Tiesum Lebesque de eerste voorzitter noemen, kon ik niet vinden (geen
    vindplaats, zoeken geblokkeerd). Onze twee artikelen van 1938 (Limburger Koerier 25-1-1938, Nieuwe Venlosche Courant 31-1-1938)
    noemen geen eerste voorzitter. Wat we wel hebben: Nieuwe Venlosche Courant 26-1-1928 (25 jaar na 1903, het dichtst bij de
    oprichting): eerste bestuur M. van Gasselt (voorzitter), Jac. Winters, H. Drost. Advies: M. van Gasselt laten staan; de
    bronnen van 1938 en 1963 (35 en 60 jaar na 1903) met vindplaats aanleveren, dan noteer ik neutraal dat de bronnen verschillen. Zou
    Tiesum de eerste voorzitter zijn, dan verklaart dat de open vraag waarom voorzitter M. van Gasselt niet bij de oprichters staat
    (de 1928-lijst kan een latere voorzitter noemen), maar dat is nu niet bewezen; de open vraag blijft.
- **1903 – juli 1910, voor Dave (1-1-2027):**
  - ~~Faassen (1906-1909, `faassen`) en Faessen (H. Faessen, 1910-1915, `faessen`): de ledenopgaven geven H. Faassen (1907) en
    H. Faessen (1909). Advies: samenvoegen tot één persoon. Nu apart gelaten.~~ Besluit Dave 1-1-2027: samengevoegd (zie Af).
  - "Breuers" in 1907 staat als Th. Breuers (de enige Breuers in de ledenopgave van januari 1907), niet als Gerard Breuers (geboren
    1896). Advies: zo laten; of hij oprichter Theij Breuers is, is niet bewezen.
  - Drost (1907): in de ledenopgave staan J. en H. Drost. Jansen (1907): ledenopgave H. Janssen. L. v. Wijlick (1907) en Van Wijlick
    (1933), Lebesque (ledenopgave L. Lebesque, oprichter Louis Lebesque), Carman (L.), Hutgens (L. of J.), Poos (L.): allemaal apart
    gehouden. Advies: zo laten tot een bron de voorletter geeft.
  - keeper Dielen (HBS – VVV 3-4-1910): W., L. of H. Dielen (alle drie lid in 1909). Advies: niet koppelen.
  - Buskes op 22-5-1910: viel "om Venlo niet te verzwakken" uit het Limburgsch elftal; waarschijnlijk speelde hij voor VVV. Advies: laten
    tot een verslag hem noemt.
  - niet ingevoerd: VVV – Quick 10-2 (10-5-1908) en het gecombineerde elftal tegen Geldern 0-2 (15-8-1909), omdat niet zeker is dat het
    het eerste elftal was (advies: niet invoeren); duels zonder cijfers (Hilden 2-12-1906, Krefeld 19-5-1907 en 12-9-1909, M'gladbach
    13-2-1910) en alleen aangekondigde duels; initialen (H. J., R. de H., D. W.), "Matie", "de heer E." en Snep als speler.
  - tegenspraken, nu zo gelaten: 13-9-1908 4-1 (NVC, verslag) of 5-1 (LK, slecht leesbaar): advies 4-1; 8-8-1909 3-2 (NVC) of 4-2 (LK):
    advies 3-2; 3-5-1908 plaats Krefeld (afgeleid): laten; 28-11-1909 rust 2-0 (NVC) of 2-1 (Het Sportblad, dat ook de makers anders
    geeft): advies 2-0 invullen met het scoreverloop van de NVC.
- ~~**Wilhelmina – VVV 13-11-1910, voor Dave (1-1-2027):** 2-1 laten staan of op 2-2 zetten?~~ Besluit Dave 1-1-2027: de uitslag blijft 2-1 en telt als 2-1, met "(2-2)" erachter in de weergave (`na_protest: [2, 2]`; gedaan door C, 1-1-2027)
- **A. Berendsen (1910) en Toon Berendsen, voor Dave (1-1-2027):** in het Voetbal-jaarboekje 1910-1911 staat A. Berendsen (Venlo) als
  naam achter VVV op de LVB-ledenlijst (vermoedelijk het secretariaat). Speler Toon Berendsen (`berendsen`, Antonius, geboren
  28-2-1894) was toen 16, en bij hem staat "A. Berendsen" al als schrijfwijze. Niet gekoppeld; de clubmens heeft een eigen ID
  (`a-berendsen`). Advies: apart laten tot een bron de functie of voornaam geeft (een vader of familielid ligt voor de hand).
- **1943-44, voor Dave (1-1-2027):**
  - ~~**Helmond – VVV 5-12-1943, de 1-1:** bij ons Nass; NVC 6-12-1943 Jan Heger, De Zuid-Willemsvaart de linksbinnen.~~ Afgehandeld
    1-1-2027, besluit Dave: "zet op jan heger". Maker is nu Jan Heger; de notitie noemt ook de Limburger Koerier van 6-12-1943, die Nass
    geeft (de oorspronkelijke bron van onze Nass). Nass blijft in de opstelling. Officieel 1943-44: Nass 21, Jan Heger 13.
  - **TSC – VVV 21-5-1944, de 2-4:** bij ons Nass, zoals de NVC; de Limburger Koerier, NTC en De Nieuwe Koerier noemen "de linksbinnen"
    (meestal Jan Heger). Advies: Nass laten staan (eigen krant, met naam).
  - Verder wijkt geen bestaande maker af van het onderzoek.
  - **G. Brinkman / Hay Brinkman:** de NVC schrijft in 1943-44 steeds "G. Brinkman"; wij hebben Hay Brinkman (ook 1946-53) en Sjraar
    Brinkman, geboren 1920. "G." zou bij Sjraar (Gerard) kunnen passen. Geen bewijs gevonden; niet samengevoegd of gesplitst. Advies: een bron
    met voornaam of geboortejaar van de keeper van 1943-44 zoeken (bidprentje, jubileumboek).
  - **M. Holthuyzen = Jeu Holthuijsen:** zo ingevoerd volgens het besluit van 29-12-2026 (Jeu = Mathijs; "M." past).
  - **Willems (1944)** en **H. Willems (1948-50)**: niet samengevoegd; geen voornaam in 1944.
  - **Alleen aangekondigd, geen uitslag gevonden** (niet ingevoerd): VVV – SVV Schiedam 5-9-1943, VVV – Eindhoven 23-1-1944,
    Servatius – VVV-combinatie 11-6-1944 (Venray), VVV – Maurits 15-8-1944, VVV – PSV 20-8-1944, PSV – VVV 27-8-1944. Op 2-9-1944
    meldt de NVC dat VVV voorlopig geen wedstrijden meer speelt.
- **1925-26, voor Dave (1-1-2027):**
  - ~~**Makers Longa – VVV 11-10-1925 (4-3):** drie lezingen; advies 1-1 en 4-2 Schlüter, 4-3 zonder naam.~~ Afgehandeld 1-1-2027,
    besluit Dave: "ja 4-3 zonder maker en klarenbeek laten staan." De 4-3 heeft geen maker (uitleg: TC Klarenbeek, NTC Pannemans, NVC
    geen naam); 1-1 en 4-2 blijven Schlüter met de afwijkende lezingen; Klarenbeek blijft in de opstelling.
  - **Doelman 9-5-1926 (Gudok – VVV):** de Tilburgsche Courant schrijft "Delsing in 't V.V.V.-doel", zonder voorletter; de NTC noemt hem
    niet. Geen hard bewijs welke Delsing; J. Delsing (Joep Sr.) blijft staan (regel: de doelman uit het verslag geldt; J. Delsing was de
    oud-doelman en in 1925-26 "leider" van VVV volgens de aankondiging NTC 10-10-1925).
  - **Niet gespeeld of alleen aangekondigd (niet ingevoerd):** 27-9 VVV – Boxtel (→ 10-1), 22-11 Zaltbommel – VVV (→ 21-3), 29-11
    VVV – Gudok (→ 14-3), 6-12 PSV – VVV (ijs, → 7-2), 17-1 PSV – VVV en 24-1 VVV – Gudok, 28-3 Gudok – VVV (→ 9-5), 2-5 VVV – De Valk
    (door VVV afgezegd), 4-7-1926 tegen de combinatie TSV/TAC (geen uitslag), een VVV-combinatie tegen (vermoedelijk) Lintfort.
  - **Combinatie-elftal 2-5-1926:** "V.V.V.-comb." – M.Gladbach 2-1 (NVC 3-5-1926; Klarenbeek en gast Linssen scoorden). Niet ingevoerd;
    invoeren alleen als Dave een combinatie-elftal als VVV-duel wil tellen.
  - **Clubnamen:** "Oberhausen-Styrum" (9-8-1925) en "Oberhausen" (6-9-1925, de NVC noemt geen andere naam) staan apart; of het
    dezelfde club is, staat niet in de kranten. "Amsterdamsch elftal" (5-4-1926) is een gelegenheidsploeg in plaats van AFC.
- **1923-24, vragen voor Dave (31-12-2026):**
  - **Doelman 20-1-1924 (VVV – Helmond 0-2):** alleen het Eindhovensch Dagblad noemt een doelman: "Hertzberger en Delsing zijn op hun
    post" en "voor Delsing onhoudbaar". De NVC en de Limburger Koerier van 21-1 noemen geen doelman en geen Heger, en ook geen Delsing als
    back; wel noemt de Limburger Koerier een VVV-invaller. In de data staat J. Delsing (Joep Delsing Sr.), terwijl dit seizoen verder
    alleen M. Delsing (back) speelt. Advies: laten staan. J. Delsing was de VVV-doelman in 1922-23 en stond ook op 9-5-1926 in doel;
    een oud-doelman als invaller voor de doelman past bij de invaller van de Limburger Koerier, en onze regel is dat de doelman uit het
    verslag geldt (besluit Dave 30-12-2026). Niets gewijzigd; graag beslissen.
  - **Schmidt (4-11-1923, verving back Delsing) en Schmidtz (17-2-1924, invaller):** waarschijnlijk A. Schmitz (back, aangekondigd op
    30-9-1923; elders "Schmits"), maar niet bewezen. Nu onder genoemd.
  - **Holthuyzen/Holthuijzen (spil 27-4, 11-5, 1-6-1924, maker 27-4):** in 1922-23 en op 9-3-1924 speelde een Holthuysen bij VOS. Niet
    gekoppeld aan de VVV-doelman Holthuysen van 1936-1943. Nieuwe persoon maken?
  - ~~**Zilveren Bal 1924 als prijs?** VVV won de finale (prijzen uitgereikt, NVC 28-6-1924). Niet als `prijs` ingevoerd, omdat de erelijst
    dan "Zilveren Bal" toont naast de heel andere Zilveren Bal van Rotterdam (1954). Graag beslissen (eventueel als "Zilveren Bal (Venlo)").~~ (besluit Dave 31-12-2026: "Dan niet op erelijst, en wel kenmerk apart regionaal toernooi was": toernooi nu "Zilveren Bal (regionaal)", geen `prijs`)
  - **Niet ingevoerd:** VVV – Borussia Mönchengladbach (26-12-1923, liefdadigheidsduel op Tweede Kerstdag, eerst zou het Düren worden;
    geen uitslag gevonden); het afgelaste VVV – VOS van 23-12-1923 (de volledige aangekondigde opstelling is niet gebruikt). NOAD diende
    na de finale van de Zilveren Bal protest in wegens spelers die niet speelgerechtigd zouden zijn, en trok het daarna in.
  - Niet gevonden: scheidsrechter van 23-9-1923, 27-4 en 11-5-1924 en van de finale; makers bij Boxtel – VVV (23-9) en de 2-1 tegen TAC
    (12-8-1923); volledige opstellingen van de meeste duels; NVB-beker en Limburgse beker.
- **1924-25, vragen voor Dave (31-12-2026):**
  - **13-4-1925 tegenstander:** de kop van het NVC-verslag is slecht leesbaar ("DISSELDORF 01"); ingevoerd als "Düsseldorf 04". Welke
    Düsseldorfse club het was, is niet zeker.
  - **"Karel" 15-3-1925:** Karel Paes of Karel Brüll? Nu onder genoemd.
  - **Heger zonder voorletter als veldspeler** (9-11-1924 maker van de 1-0, 14-9 eigen doelpunt, 22-2-1925): S. Heger of nog een Heger
    ("D. Heger" in het Eindhovensch Dagblad 11-10-1924)? Nu onder genoemd.
  - **"Leo", de rechtsback van 10-8-1924**, en Van Gasselt zonder voorletter (3-8, 10-8, 7-6-1925 maker 2-0): waarschijnlijk L. van
    Gasselt, maar niet bewezen; onder genoemd.
  - **Niet ingevoerd:** VVV – Stralen 5-0 (Pinksteren 1925, alleen een uitslagenlijst, niet zeker het eerste elftal); alleen aangekondigd
    VVV – Roosendaal (24-8-1924, niets gevonden); niet gespeeld BVV 2 – VVV 18-1-1925 (terrein afgekeurd; gespeeld 1-3), VVV – Alliance
    21-5-1925, NAC – VVV 7-6-1925 (Monopole-Heidsieckbeker; geen toestemming van de NVB, NOAD viel in), VVV – Wilhelmina 14-6-1925.
  - Niet gevonden: verslagen van 5-10 en 16-11-1924 en 1-3-1925 (alleen uitslagen); VVV-namen en de laatste twee goals van VSC – VVV
    2-11-1924; volledige opstelling van veertien duels.
- ~~**VVV – RVV 3-0 (1-4-1918):** datum 1-4 laten staan (besluit Dave 31-12-2026: "laat op 1 april staan").~~
- **1917-18, vragen voor Dave (31-12-2026):**
  - **Kinheim – VVV 0-5 (14-4-1918, KNVB-beker):** de 5-0 en "VVV trekt zich terug. Reglementaire uitslag." komen alleen van
    voetbalarchieven.nl (KNVB-beker 1917-1918). De Nieuwe Courant 15-4-1918 drukt "Kinheim—V.V.V. — —" zonder sterretje voor "gewonnen
    gegeven"; de reden dat VVV wegbleef staat in geen gevonden krant. Niets gewijzigd.
  - **VVV – RVV 3-0:** ingevoerd op 1-4-1918 (aangekondigd voor Tweede Paasdag); het verslag (Limburger Koerier 18-4-1918) noemt geen datum
    en staat naast MVV – EDO van 14-4. Graag beslissen of 1-4 blijft.
  - **VVV – Officieren 0-3 (24-3-1918?):** niet ingevoerd. Alleen afgeleid: de aankondiging van de return (NVC 15-6-1918) spreekt van "de
    toen geleden 3—0 nederlaag"; de krant van 23-3-1918 kondigt een duel tegen officieren aan zonder datum en zonder uitslag.
  - **Alleen aangekondigd of combinatie, niet ingevoerd:** TVV – VVV (Limburgse beker, 2e ronde, ingeloot voor 9-9-1917; VVV 1 speelde die
    dag in Eindhoven), VVV 1 – VVV 2 (28-4-1918), VVV – NOAD (5-5-1918), VVV – Officieren (16-6-1918), VVV-combinatie – VIOS (21-4-1918),
    VVV-combinatie – TAC (21-7-1918) en VVV – Eindhoven (25-8-1918): geen uitslag gevonden.
  - **"Jan van Gasselt"** (Nieuwe Tilburgsche Courant 29-10-1917, NVC 17-11-1917) lijkt dezelfde als Jeu (M.): bij VVV – Wilhelmina mist de
    NVC "Jeu" en de NTC "Jan". Niet gekoppeld; "J. v. Gasselt" in de aankondiging van 12-5-1918 staat in genoemd.
  - **Eggen** (doelman in de aankondiging van VVV – Quick 12-5-1918, nieuw ID `eggen`): MSV had in december 1917 ook een doelman Eggen
    (Limburger Koerier 17-12-1917). Of dat dezelfde is (als gast), is niet bekend.
  - **Scheidsrechter 16-9-1917:** aangewezen was P. Breuer (rf blijft "Breuer"); het Bossche verslag noemt "den heer Beumer" (OCR).
  - **Clubnamen:** Heerlen 1918 staat als `Heerlen` (V.V. Heerlen, LVB-eersteklasser, "jeugdig"), niet gekoppeld aan VV Heerlen '16 of
    Heerlen Sport: geen bewijs gevonden. (E.V.V. 1916-17 is inmiddels FC Eindhoven, zie Af.)
- **1905-06, niet zelf nagelezen (31-12-2026):** De Nieuwe Koerier (Roermond) van 18-5, 31-5, 19-8, 22-8, 23-12 en 27-12-1905 staat op
  archieven.nl, dat vanuit deze omgeving niet bereikbaar is; die berichten zijn niet als bron opgenomen. De Limburger Koerier van 17-5-1905
  (uitslag 5-0) staat al als bron, maar het artikel MMKB23:001156114:mpeg21:a00017 bevat in de OCR alleen ander Venlo-nieuws; geen link toegevoegd.
- **MFC – Venlo 5-0 (De Courant 9-10-1906):** niet als duel ingevoerd. Na de terugtrekking van 4-10-1906 vervielen alle wedstrijden; een
  reglementaire uitslag is niet bewezen. Dit is iets anders dan `teruggetrokken` in `niet_gespeeld.json` (een vastgesteld duel waarvoor VVV niet
  opkwam en dat als nederlaag telt): hier trok VVV de inschrijving voor de hele competitie in.
- **Oprichting, verschil met het onderzoek:** `oprichting.json` vraagt (open_vragen) of Concordia VVV onder een andere naam was. De Venloosche
  Courant van 19-3-1905 schrijft: "De Voetbalclub 'Concordia' alhier heeft eene geheele reorganisatie ondergaan en is thans Voetbalclub T.H.O.R."
  Concordia werd dus THOR, geen VVV. Niet gewijzigd; voor Dave. **Afgehandeld (D, 31-12-2026, besluit Dave "Zet Concordia erbij"):** tijdlijnregel
  1905-03 met de bron van 19-3-1905, open vraag ingekort tot de naam V.V.V.; zie D.
- **1914-15, vragen voor Dave (30-12-2026):**
  - **Vullinghs 1914-15:** zonder voorletter blijft hij in `genoemd`; alleen 24-1-1915 is F. Vullinghs (Limburger Koerier 29-1-1915:
    "die Frans niet onbenut laat"). Paes 1914-15 is afgehandeld (Henri Paes, zie Af).
  - **Delsing:** keepte in 1914-15 bij V.I.O.S. (Nieuwe Venlosche Courant 19-6-1915) en werd in augustus 1915 als bondslid voor VVV
    voorgesteld (Bredasche Courant 25-8-1915). Dat past bij Joep Delsing Sr.; zijn notitie "eerste duel in het eerste elftal 12-4-1914"
    (Zeelandia, ook 13-4-1914 Preussen) is daardoor niet zeker: als niet-bondslid, of een andere Delsing? Niets gewijzigd.
  - **Voorzitter:** `club.txt` heeft "Van Straeten"; de Nieuwe Venlosche Courant van 21-7-1914 schrijft "Kapitein F. van Straten"
    (geïnstalleerd 19-7-1914). Zelfde persoon; spelling niet gewijzigd.
  - **Bijnamen:** "Hakke" = H. van Gasselt (NVC 20-4-1915: "den robusten H. van Gasselt ... Hakke") en "Jeu" = M. van Gasselt
    (NVC 31-12-1914, 26-5-1915). Nog niet in `bijnamen`, omdat er voor H. en M. van Gasselt nog geen persoonsrecord is.
  - **Niet ingevoerd:** combinaties (Constantia – VVV-combinatie 2-5 op 20-9-1914, VVV-combinatie – VSC 1-3 op 4/5-4-1915, De Valk –
    VVV-combinatie 2-0 op 30-5-1915), lagere elftallen en alleen aangekondigde duels (2-8 en 23-8-1914, GSC – VVV 10-1-1915 uitgesteld,
    militairen 31-1-1915 afgelast, VVV – GSC 14-2-1915 niet gespeeld, VVV-combinatie – VSC 27-6-1915 zonder uitslag).
  - **Gestaakt duel 15-11-1914:** staat op `c: "X"` met de uitleg in de notitie, maar zonder het label `gestaakt`: de regel in
    `gestaakte_duels.json` zou de test "vijf gestaakte duels" in `test_stats.py` (rol C) laten mislukken (zie Klaar voor andere chat).
- **Baas (1917-18) mogelijk = Paes/Paas (advies voor Dave, niet samengevoegd):** de NVC drukt in september en oktober 1917 vier keer
  "Baas" op de tweede plaats van de voorhoede, naast Tilmans; in 1918 staat daar "Paes" (NVC) of "R. Paas" (Limburger Koerier 17-8-1918).
  Twee kranten schrijven in 1917 wel echt "Baas"; "R. Paas" past bij geen bestaand ID (mogelijk K., Karel Paes). `pos_fix` Baas blijft A
  (drie duels voor, één als back op 20-1-1918).
- **SVB, SV Blerick en Blerick:** door D samengevoegd tot SV Blerick (db63850), met het bewijs dat B aanleverde (Limburger Koerier
  26-3-1930, NVC 2-10-1931, Dagblad voor Noord-Limburg 3-7-1950 en 25-7-1955, Limburgsch Dagblad 14-8-1959, Gazet van Limburg 7-5-1948). Afgehandeld.
- **Toeschouwers `a` invullen (B zelf):** A geeft `a` bij amateurduels nu door; het aantal staat nog alleen in de notitie bij o.a.
  De Valk–VVV 13-3-1938 (ca. 7500), VVV–De Valk 21-11-1937 (ca. 3000), GSC–VVV 10-5-1914 (ca. 1200), VVV–Alemannia 24-8-1913
  (ca. 1500), Tegelen–VVV 16-1-1927 (ca. 2000), Helmond–VVV 13-2-1927 (ca. 2500), Longa–VVV 10-4-1927 (bijna 3500),
  VVV–Helmond 12-3-1933 (meer dan 3000) en Tegelen–VVV 7-1-1934 (ruim 3000). Nog in de brondata zetten.
- **Drie open vragen aan Dave (notities in `amateur/wedstrijden.json`):** (1) r.873: speelde VVV zelf het vriendschappelijke duel tegen
  Helmond op de dag van de niet gespeelde finale tegen Willem II 2? (2) r.1062: datum van VVV–Rolduc, vermoedelijk zondag 26-7.
  (3) r.1339: uitslag tegen de Roermondse combinatie, 3-2 (Nieuwe Venlosche Courant, gevolgd) of 4-2 (Limburger Koerier).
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
    1907-01-13: "eersten competitie-wedstrijd"; 1907-03-27: kampioen 2e klasse). **Afgehandeld:** besluit Dave 19-12-2026: alleen 1906-07 is het eerste kampioenschap; A heeft
    `oprichting.json` en de tijdlijn aangepast (eerste competitie en eerste kampioenschap bij 1906-07, met een notitie over de terugblikken).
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
  - **Faessen** (H. Faessen, oudste speler) staat los van "Pierre Faessen" en Karel Faasen. (Correctie 1-1-2027: een "Faassen" in 1922-23 bestaat in de data niet; de enige "Faassen" was die van 1906-1909, nu samengevoegd met H. Faessen.)
  - **"Wielke"** is een bijnaam van een doelpuntenmaker (3 duels); de speler is niet geïdentificeerd.
  - ~~**Wilhelmina–VVV 13-11-1910 (2-1):** het protest van VVV tegen een afgekeurd doelpunt werd op
    8-4-1911 toegewezen. Niet gevonden of het doelpunt alsnog telde (2-2) of dat er werd overgespeeld.~~ (besluit Dave 1-1-2027: telt als 2-1, weergave met "(2-2)"; C)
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
  - ~~**1942-43: doelpuntensom 51-15, eindstand zegt 50-15.**~~ Opgelost 1-1-2027: VVV – Tivoli 14-2-1943 is 5-0, niet 6-0 (zie Af).
  - ~~**1943-44: VVV–Kolping SDW (thuis) ontbreekt.** Uit de eindstand (14-4-0, 73-20) volgt een
    thuisoverwinning van 11-0, maar de datum en uitslag zijn niet in een krant teruggevonden; niet
    ingevoerd.~~ Opgelost 1-1-2027: 11-0 op 4-6-1944 (NVC 5-6-1944), zie Af.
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

- **Wacht op Dave (30-12-2026, dubbele clubnamen):**
  - Enschede (13-2-1938, 18-4-1949, 21-8-1949) / SC Enschede: de kranten noemen de tegenstander "de Oostelijke eersteklasser Enschede"
    (NVC 14-2-1938, Dagblad voor Noord-Limburg 19-4-1949), en in 1955 schrijft het Dagblad voor Noord-Limburg ook "Enschede" voor
    SC Enschede. Geen gelezen bron noemt "Sportclub"; de zoekdienst van Delpher was niet bereikbaar. Advies: samenvoegen met naam van
    toen zodra één bron "Sportclub Enschede" (of S.C. Enschede) noemt; Enschedese Boys is een andere club en staat apart.
  - Blerick (KNVB-beker 25-4-1948, Maas- en Roerbode) / SV Blerick: niet samengevoegd. De bron (archieven.nl) was niet te openen en er
    waren meer Blerickse clubs (in de data ook SVB en de combinatie Irene/Blerick). Ook SVB (9 duels, 1940-44) en SV Blerick lijken
    één club (1958: "op het terrein van SVB in Blerick"); niet gevraagd, dus niet samengevoegd.
  - Roermond 31-7 en 7-8-1927 (alleen uitslagenlijst De Nieuwe Koerier, archieven.nl): niet vast te stellen welke club; blijft "Roermond".
    Roermond 11-1-2000 is proftijd (A).
- **Wacht op Dave (30-12-2026, 1916 en 1922):**
  - Doelcijfers VVV in de kranten wijken af; de stand blijft zoals hij is: 1915-16 nu 12-48 (voetbalarchieven.nl; Limburger Koerier
    10-5-1916 ook 12-48), De Courant 16-5-1916 12-47, De Telegraaf 15-5-1916 13-45 (slecht leesbaar). 1921-22 nu 17-47 (ook Eindhovensch
    Dagblad 13-6-1922 en NVC), Nieuwe Tilburgsche Courant en Bredasche Courant 17-48.
  - Niet ingevoerd (twijfel): NEC – VVV 1-0 (28-5-1916; volgens de NVC "5 eerste en 6 tweede elftallers"), 't Tweede – VVV-combinatie
    (25-5-1922, alleen aangekondigd), Constantia – VVV-Zwaluwen 3-0 (19-6-1922), toernooi Constantia 25-6-1922 (VVV – VOS 1-1, VVV won op
    strafschoppen, en VVV – 't Tweede 3-1; aangekondigd als VVV res.), VfB Bottrop zonder uitslag. Duels zonder VVV (promotiecompetitie 1916:
    NAC, MSV, Helmond, RVV; kampioenscompetitie 2e klasse 1922) zijn niet ingevoerd en niet als nacompetitie van VVV getoond.
- **Wacht op Dave (30-12-2026, seizoen 1916-17):**
  - Niet ingevoerd (geen uitslag, niet bewezen gespeeld): EVV – VVV 24-12-1916 (alleen aankondiging NVC 23-12) en VVV – Militair elftal
    17-6-1917 (aankondiging en advertentie NVC 16-6).
  - Andere duels om een beker van de LVB (besluit 30-12 geldt alleen de finale van 1916): in de brondata staat verder geen duel om de
    Limburgse beker. Verwant, alle `c: "V"`, `soort: "toernooi"`: Seriewedstrijden Limburgsche Voetbalbond (Roermond) 20-4-1908;
    LVB-wisselschild 6-9-1936, 5-9-1937, 12-6, 19-6, 26-6, 4-9 en 11-9-1938. De competitie van de LVB (1e klasse LVB) is `C` (18 duels).
  - Niet gevonden: opstelling bij MSV 3-9-1916, 't Gooi 29-10, Willem II 26-11 en 7-1, Velocitas 12-11 en 10-12, MSV 4-3, Wilhelmina 18-3,
    MVV 25-3; Middelburg 15-10 alleen uit de aankondiging (NVC 14-10).
- **Wacht op Dave (30-12-2026, Quaedvlieg):**
  - Niet bevestigd en niet ingevoerd: Quaedvlieg in MVV – VVV 25-11-1917 (het verslag noemt hem niet; geen aankondiging gevonden).
  - Zonder uitslag gevonden, niet ingevoerd: VVV – Eindhoven 7-10-1917 (aangekondigd, "Quaedvlieg als captain"), VVV – Quick
    (Nijmegen) 12-5-1918 (aangekondigd met Quaedvlieg), VVV – NEC 15-9-1918 (aangekondigd).
  - Opgave zonder eigen bron (alleen in de interne notitie): Hercules 1913-1917.
- **Wacht op Dave (30-12-2026, Delsing-onderzoek):**
  - Duels zonder uitslag (niet ingevoerd): 17-6-1917, 30-3-1919, 15-6-1919, 28-3-1920, 21-8-1920; twijfel: 14-4-1918 RVV,
    22-8-1920 MVV en Go Ahead; 2-5-1920 niet gespeeld.
  - 1953-54: Brinkman (Hay of Sjraar), Heger en Gubbels zonder voornaam staan in `genoemd`.

**Klaar voor andere chat**
- ~~**C – oprichters gekoppeld aan personen (2-1-2027, wens Dave "melding of symbool bij oprichters"):** velden `persoon`, `persoon_koppeling`, `persoon_grond`.~~ (gedaan door C, 2-1-2027: `opr` op de persoon, `persoon_grond` niet in data.json; zie C *Af*)
- ~~**D – standnotitie 1906-07 (1-1-2027):** Het Sportblad 14-3-1907 (p. 16) geeft de stand van afdeling 2C: VVV 4 2-2-0 17-8 6,
  Sparta 2 0-1-1 6-11 1, Helmond 2 2 0-1-1 2-6 1. Op dezelfde bladzijde verklaart de bond Helmond 2 – Sparta (5-2, 3-3-1907) ongeldig; het
  duel zou op 24-3-1907 op het terrein van Sparta opnieuw gespeeld worden. Onze stand telt die 5-2 nog mee en is dus niet goed. B zet de
  rijen en de bron om zodra de notitie vertaald is (de huidige notitie klopt dan niet meer). Nieuwe rijen: 1 VVV 4 2 2 0 17 8 6, 2 Sparta
  (Eindhoven) 2 0 1 1 6 11 1, 3 Helmond 2 (HVV Helmond) 2 0 1 1 2 6 1; bron Het Sportblad 14-3-1907, p. 16.
  - NL: "Stand van de Brabantsche Voetbalbond in Het Sportblad van 14-3-1907, na de vier duels van VVV. Helmond 2 – Sparta (5-2 op
    3-3-1907) werd door de bond ongeldig verklaard en zou op 24-3-1907 opnieuw gespeeld worden; die uitslag en Sparta – Helmond 2 zijn
    niet gevonden. De eerste plaats van VVV staat vast; de volgorde van Sparta en Helmond 2 is die van de krant. Sparta – VVV is als 1-6
    gerekend (de Venloosche Courant geeft 6-0). Als afdelingskampioen speelde VVV daarna om het kampioenschap van de 2e klasse: 4-1 tegen
    Vriendenschaar (24-3-1907) en niet opgekomen tegen Willem II 2 (14-4-1907), dat kampioen werd."
  - DE: "Tabelle des Brabanter Fußballverbands in Het Sportblad vom 14. 3. 1907, nach den vier Spielen von VVV. Helmond 2 – Sparta (5:2
    am 3. 3. 1907) wurde vom Verband für ungültig erklärt und sollte am 24. 3. 1907 neu gespielt werden; dieses Ergebnis und Sparta –
    Helmond 2 wurden nicht gefunden. Der erste Platz von VVV steht fest; die Reihenfolge von Sparta und Helmond 2 ist die der Zeitung.
    Sparta – VVV wird als 1:6 gewertet (die Venloosche Courant nennt 6:0). Als Abteilungsmeister spielte VVV danach um die Meisterschaft
    der 2. Klasse: 4:1 gegen Vriendenschaar (24. 3. 1907) und nicht angetreten gegen Willem II 2 (14. 4. 1907), das Meister wurde."
  - EN: "Table of the Brabant Football Association in Het Sportblad of 14-3-1907, after VVV's four matches. Helmond 2 – Sparta (5-2 on
    3-3-1907) was declared void by the association and was to be replayed on 24-3-1907; that result and Sparta – Helmond 2 have not been
    found. VVV's first place is certain; the order of Sparta and Helmond 2 is that of the newspaper. Sparta – VVV has been counted as 1-6
    (the Venloosche Courant gives 6-0). As division champions VVV then played for the 2nd-class title: 4-1 against Vriendenschaar
    (24-3-1907) and a no-show against Willem II 2 (14-4-1907), who became champions."
  (D, 1-1-2027: de DE/EN-vertaling hierboven staat in `de.js`/`en.js`; de huidige notitie en vertaling blijven tot B de rijen, bron en notitie omzet. B kan nu omzetten.)
  (gedaan 1-1-2027: D vertaalde de notitie, B zette rijen, bron en notitie om; Helmond 2 – Sparta telt niet meer mee)~~
- **C – kampioenschap 2e klasse 1907 als nacompetitie (1-1-2027):** Het Sportblad 18-4-1907 (p. 20) geeft de stand: Willem II 2 2 2-0-0
  17-4 4, VVV 2 1-0-1 4-8 2, Vriendenschaar 2 0-0-2 5-16 0. De eigen duels van VVV (`c` P) zijn Vriendenschaar – VVV 1-4 (24-3-1907,
  Nijmegen) en Willem II 2 – VVV 5-0 w.n.o. (14-4-1907). Volgens de eigen duels is VVV 4-6, niet 4-8; dan kloppen voor en tegen in de
  stand wel (26-26), en Willem II 2 – Vriendenschaar is dan 12-4 (niet als uitslag gevonden). De controle van `stand_krant` in
  `nacompetitie.json` wijst de krantenstand daarom af. Voorstel: C beslist of de groep erbij komt (uitslagen met de afgeleide 12-4, of
  een uitzondering voor een krantenstand met een drukfout). De groep van 1907 staat nog niet in `nacompetitie.json`.
- ~~**C – regels bij de seizoenen 1907-08 en 1908-09 (1-1-2027, opdracht coördinator):**~~ (gedaan door C, 1-1-2027: in `pipeline/seizoen_notities.json` → `stats.json` `seizoenen[s].notitie`) alleen tekst en bronnen; C kiest waar het komt.
  - 1908-09, NL: "VVV speelde dit seizoen geen competitie in de Limburgsche Voetbalbond (LVB)."
    DE: "VVV spielte in dieser Saison keine Meisterschaft im Limburger Fußballverband (LVB)."
    EN: "VVV did not play in the Limburg Football Association (LVB) league this season."
    Bronnen: De Courant 21-1-1909 (het LVB-bestuur zou proberen VVV en Quick tot de bond te laten toetreden),
    https://www.delpher.nl/nl/kranten/view?identifier=MMKB19:003524034:mpeg21:a00041 ; Limburger Koerier 20-4-1909 (eindstand 1e klasse
    Zuid met Patronaat, Concordia en HBS; Germanicus kampioen van de noordelijke 1e klasse; VVV staat er niet in),
    https://www.delpher.nl/nl/kranten/view?identifier=MMKB23:001166028:mpeg21:a00022 . Let op: de LK-stand zelf bewijst alleen de
    zuidelijke afdeling; het bericht van 21-1-1909 draagt de regel. Het Voetbal-jaarboekje 1910-1911 noemt VVV als eerste toegetreden
    vereniging en VVV-bestuurders als medeoprichters (8-3-1908): VVV was er vanaf het begin bij betrokken, maar speelde in 1908-09 niet mee.
  - 1907-08, NL: "Geen competitie: VVV speelde alleen oefenduels. De Limburgsche Voetbalbond (LVB) werd pas op 8 maart 1908 opgericht."
    DE: "Keine Meisterschaft: VVV bestritt nur Freundschaftsspiele. Der Limburger Fußballverband (LVB) wurde erst am 8. März 1908 gegründet."
    EN: "No league: VVV played only friendlies. The Limburg Football Association (LVB) was not founded until 8 March 1908."
    Bron: Voetbal-jaarboekje 1910-1911 (NVB), pagina Limburgsche Voetbalbond (boek `vjb-1910` in `oprichting.json`),
    https://www.delpher.nl/nl/tijdschriften/view?identifier=MMKB16:002107001:00190 ; ook de tijdlijnregel 1908-03-08 in `oprichting.json`.
- **C/D – VVV – Wilhelmina 23-5-1909 (1-1-2027):** nu gestaakt (`c` X, `gestaakt`); het duel telt niet meer als oefenduel.
- ~~**D – standnotitie 1910-11 (1-1-2027):** nodig voordat B de berekende stand op de site zet (de huidige notitie wordt dan onjuist).~~ (gedaan door D, 1-1-2027: notitie met DE/EN staat; D heeft op aanwijzing van de coördinator ook `standen["1910-1911"]` zelf overgezet, B hoeft niets meer)
  - NL: "Berekende stand, geen eindstand: 27 van de 30 duels. Niet gevonden zijn Patronaat – Wilhelmina, Wilhelmina – HBS en
    Concordia – HBS. Eindvolgorde volgens Het Sportblad 8-6-1911: 1 Concordia, 2 VVV, 3 GSC. MVV en HBS gingen eind december 1910
    samen verder (als HBS)."
  - DE: "Berechnete Tabelle, keine Abschlusstabelle: 27 der 30 Spiele. Nicht gefunden sind Patronaat – Wilhelmina, Wilhelmina – HBS
    und Concordia – HBS. Endreihenfolge laut Het Sportblad vom 8. 6. 1911: 1 Concordia, 2 VVV, 3 GSC. MVV und HBS spielten ab Ende
    Dezember 1910 gemeinsam weiter (als HBS)."
  - EN: "Calculated table, not a final table: 27 of the 30 matches. Not found: Patronaat – Wilhelmina, Wilhelmina – HBS and
    Concordia – HBS. Final order according to Het Sportblad of 8 June 1911: 1 Concordia, 2 VVV, 3 GSC. MVV and HBS merged at the end
    of December 1910 (playing on as HBS)."
  Laat B het weten als de vertaling staat; B zet dan `standen["1910-1911"]` over (rijen uit `lvb_1910_11.json` → `berekende_stand`).
- ~~**C – berekende stand in het model (1-1-2027):** nieuw veld `berekend: {duels, van}`.~~ (gedaan door C, 1-1-2027: zie C *Af 1-1-2027*; B zet `standen["1910-1911"].berekend` met de rijen, géén `tussenstand`, zodra D klaar is)
- ~~**D – tijdlijnregel LVB 1908 (1-1-2027), alleen als D dat wil:** de regel staat nu op 1908-03-08 met de oude tekst (die vertaald is).
  Voorstel nieuwe tekst:
  - NL: "Oprichting van de Limburgsche Voetbalbond (LVB) in Roermond, met VVV als een van de oprichters. Latere jubileumartikelen
    noemen maart 1909."
  - DE: "Gründung des Limburgsche Voetbalbond (LVB) in Roermond, mit VVV als einem der Gründer. Spätere Jubiläumsartikel nennen März 1909."
  - EN: "The Limburgsche Voetbalbond (LVB) is founded in Roermond, with VVV as one of its founders. Later anniversary articles give March 1909."
  Bij vervanging: de tekst in `pipeline/oprichting.json` (tijdlijn 1908-03-08) en in `de.js`/`en.js` samen wijzigen; B past
  `oprichting.json` aan zodra D de vertaling heeft gezet.~~ (gedaan door D, 1-1-2027: nieuwe tekst in `oprichting.json` en in `de.js`/`en.js`, oude sleutel weg)
- **C/D – wedstrijd-ID 1944-05-28 vervallen (1-1-2027):** VVV – Sittardsche Boys (promotie) is verplaatst naar de echte speeldag
  29-5-1944; `wid` is nu `1944-05-29`. Er verwijst niets in de data, stats of beeldbank naar `1944-05-28`, maar een opgeslagen link
  `#/…/1944-05-28` vindt het duel niet meer. Als C of D een doorverwijzing van oude wedstrijd-ID's wil (zoals bij samengevoegde
  personen), is dit het enige geval: `1944-05-28` → `1944-05-29`.
- ~~**D – tekst kampioenschap 1943-44 (1-1-2027), alleen als D een seizoens- of tijdlijntekst wil:**
  - NL: "Op 6 februari 1944 werd VVV na de 3-0 tegen Brabantia eerste in de 2e klasse C. Omdat de competitie over twee seizoenen liep,
    moest VVV nog tegen De Valk, de kampioen van 1942-43; na 4-2 en 3-1 was VVV op 19 maart 1944 definitief kampioen en speelde het de
    promotiecompetitie (derde, achter Limburgia en Sittardsche Boys)."
  - DE: "Am 6. Februar 1944 wurde VVV nach dem 3:0 gegen Brabantia Erster der 2. Klasse C. Weil die Meisterschaft über zwei Spielzeiten
    lief, musste VVV noch gegen De Valk antreten, den Meister von 1942-43; nach 4:2 und 3:1 stand VVV am 19. März 1944 als Meister fest
    und spielte die Aufstiegsrunde (Dritter hinter Limburgia und Sittardsche Boys)."
  - EN: "On 6 February 1944, after a 3-0 win over Brabantia, VVV went top of the 2nd class C. Because the competition ran over two
    seasons, VVV still had to play De Valk, the 1942-43 champions; after 4-2 and 3-1 VVV were confirmed as champions on 19 March 1944 and
    played in the promotion competition (third, behind Limburgia and Sittardsche Boys)."
  - Bronnen: NVC 7-2-1944, 3-12-1943, 21-2-1944 en 20-3-1944; De Telegraaf 30-5-1944 (eindstand promotie).~~ (gedaan door D, 1-1-2027: standnotitie `standen["1943-1944"]`, met DE/EN)
- ~~**D – toernooinaam "Zilveren Bal (regionaal)" vertalen (31-12-2026):** "Zilveren Bal" blijft; voorstel DE "Zilveren Bal (regional)",
  EN "Zilveren Bal (regional)". Zoeken op "Zilveren Bal" moet deze twee duels (6-4 en 22-6-1924) blijven vinden.~~ (gedaan door D, 1-1-2027)
- ~~**D – test zoeken "zilveren bal" (31-12-2026):** `pipeline/test_claude.js` (regel 327) verwacht precies de duels met
  `toernooi === 'Zilveren Bal'` (13); de zoekfunctie vindt nu 15, ook de twee van "Zilveren Bal (regionaal)", zoals Dave wil. Daardoor
  is nu 1 van de 1214 controles rood. Voorstel: tel `m.toernooi && m.toernooi.startsWith('Zilveren Bal')`. B wijzigt de test niet.~~ (gedaan door D, 1-1-2027)
- ~~**D – standnotitie 1923-24 (31-12-2026), alleen als D dat wil:** de eindstand staat ook in het Nieuwsblad van het Zuiden van 24-3-1924
  en de Nieuwe Tilburgsche Courant van 1-4-1924 (ddd:010234149:mpeg21:a0103), met VVV 18 6 7 5 23-20 19. Een tekst met DE/EN is niet
  nodig; zie ook het punt voor C over een tweede bron bij een stand.~~ (D: niet ingevoerd; geen tekst nodig volgens B, de tweede bron is een punt voor C)
- ~~**D – standnotitie 1924-25 vertalen (31-12-2026):** niet ingevoerd (test eist DE/EN). Tekst voor `standen["1924-1925"].notitie`:
  "VVV werd op 15 februari 1925 kampioen, met nog twee duels te gaan, door thuis met 2-0 van VSC te winnen; na afloop volgden een
  huldiging en een optocht door de stad (Nieuwe Venlosche Courant 16-2-1925, Limburger Koerier 17-2-1925). De eindstand staat ook in de
  Limburger Koerier van 13-6-1925." Na de vertaling zet D hem erin (of meldt het, dan zet B hem erin).~~ (gedaan door D, 31-12-2026: ingevoerd in `standen["1924-1925"].notitie`, met DE/EN)
- **C – tweede bron bij een amateurstand (31-12-2026):** een stand in `wedstrijden.json` heeft één `bron`. De Limburger Koerier van
  13-6-1925 (ddd:010347528:mpeg21:a0065) geeft de eindstand 1924-25 gelijk aan voetbalarchieven.nl; graag een plek voor een tweede bron.
  Ook mogelijk: een promotiecompetitie 1925 in `nacompetitie.json` (eindstand NVC 8-6-1925: Roermond 6-10 21-6, Alliance 6-6 8-11,
  VVV 6-5 7-11, Middelburg 6-3 6-14).
- **C – verplaatste datum en oude wedstrijdlink (31-12-2026):** Eindhoven – VVV ging van 17-8 naar 15-8-1924; er is geen mechanisme voor
  een oude `wid`, dus `#…1924-08-17` toont nu VVV – SV Mönchengladbach. Als zo'n verwijzing nodig is: graag een regeling.
- ~~**D – standnotitie 1917-18 vertalen (31-12-2026):** niet ingevoerd, want de test eist DE/EN. Tekst voor `standen["1917-1918"].notitie`:
  "MSV werd laatste en degradeerde; NOAD, kampioen van de tweede klasse, kwam in de eerste klasse. Middelburg, VVV en Helmond eindigden met
  evenveel punten; een beslissingsduel is niet gevonden en alle drie bleven eersteklasser (Nieuwe Tilburgsche Courant 26-6-1918 en
  8-8-1918)." B zet hem erin zodra de vertaling klaarstaat (of D zet de vertaling en meldt het).~~ (gedaan door D, 31-12-2026: tekst ingevoerd in `standen["1917-1918"].notitie`, met DE/EN)
- ~~**C en D – type `O` niet meer gebruikt (31-12-2026):** na de omzetting van de zes duels van 1905-06 heeft geen duel meer `c: "O"`; `types.O`
  staat nog in `data.json` (build_data zet hem standaard). Graag nagaan of de filterkeuze "type onbekend" weg kan of verborgen moet worden.
  B verwijdert niets.~~ (D-deel gedaan door D, 31-12-2026: een soort staat in het filter alleen als er duels van zijn; type O in het betaald voetbal heeft de eigen waarde `b:O`)
- ~~**C – gestaakt oefenduel VVV – Roode Kruis-elftal 15-11-1914:** in `gestaakte_duels.json` zetten en de test aanpassen.~~ (gedaan door C, 30-12-2026)
- **A – SV Blerick – VVV 3-8 (13-8-1959):** bron Limburgsch Dagblad 14-8-1959 (MMKB23:001923039:mpeg21:a00190, "VVV VERSLOEG SV BLERICK
  MET 8—3 ... nadat de rust met 7—1 voor de Venlose ploeg was ingegaan"), gespeeld op het terrein van de Sportvereniging Blerick;
  ruststand (thuis-uit) 1-7. Alleen aanvulling: de uitslag staat al.
- **A – Roermond 11-1-2000 (30-12-2026):** oefenduel Roermond – VVV 9-1 (zonder bron in de data) staat onder dezelfde naam als de
  amateurduels van 1927; graag nagaan welke club het is (RFC Roermond of een andere).
- **A – Standaard, bekerduel 16-12-1962 (30-12-2026):** VVV – Standaard 6-2 (KNVB-beker, 2e ronde) staat zonder plaats en
  bron onder dezelfde naam als de Limburgse amateurclub Standaard van 1940-41. Graag nagaan welke club het is en zo nodig een plaats
  tussen haakjes geven.
- ~~**C – Limburgse beker als officieel duel (besluit Dave 30-12-2026):** MSV – VVV 7-0 (3-9-1916) moet als officieel duel tellen, zichtbaar
  als "Limburgse beker (LVB)", maar niet als KNVB-beker. Dat kan nu niet: `B` betekent in DATAMODEL "KNVB Beker" (types, filter
  "Amateurtijd – KNVB Beker", bekerkaart per seizoen in app.js, bekertellingen op `c == 'B'`), `C` zou de competitiestand 1916-17 breken
  en `soort: "toernooi"` is per AFSPRAKEN niet officieel. Nodig: een manier om een officieel bekerduel buiten de KNVB-beker te tellen,
  bv. een nieuw type (`L` "Regionale beker") of een veld bij `B` (`beker: "LVB"`) dat alle KNVB-bekerweergaven en -tellingen uitsluit
  en de naam toont, met vertaling (de/en). Het duel staat nu als `V`, `toernooi` "Limburgse beker (LVB)", `rd` Finale; zodra C het
  schema heeft, zet B het om. Ook: `nacompetitie.json` kent 1916-1917 niet; de eindstand van de promotie-/degradatiecompetitie 1917
  (VVV 6 3 2 1 8 11-6, Helmond 6 2 3 1 7 9-8, MSV 6 2 2 2 6 9-9, Vlissingen 6 0 3 3 3 3-9; De Zuid-Willemsvaart 22-5-1917, NVC
  24-5-1917) staat alleen in de notitie, omdat de duels tussen de andere clubs ontbreken. Graag een manier om een stand uit de krant
  over te nemen zonder alle groepsduels.~~ (gedaan door C, 30-12-2026: type `R`, duel omgezet; `stand_krant` voor 1916-1917)
- ~~**C – Borussia Mönchengladbach 8-8-1954 (30-12-2026):** oefenduel in seizoen 1954-1955 vóór het KNVB-najaar; valt in geen `seizoen_delen`. Graag nalopen.~~ (gedaan door C, 30-12-2026: hoort bij KNVB-najaar)
- **E – beeld met Buskes (29-12-2026):** in `catalogus.json` heeft B de koppeling van het elftalfoto (poststempel 31-5-1913) omgezet van
  `buskes` naar `th-buskes` (samengevoegd op besluit van Dave). Anders koppelt het beeld aan een ID zonder persoon. Graag nalopen.
- **C/D – oud ID `buskes` (29-12-2026):** er is geen voorziening die een oude persoonslink (`buskes`) doorstuurt naar het nieuwe ID
  (`th-buskes`). Voorstel: een lijst met samengevoegde ID's in data.json die de site gebruikt om door te sturen.
- ~~**C – deel bij een selectieregel zonder duel (29-12-2026):** René Pijnenburg (`rene-pijnenburg`, 1954-55) hoort volgens Dave bij het
  KNVB-deel najaar 1954. Graag een veld `deel` in de selectieregel van `stats.json` (de pagina van D leest dat al), en een veld in
  `selectie_extra.json` om het deel op te geven; B vult dat daarna in (nu staat het alleen in de notitie).~~ (gedaan door C, 29-12-2026: veld `deel` in `selectie_extra.json` en in de selectieregel van `stats.json`; bij Pijnenburg door C ingevuld)
- ~~**C/D – tests met spelers zonder duel (29-12-2026):** `test_stats.py:166` (C) eist dat A. Schmitz en J. Deltrap `zonder_duel` blijven, en
  `test_claude.js` (D) neemt de eerste twee `zonder_duel`-spelers. Volgens de kranten speelden ze wel: Schmitz en Deltrap in de aangekondigde
  opstelling van 24-9-1922 en in de opstelling van RFC–VVV 29-4-1923 (Limburger Koerier 1-5-1923), Deltrap ook op 2-10-1921 en 22-6-1924.
  B heeft ze daarom voorlopig onder `genoemd` gezet. Graag de tests laten kiezen uit `zonder_duel` zonder vaste namen; dan zet B ze in de
  opstellingen.~~ (gedaan door C, 29-12-2026: `test_stats.py` gebruikt geen vaste namen meer; `test_claude.js` deed dat al niet, D hoeft niets te doen. B kan ze in de opstellingen zetten)
- ~~**C/D – andere schrijfwijzen in de zoekfunctie (29-12-2026, besluit Dave):** Ben Spreuwenberg (`spreeuwenberg`) moet ook op
  "Spreeuwenberg" te vinden zijn, Beb Bakhuijs ook op "Bakhuys". De zoekfunctie (`pZoeken`) kijkt alleen naar `n` en `bijn`. Voorstel:
  een veld voor andere schrijfwijzen in `personen_extra.json` (bijvoorbeeld `ook`: ["Spreeuwenberg"]) dat C doorgeeft en D meezoekt;
  niet als bijnaam tonen. B vult het veld daarna.~~ (C-deel gedaan door C, 29-12-2026: veld `sw` uit `personen_extra.json` → `schrijfwijzen`; het zoeken is voor D, zie C *Klaar voor andere chat*)
- ~~**D – vertaling functienamen (29-12-2026):** "erevoorzitter" en "2e penningmeester" (bestuur VVV 1914 en 1948) zijn nog niet vertaald in
  `de.js`/`en.js`. Na toevoegen zet B Buskes als erevoorzitter (1948-1949) en Jac. Drost als 2e penningmeester in `club.txt`.~~ (gedaan door D, 5d8e002; ingevuld door B)
- ~~**E – beelden Holthuysen (29-12-2026):** b0567 en b0569 ("Jan Holthuysen") zijn nu Jeu Holthuijsen. B heeft in `catalogus.json` alleen de
  koppeling omgezet van `jan-holthuysen` naar `jeu-holthuijsen`, anders faalt `build_beelden.py` omdat `jan-holthuysen` geen duels meer heeft.
  Graag bij het bijschrift vermelden dat het archiefbijschrift "Jan" zegt. b1530 (Th.) en b1527 horen bij Thei: `holthuysen`, nu met
  weergavenaam Thei Holthuysen.~~ (gedaan door E, 29-12-2026)
- ~~**C – posities van amateurspelers (29-12-2026):** `build_data.py` past `pos_fix.txt` alleen toe op spelers die vóór het amateurblok
  geregistreerd zijn (betaald voetbal). Spelers die alleen in de amateurtijd speelden of alleen via `selectie_extra.json` bestaan
  (`zonder_duel`), krijgen daardoor geen positie, ook al staan ze in `pos_fix.txt`. Daar staan er nu 25 met een positie uit de
  Wikipedia-selectielijsten 1948-1954. Graag `pos_fix.txt` ook toepassen op die spelers, op naam zoals in `personen_ids.tsv`.~~ (gedaan door C, 29-12-2026)
- ~~**E – Carlier op beelden (27-12-2026):** b0546 → `willy-carlier`, b1833 → `carlier`.~~ (gedaan door E, 0a4cb01)
- **E – kampioensplaat 1922-23, portretten (22-12-2026, definitief):** blad 1 boven l.n.r. J. Tilmans `j-tilmans`, J. Delsing
  `j-delsing`, A. Schmitz `a-schmitz`; onder J. Deltrap `j-deltrap`, P. Ramakers `ramaekers`, S. Heger `s-heger`. Blad 2 boven K. Paes
  `karel-paes`, B. Spreeuwenberg `spreeuwenberg`; onder W. Klarenbeek `klarenbeek`, J. Mansvelder `mansvelders`, M. Delsing `delsing`.
  Let op: `a-schmitz` en `j-deltrap` staan nog niet in `data.json` → `players` (zie C hieronder); een koppeling op die twee kan pas daarna.
- **E – koppelingen op foto's (20-12-2026):** nieuwe persoons-ID's `sjraar-brinkman` en `jan-holthuysen` (b0567, b0569 "Jan Holthuysen");
  "Albers" op b1351 = `alberts`; b1527 "Holthuijzen scoort" (VVV–Tegelen 11-12-1938) = `holthuysen`, die in de data de 1-0 en 2-0 maakt.
  `schreurs` heeft (nog) geen voornaam; "Bèr Schreurs" op b0567 blijft wel `schreurs`.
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
  `uitslag ontbreekt`, dus nog niet in `data.json`). Zodra de uitslag erin staat: E kan de vijf foto's (b0559 t/m b0563,
  nu alleen gekoppeld aan seizoen 1945-1946) aan de wedstrijd `1946-06-10` koppelen en het punt uit "Duels die
  (nog) niet in onze data staan" in `GEMEENTEARCHIEF.md` halen; A het punt 16(b) in `ONDERZOEK.md` bijwerken
  (voor de amateurtijd is één bron genoeg, een tweede bron is niet nodig).
- **A/C, `personen_ids.tsv` (blok 1927-1930, 14-12-2026):** `build.py` heeft de nieuwe spelers Laumen, Maquiné en Veroliemeulen
  toegevoegd (alleen aanvullingen). Of ze al in een ander blok onder een andere spelling staan, is niet nagegaan.
- **C, `build_controle.py`:** de bekerwedstrijd Heerlen Sport–VVV (15-4-1928) staat onder "doelpunten in de opstelling kloppen niet
  met de uitslag" omdat de maker van het derde doelpunt niet bekend is. Een manier om "maker onbekend" aan te geven zou die
  melding kunnen onderdrukken.
- **D, carrière per seizoen (vraag Dave 10-12-2026):** in `site/claude/` toont "Carrière per
  seizoen" alleen het betaald voetbal (amateurduels krijgen in `prepMetAmateur` `cnt=false`); de
  amateurseizoenen staan in het aparte blok "Amateurtijd" lager op de spelerspagina. De data zijn
  compleet (`stats.json` → `spelers[id].amateur.seizoenen`, duels met `tp: "A"` in `data.json`).
  Wens: amateurseizoenen ook in de seizoenstabel tonen, gemarkeerd als amateurtijd, zonder dat ze
  meetellen in de profcijfers.
- **D, degradatiecompetitie 1914 (blok 1913-1914):** `pipeline/nacompetitie.json` heeft het seizoen 1913-1914 (alleen
  brondata). De naam is "Degradatiecompetitie 1914", geen promotiecompetitie; controleren of de weergave dat goed toont.
- **B zelf / C, `scripts/merge_voetbalarchieven.py`:** het bekerduel VVV–Stein (1935-36) heeft nu de datum 13-10-1935.
  Bij voetbalarchieven.nl staat het zonder datum. Het script herkent bestaande duels aan (datum, tegenstander). Een nieuwe run
  zou dit duel dus opnieuw toevoegen, met status "datum ontbreekt". Nog niet aangepast; let erop bij een nieuwe run.
  **→ C, klaar (14-12-2026):** het script herkent een bestaand duel nu ook zonder datum (seizoen + soort + thuis/uit +
  tegenstander + uitslag) en bij dezelfde datum met een andere clubnaam (datum + soort + thuis/uit + uitslag). Proefrun: VVV–Stein
  en vijf bekerduels uit 1927/1938 (o.a. Fortuna/Fortuna (Vlaardingen), Maurits/Staatsmijn Maurits) komen niet meer dubbel; 0 nieuwe duels.
- **B, `scripts/merge_voetbalarchieven.py`:** het script vervangt `standen` in zijn geheel door wat voetbalarchieven.nl heeft; de standen
  uit kranten (1906-1907, 1909-1910) verdwijnen dan. Niet draaien zonder die twee te bewaren.

## C – Schema & automatisering

Chat C beheert het schema van de brondata en `data.json` (`docs/DATAMODEL.md`), alle afgeleide waarden (`stats.json`,
`week.json`) en de automatische updatemechanismen (workflows). Dit blok is op 15-12-2026 samengevat: de uitgebreide logboeken van
eerdere rondes staan in de git-geschiedenis van dit bestand.

**Af 2-1-2027 (soort club en oefenduels per tegenstander, wens en besluit Dave 2-1-2027):** nieuw veld `data.json` →
`clubsoort[club] = {s, bron?, moeder?}` met `s` prof/amateur/overig (DATAMODEL, AFSPRAKEN *Telregels*). Prof = heeft ooit betaald
voetbal gespeeld. De bouw zet prof automatisch bij 88 clubs met een competitie- of nacompetitieduel in de proftijd, ook in de NBVB.
Jeugd-, jong-, U23-, tweede en reserve-elftallen krijgen de soort van hun moederclub (`pipeline/clubsoort.py`). Nu 12 elftallen, onder
meer Jong PSV, Jong Feyenoord, PSV 2, MVV 2 en Willem II 2. Totaal 95 prof; 560 tegenstanders hebben nog geen soort. Amateur en overig
komen met bron uit het nieuwe `pipeline/clubsoort.json` (nog leeg). Een amateur die de bouw als prof ziet, stopt de bouw. Nieuw in
`stats.json`: `oefen_tegenstanders[club]`, met per tijdperk `betaald`/`amateur` de velden {wedstrijden, W, G, V, voor, tegen,
eerste, laatste, zonder_uitslag?}, plus `land` en `alleen_oefen`. Het gaat om 536 clubs en 1.364 oefenduels; 433 clubs hebben alleen
oefenduels. `tegenstanders`, `dekking` en alle andere sleutels in `stats.json` en `data.json` zijn vóór en na gelijk: 221
tegenstanders, nog steeds officieel. Nieuwe sectie in CONTROLE: *Tegenstanders zonder soort club*, meeste duels eerst, met land. Bij een
jeugd- of tweede elftal staat de club waar de soort moet komen; bij een mogelijk gecombineerd elftal staat "voorleggen".

**Af 2-1-2027 (oprichters herkenbaar, wens Dave 2-1-2027, punt van B):** nieuw veld `opr` op speler en clubmens (DATAMODEL):
`1` = oprichter (zeker), `2` = waarschijnlijk dezelfde persoon. Het wordt in `build_data.py` afgeleid uit `oprichting.json` →
`oprichters[].persoon` met `persoon_koppeling`.
- `persoon_grond` gaat nooit mee naar data.json.
- `persoon` en `persoon_koppeling` komen alleen mee bij zeker of waarschijnlijk; bij twijfel of zonder koppeling vallen beide weg.
- Een oud ID wordt via `personen_samengevoegd.json` het nieuwe ID. Een onbekend ID of een `persoon` zonder koppeling stopt de bouw.
- `check.py` (FOUT) en `test_stats.py` (zonder vaste namen) controleren hetzelfde en ook dat `opr` precies past.
- Nu: `th-breuers` en `lebesque`, beide `opr: 2`.
- Een latere koppeling (M. Toebosch, Goudt enz.) vraagt alleen een wijziging in `oprichting.json`.
- Tellingen zijn niet veranderd; stats.json en week.json zijn gelijk.

**Af 2-1-2027 (periode in de amateurtijd met oefenduels, besluit Dave 2-1-2027):** nieuw veld `stats.json` → `spelers[id].seizoenen_amateur`:
de officiële amateurseizoenen plus de seizoenen van de amateurtijd waarin de speler alleen in de opstelling (`lu`) van een oefenduel stond
(DATAMODEL; AFSPRAKEN, Amateurtijd; één zin in CLAUDE.md, telregels). `amateur.seizoenen` blijft officieel (geen betekeniswijziging, geen
fmt-verhoging). 214 spelers hebben het veld, 72 krijgen een andere periode, van wie 25 met alleen oefenduels. Vijf voorbeelden:
- H. Faessen: officieel 1906-07, 1910-11, 1913-15; periode nu ook 1905-06, 1908-09 en 1909-10.
- Gijs Nass: periode vanaf 1936-37 (officieel 1938-39) en met 1944-45 (een oefenduel).
- Andreas Heger: 1934-35 erbij.
- Karel Backus: 1947-48 erbij.
- Beb Bakhuijs: alleen oefenduels, periode 1936-37 en 1937-38.
Vóór en na vergeleken: alles in stats.json buiten `spelers` is gelijk, en per speler verandert alleen het nieuwe veld (officiële duels,
goals, seizoenen, debuut, afscheid, carrière, ranglijsten en records gelijk). Betaald voetbal niet aangepast. De brugregel voor 1944-45
(`BRUG_SEIZOENEN` van D) werkt op deze lijst net zo. Tests in `test_stats.py` zonder vaste namen.

**Af 1-1-2027 (selectie in de amateurtijd, seizoensregel 1907-08/1908-09, nacompetitie 1907; punten van D en B):**
- **Selectie:** in de amateurtijd staat wie alleen in oefenduels in de opstelling (`lu`) stond nu ook in `stats.json` →
  `seizoenen[s].selectie`: `alleen_oefen: true`, nullen bij de officiële tellingen en `oefenduels` = aantal (DATAMODEL). Wie alleen
  `genoemd` is, komt er niet bij; wie al via `selectie_extra` in de selectie stond, blijft zoals hij was. Een combinatie-elftal van VVV
  staat niet apart in het model (alleen in de notitie, bijv. Sevenum 11-6-1944) en telt dus mee. Er komen 91 spelers bij in 31 seizoenen
  (1908-09: 5, 1909-10: 4 naast Th. Buskes). 1907-08 blijft leeg: geen van de vijf oefenduels heeft een opstelling. Vóór en na vergeleken:
  alles in `stats.json` buiten `seizoenen` is gelijk (spelers, totalen, records, ranglijsten, tijdlijn), evenals elk bestaand seizoensveld en
  elke bestaande selectieregel (volgorde ook); week.json is gelijk. In het betaald voetbal zou het 4 spelers schelen (4 seizoen-speler-paren);
  niet aangepast.
- **Seizoensregel:** nieuw `pipeline/seizoen_notities.json` (seizoen → `{nl, de, en, bronnen[{naam, link?}]}`, teksten en bronnen van B)
  → `stats.json` → `seizoenen[s].notitie` (DATAMODEL). De bouw stopt als een taal, de bron of de duels van het seizoen ontbreken; test
  op de drie talen. Gevuld: 1907-08 (Voetbal-jaarboekje 1910-1911) en 1908-09 (De Courant 21-1-1909, Limburger Koerier 20-4-1909).
- **Kampioenschap 2e klasse 1907 als nacompetitie: niet gedaan.** `stand_krant` eist dat de VVV-rij gelijk is aan de eigen duels. De
  krant geeft VVV 4-8, de eigen duels 4-6 (4-1 tegen Vriendenschaar, niet opgekomen tegen Willem II 2). Een afwijking toelaten zou juist
  die controle verzwakken. De duels staan als `P` bij het seizoen en de uitleg staat in de standnotitie 1906-07.

**Af 1-1-2027 (uitslag na protest, besluit Dave 1-1-2027):** nieuw optioneel wedstrijdveld `na_protest: [thuis, uit]`
(DATAMODEL, Wedstrijd; fmt blijft 4). Het is de uitslag die volgt uit een toegewezen protest, als geen bron die als officiële uitslag noemt.
Het is alleen weergave en telt nergens mee: `gf`/`ga`, totalen, stand en reeksen blijven de uitslag op het veld. Is de nieuwe uitslag wel
officieel (Helmond 1937, Wilhelmina 1936), dan zijn `gf`/`ga` aangepast en ontbreekt het veld. build_data geeft het door uit
`amateur/wedstrijden.json`. `check.py` geeft een FOUT bij iets anders dan twee hele getallen of bij een waarde gelijk aan de uitslag
(`berekende_stand.na_protest_fouten`). Tests in `test_stats.py` zonder vaste namen. Data (toegewezen door de coördinator): Wilhelmina – VVV
13-11-1910 heeft `na_protest: [2, 2]`, met de laatste zin van de notitie aangepast. Punt voor Dave bij B (Openstaand) doorgestreept.
data.json: alleen dit veld en de notitie veranderen; stats.json en week.json blijven gelijk.

**Af 1-1-2027 (berekende, onvolledige stand, punt van B):** nieuw optioneel veld `tables[s].berekend` = `{duels, van}`
(DATAMODEL, Stand; fmt blijft 4). Het betekent: de tabel is door ons berekend uit de bekende uitslagen en is niet compleet. Het komt uit
`standen[s].berekend` in `amateur/wedstrijden.json` (build_data geeft het door). `tussenstand` blijft de datum van een gedrukte stand;
de twee samen geven een fout.
- Geen afgeleide eindplaats, kampioenschap of record uit zo'n tabel: `build_stats.vvv_eindplaats` geeft dan alleen `eindplaats` met bron
  (dus `seizoenen[s].plek`, erelijst en tijdlijn). `build_seizoenstatus.py` leidt er geen verwacht aantal duels uit af. Nagelopen: dit
  zijn de enige plekken die op `tussenstand` letten; `build_week.py` gebruikt alleen de stand van het lopende profseizoen.
- Nieuw `pipeline/berekende_stand.py`: de stand moet sluiten.
  - `duels` ≤ `van`;
  - de som van gespeeld is 2 × `duels`;
  - per rij: gespeeld = w + g + v en punten = 2w + g;
  - zeges = nederlagen, gelijke spelen even, doelpunten voor = tegen;
  - niet samen met `tussenstand`.
  Een fout stopt de bouw, en `scripts/check.py` geeft dan een FOUT. De tests in `test_stats.py` gebruiken een verzonnen stand en elke
  berekende stand in data.json, zonder vaste namen.
- De rijen in `amateur/lvb_1910_11.json` (`berekende_stand`, 27 van 30) sluiten volgens deze controle. De data zelf is niet gewijzigd.

**Af 31-12-2026 (volgorde kampioensregels in de tijdlijn, punt van D):** een kampioensregel met alleen een seizoen staat in
`stats.json` `tijdlijn` nu direct na het laatste competitieduel (c C) van VVV in dat seizoen. Viert een eerdere gebeurtenis (soort club
of overig) "het kampioenschap van de <klasse>", dan staat de regel direct daarvóór (1941-42: vóór het feest van 8-4-1942; het laatste duel
was 19-4-1942). Promotie/degradatie ("Seizoen …: VVV speelt in de …") en "in de nieuwe eerste klasse" (1913-14) gaan over het begin
van een seizoen en blijven vooraan. De lijst is vóór en na vergeleken: dezelfde 177 regels met dezelfde `d` en teksten, en de rest staat
in dezelfde volgorde. Verschoven zijn alleen drie regels: 1906-07 (nu na de regels van 1906-09, 1906-10, 1906-12 en 1907-01-06),
1922-23 (nu na de degradatieregel van dat seizoen) en 1932-33 (nu na het jubileum van 11-2-1933). De overige vijf stonden al goed.
DATAMODEL (tijdlijn, volgorde) en een test in `test_stats.py` zonder vaste aantallen.

**Af 30-12-2026 (gestaakt duel 1914, punt van B):** VVV – Roode Kruis-elftal 5-2 (15-11-1914, oefenduel, gestaakt wegens regen, wind en
sneeuw, niet overgespeeld) staat in `gestaakte_duels.json` (`c_orig: "V"`); nu zes gestaakte duels. De test in `test_stats.py` vergelijkt
met de regels in dat bestand in plaats van een vast aantal. Tellingen gelijk; alleen `minuten_per_wedstrijd` heeft dit duel niet meer
(vaste regel: gestaakte duels krijgen geen minuten).

**Af 30-12-2026 (clubs samengevoegd, besluit Dave 30-12-2026 "Voeg clubs samen"):** dezelfde club onder twee namen heeft nu één naam en
één clubpagina. Nieuw blok `samengevoegd` in `pipeline/club_aliassen.json` (oude naam → `wordt`, `naam_toen`, `reden`), werkt als `overal`.
Met `naam_toen: true` krijgt het duel het nieuwe veld `ot` (naam van toen) en houdt `n` die naam, dus een duel van 1915 heet nog
"VVV - NAC" en linkt naar de clubpagina NAC Breda (DATAMODEL, Wedstrijd `ot` en `clubaliassen`; fmt blijft 4).
- Met naam van toen: MVV → MVV Maastricht (33 duels), NAC → NAC Breda (15), Feijenoord → Feyenoord (3).
- Alleen schrijfwijze: LONGA → Longa (10), Wilhelmina'08 → Wilhelmina '08 (3), Wilhelmina ('s-Hertogenbosch) → Wilhelmina (1, zie B),
  Sportclub Irene → SC Irene (2), De Baronie → Baronie (2), Reuver → VV Reuver (12), Roggel → SV Roggel (25), Heythuysen → SV Heythuysen (2),
  Haelen → RKVV Haelen (2), Nuenen → RKSV Nuenen (2), Wittenhorst → RKSV Wittenhorst (8), Venray → SV Venray (1), Dülken → FC Dülken (1),
  SHH → SHH Herten (1), Union Nettetal → SC Union Nettetal (1), Groene Ster → RKSV Groene Ster (1), Kaldenkirchen I → Kaldenkirchen (1).
- De regels in `standen` voor MVV, NAC, LONGA en Baronie (1936-37) zijn weg. Sleutels in `wedstrijd_bronnen.json` met een oude naam gelden
  ook (build_data). Een logo onder een oude naam in `clublogos.json` hoort nu bij de vaste naam (build_beelden). Bij een duel met `ot`
  leidt `stadions.py` geen thuisstadion van de huidige club af, want de periodes in `stadions.json` hebben geen begin (anders kreeg NAC in 1916
  het NAC-stadion Beatrixstraat). De tijdlijn vindt een wedstrijd ook onder een oude clubnaam (25 jaar VVV, 12-2-1928).
- Vergeleken vóór/na: wedstrijd-ID's, vastgelegde ID's, alle velden behalve `o`/`n`/`ot`, weergavenamen van de duels met `ot`, programma,
  spelerstotalen (wedstrijden, doelpunten, minuten), week.json, stadions en tijdlijn: gelijk. Wel anders: `stats.json` `tegenstanders`
  (amateur: MVV Maastricht 12 → 36 officiële duels, NAC Breda 9 → 23, Longa 5 → 13, Baronie 0 → 2, RKSV Groene Ster 0 → 1, Wilhelmina '08 en
  RKSV Wittenhorst onder de nieuwe naam; eerste duel, grootste zege of nederlaag van MVV Maastricht, NAC Breda en Longa schuiven naar vroeger),
  `per_tegenstander` bij spelers, `logo_per_seizoen` en de clubnaam in een paar `naam`-teksten (bijv. "VVV - RKSV Wittenhorst"). Er is geen record
  "vaakst tegen" of reeks per tegenstander in stats.json of week.json; die veranderen dus niet.
- Niet samengevoegd, twijfel voor Dave (aantal duels, advies):
  - RFC Roermond (25, 1922-52) / Roermond (7: 1927, 1943-46, 2000). Advies: Dave of B laat per duel nagaan of het RFC is. Roermond 1945-46 lijkt
    RFC, 2000 kan een andere club zijn.
  - Baronie-DNL (2, 1946-47) / Baronie: na de oorlog een combinatie, dus apart laten tot een bron het zegt.
  - Emma (Treebeek) (6), Staatsmijn Emma (1, 1938) en Sportclub Emma (1, 1949): apart laten. Welke Emma 1938 en 1949 was, is onbekend.
  - Heerlen Sport (oud) (1928) / Heerlen Sport (1938): B heeft ze bewust gescheiden. Apart laten.
  - Helmond (60, 1911-51) / Helmond (HVV Helmond) (1, 1907): waarschijnlijk dezelfde club, advies samenvoegen na controle door B.
    Helmond Sport (fusie 1967) blijft apart.
  - ADO (1, 1952) / ADO Den Haag (89, 1955-): ADO Den Haag is de opvolger (fusie 1971, naam sinds 1996). Advies: apart, tenzij Dave de oude ADO
    bij de clubpagina wil hebben (dan met naam van toen).
  - Enschede (3, 1938-49) / SC Enschede (17, 1954-63): waarschijnlijk Sportclub Enschede. Advies samenvoegen na controle in de krant.
  - Blerick (1, 1948) / SV Blerick (24): waarschijnlijk dezelfde club. Advies samenvoegen na controle.
  - Blauw-Wit (Amsterdam) (1, 1918) / Blauw Wit (16, 1957-72): waarschijnlijk dezelfde Amsterdamse club. Advies samenvoegen.
  - Dongen (2, 1932) / VV Dongen (1, 2022), GFC '33 (2) / GFC Goor (1), Veritas (4) / VV Veritas (1), Quick Boys (3) / Quick Boys (Katwijk) (1),
    TOP (2, 1939-40) / TOP Oss (66), Barmer FK / Barmer FV (elk 1, 1910), Hochfelder FC / Hochfelder SpV (Duisburg) (elk 1): de naam wijst
    erop, maar de bron noemt geen plaats. Advies: samenvoegen als een bron de plaats geeft.
  - Bewust apart: fusies en opvolgers (Fortuna '54 / Fortuna Sittard, Rapid '54 / Rapid JC / Roda JC, Roda Sport, Amsterdam / FC Amsterdam,
    Helmond / Helmond Sport), tweede elftallen, jeugd en combinaties, en clubs met dezelfde naam uit een andere plaats (HBS, Excelsior,
    Sparta, Wilhelmina, Quick, Preussen, Rhenania, Vitesse (Maastricht)).

**Af 30-12-2026 (toelichting voor de lezer; Borussia Mönchengladbach 8-8-1954):** nieuw veld `toel` `{nl, de, en}` bij spelers en
clubmensen, uit `personen_extra.json` `toelichting` (DATAMODEL, Speler; fmt blijft 4). Bewust publiek, los van `notitie` (blijft intern,
komt niet in data.json); alle drie de talen verplicht (bouw stopt anders, `check.py` FOUT), gaat door het publicatiefilter. Gevuld:
`joep-delsing` (zoon, geboortedag kan iets eerder zijn) en `j-delsing` (vader, ook als clubmens). Verder niemand: Dave beslist nog over
een vaste regel. Ter info: 33 spelers in `personen_extra.json` hebben "Koppeling … waarschijnlijk" in hun notitie.
Oefenduel VVV – Borussia Mönchengladbach 8-8-1954 hoort nu bij `KNVB-najaar`: dat deel is VVV zelf (geen `ploeg`) vóór de fusie van
26-11-1954, en de oefenduels van augustus 1954 (Zilveren Bal) stonden er al in; NBVB is Sportclub Venlo '54 (`ploeg`), KNVB begint pas
op 28-11-1954. Regel in `build_data.py`: elk duel zonder `ploeg` in 1954-55 vóór 26-11-1954 → KNVB-najaar. Alleen dit duel kwam erbij
(14 duels); van/tot, selectie en stats.json ongewijzigd. Punt van B (*C – Borussia Mönchengladbach*) is daarmee af.
Vlag koppeling waarschijnlijk (besluit Dave 30-12-2026): `personen_extra.json` `koppeling: "waarschijnlijk"` → data.json `kop`
(DATAMODEL, Speler; AFSPRAKEN *Levensdata met waarschijnlijke koppeling*). Gezet bij 37 personen: de 33 spelers met "Koppeling …
waarschijnlijk" in de notitie (onder wie Th. Buskes en Jac. Drost, ook clubmens: één bronregel, `kop` in beide records), plus de
clubmensen Theo Spreuwenberg, Sjraar Braem, Sten van de Walle en Geert Beusker (zin in `club.txt`; de laatste drie hebben in
`personen_extra.json` alleen de vlag). Niet bij Joep Delsing Sr./Jr., Jan Tilmans, Tax, Holla, Berendsen, Ebus en Henri van Gasselt.
`check.py` waarschuwt als een notitie (personen_extra.json of club.txt) het zegt en de vlag ontbreekt; nu 0. Geen waarde of telling gewijzigd.

**Af 30-12-2026 (clubnamen in de amateurstanden; melding Dave "Velocitas (Breda)" niet klikbaar):** `club_aliassen.json` `overal`
+11 (Velocitas (Breda) → Velocitas, GUDOK → Gudok, MSV (Maastricht) → MSV, ‘t Zesde → 't Zesde, Baronie/DNL → Baronie-DNL,
Standaard (I) → Standaard, Dongen Vooruit → Dongen, VVH’16 → VV Heerlen '16, Sittardse Boys → Sittardsche Boys, Chevremont →
VV Chevremont, RBC → RBC Roosendaal) en nieuw `standen` (alleen standen, per seizoen): SC Emma → Emma (Treebeek) 1945-51, Emma →
Emma (Dordrecht) 1951-54, TAC (Tilburg) → TAC 1928-32, MVV → MVV Maastricht 1945-54, NAC → NAC Breda 1946-54, Sparta → Sparta
Rotterdam 1951-54, LONGA → Longa 1923-26, RFC Roermond → Roermond 1945-46, VCV Zeeland → Vlissingen 1946-48, Baronie → De Baronie
1936-37. Elk geval nagelopen met de duels van dat seizoen (tegenstander, plaats). 28 standregels anders; wedstrijden, clubs, logo's,
stats.json en week.json gelijk. `check.py` waarschuwt voortaan voor een stand-naam zonder duel terwijl een duel van dat seizoen een
gelijkende naam heeft; uitzondering in `standen_uitzonderingen`: 1922-23 TAC (Tegelen) (de duels staan als "TAC", die naam dekt ook
TAC Tilburg). Niet gekoppeld (geen duel van dat seizoen gevonden): Volt's Sportvereniging 1923-24; ook Boxtel, TSV, VSC, BVV 2, PSV 2,
Helmond (1923-25) en Willem II, Hermes DVS, FC Kerkrade (KNVB-najaar 1954) hebben geen duel, dat is ontbrekende data, geen naamfout.
Ook: notitie bij `stand_krant` 1916-1917 verduidelijkt (alle zes VVV-duels bekend; de duels tussen de andere clubs ontbreken).

**Af 30-12-2026 (Limburgse beker officieel; stand uit de krant; besluit Dave 30-12-2026, punten van B):** nieuw type `R` "Regionale
beker" (DATAMODEL, Wedstrijdtype; nieuw waarde, fmt blijft 4). Telt als officieel (`OFFICIEEL`/`OFF` in build_stats, build_data,
build_controle; `verwerk_wachtrij.TYPES`), maar niet bij KNVB-beker (`c == 'B'`) of competitie (`c == 'C'`). MSV – VVV 7-0 (3-9-1916) in
`amateur/wedstrijden.json` omgezet naar `c: "R"`, `competitie: "Limburgse beker (LVB)"` (in plaats van `soort`/`toernooi`). Voor/na
vergeleken: alleen dit duel verschilt (totalen amateur +1 wedstrijd en +1 verlies, 7 tegen; 1916-1917 en tegenstander MSV idem;
oefenduels −1; dekking officieel +1; CONTROLE: scoreverloop onvolledig +1). Spelerstotalen gelijk (geen opstelling bekend).
`nacompetitie.json` 1916-1917 met `stand_krant` (eindstand uit de krant, alleen de zes uitslagen van VVV): de bouw controleert dat de
VVV-rij klopt met de eigen duels (6 3 2 1, 11-6, 8 punten: klopt) en dat de stand sluit. `tables['1916-1917']` blijft de gewone stand.

**Af 29-12-2026 (oude links naar samengevoegde personen):** nieuw `pipeline/personen_samengevoegd.json` (oud ID → nieuw ID, reden,
datum) → `data.json` `id_samengevoegd` (DATAMODEL, Top-level; fmt blijft 4). De bouw stopt als het oude ID niet in `personen_ids.tsv`
staat of nog in gebruik is, als het nieuwe niet bestaat of bij een kring; `check.py` controleert het nog eens. Zeven doorverwijzingen,
elk met een vastgelegde samenvoeging: bouten en p-bouten → pierre-bouten (besluit Dave 14-12-2026), nass → gijs-nass, jos-rutten-ii →
jos-rutten (19-12-2026), paes → karel-paes (kampioensplaat 1922-23), jan-holthuysen → jeu-holthuijsen, buskes → th-buskes (B, 29-12-2026).
Niet doorverwezen: `p-sleven` (voorlopig gekoppeld aan Hans Sleven, "nog na te gaan") en `henk-de-meulemeester` (opdracht Dave). Verder
heeft elk ID in `personen_ids.tsv` een persoon.

**Af 29-12-2026 (interne opmerkingen van de site; besluit Dave 29-12-2026):** nieuw `pipeline/publicatie.py`, als laatste stap toegepast
op `data.json`, `stats.json`, `week.json`, `beelden.json` en `media.json` (alleen tekstvelden; nooit `id`, `p`, `n`, `url`/`link`/`src`,
datums en codes). Weg: "besluit/aanwijzing/bevestigd door Dave <datum>", `[[intern: …]]`, "onderzoek <datum> (docs/antwoorden)",
bestandsnamen (bidprentjes `….pdf`, `stadions.json`), `` `pen` `` in notities, de vertaalopmerking en "(j-tilmans)". Vervangen:
historiesite/oude site → clubarchief, beheerder → redactie ("opgave aan de redactie"). Deze bouw: data.json 2544 teksten (notitie 1964,
beoordeling 380, bronnaam 169, note 23, pbron 2, tekst 2), stats.json 1, beelden.json 27, media.json 1, week.json 0. Alleen tekst
veranderd: geen getal, sleutel of lengte anders; CONTROLE.md en SEIZOENSTATUS.md gelijk. `scripts/check.py`: FOUT bij een interne
term die er na het filter nog staat; test `test_publicatie.py` (in tests.sh). DATAMODEL *Publicatiefilter*, AFSPRAKEN *Bronvermelding*.
De brondata is niet aangepast; wie iets alleen intern wil noteren, zet het tussen `[[intern: …]]`.

**Af 24-12-2026 (`pipeline/raw/` opgeruimd; akkoord Dave 24-12-2026):** verwijderd: hA–hD (32), frs (2), luvb (2); geen script, workflow
of test las ze en al hun rijen staan in `hist_all.txt`, `fr_site.txt` en `lu_vb.txt`. tm_* en wf_* blijven staan (zie Klaar voor andere chat).

**Af 24-12-2026 (besloten oefenduels; verzoek Dave 24-12-2026):** nieuw veld `matches[].besloten: true` (+ `src.besloten`) via
`pipeline/besloten.py` (aangeroepen in `beheer_laag.toepassen`, test `test_besloten.py`): oefenduels die de Wikipedia-seizoenspagina's
"0 (niet toegankelijk voor publiek)" of "0 (besloten)" geven. 32 gemarkeerd (2009-10 t/m 2026-27, ook VVV – MVV 23-11-2026), 0 overgeslagen,
0 met een toeschouwersaantal. `a` blijft leeg; stats.json ongewijzigd. Nieuwe seizoenspagina's gaan bij elke bouw mee;
`oefenduels_invoeren.py` meldt het in de samenvatting van het wachtrij-item. `zonder_publiek` ongewijzigd.

**Af 24-12-2026 (fmt 3):** omdat `matches[].raw` verdwenen is, is `data.json` nu `fmt` 3 (DATAMODEL, *Versies*). De site kent 2 en 3
(`DATA_FMT` in `site/assets/logic.js`); bij een onbekende, nieuwere `fmt` laadt de site één keer opnieuw en toont daarna "Er is een nieuwe
versie van de site…" (nl/de/en) in plaats van een kapotte pagina. `scripts/check.py`: FOUT bij een `fmt` buiten 2/3 of als `raw` terugkomt.

**Af 29-12-2026 (spelers met `dd: ""`):** een lege `dd` bij een speler betekent: een bron noemt hem overleden zonder datum (Wikipedia met
"?" in `deaths_wp.txt`, voetbal.com zonder datum in `deaths_vb.txt`). `is_overleden`/`geldt_als_overleden` in `pipeline/overlijden.py`
tellen dat nu als overleden (bij clubmensen blijft een lege `dd` onbekend), gelijk aan de site (`isOverleden`, D); zulke spelers krijgen
geen `ovl`. CONTROLE.md "Sterfdatum ontbreekt (geldt als overleden)" heeft nu 10 regels: de 5 met `ovl` en Schencke, Schenkel,
Schroemges (Wikipedia), Vousden en Frontzeck (voetbal.com). DATAMODEL (`dd`) bijgewerkt; test in `test_overlijden.py`; data.json,
stats.json en week.json gelijk.

**Af 29-12-2026 (overleden zonder sterfdatum, `ovl`; besluit Dave 29-12-2026):** wie geen `dd`/`dj` heeft, wel een volledige
geboortedatum, en op de dag van de bouw 110 jaar of ouder is, krijgt in `data.json` `ovl: 1` (spelers en staff; `markeer_ovl` in
`pipeline/overlijden.py`, aangeroepen aan het eind van `build_data.py`; `PEILDATUM=JJJJ-MM-DD` voor een vaste datum). Geen verzonnen
datum, jaar of leeftijd; zonder geboortedatum niet (Dave beslist nog). Telt als overleden in `week.json` (jarigen) en voor de leeftijden;
`overlijdensleeftijd` blijft alleen met `dd`. Nieuwe sectie in CONTROLE.md "Sterfdatum ontbreekt (110 jaar of ouder)". `check.py`: `ovl`
niet samen met `dd`/`dj` en niet zonder geboortedatum. Nu 5: Franciscus Paes (1890), Henri Pannemans (1901), Mathieu Delsing (1901),
Karel Paes (1902), Piet Vallen (1915). Test met vaste datum in `test_overlijden.py`. DATAMODEL en AFSPRAKEN bijgewerkt.

**Af 29-12-2026 (deel bij een speler zonder duel):** `selectie_extra.json` heeft per regel een optioneel `deel` (sleutel uit
`seizoen_delen[s][].deel`, bijv. `KNVB-najaar`); `build_stats.py` zet het in de selectieregel van `stats.json` (alleen bij `zonder_duel`).
Validatie: het deel moet in dat seizoen bestaan; meerdere regels van één speler worden één selectieregel en mogen geen verschillend deel
hebben; een deel bij een speler met duels stopt de bouw. Ingevuld: René Pijnenburg, 1954-55, `KNVB-najaar` (opgave Dave 29-12-2026).
De seizoenspagina toont hem nu alleen bij KNVB-najaar (selectie); alleen `stats.json` veranderde. Test los van de data in `test_stats.py`.

**Af 29-12-2026 (andere schrijfwijzen `sw`; besluit Dave 29-12-2026):** nieuw veld `sw` bij spelers en clubmensen uit
`personen_extra.json` → `schrijfwijzen` (lijst van teksten), alleen om op te zoeken, nooit tonen. Validatie in `build_data.py` en
`check.py`: geen dubbele, niet gelijk aan `n`, `fn` of een bijnaam. Gevuld (vormen die met bron in de notitie staan): Ben Spreeuwenberg
(`spreeuwenberg`), Theo Spreeuwenberg (`theo-spreuwenberg`, clubmens; eigen regel met alleen `schrijfwijzen` en notitie), Harry Kliphuys
(`kliphuis`), Beb Bakhuys (`beb-bakhuys`). In data.json veranderde alleen `sw` bij die vier. `test_stats.py` steunt niet meer op
A. Schmitz en J. Deltrap: de test neemt alle spelers zonder duel uit de data.
Kandidaten, niet ingevuld (voor B): Grothausen (`grothausen`), Ramaekers (`ramaekers`), Mansvelders (`mansvelders`), Lamberights
(`lamberights`), Grosfeld/Grosfeldt/Grossfeldt (`grosveld`); voorletterverschillen (H. Tusveld, H. Jans, L. Schreurs, C. Rouleaux) zijn geen
schrijfwijze van de naam.

**Af 29-12-2026 (vermoedelijk overleden; besluit Dave 29-12-2026):** wie zonder `dd`/`dj` 110 jaar of ouder zou zijn, krijgt in
`week.json` → `jarigen`/`jarigen_nu` `overleden: true` (blijft in de verjaardagen, zonder leeftijd); regel `geldt_als_overleden` in
`pipeline/overlijden.py`, test los van de data in `test_overlijden.py`. In `data.json` geen sterfdatum en geen kruisje. DATAMODEL en
AFSPRAKEN bijgewerkt. D hoeft niets te doen (`jarigenBlok` laat de leeftijd weg bij `overleden`; de personenpagina toont geen leeftijd nu).

**Af 29-12-2026 (Wikipedia één herkomst):** `broncontrole` telt per gegeven het aantal onafhankelijke herkomsten; alle
Wikipedia-artikelen (elke taal) samen zijn één (`pipeline/herkomst.py`, ook in `beheer_laag._broncontrole` en `build_seizoenstatus.py`;
het filter "nog niet door twee bronnen bevestigd" leest `broncontrole`). Beide artikelen blijven in `bronnenlijst`. Effect: 23 duels van
bevestigd naar één bron (22 Teeuwen Memorials 2004-2026 en SC Amersfoort – VVV 17-10-1982); verder geen gegevens anders, stats.json
gelijk. `_ca_gedekt` (clubarchief schrappen) vraagt één andere bron en blijft gelijk: geen bron terug of weg. CONTROLE.md gelijk;
SEIZOENSTATUS.md verschuift in de betrokken seizoenen. Vastgelegd in DATAMODEL en AFSPRAKEN (Bronnen). Persbureaukranten tellen in
`broncontrole` nog wel apart (alleen in de minutenregel samen); niet aangepast, voorleggen aan Dave.

**Af 29-12-2026 (onvolledige sterfdatum `dj`; besluit Dave 29-12-2026):** nieuw veld `dj` bij spelers en clubmensen: tekst `"JJJJ"` of
`"JJJJ-MM"`, nooit samen met `dd` (`dd` blijft altijd een volledige datum), bron in `ds` (bij meer bronnen in `personen_extra.json` wijst `ds`
de bron aan). Brondata `personen_extra.json` → `dj`; regels in `pipeline/overlijden.py` (`is_overleden`, `fout_in`, `zet_jaar`), getest in
`test_overlijden.py` (eigen testgeval, staat in `tests.sh`). Wie `dd` of `dj` heeft, geldt als overleden: `week.json` → `jarigen` met
`overleden: true`, geen exacte leeftijd bij overlijden (`overlijdensleeftijd` alleen met `b` en `dd`); een volledige `dd` uit het
beheerscherm vervangt `dj`. `check.py` geeft een fout bij `dj` met `dd`, een ongeldige vorm, `dj` voor de geboortedatum of zonder bron.
Geen "waarschijnlijk" en geen apart onzeker-veld (besluit Dave). Geen persoon ingevuld; data.json/stats.json ongewijzigd.

**Af 29-12-2026 (bijnamen; besluit Dave 29-12-2026):** nieuw veld `bijn` uit `personen_extra.json` → `bijnamen` ([{naam, bronnen}]);
validatie in `build_data.py` (bron verplicht, niet de weergavenaam of voornaam, geen dubbele) en in `check.py`; de bronnen lopen mee in
`pbron` zonder dubbele namen. Ingevoerd: Mondje (Simon Heger; NVC 21-1-1935, Mooi Limburg 21-8-1937, NVC 8-11-1937), Juupke (Jos Theuws;
bidprentje), Pierre (Piet Gubbels; DvNL 8-12-1951), Leon (Leen Deckers; DvNL 9-9-1950 en 8-12-1951). Niet: Rütt (zit al in de weergavenaam
"Rütt van der Horst"), Thij/Tijke/Theo (Holthuysen: de notitie geeft geen bron per vorm). stats.json ongewijzigd.

**Af 29-12-2026 (strafschoppen amateurduels; punten van B):** het amateurblok van `build_data.py` neemt `pen` ([VVV, tegenstander],
zelfde formaat als profduels) nu over: VVV – Sparta 22-8-1948 [1, 2] en VVV – Heracles 17-8-1952 [0, 3]; wedstrijdpagina (nl/de/en) en
seizoenslijst tonen de serie in thuis-uitvolgorde (test in `test_claude.js`). stats.json ongewijzigd. Zonder `pen`, maar met een serie in de
notitie (melden aan B): Feijenoord 24-8-1947 (Zilveren Bal, VVV wint), Enschede 18-4-1949 (Zilveren Steen, drie series), DOS 9-7-1949 en
Enschede 21-8-1949 (Zilveren Bal); geen van de notities geeft de score van de serie. `clubs_meta.txt`: Borussia Dortmund, Westfalia Herne en
Rhenania (Kempen) als West-Duitsland klopt (duels 1951-1953, de Bondsrepubliek bestond vanaf 1949).

**Af 29-12-2026 (posities amateurtijd; verzoek B):** `build_data.py` past `pos_fix.txt` nu op alle spelers toe (op bouwnaam of via het ID
uit `personen_ids.tsv`), vlak voor de weergavenamen. Alle 29 posities uit de Wikipedia-selecties 1948-54 staan in `data.json` (23 nieuw, 6 waren
er al); geen bestaande positie gewijzigd. stats.json: alleen `pos` in `seizoenen[1948-49 … 1953-54].selectie` (37 regels), geen tellingen.
De site toont het zonder frontendwijziging (spelerspagina, spelerslijst, selectie; test in `test_claude.js`).

**Af 28-12-2026 (Intertoto = zomertoernooi, fmt 4; besluit Dave 28-12-2026):** de 12 Intertoto-duels (1961: 17-6 t/m 22-7; 1978:
6-5 t/m 28-5) zijn nu `c: "V"` met `soort: "toernooi"`, `toernooi: "Zomertoernooi (Intertoto)"` en een notitie "Zomertoernooi, niet door de
UEFA georganiseerd; telt niet mee." (`build_data.py`, `ZOMER_DATA`/`_zomer`; de oude zin "op de historiesite bij de oefenduels" is uit
`match_fix.json`, "Debuut van Mat Bours" werd "Eerste duel … (geen officieel debuut)"). Type `E` bestaat niet meer, ook niet in `types`:
`fmt` 4 (DATAMODEL *Versies*; `DATA_FMT` [2,3,4] in `logic.js`, BUILD 2026-12-28-9). Wid's ongewijzigd. De UEFA Cup-nacompetities 1987/1988
blijven `P` (hist-type "Nacompetitie Europees voetbal" wordt nu direct `P`). `check.py`: FOUT bij type `E` of als het niet 12 zomertoernooi-
duels met `c` V zijn; `verwerk_wachtrij.py` weigert `E`. Gevolgen (stats.json voor → na): 32 spelers verliezen samen 141 duels en
21 doelpunten; officiële duels 2.817 → 2.805; topscorers: Harrie Heijnen 16 → 17 (achter John Taihuttu), Albert van der Weide valt uit de
top 25 (Michael Evans erin); meeste duels: Frans Nijssen (398) nu 3e voor Ger van Rosmalen (397), Ton van den Hurk 11 → 14; trainers: Rob
Baan 237 → 232 (één periode, laatste duel 30-4-1978), Jan Reker 89 → 88 (zijn interim-duel 6-5-1978 valt weg; geen trainer meer in
1977-78), Josef Horesj 61 → 55; Willy Kment ongewijzigd. Debuut Mat Bours 13-5-1978 → 13-5-1979; Twan Hol (`t-hol`) is nu
`alleen_niet_officieel`; afscheid Herman Teeuwen 22-7-1961 → 4-6-1961, Gerrie de Jonge 28-5-1978 → 30-4-1978. Tijdlijn: "Eerste Europese
wedstrijd" en de trainerregels van Jan Reker en Rob Baan (2e periode) vervallen. 6 tegenstanders zonder officieel duel meer
(Borussia Neunkirchen, FC Grenchen, Ferencváros, Foggia, Olympique Lyon, Örgryte IS); 8 scheidsrechters vallen weg. Records, reeksen,
jongste/oudste en jubilea ongewijzigd; week.json krijgt andere tellers en mijlpalen (1.400e thuisduel, doelpunt 4.200).

**Af 24-12-2026 (geen letterlijke tekst en geen adres van de oude historiesite; besluit Dave 24-12-2026):** `matches[].raw` (171 duels,
letterlijke doelpuntentekst) verdwijnt uit `data.json`. 161 van die duels hebben al een scoreverloop (`ev`, met dezelfde doelpunten); voor de
2 zonder `ev` (1955-05-25, 1957-12-26) zet `pipeline/doelpuntenmakers.py` de tekst om in het nieuwe veld `doelpuntenmakers` (speler, aantal,
strafschop, eigen doelpunt; test `pipeline/test_doelpuntenmakers.py`). De overige 8 waren alleen een strafschoppenzin (staat al in `pen`), de
lichtmasten van 2018 (staat al in `gestaakt`) of leeg. Bijzonderheden uit het clubarchief in eigen woorden in `pipeline/hist_all.txt` (de
ongebruikte kopieën `pipeline/raw/h*.txt` zijn daarna verwijderd): 15 notities herschreven (o.a. "Stand na 90 minuten…" → "Na verlenging; na 90 minuten …"; het
woord "verlenging" blijft, zodat de minuten niet veranderen), notitie bronnenlijst 1968-01-21 in `wedstrijd_bronnen.json` herschreven.
`stats.json` en `week.json` ongewijzigd. Het adres van de oude site staat nergens meer in de repo: regels en documentatie zeggen "de oude
historiesite"; `scripts/check.py`, `pipeline/test_claude.js` en `site/assets/app.js` bouwen het zoekpatroon uit delen; `build.py`/`compare.py`
maken geen links meer. Geen ophaalscript, koppellijst, scrape-json of xlsx in de repo (alleen het genegeerde `pipeline/base_v1.xlsx` lokaal).

**Af 24-12-2026 (oefenduels automatisch; besluit Dave 24-12-2026, punt van A):** `pipeline/oefenduels_invoeren.py` leest de sectie
Oefenwedstrijden van de Wikipedia-seizoenspagina van het lopende seizoen; gespeelde oefenduels die niet in `data.json` en nooit in de
wachtrij stonden: met het clubverslag als tweede bron (tot 3 dagen na het duel) ingevoerd als `nieuwe_wedstrijd` c V (status `nieuw`,
`samenvoegen` met eerste bron Wikipedia; proefspelers worden geen nieuwe persoon), anders een **voorstel** (status `voorstel`, alleen
uitslag/rust/toeschouwers/scheidsrechter/tijd). Draait in `wedstrijd-invoeren.yml` na de stand (invoer-job en ochtendjob `stand`).
`wedstrijd_invoeren.lees_tabel` (uit `wikipedia()` gehaald) en `samenvoegen` noemen de eerste bron nu bij naam. Test `test_oefenduels.py`
(in `tests.sh`) op de opgeslagen pagina 2026/27. UPDATE en DATAMODEL (status `voorstel`) bijgewerkt. Eerste voorstel bij de volgende run:
VVV – MVV Maastricht 2-0 (23-11-2026).

**Af 24-12-2026 (kenmerk geschrapt; besluit Dave 24-12-2026, punt van A):** sectie `geschrapt` in `pipeline/gestaakte_duels.json`,
toegepast door `gestaakt.markeer_geschrapt`: SC Amersfoort – FC VVV 17-10-1982 krijgt `geschrapt: true` en `c_orig` "C"; `c` blijft "X".
Verschil met gestaakt (DATAMODEL): gestaakt = afgebroken, geen eindstand; geschrapt = uitgespeeld met eindstand, die niet telt. De trainer
wordt nu ook bij gestaakte en geschrapte duels zonder `tr` uit de staf ingevuld (`oefen_trainers`, zelfde regel): Sef Vergoossen. Test in
`test_stats.py`; `stats.json` ongewijzigd.

**Af 23-12-2026 (tijdlijn "Naam wordt weer VVV"; punt van A):** `build_stats.clubnaam_regels` geeft vanaf 1954 elke naamswijziging een
tijdlijnregel, ook terug naar een eerdere naam ("Naam wordt weer VVV"; was: VVV vanaf 1954 overgeslagen, behalve 1985). Een naam met alleen een
maand als `van` krijgt de dag uit de `datum_notitie` als die precies één datum in die maand noemt (`dag_uit_notitie`, geen vaste datum in de
code): 1955-08 → 1955-08-10, met de notitie als subtekst. 1985 heet nu ook "Naam wordt weer VVV"; 1903, 1954, 1966 en 2003 ongewijzigd.
Test in `test_stats.py`.

**Af 23-12-2026 (bijdragenformulier; besluit Dave 23-12-2026, grote bestanden 23-12-2026):** Cloudflare Worker in
`cloudflare/bijdragen/` (`worker.js`, `lib.js`, `wrangler.toml`, `README.md`, tests `test.mjs` + `test_inbox.py` in `scripts/tests.sh`).
Bestanden gaan in stukken van 50 MB via de R2-multipart-API van de binding: `POST /start` (velden + bestandenlijst, Turnstile, map +
multipart-uploads, upload-token HMAC met secret `UPLOAD_SLEUTEL`, 6 uur, gebonden aan de inzending), `PUT /deel` (één stuk → etag),
`POST /klaar` (afronden, `inzending.json` op `klaar`, meldingsmail), `POST /afbreken`. Grenzen: 20 bestanden, 2 GB per bestand, 5 GB
samen (jpg/png/webp/tif/pdf/mp4/mov). Het oude enkele POST is weg. Opslag in `vvv-historie-orginelen` → `inbox/inzending-<JJJJMMDD-HHMMSS>-<id>/`:
bestanden, `map.txt` (al bij /start; Bron "inzending via bijdragenformulier, <naam>", Rechten "toestemming gekregen", Publiceren ja, bericht
als Opmerking; geen e-mail, geen Status/Koppelingen) en `inzending.json` (alle velden). Melding via send_email-binding `MELDING` naar
`MELDING_AAN` (Info@Good-Old.nl). Ingericht en uitgerold op 23-12-2026 (Dave; vanaf 9f56471) op
`https://bijdragen.goodoldvenlo.nl`, met beide secrets, Email Routing en de lifecycle-regel; de site gebruikt hem (`BIJDRAGEN` in `app.js`).
`[observability] enabled = true` in `wrangler.toml` is later toegevoegd: **actief na een nieuwe uitrol** (`npx wrangler deploy`).

**Af 23-12-2026 (tussenstand en eindplaats; punt van B):** twee optionele velden in de brondata van de amateurtijd
(`standen[s]`), door `build_data.py` doorgegeven naar `tables[s]`: `tussenstand` (datum: de stand is geen eindstand) en `eindplaats`
`{plaats, clubs?, bron}`. `build_stats.vvv_eindplaats`: `eindplaats` gaat voor; bij een `tussenstand` geen afgeleide plaats en geen
kampioenschap; `seizoenen[s].plek` krijgt dan `bron`. Ook erelijst, tijdlijn en `build_seizoenstatus.py` (geen verwacht aantal duels bij
een tussenstand). DATAMODEL, test; `stats.json` en `SEIZOENSTATUS.md` bleven gelijk.

**Af 23-12-2026 (restant; punt van D):** `gestaakte_duels.json` → Heracles Almelo 9-5-1993 `restant: true`; `gestaakt.py` zet het in
`data.json` (alleen bij gestaakt: het overgespeelde duel is het restant). DATAMODEL, test. De punten voor D over teruggetrokken en de
terugverwijzing zijn door D gedaan (5f92fe3).

**Af 22-12-2026 (teruggetrokken; minuten bij gestaakte duels; besluiten Dave en punt van A):**
- `pipeline/niet_gespeeld.json` (via `gestaakt.py`): `teruggetrokken: true` (label "VVV trok zich terug"; niet opgekomen heet ook zo,
  besluit Dave) bij Willem II 2 14-4-1907, Patronaat 20-2-1910, Kinheim 14-4-1918 en Purmersteijn 18-4-1920. Alleen een label: `c` komt
  uit de brondata en het duel telt als nederlaag. 1907 en 1910 staan in de brondata nog op `X`; de bouw meldt dat tot B de soort zet (zie
  B). Na B's wijziging (proef): amateur 1906-07 6 duels (was 5), 1 V, 9→14 tegen; 1909-10 8 duels, 5 V, 23→28 tegen; amateurtotaal 818
  (was 816), 290 V; verder `tegenstanders` en `dekking`; records, trainers en jubilea gelijk. DATAMODEL, test.
- Gestaakte duels staan niet meer in `stats.json` → `minuten_per_wedstrijd` (18-11-1956, 21-1-1968; duurden korter dan 90 min). Verder
  bleef `stats.json` gelijk.

**Af 22-12-2026 (gestaakt duel 21-1-1968; punt van A, f0f6ad5):** `gestaakte_duels.json` → `1968-01-21|SC Amersfoort` (`c_orig` C,
`overgespeeld` 1968-04-07): het duel heeft nu `gestaakt: true`; `stats.json` bleef gelijk. Nu vijf gestaakte duels. De site linkt alleen
van het gestaakte duel naar het overgespeelde, niet terug (zie D).

**Af 22-12-2026 (clubkleuren per seizoensdeel, wens Dave):** `clubkleuren.json` → `data.json` `clubkleuren[]` heeft een optioneel veld
`deel` (= `seizoen_delen[s][].deel`): de periode geldt dan alleen voor dat deel, een periode zonder `deel` voor de rest. `build_data.py`
controleert overlap per seizoen en deel en dat het deel in elk seizoen van de periode bestaat. DATAMODEL, test. Met de huidige data
verandert er niets (gegenereerde bestanden gelijk).

**Af 22-12-2026 (spelers alleen via selectie_extra; punt van B):** `build_data.py` neemt ID's uit `selectie_extra.json` die in geen duel
staan op in `players` (achteraan, naam uit `personen_ids.tsv`, `zonder_duel: true`), zodat ze een spelerspagina hebben en E een portret kan
koppelen; ze tellen nergens mee. `a-schmitz` en `j-deltrap` staan nu in "1922-1923" (bron: de kampioensplaat). In `stats.json` → `spelers`
hebben ze (zoals 36 anderen zonder duel) geen blok. DATAMODEL, test.

**Af 22-12-2026 (selectie met bron; tijdlijn promotie/degradatie amateurtijd; meldingen B):**
- `pipeline/selectie_extra.json` (seizoen → `[{id, bron, notitie?}]`, nu leeg): `build_stats.py` zet zo'n speler in
  `seizoenen[s].selectie` met `zonder_duel: true`, nullen en `bronnen[]` (staat hij er al, dan alleen de bron erbij). Onbekende
  persoons-ID of geen bron stopt de bouw. DATAMODEL, test in `test_stats.py`.
- Tijdlijn amateurtijd: "Seizoen 1922-1923: VVV speelt in de 2e klasse Zuid B, na degradatie uit de 1e Klasse Zuid (1921-1922)" in plaats
  van "(degradatie)"; zo ook 1913-14 en 1945-46 (na promotie). Alleen `stats.json` veranderde.

**Af 22-12-2026 (gestaakte duels, besluit Dave 22-12-2026):** `pipeline/gestaakte_duels.json` + `gestaakt.py` (aan het eind van
`beheer_laag.toepassen`): gestaakte duels houden `c: "X"` (tellingen gelijk, `fmt` gelijk) en krijgen `gestaakt: true`, `c_orig` en
eventueel `overgespeeld` (wid). Vier duels: HEC 31-3-1929 (C, 2e Klasse B Zuid, niet overgespeeld), SC Enschede 18-11-1956 (C, →
26-12-1956), Heracles Almelo 9-5-1993 (C, restant 12-5-1993), Feyenoord 4-11-2018 (C: Eredivisie, lichtmasten uitgevallen, → 6-12-2018;
Dave noemde het "beker", maar het overgespeelde duel is een competitieduel). Niet gemarkeerd (geen gestaakte duels): 1907 Willem II
(kampioensfinale), 1910 Patronaat (niet opgekomen), 1911 Concordia (door de bond overgespeeld), 1923 Alliance, 1934 Picus, 1968 Achilles '29.
DATAMODEL, test in `test_stats.py`. Alleen `data.json` veranderde. Daarna (besluit Dave 22-12-2026, melding A): de vaste notitie
"Gestaakt en later opnieuw (uit)gespeeld; telt niet mee" uit `build_data.py` vervalt bij gestaakte duels (Heracles 1993, Feyenoord 2018);
eigen notities (HEC 1929, SC Enschede 1956) blijven.

**Af 22-12-2026 (trainers bij oefenduels, besluit Dave 22-12-2026):** `beheer_laag.oefen_trainers` (in `build_data.py` ná het aanvullen
van de trainerseizoenen): oefenduels zonder `tr` krijgen de hoofdtrainer uit de staf-seizoenen; bij meer hoofdtrainers in het seizoen die
van het dichtstbijzijnde officiële duel ervóór, anders (zomer) het eerste erna. `src.tr = "staf"`, bestaande `tr` blijft. 1019 oefenduels
ingevuld, alle uit het betaald voetbal (1950-59: 45, 1960-69: 76, 1970-79: 167, 1980-89: 209, 1990-99: 189, 2000-09: 128, 2010-19: 132,
2020-29: 73); 251 daarvan in een seizoen met meer trainers. 159 amateuroefenduels blijven leeg: in die seizoenen (vóór 1930, 1931-47) heeft
de staf geen trainer; de amateuroefenduels in seizoenen met een staf-trainer hadden er al een. `stats.json` en `week.json` bleven gelijk
(oefenduels tellen niet mee). Let op: een oefenduel in juni hoort bij het oude seizoen; bij 3 duels is dat een andere trainer dan bij het
eerste duel van het nieuwe seizoen (Zagreb 1956, VVV Oude Glorie 1964, FCV 1981): akkoord Dave 22-12-2026. Test in `test_stats.py`.

**Af 22-12-2026 (trainer bij automatisch ingevoerde duels; punt van A, 9f12b71):** `beheer_laag.trainer_uit_staf`: een duel uit
`nieuwe_wedstrijden` zonder `tr` krijgt de hoofdtrainer uit de staf (`f: "T"`) van dat seizoen; bij meer hoofdtrainers de trainer van het
vorige officiële duel in dat seizoen als dat een van hen is, anders leeg en een melding in de bouw. `src.tr = "staf"`, bestaande `tr`
blijft (DATAMODEL). VVV – Jong FC Utrecht 19-12-2026 heeft nu Marinus Dijkhuizen. Alleen voor de beheerlaag/automatische invoer: SC
Enschede 18-11-1956 (gestaakt) blijft zonder trainer, Dave beslist. Test in `test_stats.py`.

**Af 21-12-2026 (doelsaldo in stats.json, wens Dave "overal sorteren"):** `build_stats.met_doelsaldo` zet `doelsaldo` (voor − tegen)
in elk blok met `voor` en `tegen` (DATAMODEL; nieuw veld, `fmt` gelijk). Alleen `stats.json` veranderde. Test in `test_stats.py`.

**Af 21-12-2026 (scheidsrechter uit Wikipedia, besluit Dave 21-12-2026):** `pipeline/scheidsrechter_wp.py`, aangeroepen in
`build_data.py` bij het vergelijken met Wikipedia: officiële profduels zonder `rf` krijgen de scheidsrechter uit de wedstrijdtabel
(volledige naam uit de link, `wikipedia.py` → `scheidsrechter_vol`; bij een wissel de hoofdscheidsrechter; zonder link alleen bij een
eenduidige achternaam die al in de data staat), `src.rf = "Wikipedia"`, en de bron `Wikipedia – <titel>` met veld scheidsrechter. Een
bestaande `rf` blijft. Nu 11 duels, allemaal 1954-55 (o.a. Leo Horn, Joop Dreimüller, Ton Formanoy 2×, Marinus Krens); daarna nog 45 zonder
(1950-59: 22, 1960-69: 8, 1970-79: 1, 1980-89: 2, 1990-99: 12; geen Wikipedia-tabel). Wachtrij-item w0023: reactie noemt het besluit
(6.309). Test in `test_stats.py`.

**Af 21-12-2026 (zonder publiek door corona, besluit Dave 21-12-2026):** `pipeline/zonder_publiek.py` (aangeroepen aan het eind van
`beheer_laag.toepassen`): officiële profduels (c ≠ V) van 3-10-2020 t/m 16-5-2021 en 14-11-2021 t/m 21-1-2022 zonder aantal krijgen
`a: 0` en het nieuwe veld `zonder_publiek: "coronamaatregelen"` (DATAMODEL; nieuw veld, `fmt` gelijk). Precies 44 duels; VVV – Sparta
24-4-2021 (2.000, proefevent) houdt zijn aantal; de oefenduels in die periodes (NEC 12-11-2020, Fortuna Sittard 16-4-2021) blijven zonder
aantal (geen bron). Geeft Dave of een bron later een aantal, dan vervalt de markering. `stats.json` en `week.json` bleven gelijk (0 telde al
niet mee in records en gemiddelden); `CONTROLE.md` telt ze niet meer als "zonder toeschouwers" (51 → 7). Test in `test_stats.py`.

**Af 20-12-2026 (naamsvermelding clublogo's; punt van E, 5c77d6e):** DATAMODEL, sectie *Clublogo's*: nieuw optioneel veld
`naamsvermelding: {pad: {bron, licentie, auteur}}` in `site/clublogos.json`, en de bronvelden `bron`/`licentie`/`auteur` in
`pipeline/clublogos.json`. Nieuw veld, dus `fmt` blijft gelijk. De site toont het veld niet
(besluit Dave 20-12-2026); het punt voor D bij E is daarom ook weg.

**Af 20-12-2026 (één site, besluit Dave 20-12-2026; punt van D, da8834d; 6d2246a en 6e72bb9):**
- Tests en workflows volgen de ene site: `pipeline/test_claude.js` laadt `site/` (348/348), `pipeline/test.js` (oude ChatGPT-site) is weg
  uit git en `scripts/tests.sh`, de teststap in `pages.yml` heet "Tests (pipeline en de site)". `check.py` controleert al heel `site/`
  (0 FOUT, 3 waarschuwingen; de 4 links naar de oude historiesite zijn met de ChatGPT-versie verdwenen).
- Regelbestanden: CLAUDE.md, AGENTS.md (alleen nog regels voor andere AI's op verzoek van Dave), README.md, AFSPRAKEN (structuur,
  taak- en chatverdeling: D = de site), de kop van VERZOEKEN.md, de subagents D en C en de team-skill. DATAMODEL en UPDATE.md: "de site".
- Het punt *Twee frontends* onder Openstaand is daarmee vervallen.

**Af 19-12-2026 (kaarten uit één bron, besluit Dave 19-12-2026; 3706012):**
- AFSPRAKEN (Bronnen, Profvoetbal): kaarten mogen, net als toeschouwers en scheidsrechter, uit één bron komen; latere bronnen controleren.
  UPDATE.md en DATAMODEL (`een_bron_velden`, `waarnemingen.cd`) bijgewerkt.
- `wedstrijd_invoeren.py`: fase 1 zet de kaarten van ESPN meteen in (anders die van de tweede bron), met `waarnemingen.cd` per bron
  (`gezag.kaart_sleutel`; ±1 minuut telt als dezelfde kaart). Fase 2 neemt de kaarten van ESPN ook zonder Wikipedia als het duel er nog geen
  heeft, en controleert kaarten met de markering "één bron" tegen Wikipedia. De bouw (`beheer_laag.py`, `gezag.besluit_cd`) zet
  `een_bron_velden: ["kaarten"]` bij één bron, haalt die weg na bevestiging, en meldt andere kaarten als `onbeslist` (`cd (kaarten)`);
  invoer van Dave en andere brondata blijven staan. Tests in `test_bronnen.py`.
- **Duel 19-12-2026:** staat sinds fb0702a op `main`, zonder kaarten. Droge run op de branch (50548134595): de aanvulling zou de 6 kaarten van
  ESPN invoeren (Goes 7', Schalk 8', Oulad M'Hand 19', Schenkhuizen 40', Plantinga 86', Blancquart 90'; geel in de opstelling bij 4 VVV-spelers),
  met de melding "6 kaart(en) alleen bij ESPN; ingevoerd (één bron is genoeg, besluit Dave 19-12-2026)". **Werkt pas na samenvoegen met
  `main`**; daarna doet de eerstvolgende aanvulrun (elk heel uur, tot 22-12) dat vanzelf.

**Af 19-12-2026 (clubverslag: datum op de nieuwe clubsite; b28d413 en 42ab6ff):**
- De nieuwe log (droge run 50545767284 op de branch) liet zien dat bij alle 12 berichten "geen datum boven het bericht" stond: de clubsite
  zet de datum nu in `<div class="title-date"><span>19 December 2026</span>`, zonder weekdag en ná een lang menu. `club_datum()` leest nu
  meta `article:published_time`/`datePublished`, JSON-LD `datePublished`, `<time datetime>`, een element met "date" in de klasse, en tekst
  als "19 december 2026", "19 dec. 2026" of "19-12-2026" (ook de oude vorm). Zonder datum zet de log bij het eerste bericht een kort beeld
  van de opmaak (`club_opmaak`: alleen tags met klassen). Tests in `test_club.py`.
- **Bewezen op de branch** (droge run 50546382897, datum 19-12-2026): "ESPN: eindstand 2-3", "club: 12 van 12 nieuwsberichten bekeken",
  "vvv-venlo-verliest-laatste-thuiswedstrijd-van-2026-tegen-jon: verslag gevonden (2-3)"; het item zou ingaan met ruststand 1-0, 4934
  toeschouwers (alleen ESPN), 5 doelpunten (Schalk 2', 60'), opstelling met 11 basisspelers en 5 wissels; kaarten (6, alleen ESPN) en
  scheidsrechter volgen met Wikipedia. Niets opgeslagen (droog).

**Af 19-12-2026 (invoer robuuster, akkoord Dave; 2927301):**
- **Duel 19-12-2026 (VVV – Jong FC Utrecht):** GitHub sloeg de kwartierruns tussen 17:55 en 21:01 UTC over; de run van 21:01 UTC had een
  ESPN-eindstand, maar geen clubverslag en Wikipedia nog niet bijgewerkt, dus niets ingevoerd (twee-bronnenregel). Waarom het clubverslag
  niet telde, stond niet in de log.
- **Extra pogingen:** een kwartierrun tot 45 min vóór de invoertijd wacht tot die tijd; de invoer-job probeert het in dezelfde run opnieuw
  (exitcode 75) tot 8 keer elke 15 min, alleen tot 6 uur na de invoertijd en niet bij `datum`/`droog`; daarna stopt de run. Getallen in
  `pipeline/aftrap.py` (`NAPOGINGEN`, `NAPOGING_PAUZE_MIN`, `VOORUIT_MIN`); `timeout-minutes: 240`. Zonder twee bronnen gaat er niets in.
- **Log bij het clubverslag:** `club_kies()` schrijft per bekeken nieuwsbericht de reden (niet op te halen, geen datum, datum buiten 0-3
  dagen, geen uitslagregel, doelpuntenlijst klopt niet, thuis/uit of tegenstander past niet, verslag gevonden); de ESPN-eindstand staat in de log.
- Tests zonder netwerk in `test_club.py` (o.a. `club_kies`, `binnenkort`, exitcode 75); UPDATE.md bijgewerkt. **Werkt pas na samenvoegen met `main`.**

**Af 19-12-2026 (besluiten Dave, c9e4a61 en 4eb1687):**
- **Gelijke strafschoppenserie** (besluit Dave 19-12-2026): `pen` mag alleen bij VVV – SVV 3-5-1983 (extra competitie, ging niet om de winst)
  gelijk zijn (`[4, 4]`, door A ingevoerd): geen winnaar van de serie. DATAMODEL bijgewerkt; `build_stats.py` telt een gelijke serie niet als
  `W_ns`/`V_ns`; `scripts/check.py` geeft een FOUT bij een gelijke `pen` bij elk ander duel (`PEN_GELIJK_TOEGESTAAN`).
- **Raad van commissarissen 2026-27** (correctie Dave): voorzitter Nico van Knippenberg (hoofdfunctie B, rol `voorzitter raad van commissarissen|Z|2026-2027`), leden Jeroen Oehlen, Jos Rutten, Jan Peters en Niki Benders (A 1f3846e). De rol waarnemend voorzitter 1998-99 is weg (geen bron, besluit Dave 19-12-2026; A cc01d98).
  Hij staat niet in `stats.json`; in `week.json` alleen als jarige (rol "bestuur").
- **Voorzitters per seizoen in `stats.json`** (4e0f9d1): `voorzitters[seizoen] = [{id, naam, rol}]`, uit de Z-rollen in `rollen` (zoals
  `build_controle.py`), anders `f: "Z"` met `s`. DATAMODEL bijgewerkt. Herbouw: 2026-2027 niet meer onder *Seizoenen zonder voorzitter*; check 0 FOUT, tests groen.
- **Herbouw na het verwijderen van de rol waarnemend voorzitter 1998-99** (A cc01d98): alleen `docs/CONTROLE.md` veranderde (1998-1999 nu
  onder *Seizoenen zonder voorzitter*); `check.py` 0 FOUT, `scripts/tests.sh` groen.
- **Correctie Dave (fb0316a):** in de extra competitie van 1983 (Cambuur – VVV 29-1-1983, VVV – SVV 3-5-1983) werd na elk duel een serie
  genomen voor extra doelpunten; de serie had geen invloed op de uitslag (`gf`/`ga`). De gelijke serie bij VVV – SVV heeft geen winnaar,
  het duel wel (VVV won 4-2). DATAMODEL bij `pen` aangepast; `build_stats.py` telde dit al goed (`W_ns`/`V_ns` alleen bij een gelijke reguliere stand).
- **Herbouw** na A (aa5e2a7), D (f350fe8) en de R2-merge van E (c0b5263): geen gegenereerd bestand veranderde; `check.py` 0 FOUT,
  `scripts/tests.sh` groen (349/349, 29 pagina's).
- **Herbouw** na A (be945a0) en D (67ac47e): alleen `docs/CONTROLE.md` veranderde (2026-2027 onder "Seizoenen zonder voorzitter").
  `check.py` 0 FOUT, `scripts/tests.sh` groen (349/349, 29 pagina's).

**Af 19-12-2026 (ronde 1 van het team, c4e4bd0 en e47223a):**
- **Tijdlijn amateurtijd:** "Kampioen van de …" en promotie/degradatie krijgen als bron de bron van de stand (`tables[s].src`, terugval
  voetbalarchieven.nl); bij 1906-07 nu "kranten 1907 (uitslagen januari–maart)".
- **Naam van Dave uit de bronnen:** een bron "Dave (beheerder)" of "Dave" uit de beheerlaag verschijnt in `data.json` als "beheerder"
  (`beheer_laag.naamloos`, ook in `verwerk_wachtrij.py` voor nieuwe items; `wijzigingen.json` blijft ongewijzigd). Leon Schmidt en
  Hans Soentjens hebben nu `pbron: ["beheerder"]`. `scripts/check.py` waarschuwt bij de naam van Dave in een bronvermelding van
  `data.json` (bronnen, bronnenlijst, pbron, src, srcs, bron; notities tellen niet mee). Na de herbouw: geen meldingen meer.
- **DATAMODEL:** `tables[s].src` (naam van de bron van de stand), `tables[s].notitie` en `tables[s].link` (url van de bron, door A gevuld uit
  `bron.url`/`bron.delpher`); nieuwe velden, dus geen fmt-verhoging. *Beelden:* `koppelingen[].positie` volgt de vaste rijnamen van
  `docs/BEELDEN.md` (houding staand/zittend/gehurkt/geknield/liggend, plek achter/midden/voor/`<n>e rij van achteren`/voorste rij, of
  `<houding>, <plek>`; `build_beelden.py` geeft een FOUT bij een andere rijnaam; vrije tekst alleen als de positie niet op "e van links" eindigt).
- **Volledige herbouw** (build.py → build_data.py → build_stats.py → build_week.py → build_beelden.py → build_controle.py): alleen de verwachte
  wijzigingen (links en notitie bij de standen, pbron "beheerder", naam van Dave uit clubnamen en squads.srcs, bron 1906-07 in de tijdlijn).
  `check.py` 0 FOUT, `scripts/tests.sh` groen (test_claude 349/349, test.js 29 pagina's).
- **Trainertest Rob Baan:** niet te reproduceren; op de huidige stand slaagt hij steeds (349/349, ook bij parallelle runs en op b39cada).
  De melding van 259/260 kwam van een oudere testversie of van een moment dat data.json en stats.json niet bij elkaar pasten.
- **Workflowlog 19-12-2026:** `wedstrijd-invoeren.yml` draaide vandaag om 00:15, 05:38 en 08:40 UTC zonder fout (aanvangstijden opgehaald,
  poort `ja`). Het duel van vandaag (aanvang 16:30, ESPN) wordt rond 19:25 NL ingevoerd. De teststap van `pages.yml` draaide en slaagde
  (04:56 en 13:00 UTC: test_bronnen ok, 349/349, 29 pagina's).

**Af 18-12-2026:** `week.json` heeft naast `jarigen` (hele week) nu `jarigen_nu`: alleen gisteren, vandaag en morgen, met `dag` als label
(venster in `build_week.py`: `JARIGEN_TERUG`/`JARIGEN_VOORUIT`; 0 terug = alleen vandaag en morgen). Wordt elke ochtend en avond gebouwd. Frontend: VERZOEKEN 18 (chat D).

**Af (stand 15-12-2026)**
- **Schema en controle:** `DATAMODEL.md` (fmt 2), `UPDATE.md` als enige updateprocedure, `scripts/check.py` bij elke push (`pages.yml`).
  Verwijzing naar `AFSPRAKEN.md` in `CLAUDE.md`, `AGENTS.md` en `README.md`. Delpher via de shell staat in `AFSPRAKEN.md`.
- **Afgeleide waarden (besluit 10-12-2026):** frontends rekenen niets zelf uit. `build_stats.py` → `stats.json` (spelers met
  `betaald`/`amateur`/`totaal`/`carriere`/`eerste_wedstrijd`, trainers, seizoenen, ranglijsten, records, tijdlijn met beide tijdperken,
  erelijst met `tijdperk`, `logo_per_seizoen`, stadions, `amateur_en_betaald`) en `build_week.py` → `week.json` (jubilea, mijlpalen,
  deze week, weetjes, volgende wedstrijd, `uitslag_volgt`, `achterstand`, `club`, `tellers`, `jarigen`). Alleen filterlijsten mogen
  de zichtbare rijen zelf optellen. Telregels: `CLAUDE.md` en `AFSPRAKEN.md`.
- **Stadion per wedstrijd:** `pipeline/stadions.json` + `stadions.py` (De Kraal, De Koel, Sportclub Venlo '54 en afwijkende speelplaatsen).
- **Speelduur:** velden `duur` en `verlenging` in `data.json`; `speelminuten()` rekent ermee. Bij een rode kaart (of tweede gele) zonder
  wissel geldt de kaartminuut uit `cd` als moment van eruit (14-12). Verlenging uit de notitie alleen via het losse woord "verlenging"
  of "n.v." (`VERLENGING_NOTITIE`, ook in `check.py`).
- **Vaste wedstrijd-ID's:** `wid` in `data.json`, register `pipeline/wedstrijd_ids.json` (alleen aanvullen). Alle frontends en scripts
  lezen `wid`; nieuwe code leidt het niet af.
- **Beheerscherm:** de wachtrij (`pipeline/beheer/wijzigingen.json`) wordt automatisch verwerkt (`beheer-bouwen.yml` →
  `verwerk_wachtrij.py` → `beheer_data.json`); Daves invoer wint, afwijkingen staan in `pipeline/beheer/overschreven.json`.
- **Automatische wedstrijdinvoer** (`wedstrijd-invoeren.yml`, `wedstrijd_invoeren.py`, `aftrap.py`): invoer één uur na afloop
  (aanvang + 115 min + 60 min). Fase 1: ESPN + clubverslag vvv-venlo.nl (of ESPN + Wikipedia als die er al staat). Fase 2: Wikipedia vult
  kaarten, scheidsrechter en toeschouwers aan (tot 3 dagen na het duel). Aanvangstijden: `fx_override.txt` > `aftraptijden.json` (chat A,
  twee bronnen) > `aftrap.json` (ESPN, alleen gaten). `test_club.py` heeft 12 controles zonder netwerk.
- **Workflows (8):** `pages.yml`, `beheer-bouwen.yml`, `wedstrijd-invoeren.yml`, `bronnen-ophalen.yml`, `archieffotos.yml`,
  `beelden-inbox.yml`, `onedrive-inbox.yml`, `beelden-draaien.yml` (chat E). Opslaan via `scripts/opslaan.sh` (3 pogingen,
  `OPNIEUW_BOUWEN` bij conflicten in gegenereerde json). `pages.yml` zet de cacheversie over alle `site/*.json`. Overzicht: `UPDATE.md`.
- **Sterretje bij speelminuten (15-12-2026):** `docs/CONTROLE.md` heeft de secties *Speelminuten onbekend* (per duel, met reden) en *per speler*
  (welke duels het sterretje bij een speler veroorzaken). Gegenereerd door `build_controle.py` uit `stats.json` → `minuten_per_wedstrijd`.
- **Verzoeken van D, E en F afgehandeld (16-12-2026):**
  - functies van clubmensen: `rollen` en soort `S` (zie *Klaar voor andere chat*, A/B); beheer: rol `ondersteunend`;
  - `broncontrole` wordt na de beheerlaag opnieuw berekend (`beheer_laag._broncontrole`), dus ook voor duels uit de wachtrij;
  - selectie-acties draaien voor én na het aanvullen uit de opstellingen; een actie die dan nog niets doet staat in
    `pipeline/beheer/overschreven.json` → `zonder_effect` en geeft een waarschuwing in `check.py`;
  - `squads.bronnen[seizoen]` = bronnen van een selectie uit het beheerscherm;
  - beelden: `uitsnede` naast `draai`; `koppelingen[].positie` in DATAMODEL.
- **Levensloop per persoon (16-12-2026, wens Dave):** `pipeline/personen_tijdlijn.json` wordt ingelezen; `data.json` krijgt `levensloop` bij
  `players` en `staff` (op datum gesorteerd, `een_bron` automatisch bij minder dan twee bronnen; onbekende ID of ontbrekende bron stopt de bouw).
  Eerste persoon: `jo-van-daalen` (21 gebeurtenissen). DATAMODEL bijgewerkt.
- **Verbeterpunten (16-12-2026, akkoord Dave):** tests in `pages.yml` (`scripts/tests.sh`; faalt een test dan geen publicatie); Wikipedia-aanvulling tot 3 keer
  per duel zolang toeschouwers of scheidsrechter ontbreken; verlengingsregel op één plek (`pipeline/speelduur.py`); `checkout@v7` en `setup-python@v7`. Nog op de oude versie: `configure-pages@v5`, `upload-pages-artifact@v3`, `deploy-pages@v4`.
- **Amateurduels via de wachtrij (16-12-2026, besluit Dave):** `amateur_wedstrijd` / `nieuwe_amateur_wedstrijd` → `beheer_data.json` → `amateur`, over het bronbestand
  gelegd door `beheer_laag.amateur_overlay` (DATAMODEL, *Beheerlaag*). Het tabblad *Amateurduels* van F gebruikt dit sinds 16-12-2026.
- **Bronnen uit de wachtrij (16-12-2026, punten van F):** een echte bron vervangt `beheerder (geen bron opgegeven)` (`samenvoegen`, ook voor oudere invoer);
  bij een nieuw of gewijzigd amateurduel krijgt een bron uit de wachtrij `url` en `velden` (zelf meegestuurd, anders `uitslag` + `verslag` als het duel een uitslag heeft, anders
  `verslag`); `build_data.py` leest de bronkoppelingen van amateurduels nu ook via de beheerlaag, zodat de link en velden in `bronnenlijst` komen.
- **Automatische invoer onder de twee-bronnenregel (16-12-2026, besluit Dave; verzoek Almere):** `pipeline/gezag.py`. Elk wachtrij-item heeft een gezag:
  `dave` (beheerscherm, `door` = naam; of `besluit_dave: true`) wint van alles; `bron` (`door` begint met `automatisch` of `chat`) is gewone brondata.
  `rec['gezag']` per veld en `waarnemingen` per bron staan in de laag (afgeleid uit de items, ook voor oude invoer; `w0013` kreeg `besluit_dave`).
  Voor `a` en `ev` van invoer uit bronnen: twee of meer bronnen met dezelfde andere waarde winnen; staat het item er met twee bronnen, dan blijft het;
  één tegen één = `onbeslist`. Een item uit bronnen overschrijft nooit een veld van Dave. `overschreven.json`: `afwijkingen` alleen Daves eigen invoer
  (nu 5 i.p.v. 8), plus `bron_keuzes` en `onbeslist`. `wedstrijd_invoeren.py`: bij verschil tussen ESPN en clubverslag (tot 3 minuten, of andere toeschouwers)
  ESPN voorlopig, beide waarden in de `samenvatting`, `waarnemingen` in het item (ook in fase 2 met Wikipedia, ook als er verder niets aan te vullen valt).
  Getest: `pipeline/test_bronnen.py` (21 controles, in `scripts/tests.sh`) en een proef met testitems (2 bronnen verbeteren een minuut, één tegen één
  laat de bestaande waarde staan, Daves toeschouwersaantal blijft staan); `data.json` bleef identiek.
- **Tijdlijn en stadions (16-12-2026, punt van A):** `build_stats.py` zet alleen voor VVV-stadions (`thuisstadions["VVV-Venlo"]`) of een stadion met een VVV-duel op de datum
  een moment in de tijdlijn ("Eerste/Laatste wedstrijd in …"); naamswissels alleen bij VVV-stadions. A kan `geopend`/`gesloten` van stadions van tegenstanders dus weer als
  veld zetten in `stadions.json` (nu staan ze in de `notitie`). `stats.json` bleef identiek; getest met tijdelijke datums.
- **Bondswissel (19-12-2026, besluit Dave):** een wissel van bond (LVB, NBVB, NVB) is geen promotie of degradatie (`build_stats.py`
  `bond_amateur()`, e5460ff; getest in `pipeline/test_stats.py`, in `scripts/tests.sh`). De regel "degradatie 1911-12" is weg; na de herbouw
  staat "Limburgsche Voetbalbond (LVB)" in de competitienamen en teksten. Het niveaulabel heeft geen actie nodig (geen `levels` vóór 1954).
- **Bond per amateurseizoen (19-12-2026, wens Dave):** `seizoenen[s].bond` in `stats.json` voor het seizoensoverzicht "(A)" plus bond
  (weergave door D): NBVB 1906-07, LVB 1909-10, NVB 1911-12 t/m 1928-29, KNVB 1929-30 t/m 1953-54; seizoenen zonder stand krijgen geen bond.
  Daarbij `seizoenen[s].niveau` voor amateurseizoenen met een stand: de klasse zonder bondsnaam (`niveau_amateur`; 1906-07 "2e klasse" ("afdeling" weg, besluit Dave 19-12),
  1909-10 "1e klasse", andere namen ongewijzigd); `tables[s].competitie` houdt de volledige naam (kop van de stand op de seizoenspagina).
- **Stand lopend seizoen automatisch (20-12-2026, melding Dave):** oorzaak: de automatische invoer werkte alleen het duel bij, de stand
  kwam alleen met de hand (`standings_vb.txt`), dus na VVV – Jong FC Utrecht bleef hij op 19 duels. Nu `pipeline/stand_ophalen.py`
  (na elke invoer-job en 's ochtends in job `stand`): ESPN-standings + Wikipedia-tabel, alleen bij volledige gelijkheid (twee-bronnenregel)
  wachtrij-item `stand` → `beheer_data.json` `standen` → `beheer_laag.standen()` over `tables[s]` zolang `standings_vb.txt` niet verder is
  (`src` "ESPN, Wikipedia", nieuw veld `bijgewerkt`). Droge run op de branch (50610579900): ESPN en Wikipedia gelijk na 20 duels, VVV 5e
  met 32 punten. Live na samenvoegen met `main` (eerste ochtendrun of een handmatige run zonder datum). Test: `pipeline/test_stand.py`.
- **`een_bron_velden` (besluit Dave 20-12-2026):** blijft in `data.json`, gaat niet naar de beheerlaag, en de site hoeft het niet te tonen
  (A 7ae9027).
- **Controleronde voetbalarchieven.nl (20-12-2026, akkoord Dave):** `pipeline/controle_va.py`, job `controle` in `wedstrijd-invoeren.yml`
  (maandag 05:41 NL, of met de hand `controle = 1`). Toeschouwers → waarneming, rode kaarten → deelwaarneming, uitslag/scheidsrechter
  (achternaam)/doelpuntenmakers → melding; alleen een item als het iets toevoegt, geen dubbele. `beheer_laag` gebruikt nu de waarnemingen van
  alle records van een duel samen (data.json bleef gelijk). Droge run op de branch (50630436768): 3 van 20 duels ingevuld bij voetbalarchieven.nl,
  1 item (VVV – Heracles 7-8-2026: toeschouwers 6.309 tegen 6.500 op de site). AFSPRAKEN, UPDATE.md, DATAMODEL bijgewerkt; test `test_controle_va.py`.
- **Onderzoek extra bronnen (20-12-2026, toestemming Dave):** zie `docs/BRONNEN-ONDERZOEK.md`. voetbalarchieven.nl is bereikbaar maar loopt
  maanden achter (2026-27: alleen ronde 1-3) en heeft geen minuten, opstellingen of gele kaarten: voorstel = wekelijkse controleronde die
  onbesliste waarden beslist (wacht op akkoord Dave). Competitiesite (keukenkampioendivisie.nl) geeft 429 op alles en voetbal.com 403: niet
  automatisch bruikbaar; toegang vragen is een keuze van Dave.
- **Kaart Oulad M'Hand, VVV – Jong FC Utrecht 19-12-2026 (besluit Dave 20-12-2026; punt van A onder A *Klaar voor andere chat*, 324dfd4,
  afgehandeld):** wachtrij-item w0022 met bron "De Stentor (verslag VVV-Venlo – Jong FC Utrecht, december 2026)" (geen url, `velden: ["kaarten"]`,
  notitie) en een deelwaarneming (`waarnemingen.cd` met `deel: true`): De Stentor bevestigt alleen die kaart. `gezag.besluit_cd` telt nu per
  kaart; `onbeslist` is leeg, de waarschuwing in `check.py` weg, en `een_bron_velden` is weg (elke kaart twee bronnen: 5 via ESPN + Wikipedia,
  Oulad M'Hand via ESPN + De Stentor). Herbruikbaar: zie UPDATE.md (*Bron die één kaart bevestigt*) en DATAMODEL (*Beheerlaag*).
- **Bronnaam "Wikipedia – 27" (20-12-2026):** `bron_van()` nam het laatste stuk van de url; de paginatitel "2026/27" bevat een `/`. Nu de titel
  na `/wiki/` ("Wikipedia – VVV-Venlo in het seizoen 2026/27"); bestaande items en de laag hersteld.
- **Grens NVB/KNVB (20-12-2026, besluit Dave):** de NVB kreeg op 8-12-1929 het predicaat Koninklijk; 1929-30 blijft het eerste
  KNVB-seizoen (`EERSTE_KNVB_SEIZOEN`, commentaar in `build_stats.py` en DATAMODEL bijgewerkt).
- **Voorzitter 1998-99:** opgelost door A (6222199: Van Knippenberg waarnemend tot 25-3-1999, daarna Geraeds).
- **Eerste kampioenschap (19-12-2026, besluit Dave):** alleen 1906-07 is het eerste kampioenschap; de regel 1905-06 is weg (A, 7134b02,
  herbouwd). Geen wijziging in `build_stats.py` nodig.
- **Opruiming (14-12-2026):** losse analyse- en oude testscripts uit `pipeline/` weg, `base_v1.xlsx` niet meer in git.
- **Tests (15-12-2026):** `test_claude.js` 260/260. Vaste aantallen in de test volgen de data: de aantallen voor "LVB wisselbeker" en
  Gijs Nass (datagroei van chat B) en de debutanten van Rob Baan (nu uit `stats.json` gelezen) zijn bijgewerkt.
- **Sponsors:** voorlopig niet registreren (besluit Dave 14-12-2026); `seizoensinfo` blijft "gepland" in DATAMODEL.

**Openstaand**


- **Eerste echte run met het clubverslag** (`club()` / `club_parse()`): getest op nagemaakte verslagen, niet op de live pagina
  (vvv-venlo.nl is vanuit de werkruimte van Claude niet bereikbaar). Op de branch bewezen met een droge run (50546382897: verslag
  gevonden, 2-3, klopt met ESPN). **Nog te bewijzen op `main`:** de echte invoer na samenvoegen (voor 19-12 via de ochtendruns, daarna bij
  8-1-2027). Kritieke punten: kopregel, datumregel boven het verslag, links `/nieuws/<slug>`.
- **ESPN-aanvangstijden**: `aftrap_ophalen.py` heeft live gedraaid (`aftrap.json`: 19-12-2026 16:30 en 8-1-2027 20:00); een afwijking met
  `aftraptijden.json` verschijnt als "let op" in de bouw.
- **Aanvulling met Wikipedia** (fase 2): tot 3 pogingen per duel zolang toeschouwers of scheidsrechter ontbreken; blijft er daarna iets leeg, dan vult Dave
  of een datachat de rest aan (zie de `samenvatting` van het wachtrij-item).
- **Bronnenlijst bij automatische invoer:** `beheer_laag._bronnenlijst` geeft elke bron van een duel in de laag alle velden van dat duel
  (bijv. vvv-venlo.nl krijgt `kaarten` en `toeschouwers`, die het clubverslag niet geeft). Beter: `wedstrijd_invoeren.py` zet per bron `velden`
  (kan sinds 20-12-2026). Nog te doen door C.
- **Zwakke plek in `pipeline/test_claude.js`:** na een paginawissel wacht de test maar 5 ms (`sleep(5)` in `go()`). Op een trage runner kan een
  controle daardoor toevallig falen; komt de trainertest of een andere paginatest terug, kijk dan eerst daar (eventueel wachten tot `#main` gevuld is).

**Klaar voor andere chat** (alleen wat nog open is; afgehandelde punten zijn verwijderd)
- **A – soort club (2-1-2027, besluit Dave):** vul `pipeline/clubsoort.json` aan met `{soort: prof|amateur|overig, bron}` voor de
  560 clubs zonder soort. De lijst staat in `docs/CONTROLE.md` (*Tegenstanders zonder soort club*), meeste duels eerst. Bovenaan staan
  Helmond (66), De Valk (45), VOS (43), Tegelen (36), SV Blerick (34), Helmondia (33), RFC Roermond (29) en SV Roggel (26).
  - Prof betekent "heeft ooit betaald voetbal gespeeld", ook als dat niet tegen VVV was (bijv. RFC Roermond?, buitenlandse
    profclubs). Die moeten er met bron bij.
  - Bij jeugd- of tweede elftallen vul je de moederclub in. Voorbeelden: Schalke 04 U23, VfL Bochum U23, VfB Stuttgart II en
    Borussia Mönchengladbach U23 volgen vanzelf. Voor Jong Genk en Helmond 2 (HVV Helmond) gebruik je `{moeder, bron}`.
  - Controleer de automatisch gevonden moederclubs van Eindhoven 2 (FC Eindhoven) en Wilhelmina 2 (Wilhelmina).
  - `overig` is alleen voor elftallen die geen club zijn. Combinaties van alleen profclubs, zoals "PSV (comb.)", "Roda JC (comb.)"
    en "RKC Waalwijk (comb.)", eerst aan Dave voorleggen.
- ~~**D – tegenstanders: prof/amateur en oefenduels (2-1-2027, wens Dave):**~~ (gedaan door D, 2-1-2027: zie D *Af*) maak op de tegenstanderspagina onderscheid tussen
  profclubs en amateurclubs op basis van `data.json` `clubsoort[club].s`: prof, amateur, overig, of onbekend als de club ontbreekt.
  - Voorstel: een facet of tabje "Soort club" met de keuzes Profclubs, Amateurclubs, Overige elftallen en Onbekend
    (DE Profiklubs / Amateurklubs / Andere Auswahlmannschaften / Unbekannt; EN Professional clubs / Amateur clubs / Other teams /
    Unknown).
  - Toon ook de oefenduels uit `stats.json` `oefen_tegenstanders`, per tijdperk `betaald`/`amateur`, bijvoorbeeld als soort duel
    "Oefenduels" naast de officiële cijfers. `alleen_oefen: true` betekent dat de club niet in `tegenstanders` staat.
  - Let op: `TEG(n)` en `clink` kijken alleen naar `tegenstanders`. Moeten clubs met alleen oefenduels een clubpagina of link
    krijgen, dan moet ook `oefen_tegenstanders` meetellen. Houd daarbij de kale-naam-test (TSV) in `test_claude.js` in het oog.
  - De officiële tellingen ("aantal tegenstanders", `tegenstanders`) blijven ongewijzigd.
- ~~**D – oprichters (2-1-2027, wens Dave):**~~ (gedaan door D, 2-1-2027: zie D *Af*) personen met `opr` (in `players` en `staff`) krijgen een label of symbool "Oprichter van VVV
  (1903)" (DE "Gründer des VVV (1903)", EN "VVV founder (1903)"): op de persoonspagina bij de naam en, als het past, in lijsten. Bij `opr: 2`
  komt "waarschijnlijk" erbij (DE "wahrscheinlich", EN "probably"), met een uitleg bij het aanwijzen ("koppeling met de oprichter
  waarschijnlijk, niet bewezen"). Op de oprichtingspagina kan bij `oprichting.oprichters[].persoon` een link naar de persoon komen. Nu
  `th-breuers` en `lebesque` (beide 2).
- ~~**D – periode in de amateurtijd (2-1-2027, besluit Dave):**~~ (gedaan door D, 2-1-2027: zie D *Af*) gebruik voor de periode van een speler in de amateurtijd
  `spelers[id].seizoenen_amateur` in plaats van `amateur.seizoenen`: het seizoensbereik (kpi "seizoenen" op de spelerpagina), de loopbaan
  ("Speler"), het filter "Actief in" in de spelerslijst (ook voor spelers met `alleen_niet_officieel`) en de periode in de lijst. Voor het
  betaald voetbal blijft `betaald.seizoenen`. Tellingen blijven officieel: wie "x seizoenen" of een aantal seizoenen toont, telt
  `amateur.seizoenen` (officieel). Ik vond in `app.js` alleen `rng(A.seizoenen)` (bereik, geen aantal) en de lijsten hierboven; een aantal
  seizoenen gebruikt de site voor spelers niet. De brug 1944-45 (`sluitAan`) blijft op de nieuwe lijst werken.
- ~~**D – selectie en seizoensregel (1-1-2027):**~~ (gedaan door D, 1-1-2027: zie D *Af*)
  - `seizoenen[s].selectie[]` met `alleen_oefen: true`: toon ze in de selectie van het seizoen, gemarkeerd als "alleen oefenduels
    ({oefenduels})" (DE "nur Freundschaftsspiele", EN "friendlies only"), met 0 officiële duels. Ze hebben geen eigen blok in de
    selectietotalen en horen niet bij "wie speelde" in de officiële tellingen. Nu in 31 amateurseizoenen (bijv. 1908-09: 5 spelers).
  - `seizoenen[s].notitie` `{nl, de, en, bronnen[{naam, link?}]}`: toon de tekst in de gekozen taal bovenaan de seizoenspagina, met de
    bronnen (naam als link). Nu bij 1907-08 en 1908-09.
- ~~**D – uitslag na protest (1-1-2027):** heeft een duel `na_protest` `[thuis, uit]`, toon dan achter de uitslag "(2-2)" (thuis-uit,
  zoals de uitslag zelf) met een title/tooltip "uitslag na toegewezen protest, niet officieel" (DE "Ergebnis nach stattgegebenem Protest,
  nicht offiziell", EN "score after upheld protest, not official"). Dat geldt op de wedstrijdpagina (kop), in de wedstrijdlijsten (seizoen,
  club, zoeken) en op de clubpagina. Niet in standen, totalen of de W/G/V-pil; het resultaat blijft dat van `gf`/`ga`. Eerste geval:
  Wilhelmina (Maastricht) – VVV 2-1 (2-2), 13-11-1910.~~ (gedaan door D, 1-1-2027: zie D *Af*)
- ~~**D – berekende stand tonen (1-1-2027):** heeft `tables[s]` het veld `berekend` `{duels, van}`, toon dan boven de stand "Berekende stand
  ({duels} van {van} duels)" in NL/DE/EN (bijv. DE "Berechnete Tabelle ({0} von {1} Spielen)", EN "Calculated table ({0} of {1} matches)")
  in plaats van "Eindstand" of "Tussenstand van …". Een korte uitleg kan erbij: "berekend uit de bekende uitslagen; niet compleet". Markeer
  geen kampioen of eindplaats uit de tabel; staat er `eindplaats` (met bron), toon die zoals bij een tussenstand. `notitie` blijft
  eronder. Komt als eerste voor bij 1910-1911 zodra B de data overzet.~~ (gedaan door D, 1-1-2027: zie D *Af*)
- ~~**E – clublogos.json (30-12-2026):** onder een oude naam staan nog logo's: NAC, Wilhelmina'08, Reuver, Roggel, Haelen, SHH, Union Nettetal,
  Wittenhorst. `build_beelden.py` zet ze nu bij de vaste naam (heeft die al logo's, dan gelden die); graag de sleutels hernoemen of weghalen.~~ (gedaan door E, 30-12-2026)
- **A, B, E – interne opmerkingen (29-12-2026, ter info):** het publicatiefilter haalt ze bij de bouw weg, dus niets is verplicht. Nieuwe
  teksten graag zonder "besluit Dave …", "(docs/…)" of bestandsnamen; wat alleen intern is tussen `[[intern: …]]`. Komt er een nieuwe
  vorm bij die het filter niet kent, dan geeft `check.py` een FOUT; meld het aan C. Waar ze nu in de brondata staan: A
  `wedstrijd_bronnen.json` (220× Dave, 1937× docs/), `club.txt` (37× Dave, 10 pdf-namen); B `amateur/wedstrijden.json` (90× Dave),
  `personen_extra.json` (62× Dave, 38 pdf-namen), `knvb_najaar1954.json` (6×); E `beelden/catalogus.json` (alleen `toestemming`/`notitie`
  komen op de site).
- **B – daarna (29-12-2026):** A. Schmitz en J. Deltrap in de opstellingen (tests staan het nu toe); na D's vertalingen Buskes als
  erevoorzitter (1948) en Jac. Drost als 2e penningmeester in `club.txt`; eventueel `schrijfwijzen` voor de kandidaten hierboven.
- **F – beheerscherm:** in `beheer/beheer.html` r.108 `['E','Europees']` uit `TYPES` en r.1024 `'E'` uit de telt-lijst; `verwerk_wachtrij.py`
  weigert `E` al.
- ~~**E – beeldbank:** bijschriften met "Intertoto" kloppen nog, maar b1056 en b1059 (ANP-bulletins VVV – PSG 13-8-1978 en VVV – Tottenham
  10-8-1978) noemen "Intertoto" terwijl de Intertoto van 1978 in mei was; nakijken. `pipeline/beelden/logos_ontbrekend.py` en
  `docs/LOGOS-ONTBREKEND.md` noemen nog "Europees" bij officiële duels.~~ (gedaan door E, 29-12-2026)
- ~~**D – Besloten (24-12-2026):** bij `matches[].besloten` bij Toeschouwers "Besloten" tonen (de "nicht öffentlich", en "behind closed
  doors") op de wedstrijdpagina, in het wedstrijdblok en in de lijstkolom Publiek, in plaats van leeg. Nu 32 oefenduels.~~ (gedaan door D, 24-12-2026)
- ~~**D – wedstrijdpagina zonder `raw` (24-12-2026, gedaan door C, graag nakijken):** in `site/assets/app.js` toont de wedstrijdpagina
  nu `m.doelpuntenmakers` (naam met link, "(3×)", strafschop/eigen doelpunt met de bestaande teksten) in plaats van `m.raw`, met dezelfde regel
  "Minuten en tussenstanden onbekend."; de drie filters op het oude adres gebruiken de constante `OUDE_SITE`; `BUILD` in `site/index.html`
  is 2026-12-24-3. Daarna (fmt 3): `unpack` in `logic.js` accepteert `DATA_FMT` [2,3] en gooit anders een fout met `fmt`; de
  laadroutine in `app.js` herlaadt dan één keer en toont een melding (nieuwe tekst in `i18n/de.js` en `en.js`).~~ (nagekeken door D, 24-12-2026: klopt)
- **Dave – rest van `pipeline/raw/` (tm_*, wf_*):** niet verwijderd. Geen script leest ze, maar elk bevat 3 rijen die nergens anders
  staan: oude programmaversies van RKC (27-11, "verpl."), Vitesse en Almere City 2026-27 zonder uitslag; `tm.txt`/`wf.txt` hebben dezelfde
  duels met uitslag. Weg als Dave dat goedvindt.
- **F – wachtrij-status `voorstel`** (24-12-2026): `oefenduels_invoeren.py` zet oefenduels die alleen Wikipedia geeft als
  `nieuwe_wedstrijd` met `status: "voorstel"` (`door: "automatisch (oefenduel)"`). Graag in het tabblad Wachtrij een filter "Voorstellen" en
  per voorstel **Goedkeuren** (status → `nieuw`, `besluit_dave: true`, eventueel velden aanvullen) en **Afwijzen** (status → `afgewezen`);
  `verwerk_wachtrij.py` laat `voorstel` liggen. Een afgewezen voorstel komt niet terug. In `beheer/LEESMIJ.md` opnemen.
- ~~**D – geschrapt (24-12-2026):** bij `matches[].geschrapt` de soort uit `c_orig` tonen met het label "· geschrapt" (bijv. "Eerste divisie ·
  geschrapt"), net als bij gestaakt, maar mét de gewone uitslag (het duel is uitgespeeld) en zonder uitslagbolletje (telt niet mee). In het
  soortfilter bij wedstrijden een keuze "geschrapt" (naast "gestaakt" en "teruggetrokken"), en zoeken op "geschrapt" laten vinden. In
  de drie talen (nl "geschrapt", de "annulliert"/"gestrichen", en "annulled"/"expunged"; keuze aan D). Nu één duel: SC Amersfoort – FC VVV 17-10-1982.~~ (gedaan door D, 24-12-2026)
- ~~**D – formulier Bijdragen omzetten naar uploaden in stukken** (23-12-2026, video's > 90 MB): de Worker kent geen enkel POST meer.
  Formulier volgt `POST /start` (JSON met velden, `cf-turnstile-response` en `bestanden: [{naam, grootte, type}]`) → per bestand
  `PUT /deel?id=&bestand=&uploadId=&nr=&token=` met `bestand.slice((nr-1)*deelgrootte, nr*deelgrootte)` (voortgangsbalk over alle bytes;
  een mislukt stuk een paar keer opnieuw proberen) → `POST /klaar` met `{id, token, delen: {<bestand>: [{nr, etag}]}}`; bij annuleren
  `POST /afbreken`. `BIJDRAGEN.url` is de basis-URL (zonder pad). Grenzen voor de uitleg: 20 bestanden, 2 GB per bestand, 5 GB samen.
  `Info@Good-Old.nl` blijft op de pagina staan als contactadres. Details: `cloudflare/bijdragen/README.md`, "Endpoints".~~ (gedaan door D, 23-12-2026)
- **E – inzendingen in de inbox:** mappen `inbox/inzending-…` komen binnen als `te_beschrijven` met Bron, Rechten, Publiceren en de
  Opmerking (het bericht) in `aanlevering`. Graag bij de eerste echte inzending nagaan dat de inboxronde ze goed verwerkt; een pdf en een
  video zonder `Fragment:` blijven in de inbox staan (met de hand afhandelen). Het e-mailadres staat alleen in `inzending.json` in de
  privé-bucket; neem het niet over in de catalogus (ook niet als een inzender het in het bericht zet).
- ~~**D – voorzitter per seizoen** lezen uit `stats.json` → `voorzitters[seizoen]` (`[{id, naam, rol}]`, ook Z-rollen uit `rollen`), niet uit
  `staff[].f === 'Z'` (`app.js`, `pSeizoen`). Daarmee verschijnt Van Knippenberg als voorzitter RvC in 2026-27.~~ (was al gedaan door D, 19-12-2026)
- **A – stadions betaald voetbal:** nog 130 officiële profduels zonder stadion (was 1401); zie A *Openstaand*.
- **A – geboortedatums** van 10 profspelers (`stats.json` → `records.zonder_geboortedatum`); zonder datum tellen ze niet mee in de
  leeftijdsrecords.
- **A – eerste doelpunten:** nog 4 eerste doelpunten zonder minuut (o.a. Zorgvliet 1957, Koppers 1962; zie A *Openstaand*). Debuten op `zeker: false`: 0.
- **B – tijdlijn, voorzitters:** A heeft de periodes van Gerits, Hovers, Sprengers en Vlaminckx rechtgezet (zie A *Af*). Nog open: Van Daalen en Tjen Tjauw Min (1955-56, 1956-57, 1958-59) en de amateurtijd.
- **B – stadions amateurtijd:** vanaf wanneer VVV op De Kraal speelde en waar daarvoor (`thuisstadions` → `VVV-Venlo`), en de
  thuisvelden van tegenstanders vóór 1954 (202 officiële amateurduels zonder stadion).
- **B – spelers in beide tijdperken:** pas 10 spelers staan in beide tijdperken, omdat veel amateuropstellingen ontbreken (vooral 1946-47
  t/m 1953-54 en de 9 KNVB-duels najaar 1954). Delpher kan helpen.
- **B – amateurduels:** `a` en `stadion` gaan nu door naar `data.json`; B vult ze in de brondata. `een_bron` blijft jouw punt; gebruik `duur`, `verlenging` en `invallers`/`uitgevallen` zelf waar nodig
  (zie DATAMODEL). Zet `k: 1` bij een amateurtoernooiduel als de wedstrijdnaam van toen "VVV" moet zijn.
- **E – logo's** (`stats.json` → `dekking.logo`): VVV-logo's per periode (nu één zonder periode); 76 van de 127 profclubs zonder logo
  (was 87; SC Veendam en Haarlem hebben er nu een), met de meeste duels eerst: FC Wageningen (30), SVV (27), SC Amersfoort (26),
  FC Vlaardingen (24), AGOVV Apeldoorn (21); oude logo's van bestaande clubs als `periodes` (nu alleen Ajax 1991-2025).
- **F – items van de controleronde** (20-12-2026): type `wedstrijd` met `velden: {}`, `door: "automatisch (controle voetbalarchieven.nl)"`,
  alleen `waarnemingen` en meldingen in `samenvatting`, een extra veld `controle` (vingerafdruk) en een bron met `velden` (wat hij bevestigt).
  Graag zo tonen dat de meldingen in de `samenvatting` opvallen (Dave beslist), en in `beheer/LEESMIJ.md` opnemen.
- **A – toeschouwers VVV – Heracles Almelo 7-8-2026:** site 6.500, voetbalarchieven.nl 6.309 (melding van de controleronde). Graag nazoeken
  met een derde bron.
- **F – wachtrij-item `stand`** (20-12-2026): `stand_ophalen.py` zet items met `type: "stand"`, `doel` = seizoen, `velden.rows` (20 regels
  `[plaats, club, gespeeld, W, G, V, voor, tegen, punten]`) en `bijgewerkt`. Graag in het tabblad Wachtrij netjes tonen (label + samenvatting
  volstaat) en in `beheer/LEESMIJ.md` opnemen; het beheerscherm hoeft zelf geen stand in te voeren.
- **A – stand lopend seizoen:** `standings_vb.txt` per speelronde bijwerken is niet meer nodig (de automatische stand wint zolang hij verder is);
  een blok dat verder is, wint wel. Aan het eind van het seizoen de eindstand zoals gewoonlijk in `standings_vb.txt`.
- **A – bron toeschouwers SC Heerenveen 28-10-2025:** `build_data.py` r.~285 zet `rec['src']['a'] = 'TM'` ook als Transfermarkt geen aantal
  heeft (`t['att']` leeg); daardoor staat Transfermarkt met `toeschouwers` in de bronnenlijst, terwijl 3.692 uit `match_fix.json` (Wikipedia)
  komt. Voorstel: alleen `src.a = 'TM'` zetten als `t['att']` er is (net als r.~190), en bij een `a` uit `match_fix.json` de bron in `src.a`
  zetten. Ligt in jouw bestand, daarom niet door C gedaan.
- ~~**A – notities Heracles 1993 (besluit Dave 22-12-2026):** de notities bij 9-5-1993 en 12-5-1993 (Heracles Almelo) mogen weg; dat het
  duel gestaakt is en waar het restant staat, staat nu in `gestaakt` / `c_orig` / `overgespeeld`.~~ (gedaan door A, 22-12-2026)
- ~~**D – gestaakte duels (22-12-2026):** bij `matches[].gestaakt` de soort uit `c_orig` tonen (bijv. "Competitie") met het label
  "gestaakt", in plaats van "niet meegeteld"/X; bij `overgespeeld` een link naar dat duel (wid). Het duel telt nog steeds nergens mee.~~ (gedaan door D, 22-12-2026)
- **A – `match_fix.json` en `src`** (melding, geen actie nodig): een `src` in `match_fix.json` vervangt het hele `src`-object
  (`_m[k] = v`), daarom zette A bij Heracles 7-8-2026 alle velden. Dat gaat goed (rf, ev, lu bleven). Per veld samenvoegen
  (`_m['src'].update(v)`) zou robuuster zijn; dat is een kleine wijziging in `build_data.py` als A dat wil.
- **Alle chats:** draai bij een volledige bouw eerst `build.py` en dan `build_data.py` (zoals UPDATE.md); commit `pipeline/wedstrijd_ids.json`
  mee als je lokaal bouwt. Voer gespeelde duels niet met de hand in (automatisch), tenzij `week.json` → `achterstand` ze na een paar dagen
  nog noemt. Daves invoer wint van alle bronnen; wijkt een bron af, meld het in `pipeline/beheer/overschreven.json`.

## D – Frontend site/ (de enige site)

Terrein sinds 20-12-2026: `site/` (`index.html`, `assets/`, `verhalen/`, `claude/index.html`), behalve de gegenereerde
json-bestanden en `site/logos/`. Oudere regels hieronder noemen nog `site/claude/`: dat is nu `site/`.

**Af**
- Tegenstanders: soort club en oefenduels (2-1-2027, punt van C, wens Dave): nieuw filter "Duels" (Officieel, standaard, of Oefenduels).
  De cijfers in de tabel komen dan uit `tegenstanders` of uit `oefen_tegenstanders` en worden nooit opgeteld. Verder een filter
  "Soort club" (Alle clubs, Profclubs, Amateurclubs, Overige elftallen, Onbekend; met aantallen) en een kolom "Soort club" (niet op
  telefoon). Alles combineert met Tijdperk, Land, Bestaat nog en zoeken. Levert een zoekopdracht onder Officieel niets op, dan volgt eerst
  de bestaande verwijzing naar de amateurtijd en daarna die naar de oefenduels (`#of-oefalt`), met de cijfers van de oefenduels. Kop
  aangepast (profclub = heeft ooit betaald voetbal gespeeld). Clubs met alleen oefenduels krijgen links (`clink` kijkt ook naar
  `oefen_tegenstanders`). Elke clubpagina heeft het label van de soort club (bij een elftal van een moederclub: "elftal van PSV" met
  link) en een blok "Oefenduels (tellen niet mee)" per tijdperk. NL/DE/EN; test zonder vaste namen (de TSV-test blijft groen). Nagekeken
  op 390 en 1280 px in drie talen: de tegenstanderspagina (ca. 540 clubs, opbouw binnen ca. 0,2 s), zoeken op Roggel, Gemert, Kozakken
  Boys, SV Roggel, SV Blerick, Jong PSV, PSV (comb.), Militair elftal, MVV Maastricht en Heerlen (onbekend). Geen horizontale scroll en
  geen consolefouten. Punt voor A onder Klaar voor andere chat. BUILD 2027-01-02-3.
- Oprichters herkenbaar (2-1-2027, punt van C, wens Dave): op de persoonspagina staat onder de naam het label "★ Oprichter 1903"
  (DE "Gründer 1903", EN "Founder 1903"). Het linkt naar `#/vvv/oprichting/oprichters`: de router springt naar het deel "De oprichters"
  en zet de focus daar. Bij `opr: 2` staat er zichtbaar "(waarschijnlijk dezelfde persoon)" naast. In de spelerslijst, de spelerstabel en
  oefenspelers van een seizoen, de selectiekaarten en de lijsten bestuur/staf staat een ster achter de naam, met title en aria-label
  ("Oprichter van VVV (1903)", bij 2 met "waarschijnlijk dezelfde persoon"). Alleen als er een ster in de zichtbare lijst staat, komt er
  een legenda "★ = oprichter van VVV (1903)" onder. Zoeken en sorteren werken op de naam, dus de ster stoort niet. Op de oprichtingspagina
  linkt de naam via `oprichters[].persoon`. NL/DE/EN; test zonder vaste namen. Nagekeken op 390 en 1280 px in drie talen: Louis Lebesque,
  Th. Breuers, selectie en seizoen 1906-07, spelerslijst (met en zonder ster: zoeken op Lebesque en op Honda), bestuur, 1990-91 en de
  oprichtingspagina. Geen horizontale scroll en geen consolefouten. BUILD 2027-01-02-2.
- Periode in de amateurtijd met oefenduels (2-1-2027, punt van C, besluit Dave): `spelers[id].seizoenen_amateur` (terugval
  `amateur.seizoenen`) wordt gebruikt voor het seizoensbereik op de spelerpagina, de loopbaan, het filter "Actief in" en de periode in de
  spelerslijst. Tellingen blijven officieel; betaald voetbal is ongewijzigd en de brug 1944-45 (`sluitAan`) blijft werken (Kliphuis:
  één periode 1941–1949). Spelers met alleen oefenduels: op de spelerpagina de kpi's "0 officiële duels" en "1936–1938 seizoenen (alleen
  oefenduels)", in de loopbaan "Speler (alleen oefenduels)", in de lijst "(alleen oefenduels)" met 0 in de kolom Amat. en de periode in
  plaats van "nog geen duel"; ze vallen nu onder het tijdperk Amateurtijd. NL/DE/EN; Kliphuis-test volgt het nieuwe veld; nieuwe test
  zonder vaste namen. Nagekeken op 390 en 1280 px in drie talen: H. Faessen (1905–1907, 1908–1911, 1913–1915), Gijs Nass, A. Heger
  (nu ook 1934–1935 door het Theole-oefenduel), Beb Bakhuys, Sef Heger, Kliphuis, Keisuke Honda (ongewijzigd) en de spelerslijst met
  "Actief in: jaren 00" (met W. Dielen en Goudt als alleen oefenduels). Geen horizontale scroll en geen consolefouten. BUILD 2027-01-02-1.
- Oefenspelers en seizoensnotitie (1-1-2027, punt van C, opdracht coördinator): spelers met `alleen_oefen` staan op de seizoenspagina
  onder de tabel met officiële duels ("Alleen in oefenduels (tellen niet mee): naam (alleen oefenduels (n))"). Zijn er geen officiële spelers,
  dan staat er een eigen blok "Spelers". Op de selectiepagina hebben ze een kaart met "alleen oefenduels (n)" en een uitlegregel. Ze staan
  niet in de sorteerbare tabel, dus tellingen, sortering en gemiddelden blijven zoals ze waren. `seizoenen[s].notitie` staat in de gekozen
  taal in de kop van de seizoenspagina, met de bronnen als link (1907-08, 1908-09). De dubbele "· ·" in de kopregel van een seizoen zonder
  niveau is weg. De oude, ongebruikte vertaling van de standnotitie 1906-07 is opgeruimd. Alles in NL/DE/EN; tests zonder vaste namen.
  Nagekeken op 390 en 1280 px in drie talen: 1906-07 t/m 1909-10, 1943-44 en 1990-91 (ook de selectie), de spelerpagina van H. Faessen,
  zoeken op "Faassen" (vindt H. Faessen) en `#/speler/faassen` (gaat naar `faessen`). Geen horizontale scroll en geen consolefouten.
  Vraag voor C onder Klaar voor andere chat. BUILD 2027-01-01-6.
- Standnotitie 1906-07 en controle 1906-10 (1-1-2027, punt van B, opdracht coördinator): de nieuwe notitie van B staat in DE/EN klaar in
  `de.js`/`en.js` (een vertaling die nog niet gebruikt wordt geeft geen fout, dus de brondata is niet door D aangepast; de oude notitie
  en vertaling blijven tot B omzet). Nagekeken op 390 px en 1280 px in NL/DE/EN: de seizoenen 1906-07 t/m 1909-10, hun selectiepagina's
  en alle 46 duels. Geen horizontale scroll en geen fouten (alleen geblokkeerde externe video-plaatjes). Makers zonder naam staan
  als "onbekend"/"unbekannt"/"unknown", strafschoppen vertaald. Duelnotities (`note`) en `ev.notitie`/`genoemd` worden niet vertaald
  (het model kent daar geen DE/EN voor); `ev.notitie` en `genoemd` komen niet op de site. Punten voor C en C/B onder Klaar voor andere
  chat. BUILD 2027-01-01-5.
- Uitslag na protest (1-1-2027, punt van C, besluit Dave): heeft een duel `na_protest`, dan staat "(2-2)" (thuis-uit, zoals de uitslag)
  achter de uitslag, klein, cursief en grijs (klasse `.np`): in de wedstrijdlijsten (seizoen, club, zoeken, via `matchTable`), in de
  duellijst op de spelerspagina en op de wedstrijdpagina. Uitleg in NL/DE/EN: "na toegewezen protest: 2-2; telt als 2-1" (DE "nach
  stattgegebenem Protest: …; zählt als …", EN "after an upheld protest: …; counts as …"), in lijsten als tooltip, op de wedstrijdpagina
  zichtbaar onder de uitslag (ook voor schermlezers in de kop). Niet in standen, totalen of de W/G/V-pil. Test zonder vaste namen.
  Nagekeken op 390 px in drie talen: geen afbreken van de uitslag, geen horizontale scroll, geen consolefouten. BUILD 2027-01-01-4.
- Berekende stand 1910-11 (1-1-2027, punten van B en C, opdracht coördinator): een stand met `tables[s].berekend` krijgt de kop
  "Berekende stand (27 van 30 duels)" (DE "Berechnete Tabelle (27 von 30 Spielen)", EN "Calculated table (27 of 30 matches)") en één zin
  uitleg (klasse `.berekendnoot`); geen kampioen of eindplaats uit de tabel, alleen `eindplaats` met bron (nu met 2. / 2nd in DE/EN).
  Data (door de coördinator aan D toegewezen): `standen["1910-1911"]` in `pipeline/amateur/wedstrijden.json` vervangen door de rijen uit
  `lvb_1910_11.json` → `berekende_stand` (VVV boven GSC), met `berekend: {"duels":27,"van":30}`, zonder `tussenstand`, met B's notitie
  (DE/EN erbij; de oude notitie en vertaling zijn weg); eindplaats 2 van 6 (Het Sportblad 8-6-1911) blijft. De bron is nu "berekend uit de
  gevonden uitslagen (kranten 1910-1911)" zonder link, niet meer de Limburger Koerier 14-2-1911. Brontekst van een stand loopt nu via
  `$tv`; "1e klasse Limburgsche Voetbalbond (LVB)" vertaald. Test zonder vaste namen (kop, uitleg, eindplaats, DE/EN). Nagekeken in
  NL/DE/EN op 390 px: kop, tabel, notitie, eindplaats, seizoenenlijst (2/6*); geen consolefouten. BUILD 2027-01-01-3.
- LVB 1908 en A. Berendsen (1-1-2027, punt van B, opdracht coördinator): nieuwe tijdlijntekst voor de oprichting van de LVB door D in
  `pipeline/oprichting.json` (regel 1908-03-08) gezet, met DE/EN; de oude vertaling is weg. Nagekeken in NL/DE/EN op 390 px: datum
  "8 mrt 1908" op de clubtijdlijn en de oprichtingspagina, gedrukte bron `vjb-1910` bij de regel. Clubmens `a-berendsen`: geen lege
  functieregel (soort "Bestuur en management"), maar de pagina zei "Bron: VVV-Venlo clubarchief." terwijl de bron het Voetbal-jaarboekje
  is: een clubmens met `src` toont nu die bron(nen) (met link; "beheer" telt niet), anders blijft het clubarchief. Ook vertaald: "1e klasse".
  De notitie bij een clubmens blijft Nederlands (geen vertaalveld). Test zonder vaste namen. BUILD 2027-01-01-2.
- 1943-44 (1-1-2027, punt van B, opdracht coördinator): de kampioenstekst van B (NL/DE/EN) door D ingevoerd als standnotitie
  `standen["1943-1944"].notitie`. VVV – Kolping SDW 4-6-1944: alle elf makers staan in het scoreverloop, de zeven zonder stand zonder
  "undefined" of lege stand (NL/DE/EN, 390 px); alleen de stand (bijv. "2-0") brak op 390 px midden in af en blijft nu heel (`.tl .ts`
  nowrap). Test met een duel met doelpunten zonder stand (zonder vaste namen). BUILD 2027-01-01-1.
- Zilveren Bal (regionaal) 1924 (1-1-2027, besluit Dave 31-12-2026, punten van B): DE/EN "Zilveren Bal (regional)". Zoektest telt nu de duels
  waarvan het toernooi met "Zilveren Bal" begint; nieuwe controle: het filter "Zilveren Bal" bevat de regionale duels niet, de regionale
  Zilveren Bal is een eigen amateurtoernooi in het soortfilter en de erelijst heeft geen Zilveren Bal in dat seizoen. `ISHOOFD` (palmares)
  sluit "Zilveren Bal (regionaal)" uit; het soortfilter en de toernooien gebruiken al de exacte naam. 390 px in NL/DE/EN bij beide duels en
  seizoen 1923-24 nagekeken. BUILD 2026-12-31-5.
- 1923-25 (31-12-2026, punten van B, opdracht coördinator):
  - Standnotitie 1924-1925 (kampioen 15-2-1925): tekst van B door D ingevoerd in `standen["1924-1925"].notitie`, met DE/EN.
  - Zoeken: de clubs in de zoekresultaten komen nu uit alle tegenstanders, ook clubs met alleen oefenduels, en linken altijd naar hun
    clubpagina. "TSV" toont nu TSV (oefenduel 1957), TSV (Tegelen), TSV Altenfurth en TSV Giesen. `#/club/TSV` blijft de club van 1957
    (geen omleiding).
  - Vertaald: "VVV-bekertoernooi", "Bekerwedstrijden Roermondia", "2e Klasse B Zuid", "2e klasse B", "2e klasse Zuid B",
    "Promotiecompetitie 1e klasse Zuid", "finale", "halve finale" (ronde in de prijzenlijst nu via `$tv`). Zilveren Bal en Graaf Florisbeker
    zijn eigennamen en blijven Nederlands. Mobiel 390 px in NL/DE/EN nagekeken. BUILD 2026-12-31-4.
- Standnotitie 1917-1918 (31-12-2026, punt van B, opdracht coördinator): de Nederlandse tekst van B door D ingevoerd in
  `pipeline/amateur/wedstrijden.json` → `standen["1917-1918"].notitie`, met DE/EN in `de.js`/`en.js`; alles opnieuw gebouwd. BUILD 2026-12-31-3.
- Hele tijdlijn in DE/EN (31-12-2026, opdracht coördinator): alle 177 regels van de clubtijdlijn en de regels van de oprichtingspagina
  verschijnen nu vertaald. Vaste zinnen uit `build_stats.py` (trainer, seizoen/niveau, promotie/degradatie, kampioen, periodetitel, "VVV wint …",
  naam, stadion, records, eerste duels, spelers, jubileum) via patronen (`TLPAT`/`tlVert` in `app.js`); losse teksten (`tijdlijn.json`,
  `oprichting.json`, jubilea), de vier notities en de bron "kranten 1907 …" via `de.js`/`en.js`. Namen, wedstrijden, kranten en citaten blijven
  zoals ze zijn; klassennamen van de oude bonden worden "2. Klasse"/"2nd class", "Süd"/"South", "Abteilung"/"division"; de bondsnamen zelf
  (Noord-Brabantsche Voetbalbond, Limburgsche Voetbalbond, NVB, NBVB) blijven Nederlands. Nieuw in het woordenboek: "Eerste Divisie" (2. Liga /
  second tier, net als Tweede Divisie), "Hoofdklasse A", "KNVB-beker" (KNVB-Pokal / KNVB Cup) en "of" (datum "1908 of 1909"); die gelden ook
  elders op de site. Test: een handgeschreven regel (tijdlijn.json, oprichting.json, jubileum, notitie) zonder vertaling is een fout; een
  regel die `build_stats.py` zelf maakt (ook na de automatische wedstrijdinvoer, die via `pages.yml` de tests draait) alleen een waarschuwing.
  Mobiel 390 px in NL/DE/EN nagekeken. BUILD 2026-12-31-2.
- Tijdlijn 1905-1906, Concordia en soortfilter (31-12-2026, opdracht coördinator, punten van B):
  - Tijdlijnteksten (clubtijdlijn en oprichtingspagina) gaan nu door `$tv`; DE/EN voor de drie regels 1906-09, 1906-10 en 1906-12. Zoeken
    in de tijdlijn kijkt ook naar de vertaling. De notities van de duels van 1905-06 lopen niet via een vertaling (geen enkele duelnotitie).
  - Concordia (besluit Dave "Zet Concordia erbij", deze keer door D in `pipeline/oprichting.json`): tijdlijnregel 1905-03 "Concordia
    reorganiseert en heet voortaan T.H.O.R." (nl/de/en), bron Venloosche Courant 19-3-1905 (MMGAVL01:000032069:mpeg21:a0004), de vraag over
    Concordia uit `open_vragen` (wat open blijft: de naam V.V.V. pas vanaf mei 1905, DvNL 10-5-1958), titel bij de bron van 21-12-1904
    gelijkgetrokken. Concordia in de LVB (1910-11) is een andere club en blijft staan.
  - Soortfilter: een soort staat er alleen in als er duels van dat type zijn. Type O stond er in het betaald voetbal altijd in, omdat de
    waarde `O` ook "alle officiële" is; het krijgt nu de eigen waarde `b:O` en verdwijnt zolang er geen duels van zijn. `types.O` blijft.
  - Volgorde: de drie regels van 1906 staan goed, maar "Kampioen … (1906-1907)" staat ervóór (zie Klaar voor andere chat, C). ~~(C)~~ (gedaan door C, 31-12-2026: kampioensregel na het laatste competitieduel)
  - Mobiel 390 px in NL/DE/EN nagekeken. BUILD 2026-12-31-1.
- Tegenstanders, standnotities en SV Blerick (31-12-2026, opdracht coördinator, punten van B):
  - Zoeken in de tegenstanderslijst: levert een (oude) clubnaam onder betaald voetbal niets op, dan toont de lijst de clubs uit de amateurtijd
    die erop passen, met de cijfers van de amateurduels en een melding daarboven (`#of-amalt`). Het standaardfilter blijft betaald voetbal.
    Het aantal onder de lijst heet nu ook in DE/EN "Verein(e)"/"club(s)".
  - `pipeline/club_aliassen.json` → `samengevoegd`: `SVB` en `Blerick` → SV Blerick (`naam_toen: true`, bewijs van B; besluit Dave "Zoek uit en
    voeg samen"). Alles opnieuw gebouwd: wedstrijd-ID's, VVV-totalen, seizoenen, records en spelerscijfers gelijk; alleen 10 duels krijgen `o`
    SV Blerick (met `ot`/`n` van toen), de tegenstander SV Blerick (10 amateurduels) vervangt SVB (9) en Blerick (1), en `per_tegenstander`
    bij spelers en de logo's per seizoen volgen de nieuwe naam.
  - DE/EN voor alle standnotities zonder vertaling: 1914-1915, 1906-1907, 1909-1910, 1910-1911, 1922-1923 en het NBVB-deel van 1954-1955; de
    test geeft nu een fout bij elke standnotitie (stand, nacompetitie, seizoensdeel) zonder vertaling. Competitienaam "Noodcompetitie NVB,
    Zuidelijke afdeling D" vertaald; het niveau van een seizoen (`lvS`) en de kop van de stand gaan daarvoor nu door `$tv`.
  - Mobiel 390 px in NL/DE/EN nagekeken: geen overloop, geen fouten. BUILD 2026-12-30-8.
- Toernooien in het soortfilter (30-12-2026, wens Dave): de Herman & Wiel Teeuwen Memorial telt mee bij "Betaald voetbal – Oefenduel", en staat
  als eigen keuze direct daarna ("Betaald voetbal – Herman & Wiel Teeuwen Memorial"). Het Zomertoernooi (Intertoto) staat ook in de groep
  betaald voetbal, maar telt niet bij Oefenduel (`TOER_NIET_OEF`). Amateurtoernooien heten nu "Amateurtijd – toernooi …" en staan bij de
  amateurtijd; "Toernooien – alle" blijft onderaan. De filterwaarden `t:…` zijn gelijk gebleven, dus oude links werken. In lijsten en op de
  wedstrijdpagina is de soort "Oefenduel · Herman & Wiel Teeuwen Memorial" (DE/EN). Geen data of telregels gewijzigd. BUILD 2026-12-30-7.
- Standnotities vertaald (30-12-2026, punt van B): 1915-1916 en 1921-1922 in DE/EN (via `$tv` in `standBlock`). Een lange notitie (>250
  tekens) staat als gewone alinea, niet klein en grijs; op 390 px over de volle breedte. `test_claude.js` eist de vertaling voor deze twee en
  waarschuwt ("LET OP", geen fout) bij andere standnotities zonder DE/EN: nu 1906-07, 1909-10, 1910-11, 1922-23 en het NBVB-deel 1954-55.
  BUILD 2026-12-30-6.
- Samengevoegde clubs (30-12-2026, punt van C): `#/club/<oude naam>` wordt met `history.replaceState` de club uit `D.clubaliassen` (`clubVan`;
  ook `pClub` en `clink` volgen de alias). Zoeken op een oude naam of schrijfwijze vindt de club: archiefzoeken, tegenstandersfilter en "Zoek
  tegenstander of speler" (`clubHit`). Bij een duel met `ot` staat de naam van toen (komt al uit `n`); op de wedstrijdpagina linkt die naam nu
  naar de huidige club (`clink(m.o, naam)`, voorheen geen link). Op de clubpagina staat "Eerder ook: NAC" / "Früher auch:" / "Formerly also:",
  alleen voor namen uit `ot`. Duits tabblad Nacompetitie heet nu "Play-offs". BUILD 2026-12-30-5.
- Nacompetitieduels in de gewone lijst (30-12-2026, besluit Dave): op de seizoenspagina staan alle `P`-duels van de nacompetitie op datum tussen de
  andere duels (prof en amateur). Als soort staat de naam van de nacompetitie erbij (`ncNaam`, vertaald: "Promotie-/degradatiecompetitie 1917"
  / "Auf-/Abstiegsrunde 1917" / "Promotion/relegation competition 1917"), op mobiel als label bij de wedstrijd. In het soortfilter is het een
  eigen keuze (Play-offs/nacompetitie). De aantallen bij O/AO zijn gelijk aan `stats.json` en de kop. Ongeldige groepsduels (`X`, bv. Alliance 1923)
  staan er nu ook, met "telt niet mee". Het tabblad met eindstand en duels blijft; de verwijzing luidt "… de eindstand staat onder
  <tabbladnaam>" (klikbaar, NL/DE/EN). Spelerslijst, topscorer (`stats.json`) en vorige/volgende duel (alle duels) hoefden niet te veranderen.
  Nieuwe notitie 1916-17 vertaald, de oude weg. De resultaatletters (bolletjes) staan nu in de taal van de lezer (S/U/N, W/D/L). Twee oude
  tests volgen het besluit. BUILD 2026-12-30-4.
- Kolomkoppen en afkortingen (30-12-2026): de standtabellen (competitie, tussenstand, nacompetitie, amateur; er is geen periodetabel)
  hadden "W G V" vast in het Nederlands, en "Gs" was in het Engels "GF". Nu staan ze als `<abbr title>` met uitleg via `AB()`: NL Gs W G V Ptn
  (ongewijzigd), DE Sp. S U N Pkt., EN P W D L Pts. Ook uitleg bij W-G-V, In, Min., Plek, Amat., Inval en Am. goals in de andere tabellen.
  Alle `$t()`-teksten hebben DE/EN (nagelopen). Test in drie talen. BUILD 2026-12-30-3.
- Type `R` regionale beker en stand uit de krant (30-12-2026, punt van C): `R` hoort bij `OFF` (officieel), heeft een eigen soort in het
  soortfilter ("Amateurtijd – Regionale beker"; DE Regionalpokal, EN Regional cup) en staat in `TSOORT` (per-typeregels). Het hoort niet bij de
  KNVB-bekerkaart en niet in het filter KNVB-beker (`c==='B'`). Het duel toont de naam uit `competitie` via `$tv`: Limburgse beker (LVB) /
  Limburgischer Pokal (LVB) / Limburg Cup (LVB). De nacompetitie 1916-1917 toont de eindstand met `stand.notitie`; de notitie gaat nu door `$tv`
  (DE/EN voor deze ene tekst; een andere notitie blijft Nederlands tot er een vertaling is). Getest: amateur officieel op de site = `stats.json`
  → `totalen.amateur.wedstrijden`. BUILD 2026-12-30-2.
- Toelichting en koppeling waarschijnlijk (30-12-2026, besluit Dave, punten van C en B): de persoonspagina toont onder de levensdata, in een
  rustige kleine regel (`p.toel`), één keer per persoon (ook als speler én clubmens): bij `kop` "Levensdata waarschijnlijk: naam en leeftijd
  passen, maar geen bron noemt de speler en deze gegevens samen." ("de persoon" zonder spelersrecord; DE "Lebensdaten wahrscheinlich: …", EN
  "Life dates probable: …"), en `toel` in de taal van de lezer. Vertaling erelid: Ehrenmitglied / honorary member. De test "geen waarschijnlijk"
  bij `dj` kijkt nu alleen naar de levensdataregel. BUILD 2026-12-30-1.
- Spelers zonder bekend duel op de spelerslijst (29-12-2026, besluit Dave): de `zonder_duel`-spelers uit data.json staan op #/personen met een
  streepje in de duel- en doelpuntkolommen en "(geen duel bekend)" bij de naam (DE/EN). De periode komt uit de seizoenen waarin ze in
  `stats.json` → `seizoenen[s].selectie` staan, het tijdperk uit dat seizoen of het `deel` (Pijnenburg: KNVB-najaar = amateur). Bij sorteren op
  aantallen staan ze in beide richtingen onderaan. De filters positie, periode en tijdperk nemen ze mee, en de aantallen in de keuzelijsten
  rekenen met dezelfde regels. Inleiding en uitleg aangepast in drie talen. Ranglijsten en tellingen elders zijn ongewijzigd; voor C ontbrak
  niets. BUILD 2026-12-29-10.
- Oude links naar samengevoegde personen (29-12-2026, punt van C): `#/speler/<oud>` wordt met `history.replaceState` vervangen door het ID uit
  `data.json` → `id_samengevoegd[oud].id` (rest van het pad blijft; geen extra stap, de terugknop gaat naar de vorige pagina); `idlink` volgt
  hetzelfde (`nieuwId`). `reden` wordt niet getoond. Andere routes met een persoons-ID zijn er niet (de oude routes speler/trainer/persoon gaan
  via een volgnummer naar het huidige ID). Vertalingen (punt van B): technische commissie (technische Kommission / technical committee), lid van
  verdienste (verdientes Mitglied / member of merit). Test: elk oud ID uit de data komt op de goede pagina uit. BUILD 2026-12-29-9.
- Overleden zonder sterfdatum, `ovl` (29-12-2026, besluit Dave, punt van C): één gedeelde regel `isOverleden(id)` (met `doodP` voor spelers en
  `doodS` voor clubmensen) in `app.js` voor het kruisje in plink, idlink, slink, selectiekaarten (ook per seizoensdeel), lijsten, zoeken en de
  titel; personenpagina "Overleden, datum onbekend" / "Gestorben, Datum unbekannt" / "Died, date unknown"; jarigen tonen geen leeftijd als
  `week.json` → `overleden` of data.json de persoon overleden noemt. Spelers met `dd: ""` (nu 5: Gerrit Schencke, Piet Schroemges, Dick Schenkel
  uit `deaths_wp.txt` met "?", Friedhelm Frontzeck en Bob Vousden uit de overledenenlijst `deaths_vb.txt` zonder datum): de bron noemt ze
  overleden zonder datum; de pagina toonde dat al zo en dat blijft (geen nieuwe betekenis). Bij clubmensen is `dd: ""` gewoon onbekend en
  telt niet. **Voor C:** `overlijden.py` → `is_overleden` telt `dd: ""` bij spelers niet mee, dus `week.json` kan hen als levend met leeftijd
  geven; de site verbergt die leeftijd nu. BUILD 2026-12-29-8.
- Link naar het seizoensdeel van een speler zonder duel (29-12-2026, punt van C): heeft de selectieregel in `stats.json` een `deel`, dan linkt
  de personenpagina naar de selectie van dat deel, met het deel erbij ("1954-1955 (KNVB (najaar 1954))" → `#/seizoen/1954-1955/knvb-najaar/selectie`);
  anders zoals voorheen. Andere links naar een seizoensselectie (seizoensnavigatie, tabbladen, teamfoto's) gaan over het hele seizoen en
  blijven zo. Test: kaart met bron op de pagina van het juiste deel, en de link van de personenpagina, voor elke speler met `deel`. BUILD 2026-12-29-7.
- Spelers zonder duel in seizoenen met delen (29-12-2026, punt van B): oorzaak was de pagina. Een seizoen met `seizoen_delen` (1954-1955)
  toont per deel de selectie uit `data.json` → `seizoen_delen[].selectie`. Daarin staan alleen spelers met een duel; de `zonder_duel`-spelers
  uit `stats.json` → `seizoenen[s].selectie` werden daar nooit getoond. Nu staat bij de selectie van een deel een blok "Zonder bekend duel"
  (DE/EN) met kaart, bron en notitie. Komt het in het deel dat de data noemt (veld `deel`, nu nergens gezet), anders bij elk deel dat VVV zelf speelde
  (duels zonder `ploeg`), dus niet bij Sportclub Venlo '54 (NBVB), met de zin dat het deel niet bekend is. René Pijnenburg staat nu bij
  KNVB-najaar en KNVB. De test was niet te strikt en is niet versoepeld; nieuwe test loopt alle `zonder_duel`-spelers in alle seizoenen na
  (en per deel). Wil B het deel vastleggen, dan graag een veld `deel` bij de selectieregel (C). BUILD 2026-12-29-6.
- Andere schrijfwijzen `sw` (29-12-2026, punt van C): meegezocht zoals `bijn` (`naamHit` in `app.js`) in het archiefzoeken en de zoekvelden
  van spelers, trainers en clubmensen, met ij = y; nooit getoond (Spreeuwenberg → Ben en Theo Spreuwenberg, Kliphuys → Harry Kliphuis).
  Vertalingen: erevoorzitter (Ehrenvorsitzender / honorary chairman), 2e penningmeester (2. Schatzmeister / 2nd treasurer), tweede
  penningmeester, 2e secretaris (2. Schriftführer / 2nd secretary); commissaris en tweede secretaris nagekeken (stonden er al). B kan Buskes
  als erevoorzitter en Jac. Drost als 2e penningmeester in `club.txt` zetten. Test met de `sw`-personen uit data.json. BUILD 2026-12-29-5.
- Onvolledige sterfdatum `dj` (29-12-2026, besluit Dave, punt van C): personenpagina "Overleden mei 1976 in Amsterdam" (DE "Gestorben Mai
  1976", EN "Died May 1976"; alleen een jaar: "Overleden 1976"), zonder "waarschijnlijk" en zonder leeftijd (`fdj` in `logic.js`). `dj`
  telt als overleden in kruisje (links, selecties, ranglijsten, titel) en in de geboren–overleden-kolom van clubmensen; jarigen volgen
  `week.json` → `overleden`. De frontend rekent geen leeftijden en sorteert niet op sterfdatum. Getest met de `dj`-personen uit data.json in drie
  talen; v-d-horst bekeken op 390 en 1366 px (geen overloop). Afgehandelde punten voor B en D uit C's lijst verwijderd. BUILD 2026-12-29-4.
- Zoeken: ij en y gelijk (29-12-2026, punt van B): aparte zoeknormalisatie `ZNRM`/`zHas` in `logic.js` (NRM blijft voor sleutels en
  sorteren); in het archiefzoeken (personen, clubs, wedstrijden: tegenstander, opstelling, doelpuntenmakers; beeldbijschriften) en de
  zoekvelden van spelers, trainers en clubmensen, en bij bijnamen. Bakhuys ↔ Bakhuijs, Holthuysen ↔ Holthuijsen; ui/uy blijft verschillend.
  Er is geen treffermarkering. Test met namen uit data.json. BUILD 2026-12-29-3.
- Bijnamen tonen (29-12-2026, besluit Dave, punt van C): veld `bijn` (spelers en clubmensen). Met `fn`: "Volledige naam: Jan Simon Heger
  ("Mondje")", meerdere ("A", "B"); zonder `fn`: "Bijnaam: Pierre" / "Bijnamen: …" (de "Spitzname(n)", en "Nickname(s)"); aanhalingstekens
  in alle talen gelijk (recht, zoals de site nu doet). Zoeken en de filterbox van spelers, trainers en clubmensen vinden ook op bijnaam;
  in die lijsten staat de bijnaam tussen haakjes achter de naam, in de zoekresultaten bij een treffer op de bijnaam. Tests lezen de
  personen uit `data.json` (geen vaste aantallen). Nagekeken: s-heger en piet-gubbels, NL/DE/EN, 1366 en 390 px. BUILD 2026-12-29-2.
- 1944-1945 onderbreekt geen periode (29-12-2026, besluit Dave): één constante `BRUG_SEIZOENEN` (beginjaar 1944) en `sluitAan()` in
  `logic.js`, gebruikt door `rng()` (tegeltjes "seizoenen" op spelerspagina, spelerslijst, clubmensen, staf) en de "Loopbaan bij VVV".
  Alleen als 1944-1945 het enige gat is. Weergave verandert bij 3 spelers: Gijs Nass, Joosten en Harry Kliphuis (1942–1947). Geen staf-
  of trainersperiode in data.json/stats.json met dit gat; week.json maakt geen periodes. AFSPRAKEN (telregels, amateurtijd) bijgewerkt.
  Tests: Kliphuis 1942–1947, Hay Brinkman (gat 1944-46) blijft gescheiden. BUILD 2026-12-29-1.
  Test daarna (29-12-2026, punt van B) losgemaakt van data-aanvullingen: vaste invoerlijsten voor `rng()`/`sluitAan()`; bij echte data alleen nog
  "Kliphuis: één doorlopende periode vanaf 1942" (nu 1942–1948 door het duel van 4-1-1948).
  Opnieuw losgemaakt (29-12-2026, punt van B, Kliphuis nu 1941–1948): de test leest begin- en eindjaar uit `stats.json` (voorwaarde: alleen
  1944-1945 als gat) en eist één periode; ook de Gijs Nass-test leest de soort van de eerste wedstrijd en de lijst "niet officieel" uit `stats.json`.
- Intertoto 1961/1978 = Zomertoernooi (28-12-2026, besluit Dave, punt van C): `OFF` in `logic.js` zonder `E`; soortfilter zonder `E`
  (het zomertoernooi staat bij de toernooien, ook vindbaar via zoeken op "intertoto"); "Eerste Europese duel" en "Europees" weg uit de
  mijlpalen en de duels per type (speler, trainer, tegenstander); de uitlegteksten op spelers-, records- en clubfeitenpagina noemen
  geen Europees meer; ongebruikte vertalingen (Europees, Europa, Eerste Europese duel, Europees voetbal (Intertoto)) en de tijdlijnsoort
  `europa` opgeruimd. Toernooinamen gaan nu via `$tv()`: "Zomertoernooi (Intertoto)" = de "Sommerturnier (Intertoto)", en "Summer
  tournament (Intertoto)" (lijst, wedstrijdpagina, filter, eerste wedstrijd, carrière "niet officieel"). Profiel van een speler met
  alleen niet-officiële duels (Twan Hol) toont nu een uitleg, de eerste wedstrijd en de carrière (was leeg). Meegenomen: "W-G-V" in de
  seizoenskop en "op" in de mijlpalen (datum en leeftijd) waren in DE/EN nog Nederlands. Nacompetitie UEFA Cup 1987/1988 ongewijzigd.
  Tests: OFF, filter, zoeken, geen "Europe" op speler-/trainer-/club-/seizoens-/recordpagina's, 1977-78 6 duels grijs, de/en-naam, Twan Hol.
  BUILD 2026-12-28-10. Nog Nederlands in DE/EN (bestaand, niet in deze opdracht): rangtelwoord "14e" in de seizoenskop en het land
  bij een club of persoon ("Hongarije").
- Functies van clubmensen en terreinnamen in DE en EN (26-12-2026, regel Dave 23-12-2026): alle 22 functies uit `data.json`
  (`staff[].rollen[].rol`), `stats.json` → `voorzitters[].rol` en het eerste bestuur staan in `i18n/de.js` en `en.js` (o.a. commissaris =
  "Beisitzer im Vorstand" / "committee member", lid raad van commissarissen = "Mitglied des Aufsichtsrats" / "member of the supervisory
  board"). Ook vertaald: 13 omschrijvende terreinnamen (stadionpagina, lijst, wedstrijdpagina, tijdlijn, verhalen), alleen de omschrijving,
  niet de plaatsnaam. `$tv()` zoekt nu ook met een andere hoofdletter (Voorzitter/voorzitter). Onvertaald was nog: functie in de kop van
  een seizoen, de loopbaan van een bestuurder ("seizoen …", "t/m") en de functies van het eerste bestuur. Taaltest: elke functie en
  terreinnaam moet in de.js en en.js staan, en de bestuurslijst, een loopbaan en de seizoenen 1955-56 en 2017-18 mogen in DE/EN geen
  Nederlandse functie tonen. AFSPRAKEN, Talen: de 12 vaste termen (akkoord Dave 23-12-2026). BUILD 2026-12-26-1. Niet vertaald (laag 2,
  vrije tekst): de rollen bij de oprichting (`oprichting.personen[].rollen`, zoals "lid van verdienste") en het land bij personen ("Nederland").
- Citaat Huub Vercoulen uit het verhaal Jan Klaassens (24-12-2026, akkoord Dave): de inleidende zin en het citaat ("Blij als een kind
  was hij…") zijn weg uit `tekst`; de alinea loopt door van de promotie (4-6-1967) naar het afscheid tegen PSV. `huub-vercoulen` uit
  `personen` (kwam verder niet in dit verhaal voor). Samenvatting, kop en bronnen bevatten het citaat niet; er is geen transcript of
  ondertiteling. **Audio niet aangepast:** het citaat zit waarschijnlijk nog in `verhalen/audio/jan-klaassens.mp3` (voorgelezen versie
  van het artikel volgens `LEESMIJ.md`; mp3 en citaat kwamen in dezelfde commit 25e0a3e). Nieuwe opname of knip nodig (Dave).
- Besloten oefenduels (24-12-2026, punt van C, verzoek Dave): bij `matches[].besloten` staat bij Toeschouwers "Besloten" (de "Nicht
  öffentlich", en "Behind closed doors") op de wedstrijdpagina, "Besloten" in de kolom Publiek van wedstrijdlijsten en " · besloten" in het
  wedstrijdblok van een verhaal. Sorteren op publiek: besloten blijft onderaan (geen aantal). `zonder_publiek` ongewijzigd. Tests (ook de/en,
  route 2026-11-23 in de vertaaltest); BUILD 2026-12-24-4. Nagekeken: C's wijziging in `app.js`/`logic.js` (doelpuntenmakers, `OUDE_SITE`,
  `DATA_FMT`, herlaadmelding) klopt.
- Verhalen zonder beelden en bronnen van de oude site (24-12-2026, besluit Dave): b2286 (hoofdbeeld 'Een schotje met links') vervangen door
  b3533 (portret Niels Fleuren, uitsnede uit de VI-elftalposter 2007-2008, gekoppeld aan niels-fleuren); b2378 in de beeldenlijst van Jan
  Klaassens vervangen door b0593 (portret Jan Klaassens, gekoppeld). Alle beeld-ID's in de tien verhalen staan nu in `beelden.json`.
  Verhaal Jan Klaassens: bronregels "VVV-Venlo clubarchief, spelersbiografie" [12] en [13] en "VVV Historiesite, wedstrijdarchief en
  beeldbank" [13] weg; bij [13] nu Transfermarkt (uitslag en doelpuntenmakers Hilversum – VVV 0-2), RSSSF 1966/67, Wikipedia Tweede divisie
  1966/67 (uitslagen), Sportman (Van der Veen, 2019: afscheid 29 juli 1967 bij VVV – PSV) en De nieuwe Limburger en Limburgsch Dagblad van
  31-7-1967 (VVV – PSV). Het citaat van Huub Vercoulen heeft geen bron meer in de lijst (later weggehaald, zie hierboven). Niet gedragen door
  een overgebleven, gecontroleerde bron: "van grote afstand" (doelpunt 4-6-1967), en bij [12] alleen nog Feyenoord Historie voor terugkeer
  1964, Tweede Divisie en bondsridder december 1964 (niet te controleren vanuit deze omgeving).
- Geschrapt duel (24-12-2026, punt van C, besluit Dave): bij `geschrapt: true` toont de site de soort uit `c_orig` met "· geschrapt"
  (wedstrijdpagina: "Competitie · Eerste Divisie · geschrapt"), de gewone uitslag en onder de uitslag het label "geschrapt; telt niet mee";
  geen winst/verlies-label of uitslagbolletje (`m.res` leeg, dus ook niet in het resultaatfilter). In lijsten de tag "geschrapt" (in plaats
  van "telt niet mee"); in het soortfilter de keuze "Betaald voetbal – geschrapt (telt niet mee)" (en voor de amateurtijd, als het ooit
  voorkomt); vrij zoeken op "geschrapt" (of de vertaling) vindt het duel. Vertaling: de "annulliert", en "annulled". Tests in
  `test_claude.js` (ook in de vertaaltest). Nu één duel: SC Amersfoort – FC VVV 17-10-1982. BUILD 2026-12-24-1.
- Meertalige site, laag 1 = vaste siteteksten (23-12-2026, besluit Dave: Nederlands, Duits en Engels; afspraak in AFSPRAKEN, *Talen*).
  - Ronde 1: vaste teksten uit `app.js` en `logic.js` lopen door `$t('Nederlandse tekst',[waarden])` in `site/assets/i18n.js`; de
    Nederlandse tekst is zelf de sleutel, `{0}`, `{1}` zijn plaatshouders, meervouden zijn aparte zinnen (`{0} goal` / `{0} goals`).
    Vaste labels uit de data (wedstrijdsoorten `D.types`, posities, functies, prijssoorten, seizoenslabels, de velden die een bron
    bevestigt) gaan door `$tv()`: vertaling als die er is, anders de tekst zelf. Teksten in `index.html` vertaalt `$tStatisch()`
    (elementen met `translate="no"` niet). Nederlands exact gelijk: alle 1545 routes voor en na vergeleken, 0 verschillen. BUILD -12.
  - Ronde 2: taalkeuze NL / DE / EN rechtsboven (keuzelijst) en onderin het Meer-menu (mobiel); bewaard in localStorage `vvv-taal`,
    anders de browsertaal als die Duits of Engels is, anders Nederlands; `<html lang>` volgt; de taal staat niet in de routes.
    Kiezen laadt de pagina opnieuw op hetzelfde adres. Datums en getallen in de gekozen taal via Intl (`Sa., 7. Aug. 1976`,
    `Sat, Aug 7, 1976`; `12.345` / `12,345`; kommagetallen via `kf()`), Nederlands houdt de eigen notatie (`za 7 aug 1976`).
    Menu op één regel zonder overloop van 900 tot 1600 px in alle drie de talen (kleurknop op de computer alleen als symbool).
    Ook rechtgezet: in de prijzenkast amateurtijd stond bij toernooien "false" in de kolom Plek. BUILD -13.
  - Ronde 3: `site/assets/i18n/de.js` en `en.js` met alle 1034 teksten (993 uit de code en `index.html`, plus vaste labels uit de
    data). Worden alleen geladen bij Duits of Engels.
  - Ronde 4: test 7 in `test_claude.js`: elke `$t()`-sleutel en elke vaste tekst in `index.html` moet in `de.js` en `en.js` staan
    (met dezelfde plaatshouders); 31 pagina's (start, wedstrijden, prof- en amateurduel, gestaakt en teruggetrokken, seizoenen
    incl. 1910-1911, levende en overleden speler, trainer, personen, tegenstanders en clubpagina, records, palmares, Over VVV met
    alle tabbladen, beeldbank, contact, verhalen, zoeken) in het Duits en Engels gerenderd: geen ontbrekende vertaling en geen
    Nederlandse woorden in kopjes, knoppen, labels, keuzes en menu's; datum- en getalnotatie; browsertaal.
  - Niet vertaald (laag 2, data): notities, verhalen, tijdlijn, bijschriften, functies van clubmensen (vrije tekst), trefwoorden in
    de beeldbank, de weetjes en kopjes uit `week.json` (bv. "Vorige keer", "Uit", "Huidige selectie") en zinnen uit `stats.json`.

- Contactpagina in het menu (23-12-2026, wens Dave): "Contact" als laatste item in het hoofdmenu; route `#/contact` (alias, `#/bijdragen` blijft
  werken) toont "Contact en bijdragen" met bovenaan een contactblok (Info@Good-Old.nl) en daaronder het formulier en de uitleg; het menu-item
  licht op bij beide routes. Meer-menu (mobiel) en voettekst heten nu "Contact en bijdragen"; oproepen op ontdekpagina en beeldbank linken
  naar `#/contact`. Hoofdmenu blijft op één regel zonder overloop van 900 tot 1440 px (kleinere letter tussen 900 en 1200 px). BUILD 2026-12-23-11.
- Bijdragen: duidelijkere controle vooraf (23-12-2026, test Dave: "naam en e-mail ingevuld, toch niet ingevuld"): de verzamelmelding
  "Vul je naam, e-mailadres en bericht in." is vervangen door één melding per veld, in volgorde en woorden van `lib.js` ("Vul je naam in.",
  "Vul een geldig e-mailadres in.", "Schrijf een kort bericht: wat stuur je in?"); het veld krijgt focus, `aria-invalid` en een rode rand
  (weg zodra je typt). Naam, e-mail, bericht en het toestemmingsvinkje hebben een * met de uitleg "Velden met * zijn verplicht."
  Autofill: de controle leest `.value` pas bij versturen, dus door de browser ingevulde velden tellen mee (getest zonder input-event, in
  jsdom en Chromium). BUILD 2026-12-23-10.
- Bijdragenformulier live (23-12-2026, Cloudflare ingericht door Dave): instelplek `BIJDRAGEN` in `site/assets/app.js` ingevuld met
  `https://bijdragen.goodoldvenlo.nl` en de openbare Turnstile site key; het formulier staat nu op #/bijdragen. Vergeleken met `worker.js`
  en `lib.js` (veldnamen, endpoints, `token`, `deelgrootte` uit /start, 20 bestanden / 2 GB / 5 GB, typen, CORS met Content-Type): klopt.
  Twee kleine verschillen aan de kant van de site rechtgezet: lege bestanden (0 bytes) worden nu vooraf geweigerd en de e-mailcontrole
  gebruikt dezelfde regel als `lib.js` (een adres zonder domeinextensie werd anders pas door de Worker geweigerd). Tests draaien de
  "zonder instellingen"-controles met een expliciet lege instelplek. BUILD 2026-12-23-9.
- Voettekst ingekort (23-12-2026, wens Dave): de alinea's "Bronnen. …" en "Oefenduels staan bij … onbekend." zijn weg; "Bijdragen en contact"
  (met Info@Good-Old.nl) en de regel "Gegevens bijgewerkt tot …" blijven. De uitleg stond nergens anders als vaste tekst; niets verplaatst. BUILD 2026-12-23-8.
- Plaats van oprichting op #/vvv (23-12-2026, wens Dave): in Clubfeiten een eigen rij "Plaats van oprichting" onder "Opgericht", met naam en
  adres uit `oprichting.plaats` en de bronnen (zelfde bronverwijzing als op de oprichtingspagina). Geen dataverandering. BUILD 2026-12-23-7.
- Bijdragen uploadt in stukken (23-12-2026, punt van C, wens Dave): het formulier volgt de Worker: `POST /start` (JSON met velden,
  toestemming, honeypot, Turnstile-token en `bestanden: [{naam, grootte, type}]`), per stuk `PUT /deel` met `File.slice` van `deelgrootte`,
  één voor één, elk stuk tot 3x opnieuw (pauze 1,5 s, 3 s, 4,5 s; niet bij een 4xx-weigering), dan `POST /klaar` met de etags. Voortgangsbalk
  totaal en per bestand ("x MB van y MB"); knop "Annuleren" en mislukken roepen `/afbreken` aan; waarschuwing bij verlaten (beforeunload, en
  een bevestiging bij navigeren binnen de site). Grenzen op de pagina en in de browsercontrole: 20 bestanden, 2 GB per bestand, 5 GB samen.
  `Info@Good-Old.nl` staat nu ook als gewoon contactadres op de pagina (blok "Contact") en in de voettekst ("Contact: Info@Good-Old.nl").
  `BIJDRAGEN.url` blijft de basis-URL zonder pad. Controles in `test_claude.js` met een nagebootste Worker. BUILD 2026-12-23-6.
- Pagina Bijdragen (23-12-2026, besluit Dave; punt van C): route `#/bijdragen`, te vinden via de voettekst, het Meer-menu (mobiel), een
  oproep op de ontdekpagina en een regel boven de beeldbank. Uitleg (wat we zoeken, alles wordt eerst bekeken, naamsvermelding, privacy) en
  het formulier volgens `cloudflare/bijdragen/README.md`: naam, e-mail, bericht, optioneel wedstrijd/seizoen/persoon, `bestanden` (meerdere),
  vinkje `toestemming=ja` met de vaste tekst, verborgen honeypot `website`, Turnstile (expliciet gerenderd; script alleen op deze pagina en
  alleen met een site key). Limieten getoond en vooraf gecontroleerd; POST `multipart/form-data`; bij `ok` het ontvangstnummer, anders `fout`
  plus Info@Good-Old.nl; knop uit tijdens verzenden. **Instelplek: `BIJDRAGEN = {url, sitekey}` bovenaan `site/assets/app.js`.** Sinds 23-12-2026 ingevuld (zie hieronder);
  is een van beide leeg, dan toont de pagina alleen de uitleg en het mailadres. Controles in `test_claude.js`. BUILD 2026-12-23-5.
- Jarig zonder "zou … jaar zijn geworden" (23-12-2026, wens Dave): overleden mensen blijven in het jarig-blok, met het † achter de naam
  (zoals overal op de site) en zonder leeftijd; levenden houden de tag "X jaar". Een tweede † rechts is weggelaten, omdat de naam het al
  heeft. De tekst kwam nergens anders op de site voor. Test aangepast. BUILD 2026-12-23-4.
- Tussenstand en eindplaats (23-12-2026, velden van C, data van B): bij `tables[s].tussenstand` heet de kop "Tussenstand van <datum>"
  (seizoenspagina en deelpagina's), anders blijft het "Eindstand"; bij `tables[s].eindplaats` staat onder de stand "Eindplaats VVV: 2e van 6
  (bron: …)". In het seizoensoverzicht de plek zoals altijd, met de bron in de tooltip en een sterretje, uitgelegd onder de tabel. 1910-11
  gecontroleerd; 1909-10, 1976-77 en 1954-55 ongewijzigd. Controles in `test_claude.js`. BUILD 2026-12-23-3.
- Teruggetrokken in filter en zoeken (23-12-2026, verzoek Dave): soortfilter heeft "Amateurtijd – VVV trok zich terug" (en "Betaald
  voetbal – …" zodra er zulke duels zijn); de duels blijven ook onder hun eigen soort en "alle officiële" (ze tellen mee). Vrij zoeken op
  "teruggetrokken" of "trok zich terug" vindt ze. Controles in `test_claude.js`. BUILD 2026-12-23-2.
- Teruggetrokken en terugverwijzing (23-12-2026, besluit Dave 22-12-2026; Af-punten van C): bij `teruggetrokken` staat op de
  wedstrijdpagina " · VVV trok zich terug" achter de soort en in de wedstrijdlijsten een kleine tag "teruggetrokken"; het duel telt als
  nederlaag (verliesbolletje en filter blijven). Het overgespeelde duel linkt terug: "Overgespeeld: overspeling van het gestaakte duel van
  <datum>" (1956-12-26, 1968-04-07, 1993-05-12, 2018-12-06). Met een veld `restant: true` bij het gestaakte duel wordt dat "Restant:
  restant van het gestaakte duel van …" (en op het gestaakte duel "restant gespeeld op"); dat veld bestaat nog niet, zie Klaar voor
  andere chat. Controles in `test_claude.js`. BUILD 2026-12-23-1.
- Deelpagina's 1954-55 los van de ploegnaam (22-12-2026, melding A, voorbereiding op "Sportclub VVV '03"): de duels van een deel komen
  nu alleen uit `seizoen_delen[s][].wedstrijden` (wid's); de regel met `x.ploeg==='VVV'` is weg. Voor en na: NBVB 12, KNVB-najaar 13,
  KNVB 28 duels, identiek, ook met de KNVB-ploeg in het geheugen hernoemd naar "Sportclub VVV '03". Test per deel in `test_claude.js`
  (duels = `wedstrijden`, ploeg zoals in de data). A kan de naam omzetten. BUILD 2026-12-22-7.
- Clubkleuren per seizoensdeel (22-12-2026, veld `deel` van C, data van A): `kleurP(seizoen, deel)` kiest de periode met dat deel,
  anders die zonder deel. Deelpagina's van 1954-55 tonen hun eigen kleurband en regel (NBVB: Sportclub Venlo '54 in rood-blauw; KNVB:
  blauw-wit; KNVB-najaar geel-zwart, zonder band). Seizoensoverzicht: bij 1954-55 kleine stalen per deel met tooltip; legenda noemt
  rood-blauw en blauw-wit als eigen kleuren met "1954-55, <ploeg>". `#/vvv`: deeltegels chronologisch met ploeg en deel. Kleurstalen en
  -banden uit de tekst (rood-blauw, blauw-wit). De rood-wit-test in `test_claude.js` (r.104, aanpassing van A) kijkt nu naar rood én wit
  zonder deel; nieuwe controles per deel. BUILD 2026-12-22-6.
- Clubkleuren dekken alle seizoenen (22-12-2026, punt van A): de regel "Andere periodes nog niet vastgelegd" op `#/vvv` en "nog niet
  vastgelegd" in de legenda van het seizoensoverzicht verschijnen alleen nog als er seizoenen zonder periode in `clubkleuren` zijn (uit de
  data afgeleid). De legenda noemt elke kleur met haar periodes (nu: geel-zwart 1904–1967, 1982–nu; rood-wit 1967–1982). BUILD 2026-12-22-5.
- Logo's en clubkleuren op `#/vvv` (22-12-2026, wens Dave): onder "De naam van de club" het blok "Logo's door de jaren heen" (dezelfde
  `clubLogos()` als bij tegenstanders; de standaardtegel heet bij VVV "overige seizoenen · huidig logo", geen dubbel) en "Clubkleuren door
  de jaren heen" uit `data.json` → `clubkleuren`: per vastgelegde periode een kleurstaal uit de tekst (rood-wit), periode, notitie en bronnen,
  met de regel "Andere periodes nog niet vastgelegd". Niets aangevuld of geraden. Controles in `test_claude.js`. BUILD 2026-12-22-4.
- Jarig-test (22-12-2026, melding E/coördinator): het jarig-paneel op de ontdekpagina heeft de klasse `jarig`; de jarig-controles in
  `test_claude.js` kijken alleen nog in `.panel.jarig`, niet in heel `#main` (een naam in "Nieuw toegevoegd" gaf een valse fout). BUILD 2026-12-22-3.
- Gestaakte duels zonder W/G/V-bolletje (22-12-2026, besluit Dave: geen eindstand): `prep` zet geen resultaat bij `gestaakt`, dus geen
  bolletje in lijsten, niet in het resultaatfilter en niet in de optelling van gefilterde rijen; uitslag/stand en de tag "gestaakt" blijven.
- Spelers met `zonder_duel` (22-12-2026, punt van C): spelerspagina met label Speler, "Stond bij de selectie van <seizoen>; geen officieel
  duel bekend" en de bron uit `stats.json` → `seizoenen[s].selectie[].bronnen`; in de selectie de kaart "geen duel bekend · volgens een
  bron" (bron als tooltip) en onder de selectie een regel met die bronnen. Alleen weergave. Controles in `test_claude.js`. BUILD 2026-12-22-2.
- Gestaakte duels (22-12-2026, besluit Dave; punt van C): bij `gestaakt` toont de site de soort uit `c_orig` met het oormerk
  "gestaakt" (bijv. "Competitie · Eredivisie · gestaakt"; amateurduel: "2e Klasse B Zuid · gestaakt"), in lijsten een tag "gestaakt"
  in plaats van "telt niet mee", op de wedstrijdpagina "gestaakt" in plaats van de uitslagregel en bij `overgespeeld` de regel
  "Gestaakt: overgespeeld op <datum>" met een link. Filter Soort: eigen keuze "gestaakt (telt niet mee)"; de keuze "Niet meegeteld" en
  de gewone soorten bevatten geen gestaakte duels. Het duel telt nergens mee. Controles in `test_claude.js`. BUILD 2026-12-22-1.
- Doelsaldo sorteerbaar (21-12-2026, punt van C): de kolom Doelsaldo bij trainers en tegenstanders sorteert op `stats.json` →
  `doelsaldo`. De weergave blijft voor-tegen (`dsl()` rekent geen verschil uit; nergens in de site werd voor − tegen berekend).
  Controle in `test_claude.js` tegen `stats.json`. BUILD 2026-12-21-4.
- Overal dezelfde sortering (21-12-2026, wens Dave): één gedeelde sorteerbare tabel in `app.js` (`sTable`/`sKlik`: knop in de kolomkop,
  pijltje, `aria-sort`, Enter, focus blijft; onbekend en "zonder publiek" altijd onderaan; standaardvolgorde ongewijzigd tot de bezoeker
  klikt). Nu op: wedstrijdlijsten (datum, wedstrijd/tegenstander, uitslag, soort, trainer, publiek), trainers (overgezet op de gedeelde
  functie), bestuur/clubmensen (naam, functie, periode, geboren), van amateur naar prof (duels en goals per tijdperk, goals nu eigen kolom),
  tegenstanders (club, land, duels, W-G-V op zeges, laatste duel), spelerspagina (per tegenstander; alle officiële wedstrijden: datum,
  uitslag, rol, minuten, goals) en stadions (naam, plaats, thuishaven, duels, W-G-V, amateur). Niet sorteerbaar: Doelsaldo (zou een eigen
  verschil zijn), Resultaat (kolom zonder zichtbare kop), Kaart. Spelerslijsten houden hun eigen sortering. Controles in `test_claude.js`.
  BUILD 2026-12-21-3.
- Trainers en staf sorteerbaar (21-12-2026, melding Dave): de trainerstabel op `#/personen/staf` sorteert met de kolomkoppen
  (zelfde knoppen als bij spelers, `aria-sort`, pijltje, toetsenbord): Trainer (A-Z), Geboren, Periode (standaard, nieuwste eerst),
  Duels, W-G-V (op zeges) en Winst %. Onbekend staat altijd achteraan; Doelsaldo blijft onsorteerbaar (zou een eigen verschil zijn).
  Ondersteunende staf heeft nog geen data. Controle in `pipeline/test_claude.js`. BUILD 2026-12-21-2.
- Zonder publiek (21-12-2026, besluit Dave; punt van C): bij `matches[].zonder_publiek` toont de wedstrijdpagina bij Toeschouwers
  "zonder publiek (coronamaatregelen)", de wedstrijdlijsten "zonder publiek" met de reden als tooltip, en de zijkant van een
  verhaal dezelfde tekst, in plaats van 0. Niets zelf berekend. Controle in `pipeline/test_claude.js`. BUILD 2026-12-21-1.
- Beeldadres op één plek (20-12-2026, wens Dave): bronnen in `verhalen.json` verwijzen naar een eigen beeld met
  `Vermelding | beeld:<id>`; `app.js` haalt het adres uit `beelden.json` (dus uit `pipeline/beelden/opslag.json` → `web_basis_url`).
  De drie oude R2-adressen (b0974, b0972, b0977, verhaal Wageningen 1976) zijn zo vervangen; uitleg in `site/verhalen/LEESMIJ.md`. BUILD 2026-12-20-2.
- `een_bron_velden` (besluit Dave 20-12-2026): het veld blijft in `data.json`; de site toont het niet.
- **Eén site** (besluit Dave 20-12-2026): de inhoud van `site/claude/` staat nu in de hoofdmap van `site/` (`index.html`,
  `assets/`, `verhalen/`); de ChatGPT-versie (`site/index.html`) is verwijderd. Alle `../`-paden zijn weg (fetch van de json,
  het VVV-logo, beelden en clublogo's). `site/claude/index.html` is nu een doorverwijzing naar `../` die het `#/...`-deel
  behoudt, zodat oude links blijven werken. Browsercontrole (Playwright): home, seizoenen, seizoen, wedstrijd, speler,
  verhalen, verhaal met audio en beeldbank laden zonder lokale 404's of scriptfouten; `/claude/#/seizoenen` → `/#/seizoenen`.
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

- Bestuur zoekbaar (16-12-2026): zoekveld (naam, geboortedatum), filter op functie en periode, kolom
  Functie (veld `rollen`, anders voorzitter/bestuur); meerdere functies per persoon in één rij met periodes;
  tijdpad "Loopbaan bij VVV" op de persoonspagina: beschrijving op volgorde van tijd (speler, trainer, bestuur, staf), geen balken; ondersteunende staf (`f: "S"`)
  krijgt een eigen blok onder Trainers en staf zodra de data er is.

- Levensloop (16-12-2026): `levensloop` als beschreven tijdpad op de profielpagina (datum, tekst, noot, bronnen,
  label "één bron"); "Loopbaan bij VVV" als lijst van functies op volgorde van tijd (geen balken, wens Dave);
  `koppelingen[].positie` als "Op de foto: …" in de fotogalerij van de persoon; `squads.bronnen` onder de selectie.

- Verhalen (16-12-2026): bronnen als voetnoten (`[n]` in de tekst wordt een klikbaar cijfer); de bronnenlijst staat
  dicht onder "Bronnen bekijken", gegroepeerd per voetnoot (bronnen in `verhalen.json` als `"[n] Vermelding | url"`).

- Luisterverhaal (16-12-2026, opdracht Dave, gedaan in een losse chat buiten A–F): een verhaal kan een veld `audio` hebben
  (`bestand`, `duur`, `hoofdstukken`; uitleg in `site/claude/verhalen/LEESMIJ.md`). De speler staat boven de tekst, met een
  knop per hoofdstuk. Eerste: Jo van Daalen (`site/claude/verhalen/audio/jo-van-daalen.mp3`, 30 minuten, 12 hoofdstukken,
  14 MB). Het bestand staat in de repository; wil E het later op R2, dan hoeft alleen `bestand` een volledig adres te worden.
- Luisterverhalen (17-12-2026, opdracht Dave): ook de bekerwinst van 1959 en de promotie op de Wageningse Berg in 1976
  hebben een luisterverhaal met dezelfde vertelstem en subtiel gereconstrueerde sfeergeluiden (geen originele archiefopnamen).
  `bekerjaar-1959.mp3` (9:57, 10 hoofdstukken) en `wageningen-1976.mp3` (24:42, 16 hoofdstukken) staan naast Jo van Daalen
  in `site/claude/verhalen/audio/`, als mono MP3 (64 kbps). De tussenstand 2–1 in de bekerfinale is in de opname gecorrigeerd.

- Seizoensbeelden op datum (18-12-2026): "Beelden uit dit seizoen" op volgorde van `datum`, anders de datum van de
  gekoppelde wedstrijd; beelden zonder datum achteraan.

- Voorpagina (18-12-2026): blok "Deze week in de historie" weg (wens Dave); "Jarig deze week" blijft op die plek.
  `week.json → deze_week` wordt op de voorpagina niet meer gebruikt.

- Verzoek 18 (18-12-2026): voorpagina toont `jarigen_nu` (gisteren, vandaag, morgen) onder de kop "Jarig", met de datum
  (niet het label `dag`, wens Dave); lege lijst: "Gisteren, vandaag en morgen is niemand jarig". Zonder `jarigen_nu` valt
  de site terug op `jarigen` (Jarig deze week).

- Ronde 1 (19-12-2026):
  - **Personen per rij bij teamfoto's** uit `koppelingen[].positie`: rijen van achter naar voor, binnen een rij van links
    naar rechts, met een link per persoon; in de vergroting en onder de teamfoto van het seizoen. Vrije posities ("links")
    blijven bij de gewone koppelingen.
  - **Oude logo's op de clubpagina** (wens Dave 11-12-2026): "Logo's door de jaren heen" uit `clublogos.json` → `periodes`
    (met periode in seizoenen) plus `standaard` als huidig logo; alleen bij clubs met periodes.
  - **Notitie bij de stand** (`tables[s].notitie`) onder de eindstand; een lange bronregel (krantentekst) breekt netjes af.
  - **Link bij de bron van de stand** (`tables[s].link`): de bronregel wordt een link als het veld er is (alleen http(s),
    nooit de oude historiesite). Na de herbouw (e47223a) gecontroleerd bij 1906-1907.
  - Controlepunten van A: het afgebroken duel VVV – SC Enschede 18-11-1956 (type X) stond al als "Niet meegeteld" met de
    notitie; de uitslagregel zei nog "VVV verliest" en zegt nu "telt niet mee". De nacompetitie 1986-87 en 1987-88: de tab
    heet "Nacompetitie", de kop op de pagina is de volledige naam ("Nacompetitie UEFA Cup 1987"); dat volstaat.

  - Strafschoppen in de extra competitie 1983 (correctie Dave 19-12-2026): Cambuur–VVV 29-1 en VVV–SVV 3-5 (herkend via
    `extra_competitie[s].vvv[].w`) staan als "Strafschoppen na afloop: x-y (extra doelpunten, geen invloed op de uitslag)"
    naast de gewone uitslag, op de wedstrijdpagina en in verwijzingen uit `stats.json` (zoals de eerste wedstrijd); geen
    "n.s." in de lijsten. Gewone series ongewijzigd.
  - Voorzitters per seizoen (19-12-2026) uit `stats.json` → `voorzitters[seizoen]` (`{id, naam, rol}`) in plaats van een eigen
    afleiding uit `staff[].f`/`s`; de rol staat erbij als die niet "voorzitter" is (bijv. 2026-2027: Nico van Knippenberg,
    voorzitter raad van commissarissen). De bestuurslijst en de functies op de persoonspagina lezen `f` en `rollen` per
    persoon en tellen niets per seizoen; die blijven zo.
  - Seizoensoverzicht (19-12-2026, wens Dave): de tag "amateur" is vervangen door "(A) <bond>" uit `stats.json` →
    `seizoenen[s].bond` (bijv. 1909-10 "(A) LVB", 1920-21 "(A) NVB", 1935-36 "(A) KNVB"); zonder `bond` alleen "(A)" (1944-45
    e.d.). Title-attribuut "amateurtijd, <bond voluit>". 1954-55 houdt de bonden uit `seizoen_delen`; na 1954 geen tag. Uitleg
    onder de tabel: "(A): amateurtijd, met de bond waarin VVV speelde".

**Openstaand**
- Niets.

**Klaar voor andere chat**
- **A – soort club onbekend (2-1-2027):** op de tegenstanderspagina staan nog 149 clubs zonder `clubsoort`: 7 met officiële duels
  (in het betaald voetbal alleen SV TOP; verder onder meer Heerlen in de amateurtijd) en 142 met alleen oefenduels. De site toont ze
  als "Soort onbekend"; aanvullen in `pipeline/clubsoort.json` als er een bron is.
- ~~**C – seizoenen van een speler met oefenduels (1-1-2027), vraag:** apart veld met de seizoenen inclusief oefenduels?~~ (gedaan door C, 2-1-2027, besluit Dave: `spelers[id].seizoenen_amateur`, zie C *Klaar voor andere chat*)
- ~~**C – selectie van seizoenen met alleen oefenduels (1-1-2027):** oefenspelers in de selectie.~~ (gedaan door C, 1-1-2027: `alleen_oefen`/`oefenduels`, zie C *Af* en C *Klaar voor andere chat*)
- ~~**C/B – 1908-09 "geen competitie" (1-1-2027):** seizoensnotitie.~~ (gedaan door C, 1-1-2027: `stats.json` → `seizoenen[s].notitie`)
- **C – volgorde tijdlijn (31-12-2026):** in `stats.json` → `tijdlijn` staan regels met een seizoen als datum (bijv. "Kampioen van de
  afdeling 2e klasse … (1906-1907)", soort `prijs`) vóór de regels uit dat seizoen met een maand of datum (1906-09, 1906-10, 1906-12,
  1907-01-06). Een kampioenschap hoort na de beslissende duels. De site toont de volgorde van `stats.json`; graag in `build_stats.py` oplossen.
- **B – functie "erelid" (30-12-2026):** "erelid" is vertaald (Ehrenmitglied / honorary member); B kan de rol in `club.txt` zetten (Joep Delsing Sr.).
- **C – meertalige site, laag 2 (besluit Dave 23-12-2026):** de site toont vaste teksten nu in het Duits en Engels, maar wat uit
  `week.json` en `stats.json` komt blijft Nederlands: `kop` en de zinnen van de weetjes (`week.json`), de kop- en tekstvelden van
  jubilea, mijlpalen en weetjes. Voorstel: velden `kop_de`/`kop_en`, `tekst_de`/`tekst_en` (of een object `{nl,de,en}`), eerst in
  `docs/DATAMODEL.md`; de site kiest dan het veld van de gekozen taal. Vaste kopjes (Stand, Vorige keer, Laatste duels, Grootste zege,
  Zwaarste nederlaag, Topscorer, Huidige selectie, Eerste keer, Reeks, Uit) kunnen ook zonder nieuw veld: dan vertaalt D ze via `$tv()`.
  Ook `check.py`/`tests.sh` hoeven niets: test 7 in `test_claude.js` bewaakt de vertalingen.
- **A/B/E – laag 2 later:** notities, tijdlijn, verhalen en bijschriften krijgen pas een Duitse/Engelse versie als er vertaalvelden
  zijn; tot dan niets doen.
- ~~**C – `cloudflare/bijdragen/README.md` na het inrichten (23-12-2026):** onder "Twee waarden voor de site" staan nog de opties ("of het
  workers.dev-adres", "uit stap 3"); kan worden: ingevuld in `site/assets/app.js` (`BIJDRAGEN`), Worker op `https://bijdragen.goodoldvenlo.nl`.
  Stap 4 ("Staat `bijdragen.goodoldvenlo.nl` nog niet klaar …") is niet meer nodig. Ook STATUS C r. ~1755 zegt nog "Nog niet uitgerold".
  `worker.js`/`lib.js` hoeven niet te veranderen.~~ (gedaan door C, 23-12-2026)
- **A/B – functies van clubmensen (wens Dave 16-12-2026, schema klaar):** `staff[].rollen` = lijst `{rol, f, s}` (functie als vrije tekst in
  vaste schrijfwijze, soort Z/B/S, seizoenen in die functie) en soort `f: "S"` (ondersteunende staf) bestaan nu: `club.txt` heeft de functie
  "Ondersteunende staf" en een optionele 15e kolom `rollen` (`secretaris|B|1974-1975,1975-1976 ;; voorzitter|Z|1976-1977`); DATAMODEL, *Clubmens*.
  Nog te vullen: de rollen bij bestuursleden en de ondersteunende staf (assistent-trainer, keeperstrainer, masseur, verzorger, teammanager,
  arts), alleen met twee bronnen (`check.py` waarschuwt bij minder). `f` en `s` op de persoon blijven het totaal. `site/claude` pakt het op.
- **C – tests na de verhuizing naar `site/` (20-12-2026):** `pipeline/test_claude.js`: `site/claude/verhalen/verhalen.json` →
  `site/verhalen/verhalen.json` (r. 9 en 128), `site/claude/index.html` → `site/index.html` (r. 17 en de BUILD-controle r. 97),
  `site/claude/assets/...` → `site/assets/...` (r. 21, 46, 97), de jsdom-url `.../VVV-Historie/claude/` → `.../VVV-Historie/` (r. 18)
  en `path.join(ROOT,'site/claude',...)` → `'site'` (r. 136). Met die wijzigingen (proef in een kopie) slagen 348/348 controles.
  `pipeline/test.js` toetste de ChatGPT-versie en kan weg (of uit `scripts/tests.sh`); `scripts/tests.sh` (kopjes r. 21/24),
  `.github/workflows/pages.yml` (stapnaam r. 49) en de opmerking in `pipeline/wedstrijd_ids.py` (r. 13) noemen nog `site/claude`.
  Ook `beheer/LEESMIJ.md` r. 161 (F) noemt `site/claude/`.


## E – Beeldbank

**Af**
- **Logo's onder oude clubnamen opgeruimd** (30-12-2026, punt van C): in `pipeline/clublogos.json` de sleutels NAC, Wilhelmina'08, Reuver,
  Roggel, Haelen, SHH, Union Nettetal en Wittenhorst weg. Elk had hetzelfde bestand zonder periode dat al onder de hoofdnaam stond (NAC
  Breda, Wilhelmina '08, VV Reuver, SV Roggel, RKVV Haelen, SHH Herten, SC Union Nettetal, RKSV Wittenhorst); niets samen te voegen, geen
  bestanden verwijderd. `logo_per_seizoen` in `stats.json` en `site/clublogos.json` zijn vóór en na gelijk.
- **Holthuysen, Van der Horst, Heger, Intertoto op beelden** (29-12-2026, besluit Dave en verzoeken B/C, afgehandeld):
  - `b0567`, `b0569`: bijschrift "Jeu Holthuijsen", notitie dat het archiefbijschrift "Jan Holthuysen" zegt; koppeling `jeu-holthuijsen`
    (van B) klopt (Jeu speelde 1939-1950).
  - `b1527` (VVV – Tegelen 5-0, 11-12-1938) en `b1530` (Th., 1942): `holthuysen` (Thei), bijschrift met Thei. `b1527` klopt met de
    wedstrijddata (Thei maakte 1-0 en 2-0). `b1530` niet aan een wedstrijd gekoppeld (zie Klaar voor andere chat, B).
  - `b1510`: bijschrift "Rütt van der Horst (in de krant "v.d. Horst") neemt een strafschop"; de 1-0 uit een strafschop staat in de
    wedstrijddata. Koppeling `v-d-horst` stond al.
  - `b1351` (sigarettenplaatje 1930-31, "J. Heger"): gekoppeld aan `jan-heger` (speelde 1931-1944; Sef pas vanaf 1937).
  - Geen andere beelden met Holthuysen, Kliphuis (alleen `b0546`, gekoppeld), Leon/Leen Deckers (`b0567`, `b0570`, gekoppeld) of
    De Meulemeester buiten de goede periode (Cor op `b0466`, `b0672`, `b0689`, `b1358`, `b1840`, `b1887`, `b1888`, `b1900`; geen beeld van
    Henk 1951-54). Niet gekoppeld: `b0556` "J. Heger" 1946 (Jan of Sef, niet eenduidig) en de drie keer "Heger" op `b0546`.
  - `b1056`, `b1059`: "(Intertoto)" wordt "(oefenduel)" (duels van augustus 1978; de Intertoto was mei-juli). `logos_ontbrekend.py` en
    `docs/LOGOS-ONTBREKEND.md`: "Europees" weg, Intertoto 1961/1978 is zomertoernooi.
  - Bijschriften hebben alleen een Nederlands veld (`bijschrift`); er zijn geen DE/EN-velden in de catalogus.
  - Portretvoorstel (nog niets uitgesneden): `b2132` (VI, 4960 px) staand 9e van links Ferdi Silz (trainer, geen profielfoto) en staand
    1e van links Mon Heger (grensrechter, geen persoons-ID). `b0567` noemt 7 personen zonder profielfoto bij positie (Nol Verbruggen,
    Bèr Schreurs, Jan Sampers, Leon Deckers, Sjraar Brinkman, Jeu Holthuijsen, Boy Joosten), maar is maar 420 × 261 px: te klein.
    `b0568`–`b0570` (twee personen, ± 410 px) geven geen positie. `b1530` (Thei, één persoon, 543 × 913) misschien bruikbaar als het
    gezicht herkenbaar is: nog niet bekeken.
- **Carlier op beelden** (27-12-2026, verzoek B, afgehandeld): `b0546` (elftal 1943-44, bijschrift Gemeentearchief "… en Carlier",
  ongewijzigd) gekoppeld aan `willy-carlier` in plaats van `carlier`; `b1833` (Bart Carlier, AS Monaco, januari 1962) gekoppeld aan
  `carlier` en is nu Barts profielfoto (enige losse portret). Verder alleen `b0567` en `b0570` (2-10-1949, Bart): die kloppen. Geen andere
  beelden met Carlier. Uitsnede Willy op `b0546`: niet aanwijsbaar (het bijschrift is één opsomming van 17 namen, zonder rijen of
  volgorde) en de foto is maar 780 × 497 px; geen uitsnede.
- **Oude historiesite: alle 523 foto's privé** (24-12-2026, besluit Dave): de 226 gepubliceerde records staan nu ook op
  `status: offline` (notitie met het besluit); alle 523 hebben het nieuwe veld `alleen_prive: true` (gedocumenteerd in
  `docs/BEELDEN.md`, nooit gepubliceerd, `build_beelden.py` staat het alleen toe bij `offline`). Records blijven bestaan met herkomst
  en sha256. Nieuw: `pipeline/r2_prive.py` + workflow **Beelden naar privé** (`.github/workflows/beelden-prive.yml`, invoer `droog`
  standaard 1, `ids` optioneel) met tests `pipeline/test_r2_prive.py` (nagebootste R2: selectie, droog, echt, tweede run, origineel
  ontbreekt/leeg/sha256 wijkt af, kopie mislukt/corrupt, onderbroken run); werkwijze in `docs/BEELDBANK-R2.md`. Het script raakt het
  origineel nooit aan; web/thumb gaan pas uit de publieke bucket na een gecontroleerde kopie onder `prive-web/`/`prive-thumb/`.
  Nog niet echt gedraaid. 325 hoofd-markeringen op die records weggehaald; 26 personen hebben nu geen profielfoto meer (zie
  `docs/PROFIELFOTOS.md`, zoeklijst nu 299). Geen verwijzingen meer naar de 523 ID's in beelden.json, media.json, data.json, stats.json,
  week.json; `site/verhalen/verhalen.json` noemt `b2378` en `b2286` (voor D). Notitie van de 132 uitsneden ingekort tot "Uitsnede uit
  bXXXX (positie), gemaakt 24-12-2026."; geen gepubliceerd record noemt de oude site nog. Het adres van de oude site stond niet (meer) in
  E's docs en scripts.
- **Rechtentoets beeldbank** (24-12-2026, opdracht Dave): alle 3.406 records (zonder `afgewezen`) per herkomst getoetst tegen
  AFSPRAKEN (*Inhoud en media*) en de licentie. Nieuw: `pipeline/beelden/rechten_toets.py` → `docs/RECHTEN.md` (per groep aantal,
  licentie, wat aangepast, wat open; zorgvuldige toets, geen juridisch advies); tabel *Rechten en bronvermelding* in
  `docs/BEELDEN.md` aangevuld (NA, ANP Historisch Archief, ANP overig, Wikimedia Commons, Stadsarchief, dvd-beelden).
  Uitkomst: in orde 2.582, open 521, niet op de site 303 (297 offline, 6 wacht op rechten).
  - **Aangepast** (348 records, alleen beschrijving): NA 158 (fotograafnaam uit `bron`, staat in `fotograaf`), `b0136` (bron,
    fotograaf, CC0 apart), VVV-Venlo/archief/clubfotograaf 79 en VI 34 (`toestemming` ontbrak; 10 VI-posters fotograaf uit `bron`),
    Delpher 52 (`toestemming`) en 24 (`bron_url` naar de KB uit de identifier).
  - **In orde**: YouTube 808, Delpher 592, VVV 334, Gemeentearchief 263, Beeld en Geluid 241, NA 164, VI 156, ANP Historisch
    Archief 16, besluit Dave 5, krant 1905 2, overige link 1. Geen verzoek aan D nodig: de site toont `bron`, `fotograaf` en de
    link naar het origineel; een CC BY-licentie gaat in `bron`.
- **Naamsvermelding bij 16 ANP-foto's** (24-12-2026, besluit Dave): b0935–b0937 en b0939–b0951 komen uit het ANP Historisch Archief van de
  ANP Foundation (via Het Geheugen), niet uit het Nationaal Archief. Bron, maker en link naar het origineel ingevuld; b0937 is van André van
  der Heuvel, bij de andere is de fotograaf nog niet nagekeken (`ANP`). Niet bijsnijden of bewerken. Er staat geen Creative Commons-label
  bij: dat is voor deze foto's niet bevestigd. Open: bevestiging vragen aan ANP.
- **Zeven Delpher-foto's vervangen door het negatief uit het Gemeentearchief** (24-12-2026, besluit Dave): b1538 = b0584, b1584 = b0705,
  b1616 = b0656, b1648 = b0669, b1678 = b0701, b1884 = b0675, b1898 = b0679 (op beeld vergeleken); de krantenversies zijn `afgewezen` +
  `dubbel_van` en blijven op R2. Koppelingen overgenomen: b0669 (wedstrijd 1957-03-17, Frans Swinkels), b0701 (wedstrijd 1957-11-10),
  b0675 (Cor de Meulemeester). Niet overgenomen: Faas Wilkes bij b1678, want op de foto staat de tribune, niet Wilkes.
- **Minder profielfoto's van de oude historiesite** (24-12-2026, besluit Dave, met correctie: niet de 153 maar de 297 offline). Telling
  nagerekend op `site/beelden.json` → `hoofd.persoon`: 595 profielfoto's, 480 van de historiesite; daarvan 30 met een ander los portret,
  153 alleen op groeps-/wedstrijdfoto's, 297 zonder ander beeld (klopt).
  - **23 vervangen** (`hoofd` naar het andere portret, historiesite-portret blijft extra beeld): Gemeentearchief (Baan, Sprengers,
    Aarnseth, Bish, Van Dinter, Erkens, Van den Hurk, Lamberts, De Meulemeester, Mostert, Smit, Spikofski, Theuws), 1954-bladen (Gubbels,
    Van den Heuvel, Sijbers), Delpher (Don Burhenne, Schenkel), VI-poster (Heijnen, Verbong), privécollectie, al gepubliceerd (Nijssen,
    Valckx, Van der Weide). Niet vervangen (7): Rayer en Trost (alleen nog een historiesite-portret), Vergoossen (twee personen),
    Koopal (interview), Monnée (sfeerfoto in De Koel), Orval (huldiging), Vieten (indianendorp): hun historiesite-portret blijft online.
  - **297 offline**: nieuwe status `offline` (vastgelegd in `docs/BEELDEN.md`; `build_beelden.py`: wel alle controles, niet publiceren,
    niet in de index; aantal in de bouwregel). Notitie "Voorlopig offline, besluit Dave 24-12-2026: alternatief zoeken." Niets van R2
    verwijderd; terugzetten = `status` weghalen. Profielfoto's nu 298.
  - **Uitsneden voor de 153** (24-12-2026, na toegang tot `beeld.goodoldvenlo.nl`): webversies van 33 groepsfoto's opgehaald,
    gezichten gezocht (OpenCV) en per rij geteld tegen het bijschrift; alleen waar het aantal gezichten per rij klopt met de namen
    (of na eigen controle) geknipt. Elke uitsnede zelf bekeken; wie op meer foto's staat, is naast elkaar vergeleken (zelfde persoon?).
    **132 nieuwe portretten** (`b3443`–`b3574`, soort portret, bron en toestemming van de groepsfoto, bijschrift "<naam>, uitsnede uit
    de teamfoto: …", notitie met bronbeeld en positie), `hoofd: true`; het historiesite-portret blijft als extra beeld. Bestanden
    `site/foto/<persoon>-uitsnede.jpg` + `_t.jpg` (gaan met de R2-workflow mee). Meeste uit de VI-posters (gezicht 75–170 px); kleiner
    maar scherp en bekeken: VI-poster 1981-82 (`b0073`, ± 50 px), boekscan 1975 (`b0979`, Klingen), Delpher 1964 (`b1840`), VI-artikelen
    1954/1959/1976 (`b2108`, `b2132`, `b2133`), collage (`b2110`, namen op de shirts).
  - **Niet geknipt (14 met positie, reden in `docs/PROFIELFOTOS.md` deel 3):** `b1838` te wazig (De Oude, Göbbels); `b0057`/`b0058`
    rij telt niet (Köpp, Winkelmolen, Wim Jacobs); `b0074`, `b0549`, `b0771` te klein; `b2122` (tribune) rijen niet eenduidig (Schreurs,
    Vieten, Rettkowski, Hilkes, Franken, Monnee; alleen de voorste rij wel); Mat Teeuwen (`b0066` en `b2104` tonen verschillende mensen);
    Jan van Dijk (zie *Openstaand*). Hun historiesite-portret blijft online.
  - **Gemeentearchief-portretten Aarnseth, Erkens, Spikofski** (`b0699`, `b0698`, `b0697`) bekeken: liggend formaat, maar één persoon,
    gezicht groot en scherp: bruikbaar, keuze blijft.
  - **Lijst**: `docs/PROFIELFOTOS.md`, gegenereerd door `pipeline/beelden/profielfotos_lijst.py`: vervangen (61, incl. eerdere
    vervangingen zoals de clubfotograaf-portretten; nu 193 met de uitsneden), zoeklijst offline (297, naam/rol/seizoenen), groepsfoto
    (nu 26, met beelden, positie en waarom geen uitsnede), overig (2). Profielfoto's: 298 (aantal personen gelijk, 132 met een nieuw beeld).
- **PSV-logo 1917 (Philips-sport) met witte cirkel** (22-12-2026, besluit Dave): `site/logos/psv-1917.png` (zelfde naam, nu 329×329) heeft
  een effen witte cirkel achter het zwarte embleem (buitenrand + 5 px), transparant daarbuiten; tekening ongewijzigd. Notitie bij de periode
  in `pipeline/clublogos.json`. `psv-1933.png` en `psv-1982.png` op donkere achtergrond bekeken: goed leesbaar, niets veranderd.
- **Portret Wiel Heger** (22-12-2026): `b3331` (`site/foto/wiel-heger-portret.jpg`, gaat met de R2-workflow mee), nieuwe profielfoto
  (hoofd) van `wiel-heger`; bron "Facebook (aangeleverd door de beheerder)", publicatie op besluit Dave 22-12-2026, datum onbekend
  (vermoedelijk jaren 70). `b0686` (1955) blijft in de beeldbank. Het portret van Jan Heger niet (Dave: laat zitten).
- **VVV-logo 1908** (22-12-2026, aangeleverd door Dave, uit de advertentie `b0813`, Wilhelmina – VVV 31-5-1908): `b3330`,
  `site/logos/vvv-venlo-1908.png` met een effen witte cirkel achter het embleem (straal = buitenring + 6 px; tekening ongewijzigd), als
  clublogo van VVV-Venlo voor 1907-08 t/m 1932-33 (bewezen gebruik 1908; doorgetrokken tot 1933 = einde seizoen 1932-33, voorlopig,
  besluit Dave 22-12-2026, in afwachting van meer vondsten). VVV-logo's staan in de
  beeldbank (rol `clublogo`), niet in `pipeline/clublogos.json`; `build_beelden.py` zet het als periode met `beeld: b3330` in
  `site/clublogos.json`.
- **Logo's Juliana en Bleijerheide uit de stamboom van Roda JC** (22-12-2026; uitgeknipt uit 'De stamboom van Roda JC' (clubafbeelding Roda JC),
  aangeleverd door de beheerder 22-12-2026): `site/logos/juliana.png` (wimpel, 70×69 px) bij "Juliana" en `site/logos/bleijerheide.png`
  (vlag met 'B', 80×53 px) bij "Bleijerheide", beide standaardlogo zonder periode, niet opgeschaald. Achtergrond transparant; bij
  Bleijerheide valt de zwarte vlag samen met de zwarte achtergrond, de omtrek is afgeleid van de witte delen (benadering). Niet: SV Kerkrade
  en Rapid JC.
- **Logo SV Meerssen aangeleverd door Dave** (22-12-2026): `site/logos/sv-meerssen.png` (schild "SV Meerssen 1918"; achtergrond was al
  transparant, alleen bijgesneden tot het schild) als standaardlogo zonder periode bij "SV Meerssen" (1994-95).
- **Logo's per periode van Logopedia** (22-12-2026, verzoek Dave "zoek op deze site alle overige clubs ook op"; via de API van
  logos.fandom.com, bestanden als WebP binnengekomen en omgezet naar PNG, SVG's gecontroleerd op script/href/externe verwijzingen/entiteiten;
  geen naamsvermelding op de site, wel per bestand de Logopedia-bestandspagina in `pipeline/beelden/logos_gevonden.json` en in de nieuwe
  sectie van `docs/LOGOS-ONTBREKEND.md`). Wissel in jaar J = nieuw logo vanaf seizoen J/J+1; alleen periodes met duels van VVV; geen jaartal,
  "?" of tegenstrijdige bestandsnaam/periode = niet opgenomen (genoteerd). **22 clubs, 53 nieuwe logobestanden** (`site/logos/<club>-<jaar>`):
  - nieuw logo voor 4 clubs zonder logo: Fortuna '54 (1954 t/m 1957-58, daarna 1958), Alkmaar '54 (t/m 1961-62, daarna 1962), Foggia (logo
    1974-1984) en Olympique Lyon (logo 1977-1980);
  - periodes naast het bestaande standaardlogo (dat telkens gelijk is aan het huidige Logopedia-logo, nagekeken): RKC Waalwijk 2, PEC Zwolle 4,
    Telstar 1, Excelsior 3, Willem II 4, Roda JC Kerkrade 2, SC Heerenveen 3, Sparta Rotterdam 4, FC Emmen 1, Vitesse 1, Fortuna Sittard 3,
    FC Groningen 1, TOP Oss 2, Go Ahead Eagles 4, Feyenoord 4, FC Twente 2, FC Dordrecht 2, NEC 4 (samen 47 periodes, plus 2 bij
    Fortuna '54 en Alkmaar '54).
  - Niet opgenomen (twijfel, zie `logos_gevonden.json`): PEC 1950-1971, Willem II 1952-1983 en '50s', Feyenoord 1956-1973/'60s' en
    1978-1980s, FC Twente 1974-1995 ('198?'), FC Groningen 1971-1996 (bestandsnaam en periode tegenstrijdig), NEC 1982-2001 (periode
    1982-1998 naast 1990-2001; NEC 1910-1982 wel opgenomen), AZ 1967-1980 (twee logo's voor dezelfde periode), FC Utrecht (alle periodes met '198?'/'199?'), TOP Oss
    ????-2009, SC Cambuur 2007-2014 (bestand volgens Logopedia beschadigd), Ferencváros (de periode van 1978 is '197?-1980'). Al gelijk aan
    Logopedia of al per periode: ADO Den Haag, MVV Maastricht, Ajax, NAC Breda, PSV, Heracles Almelo, Almere City FC (niets veranderd).
    Logopedia heeft maar ~50 Nederlandse clubs: van de 52 profclubs zonder logo stonden er alleen Fortuna '54 en Alkmaar '54 op (en Be Quick
    1887, alleen een huidig logo zonder beginjaar, niet opgenomen); Örgryte en Standaard (Venlo, geen Standard Luik) niet.
- **Logo SC Gooiland** (22-12-2026): `site/logos/sc-gooiland.svg` bij "SC Gooiland" (8 profduels 1966-71), standaardlogo zonder periode. Nagetekend logo, aangeleverd door de beheerder (22-12-2026); geen scan van het origineel. Het C2PA-metadatablok is verwijderd (tekening ongewijzigd); geen script, href of externe verwijzingen.
- **Logo's Heracles Almelo per periode** (22-12-2026, aangeleverd via de coördinator; bron Logopedia, logos.fandom.com/wiki/Heracles_Almelo, bestandspagina's File:AVC_Heracles_1903.png, File:AVC_Heracles_1960.svg, File:SC_Heracles_logo.svg, File:Heracles_Almelo_logo.svg, File:Heracles_Almelo.svg): in `pipeline/clublogos.json` bij "Heracles Almelo" `heracles-almelo-1903.png` (WebP omgezet naar PNG) t/m 1959-60, `-1960.svg` 1960-61 t/m 1973-74, `-1974.svg` (SC Heracles '74) 1974-75 t/m 1998-99, `-1999.svg` 1999-00 t/m 2014-15, het bestaande `heracles-almelo.svg` (zelfde schild als het Logopedia-logo 2015) blijft standaard en geldt vanaf 2015-16. Wissel 1999 volgens de club (leidend); Logopedia noemt 1998. SVG's gecontroleerd: geen script, href of externe verwijzingen (alleen de xmlns:xlink-declaratie). Aliassen Heracles en SC Heracles '74 volgen via `club_aliassen.json`.
- **Logo's Limburgia en Baronie aangeleverd door Dave** (22-12-2026): `site/logos/limburgia.png` (was al transparant, bijgesneden tot het
  embleem) bij "Limburgia" (alle duels 1943-44 t/m 1989-90 staan onder die naam; alias "BSV Limburgia"), `site/logos/baronie.png` (witte
  achtergrond transparant) alleen bij "Baronie" (1963-64 t/m 1970-71). "De Baronie" (1936-37) en "Baronie-DNL" (1946-47) niet.
  Afgehandeld: Dave besliste (22-12-2026) dat De Baronie en Baronie-DNL andere clubs zijn dan Baronie (Breda); zij krijgen dit logo niet.
- **Logo FC Amsterdam aangeleverd door Dave** (22-12-2026): `site/logos/fc-amsterdam.png` als standaardlogo (was al transparant buiten
  het schild), alleen bij "FC Amsterdam" (1976-77 t/m 1981-82), niet bij "Amsterdam" (BVC Amsterdam 1954-58).
- **Portret Luc Joordens (clubfotograaf, Erima-shirt, De Koel)** (22-12-2026): `b3328`, gekoppeld aan 2003-04 (zijn enige VVV-seizoen in de
  data), eerste profielfoto van hem.
- **VVV-logo rode periode** (22-12-2026, aangeleverd als SVG): `b3329`, `site/logos/vvv-venlo-1967-1982.svg` (viewBox strak om het logo),
  clublogo van VVV-Venlo voor 1967-68 t/m 1981-82 (tot het volgende logo `b1486`). Periode bevestigd door Dave, met correctie: na de
  splitsing (1-7-1966) ging VVV over op rood, maar 1966-67 werd nog in geel gespeeld (standaardlogo).
- **Portret Robert Janssen (clubfotograaf)** (22-12-2026): `b3327`, nieuw hoofdbeeld (oud portret `b2355` blijft). Janssen staat in de
  data in 1985-86 en 1986-87 bij VVV, binnen de reeks dus alleen 1986-87. Daarmee past de reeks niet in één seizoen: Eijer (`b3322`) wijst
  op 1987-88, Janssen op 1986-87. Twee fotosessies, of een speler die in de data een seizoen mist; Dave beslist.
- **Portret trainer Jan Reker (clubfotograaf)** (22-12-2026): `b3325`, trainingsjack, nieuw hoofdbeeld (oud portret `b2157` blijft);
  trainer in 1986-87 en 1987-88, aan beide seizoenen gekoppeld. Ook `b3326` Marc Korsten (geel shirt, 1986-87 en 1987-88; oud portret `b2393` blijft), nieuw
  hoofdbeeld.
- **Portretten René Eijer, Frank Berghuis en Bert Verhagen (clubfotograaf)** (22-12-2026): `b3323` Frank Berghuis en `b3324` Bert
  Verhagen (beiden 1986-87 en 1987-88 bij VVV, oude portretten `b2201` en `b2605` blijven), `b3322` René Eijer, geel shirt, nieuw hoofdbeeld (oud portret `b2274` blijft). Eijer staat in
  de data in 1987-88 en 1988-89 bij VVV; binnen de reeks 1986-88 dus alleen 1987-88, daaraan gekoppeld. Als de hele reeks één fotosessie is,
  wijst dat op 1987-88 (nu hangen de andere portretten aan 1986-87 en 1987-88); niet aangepast, Dave beslist.
- **Nog twee portretten van de clubfotograaf** (22-12-2026): `b3321` Remy Reynierse (geel shirt, 1986-87 en 1987-88 zoals de reeks; oud
  portret `b2158` blijft) en `b3320` Rik Laurs (blauw keepersshirt; oud portret `b2409` blijft). Laurs staat in de data alleen in 1988-89 en
  1990-91 bij VVV, dus aan die seizoenen gekoppeld, niet aan 1986-88. Beide nieuw hoofdbeeld. De jarig-test (melding voor C) is door D
  gerepareerd.
- **Zeven spelersportretten van de clubfotograaf** (22-12-2026, aangeleverd; bron "VVV-Venlo (clubfotograaf)", gepubliceerd): `b3313` Jos
  Luhukay, `b3314` Jos Rutten, `b3315` Ger van Rosmalen, `b3316` Chris Burhenne, `b3317` Edwin van Berge Henegouwen, `b3318` John Lammers,
  `b3319` Raymond Libregts; elk het nieuwe hoofdbeeld (bij de zes die er een hadden is `hoofd` van het oude portret gehaald: b2429, b2521,
  b0033, b2234, b2405, b2419; die blijven in de beeldbank). Seizoen: de zeven speelden alleen in 1986-87 en 1987-88 samen bij VVV, dus gekoppeld aan beide seizoenen, zonder
  datum. Bij Van Berge Henegouwen de onderrand met het vage watermerk weggesneden (onder de kin). Tag "Keuken Kampioen Divisie": blijft
  zoals hij is (Dave 22-12-2026).
- **Video-tags opgeschoond** (aanwijzing Dave 22-12-2026): `b2970` (NAC Breda – VVV-Venlo 8-4-2022) "sfeerbeelden" → "samenvatting" plus
  tag "Keuken Kampioen Divisie", bijschrift "Samenvatting (2 min. 03) …"; `b2664` (FC Omniworld – VVV-Venlo 2008) tag "RTL7" weg (blijft in
  de bron). Ook "highlights" (`b2697`) en "hoogtepunten" (`b2729`) → "samenvatting" (aanvulling Dave).
  Tag "jaaroverzicht" → "seizoensoverzicht" (`b3260`–`b3263`, aanvulling Dave); de bijschriften ("Jaaroverzicht … over 2018" enz.)
  blijven, want ze beslaan een kalenderjaar en dus twee seizoenen.
- **Krantenfoto VVV – Feijenoord, Zilveren Bal 24-8-1947** (22-12-2026): `b3312`, Het Rotterdamsch Parool via Delpher
  (`MMSARO02:164869048:mpeg21:a00045`), alleen foto en bijschrift uitgesneden, gekoppeld aan het duel `1947-08-24` en seizoen 1947-1948;
  geen personen (geen namen). Datum van het krantennummer niet nagekeken (vermoedelijk 25-8-1947). `b3311`: Ger van Rosmalen bevestigd.
- **Teamfoto Intertoto 1978, Ferencváros – VVV** (22-12-2026, aangeleverd, privécollectie): `b3311`, soort `teamfoto`, 28-5-1978,
  gekoppeld aan het duel `1978-05-28` en seizoen 1977-1978. De wedstrijd is afgeleid uit de omschrijving ("intertoto 78 hongarije") en de
  achtergrond (Boedapest, Üllői út; niet De Kraal), niet uit een bijschrift; staat in de notitie. Spelers niet gekoppeld: wacht op namen
  (zie *Openstaand*). Bestand in `site/foto/`.
- **Vier spelers op `b3311` herkend** (besluit Dave 22-12-2026): Ger van Rosmalen `staand, 2e van links` (staand aangenomen: Dave noemde
  "Ger 2de van links" direct na een staande speler), Mikan Jovanovic `staand, 3e van links`, Eddy Sobczak `staand, 7e van links` (meest
  rechts, keeper in groen), Piet Pala `gehurkt, 3e van links` (2e van rechts). Posities omgerekend naar "van links" (7 staand, 4 gehurkt).
- **Portret Gerrit Schencke (Gerhard Schenke)** (22-12-2026, aangeleverd): `b3310`, soort `portret`, datum onbekend (leeg), bron
  "SKV Regensburg, clubblad/PDF" met `bron_url` naar de PDF, als hoofdbeeld gekoppeld aan `gerrit-schencke`. Eerst `wacht_op_rechten`
  (Duitse clubsite, buiten de toestemmingen in AFSPRAKEN); publicatie op besluit Dave 22-12-2026, nu zijn profielfoto. Bestand
  in `site/foto/` (kan later met "Beelden uit site/foto naar R2").
- **Kampioensplaat 1922-23, profielfoto's, opstellingen Sportclub Venlo '54 en logo's Ajax/PSV/FC Omniworld** (22-12-2026, aangeleverd
  uit een privécollectie). Nieuwe beelden staan als webversie in `site/foto/` (geen R2-sleutels hier); later kan de workflow "Beelden uit
  site/foto naar R2" ze verhuizen.
  - **Kampioensplaat** "Eerste elftal VVV kampioen 1922-'23 IIe klas Zuid NVB afd. B": twee bladen rechtgedraaid, `b3271` (blad 1) en `b3272`
    (blad 2 met de titel), soort `teamfoto`, seizoen 1922-1923, alle elf spelers gekoppeld met positie (`achter`/`voor`). Elf ronde portretten
    uitgesneden (`b3273`–`b3283`) en als hoofdbeeld gekoppeld (geen van hen had er een); de namen onder de portretten kloppen met de tabel van
    B. Klein origineel (portret ca. 140 × 175 px), dus wat zacht.
  - **`b1357`** (elftalfoto 1955): Jan Klaassens (`staand, 1e van links`), Herman Teeuwen (`staand, 3e van links`) en Gijs Nass
    (`staand, 6e van links` = 2e van rechts; de staande rij telt zeven, de blonde speler in het midden staat ervoor) gekoppeld, met
    notitie (herkend, besluit Dave 22-12-2026).
  - **Opstellingen Sportclub Venlo '54:** `b3284` "Opstelling Profclub 'Venlo'" (Alkmaar '54 – Sportclub Venlo '54, 14-8-1954; krant of
    programmablad, herkomst nog aan te vullen) en `b3285` programmablad Twentse Profs – Sportclub Venlo '54 (18-9-1954), gekoppeld aan
    duel, seizoen en alle genoemde spelers met een ID (ook Schencke en Van den Wildenberg, "foto niet beschikbaar"). 24 portretten
    uitgesneden (`b3286`–`b3309`). Nieuw hoofdbeeld: Dick Snoek (uit 14-8), Pierre van Rhee, Geert ten Berge, Heini Schreurs, Pierre
    Driessen en Jacques Hovens (uit 18-9, scherper). Niet vervangen (hadden al een betere foto): Jan van den Heuvel, Jeu Sijbers, Piet
    Gubbels, Ton van den Hurk, Herman Teeuwen, Frans Swinkels, Hay Lamberts; hun uitsneden hangen als extra beeld aan de speler.
  - **Logo's** (`pipeline/clublogos.json`, jaartallen → seizoenen, wissel telt vanaf het seizoen erna):
    - Ajax: `ajax-1911.png` t/m 1927-28; klassieke kop (bestaande `ajax.svg`, zelfde tekening als 1928, veel scherper dan de uitsnede)
      1928-29 t/m 1990-91 en vanaf 2025-26; bestaand lijnlogo 1991-92 t/m 2024-25. Embleem 1900-1911 niet opgenomen (eerste duel 1912-13).
    - PSV: twaalf periodelogo's `psv-1917.png` … `psv-2014.png` (Philips-sport t/m 1932-33, … 1982-1990 als 1982-83 t/m 1990-91 omdat het
      volgende pas in 1991 begint, jubileumlogo 2013-14, EST 1913 2014-15 t/m 2015-16), daarna `psv.svg` (= het logo "2016-now").
      PH-sport 1913-1917 niet opgenomen (eerste duel 1922-23).
    - Almere City FC: `fc-omniworld.png` t/m 2009-10, daarna `almere-city-fc.svg`. Naamswijziging zomer 2010 niet nagekeken (Wikipedia
      gaf 429); de grens raakt geen duel (duels 2005-09 als FC Omniworld, daarna pas 2013-14).
    - Jong PSV, PSV 2 en Jong Ajax hebben zelf geen logo; `build_stats.py` geeft ze het periodelogo van de moederclub (besluit Dave
      10-12-2026), dus bijv. Jong PSV 1972-73 het logo 1960-1974.
- **NAC-logo's per periode aangeleverd door Dave** (22-12-2026): uit Daves overzichtsafbeelding vier logo's uitgeknipt (zonder jaartallen,
  witte achtergrond buiten het logo transparant, ca. 190-215 px; het overzicht was niet groter): `nac-breda-1968.png` ("nac"),
  `-1974.png` (ringen met kroon), `-1979.png` (ringen-variant), `-1996.png` (leeuwenschild). Het bestaande `nac-breda.svg` is het
  zwarte schild met gele band "N.A.C." (= het logo 1912-1968 en sinds 2012) en blijft standaardlogo. Jaartallen naar seizoenen (keuze E,
  wisseling in de loop van het jaar telt vanaf het seizoen erna): schild t/m 1967-68 en vanaf 2012-13, "nac" 1968-69 t/m 1973-74,
  ringen 1974-75 t/m 1978-79, ringen-variant 1979-80 t/m 1995-96, leeuwenschild 1996-97 t/m 2011-12. "NAC" (de naam in de data voor
  de duels 1915-1944, geen alias in `club_aliassen.json`) kreeg het schild als standaardlogo. Precieze wisseldata niet nagezocht; een
  wissel midden in een seizoen (bijv. 1996) kan dus een seizoen verschuiven.
- **Twee foto's "geen VVV en geen Blauw Wit" afgewezen** (22-12-2026, melding Dave 21-12-2026): de Anefo-reeks "Blauw-Wit tegen VVV 4-2"
  (23-8-1964, NA 916-7979 t/m 7986) via de Commons-kopieën vergeleken. De foto's van Dave zijn **b0492** (916-7984) en **b0496** (916-7982):
  De Kuip, volle tribunes, een andere wedstrijd. Ze zijn nu `afgewezen` met `r2_verwijderen: true`, zonder koppelingen. Er zijn geen dubbele
  kopieën van. De andere zes uit de reeks (916-7979/7980/7981/7983/7985/7986: b0498, b0499, b0497, b0494, b0493, b0495) tonen wel
  Blauw-Wit (hoepels) tegen VVV (V-shirt) in het Olympisch Stadion en blijven staan. **Nog te doen (C/Dave):** de workflow *Beelden van
  R2 verwijderen* op main met `b0492,b0496`, eerst droog. b0492 was het hoofdbeeld van 1964-08-23.
- **Dubbele NA-foto's van 6-5-1962 afgewezen** (22-12-2026): b0924 = b0487 (913-8747), b0925 = b0489 (913-8748), b0926 = b0488 (913-8749),
  b0927 = b0490 (913-8750), b0923 = b0491 (913-8806); `status: afgewezen` + `dubbel_van`, blijven op R2. Ook dubbel maar nog niet
  afgewezen: b0929 = b0494, b0930 = b0493, b0931 = b0495, b0932 = b0498 (1964, kleinere kopie).
- **Hulpmiddel: losse beelden van R2 verwijderen** (21-12-2026, nodig voor de foto's die geen VVV zijn): workflow
  `beelden-verwijderen.yml` + `pipeline/r2_verwijderen.py`. Expliciete lijst beeld-ID's, standaard droog, alleen voor records met
  `status: afgewezen` en `r2_verwijderen: true`, alleen de sleutels uit het record (geen prefix of wildcard). Werkwijze in
  `BEELDBANK-R2.md`, veld in `BEELDEN.md`. Nog niet gebruikt.
- **Logo SVV aangeleverd door Dave** (21-12-2026): `site/logos/svv.png` als standaardlogo (witte achtergrond buiten het schild transparant).
  Duels tegen SVV in de data: 1952 t/m 1990 (laatste in 1989-90). "Dordrecht '90"/"Dordrecht'90" is in `club_aliassen.json` een alias van
  FC Dordrecht en houdt dus het logo van FC Dordrecht; "SVVH" is een andere club.
- **Logo NOAD aangeleverd door Dave** (21-12-2026): `site/logos/noad.png` als standaardlogo (was al transparant). Duels tegen NOAD in de
  data: 1918 t/m 1971; enige alias "NOAD Tilburg" → NOAD. De latere fusieclub FC Tilburg (2017) komt in de data niet voor.
- **Vijf logo's aangeleverd door Dave** (21-12-2026): in `site/logos/` + `pipeline/clublogos.json` (alleen `bestand`), witte achtergrond
  buiten het logo transparant, groot formaat verkleind naar 500 px, verder onveranderd.
  - Xerxes: logo "R.F.C. Xerxes" als standaardlogo, en het logo "Xerxes - DHC '66" als periode vanaf 1966-67 (keuze Dave). In de data is het
    laatste duel tegen Xerxes op 13-3-1966 (1965-66); Xerxes/DHC komt als tegenstander niet voor. Alias in `club_aliassen.json`: alleen
    "Xerxes DZB" → Xerxes (geen duels). Let op: `clubs_meta.txt` noemt de fusie Xerxes/DHC 1967, het logo zegt '66 (rol A).
    Een eerder gestuurd XerxesDZB-logo is op verzoek van Dave niet opgenomen.
  - Racing Club Heemstede, SC Genemuiden: standaardlogo.
  - Ferencváros: standaardlogo (keuze Dave); vermoedelijk het huidige logo, de duels waren in 1977-78.
- **Drie logo's aangeleverd door Dave** (21-12-2026): in `site/logos/` + `pipeline/clublogos.json` (zoals de andere aangeleverde logo's,
  zonder bron/licentie/auteur); witte achtergrond rond het logo transparant gemaakt, verder onveranderd.
  - FC Vlaardingen: logo "F.C. Vlaardingen '74" met periode **vanaf 1974-75**. Volgens nl.wikipedia (Fortuna (Vlaardingen)) ging de
    proflicentie in 1974 van Fortuna naar de nieuwe stichting FC Vlaardingen '74 (failliet 1981); in de data valt "Fortuna Vlaardingen"
    onder FC Vlaardingen (alias). De seizoenen 1962-63 t/m 1973-74 (Fortuna) hebben nog geen logo.
  - SC Amersfoort: logo "SC Amersfoort – kei van een club" met periode **vanaf 1973-74**: SC Amersfoort is op 30-7-1973 opgericht als
    voortzetting van de proftak van HVC (nl.wikipedia); in de data valt HVC onder SC Amersfoort (alias). 1954-55 t/m 1972-73 (HVC) zonder logo.
  - FC Wageningen: logo "WVV" als **standaardlogo zonder periode** (zie *Openstaand*, vraag aan Dave).
  Nu 61 van de 127 profclubs zonder logo (`docs/LOGOS-ONTBREKEND.md`, met een blok *Aangeleverde logo's*). FC Vlaardingen en SC Amersfoort
  hebben alleen een periode en dus geen standaardlogo: op een pagina zonder seizoen (bijv. de clubpagina) tonen ze geen logo.
- **Logo's van tegenstanders opgezocht, stap 2** (20-12-2026, opdracht Dave; nl.wikipedia en Wikimedia Commons via de API, rustig
  aan): alle 76 clubs van tabel 1 nagelopen (nl.wikipedia-artikel en infobox, Commons-categorieën met Nederlandse voetballogo's, voor
  de top 40 ook bestandsnamen op Commons). **12 opgenomen** in `site/logos/` + `pipeline/clublogos.json`, als standaardlogo (periode
  onbekend): AGOVV Apeldoorn, De Volewijckers, Elinkwijk, Blauw Wit, Velox, Rapid JC, DWS (logo jaren 60), ZFC, Roda Sport,
  Borussia Neunkirchen (logo vanaf 1951), EBOH, FC Grenchen. Allemaal publiek domein (PD-textlogo) of CC0 volgens Commons. Nieuwe
  velden `bron`/`licentie`/`auteur` in `pipeline/clublogos.json` (alle drie verplicht als er één is; gecontroleerd door
  `build_beelden.py`), door naar `site/clublogos.json` → `naamsvermelding`. Een SVG van Commons staat als PNG van 500 px in
  `site/logos/`: upload.wikimedia.org gaf steeds HTTP 429 (Retry-After 600), de Commons-weergave (`thumb.php`) werkte wel.
  Niet opgenomen, met reden per club in `pipeline/beelden/logos_gevonden.json` (kolom *Gevonden* in `docs/LOGOS-ONTBREKEND.md`;
  het script maakt die kolom niet meer leeg): 55 niet gevonden; DOVO, Oldenzaal en Ferencváros alleen met een veel later logo;
  Rapid '54 (alleen het logo van de latere fusieclub Rapid JC); twijfel welke club bedoeld is bij Wilhelmina, Hilversum, Tubantia,
  Oranje Nassau en Standaard. Nu 64 van de 127 profclubs zonder logo (was 76). Tabel 2 (amateur- en oefentegenstanders) niet doorzocht.
- **Lijst clubs zonder logo** (20-12-2026, vraag Dave, stap 1 zonder internet): `docs/LOGOS-ONTBREKEND.md`, gemaakt door het nieuwe
  `pipeline/beelden/logos_ontbrekend.py` (leest `data.json` en `clublogos.json`; zelfde regel als `stats.json` → `dekking.logo`).
  Tabel 1: 76 van de 127 tegenstanders in officiële profduels zonder logo (491 duels); tabel 2: 431 andere tegenstanders zonder logo
  (amateurtijd, oefenduels, overig; 1158 duels). Per club aantal duels, eerste/laatste seizoen, plaats (alleen uit de naam of de
  speelplaats van minstens twee uitduels), land en status (alleen uit `clubs_meta.txt`), een signaal "naamovereenkomst met logo"
  (bijv. MVV → MVV Maastricht, NAC → NAC Breda: mogelijk dezelfde club onder een andere naam, niet nagegaan) en een lege kolom
  *Gevonden (bron/licentie)*. **Stap 2** (opzoeken op Wikimedia Commons / nl.wikipedia, alleen vrije licentie met naamsvermelding)
  wacht op netwerktoegang tot die sites; die zijn vanaf hier niet bereikbaar.
- **Eigen domein voor de publieke bucket** (20-12-2026, opdracht Dave): `pipeline/beelden/opslag.json` → `web_basis_url` is nu
  `https://beeld.goodoldvenlo.nl` (was het r2.dev-testadres); paden gelijk (bv. `/web/b0001.jpg`). Dat is de enige plek van het
  adres: `build_beelden.py`, `r2_controle.py` en het beheerscherm lezen het daar. `media.json`/`beelden.json` opnieuw gebouwd: alleen
  het adres veranderde. De drie bronregels in `site/verhalen/verhalen.json` met het oude adres heeft D aangepast (commit `6da8f77`).
- **Koppelingen na aanvulling B** (20-12-2026, B commit `3d16f8a`): Sjraar Brinkman (`sjraar-brinkman`: `b0567` zittend 2e, `b0568`),
  Jan Holthuysen (`jan-holthuysen`: `b0567` zittend 3e, `b0569`), Leon Deckers = Leen Deckers (`leen-deckers`: `b0567` staand 6e, `b0570`),
  "Albers" = `alberts` (`b1351`, zonder plek), "Holthuijzen scoort" = `holthuysen` (`b1527`). Op `b0567` zijn nu alle elf spelers
  gekoppeld; alleen verzorger Tij Kimmel niet (geen ID).
- **Controle R2 vóór de opruimrun** (20-12-2026, toestemming Dave): `pipeline/r2_controle.py`, in `beelden-naar-r2.yml` met
  `controle = 1` (alleen lezen: geen upload, geen push, niets verwijderd). Vraagt elk R2-adres uit `beelden.json` en `media.json` op
  (status 200, content-type image/video), kijkt of elk bestand van de opruimlijst (alle 208 bestanden in `site/foto/`) op R2 staat en even
  groot is, en zoekt in de site naar verwijzingen naar een lokaal `foto/`-pad. Lokaal al nagegaan: geen verwijzingen naar `site/foto/`
  in `beelden.json`, `media.json`, `data.json`, `site/claude/` en `index.html`; alle 208 bestanden horen bij een record op R2.
  **Uitkomst** (run 50627447115 op de branch, 20-12-2026): 4134 R2-adressen (web en thumb, uit `beelden.json` en `media.json`) allemaal
  200 met content-type image/video; de 208 bestanden van de opruimlijst staan alle op R2, met precies dezelfde grootte; 0 verwijzingen
  naar een lokaal `foto/`-pad. De opruimrun (`verwijder = 1`) is daarmee veilig; draaien is aan Dave (niet gedaan). De keuze `controle = 1`
  staat op main zodra deze branch is samengevoegd; de opruimrun werkt daar al.
- **Samenvatting VVV-Venlo – Jong FC Utrecht (2-3, 19-12-2026)** (link Dave, 20-12-2026): `b3270`, YouTube `bvLM8VPvI7A`, kanaal ESPN NL
  (Dave), aan de wedstrijd `2026-12-19` en seizoen 2026-27. Uploaddatum en duur niet ingevuld (YouTube is vanaf hier niet bereikbaar).
  Insluitbaar: Dave bevestigt dat de video op de site afspeelt (20-12-2026).
- **Namen op foto's uit de amateurtijd gekoppeld** (20-12-2026, vraag Dave): alle beelden van vóór 1955 nagelopen (274 met datum, plus
  het sigarettenplaatje 1930-31 `b1351`). Bij 16 beelden 40 personen erbij gekoppeld en 5 posities aangevuld (nu 1861 persoonskoppelingen).
  Alleen een eenduidige naam in `data.json`; een achternaam-ID (`schreurs`, `sampers`, `carlier`, `joosten`, `idink`) alleen als in die
  jaren maar één speler zo heet. Geen nieuwe personen: wie geen ID heeft, blijft in het bijschrift.
  - `b0544` (elftal 1913): Vullinghs, v.d. Water, M. van Gasselt (staand), Ebus, v. Dijck, Buskes (geknield), Faessen, Leenen (zittend).
  - `b0546` (1943-44): Grothauzen, Kliphuis, Kluitenberg, Van Oyen ("P. van Ooyen"), Jo van Daalen, Joosten, Van Leersum, Schreurs, Carlier.
  - `b0567` (VVV – Limburgia 2-10-1949): Bèr Schreurs, Jan Sampers, Bart Carlier (staand), Boy Joosten (zittend); en dezelfde in de
    uitsneden `b0569`–`b0571`.
  - `b0551` J. Tilmans, `b0559` Jan Idink, `b1491` Van Wylick (`van-wijlick`), `b1508`/`b1509` Bep Bakhuys, `b1522` voorzitter Van Daalen,
    `b1786` (Limburgs elftal 1948) Schreurs en Joosten, `b1351` (plaatje 1930-31) Ruisenaars (`ruijssenaars`), Holla, Haenen, v.d. Perre,
    Vijgeboom (`vijgenboom`) en Driessen.
  - `b1763`: "de aanvoerder van VVV" bij de Zilveren Bal 1954 is volgens `b0392` (zelfde uitreiking) Gijs Nass; gekoppeld, naam in het bijschrift.
  - `b0385` (BVV – VVV 1952): posities 1e–5e van links bij de vijf al gekoppelde VVV'ers. "Gubbels" blijft `piet-gubbels` (besluit Dave 20-12-2026).
  - `koppel_teamfoto.py` herkent nu ook "Staande van l.n.r." (`b0544`); `--alle` geeft verder hetzelfde resultaat.
  - Bewust niet gekoppeld (dubbelzinnig of geen ID): Heger zonder voornaam (`b0546`, 3x) en J. Heger (`b0556`, `b1351`: Jan of Jos),
    H. Heger (`b1351`), Holthuysen (`b0569` Jan, `b1527` "Holthuijzen scoort" 11-12-1938, `b1530` Th.), Leon Deckers (`b0567`/`b0570`:
    in de data Leen Deckers, er is ook een H. Deckers), Sjraar Brinkman (`b0567`/`b0568`: in de data alleen Hay Brinkman) en dus ook
    Brinkman op `b0546`, J. Dielen (`b0544`) en Wielke Dielen (`b0634`, de data hebben één Dielen zonder voornaam), de eerste Van Gasselt
    (`b0544`) en Paes (`b0544`), Van Rooij en M. Driessen (`b0546`), Albers, Odermat en P. Annemans (`b1351`), "Ommen" (`b0385`),
    Mathieu Jans (`b0823`, overlijdensadvertentie 1940: niet vast te stellen of hij de speler Jans is), verzorger Tij/Th. Kimmel,
    grensrechter Mon Heger (`b2132`) en burgemeester Berger (`b0562`).
- **Verhuizing `site/foto/` naar R2 gedraaid** (19-12-2026, workflow "Beelden uit site/foto naar R2"): droge run 104 beelden, 0 fouten;
  echte run 104 verhuisd, 0 mislukt, commit `c0fb947` op main. De catalogus wijst nu voor alle 104 naar R2 (`web/`, `thumb/`);
  `site/foto/` staat nog in de repository. main samengevoegd in de branch, beelden.json opnieuw gebouwd.
- **Rijnamen op groepsfoto's vastgelegd** (19-12-2026, melding C en D): vaste lijst in `BEELDEN.md` (*Vaste rijnamen*): houding
  `staand|zittend|gehurkt|geknield|liggend`, plek `achter|midden|voor|<n>e rij van achteren|voorste rij`, of `<houding>, <plek>`.
  `knielend` → `geknield` (9 posities, `b1727` en `b1840`); `koppel_teamfoto.py` doet hetzelfde (eerst werd "knielend" `gehurkt` en
  kende het script "Geknield" niet). `build_beelden.py` weigert nu een onbekende rijnaam. Een houding en een plek worden niet tegen
  elkaar ingeruild. Het bijschrift houdt de tekst van de bron.
- **`b0057` (1984-85) nagekeken** (melding D): de koppelingen gaan naar de juiste ID's (`jack-lenssen`, `piet-hogenhout`, `guido-kopp`,
  `stan-valckx`, `remy-reynierse`). Het bijschrift volgt de VI-poster ("Stans", "Jac", "Köpp", "Hoogenhout"; die spellingen komen
  nergens anders in de pipeline voor) en blijft staan; de weergave toont de namen zoals op de site.
- **Inventaris 19-12-2026, correcties:** de VI-posters zijn al gekoppeld (`alexander-emenike` op `b2129`, `joop-hendricks` op `b2104` en
  `b0066`); logo's: 76 van de 127 clubs nog zonder (niet 87); 104 foto's nog niet op R2 (niet 91), wacht op de R2-workflow van Dave;
  Southall = `b0559` t/m `b0563`.
- **Laatste 7 `te_beschrijven` afgehandeld** (16-12-2026, beelden bekeken): `b1601` is geen VVV-foto (de foto staat onder de kop "Sittardse
  scherpschutters hadden pech bij Willem II"; doelman Kraay hoort bij die wedstrijd, de paginakop over VVV en Limburgia hoort bij een ander
  stuk): `afgewezen` met reden, besluit in `delpher_besluiten.json`. `b1833` (Bart Carlier, De nieuwe Limburger 2-1-1962) blijft als portret:
  de krant zegt dat hij bij VVV "school" liep, speelde bij Fortuna en nu bij AS Monaco; gekoppeld aan seizoen 1961-62, niet aan een
  persoon (de `carlier` in `data.json` is een speler uit 1943-44, of dat dezelfde man is, is niet vast te stellen). `b2149` (mascotte Koelie,
  shirt Seacon Logistics) is soort `overig`, jaar onbekend. De vier VI-scans (`b2109` handtekening, `b2110` collage met namen op de shirts,
  `b2111` kaart met geel kader, `b2114` oud kaartje met gestreept tenue) zijn beschreven en aan `club:VVV-Venlo` gehangen, jaar onbekend
  (zelfde werkwijze als de andere ongedateerde elftalfoto's). Op `b2110` staan met pen Teeuwen, Sleven, Orval en Lamberts: Sleven, Orval
  en Lamberts gekoppeld met positie; Teeuwen niet (Herman, Jan of Wiel), en het seizoen is niet vast te stellen (alle vier samen in de
  opstelling van 1960-61 t/m 1962-63). Nu 2588 records: 2513 gepubliceerd, 75 afgewezen, 0 `te_beschrijven`.
- **`b1631`:** foto aan `1956-01-29` (Roda Sport – VVV; A bevestigde de datum met vijf krantenbronnen); `datum` van het beeld nu `1956-01-29`.
  Delpher dateert het Limburgsch Dagblad op 26-1, dat kan niet; `bron` is de krant van maandag 30-1 (Delpher-datum afgeleid van A, niet in Delpher
  gecontroleerd).
- **Personen aangevuld op teamfoto's** (A meldde de ID's): `b0066` Jos Simons, Don Burhenne en Ves Jacobs (de Simons uit 1970-71 is Jos; het
  elftal 1970-71 in `b2104` noemt ze met hun voornaam); `b0067` Simons = Jos Simons; `b2104` Joop Hendriks = `joop-hendricks`; `b2129`
  "Alex Nkume" = `alexander-emenike`. `koppel_teamfoto.py --alle` vond verder niets nieuws te koppelen.
- **Verhuizing van `site/foto/` naar R2 klaargezet** (nog niet gedraaid: R2 is vanuit mijn werkomgeving niet bereikbaar en de
  geheimen staan alleen in GitHub): `pipeline/foto_naar_r2.py` en workflow `beelden-naar-r2.yml` (zie `BEELDBANK-R2.md`). Getest met een
  nagebootste R2 (moto) op de echte catalogus: 91 records verhuisd, 182 objecten, tweede run doet niets, `build_beelden.py` 0 fouten.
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
- **Portretten van de oude historiesite** (14-12-2026, verzoek Dave): opgehaald en gekoppeld; op 16-12-2026 is de bron uit de
  automatisering gehaald (script, voortgangsbestand en workflow-optie weg; Dave: er komt niets meer bij).
- **Dvd-video's op R2** (23-12-2026, opdracht Dave): 111 uitgesplitste video's (`b3332`–`b3442`, samen 19,7 GB) verwerkt; alle bestanden
  op R2 nagekeken (laden, grootte klopt). `b0140`, `b1259` en `b1260` (zelfde beelden, lagere kwaliteit) zijn afgewezen. Beschreven in
  `pipeline/beelden/videos_aanlevering.json`: wedstrijdbeelden 1954–2011, de volledige promotiewedstrijd 2-6-1985 en films.
  `verwerk_inbox.py` zet ze heel en ongewijzigd op R2 (zie `BEELDBANK-R2.md`). Zes in hoge kwaliteit (twee doelpunten tegen PSV
  12-9-1976 en vier van Stan Valckx, los en samen) staan op `wacht_op_rechten`: (vermoedelijk) van Beeld & Geluid. **Dave:** mag dat op de site?
- 2588 beelden in `pipeline/beelden/catalogus.json` (2513 gepubliceerd, 75 afgewezen, 413 video's). Geen records meer met `te_beschrijven`.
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
- **Dave – rechtentoets, 521 open** (niets offline gezet; lijsten en voorstellen in `docs/RECHTEN.md`): privécollectie/herkomst
  onbekend 327, televisie- en filmbeelden van dvd 97 (besluit 23-12 staat, rechten omroep/maker niet geregeld), NA zonder vastgelegde
  licentie 55 (nakijken op nationaalarchief.nl), boekscans zonder titel 12, herkomst onbekend 9, Wikimedia Commons zonder maker/licentie 5
  (Commons gaf "too many requests"), krant zonder titel 5, Stadsarchief-films 4, ANP persbureau 3, kwartetspel Duyvensteijn 3,
  PSV-portret 1. Ook: bij 31 Delpher-records ontbreekt krant of datum in `bron`.
- **Dave – Jan van Dijk:** `jan-van-dijk` heeft volgens de data seizoenen 2008-11 (speler), maar op de teamfoto's `b0549`, `b0771` en
  `b0979` is de masseur Jan van Dijk uit de jaren 70 aan dit ID gekoppeld. Is dat dezelfde persoon of moet de masseur een eigen ID (rol B)?
  Ook: welke Jan van Dijk staat op het historiesite-portret? Geen uitsnede gemaakt.
- **Scherpere uitsneden (voorstel):** de uitsneden komen uit de webversies (max. 2000 px). De VI-posters staan op R2 als origineel van
  ± 5000 px; met `uitsnede` (zie `docs/BEELDEN.md`, Beelden draaien en uitsnijden) en `origineel` van het bronbeeld kan de workflow
  scherpere versies maken. Niet gedaan (workflow start pas op main, en een gedeeld origineel is nieuw); Dave beslist.
- **Dave – overige namen op `b3311`** (Ferencváros – VVV, 28-5-1978): gekoppeld zijn Ger van Rosmalen, Mikan Jovanovic, Eddy Sobczak en
  Piet Pala (zie *Af*). Nog zonder naam: staand 1e, 4e, 5e en 6e van links, gehurkt 1e, 2e en 4e van links (opstelling volgens de data verder:
  Franken, Hermans, Nijssen, Van der Weide, Hilkes, De Jonge, Janssen, wissel Bothmer). Ger van Rosmalen is bevestigd (22-12-2026); alleen "staand" is aangenomen.
- **Dave – logo FC Wageningen (21-12-2026):** het logo zegt "WVV". Volgens nl.wikipedia is FC Wageningen pas in 1978 opgericht, toen de
  proftak van WVV Wageningen een aparte stichting werd; daarvoor speelde VVV dus tegen WVV. Gold dit WVV-logo ook voor FC Wageningen
  (1978-1992), of alleen tot 1977-78? Nu standaardlogo voor alle seizoenen (1966-67 t/m 1990-91). Heeft Dave ook een logo van FC Wageningen
  zelf, dan worden het twee periodes. Ook welkom: logo's van Fortuna Vlaardingen (tot 1973-74) en HVC (tot 1972-73).
- **Logo's van tegenstanders, rest** (`docs/LOGOS-ONTBREKEND.md`): 64 profclubs zonder logo, de meeste niet te vinden op
  Commons/nl.wikipedia: aanleveren door Dave (of een vrije bron). Bestandsnamen op Commons voor nr. 41–76 niet doorzocht (de zoekfunctie
  van Commons gaf steeds "too busy"); tabel 2 nog helemaal niet. **Dave:** welke club is bedoeld bij Wilhelmina (1965-67), Hilversum
  en Tubantia (1966-67), Oranje Nassau (beker 1983), Standaard (beker 1962); en bij de naamovereenkomsten (MVV, NAC, ADO, TOP, Helmond,
  Sparta, MSV, KFC, KVC) of het dezelfde club is (dan alias via A/B of logoperiode).
- **Dave – opruimrun R2:** de controle is groen (zie *Af*, 20-12-2026). Workflow "Beelden uit site/foto naar R2" met `droog = 0`,
  `verwijder = 1` haalt de 208 verhuisde bestanden uit `site/foto/`. Eigen domein voor de bucket blijft open.
- **Dave – logo's** (56 van de 127 profclubs hebben er geen, telling 21-12-2026 na de aangeleverde logo's): de lijst met reden per club staat
  in `docs/LOGOS-ONTBREKEND.md`; wat niet vrij te vinden is, aanleveren als svg/png (met de meeste duels eerst SVV (27),
  NOAD (18), Fortuna '54 (17), SC Enschede (15), DOS (14)). Ook het VVV-logo per periode: nu één zonder periode
  (`b0079`, standaard), `b3329` voor 1967-68 t/m 1981-82 en `b1486` voor 1982-83 t/m 1985-86; ontbrekend zijn de andere periodes. Oude logo's van bestaande clubs
  komen als `periodes` in `pipeline/clublogos.json` (sinds 22-12-2026 ook van Logopedia, zie *Af*).
- **Dave – logo's die Logopedia niet (zeker) heeft:** beter zelf aanleveren: de 50 profclubs zonder logo behalve Fortuna '54 en Alkmaar '54
  (meeste duels: SC Enschede, DOS, Holland Sport, EDO, Sittardia, DHC, Hermes DVS, Amsterdam, Enschedese Boys, SC Drente); verder oude
  logo's met twijfel op Logopedia: Feyenoord 1956-1990, Willem II 1952-1983, PEC Zwolle 1950-1971, FC Twente 1974-1995, FC Groningen
  1956-1996 (ook GVAV vóór 1964), NEC 1982-2001, AZ 1967-1980, FC Utrecht 1970-2020, SC Cambuur vóór 2014, TOP Oss vóór 2009, Telstar
  2001-2008, Roda JC vóór 1971, Vitesse vóór 1984, FC Dordrecht vóór 1992 (DS'79), en Ferencváros 1977-78.
- **Southall (A/B):** het duel VVV – Southall (10-6-1946) staat nog niet in `data.json` (status `uitslag ontbreekt`). Zodra de uitslag erin
  staat koppel ik de vijf foto's (`b0559`–`b0563`) aan `1946-06-10` en haal ik het punt uit
  `GEMEENTEARCHIEF.md`.
- **Teamfoto's zonder persoons-ID:** `b0567` deels (zie *Klaar voor andere chat*, B). Op `b0067` blijft "reserve-doelman Teeuwen" ongekoppeld:
  vermoedelijk Mat Teeuwen, maar er is geen selectielijst 1971-72 om dat te bevestigen.
- **Dave – `b2122` (1977-78, tribune):** het bijschrift noemt "Achter", "2e rij van achteren" en drie zittende rijen ("Zittend, 1e rij
  van achteren", "Zittend, 2e rij van achteren", "Zittend, voorste rij"). Liggen de zittende rijen vóór de staande rijen, of zitten ze
  ertussen? Niet te zien zonder de foto; niets veranderd (de weergave sorteert ze nu als "ertussen").
- **Dave – `b0057`:** staan "Stans Valckx", "Guido Köpp" en "Piet Hoogenhout" echt zo op de poster? Zo niet, dan zet ik het bijschrift recht.
- **Vragen bij de scans (Dave):**
  - Herkomst opgelost: alles is Voetbal International (Dave, 15-12-2026). Nog onbekend: nummer en jaargang van de artikelen
    (Teeuwen, "40 jaar geleden", "Clubhelden", "Vergeten voetballers", "We are the champions"); welkom, niet nodig.
  - Gekoppeld bij een andere schrijfwijze in het onderschrift, graag bevestigen: Harry Lamberts → Hay Lamberts, Hay Schreurs →
    Harrie Schreurs, Jacques Cordang → Jacky Cordang (keeper 1958-59), Jos Hutten → Jos Rutten (poster 1986-87), Marcel
    Peeters → Marcel Peters, Antoon/Toon van der Hurk → Ton van den Hurk, Luwama → Luwamo Garcia, Josue → Pesqueira Josué.
  - Niet gekoppeld: "Jan Herkens" op de poster 1986-87 (Jos Hermkes?) en "Van Veggo" (masseur Ton van Veggel).
  - Bevestigd door Dave (15-12-2026): "Huub Schreurs" op het elftal 1970-71 (pakket deel 2) is Huub Schuurs; gekoppeld. Joop
    Hendriks en verzorger Jan van Beek op die foto hebben geen ID.
- **19 gepubliceerde Delpher-foto's staan niet meer in het concept van 15-12** (`b1492`, `b1509`, `b1532`, `b1546`, `b1549`,
  `b1551`, `b1609`, `b1614`, `b1616`, `b1624`, `b1652`, `b1656`, `b1664`, `b1673`, `b1712`, `b1714`, `b1715`, `b1719`, `b1721`).
  Bewust weggelaten, of alleen niet meegekomen? Niets verwijderd; Dave beslist.
- Teamfoto's: 114 van de 139 hebben nog geen personen (na het scanpakket 9 meer met personen), omdat het bijschrift geen namen per rij geeft. Koppelen kan pas als een
  bron (poster, boek, krant) de namen noemt.
- Rechten geregeld (11-12-2026, in AFSPRAKEN en `BEELDEN.md`): Delpher-krantenfoto's (toestemming via
  Delpher) en het jubileumboek "75 jaar V.V.V. '03" (goedgekeurd door VVV '03).
- **Hele video's op R2:** `b1258` (2:35, jaren 20) blijft heel staan (besluit Dave 23-12-2026: hele video's mogen).
- De OneDrive-collectie per seizoensmap overzetten volgens het migratieplan (`BEELDBANK-R2.md`) en beschrijven.
- YouTube-samenvattingen toevoegen bij duels zonder ESPN- of KKD-samenvatting:
  - van `@TheOfficialVVVVenlo` liggen 157 kandidaten klaar;
  - van `@EredivisieArchiefVVVVenlo` nog 2 video's;
  - daarna mogelijk andere kanalen.
- 258 records hebben nu "Privécollectie, herkomst nog aan te vullen": waar Dave de herkomst weet (krant,
  boek, fotograaf), aanvullen.

**Klaar voor andere chat**
- **B – Thei Holthuysen en de promotie van 1942 (29-12-2026):** `b1530` (Nieuwe Venlosche Courant 8-4-1942): "Th. Holthuysen scoort het
  winnende doelpunt waarmee VVV in 1942 promoveerde". In de data scoorde Tusveld beide doelpunten in VVV – SVB 2-1 (6-4-1942). Welk duel
  is dit? Ook: "Mon Heger" (grensrechter, `b2132`) heeft geen persoons-ID; "J. Heger" in 1946 (`b0556`) is Jan of Sef?
- **D – verhalen met een historiesite-beeld (24-12-2026):** `site/verhalen/verhalen.json` verwijst naar `b2378` (in een beeldenlijst) en
  `b2286` (`"beeld"` van het verhaal over de Maldini van De Koel). Die staan offline en alleen privé: graag een ander beeld kiezen of
  weghalen.
- **C – test in tests.sh (voorstel, 24-12-2026):** `python3 test_r2_prive.py` (vanuit `pipeline/`, geen netwerk) toevoegen aan
  `scripts/tests.sh`. De workflow *Beelden naar privé* draait de test al vóór het script.
- **B – selectie 1922-23 (kampioensplaat, 22-12-2026):** de plaat `b3271`/`b3272` noemt elf spelers van het kampioenselftal. Zonder duel in
  1922-23 in de data: J. Tilmans (`j-tilmans`), A. Schmitz (`a-schmitz`), J. Deltrap (`j-deltrap`) en S. Heger (`s-heger`). Voorletters
  van de plaat voor personen zonder voornaam: P. Ramakers (`ramaekers`), B. Spreeuwenberg (`spreeuwenberg`), W. Klarenbeek
  (`klarenbeek`), J. Mansvelder (`mansvelders`), M. Delsing (`delsing`). Ook reserve "Verbruggen" op het programmablad van 18-9-1954 is
  niet gekoppeld: of dat `nol-verbruggen` is, blijkt nergens uit.
- **C – volledige logolijst in `stats.json` (voorstel, 20-12-2026):** `dekking.logo.zonder_logo_meeste_duels` geeft alleen de top 25.
  Voorstel: de hele lijst opnemen (of `[:25]` weghalen), dan kan het beheerscherm of `docs/LOGOS-ONTBREKEND.md` die direct lezen.
  Nu rekent `pipeline/beelden/logos_ontbrekend.py` dezelfde telling na (importeert de regels uit `build_stats.py`, verandert niets).
- **B – namen op amateurfoto's (20-12-2026):** afgehandeld door B (commit `3d16f8a`), koppelingen verwerkt (zie *Af*). Nog open bij B:
  of `schreurs` één persoon is (voorletters L. en H. in de kranten; "Bèr" op `b0567`), "P. Annemans" en "Ommen".
- **Ontwerp (ChatGPT), `site/index.html`:** de clubbadge haalt één logo per club uit `media.json` →
  `clubs[club].logo` en kent geen periodes. Oude logo's (ADO Den Haag, MVV Maastricht, Ajax) verschijnen daar
  dus niet. Voorstel: bij een wedstrijd of seizoen het logo uit `stats.json` → `logo_per_seizoen[seizoen][club]`
  nemen, zoals `site/claude/` al doet (verzoek 15).

## F – Beheersite

**Af**
- `beheer/beheer.html` beheert beelden, amateurduels, profwedstrijden, selecties en personen.
  Profwedstrijden, selecties en personen gaan via de wachtrij (`verwerk_wachtrij.py`, `beheer-bouwen.yml`). De bronregel
  staat erin: wat Dave invoert, mag op één bron rusten, maar de bron moet wel worden vastgelegd.
- **15-12-2026 – beelden, selecties, datums en bronnen** (uitleg in `beheer/LEESMIJ.md`):
  - *Datums*: alle datumvelden (beeld, persoon, amateurduel, bron, vertrokken per) nemen Nederlandse schrijfwijzen aan
    (`12-3-1971`, `12 maart 1971`, `mrt 1971`, `1971`); het scherm toont hoe het gelezen is en slaat JJJJ-MM-DD op.
    Onmogelijke datums (31-2) en tweecijferige jaren worden geweigerd. Bij een beeld: knop "datum van de gekoppelde
    wedstrijd". Dit was de klacht "datum invoeren werkte niet lekker" (het oude veld nam alleen JJJJ-MM-DD aan).
  - *Beelden draaien*: ↺/↻/180°/origineel met voorbeeld, ook als bulkactie; zet het bestaande veld `draai`, waarna
    `beelden-draaien.yml` de webversie maakt (alleen R2). Filters "Zonder datum" en "Gedraaid of te draaien".
  - *Beelden koppelen*: één zoekveld voor persoon, wedstrijd (op datum of tegenstander), seizoen en club, met personen
    uit het seizoen van het beeld bovenaan; voorstellen uit datum en bijschrift (personen alleen als het bijschrift ze
    noemt); knop "Bewaren en volgende". De veldvolgorde van een record blijft gelijk (kleine diff).
  - *Selecties*: elk seizoen, ook zonder lijst en in de amateurtijd. Nieuwe spelers meteen aanmaken (item
    `nieuwe_persoon` vóór het selectie-item), een lijst uit de bron plakken (herkent voorletter + achternaam en alleen
    achternaam rond het seizoen), voorstel voor wie alleen oefenduels speelde, weghalen uitgeschakeld bij wie een
    officieel duel speelde. Bron verplicht.
  - *Bronnen*: titel (keuzelijst kranten, boeken, De Sloef, websites) + datum/uitgave/pagina → schone naam
    ("Venlosche Courant 1954-09-06", "Van Gijs tot Mikan (1980), p. 112", "De Sloef 1982-83 nr. 9"). Krant zonder datum
    en De Sloef zonder uitgave worden geweigerd. Geldt voor wedstrijden, personen en selecties.
  - *Wedstrijden*: invoervakken `duur` en `verlenging` (verzoek van C).
  - *Bronnenteller* bij een wedstrijd telt nu zelf uit `bronnenlijst`; hij stond op "uitslag 0×" bij duels die via de wachtrij zijn ingevoerd (zie het punt voor C).
  - Teksten "de datachat verwerkt…" vervangen door "wordt automatisch verwerkt" (verzoek van C).
  - Getest met een nagebootste GitHub-API in Chrome: opslaan, wachtrij en catalogus; daarna de wachtrij door
    `verwerk_wachtrij.py`, `build.py`, `build_data.py`, `build_stats.py`, `build_week.py`, `build_beelden.py` en
    `scripts/check.py` gehaald (0 fouten): nieuwe spelers en selecties 1938-1939 en 1982-1983 kwamen goed in `data.json`.

- **16-12-2026 – punten van C en E voor F afgehandeld** (uitleg in `beheer/LEESMIJ.md`):
  - *Amateurduels via de wachtrij* (besluit Dave 16-12-2026): het tabblad maakt items `amateur_wedstrijd` (alleen wat
    verandert; `null` = veld weg; `spelers`, `ev`, `bronnen` compleet) en `nieuwe_amateur_wedstrijd`, met `doel` =
    `datum|tegenstander`. Het scherm schrijft niet meer in `pipeline/amateur/wedstrijden.json`; het toont bronbestand +
    `beheer_data.json` → `amateur` + open wachtrij-items. Datum en tegenstander zijn bij een bestaand duel niet te wijzigen.
    Bij een wijziging is een bron verplicht (vak "Bron van deze wijziging", of een nieuwe bron bij het duel). Ook vakken
    `duur` en `verlenging`. Nu gaat alles via de wachtrij behalve beelden (rechtstreeks in de catalogus, afgesproken met E).
  - *Uitsnijden*: sleepbaar kader op het beeld; zet `uitsnede` in het assenstelsel na het draaien, draait mee bij een
    latere draai, werkt ook op een al uitgesneden webversie (alleen verder inkorten; "hele beeld" haalt het weg).
    `draaiToegepast` herkent nu ook `-r90-u<hash>`.
  - *Rol `ondersteunend`* bij een nieuwe persoon.
  - *overschreven.json* in het tabblad Wachtrij: acties zonder effect (met knop naar de selectie) en afwijkingen van jouw
    invoer t.o.v. de andere bronnen.
  - *Beheerinvoer zonder bron*: het wedstrijdformulier meldt het en laat een item met alleen een bron toe
    (correctie "Bron aangevuld bij eerdere invoer"). Zie het punt voor C hieronder.
  - De punten voor F in de sectie van C (amateurduels via de wachtrij, rol ondersteunend en overschreven.json, `duur` en
    `verlenging`, tekst "de datachat verwerkt") en het uitsnijpunt zijn hiermee klaar; C kan ze daar weghalen.
  - Getest met een nagebootste GitHub-API in Chrome; de wachtrij daarna door `verwerk_wachtrij.py`, `build.py`,
    `build_data.py`, `build_stats.py`, `build_week.py`, `build_beelden.py` en `scripts/check.py` (0 fouten): gewijzigd
    duel 1912-03-31 en nieuw duel 1935 kwamen goed in `data.json`; `uitsnede` + `draai` geven `web/b0116-r90-u….jpg`.

- **19-12-2026 – ronde 1 (inventaris, geen wijziging aan het scherm):**
  - De wachtrij `pipeline/beheer/wijzigingen.json` is leeg: alle 17 items zijn verwerkt.
  - C zet bronnen "Dave (beheerder)" nu zonder naam als "beheerder" in `data.json` (`beheer_laag.py`/`verwerk_wachtrij.py`,
    commit c4e4bd0); het wachtrijformaat is niet veranderd. Nagekeken: het beheerscherm stelt "Dave (beheerder)" nergens
    voor als bron en vult het niet in. De naam uit de instellingen (`CFG.naam`) komt alleen in `door` (wachtrij-item,
    logboek van de catalogus) en in het commitbericht; `door` is nodig voor het gezag (`pipeline/gezag.py`). Geen actie voor F.

- **20-12-2026 – opruimen na besluiten Dave:** `beheer/LEESMIJ.md` noemt de site nu `site/` in plaats van `site/claude/`
  (één site); `beheer/beheer.html` verwees niet naar `site/claude/`. `een_bron_velden` blijft in `data.json` en hoeft niet
  via het beheerscherm (besluit Dave 20-12-2026); weggehaald uit Openstaand en Wacht op Dave. Het punt voor E over 104
  beelden in `site/foto/` is achterhaald (alles staat op R2, `site/foto/` is leeg) en is weggehaald.

- **24-12-2026 – voorstellen in de wachtrij** (punt van C, commit e3eb6e3; uitleg in `beheer/LEESMIJ.md`): tabblad Wachtrij heeft een
  filter **Voorstellen** en een melding als er voorstellen zijn; per voorstel datum, aanvangstijd, thuis/uit, tegenstander, uitslag
  (ruststand, toeschouwers, scheidsrechter), meldingen en bron, met knoppen **Goedkeuren** (`status` → `nieuw`, `besluit_dave: true`,
  regel in `samenvatting`) en **Afwijzen** (`status` → `afgewezen` met `reactie` en `verwerkt_op`, zoals `verwerk_wachtrij.py` afwijst;
  het item blijft staan, zodat `oefenduels_invoeren.bekend()` het niet opnieuw voorstelt). Wachtrijformaat niet veranderd. Teksten
  Nederlands: Talen in AFSPRAKEN geldt voor de site, het beheerscherm is niet publiek. Getest met een nagebootste GitHub-API in Chrome
  (Playwright): twee voorstellen, één goedgekeurd en één afgewezen; daarna in een kopie `verwerk_wachtrij.py`: het goedgekeurde duel
  verwerkt met gezag `dave` in `beheer_data.json`, het afgewezen duel herkend als bekend.
  Het punt "F – wachtrij-status `voorstel`" bij C is hiermee klaar; C kan het daar weghalen.

- **28-12-2026 – type E weg** (besluit Dave 28-12-2026, fmt 4): `E` (Europees) uit `TYPES` in `beheer/beheer.html` en uit de telling
  van officiële duels in het tabblad Selectie; de wedstrijdlijst toont bij een duel ook `toernooi` (bijv. "Zomertoernooi (Intertoto)").
  Getest met een nagebootste GitHub-API in Chrome: het scherm laadt `data.json` met fmt 4, alle 12 zomertoernooiduels (1961, 1978) zijn
  te openen; een wijziging (notitie + bron) bij 17-6-1961 gaf een item met alleen `note`, en na `verwerk_wachtrij.py` + `build_data.py`
  in een kopie bleven `c` "V", `soort` "toernooi" en `toernooi` staan. Een bestaand duel stuurt `c`, `soort` en `toernooi` nooit mee.

**Openstaand**
- Het starten van `beheer-bouwen.yml` vanuit het scherm is alleen tegen een nagebootste API getest; de workflow start
  volgens C ook vanzelf bij elke push van `wijzigingen.json`. Bij de eerste echte opslag nakijken.
- Het scherm kan functies van clubmensen (`staff[].rollen`, soort Z/B/S met seizoenen) niet invoeren;
  bij een nieuwe persoon kies je alleen één rol. Pas na besluit van Dave en afstemming met C over een itemsoort in de wachtrij.

**Wacht op Dave**
- Twee eerdere invoeren zonder bron (1982-05-20 FC Volendam, 1972-01-09 MVV Maastricht): openen in Wedstrijden, bron
  invullen, in de wachtrij zetten.
- Moeten `rollen` via het beheerscherm ingevoerd worden? Dat kan pas na afstemming met C (wachtrijformaat).

**Klaar voor andere chat**
- Niets.
