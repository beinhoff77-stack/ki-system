import sys; sys.path.insert(0,'/home/claude/h3/w')
from nw_basis import *
def add(a,b): return (a[0]+b[0], a[1]+b[1])
def sub(a,b): return (a[0]-b[0], a[1]-b[1])
# ---- abbildungen.vektoren (Einheit 69)
U='vek'
v=add((6,8),(7,4))
auswahl(20188,U+'/addition S1','Summe (6|8)+(7|4)',[('(10|15)',v==(10,15),'falsch'),('(13|12)',v==(13,12),'6+7=13, 8+4=12'),('(-1|4)',v==(-1,4),'Differenz'),('(42|32)',v==(42,32),'Produkt')],1)
P=(7,-5); vv=(7,-6)
auswahl(20061,U+'/bildpunkt S1','P(7|-5)+v(7|-6)',[('P(14|-11)',add(P,vv)==(14,-11),f'{add(P,vv)}'),('P(0|1)',add(P,vv)==(0,1),'wuerde P-v sein: %s'%(sub(P,vv),)),('P(14|1)',add(P,vv)==(14,1),''),('P(1|2)',add(P,vv)==(1,2),'')],0)
zahl(35544,U+'/eigenschaften S3','Fries 6 cm2, 5 mal verschoben (Original+5 Bilder)','6 cm2 * (1+5) = 36',6*(1+5),36)
befund(35544,U+'/eigenschaften S3','Lesart: „fünfmal verschoben“ ergibt 6 Dreiecke (Original + 5 Bilder); wer 5 Dreiecke liest, kommt auf 30. Der Text sagt es nicht ausdrücklich; Lösungsweg tut es. Grenzfall, kein Rechenfehler.')
Pp=(5,1); vv=(5,1); urp=sub(Pp,vv)
auswahl(20204,U+'/gegenvektor S2',"P'(5|1), v=(5|1): Urpunkt",[('P(10|2)',urp==(10,2),'waere P\'+v: %s'%(add(Pp,vv),)),('P(0|0)',urp==(0,0),"P'-v=(0|0)"),('P(0|2)',urp==(0,2),''),('P(-5|-1)',urp==(-5,-1),'waere -v')],1)
x=F(-5); C=(x+5,3+1)
zahl(29166,U+'/punkt_berechnen S3','C=D+AB=(x+5|4) auf y-Achse: x+5=0','C = D + AB = (x+5 | 3+1); x+5=0 -> x=-5',-5,-5)
zahl(29159,U+'/vektor_bestimmen S3','AB=(x-1|2x-3) waagrecht: 2x-3=0','2x-3=0 -> x=3/2',F(3,2),1.5)
zahl(29151,U+'/bildpunkt S3',"P'(x+3|2x-1) auf x-Achse",'2x-1=0 -> x=1/2',F(1,2),0.5)
A_,B_,C_=(0,0),(4,0),(5,3)
opts=[(1,3),(9,3),(-1,-3),(3,3)]
moegl={add(A_,sub(C_,B_)),add(B_,sub(C_,A_)),add(A_,sub(B_,C_))}
auswahl(29156,U+'/punkt_berechnen S3','4. Ecke: welcher Punkt ist KEINE der drei Moeglichkeiten',[(f'{o}',o not in moegl,f'Moeglichkeiten {sorted(moegl)}') for o in opts],3)
s=sub((3,-2),(-5,4)); r=add((3,-2),(-5,4))
auswahl(35519,U+'/addition S3','(3|-2)+(-5|4) = (8|-6)? ',[('Falsch: (8|2)',r==(8,2),f'richtig ist {r}'),('Falsch: (-2|-6)',r==(-2,-6),''),('Falsch: (-2|2) mit Rechnung',r==(-2,2),f'{r}'),('Richtig',r==(8,-6),'')],2)
befund(35519,U+'/addition S3','Lösungsweg sagt „zweite Koordinaten abgezogen statt addiert“. Gerechnet: (3|−2) − (−5|4) = (8|−6), also wurden BEIDE Koordinaten abgezogen (der ganze Vektor subtrahiert). Beschreibung des Fehlwegs ungenau (Hausregel B.12).')
# ---- funktionen.scharen (Einheit 71)
U='sch'
m=F(-1,2)/F(-2)
zahl(20459,U+'/bueschel S2','y=m(x+1)+4 durch Q(-3|3,5)','3,5 = m*(-2)+4 -> m = (-0,5)/(-2)',m,0.25)
auswahl(20405,U+'/einsetzen S1','y=3x+k, k=5',[('y=3x-5',False,'Vorzeichen'),('y=8x',False,'k addiert zu 3'),('y=3x+5',True,'nur k ersetzt'),('y=5x+3',False,'vertauscht')],2)
auswahl(20465,U+'/loesung_parameter S3','(k+4)x=5, Loesungsanzahl',[('immer genau eine',False,'k=-4: 0*x=5 hat keine'),('k=-4 unendlich viele, sonst eine',False,'k=-4: 0=5 unmoeglich, also keine, nicht unendlich'),('k!=-4 genau eine, k=-4 keine',True,'0*x=5 unmoeglich'),('k=0 keine, sonst eine',False,'k=0: 4x=5 hat x=5/4')],2)
zahl(20496,U+'/parallelenschar S1','y=-5x+t durch P(-1|-1)','-1 = -5*(-1)+t = 5+t -> t=-6',-1-5,-6)
zahl(20511,U+'/sachaufgabe S1','30 EUR + 55 EUR/h, 3 h','55*3+30',55*3+30,195)
k1=F(8-2)/3; zahl(35614,U+'/wirkung S3','y=(k-1)x+2 durch P(3|8), Nullstelle','8=(k-1)*3+2 -> k-1=2; 2x+2=0 -> x=-1',F(-2,2),-1)
t_ = F(-7) - F(-5,2)*(-5)
auswahl(20355,U+'/parallelenschar S3','y=-2,5x+t, P(-5|-7): t=5,5?',[('falsch, richtig t=-19,5',t_==F(-39,2),'t = -7 - (-2,5)*(-5) = -7 - 12,5 = %s' % float(t_)),('Richtig (t=5,5)',t_==F(11,2),''),('falsch, richtig t=-7',t_==-7,''),('falsch, richtig t=-5,5',t_==F(-11,2),'')],0)
zahl(20443,U+'/einsetzen S2','y=-2x+1 bei x=-6','-2*(-6)+1',-2*-6+1,13)
zahl(35602,U+'/loesung_parameter S2','2x+4=3x','x=4',4,4)
# ---- funktionen.transformation (Einheit 73)
U='tra'
zahl(20725,U+'/kombiniert S2','3(x-4)^2-6 bei x=3','3*1-6',3*(3-4)**2-6,-3)
auswahl(35689,U+'/nach_oben S3','y=x^2-4 "4 nach oben"?',[('Richtig',False,'-4 verschiebt nach unten'),('4 nach links',False,''),('-4 heisst nach unten, S(0|-4)',True,'x^2-4 bei x=0 gibt -4'),('4 nach rechts',False,'')],2)
auswahl(30177,U+'/nach_rechts S3','(x+5)^2 "5 nach rechts"?',[('Falsch, Klammer 0 bei x=-5, 5 nach links',True,'x+5=0 -> x=-5'),('Richtig',False,''),('5 nach oben',False,''),('25 nach rechts',False,'')],0)
Px,Py=-4,-3
zahl(20820,U+'/punkte S2',"g(x)=2f(x-4)+2, P(-4|-3) -> P'",'x:-4+4=0; y:2*(-3)+2=-4 ; Option P(0|-4)',2*Py+2,-4)
def spiegel_y(a,d,e): return (a,-d,e)   # y=a(x-d)^2+e -> y=a(x+d)^2+e
opts=[('y=(x+1)^2',(1,-1,0)),('y=(x+1)^2+2',(1,-1,2)),('y=2x^2+2',(2,0,2)),('y=-(x+1)^2+2',(-1,-1,2))]
auswahl(20702,U+'/spiegeln S3','welche Parabel bleibt bei Spiegelung an der y-Achse gleich',[(n,spiegel_y(*t)==t,'Scheitel d=%s'%(t[1],)) for n,t in opts],2)
zahl(35683,U+'/strecken S3','2x^2=8 -> x=+-2, Abstand 4','x=+-2; 2-(-2)',4,4)
auswahl(20719,U+'/kombiniert S2','4 links, 4 oben: S(-4|4)',[('-(x+4)^2+4',False,'a=-1'),('(x-4)^2+4',False,'Scheitel (4|4)'),('(x+4)^2+4',True,'S(-4|4)'),('(x-4)^2-4',False,'')],2)
zahl(20759,U+'/nach_oben S2','x^2-6 bei x=2','4-6',2**2-6,-2)
zahl(35695,U+'/strecken S3','Schuessel y=a x^2: x=30,y=9','a=9/900',F(9,900),0.01)
if __name__=='__main__':
    print(ausgabe('')); print('ABWEICHUNGEN:',FEHLER)
