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
