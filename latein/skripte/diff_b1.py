import json,sys,unicodedata
V=json.load(open(sys.argv[1],encoding='utf-8'))
B=json.load(open(sys.argv[2],encoding='utf-8'))
vf={l['nummer']:l['wortschatz'] for l in V['lektionen']}
n=0;tot=0
def norm(s): return unicodedata.normalize('NFC',' '.join(s.split()))
for l in B['lektionen']:
    a=vf[l['nr']]; b=l['woerter']
    if len(a)!=len(b): print('L',l['nr'],'ANZAHL',len(a),len(b))
    for i in range(min(len(a),len(b))):
        tot+=1
        for f in ('latein','deutsch'):
            x=norm(a[i][f]); y=norm(b[i][f])
            if x!=y:
                n+=1; print(f"L{l['nr']}/{i+1} {f}\n   Datei: {x}\n   B    : {y}  {('['+b[i]['unsicher']+']') if b[i].get('unsicher') else ''}")
print('Zeilen',tot,'Abweichungen',n)
