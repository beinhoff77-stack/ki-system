import sys, json, re, unicodedata
sys.path.insert(0,'/home/claude/skripte')
from buch_teil_252 import T
W=json.load(open('/home/claude/paket/Adeamus 1 Formen Musterwoerter.json'))['woerter']
def norm(s):
    s=unicodedata.normalize('NFD',s)
    s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    s=s.lower().replace('-','').replace('!','').replace(' ','').replace('v','u').replace('j','i')
    return s
def tab(page,start):
    for t in T:
        if t['seite']==page and t['titel'].startswith(start): return t
    raise KeyError((page,start))
def rows(t):
    r=[]
    for z in t['zeilen']:
        left=z.split(' || ')[0]
        right=z.split(' || ')[1] if ' || ' in z else None
        r.append((left.split(' | '), right.split(' | ') if right else None))
    return r
def fl(w,pred):
    return [(x['bezeichnung'],[norm(f) for f in x['formen']]) for x in w['formen'] if pred(x['bezeichnung'])]
res=[]  # (word, slot, buch, datei)
def chk(word,slot,buch,datei_forms):
    ok = norm(buch) in datei_forms
    res.append((word,slot,buch,datei_forms,ok))
caseorder=['Nominativ Singular','Akkusativ Singular','Genitiv Singular','Dativ Singular','Ablativ Singular','Nominativ Plural','Akkusativ Plural','Genitiv Plural','Dativ Plural','Ablativ Plural']
def cases(word,prefix=''):
    d={}
    for x in W[word]['formen']:
        b=x['bezeichnung']
        if prefix and not b.startswith(prefix): continue
        if not prefix and any(k in b for k in ('Komparativ','Superlativ','maskulin','feminin','neutrum')): continue
        key=b[len(prefix):].strip() if prefix else b
        if prefix and any(k in key for k in ('Komparativ','Superlativ')): continue
        d[key]=[norm(f) for f in x['formen']]
    return d
lab2case={'Nom. Sg.':'Nominativ Singular','Gen. Sg.':'Genitiv Singular','Dat. Sg.':'Dativ Singular','Akk. Sg.':'Akkusativ Singular','Abl. Sg.':'Ablativ Singular','Nom. Pl.':'Nominativ Plural','Gen. Pl.':'Genitiv Plural','Dat. Pl.':'Dativ Plural','Akk. Pl.':'Akkusativ Plural','Abl. Pl.':'Ablativ Plural'}
# Substantive 240
t1=tab(240,'1 Substantive: a-Dekl'); t2=tab(240,'1 Substantive: kons')
for left,_ in rows(t1):
    if left[0] in lab2case:
        c=lab2case[left[0]]
        chk('dominus',c,left[2],cases('dominus')[c]); chk('ager',c,left[4],cases('ager')[c])
for left,_ in rows(t2):
    if left[0] in lab2case and left[5]!='–':
        c=lab2case[left[0]]
        chk('mare',c,left[5],cases('mare')[c])
# Adjektive bonus/pulcher 240
t3=tab(240,'2 Adjektive')
for left,_ in rows(t3):
    if left[0] in lab2case:
        c=lab2case[left[0]]
        vals=left[1:]
        if 'verbunden' in vals[0]:
            f1=vals[0].split(' ')[0]; f2=vals[1].split(' ')[0]; vals=[f1]*3+[f2]*3
        for i,g in enumerate(['maskulin','feminin','neutrum']):
            chk('bonus',g+' '+c,vals[i],cases('bonus',g+' ')[c])
            chk('pulcher',g+' '+c,vals[3+i].replace('pulch-e-r','pulcher'),cases('pulcher',g+' ')[c])
# ingens (hand)
ing={'Nominativ Singular':('ingēns','ingēns','ingēns'),'Genitiv Singular':('ingentis',)*3,'Dativ Singular':('ingentī',)*3,'Akkusativ Singular':('ingentem','ingentem','ingēns'),'Ablativ Singular':('ingentī',)*3,'Nominativ Plural':('ingentēs','ingentēs','ingentia'),'Genitiv Plural':('ingentium',)*3,'Dativ Plural':('ingentibus',)*3,'Akkusativ Plural':('ingentēs','ingentēs','ingentia'),'Ablativ Plural':('ingentibus',)*3}
for c,v in ing.items():
    for i,g in enumerate(['maskulin','feminin','neutrum']):
        chk('ingens',g+' '+c,v[i],cases('ingens',g+' ')[c])
# Verben 247: vocare->amo, moneo, audio, agere->rego, capio
t=tab(247,'9.1')
rr=rows(t)
def verbrows(t):
    out={}
    cur=None
    cnt={}
    for left,right in rr:
        if left[0].startswith('Kopf'): continue
        lab=left[0]
        out.setdefault(lab,[]).append((left[1:],right))
    return out
vr=verbrows(t)
stem_sub={'amo':('voc','am',1),'moneo':('mon','mon',2),'audio':('aud','aud',3),'rego':('ag','reg',4),'capio':('cap','cap',5)}
slotp=['1. Person Singular','2. Person Singular','3. Person Singular','1. Person Plural','2. Person Plural','3. Person Plural']
def vf(word):
    return {x['bezeichnung']:[norm(f) for f in x['formen']] for x in W[word]['formen']}
def sub(form,col,word):
    n=norm(form)
    # replace book stem by file lemma stem
    if word=='amo': n=n.replace('uoc','am',1)
    if word=='rego': n=n.replace('ag','reg',1) if n.startswith('ag') else n
    return n
colidx={'amo':0,'moneo':1,'audio':2,'rego':3,'capio':4}
tmap={'Präs.':'Präsens Indikativ Aktiv','Imperf.':'Imperfekt Indikativ Aktiv','Fut. I':'Futur I Indikativ Aktiv'}
for word,ci in colidx.items():
    F=vf(word)
    for lab,bez in tmap.items():
        for i,(cells,_) in enumerate(vr[lab]):
            b=sub(cells[ci],ci,word)
            fo=F.get(bez+' '+slotp[i],[])
            res.append((word,bez+' '+slotp[i],cells[ci],fo,b in fo))
    # Imp
    ims=vr['Imp. Sg.'][0][0][ci]; imp=vr['Imp. Pl.'][0][0][ci]
    fo=F.get('Präsens Imperativ Aktiv 2. Person Singular',[]); fo2=F.get('Präsens Imperativ Aktiv 2. Person Plural',[])
    res.append((word,'Imperativ Sg (Präsens)',ims,fo,sub(ims,ci,word) in fo))
    res.append((word,'Imperativ Pl (Präsens)',imp,fo2,sub(imp,ci,word) in fo2))
    inf=vr['Inf.'][0][0][ci]
    res.append((word,'Infinitiv Präsens',inf,F.get('Präsens Infinitiv Aktiv',[]),sub(inf,ci,word) in F.get('Präsens Infinitiv Aktiv',[])))
# Perfektstamm nur a-Konj. (vocav-): gegen amo
F=vf('amo')
pm={'Perf':'Perfekt Indikativ Aktiv','Plqupf.':'Plusquamperfekt Indikativ Aktiv','Fut. II':'Futur II Indikativ Aktiv'}
for lab,bez in pm.items():
    for i,(cells,right) in enumerate(vr[lab] if lab in vr else []):
        pass
for lab_l,(left_lab,bez) in {'Präs.':('Perf','Perfekt Indikativ Aktiv'),'Imperf.':('Plqupf.','Plusquamperfekt Indikativ Aktiv'),'Fut. I':('Fut. II','Futur II Indikativ Aktiv')}.items():
    for i,(cells,right) in enumerate(vr[lab_l]):
        b=norm(right[1]).replace('uoc','am',1)
        fo=F.get(bez+' '+slotp[i],[])
        res.append(('amo',bez+' '+slotp[i],right[1],fo,b in fo))
infp=vr['Inf.'][0][1][1]
res.append(('amo','Perfekt Infinitiv Aktiv',infp,F.get('Perfekt Infinitiv Aktiv',[]),norm(infp).replace('uoc','am',1) in F.get('Perfekt Infinitiv Aktiv',[])))
# Sonderkonjugationen
def sonder(word,tabtitle,ci,ncols,prefix_sub=None,impl=None):
    t=tab(*tabtitle); rr_=rows(t)
    F=vf(word); 
    byl={}
    for left,right in rr_:
        byl.setdefault(left[0],[]).append((left,right))
    for lab,bez in {'Präs.':'Präsens Indikativ Aktiv','Imperf.':'Imperfekt Indikativ Aktiv','Fut. I':'Futur I Indikativ Aktiv'}.items():
        for i,(left,right) in enumerate(byl[lab]):
            b=left[1+ci]; res.append((word,bez+' '+slotp[i],b,F.get(bez+' '+slotp[i],[]),norm(b) in F.get(bez+' '+slotp[i],[])))
    for lab,bez in {'Perf.':'Perfekt Indikativ Aktiv','Plqupf.':'Plusquamperfekt Indikativ Aktiv','Fut. II':'Futur II Indikativ Aktiv'}.items():
        pass
    # right side
    rl={'Präs.':'Perf.','Imperf.':'Plqupf.','Fut. I':'Fut. II'}
    rb={'Perf.':'Perfekt Indikativ Aktiv','Plqupf.':'Plusquamperfekt Indikativ Aktiv','Fut. II':'Futur II Indikativ Aktiv'}
    for lab,rlab in rl.items():
        for i,(left,right) in enumerate(byl[lab]):
            b=right[1+ci]; bez=rb[rlab]
            res.append((word,bez+' '+slotp[i],b,F.get(bez+' '+slotp[i],[]),norm(b) in F.get(bez+' '+slotp[i],[])))
    inf=byl['Inf. Präs.'][0]
    res.append((word,'Infinitiv Präsens',inf[0][1+ci],F.get('Präsens Infinitiv Aktiv',[]),norm(inf[0][1+ci]) in F.get('Präsens Infinitiv Aktiv',[])))
    b=inf[1][1+ci]
    res.append((word,'Infinitiv Perfekt',b,F.get('Perfekt Infinitiv Aktiv',[]),norm(b) in F.get('Perfekt Infinitiv Aktiv',[])))
    return byl
sonder('sum',(248,'9.2 Sonderkonjugationen'),0,2)
sonder('possum',(248,'9.2 Sonderkonjugationen'),1,2)
# velle/nolle/malle (nolo, malo)
t=tab(248,'9.2.2'); 
import collections
for word,ci in (('nolo',1),('malo',2)):
    F=vf(word); byl={}
    for left,right in rows(t): byl.setdefault(left[0],[]).append((left,right))
    for lab,bez in {'Präs.':'Präsens Indikativ Aktiv','Imperf.':'Imperfekt Indikativ Aktiv','Fut. I':'Futur I Indikativ Aktiv'}.items():
        for i,(left,right) in enumerate(byl[lab]):
            b=left[1+ci]; fo=F.get(bez+' '+slotp[i],[]); res.append((word,bez+' '+slotp[i],b,fo,norm(b) in fo))
    rl={'Präs.':('Perfekt Indikativ Aktiv'),'Imperf.':'Plusquamperfekt Indikativ Aktiv','Fut. I':'Futur II Indikativ Aktiv'}
    for lab,bez in rl.items():
        for i,(left,right) in enumerate(byl[lab]):
            b=right[1+ci]; fo=F.get(bez+' '+slotp[i],[]); res.append((word,bez+' '+slotp[i],b,fo,norm(b) in fo))
    inf=byl['Inf. Präs.'][0]
    res.append((word,'Infinitiv Präsens',inf[0][1+ci],F.get('Präsens Infinitiv Aktiv',[]),norm(inf[0][1+ci]) in F.get('Präsens Infinitiv Aktiv',[])))
    res.append((word,'Infinitiv Perfekt',inf[1][1+ci],F.get('Perfekt Infinitiv Aktiv',[]),norm(inf[1][1+ci]) in F.get('Perfekt Infinitiv Aktiv',[])))
# eo
t=tab(249,'9.2.3'); F=vf('eo'); byl={}
for left,right in rows(t): byl.setdefault(left[0],[]).append((left,right))
for lab,bez in {'Präs.':'Präsens Indikativ Aktiv','Imperf.':'Imperfekt Indikativ Aktiv','Fut. I':'Futur I Indikativ Aktiv'}.items():
    for i,(left,right) in enumerate(byl[lab]):
        b=left[1]; fo=F.get(bez+' '+slotp[i],[]); res.append(('eo',bez+' '+slotp[i],b,fo,norm(b) in fo))
for lab,bez in {'Präs.':'Perfekt Indikativ Aktiv','Imperf.':'Plusquamperfekt Indikativ Aktiv','Fut. I':'Futur II Indikativ Aktiv'}.items():
    for i,(left,right) in enumerate(byl[lab]):
        b=right[1]; fo=F.get(bez+' '+slotp[i],[]); res.append(('eo',bez+' '+slotp[i],b,fo,norm(b) in fo))
inf=byl['Inf. Präs.'][0]
res.append(('eo','Infinitiv Präsens',inf[0][1],F.get('Präsens Infinitiv Aktiv',[]),norm(inf[0][1]) in F.get('Präsens Infinitiv Aktiv',[])))
res.append(('eo','Infinitiv Perfekt',inf[1][1],F.get('Perfekt Infinitiv Aktiv',[]),norm(inf[1][1]) in F.get('Perfekt Infinitiv Aktiv',[])))
# is
F=vf('is'); t=tab(242,'3.3')
gm={0:'maskulin',1:'feminin',2:'neutrum'}
for left,_ in rows(t):
    if left[0] in lab2case:
        c=lab2case[left[0]]
        vals=left[1:]
        if len(vals)==1: vals=[re.sub(r' \(m/f/n verbunden\)|\(verbunden\)','',vals[0]).strip()]*3
        for i in range(3):
            v=vals[i]
            alts=[v.split(' (')[0]]
            if '(' in v: alts.append(v.split('(')[1].rstrip(')'))
            fo=F.get(gm[i]+' '+c,[])
            for a_ in alts:
                res.append(('is',gm[i]+' '+c,a_,fo,norm(a_) in fo))
bad=[r for r in res if not r[4]]
print(len(res),'verglichen;',len(bad),'Abweichungen')
byw=collections.Counter(r[0] for r in res); badw=collections.Counter(r[0] for r in bad)
print(dict(byw)); print(dict(badw))
for r in bad: print(r[0],'|',r[1],'| Buch:',r[2],'| Datei:',r[3])
json.dump([{'wort':r[0],'slot':r[1],'buch':r[2],'datei':r[3],'ok':r[4]} for r in res],open('/home/claude/ergebnisse/band1_vergleich_zellen.json','w'),ensure_ascii=False)
