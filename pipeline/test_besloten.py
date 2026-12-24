"""Tests voor besloten.py (chat C): besloten oefenduels uit de Wikipedia-oefentabel; geen netwerk."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import besloten as b

fout = 0
def ok(c, t):
    global fout
    print(('ok   ' if c else 'FOUT ') + t)
    fout += not c

def rij(datum, thuis, uit, a):
    return ("{{Tabel voetbalwedstrijd\n| datum = " + datum + "\n| thuisploeg = " + thuis + "\n| uitploeg = " + uit +
            "\n| eindstand = 2 – 1\n| toeschouwers = " + a + "\n}}\n")
T = ("== Oefenwedstrijden ==\n" + rij('22 september 2026', '[[VVV-Venlo]]', '[[Fortuna Sittard]]', '0 (niet toegankelijk voor publiek)')
     + rij('12 november 2020', '[[N.E.C.]]', '[[VVV-Venlo]]', '0 (besloten)')
     + rij('1 augustus 2026', '[[VVV-Venlo]]', '[[KFC Uerdingen]]', '0 (besloten)')
     + rij('5 augustus 2026', '[[VVV-Venlo]]', '[[Roda JC]]', '0 (besloten)')
     + rij('8 augustus 2026', '[[VVV-Venlo]]', '[[MVV]]', '1.200') + "== Selectie ==\n")
D = {'matches': [{'d': '2026-09-22', 'c': 'V', 'o': 'Fortuna Sittard'}, {'d': '2020-11-12', 'c': 'V', 'o': 'NEC'},
                 {'d': '2026-08-05', 'c': 'V', 'o': 'Roda JC', 'a': 800}, {'d': '2026-08-08', 'c': 'V', 'o': 'MVV'}]}
n, meld = b.markeer(D, {'url': T}, stil=True)
ok(n == 2 and D['matches'][0].get('besloten') and D['matches'][1].get('besloten'), 'twee besloten duels gemarkeerd (ook NEC/N.E.C.)')
ok('a' not in D['matches'][0] and D['matches'][0]['src']['besloten'] == 'url', 'a blijft leeg, bron erbij')
ok(not D['matches'][2].get('besloten') and any('800' in x for x in meld), 'duel met toeschouwers niet gemarkeerd, wel gemeld')
ok(any('Uerdingen' in x and 'overgeslagen' in x for x in meld) and len(D['matches']) == 4, 'onbekend duel overgeslagen en gemeld, niets toegevoegd')
ok(not D['matches'][3].get('besloten'), 'gewoon duel ongemoeid')
data = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site', 'data.json')
if os.path.exists(data):
    M = json.load(open(data, encoding='utf-8'))['matches']
    ok(all(m['c'] == 'V' and not m.get('a') for m in M if m.get('besloten')), 'data.json: besloten alleen bij oefenduels zonder toeschouwers')
print(f'{fout} fout(en)')
sys.exit(1 if fout else 0)
