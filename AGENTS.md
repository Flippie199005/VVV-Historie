# Regels voor andere AI's (ChatGPT, Codex en andere)

Er is één site, gemaakt door Claude (besluit Dave 20-12-2026). De weergave (`site/index.html`,
`site/assets/`, `site/verhalen/`) is van rol D; data, telregels en berekeningen zijn van de
andere rollen (zie de Chatverdeling in [`docs/AFSPRAKEN.md`](docs/AFSPRAKEN.md)). Een vaste
ontwerper buiten Claude is er niet meer.

Werk je hier als andere AI, dan alleen in opdracht van Dave, en volg je
[`CLAUDE.md`](CLAUDE.md) en [`docs/AFSPRAKEN.md`](docs/AFSPRAKEN.md) (die is leidend). Daar staan
ook de rollen en terreinen. De belangrijkste regels:

- **Nooit met de hand** in gegenereerde bestanden: `site/data.json`, `site/version.json`,
  `site/stats.json`, `site/week.json`, `site/beelden.json`, `site/media.json`, `docs/CONTROLE.md`,
  `docs/SEIZOENSTATUS.md`. Ze komen uit `pipeline/` (`docs/UPDATE.md`).
- **Niets zelf tellen** in de site: wedstrijden, doelpunten, jubilea, mijlpalen en records komen uit
  `site/stats.json` en `site/week.json`. Heb je een getal nodig dat er niet in staat? Zet het in
  `docs/VERZOEKEN.md`.
- `null`, een ontbrekend veld of een lege lijst betekent **onbekend**, niet nul.
- Gebruik vaste ID's: `id` van een persoon, `wid` van een wedstrijd (`docs/DATAMODEL.md`).
- **Geen links naar historie.vvv-venlo.nl** (deze site vervangt die).
- Beelden staan op R2 (`docs/BEELDBANK-R2.md`); de beeldbank is van rol E.
