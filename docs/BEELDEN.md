# Beeldendatabank

Eén beeld kan aan meerdere onderwerpen gekoppeld worden, en één onderwerp kan veel beelden
hebben. Een teamfoto hoort zo bij het seizoen én bij elke speler die erop staat; een foto van
de aftrap hoort bij de wedstrijd én bij de aanvoerders.

## Opbouw

```
pipeline/beelden/catalogus.json   de database (bron, door Claude bijgehouden)
pipeline/beelden/opslag.json      waar de R2-beelden publiek staan (web_basis_url)
pipeline/verwerk_inbox.py         nieuwe beelden uit de R2-inbox verwerken (GitHub Action)
pipeline/personen_ids.tsv         vaste ID per persoon (speler/clubmens)
pipeline/build_beelden.py         controleert de database en maakt de uitvoer
site/beelden.json                 uitvoer voor de site (beelden + indexen)
site/media.json                   uitvoer in het oude formaat (één hoofdbeeld per onderwerp)
site/foto/, site/logos/           bestaande beelden in de repo (webformaat, zie MEDIA.md)
Cloudflare R2                     nieuwe beelden: originelen (privé) + web/thumb (publiek), zie BEELDBANK-R2.md
```

De database is een tekstbestand en geen SQL-server. Daardoor laat Git per wijziging precies
zien wat er veranderd is, kunnen Claude, ChatGPT en jij hem lezen, en draait de site zonder
server op GitHub Pages. De controles die een database normaal doet, doet `build_beelden.py`:
unieke ID's, bestaande bestanden, en geen koppeling naar iets wat niet bestaat. Bij een fout
publiceert de site niet.

## Record (één beeld)

```json
{
 "id": "b0054",
 "bestand": "foto/huub-vercoulen.jpg",
 "thumb": "foto/huub-vercoulen_t.jpg",
 "soort": "wedstrijdfoto",
 "datum": "1976-08-07",
 "bijschrift": "Huub Vercoulen (rechts) en Johan Cruijff voor het oefenduel FC VVV – FC Barcelona",
 "bron": "archief VVV-Venlo",
 "fotograaf": "",
 "toestemming": "VVV-Venlo",
 "origineel": "OneDrive/VVV historie – originelen/1976-08-07 aftrap.tif",
 "koppelingen": [
  {"type": "wedstrijd", "id": "1976-08-07", "hoofd": true},
  {"type": "persoon", "id": "huub-vercoulen", "hoofd": true, "positie": "rechts",
   "bijschrift": "Huub Vercoulen (rechts) met Johan Cruijff"}
 ]
}
```

| Veld | Verplicht | Betekenis |
|---|---|---|
| `id` | ja | `b0001`, `b0002`, … oplopend; nooit hergebruiken |
| `opslag` | nee | `r2` = bestand staat op Cloudflare R2 (`bestand`/`thumb` zijn dan sleutels als `web/b0201.jpg`); weggelaten = in `site/` |
| `status` | nee | `te_beschrijven` = net uit de inbox, nog niet gecontroleerd: geen controles, niet gepubliceerd. `wacht_op_rechten` = beschreven en gecontroleerd (alle controles van `build_beelden.py`), maar de rechten zijn nog niet geregeld: niet gepubliceerd, niet in de index. `afgewezen` = hoort niet in de beeldbank (geen VVV, of dubbel); verplicht `reden`, bij een dubbel ook `dubbel_van` (het record dat blijft, zelf gepubliceerd). Blijft in de catalogus zodat de inbox hetzelfde bestand herkent en niet opnieuw opneemt; nooit gepubliceerd. `offline` = beschreven en eerder gepubliceerd, maar voorlopig van de site gehaald (besluit Dave 24-12-2026: alle 523 foto's van de oude historiesite, met `alleen_prive: true`); wel alle controles, niet gepubliceerd, niet in de index en geen hoofdbeeld; het bestand blijft op R2 en het record komt terug door `status` weg te halen (niet bij `alleen_prive`: dan staan web en thumb niet meer in de publieke bucket). Overzicht en zoeklijst: `docs/PROFIELFOTOS.md` (`pipeline/beelden/profielfotos_lijst.py`). Geen status = gepubliceerd |
| `alleen_prive` | nee | alleen bij `status: offline`: `true` = de bestanden van dit beeld staan niet (meer) in de publieke bucket. Het origineel blijft in de originelenbucket; web en thumb staan daar onder `prive-web/<sleutel>` en `prive-thumb/<sleutel>`. Verplaatsen met de workflow *Beelden naar privé* (`pipeline/r2_prive.py`, standaard droog). Nooit gepubliceerd. Besluit Dave 24-12-2026: alle foto's van de oude historiesite (`aanlevering: clubarchief (oude historiesite)`) |
| `r2_verwijderen` | nee | alleen bij `status: afgewezen`: `true` = de bestanden van dit beeld mogen van R2 af (workflow *Beelden van R2 verwijderen*, zie `BEELDBANK-R2.md`). Het record blijft staan (reden, `sha256`, `na_id`), zodat inbox en NA-import het niet opnieuw binnenhalen; het ID wordt niet hergebruikt |
| `vervangen` | automatisch | eerdere bestanden van dit record, nieuwste laatst: `[{datum, bestand, thumb?, opslag?, origineel?, sha256?}]`. Gezet door de inbox bij `Vervangt: <id>` (betere scan van hetzelfde beeld); niet gepubliceerd |
| `datum_exif`, `formaat`, `sha256`, `aangeleverd_als`, `toegevoegd` | automatisch | ingevuld door de inbox-verwerking; `sha256` voorkomt dubbele beelden |
| `bestand` | ja (behalve video) | pad binnen `site/` |
| `thumb` | nee | kleine versie |
| `url` | bij video | externe link (YouTube, Beeld en Geluid); een video uit de R2-inbox heeft in plaats daarvan `bestand` = `web/<id>.mp4` (H.264, max. 1280 px), `thumb` = stilstaand beeld en `formaat.duur_s` |
| `fragment` | nee | alleen video/audio met `url` (YouTube, Beeld en Geluid): `{van, tot?}` in seconden; de site speelt alleen dat deel af (zonder `tot`: vanaf `van` tot het eind). Meerdere fragmenten uit één video = meerdere records met dezelfde `url` |
| `fragment_uit` | automatisch | eigen video op R2: waar het fragment in de aangeleverde video zat (`{van, tot}`). Het opgeslagen bestand ís het fragment: hele video's worden niet opgeslagen (besluit Dave 11-12-2026). Uit de inbox: regel `Fragment: 1:23-2:10` (of `1:23-2:10; 5:00-5:40`) in het .txt-bestand. Niet gepubliceerd |
| `bron_url` | nee | link naar het origineel bij de bron, bijv. het Delpher-artikel. Gaat in de uitvoer voor `gav_url`/`na_url` |
| `delpher_id` | nee | Delpher-identifier (`MMCC02:211172055:mpeg21:a00061`); voorkomt dat dezelfde krantenfoto twee keer wordt opgeslagen |
| `soort` | ja | `portret`, `teamfoto`, `wedstrijdfoto`, `poster`, `logo`, `krantenknipsel`, `document`, `programmaboekje`, `stadion`, `video`, `audio` (radiofragment, altijd met `url`), `overig` |
| `datum` | nee | `JJJJ`, `JJJJ-MM` of `JJJJ-MM-DD` (zo precies als bekend) |
| `bijschrift` | nee | tekst onder het beeld |
| `bron` | ja | herkomst, wordt altijd getoond |
| `fotograaf`, `toestemming`, `origineel` | nee | rechten en waar het origineel buiten Git staat |
| `na_id`, `na_url` | nee | foto uit de fotocollectie van het Nationaal Archief: bestands-ID (voorkomt dubbelen) en handle-link naar de bron. Opgehaald met `pipeline/na_fotos.py` (workflow "Foto's Nationaal Archief ophalen"); alleen vrije rechten (CC0, publiek domein, rechtenvrij) |
| `bron_url` | (uitvoer) | alleen in `beelden.json` en `media.json`: link naar het origineel bij de bron, afgeleid uit `gav_url`, `na_url` of (video/audio) `url`. Bedoeld voor een knop "Bekijk origineel bij de bron"; bij het Gemeentearchief Venlo staat daar een grotere versie dan op onze site |
| `afspeel_url` | (uitvoer) | alleen in `beelden.json`: kant-en-klaar adres om af te spelen. YouTube → `https://www.youtube-nocookie.com/embed/<id>?start=..&end=..` (voor een iframe); eigen mp4 met fragment → `<bestand>#t=van,tot` (voor `<video>`). Ontbreekt bij `insluitbaar: false` |
| `insluitbaar` | nee | `false` als de uploader insluiten op andere sites niet toestaat (o.a. een deel van de ESPN-samenvattingen): toon dan een link naar `url` (via `bron_url`) in plaats van een speler |
| `gav_id`, `gav_url` | nee | foto uit de beeldbank van het Gemeentearchief Venlo: record-ID en link naar de bron. Selectie in `pipeline/beelden/gemeentearchief.tsv` → `scripts/gemeentearchief_lijst.py` → `gemeentearchief.json`; opgehaald met `pipeline/gav_fotos.py` (workflow "Foto's Gemeentearchief Venlo ophalen"). Gebruik toegestaan voor deze niet-commerciële site met bronvermelding (besluit Dave 06-12-2026) |
| `koppelingen` | ja | lijst, zie hieronder |

### Koppeling

| Veld | Betekenis |
|---|---|
| `type` | `persoon`, `wedstrijd`, `seizoen` of `club` |
| `id` | persoon: ID uit `personen_ids.tsv` (bijv. `huub-vercoulen`); wedstrijd: datum, een tweede wedstrijd op dezelfde dag `datum-2`; seizoen: `1975-1976`; club: naam zoals in `data.json` |
| `hoofd` | `true` = dit is het hoofdbeeld voor dit onderwerp (max. één per onderwerp). Heeft een persoon geen hoofdbeeld, dan kiest `build_beelden.py` zelf zijn mooiste portret: een gepubliceerd beeld met soort `portret` waarop alleen hij gekoppeld is, het grootste eerst (wens Dave 15-12-2026). Een met de hand gekozen `hoofd: true` gaat altijd voor |
| `positie` | waar de persoon staat, bijv. `staand, 3e van links` |
| `rol` | `clublogo`: dit beeld is het VVV-logo in een periode. Alleen bij type `club` met id `VVV-Venlo`, met `van` en optioneel `tot` als seizoen (`"1966-1967"`; zonder `tot` = tot nu). Periodes mogen niet overlappen. Uitvoer: `site/clublogos.json` |
| `bijschrift`, `thumb` | afwijkend bijschrift of uitsnede voor dit onderwerp |
| `van`, `tot` | bij `rol: clublogo`: eerste en laatste seizoen van dat logo |

Voorbeeld logo per periode:
```json
{"type": "club", "id": "VVV-Venlo", "rol": "clublogo", "van": "1966-1967", "tot": "1984-1985"}
```

## Koppeltabel: beelden aan spelers, wedstrijden, seizoenen en clubs

De koppelingen zijn een veel-op-veel-tabel: elk record heeft een lijst `koppelingen`, en elke koppeling is
één rij (beeld, type, id). Eén beeld kan aan veel onderwerpen hangen en één onderwerp aan veel beelden.
`build_beelden.py` keert de tabel om tot `beelden.json` → `index[type][id]` (alle beelden van een
onderwerp) en `hoofd[type][id]` (het hoofdbeeld).

| type | id | komt uit | let op |
|---|---|---|---|
| `persoon` | `huub-vercoulen` | `data.json` → `players[].id` / `staff[].id` (vast, `pipeline/personen_ids.tsv`) | een persoons-ID verandert nooit |
| `wedstrijd` | `1976-08-07`, tweede duel op die dag `1976-08-07-2` | `data.json` → `matches[].wid` (vast, `pipeline/wedstrijd_ids.json`) | een wedstrijd-ID verandert nooit (besluit Dave 14-12-2026) |
| `seizoen` | `1975-1976` | `levels`, `squads.s`, `tables` | |
| `club` | naam zoals in `data.json` | `clubs`, tegenstanders | alleen VVV heeft logo's in de beeldbank |

**Personen op teamfoto's.** Elke persoon op de foto krijgt een eigen koppeling, met `positie`:

`"<rij>, <n>e van links"`, bij één rij alleen `"<n>e van links"`. Bij wedstrijdfoto's en losse portretten mag
`positie` vrije tekst zijn (`"links"`, `"op de grond"`, `"op de schouders, met de beker"`); die eindigt niet op
`e van links` en valt buiten de vaste vorm. Een persoon die niet met naam in de bron staat, wordt niet gekoppeld; wie
op de foto staat zonder ID in `data.json` (bijv. een bestuurslid), komt alleen in het bijschrift. Een afwijkend
bijschrift per persoon (bijv. een uitsnede) gaat in de koppeling zelf (`bijschrift`, `thumb`).

Let op de leesrichting: sommige onderschriften benoemen **van rechts naar links** ("v.r.n.l.", bijv. de VI-poster
1980-81). Neem die richting over in het bijschrift; `koppel_teamfoto.py` rekent de positie dan om naar "van links".
Een positie is altijd geteld van links, nooit `van rechts`.

**Vaste rijnamen (19-12-2026).** `<rij>` volgt het woord dat het bijschrift voor die rij gebruikt, altijd in kleine
letters en uit deze lijst:

| Soort | Rijnaam | Wanneer |
|---|---|---|
| houding | `staand`, `zittend`, `gehurkt`, `geknield`, `liggend` | het bijschrift noemt de houding ("Staand v.l.n.r.", "Gehurkt", "Knielend") |
| plek | `achter`, `midden`, `voor` | het bijschrift noemt de plek ("Achter", "Midden", "Voor") |
| plek, meer dan drie rijen | `<n>e rij van achteren`, `voorste rij` | het bijschrift telt de rijen |
| houding en plek | `<houding>, <plek>` (bijv. `zittend, voorste rij`) | het bijschrift noemt beide |

Schrijfwijzen in het bijschrift worden zo omgezet: `Staande` → `staand`, `Boven` → `achter`, `Beneden`/`Onder` → `voor`,
`Knielend` → `geknield`. Het bijschrift zelf blijft de tekst van de bron, ook in de spelling van namen (VI-poster
1984-85: "Stans Valckx", "Guido Köpp"); de koppeling gaat naar de persoon en de weergave toont diens naam zoals op de site. Een houding en een plek worden niet
tegen elkaar ingeruild: zegt de poster "Zittend" voor de voorste rij, dan blijft het `zittend` (dat kost anders
informatie), en noemt hij "Voor" zonder houding, dan wordt het geen `gehurkt`. `build_beelden.py` weigert een positie
`"…, <n>e van links"` met een rijnaam buiten deze lijst.

Volgorde van achter naar voor (zo sorteert ook de weergave): `achter`/`staand` → `<n>e rij van achteren` → `midden` →
`zittend` → `gehurkt`/`geknield` → `voor` → `voorste rij`/`liggend`. De volgorde van de koppelingen in het record doet
er niet toe. Uitzondering in twijfel: b2122 (1977-78, tribune) heeft `achter`, `2e rij van achteren` en drie zittende
rijen (`zittend, 1e rij van achteren`, `zittend, 2e rij van achteren`, `zittend, voorste rij`), zoals het bijschrift ze
noemt; of de zittende rijen vóór de staande rijen liggen of ertussen zitten, is zonder de foto niet te zeggen en ligt
bij Dave (STATUS).

De telling "<n>e van links" telt iedereen die het bijschrift in die rij noemt, ook wie niet gekoppeld is (een
verzorger, een onbekende). Zo blijft de plek kloppen met de foto.

Invullen gaat op drie manieren:
- **Bijschrift met rijen** ("Staand v.l.n.r.: …. Gehurkt: …"): `cd pipeline && python3 koppel_teamfoto.py <id>`
  (of `--alle` voor alle teamfoto's), eerst zonder en dan met `--schrijf`. Het script zoekt elke naam onder de
  spelers en clubmensen van dat seizoen en koppelt alleen een eenduidige match; een al gekoppelde persoon zonder
  positie krijgt de positie erbij. Twijfelgevallen (twee Simonsen, iemand zonder ID) worden gemeld, niet gekoppeld.
- **Inbox** (`.txt` naast de foto, ook het Delpher-pakket): `Koppelingen: seizoen:1964-1965; persoon:frans-derix
  (staand, 1e van links); persoon:jan-klaassens (staand, 2e van links)`. De positie tussen haakjes is optioneel.
- **Met de hand** in `catalogus.json`, zoals in het voorbeeld hieronder.

Het contract voor de frontends: `site/beelden.json` → `beelden[].koppelingen[]` met `type: "persoon"`, `id` en
eventueel `positie`; alle beelden van een persoon via `index.persoon[id]`. Er komt niets bij in `data.json`.

Voorbeeld teamfoto:
```json
"koppelingen": [
 {"type": "seizoen", "id": "1975-1976", "hoofd": true},
 {"type": "persoon", "id": "frans-swinkels", "positie": "staand, 1e van links"},
 {"type": "persoon", "id": "jan-klaassens", "positie": "zittend, 3e van links"}
]
```

## Rechten en bronvermelding

Elk beeld heeft een `bron` (wordt altijd getoond) en, waar bekend, `toestemming` en `fotograaf`.
Schrijfwijze van `bron`: herkomst zonder persoonlijke namen of bestandsnamen (AFSPRAKEN, Bronvermelding);
`build_beelden.py` weigert een persoonlijke naam in `bron` of `bijschrift`.

| Herkomst | `bron` (voorbeeld) | `toestemming` | Publiceren |
|---|---|---|---|
| VVV-Venlo | `VVV-Venlo` | toestemming VVV-Venlo | ja |
| Voetbal International | `Voetbal International` | toestemming Voetbal International | ja |
| Jubileumboek | `75 jaar V.V.V. '03 (jubileumboek, 1978)` | goedgekeurd door VVV '03 (11-12-2026) | ja |
| Oude historiesite (clubarchief) | `VVV-Venlo` | `VVV-Venlo` | nee: alle 523 offline en alleen privé (besluit Dave 24-12-2026) |
| Krantenfoto via Delpher | `Dagblad voor Noord-Limburg 1955-12-05 (via Delpher)` + `bron_url` (`https://resolver.kb.nl/resolve?urn=<identifier>`) | toestemming via Delpher (KB), 11-12-2026 | ja; krant en datum horen in `bron` |
| Gemeentearchief Venlo | `Gemeentearchief Venlo, …` + `gav_url` | niet-commercieel met bronvermelding | ja |
| Nationaal Archief (Anefo e.a.) | `Nationaal Archief, Fotocollectie Anefo (inv. …)` + `na_url`; maker in `fotograaf` | CC0, publiek domein of rechtenvrij (per foto nagekeken) | ja; licentie niet vastgelegd = open (`docs/RECHTEN.md`) |
| ANP Historisch Archief (ANP Foundation) | `© ANP – ANP Foundation, ANP Historisch Archief, nr. … (via Het Geheugen)` + link; maker in `fotograaf` | niet-commercieel met naamsvermelding, ongewijzigd | ja (besluit Dave 24-12-2026); niet bijsnijden |
| ANP (persbureau, overig) | `ANP` | geen licentie | open: licentie vragen of offline (Dave) |
| Wikimedia Commons | `Wikimedia Commons, <licentie>` (bijv. `CC BY-SA 4.0`) + `bron_url` = bestandspagina; maker in `fotograaf` | de licentie van de bestandspagina | ja, als maker, licentie en link er staan; anders open |
| Gemeentearchief Venlo, films van het Stadsarchief | `Stadsarchief Venlo` | nog niet vastgelegd | open: bevestigen dat de toestemming van het Gemeentearchief ook hiervoor geldt |
| Televisie- en filmbeelden van dvd (eigen kopie) | `Televisiebeelden, van dvd; zender nog aan te vullen` | rechten bij omroep of maker, niet geregeld | ja (besluit Dave 23-12-2026, heel op de site); open voor toestemming |
| YouTube, Beeld en Geluid | kanaal / programma + datum | alleen insluiten of linken | ja (gelinkt, niet opgeslagen) |
| Privécollectie, herkomst onbekend | `Privécollectie, herkomst nog aan te vullen` | onbekend | tijdelijk ja; herkomst aanvullen |
| Tijdschrift, titel nog onbekend (poster of artikel zonder VI-logo) | `Tijdschriftposter, titel nog aan te vullen` / `Tijdschriftartikel, titel en datum nog aan te vullen` | onbekend | nee: `wacht_op_rechten` tot de titel bekend is |

De fotograaf of het fotobureau van een poster of persfoto ("Charles Ruys jr.", "VI Images/Jeroen Putmans", "Pro Shots",
"ANP") gaat in `fotograaf`, niet in `bron`. In het inbox-.txt: regel `Fotograaf:`. Schrijf in een bijschrift met rijen een
rol zonder komma ("Ton van Veggel (verzorger/masseur)"): `koppel_teamfoto.py` splitst namen op komma's, ook binnen haakjes.

Zijn de rechten van een record geregeld, dan: `toestemming` invullen, `status` weghalen, `build_beelden.py`
draaien.

**Rechtentoets** (opdracht Dave 24-12-2026): `pipeline/beelden/rechten_toets.py` deelt elk record in een herkomstgroep
in (in orde / open / niet op de site) en schrijft `docs/RECHTEN.md`, met per groep de licentie, wat er is aangepast en
wat open staat voor Dave. Draai het na elke grote wijziging in de catalogus. Een licentie die naamsvermelding vraagt
(CC BY, CC BY-SA): maker in `fotograaf` (de site toont "foto: …"), licentie in `bron`, link in `bron_url`; de site toont
`toestemming` niet bij foto's. Zorgvuldige toets, geen juridisch advies.

## Logo's van tegenstanders
Die horen **niet** in de beeldbank: het zijn sitebestanden. Ze staan in `site/logos/` en worden
beschreven in `pipeline/clublogos.json` (per club `{bestand, van?, tot?, bron?, licentie?, auteur?}`; een logo uit
een andere bron, bijv. Wikimedia Commons, heeft `bron` (bestandspagina), `licentie` en `auteur` samen, voor de naamsvermelding). De beeldbank bevat
alleen logo's van VVV zelf. `build_beelden.py` maakt van beide samen `site/clublogos.json`:
`{club: {standaard: pad, periodes: [{bestand, van, tot, beeld?}], naamsvermelding?: {pad: {bron, licentie, auteur}}}}`.
Ontbrekende logo's: `docs/LOGOS-ONTBREKEND.md` (`pipeline/beelden/logos_ontbrekend.py`, uitkomst van het opzoeken in
`pipeline/beelden/logos_gevonden.json`).

## Uitvoer `site/beelden.json`

```json
{
 "fmt": 1,
 "beelden": [ ...records zoals hierboven... ],
 "index": {
  "persoon":   {"huub-vercoulen": ["b0054", "b0201"]},
  "wedstrijd": {"1976-08-07": ["b0054"]},
  "seizoen":   {"1975-1976": ["b0071"]},
  "club":      {"Ajax": ["b0094"]}
 },
 "hoofd": {"persoon": {"huub-vercoulen": "b0054"}, ...}
}
```
Het ontwerp zoekt via `index` alle beelden van een onderwerp op en gebruikt `hoofd` voor
de grote foto. Personen in `data.json` hebben hiervoor een vast veld `id`.

## Beeld toevoegen
Normaal: via de R2-inbox (zie `BEELDBANK-R2.md`). Daarna in de catalogus bij het record met
`status: te_beschrijven` de soort, datum, bron, bijschrift en koppelingen invullen, `status`
weghalen en `cd pipeline && python3 build_beelden.py` draaien. Geen FOUT? Committen.

Personen op een foto alleen koppelen als een bijschrift, poster of tweede bron ze noemt.
Herkennen op het oog is niet genoeg; zet een vermoeden hooguit in het bijschrift.

## Portretten van de oude historiesite
De portretten van spelers en clubmensen van de oude historiesite zijn in december 2026 opgehaald en staan in de
catalogus met `aanlevering: clubarchief (oude historiesite)`. Besluit Dave 24-12-2026: ze komen niet meer op de site.
Alle 523 records hebben `status: offline` en `alleen_prive: true`; de records blijven bestaan (herkomst, sha256) zodat
de inbox hetzelfde bestand herkent. De bestanden staan alleen nog in de privébucket: het origineel onder `originelen/`,
web en thumb onder `prive-web/` en `prive-thumb/` (workflow *Beelden naar privé*, `.github/workflows/beelden-prive.yml`,
script `pipeline/r2_prive.py`: controleert het origineel en de kopie vóór het verwijderen uit de publieke bucket, raakt
het origineel nooit aan). Een openbaar bijschrift of notitie noemt de oude site niet. Zoeklijst voor vervangende
profielfoto's: `docs/PROFIELFOTOS.md`.

## Beelden draaien en uitsnijden
Staat een beeld op zijn kant of op zijn kop, zet dan in `pipeline/beelden/catalogus.json` bij dat beeld
`"draai": 90` (graden met de klok mee: 90, 180 of 270). Wil je een beeld bijsnijden, zet dan
`"uitsnede": {"x": 0.1, "y": 0.05, "b": 0.8, "h": 0.9}`: linkerbovenhoek `x`,`y` en breedte `b`, hoogte `h`, allemaal als
fractie (0 tot 1) van het beeld **na het draaien**. De workflow "Beelden draaien" (start vanzelf bij een
push van de catalogus naar main) maakt uit het origineel op R2 een gedraaide en uitgesneden webversie en thumbnail onder een
nieuwe naam (`web/<id>-r90-u1a2b3c4d.jpg`), zet `formaat.breed/hoog` op de nieuwe afmetingen en publiceert de site. Het
origineel blijft ongewijzigd; `draai` en `uitsnede` weghalen (of `draai` op 0) zet het beeld terug. Alleen voor beelden op R2.
`draai` en `uitsnede` worden niet gepubliceerd in `beelden.json`.
