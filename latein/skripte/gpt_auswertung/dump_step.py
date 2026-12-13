import sys,json; sys.path.insert(0,'/home/claude/skripte/gpt_auswertung')
from gram_laden import *
E=laden()
for a in sys.argv[1:]:
    b,l,s=a.split(',')
    for e in E:
        if (e['band'],e['lektion'],e['schritt'])==(int(b),int(l),s):
            print('###',a,'S.'+str(e['seite']),e['titel'],'| idx',e['_idx'],e['_datei'].split('/')[-1])
            for t in e['formen']:
                print(' T:',t['titel'],'|',t['spalten'])
                for z in t['zeilen']: print('    ',z)
            print(' BSP',[(x['lat'],x['de']) for x in e['buchbeispiele_kurz']])
            if e.get('unsicher'): print(' UNSICHER',e['unsicher'][:300])
