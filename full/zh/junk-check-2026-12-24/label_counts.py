import sys,collections,csv,json
sys.path.insert(0,'.'); sys.path.insert(0,'..')
import zh_labels as L
c=collections.Counter(); nm=collections.Counter(); up=collections.defaultdict(collections.Counter); ex={}
for sp in ('train','dev','gold','heldout'):
    for s in L.load(sp,'zh'):
        for w in s.words:
            if w.lemma in ('_','~'): continue
            c[w.lemma]+=1; nm[w.lemma]+=w.name; up[w.lemma][w.upos]+=1; ex.setdefault(w.lemma,s.text)
        for u in s.units:
            lem=getattr(u,'lemma',None)
            if lem: c[lem]+=1; up[lem]['UNIT']+=1; ex.setdefault(lem,s.text)
json.dump({'c':c,'nm':nm,'up':{k:dict(v) for k,v in up.items()},'ex':ex},open('/tmp/claude-0/zh/chk/labels.json','w'),ensure_ascii=False)
print('labelled lemma types',len(c))
