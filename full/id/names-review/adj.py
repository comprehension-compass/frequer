import csv,glob,json,subprocess,sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
S=Path(sys.argv[1]); P='/home/user/honeyeater/reference/learnable-names/review/id.tsv'
rows=list(csv.DictReader(open(P,encoding='utf-8'),delimiter='\t')); by={r['id']:r for r in rows}
V={'a':{},'b':{}}
for w in V:
    for f in glob.glob(str(S/'rev'/f'{w}-*.tsv')):
        for l in open(f,encoding='utf-8'):
            g=l.rstrip('\n').split('\t'); V[w][g[0]]=g[1:]
ids=[]
for r in rows:
    ids.append(r['id'])
    ids+=sorted(k for k in set(V['a'])|set(V['b']) if k.startswith('bare:'+r['id']+':'))
def rec(k):
    if k in by: r=by[k]; return [k,r['kind'],r['name'],r['english'],r['country'],r['size']]
    src=by[k.split(':',1)[1].rsplit(':',1)[0]]; return [k,'bare',k.rsplit(':',1)[1],src['english'],src['country'],src['size']]
todo=[k for k in ids if 'learnable' in (V['a'].get(k,['-'])[0],V['b'].get(k,['-'])[0])]
rules=(S/'rules.md').read_text().split('Answer format:')[0]
def job(i):
    b=todo[i:i+200]; p=S/'rev'/f'adj-{i:05d}.tsv'
    if p.exists(): return
    body='\n'.join('\t'.join(rec(k)+[V['a'].get(k,['-'])[0],V['b'].get(k,['-'])[0]]) for k in b)
    q=f"""{rules}
You are the adjudicator. Two reviewers marked the rows below without seeing each other ('-' = that reviewer did not propose the bare line). Settle every row, the agreed ones too: overturn an agreement only when it clearly breaks a rule. Be consistent across the list. Only names in the spelling Indonesian texts use may be learnable.

Answer: one line per row in the order given, tab-separated: <id>	<learnable|ignore>	<short reason when you overturn or settle a disagreement>
You may add after a row a missing usual spelling: bare:<id>:<name>	learnable	<reason>
After all rows, add a line starting '# question ' for each class of case the rules do not settle, saying what you did for now. Do not use tools.

Rows ({len(b)}; id, kind, name, english, country, population, reviewer a, reviewer b):
{body}
"""
    for t in range(3):
        r=subprocess.run(['claude','-p','--model','opus','--tools','','--strict-mcp-config','--no-session-persistence'],input=q,capture_output=True,text=True,cwd=S/'rev'/'cwd')
        got=[l.split('\t')[0] for l in r.stdout.splitlines() if '\t' in l]
        if set(b)<=set(got): p.write_text(r.stdout); print('ok',i,flush=True); return
        print('bad',i,len(got),r.stderr[-200:],flush=True)
if __name__=='__main__':
    print(len(todo))
    with ThreadPoolExecutor(4) as ex: list(ex.map(job,range(0,len(todo),200)))
