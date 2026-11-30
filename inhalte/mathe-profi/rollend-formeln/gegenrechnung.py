"""Gegenrechnung rollend-formeln: rechnet alle 40 Sollwerte NEU und UNABHÄNGIG von bauen.py und th_gleichungen_formeln.py nach.
Zahl- und Lückenaufgaben: Sollwert aus den Angaben des Fragetextes mit exakten Brüchen bzw. durch Suchen (Probe in der Ausgangsformel);
Auswahl: erwartete richtige Möglichkeit; Fehler-Detektiv: erwartete Fehlerzeile. Keine Aufgabe hat eine Toleranz.
Aufruf: python3 -I inhalte/mathe-profi/rollend-formeln/gegenrechnung.py   (Ausgabe endet mit „0 Abweichungen“)
"""
import glob
import json
import os
from fractions import Fraction as F

HIER = os.path.dirname(os.path.abspath(__file__))
Q = {}
for _p in sorted(glob.glob(os.path.join(HIER, "*.json"))):
    for _e in json.load(open(_p, encoding="utf-8"))["aufgaben"]:
        Q[_e["kennung"][4:]] = _e["aufgabe"]
assert len(Q) == 40, len(Q)
abw = []
D = lambda s: F(s)                      # Dezimalzahl als Text, exakt
SUCH = [F(k, 20) for k in range(-10000, 10001)]   # Suchraum für „welche Zahl erfüllt die Ausgangsformel“


def suche(bed):
    r = [x for x in SUCH if bed(x)]
    assert len(r) == 1, r
    return r[0]


def zahl(k, soll):
    q = Q[k]
    if "toleranz" in q["o"] or q["y"] != "zahl" or F(str(q["o"]["wert"])) != F(soll):
        abw.append((k, q["o"], soll))


def luecken(k, soll):
    q = Q[k]
    if q["y"] != "luecken" or [F(w) for w in q["o"]["werte"]] != [F(s) for s in soll]:
        abw.append((k, q["o"]["werte"], soll))


def auswahl(k, beginn):
    q = Q[k]
    if q["y"] != "auswahl" or not q["a"][q["o"]["index"]].startswith(beginn):
        abw.append((k, q["a"][q["o"]["index"]], beginn))


# ein_schritt
luecken("V001", [suche(lambda m: 4 * m == 28), suche(lambda m: 4 * m == 56)])
zahl("V002", suche(lambda n: D("2.5") * n == D("22.5")))
zahl("V003", suche(lambda n: n * D("0.45") == D("3.6")))
zahl("V004", suche(lambda t: t + 28 == 41))
auswahl("V005", "y = 5 · x")
zahl("V006", suche(lambda n: 6 * n == 72))
zahl("V007", suche(lambda p: 20 - p == D("3.4")))
auswahl("V008", "In Zeile 2")
# zwei_schritte
luecken("V009", [19 - 3, suche(lambda s: 3 + 2 * s == 19)])
zahl("V010", suche(lambda t: 45 + 38 * t == 235))
zahl("V011", suche(lambda n: 30 + 25 * n == 280))
zahl("V012", suche(lambda t: 24 - D("1.5") * t == D("7.5")))
auswahl("V013", "Erst G abziehen")
_p = (D("5.5") - D("3.5")) / 10
zahl("V014", D("3.5") - 10 * _p if D("3.5") - 10 * _p + 30 * _p == D("7.5") else None)
_pp = [(p, g) for p in [F(k, 2) for k in range(1, 20)] for g in [F(k, 2) for k in range(0, 40)] if g + 6 * p == 16 and g + 10 * p == 24]
luecken("V015", list(_pp[0]) if len(_pp) == 1 else [None, None])
auswahl("V016", "In Zeile 1")
# pruefen
luecken("V017", [4 * 7, 4 * 7 - 4])
zahl("V018", D("7.5") * 4)
_K = 9 + D("0.1") * 50
zahl("V019", _K / D("0.1") - 9)
zahl("V020", suche(lambda n: n > 0 and 5 * n - 8 == n))
auswahl("V021", "k = 3 und m = 2")
zahl("V022", suche(lambda a: 3 * a == 45))
zahl("V023", suche(lambda s: s > 0 and (D("3.5") + D("2.5") * s - D("2.5")) / D("3.5") == s))
auswahl("V024", "In Zeile 3")
# einsetzen
luecken("V025", [suche(lambda t: t > 0 and F(60) / t == 15), suche(lambda t: t > 0 and F(60) / (t / 60) == 15)])
zahl("V026", 90 * D("3.5"))
zahl("V027", suche(lambda m: m > 0 and F(28) / (m / 60) == 16))
zahl("V028", F(9) / D("2.5") * 4)
auswahl("V029", "45 km : 18 km/h")
zahl("V030", suche(lambda t: t > 0 and F(405) / t == F(180, 2) == F(270, 3)))
_v = F(10) / (F(50) / 60)
luecken("V031", [_v, suche(lambda m: m > 0 and F(21) / (m / 60) == _v)])
auswahl("V032", "In Zeile 1")
# geometrie
luecken("V033", [2 * 35, suche(lambda h: h > 0 and 10 * h / 2 == 35)])
zahl("V034", suche(lambda b: 13 * b == 91))
zahl("V035", suche(lambda g: g > 0 and g * 40 / 2 == 600))
zahl("V036", suche(lambda c: 7 * 4 * c == 84))
auswahl("V037", "h = 2 · A : g")
zahl("V038", suche(lambda h: h > 0 and 14 * h / 2 == 63))
luecken("V039", [9 * 4, suche(lambda h: h > 0 and 12 * h / 2 == 9 * 4)])
auswahl("V040", "In Zeile 2")

print("40 Aufgaben neu gerechnet")
for a in abw:
    print("ABWEICHUNG", *a)
print(f"{len(abw)} Abweichungen")
raise SystemExit(1 if abw else 0)
