import sys, math; sys.path.insert(0,'/home/claude/h3/w')
from nw_basis import *
U='fol'
arith=lambda a1,d,n:a1+(n-1)*d
auswahl(29883,U+'/erkennen S3','Folge zugleich arithmetisch und geometrisch?',[('2;4;6;8',(4/2==6/4==8/6),'Quotienten 2; 1,5; 1,33 verschieden -> nur arithmetisch'),('1;2;4;8',(2-1)==(4-2)==(8-4),'Differenzen 1;2;4 verschieden -> nur geometrisch'),('5;5;5 (d=0,q=1)',(5-5==5-5 and 5/5==5/5),'Differenzen 0, Quotienten 1'),('Nein',False,'Gegenbeispiel 5;5;5')],2)
auswahl(29885,U+'/erkennen S3','geometrisch a1=5,q=2: a5=(5*2)^4?',[('a5=2^5=32',5*2**4==32,'5*2^4=%d'%(5*2**4)),('a5=5+4*2=13',5*2**4==13,'arithmetisch'),('a5=5*2^4=80',5*2**4==80,'a5=a1*q^(n-1)'),('Richtig (10000)',5*2**4==10000,'(5*2)^4=10000, aber a1*q^4 = 80')],2)
a=[5]
for _ in range(3): a.append(2*a[-1]-3)
zahl(29892,U+'/rekursiv S2','a1=5,a_{n+1}=2a_n-3: %s'%a,'a4=%d'%a[-1],a[-1],19)
n=1
while arith(64,-9,n)>=0: n+=1
zahl(29895,U+'/arithmetisch S3','64;55;46; erstes negatives Glied','a%d = %d'%(n,arith(64,-9,n)),arith(64,-9,n),-8)
q=int(math.sqrt(27/3)); zahl(29927,U+'/geometrisch S3','a2=3,a4=27: q^2=9,q=3','a1=3:3',F(3,q),1)
zahl(29940,U+'/geometrisch S2','1;-3;9;-27 a9','(-3)^8',(-3)**8,6561)
zahl(29994,U+'/arithmetisch S2','a1=-2,a5=18','d=(18+2):4',F(18+2,4),5)
nn=1
while 2*nn*nn-4<=100: nn+=1
zahl(29997,U+'/explizit S3','2n^2-4>100','a%d=%d, a%d=%d'%(nn-1,2*(nn-1)**2-4,nn,2*nn*nn-4),nn,8)
zahl(35218,U+'/rekursiv S3','a_{n+1}=2a_n-1, a4=17','a3=(17+1)/2=9, a2=5, a1=3; Probe 3->5->9->17',((((17+1)//2)+1)//2+1)//2,3)
U='zin'
zahl(23109,U+'/jahr S1','1200 EUR 4 %','1200*0,04',F(1200)*F(4,100),48)
j=1
while F(104,100)**j<2: j+=1
zahl(23118,U+'/vergleich S2','1,04^n>=2','1,04^%d=%.4f, 1,04^%d=%.4f'%(j-1,1.04**(j-1),j,1.04**j),j,18)
zahl(29640,U+'/rueck S3','10000 : 1,03^4','10000/1,03^4=%.4f'%(10000/1.03**4),F(str(round(10000/1.03**4,2))),8884.87)
zahl(29675,U+'/rueck S2','1764 : 1,05^2','1764/1,1025',F(1764)/F(11025,10000),1600)
k5=10000*1.05**5
zahl(29686,U+'/formel S3','Zinsen im 6. Jahr: K5*0,05','K5=%.4f; *0,05=%.4f'%(k5,k5*0.05),F(str(round(k5*0.05,2))),638.14)
zahl(29719,U+'/faktor S1','q=1+12/100','1,12',1+F(12,100),1.12)
r=1000*1.05**2
auswahl(35386,U+'/jahr S3','1000 EUR 2 Jahre 5 %: 2*50=100?',[('Falsch: 1050',abs(r-1050)<1e-9,'K2=%.2f'%r),('Richtig (1100)',abs(r-1100)<1e-9,''),('Falsch: 1105',abs(r-1105)<1e-9,''),('Falsch: 1102,50',abs(r-1102.5)<1e-9,'1000*1,05^2=1102,50')],3)
v=1000*1.03**7
auswahl(35409,U+'/formel S1','Kapital nach 7 Jahren 3 %',[('1000*1,03^7',True,'K7=%.2f'%v),('1000+7*30',abs(1000+7*30-v)<1e-6,'einfache Zinsen 1210'),('1000*0,03^7',abs(1000*0.03**7-v)<1,'fast 0'),('1000*1,03*7',abs(1000*1.03*7-v)<1,'7210')],0)
auswahl(35412,U+'/faktor S3','zweimal +10 % = 20 %?',[('Richtig 20 %',abs(1.1*1.1-1.2)<1e-12,'1,1*1,1=%.2f'%(1.1*1.1)),('Falsch: 21 %',abs(1.1*1.1-1.21)<1e-12,'1,21'),('Falsch: 100 %',False,''),('Falsch: 11 %',False,'')],1)
if __name__=='__main__':
    print(ausgabe('')); print('ABWEICHUNGEN:',FEHLER)
