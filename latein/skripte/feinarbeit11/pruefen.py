import json,re,sys,collections
sys.path.insert(0,'/home/claude/skripte/feinarbeit11')
from ersatz import *
recs,neu=baue(); fv=formen_verweis()
R=[]
def P(*a):
    s=' '.join(str(x) for x in a); R.append(s); print(s)
# 1 Zaehlung je Muster und Band (Vorkommen, Regeltexte / Teilkarten)
cnt=collections.defaultdict(lambda:collections.Counter()); cntt=collections.defaultdict(lambda:collections.Counter())
for e in G:
    for ort,t in orte(e):
        for n,p in PAT:
            k=len(re.findall(p,t))
            if k: (cnt if ort=='regel' else cntt)[n][e['band']]+=k
P('ZAEHLUNG')
for tag,c in (('Regeltexte',cnt),('Teilkarten',cntt)):
    for n,_ in PAT:
        if c[n]: P(tag,n,dict(sorted(c[n].items())),'gesamt',sum(c[n].values()))
# 2 Restmuster nach Anwendung
rest=[]
for (i,ort),t in neu.items():
    for s,en in spans(t):
        sa=t[s:en]
        for n,p in PAT:
            if n in('Formen-Verweis',): continue
            if re.search(p,sa) and not (n=='Grafik/Bild' and 'Als Bild' in sa): rest.append((i,ort,n,sa[:80]))
P('PRUEFUNG Restmuster (ausser Formen-Verweis und markierte Falsch-Treffer):',len(rest)); [P(' ',r) for r in rest]
# 2b Formen-Verweis: alle haben gefuelltes Formen-Feld?
P('PRUEFUNG Formen-Verweise bleiben:',len(fv),'davon ohne gefuelltes Formen-Feld:',sum(1 for x in fv if x['art']!='formen_verweis_bleibt'))
# 3 Laengenzeichen
LZ=re.compile(r'[āēīōūȳĀĒĪŌŪĕĭŏŭĔĬŎŬ]')
tok=lambda t:[w for w in re.findall(r'[^\W\d_]+',t) if LZ.search(w)]
fehl=[];neuF=[]
for e in G:
    allowed=collections.Counter()
    src=e['regel']+' '+json.dumps(e['buchbeispiele'],ensure_ascii=False)+' '+json.dumps(e['formen'],ensure_ascii=False)+' '+' '.join(x['text'] for x in e.get('teilkarten') or [])
    allowedset=set(tok(src))
    for ort,t in orte(e):
        n=neu.get((e['id'],ort),t)
        a=collections.Counter(tok(t)); b=collections.Counter(tok(n))
        for w,c in a.items():
            if b[w]<c: fehl.append((e['id'],ort,w))
        for w in b:
            if w not in a and w not in allowedset: neuF.append((e['id'],ort,w))
        # neue Woerter ueberhaupt (auch ohne Laengenzeichen) die nicht im alten Text stehen
P('PRUEFUNG Laengenzeichen: Formen aus altem Text die im neuen fehlen:',len(fehl),fehl)
P('PRUEFUNG neue lateinische Formen (mit Laengenzeichen) ausserhalb Regeltext/Buchbeispiele/Formen:',len(neuF),neuF)
# 4 neue Woerter gesamt zur Sichtung
neuw=collections.Counter()
for (i,ort),n in neu.items():
    old=dict(orte(B[i]))[ort]
    ow=set(re.findall(r'[^\W\d_]+',old)); 
    for w in re.findall(r'[^\W\d_]+',n):
        if w not in ow: neuw[w]+=1
P('NEUE WOERTER (Sichtung):',dict(neuw))
# 5 Ersetzungen: nur Fundstellen der Liste geaendert; Gesamtzahl geaenderter Texte
P('geaenderte Texte:',len(neu)-sum(1 for (i,o),t in neu.items() if t==dict(orte(B[i]))[o]),'Eintraege in verweise_ersatz.json:',len(recs)+len(fv))
json.dump(R,open('/tmp/pruef.json','w'),ensure_ascii=False)
