import sys, math; sys.path.insert(0,'/home/claude/h3/w')
from nw_basis import *
U='men'
A=set(range(13,25)); B={n*n for n in range(1,6) if n*n<=24}
zahl(21498,U+'/schnitt S2','A=13..24, B=Quadratzahlen<=24','B=%s, A∩B=%s'%(sorted(B),sorted(A&B)),len(A&B),1)
zahl(21527,U+'/vereinigung S2','9+18-5','9+18-5',9+18-5,22)
zahl(21607,U+'/schnitt S1','A={5,10,15,20},B={1,2,4,5,10,20}','A∩B=%s'%sorted({5,10,15,20}&{1,2,4,5,10,20}),len({5,10,15,20}&{1,2,4,5,10,20}),3)
auswahl(21611,U+'/verstehen S3','n(A)=12,n(B)=8,n(A∩B)=2: Tom 12+8',[('richtig ist 4',12+8-2==4,'12+8-2=%d'%(12+8-2)),('Richtig (immer addieren)',False,'Gegenbeispiel: Schnitt nicht leer'),('2 doppelt, richtig 18',12+8-2==18,'12+8-2=18'),('richtig ist 22',12+8-2==22,'')],2)
beides=25+22-40
zahl(30283,U+'/venn S3','40 Gaeste, 25 Fleisch, 22 Gemuese, alle mind. eins','beides=25+22-40=%d; nur Gemuese=22-%d'%(beides,beides),22-beides,15)
auswahl(30284,U+'/elemente S3','Menge gleich {2;4;6}',[('{2;4;6;8}',{2,4,6,8}=={2,4,6},'hat 8'),('{2;4}',{2,4}=={2,4,6},'fehlt 6'),('{6;2;4}',{6,2,4}=={2,4,6},'gleiche Elemente, Reihenfolge egal'),('{2;2;4;6;7}',{2,2,4,6,7}=={2,4,6},'hat 7')],2)
teiler=lambda n:[d for d in range(1,n+1) if n%d==0]
auswahl(30285,U+'/elemente S3','Zahl mit genau 5 Teilern',[(str(n),len(teiler(n))==5,'Teiler %s'%teiler(n)) for n in (16,12,10,15)],0)
zahl(30287,U+'/venn S3','25 Kinder, 18 Rad, 14 Roller: mindestens beides','max(0,18+14-25)=7',max(0,18+14-25),7)
befund(30287,U+'/venn S3','Lösungsweg setzt „wenn alle mindestens eins fahren“ voraus, das ist für die Untergrenze 7 gar nicht nötig (Vereinigung ≤ 25 genügt). Der Satz ist überflüssig, nicht falsch.')
zahl(35888,U+'/vereinigung S3','Hotel: 12 EN, 8 FR, 5 beides, 3 keine','12+8-5+3',12+8-5+3,18)
U='ver'
a=F(870,1000)/10; b=F(4)/F(250/100)  # EUR pro 100 g (870 ct/1000 g -> 0,87 EUR je 100 g)
auswahl(21673,U+'/einheitsrate S3','Kaffee A 1000 g 8,70 EUR, B 250 g 4 EUR',[('Angebot B',b<F(87,100),'B 4:2,5=%.2f EUR/100g'%float(b)),('gleich',a==b,''),('Angebot A',F(87,100)<b,'A 8,70:10=0,87 EUR/100g')],2)
zahl(21692,U+'/proportion S2','Massstab 1:50000, 9 cm','9*50000 cm = 450000 cm = 4,5 km',F(9*50000,100000),4.5)
zahl(21754,U+'/gleichwertig S1','5:8=45:x','45/5=9 -> 8*9',8*(45//5),72)
zahl(21770,U+'/einheitsrate S2','250 g 8,25 EUR je 100 g','8,25:2,5',F(825,100)/F(5,2),3.3)
k=2; zahl(30252,U+'/kuerzen S3','2:3, +2 Maedchen -> 1:1','2k+2=3k -> k=2; 4+6',2*k+3*k,10)
t=F(30-24,2-1); zahl(30261,U+'/aenderung S3','30-2t=24-t','t=6; Hoehe 18 cm',t,6)
zahl(30269,U+'/aenderung S2','(3000-9000):20','-6000:20',F(3000-9000,20),-300)
zahl(30276,U+'/aufteilen S3','Umfang 64, 5:3','l+b=32, 8 Teile -> 4 cm; l=5*4',F(32,8)*5,20)
zahl(35927,U+'/aufteilen S3','240 EUR im Verhaeltnis 5:10:15','240/6=40; 2*40',F(240,6)*2,80)
auswahl(35940,U+'/gleichwertig S2','Mehl:Milch=2:1, gleichwertig',[(o,F(int(o.split(':')[0]),int(o.split(':')[1]))==2,'=%s'%F(int(o.split(':')[0]),int(o.split(':')[1]))) for o in ('2 : 3','3 : 6','6 : 3','4 : 3')],2)
U='bed'
zahl(22170,U+'/formel S2','P(B)*P(A|B)','0,02*0,9',F(2,100)*F(9,10),0.018)
auswahl(31287,U+'/verstehen S1','30 % der Zugfahrer zu spaet',[('P(zu spaet)=0,3',False,'ohne Bedingung'),('P(zu spaet ∩ Zug)=0,3',False,'Schnitt, nicht bedingt'),('P(Zug | zu spaet)=0,3',False,'Bedingung vertauscht'),('P(zu spaet | Zug)=0,3',True,'Gruppe Zug hinter dem Strich')],3)
r=[r for r in range(0,11) if F(r,10)*F(r-1,9)==F(1,45)]
zahl(31309,U+'/baum S3','r/10*(r-1)/9=1/45','r(r-1)=2 -> Probieren r in 0..10: %s'%r,r[0],2)
zahl(31336,U+'/rueckschluss S2','1000 Pflanzen, 500 gesund, 5 %','500*0,05',500*F(5,100),25)
pa=F(1,10)/F(2,10); pb=F(1,10)/F(8,10)
zahl(31357,U+'/formel S3','P(A)=P(A∩B):P(B|A)','0,1:0,2; Probe P(B)=%s, P(A|B)=%s'%(float(pb),float(F(1,10)/pb)),pa,0.5)
mit=F(4,9)*F(4,9); ohne=F(4,9)*F(3,8)
auswahl(31367,U+'/baum S3','4 weisse von 9: mit oder ohne Zuruecklegen groesser',[('haengt vom Glueck ab',False,'beides exakt berechenbar'),('mit Zuruecklegen',mit>ohne,'16/81=%.4f > 1/6=%.4f'%(float(mit),float(ohne))),('ohne Zuruecklegen',ohne>mit,''),('gleich',mit==ohne,'')],1)
zahl(31376,U+'/unabhaengig S3','P(A)P(B)*500','0,8*0,4*500',F(400,500)*F(200,500)*500,160)
auswahl(35164,U+'/tafel S1','P(Brille|Rad): durch welche Gruppe teilen',[('alle Brillentraeger',False,'das waere P(Rad|Brille)'),('Radfahrer mit Brille',False,'Zaehler'),('alle Befragten',False,'Gesamtmenge'),('alle Radfahrer',True,'Bedingung Rad')],3)
auswahl(35165,U+'/tafel S3','20 von 50 Radfahrern mit Brille, 80 Brillentraeger gesamt',[('Falsch: 20:50=0,4',F(20,50)==F(2,5),'20:50=%s'%float(F(20,50))),('Richtig (0,25)',F(20,80)==F(20,50),'20:80=0,25 ist P(Rad|Brille)'),('Falsch: 20:130',F(20,130)==F(2,5),''),('Falsch: 50:80',F(50,80)==F(2,5),'')],0)
zahl(35190,U+'/rueckschluss S2','1000 Naechte: 50*0,98+950*0,02','49+19',50*F(98,100)+950*F(2,100),68)
if __name__=='__main__':
    print(ausgabe('')); print('ABWEICHUNGEN:',FEHLER)
