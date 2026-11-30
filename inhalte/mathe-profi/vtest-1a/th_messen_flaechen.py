T = "messen.flaechen"
AU = "id.flaeche_raum.auslegen"
RE = "id.flaeche_raum.aus_dem_rechteck"
LP = "M5 4"
# Welle 3 (01.12.), Klasse 5: Verstehens-Aufgaben zu messen.flaechen, je Lernziel 1 Test, 2 Korrektur, 2 Sicherung.
# Gewählt (bericht-welle3-messen.flaechen.md): einheitsquadrate, einheiten, zerlegen, verstehen (Muster VRVRVRV).
# ═════════ einheitsquadrate ═════════
neu(T, "einheitsquadrate", "test", "rueckwaerts", Z(
    "Ein Rechteck ist aus Einheitsquadraten gelegt, es hat 3 Reihen. Nun werden 2 weitere Reihen gleicher Länge angelegt. Danach besteht das Rechteck aus 35 Einheitsquadraten. Aus wie vielen bestand es vorher?",
    21, "3 * (35 // (3 + 2))", lambda: next(3 * q for q in range(1, 50) if 5 * q == 35),
    "Nach dem Anlegen hat das Rechteck 3 + 2 = 5 Reihen. 35 Quadrate in 5 Reihen sind 35 : 5 = 7 Quadrate pro Reihe. "
    "Vorher waren es 3 Reihen zu je 7: 3 · 7 = 21 Einheitsquadrate.",
    [(7, "Die Zahl der Quadrate pro Reihe genannt statt aller Quadrate: 35 : 5", "35 // 5"),
     (33, "Die 2 Reihen wie 2 einzelne Quadrate abgezogen: 35 − 2", "35 - 2"),
     (14, "Nur die 2 neuen Reihen gezählt: 2 · 7", "2 * (35 // 5)")], einheit="Einheitsquadrate"),
    regel=AU, lehrplan=LP, idee="reihen_rueckwaerts", bauplan="c", schema=False, alt=None,
    bestand="rollend-4 „Ein Rechteck wird mit Quadraten von 1 cm² ausgelegt. In jede Reihe passen 6 Quadrate. Insgesamt sind es 42 …“",
    unterschied="Dort ist die Zahl pro Reihe gegeben; hier muss sie aus dem vergrößerten Rechteck erschlossen und dann auf das alte zurückgerechnet werden. Warum kein Schema: Zwei Schritte rückwärts, „Reihen mal Quadrate pro Reihe“ muss man selbst anwenden.")
neu(T, "einheitsquadrate", "korrektur", "umkehr", Z(
    "Ein Kind sagt: „In ein Rechteck, das 7 cm lang und 4 cm breit ist, passen 11 Einheitsquadrate mit 1 cm Seitenlänge, denn 7 + 4 = 11.“ Wie viele passen wirklich hinein?",
    28, "7 * 4", lambda: len([(i, j) for i in range(7) for j in range(4)]),
    "In eine Reihe passen 7 Einheitsquadrate, und es gibt 4 Reihen. Reihen mal Quadrate pro Reihe: 4 · 7 = 28. "
    "Das Kind hat nur eine Reihe und eine Spalte gezählt.",
    [(11, "Wie das Kind Länge und Breite addiert", "7 + 4"),
     (22, "Den Rand gezählt statt die Fläche: 2 · (7 + 4)", "2 * (7 + 4)")]),
    regel=AU, lehrplan=LP, idee="plus_statt_mal", bauplan="b", schema=False, alt=None,
    bestand="themen einheitsquadrate (Fehlerbild) „5 + 3 = 8 cm² ist falsch“; rollend-3 „Pia rechnet 5 + 3 + 5 + 3 = 16 …“",
    unterschied="Gleiche Fehlvorstellung wie im Bestand mit anderen Zahlen; das zweite Fehlbild (Rand gezählt) trennt Umfang und Fläche. Warum kein Schema: Der Fehlweg des Kindes ist gegeben und muss berichtigt werden.")
neu(T, "einheitsquadrate", "korrektur", "umkehr", Z(
    "Ein Rechteck ist 5 cm breit und mit 45 Einheitsquadraten von 1 cm Seitenlänge ausgelegt. Wie viele Zentimeter ist es lang?",
    9, "45 // 5", lambda: next(l for l in range(1, 100) if l * 5 == 45),
    "In jede Reihe entlang der Länge passt ein Quadrat je Zentimeter. Bei 5 cm Breite gibt es 5 Reihen. "
    "45 Quadrate in 5 Reihen sind 45 : 5 = 9 Quadrate pro Reihe, also ist das Rechteck 9 cm lang. Probe: 5 · 9 = 45.",
    [(40, "Die Breite abgezogen statt geteilt: 45 − 5", "45 - 5"),
     (225, "Mit der Breite malgenommen statt geteilt: 45 · 5", "45 * 5")], einheit="cm"),
    form="umkehren", regel=AU, lehrplan=LP, idee="laenge_aus_flaeche", bauplan="c", schema=False, alt=None,
    bestand="rollend-4 „Ein Rechteck wird mit Quadraten von 1 cm² ausgelegt. In jede Reihe passen 6 Quadrate. Insgesamt sind es 42 …“",
    unterschied="Dort ist die Zahl pro Reihe gegeben; hier die Breite, und man muss sie als Zahl der Reihen deuten, bevor man teilt. Warum kein Schema: Umkehrung mit Deutung der Breite.")
neu(T, "einheitsquadrate", "sicherung", "einkleidung", Z(
    "Ein Albumblatt ist 12 cm lang und 9 cm breit. Es wird ohne Lücken mit Stickern beklebt, die 1 cm lang und 1 cm breit sind. Wie viele Sticker passen auf das Blatt?",
    108, "12 * 9", lambda: len([(i, j) for i in range(12) for j in range(9)]),
    "In eine Reihe passen 12 Sticker, es gibt 9 Reihen. 9 · 12 = 108 Sticker. Der Flächeninhalt ist 108 cm².",
    [(21, "Länge und Breite addiert: 12 + 9", "12 + 9"),
     (42, "Den Rand gezählt: 2 · (12 + 9)", "2 * (12 + 9)")], einheit="Sticker"),
    form="bruecke", regel=AU, lehrplan=LP, idee="sticker_auslegen", bauplan="h", schema=True, alt=None,
    bestand="themen einheitsquadrate (Test) „Ein Rechteck ist 5 cm lang und 2 cm breit. Wie viele Quadrate …“",
    unterschied="Gleiche Leistung wie der Test des Bestands, eingekleidet. Ich zähle sie als die eine Schema-Aufgabe des Lernziels.")
neu(T, "einheitsquadrate", "sicherung", "begruenden", W(
    "Rechteck A ist 6 cm lang und 4 cm breit. Rechteck B ist 8 cm lang und 3 cm breit. Beide werden mit Einheitsquadraten von 1 cm Seitenlänge ausgelegt. Welche Aussage stimmt?",
    "A und B brauchen gleich viele Quadrate, denn 4 mal 6 ist so viel wie 3 mal 8.",
    [("B braucht mehr Quadrate, denn 8 Quadrate pro Reihe sind mehr als 6.", "Nur auf die Länge geschaut; B hat dafür weniger Reihen", 8 * 3 == 6 * 4),
     ("A braucht mehr Quadrate, denn 4 Reihen sind mehr als 3 Reihen.", "Nur auf die Zahl der Reihen geschaut; A hat dafür weniger Quadrate pro Reihe", 6 * 4 == 8 * 3),
     ("A braucht weniger Quadrate, denn 6 plus 4 ist weniger als 8 plus 3.", "Länge und Breite addiert statt Reihen mal Quadrate pro Reihe", 6 + 4 < 8 + 3 and 6 * 4 == 8 * 3)],
    "A: 4 Reihen zu je 6 Quadraten, 4 · 6 = 24. B: 3 Reihen zu je 8 Quadraten, 3 · 8 = 24. "
    "Beide brauchen 24 Einheitsquadrate, sie haben denselben Flächeninhalt, obwohl sie verschieden aussehen.",
    6 * 4 == 8 * 3), regel=AU, lehrplan=LP, idee="verschieden_aber_gleich_gross", bauplan="g", schema=False, alt=None,
    bestand="rollend-12 „Ein Rechteck besteht aus 6 Reihen mit je 12 Einheitsquadraten. Weg A … Weg B …“",
    unterschied="Dort ein Rechteck auf zwei Wegen; hier zwei verschiedene Rechtecke verglichen, die Ablenker achten nur auf Länge oder nur auf Reihen. Alle Optionen begründen mit „denn“. Warum kein Schema: Vergleich statt Berechnung einer Fläche.")
# ═════════ einheiten ═════════
neu(T, "einheiten", "test", "transfer", Z(
    "Wie viele dm² Unterschied sind zwischen den Flächen 3 m² und 250 dm²?",
    50, "3 * 100 - 250", lambda: abs(3 * 100 - 250),
    "Bei Flächen ist die Umrechnungszahl 100: 1 m² = 100 dm², also 3 m² = 300 dm². "
    "300 dm² − 250 dm² = 50 dm². 3 m² ist die größere Fläche.",
    [(220, "3 m² als 30 dm² gerechnet (Umrechnungszahl 10): 250 − 30", "250 - 3 * 10"),
     (2750, "Mit der Umrechnungszahl 1 000 gerechnet: 3 000 − 250", "3 * 1000 - 250")], einheit="dm²"),
    regel=AU, lehrplan=LP, idee="flaechen_vergleichen_mit_100", bauplan="g", schema=False, alt=None,
    bestand="themen einheiten (Test) „Rechne um: 29 ha = ? m²“; rollend-3 „Nenne eine Fläche in ganzen dm², die größer als 2,5 m² …“",
    unterschied="Dort wird umgerechnet; hier zwei Flächen in verschiedenen Einheiten verglichen, die falsche Umrechnungszahl 10 dreht sogar die Größenordnung um. Warum kein Schema: Vergleich mit Entscheidung, welche Zahl die Umrechnung trägt.")
neu(T, "einheiten", "korrektur", "umkehr", Z(
    "Ein Kind rechnet: 5 m² = 50 dm². Wie viele dm² sind 5 m² wirklich?",
    500, "5 * 100", lambda: 5 * 10 * 10,
    "Ein Quadrat mit 1 m Seite ist 10 dm lang und 10 dm breit. Hinein passen 10 Reihen zu je 10, also 100 Quadrate von 1 dm². "
    "Darum ist 1 m² = 100 dm² und 5 m² = 500 dm². Das Kind hat mit 10 gerechnet wie bei Längen.",
    [(50, "Wie das Kind mit der Umrechnungszahl 10 gerechnet", "5 * 10"),
     (5000, "Mit der Umrechnungszahl 1 000 gerechnet", "5 * 1000")], einheit="dm²"),
    regel=AU, lehrplan=LP, idee="zehn_statt_hundert", bauplan="b", schema=False, alt=None,
    bestand="themen einheiten (Fehlerbild) „1 m² = 10 dm² ist falsch“; rollend-4 „Kim rechnet 4 m² in dm² um …“",
    unterschied="Gleiche Fehlvorstellung wie im Bestand, hier mit vorgegebenem falschem Ergebnis; das zweite Fehlbild (1 000) trennt eine andere Verwechslung. Warum kein Schema: Der Fehlweg ist gegeben, man muss die Umrechnungszahl begründet berichtigen.")
neu(T, "einheiten", "korrektur", "darstellung", Z(
    "Eine Fliese ist 2 dm lang und 2 dm breit. Man legt sie mit kleinen Quadraten aus, die 1 cm lang und 1 cm breit sind. Wie viele kleine Quadrate passen auf die Fliese?",
    400, "20 * 20", lambda: len([(i, j) for i in range(20) for j in range(20)]),
    "2 dm = 20 cm. In eine Reihe passen 20 kleine Quadrate, und es gibt 20 Reihen: 20 · 20 = 400. "
    "Anders gerechnet: Die Fliese hat 2 · 2 = 4 dm², und 1 dm² = 100 cm², also 400 cm².",
    [(40, "Die 4 dm² mit 10 statt mit hundert umgerechnet", "2 * 2 * 10"),
     (80, "Nur die kleinen Quadrate am Rand gezählt: 4 · 20", "4 * 20")]),
    form="bruecke", regel=AU, lehrplan=LP, idee="hundert_im_bild", bauplan="d", schema=False, alt=None,
    bestand="themen einheiten (Erklärung) „Ein Quadrat mit 1 m Seite legst du mit Quadraten von 1 dm aus“; rollend-3 „Warum ist die Umrechnungszahl bei Flächen 100 und nicht 10?“",
    unterschied="Dort zwischen m² und dm²; hier zwischen dm² und cm² mit einer Fliese von 2 dm Seite, das Bild muss selbst gedacht werden. Warum kein Schema: Kein Umrechnen nach Regel, sondern Auslegen.")
neu(T, "einheiten", "sicherung", "einkleidung", Z(
    "Ein Feld ist 6 ha groß. Zur Erinnerung: ha heißt Hektar und a heißt Ar, beides sind Flächeneinheiten aus der Reihe km², ha, a, m². Wie viele a sind das?",
    600, "6 * 100", lambda: 6 * 100,
    "Bei Flächen ist jeder Schritt mal 100: 1 ha = 100 a. Also sind 6 ha = 600 a.",
    [(60, "Mit der Umrechnungszahl 10 gerechnet", "6 * 10"),
     (6000, "Mit der Umrechnungszahl 1 000 gerechnet", "6 * 1000")], einheit="a"),
    form="verfahren_waehlen", regel=AU, lehrplan=LP, idee="hektar_in_ar", bauplan="d", schema=True, alt=None,
    bestand="themen einheiten (Test) „Rechne um: 29 ha = ? m²“",
    unterschied="Geübte Umrechnung mit einem Schritt. Ich zähle sie als die eine Schema-Aufgabe des Lernziels.")
neu(T, "einheiten", "sicherung", "transfer", Z(
    "Ein Quadrat ist 3 dm lang und 3 dm breit. Wie viele cm² groß ist es?",
    900, "30 * 30", lambda: (3 * 10) * (3 * 10),
    "Erst die Seite: 3 dm = 30 cm. Dann die Fläche: 30 cm · 30 cm = 900 cm². "
    "Anderer Weg: 3 · 3 = 9 dm², und 1 dm² = 100 cm², also 9 · 100 = 900 cm².",
    [(90, "Die Fläche 9 dm² mit 10 statt mit hundert umgerechnet", "9 * 10"),
     (300, "Nur die Seite mit 100 malgenommen und nicht quadriert: 3 · 100", "3 * 100")], einheit="cm²"),
    form="zwei_wege", regel=AU, lehrplan=LP, idee="laenge_und_flaeche_umrechnen", bauplan="e", schema=False, alt=None,
    bestand="rollend-3 „1 m² = ① dm², also 3 m² = 3 · ① = ② dm² …“",
    unterschied="Dort wird schrittweise mit vorgegebenen Lücken umgerechnet; hier ist nur die Seite in dm gegeben, und man muss Längen- und Flächenumrechnung selbst trennen. Warum kein Schema: Zwei mögliche Wege, keiner vorgegeben.")
# ═════════ zerlegen ═════════
neu(T, "zerlegen", "test", "rueckwaerts", Z(
    "Ein Rechteck ist 9 m lang und 6 m breit. An einer Ecke wird ein quadratisches Stück herausgeschnitten. Übrig bleiben 45 m². Wie viele Meter ist eine Seite des herausgeschnittenen Quadrats lang?",
    3, "3", lambda: next(s for s in range(1, 7) if 9 * 6 - s * s == 45),
    "Ergänzen: Das ganze Rechteck hat 9 · 6 = 54 m². Herausgeschnitten wurden 54 − 45 = 9 m². "
    "Ein Quadrat mit 9 m² hat die Seite 3 m, denn 3 · 3 = 9.",
    [(9, "Die Fläche des Quadrats genannt statt seiner Seite: 9 · 6 − 45", "9 * 6 - 45"),
     (81, "Die herausgeschnittenen 9 m² als Seite genommen und noch einmal quadriert", "9 * 9")], einheit="m"),
    regel=RE, lehrplan=LP, idee="ergaenzen_rueckwaerts", bauplan="c", schema=False, alt=None,
    bestand="rollend-3 „Aus einem Rechteck von 10 cm mal 6 cm wird an einer Ecke ein kleineres Rechteck herausgeschnitten (ganze Zentimeter) …“",
    unterschied="Dort wird die übrige Fläche gesucht oder ein Rechteck gewählt; hier ist die übrige Fläche gegeben und die Seite des fehlenden Quadrats gesucht (ergänzen, dann rückwärts). Warum kein Schema: Umkehrung des Ergänzens, die Fläche muss in eine Seite zurückgeführt werden.")
neu(T, "zerlegen", "korrektur", "umkehr", Z(
    "Eine L-Form entsteht aus einem Rechteck 6 m × 5 m, aus dem an einer Ecke ein Stück 2 m × 2 m fehlt. Ein Kind rechnet für die Fläche 6 · 5 · 2 · 2 = 120. Wie viele m² hat die L-Form wirklich?",
    26, "6 * 5 - 2 * 2", lambda: sum(1 for i in range(6) for j in range(5) if not (i >= 4 and j >= 3)),
    "Ergänzen: Das ganze Rechteck hat 6 · 5 = 30 m². Das fehlende Stück hat 2 · 2 = 4 m². "
    "30 − 4 = 26 m². Jedes Rechteck hat nur eine Länge und eine Breite; alle Zahlen malzunehmen ergibt keine Fläche.",
    [(120, "Wie das Kind alle Zahlen malgenommen", "6 * 5 * 2 * 2"),
     (34, "Das fehlende Stück dazugezählt statt abgezogen: 30 + 4", "6 * 5 + 2 * 2")], einheit="m²"),
    regel=RE, lehrplan=LP, idee="alle_seiten_mal_fehler", bauplan="b", schema=False, alt=None,
    bestand="themen zerlegen (Fehlerbild) „Alle Seiten der L-Form malnehmen ist falsch“; rollend-3 „Aus einem Rechteck von 8 m mal 6 m wird an einer Ecke ein Rechteck von 3 m mal 2 m herausgeschnitten …“",
    unterschied="Dort Fehlerbild oder zwei Wege; hier ein vorgegebener Fehlweg mit allen Zahlen und das Fehlbild „dazuzählen statt abziehen“. Warum kein Schema: Der Fehlweg ist gegeben, man muss das Ergänzen selbst wählen.")
neu(T, "zerlegen", "korrektur", "darstellung", Z(
    "Eine L-Form besteht aus einem Rechteck 7 m × 2 m und einem Rechteck 3 m × 4 m, das links genau auf dem unteren Rechteck steht. Ergänzt man sie, entsteht ein Rechteck 7 m × 6 m. Wie viele m² hat das Stück, das beim Ergänzen dazukommt?",
    16, "7 * 6 - (7 * 2 + 3 * 4)", lambda: (7 - 3) * (6 - 2),
    "Zerlegt hat die L-Form 7 · 2 + 3 · 4 = 14 + 12 = 26 m². Ergänzt ist das Rechteck 7 · 6 = 42 m². "
    "Dazu kommt 42 − 26 = 16 m². Das ist das Stück rechts oben, 4 m × 4 m.",
    [(26, "Die Fläche der L-Form genannt statt des ergänzten Stücks", "7 * 2 + 3 * 4"),
     (28, "Nur das untere Rechteck abgezogen: 7 · 6 − 7 · 2", "7 * 6 - 7 * 2")], einheit="m²"),
    form="zwei_wege", regel=RE, lehrplan=LP, idee="zerlegen_und_ergaenzen_verbinden", bauplan="d", schema=False, alt=None,
    bestand="themen zerlegen (Erklärung) „Zerlegen in Rechtecke und addieren oder ergänzen und abziehen“",
    unterschied="Dort zwei Wege für die Fläche; hier wird gefragt, wie groß das ergänzte Stück ist, sodass beide Wege zusammen gedacht werden müssen. Warum kein Schema: Das ergänzte Stück ist nicht direkt gegeben.")
neu(T, "zerlegen", "sicherung", "einkleidung", Z(
    "Ein Zimmer hat die Form eines L. Man kann den Boden in ein Rechteck 6 m × 4 m und ein Rechteck 2 m × 3 m zerlegen. Wie viele m² Teppich braucht man für den ganzen Boden?",
    30, "6 * 4 + 2 * 3", lambda: 24 + 6,
    "Zerlegen und addieren: 6 · 4 = 24 m² und 2 · 3 = 6 m². Zusammen 24 + 6 = 30 m².",
    [(15, "Alle Seiten addiert: 6 + 4 + 2 + 3", "6 + 4 + 2 + 3"),
     (144, "Alle Seiten malgenommen: 6 · 4 · 2 · 3", "6 * 4 * 2 * 3")], einheit="m²"),
    form="verfahren_waehlen", regel=RE, lehrplan=LP, idee="zerlegt_addieren", bauplan="h", schema=True, alt=None,
    bestand="rollend-4 „Eine L-förmige Fläche wird in zwei Rechtecke zerlegt: eines ist 6 m mal 3 m, das andere 2 m mal 4 m …“",
    unterschied="Gleiche Leistung wie rollend-4, andere Zahlen und Einkleidung. Ich zähle sie als die eine Schema-Aufgabe des Lernziels.")
neu(T, "zerlegen", "sicherung", "begruenden", W(
    "Zwei Kinder berechnen dieselbe L-Form. Das eine zerlegt sie und bekommt 38 m², das andere ergänzt sie und bekommt 42 m². Was stimmt?",
    "Mindestens eines hat sich verrechnet, denn die Fläche hängt nicht vom Rechenweg ab.",
    [("Es können beide recht haben, denn Ergänzen zählt das dazugedachte Stück mit.", "Vergessen, dass das dazugedachte Stück am Ende wieder abgezogen wird", None),
     ("Die Fläche liegt dazwischen, denn man muss beide Ergebnisse mitteln.", "Gedacht, aus zwei Ergebnissen werde der Mittelwert genommen; richtig ist genau eine Fläche", None),
     ("Das zweite hat recht, denn beim Zerlegen zählt man leicht ein Stück nicht mit.", "Einen möglichen Fehler für sicher gehalten; auch beim Ergänzen kann man sich verrechnen", None)],
    "Zerlegen zählt die Teile zusammen, Ergänzen nimmt ein Rechteck und zieht das fehlende Stück wieder ab. Beide berechnen dieselbe Fläche. "
    "Kommen zwei verschiedene Zahlen heraus, hat sich mindestens eines der Kinder verrechnet.",
    True), regel=RE, lehrplan=LP, idee="beide_wege_gleich", bauplan="a", schema=False, alt=None,
    bestand="themen zerlegen (Erklärung) „Beide Wege ergeben dasselbe“; rollend-3 „Weg A (ergänzen) … Weg B …“",
    unterschied="Dort werden beide Wege gerechnet; hier wird aus zwei verschiedenen Ergebnissen geschlossen, ohne die Figur zu kennen. Alle Optionen begründen mit „denn“. Warum kein Schema: Kein Rechnen möglich, nur ein Urteil.")
# ═════════ verstehen ═════════
neu(T, "verstehen", "test", "begruenden", W(
    "Aussage: „Rechtecke mit gleichem Umfang haben auch denselben Flächeninhalt.“ Bei welchem Paar von Rechtecken ist der Umfang gleich, der Flächeninhalt aber verschieden?",
    "5 cm × 4 cm und 8 cm × 1 cm",
    [("6 cm × 2 cm und 4 cm × 3 cm", "Hier ist der Flächeninhalt gleich (12 cm²), aber der Umfang verschieden (16 cm und 14 cm)", 6 * 2 == 4 * 3 and 2 * (6 + 2) != 2 * (4 + 3)),
     ("5 cm × 4 cm und 10 cm × 2 cm", "Hier ist der Flächeninhalt gleich (20 cm²), der Umfang verschieden (18 cm und 24 cm)", 5 * 4 == 10 * 2 and 2 * (5 + 4) != 2 * (10 + 2)),
     ("6 cm × 2 cm und 2 cm × 6 cm", "Das ist zweimal dasselbe Rechteck, nur gedreht; Umfang und Fläche sind gleich", None)],
    "5 cm × 4 cm: Umfang 18 cm, Fläche 20 cm². 8 cm × 1 cm: Umfang 18 cm, Fläche 8 cm². Gleicher Umfang, verschiedene Fläche. "
    "Bei den anderen Paaren ist entweder der Umfang verschieden oder beides gleich.",
    2 * (5 + 4) == 2 * (8 + 1) and 5 * 4 != 8 * 1), regel=RE, lehrplan=LP, idee="umfang_gleich_flaeche_nicht", bauplan="f", schema=False, alt=None,
    bestand="rollend-3 „Zwei Rechtecke haben beide den Umfang 20 cm …“; Erklärung verstehen (zwei Gärten mit 16 m Zaun)",
    unterschied="Dort wird gerechnet, ein Beispiel genannt oder das Beispiel der Karte (Umfang 16) gezeigt; hier aus vier Paaren mit neuen Zahlen das eine gewählt, bei dem die Bedingung (gleicher Umfang) erfüllt ist und die Folgerung (gleiche Fläche) nicht; zwei Ablenker vertauschen Umfang und Fläche. Warum kein Schema: Für jedes Paar sind beide Größen zu prüfen und zu trennen.")
neu(T, "verstehen", "korrektur", "umkehr", Z(
    "Ein Rechteck ist 5 m lang und 3 m breit. Länge und Breite werden verdoppelt. Ein Kind sagt: „Dann wird auch die Fläche doppelt so groß.“ Wie viele m² hat das neue Rechteck wirklich?",
    60, "10 * 6", lambda: (2 * 5) * (2 * 3),
    "Das neue Rechteck ist 10 m lang und 6 m breit: 10 · 6 = 60 m². Das alte hatte 5 · 3 = 15 m². "
    "60 ist viermal 15: Doppelte Länge und Breite ergeben die vierfache Fläche.",
    [(30, "Wie das Kind die alte Fläche verdoppelt: 2 · 5 · 3", "2 * 5 * 3"),
     (32, "Den Umfang des neuen Rechtecks berechnet: 2 · (10 + 6)", "2 * (10 + 6)")], einheit="m²"),
    regel=RE, lehrplan=LP, idee="verdoppeln_vervierfacht", bauplan="b", schema=False, alt=None,
    bestand="themen verstehen (Fehlerbild) „Doppelte Seiten, doppelte Fläche ist falsch“; rollend-12 „Bei einem Rechteck mit 5 cm Länge und 7 cm Breite werden Länge und Breite verdoppelt …“",
    unterschied="Ähnlich zu rollend-12, hier mit der Behauptung eines Kindes und gefragt nach der neuen Fläche (nicht nach dem Faktor). Warum kein Schema: Die Behauptung lenkt ab.")
neu(T, "verstehen", "korrektur", "darstellung", Z(
    "Ein Garten ist 9 m lang und 5 m breit. Ein Kind rechnet für den Zaun ringsherum 9 · 5 = 45 m. Wie viele Meter Zaun braucht man wirklich?",
    28, "2 * 9 + 2 * 5", lambda: 2 * (9 + 5),
    "Der Zaun läuft am Rand entlang: Das ist der Umfang, eine Länge. u = 2 · 9 + 2 · 5 = 18 + 10 = 28 m. "
    "9 · 5 = 45 ist die Fläche des Gartens in m², kein Zaun in Metern.",
    [(45, "Wie das Kind die Fläche statt des Umfangs berechnet", "9 * 5"),
     (14, "Nur zwei Seiten addiert: 9 + 5", "9 + 5")], einheit="m"),
    form="bruecke", regel=RE, lehrplan=LP, idee="rand_oder_flaeche", bauplan="d", schema=False, alt=None,
    bestand="themen sachaufgaben (Fehlerbild) „Für den Zaun 12 · 7 = 84 rechnen ist falsch“",
    unterschied="Dort als Merksatz einer anderen Etappe; hier mit vorgegebenem Fehlweg und dem zweiten Fehlbild „halber Umfang“. Warum kein Schema: Man muss die Größe (Rand oder Fläche) selbst wählen.")
neu(T, "verstehen", "sicherung", "mehrschritt", Z(
    "Ein Rechteck ist 7 cm lang und 3 cm breit. Ein zweites Rechteck hat denselben Umfang und ist 6 cm lang. Berechne zuerst den Umfang des ersten Rechtecks. Wie viele Zentimeter ist das zweite breit?",
    4, "(2 * 7 + 2 * 3) // 2 - 6", lambda: next(b for b in range(1, 20) if 2 * (6 + b) == 2 * (7 + 3)),
    "Umfang des ersten Rechtecks: 2 · 7 + 2 · 3 = 20 cm. Das zweite hat auch 20 cm, also Länge und Breite zusammen 10 cm. "
    "10 − 6 = 4 cm. Probe: 2 · 6 + 2 · 4 = 20.",
    [(14, "Vom ganzen Umfang statt vom halben abgezogen: 20 − 6", "2 * 7 + 2 * 3 - 6"),
     (3, "Gedacht, die Breite bleibe gleich", "3")], einheit="cm"),
    form="verfahren_waehlen", regel=RE, lehrplan=LP, idee="breite_aus_gleichem_umfang", bauplan="c", schema=True, alt=None,
    bestand="rollend-12 „Ein Quadrat und ein Rechteck haben denselben Flächeninhalt von 36 cm² …“",
    unterschied="Ähnliche Bauart (eine Größe gleich, eine Seite gesucht), hier mit dem Umfang. Weil der Weg über den Umfang direkt ist, zähle ich sie als die eine Schema-Aufgabe des Lernziels.")
neu(T, "verstehen", "sicherung", "parameter", Z(
    "Ein Rechteck hat den Umfang 20 cm. Länge und Breite sind ganze Zentimeter; auch ein Quadrat zählt hier als Rechteck. Wie viele cm² hat das Rechteck mit dem größten Flächeninhalt?",
    25, "5 * 5", lambda: max(l * (10 - l) for l in range(1, 10)),
    "Länge und Breite ergeben zusammen 10 cm. Möglich sind 9 × 1 (9 cm²), 8 × 2 (16 cm²), 7 × 3 (21 cm²), 6 × 4 (24 cm²) und 5 × 5 (25 cm²). "
    "Am größten ist das Quadrat mit 25 cm². Gleicher Umfang heißt also nicht gleiche Fläche.",
    [(100, "Den halben Umfang mit sich selbst malgenommen: 10 · 10", "10 * 10"),
     (9, "Das längste Rechteck gewählt: 9 × 1", "9 * 1")], einheit="cm²"),
    regel=RE, lehrplan=LP, idee="groesste_flaeche_bei_festem_umfang", bauplan="f", schema=False, alt=None,
    bestand="rollend-3 „Nenne Länge und Breite (ganze Zentimeter) eines Rechtecks mit dem Umfang 24 cm und einer Fläche von weniger als …“",
    unterschied="Dort ein Rechteck unter einer Grenze; hier alle Rechtecke mit festem Umfang geprüft und das mit der größten Fläche gesucht. Warum kein Schema: Man muss alle Fälle bilden und vergleichen.")
