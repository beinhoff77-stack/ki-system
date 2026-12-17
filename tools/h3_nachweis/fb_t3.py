#!/usr/bin/env python3
"""H3-Lücken Tranche 3/4: Fehlbilder der Übungen der neuen Etappen. Quelle der Wahrheit: SPEC unten.
SPEC[Einheit][Etappe][Platz] = Liste von Fehlbildern:
  Z(a, c, h, t)     Zahl-Aufgabe: Antwort a, c = von Hand hingeschriebene Rechnung (Rechner B), h = Fehlhandlung als Formel über die Zahlen n[0], n[1], … des AUFGABENTEXTES (Rechner A), t = Hinweis fürs Kind
  L(l, a, c, h, t)  Lücken-Aufgabe: wie Z, für Lücke l (1-basiert); gewertet wird nur die erste falsche Lücke
  I(i, a, t)        Auswahl-Aufgabe: Index i der falschen Option, a = ihr Wortlaut (wird gegen die Aufgabe geprüft)
Alle Texte sind Prüfaufträge oder Möglichkeiten („Prüfe …“, „Kann es sein, dass …“), nie gesicherte Diagnosen.
Nachweis: tools/h3_nachweis/nw_fb_t3.py. Aufruf: python3 -I tools/h3_nachweis/fb_t3.py   schreibt inhalte/plan/h3-luecken-t3-fehlbilder.json"""
import json, sys
from decimal import Decimal
from pathlib import Path
W = Path(__file__).resolve().parent.parent.parent


def L(l, a, c, h, t): return {'l': l, 'a': a, 'c': c, 'h': h, 't': t}
def I(i, a, t): return {'i': i, 'a': a, 't': t}
def Z(a, c, h, t): return {'a': a, 'c': c, 'h': h, 't': t}


NURW = 'Kann es sein, dass du nur die Wurzel gezogen hast? Die Klammer ist ± die Wurzel; zu x fehlt noch ein Schritt.'
VZK = 'Kann es sein, dass du das Vorzeichen in der Klammer übersehen hast? Prüfe, für welches x die Klammer 0 wird.'
OHNEW = 'Kann es sein, dass du die Wurzel nicht gezogen hast? Die Klammer ist ± die Wurzel aus der rechten Seite.'
OHNET = 'Kann es sein, dass du nicht durch die Zahl vor der Klammer geteilt hast? Erst muss die Klammer² allein stehen.'
HALB = 'Kann es sein, dass du die Zahl halbiert hast? Gesucht ist die Zahl, die mit sich selbst malgenommen diese Zahl ergibt.'
NEGL = 'Kann es sein, dass du die negative Lösung angegeben hast? Gefragt ist die positive.'
POSL = 'Kann es sein, dass du die positive Lösung angegeben hast? Gefragt ist die negative.'
QUAD = 'Kann es sein, dass du quadriert statt die Wurzel gezogen hast? Gesucht ist die Zahl, deren Quadrat die rechte Seite ist.'
EINED = 'Kann es sein, dass du auf eine Dezimale gerundet hast? Gefragt sind zwei Dezimalen.'
OHNEV = 'Kann es sein, dass du nicht durch die Zahl vor x² geteilt hast? Erst muss x² allein stehen.'
GEGEN = 'Kann es sein, dass du die Zahl ohne x auf die falsche Art weggebracht hast? Prüfe die Gegenrechnung.'
XQ = 'Kann es sein, dass du x² angegeben hast? Zieh noch die Wurzel.'
KLEIN = 'Kann es sein, dass du die kleinere Lösung angegeben hast? Gefragt ist die größere.'
GERW = 'Kann es sein, dass du den gerundeten Wert gewählt hast? Gefragt ist die exakte Lösung.'


def kl_minus(p, q, w):   # (x − p)² = q, w = Wurzel aus q
    return [L(1, -w, f'-{w}', '-sqrt(n[1])', NURW), L(1, -p - w, f'-{p} - {w}', '-n[0] - sqrt(n[1])', VZK), L(1, p - q, f'{p} - {q}', 'n[0] - n[1]', OHNEW)]


def kl_plus(p, q, w):    # (x + p)² = q
    return [L(1, -w, f'-{w}', '-sqrt(n[1])', NURW), L(1, p - w, f'{p} - {w}', 'n[0] - sqrt(n[1])', VZK), L(1, -p - q, f'-{p} - {q}', '-n[0] - n[1]', OHNEW)]


SPEC = {'25': {
 'klammer': {
    73: kl_minus(9, 64, 8), 74: kl_minus(6, 49, 7), 81: kl_plus(6, 4, 2), 82: kl_plus(8, 25, 5),
    89: [I(2, 'L = {−6; 4}', 'Kann es sein, dass du die Wurzel aus 25 gezogen hast? Prüfe das Vorzeichen der rechten Seite.'),
         I(1, 'L = {−5; 5}', 'Prüfe das Vorzeichen der rechten Seite: Kann ein Quadrat diesen Wert haben?'),
         I(0, 'L = {−1}', 'Kann es sein, dass du die rechte Seite wie 0 behandelt hast? Prüfe, ob ein Quadrat negativ sein kann.')],
    398: [I(0, 'x − 2 = 9 oder x − 2 = −9', OHNEW),
          I(2, 'x = 3 oder x = −3', 'Kann es sein, dass du die Klammer weggelassen hast? Die Wurzel gehört zur ganzen Klammer, nicht zu x allein.'),
          I(3, 'x − 2 = 3 oder x + 2 = 3', 'Prüfe: Beim Wurzelziehen bleibt die Klammer gleich, nur die rechte Seite wird + oder −.')],
    86: [L(1, 1, '7 - 6', 'n[1] - sqrt(n[3] + n[2])', OHNET), L(1, -3, '-3', '-sqrt((n[3] + n[2]) / n[0])', NURW), L(1, -10, '-7 - 3', '-n[1] - sqrt((n[3] + n[2]) / n[0])', VZK)],
    87: [L(1, -3, '-3', '-sqrt((n[3] + n[2]) / n[0])', NURW), L(1, -1, '2 - 3', 'n[1] - sqrt((n[3] + n[2]) / n[0])', VZK)],
    88: [L(1, -9, '-9', '-sqrt((n[3] - n[2]) / n[0])', NURW), L(1, -11, '-2 - 9', '-n[1] - sqrt((n[3] - n[2]) / n[0])', VZK)],
    90: [L(1, -1, '-1', '-sqrt((n[3] + n[2]) / n[0])', NURW), L(1, 2, '3 - 1', 'n[1] - sqrt((n[3] + n[2]) / n[0])', VZK)],
    351: [L(1, -5, '-5', '-sqrt(n[2])', 'Kann es sein, dass du nur die Wurzel aus der rechten Seite gezogen hast? Links steht ein Binom, schreibe es als Klammer².'),
          L(1, -8, '-3 - 5', '-n[0] / 2 - sqrt(n[2])', VZK)],
    399: [Z(5, '5', 'sqrt(n[2])', 'Kann es sein, dass du die neue Seitenlänge angegeben hast? Gefragt ist die Seite vorher.'),
          Z(4, '5 - 1', 'sqrt(n[2]) - n[0]', 'Kann es sein, dass du nur 1 m abgezogen hast? Die Seite wächst an beiden Enden, zusammen um 2 m.'),
          Z(23, '25 - 2', 'n[2] - n[1]', 'Kann es sein, dass du die Wurzel nicht gezogen hast? 25 m² ist ein Flächeninhalt, keine Seitenlänge.')],
    85: [I(3, 'Richtig, das ist die einzige Lösung.', 'Prüfe: Welche Zahlen ergeben zum Quadrat 4? Es gibt zwei.'),
         I(1, 'Falsch: Richtig ist nur x = 4.', 'Prüfe die gezeigte Lösung durch Einsetzen. Ist sie wirklich falsch, oder fehlt nur etwas?'),
         I(0, 'Falsch: x = −4.', 'Prüfe die gezeigte Lösung durch Einsetzen. Ist sie wirklich falsch, oder fehlt nur etwas?')],
    352: [L(1, 16, '4 * 4', 'n[0] ** 2', 'Kann es sein, dass du q aus der Zahl in der Klammer berechnet hast? Prüfe, wann ± Wurzel nur einen Wert ergibt.'),
          L(1, 4, '4', 'n[0]', 'Kann es sein, dass du q und x verwechselt hast? q ist die rechte Seite der Gleichung.'),
          L(2, -4, '-4', '-n[0]', VZK)],
    400: [I(2, 'Ja, beide haben x = 7 und x = −1.', 'Prüfe x = −1 in der zweiten Gleichung durch Einsetzen.'),
          I(1, 'Ja, beide haben x = 7.', 'Prüfe: Welche Zahlen ergeben zum Quadrat 16? Die Klammer kann zwei Werte haben.'),
          I(0, 'Nein, die zweite hat keine Lösung.', 'Prüfe die zweite Gleichung: Sie lässt sich in einem Schritt nach x auflösen.')],
    401: [Z(2, '2', 'sqrt(n[0] / n[1])', 'Kann es sein, dass du nur den Wert der Klammer angegeben hast? Zu t fehlt noch ein Schritt.'),
          Z(-1, '1 - 2', 'n[2] - sqrt(n[0] / n[1])', 'Kann es sein, dass du die andere Lösung gewählt hast? Prüfe, ob eine Zeit vor dem Wurf passt.'),
          Z(5, '1 + 4', 'n[2] + n[0] / n[1]', 'Kann es sein, dass du die Wurzel nicht gezogen hast? Erst ist die Klammer² bekannt, noch nicht die Klammer.')],
    402: [Z(4, '4', 'sqrt(n[1])', 'Kann es sein, dass du nur den Abstand vom Scheitel zu einem Schnittpunkt angegeben hast? Gefragt ist der Abstand beider.'),
          Z(6, '7 - 1', '(n[0] + sqrt(n[1])) - (sqrt(n[1]) - n[0])', 'Kann es sein, dass du bei der kleineren Lösung das Vorzeichen verloren hast? Prüfe beide Schnittstellen.'),
          Z(16, '16', 'n[1]', 'Kann es sein, dass du die Wurzel nicht gezogen hast? Gefragt ist der Abstand der beiden Schnittstellen.')],
    403: [Z(3, '3', 'sqrt(n[0])', 'Kann es sein, dass du nur die Wurzel aus 9 angegeben hast? d liegt in der Mitte zwischen den beiden Lösungen.'),
          Z(8, '1 + 7', 'n[1] + n[2]', 'Kann es sein, dass du die Lösungen nur addiert hast? d liegt genau in der Mitte.'),
          Z(6, '7 - 1', 'n[2] - n[1]', 'Kann es sein, dass du den Abstand der Lösungen angegeben hast? d liegt genau in der Mitte.')],
    404: [I(3, 'für q < −2', 'Kann es sein, dass du die Zahl aus der Klammer benutzt hast? Entscheidend ist nur, ob ein Quadrat diesen Wert haben kann.'),
          I(2, 'für q = 0', 'Prüfe q = 0: Dann muss die Klammer 0 sein. Gibt es dafür ein x?'),
          I(1, 'für q > 0', 'Prüfe ein Beispiel, etwa q = 9: Gibt es Zahlen, deren Quadrat 9 ist?')],
    405: [L(1, -7, '-7', '-sqrt(n[1])', NURW), L(1, -3, '4 - 7', 'n[0] - sqrt(n[1])', VZK),
          L(3, -5, '-5', '-sqrt(n[4] / n[2])', 'Kann es sein, dass du in b) nur die Wurzel gezogen hast? Die Klammer ist ± die Wurzel; zu x fehlt noch ein Schritt.'),
          L(3, -24, '1 - 25', 'n[3] - n[4] / n[2]', 'Kann es sein, dass du in b) die Wurzel nicht gezogen hast? Die Klammer ist ± die Wurzel aus der rechten Seite.')]},
 'gerundet': {
    55: [Z(47, '94 / 2', 'n[0] / 2', HALB), Z(-9.7, '-9.7', '-rnd(sqrt(n[0]), 1)', NEGL), Z(8836, '94 * 94', 'n[0] ** 2', QUAD)],
    56: [Z(17, '34 / 2', 'n[0] / 2', HALB), Z(-5.8, '-5.8', '-rnd(sqrt(n[0]), 1)', NEGL), Z(1156, '34 * 34', 'n[0] ** 2', QUAD)],
    69: [I(3, '15,36', GERW), I(2, '118', HALB), I(0, '236²', QUAD)],
    71: [I(1, '13,11', GERW), I(2, '86', HALB), I(3, '172²', QUAD)],
    61: [Z(11.36, '11.36', 'rnd(sqrt(n[0]), 2)', POSL), Z(-64.5, '-129 / 2', '-n[0] / 2', HALB), Z(-11.4, '-11.4', '-rnd(sqrt(n[0]), 1)', EINED)],
    62: [Z(15.26, '15.26', 'rnd(sqrt(n[0]), 2)', POSL), Z(-116.5, '-233 / 2', '-n[0] / 2', HALB), Z(-15.3, '-15.3', '-rnd(sqrt(n[0]), 1)', EINED)],
    63: [Z(33.35, 'rnd(sqrt(1112), 2)', 'rnd(sqrt(n[2] + n[1]), 2)', OHNEV), Z(16.45, 'rnd(sqrt(1082 / 4), 2)', 'rnd(sqrt((n[2] - n[1]) / n[0]), 2)', GEGEN), Z(278, '1112 / 4', '(n[2] + n[1]) / n[0]', XQ)],
    64: [Z(36.26, 'rnd(sqrt(1315), 2)', 'rnd(sqrt(n[2] - n[1]), 2)', OHNEV), Z(16.34, 'rnd(sqrt(1335 / 5), 2)', 'rnd(sqrt((n[2] + n[1]) / n[0]), 2)', GEGEN), Z(263, '1315 / 5', '(n[2] - n[1]) / n[0]', XQ)],
    347: [Z(90, '6 * 15', 'n[0] * n[1]', 'Kann es sein, dass du den Flächeninhalt angegeben hast? Gesucht ist die Seitenlänge des Quadrats.'),
          Z(45, '90 / 2', 'n[0] * n[1] / 2', 'Kann es sein, dass du den Flächeninhalt halbiert hast? Gesucht ist die Zahl, die mit sich selbst malgenommen ihn ergibt.'),
          Z(10.5, '21 / 2', '(n[0] + n[1]) / 2', 'Kann es sein, dass du den Mittelwert der Seiten genommen hast? Gleich sein soll der Flächeninhalt.')],
    350: [I(2, 'zwischen 15,0 und 15,1', 'Kann es sein, dass du 30 halbiert hast? Prüfe durch Quadrieren der Grenzen.'),
          I(1, 'zwischen 5,5 und 5,6', 'Prüfe durch Quadrieren: Liegt 5,5² unter oder über 30?'),
          I(0, 'zwischen 5,0 und 5,1', 'Prüfe durch Quadrieren: Wie weit ist 5,1² von 30 entfernt?')],
    391: [Z(9.9856, '3.16 * 3.16', 'n[0] ** 2', 'Kann es sein, dass du 3,16² nicht gerundet hast? c ist eine ganze Zahl.'),
          Z(9, '9', 'ab(n[0] ** 2)', 'Kann es sein, dass du abgerundet hast? Prüfe, ob die Wurzel aus deiner Zahl gerundet 3,16 ergibt.'),
          Z(6.32, '3.16 * 2', 'n[0] * 2', 'Kann es sein, dass du 3,16 verdoppelt hast? c ist das Quadrat der Lösung.')],
    67: [Z(11.1, 'rnd(sqrt(102), 2) + 1', 'rnd(sqrt(n[1]) + n[0], 2)', 'Kann es sein, dass du 1 addiert statt abgezogen hast? Prüfe, wie du x + 1 nach x auflöst.'),
         Z(-11.1, '-1 - rnd(sqrt(102), 2)', 'rnd(-n[0] - sqrt(n[1]), 2)', KLEIN), Z(10.1, 'rnd(sqrt(102), 2)', 'rnd(sqrt(n[1]), 2)', NURW)],
    68: [Z(22.11, 'rnd(sqrt(328), 2) + 4', 'rnd(sqrt(n[1]) + n[0], 2)', 'Kann es sein, dass du 4 addiert statt abgezogen hast? Prüfe, wie du x + 4 nach x auflöst.'),
         Z(-22.11, '-4 - rnd(sqrt(328), 2)', 'rnd(-n[0] - sqrt(n[1]), 2)', KLEIN), Z(18.11, 'rnd(sqrt(328), 2)', 'rnd(sqrt(n[1]), 2)', NURW)],
    348: [Z(31.83, 'rnd(100 / 3.14159265358979, 2)', 'rnd(n[0] ** 2 / pi, 2)', 'Kann es sein, dass du r² angegeben hast? Zieh noch die Wurzel.'),
          Z(10, '10', 'n[0]', 'Kann es sein, dass du die Seitenlänge übernommen hast? Gleich sein soll der Flächeninhalt, nicht die Breite.'),
          Z(5, '10 / 2', 'n[0] / 2', 'Kann es sein, dass du die halbe Seitenlänge genommen hast? Setze π · r² gleich dem Flächeninhalt des Quadrats.')],
    349: [I(1, 'Weil er sich verrechnet hat.', 'Prüfe selbst: 7,07 · 7,07. Stimmt die Rechnung der Probe?'),
          I(2, 'Weil x² = 50 keine Lösung hat.', 'Prüfe: Gibt es eine positive Zahl, deren Quadrat 50 ist? Denke an die Wurzel.'),
          I(3, 'Weil die richtige Lösung 25 ist.', 'Kann es sein, dass du 50 halbiert hast? Prüfe 25 · 25.')],
    392: [I(2, 'Richtig.', 'Prüfe die zweite Dezimale von 4,358: Ab welcher Ziffer wird aufgerundet?'),
          I(3, 'Falsch: 4,35.', 'Prüfe, wie viele Dezimalen gefragt sind.'),
          I(1, 'Falsch: 4,0.', 'Prüfe, wie viele Dezimalen gefragt sind: Eine Dezimale heißt eine Stelle nach dem Komma.')],
    393: [I(0, 'nur c = 50', 'Prüfe auch c = 51: Was ergibt die Wurzel, auf eine Dezimale gerundet?'),
          I(2, 'c = 49 bis c = 51', 'Prüfe c = 49: Die Wurzel ist genau 7. Wird daraus gerundet 7,1?'),
          I(1, 'nur c = 51', 'Prüfe auch c = 50: Was ergibt die Wurzel, auf eine Dezimale gerundet?')],
    394: [I(2, 'Nein, beides ist genau 2.', 'Prüfe 1,41 · 1,41 schriftlich. Kommt genau 2 heraus?'),
          I(1, 'Nein, 1,41 · 1,41 = 2,01.', 'Prüfe 1,41 · 1,41 schriftlich.'),
          I(3, 'Nein, √2 · √2 = 4.', 'Prüfe: Die Wurzel aus 2 ist die Zahl, die mit sich selbst malgenommen 2 ergibt.')],
    395: [L(1, 105, '100 + 5', 'n[2] + n[1]', 'Kann es sein, dass du nicht durch 3 geteilt hast? Gefragt ist x², nicht 3x².'),
          L(2, 591, '591', 'ab(sqrt((n[2] + n[1]) / n[0]) * 100)', 'Kann es sein, dass du abgeschnitten statt gerundet hast? Prüfe die dritte Dezimale.'),
          L(2, 59, '59', 'rnd(sqrt((n[2] + n[1]) / n[0]), 1) * 10', 'Kann es sein, dass du auf eine Dezimale gerundet hast? Gefragt sind Hundertstel, also drei Ziffern.')]},
}}

DIV = 'Kann es sein, dass du durch die Basis geteilt hast? Der Logarithmus ist die Hochzahl: Basis hoch wie viel ergibt die Zahl?'
WURZ = 'Kann es sein, dass du die Wurzel gezogen hast? Gesucht ist die Hochzahl: Basis hoch wie viel ergibt die Zahl?'
POT = 'Kann es sein, dass du den Wert der Potenz angegeben hast? Gesucht ist die Hochzahl x.'
TAUSCH = 'Kann es sein, dass du die Koordinaten nicht getauscht hast? Bei der Umkehrfunktion tauschen x und y die Plätze.'
UVZ = 'Kann es sein, dass du das Rechenzeichen nicht umgekehrt hast? Beim Zurückrechnen wird aus plus minus und aus minus plus.'
UREIHE = 'Prüfe die Reihenfolge: Was f zuletzt tut, wird beim Zurückrechnen zuerst rückgängig gemacht, dann erst der Logarithmus.'
SPEC['60'] = {'exp_log': {
    73: [Z(10, '100 / 10', 'n[1] / n[0]', 'Prüfe mit der Probe: 10 hoch deine Zahl muss 100 ergeben. Gesucht ist die Hochzahl.')],
    74: [Z(25, '125 / 5', 'n[1] / n[0]', DIV)], 75: [Z(9, '27 / 3', 'n[1] / n[0]', DIV)],
    76: [Z(125, '625 / 5', 'n[1] / n[0]', DIV), Z(25, 'sqrt(625)', 'sqrt(n[1])', WURZ)],
    77: [Z(128, '256 / 2', 'n[1] / n[0]', DIV), Z(16, 'sqrt(256)', 'sqrt(n[1])', WURZ)],
    78: [Z(0, '0', 'n[1] - n[0]', 'Kann es sein, dass du an 3 hoch 0 gedacht hast? Prüfe: 3 hoch 0 ist 1, nicht 3.'),
         Z(3, '3', 'n[1]', 'Kann es sein, dass du die Zahl selbst angegeben hast? Gesucht ist die Hochzahl.')],
    80: [I(0, 'f⁻¹(x) = x³', 'Kann es sein, dass du Basis und Hochzahl vertauscht hast? Prüfe mit einem Wertepaar von f, etwa (2 | 9).'),
         I(1, 'f⁻¹(x) = (1/3)ˣ', 'Prüfe mit einem Wertepaar: f(2) = 9. Liefert deine Funktion aus 9 wieder 2?'),
         I(3, 'f⁻¹(x) = x : 3', 'Kann es sein, dass du durch die Basis geteilt hast? Prüfe mit f(2) = 9: Die Umkehrung muss aus 9 wieder 2 machen.')],
    79: [Z(32, '64 / 2', '(n[2] - n[1]) / n[0]', DIV), Z(64, '68 - 4', 'n[2] - n[1]', POT)],
    81: [Z(25, '125 / 5', '(n[2] + n[1]) / n[0]', DIV), Z(125, '123 + 2', 'n[2] + n[1]', POT)],
    82: [Z(64, '128 / 2', '(n[2] - n[1]) / n[0]', DIV), Z(128, '131 - 3', 'n[2] - n[1]', POT)],
    83: [Z(64, '128 / 2', '(n[2] + n[1]) / n[0]', DIV), Z(128, '125 + 3', 'n[2] + n[1]', POT)],
    87: [L(1, 2, '2', 'n[0]', TAUSCH)], 90: [L(1, 2, '2', 'n[0]', TAUSCH)],
    354: [Z(4, '4', 'log(n[0], n[1])', 'Kann es sein, dass du nur die Hochzahl von 16 bestimmt hast? Die Hochzahl ist x − 1, nicht x.'),
          Z(3, '4 - 1', 'log(n[0], n[1]) - 1', 'Kann es sein, dass du 1 abgezogen statt addiert hast? Prüfe, wie du x − 1 nach x auflöst.'),
          Z(8, '16 / 2', 'n[1] / n[0]', DIV)],
    355: [Z(8, '24 / 3', 'n[2] / n[0]', POT), Z(4, '24 / 6', 'n[2] / (n[0] * n[1])', 'Kann es sein, dass du 3 · 2 zuerst gerechnet hast? Die Hochzahl gehört nur zur 2.')],
    389: [Z(32, '64 / 2', 'n[1] / n[0]', 'Kann es sein, dass du 64 durch 2 geteilt hast? Gesucht ist, wie oft verdoppelt wird, bis 64 erreicht ist.'), Z(8, 'sqrt(64)', 'sqrt(n[1])', WURZ)],
    85: [I(3, 'Richtig.', 'Prüfe mit der Probe: 5 hoch 5 müsste 25 ergeben.'),
         I(0, 'Falsch: log₅ 25 = 20.', 'Kann es sein, dass du 25 − 5 gerechnet hast? Der Logarithmus ist eine Hochzahl.'),
         I(2, 'Falsch: log₅ 25 = 125.', 'Kann es sein, dass du 25 · 5 gerechnet hast? Der Logarithmus ist eine Hochzahl.')],
    86: [I(1, 'f⁻¹(x) = log₅ (x − 2)', UVZ), I(3, 'f⁻¹(x) = log₅ x + 2', UREIHE), I(0, 'f⁻¹(x) = log₅ x − 2', 'Prüfe mit einem Wertepaar: f(1) = 3. Liefert deine Funktion aus 3 wieder 1?')],
    88: [I(1, 'f⁻¹(x) = log₅ (x + 3)', UVZ), I(2, 'f⁻¹(x) = log₅ x − 3', UREIHE), I(0, 'f⁻¹(x) = log₅ x + 3', 'Prüfe mit einem Wertepaar: f(1) = 8. Liefert deine Funktion aus 8 wieder 1?')],
    89: [I(2, 'f⁻¹(x) = lg (x + 3)', UVZ), I(0, 'f⁻¹(x) = lg x − 3', UREIHE), I(3, 'f⁻¹(x) = lg x + 3', 'Prüfe mit einem Wertepaar: f(1) = 13. Liefert deine Funktion aus 13 wieder 1?')],
    356: [I(2, 'Doch: f⁻¹(−4) = −2.', 'Prüfe mit der Probe: 2 hoch −2 ist ein Viertel, nicht −4.'),
          I(1, 'Weil −4 keine Zweierpotenz ist, aber 4 schon.', 'Prüfe: Auch für andere negative Zahlen gibt es keinen Wert. Woran liegt das?'),
          I(0, 'Weil man durch 0 teilen müsste.', 'Prüfe: Kommt in 2ˣ eine Division durch 0 vor?')],
    390: [Z(24.5, '49 / 2', 'n[0] / n[1]', 'Kann es sein, dass du 49 durch 2 geteilt hast? Gesucht ist die Basis b mit b hoch 2 gleich 49.'),
          Z(2401, '49 * 49', 'n[0] ** n[1]', 'Kann es sein, dass du 49 quadriert hast? Gesucht ist die Basis b mit b hoch 2 gleich 49.')],
    391: [Z(20, '2 * 10', 'n[0] * n[1]', 'Kann es sein, dass du 2 · 10 gerechnet hast? Gesucht ist die Zahl, deren Logarithmus zur Basis 2 gleich 10 ist.'),
          Z(100, '10 * 10', 'n[1] ** n[0]', 'Kann es sein, dass du Basis und Hochzahl vertauscht hast? Die Basis ist 2.'),
          Z(5, '10 / 2', 'n[1] / n[0]', 'Kann es sein, dass du 10 durch 2 geteilt hast? Gesucht ist die Zahl, deren Logarithmus zur Basis 2 gleich 10 ist.')],
    392: [L(1, 5, '3 * 2 - 1', 'n[0] * n[2] - n[1]', 'Kann es sein, dass du 3 · 2 statt 3 hoch 2 gerechnet hast?'),
          L(1, 9, '3 * 3', 'n[0] ** n[2]', 'Kann es sein, dass du die 1 nicht abgezogen hast? Prüfe die ganze Funktionsgleichung.'),
          L(2, 9, '27 / 3', '(n[3] + n[1]) / n[0]', DIV), L(2, 27, '26 + 1', 'n[3] + n[1]', POT), L(3, 2, '2', 'n[2]', TAUSCH)]}}

N1 = 'Kann es sein, dass du n = 1 eingesetzt hast? Die kleine Zahl am a ist die Platznummer; sie ersetzt n.'
PVS = 'Kann es sein, dass du zuerst die Strichrechnung gemacht hast? Punkt vor Strich: erst mal, dann plus oder minus.'
VZ = 'Kann es sein, dass ein Vorzeichen oder Rechenzeichen verloren ging? Prüfe jedes Minus in der Formel.'
N0 = 'Kann es sein, dass du mit n = 0 begonnen hast? Das erste Glied hat die Platznummer 1.'
DOPP = 'Kann es sein, dass du das erste Glied verdoppelt hast? Setze n = 2 in die Formel ein.'
WERTN = 'Kann es sein, dass du den Wert für n eingesetzt hast? Er ist der Wert des Glieds; gesucht ist die Platznummer.'
GEG = 'Kann es sein, dass du die Zahl ohne n auf die falsche Art weggebracht hast? Prüfe die Gegenrechnung.'
NTEIL = 'Kann es sein, dass du nicht durch die Zahl vor n geteilt hast? Erst dann steht n allein.'
VORG = 'Kann es sein, dass du das letzte Glied genannt hast, das noch nicht größer ist? Prüfe durch Einsetzen.'
OHNEWU = 'Kann es sein, dass du die Wurzel nicht gezogen hast? Prüfe dein Ergebnis durch Einsetzen.'
LDIFF = 'Kann es sein, dass du die letzte Differenz noch einmal benutzt hast? Prüfe, ob die Differenzen wirklich gleich sind.'
VERD = 'Kann es sein, dass du verdoppelt hast? Prüfe Differenz und Quotient zweier Nachbarn.'
ARI = 'Kann es sein, dass du die Formel der arithmetischen Folge benutzt hast? Geometrisch heißt: immer mal q.'
RI = 'Prüfe die Formel aₙ = a₁ · q hoch (n − 1): Was wird potenziert?'
P2 = 'Prüfe mit n = 2: Ergibt deine Formel 10?'
MITTE = 'Kann es sein, dass du die Mitte genommen hast? Zwischen dem ersten und dem vierten Glied liegen 3 gleiche Schritte.'
SPEC['85'] = {
 'explizit': {
    1: [Z(14, '5 + 9', 'n[0] + n[1]', N1), Z(110, '5 * 22', 'n[0] * (u[0] + n[1])', PVS)],
    2: [Z(-6, '-3 - 3', '-n[0] - n[1]', N1), Z(-33, '-36 + 3', '-n[0] * u[0] + n[1]', VZ), Z(39, '36 + 3', 'n[0] * u[0] + n[1]', VZ)],
    3: [Z(16, '6 + 10', 'n[0] + n[1]', N1), Z(72, '6 * 12', 'n[0] * (u[0] + n[1])', PVS)],
    4: [Z(-1, '-2 + 1', '-n[0] + n[1]', N1), Z(23, '22 + 1', 'n[0] * u[0] + n[1]', VZ), Z(-23, '-22 - 1', '-n[0] * u[0] - n[1]', VZ)],
    5: [Z(8, '6 + 2', 'n[0] + n[1]', N1), Z(24, '6 * 4', 'n[0] * (u[0] + n[1])', PVS)],
    6: [Z(0, '6 - 6', 'n[0] - n[1]', N1), Z(36, '6 * 6', 'n[0] * (u[0] - n[1])', PVS), Z(78, '72 + 6', 'n[0] * u[0] + n[1]', VZ)],
    464: [I(1, 'für den Wert des Glieds', 'Kann es sein, dass du n und aₙ verwechselt hast? Prüfe: Was setzt man ein, und was kommt heraus?'),
          I(0, 'für den Abstand zweier Glieder', 'Prüfe mit a₁ und a₂: Der Abstand ist die Zahl vor n, nicht n selbst.'),
          I(2, 'für die Anzahl aller Glieder', 'Prüfe: Eine Folge hat beliebig viele Glieder. Was zählt n dann?')],
    8: [Z(20, '16 + 4', 'u[0] ** 2 + n[0]', 'Kann es sein, dass du das Minus mitquadriert hast? −n² heißt: erst quadrieren, dann das Minus.'),
        Z(-4, '-8 + 4', '-(2 * u[0]) + n[0]', 'Kann es sein, dass du 4 · 2 statt 4² gerechnet hast? Hoch 2 heißt 4 · 4.')],
    332: [Z(443, '21 * 21 + 2', '(n[0] * u[0]) ** 2 + n[1]', 'Kann es sein, dass du 3 · 7 quadriert hast? Nur n wird quadriert, dann mal 3.'),
          Z(44, '3 * 14 + 2', 'n[0] * (2 * u[0]) + n[1]', 'Kann es sein, dass du 7 · 2 statt 7² gerechnet hast? Hoch 2 heißt 7 · 7.')],
    331: [L(1, 10, '10', 'n[1]', N0), L(2, 32, '16 * 2', '(n[0] + n[1]) * 2', DOPP)],
    333: [L(1, -6, '-6', '-n[1]', N0), L(1, -4, '2 - 6', 'n[0] - n[1]', VZ), L(2, -16, '-8 * 2', '(-n[0] - n[1]) * 2', DOPP)],
    334: [L(1, -3, '-3', '-n[1]', N0), L(1, 6, '3 + 3', 'n[0] + n[1]', VZ)],
    336: [Z(130, '2 * 66 - 2', 'n[0] * n[2] - n[1]', WERTN), Z(32, '64 / 2', '(n[2] - n[1]) / n[0]', GEG), Z(68, '66 + 2', 'n[2] + n[1]', NTEIL)],
    339: [Z(91, '2 * 41 + 9', 'n[0] * n[2] + n[1]', WERTN), Z(25, '50 / 2', '(n[2] + n[1]) / n[0]', GEG), Z(32, '41 - 9', 'n[2] - n[1]', NTEIL)],
    343: [Z(143, '2 * 67 + 9', 'n[0] * n[2] + n[1]', WERTN), Z(38, '76 / 2', '(n[2] + n[1]) / n[0]', GEG), Z(58, '67 - 9', 'n[2] - n[1]', NTEIL)],
    465: [Z(6, '5 + 1', 'n[0] + n[1]', 'Kann es sein, dass du n = 1 eingesetzt hast? Der Turm hat 12 Stockwerke.'), Z(65, '5 * 13', 'n[0] * (n[2] + n[1])', PVS),
          Z(60, '5 * 12', 'n[0] * n[2]', 'Kann es sein, dass du die 1 am Ende vergessen hast? Prüfe die ganze Formel.')],
    337: [Z(7, '7', 'ab(sqrt((n[2] + n[1]) / n[0]))', VORG), Z(52, '104 / 2', '(n[2] + n[1]) / n[0]', OHNEWU)],
    341: [Z(14, '14', 'ab(sqrt(n[1] + n[0]))', VORG), Z(202, '200 + 2', 'n[1] + n[0]', OHNEWU)],
    338: [I(0, 'Nein.', 'Prüfe: Löse 6n + 7 = 109 nach n auf. Ist n eine natürliche Zahl?'), I(2, 'Das kann man nicht entscheiden.', 'Prüfe: Löse 6n + 7 = 109 nach n auf. Daran lässt es sich entscheiden.')],
    342: [I(1, 'Ja, es ist a₂₄.', 'Prüfe durch Einsetzen: Was ergibt 4 · 24 − 4?'), I(0, 'Das kann man nicht entscheiden.', 'Prüfe: Löse 4n − 4 = 91 nach n auf. Daran lässt es sich entscheiden.')],
    340: [Z(1, '21 - 20', 'u[0] - u[1]', 'Kann es sein, dass du nur die Platznummern abgezogen hast? Gefragt ist der Unterschied der Glieder.'),
          Z(12, '5 + 7', 'n[0] + n[1]', 'Kann es sein, dass du die Zahlen der Formel addiert hast? Berechne beide Glieder und zieh sie voneinander ab.'),
          Z(7, '7', 'n[1]', 'Kann es sein, dass du die Zahl ohne n angegeben hast? Berechne beide Glieder und zieh sie voneinander ab.')],
    466: [I(3, 'Richtig.', 'Prüfe die Reihenfolge: Was wird zuerst gerechnet, hoch oder mal?'),
          I(0, 'Falsch: 2 · 3 · 2 = 12.', 'Kann es sein, dass du 3 · 2 statt 3² gerechnet hast? Hoch 2 heißt 3 · 3.'),
          I(1, 'Falsch: 2² · 3 = 12.', 'Kann es sein, dass du die 2 statt n quadriert hast? In 2n² gehört die Hochzahl zu n.')],
    467: [Z(7, '40 - 33', 'n[0] * n[1] - n[2]', 'Kann es sein, dass du 40 − 33 gerechnet hast? Prüfe: 40 + b soll 33 ergeben.'),
          Z(73, '33 + 40', 'n[2] + n[0] * n[1]', 'Kann es sein, dass du 40 addiert hast? Prüfe die Gegenrechnung: 40 + b = 33.'),
          Z(29, '33 - 4', 'n[2] - n[0]', 'Kann es sein, dass du n = 1 eingesetzt hast? Für das 10. Glied wird n durch 10 ersetzt.')],
    468: [L(1, 4, '4', 'n[1]', 'Kann es sein, dass du das erste Glied vor n geschrieben hast? Vor n steht der Zuwachs von Bild zu Bild.'),
          L(2, 4, '4', 'n[1]', 'Kann es sein, dass du das erste Glied als zweite Zahl genommen hast? Prüfe deine Formel mit n = 1.')]},
 'erkennen': {
    79: [Z(-48, '-24 * 2', '-n[3] * 2', 'Kann es sein, dass du das Vorzeichen nicht gewechselt hast? Prüfe, wie die Vorzeichen abwechseln.'), Z(-36, '-24 - 12', '-n[3] - n[2]', LDIFF)],
    437: [Z(2, '4 / 2', 'n[3] / 2', 'Kann es sein, dass du das letzte Glied halbiert hast? Prüfe die Differenzen aller Nachbarn.'),
          Z(8, '4 + 4', 'n[3] + (n[2] - n[3])', 'Kann es sein, dass du 4 addiert statt abgezogen hast? Die Folge fällt.')],
    438: [I(2, 'geometrisch', 'Prüfe die Quotienten: Ist 16 : 19 gleich 13 : 16?'), I(0, 'weder noch', 'Prüfe die Differenzen der Nachbarn: 16 − 19, 13 − 16, 10 − 13.')],
    439: [I(2, 'arithmetisch', 'Prüfe die Differenzen der Nachbarn: Sind 2 − (−1), 7 − 2 und 14 − 7 gleich?'), I(0, 'geometrisch', 'Prüfe die Quotienten der Nachbarn: Sind 2 : (−1), 7 : 2 und 14 : 7 gleich?')],
    488: [Z(90, '54 + 36', 'n[3] + (n[3] - n[2])', LDIFF), Z(108, '54 * 2', 'n[3] * 2', VERD), Z(3, '6 / 2', 'n[1] / n[0]', 'Kann es sein, dass du den Faktor q angegeben hast? Gefragt ist das nächste Glied.')],
    489: [Z(180, '120 + 60', 'n[0] + n[2] * n[1]', 'Kann es sein, dass du addiert hast? Es steigen mehr aus als ein, die Zahl sinkt.'),
          Z(105, '120 - 15', 'n[0] - n[1]', 'Kann es sein, dass du nur eine Haltestelle gerechnet hast? Gefragt ist nach der 4. Haltestelle.'),
          Z(75, '120 - 45', 'n[0] - (n[2] - 1) * n[1]', 'Kann es sein, dass du nur 3 Schritte gerechnet hast? Nach der 4. Haltestelle sind es 4 Schritte.')],
    490: [Z(64.8, '72.9 - 8.1', 'n[3] - (n[2] - n[3])', 'Kann es sein, dass du die letzte Differenz noch einmal abgezogen hast? Prüfe die Quotienten der Nachbarn.'),
          Z(62.9, '72.9 - 10', 'n[3] - (n[0] - n[1])', 'Kann es sein, dass du 10 abgezogen hast? Prüfe, ob die Differenzen gleich sind.')],
    491: [Z(8, '32 / 4', 'n[1] / 4', 'Kann es sein, dass du nur zweimal halbiert hast? Die 3. Kopie ist die Kopie der Kopie der Kopie.'),
          Z(16, '32 / 2', 'n[1] / 2', 'Kann es sein, dass du nur einmal halbiert hast? Die 3. Kopie ist die Kopie der Kopie der Kopie.'),
          Z(2, '32 / 16', 'n[1] / 16', 'Kann es sein, dass du viermal halbiert hast? Zähle: Original, dann 1., 2. und 3. Kopie.')],
    492: [Z(1.5, '48 / 32', 'n[1] / n[2] ** n[0]', 'Kann es sein, dass du fünfmal durch 2 geteilt hast? Vom 1. bis zum 5. Glied sind es nur 4 Schritte.'),
          Z(4.8, '48 / 10', 'n[1] / (n[0] * n[2])', 'Kann es sein, dass du durch 5 · 2 geteilt hast? Es wird mehrmals mit q malgenommen, also mehrmals geteilt.'),
          Z(40, '48 - 8', 'n[1] - (n[0] - 1) * n[2]', 'Kann es sein, dass du wie bei einer arithmetischen Folge abgezogen hast? Geometrisch heißt: rückwärts durch q teilen.')],
    493: [I(2, 'aₙ = 4n + 3', P2), I(0, 'aₙ = n + 6', P2), I(1, 'aₙ = 7n', P2)],
    444: [I(1, 'Richtig.', RI), I(3, 'Falsch: richtig ist a₈ = 4 + (8 − 1) · 3 = 25.', ARI), I(0, 'Falsch: richtig ist a₈ = 3⁸ = 6 561.', 'Prüfe mit a₁: Deine Formel muss für n = 1 den Wert 4 liefern.')],
    453: [I(3, 'Richtig.', RI), I(1, 'Falsch: richtig ist a₅ = 5 + (5 − 1) · 2 = 13.', ARI), I(0, 'Falsch: richtig ist a₅ = 2⁵ = 32.', 'Prüfe mit a₁: Deine Formel muss für n = 1 den Wert 5 liefern.')],
    448: [I(3, 'aₙ = 5 · 2^n', 'Prüfe mit n = 1: Ergibt deine Formel das erste Glied 5?'), I(1, 'aₙ = 2 · 5^(n − 1)', 'Kann es sein, dass du a₁ und q vertauscht hast? Prüfe mit n = 2.'), I(0, 'aₙ = 5 + 5(n − 1)', 'Prüfe mit n = 3: Ergibt deine Formel 20?')],
    451: [I(3, 'aₙ = 3 · 4^n', 'Prüfe mit n = 1: Ergibt deine Formel das erste Glied 3?'), I(0, 'aₙ = 4 · 3^(n − 1)', 'Kann es sein, dass du a₁ und q vertauscht hast? Prüfe mit n = 2.'), I(1, 'aₙ = 3 + 9(n − 1)', 'Prüfe mit n = 3: Ergibt deine Formel 48?')],
    449: [Z(52, '37 + 15', 'n[3] + (n[3] - n[2])', 'Kann es sein, dass du die letzte Differenz noch einmal addiert hast? Prüfe, wie sich die Differenzen ändern.'), Z(74, '37 * 2', 'n[3] * 2', VERD)],
    452: [Z(66, '48 + 18', 'n[3] + (n[3] - n[2])', 'Kann es sein, dass du die letzte Differenz noch einmal addiert hast? Prüfe, wie sich die Differenzen ändern.'), Z(96, '48 * 2', 'n[3] * 2', VERD)],
    450: [I(3, 'Nein, das schließt sich aus.', 'Prüfe eine Folge, die sich gar nicht ändert, etwa 5; 5; 5: Welche Differenz und welchen Quotienten hat sie?'),
          I(0, 'Ja, zum Beispiel 2; 4; 6; 8; …', 'Prüfe die Quotienten von 2; 4; 6; 8: Sind 4 : 2 und 6 : 4 gleich?'),
          I(1, 'Ja, zum Beispiel 1; 2; 4; 8; …', 'Prüfe die Differenzen von 1; 2; 4; 8: Sind sie gleich?')],
    454: [L(1, 17, '34 / 2', '(n[0] + n[1]) / 2', MITTE), L(1, 14, '11 + 3', 'n[0] + (n[1] - n[0]) / 4', 'Kann es sein, dass du durch 4 geteilt hast? Zwischen vier Gliedern liegen 3 Schritte.')],
    455: [L(1, 7, '14 / 2', '(-n[0] + n[1]) / 2', MITTE), L(1, 6, '18 / 3', '(n[1] + n[0]) / 3', 'Kann es sein, dass du den Abstand d eingetragen hast? Gesucht ist das Glied: −2 plus d.')]}}


def wert(a):
    if isinstance(a, int): return str(a)
    s = format(Decimal(str(a)), 'f')
    return s.rstrip('0').rstrip('.') if '.' in s else s


def zeilen(key):
    """[(Etappe, Platz, nr, art, luecke, wert, text)]"""
    out = []
    for lz, d in SPEC.get(key, {}).items():
        for platz, fl in d.items():
            for nr, f in enumerate(fl, 1):
                if 'i' in f: out.append((lz, platz, nr, 'index', None, str(f['i']), f['t']))
                elif 'l' in f: out.append((lz, platz, nr, 'luecke', f['l'], wert(f['a']), f['t']))
                else: out.append((lz, platz, nr, 'zahl', None, wert(f['a']), f['t']))
    return out


if __name__ == '__main__':
    o = {k: [dict(zip(('etappe', 'platz', 'nr', 'art', 'luecke', 'wert', 'beschreibung'), z)) for z in zeilen(k)] for k in SPEC}
    (W / 'inhalte/plan/h3-luecken-t3-fehlbilder.json').write_text(json.dumps(o, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print({k: len(v) for k, v in o.items()})
