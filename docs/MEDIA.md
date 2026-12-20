# Foto's en logo's

## Wat staat in de repository
Alleen **webversies**: alles wat de site echt toont.

| Soort | Map | Grootte |
|---|---|---|
| Spelers-/trainersfoto | `site/foto/<naam>.jpg` + `<naam>_t.jpg` | groot max. 1200 px lange zijde, thumb 360×480 |
| Selectiefoto / poster | `site/foto/selectie-JJJJ-JJJJ.jpg` + `_t.jpg` | groot max. 2000 px, thumb 1100 px breed |
| Clublogo | `site/logos/<club>.svg` (of `.png`) | SVG bij voorkeur |

Regels
- JPEG kwaliteit ~82, progressief; **max. 1 MB per bestand** (`scripts/check.py` waarschuwt).
- Bestandsnamen: kleine letters, koppeltekens, geen spaties of accenten (`huub-vercoulen.jpg`).
- Elk beeld staat in de beeldendatabank met een `bron`
  (bijv. "Foto: VVV-Venlo", "Foto: Voetbal International").

## Wat **niet** in de repository staat
- Originele scans en hoge-resolutiebestanden, en alle nieuwe beelden: die gaan via de
  R2-inbox naar Cloudflare R2 (zie `BEELDBANK-R2.md`).
  Git houdt elke versie van een bestand voor altijd bij; grote originelen maken de
  repository traag en GitHub raadt aan onder 1 GB te blijven en blokkeert bestanden boven 100 MB.

## Toestemming
- VVV-Venlo: selectie- en spelersfoto's van de club.
- Voetbal International: o.a. oude teamposters.
Foto's van andere bronnen alleen met vrije licentie (bijv. Wikimedia Commons) en met
naamsvermelding in de caption.
Voor logo's van tegenstanders staat de naamsvermelding in `pipeline/clublogos.json` (`bron`, `licentie`, `auteur`) en gaat
ze door naar `site/clublogos.json` → `naamsvermelding`.

## Nieuwe foto toevoegen
Via de R2-inbox, zie `BEELDBANK-R2.md`. Alleen als R2 nog niet is ingesteld:
1. Origineel buiten Git bewaren.
2. Webversie + thumbnail maken volgens de maten hierboven in `site/foto/`.
3. Record toevoegen in `pipeline/beelden/catalogus.json` en `python3 build_beelden.py` draaien
   (zie `BEELDEN.md`). `site/media.json` wordt daarbij automatisch gemaakt.
4. Committen; de site toont hem na de volgende publicatie.
