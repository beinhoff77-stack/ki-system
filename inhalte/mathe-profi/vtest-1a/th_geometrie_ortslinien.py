from fractions import Fraction as F
T = "geometrie.ortslinien"
AB = "id.geometrie.abstand"
LP = "M5 2"
# Welle 2 (30.11.), Kind 1: Verstehens-Aufgaben zu geometrie.ortslinien, je Lernziel 1 Test, 2 Korrektur, 2 Sicherung.
# Gewählt (bericht-welle2-geometrie.ortslinien.md): parallelen, verknuepfen, verstehen (Muster RVRVRV).
# Keine Grafik: Lagen in Worten oder mit Koordinaten wie in der Erklärung („waagrecht durch (0 | 1)“).
# ═════════ parallelen ═════════
neu(T, "parallelen", "test", "rueckwaerts", Z(
    "Die Gerade g ist waagrecht. Alle Punkte mit dem Abstand 2 von g liegen auf zwei Parallelen. Die obere Parallele geht durch (0 | 5). Welche y-Koordinate haben die Punkte der unteren Parallele?",
    1, "5 - 2 - 2", lambda: next(y for y in range(-10, 10) if (5 + y) // 2 == 5 - 2 and y < 5),
    "Die obere Parallele liegt 2 über g. Also geht g durch (0 | 5 − 2) = (0 | 3). "
    "Die untere Parallele liegt 2 unter g: 3 − 2 = 1. Ihre Punkte haben die y-Koordinate 1. Die beiden Parallelen sind 2 + 2 = 4 voneinander entfernt.",
    [(3, "Die Gerade g selbst genannt statt der unteren Parallele: 5 − 2", "5 - 2"),
     (-5, "Die obere Parallele an der x-Achse gespiegelt statt an g", "-5"),
     (-1, "Von der x-Achse aus 1 nach unten gezählt statt von g aus 2: 0 − 1", "0 - 1")]),
    regel=AB, lehrplan=LP, idee="zweite_parallele_rueckwaerts", bauplan="c", schema=False, alt=None,
    bestand="rollend-1 „g ist die waagrechte Linie durch (0 | 1). Alle Punkte mit dem Abstand 3 von g liegen auf zwei Parallelen. Durch …“",
    unterschied="Dort ist g gegeben und eine Parallele gesucht (vorwärts); hier ist nur eine Parallele gegeben, man muss erst g und dann die andere Parallele erschließen (rückwärts, zwei Schritte). Warum kein Schema: Der Weg über g steht nicht im Text.")
neu(T, "parallelen", "korrektur", "umkehr", Z(
    "g ist die waagrechte Gerade durch (0 | 2). Ein Kind sucht alle Punkte mit dem Abstand 3 von g. Es zeichnet nur eine Parallele, die durch (0 | 5). Welche y-Koordinate haben die Punkte der Parallele, die fehlt?",
    -1, "2 - 3", lambda: next(y for y in range(-10, 10) if abs(y - 2) == 3 and y != 5),
    "Abstand 3 von g gibt es auf beiden Seiten von g. Nach oben: 2 + 3 = 5, die hat das Kind. "
    "Nach unten: 2 − 3 = −1. Die fehlende Parallele geht durch (0 | −1).",
    [(-5, "Die gezeichnete Parallele an der x-Achse gespiegelt statt an g", "-5"),
     (1, "Den Unterschied 3 − 2 genommen statt 2 − 3", "3 - 2")]),
    regel=AB, lehrplan=LP, idee="fehlende_parallele", bauplan="b", schema=False, alt=None,
    bestand="themen parallelen (Erklärung) „Nur eine Parallele zeichnen ist ein häufiger Fehler“; rollend-4 „Die waagrechte Linie g geht durch (0 | 4). Alle Punkte mit dem Abstand 3 von g liegen auf zwei Parallelen …“",
    unterschied="Dort werden beide Parallelen gesucht; hier ist der typische Fehler (nur eine) gegeben, und gesucht ist die fehlende, unter der x-Achse. Warum kein Schema: Der Fehler steht im Mittelpunkt, und die Antwort ist negativ.")
neu(T, "parallelen", "korrektur", "darstellung", W(
    "g ist die waagrechte Gerade durch (0 | −1). Welcher der vier Punkte hat von g den Abstand 4?",
    "(3 | 3)",
    [("(4 | −1)", "Die erste Zahl 4 für den Abstand gehalten; der Punkt liegt aber auf g", None),
     ("(2 | 4)", "Den Abstand von der x-Achse genommen statt von g; von g sind es 4 + 1 = 5", 4 - (-1) == 5),
     ("(0 | −4)", "Die 4 mit Minus als y-Koordinate eingetragen; von g sind es nur 4 − 1 = 3", -1 - (-4) == 3)],
    "Der Abstand zu einer waagrechten Geraden wird senkrecht gemessen, also nur über die y-Koordinate. g hat die y-Koordinate −1. "
    "(3 | 3): von −1 bis 3 sind es 1 + 3 = 4. (4 | −1) liegt auf g, (2 | 4) ist 5 entfernt, (0 | −4) ist 3 entfernt.",
    3 - (-1) == 4), regel=AB, lehrplan=LP, idee="abstand_ueber_y", bauplan="d", schema=False, alt=None,
    bestand="themen parallelen „g ist die waagrechte Gerade durch den Punkt (0 | 2). Der Streifen enthält alle Punkte mit höchstens 1 Abstand …“",
    unterschied="Dort geht es um den Streifen (höchstens); hier um den genauen Abstand eines Punkts, mit den Verwechslungen erste Zahl, x-Achse statt g und Minus. Warum kein Schema: Kein Bestandsformat, jede Option prüft eine andere Verwechslung.")
neu(T, "parallelen", "sicherung", "einkleidung", Z(
    "g ist die waagrechte Gerade durch (0 | −2). Der Streifen um g enthält alle Punkte, die höchstens 3 von g entfernt sind. Wie viele der Punkte (0 | 0), (2 | 1), (4 | −6) und (1 | −5) liegen im Streifen?",
    3, "3", lambda: sum(1 for y in (0, 1, -6, -5) if abs(y - (-2)) <= 3),
    "Der Streifen reicht von 3 unter g bis 3 über g, also von y = −5 bis y = 1, mit Rand. "
    "(0 | 0) liegt drin, (2 | 1) liegt auf dem oberen Rand, (1 | −5) auf dem unteren Rand, beide zählen mit. (4 | −6) liegt 4 unter g, also außerhalb. Es sind 3 Punkte.",
    [(1, "Die Punkte auf dem Rand nicht mitgezählt", "3 - 2"),
     (2, "Nur einen der beiden Randpunkte mitgezählt", "3 - 1")]),
    form="bruecke", regel=AB, lehrplan=LP, idee="streifen_mit_rand", bauplan="g", schema=True, alt=None,
    bestand="themen parallelen „g ist die waagrechte Gerade durch den Punkt (0 | −3). Der Streifen enthält alle Punkte mit höchstens 3 Abstand von g …“ (Auswahl eines Punkts)",
    unterschied="Gleiche Leistung wie der Bestand (Lage zum Streifen), hier für vier Punkte mit zwei Randpunkten gezählt. Ich zähle sie als die eine Schema-Aufgabe des Lernziels.")
neu(T, "parallelen", "sicherung", "transfer", Z(
    "Zur Erinnerung: Die x-Achse ist die waagrechte Gerade durch (0 | 0), die y-Achse die senkrechte Gerade durch (0 | 0). Gesucht sind alle Punkte, die von der x-Achse den Abstand 3 haben und zugleich von der y-Achse den Abstand 3. Wie viele solche Punkte gibt es?",
    4, "2 * 2", lambda: sum(1 for x in range(-9, 10) for y in range(-9, 10) if abs(y) == 3 and abs(x) == 3),
    "Abstand 3 von der x-Achse: zwei waagrechte Parallelen, y = 3 und y = −3. Abstand 3 von der y-Achse: zwei senkrechte Parallelen, x = 3 und x = −3. "
    "Jede waagrechte schneidet jede senkrechte einmal: 2 · 2 = 4 Punkte, nämlich (3 | 3), (−3 | 3), (3 | −3) und (−3 | −3).",
    [(1, "Nur nach rechts und nach oben gedacht: (3 | 3)", "1"),
     (2, "Bei einer Achse nur eine Parallele genommen: 1 · 2", "1 * 2")]),
    form="zwei_wege", regel=AB, lehrplan=LP, idee="parallelen_zu_beiden_achsen", bauplan="e", schema=False, alt=None,
    bestand="themen parallelen (Bonus) „Ein Streifen um die Gerade g ist 6 cm breit, ein zweiter Streifen um eine zu g senkrechte Gerade h …“",
    unterschied="Dort (Bonus) Streifen und Flächen; hier zwei Paare von Parallelen zu den Achsen und ihre Schnittpunkte. Warum kein Schema: Man muss bei beiden Achsen an beide Seiten denken.")
# ═════════ verknuepfen ═════════
neu(T, "verknuepfen", "test", "transfer", Z(
    "M ist 7 cm von der Geraden g entfernt. Gesucht sind Punkte, die von M genau 3 cm und von g genau 6 cm entfernt sind. Ein Kind sagt: „Die gibt es nicht. 3 cm reichen von M aus nicht bis in die Nähe von g.“ Wie viele solche Punkte gibt es wirklich?",
    2, "2", lambda: sum((2 if dm < 3 else (1 if dm == 3 else 0)) for dm in (abs(7 - 6), 7 + 6)),
    "Abstand 6 cm von g: zwei Parallelen. Die auf der Seite von M liegt 6 cm vor g, also nur 7 − 6 = 1 cm von M entfernt. Sie schneidet den Kreis mit 3 cm zweimal. "
    "Die Parallele auf der anderen Seite von g ist 7 + 6 = 13 cm von M entfernt und trifft den Kreis nicht. Es gibt 2 Punkte.",
    [(0, "Wie das Kind gedacht, die Punkte müssten nahe bei g liegen", "0"),
     (4, "Bei beiden Parallelen zwei Schnittpunkte angenommen: 2 + 2", "2 + 2")]),
    regel=AB, lehrplan=LP, idee="parallele_nahe_bei_m", bauplan="b", schema=False, alt=None,
    bestand="themen verknuepfen (Test) „M hat von g den Abstand 1 cm. Wie viele Punkte haben von M den Abstand 3 cm und von g den Abstand 2 cm?“",
    unterschied="Dort ist der Abstand zu g kleiner als der zu M; hier liegt die nahe Parallele dicht bei M, obwohl 6 cm nach „weit weg“ klingt, und ein Kind begründet falsch. Warum kein Schema: Die Fehlbegründung lenkt ab, man muss die Lage der Parallele zu M selbst bestimmen. Ersetzt die erste Fassung mit frei wählbarem d (zu schwer).")
neu(T, "verknuepfen", "korrektur", "umkehr", Z(
    "Ein Baum M steht 2 m von einem geraden Zaun g entfernt. Ein Schatz liegt 4 m vom Baum und 2 m vom Zaun entfernt. Ein Kind prüft nur die Parallele auf der Seite des Baums und findet 2 Stellen. Wie viele Stellen gibt es insgesamt?",
    3, "2 + 1", lambda: sum((2 if dm < 4 else (1 if dm == 4 else 0)) for dm in (abs(2 - 2), 2 + 2)),
    "Abstand 2 m vom Zaun: zwei Parallelen. Die auf der Seite des Baums geht genau durch M (2 − 2 = 0 m von M), sie schneidet den Kreis mit 4 m zweimal. "
    "Die auf der anderen Seite ist 2 + 2 = 4 m von M entfernt, genau der Radius: eine Tangente, 1 Stelle. Zusammen sind es 3 Stellen.",
    [(2, "Wie das Kind nur die Parallele auf der Seite des Baums geprüft", "2"),
     (4, "Bei der anderen Parallele auch 2 Schnittpunkte angenommen: 2 + 2", "2 + 2")]),
    regel=AB, lehrplan=LP, idee="beide_parallelen_pruefen", bauplan="b", schema=False, alt=None,
    bestand="themen verknuepfen „M hat von g den Abstand 2 cm. Wie viele Punkte haben von M den Abstand 4 cm und von g den Abstand 4 cm?“; Erklärung „Nur die Parallele auf der Seite von M prüfen kann Punkte übersehen“",
    unterschied="Dort wird nur gezählt; hier ist der typische Fehler (eine Parallele vergessen) gegeben, und die vergessene ist genau eine Tangente. Warum kein Schema: Der Fehlweg des Kindes lenkt ab, man muss die zweite Parallele selbst nachprüfen.")
neu(T, "verknuepfen", "korrektur", "umkehr", Z(
    "Ein Kreis um M hat den Radius 2 cm. M ist 7 cm von der Geraden g entfernt. Alle Punkte mit dem Abstand d von g liegen auf zwei Parallelen. Für welches kleinste d berührt eine der Parallelen den Kreis in genau einem Punkt?",
    5, "7 - 2", lambda: min(F(k, 2) for k in range(1, 40) if abs(7 - F(k, 2)) == 2 or 7 + F(k, 2) == 2),
    "Eine Parallele berührt den Kreis, wenn sie genau 2 cm von M entfernt ist. Die Parallele auf der Seite von M ist 7 − d cm von M entfernt. "
    "7 − d = 2 gilt für d = 5. Probe: Bei d = 5 ist die nahe Parallele 2 cm von M weg, eine Tangente. (Auch d = 9 geht, dann liegt die Parallele hinter M; gefragt ist das kleinste d.)",
    [(2, "Den Radius als Abstand von g genommen", "2"),
     (9, "Die andere Möglichkeit genommen, bei der die Parallele hinter M liegt: 7 + 2", "7 + 2")]),
    form="umkehren", regel=AB, lehrplan=LP, idee="abstand_fuer_tangente", bauplan="c", schema=False, alt=None,
    bestand="themen verknuepfen (Erklärung) „Die nahe Parallele ist 3 m entfernt, genau r: eine Tangente“",
    unterschied="Dort ist d gegeben und die Lage wird bestimmt; hier ist die Lage (Tangente) gegeben und d gesucht (umgekehrt), mit zwei Lösungen, von denen die kleinste gefragt ist. Warum kein Schema: Umkehrung der geübten Richtung.")
neu(T, "verknuepfen", "sicherung", "einkleidung", Z(
    "Ein Hund ist an einem Pflock mit einer 4 m langen Leine angebunden. Der Pflock steht 6 m von einer geraden Hecke entfernt. Bei straffer Leine soll der Hund genau 1 m von der Hecke entfernt stehen. An wie vielen Stellen geht das?",
    0, "0", lambda: sum((2 if dm < 4 else (1 if dm == 4 else 0)) for dm in (6 - 1, 6 + 1)),
    "Straffe Leine: Kreislinie um den Pflock mit 4 m. Genau 1 m von der Hecke: zwei Parallelen, 6 − 1 = 5 m und 6 + 1 = 7 m vom Pflock entfernt. "
    "Beide sind weiter weg als 4 m, sie treffen den Kreis nicht. Es geht an keiner Stelle.",
    [(2, "Gedacht, eine Parallele schneide den Kreis immer zweimal", "2"),
     (1, "Die nahe Parallele für eine Tangente gehalten", "1")]),
    form="bruecke", regel=AB, lehrplan=LP, idee="keine_stelle", bauplan="h", schema=True, alt=None,
    bestand="themen verknuepfen „M hat von g den Abstand 7 cm. Wie viele Punkte haben von M den Abstand 6 cm und von g den Abstand 1 cm?“",
    unterschied="Gleiche Leistung wie der Bestand, als Geschichte von Hund und Hecke. Ich zähle sie als die eine Schema-Aufgabe des Lernziels.")
neu(T, "verknuepfen", "sicherung", "begruenden", W(
    "Ein Kreis und eine Gerade g sind gegeben. Alle Punkte mit einem festen Abstand von g liegen auf zwei Parallelen. Wie viele gemeinsame Punkte kann der Kreis mit den beiden Parallelen zusammen haben?",
    "0, 1, 2, 3 oder 4",
    [("0, 2 oder 4", "Die Berührung (Tangente) vergessen; eine Parallele kann den Kreis auch in genau einem Punkt treffen", None),
     ("Immer 2, einen auf jeder Parallele", "Gedacht, jede Parallele treffe den Kreis genau einmal", None),
     ("1, 2, 3 oder 4", "Gedacht, mindestens eine Parallele treffe den Kreis immer; liegen beide weit weg, gibt es keinen Punkt", None)],
    "Jede Parallele trifft den Kreis in 2, 1 oder 0 Punkten. Beide weit weg: 0. Eine berührt, die andere ist weit weg: 1. Eine schneidet: 2. "
    "Eine schneidet, die andere berührt: 3. Beide schneiden: 4. Alle fünf Zahlen sind möglich.",
    {(2 if abs(a - d) < r else (1 if abs(a - d) == r else 0)) + (2 if a + d < r else (1 if a + d == r else 0))
     for a in range(0, 12) for d in range(1, 12) for r in range(1, 12)} == {0, 1, 2, 3, 4}),
    form="viele_antworten", regel=AB, lehrplan=LP, idee="alle_moeglichen_anzahlen", bauplan="f", schema=False, alt=None,
    bestand="themen verstehen (Bonus) „Wie viele gemeinsame Punkte können ein Kreis und zwei sich schneidende Geraden zusammen höchstens haben?“",
    unterschied="Dort (Bonus, andere Etappe) die Höchstzahl bei sich schneidenden Geraden; hier alle möglichen Anzahlen bei zwei Parallelen, einschließlich 1 und 3 (Berühren). Warum kein Schema: Keine Maße gegeben, man muss alle Fälle selbst bilden.")
# ═════════ verstehen ═════════
neu(T, "verstehen", "test", "begruenden", W(
    "Aussage: „Zwei Kreislinien haben zwei Schnittpunkte, wenn ihre Radien zusammen größer sind als der Abstand der Mittelpunkte.“ Bei welchem Beispiel sind die Radien zusammen größer als der Abstand der Mittelpunkte, und trotzdem gibt es keine zwei Schnittpunkte?",
    "Radien 6 cm und 2 cm, Abstand 1 cm",
    [("Radien 3 cm und 3 cm, Abstand 6 cm", "Erfüllt die Bedingung nicht: 3 + 3 ist nicht größer als 6; die Kreise berühren sich nur", 3 + 3 == 6),
     ("Radien 5 cm und 4 cm, Abstand 3 cm", "Hier stimmt die Aussage: 5 + 4 ist größer als 3, und die Kreise schneiden sich zweimal", 5 - 4 < 3 < 5 + 4),
     ("Radien 4 cm und 2 cm, Abstand 7 cm", "Erfüllt die Bedingung nicht: 4 + 2 ist kleiner als 7; die Kreise liegen getrennt", 4 + 2 < 7)],
    "Ein Gegenbeispiel muss die Bedingung erfüllen (Radien zusammen größer als der Abstand) und darf trotzdem keine zwei Schnittpunkte haben. "
    "Bei 6 cm und 2 cm mit 1 cm Abstand ist 6 + 2 = 8 größer als 1. Aber 1 cm ist weniger als 6 − 2 = 4 cm: Der kleine Kreis liegt ganz im großen, die Kreislinien treffen sich nicht. "
    "Bei 3, 3, 6 und bei 4, 2, 7 ist die Bedingung nicht erfüllt, bei 5, 4, 3 stimmt die Aussage.",
    6 + 2 > 1 and 1 < 6 - 2), regel=AB, lehrplan=LP, idee="kreis_im_kreis_gegenbeispiel", bauplan="a", schema=False, alt=None,
    bestand="themen verstehen „Stimmt die Aussage? Zwei Kreise mit r = 5 cm, deren Mittelpunkte 11 cm auseinander liegen, schneiden sich.“; Erklärung zwei_kreise „Kreis im Kreis, kein Ort“",
    unterschied="Dort wird eine Aussage mit festen Zahlen geprüft; hier wird zu einer allgemeinen Regel das Gegenbeispiel gesucht, zwei Ablenker erfüllen die Bedingung nicht, einer bestätigt die Aussage. Warum kein Schema: Man muss Bedingung und Folgerung getrennt prüfen. Fassung nach Urteil 1275 (reine Zahlenbeispiele statt Urteilssätze).")
neu(T, "verstehen", "korrektur", "darstellung", W(
    "Ein Rasensprenger erreicht alles bis 5 m. Welche Punkte werden gegossen?",
    "Die Punkte, die 5 m oder weniger vom Sprenger entfernt sind",
    [("Die Punkte, die genau 5 m vom Sprenger entfernt sind", "„Bis 5 m“ als „genau 5 m“ gelesen: nur die Kreislinie", None),
     ("Die Punkte, die weniger als 5 m vom Sprenger entfernt sind", "Den Rand vergessen; „bis 5 m“ schließt 5 m ein", None),
     ("Die Punkte, die mehr als 5 m vom Sprenger entfernt sind", "Innen und außen verwechselt", None)],
    "„Bis 5 m“ heißt höchstens 5 m. Dazu gehören alle Punkte mit Abstand 5 m oder weniger vom Sprenger. "
    "Das ist die ganze Kreisfläche, das Innere samt Rand. Die Kreislinie allein sind nur die Punkte mit genau 5 m.",
    True), regel=AB, lehrplan=LP, idee="hoechstens_gegen_genau", bauplan="b", schema=False, alt=None,
    bestand="rollend-4 „Ein Sender erreicht alle Orte, die höchstens 6 km von ihm entfernt sind. Wie sieht dieses Gebiet auf der Karte aus?“",
    unterschied="Dort wird das Gebiet benannt; hier eine falsche Deutung eines Kindes zurückgewiesen, mit Ablenkern innen/außen und Streifen. Warum kein Schema: Gefragt ist die Deutung von „bis“.")
neu(T, "verstehen", "korrektur", "umkehr", W(
    "Die Geraden g und h sind parallel und 6 cm voneinander entfernt. Wie viele Punkte gibt es, die von g genau 3 cm und von h genau 3 cm entfernt sind?",
    "Unendlich viele",
    [("Genau einen", "An einen einzigen Punkt in der Mitte gedacht; die Mitte zwischen g und h ist aber eine ganze Gerade", None),
     ("Genau zwei", "An einen Punkt auf jeder Seite gedacht", None),
     ("Keinen", "Gedacht, 3 cm und 3 cm passten nicht zu 6 cm", 3 + 3 == 6)],
    "Die Punkte mit 3 cm Abstand von g liegen auf zwei Parallelen zu g. Eine davon liegt zwischen g und h, genau in der Mitte, 3 cm von h entfernt. "
    "Jeder Punkt dieser Mittelparallele passt. Auf einer Geraden liegen unendlich viele Punkte.",
    3 + 3 == 6), regel=AB, lehrplan=LP, idee="mittelparallele_unendlich", bauplan="g", schema=False, alt=None,
    bestand="rollend-4 „Die parallelen Geraden g und h sind 14 cm voneinander entfernt. Die Mittelparallele liegt genau dazwischen …“; Erklärung verstehen „Auf jeder liegen unendlich viele Punkte“",
    unterschied="Dort wird die Lage der Mittelparallele berechnet; hier die Anzahl der Punkte beurteilt (eine Linie, nicht ein Punkt). Warum kein Schema: Die Antwort „unendlich viele“ folgt aus dem Verständnis der Ortslinie, nicht aus einer Rechnung.")
neu(T, "verstehen", "sicherung", "einkleidung", Z(
    "Vier Punkte sind 2 cm, 4 cm, 5 cm und 7 cm von M entfernt. Wie viele von ihnen liegen in der Kreisfläche um M mit dem Radius 5 cm? Der Rand gehört zur Kreisfläche.",
    3, "3", lambda: sum(1 for d in (2, 4, 5, 7) if d <= 5),
    "In der Kreisfläche liegen alle Punkte mit höchstens 5 cm Abstand von M, also 5 cm oder weniger. "
    "Das sind die Punkte mit 2 cm, 4 cm und 5 cm (der liegt auf dem Rand). Der Punkt mit 7 cm liegt außerhalb. Es sind 3.",
    [(2, "Den Punkt auf dem Rand nicht mitgezählt", "3 - 1"),
     (4, "Auch den Punkt mit 7 cm gezählt", "3 + 1")]),
    form="bruecke", regel=AB, lehrplan=LP, idee="kreisflaeche_mit_rand", bauplan="d", schema=True, alt=None,
    bestand="themen sachsituationen „Das Beet ist 3 m vom Sprenger entfernt … wird gegossen“; kreislinie „innerhalb – auf – außerhalb“",
    unterschied="Gleiche Leistung (Abstand mit Radius vergleichen) für vier Punkte, mit Randpunkt. Ich zähle sie als die eine Schema-Aufgabe des Lernziels.")
neu(T, "verstehen", "sicherung", "begruenden", W(
    "M ist 4 cm von der Geraden g entfernt. Gibt es einen Punkt, der von M höchstens 2 cm und von g mindestens 5 cm entfernt ist?",
    "Es gibt solche Punkte: auf der Seite weg von g, 2 cm hinter M.",
    [("Es gibt keinen: M selbst ist nur 4 cm von g entfernt.", "Nur an M selbst gedacht; Punkte neben M können weiter von g weg sein", None),
     ("Jeder Punkt mit höchstens 2 cm Abstand von M passt.", "Die Punkte zwischen M und g übersehen; 2 cm in Richtung g sind es nur 4 − 2 = 2 cm bis g", 4 - 2 < 5),
     ("M selbst passt als einziger Punkt.", "M ist nur 4 cm von g entfernt, das ist weniger als 5 cm", 4 < 5)],
    "Die Punkte mit höchstens 2 cm Abstand von M bilden eine Kreisfläche. Ihr Punkt, der am weitesten von g weg ist, liegt 2 cm hinter M, also 4 + 2 = 6 cm von g entfernt. "
    "6 cm ist mindestens 5 cm. Es gibt also solche Punkte, aber nicht alle Punkte der Kreisfläche passen.",
    4 + 2 >= 5), regel=AB, lehrplan=LP, idee="hoechstens_und_mindestens", bauplan="e", schema=False, alt=None,
    bestand="rollend-4 „M und N liegen 9 cm auseinander. Gibt es einen Punkt, der von M genau 3 cm und von N genau 5 cm entfernt ist?“",
    unterschied="Dort zwei Kreislinien (genau); hier Kreisfläche (höchstens) und Abstand zu einer Geraden (mindestens), die Antwort hängt am Punkt, der am weitesten weg liegt. Warum kein Schema: Die Wörter höchstens und mindestens müssen zusammen gedeutet werden.")
