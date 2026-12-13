import json,re,os,collections
G='/home/claude/ergebnisse/gpt/'
def lines(n):
    t=open(G+f'{n}.txt',encoding='utf-8').read().split('\n')
    return t
def parse(nums,nf,prefix):
    rows=[];bad=[]
    for n in nums:
        for ln in lines(n):
            if not ln.startswith(prefix): continue
            p=[x.strip() for x in ln.split('|')]
            if len(p)!=nf: bad.append((n,ln)); continue
            rows.append((n,p))
    return rows,bad
def load_all():
    W,b1=parse([1719,1720],5,'L-')
    Gr,b2=parse([1723,1724,1725],6,'G-')
    E1,b3=parse([1726,1727,1728,1729],6,'L-')
    E2,b4=parse(range(1730,1736),3,'L-')
    return W,Gr,E1,E2,(b1,b2,b3,b4)
if __name__=='__main__':
    W,Gr,E1,E2,bad=load_all()
    print(len(W),len(Gr),len(E1),len(E2),[len(b) for b in bad])
    for name,rows in [('W',W),('G',Gr),('E1',E1),('E2',E2)]:
        ids=[r[1][0] for r in rows]; c=collections.Counter(ids)
        print(name,len(ids),len(c),[k for k,v in c.items() if v>1])
