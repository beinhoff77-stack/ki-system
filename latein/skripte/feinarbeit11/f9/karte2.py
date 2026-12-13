import json,re
G='/home/claude/ergebnisse/gpt/'
V=json.load(open('/home/claude/latein/bestand/feinarbeit11_vorschlaege/verweise_ersatz.json',encoding='utf-8'))
LZ={x['id']:x for x in json.load(open('/home/claude/latein/bestand/lernziele.json',encoding='utf-8'))}
Z=[(i,e) for i,e in enumerate(V) if e['art'] not in ('falsch_treffer','formen_verweis_bleibt')]
rows=[]
for f in ('1795','1796'):
    for l in open(G+f+'.txt',encoding='utf-8').read().split('\n'):
        if re.match(r'^G-B\d-L',l):
            rows.append([x.strip() for x in l.split(' | ',3)])
for (i,e),r in zip(Z,rows):
    x=LZ[e['id']]
    if e['ort']=='regel': t=x['regel']
    else:
        n=int(e['ort'].split('#')[1]); t=[k for k in x['teilkarten'] if k['nr']==n][0]['text']
    c=t.count(e['satz_alt'])
    same = r[3]==e['satz_neu']
    print(i,e['id'],r[2],'alt_count',c,'gleich_vorschlag',same)
    if r[2]=='ändern' or not same:
        print('   ALT :',e['satz_alt']); print('   VOR :',e['satz_neu']); print('   GPT :',r[3])
