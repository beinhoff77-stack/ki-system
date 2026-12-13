import sys,json,re,glob,importlib
sys.path.insert(0,'/home/claude/skripte/feinarbeit9/teile')
sys.path.insert(0,'/home/claude/skripte/feinarbeit9')
import apply
N=apply.N
d=json.load(open('/home/claude/latein/bestand/lernziele.json'))
todo=[x for x in d if x['id'].startswith('G-') and x['band'] in(1,3) and 'regel_alt' not in x]
LANG='āēīōūȳĀĒĪŌŪăĕĭŏŭ'
def pieces(s): return re.findall(r"[\w]+",s)
def lat(w): return any(c in LANG for c in w)
def words(s): return [w.lower() for w in pieces(s) if not lat(w)]
lo=float(sys.argv[1]);hi=float(sys.argv[2]);thr=15
res=[]
for x in todo:
    neu=N[x['id']];alt=x['regel']
    a=words(alt);b=words(neu)
    A=set(tuple(a[i:i+5]) for i in range(len(a)-4))
    mark=[0]*len(b)
    nb=len(b)-4
    hit=0
    for i in range(nb):
        if tuple(b[i:i+5]) in A:
            hit+=1
            for j in range(i,i+5): mark[j]=1
    r=100*hit/nb if nb>0 else 0
    res.append((x['id'],r,b,mark))
n=0
for i,r,b,mark in res:
    if lo<=r<hi:
        runs=[];cur=[]
        for w,mk in zip(b,mark):
            if mk: cur.append(w)
            elif cur: runs.append(' '.join(cur));cur=[]
        if cur: runs.append(' '.join(cur))
        print(f'{i} {r:.0f}% ({len(b)} W):',' | '.join(runs))
        n+=1
print(n)
