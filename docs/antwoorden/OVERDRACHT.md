# Overdracht: antwoord op bronnen_doelpunten_en_oefenduels.md

Antwoord van 24-12-2026 op [`../prompts/bronnen_doelpunten_en_oefenduels.md`](../prompts/bronnen_doelpunten_en_oefenduels.md),
voor rol A (Data-prof). Nog **niet verwerkt**: aan `pipeline/` en `site/` is niets veranderd.

| Bestand | Inhoud | Gelijk | Afwijkend | Niet gevonden |
|---|---|---|---|---|
| `bronnen_doelpunten_D001-D660.json` | officiële duels, ook de 198 vervallen ID's | 431 | 229 | 0 |
| `bronnen_oefenduels_O01-O49.json` | oefenduels | 3 | 8 | 38 |

Het formaat is dat uit de prompt; `minuut` is tekst of `null`. De koppeling aan een duel gaat op ID en datum uit de prompt.

## Lees dit voor je gaat verwerken

1. **`klopt` betekent niet overal hetzelfde.** Kijk altijd naar `bevestigt` per bron.
   - D001-D298: minstens één bron geeft precies onze makers en onze minuten. Andere kranten met andere minuten staan in `opmerking`.
   - D299-D660: `klopt: true` kan alleen op de makers slaan. Bij 288 duels zijn geen minuten gevonden (geen bron met `minuten`).
2. **Niet elke krant is een aparte bron.** De Volkskrant, Trouw, NRC, Leeuwarder Courant, Nieuwsblad van het Noorden, Parool en soms
   Telegraaf en Algemeen Dagblad drukken vaak een vrijwel gelijk lijstje af, vermoedelijk van het persbureau. Dat is een indruk, niet bewezen.
   Het Limburgsch Dagblad en Het Vrije Volk hebben vaker een eigen verslag.
3. **Eén bron:** 293 duels hebben maar één bron, bijna altijd voetbalarchieven.nl. Voor de twee-bronnenregel is dat niet genoeg.
   Die site noemt "diverse clubwebsites" als bron, zonder te zeggen welke.
4. **`gelezen`:** `pagina` = scan van de krant of de webpagina zelf bekeken, `OCR` = alleen de gescande tekst.
   Uitzondering: bij D657 is Maxifoot en ESPN alleen in het zoekresultaat gelezen.
5. **Minuten:** volgens AFSPRAKEN volgt de site Transfermarkt en het clubarchief, tenzij twee bronnen iets anders geven.
   Een afwijkende minuut uit één bron is dus geen wijziging, maar een te noteren verschil.
6. Transfermarkt, voetbal.com en worldfootball.net waren voor dit onderzoek niet te lezen.

## Vraagt een beoordeling

- **Andere maker, eigen doelpunt of volgorde dan bij ons (25):** D005, D010, D030, D113, D133, D150, D158, D241, D243, D290, D297, D310, D317, D324, D388, D399, D411, D427, D444, D445, D462, D528, D529, D538, D599
- **Alleen een verschil in strafschop (25):** D003, D039, D042, D052, D064, D067, D079, D099, D105, D111, D122, D131, D136, D174, D213, D227, D261, D270, D441, D459, D491, D495, D501, D509, D654
- **Botst met jullie eigen controle:** deze ID's staan in de prompt als bevestigd en vervallen, maar hier geeft minstens één bron
  een andere maker, een eigen doelpunt of een andere volgorde: D005, D133, D388, D399, D411, D427, D444, D528, D538
- **Bronnen spreken elkaar tegen, met advies of uitleg in `opmerking`:** D031, D064, D120, D125, D129, D133, D150, D202, D241
- **Alleen andere minuten (179):** de overige duels met `klopt: false`.

Door Dave besloten (24-12-2026): D005 en D007 volgens de kranten, D113 (DOVO, 0-2) Gerrie Slagboom als maker.

## Oefenduels

- **Gelijk:** O01, O26, O34.
- **Andere uitslag:** O05 (Reuver 1-0), O30 (Loenermark 2-9). **Andere datum:** O10 (Leicester City, 3-8-1974).
- **Neutraal terrein:** O02 (Bracht), O13 (Sevenum), O20 (Kessel), O29 (Kronenberg).
- **Onzeker:** O16. Gevonden is VOS - VVV 0-2, waarschijnlijk op 8-8-1979; dat kan een ander duel zijn dan Witten 07.
- **Wel een vermelding, geen uitslag:** O31, O33, O36 (`gevonden: false`, met bron).

## Voorstel voor de verwerking

1. Beide JSON-bestanden omzetten naar `pipeline/wedstrijd_bronnen.json` (`velden` en `verschillen` per bron), met een script zoals
   `pipeline/kranten_scoreverloop_invoer.py`.
2. Waarden alleen wijzigen in `match_fix.json` als de bronregels uit AFSPRAKEN dat toelaten.
3. Afwijkende makers en strafschoppen eerst als lijst aan Dave voorleggen.
4. Daarna `docs/prompts/OVERZICHT.md` en `docs/STATUS.md` bijwerken.
