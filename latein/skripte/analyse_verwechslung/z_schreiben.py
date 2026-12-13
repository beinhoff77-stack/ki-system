import sys, json, collections; sys.path.insert(0,'/home/claude/skripte/analyse_verwechslung')
from lib import *
A=json.load(open('ausgabe_A.json')); B=json.load(open('ausgabe_B.json')); B2=json.load(open('ausgabe_B2.json'))
C=json.load(open('ausgabe_C.json')); D=json.load(open('ausgabe_D.json'))
# B: IDs, Rang
B.sort(key=lambda e:(-e['produkt'],e['endung']))
for i,e in enumerate(B,1): e['id']='ME-%03d'%i; e['rang']=i
for e in B2:
    ls={l['lesart'] for l in e['lesarten']}
    e['regelhaft']= ls<= {'Akk. Sg.','Nom. Sg.'} and all(l['genera']=='n' for l in e['lesarten']) or ls<={'Abl. Pl.','Dat. Pl.'} or all(('Zahlwort' in l['lesart']) for l in e['lesarten']) and all(l['genera'].replace('f','').replace('m','')=='n' or l['lesart'].startswith(('Abl','Dat')) for l in e['lesarten'])
for i,e in enumerate(B2,1): e['id']='MP-%03d'%i
# C: Top nach Lemma-Paar/-Menge dedupliziert
seen=set(); topC=[]
for g in C:
    key=tuple(x['lemma_id'] for x in g['lesarten'])
    if key in seen: continue
    seen.add(key); topC.append(g)
# E: pro Lektion
E={l:{'lektion':l,'neue_verwechselbare_woerter_paare':0,'davon_hoch':0,'neue_woerter_gruppen_familien':0,'neue_lesarten_mehrdeutiger_endungen':0,'neue_formgleiche_wortformen_gruppen':0,'neue_kasus_regeln':0} for l in range(1,69)}
for p in A['paare']:
    E[p['ab_lektion']]['neue_verwechselbare_woerter_paare']+=1
    if p['prioritaet']=='hoch': E[p['ab_lektion']]['davon_hoch']+=1
for g in A['gruppen']+A['familien']:
    if g['ab_lektion_zweites_wort']: E[g['ab_lektion_zweites_wort']]['neue_woerter_gruppen_familien']+=1
for e in B:
    for z in e['zeitstrahl']:
        kum=z['lesarten_kumuliert']; n=len(z['neue_lesarten'])
        E[z['lektion']]['neue_lesarten_mehrdeutiger_endungen']+=kum-max(1,kum-n)
for g in topC: E[g['ab_lektion']]['neue_formgleiche_wortformen_gruppen']+=1
for r in D: E[r['ab_lektion_regel']]['neue_kasus_regeln']+=1
for l,v in E.items():
    v['summe']=v['neue_verwechselbare_woerter_paare']+v['neue_lesarten_mehrdeutiger_endungen']+v['neue_formgleiche_wortformen_gruppen']+v['neue_kasus_regeln']
Erows=[E[l] for l in range(1,69)]
rank=sorted(Erows,key=lambda v:-v['summe'])
out={'meta':{'erstellt':'2026-12-12','stand':'Fassung 1, ungeprueft; Stufen aus wichtigkeit_woerter_v2.json (VORSCHLAG Fassung 2, ungeprueft)',
 'hinweis':'Fakten = per Skript aus lemmata/woerter/Formentabellen; Felder tipp, hinweis, gefahr, unterscheidung, prioritaet, deutsch_legt_anderen_kasus_nahe sind Einschaetzung (handgeschrieben bzw. Skript-Heuristik).'},
 'A_woerter':{'paare':A['paare'],'gestrichen':A['gestrichen'],'gruppen_bedeutung':A['gruppen'],'familien_komposita':A['familien']},
 'B_endungen':{'endungen':B,'pronomen_ganzformen':B2},
 'C_formgleiche_wortformen':{'alle_gruppen':C,'top_nach_lemmamenge':[g['id'] for g in topC]},
 'D_kasus_fallen':D,
 'E_pro_lektion':Erows}
json.dump(out,open('/home/claude/latein/plan/analyse_verwechslung.json','w'),ensure_ascii=False,indent=1)
json.dump({'E':Erows,'rank':[v['lektion'] for v in rank[:8]],'topC':[g['id'] for g in topC]},open('ausgabe_E.json','w'),ensure_ascii=False)
print([ (v['lektion'],v['summe']) for v in rank[:10]])
print(sum(v['neue_verwechselbare_woerter_paare'] for v in Erows),sum(v['neue_lesarten_mehrdeutiger_endungen'] for v in Erows),len(topC),len(D))
