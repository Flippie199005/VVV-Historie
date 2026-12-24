"""Tests voor doelpuntenmakers.py (chat C): de tekst van het clubarchief wordt feiten, geen letterlijke zinnen."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import doelpuntenmakers as d

fout = 0
def ok(c, t):
    global fout
    print(('ok   ' if c else 'FOUT ') + t)
    fout += not c

ok(d.naam_deel(['Coy Koopal (2 goals) Jan Schatorjé', 'Stand na 90 minuten 1-1.']) == 'Coy Koopal (2 goals) Jan Schatorjé', 'bijzonderheden vallen weg')
ok(d.naam_deel(['--', 'VVV wint na strafschoppen 4-3.']) is None, 'alleen een strafschoppenzin: niets')
ok(d.naam_deel(['22. Maurice Graef 0-1']) == 'Maurice Graef', 'minuut en tussenstand weg')
L = [(1, 'Faas Wilkes'), (2, 'Hans Sleven'), (3, 'Gerrit Akkermans')]
ok(d.ontleed('Faas Wilkes (3 goals, 1 pen.) Hans Sleven (3 goals)', L) == [{'i': 1, 'n': 3, 'pen': 1}, {'i': 2, 'n': 3}], 'aantal en strafschop')
ok(d.ontleed('Valk (e.d.) Gerrit Akkerman', L) == [{'p': 'Valk', 'f': 'ed'}, {'i': 3}], 'spelvariant en eigen doelpunt')
ok(d.ontleed('Hans Sleven (pen.)', L) == [{'i': 2, 'f': 'pen'}], 'strafschop')
M = [{'raw': 'Hans Sleven (2 goals)', 'lu': [[2, 1]]}, {'raw': 'Faas Wilkes', 'ev': [{'i': 1}]}]
P = [{'n': 'x'}, {'n': 'Faas Wilkes'}, {'n': 'Hans Sleven'}]
d.zet(M, P)
ok(M[0] == {'doelpuntenmakers': [{'i': 2, 'n': 2}], 'lu': [[2, 1]]} and 'raw' not in M[1] and 'doelpuntenmakers' not in M[1], 'raw verdwijnt altijd; met ev geen doelpuntenmakers')
data = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site', 'data.json')
if os.path.exists(data):
    D = json.load(open(data, encoding='utf-8'))
    ok(not any('raw' in m for m in D['matches']), 'data.json heeft geen raw meer')
    ok(all(sum(x.get('n', 1) for x in m['doelpuntenmakers']) == m['gf'] for m in D['matches'] if m.get('doelpuntenmakers')), 'doelpuntenmakers tellen op tot de VVV-score')
print(f'{fout} fout(en)')
sys.exit(1 if fout else 0)
