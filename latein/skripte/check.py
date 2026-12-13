import json
d='/home/claude/latein/band2/grammatik/'
g=json.load(open(d+'band2_grammatik_GPT.json'))['eintraege']
h=json.load(open(d+'band2_grammatik_L26-37_A.json'))['eintraege']+json.load(open(d+'band2_grammatik_L38-50_A.json'))['eintraege']
used=set()
for e in g:
    c=[i for i,x in enumerate(h) if x['lektion']==e['lektion'] and x['schritt']==e['schritt']]
    if len(c)>1:
        c2=[i for i in c if h[i]['seite']==e['seite']]
        c=c2 or c
    if len(c)!=1: print('PROBLEM',e['lektion'],e['schritt'],c); continue
    i=c[0]; used.add(i)
    ge={k['art'] for k in e['kann']}; he={k['art'] for k in h[i]['kann']}
    print(e['lektion'],e['schritt'],e['seite'],h[i]['seite'],'|',e['titel'],'|',h[i]['titel'][:60],'| G-only',sorted(ge-he),'H-only',sorted(he-ge))
print('H unmatched:',[(h[i]['lektion'],h[i]['schritt'],h[i]['seite']) for i in range(len(h)) if i not in used])
