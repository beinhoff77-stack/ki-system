import re,sys
sys.path.insert(0,'/home/claude/skripte/feinarbeit10')
import t1,t2,t3,pruef
N={}
for m in (t1,t2,t3): N.update(m.N)
G=pruef.lade()
def text(i): return N.get(i,G[i]['regel'])
ABB={'kons','Kons','Verb','Dat','Gen','Akk','Konjugation','Pers','Pron','Subst','Adj','Präp','Part','Sing','Plur','Subj','Obj','z','B','Sg','Pl','Nom','Gen','Dat','Akk','Abl','Konj','Dekl','Inf','Präs','Perf','usw','bzw','ca','vgl','d','h','u','Ä','m','f','n','Nr','Plqupf','Imperf','P','Fut','Pass','Akt','Abl'}
def sents(t):
    out=[]
    for para in t.split('\n'):
        para=para.strip()
        if not para: continue
        toks=para.split(' ')
        cur=[]
        for k,tk in enumerate(toks):
            cur.append(tk)
            nxt=toks[k+1] if k+1<len(toks) else None
            if nxt is None: break
            core=tk.rstrip('“”)')
            if re.search(r'[.!?]$',core) and (tk.endswith('“') or tk.endswith(')') or True):
                base=re.sub(r'[^\wäöüÄÖÜß]','',core)
                if core.endswith('.') and (base in ABB or base.isdigit()): continue
                if core.endswith('.') and not re.match(r'[A-ZÄÖÜ„(\-–\d]',nxt): continue
                if re.match(r'[A-ZÄÖÜ„(\-–\d]',nxt) or re.match(r'[a-zāēīōū]',nxt) and False:
                    out.append(' '.join(cur)); cur=[]
        if cur: out.append(' '.join(cur))
    return out
LAT=pruef.LANG
def latforms(t): return sorted(p.lower() for p in pruef.pieces(t) if pruef.lat(p))
