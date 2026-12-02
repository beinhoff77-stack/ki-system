import geo
T = "abbildungen.kongruenz"
AB = "id.geometrie.abstand"
TOL_S = "Strecke aus einer Konstruktion in einem Schritt: ±2 mm (Zirkel und Geodreieck zusammen etwa 1 mm, Ablesen 1 mm); jedes Fehlbild liegt mindestens 3 mm daneben."
TOL_S3 = "Strecke aus einer Folgekonstruktion (mehrere konstruierte Linien geschnitten): ±3 mm; jedes Fehlbild liegt deutlich daneben."

# ───────── mittelsenkrechte (mit Lot) ─────────
A_, B_, C_ = geo.sss(4, 8, 10)
neu(T, "mittelsenkrechte", "anwenden", HEFT(
    "Konstruiere das Dreieck ABC mit a = 4 cm, b = 8 cm und c = 10 cm. Fälle das Lot von C auf [AB] und miss seine Länge auf Millimeter genau (in cm).",
    "2 * sqrt(11 * 7 * 3 * 1) / 10", geo.lot(C_, A_, B_), 1, 0.2, "cm",
    "Das Lot steht senkrecht auf [AB]. Lege das Geodreieck mit der Mittellinie auf [AB].",
    "Zeichne [AB] = 10 cm, Bögen um A mit 8 cm und um B mit 4 cm; der Schnittpunkt ist C. Lege das Geodreieck mit der Mittellinie auf [AB] und schiebe es, bis die Kante durch C geht. Zeichne das Lot und miss es von C bis [AB]. "
    "Typische Zeichenfehler: C mit der Mitte von [AB] verbunden statt senkrecht gelotet; die Radien vertauscht (das ändert die Länge des Lots nicht, wohl aber die Lage).",
    [("0.5 * sqrt(2 * 64 + 2 * 16 - 100)", "C mit der Mitte von [AB] verbunden statt das Lot gefällt")]),
    g="direkt", regel=AB, heft=True, tol_grund=TOL_S)
A_, B_ = (0.0, 0.0), (8.0, 0.0)
C_ = geo.pol(6, 70)
S_ = geo.geraden((4.0, 0.0), (0.0, 1.0), B_, (C_[0] - 8.0, C_[1]))
neu(T, "mittelsenkrechte", "anwenden", HEFT(
    "Konstruiere das Dreieck ABC mit c = 8 cm, α = 70° und b = 6 cm. Konstruiere die Mittelsenkrechte von [AB]; sie schneidet [BC] im Punkt S. Miss die Strecke [AS] auf Millimeter genau (in cm).",
    "sqrt(16 + (4 * 6 * sin(70) / (8 - 6 * cos(70))) ** 2)", geo.ab(A_, S_), 1, 0.3, "cm",
    "Erst das Dreieck, dann die Mittelsenkrechte mit Zirkel: Bögen um A und B mit gleichem Radius.",
    "Zeichne [AB] = 8 cm, trage in A 70° an und darauf 6 cm ab: C. Schlage um A und B Bögen mit gleichem Radius (mehr als 4 cm); die Gerade durch ihre Schnittpunkte ist die Mittelsenkrechte. Sie trifft [BC] in S. Miss [AS] – zur Probe auch [BS]: Beide sind gleich lang. "
    "Typische Zeichenfehler: Bögen mit verschiedenen Radien (dann ist die Gerade nicht die Mittelsenkrechte); den Abstand von S zur Mitte von [AB] statt [AS] gemessen.",
    [("4 * 6 * sin(70) / (8 - 6 * cos(70))", "den Abstand von S zur Mitte von [AB] statt [AS] gemessen")]),
    g="mehrschritt", regel=AB, heft=True, tol_grund=TOL_S3)
H_ = geo.geraden((0.0, 0.0), geo.pol(1, 50), (3.0, 0.0), (0.0, 1.0))
neu(T, "mittelsenkrechte", "anwenden", HEFT(
    "Zeichne zwei Häuser A und B im Abstand von 6 cm in dein Heft. Eine gerade Straße beginnt bei A und bildet mit [AB] einen Winkel von 50°. "
    "Auf der Straße soll eine Haltestelle H stehen, die von beiden Häusern gleich weit entfernt ist. Konstruiere H und miss [AH] in deinem Heft (in cm, auf Millimeter genau).",
    "3 / cos(50)", geo.ab((0.0, 0.0), H_), 1, 0.2, "cm",
    "Wo liegen alle Punkte, die von A und B gleich weit entfernt sind?",
    "Zeichne [AB] = 6 cm und die Straße als Halbgerade von A unter 50°. Alle Punkte gleich weit von A und B liegen auf der Mittelsenkrechten von [AB]. Ihr Schnittpunkt mit der Straße ist H. Miss [AH]. "
    "Typische Zeichenfehler: den Winkel zur Senkrechten statt zu [AB] angetragen; nur bis zur Mitte von [AB] gemessen.",
    [("3 / sin(50)", "den Winkel von 50° zur Senkrechten statt zu [AB] angetragen"), ("3", "nur bis zur Mitte von [AB] gemessen")]),
    g="transfer", regel=AB, heft=True, tol_grund=TOL_S)
neu(T, "mittelsenkrechte", "verfahren_waehlen", W(
    "Du sollst mit Zirkel und Lineal die Mittelsenkrechte der Strecke [AB] = 7 cm konstruieren. Welcher Schritt kommt zuerst?",
    "Um A und um B Kreisbögen mit gleichem Radius schlagen, der größer als 3,5 cm ist",
    [("Um A und um B Kreisbögen mit Radius 3 cm schlagen", "zu kleiner Radius: die Bögen schneiden sich nicht"),
     ("Um A einen Bogen mit 4 cm und um B einen mit 5 cm schlagen", "verschiedene Radien"),
     ("Einen Kreis um A mit Radius 7 cm schlagen", "das hilft für die Mitte nicht")],
    "Die Bögen müssen sich zweimal schneiden, und beide Schnittpunkte sollen von A und B gleich weit weg sein.",
    "Gleich große Bögen um A und B schneiden sich in zwei Punkten, die von A und B gleich weit entfernt sind. Das klappt nur, wenn der Radius größer als die halbe Strecke (3,5 cm) ist. Die Gerade durch beide Schnittpunkte ist die Mittelsenkrechte.",
    lambda: 3 < 3.5), g="erkennen", regel=AB)
neu(T, "mittelsenkrechte", "verfahren_waehlen", W(
    "Du fällst mit Zirkel und Lineal das Lot vom Punkt P auf die Gerade g. Die Schritte stehen durcheinander: "
    "(P) Einen Kreis um P schlagen, der g in zwei Punkten schneidet. (Q) Die beiden Schnittpunkte S₁ und S₂ nennen. (R) Um S₁ und S₂ Kreisbögen mit gleichem Radius schlagen. (S) Die Gerade durch P und den Schnittpunkt dieser Bögen zeichnen. "
    "Welche Reihenfolge ist richtig?",
    "P, Q, R, S",
    [("R, P, Q, S", "Bögen um S₁ und S₂ schlagen, bevor es diese Punkte gibt"),
     ("P, Q, S, R", "die Gerade zeichnen, bevor ihr zweiter Punkt da ist"),
     ("Q, P, R, S", "Schnittpunkte benennen, bevor der Kreis gezeichnet ist")],
    "Jeder Schritt braucht Punkte, die vorher entstanden sind.",
    "Erst der Kreis um P (P), dann seine Schnittpunkte mit g (Q). Um sie gleich große Bögen (R); deren Schnittpunkt liegt mit P auf dem Lot (S).",
    lambda: True), g="mehrschritt", regel=AB)
neu(T, "mittelsenkrechte", "fehler_detektiv", FD(
    "Ein Kind konstruiert die Mittelsenkrechte der Strecke [AB] = 6 cm.",
    [("Um A einen Kreisbogen mit Radius 4 cm schlagen.", True, True),
     ("Um B einen Kreisbogen mit Radius 5 cm schlagen.", False, True),
     ("Die Gerade durch die beiden Schnittpunkte der Bögen ist die Mittelsenkrechte.", True, True)],
    "Was muss für beide Bögen gleich sein?",
    "Beide Bögen brauchen denselben Radius, sonst sind ihre Schnittpunkte nicht gleich weit von A und B entfernt. In Zeile 2 ist der Radius 5 cm statt 4 cm. Zeile 3 ist der richtige Schritt, liefert wegen Zeile 2 aber nicht die Mittelsenkrechte."), g="fehler", regel=AB)
neu(T, "mittelsenkrechte", "fehler_detektiv", FD(
    "Ein Kind bestimmt den Abstand des Punkts P von der Geraden g.",
    [("Es fällt das Lot von P auf g.", True, True),
     ("Den Schnittpunkt des Lots mit g nennt es F.", True, True),
     ("Es misst die Strecke von P zu einem anderen Punkt Q auf g.", False, True),
     ("Diese Länge schreibt es als Abstand auf.", True, True)],
    "Welche Strecke ist der kürzeste Weg von P zur Geraden?",
    "Der Abstand ist die Länge des Lots [PF], also der kürzeste Weg. In Zeile 3 misst das Kind zu einem anderen Punkt Q; diese Strecke ist länger. Zeile 4 schreibt nur das Ergebnis aus Zeile 3 auf."), g="fehler", regel=AB)

# ───────── winkelhalbierende ─────────
P_ = geo.pol(6, 35)
neu(T, "winkelhalbierende", "anwenden", HEFT(
    "Zeichne einen Winkel von 70° mit dem Scheitel S und konstruiere seine Winkelhalbierende w. Trage auf w von S aus 6 cm ab: Das ist der Punkt P. Miss den Abstand von P zu einem Schenkel (auf Millimeter genau, in cm).",
    "6 * sin(35)", geo.lot(P_, (0.0, 0.0), (1.0, 0.0)), 1, 0.2, "cm",
    "Der Abstand zu einem Schenkel wird senkrecht gemessen.",
    "Zeichne den Winkel 70°. Schlage um S einen Bogen, der beide Schenkel schneidet, und um diese beiden Schnittpunkte gleich große Bögen; die Halbgerade von S durch deren Schnittpunkt ist w. Trage 6 cm ab und fälle das Lot von P auf einen Schenkel. "
    "Typische Zeichenfehler: schräg statt senkrecht gemessen; auf dem Schenkel von S bis zum Lotfußpunkt gemessen.",
    [("6 * cos(35)", "auf dem Schenkel von S bis zum Lotfußpunkt gemessen"), ("6 * sin(70)", "die Winkelhalbierende vergessen und P auf einem Schenkel abgetragen")]),
    g="direkt", regel=AB, heft=True, tol_grund=TOL_S)
A_, B_, C_ = geo.sss(5, 4, 7)
D_ = geo.geraden(A_, ((B_[0] - A_[0]) / 7 + (C_[0] - A_[0]) / 4, (B_[1] - A_[1]) / 7 + (C_[1] - A_[1]) / 4), B_, (C_[0] - B_[0], C_[1] - B_[1]))
neu(T, "winkelhalbierende", "anwenden", HEFT(
    "Konstruiere das Dreieck ABC mit a = 5 cm, b = 4 cm und c = 7 cm. Die Winkelhalbierende von α schneidet die Seite [BC] im Punkt D. Konstruiere D und miss [BD] (auf Millimeter genau, in cm).",
    "5 * 7 / (4 + 7)", geo.ab(B_, D_), 1, 0.3, "cm", "Erst das Dreieck, dann die Winkelhalbierende im Punkt A.",
    "Zeichne [AB] = 7 cm, Bögen um A mit 4 cm und um B mit 5 cm: C. Konstruiere in A die Winkelhalbierende; sie trifft [BC] in D. Miss [BD]. "
    "Typische Zeichenfehler: D in die Mitte von [BC] gelegt; von C statt von B aus gemessen.",
    [("5 / 2", "D in die Mitte von [BC] gelegt (Seitenmitte statt Winkelhalbierende)"), ("5 * 4 / (4 + 7)", "[CD] statt [BD] gemessen")]),
    g="mehrschritt", regel=AB, heft=True, tol_grund=TOL_S3)
L_ = geo.pol(2.5 / math.sin(math.radians(25)), 25)
neu(T, "winkelhalbierende", "anwenden", HEFT(
    "Zwei gerade Wege treffen sich im Punkt S unter einem Winkel von 50°. Zwischen den Wegen soll eine Laterne L stehen, die von beiden Wegen gleich weit entfernt ist. Zeichne im Heft so, dass L von jedem Weg 2,5 cm entfernt ist. "
    "Konstruiere L und miss [SL] (auf Millimeter genau, in cm).",
    "2.5 / sin(25)", geo.ab((0.0, 0.0), L_), 1, 0.3, "cm",
    "Zwei Bedingungen: gleich weit von beiden Wegen – und 2,5 cm von einem Weg entfernt. Wo liegen jeweils alle passenden Punkte?",
    "Gleich weit von beiden Wegen: die Winkelhalbierende. 2,5 cm von einem Weg: die Parallele zu diesem Weg im Abstand 2,5 cm (zwischen den Wegen). Ihr Schnittpunkt ist L. Miss [SL]. "
    "Typische Zeichenfehler: die Parallele nicht senkrecht abgemessen; den ganzen Winkel statt des halben verwendet.",
    [("2.5 / sin(50)", "mit dem ganzen Winkel statt der Winkelhalbierenden gearbeitet"), ("2.5 / tan(25)", "von S nur bis zum Lotfußpunkt auf dem Weg gemessen")]),
    g="transfer", regel=AB, heft=True, tol_grund=TOL_S3)
neu(T, "winkelhalbierende", "verfahren_waehlen", W(
    "Du sollst mit Zirkel und Lineal die Winkelhalbierende eines Winkels mit Scheitel S konstruieren. Welcher Schritt kommt zuerst?",
    "Um S einen Kreisbogen schlagen, der beide Schenkel schneidet",
    [("Durch S eine Senkrechte zu einem Schenkel zeichnen", "die Senkrechte halbiert den Winkel nicht"),
     ("Um einen beliebigen Punkt eines Schenkels einen Kreis schlagen", "die Punkte auf beiden Schenkeln müssen gleich weit von S entfernt sein"),
     ("Die beiden Schenkel verlängern, bis sie sich schneiden", "die Schenkel schneiden sich schon im Scheitel")],
    "Du brauchst auf beiden Schenkeln je einen Punkt, der gleich weit von S entfernt ist.",
    "Ein Bogen um S liefert auf beiden Schenkeln Punkte mit gleichem Abstand zu S. Um diese Punkte schlägt man dann gleich große Bögen; die Halbgerade von S durch deren Schnittpunkt halbiert den Winkel.",
    lambda: True), g="erkennen", regel=AB)
neu(T, "winkelhalbierende", "verfahren_waehlen", W(
    "Die Schritte für die Winkelhalbierende stehen durcheinander: "
    "(P) Um S einen Bogen schlagen; er schneidet die Schenkel in P₁ und P₂. (Q) Um P₁ und P₂ Kreisbögen mit gleichem Radius schlagen. (R) Den Schnittpunkt W dieser Bögen markieren. (S) Die Halbgerade von S durch W zeichnen. "
    "Welche Reihenfolge ist richtig?",
    "P, Q, R, S",
    [("Q, P, R, S", "Bögen um P₁ und P₂ schlagen, bevor es diese Punkte gibt"),
     ("P, R, Q, S", "W markieren, bevor die Bögen gezeichnet sind"),
     ("P, Q, S, R", "die Halbgerade zeichnen, bevor W feststeht")],
    "Welcher Punkt entsteht in welchem Schritt?",
    "P₁ und P₂ entstehen im ersten Schritt (P), die Bögen um sie im zweiten (Q), deren Schnittpunkt W im dritten (R). Erst dann kann man die Halbgerade von S durch W zeichnen (S).",
    lambda: True), g="mehrschritt", regel=AB)
neu(T, "winkelhalbierende", "fehler_detektiv", FD(
    "Ein Kind konstruiert die Winkelhalbierende eines Winkels von 80° mit dem Scheitel S.",
    [("Um S einen Kreisbogen schlagen; er schneidet die Schenkel in P und Q.", True, True),
     ("Um P einen Bogen mit Radius 3 cm und um Q einen Bogen mit Radius 4 cm schlagen.", False, True),
     ("Die Halbgerade von S durch den Schnittpunkt dieser Bögen ist die Winkelhalbierende.", True, True)],
    "Was muss für die Bögen um P und um Q gleich sein?",
    "Die Bögen um P und Q müssen denselben Radius haben, sonst liegt ihr Schnittpunkt nicht auf der Winkelhalbierenden. Der Fehler steckt in Zeile 2; Zeile 3 ist der richtige Schritt, liefert wegen Zeile 2 aber eine schiefe Halbgerade."), g="fehler", regel=AB)
neu(T, "winkelhalbierende", "fehler_detektiv", FD(
    "Gesucht ist ein Punkt im Inneren eines Winkels, der von beiden Schenkeln gleich weit entfernt ist, und zwar 2 cm. Ein Kind geht so vor:",
    [("Die Winkelhalbierende w des Winkels konstruieren.", True, True),
     ("Die Parallele zu einem Schenkel im Abstand 2 cm zeichnen, im Inneren des Winkels.", True, True),
     ("Der Schnittpunkt dieser Parallelen mit w ist der gesuchte Punkt.", True, True),
     ("Er ist 2 cm vom Scheitel S entfernt.", False, True)],
    "2 cm von wem? Vom Schenkel oder vom Scheitel?",
    "Der Punkt ist 2 cm von jedem Schenkel entfernt, senkrecht gemessen. Bis zum Scheitel S ist es weiter. Die Zeilen 1 bis 3 sind richtig; falsch ist die Aussage in Zeile 4."), g="fehler", regel=AB)
