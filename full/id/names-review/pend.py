import csv,json,glob,sys
S='/tmp/claude-0/-home-user/85e4828d-0862-59ec-a223-d2be735973ae/scratchpad'
sheet={r['name'] for r in csv.DictReader(open('/home/user/honeyeater/reference/learnable-names/review/id.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE)}
L=set(json.load(open('/home/user/honeyeater/reference/learnable-names/id.json'))['names'])
done={l.split('\t')[0] for f in glob.glob(S+'/names/list-*/decisions.tsv') for l in open(f)}
info={}
for l in open(S+'/fq/rev/routed.tsv'):
    f=l.split('\t'); info[f[1]]=(f[0],f[3])
ex={}
for q in glob.glob(S+'/fq/rev/*.tsv'):
    for l in open(q):
        f=l.rstrip('\n').split('\t')
        if len(f)==8: ex[f[1]]=f[7].split(' || ')[0][:140]
P=dict()
for l in open('/home/user/frequer/corpora/review/id.tsv'):
    f=l.rstrip('\n').split('\t')
    if l[0]!='#': P[f[0]]=f[1]
for k,d in P.items():
    if d=='pending-names' and k not in L and k not in sheet and k not in done: print(k,*info.get(k,('','')),ex.get(k,''),sep='\t')
