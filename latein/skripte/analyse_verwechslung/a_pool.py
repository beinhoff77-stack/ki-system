import sys; sys.path.insert(0,'/home/claude/skripte/analyse_verwechslung')
from a_kandidaten import *
import itertools, collections
def vparts(x):
    a=x['stammformen_voll']['angabe'].replace('\n',' ')
    a=re.sub(r'\(.*?\)','',a); a=a.split(';')[0]
    return [p.strip() for p in a.split(',') if p.strip()]
def stufe(l): return S[l]['stufe_v2']
def wa(x):
    w=x['wortart']; return 'verb' if w.startswith('verb') else w
SHORT_OK=set()   # handgepflegte Kurzwortpaare (siehe a_bauen)
pool={}  # (a,b) sortiert -> dict(arten=set, details)
def add(a,b,art,detail=''):
    k=tuple(sorted((a,b)))
    e=pool.setdefault(k,{'arten':{},})
    e['arten'].setdefault(art,[]).append(detail) if detail else e['arten'].setdefault(art,[])
# T1: gleich bis auf Längenzeichen
byst=collections.defaultdict(list)
for x in L:
    for v in re.split(r'[/]',x['grundform']):
        byst[strip(v).strip()].append(x['lemma_id'])
for k,v in byst.items():
    v=sorted(set(v))
    for a,b in itertools.combinations(v,2):
        add(a,b,'T1_laengenzeichen',k)
# T2: Abstand
for mode in ('1','2'):
    for a,b,bp in res[mode]:
        A,B=idx[a],idx[b]
        sa,sb=stufe(a),stufe(b)
        if sa==3 and sb==3: continue
        p,q=bp
        if mode=='1':
            if wa(A)!=wa(B) and not (sa==1 and sb==1): continue
        else:
            if wa(A)!=wa(B): continue
            cp=0
            while cp<min(len(p),len(q)) and p[cp]==q[cp]: cp+=1
            if not (cp>=4 or p.endswith(q) or q.endswith(p)): continue
            if min(len(p),len(q))<5: continue
            if not (min(sa,sb)==1 and max(sa,sb)<=2): continue
        add(a,b,'T2_abstand'+mode,f'{p}|{q}')
# T3: Stammformen
V=[(x,vparts(x)) for x in L if x['wortart'].startswith('verb')]
for (a,pa),(b,pb) in itertools.combinations(V,2):
    sa,sb=stufe(a['lemma_id']),stufe(b['lemma_id'])
    for i,name in ((1,'praesens'),(2,'perfekt'),(3,'ppp')):
        if len(pa)>i and len(pb)>i:
            p,q=strip(pa[i]),strip(pb[i])
            if p in('–','-') or q in('–','-') or ' ' in p or ' ' in q: continue
            if len(p)<4: continue
            d=lev(p,q,1)
            if d==0:
                add(a['lemma_id'],b['lemma_id'],'T3_identisch_'+name,f'{pa[i]}|{pb[i]}')
            elif d==1 and name!='praesens':
                if sa==3 and sb==3: continue
                if not (min(sa,sb)==1 and max(sa,sb)<=2) and not (sa==2 and sb==2): continue
                if name=='ppp' and (len(p)<5 or lev(strip(pa[0]),strip(pb[0]),4)>3): continue
                add(a['lemma_id'],b['lemma_id'],'T3_stammform_'+name,f'{pa[i]}|{pb[i]}')
if __name__=='__main__':
    c=collections.Counter()
    for k,e in pool.items():
        for a in e['arten']: c[a]+=1
    print(len(pool),c)
