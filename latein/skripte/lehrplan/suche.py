import json,re,sys
d=json.load(open('/home/claude/latein/bestand/lernziele.json'))
S=[x for x in d if x['typ']=='schritt']
def hits(pats,field=('titel','regel','text')):
    out=[]
    for s in S:
        t=' '.join(str(s.get(f,'')) for f in field)
        if all(re.search(p,t,re.I) for p in pats): out.append(s)
    return out
if __name__=='__main__':
    for arg in sys.argv[1:]:
        pats=arg.split('&&')
        print('###',arg)
        for s in hits(pats):
            r=s.get('regel','')
            m=re.search(pats[0],s['titel']+' '+r,re.I)
            i=m.start() if m else 0
            print(' ',s['id'],'|',s['titel'],'|',(s['titel']+' '+r)[max(0,i-60):i+140].replace('\n',' '))
