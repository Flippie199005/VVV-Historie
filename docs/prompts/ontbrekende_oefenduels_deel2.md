# Onderzoeksprompt: oefenduels die alleen op Wikipedia staan, deel 2 (1967-1999)

De Wikipedia-seizoenspagina's van VVV ("VVV in het seizoen …", "FC VVV in het seizoen …", "VVV-Venlo in het seizoen …") noemen de
oefenduels hieronder, maar onze database heeft ze niet. Een oefenduel uit de proftijd komt pas in de database met twee onafhankelijke
bronnen; Wikipedia is er één. Zoek een tweede bron (geen Wikipedia, geen kopie daarvan).

**Bronnen.** Delpher (kranten, via de SRU-API van de KB: https://jsru.kb.nl/sru/sru, collectie DDD_artikel; zoek van de dag vóór tot twee dagen na de datum, bijv. `VVV AND <tegenstander> AND date within "DD-MM-JJJJ DD-MM-JJJJ"`). Goede titels: Limburgsch Dagblad, De Limburger, Nieuwe Limburger, Dagblad voor Noord-Limburg (in Delpher tot ca. 1970), De Telegraaf, De Tijd, De Volkskrant, Het Vrije Volk, en de regionale krant van de tegenstander.

**Werkwijze**
- Per duel: zoek een verslag, uitslag of aankondiging met uitslag. Noteer bron, datum, titel en link.
- Controleer datum, thuis/uit, tegenstander en uitslag. Wijkt de bron af van Wikipedia, noteer dan wat de bron zegt; niet gokken.
- Vind je niets, zet dan `"gevonden": false`. Geef nooit een uitslag die je niet letterlijk in een bron hebt gelezen.
- Lees zo mogelijk de krantenpagina zelf; OCR bevat fouten in namen en cijfers. Zeg het als je alleen de OCR-tekst hebt gelezen.
- Geeft de bron doelpuntenmakers, de opstelling van VVV, toeschouwers, scheidsrechter of de speelplaats, neem die dan op.
- Ging het om een zaalvoetbaltoernooi, een duel van een ander elftal (reserves, junioren, oud-spelers) of was het afgelast, zeg dat.

**Duels (12)**

| # | Datum | VVV | Tegenstander | Uitslag volgens Wikipedia | Wikipedia-pagina | Opmerking |
|---|---|---|---|---|---|---|
| 1 | 10-6-1967 | uit | VHC | VHC – FC VVV 3-4 | FC VVV in het seizoen 1966/67 |  |
| 2 | 15-10-1967 | thuis | FC VVV B | FC VVV – FC VVV B 4-2 | FC VVV in het seizoen 1967/68 |  |
| 3 | 9-9-1975 | uit | Blerickse Selectie | Blerickse Selectie – FC VVV 2-4 | FC VVV in het seizoen 1975/76 |  |
| 4 | 27-12-1978 | uit | Old Stars Den Haag | Old Stars Den Haag – FC VVV 4-6 | FC VVV in het seizoen 1978/79 |  |
| 5 | 27-12-1978 | uit | Mini Voetbal Team Limburg | Mini Voetbal Team Limburg – FC VVV 12-6 | FC VVV in het seizoen 1978/79 |  |
| 6 | 22-5-1979 | uit | KFC Turnhout | KFC Turnhout – FC VVV 3-3 | FC VVV in het seizoen 1978/79 |  |
| 7 | 27-12-1980 | thuis | Oost-Nederland | FC VVV – Oost-Nederland 5-6 | FC VVV in het seizoen 1980/81 |  |
| 8 | 27-12-1980 | thuis | Noord- en Midden-Limburgse amateurs | FC VVV – Noord- en Midden-Limburgse amateurs 7-7 | FC VVV in het seizoen 1980/81 |  |
| 9 | 30-11-1982 | uit | Volharding | Volharding – FC VVV 1-2 | FC VVV in het seizoen 1982/83 |  |
| 10 | 31-10-1991 | thuis | Wilhelmina '08 | VVV – Wilhelmina '08 2-0 | VVV in het seizoen 1991/92 |  |
| 11 | 3-1-1993 | uit | VHC | VHC – VVV 3-4 | VVV in het seizoen 1992/93 |  |
| 12 | 22-10-1996 | uit | Wilhelmina '08 | Wilhelmina '08 – VVV 2-0 | VVV in het seizoen 1996/97 |  |

**Antwoordformaat.** Lever één JSON-bestand `ontbrekende_oefenduels_deel2.json` met één object per duel, in dezelfde volgorde:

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
