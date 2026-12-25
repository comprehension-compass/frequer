"""Removed lemmas the labelled sentences (train, gold, held-out) use twice or more as a headword of their own."""
import glob,json
from collections import Counter,defaultdict
C=Counter(); F=defaultdict(Counter); P=defaultdict(Counter); N=Counter(); X=defaultdict(list)
for d in ('train','gold','heldout'):
    for p in glob.glob(f'/home/user/honeyeater-lemmatiser/{d}/ne/final/*.tsv'):
        t=''
        for l in open(p):
            if l.startswith('# text'): t=l[9:].strip()
            r=l.rstrip('\n').split('\t')
            if l[0]=='#' or len(r)<4 or r[2]=='SPLIT' or r[3]=='_': continue
            w=r[3].split('#')[0]; C[w]+=1; F[w][r[1]]+=1; P[w][r[2]]+=1; N[w]+= 'name' in r[4:]
            if len(X[w])<3: X[w].append(t[:140])
L=json.load(open('/home/user/fq/snapshots/ne.json'))['lemmas']; inl={k.split('#')[0] for k in L}
D={}
for l in open('/home/user/fq/corpora/review/ne.tsv'):
    p=l.rstrip('\n').split('\t')
    if len(p)>1 and not p[0].startswith('# '): D[p[0]]=p
R={}
for l in open('/home/user/fq/full/ne/removed.tsv'):
    p=l.rstrip('\n').split('\t'); R[p[0]]=p
import re
out=[]
for w,n in C.most_common():
    if n<2 or w in inl or not re.fullmatch('[ऀ-ॣ॰-ॿ\u200c\u200d ]+',w): continue
    if P[w].most_common(1)[0][0]=='PROPN' or N[w]*2>n: continue
    out.append((w,n,P[w].most_common(1)[0][0],dict(F[w].most_common(3)),R[w][1:6] if w in R else None,D[w][1:3] if w in D else None,X[w]))
json.dump(out,open('/tmp/n/q/miss.json','w'),ensure_ascii=False)
print(len(C),len(out),sum(o[4] is not None for o in out),sum(o[5] is not None for o in out))
b=Counter((o[5][0].split(':')[0] if o[5] else 'none') + ('/rem' if o[4] else '') for o in out); print(b)
for o in out:
    d=o[5][0] if o[5] else (f'{o[4][2]}:{o[4][3]}' if o[4] else '-')
    print(o[0],o[1],o[2],'|',d,'|',(o[5][1] if o[5] else '')[:60])
