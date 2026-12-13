import sys,importlib
sys.path.insert(0,'/home/claude/skripte/feinarbeit9/teile')
N={}
for n in ['t1','t2','t3','t4','t5','t6']:
    N.update(importlib.import_module(n).N)
import patch
for (i,o,n) in patch.P:
    if o=='*': N[i]=n; continue
    assert i in N and o in N[i], (i,o[:50])
    N[i]=N[i].replace(o,n,1)
