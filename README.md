# Historie VVV-Venlo

De historiesite van VVV-Venlo: alle officiële wedstrijden sinds 1954, spelers, trainers,
selecties, eindstanden, records en een weekoverzicht met jubilea en mijlpalen.
Gemaakt in opdracht van VVV-Venlo.

## Wie doet wat

| Wie | Verantwoordelijk voor | Mappen / bestanden |
|---|---|---|
| **Claude** | onderzoek, brondata, telregels, berekeningen, beeldendatabank, beheerscherm | `pipeline/`, `scripts/`, `beheer/`, `site/data.json`, `site/version.json`, `site/stats.json`, `site/week.json`, `site/beelden.json`, `site/media.json`, `site/clublogos.json`, `site/foto/`, `site/logos/`, `docs/` |
| **Claude (chat D)** | de site: indeling, ontwerp, navigatie, weergave (één site, besluit Dave 20-12-2026) | `site/index.html`, `site/assets/`, `site/verhalen/` |
| **Dave** | eindredactie, keuzes, contact met de club | alles |

De precieze regels staan in [`CLAUDE.md`](CLAUDE.md) (voor Claude) en [`AGENTS.md`](AGENTS.md) (voor andere AI's,
alleen in opdracht van Dave). Het datamodel staat in
[`docs/DATAMODEL.md`](docs/DATAMODEL.md).
Alle vaste afspraken (telregels, bronnen, taak- en chatverdeling) staan in
[`docs/AFSPRAKEN.md`](docs/AFSPRAKEN.md), de voortgang per chat in [`docs/STATUS.md`](docs/STATUS.md).

## Structuur

```
pipeline/        bronbestanden + scripts die site/data.json en site/beelden.json bouwen (Claude)
  beelden/catalogus.json   de beeldendatabank
site/            de website zoals hij gepubliceerd wordt (GitHub Pages)
  index.html     de site (Claude, chat D)
  assets/        css/js/afbeeldingen van de site (chat D)
  verhalen/      verhalen en luisterverhalen (chat D)
  data.json      alle data, gegenereerd door de pipeline (Claude, nooit met de hand)
  version.json   versie van data.json (Claude)
  stats.json     kant-en-klare statistieken: debuut/afscheid, trainers, scheidsrechters, tijdlijn, jubilea, mijlpalen, records (Claude, gegenereerd)
  week.json      het startscherm van deze week: volgende wedstrijd, uitslag volgt, jubilea en weetjes (Claude, gegenereerd, ook elke ochtend en avond opnieuw)
  beelden.json   beeldendatabank: alle beelden met koppelingen (Claude, gegenereerd)
  media.json     hoofdbeeld per onderwerp, oud formaat (Claude, gegenereerd)
  clublogos.json logo per club, ook per periode (Claude, gegenereerd)
  claude/        alleen een doorverwijzing voor oude links naar site/claude/
  foto/          leeg: alle beelden staan op R2 (docs/BEELDBANK-R2.md)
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
