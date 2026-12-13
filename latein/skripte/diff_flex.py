import json,sys,unicodedata,difflib,re
def norm(s):
    s=unicodedata.normalize('NFC',s).replace('...','…')
    s=re.sub(r'\s*/\s*','/',s)
    return ' '.join(s.split())
def flat(ws):
    out=[]
    for w in ws:
        la=w['latein'].split('\n'); de=w['deutsch'].split('\n')
        if len(la)==len(de) and len(la)>1:
            out+= [(norm(a),norm(d)) for a,d in zip(la,de)]
        else: out.append((norm(w['latein'].replace('\n',' ')),norm(w['deutsch'].replace('\n',' '))))
    return out
def load(p):
    j=json.load(open(p,encoding='utf-8')); r={}
    for l in j['lektionen']:
        r[l.get('nummer',l.get('nr'))]=flat(l.get('wortschatz',l.get('woerter')))
    return r
A=load(sys.argv[1]);B=load(sys.argv[2]);n=0
for k in sorted(B):
    a=A[k];b=B[k]
    sm=difflib.SequenceMatcher(None,[x[0] for x in a],[x[0] for x in b],autojunk=False)
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='equal':
            for i,j in zip(range(i1,i2),range(j1,j2)):
                if a[i][1]!=b[j][1]: n+=1;print(f"L{k} DE  {a[i][0]}\n    1: {a[i][1]}\n    2: {b[j][1]}")
        else:
            n+=1;print(f"L{k} {tag}\n    1: {a[i1:i2]}\n    2: {b[j1:j2]}")
print('Abweichungsstellen',n, {k:(len(A[k]),len(B[k])) for k in sorted(B)})
