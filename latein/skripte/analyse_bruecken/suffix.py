import re,sys
sys.path.insert(0,'/home/claude/skripte/analyse_bruecken')
from lib import *
def cand(rx,warts=None):
    out=[]
    for i,g in enumerate(G):
        if re.search(rx,g) and (warts is None or L[i]['wortart'].startswith(warts)): out.append(i)
    return out
if __name__=='__main__':
    for name,rx,w in [('tor','(tor|sor)$','subs'),('or','[^t]or$','subs'),('tio','(tio|sio|cio)$','subs'),('tas','tas$','subs'),('ia','ia$','subs'),('ium','ium$','subs'),('osus','osus$',None),('bilis','bilis$',None),('ilis','ilis$',None),('alis','(alis|aris)$',None),('anus','anus$',None),('atus','atus$','adj'),('ens','(ens|ans)$','adj'),('culum','(culum|crum|culus|ellus)$','subs'),('mentum','mentum$',None),('tudo','(tudo|tus|tas)$',None)]:
        print(name,[(i,G[i]) for i in cand(rx,w)])
