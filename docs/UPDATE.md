# Bijwerken na een VVV-wedstrijd

**Normaal gaat dit automatisch** (besluit Dave 12-12-2026): `wedstrijd-invoeren.yml` voert het duel
**een uur na afloop** in (besluit Dave 14-12-2026; afloop = aanvang + 115 minuten). De aanvangstijden staan in
`pipeline/aftraptijden.json` (chat A, twee bronnen per tijd); `scripts/aftrap_ophalen.py` haalt elke ochtend bij ESPN de
tijden van komende duels die daar nog niet in staan (naar `pipeline/aftrap.json`; bij een verschil volgt een melding in de
bouw); alles komt in `data.json` → `fixtures[].t`. Een tijd in `pipeline/fx_override.txt` wint van beide. Elk kwartier 's middags en 's avonds kijkt een kleine poort-job (alleen
`data.json` en `pipeline/aftrap.py`) of een duel aan de beurt is; alleen dan draait de invoer. Niet klaar (ESPN meldt het
duel nog niet als afgelopen, of het clubverslag staat er nog niet)? Dan volgt elk kwartier een nieuwe poging tot 6 uur na de
invoertijd, daarna nog drie keer per dag, tot 7 dagen na de speeldatum; daarna geldt het duel als verplaatst of afgelast
(zet het in `fx_override.txt`; `scripts/check.py` meldt het).
**Extra pogingen (19-12-2026, akkoord Dave "maak de invoer robuuster"):** GitHub slaat geplande runs soms uren over (19-12-2026: geen run
tussen 18:55 en 22:01 NL). Daarom wacht een kwartierrun die tot 45 minuten vóór de invoertijd valt tot die tijd, en probeert de invoer-job
het in dezelfde run opnieuw zolang ESPN of de tweede bron ontbreekt: tot 8 keer, elke 15 minuten (samen ± 2 uur; `NAPOGINGEN`,
`NAPOGING_PAUZE_MIN` en `VOORUIT_MIN` in `pipeline/aftrap.py`). `wedstrijd_invoeren.py` meldt dat met exitcode 75, alleen binnen het verse
venster (tot 6 uur na de invoertijd) en niet bij een run met `datum` of `droog`. Zonder twee bronnen gaat er niets in; na de laatste poging
stopt de run en gelden weer de geplande pogingen hierboven. Elke poging haalt Wikipedia opnieuw op. Een poging zonder tweede bron zet
de ESPN-eindstand in de log. Werkt pas als de workflow op `main` staat.
**Log bij het clubverslag:** de log van de invoer-job noemt hoeveel nieuwsberichten zijn bekeken en per bericht waarom het wel of niet als
verslag telt (niet op te halen, geen datum, datum niet 0-3 dagen na het duel, geen uitslagregel, doelpuntenlijst klopt niet, thuis/uit of
tegenstander past niet, of "verslag gevonden"). Getest zonder netwerk in `pipeline/test_club.py` (`club_kies`).
Voor elk gespeeld duel uit het programma dat nog niet in de data staat, haalt
`pipeline/wedstrijd_invoeren.py` de gegevens uit **ESPN** en het **clubverslag** op vvv-venlo.nl/nieuws
(besluit Dave 14-12-2026; de club plaatst het verslag veel sneller dan Wikipedia bijwerkt) en
zet alleen wat beide gelijk geven als item `nieuwe_wedstrijd` in de wachtrij
(`pipeline/beheer/wijzigingen.json`). `beheer-bouwen.yml` verwerkt de wachtrij, bouwt en publiceert.
Het clubverslag geeft uitslag, ruststand, doelpunten (met minuut en stand) en de opstelling met wissels van VVV, maar geen
kaarten, toeschouwers of scheidsrechter. Die vult de invoer daarna zelf aan (**fase 2**): zodra Wikipedia het duel heeft,
zet hij een tweede item `wedstrijd` in de wachtrij met wat ESPN en Wikipedia gelijk geven (scheidsrechter, toeschouwers,
en de kaarten in de opstelling); om het uur, tot 3 dagen na de speeldatum, hoogstens 3 keer per duel (`aftrap.aanvullend`); na de eerste
keer alleen zolang toeschouwers of scheidsrechter nog ontbreken (een aanvulling zet alleen in wat er nog niet staat). Staat het clubverslag er nog niet, maar Wikipedia wel, dan gaat het duel in één keer in met ESPN + Wikipedia.
**Twee-bronnenregel (besluit Dave 16-12-2026):** de automatische invoer is gewone brondata, geen "beheerinvoer van Dave". Bij een verschil in
toeschouwers of doelpuntminuten tussen ESPN en het clubverslag kiest hij niet voor één bron: hij zet ESPN er voorlopig in, noemt beide waarden in de
`samenvatting` en legt per bron vast wat die gaf (`waarnemingen`, ook in fase 2 voor Wikipedia). De bouw (`beheer_laag.py`, `gezag.py`) laat de
waarde staan die twee of meer bronnen geven; bevestigen twee bronnen de automatische waarde, dan blijft die. Eén bron tegen één blijft
onbeslist (`overschreven.json` → `onbeslist`, waarschuwing in `check.py`) tot er een derde bron bij komt, bijvoorbeeld Transfermarkt of voetbal.com via een
chat-item met `waarnemingen`. Alleen wat Dave zelf invoert (beheerscherm) of een chat op zijn uitdrukkelijk besluit (`besluit_dave: true`) wint van alle bronnen;
zie `beheer/LEESMIJ.md` en `docs/DATAMODEL.md` (Beheerlaag). `scripts/tests.sh` draait ook `test_bronnen.py`.
**Kaarten uit één bron (besluit Dave 19-12-2026):** kaarten mogen, net als toeschouwers en scheidsrechter, op één bron rusten. Fase 1 zet de
kaarten van ESPN er meteen in, ook als het clubverslag ze niet noemt ("kaart(en) alleen bij ESPN; ingevoerd (één bron is genoeg)"); geeft ESPN
geen kaarten, dan die van de tweede bron. Fase 2 neemt de kaarten van ESPN ook zonder Wikipedia, als het duel nog geen kaarten heeft. Elke bron
legt zijn kaarten vast in `waarnemingen.cd` (vaste sleutels, `gezag.kaart_sleutel`; een kaart die op ±1 minuut bij ESPN past, telt als dezelfde).
De bouw zet `een_bron_velden: ["kaarten"]` zolang maar één bron de kaarten geeft; bevestigt een latere bron (Wikipedia in fase 2, of een chat-item
met `waarnemingen`) dezelfde kaarten, dan vervalt die markering. Geeft een bron andere kaarten, dan blijven die van de site staan en volgt een
melding (`overschreven.json` → `onbeslist`, veld `cd (kaarten)`, waarschuwing in `check.py`). Fase 2 controleert alleen kaarten met de markering
"één bron"; kaarten van Dave of uit andere brondata worden nooit overschreven.
**Bron die één kaart bevestigt (20-12-2026, besluit Dave):** mist Wikipedia een kaart die ESPN wel geeft, en noemt een andere bron (bijv. een
krant) alleen die kaart, dan zet een chat een item `wedstrijd` (doel = wedstrijd-ID, `velden: {}`) met die bron (`velden: ["kaarten"]`, `notitie`, geen
naam van Dave) en `waarnemingen.cd` = `[{bron, w: [kaartsleutel], deel: true}]`, plus `besluit_dave: true` als Dave het besloot. `gezag.besluit_cd`
telt per kaart de bronnen; de melding in `onbeslist` en de markering "één bron" verdwijnen zodra elke kaart twee bronnen heeft. Voorbeeld:
VVV – Jong FC Utrecht 19-12-2026, De Stentor bevestigt de gele kaart van Oulad M'Hand (19').
Het clubverslag telt voor de tweede-bronregel als onafhankelijke bron (club zelf; ESPN is een databureau). Kan het
verslag niet worden gelezen of klopt de stand niet (doelpuntenlijst ≠ eindstand), dan wordt het genegeerd en wacht de invoer op
Wikipedia: zo wordt het nooit slechter dan voorheen. Tot er een tweede bron is, toont het startscherm "uitslag volgt". Wat maar
in één bron staat of verschilt, staat in de `samenvatting` van het wachtrij-item (tabblad Wachtrij in het
beheerscherm) en vult Dave daar aan. De parser staat in `club_parse` en wordt getest met `python3 pipeline/test_club.py`.

**Stand van het lopende seizoen (20-12-2026):** tot 20-12-2026 werd de stand alleen met de hand bijgewerkt (stap 5 hieronder,
`standings_vb.txt`); de automatische invoer raakte hem niet, dus na VVV – Jong FC Utrecht (19-12-2026) bleef de stand op 19 duels staan.
Nu draait `pipeline/stand_ophalen.py` aan het eind van elke invoer-job en 's ochtends in de job `stand` (als de invoer-job niet draaide).
Bronnen: de standings-API van **ESPN** (`site.api.espn.com/apis/v2/sports/soccer/ned.2/standings`) en de tabel onder "Stand" op de
**Wikipedia**-pagina van de competitie (opgehaald door `scripts/wikipedia_ophalen.py`). Twee-bronnenregel: alleen als beide voor elke club
dezelfde gespeeld/W/G/V/voor/tegen/punten geven, komt de stand als item `stand` in de wachtrij; `verwerk_wachtrij.py` zet hem in
`beheer_data.json` → `standen`, en `beheer_laag.standen()` legt hem over `tables[seizoen]` zolang `standings_vb.txt` niet verder is
(`src` "ESPN, Wikipedia", `bijgewerkt` = datum van de Wikipedia-stand). De plaats volgt uit de getallen (meeste punten, minste
verliespunten, doelsaldo, doelpunten voor); wijkt de volgorde van een bron af, dan staat dat in de `samenvatting`. Verschillen de
bronnen, of is een clubnaam niet te koppelen, dan gebeurt er niets en staat de reden in de log; de volgende run probeert het opnieuw
(Wikipedia wordt vaak een paar uur na het duel bijgewerkt). Getest zonder netwerk in `pipeline/test_stand.py`.

**Controleronde voetbalarchieven.nl (20-12-2026, akkoord Dave):** elke maandag (cron `41 4 * * 1`, of met de hand: "Wedstrijd automatisch
invoeren" met `controle = 1`) leest `pipeline/controle_va.py` de competitiepagina van het lopende seizoen op voetbalarchieven.nl (robots.txt
gevolgd, één pagina, minstens 1 s tussen verzoeken, user-agent `VVV-Historie-controle/1.0`). Die site loopt weken tot maanden achter; de ronde
vult dus niets nieuws in maar controleert achteraf. Per ingevuld competitieduel van VVV:
- **Toeschouwers:** de bron geeft ze als waarneming `a`. Twee bronnen tegen één beslissen dan een onbesliste waarde (`gezag.besluit_getal`).
- **Rode kaarten:** een rode kaart die ook op de site staat, wordt een deelwaarneming `cd` (`deel: true`), met de sleutel van de site, want
  de bron geeft geen minuut.
- **Uitslag, scheidsrechter en doelpuntenmakers:** de uitslag, de scheidsrechter (alleen op achternaam, met een kleine spellingsmarge) en
  de volgorde van de doelpuntenmakers worden vergeleken. Bij verschil volgt een melding in de `samenvatting`.

Alleen als het iets toevoegt, komt er een item `wedstrijd` (velden leeg, `door: "automatisch (controle voetbalarchieven.nl)"`, `controle` =
vingerafdruk) in de wachtrij. Dat is zo bij een waarneming die de bouw gebruikt (het veld staat in de beheerlaag met gezag `bron`, en heeft nog
geen twee gelijke bronnen of de bron geeft iets anders) of bij een melding. Hetzelfde item komt bij een volgende run niet opnieuw.
Daves invoer wordt nooit geraakt. De bron komt in `bronnenlijst` met wat hij bevestigt. Getest in `pipeline/test_controle_va.py`.

**Oefenduels (besluit Dave 24-12-2026):** ESPN heeft geen oefenduels, dus de invoer hierboven pakt ze niet op. Na de stand (in de
invoer-job en 's ochtends in de job `stand`) leest `pipeline/oefenduels_invoeren.py` de sectie *Oefenwedstrijden* van de Wikipedia-pagina
"VVV-Venlo in het seizoen …" van het lopende seizoen (`data.json` → `squad.s`; niet die van VVV-Venlo O21). Elk oefenduel met een eindstand,
een uur na afloop (`aftrap.invoertijd`, aanvangstijd uit de datumregel, anders 20:00), dat nog niet in `data.json` staat en nooit eerder in de
wachtrij stond (ook niet afgewezen), wordt:
- **ingevoerd** (`nieuwe_wedstrijd`, `c` "V", status `nieuw`) als het **clubverslag** op vvv-venlo.nl dezelfde uitslag geeft (alleen gezocht
  tot 3 dagen na het duel; ouder staat het niet meer in het nieuwsoverzicht). Samenvoegen met dezelfde veldregels als hierboven
  (`samenvoegen`, eerste bron Wikipedia). Onbekende VVV-spelers (bijv. proefspelers) worden geen nieuwe persoon; dan blijven opstelling en
  doelpunten leeg (melding in de `samenvatting`). ESPN-berichten over oefenduels zijn er niet, dus Wikipedia + ESPN komt niet voor;
- anders een **voorstel**: zelfde item, maar status `voorstel`, met alleen uitslag, en waar Wikipedia ze geeft ruststand, toeschouwers,
  scheidsrechter en aanvangstijd. `verwerk_wachtrij.py` verwerkt alleen status `nieuw`; Dave keurt het voorstel goed in het beheerscherm
  (status `nieuw`, dan telt het als zijn invoer) of wijst het af.
`door` is `automatisch (oefenduel)`. Met `droog = 1` alleen tonen. Getest zonder netwerk in `pipeline/test_oefenduels.py` (op de opgeslagen
pagina `pipeline/wikipedia/VVV-Venlo in het seizoen 2026_27.txt`).

De stappen hieronder zijn de **handmatige terugvaloptie** (bijv. een bekerduel dat ESPN niet heeft, of als
een bron langer dan een paar dagen niets geeft).

`site/data.json` is de enige databron van de site. Alle afgeleide waarden worden daaruit door de
pipeline berekend: `site/stats.json` (`build_stats.py`: tellingen, debuut/afscheid, trainers,
scheidsrechters, tijdlijn, stadions) en `site/week.json` (`build_week.py`: jubilea, mijlpalen,
weetjes, volgende wedstrijd). De site rekent die niet zelf uit. Er is geen tweede updatebestand.

## 0. Werkmap
`pipeline/base_v1.xlsx` is een tussenbestand van `build.py` voor `build_data.py` (niet in git; draai dus altijd eerst `build.py`).
Werk in een clone van deze repository. Alle bronbestanden staan in `pipeline/`;
`pipeline/site` verwijst naar `../site`, dus de scripts schrijven direct naar de site.
`pip install openpyxl --break-system-packages` en `cd pipeline && npm i` (jsdom) als ze ontbreken. Alle tests samen: `bash scripts/tests.sh` (draait ook in `pages.yml`; faalt een test, dan wordt er niet gepubliceerd).
Alle commando's hieronder draaien vanuit `pipeline/`.

## 1. Is er iets nieuws?
Bepaal de officiële VVV-wedstrijden (competitie, beker, play-offs) die gespeeld zijn na de
laatste datum in `build.py` (lijst `s2627`, plus de bekerregels eronder).
Geen nieuwe gespeelde wedstrijd -> stop, publiceer niets.
Uitgesteld/afgelast -> zet een regel in `fx_override.txt` (oude datum|nieuwe datum|aftrap|deel naam|notitie).

## 2. Gegevens verzamelen — altijd uit minstens twee onafhankelijke bronnen
- voetbal.com wedstrijdverslag (link staat in `wf.txt`, kolom 11): opstellingen, wissels,
  kaartminuten, doelpunten, toeschouwers, scheidsrechter. Alleen via Claude in Chrome.
- Transfermarkt wedstrijdverslag `https://www.transfermarkt.nl/spielbericht/index/spielbericht/<id>`
  (id = kolom 10 in `tm.txt`): uitslag, rust, toeschouwers, scheidsrechter, plek in de stand. Via Chrome.
- ESPN (in Chrome: https://site.api.espn.com/apis/site/v2/sports/soccer/ned.2/teams/3731/schedule?season=<jaar>
  en daarna `/summary?event=<id>`): doelpunten, wissels, kaarten, gemiste strafschoppen.
- Clubverslag vvv-venlo.nl/nieuws (WebFetch): opstelling, wissels, bijzonderheden.
Zet alleen gegevens in die door twee bronnen bevestigd worden. Wijken bronnen af: voor kaartminuten
geldt voetbal.com, voor de rest het clubverslag; noem het verschil in de samenvatting.

## 3. Bestanden aanpassen (zie de regels van de vorige wedstrijd als voorbeeld)
1. `build.py`: voeg ("JJJJ-MM-DD", thuis, uit, "T-U") toe aan `s2627` (V = "VVV-Venlo"). Beker: aparte rows.append zoals Vitesse.
2. `tm.txt`: vervang de regel van die speelronde (kolom 3 = ronde) door de gespeelde versie:
   trainer, publiek, "T:U", "Stadion | N toeschouwers Scheidsrechter: Naam",
   doelpunten `H|min|T:U|naam;A|...`, kaarten `H|min|gelb|naam;A|min|rot|naam`.
3. `wf.txt`: vul in de regel van die ronde W/D/L (vanuit VVV), "VVV:TEGEN" + ruststand vanuit VVV
   aan elkaar, en de ruststand (zie de regel van FC Den Bosch als voorbeeld).
4. `lu_vb.txt`: nieuwe regel `datum¦THUIS¦UIT`, per speler `S~naam~goalminuten~yellow~wisselminuut`
   (`B~` voor wissels; ongebruikte wissels mogen erbij).
5. `standings_vb.txt`: vervang het blok `#2026-2027` door de actuele stand van voetbal.com (alleen nodig als de automatische stand uit
   ESPN + Wikipedia niet kwam; een stand in `standings_vb.txt` die verder is, wint).
6. `match_fix.json` (sleutel "datum|tegenstander"): strafschop (`"f":"pen"` in ev), bijzonderheden in "note".
7. `mp.txt`: gemiste/gestopte strafschoppen.
8. `cards_raw.txt` (één regel, tokens met spatie ertussen): voeg `JJMMDD:` toe met per kaart `minuut[p+extra]` +
   `y`/`z`/`r` (geel/geel-rood/rood) voor VVV gevolgd door de achternaam, hoofdletter `Y`/`Z`/`R` zonder naam voor de
   tegenstander, bijv. `261204:38yBlok,63yOdriss,23Y,40Y`. Zonder deze stap hebben de kaarten geen minuut en staan ze
   niet in de tijdbalk.
9. `kaarten_tegenstander.txt`: per kaart van de tegenstander `JJJJ-MM-DD¦minuut¦y|yr|r¦naam` (minuut met `+`, bijv. `90+3`).

## 4. Bouwen en testen
`python3 build.py && python3 build_data.py && python3 build_stats.py && python3 build_week.py && python3 build_beelden.py && python3 build_controle.py` en daarna `node test.js` (geen "fail"/"Error").
Controleer de nieuwe wedstrijd in site/data.json (uitslag, ev, lu, a, rf) en de stand.
`site/week.json` → `achterstand` moet daarna leeg zijn (anders mist er nog een gespeeld duel).
Speelde VVV niet in zijn eigen stadion of uit niet in het vaste stadion van de tegenstander, zet de
speelplaats dan in `stadions.json` → `wedstrijden` (met bron).

## 5. Publiceren
1. `python3 ../scripts/check.py` vanuit `pipeline/` (of `python3 scripts/check.py` vanuit de root): geen FOUT.
2. Commit alleen de gewijzigde bronbestanden in `pipeline/` plus `site/data.json` en
   `site/version.json`, `site/stats.json`, `site/week.json` (en `personen_ids.tsv`, `site/beelden.json`, `site/media.json` als die
   veranderd zijn), met als bericht `Update na <tegenstander> (<datum>)` en de
   afwijkingen tussen bronnen in de beschrijving.
3. Push naar `main`. GitHub Pages publiceert de site automatisch (`pages.yml`). Die workflow
   weigert te publiceren als `stats.json` niet overeenkomt met `build_stats.py`, en bouwt
   `week.json` bij elke publicatie en elke maandagochtend opnieuw voor de actuele week.
Nooit `site/index.html`, `site/assets/` of `site/verhalen/` wijzigen in een automatische run (dat is de site, rol D).

### Overgang
Zolang de site nog niet via GitHub Pages live staat, wordt dezelfde `data.json` en `version.json`
ook in de bestaande artifact "Historie VVV-Venlo" gezet (publish_files, slug
6e70c9db-4f19-48fa-a402-5bcfe94b9bc9, mode patch). De repository is altijd de bron;
de artifact krijgt een kopie. Zodra Pages live is, vervalt deze stap.

## Bronnen vastleggen
Controleer je een wedstrijd met een extra bron (krant, knipsel, boek, website), zet die dan in `pipeline/wedstrijd_bronnen.json` met de gegevens die ermee gecheckt zijn (`velden`) en waar de bron afwijkt van de site (`verschillen`). Dat komt als `bronnenlijst` bij de wedstrijd en in `docs/CONTROLE.md`.

## Workflows (GitHub Actions) – overzicht
Er is één weg naar de site: **`pages.yml` ("Controleren en publiceren")** zet de site online. Al het
andere bouwt of haalt op en start daarna `pages.yml`.

| Workflow | Start | Wat |
|---|---|---|
| `pages.yml` – Controleren en publiceren | push die `site/` raakt, elke ochtend 04:23 en avond 19:53 UTC, met de hand, of vanuit een andere workflow | controleert (beelden, stats, `check.py`, de tests via `scripts/tests.sh`), bouwt `week.json`, zet de cacheversie, **publiceert de site** |
| `beheer-bouwen.yml` – Beheer bouwen | elke push in `pipeline/` (brondata, beheerscherm, wachtrij) of `scripts/check.py`, of met de hand | verwerkt de wachtrij, bouwt alles opnieuw, slaat op en start `pages.yml` |
| `beelden-inbox.yml` – Beelden-inbox verwerken | elke nacht 03:17 UTC of met de hand | nieuwe beelden uit de R2-inbox, slaat op en start `pages.yml` |
| `onedrive-inbox.yml` – OneDrive-link naar inbox | met de hand (deellink) | kopieert naar de R2-inbox en start `beelden-inbox.yml` |
| `archieffotos.yml` – Archieffoto's ophalen | met de hand (archief: Gemeentearchief Venlo of Nationaal Archief; proefrun met `droog` = 1) | foto's naar R2 en catalogus, slaat op en start `pages.yml` |
| `beelden-draaien.yml` – Beelden draaien | vanzelf als `pipeline/beelden/catalogus.json` op `main` verandert (een push vanuit een andere workflow start hem niet), of met de hand | beelden met `"draai": 90/180/270` krijgen een gedraaide webversie en thumbnail op R2, slaat op en start `pages.yml` (`docs/BEELDEN.md`) |
| `wedstrijd-invoeren.yml` – Wedstrijd automatisch invoeren | elk kwartier van 14:00/15:00 tot middernacht (Venlo-tijd; poort-job kijkt of een duel een uur na afloop aan de beurt is), 3x per dag 's ochtends voor achterstand en aanvangstijden, of met de hand (datum, proefrun) | gespeeld duel uit ESPN + clubverslag (daarna aangevuld met Wikipedia) in de wachtrij, stand, oefenduels uit de Wikipedia-oefentabel (met clubverslag ingevoerd, anders als voorstel), aanvangstijden van komende duels uit ESPN; daarna `beheer-bouwen.yml` |
| `bronnen-ophalen.yml` – Bronpagina's ophalen | maandag 03:47 UTC (Wikipedia, lopend seizoen) of met de hand (Wikipedia/RSSSF, seizoenen) | slaat de pagina's op en start `beheer-bouwen.yml` |

Opslaan vanuit een workflow gaat via `scripts/opslaan.sh` (bij een gelijktijdige push tot 3 pogingen; botsen alleen gegenereerde `site/*.json`-bestanden, dan neemt het de versie van `main` en bouwt opnieuw (`OPNIEUW_BOUWEN`, aan in `archieffotos.yml` en `beelden-inbox.yml`); botst een bronbestand, dan stopt de poging zonder half samengevoegde staat).
Een push die alleen `pipeline/`, `docs/`, `beheer/` of `.md`-bestanden raakt, start `pages.yml` niet
rechtstreeks: bij brondata doet `beheer-bouwen.yml` dat na de bouw.
