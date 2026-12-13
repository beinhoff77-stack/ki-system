import json,sys
def walk(o,p=''):
    if isinstance(o,dict):
        for k,v in o.items(): yield from walk(v,p+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from walk(v,p+f'[{i}]')
    else: yield p,o
a,b=sys.argv[1:3]
A=dict(walk(json.load(open(a)))); B=dict(walk(json.load(open(b))))
for k in sorted(set(A)|set(B)):
    if A.get(k)!=B.get(k): print(k,'|',repr(A.get(k))[:200],'->',repr(B.get(k))[:200])
