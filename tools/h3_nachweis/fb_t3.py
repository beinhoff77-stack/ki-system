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
