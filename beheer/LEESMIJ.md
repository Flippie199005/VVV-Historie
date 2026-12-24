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
| Beelden | `pipeline/beelden/catalogus.json` | Rechtstreeks (afgesproken met chat E): soort, datum, bijschrift, bron, fotograaf, toestemming, **tags**, koppelingen (persoon, wedstrijd, seizoen, club, hoofd, positie), **draaien** (`draai`) en **uitsnijden** (`uitsnede`). Je kunt ook de status `te_beschrijven` weghalen. Koppelen gaat met één zoekveld (naam, datum, tegenstander of seizoen) en met **voorstellen** uit de datum en het bijschrift. **Bewaren en volgende** opent meteen het volgende beeld uit de lijst. Bulkacties: tag, koppeling of een kwartslag draaien voor alle geselecteerde beelden. |
| Beelden verwijderen | `pipeline/beelden/catalogus.json` + `pipeline/beheer/verwijderde_beelden.json` | Knop **Beeld verwijderen…** in het beeldformulier: reden, en bij een dubbel het beeld dat blijft (tags en koppelingen gaan daarheen mee). Het record verdwijnt uit de catalogus; het volledige oude record komt in het logboek, zodat je het kunt terugzetten. Het filter **Mogelijk dubbel** zet beelden met hetzelfde bijschrift en dezelfde afmeting of datum naast elkaar. |
| Amateurduels | wachtrij → `pipeline/beheer/beheer_data.json` → `amateur` | Via de **wachtrij** (besluit Dave 16-12-2026; items `amateur_wedstrijd` en `nieuwe_amateur_wedstrijd`, zie `docs/DATAMODEL.md`, *Beheerlaag*). Het bronbestand `pipeline/amateur/wedstrijden.json` leest het scherm alleen. Je ziet het duel zoals het nu is: bronbestand + verwerkte beheerinvoer + wat nog in de wachtrij staat. Datum en tegenstander zijn de sleutel en zijn bij een bestaand duel niet te wijzigen. Alleen wat je verandert gaat mee; bij een wijziging hoort een bron (een nieuwe bron bij het duel telt ook). |
| Wedstrijden betaald voetbal | `pipeline/beheer/wijzigingen.json` | Via de **wachtrij**: deze duels komen uit veel bronbestanden (`build.py`, `tm.txt`, `lu_vb.txt`, …). Je bewerkt de algemene gegevens, de doelpunten, de kaarten en de opstelling rij voor rij (minuut, speler, soort, wissels). Je kunt ook een nieuwe wedstrijd invoeren. Het scherm zet alleen de gewijzigde onderdelen in de wachtrij, met een leesbare samenvatting. Eén bron is genoeg (besluit Dave 07-12-2026: wat de beheerder zelf invoert, mag met één bron). |
| Selectie | `pipeline/beheer/wijzigingen.json` | Via de **wachtrij**: per seizoen spelers toevoegen, rugnummer of positie wijzigen, tussentijds vertrokken markeren (met datum) of uit de selectie halen. Eén bron is genoeg, maar wel verplicht. Alle seizoenen zijn te kiezen, ook zonder selectielijst; dan staan de spelers die een officieel duel speelden er al, en krijgt het item `velden.geen_selectielijst: true`. Spelers die alleen oefen- of toernooiduels speelden, staan als voorstel. Een speler die nog niet in de data staat, maak je hier meteen aan (zie *Selectie invullen*). Je kunt ook een lijst uit de bron plakken. |
| Personen | `pipeline/beheer/wijzigingen.json` | Via de **wachtrij**: gegevens aanvullen of een nieuwe persoon voorstellen (rol speler, trainer, ondersteunend, voorzitter, bestuur of overig). Eén bron is genoeg (besluit Dave 07-12-2026: wat de beheerder zelf invoert, mag met één bron). |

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
In het tabblad Wachtrij zie je per item `verwerkt` of `afgewezen`, met de reden. Automatische **voorstellen** (oefenduels uit alleen Wikipedia) keur je daar goed of wijs je af (zie *Formaat van de wachtrij*, `status`). Daaronder staat wat de laatste bouw in
`pipeline/beheer/overschreven.json` heeft gezet: **acties zonder effect** (een selectie-actie voor een speler die niet in
die selectie staat; met een knop naar die selectie) en waar **jouw invoer afwijkt** van de andere bronnen (ter controle).

Heeft een eerdere invoer bij een wedstrijd nog geen bron (`check.py`: "beheerinvoer zonder bron"), dan meldt het
wedstrijdformulier dat. Vul dan alleen de bron in en zet het in de wachtrij; verder hoeft er niets te veranderen.

## Datums
Alle datumvelden nemen de gewone Nederlandse schrijfwijze aan: `12-3-1971`, `12/3/1971`, `12 maart 1971`, `mrt 1971`,
`3-1971` of `1971`. Onder het veld staat hoe de datum gelezen is ("= 12 maart 1971"); bij het verlaten van het veld wordt
hij omgezet naar `1971-03-12`, zoals hij wordt opgeslagen. Een tweecijferig jaar (`12-3-71`) wordt niet geraden. Bij een
beeld mag de datum zo precies zijn als bekend (jaar, maand of dag); de knoppen onder het veld nemen de datum van een
gekoppelde wedstrijd over (of die uit het bestand, maar dat is vaak de scandatum).

## Bronnen invullen
Een bron bestaat uit een titel (keuzelijst met de bekende kranten, boeken, De Sloef en websites; vrij typen mag), een
vak voor datum, uitgave of pagina, en eventueel een link. Het scherm maakt er één schone bronnaam van, zoals de
afspraken vragen: `Venlosche Courant 1954-09-06`, `Van Gijs tot Mikan (1980), p. 112`, `De Sloef 1982-83 nr. 9`.
Een krant zonder datum en De Sloef zonder uitgave worden niet aangenomen. Geen eigen naam of bestandsnaam in de bron.

## Beelden draaien en uitsnijden
Met ↺/↻/180° onder het beeld draai je het in kwartslagen; "origineel" zet het terug. Het scherm zet dan `draai` (graden met
de klok mee ten opzichte van het origineel) in de catalogus. Na **Opslaan naar GitHub** maakt de workflow *Beelden
draaien* (`beelden-draaien.yml`, start vanzelf bij een wijziging van de catalogus) een nieuwe webversie en thumbnail;
het origineel blijft ongewijzigd. Dat kan alleen bij beelden op R2 (niet bij de oudere beelden in `site/foto/`).

**Uitsnijden**: klik ✂ *uitsnijden* en sleep een kader over het deel dat je wilt houden (binnen het kader slepen
verschuift het); *Uitsnede klaar* sluit af, *hele beeld* haalt de uitsnede weg. Het scherm zet `uitsnede` `{x, y, b, h}`
(fracties van het beeld **na** het draaien, zie `docs/BEELDEN.md`). Draai je daarna nog, dan draait de uitsnede mee. Is
het beeld al uitgesneden, dan zie je alleen dat deel en kun je alleen verder inkorten; wil je weer ruimer, kies dan eerst
*hele beeld*, sla op en wacht tot de workflow het hele beeld terugzet.

## Selectie invullen
- **Zoek een speler**: typ een naam; spelers uit dit seizoen en de seizoenen eromheen staan bovenaan. Staat hij er niet
  in, kies dan *Nieuwe speler aanmaken*. Geef voor- en achternaam (of voorletter en achternaam), en als je het weet het
  geboortejaar of de geboortedatum. Bestaat de naam al als iemand anders, dan maakt het geboortejaar de ID uniek.
- **Lijst plakken**: één speler per regel (of met komma's), rugnummer vooraan en positie erachter mogen
  (`1 Jan Jansen (keeper)`, `J. Heger, achter`). Het scherm herkent bekende spelers, ook op voorletter + achternaam of
  alleen achternaam (dan alleen bij spelers rond dat seizoen). Zijn er meer kandidaten, dan kies je zelf; onbekende
  namen worden nieuwe spelers die je nog kunt nakijken.
- Een nieuwe speler komt als `nieuwe_persoon` (rol speler) in de wachtrij, vóór het selectie-item, met dezelfde bron.
- Spelers die in het seizoen een officieel duel speelden, kun je niet weghalen (telregel: wie speelde, hoort bij de
  selectie).
- Een speler die alleen "via opstelling" in de lijst staat, krijgt bij een wijziging (nummer, positie, vertrokken)
  een `toevoegen` in de wachtrij in plaats van `wijzigen`: de beheerlaag draait vóór het aanvullen uit de opstellingen.

## Bronregel
Wat de beheerder zelf invoert, mag met **één bron** (besluit Dave 07-12-2026) en **wint van alle andere bronnen**
(besluit Dave 10-12-2026). Staat er geen bron bij, dan wordt het item toch verwerkt, met de bron
"beheerder (geen bron opgegeven)" en een opmerking in de reactie; vul de bron later aan.
Zodra een later item voor hetzelfde duel een echte bron meegeeft, verdwijnt die vaste tekst vanzelf.
Bij een amateurduel mag een bron `velden` meekrijgen (wat de bron levert, bijv. `["uitslag","verslag"]`); ontbreekt dat, dan
zet de bouw `uitslag` en `verslag` als het duel een uitslag heeft, anders alleen `verslag`.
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

**Gezag (16-12-2026).** `door` bepaalt wie er gezag heeft over de velden van een item: een naam (het beheerscherm zet de naam van de
beheerder, bijv. `Dave`) = **Daves eigen invoer**, die wint van alle bronnen. `door` die begint met `automatisch` (de automatische
invoer) of `chat` (een datachat die zelf uit bronnen invoert) = **invoer uit bronnen**: gewone brondata, voor `a` (toeschouwers) en
`ev` (doelpuntminuten) geldt de twee-bronnenregel (zie hieronder). Een chat die iets invoert op een uitdrukkelijk besluit van Dave over
precies die waarde, zet `"besluit_dave": true` bij het item; dan geldt het als Daves eigen invoer. Een item uit bronnen overschrijft nooit
een veld dat Daves eigen invoer is (de reactie noemt het veld; `overgeslagen` in het item). `gezag` (`dave` of `bron`) mag ook uitdrukkelijk.

Een item uit bronnen mag `waarnemingen` hebben: wat elke bron afzonderlijk gaf, zodat de bouw kan tellen:
`"waarnemingen": {"a": [{"bron": "ESPN 2026-12-11", "w": 3281}, …], "ev": [{"bron": "ESPN 2026-12-11", "w": [11, 19, 38, …]}, …]}`
(`ev`: minuten van alle doelpunten in volgorde; een bron met een ander aantal doelpunten telt niet mee). Bevestigen twee of meer bronnen
dezelfde andere waarde dan het item, dan staat die waarde (`overschreven.json` → `bron_keuzes`); staat het item er met twee bronnen, dan
blijft het staan. Eén bron tegen één blijft onbeslist (`onbeslist`, een waarschuwing in `check.py`).

- `type`:
  - `wedstrijd`: `doel` is de wedstrijd-ID (datum, of `datum-2` voor de tweede wedstrijd op die dag).
  - `nieuwe_wedstrijd`: `doel` is de datum; `velden` bevat ook `d`, `c`, `h`, `o`, `gf`, `ga`.
  - `amateur_wedstrijd` (16-12-2026): wijziging in een amateurduel; `doel` is `datum|tegenstander` zoals in `pipeline/amateur/wedstrijden.json`; `velden` zijn de velden van dat bronbestand (alleen wat verandert; `null` haalt een veld weg; `d` en `o` niet wijzigen).
  - `nieuwe_amateur_wedstrijd`: nieuw amateurduel (vóór 1955); `doel` is `datum|tegenstander`; `velden` bevat minstens `d`, `o`, `h`, `seizoen`, `status` en een bron (in `bronnen` van het item, of als lijst `bronnen` met `{naam, datum?, rubriek?}` in `velden`). Velden: `docs/DATAMODEL.md`, *Beheerlaag* → `amateur`. Een lijst als `spelers`, `ev` of `bronnen` stuur je als complete nieuwe lijst.
  - `persoon`: `doel` is de persoons-ID.
  - `selectie`: `doel` is het seizoen; `velden` kan bevatten: `toevoegen` [{id, nr, pos}], `wijzigen` [{id, nr?, pos?, vertrokken: false?}], `vertrokken` [{id, per?}], `weghalen` [id], `geen_selectielijst: true`. Nieuwe spelers staan als aparte items `nieuwe_persoon` vóór het selectie-item.
  - `nieuwe_persoon`: `doel` is een voorgestelde ID (slug van de naam; nog niet in `personen_ids.tsv`).
- `velden` gebruikt de veldnamen uit `docs/DATAMODEL.md`:
  - wedstrijd: `a`, `rf`, `tr`, `t`, `ht`, `stadion`, `rd`, `note`, `duur` (10–120), `verlenging` (0–30). De waarde `null` betekent: veld leegmaken.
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
- `status: "voorstel"` (24-12-2026): een automatisch voorgesteld item, nu alleen oefenduels die alleen Wikipedia geeft
  (`nieuwe_wedstrijd`, `door: "automatisch (oefenduel)"`, van `pipeline/oefenduels_invoeren.py`). `verwerk_wachtrij.py` laat het liggen.
  In het tabblad Wachtrij staat een melding als er voorstellen zijn en een filter **Voorstellen**; per voorstel zie je datum (en
  aanvangstijd), thuis/uit, tegenstander, uitslag (met ruststand, toeschouwers en scheidsrechter als Wikipedia ze geeft), de meldingen
  en de bron. Bij **Opslaan naar GitHub**:
  - **Goedkeuren**: `status` → `nieuw`, `besluit_dave: true` en een regel "goedgekeurd in het beheerscherm op …" in `samenvatting`.
    Het item telt dan als jouw invoer (gezag `dave`) en wordt bij de volgende bouw verwerkt. Wil je velden aanvullen, doe dat daarna
    in het tabblad Wedstrijden (een gewoon item `wedstrijd`).
  - **Afwijzen**: `status` → `afgewezen`, `reactie` "Voorstel afgewezen in het beheerscherm op …" en `verwerkt_op`. Het item blijft in
    het bestand staan; daardoor stelt `oefenduels_invoeren.py` dat duel niet opnieuw voor.
  Een voorstel kun je niet intrekken (dan zou het terugkomen). Is het voorstel intussen al beoordeeld of weg, dan weigert het opslaan.

## Tags bij beelden
Nieuw veld in `catalogus.json`: `tags`, een lijst met vrije trefwoorden, bijvoorbeeld `["De Kraal", "supporters"]`.
`build_beelden.py` neemt onbekende velden ongewijzigd over naar `site/beelden.json`.
De site (`site/`) gebruikt ze in de beeldbank: zoeken, een filter Tag, en de tags in de vergrote weergave.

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
gewone wijziging op die wedstrijd; jouw eigen invoer wint altijd. De automatische invoer legt bij elke bron vast wat die gaf
(`waarnemingen`) en kiest bij een verschil niet tussen ESPN en het clubverslag: de bouw volgt de waarde die twee of meer bronnen geven.
