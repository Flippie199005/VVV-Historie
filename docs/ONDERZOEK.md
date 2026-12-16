# Onderzoeksagenda

Lopende onderzoeken voor de historiesite. Regel voor alles: alleen opnemen als **twee
onafhankelijke bronnen** het bevestigen; verschillen noteren. Claude werkt deze lijst af en
houdt de status bij.

| # | Onderwerp | Wat | Bronnen (minstens twee) | Waar het komt | Status |
|---|---|---|---|---|---|
| 1 | Ontbrekende opstellingen | 8 officiële duels zonder opstelling (1967-68: 2, 1977-78: 6) | Delpher (Limburgsch Dagblad / Nieuwe Venlosche Courant), voetbal.com, clubarchief | `lu` | open |
| 2 | Doelpunten per minuut | 189 officiële duels met doelpunten maar zonder scoreverloop | Delpher, Transfermarkt, voetbal.com | `ev` | open |
| 3 | Toeschouwers | 120 officiële duels zonder publieksaantal | Transfermarkt, Delpher, voetbal.com | `a` | open |
| 4 | Scheidsrechters | 245 officiële duels zonder scheidsrechter | Transfermarkt, Delpher | `rf` | open |
| 5 | Stadion per wedstrijd | thuis: De Kraal → De Koel (sponsornamen); uit: stadion tegenstander op dat moment. **Let op:** Transfermarkt noemt ook bij 1954 al "Seacon Stadion – De Koel"; voor oude duels dus niet bruikbaar | Delpher, clubhistorie, stadionhistorie tegenstanders, Transfermarkt (recent) | `st`, `stadions` | open |
| 6 | Clubnamen | officiële naam per periode (VVV, FC VVV, VVV-Venlo) met datum van wijziging. Het veld `k` is hiervoor **niet** bruikbaar | clubarchief, Delpher, KNVB | `clubnamen` | ✅ klaar (pipeline/clubnamen.json): 1903 VVV (oprichting 07-02-1903 bevestigd in Delpher: jubileumartikelen 1923, 1928, 1943 en 1953 met eerste bestuur en oprichters; veld `oprichting`; volledige pagina-data in `pipeline/oprichting.json` → `data.json` `oprichting`: oprichters, eerste bestuur, verhaal, tijdlijn en jubilea 1913-1953 met jubileumwedstrijden) · 1954 kort SC VVV '03 · 1966 FC VVV · 1985 VVV · 2003 VVV-Venlo. Open: rol van de Venlose club 'Concordia' (1904, 'de V. V. V. Concordia') als mogelijke voorloper; exacte datum 1985 (voetbalarchieven.nl zegt 1986) en exacte datum 2003 |
| 7 | Clublogo per seizoen | welk logo in welk seizoen; beelden via de beeldbank | clubarchief, teamfoto's/posters (logo op shirt), programmaboekjes | `beelden.json` (rol clublogo) | structuur klaar; wacht op logobestanden |
| 8 | Sponsors en tenues | shirtsponsor en kledingmerk per seizoen (bijv. Centurion Akku, JPJ, Trans Nova) | teamfoto's in de beeldbank, Delpher, clubarchief | `seizoensinfo` | voorlopig niet (besluit Dave 14-12-2026) |
| 9 | Komst en vertrek | per speler van welke club hij kwam en waar hij heen ging | Transfermarkt, voetbal.com, Delpher, Wikipedia | `van`, `naar` | open |
| 10 | Spelers op teamfoto's | wie staat waar op elke selectiefoto. Gedaan: 1970-71, 1971-72, 1980-81, 1981-82 (66 koppelingen, met `pipeline/koppel_teamfoto.py`). Nog onzeker: "J. Simons" (Jos of Jan?), "A. Burhenne" en "S. Jacobs" 1970-71 (Don Burhenne / Ves Jacobs?), reserve-doelman Teeuwen 1971-72, verzorger J. van Dijk en masseur Ton van Veggel (staan niet in de data) | namen op de poster zelf, bijschrift Dave, krant; daarna controle tegen selectie/opstellingen van dat seizoen | koppelingen met `positie` | bezig |
| 12 | Amateurtijd 1903–1954 | wedstrijden, opstellingen en doelpuntenmakers van vóór het betaald voetbal; opslag met `tp: "A"` | Delpher (Venlosche Courant, Limburger Koerier), clubarchief | `matches` met `tp`; brondata in `pipeline/amateur/wedstrijden.json` | bezig: 362 duels op de site (05-12-2026). Bron erbij: voetbalarchieven.nl (ruwe overname `pipeline/amateur/voetbalarchieven.json`, verwerkt met `scripts/merge_voetbalarchieven.py`). Alle competitieduels 1945-1954 hebben nu een datum (RSSSF + voetbalarchieven = twee bronnen), 146 met scoreverloop en doelpuntenmakers (achternamen zoals de bron ze geeft, niet gekoppeld aan spelers); het gestaakte VVV–Brabantia (03-02-1946) is toegevoegd. Nieuw (één bron): alle 128 duels in de 1e klasse Zuid 1913-14 t/m 1921-22 (datum + uitslag) en 37 KNVB-bekerduels 1912-1950. Eindstanden 1911-12 t/m 1953-54 staan onder `standen` en gaan als `tables` mee; seizoenstotalen van VVV kloppen met de duels in alle seizoenen met een volledige lijst. Eindstanden 1937-38 (14-2-2, 30 pt) en 1938-39 (13-2-3, 28 pt) bevestigd met krantenstanden (De Zuid-Willemsvaart 02-05-1938; o.a. Limburgsch Dagblad 13-03-1939); het overzicht in het Dagblad voor Noord-Limburg van 20-04-1953 verwisselt die twee seizoenen. Afwijking: BVV–VVV 1952-53 – voetbalarchieven zegt 05-10-1952 (dezelfde dag als VVV–Juliana), wij houden 12-10-1952 aan. Open: competitieduels 2e klasse 1911-13, 1914-15 en 1922-1944 (alleen standen bekend), datum bekerduels VVV–Stein 1935-36 en VVV–Waubachse Boys 1949-50, uitslag van gelijke bekerduels (replay/loting), promotie-/degradatieduels zonder datum (1914, 1923, 1925 – Middelburg–VVV 05-04 en VVV–Middelburg 03-05-1925 nu gevonden, duels tegen Alliance en Roermond nog open, VVV–Philips 1924 (Polygoon) zonder datum, 1927, 1933, 1942, 1944), opstellingen. Bron: Delpher. Eén bron is voor de amateurtijd voldoende |
| 13 | Najaar 1954 | Sportclub Venlo '54 (NBVB): 11 competitieduels + oefenduel 14-08-1954 opgenomen (uitslagen 3+ bronnen, opstellingen alleen nl.wikipedia). Nog open: (a) opstellingen Sportclub Venlo '54 bevestigen met een tweede bron (Delpher); (b) Wikipedia is intern niet consistent: de opstellingen per wedstrijd geven andere aantallen dan de selectietabel (bijv. Gubbels 11 vs 9, Hovens 7 vs 5, Schreurs 3 vs 5); venlonaren.net volgt de selectietabel. Doelpuntenmakers: 31-10 Lamberts (RSSSF + venlonaren) aangehouden, 7-11 Akkermans (Wikipedia + venlonaren; RSSSF: Van den Hurk); (c) KNVB najaar 1954 (Eerste Klasse C, afgebroken) toegevoegd met uitslagen; nog zonder opstellingen/doelpuntenmakers per wedstrijd (Delpher); (d) Zilveren Bal 1954 toegevoegd (krantenknipsels Dave + Wikipedia; voorronde tegen SC Enschede alleen Wikipedia); oefenduels VVV 31-7 en 8-8-1954 nog verifiëren | Delpher, Transfermarkt | `matches` | bezig |
| 14 | Strafschoppenseries | verloop (nemers, benut/gemist, wie begon) van de 15 series zonder verloop: 1963, 1975, 1980, 1982, 1991, 1992 (2×), 1996, 2000, 2008, 2009, 2012, 2014, 2019, 2021 | krantenverslagen (Delpher), NOS, VI, ESPN | `pipeline/strafschoppen.json` → `matches[].pv` | bezig: 2023 Almere (ESPN + NOS/VI) ingevuld |
| 15 | Zilveren Bal | jaarlijks toernooi op het Sparta-kasteel in Rotterdam; 1954 gewonnen (opgenomen). Een aankondigingsknipsel noemt speeldagen 16, 23 en 30 augustus en een deelnemerslijst zonder DOS – dat waren zondagen in 1953, niet in 1954 (toen 15/22/29). Uitzoeken of het knipsel uit 1953 komt en of VVV ook andere jaren meedeed | Delpher, knipsels Dave | `matches` (`soort: toernooi`) | open |
| 16 | Beeldbank Gemeentearchief Venlo | 292 VVV-foto's geïnventariseerd (vooral fotoarchief Dagblad voor Noord-Limburg 1946-1982, met exacte datums); circa 40 wedstrijden te koppelen, zie `docs/GEMEENTEARCHIEF.md`. Open: (a) rechten geregeld (niet-commercieel, met bronvermelding; besluit Dave 06-12-2026), 263 foto's geselecteerd en opgehaald; (b) duels die niet in onze data staan: VVV–Southall 10-06-1946, VVV–Borussia 08-08-1954, VVV–HVC 09-01-1955, VVV–Enschede 18-11-1956 (gestaakt), VVV–BVV 17-03-1957 – tweede bron zoeken; (c) datumverschillen archief/data: PSV 08-03-1948 (wij 07-03), Juliana 04-10-1952 (wij 05-10), Eindhoven 07-01-1957 (wij 27-01), NAC/huldiging Nass 08-10-1959 (wij 08-11); (d) NOAD 21-10-1951: archief zegt thuis in De Kraal, onze data uit | collecties.venlo.nl | `site/beelden.json` | bezig |
| 11 | Trainersperiodes | Trainer van VVV tussen het vertrek van Tom Davis (begin 1948) en de zomer van 1948: vermoedelijk Toon van Beek (verwachting Dave). Jan Morsing (hoofdtrainer 1980-81 volgens VI-poster) heeft in de data geen seizoenen; trainerslijst per seizoen nalopen | clubarchief, Delpher, VI | `staff[].s` | open |

## Berekend (geen onderzoek nodig) – `site/stats.json`
- debuut, afscheid en eerste doelpunt per speler
- resultaten per trainer
- aantal VVV-wedstrijden per scheidsrechter, met resultaten
- tijdlijn uit seizoenen, uitslagen en records

## Werkwijze per onderwerp
1. Bronnen verzamelen, per wedstrijd/seizoen/speler vastleggen in `pipeline/` (bronbestand per onderwerp).
2. Alleen waarden die twee bronnen bevestigen gaan naar de export; afwijkingen in een notitie.
3. `docs/DATAMODEL.md` bijwerken zodra een gepland veld echt gevuld wordt.

Werklijst per seizoen: `docs/SEIZOENSTATUS.md` (gegenereerd door `pipeline/build_seizoenstatus.py`, draait mee met `build_controle.py`). Seizoenen worden één voor één afgewerkt, meeste winst eerst; betaald voetbal gaat voor amateur.
Wikipedia (workflow `bronnen-ophalen.yml`, `pipeline/wikipedia.py`) ligt veld voor veld over 2753 wedstrijden; de afwijkingen staan in `docs/CONTROLE.md` onder 'Bronnen die afwijken van de site' en moeten per seizoen worden nagelopen.
RSSSF als tweede bron voor competitie-uitslagen (`pipeline/rsssf.py`, pagina's via de workflow `bronnen-ophalen.yml`): 2454 duels bevestigd, geen verschillen. Nog zonder RSSSF-wedstrijdlijst: de eerste divisie 2004-05 t/m 2025-26 op een paar seizoenen na (RSSSF geeft daar alleen de eindstand) en 2026-27.

## 'Van Gijs tot Mikan' (1980) p. 110-111: contractspelers en trainers 1954-1981
Bron: `pipeline/boeken/contractspelers_trainers_1954-1981.json` (één bron, alleen ter controle). Boek 'Van Gijs tot Mikan' (eerste druk november 1980; 1980-81 was toen het lopende seizoen). Niet te verwarren met het jubileumboek 75 jaar V.V.V. '03 (1978).

Contractspelers 1954-55 t/m 1970-71: 92 van de 119 kloppen met het seizoen van hun eerste officiële duel in de data. Open:
- Niet in de data (geen officieel duel): Hay Steegh (1954-55), Piet Engelen (1955-56), Otto de Klein (1956-57), Paul Kogeldans (1957-58), Henk van Leunen en Adriaan Mol (1960-61), Ronny van Zeist (1963-64), Wil Houwers en Piet Hesen (1968-69), Klaus Hardt (1969-70). Nagaan of ze alleen oefenduels speelden.
- Al eerder in de data dan het contractjaar (speelden eerst als amateur): Jan van der Meij en Frans de Bruin (1956-57), Gerard van Tankeren (1954-55), Graham Edwards (1959-60), Jan Teeuwen (1961-62), Wiel van Elderen en Werner Linssen (1962-63), Jan van 't Hek en Don Burhenne (1963-64), Hay Gaal (1965-66).
- Later in de data dan het contractjaar: Harry Crompvoets en Wiel Teeuwen (1961-62), Victor Janssen (1961-62), Karel Faasen (1964-65; boek: Faassen), Jan Gitmans (1965-66), Piet Kowcz (1967-68).
- Schrijfwijze: boek Willy van Elderen / data Wiel van Elderen; boek Harrie Crompvoets / data Harry Crompvoets; Cocky Cordang (1963-64) is een andere speler dan Jacky Cordang (1955-56) en staat nog niet in de data.
- Herkomst (vorige club) per speler staat in het boek; voor de site is een tweede bron nodig.

Trainers: komt overeen met de data (wissels 16-9-1961, 30-4-1963, 16-11-1969, 14-12-1969, 23-2-1979). Verschillen:
- 1959-60: boek alleen Willy Kment; data Josef Horesj vanaf 6-3-1960.
- 1968-69: boek Bas Paauwe trainer en Theo Breukers manager; data heeft Breukers ook als trainer in 1968-69.
- 1977-78: boek alleen Rob Baan; data Jan Reker op 6-5-1978. De seizoensgids 1977-78 (krant, via Dave) noemt als trainers R. Baan en J. Reker: Reker zat dat seizoen in de technische staf, wat de invalbeurt op 6-5-1978 aannemelijk maakt.
- Managers: boek Harrie van Dreumel (1971-72) ontbreekt in de data; Huub van Aken volgens het boek vanaf 1976-77, data vanaf 1974-75; Theo Breukers manager 1968-69.

## Seizoensgids 1977-78 (krant, via Dave)
Lijst contractspelers FC VVV met woonplaats en geboortedatum. Alle 17 geboortedata kloppen met de data (tweede bron). Schrijfwijze in de gids: P. Francken (data Peter Franken), A. v. Oostrom (data André Oostrom), K. Rettkowski (data Kurt Rettkowski), E. Sobczak (data Eddy Sobczak). Jos Klingen had een contract maar speelde in 1977-78 geen officieel duel. Henk Janssen, Frans Nijssen, Willy Bothmer, Huib Janssen, Harrie Wolter en Ton Gubbels speelden wel maar staan niet in de gids (jeugd/amateurs of later gekomen). De plaatsen in de gids zijn woonplaatsen, geen geboorteplaatsen.

## Openstaand werk (stand 10-12-2026, voor een nieuwe chat)
- YouTube-kanalen nalopen op samenvattingen; alleen toevoegen bij duels zonder ESPN- of KKD-samenvatting (zie de bronnen in `pipeline/beelden/catalogus.json`):
  - officieel kanaal `@TheOfficialVVVVenlo`: samenvattingen van duels zonder video verwerkt (16-12-2026, `b2678`–`b2727`); nog na te lopen: zoektermen recap/wedstrijd/beker, oudere uploads (2011-2016) en `VVV-Venlo de golde jaore`;
  - `@EredivisieArchiefVVVVenlo`: AHHwCfD4B4A (VVV–Feyenoord 22-1-2012) en 9kYkWyBp8i8 (VVV–SC Cambuur 13-5-2012) nog toevoegen;
  - daarna mogelijk `VVV-Venlo de golde jaore`, Eredivisie, KNVB Beker, L1.
- Wikipedia-verschillen per seizoen nalopen (werkwijze zoals 2007-08: voetbal.com/Transfermarkt/ESPN erbij, uitkomst als `beoordeling` in `pipeline/wedstrijd_bronnen.json`).
- Periodetitels: per seizoen in `labels` nagaan welke periode het was (`pipeline/periodetitels.json`, nu alleen 1982-83).
- Verzoeken #7–#10 in `docs/VERZOEKEN.md` liggen bij de ontwerpkant.
- Open vragen: naam Ton van den Hurk (bronnen schrijven 'van der Hurk'); wissel Heger–Driessen bij Ajax–VVV 28-11-1954; toeschouwers Excelsior–VVV 26-9-2007 en VVV–Heracles 27-1-2008; spellingen Francken/Oostrom/Rettkowski/Sobczak (seizoensgids 1977-78).
- Promotie 1944 / oorlogsjaren (stand 14-12-2026, Delpher-SRU was niet bereikbaar):
  - datum VVV–TSC 4-1 (nu 2-4-1944, afgeleid; 10-4 tweede paasdag is ook mogelijk) en VVV–Sittardsche Boys 2-2 (28 of 29-5-1944, pinksterweekend) in een krant of knipsel bevestigen;
  - TSC–VVV 2-4-1944 en Limburgia–VVV 2-3 (6-5-1944) hebben alleen RSSSF als bron (`een_bron`): tweede bron zoeken;
  - Delpher-sleutels en krantentekst van de 8 groepsduels controleren zodra Delpher bereikbaar is;
  - VVV–Kolping SDW 1943-44 (thuis, volgens de eindstand 11-0) ontbreekt nog;
  - 4-11-1945 VVV–Roermond 0-2: venlonaren.net noemt het vriendschappelijk, RSSSF en voetbalarchieven.nl competitie; Dave's boeken/knipsels kunnen dit beslechten.
- Promotiecompetitie 1942: data en speelplaatsen van groep A, Maurits–Bleijerheide en de finale Helmond–Maurits (alleen RSSSF); exacte krantnaam en pagina van het knipsel van 8-4-1942 ("V.V.V. kampioen") bevestigen.
