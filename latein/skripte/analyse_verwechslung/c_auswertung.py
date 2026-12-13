import sys, json, collections, itertools; sys.path.insert(0,'/home/claude/skripte/analyse_verwechslung')
from lib import *
L={x['lemma_id']:x for x in lemmata()}; S=stufen()
forms=json.load(open('/home/claude/skripte/analyse_verwechslung/c_formen_alle.json'))
by=collections.defaultdict(list)
for f in forms: by[f['form_roh']].append(f)
groups=[]
for roh,fs in by.items():
    lem=sorted(set(f['lemma_id'] for f in fs))
    if len(lem)<2: continue
    groups.append((roh,fs,lem))
print(len(groups))
c=collections.Counter()
for roh,fs,lem in groups:
    arts=tuple(sorted(set(L[l]['wortart'][:4] for l in lem)))
    c[arts]+=1
for a,n in c.most_common(25): print(a,n)
def d(f): return f"{f['form']}[{L[f['lemma_id']]['grundform']}:{f['lesart']}]"
import random
random.seed(2)
sel=[g for g in groups if all(L[l]['wortart'].startswith('verb') for l in g[2])]
for roh,fs,lem in random.sample(sel,25):
    print(roh,'|',' ; '.join(sorted(set(d(f) for f in fs)))[:300])
print('-----')
sel=[g for g in groups if any(L[l]['wortart']=='substantiv' for l in g[2])]
for roh,fs,lem in sel[:80]:
    print(roh,'|',' ; '.join(sorted(set(d(f) for f in fs)))[:260])
