import json,collections
B='/home/claude/latein/bestand/'
z=json.load(open(B+'uebung_ziel_zuordnung.json'))
print({k:(type(v).__name__,len(v) if hasattr(v,"__len__") else v) for k,v in z.items()})
for k,v in z.items():
    if isinstance(v,list) and v: print(k,str(v[0])[:400])
    elif isinstance(v,dict): print(k,str(list(v.items())[:2])[:400])
