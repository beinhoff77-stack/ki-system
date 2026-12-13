import json
d=json.load(open('/home/claude/latein/bestand/lernziele.json'))
for x in d:
    if x['typ']=='schritt' and x['band']==1 and x['lektion']<=3:
        print('##',x['id'],x['titel'])
        print(' regel:',x['regel'][:900])
        for b in x.get('buchbeispiele',[]): print(' bb:',json.dumps(b,ensure_ascii=False)[:200])
        for f in x.get('formen',[]): print(' f:',json.dumps(f,ensure_ascii=False)[:600])
