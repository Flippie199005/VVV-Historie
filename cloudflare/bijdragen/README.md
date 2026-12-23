# Bijdragenformulier (Cloudflare Worker)

Besluit Dave 23-12-2026: bezoekers kunnen via de site informatie, foto's, documenten en beelden
insturen. Deze Worker ontvangt het formulier, zet alles in de **privé**-bucket en stuurt een melding.

Wat er gebeurt bij een inzending:

1. Spamcontrole: Cloudflare Turnstile (server-side gecontroleerd) en een verborgen veld `website`
   (honeypot). Alleen de sites in `TOEGESTANE_ORIGINS` mogen insturen (CORS).
2. Controle: naam, e-mail, bericht en het vinkje `toestemming` zijn verplicht; 0–10 bestanden
   (jpg, png, webp, tif, pdf, mp4, mov), **max. 25 MB per bestand en 90 MB samen**.
3. Opslag in bucket `vvv-historie-orginelen` onder
   `inbox/inzending-<JJJJMMDD-HHMMSS>-<kort-id>/` (tijd in UTC):
   - de bestanden (veilige namen, dubbele namen krijgen `-2`);
   - `map.txt` in het formaat van `pipeline/verwerk_inbox.py` (zie `docs/foto-sjabloon.txt`):
     `Bron: inzending via bijdragenformulier, <naam>`, `Rechten: toestemming gekregen`,
     `Publiceren: ja`, eventueel `Seizoen:`, `Wedstrijd:`, `Personen:`, en het bericht als één
     regel `Opmerking:`. **Geen e-mailadres** (alle map.txt-velden gaan als `aanlevering` mee naar
     de catalogus) en **geen** `Status:`/`Koppelingen:`: de beelden komen binnen als
     `te_beschrijven` en Claude beschrijft en koppelt ze (CLAUDE.md, "Beelden uit de inbox");
   - `inzending.json` met alle velden, ook het e-mailadres (blijft alleen in de privé-bucket).
4. Melding per mail naar `MELDING_AAN` met naam, e-mail (als Reply-To), bericht, bestandsnamen en
   de inboxmap. Lukt de mail niet, dan is de inzending toch bewaard (fout staat in de Worker-log).
5. Antwoord: `{"ok": true, "id": "inzending-…"}` of `{"ok": false, "fout": "…"}` (Nederlands).

De inboxronde (`beelden-inbox.yml`) verwerkt de map daarna zoals elke andere inboxmap. Let op:
een **pdf** wordt daar (nog) niet verwerkt en blijft in de inbox staan; een **video** zonder
`Fragment:`-regel ook (besluit Dave 11-12-2026). Die handelt de beeldbank (rol E) met de hand af.

## Bestanden

| bestand | wat |
|---|---|
| `worker.js` | de Worker (verzoek, Turnstile, R2, mail) |
| `lib.js` | validatie, map.txt, inzending.json, mail (zonder Cloudflare-afhankelijkheden) |
| `wrangler.toml` | naam, variabelen, R2- en mailbinding; **geen geheimen** |
| `test.mjs`, `test_inbox.py` | tests (in `scripts/tests.sh`); `test_inbox.py` leest de map.txt met `verwerk_inbox.py` |

Configuratie:

| naam | soort | waarde |
|---|---|---|
| `TOEGESTANE_ORIGINS` | variabele | `https://goodoldvenlo.nl,https://www.goodoldvenlo.nl,https://flippie199005.github.io` |
| `MELDING_AAN` | variabele | `Info@Good-Old.nl` |
| `MELDING_VAN` | variabele | `bijdragen@goodoldvenlo.nl` |
| `TURNSTILE_SECRET` | **secret** | geheime sleutel van de Turnstile-widget (nooit in de repo) |
| `ORIGINELEN` | R2-binding | bucket `vvv-historie-orginelen` |
| `MELDING` | send_email-binding | bestemming `Info@Good-Old.nl` |

## Inrichten in Cloudflare (in deze volgorde)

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
   `wrangler.toml` legt de R2-binding (`ORIGINELEN`) en de mailbinding (`MELDING`) vast. Staat
   `bijdragen.goodoldvenlo.nl` nog niet klaar, haal dan eerst de regel `routes = …` weg; de
   Worker draait dan op `https://vvv-historie-bijdragen.<account>.workers.dev`.
5. **Secret zetten**:
   ```
   npx wrangler secret put TURNSTILE_SECRET
   ```
   en plak de secret key van stap 3.
6. **Eigen adres**: met de regel `routes = [{ pattern = "bijdragen.goodoldvenlo.nl", custom_domain = true }]`
   maakt `wrangler deploy` het adres zelf aan (of: Worker → Settings → Domains & Routes → Add →
   Custom domain).
7. **Testen** (zonder geldig Turnstile-token komt er een nette weigering terug):
   ```
   curl -i -X POST https://bijdragen.goodoldvenlo.nl \
     -H "Origin: https://goodoldvenlo.nl" \
     --form-string naam=Test --form-string email=test@example.nl \
     --form-string bericht=test --form-string toestemming=ja \
     --form-string cf-turnstile-response=x
   ```
   Verwacht: `{"ok":false,"fout":"De controle tegen spam is mislukt. …"}`. Een echte proef doe je
   via het formulier op de site; daarna staat er een map `inbox/inzending-…` in de bucket en komt
   er een mail op `Info@Good-Old.nl`. Verwijder die proefmap weer vóór de volgende inboxronde.

## Twee waarden voor de site (rol D)

- **Worker-URL**: `https://bijdragen.goodoldvenlo.nl` (of het workers.dev-adres uit stap 4)
- **Turnstile site key**: uit stap 3

Het formulier stuurt `multipart/form-data` met POST naar de Worker-URL, met de velden `naam`,
`email`, `bericht`, optioneel `wedstrijd`, `seizoen`, `persoon`, de bestanden als `bestanden`
(meerdere), het vinkje `toestemming` (waarde `ja`) met de tekst *"Ik geef toestemming dit
materiaal met naamsvermelding op de site te gebruiken; ik heb de rechten of weet van wie ze zijn"*,
het verborgen veld `website` (leeg laten, buiten beeld) en het Turnstile-token
`cf-turnstile-response` (zet de Turnstile-widget dat zelf in het formulier). Toon `fout` uit het
antwoord aan de bezoeker; noem daarnaast `Info@Good-Old.nl` als terugvaloptie.
