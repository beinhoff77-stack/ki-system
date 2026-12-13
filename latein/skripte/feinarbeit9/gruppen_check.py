import json,re
d=json.load(open('/home/claude/latein/plan/englisch_v2.json'))['lemmata']
def n(s):
    s=re.sub(r'\(.*?\)','',s or ''); return len([p for p in s.replace('\n',';').split(';') if p.strip()])
out=[]
for x in d:
    a,b=n(x['deutsch']),n(x['englisch_v2'])
    if b<a: out.append((x['lemma_id'],x['status'],x['deutsch'].replace('\n','/'),x['englisch_v2']))
json.dump(out,open('/home/claude/ergebnisse/feinarbeit9/_gruppen_weniger.json','w'),ensure_ascii=False)
print(len(out),sum(1 for o in out if o[1] in('strittig','unklar')))
for o in out[:60]: print(o)
