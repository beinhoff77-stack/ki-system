from kern_erg import Bau

B = Bau("gleichungen.formeln", "M8 1 Funktion und Term (Formeln nach einer Größe auflösen, Umstellungen prüfen, fehlende Maße)", {
    "zwei_schritte": "Die Übungen stellen Formeln mit Plus und Mal in zwei Schritten um und setzen ein.",
    "einsetzen": "Die Übungen stellen eine Formel um und setzen Zahlen mit Einheiten ein.",
})
ZF = "In welcher Zeile steckt der erste Fehler, und "

# ---------------- zwei_schritte ----------------
B.auswahl("zwei_schritte", "test", 3, "begruenden", None,
          "Für Taxifahrten gilt K = G + p · s: K sind die Gesamtkosten in €, G die Grundgebühr in €, p der Preis für 1 km in € und s die Strecke in km. Ben stellt die Formel nach s um und schreibt s = K : p − G : p. Welche Aussage stimmt?",
          ["Ben hat recht, denn K − G durch p zu teilen heißt, K und G einzeln durch p zu teilen und abzuziehen.",
           "Ben hat sich geirrt, denn die Grundgebühr G darf beim Umstellen nicht durch p geteilt werden, nur K.",
           "Ben hat sich geirrt, denn beim Umstellen darf die Größe p nur einmal in der Formel vorkommen.",
           "Ben hat sich geirrt, denn mit K = 20, G = 4 und p = 2 ergibt seine Formel 6 km, die richtige Umstellung aber 8 km."],
          0,
          {1: "das bekannte Fehlbild s = K : p − G wiedererkannt, aber nicht gesehen, dass bei Ben auch G durch p geteilt wird",
           2: ("eine erfundene Regel, nach der p nur einmal vorkommen darf", "20 : 2 − 4 : 2"),
           3: ("die Probe falsch gerechnet: 20 : 2 − 4 = 6 (G nicht durch p geteilt), bei Ben ist es 20 : 2 − 4 : 2 = 8", "20 : 2 − 4")},
          "Richtig ist s = (K − G) : p. Teilt man K − G durch p, teilt man beide Teile: (K − G) : p = K : p − G : p. Probe mit K = 20, G = 4, p = 2: (20 − 4) : 2 = 8 und 20 : 2 − 4 : 2 = 10 − 2 = 8. Falsch wäre s = K : p − G; das ergäbe 20 : 2 − 4 = 6.")["idee"] = "aequivalenz|Bens Umstellung K : p − G : p ist gleichwertig zu (K − G) : p"
B.luecken("zwei_schritte", "korrektur", 2, "fehler", "fehler_detektiv",
          "Für ein Rechteck mit den Seiten a und b gilt U = 2 · a + 2 · b; U ist der Umfang in cm. Ein Kind will b ausrechnen, wenn a = 8 cm und U = 30 cm sind. Zeile 1: Zuerst wird 2 · a abgezogen: U − 2 · a = 2 · b. Zeile 2: Dann wird durch 2 geteilt: b = (U − a) : 2. Zeile 3: Einsetzen ergibt b = (30 − 8) : 2 = 22 : 2 = 11. Zeile 4: Die Seite b ist 11 cm lang. " + ZF + "wie lang ist b richtig?",
          "Fehler in Zeile □, richtig: b = □ cm", [2, 7], ["2", "(30 − 2 · 8) : 2"],
          [(1, 3, "3", "Zeile 3 gewählt, weil dort die falsche Zahl 11 erscheint; der Fehler steckt aber schon in Zeile 2"),
           (2, 11, "(30 − 8) : 2", "mit der falschen Umstellung weitergerechnet"),
           (2, 14, "30 − 2 · 8", "nur 2 · a abgezogen und das Teilen durch 2 vergessen")],
          "Zeile 1 stimmt. In Zeile 2 ist aus 2 · a nur a geworden: richtig ist b = (U − 2 · a) : 2. Mit Zahlen: b = (30 − 16) : 2 = 14 : 2 = 7. Probe: 2 · 8 + 2 · 7 = 30.")["idee"] = "fehler|Fehler-Detektiv: beim Teilen geht der Faktor 2 bei a verloren"
B.luecken("zwei_schritte", "korrektur", 2, "rueckwaerts", "umkehren",
          "Zwei Zahlenrätsel mit natürlichen Zahlen. Rätsel A: Man verdoppelt eine Zahl und addiert dann 6. Das Ergebnis ist 30. Rätsel B: Man addiert zu einer Zahl zuerst 6 und verdoppelt dann. Das Ergebnis ist 30. Wie heißt die gesuchte Zahl bei Rätsel A, und wie heißt sie bei Rätsel B?",
          "Rätsel A: □, Rätsel B: □", [12, 9], ["(30 − 6) : 2", "30 : 2 − 6"],
          [(1, 9, "30 : 2 − 6", "bei Rätsel A zuerst durch 2 geteilt und dann 6 abgezogen: die Reihenfolge der Rückwärts-Schritte vertauscht"),
           (1, 18, "(30 + 6) : 2", "bei Rätsel A statt der Umkehrung (minus 6) noch einmal plus 6 gerechnet"),
           (2, 12, "(30 − 6) : 2", "bei Rätsel B zuerst 6 abgezogen und dann halbiert: die Reihenfolge der Rückwärts-Schritte vertauscht"),
           (2, 18, "(30 + 6) : 2", "bei Rätsel B die Umkehrung des Addierens falsch herum gerechnet")],
          "Rückwärts rechnet man in umgekehrter Reihenfolge. Rätsel A: zuletzt wurde 6 addiert, also zuerst 30 − 6 = 24, dann 24 : 2 = 12. Rätsel B: zuletzt wurde verdoppelt, also zuerst 30 : 2 = 15, dann 15 − 6 = 9. Probe A: 2 · 12 + 6 = 30. Probe B: (9 + 6) · 2 = 30.")["idee"] = "umkehr|zwei Rätsel mit gleichen Schritten in anderer Reihenfolge"
B.auswahl("zwei_schritte", "sicherung", 2, "begruenden", None,
          "Im Kletterpark gilt K = G + p · h: K sind die Kosten in €, G die Grundgebühr in €, p der Preis für 1 Stunde in € und h die Zeit in Stunden. Mara zahlt 30 € bei G = 6 € und p = 4 €. Sie rechnet h = 30 : 4 − 6 = 1,5 und merkt, dass 1,5 Stunden zu wenig sind. Warum muss man die 6 € zuerst abziehen, bevor man durch 4 € teilt?",
          ["Weil nur 24 der 30 € zu den Stunden gehören; die Grundgebühr wird schon für 0 Stunden bezahlt.",
           "Weil in jeder Rechnung das Minus vor dem Geteilt gerechnet wird, nicht umgekehrt.",
           "Weil man beim Umstellen mit der kleineren Zahl beginnt, und 6 ist die kleinste Zahl der Aufgabe.",
           "Weil die 6 € und die 4 € zusammengehören; man teilt zuerst durch 4 + 6 = 10 und rechnet dann weiter."],
          0,
          {1: "eine falsche Rechenregel behauptet: Mal und Geteilt werden vor Plus und Minus gerechnet",
           2: "eine erfundene Regel „mit der kleinsten Zahl beginnen“",
           3: ("die beiden Preise zusammengezählt und 30 : (4 + 6) = 3 gerechnet", "30 : (4 + 6)")},
          "In den 30 € stecken die 6 € Grundgebühr. Nur die restlichen 30 − 6 = 24 € gehören zu den Stunden. Diese 24 € teilt man durch 4 € je Stunde: h = 24 : 4 = 6 Stunden. Probe: 6 + 4 · 6 = 30.")["idee"] = "begruenden|warum die Grundgebühr zuerst abgezogen wird"
B.zahl("zwei_schritte", "sicherung", 3, "parameter", None,
       "Ein Fotoladen berechnet für n Abzüge die Kosten K = G + 0,2 · n: K sind die Kosten in €, G die Grundgebühr in €, und ein Abzug kostet 0,20 €. Normalerweise ist G = 3 €. Mit einem Gutschein sinkt G auf 1 €. Wie viele Abzüge mehr bekommt man mit dem Gutschein für 12 €?",
       10, "(12 − 1) : 0,2 − (12 − 3) : 0,2",
       [(2, "3 − 1", "den Unterschied der Grundgebühren in € als Zahl der Abzüge genommen, ohne durch 0,2 zu teilen"),
        (55, "(12 − 1) : 0,2", "nur die Abzüge mit Gutschein berechnet und nicht den Unterschied zu den Abzügen ohne Gutschein"),
        (45, "(12 − 3) : 0,2", "nur die Abzüge ohne Gutschein berechnet")],
       "Ohne Gutschein: K = 3 + 0,2 · n, also 12 = 3 + 0,2 · n und n = (12 − 3) : 0,2 = 45. Mit Gutschein: n = (12 − 1) : 0,2 = 55. Es sind 55 − 45 = 10 Abzüge mehr. Die gesparten 2 € sind 2 : 0,2 = 10 Abzüge.")["idee"] = "was_waere_wenn|Gebühr sinkt, Zahl der Abzüge ändert sich um Ersparnis durch Preis"

# ---------------- einsetzen ----------------
B.zahl("einsetzen", "test", 3, "transfer", "anwenden",
       "Für die Geschwindigkeit gilt v = s : t (v in km/h, s in km, t in h). Zur Erinnerung: Die Durchschnittsgeschwindigkeit einer ganzen Fahrt ist die ganze Strecke geteilt durch die ganze Fahrzeit. Ein Lieferwagen fährt 60 km zu einem Lager und denselben Weg zurück. Hin fährt er mit 30 km/h, zurück mit 20 km/h. Wie groß ist seine Durchschnittsgeschwindigkeit auf der ganzen Fahrt (Hinweg und Rückweg zusammen)?",
       24, "(60 + 60) : (60 : 30 + 60 : 20)",
       [(25, "(30 + 20) : 2", "den Mittelwert der beiden Geschwindigkeiten gebildet, obwohl die Zeiten verschieden lang sind"),
        (12, "60 : (60 : 30 + 60 : 20)", "nur die einfache Strecke 60 km durch die ganze Zeit geteilt"),
        (50, "30 + 20", "die beiden Geschwindigkeiten addiert")],
       "Die Zeiten folgen aus t = s : v: Hin 60 : 30 = 2 h, zurück 60 : 20 = 3 h. Ganze Strecke 60 + 60 = 120 km, ganze Zeit 2 + 3 = 5 h. Damit v = 120 : 5 = 24 km/h. Der Mittelwert 25 km/h stimmt nicht, denn der Lieferwagen ist bei 20 km/h länger unterwegs.",
       einheit="km/h")["idee"] = "transfer|Durchschnittsgeschwindigkeit aus Strecke und Zeiten bei zwei Tempi"
B.luecken("einsetzen", "korrektur", 2, "fehler", "fehler_detektiv",
          "Eine Wanderin geht 3 000 m weit, ihre Geschwindigkeit ist 6 km/h. Ein Kind berechnet die Gehzeit t. Zeile 1: Gegeben sind s = 3 000 m und v = 6 km/h, gesucht ist die Zeit t. Zeile 2: Umgestellt gilt t = s : v. Zeile 3: Einsetzen ergibt t = 3 000 : 6 = 500. Zeile 4: Es sind also 500 Stunden. " + ZF + "wie viele Minuten dauert die Wanderung richtig?",
          "Fehler in Zeile □, richtig: □ Minuten", [3, 30], ["3", "3 : 6 · 60"],
          [(1, 4, "4", "Zeile 4 gewählt, weil dort das unmögliche Ergebnis steht; entstanden ist es aber schon beim Einsetzen in Zeile 3"),
           (2, 500, "3 000 : 6", "mit den Zahlen aus der Aufgabe weitergerechnet, ohne m in km umzuwandeln"),
           (2, 50, "0,5 · 100", "die Zeit 0,5 h richtig berechnet, aber als 50 Minuten statt 30 Minuten umgerechnet")],
          "Zeile 3 ist falsch: s steht in m, v in km/h. Mit s = 3 km ergibt sich t = 3 : 6 = 0,5 h. Das sind 0,5 · 60 = 30 Minuten. Die Einheit des Ergebnisses (500 Stunden für eine Wanderung) zeigt den Fehler.")["idee"] = "fehler|Fehler-Detektiv: Meter und Kilometer gemischt eingesetzt"
B.zahl("einsetzen", "korrektur", 2, "parameter", None,
       "Für die Geschwindigkeit gilt v = s : t (v in km/h, s in km, t in h). Ein Radfahrer fährt gleichmäßig. Bei 12 km/h braucht er für eine Strecke 3 Stunden. Wie viele Stunden braucht er für dieselbe Strecke bei 18 km/h?",
       2, "12 · 3 : 18",
       [(4.5, "3 · 18 : 12", "geglaubt, dass die Zeit im selben Verhältnis wächst wie die Geschwindigkeit"),
        (9, "3 + 18 − 12", "die größere Geschwindigkeit als Zuwachs auf die Zeit gerechnet"),
        (36, "12 · 3", "nur die Strecke berechnet und nicht durch 18 geteilt")],
       "Die Strecke ist s = v · t = 12 · 3 = 36 km. Umgestellt gilt t = s : v. Bei 18 km/h ist t = 36 : 18 = 2 Stunden. Mit 18 km/h braucht er für diese Strecke weniger Zeit als mit 12 km/h.",
       einheit="h")["idee"] = "was_waere_wenn|schneller fahren, gleiche Strecke, kürzere Zeit"
B.auswahl("einsetzen", "sicherung", 2, "begruenden", None,
          "Für die Dichte eines Körpers gilt ρ = m : V: ρ ist die Dichte in g/cm³, m die Masse in g und V das Volumen in cm³. Ein Kind will die Masse m berechnen und schreibt m = ρ : V. Woran erkennt man schon an den Einheiten, dass das nicht stimmen kann?",
          ["Nur wenn man ρ mit V malnimmt, kürzen sich die cm³ weg, und es bleibt g übrig.",
           "Die Einheit g kommt in ρ : V nicht vor, deshalb kann nur eine Zahl ohne Einheit herauskommen.",
           "Eine Masse ergibt sich nur aus Größen mit gleicher Einheit, und ρ und V haben verschiedene Einheiten.",
           "Beim Umstellen ändert sich die Einheit der gesuchten Größe nicht, deshalb müsste m dann g/cm³ haben."],
          0,
          {1: "übersehen, dass g in der Einheit g/cm³ der Dichte steckt",
           2: "eine erfundene Regel, nach der man nur Größen mit gleicher Einheit verbinden darf",
           3: "die Einheit der gesuchten Größe mit der Einheit aus der Ausgangsformel verwechselt"},
          "Die Dichte hat die Einheit g/cm³. Teilt man sie noch durch cm³, entsteht g/cm⁶, keine Masse. Malnehmen mit V in cm³ ergibt g/cm³ · cm³ = g. Richtig ist m = ρ · V. Beispiel: ρ = 2 g/cm³ und V = 5 cm³ geben m = 10 g.")["idee"] = "einheiten|Einheit des Ergebnisses prüft die Umstellung"
B.luecken("einsetzen", "sicherung", 3, "transfer", "anwenden",
          "Für ein rechteckiges Beet mit der Länge l und der Breite b gilt: Der Umfang ist u = 2 · (l + b), die Fläche ist A = l · b (Längen in m, A in m²). Ein Beet ist 6 m lang. Der Zaun rings um das Beet ist 26 m lang. Wie breit ist das Beet, und wie groß ist seine Fläche?",
          "Breite □ m, Fläche □ m²", [7, 42], ["26 : 2 − 6", "6 · (26 : 2 − 6)"],
          [(1, 20, "26 − 6", "vom Umfang nur die Länge abgezogen"),
           (1, 13, "26 : 2", "nur durch 2 geteilt und die Länge nicht abgezogen"),
           (2, 156, "6 · 26", "die Länge mit dem Umfang statt mit der Breite malgenommen"),
           (2, 78, "6 · (26 : 2)", "die Länge mit l + b statt mit b malgenommen")],
          "Aus u = 2 · (l + b) folgt u : 2 = l + b, also b = u : 2 − l = 26 : 2 − 6 = 13 − 6 = 7 m. Fläche A = l · b = 6 · 7 = 42 m². Probe: 2 · (6 + 7) = 26.")["idee"] = "zusammenhang|erst Umfangsformel nach b umstellen, dann Fläche"
