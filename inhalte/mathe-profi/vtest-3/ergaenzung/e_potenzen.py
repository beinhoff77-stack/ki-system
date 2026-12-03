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
B.zahl("vertauschen", "test", 3, "transfer", None,
       "a² heißt a · a. „2 hoch a“ ist das Produkt aus a Faktoren 2. Für welche der Zahlen a = 3, 4, 5, 6 ist a² gleich 2 hoch a?",
       4, "4",
       [(3, "3", "9 und 8 für gleich gehalten, weil sie fast gleich sind"),
        (5, "5", "25 und 32 für gleich gehalten, weil sie fast gleich sind"),
        (6, "6", "36 und 64 für gleich gehalten, weil dieselbe Zahl 6 vorkommt")],
       "Man rechnet beide Werte aus. a = 3: 9 und 8. a = 4: 16 und 16. a = 5: 25 und 32. a = 6: 36 und 64. Nur bei a = 4 sind die Werte gleich.")["idee"] = "sonderfall|ein Wert, bei dem Basis und Exponent gleich wirken"
B.luecken("vertauschen", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind vergleicht 3⁴ und 4³.\n" +
          "Zeile 1: 3⁴ = 3 · 3 · 3 · 3 = 81.\nZeile 2: 4³ = 4 · 4 · 4 = 64.\nZeile 3: 81 und 64 sind verschiedene Zahlen.\nZeile 4: Trotzdem sind 3⁴ und 4³ gleich, es kommen ja 3 und 4 vor.\n" + ZF + "um wie viel ist 3⁴ größer als 4³?",
          "Fehler in Zeile □, 3⁴ ist größer um □", [4, 17], ["4", "81 − 64"],
          [(1, 3, "3", "Zeile 3 gewählt, obwohl dort nur etwas Richtiges über die Werte steht"),
           (2, 0, "81 − 81", "beide Potenzen für gleich gehalten"),
           (2, 145, "81 + 64", "die beiden Werte addiert statt voneinander abgezogen")],
          "Zeile 4 ist falsch: Gleiche Zahlen in anderer Rolle ergeben hier verschiedene Werte, 81 und 64. Der Unterschied ist 81 − 64 = 17.")["idee"] = "fehler|Fehler-Detektiv: „dieselben Zahlen“ als „gleicher Wert“ gelesen"
B.auswahl("vertauschen", "korrektur", 2, "begruenden", None,
          "Ein Kind schreibt 5 · 5 · 5 als 3⁵. Welche Aussage stimmt?",
          ["Das ist falsch, denn die Basis ist 5 und es sind 3 Faktoren, also 5³.",
           "Das ist richtig, denn in 5 · 5 · 5 kommen die Zahlen 3 und 5 vor.",
           "Das ist richtig, denn die Basis ist die Zahl der Faktoren.",
           "Das ist richtig, denn man darf Basis und Exponent tauschen."],
          0,
          {1: "an die Anzahl der Fünfen und die Zahl 3 gedacht, aber die Rollen nicht beachtet",
           2: "Basis und Exponent verwechselt: die Zahl der Faktoren ist der Exponent",
           3: ("gedacht, Basis und Exponent dürfe man tauschen, obwohl 3⁵ = 243 und 5³ = 125", "3 · 3 · 3 · 3 · 3")},
          "In 5 · 5 · 5 wird die Zahl 5 dreimal malgenommen. Die Basis ist 5, der Exponent ist 3: 5³ = 125. 3⁵ wäre 3 · 3 · 3 · 3 · 3 = 243.")["idee"] = "darstellung|Malkette als Potenz schreiben"
B.auswahl("vertauschen", "sicherung", 3, "darstellung", None,
          "Ein Blatt Papier wird gefaltet, jedes Falten verdoppelt die Zahl der Lagen. Welche Potenz gibt die Zahl der Lagen nach 5 Faltungen an?",
          ["2⁵, denn es wird fünfmal mit 2 malgenommen.",
           "5², denn es wird zweimal mit 5 malgenommen.",
           "2 · 5, denn jede Faltung zählt zwei dazu.",
           "2 + 5, denn zu 2 kommt die Zahl der Faltungen."],
          0,
          {1: ("Basis und Exponent vertauscht: 5² = 25 statt 2⁵ = 32", "5 · 5"),
           2: ("Basis mal Exponent gerechnet: 10", "2 · 5"),
           3: ("Basis und Exponent addiert: 7", "2 + 5")},
          "Jede Faltung malnimmt die Lagen mit 2. Nach 5 Faltungen: 2 · 2 · 2 · 2 · 2 = 2⁵ = 32. Die Basis 2 ist der Faktor, der Exponent 5 zählt die Faltungen.")["idee"] = "darstellung|Wachstumsgeschichte als Potenz schreiben"
B.auswahl("vertauschen", "sicherung", 2, "darstellung", None,
          "Welche Zahl ist größer, 5² oder 2⁵?",
          ["2⁵ ist größer, denn 2⁵ = 32 und 5² = 25.",
           "5² ist größer, denn die Basis 5 ist größer als die Basis 2.",
           "Beide sind gleich, denn es kommen dieselben Zahlen 5 und 2 vor.",
           "Man kann das nicht vergleichen, denn die Basen sind verschieden."],
          0,
          {1: "nur die Basen verglichen und die Exponenten nicht beachtet",
           2: "„dieselben Zahlen“ als „gleicher Wert“ gelesen",
           3: "gedacht, nur Potenzen mit gleicher Basis ließen sich vergleichen"},
          "Man rechnet beide Werte aus. 5² = 5 · 5 = 25. 2⁵ = 2 · 2 · 2 · 2 · 2 = 32. 32 ist größer als 25.")["idee"] = "vergleich|Basis und Exponent vertauscht, Werte vergleichen"

# ---------------- negativ ----------------
B.zahl("negativ", "test", 3, "transfer", None,
       "Für eine natürliche Zahl n gilt (−1)ⁿ = −1. Wie groß ist (−1)ⁿ⁺¹ + (−1)ⁿ⁺² + (−1)²ⁿ?",
       1, "1 + (0 − 1) + 1",
       [(3, "1 + 1 + 1", "alle drei Exponenten für gerade gehalten"),
        (-3, "(0 − 1) + (0 − 1) + (0 − 1)", "alle drei Exponenten für ungerade gehalten, weil n ungerade ist"),
        (-1, "1 + (0 − 1) + (0 − 1)", "den Exponenten 2n für ungerade gehalten, obwohl er immer gerade ist")],
       "Aus (−1)ⁿ = −1 folgt: n ist ungerade, denn bei geradem Exponenten käme +1 heraus. Dann ist n + 1 gerade, n + 2 ungerade und 2n gerade. Also (−1)ⁿ⁺¹ = 1, (−1)ⁿ⁺² = −1 und (−1)²ⁿ = 1. Summe: 1 − 1 + 1 = 1. Probe mit n = 3: (−1)⁴ + (−1)⁵ + (−1)⁶ = 1 − 1 + 1 = 1.")["idee"] = "bedingung|aus der Bedingung folgt: n ungerade, dann die Gerade/Ungerade-Regel auf neue Exponenten"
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
       "(−4)² heißt (−4) · (−4); ohne Klammer, −4², wäre es −(4 · 4). Wie groß ist (−4)²?",
       16, "(0 − 4) · (0 − 4)",
       [(-16, "0 − 4 · 4", "Minus mal Minus als Minus gerechnet"),
        (-8, "(0 − 4) · 2", "Basis mal Exponent gerechnet"),
        (8, "4 · 2", "Basis mal Exponent gerechnet und das Minus weggelassen")],
       "(−4)² = (−4) · (−4). Minus mal Minus ergibt Plus, also 4 · 4 = 16.")["idee"] = "klammer|negative Basis quadrieren"
B.zahl("negativ", "sicherung", 3, "transfer", None,
       "Wie viele ganze Zahlen x erfüllen x² = 25? (x² heißt x · x.)",
       2, "1 + 1",
       [(1, "1", "nur die positive Zahl 5 gefunden"),
        (0, "0", "gedacht, eine negative Zahl könne nicht Basis sein"),
        (25, "5 · 5", "den Wert statt der Zahl der Lösungen genannt")],
       "5 · 5 = 25 und (−5) · (−5) = 25. Andere ganze Zahlen geben 25 nicht: 4 · 4 = 16 und 6 · 6 = 36. Es gibt zwei Zahlen: 5 und −5.")["idee"] = "unmoeglichkeit|zwei Lösungen mit entgegengesetztem Vorzeichen"
