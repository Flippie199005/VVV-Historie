# Onderzoeksprompt: oefenduels die alleen op Wikipedia staan, deel 3 (2000-2026)

De Wikipedia-seizoenspagina's van VVV ("VVV in het seizoen …", "FC VVV in het seizoen …", "VVV-Venlo in het seizoen …") noemen de
oefenduels hieronder, maar onze database heeft ze niet. Een oefenduel uit de proftijd komt pas in de database met twee onafhankelijke
bronnen; Wikipedia is er één. Zoek een tweede bron (geen Wikipedia, geen kopie daarvan).

**Bronnen.** Het nieuwsarchief van vvv-venlo.nl (ook via web.archive.org), de site of social media van de tegenstander, voetbal.com, Transfermarkt (oefenduels), regionale kranten online (De Limburger, Dagblad De Limburger, Omroep Limburg/L1, ED, Brabants Dagblad), en voor vóór ca. 2005 ook Delpher (SRU-API van de KB, collectie DDD_artikel).

**Werkwijze**
- Per duel: zoek een verslag, uitslag of aankondiging met uitslag. Noteer bron, datum, titel en link.
- Controleer datum, thuis/uit, tegenstander en uitslag. Wijkt de bron af van Wikipedia, noteer dan wat de bron zegt; niet gokken.
- Vind je niets, zet dan `"gevonden": false`. Geef nooit een uitslag die je niet letterlijk in een bron hebt gelezen.
- Lees zo mogelijk de krantenpagina zelf; OCR bevat fouten in namen en cijfers. Zeg het als je alleen de OCR-tekst hebt gelezen.
- Geeft de bron doelpuntenmakers, de opstelling van VVV, toeschouwers, scheidsrechter of de speelplaats, neem die dan op.
- Ging het om een zaalvoetbaltoernooi, een duel van een ander elftal (reserves, junioren, oud-spelers) of was het afgelast, zeg dat.

**Duels (14)**

| # | Datum | VVV | Tegenstander | Uitslag volgens Wikipedia | Wikipedia-pagina | Opmerking |
|---|---|---|---|---|---|---|
| 1 | 17-7-2004 | uit | SVC 2000 | SVC 2000 – VVV-Venlo 0-1 | VVV-Venlo in het seizoen 2004/05 |  |
| 2 | 8-1-2005 | uit | VHC | VHC – VVV-Venlo 6-8 | VVV-Venlo in het seizoen 2004/05 |  |
| 3 | 4-1-2007 | uit | HVV | HVV – VVV-Venlo 2-4 | VVV-Venlo in het seizoen 2006/07 |  |
| 4 | 6-1-2007 | uit | Voorschoten'97 | Voorschoten'97 – VVV-Venlo 1-4 | VVV-Venlo in het seizoen 2006/07 |  |
| 5 | 6-1-2007 | uit | ASWH | ASWH – VVV-Venlo 1-0 | VVV-Venlo in het seizoen 2006/07 |  |
| 6 | 6-2-2007 | uit | RKC Waalwijk | RKC Waalwijk – VVV-Venlo 0-1 | VVV-Venlo in het seizoen 2006/07 |  |
| 7 | 11-9-2007 | thuis | SV Straelen | VVV-Venlo – SV Straelen 2-1 | VVV-Venlo in het seizoen 2007/08 |  |
| 8 | 21-2-2008 | uit | Odra Opole | Odra Opole – VVV-Venlo 1-0 | VVV-Venlo in het seizoen 2007/08 |  |
| 9 | 10-7-2010 | uit | Heracles Almelo | Heracles Almelo – VVV-Venlo (geen uitslag) | VVV-Venlo in het seizoen 2010/11 (mannen) | geen uitslag op Wikipedia |
| 10 | 21-3-2013 | thuis | Waasland-Beveren | VVV-Venlo – Waasland-Beveren (geen uitslag) | VVV-Venlo in het seizoen 2012/13 | geen uitslag op Wikipedia |
| 11 | 7-1-2017 | thuis | FC Utrecht | VVV-Venlo – FC Utrecht (geen uitslag) | VVV-Venlo in het seizoen 2016/17 | geen uitslag op Wikipedia |
| 12 | 22-1-2019 | thuis | SV Venray | VVV-Venlo – SV Venray (geen uitslag) | VVV-Venlo in het seizoen 2018/19 | geen uitslag op Wikipedia |
| 13 | 13-7-2022 | thuis | Excelsior Virton | VVV-Venlo – Excelsior Virton (geen uitslag) | VVV-Venlo in het seizoen 2022/23 | geen uitslag op Wikipedia |
| 14 | 23-11-2026 | thuis | MVV Maastricht | VVV-Venlo – MVV Maastricht 2-0 | VVV-Venlo in het seizoen 2026/27 | al ingevoerd 24-12-2026 (tweede bron opgegeven door de beheerder); niet meer zoeken, behalve de naam van de jeugdspeler die meedeed |

**Antwoordformaat.** Lever één JSON-bestand `ontbrekende_oefenduels_deel3.json` met één object per duel, in dezelfde volgorde:

```json
[
  {
    "nr": 1,
    "datum_wikipedia": "D-M-JJJJ",
    "tegenstander_wikipedia": "naam zoals in de tabel",
    "gevonden": true,
    "datum": "D-M-JJJJ",
    "vvv": "thuis",
    "tegenstander": "naam volgens de bron",
    "uitslag_vvv_eerst": "2-1",
    "ruststand_vvv_eerst": "1-0 of null",
    "plaats": "speelplaats of null",
    "soort": "oefenduel | toernooi | zaalvoetbal | ander elftal | afgelast",
    "bronnen": [
      {"naam": "Limburgsch Dagblad", "datum": "JJJJ-MM-DD", "titel": "kop van het artikel", "link": "https://…", "gelezen": "pagina of OCR"}
    ],
    "doelpunten": [{"minuut": "23 of null", "speler": "naam", "vvv": true}],
    "opstelling_vvv": ["naam", "…"],
    "toeschouwers": null,
    "scheidsrechter": null,
    "opmerking": "afwijkingen of twijfel, kort"
  }
]
```

`uitslag_vvv_eerst` is de uitslag met de goals van VVV eerst (2-1 is dus een VVV-zege), los van thuis of uit.
