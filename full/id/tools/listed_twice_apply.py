import json,sys,collections
S=sys.argv[1]; name=sys.argv[2]
ag,one=json.load(open(f'{S}/twice/{name}.out.json')); g=json.load(open(f'{S}/twice/{name}.json'))
D={a:v[0] for a,v in ag.items()}
if name=='t1':
    D.update({'roma':'Roma','pkl':'PKL','perpres':'Perpres','K-pop':'K-Pop','kpop':'K-Pop','k-pop':'K-Pop','KPop':'K-Pop','hyang':'Hyang','maulid':'Maulid','mikraj':'Mikraj','inpres':'Inpres','kacau-balau':'kacau balau','mahad':'ma’had','Mahad':'ma’had','jawi':'Jawi','sarana prasarana':'sarana-prasarana','grebeg':'Grebeg','MEKKAH':'Mekah','mekkah':'Mekah','sakai':'Sakai','Karbol':'karbol','seine':'Seine','simsalabim':'sim salabim','Wau':'wau','garuda':'Garuda','pontianak':'Pontianak','karo':'Karo','spp':'SPP','safar':'Safar','nahdliyin':'Nahdliyin','aram':'Aram','benggala':'Benggala'})
fr={x[0]:x[1] for v in g for x in v}
out={}
for v in g:
    w=[x[0] for x in v]; comp=collections.defaultdict(list)
    for a in w:
        if a in D: comp[D[a]].append(a)
    for t,xs in comp.items():
        m=xs+[t]
        if not any('#' in x for x in m) and len({x.lower() for x in m})>1 and t in w:
            # second spelling: the one the lemmatiser gives most often, or the app would ignore the word
            best=max(m,key=lambda x:fr[x])
            if best.lower()!=t.lower(): t=best
        for a in m:
            if a!=t: out[a]=t
json.dump(out,open(f'{S}/twice/{name}.dec.json','w'),ensure_ascii=False,indent=0)
print(len(out)); print([f'{a}>{t}' for a,t in out.items() if D.get(a)!=t])
