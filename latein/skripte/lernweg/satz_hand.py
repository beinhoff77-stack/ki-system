# Eigene lateinische Saetze: Bedarf je Aufgabenform (L1+L2+Transfer) und Hochrechnung 68 Lektionen. python3 -I
S_RUNDEN=5; F_RUNDEN=8; RUNDEN=13
rows=[ # name, min, max
 ('St1 Begegnen: Beispielsaetze mit Uebersetzung', 3*S_RUNDEN+0*F_RUNDEN, 3*S_RUNDEN+2*F_RUNDEN),
 ('St3 Ausgearbeitetes Beispiel (nur Satzlehre-Runden R6, R7, R12)', 3*3, 3*S_RUNDEN),
 ('St4 Erkennen im Satz (A06/A08), 8 Items je Satz-Runde (R10: 4)', 8*4+4, 8*4+4+F_RUNDEN),
 ('St5 Unterscheiden, Saetze/Minimalpaare (4-5 je Satz-Runde)', 4*S_RUNDEN, 5*S_RUNDEN),
 ('St6 Bilden im Satz (A09 Bausteine, A05 Luecke est/sunt, A18)', 3*S_RUNDEN, 21),
 ('St7 Im Satz uebersetzen (A09/A10/A11/A17): Satz-Runde 4, Formen-Runde 2-3', 4*S_RUNDEN+2*F_RUNDEN, 4*S_RUNDEN+3*F_RUNDEN),
 ('Wiederholung: neue Items s1-s3 (8 Satz-Ziele x 3, 2 Satz-Gegenstaende x 4)', 8*2+2*3, 8*3+2*4),
 ('Mischrunden Station 8 (2 x 6), neu zusammengesetzt', 0, 12),
 ('Kern-Woerter im Satz abdecken (nur falls nicht schon durch obige gedeckt)', 0, 15),
 ('Einstieg V1/V2: Leseproben, Beispiele ohne Artikel', 3, 8),
 ('Transfer T1-T3 (4 + 2 + 2) mit Parallelfassung', 16, 16),
]
lo=sum(r[1] for r in rows);hi=sum(r[2] for r in rows)
for r in rows: print('%3d-%3d  %s'%(r[1],r[2],r[0]))
res_lo=round(lo*1.1);res_hi=round(hi*1.1)
print('Summe',lo,hi,'mit 10 % Reserve (Fehlerdiagnose, Ersatz bei gesperrten Saetzen)',res_lo,res_hi)
print('ChatGPT-Pakete a 20-40 Saetze:',res_lo//40,'-',-(-res_hi//20))
# Hochrechnung: Runden aus lernziele.json (gesamt.py): formenlehre 136, satzlehre 132, wiederholung 21, uebersicht 13, ohne Art 2 -> insgesamt 304
RF,RS,RW=136,132,21+13+2
# je Runde aus L1-L2: Formen-Runde 5-8, Satz-Runde 24-33 (ohne/mit Wiederverwendung), Wiederholung/Uebersicht 6-12
fl,fh=5,8; sl,sh=24,33; wl,wh=6,12
H_lo=RF*fl+RS*sl+RW*wl; H_hi=RF*fh+RS*sh+RW*wh
print('Hochrechnung 68 L (305 Runden): Saetze',H_lo,H_hi)
tp=17
txt_lo,txt_hi=tp*8,tp*12  # Textproben alle 4 Lektionen: 4 Saetze + Parallelfassung (+ ggf. 4 Reserve)
print('Textproben extra',txt_lo,txt_hi,'gesamt',H_lo+txt_lo,H_hi+txt_hi, 'je Lektion',round((H_lo+txt_lo)/67),round((H_hi+txt_hi)/67))
print('ChatGPT-Pakete gesamt',(H_lo+txt_lo)//40,'-',-(-(H_hi+txt_hi)//20))
# automatische Aufgaben, Hochrechnung
Wg=1272+293
bed_w=Wg*5
ziele=496; anteil=(0.5,0.7)
bed_z=[ziele*a*15.5 for a in anteil]
print('Bedarf auto Woerter',bed_w,'Ziele',[round(x) for x in bed_z],'gesamt',round(bed_w+bed_z[0]),round(bed_w+bed_z[1]))
fpl_lo,fpl_hi=165/57,8
mw=Wg*3
mf=[1272*f*4 for f in (fpl_lo,fpl_hi)]
print('moeglich Woerter',mw,'Formen',[round(x) for x in mf],'gesamt',round(mw+mf[0]),round(mw+mf[1]),'Formen je Lemma L1-L2',round(fpl_lo,1))
