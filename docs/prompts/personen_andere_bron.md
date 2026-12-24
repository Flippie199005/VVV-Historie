# Onderzoeksopdracht: andere bron voor spelers, trainers en bestuur van VVV

Je helpt bij de historische database van voetbalclub VVV uit Venlo. Bij de personen hieronder steunt een gegeven nu op geen
of maar één bron buiten de oude historiesite van de club. Die oude site willen we niet meer als bron gebruiken. Zoek voor elk
gegeven onder "Wat ontbreekt" een onafhankelijke bron.

- **Spelers:** 622 personen (S001 t/m S622).
- **Trainers:** 43 personen (T001 t/m T043).
- **Bestuur, voorzitters en management:** 78 personen (B001 t/m B078).

De ID's zijn vast en worden nooit hernummerd. Een persoon die later klaar is, valt uit de lijst; zijn ID blijft ongebruikt.

## Zo werk je
1. Werk per ronde van ongeveer 40 personen, in de volgorde van de lijst (eerst de personen zonder enige bron). Lever na elke
   ronde het JSON-bestand op, meld waar je bent gebleven en ga verder als ik "verder" zeg. Noem ik een ronde of een ID, begin dan daar.
2. Onze waarde staat erbij om te vergelijken, niet als bewijs. Zet `klopt` alleen op `true` als je de waarde zelf in de bron hebt gelezen.
3. Een naamgenoot is geen bevestiging. Een bron telt alleen als naam + geboortedatum kloppen, of naam + VVV + de periode bij VVV.
4. Wijkt de bron af, geef dan de waarde volgens de bron. Spreken bronnen elkaar tegen, noem ze allebei; kies niet zelf.
5. Vind je niets, zet `gevonden` op `false`. Verzin niets en reken niets terug (geen leeftijd omrekenen naar een geboortejaar).
6. Bij trainers en bestuur: noem ook de functie en de seizoenen die de bron geeft (bijv. "trainer 1972-1974", "penningmeester 1985").

## Bronnen
- **Tellen wel:** Transfermarkt, voetbal.com / worldfootball.net, Wikipedia (nl, de, en) en Wikidata, bidprentjes en de beeldbank van het
  Gemeentearchief Venlo, openarchieven.nl (alleen akten en bidprentjes), Delpher (kranten; let op OCR-fouten), jaarverslagen, programmaboekjes,
  jubileumboeken van VVV, Voetbal International.
- **Tellen niet:** de oude historiesite van VVV, onze eigen site goodoldvenlo.nl, en pagina's die de oude site als bron noemen of
  letterlijk overnemen.
- Alle Wikipedia-pagina's samen tellen als één bron. Als "tweede bron" gevraagd wordt en we hebben al Wikipedia, zoek dan iets anders dan Wikipedia.

## Privacy
- Alleen gegevens die openbaar zijn gepubliceerd.
- Bij levende personen alleen geboortedatum, geboorteplaats en functie bij VVV; niets anders (geen woonplaats, familie, gezondheid).
- Bij overleden personen ook overlijdensdatum en -plaats; geen namen van nabestaanden en geen adressen uit overlijdensberichten.

## Antwoordformaat
Lever per ronde één JSON-bestand `personen_andere_bron_<ronde>.json` (bijv. `personen_andere_bron_S1.json`), één object per persoon:

```json
[
  {
    "id": "S001",
    "naam": "Voornaam Achternaam",
    "gevonden": true,
    "gegevens": [
      {"veld": "geboortedatum", "waarde": "1950-03-14", "klopt": true,
       "bron": {"naam": "Transfermarkt", "titel": "Profiel Voornaam Achternaam", "datum": null, "link": "https://..."}},
      {"veld": "functie", "waarde": "trainer 1972-1974", "klopt": true,
       "bron": {"naam": "De Telegraaf", "titel": "...", "datum": "1972-06-01", "link": "https://..."}}
    ],
    "opmerking": "Bijv.: alleen de OCR-tekst gelezen; twee bronnen spreken elkaar tegen."
  }
]
```

- `veld` is een van: `geboortedatum`, `geboorteplaats`, `overlijdensdatum`, `overlijdensplaats`, `functie`, `seizoenen`.
- Datums als `jjjj-mm-dd`; alleen een jaar als de bron alleen het jaar geeft.
- `klopt`: `true` = gelijk aan onze waarde, `false` = de bron geeft iets anders (zet de bronwaarde in `waarde`), `null` = wij hebben geen waarde.
- Lees je alleen de OCR-tekst of een samenvatting, zeg dat in `opmerking`.

## Spelers (622)

### Ronde S1: S001 t/m S040

| ID | Naam | Persoons-ID | Bij VVV | Geboren | Geboorteplaats | Overleden | Overlijdensplaats | Wat ontbreekt |
|---|---|---|---|---|---|---|---|---|
| S001 | Herman Teeuwen | herman-teeuwen | 1947–1962 | 4-6-1930 | Venlo | 9-10-2003 | Venlo | geboorteplaats: tweede bron (nu alleen bidprentje); overlijdensdatum: geen bron; overlijdensplaats: tweede bron (nu alleen bidprentje); afwijking: overlijdensdatum: Wikidata geeft 10-10-2003; overlijdensdatum: voetbal.com geeft 10-10-2003 |
| S002 | Pierre van Rhee | pierre-van-rhee | 1949–1955 | 10-11-1923 | Tegelen | 16-11-1989 | Venlo | geboortedatum: geen bron; geboorteplaats: tweede bron (nu alleen bidprentje); overlijdensdatum: tweede bron (nu alleen bidprentje); overlijdensplaats: tweede bron (nu alleen bidprentje) |
| S003 | Janus van Rooij | janus-van-rooij | 1953–1956 | 7-10-1930 | Venlo | 4-8-1996 | Venlo | overlijdensdatum: geen bron |
| S004 | Bèr Brueren | ber-brueren | 1954-1955 | 7-3-1929 | Velden | 30-11-2000 | Venlo | geboortedatum: tweede bron (nu alleen Wikipedia); geboorteplaats: tweede bron (nu alleen bidprentje); overlijdensdatum: geen bron; overlijdensplaats: tweede bron (nu alleen bidprentje) |
| S005 | Dick Snoek | dick-snoek | 1954-1955 | 4-4-1926 | – | – | – | geboortedatum: geen bron |
| S006 | Geert ten Berge | geert-ten-berge | 1954-1955 | 14-8-1916 | – | – | – | geboortedatum: geen bron |
| S007 | Jacques Hovens | jacques-hovens | 1954-1955 | 8-3-1924 | – | 8-11-1989 | – | geboortedatum: geen bron; overlijdensdatum: tweede bron (nu alleen bidprentje) |
| S008 | Jacky Cordang | jacky-cordang | 1955–1961 | 8-4-1932 | – | 22-9-2019 | – | geboortedatum: tweede bron (nu alleen Wikipedia); overlijdensdatum: geen bron |
| S009 | Harrie Heijnen | harrie-heijnen | 1959–1973 | 17-10-1940 | – | 17-3-2015 | – | overlijdensdatum: geen bron; afwijking: overlijdensdatum: Wikidata geeft 18-3-2015; overlijdensdatum: voetbal.com geeft 18-3-2015 |
| S010 | Theo Appeldoorn | theo-appeldoorn | 1961–1964 | 4-3-1943 | – | 23-4-2021 | – | geboortedatum: geen bron; overlijdensdatum: tweede bron (nu alleen voetbal.com); afwijking: geboortedatum: Wikipedia geeft 4-9-1943; geboortedatum: voetbal.com geeft 4-9-1943 |
| S011 | Willy Heesakkers | willy-heesakkers | 1962-1963 | 1-2-1938 | – | 29-9-2006 | – | overlijdensdatum: geen bron; afwijking: overlijdensdatum: voetbal.com geeft 1-10-2006 |
| S012 | Loek Huibers | loek-huibers | 1967–1970 | 12-3-1950 | – | 19-9-2018 | – | geboortedatum: tweede bron (nu alleen Wikipedia); overlijdensdatum: geen bron |
| S013 | Tiny van Elst | tiny-van-elst | 1968-1969 | 6-3-1947 | – | 23-4-2012 | – | geboortedatum: tweede bron (nu alleen Wikipedia); overlijdensdatum: geen bron |
| S014 | Wim Wijnands | wim-wijnands | 1968-1969 | 21-8-1942 | – | 23-2-2000 | – | overlijdensdatum: geen bron |
| S015 | Henk Speijcken | henk-speijcken | 1968–1970 | 17-12-1946 | – | 2-12-2010 | – | geboortedatum: tweede bron (nu alleen Wikipedia); overlijdensdatum: geen bron |
| S016 | Peter Thonen | peter-thonen | 1969–1971 | 2-3-1951 | – | 8-10-2025 | – | geboortedatum: tweede bron (nu alleen Wikipedia); overlijdensdatum: geen bron |
| S017 | Mikan Jovanovic | mikan-jovanovic | 1973–1980 | 20-10-1947 | – | – | – | geboortedatum: geen bron; afwijking: geboortedatum: Wikipedia geeft 31-8-1950 |
| S018 | Henri Brunenberg | henri-brunenberg | 1976–1980 | 12-4-1959 | – | 12-9-2004 | – | geboortedatum: tweede bron (nu alleen Wikipedia); overlijdensdatum: geen bron |
| S019 | Edwin van Berge Henegouwen | edwin-van-berge-henegouwen | 1983–1989 | 17-12-1961 | – | 5-8-2020 | – | geboortedatum: tweede bron (nu alleen Wikipedia); overlijdensdatum: geen bron |
| S020 | Norbert Ringels | norbert-ringels | 1985–1987 | 16-9-1956 | – | – | – | geboortedatum: geen bron; afwijking: geboortedatum: Wikipedia geeft 25-12-1964 |
| S021 | Robert Janssen | robert-janssen | 1985–1987 | 1-9-1967 | – | – | – | geboortedatum: geen bron; afwijking: geboortedatum: Wikipedia geeft 23-5-1957 |
| S022 | Ogechukwu Wilson Ajah | ogechukwu-wilson-ajah | 1992-1993 | 20-3-1972 | – | – | – | geboortedatum: geen bron |
| S023 | Eugène Hanssen | eugene-hanssen | 1993-1994 | 9-1-1959 | – | – | – | geboortedatum: geen bron |
| S024 | Marcos Vampeta | marcos-vampeta | 1994-1995 | 13-3-1974 | – | – | – | geboortedatum: geen bron |
| S025 | Gunnar Einarsson | gunnar-einarsson | 1998-1999 | 7-7-1977 | – | – | – | geboortedatum: geen bron; afwijking: geboortedatum: Wikipedia geeft 7-7-1976 |
| S026 | Jacob van den Belt | jacob-van-den-belt | 2002-2003 | 30-9-1981 | – | – | – | geboortedatum: geen bron; afwijking: geboortedatum: Wikipedia geeft 13-5-1982 |
| S027 | Martijn van Galen | martijn-van-galen | 2002–2004 | 28-12-1970 | – | – | – | geboortedatum: geen bron; afwijking: geboortedatum: Wikipedia geeft 18-12-1970 |
| S028 | Maico Gerritsen | maico-gerritsen | 2005–2007 | 21-3-1986 | – | – | – | geboortedatum: geen bron; afwijking: geboortedatum: Wikipedia geeft 21-4-1986 |
| S029 | Dylan Hughes | dylan-hughes | 2006-2007 | 23-1-1985 | – | – | – | geboortedatum: geen bron |
| S030 | Marilia | marilia | 2006-2007 | 22-7-1975 | Umuarama | – | – | geboortedatum: geen bron |
| S031 | Roel Buikema | roel-buikema | 2006-2007 | 22-3-1976 | – | – | – | geboortedatum: geen bron |
| S032 | Sander Lenders | sander-lenders | 2006-2007 | 26-1-1986 | – | – | – | geboortedatum: geen bron |
| S033 | Marnix Kolder | marnix-kolder | 2008-2009 | 31-1-1981 | – | – | – | geboortedatum: geen bron; afwijking: geboortedatum: Wikipedia geeft 31-1-1983 |
| S034 | Diogo Viana | diogo-viana | 2009–2011 | 20-2-1990 | – | – | – | geboortedatum: geen bron; afwijking: geboortedatum: Wikipedia geeft 22-2-1990 |
| S035 | Pesqueira Josué | pesqueira-josue | 2010-2011 | 17-9-1990 | – | – | – | geboortedatum: geen bron |
| S036 | Youssef El-Akchaoui | youssef-el-akchaoui | 2010-2011 | 18-2-1981 | – | – | – | geboortedatum: geen bron |
| S037 | Medy Elito | medy-elito | 2014-2015 | 20-3-1990 | – | – | – | geboortedatum: geen bron; afwijking: geboortedatum: Wikipedia geeft 20-7-1990 |
| S038 | Sem Steijn | sem-steijn | 2018-2019 | 17-11-2001 | – | – | – | geboortedatum: geen bron; afwijking: geboortedatum: Wikipedia geeft 12-11-2001 |
| S039 | Oussama Darfalou | oussama-darfalou | 2019-2020 | 29-9-1993 | – | – | – | geboortedatum: geen bron; afwijking: geboortedatum: Wikipedia geeft 23-9-1993 |
| S040 | Levi Titulaer | levi-titulaer | 2021-2022 | 21-8-2002 | – | – | – | geboortedatum: geen bron; afwijking: geboortedatum: Wikipedia geeft 21-8-2003 |

### Ronde S2: S041 t/m S080

| ID | Naam | Persoons-ID | Bij VVV | Geboren | Geboorteplaats | Overleden | Overlijdensplaats | Wat ontbreekt |
|---|---|---|---|---|---|---|---|---|
| S041 | Levi Smans | levi-smans | 2021–2024 | 25-3-2004 | – | – | – | geboortedatum: geen bron; afwijking: geboortedatum: Wikipedia geeft 25-3-2003 |
| S042 | Ennio van der Gouw | ennio-van-der-gouw | 2022-2023 | 1-1-2001 | – | – | – | geboortedatum: geen bron; afwijking: geboortedatum: Wikipedia geeft 14-2-2000 |
| S043 | Lasse Wehmeyer | lasse-wehmeyer | 2024–2026 | 2-1-2002 | – | – | – | geboortedatum: geen bron; afwijking: geboortedatum: Wikipedia geeft 18-9-2002 |
| S044 | Robert Bohme | robert-bohme | – | 28-3-1988 | – | – | – | geboortedatum: geen bron |
| S045 | Stan Hendrikx | stan-hendrikx | – | 8-7-2003 | – | – | – | geboortedatum: geen bron |
| S046 | Willy Heger | willy-heger | 1949–1957 | 26-8-1928 | Blerick | 21-6-2004 | Venlo | geboorteplaats: tweede bron (nu alleen bidprentje); overlijdensplaats: tweede bron (nu alleen bidprentje); afwijking: geboortedatum: Wikipedia geeft 24-8-1928 |
| S047 | Frans Derix | frans-derix | 1963–1969 | 29-9-1942 | – | 4-7-2006 | – | overlijdensdatum: tweede bron (nu alleen Wikidata); afwijking: overlijdensdatum: voetbal.com geeft 1-7-2006 |
| S048 | Jean Thans | jean-thans | 1965–1968 | 26-9-1942 | – | 4-7-2006 | – | geboortedatum: tweede bron (nu alleen Wikipedia); overlijdensdatum: tweede bron (nu alleen Wikidata); afwijking: geboortedatum: Wikidata geeft 26-9-1943; geboortedatum: voetbal.com geeft 26-9-1943 |
| S049 | André Oostrom | andre-oostrom | 1977–1980 | 17-10-1952 | – | 23-8-2025 | – | geboortedatum: tweede bron (nu alleen voetbal.com); afwijking: geboortedatum: Wikidata geeft 17-10-1953; geboortedatum: Wikipedia geeft 17-10-1953 |
| S050 | Eddy Krieger | eddy-krieger | 1978-1979 | 16-12-1946 | – | 17-12-2019 | – | overlijdensdatum: tweede bron (nu alleen voetbal.com); afwijking: overlijdensdatum: Wikidata geeft 20-12-2019 |
| S051 | John Taihuttu | john-taihuttu | 1981–1986 | 8-11-1954 | – | 18-1-2016 | – | geboortedatum: tweede bron (nu alleen Wikipedia); overlijdensdatum: tweede bron (nu alleen voetbal.com); afwijking: geboortedatum: Wikidata geeft 18-11-1954; geboortedatum: voetbal.com geeft 18-11-1954; overlijdensdatum: Wikidata geeft 17-1-2016 |
| S052 | Maiky Fecunda | maiky-fecunda | 2013-2014 | 4-8-1995 | – | – | – | geboortedatum: tweede bron (nu alleen voetbal.com); afwijking: geboortedatum: Wikipedia geeft 10-2-1995 |
| S053 | Simon Janssen | simon-janssen | 2018–2025 | 25-9-2000 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia); afwijking: geboortedatum: Wikipedia geeft 20-8-2005 |
| S054 | Gijs Nass | gijs-nass | 1936–1962 | 8-12-1920 | Venlo | 14-5-2008 | Venlo | geboorteplaats: tweede bron (nu alleen bidprentje); overlijdensdatum: tweede bron (nu alleen Wikidata); overlijdensplaats: tweede bron (nu alleen bidprentje) |
| S055 | Jo Grothauzen | grothausen | 1940–1944 | 27-3-1919 | Venlo | 20-3-1996 | Venlo | geboortedatum: tweede bron (nu alleen bidprentje); geboorteplaats: tweede bron (nu alleen bidprentje); overlijdensdatum: tweede bron (nu alleen bidprentje); overlijdensplaats: tweede bron (nu alleen bidprentje) |
| S056 | Jeu Sijbers | jeu-sijbers | 1948–1955 | 27-10-1929 | – | 21-5-1984 | – | overlijdensdatum: tweede bron (nu alleen voetbal.com) |
| S057 | Piet Gubbels | piet-gubbels | 1952–1959 | 31-3-1921 | Tegelen | 17-4-1994 | Venlo | geboorteplaats: tweede bron (nu alleen bidprentje); overlijdensdatum: tweede bron (nu alleen voetbal.com); overlijdensplaats: tweede bron (nu alleen bidprentje) |
| S058 | Arend Koolen | arend-koolen | 1954-1955 | 25-5-1917 | – | 8-5-1996 | – | overlijdensdatum: tweede bron (nu alleen Wikidata) |
| S059 | Gerard van Tankeren | gerard-van-tankeren | 1954-1955 | 6-7-1938 | Venlo | 24-12-2006 | Venray | geboorteplaats: tweede bron (nu alleen bidprentje); overlijdensdatum: tweede bron (nu alleen Wikidata); overlijdensplaats: tweede bron (nu alleen bidprentje) |
| S060 | Gerrit Akkermans | gerrit-akkermans | 1954-1955 | 20-9-1930 | – | 6-11-1996 | – | overlijdensdatum: tweede bron (nu alleen Wikidata) |
| S061 | Gerrit Schencke | gerrit-schencke | 1954-1955 | 18-8-1926 | Breslau (nu Wrocław, Polen) | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S062 | Heini Schreurs | heini-schreurs | 1954-1955 | 30-9-1929 | Venlo | 21-8-2012 | Venlo | geboortedatum: tweede bron (nu alleen Wikipedia); geboorteplaats: tweede bron (nu alleen bidprentje); overlijdensdatum: tweede bron (nu alleen bidprentje); overlijdensplaats: tweede bron (nu alleen bidprentje) |
| S063 | Pierre Driessen | pierre-driessen | 1954-1955 | 24-1-1930 | Tegelen | 8-6-1996 | Venlo | geboortedatum: tweede bron (nu alleen Wikipedia); geboorteplaats: tweede bron (nu alleen bidprentje); overlijdensdatum: tweede bron (nu alleen bidprentje); overlijdensplaats: tweede bron (nu alleen bidprentje) |
| S064 | Pierre Faessen | pierre-faessen | 1954-1955 | 22-11-1932 | – | 1-1-2012 | – | geboortedatum: tweede bron (nu alleen Wikipedia); overlijdensdatum: tweede bron (nu alleen bidprentje) |
| S065 | Coy Koopal | coy-koopal | 1954–1956 | 22-7-1932 | – | 20-12-2003 | – | overlijdensdatum: tweede bron (nu alleen voetbal.com) |
| S066 | Hay Nijholt | hay-nijholt | 1954–1956 | 5-11-1931 | – | 16-3-2020 | – | overlijdensdatum: tweede bron (nu alleen Wikidata) |
| S067 | Hay Lamberts | hay-lamberts | 1954–1964 | 28-3-1934 | Venlo | 26-3-2001 | Venlo | geboorteplaats: tweede bron (nu alleen bidprentje); overlijdensplaats: tweede bron (nu alleen bidprentje) |
| S068 | Harrie Steegh | harrie-steegh | 1954–1966 | 26-2-1934 | Venlo | 4-8-1989 | Venlo | geboorteplaats: tweede bron (nu alleen bidprentje); overlijdensplaats: tweede bron (nu alleen bidprentje) |
| S069 | Boy Nijholt | boy-nijholt | 1954–1967 | 5-4-1934 | Venlo | 8-6-1999 | Venlo | geboorteplaats: tweede bron (nu alleen bidprentje); overlijdensdatum: tweede bron (nu alleen Wikidata); overlijdensplaats: tweede bron (nu alleen bidprentje) |
| S070 | Frans Swinkels | frans-swinkels | 1954–1969 | 2-11-1931 | Tegelen | 3-5-1994 | Tegelen | geboorteplaats: tweede bron (nu alleen bidprentje); overlijdensplaats: tweede bron (nu alleen bidprentje) |
| S071 | Jos Theuws | jozef-theuws | 1955–1961 | 15-12-1934 | Blerick | 4-5-2006 | Venlo | overlijdensdatum: tweede bron (nu alleen voetbal.com) |
| S072 | Hans Sleven | hans-sleven | 1955–1967 | 6-11-1936 | – | 1-2-2023 | – | overlijdensdatum: tweede bron (nu alleen Wikidata) |
| S073 | Faas Wilkes | faas-wilkes | 1956–1958 | 13-10-1923 | – | 15-8-2006 | – | overlijdensdatum: tweede bron (nu alleen Wikidata) |
| S074 | Leo Snijders | leo-snijders | 1956–1958 | 25-12-1936 | – | 26-7-2018 | – | overlijdensdatum: tweede bron (nu alleen voetbal.com) |
| S075 | Frans de Bruin | frans-de-bruin | 1956–1965 | 29-9-1937 | – | 14-10-2008 | – | overlijdensdatum: tweede bron (nu alleen voetbal.com) |
| S076 | Jan van der Meij | jan-van-der-meij | 1956–1965 | 8-2-1937 | Venlo | 2-4-2002 | Venlo | geboorteplaats: tweede bron (nu alleen bidprentje); overlijdensplaats: tweede bron (nu alleen bidprentje) |
| S077 | Jan Seelen | jan-seelen | 1957-1958 | 7-10-1938 | Venlo | 2-10-2019 | Venlo | geboorteplaats: tweede bron (nu alleen bidprentje); overlijdensplaats: tweede bron (nu alleen bidprentje) |
| S078 | Sveinung Aarnseth | sveinung-aarnseth | 1957-1958 | 15-5-1933 | – | 9-3-2019 | – | overlijdensdatum: tweede bron (nu alleen voetbal.com) |
| S079 | Ludwig Zorgvliet | ludwig-zorgvliet | 1957–1959 | 2-6-1938 | – | 12-2-1997 | – | overlijdensdatum: tweede bron (nu alleen voetbal.com) |
| S080 | Willy Erkens | willy-erkens | 1957–1962 | 2-9-1935 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |

### Ronde S3: S081 t/m S120

| ID | Naam | Persoons-ID | Bij VVV | Geboren | Geboorteplaats | Overleden | Overlijdensplaats | Wat ontbreekt |
|---|---|---|---|---|---|---|---|---|
| S081 | Graham Edwards | graham-edwards | 1959–1961 | 21-7-1936 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S082 | Cor de Meulemeester | cor-de-meulemeester | 1959–1965 | 25-8-1936 | – | 7-3-2018 | – | geboortedatum: tweede bron (nu alleen Wikipedia); overlijdensdatum: tweede bron (nu alleen Wikipedia) |
| S083 | André Orval | andre-orval | 1959–1972 | 4-8-1940 | – | 11-11-2021 | – | overlijdensdatum: tweede bron (nu alleen Wikidata) |
| S084 | Victor Janssen | victor-janssen | 1960–1962 | 9-10-1938 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S085 | Dieter Janssen | dieter-janssen | 1961-1962 | 26-11-1938 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S086 | Harrij Duda | harrij-duda | 1961-1962 | 21-3-1938 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S087 | Jan Teeuwen | jan-teeuwen | 1961–1963 | 25-1-1937 | – | 17-4-2026 | – | geboortedatum: tweede bron (nu alleen Wikipedia); overlijdensdatum: tweede bron (nu alleen Wikipedia) |
| S088 | Harry Crompvoets | harry-crompvoets | 1961–1966 | 14-10-1940 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S089 | Piet Schroemges | piet-schroemges | 1961–1974 | 15-7-1939 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S090 | Evert Lafaire | evert-lafaire | 1962-1963 | 26-1-1941 | – | 7-4-2023 | – | overlijdensdatum: tweede bron (nu alleen voetbal.com) |
| S091 | Herman Geraats | herman-geraats | 1962-1963 | 3-3-1934 | – | 12-10-2013 | – | overlijdensdatum: tweede bron (nu alleen Wikidata) |
| S092 | Frans Koppers | frans-koppers | 1962–1964 | 28-4-1941 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S093 | Jac Verheijden | jac-verheijden | 1962–1965 | 10-9-1941 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S094 | Wiel van Elderen | wiel-van-elderen | 1962–1965 | 16-4-1942 | – | 3-4-2026 | – | overlijdensdatum: tweede bron (nu alleen voetbal.com) |
| S095 | Arie de Oude | arie-de-oude | 1963-1964 | 23-7-1933 | – | 8-1-2014 | – | overlijdensdatum: tweede bron (nu alleen voetbal.com) |
| S096 | Geert Valentijn | geert-valentijn | 1963-1964 | 22-5-1944 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S097 | Hans Göbbels | hans-gobbels | 1963-1964 | 7-3-1936 | – | 12-9-2018 | – | overlijdensdatum: tweede bron (nu alleen Wikidata) |
| S098 | Jac Cordang | jac-cordang | 1963-1964 | 10-9-1941 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S099 | Pierre Brueren | pierre-brueren | 1963–1965 | 20-3-1940 | – | 18-7-2020 | – | overlijdensdatum: tweede bron (nu alleen voetbal.com) |
| S100 | Dick Schenkel | dick-schenkel | 1963–1966 | 27-7-1933 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S101 | Don Burhenne | don-burhenne | 1963–1973 | 20-3-1946 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S102 | Rudie Driessen | rudie-driessen | 1964-1965 | 27-11-1944 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S103 | Wim Nabben | wim-nabben | 1964-1965 | 12-6-1943 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S104 | Karel Faasen | karel-faasen | 1964–1966 | 13-11-1937 | Maasbree | 20-1-1997 | Venlo | geboorteplaats: tweede bron (nu alleen bidprentje); overlijdensdatum: tweede bron (nu alleen Wikidata); overlijdensplaats: tweede bron (nu alleen bidprentje) |
| S105 | Huub Vercoulen | huub-vercoulen | 1964–1977 | 22-1-1944 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S106 | Jan Verbong | jan-verbong | 1964–1977 | 27-7-1946 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S107 | Jan Gitmans | jan-gitmans | 1965-1966 | 5-5-1940 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S108 | Ton Korsten | ton-korsten | 1965-1966 | 20-11-1946 | – | 24-7-1979 | – | overlijdensdatum: tweede bron (nu alleen Wikidata) |
| S109 | Hay Gaal | hay-gaal | 1965–1967 | 17-1-1947 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S110 | Mat van Tienen | mat-van-tienen | 1966–1968 | 5-8-1944 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S111 | Ger Deenen | ger-deenen | 1966–1969 | 6-9-1946 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S112 | Jo Pepels | jo-pepels | 1966–1969 | 1-9-1943 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S113 | Leo Raats | leo-raats | 1966–1969 | 12-8-1944 | – | 16-1-1969 | – | overlijdensdatum: tweede bron (nu alleen voetbal.com) |
| S114 | Sef Horsels | sef-horsels | 1966–1969 | 7-2-1944 | – | 12-11-2021 | – | geboortedatum: tweede bron (nu alleen Wikipedia); overlijdensdatum: tweede bron (nu alleen Wikipedia) |
| S115 | Huub Keijbets | huub-keijbets | 1967-1968 | 4-5-1940 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S116 | Karel Zwiggelaar | karel-zwiggelaar | 1967-1968 | 19-2-1948 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S117 | Leon Segers | leon-segers | 1967-1968 | 12-11-1938 | – | 10-10-2014 | – | geboortedatum: tweede bron (nu alleen Wikipedia); overlijdensdatum: tweede bron (nu alleen Wikipedia) |
| S118 | Piet Kowcz | piet-kowcz | 1967–1969 | 6-11-1948 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S119 | Ton van Elst | ton-van-elst | 1967–1969 | 2-12-1939 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S120 | Wiel Rouleaux | wiel-rouleaux | 1967–1971 | 3-2-1950 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |

### Ronde S4: S121 t/m S160

| ID | Naam | Persoons-ID | Bij VVV | Geboren | Geboorteplaats | Overleden | Overlijdensplaats | Wat ontbreekt |
|---|---|---|---|---|---|---|---|---|
| S121 | Wim Weijs | wim-weijs | 1968-1969 | 2-2-1943 | – | 16-8-2013 | – | overlijdensdatum: tweede bron (nu alleen voetbal.com) |
| S122 | Ed Derix | ed-derix | 1968–1970 | 24-12-1945 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S123 | Piet Kooiman | piet-kooiman | 1968–1971 | 24-8-1948 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S124 | Huub Schuurs | huub-schuurs | 1968–1976 | 15-1-1947 | Venlo | 31-7-1996 | Venlo | geboorteplaats: tweede bron (nu alleen bidprentje); overlijdensplaats: tweede bron (nu alleen bidprentje) |
| S125 | Leo Steegs | leo-steegs | 1969-1970 | 1-4-1950 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S126 | Leo Vervoort | leo-vervoort | 1969-1970 | 21-4-1950 | – | 21-12-2025 | – | overlijdensdatum: tweede bron (nu alleen voetbal.com) |
| S127 | Harald Stoter | harald-stoter | 1969–1972 | 12-12-1940 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S128 | Jac Weeres | jac-weeres | 1969–1973 | 11-8-1949 | – | 9-5-2013 | – | overlijdensdatum: tweede bron (nu alleen voetbal.com) |
| S129 | Jos Simons | jos-simons | 1969–1973 | 25-6-1947 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S130 | Mat Teeuwen | mat-teeuwen | 1969–1973 | 23-11-1945 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S131 | Ves Jacobs | ves-jacobs | 1969–1973 | 12-7-1945 | – | 23-2-2023 | – | geboortedatum: tweede bron (nu alleen Wikipedia); overlijdensdatum: tweede bron (nu alleen Wikipedia) |
| S132 | Jacques Hermans | jacques-hermans | 1969–1979 | 16-7-1945 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S133 | Hay Holthuijsen | hay-holthuijsen | 1970-1971 | 23-3-1946 | – | 26-1-2023 | – | geboortedatum: tweede bron (nu alleen Wikipedia); overlijdensdatum: tweede bron (nu alleen Wikipedia) |
| S134 | Jan Erdkamp | jan-erdkamp | 1970-1971 | 29-11-1947 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S135 | Piet Vossen | piet-vossen | 1970-1971 | 26-12-1947 | – | 8-1-2021 | – | geboortedatum: tweede bron (nu alleen Wikipedia); overlijdensdatum: tweede bron (nu alleen Wikipedia) |
| S136 | Joop Hendricks | joop-hendricks | 1970–1974 | 16-3-1946 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S137 | Wiel Smets | wiel-smets | 1970–1974 | 27-7-1950 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S138 | Wim Janssen | wim-janssen | 1970–1974 | 18-10-1948 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S139 | Piet Pala | piet-pala | 1970–1980 | 4-10-1950 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S140 | Boy Politiek | boy-politiek | 1971-1972 | 15-5-1949 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S141 | Rini van den Bergh | rini-van-den-bergh | 1971-1972 | 7-7-1948 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S142 | Sjef Blatter | sjef-blatter | 1971-1972 | 4-4-1946 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S143 | Henk Rayer | henk-rayer | 1971–1973 | 30-10-1949 | – | 8-9-2013 | – | overlijdensdatum: tweede bron (nu alleen Wikidata) |
| S144 | Wim Verhoeven | wim-verhoeven | 1971–1973 | 18-5-1944 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S145 | Dick Hoogendorp | dick-hoogendorp | 1972-1973 | 24-1-1949 | – | 11-9-2016 | – | geboortedatum: tweede bron (nu alleen Wikipedia); overlijdensdatum: tweede bron (nu alleen Wikipedia) |
| S146 | Hans Pelzer | hans-pelzer | 1972-1973 | 30-7-1953 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S147 | Hay Hendrickx | hay-hendrickx | 1972–1974 | 29-1-1949 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S148 | Gerrit van Tilburg | gerrit-van-tilburg | 1972–1975 | 25-8-1941 | – | 6-3-2026 | – | overlijdensdatum: tweede bron (nu alleen voetbal.com) |
| S149 | Hans Mulder | hans-mulder | 1972–1975 | 28-5-1954 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S150 | Jacques Ewalts | jacques-ewalts | 1972–1975 | 5-9-1951 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S151 | Gerrit Kramer | gerrit-kramer | 1972–1977 | 20-7-1945 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S152 | Kees Jansen | kees-jansen | 1973–1976 | 9-1-1952 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S153 | Marty van den Tillaar | marty-van-den-tillaar | 1973–1977 | 6-4-1951 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S154 | Albert van der Weide | albert-van-der-weide | 1973–1979 | 1-3-1949 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S155 | Lorenz Hilkes | lorenz-hilkes | 1973–1979 | 31-8-1950 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S156 | Huub Boots | huub-boots | 1974-1975 | 12-11-1953 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S157 | Klaus Berkigt | klaus-berkigt | 1974-1975 | 27-8-1956 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S158 | Piet Driessen | piet-driessen | 1974-1975 | 1-6-1950 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S159 | Rob van Soest | rob-van-soest | 1974-1975 | 14-5-1957 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S160 | Eddy Beckers | eddy-beckers | 1974–1976 | 26-9-1954 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |

### Ronde S5: S161 t/m S200

| ID | Naam | Persoons-ID | Bij VVV | Geboren | Geboorteplaats | Overleden | Overlijdensplaats | Wat ontbreekt |
|---|---|---|---|---|---|---|---|---|
| S161 | Eddy Sobczak | eddy-sobczak | 1974–1981 | 19-5-1947 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S162 | Henk Verheezen | henk-verheezen | 1975-1976 | 26-8-1954 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S163 | Jos Klingen | jos-klingen | 1975–1977 | 24-5-1947 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S164 | Leo Cordang | leo-cordang | 1975–1977 | 6-4-1955 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S165 | Harrie Schreurs | harrie-schreurs | 1975–1981 | 31-12-1954 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S166 | Stefan Kurcinac | stefan-kurcinac | 1975–1981 | 4-4-1948 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S167 | Ger van Rosmalen | ger-van-rosmalen | 1975–1988 | 12-3-1955 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S168 | Hennie Ardesch | hennie-ardesch | 1976-1977 | 29-10-1943 | – | 26-11-2019 | – | overlijdensdatum: tweede bron (nu alleen Wikidata) |
| S169 | Gerrie de Jonge | gerrie-de-jonge | 1976–1978 | 13-6-1948 | – | 31-5-2026 | – | overlijdensdatum: tweede bron (nu alleen voetbal.com) |
| S170 | Rob Monnee | rob-monnee | 1976–1978 | 4-1-1955 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S171 | Dick Advocaat | dick-advocaat | 1976–1979 | 27-9-1947 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S172 | Kurt Rettkowski | kurt-rettkowski | 1976–1979 | 23-1-1949 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S173 | Jochen Vieten | jochen-vieten | 1976–1980 | 28-8-1952 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S174 | Tom Tullemans | tom-tullemans | 1976–1981 | 13-5-1958 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S175 | Twan Hol | t-hol | 1977-1978 | 5-12-1958 | Venlo | – | – | geboortedatum: tweede bron (nu alleen Wikipedia); geboorteplaats: tweede bron (nu alleen Wikipedia) |
| S176 | Harrie Wolter | harrie-wolter | 1977–1979 | 16-12-1955 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S177 | Ton Gubbels | ton-gubbels | 1977–1979 | 14-1-1959 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S178 | Huib Janssen | huib-janssen | 1977–1980 | 4-11-1958 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S179 | Peter Franken | peter-franken | 1977–1980 | 27-12-1949 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S180 | Willy Bothmer | willy-bothmer | 1977–1983 | 22-11-1958 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S181 | Henk Janssen | henk-janssen | 1977–1985 | 23-5-1957 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S182 | Mat Bours | mat-bours | 1977–1985 | 2-3-1959 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S183 | Frans Nijssen | frans-nijssen | 1977–1990 | 18-1-1959 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S184 | Antoon Honings | antoon-honings | 1978-1979 | 5-11-1944 | – | 15-5-2024 | – | geboortedatum: tweede bron (nu alleen Wikipedia); overlijdensdatum: tweede bron (nu alleen Wikipedia) |
| S185 | Cees van den Boogaart | cees-van-den-boogaart | 1978-1979 | 15-9-1958 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S186 | Hans Leushuis | hans-leushuis | 1978-1979 | 11-8-1950 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S187 | Stanley Bish | stanley-bish | 1978–1981 | 24-5-1951 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S188 | Izac Nunumete | izac-nunumete | 1978–1983 | 19-1-1958 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S189 | Jo Levels | jo-levels | 1978–1983 | 15-8-1960 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S190 | Hans Coort | hans-coort | 1978–1987 | 15-9-1956 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S191 | Sef Kersten | sef-kersten | 1979-1980 | 15-11-1957 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S192 | Klaus Zedler | klaus-zedler | 1979–1981 | 23-4-1952 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S193 | Mario Verlijsdonk | mario-verlijsdonk | 1979–1986 | 29-7-1958 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S194 | Geert Wijers | geert-wijers | 1980-1981 | 19-11-1961 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S195 | Jos Strijkers | jos-strijkers | 1980-1981 | 1-4-1961 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S196 | Louis Burhenne | louis-burhenne | 1980-1981 | 31-1-1953 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S197 | Hans Billekens | hans-billekens | 1980–1982 | 3-12-1959 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S198 | Hans Mewiss | hans-mewiss | 1980–1982 | 8-9-1961 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S199 | Glenn Goulding | glenn-goulding | 1980–1983 | 27-3-1962 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S200 | Heinz Mostert | heinz-mostert | 1980–1983 | 29-8-1949 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |

### Ronde S6: S201 t/m S240

| ID | Naam | Persoons-ID | Bij VVV | Geboren | Geboorteplaats | Overleden | Overlijdensplaats | Wat ontbreekt |
|---|---|---|---|---|---|---|---|---|
| S201 | Peter Ressel | peter-ressel | 1980–1984 | 4-12-1945 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S202 | Jos Luhukay | jos-luhukay | 1980–1989 | 13-6-1963 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S203 | Gerrit Vooys | gerrit-vooys | 1981–1984 | 11-10-1947 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S204 | Gé de Renett | ge-de-renett | 1981–1984 | 4-7-1963 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S205 | Jos Rutten | jos-rutten | 1981–1993 | 11-11-1962 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S206 | Peter van den Bergh | peter-van-den-bergh | 1982–1984 | 30-8-1963 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S207 | John Versleeuwen | john-versleeuwen | 1982–1986 | 4-8-1963 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S208 | Stan Valckx | stan-valckx | 1982–1988 | 20-10-1963 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S209 | Frank Verbeek | frank-verbeek | 1982–1992 | 18-10-1964 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S210 | Andreas Brandts | andreas-brandts | 1983-1984 | 9-4-1962 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S211 | Jan Artz | jan-artz | 1983-1984 | 10-7-1957 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S212 | Piet Hogenhout | piet-hogenhout | 1983-1984 | 1-11-1963 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S213 | Robert Cox | robert-cox | 1983-1984 | 13-7-1958 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S214 | Ivo Dahlmans | ivo-dahlmans | 1983–1985 | 9-1-1964 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S215 | Remy Reynierse | remy-reynierse | 1983–1990 | 18-6-1961 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S216 | John Roox | john-roox | 1983–2002 | 28-2-1961 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S217 | Hans Smulders | hans-smulders | 1984-1985 | 27-4-1964 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S218 | Harrie Winkelmolen | harrie-winkelmolen | 1984-1985 | 23-10-1964 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S219 | Jack Lenssen | jack-lenssen | 1984-1985 | 7-4-1961 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S220 | Willy van de Beek | willy-van-de-beek | 1984-1985 | 13-4-1965 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S221 | Wim Moorman | wim-moorman | 1984-1985 | 17-2-1965 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S222 | Jos van Aerts | jos-van-aerts | 1984–1991 | 29-5-1963 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S223 | Peter Corbijn | peter-corbijn | 1985–1987 | 15-12-1964 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S224 | Raymond Libregts | raymond-libregts | 1985–1988 | 25-12-1964 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S225 | Chris Burhenne | chris-burhenne | 1985–1989 | 5-6-1968 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S226 | Eric de Krijger | eric-de-krijger | 1986-1987 | 22-12-1966 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S227 | Frank Berghuis | frank-berghuis | 1986–1988 | 2-5-1967 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S228 | John Lammers | john-lammers | 1986–1988 | 11-12-1963 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S229 | Bert Verhagen | bert-verhagen | 1986–1989 | 8-11-1966 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S230 | Marc Korsten | marc-korsten | 1986–1991 | 9-9-1968 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S231 | Guy François | guy-francois | 1987-1988 | 27-7-1957 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S232 | René Eijer | rene-eijer | 1987–1989 | 1-1-1963 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S233 | Juno Verberne | juno-verberne | 1987–1996 | 14-9-1968 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S234 | Danny Hoekman | danny-hoekman | 1988-1989 | 21-9-1964 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S235 | Gerrie Slagboom | gerrie-slagboom | 1988-1989 | 26-9-1964 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S236 | Harry van den Ham | harry-van-den-ham | 1988-1989 | 16-8-1954 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S237 | Hugo Lenkens | hugo-lenkens | 1988–1990 | 19-1-1970 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S238 | Marcel Peters | marcel-peters | 1988–1990 | 24-7-1966 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S239 | Rob Rijnink | rob-rijnink | 1988–1990 | 2-10-1965 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S240 | Rik Laurs | rik-laurs | 1988–1991 | 2-11-1963 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |

### Ronde S7: S241 t/m S280

| ID | Naam | Persoons-ID | Bij VVV | Geboren | Geboorteplaats | Overleden | Overlijdensplaats | Wat ontbreekt |
|---|---|---|---|---|---|---|---|---|
| S241 | Jack Weerts | jack-weerts | 1988–1992 | 22-11-1969 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S242 | Harold Derix | harold-derix | 1988–1995 | 17-4-1970 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S243 | Jay Driessen | jay-driessen | 1988–1995 | 4-8-1969 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S244 | Maurice Graef | maurice-graef | 1988–2002 | 22-8-1969 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S245 | Earnest Stewart | earnest-stewart | 1988–2005 | 28-3-1969 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S246 | Frank van Straalen | frank-van-straalen | 1989-1990 | 23-1-1964 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S247 | Jean-Pierre Pas | jean-pierre-pas | 1989-1990 | 7-8-1968 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S248 | John Wolter | john-wolter | 1989-1990 | 24-8-1968 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S249 | Jos Hermkes | jos-hermkes | 1989-1990 | 23-8-1966 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S250 | Toine van Mierlo | toine-van-mierlo | 1989-1990 | 24-8-1957 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S251 | Ruud Bovee | ruud-bovee | 1989–1991 | 25-1-1970 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S252 | Roger Polman | roger-polman | 1989–1996 | 28-12-1967 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S253 | Maurice Rayer | maurice-rayer | 1989–2000 | 15-9-1972 | – | 13-7-2025 | – | overlijdensdatum: tweede bron (nu alleen voetbal.com) |
| S254 | Paul Janssen | paul-janssen | 1990-1991 | 25-3-1970 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S255 | Eric Orie | eric-orie | 1990–1992 | 25-1-1968 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S256 | Erwin Vanderbroeck | erwin-vanderbroeck | 1990–1992 | 21-3-1968 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S257 | Niels Gerestein | niels-gerestein | 1990–1992 | 11-2-1971 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S258 | Stefan Venetiaan | stefan-venetiaan | 1990–1992 | 23-10-1964 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S259 | Mart Minten | mart-minten | 1990–1993 | 5-7-1961 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S260 | Saeed Janfada | saeed-janfada | 1990–1995 | 21-3-1964 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S261 | Werner Smits | werner-smits | 1990–2000 | 26-4-1971 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S262 | Gert Custers | gert-custers | 1991-1992 | 1-9-1970 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S263 | Michel Haan | michel-haan | 1991-1992 | 2-4-1967 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S264 | Michel Langerak | michel-langerak | 1991-1992 | 8-7-1968 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S265 | Rob van der Kaay | rob-van-der-kaay | 1991-1992 | 10-7-1966 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S266 | Tijjani Babangida | tijjani-babangida | 1991–1993 | 25-9-1973 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S267 | Pieter van Leenders | pieter-van-leenders | 1991–1994 | 10-12-1966 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S268 | Bert Spee | bert-spee | 1991–1995 | 14-9-1966 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S269 | Eric Teeuwen | eric-teeuwen | 1991–1995 | 6-4-1972 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S270 | Geert Braem | geert-braem | 1991–1995 | 15-3-1970 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S271 | Ludo Doensen | ludo-doensen | 1992-1993 | 11-4-1974 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S272 | Marcel van 't Hek | marcel-van-t-hek | 1992-1993 | 11-5-1973 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S273 | Mario Piqué | mario-pique | 1992-1993 | 10-10-1966 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S274 | Louis Laros | louis-laros | 1992–1994 | 12-3-1973 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S275 | Carlos Hasselbaink | carlos-hasselbaink | 1993-1994 | 13-12-1968 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S276 | Hans Vincent | hans-vincent | 1993-1994 | 24-4-1962 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S277 | Jos Smits | jos-smits | 1993-1994 | 4-7-1955 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S278 | Micky Oestreich | micky-oestreich | 1993-1994 | 21-8-1969 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S279 | Remco Torken | remco-torken | 1993-1994 | 3-1-1972 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S280 | Erwin Wolter | erwin-wolter | 1993–1995 | 12-4-1973 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |

### Ronde S8: S281 t/m S320

| ID | Naam | Persoons-ID | Bij VVV | Geboren | Geboorteplaats | Overleden | Overlijdensplaats | Wat ontbreekt |
|---|---|---|---|---|---|---|---|---|
| S281 | Jaap Geurtjens | jaap-geurtjens | 1993–1996 | 9-8-1974 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S282 | Nico van der Meer | nico-van-der-meer | 1993–1998 | 8-2-1972 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S283 | Alfred Knippenberg | alfred-knippenberg | 1994-1995 | 27-8-1969 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S284 | Cedric Ihalauw | cedric-ihalauw | 1994-1995 | 11-12-1971 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S285 | Dennis van der Zwan | dennis-van-der-zwan | 1994-1995 | 8-11-1975 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S286 | Ivo Cattenstart | ivo-cattenstart | 1994-1995 | 27-9-1973 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S287 | Marco de Laat | marco-de-laat | 1994-1995 | 28-10-1972 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S288 | René Trost | rene-trost | 1994-1995 | 31-1-1965 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S289 | Rob Jilisen | rob-jilisen | 1994-1995 | 2-12-1975 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S290 | Gerald Sibon | gerald-sibon | 1994–1996 | 19-4-1974 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S291 | Pascal Boer | pascal-boer | 1994–1996 | 18-8-1976 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S292 | Bob Janssen | bob-janssen | 1994–1997 | 15-9-1976 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S293 | Dogan Corneille | dogan-corneille | 1994–1999 | 28-2-1974 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S294 | Maurice Koenen | maurice-koenen | 1994–1999 | 4-10-1974 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S295 | Pol van Boekel | pol-van-boekel | 1994–2000 | 19-9-1975 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S296 | Wim Jacobs | wim-jacobs | 1994–2001 | 5-9-1964 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S297 | Dennis te Braak | dennis-te-braak | 1995-1996 | 27-5-1973 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S298 | Koen Berkers | koen-berkers | 1995-1996 | 24-3-1977 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S299 | René Ponk | rene-ponk | 1995-1996 | 21-10-1971 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S300 | Mendel Witzenhausen | mendel-witzenhausen | 1995–1997 | 3-1-1976 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S301 | Menno van Appelen | menno-van-appelen | 1995–1997 | 20-1-1974 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S302 | Willem Peeters | willem-peeters | 1995–1998 | 24-2-1977 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S303 | Winston Bakboord | winston-bakboord | 1995–1998 | 24-12-1971 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S304 | Michael Evans | michael-evans | 1995–2001 | 21-7-1976 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S305 | Edgar van der Roer | edgar-van-der-roer | 1996-1997 | 17-3-1972 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S306 | John de Wolf | john-de-wolf | 1996-1997 | 10-12-1962 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S307 | Joost Volmer | joost-volmer | 1996-1997 | 7-3-1974 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S308 | Frank Kooiman | frank-kooiman | 1996–1998 | 13-1-1970 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S309 | Milko Pieren | milko-pieren | 1996–1999 | 30-1-1971 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S310 | Remco Schol | remco-schol | 1996–1999 | 14-1-1973 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S311 | Maurice Hofman | maurice-hofman | 1996–2000 | 19-1-1971 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S312 | Benito Kemble | benito-kemble | 1997-1998 | 27-8-1968 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S313 | Edward Linskens | edward-linskens | 1997-1998 | 6-11-1968 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S314 | Erik Makaay | erik-makaay | 1997-1998 | 12-6-1977 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S315 | Roël Liefden | roel-liefden | 1997-1998 | 19-2-1967 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S316 | Kevin Keunen | kevin-keunen | 1997–1999 | 22-9-1978 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S317 | Samir Amari | samir-amari | 1997–1999 | 19-1-1980 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S318 | Lennart Nederkoorn | lennart-nederkoorn | 1997–2000 | 23-10-1975 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S319 | Ian Wimmer | ian-wimmer | 1998-1999 | 11-8-1977 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S320 | Rick van de Stelt | rick-van-de-stelt | 1998-1999 | 12-9-1979 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |

### Ronde S9: S321 t/m S360

| ID | Naam | Persoons-ID | Bij VVV | Geboren | Geboorteplaats | Overleden | Overlijdensplaats | Wat ontbreekt |
|---|---|---|---|---|---|---|---|---|
| S321 | Rob Zegers | rob-zegers | 1998–2003 | 27-9-1979 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S322 | Rein Baart | rein-baart | 1998–2007 | 13-4-1972 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S323 | Edwin Linssen | edwin-linssen | 1998–2008 | 28-8-1980 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S324 | Fatih Sonkaya | fatih-sonkaya | 1999-2000 | 1-7-1981 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S325 | Gerrie Schaap | gerrie-schaap | 1999-2000 | 9-11-1964 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S326 | Niermel Ramkhelawan | niermel-ramkhelawan | 1999-2000 | 6-8-1977 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S327 | Jan Martens | jan-martens | 1999–2001 | 18-9-1969 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S328 | Niki Leferink | niki-leferink | 1999–2001 | 12-2-1976 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S329 | Boy Seijkens | boy-seijkens | 1999–2002 | 9-11-1981 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S330 | Dries Driessen | dries-driessen | 1999–2002 | 28-8-1981 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S331 | Dave Joosten | dave-joosten | 1999–2003 | 18-10-1980 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S332 | Ruud Verhappen | ruud-verhappen | 1999–2003 | 18-10-1982 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S333 | Bernard Hofstede | bernard-hofstede | 1999–2005 | 22-9-1980 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S334 | Sjors Verdellen | sjors-verdellen | 1999–2010 | 29-11-1981 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S335 | Chima Onyeike | chima-onyeike | 2000-2001 | 21-6-1975 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S336 | Stephan 't Hart | stephan-t-hart | 2000-2001 | 10-12-1970 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S337 | Theo Migchelsen | theo-migchelsen | 2000-2001 | 13-12-1969 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S338 | Jeroen van Moorsel | jeroen-van-moorsel | 2000–2002 | 16-12-1979 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S339 | Krist Porte | krist-porte | 2000–2002 | 7-9-1968 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S340 | Maarten van Elst | maarten-van-elst | 2000–2002 | 15-10-1980 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S341 | Nick Hoekstra | nick-hoekstra | 2000–2002 | 12-8-1981 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S342 | Oswald Snip | oswald-snip | 2000–2002 | 9-8-1971 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S343 | Roy Grootaert | roy-grootaert | 2000–2003 | 27-12-1977 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S344 | Bas Jacobs | bas-jacobs | 2000–2007 | 2-10-1979 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S345 | Paul Jans | paul-jans | 2000–2008 | 5-8-1981 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S346 | Remco Evers | remco-evers | 2001-2002 | 15-12-1974 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S347 | Ruud Kool | ruud-kool | 2001-2002 | 1-11-1966 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S348 | Tom Timmermans | tom-timmermans | 2001–2005 | 7-8-1983 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S349 | Tom van Bergen | tom-van-bergen | 2001–2005 | 9-9-1981 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S350 | Ardon de Waard | ardon-de-waard | 2002-2003 | 2-3-1977 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S351 | Ben Mbemba | ben-mbemba | 2002-2003 | 6-8-1982 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S352 | Christophe Geebelen | christophe-geebelen | 2002-2003 | 12-3-1978 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S353 | Koen Wins | koen-wins | 2002-2003 | 26-3-1978 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S354 | Marc Eberle | marc-eberle | 2002-2003 | 3-6-1980 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S355 | Nico Leijsten | nico-leijsten | 2002-2003 | 1-5-1982 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S356 | Kevin Begois | kevin-begois | 2002–2011 | 13-5-1982 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S357 | Ken Leemans | ken-leemans | 2002–2012 | 5-1-1983 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S358 | Marcel Meeuwis | marcel-meeuwis | 2002–2013 | 31-10-1980 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S359 | Dirk van Osch | dirk-van-osch | 2003-2004 | 16-1-1983 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S360 | Erik Stock | erik-stock | 2003-2004 | 10-5-1971 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |

### Ronde S10: S361 t/m S400

| ID | Naam | Persoons-ID | Bij VVV | Geboren | Geboorteplaats | Overleden | Overlijdensplaats | Wat ontbreekt |
|---|---|---|---|---|---|---|---|---|
| S361 | Gijs Cales | gijs-cales | 2003-2004 | 3-7-1977 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S362 | Humphrey Rudge | humphrey-rudge | 2003-2004 | 15-8-1977 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S363 | Luc Joordens | luc-joordens | 2003-2004 | 23-6-1983 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S364 | Arno Arts | arno-arts | 2003–2005 | 26-6-1969 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S365 | Bas Wijnen | bas-wijnen | 2003–2005 | 19-11-1980 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S366 | Djimmie van Putten | djimmie-van-putten | 2003–2005 | 18-5-1984 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S367 | John van Loenhout | john-van-loenhout | 2003–2005 | 24-4-1977 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S368 | Robert Loontjens | robert-loontjens | 2003–2005 | 24-8-1972 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S369 | Niels Fleuren | niels-fleuren | 2003–2016 | 1-11-1986 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S370 | Hamza Samari | hamza-samari | 2004-2005 | 5-10-1982 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S371 | Luwamo Garcia | luwamo-garcia | 2004–2006 | 1-5-1985 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S372 | Mohammed Allach | mohammed-allach | 2004–2006 | 20-9-1973 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S373 | Rik Platvoet | rik-platvoet | 2004–2007 | 6-8-1975 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S374 | Willem Janssen | willem-janssen | 2004–2007 | 4-7-1986 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S375 | Frank van Kouwen | frank-van-kouwen | 2004–2011 | 2-7-1980 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S376 | Cor Varkevisser | cor-varkevisser | 2005–2007 | 14-5-1982 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S377 | Dirk-Jan Derksen | dirk-jan-derksen | 2005–2007 | 17-6-1972 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S378 | Frank Broers | frank-broers | 2005–2007 | 29-8-1977 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S379 | Luizinho | luizinho | 2005–2007 | 21-12-1982 | Rio de Janeiro | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S380 | Robin Janssen | robin-janssen | 2005–2007 | 14-2-1987 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S381 | Karim Soltani | karim-soltani | 2005–2008 | 29-8-1984 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S382 | Leon Kantelberg | leon-kantelberg | 2005–2009 | 15-7-1978 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S383 | Ekrem Kahya | ekrem-kahya | 2006–2008 | 9-2-1978 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S384 | Peter Reekers | peter-reekers | 2006–2009 | 2-6-1981 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S385 | Robert Willemse | robert-willemse | 2006–2009 | 10-1-1989 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S386 | Rachid Ofrany | rachid-ofrany | 2006–2011 | 17-1-1987 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S387 | Ferry de Regt | ferry-de-regt | 2006–2012 | 29-8-1988 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S388 | Jason Oost | jason-oost | 2007-2008 | 10-10-1982 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S389 | Nordin Amrabat | nordin-amrabat | 2007-2008 | 31-3-1987 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S390 | Peter Jungschläger | peter-jungschlager | 2007-2008 | 22-5-1984 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S391 | Raymond van Driel | raymond-van-driel | 2007-2008 | 28-7-1983 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S392 | Siebe Blondelle | siebe-blondelle | 2007-2008 | 20-4-1986 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S393 | Mike Mampuya | mike-mampuya | 2007–2009 | 17-1-1983 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S394 | Samir El Gaaouiri | samir-el-gaaouiri | 2007–2009 | 28-5-1984 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S395 | Adil Auassar | adil-auassar | 2007–2010 | 6-10-1986 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S396 | Keisuke Honda | keisuke-honda | 2007–2010 | 13-6-1986 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S397 | Sandro Calabro | sandro-calabro | 2007–2010 | 11-4-1983 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S398 | Michael Timisela | michael-timisela | 2007–2012 | 5-5-1986 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S399 | Danny Wintjens | danny-wintjens | 2007–2015 | 30-9-1983 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S400 | Kevin van Dessel | kevin-van-dessel | 2008–2010 | 9-4-1979 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |

### Ronde S11: S401 t/m S440

| ID | Naam | Persoons-ID | Bij VVV | Geboren | Geboorteplaats | Overleden | Overlijdensplaats | Wat ontbreekt |
|---|---|---|---|---|---|---|---|---|
| S401 | Ruben Schaken | ruben-schaken | 2008–2010 | 3-4-1982 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S402 | Rick Verbeek | rick-verbeek | 2008–2012 | 14-12-1988 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S403 | Soufiane Dadda | soufiane-dadda | 2008–2012 | 18-6-1990 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S404 | Quin Kruijsen | quin-kruijsen | 2008–2016 | 27-11-1990 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S405 | Gonzalo García | gonzalo-garcia | 2009-2010 | 13-10-1983 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S406 | Henrico Drost | henrico-drost | 2009-2010 | 21-1-1987 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S407 | Jasar Takak | jasar-takak | 2009-2010 | 4-3-1982 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S408 | Robert Böhm | robert-bohm | 2009-2010 | 28-3-1988 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S409 | Ruud Boffin | ruud-boffin | 2009-2010 | 5-11-1987 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S410 | Achmed Ahahaoui | achmed-ahahaoui | 2009–2011 | 6-2-1983 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S411 | Patrick Paauwe | patrick-paauwe | 2009–2011 | 27-12-1975 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S412 | Ruud Boymans | ruud-boymans | 2009–2011 | 28-4-1989 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S413 | Alexander Emenike | alexander-emenike | 2009–2012 | 22-1-1989 | Enugu | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S414 | Dennis Gentenaar | dennis-gentenaar | 2009–2012 | 30-9-1975 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S415 | Michael Uchebo | michael-uchebo | 2009–2012 | 27-9-1990 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S416 | Balázs Tóth | balazs-toth | 2010-2011 | 24-9-1981 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S417 | Dario Vujicevic | dario-vujicevic | 2010-2011 | 1-4-1990 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S418 | Funso Ojo | funso-ojo | 2010-2011 | 28-8-1991 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S419 | Jorge Chula | jorge-chula | 2010-2011 | 13-2-1990 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S420 | Ahmed Musa | ahmed-musa | 2010–2012 | 14-10-1992 | Jos | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S421 | Bryan Linssen | bryan-linssen | 2010–2013 | 8-10-1990 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S422 | Maya Yoshida | maya-yoshida | 2010–2013 | 24-8-1988 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S423 | Robert Cullen | robert-cullen | 2010–2013 | 7-6-1985 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S424 | Andrea Mei | andrea-mei | 2011-2012 | 18-5-1989 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S425 | Danny Holla | danny-holla | 2011-2012 | 31-12-1987 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S426 | Robin Udegbe | robin-udegbe | 2011-2012 | 20-3-1991 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S427 | Rogier Molhoek | rogier-molhoek | 2011-2012 | 22-7-1981 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S428 | Steven Berghuis | steven-berghuis | 2011-2012 | 19-12-1991 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S429 | Wilko de Vogt | wilko-de-vogt | 2011-2012 | 17-9-1975 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S430 | Ismo Vorstermans | ismo-vorstermans | 2011–2013 | 30-3-1989 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S431 | Jeffrey Leiwakabessy | jeffrey-leiwakabessy | 2011–2013 | 23-2-1981 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S432 | Yanic Wildschut | yanic-wildschut | 2011–2013 | 1-11-1991 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S433 | Barry Maguire | barry-maguire | 2011–2014 | 27-10-1989 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S434 | Uche Nwofor | uche-nwofor | 2011–2015 | 17-9-1991 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S435 | Aleksandar Radosavljevic | aleksandar-radosavljevic | 2012-2013 | 25-4-1979 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S436 | Kaj Ramsteijn | kaj-ramsteijn | 2012-2013 | 17-1-1990 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S437 | Marcel Seip | marcel-seip | 2012-2013 | 5-4-1982 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S438 | Niclas Heimann | niclas-heimann | 2012-2013 | 12-3-1991 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S439 | Ricky van Haaren | ricky-van-haaren | 2012-2013 | 21-6-1991 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S440 | Roland Bergkamp | roland-bergkamp | 2012-2013 | 3-4-1991 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |

### Ronde S12: S441 t/m S480

| ID | Naam | Persoons-ID | Bij VVV | Geboren | Geboorteplaats | Overleden | Overlijdensplaats | Wat ontbreekt |
|---|---|---|---|---|---|---|---|---|
| S441 | Jules Reimerink | jules-reimerink | 2012–2014 | 30-9-1989 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S442 | Oguzhan Türk | oguzhan-turk | 2012–2014 | 17-5-1986 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S443 | Guus Joppen | guus-joppen | 2012–2015 | 14-11-1989 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S444 | Jeffrey Altheer | jeffrey-altheer | 2012–2015 | 9-3-1987 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S445 | Niki Mäenpää | niki-maenpaa | 2012–2015 | 23-1-1985 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S446 | Yuki Otsu | yuki-otsu | 2012–2015 | 24-3-1990 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S447 | Nils Röseler | nils-roseler | 2012–2020 | 10-2-1992 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S448 | Aron Gielen | aron-gielen | 2013-2014 | 6-2-1993 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S449 | Bas Hendriks | bas-hendriks | 2013-2014 | 15-9-1994 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S450 | Colin van Gool | colin-van-gool | 2013-2014 | 10-2-1995 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S451 | Harry Ascroft | harry-ascroft | 2013-2014 | 1-7-1995 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S452 | Leon de Kogel | leon-de-kogel | 2013-2014 | 13-11-1991 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S453 | Prince Rajcomar | prince-rajcomar | 2013-2014 | 25-4-1985 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S454 | Roy Heesen | roy-heesen | 2013-2014 | 24-12-1992 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S455 | Stan Respen | stan-respen | 2013-2014 | 11-4-1995 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S456 | Travis Cooper | travis-cooper | 2013-2014 | 21-12-1993 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S457 | Pim Balkestein | pim-balkestein | 2013–2015 | 29-4-1987 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S458 | Randy Wolters | randy-wolters | 2013–2015 | 6-4-1990 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S459 | Dylan Donkers | dylan-donkers | 2013–2016 | 11-8-1994 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S460 | Dyon Gijzen | dyon-gijzen | 2013–2016 | 16-2-1994 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S461 | Selman Sevinç | selman-sevinc | 2013–2016 | 12-4-1995 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S462 | Jerold Promes | jerold-promes | 2013–2019 | 9-3-1984 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S463 | Vito van Crooij | vito-van-crooij | 2013–2021 | 29-1-1996 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S464 | Danny Post | danny-post | 2013–2022 | 7-4-1989 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S465 | Joeri Schroijen | joeri-schroijen | 2013–2022 | 18-1-1991 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S466 | Abdelaziz Khalouta | abdelaziz-khalouta | 2014-2015 | 8-8-1989 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S467 | Melvin Platje | melvin-platje | 2014-2015 | 16-12-1988 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S468 | Ramon Voorn | ramon-voorn | 2014-2015 | 1-5-1987 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S469 | Shaquille Simmons | shaquille-simmons | 2014-2015 | 14-9-1996 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S470 | Vitalijs Maksimenko | vitalijs-maksimenko | 2014-2015 | 8-12-1990 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S471 | Gianluca Nijholt | gianluca-nijholt | 2014–2016 | 14-2-1990 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S472 | Robin Buwalda | robin-buwalda | 2014–2016 | 17-8-1994 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S473 | Boban Lazic | boban-lazic | 2015-2016 | 29-1-1994 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S474 | Jason Bourdouxhe | jason-bourdouxhe | 2015-2016 | 11-4-1991 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S475 | Jordy Deckers | jordy-deckers | 2015-2016 | 20-6-1989 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S476 | Kristiaan Haagen | kristiaan-haagen | 2015-2016 | 30-4-1995 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S477 | Mitchel Paulissen | mitchel-paulissen | 2015-2016 | 21-4-1993 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S478 | Sam Westley | sam-westley | 2015-2016 | 4-2-1994 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S479 | Leandro Resida | leandro-resida | 2015–2017 | 11-10-1989 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S480 | Evren Korkmaz | evren-korkmaz | 2015–2019 | 27-4-1997 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |

### Ronde S13: S481 t/m S520

| ID | Naam | Persoons-ID | Bij VVV | Geboren | Geboorteplaats | Overleden | Overlijdensplaats | Wat ontbreekt |
|---|---|---|---|---|---|---|---|---|
| S481 | Ralf Seuntjens | ralf-seuntjens | 2015–2019 | 17-4-1989 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S482 | Johnatan Opoku | johnatan-opoku | 2015–2020 | 18-4-1990 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S483 | Torino Hunte | torino-hunte | 2015–2021 | 14-12-1990 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S484 | Moreno Rutten | moreno-rutten | 2015–2024 | 28-4-1993 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S485 | Delano van Crooij | delano-van-crooij | 2015–2025 | 5-6-1991 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S486 | Cendrino Misidjan | cendrino-misidjan | 2016-2017 | 29-8-1988 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S487 | Gedion Zelalem | gedion-zelalem | 2016-2017 | 26-1-1997 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S488 | Joey Sleegers | joey-sleegers | 2016-2017 | 20-7-1994 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S489 | Juul Respen | juul-respen | 2016-2017 | 21-10-1998 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S490 | Maarten de Fockert | maarten-de-fockert | 2016-2017 | 20-2-1995 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S491 | Rintaro Tashima | rintaro-tashima | 2016-2017 | 8-4-1997 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S492 | Tim Receveur | tim-receveur | 2016-2017 | 30-7-1991 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S493 | Clint Leemans | clint-leemans | 2016–2018 | 15-9-1995 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S494 | Lugman Bezzat | lugman-bezzat | 2016–2018 | 17-2-1997 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S495 | Tristan Dekker | tristan-dekker | 2016–2023 | 27-3-1998 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S496 | Roel Janssen | roel-janssen | 2016–2025 | 16-6-1990 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S497 | Emil Riis Jakobsen | emil-riis-jakobsen | 2017-2018 | 24-6-1998 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S498 | Etienne Amenyido | etienne-amenyido | 2017-2018 | 1-3-1998 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S499 | Jens Janse | jens-janse | 2017-2018 | 1-7-1986 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S500 | Kelechi Nwakali | kelechi-nwakali | 2017-2018 | 5-6-1998 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S501 | Lennart Thy | lennart-thy | 2017-2018 | 25-2-1992 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S502 | Leroy Labylle | leroy-labylle | 2017-2018 | 11-3-1991 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S503 | Romeo Castelen | romeo-castelen | 2017-2018 | 3-5-1983 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S504 | Tarik Tissoudali | tarik-tissoudali | 2017-2018 | 2-4-1993 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S505 | Lars Unnerstall | lars-unnerstall | 2017–2019 | 20-7-1990 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S506 | Damian van Bruggen | damian-van-bruggen | 2017–2020 | 18-3-1996 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S507 | Evert Linthorst | evert-linthorst | 2017–2021 | 3-3-2000 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S508 | Stan van Dijck | stan-van-dijck | 2017–2022 | 7-10-2000 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S509 | Axel Borgmann | axel-borgmann | 2018-2019 | 8-7-1994 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S510 | Jay-Roy Grot | jay-roy-grot | 2018-2019 | 13-3-1998 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S511 | Josimar Lima | josimar-lima | 2018-2019 | 2-8-1989 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S512 | Martin Samuelsen | martin-samuelsen | 2018-2019 | 17-4-1997 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S513 | Patrick Joosten | patrick-joosten | 2018-2019 | 14-4-1996 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S514 | Peniel Mlapa | peniel-mlapa | 2018-2019 | 20-2-1991 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S515 | Tino-Sven Susic | tino-sven-susic | 2018-2019 | 13-2-1992 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S516 | Peter van Ooijen | peter-van-ooijen | 2018–2020 | 16-2-1992 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S517 | Christian Kum | christian-kum | 2018–2021 | 13-9-1985 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S518 | Yahcuroo Roemer | yahcuroo-roemer | 2018–2025 | 22-7-2001 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S519 | Elia Soriano | elia-soriano | 2019-2020 | 26-6-1989 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S520 | Haji Wright | haji-wright | 2019-2020 | 27-3-1998 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |

### Ronde S14: S521 t/m S560

| ID | Naam | Persoons-ID | Bij VVV | Geboren | Geboorteplaats | Overleden | Overlijdensplaats | Wat ontbreekt |
|---|---|---|---|---|---|---|---|---|
| S521 | Jerome Sinclair | jerome-sinclair | 2019-2020 | 20-9-1996 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S522 | John Yeboah | john-yeboah | 2019-2020 | 23-6-2000 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S523 | Lee Cattermole | lee-cattermole | 2019-2020 | 21-3-1988 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S524 | Richard Neudecker | richard-neudecker | 2019-2020 | 29-10-1996 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S525 | Samuel Scheimann | samuel-scheimann | 2019-2020 | 3-11-1987 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S526 | Thomas Bruns | thomas-bruns | 2019-2020 | 7-1-1992 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S527 | Roy Gelmi | roy-gelmi | 2019–2021 | 1-3-1995 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S528 | Steffen Schäfer | steffen-schafer | 2019–2021 | 1-5-1994 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S529 | Thorsten Kirschbaum | thorsten-kirschbaum | 2019–2021 | 20-4-1987 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S530 | Aaron Bastiaans | aaron-bastiaans | 2019–2022 | 4-4-2002 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S531 | Tobias Pachonik | tobias-pachonik | 2019–2022 | 4-1-1995 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S532 | Anastasios Donis | anastasios-donis | 2020-2021 | 29-8-1996 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S533 | Arjan Swinkels | arjan-swinkels | 2020-2021 | 15-10-1984 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S534 | Christos Donis | christos-donis | 2020-2021 | 9-10-1994 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S535 | Giorgos Giakoumakis | giorgos-giakoumakis | 2020-2021 | 9-12-1994 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S536 | Jafar Arias | jafar-arias | 2020-2021 | 16-6-1995 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S537 | Joshua John | joshua-john | 2020-2021 | 1-10-1988 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S538 | Leon Guwara | leon-guwara | 2020-2021 | 28-6-1996 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S539 | Lukas Schmitz | lukas-schmitz | 2020-2021 | 13-10-1988 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S540 | Meritan Shabani | meritan-shabani | 2020-2021 | 15-3-1999 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S541 | Zinedine Machach | zinedine-machach | 2020-2021 | 5-1-1996 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S542 | Guus Hupperts | guus-hupperts | 2020–2022 | 25-4-1992 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S543 | Kristopher Da Graca | kristopher-da-graca | 2020–2022 | 16-1-1998 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S544 | Wassim Essanoussi | wassim-essanoussi | 2020–2022 | 28-10-2003 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S545 | Erik Sorga | erik-sorga | 2021-2022 | 8-7-1999 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S546 | Ertan Hajdaraj | ertan-hajdaraj | 2021-2022 | 6-1-2003 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S547 | Ian Hussein Ngobi | ian-hussein-ngobi | 2021-2022 | 11-4-2002 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S548 | Joep Munsters | joep-munsters | 2021-2022 | 29-3-2002 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S549 | Jonas Theuerzeit | jonas-theuerzeit | 2021-2022 | 7-8-2002 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S550 | Niek Munsters | niek-munsters | 2021-2022 | 29-3-2002 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S551 | Rayan El Azrak | rayan-el-azrak | 2021-2022 | 14-7-1999 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S552 | Yannick Leliendal | yannick-leliendal | 2021-2022 | 23-4-2002 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S553 | Brian Koglin | brian-koglin | 2021–2023 | 7-1-1997 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S554 | Carl Johansson | carl-johansson | 2021–2023 | 17-6-1998 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S555 | Kees de Boer | kees-de-boer | 2021–2023 | 13-5-2000 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S556 | Lukáš Zima | lukas-zima | 2021–2023 | 9-1-1994 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S557 | Mitchell van Rooijen | mitchell-van-rooijen | 2021–2023 | 22-12-1998 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S558 | Nick Venema | nick-venema | 2021–2023 | 9-4-1999 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S559 | Sem Dirks | sem-dirks | 2021–2023 | 14-3-2001 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S560 | Sven Braken | sven-braken | 2021–2023 | 12-6-1993 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |

### Ronde S15: S561 t/m S600

| ID | Naam | Persoons-ID | Bij VVV | Geboren | Geboorteplaats | Overleden | Overlijdensplaats | Wat ontbreekt |
|---|---|---|---|---|---|---|---|---|
| S561 | Richard Sedlacek | richard-sedlacek | 2021–2024 | 21-6-1999 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S562 | Thijme Verheijen | thijme-verheijen | 2021–2025 | 13-4-2003 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S563 | Joep Kluskens | joep-kluskens | 2021–2026 | 9-11-2002 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S564 | Daan Huisman | daan-huisman | 2022-2023 | 26-7-2002 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S565 | Jens Jacobs | jens-jacobs | 2022-2023 | 19-11-2003 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S566 | Kristófer Kristinsson | kristofer-kristinsson | 2022-2023 | 7-4-1999 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S567 | Özcan Yasar | ozcan-yasar | 2022-2023 | 13-1-2002 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S568 | Robert Klaasen | robert-klaasen | 2022–2024 | 6-9-1993 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S569 | Soulyman Allouch | soulyman-allouch | 2022–2024 | 26-1-2002 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S570 | Stan Henderikx | stan-henderikx | 2022–2024 | 8-7-2003 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S571 | Martijn Berden | martijn-berden | 2022–2025 | 29-7-1997 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S572 | Rick Ketting | rick-ketting | 2022–2025 | 15-1-1996 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S573 | Robin Lathouwers | robin-lathouwers | 2022–2025 | 9-3-2000 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S574 | Jens Craenmehr | jens-craenmehr | 2023-2024 | 30-4-2002 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S575 | Magnus Kaastrup | magnus-kaastrup | 2023-2024 | 28-12-2000 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S576 | Michalis Kosidis | michalis-kosidis | 2023-2024 | 9-2-2002 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S577 | Milan Robberechts | milan-robberechts | 2023-2024 | 4-3-2004 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S578 | Mohamed Hegi | mohamed-hegi | 2023-2024 | 26-1-2004 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S579 | Elias Sierra | elias-sierra | 2023–2025 | 25-8-2001 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S580 | Jan de Boer | jan-de-boer | 2023–2025 | 20-5-2000 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S581 | Pepijn Doesburg | pepijn-doesburg | 2023–2025 | 17-1-2001 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S582 | Diego van Zutphen | diego-van-zutphen | 2023–2026 | 28-3-2005 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S583 | Dylan Timber | dylan-timber | 2023–2026 | 15-4-2000 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S584 | Mohammed Odriss | mohammed-odriss | 2023–2027 | 19-9-2004 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S585 | Brahim Darri | brahim-darri | 2024-2025 | 14-9-1994 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S586 | Emmanuel Gyamfi | emmanuel-gyamfi | 2024-2025 | 23-7-2004 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S587 | Jens Jenniskens | jens-jenniskens | 2024-2025 | 31-3-2004 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S588 | Konstantinos Doumtsios | konstantinos-doumtsios | 2024-2025 | 20-9-1997 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S589 | Max de Waal | max-de-waal | 2024-2025 | 10-1-2002 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S590 | Paul Pöpperl | paul-popperl | 2024-2025 | 25-2-2003 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S591 | Resley Kessels | resley-kessels | 2024-2025 | 30-8-2006 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S592 | Sam Sow | sam-sow | 2024-2025 | 7-1-2004 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S593 | Serano Seymor | serano-seymor | 2024-2025 | 4-1-2002 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S594 | Sven Janssen | sven-janssen | 2024-2025 | 20-8-2005 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S595 | Youssef Mephtah | youssef-mephtah | 2024-2025 | 29-9-2004 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S596 | Zidane Taylan | zidane-taylan | 2024-2025 | 26-11-2005 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S597 | Bjorn van Zijl | bjorn-van-zijl | 2024–2026 | 9-7-2004 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S598 | Driess Saddiki | driess-saddiki | 2024–2026 | 9-8-1996 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S599 | Layee Kromah | layee-kromah | 2024–2026 | 7-6-2003 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S600 | Navarone Foor | navarone-foor | 2024–2026 | 4-2-1992 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |

### Ronde S16: S601 t/m S622

| ID | Naam | Persoons-ID | Bij VVV | Geboren | Geboorteplaats | Overleden | Overlijdensplaats | Wat ontbreekt |
|---|---|---|---|---|---|---|---|---|
| S601 | Naïm Matoug | naim-matoug | 2024–2026 | 12-4-2003 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S602 | Sylian Mokono | sylian-mokono | 2024–2026 | 22-3-1999 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S603 | Tim Braem | tim-braem | 2024–2026 | 13-2-2006 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S604 | Dean Zandbergen | dean-zandbergen | 2024–2027 | 5-9-2001 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S605 | Gabin Blancquart | gabin-blancquart | 2024–2027 | 28-2-2004 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S606 | Tijn Joosten | tijn-joosten | 2024–2027 | 15-8-2006 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S607 | Trevor Doornbusch | trevor-doornbusch | 2024–2027 | 6-7-1999 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S608 | Yousri El Anbri | yousri-el-anbri | 2024–2027 | 10-3-2006 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S609 | Diego van Oorschot | diego-van-oorschot | 2025-2026 | 2-10-2005 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S610 | Evangelos Soferis | evangelos-soferis | 2025-2026 | 24-1-2006 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S611 | Jorn Triep | jorn-triep | 2025-2026 | 28-3-2005 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S612 | Joshua Eijgenraam | joshua-eijgenraam | 2025-2026 | 18-2-2002 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S613 | Thomas Reinders | thomas-reinders | 2025-2026 | 11-1-2004 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S614 | Lars de Blok | lars-de-blok | 2025–2027 | 14-6-2004 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S615 | Luuk Verheij | luuk-verheij | 2025–2027 | 23-7-2005 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S616 | Michael Davis | michael-davis | 2025–2027 | 21-1-2002 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S617 | Nassim Ait Mouhou | nassim-ait-mouhou | 2025–2027 | 1-8-2004 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S618 | Philip Heise | philip-heise | 2025–2027 | 20-6-1991 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S619 | Youri Schoonderwaldt | youri-schoonderwaldt | 2025–2027 | 13-3-2000 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |
| S620 | Leon Schmidt | leon-schmidt | 2026-2027 | 8-6-2001 | – | – | – | geboortedatum: tweede bron (nu alleen voetbal.com) |
| S621 | Jay de Graef | jay-de-graef | – | 15-1-2007 | – | – | – | geboortedatum: tweede bron (nu alleen voetbal.com) |
| S622 | René Pijnenburg | rene-pijnenburg | – | 10-10-1935 | – | – | – | geboortedatum: tweede bron (nu alleen Wikipedia) |

## Trainers (43)

### Ronde T1: T001 t/m T040

| ID | Naam | Persoons-ID | Bij VVV | Functie | Geboren | Geboorteplaats | Overleden | Overlijdensplaats | Wat ontbreekt |
|---|---|---|---|---|---|---|---|---|---|
| T001 | Bas Paauwe | bas-paauwe | 1968-1969 | trainer | 4-10-1911 | – | 27-2-1989 | – | persoonsgegevens: geen bron |
| T002 | Hans Croon | hans-croon | 1978-1979 | trainer | 25-5-1936 | – | 5-2-1985 | – | persoonsgegevens: geen bron |
| T003 | Doeke Hulshuizen | doeke-hulshuizen | 1989-1990 | trainer | 19-5-1948 | – | – | – | persoonsgegevens: geen bron; functie en seizoenen: tweede bron; afwijking: geboortedatum: Wikipedia geeft 30-11-1947 |
| T004 | Henk van Stee | henk-van-stee | 1996–1998 | trainer | 17-12-1961 | – | – | – | persoonsgegevens: geen bron; functie en seizoenen: tweede bron; afwijking: geboortedatum: Wikipedia geeft 26-7-1961 |
| T005 | Jan van Dijk | jan-van-dijk | 2008–2011 | trainer | 10-12-1956 | – | – | – | persoonsgegevens: geen bron; functie en seizoenen: tweede bron |
| T006 | Joe Julian | joe-julian | 1930-1931 | trainer | 18-4-1889 | Boston (Lincolnshire) | 10-11-1957 | Edmonton (Londen) | functie en seizoenen: tweede bron |
| T007 | Tom Davis | tom-davis | 1947-1948 | trainer | 3-2-1911 | Dublin | 9-9-1987 | Londen | functie en seizoenen: tweede bron |
| T008 | Toon van Beek | toon-van-beek | 1947–1954 | trainer | 3-8-1914 | 's-Hertogenbosch | 13-11-1987 | 's-Hertogenbosch | functie en seizoenen: tweede bron |
| T009 | Ferdi Silz | ferdi-silz | 1954–1963 | trainer | 30-11-1915 | – | 26-5-1963 | – | persoonsgegevens: tweede bron (nu alleen Wikipedia) |
| T010 | Willy Kment | willy-kment | 1956–1960 | trainer | – | Wenen | 22-12-2002 | Wenen | persoonsgegevens: tweede bron (nu alleen Wikipedia) |
| T011 | Josef Horesj | josef-horesj | 1959–1962 | trainer | 22-12-1923 | Wenen | 11-8-1974 | – | persoonsgegevens: tweede bron (nu alleen Wikipedia) |
| T012 | Fritz Kleinheuer | fritz-kleinheuer | 1962–1964 | trainer | 20-5-1920 | – | 9-1-2002 | – | persoonsgegevens: tweede bron (nu alleen Wikipedia) |
| T013 | Josef Gesell | josef-gesell | 1964–1972 | trainer | 18-8-1920 | – | 29-1-2001 | – | persoonsgegevens: tweede bron (nu alleen Wikipedia) |
| T014 | Jean Janssen | jean-janssen | 1966–1968 | trainer | 24-3-1926 | – | 17-3-1997 | – | persoonsgegevens: tweede bron (nu alleen Wikipedia) |
| T015 | Theo Breukers | theo-breukers | 1968–1970 | trainer | 18-2-1929 | Lottum | 9-4-1970 | Utrecht | persoonsgegevens: tweede bron (nu alleen Wikipedia) |
| T016 | Sef Basten | sef-basten | 1969-1970 | trainer | 27-11-1934 | Venlo | 1-4-2000 | Venlo | persoonsgegevens: tweede bron (nu alleen bidprentje) |
| T017 | Rob Baan | rob-baan | 1972–1978 | trainer | 1-4-1943 | Rotterdam | – | – | persoonsgegevens: tweede bron (nu alleen Wikipedia) |
| T018 | Jan Reker | jan-reker | 1977–1988 | trainer | 3-6-1948 | Eindhoven | – | – | persoonsgegevens: tweede bron (nu alleen Wikipedia) |
| T019 | Sef Vergoossen | sef-vergoossen | 1978–1989 | trainer | 5-8-1947 | Echt | – | – | persoonsgegevens: tweede bron (nu alleen Wikipedia) |
| T020 | Jan Morsing | jan-morsing | 1979–1981 | trainer | 17-9-1938 | – | 8-2-1997 | – | persoonsgegevens: tweede bron (nu alleen Wikipedia) |
| T021 | Henk Rayer | henk-rayer | 1990–1993 | trainer | 30-10-1949 | – | 8-9-2013 | – | functie en seizoenen: tweede bron |
| T022 | Remy Reynierse | remy-reynierse | 1992–1995 | trainer | 18-6-1961 | – | – | – | persoonsgegevens: tweede bron (nu alleen Wikipedia) |
| T023 | Eelco Schattorie | eelco-schattorie | 1995-1996 | trainer | 18-12-1971 | – | – | – | persoonsgegevens: tweede bron (nu alleen Wikipedia) |
| T024 | Joop Brand | joop-brand | 1995-1996 | trainer | 11-6-1936 | Dubbeldam | – | – | persoonsgegevens: tweede bron (nu alleen Wikipedia) |
| T025 | Jan Versleijen | jan-versleijen | 1995–2001 | trainer | 29-12-1955 | – | – | – | persoonsgegevens: tweede bron (nu alleen Wikipedia); functie en seizoenen: tweede bron |
| T026 | Hennie Spijkerman | hennie-spijkerman | 1998–2000 | trainer | 28-10-1950 | Zwolle | – | – | persoonsgegevens: tweede bron (nu alleen Wikipedia) |
| T027 | Wim Dusseldorp | wim-dusseldorp | 2001–2014 | trainer | 11-6-1961 | – | – | – | persoonsgegevens: tweede bron (nu alleen Wikipedia) |
| T028 | Adrie Koster | adrie-koster | 2004-2005 | trainer | 18-11-1954 | – | – | – | persoonsgegevens: tweede bron (nu alleen Wikipedia); functie en seizoenen: tweede bron |
| T029 | Herbert Neumann | herbert-neumann | 2005-2006 | trainer | 14-11-1953 | – | – | – | persoonsgegevens: tweede bron (nu alleen Wikipedia); functie en seizoenen: tweede bron |
| T030 | André Wetzel | andre-wetzel | 2006–2008 | trainer | 3-11-1951 | Surabaya (Indonesië) | – | – | persoonsgegevens: tweede bron (nu alleen Wikipedia) |
| T031 | Wil Boessen | wil-boessen | 2010–2012 | trainer | 3-5-1964 | – | – | – | persoonsgegevens: tweede bron (nu alleen Wikipedia) |
| T032 | Glen de Boeck | glen-de-boeck | 2011-2012 | trainer | 22-8-1971 | – | 8-12-2025 | – | persoonsgegevens: tweede bron (nu alleen VRT NWS) |
| T033 | Ton Lokhoff | ton-lokhoff | 2011–2013 | trainer | 25-12-1959 | – | – | – | persoonsgegevens: tweede bron (nu alleen Wikipedia); functie en seizoenen: tweede bron |
| T034 | René Trost | rene-trost | 2013-2014 | trainer | 31-1-1965 | – | – | – | persoonsgegevens: tweede bron (nu alleen Wikipedia); functie en seizoenen: tweede bron |
| T035 | Maurice Steijn | maurice-steijn | 2014–2019 | trainer | 20-11-1973 | – | – | – | persoonsgegevens: tweede bron (nu alleen Wikipedia); functie en seizoenen: tweede bron |
| T036 | Jay Driessen | jay-driessen | 2019-2020 | trainer | 4-8-1969 | – | – | – | persoonsgegevens: tweede bron (nu alleen Wikipedia); functie en seizoenen: tweede bron |
| T037 | Robert Maaskant | robert-maaskant | 2019-2020 | trainer | 10-1-1969 | – | – | – | persoonsgegevens: tweede bron (nu alleen Wikipedia); functie en seizoenen: tweede bron |
| T038 | Hans de Koning | hans-de-koning | 2019–2021 | trainer | 5-4-1960 | – | – | – | persoonsgegevens: tweede bron (nu alleen Wikipedia); functie en seizoenen: tweede bron |
| T039 | Rick Kruys | rick-kruys | 2022–2024 | trainer | 9-5-1985 | – | – | – | persoonsgegevens: tweede bron (nu alleen Wikipedia); functie en seizoenen: tweede bron |
| T040 | John Lammers | john-lammers | 2024–2026 | trainer | 11-12-1963 | – | – | – | persoonsgegevens: tweede bron (nu alleen Wikipedia) |

### Ronde T2: T041 t/m T043

| ID | Naam | Persoons-ID | Bij VVV | Functie | Geboren | Geboorteplaats | Overleden | Overlijdensplaats | Wat ontbreekt |
|---|---|---|---|---|---|---|---|---|---|
| T041 | Ivo Rossen | ivo-rossen | 2025-2026 | trainer | 14-3-1982 | – | – | – | persoonsgegevens: tweede bron (nu alleen Wikipedia) |
| T042 | Peter Uneken | peter-uneken | 2025-2026 | trainer | 4-2-1972 | – | – | – | persoonsgegevens: tweede bron (nu alleen Wikipedia) |
| T043 | Marinus Dijkhuizen | marinus-dijkhuizen | 2026-2027 | trainer | 4-1-1972 | 's-Gravenzande | – | – | persoonsgegevens: tweede bron (nu alleen Wikipedia) |

## Bestuur, voorzitters en management (78)

### Ronde B1: B001 t/m B040

| ID | Naam | Persoons-ID | Bij VVV | Functie | Geboren | Geboorteplaats | Overleden | Overlijdensplaats | Wat ontbreekt |
|---|---|---|---|---|---|---|---|---|---|
| B001 | A Hagenaars | a-hagenaars | 1955–1957 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B002 | H Laumen | h-laumen | 1955–1957 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B003 | G Smeets | g-smeets | 1958–1962 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B004 | J Teunissen | j-teunissen | 1958–1962 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B005 | J van Gasselt | j-van-gasselt | 1962-1963 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B006 | G Munten | g-munten | 1963-1964 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B007 | H Hendrix | h-hendrix | 1963-1964 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B008 | J Zeelen | j-zeelen | 1963-1964 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B009 | J van de Breemer | j-van-de-breemer | 1963-1964 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B010 | M van Soest | m-van-soest | 1963-1964 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B011 | Pepi Gruber | pepi-gruber | 1963-1964 | bestuur & management | 4-5-1912 | – | 30-9-1967 | – | persoonsgegevens: geen bron; functie en seizoenen: geen bron |
| B012 | E Jaspers | e-jaspers | 1964–1966 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B013 | G van Hellemondt | g-van-hellemondt | 1964–1966 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B014 | J van Huykelom | j-van-huykelom | 1964–1966 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B015 | J van de Ven | j-van-de-ven | 1964–1966 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B016 | K Bellen | k-bellen | 1964–1966 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B017 | W Meulenkamp | w-meulenkamp | 1964–1966 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B018 | Jan Simons | jan-simons | 1966–1973 | bestuur & management | 3-10-1921 | – | – | – | persoonsgegevens: geen bron; functie en seizoenen: geen bron |
| B019 | Leo Brueren | leo-brueren | 1966–1979 | bestuur & management | 15-1-1925 | – | 12-1-2012 | – | persoonsgegevens: geen bron; functie en seizoenen: geen bron |
| B020 | Loek Huibers | loek-huibers | 1970–1980 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B021 | Jan Theuws | jan-theuws | 1972-1973 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B022 | Ton Bonsel | ton-bonsel | 1973–1976 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B023 | Piet Matthijs | piet-matthijs | 1973–1979 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B024 | Sjraar Braem | sjraar-braem | 1973–1979 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B025 | Toine Geurts | toine-geurts | 1980–1982 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B026 | Theo Leurs | theo-leurs | 1981–1989 | bestuur & management | 1-12-1932 | – | – | – | persoonsgegevens: geen bron; functie en seizoenen: geen bron |
| B027 | Geurt Snetselaar | geurt-snetselaar | 1982–1986 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B028 | Jan van Erp | jan-van-erp | 1985-1986 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B029 | Loek van den Kroonenberg | loek-van-den-kroonenberg | 1985–1989 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B030 | Joep van der Voort | joep-van-der-voort | 1987–1990 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B031 | Jan Peeters | jan-peeters | 1990–1992 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B032 | Sten van de Walle | sten-van-de-walle | 1990–1995 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B033 | Pierre Oostdam | pierre-oostdam | 1991–1995 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B034 | Huub van Liempd | huub-van-liempd | 1992–1996 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B035 | Peter Frolichs | peter-frolichs | 1993-1994 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B036 | Thom Puyn | thom-puyn | 1995–1997 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B037 | Jan Deckers | jan-deckers | 1995–1998 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B038 | Geert Göbbels | geert-gobbels | 1997-1998 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B039 | Gerard Vestering | gerard-vestering | 1999–2002 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B040 | Hans Soentjens | hans-soentjens | 1999–2014 | bestuur & management | 24-2-1956 | – | – | – | persoonsgegevens: geen bron; functie en seizoenen: geen bron |

### Ronde B2: B041 t/m B078

| ID | Naam | Persoons-ID | Bij VVV | Functie | Geboren | Geboorteplaats | Overleden | Overlijdensplaats | Wat ontbreekt |
|---|---|---|---|---|---|---|---|---|---|
| B041 | Hans van den Boom | hans-van-den-boom | 2002–2005 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B042 | Jan Zanders | jan-zanders | 2002–2012 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B043 | Martien Friesen | martien-friesen | 2003–2007 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B044 | Roel Wienen | roel-wienen | 2003–2014 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B045 | Patrick Peulen | patrick-peulen | 2007-2008 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B046 | Mario Captein | mario-captein | 2009–2012 | bestuur & management | 10-3-1971 | – | – | – | persoonsgegevens: geen bron; functie en seizoenen: tweede bron; afwijking: geboortedatum: Wikipedia geeft 3-10-1971 |
| B047 | Ger Bindels | ger-bindels | 2012–2014 | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B048 | Roger Bongaerts | roger-bongaerts | 2012–2014 | bestuur & management | 16-10-1966 | – | – | – | persoonsgegevens: geen bron; functie en seizoenen: geen bron |
| B049 | Ch. Theunissen | ch-theunissen | – | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B050 | H. van Strien | h-van-strien | – | bestuur & management | – | – | – | – | functie en seizoenen: geen bron |
| B051 | Hay Thissen | hay-thissen | – | bestuur & management | 14-10-1967 | – | – | – | persoonsgegevens: geen bron; functie en seizoenen: geen bron |
| B052 | Wiel Bruens | wiel-bruens | 1955–1963 | bestuur & management | 27-1-1913 | – | 4-11-1971 | – | persoonsgegevens: tweede bron (nu alleen Grafgegevens begraafplaats Venlo (Wiel Bruens)); functie en seizoenen: tweede bron |
| B053 | Leo van Stokkum | leo-van-stokkum | 1962–1964 | voorzitter | 14-1-1919 | – | 25-2-2009 | – | persoonsgegevens: tweede bron (nu alleen De Volkskrant 1963-02-04) |
| B054 | Sef Schreurs | sef-schreurs | 1962–1973 | bestuur & management | 10-3-1927 | Maastricht | 8-7-2023 | Venlo | persoonsgegevens: tweede bron (nu alleen mensenlinq.nl, overlijdensbericht Sef Schreurs (2023)); functie en seizoenen: tweede bron |
| B055 | Chris Wekking | chris-wekking | 1963-1964 | bestuur & management | 26-5-1914 | – | 31-5-2004 | – | persoonsgegevens: tweede bron (nu alleen bidprentje); functie en seizoenen: tweede bron |
| B056 | Jan van Overdijk | jan-van-overdijk | 1964–1967 | bestuur & management | 30-11-1923 | Venlo | 18-3-2011 | Venlo | persoonsgegevens: tweede bron (nu alleen bidprentje); functie en seizoenen: tweede bron |
| B057 | Aad de Jongh | aad-de-jongh | 1966–1968 | bestuur & management | – | – | 10-12-1981 | – | functie en seizoenen: tweede bron |
| B058 | Bram Appel | bram-appel | 1967-1968 | bestuur & management | 30-11-1921 | – | 31-10-1997 | – | persoonsgegevens: tweede bron (nu alleen Wikipedia); functie en seizoenen: tweede bron |
| B059 | Jeu Lommen | jeu-lommen | 1970-1971 | bestuur & management | – | – | – | – | functie en seizoenen: tweede bron |
| B060 | Hay van Dreumel | hay-van-dreumel | 1971–1979 | bestuur & management | 16-2-1933 | Venlo | 27-4-1998 | Venlo | persoonsgegevens: tweede bron (nu alleen bidprentje) |
| B061 | Martien Kessels | martien-kessels | 1973–1979 | bestuur & management | 17-4-1932 | – | 2-10-1990 | – | persoonsgegevens: tweede bron (nu alleen bidprentje); functie en seizoenen: tweede bron |
| B062 | Huub van Aken | huub-van-aken | 1974–1981 | bestuur & management | 1-11-1935 | Venlo | 22-9-2003 | Tegelen | persoonsgegevens: tweede bron (nu alleen bidprentje) |
| B063 | Henk Swinkels | henk-swinkels | 1976–1978 | bestuur & management | 1-12-1940 | Venlo | 2-10-1977 | Venlo | persoonsgegevens: tweede bron (nu alleen bidprentje); functie en seizoenen: tweede bron |
| B064 | Theo Janssen | theo-janssen | 1980–1982 | bestuur & management | 14-1-1921 | – | 16-7-1993 | – | persoonsgegevens: tweede bron (nu alleen bidprentje) |
| B065 | Wim Snijders | wim-snijders | 1980–2005 | bestuur & management | 22-12-1935 | Breda | 26-11-2006 | Venlo | functie en seizoenen: tweede bron |
| B066 | Wiel Teeuwen | wiel-teeuwen | 1981–1993 | bestuur & management | 9-3-1938 | – | – | – | functie en seizoenen: tweede bron |
| B067 | Twan Hendrix (I) | twan-hendrix-i | 1983–1993 | bestuur & management | 6-10-1939 | Venlo | 5-10-1996 | Venlo | persoonsgegevens: tweede bron (nu alleen bidprentje); functie en seizoenen: tweede bron |
| B068 | Hein Wolters | hein-wolters | 1990–1993 | bestuur & management | 24-8-1943 | Venlo | 24-10-2009 | Venlo | persoonsgegevens: tweede bron (nu alleen bidprentje); functie en seizoenen: tweede bron |
| B069 | Louis Maessen | louis-maessen | 1993–2002 | bestuur & management | – | – | – | – | functie en seizoenen: tweede bron |
| B070 | Twan Hendrix (II) | twan-hendrix-ii | 1994–1999 | bestuur & management | – | – | – | – | functie en seizoenen: tweede bron |
| B071 | Jos Daanen | jos-daanen | 1998–2001 | bestuur & management | – | – | – | – | functie en seizoenen: tweede bron |
| B072 | Marco Bogers | marco-bogers | 1998–2014 | bestuur & management | 5-8-1974 | Herten | – | – | functie en seizoenen: tweede bron |
| B073 | Earnest Stewart | earnest-stewart | 2005-2006 | bestuur & management | 28-3-1969 | – | – | – | persoonsgegevens: tweede bron (nu alleen Wikipedia); functie en seizoenen: tweede bron |
| B074 | Mohammed Allach | mohammed-allach | 2006–2008 | bestuur & management | 20-9-1973 | – | – | – | persoonsgegevens: tweede bron (nu alleen Wikipedia); functie en seizoenen: tweede bron |
| B075 | Ben van Dael | ben-van-dael | 2009–2012 | bestuur & management | 3-3-1965 | – | – | – | persoonsgegevens: tweede bron (nu alleen Wikipedia); functie en seizoenen: tweede bron |
| B076 | Jan Peters | jan-peters | 2026-2027 | bestuur & management | – | – | – | – | functie en seizoenen: tweede bron |
| B077 | Jos Rutten | jos-rutten | 2026-2027 | bestuur & management | – | – | – | – | functie en seizoenen: tweede bron |
| B078 | Niki Benders | niki-benders | 2026-2027 | bestuur & management | – | – | – | – | functie en seizoenen: tweede bron |
