import sys; sys.path.insert(0,'/home/user/frequer/scripts/review')
from common import claude,load
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json
S=Path(sys.argv[1]); name=sys.argv[2]; cfg=load(str(S/'fq/revf.json')); W=S/'twice'/name; 
P='''Each line below holds entries of an Indonesian frequency list for learners that differ only in capitals, hyphen, spacing,
apostrophe or accent, each with its count and tag. Find the entries that are the SAME word as another entry on the line, written
a second way: one word gets one entry. Answer one line per entry to remove: <entry to remove><TAB><entry to keep><TAB><short reason>.

Which spelling to keep:
- Capitals: the capital a dictionary gives. Names of places, peoples, religions, months, days, institutions and acronyms keep
  their capitals (Indonesia, Jakarta, Senin, BPOM, Alquran, TV); an ordinary word is lower case (kebaya, samsat, islamis as KBBI
  has it). A capital that only comes from a title or a sentence start is removed.
- Hyphen and spacing: the standard (KBBI / EYD) spelling, such as duka cita, hiruk-pikuk, nonorganik, antialergi, tata laksana. For
  a loan or a word KBBI does not have, the more frequent spelling.
- Apostrophe and accent: the KBBI spelling (taaruf, iktikaf if it is on the line), else the more frequent one.
- Stray capitals, accents or marks (pRODUKSI, mungkin with an accent) always go.
- An entry with a # is a keyed homograph. kali#time, kali#river, hak#right, halaman#page, halaman#yard, bunga#flower, bunga#interest,
  seri#series and apel#apple are right and stay, and the plain entry beside them goes into the commonest of them. Any other # entry
  is a fault and goes into the plain word.

An entry that is a DIFFERENT word is never listed: AS (the country) and as (axle, ace), Minggu (Sunday) and minggu (week), ke luar
(to outside) and keluar (to go out), ITB and a word, a place and an unrelated common word. A place whose lower-case twin is only
the same place name goes into the capitalised one. The entry to keep must be on the same line. If there is nothing to remove on
any line, answer none. Nothing else in the answer.

'''
g=json.load(open(S/'twice'/f'{name}.json'))
L=['  |  '.join(f'{a} ({b}, {c})' for a,b,c in v) for v in g]
B=[L[i:i+100] for i in range(0,len(L),100)]
with ThreadPoolExecutor(8) as ex:
    res=list(ex.map(lambda j:claude(cfg,'opus',P+'\n'.join(B[j[1]]),W/j[0]/f'b{j[1]:02d}.txt'),[(w,i) for i in range(len(B)) for w in 'AB']))
mem={a:{x[0] for x in v} for v in g for a,_,_ in v}; R=[{},{}]
for k,t in enumerate(res):
    for l in t.replace('\\t','\t').splitlines():
        p=l.strip().strip('`').split('\t')
        if len(p)>1 and p[1] in mem.get(p[0],()) and p[0]!=p[1]: R[k%2][p[0]]=(p[1],p[2] if len(p)>2 else '')
def end(r,a):
    seen={a}; t=r[a][0]
    while t in r and t not in seen: seen.add(t); t=r[t][0]
    return t
R=[{a:(end(r,a),r[a][1]) for a in r} for r in R]
ag={a:R[0][a] for a in R[0] if a in R[1] and R[1][a][0]==R[0][a][0]}
one=[[a,R[0].get(a,('-',))[0],R[1].get(a,('-',))[0],' | '.join(f'{x[0]} ({x[1]}, {x[2]})' for v in g if any(y[0]==a for y in v) for x in v)] for a in {**R[0],**R[1]} if a not in ag]
json.dump([ag,one],open(S/'twice'/f'{name}.out.json','w'),ensure_ascii=False,indent=0)
print(len(g),'groups agreed',len(ag),'differ',len(one)); [print('\t'.join(o)) for o in one]
