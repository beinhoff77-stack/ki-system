from kern_erg import Bau

B = Bau("zahlen.potenzen_basis", "M5 3 Natürliche und ganze Zahlen – Multiplikation und Division", {
    "berechnen": "Die Übungen schreiben eine Potenz lang aus und rechnen ihren Wert aus.",
    "vertauschen": "Die Übungen vergleichen zwei Potenzen mit vertauschten Zahlen durch Ausrechnen.",
    "negativ": "Die Übungen berechnen Potenzen mit negativer Basis und achten auf das Vorzeichen.",
})
ZF = "In welcher Zeile steckt der erste Fehler, und "

# ---------------- berechnen ----------------
B.zahl("berechnen", "test", 3, "umkehr", None,
       "Eine Potenz 2ⁿ hat die Basis 2 und den Exponenten n. n ist eine der Zahlen 1, 2, 3, … . Welches ist das kleinste n, für das der Wert von 2ⁿ größer als 200 ist?",
       8, "7 + 1",
       [(7, "7", "2⁷ = 128 gehalten für „groß genug“; es ist noch kleiner als 200"),
        (100, "200 : 2", "200 durch die Basis 2 geteilt statt die Potenzen auszurechnen"),
        (9, "8 + 1", "eine Stufe zu weit gezählt, obwohl 2⁸ = 256 schon größer als 200 ist")],
       "Man verdoppelt Schritt für Schritt: 2, 4, 8, 16, 32, 64, 128, 256. Das ist 2¹ bis 2⁸. 2⁷ = 128 ist noch kleiner als 200, 2⁸ = 256 ist größer. Also ist n = 8.")["idee"] = "umkehr|Exponent gesucht, bis der Wert eine Grenze überschreitet"
B.luecken("berechnen", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind berechnet 6³.\n" +
          "Zeile 1: 6³ = 6 · 6 · 6.\nZeile 2: 6 · 6 = 36.\nZeile 3: 36 · 36 = 1 296.\nZeile 4: Also ist 6³ = 1 296.\n" + ZF + "wie groß ist 6³ richtig?",
          "Fehler in Zeile □, richtig: □", [3, 216], ["3", "6 · 6 · 6"],
          [(1, 4, "4", "Zeile 4 gewählt, weil dort das falsche Ergebnis steht; entstanden ist es aber in Zeile 3"),
           (2, 1296, "36 · 36", "das Zwischenergebnis 36 mit sich selbst malgenommen statt mit der dritten 6"),
           (2, 18, "6 · 3", "Basis mal Exponent gerechnet")],
          "Zeile 3 ist falsch: In 6 · 6 · 6 kommt nach der 36 nur noch ein Faktor 6, nicht noch einmal 36. Also 36 · 6 = 216. Probe: 6 · 6 · 6 = 216.")["idee"] = "fehler|Fehler-Detektiv: Zwischenergebnis mit sich selbst malgenommen"
B.auswahl("berechnen", "korrektur", 2, "parameter", None,
          "Der Wert von 2⁷ ist 128. Wie groß ist der Wert von 2⁸?",
          ["256, denn bei 2⁸ wird noch einmal mit 2 malgenommen.",
           "129, denn der Exponent wird um 1 größer, also wird auch der Wert um 1 größer.",
           "1 024, denn der Wert 128 wird mit dem neuen Exponenten 8 malgenommen.",
           "136, denn zu 128 kommt der neue Exponent 8 dazu."],
          0,
          {1: ("den Wert um 1 erhöht, weil der Exponent um 1 größer ist", "128 + 1"),
           2: ("den Wert mit dem Exponenten statt mit der Basis malgenommen", "128 · 8"),
           3: ("den Exponenten zum Wert addiert", "128 + 8")},
          "2⁸ = 2⁷ · 2, denn es steht eine 2 mehr da: 128 · 2 = 256. Probe: 2⁸ = 2 · 2 · 2 · 2 · 2 · 2 · 2 · 2 = 256.")["idee"] = "was_waere_wenn|Exponent um 1 größer, Wert wird mit der Basis malgenommen"
B.zahl("berechnen", "sicherung", 3, "transfer", "anwenden",
       "Ein Zahlenschloss hat 4 Räder mit je 5 Ziffern. Jedes Rad wird unabhängig von den anderen auf eine Ziffer gestellt. Wie viele verschiedene Einstellungen gibt es?",
       625, "5 · 5 · 5 · 5",
       [(20, "4 · 5", "Zahl der Räder mal Zahl der Ziffern gerechnet"),
        (1024, "4 · 4 · 4 · 4 · 4", "Basis und Exponent vertauscht: 4⁵ statt 5⁴"),
        (9, "4 + 5", "die beiden Zahlen addiert")],
       "Das erste Rad hat 5 Möglichkeiten. Zu jeder gehören 5 Möglichkeiten für das zweite Rad, also 5 · 5 = 25. Mit dem dritten Rad 25 · 5 = 125, mit dem vierten 125 · 5 = 625. Das ist 5⁴ = 625.")["idee"] = "transfer|Zahl der Einstellungen eines Schlosses als Potenz"
B.zahl("berechnen", "sicherung", 2, "rueckwaerts", None,
       "Eine Potenz hat den Exponenten 4 und den Wert 81. Ihre Basis ist eine der Zahlen 1, 2, 3, … . Probiere nacheinander 1, 2, 3 aus. Wie heißt die Basis?",
       3, "3",
       [(9, "9", "nur zwei gleiche Faktoren gesucht: 9 · 9 = 81 ist 9², nicht eine Potenz mit Exponent 4"),
        (20.25, "81 : 4", "den Wert durch den Exponenten geteilt")],
       "Gesucht ist die Zahl, die viermal malgenommen 81 ergibt: 3 · 3 = 9, 9 · 3 = 27, 27 · 3 = 81. Das sind vier Faktoren 3, also 3⁴ = 81. Die Basis ist 3.")["idee"] = "rueckwaerts|Basis aus Exponent und Wert suchen"

# ---------------- vertauschen ----------------
B.luecken("vertauschen", "test", 3, "transfer", None,
          "Zwei verschiedene Zahlen a und b aus 1, 2, 3, 4, 5 haben a < b. „a hoch b“ (Basis a, Exponent b) und „b hoch a“ (Basis b, Exponent a) haben denselben Wert. Wie heißen a und b?",
          "a = □, b = □", [2, 4], ["2", "4"],
          [(1, 3, "3", "zwei aufeinanderfolgende Zahlen genommen, ohne beide Potenzen auszurechnen: 3⁴ = 81 ist nicht 4³ = 64"),
           (2, 3, "3", "die Zahl b aus dem Beispiel übernommen: 2³ = 8 ist nicht 3² = 9"),
           (2, 5, "5", "die größte Zahl gewählt: 2⁵ = 32 ist nicht 5² = 25")],
          "Man rechnet alle Paare mit a < b aus: 2³ = 8 und 3² = 9; 2⁴ = 16 und 4² = 16; 2⁵ = 32 und 5² = 25; 3⁴ = 81 und 4³ = 64; 3⁵ = 243 und 5³ = 125; 4⁵ = 1 024 und 5⁴ = 625; mit a = 1 ist 1 hoch b gleich 1, aber b hoch 1 ist b. Nur bei a = 2 und b = 4 sind beide Werte gleich: 16.")["idee"] = "sonderfall|das einzige Paar, bei dem Vertauschen den Wert nicht ändert"
B.luecken("vertauschen", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind vergleicht 3⁴ und 4³.\n" +
          "Zeile 1: 3⁴ = 3 · 3 · 3 · 3 = 81.\nZeile 2: 4³ = 4 · 4 · 4 = 64.\nZeile 3: 81 und 64 sind verschiedene Zahlen.\nZeile 4: Trotzdem sind 3⁴ und 4³ gleich, denn es kommen nur die Zahlen 3 und 4 vor.\n" + ZF + "um wie viel ist 3⁴ größer als 4³?",
          "Fehler in Zeile □, 3⁴ ist größer um □", [4, 17], ["4", "81 − 64"],
          [(1, 3, "3", "Zeile 3 gewählt, obwohl dort nur etwas Richtiges über die Werte steht"),
           (2, 0, "81 − 81", "beide Potenzen für gleich gehalten"),
           (2, 145, "81 + 64", "die beiden Werte addiert statt voneinander abgezogen")],
          "Zeile 4 ist falsch: Gleiche Zahlen in anderer Rolle ergeben hier verschiedene Werte, 81 und 64. Der Unterschied ist 81 − 64 = 17.")["idee"] = "fehler|Fehler-Detektiv: „dieselben Zahlen“ als „gleicher Wert“ gelesen"
B.auswahl("vertauschen", "korrektur", 2, "begruenden", None,
          "Eine Nachricht wird in Stufen weitergegeben.\nFall A: 4 Stufen, jeder gibt sie an 3 neue Personen weiter. Auf der letzten Stufe hören sie 3⁴ Personen.\nFall B: 3 Stufen, jeder gibt sie an 4 neue Personen weiter. Auf der letzten Stufe hören sie 4³ Personen.\nWelche Aussage stimmt?",
          ["In Fall A hören es mehr Personen, denn 3⁴ = 81 ist größer als 4³ = 64.",
           "In beiden Fällen hören es gleich viele Personen, denn es kommen dieselben Zahlen 3 und 4 vor.",
           "In Fall B hören es mehr Personen, denn die Basis 4 ist größer als die Basis 3.",
           "Man kann das nicht vergleichen, denn die Stufen und die Personenzahlen sind verschieden."],
          0,
          {1: "dieselben Zahlen für denselben Wert gehalten: 81 und 64 sind verschieden",
           2: "nur die Basen verglichen, ohne die Werte auszurechnen",
           3: "behauptet, die Potenzen ließen sich nicht vergleichen, obwohl man beide ausrechnen kann"},
          "3⁴ = 3 · 3 · 3 · 3 = 81 und 4³ = 4 · 4 · 4 = 64. In Fall A hören es 81 Personen, in Variante B 64. Zum Vergleichen rechnet man beide Potenzen aus.")["idee"] = "vergleich|zwei Weitergabe-Varianten mit vertauschten Zahlen"
B.auswahl("vertauschen", "sicherung", 3, "begruenden", None,
          "Lena sagt: „Bildet man aus zwei Zahlen zwei Potenzen, indem man die Zahlen als Basis und Exponent vertauscht, so ist die Potenz mit der größeren Basis die größere.“ Beispiel 3 und 2: 3² = 9 ist größer als 2³ = 8. Für welches Zahlenpaar stimmt der Satz nicht?",
          ["5 und 1", "4 und 3", "2 und 1", "7 und 1"],
          1,
          {0: "Lenas Satz stimmt hier: 5¹ = 5 ist größer als 1⁵ = 1",
           2: "Lenas Satz stimmt hier: 2¹ = 2 ist größer als 1² = 1",
           3: "Lenas Satz stimmt hier: 7¹ = 7 ist größer als 1⁷ = 1"},
          "Bei 4 und 3 sind die Potenzen 4³ = 64 und 3⁴ = 81. Die Potenz mit der größeren Basis 4 ist kleiner. Bei den anderen Paaren ist die Potenz mit der größeren Basis wirklich größer: 5 > 1, 2 > 1, 7 > 1.")["idee"] = "gegenbeispiel|größere Basis heißt nicht größerer Wert"
B.auswahl("vertauschen", "sicherung", 2, "darstellung", None,
          "Ein Moosfleck wird jeden Tag 3-mal so groß. Heute (Tag 0) sind es 1 Einheit. Welche Potenz gibt die Menge nach 4 Tagen an?",
          ["3⁴", "4³", "3 · 4", "3 + 4"],
          0,
          {1: ("Basis und Exponent vertauscht: 4³ = 64 statt 3⁴ = 81", "4 · 4 · 4"),
           2: ("Basis mal Exponent gerechnet: 12", "3 · 4"),
           3: ("Basis und Exponent addiert: 7", "3 + 4")},
          "Jeden Tag wird mit 3 malgenommen, 4-mal: 3 · 3 · 3 · 3 = 3⁴ = 81. Die Basis 3 ist der Faktor, der Exponent 4 zählt die Tage.")["idee"] = "darstellung|Wachstumsgeschichte als Potenz schreiben"

# ---------------- negativ ----------------
B.zahl("negativ", "test", 3, "transfer", None,
       "Wie groß ist (−1)⁹⁹ + (−1)¹⁰⁰ + (−1)¹⁰¹?",
       -1, "(0 − 1) + 1 + (0 − 1)",
       [(1, "1 + (0 − 1) + 1", "gerader Exponent als minus und ungerader als plus gelesen"),
        (-3, "(0 − 1) + (0 − 1) + (0 − 1)", "jede Potenz mit negativer Basis als −1 gerechnet"),
        (3, "1 + 1 + 1", "jede Potenz als +1 gerechnet")],
       "Bei negativer Basis entscheidet der Exponent: gerade gibt plus, ungerade gibt minus. (−1)⁹⁹ = −1, (−1)¹⁰⁰ = 1, (−1)¹⁰¹ = −1. Summe: −1 + 1 − 1 = −1.")["idee"] = "paritaet|Vorzeichen großer Exponenten nur aus gerade/ungerade"
B.luecken("negativ", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind rechnet mit der Zahl 5.\n" +
          "Zeile 1: (−5)² = (−5) · (−5) = 25.\nZeile 2: −5² = (−5) · (−5) = 25.\nZeile 3: Also sind −5² und (−5)² gleich.\nZeile 4: Beide haben den Wert 25.\n" + ZF + "wie groß ist −5² richtig?",
          "Fehler in Zeile □, richtig: □", [2, -25], ["2", "0 − 5 · 5"],
          [(1, 3, "3", "Zeile 3 gewählt, weil dort das Wort „gleich“ steht; entstanden ist der Fehler schon in Zeile 2"),
           (2, 25, "5 · 5", "die Klammer um −5 stillschweigend dazugedacht"),
           (2, -10, "(0 − 5) · 2", "Basis mal Exponent gerechnet")],
          "Zeile 2 ist falsch: Ohne Klammer gehört das Minus nicht zur Basis. −5² heißt −(5 · 5) = −25. Nur (−5)² = 25.")["idee"] = "fehler|Fehler-Detektiv: Klammer fehlt, Minus nicht Teil der Basis"
B.auswahl("negativ", "korrektur", 2, "begruenden", None,
          "Welche Aussage über (−3)⁴ und (−3)⁵ stimmt?",
          ["(−3)⁴ ist positiv, (−3)⁵ ist negativ, denn gerader Exponent gibt plus und ungerader minus.",
           "Beide sind negativ, denn die Basis −3 ist negativ.",
           "Beide sind positiv, denn Minus mal Minus ergibt Plus.",
           "(−3)⁴ ist negativ, (−3)⁵ ist positiv, denn gerader Exponent gibt minus und ungerader plus."],
          0,
          {1: "gemeint, das Vorzeichen der Basis bleibe immer erhalten",
           2: "nur an Minus mal Minus gedacht und die weiteren Faktoren nicht beachtet",
           3: "die Regel für gerade und ungerade Exponenten vertauscht"},
          "(−3)⁴ = (−3) · (−3) · (−3) · (−3) = 81, positiv. (−3)⁵ = 81 · (−3) = −243, negativ. Bei geradem Exponenten ist das Ergebnis positiv, bei ungeradem negativ.")["idee"] = "vorzeichenregel|gerade und ungerade Exponenten gegenüberstellen"
B.zahl("negativ", "sicherung", 2, "darstellung", None,
       "Beachte: −3⁴ heißt −(3⁴). Um wie viel ist (−3)⁴ größer als −3⁴?",
       162, "81 − (0 − 81)",
       [(0, "81 − 81", "beide Terme für 81 gehalten"),
        (81, "81 − 0", "−3⁴ nicht als −81, sondern als 0 gelesen")],
       "(−3)⁴ = 81, denn die Basis ist −3 und der Exponent 4 ist gerade. −3⁴ = −(3 · 3 · 3 · 3) = −81, denn das Minus gehört nicht zur Basis. Unterschied: 81 − (−81) = 162.")["idee"] = "klammer|Wert mit und ohne Klammer vergleichen"
B.auswahl("negativ", "sicherung", 3, "begruenden", None,
          "Gibt es eine ganze Zahl x (… −2, −1, 0, 1, …) mit x² = −9? Dabei ist x² = x · x. Welche Aussage stimmt?",
          ["Es gibt keine solche Zahl, denn eine ganze Zahl hoch 2 ist 0 oder positiv.",
           "x = −3 passt, denn die Klammer um −3 kann man weglassen: x² = −3² = −9.",
           "x = −3 passt, denn (−3) · (−3) = −9.",
           "x = 3 passt, denn 3² = 9 und das Minus bleibt von der rechten Seite übrig."],
          0,
          {1: "die Klammer um die negative Basis weggelassen, obwohl sie das Minus zur Basis macht: (−3)² = 9",
           2: ("(−3) · (−3) falsch gerechnet: Minus mal Minus ergibt plus, also 9", "(0 − 3) · (0 − 3)"),
           3: "behauptet, das Minus der rechten Seite bleibe bei x = 3 übrig, obwohl 3² gleich 9 ist"},
          "Eine ganze Zahl hoch 2 ist 0 oder positiv: Für x = 3 ist 3² = 9, für x = −3 ist (−3)² = (−3) · (−3) = 9. Auch bei x = 0 ist 0² = 0. Eine Lösung von x² = −9 gibt es nicht.")["idee"] = "unmoeglichkeit|x² kann nicht negativ sein, obwohl −3² = −9 gilt"
