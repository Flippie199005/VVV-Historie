"""Leest de map.txt van het bijdragenformulier (gemaakt door test.mjs) met pipeline/verwerk_inbox.py,
zoals de inboxronde dat doet. boto3/Pillow zijn hier niet nodig en worden vervangen door lege modules."""
import os, sys, types
HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, '..', '..', 'pipeline'))
for m in ('boto3', 'PIL'):
    sys.modules.setdefault(m, types.ModuleType(m))
pil = sys.modules['PIL']
for a in ('Image', 'ImageOps', 'ExifTags'):
    if not hasattr(pil, a): setattr(pil, a, None)
import verwerk_inbox as vi

velden, bijschrift = vi.lees_txt(open(sys.argv[1], encoding='utf-8').read())
rec = {'status': 'te_beschrijven'}
vi.toepassen(rec, velden, bijschrift)
fout = []
if rec.get('bron') != 'inzending via bijdragenformulier, Jan Jansen': fout.append(f"bron: {rec.get('bron')}")
if rec.get('toestemming') != 'toestemming gekregen': fout.append(f"toestemming: {rec.get('toestemming')}")
if rec.get('status') != 'te_beschrijven': fout.append('status is veranderd: record moet te_beschrijven blijven')
if 'koppelingen' in rec or 'bijschrift' in rec: fout.append('koppelingen/bijschrift uit de inzending overgenomen')
if '@' in repr(rec): fout.append('e-mailadres in het catalogusrecord')
if velden.get('seizoen') != '1958-59' or 'Foto van het elftal' not in velden.get('opmerking', ''): fout.append(f'velden: {velden}')
for f in fout: print('FOUT', f)
print(f"bijdragen/inbox: {'FOUT' if fout else 'goed'}")
sys.exit(1 if fout else 0)
