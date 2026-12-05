# Historie VVV-Venlo

De historiesite van VVV-Venlo: alle officiële wedstrijden sinds 1954, spelers, trainers,
selecties, eindstanden, records en een weekoverzicht met jubilea en mijlpalen.
Gemaakt in opdracht van VVV-Venlo.

## Wie doet wat

| Wie | Verantwoordelijk voor | Mappen / bestanden |
|---|---|---|
| **Claude** | onderzoek, brondata, telregels, berekeningen, foto's verzamelen | `pipeline/`, `site/data.json`, `site/version.json`, `site/media.json`, `site/foto/`, `site/logos/`, `docs/` |
| **ChatGPT / Codex** | indeling, ontwerp, navigatie, weergave | `site/index.html` en nieuwe bestanden onder `site/assets/` |
| **Dave** | eindredactie, keuzes, contact met de club | alles |

De precieze regels staan in [`AGENTS.md`](AGENTS.md) (voor ChatGPT/Codex) en
[`CLAUDE.md`](CLAUDE.md) (voor Claude). Het datamodel staat in
[`docs/DATAMODEL.md`](docs/DATAMODEL.md).

## Structuur

```
pipeline/        bronbestanden + scripts die site/data.json bouwen (Claude)
site/            de website zoals hij gepubliceerd wordt (GitHub Pages)
  index.html     de pagina (ChatGPT)
  assets/        css/js/afbeeldingen van het ontwerp (ChatGPT)
  data.json      alle data, gegenereerd door de pipeline (Claude, nooit met de hand)
  version.json   versie van data.json (Claude)
  media.json     welke foto/logo bij welke speler, wedstrijd of club hoort (Claude)
  foto/          spelers- en selectiefoto's, webformaat (Claude)
  logos/         clublogo's (Claude)
docs/            datamodel, updateprocedure, fotobeleid
scripts/check.py controles die bij elke push draaien
```

## Lokaal bekijken

```
cd site
python3 -m http.server 8000
```
Open daarna http://localhost:8000.

## Bijwerken na een wedstrijd

Eén manier, altijd dezelfde: zie [`docs/UPDATE.md`](docs/UPDATE.md). Het resultaat is een commit
met een nieuwe `site/data.json`; GitHub Pages publiceert die automatisch.
