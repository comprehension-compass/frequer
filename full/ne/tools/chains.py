import json
from collections import Counter
P='/home/user/fq/corpora/review/ne.tsv'; L=[l.rstrip('\n').split('\t') for l in open(P)]
K=json.load(open('/tmp/n/K.json'))
D={p[0]:p for p in L if len(p)>1 and not p[0].startswith('# ')}
c=Counter()
for s,p in D.items():
    if not p[1].startswith('merge:'): continue
    seen=[s]; t=p[1][6:]
    while t in D and D[t][1].startswith('merge:') and t not in seen: seen.append(t); t=D[t][1][6:]
    if t in seen:
        k=next((x for x in seen[seen.index(t):] if x in K),t); print('cycle',seen,k); D[k][1]='keep'; c['cycle']+=1
        if s!=k: p[1]='merge:'+k
        continue
    if t in D and D[t][1]=='drop': p[1]='drop'; c['drop']+=1; continue
    if p[1]!='merge:'+t: p[1]='merge:'+t; c['re']+=1
open(P,'w').write('\n'.join('\t'.join(p) for p in L)+'\n'); print(c)
