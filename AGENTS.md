# Regels voor ChatGPT / Codex (en elke andere AI die aan het ontwerp werkt)

Jij bent verantwoordelijk voor de **vorm** van de site: indeling, ontwerp, navigatie,
typografie, mobiele weergave en toegankelijkheid. De **inhoud** (data, telregels,
berekeningen) is van Claude. Houd je aan deze regels; ze voorkomen dat de twee helften
elkaar breken.

Alle vaste afspraken van de opdrachtgever staan in [`docs/AFSPRAKEN.md`](docs/AFSPRAKEN.md).

## Wat je mag aanpassen
- `site/index.html`
- nieuwe of bestaande bestanden onder `site/assets/` (css, js, iconen, lettertypes)

## Wat je nooit aanpast
- `site/data.json`, `site/version.json`, `site/stats.json`, `site/week.json` – gegenereerd door `pipeline/`. Handmatige wijzigingen
  worden bij de volgende update overschreven en breken de controle tussen bronnen.
- `site/beelden.json`, `site/media.json`, `site/foto/`, `site/logos/` – de beeldendatabank is van
  Claude (zie `docs/BEELDEN.md`). Gebruik `beelden.json` om per speler, wedstrijd, seizoen of
  club alle beelden te tonen (galerij), en `hoofd` voor de hoofdfoto. Clublogo's (ook per periode)
  staan in `site/clublogos.json`.
  Wil je een andere uitsnede of extra foto? Zet het in `docs/VERZOEKEN.md`.
- `site/claude/` – de alternatieve frontend van Claude (chat D).
- `pipeline/`, `scripts/`, `.github/`, `docs/DATAMODEL.md`, `docs/UPDATE.md`.

## Hoe je met de data omgaat
1. Lees `docs/DATAMODEL.md`. Dat is het contract: veldnamen, betekenis en voorbeelden.
2. Toon wat er staat. **Verzin geen velden en tel niets zelf** (wedstrijden, doelpunten,
   jubilea, mijlpalen, records). De telregels zijn subtiel:
   - oefenduels (`c: "V"`) en `c: "X"` tellen niet mee voor jubilea, mijlpalen en records;
   - KNVB-beker telt wel mee; de Intertoto (1961 en 1978) telt als officieel Europees;
   - Jong PSV en PSV 2 zijn dezelfde tegenstander.
   Heb je een getal nodig dat nog niet in de data staat? Zet het in `docs/VERZOEKEN.md`
   en Claude voegt het toe aan de pipeline.
3. `null`, een ontbrekend veld of een lege lijst betekent **onbekend**, niet nul.
   Toon dan "onbekend" of laat het weg; toon nooit 0.
4. Gebruik vaste ID's in URL's: het veld `id` van een persoon (bijv. `#/speler/huub-vercoulen`)
   en het wedstrijd-ID: het veld `wid` van een wedstrijd (de datum, bij een tweede duel op één dag `-2`; verandert nooit, zie `docs/DATAMODEL.md`). Niet de index in `players` of `matches`, en gebruik niet het veld `id`; die kunnen verschuiven.

## Kant-en-klare statistieken
`site/stats.json` bevat debuut, afscheid en eerste doelpunt per speler, resultaten per trainer,
scheidsrechters, een tijdlijn, jubilea, mijlpalen, records en reeksen (zie `docs/DATAMODEL.md`). `site/week.json` is het
startscherm van deze week (volgende wedstrijd, "uitslag volgt", weetjes; wordt elke ochtend en avond opnieuw gebouwd). Gebruik die
in plaats van zelf te rekenen.
Toon bij `zeker: false` een voorbehoud ("volgens bekende opstellingen").
Amateurtijd (vóór 1954) en betaald voetbal staan bij spelers apart (`amateur`, `betaald`) met een
gecombineerd `totaal`; laat de bezoeker kunnen schakelen. Standaard: betaald voetbal.
Amateurduels met `een_bron: true` tonen met de vermelding van de bron (veld `bronnen`).

## Overgangssituatie (nu)
De huidige `site/index.html` rekent nog zelf: functies als `unpack`, `prep`, `milestones`,
`factPool`, `streak`, `aggP`, `records` en `palmares` berekenen statistieken in de browser.
Tot Claude die berekeningen naar de pipeline heeft verplaatst geldt:
- verander de **uitkomst** van die functies niet; je mag wel bepalen hoe en waar het
  resultaat getoond wordt;
- herschrijf je de pagina volledig, lees dan de uitkomsten uit `site/stats.json` en `site/week.json`
  (zoals `site/claude/` doet) in plaats van de functies opnieuw te schrijven.

## Inhoudelijke regels van de opdrachtgever
- Geen links naar historie.vvv-venlo.nl (deze site gaat die vervangen).
  *Let op:* de huidige `index.html` linkt er nog naar op vier plekken (de bronregel in de voettekst, de spelersprofiel-link,
  de bron bij personen en bij Clubmensen; `scripts/check.py` meldt ze). Vervang ze door platte tekst "Bron: VVV-Venlo
  clubarchief" of verwijder ze.
- Foto's van VVV-Venlo en Voetbal International mogen gebruikt worden (toestemming is er).
- Taal: Nederlands.

## Na je wijziging
- Open `site/` lokaal (`python3 -m http.server` in `site/`) en controleer
  home, een seizoen, een speler, een wedstrijd en records op desktop en mobiel.
- Commit alleen bestanden binnen jouw mappen. De controle in `scripts/check.py` draait bij
  elke push en meldt het als data-bestanden onverwacht veranderd zijn.
