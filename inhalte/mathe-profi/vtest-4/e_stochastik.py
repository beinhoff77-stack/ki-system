from kern import Bau

B = Bau("stochastik.grundbegriffe", "M8 5 Laplace-Experimente", {
    "begriffe": "Die Übungen schreiben Ergebnisräume und Ereignisse auf und zählen Ergebnisse.",
    "rel_haeufigkeit": "Die Übungen berechnen relative Häufigkeiten aus absoluten Häufigkeiten.",
    "darstellen": "Die Übungen lesen Baumdiagramme und Vierfeldertafeln.",
})
ZF = "In welcher Zeile steckt der erste Fehler, und "

# ---------------- begriffe ----------------
B.zahl("begriffe", "test", 3, "transfer", None,
       "Ein roter und ein blauer Würfel werden geworfen. Ein Ergebnis ist ein Paar (rot | blau), zum Beispiel (3 | 5). Das Ereignis E heißt „Rot zeigt eine größere Zahl als Blau“; bei gleichen Zahlen gehört das Paar nicht zu E. Wie viele Ergebnisse gehören zu E?",
       15, "5 + 4 + 3 + 2 + 1",
       [(30, "36 − 6", "alle Paare mit verschiedenen Zahlen gezählt, nicht nur die mit Rot größer"), (21, "15 + 6", "die Paare mit gleichen Zahlen mitgezählt"), (6, "6", "nur die Paare mit Rot = 6 gezählt")],
       "Bei Rot = 2 passt Blau = 1 (1 Paar), bei Rot = 3 passen 2 Paare, bei Rot = 4 passen 3, bei Rot = 5 passen 4, bei Rot = 6 passen 5. Zusammen 1 + 2 + 3 + 4 + 5 = 15 Ergebnisse.")["idee"] = "zaehlen|Paare mit Rot größer als Blau"
B.luecken("begriffe", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Glücksrad mit den Feldern 1, 2 und 3 wird gedreht, danach wird eine Münze geworfen (W = Wappen, Z = Zahl). Ein Ergebnis ist ein Paar, zum Beispiel (2 | Z).\nZeile 1: Das Rad hat 3 Ergebnisse, die Münze hat 2.\nZeile 2: Ω hat zusammen 3 + 2 = 5 Ergebnisse.\nZeile 3: E = „Zahl, Feld über 1“ = {(2 | Z), (3 | Z)}.\nZeile 4: E hat 2 Ergebnisse.\n" + ZF + "wie viele Ergebnisse hat Ω richtig?",
          "Fehler in Zeile □, richtig: □ Ergebnisse", [2, 6], ["2", "3 · 2"],
          [(1, 3, "3", "Zeile 3 gewählt, weil dort E nach dem falschen Ω gebildet wird; der Fehler steckt schon in Zeile 2"), (2, 5, "3 + 2", "addiert statt jedes Ergebnis des Rads mit jedem der Münze zu paaren"),
           (2, 3, "3", "nur die Ergebnisse des Rads gezählt")],
          "Jedes der 3 Felder kann mit W oder mit Z zusammen vorkommen: (1 | W), (1 | Z), (2 | W), (2 | Z), (3 | W), (3 | Z). Das sind 3 · 2 = 6 Ergebnisse, nicht 3 + 2. Zeile 1 stimmt; Zeile 3 und 4 stimmen auch.")["idee"] = "fehler|Fehler-Detektiv: Paare entstehen durch mal, nicht durch plus"
B.auswahl("begriffe", "korrektur", 2, "begruenden", None,
          "Ein Würfel wird einmal geworfen. Das Ereignis E₁ heißt „5 oder mehr“ und das Ereignis E₂ heißt „mehr als 5“. Was gilt?",
          ["E₁ = {5; 6} und E₂ = {6}", "E₁ = {5; 6} und E₂ = {5; 6}", "E₁ = {6} und E₂ = {5; 6}", "E₁ = {1; 2; 3; 4; 5} und E₂ = {6}"], 0,
          {1: "„5 oder mehr“ und „mehr als 5“ als gleichbedeutend genommen", 2: "die beiden Ereignisse vertauscht", 3: "„5 oder mehr“ als „5 oder weniger“ gelesen"},
          "„5 oder mehr“ heißt 5 oder größer: {5; 6}. „Mehr als 5“ heißt größer als 5: nur {6}. Die 5 gehört nur zu E₁.")["idee"] = "begruenden|5 oder mehr gegen mehr als 5"
B.auswahl("begriffe", "sicherung", 2, "umkehr", None,
          "Bei einem Würfelwurf ist ein Ereignis E = {2; 4; 6}. Welche Beschreibung passt zu E?",
          ["Die Augenzahl ist gerade.", "Die Augenzahl ist größer als 1.", "Die Augenzahl ist kleiner als 7.", "Die Augenzahl steht in der 3er-Reihe (3, 6, 9, …)."], 0,
          {1: "{2; 3; 4; 5; 6} statt {2; 4; 6}", 2: "{1; 2; 3; 4; 5; 6} statt {2; 4; 6}", 3: "{3; 6} statt {2; 4; 6}"},
          "2, 4 und 6 sind genau die geraden Zahlen von 1 bis 6. „Größer als 1“ enthält auch 3 und 5, „kleiner als 7“ enthält alle Zahlen, „durch 3 teilbar“ sind nur 3 und 6.")["idee"] = "umkehr|vom Ereignis zur Beschreibung in Worten"
B.zahl("begriffe", "sicherung", 3, "transfer", "anwenden",
       "Ein Würfel wird zweimal geworfen, die Reihenfolge zählt. E heißt: „Mindestens einer der beiden Würfe zeigt eine Sechs.“ Auch das Ergebnis (6 | 6) gehört zu E. Wie viele Ergebnisse gehören zu E?",
       11, "6 + 5",
       [(12, "6 + 6", "(6 | 6) doppelt gezählt"), (10, "5 + 5", "(6 | 6) vergessen und nur die Paare mit genau einer Sechs gezählt")],
       "Erster Wurf Sechs: (6 | 1) bis (6 | 6), das sind 6 Ergebnisse. Zweiter Wurf Sechs und erster nicht: (1 | 6) bis (5 | 6), das sind 5 Ergebnisse. Zusammen 11.")["idee"] = "doppelzaehlung|Ergebnisse mit einer Sechs, (6 | 6) nur einmal"

# ---------------- rel_haeufigkeit ----------------
B.zahl("rel_haeufigkeit", "test", 3, "transfer", None,
       "Lena würfelt 50-mal und bekommt 12 Sechsen. Danach würfelt sie noch 150-mal und bekommt 18 Sechsen. Wie groß ist die relative Häufigkeit der Sechs bei allen Würfen zusammen? Gib sie als Dezimalzahl an.",
       0.15, "(12 + 18) : (50 + 150)",
       [(0.18, "(12 : 50 + 18 : 150) : 2", "die beiden relativen Häufigkeiten 0,24 und 0,12 gemittelt, obwohl die Versuchszahlen verschieden sind"),
        (0.3, "(12 + 18) : 100", "durch 100 statt durch alle 200 Würfe geteilt")],
       "Alle Sechsen: 12 + 18 = 30. Alle Würfe: 50 + 150 = 200. Relative Häufigkeit = 30 : 200 = 0,15.")["idee"] = "zusammenhang|zwei Versuchsreihen zusammenfassen"
B.luecken("rel_haeufigkeit", "korrektur", 2, "fehler", "fehler_detektiv",
          "In einer Klasse mit 20 Kindern fahren 5 mit dem Rad zur Schule.\nZeile 1: 5 ist die absolute Häufigkeit.\nZeile 2: Die relative Häufigkeit ist 20 : 5 = 4.\nZeile 3: 4 ist mehr als 1, also fahren alle.\nZeile 4: Die relative Häufigkeit ist 400 %.\n" + ZF + "wie viel Prozent sind es richtig?",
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
       "Bei 50 Würfen kam 12-mal eine Sechs. Eine zweite Reihe hat 200 Würfe, und dort ist die relative Häufigkeit der Sechs genauso groß wie in der ersten Reihe. Wie viele Sechsen kamen in der zweiten Reihe?",
       48, "12 : 50 · 200",
       [(162, "12 + 150", "den Unterschied der Wurfzahlen zu den 12 Sechsen addiert"), (12, "12", "die Zahl der Sechsen aus der ersten Reihe übernommen")],
       "Relative Häufigkeit: 12 : 50 = 0,24. Bei 200 Würfen: 0,24 · 200 = 48. Probe: 48 : 200 = 0,24.")["idee"] = "was_waere_wenn|mehr Würfe, gleiche relative Häufigkeit"
B.auswahl("rel_haeufigkeit", "sicherung", 3, "begruenden", None,
          "Lea sagt: „Eine relative Häufigkeit kann nicht größer als 1 sein.“ Warum stimmt das?",
          ["Weil die absolute Häufigkeit kleiner oder gleich der Zahl der Versuche ist.", "Weil man bei der relativen Häufigkeit immer durch 100 teilt.",
           "Weil bei mehr Versuchen die relative Häufigkeit kleiner wird.", "Weil die absolute Häufigkeit nur 0 oder 1 sein kann."], 0,
          {1: "mit Prozent verwechselt: es wird durch die Versuchszahl geteilt", 2: "gemeint, mehr Versuche machten den Anteil immer kleiner", 3: "absolute Häufigkeit mit relativer verwechselt"},
          "Relative Häufigkeit = absolute Häufigkeit : Anzahl der Versuche. Eine Sache kann nicht öfter vorkommen als es Versuche gibt. Der Zähler ist also höchstens so groß wie der Nenner, der Anteil höchstens 1.")["idee"] = "begruenden|warum die relative Häufigkeit höchstens 1 ist"

# ---------------- darstellen ----------------
B.luecken("darstellen", "test", 3, "darstellung", None,
          "In einer Klasse mit 30 Kindern haben 17 ein Fahrrad und 15 einen Roller. 6 Kinder haben weder ein Fahrrad noch einen Roller. Wie viele Kinder haben beides, und wie viele haben einen Roller, aber kein Fahrrad?",
          "Beides: □ Kinder, nur Roller: □ Kinder", [8, 7], ["17 + 15 − (30 − 6)", "15 − 8"],
          [(1, 24, "30 − 6", "die Kinder mit mindestens einem von beiden als „beides“ genommen"),
           (1, 32, "17 + 15", "beide Zahlen addiert, ohne die Überschneidung abzuziehen"),
           (1, 2, "17 + 15 − 30", "die 6 Kinder „weder noch“ nicht beachtet: mit allen 30 Kindern gerechnet"),
           (2, 13, "30 − 17", "alle Kinder ohne Fahrrad gezählt, auch die ohne Roller"),
           (2, 15, "15", "alle Roller-Kinder genommen, auch die mit Fahrrad"),
           (2, 9, "17 − 8", "die Kinder mit nur einem Fahrrad gezählt statt nur mit Roller")],
          "Denkhilfe: Zeichne eine Vierfeldertafel mit Fahrrad / kein Fahrrad und Roller / kein Roller. Das Feld „weder noch“ ist gegeben (6), die anderen folgen aus den Summen. Mindestens eines von beiden haben 30 − 6 = 24 Kinder. Wären Fahrrad und Roller getrennt, wären es 17 + 15 = 32. Die 8 zu viel zählen doppelt: Beides haben 8 Kinder. Nur Roller: 15 − 8 = 7. Probe: nur Fahrrad 17 − 8 = 9, und 9 + 8 + 7 + 6 = 30.")["idee"] = "darstellung|Vierfeldertafel mit gegebenem Feld „weder noch“: Überschneidung und „nur Roller“ bestimmen"
B.luecken("darstellen", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind zählt die Wege im Baumdiagramm für drei Münzwürfe.\nZeile 1: Beim ersten Wurf gibt es 2 Wege.\nZeile 2: Zweiter Wurf: 2 · 2 = 4 Wege.\nZeile 3: Dritter Wurf: 4 + 2 = 6 Wege.\nZeile 4: Es gibt 6 Ergebnisse.\n" + ZF + "wie viele Ergebnisse sind es richtig?",
          "Fehler in Zeile □, richtig: □ Ergebnisse", [3, 8], ["3", "4 · 2"],
          [(1, 4, "4", "Zeile 4 gewählt, weil dort das falsche Ergebnis steht; der Fehler steckt in Zeile 3"), (2, 6, "4 + 2", "beim dritten Wurf addiert statt jeden Weg zu teilen"), (2, 12, "4 · 3", "mit 3 statt mit 2 malgenommen")],
          "In Zeile 3 teilt sich jeder der 4 Wege wieder in 2: 4 · 2 = 8. Die 8 Ergebnisse: WWW, WWZ, WZW, WZZ, ZWW, ZWZ, ZZW, ZZZ.")["idee"] = "fehler|Fehler-Detektiv: Wege teilen sich, nicht addieren"
B.auswahl("darstellen", "korrektur", 2, "darstellung", None,
          "Das Baumdiagramm für zweimal Münzwurf (W = Wappen, Z = Zahl) hat die vier Wege WW, WZ, ZW, ZZ. Welche Wege gehören zu „genau einmal Zahl“?",
          ["WZ und ZW", "nur WZ", "WZ, ZW und ZZ", "nur ZZ"], 0,
          {1: "ZW als gleiches Ergebnis wie WZ gesehen", 2: "„mindestens einmal Zahl“ gelesen", 3: "„zweimal Zahl“ gelesen"},
          "Genau einmal Zahl heißt: einmal Z und einmal W. Das sind die Wege WZ und ZW. ZZ hat zweimal Zahl, WW keinmal.")["idee"] = "zusammenhang|Wege eines Baumdiagramms auswählen"
B.zahl("darstellen", "sicherung", 2, "transfer", None,
       "In einer Gruppe von 40 Kindern sind 25 Mädchen. 18 Kinder spielen Fußball, 8 davon sind Mädchen. Wie viele Jungen spielen nicht Fußball?",
       5, "(40 − 25) − (18 − 8)",
       [(22, "40 − 18", "alle Kinder gezählt, die nicht Fußball spielen"), (7, "25 − 18", "Mädchen und Fußballer vermischt")],
       "Jungen: 40 − 25 = 15. Jungen mit Fußball: 18 − 8 = 10. Jungen ohne Fußball: 15 − 10 = 5. Die Vierfeldertafel zeigt es: Mädchen 25 | Jungen 15, Fußball 18 | kein Fußball 22.")["idee"] = "transfer|Vierfeldertafel mit Randsummen"
B.zahl("darstellen", "sicherung", 3, "transfer", "anwenden",
       "Zuerst wird eine Münze geworfen, danach ein Würfel. Das Baumdiagramm hat 12 Wege. Wie viele Wege gehören zu „Zahl und eine gerade Augenzahl“?",
       3, "1 · 3",
       [(6, "2 · 3", "auch die Wege mit Wappen gezählt"), (9, "6 + 3", "alle Wege mit Zahl und die geraden Wege mit Wappen addiert")],
       "Zahl: 1 von 2 Ästen. Gerade Augenzahl: 2, 4 oder 6, also 3 von 6 Ästen. Zu „Zahl und gerade“ gehören die Wege Z2, Z4, Z6: 3 Wege.")["idee"] = "mengen_deuten|Ereignis als Auswahl von Wegen"
