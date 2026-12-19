# Taak 13 – Montage en export

Agent: `video-montage` · Hangt af van: alle andere taken, de gescande bijschriften, de logo's en de
eigen opname van de hoofdingang

Werkt met ffmpeg en Python; fal is hier niet nodig. Alle bewerkingen als script in
`scripts/montage.py` (of vergelijkbaar), zodat de montage opnieuw te bouwen is. Eerst een ruwe
versie zonder ondertitels, daarna de afwerking.

## Montagelijst (9:16, 1080x1920, 25 bps)

| Tijd | Bestand | Toevoeging / overgang |
|---|---|---|
| 0:00–0:04 | `s01_album_open.mp4` | doorlopend in shot 2 |
| 0:04–0:12 | `s02_ansichtkaart.mp4` | potlood "Oranje Hotel, Venlo, 1903"; cut op de dichtgaande deur |
| 0:12–0:14 | `s03_bladzijde.mp4` | |
| 0:14–0:23 | `s04_elftal.mp4` | potlood "V.V.V. 1912-1913" |
| 0:23–0:27 | `s05_filmstrook.mp4` | potlood "V.V.V. - P.S.V. 1925"; het beeldje wordt f06 |
| 0:27–0:31 | `f06_toss.mp4` | |
| 0:31–0:36 | `f07_keeper.mp4` | |
| 0:36–0:40 | `f08_publiek.mp4` | iets vertraagd |
| 0:40–0:43 | `f09_armen.mp4` | iets vertraagd |
| 0:43–0:48 | `f10_gearmd.mp4` | laatste seconde vertraagd; zoom-out (0,5 s) die overvloeit in s11a |
| 0:48–0:49,5 | `s11a_omslaan.mp4` | |
| 0:49,5–0:53 | `s11b_foto_dekoel.mp4` | balpen "De Koel" |
| 0:53–0:58 | eigen opname hoofdingang | sepia loopt in 3 s over naar natuurlijke kleur; cut op de muziek |
| 0:58–1:02 | `s13_lege_bladzijde.mp4` | met "2028"; fade naar zwart karton |
| 1:02–1:06 | eindkaart | VVV-logo, "Sinds 1903", klein Good Old; rustig, geen gimmick |

- f06–f10 zijn 4:3: schermbreed op een bijna zwarte achtergrond met lichte korrel, niet bijsnijden.
- Alles in dezelfde sepiatoon en korrel, behalve het kleurmoment.
- Bijschriften als gescande potloodtekst op het blad, meebewegend met de camera.
- Ondertitels uit `VVV_1903.srt`: eenvoudige schreefloze letter, wit, op ca. 70% hoogte; niets in
  de onderste 20% en niet tegen de rechterrand.

## Geluid
- vo01–vo09 op de tijden uit het srt-bestand, droog en warm.
- `muziek_66s.wav` eronder, 6–8 dB zachter waar de stem spreekt.
- `sfx_klok` 0:00–0:14, `sfx_kaft` 0:01, `sfx_blad` 0:12 en 0:48, `sfx_filmgeratel` 0:25,
  `sfx_fluit` bij de toss, `sfx_publiek_1925` gedempt 0:27–0:48 met `sfx_bal` bij de keepersactie,
  `sfx_stadion_nu` 0:53–0:58, `sfx_potlood` en `sfx_potlood_neer` in shot 13.
- Eindkaart bijna stil: uitklinkende pianotoon en vo09. Eindmix rond -14 LUFS.

## Lever
`VVV_1903_9x16.mp4` (ondertitels ingebrand), `VVV_1903_9x16_clean.mp4`, `VVV_1903.srt`. Zodra de
16:9-albumshots er zijn: `VVV_1903_16x9.mp4`.
