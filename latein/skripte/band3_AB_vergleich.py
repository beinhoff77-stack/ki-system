import json, re, unicodedata, difflib, collections
P='/home/claude/ergebnisse/'
a=json.load(open(P+'band3_formentabellen_buch_A.json')); b=json.load(open(P+'band3_formentabellen_buch_B.json'))
A=a['tabellen']; B=b['tabellen']
def norm(s):
    s=unicodedata.normalize('NFC',str(s)).replace('…','...').replace(' ',' ')
    s=s.replace(' | ',' ')
    return re.sub(r'\s+',' ',s).strip()
DE=re.compile(r'Deutsch|Bedeutung|örtlich|zeitlich|übertragen')
def isde(page,hdr):
    if page in (188,189): return True
    return bool(DE.search(hdr)) and 'Latein' not in hdr
def items(T,side):
    """Liste (page, addr, text, de, tab) ; addr=(ti,zi,ci|'bez')"""
    out=[]
    for ti,t in enumerate(T):
        pg=t['seite']; sp=t['spalten']; rows=t['zeilen']
        for zi,z in enumerate(rows):
            for ci,f in enumerate(z['formen']):
                hdr=sp[ci] if ci<len(sp) else ''
                # Bezeichnungsspalten ausschließen
                if pg==192 and 'Deponentien' in t['titel']:
                    if side=='A' and ci in (0,2): continue
                    if side=='B' and ci==1: continue
                if pg in (193,194,195,196,197) and side=='B' and hdr.startswith('Bezeichnung'): continue
                if pg==193 and side=='B' and hdr.startswith('Bezeichnung'): continue
                if pg==197 and side=='B' and hdr.startswith('Bezeichnung'): continue
                parts=[(f,None)]
                if pg==178 and 'Personal' in t['titel'] or (pg==178 and 'Possessiv' in t['titel']):
                    parts=re.split(r'\n|\s\|\s',str(f)); parts=[(p,k) for k,p in enumerate(parts)]
                    pgde=lambda k:k>0
                    for p,k in parts: out.append(dict(page=pg,addr=(ti,zi,ci),text=norm(p),de=(k>0),tab=ti,cell=ci))
                    continue
                out.append(dict(page=pg,addr=(ti,zi,ci),text=norm(f),de=isde(pg,hdr),tab=ti,cell=ci))
            # bezeichnung als Inhalt
            if side=='B' and pg in (183,184) and 'Pr' in t['titel'] and 'Präposition' in t['titel']:
                out.insert(len([o for o in out if True])-len(z['formen']),dict(page=pg,addr=(ti,zi,'bez'),text=norm(z['bezeichnung']),de=False,tab=ti,cell=-1))
            if pg==187:
                out.insert(len(out)-len(z['formen']),dict(page=pg,addr=(ti,zi,'bez'),text=norm(z['bezeichnung']),de=False,tab=ti,cell=-1))
    return out
def A_items():
    out=[]
    for ti,t in enumerate(A):
        pass
    return items(A,'A')
IA=items(A,'A'); IB=items(B,'B')
# A: Präpositionen: formen[0] ist die Präposition -> bereits Inhalt (ci=0). B: bezeichnung eingefügt vor formen. A: addr (ti,zi,0).
# B Seite 176: Tabellen kons. + Ausnahmen zeilenweise zusammenführen
def merge176(I):
    tabs=sorted(set(i['tab'] for i in I if i['page']==176))
    return I
def pageseq(I,pg,side):
    s=[i for i in I if i['page']==pg]
    if pg==176 and side=='B':
        # B-Tabellen 1 (kons) und 2 (Ausnahmen) zeilenweise vereinen
        tabs=sorted(set(i['tab'] for i in s))
        t1,t2=tabs[1],tabs[2]
        rest=[i for i in s if i['tab'] not in (t1,t2)]
        rows=collections.defaultdict(list)
        for i in s:
            if i['tab'] in (t1,t2): rows[i['addr'][1]].append(i)
        merged=[]
        for zi in sorted(rows): merged+=sorted(rows[zi],key=lambda i:(i['tab'],i['cell']))
        first=[i for i in s if i['tab']==tabs[0]]
        return first+merged+[i for i in s if i['tab']==tabs[3]]
    return s
def art(x,y,de):
    if not x: return 'fehlt in A'
    if not y: return 'fehlt in B'
    nm=lambda s:''.join(c for c in unicodedata.normalize('NFD',s) if unicodedata.category(c)!='Mn')
    hy=lambda s:s.replace('-','')
    pu=lambda s:re.sub(r'[\-,;.!?*()/–„“…:\s]','',s)
    k=[]
    if nm(x)==nm(y): k='Längenzeichen'
    elif hy(x)==hy(y): k='Trennstrich'
    elif nm(hy(x))==nm(hy(y)): k='Längenzeichen+Trennstrich'
    elif pu(x)==pu(y): k='Satzzeichen'
    elif nm(pu(x))==nm(pu(y)): k='Längenzeichen+Satzzeichen'
    else: k='Buchstabe'
    return ('deutsche Bedeutung ('+k+')') if de else k
pages=sorted(set(i['page'] for i in IA)|set(i['page'] for i in IB))
stat={}; abw=[]; status={}  # status[addrA] -> list of (gleich bool, tA,tB)
zusatzB=collections.defaultdict(list)
def ctx(side,addr,T):
    ti,zi,ci=addr; t=T[ti]; z=t['zeilen'][zi]
    col=t['spalten'][ci] if isinstance(ci,int) and ci<len(t['spalten']) else ('Bezeichnung' if ci=='bez' else '')
    return t['titel'],z['bezeichnung'],col
def tabkurz(t): return t.split(' – ')[-1] if len(t)>60 else t
for pg in pages:
    sa=pageseq(IA,pg,'A'); sb=pageseq(IB,pg,'B')
    ta=[i['text'] for i in sa]; tb=[i['text'] for i in sb]
    sm=difflib.SequenceMatcher(None,ta,tb,autojunk=False)
    pairs=[]
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op=='equal':
            for k in range(i2-i1): pairs.append((sa[i1+k],sb[j1+k]))
        elif op=='replace' and i2-i1==j2-j1:
            for k in range(i2-i1): pairs.append((sa[i1+k],sb[j1+k]))
        else:
            n=max(i2-i1,j2-j1)
            for k in range(n):
                pairs.append((sa[i1+k] if i1+k<i2 else None, sb[j1+k] if j1+k<j2 else None))
    s=dict(A=len(sa),B=len(sb),gleich=0,abw=0); stat[pg]=s
    for x,y in pairs:
        tx=x['text'] if x else ''; ty=y['text'] if y else ''
        if x and y and tx==ty:
            s['gleich']+=1; status.setdefault(x['addr'],[]).append((True,tx,ty)); continue
        s['abw']+=1
        ar=art(tx,ty,(x or y)['de'])
        if x and y is None: ar='fehlt in B'
        if y and x is None: ar='fehlt in A'
        if x:
            status.setdefault(x['addr'],[]).append((False,tx,ty)); tt,zz,cc=ctx('A',x['addr'],A)
        else:
            tt,zz,cc=ctx('B',y['addr'],B); zusatzB[pg].append(ty)
        abw.append(dict(seite=pg,tabelle=tt,zeile=zz,spalte=cc,A=tx,B=ty,art=ar))
json.dump(dict(stat=stat,abw=abw),open('/home/claude/skripte/band3_AB_ergebnis.json','w'),ensure_ascii=False,indent=1)
# Konsens
kt=[]
for ti,t in enumerate(A):
    nt={k:v for k,v in t.items() if k!='zeilen'}; nz=[]
    for zi,z in enumerate(t['zeilen']):
        cl=[]
        for ci,f in enumerate(z['formen']):
            st=status.get((ti,zi,ci))
            if st is None: cl.append({'form':f,'status':'bezeichnung_kein_inhalt'}); continue
            if all(g for g,_,_ in st): cl.append({'form':f,'status':'beide_gleich'})
            else:
                # Original-Lesarten
                cl.append({'status':'strittig','A':f,'B':' // '.join(y for _,_,y in st) if len(st)>1 else st[0][2],'art':art(norm(f),' // '.join(y for _,_,y in st) if len(st)>1 else st[0][2],False)})
        zz={'bezeichnung':z['bezeichnung'],'formen':cl}
        sb_=status.get((ti,zi,'bez'))
        if sb_: zz['bezeichnung_status']='beide_gleich' if all(g for g,_,_ in sb_) else 'strittig'; 
        if sb_ and not all(g for g,_,_ in sb_): zz['bezeichnung_B']=sb_[0][2]
        nz.append(zz)
    nt['zeilen']=nz; kt.append(nt)
# Art in Konsens nachtragen (über Text)
for t in kt:
    pass
json.dump({'band':a.get('band'),'quelle':'Konsens aus Abschrift A und B, Adeamus Band 3, Anhang Formentabellen S.176-197','hinweis':'Struktur von A; Zellen: {form,status:beide_gleich} oder {status:strittig,A,B,art}; Bezeichnungsspalten ohne Inhaltsvergleich: status bezeichnung_kein_inhalt. Zellen, die nur in B stehen: zusatz_nur_B','zusatz_nur_B':{str(k):v for k,v in zusatzB.items()},'tabellen':kt},open(P+'band3_formen_buch_konsens.json','w'),ensure_ascii=False,indent=1)
for p in pages: print(p,stat[p])
print(sum(s['A'] for s in stat.values()),sum(s['B'] for s in stat.values()),sum(s['gleich'] for s in stat.values()),sum(s['abw'] for s in stat.values()))
for x in abw: print(x['seite'],'|',x['tabelle'][-25:],'|',x['zeile'],'|',x['spalte'],'|',repr(x['A']),'|',repr(x['B']),'|',x['art'])
