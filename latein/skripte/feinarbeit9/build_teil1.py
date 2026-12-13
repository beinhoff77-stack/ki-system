import json,sys
sys.path.insert(0,'/home/claude/skripte/feinarbeit9')
from teil1_daten import D,GEPRUEFT,NICHT
E=json.load(open('/home/claude/latein/plan/englisch_v2.json'))['lemmata']
S=[x for x in E if x['status'] in('strittig','unklar')]
miss=[x['lemma_id'] for x in S if x['lemma_id'] not in D]; extra=[k for k in D if k not in {x['lemma_id'] for x in S}]
print('fehlt',miss,'zuviel',extra)
out=[]
for x in S:
    e,b,s,g=D[x['lemma_id']]
    out.append({'lemma_id':x['lemma_id'],'latein':x['grundform'],'deutsch_buch':x['deutsch'].replace('\n','; '),
     'kandidaten_alt':{'dcc':x['englisch_dcc'],'chatgpt':x['englisch_chatgpt'],'helfer3_v2':x['englisch_helfer3']},
     'status_vorher':x['status'],'entscheidung_en':e,'bruecke_en':b or None,
     'quelle':GEPRUEFT.get(x['lemma_id'],None) or ('Eigene Kenntnis (Lewis & Short / Wiktionary-Gebrauch), online nicht nachgeprüft'),
     'online_geprueft':x['lemma_id'] in GEPRUEFT,'sicherheit':s,'begruendung':g,
     'unveraendert_gegenueber_v2':e==x['englisch_v2']})
json.dump({'meta':{'stand':'12.12.2026','status':'VORSCHLAG','hinweis_quellen':NICHT,'anzahl':len(out),
  'online_geprueft':sum(o['online_geprueft'] for o in out),
  'sicherheit':{k:sum(o['sicherheit']==k for o in out) for k in('hoch','mittel','niedrig')},
  'geaendert_gegenueber_englisch_v2':sum(not o['unveraendert_gegenueber_v2'] for o in out)},
  'eintraege':out},open('/home/claude/ergebnisse/feinarbeit9/englisch_entscheidungen.json','w'),ensure_ascii=False,indent=1)
m=json.load(open('/home/claude/ergebnisse/feinarbeit9/englisch_entscheidungen.json'))['meta']; print(m)
