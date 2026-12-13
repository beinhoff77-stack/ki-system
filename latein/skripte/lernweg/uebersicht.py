import json,sys
d=json.load(open('/home/claude/latein/bestand/lernziele.json'))
lo,hi=int(sys.argv[1]),int(sys.argv[2])
for e in d:
    if e['band']==1 and lo<=e['lektion']<=hi:
        if e['typ']=='schritt':
            print('S',e['id'],e['titel'],'|',e.get('art_des_schritts'),'|stufe',e.get('stufe'),'|vor',e.get('voraussetzungen'),'|vw',e.get('verweist_auf'),'|F',e.get('formen_anzahl'),'|TK',len(e.get('teilkarten') or []))
        elif e['typ']=='kann':
            print('  Z',e['id'],e.get('art'),'|',e.get('text') or e.get('kann'),'|',e.get('stufe'))
        else:
            print('W',e['id'],e.get('titel'),{k:v for k,v in e.items() if k in('anzahl','lernwoerter')})
