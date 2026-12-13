import random,statistics
def sim(wochen,LEITER,fehler,cap,pause=None,seed=1,jitter=True):
    random.seed(seed); items=[]; hist=[]
    for d in range(wochen*7):
        if d%7==0:
            for _ in range(13): items.append([d+1+(random.randint(0,4) if jitter else 0),0])
        lern=(d%7)<5 and not(pause and pause[0]<=d<pause[1])
        due=sorted([i for i in items if i[0]<=d],key=lambda i:i[0])
        hist.append((d,len(due),lern))
        if not lern: continue
        for i in due[:cap]:
            if random.random()<fehler: i[1]=max(0,i[1]-2); i[0]=d+1
            else:
                i[1]=min(i[1]+1,len(LEITER)-1); i[0]=d+LEITER[i[1]]+(random.randint(-1,1)*max(1,LEITER[i[1]]//7) if jitter else 0)
    return hist
for name,L,f,cap in [('Leiter bis 56, ohne Deckel',[1,3,7,14,28,56],.15,999),('Leiter bis 112, ohne Deckel',[1,3,7,14,28,56,112],.15,999),('Leiter bis 112, Deckel 40',[1,3,7,14,28,56,112],.15,40),('Leiter bis 112, Deckel 30',[1,3,7,14,28,56,112],.15,30)]:
    h=sim(68,L,f,cap)
    v=[n for d,n,l in h if l and d>=350]; w=[n for d,n,l in h if l and d>=140]
    print(name,'| faellig/Lerntag ab Wo50: Median',statistics.median(v),'Max',max(v),'| ab Wo20 Median',statistics.median(w),'P90',sorted(w)[int(.9*len(w))])
h=sim(68,[1,3,7,14,28,56,112],.15,40,pause=(200,214))
print('14 Tage Pause, Deckel 40: faellig Tag 214:',[n for d,n,l in h if d==214],'Tag 221',[n for d,n,l in h if d==221],'Tag 235',[n for d,n,l in h if d==235],'vorher Median',statistics.median([n for d,n,l in h if l and 140<=d<200]))
h=sim(68,[1,3,7,14,28,56,112],.15,40,pause=(200,205))
print('5 Tage Pause: Tag 205:',[n for d,n,l in h if d==205],'Tag 210',[n for d,n,l in h if d==210])
