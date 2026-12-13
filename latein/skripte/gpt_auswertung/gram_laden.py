import json
def laden():
    out=[]
    for b,f in ((1,'band1/grammatik/band1_grammatik_L01-12_neu.json'),(1,'band1/grammatik/band1_grammatik_L13-24_neu.json'),(3,'band3/grammatik/band3_grammatik_L51-59_A.json'),(3,'band3/grammatik/band3_grammatik_L60-68_A.json')):
        d=json.load(open('/home/claude/latein/'+f))
        for i,e in enumerate(d['eintraege']):
            e=dict(e); e['band']=b; e['_datei']=f; e['_idx']=i
            out.append(e)
    return out
def zellen(e):
    c=[]
    for t in e.get('formen',[]):
        for z in t.get('zeilen',[]):
            for x in z:
                c.append(x)
    return c

import re
def buchstaben(c): return re.sub(r'[^A-Za-zĀāĒēĪīŌōŪūĂăĔĕĬĭŎŏŬŭÄÖÜäöüß]','',c)
def formwerte(e):
    """Näherung an ChatGPTs 'nichttriviale Formwerte': nichtleere Zellen mit mind. 2 Buchstaben"""
    return [c.strip() for c in zellen(e) if len(buchstaben(c.strip()))>=2]
def seiten(e): return [int(x) for x in re.findall(r'\d+',str(e['seite']))]
