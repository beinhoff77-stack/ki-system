import json,collections
B='/home/claude/latein/bestand/'
w=json.load(open(B+'woerter.json'))
for x in w:
    if x['band']==1 and x['lektion']<=3:
        print(x['id'][-6:],x['art'][:2],x['buch_latein'],'|',x['buch_deutsch'][:30],'|',x['wortart_grob'],x['genus'],x['formangaben'][:30],'|',x.get('lemma_id'))
