import json,sys,shutil,os
W='/home/user/nerev/'; rnd=sys.argv[1]
K=json.load(open('/tmp/n/K.json')); fr={}
for l in open(W+'routed.tsv'):
    p=l.rstrip('\n').split('\t')
    if p[0][:1].isdigit(): fr[p[1]]=(int(p[3]),p[0])
f=W+f'review/{rnd}/decisions.tsv'
if not os.path.exists(f+'.adj'): shutil.copy(f,f+'.adj')
L=[l.rstrip('\n').split('\t') for l in open(f+'.adj')]; H=L[0]; D={d[0]:d for d in L[1:]}
old={}
for l in open('/home/user/fq/corpora/review/ne.tsv') if os.path.exists('/home/user/fq/corpora/review/ne.tsv') else ():
    if l.strip() and not l.startswith('#'): p=l.rstrip('\n').split('\t'); old[p[0]]=p[1]
NOFLIP={'पराउनु','देखा','आवर','आव','एमबी','पपुवा','फ्रान्सिस्को','अरेबिया','विश्वबैंक'}
n=dict(flip=0,chain=0,drop=0,cyc=0)
def st(l,d,why):
    if l in D: D[l][1]=d; D[l][2]=why; D[l][3]='adjudicated'
    elif l in fr: D[l]=[l,d,why,'adjudicated',fr[l][1]]
def dec(x): return D[x][1] if x in D else old.get(x,'')
if 'मयुरी' in D: st('मयुरी','drop','personal name')
for s,d in [(d[0],d[1]) for d in list(D.values())]:
    if d.startswith('merge:'):
        t=d[6:]
        if s in K and t not in K and s not in NOFLIP and ' ' not in t and fr.get(t,(0,))[0]<fr[s][0]:
            st(s,'keep','the spelling the lemmatiser guide and training use'); n['flip']+=1
            for x in list(D):
                if D[x][1]=='merge:'+t and x!=s: st(x,'merge:'+s,D[x][2])
            if t in fr and t!=s: st(t,'merge:'+s,'second spelling')
for s in list(D):
    if not D[s][1].startswith('merge:'): continue
    seen=[s]; t=D[s][1][6:]
    while dec(t).startswith('merge:') and t not in seen: seen.append(t); t=dec(t)[6:]
    if t in seen:
        b=max((x for x in seen[seen.index(t):]),key=lambda x:(x in K,fr.get(x,(0,))[0])); n['cyc']+=1
        st(b,'keep','kept spelling of a mutual merge'); print('cycle',seen,b)
        t=b
        if s==b: continue
    if dec(t)=='drop': st(s,'drop','misspelling of a dropped entry: '+t); n['drop']+=1; continue
    if t!=D[s][1][6:]: n['chain']+=1; st(s,'merge:'+t,D[s][2])
open(f,'w').write('\n'.join('\t'.join(x) for x in [H]+list(D.values()))+'\n')
from collections import Counter
print(n,Counter(d[1].split(':')[0] for d in D.values()))
