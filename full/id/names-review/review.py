import csv, subprocess, sys, re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
S=Path(sys.argv[1]); model={'a':'sonnet','b':'sonnet'}
rows=list(csv.DictReader(open('/home/user/honeyeater/reference/learnable-names/review/id.tsv',encoding='utf-8'),delimiter='\t'))
rules=(S/'rules.md').read_text(); n=130
def job(x):
    who,i=x; b=rows[i:i+n]; p=S/'rev'/f'{who}-{i:05d}.tsv'
    if p.exists(): return
    body='\n'.join('\t'.join(r[k] for k in('id','kind','name','english','country','size','languages')) for r in b)
    q=f"{rules}\nRows ({len(b)}; columns id, kind, name, english, country, population, number of languages naming it):\n{body}\n"
    ids=[r['id'] for r in b]
    for t in range(3):
        r=subprocess.run(['claude','-p','--model',model[who],'--tools','','--strict-mcp-config','--no-session-persistence'],input=q,capture_output=True,text=True,cwd=S/'rev'/'cwd')
        L=[l for l in r.stdout.splitlines() if '\t' in l]
        got=[l.split('\t') for l in L]
        main=[g[0] for g in got if not g[0].startswith('bare:')]
        if sorted(main)==sorted(ids) and all(g[1] in('learnable','ignore') for g in got):
            p.write_text('\n'.join(L)+'\n'); print('ok',who,i,flush=True); return
        print('bad',who,i,t,len(main),len(ids),r.stderr[-200:],r.stdout[-200:] if len(main)<5 else set(ids)^set(main),flush=True)
with ThreadPoolExecutor(6) as ex: list(ex.map(job,[(w,i) for i in range(0,len(rows),n) for w in 'ab']))
print('done')
