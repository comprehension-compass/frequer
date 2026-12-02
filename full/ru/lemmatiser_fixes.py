"""Lemmatiser-fix log: every merge decision in corpora/review/ru.tsv, classified. Input for the next ru release."""
import csv, sys, json, re
review, routed, out = sys.argv[1:4]
freq = {}
for r in csv.DictReader(open(routed), delimiter='\t'):
    freq[r['lemma']] = (r.get('rank') or r.get('# rank',''), r.get('freq',''), r.get('pos',''), r.get('forms',''))
last = {}
for line in open(review):
    if line.startswith('#') or not line.strip(): continue
    p = line.rstrip('\n').split('\t')
    last[p[0]] = p
def cls(lem, tgt):
    if lem.replace('ё','е') == tgt.replace('ё','е') and lem != tgt: return 'yo-missing'
    if lem[:1].isupper() and lem.lower() == tgt: return 'common-word-capitalised'
    if lem.lower() == tgt.lower(): return 'case'
    if len(lem)>3 and lem[:-2]==tgt[:-2] and lem[-2:] in ('ий','ый','ой') and tgt[-2:] in ('ий','ый','ой'): return 'adjective-ending'
    if re.search(r'[нкгхжшчщцв]ий$', lem) and tgt.endswith(('ый','ой')): return 'adjective-ending'
    if tgt.startswith(lem) and len(lem) < len(tgt): return 'cut-off'
    if lem.endswith(('ся','сь')) or re.search(r'(ет|ит|ют|ут|ат|ят|ешь|ишь|ем|им|л|ла|ли|ло|й|йте)$', lem) and re.search(r'(ть|ти|чь)(ся|сь)?$', tgt): return 'verb-form'
    if re.search(r'(ть|ти|чь)(ся|сь)?$', tgt): return 'participle-or-verb-form'
    return 'inflected-or-misfiled'
w = csv.writer(open(out,'w'), delimiter='\t', lineterminator='\n')
w.writerow(['lemma','correct','category','rank','frequency','pos','forms','reason'])
rows=[]
for lem,p in last.items():
    if len(p) > 1 and p[1].startswith('merge:'):
        tgt = p[1][6:]; rk,fq,pos,forms = freq.get(lem, ('','','',''))
        rows.append([lem,tgt,cls(lem,tgt),rk,fq,pos,forms,p[2] if len(p)>2 else ''])
rows.sort(key=lambda r: int(r[3]) if r[3].isdigit() else 10**9)
w.writerows(rows)
from collections import Counter
print(len(rows), Counter(r[2] for r in rows).most_common())
