import json
B='/home/claude/latein/bestand/'
for f in ('druckpruefliste_f8.json','druckpruefliste_f9.json'):
    d=json.load(open(B+f))
    it=d if isinstance(d,list) else next((v for v in d.values() if isinstance(v,list)),[])
    n=[x for x in it if isinstance(x,dict) and str(x.get('lektion',x.get('id','')))[:0]==''  and ('L01' in json.dumps(x,ensure_ascii=False)[:200] or 'L02' in json.dumps(x,ensure_ascii=False)[:200])]
    print(f,type(d).__name__,len(it),'L01/L02:',len(n), [x.get('id') for x in n][:5])
