# Beheerscherm (`beheer/beheer.html`)

Een los HTML-bestand voor de beheerder. Het staat **niet** op de publieke site: GitHub Pages
publiceert alleen `site/`. Je opent het lokaal door erop te dubbelklikken (Chrome, Edge of Firefox).
Het leest en schrijft via de GitHub-API met je eigen token.

## Eenmalig: token maken
1. GitHub → Settings → Developer settings → Personal access tokens → **Fine-grained tokens** → *Generate new token*.
2. Repository access: *Only select repositories* → `Flippie199005/VVV-Historie`.
3. Permissions → Repository permissions:
   - **Contents: Read and write** (bestanden lezen en committen)
   - **Actions: Read and write** (na het opslaan de bouwstap starten)
4. Kies een vervaldatum, maak het token aan en plak het in het beheerscherm bij *Instellingen*.

Het token staat standaard alleen in het geopende tabblad. Vink "onthouden" alleen aan op je eigen
computer. Geef dit bestand nooit door met een token erin; het token staat er ook nooit in, alleen in
de browser.

## Wat het scherm doet

| Onderdeel | Schrijft naar | Hoe |
|---|---|---|
| Beelden | `pipeline/beelden/catalogus.json` | Rechtstreeks: soort, datum, bijschrift, bron, fotograaf, toestemming, **tags**, koppelingen (persoon, wedstrijd, seizoen, club, hoofd, positie). Je kunt ook de status `te_beschrijven` weghalen. Er is een bulkactie om een tag of koppeling aan een selectie toe te voegen. |
| Beelden verwijderen | `pipeline/beelden/catalogus.json` + `pipeline/beheer/verwijderde_beelden.json` | Knop **Beeld verwijderen…** in het beeldformulier: reden, en bij een dubbel het beeld dat blijft (tags en koppelingen gaan daarheen mee). Het record verdwijnt uit de catalogus; het volledige oude record komt in het logboek, zodat je het kunt terugzetten. Het filter **Mogelijk dubbel** zet beelden met hetzelfde bijschrift en dezelfde afmeting of datum naast elkaar. |
| Amateurduels | `pipeline/amateur/wedstrijden.json` | Rechtstreeks: duels wijzigen of toevoegen, met doelpunten (de stand rekent het scherm zelf uit), spelers die de bron noemt, bronnen, status en `een_bron`. |
| Wedstrijden betaald voetbal | `pipeline/beheer/wijzigingen.json` | Via de **wachtrij**: deze duels komen uit veel bronbestanden (`build.py`, `tm.txt`, `lu_vb.txt`, …). Je bewerkt de algemene gegevens, de doelpunten, de kaarten en de opstelling rij voor rij (minuut, speler, soort, wissels). Je kunt ook een nieuwe wedstrijd invoeren. Het scherm zet alleen de gewijzigde onderdelen in de wachtrij, met een leesbare samenvatting. Eén bron is genoeg (besluit Dave 07-12-2026: wat de beheerder zelf invoert, mag met één bron). |
| Selectie | `pipeline/beheer/wijzigingen.json` | Via de **wachtrij**: per seizoen spelers toevoegen, rugnummer of positie wijzigen, tussentijds vertrokken markeren (met datum) of uit de selectie halen. Eén bron is genoeg. Alle seizoenen zijn te kiezen, ook zonder selectielijst; dan staan de spelers uit bekende opstellingen en doelpuntenmakers er al, en krijgt het item `velden.geen_selectielijst: true`. |
| Personen | `pipeline/beheer/wijzigingen.json` | Via de **wachtrij**: gegevens aanvullen of een nieuwe persoon voorstellen. Eén bron is genoeg (besluit Dave 07-12-2026: wat de beheerder zelf invoert, mag met één bron). |

`site/data.json`, `site/beelden.json` en de andere sitebestanden past het scherm **nooit** aan.
Die maakt de bouwstap (`build_data.py`, `build_beelden.py`, `build_stats.py`).

Opslaan gaat in twee stappen:
- "Wijziging bewaren" of "In de wachtrij zetten" zet een wijziging klaar.
- **Opslaan naar GitHub** maakt per bestand één commit.

Bij het opslaan haalt het scherm eerst de nieuwste versie van het bestand op en vervangt alleen de
records die jij hebt gewijzigd. Wat intussen elders is aangepast (bijvoorbeeld door de beelden-inbox),
blijft dus staan. De JSON wordt in exact hetzelfde formaat geschreven als `json.dump(..., ensure_ascii=False, indent=1)`,
zodat Git alleen de echte wijziging laat zien.

Daarna start de workflow `beheer-bouwen.yml` (ook vanzelf bij elke opslag). Die verwerkt de wachtrij
**automatisch** (`pipeline/verwerk_wachtrij.py`, besluit Dave 10-12-2026), bouwt de site opnieuw en publiceert.
Na een paar minuten staat de wijziging op de site, met alle tellingen. Er komt geen datachat meer aan te pas.
In het tabblad Wachtrij zie je per item `verwerkt` of `afgewezen`, met de reden.

## Bronregel
Wat de beheerder zelf invoert, mag met **één bron** (besluit Dave 07-12-2026) en **wint van alle andere bronnen**
(besluit Dave 10-12-2026). Staat er geen bron bij, dan wordt het item toch verwerkt, met de bron
"beheerder (geen bron opgegeven)" en een opmerking in de reactie; vul de bron later aan.
De verwerking staat in `pipeline/beheer/beheer_data.json`; zie `docs/DATAMODEL.md` (Beheerlaag).

## Formaat van de wachtrij (`pipeline/beheer/wijzigingen.json`)

```json
{
 "_uitleg": "…",
 "wijzigingen": [
  {
   "id": "w0001",
   "type": "wedstrijd",
   "doel": "1994-12-10",
   "label": "10-12-1994 VVV - FC Den Haag",
   "velden": {"a": 6500, "rf": "Naam", "ev": [{"m": "77", "v": 1, "s": [1, 0], "id": "gerald-sibon"}, {"m": "57", "v": 0, "s": [1, 1], "p": "Marcel Koning"}]},
   "samenvatting": ["Toeschouwers: 1978 → 6500", "Doelpunt: 33' 1-0 Gerald Sibon → 77' 1-0 Gerald Sibon"],
   "correctie": "vrije tekst (opstelling, doelpunten, kaarten …)",
   "bronnen": [{"naam": "Transfermarkt", "url": "https://…"}, {"naam": "Limburgs Dagblad 12-12-1994"}],
   "door": "Dave",
   "op": "2026-12-06T20:40",
   "status": "nieuw"
  }
 ]
}
```

- `type`:
  - `wedstrijd`: `doel` is de wedstrijd-ID (datum, of `datum-2` voor de tweede wedstrijd op die dag).
  - `nieuwe_wedstrijd`: `doel` is de datum; `velden` bevat ook `d`, `c`, `h`, `o`, `gf`, `ga`.
  - `persoon`: `doel` is de persoons-ID.
  - `selectie`: `doel` is het seizoen; `velden` kan bevatten: `toevoegen` [{id, nr, pos}], `wijzigen` [{id, nr?, pos?, vertrokken: false?}], `vertrokken` [{id, per?}], `weghalen` [id].
  - `nieuwe_persoon`: `doel` is een voorgestelde ID (slug van de naam; nog niet in `personen_ids.tsv`).
- `velden` gebruikt de veldnamen uit `docs/DATAMODEL.md`:
  - wedstrijd: `a`, `rf`, `tr`, `t`, `ht`, `stadion`, `rd`, `note`. De waarde `null` betekent: veld leegmaken.
  - `ev`, `cd` en `lu` staan er alleen in als ze gewijzigd zijn, en dan als **complete nieuwe lijst** voor die wedstrijd:
    - VVV-spelers staan als persoons-ID (`id`) in plaats van speler-index (`i`), want indexen kunnen bij een bouw verschuiven.
    - `ev`: `m`, `v` (ploeg die het doelpunt krijgt), `s` (stand als [thuis, uit], door het scherm berekend), `id` of `p`, `f` (`pen` of `ed`).
    - `cd`: `m`, `v`, `k` (`y`, `yr` of `r`), `id` of `p`.
    - `lu`: `{id, basis, goals, geel, rood, wissel}`. `wissel` heeft dezelfde vorm als positie 5 van `lu`: `U62` = eruit in de 62e, `I62` = erin, `U`/`I` = minuut onbekend.
  - `bronnen_weg`: lijst met bronnamen (zoals in `bronnenlijst`) waarvan alleen de verwijzing bij deze wedstrijd weg moet; de gegevens blijven. De reden staat in `correctie`.
  - `samenvatting`: leesbare lijst van wat er veranderd is, bedoeld voor de commit en de controle.
  - persoon: `n`, `fn`, `b`, `gp`, `dd`, `dp`, `pos`, `l`
  - nieuwe persoon: dezelfde velden plus `rol` (`speler`, `trainer`, `voorzitter`, `bestuur` of `overig`)
- `status`: `nieuw` (door het scherm gezet), en daarna automatisch `verwerkt` of `afgewezen` (door `verwerk_wachtrij.py`), met een korte `reactie` en `verwerkt_op`.
  Het beheerscherm toont status en reactie in het tabblad Wachtrij. Een item met status `nieuw` kan de beheerder intrekken; het verdwijnt dan uit het bestand.

## Tags bij beelden
Nieuw veld in `catalogus.json`: `tags`, een lijst met vrije trefwoorden, bijvoorbeeld `["De Kraal", "supporters"]`.
`build_beelden.py` neemt onbekende velden ongewijzigd over naar `site/beelden.json`.
De nieuwe site (`site/claude/`) gebruikt ze in de beeldbank: zoeken, een filter Tag, en de tags in de vergrote weergave.

## Verwijderde beelden (`pipeline/beheer/verwijderde_beelden.json`)
`{"_uitleg": "…", "beelden": [{"id", "reden", "dubbel_van", "toelichting", "bestand", "thumb", "opslag", "sha256", "na_id", "gav_id", "url", "door", "op", "record"}]}`

Afspraken voor de datachat:
- De importscripts (inbox, Nationaal Archief, Gemeentearchief) slaan beelden over waarvan `sha256`, `na_id` of `gav_id` in dit logboek staat, zodat een verwijderd beeld niet terugkomt.
- De bestanden (`bestand`, `thumb`) kunnen uit R2 of `site/foto` worden opgeruimd.
- Een record terugzetten: `record` terug in `catalogus.json` zetten en de regel uit het logboek halen.

## Automatisch ingevoerde wedstrijden
Na elke wedstrijd zet `wedstrijd-invoeren.yml` een item `nieuwe_wedstrijd` (en zo nodig `nieuwe_persoon`) in
de wachtrij met `door: automatisch`, bronnen ESPN en het clubverslag van vvv-venlo.nl (ligt Wikipedia er al eerder, dan ESPN en
Wikipedia). In `samenvatting` staat welke velden erin zitten en wat er ontbreekt omdat maar één bron het gaf of de bronnen
verschilden. Het clubverslag geeft geen kaarten, toeschouwers of scheidsrechter: zodra Wikipedia het duel heeft, volgt vanzelf één
tweede item (`wedstrijd`, `door: automatisch`) met wat ESPN en Wikipedia gelijk geven. Wat dan nog ontbreekt, vul je aan met een
gewone wijziging op die wedstrijd; jouw invoer wint altijd.
