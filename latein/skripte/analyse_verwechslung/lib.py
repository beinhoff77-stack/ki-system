import json, unicodedata, re
BASE='/home/claude/latein/'
def lade(p): return json.load(open(BASE+p, encoding='utf-8'))
def strip(s):
    s=unicodedata.normalize('NFD',s)
    s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    return unicodedata.normalize('NFC',s)
def lev(a,b,maxd=3):
    if abs(len(a)-len(b))>maxd: return maxd+1
    prev=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        cur=[i]
        for j,cb in enumerate(b,1):
            cur.append(min(prev[j]+1,cur[j-1]+1,prev[j-1]+(ca!=cb)))
        prev=cur
    return prev[-1]
def lemmata(): return lade('bestand/lemmata.json')['lemmata']
def stufen():
    v=lade('plan/wichtigkeit_woerter_v2.json')['lemmata']
    return {x['lemma_id']:x for x in v}
def lek(x):
    e=x['erste_einfuehrung']; return e['lektion']  # Lektionen laufen durchgehend 1-68
