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
| 6 | Clubnamen | officiële naam per periode (VVV, FC VVV, VVV-Venlo) met datum van wijziging. Het veld `k` is hiervoor **niet** bruikbaar | clubarchief, Delpher, KNVB | `clubnamen` | ✅ klaar (pipeline/clubnamen.json): 1903 VVV · 1954 kort SC VVV '03 · 1966 FC VVV · 1985 VVV · 2003 VVV-Venlo. Open: exacte datum 1985 (voetbalarchieven.nl zegt 1986) en exacte datum 2003 |
| 7 | Clublogo per seizoen | welk logo in welk seizoen; beelden via de beeldbank | clubarchief, teamfoto's/posters (logo op shirt), programmaboekjes | `beelden.json` (rol clublogo) | structuur klaar; wacht op logobestanden |
| 8 | Sponsors en tenues | shirtsponsor en kledingmerk per seizoen (bijv. Centurion Akku, JPJ, Trans Nova) | teamfoto's in de beeldbank, Delpher, clubarchief | `seizoensinfo` | open |
| 9 | Komst en vertrek | per speler van welke club hij kwam en waar hij heen ging | Transfermarkt, voetbal.com, Delpher, Wikipedia | `van`, `naar` | open |
| 10 | Spelers op teamfoto's | wie staat waar op elke selectiefoto. Gedaan: 1970-71, 1971-72, 1980-81, 1981-82 (66 koppelingen, met `pipeline/koppel_teamfoto.py`). Nog onzeker: "J. Simons" (Jos of Jan?), "A. Burhenne" en "S. Jacobs" 1970-71 (Don Burhenne / Ves Jacobs?), reserve-doelman Teeuwen 1971-72, verzorger J. van Dijk en masseur Ton van Veggel (staan niet in de data) | namen op de poster zelf, bijschrift Dave, krant; daarna controle tegen selectie/opstellingen van dat seizoen | koppelingen met `positie` | bezig |
| 12 | Amateurtijd 1903–1954 | wedstrijden, opstellingen en doelpuntenmakers van vóór het betaald voetbal; opslag met `tp: "A"` | Delpher (Venlosche Courant, Limburger Koerier), clubarchief | `matches` met `tp`; brondata in `pipeline/amateur/wedstrijden.json` | bezig: 110 duels op de site (1905 + 18 uit 1949-50 + 66 uit 1950-53 + 25 uit 1953-54). Alle competitie-uitslagen 1945-1954 staan in de brondata (RSSSF-kruistabellen, seizoenstotalen gecontroleerd); 1945-46 t/m 1948-49 (79 duels) missen nog datums – worldfootball blokkeert die seizoenen, dus Delpher. 1953-54 (1e Klasse C, 4e plaats, 13-10-3, 57-39) is compleet op VVV–Emma na (7e ronde, datum onbekend). Van 1950-51, 1951-52 en 1952-53 zijn alle 74 competitie-uitslagen bekend (RSSSF-kruistabellen; doelsaldi kloppen met de eindstanden) en 66 gedateerd via worldfootball.net (score per ronde gecontroleerd). Nog zonder datum (worldfootball-ronde geblokkeerd): 1950-51 VVV–Sittardia, VVV–MVV, Bleijerheide–VVV, VVV–Brabantia (rondes 1, 6, 8, 22); 1951-52 NEC–VVV en HBS–VVV (rondes 10, 18); 1952-53 VVV–SVV en Brabantia–VVV (rondes 1, 7) – via Delpher aanvullen. Volgende: datums 1945-49 en vóór 1945 via Delpher. Vóór 1945: Delpher. Eén bron is voor de amateurtijd voldoende |
| 13 | Najaar 1954 | Sportclub Venlo '54 (NBVB): 11 competitieduels + oefenduel 14-08-1954 opgenomen (uitslagen 3+ bronnen, opstellingen alleen nl.wikipedia). Nog open: (a) opstellingen Sportclub Venlo '54 bevestigen met een tweede bron (Delpher); (b) Wikipedia is intern niet consistent: de opstellingen per wedstrijd geven andere aantallen dan de selectietabel (bijv. Gubbels 11 vs 9, Hovens 7 vs 5, Schreurs 3 vs 5); venlonaren.net volgt de selectietabel. Doelpuntenmakers: 31-10 Lamberts (RSSSF + venlonaren) aangehouden, 7-11 Akkermans (Wikipedia + venlonaren; RSSSF: Van den Hurk); (c) KNVB najaar 1954 (Eerste Klasse C, afgebroken) toegevoegd met uitslagen; nog zonder opstellingen/doelpuntenmakers per wedstrijd (Delpher); (d) Zilveren Bal 1954 toegevoegd (krantenknipsels Dave + Wikipedia; voorronde tegen SC Enschede alleen Wikipedia); oefenduels VVV 31-7 en 8-8-1954 nog verifiëren | Delpher, Transfermarkt | `matches` | bezig |
| 14 | Strafschoppenseries | verloop (nemers, benut/gemist, wie begon) van de 15 series zonder verloop: 1963, 1975, 1980, 1982, 1991, 1992 (2×), 1996, 2000, 2008, 2009, 2012, 2014, 2019, 2021 | krantenverslagen (Delpher), NOS, VI, ESPN | `pipeline/strafschoppen.json` → `matches[].pv` | bezig: 2023 Almere (ESPN + NOS/VI) ingevuld |
| 15 | Zilveren Bal | jaarlijks toernooi op het Sparta-kasteel in Rotterdam; 1954 gewonnen (opgenomen). Een aankondigingsknipsel noemt speeldagen 16, 23 en 30 augustus en een deelnemerslijst zonder DOS – dat waren zondagen in 1953, niet in 1954 (toen 15/22/29). Uitzoeken of het knipsel uit 1953 komt en of VVV ook andere jaren meedeed | Delpher, knipsels Dave | `matches` (`soort: toernooi`) | open |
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
