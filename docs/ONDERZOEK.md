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
  - officieel kanaal `@TheOfficialVVVVenlo`: samenvattingen van duels zonder video verwerkt (16-12-2026, `b2678`–`b2733`); nog na te lopen: zoektermen recap/wedstrijd/beker, oudere uploads (2011-2016) en `VVV-Venlo de golde jaore`;
  - `@EredivisieArchiefVVVVenlo`: beide video's gekoppeld (16-12-2026, `b2728`, `b2729`);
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

## Geboortedatums amateurspelers: twijfel en niet gevonden (rol B, 29-12-2026)
Uitkomst van het onderzoek naar 45 spelers zonder geboortedatum. Bij twijfel staan de kandidaten hieronder, niet in de data; Dave beslist.
Links: https://www.openarchieven.nl/ + de code.
- `h-van-de-ven` (H. van de Ven): Henricus Martinus van de Ven (* 18-8-1905 Venlo; rhl:0c8472f1-3e68-c958-03c2-e4ae4f38386d); Hubertus Petronella Maria van de Ven (* 15-1-1906 Venlo; gav:711d0e7f-360c-2786-b4f8-795fdcb96314)
- `de-lauwere` (De Lauwere): Alphons Johannes Hendrikus Antoon de Lauwere (* 13-8-1903 Venlo; rhl:4b7e59be-48d3-48c9-075b-229cf7be1418); Amandus Marie Joseph Alphons de Lauwere (* 17-4-1906 Venlo, † 2-3-1945 Buchenwald; gav:55324a33-4d73-aee1-2455-ba1d05ee6b53, gav:2b436d59-f260-4065-0e0e-7cedb37eabe7)
- `faessen` (Faessen): Hubertus Wilhelmus Henricus Faessen (* 15-12-1889 Venlo; gav:77b69fd3-5e4b-7e6f-d98e-26262967bcba); Hendrik Johannes Faessen (* 13-2-1890 Venlo, † 10-3-1969 Venlo; rhl:163c9115-026f-faf8-68bd-707a793c7652, gav:b8787174-32ff-b241-04a5-940b7a7df1e1); Hendrik Joseph Hubert Marie Faessen (* 11-1-1894 Venlo, † 2-5-1971 Venlo; gav:6a46734c-c626-db69-265a-77584e5cf469, gav:210974f7-3e66-954e-58f0-f4c70577edc0)
- `vullinghs` (Vullinghs): Francis Joannes Leonard Vullinghs (* 7-12-1890 Sevenum, † 21-1-1946 Amsterdam; rhl:45901aea-894c-c076-d477-79736628de85, bhi:372fefef-baeb-cacd-4484-6e51820c4977); Alphons Hendrik Hubert Vullinghs (* 10-11-1892 Sevenum, † 24-11-1969 Horst; rhl:57c20a74-9bf1-66bb-2943-85dae46b69fd, gav:9430e787-25dd-c126-97f9-f7b9a0102ed1)
- `m-van-gasselt` (M. van Gasselt): Antonius Johannes Mathijs van Gasselt (* 13-10-1887 Venlo, † 25-9-1960 Venlo; rhl:4cd820e3-7366-163a-06d0-db9743b02502, rhl:c0d0390d-84a9-ae11-3745-03e7d35ee48e); Jacob Mathijs van Gasselt (* 22-9-1893 Venlo, † 15-5-1964 Venlo; gav:057c51cf-62d7-eb5e-4290-22dcafdf43dc, gav:fb1996e6-0c1c-d270-03bf-be0564931f9c)
- `ramaekers` (P. Ramakers): Petrus Johannes Marie Ramaekers (* ? Venlo, † 14-5-1956 Venlo; rhl:cc7e233d-9f98-b073-f358-ffd901e1e603)
- `peetjens` (Peetjens): Gerard Johan Karel Marie Peetjens (* 27-5-1894 Venlo, † 16-5-1989 Venlo; gav:58c96025-f9c2-759f-873e-376279bfabbe, gav:870993c1-8fbb-a5b1-0cec-e70b6d42463f); Gerard Leo Johan Charles Peetjens (* 25-7-1901 Venlo; rhl:05de1218-f179-7ca0-ccd6-35169819bad2); Guillaume Lambert Gerard Leo Peetjens (* 28-12-1902 Venlo; gav:69de20c3-35a1-b7a7-b1f9-70322a9b4800)
- `a-schmitz` (A. Schmitz): Arnold Gerard Schmitz (* 6-10-1896 Venlo, † 17-1-1973 Venlo; rhl:25a86c3e-913f-0353-cc2b-4dd77187883a, gav:5e3186b8-7dc6-f473-9c4f-afe5377a679d); August Louis Schmitz (* 7-12-1895 Venlo; rhl:3e495f63-f335-9ee9-caaa-b7ad35465520)
- `joe-van-gasselt` (Joe van Gasselt): Joseph Marie van Gasselt (* 3-2-1907 Venlo; rhl:1c2d1341-36d5-fc35-8661-5f7a19488602); Jean Henri Marie Leonardus van Gasselt (* 1-8-1906 Venlo, † 14-5-1989 Venlo; gav:af837ad1-2339-678d-9fda-6041b5aa1037, gav:02221bcf-9ac3-6600-b548-d6e3617581a6)
- `l-kersten` (L. Kersten): Lambert Jan Hendrik Kersten (* 23-1-1895 Venlo; gav:1d92d582-6bc3-6507-1dac-fe89a55c7cdd, hga:80F1273D-A7BD-4BDB-9483-071FDEEE8B93)
- `maquine` (Maquiné): Nicolas Arthur Hubertus Maquiné (* 17-10-1906 Blerick; rhl:9f652f8e-60cb-1493-0e84-6484c629092c); Martinus Michaël Hubertus Antonius Maquiné (* 29-11-1909 Blerick; rhl:1eba3e5e-1fab-2486-7e5c-13235580b7da); Henri Hubert Etienne Victor Maquiné (* 22-6-1897 Schinveld, † 25-7-1966 Venlo; rhl:ac03a9ed-7cff-da52-5661-da6935fdcfb8, gav:6cf3f322-bfb2-37e2-7d46-e095b542835f)
- `martens` (Martens): Jan Arnold Henri Joseph Martens (* 21-9-1900 Venlo; gav:083660bb-8b1b-5945-07a4-f2af62217a20); Jos Martens (* 22-9-1897, † 2-12-1986 Venlo; gav:51890130-27b9-177b-da25-17ef1ceb3299)
- `staal` (Staal): Henri Paul Antoine Staal (* 23-10-1897 Venlo; gav:73ece55e-7f04-48e1-da32-6096c9409dfb); Henri Johan Pierre Staal (* 25-1-1903 Venlo, † 25-11-1964 Venlo; gav:9fabb7be-7b2c-ed5d-7829-1144871a23db, gav:162e06bc-ea58-cb16-23a9-43ac173e9d26)
- `stoot` (Stoot): Joseph Antoon Hubert Stoot (* 11-3-1896 Venlo, † 25-7-1966 Venlo; rhl:7675d864-f186-c2ab-2f00-6706ba413104, bnl:360c318d-9dbc-0ac7-ce1d-cef7dac9b981); Jacobus Albertus Stoot (* 12-5-1902 Venlo, † 1-1-1970 Venlo; rhl:7b70f864-d0e9-d567-3e09-05701b28fce3, gav:d3cf3127-1fd3-5a6a-6f70-4b8ec7c35b03)
- `toebosch` (Toebosch): Mathieu Alphons Willem Toebosch (* 23-11-1889 Venlo, † 7-1-1958 Venlo; gav:0c388858-71bf-27d0-c0fd-841af4634721, gav:f12df82a-97c3-610c-46a4-8068cec5be64); Antoine Andreas Alphonsus Toebosch (* 24-8-1886 Venlo; gav:44b8dc7a-4d72-2bd0-3e3a-80a8695feca6); Wilhelm Gerard Hubert Toebosch (* 28-11-1886 Venlo; rhl:6eda9ecb-6c45-40c8-fcba-8a22c580f081); Gerard Henri Herbert Toebosch (* 10-4-1895 Venlo; rhl:5f3ddb67-940d-0be0-9af8-92d10df95297); Hubert Gerard Everard Toebosch (* 15-5-1895 Venlo; rhl:59145780-8f4b-4a07-f6bb-b22889a16613); Pierre Hubert Alphons Toebosch (* 26-4-1883 Venlo, † 20-10-1958 Venlo; gav:a52fbc31-bce7-0bd4-b108-a44357ad337a, gav:690d73aa-b605-1936-931d-6e7fa2a1cbd2)
- Niet gevonden (geen kandidaat in de akten): `mansvelders`, `c-schluter`, `heidens`, `vink`, `luther`, `meijer`, `soetekouw`, `v-d-water`, `broossens`, `sjerp`, `tieleman`. Sporen: Heidens kwam uit Hamborn (gezinskaarten Venlo, Stadtarchiv Duisburg); Soetekouw en Sjerp waren waarschijnlijk militairen in garnizoen (militieregisters, stamboeken Nationaal Archief).
- Vervolg: de scan van de Rotterdamse geboorteakte van Wim Klarenbeek (index 20-12-1903, gezinskaart en bidprentje 20-11-1903) en de
  overlijdensakte van Petrus Johannes Marie Ramaekers (1956, leeftijd) kunnen uitsluitsel geven.

## VVV 1903 – juli 1910: krantenonderzoek (rol B, 1-1-2027)
Ingevoerd uit Delpher (Limburger Koerier, (Nieuwe) Venlosche Courant, Venloosch Nieuwsblad, De Zuid-Willemsvaart, Het Sportblad): spelers
uit verslagen en bondsberichten, ruststanden, scoreverloop en scheidsrechters, vier nieuwe duels en twee gestaakte duels (zie STATUS B).
Nog open:
- duels zonder uitslag: Hilden 2-12-1906 (verloren), Krefeld 19-5-1907 en 12-9-1909, M'gladbach 13-2-1910 (gestaakt), en de alleen
  aangekondigde duels; VVV – Quick 10-2 (10-5-1908) en het gecombineerde elftal tegen Geldern (15-8-1909): niet zeker het eerste elftal;
- tegenspraken: 13-9-1908 (4-1 of 5-1), 8-8-1909 (3-2 of 4-2), plaats 3-5-1908, rust 28-11-1909 (2-0 of 2-1);
- de stand 1906-07 na het ongeldig verklaarde Helmond 2 – Sparta (overgespeeld op 24-3-1907?) en Sparta – Helmond 2;
- 1908-09: VVV deed niet mee aan de competitie van de LVB (1e klasse Zuid zonder VVV: Limburger Koerier 20-4-1909; De Courant
  21-1-1909: de bond wilde VVV en Quick er nog bij hebben).
Niet doorzocht: de Duitse kranten op zeitpunkt.nrw (vanuit de pipeline niet bereikbaar; de uitslagen 13-3-1910 en 31-7-1910 daaruit
zijn niet door ons nagelezen), De Nieuwe Koerier en de Maas- en Roerbode (archieven.nl), de andere Roermondse kranten, de beeldbank
en de archieven van het Gemeentearchief Venlo, en de gedenkboeken van 1923, 1928, 1933 en 1953 (niet digitaal).

## LVB 1e klasse 1910-11: eindstand (rol B, 1-1-2027)
27 van de 30 duels zijn bekend (`pipeline/amateur/lvb_1910_11.json`, `berekende_stand` en `open_duels`). Open: Patronaat – Wilhelmina,
Wilhelmina – HBS, Concordia – HBS, en het gevolg van het toegewezen protest bij Wilhelmina – VVV (13-11-1910). Delpher, Het Sportblad
en De Nieuwe Koerier (archieven.nl) zijn doorzocht. Bronnen op papier die nog kunnen helpen:
- *Sport en Spel*, officieel orgaan van den Limburgschen Voetbalbond (december 1910 – 1912): de officiële mededelingen, niet in Delpher;
- Jubileumboek 1908-1928 van de Limburgsche Voetbal-Bond;
- Theo Vaessen, *Driekwart eeuw voetbal in bronsgroen* (1983).

