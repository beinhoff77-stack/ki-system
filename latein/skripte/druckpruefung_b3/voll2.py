import json,sys
d=json.load(open('/home/claude/latein/bestand/feinarbeit12_vorschlaege/buchpunkte_gesamt.json'))
nrs=set(map(int,sys.argv[1:]))
for p in d['punkte']:
    if p['nr'] in nrs:
        print('#',p['nr'],p['kennung'],'|F:',p['frage'],'|B:',p['bestand']);print()
