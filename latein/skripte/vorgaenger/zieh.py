import json
d=json.load(open('/home/claude/latein/bestand/lernziele.json'))
from collections import Counter
print(Counter(x['typ'] for x in d))
print(sorted(set(k for x in d for k in x)))
S=[x for x in d if x['typ']=='schritt' and x['band']==1 and x['lektion']<=12]
print(len(S))
for x in S:
    print(x['id'],'|',x['titel'],'|',x.get('art_des_schritts'),'|',x.get('voraussetzungen'),'|',x.get('verweist_auf'))
