import json,sys
d=json.load(open('/home/claude/latein/bestand/feinarbeit12_vorschlaege/buchpunkte_gesamt.json'))
a,b=int(sys.argv[1]),int(sys.argv[2])
for p in d['punkte']:
    if p['W'] in('B','C') and a<=p['nr']<=b and p['block']!='stamm':
        print('#',p['nr'],p['kennung'],'S',p['seite'],'|F:',p['frage'],'|B:',p['bestand'])
