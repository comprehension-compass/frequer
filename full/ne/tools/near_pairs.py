"""Second look-alike check: entries whose sound key matches or is one edit apart; look_alikes.py only joined exact keys."""
import json,re
from collections import defaultdict,Counter
raw=json.load(open('/home/user/fq/snapshots/ne.json'))['lemmas']
f={}
for k,v in (raw.items() if isinstance(raw,dict) else [(r[0] if isinstance(r,list) else r['lemma'],r) for r in raw]):
    f[k]=v if isinstance(v,(int,float)) else (v.get("frequency") or v.get('count') if isinstance(v,dict) else v[1])
W=[w for w in f if '#' not in w]
def nz0(w):
    for a,b in (('ङ्','ं'),('ञ्','ं'),('ण्','ं'),('न्','ं'),('म्','ं'),('ँ',''),('ं',''),('ी','ि'),('ू','ु'),('ई','इ'),('ऊ','उ'),('व','ब'),('भ','ब'),('श','स'),('ष','स'),('ः',''),('ण','न'),('्',''),('ृ','रि'),('यि','इ'),('ये','ए'),('ट','त'),('ड','द')): w=w.replace(a,b)
    return w
D=str.maketrans({'ख':'क','घ':'ग','छ':'च','झ':'ज','ठ':'त','ट':'त','थ':'त','ढ':'द','ध':'द','ड':'द','फ':'प','ण':'न','ञ':'न','ङ':'न','श':'स','ष':'स','व':'ब','भ':'ब','ई':'इ','ी':'ि','ऊ':'उ','ू':'ु','ऐ':'ए','ै':'े','औ':'ओ','ौ':'ो','ँ':'','ं':'','ः':'','्':'','़':'',' ':'','-':'','\u200d':'','\u200c':'','य':'','ॉ':'ा','ॅ':''})
def nz1(w):
    w=w.replace('क्ष','छ').replace('ज्ञ','ग').replace('ृ','रि')
    w=re.sub('[ङञणनम]्','',w).translate(D)
    w=w.replace('इ','ि').replace('उ','ु').replace('ए','े').replace('ओ','ो').replace('आ','ा')
    return re.sub(r'(.)\1',r'\1',w)
P={}
def add(a,b,why):
    if a!=b:
        k=tuple(sorted((a,b)));P.setdefault(k,why)
# 1 wide sound key
for fn,why in ((nz1,'sound'),(lambda w:nz1(w[:-1]) if len(nz1(w))>=4 and w[-1] in 'ाोीेिु' else nz1(w)+('$' if len(nz1(w))<4 else ''),'ending')):
    G=defaultdict(list)
    for w in W: G[fn(w)].append(w)
    for v in G.values():
        for i in range(len(v)):
            for j in range(i): add(v[i],v[j],why)
print(Counter(P.values()))
# 2 edit distance 1 on the sound key, length>=5
G=defaultdict(set)
for w in W:
    k=nz1(w)
    if len(k)>=5:
        G[k].add(w)
        for i in range(len(k)): G[k[:i]+'*'+k[i+1:]].add(w); G[k[:i]+k[i+1:]].add(w)
for v in G.values():
    v=list(v)
    if len(v)<12:
        for i in range(len(v)):
            for j in range(i): add(v[i],v[j],'edit')
print(Counter(P.values()))
# 3 one labelled form with two listed lemmas is what the labels show; list lemma vs unlisted training twins
old={tuple(sorted((a[0],b[0]))) for v in json.load(open('/tmp/n/coll.json')) for a in v for b in v if a[0]!=b[0]}
print('seen before',sum(k in old for k in P))
json.dump([(a,b,f[a],f[b],w) for (a,b),w in P.items()],open('pairs.json','w'),ensure_ascii=False)
