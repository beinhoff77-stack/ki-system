import json,random
d=json.load(open('/home/claude/latein/plan/englisch_v2.json'))['lemmata']
ns=sorted([x for x in d if x['status'] not in('strittig','unklar')],key=lambda x:x['lemma_id'])
random.seed(1212)
s=random.sample(ns,60)
json.dump([{k:x[k] for k in('lemma_id','grundform','wortart','deutsch','englisch_v2','status','quelle')} for x in s],open('/home/claude/ergebnisse/feinarbeit9/_stichprobe_roh.json','w'),ensure_ascii=False,indent=1)
print(len(ns))
for x in s: print(x['lemma_id'],'|',x['grundform'],x['wortart'][:4],'|',x['deutsch'].replace('\n','/'),'|',x['englisch_v2'],'|',x['status'][:4])
