import json, re, unicodedata, collections, os
B='/home/claude/latein'; OUT=os.environ.get('BESTAND_OUT',B+'/bestand'); WORK='/home/claude/skripte/bestand_v5'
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

# ---- Band 1 (Fassung 1: Quelle band1_wortschatz_v4.json)
d=J(B+'/band1/wortschatz/band1_wortschatz_v4.json')
L25_SEITE={'nūbēs':144,'cinis':144,'avunculus':144,'liber':144,'tempestās':146,'hortus':147,'operīre':147,'mediō diē':147,'cōgere':147}
L25_SEITE={norm(k):v for k,v in L25_SEITE.items()}
l25_used=set()
for l in d['lektionen']:
    rows=[]; idbypos={}
    for i,w in enumerate(l['woerter'],1):
        assert w['pos']==i and w['abgleich']=='eindeutig'
        idbypos[w['pos']]=f"W-B1-L{l['nr']:02d}-{i:02d}"
    for w in l['woerter']:
        seite=l['seite']
        if l['nr']==25:
            k=norm(analyse(w['latein'])[0]); seite=L25_SEITE[k]; l25_used.add(k)
        notes=[]
        if '\n' in w['latein']: notes.append('Zeilenumbruch in Quelle')
        gz=idbypos[w['gehoert_zu_pos']] if w['gehoert_zu_pos'] is not None else ''
        if w['art']=='wendung' and not gz: notes.append('Wendung ohne zugehöriges Stichwort (gehoert_zu_pos in Quelle null)')
        e=mk(1,l['nr'],seite,w['art'],w['latein'],w['deutsch'],w['zusatz'],gz,w['markierung'],'',w.get('deutsch_herkunft',''),w['pos'],notes)
        e['deutsch_herkunft']=w.get('deutsch_herkunft','')
        e['randverweis']=w['randverweis']
        e['id']=idbypos[w['pos']]
        rows.append(e)
    words+=rows
assert l25_used==set(L25_SEITE),(set(L25_SEITE)-l25_used)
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
                elif w.get('deutsch_zuordnung') is not None:
                    # Fassung 4 (Feinarbeit 6): am Druckbild geklärte Zuordnung (Quelle: Feld deutsch_zuordnung), Rohblock bleibt in buch_deutsch_block
                    assert len(w['deutsch_zuordnung'])==len(iL)==len(w['deutsch_zuordnung_fortsetzung'])
                    wl=list(zip([x.strip() for x in iL],w['deutsch_zuordnung']))
                    extra=[f'Wendungen: {len(iL)} lateinische vs {len(iG)} deutsche eingerückte Zeilen, Zuordnung nicht eindeutig; deutscher Block in erster Wendung']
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
                if b==3 and w.get('deutsch_zuordnung') is not None:
                    ne['bemerkung_bestand'].append('Zuordnung der deutschen Zeile am Druckbild geklärt ('+w['deutsch_zuordnung_beleg'][k]+')')
                    if w['deutsch_zuordnung_fortsetzung'][k]: ne['_fort_von']=rows[-1]
                add(ne)
            lasthead=he
        # ids
        for i,e in enumerate(rows,1): e['id']=f"W-B{b}-L{nr:02d}-{i:02d}"
        for e in rows:
            if '_fort_von' in e: e['bemerkung_bestand'].append('gehört im Druck zur Zeile '+e['_fort_von']['id']); del e['_fort_von']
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
# ---- Fassung 3 (Feinarbeit 5); Fassung 4 (Feinarbeit 6) ändert nur Quellwerte und die Zuordnung deutscher Zeilen (siehe oben): abgeleitete Felder korrigieren, lemma_id / kernwort_lemma_ids ergänzen.
# buch_latein, buch_deutsch, buch_zusatz und alle Buchabschriften bleiben unverändert.
KORR=J(WORK+'/korrekturen_abgeleitet.json'); LEM=J(B+'/bestand/lemmata.json')
byid={w['id']:w for w in words}
for e in KORR['gehoert_zu']:
    w=byid[e['wort_id']]; assert w['art']=='wendung' and w['gehoert_zu']==e['gehoert_zu_alt'],(e['wort_id'],w['gehoert_zu'])
    if 'hinweis' in e: continue   # Kernwort = bisheriges gehoert_zu, nichts zu ändern
    w['gehoert_zu_positionell']=w['gehoert_zu']; w['gehoert_zu']=e['gehoert_zu_neu']
    if e['gehoert_zu_weitere']: w['gehoert_zu_weitere']=list(e['gehoert_zu_weitere'])
    if e['sicherheit']!='hoch': w['gehoert_zu_sicherheit']=e['sicherheit']
for e in KORR['stichwort']:
    w=byid[e['wort_id']]; assert w['stichwort']==e['stichwort_alt'] and w['formangaben']==e['formangaben_alt'],e['wort_id']
    w['stichwort']=e['stichwort_neu']; w['formangaben']=e['formangaben_neu']
for e in KORR['wortart_grob']:
    w=byid[e['wort_id']]; assert w['wortart_grob']==e['wortart_grob_alt'],e['wort_id']
    w['wortart_grob']=e['wortart_grob_neu']
kern_ueberschr={e['wort_id']:e['kernwort_lemma_ids'] for e in KORR['gehoert_zu']}
n_lid=n_kern=n_entspr=0
for l in LEM['lemmata']:
    for a in l['auftreten']:
        w=byid[a['wort_id']]; assert w['art'] in ('lernwort','kasten_stammform') and 'lemma_id' not in w
        w['lemma_id']=l['lemma_id']; n_lid+=1
for x in LEM['nicht_lemmatisiert']:
    w=byid[x['wort_id']]
    if x['art']=='wendung':
        ids=kern_ueberschr.get(x['wort_id'],x.get('kernwort_lemma_ids') or []); assert ids,x['wort_id']
        w['kernwort_lemma_ids']=list(ids); n_kern+=1
    elif x.get('entspricht_lemma_id'):
        w['entspricht_lemma_id']=x['entspricht_lemma_id']; n_entspr+=1
assert all(('lemma_id' in w)==(w['art'] in ('lernwort','kasten_stammform')) for w in words)
assert all(('kernwort_lemma_ids' in w)==(w['art']=='wendung') for w in words)
print('Fassung 3: lemma_id',n_lid,'kernwort_lemma_ids',n_kern,'entspricht_lemma_id',n_entspr)
dump(words,'woerter.json')


# ---- Grammatik
steps=[];ziele=[]
def toint(x):
    return int(x) if isinstance(x,str) and x.strip().isdigit() else x
def schritt_clean(s): return re.sub(r'\s*\(.*?\)','',s).strip()
def kenn(s):
    k=re.sub(r'\s+','',schritt_clean(s)).replace('/','-')
    return 'GESCHAFFT' if k=='Geschafft' else k
def art_des_schritts(s):
    s=schritt_clean(s)
    if s=='Geschafft': return 'uebersicht'
    t=s.split()
    if t[0].startswith('WH'): return 'wiederholung'
    last=t[-1] if len(t)>1 else ''
    return {'F':'formenlehre','S':'satzlehre'}.get(last,'')
def teil(s):
    t=schritt_clean(s).split(); last=t[-1] if len(t)>1 else ''
    return last if last in ('F','S') else ''
def vor_liste(v):
    if isinstance(v,str): v=[v] if v.strip() else []
    return [x for x in v if x and str(x).strip()]

# Band 2: Helferfassung als Basis, ChatGPT-Fassung ergänzt
H2=[];
for f in ('band2_grammatik_L26-37_A.json','band2_grammatik_L38-50_A.json'):
    for e in J(f'{B}/band2/grammatik/{f}')['eintraege']: H2.append((f,e))
G2=J(f'{B}/band2/grammatik/band2_grammatik_GPT.json')['eintraege']
pairs=J(f'{B}/band2/pruefung/band2_grammatik_G_gegen_H.json')['paare']
gidx={}
for e in G2:
    k=(e['lektion'],e['schritt']); assert k not in gidx; gidx[k]=e
pair_h={}   # index in H2 -> GPT-Eintrag
for p in pairs:
    c=[i for i,(f,e) in enumerate(H2) if e['lektion']==p['lektion'] and e['schritt']==p['schritt_H'] and e['titel']==p['titel_H'] and e['seite']==p['seite_H']]
    assert len(c)==1,(p['lektion'],p['schritt_H'],len(c))
    assert c[0] not in pair_h
    pair_h[c[0]]=gidx[(p['lektion'],p['schritt_G'])]
assert len(pair_h)==len(pairs)==len(G2)==64
H2_idx={id(e):i for i,(f,e) in enumerate(H2)}

gsrc=[]  # (band, dateiname, eintrag, gpt-eintrag oder None)
for f in ('band1_grammatik_L01-12_neu.json','band1_grammatik_L13-24_neu.json'):
    for e in J(f'{B}/band1/grammatik/{f}')['eintraege']: gsrc.append((1,f,e,None))
for i,(f,e) in enumerate(H2): gsrc.append((2,f,e,pair_h.get(i)))
for f in ('band3_grammatik_L51-59_A.json','band3_grammatik_L60-68_A.json'):
    for e in J(f'{B}/band3/grammatik/{f}')['eintraege']: gsrc.append((3,f,e,None))

cnt=collections.Counter((b,e['lektion'],kenn(e['schritt'])) for b,f,e,g in gsrc)
seen=collections.Counter()
kann_zusatz=[]   # Protokoll: übernommene ChatGPT-Kann
for b,fn,e,g in gsrc:
    k=kenn(e['schritt']); key=(b,e['lektion'],k)
    suf=''
    if cnt[key]>1: suf='abcdefgh'[seen[key]]; seen[key]+=1
    sid=f"G-B{b}-L{e['lektion']:02d}-{k}{suf}"
    v=vor_liste(e.get('voraussetzungen',[]))
    ads=art_des_schritts(e['schritt'])
    base=dict(band=b,lektion=e['lektion'],schritt=e['schritt'],titel=e['titel'],seite=toint(e['seite']),voraussetzungen=v,quelle_datei=fn,formen_anzahl=len(e.get('formen') or []),**({'seite_bis':toint(e['seite_bis'])} if 'seite_bis' in e else {}))   # Fassung 5: Zusatzfeld seite_bis (Tabelle über zwei Seiten)
    kann=[dict(art=kk['art'],text=kk['text'],quelle='helfer',quelle_datei=fn) for kk in e['kann']]
    if g is not None:
        have={kk['art'] for kk in e['kann']}
        for kk in g['kann']:
            if kk['art'] not in have:
                kann.append(dict(art=kk['art'],text=kk['text'],quelle='chatgpt',quelle_datei='band2_grammatik_GPT.json')); kann_zusatz.append((sid,kk['art']))
    s=dict(typ='schritt',id=sid,**base,art='',text='',regel=e['regel'],formen=e.get('formen') or [],buchbeispiele=e.get('buchbeispiele_kurz') or [],
           art_des_schritts=ads,teil=teil(e['schritt']),voraussetzungen_freitext=list(v),
           kennung=e['schritt'].split()[0],anzahl_kann=len(kann),anzahl_kann_helfer=sum(1 for x in kann if x['quelle']=='helfer'),
           anzahl_kann_chatgpt=sum(1 for x in kann if x['quelle']=='chatgpt'),unsicher=e.get('unsicher',''),doppelte_kennung=bool(suf))
    if g is not None:
        s['regel_zweitfassung']=g['regel']; s['quelle_zweitfassung']='band2_grammatik_GPT.json'
        if str(g.get('voraussetzungen','')).strip(): s['voraussetzungen_zweitfassung']=g['voraussetzungen']   # v2 neu (ChatGPT-Voraussetzungen, Text)
    if e.get('regel_alt'): s['regel_alt']=e['regel_alt']   # v2 neu (alter Regeltext vor Neuformulierung)
    steps.append(s)
    for i,kk in enumerate(kann,1):
        ziele.append(dict(typ='kann',id=f"Z-{sid[2:]}-{i}",schritt_id=sid,**base,art=kk['art'],text=kk['text'],quelle=kk['quelle'],art_des_schritts=ads))
        ziele[-1]['quelle_datei']=kk['quelle_datei']
# Mapping Fassung 0 -> 1 für geänderte Schritt-IDs
v0=J(OUT+'/alt_v0/lernziele.json')
v0c=collections.Counter((x['band'],x['lektion'],x['schritt']) for x in v0 if x['typ']=='schritt')
v0ids={(x['band'],x['lektion'],x['schritt']):x['id'] for x in v0 if x['typ']=='schritt'}
newc=collections.Counter((s['band'],s['lektion'],s['schritt']) for s in steps)
for s,(b,fn,e,g) in zip(steps,gsrc):
    key=(s['band'],s['lektion'],s['schritt'])
    if b==2:
        if g is None: continue
        key=(2,s['lektion'],g['schritt'])
    elif newc[key]!=1 or v0c[key]!=1: continue
    old=v0ids.get(key)
    if old and old!=s['id']: s['id_fassung0']=old
# Wortschatz-Ziele
cntw=collections.defaultdict(collections.Counter)
for w in words: cntw[(w['band'],w['lektion'])][w['art']]+=1
wz=[]
for (b,l),c in sorted(cntw.items()):
    if c['lernwort']+c['wendung']==0: continue
    wz.append(dict(typ='wortschatz',id=f"Z-B{b}-L{l:02d}-W",band=b,lektion=l,art='wortschatz',text='Lernwörter und Wendungen der Lektion',
      anzahl_lernwoerter=c['lernwort'],anzahl_wendungen=c['wendung'],anzahl_gesamt=c['lernwort']+c['wendung'],anzahl_kastenzeilen=c['kasten_stammform'],
      quelle_datei={1:'band1_wortschatz_v4.json'}.get(b,f'band{b}_wortschatz_v1.json')))
lern=steps+ziele+wz
ids=[e['id'] for e in lern]; dup=[i for i,c in collections.Counter(ids).items() if c>1]
assert not dup,dup
dump(lern,'lernziele.json')

# ---- Übungen
ue=[]
stepsby=collections.defaultdict(list); kannby=collections.defaultdict(list)
for s in steps: stepsby[(s['band'],s['lektion'])].append(s)
for z in ziele: kannby[z['schritt_id']].append(z['id'])
wzid={(z['band'],z['lektion']):z['id'] for z in wz}
SYM_RE=re.compile(r'(?<![A-Za-zäöüÄÖÜß])(WH\d?|W\d?|G\+|G\d?|Z|H|III|II|I)(?![A-Za-zäöüß+\d])')
def parse_sym(raw):
    raw=raw or ''
    lern=[]; zus=[]
    t=raw
    if re.search(r'Zauberstab',t): zus.append('Zauberstab')
    if re.search(r'\(L\)',t): zus.append('(L)')
    for w,n in (('Flagge','Flagge'),('Entenbild','Entenbild'),('Fragezeichen-Grafik','Fragezeichen-Grafik'),('Rätselsymbol','Rätselsymbol'),('Smiley','Smiley')):
        if w in t: zus.append(n)
    if re.search(r'Niveau|Punkt',t) and 'Smiley' not in t: zus.append('Niveau-Punkte')
    for m in SYM_RE.finditer(t):
        tok=m.group(1)
        if tok.startswith(('W','G')): lern.append(tok)
        else: zus.append(tok)
    rest=re.sub(r'Zauberstab|\(L\)|Flagge|Entenbild|Fragezeichen-Grafik|Rätselsymbol|Smiley-Symbol|Niveau|Punkte|Punkt|je Teil|Erklären|nur Teilaufgabe|Stufen|bei|und|statt|je|\b[a-e]\b|\d|[:;,/()\-\s]','',SYM_RE.sub('',t))
    ung=rest
    dd=lambda x:list(dict.fromkeys(x))
    return dd(lern),dd(zus),ung
def cands(b,l,lern):
    if l is None: return [],[]
    sk=[]; zk=[]
    toks=set(lern)
    for s in stepsby[(b,l)]:
        if s['kennung'] in toks and s['kennung'][0] in 'GW' and s['kennung'] not in ('W','W1','W2','W3'): sk.append(s['id'])
    if toks & {'W','W1','W2','W3'} and (b,l) in wzid: zk.append(wzid[(b,l)])
    for sid in sk: zk+=kannby[sid]
    return sk,zk
def zrange(t):
    m=re.search(r'(\d+)\s*[-–]\s*(\d+)',t); return f'{m.group(1)}-{m.group(2)}' if m else None
einst={b:J(f'{B}/band{b}/aufgaben/band{b}_einstieg_wg.json') for b in (1,2,3)}
sym_ungeklaert=[]
def mkue(id,band,rest,seite,u,art,lek=None):
    lern,zus,ung=parse_sym(u['symbole'])
    if ung: sym_ungeklaert.append((id,u['symbole'],ung))
    sk,zk=cands(band,lek,lern) if art=='lektionsuebung' else ([],[])
    d=dict(id=id,band=band,**rest,seite=seite,nr=u['nr'],taetigkeit=u['taetigkeit'],thema=u.get('thema',''),loesungsart=u.get('loesungsart',''),art=art,
           symbole=', '.join(lern),zusatzsymbole=zus,symbole_roh=u['symbole'],schritt_kandidaten=sk,ziel_kandidaten=zk)
    return d
u1=J(B+'/band1/aufgaben/band1_uebungen_v2.json'); textauf={}; lese={}
for l in u1['lektionen']:
    textauf[f"1|{l['nr']}"]=len(l['lesetext']['textaufgaben']); lese[l['nr']]=l['lesetext']
    for u in l['uebungen']:
        ue.append(mkue(f"U-B1-L{l['nr']:02d}-{int(u['nr']):02d}",1,dict(lektion=l['nr']),l['uebungsseite'],u,'lektionsuebung',l['nr']))
for a in einst[1]['zwischenabschnitte']:
    p=re.match(r'\d+',a['seiten']).group()
    art='zwischen_uebung' if a['art'].startswith(('Übungen','Üben und Vertiefen')) else 'sach_oder_textaufgabe'
    for u in a['uebungen']:
        x=mkue(f"U-B1-Z{p}-{int(u['nr']):02d}",1,dict(abschnitt=a['abschnitt']),a['seiten'],u,art)
        x['abschnitt_art']=a['art']; ue.append(x)
for b in (2,3):
    d=J(f'{B}/band{b}/aufgaben/band{b}_uebungen.json')
    for l in d['lektionen']:
        textauf[f"{b}|{l['nr']}"]=len(l.get('textaufgaben',[]))
        for u in l['uebungen']:
            ue.append(mkue(f"U-B{b}-L{l['nr']:02d}-{int(u['nr']):02d}",b,dict(lektion=l['nr']),l['uebungsseite'],u,'lektionsuebung',l['nr']))
    for z in d['zwischen_uebungen']:
        r=zrange(z['abschnitt'])
        for u in z['uebungen']:
            x=mkue(f"U-B{b}-Z{r}-{int(u['nr']):02d}",b,dict(abschnitt=z['abschnitt']),z['seite'],u,'zwischen_uebung')
            x['abschnitt_art']='Üben und Vertiefen'; ue.append(x)
        textauf[f'{b}|Z{r}']=len(z.get('textaufgaben',[]))
dupu=[i for i,c in collections.Counter(e['id'] for e in ue).items() if c>1]
assert not dupu,dupu
dump(ue,'uebungen.json')
json.dump(dict(textauf=textauf,lese={str(k):v for k,v in lese.items()},kann_zusatz=kann_zusatz,sym_ungeklaert=sym_ungeklaert),open(WORK+'/zwischen_bauen.json','w'),ensure_ascii=False)

# ---- Einführungsseiten
EF=[]
def ekenn(k):
    k=re.sub(r'\s*\(.*?\)','',k).strip()
    return k.replace(' ','').replace('/','-')
for b in (1,2,3):
    for l in einst[b]['lektionen']:
        n=l['nr']
        st=l.get('einstieg') or {}
        EF.append(dict(id=f"S-B{b}-L{n:02d}",typ='einstieg',band=b,lektion=n,seite=l['seite_einstieg'],thema=st.get('thema',''),kernfakten=st.get('kernfakten',[]),aufgaben=st.get('aufgaben',[]),unklar_lektion=l.get('unklar','')))
        cc=collections.Counter(ekenn(x['kennung']) for x in l['wortschatz_grammatik']); sn=collections.Counter()
        for x in l['wortschatz_grammatik']:
            k=ekenn(x['kennung']); suf=''
            if cc[k]>1: suf='abcdefgh'[sn[k]]; sn[k]+=1
            toks=[t for t in re.sub(r'\s*\(.*?\)','',x['kennung']).strip().split('/') if t]
            sk=[s['id'] for s in stepsby[(b,n)] if any(schritt_clean(s['schritt'])==t or schritt_clean(s['schritt']).startswith(t+' ') for t in toks)]
            EF.append(dict(id=f"E-B{b}-L{n:02d}-{k}{suf}",typ='einfuehrung',band=b,lektion=n,seite=l['seite_wg'],kennung=re.sub(r'\s*\(.*?\)','',x['kennung']).strip(),kennung_roh=x['kennung'],
              eingefuehrt=x['eingefuehrt'],methode=x['methode'],erkenntnis=x['erkenntnis'],teilaufgaben=x['teilaufgaben'],verweise=x.get('verweise',''),schritt_kandidaten=sk))
assert len({e['id'] for e in EF})==len(EF)
dump(EF,'einfuehrungen.json')

# ---- Stichwort-Gruppen
g=collections.defaultdict(list)
for w in words:
    if not w['stichwort']: continue
    g[norm(w['stichwort'])].append(w)
SG=[]
for k,v in sorted(g.items()):
    if len(v)<2: continue
    v=sorted(v,key=lambda w:(w['band'],w['lektion'],w['id']))
    SG.append(dict(stichwort=k,schreibweisen=sorted({w['stichwort'] for w in v}),anzahl=len(v),baende=sorted({w['band'] for w in v}),
      lektionen=sorted({(w['band'],w['lektion']) for w in v}),enthaelt_wendung=any(w['art']=='wendung' for w in v),
      woerter=[dict(wort_id=w['id'],band=w['band'],lektion=w['lektion'],art=w['art'],buch_latein=w['buch_latein']) for w in v]))
json.dump(SG,open(WORK+'/stichwort_gruppen_neu_gerechnet.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)  # v2: stichwort_gruppen.json im Bestand wird NICHT geschrieben (liegt bei anderem Helfer)
print('fertig',len(words),len(lern),len(ue),len(EF),len(SG))
