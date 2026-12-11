# Gemeentearchief Venlo – beeldbank (inventaris)

Onderzocht op 06-12-2026. Zoekingang: <https://collecties.venlo.nl/zoeken.php>, groep *Beelddocumenten*
(Deventit Atlantis, achter een Cloudflare-controle). Een record opent met
`https://collecties.venlo.nl/detail.php?id=<id>`. De tweede code is het inventarisnummer van het archief.

**Rechten:** auteursrechtelijk beschermd; na overleg met de gemeente mogen we ze gebruiken zolang de site niet
commercieel is en het Gemeentearchief Venlo als bron wordt vermeld (besluit Dave 06-12-2026). Publiek is via IIIF
alleen een klein formaat beschikbaar (meestal ca. 420 px breed bij de Dagblad-negatieven); grotere bestanden zijn
te bestellen. Selectie: `pipeline/beelden/gemeentearchief.tsv` (263 foto's) → `scripts/gemeentearchief_lijst.py` →
`gemeentearchief.json` → workflow "Archieffoto's ophalen" (archief gemeentearchief-venlo) (`pipeline/gav_fotos.py`).

**Omvang:** we hebben gezocht op VVV, voetbal, voetballer, voetbalclub, De Kraal, De Koel, Sportclub, Klaassens en
Venlose Voetbal. Dat gaf 546 unieke records. Daarvan gaan er 292 over VVV of de clubomgeving; de rest gaat over het
VVV-toeristenkantoor of over andere clubs. Verreweg de grootste bron is het fotoarchief van het *Dagblad voor
Noord-Limburg* (inventarisnummers `10_…`), met exacte datums van 1946 tot 1982.

## Te koppelen aan wedstrijden in onze data

| datum foto | wedstrijd | records (id) |
|---|---|---|
| 1946-02-03 | VVV – Brabantia 1-3 (gestaakt wegens regen) | 888873 |
| 1946 | VVV – UVV | 890041, 890087 |
| 1946 | elftal voor VVV – Willem II | 1134547 |
| 1947-09-28 | VVV – NOAD 0-1 | 1004046, 1004076 |
| 1948-03-08 (onze datum 03-07) | VVV – PSV 0-1, doel Herman Teeuwen | 1156414, 1156539 |
| 1949-10-02 | VVV – Limburgia 1-1, elftal met namen | 1077520, 1077548, 1077575, 1077593, 1077620, 1077639 |
| 1949 | VVV – Chevremont | 1097233 |
| 1951-01-28 | VVV – Limburgia 2-1 | 1296356 |
| 1951-03-18 | VVV – Emma (Treebeek) 3-3 (kopbal Nass, Klaassens) | 1325182 |
| 1951 | VVV – PSV | 1412351 |
| 1951-10-14 | VVV – Sparta 3-0 | 1423478 |
| 1951-10-21 | NOAD (archief: "VVV – NOAD in De Kraal"; onze data: uitwedstrijd 2-1) **controleren** | 1423563, 1423591, 1423605 (Teeuwen), 1423619 (Nass), 1423633 |
| 1951-10-28 | VVV – Emma (Dordrecht) 3-1 | 1436439, 1436478 (+ portretten Lommen 1436728, Klaassens 1436743) |
| 1951-12-09 | VVV – Maurits 0-2 | 1733788, 1733810 |
| 1951-12-23 | VVV – Brabantia 4-1 | 1737587 |
| 1952-02-10 | VVV – PSV 0-0 (sneeuw) | 1737923, 1737950, 1737970, 1738004, 1738021 |
| 1952-10-04 (onze datum 10-05) | VVV – Juliana 0-0 | 2598204 |
| 1956-01-22 | VVV – Limburgia 1-0 | 2863308 |
| 1956-09-23 | VVV – MVV 1-3 | 2971590 |
| 1956-10-07 | VVV – Elinkwijk 2-1 | 2972130 |
| 1956-12-26 | VVV – SC Enschede 0-1 | 2973390 |
| 1957-01-07 (onze datum 01-27) | elftal voor VVV – Eindhoven | 2974267 |
| 1957-02-10 | VVV – Rapid JC 2-1 (Piet Gubbels) | 2974159, 2974171 |
| 1957-02-24 | VVV – Feyenoord 2-2 | 2974471, 2974495 |
| 1957-04-30 | Noord-Limburgs elftal – VVV (50 jaar Sportclub Irene, Tegelen) | 650951 |
| 1957-06-02 | VVV – Sparta 2-1 (ook publiek) | 2874571, 2874586 |
| 1959-08-23 | VVV – SC Enschede 3-2 | 3024322, 3024349 |
| 1959-09-06 | VVV – Feyenoord 1-1 (10.000 toeschouwers; Sleven en Kerkum gewond) | 3024519 |
| 1959-10-08 (onze datum 11-08) | huldiging Gijs Nass, 600 wedstrijden, voor VVV – NAC | 3057376 |
| 1960-04-01 | vertrek naar Engeland (5 april Blackburn, 6 april Blackpool) | 3085439 |
| 1960-05-15 | VVV – DOS 3-2 (3500 toeschouwers) | 3151130 |
| 1960-06-06 | VVV – Cruzeiro 2-3 (2000 toeschouwers) | 3172891 |
| 1961-07-22 | afscheid Gijs Nass voor VVV – Grenchen (Intertoto), door voorzitter Dr. Tjen | 3050530 |
| 1967-07-29 | afscheid Jan Klaassens, 50e minuut VVV – PSV (5000 toeschouwers) | 3326112, 3326227, 3326277 |
| 1969-08-17 | VVV – ZFC 1-0 (4000 toeschouwers) | 3358810 |
| 1972-03-19 | eerste wedstrijd in De Koel, VVV – Cambuur 1-1 (alleen genoemd) | 3414686 |
| 1974-08-04 | VVV – Leicester City 1-3 | 3664246 |
| 1976-08 | VVV – FC Barcelona (Cruijff) | 4047601, 4047739, 4047818 |
| 1982 | VVV – Heerenveen (John Taihutu) | 9128519, 9128633 |

## Duels die (nog) niet in onze data staan
- **1946-06-10 (Pinkstermaandag) VVV – Southall** (Engeland). Burgemeester Berger verricht de aftrap; afscheid van Jan Idink. Records 940408, 940674, 940772, 941144, 941223.
- **1954-08-08 VVV – Borussia** in De Kraal. Record 2789509.
- **1955-01-09 VVV – HVC**: elftalfoto. Record 2813173.
- **1956-11-18 VVV – Enschede**: de politie regelt het verkeer. Record 2973078/2973090. Dit is het gestaakte duel dat al op de lijst open punten staat; het archief bevestigt dat de wedstrijd die dag is begonnen.
- **1957-03-17 VVV – BVV** in De Kraal. Record 2974987.

Om deze duels op te nemen is nog een tweede bron nodig (Delpher).

## Elftal- en portretfoto's (koppelen aan seizoen of persoon)
- Elftal **1911–1913** (poststempel 31-05-1913), met namen: 633451. Afscheid Wielke Dielen 1920: 2050412. Afscheid J. Tilmans 1928: 634679.
- Seizoen **1943-44** met namen: 633542. Elftal **1958-59** (ANP, Esso-reclamefoto) met namen: 172866.
- Seizoen **1976-77** (Rob Baan) met namen: 3982614. **1977-78** met namen: 634307. **1979-80**: 4430892.
- Gouden Feestweek **1953** (50 jaar): circa 25 records, 2045799–2047824.
- Portretten 22-09-1957: Van den Hurk, Klaassens, Theuws, Lamberts, Seelen, Swinkels, Spikofski, Erkens, Aarnseth en trainer Kment (3205327–3205641).
- Portretten 06-02-1955: Teeuwen, Smit, Heger, Nass, Van den Hurk (3136189–3136268).
- Trainers: Kment (3050547), Kleinheuer 1963 (3122207, 3122252), Schwartz 1957 (3209790), Rob Baan (3515276, 3614061).
- Voorzitters: Jo van Daalen (4474121; volgens het bijschrift voorzitter 1955-59 en 1964-66), Hovers (4294881, 4896044), Gerits 1978 (4328262), Van Aken 1980 (4908554), Sprengers (25102685). Clubarts Dr. Tjen (3324751).
- Jan Klaassens: interlands 1954–56, 50e interland 1960 (3011841), huwelijk 1956, sigarenzaak.
- Stadions: De Kraal, met een prikkeldraadconflict met Sportclub Venlo '54 op 01-07-1954 (3268730) en een reeks foto's uit 1973. De Koel: bouw 1971, keuring 26-01-1972, de trap, verlichting 1981.

## Kranten
De lokale kranten tot 1940 staan in Delpher. Het *Dagblad voor Noord-Limburg* (1945–1995) is er alleen op
microfiche, in de studiezaal (op afspraak, di–do).
