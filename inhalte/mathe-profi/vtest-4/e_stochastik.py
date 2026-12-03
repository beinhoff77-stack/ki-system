from kern import Bau

B = Bau("stochastik.grundbegriffe", "M8 5 Laplace-Experimente", {
    "begriffe": "Die Übungen schreiben Ergebnisräume und Ereignisse auf und zählen Ergebnisse.",
    "rel_haeufigkeit": "Die Übungen berechnen relative Häufigkeiten aus absoluten Häufigkeiten.",
    "darstellen": "Die Übungen lesen Baumdiagramme und Vierfeldertafeln.",
})
ZF = "In welcher Zeile steckt der erste Fehler, und "

# ---------------- begriffe ----------------
B.zahl("begriffe", "test", 3, "transfer", None,
       "Ein Würfel wird zweimal geworfen. Die Reihenfolge zählt: „erst 1, dann 2“ ist ein anderes Ergebnis als „erst 2, dann 1“. Das Ereignis E heißt „Die Augensumme ist 7“. Wie viele Ergebnisse gehören zu E?",
       6, "6",
       [(3, "6 : 2", "nur die Paare gezählt, in denen die erste Zahl kleiner ist"), (1, "1", "nur ein Ergebnis angegeben, etwa (3 | 4)"), (7, "7", "die Augensumme 7 als Zahl der Ergebnisse genommen")],
       "Die Ergebnisse mit Summe 7 sind (1 | 6), (2 | 5), (3 | 4), (4 | 3), (5 | 2), (6 | 1). Jedes Paar zählt in beiden Reihenfolgen. Das sind 6 Ergebnisse.")["idee"] = "zaehlen|Ergebnisse eines Ereignisses bei zwei Würfen, Reihenfolge zählt"
B.luecken("begriffe", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind beschreibt zweimal Münzwurf (W = Wappen, Z = Zahl).\nZeile 1: Mögliche Ausgänge: WW, WZ, ZZ.\nZeile 2: Das sind 3 Ergebnisse.\nZeile 3: E heißt „genau einmal Zahl“, also E = {WZ}.\nZeile 4: E hat 1 Ergebnis.\n" + ZF + "wie viele Ergebnisse hat E richtig?",
          "Fehler in Zeile □, richtig: □ Ergebnisse", [1, 2], ["1", "2"],
          [(1, 3, "3", "Zeile 3 gewählt, weil dort E nur mit einem Ergebnis steht; der Fehler steckt in Zeile 1"), (2, 1, "1", "das Ergebnis ZW vergessen"), (2, 3, "3", "alle Ausgänge ohne WW gezählt")],
          "In Zeile 1 fehlt ZW: WZ und ZW sind verschiedene Ergebnisse. Ω = {WW, WZ, ZW, ZZ} hat 4 Ergebnisse. „Genau einmal Zahl“ sind WZ und ZW, also 2 Ergebnisse.")["idee"] = "fehler|Fehler-Detektiv: Reihenfolge WZ und ZW"
B.auswahl("begriffe", "korrektur", 2, "begruenden", None,
          "Ein Würfel wird einmal geworfen. Was ist der Unterschied zwischen den Ereignissen „mindestens 5“ und „mehr als 5“?",
          ["„Mindestens 5“ ist {5; 6}, „mehr als 5“ ist {6}.", "„Mindestens 5“ und „mehr als 5“ sind beide {5; 6}.", "„Mindestens 5“ ist {6}, „mehr als 5“ ist {5; 6}.", "„Mindestens 5“ ist {1; 2; 3; 4; 5}, „mehr als 5“ ist {6}."], 0,
          {1: "mindestens und mehr als als gleichbedeutend genommen", 2: "die beiden Ereignisse vertauscht", 3: "„mindestens 5“ als „höchstens 5“ gelesen"},
          "„Mindestens 5“ heißt 5 oder mehr: {5; 6}. „Mehr als 5“ heißt größer als 5: nur {6}. Die 5 gehört nur zum ersten Ereignis.")["idee"] = "begruenden|mindestens gegen mehr als"
B.auswahl("begriffe", "sicherung", 2, "umkehr", None,
          "Bei einem Würfelwurf ist ein Ereignis E = {2; 4; 6}. Welche Beschreibung passt zu E?",
          ["Die Augenzahl ist gerade.", "Die Augenzahl ist größer als 1.", "Die Augenzahl ist kleiner als 7.", "Die Augenzahl ist durch 3 teilbar."], 0,
          {1: "{2; 3; 4; 5; 6} statt {2; 4; 6}", 2: "{1; 2; 3; 4; 5; 6} statt {2; 4; 6}", 3: "{3; 6} statt {2; 4; 6}"},
          "2, 4 und 6 sind genau die geraden Zahlen von 1 bis 6. „Größer als 1“ enthält auch 3 und 5, „kleiner als 7“ enthält alle Zahlen, „durch 3 teilbar“ sind nur 3 und 6.")["idee"] = "umkehr|vom Ereignis zur Beschreibung in Worten"
B.zahl("begriffe", "sicherung", 3, "transfer", "anwenden",
       "Ein Würfel wird zweimal geworfen, die Reihenfolge zählt. Das Ereignis E heißt „mindestens eine Sechs“. Wie viele Ergebnisse gehören zu E?",
       11, "36 − 5 · 5",
       [(12, "6 + 6", "die Ergebnisse mit Sechs beim ersten und beim zweiten Wurf addiert, (6 | 6) doppelt gezählt"), (10, "5 + 5", "(6 | 6) vergessen und nur die Paare mit genau einer Sechs gezählt")],
       "Ohne Sechs gibt es 5 · 5 = 25 Ergebnisse. Alle Ergebnisse: 6 · 6 = 36. Mit mindestens einer Sechs: 36 − 25 = 11. Die Paare: (6 | 1) bis (6 | 6) sind 6, dazu (1 | 6) bis (5 | 6) sind 5, zusammen 11.")["idee"] = "doppelzaehlung|Ergebnisse mit mindestens einer Sechs"

# ---------------- rel_haeufigkeit ----------------
B.zahl("rel_haeufigkeit", "test", 3, "transfer", None,
       "Lena würfelt 50-mal und bekommt 12 Sechsen. Danach würfelt sie noch 150-mal und bekommt 18 Sechsen. Wie groß ist die relative Häufigkeit der Sechs bei allen Würfen zusammen?",
       0.15, "(12 + 18) : (50 + 150)",
       [(0.18, "(12 : 50 + 18 : 150) : 2", "die beiden relativen Häufigkeiten 0,24 und 0,12 gemittelt, obwohl die Versuchszahlen verschieden sind"),
        (0.3, "(12 + 18) : 100", "durch 100 statt durch alle 200 Würfe geteilt")],
       "Alle Sechsen: 12 + 18 = 30. Alle Würfe: 50 + 150 = 200. Relative Häufigkeit = 30 : 200 = 0,15.")["idee"] = "zusammenhang|zwei Versuchsreihen zusammenfassen"
B.luecken("rel_haeufigkeit", "korrektur", 2, "fehler", "fehler_detektiv",
          "In einer Klasse mit 20 Kindern fahren 5 mit dem Rad zur Schule.\nZeile 1: 5 ist die absolute Häufigkeit.\nZeile 2: Die relative Häufigkeit ist 20 : 5 = 4.\nZeile 3: Das ist mehr als 1, also fahren alle mit dem Rad.\nZeile 4: Die relative Häufigkeit ist 400 %.\n" + ZF + "wie viel Prozent sind es richtig?",
          "Fehler in Zeile □, richtig: □ %", [2, 25], ["2", "5 : 20 · 100"],
          [(1, 3, "3", "Zeile 3 gewählt, weil dort der Schluss „alle“ steht; der Fehler steckt schon in Zeile 2"), (2, 400, "20 : 5 · 100", "durch die falsche Zahl geteilt"), (2, 5, "5", "die absolute Häufigkeit als Prozentzahl genommen")],
          "Die relative Häufigkeit ist absolute Häufigkeit : Anzahl der Versuche, also 5 : 20 = 0,25 = 25 %. In Zeile 2 sind die Zahlen vertauscht.")["idee"] = "fehler|Fehler-Detektiv: Teiler und Teilbares vertauscht"
B.auswahl("rel_haeufigkeit", "korrektur", 2, "begruenden", None,
          "In Klasse A haben 6 von 20 Kindern ein Haustier, in Klasse B 8 von 40 Kindern. In welcher Klasse ist der Anteil größer?",
          ["In Klasse A, denn 6 von 20 ist ein größerer Anteil als 8 von 40.", "In Klasse B, denn dort haben 8 Kinder ein Haustier und in A nur 6.",
           "In beiden gleich, denn der Unterschied der Kinderzahlen ist 20 und der der Tiere 2.", "In Klasse B, denn dort sind mehr Kinder in der Klasse und es gibt mehr Haustiere."], 0,
          {1: "absolute Häufigkeiten verglichen", 2: "Unterschiede statt Anteile verglichen", 3: "die Klassengröße als Anteil gelesen"},
          "Der Anteil ist die relative Häufigkeit. A: 6 : 20 = 0,3. B: 8 : 40 = 0,2. 0,3 ist größer, also hat Klasse A den größeren Anteil.")["idee"] = "groessenvergleich|relativ statt absolut vergleichen"
B.zahl("rel_haeufigkeit", "sicherung", 2, "parameter", None,
       "Bei 50 Würfen kam 12-mal eine Sechs. Wie viele Sechsen müssten bei 200 Würfen kommen, damit die relative Häufigkeit gleich bleibt?",
       48, "12 : 50 · 200",
       [(162, "12 + 150", "die 150 zusätzlichen Würfe als zusätzliche Sechsen genommen"), (62, "12 + 50", "50 dazugezählt statt mit 4 zu multiplizieren")],
       "Relative Häufigkeit: 12 : 50 = 0,24. Bei 200 Würfen: 0,24 · 200 = 48. Probe: 48 : 200 = 0,24.")["idee"] = "was_waere_wenn|mehr Würfe, gleiche relative Häufigkeit"
B.auswahl("rel_haeufigkeit", "sicherung", 3, "begruenden", None,
          "Lea sagt: „Eine relative Häufigkeit kann nicht größer als 1 sein.“ Warum stimmt das?",
          ["Weil die absolute Häufigkeit kleiner oder gleich der Zahl der Versuche ist.", "Weil man bei der relativen Häufigkeit immer durch 100 teilt.",
           "Weil bei mehr Versuchen die relative Häufigkeit kleiner wird.", "Weil die absolute Häufigkeit nur 0 oder 1 sein kann."], 0,
          {1: "mit Prozent verwechselt: es wird durch die Versuchszahl geteilt", 2: "gemeint, mehr Versuche machten den Anteil immer kleiner", 3: "absolute Häufigkeit mit relativer verwechselt"},
          "Relative Häufigkeit = absolute Häufigkeit : Anzahl der Versuche. Eine Sache kann nicht öfter vorkommen als es Versuche gibt. Der Zähler ist also höchstens so groß wie der Nenner, der Anteil höchstens 1.")["idee"] = "begruenden|warum die relative Häufigkeit höchstens 1 ist"

# ---------------- darstellen ----------------
B.zahl("darstellen", "test", 3, "darstellung", None,
       "In einer Klasse mit 30 Kindern haben 18 ein Fahrrad und 21 einen Roller. 12 Kinder haben beides. Wie viele Kinder haben weder Fahrrad noch Roller?",
       3, "30 − (18 + 21 − 12)",
       [(9, "30 − 21", "nur die Kinder ohne Roller gezählt"), (-9, "30 − 18 − 21", "die Kinder mit beidem doppelt abgezogen")],
       "Vierfeldertafel: nur Fahrrad 18 − 12 = 6, nur Roller 21 − 12 = 9, beides 12. Zusammen 6 + 9 + 12 = 27 Kinder haben mindestens eines. Weder noch: 30 − 27 = 3.")["idee"] = "darstellung|Vierfeldertafel selbst aufstellen"
B.luecken("darstellen", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind zählt die Wege im Baumdiagramm für drei Münzwürfe.\nZeile 1: Beim ersten Wurf gibt es 2 Wege.\nZeile 2: Jeder Weg teilt sich beim zweiten Wurf in zwei, also 2 · 2 = 4.\nZeile 3: Beim dritten Wurf kommen wieder 2 Wege dazu: 4 + 2 = 6.\nZeile 4: Es gibt 6 Ergebnisse.\n" + ZF + "wie viele Ergebnisse sind es richtig?",
          "Fehler in Zeile □, richtig: □ Ergebnisse", [3, 8], ["3", "4 · 2"],
          [(1, 4, "4", "Zeile 4 gewählt, weil dort das falsche Ergebnis steht; der Fehler steckt in Zeile 3"), (2, 6, "4 + 2", "beim dritten Wurf addiert statt jeden Weg zu teilen"), (2, 12, "4 · 3", "mit 3 statt mit 2 malgenommen")],
          "In Zeile 3 teilt sich jeder der 4 Wege wieder in 2: 4 · 2 = 8. Die 8 Ergebnisse: WWW, WWZ, WZW, WZZ, ZWW, ZWZ, ZZW, ZZZ.")["idee"] = "fehler|Fehler-Detektiv: Wege teilen sich, nicht addieren"
B.auswahl("darstellen", "korrektur", 2, "darstellung", None,
          "Das Baumdiagramm für zweimal Münzwurf (W = Wappen, Z = Zahl) hat die vier Wege WW, WZ, ZW, ZZ. Welche Wege gehören zu „genau einmal Zahl“?",
          ["WZ und ZW", "nur WZ", "WZ, ZW und ZZ", "nur ZZ"], 0,
          {1: "ZW als gleiches Ergebnis wie WZ gesehen", 2: "„mindestens einmal Zahl“ gelesen", 3: "„zweimal Zahl“ gelesen"},
          "Genau einmal Zahl heißt: einmal Z und einmal W. Das sind die Wege WZ und ZW. ZZ hat zweimal Zahl, WW keinmal.")["idee"] = "zusammenhang|Wege eines Baumdiagramms auswählen"
B.zahl("darstellen", "sicherung", 2, "transfer", None,
       "In einer Gruppe von 40 Kindern sind 25 Mädchen. 18 Kinder spielen Fußball, davon sind 10 Jungen. Wie viele Mädchen spielen nicht Fußball?",
       17, "25 − (18 − 10)",
       [(7, "25 − 18", "alle Fußballer von den Mädchen abgezogen"), (8, "18 − 10", "die Mädchen angegeben, die Fußball spielen")],
       "Vierfeldertafel: Fußball insgesamt 18, davon Jungen 10, also Mädchen 18 − 10 = 8. Mädchen insgesamt 25. Mädchen ohne Fußball: 25 − 8 = 17.")["idee"] = "transfer|Vierfeldertafel mit Randsummen"
B.zahl("darstellen", "sicherung", 3, "transfer", "anwenden",
       "Zuerst wird eine Münze geworfen, danach ein Würfel. Das Baumdiagramm hat 12 Wege. Wie viele Wege gehören zu „Zahl und eine gerade Augenzahl“?",
       3, "1 · 3",
       [(6, "2 · 3", "auch die Wege mit Wappen gezählt"), (9, "6 + 3", "alle Wege mit Zahl und die geraden Wege mit Wappen addiert")],
       "Zahl: 1 von 2 Ästen. Gerade Augenzahl: 2, 4 oder 6, also 3 von 6 Ästen. Zu „Zahl und gerade“ gehören die Wege Z2, Z4, Z6: 3 Wege.")["idee"] = "mengen_deuten|Ereignis als Auswahl von Wegen"
