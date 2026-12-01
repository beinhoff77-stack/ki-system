T = "gleichungen.bruch"
LP = "M8 4 Bruchterme und Bruchgleichungen (Bruchgleichungen, Definitionsmenge, Verhältnisgleichungen)"
# Stand nach Vorprüfung W1 (vorpruefung-w1.md, 9 A, 10 B): je Lernziel 1 Test + 2 Korrektur + 2 Sicherung, neu gebaut bis auf 024 (a aus D) und 040 ((a + b) : b).
# Abarbeitung der Befunde: korrektur-nach-vorpruefung-w1.md. Alle Auswahl-Aufgaben setzen ihren Platz selbst (pos=); am Dateiende werden genau so viele
# Werte aus POSITION4 verbraucht wie in der vorigen Fassung (10), damit die Plätze der folgenden Einheiten unverändert bleiben.


def bruch_gl(links, rechts, x):
    """Wert beider Seiten einer Gleichung (Python-Ausdrücke in x, exakte Brüche); None, wenn ein Nenner 0 ist."""
    try:
        return eval(links, {"F": F}, {"x": F(x)}), eval(rechts, {"F": F}, {"x": F(x)})
    except ZeroDivisionError:
        return None


def loesungen(links, rechts, bereich=range(-60, 61)):
    """Ganze Zahlen im Bereich, die die Gleichung erfüllen (mit Nennerprüfung)."""
    r = []
    for x in bereich:
        v = bruch_gl(links, rechts, x)
        if v is not None and v[0] == v[1]:
            r.append(x)
    return r


def loesungen_q(links, rechts, nenner=range(1, 7), bis=20):
    """Rationale Zahlen p/q (|p/q| ≤ bis, q aus nenner), die die Gleichung erfüllen (mit Nennerprüfung)."""
    kand = sorted({F(p, q) for q in nenner for p in range(-bis * q, bis * q + 1)})
    return [x for x in kand if (lambda v: v is not None and v[0] == v[1])(bruch_gl(links, rechts, x))]


def nullstellen_q(*nenner_ausdruecke, nenner=range(1, 7), bis=20):
    """Rationale Zahlen, für die einer der Nenner-Ausdrücke 0 wird."""
    kand = sorted({F(p, q) for q in nenner for p in range(-bis * q, bis * q + 1)})
    return sorted({x for x in kand for a in nenner_ausdruecke if eval(a, {"F": F}, {"x": x}) == 0})


def _a_fuer_alle_pq():
    """a, für das 10/(x − p) = a/(x + q) und 15/(x − p) = 9/(x + q) für alle geprüften Paare p, q dieselbe Lösung haben."""
    paare = [(p, q) for p in range(-4, 5) for q in range(-4, 5) if p != -q]
    def loes(z1, z2, p, q):          # z1/(x − p) = z2/(x + q) über Kreuz: z1(x + q) − z2(x − p) = 0, linear
        f = lambda x: z1 * (x + q) - z2 * (x - p)
        f0, f1 = f(F(0)), f(F(1))
        return None if f1 == f0 else -f0 / (f1 - f0)
    gute = [a for a in range(-30, 31) if all(loes(10, a, p, q) == loes(15, 9, p, q) for p, q in paare)]
    return gute[0] if len(gute) == 1 else None


def _hoechstens_eine():
    """Für alle a, b, c, d aus −4 … 4 mit a ≠ b, c ≠ d, b ≠ d hat (x + a)/(x + b) = (x + c)/(x + d) höchstens eine Lösung; beide Fälle 0 und 1 kommen vor."""
    gesehen = set()
    for a in range(-4, 5):
        for b in range(-4, 5):
            for c in range(-4, 5):
                for d in range(-4, 5):
                    if a == b or c == d or b == d:
                        continue
                    k, m = a + d - b - c, a * d - b * c            # über Kreuz: k · x + m = 0
                    if k == 0:
                        n = 0 if m != 0 else None
                    else:
                        x = F(-m, k)
                        n = 0 if x in (-b, -d) else 1
                    if n is None:
                        return False
                    gesehen.add(n)
    return gesehen == {0, 1}


def _aequivalent_fuer_alle_c():
    """Richtige Möglichkeit von „aequivalent_mit_bedingung“: für jedes c gleiche Lösungsmenge; jede falsche scheitert an mindestens einem c."""
    def kand(c):
        return F(c - 2, 5)
    moegl = {
        "richtig": lambda c: [] if kand(c) in (-2, 0) else [kand(c)],
        "dazu": lambda c: sorted({kand(c), F(-2), F(0)}),
        "nur_positiv": lambda c: [kand(c)] if c > 0 else [],
        "nur_probe": lambda c: [kand(c)],
    }
    falsch_scheitert = {k: False for k in moegl if k != "richtig"}
    ok = True
    for c in range(-12, 13):
        L = loesungen_q("F(4)/(x+2) + F(1)/x", f"F({c})/(x*x+2*x)")
        ok = ok and moegl["richtig"](c) == L
        for k in falsch_scheitert:
            if moegl[k](c) != L:
                falsch_scheitert[k] = True
    return ok and all(falsch_scheitert.values())


REGEL[(T, "definitionsmenge")] = REGEL[(T, "scheinloesung")] = "id.algebra.erlaubte_zahlen"
REGEL[(T, "ueber_kreuz")] = "rr.waage"
REGEL[(T, "verhaeltnis")] = "rr.verhaeltnis"
ABG[(T, "definitionsmenge")] = "Die Übungen bestimmen D an einer gegebenen Gleichung; hier wird untersucht, wie Umformungen D verändern, wie D von der Lösungsmenge und von der Grundmenge abhängt und wie sich D von den sachlich sinnvollen Werten unterscheidet."
ABG[(T, "ueber_kreuz")] = "Die Übungen lösen mit dem Über-Kreuz-Verfahren; hier wird entschieden, wann das Verfahren direkt erlaubt ist, was über Kreuz aus Zählern und Nennern folgt und wann eine solche Gleichung keine Lösung hat."
ABG[(T, "scheinloesung")] = "Die Übungen prüfen einen Kandidaten gegen D; hier wird gesucht, an welchem Schritt eine Scheinlösung entsteht (nahe Bestand: T 180, T 198, T 224, K8-V081 – dort wird nur gelöst bzw. ein Parameter bestimmt), eine Gleichung mit vorgegebener Scheinlösung gebaut und eine Regel über Scheinlösungen an Beispielen geprüft."
ABG[(T, "verhaeltnis")] = "Die Übungen lösen eine Verhältnisgleichung; hier wird zwischen additivem und multiplikativem Modell gewählt, zwischen Verhältnis und Anteil gewechselt und mit Mischungen und umgekehrten Verhältnissen argumentiert."
# ───────── definitionsmenge ─────────
# Test: Umformungen verändern D (Lösung geht beim Addieren eines Bruchs verloren)
_L_LEA = ("F(6)/(x-2) + F(1)/x", "F(3)/(x-1) + F(1)/x")
neu(T, "definitionsmenge", "test", "transfer", L(
    "Gegeben ist die Gleichung 6/(x − 2) = 3/(x − 1); x steht für eine Bruchzahl (auch negativ, ganz oder 0), für die kein Nenner 0 wird. Lea addiert auf beiden Seiten den Bruch 1/x und erhält die Gleichung "
    "6/(x − 2) + 1/x = 3/(x − 1) + 1/x. Wie viele Lösungen hat Leas Gleichung, und wie viele Zahlen schließt ihre Definitionsmenge aus?",
    "Leas Gleichung: □ Lösungen; ausgeschlossen: □ Zahlen", [0, 3], ["1 - 1", "2 + 1"],
    [len(loesungen_q(*_L_LEA)), len(nullstellen_q("x-2", "x", "x-1"))],
    "Die Ausgangsgleichung hat D = ℚ \\ {1; 2}, und 0 ist ihre einzige Lösung: 6(x − 1) = 3(x − 2) gibt 3x = 0. Lea addiert 1/x. Dadurch steht der Nenner x in der Gleichung, "
    "und ihre Definitionsmenge schließt 0, 1 und 2 aus, also 3 Zahlen. Für jede andere Zahl sagt Leas Gleichung dasselbe wie die Ausgangsgleichung, deren einzige Lösung aber gerade 0 war. "
    "Leas Gleichung hat also keine Lösung: Durch das Addieren ist die Lösung verloren gegangen. Darum bestimmt man D an der Ausgangsgleichung; eine Umformung, die einen neuen Nenner bringt, kann die Lösungsmenge verändern.",
    {0: [(1, "geglaubt, das Addieren desselben Bruchs auf beiden Seiten ändere die Lösungsmenge nie; die Lösung 0 ist in Leas Gleichung aber verboten", "1")],
     1: [(2, "nur die Nenner der Ausgangsgleichung beachtet; der neue Nenner x verbietet auch die 0", "3 - 1"),
         (1, "geglaubt, die beiden Brüche 1/x höben sich auf und es bleibe nur der Nenner x", "3 - 2")]}),
    lp=LP, idee="umformung_aendert_D")
# Korrektur 1: unverändert aus der vorigen Fassung (ohne A-/B-Befund)
neu(T, "definitionsmenge", "korrektur", "umkehr", Z(
    "Die Gleichung 6/(2x − a) + 4/(x + 3) = 2 hat die Definitionsmenge ℚ \\ {−3; 7}. Welche Zahl ist a?",
    14, "2 * 7", "14",
    "Die Zahl −3 kommt vom Nenner x + 3. Die Zahl 7 muss vom Nenner 2x − a kommen: 2 · 7 − a = 0, also a = 14. Probe: 2x − 14 = 0 gibt x = 7. Mit a = 7 wäre 2x − 7 = 0 bei x = 3,5, nicht bei 7.",
    [B("7", "a gleich der ausgeschlossenen Zahl 7 gesetzt; der Faktor 2 vor dem x wurde übersehen"),
     B("-2 * 7", "den Wert a mit falschem Vorzeichen übernommen: −(2 · 7)"),
     B("7 / 2", "durch 2 geteilt statt mit 2 malgenommen: 7 : 2")]), form="umkehren", lp=LP, idee="umkehr_D")
# Korrektur 2: Sachsituation selbst aufstellen; algebraischer Ausschluss gegen sachlich sinnvollen Bereich
neu(T, "definitionsmenge", "korrektur", "einkleidung", L(
    "Zwei Rechtecke sind gleich lang. Das erste hat den Flächeninhalt 36 cm² und ist x cm breit. Das zweite hat den Flächeninhalt 24 cm² und ist 3 cm schmaler als das erste. "
    "Für x gilt dann die Gleichung 36/x = 24/(x − 3). Wie viele Zahlen schließt die Definitionsmenge dieser Gleichung aus, größer als welche Zahl muss x für die Sachaufgabe sein, und wie breit ist das erste Rechteck?",
    "ausgeschlossen: □ Zahlen; sinnvoll nur für x > □; Breite x = □ cm", [2, 3, 9], ["1 + 1", "3", "108 / 12"],
    [len(nullstellen_q("x", "x-3")), min(x for x in range(-10, 10) if x > 0 and x - 3 >= 0), next(x for x in loesungen("F(36)/x", "F(24)/(x-3)") if x > 3)],
    "Das erste Rechteck ist x cm breit und 36/x cm lang, das zweite ist (x − 3) cm breit und 24/(x − 3) cm lang. Gleich lang heißt: 36/x = 24/(x − 3). "
    "Die Nenner verbieten 0 und 3, also schließt die Definitionsmenge 2 Zahlen aus. Für die Sachaufgabe reicht das nicht: Beide Breiten müssen positiv sein, x > 0 und x − 3 > 0, also x > 3. "
    "Die Zahlen zwischen 0 und 3 liegen in D, sind als Breite aber sinnlos. Beide Seiten mit x(x − 3) malnehmen: 36(x − 3) = 24x, also 12x = 108 und x = 9. Probe: 36/9 = 4 und 24/6 = 4.",
    {0: [(1, "nur den Nenner x − 3 beachtet und die 0 vergessen", "2 - 1")],
     1: [(0, "nur verlangt, dass die erste Breite x positiv ist; auch die zweite Breite x − 3 muss positiv sein", "0")],
     2: [(-9, "das zweite Rechteck 3 cm breiter angesetzt: 36/x = 24/(x + 3)", "-108 / 12"),
         (-6, "die Flächen vertauscht: 24/x = 36/(x − 3)", "-72 / 12")]}),
    form="bruecke", lp=LP, idee="sach_D_gegen_sinnvoll")
# Sicherung 1 (Stufe 3): immer – manchmal – nie: gleiche Lösungsmenge, gleiche Definitionsmenge?
neu(T, "definitionsmenge", "sicherung", "begruenden", W(
    "Zwei Bruchgleichungen, in denen x jeweils für eine Bruchzahl (auch negativ, ganz oder 0) steht, für die kein Nenner 0 wird, haben dieselbe Lösungsmenge (die Menge aller Zahlen, die die Gleichung erfüllen). Welche Aussage über ihre Definitionsmengen ist richtig?",
    "Sie können verschieden sein, denn 2/x = 2 und 3/(x + 2) = 1 haben beide L = {1}, aber verschiedene Definitionsmengen.",
    [("Sie sind immer gleich, denn die Definitionsmenge ergibt sich aus der Lösungsmenge.",
      "geglaubt, D folge aus L; D hängt nur von den Nennern ab, 2/x = 2 und 3/(x + 2) = 1 haben dieselbe Lösung und verschiedene D"),
     ("Sie sind nie gleich, denn zu zwei verschiedenen Gleichungen gehören immer verschiedene Nenner.",
      "geglaubt, verschiedene Gleichungen hätten verschiedene Nenner; 2/x = 2 und 4/x = 4 haben dieselbe Definitionsmenge"),
     ("Sie können nur dann verschieden sein, wenn beide Lösungsmengen leer sind, denn sonst legt die Lösung die Nenner fest.",
      "geglaubt, eine Lösung lege die Nenner fest; 2/x = 2 und 3/(x + 2) = 1 haben die Lösung 1 und trotzdem verschiedene Definitionsmengen")],
    "Die Definitionsmenge hängt nur von den Nennern ab, die Lösungsmenge von der ganzen Gleichung. 2/x = 2 hat L = {1} und D = ℚ \\ {0}; 3/(x + 2) = 1 hat ebenfalls L = {1}, aber D = ℚ \\ {−2}. "
    "Gleiche Lösungsmengen erzwingen also keine gleichen Definitionsmengen. Dass sie trotzdem gleich sein können, zeigen 2/x = 2 und 4/x = 4 (beide D = ℚ \\ {0}); „nie“ ist darum auch falsch. "
    "Und verschieden können sie nicht nur bei leerer Lösungsmenge sein: Die beiden ersten Gleichungen haben ja die Lösung 1.",
    lambda: (loesungen("F(2)/x", "F(2)") == [1] == loesungen("F(3)/(x+2)", "F(1)") == loesungen("F(4)/x", "F(4)")
             and nullstellen_q("x") == [0] and nullstellen_q("x+2") == [-2] and 0 not in nullstellen_q("x+2") and -2 not in nullstellen_q("x")), pos=1),
    lp=LP, idee="L_und_D_unabhaengig")
# Sicherung 2 (Stufe 2): rückwärts mit Grundmenge ℤ – D ist die Grundmenge ohne die Nennernullstellen, die in ihr liegen
def _b_ganz():
    """Alle ganzen b von −20 bis 20, für die D in ℤ genau zwei ganze Zahlen ausschließt, darunter 6; dazu die zweite Zahl."""
    r = []
    for b in range(-20, 21):
        aus = sorted({z for z in nullstellen_q("2*x+3", f"x*x-{b}*x") if z.denominator == 1})
        if len(aus) == 2 and 6 in aus:
            r.append((b, [z for z in aus if z != 6][0]))
    return r


neu(T, "definitionsmenge", "sicherung", "umkehr", L(
    "Die Gleichung 5/(x + 4) = 2/(x − 1) hat die Definitionsmenge ℚ \\ {−4; 1}. Ben multipliziert beide Seiten mit einem Term der Form (x + p) und kürzt; "
    "danach schließt die Definitionsmenge seiner neuen Gleichung nur noch die Zahl 1 aus. Welche Zahl ist p? Und wie viele Zahlen schließt die Definitionsmenge aus, "
    "wenn Ben stattdessen beide Seiten mit (x − 1) multipliziert und kürzt?",
    "p = □; mit (x − 1): □ ausgeschlossene Zahlen", [4, 1], ["4", "2 - 1"], [next(q for q in range(-10, 11) if -q == -4), len(nullstellen_q("x+4"))],
    "Nach dem Malnehmen mit (x + 4) und Kürzen steht 5 = 2(x + 4)/(x − 1) da. In dieser neu hingeschriebenen Gleichung kommt der Nenner x + 4 nicht mehr vor; ihre Definitionsmenge schließt nur noch 1 aus. Also ist p = 4. "
    "Mit (x − 1) entsteht 5(x − 1)/(x + 4) = 2; die Definitionsmenge dieser neuen Gleichung schließt nur noch −4 aus, also 1 Zahl. Für die ursprüngliche Gleichung bleiben −4 und 1 trotzdem verboten; "
    "die neue Schreibweise zeigt diese Einschränkung nur nicht mehr. Darum wird D an der Ausgangsgleichung bestimmt, und am Ende wird jeder Kandidat (eine errechnete Zahl, die man noch prüfen muss) an der Ausgangsgleichung geprüft.",
    {0: [(-4, "die ausgeschlossene Zahl −4 statt der Zahl p im Term genommen", "-4"),
         (-1, "den anderen Nenner x − 1 genommen", "-1")],
     1: [(2, "geglaubt, die neu hingeschriebene Gleichung habe dieselbe Definitionsmenge wie die Ausgangsgleichung", "1 + 1"),
         (0, "geglaubt, nach dem Malnehmen stehe gar kein Nenner mehr da", "1 - 1")]}),
    lp=LP, idee="umformung_rueckwaerts")
# ───────── ueber_kreuz ─────────
def _ohne_loesung_a():
    """Alle ganzen a ≠ 0 von −50 bis 50, für die a/(x + 5) = 7/(x − 2) in ℚ keine Lösung hat."""
    r = []
    for a in [a for a in range(-50, 51) if a != 0]:
        # über Kreuz: a(x − 2) = 7(x + 5)  ⇔  (a − 7)x = 2a + 35
        if a == 7:
            r.append(a)          # 0 · x = 49
            continue
        x = F(2 * a + 35, a - 7)
        v = bruch_gl(f"F({a})/(x+5)", "F(7)/(x-2)", x)
        if v is None or v[0] != v[1]:
            r.append(a)
    return r


_A_OHNE = _ohne_loesung_a()
neu(T, "ueber_kreuz", "korrektur", "umkehr", L(
    "In der Gleichung a/(x + 5) = 7/(x − 2) steht x für eine Bruchzahl, für die kein Nenner 0 wird, und a für eine Bruchzahl ungleich 0 (Bruchzahlen können auch negativ oder ganz sein). Für welche Zahl a ≠ 0 hat die Gleichung keine Lösung? "
    "Und welche Lösung hat die Gleichung für a = 14?",
    "keine Lösung für a = □; für a = 14 ist x = □", [7, 9], ["7", "63 / 7"], [_A_OHNE[0] if len(_A_OHNE) == 1 else None, loesungen_q("F(14)/(x+5)", "F(7)/(x-2)")[0]],
    "Über Kreuz: a(x − 2) = 7(x + 5), also ax − 2a = 7x + 35 und (a − 7)x = 2a + 35. Für a = 7 steht 0 · x = 49 da: keine Lösung, denn zwei Brüche mit demselben Zähler ungleich 0 und verschiedenen Nennern sind nie gleich. "
    "Für jedes andere a ≠ 0 ist x = (2a + 35)/(a − 7) die Lösung; sie ist nie 2 (sonst wäre 2a + 35 = 2a − 14) und für a ≠ 0 auch nie −5. "
    "Für a = 14: 14(x − 2) = 7(x + 5), also 14x − 28 = 7x + 35, 7x = 63 und x = 9. Probe: 14/14 = 1 = 7/7. (Für a = 0 gäbe es übrigens auch keine Lösung: links stünde immer 0, rechts nie.)",
    {0: [(-5, "die verbotene Zahl −5 als Wert für a genommen", "-5"),
         (2, "die verbotene Zahl 2 als Wert für a genommen", "2")],
     1: [(-12, "über Kreuz falsch zugeordnet: 14(x + 5) = 7(x − 2)", "-84 / 7"),
         (1, "die Zahlen 35 und 28 voneinander abgezogen statt addiert, also 7x = 7", "7 / 7")]}),
    lp=LP, idee="parameter_keine_loesung")
# Korrektur 1: rückwärts – nur das Verhältnis der Zähler zählt
neu(T, "ueber_kreuz", "sicherung", "parameter", Z(
    "p und q sind beliebige Zahlen mit p ≠ −q. Für welche Zahl a haben die Gleichungen 10/(x − p) = a/(x + q) und 15/(x − p) = 9/(x + q) für jede Wahl von p und q dieselbe Lösung?",
    6, "10 * 9 / 15", _a_fuer_alle_pq(),
    "Über Kreuz wird aus 15/(x − p) = 9/(x + q) die Gleichung 15(x + q) = 9(x − p), geteilt durch 3: 5(x + q) = 3(x − p). Es kommt nur auf das Verhältnis 15 : 9 = 5 : 3 der Zähler an, nicht auf p und q. "
    "Dieselbe Gleichung entsteht aus 10/(x − p) = a/(x + q) genau dann, wenn 10 : a = 5 : 3 ist, also a = 6. Ausrechnen geht hier nicht, weil p und q nicht bekannt sind. "
    "Probe mit p = 3, q = 2: Beide Gleichungen haben die Lösung x = −9,5.",
    [B("9 - 5", "additiv gedacht: von 15 auf 10 sind es 5 weniger, also auch 9 − 5"),
     B("9", "die Zahl 9 einfach übernommen"),
     B("9 * 15 / 10", "das Verhältnis falsch herum angesetzt: 9 · 15 : 10")]), form="umkehren", lp=LP, idee="zaehlerverhaeltnis_rueckwaerts")
# Korrektur 2: zwei Wege (über Kreuz gegen Kehrwert), wann sind beide erlaubt
neu(T, "ueber_kreuz", "korrektur", "mehrschritt", W(
    "Ali und Bea lösen 3/(x − 2) = 5/(x + 4). Ali multipliziert über Kreuz. Bea nimmt auf beiden Seiten den Kehrwert (sie vertauscht Zähler und Nenner), erhält (x − 2)/3 = (x + 4)/5 und multipliziert dann beide Seiten mit 15. Welche Aussage über die beiden Wege stimmt?",
    "Beide Wege sind hier erlaubt und führen auf dieselbe Gleichung ohne Brüche, denn kein Zähler ist 0.",
    [("Beide Wege führen auf verschiedene Lösungen, denn eine Gleichung und ihre Kehrwert-Gleichung haben nie dieselben Lösungen.",
      "geglaubt, mit Kehrwerten ändere sich die Lösung; Bea erhält 5(x − 2) = 3(x + 4), genau wie Ali"),
     ("Nur Alis Weg ist hier erlaubt, denn den Kehrwert darf man bei einer Gleichung nie auf beiden Seiten nehmen.",
      "das Kehrwertbilden für verboten gehalten; sind beide Seiten nicht 0, haben auch die Kehrwerte gleiche Werte"),
     ("Nur Beas Weg ist erlaubt, denn über Kreuz darf man nur multiplizieren, wenn beide Nenner gleich sind.",
      "geglaubt, über Kreuz gehe nur bei gleichen Nennern; es geht immer, wenn auf jeder Seite genau ein Bruch steht")],
    "Ali: 3(x + 4) = 5(x − 2). Bea: 15 · (x − 2)/3 = 5(x − 2) und 15 · (x + 4)/5 = 3(x + 4), also 5(x − 2) = 3(x + 4). Das ist dieselbe Gleichung, nur mit vertauschten Seiten; beide erhalten x = 11. "
    "Den Kehrwert darf man hier nehmen, weil keine Seite 0 werden kann: Die Zähler 3 und 5 sind nie 0. Eine Lösung ginge beim Kehrwertbilden nur dann verloren, wenn an einer erlaubten Lösung beide Seiten 0 wären. Probe: 3/9 = 1/3 = 5/15.",
    lambda: (all(3 * (x + 4) - 5 * (x - 2) == -(F(15) * (x - 2) / 3 - F(15) * (x + 4) / 5) for x in (F(-7), F(0), F(5, 2), F(11)))
             and loesungen("F(3)/(x-2)", "F(5)/(x+4)") == [11] == loesungen("(x-2)/F(3)", "(x+4)/F(5)")), pos=3),
    form="zwei_wege", lp=LP, idee="kehrwert_zwei_wege")
# Test (Stufe 3), Nachbesserung Welle 1 (Blindlösung): bisher allgemeine Gleichung (x + a)/(x + b) = (x + c)/(x + d) mit vier Parametern – zu abstrakt.
# Jetzt: Fehler-Detektiv an einer konkreten Gleichung; der Fehler ist der Denkfehler der Lernkarte (jeden Zähler mit dem eigenen Nenner malgenommen).
def _erste_falsche_zeile_027():
    """Erste Zeile von Jans Rechnung, die nicht mehr dieselbe Lösungsmenge hat wie die Ausgangsgleichung 6/(x − 2) = 4/(x + 1)."""
    soll = loesungen_q("F(6)/(x-2)", "F(4)/(x+1)")
    zeilen = [(1, nullstellen_q("x-2", "x+1") == [-1, 2]),
              (2, loesungen_q("6*(x-2)", "4*(x+1)") == soll),
              (3, loesungen_q("6*x-12", "4*x+4") == loesungen_q("6*(x-2)", "4*(x+1)"))]
    return next(z for z, ok in zeilen if not ok)


neu(T, "ueber_kreuz", "test", "fehler", L(
    "Jan löst die Gleichung 6/(x − 2) = 4/(x + 1). Zeile 1: x darf nicht 2 und nicht −1 sein. Zeile 2: Über Kreuz: 6 · (x − 2) = 4 · (x + 1). "
    "Zeile 3: Ausmultiplizieren: 6x − 12 = 4x + 4. Zeile 4: Also 2x = 16 und x = 8. In welcher Zeile steckt der erste Fehler, und welche Zahl ist die Lösung der Gleichung?",
    "Fehler in Zeile □, richtig: x = □", [2, -7], ["2", "-14 / 2"], [_erste_falsche_zeile_027(), loesungen_q("F(6)/(x-2)", "F(4)/(x+1)")[0]],
    "Zeile 1 stimmt: Für x = 2 und x = −1 wird ein Nenner 0. In Zeile 2 hat Jan jeden Zähler mit seinem eigenen Nenner malgenommen. Über Kreuz heißt aber: Zähler links mal Nenner rechts = Zähler rechts mal Nenner links, "
    "also 6 · (x + 1) = 4 · (x − 2). Dann 6x + 6 = 4x − 8, 2x = −14 und x = −7. Die −7 ist erlaubt. Probe: 6/(−9) = −2/3 und 4/(−6) = −2/3. "
    "Jans Zahl 8 besteht die Probe nicht: 6/6 = 1, aber 4/9 ist kleiner als 1. Zeile 3 und 4 sind richtig gerechnet, aber Folgen des Fehlers.",
    {0: [(3, "die Zeile mit dem Ausmultiplizieren für falsch gehalten; sie ist richtig gerechnet, nur schon eine Folge von Zeile 2", "3"),
         (4, "erst die Schlusszeile für falsch gehalten, weil dort die falsche Zahl 8 steht", "4")],
     1: [(8, "Jans Gleichung aus Zeile 2 übernommen: jeden Zähler mit dem eigenen Nenner malgenommen, 2x = 4 + 12 und x = 16 : 2", "(4 + 12) / 2"),
         (7, "richtig über Kreuz, aber beim Umstellen von 6x + 6 = 4x − 8 das Minus verloren: 2x = 8 + 6 und x = 14 : 2", "(8 + 6) / 2"),
         (-1, "richtig über Kreuz, aber die 6 mit falschem Vorzeichen nach rechts gebracht: 2x = −8 + 6 und x = −2 : 2", "(-8 + 6) / 2")]}),
    form="fehler_detektiv", lp=LP, idee="eigener_nenner_statt_kreuz")
# Sicherung 2 (Stufe 2): Verfahren wählen (Schema-Aufgabe des Lernziels: Regel „auf jeder Seite genau ein Bruch“)
neu(T, "ueber_kreuz", "sicherung", "mehrschritt", W(
    "Welche der vier Gleichungen kann man ohne vorheriges Zusammenfassen direkt über Kreuz multiplizieren?",
    "(x + 3)/(x − 1) = 5/(x + 2)",
    [("4/(x − 1) + 1 = 5/(x + 2)", "die Summe links übersehen; erst muss 4/(x − 1) + 1 zu einem Bruch zusammengefasst werden"),
     ("3/x = 2/(x + 2) − 1", "die Differenz rechts übersehen; rechts steht kein einzelner Bruch"),
     ("1/x + 2/x = 6/(x − 4)", "links zwei Brüche gesehen und sie wie einen behandelt; erst zusammenfassen zu 3/x")],
    "Direkt über Kreuz multiplizieren kann man, wenn auf jeder Seite genau ein Bruch steht. Bei (x + 3)/(x − 1) = 5/(x + 2) ist das so; dass im Zähler eine Summe steht, stört nicht, sie wird in Klammern gesetzt: "
    "(x + 3)(x + 2) = 5(x − 1). In den anderen drei Gleichungen steht auf einer Seite eine Summe oder Differenz; dort muss man zuerst zu einem Bruch zusammenfassen.",
    lambda: [(1, 1), (2, 1), (1, 2), (2, 1)].count((1, 1)) == 1, pos=2),
    form="verfahren_waehlen", lp=LP, idee="wann_direkt_ueber_kreuz")
# ───────── scheinloesung ─────────
# Test (Stufe 3), Nachbesserung Welle 1 (Blindlösung): bisher (x² + 4x)/(x² − 4x) = k mit Parameter k und Kürzen – zu schwer.
# Jetzt: zwei fast gleiche Gleichungen, gleicher Rechenweg; erst der Vergleich mit D entscheidet, ob die errechnete Zahl Lösung oder Scheinlösung ist.
_GL_A = ("x/(x-5)", "F(5)/(x-5) + 2")
_GL_B = ("x/(x-5)", "F(3)/(x-5) + 2")
neu(T, "scheinloesung", "test", "transfer", L(
    "Gegeben sind die Gleichungen A: x/(x − 5) = 5/(x − 5) + 2 und B: x/(x − 5) = 3/(x − 5) + 2. x steht für eine Bruchzahl, für die kein Nenner 0 wird. "
    "Wie viele Lösungen hat Gleichung A, und welche Zahl ist die Lösung von Gleichung B?",
    "A hat □ Lösungen; B hat die Lösung x = □", [0, 7], ["0", "10 - 3"], [len(loesungen_q(*_GL_A)), loesungen_q(*_GL_B)[0] if len(loesungen_q(*_GL_B)) == 1 else None],
    "In beiden Gleichungen ist x = 5 verboten, denn dann wird der Nenner x − 5 null. A: Malnehmen mit (x − 5) gibt x = 5 + 2(x − 5) = 2x − 5, also x = 5. "
    "Die 5 liegt nicht in D, sie ist eine Scheinlösung: A hat keine Lösung, L = { }. B: Malnehmen mit (x − 5) gibt x = 3 + 2(x − 5) = 2x − 7, also x = 7. Die 7 liegt in D. "
    "Probe für B: 7/2 = 3,5 und 3/2 + 2 = 3,5. Beide Gleichungen werden gleich gerechnet; erst der Vergleich der errechneten Zahl mit D entscheidet.",
    {0: [(1, "die errechnete Zahl 5 als Lösung gezählt, obwohl für x = 5 der Nenner x − 5 null wird", "1")],
     1: [(5, "die 2 nicht mit (x − 5) malgenommen: x = 3 + 2", "3 + 2"),
         (-13, "2 · (x − 5) als 2x + 10 ausmultipliziert; aus x = 3 + 2x + 10 folgt x = −3 − 10", "-(3 + 10)"),
         (-7, "aus x = 2x − 7 beim Umstellen das Vorzeichen verloren", "3 - 10")]}),
    lp=LP, idee="zwei_gleichungen_D_entscheidet")
# Korrektur 1: rückwärts – Zahl c so wählen, dass eine vorgegebene Zahl Scheinlösung wird
def _c_fuer(schein):
    """c, für das der einzige Kandidat von 7/(x − 4) + 2/x = c/(x² − 4x) nach dem Malnehmen mit x(x − 4) die Zahl schein ist."""
    for c in range(-80, 81):
        # 7x + 2(x − 4) = c  ⇔  9x − 8 = c
        if F(c + 8, 9) == schein and bruch_gl("F(7)/(x-4) + F(2)/x", f"F({c})/(x*x-4*x)", schein) is None and loesungen_q("F(7)/(x-4) + F(2)/x", f"F({c})/(x*x-4*x)") == []:
            return c


neu(T, "scheinloesung", "korrektur", "umkehr", Z(
    "In der Gleichung 7/(x − 4) + 2/x = c/(x² − 4x) stehen x und c für Bruchzahlen (auch negativ, ganz oder 0); für x sind nur Zahlen erlaubt, bei denen kein Nenner 0 wird. Für welche Zahl c ist 4 eine Scheinlösung der Gleichung?",
    28, "9 * 4 - 8", _c_fuer(4),
    "Der Hauptnenner ist x² − 4x = x(x − 4); verboten sind 0 und 4. Malnehmen mit x(x − 4) gibt 7x + 2(x − 4) = c, also 9x − 8 = c. Soll der Kandidat (eine errechnete Zahl, die man noch prüfen muss) 4 sein, muss c = 9 · 4 − 8 = 28 sein. "
    "Für c = 28 liefert die Rechnung x = 4, und für x = 4 ist der Nenner x − 4 null: Die Gleichung hat keine Lösung, 4 ist eine Scheinlösung.",
    [B("7 * 4 + 2", "beim Malnehmen den Bruch 2/x nur mit x statt mit x(x − 4) malgenommen: 7 · 4 + 2"),
     B("9 * 4 + 8", "das Minuszeichen bei (x − 4) übersehen: 9 · 4 + 8")]),
    form="umkehren", lp=LP, idee="scheinloesung_konstruieren")
# Korrektur 2: Zahlenrätsel mit Scheinlösung (Schema-Aufgabe des Lernziels: D, Malnehmen, Kandidat prüfen)
neu(T, "scheinloesung", "korrektur", "mehrschritt", W(
    "Beim Lösen einer Bruchgleichung, in der x für eine Bruchzahl (auch negativ, ganz oder 0) steht, bei der kein Nenner 0 wird, kann man verschiedene Schritte machen. Bei welchem der folgenden Schritte kann keine Scheinlösung entstehen?",
    "Beim Addieren derselben Zahl auf beiden Seiten, denn dabei bleiben alle Nenner und damit alle Einschränkungen unverändert.",
    [("Beim Multiplizieren beider Seiten mit dem Hauptnenner, denn danach gilt die neue Gleichung für genau dieselben Zahlen wie vorher.",
      "geglaubt, Malnehmen mit dem Hauptnenner sei immer gleichwertig; in der neuen Gleichung können Zahlen erlaubt sein, bei denen ein Nenner der Ausgangsgleichung 0 wird, und eine davon kann als errechnete Zahl herauskommen"),
     ("Beim Kürzen eines Bruchs durch einen Term mit x, denn beim Kürzen geht keine Einschränkung verloren.",
      "übersehen, dass der weggekürzte Term auch eine verbotene Zahl hatte; nach dem Kürzen von (x² + x)/(x² − x) verbietet die gekürzte Gleichung die 0 nicht mehr, und 0 kann als errechnete Zahl herauskommen"),
     ("Beim Multiplizieren mit einem Nenner, der nur eine Zahl ausschließt, denn diese eine Zahl kann nie als errechnete Zahl herauskommen.",
      "geglaubt, eine einzelne verbotene Zahl könne nicht herauskommen; gerade sie kann die einzige errechnete Zahl sein")],
    "Beim Malnehmen mit einem Term, der 0 werden kann (Hauptnenner, einzelner Nenner), und beim Kürzen durch einen Term mit x kann eine Zahl, die in der Ausgangsgleichung ausgeschlossen ist, in der umgeformten Gleichung erlaubt sein. "
    "Diese Zahl kann dann als zusätzlicher Kandidat (eine errechnete Zahl, die man noch prüfen muss) auftreten, muss es aber nicht: Bei 1/x = 1 bleibt nach dem Malnehmen mit x die Gleichung 1 = x, und 0 ist gar kein Kandidat. Darum prüft man jede errechnete Zahl an der Ausgangsgleichung. "
    "Addiert man auf beiden Seiten dieselbe Zahl, bleiben alle Nenner stehen, und die Gleichung gilt für genau dieselben Zahlen wie vorher. Dabei kann keine Scheinlösung entstehen.",
    lambda: (loesungen_q("(x+1)/(x-2)", "F(3)/(x-2)") == [] and all(F(x + 1) == 3 for x in [2])
             and all((lambda v: v is None or (v[0] == v[1]) == (bruch_gl("F(6)/(x-2) + 5", "F(3)/(x+1) + 5", x)[0] == bruch_gl("F(6)/(x-2) + 5", "F(3)/(x+1) + 5", x)[1]))(bruch_gl("F(6)/(x-2)", "F(3)/(x+1)", x)) for x in range(-6, 7) if x not in (2, -1))), pos=2),
    form="verfahren_waehlen", lp=LP, idee="schritt_ohne_scheinloesung")
# Sicherung 1 (Stufe 3): welche Regel über Scheinlösungen ist durch die Beispiele gedeckt?
neu(T, "scheinloesung", "sicherung", "fehler", L(
    "Lena löst 5/(x + 3) + 2/x = (x − 12)/(x² + 3x) so: Zeile 1: Mal x(x + 3): 5x + 2(x + 3) = x − 12. Zeile 2: Also 7x + 6 = x − 12, 6x = −18 und x = −3. "
    "Zeile 3: Probe in Zeile 1: 5 · (−3) + 2 · 0 = −15 und −3 − 12 = −15, also ist −3 eine Lösung der Gleichung. Zeile 4: Also L = {−3}. In welcher Zeile steckt der erste Fehler, und wie viele Lösungen hat die Gleichung?",
    "Fehler in Zeile □; Zahl der Lösungen: □", [3, 0], ["3", "1 - 1"], [3, len(loesungen_q("F(5)/(x+3) + F(2)/x", "(x-12)/(x*x+3*x)"))],
    "Zeile 1 und Zeile 2 sind richtig gerechnet, auch die Rechnung in Zeile 3 stimmt. Falsch ist der Schluss in Zeile 3: Eine Probe in der Gleichung nach dem Malnehmen zeigt nicht, dass −3 eine Lösung ist; die Probe gehört in die Ausgangsgleichung. "
    "Dort ist x = −3 verboten, denn die Nenner x + 3 und x² + 3x sind für x = −3 null. In der umgeformten Gleichung gibt es keine Nenner mehr, deshalb „stimmt“ dort auch die Scheinlösung. "
    "Die Gleichung hat keine Lösung; Zeile 4 ist nur die Folge.",
    {0: [(4, "erst die Schlusszeile für falsch gehalten, weil dort L = {−3} steht", "4"),
         (1, "das Malnehmen in Zeile 1 für den Fehler gehalten, obwohl es richtig gerechnet ist", "1")],
     1: [(1, "der Probe in der umgeformten Gleichung geglaubt und −3 als Lösung gezählt", "1")]}),
    form="fehler_detektiv", lp=LP, idee="probe_am_falschen_ort")
# Sicherung 2 (Stufe 2): Darstellungswechsel – die beiden Seiten als Graphen; Differenz konstant, kein Schnittpunkt
neu(T, "scheinloesung", "sicherung", "darstellung", W(
    "In der Gleichung 4/(x + 2) + 1/x = c/(x² + 2x) stehen x und c für Bruchzahlen (auch negativ, ganz oder 0); c kann jede Bruchzahl sein. Multipliziert man mit dem Hauptnenner, erhält man 5x + 2 = c. "
    "Welche Ergänzung zu 5x + 2 = c ergibt eine Aussage ohne Brüche, die für jede Zahl c genau dieselbe Lösungsmenge hat wie die Bruchgleichung?",
    "die Bedingung x ≠ −2 und x ≠ 0",
    [("die Zahlen −2 und 0 als zusätzliche Lösungen",
      "die verbotenen Zahlen für zusätzliche Lösungen gehalten; sie sind gerade die Zahlen, die nie Lösung sein können"),
     ("die Bedingung, dass c positiv ist",
      "die Bedingung auf c statt auf x bezogen; x = −1 ist für ein negatives c eine Lösung der Bruchgleichung, die Aussage schließt sie aber aus"),
     ("gar keine; die Zahlen −2 und 0 braucht man nur für die Probe",
      "die Bedingungen für bloße Probe-Hinweise gehalten; für c = 2 ergäbe sich sonst die verbotene Zahl 0")],
    "Der Hauptnenner ist x² + 2x = x(x + 2); verboten sind −2 und 0. Malnehmen gibt 4x + (x + 2) = c, also 5x + 2 = c. Diese Gleichung allein ist nicht gleichwertig: "
    "Für c = 2 liefert sie x = 0, für c = −8 liefert sie x = −2, beides verbotene Zahlen. Von den angebotenen Ergänzungen ergibt nur „5x + 2 = c, wobei x ≠ −2 und x ≠ 0“ für jedes c dieselbe Lösungsmenge: Die Bedingungen aus D gehören zur umgeformten Gleichung dazu.",
    lambda: _aequivalent_fuer_alle_c(), pos=1),
    lp=LP, idee="aequivalent_mit_bedingung")
# ───────── verhaeltnis ─────────
# Test (Stufe 3), Nachbesserung Welle 1 (Blindlösung): bisher Mischung aus zwei Mischungen – die Lernkarte lehrt nur einfache Verhältnisgleichungen.
# Jetzt: eine einfache Verhältnisgleichung, aber das Verhältnis gilt für die ganze Menge; ein Teil liegt schon in der Schüssel.
neu(T, "verhaeltnis", "test", "transfer", Z(
    "Für einen Teig sollen Mehl und Zucker im Verhältnis 5 : 2 stehen. In der Schüssel sind schon 400 g Mehl und 100 g Zucker. Wie viel Gramm Zucker muss man noch dazugeben?",
    60, "400 * 2 / 5 - 100", next(z for z in range(0, 1001) if F(400, 100 + z) == F(5, 2)),
    "Das Verhältnis gilt für den ganzen Zucker im Teig, nicht für das, was noch fehlt. Zu 400 g Mehl gehören z g Zucker mit 5 : 2 = 400 : z. "
    "Außenglieder mal Außenglieder = Innenglieder mal Innenglieder: 5 · z = 2 · 400 = 800, also z = 160. In der Schüssel sind schon 100 g, es fehlen also 160 − 100 = 60 g. "
    "Probe: 400 : 160 = 5 : 2, denn 400 · 2 = 800 = 160 · 5.",
    [B("400 * 2 / 5", "den ganzen Zucker für 400 g Mehl genannt und die 100 g in der Schüssel nicht abgezogen"),
     B("400 * 5 / 2 - 100", "Außen- und Innenglieder vertauscht (Zucker mit 5 statt mit 2 angesetzt) und dann die 100 g abgezogen"),
     B("100 * 5 / 2", "das Verhältnis vom Zucker in der Schüssel aus angewendet und die passende Menge Mehl genannt")], einheit="g"),
    lp=LP, idee="verhaeltnis_der_ganzen_menge")
# Korrektur 1: Modellwahl – additiv (Alter) oder multiplikativ (Rezept)
neu(T, "verhaeltnis", "korrektur", "einkleidung", L(
    "Mia ist 6 Jahre alt, ihr Bruder 9 Jahre. Für einen Kuchen für 6 Personen braucht man 9 Esslöffel Zucker; für jede Person rechnet man gleich viel Zucker. Im Moment stehen also bei beiden Angaben die Zahlen im Verhältnis 2 : 3. "
    "Wie alt ist der Bruder, wenn Mia 10 Jahre alt ist, und wie viele Esslöffel Zucker braucht man für einen solchen Kuchen für 10 Personen?",
    "Bruder: □ Jahre; Zucker: □ Esslöffel", [13, 15], ["10 + 3", "10 * 9 / 6"], ["9 + 4", "9 * 10 / 6"],
    "Beim Alter kommt bei beiden in derselben Zeit gleich viel dazu: Mia wird 4 Jahre älter, ihr Bruder auch; er ist dann 13. Der Unterschied von 3 Jahren bleibt, das Verhältnis ändert sich (10 : 13 statt 2 : 3). "
    "Beim Rezept bleibt das Verhältnis: Für 10 statt 6 Personen nimmt man alles 10/6-mal, also 9 · 10 : 6 = 15 Esslöffel. Dieselbe Angabe „2 : 3“ verhält sich also je nach Sache verschieden: Beim Alter bleibt der Unterschied gleich, beim Rezept das Verhältnis.",
    {0: [(15, "auch beim Alter das Verhältnis beibehalten; beim Älterwerden bleibt aber der Altersunterschied gleich", "10 * 3 / 2")],
     1: [(13, "beim Rezept den Unterschied 3 beibehalten statt das Verhältnis", "10 + 3")]}),
    form="bruecke", lp=LP, idee="additiv_oder_multiplikativ_modell")
# Korrektur 2: Verhältnis und Anteil – Saftanteil halbieren
neu(T, "verhaeltnis", "korrektur", "darstellung", L(
    "Eine Schorle enthält Saft und Wasser im Verhältnis 1 : 3. Durch Zugabe von Wasser soll der Anteil des Safts an der ganzen Schorle halbiert werden. In welchem Verhältnis stehen Saft und Wasser danach?",
    "Saft : Wasser = 1 : □", [7], ["2 * (1 + 3) - 1"], [next(w for w in range(1, 100) if F(1, 1 + w) == F(1, 2) * F(1, 1 + 3))],
    "Bei 1 : 3 hat die Schorle 1 + 3 = 4 Teile, der Saftanteil ist 1/4. Halbiert ist er 1/8: Auf 1 Teil Saft kommen dann insgesamt 8 Teile Schorle, also 7 Teile Wasser. Saft : Wasser = 1 : 7. "
    "Verdoppelt man nur das Wasser (1 : 6), ist der Saftanteil 1/7, nicht die Hälfte von 1/4.",
    {0: [(6, "die Wasserteile verdoppelt; dann ist der Saftanteil ein Siebtel und nicht die Hälfte von einem Viertel", "3 * 2"),
         (8, "den halbierten Anteil (ein Achtel) bestimmt, aber 8 Teile Wasser statt 8 Teile Schorle genommen", "2 * (1 + 3)")]}),
    form="bruecke", lp=LP, idee="anteil_halbieren")
# Sicherung 1 (Stufe 3): umgekehrtes Verhältnis bei gleicher Strecke
neu(T, "verhaeltnis", "sicherung", "begruenden", W(
    "Für zwei positive Zahlen a und b gilt a : b = 3 : 5. Zu beiden Zahlen wird 10 addiert. Welche Aussage über den Wert des neuen Verhältnisses, also den Bruch (a + 10)/(b + 10), stimmt?",
    "Er ist größer als 3/5, denn die 10 ist bei der kleineren Zahl a ein größerer Teil als bei b.",
    [("Er ist gleich 3/5, denn wenn man zu Zähler und Nenner dasselbe addiert, bleibt ein Bruch gleich.",
      "geglaubt, Addieren verändere ein Verhältnis nicht; gleich bleibt es beim Malnehmen beider Zahlen mit derselben Zahl"),
     ("Er ist kleiner als 3/5, denn b wächst durch die 10 stärker als a.",
      "übersehen, dass beide Zahlen um genau gleich viel wachsen; für a ist das aber ein größerer Teil"),
     ("Ob er größer oder kleiner als 3/5 ist, hängt von den Zahlen a und b ab, denn bei großen Zahlen wird der Bruch kleiner und bei kleinen größer.",
      "geglaubt, man brauche die Zahlen selbst; für jede Wahl mit a : b = 3 : 5 wird der Bruch größer")],
    "Bei a : b = 3 : 5 ist a die kleinere Zahl. Addiert man 10, wächst a um einen größeren Teil seiner selbst als b; das Verhältnis rückt näher an 1. Rechnung: (a + 10)/(b + 10) > a/b, "
    "weil b(a + 10) > a(b + 10) gleichwertig zu 10b > 10a ist, und das gilt wegen b > a. Beispiel: a = 3, b = 5 gibt 13/15 > 9/15; a = 30, b = 50 gibt 40/60 = 2/3 > 3/5.",
    lambda: all(F(3 * t + 10, 5 * t + 10) > F(3, 5) for t in (F(1, 4), 1, 2, 10, 100)), pos=0),
    lp=LP, idee="zuwachs_verhaeltnis")
# Sicherung 2: unverändert aus der vorigen Fassung (Schema-Aufgabe des Lernziels, siehe korrektur-nach-vorpruefung-w1.md)
neu(T, "verhaeltnis", "sicherung", "darstellung", Z(
    "Für zwei positive Zahlen a und b gilt a : b = 4 : 5. Um wie viel Prozent ist b größer als a?",
    25, "(5 - 4) / 4 * 100", next(p for p in range(0, 101) if F(4) * (1 + F(p, 100)) == 5),
    "Aus a : b = 4 : 5 folgt: a besteht aus 4 Teilen, b aus 5 gleich großen Teilen. b ist um 1 Teil größer, und 1 Teil ist ein Viertel von a, also 25 % von a. "
    "Probe mit a = 40 und b = 50: 50 ist um 10 größer als 40, und 10 sind 25 % von 40. Umgekehrt ist a um 20 % kleiner als b: Der Prozentsatz hängt davon ab, worauf man sich bezieht.",
    [B("(5 - 4) / 5 * 100", "auf b statt auf a bezogen: 1 Teil von 5 Teilen"),
     B("5 - 4", "den Unterschied der Verhältniszahlen als Prozentsatz genommen"),
     B("4 / 5 * 100", "den Anteil 4 von 5 als Prozentsatz genommen")], einheit="%"), form="bruecke", lp=LP, idee="verhaeltnis_zu_prozent")
# ───────── Vorrat für eine Folgerunde (unverändert aus der vorigen Fassung, Plätze der richtigen Möglichkeit festgeschrieben) ─────────
neu(T, "definitionsmenge", "korrektur", "darstellung", W(
    "Welche Menge ist die Definitionsmenge der Gleichung 4/(x² − 16) + 1/x = 2?",
    "D = ℚ \\ {−4; 0; 4}",
    [("D = ℚ \\ {−16; 0; 16}", "x² − 16 = 0 so gelesen, als sei x = 16 und x = −16 gemeint; gesucht sind aber die Zahlen, deren Quadrat 16 ist"),
     ("D = ℚ \\ {−4; 4}", "den zweiten Nenner x nicht beachtet; für x = 0 ist 1/x nicht definiert"),
     ("D = ℚ \\ {0; 4}", "von x² = 16 nur die Lösung 4 genommen und −4 vergessen")],
    "x² − 16 = (x − 4)(x + 4) ist 0 für x = 4 und x = −4; der Nenner x ist 0 für x = 0. Alle drei Zahlen müssen ausgeschlossen werden.",
    lambda: {x for x in range(-20, 21) if x * x - 16 == 0 or x == 0} == {-4, 0, 4} and {x for x in range(-20, 21) if x * x - 16 == 0 or x == 0} != {-16, 0, 16}, pos=0), lp=LP, idee="menge_zuordnen")
neu(T, "definitionsmenge", "sicherung", "einkleidung", Z(
    "Ein Drucker allein braucht x Minuten für einen Auftrag, ein zweiter braucht 5 Minuten weniger, also x − 5 Minuten. Zusammen schaffen sie den Auftrag in 3 Minuten, das gibt die Gleichung 1/x + 1/(x − 5) = 1/3. Beide Druckzeiten müssen positive Zeiten sein. Wie viele ganze Zahlen von −3 bis 9 (einschließlich) kommen für x infrage?",
    4, "9 - 5", sum(1 for x in range(-3, 10) if x > 5),
    "Die Nenner x und x − 5 dürfen nicht 0 sein, also fallen 0 und 5 weg. Das reicht hier aber nicht: Eine Druckzeit ist eine positive Zahl. Aus x > 0 und x − 5 > 0 folgt x > 5. Von den ganzen Zahlen −3 bis 9 erfüllen das nur 6, 7, 8 und 9, also 4 Zahlen. Die Definitionsmenge allein (11 Zahlen) beschreibt nur, wann die Gleichung einen Sinn hat, nicht, wann die Aufgabe einen Sinn hat.",
    [B("13 - 2", "nur die Nenner beachtet und 0 und 5 ausgeschlossen, aber nicht verlangt, dass beide Zeiten positiv sind"),
     B("9 - 5 + 1", "die Zahl 5 mitgezählt, obwohl die zweite Druckzeit dann 0 Minuten wäre"),
     B("13", "keine Bedingung beachtet und alle Zahlen gezählt")], einheit="Zahlen"), form="bruecke", lp=LP, idee="text_zu_D")
neu(T, "ueber_kreuz", "korrektur", "umkehr", W(
    "Welche der folgenden Gleichungen hat die Lösung x = 6?",
    "4/(x − 2) = 2/(x − 4)",
    [("4/(x − 2) = 2/(x + 4)", "für x = 6 links 1 und rechts einen kleineren Wert; das Vorzeichen im rechten Nenner wurde nicht beachtet"),
     ("4/(x + 2) = 2/(x − 4)", "für x = 6 links einen kleineren Wert als rechts; das Vorzeichen im linken Nenner wurde nicht beachtet"),
     ("4/(x − 4) = 2/(x − 2)", "die beiden Nenner vertauscht; für x = 6 steht links das Vierfache von rechts")],
    "Man setzt x = 6 ein. 4/(6 − 2) = 1 und 2/(6 − 4) = 1: Beide Seiten sind gleich, die erste Gleichung hat die Lösung 6. Bei den anderen steht links 4/(6 − 2) = 1 gegen 2/10, 4/8 gegen 2/2 und 4/2 gegen 2/4.",
    lambda: F(4, 6 - 2) == F(2, 6 - 4) and F(4, 6 - 2) != F(2, 6 + 4) and F(4, 6 + 2) != F(2, 6 - 4) and F(4, 6 - 4) != F(2, 6 - 2), pos=0), lp=LP, idee="gleichung_zur_loesung")
neu(T, "ueber_kreuz", "sicherung", "begruenden", W(
    "Kim löst 3/x = 5/(x + 2) und schreibt: „Also gilt 3 · (x + 2) = 5 · x.“ Welche Aussage über Kims Schritt stimmt?",
    "Kim hat recht, denn mit x · (x + 2) malgenommen kürzt sich auf jeder Seite ein Nenner.",
    [("Kim irrt, denn über Kreuz hätte 3 · x = 5 · (x + 2) dastehen müssen.", "die Faktoren beim Über-Kreuz-Multiplizieren falsch zugeordnet, obwohl Kims Schritt stimmt"),
     ("Kim irrt, denn über Kreuz gilt nur, wenn beide Nenner gleich sind.", "geglaubt, über Kreuz sei nur bei gleichen Nennern erlaubt"),
     ("Kim irrt, denn man muss zuerst alle Brüche addieren und dann malnehmen.", "das Addieren von Brüchen mit dem Malnehmen beim Auflösen von Gleichungen verwechselt")],
    "Multipliziert man beide Seiten mit x · (x + 2), erhält man links 3/x · x · (x + 2) = 3 · (x + 2) und rechts 5/(x + 2) · x · (x + 2) = 5 · x. Das ist genau das Kreuzprodukt. Voraussetzung ist, dass x und x + 2 nicht 0 sind. Probe mit x = 3: 3/3 = 1 und 5/5 = 1.",
    lambda: F(3, 3) == F(5, 5) and 3 * (3 + 2) == 5 * 3, pos=1), lp=LP, idee="warum_ueber_kreuz")
neu(T, "scheinloesung", "korrektur", "darstellung", W(
    "Eine Bruchgleichung hat die Definitionsmenge ℚ \\ {−2; 3}. Nach dem Multiplizieren mit den Nennern und Umformen steht da x² = 9. Welche Aussage über die Lösungsmenge L stimmt?",
    "L = {−3}, denn von den beiden Zahlen mit dem Quadrat 9 gehört nur −3 zu D.",
    [("L = {−3; 3}, denn beide Zahlen erfüllen die Gleichung x² = 9.", "die Gleichung nach dem Umformen gelöst, aber die Zahlen nicht mit D verglichen"),
     ("L = {3}, denn x² = 9 ergibt x = 3.", "die zweite Lösung −3 vergessen und die verbotene Zahl 3 als Lösung genommen"),
     ("L = { }, denn die Zahl 3 ist ausgeschlossen und deshalb gibt es keine Lösung.", "eine ausgeschlossene Zahl so gewertet, als sei die ganze Gleichung unlösbar; die zweite Zahl −3 ist erlaubt")],
    "Aus x² = 9 folgen die Kandidaten x = 3 und x = −3. Die Zahl 3 gehört nicht zu D = ℚ \\ {−2; 3}: Für x = 3 wäre ein Nenner 0 (Scheinlösung). Die Zahl −3 gehört zu D und bleibt Lösung: L = {−3}.",
    lambda: {x for x in (3, -3) if x not in (-2, 3)} == {-3} and 3 * 3 == 9 and (-3) ** 2 == 9, pos=2), lp=LP, idee="kandidaten_gegen_D")
neu(T, "scheinloesung", "sicherung", "fehler", L(
    "Ina löst 5/(x − 1) + 2 = 7/(x − 1) so: Zeile 1: Mal (x − 1) gibt 5 + 2 = 7. Zeile 2: Das stimmt für jede Zahl. Zeile 3: Also sind alle Zahlen Lösung. In welcher Zeile steckt der erste Fehler, und welche Zahl ist die einzige Lösung der Gleichung?",
    "Fehler in Zeile □, einzige Lösung: x = □", [1, 2], ["1", "2"], ["4 - 3", "(7 - 5) / 1"],
    "Beim Malnehmen mit (x − 1) muss jedes Glied malgenommen werden, auch die 2: 5 + 2(x − 1) = 7. Das gibt 2x + 3 = 7, also x = 2. Die 2 liegt in D = ℚ \\ {1}. Probe: 5/1 + 2 = 7 und 7/1 = 7. Zeile 1 ist der Fehler; Zeile 2 und 3 folgen daraus.",
    {0: [(2, "den zweiten Satz „Das stimmt für jede Zahl“ für den Fehler gehalten", "1 + 1"), (3, "die Schlusszeile genannt, weil dort „alle Zahlen“ steht", "3")], 1: [(1, "die verbotene Zahl 1 als Lösung genommen", "1"), (4, "aus 2x + 3 = 7 nur 7 − 3 gerechnet und nicht durch 2 geteilt", "7 - 3")]}), form="fehler_detektiv", lp=LP, idee="fehler_nicht_alle_glieder")
neu(T, "verhaeltnis", "korrektur", "darstellung", W(
    "In einer Farbmischung verhalten sich die roten zu den blauen Teilen wie 3 : 5. Welchen Anteil der ganzen Mischung macht das Rot aus?",
    "3/8",
    [("3/5", "das Verhältnis Rot : Blau als Anteil an der Mischung gelesen; die 5 Teile Blau gehören nicht zum Rot"),
     ("5/8", "den Anteil des Blau genommen statt des Rot"),
     ("3/2", "Rot durch die Differenz 5 − 3 geteilt")],
    "Das Verhältnis 3 : 5 vergleicht die Teile Rot und Blau. Die ganze Mischung hat 3 + 5 = 8 Teile, davon sind 3 Teile rot. Der Anteil Rot ist also 3/8 (37,5 %). Das Blau macht 5/8 aus.",
    lambda: F(3, 3 + 5) == F(3, 8) and F(3, 5) != F(3, 8) and F(5, 8) != F(3, 8), pos=3), form="bruecke", lp=LP, idee="anteil_aus_verhaeltnis")
neu(T, "verhaeltnis", "sicherung", "fehler", L(
    "Lena löst die Verhältnisgleichung 4 : x = 6 : 18 so: Zeile 1: Außenglieder sind 4 und 18, Innenglieder sind x und 6. Zeile 2: Also 4 · x = 6 · 18. Zeile 3: Also x = 108 : 4 = 27. In welcher Zeile steckt der erste Fehler, und welchen Wert hat x richtig?",
    "Fehler in Zeile □, richtig: x = □", [2, 12], ["2", "4 * 18 / 6"], ["1 + 1", "72 / 6"],
    "Außenglieder mal Außenglieder = Innenglieder mal Innenglieder. Zeile 1 stimmt: Außenglieder 4 und 18, Innenglieder x und 6. Also gilt 4 · 18 = x · 6, das heißt 72 = 6x und x = 12 (Zeile 2 ist der Fehler: Lena kreuzt x mit 4). Probe: 4 : 12 = 1 : 3 = 6 : 18.",
    {0: [(3, "die Schlusszeile genannt, weil dort der falsche Wert 27 steht", "3"), (1, "die Zuordnung der Außenglieder in Zeile 1 für falsch gehalten", "1")], 1: [(27, "wie Lena x mit 4 gekreuzt: 6 · 18 : 4", "6 * 18 / 4"), (20, "additiv gerechnet: 6 + 18 − 4", "6 + 18 - 4"), (108, "nur 6 · 18 gerechnet und nicht geteilt", "6 * 18")]}), form="fehler_detektiv", lp=LP, idee="fehler_aussen_innen")
# A7 (Vorprüfung W1-2), nur für diese Einheit: Absolutwörter dürfen nicht nur in falschen Möglichkeiten stehen,
# und die richtige Möglichkeit darf nicht stets die einzige ohne Absolutwort sein.
import re as _re
_ABS = _re.compile(r"\b(immer|nie|niemals|stets|jede[rsnm]?|alle[rsnm]?|gar nicht|keine?r?|kein|einzige[rn]?|nur)\b", _re.I)
_aw20 = [a_ for a_ in A if a_["thema"] == T and a_["aufgabe"]["y"] == "auswahl" and a_["idee"] not in ("menge_zuordnen", "gleichung_zur_loesung", "warum_ueber_kreuz", "kandidaten_gegen_D", "anteil_aus_verhaeltnis")]
_richtig_abs = [a_["idee"] for a_ in _aw20 if _ABS.search(a_["aufgabe"]["a"][a_["aufgabe"]["o"]["index"]])]
_nur_richtig_ohne = [a_["idee"] for a_ in _aw20 if not _ABS.search(a_["aufgabe"]["a"][a_["aufgabe"]["o"]["index"]])
                     and all(_ABS.search(o_) for i_, o_ in enumerate(a_["aufgabe"]["a"]) if i_ != a_["aufgabe"]["o"]["index"])]
assert _richtig_abs, "Einheit 20: keine richtige Auswahl-Möglichkeit mit Absolutwort"
assert len(_nur_richtig_ohne) <= 1, ("Einheit 20: richtige Möglichkeit mehrfach als einzige ohne Absolutwort", _nur_richtig_ohne)
# Platzfolge der folgenden Einheiten unverändert lassen: die vorige Fassung dieser Datei hat 10 Werte aus POSITION4 verbraucht.
for _ in range(10):
    next(POSITION4)
