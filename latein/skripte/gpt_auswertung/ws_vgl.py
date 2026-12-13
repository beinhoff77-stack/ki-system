import json,re
d=json.load(open('/home/claude/latein/band1/wortschatz/band1_wortschatz_v4.json'))
p={}
for l in d['lektionen']:
    for w in l['woerter']:
        p[f"{l['nr']}.{w['pos']}"]=(w['latein'],w['deutsch'],l['seite'])
t={}
for ln in open('/home/claude/latein/fuer_gpt/band1_wortschatz_v3_pruefdatei.txt',encoding='utf8'):
    m=re.match(r'^(\d+\.\d+) \| (.*?) \| (.*)$',ln.rstrip('\n'))
    if m: t[m.group(1)]=(m.group(2),m.group(3))
print(len(p),len(t))
dif=0
for k in p:
    if k not in t: print('fehlt in txt',k,p[k]); dif+=1
    elif (p[k][0],p[k][1])!=t[k]: print(k,p[k][:2],t[k]); dif+=1
for k in t:
    if k not in p: print('nur txt',k)
print(dif)
