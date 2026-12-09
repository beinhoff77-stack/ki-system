#!/usr/bin/env python3
"""Paket 2 (SM1): schwere Mehrschritt-Aufgaben, Stufe 3.

Aufruf: python3 -I inhalte/mathe-profi/schwer-1/bauen.py
Rechnet jede Loesung und jedes Fehlbild mit sympy nach und schreibt eine JSON-Datei je Thema.
Endet mit OK oder nennt den Fehler. Nichts eingespielt, keine fremde Datei geaendert.

Warum: Im Live-Bestand und im ganzen Vorrat gibt es NULL Aufgaben mit Stufe 3 und Art
"mehrschritt". Die schwerste Stufe besteht aus Knobel-, Fehler- und Transfer-Aufgaben; die
lange, fehleranfaellige Rechnung endet bei Stufe 2. Gemessen an fuenf Lernkarten, auf denen
ein Kind der Jgst. 8 alle Erstversuche richtig hatte (765 Erstversuche, Quote 100 %).
"""
import json, re, sys
from fractions import Fraction as F
from pathlib import Path
from sympy import symbols, simplify, expand, Poly, Rational, nsimplify, sympify

HIER = Path(__file__).resolve().parent
x, y, a, b, c, m, n, p, q, u, v = symbols('x y a b c m n p q u v')

A = []   # Aufgaben

# Regel je Aufgabe. Nur Kennungen, deren Katalogtext genau diese Regel beschreibt
# (inhalte/mathe-profi/regeln-uebersicht/kennungen.json). Im Zweifel leer.
KENNUNG = {
    "SM1-V001": "rr.kuerzen", "SM1-V002": "rr.kuerzen", "SM1-V003": "rr.kuerzen",
    "SM1-V004": "rr.kuerzen", "SM1-V005": "rr.kuerzen", "SM1-V006": "rr.kuerzen",
    "SM1-V007": "rr.kuerzen", "SM1-V008": "rr.kuerzen",
    "SM1-V009": "rr.potenz", "SM1-V010": "rr.potenz", "SM1-V011": "rr.potenz",
    "SM1-V012": "rr.potenz",
    "SM1-V013": "rr.vorzeichen", "SM1-V014": "rr.gegenrechnung",
    "SM1-V015": "rr.vorzeichen", "SM1-V016": "rr.plusminus",
    "SM1-V017": "rr.waage", "SM1-V018": "rr.gegenrechnung",
    "SM1-V019": "rr.gegenrechnung", "SM1-V020": "rr.waage",
}


def auf(kenn, thema, karte, text, wert, rechnung, hinweis, weg, fehlbilder, pruefung):
    A.append(dict(kennung=kenn, thema=thema, lernkarte=karte, stufe=3, typ="Verknüpfen",
                  antwortform="zahl", regel=KENNUNG.get(kenn), regel_name=None, zaehlt="ja",
                  fehlbilder=[dict(luecke=None, index=None, antwort=fb[0], rechnung=fb[1],
                                   fehlbild=None, regel_des_fehlbilds=None, beschreibung=fb[2])
                              for fb in fehlbilder],
                  aufgabe=dict(l=karte, t=karte, p="uebung", s=3, g="verknuepfen", y="zahl",
                               f=dict(text=text), o=dict(wert=wert), c=rechnung, h=hinweis, w=weg),
                  _pruefung=pruefung))


def koef(ausdruck, var, grad):
    return int(Poly(expand(ausdruck), var).coeff_monomial(var**grad)) if grad else \
           int(Poly(expand(ausdruck), var).coeff_monomial(1))


# ---------------------------------------------------------------- terme.bruchterme / erweitern
T = "terme.bruchterme"
auf("SM1-V001", T, "erweitern",
    "Erweitere den Bruchterm (3x − 6) : (x + 4) so, dass im Nenner x² + x − 12 steht. "
    "Der neue Zähler hat die Form ax² + bx + c. Gib b an.",
    -15, "3*(-3) + (-6)*1",
    "Zerlege zuerst den neuen Nenner in zwei Klammern. Eine davon ist der alte Nenner.",
    "x² + x − 12 = (x + 4)(x − 3), also wird mit (x − 3) erweitert. "
    "(3x − 6)(x − 3) = 3x² − 9x − 6x + 18 = 3x² − 15x + 18. Vor x steht −15.",
    [(-9, "3*(-3)", "nur 3x mit (x − 3) malgenommen, die −6 vergessen"),
     (15, "-(3*(-3) + (-6)*1)", "beim Ausmultiplizieren ein Vorzeichen verloren")],
    lambda: koef((3*x-6)*(x-3), x, 1) == -15 and expand((x+4)*(x-3)) == expand(x**2+x-12))

auf("SM1-V002", T, "erweitern",
    "Erweitere den Bruchterm (5 − 2x) : (x − 3) so, dass im Nenner x² − 9 steht. "
    "Der neue Zähler hat die Form ax² + bx + c. Gib b an.",
    -1, "5*1 + (-2)*3",
    "x² − 9 ist eine binomische Formel. Welcher Faktor fehlt zum alten Nenner?",
    "x² − 9 = (x − 3)(x + 3), also wird mit (x + 3) erweitert. "
    "(5 − 2x)(x + 3) = 5x + 15 − 2x² − 6x = −2x² − x + 15. Vor x steht −1.",
    [(11, "5+6", "beide x-Glieder addiert statt subtrahiert"),
     (1, "-(5*1 + (-2)*3)", "das Minus vor dem x-Glied uebersehen")],
    lambda: koef((5-2*x)*(x+3), x, 1) == -1 and expand((x-3)*(x+3)) == expand(x**2-9))

auf("SM1-V003", T, "erweitern",
    "Erweitere den Bruchterm (x + 2) : (3 − x) so, dass im Nenner x − 3 steht. "
    "Der neue Zähler hat die Form ax + b. Gib b an.",
    -2, "-1*2",
    "3 − x und x − 3 unterscheiden sich nur im Vorzeichen.",
    "x − 3 = −(3 − x), also wird mit −1 erweitert. Der Zähler wird −(x + 2) = −x − 2. "
    "Ohne x steht −2.",
    [(2, "1*2", "den Zaehler nicht mit erweitert"),
     (-6, "-(3*2)", "statt mit −1 mit −3 erweitert")],
    lambda: koef(-(x+2), x, 0) == -2 and expand(-(3-x)) == expand(x-3))

auf("SM1-V004", T, "erweitern",
    "Erweitere den Bruchterm (x + 1) : (2x − 6) so, dass im Nenner 2x² − 18 steht. "
    "Der neue Zähler hat die Form ax² + bx + c. Gib b an.",
    4, "1*3 + 1*1",
    "Klammere im neuen Nenner zuerst die 2 aus.",
    "2x² − 18 = 2(x² − 9) = 2(x − 3)(x + 3) und 2x − 6 = 2(x − 3). Erweitert wird mit (x + 3). "
    "(x + 1)(x + 3) = x² + 4x + 3. Vor x steht 4.",
    [(8, "2*(1*3 + 1*1)", "mit 2(x + 3) erweitert, die 2 doppelt gezaehlt"),
     (1, "1", "nur den alten Zaehler abgeschrieben")],
    lambda: koef((x+1)*(x+3), x, 1) == 4 and expand(2*(x-3)*(x+3)) == expand(2*x**2-18))


# ---------------------------------------------------------- terme.bruchterme / multiplizieren
auf("SM1-V005", T, "multiplizieren",
    "Vereinfache so weit wie möglich: (4x² − 16) : (3x) · (9x³) : (2x + 4). "
    "Multipliziere das Ergebnis aus. Welche Zahl steht dann vor x²?",
    -12, "4*9/(3*2) * (-2)",
    "Zerlege 4x² − 16 und 2x + 4 zuerst in Faktoren, dann kürze.",
    "4x² − 16 = 4(x − 2)(x + 2) und 2x + 4 = 2(x + 2). "
    "Zusammen: 4(x − 2)(x + 2) · 9x³ : (3x · 2(x + 2)) = 6x²(x − 2) = 6x³ − 12x². Vor x² steht −12.",
    [(12, "-(4*9/(3*2) * (-2))", "beim Kuerzen das Minus in (x − 2) verloren"),
     (-24, "4*9/3 * (-2)", "die 4 nicht gegen die 2 gekuerzt")],
    lambda: koef(expand(F(4*9, 3*2) * (x-2) * x**2), x, 2) == -12)

auf("SM1-V006", T, "multiplizieren",
    "Vereinfache so weit wie möglich: (3 − x) : (x² − 9) · (x + 3) : 2. "
    "Welche Zahl kommt heraus? Schreibe sie als Dezimalzahl.",
    -0.5, "-1/2",
    "3 − x und x − 3 unterscheiden sich nur im Vorzeichen.",
    "x² − 9 = (x − 3)(x + 3) und 3 − x = −(x − 3). "
    "Also −(x − 3)(x + 3) : ((x − 3)(x + 3) · 2) = −1 : 2 = −0,5. Das x fällt ganz weg.",
    [(0.5, "1/2", "3 − x wie x − 3 behandelt, also das Minus verloren"),
     (-2, "-2", "am Ende 2 : 1 statt 1 : 2 gerechnet")],
    lambda: simplify((3-x)/(x**2-9) * (x+3)/2 - Rational(-1, 2)) == 0)

auf("SM1-V007", T, "multiplizieren",
    "Vereinfache (x² − 25) : (x² + 10x + 25) · (x + 5) : x so weit wie möglich und setze dann "
    "x = 4 ein. Welche Zahl kommt heraus? Schreibe sie als Dezimalzahl.",
    -0.25, "(4-5)/4",
    "Im Nenner steht eine binomische Formel. Kürze erst, setze dann ein.",
    "x² − 25 = (x − 5)(x + 5) und x² + 10x + 25 = (x + 5)². "
    "Gekürzt bleibt (x − 5) : x. Für x = 4: (4 − 5) : 4 = −1 : 4 = −0,25.",
    [(0.25, "1/4", "das Minus beim Einsetzen verloren"),
     (2.25, "(4+5)/4", "(x + 5) statt (x − 5) uebrig gelassen")],
    lambda: simplify(((x**2-25)/(x**2+10*x+25) * (x+5)/x).subs(x, 4) - Rational(-1, 4)) == 0)

auf("SM1-V008", T, "multiplizieren",
    "Vereinfache (2a − 6) : a² · a³ : (9 − a²) so weit wie möglich und setze dann a = 2 ein. "
    "Welche Zahl kommt heraus? Schreibe sie als Dezimalzahl.",
    -0.8, "-2*2/(3+2)",
    "Klammere oben die 2 aus und achte darauf, dass 9 − a² nicht a² − 9 ist.",
    "2a − 6 = 2(a − 3) und 9 − a² = (3 − a)(3 + a) = −(a − 3)(3 + a). "
    "Gekürzt bleibt −2a : (3 + a). Für a = 2: −4 : 5 = −0,8.",
    [(0.8, "2*2/(3+2)", "9 − a² wie a² − 9 behandelt, also das Minus verloren"),
     (-4, "-2*2", "den Nenner 3 + a vergessen")],
    lambda: simplify(((2*a-6)/a**2 * a**3/(9-a**2)).subs(a, 2) - Rational(-4, 5)) == 0)


# -------------------------------- terme.potenzgesetze_ganzzahlig / exponent_und_potenz
T = "terme.potenzgesetze_ganzzahlig"
auf("SM1-V009", T, "exponent_und_potenz",
    "Vereinfache (2a⁻³b²)⁻² · (4a²b⁻¹)². Welche Hochzahl steht am Ende bei b?",
    -6, "(-4)+(-2)",
    "Zieh beide äußeren Hochzahlen zuerst in die Klammern hinein.",
    "(2a⁻³b²)⁻² = 2⁻² a⁶ b⁻⁴ und (4a²b⁻¹)² = 16 a⁴ b⁻². "
    "Zusammen: ¼ · 16 · a¹⁰ · b⁻⁶ = 4a¹⁰b⁻⁶. Bei b steht −6.",
    [(6, "4+2", "beide Hochzahlen von b positiv genommen"),
     (-2, "(-4)+2", "bei der ersten Klammer 2 · (−2) = −4 vergessen und nur −2 behalten")],
    lambda: simplify((2*a**-3*b**2)**-2 * (4*a**2*b**-1)**2 - 4*a**10*b**-6) == 0)

auf("SM1-V010", T, "exponent_und_potenz",
    "Vereinfache (2x⁻³)⁴ : (8x⁻⁵). Welche Hochzahl steht am Ende bei x?",
    -7, "(-12)-(-5)",
    "Die äußere Hochzahl wird mit der inneren malgenommen, beim Teilen wird abgezogen.",
    "(2x⁻³)⁴ = 16x⁻¹². Geteilt durch 8x⁻⁵: 16 : 8 = 2 und −12 − (−5) = −7. Ergebnis 2x⁻⁷.",
    [(-17, "(-12)+(-5)", "beim Teilen die Hochzahlen addiert statt abgezogen"),
     (7, "12-5", "die Minuszeichen der Hochzahlen weggelassen")],
    lambda: simplify((2*x**-3)**4 / (8*x**-5) - 2*x**-7) == 0)

auf("SM1-V011", T, "exponent_und_potenz",
    "Vereinfache (5m⁻¹n³)² · (2mn⁻²)⁻¹. Welche Hochzahl steht am Ende bei n?",
    8, "6+2",
    "Eine Klammer hoch −1 heißt: jede Hochzahl darin wechselt das Vorzeichen.",
    "(5m⁻¹n³)² = 25m⁻²n⁶ und (2mn⁻²)⁻¹ = ½ m⁻¹ n². "
    "Zusammen: 12,5 · m⁻³ · n⁸. Bei n steht 8.",
    [(4, "6-2", "bei der zweiten Klammer das Vorzeichen nicht gedreht"),
     (6, "6", "die zweite Klammer bei n ganz vergessen")],
    lambda: simplify((5*m**-1*n**3)**2 * (2*m*n**-2)**-1 - Rational(25, 2)*m**-3*n**8) == 0)

auf("SM1-V012", T, "exponent_und_potenz",
    "Vereinfache (a⁻²)⁻³ · a⁻⁴ : a⁵ und setze dann a = 2 ein. "
    "Welche Zahl kommt heraus? Schreibe sie als Dezimalzahl.",
    0.125, "2**(-3)",
    "Erst alle Hochzahlen zusammenzählen, dann einsetzen.",
    "(a⁻²)⁻³ = a⁶. Dann 6 + (−4) − 5 = −3, also a⁻³. Für a = 2: 2⁻³ = 1 : 8 = 0,125.",
    [(8, "2**3", "am Ende a³ statt a⁻³"),
     (128, "2**7", "beim Teilen die 5 addiert statt abgezogen")],
    lambda: simplify(((a**-2)**-3 * a**-4 / a**5).subs(a, 2) - Rational(1, 8)) == 0)


# ------------------------------------------------------------- terme.umformen / produkte
T = "terme.umformen"
auf("SM1-V013", T, "produkte",
    "Vereinfache (−3x²y) · (2xy³) · (−x³) · ½ und berechne den Wert des Ergebnisses "
    "für x = 1 und y = 2.",
    48, "3*1*2**4",
    "Erst alle Zahlen und alle Hochzahlen zusammenfassen, dann einsetzen.",
    "Zahlen: (−3) · 2 · (−1) · ½ = 3. x: 2 + 1 + 3 = 6. y: 1 + 3 = 4. Der Term ist 3x⁶y⁴. "
    "Für x = 1 und y = 2: 3 · 1 · 16 = 48.",
    [(96, "6*1*2**4", "das Malnehmen mit ½ vergessen"),
     (-48, "-3*1*2**4", "nur eines der beiden Minuszeichen beachtet")],
    lambda: simplify(((-3*x**2*y)*(2*x*y**3)*(-x**3)*Rational(1, 2)).subs({x: 1, y: 2}) - 48) == 0)

auf("SM1-V014", T, "produkte",
    "Vereinfache (−2a³) · (−5ab²) · (−ab). In diesem Term ist b = 1. "
    "Bestimme a so, dass der Term den Wert −10240 hat.",
    4, "4",
    "Fasse zuerst zusammen, setze dann b ein und rechne rückwärts.",
    "Zahlen: (−2) · (−5) · (−1) = −10. a: 3 + 1 + 1 = 5. b: 2 + 1 = 3. Der Term ist −10a⁵b³. "
    "Mit b = 1 bleibt −10a⁵ = −10240, also a⁵ = 1024 und a = 4.",
    [(1024, "1024", "bei a⁵ = 1024 stehen geblieben und die fünfte Wurzel vergessen"),
     (-4, "-4", "das Minus des Ergebnisses auf a übertragen")],
    lambda: simplify(((-2*a**3)*(-5*a*b**2)*(-a*b)).subs({a: 4, b: 1}) + 10240) == 0)

auf("SM1-V015", T, "produkte",
    "Vereinfache beide Terme: A = (4u²v) · (−3uv³) · (⅔v²) und B = (−2u³v³) · (9v³). "
    "Beide haben die Form z · u³v⁶. Bestimme, um wie viel sich die beiden Zahlen z "
    "unterscheiden. Gib den Unterschied als positive Zahl an.",
    10, "abs(-8 - (-18))",
    "Rechne für jeden Term die Zahl vor u³v⁶ getrennt aus.",
    "A: 4 · (−3) · ⅔ = −8, u: 2 + 1 = 3, v: 1 + 3 + 2 = 6, also −8u³v⁶. "
    "B: (−2) · 9 = −18, u: 3, v: 3 + 3 = 6, also −18u³v⁶. Unterschied: −8 − (−18) = 10.",
    [(26, "abs(-8 - 18)", "bei B das Minus übersehen"),
     (0, "0", "beide Terme für gleich gehalten")],
    lambda: simplify((4*u**2*v)*(-3*u*v**3)*(Rational(2, 3)*v**2) + 8*u**3*v**6) == 0
            and simplify((-2*u**3*v**3)*(9*v**3) + 18*u**3*v**6) == 0)

auf("SM1-V016", T, "produkte",
    "Vereinfache (−p²q³) · (−4pq) · (−2p³q²) · ¼ und ziehe das Ergebnis von 3p⁶q⁶ ab. "
    "Welche Zahl steht danach vor p⁶q⁶?",
    5, "3 - (-2)",
    "Das Ergebnis des Produkts ist negativ. Was macht ein Minus vor einer negativen Zahl?",
    "Zahlen: (−1) · (−4) · (−2) · ¼ = −2. p: 2 + 1 + 3 = 6. q: 3 + 1 + 2 = 6. "
    "Das Produkt ist −2p⁶q⁶. Davon abgezogen: 3p⁶q⁶ − (−2p⁶q⁶) = 5p⁶q⁶.",
    [(1, "3 + (-2)", "das Minus vor der negativen Zahl nicht gedreht"),
     (-5, "-2 - 3", "in der falschen Richtung abgezogen")],
    lambda: simplify((-p**2*q**3)*(-4*p*q)*(-2*p**3*q**2)*Rational(1, 4) + 2*p**6*q**6) == 0)


# ------------------------------------------------------- gleichungen.formeln / geometrie
T = "gleichungen.formeln"
auf("SM1-V017", T, "geometrie",
    "Für ein Trapez gilt A = (a + c) : 2 · h. Gegeben sind A = 52,5 cm², a = 11 cm und h = 5 cm. "
    "Wie lang ist c in Zentimetern?",
    10, "2*52.5/5 - 11",
    "Stelle die Formel zuerst nach (a + c) um, bevor du einsetzt.",
    "Aus A = (a + c) : 2 · h folgt a + c = 2A : h = 2 · 52,5 : 5 = 21. "
    "Also c = 21 − 11 = 10 cm.",
    [(21, "2*52.5/5", "bei a + c stehen geblieben und a nicht abgezogen"),
     (-0.5, "52.5/5 - 11", "das Malnehmen mit 2 vergessen")],
    lambda: F(11+10, 2)*5 == F(525, 10))

auf("SM1-V018", T, "geometrie",
    "Ein Prisma hat ein Dreieck als Grundfläche: G = g · h_d : 2, dabei ist g eine Seite des "
    "Dreiecks und h_d die Höhe auf dieser Seite. Für das Prisma gilt V = G · h mit der Höhe h des "
    "Prismas. Gegeben sind V = 180 cm³, g = 8 cm und h_d = 5 cm. Bestimme h in Zentimetern.",
    9, "180/(8*5/2)",
    "Rechne zuerst die Grundfläche aus, dann die Höhe.",
    "G = 8 · 5 : 2 = 20 cm². Aus V = G · h folgt h = V : G = 180 : 20 = 9 cm.",
    [(4.5, "180/(8*5)", "bei der Grundflaeche das Halbieren vergessen"),
     (5, "5", "die Dreieckshoehe mit der Prismenhoehe verwechselt")],
    lambda: F(8*5, 2)*9 == 180)

auf("SM1-V019", T, "geometrie",
    "Ein Kreis hat den Umfang u = 25,12 cm. Rechne mit π ≈ 3,14. "
    "Wie groß ist seine Fläche in Quadratzentimetern?",
    50.24, "3.14*(25.12/(2*3.14))**2",
    "Aus dem Umfang bekommst du zuerst den Radius, nicht den Durchmesser.",
    "Aus u = 2πr folgt r = 25,12 : (2 · 3,14) = 4 cm. "
    "Dann A = πr² = 3,14 · 16 = 50,24 cm².",
    [(200.96, "3.14*8**2", "mit dem Durchmesser 8 statt dem Radius 4 gerechnet"),
     (25.12, "25.12", "den Umfang als Flaeche abgeschrieben")],
    lambda: abs(float(F(314, 100)*(F(2512, 100)/(2*F(314, 100)))**2) - 50.24) < 1e-9)

auf("SM1-V020", T, "geometrie",
    "Für die Oberfläche eines Quaders gilt O = 2 · (ab + ac + bc). "
    "Gegeben sind O = 148 cm², a = 5 cm und b = 4 cm. Wie lang ist c in Zentimetern?",
    6, "(148/2 - 5*4)/(5+4)",
    "Setze a und b ein und fasse zuerst alles zusammen, was c enthält.",
    "O : 2 = 74 = 5 · 4 + 5c + 4c = 20 + 9c. Also 9c = 54 und c = 6 cm.",
    [(10.8, "(148/2 - 5*4)/5", "den Teil 4c vergessen"),
     (2.7, "(148/2 - 5*4)/20", "5c und 4c zu 20c zusammengefasst")],
    lambda: 2*(5*4 + 5*6 + 4*6) == 148)


# ---------------------------------------------------------------------------- pruefen
def main():
    fehler = []
    kennungen = set()
    for z in A:
        k = z["kennung"]
        if k in kennungen:
            fehler.append(f"{k}: Kennung doppelt")
        kennungen.add(k)
        if not z["_pruefung"]():
            fehler.append(f"{k}: Loesung haelt der Nachrechnung nicht stand")
        umg = dict(F=F, x=x, y=y, a=a, b=b, c=c, m=m, n=n, p=p, q=q, u=u, v=v,
                   koef=koef, expand=expand, simplify=simplify, Rational=Rational,
                   float=float, int=int, abs=abs, min=min, max=max, round=round)
        soll = z["aufgabe"]["o"]["wert"]
        ist = eval(z["aufgabe"]["c"], {"__builtins__": {}}, umg)
        if abs(float(ist) - float(soll)) > 1e-9:
            fehler.append(f"{k}: Feld c ergibt {ist}, gespeichert ist {soll}")
        for fb in z["fehlbilder"]:
            w = eval(fb["rechnung"], {"__builtins__": {}}, umg)
            if abs(float(w) - float(fb["antwort"])) > 1e-9:
                fehler.append(f"{k}: Fehlbild '{fb['beschreibung']}' ergibt {w}, gespeichert {fb['antwort']}")
            if abs(float(w) - float(soll)) < 1e-9:
                fehler.append(f"{k}: Fehlbild '{fb['beschreibung']}' ergibt die richtige Antwort")
        if len({fb["antwort"] for fb in z["fehlbilder"]}) != len(z["fehlbilder"]):
            fehler.append(f"{k}: zwei Fehlbilder mit demselben Wert")
        # als ganze Zahl, nicht als Ziffer in einer groesseren Zahl
        muster = re.compile(rf"(?<![\d,.]){re.escape(str(soll))}(?![\d,.])")
        if muster.search(z["aufgabe"]["f"]["text"]) or muster.search(z["aufgabe"]["h"]):
            fehler.append(f"{k}: die Antwort steht im Text oder im Hinweis")
        if z["aufgabe"]["s"] != 3 or z["aufgabe"]["g"] != "verknuepfen":
            fehler.append(f"{k}: Stufe oder Art falsch")
    katalog = {k["kennung"]: k["name"] for k in json.loads(
        (HIER.parent / "regeln-uebersicht" / "kennungen.json").read_text(encoding="utf-8"))["kennungen"]}
    for z in A:
        r = z["regel"]
        if r is None:
            fehler.append(f"{z['kennung']}: keine Regelzuordnung")
        elif r not in katalog:
            fehler.append(f"{z['kennung']}: Kennung '{r}' steht nicht im Katalog")
        else:
            z["regel_name"] = katalog[r]
    if fehler:
        print("FEHLER:"); [print("  -", f) for f in fehler]; return 1

    print("Fehlbilder zum Gegenlesen (Beschreibung muss zum Wert passen - das prueft kein Skript):")
    for z in A:
        for fb in z["fehlbilder"]:
            print(f"    {z['kennung']}  {str(fb['antwort']):>8}  = {fb['rechnung']:<22} {fb['beschreibung']}")
    print()
    themen = sorted({z["thema"] for z in A})
    for t in themen:
        teil = [{k: v for k, v in z.items() if k != "_pruefung"} for z in A if z["thema"] == t]
        (HIER / f"{t}.json").write_text(json.dumps(dict(
            stand="2026-12-08", flug="SM1", titel="Schwere Mehrschritt-Aufgaben (Stufe 3)",
            fuer="Vorrat", klasse=None, themen=[t],
            hinweis=("Paket 2 von mathe-profi. Stufe 3, Art mehrschritt: lange Rechnung mit mehreren "
                     "Stolpersteinen, kein Knobeln. Im Live-Bestand und im ganzen Vorrat gab es davon "
                     "null Aufgaben. Nichts eingespielt."),
            aufgaben=teil), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    karten = sorted({(z["thema"], z["lernkarte"]) for z in A})
    print(f"OK  {len(A)} Aufgaben, {len(karten)} Lernkarten, {len(themen)} Themen")
    for t, lk in karten:
        print(f"    {t} / {lk}: {sum(1 for z in A if z['thema']==t and z['lernkarte']==lk)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
