import csv,subprocess,sys
S='/tmp/claude-0/-home-user/85e4828d-0862-59ec-a223-d2be735973ae/scratchpad'; HE='/home/user/honeyeater'
tag=sys.argv[1]; P=HE+'/reference/learnable-names/review/id.tsv'; V='/home/user/frequer/corpora/review/id.tsv'
F=['id','kind','name','english','country','size','languages','reviewer_a','reviewer_b','decision','note']
R=list(csv.DictReader(open(P,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)); have={r['id'] for r in R}
D=[l.rstrip('\n').split('\t') for l in open(f'{S}/names/list-{tag}/decisions.tsv',encoding='utf-8')]
fix={'Cologne':'merge:Koln'}
m={}
for n,rank,a,b,d,note in D:
    d=fix.get(n,d)
    if d.startswith('merge:'): m[n]=(d,note); continue
    if 'list:'+n in have: continue
    R.append(dict(id='list:'+n,kind='list',name=n,english='',country='',size=rank,languages='',reviewer_a=a.split(':')[0].replace('merge','ignore'),reviewer_b=b.split(':')[0].replace('merge','ignore'),decision=d,note=note))
with open(P,'w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,F,delimiter='\t',lineterminator='\n',quoting=csv.QUOTE_NONE,quotechar=None); w.writeheader(); w.writerows(R)
out=[];k=0
for l in open(V,encoding='utf-8'):
    f=l.rstrip('\n').split('\t')
    if len(f)>1 and f[1]=='pending-names' and f[0] in m: l='\t'.join([f[0],m[f[0]][0],'place-name review: '+m[f[0]][1]])+'\n'; k+=1
    out.append(l)
open(V,'w',encoding='utf-8').writelines(out); print('merges applied',k,'of',len(m))
print(subprocess.run(['python3','-I','scripts/build_learnable_names.py','assemble',S+'/names/cldr','reference/learnable-names','id'],cwd=HE,capture_output=True,text=True))
