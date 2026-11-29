T = "terme.bruchterme"
LP = "M8 4 Bruchterme und Bruchgleichungen (Bruchterme: Definitionsmenge, Kürzen, Addieren, Umformungen prüfen)"
# Welle 2, Kind 2 (Klasse 8). Je Lernziel 1 Test + 2 Korrektur + 2 Sicherung, Feld schema (höchstens eine Schema-Aufgabe je Lernziel, nie der Test).
# Wortlisten, Blindlösung und Tabelle je Aufgabe: bericht-welle2-terme.bruchterme.md. Alle Auswahl-Aufgaben setzen ihren Platz selbst (pos=).


def _q(bis=30, nenner=12):
    """Bruchzahlen p/q mit |p/q| ≤ bis und q ≤ nenner (Probe „für jede Bruchzahl“ über eine dichte Auswahl)."""
    return sorted({F(p, q) for q in range(1, nenner + 1) for p in range(-bis * q, bis * q + 1)})


def _wert(term, x):
    """Wert eines Terms (Python-Ausdruck in x) an der Stelle x; None, wenn ein Nenner 0 wird."""
    try:
        return eval(term, {"F": F}, {"x": F(x)})
    except ZeroDivisionError:
        return None


def _verboten(term, kand=None):
    """Alle Zahlen der Probe-Auswahl, für die der Term nicht definiert ist."""
    return {x for x in (kand or _q(20, 8)) if _wert(term, x) is None}


def _gleich(t1, t2, kand=None):
    """Zwei Terme haben für jede Zahl, für die beide definiert sind, denselben Wert."""
    return all(_wert(t1, x) == _wert(t2, x) for x in (kand or _q(12, 6)) if _wert(t1, x) is not None and _wert(t2, x) is not None)


REGEL[(T, "definitionsmenge")] = "id.algebra.erlaubte_zahlen"
REGEL[(T, "kuerzen")] = REGEL[(T, "fehler_finden")] = "rr.kuerzen"
REGEL[(T, "addieren")] = "rr.bruchrechnen"
ABG[(T, "definitionsmenge")] = "Die Übungen bestimmen D eines einzelnen Nenners; hier wird D rückwärts zu einem Term gebaut, mit den in der Sachlage möglichen Zahlen verglichen und begründet, warum ein Nenner nie 0 wird."
ABG[(T, "kuerzen")] = "Die Übungen kürzen einen gegebenen Term; hier wird ein Term rückwärts so gebaut, dass er sich kürzen lässt, Kürzen beurteilt und untersucht, wie sich die erlaubten Zahlen beim Kürzen ändern."
ABG[(T, "addieren")] = "Die Übungen fassen zwei Brüche zusammen; hier wird ein fehlender Zähler rückwärts bestimmt, die Wahl des gemeinsamen Nenners beurteilt und eine Sachlage mit verschiedenen Nennern gelöst."
ABG[(T, "fehler_finden")] = "Die Übungen prüfen eine Umformung durch Einsetzen; hier wird gesucht, für welche Zahl eine falsche Umformung zufällig stimmt, ein falscher Schluss aus einem passenden Beispiel gefunden und eine Sachrechnung mit falsch gekürztem Term berichtigt."

BZ = "x für eine Bruchzahl (auch negativ, ganz oder 0)"

# ───────── definitionsmenge ─────────
# Test (Stufe 3): D rückwärts, und D zählt Zahlen, nicht Nenner
neu(T, "definitionsmenge", "test", "parameter", L(
    f"Im Term 5/(x − 3) + 2/(4x + a) steht x für eine Bruchzahl (auch negativ, ganz oder 0) und a für eine feste Bruchzahl. Für welche Zahl a ist die Definitionsmenge des Terms D = ℚ \\ {{−2; 3}}? "
    "Und für welche Zahl a fehlt in der Definitionsmenge nur eine einzige Zahl?",
    "D = ℚ \\ {−2; 3} für a = □; nur eine Zahl fehlt für a = □", [8, -12], ["4 * 2", "-4 * 3"],
    [next(a for a in range(-50, 51) if _verboten(f"F(5)/(x-3) + F(2)/(4*x+{a})") == {F(-2), F(3)}),
     next(a for a in range(-50, 51) if len(_verboten(f"F(5)/(x-3) + F(2)/(4*x+{a})")) == 1)],
    "Der Nenner x − 3 wird für x = 3 null. Die −2 muss also vom Nenner 4x + a kommen: 4 · (−2) + a = 0, also a = 8. Probe: 4x + 8 ist für x = −2 null. "
    "Nur eine Zahl fehlt in D, wenn beide Nenner bei derselben Zahl null werden. Der erste Nenner wird nur bei 3 null, also muss 4 · 3 + a = 0 sein: a = −12. "
    "Dann ist auch 4x − 12 für x = 3 null, und D = ℚ \\ {3}. Für jedes andere a fehlen in D genau zwei Zahlen.",
    {0: [(-8, "aus 4 · (−2) + a = 0 die Zahl a = −8 gemacht; richtig ist a = 8", "-4 * 2"),
         (2, "die verbotene Zahl −2 mit umgedrehtem Vorzeichen als a genommen und den Faktor 4 übersehen", "2")],
     1: [(-3, "a so gewählt, dass der zweite Nenner wie der erste aussieht: 4x − 3; der wird aber nicht bei x = 3 null", "-3"),
         (12, "aus 4 · 3 + a = 0 die Zahl a = 12 gemacht", "4 * 3")]}),
    lp=LP, idee="D_rueckwaerts_und_zaehlen", schema=False)
# Korrektur 1 (Stufe 2): Sachlage – Definitionsmenge gegen die in der Sachlage möglichen Zahlen
neu(T, "definitionsmenge", "korrektur", "einkleidung", L(
    "Eine Gruppe mietet für einen Ausflug einen Kleinbus für 240 €. Mit dabei sind 3 Betreuer, die nichts zahlen. x ist die Zahl aller Mitfahrenden, die Betreuer mitgezählt. "
    "Mindestens ein Kind fährt mit. Die Kinder teilen sich die Miete gleichmäßig; jedes Kind zahlt 240/(x − 3) Euro. Wie viele der Zahlen 0, 1, 2, 3, 4, 5 liegen in der Definitionsmenge dieses Terms? "
    "Und wie viele davon sind in dieser Sachlage als Zahl der Mitfahrenden möglich?",
    "in der Definitionsmenge: □ Zahlen; in der Sachlage möglich: □ Zahlen", [5, 2], ["6 - 1", "2"],
    [sum(1 for x in range(0, 6) if _wert("F(240)/(x-3)", x) is not None), sum(1 for x in range(0, 6) if x - 3 >= 1)],
    "Der Nenner x − 3 wird nur für x = 3 null. Von 0, 1, 2, 3, 4, 5 fehlt in der Definitionsmenge also nur die 3; 5 Zahlen liegen darin. "
    "Die Sachlage verlangt mehr: Die 3 Betreuer und mindestens ein Kind fahren mit, also ist x mindestens 4. "
    "Möglich sind also nur 4 und 5, das sind 2 Zahlen. Die Definitionsmenge hängt nur vom Nenner ab; was in der Sachlage möglich ist, muss man zusätzlich überlegen.",
    {0: [(6, "nicht beachtet, dass der Nenner für x = 3 null wird, und alle sechs Zahlen gezählt", "6"),
         (3, "die Zahlen 0, 1 und 2 aus der Definitionsmenge gestrichen, weil sie in der Sachlage nicht möglich sind; die Definitionsmenge hängt aber nur vom Nenner ab", "6 - 3")],
     1: [(3, "auch x = 3 als möglich gezählt; dann führe kein Kind mit", "3"),
         (5, "jede Zahl aus der Definitionsmenge für möglich gehalten", "6 - 1")]}),
    form="bruecke", lp=LP, idee="D_gegen_sachlage", schema=False)
# Korrektur 2 (Stufe 2): Schema-Aufgabe des Lernziels – D eines Terms mit zwei Nennern bestimmen
neu(T, "definitionsmenge", "korrektur", "mehrschritt", W(
    f"Im Term (x + 5)/(x − 5) + 3/(2x) steht {BZ}. Welche Menge ist die Definitionsmenge des Terms?",
    "D = ℚ \\ {0; 5}",
    [("D = ℚ \\ {−5; 0; 5}", "auch −5 ausgeschlossen, weil dort der Zähler x + 5 null wird; eine 0 im Zähler ist erlaubt"),
     ("D = ℚ \\ {5}", "den Nenner 2x übersehen; für x = 0 ist auch 2x null"),
     ("D = ℚ \\ {2; 5}", "aus dem Nenner 2x die Zahl 2 abgelesen; 2x wird aber für x = 0 null, nicht für x = 2")],
    "Jeden Nenner gleich 0 setzen: x − 5 = 0 bei x = 5, 2x = 0 bei x = 0. Der Zähler x + 5 darf 0 werden, er schließt nichts aus. Also D = ℚ \\ {0; 5}.",
    lambda: _verboten("(x+5)/(x-5) + F(3)/(2*x)") == {F(0), F(5)} and _wert("(x+5)/(x-5) + F(3)/(2*x)", -5) == F(3, -10) and _wert("(x+5)/(x-5) + F(3)/(2*x)", 2) is not None, pos=2),
    lp=LP, idee="D_zwei_nenner", schema=True)
# Sicherung 1 (Stufe 3): begründen, warum ein Nenner nie 0 wird
neu(T, "definitionsmenge", "sicherung", "begruenden", W(
    f"Tim sagt: „Der Term 3/(x² + 1) hat die Definitionsmenge ℚ \\ {{−1}}.“ Dabei steht {BZ}. Zur Erinnerung: Ein Quadrat x² = x · x ist für jede Zahl x größer als 0 oder gleich 0. Welche Aussage stimmt?",
    "D = ℚ, denn x² ist nie negativ, also ist x² + 1 mindestens 1.",
    [("D = ℚ \\ {−1}, denn für x = −1 wird der Nenner x² + 1 null.", "x² + 1 wie x + 1 behandelt; für x = −1 ist x² + 1 = 1 + 1 = 2"),
     ("D = ℚ \\ {−1; 1}, denn x² + 1 wird für x = 1 und für x = −1 null.", "x² + 1 mit x² − 1 verwechselt; für x = 1 und für x = −1 ist x² + 1 = 2"),
     ("D = ℚ \\ {0}, denn für x = 0 ist x² null und damit auch der Nenner.", "übersehen, dass zu x² noch 1 addiert wird; für x = 0 ist der Nenner 0 + 1 = 1")],
    "Ein Quadrat ist nie negativ: x² ist 0 oder größer. Dann ist x² + 1 mindestens 1 und nie 0. Kein x ist verboten, D = ℚ. "
    "Für x = −1 und für x = 1 ist der Nenner 1 + 1 = 2, für x = 0 ist er 1.",
    lambda: not _verboten("F(3)/(x*x+1)") and all((x * x + 1) >= 1 for x in _q(10, 6)) and (F(-1) ** 2 + 1) == 2 and (F(1) ** 2 + 1) == 2 and (F(0) ** 2 + 1) == 1, pos=0),
    lp=LP, idee="nenner_nie_null", schema=False)
# Sicherung 2 (Stufe 2): umkehren – gleiche Definitionsmenge für einen zweiten Term
neu(T, "definitionsmenge", "sicherung", "umkehr", Z(
    f"Im Term 5/(x + c) steht {BZ}, und c ist eine feste Bruchzahl. Für welche Zahl c hat dieser Term dieselbe Definitionsmenge wie der Term 3/(2x − 8)?",
    -4, "-8 / 2", next(c for c in range(-20, 21) if _verboten(f"F(5)/(x+{c})") == _verboten("F(3)/(2*x-8)")),
    "Der Nenner 2x − 8 wird null, wenn 2x = 8 ist, also bei x = 4. Der Term 3/(2x − 8) hat D = ℚ \\ {4}. Damit auch x + c genau bei x = 4 null wird, muss 4 + c = 0 sein: c = −4. Probe: 5/(x − 4) ist nur für x = 4 nicht definiert.",
    [B("-8", "die −8 aus dem Nenner 2x − 8 übernommen, ohne durch 2 zu teilen"),
     B("8 / 2", "die verbotene Zahl 4 als c genommen; x + 4 wird aber bei x = −4 null"),
     B("8", "die 8 ohne Vorzeichen und ohne Teilen übernommen")]),
    form="umkehren", lp=LP, idee="gleiche_D_rueckwaerts", schema=False)

# ───────── kuerzen ─────────
# Test (Stufe 3): rückwärts – Zähler so bauen, dass man kürzen kann; was ändert sich an den erlaubten Zahlen?
neu(T, "kuerzen", "test", "rueckwaerts", L(
    f"Im Term (3x + a)/(x² + 4x) steht {BZ} und a für eine feste Bruchzahl. Für genau eine Zahl a lässt sich der Term für alle x, für die er definiert ist, vollständig zu 3/x kürzen. "
    "Welche Zahl ist a? Und für welche Zahl x ist 3/x definiert, der Term (3x + a)/(x² + 4x) aber nicht?",
    "a = □; nur 3/x ist definiert für x = □", [12, -4], ["3 * 4", "-4"],
    [next(a for a in range(-40, 41) if _gleich(f"(3*x+{a})/(x*x+4*x)", "F(3)/x")),
     next(x for x in range(-20, 21) if _wert("F(3)/x", x) is not None and _wert("(3*x+12)/(x*x+4*x)", x) is None)],
    "Unten ausklammern: x² + 4x = x(x + 4). Damit nach dem Kürzen 3/x übrig bleibt, muss oben 3(x + 4) = 3x + 12 stehen, also a = 12. "
    "Dann steht oben 3(x + 4) und unten x(x + 4); der Faktor (x + 4) fällt weg, übrig bleibt 3/x. Der ursprüngliche Term ist für x = 0 und x = −4 nicht definiert, 3/x nur für x = 0 nicht. "
    "Bei x = −4 ist also nur 3/x definiert; das gekürzte Ergebnis gilt für alle x außer 0 und −4.",
    {0: [(4, "die 4 aus x(x + 4) übernommen, ohne mit 3 malzunehmen", "4"),
         (7, "3 und 4 addiert statt malgenommen", "3 + 4")],
     1: [(0, "die 0 genannt; für x = 0 sind aber beide Terme nicht definiert", "0"),
         (4, "das Vorzeichen vertauscht: x + 4 wird bei x = −4 null, nicht bei 4", "4")]}),
    lp=LP, idee="kuerzbar_bauen", schema=False)
# Korrektur 1 (Stufe 2): umkehren – ein Term, der überall denselben Wert hat
neu(T, "kuerzen", "korrektur", "umkehr", Z(
    "Im Term (kx + 20)/(x + 5) steht x für eine Bruchzahl (auch negativ, ganz oder 0) außer −5, und k für eine feste Bruchzahl. Für genau ein k hat der Term für alle diese x denselben Wert. Welche Zahl ist k?",
    4, "20 / 5", next(k for k in range(-40, 41) if len({_wert(f"({k}*x+20)/(x+5)", x) for x in _q(6, 3) if x != -5}) == 1),
    "Der Term hat überall denselben Wert, wenn er sich vollständig zu einer Zahl kürzen lässt. Dafür muss der Zähler ein Vielfaches von x + 5 sein: 4(x + 5) = 4x + 20. "
    "Also k = 4, und (4x + 20)/(x + 5) = 4(x + 5)/(x + 5) = 4 für alle x außer −5. Probe: x = 0 gibt 20/5 = 4, x = 5 gibt 40/10 = 4.",
    [B("20", "die 20 aus dem Zähler als k übernommen"),
     B("20 - 5", "20 und 5 voneinander abgezogen"),
     B("20 * 5", "20 und 5 malgenommen statt geteilt")]),
    form="umkehren", lp=LP, idee="konstanter_term", schema=False)
# Korrektur 2 (Stufe 2): Schema-Aufgabe des Lernziels – ausklammern und vergleichen
neu(T, "kuerzen", "korrektur", "darstellung", W(
    "Welcher der vier Bruchterme lässt sich für alle x, für die er definiert ist, vollständig zu 2/3 kürzen?",
    "(4x − 6)/(6x − 9)",
    [("(x + 2)/(x + 3)", "die x weggestrichen und 2/3 behalten; x ist hier kein Faktor, sondern ein Teil der Summe"),
     ("(2x + 6)/(3x + 6)", "nur 2 und 3 vor dem x verglichen; 2x + 6 = 2(x + 3) und 3x + 6 = 3(x + 2) haben keinen gemeinsamen Faktor mit x"),
     ("(2x + 4)/(3x + 4)", "nur die Zahlen vor dem x betrachtet; 3x + 4 hat keinen Faktor (x + 2), wie ihn 2x + 4 = 2(x + 2) hat")],
    "Ausklammern: 4x − 6 = 2(2x − 3) und 6x − 9 = 3(2x − 3). Der Faktor (2x − 3) steht oben und unten, übrig bleibt 2/3. "
    "Bei den anderen gibt es keinen gemeinsamen Faktor; z. B. ist für x = 0: 2/3, 6/6 = 1 und 4/4 = 1 – nicht immer 2/3.",
    lambda: _gleich("(4*x-6)/(6*x-9)", "F(2,3)") and not _gleich("(x+2)/(x+3)", "F(2,3)") and not _gleich("(2*x+6)/(3*x+6)", "F(2,3)") and not _gleich("(2*x+4)/(3*x+4)", "F(2,3)"), pos=3),
    lp=LP, idee="welcher_kuerzbar", schema=True)
# Sicherung 1 (Stufe 3): eine Kürzung beurteilen
neu(T, "kuerzen", "sicherung", "begruenden", W(
    "Ole kürzt (x² + 2x)/(x² + 5x) zu (x + 2)/(x + 5). Dabei steht x für eine Bruchzahl (auch negativ oder ganz) außer 0 und −5. Welche Aussage über Oles Rechnung stimmt?",
    "Sie ist richtig, denn oben und unten steht derselbe Faktor x: x(x + 2) und x(x + 5).",
    [("Sie ist falsch, denn man muss x² gegen x² kürzen; dann bleibt 2x/(5x) = 2/5.", "Teile einer Summe gekürzt; x² ist kein Faktor des ganzen Zählers"),
     ("Sie ist falsch, denn x darf man nur kürzen, wenn oben und unten nichts dazugezählt wird.", "geglaubt, aus einer Summe könne man nie kürzen; nach dem Ausklammern ist x ein Faktor von Zähler und Nenner"),
     ("Sie ist falsch, denn beim Kürzen muss man oben und unten dieselbe Zahl abziehen.", "Kürzen mit Abziehen verwechselt; kürzen heißt oben und unten durch denselben Faktor teilen")],
    "Ausklammern: x² + 2x = x(x + 2) und x² + 5x = x(x + 5). Der Faktor x steht oben und unten und fällt weg: (x + 2)/(x + 5), für alle x außer 0 und −5. "
    "Probe mit x = 1: 3/6 = 1/2 und 3/6 = 1/2. Mit 2/5 stimmt es nicht: Für x = 1 ist das Ergebnis 1/2, nicht 2/5.",
    lambda: _gleich("(x*x+2*x)/(x*x+5*x)", "(x+2)/(x+5)") and not _gleich("(x*x+2*x)/(x*x+5*x)", "F(2,5)"), pos=1),
    lp=LP, idee="kuerzung_beurteilen", schema=False)
# Sicherung 2 (Stufe 2): kürzen und die erlaubten Zahlen vergleichen
neu(T, "kuerzen", "sicherung", "mehrschritt", L(
    f"Im Term (2x² + 6x)/(4x + 12) steht {BZ}. Der Term wird für alle x, für die er definiert ist, vollständig gekürzt; das Ergebnis hat die Form x/□. "
    "Für wie viele Zahlen ist das gekürzte Ergebnis definiert, der Term (2x² + 6x)/(4x + 12) aber nicht?",
    "gekürzt: x/□; nur das Ergebnis ist definiert für □ Zahl(en)", [2, 1], ["4 / 2", "1"],
    [next(n for n in range(1, 20) if _gleich("(2*x*x+6*x)/(4*x+12)", f"x/F({n})")), len(_verboten("(2*x*x+6*x)/(4*x+12)") - _verboten("x/F(2)"))],
    "Oben ausklammern: 2x² + 6x = 2x(x + 3). Unten: 4x + 12 = 4(x + 3). Kürzen mit (x + 3) gibt 2x/4, kürzen mit 2 gibt x/2. "
    "Der ursprüngliche Term ist nur für x = −3 nicht definiert, denn 4 · (−3) + 12 = 0. Das Ergebnis x/2 ist für jede Zahl definiert, auch für −3. "
    "Also ist das Ergebnis für genau 1 Zahl definiert, der ursprüngliche Term aber nicht; die Kürzung gilt nur für x ≠ −3.",
    {0: [(4, "nur den Faktor (x + 3) gekürzt und die 2 im Zähler vergessen: aus 2x/4 wurde x/4", "4")],
     1: [(0, "geglaubt, beim Kürzen ändere sich nichts an den Zahlen, für die der Term definiert ist", "0"),
         (2, "auch die 0 gezählt; der ursprüngliche Nenner 4x + 12 ist für x = 0 aber 12", "2")]}),
    form="bruecke", lp=LP, idee="kuerzen_und_D", schema=False)

# ───────── addieren ─────────
# Test (Stufe 3): fehlenden Zähler aus einer Gleichheit von Termen bestimmen
neu(T, "addieren", "test", "parameter", Z(
    "Für welche Zahl a gilt a/(3x) + 2/x = 4/x für jede Bruchzahl x (auch negativ oder ganz) außer 0?",
    6, "4 * 3 - 2 * 3", next(a for a in range(-40, 41) if _gleich(f"F({a})/(3*x) + F(2)/x", "F(4)/x")),
    "Der Hauptnenner ist 3x. Erweitern: 2/x = 6/(3x) und 4/x = 12/(3x). Links steht (a + 6)/(3x), rechts 12/(3x). "
    "Bei gleichen Nennern müssen die Zähler gleich sein: a + 6 = 12, also a = 6. Probe mit x = 1: 6/3 + 2/1 = 2 + 2 = 4 = 4/1.",
    [B("4 - 2", "die Zähler addiert, ohne 2/x auf den Nenner 3x zu erweitern"),
     B("4 * 4 - 2", "die Nenner 3x und x zu 4x addiert: (a + 2)/(4x) = 4/x"),
     B("4 * 3 - 2", "bei 2/x nur den Nenner auf 3x geändert, den Zähler 2 aber nicht mit 3 malgenommen"),
     B("4 - 2 * 3", "links richtig auf 3x erweitert, rechts 4/x aber nicht: a + 6 = 4")]),
    lp=LP, idee="zaehler_aus_gleichheit", schema=False)
# Korrektur 1 (Stufe 2): umkehren – den fehlenden Bruch einer Summe finden
neu(T, "addieren", "korrektur", "umkehr", Z(
    "Ein Bruch mit dem Nenner 2x, dessen Zähler eine Zahl ist, und der Bruch 4/(5x) ergeben zusammen 13/(10x); x steht für eine Bruchzahl (auch negativ oder ganz) außer 0. Welchen Zähler hat der Bruch mit dem Nenner 2x?",
    1, "(13 - 2 * 4) / 5", next(z for z in range(-30, 31) if _gleich(f"F({z})/(2*x) + F(4)/(5*x)", "F(13)/(10*x)")),
    "Hauptnenner 10x. Der Bruch 4/(5x) ist mit 2 erweitert 8/(10x). Es fehlen 13/(10x) − 8/(10x) = 5/(10x). Auf den Nenner 2x gekürzt (durch 5): 5/(10x) = 1/(2x). Der Zähler ist 1. "
    "Probe: 1/(2x) + 4/(5x) = 5/(10x) + 8/(10x) = 13/(10x).",
    [B("13 - 4", "4 von 13 abgezogen, ohne 4/(5x) auf den Nenner 10x zu erweitern"),
     B("13 - 2 * 4", "richtig 13 − 8 = 5 gerechnet, aber 5/(10x) nicht auf den Nenner 2x umgerechnet")]),
    form="umkehren", lp=LP, idee="fehlender_summand", schema=False)
# Korrektur 2 (Stufe 2): Schema-Aufgabe des Lernziels – zusammenfassen und kürzen
neu(T, "addieren", "korrektur", "mehrschritt", L(
    "Fasse 3/(2x) + 5/(6x) zu einem Bruch zusammen und kürze vollständig; x steht für eine Bruchzahl (auch negativ oder ganz) außer 0.",
    "□/(□x)", [7, 3], ["(3 * 3 + 5) / 2", "6 / 2"], ["14 / 2", "3"],
    "Hauptnenner 6x. Den ersten Bruch mit 3 erweitern: 3/(2x) = 9/(6x). Zähler addieren: 9/(6x) + 5/(6x) = 14/(6x). Kürzen mit 2: 7/(3x).",
    {0: [(1, "Zähler und Nenner addiert: 8/(8x) = 1/x", "(3 + 5) / 8"),
         (14, "richtig 14/(6x) erhalten, aber nicht gekürzt", "9 + 5"),
         (4, "die Zähler ohne Erweitern addiert: 8/(6x) = 4/(3x)", "(3 + 5) / 2")],
     1: [(1, "die Nenner addiert: 8/(8x) = 1/x", "8 / 8"),
         (6, "nicht gekürzt: 14/(6x)", "6")]}),
    lp=LP, idee="zusammenfassen_kuerzen", schema=True)
# Sicherung 1 (Stufe 3): welcher gemeinsame Nenner geht?
neu(T, "addieren", "sicherung", "begruenden", W(
    "Lina will 1/(4x) + 1/(6x) zusammenfassen und nimmt den gemeinsamen Nenner 24x². Max nimmt den gemeinsamen Nenner 12x. Dabei steht x für eine Bruchzahl (auch negativ oder ganz) außer 0. Welche Aussage stimmt?",
    "Beide gehen, denn 24x² und 12x lassen sich durch 4x und durch 6x ohne Rest teilen.",
    [("Nur 24x² geht, denn der gemeinsame Nenner ist immer das Produkt der Nenner.", "geglaubt, man müsse die Nenner malnehmen; jeder Nenner, den man durch 4x und durch 6x teilen kann, geht"),
     ("Nur 12x geht, denn in einem gemeinsamen Nenner darf kein x² stehen.", "geglaubt, x² sei im Nenner verboten; auch mit 24x² kommt nach dem Kürzen 5/(12x) heraus"),
     ("Keiner geht, denn der gemeinsame Nenner muss 4x + 6x = 10x sein.", "die Nenner addiert; 10x : (4x) ergibt keinen Term ohne Bruch")],
    "Ein gemeinsamer Nenner muss sich durch beide Nenner teilen lassen: 24x² : (4x) = 6x, 24x² : (6x) = 4x; 12x : (4x) = 3, 12x : (6x) = 2. Beide gehen. "
    "Lina: 6x/(24x²) + 4x/(24x²) = 10x/(24x²) = 5/(12x). Max: 3/(12x) + 2/(12x) = 5/(12x). Mit 12x bleiben die Zahlen kleiner.",
    lambda: _gleich("(6*x)/(24*x*x) + (4*x)/(24*x*x)", "F(5)/(12*x)") and _gleich("F(3)/(12*x) + F(2)/(12*x)", "F(5)/(12*x)") and _gleich("F(1)/(4*x) + F(1)/(6*x)", "F(5)/(12*x)") and F(10, 4) != 2, pos=0),
    lp=LP, idee="gemeinsamer_nenner_waehlen", schema=False)
# Sicherung 2 (Stufe 2): Sachlage mit zwei Nennern
neu(T, "addieren", "sicherung", "einkleidung", Z(
    "Ein Radweg zwischen zwei Orten ist 16 km lang. Lia fährt hin mit gleichbleibender Geschwindigkeit x km/h und zurück mit Rückenwind doppelt so schnell, also mit 2x km/h. "
    "Für Hin- und Rückweg zusammen braucht sie 16/x + 16/(2x) Stunden. Mit welcher Geschwindigkeit x muss sie hinfahren, damit sie für beide Wege zusammen genau 2 Stunden braucht?",
    12, "(32 + 16) / 2 / 2", next(x for x in range(1, 100) if F(16, x) + F(16, 2 * x) == 2),
    "Hauptnenner 2x: 16/x = 32/(2x). Zusammen 32/(2x) + 16/(2x) = 48/(2x) = 24/x Stunden. 24/x = 2 gilt für x = 12, denn 24 : 12 = 2. "
    "Probe: hin 16 : 12 = 4/3 h, zurück 16 : 24 = 2/3 h, zusammen 2 h.",
    [B("32 / 2 / 2", "die Zähler addiert und den Nenner 2x behalten: 32/(2x) = 2"),
     B("(16 + 32) / 2", "„doppelt so schnell“ als doppelt so lange Zeit gelesen: 16/x + 32/x = 2")], einheit="km/h"),
    form="bruecke", lp=LP, idee="sachlage_zwei_nenner", schema=False)

# ───────── fehler_finden ─────────
# Test (Stufe 3): für welche Zahl stimmt eine falsche Kürzung zufällig?
neu(T, "fehler_finden", "test", "rueckwaerts", Z(
    "Jana kürzt (x² + 6)/(x + 6) zu x, indem sie x² gegen x und 6 gegen 6 kürzt. Dabei steht x für eine Bruchzahl (auch negativ, ganz oder 0) außer −6. "
    "Für genau eine Zahl x stimmt ihr Ergebnis trotzdem. Welche Zahl ist das?",
    1, "6 / 6", next(x for x in _q(20, 6) if x != -6 and _wert("(x*x+6)/(x+6)", x) == x),
    "Janas Kürzen ist falsch: x² + 6 und x + 6 sind Summen, x ist kein Faktor. Gleich sind beide Seiten nur, wenn (x² + 6)/(x + 6) = x ist, also x² + 6 = x · (x + 6) = x² + 6x. "
    "Das gibt 6 = 6x, also x = 1. Probe: 7/7 = 1. Für jede andere Zahl ist es ein Gegenbeispiel, z. B. x = 0: 6/6 = 1, aber Jana erhält 0; x = 6: 42/12 = 3,5, aber Jana erhält 6. "
    "Ein passendes Beispiel beweist also nichts.",
    [B("0", "x = 0 geraten; dort ist links aber 1 und rechts 0"),
     B("6", "die 6 aus Janas Kürzen genommen; für x = 6 ist die linke Seite aber nicht 6"),
     B("-6", "die verbotene Zahl −6 genommen")]),
    lp=LP, idee="zufaellig_richtig", schema=False)
# Korrektur 1 (Stufe 2): Fehler-Detektiv – ein passendes Beispiel beweist nichts
neu(T, "fehler_finden", "korrektur", "mehrschritt", L(
    "Lisa prüft die Behauptung (x + 9)/3 = x + 3. Zeile 1: Ich setze x = 0 ein. Zeile 2: Links (0 + 9)/3 = 3, rechts 0 + 3 = 3. "
    "Zeile 3: Beide Seiten sind gleich, also stimmt die Behauptung für jede Zahl x. In welcher Zeile steckt der Fehler, und welchen Wert hat die linke Seite für x = 3?",
    "Fehler in Zeile □; linke Seite für x = 3: □", [3, 4], ["3", "(3 + 9) / 3"], ["3", _wert("(x+9)/F(3)", 3)],
    "Zeile 1 und 2 sind richtig: Einsetzen ist erlaubt, und für x = 0 sind beide Seiten 3. Falsch ist der Schluss in Zeile 3: Ein passendes Beispiel beweist nichts. "
    "Für x = 3 ist links (3 + 9)/3 = 4, rechts 3 + 3 = 6. Das ist ein Gegenbeispiel; die Behauptung ist falsch. Richtig wäre (x + 9)/3 = x/3 + 3.",
    {0: [(1, "geglaubt, x = 0 dürfe man nicht einsetzen; die 0 ist erlaubt, beweist aber nichts", "1"),
         (2, "einen Rechenfehler in Zeile 2 vermutet; dort ist richtig gerechnet", "2")],
     1: [(6, "die rechte Seite 3 + 3 berechnet", "3 + 3"),
         (12, "das Teilen durch 3 vergessen", "3 + 9")]}),
    form="fehler_detektiv", lp=LP, idee="beispiel_beweist_nichts", schema=False)
# Korrektur 2 (Stufe 2): Sachrechnung mit falsch gekürztem Term berichtigen
neu(T, "fehler_finden", "korrektur", "einkleidung", Z(
    "Eine Klasse mit x Kindern macht einen Ausflug. Der Bus kostet 240 €; diese Kosten werden gleichmäßig auf alle Kinder verteilt. Dazu zahlt jedes Kind 6 € Eintritt. "
    "Jedes Kind zahlt also (240 + 6x)/x Euro. Tom kürzt den Term zu 240 + 6. Wie viel Euro zahlt jedes Kind bei 24 Kindern wirklich?",
    16, "240 / 24 + 6", _wert("(240+6*x)/x", 24),
    "Tom hat x gegen das x in 6x gekürzt. x ist aber kein Faktor des ganzen Zählers, denn 240 ist nur dazugezählt. Richtig: (240 + 6x)/x = 240/x + 6. "
    "Für x = 24: 240 : 24 + 6 = 10 + 6 = 16 €. Probe: 24 Kinder zahlen zusammen 384 €, das sind 240 € Bus und 24 · 6 = 144 € Eintritt.",
    [B("240 + 6", "wie Tom gekürzt; x ist nur ein Faktor von 6x, nicht vom ganzen Zähler"),
     B("240 / 24", "den Eintritt vergessen"),
     B("(240 + 6) / 24", "(240 + 6) : 24 gerechnet, also den Eintritt mit auf alle verteilt")], einheit="€"),
    form="bruecke", lp=LP, idee="sachrechnung_falsch_gekuerzt", schema=False)
# Sicherung 1 (Stufe 3): Beispiel gegen Gegenbeispiel
neu(T, "fehler_finden", "sicherung", "begruenden", W(
    "Mira prüft die Behauptung (x + 6)/(x + 3) = 2. Sie setzt x = 0 ein und erhält 6/3 = 2. Dabei steht x für eine Bruchzahl (auch negativ, ganz oder 0) außer −3. Welche Aussage stimmt?",
    "Die Behauptung ist falsch, denn für x = 3 ergibt die linke Seite 9/6 = 1,5.",
    [("Die Behauptung ist richtig, denn Miras Beispiel zeigt, dass beide Seiten gleich sind.", "geglaubt, ein passendes Beispiel beweise die Behauptung; ein Gegenbeispiel wie x = 3 widerlegt sie"),
     ("Die Behauptung ist richtig, denn man darf x gegen x und 6 gegen 3 kürzen.", "Teile einer Summe gekürzt; x ist hier kein Faktor"),
     ("Ob sie stimmt, kann man nicht entscheiden, denn dazu müsste man alle Zahlen einsetzen.", "übersehen, dass ein einziges Gegenbeispiel genügt, um eine Behauptung zu widerlegen")],
    "Für x = 0 passt die Behauptung zufällig: 6/3 = 2. Das beweist nichts. Für x = 3 ist links 9/6 = 1,5, rechts 2: ein Gegenbeispiel. "
    "Ein einziges Gegenbeispiel genügt, die Behauptung ist falsch. Kürzen darf man hier nicht, denn x + 6 und x + 3 sind Summen.",
    lambda: _wert("(x+6)/(x+3)", 0) == 2 and _wert("(x+6)/(x+3)", 3) == F(3, 2) and not _gleich("(x+6)/(x+3)", "F(2)"), pos=2),
    lp=LP, idee="gegenbeispiel_genuegt", schema=False)
# Sicherung 2 (Stufe 2): Schema-Aufgabe des Lernziels – für welche Zahl gilt eine richtige Umformung nicht?
neu(T, "fehler_finden", "sicherung", "umkehr", Z(
    "Die Umformung (x² − 9x)/(3x − 27) = x/3 ist richtig, aber nicht für jede Bruchzahl x (auch negativ, ganz oder 0). Für welche Zahl x ist die rechte Seite definiert, die linke aber nicht?",
    9, "27 / 3", next(x for x in range(-30, 31) if _wert("(x*x-9*x)/(3*x-27)", x) is None),
    "Ausklammern: x² − 9x = x(x − 9) und 3x − 27 = 3(x − 9). Kürzen mit (x − 9) gibt x/3. Das gilt aber nur, wenn x − 9 nicht 0 ist. "
    "Für x = 9 ist links der Nenner 3 · 9 − 27 = 0, der Term ist nicht definiert; rechts steht 9/3 = 3. Darum gilt die Umformung für alle x außer 9.",
    [B("-27 / 3", "das Vorzeichen vertauscht; 3x − 27 wird bei x = 9 null"),
     B("0", "an das x im Zähler gedacht; für x = 0 ist der Nenner 3x − 27 aber −27"),
     B("27", "die 27 aus dem Nenner genommen, ohne durch 3 zu teilen")]),
    lp=LP, idee="umformung_ausnahme", schema=True)
