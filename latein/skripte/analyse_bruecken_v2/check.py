import sys,collections
sys.path.insert(0,'/home/claude/skripte/analyse_bruecken_v2')
import build
d,out,P=build.build()
W=d['woerter']
# T-Einträge ohne passende Brücke
for n,r in sorted(P.items()):
    x=W[n-1]; names=[b['wort'] for b in out[n-1]['bruecken_bewertet']]
    for t in r['T']+r['X']:
        if not any(w==t or w.startswith(t+' ') for w in names): print('T ohne Brücke',n,x['grundform'],t)
print(collections.Counter(o['klasse_neu'] for o in out))
print(collections.Counter((o['klasse_alt'],o['klasse_neu']) for o in out))
for o in out:
    if o['klasse_alt']=='d': print(o['grundform'],o['klasse_neu'],o['grund'][:60])
# Basis-Prüfung: ae ohne Treffer
idx={x['grundform']:i for i,x in enumerate(W)}
for n,r in P.items():
    if 'ae' in r:
        import re
        bs=re.split(r'[+-]',r['ae'])[0]
        if build.find(idx,bs) is None: print('ae Basis unbekannt',n,W[n-1]['grundform'],r['ae'])
