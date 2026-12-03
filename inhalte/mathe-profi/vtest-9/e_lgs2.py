from kern import Bau

B = Bau("gleichungen.lgs2", "M8 6 Lineare Gleichungssysteme", {
    "pruefen": "Die Übungen setzen ein Zahlenpaar in beide Gleichungen ein und prüfen, ob es passt.",
    "grafisch": "Die Übungen lesen den Schnittpunkt zweier Geraden im Bild ab.",
    "einsetzen": "Die Übungen lösen Systeme mit y = … durch Einsetzen.",
    "gleichsetzen": "Die Übungen lösen Systeme mit zweimal y = … durch Gleichsetzen.",
    "addition": "Die Übungen lösen Systeme durch Addieren der Gleichungen.",
    "verfahren": "Die Übungen wählen das geschickteste Verfahren aus der Form der Gleichungen.",
    "loesbarkeit": "Die Übungen entscheiden, ob ein System keine, eine oder unendlich viele Lösungen hat.",
    "loesung_parameter": "Die Übungen berechnen den Schnittpunkt für gegebene Werte von k und suchen k ohne Lösung.",
    "sachaufgabe": "Die Übungen lösen Textaufgaben mit zwei Unbekannten.",
})
ZF = "In welcher Zeile steckt der erste Fehler, und "


def tab(e, kopf, zeilen):
    e["aufgabe"]["f"]["grafik"] = {"typ": "tabelle", "kopf": kopf, "zeilen": zeilen}


def koord(e, x, y, graphen=None, punkte=None, strecken=None):
    g = {"typ": "koordinaten", "x": x, "y": y}
    if graphen: g["graphen"] = graphen
    if punkte: g["punkte"] = punkte
    if strecken: g["strecken"] = strecken
    e["aufgabe"]["f"]["grafik"] = g


# ---------------- pruefen ----------------
B.luecken("pruefen", "test", 3, "rueckwaerts", None,
          "Das Zahlenpaar (−1 | 4) ist die Lösung des Gleichungssystems I: a · x + y = 1 und II: x − b · y = −9. Welche Zahlen sind a und b?",
          "a = □, b = □", [3, 2], ["(1 − 4) : (−1)", "(−9 + 1) : (−4)"],
          [(1, -3, "(1 − 4) : 1", "das Minus der x-Koordinate −1 übersehen"), (1, -5, "(1 + 4) : (−1)", "die 4 beim Umstellen mit falschem Vorzeichen auf die rechte Seite gebracht"),
           (2, -2, "(−9 + 1) : 4", "das Minus vor b · y übersehen: gerechnet wurde x + b · y = −9"), (2, 8, "−1 + 9", "nach dem Umstellen nicht durch y = 4 geteilt")],
          "Setze x = −1 und y = 4 ein. In I: a · (−1) + 4 = 1, also −a = −3 und a = 3. In II: −1 − b · 4 = −9, also −4b = −8 und b = 2. Probe: I: 3 · (−1) + 4 = 1, II: −1 − 2 · 4 = −9.")["idee"] = "rueckwaerts|fehlende Zahlen aus einem gegebenen Lösungspaar"
B.luecken("pruefen", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind prüft, ob (2 | 4) eine Lösung von I: x + y = 6 und II: 3x − y = 1 ist.\nZeile 1: In I: 2 + 4 = 6. Das stimmt.\nZeile 2: In II: 3 · 2 − 4 = 2, nicht 1. Das stimmt nicht.\nZeile 3: Eine stimmende Gleichung genügt.\nZeile 4: Also ist (2 | 4) die Lösung.\n" + ZF + "wie viele der beiden Gleichungen muss ein Lösungspaar erfüllen?",
          "Fehler in Zeile □, nötig sind □ Gleichungen", [3, 2], ["3", "2"],
          [(1, 4, "4", "Zeile 4 gewählt, weil dort das falsche Ergebnis steht; der Fehler steckt schon in Zeile 3"), (1, 2, "2", "Zeile 2 gewählt, obwohl dort II richtig geprüft wird"),
           (2, 1, "1", "gemeint, eine stimmende Gleichung reiche")],
          "Zeile 1 und 2 sind richtig geprüft: I stimmt, II nicht (3 · 2 − 4 = 2). Der Fehler steckt in Zeile 3: Ein Paar ist nur dann eine Lösung des Systems, wenn es beide Gleichungen erfüllt. Hier erfüllt es nur eine, also ist (2 | 4) keine Lösung.")["idee"] = "fehler|Fehler-Detektiv: eine stimmende Gleichung genügt nicht"
B.auswahl("pruefen", "korrektur", 2, "begruenden", None,
          "Ein Kiosk: 1 Eis und 1 Wasser kosten 3 €, 2 Eis und 1 Wasser kosten 5 €. Mia rät, dass ein Eis und ein Wasser je 1,50 € kosten. Hat Mia recht?",
          ["Nein, denn bei ihren Preisen kosten 2 Eis und 1 Wasser 4,50 € statt 5 €.", "Ja, denn 1,50 € und 1,50 € geben die 3 € aus der ersten Angabe.",
           "Nein, denn bei ihren Preisen kosten 1 Eis und 1 Wasser 3,50 € statt 3 €.", "Ja, denn es genügt, wenn die Preise zu einer der beiden Angaben passen."], 0,
          {1: "nur die erste Angabe geprüft", 2: "1,50 € + 1,50 € falsch gerechnet", 3: "gemeint, eine passende Angabe genüge"},
          "Mia: 1,50 € + 1,50 € = 3 €, das passt zur ersten Angabe. Zur zweiten: 2 · 1,50 € + 1,50 € = 4,50 €, nicht 5 €. Ein Zahlenpaar muss beide Angaben erfüllen, also hat Mia unrecht. Richtig sind Eis 2 € und Wasser 1 €.")["idee"] = "begruenden|ein Zahlenpaar muss beide Angaben erfüllen"
e = B.auswahl("pruefen", "sicherung", 2, "darstellung", "bruecke",
              "Für das System I: x + y = 8, II: 2x − y = 1 hat jemand vier Paare eingesetzt und nur die linken Seiten ausgerechnet. Welches Paar ist die Lösung?",
              ["(2 | 6)", "(3 | 5)", "(4 | 4)", "(5 | 3)"], 1,
              {0: "nur I beachtet: II ergibt −2 statt 1", 2: "nur I beachtet: II ergibt 4 statt 1", 3: "nur I beachtet: II ergibt 7 statt 1"},
              "Die Lösung muss beide rechten Seiten treffen: in I die 8 und in II die 1. In I ergibt jedes Paar 8. In II ergibt nur (3 | 5) die 1: 2 · 3 − 5 = 1.")
tab(e, ["Paar", "I: x + y", "II: 2x − y"], [["(2 | 6)", "8", "−2"], ["(3 | 5)", "8", "1"], ["(4 | 4)", "8", "4"], ["(5 | 3)", "8", "7"]])
e["idee"] = "tabelle|linke Seiten mit beiden rechten Seiten vergleichen"
B.auswahl("pruefen", "sicherung", 3, "begruenden", None,
          "Mia sagt: „Jedes Paar, das I: x + y = 6 erfüllt, ist auch eine Lösung des Systems mit II: x − y = 2.“ Welches Paar zeigt, dass Mia nicht recht hat?",
          ["(5 | 1)", "(4 | 2)", "(3 | 1)", "(2 | 3)"], 0,
          {1: "(4 | 2) erfüllt beide Gleichungen und widerlegt nichts", 2: "(3 | 1) erfüllt II, aber nicht I: es gehört nicht zu den Paaren von I", 3: "(2 | 3) erfüllt keine der beiden Gleichungen"},
          "Gesucht ist ein Paar, das I erfüllt, aber II nicht. (5 | 1): In I 5 + 1 = 6, in II 5 − 1 = 4, nicht 2. (4 | 2) erfüllt beide, (3 | 1) und (2 | 3) erfüllen I nicht.")["idee"] = "gegenbeispiel|Paar erfüllt nur eine Gleichung"

# ---------------- grafisch ----------------
e = B.luecken("grafisch", "test", 3, "darstellung", None,
              "Das Bild zeigt die Geraden zu I: x + y = 6 und zu II. Lies die Lösung des Systems ab und gib die Gleichung von II in der Form y = m · x + t an.",
              "L = {(□ | □)}; II: y = □ · x + □", [3, 3, 2, -3], ["3", "3", "(3 + 3) : 3", "−3"],
              [(1, 6, "6", "den Punkt (6 | 0) von I auf der x-Achse als x-Wert gelesen"), (2, 6, "6", "den y-Wert von I bei x = 0 gelesen"), (3, -2, "−2", "die Gerade II als fallend gelesen, obwohl sie steigt"), (3, 1, "1", "einen Schritt nach rechts und einen nach oben gezählt: Steigung 1"),
               (4, 3, "3", "den y-Wert des Schnittpunkts statt den Achsenabschnitt von II genommen"), (4, 6, "6", "den y-Wert von I bei x = 0 gelesen")],
              "Die Geraden schneiden sich im Punkt (3 | 3), also L = {(3 | 3)}. Die Gerade II trifft die y-Achse bei −3 (t = −3). Von dort geht sie 1 nach rechts und 2 nach oben: m = 2. Also II: y = 2x − 3. Probe in I: 3 + 3 = 6.")
koord(e, [-1, 6], [-5, 7], graphen=[{"art": "linear", "m": -1, "t": 6, "name": "I"}, {"art": "linear", "m": 2, "t": -3, "name": "II", "name_x": 4.5}])
e["idee"] = "ablesen|Lösung und einen weiteren Wert am Bild lesen"
B.luecken("grafisch", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind löst I: 2x + y = 8, II: y = x − 1 grafisch.\nZeile 1: I nach y umgestellt: y = 8 + 2x.\nZeile 2: II steht schon da: y = x − 1.\nZeile 3: Die Geraden schneiden sich bei (−9 | −10).\nZeile 4: Also ist L = {(−9 | −10)}.\n" + ZF + "wie lautet I richtig umgestellt?",
          "Fehler in Zeile □, richtig: y = □x + □", [1, -2, 8], ["1", "−2", "8"],
          [(1, 3, "3", "Zeile 3 gewählt, weil dort der falsche Schnittpunkt steht; der Fehler steckt schon in Zeile 1"), (2, 2, "2", "beim Umstellen das Vorzeichen von 2x nicht gedreht"),
           (3, -8, "−8", "die 8 mit falschem Vorzeichen übernommen"), (3, 4, "8 : 2", "durch 2 geteilt")],
          "In Zeile 1 wird 2x auf die rechte Seite gebracht, dabei dreht sich das Vorzeichen: y = 8 − 2x. Mit y = −2x + 8 und y = x − 1 schneiden sich die Geraden bei (3 | 2). Probe in I: 2 · 3 + 2 = 8.")["idee"] = "fehler|Fehler-Detektiv: beim Umstellen das Vorzeichen nicht gedreht"
e = B.auswahl("grafisch", "korrektur", 2, "darstellung", "bruecke",
              "Das Bild zeigt eine Gerade mit zwei markierten Punkten. Welche Gleichung gehört zu ihr?",
              ["x + y = 4", "x − y = 4", "y − x = 4", "2x + y = 4"], 0,
              {1: "die Gerade durch (0 | −4) und (4 | 0) gewählt: y-Wert bei x = 0 mit falschem Vorzeichen gelesen", 2: "nur den Punkt (0 | 4) geprüft", 3: "nur den Punkt (0 | 4) geprüft"},
              "Beide Punkte müssen passen. (0 | 4): 0 + 4 = 4; (4 | 0): 4 + 0 = 4. Bei x − y = 4 liegt (0 | 4) nicht auf der Geraden. Bei y − x = 4 und 2x + y = 4 passt (4 | 0) nicht.")
koord(e, [-2, 6], [-2, 6], graphen=[{"art": "linear", "m": -1, "t": 4}], punkte=[{"x": 0, "y": 4}, {"x": 4, "y": 0}])
e["idee"] = "darstellung|Gleichung zu einer Geraden im Bild"
e = B.zahl("grafisch", "sicherung", 2, "darstellung", "bruecke",
           "Die Tabelle zeigt für zwei Geraden I und II die y-Werte an einigen Stellen x. Welchen y-Wert hat der Schnittpunkt der beiden Geraden?",
           4, "3 + 1",
           [(3, "3", "den x-Wert des Schnittpunkts angegeben"), (7, "7", "den y-Wert von II bei x = 0 abgelesen")],
           "Im Schnittpunkt haben beide Geraden denselben x- und denselben y-Wert. In der Tabelle sind bei x = 3 beide y-Werte 4. Der Schnittpunkt ist (3 | 4), sein y-Wert ist 4.")
tab(e, ["x", "0", "1", "2", "3", "4", "5"], [["y bei I", "1", "2", "3", "4", "5", "6"], ["y bei II", "7", "6", "5", "4", "3", "2"]])
e["idee"] = "tabelle|Stelle mit gleichen y-Werten finden"
B.auswahl("grafisch", "sicherung", 3, "begruenden", None,
          "Ben zeichnet I: y = −x + 5 und II: y = 2x − 2 und liest den Schnittpunkt S(2 | 3) ab. Lea rechnet zur Kontrolle nach. Was findet sie?",
          ["S liegt auf I, aber auf II liegt S nicht; Ben hat zu grob abgelesen.", "S liegt auf II, aber auf I liegt S nicht; Ben hat zu grob abgelesen.",
           "S liegt auf beiden Geraden; Ben hat richtig abgelesen.", "S liegt auf keiner der beiden Geraden; Ben hat die Geraden falsch gezeichnet."], 0,
          {1: "I und II vertauscht eingesetzt", 2: "nur I eingesetzt und dann die Probe beendet", 3: "beide Einsetzungen falsch gerechnet"},
          "Probe mit (2 | 3): In I: −2 + 5 = 3, das stimmt. In II: 2 · 2 − 2 = 2, nicht 3. S liegt also nur auf I. Abgelesen war nur geschätzt; der echte Schnittpunkt liegt zwischen den Kästchen.")["idee"] = "begruenden|abgelesen ist geschätzt, die Probe entscheidet"

# ---------------- einsetzen ----------------
B.luecken("einsetzen", "test", 3, "rueckwaerts", None,
          "Beim Einsetzungsverfahren wird y = 2x + 1 in II: a · x + y = 21 eingesetzt. Danach steht dort 5x + 1 = 21. Wie groß ist a, und wie lautet die Lösung (x | y)?",
          "a = □; L = {(□ | □)}", [3, 4, 9], ["5 − 2", "(21 − 1) : 5", "2 · 4 + 1"],
          [(1, 5, "5", "den Faktor 5 aus der neuen Gleichung als a genommen"), (1, 7, "5 + 2", "die 2 von 2x addiert statt abgezogen"),
           (2, 20, "21 − 1", "nicht durch 5 geteilt"), (3, 7, "2 · 4 − 1", "das +1 aus y = 2x + 1 als −1 gelesen"), (3, 8, "2 · 4", "das +1 vergessen")],
          "Mit Klammer: a · x + (2x + 1) = 21. Zusammengefasst: (a + 2) · x + 1 = 21. Das ist 5x + 1 = 21, also a + 2 = 5 und a = 3. Dann 5x = 20 und x = 4. y = 2 · 4 + 1 = 9. Probe in II: 3 · 4 + 9 = 21.")["idee"] = "rueckwaerts|Faktor aus der zusammengefassten Gleichung"
B.luecken("einsetzen", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind löst I: y = 4x − 5, II: x + y = 10 mit dem Einsetzungsverfahren.\nZeile 1: In II für y einsetzen: x + (4x − 5) = 10.\nZeile 2: Zusammenfassen: 5x − 5 = 10, also 5x = 15.\nZeile 3: Daraus folgt x = 3.\nZeile 4: y = 4 · 3 − 5 = 7.\nZeile 5: Also ist L = {(7 | 3)}.\n" + ZF + "wie lautet die Lösung richtig?",
          "Fehler in Zeile □, richtig: L = {(□ | □)}", [5, 3, 7], ["5", "3", "7"],
          [(1, 4, "4", "Zeile 4 gewählt, weil dort y berechnet wird; die Rechnung dort stimmt"), (2, 7, "7", "x und y vertauscht notiert, wie in Zeile 5"), (3, 3, "3", "x und y vertauscht notiert, wie in Zeile 5")],
          "Zeile 1 bis 4 stimmen. In Zeile 5 sind die Zahlen vertauscht: Ein Zahlenpaar wird als (x | y) geschrieben, hier (3 | 7). Probe in II: 3 + 7 = 10.")["idee"] = "fehler|Fehler-Detektiv: Paar als (x | y) schreiben"
B.auswahl("einsetzen", "korrektur", 2, "begruenden", "zwei_wege",
          "Tim setzt in I: y = 2x + 1 und II: x + y = 10 den Term 2x + 1 für y in II ein. Lea stellt II nach y um (y = 10 − x) und setzt das in I ein. Wer kommt auf die richtige Lösung?",
          ["Es gelingt beiden, denn beide Wege führen auf x = 3 und y = 7.", "Nur Tim, denn bei ihm steht y schon allein da.",
           "Nur Lea, denn sie hat II nach y umgestellt.", "Keinem von beiden, denn sie setzen in verschiedene Gleichungen ein."], 0,
          {1: "gemeint, nur ein schon aufgelöstes y erlaube das Einsetzen", 2: "gemeint, nur ein selbst umgestellter Term sei brauchbar", 3: "gemeint, beide Gleichungen müssten in derselben Reihenfolge benutzt werden"},
          "Tim: x + (2x + 1) = 10, also 3x = 9, x = 3 und y = 7. Lea: 10 − x = 2x + 1, also 9 = 3x, x = 3 und y = 7. Beide Wege führen auf dieselbe Lösung (3 | 7).")["idee"] = "zwei_wege|Einsetzen in die eine oder die andere Gleichung"
B.zahl("einsetzen", "sicherung", 2, "transfer", None,
       "Mit x = Alter von Ben und y = Alter von Lea gilt: I: y = x + 4 und II: x + y = 30 (Alter in Jahren). Wie alt ist Ben?",
       13, "(30 − 4) : 2",
       [(17, "13 + 4", "das Alter von Lea statt von Ben angegeben"), (15, "30 : 2", "beide gleich alt gerechnet"), (26, "30 − 4", "nach dem Einsetzen nicht durch 2 geteilt")],
       "Für y in II einsetzen: x + (x + 4) = 30. Das ist 2x + 4 = 30, also 2x = 26 und x = 13. Ben ist 13 Jahre alt, Lea 17. Probe: 13 + 17 = 30.", einheit="Jahre")["idee"] = "transfer|Alter mit y = x + 4"
B.auswahl("einsetzen", "sicherung", 3, "darstellung", None,
          "Gegeben: I: y = 5 − 2x, II: 4x − 3y = 7. Setzt man I in II ein, welche Gleichung entsteht?",
          ["4x − 3 · (5 − 2x) = 7", "4x − 3 · 5 − 2x = 7", "4x − (5 − 2x) = 7", "4x − 3 · (5 + 2x) = 7"], 0,
          {1: "die Klammer vergessen: das Minus gilt nur für die 5", 2: "den Faktor 3 vor y vergessen", 3: "das Minus vor 2x in der Klammer verloren"},
          "In II steht 3y. Dafür kommt der ganze Term 5 − 2x in eine Klammer: 4x − 3 · (5 − 2x) = 7. Ohne Klammer würde 3 nur mit der 5 malgenommen.")["idee"] = "zusammenhang|richtig mit Faktor und Klammer einsetzen"

# ---------------- gleichsetzen ----------------
B.luecken("gleichsetzen", "test", 3, "rueckwaerts", None,
          "Zwei Handwerker: A verlangt y = 35x + 20, B verlangt y = 25x + b (x Stunden, y Preis in €). Bei 3 Stunden kosten beide gleich viel. Wie groß ist b, und wie viel € kosten beide dann?",
          "b = □; Preis □ €", [50, 125], ["35 · 3 + 20 − 25 · 3", "35 · 3 + 20"],
          [(1, 20, "20", "den Grundpreis von A als b übernommen"), (1, 100, "125 − 25", "nur eine Stunde von B abgezogen"),
           (2, 105, "35 · 3", "den Grundpreis 20 von A vergessen"), (2, 75, "25 · 3", "den Preis von B ohne b genommen")],
          "Gleich viel heißt: 35 · 3 + 20 = 25 · 3 + b. Links: 105 + 20 = 125. Rechts: 75 + b. Also b = 125 − 75 = 50. Beide kosten 125 €.")["idee"] = "rueckwaerts|fehlenden Grundpreis aus der Gleichheit bestimmen"
B.luecken("gleichsetzen", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind löst I: y = 4x − 3, II: y = x + 6 mit dem Gleichsetzungsverfahren.\nZeile 1: Gleichsetzen: 4x − 3 = x + 6.\nZeile 2: x abziehen: 3x − 3 = 6.\nZeile 3: Die −3 auf die rechte Seite: 3x = 6 − 3 = 3.\nZeile 4: Also x = 1 und y = 1 + 6 = 7.\n" + ZF + "wie lautet die Lösung richtig?",
          "Fehler in Zeile □, richtig: (□ | □)", [3, 3, 9], ["3", "3", "3 + 6"],
          [(1, 4, "4", "Zeile 4 gewählt, weil dort das falsche Paar steht; der Fehler steckt schon in Zeile 3"), (2, 1, "1", "das falsche x aus Zeile 4 übernommen"), (3, 7, "1 + 6", "mit dem falschen x weitergerechnet")],
          "Die −3 wandert mit +3 auf die rechte Seite: 3x = 6 + 3 = 9, also x = 3. Dann y = 3 + 6 = 9. Probe in I: 4 · 3 − 3 = 9.")["idee"] = "fehler|Fehler-Detektiv: beim Umstellen das Vorzeichen nicht gedreht"
e = B.auswahl("gleichsetzen", "korrektur", 2, "darstellung", "bruecke",
              "Verleih A kostet y = 6x + 12, Verleih B kostet y = 9x + 3 (x Stunden, y Preis in €). Man löst die Gleichung 6x + 12 = 9x + 3 und erhält x = 3. Was gibt dieses x an?",
              ["Die Stundenzahl, bei der beide Verleihe gleich viel kosten.", "Den Preis, den beide Verleihe bei 3 Stunden haben.",
               "Die Grundgebühr, die beide Verleihe gemeinsam haben.", "Den Preis pro Stunde, den beide Verleihe gemeinsam haben."], 0,
              {1: "x (Stunden) mit y (Preis) verwechselt", 2: "x als Grundgebühr gelesen", 3: "x als Stundenpreis gelesen"},
              "x steht für die Stunden. Gleichsetzen heißt: Zu welchem x sind die Preise gleich? Bei x = 3 Stunden. Der Preis dort ist y = 6 · 3 + 12 = 30 €; den gibt x nicht an.")
e["idee"] = "darstellung|Lösung der Gleichung in der Sache deuten"
B.zahl("gleichsetzen", "sicherung", 2, "transfer", None,
       "Ben startet 40 m vor Lena. Nach x Sekunden ist Ben bei y = 3x + 40 und Lena bei y = 5x (y in Metern). Nach wie vielen Sekunden holt Lena Ben ein?",
       20, "40 : (5 − 3)",
       [(100, "5 · 20", "den Ort statt die Zeit angegeben"), (8, "40 : 5", "nur durch Lenas Tempo geteilt"), (5, "40 : (3 + 5)", "die Tempi addiert statt abgezogen")],
       "Einholen heißt: Beide sind am selben Ort. Gleichsetzen: 3x + 40 = 5x. Dann 40 = 2x und x = 20. Nach 20 Sekunden. Probe: 3 · 20 + 40 = 100 und 5 · 20 = 100.", einheit="s")["idee"] = "transfer|Einholen als Gleichsetzen"
B.zahl("gleichsetzen", "sicherung", 3, "transfer", "anwenden",
       "Die Geraden I: y = 2x + 1 und II: y = 4x − 5 schneiden sich in S. Für welche Zahl c geht auch III: y = −x + c durch S?",
       10, "7 + 3",
       [(4, "7 − 3", "−x beim Einsetzen mit falschem Vorzeichen auf die andere Seite gebracht"), (7, "7", "den y-Wert von S als c genommen")],
       "Gleichsetzen: 2x + 1 = 4x − 5, also 6 = 2x und x = 3. Dann y = 2 · 3 + 1 = 7, also S(3 | 7). In III: 7 = −3 + c, also c = 10.")["idee"] = "zusammenhang|dritte Gerade durch den Schnittpunkt"

# ---------------- addition ----------------
B.luecken("addition", "test", 3, "rueckwaerts", None,
          "Gegeben: I: 3x + 4y = 18, II: 5x − 2y = 4. Man multipliziert II mit einer Zahl, damit vor y Gegenzahlen stehen, und addiert dann. Mit welcher Zahl wird II multipliziert, welche Zahl steht danach auf der rechten Seite der neuen Gleichung II (vor dem Addieren), und wie groß ist x?",
          "II mal □; rechte Seite der neuen II: □; x = □", [2, 8, 2], ["4 : 2", "4 · 2", "(18 + 8) : (3 + 10)"],
          [(1, -2, "−4 : 2", "das Vorzeichen falsch gewählt: dann stehen 4y und 4y da"), (1, 4, "4", "mit der Zahl vor y in I multipliziert: dann stehen 4y und −8y da"),
           (2, 4, "4", "die rechte Seite nicht mitmultipliziert"), (3, 13, "26 : 2", "durch die Zahl vor II statt durch 13 geteilt")],
          "In I steht +4y, in II −2y. Mit 2 malgenommen wird aus −2y die −4y: II mal 2 ergibt 10x − 4y = 8. Beim Addieren: 13x = 26, also x = 2. Probe: y = 3, und in II: 10 − 6 = 4.")["idee"] = "rueckwaerts|Faktor, rechte Seite und x beim Addieren"
B.luecken("addition", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind löst I: x + 2y = 11, II: 3x − 2y = 1 mit dem Additionsverfahren.\nZeile 1: Vor y stehen 2 und −2: Das sind Gegenzahlen.\nZeile 2: Addieren: x + 3x = 4x, und 2y − 2y = 0.\nZeile 3: Rechts: 11 − 1 = 10, also 4x = 10.\nZeile 4: Das gibt x = 2,5.\n" + ZF + "wie groß ist x richtig?",
          "Fehler in Zeile □, richtig: x = □", [3, 3], ["3", "(11 + 1) : 4"],
          [(1, 4, "4", "Zeile 4 gewählt, weil dort das falsche x steht; der Fehler steckt schon in Zeile 3"), (2, 10, "11 − 1", "das falsche Ergebnis aus Zeile 3 übernommen, nicht durch 4 geteilt"), (2, 12, "11 + 1", "nicht durch 4 geteilt")],
          "Beim Addieren werden auch die rechten Seiten addiert: 11 + 1 = 12, nicht 11 − 1. Also 4x = 12 und x = 3. Dann y = 4. Probe in II: 3 · 3 − 2 · 4 = 1.")["idee"] = "fehler|Fehler-Detektiv: rechte Seite beim Addieren"
B.auswahl("addition", "korrektur", 2, "darstellung", None,
          "Gegeben: I: 3x + 2y = 7, II: x − y = 1. II soll so umgeformt werden, dass beim Addieren mit I die Variable y wegfällt. Welche Umformung ist richtig gerechnet und erreicht das?",
          ["II mal 2: 2x − 2y = 2", "II mal 2: 2x − 2y = 1", "II mal −2: −2x − 2y = −2", "II mal 3: 3x − 3y = 3"], 0,
          {1: "die rechte Seite nicht mitmultipliziert", 2: "beim Malnehmen mit −2 ein Vorzeichen falsch (−2 · (−y) ist +2y)", 3: "richtig gerechnet, aber 2y und −3y heben sich nicht auf"},
          "In I steht 2y, also braucht man in II −2y. Das gibt II mal 2: 2x − 2y = 2, und zwar auch rechts. Dann ist 2y − 2y = 0. Bei „mal 3“ stünde −3y, das hebt 2y nicht auf.")["idee"] = "zusammenhang|Umformung mit Gegenzahlen wählen"
B.zahl("addition", "sicherung", 2, "umkehr", None,
       "Beim Additionsverfahren werden I: 4x + 5y = 23 und II: a · x − 5y = 7 addiert. Es entsteht die Gleichung 10x = 30. Wie groß ist a?",
       6, "10 − 4",
       [(10, "10", "die Zahl vor x der Summengleichung als a genommen"), (14, "10 + 4", "die 4 aus I addiert statt abgezogen")],
       "Beim Addieren stehen bei x die Zahlen 4 und a zusammen: (4 + a) · x. Das soll 10x sein, also 4 + a = 10 und a = 6. Rechts: 23 + 7 = 30 passt dazu.")["idee"] = "umkehr|aus der Summengleichung auf a schließen"
B.auswahl("addition", "sicherung", 3, "begruenden", None,
          "Ben sagt: „Wenn man zwei Gleichungen einfach addiert, fällt immer eine Variable weg.“ Bei welchem System stimmt das nicht?",
          ["I: 2x + 3y = 5 und II: 4x + 3y = 1", "I: x + y = 4 und II: x − y = 2", "I: 3x + 2y = 7 und II: −3x + 5y = 4", "I: x − 4y = 1 und II: 2x + 4y = 8"], 0,
          {1: "hier fällt y weg, kein Gegenbeispiel", 2: "hier fällt x weg, kein Gegenbeispiel", 3: "hier fällt y weg, kein Gegenbeispiel"},
          "Gesucht ist ein System, bei dem sich beim Addieren nichts aufhebt. Bei A: 2x + 4x = 6x und 3y + 3y = 6y, beide bleiben. Bei den anderen stehen Gegenzahlen: y und −y, 3x und −3x, −4y und 4y.")["idee"] = "gegenbeispiel|Addieren hebt nicht immer eine Variable auf"

# ---------------- verfahren ----------------
e = B.luecken("verfahren", "test", 3, "transfer", None,
              "Für jedes System soll das geschickteste Verfahren gewählt werden: 1 = Gleichsetzen, 2 = Einsetzen, 3 = Addieren. Welche Zahl gehört zu A, B und C? Löse dann System C mit diesem Verfahren: Wie groß ist x?",
              "A: □, B: □, C: □; x in C: □", [1, 3, 2, -1], ["1", "3", "2", "(17 − 3 · 5) : (4 − 6)"],
              [(1, 2, "2", "Einsetzen gewählt, obwohl beide y schon allein stehen: Gleichsetzen ist kürzer"), (2, 2, "2", "Einsetzen gewählt: dafür müsste man erst eine Gleichung nach y umstellen"),
               (2, 1, "1", "Gleichsetzen gewählt, obwohl keine Gleichung nach y aufgelöst ist"), (3, 3, "3", "Addieren gewählt, obwohl keine Gegenzahlen da sind"),
               (4, 1, "2 : 2", "beim Zusammenfassen 4x − 6x als 2x gerechnet statt −2x"), (4, -6, "(17 − 5) : (4 − 6)", "die 3 nicht mit der 5 multipliziert")],
              "A: In beiden Gleichungen steht y allein, also gleichsetzen (1). B: Vor y stehen y und −y, das sind Gegenzahlen, also addieren (3). C: Nur in I steht y allein, also einsetzen (2): 4x + 3 · (5 − 2x) = 17, also 4x + 15 − 6x = 17, −2x = 2 und x = −1.")
tab(e, ["System", "I", "II"], [["A", "y = 4x − 1", "y = −x + 9"], ["B", "2x + y = 7", "3x − y = 8"], ["C", "y = 5 − 2x", "4x + 3y = 17"]])
e["idee"] = "zuordnen|Verfahren nach der Form der Gleichungen"
B.luecken("verfahren", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind wählt ein Verfahren für I: y = 2x − 3, II: 3x + 2y = 12.\nZeile 1: In I steht y allein, in II steht auch y.\nZeile 2: Beide Gleichungen enthalten y, also setze ich gleich.\nZeile 3: Ich schreibe 2x − 3 = 3x + 2y.\nZeile 4: Dann habe ich noch eine Gleichung mit x und y.\n" + ZF + "welches Verfahren ist geschickt (1 = Gleichsetzen, 2 = Einsetzen, 3 = Addieren)?",
          "Fehler in Zeile □, geschickt ist □", [2, 2], ["2", "2"],
          [(1, 3, "3", "Zeile 3 gewählt, weil dort die Folge des Fehlers steht; der Fehler steckt schon in Zeile 2"), (2, 1, "1", "Gleichsetzen gewählt, obwohl II nicht nach y aufgelöst ist"),
           (2, 3, "3", "Addieren gewählt, obwohl keine Gegenzahlen da sind")],
          "Gleichsetzen braucht zweimal y = …. In II steht aber 3x + 2y = 12, nicht y = …. Nur in I steht y allein, also ist Einsetzen geschickt: 3x + 2 · (2x − 3) = 12.")["idee"] = "fehler|Fehler-Detektiv: Gleichsetzen braucht zweimal y = …"
B.auswahl("verfahren", "korrektur", 2, "begruenden", "verfahren_waehlen",
          "Gegeben: I: 2x + y = 10, II: 2x − y = 2. Welche Aussage über das geschickteste Verfahren stimmt?",
          ["Addieren, denn y und −y sind Gegenzahlen.", "Gleichsetzen, denn in beiden Gleichungen steht 2x.",
           "Einsetzen, denn in I steht y schon allein.", "Gleichsetzen, denn beide Gleichungen enthalten y."], 0,
          {1: "gleiche Zahl vor x mit Gegenzahlen und mit y = … verwechselt", 2: "gemeint, y stehe in I allein; vor y steht aber nichts außer x-Term", 3: "Gleichsetzen braucht zweimal y = …, hier ist keine Gleichung nach y aufgelöst"},
          "Vor y stehen +1 und −1, das sind Gegenzahlen: Addieren lässt y sofort wegfallen: 4x = 12. In I steht y nicht allein, und Gleichsetzen braucht zweimal y = ….")["idee"] = "verfahren|Gegenzahlen erkennen"
e = B.zahl("verfahren", "sicherung", 2, "transfer", None,
           "Bei wie vielen der vier Systeme stehen vor x oder vor y schon Gegenzahlen, sodass man sofort addieren kann?",
           2, "1 + 1",
           [(3, "2 + 1", "D mitgezählt, weil vor y in beiden Gleichungen dieselbe Zahl 2 steht"), (1, "1", "C übersehen, weil dort 3y und −3y nicht gleich aussehen wie y und −y")],
           "A: y und −y (ja). B: nach y aufgelöst, keine Gegenzahlen (nein). C: 3y und −3y (ja). D: 2y und 2y sind gleich, keine Gegenzahlen; vor x stehen 1 und 3 (nein). Es sind 2 Systeme.")
tab(e, ["System", "I", "II"], [["A", "3x + y = 5", "2x − y = 0"], ["B", "y = x + 1", "y = 2x"], ["C", "4x + 3y = 1", "4x − 3y = 2"], ["D", "x + 2y = 3", "3x + 2y = 5"]])
e["idee"] = "zaehlen|Systeme mit Gegenzahlen"
B.auswahl("verfahren", "sicherung", 3, "begruenden", "zwei_wege",
          "Gegeben: I: x + y = 8, II: 2x + y = 11. Lena sagt: „Man kann hier auch addieren, wenn man zuerst I mit −1 multipliziert.“ Was stimmt?",
          ["Ja: −x − y = −8 zu II addiert ergibt x = 3.", "Ja: −x − y = −8 zu II addiert ergibt y = 3.",
           "Nein: vor y stehen in I und II gleiche Zahlen, also Gegenzahlen.", "Nein: Mal −1 verändert die Lösung des Systems."], 0,
          {1: "beim Addieren fällt y weg und x bleibt: Ergebnis x, nicht y", 2: "gleiche Zahlen vor y sind keine Gegenzahlen; Gegenzahlen entstehen erst nach mal −1", 3: "gemeint, Malnehmen mit −1 ändere die Lösung; für beide Seiten gerechnet bleibt sie gleich"},
          "I mal −1 gibt −x − y = −8. Zu II addiert: (2x − x) + (y − y) = 11 − 8, also x = 3. Dann y = 5. Mal −1 gilt für jedes Glied und ändert die Lösung nicht.")["idee"] = "begruenden|Gegenzahlen durch mal −1 herstellen"

# ---------------- loesbarkeit ----------------
B.luecken("loesbarkeit", "test", 3, "parameter", None,
          "System A: I: y = 3x + 4, II: y = a · x + 7. System B: I: y = 3x + 4, II: y = 3x + b. Für welche Zahl a hat System A keine Lösung, und für welche Zahl b hat System B unendlich viele Lösungen?",
          "a = □; b = □", [3, 4], ["3", "4"],
          [(1, 7, "7", "die Zahl aus II übernommen"), (1, 4, "4", "die Zahl aus I übernommen"), (2, 7, "7", "die Zahl aus II von System A übernommen"), (2, 3, "3", "die Zahl vor x als b genommen")],
          "Damit x beim Gleichsetzen wegfällt, müssen die Zahlen vor x gleich sein. System A: a = 3, dann bleibt 4 = 7, das ist falsch: keine Lösung. System B: 3x + 4 = 3x + b. Für b = 4 steht 4 = 4, das ist immer wahr: unendlich viele Lösungen.")["idee"] = "parameter|Zahlen so wählen, dass x wegfällt"
B.auswahl("loesbarkeit", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind löst I: y = 2x − 4, II: y = 2x + 3 durch Gleichsetzen.\nZeile 1: Gleichsetzen: 2x − 4 = 2x + 3.\nZeile 2: 2x abziehen: −4 = 3.\nZeile 3: Das ist eine falsche Aussage, also gibt es unendlich viele Lösungen.\nZeile 4: Die beiden Geraden liegen also aufeinander.\nIn welcher Zeile steckt der erste Fehler?",
          ["In Zeile 3, weil eine falsche Aussage bedeutet: keine Lösung.", "In Zeile 2, weil man 2x nicht auf beiden Seiten abziehen darf.",
           "In Zeile 1, weil man bei y = … nicht gleichsetzen darf.", "In Zeile 4, weil die beiden Geraden verschieden steil sind."], 0,
          {1: "gemeint, 2x dürfe nur auf einer Seite abgezogen werden", 2: "gemeint, Gleichsetzen sei bei y = … verboten", 3: "Zeile 4 als Fehler gesehen; sie folgt nur aus Zeile 3, und die Geraden sind gleich steil"},
          "Zeile 1 und 2 sind richtig: 2x − 4 = 2x + 3 gibt −4 = 3. Das ist falsch. Eine falsche Aussage heißt keine Lösung, nicht unendlich viele. Zeile 3 ist der erste Fehler; die Geraden sind parallel.")["idee"] = "fehler|Fehler-Detektiv: falsche Aussage heißt keine Lösung"
B.auswahl("loesbarkeit", "korrektur", 2, "umkehr", "umkehren",
          "Die Gerade I hat die Gleichung y = 2x + 1. Gleichung II soll so gewählt werden, dass das System keine Lösung hat. Welche Gleichung passt?",
          ["y = 2x − 3", "y = 2x + 1", "y = 3x + 1", "y = −2x + 1"], 0,
          {1: "dieselbe Gerade gewählt: dann gibt es unendlich viele Lösungen", 2: "gleichen y-Achsenabschnitt gewählt: die Geraden schneiden sich bei x = 0", 3: "das Vorzeichen der Steigung gedreht: die Geraden schneiden sich bei x = 0"},
          "Keine Lösung heißt: Die Geraden sind gleich steil, liegen aber nicht aufeinander. Bei y = 2x − 3 fällt x weg: 2x + 1 = 2x − 3 gibt 1 = −3, falsch. Bei y = 2x + 1 steht 1 = 1, wahr.")["idee"] = "umkehr|zur Aussage ein passendes System finden"
e = B.zahl("loesbarkeit", "sicherung", 2, "transfer", None,
           "Im Bild liegen vier Geraden A, B, C und D. Wie viele der sechs möglichen Paare von Geraden bilden ein System ohne Lösung?",
           2, "1 + 1",
           [(4, "6 − 2", "die Paare gezählt, die sich schneiden"), (1, "1", "nur ein Paar paralleler Geraden gefunden"), (6, "6", "alle Paare gezählt")],
           "Ohne Lösung heißt: parallel. A und B sind gleich steil (fallen nicht), C und D ebenfalls. Das sind 2 Paare. Die übrigen 4 Paare schneiden sich.")
koord(e, [-4, 5], [-5, 6], graphen=[{"art": "linear", "m": 1, "t": 1, "name": "A", "name_x": 3.5}, {"art": "linear", "m": 1, "t": -2, "name": "B", "name_x": 3.9},
                                    {"art": "linear", "m": -1, "t": 3, "name": "C", "name_x": -2.5}, {"art": "linear", "m": -1, "t": -1, "name": "D", "name_x": -3}])
e["idee"] = "zaehlen|parallele Geraden im Bild"
B.auswahl("loesbarkeit", "sicherung", 3, "begruenden", None,
          "Jonas sagt: „Wenn beide Geraden gleich steil sind, hat das System keine Lösung.“ Welches System zeigt, dass das nicht stimmt?",
          ["I: y = 3x + 1 und II: y = 3x + 1", "I: y = 2x + 1 und II: y = 2x − 5", "I: y = x und II: y = −x", "I: y = 4x + 1 und II: y = 4x + 2"], 0,
          {1: "gleich steil und verschoben: hier gibt es keine Lösung, das stützt Jonas", 2: "nicht gleich steil: das System hat eine Lösung und passt nicht zu Jonas' Satz", 3: "gleich steil und verschoben: hier gibt es keine Lösung, das stützt Jonas"},
          "Gesucht sind gleich steile Geraden mit Lösung. Bei I: y = 3x + 1 und II: y = 3x + 1 liegen die Geraden aufeinander: 0 = 0, unendlich viele Lösungen. B und D sind parallel, C ist nicht gleich steil.")["idee"] = "gegenbeispiel|gleich steil und trotzdem Lösungen"

# ---------------- loesung_parameter ----------------
B.luecken("loesung_parameter", "test", 3, "parameter", None,
          "Taxi A: y = 3x + 6, Taxi B: y = k · x (x in km, y in €). Gleichsetzen führt auf (k − 3) · x = 6, also x = 6 : (k − 3). Wie groß ist x für k = 9? Für welches k gibt es keine Lösung? Für welches k ist x = 2?",
          "x = □; k = □; k = □", [1, 3, 6], ["6 : (9 − 3)", "3", "6 : 2 + 3"],
          [(1, 6, "6", "nur die rechte Seite genommen"), (1, 2, "6 : 3", "k nicht eingesetzt, nur durch 3 geteilt"), (2, -3, "−3", "k − 3 = 0 mit falschem Vorzeichen gelöst"),
           (3, 5, "2 + 3", "x = k − 3 gesetzt"), (3, 3, "6 : 2", "k − 3 = 3 gelöst, aber die 3 nicht addiert")],
          "k = 9: x = 6 : (9 − 3) = 1. Keine Lösung gibt es, wenn der Nenner 0 ist: k − 3 = 0, also k = 3. Für x = 2 muss 6 : (k − 3) = 2 sein, also k − 3 = 3 und k = 6.")["idee"] = "parameter|Lösung, verbotenes k und umgekehrt"
B.luecken("loesung_parameter", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind löst I: y = 5x − 3, II: y = k · x + 7 durch Gleichsetzen.\nZeile 1: 5x − 3 = kx + 7.\nZeile 2: kx abziehen und 3 addieren: 5x − kx = 10.\nZeile 3: x ausklammern: (5 + k) · x = 10.\nZeile 4: Also x = 10 : (5 + k).\n" + ZF + "für welche Zahl k gibt es richtig keine Lösung?",
          "Fehler in Zeile □, keine Lösung bei k = □", [3, 5], ["3", "5"],
          [(1, 4, "4", "Zeile 4 gewählt, weil dort die falsche Formel steht; der Fehler steckt schon in Zeile 3"), (2, -5, "−5", "aus dem falschen Faktor 5 + k = 0 geschlossen"), (2, 10, "10", "die rechte Seite als k genommen")],
          "Beim Ausklammern: 5x − kx = (5 − k) · x. Es steht also (5 − k) · x = 10 und x = 10 : (5 − k). Für k = 5 teilt man durch 0: keine Lösung.")["idee"] = "fehler|Fehler-Detektiv: Ausklammern mit dem Minus"
e = B.auswahl("loesung_parameter", "korrektur", 2, "darstellung", "bruecke",
              "Die Tabelle zeigt die Lösung x der Gleichung (k − 2) · x = 12 für einige Werte von k. Was gehört in das Feld mit dem Fragezeichen für k = 2?",
              ["Dort steht „keine Lösung“, denn 0 · x = 12 ist falsch.", "Dort steht 24, denn bei kleinerem k wird x größer.",
               "Dort steht 0, denn k − 2 ist dort 0.", "Dort steht 12, denn bei k = 2 ändert sich nichts."], 0,
              {1: "das Muster der Tabelle weitergeführt", 2: "k − 2 = 0 mit der Lösung x = 0 verwechselt", 3: "den Zähler 12 als Lösung genommen"},
              "x = 12 : (k − 2). Für k = 2 wäre der Nenner 0, und durch 0 teilt man nicht. Die Gleichung hieße 0 · x = 12, das ist für jedes x falsch: keine Lösung.")
tab(e, ["k", "8", "6", "5", "4", "3", "2"], [["x", "2", "3", "4", "6", "12", "?"]])
e["idee"] = "tabelle|Muster endet bei k = 2"
B.zahl("loesung_parameter", "sicherung", 2, "umkehr", None,
       "Die Geraden y = 2x + 1 und y = k · x − 3 schneiden sich bei x = 4. Wie groß ist k?",
       3, "(2 · 4 + 1 + 3) : 4",
       [(1.5, "(2 · 4 + 1 − 3) : 4", "die −3 mit falschem Vorzeichen auf die andere Seite gebracht"), (2.25, "(2 · 4 + 1) : 4", "die −3 vergessen"), (12, "2 · 4 + 1 + 3", "nicht durch 4 geteilt")],
       "Bei x = 4 hat die erste Gerade y = 2 · 4 + 1 = 9. Auch die zweite muss dort 9 haben: 4k − 3 = 9, also 4k = 12 und k = 3.")["idee"] = "umkehr|k aus dem bekannten Schnittpunkt"
B.auswahl("loesung_parameter", "sicherung", 3, "begruenden", None,
          "Taxi A kostet y = 3x + 5, Taxi B kostet y = k · x (x in km, y in €). Beim Gleichsetzen entsteht (k − 3) · x = 5. Was bedeutet das für k = 3, also wenn beide Preise je km um gleich viel steigen?",
          ["Die Taxis haben bei jeder Strecke verschiedene Preise, denn B ist immer genau 5 € billiger als A.", "Die Taxis sind bei 5 km gleich teuer, denn dann ist x = 5 : (k − 3).",
           "Die Taxis sind bei jeder Strecke gleich teuer, denn beide Preise wachsen um gleich viel je km.", "Die Taxis sind bei 0 km gleich teuer, denn dann ist die Grundgebühr gleich."], 0,
          {1: "durch k − 3 = 0 geteilt, das ist verboten", 2: "gleich schnell steigen mit gleich teuer verwechselt", 3: "die Grundgebühr von A (5 €) übersehen"},
          "Für k = 3 steht links 0 · x = 5, das ist für jedes x falsch. Beide Preise steigen um 3 € je km, aber A hat 5 € Grundgebühr, B keine. Der Unterschied bleibt immer 5 €: Die Geraden sind parallel.")["idee"] = "begruenden|parallele Geraden in der Sache deuten"

# ---------------- sachaufgabe ----------------
B.luecken("sachaufgabe", "test", 3, "transfer", None,
          "Eine Gruppe hat 24 Personen. Erwachsene zahlen 5 € Eintritt, Kinder 3 €. Zusammen werden 100 € bezahlt. Wie viele Erwachsene sind es, und wie viel € haben die Kinder zusammen bezahlt?",
          "Erwachsene: □, Kinder zahlen zusammen □ €", [14, 30], ["(100 − 3 · 24) : (5 − 3)", "(24 − 14) · 3"],
          [(1, 10, "24 − 14", "die Zahl der Kinder statt der Erwachsenen angegeben"), (1, 28, "100 − 3 · 24", "nicht durch 2 geteilt"),
           (2, 42, "14 · 3", "die Zahl der Erwachsenen mit dem Kinderpreis malgenommen"), (2, 50, "10 · 5", "die Kinder mit dem Preis der Erwachsenen gerechnet")],
          "x Erwachsene, y Kinder. I: x + y = 24, II: 5x + 3y = 100. I mal 3: 3x + 3y = 72. II − (I mal 3): 2x = 28, also x = 14 und y = 10. Die Kinder zahlen 10 · 3 = 30 €. Probe: 70 + 30 = 100.")["idee"] = "transfer|zwei Größen aus Köpfen und Geld"
B.luecken("sachaufgabe", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind löst: 3 Hefte und 2 Blöcke kosten 7 €, 1 Heft und 3 Blöcke kosten auch 7 €.\nZeile 1: Ein Heft kostet x €, ein Block y €.\nZeile 2: I: 3x + 2y = 7.\nZeile 3: II: 3x + y = 7.\nZeile 4: Dann löse ich I und II.\n" + ZF + "wie lautet II richtig?",
          "Fehler in Zeile □, richtig: II: x + □y = 7", [3, 3], ["3", "3"],
          [(1, 2, "2", "Zeile 2 gewählt, obwohl I richtig aufgestellt ist"), (2, 1, "1", "die Zahl vor y mit der Zahl der Hefte verwechselt"), (2, 2, "2", "die Zahl der Blöcke aus I übernommen")],
          "Zu „1 Heft und 3 Blöcke“ gehört x + 3y = 7: 1 Heft kostet x, 3 Blöcke kosten 3y. In Zeile 3 sind die Zahlen vertauscht. Mit x = 1 und y = 2 stimmen beide Angaben: 3 + 4 = 7 und 1 + 6 = 7.")["idee"] = "fehler|Fehler-Detektiv: Zahlen den Dingen zuordnen"
B.auswahl("sachaufgabe", "korrektur", 2, "umkehr", "umkehren",
          "Mit x = Zahl der Kinder und y = Zahl der Erwachsenen gilt I: x + y = 5 und II: 2x + 3y = 12. Welche Geschichte passt dazu?",
          ["5 Personen zahlen zusammen 12 €; ein Kind zahlt 2 €, ein Erwachsener 3 €.", "5 Personen zahlen zusammen 12 €; ein Kind zahlt 3 €, ein Erwachsener 2 €.",
           "12 Personen zahlen zusammen 5 €; ein Kind zahlt 2 €, ein Erwachsener 3 €.", "5 Personen zahlen zusammen 12 €; ein Kind zahlt 2 €, ein Erwachsener 1 €."], 0,
          {1: "die Preise vertauscht", 2: "die Zahl der Personen mit dem Gesamtpreis vertauscht", 3: "einen falschen Preis für Erwachsene genommen"},
          "I zählt die Personen: x + y = 5. II zählt das Geld: Kinder zahlen 2 € je Kind (2x), Erwachsene 3 € je Erwachsenen (3y), zusammen 12 €. Das ist die erste Geschichte.")["idee"] = "umkehr|Gleichungen in eine Geschichte übersetzen"
B.zahl("sachaufgabe", "sicherung", 2, "transfer", None,
       "Ein Rechteck hat den Umfang 34 cm, das ist die Summe aller vier Seiten. Die längere Seite ist 5 cm länger als die kürzere. Wie lang ist die längere Seite?",
       11, "(34 : 2 + 5) : 2",
       [(6, "(34 : 2 − 5) : 2", "die kürzere statt der längeren Seite angegeben"), (12, "34 : 2 − 5", "nicht durch 2 geteilt"), (17, "34 : 2", "nur den halben Umfang angegeben")],
       "Mit l = Länge und b = Breite: I: l = b + 5, II: 2l + 2b = 34. Einsetzen: 2(b + 5) + 2b = 34, also 4b + 10 = 34 und b = 6. Dann l = 11, das ist die längere Seite. Probe: Umfang 2 · 11 + 2 · 6 = 34.", einheit="cm")["idee"] = "transfer|Rechteck mit Umfang"
B.auswahl("sachaufgabe", "sicherung", 3, "begruenden", None,
          "Auf einem Hof zählt Mia 10 Tiere, nur Hühner (2 Beine) und Kaninchen (4 Beine). Zusammen sind es 27 Beine. Was stimmt?",
          ["Das ist unmöglich, denn Hühner und Kaninchen haben zusammen eine gerade Zahl von Beinen.", "Es sind 7 Hühner und 3 Kaninchen, denn 7 · 2 + 3 · 4 sind 27 Beine.",
           "Es sind 6 Hühner und 4 Kaninchen, denn 6 · 2 + 4 · 4 sind 27 Beine.", "Es sind 6,5 Hühner und 3,5 Kaninchen, denn 6,5 · 2 + 3,5 · 4 sind 27 Beine."], 0,
          {1: "falsch gerechnet: 14 + 12 sind 26 Beine", 2: "falsch gerechnet: 12 + 16 sind 28 Beine", 3: "die Gleichungen richtig gelöst, aber halbe Tiere gibt es nicht"},
          "Jedes Huhn hat 2, jedes Kaninchen 4 Beine, beides sind gerade Zahlen. Die Summe kann nie 27 sein. Das Gleichungssystem x + y = 10, 2x + 4y = 27 gibt zwar 6,5 und 3,5, aber halbe Tiere gibt es nicht. Die Antwort im Satz: Die Angaben passen nicht zusammen.")["idee"] = "begruenden|Ergebnis auf Sinn prüfen"
