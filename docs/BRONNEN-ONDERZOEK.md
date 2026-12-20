# Onderzoek extra bronnen voor de automatische invoer (chat C, 20-12-2026)

Toestemming Dave 20-12-2026. Alles gemeten vanuit GitHub Actions met de workflow `bronnen-onderzoek.yml`
(`scripts/bronnen_onderzoek.py`; leest alleen en slaat niets op). Runs 50626799989, 50626975380, 50627121767, 50627316478.
Er is nog geen nieuwe bron ingebouwd.

## Uitkomst per bron

| Bron | Bereikbaar vanuit Actions | Hoe snel na een duel | Velden per duel | Onafhankelijk van ESPN |
|---|---|---|---|---|
| **voetbalarchieven.nl** (`/competitie/eerste-divisie-2026-2027/`) | ja (200, ± 1 s); robots.txt staat alles toe (`Disallow:` leeg) | **traag**: van 2026-27 zijn alleen speelronde 1 t/m 3 ingevuld; de pagina is voor het laatst gewijzigd op 26-08-2026, dus maanden achterstand | uitslag, scheidsrechter (alleen achternaam, bv. "Vd Kerkhof"), toeschouwers, doelpuntenmakers in volgorde (met "pen"/"e.d."), rode kaarten ("R: naam (club)"). **Geen** minuten, ruststand, opstellingen, wissels of gele kaarten | ja: eigen archief, met de hand samengesteld |
| **keukenkampioendivisie.nl** (officiële competitiesite) | **nee**: elk verzoek geeft 429, ook `robots.txt`, ook na een minuut opnieuw. De site weert geautomatiseerd verkeer vanaf deze servers | niet te meten | niet te zien | niet vast te stellen (de data-leverancier staat niet op een pagina die we konden lezen) |
| **knvb.nl** | homepage 200, `robots.txt` 502 | – | geen wedstrijdcentrum voor het betaald voetbal gevonden (het KNVB-wedstrijdcentrum is voor het amateurvoetbal) | – |
| **voetbal.com** (al bron in de repo, met de hand) | **nee**: 403 (Cloudflare) op wedstrijd- en clubpagina's; `robots.txt` staat zoeken toe en verbiedt AI-training | niet te meten | (bekend uit eerder handwerk: opstellingen, wissels, kaarten met minuut, scheidsrechter, toeschouwers) | ja |

## Voorstel

1. **voetbalarchieven.nl als controleronde, niet in de invoer van de dag zelf.** De site loopt maanden achter, dus hij helpt niet om
   een duel snel in te voeren. Wel als derde bron achteraf: een wekelijkse job (zoals de job `stand`) leest de competitiepagina en zet per duel
   van VVV dat daar is ingevuld een item `wedstrijd` met alleen `waarnemingen` (toeschouwers `a`, de volgorde van de doelpuntenmakers) in de wachtrij.
   - **Onbeslist beslissen:** een onbesliste waarde (één bron tegen één) wordt zo beslist.
   - **Scheidsrechter:** die wordt alleen vergeleken op achternaam. Bij verschil volgt een melding, geen automatische wijziging.
   - **Rode kaarten:** die gelden als deelwaarneming (`deel: true`, alleen rood).
   - **Geen nieuwe waarden:** de job vult niets in wat er nog niet staat; dat blijft het werk van fase 1 en 2.
2. **Competitiesite:** niet automatisch gebruiken. Ze weert ons verkeer, en dat omzeilen we niet. Wil Dave deze bron toch, dan kan alleen
   met toestemming of een open koppeling van de beheerder van de site (Eredivisie CV / KNVB). Dat is een besluit voor Dave, en daarna een regel in AFSPRAKEN.
3. **voetbal.com:** blijft een bron voor handwerk door de datachats. Automatisch kan niet (403).
4. **Huidige invoer blijft:** ESPN + clubverslag, met Wikipedia voor de aanvulling. Daarnaast ESPN + Wikipedia voor de stand.

## Besluit van Dave nodig
- **Controleronde met voetbalarchieven.nl:** akkoord met punt 1? voetbalarchieven.nl is al een volwaardige bron (AFSPRAKEN), dus een nieuwe regel is
  niet nodig, alleen akkoord voor de wekelijkse job. Ook de vraag: mag zo'n item een onbesliste waarde beslissen?
- **Competitiesite:** wil Dave de beheerder van de officiële competitiesite om toegang vragen? Pas daarna kan die bron in AFSPRAKEN.
