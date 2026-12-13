import json,collections
B='/home/claude/latein/bestand/'
d=json.load(open(B+'lernziele.json'))
S=[e for e in d if e['typ']=='schritt']
print(len(S),collections.Counter(e.get('art_des_schritts') for e in S))
K=[e for e in d if e['typ']=='kann']
print(len(K),collections.Counter(e.get('art') for e in K))
print(len(set(int(e['lektion']) for e in S)),collections.Counter(str(e['band']) for e in S))
# Ziele je Schritt nach Art
import math
byS=collections.defaultdict(list)
for k in K: byS['G-'+k['id'].rsplit('-',1)[0][2:]].append(k)
rounds=0;cnt=collections.Counter()
for s in S:
    n=len(byS[s['id']]); r=max(1,math.ceil(n/2)); rounds+=r; cnt[s.get('art_des_schritts')]+=r
print('Runden',rounds,cnt)
# L1-2 only
r12=collections.Counter()
for s in S:
    if str(s['band'])=='1' and int(s['lektion'])<=2:
        n=len(byS[s['id']]); r12[s.get('art_des_schritts')]+=max(1,math.ceil(n/2))
print(r12)
# wort-Ziele
print([ (e['id'],len(e.get('lernwoerter',[])) ) for e in d if e['typ']=='wortschatz'][:3])
w=json.load(open(B+'lemmata.json'));print(type(w),len(w))
