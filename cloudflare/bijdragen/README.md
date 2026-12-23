# Bijdragenformulier (Cloudflare Worker)

Besluit Dave 23-12-2026: bezoekers kunnen via de site informatie, foto's, documenten en beelden
insturen. Deze Worker ontvangt het formulier, zet alles in de **privé**-bucket en stuurt een melding.

**Stand (23-12-2026):** ingericht en getest. De Worker `vvv-historie-bijdragen` draait op
`https://bijdragen.goodoldvenlo.nl` (uitgerold vanaf commit 9f56471); beide secrets, Email Routing
(`Info@Good-Old.nl` bevestigd) en de lifecycle-regel staan aan. De site (`https://goodoldvenlo.nl`)
gebruikt hem via `BIJDRAGEN` in `site/assets/app.js`. `[observability]` in `wrangler.toml` (logboek in
het dashboard) is daarna toegevoegd en wordt pas actief na een nieuwe uitrol (`npx wrangler deploy`).
Let op: **elke wijziging in deze map vraagt een nieuwe uitrol**; een push naar GitHub doet dat niet.
De inrichtstappen hieronder blijven staan als naslag.

Grote bestanden (video's) moeten kunnen, maar één Worker-verzoek is max. 100 MB. Daarom gaan
bestanden **in stukken van 50 MB** via de R2-multipart-API van de binding (geen S3-sleutels, geen
CORS op de bucket nodig). Er is één route; het oude enkele POST bestaat niet meer.

**Grenzen:** max. 20 bestanden, max. 2 GB per bestand, max. 5 GB samen; jpg, png, webp, tif, pdf,
mp4, mov. Naam, e-mail, bericht en het vinkje `toestemming` zijn verplicht.

### Endpoints

Alle antwoorden zijn JSON: `{"ok": true, …}` of `{"ok": false, "fout": "…"}` (Nederlands, te tonen aan
de bezoeker). Alleen de sites in `TOEGESTANE_ORIGINS` mogen het adres aanroepen (CORS).

1. **`POST /start`** (JSON): `naam`, `email`, `bericht`, optioneel `wedstrijd`, `seizoen`, `persoon`,
   `toestemming: "ja"`, `website` (honeypot, leeg), `cf-turnstile-response` en
   `bestanden: [{naam, grootte, type}]` (grootte in bytes). Controleert Turnstile (één keer, hier), de velden
   en de grenzen, maakt de map `inbox/inzending-<JJJJMMDD-HHMMSS>-<id>/` (UTC) met `map.txt` en een
   `inzending.json` met `status: "bezig"`, en per bestand een multipart-upload. Antwoord:
   `{ok, id, token, deelgrootte, uploads: [{bestand, origineel, key, uploadId, delen}]}`. `bestand` is de veilige
   naam in de map; `token` is een upload-token (HMAC-SHA256 met `UPLOAD_SLEUTEL`), 6 uur geldig en alleen
   voor deze inzending.
2. **`PUT /deel?id=&bestand=&uploadId=&nr=&token=`**: het ruwe stuk als body (`application/octet-stream`).
   Stuk `nr` loopt van 1 t/m `delen`; elk stuk is precies `deelgrootte` bytes, het laatste de rest
   (`bestand.slice((nr-1)*deelgrootte, nr*deelgrootte)`). Antwoord `{ok, nr, etag}`. Mislukt een stuk, stuur
   dan alleen dat stuk opnieuw (zelfde `nr`).
3. **`POST /klaar`** (JSON): `{id, token, delen: {<bestand>: [{nr, etag}, …]}}`. Rondt elke upload af,
   zet `inzending.json` op `status: "klaar"` en stuurt de meldingsmail. **Pas na /klaar telt de inzending.**
   Een tweede /klaar geeft gewoon `ok`. Zonder bestanden: `/start` met `bestanden: []` en meteen
   `/klaar` met `delen: {}`.
4. **`POST /afbreken`** (JSON): `{id, token}`. Breekt de uploads af en maakt de map leeg.

### Wat er in de map komt

- de bestanden (veilige namen, dubbele namen krijgen `-2`);
- `map.txt` in het formaat van `pipeline/verwerk_inbox.py` (zie `docs/foto-sjabloon.txt`):
  `Bron: inzending via bijdragenformulier, <naam>`, `Rechten: toestemming gekregen`, `Publiceren: ja`,
  eventueel `Seizoen:`, `Wedstrijd:`, `Personen:`, en het bericht als één regel `Opmerking:`. **Geen
  e-mailadres** (alle map.txt-velden gaan als `aanlevering` mee naar de catalogus) en **geen**
  `Status:`/`Koppelingen:`: de beelden komen binnen als `te_beschrijven` en Claude beschrijft en koppelt
  ze (CLAUDE.md, "Beelden uit de inbox"). `map.txt` staat er al vanaf /start, zodat een bestand dat al
  klaar is als de nachtelijke inboxronde draait, toch bron en rechten heeft;
- `inzending.json` met alle velden, ook het e-mailadres en de upload-ID's (blijft alleen in de privé-bucket).

Na /klaar gaat er een mail naar `MELDING_AAN` met naam, e-mail (als Reply-To), bericht, bestandsnamen
en groottes en de inboxmap. Lukt de mail niet, dan is de inzending toch bewaard (fout in de Worker-log).

Onvoltooide uploads (bezoeker haakt af) ruimt de lifecycle-regel van stap 6 hieronder op.

De inboxronde (`beelden-inbox.yml`) verwerkt de map daarna zoals elke andere inboxmap. Let op:
een **pdf** wordt daar (nog) niet verwerkt en blijft in de inbox staan; een **video** zonder
`Fragment:`-regel ook (besluit Dave 11-12-2026). Die handelt de beeldbank (rol E) met de hand af.

## Bestanden

| bestand | wat |
|---|---|
| `worker.js` | de Worker (endpoints, Turnstile, R2-multipart, mail) |
| `lib.js` | validatie, stukken, upload-token, map.txt, inzending.json, mail (zonder Cloudflare-afhankelijkheden) |
| `wrangler.toml` | naam, variabelen, R2- en mailbinding; **geen geheimen** |
| `test.mjs`, `test_inbox.py` | tests (in `scripts/tests.sh`); `test.mjs` draait ook de hele route tegen een nagemaakte R2; `test_inbox.py` leest de map.txt met `verwerk_inbox.py` |

Configuratie:

| naam | soort | waarde |
|---|---|---|
| `TOEGESTANE_ORIGINS` | variabele | `https://goodoldvenlo.nl,https://www.goodoldvenlo.nl,https://flippie199005.github.io` |
| `MELDING_AAN` | variabele | `Info@Good-Old.nl` |
| `MELDING_VAN` | variabele | `bijdragen@goodoldvenlo.nl` |
| `TURNSTILE_SECRET` | **secret** | geheime sleutel van de Turnstile-widget (nooit in de repo) |
| `UPLOAD_SLEUTEL` | **secret** | willekeurige lange tekst om upload-tokens te ondertekenen (nooit in de repo) |
| `ORIGINELEN` | R2-binding | bucket `vvv-historie-orginelen` |
| `MELDING` | send_email-binding | bestemming `Info@Good-Old.nl` |

## Inrichten in Cloudflare (naslag; gedaan op 23-12-2026)

Nodig: een Cloudflare-account met `goodoldvenlo.nl` en de bucket `vvv-historie-orginelen`
(bestaat al, zie `docs/BEELDBANK-R2.md`), en Node.js op de computer.

1. **Email Routing aanzetten** op `goodoldvenlo.nl` (dashboard → domein → Email → Email Routing).
   **Let op:** Email Routing zet eigen MX-records op het domein. Kijk eerst bij DNS of
   `goodoldvenlo.nl` al MX-records heeft (mail die nu al op dat domein binnenkomt): die zou dan
   niet meer aankomen. Is er al mail op het domein, zet Email Routing dan niet aan zonder dat eerst
   uit te zoeken (bijv. Email Routing op een subdomein, als het dashboard dat aanbiedt). Geen
   MX-records = geen probleem.
2. **Bestemmingsadres bevestigen**: Email Routing → Destination addresses → `Info@Good-Old.nl`
   toevoegen en de bevestigingsmail in die mailbox aanklikken. Zonder bevestiging stuurt de
   Worker geen mail (de inzending wordt wel bewaard).
3. **Turnstile-widget maken**: dashboard → Turnstile → Add widget. Hostnames: `goodoldvenlo.nl`,
   `www.goodoldvenlo.nl` en `flippie199005.github.io`; modus *Managed*. Noteer de **site key**
   (openbaar, voor de site) en de **secret key** (geheim).
4. **Worker uitrollen** vanuit deze map:
   ```
   cd cloudflare/bijdragen
   npx wrangler login
   npx wrangler deploy
   ```
   `wrangler.toml` legt de R2-binding (`ORIGINELEN`), de mailbinding (`MELDING`), het eigen adres en
   `[observability]` vast. Dezelfde opdracht rolt ook elke latere wijziging uit.
5. **Secrets zetten**:
   ```
   npx wrangler secret put TURNSTILE_SECRET
   npx wrangler secret put UPLOAD_SLEUTEL
   ```
   Bij de eerste: plak de secret key van stap 3. Bij de tweede: een nieuwe willekeurige tekst van
   minstens 32 tekens (bijv. uit `openssl rand -base64 32`); die hoeft niemand te onthouden.
6. **Lifecycle-regel op de bucket** (ruimt afgebroken uploads op): R2 → `vvv-historie-orginelen` →
   Settings → Object lifecycle rules → Add rule: naam `afgebroken uploads`, prefix `inbox/`, actie
   **"Abort incomplete multipart uploads" na 1 dag**. Geen andere actie (niets verwijderen).
7. **Eigen adres**: met de regel `routes = [{ pattern = "bijdragen.goodoldvenlo.nl", custom_domain = true }]`
   maakt `wrangler deploy` het adres zelf aan (of: Worker → Settings → Domains & Routes → Add →
   Custom domain).
8. **Testen** (zonder geldig Turnstile-token komt er een nette weigering terug):
   ```
   curl -i -X POST https://bijdragen.goodoldvenlo.nl/start \
     -H "Origin: https://goodoldvenlo.nl" -H "Content-Type: application/json" \
     -d '{"naam":"Test","email":"test@example.nl","bericht":"test","toestemming":"ja","cf-turnstile-response":"x","bestanden":[]}'
   ```
   Verwacht: `{"ok":false,"fout":"De controle tegen spam is mislukt. …"}`. Een echte proef doe je
   via het formulier op de site (ook met een video van meer dan 100 MB); daarna staat er een map
   `inbox/inzending-…` in de bucket met `inzending.json` op `status: "klaar"`, en komt er een mail op
   `Info@Good-Old.nl`. Verwijder die proefmap weer vóór de volgende inboxronde (elke nacht 03:17 UTC).

## Twee waarden voor de site (rol D)

Ingevuld op 23-12-2026 in `BIJDRAGEN` bovenaan `site/assets/app.js` (beide openbaar):

- **Worker-URL**: `https://bijdragen.goodoldvenlo.nl`
- **Turnstile site key**: staat in `BIJDRAGEN.sitekey` (de openbare sleutel van de widget, niet de secret)

Het formulier volgt de vier endpoints hierboven: `/start` met de velden en de bestandenlijst
(Turnstile-token `cf-turnstile-response` uit de widget), dan per bestand de stukken met `PUT /deel`
(voortgangsbalk; een mislukt stuk een paar keer opnieuw proberen), en tot slot `/klaar` met de
`etag`s. Bij annuleren `/afbreken`. Toon `fout` uit het antwoord aan de bezoeker, bij `ok` het `id` als
ontvangstnummer; noem daarnaast `Info@Good-Old.nl` als terugvaloptie. Het vinkje `toestemming` (waarde
`ja`) heeft de tekst *"Ik geef toestemming dit materiaal met naamsvermelding op de site te gebruiken;
ik heb de rechten of weet van wie ze zijn"*; het veld `website` blijft leeg en buiten beeld.
