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
| 12 | Amateurtijd 1903–1954 | wedstrijden, opstellingen en doelpuntenmakers van vóór het betaald voetbal; opslag met `tp: "A"` | Delpher (Venlosche Courant, Limburger Koerier), clubarchief | `matches` met `tp`; brondata in `pipeline/amateur/wedstrijden.json` | gestart: 1 duel op de site (Wilhelmina Roermond – VVV 1-3, dec. 1905). Eén bron is voor de amateurtijd voldoende |
| 13 | Najaar 1954 | 9 competitieduels 5 sep – 14 nov 1954 (o.a. RBC, PSV, NAC) staan bij Transfermarkt maar niet in de data | Dave heeft dit uitgezocht; komt erop terug | `matches` | wacht op Dave |
| 11 | Trainersperiodes | Jan Morsing (hoofdtrainer 1980-81 volgens VI-poster) heeft in de data geen seizoenen; trainerslijst per seizoen nalopen | clubarchief, Delpher, VI | `staff[].s` | open |

## Berekend (geen onderzoek nodig) – `site/stats.json`
- debuut, afscheid en eerste doelpunt per speler
- resultaten per trainer
- aantal VVV-wedstrijden per scheidsrechter, met resultaten
- tijdlijn uit seizoenen, uitslagen en records

## Werkwijze per onderwerp
1. Bronnen verzamelen, per wedstrijd/seizoen/speler vastleggen in `pipeline/` (bronbestand per onderwerp).
2. Alleen waarden die twee bronnen bevestigen gaan naar de export; afwijkingen in een notitie.
3. `docs/DATAMODEL.md` bijwerken zodra een gepland veld echt gevuld wordt.
