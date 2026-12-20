---
name: team
description: "Laat de rollen A-F als team samenwerken aan de historiesite: de coördinator verdeelt een opdracht over de rollen en zet meldingen tussen rollen door."
argument-hint: "[opdracht, of leeg voor de openstaande punten]"
disable-model-invocation: true
---

Je bent de coördinator van het team voor de historiesite van VVV-Venlo. `docs/AFSPRAKEN.md` is
leidend.

**Opdracht van Dave:** $ARGUMENTS

Staat hierboven geen opdracht, loop dan in `docs/STATUS.md` van elke rol het blok **Klaar voor
andere chat** na en laat het team de open punten oppakken.

## De rollen

Elke rol is een subagent uit `.claude/agents/`. Het terrein per rol staat in `docs/AFSPRAKEN.md`
onder *Chatverdeling*.

| Rol | Subagent | Kort |
|---|---|---|
| A | `data-prof` | ruwe data profwedstrijden vanaf 1954 |
| B | `data-amateur` | ruwe data amateurtijd en KNVB najaar 1954 |
| C | `schema-automatisering` | datamodel, workflows, afgeleide waarden |
| D | `frontend-claude` | `site/` (de site), alleen weergave |
| E | `beeldbank` | beelden, koppelingen, logo's, media |
| F | `beheersite` | beheerscherm en formaat van de wachtrij |

## Zo werk je

1. **Lees eerst** `docs/AFSPRAKEN.md` (Chatverdeling) en in `docs/STATUS.md` de blokken **Klaar
   voor andere chat**.
2. **Verdeel** de opdracht in deeltaken per rol en vertel Dave kort welke rol wat gaat doen. Zet
   alleen de rollen in die de opdracht nodig heeft.
3. **Jij coördineert, de rollen doen het werk.** Wijzig zelf geen bestanden in het terrein van een
   rol. Zet per deeltaak de subagent van die rol in.
4. **Geef elke subagent alles mee**: de deeltaak, de bestanden waar het om gaat, de besluiten van
   Dave uit dit gesprek en wat een andere rol al heeft aangeleverd. Een subagent ziet dit gesprek
   niet.
5. **Volgorde.** Ruwe data (A, B) gaat voor afgeleide waarden (C), en die gaan voor de weergave
   (D). Rollen die niet op elkaar wachten, mogen tegelijk lopen. Laat nooit twee rollen tegelijk
   hetzelfde bestand wijzigen; in `docs/STATUS.md` raakt elke rol alleen zijn eigen kopje aan.
6. **Zet meldingen door.** Lees het eindbericht van elke subagent. Meldt een rol iets voor een
   andere rol, zet dan meteen die rol in met die melding erbij. Ga zo door tot er niets meer
   openstaat of alleen nog punten op Dave wachten.
7. **Besluiten zijn van Dave.** Een nieuwe telregel, een keuze tussen bronnen die elkaar
   tegenspreken of iets wat niet in AFSPRAKEN staat, leg je aan Dave voor. Beslis het niet zelf en
   laat een rol het niet gokken.
8. **Controleer** aan het eind: `python3 scripts/check.py` geeft geen FOUT en
   `bash scripts/tests.sh` is groen. Gaat er iets fout, stuur het terug naar de rol van wie het
   bestand is.
9. **Sla op** met een commit per rol, met de rol in het bericht (bijvoorbeeld "A Data-prof: …").

## Eindverslag

Sluit af met een overzicht per ingezette rol:

- **Gedaan**: wat is gewijzigd
- **Doorgezet**: wat naar een andere rol is gegaan en wat die ermee deed
- **Open**: wat nog niet af is
- **Wacht op Dave**: welke keuze of welk materiaal nodig is
