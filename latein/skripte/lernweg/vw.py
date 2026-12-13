import json
d=json.load(open('/home/claude/latein/plan/analyse_verwechslung.json'))
print(type(d).__name__, list(d.keys())[:10] if isinstance(d,dict) else len(d))
for k,v in d.items():
    print(k,type(v).__name__,(len(v) if hasattr(v,'__len__') else v))
