# Onderzoeksopdracht: laatste doelpunten van VVV zonder tweede bron

Je helpt bij de historische database van voetbalclub VVV uit Venlo. Van bijna elk doelpunt in een officieel duel weten we de maker,
de minuut en of het een strafschop of eigen doelpunt was, uit minstens twee bronnen. Bij de doelpunten hieronder rust één van die
gegevens nog op één bron (het eigen archief van de club). We zoeken voor precies dat gegeven een tweede, onafhankelijke bron.

- **Strafschop of eigen doelpunt (76 doelpunten in 65 duels):** wij noemen het doelpunt een strafschop of een eigen doelpunt, maar
  geen andere bron zegt dat. Transfermarkt en voetbal.com geven strafschoppen en eigen doelpunten niet aan; een krant of site die
  alleen de maker noemt, telt hier niet.
- **Minuut of maker (44 doelpunten in 20 duels):** geen andere bron noemt de minuut, of (bij 3 duels) de maker van het doelpunt.

Er zijn 80 duels, verdeeld over 2 rondes van hoogstens 40. De belangrijkste staan vooraan: eerst strafschoppen en eigen
doelpunten van VVV (die staan bij de spelers op de site), dan die van de tegenstander, dan de minuten.

## Zo werk je
1. Doe één ronde per keer en lever na elke ronde het JSON-bestand op (`vvv-doelpunten-ronde1.json`, enz.).
2. Ons scoreverloop staat erbij om te vergelijken, niet als bewijs. Zet `klopt` alleen op `true` als je het antwoord zelf in een
   bron hebt gelezen.
3. Geef per bron de doelpunten die die bron noemt, met minuut, maker en soort zoals de bron ze geeft. Noemt de bron de strafschop
   of het eigen doelpunt niet, zet `soort` dan op `null`: alleen wat er staat, telt.
4. Spreken bronnen elkaar tegen, noem ze dan allemaal en kies niet zelf.
5. Vind je niets, zet `gevonden` op `false`. Verzin niets en vul niets aan uit je geheugen.
6. Zeg per bron of je de krantenpagina zelf hebt gezien of alleen de gescande tekst (OCR). Een zoekresultaat is geen bron.

## Bronnen
- **Tellen niet:** de oude historiesite van VVV, goodoldvenlo.nl, en pagina's die een van die twee overnemen.
- **Tellen niet voor strafschoppen en eigen doelpunten:** Transfermarkt, voetbal.com en worldfootball.net.
- **Al gevonden:** per duel staat in de kolom "Al gevonden" welke bronnen we al hebben; die bevestigen het gevraagde gegeven niet,
  of niet aantoonbaar. Een krant uit die kolom telt wel als je in het artikel leest dat het om een strafschop of eigen doelpunt
  ging, of de minuut ziet: geef die krant dan op met de doelpunten zoals ze er staan.
- **voetbalarchieven.nl** geeft strafschoppen en eigen doelpunten aan (niet de minuten) en telt mee bij duels waar het nog niet in
  "Al gevonden" staat, behalve in seizoen 1997-98: daar vermeldt het geen strafschoppen.
- **Tot ongeveer 1995, Delpher:** zoek van de dag van het duel tot drie dagen erna op "VVV" met de tegenstander. Begin met het
  Limburgsch Dagblad, Het Vrije Volk en de krant uit de streek van de tegenstander. De Volkskrant, Trouw, NRC, Parool, Telegraaf,
  Algemeen Dagblad, Leeuwarder Courant en Nieuwsblad van het Noorden drukken vaak hetzelfde lijstje van het persbureau af en
  tellen samen als één bron.
- **Na 1995:** de clubsite en de historische sites van de tegenstander (statistiekensites van supporters), ESPN, regionale kranten
  (De Limburger, Dagblad De Limburger, De Gelderlander, Tubantia, De Stentor, Brabants Dagblad, BN DeStem, Dagblad van het Noorden,
  Noordhollands Dagblad), RTV-sites (L1, Omroep Brabant, RTV Oost) en wedstrijdverslagen van het persbureau (ANP).
- Neem de link van het artikel zelf op. Bij Delpher is dat de resolver.kb.nl-link.

Zo lees je "Ons scoreverloop": minuut, naam, stand met de thuisclub eerst. (VVV) betekent dat het doelpunt voor VVV telt,
(str.) is een strafschop en (e.d.) een eigen doelpunt. De ID's zijn vast; geef ze ongewijzigd terug.


## Ronde 1 (40 duels)

| ID | Datum | Soort | Duel en uitslag | Ons scoreverloop | Al gevonden | Vraag |
|---|---|---|---|---|---|---|
| D002 | 23-4-1984 | competitie | VVV – FC Wageningen 4-0 | 54' Andreas Brandts (VVV) 1-0; 75' Frank Verbeek (VVV) 2-0; 82' Ger van Rosmalen (VVV) (str.) 3-0; 87' Andreas Brandts (VVV) (str.) 4-0 | Nieuwsblad van het Noorden 1984-04-24, De Volkskrant 1984-04-24, Trouw 1984-04-24, Algemeen Dagblad 1984-04-24 | Was de 3-0 van Ger van Rosmalen (82') een strafschop? Was de 4-0 van Andreas Brandts (87') een strafschop? |
| D006 | 18-8-1984 | competitie | VVV – RBC Roosendaal 6-0 | 39' Mario Verlijsdonk (VVV) 1-0; 54' Mario Verlijsdonk (VVV) 2-0; 75' Remy Reynierse (VVV) (str.) 3-0; 77' Frank Verbeek (VVV) 4-0; 79' Mario Verlijsdonk (VVV) 5-0; 81' Edwin van Berge Henegouwen (VVV) 6-0 | De Volkskrant 1984-08-20, Trouw 1984-08-20, NRC Handelsblad 1984-08-20, Limburgsch Dagblad 1984-08-20 | Was de 3-0 van Remy Reynierse (75') een strafschop? |
| D016 | 10-11-1984 | competitie | VVV – Willem II 3-0 | 32' Frank Verbeek (VVV) 1-0; 76' Edwin van Berge Henegouwen (VVV) 2-0; 82' Remy Reynierse (VVV) (str.) 3-0 | Algemeen Dagblad 1984-11-12, Limburgsch Dagblad 1984-11-12, De Volkskrant 1984-11-12, Trouw 1984-11-12 | Was de 3-0 van Remy Reynierse (82') een strafschop? |
| D020 | 16-12-1984 | competitie | FC Eindhoven – VVV 0-3 | 30' Mario Verlijsdonk (VVV) 0-1; 55' Edwin van Berge Henegouwen (VVV) 0-2; 80' Remy Reynierse (VVV) (str.) 0-3 | De Volkskrant 1984-12-17, Leeuwarder Courant 1984-12-17, Trouw 1984-12-17, Limburgsch Dagblad 1984-12-17, Algemeen Dagblad 1984-12-17 | Was de 0-3 van Remy Reynierse (80') een strafschop? |
| D023 | 2-3-1985 | competitie | VVV – SVV 5-1 | 24' Ger van Rosmalen (VVV) 1-0; 26' Remy Reynierse (VVV) (str.) 2-0; 40' Peter van Velzen 2-1; 56' Remy Reynierse (VVV) (str.) 3-1; 76' Henk Janssen (VVV) 4-1; 79' Frank Verbeek (VVV) 5-1 | De Volkskrant 1985-03-04, Algemeen Dagblad 1985-03-04, Limburgsch Dagblad 1985-03-04, Nieuwsblad van het Noorden 1985-03-04, Leeuwarder Courant 1985-03-04 | Was de 2-0 van Remy Reynierse (26') een strafschop? Was de 3-1 van Remy Reynierse (56') een strafschop? |
| D026 | 23-3-1985 | competitie | VVV – De Graafschap 1-2 | 3' Remy Reynierse (VVV) (str.) 1-0; 6' John Leeuwerik 1-1; 66' John Leeuwerik 1-2 | De Volkskrant 1985-03-25, Algemeen Dagblad 1985-03-25, Trouw 1985-03-25, Limburgsch Dagblad 1985-03-25, Leeuwarder Courant 1985-03-25 | Was de 1-0 van Remy Reynierse (3') een strafschop? |
| D035 | 2-6-1985 | competitie | VVV – FC Eindhoven 2-1 | 58' Mario Verlijsdonk (VVV) 1-0; 87' Ad Bruinen 1-1; 90' Remy Reynierse (VVV) (str.) 2-1 | Nieuwsblad van het Noorden 1985-06-03, Algemeen Dagblad 1985-06-03, De Volkskrant 1985-06-03, Limburgsch Dagblad 1985-06-03, Leeuwarder Courant 1985-06-03 | Was de 2-1 van Remy Reynierse (90') een strafschop? |
| D048 | 2-2-1986 | competitie | Haarlem – VVV 6-3 | 14' Mario Verlijsdonk (VVV) 0-1; 38' Marcel Liesdek 1-1; 42' John Verschoor 2-1; 54' Peter Corbijn (VVV) 2-2; 63' Alwin Leysner (VVV) (e.d.) 2-3; 71' Wim Balm 3-3; 84' Marcel Liesdek 4-3; 88' Piet Keur 5-3; 90' Frans Nijssen (e.d.) 6-3 | voetbal.com, Leeuwarder Courant 1986-02-03, Nieuwsblad van het Noorden 1986-02-03, De Volkskrant 1986-02-03, Limburgsch Dagblad 1986-02-03 | Was de 2-3 (63') een eigen doelpunt van Alwin Leysner? Was de 6-3 (90') een eigen doelpunt van Frans Nijssen? |
| D062 | 20-9-1986 | competitie | VVV – FC Groningen 4-2 | 6' Stan Valckx (VVV) 1-0; 12' Edwin Bakker (VVV) (e.d.) 2-0; 55' Frank Verbeek (VVV) 3-0; 61' Ger van Rosmalen (VVV) 4-0; 67' Edwin Olde Riekerink 4-1; 68' René Eijkelkamp 4-2 | Transfermarkt, voetbal.com, De Volkskrant 1986-09-22, Leeuwarder Courant 1986-09-22, Algemeen Dagblad 1986-09-22, Limburgsch Dagblad 1986-09-22 | Was de 2-0 (12') een eigen doelpunt van Edwin Bakker? |
| D070 | 15-2-1987 | competitie | VVV – Ajax 3-0 | 26' Stan Valckx (VVV) 1-0; 59' Jos Luhukay (VVV) 2-0; 84' Remy Reynierse (VVV) (str.) 3-0 | voetbal.com, Het Vrije Volk 1987-02-16, De Volkskrant 1987-02-16, Nieuwsblad van het Noorden 1987-02-16, NRC Handelsblad 1987-02-16 | Was de 3-0 van Remy Reynierse (84') een strafschop? |
| D082 | 23-8-1987 | competitie | FC Groningen – VVV 1-2 | 39' John Lammers (VVV) 0-1; 70' Remy Reynierse (VVV) (str.) 0-2; 83' Paul Mason 1-2 | Transfermarkt, voetbal.com, Leeuwarder Courant 1987-08-24, Trouw 1987-08-24, Algemeen Dagblad 1987-08-24, Limburgsch Dagblad 1987-08-24, Nieuwsblad van het Noorden 1987-08-24 | Was de 0-2 van Remy Reynierse (70') een strafschop? |
| D091 | 21-11-1987 | competitie | VVV – FC Den Bosch 1-0 | 7' Cor Adriaanse (VVV) (e.d.) 1-0 | voetbal.com, De Volkskrant 1987-11-23, Leeuwarder Courant 1987-11-23, Algemeen Dagblad 1987-11-23, Limburgsch Dagblad 1987-11-23 | Was de 1-0 (7') een eigen doelpunt van Cor Adriaanse? |
| D104 | 4-4-1988 | competitie | VVV – Fortuna Sittard 3-1 | 1' Raymond Libregts (VVV) 1-0; 52' Jos Luhukay (VVV) 2-0; 57' Remy Reynierse (VVV) (str.) 3-0; 78' Wim Koevermans 3-1 | Transfermarkt, De Volkskrant 1988-04-05, Leeuwarder Courant 1988-04-05, Het Vrije Volk 1988-04-05, De Telegraaf 1988-04-05 | Was de 3-0 van Remy Reynierse (57') een strafschop? |
| D281 | 17-12-1994 | competitie | Heracles Almelo – VVV 4-2 | 53' Klaas Vink 1-0; 55' Klaas Vink 2-0; 57' Gerald Sibon (VVV) 2-1; 59' Klaas Vink 3-1; 66' Klaas Vink 4-1; 68' Gerald Sibon (VVV) (str.) 4-2 | Transfermarkt, De Volkskrant 1994-12-19, Algemeen Dagblad 1994-12-19, Nieuwsblad van het Noorden 1994-12-19, Leeuwarder Courant 1994-12-19 | Was de 4-2 van Gerald Sibon (68') een strafschop? |
| D289 | 8-3-1995 | competitie | VVV – RBC Roosendaal 2-2 | 14' Gerald Sibon (VVV) (str.) 1-0; 25' Jimmy Simons 1-1; 39' Jimmy Simons 1-2; 78' Ivo Cattenstart (VVV) 2-2 | Transfermarkt, De Volkskrant 1995-03-09, Trouw 1995-03-09, Het Parool 1995-03-09 | Was de 1-0 van Gerald Sibon (14') een strafschop? |
| D296 | 29-4-1995 | competitie | Telstar – VVV 2-4 | 18' Roberto Verhagen 1-0; 31' Gerald Sibon (VVV) 1-1; 37' Marcos Vampeta (VVV) 1-2; 40' Rini van Roon 2-2; 61' Marcos Vampeta (VVV) 2-3; 63' Gerald Sibon (VVV) (str.) 2-4 | Transfermarkt, Algemeen Dagblad 1995-05-01, Trouw 1995-05-01, Het Parool 1995-05-01 | Was de 2-4 van Gerald Sibon (63') een strafschop? |
| M35 | 17-6-1995 | nacompetitie | VVV – AZ 3-4 | 6' John Mutsaers 0-1; 34' Bernard Ayree 0-2; 44' Robert van Dam 0-3; 57' Dick Kooijman 0-4; 72' Juno Verberne (VVV) 1-4; 75' Pol van Boekel (VVV) 2-4; 86' Dogan Corneille (VVV) (str.) 3-4 | Transfermarkt, Wikipedia: Eerste divisie 1994/95 (nacompetitie)/Wedstrijden | Was de 3-4 van Dogan Corneille (86') een strafschop? |
| D363 | 30-8-1997 | competitie | VVV – PEC Zwolle 1-1 | 66' Edward Linskens (VVV) (str.) 1-0; 69' Jussi Nuorela 1-1 | Transfermarkt, voetbalarchieven.nl | Was de 1-0 van Edward Linskens (66') een strafschop? |
| D374 | 8-11-1997 | competitie | VVV – Excelsior 1-1 | 43' Chaly Jones 0-1; 82' Edward Linskens (VVV) (str.) 1-1 | Transfermarkt, voetbal.com, voetbalarchieven.nl | Was de 1-1 van Edward Linskens (82') een strafschop? |
| D375 | 15-11-1997 | competitie | TOP Oss – VVV 0-3 | 32' Edward Linskens (VVV) 0-1; 40' Edward Linskens (VVV) (str.) 0-2; 89' Michael Evans (VVV) 0-3 | Transfermarkt, voetbal.com, voetbalarchieven.nl | Was de 0-2 van Edward Linskens (40') een strafschop? |
| D392 | 2-5-1998 | competitie | Helmond Sport – VVV 1-2 | 13' Peter Hofstede (str.) 1-0; 37' Dogan Corneille (VVV) 1-1; 67' Edward Linskens (VVV) (str.) 1-2 | Transfermarkt, voetbal.com, voetbalarchieven.nl | Was de 1-0 van Peter Hofstede (13') een strafschop? Was de 1-2 van Edward Linskens (67') een strafschop? |
| M49 | 11-9-2010 | competitie | VVV – FC Twente 1-2 | 29' Bryan Ruiz 0-1; 42' Patrick Paauwe (VVV) (str.) 1-1; 70' Roberto Rosales 1-2 | Transfermarkt, Wikipedia: VVV-Venlo in het seizoen 2010/11 (mannen) | Was de 1-1 van Patrick Paauwe (42') een strafschop? |
| M51 | 30-10-2010 | competitie | VVV – FC Groningen 3-5 | 8' Tim Matavz 0-1; 12' Balázs Tóth (VVV) 1-1; 27' Gonzalo García 1-2; 50' Achmed Ahahaoui (VVV) (str.) 2-2; 56' Ferry de Regt (e.d.) 2-3; 66' Tim Matavz 2-4; 75' Koen van de Laak 2-5; 86' Michael Uchebo (VVV) 3-5 | Transfermarkt, Wikipedia: VVV-Venlo in het seizoen 2010/11 (mannen) | Was de 2-2 van Achmed Ahahaoui (50') een strafschop? Was de 2-3 (56') een eigen doelpunt van Ferry de Regt? |
| M52 | 5-11-2010 | competitie | Willem II – VVV 1-4 | 24' Ruud Boymans (VVV) (str.) 0-1; 49' Ruud Boymans (VVV) (str.) 0-2; 53' Balázs Tóth (VVV) 0-3; 75' Diogo Viana (VVV) 0-4; 86' Maceo Rigters 1-4 | Transfermarkt, Wikipedia: VVV-Venlo in het seizoen 2010/11 (mannen) | Was de 0-1 van Ruud Boymans (24') een strafschop? Was de 0-2 van Ruud Boymans (49') een strafschop? |
| M53 | 14-11-2010 | competitie | VVV – Vitesse 1-5 | 11' Wiljan Pluim 0-1; 31' Julian Jenner 0-2; 77' Ruud Boymans (VVV) (str.) 1-2; 85' Marcus Pedersen 1-3; 86' Marcus Pedersen 1-4; 89' Ismail Aissati 1-5 | Transfermarkt, Wikipedia: VVV-Venlo in het seizoen 2010/11 (mannen) | Was de 1-2 van Ruud Boymans (77') een strafschop? |
| M56 | 9-4-2011 | competitie | VVV – NEC 1-4 | 22' Lorenzo Davids 0-1; 58' John Goossens 0-2; 61' Björn Vleminckx 0-3; 81' John Goossens 0-4; 90' Ahmed Musa (VVV) (str.) 1-4 | Transfermarkt, Wikipedia: VVV-Venlo in het seizoen 2010/11 (mannen) | Was de 1-4 van Ahmed Musa (90') een strafschop? |
| M58 | 29-5-2011 | nacompetitie | VVV – PEC Zwolle 2-2 | 25' Sjoerd Ars (str.) 0-1; 45' Balázs Tóth (VVV) (str.) 1-1; 59' Nassir Maachi 1-2; 87' Ahmed Musa (VVV) 2-2 | Transfermarkt, Wikipedia: VVV-Venlo in het seizoen 2010/11 (mannen) | Was de 0-1 van Sjoerd Ars (25') een strafschop? Was de 1-1 van Balázs Tóth (45') een strafschop? |
| M62 | 11-12-2011 | competitie | VVV – Roda JC Kerkrade 2-0 | 45' Barry Maguire (VVV) (str.) 1-0; 83' Bryan Linssen (VVV) 2-0 | Transfermarkt, Wikipedia: VVV-Venlo in het seizoen 2011/12 (mannen) | Was de 1-0 van Barry Maguire (45') een strafschop? |
| M66 | 28-4-2012 | competitie | VVV – ADO Den Haag 2-1 | 5' Barry Maguire (VVV) 1-0; 19' Kenneth Omeruo 1-1; 22' Kenneth Omeruo (VVV) (e.d.) 2-1 | Transfermarkt, Wikipedia: VVV-Venlo in het seizoen 2011/12 (mannen) | Was de 2-1 (22') een eigen doelpunt van Kenneth Omeruo? |
| M67 | 20-5-2012 | nacompetitie | VVV – Helmond Sport 2-2 | 5' Danny Holla (VVV) 1-0; 9' Sebastian Stachnik 1-1; 14' Zarko Grabovac 1-2; 68' Danny Holla (VVV) (str.) 2-2 | Transfermarkt, Wikipedia: VVV-Venlo in het seizoen 2011/12 (mannen) | Was de 2-2 van Danny Holla (68') een strafschop? |
| M68 | 16-9-2016 | competitie | Helmond Sport – VVV 2-1 | 82' Teije ten Den (str.) 1-0; 85' Vito van Crooij (VVV) (str.) 1-1; 87' Furhgill Zeldenrust 2-1 | Transfermarkt, Wikipedia: VVV-Venlo in het seizoen 2016/17 | Was de 1-0 van Teije ten Den (82') een strafschop? Was de 1-1 van Vito van Crooij (85') een strafschop? |
| M69 | 13-9-2020 | competitie | FC Emmen – VVV 3-5 | 4' Robbert de Vos 1-0; 49' Marko Kolar 2-0; 50' Giorgos Giakoumakis (VVV) 2-1; 65' Giorgos Giakoumakis (VVV) (str.) 2-2; 72' Giorgos Giakoumakis (VVV) 2-3; 76' Nikolai Laursen 3-3; 90' Caner Cavlan (VVV) (e.d.) 3-4; 90' Jafar Arias (VVV) 3-5 | Transfermarkt, Wikipedia: VVV-Venlo in het seizoen 2020/21 | Was de 2-2 van Giorgos Giakoumakis (65') een strafschop? Was de 3-4 (90') een eigen doelpunt van Caner Cavlan? |
| M20 | 11-3-1987 | beker | VVV – Fortuna Sittard 1-2 | 8' Remy Reynierse (VVV) (str.) 1-0; 12' Frans Thijssen (str.) 1-1; 29' John Linford 1-2 | Transfermarkt, Wikipedia: VVV in het seizoen 1986/87 | Was de 1-0 van Remy Reynierse (8') een strafschop? Was de 1-1 van Frans Thijssen (12') een strafschop? |
| M32 | 20-8-1994 | beker | Panningen – VVV 2-3 | 5' Thijs Doensen 1-0; 47' Thijs Doensen 2-0; 74' Jay Driessen (VVV) (str.) 2-1; 83' Nico van der Meer (VVV) 2-2; 87' Gerald Sibon (VVV) 2-3 | Transfermarkt, Wikipedia: VVV in het seizoen 1994/95 | Was de 2-1 van Jay Driessen (74') een strafschop? |
| M34 | 3-9-1994 | beker | SV Meerssen – VVV 2-4 | 10' Gerald Sibon (VVV) 0-1; 15' Dogan Corneille (VVV) 0-2; 36' Gerald Sibon (VVV) 0-3; 72' Ivo Dahlmans 1-3; 77' Dogan Corneille (VVV) (str.) 1-4; 79' Hans Ploemen 2-4 | Wikipedia: VVV in het seizoen 1994/95 | Was de 1-4 van Dogan Corneille (77') een strafschop? In welke minuut viel de 2-4 van Hans Ploemen (wij: 79')? |
| M38 | 31-8-1996 | beker | Bennekom – VVV 0-4 | 6' Milko Pieren (VVV) 0-1; 53' Edgar van der Roer (VVV) 0-2; 80' John de Wolf (VVV) (str.) 0-3; 86' Michael Evans (VVV) 0-4 | Wikipedia: VVV in het seizoen 1996/97 | Was de 0-3 van John de Wolf (80') een strafschop? In welke minuut viel de 0-1 van Milko Pieren (wij: 6')? In welke minuut viel de 0-2 van Edgar van der Roer (wij: 53')? In welke minuut viel de 0-3 van John de Wolf (wij: 80')? In welke minuut viel de 0-4 van Michael Evans (wij: 86')? |
| M44 | 7-8-1999 | beker | DOVO – VVV 2-2 | 50' Maurice Graef (VVV) 0-1; 60' Teus Wenneker 1-1; 65' Maurice Graef (VVV) (str.) 1-2; 89' Barry Roestenburg 2-2 | Wikipedia: VVV in het seizoen 1999/00 | Was de 1-2 van Maurice Graef (65') een strafschop? |
| M48 | 24-9-2008 | beker | VVV – FC Volendam 2-3 | 52' Jack Tuyp 0-1; 64' Ferry de Regt (VVV) 1-1; 73' Mathieu Boots 1-2; 90' Marnix Kolder (VVV) (str.) 2-2; 97' Cecilio Lopes 2-3 | Transfermarkt, Wikipedia: VVV-Venlo in het seizoen 2008/09, ESPN | Was de 2-2 van Marnix Kolder (90') een strafschop? |
| D013 | 7-10-1984 | competitie | RKC Waalwijk – VVV 4-1 | 18' Mario Verlijsdonk (VVV) 0-1; 36' Ger van Rosmalen (e.d.) 1-1; 51' Ad van de Wiel 2-1; 59' Janus van Gelder 3-1; 73' Janus van Gelder 4-1 | Leeuwarder Courant 1984-10-08, Nieuwsblad van het Noorden 1984-10-08, De Volkskrant 1984-10-08, Trouw 1984-10-08, Algemeen Dagblad 1984-10-08 | Was de 1-1 (36') een eigen doelpunt van Ger van Rosmalen? |
| D029 | 13-4-1985 | competitie | VVV – RKC Waalwijk 4-1 | 33' Hans Smulders (VVV) 1-0; 67' Frank Verbeek (VVV) 2-0; 76' Guido Kopp (VVV) 3-0; 81' Frank Verbeek (VVV) 4-0; 87' Albert Bruurmijn (str.) 4-1 | De Volkskrant 1985-04-15, Trouw 1985-04-15, Algemeen Dagblad 1985-04-15, Limburgsch Dagblad 1985-04-15, Leeuwarder Courant 1985-04-15 | Was de 4-1 van Albert Bruurmijn (87') een strafschop? |

## Ronde 2 (40 duels)

| ID | Datum | Soort | Duel en uitslag | Ons scoreverloop | Al gevonden | Vraag |
|---|---|---|---|---|---|---|
| M19 | 21-4-1985 | competitie | Vitesse – VVV 3-0 | 2' Richard Budding (str.) 1-0; 28' Henry Pelleboer 2-0; 62' Klaus Granlund 3-0 | Transfermarkt, Wikipedia: Eerste divisie 1984/85/Wedstrijden | Was de 1-0 van Richard Budding (2') een strafschop? |
| D061 | 6-9-1986 | competitie | SC Veendam – VVV 1-1 | 16' Frank Berghuis (VVV) 0-1; 26' Edwin van Berge Henegouwen (e.d.) 1-1 | voetbal.com, De Volkskrant 1986-09-08, Algemeen Dagblad 1986-09-08, Het Vrije Volk 1986-09-08, Limburgsch Dagblad 1986-09-08 | Was de 1-1 (26') een eigen doelpunt van Edwin van Berge Henegouwen? |
| M22 | 29-5-1988 | nacompetitie | Willem II – VVV 4-1 | 10' Kevin Maddock 1-0; 20' Raymond Libregts (VVV) 1-1; 32' Frank van Straalen (str.) 2-1; 44' Fons Mallien 3-1; 90' Bud Brocken 4-1 | Limburgsch Dagblad 1988-05-30, De Telegraaf 1988-05-30, Het Parool 1988-05-30, Nieuwsblad van het Noorden 1988-05-30, Trouw 1988-05-30, Transfermarkt | Was de 2-1 van Frank van Straalen (32') een strafschop? |
| M23 | 16-8-1989 | competitie | VVV – SC Veendam 0-1 | 2' Willem Brouwer (str.) 0-1 | Transfermarkt, Wikipedia: Eerste divisie 1989/90/Wedstrijden | Was de 0-1 van Willem Brouwer (2') een strafschop? |
| M25 | 14-4-1990 | competitie | FC Emmen – VVV 2-0 | 28' Jan de Jonge (str.) 1-0; 76' Herman Scherpen 2-0 | Transfermarkt, Wikipedia: Eerste divisie 1989/90/Wedstrijden | Was de 1-0 van Jan de Jonge (28') een strafschop? |
| M30 | 5-3-1994 | competitie | Willem II – VVV 3-0 | 15' Marc van Hintum (str.) 1-0; 20' Marc Latupeirissa 2-0; 78' Earnest Stewart 3-0 | Wikipedia: Eredivisie 1993/94/Wedstrijden | Was de 1-0 van Marc van Hintum (15') een strafschop? Wie maakte de 1-0 en in welke minuut (wij: Marc van Hintum 15')? Wie maakte de 2-0 en in welke minuut (wij: Marc Latupeirissa 20')? Wie maakte de 3-0 en in welke minuut (wij: Earnest Stewart 78')? |
| M31 | 4-4-1994 | competitie | Vitesse – VVV 4-0 | 45' Phillip Cocu 1-0; 66' Willem Korsten 2-0; 74' Bart Latuheru 3-0; 77' Hans Gillhaus (str.) 4-0 | Transfermarkt, Wikipedia: Eredivisie 1993/94/Wedstrijden | Was de 4-0 van Hans Gillhaus (77') een strafschop? |
| D291 | 18-3-1995 | competitie | Fortuna Sittard – VVV 2-0 | 46' Roland Vroomans (str.) 1-0; 69' Roland Vroomans 2-0 | De Volkskrant 1995-03-20, Algemeen Dagblad 1995-03-20, Het Parool 1995-03-20 | Was de 1-0 van Roland Vroomans (46') een strafschop? |
| D298 | 13-5-1995 | competitie | ADO Den Haag – VVV 5-0 | 44' Marcel Koning 1-0; 47' Marcel Koning 2-0; 56' Harry van der Laan (str.) 3-0; 66' Hennie de Romijn 4-0; 76' Rick Hoogendorp 5-0 | Transfermarkt, De Volkskrant 1995-05-15 | Was de 3-0 van Harry van der Laan (56') een strafschop? |
| D369 | 4-10-1997 | competitie | VVV – FC Den Bosch 1-1 | 61' Thijs Waterink (str.) 0-1; 83' Maurice Graef (VVV) 1-1 | Transfermarkt, voetbalarchieven.nl | Was de 0-1 van Thijs Waterink (61') een strafschop? |
| D370 | 10-10-1997 | competitie | ADO Den Haag – VVV 4-0 | 17' Dennis Iliohan 1-0; 27' Dik Heesen (str.) 2-0; 73' Marcel Karlas 3-0; 89' Michel Groenteman 4-0 | Transfermarkt, voetbalarchieven.nl | Was de 2-0 van Dik Heesen (27') een strafschop? |
| D377 | 29-11-1997 | competitie | SC Cambuur – VVV 2-1 | 33' Harry van der Laan (str.) 1-0; 40' Leonard van Utrecht 2-0; 52' Dogan Corneille (VVV) 2-1 | Transfermarkt, voetbalarchieven.nl | Was de 1-0 van Harry van der Laan (33') een strafschop? |
| M50 | 19-9-2010 | competitie | FC Utrecht – VVV 3-2 | 16' Ruud Boymans (VVV) 0-1; 27' Ricky van Wolfswinkel (str.) 1-1; 72' Ruud Boymans (VVV) 1-2; 78' Ricky van Wolfswinkel 2-2; 84' Nana Asare 3-2 | Transfermarkt, Wikipedia: VVV-Venlo in het seizoen 2010/11 (mannen) | Was de 1-1 van Ricky van Wolfswinkel (27') een strafschop? |
| M55 | 5-3-2011 | competitie | Vitesse – VVV 2-0 | 48' Marco van Ginkel 1-0; 90' Ferry de Regt (e.d.) 2-0 | Transfermarkt, Wikipedia: VVV-Venlo in het seizoen 2010/11 (mannen) | Was de 2-0 (90') een eigen doelpunt van Ferry de Regt? |
| M57 | 26-5-2011 | nacompetitie | PEC Zwolle – VVV 1-2 | 70' Michael Uchebo (VVV) 0-1; 79' Michael Uchebo (VVV) 0-2; 88' Arne Slot (str.) 1-2 | Transfermarkt, Wikipedia: VVV-Venlo in het seizoen 2010/11 (mannen) | Was de 1-2 van Arne Slot (88') een strafschop? |
| M59 | 13-8-2011 | competitie | Vitesse – VVV 4-0 | 5' Marco van Ginkel 1-0; 14' Marcel Meeuwis (e.d.) 2-0; 51' Wilfried Bony 3-0; 89' Giorgi Chanturia 4-0 | Transfermarkt, Wikipedia: VVV-Venlo in het seizoen 2011/12 (mannen) | Was de 2-0 (14') een eigen doelpunt van Marcel Meeuwis? |
| M60 | 16-10-2011 | competitie | Feyenoord – VVV 4-0 | 31' John Guidetti (str.) 1-0; 50' John Guidetti (str.) 2-0; 52' Karim El Ahmadi 3-0; 83' Ricky van Haaren 4-0 | Transfermarkt, Wikipedia: VVV-Venlo in het seizoen 2011/12 (mannen) | Was de 1-0 van John Guidetti (31') een strafschop? Was de 2-0 van John Guidetti (50') een strafschop? |
| M61 | 28-10-2011 | competitie | NAC Breda – VVV 3-1 | 4' Eric Botteghin 1-0; 5' Bryan Linssen (VVV) 1-1; 26' Donny Gorter (str.) 2-1; 44' Ömer Bayram 3-1 | Transfermarkt, Wikipedia: VVV-Venlo in het seizoen 2011/12 (mannen) | Was de 2-1 van Donny Gorter (26') een strafschop? |
| M63 | 29-1-2012 | competitie | RKC Waalwijk – VVV 4-0 | 29' Evander Sno (str.) 1-0; 31' Frank van Mosselveld 2-0; 80' Robert Braber 3-0; 90' Rick ten Voorde 4-0 | Transfermarkt, Wikipedia: VVV-Venlo in het seizoen 2011/12 (mannen) | Was de 1-0 van Evander Sno (29') een strafschop? |
| M64 | 3-3-2012 | competitie | VVV – NAC Breda 2-1 | 56' Ismo Vorstermans (e.d.) 0-1; 85' Robert Cullen (VVV) 1-1; 87' Maya Yoshida (VVV) 2-1 | Transfermarkt, Wikipedia: VVV-Venlo in het seizoen 2011/12 (mannen) | Was de 0-1 (56') een eigen doelpunt van Ismo Vorstermans? |
| M65 | 9-3-2012 | competitie | Roda JC Kerkrade – VVV 3-1 | 39' Maya Yoshida (VVV) 0-1; 51' Sanharib Malki 1-1; 60' Davy de Beule 2-1; 86' Sanharib Malki (str.) 3-1 | Transfermarkt, Wikipedia: VVV-Venlo in het seizoen 2011/12 (mannen) | Was de 3-1 van Sanharib Malki (86') een strafschop? |
| M18 | 13-11-1982 | beker | VVV – Sparta Rotterdam 2-2 | 2' Mario Verlijsdonk (VVV) 1-0; 47' Frank Verbeek (VVV) 2-0; 72' Mat Bours (e.d.) 2-1; 80' Wout Holverda 2-2 | Algemeen Dagblad 1982-11-15, Leeuwarder Courant 1982-11-15 | Was de 2-1 (72') een eigen doelpunt van Mat Bours? In welke minuut viel de 1-0 van Mario Verlijsdonk (wij: 2')? In welke minuut viel de 2-0 van Frank Verbeek (wij: 47')? In welke minuut viel de 2-1 van Mat Bours (wij: 72')? In welke minuut viel de 2-2 van Wout Holverda (wij: 80')? |
| M24 | 9-12-1989 | beker | FC Den Bosch – VVV 1-0 | 115' Jeroen Boere (e.d.) 1-0 | Transfermarkt, Wikipedia: VVV in het seizoen 1989/90 | Was de 1-0 (115') een eigen doelpunt van Jeroen Boere? |
| M36 | 28-2-1996 | beker | VVV – Roda JC Kerkrade 0-2 | 17' Maurice Graef 0-1; 80' Johan de Kock (str.) 0-2 | Transfermarkt, Wikipedia: VVV in het seizoen 1995/96 | Was de 0-2 van Johan de Kock (80') een strafschop? |
| M42 | 11-8-1998 | beker | VVV – MVV Maastricht 1-1 | 40' Maurice Hofman (VVV) 1-0; 45' Jerry de Jong (str.) 1-1 | Wikipedia: VVV in het seizoen 1998/99 | Was de 1-1 van Jerry de Jong (45') een strafschop? In welke minuut viel de 1-0 van Maurice Hofman (wij: 40')? In welke minuut viel de 1-1 van Jerry de Jong (wij: 45')? |
| M28 | 11-9-1993 | competitie | SC Heerenveen – VVV 1-0 | 85' Piet Keur 1-0 | Wikipedia: Eredivisie 1993/94/Wedstrijden | Wie maakte de 1-0 en in welke minuut (wij: Piet Keur 85')? |
| M29 | 19-2-1994 | competitie | Go Ahead Eagles – VVV 2-0 | 49' Gijs Steinmann 1-0; 90' Toine Rorije 2-0 | Wikipedia: Eredivisie 1993/94/Wedstrijden | Wie maakte de 1-0 en in welke minuut (wij: Gijs Steinmann 49')? Wie maakte de 2-0 en in welke minuut (wij: Toine Rorije 90')? |
| M54 | 19-1-2011 | competitie | VVV – FC Utrecht 1-2 | 37' Frank Demouge 0-1; 38' Ken Leemans (VVV) 1-1; 90' Atilla Yildirim 1-2 | Wikipedia: VVV-Venlo in het seizoen 2010/11 (mannen) | In welke minuut viel de 0-1 van Frank Demouge (wij: 37')? In welke minuut viel de 1-1 van Ken Leemans (wij: 38')? In welke minuut viel de 1-2 van Atilla Yildirim (wij: 90')? |
| M21 | 14-11-1987 | beker | VVV – Haarlem 2-2 | 53' John Lammers (VVV) 1-0; 66' Rini van Roon 1-1; 74' Cees Baas 1-2; 88' Stan Valckx (VVV) 2-2 | Wikipedia: VVV in het seizoen 1987/88 | In welke minuut viel de 1-1 van Rini van Roon (wij: 66')? In welke minuut viel de 1-2 van Cees Baas (wij: 74')? In welke minuut viel de 2-2 van Stan Valckx (wij: 88')? |
| M26 | 16-11-1991 | beker | VVV – FC Den Bosch 1-1 | 79' Maurice Graef (VVV) 1-0; 90' Jos van Eck 1-1 | Wikipedia: VVV in het seizoen 1991/92 | In welke minuut viel de 1-0 van Maurice Graef (wij: 79')? In welke minuut viel de 1-1 van Jos van Eck (wij: 90')? |
| M27 | 26-2-1992 | beker | VVV – Sparta Rotterdam 2-2 | 13' Stefan Venetiaan (VVV) 1-0; 34' Mitchell van der Gaag 1-1; 107' Pieter van Leenders (VVV) 2-1; 119' Gérard de Nooijer 2-2 | Wikipedia: VVV in het seizoen 1991/92 | In welke minuut viel de 1-0 van Stefan Venetiaan (wij: 13')? In welke minuut viel de 2-1 van Pieter van Leenders (wij: 107')? |
| M33 | 23-8-1994 | beker | VVV – MVV Maastricht 1-1 | 8' Roberto Lanckohr 0-1; 36' Dogan Corneille (VVV) 1-1 | Wikipedia: VVV in het seizoen 1994/95 | In welke minuut viel de 0-1 van Roberto Lanckohr (wij: 8')? |
| M37 | 17-8-1996 | beker | NEC – VVV 1-0 | 7' Maurice Graef 1-0 | Wikipedia: VVV in het seizoen 1996/97 | In welke minuut viel de 1-0 van Maurice Graef (wij: 7')? |
| M39 | 12-8-1997 | beker | VVV – Fortuna Sittard 0-2 | 73' Michael Jeffrey 0-1; 75' Patrick Paauwe 0-2 | Wikipedia: VVV in het seizoen 1997/98 | In welke minuut viel de 0-1 van Michael Jeffrey (wij: 73')? In welke minuut viel de 0-2 van Patrick Paauwe (wij: 75')? |
| M40 | 16-8-1997 | beker | BVV – VVV 2-1 | 38' Wagenaar 1-0; 68' Winston Bakboord (VVV) 1-1; 70' Wagenaar 2-1 | Wikipedia: VVV in het seizoen 1997/98 | In welke minuut viel de 1-0 van Wagenaar (wij: 38')? |
| M41 | 27-8-1997 | beker | Jong PSV – VVV 3-1 | 14' Ismail Ayaz 1-0; 18' Robbie Wielaert 2-0; 56' Claudio 3-0; 75' Michael Evans (VVV) 3-1 | Wikipedia: VVV in het seizoen 1997/98 | In welke minuut viel de 3-1 van Michael Evans (wij: 75')? |
| M43 | 15-8-1998 | beker | Panningen – VVV 0-6 | 33' Pol van Boekel (VVV) 0-1; 45' Maurice Graef (VVV) 0-2; 47' Edwin Linssen (VVV) 0-3; 76' Maurice Graef (VVV) 0-4; 87' Maurice Hofman (VVV) 0-5; 89' Lennart Nederkoorn (VVV) 0-6 | Wikipedia: VVV in het seizoen 1998/99 | In welke minuut viel de 0-1 van Pol van Boekel (wij: 33')? In welke minuut viel de 0-2 van Maurice Graef (wij: 45')? In welke minuut viel de 0-3 van Edwin Linssen (wij: 47')? In welke minuut viel de 0-4 van Maurice Graef (wij: 76')? In welke minuut viel de 0-5 van Maurice Hofman (wij: 87')? In welke minuut viel de 0-6 van Lennart Nederkoorn (wij: 89')? |
| M45 | 22-8-2000 | beker | Panningen – VVV 0-2 | 13' Rob Zegers (VVV) 0-1; 64' Niki Leferink (VVV) 0-2 | Wikipedia: VVV in het seizoen 2000/01 | In welke minuut viel de 0-1 van Rob Zegers (wij: 13')? |
| M46 | 10-8-2002 | beker | Gemert – VVV 2-2 | 15' Roel van Lankveld 1-0; 23' Ahmed Ammi (VVV) 1-1; 55' Ahmed Ammi (VVV) 1-2; 60' Bas van der Reijken 2-2 | Wikipedia: VVV in het seizoen 2002/03 | In welke minuut viel de 1-2 van Ahmed Ammi (wij: 55')? |
| M47 | 3-12-2002 | beker | VVV – AGOVV Apeldoorn 1-2 | 43' Santinho Lopes Monteiro 0-1; 44' Christophe Geebelen (VVV) 1-1; 89' Jurrick Juliana 1-2 | Wikipedia: VVV in het seizoen 2002/03 | In welke minuut viel de 0-1 van Santinho Lopes Monteiro (wij: 43')? In welke minuut viel de 1-1 van Christophe Geebelen (wij: 44')? In welke minuut viel de 1-2 van Jurrick Juliana (wij: 89')? |

## Antwoordformaat
Lever per ronde één bestand: `vvv-doelpunten-ronde1.json` en `vvv-doelpunten-ronde2.json`. Neem
elk ID van die ronde op, ook als je niets vond.

```json
[
  {
    "id": "D002",
    "datum": "23-4-1984",
    "gevonden": true,
    "klopt": true,
    "antwoord": "korte zin die de vraag beantwoordt",
    "bronnen": [
      {"naam": "Limburgsch Dagblad", "datum": "1984-04-24", "titel": "kop", "link": "https://...", "gelezen": "pagina",
       "doelpunten": [
         {"minuut": "82", "speler": "naam volgens de bron", "vvv": true, "soort": "strafschop", "stand": "3-0"}
       ]}
    ],
    "opmerking": ""
  }
]
```
Zet de doelpunten bij de bron die ze noemt, niet in één lijst voor alle bronnen samen, en geef de hele lijst van die bron, niet
alleen het gevraagde doelpunt. `soort` is `strafschop`, `eigen doelpunt` of `null`. `vvv` is `true` als het doelpunt voor VVV
telt. `stand` heeft de thuisclub eerst. Noemt een bron geen minuut, zet dan `null`. `gelezen` is `pagina` of `OCR`.

Sluit elke ronde af met drie aantallen: bevestigd, afwijkend en niet gevonden.
