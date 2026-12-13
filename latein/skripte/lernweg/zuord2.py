import json,collections,re
B='/home/claude/latein/bestand/'
z=json.load(open(B+'uebung_ziel_zuordnung.json'))
print(z['hinweis'])
zz=z['zuordnungen']
print(collections.Counter(tuple(sorted(x.keys())) for x in zz).most_common(3))
sel=[x for x in zz if re.match(r'U-B1-L0[123]-',x['uebung_id'])]
print(len(sel),collections.Counter(x['faehigkeit'] for x in sel))
# ziele ohne Uebung mit nicht-K faehigkeit
u={x['id']:x for x in json.load(open(B+'uebungen.json'))}
print(collections.Counter(u[x['uebung_id']]['loesungsart'] for x in sel if x['uebung_id'] in u).most_common(15))
zi=collections.defaultdict(list)
for x in sel:
    for t in x['ziele_zugeordnet']: zi[t].append(x['faehigkeit'])
for t in sorted(zi): print(t,collections.Counter(zi[t]))
