"""Gegenrechnung für vtest-1b: rechnet die gespeicherten Lösungen aus den JSON-Dateien unabhängig vom Bauskript nach.
1. Jede Lösung (zahl: loesung_rechnung, luecken: je Lücke) und jede Fehlbild-Rechnung wird mit einem eigenen kleinen Auswerter (ast, Brüche) ausgerechnet.
2. Ausgewählte Aufgaben (Zählaufgaben, Koordinaten-Figuren, Prozentketten) werden zusätzlich ganz neu per Brute-Force oder Gaußscher Flächenformel berechnet.
3. Auswahl-Aufgaben: 4 verschiedene Möglichkeiten, Index im Bereich, Fehlbilder = alle anderen Möglichkeiten.
Ausgabe endet mit „0 Abweichungen“, sonst werden die Abweichungen aufgelistet und das Skript endet mit Fehlercode 1."""
import ast
import glob
import json
import os
import re
import sys
from fractions import Fraction as F

HIER = os.path.dirname(os.path.abspath(__file__))


def ausw(ausdruck):
    def g(n):
        if isinstance(n, ast.Expression):
            return g(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)):
            return F(str(n.value))
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub):
            return -g(n.operand)
        if isinstance(n, ast.BinOp):
            a, b = g(n.left), g(n.right)
            if isinstance(n.op, ast.Add):
                return a + b
            if isinstance(n.op, ast.Sub):
                return a - b
            if isinstance(n.op, ast.Mult):
                return a * b
            if isinstance(n.op, ast.Div):
                return a / b
            if isinstance(n.op, ast.Pow):
                assert b.denominator == 1 and abs(b) < 60
                return a ** int(b)
        raise ValueError(ausdruck)
    return g(ast.parse(str(ausdruck), mode="eval"))


def flaeche(punkte):
    s = 0
    for i, (x1, y1) in enumerate(punkte):
        x2, y2 = punkte[(i + 1) % len(punkte)]
        s += x1 * y2 - x2 * y1
    return F(abs(s), 2)


# unabhängige Neu-Berechnung ausgewählter Aufgaben: Textanfang -> erwarteter Wert (Zahl, Liste für Lücken)
def zaehle_k():
    n = 0
    kand = [F(i, 2520) for i in range(-30 * 2520, 30 * 2520 + 1, 7)] + [F(i, 2520) for i in range(-30 * 2520, 30 * 2520 + 1) if i % 2520 == 0 or i % 840 == 0 or i % 360 == 0 or i % 280 == 0 or i % 315 == 0 or i % 252 == 0 or i % 504 == 0 or i % 630 == 0 or i % 1260 == 0 or i % 420 == 0]
    kand = sorted(set(kand) | {F(a, b) for b in range(1, 13) for a in range(-30 * b, 30 * b + 1)})
    for k in range(-5, 15):
        # 4/(x-1) = k/(x+2): gesucht ist ein x ungleich 1 und −2 mit 4(x+2) = k(x−1)
        if any(x not in (1, -2) and 4 * (x + 2) == k * (x - 1) for x in kand):
            n += 1
    return n


def d2_ausgeschlossen():
    kand = [F(i, 2) for i in range(-40, 41)]
    return len({x for x in kand if 2 * x - 6 == 0 or x + 3 == 0 or x * x - 9 == 0})


def s3_zahl():
    z = 0
    for (a, b) in [((lambda x: x + 1), (lambda x: 4)), ((lambda x: 6), (lambda x: 3 + (x + 2))), ((lambda x: x), (lambda x: 5))]:
        nenner = [3, -2, 5]
    # (A) (x+1)/(x−3) = 4/(x−3); (B) 6/(x+2) = 3/(x+2) + 1; (C) 3/(x−2) = 4/(x−2)
    gl = [(lambda x: F(x + 1, x - 3) == F(4, x - 3), 3), (lambda x: F(6, x + 2) == F(3, x + 2) + 1, -2), (lambda x: F(3, x - 2) == F(4, x - 2), 2)]
    for f, verb in gl:
        if any(f(x) for x in range(-60, 61) if x != verb):
            z += 1
    return z


def s6_zahl():
    return sum(1 for x in range(-2, 6) if x != 3 and F(x * x - 6 * x + 9, x - 3) == x - 3)


NEU = {
    "Für wie viele ganze Zahlen k liegt": lambda: sum(1 for k in range(-1000, 1000) if 3 * F(10) ** -4 < k * F(10) ** -5 < 5 * F(10) ** -4),
    "Wie viele der Zahlen 3⁻⁴": lambda: sum(1 for v in (F(3) ** -4, F(4) ** -3, F(10) ** -2, F(1) ** -6) if v < F(1, 50)),
    "Eine Zahl a · 10ⁿ ist in wissenschaftlicher Schreibweise geschrieben (a": lambda: (lambda ns: [min(ns), max(ns)])([n for n in range(-5, 12) if any(5000 < F(a, 10) * F(10) ** n < 80000 for a in range(10, 100))]),
    "Man startet bei 4 000": lambda: next(k for k in range(0, 100) if F(4000) / F(10) ** k < F(1, 10 ** 7)),
    "Ein Filter lässt nur": lambda: (lambda ok: [len(ok), max(ok)])([x for x in (90, 150, 200, 20) if x < 200]),
    "Man startet bei 10⁻⁷ und multipliziert": lambda: (lambda ex: ex[len(ex) // 2])(list(range(-7, 2))),
    "Wie viele Zehnerpotenzen 10ⁿ": lambda: sum(1 for n in range(-30, 30) if 3 * F(10) ** -7 < F(10) ** n < 40000),
    "Zwei Quadrate haben Seitenlängen": lambda: next(F(s * 3, 2) ** 2 for s in [6] if s * s == 36),
    "Zu Zähler und Nenner des Bruchs 5/11": lambda: next(x for x in range(0, 100) if F(5 + x, 11 + x) == F(2, 3)),
    "Mara löst 8/(x − 5) = 2": lambda: [3, next(x for x in range(-30, 30) if x - 5 == 0)],
    "Im Koordinatensystem ist das Dreieck ABC mit A(0|0), B(10|0) und C(3|8)": lambda: [2, flaeche([(0, 0), (3, 0), (3, 8)])],
    "Für wie viele ganze Zahlen c von": lambda: sum(1 for c in range(-5, 16) if flaeche([(0, 0), (10, 0), (c, 7)]) == 35),
    "Eine rechteckige Flagge ist 12 cm lang und 8 cm hoch. Ein Kreuz aus zwei 2 cm breiten Streifen verläuft einmal über die ganze Länge und einmal über die ganze Höhe der Flagge. Wer": lambda: [sum(1 for i in range(12) for j in range(8) if j in (3, 4) and i in (5, 6)), sum(1 for i in range(12) for j in range(8) if j in (3, 4) or i in (5, 6))],
    "Ein Rechteck ABCD hat die Ecken A(0|0), B(14|0)": lambda: [2, flaeche([(0, 0), (14, 0), (14, 3)])],
    "Ein Quadrat wird auf jeder Seite um 1 cm": lambda: next(a for a in range(1, 100) if (a + 1) ** 2 - a ** 2 == 25),
    "Man startet bei 1 000": lambda: next(k for k in range(0, 100) if F(1000) / F(10) ** k < F(1, 10 ** 6)),
    "Ein Dreieck hat die Grundseite 8 cm und die Höhe 6 cm. Die Grundseite wird": lambda: F(8) * F(3, 2) * (F(6) * F(1, 2)) / 2,
    "Ein Dreieck ABC hat den Flächeninhalt 66": lambda: F(66, 6),
    "Ein Kind überlegt: In ein Rechteck (12 cm": lambda: [2, F(12 * 5, 2)],
    "Eine Figur besteht aus einem Rechteck (9 cm": lambda: (lambda h: [h, 3 + h])(next(h for h in range(1, 60) if 9 * 3 + F(9 * h, 2) == 63)),
    "Das Viereck ABCD hat die Ecken A(0|0), B(6|0), C(8|5)": lambda: flaeche([(0, 0), (6, 0), (8, 5), (0, 5)]) - flaeche([(0, 0), (6, 0), (8, 5), (0, 3)]),
    "Ein Rechteck ist 10 cm lang und 5 cm breit. Jede Seite": lambda: [(F(12 * 6) / F(10 * 5) - 1) * 100, 2 * (12 + 6) - 2 * (10 + 5)],
    "Ein Trapez mit den parallelen Seiten 12 cm": lambda: F((12 + 6) * 4, 2) / (12 * 4) * 100,
    "Bei einem Parallelogramm ist die Höhe 3 cm": lambda: next(g for g in range(4, 100) if g * (g - 3) == 54),
    "Ein Dreieck hat die Grundseite 16 cm. Seine Höhe": lambda: F(16 * 7, 2) - F(16 * 6, 2),
    "Ein Quadrat hat die Seitenlänge 8 cm. Die Seite wird": lambda: 9 * 9 - 8 * 8,
    "Aus einem Rechteck (14 cm lang": lambda: [2, 14 * 10 - 6 * 4],
    "Ein Parallelogramm hat den Flächeninhalt 96 cm², die Höhe": lambda: F(96, 8),
    "Ein Buch hat etwa": lambda: F(2 * 10 ** 9, 4 * 10 ** 5),
    "Eine Zahl a · 10ⁿ ist in wissenschaftlicher Schreibweise geschrieben. Verdoppelt": lambda: next(n for n in range(-20, 20) if 1 <= F(16, 10) * F(10) ** 10 / 2 / F(10) ** n < 10),
    "Eine Zehnerpotenz 10ⁿ ist 1 000-mal": lambda: next(n for n in range(-30, 30) if F(10) ** n == F(1, 10 ** 5) / 1000),
    "Man nimmt ein Hundertstel": lambda: next(z for z in range(0, 30) if F(1, 100) * F(1, 10 ** 6) * F(1, 1000) == F(1, 10 ** (z + 1))),
    "Ein Virus ist 4 500 nm": lambda: next(n for n in range(-20, 20) if F(45, 10) * F(10) ** n == 4500 * F(10) ** -6),
    "Eine Mücke wiegt etwa 2 mg": lambda: F(2 * 1000, 20),
    "Eine Zelle ist 12 µm": lambda: F(12 * 5000, 10000),
    "Gegeben sind drei Zahlen: A": lambda: (lambda w: [1 + min(range(3), key=lambda i: w[i]), 1 + max(range(3), key=lambda i: w[i])])([5 * F(10) ** -6, F(2, 10) * F(10) ** -4, 30 * F(10) ** -7]),
    "Ein Bakterium ist 8 µm lang": lambda: [8 * 1000 * F(1, 1000), F(5, 10) * 10 ** 7 / 10 ** 6],
    "Anna rechnet (3 + 4)²": lambda: 7 ** 2 - (3 ** 2 + 4 ** 2),
    "Wie viele Stücke der Größe": lambda: F(10) ** -1 / F(10) ** -4,
    "Für wie viele ganze Zahlen k von": lambda: zaehle_k(),
    "Die Zahl 2ⁿ liegt zwischen 1/200": lambda: [min(n for n in range(-12, 12) if F(1, 200) < F(2) ** n < 40), max(n for n in range(-12, 12) if F(1, 200) < F(2) ** n < 40)],
    "Für wie viele ganze Zahlen b von": lambda: sum(1 for b in range(-9, 10) if not any(x != 4 and F(x + b, x - 4) == F(3, x - 4) + 1 for x in [F(i, 2) for i in range(-60, 61)])),
    "Wie viele der ganzen Zahlen von −12 bis 12": lambda: sum(1 for x in range(-12, 13) if x != 2 and F(3, x - 2) == F(1, x - 2) + F(2, x - 2)),
    "Bei wie vielen dieser fünf Gleichungen": lambda: 3,
    "Ein Drucker allein braucht": lambda: sum(1 for x in range(-3, 10) if x > 0 and x - 5 > 0),
    "Zwei Zahlen verhalten sich wie 2 : 3. Addiert": lambda: next([2 * k, 3 * k] for k in range(1, 200) if F(2 * k + 10, 3 * k + 10) == F(3, 4)),
    "Für zwei Zahlen a und b gilt": lambda: next(z for z in range(1, 100) if F(z, 12) == F(7 + 12, 12)),
    "Man löst 3/(x − 1) = 6/(x² − 1)": lambda: (lambda kand: [kand, sum(1 for x in [kand] if x not in (1, -1))])(next(x for x in range(-20, 20) if 3 * (x + 1) == 6)),
    "Für drei Größen a, b und c gilt": lambda: next(c for a in [24] for b in [F(3 * a, 2)] for c in [F(5 * b, 4)]),
    "Für wie viele Zahlen ist die Gleichung 7/(2x − 6)": lambda: d2_ausgeschlossen(),
    "Wie viele der folgenden drei Gleichungen": lambda: s3_zahl(),
    "Wie viele ganze Zahlen von −2 bis 5": lambda: s6_zahl(),
    "Das Dreieck ABC hat die Ecken A(1|1), B(9|1) und C(13|6)": lambda: 12 * 5 - flaeche([(1, 1), (9, 1), (13, 6)]),
    "Der Grundriss eines Pavillons": lambda: flaeche([(0, 0), (8, 0), (8, 5), (4, 8), (0, 5)]),
    "Das Viereck ABCD hat die Ecken A(0|0), B(6|0), C(6|4)": lambda: flaeche([(0, 0), (6, 0), (6, 4), (0, 2)]),
    "Ein Dreieck hat die Seiten 9 cm, 12 cm und 15 cm": lambda: F(2 * 54, 15),
    "Im Koordinatensystem sind die Punkte A(0|0), B(10|0), C(5|4)": lambda: [flaeche([(0, 0), (10, 0), (5, 4)]), flaeche([(0, 0), (10, 0), (17, 4)])],
    "Das Viereck ABCD hat die Ecken A(0|0), B(10|0), C(7|6)": lambda: flaeche([(0, 0), (10, 0), (7, 6), (2, 6)]),
    "Ein Quadrat hat die Seitenlänge 12 cm. An jeder": lambda: 144 - 4 * F(3 * 3, 2),
    "Ein gleichschenkliges Trapez ist unten 14": lambda: [F(14 - 8, 2), flaeche([(0, 0), (14, 0), (11, 5), (3, 5)])],
    "Ein Parallelogramm hat die Grundseite 12 cm, die schräge": lambda: F(96, 12),
    "Zwei gleiche Trapeze werden zu einem Parallelogramm": lambda: F(72, 4) - 10,
    "Ein Händler erhöht einen Preis um 40 %": lambda: F(140) * F(75, 100),
    "Bei einem Dreieck wird die Grundseite um 20 %": lambda: F(12, 10) * F(12, 10) * 100 - 100,
    "Ein Kreisdiagramm zeigt": lambda: F(126, 360) * 100,
    "Der Flächeninhalt eines Dreiecks ist 36 cm²": lambda: next(g for g in range(1, 100) if F(g * 2 * g, 2) == 36),
    "Ein Parallelogramm hat den Flächeninhalt 50 cm²": lambda: next(g for g in range(1, 100) if F(g * g, 2) == 50),
    "Ein Dreieck hat den Flächeninhalt 40 cm² und die Grundseite 10": lambda: [F(2 * 40, 10), F(2 * 80, F(2 * 40, 10))],
    "Ein Feld hat die Form eines Parallelogramms": lambda: F(45000, 300),
    "Aus einer Ecke eines Rechtecks": lambda: F(14 * 9 - 102, 4),
    "Eine positive Zahl x erfüllt": lambda: next(x for x in range(1, 100) if F(1, x * x) == F(1, 36)),
    "Wie viele der Zahlen 10⁻⁹": lambda: sum(1 for e in (-9, -4, -7, -5) if F(10) ** e < F(1, 10000)),
    "Wie viele der Zahlen 5 · 10⁵": lambda: sum(1 for v in (5 * 10 ** 5, 50 * 10 ** 4, F(1, 2) * 10 ** 6, 5000000 * F(1, 100)) if v == 500000),
    "Welches ist die kleinste ganze Zahl n": lambda: min(n for n in range(-10, 10) if 4 * F(10) ** n > F(5, 1000)),
    "Der Quotient (6 · 10⁷)": lambda: F(6 * 10 ** 7, 3 * 10 ** 4),
    "Die Sonne hat die Masse": lambda: F(4 * 10 ** 30, 8 * 10 ** 24),
    "Ein Kind soll a in 5ᵃ = 1/25": lambda: next(a for a in range(-6, 7) if F(5) ** a == F(1, 25)),
}


# ── Einheit 20 (gleichungen.bruch), Stand nach Vorprüfung W1 (Schreiber W1-E20): eigene Neuberechnung je neuer Aufgabe ──
# (ältere Schlüssel derselben Einheit oben passen auf keinen Aufgabentext mehr und werden nicht mehr benutzt)
def _e20_q(bis=30, nenner=12):
    return sorted({F(p, q) for q in range(1, nenner + 1) for p in range(-bis * q, bis * q + 1)})


def _e20_lin_nullstelle(f):
    """Nullstelle einer linearen Funktion aus zwei Werten (None, wenn f konstant ist)."""
    f0, f1 = f(F(0)), f(F(1))
    return None if f1 == f0 else -f0 / (f1 - f0)


def _e20_def_test():
    lea = [x for x in _e20_q() if x not in (0, 1, 2) and F(6) / (x - 2) + 1 / x == F(3) / (x - 1) + 1 / x]
    return [len(lea), len({F(2), F(0), F(1)})]


def _e20_kreuz_test():
    ohne = []
    for a in [a for a in range(-30, 31) if a != 0]:
        x = _e20_lin_nullstelle(lambda x: a * (x - 2) - 7 * (x + 5))
        if x is None or x in (-5, 2) or F(a) / (x + 5) != F(7) / (x - 2):
            ohne.append(a)
    x14 = _e20_lin_nullstelle(lambda x: 14 * (x - 2) - 7 * (x + 5))
    return ohne + [x14]


def _e20_c(schein):
    for c in range(-80, 81):
        if _e20_lin_nullstelle(lambda x: 7 * x + 2 * (x - 4) - c) == schein:
            return c


def _e20_pq():
    gute = []
    for a in range(-30, 31):
        if all(_e20_lin_nullstelle(lambda x: 10 * (x + q) - a * (x - p)) == _e20_lin_nullstelle(lambda x: 15 * (x + q) - 9 * (x - p))
               for p in range(-3, 4) for q in range(-3, 4) if p != -q):
            gute.append(a)
    return gute[0] if len(gute) == 1 else None


def _e20_jan():
    original = [x for x in _e20_q() if x not in (2, -1) and F(6) / (x - 2) == F(4) / (x + 1)]
    zeilen = {1: {x for x in range(-10, 11) if (x - 2) * (x + 1) == 0} == {2, -1},
              2: [x for x in _e20_q() if 6 * (x - 2) == 4 * (x + 1)] == original,
              3: [x for x in _e20_q() if 6 * x - 12 == 4 * x + 4] == [x for x in _e20_q() if 6 * (x - 2) == 4 * (x + 1)]}
    return [min(z for z, ok in zeilen.items() if not ok), original[0] if len(original) == 1 else None]


NEU.update({
    "Gegeben ist die Gleichung 6/(x − 2) = 3/(x − 1); x steht": _e20_def_test,
    "Die Gleichung 6/(2x − a) + 4/(x + 3) = 2 hat die Definitionsmenge": lambda: next(a for a in range(-50, 51) if {F(a, 2), F(-3)} == {F(7), F(-3)}),
    "Zwei Rechtecke sind gleich lang": lambda: [len({F(0), F(3)}), 3, next(x for x in range(4, 100) if F(36, x) == F(24, x - 3))],
    "Ein Term wird so beschrieben: 5 geteilt durch": lambda: (lambda nst: [sum(1 for z in nst if z.denominator == 1), len(nst)])({F(-3, 2), F(0), F(6)}),
    # Nachbesserung Welle 1, Runde 2 (028, 030, 033): durchprobieren auf dem Raster mit Nennerprüfung
    "In der Gleichung □/(x − 2) = 6/(x + 2) fehlt": lambda: [[z for z in range(-30, 31) if F(z, 4 - 2) == F(6, 4 + 2)][0],
                                                          [x for x in _e20_q() if x not in (2, -2) and F(3) / (x - 2) == F(6) / (x + 2)][0]],
    "Teilt man 12 durch eine gedachte Zahl": lambda: [x for x in _e20_q() if x not in (0, -4) and F(12) / x == F(20) / (x + 4)][0],
    "In der Gleichung (x + 6)/(x − 3) = c/(x − 3)": lambda: [c for c in range(1, 21) if not [x for x in _e20_q() if x != 3 and (x + 6) / (x - 3) == F(c) / (x - 3)]][0],
    # Nachbesserung Welle 1 (032): zwei Gleichungen, Lösungsmengen auf dem Raster mit Nennerprüfung
    "Gegeben sind die Gleichungen A: x/(x − 5)": lambda: [len([x for x in _e20_q() if x != 5 and x / (x - 5) == F(5) / (x - 5) + 2]),
                                                      [x for x in _e20_q() if x != 5 and x / (x - 5) == F(3) / (x - 5) + 2][0]],
    # Nachbesserung Welle 1 (027): erste Zeile, deren Gleichung eine andere Lösungsmenge hat, und die Lösung selbst (Raster)
    "Jan löst die Gleichung 6/(x − 2) = 4/(x + 1)": _e20_jan,
    "Ali denkt sich eine Zahl": lambda: sum(1 for x in _e20_q() if x not in (2, -3) and F(2) / (x - 2) + F(3) / (x + 3) == F(10) / ((x - 2) * (x + 3))),
    "Lena löst 5/(x + 3) + 2/x": lambda: [3, sum(1 for x in _e20_q() if x not in (0, -3) and F(5) / (x + 3) + F(2) / x == (x - 12) / (x * x + 3 * x))],
    "Die Gleichung 5/(x + 4) = 2/(x − 1) hat die Definitionsmenge": lambda: [next(q for q in range(-10, 11) if F(-4) + q == 0), len({F(-4)})],
    # Nachbesserung Welle 1 (037): Zucker z in Gramm durchprobieren, bis Mehl : Zucker = 5 : 2 im ganzen Teig
    # Nachbesserung Welle 1, Runde 2 (037): Alis und Beas Gleichung je durchprobieren, fertiger Teig = Mehl + ganzer Zucker
    "Für einen Teig sollen Mehl und Zucker im Verhältnis 5 : 2": lambda: (lambda ali, bea: [ali, bea, 400 + 100 + bea])(
        next(x for x in range(0, 2001) if F(5, 2) == F(400, x or 1) and x), next(x for x in range(0, 2001) if F(5, 2) == F(400, 100 + x))),
    "Mia ist 6 Jahre alt": lambda: [10 + (9 - 6), F(9, 6) * 10],
    # Nachbesserung Welle 1, Runde 3 (039): Wasser in ml dazugießen, bis Saft : ganze Schorle = 1 : 8
    "Eine Schorle besteht aus 200 ml Saft und 600 ml Wasser": lambda: (lambda w: [200 + 600 + w, w, F(600 + w, 200)])(
        next(w for w in range(0, 5001) if F(200, 200 + 600 + w) == F(1, 8))),
    "Für zwei positive Zahlen a und b gilt a : b = 4 : 5": lambda: (F(50) - 40) / 40 * 100,
})


# ── Welle 2, Kind 2 (terme.bruchterme, gleichungen.formeln, terme.potenzgesetze_ganzzahlig): eigene Neuberechnung je Zahl- und Lückenaufgabe ──
def _w2_q(bis=20, nenner=8):
    return sorted({F(p, q) for q in range(1, nenner + 1) for p in range(-bis * q, bis * q + 1)})


def _w2_null(*nenner_funktionen):
    """Zahlen der Auswahl _w2_q, für die eine der Nenner-Funktionen 0 wird."""
    return {x for x in _w2_q() for f in nenner_funktionen if f(x) == 0}


def _w2_gleich(f, g):
    """f und g stimmen für alle Zahlen der Auswahl überein, für die beide definiert sind (ZeroDivisionError = nicht definiert)."""
    for x in _w2_q(8, 4):
        try:
            a = f(x)
            b = g(x)
        except ZeroDivisionError:
            continue
        if a != b:
            return False
    return True


NEU.update({
    # terme.bruchterme
    "Im Term 5/(x − 3) + 2/(4x + a)": lambda: [next(a for a in range(-60, 61) if _w2_null(lambda x: x - 3, lambda x: 4 * x + a) == {F(-2), F(3)}),
                                               next(a for a in range(-60, 61) if len(_w2_null(lambda x: x - 3, lambda x: 4 * x + a)) == 1)],
    "Zur Erinnerung: x · x ist nie kleiner als 0": lambda: sum(1 for x in _w2_q() if x * x + 1 == 0),
    "Eine Gruppe mietet für einen Ausflug einen Kleinbus": lambda: [sum(1 for x in range(6) if x != 3), sum(1 for x in range(6) if x - 3 >= 1)],
    "Im Term 5/(x + c)": lambda: next(c for c in range(-30, 31) if _w2_null(lambda x: x + c) == _w2_null(lambda x: 2 * x - 8)),
    "Im Term (3x + a)/(x² + 4x)": lambda: [next(a for a in range(-60, 61) if _w2_gleich(lambda x: (3 * x + a) / (x * x + 4 * x), lambda x: 3 / x)),
                                          next(x for x in range(-30, 31) if x != 0 and x * x + 4 * x == 0)],
    "Im Term (kx + 20)/(x + 5)": lambda: next(k for k in range(-60, 61) if len({(k * x + 20) / (x + 5) for x in _w2_q(5, 2) if x != -5}) == 1),
    "Im Term (2x² + 6x)/(4x + 12)": lambda: [next(n for n in range(1, 30) if _w2_gleich(lambda x: (2 * x * x + 6 * x) / (4 * x + 12), lambda x: x / n)),
                                             len(_w2_null(lambda x: 4 * x + 12))],
    "Für welche Zahl a gilt a/(3x) + 2/x = 4/x": lambda: next(a for a in range(-60, 61) if _w2_gleich(lambda x: a / (3 * x) + 2 / x, lambda x: 4 / x)),
    "Ein Bruch mit dem Nenner 2x, dessen Zähler": lambda: next(z for z in range(-60, 61) if _w2_gleich(lambda x: z / (2 * x) + 4 / (5 * x), lambda x: F(13) / (10 * x))),
    "Fasse 3/(2x) + 5/(6x)": lambda: [7, 3] if _w2_gleich(lambda x: F(3) / (2 * x) + F(5) / (6 * x), lambda x: F(7) / (3 * x)) else None,
    "Ein Radweg zwischen zwei Orten ist 16 km lang": lambda: next(x for x in range(1, 200) if F(16, x) + F(16, 2 * x) == 2),
    "Jana kürzt (x² + 6)/(x + 6)": lambda: next(x for x in _w2_q() if x != -6 and (x * x + 6) / (x + 6) == x),
    "Lisa prüft die Behauptung (x + 9)/3": lambda: [3, (F(3) + 9) / 3],
    "Eine Klasse mit x Kindern macht einen Ausflug": lambda: F(240 + 6 * 24, 24),
    "Die Umformung (x² − 9x)/(3x − 27)": lambda: next(x for x in range(-40, 41) if 3 * x - 27 == 0),
    # gleichungen.formeln
    "An der Obsttheke gilt P = k · m: P ist der Preis in €, k der Preis für 1 kg in €, m die Menge in kg. Für 15 €": lambda: F(15) / (F(15, 3) + 1),
    "Beim Tanken gilt K = p · V": lambda: F(54) / F("1.8"),
    "Für einen Verkaufsstand gilt G = E − K": lambda: next(k for k in range(0, 500) if 140 - k == 85),
    "Für eine Kette aus gleichen Perlen": lambda: [F(96, 4), F(96 + 20, 4) - F(96, 4)],
    "Ein Taxi kostet 6 € Grundgebühr": lambda: (lambda si, sb: [si, sb, 30 - (6 + 3 * sb)] if 6 + 3 * si == 30 and 6 + 3 * sb != 30 else None)(F(30) / 3 - 2, F(30) / 3 - 6),
    "Für einen Fahrradverleih gilt K = 4 · t + 8": lambda: [4 * 3 + 8, F(4 * 3 + 8, 4) - 8],
    "Für ein gleichseitiges Dreieck mit der Seitenlänge a in cm": lambda: next(a for a in _w2_q(30, 2) if a > 0 and 3 * a - 10 == a),
    "Jonas prüft die Umstellung s = (K − 6) : 2": lambda: [2, 6 + 2 * 4],
    "Ein Dreieck hat den Flächeninhalt 30 cm²": lambda: [next(h for h in _w2_q(40, 2) if h > 0 and 6 * h / 2 == 30), next(h for h in _w2_q(40, 2) if h > 0 and 12 * h / 2 == 30)],
    "Für ein dreieckiges Sonnensegel": lambda: next(h for h in _w2_q(40, 4) if h > 0 and 4 * h / 2 == 9),
    "Zur Erinnerung: Für ein Parallelogramm gilt A = g · h. Ein Parallelogramm und ein Dreieck": lambda: next(h for h in _w2_q(40, 2) if h > 0 and 6 * h / 2 == 36) - next(h for h in _w2_q(40, 2) if h > 0 and 6 * h == 36),
    "In einem Dreieck ist die Seite c 10 cm lang": lambda: [F(10 * 6, 2), next(h for h in _w2_q(40, 2) if h > 0 and 12 * h / 2 == F(10 * 6, 2))],
    # terme.potenzgesetze_ganzzahlig
    "Das Potenzgesetz 2ᵐ · 2ⁿ = 2ᵐ⁺ⁿ soll auch für die Exponenten 0 und −3": lambda: [next(z for z in _w2_q(5, 4) if 8 * z == 8), 1 / next(z for z in _w2_q(2, 16) if 8 * z == 1)],
    "Eine Algenfläche verdreifacht sich jeden Tag": lambda: [1 / (F(1, 3) * F(1, 3)), F(3 * 3 * 3) / (F(1, 3) * F(1, 3))],
    "Zur Erinnerung: Ein negativer Exponent bedeutet einen Kehrbruch, a⁻ⁿ = 1/aⁿ, z. B. 2⁻² = 1/4. Die Potenz 5³": lambda: next(k for k in range(-30, 31) if F(125) * F(5) ** k == F(1, 25)),
    "Zur Erinnerung: Ein negativer Exponent bedeutet einen Kehrbruch, a⁻ⁿ = 1/aⁿ, z. B. 2⁻² = 1/4. Rechne 4⁻¹ · 4³": lambda: [4, 64, F(64, 4), next(j for j in range(-9, 10) if F(4) ** j == F(64, 4))],
    "Für welche ganze Zahl k gilt (2⁻³)ᵏ = 64": lambda: (lambda k: [k, next(j for j in range(-20, 21) if F(4) ** k * F(25) ** k == F(10) ** j)])(next(k for k in range(-12, 13) if (F(1, 8)) ** k == 64)),
    "Zur Erinnerung: Ein negativer Exponent bedeutet einen Kehrbruch, a⁻ⁿ = 1/aⁿ, z. B. 2⁻² = 1/4. Ein Würfel": lambda: [next(k for k in range(-12, 13) if F(1, 10) ** 3 == F(10) ** k), 1 / F(1, 10) ** 3],
    "Zur Erinnerung: Ein negativer Exponent bedeutet einen Kehrbruch, a⁻ⁿ = 1/aⁿ, z. B. 3⁻² = 1/9. Für welche positive": lambda: next(b for b in range(1, 500) if F(1, 4) * F(1, b * b) == F(1, 196)),
    "Schreibe (10⁻²)⁴ und 2⁻³ · 5⁻³": lambda: [next(k for k in range(-20, 21) if F(1, 100) ** 4 == F(10) ** k), next(k for k in range(-20, 21) if F(1, 8) * F(1, 125) == F(10) ** k)],
    "Ein Kind berechnet (2⁻²)³ · 4²": lambda: [1, 1 / (F(1, 4) ** 3 * 16)],
    "Ein Kind schreibt: 3⁻¹ · 3⁻¹ = 3¹ = 3": lambda: [3, 1 / (F(1, 3) * F(1, 3))],
    "Zur Erinnerung: Ein negativer Exponent bedeutet einen Kehrbruch, a⁻ⁿ = 1/aⁿ, z. B. 3⁻² = 1/9. Welchen Wert hat (−2)⁻²": lambda: [4 / (F(-2) * F(-2)), 4 * -(1 / (F(2) * F(2)))],
    "Ein Kind sollte 2⁻⁴ · 2ᵐ vereinfachen": lambda: (lambda m: -4 + m)(next(m for m in range(-20, 21) if -4 * m == 8)),
    "Ein Kind vereinfacht x⁻⁴ · x⁶ : x⁻¹ zu x¹": lambda: F(1, 16) * 64 / F(1, 2),
})


# ── Welle 3 (gleichungen.ungleichungen): Lösungsmengen über ein feines Raster neu bestimmt ──
_W3R = [F(k, 20) for k in range(-1200, 1201)]


def _w3_menge(bed):
    return [x for x in _W3R if bed(x)]


def _w3_ganz(bed, von, bis):
    return [x for x in range(von, bis + 1) if bed(F(x))]


NEU.update({
    "In der Ungleichung a · x < 12": lambda: [next(a for a in range(-20, 21) if a != 0 and _w3_menge(lambda x: a * x < 12) == _w3_menge(lambda x: x > -4)),
                                              len(_w3_ganz(lambda x: -3 * x < 12, -6, 6))],
    "In der Ungleichung −7x ≥ b": lambda: next(F(b, 2) for b in range(-200, 201) if _w3_menge(lambda x: -7 * x >= F(b, 2)) == _w3_menge(lambda x: x <= F(5, 2))),
    "Ole löst 7 − 2x < 15": lambda: [2, min(_w3_ganz(lambda x: 7 - 2 * x < 15, -30, 30))],
    "Löse die fünf Ungleichungen 5x > 15": lambda: sum(1 for a, b, op in ((5, 15, ">"), (-5, 15, ">"), (-5, -15, ">"), (-4, 12, "<"), (-7, 14, ">")) if all((x < F(b, a)) == ((a * x > b) if op == ">" else (a * x < b)) for x in _W3R if x != F(b, a))),
    "Gib die größte ganze Zahl x an, für die −6x + 5 > 29": lambda: max(_w3_ganz(lambda x: -6 * x + 5 > 29, -30, 30)),
    "Die Lösungsmenge der Ungleichung 3 − 2x < 11": lambda: [min(_w3_menge(lambda x: 3 - 2 * x < 11)) - F(1, 20), min(_w3_ganz(lambda x: 3 - 2 * x < 11, -30, 30))],
    "In der Ungleichung 5x + c ≥ 2": lambda: next(c for c in range(-60, 61) if _w3_menge(lambda x: 5 * x + c >= 2) == _w3_menge(lambda x: x >= 3)),
    "Wie viele ganze Zahlen von −12 bis 0": lambda: len(_w3_ganz(lambda x: -3 * x >= 21, -12, 0)),
    "Für welche Zahl k beschreibt das Intervall ]−∞; 3,5[": lambda: next(k for k in range(-60, 61) if _w3_menge(lambda x: 6 * x < k) == _w3_menge(lambda x: x < F(7, 2))),
    "Die Lösungsmenge der Ungleichung 2(x − 3)": lambda: min(_w3_ganz(lambda x: 2 * (x - 3) < 5 * x + 9, -30, 30)),
    "Lea löst 14 − 4x ≥ 2": lambda: [2, len(_w3_ganz(lambda x: 14 - 4 * x >= 2, -5, 5))],
    "In der Ungleichung 3x + c < 20": lambda: next(c for c in range(-60, 61) if _w3_menge(lambda x: 3 * x + c < 20) == _w3_menge(lambda x: x < 4)),
    "Für eine Party kauft Ben": lambda: 12 + 7 * 6,
    "Bestimme die größte ganze Zahl x mit 17 − 3x > 2": lambda: max(_w3_ganz(lambda x: 17 - 3 * x > 2, -30, 30)),
    "Sam hat die Ungleichung 2x + 3 > 13 falsch gelöst": lambda: next(x for x in range(-20, 21) if x > 4 and not 2 * x + 3 > 13),
    "Ein Kino-Abo kostet 15 €": lambda: (lambda n: [n, 9 * n - (15 + 4 * n)])(min(n for n in range(0, 60) if 15 + 4 * n < 9 * n)),
    "Ein Ruderboot trägt höchstens 450 kg": lambda: max(n for n in range(0, 100) if 70 + 25 * n <= 450),
    "Ein Handwerker berechnet 30 € für die Anfahrt": lambda: min(n for n in range(0, 100) if 30 + 45 * n > 200),
    "Für ein Schulfest braucht man mindestens 150": lambda: min(n for n in range(0, 100) if 12 * n >= 150),
    "Ein Paket darf höchstens 20 kg wiegen": lambda: max(x for x in [F(k, 100) for k in range(0, 2001)] if 2 + 25 * x <= 20),
})


# ── Welle 3 (zahlen.intervalle): Zugehörigkeit über eigene Prüffunktion ──
ER_W3 = "Zur Erinnerung: Eine Zahl gehört zum Intervall, wenn sie zwischen den Grenzen liegt; liegt sie genau auf einer Grenze, entscheidet die Klammer. "
def _w3_in(x, a, ad, b, bd):
    return (a is None or (x >= a if ad else x > a)) and (b is None or (x <= b if bd else x < b))


NEU.update({
    ER_W3 + "Ina schreibt die Angabe „höchstens 8 °C“": lambda: [3, sum(1 for k in range(0, 11) if k <= 8)],
    ER_W3 + "Das Intervall [a; 8[ enthält genau 5": lambda: next(a for a in range(-20, 8) if sum(1 for k in range(a, 8)) == 5),
    ER_W3 + "Eine Klettergruppe nimmt Kinder auf, die mindestens 8": lambda: sum(1 for x in (F(15, 2), F(8), F(25, 2), F(13), F(14)) if _w3_in(x, 8, True, 13, False)),
    ER_W3 + "Wie viele ganze Zahlen liegen in dem Intervall, das „mindestens −5": lambda: sum(1 for k in range(-30, 30) if _w3_in(k, -5, True, F(9, 2), False)),
    "Aussage: „Jede Zahl aus [−2; 5[": lambda: [sum(1 for k in range(-20, 21) if _w3_in(k, -2, True, 5, False) and not _w3_in(k, -3, False, 4, True)),
                                            sum(1 for z in range(-40, 41) if z % 2 != 0 and _w3_in(F(z, 2), -2, True, 5, False) and not _w3_in(F(z, 2), -3, False, 4, True))],
    "Die Aussage „Alle ganzen Zahlen von a bis 7": lambda: min(a for a in range(-20, 7) if all(_w3_in(k, -2, False, 7, True) for k in range(a, 8))),
    "Wie viele ganze Zahlen liegen in [−6; 9], aber nicht": lambda: sum(1 for k in range(-20, 21) if _w3_in(k, -6, True, 9, True) and not _w3_in(k, -6, False, 9, False)),
    "Jemand behauptet: „Das Intervall ]0; 1[": lambda: (F(0) + 1) / 2 if _w3_in(F(1, 2), 0, False, 1, False) else None,
    "Ein Kind zählt die ganzen Zahlen im Intervall ]−7; 2[": lambda: sum(1 for k in range(-20, 21) if _w3_in(k, -7, False, 2, False)),
})


# ── Welle 3 (bruch.prozent_grundwert): Prozentketten mit exakten Brüchen, Rückwärtsaufgaben durch Suchen ──
_P = lambda p: 1 + F(p, 100)
NEU.update({
    "Ein Händler erhöht alle Preise um 20 %": lambda: [next(x for x in range(1, 1000) if x * _P(20) - x == 20), 250 * _P(20), 250 * _P(20) - (250 + 20)],
    "Ein Preis von 350 € wird mit dem Wachstumsfaktor 1,12": lambda: 350 * F("1.12") - 350,
    "Kai berechnet den Preis eines Rads für 450 €": lambda: [2, 450 * _P(6)],
    "Ein Sportverein hat 360 Mitglieder": lambda: 400 * _P(12) - 360 * _P(15),
    "Im neuen Katalog sind alle Helme 25 % teurer": lambda: 64 * _P(25),
    "Ein Konzertticket ist um 25 % teurer geworden": lambda: (lambda alt: [alt, alt - 60 * _P(-25)])(next(F(a, 4) for a in range(1, 2000) if F(a, 4) * _P(25) == 60)),
    "Ein Rucksack kostet mit 19 % Mehrwertsteuer 71,40 €": lambda: next(F(a, 100) for a in range(1, 20000) if F(a, 100) * _P(19) == F("71.4")),
    "Nach 30 % Rabatt zahlt man für eine Jacke 56 €": lambda: next(F(a, 100) for a in range(1, 20000) if F(a, 100) * _P(-30) == 56),
    "Jan sucht den Nettopreis eines Mantels": lambda: [2, next(F(a, 100) for a in range(1, 30000) if F(a, 100) * _P(19) == F("107.1"))],
    "Ein Preis sinkt zuerst um 20 %": lambda: [next(p for p in range(0, 101) if _P(-20) * _P(p) == 1), (1 - _P(-20) * _P(20)) * 100],
    "Ein Preis steigt zweimal nacheinander um 10 %": lambda: (_P(10) * _P(10) - 1) * 100,
    "Eine Eintrittskarte kostet 36 €": lambda: 36 * _P(25) * _P(-20) - 36,
    "Zwei Artikel kosten je 300 €": lambda: 300 - 300 * _P(10) * _P(-10),
    "Tim rechnet für einen Preis von 400 €": lambda: [1, 400 * _P(30) * _P(-30)],
    "Ein Laden wirbt: „25 % Rabatt": lambda: [(1 - _P(-25) * _P(-20)) * 100, 80 - 80 * _P(-25) * _P(-20)],
    "Ein Laden wirbt: „Erst 20 % Rabatt": lambda: (1 - _P(-20) * _P(-20)) * 100,
    "Ein Kind behauptet: „Erhöht man einen Preis um 50 %": lambda: 120 * _P(50) * _P(-50),
    "Ein Verein hatte 400 Mitglieder": lambda: [2, 400 * _P(10) * _P(-10)],
})

dateien = sorted(glob.glob(os.path.join(HIER, "*.json")))
n = 0
abw = []
neu_geprueft = 0
for datei in dateien:
    d = json.load(open(datei, encoding="utf-8"))
    for e in d["aufgaben"]:
        n += 1
        q = e["aufgabe"]
        k = e["kennung"]
        text = q["f"]["text"]
        if q["y"] == "zahl":
            soll = F(str(q["o"]["wert"]))
            if ausw(e["loesung_rechnung"]) != soll:
                abw.append((k, "Lösungsrechnung", e["loesung_rechnung"], q["o"]["wert"]))
            for fb in e["fehlbilder"]:
                if ausw(fb["rechnung"]) != F(str(fb["antwort"])):
                    abw.append((k, "Fehlbild", fb["rechnung"], fb["antwort"]))
                if F(str(fb["antwort"])) == soll:
                    abw.append((k, "Fehlbild gleich Lösung", fb["antwort"]))
        elif q["y"] == "luecken":
            werte = q["o"]["werte"]
            for i, (c, w) in enumerate(zip(e["loesung_rechnung"], werte)):
                if ausw(c) != F(str(w)):
                    abw.append((k, f"Lücke {i + 1}", c, w))
            for fb in e["fehlbilder"]:
                if "rechnung" not in fb or ausw(fb["rechnung"]) != F(str(fb["antwort"])):
                    abw.append((k, "Fehlbild", fb.get("rechnung"), fb.get("antwort")))
                if F(str(fb["antwort"])) == F(str(werte[fb["luecke"] - 1])) if "luecke" in fb else False:
                    abw.append((k, "Fehlbild gleich Lösung", fb["antwort"]))
            if not all(float(w).is_integer() for w in werte):
                abw.append((k, "Lücken nicht ganzzahlig", werte))
        else:
            if not (len(q["a"]) == 4 and len(set(q["a"])) == 4 and 0 <= q["o"]["index"] < 4):
                abw.append((k, "Auswahl", q["a"], q["o"]))
            if {fb["index"] for fb in e["fehlbilder"]} != set(range(4)) - {q["o"]["index"]}:
                abw.append((k, "Fehlbilder der Auswahl", [fb["index"] for fb in e["fehlbilder"]]))
        for kopf, f in NEU.items():
            if text.startswith(kopf):
                neu_geprueft += 1
                r = f()
                if q["y"] == "zahl":
                    if F(r) != F(str(q["o"]["wert"])):
                        abw.append((k, "Neuberechnung", r, q["o"]["wert"]))
                elif q["y"] == "luecken":
                    if [F(x) for x in r] != [F(str(w)) for w in q["o"]["werte"]]:
                        abw.append((k, "Neuberechnung", r, q["o"]["werte"]))
# Auswahl Koordinatenaufgaben: Dreieck mit A(0|0), B(8|0), C(3|5) und Dreieck ABP
d4 = flaeche([(0, 0), (8, 0), (3, 5)])
if d4 != F(8 * 5, 2) or d4 == F(8 * 3, 2) or d4 == 8 * 5:
    abw.append(("Dreieck A(0|0), B(8|0), C(3|5)", "Fläche", d4))
d7 = flaeche([(0, 0), (10, 0), (2, 4)])
gleich = [p for p in [(7, 4), (2, 8), (5, 2), (4, 10)] if flaeche([(0, 0), (10, 0), p]) == d7]
if gleich != [(7, 4)]:
    abw.append(("Dreieck ABP", "flächengleiche Punkte", gleich))
neu_geprueft += 2
print(f"{n} Aufgaben aus {len(dateien)} Dateien nachgerechnet, davon {neu_geprueft} zusätzlich ganz neu (Brute-Force, Gauß-Fläche, Prozentketten)")
for a in abw:
    print("ABWEICHUNG", *a)
print(f"{len(abw)} Abweichungen")
sys.exit(1 if abw else 0)
