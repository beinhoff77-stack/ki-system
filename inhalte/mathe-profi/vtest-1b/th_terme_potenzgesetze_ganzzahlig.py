T = "terme.potenzgesetze_ganzzahlig"
LP = "M8 4 Bruchterme und Bruchgleichungen (Potenzgesetze mit ganzzahligen Exponenten)"
# Welle 2, Kind 2 (Klasse 8). Je Lernziel 1 Test + 2 Korrektur + 2 Sicherung, Feld schema (höchstens eine Schema-Aufgabe je Lernziel, nie der Test).
# Wortlisten, Blindlösung und Tabelle je Aufgabe: bericht-welle2-terme.potenzgesetze_ganzzahlig.md.

REGEL[(T, "warum_gilt")] = REGEL[(T, "exponent_und_potenz")] = REGEL[(T, "fehler_ganz")] = "rr.potenz"
ABG[(T, "warum_gilt")] = "Die Übungen rechnen ein Gesetz mit Werten nach; hier wird aus dem Gesetz abgeleitet, welchen Wert 2⁰ und 2⁻³ haben müssen, eine Wachstumssachlage über heute hinaus zurückgerechnet und begründet, warum 7⁰ = 1 ist."
ABG[(T, "exponent_und_potenz")] = "Die Übungen bestimmen den Exponenten einer Potenz einer Potenz; hier wird rückwärts aus dem Wert auf den Exponenten geschlossen, eine Basis aus einem Produkt mit gleichem Exponenten bestimmt und begründet, warum die Reihenfolge der Exponenten egal ist."
ABG[(T, "fehler_ganz")] = "Die Übungen nennen den richtigen Exponenten zu einer falschen Rechnung; hier wird in einer mehrzeiligen Rechnung der erste Fehler gesucht, aus einem falschen Ergebnis auf die Aufgabe zurückgeschlossen und die Rolle der Klammer bei negativer Basis begründet."

# ───────── warum_gilt ─────────
# Test (Stufe 3): aus dem Gesetz folgt, welchen Wert 2⁰ und 2⁻³ haben müssen
neu(T, "warum_gilt", "test", "rueckwaerts", L(
    "Das Potenzgesetz 2ᵐ · 2ⁿ = 2ᵐ⁺ⁿ soll auch für die Exponenten 0 und −3 gelten. Welchen Wert muss 2⁰ haben, damit 2³ · 2⁰ = 2³⁺⁰ stimmt? "
    "Und welchen Wert muss 2⁻³ haben, damit 2³ · 2⁻³ = 2⁰ stimmt?",
    "2⁰ = □; 2⁻³ = 1/□", [1, 8], ["8 / 8", "2 * 2 * 2"], [next(z for z in range(-5, 6) if 8 * z == 8), next(n for n in range(1, 100) if F(8, n) == 1)],
    "2³ · 2⁰ = 2³⁺⁰ = 2³ = 8. Also gilt 8 · 2⁰ = 8, und das geht nur mit 2⁰ = 1. "
    "2³ · 2⁻³ = 2³⁺⁽⁻³⁾ = 2⁰ = 1. Also gilt 8 · 2⁻³ = 1, und das geht nur mit 2⁻³ = 1/8. So passen die Werte 2⁰ = 1 und 2⁻³ = 1/8 zum Gesetz.",
    {0: [(0, "geglaubt, der Exponent 0 ergebe 0; dann wäre 8 · 0 = 0 und nicht 8", "0"),
         (2, "2⁰ für 2 gehalten; dann wäre 2³ · 2⁰ doppelt so groß wie 2³", "2")],
     1: [(6, "Basis und Exponent malgenommen", "2 * 3"),
         (-8, "geglaubt, der negative Exponent mache die Zahl negativ", "-8")]}),
    lp=LP, idee="wert_aus_gesetz", schema=False)
# Korrektur 1 (Stufe 2): Darstellungswechsel – Wachstum über heute hinaus zurückrechnen
neu(T, "warum_gilt", "korrektur", "darstellung", L(
    "Eine Algenfläche verdreifacht sich jeden Tag; heute ist sie 1 m² groß. Wie groß war sie vor 2 Tagen? Und wievielmal so groß wie vor 2 Tagen ist sie in 3 Tagen?",
    "vor 2 Tagen: 1/□ m²; in 3 Tagen: □-mal so groß wie vor 2 Tagen", [9, 243], ["3 * 3", "3 ** 5"], [F(1) / (F(1, 3) ** 2), (3 ** 3) / (F(1, 3) ** 2)],
    "Einen Tag zurück heißt durch 3 teilen: gestern 1/3 m², vor 2 Tagen 1/9 m², das ist 3⁻². In 3 Tagen ist sie 3³ = 27 m² groß. "
    "27 : (1/9) = 27 · 9 = 243. Mit dem Gesetz: Von vor 2 Tagen bis in 3 Tagen sind es 5 Tage, also 3⁵ = 243; das passt zu 3³ : 3⁻² = 3³⁻⁽⁻²⁾ = 3⁵.",
    {0: [(6, "zwei Tage zurück mit 3 · 2 gerechnet", "3 * 2"),
         (-9, "für 3⁻² die negative Zahl −9 genommen", "-9")],
     1: [(27, "nur die 3 Tage ab heute gezählt", "3 * 3 * 3"),
         (3, "die Exponenten 3 und −2 addiert statt den Abstand der Tage genommen: 3¹", "3")]}),
    lp=LP, idee="algen_zurueck", schema=False)
# Korrektur 2 (Stufe 2): umkehren – Exponent aus dem Wert eines Produkts
neu(T, "warum_gilt", "korrektur", "umkehr", Z(
    "Zur Erinnerung: Ein negativer Exponent bedeutet einen Kehrbruch, a⁻ⁿ = 1/aⁿ, z. B. 2⁻² = 1/4. Die Potenz 5³ wird mit einer Potenz 5ᵏ malgenommen; k ist eine ganze Zahl. Das Ergebnis ist 1/25. Welche Zahl ist k?",
    -5, "-2 - 3", next(k for k in range(-20, 21) if F(5) ** k * 5 ** 3 == F(1, 25)),
    "1/25 = 1/5² = 5⁻². Nach dem Gesetz ist 5³ · 5ᵏ = 5³⁺ᵏ. Also 3 + k = −2 und k = −5. Probe mit Werten: 125 · 1/3125 = 1/25.",
    [B("-2", "nur den Exponenten des Ergebnisses genommen"),
     B("-2 + 3", "3 addiert statt abgezogen"),
     B("2 - 3", "das Ergebnis als 5 hoch 2 gelesen")]),
    form="umkehren", lp=LP, idee="exponent_aus_wert", schema=False)
# Sicherung 1 (Stufe 3): warum 7⁰ = 1 sein muss
neu(T, "warum_gilt", "sicherung", "begruenden", W(
    "Das Gesetz 7ᵐ · 7ⁿ = 7ᵐ⁺ⁿ soll auch für den Exponenten 0 gelten. Welche Überlegung ist richtig?",
    "Aus 7² · 7⁰ = 7²⁺⁰ = 7² folgt, dass Malnehmen mit 7⁰ nichts ändert; also ist 7⁰ = 1.",
    [("Aus 7⁰ = 7 · 0 folgt, dass 7⁰ = 0 ist.", "die Potenz mit einem Produkt verwechselt; 7⁰ heißt nicht 7 · 0"),
     ("Aus 7² · 7⁰ = 7² folgt, dass 7⁰ beim Malnehmen wie eine 0 beim Addieren wirkt; also ist 7⁰ = 0.", "Malnehmen und Addieren verwechselt; wer mit 0 malnimmt, erhält 0 und nicht 7²"),
     ("Aus 7¹ = 7 folgt, dass sich der Wert nicht ändert, wenn der Exponent um 1 sinkt; also ist 7⁰ = 7.", "übersehen, dass beim Senken des Exponenten um 1 durch 7 geteilt wird")],
    "Nach dem Gesetz ist 7² · 7⁰ = 7²⁺⁰ = 7² = 49. Also 49 · 7⁰ = 49. Malnehmen ändert hier nichts, das geht nur mit dem Faktor 1: 7⁰ = 1. "
    "Mit 7⁰ = 0 käme 49 · 0 = 0 heraus, mit 7⁰ = 7 käme 343 heraus. Auch das Muster passt: 7² = 49, 7¹ = 7, 7⁰ = 1, jeder Schritt teilt durch 7.",
    lambda: 49 * 1 == 49 and 49 * 0 != 49 and 49 * 7 == 343 != 49 and F(7, 7) == 1, pos=3),
    lp=LP, idee="hoch_null_begruenden", schema=False)
# Sicherung 2 (Stufe 2): Schema-Aufgabe des Lernziels – Gesetz mit Werten nachrechnen
neu(T, "warum_gilt", "sicherung", "mehrschritt", L(
    "Zur Erinnerung: Ein negativer Exponent bedeutet einen Kehrbruch, a⁻ⁿ = 1/aⁿ, z. B. 2⁻² = 1/4. Rechne 4⁻¹ · 4³ mit Werten aus und schreibe das Ergebnis als Potenz von 4.",
    "4⁻¹ = 1/□; 4³ = □; 4⁻¹ · 4³ = □ = 4 hoch □", [4, 64, 16, 2], ["4", "4 * 4 * 4", "64 / 4", "-1 + 3"], [4, 4 ** 3, F(4) ** -1 * 4 ** 3, next(j for j in range(-9, 10) if F(4) ** j == F(4) ** -1 * 4 ** 3)],
    "4⁻¹ = 1/4 und 4³ = 64. Also 4⁻¹ · 4³ = 64/4 = 16, und 16 = 4 · 4 = 4². Das passt zum Gesetz: −1 + 3 = 2. Es gilt also auch mit dem Exponenten −1.",
    {0: [(-4, "4⁻¹ für die negative Zahl −4 gehalten", "-4")],
     1: [(12, "4 · 3 gerechnet statt 4 · 4 · 4", "4 * 3")],
     2: [(256, "4 · 64 gerechnet statt 64 : 4", "4 * 64")],
     3: [(-3, "die Exponenten −1 und 3 malgenommen statt addiert", "-1 * 3"),
         (4, "die Exponenten voneinander abgezogen: 3 − (−1)", "3 + 1")]}),
    lp=LP, idee="gesetz_mit_werten", schema=True)

# ───────── exponent_und_potenz ─────────
# Test (Stufe 3): Exponent rückwärts aus dem Wert, dann gleicher Exponent
neu(T, "exponent_und_potenz", "test", "rueckwaerts", L(
    "Für welche ganze Zahl k gilt (2⁻³)ᵏ = 64? Und welche Potenz von 10 ist 4ᵏ · 25ᵏ für dieses k?",
    "k = □; 4ᵏ · 25ᵏ = 10 hoch □", [-2, -4], ["-6 / 3", "2 * (-2)"], [next(k for k in range(-10, 11) if F(2) ** (-3 * k) == 64), next(j for j in range(-20, 21) if F(4) ** -2 * F(25) ** -2 == F(10) ** j)],
    "64 = 2⁶. Bei einer Potenz einer Potenz werden die Exponenten malgenommen: (2⁻³)ᵏ = 2⁻³ᵏ. Also −3 · k = 6 und k = −2. Probe: (2⁻³)⁻² = 2⁶ = 64. "
    "Gleicher Exponent: 4⁻² · 25⁻² = (4 · 25)⁻² = 100⁻². Und 100 = 10², also 100⁻² = (10²)⁻² = 10⁻⁴.",
    {0: [(2, "das Vorzeichen übersehen; mit k = 2 ergäbe sich ein Bruch statt 64", "2"),
         (9, "die Exponenten addiert statt malgenommen: −3 + k = 6", "6 + 3")],
     1: [(-2, "100⁻² für eine Potenz von 10 gehalten und 100 = 10² nicht beachtet", "-2"),
         (4, "das Vorzeichen von k übersehen", "2 * 2")]}),
    lp=LP, idee="exponent_rueckwaerts", schema=False)
# Korrektur 1 (Stufe 2): Darstellungswechsel – Volumen eines kleinen Würfels als Zehnerpotenz
neu(T, "exponent_und_potenz", "korrektur", "darstellung", L(
    "Zur Erinnerung: Ein negativer Exponent bedeutet einen Kehrbruch, a⁻ⁿ = 1/aⁿ, z. B. 2⁻² = 1/4. Ein Würfel hat die Kantenlänge 10⁻¹ m, sein Volumen ist (10⁻¹)³ m³. Schreibe das Volumen als Potenz von 10, also als 10ᵏ m³. "
    "Wie viele solche Würfel nehmen zusammen genau so viel Raum ein wie ein Würfel mit 1 m Kantenlänge?",
    "Volumen 10ᵏ m³ mit k = □; Anzahl: □", [-3, 1000], ["-1 * 3", "10 ** 3"], [-3, 1 / (F(10) ** -1) ** 3],
    "Potenz einer Potenz: Exponenten malnehmen, (10⁻¹)³ = 10⁻³ m³ = 1/1000 m³. Ein Würfel mit 1 m Kantenlänge hat 1 m³. "
    "1 : (1/1000) = 1000, also passen 1000 kleine Würfel hinein: 10 in jede Richtung, 10 · 10 · 10 = 1000.",
    {0: [(2, "die Exponenten addiert: −1 + 3", "-1 + 3"),
         (-4, "−1 und 3 voneinander abgezogen: −1 − 3", "-1 - 3")],
     1: [(30, "10 · 3 gerechnet", "10 * 3"),
         (100, "nur 10 · 10 gerechnet", "10 * 10")]}),
    lp=LP, idee="wuerfel_volumen", schema=False)
# Korrektur 2 (Stufe 2): umkehren – Basis aus einem Produkt mit gleichem Exponenten
neu(T, "exponent_und_potenz", "korrektur", "umkehr", Z(
    "Zur Erinnerung: Ein negativer Exponent bedeutet einen Kehrbruch, a⁻ⁿ = 1/aⁿ, z. B. 3⁻² = 1/9. Für welche positive ganze Zahl b gilt 2⁻² · b⁻² = 1/196?",
    7, "14 / 2", next(b for b in range(1, 200) if F(2) ** -2 * F(b) ** -2 == F(1, 196)),
    "Gleicher Exponent: 2⁻² · b⁻² = (2 · b)⁻² = 1/(2b)². Also (2b)² = 196, und weil 2b positiv ist, 2b = 14. Dann b = 7. Probe: 1/4 · 1/49 = 1/196.",
    [B("196 / 2", "196 durch 2 geteilt und den Exponenten −2 übersehen"),
     B("196 / 4", "196 durch 2² = 4 geteilt und vergessen, dass dann noch b² = 49 dasteht"),
     B("14", "richtig 2b = 14 erhalten, aber nicht durch 2 geteilt")]),
    form="umkehren", lp=LP, idee="basis_rueckwaerts", schema=False)
# Sicherung 1 (Stufe 3): Reihenfolge der Exponenten bei der Potenz einer Potenz
neu(T, "exponent_und_potenz", "sicherung", "begruenden", W(
    "Welche Aussage über (10⁴)⁻² und (10⁻²)⁴ stimmt?",
    "Beide sind gleich 10⁻⁸, denn in beiden Fällen werden die Exponenten 4 und −2 malgenommen.",
    [("Beide sind gleich 10², denn bei einer Potenz einer Potenz werden die Exponenten addiert.", "Potenz einer Potenz mit dem Malnehmen gleicher Basen verwechselt; addiert wird nur bei 10⁴ · 10⁻²"),
     ("Sie sind verschieden, denn (10⁴)⁻² ist negativ und (10⁻²)⁴ ist positiv.", "geglaubt, der negative Exponent mache die Zahl negativ; (10⁴)⁻² = 1/10000²"),
     ("Sie sind verschieden, denn bei einer Potenz einer Potenz kommt es auf die Reihenfolge der Exponenten an.", "übersehen, dass 4 · (−2) dasselbe ist wie (−2) · 4; beide sind 10⁻⁸")],
    "(10⁴)⁻² = 10000⁻² = 1/100000000 und (10⁻²)⁴ = (1/100)⁴ = 1/100000000. Mit dem Gesetz: 4 · (−2) = −8 und (−2) · 4 = −8, beide sind 10⁻⁸. Addieren würde 10² = 100 geben, das stimmt nicht.",
    lambda: (F(10) ** 4) ** -2 == (F(10) ** -2) ** 4 == F(10) ** -8 and F(10) ** -8 > 0 and F(100) != F(10) ** -8, pos=0),
    lp=LP, idee="reihenfolge_egal", schema=False)
# Sicherung 2 (Stufe 2): Schema-Aufgabe des Lernziels – als Zehnerpotenz schreiben
neu(T, "exponent_und_potenz", "sicherung", "mehrschritt", L(
    "Schreibe (10⁻²)⁴ und 2⁻³ · 5⁻³ jeweils als Potenz von 10.",
    "(10⁻²)⁴ = 10 hoch □; 2⁻³ · 5⁻³ = 10 hoch □", [-8, -3], ["-2 * 4", "-3"], [next(k for k in range(-20, 21) if (F(10) ** -2) ** 4 == F(10) ** k), next(k for k in range(-20, 21) if F(2) ** -3 * F(5) ** -3 == F(10) ** k)],
    "Potenz einer Potenz: (10⁻²)⁴ = 10⁻²·⁴ = 10⁻⁸. Gleicher Exponent: 2⁻³ · 5⁻³ = (2 · 5)⁻³ = 10⁻³.",
    {0: [(2, "die Exponenten addiert: −2 + 4", "-2 + 4"),
         (-6, "−2 und 4 voneinander abgezogen: −2 − 4", "-2 - 4")],
     1: [(-6, "die Exponenten addiert: −3 + (−3)", "-3 - 3"),
         (3, "das Vorzeichen vergessen", "3")]}),
    lp=LP, idee="als_zehnerpotenz", schema=True)

# ───────── fehler_ganz ─────────
# Test (Stufe 3): Fehler-Detektiv in einer mehrzeiligen Rechnung
neu(T, "fehler_ganz", "test", "fehler", L(
    "Ein Kind berechnet (2⁻²)³ · 4². Zeile 1: (2⁻²)³ = 2⁻⁵. Zeile 2: 4² = 2⁴. Zeile 3: 2⁻⁵ · 2⁴ = 2⁻¹. Zeile 4: Das Ergebnis ist 1/2. "
    "In welcher Zeile steckt der erste Fehler, und welches Ergebnis ist richtig?",
    "Fehler in Zeile □; richtiges Ergebnis: 1/□", [1, 4], ["1", "2 * 2"], [1, 1 / ((F(2) ** -2) ** 3 * F(4) ** 2)],
    "Zeile 1 ist falsch: Bei einer Potenz einer Potenz werden die Exponenten malgenommen, (−2) · 3 = −6, also (2⁻²)³ = 2⁻⁶. Das Kind hat addiert. "
    "Zeile 2 stimmt: 4² = 16 = 2⁴. Richtig weiter: 2⁻⁶ · 2⁴ = 2⁻⁶⁺⁴ = 2⁻² = 1/4. Zahlenprobe: (1/4)³ = 1/64, und 1/64 · 16 = 1/4.",
    {0: [(2, "4² = 2⁴ für falsch gehalten; 4² = 16 = 2⁴ stimmt", "2"),
         (3, "Zeile 3 für den ersten Fehler gehalten; sie folgt richtig aus Zeile 1 und 2", "3")],
     1: [(2, "das Ergebnis des Kindes übernommen", "2"),
         (-4, "für 2⁻² die negative Zahl −4 genommen", "-4")]}),
    form="fehler_detektiv", lp=LP, idee="erster_fehler", schema=False)
# Korrektur 1 (Stufe 2): Schema-Aufgabe des Lernziels – Zahlenprobe durchführen
neu(T, "fehler_ganz", "korrektur", "darstellung", L(
    "Ein Kind schreibt: 3⁻¹ · 3⁻¹ = 3¹ = 3. Mache eine Zahlenprobe: Welchen Wert hat 3⁻¹, und welchen Wert hat 3⁻¹ · 3⁻¹ wirklich?",
    "3⁻¹ = 1/□; 3⁻¹ · 3⁻¹ = 1/□", [3, 9], ["3", "3 * 3"], [1 / F(3) ** -1, 1 / (F(3) ** -1 * F(3) ** -1)],
    "3⁻¹ = 1/3. Also 3⁻¹ · 3⁻¹ = 1/3 · 1/3 = 1/9. Das Kind hat die Exponenten malgenommen: (−1) · (−1) = 1. Richtig wird addiert: −1 + (−1) = −2, und 3⁻² = 1/9.",
    {0: [(-3, "3⁻¹ für die negative Zahl −3 gehalten", "-3")],
     1: [(6, "die Nenner addiert statt malgenommen: 3 + 3", "3 + 3"),
         (1, "die Exponenten voneinander abgezogen: 3⁰ = 1", "1")]}),
    lp=LP, idee="zahlenprobe", schema=True)
# Korrektur 2 (Stufe 2): umkehren – aus einem falschen Ergebnis auf die Aufgabe zurückschließen
neu(T, "fehler_ganz", "korrektur", "umkehr", Z(
    "Ein Kind sollte 2⁻⁴ · 2ᵐ vereinfachen; m ist eine ganze Zahl. Es hat die Exponenten malgenommen statt addiert und 2⁸ erhalten. "
    "Welchen Exponenten k hat das richtige Ergebnis 2ᵏ?",
    -6, "-4 + 8 / (-4)", next(-4 + m for m in range(-20, 21) if -4 * m == 8),
    "Malgenommen: (−4) · m = 8, also m = −2. Die Aufgabe war 2⁻⁴ · 2⁻². Richtig wird addiert: −4 + (−2) = −6. Zahlenprobe: 1/16 · 1/4 = 1/64 = 2⁻⁶.",
    [B("8", "das falsche Ergebnis des Kindes übernommen"),
     B("-4 + 8", "die 8 als zweiten Exponenten genommen und addiert"),
     B("8 / (-4)", "den Exponenten m der Aufgabe statt k angegeben")]),
    form="umkehren", lp=LP, idee="aufgabe_zurueck", schema=False)
# Sicherung 1 (Stufe 3): Klammer bei negativer Basis
neu(T, "fehler_ganz", "sicherung", "begruenden", W(
    "Zur Erinnerung: Ein negativer Exponent bedeutet einen Kehrbruch, a⁻ⁿ = 1/aⁿ, z. B. 3⁻² = 1/9. Welche Aussage über (−2)⁻² und −(2⁻²) stimmt?",
    "(−2)⁻² ist 1/4 und −(2⁻²) ist −1/4, denn bei (−2)⁻² ist −2 die Basis, bei −(2⁻²) kommt das Minus erst nach dem Rechnen davor.",
    [("(−2)⁻² ist −1/4 und −(2⁻²) ist −1/4, denn in beiden Fällen steht ein Minus vor der 2, und es bleibt beim Kehrbruch erhalten.",
      "übersehen, dass bei (−2)⁻² die ganze Zahl −2 zweimal mit sich malgenommen wird: (−2) · (−2) = 4, also (−2)⁻² = 1/4"),
     ("(−2)⁻² ist 1/4 und −(2⁻²) ist 1/4, denn der gerade Exponent macht das Ergebnis in beiden Fällen positiv, mit oder ohne Klammer.",
      "übersehen, dass bei −(2⁻²) das Minus nicht zur Basis gehört; erst 2⁻² = 1/4, dann das Minus davor: −1/4"),
     ("(−2)⁻² ist −1/4 und −(2⁻²) ist 1/4, denn bei (−2)⁻² bleibt das Minus der Basis stehen, bei −(2⁻²) heben sich zwei Minus auf.",
      "das Minus vor der Klammer mit dem Minus im Exponenten verrechnet; der negative Exponent ist kein Vorzeichen, er bedeutet den Kehrbruch")],
    "Bei (−2)⁻² ist die Basis −2: (−2)⁻² = 1/(−2)², und (−2) · (−2) = 4, also 1/4. Bei −(2⁻²) rechnet man erst 2⁻² = 1/4 und setzt dann das Minus davor: −1/4. "
    "Der negative Exponent macht keine Zahl negativ; er bedeutet den Kehrbruch. Man braucht beide Werte, um die richtige Aussage zu finden.",
    lambda: F(-2) ** -2 == F(1, 4) and -(F(2) ** -2) == F(-1, 4) and F(-2) ** -2 != -(F(2) ** -2), pos=0),
    lp=LP, idee="klammer_negative_basis", schema=False)
# Sicherung 2 (Stufe 2): Zahlenprobe zeigt den Fehler beim Teilen durch eine Potenz mit negativem Exponenten
neu(T, "fehler_ganz", "sicherung", "darstellung", Z(
    "Ein Kind vereinfacht x⁻⁴ · x⁶ : x⁻¹ zu x¹; x steht für eine Zahl ungleich 0. Welchen Wert hat x⁻⁴ · x⁶ : x⁻¹ für x = 2 wirklich?",
    8, "2 * 2 * 2", F(2) ** -4 * 2 ** 6 / F(2) ** -1,
    "Mit Werten: 2⁻⁴ = 1/16, 2⁶ = 64, 2⁻¹ = 1/2. 1/16 · 64 = 4, und 4 : (1/2) = 8. Mit den Gesetzen: −4 + 6 = 2, beim Teilen abziehen: 2 − (−1) = 3, also x³ und 2³ = 8. "
    "Das Kind hat −1 abgezogen wie +1; sein Ergebnis x¹ gäbe 2.",
    [B("2", "dem Kind geglaubt; beim Teilen durch x⁻¹ wird −1 abgezogen, das gibt + 1"),
     B("2 * 2 * 2 * 2 * 2 * 2", "geglaubt, x⁻⁴ und x⁻¹ höben sich auf, und nur x⁶ ausgerechnet")]),
    form="bruecke", lp=LP, idee="teilen_negativer_exponent", schema=False)
