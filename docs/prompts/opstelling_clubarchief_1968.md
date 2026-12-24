# Onderzoeksprompt: opstelling die alleen uit het clubarchief komt (HVC – FC VVV, 21-1-1968)

Het competitieduel HVC – FC VVV van zondag 21 januari 1968 (eerste divisie, Sportpark Birkhoven, Amersfoort) werd bij 1-1 rond de
65e minuut gestaakt wegens mist en op 7 april 1968 in zijn geheel overgespeeld. Het telt niet mee. De opstelling van VVV staat in onze
database alleen op gezag van het clubarchief (de oude historiesite van de club); De Tijd bevestigt alleen Swinkels op doel.

**Onze opstelling (clubarchief):** Frans Swinkels, André Orval, Jo Pepels, Heinz Lowin, Ger Deenen, Leo Raats, Jan van 't Hek, Loek Huibers, Frans Derix, Ton van Elst, Don Burhenne.

**Gevraagd:** een tweede bron voor de opstelling van VVV, en zo mogelijk ook die van HVC.

**Bronnen.** Delpher (SRU-API van de KB: https://jsru.kb.nl/sru/sru, collectie DDD_artikel; zoek 21-1-1968 t/m 24-1-1968, bijv.
`VVV AND HVC AND date within "21-01-1968 24-01-1968"` of `mist AND Amersfoort AND VVV`). Al bekend: De Tijd ("HVC-VVV door mist gestaakt",
urn ddd:011237945:mpeg21:a0283), Friese Koerier, Het Parool en De Telegraaf van 22-1-1968. Probeer ook Limburgsch Dagblad, Nieuwe
Limburger, Dagblad voor Noord-Limburg (als beschikbaar), Amersfoortse Courant (Archief Eemland), De Volkskrant, Trouw.

**Werkwijze:** alleen wat letterlijk in een bron staat; wijkt een naam af, geef de schrijfwijze van de bron. Zeg het als je alleen OCR
hebt gelezen.

**Antwoordformaat** (`opstelling_clubarchief_1968.json`):

```json
{
  "datum": "21-1-1968",
  "gevonden": true,
  "opstelling_vvv": ["naam", "…"],
  "wissels_vvv": [{"in": "naam", "uit": "naam", "minuut": null}],
  "opstelling_hvc": ["naam", "…"],
  "klopt_met_onze_opstelling": true,
  "bronnen": [{"naam": "krant", "datum": "JJJJ-MM-DD", "titel": "kop", "link": "https://…", "gelezen": "pagina of OCR"}],
  "opmerking": "kort"
}
```
