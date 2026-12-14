import json,re,sys
base='/home/claude/latein/bestand/'
P=json.load(open(base+'feinarbeit12_vorschlaege/buchpunkte_gesamt.json'))['punkte']
L={i['id']:i for i in json.load(open(base+'lernziele.json')) if i.get('typ')=='schritt'}
a,b=int(sys.argv[1]),int(sys.argv[2])
for p in P:
    if p['block']=='gramm' and p['W'] in 'BC' and a<=p['nr']<=b:
        ks=[k.strip() for k in re.split(r'[,/]',p['kennung'])]
        ids=[]
        for k in ks:
            if k in L: ids.append(k)
        print('#',p['nr'],p['kennung'],'| FRAGE:',p['frage'][:120])
        for k in ids[:2]:
            e=L[k]
            print('   U:',e.get('unsicher'),'| OFFEN:',e.get('regel_offen'))
