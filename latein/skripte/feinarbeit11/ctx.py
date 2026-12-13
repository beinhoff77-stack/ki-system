import sys,json,re
sys.path.insert(0,'/home/claude/skripte/feinarbeit11')
from scan import *
H=treffer()
ids=[]
for h in H:
    if h['muster']==['Formen-Verweis'] : continue
    if h['id'] not in ids: ids.append(h['id'])
B={e['id']:e for e in G}
for i in ids:
    e=B[i]
    print('=====',i,e['titel'],'| formen:',[ (f.get('titel'),len(f.get('zeilen',[]))) for f in (e['formen'] or [])],'| tk:',len(e.get('teilkarten',[]) or []))
    print('BB:',[(b['lat']) for b in (e['buchbeispiele'] or [])][:12])
    print('REGEL:',e['regel'])
