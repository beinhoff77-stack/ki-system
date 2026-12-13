import json,sys,re
sys.path.insert(0,'/home/claude/skripte/feinarbeit9/f7')
from mass import abstand
r=json.load(open('/home/claude/latein/bestand/feinarbeit9_vorschlaege/regeltexte_neu.json'))
txt=open('/home/claude/ergebnisse/gpt/1768.txt').read()
ref={}
for m in re.finditer(r'^(G-B\d-L\d+-[\w+\-]+) \| (ok|ändern) \| (\d+)',txt,re.M): ref[m.group(1)]=int(m.group(3))
print(len(ref))
d=0
for x in r:
    v=abstand(x['regel_alt'],x['regel_neu'])
    if ref.get(x['id'])!=v: d+=1; print(x['id'],v,ref.get(x['id']))
print('abw',d)
