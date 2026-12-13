import json, re, unicodedata, collections, os
B='/home/claude/latein'; OUT=B+'/bestand'
os.makedirs(OUT,exist_ok=True)
def J(p): return json.load(open(p,encoding='utf-8'))
def dump(o,n): json.dump(o,open(f'{OUT}/{n}','w',encoding='utf-8'),ensure_ascii=False,indent=1)
def norm(s):
    s=unicodedata.normalize('NFD',s)
    return ''.join(c for c in s if not unicodedata.combining(c)).lower().strip()
GEN={'m','f','n','m/f','f/m','m/n','n/m','f/n','n/f'}

def analyse(head):
    s=' '.join(head.split())
    m=re.search(r'[,(;]',s)
    if m:
        st=s[:m.start()].strip(); rest=s[m.start():]; cut=m.group()
        if cut in ',;': rest=rest[1:]
        rest=rest.strip()
    else: st=s; rest=''; cut=''
    genus=''
    for t in s.split():
        t2=t.rstrip(',;)')
        if t2 in GEN: genus=t2; break
    toks=st.split()
    if len(toks)>=2 and toks[-1] in GEN: st=' '.join(toks[:-1])
    n=norm(st)
    if genus: wa='substantiv'
    elif cut==',' and re.search(r'(re|ri|sse|lle)$',n): wa='verb'
    else: wa='sonst'
    return st,rest,genus,wa

def entry(**k): return k
words=[]; W_notes=collections.defaultdict(list)
def mk(band,lek,seite,art,lat,de,zus,gz,mark,uns,herk,pos,notes):
    st,rest,genus,wa=analyse(lat)
    return dict(id='',band=band,lektion=lek,seite=seite,art=art,buch_latein=lat,buch_deutsch=de,buch_zusatz=zus,
      stichwort=st,formangaben=rest,genus=genus,wortart_grob=wa,gehoert_zu=gz,
      ergaenzt_nicht_im_buch=bool(herk),markierung=mark,unsicher=uns,pos_im_buch=pos,bemerkung_bestand=notes)

def unterzeile(m):
    return bool(re.search(r'eigene[rn]? (Tabellenzeile|Zeile|Block)',m) and ('eingerückt' in m or 'Wendung' in m) and 'derselben Zeile' not in m)

# ---- Band 1
d=J(B+'/band1/wortschatz/band1_wortschatz_v3.json')
for l in d['lektionen']:
    rows=[]
    for w in l['wortschatz']:
        art='wortangabe_lektuere' if l['nummer']==25 else 'lernwort'
        notes=[]
        if art=='lernwort': notes.append('Art lernwort/wendung/kasten in Quelle nicht markiert; alle als lernwort gesetzt')
        e=mk(1,l['nummer'],'',art,w['latein'],w['deutsch'],'','', '', '', w.get('deutsch_herkunft',''),None,notes)
        e['deutsch_herkunft']=w.get('deutsch_herkunft','')
        if '\n' in w['latein']: e['bemerkung_bestand'].append('Zeilenumbruch in Quelle')
        rows.append(e)
    for i,e in enumerate(rows,1): e['id']=f"W-B1-L{l['nummer']:02d}-{i:02d}"
    words+=rows
# ---- Band 2/3
for b in (2,3):
    d=J(f'{B}/band{b}/wortschatz/band{b}_wortschatz_v1.json')
    for l in d['lektionen']:
        nr=l['nr']; rows=[]; lasthead=None
        def add(e): rows.append(e)
        for w in l['woerter']:
            lat,de=w['latein'],w['deutsch']; mark=w['markierung']; uns=w['unsicher']
            kasten=mark.startswith('Kasten')
            headart='kasten_stammform' if kasten else 'lernwort'
            if unterzeile(mark) or (b==3 and lat.startswith(' ')):
                n=[]
                if lasthead is None: n.append('Unterzeile ohne vorangehendes Stichwort')
                if '\n' in lat: n.append('Unterzeile mit mehreren Zeilen als ein Eintrag belassen')
                e=mk(b,nr,l['seite'],'wendung',lat.strip() if b==3 else lat,de.strip() if b==3 else de,w['zusatz'],lasthead,mark,uns,'',w['pos'],n)
                add(e); continue
            if b==2:
                L=lat.split('\n'); G=de.split('\n')
                if len(L)==len(G): hl,hd=L[0],G[0]; wl=list(zip(L[1:],G[1:])); extra=[]
                else: hl,hd=lat,de; wl=[]; extra=['Zeilenzahl latein/deutsch verschieden, nicht getrennt']
            else:
                Ls=[x for x in lat.split('\n') if x.strip()]; Gs=[x for x in de.split('\n') if x.strip()]
                def part(X):
                    h=[];i=[]
                    for x in X:
                        (i if (x[0]==' ' or i) else h).append(x)
                    return h,i
                hL,iL=part(Ls); hG,iG=part(Gs)
                hl='\n'.join(hL); hd='\n'.join(hG); extra=[]
                if len(iL)==len(iG): wl=list(zip([x.strip() for x in iL],[x.strip() for x in iG]))
                else:
                    wl=[(x.strip(),'') for x in iL]
                    extra=[f'Wendungen: {len(iL)} lateinische vs {len(iG)} deutsche eingerückte Zeilen, Zuordnung nicht eindeutig; deutscher Block in erster Wendung']
            he=mk(b,nr,l['seite'],headart,hl,hd,w['zusatz'],'',mark,uns,'',w['pos'],list(extra) if not wl else [])
            add(he); lasthead=None  # set after id
            hrow=he
            for k,(a,g) in enumerate(wl):
                ne=mk(b,nr,l['seite'],'wendung',a,g,'',None,'','','',w['pos'],[])
                ne['_head']=he
                if extra and k==0 and iG: ne['buch_deutsch_block']='\n'.join(x.strip() for x in iG); ne['bemerkung_bestand'].append(extra[0])
                elif extra: ne['bemerkung_bestand'].append(extra[0])
                add(ne)
            lasthead=he
        # ids
        for i,e in enumerate(rows,1): e['id']=f"W-B{b}-L{nr:02d}-{i:02d}"
        # gehoert_zu
        cur=None
        for e in rows:
            if '_head' in e: e['gehoert_zu']=e['_head']['id']; del e['_head']
            elif e['art']=='wendung':
                e['gehoert_zu']=e['gehoert_zu']['id'] if isinstance(e['gehoert_zu'],dict) else ''
            else: pass
        words+=rows
# repair unterzeile gehoert_zu (stored as dict objects of head entries)
for e in words:
    if isinstance(e.get('gehoert_zu'),dict): e['gehoert_zu']=e['gehoert_zu']['id']
    if e['gehoert_zu'] is None: e['gehoert_zu']=''
    if e['seite']=='' : e.pop('seite'); 
assert len({e['id'] for e in words})==len(words)
dump(words,'woerter.json')

# ---- Grammatik
steps=[];ziele=[]
gfiles=[(1,'band1/grammatik/band1_grammatik_L01-12_neu.json'),(1,'band1/grammatik/band1_grammatik_L13-24_neu.json'),(2,'band2/grammatik/band2_grammatik_GPT.json'),(3,'band3/grammatik/band3_grammatik_L51-59_A.json'),(3,'band3/grammatik/band3_grammatik_L60-68_A.json')]
def toint(x):
    return int(x) if isinstance(x,str) and x.strip().isdigit() else x
def kenn(s): return re.sub(r'\s+','',s).replace('/','-')
for b,f in gfiles:
    d=J(f'{B}/{f}'); fn=os.path.basename(f)
    cnt=collections.Counter((e['lektion'],kenn(e['schritt'])) for e in d['eintraege'])
    seen=collections.Counter()
    for e in d['eintraege']:
        k=kenn(e['schritt']); key=(e['lektion'],k)
        suf=''
        if cnt[key]>1:
            suf='abcdefgh'[seen[key]]; seen[key]+=1
        sid=f"G-B{b}-L{e['lektion']:02d}-{k}{suf}"
        v=e.get('voraussetzungen',[])
        if isinstance(v,str): v=[v] if v.strip() else []
        v=[x for x in v if x and str(x).strip()]
        fa=len(e.get('formen') or [])
        base=dict(band=b,lektion=e['lektion'],schritt=e['schritt'],titel=e['titel'],seite=toint(e['seite']),voraussetzungen=v,quelle=fn,formen_anzahl=fa)
        s=dict(typ='schritt',id=sid,**base,art='',text='',regel=e['regel'],kennung=e['schritt'].split()[0],anzahl_kann=len(e['kann']),unsicher=e.get('unsicher',''),doppelte_kennung=bool(suf))
        steps.append(s)
        for i,kk in enumerate(e['kann'],1):
            ziele.append(dict(typ='kann',id=f"Z-{sid[2:]}-{i}",schritt_id=sid,**base,art=kk['art'],text=kk['text']))
# Wortschatz-Ziele
cntw=collections.defaultdict(collections.Counter)
for w in words: cntw[(w['band'],w['lektion'])][w['art']]+=1
wz=[]
for (b,l),c in sorted(cntw.items()):
    if c['lernwort']+c['wendung']==0: continue
    wz.append(dict(typ='wortschatz',id=f"Z-B{b}-L{l:02d}-W",band=b,lektion=l,art='wortschatz',text='Lernwörter und Wendungen der Lektion',
      anzahl_lernwoerter=c['lernwort'],anzahl_wendungen=c['wendung'],anzahl_gesamt=c['lernwort']+c['wendung'],anzahl_kastenzeilen=c['kasten_stammform'],
      quelle={1:'band1_wortschatz_v3.json'}.get(b,f'band{b}_wortschatz_v1.json')))
lern=steps+ziele+wz
ids=[e['id'] for e in lern]; dup=[i for i,c in collections.Counter(ids).items() if c>1]
assert not dup,dup
dump(lern,'lernziele.json')

# ---- Übungen
ue=[]
stepsby=collections.defaultdict(list)
for s in steps: stepsby[(s['band'],s['lektion'])].append(s)
def cands(b,l,sym):
    if l is None or not sym: return []
    toks=set(t for t in re.split(r'[\s,;/]+',sym.replace('(','').replace(')','')) if t)
    return [s['id'] for s in stepsby[(b,l)] if s['kennung'] in toks]
def zrange(t):
    m=re.search(r'(\d+)\s*[-–]\s*(\d+)',t); return f'{m.group(1)}-{m.group(2)}' if m else None
einst={}
for b in (1,2,3):
    einst[b]=J(f'{B}/band{b}/aufgaben/band{b}_einstieg_wg.json')
u1=J(B+'/band1/aufgaben/band1_uebungen_zaehlung.json')
textauf=collections.Counter()
for l in u1['lektionen']:
    for u in l['uebungen']:
        ue.append(dict(id=f"U-B1-L{l['nr']:02d}-{int(u['nr']):02d}",band=1,lektion=l['nr'],seite=l['seite'],nr=u['nr'],taetigkeit=u['taetigkeit'],thema='',loesungsart='',symbole='',schritt_kandidaten=[]))
for a in einst[1]['zwischenabschnitte']:
    p=re.match(r'\d+',a['seiten']).group()
    for u in a['uebungen']:
        ue.append(dict(id=f"U-B1-Z{p}-{int(u['nr']):02d}",band=1,abschnitt=a['abschnitt'],seite=a['seiten'],nr=u['nr'],taetigkeit=u['taetigkeit'],thema=u['thema'],loesungsart=u['loesungsart'],symbole=u['symbole'],schritt_kandidaten=[]))
for b in (2,3):
    d=J(f'{B}/band{b}/aufgaben/band{b}_uebungen.json')
    for l in d['lektionen']:
        textauf[(b,l['nr'])]=len(l.get('textaufgaben',[]))
        for u in l['uebungen']:
            ue.append(dict(id=f"U-B{b}-L{l['nr']:02d}-{int(u['nr']):02d}",band=b,lektion=l['nr'],seite=l['uebungsseite'],nr=u['nr'],taetigkeit=u['taetigkeit'],thema=u['thema'],loesungsart=u['loesungsart'],symbole=u['symbole'],schritt_kandidaten=cands(b,l['nr'],u['symbole'])))
    for z in d['zwischen_uebungen']:
        r=zrange(z['abschnitt'])
        for u in z['uebungen']:
            ue.append(dict(id=f"U-B{b}-Z{r}-{int(u['nr']):02d}",band=b,abschnitt=z['abschnitt'],seite=z['seite'],nr=u['nr'],taetigkeit=u['taetigkeit'],thema=u['thema'],loesungsart=u['loesungsart'],symbole=u['symbole'],schritt_kandidaten=[]))
        textauf[(b,'Z'+r)]=len(z.get('textaufgaben',[]))
dupu=[i for i,c in collections.Counter(e['id'] for e in ue).items() if c>1]
print('dup uebungen',dupu[:10],len(dupu))
dump(ue,'uebungen.json')
json.dump({f'{k[0]}|{k[1]}':v for k,v in textauf.items()},open('/tmp/textauf.json','w'))
