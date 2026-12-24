# Beeldbank op Cloudflare R2

De beelden zelf (originelen in volle kwaliteit + webversies) staan op Cloudflare R2.
Het register met beschrijvingen en koppelingen blijft in deze repository
(`pipeline/beelden/catalogus.json`, zie `BEELDEN.md`).

## Opzet van de opslag

**Dienst: Cloudflare R2** (S3-compatibele objectopslag). Gekozen omdat er geen kosten zijn voor dataverkeer
naar bezoekers, de gratis laag 10 GB opslag bevat, en GitHub Actions er met gewone S3-tools (boto3) bij kan.
Cloudflare Images of Stream zijn niet nodig: de web- en thumbversies maakt de inbox-verwerking zelf.

```
R2-bucket vvv-historie-orginelen   (PRIVÉ, nooit publiek)
  inbox/<map>/<bestand>          hier komt nieuw materiaal binnen (+ optioneel <bestand>.txt of map.txt)
  originelen/<id>.<ext>          het origineel in volle kwaliteit, ongewijzigd (video: alleen het fragment)
  archief/<map>/<bestand>        overige stukken uit OneDrive (pdf, docx) die (nog) geen beeld zijn
R2-bucket vvv-historie-beelden     (PUBLIEK, via eigen domein https://beeld.goodoldvenlo.nl)
  web/<id>.jpg                   webversie, JPEG q82, langste zijde max. 2000 px
  web/<id>.mp4                   videofragment, H.264, max. 1280 px
  thumb/<id>.jpg                 thumbnail, max. 480 px
```

**Naamgeving.** Elk beeld krijgt één vaste ID uit de catalogus (`b0001`, `b0002`, …; nooit hergebruikt,
`_hoogste_id_ooit` houdt dat bij). Op R2 heet alles naar die ID; de oorspronkelijke bestandsnaam en map
blijven bewaard in `aangeleverd_als`. Zo hoeft er nooit iets hernoemd te worden, ook niet als een
beschrijving of koppeling verandert, en kan het publieke adres (eigen domein) later wijzigen zonder dat de
catalogus verandert: `opslag.json` → `web_basis_url` + `web/<id>.jpg`.

**Originelen en webversies.** Het origineel blijft ongewijzigd en privé (alleen bij video een uitgeknipt
fragment, zie hieronder). De site toont alleen `web/` en `thumb/`. `sha256` van het origineel voorkomt dat
hetzelfde bestand twee keer wordt opgeslagen; bij Delpher-foto's voorkomt `delpher_id` dat een tweede scan
van dezelfde krantenfoto erin komt.

**Video: alleen fragmenten** (besluit Dave 11-12-2026). Er worden geen hele video's opgeslagen. Een video
in de inbox heeft een `.txt` met `Fragment: 1:23-2:10` (meerdere: `1:23-2:10; 5:00-5:40`). Elk fragment
wordt een eigen record; origineel en webversie bevatten alleen dat stuk (`fragment_uit` = plek in de
aangeleverde video). Een video zonder Fragment-regel blijft in de inbox staan en wordt gemeld.
YouTube- en Beeld en Geluid-video's worden niet opgeslagen maar gelinkt (`url`, eventueel met `fragment`).

**Hele video's, vooraf beschreven** (besluit Dave 23-12-2026). Staat de bestandsnaam in
`pipeline/beelden/videos_aanlevering.json`, dan gaat de video zonder Fragment-regel heel en ongewijzigd naar
`web/<id>.mp4` (niet opnieuw samengeperst; eis: H.264, yuv420p, max. 1440 px breed). Er komt geen kopie in
`originelen/`, want dat zou hetzelfde bestand zijn. De beschrijving en koppelingen komen uit dat bestand, dus de
video is na de verwerking meteen beschreven; met `status: wacht_op_rechten` komt hij nog niet op de site.
Kopiëren vanaf OneDrive: workflow "OneDrive-link naar inbox" met `alleen = videos` en `pad = <map>`.

## Zo werkt het aanleveren
1. Sleep foto's of scans in de map `inbox/` van de bucket `vvv-historie-orginelen`
   (via het Cloudflare-dashboard; voor grote aantallen de workflow "OneDrive-link naar inbox", zie het migratieplan hieronder).
   Weet je wat erop staat? Zet er een tekstbestand naast met dezelfde naam:
   `1975 selectie.jpg` + `1975 selectie.txt`. Gebruik het sjabloon `docs/foto-sjabloon.txt`
   (regels `Soort:`, `Datum:`, `Seizoen:`, `Wedstrijd:`, `Personen:`, `Bijschrift:`, `Staand v.l.n.r.:`,
   `Bron:`, `Rechten:`, `Publiceren:` …; lege velden mogen). Een `map.txt` in een map geldt voor alle
   beelden in die map (bijv. per seizoen); een eigen `foto.txt` gaat daarboven. Losse tekst zonder
   sleutel wordt het bijschrift. De velden komen in de catalogus onder `aanlevering` (niet gepubliceerd).
   **Veel beelden tegelijk (bijv. vanaf OneDrive)?** Download de map in OneDrive (web) met
   *Downloaden*: je krijgt één zip. Geef die zip de naam van de map (bijv. `1976-77.zip`, want
   OneDrive noemt hem `OneDrive_1_<datum>.zip`) en sleep hem in `inbox/`. Niet uitpakken: de
   verwerking pakt de zip zelf uit en houdt de mappenstructuur aan (mapnamen helpen bij het
   beschrijven). Het dashboard neemt maximaal 100 bestanden per keer, een zip telt als één.
   Het dashboard neemt maximaal 300 MB per bestand. **Groter?** Maak in OneDrive een deellink van de map
   (of de zip): Delen → "Iedereen met de koppeling kan weergeven" → Link kopiëren. Start dan in GitHub
   Actions → "OneDrive-link naar inbox" → Run workflow met die link (of geef de link aan Claude). GitHub
   kopieert alles rechtstreeks van OneDrive naar `inbox/` (mappen blijven behouden) en start daarna de
   verwerking. Met `droog = 1` zie je eerst alleen wat erin zit. Zet de deellink daarna weer uit.
2. Elke nacht (of direct via Actions → "Beelden-inbox verwerken" → Run workflow) gebeurt automatisch:
   - dubbele beelden worden herkend en overgeslagen;
   - het origineel gaat ongewijzigd naar `originelen/`;
   - web- en thumbversie worden gemaakt in de publieke bucket;
   - er komt een record in de catalogus met status `te_beschrijven`.
3. Claude beschrijft het beeld (soort, datum, bron, bijschrift) en legt de koppelingen aan
   spelers, wedstrijden, seizoenen en clubs. Pas dan verschijnt het op de site.

Originelen zijn nooit publiek. De site toont alleen de webversies.

## Migratieplan vanuit OneDrive (zonder software op de werklaptop)

Op de werklaptop mag niets geïnstalleerd worden (geen rclone, Cyberduck of AzCopy). Alles gaat daarom via
de browser en GitHub Actions; de bestanden gaan van OneDrive rechtstreeks naar R2, niet via de laptop.

| Hoeveelheid | Route | Wat Dave doet |
|---|---|---|
| een paar foto's | Cloudflare-dashboard | bestanden in `inbox/` slepen (max. 100 per keer, max. 300 MB per bestand) |
| een seizoensmap tot ±300 MB | zip via het dashboard | in OneDrive (web) de map *Downloaden* → zip hernoemen naar de mapnaam (bijv. `1976-77.zip`) → in `inbox/` slepen |
| grote mappen of de hele collectie | workflow "OneDrive-link naar inbox" | deellink maken ("Iedereen met de koppeling kan weergeven") → Actions → Run workflow met de link; eerst met `droog = 1` |

Volgorde, per seizoensmap (de mappen per seizoen en per wedstrijd blijven in `aangeleverd_als` staan en
helpen bij het beschrijven):
1. **Proefrun:** workflow met `droog = 1` voor de hoofdmap. De log toont per map het aantal bestanden en
   de grootte, en de grootste bestanden. Zo kiezen we de volgorde.
2. **Per seizoen overzetten:** workflow met de link en `pad = <seizoensmap>` (meerdere: `1975-76;1976-77`).
   Het kopiëren start daarna vanzelf "Beelden-inbox verwerken". Liefst één tot een paar seizoenen per run.
3. **Beschrijven:** Claude (chat E) beschrijft de nieuwe records (`te_beschrijven`) met
   `scripts/onedrive_beschrijf.py` en `pipeline/beelden/onedrive.tsv`, en legt de koppelingen.
4. **Video's:** niet in één keer mee. Per video kiest Dave de fragmenten; daarna gaat de video met een
   `.txt` (`Fragment: …`) via `pad` naar de inbox. Zonder `pad` slaat de workflow video's over.
5. **Afvinken:** per seizoensmap in STATUS.md (chat E) noteren dat hij over is. De deellink daarna uitzetten.
   OneDrive blijft het eigen archief van Dave; er wordt daar niets gewijzigd of verwijderd.

Wat al in de catalogus staat (zelfde inhoud), wordt herkend en overgeslagen; een map twee keer overzetten
kan dus geen kwaad.

## Eenmalig instellen (Dave)

### 1. Cloudflare
1. Maak een (gratis) account op cloudflare.com en activeer **R2** (er wordt om een
   betaalmethode gevraagd, maar binnen de gratis laag betaal je niets).
2. Maak twee buckets: `vvv-historie-orginelen` en `vvv-historie-beelden`.
3. Maak in `vvv-historie-orginelen` een map `inbox`.
4. **Publiek adres voor `vvv-historie-beelden`:** koppel een eigen (sub)domein, bijv.
   `beelden.<jouwdomein>.nl` (bucket → Settings → Public access → Custom Domains).
   Het domein moet in hetzelfde Cloudflare-account staan. Het gratis `r2.dev`-adres is
   alleen bedoeld om te testen en wordt bij veel verkeer afgeremd.
   Ingesteld: `https://beeld.goodoldvenlo.nl` (20-12-2026). Het adres staat op één plek,
   `pipeline/beelden/opslag.json` → `web_basis_url`; wijzigen = daar aanpassen en opnieuw bouwen.
   Laat `vvv-historie-orginelen` privé.
5. R2 → **Manage API tokens** → Create API token, rechten *Object Read & Write*,
   beperkt tot de twee buckets. Noteer: Account ID, Access Key ID, Secret Access Key.

### 2. GitHub
Repository → Settings → Secrets and variables → Actions → **New repository secret**:
- `R2_ACCOUNT_ID`
- `R2_ACCESS_KEY_ID`
- `R2_SECRET_ACCESS_KEY`

Andere bucketnamen gekozen? Zet ze dan onder **Variables** als `R2_BUCKET_ORIGINELEN` en `R2_BUCKET_WEB`.

### 3. Doorgeven aan Claude
Het publieke adres uit stap 1.4. Claude zet dat in `pipeline/beelden/opslag.json`
(`web_basis_url`). Daarna kan de eerste foto in de inbox.

## Kosten
Binnen de gratis laag van R2 (10 GB opslag per maand, ruim voldoende lees- en schrijfacties,
geen kosten voor dataverkeer naar bezoekers) betaal je niets. Daarboven kost opslag
ongeveer $0,015 per GB per maand: 100 GB originelen is zo'n $1,35 per maand.

## Bestaande beelden
De beelden die nog in `site/foto/` staan (91 records, ±13 MB: spelersportretten, teamfoto's, een paar documenten) verhuizen met de
workflow "Beelden uit site/foto naar R2" (`beelden-naar-r2.yml`, script `pipeline/foto_naar_r2.py`). Het bestand uit de repository
wordt origineel (`originelen/<id>.jpg`) en webversie (`web/<id>.jpg`); de bestaande thumb wordt `thumb/<id>.jpg`. Het record krijgt
`opslag: r2`, `origineel`, `sha256` en `formaat`, en het oude pad komt in `aangeleverd_als`. ID's en koppelingen veranderen niet.
Daarna zijn ze ook te draaien en uit te snijden in het beheerscherm (`beelden_draaien.py` werkt alleen met beelden op R2).
De echte originelen staan buiten Git; er is dus niets beters om als origineel te bewaren.

Volgorde: (1) workflow met `droog = 1` (toont alleen wat er zou gebeuren), (2) met `droog = 0` (uploaden, catalogus aanpassen, site
publiceren; de bestanden in `site/foto/` blijven staan), (3) de site bekijken, (4) met `droog = 0` en `verwijder = 1`: de verhuisde
bestanden gaan uit `site/foto/`. Logo's (`site/logos/`) blijven sitebestanden.

## OneDrive-collectie beschrijven (december 2026)
De beelden uit Daves OneDrive zijn beschreven met `scripts/onedrive_beschrijf.py`: mapnamen geven seizoen en
wedstrijd (datum ±1 dag), bestandsnamen de bron (Delpher, Anefo/Nationaal Archief, ANP). Wat na bekijken is
aangevuld of gecorrigeerd staat per beeld in `pipeline/beelden/onedrive.tsv` (soort `weg` = dubbel, verwijderd).
Personen alleen gekoppeld als een bijschrift, krantenkop of Daves bestandsnaam ze noemt.

## Delpher-krantenfoto's (december 2026)
De krantenfoto's uit Delpher die Dave als VVV heeft aangemerkt, gaan als één zip naar de inbox. Het pakket
maakt `scripts/delpher_inbox_pakket.py` uit het concept (buiten de repo, want het bevat OCR-tekst) en
`pipeline/beelden/delpher_besluiten.json` (afgewezen, aangepast, te controleren). Per foto zit er een `.txt`
bij met soort, datum, bijschrift, bron, `Bron-url`, `Delpher-id` en `Koppelingen`; de inbox zet ze direct
beschreven in de catalogus (`Status: gecontroleerd`) en ze verschijnen na de verwerking op de site:
Delpher gaf toestemming (11-12-2026).

Tweede concept (15-12-2026, 588 foto's, vervangt dat van 11-12): `delpher_besluiten.json` is aangevuld en het script
slaat nu ook een persfoto over die in een andere krant al in de catalogus staat. Bij een wedstrijdfoto meldt het
een gekoppelde persoon die niet in de opstelling van die wedstrijd staat (vaak een fout in het krantenonderschrift).
De koppelingen mogen een positie hebben (`persoon:<id> (staand, 2e van links)`, zie `BEELDEN.md`). Het pakket
heet `delpher/<seizoen>/<bestand>` in de zip.

## Scans van posters en artikelen (december 2026)
Gescande VI-posters en tijdschriftartikelen gaan net als het Delpher-pakket als één zip met per scan een `.txt` naar de
inbox: bijschrift met het onderschrift per rij, `Koppelingen` met seizoen (of wedstrijd) en `persoon:<id> (positie)`,
`Bron`, `Fotograaf`, `Rechten` en `Status`. Een scan van een poster die al in de catalogus staat (bijv. als selectiefoto in
`site/foto/`), gaat niet nog eens de inbox in: dan krijgt het bestaande record de personen en de fotograaf. Eerste pakket:
`scans-vi-2026-12-15.zip` (14 scans, zie STATUS.md, E).

## Een beeld vervangen door een betere versie (15-12-2026)
Is er een betere scan van een beeld dat al in de beeldbank staat (hoger opgelost, completer, zonder beschadiging), zet
dan in het `.txt` ernaast alleen `Vervangt: b0057` (eventueel met `Fotograaf:`). De inbox zet het nieuwe origineel op
`originelen/<id>`, maakt nieuwe web- en thumbversies, en het record houdt zijn ID, bijschrift en koppelingen; het oude
bestand komt in `vervangen`. Stond het record al op R2, dan krijgen de nieuwe bestanden een nieuwe naam
(`web/<id>-v2.jpg`), omdat de oude in caches als onveranderlijk staan. Een onbekende ID blijft in de inbox staan en
wordt gemeld. Een oud bestand in `site/foto/` dat nergens meer gebruikt wordt, mag daarna uit de repository.
Eerste gebruik: `vervang-selectiefotos-2026-12-15.zip` (VI-posters 1983-84, 1984-85 en 1985-86, `b0071`, `b0057`, `b0058`).

## Een beeld van R2 verwijderen (21-12-2026)
Voor een beeld dat helemaal niet in de beeldbank hoort (bijv. geen VVV) en ook van R2 af moet:
1. In `pipeline/beelden/catalogus.json`: `status: afgewezen`, een `reden`, `r2_verwijderen: true` en de koppelingen weg.
   Het record blijft staan, zodat inbox (`sha256`) en NA-import (`na_id`) het niet opnieuw binnenhalen.
2. Op main de workflow **Beelden van R2 verwijderen** (`beelden-verwijderen.yml`, script `pipeline/r2_verwijderen.py`)
   starten met de beeld-ID's (komma-gescheiden). Eerst met `droog = 1`: toont per beeld welke sleutels weg zouden gaan
   (origineel in de bucket met originelen, webversie en thumbnail in de webbucket). Daarna met `droog = 0`.
   Alleen expliciete ID's, geen prefix of wildcard; een ID zonder `status: afgewezen` + `r2_verwijderen` wordt geweigerd.


## Een beeld privé maken (24-12-2026)
Voor een beeld dat niet meer publiek mag, maar wel bewaard blijft (besluit Dave 24-12-2026: alle foto's van de oude
historiesite). Gebruik hiervoor **niet** *Beelden van R2 verwijderen*: die verwijdert ook het origineel.
1. In `pipeline/beelden/catalogus.json`: `status: offline` en `alleen_prive: true` (nu alleen toegestaan bij
   `aanlevering: clubarchief (oude historiesite)`; de selectie staat in `pipeline/r2_prive.py`).
2. Op main de workflow **Beelden naar privé** (`beelden-prive.yml`, script `pipeline/r2_prive.py`) starten, eerst met
   `droog = 1` (standaard), daarna met `droog = 0`. Invoer `ids` is optioneel (leeg = alle geselecteerde records; een
   ID buiten de selectie wordt geweigerd). Per beeld: (a) het origineel in de bucket met originelen bestaat, is niet
   leeg en heeft de sha256 uit de catalogus; (b) web en thumb (ook gedraaide en eerdere versies) worden naar de bucket
   met originelen gekopieerd onder `prive-web/` en `prive-thumb/` en teruggelezen (grootte en sha256); (c) pas dan gaan
   ze uit de webbucket. Mislukt a of b, dan wordt dat beeld overgeslagen en gemeld en wordt er niets van verwijderd.
   Het origineel wordt nooit aangeraakt. Een tweede run meldt "al privé". Andere publieke sleutels met een van deze
   ID's in de naam worden alleen gemeld. De workflow schrijft niets in de repository.
