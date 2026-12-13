# -*- coding: utf-8 -*-
"""Fassung 7, Teil A: Regeltexte. Liest alt_v6/lernziele.json, schreibt bestand/lernziele.json.
Aufruf: python3 -I bau_regel.py [--probe]  (--probe: nur messen, nichts schreiben)"""
import json,re,sys,copy
sys.path.insert(0,'/home/claude/skripte/feinarbeit9/f7')
from mass import abstand
import texte_f7 as T
B='/home/claude/latein/bestand/'
probe='--probe' in sys.argv
lz=json.load(open(B+'alt_v6/lernziele.json'))
vor={x['id']:x for x in json.load(open(B+'feinarbeit9_vorschlaege/regeltexte_neu.json'))}
S={x['id']:x for x in lz if x['typ']=='schritt'}
ALT_ABST={}
for m in re.finditer(r'^(G-B\d-L\d+-[\w+\-]+) \| (ok|ändern) \| (\d+)',open('/home/claude/ergebnisse/gpt/1768.txt').read(),re.M):
    ALT_ABST[m.group(1)]=(m.group(2),int(m.group(3)))
def klasse(w): return 'nah' if w>=55 else ('mittel' if w>=40 else 'eigenstaendig')
LANG='āēīōūȳĀĒĪŌŪăĕĭŏŭ'
def pieces(s): return re.findall(r"\w+",s)
def lat(w): return any(c in LANG for c in w)
res={}
fehler=[]
for i,v in vor.items():
    st=S[i]
    assert v['regel_alt']==st['regel'], i
    neu=v['regel_neu']
    if i in T.VOLL: neu=T.VOLL[i]
    elif i in T.ERSETZ:
        for a,b in T.ERSETZ[i]:
            if neu.count(a)!=1: fehler.append((i,a[:50],neu.count(a))); continue
            neu=neu.replace(a,b)
    res[i]=neu
if fehler:
    print('ERSETZ-FEHLER',fehler); sys.exit(1)
if probe:
    for i,neu in res.items():
        a=abstand(vor[i]['regel_alt'],neu)
        if i in T.VOLL or ALT_ABST[i][1]>=55:
            miss=sorted(p for p in set(pieces(vor[i]['regel_alt'])) if lat(p) and p not in set(pieces(neu)))
            print(i,ALT_ABST[i][1],'->',a,klasse(a),'FEHLT' if miss else '',miss)
    sys.exit(0)
# ---- schreiben ----
neu_lz=copy.deepcopy(lz)
SN={x['id']:x for x in neu_lz if x['typ']=='schritt'}
protokoll={}
for i,neu in res.items():
    x=SN[i]
    alt=x['regel']
    if 'regel_alt' not in x: x['regel_alt']=alt
    x['regel']=neu
    x['regel_stand']='F7 eigen, ChatGPT geprüft'
    w=abstand(vor[i]['regel_alt'],neu)
    x['regel_abstand']=klasse(w)
    x['regel_abstand_wert']=w
    offen=[];hin={}
    if i in T.ZU_LANG: offen.append('zu_lang_teilen'); hin['zu_lang_teilen']=T.ZU_LANG_HINWEIS[i]
    if i in T.TABELLE_BEISPIEL: offen.append('braucht_tabelle_oder_beispiel'); hin['braucht_tabelle_oder_beispiel']=T.TABELLE_BEISPIEL[i]
    if i in T.AM_DRUCK: offen.append('am_druck_pruefen'); hin['am_druck_pruefen']=T.AM_DRUCK[i]
    x['regel_offen']=offen
    if hin: x['regel_offen_hinweis']=hin
    protokoll[i]={'alt_f6':ALT_ABST[i],'neu':w,'klasse':klasse(w),'eingriff':('voll' if i in T.VOLL else ('ersetz' if i in T.ERSETZ else 'keiner')),'quelle':T.QUELLE.get(i,''),'offen':offen,'woerter_neu':len(neu.split()),'woerter_alt':len(vor[i]['regel_alt'].split())}
json.dump(neu_lz,open(B+'lernziele.json','w'),ensure_ascii=False,indent=1)
json.dump(protokoll,open('/home/claude/skripte/feinarbeit9/f7/regel_protokoll.json','w'),ensure_ascii=False,indent=1)
print('geschrieben',len(protokoll))
