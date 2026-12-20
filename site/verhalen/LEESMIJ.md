# Verhalen (site/verhalen)

Artikelen over mooie momenten uit de VVV-historie. Elk verhaal staat in `verhalen.json` en krijgt een
eigen pagina: `#/verhaal/<id>`. Het overzicht staat op `#/verhalen`; de eerste drie verhalen in de lijst
staan op de ontdekpagina.

## Een verhaal toevoegen

Zet een nieuw object bovenaan in `verhalen` (de volgorde in het bestand is de volgorde op de site):

| veld | verplicht | betekenis |
|---|---|---|
| `id` | ja | vaste naam voor de URL, kleine letters en streepjes (`bekerjaar-1959`) |
| `titel` | ja | titel van het artikel |
| `kop` | nee | korte regel boven de titel (`7 augustus 1976`, `Het oude thuis`) |
| `datum` | nee | datum van de gebeurtenis (`jjjj-mm-dd`), voor de volgorde en "deze week" |
| `samenvatting` | ja | één of twee zinnen voor de kaart en het overzicht |
| `beeld` | nee | beeld-ID uit `beelden.json` voor de kaart en bovenaan de pagina |
| `tekst` | ja | het artikel (zie hieronder) |
| `audio` | nee | luisterverhaal bij het artikel (zie hieronder); de speler staat boven de tekst |
| `wedstrijden` | nee | wedstrijd-ID's (`1959-06-17`); komen als lijst onder het artikel |
| `personen` | nee | persoons-ID's; komen als namenrij onder het artikel |
| `seizoenen`, `stadions`, `clubs` | nee | koppelingen; geven ook de kerncijfers in de kantlijn |
| `beelden` | nee | eigen keuze van beeld-ID's; zonder dit veld toont de pagina de beelden die aan de gekoppelde wedstrijden, seizoenen en stadions hangen |
| `bronnen` | ja | waar de tekst op steunt, als lijst van teksten. Met `Bronvermelding \| https://…` (zonder de escape voor de tabel) wordt de vermelding een klikbare bron. Een beeld uit de eigen beeldbank als bron: `Bronvermelding \| beeld:b0974` (het adres komt uit `beelden.json`, dus nooit een beeldadres hard in de tekst). Gewone tekst blijft ondersteund. |
| `beeldbijschriften` | nee | per beeld-ID een historisch specifiek bijschrift voor dit verhaal; de oorspronkelijke beeldcatalogus blijft ongewijzigd |
| `auteur` | nee | naam van de schrijver |
| `gepubliceerd`, `bijgewerkt` | nee | datums (`jjjj-mm-dd`) |
| `concept` | nee | `true`: alleen te zien via de directe link, niet in het overzicht |

## Opmaak van `tekst`

- Lege regel (`\n\n`) = nieuwe alinea; `## Kop` = tussenkop; `- ` aan het begin = opsomming; `**vet**`.
- Links: `[[w:1959-06-17|4-1]]` (wedstrijd), `[[p:herman-teeuwen|Herman Teeuwen]]` (persoon),
  `[[s:1958-1959]]` (seizoen), `[[c:ADO Den Haag]]` (club), `[[st:de-kraal|De Kraal]]` (stadion).
  Zonder `|tekst` verschijnt de naam zelf.
- Een beeld op een eigen regel: `[[b:b0065]]` (met bijschrift en bron).

## Luisterverhaal (`audio`)

Een voorgelezen versie van het artikel. De speler ("Luister naar dit verhaal") staat boven de tekst; op de
kaart in het overzicht staat dan "Lees of beluister het verhaal".

```json
"audio": {"bestand": "verhalen/audio/jo-van-daalen.mp3", "duur": 1774, "hoofdstukken": [0, 90, 193]}
```

| veld | verplicht | betekenis |
|---|---|---|
| `bestand` | ja | het mp3-bestand: een pad vanaf `site/` (`verhalen/audio/<id>.mp3`) of een volledig adres (`https://…`) |
| `duur` | nee | lengte in seconden, voor de regel "30 minuten" |
| `hoofdstukken` | nee | begin van elk hoofdstuk in seconden; de speler toont een knop per hoofdstuk. Met een titel: `{"t": 90, "titel": "De voetballende zeeman"}` |

Het bestand: mp3, mono, 64 kbps (gesproken stem; een half uur is ongeveer 14 MB). De site onthoudt in de
browser van de luisteraar waar hij bleef. Bij het wisselen van pagina stopt het geluid.

## Regels

- Alleen feiten die in de data of in de genoemde bronnen staan; geen tellingen of statistieken
  in de tekst die later verouderen. Die toont de pagina zelf, uit `stats.json`.
- Geen links naar historie.vvv-venlo.nl. Fotobronnen staan altijd bij het beeld.
