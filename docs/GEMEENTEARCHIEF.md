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


## Bidprentjes (e-depot) – persoonsgegevens (16-12-2026)

Het Gemeentearchief Venlo heeft een doorzoekbare collectie bidprentjes (website.venlo.nl, formulier *bidprent*). Per
prentje staan gestructureerd: voornamen, achternaam, partner, geboorte- en overlijdensdatum met plaats. Werkwijze
(alleen via de browser; de shell kan de site niet bereiken):

- **Bekende sterfdatum:** zoek in het tekstveld op `achternaam_JJJJMMDD*` (de bestandsnaam is `Achternaam_overlijdensdatum_nr.pdf`);
  met `OR` kunnen tientallen personen in één zoekopdracht. Geen voorloop-`*` gebruiken (dan komt alles terug).
- **Alleen geboortedatum bekend:** velden *Familienaam overledene* + *Geboortedatum van/tot* (dezelfde dag).
- **Tekst "VVV"** in het zoekveld vindt prentjes waarin VVV genoemd wordt (43 op 16-12-2026; ook VVV'03 en de VVV van toerisme).
- Gegevens gaan naar `pipeline/personen_extra.json` (spelers; `een_bron: true`, bron "Gemeentearchief Venlo, bidprentje")
  of `pipeline/club.txt` (clubmensen). Een sterfdatum wordt alleen aangevuld als die ontbrak, nooit overschreven.

Verwerkt op 16-12-2026: plaatsen bij 22 overleden spelers/clubmensen, 8 nieuwe sterfdatums (P. Faessen, P. Driessen,
H. Schreurs, J. Hovens, P. van Rhee, M. Kessels, H. Swinkels, H. Wolters) en 2 nieuwe geboortedatums (Theo Janssen,
Huub van Aken).

Open punten:
- **Willy Heger:** opgelost: de archiefgegevens zeggen 1920, maar het prentje zelf zegt 26 augustus 1928 te Bliërick (gem. Maasbree); onze datum klopt (tikfout in het archief).
- Prentjes zonder plaatsen in de metadata (plaats staat mogelijk wel op het prentje): Jan Klaassens, Wim Wijnands, Leo Brueren, Bert Riether,
  Jeu Sprengers, Johnny (John) Taihuttu, Pierre Faessen, Jacques Hovens, Martien Kessels, Theo Janssen.
- Niet gevonden (geen prentje op die sterfdatum): o.a. Coy Koopal, Jeu Sijbers, Ton van den Hurk en de meeste spelers van buiten de regio.
- Nog niet nagelopen: spelers/clubmensen geboren 1945-1949 zonder sterfdatum, en mensen zonder geboorte- én sterfdatum
  (vooral amateurs met alleen een achternaam: zonder datum is een match niet zeker).
- Prentjes met "VVV" in de tekst die (nog) niet aan iemand gekoppeld zijn, mogelijk VVV-mensen: Twan Hendrix † 1996-10-05
  (clubmens "Twan Hendrix (I)"?), Rob Holthuysen † 2010-10-11 (speler "Holthuysen" 1937?), Wiel Gaal † 1985-12-20
  (speler "Gaal"?), Jac Driessen † 1986-09-20, Jo Grothauzen, Wiel Punt, Bèr van Deuzen, Joep van Rijt, Leo van den Berg,
  Sjeng Backus, Karel Gelden, Huub Hermans, Ben Pelzer, Frans Wientjens. Tekst van het prentje lezen voor koppelen.

### VVV-prentjes gelezen (16-12-2026)
Link naar een prentje: `https://website.venlo.nl/forms/document/show/<id>`.
- Willy Heger (398053): prentje zegt geboren Bliërick (gem. Maasbree) 26-08-1928; "ruim 50 jaar actief als speler en trainer, hart bij VVV".
- Jo Grothauzen (370022): geb. Venlo 27-03-1919, † Venlo 20-03-1996; "had vroeger actief gevoetbald bij V.V.V.", voorzitter van Ald V.V.V. Gekoppeld aan speler `grothausen` (besluit Dave 16-12-2026), op de site Jo Grothauzen.
- Sjeng Backus (401924): geb. Venlo 20-11-1916, † Venlo 13-01-1997; "heeft gevoetbald bij V.V.V.". Mogelijk speler `backus` (1942-43), maar krantenopstellingen noemen "K. Backus".
- Leo van den Berg (357378): geb. Hardinxveld 13-10-1921, † Venlo 20-03-1995; "hielp jarenlang als masseur bij VVV" (niet opnemen, besluit Dave).
- Twan Hendrix (406536/406535): † Venlo 5-10-1996, kort voor zijn 57e verjaardag; actief "in inkele vereiniginge en Sportclub VVV". Ingevuld bij `Twan Hendrix (I)` (bestuur 1983-1993, besluit Dave): * Venlo 6-10-1939 (dag voor zijn 57e verjaardag), † Venlo 5-10-1996; `Twan Hendrix (II)` (1994-1999) is waarschijnlijk zijn zoon.
- Wiel Punt (407279): geb. Venlo 29-05-1913, † 24-10-1979; stond tientallen jaren aan de kassa van FC VVV (vrijwilliger).
- Frans Wientjens (354237): * 29-11-1943, † 13-08-1998; vrijwilliger bij voetbalclub VVV.
- Karel Gelden (361800): * Maashees 17-05-1937, † Venlo 12-01-2001; jarenlang suppoost, zette zich in voor de jeugd.
- Alleen supporter: Wiel Gaal (362944), Jac Driessen (386930), Bèr van Deuzen (364083), Joep van Rijt (378656), Huub Hermans (410029), Ben Pelzer (404839), Rob Holthuysen (411564, 1971-2010).
