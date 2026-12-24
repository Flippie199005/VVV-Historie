# Onderzoeksprompt: oefenduels van VVV met alleen het clubarchief als bron, deel 1 (1954-1979)

Je zoekt een tweede, onafhankelijke bron voor oefenduels van VVV (betaald voetbal) die nu alleen op de oude historiesite van de club
(het clubarchief) staan. Wikipedia (de seizoenspagina's "VVV in het seizoen …") is al vergeleken; bij de duels hieronder ontbrak het duel
daar of week Wikipedia af. Zoek daarom een krantenverslag of een andere bron; Wikipedia en de historiesite zelf helpen hier niet verder.

**Bronnen.** Delpher (kranten, via de SRU-API van de KB: https://jsru.kb.nl/sru/sru, collectie DDD_artikel; zoek van de dag vóór tot twee dagen na de datum, bijv. `VVV AND <tegenstander> AND date within "DD-MM-JJJJ DD-MM-JJJJ"`). Goede titels: Limburgsch Dagblad, De Limburger, Nieuwe Limburger, De Telegraaf, De Tijd, De Volkskrant, Het Vrije Volk, NRC, Trouw, en de regionale krant van de tegenstander.

**Werkwijze**
- Per duel: zoek een verslag of uitslag. Noteer krant, datum van de krant, de titel van het artikel en de link (resolver.kb.nl/…).
- Controleer datum, thuis/uit, tegenstander en uitslag. Staat er iets anders dan in de tabel, noteer dan wat de bron zegt; niet gokken.
- Vind je niets, zet dan `"gevonden": false`. Geef nooit een uitslag die je niet letterlijk in een bron hebt gelezen.
- Lees zo mogelijk de krantenpagina zelf; OCR bevat fouten in namen en cijfers. Zeg het als je alleen de OCR-tekst hebt gelezen.
- Namen van doelpuntenmakers en de opstelling zijn welkom als de bron ze geeft, maar zijn niet nodig.

**Duels (16)**

| # | Datum | VVV | Tegenstander | Uitslag (clubarchief) | Waarom open |
|---|---|---|---|---|---|
| 1 | 27-2-1955 | thuis | Fortuna '54 | VVV – Fortuna '54 2-4 | geen tweede bron gevonden |
| 2 | 12-6-1960 | thuis | Borussia Mönchengladbach | VVV – Borussia Mönchengladbach 5-6 | afwijking (thuis/uit): Wikipedia (VVV in het seizoen 1959/60) geeft Borussia Mönchengladbach – VVV 6-5 op 12-6-1960 |
| 3 | 1-5-1961 | thuis | SC Irene | VVV – SC Irene 2-5 | afwijking (thuis/uit): Wikipedia (VVV in het seizoen 1960/61) geeft SC Irene – VVV 5-2 op 1-5-1961 |
| 4 | 5-3-1970 | thuis | LVVV | VVV – LVVV 5-1 | afwijking (tegenstander): Wikipedia (FC VVV in het seizoen 1969/70) geeft FC VVV – RKLVV 5-1 op 5-3-1970 |
| 5 | 26-7-1972 | thuis | Reuver | VVV – Reuver 4-0 | afwijking (uitslag): Wikipedia (FC VVV in het seizoen 1972/73) geeft VV Reuver – FC VVV 0-1 op 26-7-1972 |
| 6 | 6-12-1972 | uit | RFC | RFC – VVV 1-5 | afwijking (uitslag): Wikipedia (FC VVV in het seizoen 1972/73) geeft RFC Roermond – FC VVV 3-6 op 6-12-1972 |
| 7 | 24-1-1974 | uit | RKMV | RKMV – VVV 0-5 | afwijking (tegenstander): Wikipedia (FC VVV in het seizoen 1973/74) geeft RKMSV – FC VVV 0-5 op 24-1-1974 |
| 8 | 16-5-1974 | thuis | Duits Militair Elftal | VVV – Duits Militair Elftal 4-4 | geen tweede bron gevonden |
| 9 | 20-7-1974 | thuis | VVV '03 | VVV – VVV '03 4-0 | afwijking (datum): Wikipedia (FC VVV in het seizoen 1974/75) geeft FC VVV – VVV '03 4-0 op 25-7-1974 |
| 10 | 4-8-1974 | thuis | Leicester City | VVV – Leicester City 1-3 | afwijking (datum): Wikipedia (FC VVV in het seizoen 1974/75) geeft FC VVV – Leicester City 1-3 op 3-8-1974 |
| 11 | 9-10-1974 | uit | Helden Combinatie | Helden Combinatie – VVV 1-3 | afwijking (tegenstander): Wikipedia (FC VVV in het seizoen 1974/75) geeft Groot Helden – FC VVV 1-3 op 9-10-1974 |
| 12 | 25-3-1975 | uit | Belfeldia | Belfeldia – VVV 0-5 | afwijking (datum): Wikipedia (FC VVV in het seizoen 1974/75) geeft Belfeldia – FC VVV 0-5 op 26-3-1975 |
| 13 | 29-7-1978 | uit | MVV Maastricht | MVV Maastricht – VVV 1-1 | afwijking (thuis/uit): Wikipedia (FC VVV in het seizoen 1978/79) geeft FC VVV – MVV 1-1 op 29-7-1978 |
| 14 | 17-8-1978 | uit | TSV Giesen | TSV Giesen – VVV 1-4 | afwijking (tegenstander): Wikipedia (FC VVV in het seizoen 1978/79) geeft VfB Gießen – FC VVV 1-4 op 17-8-1978 |
| 15 | 21-7-1979 | uit | Spfg. Jahn Forchheim | Spfg. Jahn Forchheim – VVV 2-3 | afwijking (uitslag): Wikipedia (FC VVV in het seizoen 1979/80) geeft Jahn Forchheim – FC VVV 1-3 op 21-7-1979 |
| 16 | 6-8-1979 | uit | Witten 07 | Witten 07 – VVV 0-2 | afwijking (tegenstander): Wikipedia (FC VVV in het seizoen 1979/80) geeft VOS – FC VVV 0-2 op 6-8-1979 |

**Antwoordformaat.** Lever één JSON-bestand `oefenduels_clubarchief_deel1.json` met één object per duel, in dezelfde volgorde:

```json
[
  {
    "nr": 1,
    "datum_site": "D-M-JJJJ",
    "tegenstander_site": "naam zoals in de tabel",
    "gevonden": true,
    "datum": "D-M-JJJJ",
    "vvv": "thuis",
    "tegenstander": "naam volgens de bron",
    "uitslag_vvv_eerst": "2-1",
    "bronnen": [
      {"krant": "Limburgsch Dagblad", "datum": "JJJJ-MM-DD", "titel": "kop van het artikel", "link": "https://resolver.kb.nl/resolve?urn=…", "gelezen": "pagina of OCR"}
    ],
    "doelpunten": "optioneel, zoals in de bron",
    "opmerking": "afwijkingen of twijfel, kort"
  }
]
```

`uitslag_vvv_eerst` is de uitslag met de goals van VVV eerst (dus 2-1 is een VVV-zege), los van thuis of uit.
