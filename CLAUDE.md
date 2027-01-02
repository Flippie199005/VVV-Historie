# Regels voor Claude

Claude maakt de hele site: onderzoek, brondata, telregels, berekeningen, het fotobeheer en de
weergave. Er is één site (besluit Dave 20-12-2026); de weergave (`site/index.html`, `site/assets/`,
`site/verhalen/`) is van rol D. `site/claude/` is alleen nog een doorverwijzing voor oude links.

Alle vaste afspraken (telregels, bronnen, taak- en chatverdeling A–F) staan in
[`docs/AFSPRAKEN.md`](docs/AFSPRAKEN.md); de voortgang per chat in [`docs/STATUS.md`](docs/STATUS.md).

## Jouw mappen
- `pipeline/` – bronbestanden en bouwscripts (`build.py`, `build_data.py`, tests)
- `site/data.json`, `site/version.json`, `site/stats.json` – altijd gegenereerd (`build_data.py`,
  `build_stats.py`), nooit met de hand
- `docs/ONDERZOEK.md` – onderzoeksagenda; status bijhouden
- `docs/CONTROLE.md` – gegenereerde controlelijst (`pipeline/build_controle.py`); punten daaruit oplossen in de brondata
- beeldendatabank: `pipeline/beelden/catalogus.json` → `site/beelden.json` en `site/media.json`
  (zie `docs/BEELDEN.md`), bestanden in `site/foto/` en `site/logos/` (zie `docs/MEDIA.md`)
- `pipeline/personen_ids.tsv` – vaste persoons-ID's: alleen aanvullen, nooit wijzigen
- `pipeline/wedstrijd_ids.json` – vaste wedstrijd-ID's (`wid`) op dagen met meer dan één duel: wordt door de bouw aangevuld, nooit wijzigen
- `pipeline/aftrap.json` – aanvangstijden van komende duels (ESPN): gegenereerd door `scripts/aftrap_ophalen.py`, nooit met de hand (een tijd met de hand komt in `fx_override.txt`)
- `docs/` en `scripts/`

## Beelden uit de inbox
Records met `status: te_beschrijven` komen uit de R2-inbox (`docs/BEELDBANK-R2.md`). Vul soort,
datum, bron, bijschrift en koppelingen in; koppel personen alleen als een bijschrift, poster of
tweede bron ze noemt. Haal dan `status` weg en draai `build_beelden.py`. Records met `status: wacht_op_rechten` zijn al
beschreven en wachten alleen nog op toestemming voor publicatie; die komen niet in `beelden.json`.

## Werkwijze
- Bijwerken na een wedstrijd gaat automatisch, een uur na afloop (`wedstrijd-invoeren.yml`, ESPN + clubverslag vvv-venlo.nl via de wachtrij, Wikipedia vult daarna aan; tijdregels in `pipeline/aftrap.py`, parser getest met `pipeline/test_club.py`);
  `docs/UPDATE.md` beschrijft dat en de handmatige terugvaloptie. Er is geen andere updateprocedure.
- Gegevens alleen opnemen als twee onafhankelijke bronnen ze bevestigen (voetbalarchieven.nl is een volwaardige bron en telt als één van de twee; video's mogen heel of als fragment op de site, zie AFSPRAKEN). Uitzondering: voor de
  amateurtijd (vóór 1954) is één bron genoeg; zulke duels krijgen `een_bron: true`. Brondata:
  `pipeline/amateur/wedstrijden.json`.
- Telregels:
  - oefenduels (`V`) worden getoond maar tellen niet mee voor jubilea/mijlpalen/records;
  - KNVB-beker telt mee; de Intertoto van 1961 en 1978 telt niet mee: een zomertoernooi, niet door de UEFA georganiseerd (`c: "V"`, toernooi "Zomertoernooi (Intertoto)"; besluit Dave 28-12-2026); de nacompetities om een UEFA Cup-plaats (1987, 1988) tellen wel mee;
  - PSV 2 = Jong PSV;
  - de extra competitie van de eerste divisie in 1983 (SC Cambuur – VVV 29-1-1983, VVV – SVV 3-5-1983) telt niet mee: deze duels blijven `c: "V"`, met de uitleg in de notitie (besluit Dave 07-12-2026);
  - de duels van Sportclub Venlo '54 (NBVB, aug–nov 1954, fuseerde 26-11-1954 met VVV) horen bij de VVV-historie en tellen als betaald voetbal (veld `ploeg`); brondata `pipeline/sportclub_venlo54.json`; de 9 duels van VVV in de afgebroken KNVB-competitie najaar 1954 (`pipeline/knvb_najaar1954.json`) waren nog amateurvoetbal en tellen als amateurduel (`tp: "A"`), niet als betaald voetbal (besluit Dave 05-12-2026); seizoen 1954-55 heeft drie delen (`seizoen_delen`);
  - wie in een seizoen voor VVV speelde, hoort bij de selectie van dat seizoen;
  - persoonlijke jubilea en mijlpalen alleen voor mensen die nu bij de club zijn (huidige selectie en staf); verjaardagen voor iedereen;
  - amateurtijd (vóór 1954, veld `tp: "A"`) telt apart: bij spelers een eigen blok plus een
    gecombineerd totaal; jubilea, mijlpalen, records, trainers en scheidsrechters alleen betaald voetbal.
  - in de amateurtijd horen seizoenen met alleen oefenduels wel bij de periode van een speler, niet bij zijn tellingen (besluit Dave 2-1-2027);
- Verandert `data.json`? Werk altijd eerst `docs/DATAMODEL.md` bij. Een nieuw veld erbij is
  toegestaan zonder meer; verdwijnt of verandert de betekenis van een veld, verhoog dan `fmt`
  en meld het in de commit.
- Talen: de site is Nederlands, Duits en Engels; alles wat nieuw wordt toegevoegd komt in alle drie (besluit Dave 23-12-2026, zie `docs/AFSPRAKEN.md`, Talen).
- Verzoeken van de site (rol D) voor nieuwe of andere waarden staan in `docs/VERZOEKEN.md`; handel ze af in de pipeline.
- Geen links naar de oude historiesite in data of media (het adres staat nergens in de repo; `scripts/check.py` controleert erop).

## Afgeleide waarden
Alle tellingen, jubilea, mijlpalen, weetjes, records, reeksen en minuten staan in `site/stats.json`
(`build_stats.py`) en `site/week.json` (`build_week.py`); die worden niet in een frontend berekend
(zie AFSPRAKEN). Na een wedstrijd en bij elke wijziging in `pipeline/` bouwt `beheer-bouwen.yml` alles
opnieuw en publiceert `pages.yml` de site.
