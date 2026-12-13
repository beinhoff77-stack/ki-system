import json,sys,glob,re
B='/home/claude/latein'
pats=sys.argv[1:]
files=[f for f in glob.glob(B+'/band*/*/*.json')+glob.glob(B+'/bestand/woerter.json')+glob.glob(B+'/fuer_gpt/*') if '.vor_' not in f and 'bestand/alt' not in f]
def walk(o,path=''):
    if isinstance(o,dict):
        for k,v in o.items(): yield from walk(v,path+'.'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from walk(v,path+f'[{i}]')
    elif isinstance(o,str): yield path,o
for f in sorted(files):
    try:
        if f.endswith('.json'):
            d=json.load(open(f,encoding='utf-8')); items=list(walk(d))
        else:
            items=[(f'L{i}',l) for i,l in enumerate(open(f,encoding='utf-8').read().split('\n'))]
    except Exception as e: continue
    for p,s in items:
        for pt in pats:
            if re.search(pt,s):
                print(f.replace(B+'/',''),p,'::',s[:200].replace('\n','\\n')); break
