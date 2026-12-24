import sys,json; sys.path.insert(0,'/home/user/fq/scripts/review')
from common import claude,load
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
name=sys.argv[1]
cfg=load('/home/user/nerev/config.json'); W=Path('/home/user/nerev')
K=json.load(open('/tmp/n/K.json'))
r=Path('/home/user/fq/scripts/review/prompts/ne/rules-unflagged.md').read_text(); r=r[r.index('**Spelling.**'):r.index('**Proper nouns**')]
P='''Each line below holds entries of a Nepali frequency list for learners that look alike, with their counts and tags. Most
are different words and stay. Find the entries that are the SAME word as another on the line in a second spelling or a
misspelling: one word has one entry. Answer one line per such entry, <entry to remove><TAB><entry to keep><TAB><short reason>. Keep the
spelling the rules settle, else the one marked T (the lemmatiser's training spelling), else the more frequent one. An
entry that is a different word is never listed. If there are none, answer none. Nothing else.

'''+r+'\n\n'
g=json.load(open('/tmp/n/coll.json'))
L=['  |  '.join(f'{a} ({b}, {c}{", T" if a in K else ""})' for a,b,c in v) for v in g]
B=[L[i:i+150] for i in range(0,len(L),150)]
with ThreadPoolExecutor(12) as ex:
    res=list(ex.map(lambda j:claude(cfg,'opus',P+'\n'.join(B[j[1]]),W/name/j[0]/f'b{j[1]:02d}.txt'),[(w,i) for i in range(len(B)) for w in 'AB']))
mem={a:{x[0] for x in v} for v in g for a,_,_ in v}
S=[{},{}]
for k,t in enumerate(res):
    for l in t.replace('\\t','\t').splitlines():
        p=l.strip().strip('`').split('\t')
        if len(p)>1 and p[1] in mem.get(p[0],()) and p[0]!=p[1]: S[k%2][p[0]]=(p[1],p[2] if len(p)>2 else '')
ag={a:S[0][a] for a in S[0] if a in S[1] and S[1][a][0]==S[0][a][0]}
one=[(a,S[0].get(a,('-',))[0],S[1].get(a,('-',))[0]) for a in {**S[0],**S[1]} if a not in ag]
json.dump([ag,one],open(f'/tmp/n/{name}.json','w'),ensure_ascii=False)
print(len(ag),len(one)); print(' '.join(f'{a}>{t}' for a,(t,_) in ag.items())); print('ONE',' '.join('/'.join(x) for x in one))
