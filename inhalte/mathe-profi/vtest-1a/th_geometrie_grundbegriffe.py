T = "geometrie.grundbegriffe"
AB = "id.geometrie.abstand"
DG = "id.geometrie.deckungsgleich"
WI = "id.geometrie.winkel"
LP = "M5 2"
# Welle 2 (30.11.), Kind 1: Verstehens-Aufgaben zu geometrie.grundbegriffe, je Lernziel 1 Test, 2 Korrektur, 2 Sicherung.
# Gewählt (bericht-welle2-geometrie.grundbegriffe.md): strecken, kreis_lage, vierecke, verstehen (Muster RVRVRVV).
# Keine Grafik: Figuren in Worten oder mit Koordinaten (Koordinatensystem steht in der Erklärung der Etappe koordinaten).
# ═════════ strecken ═════════
neu(T, "strecken", "test", "transfer", Z(
    "Im Koordinatensystem liegen A(−7 | 2) und B(5 | 2). Der Punkt C liegt auf der Strecke [AB]. C ist von A doppelt so weit entfernt wie von B. Welche erste Zahl (x) hat C?",
    1, "-7 + 2 * ((5 - (-7)) // 3)", lambda: next(x for x in range(-7, 6) if x - (-7) == 2 * (5 - x)),
    "[AB] ist 7 + 5 = 12 Einheiten lang, denn die 0 liegt zwischen −7 und 5. Doppelt so weit von A wie von B heißt: 12 in 3 gleiche Teile, C ist 2 Teile von A und 1 Teil von B entfernt. "
    "Ein Teil ist 12 : 3 = 4 Einheiten. C liegt 8 Einheiten rechts von A: −7 + 8 = 1. Probe: Von 1 bis 5 sind es 4, von −7 bis 1 sind es 8.",
    [(-3, "Von B aus doppelt so weit gerechnet: 5 − 8", "5 - 2 * ((5 - (-7)) // 3)"),
     (-1, "Die Mitte genommen: −7 + 12 : 2", "-7 + (5 - (-7)) // 2")]),
    regel=AB, lehrplan=LP, idee="teilpunkt_ueber_null", bauplan="c", schema=False, alt=None,
    bestand="themen strecken „Die Strecke von A(−5 | 3) bis B(7 | 3) wird in 4 gleich lange Teile geteilt. Welche x-Koordinate hat der erste Teilungspunkt?“",
    unterschied="Dort ist die Zahl der Teile vorgegeben; hier muss man aus „doppelt so weit“ selbst die Teilung in 3 Teile erschließen und vom richtigen Ende aus zählen. Warum kein Schema: Der Text nennt die Teilung nicht.")
neu(T, "strecken", "korrektur", "umkehr", Z(
    "Im Koordinatensystem liegen A(−9 | 3) und B(−2 | 3). Ein Kind rechnet für die Länge von [AB]: 9 + 2 = 11. Wie lang ist [AB] wirklich (in Einheiten)?",
    7, "-2 - (-9)", lambda: len(range(-9, -2)),
    "Beide Punkte liegen links von der y-Achse, die 0 liegt also nicht zwischen ihnen. Dann zieht man die Koordinaten voneinander ab: Von −9 bis −2 sind es 9 − 2 = 7 Einheiten. "
    "Addieren darf man nur, wenn die 0 zwischen den Punkten liegt.",
    [(11, "Wie das Kind addiert, obwohl die 0 nicht zwischen den Punkten liegt: 9 + 2", "9 + 2"),
     (-7, "In der falschen Reihenfolge abgezogen: −9 − (−2); eine Länge ist nie kleiner als null", "-9 - (-2)")]),
    regel=AB, lehrplan=LP, idee="addieren_nur_ueber_null", bauplan="b", schema=False, alt=None,
    bestand="themen strecken „Jemand berechnet die Länge von [AB] mit A(−3 | 2) und B(4 | 2) als 4 − 3 = 1. Was ist falsch?“",
    unterschied="Dort ist der umgekehrte Fehler gezeigt (abziehen statt addieren, die 0 liegt dazwischen); hier wird zu oft addiert, beide Punkte liegen auf derselben Seite. Warum kein Schema: Man muss die Regel der Karte in ihrer anderen Hälfte anwenden und den Fehler erkennen.")
neu(T, "strecken", "korrektur", "darstellung", Z(
    "Im Koordinatensystem liegen A(−4 | −2), B(5 | −2) und C(5 | 6). Bei einer Strecke von unten nach oben rechnest du genauso wie bei gleicher Höhe, nur mit der zweiten Zahl (y). Wie lang ist der Weg von A geradeaus nach B und dann geradeaus nach C (in Einheiten)?",
    17, "(5 - (-4)) + (6 - (-2))", lambda: len(range(-4, 5)) + len(range(-2, 6)),
    "Von A nach B bleibt die Höhe −2; die 0 liegt zwischen −4 und 5, also 4 + 5 = 9. Von B nach C bleibt die erste Zahl 5; die 0 liegt zwischen −2 und 6, also 2 + 6 = 8. "
    "Zusammen sind es 9 + 8 = 17 Einheiten.",
    [(5, "Beide Male die Zahlen ohne Minus abgezogen: (5 − 4) + (6 − 2)", "(5 - 4) + (6 - 2)"),
     (9, "Nur bei [AB] falsch abgezogen: (5 − 4) + (6 + 2)", "(5 - 4) + (6 + 2)"),
     (13, "Nur bei [BC] falsch abgezogen: (5 + 4) + (6 − 2)", "(5 + 4) + (6 - 2)")]),
    form="bruecke", regel=AB, lehrplan=LP, idee="weg_ueber_beide_achsen", bauplan="d", schema=False, alt=None,
    bestand="themen strecken „Eine Ameise läuft von A(−4 | −5) 7 nach rechts, 8 nach oben und 3 nach links. Wie viele Einheiten …?“; „Ein Rechteck hat die Ecken A(−7 | 1), B(2 | 1) …“",
    unterschied="Dort sind die Schritte vorgegeben oder liegen auf einer Seite; hier sind nur Punkte gegeben, und beide Teilstrecken kreuzen eine Achse (einmal x-, einmal y-Richtung). Warum kein Schema: Man muss für beide Richtungen selbst erkennen, ob die 0 dazwischen liegt.")
neu(T, "strecken", "sicherung", "darstellung", W(
    "Alle vier Strecken sind waagrecht. Welche ist am längsten?",
    "[AB] mit A(−6 | 1) und B(5 | 1)",
    [("[CD] mit C(2 | 4) und D(12 | 4)", "Wegen der großen Zahl 12 gewählt; [CD] ist aber nur 12 − 2 = 10 lang", 12 - 2 < 5 - (-6)),
     ("[EF] mit E(−9 | 0) und F(−1 | 0)", "9 + 1 gerechnet; beide Punkte liegen links von 0, [EF] ist nur 9 − 1 = 8 lang", -1 - (-9) < 5 - (-6)),
     ("[GH] mit G(−3 | −2) und H(4 | −2)", "Gedacht, Strecken unter der x-Achse seien länger; [GH] ist 3 + 4 = 7 lang", 4 - (-3) < 5 - (-6))],
    "[AB]: Die 0 liegt zwischen −6 und 5, also 6 + 5 = 11. [CD]: 12 − 2 = 10. [EF]: beide links von 0, also 9 − 1 = 8. [GH]: 3 + 4 = 7. "
    "Am längsten ist [AB] mit 11 Einheiten.",
    5 - (-6) == 11 > max(10, 8, 7)), regel=AB, lehrplan=LP, idee="laengen_vergleichen", bauplan="g", schema=True, alt=None,
    bestand="themen strecken „Wie lang ist [AB] mit A(−6 | −4) und B(8 | −4) (in Einheiten)?“ (viele mit anderen Zahlen)",
    unterschied="Vier Längen wie im Bestand ausrechnen und vergleichen. Weil Ausrechnen der direkte Weg ist, zähle ich sie als die eine Schema-Aufgabe des Lernziels.")
neu(T, "strecken", "sicherung", "transfer", W(
    "Im Koordinatensystem liegt P(−3 | 4). Ein Punkt Q liegt auf gleicher Höhe wie P und ist 5 Einheiten von P entfernt. Wo kann Q liegen?",
    "Bei (2 | 4) oder bei (−8 | 4)",
    [("Bei (5 | 4) oder bei (−5 | 4)", "Von der y-Achse aus 5 gezählt statt von P aus", abs(5 - (-3)) != 5 and abs(-5 - (-3)) != 5),
     ("Bei (8 | 4) oder bei (−2 | 4)", "Das Minus der −3 vergessen und von 3 aus gezählt: 3 + 5 und 3 − 5", 3 + 5 == 8 and 3 - 5 == -2),
     ("Bei (−3 | 9) oder bei (−3 | −1)", "Nach oben und unten gezählt statt auf gleicher Höhe zu bleiben", 4 + 5 == 9 and 4 - 5 == -1)],
    "Auf gleicher Höhe heißt: Die zweite Zahl bleibt 4. 5 Einheiten nach rechts: −3 + 5 = 2, also (2 | 4). "
    "5 Einheiten nach links: −3 − 5 = −8, also (−8 | 4). Beide Punkte sind möglich.",
    {x for x in range(-20, 20) if abs(x - (-3)) == 5} == {2, -8}), form="viele_antworten", regel=AB, lehrplan=LP, idee="zwei_lagen_auf_gleicher_hoehe", bauplan="e", schema=False, alt=None,
    bestand="themen strecken „Auf der senkrechten Linie durch P(1 | −5) liegen zwei Punkte, die von P den Abstand 4 haben. Welche y-Koordinaten …?“; rollend-1 „Die Strecke [EF] ist waagrecht und 7 Einheiten lang. E(−2 | 4), und F liegt rechts von E …“",
    unterschied="Dort ist die Richtung vorgegeben (rechts von E) oder es wird senkrecht gezählt; hier ist die Richtung offen, und die Ablenker prüfen beide Richtungen, das Minus und die Bedeutung von „gleicher Höhe“. Warum kein Schema: Gefragt sind alle Lagen; die Optionen sind Punkte, nicht ausgerechnete Längen.")
# ═════════ kreis_lage ═════════
neu(T, "kreis_lage", "test", "verknuepfen", W(
    "Ein Kreis um M hat den Radius 5 cm. Die Gerade g ist eine Tangente an den Kreis. Die Gerade h ist parallel zu g und 3 cm von g entfernt. Was kann h für den Kreis sein?",
    "Eine Sekante oder eine Passante, je nach Seite",
    [("Eine Sekante, auf welcher Seite h auch liegt", "Nur an die Seite von M gedacht: Dort ist h 5 − 3 = 2 cm von M entfernt; auf der anderen Seite sind es 5 + 3 = 8 cm", 5 + 3 > 5),
     ("Eine Passante, auf welcher Seite h auch liegt", "Nur an die Seite weg von M gedacht: Dort ist h 5 + 3 = 8 cm von M entfernt; auf der Seite von M nur 5 − 3 = 2 cm", 5 - 3 < 5),
     ("Wieder eine Tangente, genau wie g", "Gedacht, parallel verschoben bleibe eine Tangente; h hat aber einen anderen Abstand zu M als g", 5 - 3 != 5 and 5 + 3 != 5)],
    "g ist eine Tangente, also ist g genau 5 cm von M entfernt. h ist 3 cm von g entfernt, entweder auf der Seite von M oder auf der anderen Seite. "
    "Auf der Seite von M ist h 5 − 3 = 2 cm von M entfernt, weniger als der Radius: eine Sekante. Auf der anderen Seite ist h 5 + 3 = 8 cm entfernt, mehr als der Radius: eine Passante.",
    5 - 3 < 5 < 5 + 3), form="viele_antworten", regel=AB, lehrplan=LP, idee="tangente_parallel_verschieben", bauplan="e", schema=False, alt=None,
    bestand="themen kreis_lage „Ein Kreis hat den Radius 4 cm. Eine Gerade hat vom Mittelpunkt den Abstand 1 cm. Was ist die Gerade?“; (Test) „Kreis um M(−4 | 1) mit r = 4. Die Gerade g ist waagrecht mit y = 7 …“",
    unterschied="Dort ist der Abstand zu M direkt gegeben oder ablesbar; hier muss er aus einer Tangente und einer Parallele erst gebildet werden, und es gibt zwei Fälle. Warum kein Schema: Abstand zu M steht nicht im Text, die Fallunterscheidung muss man selbst sehen.")
neu(T, "kreis_lage", "korrektur", "umkehr", W(
    "Ein Kreis um M hat den Radius 6 cm. Die Gerade g ist eine Passante. Welche Aussage beschreibt alle Abstände von M zu g, die möglich sind?",
    "Alle Abstände über 6 cm",
    [("Jeder Abstand unter 6 cm", "Passante und Sekante verwechselt; eine Gerade näher als 6 cm schneidet den Kreis", 5 < 6),
     ("Genau 6 cm", "Passante und Tangente verwechselt; bei genau 6 cm berührt g den Kreis", 6 == 6),
     ("Abstände ab 12 cm, kleinere nicht", "Gedacht, eine Passante müsse mehr als doppelt so weit weg sein wie der Radius; schon 7 cm reichen", 7 > 6)],
    "Eine Passante verfehlt den Kreis. Das ist so, wenn ihr Abstand zu M größer ist als der Radius. "
    "Also ist jeder Abstand über 6 cm möglich, zum Beispiel 7 cm oder 12 cm. Bei genau 6 cm wäre g eine Tangente, darunter eine Sekante.",
    all((d > 6) for d in range(7, 30))), regel=AB, lehrplan=LP, idee="vom_namen_zum_abstand", bauplan="c", schema=False, alt=None,
    bestand="themen kreis_lage „Ein Kreis hat den Radius 9 cm. Eine Gerade hat vom Mittelpunkt den Abstand 13 cm. Was ist die Gerade?“",
    unterschied="Dort wird aus dem Abstand der Name bestimmt; hier umgekehrt aus dem Namen die möglichen Abstände (ein ganzer Bereich, nicht eine Zahl). Warum kein Schema: Umkehrung der geübten Richtung, Antwort ist ein Bereich.")
neu(T, "kreis_lage", "korrektur", "darstellung", Z(
    "Zwei Kreise haben die Radien 4 cm und 3 cm. Ihre Mittelpunkte sind 7 cm voneinander entfernt. Ein Kind sagt: „Die Kreise liegen getrennt, weil 7 cm mehr ist als 4 cm.“ Wie viele gemeinsame Punkte haben die beiden Kreise?",
    1, "1", lambda: 1 if 4 + 3 == 7 else (0 if 4 + 3 < 7 else 2),
    "Man vergleicht den Abstand der Mittelpunkte mit beiden Radien zusammen: 4 + 3 = 7. Der Abstand ist genau 7 cm. "
    "Dann berühren sich die Kreise in genau einem Punkt. Das Kind hat nur einen Radius genommen.",
    [(0, "Wie das Kind nur mit einem Radius verglichen und die Kreise für getrennt gehalten", "0"),
     (2, "Gedacht, so nahe Kreise überlappen und schneiden sich zweimal", "2")]),
    form="bruecke", regel=AB, lehrplan=LP, idee="radien_zusammen_vergleichen", bauplan="b", schema=False, alt=None,
    bestand="themen kreis_lage „Zwei Kreise haben die Radien 5 cm und 7 cm. Ihre Mittelpunkte sind 12 cm voneinander entfernt. Wie viele gemeinsame Punkte …?“",
    unterschied="Gleiche Lage (berühren), aber mit einer falschen Begründung eines Kindes, die nur einen Radius benutzt; geprüft wird, ob man beide Radien zusammen nimmt. Warum kein Schema: Die Fehlbegründung lenkt vom geübten Vergleich ab, man muss sie zurückweisen.")
neu(T, "kreis_lage", "sicherung", "einkleidung", Z(
    "Im Koordinatensystem liegt ein Kreis um M(−6 | 5) mit dem Radius 7. Wie viele gemeinsame Punkte hat der Kreis mit der x-Achse?",
    2, "2", lambda: (lambda d, r: 2 if d < r else (1 if d == r else 0))(abs(5 - 0), 7),
    "Der Abstand von M zur x-Achse ist das Lot von M(−6 | 5) nach unten: 5 Einheiten. "
    "5 ist kleiner als der Radius 7. Also ist die x-Achse eine Sekante und schneidet den Kreis in 2 Punkten.",
    [(5, "Den Abstand 5 als Zahl der Punkte genommen", "5"),
     (0, "Gedacht, der Kreis liege über der x-Achse, weil M über ihr liegt", "0")]),
    form="bruecke", regel=AB, lehrplan=LP, idee="achse_als_gerade", bauplan="d", schema=True, alt=None,
    bestand="themen kreis_lage „Kreis um M(4 | 3) mit r = 3. Die Gerade g ist waagrecht mit y = 5. Wie viele gemeinsame Punkte …?“",
    unterschied="Gleiche Leistung wie im Bestand, nur ist die Gerade die x-Achse selbst. Ich zähle sie als die eine Schema-Aufgabe des Lernziels.")
neu(T, "kreis_lage", "sicherung", "begruenden", W(
    "Zwei Kreise haben denselben Mittelpunkt M, der eine den Radius 2 cm, der andere den Radius 5 cm. Eine Gerade hat von M den Abstand 3 cm. Was ist die Gerade für die beiden Kreise?",
    "Für den kleinen Kreis eine Passante, für den großen eine Sekante",
    [("Eine Sekante für den kleinen, eine Passante für den großen Kreis", "Die Regel umgedreht: Bei 3 cm Abstand ist der kleine Kreis (2 cm) zu klein zum Schneiden", 3 > 2 and 3 < 5),
     ("Für beide Kreise eine Sekante, denn 3 cm sind wenig", "Nicht mit jedem Radius einzeln verglichen; 3 cm ist mehr als 2 cm", 3 > 2),
     ("Für den großen Kreis eine Tangente: 3 cm sind der Unterschied der Radien", "Mit dem Unterschied der Radien verglichen statt mit dem Radius; der große Kreis hat 5 cm", 5 - 2 == 3 != 5)],
    "Vergleiche den Abstand 3 cm mit jedem Radius. Beim kleinen Kreis ist 3 cm größer als 2 cm: Die Gerade verfehlt ihn, sie ist eine Passante. "
    "Beim großen Kreis ist 3 cm kleiner als 5 cm: Die Gerade schneidet ihn zweimal, sie ist eine Sekante.",
    3 > 2 and 3 < 5), regel=AB, lehrplan=LP, idee="ein_abstand_zwei_radien", bauplan="g", schema=False, alt=None,
    bestand="themen kreis_lage „Ein Kreis hat den Radius 2 cm. Eine Gerade hat vom Mittelpunkt den Abstand 1 cm. Was ist die Gerade?“",
    unterschied="Dort ein Kreis und eine Gerade; hier eine Gerade für zwei Kreise mit verschiedenen Radien, mit den Verwechslungen Richtung der Regel und Unterschied der Radien. Warum kein Schema: Kein Bestandsformat mit zwei Kreisen um denselben Mittelpunkt.")
# ═════════ vierecke ═════════
neu(T, "vierecke", "test", "begruenden", Z(
    "Von fünf Vierecken weißt du Folgendes. A: alle Seiten 4 cm, 4 rechte Winkel. B: alle Seiten 4 cm, kein rechter Winkel. C: alle Seiten 4 cm, über die Winkel weißt du nichts. D: Seiten 4 cm, 6 cm, 4 cm, 6 cm, 4 rechte Winkel. E: 4 rechte Winkel, über die Seiten weißt du nichts. Wie viele dieser Vierecke sind sicher eine Raute?",
    3, "3", lambda: sum(1 for seiten_gleich in (True, True, True, False, None) if seiten_gleich is True),
    "Eine Raute hat 4 gleich lange Seiten, auf die Winkel kommt es nicht an. A, B und C haben 4 gleich lange Seiten, sie sind sicher Rauten. A ist dazu ein Quadrat, und ein Quadrat ist auch eine Raute. "
    "D hat verschieden lange Seiten. Bei E weißt du nichts über die Seiten, E ist also nicht sicher eine Raute. Es sind 3.",
    [(2, "A nicht gezählt, weil es ein Quadrat ist; ein Quadrat ist aber auch eine Raute", "3 - 1"),
     (1, "Nur B gezählt: gedacht, eine Raute dürfe keinen rechten Winkel haben, und bei C fehle die Angabe", "1"),
     (4, "Auch E gezählt, obwohl über seine Seiten nichts bekannt ist", "3 + 1")], platz_halten=True),
    regel=DG, lehrplan=LP, idee="sicher_raute_zaehlen", bauplan="f", schema=False, alt=None,
    bestand="themen vierecke (Fehlerbild) „Ein Quadrat ist keine Raute ist falsch“; „Stimmt die Aussage? Jedes Quadrat ist eine Raute.“",
    unterschied="Dort ein Viereck oder eine Aussage; hier fünf Vierecke mit vollständigen, fehlenden und widersprechenden Angaben, und gefragt ist, welche sicher Rauten sind (Quadrat zählt mit, fehlende Angabe zählt nicht). Warum kein Schema: Kein Bestandsformat; man muss „sicher“ von „vielleicht“ trennen. Ersetzt zwei frühere Fassungen (Urteil 1273, Blindlesung: Antwort stand fast wörtlich auf der Karte).")
neu(T, "vierecke", "korrektur", "darstellung", W(
    "Ein Viereck hat 4 gleich lange Seiten und 4 rechte Winkel. Ein Kind nennt es Raute, ein anderes Kind nennt es Quadrat. Welche Antwort stimmt?",
    "Beide haben recht, Quadrat ist aber der genaueste Name.",
    [("Recht hat allein das Kind mit Quadrat: Eine Raute hat keine rechten Winkel.", "Gedacht, eine Raute dürfe keinen rechten Winkel haben; die Raute braucht nur 4 gleich lange Seiten", None),
     ("Recht hat allein das Kind mit Raute: Gleiche Seiten machen eine Raute.", "Die rechten Winkel übersehen; mit ihnen ist der genaueste Name Quadrat", None),
     ("Keines hat recht: Der genaueste Name ist Rechteck, wegen der 4 rechten Winkel.", "Die gleich langen Seiten übersehen; ein Rechteck ist es auch, aber Quadrat ist genauer", None)],
    "Eine Raute hat 4 gleich lange Seiten, das trifft zu. Ein Quadrat hat 4 gleich lange Seiten und 4 rechte Winkel, das trifft auch zu. "
    "Also ist das Viereck eine Raute und ein Quadrat. Der genaueste Name ist Quadrat, weil er mehr über das Viereck sagt.",
    True), regel=DG, lehrplan=LP, idee="quadrat_ist_auch_raute", bauplan="b", schema=False, alt=None,
    bestand="themen vierecke (Fehlerbild) „Ein Quadrat ist keine Raute ist falsch“; „Stimmt die Aussage? Jedes Quadrat ist eine Raute.“",
    unterschied="Dort als Merksatz oder als Aussage zum Prüfen; hier streiten zwei Kinder über den Namen, und die Antwort muss „beide richtig“ mit „genauester Name“ verbinden. Warum kein Schema: Gefragt ist das Urteil über zwei Namen, kein Bestimmen. Ersetzt die erste Fassung (Drachen; Wort nicht in der Erklärung, zu schwer).")
neu(T, "vierecke", "korrektur", "umkehr", W(
    "Im Koordinatensystem liegen A(1 | 1), B(5 | 1) und C(5 | 4). Wo muss D liegen, damit ABCD ein Rechteck wird?",
    "Bei (1 | 4)",
    [("Bei (4 | 1)", "Die beiden Zahlen von D vertauscht: erst x, dann y", None),
     ("Bei (1 | 5)", "Gedacht, alle Seiten müssten 4 lang sein wie [AB]; das wäre ein Quadrat, und [BC] ist nur 3 lang", 4 - 1 == 3),
     ("Bei (4 | 5)", "Von C aus 1 nach links und 1 nach oben gegangen statt von A aus nach oben", None)],
    "[AB] ist waagrecht, [BC] geht von B 3 nach oben. Im Rechteck ist [DA] so lang wie [BC] und liegt gegenüber. "
    "Also geht man von A 3 nach oben: D(1 | 4). Dann ist [CD] waagrecht und 4 lang wie [AB].",
    (5 - 1, 4 - 1) == (5 - 1, 4 - 1)), regel=DG, lehrplan=LP, idee="vierte_ecke_rechteck", bauplan="c", schema=False, alt=None,
    bestand="themen vierecke „ABCD ist ein Parallelogramm mit A(−2 | −6), B(1 | −6) und C(4 | −3). Welche Koordinaten hat D?“ (Lücken, viele)",
    unterschied="Dort Parallelogramm mit schräger Seite, Antwort als Lücken; hier Rechteck mit Wahl, die Ablenker prüfen Reihenfolge der Koordinaten, Rechteck gegen Quadrat und falschen Startpunkt. Warum kein Schema: Andere Figur, andere Fehler; ich halte es für eine Umkehrung (Figur gegeben, Punkt gesucht).")
neu(T, "vierecke", "sicherung", "darstellung", W(
    "Im Koordinatensystem werden A(−3 | −1), B(3 | −1), C(3 | 5) und D(−3 | 5) der Reihe nach verbunden. Welcher Name passt am genauesten zu diesem Viereck?",
    "Quadrat",
    [("Rechteck", "Nur die rechten Winkel gesehen und nicht nachgemessen: [AB] und [BC] sind beide 6 lang", 3 - (-3) == 5 - (-1)),
     ("Raute", "Die gleich langen Seiten gesehen, aber die 4 rechten Winkel übersehen; der genaueste Name ist Quadrat", None),
     ("Ein Viereck ohne besonderen Namen", "Nicht nachgemessen; das Viereck hat 4 gleich lange Seiten und 4 rechte Winkel", None)],
    "[AB] ist waagrecht, die 0 liegt zwischen −3 und 3: 3 + 3 = 6. [BC] geht senkrecht von −1 bis 5: 1 + 5 = 6. Ebenso sind [CD] und [DA] 6 lang. "
    "Die Seiten laufen waagrecht und senkrecht, also hat das Viereck 4 rechte Winkel. 4 gleich lange Seiten und 4 rechte Winkel: ein Quadrat.",
    3 - (-3) == 5 - (-1) == 6), regel=DG, lehrplan=LP, idee="name_aus_koordinaten", bauplan="d", schema=True, alt=None,
    bestand="themen vierecke „Das Viereck ABCD hat die Ecken A(2 | 0), B(6 | 0), C(6 | 5), D(2 | 5). Wie heißt es (genauester Name)?“",
    unterschied="Bestandsformat (genauester Name aus Koordinaten), hier mit Seiten über die Achsen hinweg. Ich zähle sie als die eine Schema-Aufgabe des Lernziels.")
neu(T, "vierecke", "sicherung", "begruenden", W(
    "Welche Eigenschaft haben ein Quadrat und eine Raute immer, ein Rechteck, das kein Quadrat ist, aber nicht?",
    "Vier gleich lange Seiten",
    [("Vier rechte Winkel in den Ecken", "Nur ans Quadrat gedacht; eine Raute hat keinen rechten Winkel, das Rechteck dagegen schon", None),
     ("Genau vier Ecken", "Diese Eigenschaft hat jedes Viereck, auch das Rechteck", None),
     ("Kein rechter Winkel", "Nur an die Raute gedacht; das Quadrat hat 4 rechte Winkel", None)],
    "Quadrat und Raute haben beide 4 gleich lange Seiten. Ein Rechteck, das kein Quadrat ist, hat das nicht. "
    "4 rechte Winkel hat die Raute nicht immer. 4 Ecken hat jedes Viereck. Keinen rechten Winkel hat nur die Raute, das Quadrat nicht.",
    True), regel=DG, lehrplan=LP, idee="gemeinsame_eigenschaft", bauplan="g", schema=False, alt=None,
    bestand="themen vierecke „Welche Aussage stimmt?“; Erklärung vierecke (Tabelle der Eigenschaften)",
    unterschied="Dort wird ein Name bestimmt oder eine Aussage geprüft; hier werden drei Vierecke über ihre Eigenschaften verglichen (gemeinsam bei zweien, fehlt beim dritten). Warum kein Schema: Die Tabelle der Karte muss quer gelesen werden.")
# ═════════ verstehen ═════════
neu(T, "verstehen", "test", "begruenden", W(
    "Aussage: „Jede Gerade, die durch den Mittelpunkt eines Kreises geht, ist eine Sekante dieses Kreises.“ Welche Antwort stimmt?",
    "Sie stimmt: Der Abstand zum Mittelpunkt ist 0, also kleiner als der Radius.",
    [("Sie stimmt nicht: Eine solche Gerade ist eine Tangente.", "Tangente und Sekante verwechselt; eine Tangente ist so weit weg wie der Radius", None),
     ("Man kann es nicht sagen: Ist der Radius kleiner als 1 cm, ist es eine Passante.", "Gedacht, der Abstand hänge vom Radius ab; er ist aber 0, und jeder Radius ist größer als 0", None),
     ("Sie stimmt nur, wenn die Gerade waagrecht ist.", "Gedacht, die Richtung der Geraden zähle; es zählt nur der Abstand zum Mittelpunkt", None)],
    "Geht die Gerade durch den Mittelpunkt, ist ihr Abstand zum Mittelpunkt 0. Der Radius ist größer als 0. "
    "Abstand kleiner als Radius heißt Sekante. Das gilt für jeden Kreis und jede Richtung der Geraden, die Aussage stimmt also immer.",
    True), regel=AB, lehrplan=LP, idee="abstand_null_sekante", bauplan="a", schema=False, alt=None,
    bestand="themen verstehen „Stimmt die Aussage? Eine Tangente schneidet den Kreis in zwei Punkten.“; „Stimmt die Aussage? Eine Gerade mit Abstand 2 cm vom Mittelpunkt eines Kreises mit r = 2 cm ist eine Sekante.“",
    unterschied="Dort wird mit bestimmten Zahlen geprüft; hier gilt die Aussage für alle Kreise, und man muss den Abstand 0 selbst erkennen und begründen, warum kein Gegenbeispiel möglich ist. Warum kein Schema: Kein Maß gegeben, die Begründung ist der Kern.")
neu(T, "verstehen", "korrektur", "umkehr", W(
    "Aussage: „Jedes Viereck mit 4 gleich langen Seiten hat einen rechten Winkel.“ Welches Viereck ist ein Gegenbeispiel?",
    "Eine Raute ohne rechten Winkel",
    [("Ein Quadrat", "Ein Quadrat hat 4 gleich lange Seiten und rechte Winkel; bei ihm stimmt die Aussage", None),
     ("Ein Rechteck mit 8 cm und 2 cm langen Seiten", "Seine Seiten sind nicht alle gleich lang; für dieses Viereck sagt die Aussage nichts", None),
     ("Ein Viereck ohne gleich lange Seiten", "Für ein Viereck ohne gleich lange Seiten sagt die Aussage nichts; es ist kein Gegenbeispiel", None)],
    "Ein Gegenbeispiel muss 4 gleich lange Seiten haben und trotzdem keinen rechten Winkel. "
    "Das ist eine Raute ohne rechten Winkel. Das Quadrat erfüllt die Aussage; Rechteck und Viereck ohne gleich lange Seiten haben die 4 gleich langen Seiten gar nicht.",
    True), regel=DG, lehrplan=LP, idee="gegenbeispiel_muss_voraussetzung_haben", bauplan="c", schema=False, alt=None,
    bestand="themen verstehen „Jemand behauptet: Ein Viereck mit zwei rechten Winkeln ist immer ein Rechteck. Welches Gegenbeispiel widerlegt das?“; rollend-12 „Tom behauptet: Jedes Viereck mit vier gleich langen Seiten ist ein Quadrat …“",
    unterschied="Dort andere Aussagen; hier „4 gleich lange Seiten ⇒ rechter Winkel“, und zwei Ablenker erfüllen die Voraussetzung gar nicht (kein Gegenbeispiel). Warum kein Schema: Man muss Voraussetzung und Folgerung getrennt prüfen. Ersetzt die erste Fassung mit „Parallelogramm“ (Wort nicht in der Erklärung).")
neu(T, "verstehen", "korrektur", "umkehr", W(
    "Lea zeichnet drei Kreise mit verschiedenen Radien und zu jedem eine Gerade mit 2 cm Abstand vom Mittelpunkt. Jedes Mal ist es eine Sekante. Lea sagt: „Eine Gerade mit 2 cm Abstand vom Mittelpunkt ist immer eine Sekante.“ Welche Antwort stimmt?",
    "Sie irrt sich: Bei einem Radius von 1 cm trifft die Gerade den Kreis nicht, sie ist eine Passante.",
    [("Sie hat recht: Drei passende Beispiele mit verschiedenen Radien genügen.", "Gedacht, Beispiele beweisen eine „immer“-Aussage", None),
     ("Das stimmt: 2 cm sind ein sehr kleiner Abstand vom Mittelpunkt.", "Nicht mit dem Radius verglichen; ob 2 cm klein ist, hängt vom Radius ab", 2 > 1),
     ("Man kann es nicht wissen: Es gibt unendlich viele Kreise mit verschiedenen Radien.", "Nicht gesehen, dass ein einziges Gegenbeispiel genügt", 2 > 1)],
    "Ob die Gerade eine Sekante ist, hängt vom Radius ab: Der Abstand muss kleiner sein als der Radius. Bei einem Kreis mit 1 cm Radius ist 2 cm mehr als der Radius, die Gerade ist eine Passante. "
    "Dieses eine Gegenbeispiel widerlegt Leas Aussage. Ihre drei Beispiele hatten wohl alle einen Radius über 2 cm.",
    2 > 1), regel=AB, lehrplan=LP, idee="beispiele_reichen_nicht", bauplan="b", schema=False, alt=None,
    bestand="themen verstehen (Erklärung) „Eine immer-Aussage mit einem passenden Beispiel beweisen wollen reicht nicht“; rollend-4 „Kim prüft die Aussage … Zeile 1 …“",
    unterschied="Dort im Zeilenformat oder an Vierecken; hier an Kreis und Gerade, und gefragt ist, was aus Leas Beispielen folgt. Warum kein Schema: Gefragt ist das Urteil über den Beweis.")
neu(T, "verstehen", "sicherung", "darstellung", W(
    "Aussage: „Jeder Punkt, der rechts von der y-Achse liegt, liegt auch über der x-Achse.“ Welcher Punkt ist ein Gegenbeispiel?",
    "P(4 | −2)",
    [("Q(−4 | 2)", "Q liegt links von der y-Achse; für ihn sagt die Aussage nichts", None),
     ("R(2 | 4)", "R liegt rechts von der y-Achse und über der x-Achse; bei ihm stimmt die Aussage", None),
     ("S(−2 | −4)", "S liegt unter der x-Achse, aber links von der y-Achse; für ihn sagt die Aussage nichts", None)],
    "Ein Gegenbeispiel muss rechts von der y-Achse liegen (erste Zahl größer als 0) und nicht über der x-Achse (zweite Zahl nicht größer als 0). "
    "Nur P(4 | −2) erfüllt beides: 4 nach rechts, 2 nach unten.",
    True), regel=AB, lehrplan=LP, idee="punkt_als_gegenbeispiel", bauplan="d", schema=True, alt=None,
    bestand="rollend-12 „Mia behauptet: Jeder Punkt mit negativer x-Koordinate liegt unter der x-Achse. In der Tabelle stehen sechs Punkte …“; themen verstehen „Stimmt die Aussage? Der Punkt (6 | −7) liegt unter der x-Achse.“",
    unterschied="Ähnlich zu rollend-12 (andere Aussage, vier Punkte statt Tabelle). Weil jeder Punkt nur eingesetzt wird, zähle ich sie als die eine Schema-Aufgabe des Lernziels.")
neu(T, "verstehen", "sicherung", "begruenden", W(
    "Aussage: „Halbiert man einen stumpfen Winkel, entstehen zwei spitze Winkel.“ Welche Antwort stimmt?",
    "Sie stimmt immer: Die Hälfte von weniger als 180° ist weniger als 90°.",
    [("Sie stimmt nie: Die Hälften eines stumpfen Winkels sind wieder stumpf.", "Gedacht, die Winkelart bleibe beim Halbieren gleich; 120° : 2 = 60° ist spitz", 120 // 2 < 90),
     ("Sie stimmt manchmal: Bei 100° ja, bei 170° bleibt mehr als 90°.", "Falsch halbiert; 170° : 2 = 85° ist auch spitz", 170 / 2 < 90),
     ("Sie stimmt nicht: Ein Gegenbeispiel ist 200°.", "200° ist überstumpf, nicht stumpf; für ihn sagt die Aussage nichts", 200 > 180)],
    "Ein stumpfer Winkel ist größer als 90° und kleiner als 180°. Seine Hälfte ist größer als 45° und kleiner als 90°, also spitz. "
    "Das gilt für jeden stumpfen Winkel, zum Beispiel 170° : 2 = 85°. 200° ist kein stumpfer Winkel und darum kein Gegenbeispiel.",
    all(w / 2 < 90 for w in range(91, 180))), regel=WI, lehrplan=LP, idee="winkel_halbieren", bauplan="f", schema=False, alt=None,
    bestand="themen verstehen „Stimmt die Aussage? Ein Winkel von 96° ist spitz.“; „Stimmt die Aussage? Ein Winkel von 220° ist stumpf.“",
    unterschied="Dort wird ein einzelner Winkel eingeordnet; hier gilt eine Aussage für alle stumpfen Winkel, und ein Ablenker nennt ein Gegenbeispiel, das die Voraussetzung nicht erfüllt. Warum kein Schema: Kein Winkel gegeben, die Grenzen 90° und 180° müssen halbiert werden.")
