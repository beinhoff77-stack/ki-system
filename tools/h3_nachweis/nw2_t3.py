#!/usr/bin/env python3
"""H3-Luecken Tranche 3/4: ZWEITER, unabhaengiger Nachweis fuer die Aufgaben, die nw_t3.py nicht zweifach bestaetigt (113 von 304; bis 18.12. 305, Platz 90 von exp_log nicht mehr übernommen).
Rechner Z ("Gegenprobe"): je Aufgabe eine von Hand hingeschriebene Pruefung, die NICHT den Rechenweg der Entwurfs-Datei (Feld c) nachfaehrt, sondern die gespeicherte Loesung in die Bedingung der
Aufgabe EINSETZT, durchzaehlt oder die Lage Schritt fuer Schritt nachstellt (exakte Brueche, keine Gleitkommazahlen). Jede Pruefung ist an den Wortlaut gebunden: Die genannten Textstellen muessen im
Aufgabentext stehen, sonst gilt die Pruefung als nicht gefuehrt.
Auswahl-Aufgaben: JEDE Option wird einzeln rechnerisch als wahr oder falsch belegt (Einsetzen, Zahlenbeispiel, Gegenbeispiel); verlangt wird, dass genau die gespeicherte Loesung uebrig bleibt
(bei Fragen nach der FALSCHEN Aussage: genau eine Aussage ist falsch, und zwar die gespeicherte).
Zaehlweise: Bestaetigungen aus nw_t3.py (Rechner C, Rechner T, Auswahl-Gegenprobe ueber Fehlbilder) plus Rechner Z. Auswahl ohne Fehlbild-Gegenprobe: "Loesung bestaetigt" und "alle anderen Optionen widerlegt"
zaehlen als zwei Nachweise (zwei getrennte Feststellungen, wie in nw_t3.py bei den Auswahl-Uebungen).
Ausgabe: Zahlen je Einheit; mit --schreiben die Nachweis-Datei inhalte/plan/h3-luecken-t3-nachrechnen.json. Exit 1 bei einer Abweichung oder wenn eine Aufgabe nicht zweifach bestaetigt ist.
--mutation: Schaerfe-Probe (jede Gegenprobe muss eine veraenderte Loesung ablehnen).
Aufruf: python3 -I tools/h3_nachweis/nw2_t3.py [--schreiben] [--pruefen] [--mutation]"""
import json
import re
import sys
from fractions import Fraction as F
from math import gcd
from pathlib import Path

W = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
import nw_t3 as N  # noqa: E402
G, S = N.G, N.S
ZIEL = W / 'inhalte/plan/h3-luecken-t3-nachrechnen.json'


def norm(s): return s.replace('\u202f', ' ').replace('\u00a0', ' ').replace('′', "'")
def fr(x): return F(str(x))
def bruch(s): return F(s.replace('−', '-').replace(',', '.').replace(' ', ''))


def rund(L, q, n):
    """L ist die auf n Dezimalen gerundete positive Zahl mit Quadrat q: (L - h)^2 <= q < (L + h)^2, ohne Wurzel"""
    h = F(1, 2 * 10 ** n)
    return L > 0 and (L - h) ** 2 <= q < (L + h) ** 2


def ilog(b, v):
    e = 0
    while b ** e < v: e += 1
    assert b ** e == v
    return e


def flaeche(p): return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / 2
def versch(p, v): return [(x + v[0], y + v[1]) for x, y in p]
def d2(a, b): return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


# ---- Aussagen ueber die Parallelverschiebung: jede Aussage wird an zwei Dreiecken und drei Vektoren nachgerechnet
def _versch_aussagen():
    dreiecke = [[(F(0), F(0)), (F(4), F(0)), (F(1), F(3))], [(F(-2), F(1)), (F(5), F(2)), (F(7), F(9))]]
    vekt = [(F(3), F(2)), (F(-4), F(1)), (F(0), F(3))]
    faelle = [(p, v, versch(p, v)) for p in dreiecke for v in vekt]
    sinn = lambda p: (p[1][0] - p[0][0]) * (p[2][1] - p[0][1]) - (p[1][1] - p[0][1]) * (p[2][0] - p[0][0])
    kanten = lambda p: [(p[(i + 1) % 3][0] - p[i][0], p[(i + 1) % 3][1] - p[i][1]) for i in range(3)]
    laengen = lambda p: [d2(p[i], p[(i + 1) % 3]) for i in range(3)]
    winkel = lambda p: [(kanten(p)[i][0] * kanten(p)[i - 1][0] + kanten(p)[i][1] * kanten(p)[i - 1][1]) for i in range(3)]   # Skalarprodukte der Seitenpaare (mit gleichen Laengen = gleiche Winkel)
    alle = lambda f: all(f(p, v, q) for p, v, q in faelle)
    return {
        'Der Umlaufsinn bleibt gleich.': alle(lambda p, v, q: sinn(p) * sinn(q) > 0),
        'Der Umlaufsinn kehrt sich um.': alle(lambda p, v, q: sinn(p) * sinn(q) < 0),
        'Punkte, die weiter weg vom Ursprung liegen, werden weiter verschoben.': alle(lambda p, v, q: len({d2(a, b) for a, b in zip(p, q)}) > 1),
        'Alle Punkte werden gleich weit verschoben.': alle(lambda p, v, q: len({d2(a, b) for a, b in zip(p, q)}) == 1),
        'Winkel ändern sich, Längen bleiben gleich.': alle(lambda p, v, q: winkel(p) != winkel(q) and laengen(p) == laengen(q)),
        'Längen und Winkel bleiben erhalten.': alle(lambda p, v, q: winkel(p) == winkel(q) and laengen(p) == laengen(q)),
        'Bildstrecken stehen senkrecht auf den Urstrecken.': alle(lambda p, v, q: all(a[0] * b[0] + a[1] * b[1] == 0 for a, b in zip(kanten(p), kanten(q)))),
        'Jede Strecke ist parallel zu ihrer Bildstrecke.': alle(lambda p, v, q: all(a[0] * b[1] - a[1] * b[0] == 0 for a, b in zip(kanten(p), kanten(q)))),
        'Die Figur wird dabei gedreht.': alle(lambda p, v, q: kanten(p) != kanten(q)),
        'Die Verbindungsstrecken von Punkt und Bildpunkt sind alle gleich lang und parallel.': alle(lambda p, v, q: len({(b[0] - a[0], b[1] - a[1]) for a, b in zip(p, q)}) == 1),
        'Die Fläche wird größer, wenn v nach oben zeigt.': all(flaeche(q) > flaeche(p) for p, v, q in faelle if v == (F(0), F(3))),
        'Bild und Urbild sind deckungsgleich.': alle(lambda p, v, q: laengen(p) == laengen(q) and flaeche(p) == flaeche(q)),
    }


VA = _versch_aussagen()


def a_verschiebung(t, opt): return [VA[o] for o in opt]


def a_folgenart(t, opt):
    g = [bruch(x) for x in re.search(r'ist ((?:−?\d+; )+)…', t).group(1).rstrip('; ').split('; ')]
    ar = len({b - a for a, b in zip(g, g[1:])}) == 1
    ge = len({b / a for a, b in zip(g, g[1:])}) == 1
    return [{'arithmetisch': ar, 'geometrisch': ge, 'weder noch': not ar and not ge}[o] for o in opt]


def a_nina(t, opt):
    a1, d, n, beh = (int(x) for x in re.search(r'a₁ = (\d+), d = (\d+)\. Nina rechnet a[₀-₉]+ = \d+ \+ (\d+) · \d+ = (\d+)', t).groups())
    x = a1
    for _ in range(n - 1): x += d          # Schritt fuer Schritt, ohne Formel
    o = []
    for s in opt:
        if s == 'Richtig.': o.append(beh == x); continue
        r = s.split('richtig ist ')[1].rstrip('.').split(' = ', 1)[1]          # z. B. "14 + 22 · 2 = 58" oder "14 · 2²²"
        if ' = ' in r:
            term, wert = r.rsplit(' = ', 1)
            z = [int(v) for v in re.findall(r'\d+', term)]
            tw = z[0] + z[1] * z[2] if '+' in term else z[0] * z[1]
            o.append(tw == int(wert) == x)
        else:
            b, q, e = re.fullmatch(r'(\d+) · (\d+)([⁰¹²³⁴⁵⁶⁷⁸⁹]+)', r).groups()
            o.append(int(b) * int(q) ** int(e.translate(str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹', '0123456789'))) == x)
    return o


def a_bedingt_ab(t, opt):
    na, nb, nab = (int(x) for x in re.search(r'haben (\d+) Personen Merkmal A, (\d+) Merkmal B und (\d+) beide', t).groups())
    leute = [('A', 'B')] * nab + [('A',)] * (na - nab) + [('B',)] * (nb - nab)          # die Gruppe wird Person fuer Person aufgestellt und ausgezaehlt
    pab = F(sum(1 for p in leute if 'A' in p and 'B' in p), sum(1 for p in leute if 'B' in p))
    pba = F(sum(1 for p in leute if 'A' in p and 'B' in p), sum(1 for p in leute if 'A' in p))
    o = []
    for s in opt:
        z = [F(int(a), int(b)) for a, b in re.findall(r'(\d+)/(\d+)', s)]
        if s.startswith('Nein: P(A | B) = '): o.append(pab != pba and z == [pab, pba])
        elif s.startswith('Ja, es geht beide Male'): o.append(pab == pba)
        elif s.startswith('Ja, beide sind'): o.append(pab == pba == z[0])
        else: raise ValueError(s)
    return o


# Auflage 2243 A2: geglaetteter Wortlaut der Folgerung -> (Bedingung X, Gruppe G) von Hand zugeordnet: „Also sind p % aller X … G“ heisst P(G | X) = p
FOLGERUNG = {'Also sind 60 % aller Helmträger Radfahrer.': ('Helm', 'Radfahrer'),
             'Also sind 90 % aller, die täglich spazieren gehen, Hundebesitzer.': ('geht täglich spazieren', 'Hundebesitzer'),
             'Also fahren 30 % aller, die zu spät kommen, mit dem Zug.': ('kommt zu spät', 'fährt Zug'),
             'Also waren 70 % aller Flüge bei Schnee verspätet.': ('Schnee', 'verspätet'),
             'Also haben 40 % aller, die mit dem Handy zahlen, eine Kundenkarte.': ('zahlt mit dem Handy', 'Kundenkarte'),
             'Also sind 80 % aller, die täglich trainiert haben, Gewinner.': ('täglich trainiert', 'Gewinner')}


def folgerung(t):
    m = re.search(r'Jemand folgert: „(.+?)“ Stimmt das\?', t)
    return m.group(1) if m else None


def a_bedingt_tausch(t, opt):
    p = F(int(re.search(r'„(\d+) % der', t).group(1)), 100)
    # zwei Bevoelkerungen mit demselben P(X | G) = p, aber verschiedenem P(G | X): G hat 100 Personen, davon 100p mit X; ausserhalb von G haben einmal 0, einmal 200 Personen X (zusammen 400 Befragte)
    werte = []
    for aussen_x in (0, 200):
        g_x = int(100 * p); werte.append((F(g_x, 100), F(g_x, g_x + aussen_x)))
    assert all(w[0] == p for w in werte)
    umkehr = {w[1] for w in werte}
    o = []
    for s in opt:
        if s.startswith('Nein, gegeben ist P('):
            x, g = re.fullmatch(r'Nein, gegeben ist P\((.+) \| (.+)\), gefragt wäre P\((.+) \| (.+)\)\.', s).groups()[:2]
            x2, g2 = re.fullmatch(r'Nein, gegeben ist P\((.+) \| (.+)\), gefragt wäre P\((.+) \| (.+)\)\.', s).groups()[2:]
            o.append(len(umkehr) > 1 and (x, g) == (g2, x2) and (f'aller mit „{x}“ zur Gruppe „{g}“' in t or FOLGERUNG.get(folgerung(t)) == (x, g)))          # Schluss nicht zwingend (zwei verschiedene Werte moeglich) und die Bedingungen sind wie zitiert vertauscht
        elif s.startswith('Ja, das ist dieselbe Aussage'): o.append(umkehr == {p})
        elif s.startswith('Ja, wenn mehr als'): o.append(umkehr == {p})          # in beiden Beispielen sind 100 bzw. 300 Personen befragt, also mehr als genannt; trotzdem gilt der Schluss nicht
        elif s.startswith('Nein, es müssten dann 100 % sein'): o.append(umkehr == {F(1)})
        else: raise ValueError(s)
    return o


def a_wurzel200(t, opt):
    o = []
    for s in opt:
        a, b = (bruch(x) for x in re.fullmatch(r'zwischen ([\d,]+) und ([\d,]+)', s).groups())
        o.append(a * a < 200 < b * b)
    return o


def a_umkehr(basis):
    def f(t, opt):
        kand = {f'f⁻¹(x) = x : {basis}': lambda y: F(y, basis), 'f⁻¹(x) = x²': lambda y: y * y, f'f⁻¹(x) = x{"¹⁰" if basis == 10 else "²"}': lambda y: y ** basis,
                'f⁻¹(x) = log₂ x': lambda y: ilog(2, y), 'f⁻¹(x) = lg x': lambda y: ilog(10, y), f'f⁻¹(x) = (1/{basis})ˣ': lambda y: F(1, basis) ** y}
        return [all(kand[s](basis ** x) == x for x in range(1, 6)) for s in opt]          # Umkehrfunktion: g(f(x)) = x fuer x = 1 … 5
    return f


def a_taxi(t, opt):
    passt = lambda m, tt: (4 * m + tt) + (10 * m + tt) == 34 and 7 * m + tt == 17
    loes = [(F(m, 10), F(tt, 10)) for m in range(0, 60) for tt in range(0, 200) if passt(F(m, 10), F(tt, 10))]          # alle Loesungen im Zehntel-Raster
    o = []
    for s in opt:
        if s.startswith('Ja: m = '):
            m, tt = (int(x) for x in re.findall(r'= (\d+) €', s)); o.append(loes == [(F(m), F(tt))])          # "bestimmen" hiesse: genau diese eine Loesung
        elif s.startswith('Nein: Beide Angaben sagen dasselbe'): o.append(len(loes) > 1 and (14, 2, 34) == (2 * 7, 2 * 1, 2 * 17))
        elif s.startswith('Nein: Die Angaben widersprechen sich'): o.append(len(loes) == 0)
        else: raise ValueError(s)
    return o


def a_teilmenge(t, opt):
    alle = list(range(20)); A = set(range(10)); B = {0}          # Beispiel: 20 Personen, A = 10 davon, B = eine davon (liegt in A, ein Zehntel von A)
    pab, pba = F(len(A & B), len(B)), F(len(A & B), len(A)); gibt = pab == 1 and pba == F(1, 10)
    unabh = F(len(A & B), len(alle)) == F(len(A), len(alle)) * F(len(B), len(alle))
    o = []
    for s in opt:
        if s.startswith('Ja, wenn B in A liegt'): o.append(gibt and B <= A and len(B) * 10 == len(A))
        elif s.startswith('Nein, dann müsste auch'): o.append(not gibt)
        elif s.startswith('Nein, bedingte Wahrscheinlichkeiten sind immer gleich'): o.append(not gibt)
        elif s.startswith('Ja, aber nur, wenn A und B unabhängig sind'): o.append(gibt and unabh)          # im Beispiel NICHT unabhaengig und trotzdem erfuellt: "nur wenn" ist falsch
        else: raise ValueError(s)
    return o


def graf(a):
    """Gerade aus der Grafik-Angabe: Steigung im Text = Steigung der Zeichnung, t = Mittel von y(-1) und y(1), ganzzahlig und im Bildausschnitt"""
    g = a['f']['grafik']; h = g['graphen'][0]; m, t = fr(h['m']), fr(h['t']); y = lambda x: m * x + t
    mt = re.search(r'Schar y = (−?[\d,]*)x \+ t', a['f']['text']).group(1)
    mtext = F(-1) if mt == '−' else F(1) if mt == '' else bruch(mt)
    return lambda L: mtext == m and (y(-1) + y(1)) / 2 == L and L.denominator == 1 and g['y'][0] < L < g['y'][1] and len(g['graphen']) == 1


GRAF = object()
PI_U, PI_O = F(314159265, 10 ** 8), F(314159266, 10 ** 8)


def _kopie(L):
    b = F(32)
    for _ in range(3): b = b / 2
    return b == L


def _bus(L):
    n = 120
    for _ in range(4): n -= 15
    return n == L


def _fib(L):
    f = [1, 1]
    while len(f) < 30: f.append(f[-1] + f[-2])
    return sum(1 for x in f if x % 2 == 0) == L


def _folge(start, schritt, n):
    x = start
    for k in range(1, n): x += schritt(k)
    return x


def _ueberlapp(L):
    r = lambda x0, y0: {(i, j) for i in range(x0, x0 + 4) for j in range(y0, y0 + 2)}          # Einheitsquadrate des 4 x 2-Rechtecks
    return len(r(0, 0) & r(2, 1)) == L


def _umfang34(L):
    k = F(34, 40); p = [(F(0), F(0)), (8 * k, F(0)), (F(0), 15 * k)]          # Dreieck 8-15-17, auf Umfang 34 gestreckt (alle Seiten rational)
    seiten = lambda q: [8 * k, 17 * k, 15 * k] if [d2(q[i], q[(i + 1) % 3]) for i in range(3)] == [(8 * k) ** 2, (17 * k) ** 2, (15 * k) ** 2] else None
    q = versch(versch(p, (6, 2)), (-6, -2))
    return sum(seiten(p)) == 34 and seiten(q) is not None and sum(seiten(q)) == L and q == p


# (Einheit, Etappe, Platz): (Textstellen, Pruefung, Verfahren in Worten)
Z = {
 ('25', 'gerundet', 347): (['6 cm breit und 15 cm lang', 'zwei Dezimalen'], lambda L: rund(L, 6 * 15, 2), 'Gegenprobe ohne Wurzel: (L − 0,005)² ≤ 90 < (L + 0,005)²'),
 ('25', 'gerundet', 348): (['Quadrat mit 10 cm Seitenlänge', 'Radius auf zwei Dezimalen'], lambda L: PI_O * (L - F(1, 200)) ** 2 <= 100 < PI_U * (L + F(1, 200)) ** 2, 'Gegenprobe: π · (L ∓ 0,005)² schließt 100 ein (π zwischen 3,14159265 und 3,14159266)'),
 ('25', 'gerundet', 391): (['gerundet 3,16', 'c ist eine ganze Zahl'], lambda L: [c for c in range(1, 200) if rund(F(316, 100), c, 2)] == [L], 'Durchzählen aller ganzen c von 1 bis 199: nur eines rundet auf 3,16'),
 ('25', 'gerundet', 395): (['Löse 3x² − 5 = 100', '3,47 als 347'], lambda L: 3 * L[0] - 5 == 100 and rund(L[1] / 100, L[0], 2), 'Einsetzen in 3x² − 5 = 100 und Rundungsprobe ohne Wurzel'),
 ('25', 'gerundet', 396): (['auf eine Dezimale gerundet genau 10,0', 'Für wie viele ganze Zahlen c'], lambda L: len([c for c in range(1, 400) if rund(F(10), c, 1)]) == L, 'Durchzählen aller ganzen c von 1 bis 399'),
 ('25', 'gerundet', 397): (['positive Lösung von x² = 200'], a_wurzel200, 'je Option: untere Grenze² < 200 < obere Grenze²'),
 ('25', 'klammer', 351): (['Löse x² − 6x + 9 = 25'], lambda L: [x for x in range(-100, 101) if x * x - 6 * x + 9 == 25] == L, 'Einsetzen aller ganzen x von −100 bis 100 (eine quadratische Gleichung hat höchstens zwei Lösungen)'),
 ('25', 'klammer', 352): (['(x − 4)² = q genau eine Lösung'], lambda L: [q for q in range(-5, 50) if len([x for x in range(-20, 30) if (x - 4) ** 2 == q]) == 1 and q in (0, 1, 4, 9, 16, 25, 36, 49)] == [L[0]] and (L[1] - 4) ** 2 == L[0], 'Durchzählen: unter den Quadratzahlen q hat nur q = 0 genau eine Lösung; Einsetzen von x'),
 ('25', 'klammer', 399): (['die Seitenlänge wächst also um 2 m', '25 m² groß'], lambda L: L > 0 and (L + 2) ** 2 == 25, 'Einsetzen: (L + 2)² = 25, L positiv'),
 ('25', 'klammer', 401): (['h = 20 − 5(t − 1)²', 'h = 0'], lambda L: [t for t in range(0, 100) if 20 - 5 * (t - 1) ** 2 == 0] == [L], 'Einsetzen aller ganzen t ≥ 0'),
 ('25', 'klammer', 402): (['y = (x − 3)² − 16', 'Wie weit liegen die Schnittpunkte auseinander'], lambda L: (lambda r: len(r) == 2 and r[1] - r[0] == L)([x for x in range(-100, 101) if (x - 3) ** 2 - 16 == 0]), 'Nullstellen durch Einsetzen aller ganzen x gesucht, Abstand gebildet'),
 ('25', 'klammer', 403): (['(x − d)² = 9 hat die Lösungen 1 und 7'], lambda L: (1 - L) ** 2 == 9 and (7 - L) ** 2 == 9, 'Einsetzen beider Lösungen'),
 ('25', 'klammer', 406): (['Löse (x − 5)² = (x − 1)².'], lambda L: [x for x in (F(k, 4) for k in range(-400, 401)) if (x - 5) ** 2 == (x - 1) ** 2] == [L], 'Einsetzen aller Viertel-Werte von −100 bis 100: genau eine Lösung'),
 ('25', 'klammer', 407): (['(x − 3)² < 10', 'Für wie viele ganze Zahlen x'], lambda L: len([x for x in range(-1000, 1001) if (x - 3) ** 2 < 10]) == L, 'Durchzählen aller ganzen x von −1000 bis 1000'),
 ('60', 'exp_log', 105): (['Umkehrfunktion von f(x) = 2ˣ'], a_umkehr(2), 'je Option: g(f(x)) = x für x = 1 … 5 nachgerechnet'),
 ('60', 'exp_log', 214): (['Umkehrfunktion von f(x) = 10ˣ'], a_umkehr(10), 'je Option: g(f(x)) = x für x = 1 … 5 nachgerechnet'),
 ('60', 'exp_log', 326): (['f(x) = 10ˣ − 1', 'f⁻¹(99 999)'], lambda L: 10 ** L - 1 == 99999, 'Einsetzen: f(L) = 99 999'),
 ('60', 'exp_log', 354): (['f(x) = 2ˣ⁻¹', 'f⁻¹(16)'], lambda L: F(2) ** (L - 1) == 16, 'Einsetzen: f(L) = 16'),
 ('60', 'exp_log', 355): (['f(x) = 3 · 2ˣ', 'f⁻¹(24)'], lambda L: 3 * 2 ** L == 24, 'Einsetzen: f(L) = 24'),
 ('60', 'exp_log', 389): (['N(t) = 2ᵗ Tausend', '64 Tausend'], lambda L: _folge(2, lambda k: 2 ** k, int(L)) == 64 and 2 ** L == 64, 'Stunde für Stunde verdoppelt bis 64'),
 ('60', 'exp_log', 390): (['Graph des Logarithmus zur Basis b durch (49 | 2)'], lambda L: [b for b in range(2, 100) if b ** 2 == 49] == [L], 'Einsetzen aller Basen 2 … 99: b² = 49'),
 ('60', 'exp_log', 391): (['f(x) = 2ˣ', 'f⁻¹(x) = 10'], lambda L: ilog(2, int(L)) == 10, 'Gegenprobe: log₂ L durch wiederholtes Verdoppeln = 10'),
 ('60', 'exp_log', 392): (['f(x) = 3ˣ − 1', 'f⁻¹(26)', '(2 | f(2))'], lambda L: 3 * 3 - 1 == L[0] and 3 ** L[1] - 1 == 26 and (L[2], L[3]) == (L[0], 2), 'Einsetzen: f(2), f(L₂) = 26, Koordinaten getauscht'),
 ('60', 'exp_log', 393): (['log₂ 8 + log₂ 4 = log₂ z'], lambda L: ilog(2, 8) + ilog(2, 4) == ilog(2, int(L)), 'beide Seiten als Hochzahlen: 3 + 2 = log₂ L'),
 ('60', 'exp_log', 394): (['2ˣ = 4ˣ⁻¹'], lambda L: [x for x in range(-20, 21) if F(2) ** x == F(4) ** (x - 1)] == [L], 'Einsetzen aller ganzen x von −20 bis 20'),
 ('85', 'explizit', 13): (['aₙ = 2n². Berechne a₈'], lambda L: _folge(2, lambda k: 4 * k + 2, 8) == L, 'Glied für Glied über die Zuwächse 6, 10, 14, … bis zum 8. Glied'),
 ('85', 'explizit', 337): (['aₙ = 2n² − 4', 'größer als 100'], lambda L: min(n for n in range(1, 1000) if 2 * n * n - 4 > 100) == L, 'Durchzählen ab n = 1'),
 ('85', 'explizit', 340): (['aₙ = 5n + 7', 'a₂₁ − a₂₀'], lambda L: _folge(12, lambda k: 5, 21) - _folge(12, lambda k: 5, 20) == L, 'Folge Glied für Glied aufgebaut (a₁ = 12, je + 5)'),
 ('85', 'explizit', 341): (['aₙ = n² − 2', 'größer als 200'], lambda L: min(n for n in range(1, 1000) if n * n - 2 > 200) == L, 'Durchzählen ab n = 1'),
 ('85', 'explizit', 465): (['aₙ = 5n + 1 Hölzer', '12 Stockwerken'], lambda L: _folge(6, lambda k: 5, 12) == L, 'Stockwerk für Stockwerk: 6 Hölzer, dann je + 5'),
 ('85', 'explizit', 467): (['aₙ = 4n + b das 10. Glied gleich 33'], lambda L: 4 * 10 + L == 33, 'Einsetzen'),
 ('85', 'explizit', 468): (['Bild 1 hat 4, Bild 2 hat 7, Bild 3 hat 10'], lambda L: [L[0] * n + L[1] for n in (1, 2, 3)] == [4, 7, 10], 'Einsetzen von n = 1, 2, 3 in die Formel'),
 ('85', 'explizit', 469): (['aₙ = n² − 10n + 30', 'kleinste Glied'], lambda L: (lambda w: w.count(min(w)) == 1 and w.index(min(w)) + 1 == L)([n * n - 10 * n + 30 for n in range(1, 2001)]), 'Durchzählen der ersten 2000 Glieder'),
 ('85', 'explizit', 470): (['aₙ = (−1)ⁿ · n', 'a₁₀₀'], lambda L: sum((-1) ** n * n for n in range(1, 101)) == L, 'alle 100 Glieder einzeln addiert'),
 ('85', 'erkennen', 80): (['2; 6; 18; 54'], a_folgenart, 'Differenzen und Quotienten aus dem Text gebildet, jede Option geprüft'),
 ('85', 'erkennen', 454): (['Die Folge 11; □; □; 23', 'arithmetisch'], lambda L: len({b - a for a, b in zip([11] + L + [23], L + [23])}) == 1, 'Einsetzen: alle drei Differenzen gleich'),
 ('85', 'erkennen', 455): (['Die Folge −2; □; □; 16', 'arithmetisch'], lambda L: len({b - a for a, b in zip([-2] + L + [16], L + [16])}) == 1, 'Einsetzen: alle drei Differenzen gleich'),
 ('85', 'erkennen', 456): (['Nina rechnet'], a_nina, 'Folge Schritt für Schritt aufgebaut; jede Option (Term und Wert) dagegen geprüft'),
 ('85', 'erkennen', 457): (['5; 6; 8; 11'], a_folgenart, 'Differenzen und Quotienten aus dem Text gebildet, jede Option geprüft'),
 ('85', 'erkennen', 458): (['Nina rechnet'], a_nina, 'Folge Schritt für Schritt aufgebaut; jede Option (Term und Wert) dagegen geprüft'),
 ('85', 'erkennen', 459): (['5; 10; 20; 40'], a_folgenart, 'Differenzen und Quotienten aus dem Text gebildet, jede Option geprüft'),
 ('85', 'erkennen', 460): (['Nina rechnet'], a_nina, 'Folge Schritt für Schritt aufgebaut; jede Option (Term und Wert) dagegen geprüft'),
 ('85', 'erkennen', 461): (['Nina rechnet'], a_nina, 'Folge Schritt für Schritt aufgebaut; jede Option (Term und Wert) dagegen geprüft'),
 ('85', 'erkennen', 488): (['Ist 2; 6; 18; 54 arithmetisch oder geometrisch'], lambda L: len({F(6, 2), F(18, 6), F(54, 18), L / 54}) == 1 and len({6 - 2, 18 - 6, 54 - 18}) > 1, 'Einsetzen: Quotient zum neuen Glied gleich den drei Quotienten davor; Differenzen ungleich'),
 ('85', 'erkennen', 489): (['mit 120 Fahrgästen', '15 Fahrgäste mehr aus als ein', 'nach der 4. Haltestelle'], _bus, 'Haltestelle für Haltestelle abgezogen'),
 ('85', 'erkennen', 491): (['auf 50 % der Vorlage', '32 cm breit', '3. Kopie'], _kopie, 'dreimal nacheinander halbiert'),
 ('85', 'erkennen', 492): (['5. Glied 48', 'Faktor q = 2'], lambda L: L * 2 * 2 * 2 * 2 == 48, 'vorwärts gerechnet: L viermal verdoppelt ergibt 48'),
 ('85', 'erkennen', 494): (['1; 1; 2; 3; 5; 8', 'ersten 30 Glieder'], _fib, '30 Glieder erzeugt und die geraden gezählt'),
 ('85', 'erkennen', 495): (['dem 51. und dem 50. Glied der Quadratzahlen'], lambda L: (lambda q: q[50] - q[49] == L)([n * n for n in range(1, 60)]), 'Liste der Quadratzahlen gebildet, zwei Glieder abgezogen'),
 ('307', 'verschiebung_eigenschaften', 108): (['Umfang 34 cm', 'v = (6 | 2)', 'Gegenvektor'], _umfang34, 'Dreieck mit Umfang 34 mit v und −v verschoben, Seiten neu gemessen'),
 ('307', 'verschiebung_eigenschaften', 362): (['A(0 | 0), B(4 | 0) und C(0 | 3)', 'v = (2 | 5)'], lambda L: flaeche(versch([(0, 0), (4, 0), (0, 3)], (2, 5))) == L, 'Bildpunkte berechnet, Fläche des BILDES mit der Koordinatenformel'),
 ('307', 'verschiebung_eigenschaften', 364): (['v = (4 | −3)', "[AA′] ist 5 cm lang", "[BB′]"], lambda L: 4 * 4 + 3 * 3 == 5 * 5 and d2((7, 1), versch([(7, 1)], (4, -3))[0]) == L * L, 'Länge von v ist 5; Beispielpunkt B verschoben, Abstand zum Bild gemessen'),
 ('307', 'verschiebung_eigenschaften', 365): (['A(1 | 1), B(4 | 2), v = (1 | 3)'], lambda L: (lambda q: [q[0][0] - 1, q[0][1] - 1, q[1][0] - 4, q[1][1] - 2] == L)(versch([(1, 1), (4, 2)], (1, 3))), 'Bildpunkte berechnet, Verbindungsvektoren gebildet'),
 ('307', 'verschiebung_eigenschaften', 366): (['A(0 | 0), B(3 | 1) und C(1 | 4)', 'dass A auf B fällt'], lambda L: versch([(0, 0)], (L[0] - 1, L[1] - 4)) == [(3, 1)], 'Gegenprobe: der Vektor von C nach C′ bringt A genau auf B'),
 ('307', 'verschiebung_eigenschaften', 401): (['Stempel mit 3 cm Seitenlänge', 'um (4 | 0) cm verschoben'], lambda L: versch([(0, 0)], (4, 0))[0][0] - 3 == L, 'rechte Kante des ersten Abdrucks (x = 3) gegen linke Kante des zweiten (x = 4)'),
 ('307', 'verschiebung_eigenschaften', 403): (['Dreieck mit 6 cm² Flächeninhalt fünfmal hintereinander', 'Summe der Flächeninhalte des Originals und der fünf Bilder'], lambda L: sum(flaeche(versch([(0, 0), (4, 0), (0, 3)], (4 * k, 0))) for k in range(0, 6)) == L, 'Original und fünf Bilder (Dreieck mit 6 cm²) einzeln gemessen und addiert'),
 ('307', 'verschiebung_eigenschaften', 404): (['C(1 | 3)', 'v = (k | 2)', "C' auf der y-Achse"], lambda L: versch([(1, 3)], (L, 2))[0][0] == 0, 'Einsetzen: x-Koordinate von C′ ist 0'),
 ('307', 'verschiebung_eigenschaften', 405): (['A(0 | 0), B(4 | 0), C(4 | 2), D(0 | 2)', 'v = (−1 | 3)'], lambda L: (lambda q: q[2] == (L[0], L[1]) and flaeche(q) == L[2] and d2(q[0], q[1]) == L[3] ** 2)(versch([(0, 0), (4, 0), (4, 2), (0, 2)], (-1, 3))), 'Bildrechteck berechnet; Fläche und Seitenlänge am BILD gemessen'),
 ('307', 'verschiebung_eigenschaften', 406): (['A(0 | 0), B(4 | 0), C(4 | 2), D(0 | 2)', 'v = (2 | 1)', 'Überlappung'], _ueberlapp, 'gemeinsame Einheitsquadrate von Rechteck und Bild gezählt'),
 ('307', 'verschiebung_eigenschaften', 407): (['Quadrat mit Seitenlänge 3', 'v = (a | 0)', 'zusammen 15 FE'], lambda L: [a for a in (F(k, 100) for k in range(1, 300)) if 3 * (3 + a) == 15] == [L], 'Vereinigung ist ein Rechteck 3 · (3 + a); alle a im Hundertstel-Raster eingesetzt'),
 ('17', 'parallelenschar', 345): (['Schar y = −x + t', 'P(1 | 4) bzw. Q(3 | 1)'], lambda L: (lambda tp, tq: 4 == -1 + tp and 1 == -3 + tq and abs(tp - tq) == L)(5, 4), 'Einsetzen von P und Q in die beiden Geraden (t = 5 und t = 4)'),
 ('17', 'parallelenschar', 346): (['Schar y = 0,5x + t', 'x-Achse bei x = 6'], lambda L: F(1, 2) * 6 + L == 0, 'Einsetzen von (6 | 0)'),
 ('17', 'parallelenschar', 347): (['Schar y = 2x + t', '3 Einheiten unterhalb der Geraden y = 2x + 1'], lambda L: all((2 * x + 1) - (L[0] * x + L[1]) == 3 for x in range(-5, 6)), 'Abstand in y-Richtung an elf Stellen nachgerechnet'),
 ('17', 'parallelenschar', 370): (['0,80 € pro kg', '5-kg-Paket kostet 9 €', '12-kg-Paket'], lambda L: L - 9 == F(8, 10) * (12 - 5), 'Unterschied der Preise = 0,80 € mal Unterschied der Kilogramm'),
 ('17', 'parallelenschar', 371): (['Schar y = −0,5x + t', 'P(4 | 1)'], lambda L: 1 == F(-1, 2) * 4 + L[0] and F(-1, 2) * L[1] + L[0] == 0, 'Einsetzen von P und der Nullstelle'),
 ('17', 'parallelenschar', 372): (['Schar y = x + t', '1 ≤ a ≤ 4 und 1 ≤ b ≤ 4'], lambda L: len({b - a for a in range(1, 5) for b in range(1, 5)}) == L, 'alle 16 Gitterpunkte durchgegangen, verschiedene t gezählt'),
 ('17', 'parallelenschar', 373): (['Schar y = −2x + t (t > 0)', '9 FE'], lambda L: [t for t in (F(k, 10) for k in range(1, 1000)) if flaeche([(0, 0), (t / 2, 0), (0, t)]) == 9] == [L], 'Dreieck aus den Achsenschnittpunkten für alle t im Zehntel-Raster gemessen'),
 ('17', 'sachaufgabe', 104): (['3 € Grundgebühr', 'm = 2,10 €', '7 € Grundgebühr und nur 1,10 €'], lambda L: 3 + F(21, 10) * L == 7 + F(11, 10) * L, 'Einsetzen in beide Tarife'),
 ('17', 'sachaufgabe', 105): (['3 € Grundgebühr', 'm = 4 €', '5 € Grundgebühr und nur 3,50 €'], lambda L: 3 + 4 * L == 5 + F(7, 2) * L, 'Einsetzen in beide Tarife'),
 ('17', 'sachaufgabe', 356): (['4 Stunden kosten 290 €, 6 Stunden kosten 410 €'], lambda L: L + 6 * (290 - L) / 4 == 410, 'Stundenlohn aus der ersten Angabe mit L, Probe an der zweiten Angabe'),
 ('17', 'sachaufgabe', 357): (['12 € Grundgebühr', '0,25 € pro kWh', '74,50 €'], lambda L: 12 + F(1, 4) * L == F(149, 2), 'Einsetzen in den Tarif'),
 ('17', 'sachaufgabe', 358): (['5 € im Monat plus 0,10 € pro Minute', '0,15 € pro Minute', '300 Minuten'], lambda L: (F(15, 100) - F(10, 100)) * 300 - 5 == L, 'anderer Weg: 5 Cent je Minute gespart, minus Grundgebühr'),
 ('17', 'sachaufgabe', 359): (['8 km kosten 22 €, 12 km kosten 30 €'], lambda L: L + 12 * (22 - L) / 8 == 30, 'Kilometerpreis aus der ersten Angabe mit L, Probe an der zweiten Angabe'),
 ('17', 'sachaufgabe', 360): (['Für 3 Stunden zahlt man 17 €, für 5 Stunden 25 €'], lambda L: 3 * L[0] + L[1] == 17 and 5 * L[0] + L[1] == 25, 'Einsetzen beider Angaben'),
 ('17', 'sachaufgabe', 361): (['Kilometerpreis um 0,50 €', 'Grundgebühr um 3 €'], lambda L: all((m + F(1, 2)) * L + (t - 3) == m * L + t for m, t in ((F(2), F(10)), (F(13, 10), F(4)))), 'Probe an zwei frei gewählten alten Tarifen'),
 ('17', 'sachaufgabe', 392): (['2 h kosten 11 €, 4 h kosten 19 €, 6 h kosten 27 €'], lambda L: 11 + 2 * L == 19 and 19 + 2 * L == 27, 'Einsetzen in beide Tabellenschritte'),
 ('17', 'sachaufgabe', 395): (['Tarif A: 10 € Grundgebühr und 0,20 € pro km', 'Tarif B: 4 € Grundgebühr und 0,35 € pro km', '60 km'], lambda L: sum([F(1, 5)] * 60, F(10)) == L[0] and min(x for x in range(0, 1000) if 10 + F(1, 5) * x < 4 + F(35, 100) * x) == L[1], 'a) Kilometer für Kilometer addiert; b) Durchzählen ab 0 km'),
 ('17', 'sachaufgabe', 396): (['Tarif A: 0 € Grundgebühr, 0,15 €', 'Tarif B: 5 € Grundgebühr, 0,10 €', 'Tarif C: 15 € Grundgebühr, 0,05 €'], lambda L: F(15, 100) * L[0] == 15 + F(5, 100) * L[0] and 5 + F(1, 10) * L[0] == L[1], 'Einsetzen in A, C und B'),
 ('17', 'sachaufgabe', 397): (['über 4 km und 10 km kosten zusammen 34 €', 'über 7 km kostet 17 €'], a_taxi, 'alle Lösungen im Zehntel-Raster gesucht; jede Option dagegen geprüft'),
 ('33', 'bedingung_lesen', 486): (['Von 258 Kindern', '44 im Schulorchester', '42 der Orchesterkinder'], lambda L: F(42, 258) == F(L[0], L[1]) and gcd(int(L[0]), int(L[1])) == 1 and 42 <= 44, 'Anteil an allen Kindern als Bruch, Kürzung geprüft'),
 ('33', 'bedingung_lesen', 489): (['Von 142 Kindern', '56 im Schulorchester', '26 der Orchesterkinder'], lambda L: F(26, 142) == F(L[0], L[1]) and gcd(int(L[0]), int(L[1])) == 1 and 26 <= 56, 'Anteil an allen Kindern als Bruch, Kürzung geprüft'),
 ('33', 'bedingung_lesen', 532): (['40 Kinder, 25 davon Mädchen', '10 der Mädchen'], lambda L: F(10, 25) == F(L[0], L[1]) and gcd(int(L[0]), int(L[1])) == 1, 'Anteil unter den Mädchen als Bruch, Kürzung geprüft'),
 ('33', 'bedingung_lesen', 534): (['P(A | B) = 0,5 und P(B | A) = 0,2', '30 Personen haben A und B'], lambda L: F(30) / L == F(1, 5) and F(30, 60) == F(1, 2), 'Einsetzen: 30 von L sind 20 %; dazu passt B = 60'),
 ('33', 'bedingung_lesen', 535): (['30 % der Kinder eine Brille', 'spielen 50 % Schach, von den übrigen 20 %'], lambda L: (lambda br, ohne: F(br // 2, br // 2 + ohne // 5) == F(L[0], L[1]) and gcd(int(L[0]), int(L[1])) == 1)(300, 700), 'mit 1000 Kindern ausgezählt (150 und 140 Schachspieler)'),
 ('33', 'bedingung_lesen', 536): (['P(A | B) = 1 und gleichzeitig P(B | A) = 0,1'], a_teilmenge, 'Zahlenbeispiel mit 20 Personen; jede Option daran geprüft'),
}
for _p in (25, 27, 102, 204, 205, 308, 311, 312):
    Z[('17', 'parallelenschar', _p)] = (['Die gezeichnete Gerade gehört zur Schar', 'Lies t ab'], GRAF, 'aus der Zeichnungs-Angabe: Steigung = Steigung der Schar im Text; t als Mitte von y(−1) und y(1), ganzzahlig, im Bildausschnitt')
for _p in (106, 216, 217, 218, 331, 332, 333, 334, 335, 336):
    Z[('307', 'verschiebung_eigenschaften', _p)] = (['Welche Aussage über die Parallelverschiebung ist'], a_verschiebung, 'jede Aussage an zwei Dreiecken und drei Vektoren nachgerechnet')
for _p in (493, 494, 495, 496, 497, 498, 499):
    Z[('33', 'bedingung_lesen', _p)] = (['Ist P(A | B) = P(B | A)?'], a_bedingt_ab, 'Gruppe Person für Person aufgestellt und ausgezählt; jede Option (Brüche) dagegen geprüft')
for _p in (500, 501, 502):
    Z[('33', 'bedingung_lesen', _p)] = (['Jemand folgert', 'Stimmt das?'], a_bedingt_tausch, 'zwei Zahlenbeispiele mit gleichem P(X | G), aber verschiedenem P(G | X); jede Option daran geprüft')


def erst(key, e, platz, a):
    """Bestaetigungen aus nw_t3.py (gleiche Zaehlweise wie dort)"""
    o = []
    if a.get('c') is not None and a['y'] in ('zahl', 'luecken'):
        try:
            ist = [N.rechner_c(x) for x in a['c']] if isinstance(a['c'], list) else N.rechner_c(a['c'])
            if N.gleich(ist, a): o.append('C')
            else: return None
        except Exception: pass
    if a['y'] in ('zahl', 'luecken'):
        try: ist = N.rechner_t(a['f']['text'])
        except Exception: ist = None
        if ist is not None:
            if N.gleich(ist, a): o.append('T')
            else: return None
    if a['y'] == 'auswahl' and a['p'] == 'uebung':
        fl = [f['i'] for f in S.SPEC[key][e['lz']].get(platz, []) if 'i' in f]
        if a['o']['index'] in fl: return None
        if fl: o.append('A'); o += ['A-alle'] if len(fl) == len(a['a']) - 1 else []
    return o


def zweit(key, lz, platz, a):
    """Rechner Z. Rueckgabe (Liste der Nachweise, Verfahren, Einzelheiten) oder Fehlertext"""
    z = Z.get((key, lz, platz))
    if z is None: return [], None, None
    stellen, pr, wie = z; t = norm(a['f']['text'])
    fehlt = [s for s in stellen if norm(s) not in t]
    if fehlt: return 'Textstelle fehlt: ' + '; '.join(fehlt)
    if a['y'] == 'auswahl':
        wahr = pr(t, a['a']); falsch_gefragt = 'FALSCH' in t; ziel = not falsch_gefragt
        treffer = [i for i, w in enumerate(wahr) if w == ziel]
        if treffer != [a['o']['index']]: return f'Auswahl: rechnerisch {"falsch" if falsch_gefragt else "wahr"} sind die Optionen {treffer}, gespeichert ist {a["o"]["index"]}'
        return ['Z-Lösung', 'Z-alle-anderen'], wie, {'optionen_wahr': wahr, 'gefragt': 'falsche Aussage' if falsch_gefragt else 'richtige Aussage'}
    if pr is GRAF: pr = graf(a)
    L = [fr(x) for x in a['o']['werte']] if a['y'] == 'luecken' else fr(a['o']['wert'])
    try: ok = pr(L)
    except Exception as ex: return f'Prüfung nicht auswertbar: {ex!r}'
    return (['Z'], wie, None) if ok is True else f'Gegenprobe schlägt fehl (Lösung {a["o"]})'


def lauf():
    aus = []; bad = []; summe = {'n': 0, 'zwei': 0, 'eins': 0, 'ohne': 0, 'z_genutzt': 0}
    for key in G.FERTIG:
        G.use(key); st = {'n': 0, 'zwei': 0, 'eins': 0, 'ohne': 0, 'z': 0}
        for e in G.P['etappen']:
            roh, _ = G.lade_entwurf(e)
            for platz, a in roh:
                wo = f"{key}/{e['lz']}#{platz}"; st['n'] += 1
                e1 = erst(key, e, platz, a)
                if e1 is None: bad.append(wo + ': Abweichung in nw_t3'); e1 = []
                r = zweit(key, e['lz'], platz, a)
                if isinstance(r, str): bad.append(f'{wo}: {r}'); r = ([], None, None)
                nachw = e1 + r[0]; n = len(nachw)
                st['zwei' if n >= 2 else 'eins' if n == 1 else 'ohne'] += 1; st['z'] += bool(r[0])
                aus.append({'einheit': int(key), 'etappe': e['lz'], 'platz': platz, 'pool': a['p'], 'stufe': a['s'], 'antworttyp': a['y'], 'text_md5': G.md5(a['f']['text'])[:12], 'loesung': a['o'],
                            'nachweise': nachw, **({'gegenprobe': r[1]} if r[1] else {}), **(r[2] or {})})
        print(f"Einheit {key}: {st['n']} Aufgaben; zweifach oder öfter bestätigt {st['zwei']}, einfach {st['eins']}, ohne {st['ohne']}; davon mit Gegenprobe (Rechner Z) {st['z']}")
        for k in ('n', 'zwei', 'eins', 'ohne'): summe[k] += st[k]
        summe['z_genutzt'] += st['z']
    unbenutzt = [k for k in Z if not any(x['einheit'] == int(k[0]) and x['etappe'] == k[1] and x['platz'] == k[2] for x in aus)]
    if unbenutzt: bad.append('Gegenproben ohne Aufgabe: ' + str(unbenutzt))
    print(f"Summe: {summe['n']} Aufgaben; zweifach oder öfter bestätigt {summe['zwei']}, einfach {summe['eins']}, ohne {summe['ohne']}; Gegenproben {summe['z_genutzt']}; Abweichungen {len(bad)}")
    for b in bad: print('  ABWEICHUNG', b)
    return aus, summe, bad


def mutation():
    """Schaerfe-Probe: jede der Gegenproben muss eine veraenderte Loesung ABLEHNEN (Zahl + 1, jede Luecke einzeln + 1, Auswahl: jeder andere Index). Rueckgabe (gepruefte Faelle, nicht abgelehnte)"""
    import copy
    n = 0; durch = []
    for key in G.FERTIG:
        G.use(key)
        for e in G.P['etappen']:
            roh, _ = G.lade_entwurf(e)
            for platz, a in roh:
                if (key, e['lz'], platz) not in Z: continue
                var = []
                if a['y'] == 'zahl': var = [{**a['o'], 'wert': a['o']['wert'] + d} for d in (1, -1)]
                elif a['y'] == 'luecken': var = [{**a['o'], 'werte': [w + (1 if i == j else 0) for j, w in enumerate(a['o']['werte'])]} for i in range(len(a['o']['werte']))]
                elif a['y'] == 'auswahl': var = [{'index': i} for i in range(len(a['a'])) if i != a['o']['index']]
                for o in var:
                    b = copy.deepcopy(a); b['o'] = o; n += 1
                    if not isinstance(zweit(key, e['lz'], platz, b), str): durch.append(f"{key}/{e['lz']}#{platz} {o}")
    return n, durch


def datei(aus, summe):
    kopf = {'_hinweis': 'Nachrechnen der ' + str(summe['n']) + ' Aufgaben der Tranche 3/4 (erzeugt von tools/h3_nachweis/nw2_t3.py --schreiben). nachweise: C = Rechnung der Entwurfs-Datei mit eigenem Auswerter, T = Zahlen aus dem Aufgabentext, '
            'A / A-alle = Auswahl-Übung über die Fehlbilder (Lösung nicht unter den begründet-falschen Optionen / alle anderen Optionen einzeln begründet), Z = Gegenprobe durch Einsetzen, Durchzählen oder Nachstellen, '
            'Z-Lösung / Z-alle-anderen = Auswahl: gespeicherte Lösung rechnerisch bestätigt / jede andere Option rechnerisch widerlegt. text_md5 = erste 12 Stellen von md5 des Aufgabentexts.',
            'summe': summe, 'aufgaben': aus}
    return json.dumps(kopf, ensure_ascii=False, indent=0) + '\n'


if __name__ == '__main__':
    aus, summe, bad = lauf()
    t = datei(aus, summe)
    if '--mutation' in sys.argv:
        n, durch = mutation(); print(f'Schärfe-Probe: {n} veränderte Lösungen geprüft, nicht abgelehnt: {len(durch)}')
        for d in durch: print('  NICHT ABGELEHNT', d)
        bad += durch
    if '--schreiben' in sys.argv: ZIEL.write_text(t, encoding='utf-8'); print('geschrieben:', ZIEL.relative_to(W))
    if '--pruefen' in sys.argv and (not ZIEL.exists() or ZIEL.read_text(encoding='utf-8') != t): print('ABWEICHUNG: Nachweis-Datei nicht deckungsgleich'); sys.exit(1)
    sys.exit(1 if bad or summe['zwei'] != summe['n'] else 0)
