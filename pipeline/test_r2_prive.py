#!/usr/bin/env python3
"""Tests voor r2_prive.py met een nagebootste R2 (geen netwerk)."""
import hashlib, io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r2_prive as R

fouten = 0
def ok(c, msg):
    global fouten
    if not c: fouten += 1; print('FOUT', msg)


class NoSuchKey(Exception):
    response = {'Error': {'Code': 'NoSuchKey'}}


class Nep:
    def __init__(self, data, kapot_put=False, corrupt=False):
        self.b = {k: dict(v) for k, v in data.items()}; self.kapot_put = kapot_put; self.corrupt = corrupt
        self.deletes = []
    def get_object(self, Bucket, Key):
        if Key not in self.b[Bucket]: raise NoSuchKey(Key)
        return {'Body': io.BytesIO(self.b[Bucket][Key])}
    def put_object(self, Bucket, Key, Body, **kw):
        if self.kapot_put: raise IOError('schrijven mislukt')
        self.b[Bucket][Key] = Body[:-1] if self.corrupt else Body
    def delete_object(self, Bucket, Key):
        self.deletes.append((Bucket, Key)); self.b[Bucket].pop(Key, None)
    def list_objects_v2(self, Bucket, ContinuationToken=None):
        return {'Contents': [{'Key': k} for k in sorted(self.b[Bucket])], 'IsTruncated': False}


ORG = b'origineel-bytes'
def rec(bid, **kw):
    r = {'id': bid, 'aanlevering': R.HIST, 'status': 'offline', 'alleen_prive': True, 'opslag': 'r2',
         'bestand': f'web/{bid}.jpg', 'thumb': f'thumb/{bid}.jpg', 'origineel': f'originelen/{bid}.jpg',
         'sha256': hashlib.sha256(ORG).hexdigest()}
    r.update(kw); return r

def wereld():
    cat = {'beelden': [rec('b0001'), rec('b0002'), rec('b0003', status=None), rec('b0004', aanlevering='VVV-Venlo')]}
    data = {'org': {'originelen/b0001.jpg': ORG, 'originelen/b0002.jpg': ORG, 'originelen/b0003.jpg': ORG},
            'web': {k: b'W' + k.encode() for k in ('web/b0001.jpg', 'thumb/b0001.jpg', 'web/b0002.jpg', 'thumb/b0002.jpg',
                                                    'web/b0003.jpg', 'web/b0004.jpg', 'oud/b0001-kopie.jpg')}}
    return cat, data

stil = lambda *a: None

# selectie: alleen b0001 en b0002 (b0003 niet offline, b0004 andere herkomst)
cat, data = wereld()
ok([b['id'] for b in R.plan(cat)[0]] == ['b0001', 'b0002'], 'selectie')
ok(R.plan(cat, ['b0003'])[1], '--ids buiten de selectie geweigerd')
ok(R.plan(cat, ['b*'])[1], 'wildcard geweigerd')

# droog: niets verandert
s3 = Nep(data); r = R.run(s3, cat, 'org', 'web', echt=False, uit=stil)
ok(r['zou'] == 2 and not s3.deletes and s3.b == Nep(data).b, 'droog verandert niets')
ok(r['extra'] == ['oud/b0001-kopie.jpg'], 'kopie onder andere sleutel gemeld')

# echt: verplaatst, kopie privé aanwezig, origineel ongemoeid
s3 = Nep(data); r = R.run(s3, cat, 'org', 'web', echt=True, uit=stil)
ok(r['verplaatst'] == 2, 'echt verplaatst 2')
ok('web/b0001.jpg' not in s3.b['web'] and s3.b['org']['prive-web/b0001.jpg'] == data['web']['web/b0001.jpg'], 'web naar prive-web')
ok(s3.b['org']['prive-thumb/b0002.jpg'] == data['web']['thumb/b0002.jpg'], 'thumb naar prive-thumb')
ok(all(k in s3.b['org'] for k in data['org']), 'originelen ongemoeid')
ok('web/b0003.jpg' in s3.b['web'] and 'web/b0004.jpg' in s3.b['web'], 'niet-geselecteerde beelden ongemoeid')
ok(not any(b == 'org' for b, _ in s3.deletes), 'nooit iets uit de privébucket verwijderd')

# tweede run: idempotent
r2 = R.run(s3, cat, 'org', 'web', echt=True, uit=stil)
ok(r2['al'] == 2 and r2['verplaatst'] == 0 and r2['overgeslagen'] == 0, 'tweede run: al privé')

# origineel ontbreekt: overslaan, niets verwijderd
cat, data = wereld(); del data['org']['originelen/b0001.jpg']
s3 = Nep(data); r = R.run(s3, cat, 'org', 'web', echt=True, uit=stil)
ok('b0001' in r['overgeslagen_ids'] and 'web/b0001.jpg' in s3.b['web'] and 'thumb/b0001.jpg' in s3.b['web'], 'origineel ontbreekt: niets weg')
ok(r['verplaatst'] == 1, 'ander beeld wel verplaatst')

# sha256 klopt niet: overslaan
cat, data = wereld(); data['org']['originelen/b0002.jpg'] = b'anders'
s3 = Nep(data); r = R.run(s3, cat, 'org', 'web', echt=True, uit=stil)
ok('b0002' in r['overgeslagen_ids'] and 'web/b0002.jpg' in s3.b['web'], 'sha256 wijkt af: niets weg')

# leeg origineel
cat, data = wereld(); data['org']['originelen/b0002.jpg'] = b''
s3 = Nep(data); r = R.run(s3, cat, 'org', 'web', echt=True, uit=stil)
ok('b0002' in r['overgeslagen_ids'], 'leeg origineel overgeslagen')

# kopie mislukt (schrijffout) en kopie corrupt: niets verwijderd
for kw, wat in (({'kapot_put': True}, 'schrijffout'), ({'corrupt': True}, 'corrupte kopie')):
    cat, data = wereld(); s3 = Nep(data, **kw); r = R.run(s3, cat, 'org', 'web', echt=True, uit=stil)
    ok(r['overgeslagen'] == 2 and not s3.deletes and len(s3.b['web']) == len(data['web']), f'{wat}: niets verwijderd')

# eerder onderbroken: kopie bestaat al en klopt -> alleen publiek verwijderen
cat, data = wereld(); data['org']['prive-web/b0001.jpg'] = data['web']['web/b0001.jpg']
s3 = Nep(data); r = R.run(s3, cat, 'org', 'web', echt=True, uit=stil)
ok(r['verplaatst'] == 2 and 'web/b0001.jpg' not in s3.b['web'], 'onderbroken run afgemaakt')

# gedraaide versie en eerdere versie worden ook meegenomen
b = rec('b0009', bestand='web/b0009-r90.jpg', vervangen=[{'bestand': 'web/b0009-oud.jpg'}, {'bestand': 'web/b0019.jpg'}])
ok(R.sleutels(b) == ['web/b0009-r90.jpg', 'thumb/b0009.jpg', 'web/b0009.jpg', 'web/b0009-oud.jpg'], 'sleutels: gedraaid + vervangen, geen ander ID')

print('r2_prive:', 'alles goed' if not fouten else f'{fouten} fout(en)')
sys.exit(1 if fouten else 0)
