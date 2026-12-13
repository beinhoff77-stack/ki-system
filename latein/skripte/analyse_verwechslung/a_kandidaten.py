import sys; sys.path.insert(0,'/home/claude/skripte/analyse_verwechslung')
from lib import *
import itertools, json
L=lemmata(); S=stufen()
idx={x['lemma_id']:x for x in L}
def var(x):
    return [strip(v).strip() for v in re.split(r'[/,]',x['grundform'])]
def bed(x):
    return '; '.join(b['deutsch'] for b in x['bedeutungen_gesamt']).replace('\n',' ')[:70]
def info(x):
    return dict(lemma_id=x['lemma_id'],grundform=x['grundform'],wortart=x['wortart'],lektion=lek(x),band=x['erste_einfuehrung']['band'],stufe=S[x['lemma_id']]['stufe_v2'],deutsch=bed(x))
def short(x): return f"{x['lemma_id'][2:]}:{x['grundform']}({x['wortart'][:3]},L{lek(x)},S{S[x['lemma_id']]['stufe_v2']}) {bed(x)[:40]}"
items=[(x,var(x)) for x in L]
res={'1':[],'2':[]}
for (a,va),(b,vb) in itertools.combinations(items,2):
    best=9;bp=None
    for p in va:
        for q in vb:
            if min(len(p),len(q))>=4 and ' ' not in p and ' ' not in q:
                d=lev(p,q,2)
                if d<best: best=d;bp=(p,q)
    if best in (1,2):
        res[str(best)].append((a['lemma_id'],b['lemma_id'],bp))
if __name__=='__main__':
    import sys
    mode=sys.argv[1]
    for a,b,bp in res[mode]:
        A,B=idx[a],idx[b]
        sa,sb=S[a]['stufe_v2'],S[b]['stufe_v2']
        if mode=='2':
            if A['wortart']!=B['wortart']: continue
            p,q=bp
            if not (p[:3]==q[:3] or p[-3:]==q[-3:]) : continue
        if sa==3 and sb==3: continue
        print(short(A),'||',short(B))
