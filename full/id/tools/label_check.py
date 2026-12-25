import glob,sys,collections,unicodedata,re
S=sys.argv[1]; rm=sys.argv[2]; rt=sys.argv[3]; L='/home/user/honeyeater-lemmatiser/'
lab=collections.Counter(); nm=collections.Counter(); ex={}; poss=collections.defaultdict(collections.Counter)
for f in glob.glob(L+'train/id/final/*.tsv')+glob.glob(L+'gold/id/final/*.tsv')+glob.glob(L+'heldout/id/final/*.tsv'):
    for l in open(f):
        l=l.rstrip('\n')
        if l.startswith('# text'): text=l[9:]
        if l.startswith('# unit'):
            m=re.search(r'lemma=([^|]+)',l)
            if m: lab[m[1].strip()]+=0
        if not l or l[0]=='#': continue
        p=l.split('\t')
        if len(p)<4 or p[3]=='_': continue
        if len(p)>4 and 'name' in p[4] or p[2]=='PROPN': nm[p[3]]+=1; continue
        lab[p[3]]+=1; poss[p[3]][p[2]]+=1; ex.setdefault(p[3],text[:160])
rows=[l.rstrip('\n').split('\t') for l in open(rm)][1:]
n=0
with open(S+'/labelled.tsv','w') as o:
    for r in sorted(rows,key=lambda r:-lab[r[0]]):
        if lab[r[0]]>=2: n+=1; o.write('\t'.join([r[0],str(lab[r[0]]),r[1],r[3],r[4],r[5],r[6],ex.get(r[0],'')])+'\n')
print('labelled removed',n)
K={'keep','review-keep','pending','pending-names'}
def key(w): 
    w=w.split('#')[0]
    return ''.join(c for c in unicodedata.normalize('NFD',w.lower()) if not unicodedata.combining(c) and c not in "-' ’`.")
g=collections.defaultdict(list)
for l in open(rt):
    p=l.rstrip('\n').split('\t')
    if p[2] in K and int(p[7])<=43000: g[key(p[1])].append((p[0],p[1],p[2],p[3],p[4],p[5]))
d=[v for v in g.values() if len(v)>1]
with open(S+'/twice.tsv','w') as o:
    for v in d: o.write(' || '.join(' '.join(x[1:5]).replace('review-','r-') for x in v)+'\n')
print('twice',len(d))
