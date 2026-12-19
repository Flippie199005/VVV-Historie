# Videoteam: film "Van hand tot hand" (VVV-Venlo, op weg naar 125 jaar)

Een film van 66 seconden over de oorsprong van VVV-Venlo. Hoofdversie 9:16 (Instagram/TikTok),
daarna 16:9 (good-old.nl, historiesite). Het plan staat in [`REGIEPLAN.md`](REGIEPLAN.md), de
voortgang en alle bestaande resultaten in [`STATUS.md`](STATUS.md), de opdracht per onderdeel in
[`taken/`](taken/).

Dit team staat los van de rollen A–F van de historiesite en raakt hun terrein niet aan.

## Starten

Open een Claude Code-sessie op deze repository en typ:

```
/videoteam
```

of met een opdracht erbij, bijvoorbeeld `/videoteam doe taak 6 en 7` of `/videoteam keuzeronde`.
De coördinator leest `STATUS.md`, laat je eerst kiezen uit kandidaten die er al zijn, vraagt per
onderdeel akkoord op model en kosten, en zet daarna de agents tegelijk aan het werk waar dat kan.

## De agents

| Agent | Taken |
|---|---|
| `video-beeld` | 01 referentiestills, 03 ansichtkaart, 04 elftalfoto |
| `video-film1925` | 02 film VVV–PSV 1925 |
| `video-album` | 05 t/m 09, de albumshots |
| `video-geluid` | 10 voice-over, 11 muziek, 12 geluidseffecten |
| `video-montage` | 13 montage en export |

Elke taak draait als een eigen agent; taken van hetzelfde type mogen tegelijk lopen.

## Vereisten

- **fal.** De agents werken met de fal-tools (`mcp__Fal_MCP__*` of `mcp__fal__*`). Zie je die in
  de sessie niet, dan staat fal ook in `.mcp.json` van deze repository: kies in Claude Code `/mcp`,
  dan `fal`, dan *Authenticate*, en log in met je fal-account.
- **Eigen materiaal** (scan ansichtkaart, elftalfoto, film 1925, opname hoofdingang, gescande
  bijschriften, logo's, het nummer `05_Nummer_5`): wat al naar fal is geüpload, haalt een agent
  terug uit de invoer van de fal-jobs in `STATUS.md`. Wat nog niet op fal staat, voeg je toe aan
  de sessie als een agent erom vraagt.

## Afspraken voor dit team

1. **Kosten eerst.** Geen enkele fal-job zonder akkoord van Dave op model en geschatte kosten.
2. **Vaste modellen** (zie `STATUS.md`): zodat album, handen en ring overal hetzelfde blijven.
   Afwijken alleen na akkoord van Dave.
3. **Geen media-adressen in de repository.** De repository is openbaar. `STATUS.md` bevat alleen
   fal-request-ID's; de bestanden zelf haal je terug via je fal-account. Lokale bestanden staan
   in `werk/` (staat in `.gitignore`) en verdwijnen na de sessie.
4. **Alles moet opnieuw te maken zijn** uit fal-request-ID's plus de scripts in `scripts/`
   (composities, push-ins, kleur, montage). Een bewerking met ffmpeg of Python komt dus als script
   in de repository, niet alleen als los bestand.
5. **Dave kiest.** Een agent levert kandidaten; alleen Dave keurt goed. De keuze komt in
   `STATUS.md`.
6. Stijlregels en de BVB-check uit `REGIEPLAN.md` gelden voor elke taak.
