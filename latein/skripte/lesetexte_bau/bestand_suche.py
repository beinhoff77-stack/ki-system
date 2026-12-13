import json,re,unicodedata,sys
def norm(s):
    s=unicodedata.normalize('NFD',s); s=''.join(c for c in s if unicodedata.category(c)!='Mn'); return s.lower()
B='/home/claude/latein/bestand/'
Z=[x for x in json.load(open(B+'lernziele.json')) if x['typ']=='schritt']
M=json.load(open(B+'lemmata.json'))['lemmata']
def gs(term,feld=('titel','regel'),maxn=12):
    t=norm(term);out=[]
    for x in Z:
        txt=' '.join(norm(str(x.get(f,''))) for f in feld)
        if t in txt: out.append((x['id'][2:],x['titel'][:60], txt.count(t)))
    return out[:maxn]
def lem(term):
    t=norm(term);out=[]
    for l in M:
        g=norm(l['grundform'])
        forms=' '.join(norm(a.get('buch_latein','')) for a in l['auftreten'])
        if t==g or t in g.replace(',',' ').split() or re.search(r'(^|\W)'+re.escape(t)+r'(\W|$)',g+' '+forms):
            e=l['erste_einfuehrung']
            out.append((l['grundform'],l['wortart'],'B%dL%02d'%(e['band'],e['lektion']),[ (a['band'],a['lektion'],a['art']) for a in l['auftreten']][:3]))
    return out
if __name__=='__main__':
    mode=sys.argv[1]
    for t in sys.argv[2:]:
        print('##',t); 
        for r in (gs(t) if mode=='g' else lem(t)): print('  ',r)
