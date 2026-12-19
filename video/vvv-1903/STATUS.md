# Status videoteam

Alleen fal-request-ID's, geen media-adressen (de repository is openbaar). Een agent haalt een
resultaat terug met de fal-tools (`search_request_history` met het endpoint, of `get_job_recipe`
met het request-ID). Bij een job met twee uitvoerbeelden staat erbij welk beeld bedoeld is.

Statussen: **open** · **kandidaten** (Dave kiest) · **gekozen** · **klaar** (goedgekeurd eindresultaat).

## Vaste modellen

Gekozen op basis van wat Dave al gebruikt heeft (19-12-2026). Afwijken alleen na akkoord van Dave.

| Gebruik | Endpoint |
|---|---|
| Stills, opschonen, startbeelden | `fal-ai/nano-banana-3` en `fal-ai/nano-banana-3/edit` (2K, png) |
| Oude foto's animeren (taak 03, 04) | `fal-ai/minimax-h3-turbo/image-to-video` (1080P, prompt_expansion_mode disabled) |
| Albumshots (taak 05–09) | `fal-ai/happy-wan/prime/image-to-video` (1080p, 9:16, audio uit) |
| Film 1925 tussenbeelden | `fal-ai/film/video` |
| Film 1925 opschalen | nog niet gekozen: proeven met `fal-ai/topaz/upscale/video/precision` en `.../generative` |
| Voice-over | het tts-model en de stem van de luisterverhalen (opzoeken in de fal-geschiedenis) |
| Muziek, geluidseffecten | nog niet gekozen |

## Per taak

### 01 Referentiestills — kandidaten (A gekozen)
- **A** oude handen: **gekozen**. Het gekozen bestand (`ref_A_oude_handen.png`) is het
  `start_image_url` van de shot-1-jobs bij taak 05. Ontstaan uit `01a28e89-0ed7-7c81-80c7-52ed91035771`
  (nano-banana-3, 2 varianten) en bijgewerkt in `01a28e8a-e92b-7820-abf1-d2dbfd82fe8d` (edit: dikker album, 2 varianten).
- **B** jonge handen: kandidaten in `01a28e8e-4e1f-7881-b202-a233a6cb4eb7` (edit, 2 varianten). Dave kiest.
- **C** leeg blad: kandidaten in `01a28e8f-d54e-71b1-a29f-7744d244154e` (edit, 2 varianten), bijgewerkt in
  `01a28e97-0b17-7ea0-b148-da1b29e8a69b` (edit: fotohoekjes aangepast, 2 varianten; het blad kwam donker
  sepiabruin uit in plaats van zwart). Dave kiest en bevestigt de kleur van het blad.
- Open: 16:9-versies van A, B en C.

### 02 Film 1925 — kandidaten
- Vijf fragmenten geknipt op 16 bps en met tussenbeelden (`fal-ai/film/video`, 4 tussenbeelden):
  f06 toss `01a28e97-c150-7781-9cfd-6383d388f7b7`, f07 keeper `01a28e96-d04b-7940-b0ba-1f2fe1582f02`,
  f08 publiek `01a28e97-c14b-7983-8d39-748c4743f3a1`, f09 armen `01a28e97-c14d-76b3-83f1-be11d22ab5a1`,
  f10 gearmd `01a28e97-c14f-7450-b45e-c87534afe018`. Dave keurt goed.
- Eerdere proeven op een testfragment van 6 s: wissen met masker (`bria/bria_video_eraser/erase/mask`,
  3 delen: `01a28e51-cb4f-7172-a417-2558934a9ab4`, `01a28e51-caed-7cc3-8a05-b5613ce03196`,
  `01a28e51-cb4e-7752-b01a-4cad517d5a22`), opschalen (`01a28e54-2b4d-7d33-91a1-bb5130eb8e69` precision,
  `01a28e54-2b2d-7cf1-9fa2-f24e517d340c` generative) en inkleuren (`01a28e5d-238a-7581-a383-60207352ca73`,
  `01a28e5d-2367-71c3-bb56-7e587fbed1cd`). Inkleuren valt buiten het regieplan, tenzij Dave anders beslist.
- Open: keuze opschalen, sepiatoon, drie stills voor het filmstrookje (`film_still_1..3`).

### 03 Ansichtkaart Oranje Hotel — kandidaten
- Opgeschoond: `01a28e97-0b17-7710-9fab-ee0c7687ffe6` (gpt-image-2.6-sunburst/edit) en
  `01a28e97-0b59-7411-bdae-69271e6fe03f` (nano-banana-3/edit). De gekozen versie (`foto_schoon.jpg`) is het
  `image_url` van de animaties hieronder.
- Animaties 8 s: `01a28e9d-1848-7e83-93f3-1f80bccbc93f` (seed 125) en `01a28e9d-182d-7613-b1f6-cffc5a35d18c`
  (seed 1903). Dave kiest. Oudere proef (16:9, 5 s): `01a28e4c-b52d-79f2-8980-23443d88f585`.
- Open: compositie op het albumblad (ref C) met push-in.

### 04 Elftalfoto 1912–1913 — kandidaten
- Opgeschoond met Nano Banana 3 (keuze Dave): `01a28e97-ae2b-7720-bef7-1564478690ab` (2 varianten); de
  gekozen variant is het `image_url` van de animaties hieronder.
- Animaties 9 s ("one player tugs at his collar", besluit Dave): `01a28e9a-4fd7-7231-ae43-5bb2cb2b7561`
  (seed 1912) en `01a28e9a-503d-70a2-9221-56833419e85d` (seed 125). Dave kiest.
- Afgewezen proeven (wind, stilstaand): jobs van 19-12-2026 12:20–12:26.
- Open: compositie op het albumblad met zijwaartse beweging.

### 05 Shot 1, album open — kandidaten
- `01a28e9e-a996-7732-be8c-4c219bee42ac` en `01a28e9e-a8b8-7163-90a9-7207d4a65e3a` (happy-wan prime, 4 s, 9:16). Dave kiest.

### 06 Shot 3, bladzijde omslaan — open
### 07 Shot 5, filmstrookje — open (wacht op 01 en de stills uit 02)
### 08 Shot 11, De Koel — open (wacht op 01 B en een still van de hoofdingang)
### 09 Shot 13, "2028" — open (wacht op 01 B en C)
### 10 Voice-over — open
### 11 Muziek — open (wacht op `05_Nummer_5`)
### 12 Geluidseffecten — open
### 13 Montage — open (wacht op alles)

## Besluiten van Dave

- 19-12-2026: concept "Van hand tot hand"; 66 s; 9:16 eerst; afzender VVV + Good Old; op weg naar 125 jaar.
- 19-12-2026: per stap eerst model en kosten, dan akkoord; 2 varianten per ronde.
- 19-12-2026: elftalfoto opgeschoond met Nano Banana 3; animatie met "tugs at his collar".
- 19-12-2026: de taken in Claude Code laten uitvoeren door een videoteam van agents.
