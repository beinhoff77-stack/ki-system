import json,sys
B='/home/claude/latein'
def J(p): return json.load(open(B+'/'+p,encoding='utf-8'))
files={'b1konsens':('band1/formen/band1_formen_buch_konsens.json','stammformen'),
'b1A':('band1/formen/band1_formentabellen_buch.json','stammformen'),
'b1B':('band1/formen/band1_formentabellen_buch_B.json','stammformen'),
'b2A':('band2/formen/band2_formentabellen_buch_A.json','stammformen'),
'b2B':('band2/formen/band2_stammformen_B.json','stammformen'),
'b3A':('band3/formen/band3_formentabellen_buch_A.json','stammformen'),
'b3B':('band3/formen/band3_stammformen_B.json','stammformen')}
for k,(f,s) in files.items():
    for r in J(f)[s]:
        txt=json.dumps(r,ensure_ascii=False)
        if any(a in txt for a in sys.argv[1:]): print(k,txt[:600])
