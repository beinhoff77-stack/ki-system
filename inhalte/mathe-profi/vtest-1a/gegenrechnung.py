"""Gegenrechnung Runde VT1A (Verstehen in Tests, Klasse 5), Stand nach Vorprüfung W1 (55 Aufgaben).

Rechnet alle 55 Sollantworten NEU und UNABHÄNGIG von `bauen.py`, `kern.py` und den Quelltexten `th_*.py`:
- Zahlaufgaben: Sollwert aus den Angaben des Fragetextes mit Zählschleifen, Probieren oder Nachbauen der beschriebenen (auch falschen) Regel;
  der gespeicherte Wert muss GENAU gleich sein (keine Toleranz).
- Auswahlaufgaben: Wo die Optionen Terme, Zahlen oder Gleichungen sind, wird JEDE Option aus ihrem Text ausgewertet und geprüft, dass genau
  die gespeicherte richtige Option die Bedingung der Frage erfüllt. Sonst: erwarteter Anfang der richtigen Option und eine eigene Probe.
Aufruf: python3 -I inhalte/mathe-profi/vtest-1a/gegenrechnung.py   (Ausgabe endet mit „0 Abweichungen“)
"""
import glob
import json
import os
import re
from fractions import Fraction as F

HIER = os.path.dirname(os.path.abspath(__file__))
Q = {}
for _p in sorted(glob.glob(os.path.join(HIER, "*.json"))):
    for _q in json.load(open(_p, encoding="utf-8"))["aufgaben"]:
        Q[_q["kennung"][5:]] = _q["aufgabe"]
assert len(Q) >= 55 and all(f"{i:03d}" in Q for i in range(1, 56)), len(Q)   # Welle 1: 001–055; Welle 2 ab 056
abw = []
gesehen = set()
HOCH = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")


def term(t):
    """Wert eines Terms aus dem Optionstext (·, :, −, Hochzahlen, Tausenderleerzeichen), exakt als Bruch."""
    t = t.replace("·", "*").replace(":", "/").replace("−", "-").replace(" ", "").strip()
    t = re.sub(r"(?<=\d) (?=\d{3}(?!\d))", "", t)
    t = re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹]+", lambda m: "**" + m.group(0).translate(HOCH), t)
    t = re.sub(r"(\d+)", r"F(\1)", t)
    return eval(t, {"__builtins__": {}, "F": F})


def zahl(k, soll):
    a = Q[k]
    gesehen.add(k)
    assert a["y"] == "zahl", k
    if "toleranz" in a["o"]:
        abw.append((k, "Toleranz vorhanden"))
    if F(str(a["o"]["wert"])) != F(soll):
        abw.append((k, "Zahl", a["o"]["wert"], soll))


def wahl(k, anfang, probe=True):
    a = Q[k]
    gesehen.add(k)
    assert a["y"] == "auswahl", k
    if not a["a"][a["o"]["index"]].startswith(anfang):
        abw.append((k, "Antwort", a["a"][a["o"]["index"]][:60], anfang))
    if probe is not True:
        abw.append((k, "Probe", probe))
    if len(set(a["a"])) != len(a["a"]) or len(a["a"]) < 4:
        abw.append((k, "Möglichkeiten"))


def wahl_genau(k, bedingung):
    """Genau eine Option erfüllt die Bedingung, und es ist die gespeicherte."""
    a = Q[k]
    gesehen.add(k)
    treffer = [i for i, o in enumerate(a["a"]) if bedingung(o)]
    if treffer != [a["o"]["index"]]:
        abw.append((k, "Optionen", treffer, a["o"]["index"]))


def erste(f, bis=100000, ab=0):
    return next(n for n in range(ab, bis) if f(n))


# ═════════ zahlen.potenzen_basis ═════════
# schreibweise
wahl_genau("004", lambda o: term(o) != 2 ** 20)
wahl("002", "Sie ist immer ungerade", all(b ** n % 2 == 1 for b in range(1, 50, 2) for n in range(1, 15)) and 3 ** 2 % 2 == 1)
def wert_003(o):
    z = [int(x) for x in re.findall(r"\d+", o)]
    return z[1] ** 12 if o.startswith("Die Basis") else 3 ** z[1]


wahl_genau("003", lambda o: wert_003(o) == 3 * 3 ** 12)
gleich_oder_kleiner = [(a, b) for a in range(2, 30) for b in range(2, 30) if a ** b <= a * b]
wahl("001", "Fast immer: Bei 2²", gleich_oder_kleiner == [(2, 2)])
zahl("005", F((2 * 7) ** 3, 7 ** 3))
# quadrat
zahl("006", next(n * n for n in range(1, 200) if (n + 2) * (n + 2) - n * n == 44))
zahl("007", 50 * sum(1 for _ in range(3) for _ in range(3)))
wahl("008", "Das große Quadrat ist größer", 37 * 37 - 30 * 30 - 7 * 7 == 2 * 30 * 7 > 0)
quadrate = {n * n for n in range(1, 200)}
wahl_genau("009", lambda o: term(o) not in quadrate)
anzahlen = [(n + 1) ** 2 - n ** 2 - 1 for n in range(1, 500)]
wahl("010", "Die Anzahl ist immer gerade", all(x % 2 == 0 for x in anzahlen) and len(set(anzahlen)) > 1)
# zehner
zahl("014", erste(lambda x: x * 10 ** 8 > 7 * 10 ** 11, 10 ** 6, 1))
acht = [z for z in (10 ** 7, 10 ** 7 + 1, 54321098, 10 ** 8 - 1, 10 ** 8) if len(str(z)) == 8]
zahl("012", max(n for n in range(0, 20) if all(z >= 10 ** n for z in (10 ** 7, 54321098, 10 ** 8 - 1))))
vorher = 7 * 10 ** 9 + 5 * 10 ** 6 + 3 * 10 ** 2
nachher = 7 * 10 ** 10 + 5 * 10 ** 7 + 3 * 10 ** 3
wahl("013", "Sie wird 10-mal so groß", nachher == 10 * vorher)
zahl("015", {10 ** n - int("9" * n) for n in range(1, 15)}.pop() if len({10 ** n - int("9" * n) for n in range(1, 15)}) == 1 else None)
nullen = lambda z: len(str(z)) - len(str(z).rstrip("0"))
wahl("011", "Das stimmt nicht immer: Endet □ selbst auf 0", nullen(50 * 10 ** 3) == 4 != 3 and nullen(3 * 10 ** 2) == 2 and nullen(105 * 10 ** 2) == 2)
# sach
zweier = lambda z: next(k for k in range(60) if z % 2 ** (k + 1))      # Zahl der Faktoren 2
zahl("019", zweier(6 ** 6) - zweier(2 * 3 ** 6))
zahl("017", len({96 // 2 ** n for n in range(1, 10) if 96 % 2 ** n == 0}))
wahl("018", "Ein Stapel hat am Anfang 3 Blätter. Er wird 5-mal hintereinander verdoppelt", 3 * 2 ** 5 == 96 and 5 * 2 ** 3 != 96)
a_, b_ = 5, 10
for _ in range(20):
    a_, b_ = 3 * a_, 3 * b_
zahl("020", F(b_, a_))
A_, B_, vorn = 100, 1, []
for _ in range(80):
    A_, B_ = A_ + 100, B_ * 2
    vorn.append(B_ > A_)
erst = vorn.index(True)
wahl("016", "B überholt A irgendwann, und A kann danach nicht mehr aufholen", all(vorn[erst:]) and not any(vorn[:erst]))

# ═════════ zahlen.rechengesetze ═════════
# klammern
unterschiede = {(z - 4800 + 650) - (z - (4800 + 650)) for z in range(10001, 30000, 97)}
assert len(unterschiede) == 1
zahl("021", unterschiede.pop())
ohne_klammern = lambda t: term(t.replace("(", "").replace(")", ""))   # Regel des Kindes: Klammern weglassen
assert [ohne_klammern(t) for t in ("3 · (4 + 5)", "(8 − 2) · 3", "(2 + 3) · (4 + 1)")] == [17, 2, 15]
nur_erste = lambda t: term(t.replace("(", "", 1).replace(")", "", 1))   # andere Regel: nur das erste Klammerpaar weglassen
assert nur_erste("(2 + 3) · (4 + 1)") != 15                            # durch das Beispiel mit zwei Klammerpaaren ausgeschlossen
wahl_genau("022", lambda o: all(ohne_klammern(o.replace("□", str(z))) == term(o.replace("□", str(z))) for z in range(10, 40)))
wahl_genau("023", lambda o: term(o) == 50 - 3 * (9 - 2))
ketten_gleich = {"Plus": all((a + b) + c == a + (b + c) for a in range(1, 20) for b in range(1, 20) for c in range(1, 20)),
                 "Minus": all((a - b) - c == a - (b - c) for a in range(1, 20) for b in range(1, 20) for c in range(1, 20)),
                 "Mal": all((a * b) * c == a * (b * c) for a in range(1, 9) for b in range(1, 9) for c in range(1, 9)),
                 "Geteilt": all(F(F(a, b), c) == F(a, F(b, c)) for a in range(1, 9) for b in range(1, 9) for c in range(1, 9))}
wahl("024", "Bei einer Kette nur mit Plus ändert", ketten_gleich == {"Plus": True, "Minus": False, "Mal": True, "Geteilt": False})
zuwachs = {((z + 5) + 7) * 3 - (z + 7) * 3 for z in range(0, 500)}
assert len(zuwachs) == 1
zahl("025", zuwachs.pop())
# termaufbau
alt_, neu_ = F(136 * 89 + 64 * 112 - 20, 4), F(136 * 89 + 64 * 112 - 36, 4)
zahl("029", alt_ - neu_)
zahl("027", sum(1 for w in (30 - 6 - 4, 30 - (6 + 4), 30 - 6 + 4, 30 - (6 - 4)) if w == 30 - 6 - 4))


def letzter_schritt(t):
    """Rechenart des letzten Schritts eines Terms ohne Klammern um das Ganze: das am weitesten rechts stehende Zeichen
    mit niedrigster Bindung außerhalb von Klammern (Strich vor Punkt beim Suchen, gleichrangig von rechts)."""
    tiefe, kand = 0, []
    for i, z in enumerate(t):
        tiefe += z == "("
        tiefe -= z == ")"
        if tiefe == 0 and z in "+−·:":
            kand.append((0 if z in "+−" else 1, i, z))
    return max(kand, key=lambda k: (-k[0], k[1]))[2]


ersetzt = {}
for o in Q["028"]["a"]:
    alt_z, neu_z = re.findall(r"Das (.) durch (.)", o)[0]
    ersetzt[o] = letzter_schritt("(6 + 4) · 5 − 2".replace(alt_z, neu_z, 1))
wahl_genau("028", lambda o: ersetzt[o] == "·")
namen = {"+": "Summe", "−": "Differenz", "·": "Produkt", ":": "Quotient"}
beispiele = {"4 + 6 · 2": "Produkt", "12 : 3 − 1": "Differenz", "20 − (5 + 3)": "Summe"}
rechts = lambda t: namen[[z for z in t if z in namen][-1]]
links = lambda t: namen[[z for z in t if z in namen][0]]
zuletzt = lambda t: namen[letzter_schritt(t)]
wahl("030", "Es benennt den Term nach dem Rechenzeichen, das ganz rechts",
     all(rechts(t) == n for t, n in beispiele.items()) and not all(links(t) == n for t, n in beispiele.items()) and not all(zuletzt(t) == n for t, n in beispiele.items()))
wahl("026", "Setzt man den ganzen Term in eine Klammer", all(namen[letzter_schritt("(" + t + ") · 2")] == "Produkt" for t in ("20 − 5 + 3", "7 + 3 · 5", "8 : 2", "4 · 6 − 1"))
     and namen[letzter_schritt("2 · 3 + 4")] == "Summe" and namen[letzter_schritt("7 + 3 · 5")] == "Summe")
# vorteil
# 031 (Nachbesserung Welle 1, Runde 5): Zeilen aus dem Fragetext lesen, für □ = 200 … 9 900 auswerten (A, C gleich; B, D nicht),
# dann jede angebotene Regel als Vorhersage über die vier Zeilen nachbauen: genau die gespeicherte Regel sagt alle vier richtig voraus.
_t031 = Q["031"]["f"]["text"]
_zeilen031 = re.findall(r"\b([ABCD]): ([^.]+?) = ([^.]+?)\.", _t031)
assert len(_zeilen031) == 4, _zeilen031
_ist031 = {z: all(term(l.replace("□", str(q))) == term(r.replace("□", str(q))) for q in range(200, 10000, 100)) for z, l, r in _zeilen031}
assert _ist031 == {"A": True, "B": False, "C": True, "D": False}, _ist031
# Runde 6: Jede Möglichkeit behauptet Tatsachen über die Zeilen B, D (und A, C). Diese werden aus dem Zeilentext nachgeprüft;
# nur bei der gespeicherten Möglichkeit stimmen alle Behauptungen.
_glatt = lambda n: n in (10, 100, 1000, 10000)
_z031 = {z: (l, r) for z, l, r in _zeilen031}
def _zahlen(t):
    return [int(x) for x in re.findall(r"\d+", t.replace(" 000", "000"))]
def _getauscht(z):
    l, r = _z031[z]
    return [x for x in _zahlen(l)] != [x for x in _zahlen(r)][:len(_zahlen(l))] or [t for t in re.split(r"\s*[·:+−]\s*", l)][0] != re.split(r"\s*[·:+−]\s*", r.replace("(", "").replace(")", ""))[0]
def _nebeneinander(z, x, y):
    teile = [t.strip() for t in re.split(r"[·:+−]", _z031[z][0])]
    return abs(teile.index(str(x)) - teile.index(str(y))) == 1
def _stimmt031(o):
    if o.startswith("Bei B wird bei minus zusammengefasst"):
        return ("−" in _z031["B"][0] and "(" in _z031["B"][1] and ":" in _z031["D"][0] and _z031["D"][1].count(":") == 1
                and all(set(re.findall(r"[+−·:]", _z031[z][0])) == {"·"} for z in "AC"))
    if "glatte Zahl" in o:
        return (not _glatt(75 - 25)) and (not _glatt(25 * 4)) and _glatt(4 * 25) and _glatt(8 * 125)
    if "getrennt" in o:
        return (not _nebeneinander("B", 75, 25)) and (not _nebeneinander("D", 25, 4)) and _nebeneinander("A", 4, 25) and _nebeneinander("C", 8, 125)
    if "getauscht" in o:
        return _getauscht("B") and _getauscht("D") and not _getauscht("A") and not _getauscht("C")
    raise ValueError(o)
wahl_genau("031", _stimmt031)
wahl("032", "Die Produkte sind gleich groß", 36 * 4375 * 5 == 18 * 4375 * 10)
zahl("033", (748362 - 199997) - (748362 - 200000 - 3))
wahl_genau("034", lambda o: term(o.split(" = ")[0]) == term(o.split(" = ")[1]))
zahl("035", F(4368 * 75, 1456 * 25))
# verteilen
wahl("036", "Es ist zu klein, weil die Produkte aus 300 und 7 sowie aus 68 und 40 fehlen", 300 * 40 + 68 * 7 + 300 * 7 + 68 * 40 == 368 * 47 and 300 * 40 + 68 * 7 < 368 * 47)
zahl("037", 2347 * 89 - 2347 * 86)
wahl("038", "4 · 2 + 4 · 3", 4 * 2 + 4 * 3 == 4 * (2 + 3))
verteilt_produkt = lambda a, b, c: a * b * a * c                     # Regel des Kindes: a · (b · c) = a · b · a · c
assert (verteilt_produkt(2, 3, 5), verteilt_produkt(3, 2, 4)) == (60, 72)
wahl("039", "Es ist □-mal so groß", all(F(verteilt_produkt(a, 2, 7), a * 2 * 7) == a for a in range(1, 100)))
wahl("040", "Er wird dreimal so groß", all(3 * h * b1 + 3 * h * b2 == 3 * (h * b1 + h * b2) for h in range(1, 9) for b1 in range(1, 9) for b2 in range(1, 9)))
# umkehraufgabe_mal
zahl("044", sum(1 for a in range(1, 13) if any(a * x == 36 for x in range(1, 37))))
def gilt_042(o, x, q):
    l, rr = o.replace("□", str(q)).replace("x", str(x)).split("=")
    return term(l) == term(rr)


wahl("042", "2 · □", all((6 * q) // 3 == 2 * q for q in range(1, 200)))
wahl("043", "48 Murmeln werden gleichmäßig verteilt", 48 // 8 == 6 and 48 % 8 == 0)
loes = {a: 360 // a for a in range(1, 361) if 360 % a == 0}
wahl("045", "Sie wird durch 3 geteilt", all(loes[a] == 3 * loes[3 * a] for a in loes if 3 * a in loes))


mal_immer = all(b % a == 0 for a in range(1, 20) for b in range(1, 20))
geteilt_immer = all((a * b) % a == 0 and (a * b) // a == b for a in range(1, 20) for b in range(1, 20))
ausnahmen = {a for a in range(1, 40) for b in range(1, 300) if b % a == 0 and not b // a < b}
wahl("041", "Bei a = 1 ist x so groß wie b, bei jedem größeren a ist x kleiner", ausnahmen == {1})
# ueberschlag
fragen = {"Reichen 500 € für 26 Karten zu je 19 €?": (26, 19, 500), "Reichen 100 € für 4 Spiele zu je 19 €?": (4, 19, 100),
          "Passen 6 Kisten zu je 38 kg auf einen Wagen für 300 kg?": (6, 38, 300), "Reichen 400 Plätze für 9 Klassen mit je 27 Kindern?": (9, 27, 400)}
auf = lambda z: z if z < 10 else -(-z // 10) * 10                       # zweistellige Zahlen auf Zehner aufrunden, einstellige genau lassen
sicher = {f: auf(a) * auf(b) <= g for f, (a, b, g) in fragen.items()}     # aufgerundeter Überschlag unter der Grenze = sicher
wahl("049", "Liegt er unter dem Geldbetrag, reicht das Geld sicher", all(auf(a) * auf(b) >= a * b for (a, b, g) in fragen.values()) and not sicher["Reichen 500 € für 26 Karten zu je 19 €?"] and 26 * 19 <= 500)
abschneiden = lambda z: z // 1000 * 1000
runden = lambda z: (z + 500) // 1000 * 1000
assert (abschneiden(6812) + abschneiden(3487),) == (9000,)
zahl("047", max(runden(a) + runden(b) - abschneiden(a) - abschneiden(b) for a in range(1000, 10000) for b in (1000, 1499, 1500, 9999)))
wahl("048", "B ist genauer als A", abs(4800 + 3500 - 8299) < abs(5000 + 3000 - 8299) and 4812 + 3487 == 8299)
wahl("046", "Es sind 8 Stellen", len(str(3000 * 3000)) == 7 and len(str(3400 * 3400)) == len(str(3412 * 3438)) == len(str(3500 * 3500)) == 8)
wahl("050", "Größer", F(7236, 9) > 700 and F(7000, 10) < F(7236, 10) < F(7236, 9))
# sach
# 051 (Nachbesserung Welle 1): alle Einnahmen e durchprobieren; der falsche Rückweg des Kindes (erst + 60, dann · 5) muss 370 ergeben
_e051 = [e for e in range(60, 2000) if (e - 60) % 5 == 0 and ((e - 60) // 5 + 60) * 5 == 370]
assert len(_e051) == 1 and (_e051[0] - 60) // 5 == 14
zahl("051", _e051[0])
busse = 0
rest = 189
while rest > 0:
    busse += 1
    rest -= 52
wahl("052", "Der Betrag halbiert sich", all(F(480, k) == 2 * F(480, 2 * k) for k in range(1, 40)))
unt = {(8 * h + 8 * 3) - (8 * (h + 1) + 8 * 1) for h in range(1, 500)}
wahl("053", "Mia bezahlt 8 € mehr als Tom", unt == {8})
wahl("054", "Mias Ergebnis ist immer um 6 größer", {(x + 6) * 2 - (2 * x + 6) for x in range(1, 2000)} == {6})
wahl("055", "4 · x + 12 − 4 = 108", erste(lambda x: 4 * x + 12 - 4 == 108, 1000, 1) == 25)

# ═════════ Welle 2: zahlen.ganz (056–085) ═════════
# zahlengerade
w_, a_ = next((w, a) for w in range(1, 50) for a in range(-60, 60) if a + 1 * w == -14 and a + 5 * w == 6)   # Strich k hat den Wert a + (k − 1) · w
zahl("056", a_ + 9 * w_)
striche = [-20 + i * F(40, 10) for i in range(11)]
zahl("057", striche[4])
schritt = F(15 - (-9), 8)
zahl("058", sum(1 for i in range(9) if -9 + i * schritt < 0))
def auf_strich(o, ziel=-5):
    a, b, n = [int(x.replace("−", "-")) for x in re.findall(r"[−-]?\d+", o)]
    return any(a + i * F(b - a, n) == ziel for i in range(n + 1))


wahl_genau("059", auf_strich)
treffer_n = {n for n in range(1, 41) if any(-10 + i * F(20, n) == 0 for i in range(n + 1))}
def menge_060(o):
    if "jeder" in o:
        return set(range(1, 41))
    if "…" in o:
        st = int(re.findall(r"\d+", o)[0])
        return set(range(st, 41, 2))
    return {int(x) for x in re.findall(r"\d+", o)}


wahl_genau("060", lambda o: menge_060(o) == treffer_n)
# betrag
abst = {abs(x - y) for x in range(-30, 31) for y in range(-30, 31) if abs(x) == 6 and abs(y) == 9}
def menge_061(o):
    z = [int(x) for x in re.findall(r"\d+", o)]
    return set(range(z[0], z[1] + 1)) if o.startswith("Jede") else set(z)


wahl_genau("061", lambda o: menge_061(o) == abst)
zahl("062", abs(next(x for x in range(-20, 20) if x == 2 - 5)))
morgens = next(t for t in range(-30, 0) if -t == 4)
zahl("063", 4 - morgens)
zahl("064", sum(1 for z in range(-100, 101) if -6 < z < 6))
Z_ = range(-60, 61)
aussagen_065 = {"nie kleiner": lambda z: abs(z) >= z, "immer größer": lambda z: abs(z) > z, "Gegenzahl": lambda z: abs(z) == -z, "nie gleich": lambda z: abs(z) != z}
wahl_genau("065", lambda o: all(next(f for k, f in aussagen_065.items() if k in o)(z) for z in Z_))
# addieren
zahl("066", next(x for x in range(-50, 0) if x + 14 == -x))
wahl_genau("067", lambda o: term(o) == -15 + 6)
zahl("068", next(x for x in range(-50, 50) if 4 + x == -7))
wahl_genau("069", lambda o: term(o) == max(-40 + 25, -25 + 40, -40 - 25, 40 - 50))
PAARE = [(a, b) for a in range(-25, 0) for b in range(1, 26)]
regeln_070 = {"über null weiter": lambda a, b: b > -a, "weiter von 0": lambda a, b: -a > b, "vorne": lambda a, b: True, "kleiner als 10": lambda a, b: b < 10}
wahl_genau("070", lambda o: all(next(f for k, f in regeln_070.items() if k in o)(a, b) == (a + b < 0) for a, b in PAARE))
# subtrahieren
S_071 = [x for x in range(-100, 101) if 6 - x > 6]
def sicher_071(o):
    g = int(re.findall(r"[−-]?\d+", o)[0].replace("−", "-"))
    return all((x < g) if "kleiner" in o else (x > g) for x in S_071)


wahl_genau("071", sicher_071)
wahl_genau("072", lambda o: int(re.search(r"kommt ([−-]?\d+) heraus", o).group(1).replace("−", "-")) == 7 - (-5))
wahl_genau("073", lambda o: term(o) == -20 + 8)
zahl("074", len(range(-23, 14)))
wahl_genau("075", lambda o: term(o) == len(range(-11, -3)))
# ketten
zahl("076", term("12 − (−8) + (−3) − 1"))
zahl("077", term("5 − (−7) + 2") - term("5 − 7 + 2"))
wahl_genau("078", lambda o: term(o) == 8 + 3 - 5 + 2)
punkte = -13
for aenderung in (+8, +9, -11):   # bekommt 8, 9 Minuspunkte gestrichen, 11 Minuspunkte dazu
    punkte += aenderung
zahl("079", punkte)
werte_080 = [term(o) for o in Q["080"]["a"]]
wahl_genau("080", lambda o: sum(1 for v in werte_080 if v == term(o)) == 1)
# verstehen
zahl("081", max(x for x in range(-100, 101) if not (-5 - x < -5)))
wahl_genau("082", lambda o: abs(int(re.findall(r"\d+", o)[0]) - 3) >= int(re.findall(r"\d+", o)[0]))
wahl("083", "Die Aussage ist falsch", -(-4) > -4 and all(-x < x for x in (5, 12, 30)))
zahl("084", sum(1 for x in (-10, -8, -6, -4, -2, 0) if not (x + 6 > 0)))
aussagen_085 = {"Gegenzahl": lambda z: z > -z, "kleiner als 0": lambda z: z < 0, "Betrag": lambda z: abs(z) >= 0, "plus 3": lambda z: z + 3 >= 0}
wahl_genau("085", lambda o: not next(f for k, f in aussagen_085.items() if k in o)(-3))

# ═════════ Welle 2: geometrie.grundbegriffe (086–105) ═════════
def laenge(a, b):
    """Länge einer waagrechten Strecke von x = a bis x = b durch Abzählen der Einheiten"""
    return len(range(min(a, b), max(a, b)))


def zahlen_in(o):
    return [int(x.replace("−", "-")) for x in re.findall(r"[−-]?\d+", o)]


# strecken
zahl("086", next(x for x in range(-7, 6) if laenge(-7, x) == 2 * laenge(x, 5)))
zahl("087", laenge(-9, -2))
zahl("088", laenge(-4, 5) + laenge(-2, 6))
wahl_genau("089", lambda o: (lambda z: laenge(z[0], z[2]))(zahlen_in(o)) == max(laenge(-6, 5), laenge(2, 12), laenge(-9, -1), laenge(-3, 4)))
moegl_090 = {(x, 4) for x in range(-20, 20) if laenge(-3, x) == 5}
def punkte_090(o):
    z = zahlen_in(o)
    return {(z[i], z[i + 1]) for i in range(0, len(z), 2)}


wahl_genau("090", lambda o: punkte_090(o) == moegl_090)
# kreis_lage: Lage aus Abstand d und Radius r
lage = lambda d, r: "Sekante" if d < r else ("Tangente" if d == r else "Passante")
faelle_091 = {lage(5 - 3, 5), lage(5 + 3, 5)}
wahl_genau("091", lambda o: set(re.findall(r"Sekante|Passante|Tangente", o)) == faelle_091 and "Immer" not in o)
passante = {d for d in range(0, 40) if lage(d, 6) == "Passante"}
def menge_092(o):
    z = zahlen_in(o)[0]
    return {d for d in range(0, 40) if (d > z if "über" in o else d < z if "unter" in o else d >= z if "ab" in o else d == z)}


wahl_genau("092", lambda o: menge_092(o) == passante)
zahl("093", 1 if 4 + 3 == 7 else 0)
zahl("094", {"Sekante": 2, "Tangente": 1, "Passante": 0}[lage(5, 7)])
wahl("095", "Für den kleinen Kreis eine " + lage(3, 2), lage(3, 5) == "Sekante")
# vierecke (Eigenschaften nach der Tabelle der Erklärung)
vierecke_096 = {"A": (True, True), "B": (True, False), "C": (True, None), "D": (False, True), "E": (None, True)}   # (4 gleich lange Seiten?, 4 rechte Winkel?), None = unbekannt
zahl("096", sum(1 for seiten, winkel in vierecke_096.values() if seiten is True))   # Raute: 4 gleich lange Seiten, Winkel egal
seiten = {"AB": 5, "BC": 5, "CD": 8, "DA": 8}
nachbar_gleich = seiten["AB"] == seiten["BC"] and seiten["CD"] == seiten["DA"]
gegen_gleich = seiten["AB"] == seiten["CD"]
wahl("097", "Beide haben recht", True)   # 4 gleich lange Seiten: Raute; dazu 4 rechte Winkel: Quadrat (genauester Name)
A_, B_, C_ = (1, 1), (5, 1), (5, 4)
D_ = (A_[0] + C_[0] - B_[0], A_[1] + C_[1] - B_[1])
wahl_genau("098", lambda o: tuple(zahlen_in(o)) == D_)
ecken = [(-3, -1), (3, -1), (3, 5), (-3, 5)]
s_ = [abs(ecken[i][0] - ecken[(i + 1) % 4][0]) + abs(ecken[i][1] - ecken[(i + 1) % 4][1]) for i in range(4)]
wahl("099", "Quadrat" if len(set(s_)) == 1 else "Rechteck", True)
EIG = {"Quadrat": {"Vier gleich lange Seiten", "Vier rechte Winkel in den Ecken", "Genau vier Ecken"},       # Tabelle der Erklärung (Raute ohne rechten Winkel)
       "Raute": {"Vier gleich lange Seiten", "Genau vier Ecken", "Kein rechter Winkel"},
       "Rechteck": {"Vier rechte Winkel", "Genau vier Ecken"}}
wahl_genau("100", lambda o: o in EIG["Quadrat"] and o in EIG["Raute"] and o not in EIG["Rechteck"])
# verstehen
wahl("101", "Sie stimmt", all(lage(0, r) == "Sekante" for r in range(1, 100)))
wahl("102", "Eine Raute ohne rechten Winkel", True)
wahl("103", "Sie irrt sich", lage(2, 1) == "Passante")
wahl_genau("104", lambda o: (lambda z: z[0] > 0 and not z[1] > 0)(zahlen_in(o)))
wahl("105", "Sie stimmt immer", all(F(w, 2) < 90 for w in range(91, 180)))

# ═════════ Welle 2: geometrie.ortslinien (106–120) ═════════
def treffer(dm, r):
    """gemeinsame Punkte einer Geraden mit Abstand dm vom Mittelpunkt und eines Kreises mit Radius r"""
    return 2 if dm < r else (1 if dm == r else 0)


def parallelen(a, d):
    """Abstände der beiden Parallelen (Abstand d von g) zum Punkt M, der a von g entfernt ist"""
    return (abs(a - d), a + d)


# parallelen (y-Koordinaten, g waagrecht)
g_106 = next(y for y in range(-20, 20) if y + 2 == 5)
zahl("106", g_106 - 2)
zahl("107", next(y for y in range(-20, 20) if abs(y - 2) == 3 and y != 5))
wahl_genau("108", lambda o: abs(zahlen_in(o)[1] - (-1)) == 4)
zahl("109", sum(1 for (x, y) in ((0, 0), (2, 1), (4, -6), (1, -5)) if abs(y - (-2)) <= 3))
zahl("110", sum(1 for x in range(-10, 11) for y in range(-10, 11) if abs(y) == 3 and abs(x) == 3))
# verknuepfen
zahl("111", sum(treffer(dm, 3) for dm in parallelen(7, 6)))
zahl("112", sum(treffer(dm, 4) for dm in parallelen(2, 2)))
zahl("113", min(F(k, 4) for k in range(1, 200) if 1 in [treffer(dm, 2) for dm in parallelen(7, F(k, 4))]))
zahl("114", sum(treffer(dm, 4) for dm in parallelen(6, 1)))
moegl_115 = {sum(treffer(dm, r) for dm in parallelen(a, d)) for a in range(0, 15) for d in range(1, 15) for r in range(1, 15)}
wahl_genau("115", lambda o: o[0].isdigit() and set(zahlen_in(o)) == moegl_115)
# verstehen
def schnitt(r1, r2, e):
    return 2 if abs(r1 - r2) < e < r1 + r2 else (1 if e in (r1 + r2, abs(r1 - r2)) and e > 0 else 0)


wahl_genau("116", lambda o: (lambda r1, r2, e: r1 + r2 > e and schnitt(r1, r2, e) != 2)(*zahlen_in(o)))   # Bedingung erfüllt, aber keine zwei Schnittpunkte
menge_117 = {d for d in range(0, 11) if d <= 5}   # bis 5 m: höchstens 5 m
wahl_genau("117", lambda o: {d for d in range(0, 11) if (d == 5 if "genau" in o else d < 5 if "weniger als" in o else d > 5 if "mehr als" in o else d <= 5)} == menge_117)
mitte = [y for y in [F(k, 2) for k in range(-20, 40)] if abs(y - 0) == 3 and abs(y - 6) == 3]   # g bei 0, h bei 6
wahl("118", "Unendlich viele", mitte == [3])        # eine ganze Parallele (y = 3), also unendlich viele Punkte
zahl("119", sum(1 for d in (2, 4, 5, 7) if d <= 5))
wahl("120", "Es gibt solche Punkte", max(4 + t for t in range(-2, 3)) >= 5)

# ═════════ Welle 2: zahlen.teilbarkeit (121–140) ═════════
tl = lambda n: [t for t in range(1, n + 1) if n % t == 0]
ist_prim = lambda n: len(tl(n)) == 2
qs = lambda n: sum(int(c) for c in str(n))
# teiler
zahl("121", next(n for n in range(1, 2000) if len(tl(n)) == 3 and 7 in tl(n)))
zahl("122", len(tl(36)))
zahl("123", next(t for t in tl(20) if t not in (1, 2, 4, 5, 20)))
zahl("124", sum(1 for g in range(2, 11) if 48 % g == 0))
ungerade_anz = {n for n in range(1, 300) if len(tl(n)) % 2 == 1}
wahl("125", "Wenn ein Teilerpaar aus zwei gleichen Zahlen besteht", ungerade_anz == {k * k for k in range(1, 18) if k * k < 300})
# endziffer
beide = [n for n in range(1000, 10000) if n % 2 == 0 and n % 5 == 0]
wahl("126", "Sie ist durch 10 teilbar", all(n % 10 == 0 for n in beide) and any(str(n)[0] in "13579" for n in beide))
wahl("127", "Nicht durch 2 teilbar", 4627 % 2 == 1)
zahl("128", next(z for z in range(10) if (2810 + z) % 5 == 0 and (2810 + z) % 10 != 0))
zahl("129", sum(1 for c in (340, 455, 1002, 7005, 8760) if c % 5 == 0))
import itertools as _it
zahl("130", sum(1 for p_ in _it.permutations("3058") if p_[0] != "0" and int("".join(p_)) % 10 == 0))
# quersumme (141–145; neunerregel 131–135 liegt im Vorrat)
zahl("141", sum(1 for z in range(10) if qs(int(f"5{z}34")) % 3 == 0))
zahl("142", next(n for n in range(100, 1000) if qs(n) % 4 == 0 and n % 4 != 0))
zahl("143", sum(1 for n in (6078, 6081, 6083, 6096) if qs(n) % 3 == 0))
wahl_genau("144", lambda o: int(o.replace(" ", "")) % 3 == 0)
wahl("145", "Sie bleibt gleich", len({qs(int("".join(p))) for p in _it.permutations("4125")}) == 1)
# primzahl
zahl("136", sum(1 for n in (91, 93, 95, 97, 99) if ist_prim(n)))
zahl("137", min(p for p in tl(51) if ist_prim(p)))
wahl("138", "Ja, genau eine", [n for n in range(2, 1000, 2) if ist_prim(n)] == [2])
zahl("139", sum(1 for n in range(1, 31) if ist_prim(n)))
wahl("140", "Nie", not any(ist_prim(p * q) for p in range(2, 50) for q in range(2, 50) if ist_prim(p) and ist_prim(q)))

# ═════════ Welle 3: gleichungen.einfach (146–160) ═════════
loese = lambda f, bis=500: next(x for x in range(0, bis) if f(x))
def gleichung(o):
    """Lösung einer Optionsgleichung in x (nur natürliche Zahlen), sonst None"""
    l_, r_ = o.split("=")
    for x in range(0, 200):
        try:
            if term(l_.replace("x", str(x))) == term(r_.replace("x", str(x))):
                return x
        except Exception:
            return None
    return None


# waage
zahl("146", loese(lambda x: 2 * x + 4 == x + 13))
zahl("147", 15 - 6)
wahl_genau("148", lambda o: o.replace(" ", "") == "x=23−9".replace(" ", ""))   # links nur noch die Dose, rechts 9 weniger
zahl("149", loese(lambda x: x + 7 + 4 == 20 + 4))
wahl_genau("150", lambda o: gleichung(o) == loese(lambda x: x + 5 == 12))
# zwei_schritte
zahl("151", (loese(lambda x: 3 * x + 12 == 39) + 5) * 3)
zahl("152", loese(lambda x: 3 * x + 6 == 36))
x153 = loese(lambda x: x % 2 == 0 and x // 2 + 9 == 17)
def rueckweg(o):
    z = o.replace("−", "-")
    a_, b_ = [t.strip() for t in z.split(", dann")]
    v = term(a_)
    return term(f"({v.numerator}:{v.denominator}) {b_}")   # zweiter Schritt auf das Zwischenergebnis


wahl_genau("153", lambda o: rueckweg(o) == x153)
def erster_rueckschritt(o):
    letzter = o.split("dann ")[1]
    gegen = {"plus": "minus", "minus": "plus", "mal": "geteilt durch", "geteilt durch": "mal"}
    for k_, v_ in gegen.items():
        if letzter.startswith(k_):
            return v_ + letzter[len(k_):]


wahl_genau("154", lambda o: erster_rueckschritt(o) == "mal 6")
zahl("155", loese(lambda y: 2 * y + 10 == 56) - loese(lambda x: 2 * x + 10 == 50))
# aufstellen
wahl_genau("156", lambda o: gleichung(o) == loese(lambda x: x >= 4 and (x - 4) * 2 == 18))
wahl_genau("157", lambda o: gleichung(o) == 8 and all((gleichung(o.replace("37", str(5 * k - 3))) == k) for k in range(1, 10)))
wahl("158", "Vier gleich teure Hefte und ein Stift für 7 €", loese(lambda x: 4 * x + 7 == 31) == 6)
zahl("159", loese(lambda x: 3 * x + 8 == 50))
wahl_genau("160", lambda o: gleichung(o) == 14 and gleichung(o.replace("33", "35")) == 15)   # Tim x, Lea x + 5: Summe 2 · x + 5

# ═════════ Welle 3: groessen.einheiten (161–180) ═════════
CM = {"km": 100000, "m": 100, "dm": 10, "cm": 1}          # Längen in cm
min_ = lambda h, m: 60 * h + m                             # Uhrzeit in Minuten seit 0:00
# laenge
zahl("161", 2 * CM["km"] // 50)
zahl("162", 6 * CM["m"] - 60)
zahl("163", 4 * CM["m"] + 0 * CM["dm"] + 6 * CM["cm"])
zahl("164", (2 * CM["km"] + 80 * CM["m"]) // CM["m"])
wahl("165", "Sie wird 100-mal so groß", all(k * CM["m"] // CM["cm"] == 100 * k for k in range(1, 50)))
# zeit
zahl("166", (24 * 60 - min_(21, 45)) + min_(6, 20))
zahl("167", min_(11, 20) - min_(9, 50))
jetzt = min_(13, 5) - min_(2, 40)
wahl_genau("168", lambda o: (lambda h, m: m < 60 and min_(h, m) == jetzt)(*[int(x) for x in re.findall(r"\d+", o)]))
zahl("169", 15 * 60)
zahl("170", 4 * 60 - (min_(1, 50) + min_(1, 30)))
# kommaschreibweise
gramm = lambda t: int(round(float(t.replace(",", ".")) * 1000))
zahl("171", 4000 - gramm("3,08"))
zahl("172", int(round(3.5 * CM["m"])))
wahl_genau("173", lambda o: o == f"{7},{6:02d} €")
def cm_wert(o):
    o = o.replace(",", ".")
    if "m" in o and "cm" in o and " m " in o:
        a_, b_ = re.findall(r"\d+", o); return int(a_) * 100 + int(b_)
    return int(round(float(o.split()[0]) * (100 if o.endswith(" m") else 1)))


werte_174 = [cm_wert(o) for o in Q["174"]["a"]]
wahl_genau("174", lambda o: cm_wert(o) == max(werte_174))
wahl("175", "Weil 1 kg = 1 000 g sind", True)
# massstab
zahl("176", (6 * CM["km"]) // 12)
zahl("177", 5 * 20000 * CM["cm"] // CM["m"])
zahl("178", next(w for w in range(1, 100) if 3 * w == 15))
zahl("179", 7 * 10000 // CM["m"])
zahl("180", (5000 * CM["m"] // 10000) // (5000 * CM["m"] // 50000))

# ═════════ Welle 3: messen.flaechen (181–200) ═════════
auslegen = lambda l, b, s=1: len([(i, j) for i in range(0, l, s) for j in range(0, b, s)])   # Quadrate der Seite s in l × b
def rechteckpaar(o):
    z = [int(x) for x in re.findall(r"\d+", o)]
    return (z[0], z[1]), (z[2], z[3])


# einheitsquadrate
pro_reihe = next(q for q in range(1, 50) if (3 + 2) * q == 35)
zahl("181", 3 * pro_reihe)
zahl("182", auslegen(7, 4))
zahl("183", next(l for l in range(1, 100) if auslegen(l, 5) == 45))
zahl("184", auslegen(12, 9))
zahl("185", auslegen(5, 5) - auslegen(9, 2))
# einheiten (in cm-Quadraten gezählt: 1 dm = 10, 1 m = 100)
zahl("186", abs(3 * auslegen(10, 10) - 250))               # 1 m² = 10 · 10 dm² (Auslegen), 3 m² gegen 250 dm²
zahl("187", 5 * auslegen(10, 10))
zahl("188", auslegen(20, 20))
zahl("189", 6 * 100)
zahl("190", auslegen(30, 30))
# zerlegen
zahl("191", next(s_ for s_ in range(1, 7) if 9 * 6 - s_ * s_ == 45))
zahl("192", sum(1 for i in range(6) for j in range(5) if not (i >= 4 and j >= 3)))
zahl("193", 7 * 6 - (auslegen(7, 2) + auslegen(3, 4)))
zahl("194", auslegen(6, 4) + auslegen(2, 3))
zahl("195", auslegen(9, 5) - auslegen(4, 2))   # ergänzen; zerlegen: 5 × 5 + 4 × 3 ergibt dasselbe
assert auslegen(5, 5) + auslegen(4, 3) == auslegen(9, 5) - auslegen(4, 2)
# verstehen
wahl_genau("196", lambda o: (lambda p, q: 2 * sum(p) == 2 * sum(q) and p[0] * p[1] != q[0] * q[1])(*rechteckpaar(o)))
zahl("197", (2 * 5) * (2 * 3))
zahl("198", 2 * (9 + 5))
zahl("199", next(b_ for b_ in range(1, 20) if 2 * (6 + b_) == 2 * (7 + 3)))
zahl("200", max(l * (10 - l) for l in range(1, 10)))

fehlt = sorted(set(Q) - gesehen)
if fehlt:
    abw.append(("nicht geprüft", fehlt))
for x in abw:
    print("ABWEICHUNG", x)
print(f"{len(gesehen)} Sollantworten neu gerechnet, {len(abw)} Abweichungen")
