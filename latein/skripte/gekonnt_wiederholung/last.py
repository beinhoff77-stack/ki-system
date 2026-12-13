import random,sys
random.seed(1)
# Annahmen: 1 Lektion/Woche, 18,7 Woerter + 7,3 Ziele je Lektion; Lerntage 5/Woche
LEITER=[1,3,7,14,28,56]
def sim(wochen, fehler=0.15, pause=None, seed=1):
    random.seed(seed)
    items=[] # (art, next_due_day, stufe, nrichtig)
    tage=wochen*7
    due_hist=[]
    for d in range(tage):
        if d%7==0:
            for _ in range(19): items.append(['w',d+1,0,0])
            for _ in range(7): items.append(['z',d+1,0,0])
        lern = (d%7)<5 and not (pause and pause[0]<=d<pause[1])
        faellig=[i for i in items if i[1]<=d]
        due_hist.append((d,len(faellig),lern))
        if not lern: continue
        cap=len(faellig)
        for i in faellig:
            if random.random()<fehler:
                i[2]=max(0,i[2]-2); i[1]=d+1
            else:
                i[2]=min(i[2]+1,5); i[1]=d+LEITER[i[2]]
    return due_hist
h=sim(68)
import statistics
v=[n for d,n,l in h if l and d>=140]
print('68 Wochen, 1 Lektion/Woche, Fehler 15%: faellige Items je Lerntag ab Woche 20: Median',statistics.median(v),'P90',sorted(v)[int(.9*len(v))],'Max',max(v))
v2=[n for d,n,l in h if l and d>=350]
print('ab Woche 50 Median',statistics.median(v2),'Max',max(v2))
h2=sim(68,pause=(200,214))
print('Nach 14-Tage-Pause (Tage 200-213): Rueckstand am Tag 214:',[n for d,n,l in h2 if d==214],'sonst Median',statistics.median([n for d,n,l in h2 if l and 140<=d<200]))
h3=sim(68,pause=(200,204))
print('Nach 4-Tage-Pause: Tag 204',[n for d,n,l in h3 if d==204], 'Tag 207', [n for d,n,l in h3 if d==207])
