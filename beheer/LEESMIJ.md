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
| Amateurduels | `pipeline/amateur/wedstrijden.json` | Rechtstreeks: duels wijzigen of toevoegen, met doelpunten (de stand rekent het scherm zelf uit), spelers die de bron noemt, bronnen, status en `een_bron`. |
| Wedstrijden betaald voetbal | `pipeline/beheer/wijzigingen.json` | Via de **wachtrij**: deze duels komen uit veel bronbestanden (`build.py`, `tm.txt`, `lu_vb.txt`, …). Twee bronnen zijn verplicht. |
| Personen | `pipeline/beheer/wijzigingen.json` | Via de **wachtrij**: gegevens aanvullen of een nieuwe persoon voorstellen. Twee bronnen zijn verplicht. |

`site/data.json`, `site/beelden.json` en de andere sitebestanden past het scherm **nooit** aan.
Die maakt de bouwstap (`build_data.py`, `build_beelden.py`, `build_stats.py`).

Opslaan gaat in twee stappen:
- "Wijziging bewaren" of "In de wachtrij zetten" zet een wijziging klaar.
- **Opslaan naar GitHub** maakt per bestand één commit.

Bij het opslaan haalt het scherm eerst de nieuwste versie van het bestand op en vervangt alleen de
records die jij hebt gewijzigd. Wat intussen elders is aangepast (bijvoorbeeld door de beelden-inbox),
blijft dus staan. De JSON wordt in exact hetzelfde formaat geschreven als `json.dump(..., ensure_ascii=False, indent=1)`,
zodat Git alleen de echte wijziging laat zien.

Daarna probeert het scherm de workflow `beheer-bouwen.yml` te starten. Zolang die niet bestaat,
verwerkt de datachat de wijzigingen bij de volgende bouw.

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
   "velden": {"a": 6500, "rf": "Naam"},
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
  - `persoon`: `doel` is de persoons-ID.
  - `nieuwe_persoon`: `doel` is een voorgestelde ID (slug van de naam; nog niet in `personen_ids.tsv`).
- `velden` gebruikt de veldnamen uit `docs/DATAMODEL.md`:
  - wedstrijd: `a`, `rf`, `tr`, `t`, `ht`, `stadion`, `rd`, `note`
  - persoon: `n`, `fn`, `b`, `gp`, `dd`, `dp`, `pos`, `l`
  - nieuwe persoon: dezelfde velden plus `rol` (`speler`, `trainer`, `voorzitter`, `bestuur` of `overig`)
- `status`: `nieuw` (door het scherm gezet), en daarna door de datachat `verwerkt` of `afgewezen`, met een korte `reactie`.
  Het beheerscherm toont status en reactie in het tabblad Wachtrij.

## Tags bij beelden
Nieuw veld in `catalogus.json`: `tags`, een lijst met vrije trefwoorden, bijvoorbeeld `["De Kraal", "supporters"]`.
`build_beelden.py` neemt onbekende velden ongewijzigd over naar `site/beelden.json`.
De nieuwe site (`site/claude/`) gebruikt ze in de beeldbank: zoeken, een filter Tag, en de tags in de vergrote weergave.
