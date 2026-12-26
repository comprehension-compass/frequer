#!/bin/bash
# cascade.sh N: read the entries nobody has read, then two reviewers on pending words and new suspects
N=$1; . /root/env.sh; Z=/root/rev2; cd $R
SKIP=$(cd $Z && ls -d every* | grep -v "^every$N\$" | tr '\n' ' ')
$PY screen.py $Z/config.json every$N --pool every --to 40500 --skip-read $SKIP > $Z/screen-every$N.log 2>&1
$PY - $N <<'P'
import json,sys,glob
N=sys.argv[1]; Z='/root/rev2'
st=set(json.load(open('/root/settled.json')))
for g in ('/root/rev/review','/root/rev2/review'):
    for f in glob.glob(g+'/*/decisions.tsv'): st|={l.split('\t')[0] for l in open(f) if l[0]!='#'}
st|=set(json.load(open('/root/rev/pairs/decisions.json')))
pend=[f[1] for f in (l.rstrip('\n').split('\t') for l in open(Z+'/routed.tsv')) if f[2:3]==['pending'] and int(f[7])<=40500]
try: c=[x.strip() for x in open(f'{Z}/every{N}/candidates.txt') if x.strip()]
except FileNotFoundError: c=[]
s=[x for x in c if x not in st and x not in set(pend)]
open(f'{Z}/pend{N}.txt','w').write(''.join(x+'\n' for x in pend)); open(f'{Z}/susp{N}.txt','w').write(''.join(x+'\n' for x in s))
print('read',sum(1 for _ in open(f'{Z}/every{N}/input.txt')),'cand',len(c),'pending',len(pend),'suspects',len(s))
P
cd $W/he/backend
[ -s $Z/pend$N.txt ] && $PY $R/examples.py $Z/config.json $Z/r$N.tsv --only-file $Z/pend$N.txt 2>&1 | tail -1 &
[ -s $Z/susp$N.txt ] && $PY $R/examples.py $Z/config.json $Z/s$N.tsv --only-file $Z/susp$N.txt --notes $Z/every$N/candidates.tsv 2>&1 | tail -1 &
wait; cd $R
[ -s $Z/pend$N.txt ] && $PY review.py $Z/config.json $Z/r$N.tsv round$N --decisions keep,drop,merge > $Z/round$N.log 2>&1 &
[ -s $Z/susp$N.txt ] && $PY review.py $Z/config.json $Z/s$N.tsv screen$N --rules prompts/zh/rules-unflagged.md --decisions keep,drop,merge > $Z/screen$N.log 2>&1 &
wait
for f in round$N screen$N; do [ -f $Z/$f.log ] && echo $f && grep -E '"(lemmas|agreed|to_adjudicator|keep|drop|merge)"' $Z/$f.log; done
