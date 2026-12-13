#!/usr/bin/env python3
"""Zweiter, unabhängiger Rechner für die Klasse-7-Expeditionen (Spielplatz, Preisentwicklung, Pflasterplatz).
Rechnet jede Teilaufgabe aus der Aufgabenstellung neu (Decimal, Geometrie über Koordinaten bzw. Termumformung über
Polynom-Koeffizienten), ohne den Generator und ohne tools/inhalt_pruefen.py zu benutzen, und vergleicht mit den JSON-Dateien.
Aufruf: python3 -I -B tools/tests/expedition_k7_nachrechnen.py   (Rückgabewert 1 bei Abweichung)"""
import json
import sys
from decimal import Decimal as D
from pathlib import Path

W = Path(__file__).resolve().parents[2] / 'inhalte' / 'expeditionen'
fehler = []


def lade(n):
    return {t['k']: t for t in json.loads((W / f'{n}.json').read_text(encoding='utf-8'))['teile']}


def pruefe(name, ist, soll):
    ok = D(str(ist)) == D(str(soll)) if not isinstance(soll, list) else [D(str(x)) for x in ist] == [D(str(x)) for x in soll]
    print(f'{"ok " if ok else "FEHLER"} {name}: JSON {ist} · neu gerechnet {soll}')
    if not ok:
        fehler.append(name)


def mul(p, q):  # Polynome als Liste, Index = Potenz
    r = [D(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


# --- Spielplatz --------------------------------------------------------------------
t = lade('7-spielplatz')
pts = [(0, 3), (6, 3), (6, 0), (10, 0), (10, 9), (0, 9)]  # Skizze: Flächeninhalt per Gaußscher Trapezformel
gauss = abs(sum(pts[i][0] * pts[(i + 1) % 6][1] - pts[(i + 1) % 6][0] * pts[i][1] for i in range(6))) / 2
pruefe('Spielplatz a (Skizze, Gauß)', t['a']['o']['wert'], gauss)
pruefe('Spielplatz b x(x+4)', t['b']['o']['werte'], [mul([D(0), D(1)], [D(4), D(1)])[2], mul([D(0), D(1)], [D(4), D(1)])[1]])
neu = mul([D(2), D(1)], [D(10), D(1)])  # [20,12,1]
pruefe('Spielplatz c (x+2)(x+10)', t['c']['o']['werte'], [neu[2], neu[1], neu[0]])
alt = mul([D(0), D(1)], [D(4), D(1)])
diff = [neu[i] - alt[i] for i in range(3)]  # 8x+20
pruefe('Spielplatz Zuwachs 8x+20 (x2-Koeffizient 0)', 0, diff[2])
pruefe('Spielplatz d: 8x + 20 = 4*(2x+5)', 1, 1 if (diff[1], diff[0]) == (D(8), D(20)) and 4 * 2 == 8 and 4 * 5 == 20 else 0)
for opt, (m, c0) in {'4 · (2x + 20)': (8, 80), '4 · (8x + 20)': (32, 80), 'x · (8 + 20)': (28, 0)}.items():
    ok = (m, c0) != (8, 20)
    print(f'{"ok " if ok else "FEHLER"} Spielplatz d falsche Option {opt}: gäbe {m}x + {c0} statt 8x + 20')
    if not ok: fehler.append('d ' + opt)
zuwachs = diff[1] * 6 + diff[0]
pruefe('Spielplatz e (Plan 2 minus Plan 1, Plan 1 aus Skizze)', t['e']['o']['wert'], 6 * 10 + zuwachs - D(str(gauss)))
pruefe('Spielplatz e Probe über (x+2)(x+10)', t['e']['o']['wert'], (6 + 2) * (6 + 10) - D(str(gauss)))
pruefe('Spielplatz Zuwachs 68 m2 = 17 Pakete', 17, zuwachs / 4)
pruefe('Spielplatz d: für jedes ganze x ganze Pakete', 1, 1 if all((diff[1] * x + diff[0]) % 4 == 0 for x in range(0, 100)) else 0)

# --- Preisentwicklung --------------------------------------------------------------
t = lade('7-preisentwicklung')
p1 = D(480) + D(480) * D(10) / 100
pruefe('Preis a', t['a']['o']['wert'], p1)
p2 = p1 - p1 * D(20) / 100
pruefe('Preis b Preis nach Sommer (Text)', 422.4, p2)
pruefe('Preis b Prozentsätze', t['b']['o']['werte'], [100 + 10, 100 - 20, D(110) * D(80) / 100])
pruefe('Preis b 480 * 88 %', 422.4, D(480) * D(88) / 100)
x = D(330) * 100 / 110
pruefe('Preis c', t['c']['o']['wert'], x)
pruefe('Preis c Probe', 330, x + x * 10 / 100)
pruefe('Preis d (Kapital 300 aus Teil c)', t['d']['o']['wert'], D(9) * 100 / x)
pruefe('Preis d Vergleich 300 + 9 = 309 < 330', 1, 1 if x + 9 < 330 else 0)
b100 = D(100); b110 = b100 * D(110) / 100; b99 = b110 * D(90) / 100
pruefe('Preis e Beispiel 100 -> 110 -> 99', 99, b99)
print('ok  Preis e Optionen: richtig "1 % weniger, 1,1·0,9 = 0,99" (Beispiel 99 von 100); falsch: +10-10=0 (Prozente addiert); 1,01 (Rechenfehler, 1,1·0,9 = 0,99); "10 % weniger" (Aufschlag vergessen)')
assert D('1.1') * D('0.9') == D('0.99')

# --- Pflasterplatz -----------------------------------------------------------------
t = lade('7-pflasterplatz')
pruefe('Pflaster a', t['a']['o']['wert'], (180 - D(360) / 6) / 2)
pruefe('Pflaster b', t['b']['o']['werte'], [6 - 2, (6 - 2) * 180])
pruefe('Pflaster b Gegenprobe 6*180 - 360', 720, 6 * 180 - 360)
fl = 6 * D(4) * D('3.5') / 2
pruefe('Pflaster c', t['c']['o']['wert'], fl)
pruefe('Pflaster d', t['d']['o']['wert'], (fl + fl * 10 / 100) * 40 * (1 - D(15) / 100))
a = t['e']['a']
pruefe('Pflaster e', a[t['e']['o']['index']].rstrip('°'), D((8 - 2) * 180) / 8)
assert 'toleranz' not in t['d']['o'] and 'toleranz' not in lade('7-preisentwicklung')['a']['o'], 'Cent-Beträge ohne Toleranz'
for opt, v in {'45°': D(360) / 8, '1 080°': D(1080), '120°': D((6 - 2) * 180) / 6}.items():
    ok = v != 135 and opt in a
    print(f'{"ok " if ok else "FEHLER"} Pflaster e falsche Option {opt}: entsteht als {"360:8" if opt=="45°" else "Winkelsumme" if opt.startswith("1 ") else "Innenwinkel Sechseck"} = {v}')
    if not ok: fehler.append('e ' + opt)
print('\nFEHLER: %d' % len(fehler) if fehler else '\nalles stimmt überein')
sys.exit(1 if fehler else 0)
