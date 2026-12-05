import json,re,unicodedata,collections
d=json.load(open('site/data.json'));P=d['players']
def nk(s): return re.sub(r'[^a-z ]','',unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower()).split()
def season(m):
    if m.get('s'): return m['s']
    y,mo=int(m['d'][:4]),int(m['d'][5:7]); return f'{y}-{y+1}' if mo>=7 else f'{y-1}-{y}'
inS=collections.defaultdict(set)
for m in d['matches']:
    if m['c'] in 'CBPE':
        for l in m.get('lu',[]): inS[season(m)].add(l[0])
full={' '.join(nk(p['n'])):i for i,p in enumerate(P)}
AL={'Quin Kruysen':'Quincy Kruijsen','Joeri Schroyen':'Joeri Schroijen','Lucas Zima':'Lukáš Zima','Jay Graef':'Jay de Graef','Devy Hendrix':'Devy Hendrikx','Ismail M\'Hand':"Ismail Oulad M'Hand",'Michail Kosidis':'Michalis Kosidis','Micheal Timisela':'Michael Timisela'}
res=[];un=[]
for line in open('espn_squads.txt',encoding='utf-8'):
    if line.startswith('#') or not line.strip(): continue
    s,nr,n,pos=line.rstrip('\n').split('|')
    n2=AL.get(n,n); w=nk(n2); i=full.get(' '.join(w))
    if i is None:
        c=[j for j in inS[s] if nk(P[j]['n'])[-1:]==w[-1:] and nk(P[j]['n'])[0][0]==w[0][0]]
        if len(c)==1: i=c[0]
    if i is None:
        c=[j for j,p in enumerate(P) if nk(p['n'])[-1:]==w[-1:] and nk(p['n'])[0][0]==w[0][0]]
        if len(c)==1: i=c[0]
    if i is None: un.append((s,n))
    res.append((s,nr,n,pos,i))
print(len(res),'unmatched',len(un)); print(un)
# matched but different name
print([(s,n,P[i]['n']) for s,nr,n,pos,i in res if i is not None and ' '.join(nk(n))!=' '.join(nk(P[i]['n']))])
