# Beeldendatabank

Eén beeld kan aan meerdere onderwerpen gekoppeld worden, en één onderwerp kan veel beelden
hebben. Een teamfoto hoort zo bij het seizoen én bij elke speler die erop staat; een foto van
de aftrap hoort bij de wedstrijd én bij de aanvoerders.

## Opbouw

```
pipeline/beelden/catalogus.json   de database (bron, door Claude bijgehouden)
pipeline/personen_ids.tsv         vaste ID per persoon (speler/clubmens)
pipeline/build_beelden.py         controleert de database en maakt de uitvoer
site/beelden.json                 uitvoer voor de site (beelden + indexen)
site/media.json                   uitvoer in het oude formaat (één hoofdbeeld per onderwerp)
site/foto/, site/logos/           de bestanden zelf (webformaat, zie MEDIA.md)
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
| `bestand` | ja (behalve video) | pad binnen `site/` |
| `thumb` | nee | kleine versie |
| `url` | bij video | bijv. YouTube-link |
| `soort` | ja | `portret`, `teamfoto`, `wedstrijdfoto`, `poster`, `logo`, `krantenknipsel`, `document`, `programmaboekje`, `stadion`, `video`, `overig` |
| `datum` | nee | `JJJJ`, `JJJJ-MM` of `JJJJ-MM-DD` (zo precies als bekend) |
| `bijschrift` | nee | tekst onder het beeld |
| `bron` | ja | herkomst, wordt altijd getoond |
| `fotograaf`, `toestemming`, `origineel` | nee | rechten en waar het origineel buiten Git staat |
| `koppelingen` | ja | lijst, zie hieronder |

### Koppeling

| Veld | Betekenis |
|---|---|
| `type` | `persoon`, `wedstrijd`, `seizoen` of `club` |
| `id` | persoon: ID uit `personen_ids.tsv` (bijv. `huub-vercoulen`); wedstrijd: datum, een tweede wedstrijd op dezelfde dag `datum-2`; seizoen: `1975-1976`; club: naam zoals in `data.json` |
| `hoofd` | `true` = dit is het hoofdbeeld voor dit onderwerp (max. één per onderwerp) |
| `positie` | waar de persoon staat, bijv. `staand, 3e van links` |
| `bijschrift`, `thumb` | afwijkend bijschrift of uitsnede voor dit onderwerp |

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
1. Webversie en thumb in `site/foto/` zetten (zie `MEDIA.md`), origineel buiten Git bewaren.
2. Record met het volgende vrije `id` toevoegen aan `pipeline/beelden/catalogus.json`.
3. `cd pipeline && python3 build_beelden.py`. Meldt het geen FOUT, dan committen.
