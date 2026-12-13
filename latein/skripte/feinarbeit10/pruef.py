import sys,re,json,difflib,importlib
sys.path.insert(0,'/home/claude/skripte/feinarbeit10')
LANG='āēīōūȳĀĒĪŌŪăĕĭŏŭěĚ'
def pieces(s): return re.findall(r"\w+",s)
def lat(w): return any(c in LANG for c in w)
def abstand(alt,neu):
    a=alt.lower().split(); b=neu.lower().split()
    return round(100*difflib.SequenceMatcher(None,a,b,autojunk=False).ratio())
def lade():
    d=json.load(open('/home/claude/latein/bestand/lernziele.json'))
    return {x['id']:x for x in d if x['id'].startswith('G-')}
def check(N, mods=None):
    G=lade()
    res={}
    for i,neu in N.items():
        alt=G[i]['regel']
        pa=[p for p in pieces(alt) if lat(p)]
        pn=set(p.lower() for p in pieces(neu))
        fehl=sorted(set(p for p in pa if p.lower() not in pn))
        res[i]=(abstand(alt,neu),fehl,len(neu.split()))
    return res
if __name__=='__main__':
    mods=sys.argv[1:]
    N={};H={}
    for m in mods:
        mod=importlib.import_module(m); N.update(mod.N); H.update(getattr(mod,'H',{}))
    r=check(N)
    for i,(a,f,w) in r.items():
        flag=''
        if a>=55: flag+=' ABSTAND'
        if f: flag+=' FEHLT '+str(f)
        print(i,a,w,flag)
