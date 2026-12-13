import json
d=json.load(open('/home/claude/paket/Adeamus 1 Formen Musterwoerter.json'))
print(d.keys())
w=d['woerter']
print(len(w))
for k,v in w.items():
    print(k, v.get('modell'), len(v['formen']), [x for x in v if x not in('modell','formen')])
k0=list(w)[0]; print(json.dumps(w[k0],ensure_ascii=False)[:600])
print({kk:(vv if not isinstance(vv,(dict,list)) else type(vv).__name__) for kk,vv in d.items()})
