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
          I(1, 'Falsch: 4,0.', 'Kann es sein, dass du auf Ganze gerundet hast? Eine Dezimale heißt eine Stelle nach dem Komma.')],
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
    87: [L(1, 2, '2', 'n[0]', TAUSCH)],   # 90: nicht übernommen (Auflage 2243 A1)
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
          I(1, 'Weil man −4 nicht durch 2 teilen kann.', 'Prüfe: −4 : 2 = −2 geht. Woran liegt es wirklich?'),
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
    79: [Z(-48, '-24 * 2', '-n[3] * 2', 'Kann es sein, dass du das Vorzeichen nicht gewechselt hast? Prüfe, wie die Vorzeichen abwechseln.'), Z(-36, '-24 - 12', '-n[3] - n[2]', 'Kann es sein, dass du den Abstand der letzten beiden Glieder angegeben hast? Gesucht ist das nächste Glied – prüfe die Quotienten.')],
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

VADD = 'Kann es sein, dass du eine Zahl des Vektors dazugerechnet hast? Prüfe: Was ändert eine Verschiebung an der Figur?'
VADD2 = 'Kann es sein, dass du die Zahlen des Vektors dazugerechnet hast? Prüfe: Was ändert eine Verschiebung an der Figur?'   # Durchsicht St2
FALSCH = ' Gesucht ist die FALSCHE Aussage.'
SPIEG = 'Kann es sein, dass du an eine Spiegelung gedacht hast? Prüfe mit einer Skizze die Drehrichtung von A′, B′, C′.'   # Durchsicht S10: die Aufgaben haben kein Bild
WEIT = 'Prüfe: Jeder Punkt wandert um denselben Vektor, egal wo er liegt.'
BILDP = "Kann es sein, dass du einen Bildpunkt statt des Vektors angegeben hast? Der Vektor ist Spitze minus Fuß."
VTAU = "Kann es sein, dass du Fuß minus Spitze gerechnet hast? Der Vektor zeigt von A' nach B': Spitze minus Fuß."
VMIN = 'Kann es sein, dass ein Minuszeichen verloren ging? Rechne die Koordinaten einzeln und mit Vorzeichen.'
SPEC['307'] = {'verschiebung_eigenschaften': {
    91: [Z(13.5, '8.5 + 5', 'n[2] + n[0]', VADD), Z(10.5, '8.5 + 2', 'n[2] + n[1]', VADD)],
    92: [Z(47, '52 - 5', 'n[0] - n[1]', VADD), Z(53, '52 + 1', 'n[0] + n[2]', VADD)],
    93: [Z(1, '6 - 5', 'n[2] - n[0]', VADD), Z(4, '6 - 2', 'n[2] - n[1]', VADD)],
    94: [Z(15, '11 + 4', 'n[2] + n[0]', VADD), Z(16, '11 + 5', 'n[2] + n[1]', VADD)],
    95: [Z(53, '51 + 2', 'n[2] + n[0]', VADD), Z(54, '51 + 3', 'n[2] + n[1]', VADD)],
    97: [I(0, 'Der Umlaufsinn bleibt gleich.', 'Prüfe mit einer Skizze: Verschiebe ein Dreieck ABC. Laufen A′, B′, C′ noch in derselben Drehrichtung?' + FALSCH),
         I(1, 'Jede Strecke ist parallel zu ihrer Bildstrecke.', 'Prüfe mit einer Skizze: Sind Strecke und Bildstrecke parallel?' + FALSCH),
         I(3, 'Längen und Winkel bleiben erhalten.', 'Prüfe: Verschieben ändert nur die Lage.' + FALSCH)],
    98: [I(1, 'Der Umlaufsinn bleibt gleich.', 'Prüfe mit einer Skizze: Verschiebe ein Dreieck ABC. Laufen A′, B′, C′ noch in derselben Drehrichtung?' + FALSCH),
         I(2, 'Bild und Urbild sind deckungsgleich.', 'Prüfe: Verschieben ändert Form und Größe nicht.' + FALSCH),
         I(3, 'Die Verbindungsstrecken von Punkt und Bildpunkt sind alle gleich lang und parallel.', 'Prüfe: Jeder Punkt wandert um denselben Vektor.' + FALSCH)],
    99: [I(1, 'Punkte, die weiter weg vom Ursprung liegen, werden weiter verschoben.', WEIT), I(2, 'Der Umlaufsinn kehrt sich um.', SPIEG),
         I(3, 'Die Fläche wird größer, wenn v nach oben zeigt.', 'Prüfe: Verschieben ändert nur die Lage, nie die Größe.')],
    100: [I(0, 'Der Umlaufsinn kehrt sich um.', SPIEG), I(1, 'Punkte, die weiter weg vom Ursprung liegen, werden weiter verschoben.', WEIT),
          I(3, 'Winkel ändern sich, Längen bleiben gleich.', 'Prüfe: Verschieben ändert nur die Lage. Was heißt das für die Winkel?')],
    103: [L(1, -1, '2 - 3', 'n[0] - n[4]', BILDP), L(1, 1, '4 - 3', 'n[2] - n[4]', BILDP), L(1, -2, '2 - 4', 'n[0] - n[2]', VTAU), L(2, 5, '5', 'n[3] - n[1]', VMIN), L(2, -10, '-5 - 5', '-n[3] - n[5]', BILDP)],
    104: [L(1, -2, '3 - 5', 'n[0] - n[4]', BILDP), L(1, 4, '3 + 1', 'n[0] + n[2]', VTAU), L(1, 2, '3 - 1', 'n[0] - n[2]', VMIN), L(2, -1, '2 - 3', 'n[1] - n[3]', VTAU), L(2, -2, '3 - 5', 'n[3] - n[5]', BILDP)],
    108: [Z(0, '34 - 34', 'n[0] - n[0]', 'Kann es sein, dass du an den Weg gedacht hast, der sich aufhebt? Gefragt ist der Umfang des Dreiecks.'),
          Z(68, '34 * 2', 'n[0] * 2', 'Kann es sein, dass du den Umfang verdoppelt hast? Prüfe: Ändert eine Verschiebung die Seitenlängen?'),
          Z(42, '34 + 6 + 2', 'n[0] + n[1] + n[2]', VADD2)],
    362: [Z(12, '4 * 3', 'n[2] * n[5]', 'Kann es sein, dass du die Hälfte vergessen hast? Die Fläche eines Dreiecks ist ein halb mal Grundseite mal Höhe.'),
          Z(13, '6 + 2 + 5', 'n[2] * n[5] / 2 + n[6] + n[7]', VADD2)],
    366: [L(1, 3, '3', 'n[2]', 'Kann es sein, dass du den Vektor selbst eingetragen hast? Addiere den Vektor zu den Koordinaten von C.'),
          L(1, 1, '1', 'n[4]', 'Kann es sein, dass du C nicht verschoben hast? Jeder Punkt wandert um denselben Vektor wie A.'),
          L(1, -2, '1 - 3', 'n[4] - n[2]', 'Kann es sein, dass du den Vektor abgezogen hast? A wandert zu B, also wird der Vektor addiert.'),
          L(2, 3, '4 - 1', 'n[5] - n[3]', 'Kann es sein, dass du den Vektor abgezogen hast? A wandert zu B, also wird der Vektor addiert.')],
    401: [Z(4, '4', 'n[1]', 'Kann es sein, dass du die Verschiebung angegeben hast? Die Lücke ist der Rest neben dem 3 cm breiten Abdruck.'),
          Z(7, '3 + 4', 'n[0] + n[1]', 'Kann es sein, dass du addiert hast? Die Lücke ist Verschiebung minus Breite.')],
    105: [I(3, 'Ja, jeder Punkt kann beliebig verschoben werden.', "Prüfe: Bei einer Verschiebung wandern alle Punkte um denselben Vektor. Berechne ihn aus P und P'."),
          I(2, 'Ja, weil Y genauso weit vom Ursprung entfernt ist.', "Prüfe: Es zählt nicht der Abstand zum Ursprung, sondern der Vektor von P nach P'."),
          I(0, 'Nein, X bleibt bei einer Verschiebung liegen.', 'Prüfe: Bei einer Verschiebung wandert jeder Punkt, wenn der Vektor nicht (0 | 0) ist.')],
    363: [I(2, 'Das ist bei einer Verschiebung unmöglich.', 'Prüfe den Vektor (0 | 0): Auch das ist eine Verschiebung.'),
          I(0, 'Nur P bleibt liegen, die anderen Punkte rutschen.', 'Prüfe: Alle Punkte wandern um denselben Vektor wie P. Welcher Vektor ist das?'),
          I(1, 'Alle Punkte auf einer Geraden durch P bleiben liegen.', 'Prüfe: Nicht nur die Punkte einer Geraden, alle Punkte wandern um denselben Vektor wie P.')],
    364: [Z(9, '5 + 4', 'n[2] + n[0]', VADD), Z(7, '4 + 3', 'n[0] + n[1]', 'Kann es sein, dass du die Zahlen des Vektors addiert hast? Alle Punkte wandern gleich weit, also so weit wie A.')],
    365: [L(1, 2, '1 + 1', 'n[0] + n[4]', "Kann es sein, dass du den Bildpunkt A′ eingetragen hast? Gefragt ist der Vektor von A nach A′."),
          L(1, 3, '4 - 1', 'n[2] - n[0]', 'Kann es sein, dass du den Vektor AB berechnet hast? Gefragt ist der Vektor von A nach A′.'),
          L(3, 5, '4 + 1', 'n[2] + n[4]', "Kann es sein, dass du den Bildpunkt B′ eingetragen hast? Gefragt ist der Vektor von B nach B′.")],
    402: [I(2, 'Richtig.', 'Prüfe an einem Beispiel: Verschiebe eine Strecke und miss sie vorher und nachher.'),
          I(0, 'Falsch: Sie wird um 4 länger.', 'Kann es sein, dass du eine Zahl des Vektors zur Länge gerechnet hast? Prüfe: Ändert Verschieben die Länge einer Strecke?'),
          I(3, 'Falsch: Sie wird um 7 länger.', 'Kann es sein, dass du eine Zahl des Vektors zur Länge gerechnet hast? Prüfe: Ändert Verschieben die Länge einer Strecke?')],
    403: [Z(30, '5 * 6', '5 * n[0]', 'Kann es sein, dass du das Original nicht mitgezählt hast? Zähle: das Original und fünf Bilder.'),
          Z(24, '6 * 4', 'n[0] * n[1]', 'Kann es sein, dass du mit der 4 aus dem Vektor gerechnet hast? Der Vektor ändert die Fläche nicht; zähle die Dreiecke.'),
          Z(6, '6', 'n[0]', 'Kann es sein, dass du nur ein Dreieck gerechnet hast? Gefragt ist die Fläche aller Dreiecke zusammen.')],
    404: [Z(1, '1', 'n[4]', 'Kann es sein, dass du das Vorzeichen vergessen hast? Prüfe: 1 + k soll 0 ergeben.'),
          Z(-3, '-3', '-n[5]', 'Kann es sein, dass du die y-Koordinate von C benutzt hast? Auf der y-Achse ist die x-Koordinate 0.'),
          Z(-4, '-4', '-n[2]', 'Kann es sein, dass du mit B statt mit C gerechnet hast? Gefragt ist der Bildpunkt von C.')],
    405: [L(1, 5, '4 + 1', 'n[4] + n[8]', 'Kann es sein, dass du 1 addiert statt abgezogen hast? Der Vektor hat die x-Koordinate −1.'),
          L(1, 4, '4', 'n[4]', 'Kann es sein, dass du C nicht verschoben hast? Addiere den Vektor zu den Koordinaten von C.'),
          L(3, 12, '2 * (4 + 2)', '2 * (n[4] + n[5])', 'Kann es sein, dass du den Umfang berechnet hast? Gefragt ist der Flächeninhalt: Länge mal Breite.'),
          L(3, 6, '4 + 2', 'n[4] + n[5]', 'Kann es sein, dass du Länge und Breite addiert hast? Der Flächeninhalt ist Länge mal Breite.'),
          L(4, 3, '4 - 1', 'n[2] - n[8]', 'Kann es sein, dass du den Vektor zur Länge gerechnet hast? Verschieben ändert keine Länge.')]}}

TADD = 'Kann es sein, dass du m · x addiert statt abgezogen hast? Löse die eingesetzte Gleichung Schritt für Schritt nach t auf.'
TY = 'Kann es sein, dass du die y-Koordinate von P als t genommen hast? t ist der y-Wert an der Stelle x = 0.'
TVZ = 'Kann es sein, dass ein Minuszeichen verloren ging? Setze die Koordinaten von P genau ein.'
TGVZ = 'Kann es sein, dass du das Vorzeichen übersehen hast? Prüfe, ob die Gerade die y-Achse über oder unter 0 schneidet.'
TGM = 'Kann es sein, dass du die Steigung angegeben hast? t liest du an der y-Achse ab.'
PVZ = 'Kann es sein, dass du das Minus der Steigung vergessen hast? Parallel heißt genau dieselbe Steigung.'
TALT = 'Kann es sein, dass du den y-Achsenabschnitt der alten Geraden übernommen hast? Setze P ein und berechne t neu.'
GMAL = 'Kann es sein, dass du die Grundgebühr mit malgenommen hast? Sie fällt nur einmal an.'
GOHNE = 'Kann es sein, dass du die Grundgebühr vergessen hast? Sie kommt einmal dazu.'
GTAU = 'Kann es sein, dass du Grundgebühr und Preis pro Einheit vertauscht hast? Malgenommen wird der Preis pro Einheit.'
GNAB = 'Kann es sein, dass du die Grundgebühr nicht abgezogen hast? Sie steckt im Preis und muss zuerst weg.'
GADD = 'Kann es sein, dass du die Grundgebühr addiert statt abgezogen hast? Sie steckt im Preis und muss zuerst weg.'
GNT = 'Kann es sein, dass du nicht durch die Menge geteilt hast? Gesucht ist der Preis für eine Einheit.'
ANST = 'Kann es sein, dass du den Anstieg für mehrere Einheiten angegeben hast? Gefragt ist der Preis für eine Einheit.'
DIFFP = 'Kann es sein, dass du nur den Preisunterschied angegeben hast? Er gehört zu den zusätzlichen Einheiten.'
EINE = 'Kann es sein, dass du nur eine Einheit abgezogen hast? Im Preis stecken mehrere Einheiten.'
PE = 'Kann es sein, dass du den Preis pro Einheit angegeben hast? Gefragt ist der feste Betrag.'


def schar(m, a, b):   # y = m · x + t durch P(a | b): Fehlhandlungen als feste Rechnung
    return f'{b} + {m} * {a}'.replace('+ -', '- ')


def tarif1(g, m, x): return [Z(round((g + m) * x, 2), f'({g} + {m}) * {x}', '(n[0] + n[1]) * n[2]', GMAL), Z(round(m * x, 2), f'{m} * {x}', 'n[1] * n[2]', GOHNE), Z(round(g * x + m, 2), f'{g} * {x} + {m}', 'n[0] * n[2] + n[1]', GTAU)]


SPEC['17'] = {
 'parallelenschar': {
    19: [Z(4, '-1 + 5', '-n[2] + n[0] * n[1]', TADD), Z(-1, '-1', '-n[2]', TY)],
    20: [Z(1, '-3 + 4', '-n[1] + n[0]', TADD), Z(-3, '-3', '-n[1]', TY), Z(7, '3 + 4', 'n[1] + n[0]', TVZ)],
    21: [Z(5, '-4 + 9', '-n[2] + n[0] * n[1]', TADD), Z(-4, '-4', '-n[2]', TY), Z(13, '4 + 9', 'n[2] + n[0] * n[1]', TVZ)],
    22: [Z(1, '-5 + 6', '-n[1] + n[0]', TADD), Z(-5, '-5', '-n[1]', TY), Z(11, '5 + 6', 'n[1] + n[0]', TVZ)],
    23: [Z(-8, '-6 - 2', '-n[1] - n[0]', TADD), Z(-6, '-6', '-n[1]', TY), Z(4, '6 - 2', 'n[1] - n[0]', TVZ)],
    367: [I(2, 'den y-Achsenabschnitt 2', 'Kann es sein, dass du m und t verwechselt hast? In y = 2x + t steht die 2 vor dem x.'),
          I(0, 'den Punkt (0 | 2)', 'Prüfe mit x = 0: Dann ist y = t, und t ist bei jeder Geraden der Schar anders.'),
          I(3, 'nichts', 'Prüfe: Welche Zahl in y = 2x + t ist bei allen Geraden gleich?')],
    25: [Z(4, '4', '-gt', TGVZ), Z(1.5, '1.5', 'n[0]', TGM)],
    27: [Z(3, '3', '-gt', TGVZ), Z(-1.5, '-1.5', 'gm', TGM), Z(-2, '-3 / 1.5', '-gt / gm', 'Kann es sein, dass du den Schnitt mit der x-Achse abgelesen hast? t liest du an der y-Achse ab.')],
    26: [Z(-5.25, '-4 - 1.25', '-n[2] - n[0] * n[1]', TADD), Z(-4, '-4', '-n[2]', TY), Z(2.75, '4 - 1.25', 'n[2] - n[0] * n[1]', TVZ)],
    28: [Z(-15, '-6 - 9', '-n[2] - n[0] * n[1]', TADD), Z(-6, '-6', '-n[2]', TY), Z(-3, '6 - 9', 'n[2] - n[0] * n[1]', TVZ)],
    31: [L(1, 3, '3', 'n[0]', PVZ), L(2, 1, '1', 'n[1]', TALT), L(2, -3, '6 - 9', 'n[3] - n[0] * n[2]', TADD), L(2, 6, '6', 'n[3]', TY)],
    33: [L(1, 1, '1', 'n[0]', PVZ), L(2, 1, '1', 'n[0]', TALT), L(2, 5, '2 + 3', 'n[2] + n[1]', TADD), L(2, 2, '2', 'n[2]', TY)],
    346: [Z(3, '0.5 * 6', 'n[0] * n[1]', 'Kann es sein, dass du das Vorzeichen vergessen hast? Aus 0 = 3 + t folgt, dass t negativ ist.'),
          Z(6, '6', 'n[1]', 'Kann es sein, dass du x = 6 als t genommen hast? t ist der Schnitt mit der y-Achse, gegeben ist der mit der x-Achse.'),
          Z(-12, '-6 / 0.5', '-n[1] / n[0]', 'Kann es sein, dass du durch 0,5 geteilt hast? Setze x = 6 und y = 0 in die Gleichung ein.')],
    32: [I(1, 'Richtig.', 'Prüfe durch Einsetzen von P: Ergibt −2,5 · (−5) + 5,5 wirklich −7?'),
         I(2, 'Falsch, richtig ist t = −7.', 'Kann es sein, dass du die y-Koordinate von P als t genommen hast? Prüfe durch Einsetzen von P.'),
         I(3, 'Falsch, richtig ist t = −5,5.', 'Prüfe durch Einsetzen von P: Ergibt −2,5 · (−5) − 5,5 wirklich −7?')],
    34: [I(1, 'Richtig.', 'Prüfe durch Einsetzen von P: Ergibt −1,5 · (−5) + 3,5 wirklich −4?'),
         I(0, 'Falsch, richtig ist t = −4.', 'Kann es sein, dass du die y-Koordinate von P als t genommen hast? Prüfe durch Einsetzen von P.'),
         I(2, 'Falsch, richtig ist t = −3,5.', 'Prüfe durch Einsetzen von P: Ergibt −1,5 · (−5) − 3,5 wirklich −4?')],
    345: [Z(3, '4 - 1', 'n[1] - n[3]', 'Kann es sein, dass du nur die y-Koordinaten verglichen hast? Berechne für jede Gerade t und vergleiche dann.'),
          Z(5, '3 + 2', '(n[1] - n[0]) - (n[3] - n[2])', TADD),
          Z(9, '5 + 4', '(n[1] + n[0]) + (n[3] + n[2])', 'Kann es sein, dass du die beiden t addiert hast? Gefragt ist der Unterschied.')],
    347: [L(1, -1, '2 - 3', 'n[0] - n[1]', 'Kann es sein, dass du die Steigung verändert hast? In der Schar bleibt die Steigung gleich.'),
          L(2, 4, '1 + 3', 'n[3] + n[1]', 'Kann es sein, dass du 3 addiert hast? Unterhalb heißt: Der y-Achsenabschnitt wird kleiner.'),
          L(2, -3, '-3', '-n[1]', 'Kann es sein, dass du −3 als y-Achsenabschnitt genommen hast? Die Gerade liegt 3 unter der anderen, die bei 1 schneidet.')],
    368: [I(0, 'für t > 0', 'Prüfe mit t = 2: Wo schneidet y = 2x + 2 die x-Achse?'), I(1, 'für t > 2', 'Prüfe mit t = 4: Wo schneidet y = 2x + 4 die x-Achse?'),
          I(2, 'für jedes t', 'Prüfe mit t = 0 und t = 2: Wo liegen die Schnittpunkte mit der x-Achse?')],
    369: [I(1, 'Nein, sie schneiden sich bei x = 3.', 'Kann es sein, dass du die Steigung 3 für eine Schnittstelle hältst? Prüfe: Setze zwei Geraden der Schar gleich.'),
          I(2, 'Nein, sie schneiden sich im Ursprung.', 'Prüfe mit x = 0: Dann ist y = t, und t ist bei jeder Geraden anders.'),
          I(3, 'Nur wenn t positiv ist.', 'Prüfe mit zwei Beispielen, etwa t = −1 und t = −2: Schneiden sie sich?')],
    370: [Z(21.6, '9 / 5 * 12', 'n[2] / n[1] * n[3]', 'Kann es sein, dass du proportional gerechnet hast? Der Grundpreis ist fest und wächst nicht mit.'),
          Z(9.6, '0.8 * 12', 'n[0] * n[3]', 'Kann es sein, dass du den Grundpreis vergessen hast? Berechne ihn zuerst aus dem 5-kg-Paket.'),
          Z(18.6, '0.8 * 12 + 9', 'n[0] * n[3] + n[2]', 'Kann es sein, dass du 9 € als Grundpreis genommen hast? In den 9 € steckt schon der Preis für 5 kg.')],
    371: [L(1, -1, '1 - 2', 'n[2] - n[0] * n[1]', TADD), L(1, 1, '1', 'n[2]', TY),
          L(2, -6, '-3 / 0.5', '-(n[2] + n[0] * n[1]) / n[0]', 'Kann es sein, dass du das Vorzeichen verloren hast? Prüfe durch Einsetzen, ob y = 0 herauskommt.'),
          L(2, 3, '1 + 2', 'n[2] + n[0] * n[1]', 'Kann es sein, dass du t noch einmal eingetragen hast? Gesucht ist die Stelle x, an der y = 0 ist.')]},
 'sachaufgabe': {
    91: tarif1(3, 2.1, 12), 92: tarif1(5, 2.1, 4), 93: tarif1(8, 0.25, 100), 94: tarif1(5, 3, 2), 95: tarif1(30, 55, 3), 96: tarif1(45, 45, 2)[:2],
    391: [I(3, '(m + 2) · x', 'Kann es sein, dass du die Gebühr mit malgenommen hast? Sie fällt nur einmal an, nicht je Ticket.'),
          I(0, '2 · x + m', GTAU), I(1, 'm + 2 + x', 'Prüfe mit einem Beispiel: 3 Tickets zu je 8 €. Wird der Ticketpreis mit der Anzahl malgenommen?')],
    97: [Z(0.43, '64.5 / 150', 'n[2] / n[1]', GNAB), Z(0.51, '76.5 / 150', '(n[2] + n[0]) / n[1]', GADD), Z(52.5, '64.5 - 12', 'n[2] - n[0]', GNT)],
    98: [Z(0.44, '88 / 200', 'n[2] / n[1]', GNAB), Z(0.48, '96 / 200', '(n[2] + n[0]) / n[1]', GADD), Z(80, '88 - 8', 'n[2] - n[0]', GNT)],
    100: [Z(7, '35 / 5', 'n[2] / n[1]', GNAB), Z(8, '40 / 5', '(n[2] + n[0]) / n[1]', GADD), Z(30, '35 - 5', 'n[2] - n[0]', GNT)],
    101: [Z(36, '41 - 5', 'n[2] - n[0]', GNT), Z(7.2, '36 / 5', '(n[2] - n[0]) / n[0]', 'Kann es sein, dass du durch die Grundgebühr geteilt hast? Geteilt wird durch die Zahl der Stunden.')],
    102: [Z(3, '15 / 5', 'n[2] / n[1]', GNAB), Z(3.6, '18 / 5', '(n[2] + n[0]) / n[1]', GADD), Z(12, '15 - 3', 'n[2] - n[0]', GNT)],
    103: [I(0, '72,50 €', GNAB), I(1, '85 €', GADD), I(2, '240 €', GNT)],
    108: [I(0, '3,50 €', GNAB), I(3, '4 €', GADD), I(2, '12 €', GNT)],
    357: [Z(298, '74.5 / 0.25', 'n[2] / n[1]', GNAB), Z(346, '86.5 / 0.25', '(n[2] + n[0]) / n[1]', GADD),
          Z(62.5, '74.5 - 12', 'n[2] - n[0]', 'Kann es sein, dass du nicht durch den Preis pro kWh geteilt hast? Das Zwischenergebnis ist ein Geldbetrag, gesucht sind kWh.')],
    358: [Z(15, '45 - 30', 'n[2] * n[3] - n[1] * n[3]', 'Kann es sein, dass du bei A die Grundgebühr vergessen hast? Sie gehört zu den Kosten von A.'),
          Z(35, '5 + 30', 'n[0] + n[1] * n[3]', 'Kann es sein, dass du nur die Kosten von A angegeben hast? Gefragt ist die Ersparnis gegenüber B.'),
          Z(45, '0.15 * 300', 'n[2] * n[3]', 'Kann es sein, dass du nur die Kosten von B angegeben hast? Gefragt ist die Ersparnis mit A.')],
    392: [Z(8, '19 - 11', 'n[3] - n[1]', ANST), Z(5.5, '11 / 2', 'n[1] / n[0]', 'Kann es sein, dass du 11 € durch 2 Stunden geteilt hast? Darin steckt ein fester Betrag; vergleiche zwei Zeilen.'),
          Z(3, '11 - 8', 'n[1] - (n[3] - n[1])', 'Kann es sein, dass du den festen Betrag angegeben hast? Gefragt ist der Preis für jede weitere Stunde.')],
    104: [Z(10, '(7 + 3) / 1', '(n[2] + n[0]) / (n[1] - n[3])', 'Kann es sein, dass du die Grundgebühren addiert hast? Entscheidend ist ihr Unterschied.'),
          Z(1, '2.1 - 1.1', 'n[1] - n[3]', 'Kann es sein, dass du nur den Unterschied der Kilometerpreise angegeben hast? Teile den Unterschied der Grundgebühren durch ihn.'),
          Z(1.25, '4 / 3.2', '(n[2] - n[0]) / (n[1] + n[3])', 'Kann es sein, dass du die Kilometerpreise addiert hast? Entscheidend ist ihr Unterschied.')],
    105: [Z(16, '(5 + 3) / 0.5', '(n[2] + n[0]) / (n[1] - n[3])', 'Kann es sein, dass du die Grundgebühren addiert hast? Entscheidend ist ihr Unterschied.'),
          Z(0.5, '4 - 3.5', 'n[1] - n[3]', 'Kann es sein, dass du nur den Unterschied der Stundenpreise angegeben hast? Teile den Unterschied der Grundgebühren durch ihn.'),
          Z(2, '5 - 3', 'n[2] - n[0]', 'Kann es sein, dass du nur den Unterschied der Grundgebühren angegeben hast? Teile ihn durch den Unterschied der Stundenpreise.')],
    356: [Z(60, '120 / 2', '(n[3] - n[1]) / (n[2] - n[0])', 'Kann es sein, dass du den Stundenlohn angegeben hast? Gefragt ist die Anfahrt: Preis minus Lohn für die Stunden.'),
          Z(120, '410 - 290', 'n[3] - n[1]', DIFFP), Z(230, '290 - 60', 'n[1] - (n[3] - n[1]) / (n[2] - n[0])', EINE)],
    359: [Z(2, '8 / 4', '(n[3] - n[1]) / (n[2] - n[0])', PE), Z(8, '30 - 22', 'n[3] - n[1]', DIFFP), Z(20, '22 - 2', 'n[1] - (n[3] - n[1]) / (n[2] - n[0])', EINE)],
    360: [L(1, 8, '25 - 17', 'n[3] - n[1]', ANST), L(2, 17, '17', 'n[1]', 'Kann es sein, dass du den Preis für 3 Stunden als t genommen hast? t ist der Preis für 0 Stunden.'), L(2, 13, '17 - 4', 'n[1] - (n[3] - n[1]) / (n[2] - n[0])', EINE)],
    361: [Z(1.5, '0.5 * 3', 'n[0] * n[1]', 'Kann es sein, dass du malgenommen hast? Gesucht ist x mit 0,5 · x = 3.'),
          Z(3.5, '0.5 + 3', 'n[0] + n[1]', 'Kann es sein, dass du die beiden Zahlen addiert hast? Gesucht ist x mit 0,5 · x = 3.'),
          Z(2.5, '3 - 0.5', 'n[1] - n[0]', 'Kann es sein, dass du die beiden Zahlen abgezogen hast? Gesucht ist x mit 0,5 · x = 3.')],
    393: [I(2, 'Richtig.', 'Prüfe: Wie oft zahlt man die Grundgebühr bei einer Ausleihe von 4 Stunden?'), I(1, 'Falsch: 5 · 4 + 3 = 23 €.', GTAU),
          I(3, 'Falsch: 5 + 3 + 4 = 12 €.', 'Prüfe: 3 € kostet jede Stunde. Was kosten 4 Stunden zusammen?')],
    394: [I(0, 't ≤ 12', 'Kann es sein, dass du nur 4 · 3 gerechnet hast? Das sind die Stundenkosten; für t bleibt der Rest bis 20 €.'),
          I(1, 't ≤ 20', 'Prüfe: Zu t kommen noch 3 Stunden zu je 4 € dazu.'), I(2, 't ≥ 8', 'Prüfe mit t = 10: Bleibt die Fahrt dann bei höchstens 20 €?')],
    395: [L(1, 12, '0.2 * 60', 'n[1] * n[4]', GOHNE), L(1, 612, '10.2 * 60', '(n[0] + n[1]) * n[4]', GMAL),
          L(2, 40, '6 / 0.15', '(n[0] - n[2]) / (n[3] - n[1])', 'Kann es sein, dass du die Stelle genannt hast, an der beide gleich teuer sind? Günstiger ist A erst danach.')]}}

BSTRICH = 'Kann es sein, dass du die Bedingung vertauscht hast? Die Gruppe, von der die Prozentangabe spricht, steht hinter dem Strich.'
BUND = 'Kann es sein, dass du „und“ gelesen hast? Die Prozentangabe gilt nur innerhalb einer Gruppe, nicht für alle.'
BOHNE = 'Kann es sein, dass du die Gruppe weggelassen hast? Die Prozentangabe gilt nur für eine bestimmte Gruppe.'
BSELB = 'Prüfe: Von welcher Gruppe spricht der erste Satz, von welcher die Folgerung?'
BZAHL = 'Prüfe: Die Zahl der Befragten ändert nicht, von welcher Gruppe die Prozentangabe spricht.'
B100 = 'Prüfe: Über die andere Gruppe sagt der Satz gar nichts, auch nicht 100 %.'
BNENN = 'Kann es sein, dass du die Nenner vertauscht hast? Geteilt wird durch die Gruppe hinter dem Strich.'
BZAEH = 'Prüfe: Der Zähler ist gleich. Durch welche Gruppe wird jeweils geteilt?'
BALLE = 'Kann es sein, dass du die Anzahlen von A und B addiert hast? Geteilt wird nur durch die Gruppe hinter dem Strich.'   # Durchsicht S14
BFUSS = 'Kann es sein, dass du durch die Fußballkinder geteilt hast? Die Gruppe in der Frage sind die Mädchen.'
BZM = 'Prüfe den Zähler: Gezählt werden nur die Mädchen, die Fußball spielen.'
BKEHR = 'Kann es sein, dass du Zähler und Nenner vertauscht hast? Geteilt wird der Teil durch die ganze Gruppe.'
BKUERZ = 'Kann es sein, dass du nicht gekürzt hast? Zähler und Nenner haben einen gemeinsamen Teiler.'
BORCH = 'Kann es sein, dass du nur die Orchesterkinder als Gruppe genommen hast? Die Bedingung sind alle Kinder der Schule.'
BANT = 'Kann es sein, dass du den Anteil der Orchesterkinder berechnet hast? Gefragt sind die Geigenspieler.'
SPEC['33'] = {'bedingung_lesen': {
    474: [I(2, 'P(Hundebesitzer | geht täglich spazieren) = 0,9', BSTRICH), I(0, 'P(geht täglich spazieren ∩ Hundebesitzer) = 0,9', BUND), I(3, 'P(geht täglich spazieren) = 0,9', BOHNE)],
    475: [I(1, 'P(Radfahrer | Helm) = 0,6', BSTRICH), I(2, 'P(Helm ∩ Radfahrer) = 0,6', BUND), I(0, 'P(Helm) = 0,6', BOHNE)],
    476: [I(3, 'P(verspätet | Schnee) = 0,7', BSTRICH), I(0, 'P(Schnee ∩ verspätet) = 0,7', BUND), I(1, 'P(Schnee) = 0,7', BOHNE)],
    477: [I(3, 'P(Kundenkarte | zahlt mit dem Handy) = 0,4', BSTRICH), I(2, 'P(zahlt mit dem Handy ∩ Kundenkarte) = 0,4', BUND), I(0, 'P(zahlt mit dem Handy) = 0,4', BOHNE)],
    478: [I(2, 'P(fährt Zug | kommt zu spät) = 0,3', BSTRICH), I(1, 'P(kommt zu spät ∩ fährt Zug) = 0,3', BUND), I(0, 'P(kommt zu spät) = 0,3', BOHNE)],
    479: [I(1, 'P(Note 1 | liest regelmäßig) = 0,75', BSTRICH), I(0, 'P(liest regelmäßig ∩ Note 1) = 0,75', BUND), I(2, 'P(liest regelmäßig) = 0,75', BOHNE)],
    531: [Z(140, '140', 'n[1]', 'Kann es sein, dass du die Anzahl angegeben hast? Gesucht ist der Anteil: Anzahl geteilt durch die Größe der Gruppe.'),
          Z(70, '140 / 200 * 100', 'n[1] / n[0] * 100', 'Kann es sein, dass du Prozent angegeben hast? Als Wahrscheinlichkeit schreibt man den Anteil als Dezimalzahl.'),
          Z(0.3, '60 / 200', '(n[0] - n[1]) / n[0]', 'Kann es sein, dass du die gezählt hast, die nicht spazieren gehen? Gefragt ist der Anteil der Spaziergänger.')],
    107: [I(2, 'Ja, das ist dieselbe Aussage.', BSELB), I(0, 'Ja, wenn mehr als 70 Flüge gezählt wurden.', 'Prüfe: Die Zahl der gezählten Flüge ändert nicht, von welcher Gruppe die Prozentangabe spricht.'), I(1, 'Nein, es müssten dann 100 % sein.', B100)],
    481: [I(2, 'Ja, das ist dieselbe Aussage.', BSELB), I(1, 'Ja, wenn mehr als 40 Personen befragt wurden.', BZAHL), I(0, 'Nein, es müssten dann 100 % sein.', B100)],
    483: [I(1, 'Ja, das ist dieselbe Aussage.', BSELB), I(2, 'Ja, wenn mehr als 80 Personen befragt wurden.', BZAHL), I(3, 'Nein, es müssten dann 100 % sein.', B100)],
    480: [I(3, 'Nein: P(A | B) = 6/46, P(B | A) = 6/39.', BNENN), I(0, 'Ja, es geht beide Male um dieselben 6 Personen.', BZAEH), I(1, 'Ja, beide sind 6/85.', BALLE)],
    482: [I(0, 'Nein: P(A | B) = 27/58, P(B | A) = 27/70.', BNENN), I(2, 'Ja, es geht beide Male um dieselben 27 Personen.', BZAEH), I(3, 'Ja, beide sind 27/128.', BALLE)],
    532: [L(1, 10, '10', 'n[2]', BKUERZ), L(1, 1, '10 / 10', 'n[2] / n[2]', 'Kann es sein, dass du durch alle Kinder geteilt hast? Die Bedingung sind die Mädchen.'),
          L(1, 5, '25 / 5', 'n[1] / 5', 'Kann es sein, dass du den Anteil der Mädchen berechnet hast? Gefragt ist der Anteil der Tischtennis-Mädchen unter den Mädchen.')],
    485: [I(2, '19 : 28', BFUSS), I(1, '28 : 58', BZM), I(3, '58 : 19', BKEHR)],
    488: [I(1, '19 : 46', BFUSS), I(3, '46 : 83', BZM), I(2, '83 : 19', BKEHR)],
    486: [L(1, 21, '42 / 2', 'n[2] / 2', BORCH), L(1, 42, '42', 'n[2]', BKUERZ), L(1, 22, '44 / 2', 'n[1] / 2', BANT)],
    489: [L(1, 26, '26', 'n[2]', BKUERZ), L(1, 28, '56 / 2', 'n[1] / 2', BANT), L(2, 28, '56 / 2', 'n[1] / 2', BORCH)],
    487: [I(1, 'Wenn A und B unabhängig sind.', 'Prüfe an der Formel: Der Zähler ist beide Male gleich. Was muss dann für die Nenner gelten?'),
          I(2, 'Immer, es geht ja um dieselben Personen.', 'Prüfe mit einem Beispiel: 6 von 39 und 6 von 46 sind verschiedene Anteile.'),
          I(3, 'Nie.', 'Prüfe den Fall, dass beide Gruppen gleich groß sind.')],
    490: [I(2, 'P(A | B)', 'Prüfe: Wer A hat, hat sicher auch B. Wie groß ist dann der Anteil der B unter den A?'),
          I(1, 'Beide sind gleich groß.', 'Prüfe: Unter den B gibt es Personen ohne A. Kann der Anteil der A unter den B dann 1 sein?'),
          I(0, 'Das lässt sich nicht sagen.', 'Prüfe: „Alle A haben B“ legt eine der beiden Wahrscheinlichkeiten genau fest.')],
    533: [I(0, 'Kein Fehler, die Folgerung stimmt.', 'Prüfe: Von welcher Gruppe spricht die Zahl 80 %? Und über welche Gruppe urteilt die Folgerung?'),
          I(1, 'Der Anteil müsste in Prozentpunkten angegeben sein.', 'Prüfe: Es geht nicht um die Schreibweise der Zahl, sondern darum, von welcher Gruppe sie spricht.'),
          I(2, 'Es müssten 100 % sein.', B100)],
    534: [Z(60, '30 / 0.5', 'n[2] / n[0]', 'Kann es sein, dass du die Zahl für B berechnet hast? Für A brauchst du die Wahrscheinlichkeit mit A hinter dem Strich.'),
          Z(6, '30 * 0.2', 'n[2] * n[1]', 'Kann es sein, dass du malgenommen hast? 30 Personen sind 20 % der gesuchten Gruppe.'),
          Z(15, '30 * 0.5', 'n[2] * n[0]', 'Kann es sein, dass du mit 0,5 malgenommen hast? 30 Personen sind 20 % der gesuchten Gruppe.')]}}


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
