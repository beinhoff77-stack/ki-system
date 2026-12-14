import json
d=json.load(open('/home/claude/latein/bestand/feinarbeit12_vorschlaege/buchpunkte_gesamt.json'))
P=[p for p in d['punkte'] if p['W']=='A' or p['block']=='stamm']
print(len(P), sum(1 for p in P if p['W']=='A'), sum(1 for p in P if p['block']=='stamm'))
def key(p):
    pg=p.get('pages') or []
    s=min([x[1] for x in pg]) if pg else (int(p['seite']) if str(p['seite']).isdigit() else 9999)
    return (p['band'],p['block']!='stamm' and 1 or 0,s,p['nr'])
P.sort(key=key)
json.dump(P,open('/tmp/b2_punkte.json','w'),ensure_ascii=False,indent=1)
for p in P:
    print(p['band'],p['nr'],p['block'],p['W'],p['kennung'],'|',p['ort'][:60],'|',p['frage'][:140].replace('\n',' '),'|',p['bestand'][:160])
