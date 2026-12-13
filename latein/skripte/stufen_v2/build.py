import json,sys,random,collections,re,unicodedata
sys.path.insert(0,'/home/claude/skripte/stufen_v2')
from parse import load_all
import komposita as K
from urteile_woerter import U as UW
from urteile_grammatik import U as UG
import urteile_englisch as UE
P='/home/claude/latein/'
W,Gr,E1,E2,bad=load_all()
wj=json.load(open(P+'plan/wichtigkeit_woerter.json'))
wl={l['lemma_id']:l for l in wj['lemmata']}
lem={l['lemma_id']:l for l in json.load(open(P+'bestand/lemmata.json'))['lemmata']}
gj=json.load(open(P+'plan/wichtigkeit_grammatik.json'))
gl={s['g_id']:s for s in gj['schritte']}
ab=json.load(open(P+'plan/wortschatz_abgleich_kernlisten.json'))['adeamus_lemmata']
abd={a['lemma_id']:a for a in ab}
def de(i): return '; '.join(b['deutsch'].replace('\n',' ') for b in lem[i]['bedeutungen_gesamt'])
# ---------------------------------------------------------------- WOERTER
gptw={p[0]:p for n,p in W}
# gelesene Menge rekonstruiert (126 unsicher + 60 S2 DCC 301-500 + 119 S3 B1/B2)
unsicher={i for i,l in wl.items() if l['unsicher']}
s2={i for i,l in wl.items() if l['stufe']==2 and l['dcc_rang'] and 301<=l['dcc_rang']<=500}
s3={i for i,l in wl.items() if l['stufe']==3 and l['band'] in (1,2)}
gelesen=unsicher|s2|s3
assert len(gelesen)==291
def median3(a,b,c):
    v=[a,b,c]
    for x in set(v):
        if v.count(x)>=2: return x
    return sorted(v)[1]
komp=K.anwenden(); kd={k['lemma_id']:k for k in komp}
woerter=[]
for l in wj['lemmata']:
    i=l['lemma_id']; e={'lemma_id':i,'grundform':l['grundform'],'wortart':l['wortart'],'band':l['band'],'lektion':l['lektion'],'deutsch':de(i)}
    e['stufe_v1']=l['stufe']; e['stufe_helfer']=l['stufe']
    e['gelesen_von_chatgpt']=i in gelesen
    if i in gptw:
        p=gptw[i]; e['stufe_chatgpt']=int(p[3]); e['chatgpt_grund']=p[4]
        t=UW[i]; e['stufe_helfer3']=t[0]; e['helfer3_begruendung']=t[1]
        e['stufe_v2']=median3(l['stufe'],int(p[3]),t[0]); e['strittig']=True; e['leser']=3
    elif i in gelesen:
        e['stufe_chatgpt']=l['stufe']; e['chatgpt_grund']=None; e['stufe_helfer3']=None; e['helfer3_begruendung']=None
        e['stufe_v2']=l['stufe']; e['strittig']=False; e['leser']=2
    else:
        e['stufe_chatgpt']=None; e['chatgpt_grund']=None; e['stufe_helfer3']=None; e['helfer3_begruendung']=None
        e['stufe_v2']=l['stufe']; e['strittig']=False; e['leser']=1
    k=kd.get(i)
    e['komposita_regel']=None
    e['stufe_v2_mit_komposita']=e['stufe_v2']
    if k:
        e['komposita_regel']={'grundverb':k.get('grundverb'),'bedingungen':{'1_grundverb_S1S2_gelernt':k['bed1'],'2_praefix_bekannt':k['bed2'],'3_stammwechsel_erklaerbar':k['bed3'],'4_bedeutung_erschliessbar':k['bed4']},'entscheidung_regel':k['entscheidung'],'zweifelsfall':k['zweifel'],'notiz':k['notiz'],'mehrfach_im_buch':k['mehrfach_im_buch']}
        if e['stufe_v2']==3 and k['entscheidung']=='S3 -> S2': e['stufe_v2_mit_komposita']=2
    e['wechsel_v1_v2']=e['stufe_v2']!=e['stufe_v1']
    e['wechsel_v1_v2_mit_komposita']=e['stufe_v2_mit_komposita']!=e['stufe_v1']
    e['unsicher_helfer']=l['unsicher']
    woerter.append(e)
def cnt(es,key,bd=None):
    c=collections.Counter(x[key] for x in es if bd is None or x['band']==bd); return {'1':c[1],'2':c[2],'3':c[3]}
wzahlen={'gesamt':{'v1':cnt(woerter,'stufe_v1'),'v2':cnt(woerter,'stufe_v2'),'v2_mit_komposita':cnt(woerter,'stufe_v2_mit_komposita')},
 'je_band':{str(b):{'v1':cnt(woerter,'stufe_v1',b),'v2':cnt(woerter,'stufe_v2',b),'v2_mit_komposita':cnt(woerter,'stufe_v2_mit_komposita',b)} for b in (1,2,3)},
 'strittig':sum(e['strittig'] for e in woerter),'gelesen_von_chatgpt':len(gelesen),'abweichungen_chatgpt':84,
 'wechsel_v1_v2':sum(e['wechsel_v1_v2'] for e in woerter),'wechsel_mit_komposita':sum(e['wechsel_v1_v2_mit_komposita'] for e in woerter)}
# Wechselmatrix
mat=collections.Counter((e['stufe_v1'],e['stufe_v2']) for e in woerter); wzahlen['wechsel_matrix_v1_v2']={f'{a}->{b}':v for (a,b),v in sorted(mat.items()) if a!=b}
mat2=collections.Counter((e['stufe_v1'],e['stufe_v2_mit_komposita']) for e in woerter); wzahlen['wechsel_matrix_v1_v2_mit_komposita']={f'{a}->{b}':v for (a,b),v in sorted(mat2.items()) if a!=b}
# strittigste 40
def wscore(e):
    v=[e['stufe_helfer'],e['stufe_chatgpt'],e['stufe_helfer3']]
    spread=max(v)-min(v); dist=len(set(v)); l=lem[e['lemma_id']]
    stakes=len(l['auftreten'])+len(l.get('wendungen') or [])
    return (spread,dist,e['wechsel_v1_v2'],stakes,-e['band'])
st=sorted([e for e in woerter if e['strittig']],key=wscore,reverse=True)
top40=[e['lemma_id'] for e in st[:40]]
wout={'meta':{'stand':'12.12.2026','status':'VORSCHLAG Fassung 2, ungeprueft','regel_v2':'Mehrheit der drei Urteile (Helfer, ChatGPT, Helfer 3); bei drei verschiedenen Urteilen die mittlere Stufe; strittig=true wenn nicht alle drei gleich. Fuer von ChatGPT gelesene, nicht beanstandete Lemmata gilt ChatGPT = Helfer (leser=2, strittig=false); nicht gelesene bleiben bei der Helferstufe (leser=1).','komposita_regel':'Zusatzregel ChatGPT 1718 (nur S3 pruefen; auf S2 wenn alle vier Bedingungen erfuellt; nie auf S1); stufe_v2_mit_komposita = stufe_v2 plus Regel. stufe_v2 selbst enthaelt die Regel NICHT.','zahlen':wzahlen,'strittigste_40':top40,'quelle_urteile':'/home/claude/ergebnisse/gpt/1719.txt, 1720.txt; Skripte /home/claude/skripte/stufen_v2/'},
 'komposita_pruefung':komp,'lemmata':woerter}
json.dump(wout,open(P+'plan/wichtigkeit_woerter_v2.json','w'),ensure_ascii=False,indent=1)
# ---------------------------------------------------------------- GRAMMATIK
gptg={p[0]:p for n,p in Gr}
RANK={'nur erkennen':0,'sicher erkennen und übersetzen':1,'aktiv bilden':2}
def zn(z):
    z=z.replace('aktiv bilden können','aktiv bilden'); return z
INV={0:'nur erkennen',1:'sicher erkennen und übersetzen',2:'aktiv bilden'}
gram=[]
for s in gj['schritte']:
    i=s['g_id']; zh=zn(s['zielstufe_vorschlag'])
    e={'g_id':i,'band':s['band'],'lektion':s['lektion'],'titel':s['titel'],'art':s['art_des_schritts'],'lehrplan_klasse':s['lehrplan_klasse'],'stufe_v1':s['stufe'],'stufe_helfer':s['stufe'],'zielstufe_helfer':zh}
    if i in gptg:
        p=gptg[i]; e['stufe_chatgpt']=int(p[3]); e['zielstufe_chatgpt']=zn(p[4]); e['chatgpt_grund']=p[5]; e['chatgpt_zeile']=True; e['chatgpt_nachricht']=[n for n,q in Gr if q[0]==i][0]
        if int(p[3])!=s['stufe']:
            t=UG[i]; e['stufe_helfer3']=t[0]; e['helfer3_begruendung']=t[1]
            e['stufe_v2']=median3(s['stufe'],int(p[3]),t[0]); e['strittig']=True; e['leser']=3
        else:
            e['stufe_helfer3']=None; e['helfer3_begruendung']=None; e['stufe_v2']=s['stufe']; e['strittig']=False; e['leser']=2
        rz=max(RANK[zh],RANK[e['zielstufe_chatgpt']]); e['zielstufe_v2']=INV[rz]; e['zielstufe_strittig']=RANK[zh]!=RANK[e['zielstufe_chatgpt']]
    else:
        e.update(stufe_chatgpt=None,zielstufe_chatgpt=None,chatgpt_grund=None,chatgpt_zeile=False,chatgpt_nachricht=None,stufe_helfer3=None,helfer3_begruendung=None,stufe_v2=s['stufe'],strittig=False,leser=2,zielstufe_v2=zh,zielstufe_strittig=False)
    e['hinweis_lehrplan']=None
    if e['stufe_v2']==3 and s['lehrplan_klasse']: e['hinweis_lehrplan']='Stufe 3 trotz Lehrplanbezug (Klasse %s)'%s['lehrplan_klasse']
    e['wechsel_v1_v2']=e['stufe_v2']!=e['stufe_v1']
    e['textvorkommen']=s['textvorkommen']; e['tragfaehigkeit']=s['tragfaehigkeit']
    gram.append(e)
def gc(es,key,bd=None):
    c=collections.Counter(x[key] for x in es if bd is None or x['band']==bd); return {'1':c[1],'2':c[2],'3':c[3]}
gz={'gesamt':{'v1':gc(gram,'stufe_v1'),'v2':gc(gram,'stufe_v2')},'je_band':{str(b):{'v1':gc(gram,'stufe_v1',b),'v2':gc(gram,'stufe_v2',b)} for b in (1,2,3)},
 'strittig':sum(e['strittig'] for e in gram),'zielstufe_strittig':sum(e['zielstufe_strittig'] for e in gram),'chatgpt_zeilen':len(gptg),
 'abweichend_helfer_chatgpt':sum(1 for e in gram if e['strittig']),'gleich_in_zeilen':sum(1 for e in gram if e['chatgpt_zeile'] and not e['strittig']),
 'wechsel_v1_v2':sum(e['wechsel_v1_v2'] for e in gram),
 'zielstufe_v2':dict(collections.Counter(e['zielstufe_v2'] for e in gram)),'zielstufe_helfer':dict(collections.Counter(e['zielstufe_helfer'] for e in gram))}
gmat=collections.Counter((e['stufe_v1'],e['stufe_v2']) for e in gram); gz['wechsel_matrix']={f'{a}->{b}':v for (a,b),v in sorted(gmat.items()) if a!=b}
def gscore(e):
    v=[e['stufe_helfer'],e['stufe_chatgpt'],e['stufe_helfer3']]
    return (max(v)-min(v),len(set(v)),e['wechsel_v1_v2'],e['zielstufe_strittig'],e['textvorkommen'])
gst=sorted([e for e in gram if e['strittig']],key=gscore,reverse=True)
gz['strittigste_20']=[e['g_id'] for e in gst[:20]]
gout={'meta':{'stand':'12.12.2026','status':'VORSCHLAG Fassung 2, ungeprueft','regel_v2':'Mehrheit der drei Urteile (Helfer, ChatGPT, Helfer 3); bei drei verschiedenen Urteilen die mittlere Stufe. Dritte Lesung nur bei abweichender Stufe zwischen Helfer und ChatGPT (73 Zeilen); fuer die uebrigen 132 Schritte gilt Helfer = ChatGPT (24 Zeilen mit gleicher Stufe, 108 Schritte ohne Abweichungsmeldung). Zielstufe: bei Abweichung die anspruchsvollere (nur erkennen < sicher erkennen und uebersetzen < aktiv bilden). Fuer die 108 Schritte ohne ChatGPT-Zeile gilt die Zielstufe der Helferdatei.','zahlen':gz},'schritte':gram}
json.dump(gout,open(P+'plan/wichtigkeit_grammatik_v2.json','w'),ensure_ascii=False,indent=1)
# ---------------------------------------------------------------- ENGLISCH
def lines(t): return {x.split('|')[0]:x.split('|') for x in t.strip().split('\n')}
V1=lines(UE.V1_TEXT); V2=lines(UE.V2_TEXT)
c1={p[0]:p for n,p in E1}; c2={p[0]:p for n,p in E2}
def norm(text,wa):
    t=text.replace('’',"'").strip()
    keep=('I','Roman','Christian','Greek','Latin')
    def low(s):
        s=s.strip()
        w=s.split(' ')[0]
        if w.strip(',;()') in keep or not s: return s
        return s[0].lower()+s[1:]
    segs=[low(x) for x in t.split(';')]
    if wa.startswith('verb'):
        out=[]
        for s in segs:
            if s.startswith(('to ','it ','there ','one ','the ')): out.append(s)
            elif s.startswith('be ') or True: out.append('to '+s)
        segs=out
    return '; '.join(segs)
random.seed(1213)
beanst=set(c1)
rest=[a['lemma_id'] for a in ab if a.get('englisch_vorschlag') and a['lemma_id'] not in beanst]
sample=random.sample(rest,100); sset=set(sample)
eng=[]
for a in ab:
    i=a['lemma_id']; wa=a['wortart']; d=de(i); e={'lemma_id':i,'grundform':a['grundform'],'wortart':wa,'band':a['erste_einfuehrung']['band'],'deutsch':d}
    e['englisch_dcc']=a.get('englisch_vorschlag'); e['dcc_zuordnung_unsicher']=bool(a.get('englisch_status') and 'unsicher' in a['englisch_status'])
    e['englisch_chatgpt']=None; e['chatgpt_rolle']=None; e['chatgpt_problem']=None; e['urteil_helfer3']=None; e['begruendung_helfer3']=None; e['in_stichprobe']=i in sset
    if i in c1:
        p=c1[i]; e['chatgpt_rolle']='beanstandung'; e['englisch_chatgpt']=p[5]; e['chatgpt_problem']=p[4]
        v=V1[i]; e['urteil_helfer3']={'u':'übernehmen','a':'ändern','x':'unklar'}[v[1]]; e['begruendung_helfer3']=v[3]; e['englisch_helfer3']=v[2]
        e['englisch_v2']=v[2]
        if v[1]=='u': e['status']='zwei_leser_einig'; e['quelle']='chatgpt'
        elif v[1]=='a': e['status']='strittig'; e['quelle']='helfer3'
        else: e['status']='unklar'; e['quelle']='chatgpt'
    elif i in c2:
        p=c2[i]; e['chatgpt_rolle']='neuer_vorschlag'; e['englisch_chatgpt']=p[2]
        if i in V2:
            v=V2[i]; e['urteil_helfer3']={'u':'übernehmen','a':'ändern','x':'unklar'}[v[1]]; e['begruendung_helfer3']=v[3]; e['englisch_helfer3']=v[2]; e['englisch_v2']=v[2]
            if v[1]=='a': e['status']='strittig'; e['quelle']='helfer3'
            elif v[1]=='x': e['status']='unklar'; e['quelle']='chatgpt'
            else: e['status']='zwei_leser_einig'; e['quelle']='chatgpt'
        else:
            e['urteil_helfer3']='übernehmen'; e['begruendung_helfer3']='passt zu Buchbedeutung, Wortart und Form'; e['englisch_helfer3']=norm(p[2],wa); e['englisch_v2']=e['englisch_helfer3']; e['status']='zwei_leser_einig'; e['quelle']='chatgpt'
    elif a.get('englisch_vorschlag'):
        e['chatgpt_rolle']='nicht_beanstandet'
        txt=norm(a['englisch_vorschlag'],wa); sach=False; note=None
        if i in UE.K140: txt,sach,note=UE.K140[i]; txt=norm(txt,wa)
        if i in UE.STICH_FEHLER:
            f=UE.STICH_FEHLER[i]; txt=f[1]; sach=True; note=f[2]
        e['englisch_v2']=txt; e['englisch_helfer3']=txt
        if sach:
            e['urteil_helfer3']='ändern'; e['begruendung_helfer3']=note; e['status']='strittig'; e['quelle']='helfer3'
        else:
            e['urteil_helfer3']='übernehmen' if i in sset else 'nicht_geprueft'
            e['begruendung_helfer3']=('Stichprobe: passt' if i in sset else None)
            if note: e['begruendung_helfer3']=note
            e['status']='drei_leser_einig' if i in sset else 'zwei_leser_einig'; e['quelle']='dcc'
        e['form_bereinigt']=norm(a['englisch_vorschlag'],wa)!=txt or i in UE.K140
    else:
        e['englisch_v2']=None; e['status']='fehlt'; e['quelle']=None
    e['ausserhalb_stichprobe_geaendert']=bool(e['chatgpt_rolle']=='nicht_beanstandet' and e['status']=='strittig' and i not in sset)
    eng.append(e)
stat=collections.Counter(e['status'] for e in eng); quelle=collections.Counter(e['quelle'] for e in eng)
ez={'lemmata':len(eng),'status':dict(stat),'quelle':dict(quelle),'beanstandungen_chatgpt':len(c1),'neue_vorschlaege_chatgpt':len(c2),'nicht_beanstandet':len(rest),
 'beanstandungen_urteil_helfer3':dict(collections.Counter(e['urteil_helfer3'] for e in eng if e['chatgpt_rolle']=='beanstandung')),
 'neue_vorschlaege_urteil_helfer3':dict(collections.Counter(e['urteil_helfer3'] for e in eng if e['chatgpt_rolle']=='neuer_vorschlag')),
 'stichprobe':{'seed':1213,'groesse':100,'grundgesamtheit':len(rest),'fehler':sorted(UE.STICH_FEHLER),'fehlerquote':len(UE.STICH_FEHLER)/100,'unscharf_kein_fehler':sorted(UE.STICH_UNSCHARF),'quote_inkl_unscharf':(len(UE.STICH_FEHLER)+len(UE.STICH_UNSCHARF))/100},
 'ausserhalb_stichprobe_geaendert':[e['lemma_id'] for e in eng if e['ausserhalb_stichprobe_geaendert']],
 'dcc_unsicher_gesamt':sum(e['dcc_zuordnung_unsicher'] for e in eng),'dcc_unsicher_beanstandet':sum(1 for e in eng if e['dcc_zuordnung_unsicher'] and e['chatgpt_rolle']=='beanstandung')}
eout={'meta':{'stand':'12.12.2026','status':'VORSCHLAG Fassung 2, ungeprueft','form':'Kleinschreibung (ausser Eigennamen/-adjektive), Verben mit "to", Substantive ohne Artikel; Semikolon trennt Bedeutungen in der Reihenfolge der deutschen Buchbedeutungen, Komma trennt Synonyme derselben Bedeutung; bis zu drei Entsprechungen.','status_bedeutung':{'drei_leser_einig':'DCC-Vorschlag, von ChatGPT nicht beanstandet und von Helfer 3 in der Stichprobe geprueft und uebernommen','zwei_leser_einig':'zwei der drei Leser stimmen ueberein (DCC+ChatGPT bei nicht Beanstandeten ohne Stichprobe; ChatGPT+Helfer 3 bei Beanstandungen und neuen Vorschlaegen)','strittig':'Helfer 3 weicht von dem Text ab, auf den sich sonst zwei Leser stuetzen oder den ChatGPT vorschlug; englisch_v2 ist der Text von Helfer 3, die anderen Fassungen stehen daneben','unklar':'ohne Beispielsatz im Buch nicht sicher entscheidbar','fehlt':'kein Eintrag'},'zahlen':ez},'lemmata':eng}
json.dump(eout,open(P+'plan/englisch_v2.json','w'),ensure_ascii=False,indent=1)
json.dump({'w':wzahlen,'g':gz,'e':ez,'top40':top40},open('/tmp/zahlen.json','w'),ensure_ascii=False,indent=1)
print(json.dumps(wzahlen,ensure_ascii=False)[:1500]); print(json.dumps({k:v for k,v in gz.items() if k not in('strittigste_20',)},ensure_ascii=False)); print(json.dumps(ez,ensure_ascii=False))
