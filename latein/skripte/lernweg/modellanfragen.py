# Modell-Anfragen (nur freie Uebersetzungen A12/A13), ohne Variantenliste, mit Zwischenspeicher. python3 -I
def anfragen(saetze,fehler,zweit=1.0):
    return saetze*(1+fehler*zweit)
print('--- L1-L3 je Kind ---')
# Empfehlung: Transfer 2 freie Saetze, Wdh nach 7 und 28 Tagen je 1 neuer freier Satz
for name,erst,fe_e,wdh,fe_w in [('A ohne Modell',0,0,0,0),('B Empfehlung: 2 Transfer + 2 Wdh',2,0.4,2,0.15),('C Transfer 4 + 4 Satzlehre-Ziele je 1 + 2 Wdh',8,0.4,2,0.15),('D alle 6 uebersetzen-Ziele je 2 + Transfer 4 + 4 Wdh',16,0.4,4,0.15)]:
    a=anfragen(erst,fe_e)+anfragen(wdh,fe_w)
    print('%-55s je Kind %.1f, beide Kinder %.1f, mit Zwischenspeicher (Treffer 10-30 %% bei Kind 2) %.1f-%.1f'%(name,a,2*a,a+a*0.7,a+a*0.9))
print('--- Gesamtstoff je Kind (Lerntage 340 = 68 Wochen x 5) ---')
Tage=340
for name,s in [('A sparsam: Textprobe alle 4 Lektionen (17 x 4 Saetze) + 1 Wdh-Satz je Probesatz',17*4+17*4),
               ('B mittel: 60 Konstruktions-Schritte x 2 + 17 Textproben x 8',60*2+17*8),
               ('C hoch (alte Regel 1.6): 92 x 5 + Textproben 140',92*5+140)]:
    for fe in (0.2,0.4):
        a=anfragen(s,fe)
        print('%-85s Fehlerquote %.0f%%: %d Saetze, %d Anfragen/Kind, %.1f je Lerntag, ohne Cache; Cache -10..-30%% bei Kind 2'%(name,fe*100,s,a,a/Tage))
print('Kosten/Anfrage ca. 0.0001 USD (Fakt, alter Entwurf); 840 Anfragen =',840*0.0001,'USD')
