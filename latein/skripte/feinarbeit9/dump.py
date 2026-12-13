import json
d=json.load(open('/home/claude/latein/bestand/lernziele.json'))
t=[x for x in d if x['id'].startswith('G-') and x['band'] in(1,3) and 'regel_alt' not in x]
json.dump([{'id':x['id'],'titel':x['titel'],'regel':x['regel']} for x in t],open('/tmp/todo.json','w'),ensure_ascii=False)
for i,x in enumerate(t): print(i,x['id'],'|',x['titel'],'\n',x['regel'],'\n')
