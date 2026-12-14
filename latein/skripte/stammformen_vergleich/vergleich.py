import sys,json,unicodedata
d=json.loads(open(sys.argv[1],encoding='utf-8').read())
ms=sorted([m for m in d['nachrichten'] if 1826<=m['id']<=1829],key=lambda m:m['id'])
print(ms[0]['text']); print('=====')
gpt={}
for m in ms[1:]:
    for z in m['text'].split('\n'):
        t=z.split(';')
        if z.startswith('L-') and len(t)>=5:
            gpt[t[0].strip()]=[x.strip() for x in t]
a=json.load(open('/home/claude/latein/plan/formen_erzeugung/stammformen_vorschlag_autor.json'))
e=a if isinstance(a,list) else [v for v in a.values() if isinstance(v,list) and len(v)==219][0]
nf=lambda s: unicodedata.normalize('NFC',(s or '').strip())
def ol(s): return ''.join(c for c in unicodedata.normalize('NFD',s) if unicodedata.category(c)!='Mn')
gleich=0; nurlaenge=[]; versch=[]; fehlt=[]
for x in e:
    k=x['kennung']
    if k not in gpt: fehlt.append(k); continue
    g=gpt[k]
    paare=[('praes',x['praesens'],g[1]),('inf',x['infinitiv'],g[2]),('perf',x['perfekt'],g[3]),('ppp',x['ppp'] or '',g[4])]
    u=[(n,nf(p),nf(q)) for n,p,q in paare if nf(p)!=nf(q)]
    if not u: gleich+=1
    elif all(ol(p)==ol(q) for n,p,q in u): nurlaenge.append((k,u))
    else: versch.append((k,u,g[5] if len(g)>5 else '',x['sicherheit']))
print('GPT-Zeilen',len(gpt),'| gleich',gleich,'| nur Laenge',len(nurlaenge),'| verschieden',len(versch),'| fehlt',len(fehlt),fehlt[:5])
json.dump({'gleich':gleich,'nur_laenge':nurlaenge,'verschieden':versch,'fehlt':fehlt,'gpt':gpt},open(sys.argv[2],'w',encoding='utf-8'),ensure_ascii=False,indent=1)
from collections import Counter
print(Counter(n for k,u,*_ in versch for n,p,q in u))
for k,u,gs,as_ in versch[:45]: print(k,'|',' ; '.join(f'{n}: A={p} / G={q}' for n,p,q in u),'|',gs,'/',as_)
print('--- nur Laenge'); 
for k,u in nurlaenge[:20]: print(k,' ; '.join(f'{n}: A={p} / G={q}' for n,p,q in u))
