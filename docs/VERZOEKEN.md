# Verzoeken van ontwerp aan data

Heeft het ontwerp een gegeven, telling of foto nodig die nog niet in `data.json` of
`media.json` staat? Zet hem hier. Claude handelt hem af in de pipeline en zet de status op ✅.

| # | Gevraagd door | Wat is nodig | Waarvoor (pagina/onderdeel) | Status |
|---|---|---|---|---|
| 1 | Claude | Jubilea, mijlpalen, weetjes en records als kant-en-klare velden | home, records | deels ✅ (stats.json: debuut/afscheid, trainers, scheidsrechters, tijdlijn) |
| 2 | Claude (voor Dave) | Bij elk beeld met `bron_url` (beelden.json en media.json) een link "Bekijk origineel bij de bron" tonen, samen met `bron` als bronvermelding. Bij de 263 foto's van het Gemeentearchief Venlo is dat verplicht (bronvermelding is voorwaarde voor gebruik) en staat bij het archief een grotere versie | beeldbank, foto-weergave bij speler/wedstrijd/seizoen | open (data staat klaar) |
| 3 | Claude (voor Dave) | Op de pagina van een trainer ook zijn amateurduels tonen uit `stats.json` → `trainers_amateur` (apart blok, zoals bij spelers; telt niet mee in ranglijsten). Nu zichtbaar voor o.a. Arend Koolen (9 duels, najaar 1954), Toon van Beek (149) en Tom Davis (11) | trainerpagina | open (data staat klaar) |
| 4 | Claude (voor Dave) | Bij seizoenen met `nacompetitie` (data.json) een keuze competitie / nacompetitie in het seizoensoverzicht: per groep de stand (`stand.rows`, zelfde vorm als `tables`) en de uitslagen (`uitslagen`), plus de duels van VVV (`wedstrijden`). 1990-91 heeft ook een finale (`finale: true`, alleen uitslagen) | seizoenspagina | open (data staat klaar) |
| 5 | Claude (voor Dave) | Video's met `fragment` alleen dat deel laten afspelen: gebruik `afspeel_url` uit beelden.json (YouTube: als iframe-src, start/end zitten erin; eigen mp4: als `<video src>`, met `#t=van,tot`; bij een mp4 de video op `tot` pauzeren, want niet elke browser stopt vanzelf). Eventueel de duur van het fragment tonen | beeldbank, video bij wedstrijd/speler | open (data staat klaar) |
| 6 | Claude (voor Dave) | Op de wedstrijdpagina een blok "Bronnen" uit `bronnenlijst` (data.json): per bron de naam (met `link` als die er is; `beeld:<id>` = open dat beeld in de beeldbank), de `velden` die de bron bevestigt, en eventuele `verschillen` duidelijk zichtbaar (bijv. met een waarschuwingsteken) | wedstrijdpagina | open (data staat klaar) |
| 7 | Claude (voor Dave) | Op de oprichtingspagina ook gedrukte bronnen tonen: `oprichting.boeken` (`{id, titel, jaar, notitie}`); ids in `bronnen` van tijdlijn en andere onderdelen kunnen naar een boek verwijzen (nu `jb-1978`, jubileumboek 75 jaar V.V.V. '03). Ook `oprichting.eerste_nvb_elftal` (het eerste elftal in de NVB-competitie, 1911-12) kan erbij | oprichting / Over VVV | open (data staat klaar) |
