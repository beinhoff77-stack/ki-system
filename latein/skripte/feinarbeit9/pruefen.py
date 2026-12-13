import sys,json,re
sys.path.insert(0,'/home/claude/skripte/feinarbeit9')
import apply
N=apply.N
HIN=json.load(open('/home/claude/skripte/feinarbeit9/hinweise.json')) if __import__('os').path.exists('/home/claude/skripte/feinarbeit9/hinweise.json') else {}
d=json.load(open('/home/claude/latein/bestand/lernziele.json'))
todo=[x for x in d if x['id'].startswith('G-') and x['band'] in(1,3) and 'regel_alt' not in x]
LANG='āēīōūȳĀĒĪŌŪăĕĭŏŭ'
def pieces(s): return re.findall(r"[\w]+",s)
def lat(w): return any(c in LANG for c in w)
def ngr(s):
    ws=[w.lower() for w in pieces(s) if not lat(w)]
    return [tuple(ws[i:i+5]) for i in range(len(ws)-4)]
out=[];fehl={};ueber=[]
for x in todo:
    neu=N[x['id']];alt=x['regel']
    e={'id':x['id'],'regel_alt':alt,'regel_neu':neu}
    if x['id'] in HIN: e['hinweis']=HIN[x['id']]
    out.append(e)
    pa=set(p for p in pieces(alt) if lat(p)); pn=set(pieces(neu))
    m=sorted(p for p in pa if p not in pn)
    if m: fehl[x['id']]=m
    A=set(ngr(alt));B=ngr(neu)
    if B:
        r=sum(1 for g in B if g in A)/len(B)
        if r>0.15: ueber.append((x['id'],round(100*r,1)))
json.dump(out,open('/home/claude/ergebnisse/feinarbeit9/regeltexte_neu.json','w'),ensure_ascii=False,indent=1)
print('Eintraege',len(out))
print('fehlende Formen',len(fehl));
for k,v in fehl.items(): print(k,v)
print('ueber 15%',ueber)
import collections
r=[round(100*sum(1 for g in ngr(N[x['id']]) if g in set(ngr(x['regel'])))/max(1,len(ngr(N[x['id']]))),1) for x in todo]
print('max %',max(r),'mittel %',round(sum(r)/len(r),1))
print('identische Saetze:',sum(1 for x in todo for sz in re.split(r'(?<=[.!?])\s+',N[x['id']]) if len(sz.split())>6 and sz in x['regel']))
print('Band',collections.Counter(e['id'].split('-')[1] for e in out))
