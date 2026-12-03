from kern_erg import Bau

B = Bau("gleichungen.formeln", "M8 1 Funktion und Term (Formeln nach einer Größe auflösen, Umstellungen prüfen, fehlende Maße)", {
    "zwei_schritte": "Die Übungen stellen Formeln mit Plus und Mal in zwei Schritten um und setzen ein.",
    "einsetzen": "Die Übungen stellen eine Formel um und setzen Zahlen mit Einheiten ein.",
})
ZF = "In welcher Zeile steckt der erste Fehler, und "

# ---------------- zwei_schritte ----------------
B.zahl("zwei_schritte", "test", 3, "transfer", None,
       "Für Taxifahrten gilt K = G + p · s (K Kosten in €, G Grundgebühr, p Preis für 1 km, s Strecke in km). Bei 5 km zahlt man 17 €, bei 8 km zahlt man 26 €. Wie groß ist die Grundgebühr G?",
       2, "17 − (26 − 17) : (8 − 5) · 5",
       [(3, "(26 − 17) : (8 − 5)", "den Preis je km als Grundgebühr angegeben"),
        (12, "17 − 5", "vom Preis nur die Strecke abgezogen, ohne den Preis je km zu bestimmen"),
        (9, "26 − 17", "den Unterschied der Preise als Grundgebühr genommen")],
       "Von 5 km auf 8 km sind es 3 km mehr, der Preis steigt von 17 € auf 26 €, also um 9 €. Das sind 9 : 3 = 3 € für 1 km (p = 3). Bei 5 km gilt 17 = G + 3 · 5, also G = 17 − 15 = 2 €. Probe: 2 + 3 · 8 = 26.",
       einheit="€")["idee"] = "umkehr|aus zwei Fahrten Preis je km und Grundgebühr bestimmen"
B.luecken("zwei_schritte", "korrektur", 2, "fehler", "fehler_detektiv",
          "Für ein Rechteck gilt U = 2 · a + 2 · b (Maße in cm). Ein Kind berechnet b für a = 8 und U = 30.\n" +
          "Zeile 1: Zuerst 2 · a abziehen: U − 2 · a = 2 · b.\nZeile 2: Dann durch 2 teilen: b = (U − a) : 2.\nZeile 3: Einsetzen: b = (30 − 8) : 2 = 22 : 2 = 11.\nZeile 4: Die Seite b ist 11 cm lang.\n" + ZF + "wie lang ist b richtig?",
          "Fehler in Zeile □, richtig: b = □ cm", [2, 7], ["2", "(30 − 2 · 8) : 2"],
          [(1, 3, "3", "Zeile 3 gewählt, weil dort die falsche Zahl 11 erscheint; der Fehler steckt aber schon in Zeile 2"),
           (2, 11, "(30 − 8) : 2", "mit der falschen Umstellung weitergerechnet"),
           (2, 14, "30 − 2 · 8", "nur 2 · a abgezogen und das Teilen durch 2 vergessen")],
          "Zeile 1 stimmt. In Zeile 2 ist aus 2 · a nur a geworden: richtig ist b = (U − 2 · a) : 2. Mit Zahlen: b = (30 − 16) : 2 = 14 : 2 = 7. Probe: 2 · 8 + 2 · 7 = 30.")["idee"] = "fehler|Fehler-Detektiv: beim Teilen geht der Faktor 2 bei a verloren"
_e = B.luecken("zwei_schritte", "korrektur", 2, "rueckwaerts", "umkehren",
          "Zwei Zahlenrätsel, gesucht ist jeweils eine natürliche Zahl (0, 1, 2, 3, …). Die Rätsel stehen in der Tabelle. Wie heißt die gesuchte Zahl bei A, wie bei B?",
          "Rätsel A: □, Rätsel B: □", [12, 9], ["(30 − 6) : 2", "30 : 2 − 6"],
          [(1, 9, "30 : 2 − 6", "bei Rätsel A zuerst durch 2 geteilt und dann 6 abgezogen: die Reihenfolge der Rückwärts-Schritte vertauscht"),
           (1, 18, "(30 + 6) : 2", "bei Rätsel A statt der Umkehrung (minus 6) noch einmal plus 6 gerechnet"),
           (2, 12, "(30 − 6) : 2", "bei Rätsel B zuerst 6 abgezogen und dann halbiert: die Reihenfolge der Rückwärts-Schritte vertauscht"),
           (2, 18, "(30 + 6) : 2", "bei Rätsel B die Umkehrung des Addierens falsch herum gerechnet")],
          "Rückwärts rechnet man in umgekehrter Reihenfolge. Rätsel A: zuletzt wurde 6 addiert, also zuerst 30 − 6 = 24, dann 24 : 2 = 12. Rätsel B: zuletzt wurde verdoppelt, also zuerst 30 : 2 = 15, dann 15 − 6 = 9. Denkhilfe: Schreibe die Schritte vorwärts auf und kehre jeden um, von hinten nach vorn. Probe A: 2 · 12 + 6 = 30. Probe B: (9 + 6) · 2 = 30.")
_e["aufgabe"]["f"]["grafik"] = {"typ": "tabelle", "kopf": ["Rätsel", "Anweisung"], "zeilen": [["A", "Verdopple die Zahl, addiere danach 6. Ergebnis: 30."], ["B", "Addiere zur Zahl zuerst 6, verdopple danach. Ergebnis: 30."]]}
_e["idee"] = "umkehr|zwei Rätsel mit gleichen Schritten in anderer Reihenfolge"
B.auswahl("zwei_schritte", "sicherung", 2, "begruenden", None,
          "Im Kletterpark gilt K = G + p · h: K Kosten, G Grundgebühr, p Preis für 1 Stunde (alles in €), h Zeit in Stunden. Mara zahlt 30 € bei G = 6 € und p = 4 € und rechnet h = 30 : 4 − 6 = 1,5. Warum muss man die 6 € zuerst abziehen, bevor man durch 4 € teilt?",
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
       "Ein Fotoladen rechnet K = G + 0,2 · n (K Kosten in €, G Grundgebühr in €, n Zahl der Bilder zu je 0,20 €). Normal ist G = 3 €, mit Gutschein G = 1 €. Wie viele Bilder mehr bekommt man mit Gutschein für 12 €?",
       10, "(12 − 1) : 0,2 − (12 − 3) : 0,2",
       [(2, "3 − 1", "den Unterschied der Grundgebühren in € als Zahl der Bilder genommen, ohne durch 0,2 zu teilen"),
        (55, "(12 − 1) : 0,2", "nur die Bilder mit Gutschein berechnet und nicht den Unterschied zu den Bildern ohne Gutschein"),
        (45, "(12 − 3) : 0,2", "nur die Bilder ohne Gutschein berechnet")],
       "Ohne Gutschein: K = 3 + 0,2 · n, also 12 = 3 + 0,2 · n und n = (12 − 3) : 0,2 = 45. Mit Gutschein: n = (12 − 1) : 0,2 = 55. Es sind 55 − 45 = 10 Bilder mehr. Die gesparten 2 € sind 2 : 0,2 = 10 Bilder.")["idee"] = "was_waere_wenn|Gebühr sinkt, Zahl der Bilder ändert sich um Ersparnis durch Preis"

# ---------------- einsetzen ----------------
B.zahl("einsetzen", "test", 3, "parameter", None,
       "Für die Fläche eines Dreiecks gilt A = g · h : 2. Ein Dreieck hat die Grundseite 8 cm und die Fläche 24 cm². Ein zweites Dreieck hat eine halb so lange Grundseite und eine doppelt so große Fläche. Wie hoch ist das zweite Dreieck?",
       24, "2 · (2 · 24) : (8 : 2)",
       [(12, "2 · (2 · 24) : 8", "mit der Grundseite 8 cm des ersten Dreiecks gerechnet statt mit der halben"),
        (6, "2 · 24 : 8", "nur die Höhe des ersten Dreiecks berechnet"),
        (96, "(2 · 24) · (8 : 2) : 2", "falsch umgestellt: h = A · g : 2 statt h = 2 · A : g")],
       "Das zweite Dreieck hat die Grundseite 8 : 2 = 4 cm und die Fläche 2 · 24 = 48 cm². Nach h umstellen: h = 2 · A : g = 2 · 48 : 4 = 24 cm. Probe: 4 · 24 : 2 = 48 cm². Gegenprobe über das erste Dreieck: Es hat h = 6 cm, und die Höhe des zweiten ist das Vierfache davon.",
       einheit="cm")["idee"] = "was_waere_wenn|Grundseite halbiert und Fläche verdoppelt: Formel nach h umstellen, Höhe neu bestimmen"
B.luecken("einsetzen", "korrektur", 2, "fehler", "fehler_detektiv",
          "Für ein Rechteck gilt A = a · b (Maße in cm und cm²). Ein Kind berechnet b für A = 48 und a = 6.\n" +
          "Zeile 1: Umgestellt gilt b = A − a.\nZeile 2: Einsetzen: b = 48 − 6.\nZeile 3: Also ist b = 42 cm.\n" + ZF + "wie lang ist b richtig?",
          "Fehler in Zeile □, richtig: b = □ cm", [1, 8], ["1", "48 : 6"],
          [(1, 3, "3", "Zeile 3 gewählt, weil dort das falsche Ergebnis 42 steht; der Fehler steckt aber schon in Zeile 1"),
           (2, 42, "48 − 6", "mit der falschen Umstellung weitergerechnet"),
           (2, 288, "48 · 6", "die Fläche mit der Seite malgenommen statt durch sie geteilt")],
          "Zeile 1 ist falsch: Die Umkehrung des Malnehmens mit a ist das Teilen durch a, also b = A : a. Mit Zahlen: b = 48 : 6 = 8. Probe: 6 · 8 = 48.")["idee"] = "fehler|Fehler-Detektiv: beim Umstellen minus statt geteilt"
B.zahl("einsetzen", "korrektur", 2, "parameter", None,
       "Für die Geschwindigkeit gilt v = s : t (v in km/h, s in km, t in h). Ein Radfahrer fährt gleichmäßig und braucht für eine Strecke bei 12 km/h 3 Stunden. Wie viele Stunden braucht er für dieselbe Strecke bei 18 km/h?",
       2, "12 · 3 : 18",
       [(4.5, "3 · 18 : 12", "geglaubt, dass die Zeit im selben Verhältnis wächst wie die Geschwindigkeit"),
        (9, "3 + 18 − 12", "die größere Geschwindigkeit als Zuwachs auf die Zeit gerechnet"),
        (36, "12 · 3", "nur die Strecke berechnet und nicht durch 18 geteilt")],
       "Die Strecke ist s = v · t = 12 · 3 = 36 km. Umgestellt gilt t = s : v. Bei 18 km/h ist t = 36 : 18 = 2 Stunden. Mit 18 km/h braucht er für diese Strecke weniger Zeit als mit 12 km/h.",
       einheit="h")["idee"] = "was_waere_wenn|schneller fahren, gleiche Strecke, kürzere Zeit"
B.auswahl("einsetzen", "sicherung", 2, "begruenden", None,
          "Aus v = s : t soll s berechnet werden. Welche Umstellung stimmt?",
          ["s = v · t, denn Malnehmen mit t macht das Teilen durch t rückgängig.",
           "s = v : t, denn man teilt beide Seiten der Formel noch einmal durch t.",
           "s = t : v, denn s und v tauschen beim Umstellen einfach die Plätze.",
           "s = v − t, denn das Gegenteil von „durch t“ ist „minus t“."],
          0,
          {1: ("beide Seiten durch t geteilt, obwohl s schon durch t geteilt wird", "60 : 2 : 2"),
           2: "die Plätze von s und v getauscht, ohne die Rechenart zu beachten",
           3: ("das Teilen durch t mit Minus t rückgängig gemacht", "30 − 2")},
          "In v = s : t wird s durch t geteilt. Die Umkehrung des Teilens ist das Malnehmen: s = v · t. Probe: s = 60 km und t = 2 h ergeben v = 30 km/h, und 30 · 2 = 60.")["idee"] = "umkehr|Teilen wird beim Umstellen zum Malnehmen"
B.luecken("einsetzen", "sicherung", 3, "transfer", "anwenden",
          "Für ein rechteckiges Beet gilt u = 2 · (l + b) und A = l · b (u Umfang, l Länge, b Breite in m, A Fläche in m²). Ein Beet ist 6 m lang, der Zaun rings um das Beet 26 m. Wie breit ist das Beet, und wie groß ist seine Fläche?",
          "Breite □ m, Fläche □ m²", [7, 42], ["26 : 2 − 6", "6 · (26 : 2 − 6)"],
          [(1, 20, "26 − 6", "vom Umfang nur die Länge abgezogen"),
           (1, 13, "26 : 2", "nur durch 2 geteilt und die Länge nicht abgezogen"),
           (2, 156, "6 · 26", "die Länge mit dem Umfang statt mit der Breite malgenommen"),
           (2, 78, "6 · (26 : 2)", "die Länge mit l + b statt mit b malgenommen")],
          "Aus u = 2 · (l + b) folgt u : 2 = l + b, also b = u : 2 − l = 26 : 2 − 6 = 13 − 6 = 7 m. Fläche A = l · b = 6 · 7 = 42 m². Probe: 2 · (6 + 7) = 26.")["idee"] = "zusammenhang|erst Umfangsformel nach b umstellen, dann Fläche"
