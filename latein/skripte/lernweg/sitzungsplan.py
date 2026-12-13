# Tag-fuer-Tag-Plan L1+L2+Transfer(L3): neue Gegenstaende und faellige Wiederholungen.
# Simulation (Monte-Carlo, Erwartungswerte). Nur python3 -I. Keine Dateien ausser out/ geschrieben.
import random,statistics,math,json,sys
LEITER=[1,3,7,14,28,56,112]
FEHLER=0.15
N=2000
# Sitzungen: (Name, Waerter, Ziele, Satz-Gegenstaende)
S=[
 ('V1 Aussprache, Laenge, kein Artikel',0,3,0),
 ('V2 Wortarten, Satzglieder, Grundbegriffe',0,3,0),
 ('R1 L1 G1F Stamm/Endung, Infinitiv',8,2,0),
 ('R2 L1 G1F a-/e-Konj.',0,1,0),
 ('R3 L1 G2F Nom. Sg., Genus',8,2,0),
 ('R4 L1 G2F Artikel uebersetzen',0,1,0),
 ('R5 L1 G3Fa 3. Person',8,2,0),
 ('R6 L1 G3S Subjekt/Praedikat, Kongruenz',0,2,0),
 ('R7 L1 G3S Satz aus Praedikat',0,1,1),
 ('R8 L1 G3Fb est/sunt',3,2,0),
 ('R9 L1 G4F Nom. Pl.',0,2,0),
 ('R10 L2 G1F Vokativ',8,2,0),
 ('R11 L2 G2F Imperativ',8,2,0),
 ('R12 L2 G+S Apposition',1,2,1),
 ('R13 L2 G3F i-Konj.',8,2,0),
 ('T0 L3-Waerter fuer Transfer',8,0,0),
 ('T1 Transferaufgabe',0,0,0),
]
MISCH={13:6,16:6}  # Sitzungsnr (1-basiert) -> Mischrunde-Aufgaben (nicht in Leiter)
def kal(lt,tage_pro_woche):
    return 7*((lt-1)//tage_pro_woche)+((lt-1)%tage_pro_woche)+1
def lauf(rng,tpw,spt,pause=None,horizont=28):
    # spt = Sitzungen pro Lerntag
    sess_day={}
    for i,s in enumerate(S):
        lt=i//spt+1
        d=kal(lt,tpw)
        if pause and d>=pause[0]: d+=pause[1]
        sess_day[i]=d
    items=[]  # dict: typ, intro, stufe, due, korrekt
    for i,s in enumerate(S):
        for typ,n in (('wort',s[1]),('ziel',s[2]),('satz',s[3])):
            for _ in range(n): items.append(dict(typ=typ,intro=sess_day[i],stufe=0,due=sess_day[i]+1,k=0,gek=False))
    lern=sorted(set(sess_day.values()))
    res={}
    for d in range(1,horizont+1):
        # Lerntag? (Sitzungstag oder Folge-Lerntag laut Kalender)
        lt_cal=((d-1)%7)<tpw
        if pause and pause[0]<=d<pause[0]+pause[1]: lt_cal=False
        neu=dict(wort=0,ziel=0,satz=0)
        for i,s in enumerate(S):
            if sess_day[i]==d:
                neu['wort']+=s[1];neu['ziel']+=s[2];neu['satz']+=s[3]
        due=dict(wort=0,ziel=0,satz=0)
        if lt_cal:
            for it in items:
                if it['intro']<d and it['due']<=d:
                    due[it['typ']]+=1
                    if rng.random()>FEHLER:
                        it['stufe']=min(it['stufe']+1,6);it['k']+=1
                        if it['k']>=3:it['gek']=True
                    else:
                        it['stufe']=max(it['stufe']-2,0)
                    it['due']=d+LEITER[it['stufe']]
        res[d]=dict(neu=neu,due=due,gek=sum(1 for it in items if it['gek']),sess=[S[i][0] for i in range(len(S)) if sess_day[i]==d],lern=lt_cal)
    return res
def mc(tpw,spt,pause=None,n=N,seed=7):
    rng=random.Random(seed)
    runs=[lauf(rng,tpw,spt,pause) for _ in range(n)]
    out={}
    for d in runs[0]:
        due=[sum(r[d]['due'].values()) for r in runs]
        dw=statistics.mean(r[d]['due']['wort'] for r in runs)
        dz=statistics.mean(r[d]['due']['ziel'] for r in runs)
        ds=statistics.mean(r[d]['due']['satz'] for r in runs)
        due.sort()
        out[d]=dict(neu=runs[0][d]['neu'],sess=runs[0][d]['sess'],lern=runs[0][d]['lern'],
          due=statistics.mean(due),p90=due[int(0.9*n)],mx=due[-1],dw=dw,dz=dz,ds=ds,
          gek=statistics.mean(r[d]['gek'] for r in runs))
    return out
def tabelle(o,bis):
    z=['| Tag | Wo | Lerntag | Neue Sitzung | neu: Wörter | Ziele | Satz | fällig: Wörter | Ziele | Satz | fällig gesamt (Mittel / 90 %) | Aufgaben mit Bündelung 2 | gekonnt (Gegenstände, Mittel) |','|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    for d in range(1,bis+1):
        r=o[d]
        wo=['Mo','Di','Mi','Do','Fr','Sa','So'][(d-1)%7]
        z.append('| %d | %s | %s | %s | %d | %d | %d | %.1f | %.1f | %.1f | %.1f / %d | %.1f | %.1f |'%(d,wo,'ja' if r['lern'] else '-',('; '.join(x.split(' ')[0] for x in r['sess']) or '-'),r['neu']['wort'],r['neu']['ziel'],r['neu']['satz'],r['dw'],r['dz'],r['ds'],r['due'],r['p90'],r['due']/2,r['gek']))
    return '\n'.join(z)
if __name__=='__main__':
    tot=[sum(s[i] for s in S) for i in (1,2,3)]
    print('Sitzungen',len(S),'neue Waerter',tot[0],'Ziele',tot[1],'Satz-Gegenstaende',tot[2],'Gegenstaende',sum(tot))
    base=mc(5,1)
    open('/home/claude/skripte/lernweg/out/plan_basis.md','w').write(tabelle(base,28))
    print(tabelle(base,28))
    var=[('A Basis: 5 Lerntage/Woche, 1 Sitzung/Lerntag',(5,1,None)),
         ('B 7 Lerntage/Woche, 1 Sitzung/Tag',(7,1,None)),
         ('C 5 Lerntage/Woche, 2 Sitzungen/Lerntag',(5,2,None)),
         ('D wie A, aber Reisepause 10 Tage ab Tag 12',(5,1,(12,10)))]
    z=['| Variante | letzte Sitzung (Kalendertag) | Spitze fällig (Mittel, Tag) | Spitze 90 %-Wert | Median fällig je Lerntag | Lerntage über 35 Aufgaben (Bündelung 2) |','|---|---|---|---|---|---|']
    for name,(a,b,c) in var:
        o=mc(a,b,c,n=1000)
        lastd=max(d for d in o if o[d]['sess'])
        pk=max(o,key=lambda d:o[d]['due'])
        lt=[o[d]['due'] for d in o if o[d]['lern'] and d<=35]
        z.append('| %s | %d | %.0f (Tag %d) | %d | %.0f | %d |'%(name,lastd,o[pk]['due'],pk,max(o[d]['p90'] for d in o),statistics.median(lt),sum(1 for d in o if o[d]['lern'] and o[d]['due']/2>35)))
    open('/home/claude/skripte/lernweg/out/plan_varianten.md','w').write('\n'.join(z))
    print('\n'.join(z))
