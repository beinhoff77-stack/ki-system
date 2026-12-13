import json,sys,unicodedata
n=lambda s:unicodedata.normalize('NFC',' '.join(str(s or '').replace('—','–').split()))
A=json.load(open(sys.argv[1],encoding='utf-8'))['stammformen'];B=json.load(open(sys.argv[2],encoding='utf-8'))['stammformen']
print(len(A),len(B)); d=0
import difflib
ka=[n(x.get('infinitiv')) for x in A]; kb=[n(x.get('infinitiv')) for x in B]
sm=difflib.SequenceMatcher(None,ka,kb,autojunk=False)
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag=='equal':
        for i,j in zip(range(i1,i2),range(j1,j2)):
            for f in ('praesens','perfekt','ppp','deutsch'):
                x,y=n(A[i].get(f)),n(B[j].get(f))
                if f=='ppp' and {x,y}<={'','–'}: continue
                if x!=y: d+=1; print(f"S.{A[i].get('seite')} {ka[i]} [{f}]  A: {x}  |  B: {y}")
    else:
        d+=1; print(tag,'A:',[(A[i].get('seite'),ka[i]) for i in range(i1,i2)],'B:',[kb[j] for j in range(j1,j2)])
print('Abweichungen',d)
