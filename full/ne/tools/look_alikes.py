import re,json
from collections import defaultdict
W='/home/user/nerev/'
def nz(w):
    for a,b in (('ङ्','ं'),('ञ्','ं'),('ण्','ं'),('न्','ं'),('म्','ं'),('ँ',''),('ं',''),('ी','ि'),('ू','ु'),('ई','इ'),('ऊ','उ'),('व','ब'),('भ','ब'),('श','स'),('ष','स'),('ः',''),('ण','न'),('्',''),('ृ','रि'),('यि','इ'),('ये','ए'),('ट','त'),('ड','द')): w=w.replace(a,b)
    return w
G=defaultdict(list)
for l in open(W+'routed.tsv'):
    r=l.rstrip('\n').split('\t')
    if r[0][:1].isdigit() and r[2] in('keep','review-keep','pending') and int(r[7])<=30500 and '#' not in r[1]: G[nz(r[1])].append((r[1],int(r[3]),r[4]))
g=[v for v in G.values() if len(v)>1]
print(len(g),sum(map(len,g)))
json.dump(g,open('/tmp/n/coll.json','w'),ensure_ascii=False)
for v in g[:60]: print(' '.join(f'{a}({b})' for a,b,c in v))
