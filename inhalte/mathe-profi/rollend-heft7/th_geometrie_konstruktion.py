import geo
T = "geometrie.konstruktion"
D = "id.geometrie.deckungsgleich"
WI = "id.geometrie.winkel"
TOL_S = "Strecke aus einer Konstruktion in einem Schritt: ±2 mm (Zirkel und Geodreieck zusammen etwa 1 mm, Ablesen 1 mm); jedes Fehlbild liegt mindestens 3 mm daneben."
TOL_S3 = "Strecke aus einer Folgekonstruktion (mehrere Linien geschnitten): ±3 mm; jedes Fehlbild liegt deutlich daneben."
TOL_W = "Winkel im selbst konstruierten Dreieck: ±2° (Geodreieck 1°, Konstruktion etwa 1°); jedes Fehlbild liegt mindestens 3° daneben."
TOL_M = "Länge im Maßstab 1 : 1 000 (1 cm ≙ 10 m): 2 mm in der Zeichnung sind 2 m."
PLAN = "Zeichne zuerst eine Planfigur und markiere darin die gegebenen Stücke."

# ───────── gleichschenklig ─────────
A_, B_, C_ = geo.sss(7, 7, 10)
neu(T, "gleichschenklig", "anwenden", HEFT(
    "Konstruiere ein gleichschenkliges Dreieck ABC mit der Basis [AB] = 10 cm und den Schenkeln [AC] = [BC] = 7 cm. Miss den Basiswinkel bei A auf ganze Grad genau.",
    "acos(5 / 7)", geo.winkel(A_, B_, C_), 0, 2, "°", PLAN,
    "Zeichne [AB] = 10 cm. Schlage um A und um B je einen Kreisbogen mit Radius 7 cm; der Schnittpunkt ist C. Lege das Geodreieck mit dem Nullpunkt auf A und der Grundlinie auf [AB] und lies den Winkel zu [AC] ab. "
    "Typische Zeichenfehler: Zirkelspanne verrutscht (dann ist das Dreieck nicht gleichschenklig); am Geodreieck die falsche Skala abgelesen (stumpfer statt spitzer Wert); den Winkel an der Spitze C statt bei A gemessen.",
    [("180 - acos(5 / 7)", "am Geodreieck die äußere statt der inneren Skala abgelesen"), ("180 - 2 * acos(5 / 7)", "den Winkel an der Spitze C statt den Basiswinkel gemessen")]),
    g="direkt", regel=WI, heft=True, tol_grund=TOL_W)
A_, B_ = (0.0, 0.0), (7.0, 0.0)
C_ = geo.geraden(A_, (math.cos(math.radians(40)), math.sin(math.radians(40))), B_, (-math.cos(math.radians(40)), math.sin(math.radians(40))))
neu(T, "gleichschenklig", "anwenden", HEFT(
    "Konstruiere ein gleichschenkliges Dreieck ABC mit der Basis [AB] = 7 cm und den Basiswinkeln 40°. Miss die Länge eines Schenkels auf Millimeter genau und gib sie in cm an.",
    "3.5 / cos(40)", geo.ab(A_, C_), 1, 0.2, "cm", PLAN,
    "Zeichne [AB] = 7 cm. Trage in A und in B je 40° an [AB] an, beide Winkel auf derselben Seite. Die freien Schenkel schneiden sich in C. Miss [AC]. "
    "Typische Zeichenfehler: 50° statt 40° angetragen (falsche Skala des Geodreiecks); einen Winkel unten statt oben angetragen (die Schenkel treffen sich nicht); die Höhe statt des Schenkels gemessen.",
    [("3.5 / cos(50)", "50° statt 40° angetragen (falsche Skala)"), ("3.5 * tan(40)", "die Höhe von C auf [AB] statt des Schenkels gemessen")]),
    g="mehrschritt", regel=WI, heft=True, tol_grund=TOL_S)
C_ = (0.0, 0.0)
A_, B_ = geo.pol(5.5, 215), geo.pol(5.5, 325)
neu(T, "gleichschenklig", "anwenden", HEFT(
    "Ein Hausgiebel ist ein gleichschenkliges Dreieck: Die beiden Dachkanten sind je 5,5 m lang und schließen am First einen Winkel von 110° ein. "
    "Zeichne den Giebel so, dass 1 cm in der Zeichnung 1 m in Wirklichkeit ist. Wie breit ist der Giebel unten? Miss und gib die Breite in m an.",
    "2 * 5.5 * sin(55)", geo.ab(A_, B_), 1, 0.2, "m", "Beginne an der Spitze: Dort kennst du den Winkel und beide Seiten.",
    "Zeichne den Winkel von 110° mit Scheitel C (First). Trage auf beiden Schenkeln 5,5 cm ab: Das sind A und B. Miss [AB] in cm; 1 cm ist 1 m. "
    "Typische Zeichenfehler: 70° statt 110° angetragen (falsche Skala); die Höhe des Giebels statt der Breite gemessen.",
    [("2 * 5.5 * sin(35)", "70° statt 110° angetragen (falsche Skala des Geodreiecks)"), ("5.5 * cos(55)", "die Höhe des Giebels statt der Breite gemessen")]),
    g="transfer", regel=WI, heft=True, tol_grund=TOL_S + " Maßstab 1 cm ≙ 1 m: 2 mm sind 0,2 m.")
neu(T, "gleichschenklig", "verfahren_waehlen", W(
    "Du konstruierst ein gleichschenkliges Dreieck ABC mit der Basis [AB] = 6 cm und den Schenkeln [AC] = [BC] = 4 cm. Die Strecke [AB] ist schon gezeichnet. Welcher Schritt kommt als Nächstes?",
    "Um A und um B je einen Kreisbogen mit Radius 4 cm schlagen",
    [("Um A einen Kreisbogen mit Radius 6 cm schlagen", "Basis und Schenkel verwechselt"),
     ("Im Mittelpunkt von [AB] senkrecht 4 cm nach oben abtragen", "Schenkellänge als Höhe verwendet"),
     ("In A einen Winkel von 60° antragen", "Winkel geraten, er ist nicht gegeben")],
    "Welche Punkte sind 4 cm von A und 4 cm von B entfernt?",
    "C ist 4 cm von A und 4 cm von B entfernt. Alle Punkte mit 4 cm Abstand von A liegen auf dem Kreis um A mit Radius 4 cm, ebenso für B. Der Schnittpunkt der beiden Bögen ist C. "
    "Die Höhe ist nicht 4 cm (sie ist kürzer als der Schenkel), und ein Winkel ist nicht gegeben.",
    lambda: True), g="erkennen", regel=WI)
neu(T, "gleichschenklig", "verfahren_waehlen", W(
    "Ein gleichschenkliges Dreieck soll die Basis [AB] = 7 cm und die Basiswinkel 40° haben. Die Schritte stehen durcheinander: "
    "(P) In A einen Winkel von 40° an [AB] antragen. (Q) Die Strecke [AB] = 7 cm zeichnen. (R) In B einen Winkel von 40° an [BA] antragen, auf derselben Seite. (S) Der Schnittpunkt der freien Schenkel ist C. "
    "Welche Reihenfolge ist richtig?",
    "Q, P, R, S",
    [("P, Q, R, S", "einen Winkel an eine Strecke antragen, die es noch nicht gibt"),
     ("Q, P, S, R", "C festlegen, bevor der zweite Schenkel gezeichnet ist"),
     ("Q, S, P, R", "C vor beiden Winkeln festlegen")],
    "Was brauchst du, bevor du einen Winkel an [AB] antragen kannst?",
    "Zuerst die Basis (Q), dann die beiden Winkel an ihren Enden (P und R), zuletzt der Schnittpunkt (S). Ein Winkel braucht die Strecke, an die er angetragen wird; C entsteht erst, wenn beide freien Schenkel da sind.",
    lambda: True), g="mehrschritt", regel=WI)
neu(T, "gleichschenklig", "fehler_detektiv", FD(
    "Ein Kind konstruiert ein gleichschenkliges Dreieck mit der Basis [AB] = 8 cm und dem Winkel 50° an der Spitze C.",
    [("Basiswinkel berechnen: (180° − 50°) : 2 = 65°.", (180 - 50) / 2 == 65, True),
     ("Die Strecke [AB] = 8 cm zeichnen.", True, True),
     ("In A und in B je einen Winkel von 50° an [AB] antragen.", False, True),
     ("Der Schnittpunkt der freien Schenkel ist C.", True, True)],
    "Welcher Winkel liegt an der Basis, welcher an der Spitze?",
    "An die Basis gehören die Basiswinkel von 65°, die Zeile 1 richtig berechnet hat. In Zeile 3 werden 50° angetragen – das ist der Winkel an der Spitze. Dann hätte C einen Winkel von 80°. Zeile 4 ist als Schritt richtig, liefert aber wegen Zeile 3 ein falsches Dreieck."), g="fehler", regel=WI)
neu(T, "gleichschenklig", "fehler_detektiv", FD(
    "Ein Kind konstruiert ein gleichschenkliges Dreieck ABC mit der Basis [AB] = 6 cm und den Schenkeln [AC] = [BC] = 7 cm.",
    [("Die Strecke [AB] = 6 cm zeichnen.", True, True),
     ("Um A einen Kreisbogen mit Radius 6 cm schlagen.", False, True),
     ("Um B einen Kreisbogen mit Radius 7 cm schlagen.", True, True),
     ("Der Schnittpunkt der beiden Bögen ist C.", True, True)],
    "Wie weit soll C von A entfernt sein?",
    "C soll 7 cm von A entfernt sein, also gehört um A ein Bogen mit 7 cm. In Zeile 2 ist der Radius 6 cm – die Länge der Basis. Die Zeilen 3 und 4 sind richtige Schritte, das Dreieck wird wegen Zeile 2 aber nicht gleichschenklig."), g="fehler", regel=WI)

# ───────── kongruenzsatz ─────────
A_, B_, C_ = geo.sss(9, 8, 10)
neu(T, "kongruenzsatz", "anwenden", HEFT(
    "Konstruiere das Dreieck ABC mit a = 9 cm, b = 8 cm und c = 10 cm. Miss den Winkel γ bei C auf ganze Grad genau.",
    "acos((81 + 64 - 100) / 144)", geo.winkel(C_, A_, B_), 0, 2, "°", PLAN,
    "Zeichne [AB] = c = 10 cm. Schlage um A einen Bogen mit b = 8 cm und um B einen Bogen mit a = 9 cm; der Schnittpunkt ist C. Miss den Winkel zwischen [CA] und [CB]. "
    "Typische Zeichenfehler: Radien vertauscht (um A mit a statt b); falsche Skala am Geodreieck; den Winkel bei A statt bei C gemessen.",
    [("180 - acos((81 + 64 - 100) / 144)", "am Geodreieck die äußere statt der inneren Skala abgelesen"), ("acos((64 + 100 - 81) / 160)", "den Winkel bei A statt bei C gemessen")]),
    g="direkt", regel=D, heft=True, tol_grund=TOL_W)
A_, C_ = (0.0, 0.0), geo.pol(6, 35)
neu(T, "kongruenzsatz", "anwenden", HEFT(
    "Konstruiere das Dreieck ABC mit b = 6 cm, c = 8 cm und α = 35°. Miss die Seite a auf Millimeter genau und gib sie in cm an.",
    "sqrt(36 + 64 - 96 * cos(35))", geo.ab(C_, (8.0, 0.0)), 1, 0.2, "cm", PLAN,
    "Zeichne [AB] = c = 8 cm. Trage in A den Winkel α = 35° an. Trage auf dem freien Schenkel b = 6 cm ab: Das ist C. Miss [BC] = a. "
    "Typische Zeichenfehler: 145° statt 35° (falsche Skala); 53° statt 35° (Ziffern vertauscht); b vom falschen Punkt aus abgetragen.",
    [("sqrt(36 + 64 + 96 * cos(35))", "145° statt 35° angetragen (falsche Skala)"), ("sqrt(36 + 64 - 96 * cos(53))", "53° statt 35° angetragen (Ziffern vertauscht)")]),
    g="mehrschritt", regel=D, heft=True, tol_grund=TOL_S)
A_, B_ = (0.0, 0.0), (7.5, 0.0)
C_ = geo.geraden(A_, (math.cos(math.radians(48)), math.sin(math.radians(48))), B_, (-math.cos(math.radians(64)), math.sin(math.radians(64))))
neu(T, "kongruenzsatz", "anwenden", HEFT(
    "Zwei Messpunkte A und B liegen 75 m auseinander. Von A aus sieht man einen Turm C unter 48° gegen die Linie AB, von B aus unter 64°. "
    "Zeichne im Maßstab 1 : 1 000 (1 cm ≙ 10 m) und miss die Entfernung von A zum Turm. Gib sie in ganzen Metern an.",
    "75 * sin(64) / sin(68)", 10 * geo.ab(A_, C_), 0, 2, "m", "Welche Strecke kennst du, und welche Winkel liegen an ihren Enden? Rechne die 75 m zuerst in cm der Zeichnung um.",
    "75 m sind 7,5 cm. Zeichne [AB] = 7,5 cm, trage in A 48° und in B 64° an (auf derselben Seite). Der Schnittpunkt ist C. Miss [AC] in cm und rechne mit 10 m je cm um. "
    "Typische Zeichenfehler: die Winkel vertauscht (48° bei B, 64° bei A); 116° statt 64° (falsche Skala) – dann treffen sich die Schenkel erst weit außerhalb.",
    [("75 * sin(48) / sin(68)", "die Winkel an A und B vertauscht")]),
    g="pruefung", regel=D, heft=True, tol_grund=TOL_M)
neu(T, "kongruenzsatz", "verfahren_waehlen", W(
    "Du konstruierst das Dreieck ABC mit a = 5 cm, b = 6 cm und c = 7 cm. Die Strecke [AB] = 7 cm ist schon gezeichnet. Welcher Schritt kommt als Nächstes?",
    "Um A einen Bogen mit Radius 6 cm und um B einen Bogen mit Radius 5 cm schlagen",
    [("Um A einen Bogen mit Radius 7 cm schlagen", "die schon gezeichnete Seite noch einmal verwendet"),
     ("In A einen Winkel antragen und messen", "es ist kein Winkel gegeben"),
     ("Die Mittelsenkrechte von [AB] konstruieren", "das gilt nur für gleich lange Seiten")],
    "Welche Seite geht von A aus, welche von B aus?",
    "b = [AC] beginnt in A, a = [BC] beginnt in B. Also: Bogen um A mit 6 cm, Bogen um B mit 5 cm; der Schnittpunkt ist C (SSS).",
    lambda: True), g="erkennen", regel=D)
neu(T, "kongruenzsatz", "verfahren_waehlen", W(
    "Ein Dreieck soll c = 6 cm, α = 50° und b = 4 cm haben (SWS). Die Schritte stehen durcheinander: "
    "(P) Die Strecke [AB] = 6 cm zeichnen. (Q) In A den Winkel 50° an [AB] antragen. (R) Auf dem freien Schenkel 4 cm abtragen: Das ist C. (S) C mit B verbinden. Welche Reihenfolge ist richtig?",
    "P, Q, R, S",
    [("P, R, Q, S", "4 cm abtragen, bevor der Schenkel gezeichnet ist"),
     ("Q, P, R, S", "einen Winkel an eine Strecke antragen, die es noch nicht gibt"),
     ("P, Q, S, R", "C verbinden, bevor C festliegt")],
    "Jeder Schritt braucht etwas, das vorher gezeichnet wurde. Was braucht welcher Schritt?",
    "Die Strecke [AB] (P) braucht man für den Winkel in A (Q). Auf dessen freiem Schenkel liegt C (R). Erst dann kann man C mit B verbinden (S).",
    lambda: True), g="mehrschritt", regel=D)
neu(T, "kongruenzsatz", "fehler_detektiv", FD(
    "Ein Kind konstruiert ein Dreieck mit c = 6 cm, α = 40° und β = 70° (WSW).",
    [("Die Strecke [AB] = 6 cm zeichnen.", True, True),
     ("In A den Winkel 40° an [AB] antragen, nach oben.", True, True),
     ("In B den Winkel 70° an [BA] antragen, nach unten.", False, True),
     ("Der Schnittpunkt der beiden freien Schenkel ist C.", True, True)],
    "Auf welcher Seite von [AB] muss C liegen?",
    "Beide Winkel müssen auf derselben Seite von [AB] angetragen werden, sonst treffen sich die freien Schenkel nicht im gesuchten Punkt C. Der Fehler steckt in Zeile 3 (nach unten statt nach oben)."), g="fehler", regel=D)
neu(T, "kongruenzsatz", "fehler_detektiv", FD(
    "Gegeben sind a = 4 cm, c = 6 cm und α = 35°; der Winkel α liegt der Seite a gegenüber. Ein Kind überlegt vor dem Konstruieren:",
    [("Gegeben sind zwei Seiten und ein Winkel, der einer der beiden Seiten gegenüberliegt: Das ist der Fall SsW.", True, True),
     ("Der Winkel liegt der größeren der beiden Seiten gegenüber.", 4 > 6, True),
     ("Also ist das Dreieck nach SsW eindeutig festgelegt.", True, True)],
    "Welche der beiden Seiten ist die größere, und welcher liegt α gegenüber?",
    "α liegt a = 4 cm gegenüber, und 4 cm ist die kleinere Seite (c = 6 cm). Zeile 2 ist falsch. SsW gilt nur, wenn der Winkel der größeren Seite gegenüberliegt; hier gibt es zwei verschiedene Dreiecke. Zeile 3 folgt aus der falschen Zeile 2."), g="fehler", regel=D)

# ───────── konstruierbar ─────────
b_zweit = max(t for t in [x / 1000 for x in range(1, 20000)] if abs(math.hypot(t * 0.5 - 5, t * math.sin(math.radians(60))) - 7) < 0.002)
neu(T, "konstruierbar", "anwenden", HEFT(
    "Konstruiere das Dreieck ABC mit c = 5 cm, α = 60° und a = 6,6 cm. Miss die Seite b auf Millimeter genau und gib sie in cm an.",
    "(5 + sqrt(4 * 6.6 ** 2 - 75)) / 2", b_zweit, 1, 0.2, "cm", PLAN,
    "Zeichne [AB] = 5 cm und trage in A den Winkel 60° an. Schlage um B einen Kreisbogen mit a = 6,6 cm; er schneidet den freien Schenkel in C. Miss [AC] = b. "
    "Weil a = 6,6 cm länger als c = 5 cm ist, gibt es nur einen Schnittpunkt (SsW). "
    "Typische Zeichenfehler: den Bogen um A statt um B geschlagen; 120° statt 60° angetragen (falsche Skala).",
    [("6.6", "den Kreisbogen um A statt um B geschlagen"), ("(-5 + sqrt(4 * 6.6 ** 2 - 75)) / 2", "120° statt 60° angetragen (falsche Skala)")]),
    g="direkt", regel=D, heft=True, tol_grund=TOL_S)
A_, B_ = (0.0, 0.0), (7.0, 0.0)
sch = [geo.pol(t / 1000, 40) for t in range(1, 15000)]
cands = [p for p in sch if abs(geo.ab(p, B_) - 5) < 0.0015]
neu(T, "konstruierbar", "anwenden", HEFT(
    "Konstruiere ein Dreieck ABC mit c = 6 cm, α = 30° und a = 5 cm. Es gibt zwei verschiedene Dreiecke. Konstruiere beide, miss jeweils die Seite b und gib die längere der beiden an (in cm, auf Millimeter genau).",
    "6 * cos(30) + sqrt(25 - (6 * sin(30)) ** 2)", max(geo.ab(A_, p) for p in cands), 1, 0.2, "cm", PLAN,
    "Zeichne [AB] = 6 cm und trage in A den Winkel 30° an. Der Kreisbogen um B mit 5 cm schneidet den freien Schenkel zweimal: in C₁ und C₂. Miss [AC₁] und [AC₂] und nimm die längere Strecke. "
    "Typische Zeichenfehler: nur einen Schnittpunkt gesehen (dann hat man oft die kürzere Seite); den Bogen um A statt um B geschlagen.",
    [("6 * cos(30) - sqrt(25 - (6 * sin(30)) ** 2)", "nur den näheren Schnittpunkt genommen (kürzere Seite b)"), ("5", "den Kreisbogen um A statt um B geschlagen")]),
    g="mehrschritt", regel=D, heft=True, tol_grund=TOL_S)
neu(T, "konstruierbar", "anwenden", HEFT(
    "Zeichne [AB] = 6 cm und trage in A einen Winkel von 40° an. Miss den Abstand von B zum freien Schenkel (das Lot von B auf den Schenkel), auf Millimeter genau in cm. "
    "Ist eine Seite a kürzer als dieser Abstand, gibt es kein Dreieck mit c = 6 cm, α = 40° und dieser Seite a.",
    "6 * sin(40)", geo.lot((6.0, 0.0), (0.0, 0.0), geo.pol(1, 40)), 1, 0.2, "cm", "Der Abstand eines Punkts von einer Geraden wird senkrecht gemessen.",
    "Lege das Geodreieck mit der Mittellinie auf den freien Schenkel und schiebe es, bis die Kante durch B geht. Zeichne das Lot und miss es. Ist a kürzer, erreicht der Kreisbogen um B den Schenkel nicht. "
    "Typische Zeichenfehler: schräg statt senkrecht gemessen; die Strecke von A bis zum Lotfußpunkt gemessen.",
    [("6 * cos(40)", "die Strecke von A bis zum Lotfußpunkt statt des Lots gemessen"), ("6", "den Abstand von B zu A statt zum Schenkel gemessen")]),
    g="transfer", regel=D, heft=True, tol_grund=TOL_S)
neu(T, "konstruierbar", "verfahren_waehlen", W(
    "Gibt es ein Dreieck mit a = 3 cm, b = 4 cm und c = 8 cm? Du zeichnest [AB] = 8 cm. Woran erkennst du bei der Konstruktion, dass es keins gibt?",
    "Die Kreisbögen um A mit 4 cm und um B mit 3 cm schneiden sich nicht.",
    [("Die Winkelsumme wird größer als 180°.", "es ist gar kein Winkel gegeben"),
     ("Der Kreisbogen um A mit 4 cm geht durch B.", "der Bogen endet 4 cm vor B"),
     ("Die Mittelsenkrechte von [AB] trifft keinen der Bögen.", "die Mittelsenkrechte hilft hier nicht")],
    "Was passiert mit zwei Kreisbögen, deren Radien zusammen kürzer sind als [AB]?",
    "4 cm + 3 cm = 7 cm < 8 cm: Die beiden Bögen reichen nicht bis zueinander und schneiden sich nicht. Ohne Schnittpunkt gibt es keine Ecke C.",
    lambda: 3 + 4 < 8), g="erkennen", ohne="Dreiecksungleichung (zwei Seiten zusammen länger als die dritte): keine Regel des Katalogs trägt den Lösungsweg")
neu(T, "konstruierbar", "verfahren_waehlen", W(
    "Ein Dreieck soll c = 7 cm, α = 40° und a = 5 cm haben (der Winkel α liegt a gegenüber). Die Schritte stehen durcheinander: "
    "(P) Die Strecke [AB] = 7 cm zeichnen. (Q) In A den Winkel 40° an [AB] antragen. (R) Um B einen Kreisbogen mit Radius 5 cm schlagen. (S) Die Schnittpunkte des Bogens mit dem freien Schenkel sind C₁ und C₂. "
    "Welche Reihenfolge ist richtig?",
    "P, Q, R, S",
    [("Q, P, R, S", "einen Winkel an eine Strecke antragen, die es noch nicht gibt"),
     ("P, Q, S, R", "Schnittpunkte benennen, bevor der Bogen gezeichnet ist"),
     ("R, P, Q, S", "einen Bogen um B schlagen, bevor B gezeichnet ist")],
    "Jeder Schritt braucht etwas, das vorher gezeichnet wurde.",
    "Zuerst [AB] (P), dann der Winkel in A (Q) und der Bogen um B (R), zuletzt die Schnittpunkte (S). Weil a kürzer ist als c, schneidet der Bogen den Schenkel zweimal.",
    lambda: True), g="mehrschritt", regel=D)
neu(T, "konstruierbar", "fehler_detektiv", FD(
    "Ein Kind prüft durch Konstruieren, ob es ein Dreieck mit a = 4 cm, b = 5 cm und c = 10 cm gibt.",
    [("Die Strecke [AB] = 10 cm zeichnen.", True, True),
     ("Um A einen Kreisbogen mit 5 cm und um B einen Kreisbogen mit 4 cm schlagen.", True, True),
     ("Die Bögen schneiden sich in zwei Punkten.", 5 + 4 > 10, True),
     ("Also gibt es ein Dreieck oberhalb und eines unterhalb von [AB].", True, True)],
    "Reichen 5 cm und 4 cm zusammen über 10 cm?",
    "5 cm + 4 cm = 9 cm, weniger als 10 cm. Die Bögen schneiden sich nicht – Zeile 3 ist falsch. Es gibt kein Dreieck; Zeile 4 folgt nur aus dem Fehler."), g="fehler",
    ohne="Dreiecksungleichung (zwei Seiten zusammen länger als die dritte): keine Regel des Katalogs trägt den Lösungsweg")
neu(T, "konstruierbar", "fehler_detektiv", FD(
    "Ein Kind will ein Dreieck mit c = 5 cm, α = 110° und β = 80° konstruieren.",
    [("Die Strecke [AB] = 5 cm zeichnen.", True, True),
     ("In A den Winkel 110° und in B den Winkel 80° antragen, beide auf derselben Seite von [AB].", True, True),
     ("Die Winkel zusammen rechnen: 110° + 80° = 190°.", 110 + 80 == 190, True),
     ("Die freien Schenkel sind nur noch nicht lang genug; verlängert schneiden sie sich, also gibt es das Dreieck.", 110 + 80 < 180, True)],
    "Wie groß sind die beiden Winkel zusammen?",
    "Zwei Winkel eines Dreiecks müssen zusammen weniger als 180° haben. Bei 190° laufen die freien Schenkel auseinander und schneiden sich auch verlängert nie. Zeile 1 und 2 sind Zeichenschritte, Zeile 3 ist richtig gerechnet; falsch ist der Schluss in Zeile 4."), g="fehler", regel=D)

# ───────── planfigur ─────────
neu(T, "planfigur", "anwenden", HEFT(
    "Konstruiere das Dreieck ABC mit c = 6 cm, der Höhe h_c = 4 cm und α = 55°. Miss die Seite b auf Millimeter genau und gib sie in cm an.",
    "4 / sin(55)", geo.ab((0.0, 0.0), geo.geraden((0.0, 0.0), geo.pol(1, 55), (0.0, 4.0), (1.0, 0.0))), 1, 0.2, "cm",
    "Zeichne zuerst eine Planfigur. Wo liegen alle Punkte, die 4 cm von [AB] entfernt sind?",
    "Zeichne [AB] = 6 cm und die Parallele zu [AB] im Abstand 4 cm. Trage in A den Winkel 55° an; der freie Schenkel schneidet die Parallele in C. Miss [AC] = b. "
    "Typische Zeichenfehler: die Parallele nicht senkrecht gemessen (Abstand schräg abgetragen); den Winkel an der Höhe statt an [AB] angetragen; die Höhe statt b gemessen.",
    [("4 / cos(55)", "den Winkel an der Höhe statt an [AB] angetragen"), ("4", "die Höhe statt der Seite b gemessen")]),
    g="direkt", regel=D, heft=True, tol_grund=TOL_S)
neu(T, "planfigur", "anwenden", HEFT(
    "Konstruiere das Dreieck ABC mit c = 7 cm, h_c = 3 cm und b = 5 cm. Wähle C so, dass der Winkel bei A spitz ist. Miss die Seite a auf Millimeter genau und gib sie in cm an.",
    "sqrt((7 - 4) ** 2 + 9)", geo.ab((7.0, 0.0), min([(x / 1000, 3.0) for x in range(0, 7000)], key=lambda p: abs(geo.ab((0.0, 0.0), p) - 5))), 1, 0.3, "cm",
    "Planfigur zuerst: C liegt auf der Parallelen zu [AB] und auf einem Kreis um A.",
    "Zeichne [AB] = 7 cm und die Parallele im Abstand 3 cm. Der Kreis um A mit 5 cm schneidet sie zweimal; nimm den Schnittpunkt über der Strecke [AB] (dort ist der Winkel bei A spitz). Miss [BC] = a. "
    "Typische Zeichenfehler: den anderen Schnittpunkt genommen (stumpfer Winkel bei A); den Kreis um B statt um A geschlagen.",
    [("sqrt((7 + 4) ** 2 + 9)", "den anderen Schnittpunkt genommen (Winkel bei A stumpf)"), ("5", "den Kreis um B statt um A geschlagen, dann ist a die gegebene Länge")]),
    g="mehrschritt", regel=D, heft=True, tol_grund=TOL_S3)
neu(T, "planfigur", "anwenden", HEFT(
    "Konstruiere ein rechtwinkliges Dreieck ABC mit dem rechten Winkel bei C, der Seite c = 8 cm und der Höhe h_c = 3 cm. Miss die kürzere der beiden Seiten am rechten Winkel, auf Millimeter genau in cm.",
    "sqrt((4 - sqrt(16 - 9)) ** 2 + 9)", min(geo.ab((0.0, 0.0), (4 - math.sqrt(7), 3.0)), geo.ab((8.0, 0.0), (4 - math.sqrt(7), 3.0))), 1, 0.3, "cm",
    "Planfigur zuerst. Wo liegen alle Punkte C mit rechtem Winkel bei C? Wo alle mit Abstand 3 cm von [AB]?",
    "Zeichne [AB] = 8 cm, den Thaleskreis über [AB] (Mittelpunkt in der Mitte von [AB], Radius 4 cm) und die Parallele zu [AB] im Abstand 3 cm. Ein Schnittpunkt ist C. Miss beide Seiten am rechten Winkel und nimm die kürzere. "
    "Typische Zeichenfehler: Kreis um A statt Thaleskreis; die längere Seite oder die Höhe gemessen.",
    [("sqrt((4 + sqrt(16 - 9)) ** 2 + 9)", "die längere statt der kürzeren Seite gemessen"), ("4", "den Kreis um A mit dem Radius des Thaleskreises statt um die Mitte von [AB] geschlagen")]),
    g="verknuepfen", regel=D, heft=True, tol_grund=TOL_S3)
neu(T, "planfigur", "verfahren_waehlen", W(
    "Ein Dreieck soll aus c = 6 cm, h_c = 3 cm und α = 50° konstruiert werden. Die Planfigur ist fertig. Mit welchem Schritt beginnt die Konstruktion?",
    "Die Strecke [AB] = 6 cm zeichnen",
    [("Die Parallele zu [AB] im Abstand 3 cm zeichnen", "dafür muss [AB] schon da sein"),
     ("Um C einen Kreis mit Radius 3 cm zeichnen", "C ist noch gar nicht bekannt"),
     ("In C den Winkel 50° antragen", "α liegt bei A, nicht bei C")],
    "Welches Stück kannst du sofort zeichnen, ohne etwas anderes zu brauchen?",
    "Nur [AB] kann man ohne Vorarbeit zeichnen. Die Parallele und der Winkel in A brauchen die Strecke [AB]; C entsteht erst zum Schluss.",
    lambda: True), g="erkennen", regel=D)
neu(T, "planfigur", "verfahren_waehlen", W(
    "Ein Dreieck soll c = 6 cm, h_c = 3 cm und α = 50° haben. Die Schritte stehen durcheinander: "
    "(P) [AB] = 6 cm zeichnen. (Q) Die Parallele zu [AB] im Abstand 3 cm zeichnen. (R) In A den Winkel 50° an [AB] antragen. (S) Der Schnittpunkt des freien Schenkels mit der Parallelen ist C. Welche Reihenfolge ist richtig?",
    "P, Q, R, S",
    [("Q, P, R, S", "eine Parallele zu einer Strecke zeichnen, die es noch nicht gibt"),
     ("P, S, Q, R", "C festlegen, bevor Parallele und Schenkel da sind"),
     ("R, P, Q, S", "einen Winkel an eine Strecke antragen, die es noch nicht gibt")],
    "Was braucht jeder Schritt, damit man ihn zeichnen kann?",
    "Erst [AB] (P), dann die Parallele (Q) und der Winkel in A (R), zuletzt der Schnittpunkt C (S).",
    lambda: True), g="mehrschritt", regel=D)
neu(T, "planfigur", "fehler_detektiv", FD(
    "Ein Kind konstruiert ein Dreieck mit c = 7 cm, h_c = 2 cm und b = 4 cm.",
    [("Die Strecke [AB] = 7 cm zeichnen.", True, True),
     ("Die Parallele zu [AB] im Abstand 2 cm zeichnen.", True, True),
     ("Um A einen Kreis mit Radius 4 cm schlagen.", True, True),
     ("Der Kreis berührt die Parallele nur in einem Punkt, also gibt es oberhalb von [AB] genau ein Dreieck.", 4 <= 2, True)],
    "Ist der Radius größer als der Abstand der Parallelen von A?",
    "Der Kreis um A hat den Radius 4 cm, die Parallele ist nur 2 cm entfernt. Der Kreis schneidet sie deshalb in zwei Punkten: Es gibt oberhalb von [AB] zwei Dreiecke. Die Zeilen 1 bis 3 sind richtig, falsch ist Zeile 4."), g="fehler", regel=D)
neu(T, "planfigur", "fehler_detektiv", FD(
    "Ein Kind konstruiert ein Dreieck mit c = 6 cm, h_c = 4 cm und α = 50°.",
    [("Die Strecke [AB] = 6 cm zeichnen.", True, True),
     ("In A den Winkel 50° an [AB] antragen.", True, True),
     ("C ist der Punkt auf der Senkrechten durch die Mitte von [AB], der 4 cm über [AB] liegt.", False, True)],
    "Wo liegen alle Punkte, die 4 cm über [AB] liegen? Und auf welcher Linie muss C außerdem liegen?",
    "C muss auf dem freien Schenkel von α liegen und 4 cm von [AB] entfernt sein, also auf der Parallelen im Abstand 4 cm. Die Senkrechte durch die Mitte gilt nur für gleichschenklige Dreiecke. Der Fehler steckt in Zeile 3."), g="fehler", regel=D)
