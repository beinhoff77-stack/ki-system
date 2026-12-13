import json
d=json.load(open('/home/claude/latein/bestand/lernziele.json'))
for x in d:
    if x['typ']=='kann' and x['band']==1 and x['lektion']<=3:
        print({k:x[k] for k in x if k in('id','schritt_id','kennung','text','schritt','teil','unsicher')})
print()
for x in d:
    if x['typ']=='schritt' and x['band']==1 and x['lektion']<=12: print(x['id'],x['seite'],x.get('voraussetzungen_freitext'))
