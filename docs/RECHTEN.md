# Rechtentoets beeldbank

Gegenereerd door `pipeline/beelden/rechten_toets.py` (rol E) uit `pipeline/beelden/catalogus.json`; niet met de hand
bewerken. Opdracht Dave 24-12-2026: alle foto's en video's toetsen op rechten en de beschrijving aanpassen waar we dan
wel voldoen. **Dit is een zorgvuldige toets op de gegevens in de catalogus, geen juridisch advies.**

Getoetst tegen `docs/AFSPRAKEN.md` (*Inhoud en media*: publiceren met toestemming van VVV-Venlo, Voetbal International,
Delpher, het jubileumboek, het Gemeentearchief Venlo of een besluit van Dave; bron verplicht) en tegen de licentie:
CC0 en publiek domein vragen niets (vermelding is netjes), CC BY / CC BY-SA vragen maker, licentie en link, YouTube en
Beeld en Geluid worden alleen ingesloten of gelinkt. De site toont bij elk beeld `bron`, `fotograaf` ("foto: …") en de
link naar het origineel (`bron_url`, `gav_url`, `na_url`).

**Totaal** 3406 records (zonder `afgewezen`): in orde 2356, open 521, niet op de site 529.

## Per groep

| Groep | Aantal | In orde | Open | Licentie / grond |
|---|---|---|---|---|
| YouTube (ingesloten of gelinkt) | 808 | 808 | 0 | alleen insluiten of linken; de video blijft bij de uploader (`insluitbaar: false` = link) |
| Delpher (krant, toestemming KB 11-12-2026) | 592 | 592 | 0 | toestemming via Delpher (KB), 11-12-2026; krant en datum als bron, link naar de KB |
| Niet op de site (`offline`) | 523 | 0 | 0 |  |
| Privécollectie, herkomst onbekend | 327 | 0 | 327 | onbekend; tijdelijk gepubliceerd volgens `docs/BEELDEN.md` |
| Gemeentearchief Venlo | 263 | 263 | 0 | niet-commercieel met bronvermelding (besluit Dave 06-12-2026), link naar de bron |
| Beeld en Geluid (gelinkt) | 241 | 241 | 0 | alleen gelinkt; hergebruik vraagt een licentie van Beeld en Geluid |
| Nationaal Archief (Anefo e.a.) | 164 | 164 | 0 | CC0, publiek domein of rechtenvrij; fotograaf vermeld, link naar de bron |
| Voetbal International | 156 | 156 | 0 | toestemming Voetbal International (AFSPRAKEN) |
| VVV-Venlo (club, archief, clubfotograaf) | 108 | 108 | 0 | toestemming VVV-Venlo (AFSPRAKEN) |
| Televisie- en filmbeelden (eigen kopie) | 97 | 0 | 97 | besluit Dave 23-12-2026 (heel op de site); rechten omroep/maker niet geregeld |
| Nationaal Archief, licentie niet vastgelegd | 55 | 0 | 55 | onbekend (Anefo meestal CC0, niet per foto nagekeken) |
| ANP Historisch Archief (ANP Foundation) | 16 | 16 | 0 | niet-commercieel met naamsvermelding, ongewijzigd (besluit Dave 24-12-2026); bevestiging ANP open |
| Boekscan, titel onbekend | 12 | 0 | 12 |  |
| Herkomst onbekend | 9 | 0 | 9 |  |
| Niet op de site (`wacht_op_rechten`) | 6 | 0 | 0 |  |
| Wikimedia Commons, maker en licentie onbekend | 5 | 0 | 5 |  |
| Krant zonder titel (niet via Delpher) | 5 | 0 | 5 |  |
| Besluit Dave (los beeld) | 5 | 5 | 0 | publicatie op besluit Dave (notitie) |
| Stadsarchief Venlo (films) | 4 | 0 | 4 |  |
| ANP (persbureau) | 3 | 0 | 3 | auteursrecht ANP, geen licentie |
| Tekenaar of maker met auteursrecht | 3 | 0 | 3 | auteursrecht tekenaar, geen toestemming |
| Krant vóór 1940 (niet via Delpher) | 2 | 2 | 0 | anoniem krantenwerk van 1905: publiek domein |
| Andere video/audio (gelinkt) | 1 | 1 | 0 |  |
| Andere club | 1 | 0 | 1 | toestemming PSV niet vastgelegd |

## Aangepast in de catalogus (24-12-2026)

| Groep | Records | Wat |
|---|---|---|
| Nationaal Archief (Anefo e.a.) | 158 | naam van de fotograaf uit `bron` gehaald (stond al in `fotograaf`, wordt getoond als "foto: …") |
| Nationaal Archief via Wikimedia Commons | 1 | `b0136`: bron, fotograaf (Eric Koch / Anefo) en licentie CC0 apart gezet |
| VVV-Venlo, archief VVV-Venlo, clubfotograaf | 79 | `toestemming` ingevuld (VVV-Venlo): ontbrak |
| Voetbal International | 34 | `toestemming` ingevuld; bij 10 VI-posters de fotograaf uit `bron` naar `fotograaf` |
| Delpher | 52 | `toestemming` ingevuld (toestemming via Delpher (KB), 11-12-2026): ontbrak |
| Delpher | 24 | `bron_url` (link naar de krantenpagina bij de KB) gemaakt uit de identifier in `bron` |

## Open: voor Dave

Niet zelf offline gezet. Per groep de reden en een voorstel; daaronder de records.

### Privécollectie, herkomst onbekend (327)

Voorstel: herkomst aanvullen (krant, programmablad, fotograaf); volgens `docs/BEELDEN.md` tijdelijk gepubliceerd. Programmabladen, kampioensplaten en krantenknipsels zonder titel: uitgever opzoeken.

- 262× Privécollectie, herkomst nog aan te vullen
- 17× filmbeelden van de wedstrijd (herkomst nog onbekend); foto's van de projectie uit een privéverzameling (####)
- 14× Krant of programmablad, augustus #### (privécollectie; herkomst nog aan te vullen)
- 13× Kampioensplaat Eerste elftal VVV ####-'## (privécollectie)
- 12× Programmablad, september #### (privécollectie)
- 2× Sigarettenplaatje nr. ###, serie 'Voetbal Competitie ####/##' van N.V. The Vittoria Egyptian Cigarette Company (Rotterdam); privécollectie

Records: `b0119`, `b0120`, `b0121`, `b0122`, `b0123`, `b0124`, `b0125`, `b0126`, `b0127`, `b0128`, `b0129`, `b0130`, `b0131`, `b0132`, `b0133`, `b0134`, `b0135`, `b0809`, `b0810`, `b0813`, `b0814`, `b0815`, `b0816`, `b0819`, `b0820`, `b0822`, `b0826`, `b0827`, `b0832`, `b0835`, `b0836`, `b0837`, `b0845`, `b0846`, `b0847`, `b0848`, `b0849`, `b0850`, `b0851`, `b0852`, `b0853`, `b0854`, `b0855`, `b0856`, `b0857`, `b0858`, `b0859`, `b0860`, `b0861`, `b0862`, `b0863`, `b0864`, `b0865`, `b0866`, `b0867`, `b0868`, `b0869`, `b0870`, `b0871`, `b0872`, `b0873`, `b0874`, `b0875`, `b0880`, `b0890`, `b0891`, `b0892`, `b0899`, `b0900`, `b0901`, `b0902`, `b0903`, `b0904`, `b0928`, `b0932`, `b0933`, `b0952`, `b0953`, `b0954`, `b0955`, `b0956`, `b0957`, `b0958`, `b0959`, `b0966`, `b0967`, `b0969`, `b0970`, `b1013`, `b1014`, `b1015`, `b1016`, `b1017`, `b1018`, `b1019`, `b1020`, `b1023`, `b1024`, `b1025`, `b1026`, `b1027`, `b1028`, `b1029`, `b1030`, `b1031`, `b1035`, `b1036`, `b1037`, `b1038`, `b1039`, `b1040`, `b1041`, `b1045`, `b1046`, `b1047`, `b1048`, `b1049`, `b1050`, `b1053`, `b1055`, `b1057`, `b1058`, `b1060`, `b1061`, `b1062`, `b1063`, `b1064`, `b1065`, `b1066`, `b1067`, `b1068`, `b1069`, `b1070`, `b1071`, `b1072`, `b1073`, `b1074`, `b1075`, `b1076`, `b1077`, `b1078`, `b1079`, `b1080`, `b1081`, `b1082`, `b1083`, `b1084`, `b1085`, `b1086`, `b1087`, `b1088`, `b1089`, `b1091`, `b1092`, `b1093`, `b1095`, `b1096`, `b1097`, `b1098`, `b1099`, `b1100`, `b1101`, `b1102`, `b1103`, `b1104`, `b1106`, `b1107`, `b1108`, `b1109`, `b1110`, `b1111`, `b1112`, `b1113`, `b1114`, `b1115`, `b1116`, `b1117`, `b1120`, `b1121`, `b1122`, `b1123`, `b1124`, `b1125`, `b1126`, `b1127`, `b1128`, `b1129`, `b1130`, `b1131`, `b1132`, `b1133`, `b1134`, `b1135`, `b1136`, `b1137`, `b1138`, `b1139`, `b1140`, `b1141`, `b1143`, `b1144`, `b1145`, `b1146`, `b1147`, `b1148`, `b1149`, `b1150`, `b1153`, `b1154`, `b1155`, `b1157`, `b1158`, `b1159`, `b1160`, `b1162`, `b1163`, `b1164`, `b1165`, `b1167`, `b1168`, `b1169`, `b1170`, `b1171`, `b1172`, `b1173`, `b1174`, `b1175`, `b1176`, `b1177`, `b1178`, `b1187`, `b1188`, `b1189`, `b1190`, `b1192`, `b1193`, `b1194`, `b1195`, `b1196`, `b1197`, `b1198`, `b1199`, `b1200`, `b1201`, `b1207`, `b1208`, `b1209`, `b1210`, `b1211`, `b1212`, `b1213`, `b1214`, `b1215`, `b1216`, `b1217`, `b1219`, `b1220`, `b1221`, `b1223`, `b1224`, `b1225`, `b1227`, `b1228`, `b1231`, `b1232`, `b1233`, `b1234`, `b1235`, `b1236`, `b1238`, `b1239`, `b1241`, `b1244`, `b1245`, `b1250`, `b1351`, `b1352`, `b1353`, `b1354`, `b1355`, `b1356`, `b1358`, `b1359`, `b3271`, `b3272`, `b3273`, `b3274`, `b3275`, `b3276`, `b3277`, `b3278`, `b3279`, `b3280`, `b3281`, `b3282`, `b3283`, `b3284`, `b3285`, `b3286`, `b3287`, `b3288`, `b3289`, `b3290`, `b3291`, `b3292`, `b3293`, `b3294`, `b3295`, `b3296`, `b3297`, `b3298`, `b3299`, `b3300`, `b3301`, `b3302`, `b3303`, `b3304`, `b3305`, `b3306`, `b3307`, `b3308`, `b3309`, `b3388`, `b3397`, `b3436`, `b3439`, `b3442`

### Televisie- en filmbeelden (eigen kopie) (97)

Voorstel: besluit Dave 23-12-2026 zet ze heel op de site, maar de rechten liggen bij omroep of maker: toestemming vragen (Beeld en Geluid, omroep) of waar Beeld en Geluid dezelfde uitzending heeft alleen linken.

- 60× Televisiebeelden, van dvd; zender nog aan te vullen
- 23× Compilatie "Historische beelden VVV ####-####"
- 4× Filmbeelden, van dvd; herkomst nog aan te vullen
- 4× Televisiebeelden; zender nog aan te vullen
- 2× Televisiebeelden Limburg Live, april ####
- 1× Video "VVV-Venlo in de jaren ##" (maker nog aan te vullen)

Records: `b1258`, `b3332`, `b3333`, `b3334`, `b3336`, `b3338`, `b3340`, `b3341`, `b3342`, `b3343`, `b3344`, `b3345`, `b3346`, `b3347`, `b3348`, `b3349`, `b3351`, `b3352`, `b3353`, `b3354`, `b3355`, `b3356`, `b3357`, `b3358`, `b3359`, `b3360`, `b3361`, `b3362`, `b3363`, `b3364`, `b3365`, `b3366`, `b3367`, `b3368`, `b3369`, `b3370`, `b3371`, `b3372`, `b3373`, `b3374`, `b3375`, `b3376`, `b3377`, `b3378`, `b3379`, `b3380`, `b3381`, `b3382`, `b3384`, `b3385`, `b3386`, `b3387`, `b3389`, `b3390`, `b3392`, `b3393`, `b3394`, `b3395`, `b3398`, `b3399`, `b3400`, `b3401`, `b3403`, `b3404`, `b3405`, `b3406`, `b3407`, `b3408`, `b3409`, `b3410`, `b3411`, `b3412`, `b3413`, `b3414`, `b3415`, `b3417`, `b3418`, `b3419`, `b3420`, `b3421`, `b3422`, `b3423`, `b3424`, `b3425`, `b3426`, `b3427`, `b3428`, `b3429`, `b3430`, `b3431`, `b3432`, `b3433`, `b3434`, `b3435`, `b3437`, `b3438`, `b3440`

### Nationaal Archief, licentie niet vastgelegd (55)

Voorstel: licentie per foto nakijken op nationaalarchief.nl (Anefo is meestal CC0, een deel CC BY-SA); CC0 → `toestemming` invullen, CC BY-SA → licentie in `bron`, maker in `fotograaf`, link in `bron_url`.

- 47× Anefo / Nationaal Archief, #.##.##.##, bestanddeel ###-####-
- 3× Anefo / Nationaal Archief, #.##.##.##, bestanddeel ###-####
- 2× onbekend (lijkt een persfoto van Anefo/Nationaal Archief – nog te bevestigen)
- 2× Anefo / Nationaal Archief, bestanddeel ###-####
- 1× Anefo / Nationaal Archief (bestanddeel ###-####)

Records: `b0064`, `b0117`, `b0118`, `b0828`, `b0831`, `b0834`, `b0838`, `b0839`, `b0840`, `b0841`, `b0842`, `b0843`, `b0876`, `b0877`, `b0878`, `b0881`, `b0882`, `b0883`, `b0884`, `b0893`, `b0894`, `b0895`, `b0898`, `b0905`, `b0906`, `b0908`, `b0909`, `b0910`, `b0912`, `b0913`, `b0915`, `b0916`, `b0917`, `b0918`, `b0919`, `b0920`, `b0921`, `b0922`, `b0929`, `b0930`, `b0931`, `b0934`, `b0960`, `b0961`, `b0962`, `b0963`, `b0964`, `b0965`, `b1032`, `b1033`, `b1034`, `b1042`, `b1043`, `b1044`, `b1054`

### Boekscan, titel onbekend (12)

Voorstel: titel van het boek aanvullen; is het het jubileumboek (1978), dan geldt de toestemming van VVV '03.

- 12× Boekscan, titel van het boek nog aan te vullen

Records: `b0971`, `b0972`, `b0975`, `b0976`, `b0979`, `b0980`, `b0987`, `b0995`, `b0996`, `b1000`, `b1001`, `b3510`

### Herkomst onbekend (9)

Voorstel: herkomst nagaan; een bron is verplicht (AFSPRAKEN).

- 8× Herkomst nog aan te vullen
- 1× onbekend (nog aan te vullen)

Records: `b0116`, `b0973`, `b0982`, `b0983`, `b0984`, `b0985`, `b1002`, `b1003`, `b1012`

### Wikimedia Commons, maker en licentie onbekend (5)

Voorstel: bestandspagina op Commons opzoeken (de zoekfunctie gaf 24-12-2026 "too many requests"); bij CC BY(-SA) maker in `fotograaf`, licentie in `bron`, link in `bron_url`; anders offline.

- 3× Wikimedia Commons
- 1× Wikipedia (Wikimedia Commons)
- 1× oud gedrukt portret (herkomst nog aan te vullen, vermoedelijk via Wikipedia)

Records: `b0001`, `b0037`, `b0039`, `b0040`, `b0137`

### Krant zonder titel (niet via Delpher) (5)

Voorstel: krant opzoeken (Delpher); dan valt het onder de Delpher-toestemming.

- 4× Krantenknipsel, krant nog aan te vullen
- 1× Venlosche Courant, ## september ####

Records: `b0138`, `b0974`, `b0977`, `b0978`, `b0986`

### Stadsarchief Venlo (films) (4)

Voorstel: bevestigen dat de toestemming van het Gemeentearchief (niet-commercieel met bronvermelding) ook voor deze films geldt; dan `toestemming` invullen.

- 4× Stadsarchief Venlo

Records: `b3335`, `b3337`, `b3339`, `b3441`

### ANP (persbureau) (3)

Voorstel: ANP-foto's zijn niet vrij: licentie of toestemming vragen aan ANP, of offline (besluit Dave).

- 2× ANP
- 1× ANP (archief VVV-Venlo)

Records: `b0075`, `b1226`, `b1230`

### Tekenaar of maker met auteursrecht (3)

Voorstel: kwartetspel met tekeningen van Dik Duyvensteijn: auteursrecht bij de tekenaar of zijn erven; toestemming vragen of offline.

- 3× kwartetspel met tekeningen van Dik Duyvensteijn (gesigneerd "Dik"); privécollectie

Records: `b1360`, `b1361`, `b1362`

### Andere club (1)

Voorstel: toestemming van PSV is niet vastgelegd: bevestigen of vervangen.

- 1× PSV

Records: `b2677`

## In orde, maar krant of datum nog aanvullen (31)

Delpher vraagt krant en datum als bron; bij deze records ontbreekt de titel of de datum.

`b0817`, `b0818`, `b0821`, `b0824`, `b0844`, `b0896`, `b0897`, `b0991`, `b0992`, `b0997`, `b0998`, `b0999`, `b1004`, `b1005`, `b1007`, `b1008`, `b1009`, `b1010`, `b1022`, `b1142`, `b1166`, `b1179`, `b1180`, `b1181`, `b1182`, `b1183`, `b1184`, `b1185`, `b1186`, `b1191`, `b3312`
