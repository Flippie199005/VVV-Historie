"""Tests voor het publicatiefilter (pipeline/publicatie.py; chat C, besluit Dave 29-12-2026). Geen netwerk."""
import publicatie as pub

fouten = 0
def gelijk(invoer, verwacht):
    global fouten
    uit = pub.schoon(invoer)
    if uit != verwacht:
        fouten += 1; print(f'FOUT\n  in:   {invoer}\n  uit:  {uit}\n  wil:  {verwacht}')

D = '22-12-2026'
# besluit Dave <datum> verdwijnt als geheel, met nette haakjes en leestekens
gelijk(f'Gespeeld over 2x30 minuten (regel Zilveren Bal, besluit Dave {D}).', 'Gespeeld over 2x30 minuten (regel Zilveren Bal).')
gelijk(f'Meerderheid van de bronnen geeft 5-3; besluit Dave {D}.', 'Meerderheid van de bronnen geeft 5-3.')
gelijk(f'Regel toeschouwers (besluit Dave {D}): de site volgt Transfermarkt.', 'Regel toeschouwers: de site volgt Transfermarkt.')
gelijk(f'Promotiecompetitie (besluit Dave {D}; eerder als vriendschappelijk ingevoerd).', 'Promotiecompetitie (eerder als vriendschappelijk ingevoerd).')
gelijk(f'daarom niet ingevuld (besluit Dave {D}: open laten).', 'daarom niet ingevuld (open laten).')
gelijk(f'Besluit Dave {D}: Th. Holthuysen is Thei Holthuysen.', 'Th. Holthuysen is Thei Holthuysen.')
gelijk(f'Opgenomen als niet-tellend duel op besluit Dave {D}.', 'Opgenomen als niet-tellend duel.')
gelijk(f'Afgewogen bij besluit Dave {D}: drie krantenverslagen.', 'Afgewogen: drie krantenverslagen.')
gelijk(f'dezelfde als de oud-speler (bevestigd door Dave {D}). Volgens de clubsite.', 'dezelfde als de oud-speler. Volgens de clubsite.')
gelijk(f'het rode logo geldt vanaf 1967-68 (aanwijzing Dave {D}).', 'het rode logo geldt vanaf 1967-68.')
gelijk(f'de koppeling is een besluit van Dave ({D}). Eén bron.', 'de koppeling is een keuze van de redactie. Eén bron.')
gelijk(f'Vier spelers herkend, besluit Dave {D}: Ger van Rosmalen.', 'Vier spelers herkend: Ger van Rosmalen.')
gelijk(f'Beeld van een Duitse clubsite; publicatie op besluit Dave {D}.', 'Beeld van een Duitse clubsite.')
gelijk('liggen in het clubarchief (Dave bekijkt ze).', 'liggen in het clubarchief.')
gelijk('noemt Burhenne invaller (open punt voor Dave: Van Elst wordt nergens genoemd).', 'noemt Burhenne invaller (open punt: Van Elst wordt nergens genoemd).')
# werkdocumenten en bestandsnamen
gelijk('pagina gelezen; onderzoek 24-12-2026 (docs/antwoorden)', 'pagina gelezen')
gelijk('OCR-tekst gelezen; restonderzoek 26-12-2026 (docs/antwoorden); OCR-tekst gelezen', 'OCR-tekst gelezen')
gelijk('volgens bidprentje Gemeentearchief Venlo (Janssen_19930716_133513.pdf).', 'volgens bidprentje Gemeentearchief Venlo.')
gelijk(f'speelplaats overgenomen in stadions.json (neutraal terrein, besluit Dave {D})', 'speelplaats overgenomen (neutraal terrein)')
gelijk('zat in het bestuur [[intern: nog na te vragen bij de club]].', 'zat in het bestuur.')
gelijk('waarmee het duel beslist was. In `pen` dus 3-0.', 'waarmee het duel beslist was. Strafschoppen 3-0.')
# oude site → clubarchief, beheerder → redactie
gelijk('Clubarchief VVV-Venlo (historiesite)', 'Clubarchief VVV-Venlo')
gelijk('Op de historiesite staat hij als Jesper.', 'In het clubarchief staat hij als Jesper.')
gelijk('1963-1964 alleen volgens de oude site.', '1963-1964 alleen volgens het clubarchief.')
gelijk('zoals ook de oude historiesite het geeft.', 'zoals ook het clubarchief het geeft.')
gelijk('beheerder', 'opgave aan de redactie')
gelijk('beheerder (geen bron opgegeven)', 'opgave aan de redactie (geen bron opgegeven)')
gelijk('bidprentje (opgave beheerder 24-12-2026)', 'bidprentje (opgave aan de redactie 24-12-2026)')
gelijk('Facebook (aangeleverd door de beheerder)', 'Facebook (aangeleverd aan de redactie)')
gelijk('cirkel toegevoegd voor de leesbaarheid (wens beheerder 22-12-2026).', 'cirkel toegevoegd voor de leesbaarheid.')
# blijft staan: uitleg voor de lezer, spelers met de voornaam Dave, adressen
for t in ['Koppeling speler-akte waarschijnlijk, niet rechtstreeks bewezen: naam en leeftijd passen, maar de bron noemt VVV niet.',
          'Overleden in Wenen (Wikipedia; één bron).', 'Dave Bulthuis scoorde de 2-1.', 'Assist van Dave Kwakman (Wikipedia).',
          'https://www.openarchieven.nl/gav:1fac6fb7', 'Gelijk (1-1), Brull (rechtsbuiten) viel in.']:
    gelijk(t, t)
# persoons-ID tussen haakjes alleen als het een bekend ID is
pub.zet_ids({'j-tilmans'})
gelijk('Dezelfde persoon als de speler (j-tilmans).', 'Dezelfde persoon als de speler.')
gelijk('Gespeeld op het terrein (oost-west).', 'Gespeeld op het terrein (oost-west).')
pub.zet_ids(set())
gelijk('functies alleen in deze notitie (technische commissie en lid van verdienste hebben nog geen Duitse en Engelse vertaling). Verder.',
       'functies alleen in deze notitie. Verder.')
# schoon_alles: niet op id, url, naam van een speler (p, n); een tekst wordt nooit leeg; lege tekst blijft leeg
o = {'id': 'dave-joosten', 'p': 'Dave Joosten', 'url': 'https://x.nl/besluit Dave', 'note': f'besluit Dave {D}.', 'nr': '',
     'bronnen': ['beheerder'], 'n': 'Dave Eveleens'}
u = pub.schoon_alles(o)
verwacht = {'id': 'dave-joosten', 'p': 'Dave Joosten', 'url': 'https://x.nl/besluit Dave', 'note': 'Uitgezocht door de redactie.', 'nr': '',
            'bronnen': ['opgave aan de redactie'], 'n': 'Dave Eveleens'}
if u != verwacht: fouten += 1; print('FOUT schoon_alles', u)
if pub.interne_resten(u): fouten += 1; print('FOUT interne_resten', pub.interne_resten(u))
if not pub.interne_resten({'notitie': f'besluit Dave {D}'}): fouten += 1; print('FOUT interne_resten ziet besluit Dave niet')
print('publicatie:', 'alles goed' if not fouten else f'{fouten} fout(en)')
raise SystemExit(1 if fouten else 0)
