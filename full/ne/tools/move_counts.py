"""Copy the count shards, filing the forms release 1.27.0 corrects (lists/ne-curated.tsv) under their lemma."""
import json,gzip,glob,sys,os
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
SRC,DST='/home/user/frequer-part/data/ne/counts','/home/user/frequer-part/data/ne27/counts'
orig=json.load(open('/home/user/honeyeater-lemmatiser/model/releases/1.19.0/ne/lookup.json'))
known={l for e in orig.values() for l in e}
mv={}
for l in open('/home/user/honeyeater-lemmatiser/lists/ne-curated.tsv'):
    if not l.startswith('#'):
        p=l.split('\t'); 
        if p[3].startswith('paradigm'): mv[p[0]]=p[1]
new={t for t in mv.values() if t not in known}
for k in (0,1):
    for f,(c,gs) in json.load(open(f'/tmp/n/probe{k}.json')).items():
        g=Counter()
        for a,b,n in gs: g[a]+=n
        if g and f not in mv and g.most_common(1)[0][0] in new: mv[f]=g.most_common(1)[0][0]
def one(p):
    q=DST+'/'+os.path.basename(p)
    if os.path.exists(q) and os.path.getmtime(q)>=os.path.getmtime(p): return 0
    d=json.load(gzip.open(p)); L=d['lemmas']; moved=0
    for lem in list(L):
        e=L[lem]
        for f in [f for f in e['w'] if f in mv and mv[f]!=lem]:
            n=e['w'].pop(f); tot=e['f']; t=L.setdefault(mv[f],{'f':0,'d':0,'p':{},'w':{},'s':{},'k':{}})
            share=n/tot; t['f']+=n; t['w'][f]=t['w'].get(f,0)+n; e['f']-=n; moved+=n
            x=max(1,round(e['d']*share)) if n<tot else e['d']; t['d']+=x; e['d']=max(e['d']-x,1 if e['f'] else 0)
            for key in 'psk':
                left=n
                for a in sorted(e.get(key,{}),key=lambda a:-e[key][a]):
                    y=min(e[key][a],left,max(1,round(e[key][a]*share)) if n<tot else e[key][a]); 
                    if y: t.setdefault(key,{}); t[key][a]=t[key].get(a,0)+y; e[key][a]-=y; left-=y
                    if not e[key][a]: del e[key][a]
                if left:
                    for a in list(e.get(key,{})):
                        y=min(e[key][a],left); t[key][a]=t[key].get(a,0)+y; e[key][a]-=y; left-=y
                        if not e[key][a]: del e[key][a]
                        if not left: break
        if e['f']<=0: del L[lem]
    with gzip.open(q+'.tmp','wt',encoding='utf-8',compresslevel=4) as fp: json.dump(d,fp,ensure_ascii=False)
    os.replace(q+'.tmp',q); return moved
if __name__=='__main__':
    os.makedirs(DST,exist_ok=True)
    print(len(mv),'forms',len(new),'new lemmas')
    fs=[p for p in glob.glob(SRC+'/*.json.gz')]
    with ProcessPoolExecutor(3) as ex: print(len(fs),sum(ex.map(one,fs)))
    for n in os.listdir(SRC+'/..'):
        if n.startswith('cooc'): pass
