import json,re
G='/home/claude/ergebnisse/gpt/'
V=json.load(open('/home/claude/latein/bestand/feinarbeit11_vorschlaege/verweise_ersatz.json',encoding='utf-8'))
Z=[(i,e) for i,e in enumerate(V) if e['art'] not in ('falsch_treffer','formen_verweis_bleibt')]
print(len(Z))
rows=[]
for f in ('1795','1796'):
    for l in open(G+f+'.txt',encoding='utf-8').read().split('\n'):
        if re.match(r'^G-B\d-L',l):
            p=[x.strip() for x in l.split(' | ',3)]
            rows.append(p)
print(len(rows))
for (i,e),r in zip(Z,rows):
    flag='' if (e['id']==r[0]) else 'MISMATCH'
    print(i,e['id'],r[0],r[1],r[2],flag)
