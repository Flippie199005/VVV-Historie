# Voorleggen aan Dave: makers, strafschoppen en oefenduels (antwoord 24-12-2026)

Rol A, 24-12-2026. Bij het antwoord op [`../prompts/bronnen_doelpunten_en_oefenduels.md`](../prompts/bronnen_doelpunten_en_oefenduels.md).
**Stand 24-12-2026, na het besluit van Dave ("Ja alles advies overnemen mag"):** alles met advies "overnemen" en de drie al besloten duels zijn ingevoerd. Ze zijn gemarkeerd met **(verwerkt)**; de bron en "besluit Dave 24-12-2026" staan in `pipeline/match_fix.json`, `pipeline/wedstrijd_bronnen.json` en `pipeline/stadions.json`. Alles met "nader zoeken" of "laten staan" is ongewijzigd.

- **Verwerkt (25):**
  - al besloten: D005, D007, D113;
  - A: D010, D030, D133, D243;
  - B: D003, D039, D042, D052, D064, D067, D079, D099, D105, D111, D131, D136, D174, D213, D227;
  - C: O05 (uitslag 1-0), O02 (neutraal terrein Bracht), O29 (neutraal terrein Kronenberg).
  - Bij D113 zijn ook de DOVO-makers aangepast: Ritik en Selfhout, en de 3-5 van Spelbos zonder strafschop. Het Limburgsch Dagblad en de persbureau-kranten geven dit samen, dus twee herkomsten. Dat de 3-5 geen strafschop was, volgt uit het ontbreken van de aanduiding in die lijstjes.
- **Eerst zoeken (open, 19; D310 verwerkt 25-12-2026):** D122, D150, D241, D261, D270, D290, D441, D459, D491, D495, D501, D509, D529, D654 en O10, O13, O20, O30, O36. De precieze vraag per duel staat bovenaan [`../prompts/bronnen_doelpunten_en_oefenduels.md`](../prompts/bronnen_doelpunten_en_oefenduels.md).
- **Laten staan (ongewijzigd):** D158, D297, D317, D324, D388, D399, D411, D427, D444, D445, D462, D528, D538, D599 en O16.
- Correctie op de eerste versie: bij O05 gaf Wikipedia geen 4-0 maar VV Reuver – FC VVV 0-1. Ook Wikipedia steunt dus 1-0.

**Hoe tel ik bronnen?**
- Kranten met een vrijwel gelijk lijstje tellen samen als één herkomst (PB, vermoedelijk het persbureau): Volkskrant, Trouw, NRC, Leeuwarder Courant, Nieuwsblad van het Noorden (NvhN), Parool, Telegraaf en Algemeen Dagblad (AD).
- Een eigen herkomst hebben: Limburgsch Dagblad (LD), Het Vrije Volk (HVV), voetbalarchieven.nl (VA), voetbal.com (VB, al in de repo) en RSSSF.
- Het clubarchief (CA) telt niet als tweede bron.
- Mijn advies volgt de regel uit AFSPRAKEN: overnemen als minstens twee onafhankelijke herkomsten de andere waarde geven en geen even sterke bron ons steunt.
- Aanname: een bron die de makers bevestigt, noemt ook de strafschop of het eigen doelpunt uit de lijst van het antwoord. Per bron is dat niet na te gaan, want het antwoord geeft één lijst per duel.
- Een (H) achter een naam betekent een speler van de tegenstander.

## Al besloten volgens de overdracht, ter bevestiging (nog niet gewijzigd)

| ID | Datum | Duel | Wij | Bronnen | Besluit volgens overdracht | Statistiek bij overnemen |
|---|---|---|---|---|---|---|
| D005 (verwerkt) | 12-5-1984 | FC VVV – Heracles 3-1 | 17' Reynierse (str.), 41' Verbeek, 44' Nijssen, 71' Van Oosterom (H) | LD (pagina): 2' Reinierse (str.), 74' Heine (H). LC en NvhN: 17-41-44-71 met Van Oostrom. VK: 17, 31, 38, 71 | volgens LD: 1-0 in de 2e minuut, de 3-1 van Heine | geen VVV-maker; minuut 1-0 (17 → 2); maker van de 3-1 bij de tegenstander. Naar de regel zou het blijven staan (LD één herkomst tegen PB) |
| D007 (verwerkt) | 26-8-1984 | FC Wageningen – FC VVV 0-1 | 72' Lenssen | LD en NvhN: 46' (52 seconden na rust); VK en Trouw: 72' | volgens LD: 46 | eerste-doelpuntminuut, minuten per kwartier |
| D113 (verwerkt) | 1-10-1988 | DOVO – FC VVV 3-5 | 2', 20', 29' Boere, 44' en 77' Luhukay; DOVO: Ristic, Van Slishout, Spelbos (str.) | LD: Slagboom voor de 0-2 (20'); alle kranten: Ritik en Selfhout voor DOVO, de 3-5 van Spelbos geen strafschop. PB: Boere voor de 0-2 | Slagboom als maker van de 0-2 | Boere −1 (**zijn hattrick vervalt**), Slagboom +1 doelpunt |

## A. Andere maker, eigen doelpunt of volgorde (25)

| ID | Datum | Duel | Wij | Bron(nen) en wat ze zeggen | Advies | Statistiek bij overnemen |
|---|---|---|---|---|---|---|
| D005 (verwerkt) | 12-5-1984 | FC VVV – Heracles 3-1 | 3-1 Van Oosterom (H) 71' | zie hierboven (eerder bevestigd door VA: VVV-makers gelijk) | al besloten (LD) | geen VVV |
| D010 (verwerkt) | 23-9-1984 | De Graafschap – FC VVV 2-3 | McNulty (H) 28', Wildenbeest (H) 59'; rust 1-3 | LD + PB (VK, LC, NvhN, Trouw): Leeuwerik 75', Booy 78'; rust 0-3 | overnemen: twee herkomsten, alle kranten eens (het clubarchief nam vermoedelijk de makers van Cambuur – De Graafschap over) | geen VVV-maker; ruststand 1-3 → 0-3 |
| D030 (verwerkt) | 17-4-1985 | FC VVV – Telstar 1-1 | 0-1 Haverkort (H) 20' | LD (pagina) + PB: Reuvekamp | overnemen: twee herkomsten, het verslag beschrijft het doelpunt | geen VVV |
| D113 (verwerkt) | 1-10-1988 | DOVO – FC VVV 3-5 | zie hierboven | zie hierboven | al besloten (Slagboom) | Boere −1 (hattrick weg), Slagboom +1 |
| D133 (verwerkt) | 6-5-1989 | VVV – Veendam 2-1 | 1-0 eigen doelpunt Söllner 12' | LD + NvhN + AD: Luhukay (schot via de knie van Söllner). VB noemde Söllner (eerder als eigen doelpunt geteld). De 2-1 van Veendam: LD, NvhN en AD geven Van Buuren (zoals wij), VK en HVV een eigen doelpunt van Reynierse | overnemen: Luhukay; twee herkomsten, VB spreekt het niet tegen | Luhukay +1; eigen doelpunten van tegenstanders −1 |
| D150 | 20-1-1990 | FC Dordrecht – VVV 1-2 | 0-1 Polman 2' | PB (VK, AD, LC, NRC) + VA: Peters. LD: Polman | nader zoeken: twee tegen twee (LD en CA tegen PB en VA) | Polman −1, Peters +1 (welke Peters: nagaan) |
| D158 | 21-4-1990 | VVV – SC Heerenveen 4-4 | 1-1 Lubbe van Dijk (H) 33' | alleen AD (PB): Verbeek. LD: Dijk | laten staan: één herkomst | geen VVV |
| D241 | 26-3-1993 | VVV – ADO Den Haag 6-1 | 3-0 Braem 38' | Telegraaf (PB) + VA: Derix. LD: Braem | nader zoeken: twee tegen twee (LD en CA) | Braem −1, Harold Derix +1 |
| D243 (verwerkt) | 12-4-1993 | VVV – AZ 4-1 | 3-1 Hasselbaink (H) 59' | LD + PB (AD, NvhN, LC) + VA: Linger 49' | overnemen: drie herkomsten | geen VVV |
| D290 | 11-3-1995 | VVV – AZ 0-4 | 0-1 eigen doelpunt Spee 16' | alleen PB (VK, AD, Parool): Kooyman 15' | laten staan, nader zoeken: één herkomst | geen VVV-maker; eigen doelpunt in het voordeel van de tegenstander |
| D297 | 6-5-1995 | VVV – Veendam 1-2 | 30' Alberts (H), 30' Van Boekel | alleen PB (VK, Parool): Van Boekel 29', Alberts 45' | laten staan: één herkomst | geen (ruststand blijft 1-1) |
| D310 (verwerkt 25-12-2026: Sibon, Transfermarkt en voetbalarchieven.nl) | 28-10-1995 | VVV – Heracles 3-2 | 1-1 "Klaas Vink" 8' voor VVV; 2-1 Sibon (str.) | VA: 1-1 Sibon, 2-1 Sibon (str.); eigen doelpunt zonder naam | nader zoeken, waarschijnlijk overnemen: Vink speelde voor Heracles, en onze opstelling geeft Sibon het doelpunt | "Klaas Vink" −1 (geen VVV-speler), Sibon +1 |
| D317 | 20-1-1996 | VVV – PEC Zwolle 1-1 | 1-0 Polman 41' | alleen VA: eigen doelpunt | laten staan: één herkomst | Polman −1 |
| D324 | 22-3-1996 | VVV – ADO Den Haag 2-0 | Evans 10' en 51' | alleen VA: 2-0 Te Braak | laten staan: één herkomst | Evans −1, Te Braak +1 |
| D388 | 4-4-1998 | Telstar – VVV 0-3 | Graef 54' en 60' | alleen VA: Pieren 2× (VB: Graef 2×, eerder bevestigd) | laten staan: VB steunt ons | Graef −2, Pieren +2 |
| D399 | 25-9-1998 | VVV – PEC Zwolle 1-1 | 0-1 Tuhuteru (H), 1-1 Pieren | alleen VA: eerst Pieren (VB: Pieren 66', eerder bevestigd) | laten staan: VB steunt ons | geen |
| D411 | 19-12-1998 | VVV – RBC 5-1 | 5-1 Amari 68' | alleen VA: eigen doelpunt (VB: Amari, eerder bevestigd) | laten staan: VB steunt ons | Amari −1 |
| D427 | 22-5-1999 | VVV – Go Ahead Eagles 2-3 | 2-2 Graef 74' | alleen VA: Maurice Hofman (VB: Graef, eerder bevestigd) | laten staan: VB steunt ons | Graef −1, Hofman +1 |
| D444 | 29-1-2000 | TOP Oss – VVV 2-4 | 1-4 Hofstede 71' | alleen VA: Leferink (VB: Hofstede, eerder bevestigd) | laten staan: VB steunt ons | Hofstede −1, Leferink +1 |
| D445 | 7-2-2000 | Telstar – VVV 5-0 | 4-0 en 5-0 Stricker (H, str.) | alleen VA: Boogers 2× (str.) | laten staan: één herkomst | geen VVV |
| D462 | 9-9-2000 | FC Dordrecht – VVV 1-4 | 1-2 Zegers 68' | alleen VA: Evans | laten staan: één herkomst | Zegers −1, Evans +1 |
| D528 | 4-10-2002 | FC Volendam – VVV 4-2 | 3-1 Geebelen 78' | alleen VA: Meeuwis (VB: Geebelen, eerder bevestigd) | laten staan: VB steunt ons | Geebelen −1, Meeuwis +1 |
| D529 | 25-10-2002 | Veendam – VVV 3-2 | 1-1 Geebelen 16' | alleen VA: Ben Mbemba (Mangaka) | laten staan, nader zoeken: één herkomst | Geebelen −1, Mbemba +1 |
| D538 | 14-2-2003 | VVV – FC Emmen 1-1 | 1-0 Van Galen 15', 1-1 Cairo (H) 90' | alleen VA: eerst Cairo (VB: Van Galen 15', eerder bevestigd) | laten staan: VB steunt ons | geen |
| D599 | 26-11-2004 | Fortuna Sittard – VVV 2-5 | 2-2 Meeuwis 54' | alleen VA: Arno Arts | laten staan: één herkomst | Meeuwis −1, Arts +1 |

Advies A, samengevat:
- **Overnemen (5):** D010, D030, D133, D243, en D310 na nog één bron (gevonden: Transfermarkt; verwerkt op besluit Dave 25-12-2026).
- **Nader zoeken (2):** D150, D241.
- **Al besloten (2):** D005, D113.
- **Laten staan (16):** de rest. Bij alle duels uit 1996-2004 rust het verschil alleen op voetbalarchieven.nl. Bij zes van de eerder bevestigde duels steunt voetbal.com onze makers (D388, D399, D411, D427, D444, D528) en ook D538; het zevende eerder bevestigde duel, D133, staat bij overnemen. Het lijkt erop dat voetbalarchieven.nl in die jaren soms afwijkt.

## B. Alleen een verschil in strafschop (25)

| ID | Datum | Duel | Wij | Bron(nen) en wat ze zeggen | Advies | Statistiek bij overnemen |
|---|---|---|---|---|---|---|
| D003 (verwerkt) | 28-4-1984 | Cambuur – FC VVV 3-3 | 2-2 Groote (H) 58', gewoon | LD + HVV + PB (VK, NRC): strafschop | overnemen: drie herkomsten | strafschoppen tegen +1 |
| D039 (verwerkt) | 8-9-1985 | Ajax – VVV 7-1 | 7-1 Van Basten (H) 89', gewoon | PB (VK, NvhN, LC, AD) + LD: strafschop | overnemen | strafschoppen tegen +1 |
| D042 (verwerkt) | 5-10-1985 | MVV – VVV 3-1 | 3-0 Van Staveren (H) 60', gewoon | LD + PB (LC, VK, AD): strafschop | overnemen | strafschoppen tegen +1 |
| D052 (verwerkt) | 12-4-1986 | VVV – PSV 0-3 | 0-2 Arnesen (H) 66', gewoon | PB (LC, VK, AD) + LD: strafschop | overnemen | strafschoppen tegen +1 |
| D064 (verwerkt) | 29-10-1986 | AZ – VVV 2-1 | 2-1 Tiktak (H) 86', gewoon | LD + AD (PB): strafschop | overnemen | strafschoppen tegen +1 |
| D067 (verwerkt) | 23-11-1986 | Excelsior – VVV 1-2 | 1-2 Schapendonk (H) 75', gewoon | HVV + PB (VK, LC) + LD: strafschop | overnemen | strafschoppen tegen +1 |
| D079 (verwerkt) | 31-5-1987 | VVV – Excelsior 6-2 | 4-0 Reynierse 26', gewoon | PB (VK, NvhN, NRC) + LD: strafschop | overnemen | Reynierse: strafschopdoelpunten +1 |
| D099 (verwerkt) | 5-3-1988 | PSV – VVV 5-0 | 5-0 Koeman (H) 72', gewoon | PB (VK, LC, AD) + LD: strafschop | overnemen | strafschoppen tegen +1 |
| D105 (verwerkt) | 10-4-1988 | FC Volendam – VVV 3-3 | 2-0 Böckling (H) 33', gewoon | LD + PB (VK, LC, AD): strafschop | overnemen | strafschoppen tegen +1 |
| D111 (verwerkt) | 4-9-1988 | Haarlem – VVV 2-0 | 2-0 Van Roon (H) 73', gewoon | PB (VK, LC, AD) + LD ("ook met strafschop") | overnemen | strafschoppen tegen +1 |
| D122 | 29-1-1989 | Roda JC – VVV 2-1 | 0-1 Reynierse 6', gewoon | alleen PB (VK, AD, LC, NvhN): strafschop | nader zoeken: één herkomst (LD zoeken) | Reynierse: strafschopdoelpunten +1 |
| D131 (verwerkt) | 15-4-1989 | VVV – FC Den Bosch 1-0 | 1-0 Reynierse 68', gewoon | PB (VK, LC, AD) + HVV: strafschop | overnemen | Reynierse: strafschopdoelpunten +1 |
| D136 (verwerkt) | 21-5-1989 | Sparta – VVV 1-1 | 1-1 Libregts (H) 55', gewoon | HVV + PB (VK, AD, Telegraaf) + LD: strafschop | overnemen | strafschoppen tegen +1 |
| D174 (verwerkt) | 8-12-1990 | VVV – FC Dordrecht 2-1 | 2-1 Fok (H) 46', gewoon | PB (VK, AD, NvhN, Telegraaf) + LD + VA: strafschop | overnemen | strafschoppen tegen +1 |
| D213 (verwerkt) | 26-4-1992 | Ajax – VVV 3-1 | 1-0 Pettersson (H) 6', gewoon | PB (VK, NvhN, LC, Trouw) + LD + VA: strafschop | overnemen | strafschoppen tegen +1 |
| D227 (verwerkt) | 14-11-1992 | VVV – Veendam 2-1 | 2-0 Graef 72', gewoon | PB (VK, AD, LC, Telegraaf) + VA: strafschop | overnemen | Graef: strafschopdoelpunten +1 |
| D261 | 5-2-1994 | VVV – FC Groningen 1-3 | 0-2 Roossien (H) 41', strafschop | PB (VK, AD, LC, Telegraaf): geen strafschop. VA: wel een strafschop | nader zoeken: de bronnen spreken elkaar tegen | strafschoppen tegen −1 |
| D270 | 17-9-1994 | VVV – FC Eindhoven 5-1 | 3-1 Corneille (H) 60', gewoon | alleen PB (NvhN, Telegraaf, Trouw, Parool): strafschop | nader zoeken: één herkomst | strafschoppen tegen +1 |
| D441 | 11-12-1999 | Veendam – VVV 1-5 | 1-5 Evans 87', gewoon | alleen VA: strafschop | nader zoeken: één herkomst | Evans: strafschopdoelpunten +1 |
| D459 | 19-8-2000 | VVV – FC Volendam 1-2 | 1-2 Graef 90', gewoon | alleen VA: strafschop | nader zoeken | Graef: strafschopdoelpunten +1 |
| D491 | 26-5-2001 | VVV – PEC Zwolle 0-3 | 0-1 Wijnands (H) 54', gewoon | alleen VA: strafschop | nader zoeken | strafschoppen tegen +1 |
| D495 | 8-9-2001 | FC Emmen – VVV 3-1 | 3-1 Oosting (H) 45', gewoon | alleen VA: strafschop | nader zoeken | strafschoppen tegen +1 |
| D501 | 20-10-2001 | Heracles – VVV 4-1 | 3-1 Stroeve (H) 58', strafschop | alleen VA: geen strafschop | nader zoeken | strafschoppen tegen −1 |
| D509 | 21-12-2001 | VVV – RBC 2-0 | Hofstede 75' en 87', gewoon | alleen VA: beide strafschoppen | nader zoeken | Hofstede: strafschopdoelpunten +2 |
| D654 | 31-3-2006 | Excelsior – VVV 3-1 | 2-1 Hertog (H) 47', gewoon | alleen VA: strafschop | nader zoeken | strafschoppen tegen +1 |

Advies B, samengevat:
- **Overnemen (15):** D003, D039, D042, D052, D064, D067, D079, D099, D105, D111, D131, D136, D174, D213, D227.
- **Nader zoeken (10):** de rest.
- Wijzigen kan via `match_fix.json` (`f: "pen"` bij het doelpunt). Er verandert dan geen totaal van een speler, wel het aantal strafschopdoelpunten.

## C. Oefenduels

| ID | Datum | Duel | Wij | Bron(nen) en wat ze zeggen | Advies |
|---|---|---|---|---|---|
| O01 | 27-2-1955 | VVV – Fortuna '54 2-4 | gelijk | LD, De Nieuwe Limburger en HVV: 2-4, op De Berckt in Baarlo | bevestigd; bronnen vastgelegd |
| O26 | 18-7-1984 | EVV – FC VVV 0-21 | gelijk | LD (19-7): 0-21 (Wikipedia geeft 16 juli) | bevestigd; bronnen vastgelegd |
| O34 | 23-7-1994 | Wilhelmina '08 – VVV 0-5 | gelijk | LD (22-7, aankondiging voor "morgen", en 25-7): 0-5 | bevestigd; bronnen vastgelegd |
| O02 (verwerkt) | 12-6-1960 | VVV – Borussia Mönchengladbach 5-6 | thuis | De Nieuwe Limburger, Dagblad voor Noord-Limburg en Parool: gespeeld in Bracht (Duitsland), bij de opening van een nieuw veld | overnemen als neutraal terrein: twee herkomsten (in `stadions.json`; daar komt een nieuw stadionrecord bij) |
| O05 (verwerkt) | 26-7-1972 | FC VVV – Reuver 4-0 | 4-0 | LD + PB (LC, Telegraaf): 1-0. Wikipedia: VV Reuver – FC VVV 0-1 | overnemen (1-0): drie herkomsten |
| O10 | 4-8-1974 | FC VVV – Leicester City 1-3 | 4-8 | alleen PB (AD, NRC, NvhN): zaterdag 3-8 (afgeleid uit de krant van maandag) | nader zoeken: één herkomst, en de datum is afgeleid |
| O13 | 29-7-1978 | MVV – FC VVV 1-1 | uit | alleen LD: in Sevenum | nader zoeken: één herkomst |
| O16 | 6-8-1979 | Witten 07 – FC VVV 0-2 | Witten 07, 6-8 | PB (VK, NvhN): VOS – VVV 0-2, vermoedelijk 8-8 | laten staan: mogelijk een ander duel |
| O20 | 8-9-1981 | FC VVV – RFC 2-3 | thuis | alleen LD: in Kessel | nader zoeken: één herkomst |
| O29 (verwerkt) | 7-8-1986 | SVV – VVV 0-1 | uit | HVV + LD + NRC (PB): op het terrein van Kronenberg | overnemen als neutraal terrein: twee herkomsten (`stadions.json`) |
| O30 | 7-8-1988 | Loenermark – VVV 2-8 | 2-8 | alleen PB (Trouw, Telegraaf, NvhN): 2-9, met de VVV-makers. Wikipedia: 2-7 (correctie 25-12-2026; eerder stond hier 2-8) | nader zoeken: één herkomst (LD zoeken) |
| O36 | 1-8-1995 | FC Dordrecht – VVV 4-0 | uit | AD (aankondiging): VVV – Dordrecht '90 in Wanssum, 19.00 uur; geen uitslag | nader zoeken: steunt de datum, niet uit/thuis |
| O31, O33 | 1991, 1992 | Go Ahead Eagles – VVV; VVV – Roda JC | – | AD 27-7-1991 en LD 27-7-1992 noemen het duel, zonder uitslag | blijven op de zoeklijst |

# Rest 26-12-2026 (antwoord op `restonderzoek.md`)

> **Afgehandeld 26-12-2026** (besluit Dave 26-12-2026 ("Alles overnemen")). Overgenomen:
> - makers: D150 (Marcel Peters), D317 (eigen doelpunt Sinkgraven), D444 (Leferink) en D529 (Ben Mbemba);
> - strafschoppen: D122, D270, D459, D491, D495, D509 (alleen de 87') en D654;
> - minuten: M02 Lammers 73', M08 Graef 99', D248 Graef 90' en M13 Parzyszek 66';
> - oefenduels: O30 2-9, O33 uit bij Roda JC in Kerkrade, en O31, O39 en O42 neutraal in Wanssum, Sittard en Zeeland (Noord-Brabant).
>
> De regels met "laten staan", "nader zoeken" of "na een tweede bron" blijven zoals ze zijn.

Antwoord: `bronnen_rest_ronde1.json` (deel 1 en 2, 44 duels) en `bronnen_rest_ronde2.json` (deel 3, 42 oefenduels). Elke bron is
apart vergeleken; `klopt` uit het antwoord is niet overgenomen. Herkomst: De Volkskrant, Trouw, NRC, Leeuwarder Courant, Nieuwsblad van het Noorden, Het
Parool, De Telegraaf en het Algemeen Dagblad tellen tot 1995 samen als één herkomst, het persbureau. Het AD telt apart als het aantoonbaar een eigen
verslag heeft (D270). Na 1995 is het AD een eigen herkomst. Het Limburgsch Dagblad (LD), Het Vrije Volk (HVV) en ESPN zijn eigen
herkomsten. statarea.com en het supportersblog zijn zwak en tellen alleen als steun. VA = voetbalarchieven.nl, TM = Transfermarkt.

## Verwerkt: doelpuntminuten (twee herkomsten buiten Transfermarkt en het clubarchief geven dezelfde minuut)

| ID | Duel | Was | Nu | Bronnen |
|---|---|---|---|---|
| D241 | VVV – ADO Den Haag 6-1 (26-3-1993) | Derix 80' | 79' | LD + persbureau (AD, Telegraaf) |
| M04 | Roda JC – VVV 3-1 n.v. (beker, 26-4-1988) | Smeets 108' | 100' | LD + HVV + Telegraaf (TM en voetbal.com: 99') |
| D113 | DOVO – VVV 3-5 (beker, 1-10-1988) | Boere 2', Slagboom 20', Selfhout 61', Spelbos 80' | 3', 21', 62', 81' | LD + persbureau (Leeuwarder Courant; die noemt Boere als maker van de 21') |
| M05 | FC Eindhoven – VVV 2-0 (15-10-1989) | Coumans 41' | 42' | LD + persbureau (Volkskrant) |
| D236 | VVV – FC Emmen 6-0 (5-2-1993) | Graef 26', Driessen 64' | 25', 63' | LD + persbureau (AD) |
| D243 | VVV – AZ 4-1 (12-4-1993) | Braem 78' | 77' | LD + persbureau (AD) |

Gevolg in `stats.json`: alleen de minuut van het eerste doelpunt van Jeroen Boere (2 → 3) en Gerrie Slagboom (20 → 21); beide eerste
doelpunten vielen bij DOVO. Andere tellingen veranderen niet.

## Voorleggen: makers, eigen doelpunten, strafschoppen en volgorde (niet gewijzigd)

| ID | Duel | Wij | Bronnen | Advies | Gevolg statistiek |
|---|---|---|---|---|---|
| D055 | FC Groningen – VVV 3-4 (27-4-1986) | Mason 32', Van den Berg 36', De Kock 51' | LD en persbureau (NvhN, Mason 33'): zelfde volgorde; TM anders | laten staan: twee herkomsten steunen ons | geen |
| D122 | Roda JC – VVV 2-1 (29-1-1989) | 0-1 Reynierse 6', gewoon | LD, HVV en persbureau: strafschop | overnemen: drie herkomsten | Reynierse strafschopdoelpunten +1 |
| D150 | FC Dordrecht – VVV 1-2 (20-1-1990) | 0-1 Polman 2' | LD: Polman (4'). HVV, persbureau en VA: Peters. Volgens beide verslagen schoot Marcel Peters en ging de bal via Polman erin | overnemen: Marcel Peters (staat in onze opstelling); drie herkomsten | Polman −1, Marcel Peters +1 |
| D241 | VVV – ADO Den Haag 6-1 (26-3-1993) | 3-0 Braem 38' | LD: Braem. Persbureau (AD, Telegraaf) en VA: Derix 37' | laten staan: blijft verdeeld | geen |
| D261 | VVV – FC Groningen 1-3 (5-2-1994) | 0-2 Roossien 41', strafschop | LD, Volkskrant-verslag en VA: strafschop. De persbureaulijstjes noemen hem niet | laten staan: bevestigd | geen |
| D270 | VVV – FC Eindhoven 5-1 (17-9-1994) | 3-1 Corneille 61', gewoon | Persbureau (Telegraaf e.a.) en een eigen AD-verslag: strafschop. LD (pagina gezien) noemt geen strafschop | overnemen: twee herkomsten | Corneille strafschopdoelpunten +1 |
| D290 | VVV – AZ 0-4 (11-3-1995) | 0-1 eigen doelpunt Spee 16' | alleen persbureau (Volkskrant, AD, Parool): Kooyman 15' | laten staan: één herkomst | geen |
| M09 | TOP Oss – VVV 1-5 (beker, 30-8-1995) | Van de Heuvel 69' | Parool (persbureau): Van de Heuvel 70' | maker bevestigd; minuut laten staan (één herkomst) | geen |
| D317 | VVV – PEC Zwolle 1-1 (20-1-1996) | 1-0 Polman 41' | AD: eigen doelpunt Sinkgraven 41'. TM: Sinkgraven. VA: eigen doelpunt | overnemen: eigen doelpunt Sinkgraven (drie herkomsten) | Polman −1 |
| D364 | Haarlem – VVV 3-2 (10-9-1997) | 1-2 Van den Brink 57', strafschop | AD: Van der Brink 57', strafschop | laten staan: AD steunt ons (TM: Van der Meer) | geen |
| D399 | VVV – PEC Zwolle 1-1 (25-9-1998) | 0-1 Tuhuteru 45', 1-1 Pieren 66' | AD en voetbal.com: zelfde volgorde. TM en VA: Pieren eerst | laten staan: twee herkomsten steunen ons | geen |
| D441 | SC Veendam – VVV 5-1 (11-12-1999) | 5-0 Kolder 69'; 5-1 Evans 87', gewoon | AD: Kolder 70'; Evans 83' zonder strafschop (AD geeft strafschoppen aan). TM: Rorije. VA: Evans strafschop | laten staan: maker en "geen strafschop" bevestigd door AD; de minuut van Evans blijft verdeeld (AD 83', TM 85', wij 87') | geen |
| D444 | TOP Oss – VVV 2-4 (29-1-2000) | 1-4 Hofstede 71' | AD, TM en VA: Leferink 71', geen eigen doelpunt. voetbal.com: Hofstede. Leferink staat in onze VVV-opstelling, dus geen eigen doelpunt | overnemen: Leferink (drie herkomsten) | Hofstede −1, Leferink +1 |
| D459 | VVV – FC Volendam 1-2 (19-8-2000) | 1-2 Graef 90', gewoon | AD en VA: strafschop | overnemen | Graef strafschopdoelpunten +1 |
| D491 | VVV – PEC Zwolle 0-3 (26-5-2001) | 0-1 Wijnands 54', gewoon | AD en VA: strafschop | overnemen | strafschoppen tegen +1 |
| D495 | FC Emmen – VVV 3-1 (8-9-2001) | 3-1 Oosting 45', gewoon | AD en VA: strafschop | overnemen | strafschoppen tegen +1 |
| D501 | Heracles Almelo – VVV 4-1 (20-10-2001) | 1-0 Stroeve 3'; 3-1 Stroeve 58', strafschop | Strafschop: AD en heraclesstatistieken.nl (VA: geen). 1-0: heraclesstatistieken.nl Stroeve, AD Kocks | laten staan: strafschop bevestigd door twee herkomsten; voor de 1-0 steunt de Heracles-site ons | geen |
| D509 | VVV – RBC Roosendaal 2-0 (21-12-2001) | Hofstede 75' en 87', geen strafschop | 87': AD en VA strafschop. 75' (AD 74'): AD geen strafschop, VA wel | 87' overnemen als strafschop; 75' laten staan | Hofstede strafschopdoelpunten +1 |
| D529 | SC Veendam – VVV 3-2 (25-10-2002) | 1-1 Geebelen 16' | AD: Mbemba 16'. VA: Mbemba (Mangaka). Ben Mbemba staat in onze opstelling; Transfermarkt noemt hem Ben Mbemba Mangaka, dezelfde persoon | overnemen | Geebelen −1, Mbemba +1 |
| D538 | VVV – FC Emmen 1-1 (14-2-2003) | Van Galen 15', Cairo 90' | voetbal.com en statarea (zwak, 14'): zelfde volgorde. TM en VA: Cairo eerst | laten staan | geen |
| D654 | Excelsior – VVV 3-1 (31-3-2006) | 2-1 Hertog 47', gewoon | PSV-bericht en VA: strafschop | overnemen | strafschoppen tegen +1 |
| M15 | FC Eindhoven – VVV 1-3 (22-8-2008) | Van Kouwen 45', Schaken 90', Calabro 90', Koç 90' | ESPN: 45+2', 90', 90+2', 90+2', in onze volgorde. statarea (zwak): Koç vóór Calabro. TM: Koç eerst | volgorde laten staan; minuten 45+2' en 90+2' alleen bij ESPN (TM ook 90+2' bij Calabro) | geen |
| M16 | VVV – Helmond Sport 3-2 (23-8-2013) | 1-1 eigen doelpunt Nieskens 47' | ESPN: eigen doelpunt Nieskens (TM: Jannenga) | laten staan: steunt ons | geen |
| M17 | VVV – TOP Oss 2-0 (19-8-2016) | 1-0 Seuntjens 17' | ESPN: Seuntjens (TM: Opoku) | laten staan: steunt ons | geen |
| D113 | DOVO – VVV 3-5 (1-10-1988) | 0-2 Slagboom (besluit 24-12-2026) | LD: Slagboom; persbureau (LC): Boere | laten staan | geen |
| D243 | VVV – AZ 4-1 (12-4-1993) | 3-1 Linger 59' (besluit 24-12-2026) | LD: 59'; AD (persbureau) en VA: 49' | laten staan | geen |

Op het verzoek om na te gaan of D055, D364, D399, D538, M15, M16 en M17 ons steunen: dat klopt bij alle zeven. Bij D538 en M15 is de
steun wel zwakker: statarea telt alleen als steun, en bij M15 bevestigt ESPN de volgorde maar niet onze minuten.

## Voorleggen: doelpuntminuten die niet zijn gewijzigd

| ID | Duel | Wij | Bronnen | Advies | Gevolg statistiek |
|---|---|---|---|---|---|
| D025 | SC Veendam – VVV 0-5 (16-3-1985) | Verbeek 2', 54', 79'; Verlijsdonk 76' | LD: 23', 53', 82'; 78'. Volkskrant: 2', 54', 88'; 80'. TM: 80', 88' | laten staan: herkomsten spreken elkaar tegen | geen |
| M01 | VCV Zeeland – VVV 1-4 (beker, 12-10-1986) | Verbeek 62', Reynierse 80', Verbeek 82' | NvhN: gelijk aan ons. AD: 59', 77', 84'. Wikipedia: 59', 78', 85'. De kranten noemen de tegenstander VC Vlissingen | laten staan: NvhN steunt ons. Tegenstandersnaam nagaan (los punt) | geen |
| M02 | FC Twente – VVV 1-2 (nacompetitie, 28-6-1987) | Lammers 75' | LD (pagina) 73', AD 73', TM 73'; NvhN 75' | 73' overnemen (LD + AD; de persbureaukranten zijn onderling verdeeld) | geen |
| M03 | EDO – VVV 1-4 (beker, 10-10-1987) | Luhukay 13' | LD 6', Wikipedia 6'; NvhN 13'. Wikipedia geeft bij dit duel meer afwijkende minuten | laten staan: tegenspraak | geen |
| M04 | Roda JC – VVV (beker, 26-4-1988) | Boerebach 54' | LD 55', HVV 56', Wikipedia 56' | laten staan: tegenspraak (of 56' met HVV + Wikipedia) | geen |
| M07 | FC Dordrecht – VVV 1-1 (nacompetitie, 25-5-1991) | Graef 68' | LD 68' (gelijk aan ons); Volkskrant, TM en Wikipedia 70' | laten staan: LD steunt ons | geen |
| M08 | Rheden – VVV 1-1 (beker, 5-1-1992) | Graef 95' | LD 100'; AD, TM en Wikipedia 99' | 99' overnemen (persbureau + Wikipedia); geen bron steunt 95' | geen |
| D248 | VVV – RBC Roosendaal 4-1 (16-5-1993) | But 74', Driessen 82', Graef 84' | LD: 76', onleesbaar, 90'. Volkskrant: 83', 84', 90'. TM: But 72' | Graef 90' overnemen (LD + Volkskrant); But en Driessen laten staan | geen |
| M13 | VVV – De Graafschap 0-4 (13-9-2013) | Parzyszek 60' | ESPN 66', Wikipedia 66', TM 66', voetbal.com 67' | 66' overnemen (ESPN + Wikipedia); Wikipedia kan wel Transfermarkt volgen | geen |
| M14 | RKSV Groene Ster – VVV (beker, 30-10-2019) | Wright 90' | ESPN 90+4' | laten staan: één herkomst | geen |

Niet gevonden: D338 (de AD-uitgave van 28-10-1996 ontbreekt in Delpher) en M11 (het AD geeft de makers in onze volgorde, zonder
minuten). Bij M06 (alleen het LD) en bij M10, D364 en D407 (alleen het AD) wijkt de minuut één af; dat is beoordeeld volgens de regel
doelpuntminuten. Bij D459, D491 en D509 wijkt het AD ook één minuut af, maar die bronnen blijven open vanwege de strafschop.

## Voorleggen: oefenduels

| ID | Duel (wij) | Bronnen | Advies | Gevolg statistiek |
|---|---|---|---|---|
| O10 | FC VVV – Leicester City 1-3 (4-8-1974) | AD, De Tijd, NvhN en NRC (5-8) en Wikipedia: uitslag bevestigd; geen krant noemt de dag. Wikipedia: 3-8 | datum laten staan, met de vermelding dat Wikipedia 3-8 geeft. De eerdere vermelding "zaterdag 3-8" bij de kranten was een afleiding en is weggehaald | geen (oefenduel) |
| O13 | MVV – FC VVV 1-1 (29-7-1978) | LD (twee berichten, één bron): gespeeld in Sevenum, neutraal. Wikipedia: VVV thuis | laten staan: één bron voor de plaats | geen |
| O20 | FC VVV – RFC 2-3 (8-9-1981) | LD: gespeeld in Kessel, neutraal. Wikipedia: VVV uit | laten staan: één bron voor de plaats | geen |
| O30 | Loenermark – VVV 2-8 (7-8-1988) | LD (pagina) en persbureau (Volkskrant, Telegraaf, Trouw, NvhN): 2-9. Wikipedia: 2-7 | overnemen: 2-9 (twee herkomsten) | geen (oefenduel) |
| O31 | Go Ahead Eagles – VVV 3-1 (24-7-1991) | LD: gespeeld in Wanssum, 1-3. Wikipedia: VVV thuis | neutraal in Wanssum (LD); geen bron steunt "Go Ahead thuis". Bij één bron: Dave beslist | geen |
| O33 | VVV – Roda JC 1-0 (26-7-1992) | LD: Roda JC – VVV 0-1 in Kerkrade (Limburg Cup). Wikipedia: Roda JC – VVV | overnemen: uit bij Roda JC in Kerkrade (twee bronnen) | geen |
| O36 | FC Dordrecht – VVV 4-0 (1-8-1995) | Volkskrant en AD: aangekondigd als VVV – Dordrecht '90 in Wanssum; uitslag niet gevonden | laten staan, met vermelding | geen |
| O38 | VVV – NEC 0-1 (25-1-1997) | AD: VVV – NEC 0-1 (Sumiala). Wikipedia: NEC thuis | laten staan; uitslag bevestigd | geen |
| O39 | VVV – Patro Eisden 2-2 (26-7-1997) | AD: gespeeld in Sittard, Patro won na strafschoppen. Wikipedia: Patro thuis | neutraal in Sittard (AD); geen bron steunt "VVV thuis". Bij één bron: Dave beslist | geen |
| O41 | VVV – Qatar 1-0 (19-7-1999) | AD (pagina): VVV – Qatar 1-0 (Graef) | laten staan; bevestigd | geen |
| O42 | NEC – VVV 3-0 (4-8-2000) | AD: gespeeld in Zeeland (Noord-Brabant), als VVV – NEC 0-3. Wikipedia: VVV – NEC | neutraal in Zeeland (AD; Wikipedia ook niet NEC thuis) | geen |
| O43 | VVV – Alemannia Aachen 1-2 (14-1-2003) | archief van Alemannia Aachen: VVV thuis | laten staan; bevestigd | geen |
| O46 | VVV – Go Ahead Eagles 3-1 (7-7-2010) | supportersblog (zwak): Terwolde. Wikipedia: Go Ahead thuis | laten staan; zwak | geen |
| O47, O48 | VVV – Fortuna Düsseldorf (7-10-2011); RK DEV – VVV (20-7-2012) | niet gevonden; één zoekpoging op het web leverde niets op (een zoekresultaat is geen bron) | laten staan, met vermelding | geen |

**Niet gevonden (29):** O03, O04, O06, O07, O08, O09, O11, O12, O14, O15, O17, O18, O19, O21, O22, O23, O24, O25, O27, O28, O32,
O35, O37, O40, O44, O45, O47, O48 en O49. Hiervoor is twee keer in Delpher gezocht (24-12 en 26-12-2026); O44 tot en met O49 ook op het
web. Advies: laten staan, met de vermelding dat er één bron is. Opnieuw zoeken heeft alleen zin met nieuw materiaal, zoals het
Gemeentearchief Venlo, De Limburger na 1995 of een jubileumboek van de tegenstander.

# Personen 26-12-2026 (antwoord op `opstelling_en_personen.md`)

> **Afgehandeld 26-12-2026** (besluit Dave 26-12-2026 ("Alles overnemen")). Overgenomen:
> - personen:
>   - Viana 22-2-1990;
>   - bij Speijcken en Thonen gelden het overlijdensbericht en het in memoriam als bron;
>   - Gruber: overleden in Wenen;
>   - H. van Strien: overleden op 2-7-1968 in Venlo.
> - bestuur, functies en seizoenen: B001, B002, B004, B006 tot en met B010, B018, B019, B026, B040, B044, B046, B047, B050 en B051;
> - OP1: "na ongeveer een uur" staat nu in de notitie.
>
> Niet overgenomen: B003, B023, B024, B033, B034, B048 en B049, en alle punten met "na een tweede bron", "nader zoeken" of
> "laten staan". Bij B044 en B047 zijn alleen seizoenen toegevoegd die een bron noemt; de tussenliggende seizoenen staan in de notitie.

Antwoord: `personen_ronde1.json` (OP1, S005-S045, T001-T005) en `personen_ronde2.json` (B001-B051). `klopt` uit het antwoord is niet
overgenomen. Bij afwijkingen en tegenspraak heeft rol A de artikelen op nl.wikipedia.org zelf gelezen. en.wikipedia.org is vanuit onze
omgeving niet bereikbaar; die opgaven komen alleen uit het antwoord. Alle Wikipedia-artikelen samen tellen als één herkomst. StatsCrew,
11v11 en ESPN tellen elk als eigen herkomst, maar zijn alleen als zoekresultaat gelezen.

## Verwerkt (bronnen vastgelegd in `persoonsbronnen.json`, bij bestuur ook in `club.txt`)

- **Overlijdensdatum, de oude site vervalt als bron (7):** Cordang, Heesakkers, Huibers, Van Elst, Wijnands, Brunenberg en Van Berge
  Henegouwen. Bron is steeds het Wikipedia-artikel; bij Huibers ook Mensenlinq. Let op:
  - de artikelen over Wijnands, Brunenberg, Huibers en Van Elst noemen geen bron;
  - het artikel over Van Berge Henegouwen verwijst ook naar de oude site.
  - Ze zijn dus niet aantoonbaar onafhankelijk, maar tellen volgens de regels wel als bron (Wikipedia).
- **Geboortedatum gelijk aan de onze (23):** Snoek, Ten Berge, Jovanovic, Ringels, Robert Janssen, Ajah, Hanssen, Vampeta, Van den Belt,
  Van Galen, Gerritsen, Hughes, Marilia, Buikema, Lenders, Kolder, Josué, El Akchaoui, Elito, Steijn (alleen StatsCrew), Darfalou,
  Böhm en Hendrikx. Hughes en Buikema: artikel zonder bronvermelding.
- **Trainers:** Paauwe en Croon (geboorte en overlijden, Engelse Wikipedia volgens het antwoord), Van Dijk (geboorte) en Van Stee
  (geboorte, alleen de Engelse Wikipedia). Het Nederlandse artikel over Paauwe verwijst naar de oude site. Pepi Gruber: geboorte, overlijden en
  manager bij VVV in 1963-1964 (Wikipedia).
- **Eerder vastgelegde afwijkingen die niet klopten (9, vervallen):**
  - Jovanovic 31-8-1950;
  - Ringels 25-12-1964;
  - Robert Janssen 23-5-1957;
  - Van den Belt 13-5-1982;
  - Van Galen 18-12-1970;
  - Gerritsen 21-4-1986;
  - Kolder 31-1-1983;
  - Elito 20-7-1990;
  - Darfalou 23-9-1993.
  - Het Wikipedia-artikel van elk van hen geeft onze datum.
- **Bestuur, functie en seizoen uit een krant of artikel (21 personen):** Hagenaars, Laumen, J. Teunissen, Munten, Zeelen, Van de Breemer,
  Jaspers, Meulenkamp, Van Hellemondt, Van Huykelom, Van de Ven, Gruber, Huibers, Braem, Leurs, Van der Voort, Soentjens, Wienen,
  Bindels, Captein en Bongaerts.
  - Alleen de seizoenen die wij al hebben, zijn als bevestigd vastgelegd.
  - Bijna steeds is het één bron per seizoen. Bij Huibers zijn het er twee voor 1979-1980 (Wikipedia en het Limburgsch Dagblad).
- **OP1 HVC – VVV 21-1-1968:**
  - De Nieuwe Limburger van 20-1-1968 geeft als verwachte opstelling dezelfde elf als wij. Volgens het besluit van 16-12-2026 geldt een
    aangekondigde opstelling voorlopig. Daardoor vervalt het clubarchief als bron voor de opstelling; de opstelling blijft "één bron".
  - Het verslag van 22-1-1968 noemt van VVV alleen Lowin, Orval, Van Elst en Burhenne, zonder wissels.

## Voorleggen: geboorte- en sterfdata (niet gewijzigd)

| ID | Naam | Wij | Bronnen | Advies | Gevolg op de site |
|---|---|---|---|---|---|
| S015 | Henk Speijcken | † 2-12-2010 | overlijdensbericht in De Limburger via Mensenlinq: Swalmen, 2-12-2010, alleen een leeftijd, geen VVV. Het Wikipedia-artikel verwijst alleen naar de oude site | als bron aannemen: naam, plaats en datum kloppen, en de leeftijd past bij 1946 | de oude site vervalt bij de laatste speler |
| S016 | Peter Thonen | † 8-10-2025 | in memoriam op belfeld.nu met een advertentie: Belfeld, 8-10-2025, 74 jaar, geen VVV. Wikipedia: geboren 2-3-1951 in Belfeld | als bron aannemen (zelfde overweging) | bron bij de overlijdensdatum |
| S017 (verwerkt) | Mikan Jovanovic | 20-10-1947 | Wikipedia (zelf gelezen): 20-10-1947. StatsCrew: 27-11-1947 | besluit Dave 28-12-2026: 28-9-1946 (Persoonlijke kring); Wikipedia en StatsCrew blijven als beoordeelde afwijking | geboortedatum en leeftijden |
| S021 | Robert Janssen | 1-9-1967 | Wikipedia (zelf gelezen): 1-9-1967. StatsCrew: 1-12-1967 (dag en maand omgedraaid?) | laten staan | geen |
| S022 | Ogechukwu Wilson Ajah | 20-3-1972 | Engelse Wikipedia: 20-3-1972. 11v11: 20-3-1971 | laten staan | geen |
| S025 | Gunnar Einarsson | 7-7-1977 | Wikipedia nl (zelf gelezen, noemt VVV) en en: 7-7-1976 | 1976 overnemen zodra een tweede herkomst het bevestigt. Nu staat alleen de oude site tegenover Wikipedia | geboortejaar |
| S034 | Diogo Viana | 20-2-1990 | Wikipedia (zelf gelezen) en StatsCrew: 22-2-1990 | overnemen: 22-2-1990 (twee herkomsten) | verjaardag |
| S038 | Sem Steijn | 17-11-2001 | StatsCrew: 17-11. Wikipedia (zelf gelezen, met 16 verwijzingen): 12-11 | nader zoeken, bijv. bij de KNVB of FC Twente | geen |
| S040 | Levi Titulaer | 21-8-2002 | Wikipedia (zelf gelezen, noemt VVV): 21-8-2003 | 2003 overnemen na een tweede bron | geboortejaar |
| S041 | Levi Smans | 25-3-2004 | Wikipedia (zelf gelezen, noemt VVV): 25-3-2003 | 2003 overnemen na een tweede bron | geboortejaar |
| S042 | Ennio van der Gouw | 1-1-2001 | Wikipedia (zelf gelezen, noemt VVV 2022-2023): 14-2-2000, Bramhall | 14-2-2000 overnemen na een tweede bron. 1-1 lijkt een opvulwaarde; geen naamgenoot | verjaardag |
| S043 | Lasse Wehmeyer | 2-1-2002 | Wikipedia (zelf gelezen, noemt VVV 2024-2026): 18-9-2002, Münster | 18-9-2002 overnemen na een tweede bron; geen naamgenoot | verjaardag |
| S044 | Robert Bohme | 28-3-1988 | Wikipedia en StatsCrew schrijven Robert Böhm | naam nagaan; in `personen_ids.tsv` staan zowel `robert-bohm` als `robert-bohme` | geen |
| S045 | Stan Hendrikx | 8-7-2003 | StatsCrew: Henderikx; ESPN: Hendrikx | schrijfwijze laten staan | geen |
| T003 | Doeke Hulshuizen | 19-5-1948 | Wikipedia (zelf gelezen, noemt VVV als trainer en assistent): 30-11-1947, Renkum | 30-11-1947 overnemen na een tweede bron; geen naamgenoot | verjaardag |
| T004 | Henk van Stee | 17-12-1961 | Engelse Wikipedia: 17-12-1961. Nederlandse Wikipedia (zelf gelezen, noemt VVV): 26-7-1961, Maarheeze | nader zoeken: de Wikipedia's spreken elkaar tegen | geen |
| B046 | Mario Captein | 10-3-1971 | Wikipedia (zelf gelezen): 3-10-1971 (dag en maand omgedraaid) | nader zoeken; vermoedelijk een notatieverschil | geen |
| B011 | Pepi Gruber | 4-5-1912, † 30-9-1967 | Wikipedia: gelijk; overleden in Wenen | vastgelegd; de overlijdensplaats Wenen kan erbij (één bron) | geen |
| B050 | H. van Strien | – | De Nieuwe Limburger 4-7-1968: overleden op "dinsdagavond" in Venlo; 4-7-1968 was een donderdag, dus 2-7-1968 | voorstel: overleden 2-7-1968 in Venlo (één bron) | overlijdensdatum bij het bestuurslid |

## Voorleggen: bestuur, functie en jaren (niet gewijzigd)

| ID | Naam | Wij | Bronnen | Advies | Gevolg op de site |
|---|---|---|---|---|---|
| B001 | A Hagenaars | 1955-1957 | Deventer Dagblad 11-8-1955: gekozen als commissaris (sectie betaald voetbal). De Nieuwe Limburger 16-8-1958: vertrekt uit het bestuur | 1957-1958 toevoegen; rol "commissaris betaald voetbal" | één seizoen extra |
| B002 | H Laumen | 1955-1957 | gekozen als penningmeester in augustus 1955; in augustus 1957 is G. Smeets penningmeester | rol "penningmeester" in 1955-1956 | rol |
| B003 | G Smeets | 1958-1962 | 1957: G. Smeets herkozen als penningmeester. Juni 1962: "de heer D. Smeets" treedt af als penningmeester | 1957-1958 toevoegen en rol penningmeester. De voorletter (G. of D.) nagaan; nu niet als bevestiging vastgelegd | één seizoen extra |
| B004 | J Teunissen | 1958-1962 | De Nieuwe Limburger 29-9-1961: mr. J. Teunissen tijdelijk voorzitter. Past bij onze notitie bij Tjen Tjauw Min (vicevoorzitter mr. J. Theunissen nam vanaf 8-9-1961 waar) | vastgelegd voor 1961-1962; rol "vicevoorzitter". Spelling Teunissen of Theunissen nagaan | rol |
| B006 | G Munten | 1963-1964 | De Telegraaf 4-2-1963 (O./G. Munten, commissaris); juni 1964 (A. Munten) | 1962-1963 toevoegen (benoemd in februari 1963); rol commissaris | één seizoen extra |
| B007 | H Hendrix | 1963-1964 | De Telegraaf 4-2-1963: tweede secretaris | 1962-1963 toevoegen; voor 1963-1964 geen bron | één seizoen extra |
| B008, B009 | J Zeelen, J van de Breemer | 1963-1964 | benoemd 4-2-1963 (secretaris, vicevoorzitter); in juni 1964 afgetreden | 1962-1963 toevoegen; rollen | één seizoen extra |
| B010 | M van Soest | 1963-1964 | De Telegraaf 4-2-1963: commissaris | 1962-1963 toevoegen; voor 1963-1964 geen bron | één seizoen extra |
| B018 | Jan Simons | 1966-1973 | Limburgsch Dagblad 23-2-1970 (secretaris-penningmeester) en 3-1-1972 (secretaris); koppeling op achternaam | als bevestiging aannemen voor 1969-1970 en 1971-1972; rol secretaris | bron |
| B019 | Leo Brueren | 1966-1979 | De Telegraaf 6-8-1971: "kapelaan Brueren", bestuurslid | als bevestiging aannemen voor 1971-1972 | bron |
| B023 | Piet Matthijs | 1973-1979 | AD 11-1-1975: leraar die voor de jeugdopleiding contact met de scholen hield | zwak: geen bestuursfunctie. Laten staan | geen |
| B024 | Sjraar Braem | 1973-1979 | LD 1977: vicevoorzitter; LD 16-5-1979: voorzitter | nagaan of hij in 1978-1979 voorzitter was. Nu niet bij de voorzitters | eventueel een voorzitter erbij |
| B026 | Theo Leurs | 1981-1989 | LD 1985 bestuurslid; LD 1986 secretaris | rol secretaris in 1985-1986 | rol |
| B033, B034 | Pierre Oostdam, Huub van Liempd | 1991-1995, 1992-1996 | alleen de achternaam: "zocht sponsors" (NRC 1991) en "VVV-functionaris" (LD 1993) | zwak: laten staan | geen |
| B040 | Hans Soentjens | 1999-2014 | Wikipedia, Venlonaren.net, Omroep Brabant, KvK-mutaties: interim-manager 2004, algemeen directeur, secretaris van het bestuur vanaf oktober 2006, statutair directeur 2012 tot 1-3-2014, "13 jaar bestuurslid" | rollen toevoegen; 2008-2009 ontbreekt bij ons, toevoegen (doorlopende functie) | rollen en één seizoen |
| B044 | Roel Wienen | 2003-2014 | penningmeester van het stichtingsbestuur per 1-1-2012, nog in 2017/18, afscheid in 2018 na vijftien jaar | seizoenen tot en met 2017-2018 toevoegen, en 2008-2009 (gat); rol penningmeester | vier tot vijf seizoenen extra |
| B047 | Ger Bindels | 2012-2014 | secretaris van het stichtingsbestuur per 1-1-2012, nog in 2017/18; vanaf 1-7-2018 lid van de raad van commissarissen | 2011-2012 en 2014-2018 toevoegen; rol secretaris, daarna RvC | seizoenen extra |
| B048 | Roger Bongaerts | 2012-2014 | jeugdtrainer vanaf 1-7-2004, hoofd jeugdopleiding vanaf 2011, manager ontwikkeling en prestatie 2021-2024 | nagaan of hij als staf telt. Hoofd jeugdopleiding vanaf 2011-2012 toevoegen; jeugdtrainer niet | seizoenen extra |
| B046 | Mario Captein | 2009-2012 | technisch directeur vanaf 2009, directeur voetbalzaken, vertrok in april 2012 | vastgelegd; rol technisch directeur | rol |
| B049 | Ch. Theunissen | – | De Telegraaf (februari 1963): "C. Theunissen", tweede penningmeester van het voorlopige bestuur | niet zeker dezelfde persoon: nagaan | geen |
| B050 | H. van Strien | – | De Nieuwe Limburger 12-10-1962: penningmeester. Overlijdensbericht 1968: enkele jaren bestuurslid, korte tijd voorzitter | seizoen 1962-1963 toevoegen, rol penningmeester (één bron) | één seizoen |
| B051 | Hay Thissen | – | Venlonaren.net 12-1-2015 en 1-6-2015: bestuurslid marketing van 1-1-2015 tot ongeveer 1-6-2015 | seizoen 2014-2015 toevoegen (twee berichten, één herkomst) | één seizoen |

**Niet gevonden (20):** B005, B016, B021, B022, B025, B027, B028, B029, B031, B032, B035, B036, B037, B038, B039, B041, B042,
B043, B045 en B049. Er is gezocht in Delpher en op het web (Wikipedia, venlonaren.net). Na 1990 staan er weinig kranten in Delpher;
bij B042 en B043 kwamen de treffers alleen van de oude site. Advies: niet opnieuw laten zoeken in Delpher, maar navragen bij Bart Maas
of in de jaarverslagen en programmaboekjes van VVV. Lukt dat niet, dan laten staan met de vermelding dat er geen andere bron is.

## Voorleggen: opstelling OP1

| ID | Duel | Wij | Bronnen | Advies | Gevolg statistiek |
|---|---|---|---|---|---|
| OP1 | HVC – VVV 1-1, gestaakt (21-1-1968) | elf spelers; gestaakt rond 65' (De Tijd), het clubarchief geeft na 55' | De Nieuwe Limburger 20-1: verwachte opstelling, gelijk aan de onze. DNL 22-1: noemt Lowin, Orval, Van Elst en Burhenne; gestaakt "na precies een uur" | opstelling laten staan (voorlopig, besluit 16-12-2026). Staking: drie bronnen geven drie tijden. Advies: "na ongeveer een uur" in de notitie | geen (gestaakt duel telt niet mee) |
