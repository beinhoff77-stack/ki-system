import json
d=json.load(open('/home/claude/latein/plan/analyse_verwechslung.json'))
e=d['E_pro_lektion']; print(e[0])
for x in e:
    if x.get('lektion') in (1,2,3): print(x)
print(d['A_woerter'].keys()); 
a=d['A_woerter']
for k,v in a.items():
    print(k,type(v).__name__,str(v)[:300])
