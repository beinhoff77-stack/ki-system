import geo
T = "geometrie.kreis"
D = "id.geometrie.deckungsgleich"
AB = "id.geometrie.abstand"
TOL_S = "Strecke aus einer Konstruktion in einem Schritt: ±2 mm (Zirkel und Geodreieck zusammen etwa 1 mm, Ablesen 1 mm); jedes Fehlbild liegt mindestens 3 mm daneben."
TOL_S3 = "Strecke aus einer Folgekonstruktion (Thaleskreis, Kreismittelpunkt aus zwei Linien): ±3 mm; jedes Fehlbild liegt deutlich daneben."
TOL_W3 = "Winkel in einem Dreieck aus einer Folgekonstruktion (Thaleskreis und Kreisbogen): ±3°; jedes Fehlbild liegt mindestens 5° daneben."

# ───────── thales ─────────
C_ = geo.kreise((0.0, 0.0), 5, (4.0, 0.0), 4)[0]
neu(T, "thales", "anwenden", HEFT(
    "Zeichne die Strecke [AB] = 8 cm und den Thaleskreis über [AB]. Der Punkt C liegt auf diesem Kreis, und es ist [AC] = 5 cm. Konstruiere C und miss [BC] (auf Millimeter genau, in cm).",
    "sqrt(64 - 25)", geo.ab(C_, (8.0, 0.0)), 1, 0.2, "cm",
    "Der Thaleskreis hat seinen Mittelpunkt in der Mitte von [AB].",
    "Zeichne [AB] = 8 cm, markiere die Mitte M und zeichne den Kreis um M mit Radius 4 cm. Der Bogen um A mit 5 cm schneidet ihn in C. Miss [BC]. Bei C ist ein rechter Winkel. "
    "Typische Zeichenfehler: den Thaleskreis um A statt um M gezeichnet; den Radius 8 cm statt 4 cm genommen.",
    [("8 - 5", "die Strecken einfach abgezogen statt konstruiert"), ("4", "den Radius des Thaleskreises statt [BC] gemessen")]),
    g="direkt", regel=D, heft=True, tol_grund=TOL_S)
C_ = geo.geraden((0.0, 0.0), geo.pol(1, 35), (9.0, 0.0), geo.pol(1, 125))
neu(T, "thales", "anwenden", HEFT(
    "Konstruiere ein rechtwinkliges Dreieck ABC mit dem rechten Winkel bei C, der Seite c = 9 cm und α = 35°. Miss die Seite a (auf Millimeter genau, in cm).",
    "9 * sin(35)", geo.ab(C_, (9.0, 0.0)), 1, 0.2, "cm", "Wo liegen alle Punkte C, bei denen [AB] unter einem rechten Winkel erscheint?",
    "Zeichne [AB] = 9 cm und den Thaleskreis über [AB] (Mittelpunkt in der Mitte, Radius 4,5 cm). Trage in A den Winkel 35° an; der freie Schenkel trifft den Thaleskreis in C. Miss [BC] = a. "
    "Typische Zeichenfehler: [AC] statt [BC] gemessen; 55° statt 35° angetragen (Winkel verwechselt).",
    [("9 * cos(35)", "[AC] statt [BC] gemessen (oder 55° statt 35° angetragen)")]),
    g="mehrschritt", regel=D, heft=True, tol_grund=TOL_S)
C_ = geo.kreise((4.5, 0.0), 4.5, (9.0, 0.0), 5)[0]
neu(T, "thales", "anwenden", HEFT(
    "Konstruiere ein rechtwinkliges Dreieck ABC mit dem rechten Winkel bei C, der Seite c = 9 cm und a = 5 cm. Miss den Winkel α bei A auf ganze Grad genau.",
    "asin(5 / 9)", geo.winkel((0.0, 0.0), (9.0, 0.0), C_), 0, 3, "°", "Zwei Linien legen C fest: der Thaleskreis und ein Kreis um B.",
    "Zeichne [AB] = 9 cm und den Thaleskreis über [AB]. Der Bogen um B mit 5 cm schneidet ihn in C. Miss den Winkel bei A zwischen [AB] und [AC]. "
    "Typische Zeichenfehler: den Bogen um A statt um B geschlagen (dann misst man den größeren Winkel); falsche Skala am Geodreieck.",
    [("90 - asin(5 / 9)", "den Bogen um A statt um B geschlagen (oder β statt α gemessen)"), ("180 - asin(5 / 9)", "am Geodreieck die äußere Skala abgelesen")]),
    g="pruefung", regel=D, heft=True, tol_grund=TOL_W3)
neu(T, "thales", "verfahren_waehlen", W(
    "Ein rechtwinkliges Dreieck soll die Seite [AB] = 7 cm haben und den rechten Winkel bei C. Auf welcher Linie liegt C?",
    "auf dem Kreis, dessen Durchmesser [AB] ist",
    [("auf der Mittelsenkrechten von [AB]", "das gilt nur für gleichschenklige Dreiecke"),
     ("auf dem Kreis um A mit Radius 7 cm", "der Radius des Thaleskreises ist die halbe Strecke, sein Mittelpunkt die Mitte"),
     ("auf einer Parallelen zu [AB]", "der Abstand ist nicht gegeben")],
    "Erinnere dich an den Satz des Thales.",
    "Nach dem Satz des Thales liegt jeder Punkt C mit rechtem Winkel bei C auf dem Kreis mit Durchmesser [AB] (Mittelpunkt in der Mitte von [AB], Radius 3,5 cm).",
    lambda: True), g="erkennen", regel=D)
neu(T, "thales", "verfahren_waehlen", W(
    "Ein rechtwinkliges Dreieck mit dem rechten Winkel bei C soll c = 8 cm und a = 5 cm haben. Die Schritte stehen durcheinander: "
    "(P) [AB] = 8 cm zeichnen. (Q) Die Mitte M von [AB] bestimmen. (R) Den Kreis um M durch A zeichnen. (S) Um B einen Bogen mit 5 cm schlagen; er schneidet den Kreis in C. Welche Reihenfolge ist richtig?",
    "P, Q, R, S",
    [("Q, P, R, S", "die Mitte einer Strecke bestimmen, die es noch nicht gibt"),
     ("P, R, Q, S", "den Kreis um M zeichnen, bevor M bekannt ist"),
     ("R, P, Q, S", "den Kreis zuerst zeichnen")],
    "Welcher Punkt wird in welchem Schritt gebraucht?",
    "Erst [AB] (P), dann ihre Mitte M (Q), dann der Thaleskreis um M (R). Der Bogen um B schneidet ihn in C (S).",
    lambda: True), g="mehrschritt", regel=D)
neu(T, "thales", "fehler_detektiv", FD(
    "Ein Kind konstruiert ein rechtwinkliges Dreieck mit dem rechten Winkel bei C, c = 6 cm und b = 4 cm.",
    [("Die Strecke [AB] = 6 cm zeichnen.", True, True),
     ("Den Thaleskreis zeichnen: einen Kreis um A mit Radius 3 cm.", False, True),
     ("Um A einen Bogen mit Radius 4 cm schlagen.", True, True),
     ("Der Schnittpunkt der beiden Kreise ist C.", True, True)],
    "Wo liegt der Mittelpunkt des Thaleskreises?",
    "Der Thaleskreis hat seinen Mittelpunkt in der Mitte von [AB], nicht in A. In Zeile 2 steht der falsche Mittelpunkt. Zwei Kreise um A schneiden sich übrigens gar nicht – Zeile 4 folgt nur aus dem Fehler."), g="fehler", regel=D)
neu(T, "thales", "fehler_detektiv", FD(
    "Ein Kind zeichnet ein Dreieck mit dem Satz des Thales.",
    [("Die Strecke [AB] = 7 cm zeichnen.", True, True),
     ("Den Kreis mit Durchmesser [AB] zeichnen.", True, True),
     ("Einen Punkt C auf dem Kreis wählen, aber nicht A oder B.", True, True),
     ("Im Dreieck ABC ist der Winkel bei A ein rechter Winkel.", False, True)],
    "Bei welcher Ecke liegt nach Thales der rechte Winkel?",
    "Nach dem Satz des Thales liegt der rechte Winkel bei C, dem Punkt auf dem Kreis, nicht bei A. Die Zeilen 1 bis 3 sind richtig; falsch ist Zeile 4."), g="fehler", regel=D)

# ───────── tangente ─────────
neu(T, "tangente", "anwenden", HEFT(
    "Zeichne einen Kreis um M mit Radius 2,5 cm und einen Punkt B auf dem Kreis. Konstruiere die Tangente in B. Trage auf der Tangente von B aus 5 cm ab: Das ist P. Miss [MP] (auf Millimeter genau, in cm).",
    "sqrt(2.5 ** 2 + 25)", geo.ab((0.0, 0.0), (2.5, 5.0)), 1, 0.2, "cm", "Die Tangente steht senkrecht auf dem Radius [MB].",
    "Zeichne den Kreis und den Radius [MB]. Errichte in B mit dem Geodreieck die Senkrechte zu [MB]: Das ist die Tangente. Trage 5 cm ab und miss [MP]. "
    "Typische Zeichenfehler: die Tangente schräg statt senkrecht zu [MB]; Radius und Strecke einfach addiert statt gemessen.",
    [("2.5 + 5", "Radius und Tangentenstück addiert statt gemessen")]),
    g="direkt", regel=AB, heft=True, tol_grund=TOL_S)
T1 = geo.kreise((0.0, 0.0), 3, (3.5, 0.0), 3.5)[0]
neu(T, "tangente", "anwenden", HEFT(
    "Zeichne einen Kreis um M mit Radius 3 cm und einen Punkt P, der 7 cm von M entfernt ist. Konstruiere mit dem Thaleskreis über [MP] eine Tangente von P an den Kreis; der Berührpunkt heißt T. Miss [PT] (auf Millimeter genau, in cm).",
    "sqrt(49 - 9)", geo.ab(T1, (7.0, 0.0)), 1, 0.3, "cm", "Im Berührpunkt T steht der Radius [MT] senkrecht auf der Tangente.",
    "Zeichne den Kreis und P. Bestimme die Mitte von [MP] und zeichne den Thaleskreis über [MP] (Radius 3,5 cm). Er schneidet den Kreis in T. Miss [PT]. "
    "Typische Zeichenfehler: Thaleskreis um P statt um die Mitte von [MP]; den Abstand von P zum Kreis (auf [MP]) statt [PT] gemessen.",
    [("7 - 3", "den kürzesten Abstand von P zum Kreis statt der Tangentenstrecke gemessen"), ("3.5", "den Radius des Thaleskreises statt [PT] gemessen")]),
    g="mehrschritt", regel=AB, heft=True, tol_grund=TOL_S3)
T2 = geo.kreise((0.0, 0.0), 3, (3.5, 0.0), 3.5)[1]
neu(T, "tangente", "anwenden", HEFT(
    "Zeichne einen Kreis um M mit Radius 3 cm und einen Punkt P, der 7 cm von M entfernt ist. Konstruiere beide Tangenten von P an den Kreis. Die Berührpunkte heißen T₁ und T₂. Miss [T₁T₂] (auf Millimeter genau, in cm).",
    "2 * 3 * sqrt(40) / 7", geo.ab(T1, T2), 1, 0.3, "cm", "Beide Berührpunkte liefert derselbe Hilfskreis.",
    "Thaleskreis über [MP] zeichnen: Er schneidet den Kreis in T₁ und T₂. Zeichne die Tangenten PT₁ und PT₂ und miss den Abstand der Berührpunkte. "
    "Typische Zeichenfehler: nur einen Berührpunkt konstruiert; den Durchmesser des Kreises statt [T₁T₂] gemessen.",
    [("sqrt(40)", "die Tangentenstrecke [PT₁] statt [T₁T₂] gemessen"), ("6", "den Durchmesser des Kreises statt [T₁T₂] gemessen")]),
    g="verknuepfen", regel=AB, heft=True, tol_grund=TOL_S3)
neu(T, "tangente", "verfahren_waehlen", W(
    "Du konstruierst die Tangente an einen Kreis um M im Punkt B des Kreises. Den Radius [MB] hast du schon gezeichnet. Was kommt als Nächstes?",
    "In B die Senkrechte zu [MB] zeichnen",
    [("In M die Senkrechte zu [MB] zeichnen", "Senkrechte im falschen Punkt"),
     ("Durch B die Parallele zu [MB] zeichnen", "parallel statt senkrecht"),
     ("Um B einen Kreis mit Radius [MB] schlagen", "dieser Kreis liefert keine Tangente")],
    "In welchem Punkt und in welchem Winkel berührt die Tangente den Kreis?",
    "Die Tangente berührt den Kreis in B und steht dort senkrecht auf dem Radius [MB]. Also wird in B die Senkrechte zu [MB] gezeichnet.",
    lambda: True), g="erkennen", regel=AB)
neu(T, "tangente", "verfahren_waehlen", W(
    "Die Schritte für die Tangenten von einem Punkt P außerhalb eines Kreises um M stehen durcheinander: "
    "(P) Die Mitte H von [MP] bestimmen. (Q) Den Kreis um H durch M zeichnen. (R) Die Schnittpunkte T₁ und T₂ dieses Kreises mit dem Kreis um M markieren. (S) Die Geraden PT₁ und PT₂ zeichnen. "
    "Welche Reihenfolge ist richtig?",
    "P, Q, R, S",
    [("Q, P, R, S", "den Kreis um H zeichnen, bevor H bekannt ist"),
     ("P, R, Q, S", "Schnittpunkte markieren, bevor der zweite Kreis da ist"),
     ("P, Q, S, R", "Tangenten zeichnen, bevor die Berührpunkte feststehen")],
    "Welcher Punkt entsteht in welchem Schritt?",
    "Erst die Mitte H (P), dann der Thaleskreis um H (Q), dann seine Schnittpunkte mit dem gegebenen Kreis (R), zuletzt die Tangenten durch P und T₁ bzw. T₂ (S).",
    lambda: True), g="mehrschritt", regel=AB)
neu(T, "tangente", "fehler_detektiv", FD(
    "Ein Kind will von einem Punkt P außerhalb eines Kreises um M die Tangenten konstruieren.",
    [("Es zeichnet den Kreis um P durch M.", False, True),
     ("Die Schnittpunkte dieses Kreises mit dem Kreis um M nennt es T₁ und T₂.", True, True),
     ("Die Geraden PT₁ und PT₂ sind die Tangenten.", True, True)],
    "Welcher Hilfskreis liefert rechte Winkel in den Berührpunkten?",
    "Der Hilfskreis muss der Thaleskreis über [MP] sein (Mittelpunkt in der Mitte von [MP]); nur dann ist der Winkel bei T₁ und T₂ ein rechter. Der Fehler steckt in Zeile 1. Die Zeilen 2 und 3 sind die richtigen Schritte, liefern wegen Zeile 1 aber keine Tangenten."), g="fehler", regel=AB)
neu(T, "tangente", "fehler_detektiv", FD(
    "Ein Kind konstruiert die Tangente an einen Kreis um M im Punkt B des Kreises.",
    [("Es zeichnet den Radius [MB].", True, True),
     ("In B errichtet es die Senkrechte zu [MB].", True, True),
     ("Diese Gerade schneidet den Kreis in zwei Punkten.", False, True)],
    "Wie viele Punkte hat eine Tangente mit dem Kreis gemeinsam?",
    "Eine Tangente berührt den Kreis nur in einem Punkt, hier in B. Die Zeilen 1 und 2 sind richtig; falsch ist Zeile 3."), g="fehler", regel=AB)

# ───────── umkreis_inkreis ─────────
A_, B_, C_ = geo.sss(6, 7, 8)
neu(T, "umkreis_inkreis", "anwenden", HEFT(
    "Konstruiere das Dreieck ABC mit a = 6 cm, b = 7 cm und c = 8 cm und seinen Umkreis. Miss den Radius des Umkreises (auf Millimeter genau, in cm).",
    "6 * 7 * 8 / (4 * sqrt(10.5 * 4.5 * 3.5 * 2.5))", geo.umkreis(A_, B_, C_)[1], 1, 0.3, "cm", "Der Mittelpunkt des Umkreises ist von allen drei Ecken gleich weit entfernt.",
    "Konstruiere das Dreieck (SSS). Konstruiere die Mittelsenkrechten von zwei Seiten; ihr Schnittpunkt U ist der Umkreismittelpunkt. Miss [UA] = Radius. "
    "Typische Zeichenfehler: Winkelhalbierende statt Mittelsenkrechte (das gibt den Inkreis); Bögen mit verschiedenen Radien.",
    [("sqrt(10.5 * 4.5 * 3.5 * 2.5) / 10.5", "Winkelhalbierende statt Mittelsenkrechte konstruiert (Inkreisradius)")]),
    g="direkt", regel=AB, heft=True, tol_grund=TOL_S3)
A_, B_, C_ = geo.sss(5, 6, 7)
neu(T, "umkreis_inkreis", "anwenden", HEFT(
    "Konstruiere das Dreieck ABC mit a = 5 cm, b = 6 cm und c = 7 cm und seinen Inkreis. Miss den Radius des Inkreises (auf Millimeter genau, in cm).",
    "sqrt(9 * 4 * 3 * 2) / 9", geo.inkreis(A_, B_, C_)[1], 1, 0.3, "cm", "Der Mittelpunkt des Inkreises ist von allen drei Seiten gleich weit entfernt.",
    "Konstruiere das Dreieck. Konstruiere die Winkelhalbierenden von α und β; ihr Schnittpunkt W ist der Inkreismittelpunkt. Fälle das Lot von W auf eine Seite; seine Länge ist der Radius. "
    "Typische Zeichenfehler: Mittelsenkrechten statt Winkelhalbierenden (das gibt den Umkreis); den Abstand von W zu einer Ecke statt zur Seite gemessen.",
    [("5 * 6 * 7 / (4 * sqrt(9 * 4 * 3 * 2))", "Mittelsenkrechten statt Winkelhalbierenden konstruiert (Umkreisradius)")]),
    g="mehrschritt", regel=AB, heft=True, tol_grund=TOL_S3)
A_, B_ = (0.0, 0.0), (9.0, 0.0)
C_ = (9.0 - 6 * math.cos(math.radians(60)), 6 * math.sin(math.radians(60)))
neu(T, "umkreis_inkreis", "anwenden", HEFT(
    "Drei Bäume A, B und C stehen auf einer Wiese. Zeichne im Maßstab 1 : 1 000 (1 cm ≙ 10 m): [AB] = 9 cm, [BC] = 6 cm, und der Winkel bei B ist 60°. "
    "Ein Brunnen soll von allen drei Bäumen gleich weit entfernt sein. Konstruiere ihn und gib seine Entfernung von Baum A in ganzen Metern an.",
    "10 * sqrt(81 + 36 - 108 * cos(60)) / (2 * sin(60))", 10 * geo.umkreis(A_, B_, C_)[1], 0, 3, "m",
    "Gleich weit von drei Punkten: Welcher besondere Punkt des Dreiecks ist das?",
    "Zeichne [AB] = 9 cm, trage in B den Winkel 60° an und darauf 6 cm ab: C. Der Brunnen ist der Umkreismittelpunkt U: Schnittpunkt der Mittelsenkrechten von zwei Seiten. Miss [UA] in cm und rechne mit 10 m je cm um. "
    "Typische Zeichenfehler: den Inkreismittelpunkt (Winkelhalbierende) konstruiert; die Mitte der längsten Seite als Brunnen genommen.",
    [("10 * sqrt(81 + 36 - 108 * cos(60)) / 2", "die Mitte von [AC] als Brunnen genommen"),
     ("10 * 0.5 * 9 * 6 * sin(60) / ((9 + 6 + sqrt(81 + 36 - 108 * cos(60))) / 2)", "den Inkreismittelpunkt konstruiert und dessen Abstand zu den Seiten gemessen")]),
    g="transfer", regel=AB, heft=True, tol_grund="Länge im Maßstab 1 : 1 000 aus einer Folgekonstruktion: 3 mm in der Zeichnung sind 3 m.")
neu(T, "umkreis_inkreis", "verfahren_waehlen", W(
    "Du sollst den Mittelpunkt des Umkreises eines Dreiecks konstruieren. Was konstruierst du?",
    "die Mittelsenkrechten von zwei Seiten",
    [("die Winkelhalbierenden von zwei Winkeln", "das ergibt den Inkreismittelpunkt"),
     ("die Lote von zwei Ecken auf die Gegenseiten", "das ergibt den Höhenschnittpunkt"),
     ("die Verbindungen von zwei Ecken mit den Mitten der Gegenseiten", "das ergibt den Schwerpunkt")],
    "Der Umkreismittelpunkt ist von allen drei Ecken gleich weit entfernt.",
    "Punkte, die von A und B gleich weit entfernt sind, liegen auf der Mittelsenkrechten von [AB]; ebenso für [BC]. Der Schnittpunkt ist von allen drei Ecken gleich weit entfernt: der Umkreismittelpunkt.",
    lambda: True), g="erkennen", regel=AB)
neu(T, "umkreis_inkreis", "verfahren_waehlen", W(
    "Die Schritte für den Inkreis eines Dreiecks ABC stehen durcheinander: "
    "(P) Die Winkelhalbierenden von α und β konstruieren. (Q) Ihren Schnittpunkt W markieren. (R) Das Lot von W auf [AB] fällen; der Fußpunkt heißt F. (S) Den Kreis um W durch F zeichnen. Welche Reihenfolge ist richtig?",
    "P, Q, R, S",
    [("P, Q, S, R", "den Kreis zeichnen, bevor der Radius bekannt ist"),
     ("P, R, Q, S", "das Lot von W fällen, bevor W feststeht"),
     ("Q, P, R, S", "W markieren, bevor die Winkelhalbierenden da sind")],
    "Was braucht man für den Radius des Inkreises?",
    "Erst die Winkelhalbierenden (P), dann ihr Schnittpunkt W (Q). Der Radius ist der Abstand von W zu einer Seite: das Lot (R). Erst dann kann man den Kreis zeichnen (S).",
    lambda: True), g="mehrschritt", regel=AB)
neu(T, "umkreis_inkreis", "fehler_detektiv", FD(
    "Ein Kind konstruiert den Umkreis eines Dreiecks ABC.",
    [("Es konstruiert die Mittelsenkrechten von [AB] und [BC].", True, True),
     ("Ihren Schnittpunkt nennt es U.", True, True),
     ("Es zeichnet den Kreis um U mit dem Abstand von U zur Seite [AB] als Radius.", False, True)],
    "Durch welche Punkte soll der Umkreis gehen?",
    "Der Umkreis geht durch die drei Ecken. Sein Radius ist [UA], nicht der Abstand von U zur Seite. Der Fehler steckt in Zeile 3."), g="fehler", regel=AB)
neu(T, "umkreis_inkreis", "fehler_detektiv", FD(
    "Ein Kind will den Inkreis eines Dreiecks ABC konstruieren.",
    [("Es konstruiert die Mittelsenkrechten von [AB] und [AC].", False, True),
     ("Ihren Schnittpunkt nimmt es als Mittelpunkt.", True, True),
     ("Es fällt von diesem Punkt das Lot auf [AB] und zeichnet den Kreis durch den Lotfußpunkt.", True, True)],
    "Welche Linien führen zu einem Punkt, der von allen Seiten gleich weit entfernt ist?",
    "Für den Inkreis braucht man die Winkelhalbierenden, nicht die Mittelsenkrechten (die führen zum Umkreismittelpunkt). Der Fehler steckt in Zeile 1; die Zeilen 2 und 3 folgen daraus."), g="fehler", regel=AB)
