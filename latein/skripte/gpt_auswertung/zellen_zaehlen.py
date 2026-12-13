import json,collections
pairs={1:'/home/claude/latein/band1/formen/band1_formen_buch_konsens.json',2:'/home/claude/latein/band2/formen/band2_formen_buch_konsens.json',3:'/home/claude/latein/band3/formen/band3_formen_buch_konsens.json'}
gpt={ # (band,seite):(abschnitte,zellen)
}
import re
msgs={}
for i in range(1646,1693):
    try: t=open(f'/home/claude/ergebnisse/gpt/{i}.txt',encoding='utf8').read()
    except: continue
    m=re.search(r'Punkt 4 · Band (\d) · S\.(\d+)',t)
    if not m: continue
    n=re.search(r'(\d+) nichtleere',t) or re.search(r'Je nichtleerer Zelle Vorkommen auf der Seite geprüft: (\d+) Werte',t)
    a=re.search(r'(\d+) Tabellenabschnitte',t)
    msgs[(int(m.group(1)),int(m.group(2)))]=(i,int(n.group(1)) if n else None,int(a.group(1)) if a else None)
res={}
for b,f in pairs.items():
    d=json.load(open(f))
    cnt=collections.defaultdict(lambda:[0,0,0,0,0])  # tabellen, cells nonempty (all), nonempty excl dash, formen entries total, empty
    for t in d['tabellen']:
        s=t['seite']; c=cnt[s]; c[0]+=1
        for z in t['zeilen']:
            for fo in z['formen']:
                w=fo.get('wert', fo.get('form'))
                c[3]+=1
                if w is None or str(w).strip()=='' : c[4]+=1; continue
                c[1]+=1
                if str(w).strip() not in ('–','-','—'): c[2]+=1
    for s in sorted(cnt):
        g=msgs.get((b,s))
        print(b,s,'Tab',cnt[s][0],'Zellen nichtleer',cnt[s][1],'ohne Strich',cnt[s][2],'leer',cnt[s][4],'| GPT',g)
