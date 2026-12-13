import json,sys
def sh(o,d=0,maxd=4):
    p="  "*d
    if isinstance(o,dict):
        for k,v in list(o.items())[:25]:
            t=type(v).__name__
            if isinstance(v,(list,dict)): print(p+f"{k}: {t}[{len(v)}]"); 
            else: print(p+f"{k}: {repr(v)[:80]}")
            if d<maxd and isinstance(v,(list,dict)): sh(v,d+1,maxd)
    elif isinstance(o,list) and o:
        print(p+"[0]:"); sh(o[0],d+1,maxd)
sh(json.load(open(sys.argv[1])),0,int(sys.argv[2]) if len(sys.argv)>2 else 3)
