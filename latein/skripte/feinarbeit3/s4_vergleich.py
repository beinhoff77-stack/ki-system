import json
from collections import Counter,defaultdict
D='/home/claude/skripte/feinarbeit3/'
um={x['id']:x for x in json.load(open(D+'eingang/uebungen.json'))}
vz={x['uebung_id']:x for x in json.load(open(D+'eingang/uebung_ziel_zuordnung.json'))['zuordnungen']}
mz={x['uebung_id']:x for x in json.load(open(D+'meine_zuordnung.json'))['zuordnungen']}
rows=[]
for i,m in mz.items():
    v=vz[i];a=set(v['ziele_zugeordnet']);b=set(m['ziele_zugeordnet'])
    if a==b: k='identisch'
    elif not a or not b: k='einer ohne Ziel'
    elif a&b: k='ueberlappend'
    else: k='disjunkt'
    e=um[i]
    rows.append({'id':i,'band':e['band'],'art':e['art'],'loesungsart':e['loesungsart'],'sicherheit':v['sicherheit'],'quelle':v['quelle_zuordnung'],
      'vorh_ziele':sorted(a),'meine_ziele':sorted(b),'kat':k,'vorh_fah':v['faehigkeit'],'meine_fah':m['faehigkeit'],'fah_gleich':v['faehigkeit']==m['faehigkeit'],'vorh_begr':v['begruendung'],'meine_begr':m['begruendung'],'meine_sich':m['sicherheit'],
      'jacc':(len(a&b)/len(a|b)) if a|b else 1.0})
json.dump(rows,open(D+'vergleich_roh.json','w'),ensure_ascii=False,indent=1)
def tab(key,title):
    g=defaultdict(Counter)
    for r in rows: g[key(r)][r['kat']]+=1
    print('##',title)
    for k in sorted(g,key=str):
        c=g[k];n=sum(c.values())
        print(k,n,dict(c),'identisch %.0f%%'%(100*c['identisch']/n),'| ident+überl %.0f%%'%(100*(c['identisch']+c['ueberlappend'])/n),'| Fähigkeit gleich %.0f%%'%(100*sum(r['fah_gleich'] for r in rows if key(r)==k)/n))
tab(lambda r:'ALL','gesamt')
tab(lambda r:r['band'],'Band');tab(lambda r:r['sicherheit'],'Sicherheit');tab(lambda r:r['quelle'],'Quelle');tab(lambda r:r['art'],'Art')
tab(lambda r:(r['band'],r['sicherheit']),'Band x Sicherheit');tab(lambda r:(r['sicherheit'],r['quelle']),'Sicherheit x Quelle')
tab(lambda r:r['vorh_fah'],'vorh. Fähigkeit')
