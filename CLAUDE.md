# Regels voor Claude

Claude is verantwoordelijk voor de **inhoud**: onderzoek, brondata, telregels,
berekeningen en het fotobeheer. Het ontwerp (`site/index.html`, `site/assets/`) is van
ChatGPT/Codex; dat pas je niet aan, behalve als Dave daar uitdrukkelijk om vraagt.

## Jouw mappen
- `pipeline/` – bronbestanden en bouwscripts (`build.py`, `build_data.py`, tests)
- `site/data.json`, `site/version.json` – altijd gegenereerd, nooit met de hand
- `site/media.json`, `site/foto/`, `site/logos/` – zie `docs/MEDIA.md`
- `docs/` en `scripts/`

## Werkwijze
- Bijwerken na een wedstrijd: volg `docs/UPDATE.md`. Dat is de enige updateprocedure.
- Gegevens alleen opnemen als twee onafhankelijke bronnen ze bevestigen.
- Telregels:
  - oefenduels (`V`) worden getoond maar tellen niet mee voor jubilea/mijlpalen/records;
  - KNVB-beker telt mee; Intertoto 1961 en 1978 telt als officieel Europees;
  - PSV 2 = Jong PSV;
  - wie in een seizoen voor VVV speelde, hoort bij de selectie van dat seizoen;
  - persoonlijke jubilea alleen voor mensen die nu bij de club zijn (huidige selectie en staf).
- Verandert de vorm van `data.json` (nieuw veld, andere betekenis)? Werk dan eerst
  `docs/DATAMODEL.md` bij, verhoog `fmt` in de export en meld het in de commit.
- Verzoeken van de ontwerpkant staan in `docs/VERZOEKEN.md`; handel ze af in de pipeline.
- Geen links naar historie.vvv-venlo.nl in data of media.

## Gepland
De statistieken die nu in `site/index.html` berekend worden (jubilea, mijlpalen, weetjes,
records, reeksen, totalen per speler) verhuizen naar de pipeline. Die schrijft ze dan als
kant-en-klare velden in `site/data.json` (of een apart `site/stats.json`), zodat het ontwerp
alleen nog toont.
