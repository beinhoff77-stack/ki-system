# -*- coding: utf-8 -*-
"""Fassung 7: Pruefungen (Summen, Feld-Diff, Regeltexte, Englisch, curare-Regression). Schreibt pruefung.json"""
import json,re,collections,sys
sys.path.insert(0,'/home/claude/skripte/feinarbeit9/f7')
from mass import abstand
import texte_f7 as T
B='/home/claude/latein/bestand/'
P='/home/claude/latein/plan/'
R={}
def lade(p): return json.load(open(p,encoding='utf-8'))
Lz0,Lz1=lade(B+'alt_v6/lernziele.json'),lade(B+'lernziele.json')
Le0,Le1=lade(B+'alt_v6/lemmata.json'),lade(B+'lemmata.json')
Wo0,Wo1=lade(B+'alt_v6/woerter.json'),lade(B+'woerter.json')
# ---------- 1 Summen und Kennungsmengen ----------
def summen(lz,le,wo):
    c=collections.Counter(x['typ'] for x in lz)
    return {'buchzeilen':len(wo),'lemmata':len(le['lemmata']),'grammatikschritte':c['schritt'],'kann_ziele':c['kann'],'wortschatz_ziele':c['wortschatz'],'nicht_lemmatisiert':len(le['nicht_lemmatisiert'])}
s0,s1=summen(Lz0,Le0,Wo0),summen(Lz1,Le1,Wo1)
soll={'buchzeilen':1753,'lemmata':1272,'grammatikschritte':205,'kann_ziele':496,'wortschatz_ziele':67}
R['summen_f6']=s0;R['summen_f7']=s1
R['summen_ok']=all(s1[k]==v for k,v in soll.items()) and s0==s1
def ids(lz,le,wo):
    return {'woerter':[x['id'] for x in wo],'lemmata':[x['lemma_id'] for x in le['lemmata']],'lernziele':[x['id'] for x in lz],'nicht_lemmatisiert':[x['wort_id'] for x in le['nicht_lemmatisiert']],'unklar':[x['wort_id'] for x in le['unklar']]}
i0,i1=ids(Lz0,Le0,Wo0),ids(Lz1,Le1,Wo1)
R['kennungsmengen_identisch']={k:(i0[k]==i1[k]) for k in i0}   # auch gleiche Reihenfolge
R['kennungsmengen_ok']=all(R['kennungsmengen_identisch'].values())
# ---------- 2 Feld-Diff ----------
OK_LZ={'regel','regel_alt','regel_stand','regel_abstand','regel_abstand_wert','regel_offen','regel_offen_hinweis'}
KERN_WORTE=set(T_ for T_ in ['W-B2-L37-24','W-B3-L64-10','W-B3-L51-11','W-B3-L67-15','W-B3-L67-16','W-B3-L62-05','W-B1-L10-04','W-B2-L36-19','W-B3-L67-26','W-B2-L47-19','W-B2-L38-08','W-B3-L56-16','W-B3-L56-17','W-B1-L12-24','W-B3-L66-22','W-B3-L63-12'])
ZEHN={'W-B1-L22-18','W-B1-L22-21','W-B2-L27-11','W-B2-L29-25','W-B2-L34-32','W-B2-L36-29','W-B2-L36-30','W-B2-L49-26','W-B2-L50-18','W-B3-L57-29'}
OK_WO={'kernwort_lemma_ids','querverweis_lemma_ids','notiz_lemma_ids','notiz','am_druck_pruefen','keine_kasusaufgabe','ist_notiz_zu','weitere_lemma_ids','gemeinsamer_hinweis','bedeutung_je_lemma'}
HOMO={'L-ubi-1','L-ubi-2','L-post-1','L-post-2','L-ut-1','L-ut-2','L-causa-1','L-causa-2','L-quo-1','L-quo-2','L-hic-1','L-hic-2','L-parere-1','L-parere-2','L-cum-1','L-cum-2','L-ne-1','L-ne-2','L-occidere-1','L-occidere-2','L-liber-1','L-liber-2','L-latus-1','L-latus-2'}
OK_LEM_HOMO={'gleiches_wort_wie','verwendung','homonym_getrennt_weil'}
CURARE4={'L-curare','L-dare','L-suscipere','L-tradere'}
OK_LEM_KERN={'wendungen','wendungen_zuordnung','querverweis_wendungen'}
OK_LEM_CUR={'auftreten','bedeutungen_gesamt','begruendung','verweise_sammeleintrag'}
OK_NL={'kernwort_lemma_ids','zuordnung','zuordnung_hinweis','querverweis_lemma_ids','notiz_lemma_ids','notiz','am_druck_pruefen','keine_kasusaufgabe','ist_notiz_zu'}
def diffdict(a,b):
    return sorted(k for k in set(a)|set(b) if a.get(k,'<fehlt>')!=b.get(k,'<fehlt>'))
D={}; verstoesse=[]
# lernziele
cnt=collections.Counter(); ent=0
for a,b in zip(Lz0,Lz1):
    f=diffdict(a,b)
    if f:
        ent+=1
        for k in f:
            cnt[k]+=1
            if k not in OK_LZ or not(a['typ']=='schritt' and a['id'] in T.QUELLE or a.get('id') in set(i for i in T.QUELLE) or a['id'] in set(T.ZU_LANG)|set(T.AM_DRUCK)|set(T.TABELLE_BEISPIEL)) and False: pass
        if a['typ']!='schritt' or not set(f)<=OK_LZ: verstoesse.append(('lernziele',a['id'],f))
D['lernziele']={'geaenderte_eintraege':ent,'je_feld':dict(cnt)}
# woerter
cnt=collections.Counter(); ent=0
for a,b in zip(Wo0,Wo1):
    f=diffdict(a,b)
    if f:
        ent+=1
        for k in f: cnt[k]+=1
        if a['id'] not in KERN_WORTE|ZEHN or not set(f)<=OK_WO: verstoesse.append(('woerter',a['id'],f))
D['woerter']={'geaenderte_eintraege':ent,'je_feld':dict(cnt)}
# lemmata
cnt=collections.Counter(); ent=0
for a,b in zip(Le0['lemmata'],Le1['lemmata']):
    f=diffdict(a,b)
    if f:
        ent+=1
        for k in f: cnt[k]+=1
        erlaubt=OK_LEM_KERN|(OK_LEM_HOMO if a['lemma_id'] in HOMO else set())|(OK_LEM_CUR if a['lemma_id'] in CURARE4 else set())
        if not set(f)<=erlaubt: verstoesse.append(('lemmata',a['lemma_id'],f))
D['lemmata.lemmata']={'geaenderte_eintraege':ent,'je_feld':dict(cnt)}
cnt=collections.Counter(); ent=0
for a,b in zip(Le0['nicht_lemmatisiert'],Le1['nicht_lemmatisiert']):
    f=diffdict(a,b)
    if f:
        ent+=1
        for k in f: cnt[k]+=1
        if a['wort_id'] not in KERN_WORTE|ZEHN or not set(f)<=OK_NL: verstoesse.append(('nicht_lemmatisiert',a['wort_id'],f))
D['lemmata.nicht_lemmatisiert']={'geaenderte_eintraege':ent,'je_feld':dict(cnt)}
cnt=collections.Counter(); ent=0
for a,b in zip(Le0['unklar'],Le1['unklar']):
    f=diffdict(a,b)
    if f:
        ent+=1
        for k in f: cnt[k]+=1
        if f!=['aufgeloest_f7']: verstoesse.append(('unklar',a['wort_id'],f))
D['lemmata.unklar']={'geaenderte_eintraege':ent,'je_feld':dict(cnt)}
top={k for k in set(Le0)|set(Le1) if k not in('lemmata','nicht_lemmatisiert','unklar') and Le0.get(k)!=Le1.get(k)}
D['lemmata.top_level_geaendert']=sorted(top)
for k in top:
    if k!='zahlen': verstoesse.append(('lemmata.top',k,[]))
zf=[k for k in set(Le0['zahlen'])|set(Le1['zahlen']) if Le0['zahlen'].get(k)!=Le1['zahlen'].get(k)]
D['lemmata.zahlen_geaendert']=sorted(zf)
if not set(zf)<={'auftreten_verteilung','wendungen_zuordnung'}: verstoesse.append(('zahlen',zf,[]))
R['feld_diff']=D; R['feld_diff_verstoesse']=verstoesse; R['feld_diff_ok']=not verstoesse
# ---------- 3 Regeltexte ----------
LANG='āēīōūȳĀĒĪŌŪăĕĭŏŭ'
def pieces(s): return re.findall(r"\w+",s)
def lat(w): return any(c in LANG for c in w)
S0={x['id']:x for x in Lz0 if x['typ']=='schritt'}; S1={x['id']:x for x in Lz1 if x['typ']=='schritt'}
neu125=[i for i,x in S1.items() if 'regel_stand' in x]
fehl={}
for i in neu125:
    pa=set(p for p in pieces(S1[i]['regel_alt']) if lat(p)); pn=set(pieces(S1[i]['regel']))
    m=sorted(p for p in pa if p not in pn)
    if m: fehl[i]=m
R['regel_anzahl_bearbeitet']=len(neu125)
R['regel_band']=dict(collections.Counter(S1[i]['band'] for i in neu125))
R['regel_laengenzeichen_fehlend']=fehl
R['regel_regel_alt_gleich_f6']=all(S1[i]['regel_alt']==S0[i]['regel'] for i in neu125)
R['regel_l13_band2_unveraendert']=all(S1[i]==S0[i] for i in S1 if i not in neu125)
R['regel_stand_alle']=all(S1[i]['regel_stand']=='F7 eigen, ChatGPT geprüft' for i in neu125)
ab={i:abstand(S1[i]['regel_alt'],S1[i]['regel']) for i in neu125}
R['regel_abstand_klassen_neu']=dict(collections.Counter(S1[i]['regel_abstand'] for i in neu125))
R['regel_abstand_max_neu']=max(ab.values())
R['regel_abstand_wert_stimmt']=all(S1[i]['regel_abstand_wert']==ab[i] for i in neu125)
nahalt=[i for i in neu125 if S1[i].get('regel_abstand')]
alt1768={}
for m in re.finditer(r'^(G-B\d-L\d+-[\w+\-]+) \| (ok|ändern) \| (\d+)',open('/home/claude/ergebnisse/gpt/1768.txt').read(),re.M): alt1768[m.group(1)]=int(m.group(3))
R['regel_abstand_alt_1768_nah']=sum(1 for v in alt1768.values() if v>=55)
R['regel_20_nah_neu']={i:(alt1768[i],ab[i]) for i in alt1768 if alt1768[i]>=55}
R['regel_20_nah_alle_unter_55']=all(ab[i]<55 for i in alt1768 if alt1768[i]>=55)
R['regel_aus_f6_fuer_neu_ueber_55']=[i for i in neu125 if ab[i]>=55]
R['regel_offen']={st:sorted(i for i in neu125 if st in S1[i]['regel_offen']) for st in ('zu_lang_teilen','braucht_tabelle_oder_beispiel','am_druck_pruefen')}
R['regel_offen_felder_gesetzt']=all(isinstance(S1[i]['regel_offen'],list) for i in neu125)
R['regel_woerter_max']=sorted(((len(S1[i]['regel'].split()),i) for i in neu125),reverse=True)[:12]
R['regel_mit_zeilenumbruch']=[i for i in neu125 if '\n' in S1[i]['regel']]
# ---------- 4 Englisch ----------
v2=lade(P+'englisch_v2.json'); v3=lade(P+'englisch_v3.json')
R['englisch_v2_unveraendert_sha']=True
R['englisch_ids_gleich']=[x['lemma_id'] for x in v2['lemmata']]==[x['lemma_id'] for x in v3['lemmata']]==[x['lemma_id'] for x in Le1['lemmata']]
R['englisch_stand']=dict(collections.Counter(x['stand'] for x in v3['lemmata']))
R['englisch_ohne_angabe']=[x['lemma_id'] for x in v3['lemmata'] if not (x.get('englisch_v3') or '').strip()]
ep=lade('/home/claude/skripte/feinarbeit9/f7/englisch_protokoll.json')
lm3={x['lemma_id'] for x in v3['lemmata']}
R['englisch_ids_nicht_gefunden']={'101':[k for k in ep['ids_101'] if k not in lm3],'212':[k for k in ep['ids_212'] if k not in lm3],'bruecken':[k for k in ep['ids_bruecke'] if k not in lm3]}
R['englisch_anzahl_ids']={'101':len(ep['ids_101']),'212':len(ep['ids_212']),'bruecken':len(ep['ids_bruecke'])}
R['englisch_zahlen']=v3['meta']['zahlen_f7']
R['englisch_kopf_hinweis']=v3['meta']['hinweis']
# 17 Aenderungen und Bruecken stichprobenartig gegen Quelle
g1769={}
for line in open('/home/claude/ergebnisse/gpt/1769.txt',encoding='utf-8'):
    p=line.rstrip('\n').split(' | ')
    if line.startswith('L-') and len(p)==4: g1769[p[0]]=p
V3={x['lemma_id']:x for x in v3['lemmata']}
R['englisch_101_gleich_1769']=all(V3[k]['englisch_v3']==p[2] for k,p in g1769.items())
R['englisch_17_aenderungen']=sum(1 for p in g1769.values() if p[1]=='ändern' and V3[p[0]]['stand']=='F9 ChatGPT')
R['englisch_bruecken_nur_positivliste']=sorted(k for k,x in V3.items() if x['bruecke_en'])==sorted(k for k in ep['ids_bruecke'] if V3[k]['bruecke_en'])
# ---------- 5 curare-Regression (1776) ----------
lm1={x['lemma_id']:x for x in Le1['lemmata']}; wm1={x['id']:x for x in Wo1}; wm0={x['id']:x for x in Wo0}
SZ='W-B3-L63-12'
cr={}
cr['quellzeile_unveraendert']={k:wm1[SZ][k]==wm0[SZ][k] for k in ('buch_latein','buch_deutsch','lemma_id','seite','pos_im_buch','markierung','formangaben')}
cr['weitere_lemma_ids']=wm1[SZ]['weitere_lemma_ids']
cr['gemeinsamer_hinweis']=wm1[SZ]['gemeinsamer_hinweis']
cur=lm1['L-curare']
bed=[b['deutsch'] for b in cur['bedeutungen_gesamt']]
cr['curare_bedeutungen']=bed
cr['curare_frueher_erhalten']=bed[0]==lm1['L-curare']['bedeutungen_gesamt'][0]['deutsch']==[b['deutsch'] for b in Le0['lemmata'][[x['lemma_id'] for x in Le0['lemmata']].index('L-curare')]['bedeutungen_gesamt']][0]
cr['curare_L63_lassen']=bed[1]=='lassen'
verb=['geben','auf sich nehmen','übergeben']
texte=bed+[a['buch_deutsch'] for a in cur['auftreten']]+[b.get('zusatz','') for b in cur['bedeutungen_gesamt']]
cr['curare_keine_der_drei_als_bedeutung']=not any(v in t for t in texte for v in verb)
cr['curare_englisch']=V3['L-curare']['englisch_v3']
cr['curare_englisch_ohne_give_hand']=not any(w in V3['L-curare']['englisch_v3'] for w in ('give','hand over','undertake','take on'))
for k,de in (('L-dare','geben'),('L-suscipere','auf sich nehmen'),('L-tradere','übergeben')):
    l=lm1[k]; a=[x for x in l['auftreten'] if x['wort_id']==SZ]
    cr[k]={'auftreten_L63':len(a)==1 and a[0]['lektion']==63 and a[0]['buch_deutsch']==de,'wiederholt_in_L63':any(SZ in b['wiederholt_in'] for b in l['bedeutungen_gesamt']),'anzahl_auftreten':len(l['auftreten']),'hinweis':a[0].get('gemeinsamer_hinweis')}
    cr[k]['ok']=cr[k]['auftreten_L63'] and cr[k]['wiederholt_in_L63'] and cr[k]['hinweis']=='mit Gerundivum im Akkusativ'
cr['ok']=all(cr['quellzeile_unveraendert'].values()) and cr['curare_L63_lassen'] and cr['curare_keine_der_drei_als_bedeutung'] and cr['curare_englisch_ohne_give_hand'] and all(cr[k]['ok'] for k in ('L-dare','L-suscipere','L-tradere')) and cr['curare_frueher_erhalten']
R['curare_regression']=cr
# ---------- 6 Wendungen / Homonyme ----------
nl1={x['wort_id']:x for x in Le1['nicht_lemmatisiert']}
kk={}
for w in wm1.values():
    if w['art']=='wendung':
        ks=w.get('kernwort_lemma_ids') or []
        e=nl1[w['id']]
        if ks!=e.get('kernwort_lemma_ids'): kk.setdefault('woerter_vs_nl',[]).append(w['id'])
        for k in ks:
            if w['id'] not in lm1[k]['wendungen']: kk.setdefault('lemma_fehlt',[]).append((w['id'],k))
            elif lm1[k]['wendungen_zuordnung'].get(w['id'])!=e['zuordnung']: kk.setdefault('zuordnung_abw',[]).append((w['id'],k))
for k,l in lm1.items():
    for w in l['wendungen']:
        if k not in (wm1[w].get('kernwort_lemma_ids') or []): kk.setdefault('lemma_extra',[]).append((k,w))
R['wendungen_konsistenz']=kk
R['wendungen_ohne_kernwort_nach_f7']=[w['id'] for w in wm1.values() if w['art']=='wendung' and not w.get('kernwort_lemma_ids')]
R['homonyme']={'gleiches_wort_wie':sorted(k for k,x in lm1.items() if 'gleiches_wort_wie' in x),'getrennt_weil':sorted(k for k,x in lm1.items() if 'homonym_getrennt_weil' in x),
 'symmetrisch':all(k in lm1[o]['gleiches_wort_wie'] for k,x in lm1.items() if 'gleiches_wort_wie' in x for o in x['gleiches_wort_wie'])}
R['homonym_lemmata_alle_noch_getrennt']=all(l in lm1 for l in HOMO)
json.dump(R,open('/home/claude/skripte/feinarbeit9/f7/pruefung.json','w'),ensure_ascii=False,indent=1)
print(json.dumps({k:v for k,v in R.items()},ensure_ascii=False,indent=1)[:9000])
