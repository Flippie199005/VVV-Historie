# Onderzoeksprompt: oefenduels die alleen op Wikipedia staan, deel 1 (1954-1966)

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

**Duels (18)**

| # | Datum | VVV | Tegenstander | Uitslag volgens Wikipedia | Wikipedia-pagina | Opmerking |
|---|---|---|---|---|---|---|
| 1 | 31-7-1954 | thuis | Wilhelmina '08 | VVV – Wilhelmina '08 7-1 | VVV-Venlo in het seizoen 1954/55 |  |
| 2 | 8-8-1954 | thuis | Borussia Mönchengladbach | VVV – Borussia Mönchengladbach 1-6 | VVV-Venlo in het seizoen 1954/55 |  |
| 3 | 25-5-1955 | thuis | PSV | VVV – PSV 2-4 | VVV-Venlo in het seizoen 1954/55 |  |
| 4 | 14-8-1955 | uit | Grenzauswahl | Grenzauswahl – VVV 3-2 | VVV in het seizoen 1955/56 |  |
| 5 | 1-8-1956 | uit | Alemannia Aachen | Alemannia Aachen – VVV 2-1 | VVV in het seizoen 1956/57 |  |
| 6 | 11-8-1956 | uit | GVAV | GVAV – VVV 1-1 | VVV in het seizoen 1956/57 |  |
| 7 | 24-8-1960 | uit | Patro Eisden | Patro Eisden – VVV 2-0 | VVV in het seizoen 1960/61 |  |
| 8 | 28-7-1962 | uit | Groot Helden | Groot Helden – VVV 0-5 | VVV in het seizoen 1962/63 |  |
| 9 | 1-11-1962 | uit | Stade Leuven | Stade Leuven – VVV 1-3 | VVV in het seizoen 1962/63 |  |
| 10 | 18-12-1963 | uit | Nederlands amateurvoetbalelftal | Nederlands amateurvoetbalelftal – VVV 0-0 | VVV in het seizoen 1963/64 |  |
| 11 | 28-1-1965 | thuis | VOS | VVV – VOS 3-0 | VVV in het seizoen 1964/65 |  |
| 12 | 11-2-1965 | thuis | Wittenhorst | VVV – Wittenhorst 5-0 | VVV in het seizoen 1964/65 |  |
| 13 | 25-2-1965 | thuis | Tiglieja | VVV – Tiglieja 2-3 | VVV in het seizoen 1964/65 |  |
| 14 | 11-3-1965 | thuis | Venlosche Boys | VVV – Venlosche Boys 3-1 | VVV in het seizoen 1964/65 |  |
| 15 | 18-3-1965 | thuis | RKGFC | VVV – RKGFC 6-2 | VVV in het seizoen 1964/65 |  |
| 16 | 8-5-1965 | uit | VfR Neuss | VfR Neuss – VVV 5-2 | VVV in het seizoen 1964/65 |  |
| 17 | 15-7-1965 | thuis | RKLVV | VVV – RKLVV 5-0 | VVV in het seizoen 1965/66 |  |
| 18 | 15-12-1966 | thuis | SV Blerick | FC VVV – SV Blerick 3-3 | FC VVV in het seizoen 1966/67 |  |

**Antwoordformaat.** Lever één JSON-bestand `ontbrekende_oefenduels_deel1.json` met één object per duel, in dezelfde volgorde:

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
