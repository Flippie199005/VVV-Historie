# Historie VVV-Venlo

De historiesite van VVV-Venlo: alle officiële wedstrijden sinds 1954, spelers, trainers,
selecties, eindstanden, records en een weekoverzicht met jubilea en mijlpalen.
Gemaakt in opdracht van VVV-Venlo.

## Wie doet wat

| Wie | Verantwoordelijk voor | Mappen / bestanden |
|---|---|---|
| **Claude** | onderzoek, brondata, telregels, berekeningen, beeldendatabank, beheerscherm | `pipeline/`, `scripts/`, `beheer/`, `site/data.json`, `site/version.json`, `site/stats.json`, `site/week.json`, `site/beelden.json`, `site/media.json`, `site/clublogos.json`, `site/foto/`, `site/logos/`, `docs/` |
| **ChatGPT / Codex** | indeling, ontwerp, navigatie, weergave | `site/index.html` en nieuwe bestanden onder `site/assets/` |
| **Claude (chat D)** | alternatieve frontend | `site/claude/` |
| **Dave** | eindredactie, keuzes, contact met de club | alles |

De precieze regels staan in [`AGENTS.md`](AGENTS.md) (voor ChatGPT/Codex) en
[`CLAUDE.md`](CLAUDE.md) (voor Claude). Het datamodel staat in
[`docs/DATAMODEL.md`](docs/DATAMODEL.md).
Alle vaste afspraken (telregels, bronnen, taak- en chatverdeling) staan in
[`docs/AFSPRAKEN.md`](docs/AFSPRAKEN.md), de voortgang per chat in [`docs/STATUS.md`](docs/STATUS.md).

## Structuur

```
pipeline/        bronbestanden + scripts die site/data.json en site/beelden.json bouwen (Claude)
  beelden/catalogus.json   de beeldendatabank
site/            de website zoals hij gepubliceerd wordt (GitHub Pages)
  index.html     de pagina (ChatGPT)
  assets/        css/js/afbeeldingen van het ontwerp (ChatGPT)
  data.json      alle data, gegenereerd door de pipeline (Claude, nooit met de hand)
  version.json   versie van data.json (Claude)
  stats.json     kant-en-klare statistieken: debuut/afscheid, trainers, scheidsrechters, tijdlijn, jubilea, mijlpalen, records (Claude, gegenereerd)
  week.json      het startscherm van deze week: volgende wedstrijd, uitslag volgt, jubilea en weetjes (Claude, gegenereerd, ook elke ochtend en avond opnieuw)
  beelden.json   beeldendatabank: alle beelden met koppelingen (Claude, gegenereerd)
  media.json     hoofdbeeld per onderwerp, oud formaat (Claude, gegenereerd)
  clublogos.json logo per club, ook per periode (Claude, gegenereerd)
  claude/        alternatieve frontend van Claude (chat D), naast het ontwerp van ChatGPT
  foto/          spelers- en selectiefoto's, webformaat (Claude)
  logos/         clublogo's (Claude)
beheer/          het beheerscherm (beheer.html): wijzigingen, beelden en amateurduels invoeren via de wachtrij
docs/            afspraken, status per chat, datamodel, updateprocedure, beeldendatabank, beeldbank op R2
scripts/         check.py (controles bij elke push) en de scripts die de workflows gebruiken (opslaan.sh, aanvangstijden, bronnen, archieffoto's)
```

## Lokaal bekijken

```
cd site
python3 -m http.server 8000
```
Open daarna http://localhost:8000.

## Bijwerken na een wedstrijd

Gaat automatisch: een uur na afloop van elke wedstrijd voert de workflow `wedstrijd-invoeren.yml` het duel in uit twee
bronnen (ESPN + het clubverslag op vvv-venlo.nl) via de wachtrij van het beheerscherm; Wikipedia vult daarna kaarten,
scheidsrechter en toeschouwers aan. Daarna bouwt en publiceert de site zichzelf.
Zie [`docs/UPDATE.md`](docs/UPDATE.md), ook voor de handmatige terugvaloptie.
