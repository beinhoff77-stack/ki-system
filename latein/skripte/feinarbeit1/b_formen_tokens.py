import json,re,unicodedata,collections
B='/home/claude/latein'
def J(p): return json.load(open(B+'/'+p,encoding='utf-8'))
def strip(s): return ''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c))
SKIP=('hinweis','hinweis_A','a','b','A','B','status','spalten','titel','fussnoten','bezeichnung_A')
def strs(o,acc,ctx):
    if isinstance(o,str): acc.append((o,ctx))
    elif isinstance(o,list): [strs(x,acc,ctx) for x in o]
    elif isinstance(o,dict):
        c=o.get('bezeichnung',ctx) if isinstance(o.get('bezeichnung'),str) else ctx
        for k,v in o.items():
            if k in SKIP or k=='bezeichnung': continue
            strs(v,acc,c)
V=collections.defaultdict(lambda: collections.defaultdict(list))
F={1:'band1_formen_buch_konsens.json',2:'band2_formentabellen_buch_A.json',3:'band3_formentabellen_buch_A.json'}
P={1:'band1/formen/',2:'band2/formen/',3:'band3/formen/'}
for b in (1,2,3):
    d=J(P[b]+F[b])
    for t in d['tabellen']:
        acc=[]; strs(t.get('zeilen',[]),acc,'')
        for s,ctx in acc:
            if 'wurde' in s or 'hatte' in s: pass
            for tok in re.findall(r"[^\W\d_]+(?:-[^\W\d_]+)*!?",unicodedata.normalize('NFC',s)):
                if len(tok.replace('-',''))<3 or re.search('[äöüÄÖÜß]',tok): continue
                V[strip(tok).lower().replace('-','')][tok].append((b,t['seite'],t['titel'][:50],ctx[:30]))
out=[]
for k,v in V.items():
    if len(v)<2: continue
    bands=set(b for L in v.values() for b,_,_,_ in L)
    if len(bands)<2: continue
    out.append((k,{s:sorted({(b,p) for b,p,_,_ in L}) for s,L in v.items()},{s:sorted({(t,c) for _,_,t,c in L})[:2] for s,L in v.items()}))
json.dump(out,open('/home/claude/skripte/feinarbeit1/formen_tokens_roh.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(V),len(out))
for k,a,c in out: print(k,a)
