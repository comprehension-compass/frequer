import sys,re,collections,json
from pathlib import Path
S=sys.argv[1]; dry='--dry' in sys.argv; F=Path('/home/user/frequer/corpora/review/id.tsv')
L=F.read_text().splitlines(); at={}; D={}
for i,l in enumerate(L):
    if l.strip() and l[0]!='#': p=l.split('\t'); at[p[0]]=i; D[p[0]]=p[1].strip()
fr={}
for f in ('routed.tsv','removed.tsv'):
    for l in open(f'{S}/fq/rev/{f}'):
        p=l.split('\t')
        if f[1]=='o' and p[0].isdigit(): fr[p[1]]=int(p[3])
        elif p[1].isdigit(): fr[p[0]]=int(p[1])
n=collections.Counter(); bad=[]; cyc=[]
def tgt(a): return D[a][6:] if D.get(a,'').startswith('merge:') else None
def setd(a,d,why):
    p=L[at[a]].split('\t'); L[at[a]]=f"{a}\t{d}\t{why} (was {p[1]}: {p[2] if len(p)>2 else ''})"; D[a]=d
M='the word it was folded into is itself dropped (was merge:'
for a in list(D):
    r=L[at[a]].split('\t')
    if D[a]=='drop' and len(r)>2 and r[2].startswith(M):
        x=re.match(r'([^:]+)',r[2][len(M):])[1]
        if D.get(x)!='drop': setd(a,'merge:'+x,'the word it was folded into was put back'); n['back']+=1
for a in list(D):
    if tgt(a) is None: continue
    path=[a]; b=tgt(a)
    while tgt(b) is not None and b not in path: path.append(b); b=tgt(b)
    if b in path:
        c=path[path.index(b):]; k=max(c,key=lambda x:fr.get(x,0)); cyc.append((c,k)); setd(k,'keep','merges pointed at each other; the most frequent spelling stays'); n['cycle']+=1
        continue
    if b!=tgt(a): n['chain']+=1; setd(a,'merge:'+b,'the target itself merges on')
    if D.get(b)=='drop': bad.append((a,b)); setd(a,'drop','the word it was folded into is itself dropped')
print(n,len(bad)); print(cyc[:40]); print([f'{a}>{b} {fr.get(a,0)}' for a,b in sorted(bad,key=lambda x:-fr.get(x[0],0))[:60]])
if not dry: F.write_text('\n'.join(L)+'\n')
