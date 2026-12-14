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
b_koef = [1, 4]                                     # x · (x + 4) = x² + 4x
c_koef = [1, 2 + 10, 2 * 10]                        # (x + 2) · (x + 10) = x² + 12x + 20
assert c_koef == [1, 12, 20]
zus = lambda x: 8 * x + 20                          # (x² + 12x + 20) − (x² + 4x)
assert (X + 2) * (X + 10) - X * (X + 4) == zus(X) == 68
assert all(zus(x) % 4 == 0 for x in range(0, 50))   # für jede ganze Zahl x passen ganze Pakete
plan2 = (X + 2) * (X + 10)
assert plan2 == 128 and plan2 - flaeche_a == 56 and X * (X + 4) + zus(X) - flaeche_a == 56

FL, MA, SU, AK = (B('messen.flaechen_vielecke', 'zusammengesetzt'), B('terme.umformen', 'ausmultiplizieren'),
                  B('terme.umformen_teil2', 'summe_mal_summe'), B('terme.umformen_teil2', 'ausklammern'))

figur = {'typ': 'figur',
         'punkte': {'_A': [0, 3], '_B': [6, 3], '_C': [6, 0], '_D': [10, 0], '_E': [10, 9], '_F': [0, 9]},
         'flaeche': ['_A', '_B', '_C', '_D', '_E', '_F'],
         'linien': [['_A', '_B', ''], ['_B', '_C', '3 m'], ['_C', '_D', '4 m'], ['_D', '_E', ''], ['_E', '_F', '10 m'], ['_F', '_A', '6 m']],
         'rechter_winkel': [['_B', '_C', '_D'], ['_C', '_D', '_E'], ['_D', '_E', '_F'], ['_E', '_F', '_A'], ['_F', '_A', '_B']]}

schreibe({
    'schluessel': '7-spielplatz', 'titel': 'Spielplatz-Umbau',
    'einleitung': 'Der Spielplatz hinter deiner Schule ist ein Rechteck: 10 m lang und 6 m breit. Die Gemeinde will ihn vergrößern und lässt dafür zwei Pläne vergleichen. '
                  'Du hilfst beim Rechnen und merkst dir die Ergebnisse, denn am Ende werden die Pläne verglichen.',
    'voraussetzungen': [MA, SU, AK, FL],
    'teile': [
        zahl('a', 'Plan 1: Der alte Spielplatz ist 10 m lang und 6 m breit. An einer Ecke wird ein Rechteck von 4 m Länge und 3 m Breite angebaut, es entsteht eine L-förmige Fläche (siehe Skizze). '
                  'Wie groß ist der Spielplatz nach dem Anbau? Merke dir das Ergebnis für den Vergleich in Teil e.',
             flaeche_a, '10 * 6 + 4 * 3',
             'Gegeben: altes Rechteck 10 m · 6 m, Anbau 4 m · 3 m. Gesucht: Fläche der L-Form. Ansatz: Fläche = altes Rechteck + Anbau. Rechnung: 10 · 6 = 60; 4 · 3 = 12; 60 + 12 = 72. '
             'Antwort: Der Spielplatz hat danach 72 m².',
             'Zerlege die L-Form in zwei Rechtecke und rechne beide Flächen aus.', FL, einheit='m²', grafik=figur),
        luecken('b', 'Für Plan 2 beschreibst du den alten Spielplatz mit einer Variablen: Er ist x Meter breit (heute x = 6) und immer 4 m länger als breit, also (x + 4) Meter lang. '
                     'Der Flächeninhalt ist A = x · (x + 4). Schreibe A ohne Klammer.',
                'A = □x² + □x', 'Trage die Zahl vor x² und die Zahl vor x ein, in dieser Reihenfolge', b_koef, [str(v) for v in b_koef],
                'Verteilungsgesetz: a · (b + c) = a · b + a · c. Hier ist a = x, b = x und c = 4. Also x · (x + 4) = x · x + x · 4 = x² + 4x. Die Zahl vor x² ist 1, die Zahl vor x ist 4. '
                'Probe mit x = 6: 6 · 10 = 60 und 6² + 4 · 6 = 36 + 24 = 60.',
                'Das Verteilungsgesetz sagt, wie man eine Klammer auflöst, vor der ein Faktor steht. Was ist hier der Faktor vor der Klammer?', MA),
        luecken('c', 'Plan 2: Der Spielplatz wird breiter und länger. Die Breite wächst um 2 m, die Länge um 6 m. Die neuen Maße sind (x + 2) m und (x + 10) m. '
                     'Schreibe den neuen Flächeninhalt A = (x + 2) · (x + 10) ohne Klammern.',
                'A = □x² + □x + □', 'Trage die drei Zahlen in dieser Reihenfolge ein: vor x², vor x, ohne x', c_koef, [str(v) for v in c_koef],
                '(x + 2) · (x + 10) = x · x + x · 10 + 2 · x + 2 · 10 = x² + 10x + 2x + 20 = x² + 12x + 20. Probe mit x = 6: 8 · 16 = 128 und 36 + 72 + 20 = 128.',
                'Jedes Glied der ersten Klammer wird mit jedem Glied der zweiten multipliziert: vier Produkte. Danach fasst du die x-Glieder zusammen.', SU),
        auswahl('d', 'Der alte Spielplatz hat die Fläche x² + 4x (Teil b), Plan 2 hat x² + 12x + 20 (Teil c). Der Unterschied ist (x² + 12x + 20) − (x² + 4x) = 8x + 20 Quadratmeter zusätzliche Fläche. '
                     'Dafür wird Pflaster in Paketen zu je 4 m² geliefert; x ist eine ganze Zahl (in Metern). Welche Schreibweise zeigt dir sofort, wie viele Pakete du brauchst?',
                '4 · (2x + 5)', ['4 · (2x + 20)', '4 · (8x + 20)', 'x · (8 + 20)'],
                'Herleitung: (x² + 12x + 20) − (x² + 4x) = x² − x² + 12x − 4x + 20 = 8x + 20. Der gemeinsame Faktor von 8x und 20 ist 4: 8x = 4 · 2x und 20 = 4 · 5, also 8x + 20 = 4 · (2x + 5). '
                'Die Zahl in der Klammer sagt, wie viele Pakete es sind; für jede ganze Zahl x ist sie ganz. '
                'Falsch: 4 · (2x + 20) ergibt 8x + 80 (die 20 wurde nicht durch 4 geteilt); 4 · (8x + 20) ergibt 32x + 80 (gar nichts geteilt); x · (8 + 20) ergibt 28x '
                '(x steckt nicht in der 20).',
                'Welche Zahl passt in 8x und in 20, sodass beide sich damit teilen lassen?', AK, pos=1),
        zahl('e', 'Jetzt vergleichst du die beiden Pläne für x = 6. Plan 1 hat 72 m² (Teil a). Plan 2 hat die Fläche des alten Spielplatzes (6 m · 10 m) plus die zusätzlichen 8x + 20 Quadratmeter. '
                  'Um wie viele Quadratmeter ist Plan 2 größer als Plan 1?',
             56, '6 * 10 + (8 * 6 + 20) - 72',
             'Gegeben: x = 6, Plan 1 = 72 m², alter Spielplatz 6 · 10 = 60 m², Zuwachs 8x + 20 = 8 · 6 + 20 = 68 m² (das sind 17 Pakete zu 4 m²). Gesucht: Plan 2 minus Plan 1. '
             'Rechnung: Plan 2 = 60 + 68 = 128 m²; 128 − 72 = 56. Probe: (6 + 2) · (6 + 10) = 8 · 16 = 128. Antwort: Plan 2 ist um 56 m² größer als Plan 1.',
             'Rechne zuerst die Fläche von Plan 2 aus und ziehe dann die 72 m² von Plan 1 ab.', AK, einheit='m²'),
    ],
})
