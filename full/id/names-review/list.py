"""Place names from the frequency list: two reviewers (sonnet) and an adjudicator (opus). usage: list.py <tag> <input.tsv: name, rank, freq, example>"""
import subprocess,sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
S=Path('/tmp/claude-0/-home-user/85e4828d-0862-59ec-a223-d2be735973ae/scratchpad/names'); tag=sys.argv[1]
rows=[l.rstrip('\n').split('\t') for l in open(sys.argv[2],encoding='utf-8')]; D=S/f'list-{tag}'; D.mkdir(exist_ok=True)
rules=(S/'rules.md').read_text().split('8. A form judged')[0]+'''8. These names come from a frequency list of Indonesian web text (rank 1 = most frequent word), so a high rank is evidence that learners meet the name, though it does not by itself make a small town learnable.
9. Everyday short names of provinces, countries and regions that news uses constantly (Jatim, Jabar, Sumut, DIY, NTB, Korsel, Jabodetabek, Jogja) are learnable.
10. Historical states and kingdoms every Indonesian knows (Majapahit, Sriwijaya, Uni Soviet) and world-famous places (Hollywood, Borobudur, Monas) are learnable; malls, stations, streets, streets named after people, housing estates and minor landmarks are ignored.
11. When the row is only another spelling, casing, a cut-off piece or a foreign form of a name, and the right Indonesian name is obvious, answer `merge:<name>` (turki -> merge:Turki, Singapore -> merge:Singapura, Hongkong -> merge:Hong Kong, sumbar -> merge:Sumbar, Pulau Bali -> merge:Bali), whether or not the target is learnable. A row that is no place at all: ignore.
12. When unsure about a lesser-known place, ignore.

Decisions: `learnable`, `ignore`, `merge:<name>`.
Answer format: one line per row, in the order given, tab-separated, nothing else:
<name>	<decision>	<short reason, may be empty>
Copy names exactly. Do not skip rows. Do not use tools.
'''
ok=lambda d: d in('learnable','ignore') or (d.startswith('merge:') and len(d)>6)
def ask(who,model,batch,i,extra=''):
    p=D/f'{who}-{i:04d}.tsv'; want=[r[0] for r in batch]
    def parse(t):
        g={}
        for l in t.splitlines():
            f=l.replace('\\t','\t').split('\t')
            if len(f)>1 and f[0] in want and ok(f[1].strip()): g[f[0]]=(f[1].strip(),f[2] if len(f)>2 else '')
        return g
    if p.exists(): return parse(p.read_text())
    body='\n'.join('\t'.join(r) for r in batch)
    for t in range(4):
        r=subprocess.run(['claude','-p','--model',model,'--tools','','--strict-mcp-config','--no-session-persistence'],input=f"{rules}\n{extra}\nRows ({len(batch)}):\n{body}\n",capture_output=True,text=True,cwd=S/'rev'/'cwd')
        g=parse(r.stdout)
        if len(g)==len(set(want)): p.write_text(r.stdout); return g
        print('bad',who,i,len(g),len(want),r.stderr[-100:],flush=True)
    raise SystemExit('failed')
def run(who,model,items,n,extra=''):
    with ThreadPoolExecutor(6) as ex:
        out={}
        for g in ex.map(lambda i: ask(who,model,items[i:i+n],i,extra),range(0,len(items),n)): out.update(g)
    return out
with ThreadPoolExecutor(2) as ex:
    a,b=[f.result() for f in [ex.submit(run,w,'sonnet',rows,100) for w in 'ab']]
# the adjudicator sees every disagreement and everything both call learnable
todo=[[*r,a[r[0]][0],b[r[0]][0]] for r in rows if a[r[0]][0]!=b[r[0]][0] or a[r[0]][0]=='learnable']
c=run('c','opus',todo,150,"You are the adjudicator. The last two columns are the decisions of two reviewers who did not see each other's. Settle every row, the agreed ones too; overturn an agreement only when it clearly breaks a rule. Be consistent.")
with open(D/'decisions.tsv','w') as f:
    for r in rows:
        k=r[0]; d=c.get(k) or a[k]; f.write('\t'.join([k,r[1],a[k][0],b[k][0],d[0],d[1]])+'\n')
print(len(rows),'disagreed',sum(a[k][0]!=b[k][0] for k in a),'adjudicated',len(todo))
