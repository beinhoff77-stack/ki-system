#!/usr/bin/env python3
"""Nachweis zu den 22 Sachaufgaben (inhalte/generatoren/_sachaufgaben13.py): jede Lösung auf ZWEI unabhängigen Wegen, jedes Fehlbild mit Rechnung.

Weg 1: der Ausdruck c der Aufgabe, exakt mit Brüchen (fractions.Fraction) ausgewertet – daraus entsteht die Lösung o.
Weg 2: je Aufgabe eine eigene, anders gebaute Rechnung (Gegenprobe durch Einsetzen, Zählen am Modell, Koordinaten, Decimal statt Bruch …), die c nicht benutzt.
Fehlbilder: der falsche Wert wird aus der angegebenen falschen Rechnung berechnet; geprüft wird, dass er von der Lösung verschieden ist, je Aufgabe (und Lücke) eindeutig
und nach dem Spalten-Check der Tabelle schule.aufgabe_fehlbild gültig. Bei Auswahl-Aufgaben: jede falsche Option hat genau ein Fehlbild; der Nachweis zeigt, warum die Option falsch ist.

Aufruf:  python3 -I tools/sachaufgaben13_nachweis.py             -> schreibt inhalte/plan/sachaufgaben13-nachweis.md
         python3 -I tools/sachaufgaben13_nachweis.py --pruefen   -> prüft, dass die Datei aktuell ist (endet mit OK)
"""
import math
import re
import sys
from decimal import Decimal
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL / 'inhalte/generatoren'))
import _sachaufgaben13 as G  # noqa: E402

DATEI = WURZEL / 'inhalte/plan/sachaufgaben13-nachweis.md'


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def schuh(p):
    """Vorzeichenbehaftete Fläche eines Vielecks (Schnürsenkel-Formel), unabhängig von der Determinante aus zwei Pfeilen."""
    return sum(F(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1]) for i in range(len(p))) / 2


def winkel_grad(s, p, q):
    """Winkel bei s zwischen den Richtungen nach p und q in Grad (Fließkomma, nur für die Gegenprobe)."""
    a = (p[0] - s[0], p[1] - s[1]); b = (q[0] - s[0], q[1] - s[1])
    return math.degrees(math.acos((a[0] * b[0] + a[1] * b[1]) / (math.hypot(*a) * math.hypot(*b))))


def lage(g, h):
    """Lage zweier Geraden im Raum, je (Punkt, Richtung): parallel / identisch / schneiden sich / windschief (Kreuzprodukt und Spatprodukt)."""
    (p, u), (q, v) = g, h
    kreuz = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    d = tuple(q[i] - p[i] for i in range(3))
    if kreuz == (0, 0, 0):
        dk = (d[1] * u[2] - d[2] * u[1], d[2] * u[0] - d[0] * u[2], d[0] * u[1] - d[1] * u[0])
        return 'identisch' if dk == (0, 0, 0) else 'parallel'
    return 'schneiden sich' if sum(d[i] * kreuz[i] for i in range(3)) == 0 else 'windschief'


def lage_probe(g, h):
    """Zweiter Weg zur Lage: gemeinsame Punkte durch Durchprobieren eines Gitters von Parametern suchen, Richtung über Verhältnisse vergleichen."""
    (p, u), (q, v) = g, h
    gleich_gerichtet = all(u[i] * v[j] == u[j] * v[i] for i in range(3) for j in range(3))
    werte = [F(n, 4) for n in range(-80, 81)]
    pg = {tuple(p[i] + s * u[i] for i in range(3)) for s in werte}
    treffer = sum(1 for t in werte if tuple(q[i] + t * v[i] for i in range(3)) in pg)
    if gleich_gerichtet: return 'identisch' if treffer else 'parallel'
    return 'schneiden sich' if treffer else 'windschief'


def pyramide(n):
    """n-Eck-Pyramide als Modell: Ecken 0..n-1 am Boden, n = Spitze. Zählt Ecken, Kanten, Flächen am Modell (ohne Formel)."""
    kanten = {frozenset((i, (i + 1) % n)) for i in range(n)} | {frozenset((i, n)) for i in range(n)}
    flaechen = [tuple(range(n))] + [(i, (i + 1) % n, n) for i in range(n)]
    return n + 1, len(kanten), len(flaechen)


# ---------------------------------------------------------------- Weg 2 je Aufgabe: (Einheit, Platz) -> (Ergebnis, Beschreibung)
def w_elektriker():
    x = next(h for h in range(1, 100) if 40 * h + 30 == 50 * h)        # Stunde für Stunde beide Rechnungen vergleichen
    assert [h for h in range(1, 1000) if 40 * h + 30 == 50 * h] == [x]
    assert Decimal(30) / (Decimal(50) - Decimal(40)) == x
    return x, f'Tabelle Stunde für Stunde: erst bei {x} h sind 40 · {x} + 30 = {40 * x + 30} und 50 · {x} = {50 * x} gleich (einzige Stelle bis 999 h); Decimal: 30 : (50 − 40) = {x}'


def w_becken():
    def gibt_zeit(k):                                                    # 8x + 20 = kx: Bestandsunterschied B − A wechselt das Vorzeichen genau dann, wenn es einen Zeitpunkt gibt
        diff = [(F(k) - 8) * F(t, 10) - 20 for t in range(1, 100001)]
        return any(d >= 0 for d in diff)
    ja = [k for k in (F(1), F(4), F(7), F(8), F(17, 2), F(9), F(12), F(30)) if gibt_zeit(k)]
    assert ja == [F(17, 2), F(9), F(12), F(30)]
    for k in ja: assert 8 * (20 / (k - 8)) + 20 == k * (20 / (k - 8)) and 20 / (k - 8) > 0
    assert all(20 / (k - 8) < 0 for k in (F(1), F(4), F(7)))
    return 'nur für k > 8', 'Durchprobieren k = 1; 4; 7; 8; 8,5; 9; 12; 30 über 10 000 Minuten: B holt A nur für 8,5; 9; 12; 30 ein. Einsetzen von x = 20 : (k − 8) erfüllt die Gleichung, für k < 8 ist x negativ, für k = 8 nicht definiert.'


def w_thales_messen():
    for (x, y) in ((F(3, 5), F(4, 5)), (F(5, 13), F(12, 13)), (F(-8, 17), F(15, 17)), (F(20, 29), F(-21, 29))):   # rationale Punkte C auf dem Einheitskreis, A(−1 | 0), B(1 | 0)
        assert x * x + y * y == 1 and (-1 - x) * (1 - x) + (0 - y) * (0 - y) == 0                               # Skalarprodukt CA · CB = 0, exakt
    for a in (10, 25, 35, 44, 60, 89):                                                                           # Winkelrechnung des Beweises: Basiswinkel a und b, 2a + 2b = 180
        assert a + (90 - a) == 90
    return 'Der Satz ist bewiesen: Der Winkel ist genau 90°, Tim misst ungenau.', 'vier Punkte C mit Bruch-Koordinaten auf dem Kreis: Skalarprodukt der Richtungen nach A und B ist exakt 0, der Winkel also genau 90° (nie 89°); dazu die Winkelrechnung des Beweises α + β + (α + β) = 180°'


def w_bojen():
    beta = 180 - 90 - 35                                   # anderer Weg: Winkelsumme im Dreieck ABC, dann gleichschenkliges Dreieck BMC (MB = MC)
    m, a, b = (0.0, 0.0), (-1.0, 0.0), (1.0, 0.0)
    c = (math.cos(math.radians(2 * 35)), math.sin(math.radians(2 * 35)))   # ∠AMC = 180° − 2 · 35°, von A (bei 180°) aus gemessen: C liegt bei 70°
    assert abs(winkel_grad(a, b, c) - 35) < 1e-9 and abs(winkel_grad(c, m, b) - beta) < 1e-9 and abs(winkel_grad(c, a, b) - 90) < 1e-9
    return beta, f'Winkelsumme im Dreieck ABC: β = 180° − 90° − 35° = {beta}°; Dreieck BMC ist gleichschenklig (MB = MC), also ∠MCB = β = {beta}°. Koordinaten-Gegenprobe (Fließkomma): ∠BAC = 35°, ∠MCB = {winkel_grad(c, m, b):.6f}°'


def w_grundstueck():
    p = [(10, 20), (30, 50), (40, 10)]
    s = schuh(p)
    rahmen = F((40 - 10) * (50 - 10))                      # dritter Blick: umschließendes Rechteck minus drei rechtwinklige Dreiecke
    ecken = F(20 * 30, 2) + F(10 * 40, 2) + F(30 * 10, 2)
    assert abs(s) == rahmen - ecken and s < 0
    return abs(s), f'Schnürsenkel-Formel über A, B, C: {s} (negativ = im Uhrzeigersinn), Betrag {abs(s)}; Rechteck 30 · 40 = {rahmen} minus Eckdreiecke {ecken} = {rahmen - ecken}'


def w_maehroboter():
    p, q, r = (1, 1), (3, 6), (7, 2)
    assert schuh([p, q, r]) == -14 and schuh([p, r, q]) == 14
    assert det((q[0] - p[0], q[1] - p[1]), (r[0] - p[0], r[1] - p[1])) == -28
    assert det((r[0] - q[0], r[1] - q[1]), (p[0] - q[0], p[1] - q[1])) == -28     # dieselbe Aussage von der Ecke Q aus
    return 'P → R → Q → P', 'Schnürsenkel-Formel: P, Q, R ergibt −14 (im Uhrzeigersinn), P, R, Q ergibt +14 (gegen den Uhrzeigersinn); Determinante von der Ecke Q aus ebenfalls −28'


def w_minutenzeiger():
    v = F(45, 60) * 360
    assert Decimal(45) * Decimal(6) == v
    return v, f'Anteil der vollen Drehung: 45/60 von 360° = {v}°; Decimal 45 · 6 = {v}'


def w_stundenzeiger():
    v = F(50, 2)                                           # 1° in 2 Minuten
    assert F(50, 12 * 60) * 360 == v
    return v, f'1° in 2 Minuten: 50 : 2 = {v}°; Anteil von 12 Stunden: 50/720 von 360° = {v}°'


def w_zug():
    h, m, schritte = 9, 47, 0
    while (h, m) != (12, 5):                               # Minute für Minute weiterzählen
        m += 1; schritte += 1
        if m == 60: h, m = h + 1, 0
    assert 13 + 120 + 5 == schritte
    return [schritte // 60, schritte % 60], f'Minute für Minute gezählt: {schritte} min = {schritte // 60} h {schritte % 60} min; in Teilen 13 min + 2 h + 5 min'


def w_fussball():
    h, m = 15, 30
    for dauer in (45, 15, 45):                             # Abschnitt für Abschnitt auf der Uhr weitergehen
        m += dauer; h, m = h + m // 60, m % 60
    assert (h, m) == (17, 15)
    return [h, m], 'Abschnitt für Abschnitt auf der Uhr: 15:30 → 16:15 (1. Halbzeit) → 16:30 (Pause) → 17:15 (2. Halbzeit)'


def w_teppich():
    v = Decimal(805) / Decimal(100)                        # alles in dm², dann zurück in m²
    assert v == Decimal('8.05') and 8 * 100 + 5 == 805
    return F(str(v)), '8 m² = 800 dm², mit 5 dm² sind es 805 dm²; 805 : 100 = 8,05 (Decimal)'


def w_schulgarten():
    v = 6 * 100 + F(4, 10) * 100                           # 6 a und 0,4 a getrennt
    assert Decimal('6.4') * 100 == v
    return v, f'Stellenweise: 6 a = 600 m², 0,4 a = 40 m², zusammen {v} m²; Decimal 6,4 · 100 = {v}'


def w_radweg():
    s, p = (0.0, 0.0), (1.0, 0.0)
    q = (math.cos(math.radians(64)), math.sin(math.radians(64)))
    wh = (p[0] + q[0], p[1] + q[1])                        # Summe zweier gleich langer Pfeile liegt auf der Winkelhalbierenden
    assert abs(winkel_grad(s, p, wh) - 32) < 1e-9 and abs(winkel_grad(s, q, wh) - 32) < 1e-9
    return 32, 'Koordinaten: Summe der beiden gleich langen Richtungspfeile; Winkel zu beiden Straßen je 32,000000° (Fließkomma); Probe 32° + 32° = 64°'


def w_brunnen():
    t = F(12)                                              # Wege: x-Achse und Gerade 4x − 3y = 0; Winkelhalbierende durch (2 | 1); Brunnen P(2t | t)
    p = (2 * t, t)
    d1 = abs(p[1]); d2 = abs(4 * p[0] - 3 * p[1]) / 5
    assert d1 == d2 == 12
    return d1 + d2, f'Beispiel mit Brüchen: Wege y = 0 und 4x − 3y = 0, Brunnen P(24 | 12) auf der Winkelhalbierenden: Abstände {d1} und {d2}, gleich; hin und zurück {d2} + {d2} = {d1 + d2}'


def w_heu():
    vorrat = 12 * 15                                       # in Tagesrationen
    tage, rest = 0, vorrat
    while rest >= 9: rest -= 9; tage += 1                  # Tag für Tag 9 Rationen verbrauchen
    assert rest == 0 and Decimal(12) * Decimal(15) / Decimal(9) == tage and 9 * tage == 12 * 15
    return tage, f'Vorrat {vorrat} Tagesrationen, Tag für Tag 9 verbraucht: nach {tage} Tagen leer; Produktprobe 9 · {tage} = 12 · 15 = {vorrat}'


def w_bus():
    preis = next(p for p in range(1, 100) if 30 * p == 24 * 15)   # Produkt bleibt gleich: 30 · p = 360
    assert Decimal(24) * Decimal(15) / Decimal(30) == preis
    return preis, f'Produktgleichheit: 30 · p = 24 · 15 = 360 nur für p = {preis}; Decimal 360 : 30 = {preis}'


# Quader: A(0|0|0) vorne links unten, x nach rechts, y nach hinten, z nach oben; Maße 4 x 3 x 2
def w_turnhalle():
    seil = ((0, 0, 0), (4, 0, 0)); roehre = ((4, 0, 2), (0, 3, 0))
    a, b = lage(seil, roehre), lage_probe(seil, roehre)
    assert a == b == 'windschief'
    return a, 'Koordinaten im Quader 4 x 3 x 2: Seil durch (0|0|0) mit Richtung (4|0|0), Leuchtröhre durch (4|0|2) mit Richtung (0|3|0): Kreuzprodukt nicht null, Spatprodukt nicht null = windschief; Durchprobieren der Punkte findet keinen gemeinsamen'


def w_regal():
    oben_vorne = ((0, 0, 2), (4, 0, 0)); unten_hinten = ((0, 3, 0), (4, 0, 0))
    a, b = lage(oben_vorne, unten_hinten), lage_probe(oben_vorne, unten_hinten)
    assert a == b == 'parallel'
    return a, 'Koordinaten im Quader 4 x 3 x 2: beide Kanten mit Richtung (4|0|0), durch (0|0|2) und (0|3|0): Kreuzprodukt null, kein gemeinsamer Punkt = parallel; Durchprobieren der Punkte bestätigt es'


def w_zelt():
    e, k, f = pyramide(6)
    assert (e, k, f) == (7, 12, 7)
    return k, f'Modell der Sechseck-Pyramide aufgebaut und gezählt: {e} Ecken, {k} Kanten, {f} Flächen'


def w_lampe():
    e, k, f = pyramide(8)
    assert (e, k, f) == (9, 16, 9)
    return f, f'Modell der Achteck-Pyramide aufgebaut und gezählt: {e} Ecken, {k} Kanten, {f} Flächen'


def abstand_gerade(p, a, b):
    """Abstand von p zur Geraden ab, als Quadrat (Bruch)."""
    z = det((b[0] - a[0], b[1] - a[1]), (p[0] - a[0], p[1] - a[1]))
    return F(z * z, (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2)


def w_becken_inkreis():
    a, b, c = (0, 0), (8, 0), (0, 6)                       # Beispiel-Dreieck 6-8-10
    kand = {'im Schnittpunkt der Winkelhalbierenden': (F(2), F(2)), 'im Schnittpunkt der Mittelsenkrechten': (F(4), F(3)),
            'in der Mitte der längsten Seite': (F(4), F(3)), 'in der Ecke mit dem größten Winkel': (F(0), F(0))}
    gut = [n for n, p in kand.items() if len({abstand_gerade(p, a, b), abstand_gerade(p, b, c), abstand_gerade(p, c, a)}) == 1 and abstand_gerade(p, a, b) > 0]
    assert gut == ['im Schnittpunkt der Winkelhalbierenden']
    # zweites, nicht rechtwinkliges Dreieck 13-14-15: Inkreismittelpunkt über die Seitenlängen gewichtet, alle drei Abstände 4
    a, b, c = (0, 0), (14, 0), (5, 12)
    # Inkreismittelpunkt = (a·A + b·B + c·C) : (a + b + c) mit den Gegenseiten als Gewichten: 15 (A), 13 (B), 14 (C)
    i = (F(15 * 0 + 13 * 14 + 14 * 5, 42), F(15 * 0 + 13 * 0 + 14 * 12, 42))
    assert {abstand_gerade(i, a, b), abstand_gerade(i, b, c), abstand_gerade(i, c, a)} == {F(16)}
    u = (F(7), F(33, 8))                                    # Umkreismittelpunkt des 13-14-15-Dreiecks: von den Seiten NICHT gleich weit
    assert len({(u[0] - x) ** 2 + (u[1] - y) ** 2 for x, y in (a, b, c)}) == 1 and len({abstand_gerade(u, a, b), abstand_gerade(u, b, c), abstand_gerade(u, c, a)}) == 3
    return 'im Schnittpunkt der Winkelhalbierenden', 'zwei Dreiecke mit Brüchen: im 6-8-10-Dreieck hat nur (2 | 2) zu allen drei Seiten denselben Abstand (2) und liegt innen; im 13-14-15-Dreieck hat der Inkreismittelpunkt (6 | 4) überall Abstand 4, der Umkreismittelpunkt (7 | 33/8) drei verschiedene Abstände'


def w_funkmast():
    a, b, c = (0, 0), (8, 0), (0, 6)
    gitter = [(x, y) for x in range(-10, 19) for y in range(-10, 17) if len({(x - px) ** 2 + (y - py) ** 2 for px, py in (a, b, c)}) == 1]   # alle Gitterpunkte durchsuchen
    assert gitter == [(4, 3)]
    return [4, 3], 'alle Gitterpunkte von (−10 | −10) bis (18 | 16) durchsucht: nur (4 | 3) hat zu A, B und C dasselbe Abstandsquadrat (25, also Abstand 5)'


WEG2 = {(22, 342): w_elektriker, (22, 341): w_becken, (58, 334): w_thales_messen, (58, 335): w_bojen, (68, 0): w_grundstueck, (68, -1): w_maehroboter,
        (49, 341): w_minutenzeiger, (49, 342): w_stundenzeiger, (50, 347): w_zug, (50, 348): w_fussball, (51, 318): w_teppich, (51, 319): w_schulgarten,
        (54, 471): w_radweg, (54, 472): w_brunnen, (7, 335): w_heu, (7, 336): w_bus, (30, 335): w_turnhalle, (30, 336): w_regal, (30, 6): w_zelt, (30, 8): w_lampe,
        (58, 332): w_becken_inkreis, (58, 333): w_funkmast}

FB_SPALTE = {'index': r'\d{1,4}', 'zahl': r'-?\d{1,15}(\.\d{1,15})?', 'luecke': r'-?\d{1,15}(\.\d{1,15})?'}


def de(v):
    if isinstance(v, list): return ' | '.join(de(x) for x in v)
    if isinstance(v, str): return v
    return G.wert_text(v).replace('.', ',').replace('-', '−')


def loesung_weg1(a):
    if a['y'] == 'zahl': return G.rechne(a['c'])
    if a['y'] == 'luecken': return [G.rechne(c) for c in a['c']]
    return a['a'][a['o']['index']]


def bericht():
    A = G.aufgaben()
    assert len(A) == 22 == len(WEG2) and {(a['e'], a['r']) for a in A} == set(WEG2)
    z = ['# Sachaufgaben 13 – Nachweis (22 Aufgaben, je zwei Rechenwege, Fehlbilder)', '',
         'Erzeugt von `tools/sachaufgaben13_nachweis.py` aus `inhalte/generatoren/_sachaufgaben13.py`; nicht von Hand ändern. Prüfen: `python3 -I tools/sachaufgaben13_nachweis.py --pruefen`.',
         'Weg 1 = Ausdruck `c` der Aufgabe, exakt mit Brüchen. Weg 2 = eigene, anders gebaute Rechnung im Skript. Beide müssen dasselbe liefern, sonst bricht das Skript ab.', '']
    nfb = 0
    for n, a in enumerate(A, 1):
        w1 = loesung_weg1(a)
        w2, text = WEG2[(a['e'], a['r'])]()
        gleich = (w1 == w2) if not isinstance(w1, list) else ([F(x) for x in w1] == [F(x) for x in w2])
        assert gleich, (a['f']['text'], w1, w2)
        # die Lösung im Datensatz ist genau Weg 1
        if a['y'] == 'zahl': assert F(str(a['o']['wert'])) == w1
        elif a['y'] == 'luecken': assert a['o']['werte'] == [int(x) for x in w1]
        # der Lösungsweg nennt das Ergebnis
        erg = de(w1) if a['y'] != 'luecken' else None
        if a['y'] == 'zahl': assert re.search(r'(?<![\d,])' + re.escape(erg) + r'(?![\d,])', a['w'].replace('\u202f', ' ')), (erg, a['w'])
        z += [f"## {n}. Einheit {a['e']} · {a['th']} · Etappe {a['l']} · Stufe {a['s']} · {a['g']} · {a['y']} · Platz {a['r']} · Regel {a['rg']}", '',
              f"Frage: {a['f']['text']}" + (f" [{a['f']['schablone']}]" if 'schablone' in a['f'] else ''), '']
        if a['y'] == 'auswahl': z += ['Optionen: ' + ' · '.join(f'({i}) {o}' for i, o in enumerate(a['a'])), '']
        z += [f"- Lösung: **{de(w1)}**" + (f" {a['o']['einheit']}" if a['o'].get('einheit') else '') + (f" (Option {a['o']['index']})" if a['y'] == 'auswahl' else ''),
              '- Weg 1: ' + (f"`{a['c']}` = {de(w1)}" if a['y'] == 'zahl' else ' ; '.join(f'`{c}` = {de(v)}' for c, v in zip(a['c'], w1)) if a['y'] == 'luecken' else a['w']),
              f'- Weg 2: {text} → {de(w2)}', '- Beide Wege gleich: ja', '', 'Fehlbilder:', '']
        gesehen = set()
        for nr, (f, rech) in enumerate(zip(a['fb'], a['fbn']), 1):
            art, luecke, wert, beschr, kenn, regel = f
            assert re.fullmatch(FB_SPALTE[art], wert) and 1 <= len(beschr) <= 600 and (kenn is None) == (regel is None)
            assert (art, luecke, wert) not in gesehen; gesehen.add((art, luecke, wert))
            if art == 'zahl':
                assert F(wert) == G.rechne(rech) != w1
                bel = f'`{rech}` = {de(F(wert))} ≠ {de(w1)}'
            elif art == 'luecke':
                assert F(wert) == G.rechne(rech) != w1[luecke - 1]
                bel = f'Lücke {luecke}: `{rech}` = {de(F(wert))} ≠ {de(w1[luecke - 1])}'
            else:
                assert int(wert) != a['o']['index'] and 0 <= int(wert) < len(a['a'])
                bel = f'Option {wert} „{a["a"][int(wert)]}“ ist nicht die Lösung (Option {a["o"]["index"]}; siehe Weg 1 und Weg 2)'
            z.append(f"{nr}. Wert `{wert}` – {beschr}. Nachweis: {bel}." + (f' Kennung `{kenn}` (Regel `{regel}`).' if kenn else ''))
            nfb += 1
        if a['y'] == 'auswahl': assert len(a['fb']) == len(a['a']) - 1
        z.append('')
    z += [f'Summe: {len(A)} Aufgaben, {nfb} Fehlbilder; alle Lösungen auf zwei Wegen gleich.', '']
    return '\n'.join(z), len(A), nfb


def main():
    text, n, nfb = bericht()
    if '--pruefen' in sys.argv:
        if not DATEI.exists() or DATEI.read_text(encoding='utf-8') != text:
            print(f'NICHT AKTUELL: {DATEI.relative_to(WURZEL)}'); return 1
        print(f'OK: {n} Aufgaben, {nfb} Fehlbilder, Nachweis-Datei aktuell'); return 0
    DATEI.write_text(text, encoding='utf-8')
    print(f'{DATEI.relative_to(WURZEL)} geschrieben: {n} Aufgaben, {nfb} Fehlbilder')
    return 0


if __name__ == '__main__':
    sys.exit(main())
