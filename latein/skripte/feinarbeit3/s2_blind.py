import json,re
D='/home/claude/skripte/feinarbeit3/'
exec(open(D+'s1_stichprobe.py').read().split('# Italien')[0])
sample=json.load(open(D+'sample_ids.json'))
def ob(e):
    if e['art']!='lektionsuebung' and 'Italien' in e['abschnitt']: return 24
    return obergrenze(e)
zi=[x for x in l if x['typ']!='schritt']
out=[]
for i in sample:
    e=um[i];o=ob(e)
    desc={k:e[k] for k in ('id','band','lektion','abschnitt','seite','nr','taetigkeit','thema','loesungsart','art','symbole','zusatzsymbole','symbole_roh') if k in e}
    c=[{'id':x['id'],'lektion':x['lektion'],'art':x['art'],'titel':x.get('titel',''),'text':x['text']} for x in zi if x['band']==e['band'] and x['lektion']<=o]
    out.append({'uebung':desc,'obergrenze_lektion':o,'ziele_kandidaten':c})
json.dump(out,open(D+'blind.json','w'),ensure_ascii=False,indent=1)
print(len(out),[ (x['uebung']['id'],x['obergrenze_lektion'],len(x['ziele_kandidaten'])) for x in out][:5])
