import json,collections
P='/home/claude/latein/plan/'
B='/home/claude/latein/bestand/'
w=json.load(open(P+'wichtigkeit_woerter_v2.json'))
lem=w['lemmata']
print(list(lem[0].keys()))
c=collections.Counter()
for x in lem:
    if x['band']==1 and x['lektion']<=3: c[(x['lektion'],x['stufe_v2'])]+=1
print(sorted(c.items()))
print(collections.Counter(x['stufe_v2'] for x in lem), len(lem))
# Lernwoerter gesamt
ww=json.load(open(B+'woerter.json'))
print(collections.Counter((x['art']) for x in ww))
print(len(set(x['lemma_id'] for x in ww if x['lemma_id'])))
# Schritte gesamt
d=json.load(open(B+'lernziele.json'))
print(collections.Counter((e['typ'],e.get('art_des_schritts') or e.get('art')) for e in d))
print(len([1 for e in d if e['typ']=='schritt']), max(int(e['lektion']) for e in d), collections.Counter(str(e['band']) for e in d if e['typ']=='schritt'))
