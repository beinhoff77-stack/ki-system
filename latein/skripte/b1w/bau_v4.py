import json, re, unicodedata, datetime
from difflib import SequenceMatcher
D='/home/claude/latein/band1/'
v3=json.load(open(D+'wortschatz/band1_wortschatz_v3.json',encoding='utf-8'))
B={}
for f in ('L01-12','L13-24'):
    for l in json.load(open(D+'pruefung/band1_wortschatz_%s_B.json'%f,encoding='utf-8'))['lektionen']:
        B[l['nr']]=l
def nfc(s): return re.sub(r'\s+',' ',unicodedata.normalize('NFC',s)).strip()
def key(s):
    s=unicodedata.normalize('NFD',nfc(s).replace('…','...'))
    s=''.join(c for c in s if c not in '̄̆')
    return unicodedata.normalize('NFC',s)
def parts(e):
    ps=re.split(r'\n {2,}',e['latein'])
    ds=re.split(r'\n {2,}',e['deutsch'])
    return ps,ds
out=[];unsicher=[];hinweise=[]
for L in v3['lektionen']:
    n=L['nummer']; V=L['wortschatz']
    if n==25:
        ws=[dict(pos=i+1,latein=w['latein'],deutsch=w['deutsch'],zusatz='',art='wortangabe_lektuere',gehoert_zu_pos=None,randverweis='',markierung='',**({'deutsch_herkunft':w['deutsch_herkunft']} if 'deutsch_herkunft' in w else {}),abgleich='eindeutig') for i,w in enumerate(V)]
        out.append(dict(nr=n,seite=None,woerter=ws)); continue
    bl=B[n]; P=[]
    for e in bl['woerter']:
        ps,_=parts(e)
        m=e['markierung']
        ind='eingerückt (Wendung)' in m
        kasten=m.startswith('Kasten')
        ohne='ohne fettes Stichwort' in m
        rv=re.search(r'S\.\d+',m)
        for k,p in enumerate(ps):
            P.append(dict(lat=p,key=key(p),first=(k==0),zus=e['zusatz'] if k==0 else '',mark=m if k==0 else '',
                          rv=rv.group(0) if (rv and k==0) else '',
                          art='wendung' if (k>0 or ind or ohne) else ('kasten_stammform' if kasten else 'lernwort'),
                          ohne=ohne))
    # Needleman-Wunsch
    N,M=len(V),len(P); vk=[key(w['latein']) for w in V]
    def sc(i,j):
        if vk[i]==P[j]['key']: return 2.0
        r=SequenceMatcher(None,vk[i],P[j]['key']).ratio()
        return r*1.0-0.5 if r>0.5 else -2
    gap=-1.0
    S=[[0]*(M+1) for _ in range(N+1)]; T=[[0]*(M+1) for _ in range(N+1)]
    for i in range(1,N+1): S[i][0]=i*gap;T[i][0]=1
    for j in range(1,M+1): S[0][j]=j*gap;T[0][j]=2
    for i in range(1,N+1):
        for j in range(1,M+1):
            c=[(S[i-1][j-1]+sc(i-1,j-1),0),(S[i-1][j]+gap,1),(S[i][j-1]+gap,2)]
            S[i][j],T[i][j]=max(c,key=lambda x:x[0])
    i,j=N,M; mp={}
    while i>0 or j>0:
        t=T[i][j]
        if i>0 and j>0 and t==0: mp[i-1]=j-1; i-=1;j-=1
        elif i>0 and (j==0 or t==1): i-=1
        else: j-=1
    from collections import Counter
    used=set(mp.values())
    for jj,pp in enumerate(P):
        if jj not in used: print('B-Teil unverbraucht',n,pp['lat'])
    cv=Counter(vk); cb=Counter(p['key'] for p in P)
    ws=[];lastpos=None;laststich=None
    for i,w in enumerate(V):
        pos=i+1
        r=dict(pos=pos,latein=w['latein'],deutsch=w['deutsch'],zusatz='',art='',gehoert_zu_pos=None,randverweis='',markierung='')
        if 'deutsch_herkunft' in w: r['deutsch_herkunft']=w['deutsch_herkunft']
        j=mp.get(i)
        ok=j is not None and P[j]['key']==vk[i] and cv[vk[i]]==cb[vk[i]]
        if ok:
            p=P[j]; r.update(zusatz=p['zus'],art=p['art'],randverweis=p['rv'],markierung=p['mark'])
            r['abgleich']='eindeutig'
        else:
            r['abgleich']='unsicher'
            unsicher.append((n,pos,w['latein'],P[j]['lat'] if j is not None else None))
        ws.append(r)
    # gehoert_zu: nur eindeutige Wendungen
    for k,r in enumerate(ws):
        if r['art']=='wendung':
            j=mp[k]
            if P[j]['ohne']:
                hinweise.append((n,r['pos'],r['latein'],'Wendung ohne fettes Stichwort in B – gehoert_zu_pos offen'))
                continue
            # Stichwort = naechster vorheriger Eintrag mit art != wendung (in B-Reihenfolge)
            q=k-1
            while q>=0 and ws[q]['abgleich']=='eindeutig' and ws[q]['art']=='wendung': q-=1
            if q>=0 and ws[q]['abgleich']=='eindeutig' and ws[q]['art']!='wendung': r['gehoert_zu_pos']=ws[q]['pos']
            else: hinweise.append((n,r['pos'],r['latein'],'kein Stichwort davor eindeutig'))
    out.append(dict(nr=n,seite=bl['seite'],woerter=ws))
res={'band':1,'fassung':'v4','stand':datetime.date.today().isoformat(),'lektionen':out}
json.dump(res,open(D+'wortschatz/band1_wortschatz_v4.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(dict(unsicher=unsicher,hinweise=hinweise),open('/tmp/b1w_meta.json','w'),ensure_ascii=False)
print(len(unsicher),len(hinweise))
for u in unsicher: print(u)
for h in hinweise: print(h)
