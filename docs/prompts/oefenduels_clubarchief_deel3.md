# Onderzoeksprompt: oefenduels van VVV met alleen het clubarchief als bron, deel 3 (1995-2024)

Je zoekt een tweede, onafhankelijke bron voor oefenduels van VVV (betaald voetbal) die nu alleen op de oude historiesite van de club
(het clubarchief) staan. Wikipedia (de seizoenspagina's "VVV in het seizoen …") is al vergeleken; bij de duels hieronder ontbrak het duel
daar of week Wikipedia af. Zoek daarom een krantenverslag of een andere bron; Wikipedia en de historiesite zelf helpen hier niet verder.

**Bronnen.** Delpher (kranten, via de SRU-API van de KB: https://jsru.kb.nl/sru/sru, collectie DDD_artikel; zoek van de dag vóór tot twee dagen na de datum, bijv. `VVV AND <tegenstander> AND date within "DD-MM-JJJJ DD-MM-JJJJ"`). Goede titels: Limburgsch Dagblad, De Limburger, Nieuwe Limburger, De Telegraaf, De Tijd, De Volkskrant, Het Vrije Volk, NRC, Trouw, en de regionale krant van de tegenstander. Delpher dekt na 1995 weinig: gebruik dan ook het nieuwsarchief van vvv-venlo.nl (via web.archive.org), voetbal.com, de site of Wikipedia-pagina van de tegenstander, en regionale kranten online.

**Werkwijze**
- Per duel: zoek een verslag of uitslag. Noteer krant, datum van de krant, de titel van het artikel en de link (resolver.kb.nl/…).
- Controleer datum, thuis/uit, tegenstander en uitslag. Staat er iets anders dan in de tabel, noteer dan wat de bron zegt; niet gokken.
- Vind je niets, zet dan `"gevonden": false`. Geef nooit een uitslag die je niet letterlijk in een bron hebt gelezen.
- Lees zo mogelijk de krantenpagina zelf; OCR bevat fouten in namen en cijfers. Zeg het als je alleen de OCR-tekst hebt gelezen.
- Namen van doelpuntenmakers en de opstelling zijn welkom als de bron ze geeft, maar zijn niet nodig.

**Duels (15)**

| # | Datum | VVV | Tegenstander | Uitslag (clubarchief) | Waarom open |
|---|---|---|---|---|---|
| 1 | 28-1-1995 | thuis | MVV Maastricht | VVV – MVV Maastricht 2-2 | afwijking (thuis/uit): Wikipedia (VVV in het seizoen 1994/95) geeft MVV – VVV 2-2 op 28-1-1995 |
| 2 | 1-8-1995 | uit | FC Dordrecht | FC Dordrecht – VVV 4-0 | afwijking (thuis/uit): Wikipedia (VVV in het seizoen 1995/96) geeft VVV – Dordrecht '90 0-4 op 1-8-1995 |
| 3 | 2-8-1996 | uit | RVV | RVV – VVV 0-10 | afwijking (tegenstander): Wikipedia (VVV in het seizoen 1996/97) geeft RVW – VVV 0-10 op 2-8-1996 |
| 4 | 25-1-1997 | thuis | NEC | VVV – NEC 0-1 | afwijking (thuis/uit): Wikipedia (VVV in het seizoen 1996/97) geeft N.E.C. – VVV 1-0 op 25-1-1997 |
| 5 | 26-7-1997 | thuis | Patro Eisden | VVV – Patro Eisden 2-2 | afwijking (thuis/uit): Wikipedia (VVV in het seizoen 1997/98) geeft Patro Eisden – VVV 2-2 op 26-7-1997 |
| 6 | 16-9-1997 | uit | Leonidas | Leonidas – VVV 3-1 | afwijking (uitslag): Wikipedia (VVV in het seizoen 1997/98) geeft Leonidas – VVV 1-1 op 16-9-1997 |
| 7 | 19-7-1999 | thuis | Qatar | VVV – Qatar 1-0 | afwijking (thuis/uit): Wikipedia (VVV in het seizoen 1999/00) geeft Qatar – VVV 0-1 op 19-7-1999 |
| 8 | 4-8-2000 | uit | NEC | NEC – VVV 3-0 | afwijking (thuis/uit): Wikipedia (VVV in het seizoen 2000/01) geeft VVV – N.E.C. 0-3 op 4-8-2000 |
| 9 | 14-1-2003 | thuis | Alemannia Aachen | VVV – Alemannia Aachen 1-2 | afwijking (thuis/uit): Wikipedia (VVV in het seizoen 2002/03) geeft Alemannia Aachen – VVV 2-1 op 14-1-2003 |
| 10 | 17-1-2003 | thuis | SC Heerenveen | VVV – SC Heerenveen 2-3 | afwijking (thuis/uit): Wikipedia (VVV in het seizoen 2002/03) geeft sc Heerenveen – VVV 3-2 op 17-1-2003 |
| 11 | 19-1-2004 | uit | Gazi Osman Pasa | Gazi Osman Pasa – VVV 3-1 | afwijking (datum): Wikipedia (VVV-Venlo in het seizoen 2003/04) geeft Gaziosmanpaşaspor – VVV-Venlo 3-1 op 18-1-2004 |
| 12 | 7-7-2010 | thuis | Go Ahead Eagles | VVV – Go Ahead Eagles 3-1 | afwijking (thuis/uit): Wikipedia (VVV-Venlo in het seizoen 2010/11 (mannen)) geeft Go Ahead Eagles – VVV-Venlo 1-3 op 7-7-2010 |
| 13 | 7-10-2011 | thuis | Fortuna Düsseldorf | VVV – Fortuna Düsseldorf 0-4 | afwijking (thuis/uit): Wikipedia (VVV-Venlo in het seizoen 2011/12 (mannen)) geeft Fortuna Düsseldorf – VVV-Venlo 4-0 op 7-10-2011 |
| 14 | 20-7-2012 | uit | RK DEV | RK DEV – VVV 0-16 | geen tweede bron gevonden |
| 15 | 29-7-2024 | thuis | VVV-Venlo (uitshirt) | VVV – VVV-Venlo (uitshirt) 2-4 | geen tweede bron gevonden |

**Antwoordformaat.** Lever één JSON-bestand `oefenduels_clubarchief_deel3.json` met één object per duel, in dezelfde volgorde:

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
