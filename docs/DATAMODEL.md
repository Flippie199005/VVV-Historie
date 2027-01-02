# Datamodel `site/data.json` (fmt 4)

Dit is het contract tussen de data (pipeline) en de site (rol D; sinds 20-12-2026 is er één site, besluit Dave).
`data.json` wordt gebouwd door `pipeline/build_data.py`; nooit met de hand bewerken.

Algemene afspraken
- Datums: `JJJJ-MM-DD`. Seizoenen: `"JJJJ-JJJJ"`, een seizoen loopt van juli t/m juni.
- **Lege velden worden weggelaten** om het bestand klein te houden. Ontbreekt een veld, dan
  is het *onbekend* (niet 0, niet "nee"). Uitzondering: `lu`-regels, zie onder.
- Binnen `data.json` verwijzen opstellingen en doelpunten naar spelers met hun **index** in
  `players` (`i`). Die index kan verschuiven als er een oude wedstrijd met een nieuwe speler
  bijkomt. Gebruik daarom in URL's en koppelingen het vaste veld **`id`** van de persoon
  (bijv. `huub-vercoulen`); dat verandert nooit.
- Wedstrijden zijn gesorteerd op datum, en binnen één dag op volgorde van hun ID. Vaste wedstrijd-ID: de datum;
  een tweede wedstrijd op dezelfde dag krijgt `-2` (bijv. `1965-08-15-2`), een derde `-3`. Dat ID staat als veld
  **`wid`** bij elke wedstrijd in `data.json`; gebruik dat veld en leid het niet af uit de volgorde. Voor dagen met meer
  dan één duel liggen de ID's vast in `pipeline/wedstrijd_ids.json` (sleutel `datum|tegenstander`, alleen aanvullen,
  gedaan door `pipeline/wedstrijd_ids.py` bij de bouw), zodat een ID nooit verschuift (besluit Dave 14-12-2026).
  Let op: gebruik niet `id` voor een wedstrijd; de site zet `m.id` bij het laden op de index in de lijst.

## Top-level

| Veld | Type | Betekenis |
|---|---|---|
| `generated` | datum | datum van de laatste export |
| `clubnamen` | lijst | officiële namen van VVV door de jaren: `{naam, volledig, van, tot, seizoenen, bronnen, notitie?, datum_notitie?, zeker?, oprichting?}`. (Het veld `kleuren` is op 11-12-2026 vervallen; de tenuekleur staat in `clubkleuren`.) |
| `clubkleuren` | lijst | clubkleuren (tenue) van VVV per periode, los van de clubnaam: `{van, tot?, deel?, tekst, bronnen[], notitie?, seizoenen}`. `deel` (optioneel, 22-12-2026) = een `seizoen_delen[s][].deel` (bijv. `NBVB`, `KNVB-najaar`, `KNVB` in 1954-55): de periode geldt dan alleen voor dat deel; een periode zonder `deel` geldt voor de rest van het seizoen. Per seizoen en deel hoogstens één periode; het deel moet in elk seizoen van de periode bestaan (anders stopt de bouw). `van`/`tot` = eerste en laatste seizoen (`JJJJ-JJJJ`, inclusief; zonder `tot` = tot nu). `seizoenen` = alle seizoenen in die periode (gegenereerd). Bron: `pipeline/clubkleuren.json`. Seizoen zonder periode = kleur niet vastgelegd |
| `oprichting` | object | oprichting van VVV en de jubilea, voor een pagina/artikel (bron: `pipeline/oprichting.json`, Delpher): `{titel, datum, plaats{naam,adres,bronnen}, samenvatting, eerste_bestuur[{functie,naam}], oprichters[{naam, naam_1953?, woonplaats_1953?, in_leven_1953, koppeling_onzeker?, notitie?, persoon?, persoon_koppeling?}]` (`persoon` = persoons-ID van die oprichter, alleen bij `persoon_koppeling` `zeker` of `waarschijnlijk`; een twijfelgeval staat zonder beide; een oud ID wordt het ID uit `id_samengevoegd`; 2-1-2027)`, oprichters_notitie, verhaal[{kop,tekst,bronnen}], tijdlijn[{datum,tekst,bronnen}], jubilea[{jaar, bestaan, datum, tekst, wedstrijd{d,o,uitslag}, bronnen}], personen[{naam, rollen[{rol, periode, bronnen}], notitie?}], personen_notitie, onderscheiden_1953{tekst, namen[], bronnen}, eerste_nvb_elftal{seizoen, spelers[], notitie, bronnen}, open_vragen[], bronnen[{id,krant,datum,titel,urn,url}], boeken[{id,titel,jaar,notitie?}]}`. Ids in de `bronnen` van de onderdelen kunnen ook naar `boeken[].id` verwijzen (gedrukte bronnen, bijv. `jb-1978` = jubileumboek 75 jaar V.V.V. '03). `bronnen` in de onderdelen verwijzen naar `bronnen[].id`; `url` opent het artikel in Delpher. `wedstrijd.d` + `o` vindt de wedstrijd in `matches` |
| `fmt` | getal | formaatversie van dit bestand (nu 4; zie *Versies* hieronder). De site kent de versies in `DATA_FMT` (`site/assets/logic.js`, nu 2, 3 en 4); bij een onbekende (nieuwere) versie laadt de site één keer opnieuw en toont daarna een melding, geen kapotte pagina. Verhoog `fmt` bij een verdwenen of anders betekenend veld, en zet het nieuwe nummer tegelijk in `DATA_FMT` en `scripts/check.py` |
| `types` | object | wedstrijdtypes, zie *Wedstrijdtype* |
| `levels` | object seizoen → tekst | competitieniveau, bijv. `"1955-1956": "Hoofdklasse A"` |
| `labels` | object seizoen → tekst | bijzonderheid van het seizoen: `Kampioen`, `Promotie`, `Degradatie`, `Bekerwinnaar`, `Periodetitel`; meerdere gescheiden door `|` (bijv. `"Promotie|Periodetitel"`) |
| `players` | lijst | alle spelers, zie *Speler* |
| `staff` | lijst | trainers, voorzitters, bestuur, zie *Clubmens* |
| `matches` | lijst | alle gespeelde wedstrijden, zie *Wedstrijd* |
| `fixtures` | lijst | nog te spelen wedstrijden dit seizoen |
| `squads` | object | selecties per seizoen |
| `squad` | object | huidige selectie (met rugnummers) |
| `tables` | object seizoen → stand | eindstand/actuele stand per seizoen |
| `seizoen_delen` | object seizoen → lijst | seizoenen met meerdere delen (alleen 1954-1955, drie delen: `NBVB` = Sportclub Venlo '54 en `KNVB-najaar` = VVV in de afgebroken KNVB-competitie (amateurs: `amateur: true`, de duels hebben `tp: "A"`), beide `fase: "najaar 1954 (afgebroken)"`; daarna `KNVB` = VVV `fase: "na de fusie"`). Per deel: `deel`, `fase`, `ploeg`, `bond`, `competitie`, `van`, `tot`, `trainer`?, `notitie`?, `doelpuntenmakers`? (`{naam: goals}` als per wedstrijd onbekend), `selectie_bron`?, `stand` (zelfde vorm als `tables[s]`, of de tekst `"tables"` = gebruik `tables[s]`), `wedstrijden` (wedstrijd-ID's), `selectie` (`{i?, id?, naam, pos?, officieel, oefen?, goals, notitie?}`; `notitie` bij een twijfelachtige vermelding; zonder `i`/`id` als de speler verder nergens in de data staat). Bedoeld voor een keuze NBVB/KNVB bij dat seizoen; wedstrijden van een deel zijn ook te herkennen aan `ploeg` |
| `extra_competitie` | object seizoen → object | extra (nood)competitie naast de gewone competitie (nu alleen 1982-1983, eerste divisie): `{naam, periode, uitleg, winnaar{club, doelpunten, duels, notitie, een_bron?, bronnen}, telt_mee (false), vvv[{d, o, w (wedstrijd-ID), uitslag, notitie?}], programma[{datum, thuis, uit, uitslag?, notitie?}], bronnen[]}`. De VVV-duels staan in `matches` als oefenduel. Bron `pipeline/extra_competitie.json` |
| `periodetitels` | object seizoen → lijst | welke periodetitel VVV won: `[{periode, beslist (datum), notitie, bronnen[], een_bron?}]` (aanvulling op `labels`; nu 1982-1983 en 1983-1984). `een_bron: true` = de titel rust op één bron (besluit Dave), bijv. 1983-1984 (tv-beelden met de periodestand). Bron `pipeline/periodetitels.json` |
| `nacompetitie` | object seizoen → object | nacompetitie in poulevorm, in beide tijdperken (bijv. de promotiecompetitie 1922-23 en 1975-76, 1981-84, 1990-91, 1986-88 (UEFA-nacompetitie, geen promotie), 1993-97, 2003-05; welke seizoenen er zijn, volgt uit de sleutels van dit object). Bron `pipeline/nacompetitie.json` (uitslagen per groep; RSSSF + nl.wikipedia). Per seizoen: `naam`, `opzet`, `punten_winst` (2 t/m 1994-95, daarna 3), `groepen`, `wedstrijden` (ID's van de P-duels van VVV), `van`, `tot`, `bronnen`, `notitie`?. Per groep: `naam`, `uitslagen` (`[thuis, uit, thuisgoals, uitgoals]`, ook duels zonder VVV; in `pipeline/nacompetitie.json` mag een 5e element `"JJJJ-MM-DD"` staan om het eigen duel te kiezen als VVV dezelfde tegenstander vaker thuis of uit trof, bijv. Maurits 1942; in `data.json` blijven het vier elementen), `wedstrijden` (ID's van VVV in die groep), `stand` (zelfde vorm als `tables[s]`, berekend uit de uitslagen; ontbreekt bij een finale) of `finale: true`. Zijn niet alle groepsduels bekend, dan komt de stand uit de krant (`stand_krant` in de bron: `rijen` [club, gespeeld, w, g, v, voor, tegen, punten], `bronnen`, `notitie`; 30-12-2026, nu 1916-1917): `stand.src` = de kranten, `stand.notitie` zegt dat de uitslagen onvolledig zijn, en `uitslagen` heeft dan alleen de bekende duels. De bouw stopt als de rij van VVV niet klopt met de eigen duels of de stand niet sluit (winst = verlies, voor = tegen, punten). De uitslagen van VVV worden bij de build tegen de eigen P-duels gecontroleerd. Bedoeld om bij die seizoenen te kunnen wisselen tussen competitie en nacompetitie |
| `clubaliassen` | object andere schrijfwijze → clubnaam | bijv. `"AFC Ajax": "Ajax"`. Alle clubnamen in `matches`, `tables`, `fixtures` en `clubs` zijn al gelijkgetrokken (bron: `pipeline/club_aliassen.json`), dus een clubnaam in een stand is altijd dezelfde als bij de wedstrijden. Is een schrijfwijze in een stand alleen in bepaalde seizoenen dezelfde club (bijv. Emma: Treebeek of Dordrecht), dan staat ze in `club_aliassen.json` onder `standen` (alleen standen, per seizoen; 30-12-2026); `scripts/check.py` waarschuwt voor een stand-naam die niet de naam uit de wedstrijden van dat seizoen is. Samengevoegde clubs (`club_aliassen.json` `samengevoegd`, besluit Dave 30-12-2026: dezelfde club onder twee namen krijgt één naam en één clubpagina, bijv. `"NAC": "NAC Breda"`, `"Feijenoord": "Feyenoord"`) staan hier ook in; zie `matches[].ot` voor de naam van toen. Dit veld is nodig om zoekopdrachten en oude links (`#/club/<oude naam>`) op een oude schrijfwijze te laten werken |
| `clubs` | object clubnaam → info | land en status van tegenstanders |
| `clubsoort` | object clubnaam → `{s, bron?, moeder?}` | soort club per tegenstander (besluit Dave 2-1-2027; nieuw veld, geen fmt-verhoging): `s` = `prof` (heeft ooit betaald voetbal gespeeld, ook als de club in de amateurtijd nog amateur was of later amateur werd), `amateur` of `overig` (alleen elftallen die geen club zijn: militair, nationaal, bonds-, gelegenheids- en gecombineerd elftal). Ontbreekt een club, dan is de soort onbekend. `prof` zonder `bron` en zonder `moeder` is automatisch: de club speelde in de proftijd een competitie- of nacompetitieduel (`c` C/P, niet `tp` A) tegen VVV, ook in de NBVB tegen Sportclub Venlo '54. `moeder` = de club van een jeugd-, jong-, U23-, tweede of reserve-elftal (Jong PSV → PSV, MVV 2 → MVV Maastricht); zonder eigen soort neemt het elftal de soort van de moederclub over. Met `bron` (naamsvermelding) uit `pipeline/clubsoort.json`; `amateur` tegen automatisch prof stopt de bouw. Clubnamen na het gelijktrekken (zoals `matches[].o`) |
| `id_samengevoegd` | object oud persoons-ID → `{id, reden, datum?}` | samengevoegde personen (29-12-2026): een oud ID uit `personen_ids.tsv` dat niemand meer heeft, met het ID waaronder de persoon nu staat (`id`, altijd een bestaande speler of clubmens; ketens zijn al gevolgd). Voor de site: een link naar het oude ID stuurt door naar `id`. `reden` is Nederlandse verantwoording, niet bedoeld om te tonen. Bron `pipeline/personen_samengevoegd.json`; de bouw stopt als het oude ID nog in gebruik is, het nieuwe niet bestaat of er een kring is |
| `ccol` | object clubnaam → [kleur1, kleur2] | clubkleuren (hex) voor badges |

### Publicatiefilter (chat C, besluit Dave 29-12-2026)
Alle gepubliceerde bestanden (`data.json`, `stats.json`, `week.json`, `beelden.json`, `media.json`) gaan bij de bouw als laatste stap door
`pipeline/publicatie.py`. Dat haalt interne opmerkingen uit de tekstvelden (notitie, note, beoordeling, bronnaam, toestemming, …); de
brondata houdt ze. Weg: "besluit/opdracht/aanwijzing/bevestigd door Dave <datum>" (met de haakjes en leestekens), `[[intern: …]]`,
"(rest)onderzoek <datum> (docs/…)", bestandsnamen (`….pdf`, `stadions.json`), veldnamen tussen backticks, de vertaalopmerking en een
persoons-ID tussen haakjes. Vervangen: "(oude) historiesite"/"oude site" → "clubarchief" (bronnaam "Clubarchief VVV-Venlo
(historiesite)" → "Clubarchief VVV-Venlo"), "beheerder" → "redactie" (pbron/bron "beheerder" → "opgave aan de redactie"; "beheerder
(geen bron opgegeven)" → "opgave aan de redactie (geen bron opgegeven)"). Nooit op `id`, `p`, `n`, `url`, `link`, `src`, datums en codes
(lijst `NIET_SLEUTELS`). Een tekst wordt nooit leeg. Het filter verandert geen getallen en geen structuur, alleen tekst; `scripts/check.py`
geeft een FOUT als er na het filter nog een interne term in een gepubliceerd bestand staat. Geen fmt-verhoging: de velden en hun
betekenis blijven gelijk.

### Versies (`fmt`)
| fmt | sinds | wijziging |
|---|---|---|
| 2 | – | compact formaat (`k`, korte opstellingsrijen; uitgepakt door `unpack` in `site/assets/logic.js`) |
| 3 | 24-12-2026 | `matches[].raw` verdwenen (letterlijke doelpuntentekst van de oude historiesite, besluit Dave); in de plaats bij duels zonder `ev`: `matches[].doelpuntenmakers`. Verder gelijk aan 2 |
| 4 | 28-12-2026 | type `E` (Europees) vervalt: de 12 Intertoto-duels van 1961 en 1978 zijn nu `c: "V"` met `soort: "toernooi"` en `toernooi: "Zomertoernooi (Intertoto)"` en tellen nergens mee (besluit Dave 28-12-2026: de UEFA rekent het niet als officieel; het was een zomertoernooi dat de UEFA pas in 1995 overnam). `types` heeft geen `E` meer. Wedstrijd-ID's (`wid`) ongewijzigd. Verder gelijk aan 3 |

## Wedstrijdtype (`c`)

| Code | Betekenis | Telt mee voor jubilea, mijlpalen, records |
|---|---|---|
| `C` | Competitie | ja |
| `B` | KNVB Beker | ja |
| `P` | Play-offs / nacompetitie | ja |
| `R` | Regionale beker: officiële beker van een regionale bond, geen KNVB-beker (30-12-2026; nu alleen de finale om de Limburgse beker, MSV – VVV 7-0, 3-9-1916). De naam staat in `competitie` (`"Limburgse beker (LVB)"`). Telt als officieel amateurduel (totalen, spelerstotalen, seizoensbalans `wgv`), niet als KNVB-beker en niet in de competitie(stand). Andere toernooien van een regionale bond (LVB-wisselschild, seriewedstrijden) blijven `V` | ja (amateurtijd: alleen de amateurtotalen) |
| `V` | Oefenduel | **nee** (wel tonen) |
| `X` | Niet meegeteld (bijv. gestaakt/geannuleerd) | **nee** |
| `O` | Type onbekend (vooral amateurtijd: bron zegt niet of het competitie of vriendschappelijk was) | **nee** |

Type `E` (Europees, Intertoto 1961 en 1978) bestaat sinds fmt 4 niet meer: die duels zijn oefenduels in het toernooi "Zomertoernooi (Intertoto)" (besluit Dave 28-12-2026: de UEFA rekent het niet als officieel; het was een zomertoernooi dat de UEFA pas in 1995 overnam). De nacompetities om een UEFA Cup-plaats van 1987 en 1988 zijn `P` en tellen mee.

## Speler (`players[i]`)

| Veld | Voorbeeld | Betekenis |
|---|---|---|
| `id` | `"frans-swinkels"` | vaste persoons-ID (dezelfde als bij `staff` als iemand ook clubmens was) |
| `n` | `"Frans Swinkels"` | naam; een weergavenaam uit `pipeline/personen_extra.json` (veld `naam`) gaat voor de naam uit de bronnen (het `id` blijft gelijk) |
| `b` | `"1931-11-02"` | geboortedatum (`""` = onbekend) |
| `pos` | `"K"` | positie: `K` keeper, `V` verdediger, `M` middenvelder, `A` aanvaller. Uit de bronnen of `pipeline/pos_fix.txt`; die geldt voor alle spelers, ook amateurspelers en selectiespelers zonder duel (sinds 29-12-2026); een positie uit de bronnen wordt daardoor niet overschreven |
| `dd` | `"1994-05-03"` | overlijdensdatum; `""` bij een speler = een bron (bijv. Wikipedia met "?", voetbal.com zonder datum) noemt hem overleden zonder datum: telt als overleden, datum onbekend (`ds` = die bron; 29-12-2026). Ontbreekt `dd` = niets bekend. Bij `staff` is `""` gewoon onbekend |
| `dj` | `"1976-05"` | onvolledige sterfdatum als de volledige datum onbekend is (besluit Dave 29-12-2026): tekst `"JJJJ"` of `"JJJJ-MM"`, nooit samen met `dd` (`dd` is altijd een volledige datum `JJJJ-MM-DD`); bron in `ds`. Uit `pipeline/personen_extra.json` (veld `dj`, minstens één bron; bij meer bronnen wijst `ds` aan welke de sterfdatum geeft). Wie `dd` of `dj` heeft, is overleden: geen leeftijd nu, geen sterfdag in een kalender, geen exacte leeftijd bij overlijden (`stats.json` → `overlijdensleeftijd` alleen met `b` en `dd`), in `week.json` → `jarigen` met `overleden: true`. Toon: Overleden: mei 1976, Amsterdam / Gestorben: Mai 1976 / Died: May 1976 (met `dp`); bij alleen een jaar: Overleden: 1976. Een volledige `dd` uit het beheerscherm vervangt `dj`. `check.py` geeft een fout bij `dj` met `dd`, een `dj` dat geen `"JJJJ"`/`"JJJJ-MM"` is, vóór de geboortedatum ligt of geen bron heeft |
| `ds` | `"historiesite"` | bron van de overlijdensdatum (of van de onvolledige sterfdatum `dj`) |
| `ovl` | `1` | overleden, datum onbekend (besluit Dave 29-12-2026): geen `dd`/`dj`, wel een volledige geboortedatum, en op de dag van de bouw 110 jaar of ouder. Berekend in `build_data.py` (`pipeline/overlijden.py`, `markeer_ovl`; met `PEILDATUM=JJJJ-MM-DD` een vaste datum), nooit in de brondata; geen verzonnen datum, jaar of leeftijd. Niet bij een speler met `dd: ""` (die is al overleden, datum onbekend). Ook bij `staff`. Telt overal als overleden (`week.json` → `jarigen` met `overleden: true`, geen leeftijd); de sterfdatum blijft een onderzoekspunt in `docs/CONTROLE.md`. Toon: kruisje en "Overleden, datum onbekend" |
| `dn` | tekst | notitie als bronnen verschillen |
| `du` | `1` | overlijdensdatum onzeker |
| `fn`, `gp`, `dp`, `l` | `"Jos"`, `"Nigeria"` | volledige naam, geboorte- en overlijdensplaats, land (uit `pipeline/personen_extra.json`, o.a. via het beheerscherm; ook bij `staff` als die het veld nog niet had) |
| `levensloop` | lijst `{d, tekst, bronnen[], een_bron?, notitie?}` (16-12-2026) | gebeurtenissen uit het leven van de persoon, ook buiten VVV, voor de profielpagina als tijdlijn; op datum gesorteerd. `d` = `JJJJ-MM-DD`, `JJJJ-MM`, `JJJJ`, een periode (`1913-1920`) of een vrije aanduiding (`± 1934`); `bronnen` = leesbare bronvermeldingen (krant + datum, archief). `een_bron: true` bij één bron (altijd gezet als er minder dan twee bronnen zijn); toon dat. Alleen bij personen met een bron in `pipeline/personen_tijdlijn.json` (ook bij `staff`). Gaat om het leven van de persoon, niet om de duels van de club (die staan in `stats.json` → `tijdlijn`) |
| `pbron` | `["Wikipedia", "Transfermarkt"]` | bronnen van die aanvullende persoonsgegevens |
| `bijn` | `["Mondje"]` | bijnamen en andere roepnamen (besluit Dave 29-12-2026), bij spelers en clubmensen; uit `pipeline/personen_extra.json` → `bijnamen` (elk met minstens één bron; niet de weergavenaam of de voornaam daarin, geen dubbele). De bronnen staan ook in `pbron`. Toon: Volledige naam: Jan Simon Heger ("Mondje"); zonder `fn`: alleen ("Mondje"). Zoeken vindt de persoon ook op een bijnaam |
| `sw` | `["Ben Spreeuwenberg"]` | andere schrijfwijzen van de naam (besluit Dave 29-12-2026), bij spelers en clubmensen (ook uit `club.txt`); uit `pipeline/personen_extra.json` → `schrijfwijzen` (lijst van teksten; alleen vormen die met bron in de notitie staan). Alleen om op te zoeken: nooit tonen, ook niet als bijnaam. Geen dubbele, niet gelijk aan `n`, `fn` of een bijnaam (`build_data.py`, `check.py`) |
| `toel` | `{nl, de, en}` | toelichting voor de lezer (30-12-2026), bij spelers en clubmensen: een korte, bewust publieke uitleg, altijd in alle drie de talen (bijv. "Waarschijnlijk de zoon van …"). Uit `pipeline/personen_extra.json` `toelichting: {nl, de, en}`; de bouw stopt als een taal ontbreekt of leeg is. Los van `notitie` in de brondata, die intern blijft en niet in `data.json` komt. Gaat door het publicatiefilter. Voor de site: tonen op de persoonspagina in de taal van de lezer |
| `kop` | `"waarschijnlijk"` | koppeling van de persoon met akte of bidprentje waarschijnlijk, niet rechtstreeks bewezen (besluit Dave 30-12-2026): naam en leeftijd passen, maar geen bron noemt de persoon en deze levensdata samen. Alleen bij wie levensdata heeft (`b`, `dd` of `dj`); bij spelers en clubmensen (één ID dat beide is: in beide records). Uit `pipeline/personen_extra.json` `koppeling: "waarschijnlijk"` (enige waarde). De site toont dan de vaste regel "Levensdata waarschijnlijk: naam en leeftijd passen, maar geen bron noemt de speler en deze gegevens samen." (nl/de/en, rol D), één keer per persoon |
| `opr` | `1` | oprichter van VVV (wens Dave 2-1-2027), afgeleid uit `oprichting.oprichters[].persoon`: `1` = zeker dezelfde persoon, `2` = waarschijnlijk (`persoon_koppeling: "waarschijnlijk"`). Alleen aanwezig bij oprichters; op speler én clubmens met dat ID. Telt nergens mee. Nieuw veld, geen fmt-verhoging |
| `zonder_duel` | `true` | speler staat alleen via `pipeline/selectie_extra.json` (een bron, bijv. een kampioensplaat) bij VVV, zonder enig duel: achteraan in `players`, naam uit `personen_ids.tsv`; telt nergens mee en heeft geen blok in `stats.json` → `spelers` (22-12-2026) |
| `pbron_een` | `1` | die aanvullende persoonsgegevens rusten bewust op één primaire bron (bijv. een bidprentje van het Gemeentearchief Venlo); `personen_extra.json` kan (ook zonder `een_bron`) een ontbrekende geboortedatum `b` en overlijdensdatum `dd` of een onvolledige sterfdatum `dj` aanvullen (`ds` = die bron), nooit overschrijven |

## Wedstrijd (`matches[id]`)

| Veld | Voorbeeld | Betekenis |
|---|---|---|
| `d` | `"1954-11-28"` | datum |
| `wid` | `"1965-08-15-2"` | vast wedstrijd-ID: de datum, bij een tweede duel op dezelfde dag `-2`, enz. Verandert nooit; ook de verwijzingen `w` in `stats.json`, `week.json` en de beeldbank gebruiken dit ID. Zie *Algemene afspraken* (besluit Dave 14-12-2026) |
| `c` | `"C"` | wedstrijdtype |
| `tp` | `"A"` | tijdperk: `A` = amateurtijd (vóór het betaald voetbal, 1903–1954, plus de 9 duels van VVV in de afgebroken KNVB-amateurcompetitie najaar 1954 en de Zilveren Bal 1954). Ontbreekt = betaald voetbal |
| `bronnen` | `["Limburger Koerier 1905-12-29"]` | bronnen van een amateurduel, of krantenverslagen (Delpher) bij een profduel uit 1954-55 |
| `bronnenlijst` | lijst | per wedstrijd welke bronnen welke gegevens leveren: `[{naam, link?, velden[], verschillen?[], beoordeling?, notitie?}]`. `beoordeling` = uitkomst van het nazoeken van de verschillen van die bron (bijv. 'drie andere bronnen geven de 18e minuut; Wikipedia wijkt af'); zo'n verschil telt niet meer als open. `velden` in gewone woorden: welke gegevens met deze bron gecontroleerd zijn (uitslag, doelpunten, opstelling, wissels, kaarten, toeschouwers, scheidsrechter, ruststand, verslag, aftrap). `verschillen` = waar deze bron afwijkt van wat op de site staat. Afgeleid uit `src` en `bronnen`, aangevuld met `pipeline/wedstrijd_bronnen.json` en, voor competitieduels in het betaald voetbal, de RSSSF-seizoenspagina's in `pipeline/rsssf/` (bron `RSSSF – Nederland JJJJ/JJ`, veld uitslag; verschil als de uitslag afwijkt; zie `pipeline/rsssf.py`) en Wikipedia in `pipeline/wikipedia/` (bron `Wikipedia – <paginatitel>`; per wedstrijd veld voor veld vergeleken: uitslag, ruststand, doelpunten met maker en minuut, toeschouwers, scheidsrechter en basisopstelling; zie `pipeline/wikipedia.py`). Minuten die één minuut verschillen en toeschouwersaantallen die minder dan 1% verschillen gelden niet als verschil. `link` kan `beeld:<id>` zijn (een beeld uit de beeldbank). Clubarchief/historiesite heeft nooit een link. Automatisch ingevoerde duels (`wedstrijd-invoeren.yml`) hebben de bronnen `ESPN <datum>` en `vvv-venlo.nl – <titel van het verslag>` (of `Wikipedia – <paginatitel>` als die er eerder was); het clubverslag geeft uitslag, ruststand, doelpunten en de opstelling van VVV, geen kaarten, toeschouwers of scheidsrechter. Een bron die een wedstrijd met gegevens noemt (Transfermarkt, voetbal.com, Wikipedia …) telt altijd ook voor de uitslag. Het clubarchief staat alleen bij wedstrijden die echt van de historiesite komen: niet bij `src.m = "toegevoegd"`, en bij oefenduels alleen als `src.b = "site"` (bij `"WP"` is Wikipedia de bron; bij `"delpher"` komt het duel uit `pipeline/oefen_kranten.json` en staan alleen de krantenbronnen in de lijst) |
| `broncontrole` | object | samenvatting van `bronnenlijst`: per gegeven het aantal onafhankelijke herkomsten dat het bevestigt (`uitslag`, `opstelling`, `doelpunten`; alle Wikipedia-artikelen, elke taal, samen één herkomst, sinds 29-12-2026, `pipeline/herkomst.py`; ze blijven allebei in `bronnenlijst`), `verschillen` (aantal open afwijkingen), `verschillen_beoordeeld` (aantal nagezochte afwijkingen) en `alleen_clubarchief` (gegevens die nog alleen uit het clubarchief komen). Het clubarchief (historiesite) verdwijnt op termijn als bron, omdat deze site de opvolger wordt; `docs/CONTROLE.md` telt per seizoen de duels waarvan de uitslag nog alleen uit het clubarchief komt |
| `een_bron` | `true` | gebaseerd op één bron (toegestaan voor de amateurtijd); toon bijv. "bron: één krantenverslag". Amateurduels: gezet bij minder dan twee bronregels, of als de brondata `een_bron: true` of status `één bron` hebben (ook bij aankondiging + verslag uit dezelfde krant; 15-12-2026) |
| `een_bron_velden` | `["kaarten"]` | profduel: gegevens die bewust op één bron rusten (besluit Dave 16-12-2026): `kaarten` (minuut van een rode kaart; sinds 19-12-2026 ook automatisch gezet door de bouw bij kaarten die de automatische invoer uit één bron heeft, en weer weggehaald als een tweede bron dezelfde kaarten geeft, zie *Beheerlaag*), `doelpunten` (doelpuntminuten), `opstelling` (voorlopige opstelling). Toon bij dat gegeven bijv. "één bron"; de bron staat in `bronnenlijst`. Bron: `match_fix.json`, voor kaarten ook de beheerlaag (`beheer_laag.py`) |
| `plaats` | `"Roermond"` | speelplaats, als bekend |
| `competitie` | `"1e Klasse C"` | competitie/afdeling in de amateurtijd |
| `h` | `1` / `0` | 1 = VVV speelt thuis, 0 = uit |
| `o` | `"Ajax"` | tegenstander |
| `ot` | `"NAC"` | naam van de tegenstander in die tijd, alleen bij een samengevoegde club (`club_aliassen.json` `samengevoegd` met `naam_toen: true`, besluit Dave 30-12-2026). `o` is dan de vaste naam van de clubpagina (bijv. `NAC Breda`) en `n` toont de naam van toen (`VVV - NAC`). Nieuw veld, geen fmt-verhoging (30-12-2026) |
| `gf`, `ga` | `3`, `2` | doelpunten VVV, doelpunten tegenstander (eindstand) |
| `na_protest` | `[2, 2]` | alleen weergave: de uitslag [thuis, uit] die volgt uit een toegewezen protest, als geen bron die als officiële uitslag noemt (1-1-2027, besluit Dave: Wilhelmina – VVV 13-11-1910 blijft 2-1 met "(2-2)" erachter). Telt nergens mee: `gf`/`ga`, totalen, standen en reeksen blijven de uitslag op het veld. Is de nieuwe uitslag wel officieel (Helmond – VVV 1937, Wilhelmina 1936), dan zijn `gf`/`ga` aangepast en ontbreekt dit veld. Uit `pipeline/amateur/wedstrijden.json`; nieuw veld, geen fmt-verhoging |
| `ht` | `"1-1"` | ruststand (thuis-uit). Waar geen bron hem geeft, berekend uit een compleet scoreverloop; dan staat `src.ht = "berekend"` |
| `k` | `1` | hoe de **bron** VVV bij deze wedstrijd noemt: ontbreekt = "VVV-Venlo", 1 = "VVV", 2 = "FC VVV". Wisselt per wedstrijd; **niet** gebruiken als clubnaamgeschiedenis (zie `clubnamen`, gepland) |
| `n` | `"VVV - BVV"` | volledige wedstrijdnaam als die afwijkt van het standaardpatroon |
| `s` | `"1960-1961"` | seizoen, alleen als het afwijkt van wat de datum zegt |
| `rd` | `"1e ronde"` | ronde (beker, play-offs) |
| `a` | `22000` | toeschouwers |
| `gestaakt` | `true` | het duel is gestaakt (besluit Dave 22-12-2026; `pipeline/gestaakte_duels.json`, `gestaakt.py`). `c` blijft `"X"`: het telt nergens mee. De vaste notitie "Gestaakt en later opnieuw (uit)gespeeld" vervalt dan; een notitie met eigen inhoud blijft |
| `geschrapt` | `true` | de uitslag is achteraf geschrapt (besluit Dave 24-12-2026; sectie `geschrapt` in `pipeline/gestaakte_duels.json`, `gestaakt.py`), nu SC Amersfoort – FC VVV 17-10-1982 (faillissement SC Amersfoort). `c` blijft `"X"`: het telt nergens mee. **Verschil met `gestaakt`:** een gestaakt duel is afgebroken en heeft geen eindstand (`gf`/`ga` = de stand bij het staken); een geschrapt duel is uitgespeeld en heeft een eindstand, die alleen niet telt. Toon dus gewoon de uitslag, met het label "geschrapt"; geen uitslagbolletje (winst/verlies) omdat het niet meetelt. Nooit samen met `gestaakt` |
| `c_orig` | `"C"` | bij `gestaakt` of `geschrapt`: de soort waarin het duel gespeeld werd (codes als `c`). Toon dit met het label "gestaakt" of "geschrapt" in plaats van "niet meegeteld" |
| `overgespeeld` | `"1956-12-26"` | alleen bij `gestaakt`, optioneel: `wid` van het overgespeelde duel of het restant |
| `restant` | `true` | alleen bij `gestaakt`, optioneel: het duel van `overgespeeld` is het restant (alleen de rest van de speeltijd), geen volledige overspeling (nu Heracles Almelo 9-5-1993 → 12-5-1993) |
| `teruggetrokken` | `true` | VVV trok zich terug of kwam niet opdagen (besluit Dave 22-12-2026: beide heten teruggetrokken; `pipeline/niet_gespeeld.json`). Alleen een label: `c` blijft zoals de brondata hem geeft en het duel telt mee als nederlaag (reglementaire of toegewezen uitslag). Toon "VVV trok zich terug"; het verliesbolletje blijft |
| `zonder_publiek` | `"coronamaatregelen"` | alleen bij een officieel duel dat zonder publiek is gespeeld: de reden (nu alleen coronamaatregelen, 2020-21 en 14-11-2021 t/m 21-01-2022; besluit Dave 21-12-2026; `pipeline/zonder_publiek.py`). `a` is dan `0`. Toon "zonder publiek (coronamaatregelen)" in plaats van 0 of leeg. Telt niet als ontbrekend toeschouwersaantal en niet mee in toeschouwersrecords of -gemiddelden |
| `besloten` | `true` | alleen bij een oefenduel (`c` V) dat besloten (zonder publiek) werd gespeeld volgens de Wikipedia-seizoenspagina (toeschouwers "0 (niet toegankelijk voor publiek)" of "0 (besloten)"); `src.besloten` = die pagina. `pipeline/besloten.py`, verzoek Dave 24-12-2026. `a` blijft leeg; telt niet mee in toeschouwerstellingen (oefenduels tellen daar al niet). Toon bij Toeschouwers "Besloten" (de "nicht öffentlich", en "behind closed doors"). Iets anders dan `zonder_publiek` (officiële coronaduels) |
| `tr` | `"Ferdi Silz"` | trainer VVV |
| `rf` | `"Gert-Jan de Boer"` | scheidsrechter |
| `lu` | zie onder | opstelling VVV |
| `ev` | zie onder | doelpunten in volgorde |
| `cd` | zie onder | kaarten |
| `mp` | zie onder | gemiste/gestopte strafschoppen |
| `pen` | `[VVV, tegenstander]` | strafschoppenserie na de wedstrijd, bijv. `[4, 3]` = VVV wint na strafschoppen. De uitslag `gf`/`ga` blijft de stand na 90/120 minuten (officieel gelijk). Bij een tweeluik (bijv. play-offs 2008) kan de wedstrijd zelf gewonnen zijn en de serie verloren. In de extra competitie van 1983 (oefenduels, `c: "V"`: SC Cambuur – VVV 29-1-1983 en VVV – SVV 3-5-1983) werd na élk duel een strafschoppenserie genomen voor extra doelpunten in die competitie (correctie Dave 19-12-2026). De uitslag van het duel is de reguliere stand in `gf`/`ga`; de serie veranderde niets aan wie won (Cambuur won 2-0, VVV won 4-2). Zo'n `pen` is dus geen beslissing na strafschoppen. **Een gelijke stand** (`[4, 4]`) mag daarom alleen bij VVV – SVV 3-5-1983: de serie heeft dan geen winnaar, maar het duel wel ("geen winnaar van de serie" is niet hetzelfde als "duel zonder winnaar"). `stats.json` telt een serie alleen als gewonnen of verloren (`W_ns`/`V_ns`) bij een gelijke reguliere stand, dus nooit bij deze twee duels. Bij alle andere duels heeft de serie een winnaar; `scripts/check.py` geeft een FOUT bij een gelijke stand elders |
| `pv` | zie onder | verloop van de strafschoppenserie, alleen als bekend |
| `doelpuntenmakers` | `[{"i":8,"n":3,"pen":1},{"p":"Valk","f":"ed"}]` | alleen bij een duel zonder `ev`: VVV-doelpuntenmakers zonder minuten en tussenstanden. `i` = speler (of `p` = naam), `n` = aantal doelpunten (weg = 1), `pen` = waarvan uit een strafschop, `f` = `pen` (strafschop) of `ed` (eigen doelpunt van de tegenstander). Afgeleid uit het clubarchief door `pipeline/doelpuntenmakers.py` (chat C). Vervangt `raw` (de letterlijke tekst van de oude historiesite, sinds 24-12-2026 niet meer gepubliceerd, besluit Dave; `fmt` 3) |
| `note` | tekst | bijzonderheid |
| `ploeg` | tekst | alleen als niet VVV zelf speelde maar een club die in VVV opging: `"Sportclub Venlo '54"` (NBVB, aug–nov 1954, fuseerde 26-11-1954 met VVV). Telt mee als betaald voetbal; `n` bevat dan de wedstrijdnaam met die clubnaam |
| `t` | `"18:00"` | aanvangstijd (geplande aftrap, lokale tijd), als bekend. Bron: `pipeline/aftraptijden.json` (twee bronnen per tijd, ook voor `fixtures`), `match_fix.json` of het beheerscherm; de bronnen staan in `bronnenlijst` met het veld `aftrap`. Een vertraagde aftrap staat in `note` |
| `soort`, `toernooi` | tekst | `soort: "toernooi"` bij duels in een echt toernooi buiten de KNVB-competities, met de naam in `toernooi` (bijv. Zilveren Bal 1954; in de amateurtijd ook `LVB-wisselschild` en `Venlo-beker`, uit `pipeline/amateur/wedstrijden.json`). Type blijft `V`: telt niet mee voor officiële statistieken, maar toon het als toernooi, niet als gewoon oefenduel |
| `prijs` | tekst | gewonnen prijs bij deze wedstrijd buiten de gewone competities, bijv. `"Zilveren Bal"` (finale 29-08-1954) of `"LVB-wisselschild"` (finale 26-06-1938); komt als `prijs` in de tijdlijn en de erelijst |
| `duur` | getal | reguliere speelduur in minuten, bijv. `60` (2x30) of `70` (2x35). Ontbreekt = 90 (besluit 10-12-2026; bijv. Zilveren Bal 1954 t/m halve finale) |
| `verlenging` | getal | minuten verlenging, bijv. `30` (2x15). Ontbreekt = geen, tenzij de notitie het losse woord "verlenging" (niet na "geen"/"zonder") of het losse "n.v." (kleine letters, dus niet "K.N.V.B.") noemt of er een wissel-, doelpunt- of kaartminuut na de reguliere tijd + 5 valt (dan 30) |
| `stadion` | tekst | brongegeven: stadion en plaats als een bron het noemt, bijv. `"Sportpark De Berckt, Baarlo"`. Niet direct tonen: het stadion per wedstrijd (ook afgeleid en met de naam op die datum) staat in `stats.json` → `stadion_per_wedstrijd`, zie *Stadions* |
| `competitie` | tekst | naam van de competitie als die afwijkt van het type, bijv. `"NBVB"` of `"1e Klasse C"` |
| `src` | object | per veld de bron: `TM` Transfermarkt, `VB` voetbal.com, `TM+VB` beide, `site` clubarchief, `voetbalarchieven` voetbalarchieven.nl (bij `a` en `rf`: aangevuld waar het veld ontbrak; bij `ev`: `voetbalarchieven+opstelling` = scoreverloop van voetbalarchieven.nl, doelpuntenmakers gecontroleerd tegen de opstelling, zonder minuten), `kranten` krantenverslag via Delpher (`pipeline/kranten_1954_55.json`; alleen lege velden gevuld), `staf` (bij `tr`: een via de beheerlaag of de automatische invoer toegevoegd duel zonder trainer krijgt de hoofdtrainer uit `staff` (`f: "T"`) van dat seizoen; bij meer hoofdtrainers in het seizoen de trainer van het vorige officiële duel als dat een van hen is, anders blijft `tr` leeg en meldt de bouw het; `beheer_laag.trainer_uit_staf`, 22-12-2026; ook bij oefenduels zonder trainer, besluit Dave 22-12-2026: één hoofdtrainer in de staf-seizoenen van dat seizoen, of bij meer die van het dichtstbijzijnde officiële duel ervóór in dat seizoen, anders het eerste erna; geen hoofdtrainer in de staf = leeg; dezelfde regel bij gestaakte en geschrapte duels (`c` X met `c_orig`) zonder trainer, besluit Dave 24-12-2026; `beheer_laag.oefen_trainers`, ná het aanvullen van de trainerseizoenen; juli hoort bij het nieuwe seizoen, juni bij het oude), `Wikipedia` (bij `rf`: overgenomen uit de Wikipedia-wedstrijdtabel waar `rf` leeg was, volledige naam uit de link, hoofdscheidsrechter; besluit Dave 21-12-2026, `pipeline/scheidsrechter_wp.py`; de bron staat in `bronnenlijst` als `Wikipedia – <paginatitel>` met veld scheidsrechter) |

### Opstelling `lu`
Lijst van regels `[speler, basis, goals, geel, rood, wisselminuut]`.
Ontbrekende staartwaarden zijn 0 (de regel wordt ingekort).
In de amateurtijd kan `lu` onvolledig zijn: alleen de spelers die een krantenverslag noemt (`src.lu = "krantenverslag (onvolledig)"`, brondata `spelers` in `pipeline/amateur/wedstrijden.json`). Zulke spelers staan soms alleen met achternaam in `players` (voornaam onbekend).

**Stadion in de brondata van de amateurtijd** (11-12-2026): een amateurduel in `pipeline/amateur/wedstrijden.json`
mag `stadion` hebben (tekst, bijv. `"De Kraal"` of `"Sportpark De Berckt, Baarlo"`); `build_data.py` geeft het door
als `stadion` in `data.json`, en `stats.json` → `stadion_per_wedstrijd` koppelt het via de naam of een alias aan het
stadionregister (`pipeline/stadions.json`). Een onbekende naam wordt een eigen stadion in de uitvoer
(`uit_wedstrijddata`); zet het dan in het register. De link naar een krantenartikel (Delpher) staat al bij
`bronnenlijst[].link` (uit `bronnen[].url` in de brondata).

**Status in de brondata van de amateurtijd:** `build_data.py` neemt alleen duels met status `bevestigd` of `één bron` op. Duels met
`datum ontbreekt` of `uitslag ontbreekt` (uitslag nog niet gevonden) blijven weg uit `data.json` en staan alleen in de brondata;
`scripts/merge_voetbalarchieven.py` behandelt alleen `datum ontbreekt` (zet die op `bevestigd` zodra er een datum is).

**Wissels in de brondata van de amateurtijd** (`pipeline/amateur/wedstrijden.json`, besluit 10-12-2026).
Naast `spelers` (de basisspelers) kan een wedstrijd hebben:
- `invallers`: `[{"naam": "Jan Hofstede", "voor": "Jan Heger", "m": "60"}]`. `voor` en `m` zijn optioneel.
  De invaller hoort niet ook in `spelers` te staan.
- `uitgevallen`: `[{"naam": "Jan Heger", "m": "60"}]` voor wie eruit ging zonder vervanger (geblesseerd,
  in de tijd zonder wissels).

`build_data.py` zet dit om naar de bestaande codes in `lu`: de invaller krijgt `[id, 0, goals, 0, 0, "I60"]`,
wie eruit gaat krijgt `"U60"` (zonder minuut: `"I"` en `"U"`; een invaller die er weer uit gaat: `"I30/U75"`).
Doelpunten in `ev` (veld `p`) worden ook aan invallers gekoppeld. Staat een naam bij `voor` of `uitgevallen`
die niet in `spelers` of `invallers` staat, dan stopt de bouw met een foutmelding.

| Positie | Betekenis |
|---|---|
| 0 | speler-index in `players` |
| 1 | 1 = basisspeler, 0 = invaller |
| 2 | aantal doelpunten |
| 3 | gele kaarten |
| 4 | rode kaart |
| 5 | wisselcode (tekst): `U70` = eruit in de 70e minuut, `I46` = erin in de 46e minuut, `I46/U87` = erin en weer eruit, `U` of `I` zonder getal = gewisseld, minuut onbekend; ook `90+2`. Scheidingsteken soms `,` of spatie. `stats.json` geeft het ontleed als `erin`/`eruit` |

Voorbeeld: `[4, 1, 1]` = speler 4, basis, 1 doelpunt.

### Doelpunten `ev`
`{"m": "17", "v": 1, "s": [1, 0], "i": 2, "p": "naam", "f": "pen"}`
- `m` minuut (tekst, ook `"45+2"`), `v` 1 = doelpunt VVV, 0 = tegenstander
- `s` stand na dit doelpunt als `[thuis, uit]`
- `i` speler-index (alleen VVV; bij `v: 0` met `f: "ed"` is het een eigen doelpunt van die VVV-speler, `src.ed = "afgeleid"` als dat uit opstelling en scoreverloop is afgeleid), `p` naam (tegenstander, of als die afwijkt; in de amateurtijd soms alleen een initiaal of omschrijving), `f` `"pen"` strafschop, `"ed"` eigen doelpunt

### Kaarten `cd`
`{"m": "35", "p": "De la Cruz", "v": 0, "k": "y"}` — `k`: `y` geel, `yr` tweede geel, `r` rood. Vóór 2007 bevat `cd` de VVV-kaarten uit de opstelling (`src.cd = "opstelling"`), met een minuut alleen als Transfermarkt of voetbal.com die geeft (`"opstelling+minuut TM/voetbal.com"`); `m` is dan soms leeg. Namen bij kaarten van de tegenstander komen sinds 2007 uit `pipeline/kaarten_tegenstander.txt` (voetbal.com), alleen gekoppeld als minuut en soort overeenkomen met de kaart in de data.

### Strafschoppen `mp`
`{"m": "66", "v": 1, "k": "m", "i": 132}` — `k`: `m` gemist, `s` gestopt.

### Strafschoppenserie `pv`
`{"begin": "tegen", "vvv": [{"p": "Nick Venema", "r": 0, "hoe": "gestopt"}, ...], "tegen": [...]}`
— per ploeg de nemers in volgorde; `r` 1 = benut, 0 = gemist; `hoe` (optioneel) `gestopt` of `naast/over`;
`begin` = ploeg die de eerste nam (`vvv`, `tegen` of `null` als onbekend). Het aantal benutte klopt altijd met `pen`.
Bron: `pipeline/strafschoppen.json`.

## Clubmens (`staff[]`)

Bron: `pipeline/club.txt` – alle clubmensen op één plek, één regel per persoon met vaste kolommen (uitleg bovenin het bestand). Niet meer in de bouwcode aanvullen.

| Veld | Betekenis |
|---|---|
| `id` | vaste persoons-ID |
| `n` | naam |
| `f` | hoofdfunctie: `T` trainer, `Z` voorzitter, `B` bestuur & management, `S` ondersteunende staf (assistent-trainer, keeperstrainer, masseur, verzorger, teammanager, arts; alleen met twee bronnen, `check.py` waarschuwt anders) |
| `rollen` | lijst `{rol, f, s}`: de functies van deze persoon, per functie de soort (`T`, `Z`, `B`, `S`) en de seizoenen. `rol` is vrije tekst in een vaste schrijfwijze (voorzitter, secretaris, penningmeester, technisch directeur, algemeen directeur, elftalleider, masseur, …). `f` en `s` op de persoon zelf blijven het totaal. Ontbreekt als de functie niet bekend is. Bron: 15e kolom van `club.txt` (`rol\|soort\|seizoenen`, meerdere gescheiden door ` ;; `) |
| `s` | lijst seizoenen in functie |
| `b`, `dd` | geboorte- en overlijdensdatum |
| `dj`, `ds` | onvolledige sterfdatum (`"JJJJ"` of `"JJJJ-MM"`) en de bron daarvan; dezelfde regels als bij spelers (`dj`) |
| `gp`, `dp` | geboorte- en overlijdensplaats |
| `l` | land |
| `fn` | volledige naam |
| `by`, `bnote` | geboortejaar en notitie als de datum onzeker is |
| `src` | lijst `[bronnaam, url]` |
| `opr` | oprichter van VVV: `1` zeker, `2` waarschijnlijk (zie Speler, `opr`; 2-1-2027) |
| `u` | interne sleutel (niet tonen, niet als link gebruiken) |

## Selecties
- `squad`: `{ "s": seizoen, "src": bron, "p": [ {"i": speler, "nr": rugnummer, "pos": positie, "k": 1 als keeper} ] }`
- `squads.s[seizoen]`: dezelfde lijst per seizoen; `squads.cur` is het huidige seizoen;
  `squads.srcs[seizoen]` geeft een afwijkende bron. `squads.bronnen[seizoen]` = lijst `{naam, link?}` met de bronnen die Dave in het beheerscherm bij de selectie opgaf (krant en datum, boek, De Sloef); ontbreekt als er geen bron is opgegeven. Spelers die in dat seizoen een officieel duel speelden maar niet
  in de bronlijst stonden, worden automatisch toegevoegd met `via: "opstelling"` (telregel: wie speelde, hoort bij de selectie).
- `staff[].s` van trainers wordt automatisch aangevuld met elk seizoen waarin ze bij een officieel duel als trainer (`tr`) staan.

## Stand `tables[seizoen]`
`{ "src": bron, "notitie"?: tekst, "link"?: url, "bijgewerkt"?: datum, "rows": [ [plaats, club, gespeeld, W, G, V, voor, tegen, punten, isVVV, verliespunten?] ] }`
`punten` is tekst met alleen het aantal punten (bijv. `"39"`), in alle seizoenen. In de tweepuntentijd (t/m 1994-95)
staat op plek 10 het aantal verliespunten als getal (2 × gespeeld − punten); oude bronnen schreven `39:13`.
Na 1994-95 ontbreekt plek 10.
`src` is de naam van de bron van de stand (tekst): `"voetbal.com"`, `"Wikipedia"`, `"voetbalarchieven.nl"`, of bij een
stand uit de krant de krant met de datum (bijv. `"Limburger Koerier 7-5-1910, Stand der competities (Limburgsche Voetbalbond)"`);
bij een stand die uit losse uitslagen is opgemaakt een korte beschrijving van de bronnen. Bij de amateurstanden is dit de
`bron.naam` uit de brondata. `stats.json` gebruikt `src` als bron van de tijdlijnmomenten "Kampioen van de …" en promotie/degradatie.
Stand van het lopende seizoen (20-12-2026): na elke invoer en 's ochtends haalt `pipeline/stand_ophalen.py` de stand bij ESPN en
Wikipedia; zijn ze voor elke club gelijk (twee-bronnenregel), dan komt hij via de wachtrij (item `stand`) in de beheerlaag (`standen`)
en over `tables[s]`, zolang `standings_vb.txt` niet verder is. Dan is `src` `"ESPN, Wikipedia"`, `link` de ESPN-stand en
`bijgewerkt` de datum van de Wikipedia-stand (`JJJJ-MM-DD`). De plaats volgt uit de getallen (punten, verliespunten, doelsaldo, doelpunten voor).
`notitie`? = vrije tekst bij de eindstand (hoe de stand is opgemaakt, ontbrekende uitslagen, verschil met de bondsstand); de site
toont hem bij de stand. `link`? = url van de bron van de stand (bijv. de Delpher-link van het krantenartikel; uit `bron.url` of
`bron.delpher` in de brondata), alleen als die er is; een `notitie` kan ernaar verwijzen ("de Delpher-link bij deze stand").
`tussenstand`? = datum (`JJJJ-MM-DD`) waarop de getoonde stand gold, als het geen eindstand is (23-12-2026; uit de brondata van de
amateurtijd, `standen[s].tussenstand`). De site toont dan "Tussenstand van <datum>"; `stats.json` leidt er geen eindplaats of
kampioenschap uit af. `eindplaats`? = `{plaats, clubs?, bron}`: de eindplaats van VVV volgens een bron, los van de stand
(`standen[s].eindplaats`); gaat vóór de plaats uit de stand (`stats.json` → `seizoenen[s].plek`, erelijst en tijdlijn).
`berekend`? = `{duels, van}` (1-1-2027, nieuw veld, geen fmt-verhoging; uit `standen[s].berekend`): de stand is door ons berekend uit de
bekende uitslagen en is niet compleet: `duels` van de `van` competitieduels zijn bekend (bijv. `{"duels": 27, "van": 30}`). De site toont
dan "Berekende stand (27 van 30 duels)". Net als bij `tussenstand` leidt `stats.json` er geen eindplaats, kampioenschap of record uit af;
`eindplaats` gaat voor als die er is. Gaat niet samen met `tussenstand` (die blijft de datum van een gedrukte stand). De bouw stopt en
`scripts/check.py` geeft een FOUT als de stand niet sluit (`pipeline/berekende_stand.py`): `duels` ≤ `van`, som gespeeld = 2 × `duels`,
per rij gespeeld = w + g + v en punten = 2w + g, zeges = nederlagen, gelijke spelen even, doelpunten voor = tegen.
Amateurseizoenen (1906-07, 1909-10 en 1911-12 t/m 1953-54) hebben daarnaast `competitie` (bijv. `"2e klasse B"`) en `amateur: true`; VVV staat daar als `"VVV"`. Voor 1911-13, 1914-15 en 1922-23 t/m 1943-44 bestaan wel standen maar (nog) geen duels.

## Programma `fixtures[]`
`{ "d": datum, "t": "18:45", "h": 1, "o": tegenstander, "n": wedstrijdnaam, "c": type, "note": tekst, "af": 1 }`

`t` = aanvangstijd in Nederlandse tijd, `HH:MM`; ontbreekt als die nog niet bekend is (de automatische invoer rekent dan met
20:00). Bron, in volgorde van voorrang: `pipeline/fx_override.txt` (met de hand, bijv. bij een verplaatst duel),
`pipeline/aftraptijden.json` (chat A, twee bronnen per tijd), `pipeline/aftrap.json` (opgehaald bij ESPN door
`scripts/aftrap_ophalen.py`, sleutel = speeldatum, niet met de hand te bewerken; vult alleen wat de eerste twee leeg laten, en
`build_data.py` meldt "let op" als ESPN een andere tijd geeft dan de data: een verplaatsing zet je dan in `fx_override.txt`).
`af: 1` = duel dat nog niet is ingevoerd en al meer dan 7 dagen voorbij is (verplaatst of afgelast; zet een regel in
`fx_override.txt`; `scripts/check.py` meldt het). Tot 7 dagen na de speeldatum blijft een nog niet ingevoerd duel gewoon in het
programma staan: de automatische invoer (`wedstrijd-invoeren.yml`) en "uitslag volgt" gebruiken dat.

**Moment van invoer** (besluit Dave 14-12-2026): een uur na afloop. Afloop = aanvang + 115 minuten, invoertijd = afloop + 60 minuten
(`pipeline/aftrap.py` is de enige plek met die regels). Een verlenging of strafschoppenserie hoeft er niet in: de invoer wacht tot ESPN het
duel als afgelopen meldt en probeert het anders bij de volgende poging opnieuw.

## Clubs
`clubs[naam] = [land, status, notitie?]` — status `b` betaald voetbal, `o` opgeheven/amateur, `?` onbekend.

## Beelden `site/beelden.json`
Alle foto's, posters, logo's en video's met hun koppelingen aan personen, wedstrijden,
seizoenen en clubs. Zie `docs/BEELDEN.md`. Sinds 11-12-2026 staat ook `bron_url` (link naar de bron van het beeld) in
de uitvoer. Alleen in de catalogus (niet gepubliceerd): status `wacht_op_rechten` (beschreven, wacht op
toestemming; zo'n record komt niet in `beelden.json`), `delpher_id` en `fragment_uit`.
Koppelingen: `koppelingen[] = {type, id, hoofd?, positie?}`. Bij `type: "persoon"` is `positie` de plek op een groepsfoto:
`"<rij>, <n>e van links"` (bij één rij alleen `"<n>e van links"`). `<rij>` komt uit een vaste lijst (`docs/BEELDEN.md`,
19-12-2026; `build_beelden.py` geeft een FOUT bij een andere rijnaam): een houding `staand`, `zittend`, `gehurkt`, `geknield`,
`liggend`; een plek `achter`, `midden`, `voor`, `<n>e rij van achteren`, `voorste rij`; of beide als `"<houding>, <plek>"`
(bijv. `"zittend, voorste rij, 3e van links"`). Er staat altijd `van links`, nooit `van rechts`. Vrije tekst mag alleen bij een
positie die niet op `e van links` eindigt, bijv. bij een wedstrijdfoto (`"links"`, `"rechts"`, `"midden"`, `"doelman, links"`,
`"op de schouders, met de beker"`); een frontend toont die tekst zoals hij is. Alle beelden van een persoon staan in `index.persoon[id]`. Wat daaruit af te leiden
is (bijv. "teamfoto per seizoen per speler") lees je uit `beelden.json`, niet uit het bijschrift; `stats.json` heeft er
geen afgeleide waarden voor. Draaien en uitsnijden (`draai`, `uitsnede`, alleen in de catalogus): zie `docs/BEELDEN.md`.

## Clublogo's `site/clublogos.json` (gebouwd door `build_beelden.py`, inhoud chat E)
`{club: {standaard?, periodes?: [{bestand, van?, tot?}], naamsvermelding?}}` voor VVV-Venlo én tegenstanders; clubnaam zoals in
`data.json`. `van`/`tot` zijn seizoenen `JJJJ-JJJJ`. **Regel:** bij een seizoen geldt het logo uit `periodes`
waarvan `van` ≤ seizoen ≤ `tot` (een ontbrekende grens is open), anders `standaard`. Bronnen: VVV-logo's uit de
beeldbank (rol clublogo), logo's van tegenstanders uit `pipeline/clublogos.json` (site-assets, niet in de
beeldbank). De frontend hoeft deze regel niet zelf toe te passen: `stats.json` → `logo_per_seizoen` geeft het
resultaat.

`naamsvermelding` (optioneel, nieuw 20-12-2026): `{pad: {bron, licentie, auteur}}` per logobestand uit een vrije
bron (nu Wikimedia Commons); `pad` is hetzelfde pad als in `standaard`/`periodes[].bestand` (bijv. `logos/agovv-apeldoorn.png`),
`bron` = url van de bestandspagina, `licentie` en `auteur` = tekst zoals op die pagina. Een logo zonder vermelding
ontbreekt hier. De site toont het veld niet (besluit Dave 20-12-2026); het legt alleen vast waar het logo vandaan komt.
Bronveld: in `pipeline/clublogos.json` → `clubs[club][]` staan `bron`, `licentie` en `auteur` naast `bestand`; zodra één
ervan er is, eist `build_beelden.py` alle drie.

## Media `site/media.json` (oud formaat, blijft bestaan voor de huidige pagina)
`{ "persons": {naam: [item]}, "matches": {datum: [item]}, "seasons": {seizoen: [item]}, "clubs": {naam: {"logo": pad}} }`
Elk item: `{ "src": pad, "thumb": pad, "caption": tekst, "date": datum }` (alles behalve `src` optioneel).
De `caption` bevat de fotobron en moet altijd zichtbaar getoond worden.
Foto-bestanden: `foto/<slug>.jpg` (groot) en `foto/<slug>_t.jpg` (thumbnail).

## Statistieken `site/stats.json` (fmt 2, gegenereerd door `pipeline/build_stats.py`)
Alles over **officiële duels** (C, B, P, E). Amateurtijd en betaald voetbal worden **apart**
geteld; alleen bij spelers is er daarnaast een gecombineerd totaal. Trainers, scheidsrechters,
records en jubilea gaan alleen over betaald voetbal. Een object met `zeker: false` betekent dat er rond die
datum een officieel duel zonder opstelling is; toon dan bijv. "volgens bekende opstellingen".

**`doelsaldo`** (nieuw 21-12-2026, wens Dave: overal sorteren): elk blok in `stats.json` met `voor` en `tegen` heeft ook
`doelsaldo` = `voor` − `tegen` (getal, zelfde telregels), o.a. `trainers[]` (ook `per_seizoen`, `per_type`, `periodes[]`),
`trainers_amateur[]`, `scheidsrechters[]`, `tegenstanders[club].betaald|amateur` (ook `.thuis`/`.uit`), `stadions[naam].betaald|amateur`,
`seizoenen[s].betaald|amateur` (ook `.competitie`), `seizoenen[s].delen[]`, `niveaus[].officieel|competitie`, `totalen.betaald|amateur`
en `doelpunten.per_kwartier`. De site rekent het niet zelf uit (`build_stats.met_doelsaldo`).

| Veld | Inhoud |
|---|---|
| `dekking` | aantallen officiële duels (ook per tijdperk) en hoeveel daarvan geen opstelling, trainer of scheidsrechter hebben; `zonder_stadion` = `{officieel_betaald, officieel_amateur, afgeleid_officieel}`; `logo` = `{tegenstanders_betaald, zonder_logo, zonder_logo_meeste_duels[{club, duels}], vvv_periodes}` |
| `spelers[persoon-id]` | `naam` + per tijdperk een blok: `betaald`, `amateur` (alleen als van toepassing) en `totaal` (beide gecombineerd; ontbreekt alleen bij `alleen_niet_officieel`). Elk blok: `wedstrijden`, `basis`, `invaller`, `goals`, `minuten` (som van de bekende speelminuten), `minuten_bekend` (aantal duels met bekende minuten; is dat kleiner dan `wedstrijden`, toon dan bijv. een `*`), `geel`, `rood`, `seizoenen`, `per_seizoen` (seizoen → `{wedstrijden, basis, invaller, goals, minuten, minuten_bekend, geel, rood}`; alleen in `betaald`/`amateur`), `per_tegenstander` (club → `{wedstrijden, W, G, V, goals}`, meeste duels eerst; alleen in `betaald`/`amateur`), `debuut`, `afscheid` (bij betaald/totaal niet voor de huidige selectie), `eerste_doelpunt`, `eerste_per_type`? (`{B?, E?, P?}`: eerste bekerduel, Europese duel en play-off/nacompetitieduel). `debuut`, `afscheid` en `eerste_per_type` zijn wedstrijdverwijzingen plus wat de speler deed: `rol` (`basis`/`invaller`), `erin`?/`eruit`? (wisselminuut als tekst, `"?"` = gewisseld maar minuut onbekend), `goals`? (in die wedstrijd), `leeftijd`? (`{jaren, dagen}`, alleen bij volledige geboortedatum). `eerste_doelpunt`: wedstrijdverwijzing + `minuut`?, `strafschop`? (`true`), `leeftijd`? |
| `spelers[persoon-id].carriere[]` | carrière per seizoen (besluit Dave 10-12-2026): elk seizoen waarin de speler in een opstelling staat, chronologisch, per tijdperk een regel: `{seizoen, tijdperk, officieel?, overig?}`. `officieel` = de cijfers uit `per_seizoen` (tellen mee); `overig` = `{wedstrijden, goals, soort[]}` voor oefen-, toernooi- en niet-meegetelde duels (bijv. `["LVB-wisselschild"]`), alleen tonen, telt nergens mee. Een seizoen kan alleen `overig` hebben |
| `spelers[persoon-id].eerste_wedstrijd` | alleen als de speler eerder in de opstelling van een oefen- of toernooiduel stond dan bij zijn officiële debuut (besluit Dave 10-12-2026): wedstrijdverwijzing + `rol`, `erin`?/`eruit`?, `goals`?, `leeftijd`?, `tijdperk`, `toernooi`?/`soort`?. Het **debuut** blijft het eerste officiële duel; alleen dat telt voor jubilea, records en debutanten per trainer |
| `oefen_tegenstanders[club]` | oefenduels per tegenstander (wens Dave 2-1-2027; nieuw veld), apart van `tegenstanders` (dat blijft officieel en ongewijzigd): alle clubs met minstens één oefenduel (`c` V), ook clubs met alleen oefenduels (`alleen_oefen: true`; die staan niet in `tegenstanders`). Per tijdperk een blok `betaald` en/of `amateur`: `{wedstrijden, W, G, V, voor, tegen, eerste, laatste, zonder_uitslag?}` (`eerste`/`laatste` = wedstrijdverwijzing zoals in `tegenstanders`; gestaakte duels zijn `c` X en tellen niet; `zonder_uitslag` = oefenduels zonder bekende uitslag, niet in W-G-V); `land` als bekend. Telt nergens mee |
| `spelers[persoon-id].seizoenen_amateur` | periode in de amateurtijd (besluit Dave 2-1-2027): de officiële amateurseizoenen (`amateur.seizoenen`) plus de seizoenen van de amateurtijd waarin de speler alleen in de opstelling (`lu`) van een oefenduel (`c` V) stond; gesorteerd. Ook bij spelers met alleen oefenduels (`alleen_niet_officieel`). Alleen voor de periode op de site (bijv. "Actief in", loopbaan, seizoensbereik); `amateur.seizoenen`, tellingen, ranglijsten, debuut en afscheid blijven officieel. Betaald voetbal niet. Nieuw veld, geen fmt-verhoging |
| `spelers[persoon-id].alleen_niet_officieel` | `true` bij een speler die alleen in oefen-, toernooi- of niet-meegetelde duels staat (15-12-2026). Zo'n speler heeft alleen `naam`, `eerste_wedstrijd` en `carriere` (met `overig`), **geen** `betaald`, `amateur` of `totaal` |
| `records` | alleen betaald voetbal, elk top 10 als `[{id, naam, leeftijd{jaren, dagen}, wedstrijd}]`: `jongste_debutanten`, `oudste_debutanten`, `oudste_spelers` (leeftijd bij het laatste officiële duel; `huidige_selectie: true` als hij nog speelt), `jongste_doelpuntenmakers` (bij het eerste doelpunt). `zonder_geboortedatum` = persoon-ID's van profspelers zonder volledige geboortedatum (tellen niet mee in deze lijsten) |
| `grens_betaald_voetbal` | datum vanaf wanneer een duel als betaald voetbal telt (als `tp` ontbreekt) |
| `trainers[]` | `naam`, `id` (persoon-id als bekend), `wedstrijden`, `W`, `G`, `V`, `W_ns`/`V_ns` (gelijke duels gewonnen/verloren na strafschoppen; zitten ook in `G`), `voor`, `tegen`, `winst_pct`, `per_type` (zelfde velden per wedstrijdtype), `seizoenen`, `eerste`, `laatste`; verder `per_seizoen` (seizoen → W-G-V-blok + `saldo`), `periodes[]` (`{van, tot, W-G-V-blok, interim?}`; aaneengesloten reeksen; `interim` = korter dan 10 duels en ingeklemd tussen twee periodes van dezelfde andere trainer), `meest_gebruikt` (top 10), `topscorers` (top 5), `debutanten` (aantal spelers met hun eerste duel in dat tijdperk onder deze trainer), `grootste_zege`, `zwaarste_nederlaag` |
| `trainers_amateur[]` | zelfde velden als `trainers[]`, maar alleen voor officiële duels uit de amateurtijd (`tp: "A"`). Telt nergens mee (geen records/ranglijsten); bedoeld om op de pagina van een trainer zijn amateurduels apart te tonen (bijv. Toon van Beek, Arend Koolen) |
| `scheidsrechters[]` | `naam`, `wedstrijden`, `W`, `G`, `V`, `W_ns`, `V_ns` (vanuit VVV), `voor`, `tegen`, `thuis`, `uit`, `eerste`, `laatste` |
| `tijdlijn[]` | clubgeschiedenis in **beide tijdperken**, gesorteerd: `{d, soort, tekst, tijdperk, w?, bronnen?, zeker?, notitie?, id?, ids?, stadion?}`. `d` = `JJJJ-MM-DD`, `JJJJ-MM`, `JJJJ`, een seizoen `JJJJ-JJJJ` of een vrije aanduiding (`"1908 of 1909"`). Volgorde: op datum; een maand of jaar zonder dag na de dagen ervan, een seizoen op begin juli (regels over het begin van een seizoen, zoals promotie/degradatie "Seizoen …: VVV speelt in de …"). Uitzondering: een kampioensregel met alleen een seizoen (`soort` `prijs`, "Kampioen van de … (JJJJ-JJJJ)") staat direct na het laatste competitieduel van VVV in dat seizoen, of direct vóór een eerdere gebeurtenis die het kampioenschap van die klasse viert (30-12-2026). `tijdperk` `A` (amateurtijd) of `B` (betaald voetbal). `bronnen` = leesbare bronvermeldingen (krant + datum, boek, website). `id` = persoon-ID (trainer), `ids` = persoon-ID's (soort `spelers`), `stadion` = stadion-ID. Soorten: `oprichting`, `naam` (clubnaam), `club` (overige clubgeschiedenis), `begin` (eerste profwedstrijd en eerste officiële profduel), `stadion` (eerste/laatste wedstrijd, naamswissel), `niveau`, `promotie`, `degradatie`, `prijs` (kampioenschap, beker, periodetitel, toernooi), `europa`, `record`, `trainer` (begin van elke trainersperiode), `jubileum` (lustra van de club), `spelers` (spelers die van de amateurtijd meegingen naar het betaald voetbal), `bestuur`, `overig`. Bronnen van de afleiding: uitslagen, `labels`, `clubnamen`, `oprichting` (tijdlijn en jubilea), de eindstanden van de amateurtijd (promotie/degradatie uit de klasse, kampioen bij plaats 1), `pipeline/stadions.json`, en losse gebeurtenissen uit `pipeline/tijdlijn.json` |
| `logo_per_seizoen` | seizoen → `{club: bestand}` (jeugd- en tweede elftallen zoals `Jong PSV` krijgen het logo van de moederclub): per seizoen het logo van VVV (`VVV-Venlo`, of de `ploeg` zoals `Sportclub Venlo '54` als die een eigen logo heeft) en van elke tegenstander uit dat seizoen (alle wedstrijden, ook oefenduels en amateurtijd), volgens de regel bij *Clublogo's*. Een club zonder logo ontbreekt. Logo bij een wedstrijd: `logo_per_seizoen[seizoen van de wedstrijd][club]` |
| `totalen` | kerncijfers voor overzichtspagina's: `betaald`, `amateur` (W-G-V-blok officiële duels), `amateurduels`, `oefenduels`, `seizoenen_betaald`, `seizoenen_per_niveau`, `huidig_niveau`, `spelers_betaald`, `trainers_betaald`, `eerste_bekende_wedstrijd`, `eerste_officiele_betaald`, `meeste_wedstrijden`, `topscorer`, `meeste_minuten`, `meeste_publiek`, `grootste_zege`, `trainer_meeste_wedstrijden` |
| `niveaus[]` | tabel "Duels per niveau" (betaald voetbal): `{niveau, seizoenen, van, tot, competitie (W-G-V-blok), officieel (W-G-V-blok), volgend_jubileum_competitie}`; niveau `Eredivisie`, `Eerste Divisie`, `Tweede Divisie` of `Overig` (1954-1956). Volgend jubileum: per 50 tot 500 duels, daarna per 100 |
| `seizoenen[seizoen]` | per seizoen (alle tijdperken): `delen[]` (alleen 1954-55: per deel `{deel, ploeg, tijdperk, W-G-V-blok, topscorers}`), `niveau` (betaald voetbal: uit `levels`; amateurseizoenen tot en met 1953-54 met een stand: de klasse uit `tables[s].competitie` zonder de bondsnaam en zonder "afdeling " vóór de klasse, bv. "2e klasse", "1e klasse", "2e klasse Zuid B"; de bond staat in `bond`), `label`, `betaald`/`amateur` (W-G-V-blok officiële duels, met `competitie` als W-G-V-blok van alleen de competitie), `oefenduels`, `thuispubliek` (`{gemiddeld, duels}`, competitie thuis, betaald voetbal), `trainers[]`, `nacompetitie` (true), `plek` (`{plaats, van, bron?}`: uit `tables[s].eindplaats` als die er is (dan met `bron`; `van` = `clubs`, kan ontbreken), anders uit de VVV-regel van de stand; geen `plek` bij een `tussenstand` zonder `eindplaats`), `bond` (alleen amateurseizoenen tot en met 1953-54 met een stand: `LVB`, `NBVB`, `NVB` tot en met 1928-29 of `KNVB` vanaf 1929-30 (de NVB kreeg op 8-12-1929 het predicaat Koninklijk; het lopende seizoen 1929-30 staat onder de nieuwe naam, besluit Dave 20-12-2026); afgeleid uit `tables[s].competitie`; zonder stand geen `bond`; 1954-55 heeft de bond per deel in `seizoen_delen`), `selectie[]` (`{id, naam, nr?, pos?, via?, wedstrijden, basis, goals, minuten, minuten_bekend, niet_op_lijst?, vertrokken?, zonder_duel?, alleen_oefen?, oefenduels?, bronnen?, notitie?}`: de officiële lijst aangevuld met wie speelde (amateurtijd, 1-1-2027: ook wie alleen in oefenduels in de opstelling `lu` stond, niet alleen `genoemd`: `alleen_oefen: true`, nullen bij de officiële tellingen en `oefenduels` = aantal oefenduels; telt nergens mee, achteraan na wie officieel speelde en na `selectie_extra`; betaald voetbal niet), en met `pipeline/selectie_extra.json` (seizoen → `[{id, bron, notitie?, deel?}]`, 22-12-2026): een speler die volgens een bron bij de selectie hoort zonder bekend duel heeft `zonder_duel: true`, nullen bij de tellingen en `bronnen[]`; staat hij er al, dan komt alleen de bron in `bronnen[]`; `deel` (29-12-2026, alleen bij `zonder_duel`) = de sleutel van het deel uit `data.json` → `seizoen_delen[s][].deel` (bijv. `KNVB-najaar`) waarin hij bij de selectie hoorde; dat deel moet in dat seizoen bestaan. Meerdere regels voor dezelfde speler worden één selectieregel (bronnen samen); hun `deel` moet dan gelijk zijn of maar bij één regel staan (anders stopt de bouw); `selectie_officieel: true` als er een officiële lijst is), `topscorers[]` (top 5), `notitie`? = `{nl, de, en, bronnen[{naam, link?}]}`: korte regel met bron bij het seizoen voor de seizoenspagina (uit `pipeline/seizoen_notities.json`, alle drie de talen verplicht; 1-1-2027, bijv. 1907-08 en 1908-09 "geen competitie") |
| `ranglijsten` | sleutel `alle` (alle officiële profduels) en per niveau (`Eredivisie`, `Eerste Divisie`, `Tweede Divisie`), elk: `duels`, `seizoenen`, `topscorers`, `meeste_wedstrijden`, `meeste_minuten`, `vaakst_ingevallen` (top 25: `{id, naam, <waarde>, wedstrijden|goals}`), `grootste_zeges`, `zwaarste_nederlagen`, `meeste_doelpunten_duel`, `meeste_publiek_thuis` (top 10 wedstrijdverwijzingen, publiek met `a`), `meeste_goals_seizoen` (top 10 `{id, naam, seizoen, goals}`), `reeksen` (`zonder_nederlaag`, `overwinningen`, `zonder_overwinning`, `nederlagen`: `{wedstrijden, van, tot}`; lopen door over seizoenen heen), `jongste_debutanten`, `oudste_spelers` (top 10, binnen dat niveau), `trainers` (minstens 20 duels: `{naam, id?, van, tot, wedstrijden, W, G, V, winst_pct}`) |
| `overlijdensleeftijd` | persoons-ID → `{jaren, dagen}` voor spelers en clubmensen met volledige geboorte- en overlijdensdatum |
| `minuten_per_wedstrijd` | wedstrijd-ID → lijst speelminuten in de volgorde van `lu` (`null` = onbekend). Rekenregel (`speelminuten` in `build_stats.py`): speelduur = `duur` (standaard 90) + `verlenging`; basis vanaf 0, invaller vanaf zijn minuut, eruit bij `U<minuut>`; eruit gestuurd (rood of tweede gele) zonder wissel: tot de minuut van die kaart in `cd` (`k` `r`/`yr`, `v` 1; 90+2 = 92); onbekend bij een ontbrekende minuut, ook als de kaartminuut ontbreekt. Gestaakte duels (`gestaakt`) staan er niet in (geen minuten; 22-12-2026) |
| `amateur_en_betaald[]` | spelers die in beide tijdperken voor VVV speelden: `{id, naam, amateur{wedstrijden, goals, van, tot?}, betaald{wedstrijden, goals, van, tot?}, totaal{wedstrijden, goals}}`, meeste duels eerst. In `spelers[id]` staat daarbij `beide_tijdperken: true`. Het aantal groeit naarmate er opstellingen uit de amateurtijd bijkomen |
| `doelpunten` | officiële duels betaald voetbal: `met_minuut`, `snelste` (15 snelste VVV-goals), `blessuretijd` (VVV-goals in 90+), `late_beslissers` (laatste goal van de wedstrijd, vanaf de 85e minuut, door VVV: `soort` `winnende goal` of `gelijkmaker`), `per_kwartier` (`{blok: {voor, tegen}}`, alleen duels met compleet scoreverloop), `invallers` (top 25 scorende invallers: `id`, `naam`, `goals`, `invalbeurten`), `rust` (`bij_rust.voor/gelijk/achter` → W/G/V, `achter_bij_rust_gewonnen[]`, `voor_bij_rust_verloren[]` met `rust`). Een goal-item: `{minuut, wedstrijd, id?, naam}` |
| `stadions` | per stadion-ID: `naam`, `plaats`, `geopend`?, `gesloten`? (tijdlijnmoment alleen bij een VVV-stadion of als VVV op die datum speelde), `namen`? (`[{naam, van, tot?}]`, sponsornamen), `bronnen`, `notitie`?, `thuisstadion_vvv`? (`[{van, tot?}]`: periodes waarin VVV hier thuis speelde), `clubs`? (tegenstanders met dit thuisstadion), `uit_wedstrijddata`? (alleen bekend uit het veld `stadion` van een wedstrijd, nog niet in het register), en de resultaten van VVV in dit stadion: `betaald`/`amateur` (`wedstrijden`, `W`, `G`, `V`, `W_ns`, `V_ns`, `voor`, `tegen`, `thuis`, `uit`, `eerste`, `laatste`, `meeste_publiek`?) en `oefenduels` (aantal) |
| `stadion_per_wedstrijd` | wedstrijd-ID → `{st, naam?, afgeleid?, neutraal?}`. `st` = stadion-ID in `stadions`; `naam` alleen als het stadion op die datum anders heette (bijv. `"Covebo Stadion – De Koel"` in 2021); `afgeleid: true` = niet per wedstrijd bevestigd maar afgeleid uit het thuisstadion van de thuisclub in die periode (toon bijv. "vermoedelijk"); `neutraal: true` = op neutraal terrein. Ontbreekt een wedstrijd, dan is het stadion onbekend |
| `erelijst[]` | prijzenkast, beide tijdperken: `{seizoen, prijs, soort, tijdperk, wedstrijd?}`; soort `kampioen`, `bekerwinnaar`, `periodetitel` (uit `labels`), `toernooi` (uit het veld `prijs`, bijv. LVB-wisselschild 1938, Zilveren Bal 1954) of `kampioen` in de amateurtijd (eindstand met VVV op plaats 1). `tijdperk` `A` (amateurtijd, ook de Zilveren Bal 1954) of `B` (betaald voetbal) |
| `tegenstanders[clubnaam]` | per club een blok `betaald` en/of `amateur`: `wedstrijden`, `W`, `G`, `V`, `W_ns`, `V_ns`, `voor`, `tegen`, `thuis`/`uit` (zelfde velden), `per_type`, `eerste`, `laatste`, `grootste_zege`?, `grootste_nederlaag`?, `meeste_publiek`? (met `a`), `topscorers` (VVV-spelers, top 5 uit de opstellingen); plus `land` als bekend |
| `voorzitters[seizoen]` | (19-12-2026) voorzitters per seizoen (`JJJJ-JJJJ`), elk `{id, naam, rol}`. Bij een persoon met `rollen` tellen alleen de seizoenen van een rol met `f: "Z"` (`rol` = de functie, bijv. `"voorzitter raad van commissarissen"`); zonder `rollen` de hoofdfunctie `f: "Z"` met `s` (`rol: "voorzitter"`). Meer dan één naam kan (wissel halverwege, of club en raad van commissarissen); volgorde zoals in `data.json` → `staff`. Een seizoen zonder voorzitter ontbreekt. Een frontend leest de voorzitter van een seizoen hier, niet uit `staff[].f` |

Een wedstrijdverwijzing (`debuut`, `eerste`, enz.) is `{w: wedstrijd-ID, d: datum, naam, uitslag, c, strafschoppen?}`; `strafschoppen` staat er alleen bij een serie, in dezelfde volgorde als `uitslag` (thuis-uit).

Afgeleide waarden worden niet in de site berekend (besluit 10-12-2026). Alles wat de sites vroeger zelf telden staat nu in `stats.json` en `week.json` (o.a. `ranglijsten.*.reeksen`, `meeste_minuten` en `minuten_per_wedstrijd`); er is niets meer over te zetten.

### Stadions (bron `pipeline/stadions.json`, rekenregels `pipeline/stadions.py`)
Ruwe gegevens (chat A en B): het register `stadions` (vaste ID, naam, plaats, sponsornamen per periode, aliassen), `thuisstadions` (per club in welke periode welk stadion) en `wedstrijden` (afwijkende speelplaats per wedstrijd, met `bron`, eventueel `neutraal`). Voorrang per wedstrijd: `wedstrijden` in stadions.json > veld `stadion` in data.json > thuisstadion van de thuisclub op die datum (dan `afgeleid`). Een stadion-ID verandert nooit.

## Startscherm `site/week.json` (fmt 1, gemaakt door `pipeline/build_week.py`)
Wordt bij elke publicatie en elke ochtend en avond opnieuw gebouwd door `pages.yml` (hangt af van de datum). Alleen officiële duels uit het betaald voetbal; persoonlijke jubilea alleen voor de huidige selectie (`squad`) en de huidige trainer. Teksten zijn platte tekst zonder HTML; verwijzingen staan in aparte velden: `w` (wedstrijd-ID), `id` (persoon-ID), `club`, `seizoen`.

| Veld | Inhoud |
|---|---|
| `peildatum`, `week` | datum van de bouw; `{jaar, nr, van, tot, venster_tot}` (ISO-week, maandag–zondag; jubilea tot `venster_tot` = 8 weken verder) |
| `laatste_wedstrijd` | wedstrijdverwijzing (zie onder *Statistieken*) van het laatst gespeelde officiële duel |
| `volgende_wedstrijd` | eerstvolgend duel uit `fixtures` (`d`, `t`?, `h`, `o`, `n`, `c`, `note`?) met `dagen` (dagen tot de wedstrijd, vanaf de peildatum), `eerdere` = officiële duels betaald voetbal tegen die club (`wedstrijden`, `W`, `G`, `V`, `voor`, `tegen`) en `feiten[]` = weetjes over de tegenstander `{kop, tekst, w?, id?, ws?}` (stand, Nde duel, thuis/uit, vorige keer, laatste duels (`ws` = `[{w, uitslag, resultaat}]`), reeks, grootste zege/nederlaag, topscorer, huidige selectie, eerste keer, publiek) |
| `club` | `{oprichting, jaren_sinds_oprichting}` (op de peildatum) |
| `tellers` | officiële profduels: `officiele_duels`, `volgende_officiele_wedstrijd`, `niveau`, `competitieduels_niveau`, `volgend_competitieduel_niveau`, `thuisduels`, `doelpunten`, `volgend_rond_doelpunt` (per 100), `doelpunten_nog`, `overwinningen`, `volgende_ronde_overwinning` (per 50), `overwinningen_nog` |
| `jarigen[]` | iedereen die deze week (ma–zo) jarig is, ook oud-spelers en clubmensen: `{id, naam, d, jaren, rol (speler/trainer/voorzitter/bestuur), overleden?, huidige_selectie?, wedstrijden?}`. `overleden: true` bij wie `dd`, `dj` of `ovl` heeft (bij spelers ook `dd: ""`), en ook bij wie zonder bekende sterfdatum op de jarige dag 110 jaar of ouder zou zijn (besluit Dave 29-12-2026, `pipeline/overlijden.py`; in `data.json` komt geen verzonnen sterfdatum). Bij `overleden` toont de site geen leeftijd |
| `jarigen_nu[]` | dezelfde mensen en velden als `jarigen`, maar alleen gisteren, vandaag en morgen (op de peildatum, dus ook over een weekgrens heen), plus `dag`: `gisteren`/`vandaag`/`morgen`. Korte lijst voor het startscherm; het venster staat in `build_week.py` (`JARIGEN_TERUG`, `JARIGEN_VOORUIT`). Wordt elke ochtend en avond opnieuw gebouwd (`pages.yml`) |
| `jubilea[]` | `{d, soort, jaren, tekst, w?, id?}`, gesorteerd op datum. `soort`: `club` (bestaan van VVV), `wedstrijd` (bijzondere wedstrijd 10/20/25/…/65/75 jaar geleden), `verjaardag` (speler huidige selectie, per 5 jaar), `debuut` (speler huidige selectie), `trainer` (jaren in functie van de huidige trainer) |
| `mijlpalen[]` | `{afstand, soort, label, tekst, bij, id?, ander?, club?}`; `afstand` = 0 bij de eerstvolgende wedstrijd, 1 bij de wedstrijd daarna enz.; `bij` = die wedstrijd `{d, n, o, t?}`; `soort`: `duels`, `goals`, `ranglijst` (`ander` = speler die gepasseerd wordt), `club` (Nde duel, thuisduel, duel op dit niveau, goal/zege nummer N), `ontmoeting`, `trainer`; `label` = korte tag voor in een lijst |
| `deze_week[]` | officiële duels uit deze kalenderweek in eerdere jaren: wedstrijdverwijzing + `jaren`, `rond: true` bij een rond jubileum (max. 15, ronde jaren eerst) |
| `weetjes[]`, `weetjes_week` | alle weetjes `{kop, tekst, w?, id?, club?, seizoen?}`; `weetjes_week` = drie indexen in `weetjes`, vast per weeknummer |
| `achterstand[]` | duels uit `fixtures` met een datum vóór de peildatum die nog niet in `matches` staan (`{d, o, n}`): signaal voor de update (zie `UPDATE.md`), niet tonen |
| `uitslag_volgt[]` | duels uit `fixtures` waarvan de aftrap voorbij is maar die nog niet in `matches` staan (`{d, t?, h, o, n, c}`): tonen als "uitslag volgt". `volgende_wedstrijd` is het eerste duel dat nog niet is afgetrapt. Het startscherm wordt elke ochtend en avond opnieuw gebouwd |

## Gepland (velden bestaan nog niet; zie `docs/ONDERZOEK.md`)
Deze velden zijn afgesproken maar nog leeg. De site mag er rekening mee houden, maar
moet werken zolang ze ontbreken.

| Veld | Waar | Inhoud |
|---|---|---|
| `seizoensinfo` | top-level | `{seizoen: {shirtsponsor, kledingmerk, logo: beeld-ID, tenue: beeld-ID}}`. Sponsors worden voorlopig niet geregistreerd (besluit Dave 14-12-2026); het veld blijft gepland en leeg |
| `van`, `naar` | speler | lijst `[{seizoen, club, soort: "transfer"/"huur"/"jeugd"/"einde loopbaan"}]` |

## Beheerlaag `pipeline/beheer/beheer_data.json` (besluit Dave 10-12-2026)
Alles wat Dave in `beheer/beheer.html` voor profwedstrijden, selecties en personen invoert, gaat via de
wachtrij (`pipeline/beheer/wijzigingen.json`, formaat in `beheer/LEESMIJ.md`). `pipeline/verwerk_wachtrij.py`
zet items met status `nieuw` automatisch over naar deze laag; `build_data.py` past de laag als **laatste**
toe (`pipeline/beheer_laag.py`), dus Daves invoer wint van alle andere bronnen. De workflow
`beheer-bouwen.yml` doet beide bij elke opslag uit het beheerscherm.
Status `voorstel` (24-12-2026): een automatisch voorgesteld item (nu oefenduels uit alleen Wikipedia, `pipeline/oefenduels_invoeren.py`)
dat `verwerk_wachtrij.py` laat liggen tot Dave het in het beheerscherm goedkeurt (status `nieuw`, met `besluit_dave: true`) of afwijst.

| Deel | Sleutel | Inhoud |
|---|---|---|
| `wedstrijden` | `"datum\|tegenstander"` (zoals in `data.json`, na het gelijktrekken van clubnamen) | `{velden, bronnen[{naam, url?}], wijzigingen[], op}`. `velden` zoals in de wachtrij: `a`, `rf`, `tr`, `t`, `ht`, `stadion`, `rd`, `note`, `gf`, `ga`, `ev`, `cd`, `lu` (met persoons-ID's), `bronnen_weg`. `null` = veld leegmaken. Een latere wijziging van hetzelfde veld overschrijft de eerdere; `ev`, `cd` en `lu` worden als complete lijst vervangen |
| `nieuwe_wedstrijden` | `"datum\|tegenstander"` | idem, `velden` bevat ook `d`, `c`, `h`, `o`, `gf`, `ga` |
| `amateur` | `"datum\|tegenstander"` (zoals in `pipeline/amateur/wedstrijden.json`) | `{velden, bronnen[{naam, url?}], nieuw?, wijzigingen[], op}` (16-12-2026). Wachtrij-items `amateur_wedstrijd` (wijzigen, doel = sleutel) en `nieuwe_amateur_wedstrijd` (doel = sleutel, `velden` met minstens `d`, `o`, `h`, `seizoen`, `status` en een bron). `velden` zijn de velden van de **brondata** van de amateurtijd (zie *Status in de brondata van de amateurtijd*): `seizoen`, `c`, `h`, `plaats`, `gf`, `ga`, `ht`, `rf`, `rd`, `competitie`, `note`, `spelers`, `spelers_notitie`, `genoemd`, `ev`, `een_bron`, `status`, `soort`, `toernooi`, `prijs`, `duur`, `verlenging`, `stadion`, `invallers`, `uitgevallen`, `bronnen`, `datum_notitie`, `mp`, `c_notitie`; een waarde `null` haalt het veld weg; `d` en `o` wijzig je niet (sleutel). `build_data.py` legt de laag over het bronbestand (`beheer_laag.amateur_overlay`) vóór het amateurblok, dus alle regels van de amateurtijd (status, `een_bron`, wisselcodes, spelers-ID's) blijven gelden; het bronbestand zelf verandert niet. Een nieuw duel krijgt `tp: "A"` en moet vóór 1955 liggen |
| `personen` | persoons-ID | `velden`: `n`, `fn`, `b`, `gp`, `dd`, `dp`, `pos`, `l` |
| `nieuwe_personen` | persoons-ID | `velden` plus `rol` (`speler` → `players`; `trainer`/`voorzitter`/`bestuur`/`overig` → `staff`); de ID komt ook in `personen_ids.tsv` |
| `standen` | seizoen | `{velden: {rows, bijgewerkt?}, bronnen[{naam, url}], gezag, wijzigingen[], op}` (20-12-2026). Wachtrij-item `stand` (doel = seizoen, van `stand_ophalen.py`, ESPN + Wikipedia gelijk): `rows` = `[plaats, club, gespeeld, W, G, V, voor, tegen, punten]` met de clubnamen van `data.json`; een nieuw item vervangt de vorige stand. `beheer_laag.standen()` legt hem over `tables[seizoen]` als hij minstens zo ver is als de brondata. |
| `selecties` | seizoen | `acties[]` in volgorde: `toevoegen {id, nr?, pos?}` (krijgt `via: "beheer"`), `wijzigen {id, nr?, pos?, vertrokken: false?}`, `vertrokken {id, per?}` (zet `vertrokken` = datum of `true` in de selectieregel), `weghalen {id}`. Geldt ook voor `squad` als het het huidige seizoen is |

Gevolgen in `data.json`: een veld uit de laag krijgt `src[veld] = "beheer"`; de bronnen komen in `bronnenlijst`
met `beheer: true`; een nieuwe wedstrijd krijgt `src.beheer = "nieuw"`. Zonder bron verwerkt het script het
item toch, met de bron `beheerder (geen bron opgegeven)`; `check.py` waarschuwt daarvoor. Een latere echte bron voor hetzelfde duel haalt die vaste tekst weg. Bij `amateur` mag een bron `velden` hebben (zie `beheer/LEESMIJ.md`); `build_data.py` zet de bron met `link` en `velden` in `bronnenlijst`.

**Controle en afwijzing** (status `afgewezen` + reden in de wachtrij): onbekende wedstrijd of persoon, onbekende
velden, doelpunten die niet optellen tot de uitslag, een onbekende VVV-speler in de opstelling of dubbel,
een ongeldige wisselcode, een ongeldige datum of wedstrijdtype, een nieuwe wedstrijd of persoon die al bestaat, een amateurduel dat niet in de brondata staat of geen bron heeft.
Een doelpunt zonder speler of minuut mag (onbekend).

`pipeline/beheer/overschreven.json` (gegenereerd): waar Daves **eigen** invoer afwijkt van wat de andere bronnen gaven
(`afwijkingen`: `{soort, sleutel, veld, was, nu}`). Datachats overschrijven dit niet; twijfel → melden in STATUS.md.
Daarnaast (16-12-2026): `bron_keuzes` = waar twee of meer bronnen een andere waarde gaven dan een item uit bronnen en de site die volgt
(`{sleutel, veld, was, nu, bronnen}`), en `onbeslist` = één bron tegen één (`check.py` waarschuwt).

**Gezag en twee-bronnenregel (16-12-2026, besluit Dave; `pipeline/gezag.py`).** Elk wachtrij-item heeft een gezag: `dave` (invoer via het
beheerscherm, `door` = naam van de beheerder, of `besluit_dave: true`) wint van alle bronnen; `bron` (`door` begint met `automatisch` of
`chat`, of `gezag: "bron"`) is gewone brondata. Bij een duel in de laag (`wedstrijden`, `nieuwe_wedstrijden`) staat per veld het gezag in
`gezag` (`{veld: "dave"|"bron"}`) en de samengevoegde `waarnemingen` (`{a: [{bron, w}], ev: [{bron, w: [minuten]}], cd: [{bron, w: [kaartsleutels]}]}`; kaartsleutel = `"VVV(1/0)|geel/rood|minuut|persoons-ID of achternaam"`, besluit Dave 19-12-2026); een regel met `deel: true` (alleen bij `cd`, 20-12-2026) is een bron die alleen de genoemde kaarten bevestigt, bijv. een krantenverslag dat één kaart noemt, geen volledige kaartlijst: een volledige lijst die alleen kaarten mist die elk door twee bronnen bevestigd zijn, telt dan niet meer als tegenspraak, en `een_bron_velden: ["kaarten"]` vervalt als elke kaart twee bronnen heeft. De waarnemingen van alle records van één duel (`nieuwe_wedstrijden` en `wedstrijden`) worden samen gebruikt (20-12-2026). Items van de controleronde (`pipeline/controle_va.py`) hebben een extra veld `controle` (vingerafdruk tegen dubbele items). Een bron in een wachtrij-item mag `velden` (gewone woorden, bijv. `["kaarten"]`: alleen dat bevestigt hij in `bronnenlijst`) en `notitie` hebben; beide worden bij elke
run van `verwerk_wachtrij.py` opnieuw uit de items afgeleid. Voor `a` en `ev` van invoer uit bronnen geldt: bevestigen twee of meer bronnen
dezelfde andere waarde, dan staat die; staat het item er met twee bronnen, dan blijft het staan (ook boven bestaande brondata); één tegen één
is `onbeslist`. Een item uit bronnen overschrijft nooit een veld met gezag `dave` (veld `overgeslagen` in het item).
