# Beeldbank op Cloudflare R2

De beelden zelf (originelen in volle kwaliteit + webversies) staan op Cloudflare R2.
Het register met beschrijvingen en koppelingen blijft in deze repository
(`pipeline/beelden/catalogus.json`, zie `BEELDEN.md`).

```
R2-bucket vvv-historie-orginelen  (PRIVÉ)
  inbox/            hier zet je nieuwe beelden neer (+ optioneel foto.txt met uitleg)
  originelen/       volwaardige originelen, ongewijzigd, per beeld-ID
R2-bucket vvv-historie-beelden     (PUBLIEK via eigen domein)
  web/              webversie, max. 2000 px
  thumb/            thumbnail, max. 480 px
```

## Zo werkt het aanleveren
1. Sleep foto's of scans in de map `inbox/` van de bucket `vvv-historie-orginelen`
   (via het Cloudflare-dashboard, of voor grote aantallen met Cyberduck of rclone).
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
De 193 beelden die nu in `site/foto/` en `site/logos/` staan, blijven voorlopig in de
repository (samen ±20 MB). Ze kunnen later met één script naar R2 verhuizen; de
koppelingen veranderen daarbij niet.

## OneDrive-collectie beschrijven (december 2026)
De beelden uit Daves OneDrive zijn beschreven met `scripts/onedrive_beschrijf.py`: mapnamen geven seizoen en
wedstrijd (datum ±1 dag), bestandsnamen de bron (Delpher, Anefo/Nationaal Archief, ANP). Wat na bekijken is
aangevuld of gecorrigeerd staat per beeld in `pipeline/beelden/onedrive.tsv` (soort `weg` = dubbel, verwijderd).
Personen alleen gekoppeld als een bijschrift, krantenkop of Daves bestandsnaam ze noemt.
