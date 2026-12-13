#!/usr/bin/env python3
"""Expedition „Spielplatz-Umbau“ (Klasse 7): zusammengesetzte Fläche · Ausmultiplizieren · Summe mal Summe · Ausklammern.
Aufruf: python3 -I inhalte/generatoren/expedition_spielplatz.py → inhalte/expeditionen/7-spielplatz.json
Alle Lösungen rechnet das Programm (Fraction, exakt); jeder Teil nennt die Werte, die er braucht (kein Folgefehler-Domino)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _exp7 import B, Fr, auswahl, luecken, schreibe, zahl  # noqa: E402

# Maße des Spielplatzes (Breite x = 6 m, Länge x + 4 = 10 m)
X, LAENGE = 6, 10
ANBAU_L, ANBAU_B = 4, 3
assert LAENGE == X + 4
flaeche_a = LAENGE * X + ANBAU_L * ANBAU_B
assert flaeche_a == 72
# Plan 2: x · (x + 4) = x² + 4x
b_koef = [1, 4]
# Plan 3: (x + 2) · (x + 10) = x² + 12x + 20; alt: x² + 4x → dazu 8x + 20
c_koef = [1, 2 + 10, 2 * 10]
assert c_koef == [1, 12, 20]
zus = lambda x: 8 * x + 20  # noqa: E731
assert (X + 2) * (X + 10) - X * (X + 4) == zus(X) == 68
PAKET = 4
pakete = Fr(zus(X), PAKET)
assert pakete == 17

FL, MA, SU, AK = (B('messen.flaechen_vielecke', 'zusammengesetzt'), B('terme.umformen', 'ausmultiplizieren'),
                  B('terme.umformen_teil2', 'summe_mal_summe'), B('terme.umformen_teil2', 'ausklammern'))

figur = {'typ': 'figur',
         'punkte': {'_A': [0, 3], '_B': [6, 3], '_C': [6, 0], '_D': [10, 0], '_E': [10, 9], '_F': [0, 9]},
         'flaeche': ['_A', '_B', '_C', '_D', '_E', '_F'],
         'linien': [['_A', '_B', ''], ['_B', '_C', '3 m'], ['_C', '_D', '4 m'], ['_D', '_E', ''], ['_E', '_F', '10 m'], ['_F', '_A', '6 m']],
         'rechter_winkel': [['_A', '_B', '_C'], ['_E', '_F', '_A']]}

schreibe({
    'schluessel': '7-spielplatz', 'titel': 'Spielplatz-Umbau',
    'einleitung': 'Der Spielplatz hinter deiner Schule ist ein Rechteck: 10 m lang und 6 m breit. Die Gemeinde will ihn vergrößern und lässt dafür drei Pläne vergleichen. '
                  'Du hilfst beim Rechnen.',
    'voraussetzungen': [MA, SU, AK, FL],
    'teile': [
        zahl('a', 'Plan 1: Der alte Spielplatz ist 10 m lang und 6 m breit. An einer Ecke wird ein Rechteck von 4 m Länge und 3 m Breite angebaut, es entsteht eine L-förmige Fläche (siehe Skizze). '
                  'Wie groß ist der Spielplatz nach dem Anbau?',
             flaeche_a, '10 * 6 + 4 * 3',
             'Gegeben: altes Rechteck 10 m · 6 m, Anbau 4 m · 3 m. Gesucht: Fläche der L-Form. Ansatz: Fläche = altes Rechteck + Anbau. Rechnung: 10 · 6 = 60; 4 · 3 = 12; 60 + 12 = 72. '
             'Antwort: Der Spielplatz hat danach 72 m².',
             'Zerlege die L-Form in zwei Rechtecke und rechne beide Flächen aus.', FL, einheit='m²', grafik=figur),
        luecken('b', 'Plan 2: Die Breite des Spielplatzes ist noch offen. Sie heißt x (in Metern). Die Länge ist immer 4 m länger als die Breite, also (x + 4) m. '
                     'Der Flächeninhalt ist A = x · (x + 4). Schreibe A ohne Klammer.',
                'A = □x² + □x', 'Trage die Zahl vor x² und die Zahl vor x ein, in dieser Reihenfolge', b_koef, [str(v) for v in b_koef],
                'Jeder Summand in der Klammer wird mit x multipliziert: x · (x + 4) = x · x + x · 4 = x² + 4x. Die Zahl vor x² ist 1, die Zahl vor x ist 4.',
                'x · x ist x², und x · 4 ist 4x.', MA),
        luecken('c', 'Plan 3: Der Spielplatz wird breiter und länger. Er war x Meter breit und (x + 4) Meter lang. Die Breite wächst um 2 m, die Länge um 6 m. '
                     'Die neuen Maße sind (x + 2) m und (x + 10) m. Schreibe den neuen Flächeninhalt A = (x + 2) · (x + 10) ohne Klammern.',
                'A = □x² + □x + □', 'Trage die drei Zahlen in dieser Reihenfolge ein: vor x², vor x, ohne x', c_koef, [str(v) for v in c_koef],
                '(x + 2) · (x + 10) = x · x + x · 10 + 2 · x + 2 · 10 = x² + 10x + 2x + 20 = x² + 12x + 20.',
                'Jedes Glied der ersten Klammer wird mit jedem Glied der zweiten multipliziert: vier Produkte. Danach fasst du 10x + 2x zusammen.', SU),
        auswahl('d', 'Bei Plan 3 kommen 8x + 20 Quadratmeter Spielfläche dazu (x ist die alte Breite in Metern). Das Pflaster wird in Paketen zu je 4 m² geliefert. '
                     'Welche Schreibweise zeigt dir sofort, wie viele Pakete du brauchst?',
                '4 · (2x + 5)', ['4 · (2x + 20)', '4 · (8x + 20)', 'x · (8 + 20)'],
                'Der gemeinsame Faktor von 8x und 20 ist 4: 8x = 4 · 2x und 20 = 4 · 5, also 8x + 20 = 4 · (2x + 5). Die Zahl in der Klammer sagt, wie viele Pakete es sind. '
                'Falsch: 4 · (2x + 20) ergibt 8x + 80 (die 20 wurde nicht durch 4 geteilt); 4 · (8x + 20) ergibt 32x + 80 (gar nichts geteilt); x · (8 + 20) ergibt 28x '
                '(x steckt nicht in der 20).',
                'Welche Zahl passt in 8x und in 20, sodass beide Zahlen sich damit teilen lassen?', AK, pos=1),
        zahl('e', 'Bei Plan 3 ist x = 6: Der alte Spielplatz ist 6 m breit und 10 m lang. Es kommen 8x + 20 Quadratmeter dazu, und ein Paket Pflaster deckt 4 m². '
                  'Wie viele Pakete brauchst du? (Es geht genau auf.)',
             pakete, '(8 * 6 + 20) / 4',
             'Gegeben: x = 6, zusätzliche Fläche 8x + 20 m², ein Paket 4 m². Gesucht: Anzahl der Pakete. Ansatz: 8x + 20 = 4 · (2x + 5), die Klammer zählt die Pakete. '
             'Rechnung: 2 · 6 + 5 = 17. Probe: 8 · 6 + 20 = 68 m² und 68 : 4 = 17. Antwort: Du brauchst 17 Pakete.',
             'Setze x = 6 in die Klammer von 4 · (2x + 5) ein.', AK, einheit='Pakete'),
    ],
})
