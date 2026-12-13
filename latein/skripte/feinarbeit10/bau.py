# -*- coding: utf-8 -*-
import sys,json,re,collections
sys.path.insert(0,'/home/claude/skripte/feinarbeit10')
from teil2_lib import *
import teil2_spec as T
OUT='/home/claude/ergebnisse/feinarbeit10/'
# Teil 1
H={}
for m in (t1,t2,t3): H.update(getattr(m,'H',{}))
EXTRA={
 'G-B2-L45-G1S':"Buchaussage 'in der Regel in Nebensätzen' übernommen; der Konjunktiv Präsens steht auch in Hauptsätzen (Aufforderung, Wunsch), das behandelt das Buch hier nicht.",
 'G-B2-L45-G2Sa':"Wie L45-G1S: 'in der Regel in Nebensätzen' nach Buch.",
 'G-B2-L48-WH2F':"Fachlicher Zweifel: Alttext schreibt Imperfekt Konjunktiv als '-rē', in L36 G1 F als '-re-' (Moduszeichen); Längenzeichen am Druck prüfen. 'kons. Konjugation (ī)': Bezeichnung wie im Druck (vgl. Zweifel zu ī/kurzem i in Band 1).",
 'G-B2-L47-G2S':"Alttext 'immer im Konjunktiv' zu 'im Konjunktiv' abgeschwächt (Zweitprüfer-Kritik an 'immer').",
 'G-B2-L50-WH2S':"Alttext 'immer in KNG-Kongruenz' zu 'stimmen überein' umformuliert.",
 'G-B2-L28-G1F':"Alttext 'immer in KNG-Kongruenz' zu 'richtet sich nach' umformuliert.",
 'G-B2-L26-G2F':"Der Merkteil zur konsonantischen Deklination (Endungen nach Geschlecht) steht im Buch an dieser Stelle; er gehört sachlich zur konsonantischen Deklination, bleibt hier der Vollständigkeit halber.",
 'G-B2-L36-G1S':"Deutsche Beispiele (riefe, sähe, kämen, sprächen) und Hinweis auf starke Verben aus dem Alttext übernommen (T9-Verweis gestrichen).",
 'G-B2-L38-G1S':H.get('G-B2-L38-G1S','')+" Alttext schreibt 'orāvērunt' (ohne Längenzeichen auf dem ersten o, Tippfehler); im neuen Text 'ōrāvērunt' wie im Buchbeispiel, daher meldet die Formenprüfung dort genau diese eine Abweichung (bewusst).",
}
for k,v in EXTRA.items():
    H[k]=(H[k]+' '+v).strip() if k in H and k!='G-B2-L38-G1S' else v
NN={}
for m in (t1,t2,t3): NN.update(m.N)
ids=[i for i,x in G.items() if x['band']==2 or i.startswith('G-B1-L13')]
res=pruef.check(NN)
out=[];fehlzahl=0;ab=[]
for i in ids:
    a,f,w=res[i]
    ab.append(a)
    out.append({'id':i,'regel_alt':G[i]['regel'],'regel_neu':NN[i],'abstand_wert':a,'hinweis':H.get(i,'')})
json.dump(out,open(OUT+'regeltexte_b2_neu.json','w'),ensure_ascii=False,indent=1)
# Teil 2
def segs(t,anchors):
    out=[];pos=0
    for a in anchors:
        k=t.find(a,pos); assert k>=0,(a,)
        e=k+len(a); out.append(t[pos:e].strip()); pos=e
    out.append(t[pos:].strip()); return out
def allt(i): return NN.get(i,G[i]['regel'])
sel=[i for i,x in G.items() if len(allt(i).split())>150 or 'zu_lang_teilen' in (x.get('regel_offen') or [])]
tei=[];probs=[]
for i in sel:
    t=allt(i)
    if i not in T.S: probs.append((i,'KEINE SPEZIFIKATION')); continue
    an,cards=T.S[i]; sg=segs(t,an)
    used=sorted(j for c in cards for j in c[1])
    if used!=list(range(len(sg))): probs.append((i,'Segmente nicht genau einmal verwendet',used))
    ks=[]
    for n,(ti,idx) in enumerate(cards,1):
        tx=' '.join(sg[j] for j in idx); w=len(tx.split())
        if w>=90: probs.append((i,'Teilkarte >=90 Woerter',n,w))
        ks.append({'nr':n,'id':'%s#%d'%(i,n),'titel':ti,'text':tx,'woerter':w})
    a=collections.Counter(latforms(t)); b=collections.Counter(latforms(' '.join(k['text'] for k in ks)))
    if a!=b: probs.append((i,'Latein-Formen abweichend',dict(a-b),dict(b-a)))
    tei.append({'id':i,'woerter_gesamt':len(t.split()),'teilkarten':ks})
json.dump(tei,open(OUT+'regelkarten_teilung.json','w'),ensure_ascii=False,indent=1)
print('Teil1',len(out),'max abstand',max(ab),'>=55:',[o['id'] for o in out if o['abstand_wert']>=55])
fe={i:res[i][1] for i in ids if res[i][1]}
print('fehlende Formen',fe)
print('Teil2',len(tei),'Probleme',probs)
print('Karten',sum(len(x['teilkarten']) for x in tei),'max W',max(k['woerter'] for x in tei for k in x['teilkarten']))
