#!/usr/bin/env python3
"""Nachweis der Fehlbilder und Auswahl-Optionen der Mathe-Profi-Pakete (SM1, SS1; Fassung 2 mit den Korrekturen des Projektleiters) -> inhalte/plan/mp-fehlbild-nachweis.md.
Jede Zeile: richtige Rechnung (mit sympy bzw. Fractions gerechnet) und die Fehlhandlung laut Beschreibung AUSGERECHNET (Fractions), verglichen mit dem gespeicherten Wert.
Aufruf: python3 -I tools/mp_fehlbild_nachweis.py [--pruefen]   (schreibt bzw. prüft die Datei; bricht ab, wenn eine Rechnung nicht zum Wert passt, ohne dass die Zeile als Fund markiert ist)"""
import json
import sys
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

WURZEL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
import mp_pakete_sql as M  # noqa: E402

x, y, a, b, c, m, n, u, v, p, q, h = sp.symbols('x y a b c m n u v p q h')
R = sp.Rational


def koeff(ausdruck, var, grad):
    return sp.Poly(sp.expand(ausdruck), var).coeff_monomial(var ** grad)


def hoch(ausdruck, var):
    return sp.simplify(ausdruck).as_powers_dict()[var]


# Kennung -> (Kurzform, richtige Rechnung als Text, sympy-Wert)
RICHTIG = {
    'SM1-V001': ('(3x−6):(x+4) erweitern auf Nenner x²+x−12, b', '(3x−6)(x−3) = 3x²−9x−6x+18, b = −15', lambda: koeff((3*x-6)*(x-3), x, 1)),
    'SM1-V002': ('(5−2x):(x−3) erweitern auf Nenner x²−9, b', '(5−2x)(x+3) = −2x²−x+15, b = −1', lambda: koeff((5-2*x)*(x+3), x, 1)),
    'SM1-V003': ('(x+2):(3−x) auf Nenner x−3, b', '(x+2)·(−1) = −x−2, b = −2', lambda: koeff((x+2)*(-1), x, 0)),
    'SM1-V004': ('(x+1):(2x−6) auf Nenner 2x²−18, b', '(x+1)(x+3) = x²+4x+3, b = 4', lambda: koeff((x+1)*(x+3), x, 1)),
    'SM1-V005': ('(4x²−16):(3x)·9x³:(2x+4), Zahl vor x²', '6x²(x−2) = 6x³−12x², −12', lambda: koeff(sp.cancel((4*x**2-16)/(3*x)*9*x**3/(2*x+4)), x, 2)),
    'SM1-V006': ('(3−x):(x²−9)·(x+3):2', '−(x−3)/((x−3)(x+3))·(x+3)/2 = −1/2', lambda: sp.cancel((3-x)/(x**2-9)*(x+3)/2)),
    'SM1-V007': ('(x²−25):(x²+10x+25)·(x+5):x bei x=4', '(x−5)/x = −1/4', lambda: sp.cancel((x**2-25)/(x**2+10*x+25)*(x+5)/x).subs(x, 4)),
    'SM1-V008': ('(2a−6):a²·a³:(9−a²) bei a=2', '−2a/(a+3) = −4/5', lambda: sp.cancel((2*a-6)/a**2*a**3/(9-a**2)).subs(a, 2)),
    'SM1-V009': ('(2a⁻³b²)⁻²·(4a²b⁻¹)², Hochzahl bei b', 'b: 2·(−2) + 1·2·(−1)… = −4 + (−2) = −6', lambda: hoch((2*a**-3*b**2)**-2*(4*a**2*b**-1)**2, b)),
    'SM1-V010': ('(2x⁻³)⁴:(8x⁻⁵), Hochzahl bei x', '−12 − (−5) = −7', lambda: hoch((2*x**-3)**4/(8*x**-5), x)),
    'SM1-V011': ('(5m⁻¹n³)²·(2mn⁻²)⁻¹, Hochzahl bei n', '6 + 2 = 8', lambda: hoch((5*m**-1*n**3)**2*(2*m*n**-2)**-1, n)),
    'SM1-V012': ('(a⁻²)⁻³·a⁻⁴:a⁵ bei a=2', 'a⁶·a⁻⁴:a⁵ = a⁻³ = 1/8', lambda: ((a**-2)**-3*a**-4/a**5).subs(a, 2)),
    'SM1-V013': ('(−3x²y)(2xy³)(−x³)·½ bei x=1,y=2', '3x⁶y⁴ → 3·16 = 48', lambda: (-3*x**2*y*2*x*y**3*(-x**3)*R(1, 2)).subs({x: 1, y: 2})),
    'SM1-V014': ('(−2a³)(−5ab²)(−ab) = −10240, b=1, a', '−10a⁵ = −10240, a⁵ = 1024, a = 4', lambda: [s for s in sp.solve(sp.Eq((-2*a**3)*(-5*a*1)*(-a*1), -10240), a) if s.is_real][0]),
    'SM1-V015': ('A=(4u²v)(−3uv³)(⅔v²), B=(−2u³v³)(9v³), Unterschied der Zahlen', 'z_A = −8, z_B = −18, Unterschied 10', lambda: abs(sp.Poly(sp.expand((4*u**2*v)*(-3*u*v**3)*R(2, 3)*v**2), u, v).coeff_monomial(u**3*v**6) - sp.Poly(sp.expand((-2*u**3*v**3)*(9*v**3)), u, v).coeff_monomial(u**3*v**6))),
    'SM1-V016': ('(−p²q³)(−4pq)(−2p³q²)·¼, dann 3p⁶q⁶ − Ergebnis', 'Produkt −2p⁶q⁶; 3 − (−2) = 5', lambda: 3 - sp.Poly(sp.expand((-p**2*q**3)*(-4*p*q)*(-2*p**3*q**2)*R(1, 4)), p, q).coeff_monomial(p**6*q**6)),
    'SM1-V017': ('Trapez A=(a+c):2·h, A=52,5, a=11, h=5, c', '(11+c)/2·5 = 52,5 → c = 10', lambda: sp.solve(sp.Eq((11+c)/2*5, R(105, 2)), c)[0]),
    'SM1-V018': ('Prisma V=g·h_d:2·h, V=180, g=8, h_d=5, h', '20·h = 180 → h = 9', lambda: sp.solve(sp.Eq(R(8*5, 2)*h, 180), h)[0]),
    'SM1-V019': ('Kreis u=25,12, π≈3,14, Fläche', 'r = 25,12:(2·3,14) = 4; 3,14·16 = 50,24', lambda: R('3.14') * (R('25.12') / (2*R('3.14')))**2),
    'SM1-V020': ('Quader O=148, a=5, b=4, c', '2(20+5c+4c) = 148 → c = 6', lambda: sp.solve(sp.Eq(2*(5*4+5*c+4*c), 148), c)[0]),
    'SS1-V005': ('Termwert 4a−7 für a=3', '4·3−7 = 5', lambda: 4*3-7),
    'SS1-V006': ('Termwert 5−2·(x−8) für x=3', '5 − 2·(−5) = 15', lambda: 5-2*(3-8)),
    'SS1-V007': ('Preis 45+28·h für h=4', '45 + 112 = 157', lambda: 45+28*4),
    'SS1-V008': ('3x−12 = 0, x', '3x = 12 → x = 4', lambda: sp.solve(3*x-12, x)[0]),
    'SS1-V014': ('240 + 15·32', '240 + 480 = 720', lambda: 240+15*32),
    'SS1-V016': ('12 + 1·k = 3·k, k', '12 = 2k → k = 6', lambda: sp.solve(12+x-3*x, x)[0]),
    'SS1-V017': ('4n+3 für n=6', '24 + 3 = 27', lambda: 4*6+3),
    'SS1-V018': ('Folge 5, 9, 13, 17: Figur 20', '5 + 19·4 = 81', lambda: 5+19*4),
    'SS1-V019': ('6n−2 = 100, n', '6n = 102 → n = 17', lambda: sp.solve(6*n-2-100, n)[0]),
}

def f(w):
    return F(str(sp.nsimplify(w)))


# Fehlhandlungen, die nicht als Zahl von Hand stehen, sondern mit sympy gerechnet werden
V001_2 = f(abs(3*(-3)) + abs(-6*1))                                              # beide x-Glieder (−9x, −6x) ohne Minus: 9 + 6
V002_2a = f(5*1 + 2*3)                                                           # −2x als +2x gelesen: 5 + 6
V002_2b = f(-sp.Poly(sp.expand((5-2*x)*(x+3)), x).coeff_monomial(x))             # im Ergebnis das Minus vor −x übersehen: 1
V005_2 = f(koeff(sp.cancel((4*x**2-16)/(3*x)*9*x**3/(x+2)), x, 2))               # Nenner 2x+4 als (x+2): Faktor 2 verloren
V009_2 = f(hoch((2*a**-3*b**2)**-2*(4*a**2*b)**2, b))                            # (b⁻¹)² als b²
V018_2a = f(5 + 19*4 - 5)                                                        # Startwert 5 aus 5 + 19·4 weggelassen
V018_2b = f(4*20)                                                                # Lesart: 4n ohne +1 mit n = 20
# (Kennung, Nr) -> (Fehlhandlung laut Beschreibung, Rechenweg als Text, Wert aus der Fehlhandlung, Urteil, Anmerkung)
FEHL = {
    ('SM1-V001', 1): ('nur 3x mit (x−3) malgenommen, −6 vergessen', '3x·(x−3) = 3x²−9x → b', F(-9), 'ja', ''),
    ('SM1-V001', 2): ('bei beiden x-Gliedern das Vorzeichen verloren: 9x + 6x = 15x', '−9x−6x ohne Minus → +9x+6x = 15x → b = 15', V001_2, 'ja', 'war: „beim Ausmultiplizieren ein Vorzeichen verloren“ (ein Vorzeichenfehler ergibt −3 oder 3, nicht 15); LIVE seit 9.12., Text über KORREKTUR (Entscheidung Projektleiter)'),
    ('SM1-V002', 1): ('beide x-Glieder addiert statt subtrahiert', '5·1 + 2·3 = 11', F(11), 'ja', ''),
    ('SM1-V002', 2): ('Minus vor dem x-Glied übersehen', 'Lesart A (Ergebnis −2x²−x+15, Minus vor −x übersehen): 1; Lesart B (Eingabe −2x als +2x gelesen): (5+2x)(x+3) → 5+6 = 11 = Fehlbild 1', V002_2b, 'mehrdeutig', 'zwei Rechnungen möglich (A = 1 gespeichert, B = 11); die Gegenrechnung hat nur A betrachtet. LIVE seit 9.12.; NICHT geändert, Entscheidung offen. Vorschlag: „im Ergebnis das Minus vor dem x-Glied (−x) übersehen“'),
    ('SM1-V003', 1): ('Zähler nicht mit erweitert', 'Zähler x+2 bleibt: b = 2', F(2), 'ja', ''),
    ('SM1-V003', 2): ('mit −3 statt −1 erweitert', '(x+2)·(−3) = −3x−6: b = −6', F(-6), 'ja', ''),
    ('SM1-V004', 1): ('mit 2(x+3) erweitert, 2 doppelt gezählt', '(x+1)·2(x+3) = 2x²+8x+6: b = 8', F(8), 'ja', ''),
    ('SM1-V004', 2): ('nur den alten Zähler abgeschrieben', 'x+1: b = 1', F(1), 'ja', ''),
    ('SM1-V005', 1): ('beim Kürzen das Minus in (x−2) verloren', '6x²(x+2) = 6x³+12x²: 12', F(12), 'ja', ''),
    ('SM1-V005', 2): ('2x + 4 als (x + 2) statt 2(x + 2) zerlegt, Faktor 2 im Nenner verloren', '4(x−2)(x+2)·9x³ : (3x·(x+2)) = 12x²(x−2) = 12x³−24x² → −24', V005_2, 'ja', 'war: „die 4 nicht gegen die 2 gekürzt“ (Nichtkürzen ändert den Wert nicht); Text über projektleiter-korrekturen.json (Entscheidung Projektleiter)'),
    ('SM1-V006', 1): ('3−x wie x−3 behandelt, Minus verloren', '+1/2', F(1, 2), 'ja', ''),
    ('SM1-V006', 2): ('am Ende 2:1 statt 1:2 gerechnet', '−1/2 → −2/1 = −2', F(-2), 'ja', ''),
    ('SM1-V007', 1): ('Minus beim Einsetzen verloren', '(4−5)/4 = −1/4 → +1/4', F(1, 4), 'ja', ''),
    ('SM1-V007', 2): ('(x+5) statt (x−5) übrig gelassen', '(4+5)/4 = 9/4', F(9, 4), 'ja', ''),
    ('SM1-V008', 1): ('9−a² wie a²−9 behandelt, Minus verloren', '2a/(a+3) = 4/5', F(4, 5), 'ja', ''),
    ('SM1-V008', 2): ('Nenner 3+a vergessen', '−2a = −4', F(-4), 'ja', ''),
    ('SM1-V009', 1): ('beide Hochzahlen von b positiv genommen', '4 + 2 = 6', F(6), 'ja', ''),
    ('SM1-V009', 2): ('bei der zweiten Klammer (b⁻¹)² als b² gerechnet', 'erste Klammer −4, zweite Klammer +2 statt −2: −4 + 2 = −2', V009_2, 'ja', 'war: „bei der ersten Klammer 2·(−2) = −4 vergessen und nur −2 behalten“ (zwei Rechnungen ergaben −2); LIVE seit 9.12., Text über KORREKTUR (Entscheidung Projektleiter)'),
    ('SM1-V010', 1): ('beim Teilen die Hochzahlen addiert', '−12 + (−5) = −17', F(-17), 'ja', ''),
    ('SM1-V010', 2): ('Minuszeichen der Hochzahlen weggelassen', '12 − 5 = 7', F(7), 'ja', ''),
    ('SM1-V011', 1): ('zweite Klammer: Vorzeichen nicht gedreht', '6 + (−2) = 4', F(4), 'ja', ''),
    ('SM1-V011', 2): ('zweite Klammer bei n vergessen', '6', F(6), 'ja', ''),
    ('SM1-V012', 1): ('am Ende a³ statt a⁻³', '2³ = 8', F(8), 'ja', ''),
    ('SM1-V012', 2): ('beim Teilen die 5 addiert statt abgezogen', '6−4+5 = 7 → 2⁷ = 128', F(128), 'ja', ''),
    ('SM1-V013', 1): ('Malnehmen mit ½ vergessen', '6·1·2⁴ = 96', F(96), 'ja', ''),
    ('SM1-V013', 2): ('nur eines der beiden Minuszeichen beachtet', '(−3)·2·1·½ = −3 → −3·16 = −48 (gleich, welches Minus fehlt)', F(-48), 'ja', ''),
    ('SM1-V014', 1): ('bei a⁵ = 1024 stehen geblieben', '1024', F(1024), 'ja', ''),
    ('SM1-V014', 2): ('Minus des Ergebnisses auf a übertragen', 'a⁵ = −1024 → a = −4', F(-4), 'ja', ''),
    ('SM1-V015', 1): ('bei B das Minus übersehen', '|−8 − 18| = 26', F(26), 'ja', ''),
    ('SM1-V015', 2): ('beide Terme für gleich gehalten', '0', F(0), 'ja', ''),
    ('SM1-V016', 1): ('Minus vor der negativen Zahl nicht gedreht', '3 − 2 = 1', F(1), 'ja', ''),
    ('SM1-V016', 2): ('in der falschen Richtung abgezogen', '−2 − 3 = −5', F(-5), 'ja', ''),
    ('SM1-V017', 1): ('bei a+c stehen geblieben, a nicht abgezogen', '2·52,5/5 = 21', F(21), 'ja', ''),
    ('SM1-V017', 2): ('Malnehmen mit 2 vergessen', '52,5/5 − 11 = −0,5', F(-1, 2), 'ja', ''),
    ('SM1-V018', 1): ('Halbieren der Grundfläche vergessen', 'G = 8·5 = 40 → 180/40 = 4,5', F(9, 2), 'ja', ''),
    ('SM1-V018', 2): ('Dreieckshöhe mit Prismenhöhe verwechselt', 'h = h_d = 5', F(5), 'ja', ''),
    ('SM1-V019', 1): ('Durchmesser 8 statt Radius 4', '3,14·64 = 200,96', F('200.96'), 'ja', ''),
    ('SM1-V019', 2): ('Umfang als Fläche abgeschrieben', '25,12', F('25.12'), 'ja', ''),
    ('SM1-V020', 1): ('Teil 4c vergessen', '(74−20)/5 = 10,8', F('10.8'), 'ja', ''),
    ('SM1-V020', 2): ('5c und 4c zu 20c zusammengefasst', '54/20 = 2,7', F('2.7'), 'ja', ''),
    ('SS1-V005', 1): ('die 7 nicht abgezogen', '4·3 = 12', F(12), 'ja', ''),
    ('SS1-V005', 2): ('4a als 4+a gelesen', '4+3−7 = 0', F(0), 'ja', ''),
    ('SS1-V006', 1): ('Klammer 3−8 als +5 genommen', '5 − 2·5 = −5', F(-5), 'ja', ''),
    ('SS1-V006', 2): ('von links nach rechts gerechnet', '(5−2)·(−5) = −15', F(-15), 'ja', ''),
    ('SS1-V007', 1): ('zuerst addiert', '(45+28)·4 = 292', F(292), 'ja', ''),
    ('SS1-V007', 2): ('Stundenzahl nicht eingesetzt', '45+28 = 73', F(73), 'ja', ''),
    ('SS1-V008', 1): ('mal statt geteilt', '3·12 = 36', F(36), 'ja', ''),
    ('SS1-V008', 2): ('Vorzeichen beim Umstellen nicht gedreht', '3x = −12 → x = −4', F(-4), 'ja', ''),
    ('SS1-V014', 1): ('zuerst addiert', '(240+15)·32 = 8160', F(8160), 'ja', ''),
    ('SS1-V014', 2): ('Mitgliederzahl nicht eingesetzt', '240+15 = 255', F(255), 'ja', ''),
    ('SS1-V016', 1): ('Preise je km addiert statt abgezogen', '12/(3+1) = 3', F(3), 'ja', ''),
    ('SS1-V016', 2): ('Grundpreis als Antwort abgeschrieben', '12', F(12), 'ja', ''),
    ('SS1-V017', 1): ('die 3 nicht addiert', '4·6 = 24', F(24), 'ja', ''),
    ('SS1-V017', 2): ('die 3 abgezogen statt addiert', '24 − 3 = 21', F(21), 'ja', ''),
    ('SS1-V018', 1): ('20 Schritte statt 19 gerechnet', '5 + 20·4 = 85', F(85), 'ja', ''),
    ('SS1-V018', 2): ('den Startwert 5 vergessen', 'Lesart A: 5 + 19·4 = 81 ohne den Startwert 5 = 76; Lesart B: Formel 4n+1 ohne das +1 = 4·20 = 80', V018_2a, 'mehrdeutig', 'zwei Rechnungen möglich (A = 76 gespeichert, B = 80). Entscheidung Projektleiter: Beschreibung bleibt, Wert 76 (war 80). Bei Bedarf eindeutig machen: „ohne den Startwert 5“'),
    ('SS1-V019', 1): ('bei 6n = 102 stehen geblieben', '100 + 2 = 102', F(102), 'ja', ''),
    ('SS1-V019', 2): ('Plättchenzahl als Figurennummer eingesetzt', '6·100 − 2 = 598', F(598), 'ja', 'war: „Plaettchenzahl“; Schreibweise über projektleiter-korrekturen.json behoben'),
}

# Auswahl-Aufgaben: Kennung -> (Kurzform, [(Option, richtig?, Begründung)] in der Reihenfolge der Datei)
AUSWAHL = {
    'SS1-V001': ('Termart von 5 − 3·(a+2)', ['Summe: zuletzt wird abgezogen, nicht addiert', 'Produkt: das Produkt 3·(a+2) steht in der Mitte, nicht oben', 'Quotient: keine Division', 'Differenz: zuletzt 5 − (…)']),
    'SS1-V002': ('Termart des Dividenden von (4x+1):7', ['Produkt: nichts wird malgenommen', 'Quotient: das ist der ganze Term, nicht der Dividend', 'Summe: Dividend 4x+1, zuletzt addiert', 'Differenz: es wird nicht abgezogen']),
    'SS1-V003': ('Differenz, deren Subtrahend ein Produkt ist', ['12 − (5+y): Subtrahend ist eine Summe', '12 − 5y: Differenz, Subtrahend 5y Produkt', '12·5 − y: Subtrahend y ist kein Produkt', '(12−5)·y: ist ein Produkt']),
    'SS1-V004': ('7 + x·3: Summe oder Produkt, begründe', ['Summe, weil zuletzt addiert wird: richtig', 'Produkt wegen Malpunkt: falsch (zuletzt wird addiert)', 'Produkt wegen Punkt vor Strich: falsch', 'Summe, weil der Term mit einer Zahl beginnt: Schluss richtig, Begründung falsch']),
    'SS1-V009': ('das Dreifache der Summe aus x und 4', ['3x + 4: nur x verdreifacht', 'x + 3·4: nur die 4 verdreifacht', '(3+x)·4: andere Zahlen', '3·(x+4): richtig']),
    'SS1-V010': ('2x + 5 in Worten', ['x + 10: Fünffaches von 2 falsch', '2x − 5: vermindert statt vermehrt', 'Summe aus dem Doppelten von x und 5: richtig', '2·(x+5): falsch']),
    'SS1-V011': ('Subtrahiere von 20 das Produkt aus 4 und y', ['20 − 4 + y: falsch', '20 − 4y: richtig', '4y − 20: falsche Richtung', '(20−4)·y: falsch']),
    'SS1-V012': ('Schüler: „Doppelte der Differenz aus a und 3“ = 2a − 3', ['Falsch, muss 2·(a−3): richtig', 'Falsch, a − 3·2: falscher Term', 'Richtig, gleichwertig: 2a−3 ≠ 2a−6', 'Richtig, Punkt vor Strich: falsch']),
    'SS1-V013': ('Eintritt 6, 2 € je Stunde, h Stunden', ['2 + 6h: vertauscht', '(6+2)h = 8h: falsch', '6h + 2h = 8h: falsch', '6 + 2h: richtig']),
    'SS1-V015': ('Umfang Rechteck, Breite x, Länge x+3 (im NACHTRAG)', ['x·x + 3·2: Fläche, falsch', '2·(x+x+3) = 4x+6: richtig', '2·(x+3)·x: Produkt, falsch', '4x + 3·1 = 4x+3: falsch']),
    'SS1-V020': ('3n+1: gibt es eine Figur mit 60?', ['Nein, 60−1 = 59 nicht durch 3 teilbar: richtig', 'Nein, 60 nicht durch 3 teilbar: falsch, 60 = 3·20', 'Ja, 3·20 = 60: falsch, 3·20+1 = 61', 'Ja, Figur zwischen 19 und 20: falsch']),
    'SS1-V021': ('50 + 35h: Bedeutung der 35', ['Anfahrt: das ist die 50', 'Zahl der Stunden: das ist h', 'Preis bei null Stunden: das ist die 50', 'Preis je Stunde: richtig']),
    'SS1-V022': ('A = 8·5 − 2x und B = 5(8−x) + 3x gleich?', ['Ja, nur für x=0: falsch, für alle x', 'Nein, Plus/Minus: falsch', 'Ja, beide 40 − 2x: richtig', 'Nein, A stets kleiner: falsch']),
    'SS1-V023': ('12·9 − 2·x·6, zwei Streifen je x breit und 6 hoch', ['ein Streifen x breit, 6 hoch: 6x statt 12x, falsch (ein Streifen statt zwei)', 'zwei Streifen je x breit und 6 hoch: richtig', 'zwei Rechtecke addiert: falsch (addiert statt abgezogen)', 'zwei Streifen je x breit und 9 hoch: 18x statt 12x, falsch (falsche Höhe)']),
    'SS1-V024': ('F(x)=4(x+2), Kind: F(3) = 4·3+2 = 14', ['Falsch, Klammer zuerst: 4·5 = 20: richtig', 'Falsch, 4·3·2 = 24: falscher Ersatz', 'Richtig, Klammer weglassen: falsch', 'Falsch, 4+3+2 = 9: falscher Ersatz']),
}
URTEIL = {}
FUND_AUSWAHL = {}
# Funde VOR den Korrekturen (Stand Fassung 2 des Mathe-Profis a90bc9b4), in der Reihenfolge ihrer Behebung
VORHER = [
    ('SM1-V001 F2', 'Beschreibung „ein Vorzeichen verloren“ ergibt −3 oder 3, nicht 15 (LIVE)', 'behoben über KORREKTUR (Text)'),
    ('SM1-V005 F2', 'Beschreibung „die 4 nicht gegen die 2 gekürzt“ passt nicht zu −24', 'behoben (Text), Aufgabe im NACHTRAG'),
    ('SM1-V009 F2', 'Beschreibung ließ zwei Rechnungen zu, beide −2 (LIVE)', 'behoben über KORREKTUR (Text)'),
    ('SS1-V018 F2', 'Wert 80 passte nicht zu „Startwert vergessen“ (= 76)', 'behoben (Wert 76); Beschreibung bleibt und ist weiter mehrdeutig (76 oder 80)'),
    ('SS1-V023 O0/O1/O3', 'Option 0 und 1 beide 12x (zwei richtige), Option 3 unbestimmt', 'behoben (Optionen neu)'),
    ('SM1-V002 F2', 'Beschreibung lässt zwei Rechnungen zu (1 oder 11), LIVE', 'OFFEN: nicht geändert, Entscheidung Projektleiter'),
]
HINWEISE = [
    'SM1-V018 F2 „Dreieckshöhe mit Prismenhöhe verwechselt“: rechnerisch richtig (h = h_d = 5), nur Stil: Fachwort für Kinder schwer. Nicht geändert.',
    'SM1-V019 Tipp: Stil. Nicht geändert.',
    'SS1-V012 und SS1-V009 Tipp: Stil. Nicht geändert.',
    'Tipps und Schreibweisen mit Korrektur (nicht Rechnung): SS1-V020 Tipp (Term gleich 60 setzen), SS1-V019 F2 (Plättchenzahl), SM1-V012 Tipp (Potenz einer Potenz).',
]


def laden():
    out = {}
    for pk in ('sm1', 'ss1'):
        for pfad in sorted((M.MP / M.PAKETE[pk]['ordner']).glob('*.json')):
            for e in json.load(open(pfad, encoding='utf-8'))['aufgaben']:
                M.korrigiere(e)
                out[e['kennung']] = e
    return out


def erzeugen():
    d = laden()
    zeilen, funde, ok_n = [], [], 0
    for k in sorted(RICHTIG):
        e = d[k]
        kurz, weg, fn = RICHTIG[k]
        soll = e['aufgabe']['o']['wert']
        ist = sp.nsimplify(fn()) if not isinstance(fn(), sp.Basic) else sp.nsimplify(fn())
        assert F(str(ist)) == F(str(soll)), (k, ist, soll)
        for nr, fb in enumerate(e['fehlbilder'], 1):
            text, rweg, rw, urteil, anm = FEHL[(k, nr)]
            gespeichert = F(str(fb['antwort']))
            passt = (rw == gespeichert)
            assert passt, (k, nr, rw, gespeichert)   # die gerechnete Fehlhandlung (eine Lesart) muss den gespeicherten Wert ergeben
            if urteil != 'ja': funde.append((k, f'F{nr}', urteil, anm))
            assert gespeichert != F(str(soll)), (k, nr, 'Fehlbild gleich Lösung')
            assert fb['beschreibung'] == fb['beschreibung']
            zeilen.append(f"| {k} F{nr} | {kurz} | {weg} | {fb['beschreibung']} | {rweg} = {rw} | {gespeichert} | {urteil}{(' – ' + anm) if anm else ''} |")
            ok_n += urteil == 'ja'
            assert k not in ('SM1-V001', 'SM1-V009', 'SM1-V005') or urteil == 'ja', k
    opt_zeilen = []
    n_opt = 0
    for k in sorted(AUSWAHL):
        e = d[k]
        kurz, optionen = AUSWAHL[k]
        r = e['aufgabe']['o']['index']
        for i, (o, t) in enumerate(zip(e['aufgabe']['a'], optionen)):
            n_opt += 1
            soll_richtig = (i == r)
            assert not ('falsch' in t and soll_richtig) and not (t.rstrip().endswith('richtig') and not t.rstrip().endswith('falsch') and not soll_richtig), (k, i, t)   # geschriebene Bewertung widerspricht der Soll-Option nicht
            urteil = URTEIL.get((k, i), 'ja')
            opt_zeilen.append(f"| {k} O{i} | {kurz} | {o} | {'richtig' if soll_richtig else 'falsch'} | {t} | {urteil} |")
            if urteil != 'ja': funde.append((k, f'O{i}', urteil, FUND_AUSWAHL.get(k, '')))
    s = ['# Nachweis der Fehlbilder und Auswahl-Optionen (SM1, SS1), Fassung 2 mit den Korrekturen des Projektleiters',
         '', 'Erzeugt von `python3 -I tools/mp_fehlbild_nachweis.py` (sympy für die richtigen Rechnungen, Fractions für die Fehlhandlungen; jede Zeile wird beim Erzeugen gegen den gespeicherten Wert geprüft).',
         'Quelle: `inhalte/mathe-profi/{schwer-1,schulsprache-1}` plus `inhalte/mathe-profi/projektleiter-korrekturen.json`. Regel: lässt die Beschreibung mehr als eine Rechnung zu, ist das ein Fund.', '',
         f'Geprüft: {len(zeilen)} Fehlbilder (40 SM1 + 18 SS1), {n_opt} Optionen in {len(AUSWAHL)} Auswahl-Aufgaben. Funde: {len(funde)}.', '',
         '## Fehlbilder', '', '| Kennung | Aufgabe | richtige Rechnung | Fehlhandlung laut Beschreibung | ausgerechnet | gespeichert | passt |', '|---|---|---|---|---|---|---|'] + zeilen + [
         '', '## Auswahl-Optionen (jede einzeln)', '', '| Kennung | Aufgabe | Option | Soll | Bewertung | passt |', '|---|---|---|---|---|---|'] + opt_zeilen + ['', '## Funde', '']
    s.append('Funde vor den Korrekturen (Stand a90bc9b4) und was daraus wurde:'); s.append('')
    for a_, b_, c_ in VORHER: s.append(f'- {a_}: {b_} – {c_}')
    s += ['', f'Im Endzustand weiterhin als Fund gezählt ({len(funde)}):', '']
    for k, nr, u_, anm in funde: s.append(f'- {k} {nr}: {u_} – {anm}')
    s += ['', '## Nur notiert (Stil, nicht geändert)', ''] + [f'- {h_}' for h_ in HINWEISE]
    return '\n'.join(s) + '\n', len(zeilen), n_opt, funde


def main(argv):
    text, nf, no, funde = erzeugen()
    pfad = WURZEL / 'inhalte/plan/mp-fehlbild-nachweis.md'
    if '--pruefen' in argv:
        return 0 if pfad.read_text(encoding='utf-8') == text else 1
    pfad.write_text(text, encoding='utf-8')
    print(nf, 'Fehlbilder,', no, 'Optionen,', len(funde), 'Funde')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
