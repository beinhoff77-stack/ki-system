import json,collections
B='/home/claude/latein/bestand/'
d=json.load(open(B+'lernziele.json'))
L=lambda e:int(e['lektion'])
print(collections.Counter((e['typ'],e.get('art'),L(e)) for e in d if str(e['band'])=='1' and L(e)<=3))
for e in d:
    if str(e['band'])!='1' or L(e)>3: continue
    if e['typ']=='schritt':
        print('S',e['id'],e['titel'],'|',e.get('art_des_schritts'),'|vor',e.get('voraussetzungen'),'|F',e.get('formen_anzahl'),'|TK',len(e.get('teilkarten') or []),'|bsp',len(e.get('buchbeispiele') or []))
    elif e['typ']=='kann':
        print('  Z',e['id'],e.get('art'),'|',(e.get('text') or '')[:110])
    else:
        print('?',e['typ'],e['id'],{k:str(v)[:60] for k,v in e.items() if k in('titel','anzahl')})
w=json.load(open(B+'woerter.json'))
c=collections.Counter((x['lektion'],x['art'],x['wortart_grob']) for x in w if x['band']==1 and x['lektion']<=3)
for k in sorted(c):print(k,c[k])
