import json
d=json.load(open('/home/claude/latein/bestand/feinarbeit12_vorschlaege/buchpunkte_gesamt.json'))
P=d['punkte']
from collections import Counter
print(Counter((p['block'],p['W'],p['status']) for p in P))
print(P[0].keys())
for p in P:
    if p['W'] in('B','C'):
        print(p['nr'],p['block'],p['W'],p['status'],'B%s L%s'%(p['band'],p['lektion']),p['seite'],p['kennung'],'|',p['nennform'],'|',p['frage'][:160],'|',p['bestand'][:260].replace('\n',' '),'|Q:',p['quelle'][:70])
