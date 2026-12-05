import json,sys,re,glob
# usage: extract.py prefix files...
prefix=sys.argv[1]
for f in sys.argv[2:]:
    d=json.load(open(f))
    for item in d:
        t=item.get('text','')
        for m in re.finditer(r'CHUNK (\d+)/(\d+)\n(.*?)\nEND',t,re.S):
            open(f'raw/{prefix}_{int(m.group(1)):02d}.txt','w').write(m.group(3))
            print('chunk',m.group(1),len(m.group(3)))
        if 'truncated' in t: print('TRUNC WARNING')
