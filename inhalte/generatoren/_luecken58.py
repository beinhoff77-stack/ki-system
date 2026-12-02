#!/usr/bin/env python3
"""Fünf neue Etappen für belegte Lücken im Lehrplanabgleich (Auftrag schreiber-luecken58, 02.12.2026), Klassen 5 und 6.

Belege: inhalte/recherche/lehrplan-2026-12/fehlt-wirklich.md (Liste 1, Nr. 9, 13, 14), abgleich.md, punkte_gym.tsv, punkte_rs.tsv;
inhalte/pruefmaterial/gym/auswertung.md (Zahlenfolgen 8x) und katalog.md (nur Typ und Niveau; Zahlen, Einkleidung und Wortlaut eigen).

  18 zahlen.rechengesetze        · zahlenfolge „Zahlenfolgen fortsetzen“           (Nr. 14, Kür für alle)                nach sach
  26 groessen.proportional       · graph    „Zuordnungen im Graphen lesen“          (Nr. 9, RS M6 6.1; Teil 2 von 26)     nach pruefen
                                 · faktor   „Faktor und Ursprungshalbgerade“        (Nr. 9, RS M6 6.2; Teil 2 von 26)     nach graph
                                 · verhaeltnis „Verhältnisgleichungen lösen“        (Nr. 9, RS M6 6.3; Teil 1 von 26)     nach geschickt
  99 messen.flaechen_vielecke    · herleiten „Warum gilt die Flächenformel?“        (Nr. 13, Gym M6 2.1/3)                nach trapez

Verfahren wie _luecken_kl7_rs.py: die Karte kommt NACH allen bisherigen Abschnitten des Generators an die Stelle „nach <lernziel>“ (Karte, Abschnitt,
teilfaehigkeiten, bewertung.lernziele_vertiefung), die Aufgaben HINTEN an aufgaben; alte Karten und Aufgaben bleiben Zeichen für Zeichen gleich.
Je Karte: 18 Übungen (Stufe 1/2/3 = 4/6/8 mit 2/≥3/≥5 Typen), 2 Knobel (bonus), 1 Test, 3 Korrektur, 6 Sicherung = 30.
Jede Lösung wird hier nachgerechnet (Zahl/Lücken über „c“), jedes Fehlbild trägt seine Rechnung; jede Auswahl hat genau eine richtige Antwort.
Fehlbilder stehen in inhalte/plan/luecken58-fehlbilder.json (Register-Schlüssel T:<thema>#<Index>).

Aufruf: aus den Generatoren (Abschnitt „LUECKEN58“) oder  python3 -I inhalte/generatoren/_luecken58.py --blind <ziel.json> [<soll.json>]  (Blindlösungs-Datei)
        python3 -I inhalte/generatoren/_luecken58.py            (Bau prüfen, nichts schreiben)
"""
import collections
import json
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.dont_write_bytecode = True
HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
from _bausatz import jw, rechne  # noqa: E402,F401
from _luecken_kl7_rs import Z, L, Wahl, zf, cz, kz, koord  # noqa: E402,F401

INHALTE = HIER.parent
THEMEN = INHALTE / 'themen'
KANN = INHALTE / 'kann'
FEHLBILDER = INHALTE / 'plan' / 'luecken58-fehlbilder.json'
QUELLE_SCHLUESSEL = 'luecken58'
PLAN = {('uebung', 1): 4, ('uebung', 2): 6, ('uebung', 3): 8, ('bonus', 3): 2, ('test', 2): 1, ('korrektur', 2): 3, ('sicherung', 2): 6}


# ------------------------------------------------------------------ Schreibweise und Zeichnungen
def fl(xs, ende=''):
    """Folge als Text: 3, 7, 11"""
    return ', '.join(zf(x) for x in xs) + ende


def tab(kopf, zeilen):
    return {'typ': 'tabelle', 'kopf': list(kopf), 'zeilen': [list(z) for z in zeilen]}


def graph_pl(pts, sx=1, sy=5, nx='Zeit in min', ny='Höhe in cm', punkte=(), xmax=None, ymax=None):
    """Streckenzug durch die Punkte pts (Koordinatensystem, x und y ab 0)."""
    xs = xmax if xmax is not None else max(p[0] for p in pts)
    ys = ymax if ymax is not None else max(p[1] for p in pts)
    g = {'typ': 'koordinaten', 'x': [0, int(xs) + 1], 'y': [0, int(ys) + sy],
         'strecken': [[pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1]] for i in range(len(pts) - 1)],
         'schritt_x': sx, 'schritt_y': sy, 'name_x': nx, 'name_y': ny}
    if punkte: g['punkte'] = [{'x': p[0], 'y': p[1], **({'name': p[2]} if len(p) > 2 else {})} for p in punkte]
    return g


def interp(pts, x):
    """Wert des Streckenzugs bei x (exakt)."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1:
            return Fr(y0) + Fr(y1 - y0, x1 - x0) * (x - x0)
    raise ValueError(x)


def U_(aufg):
    def U(s_, g, a):
        aufg.append(('uebung', s_, g, a))
    return U


# ================================================================== Karte 1: zahlenfolge (18)  Nr. 14
def karte_zahlenfolge():
    karte = {
        'lernziel': 'zahlenfolge', 'titel': 'Zahlenfolgen fortsetzen',
        'einstieg': 'Beim Treppensteigen zählst du jede dritte Stufe: 3, 6, 9, 12, … Welche Zahl kommt als Nächstes? '
                    'Eine Reihe von Zahlen, die nach einer festen Regel weitergeht, heißt ⟦Zahlenfolge⟧.',
        'woerter': [['Zahlenfolge', 'Zahlen, die nach einer festen Regel nacheinander kommen'],
                    ['Glied', 'eine einzelne Zahl der Folge'],
                    ['Bildungsregel', 'die Vorschrift, wie man von einem Glied zum nächsten kommt'],
                    ['Differenz', 'der Unterschied zweier Zahlen, das Ergebnis einer Minus-Rechnung']],
        'bild': tab(['Glied', '1.', '2.', '3.', '4.', '5.'], [['Zahl', '3', '7', '11', '15', '?']]),
        'schritte': [
            {'text': 'Folge 3, 7, 11, 15, …: Rechne von Glied zu Glied die ⟦Differenz⟧: 7 − 3 = 4, 11 − 7 = 4, 15 − 11 = 4.',
             'bild': {'zeilen': [['Zahl', '3', '7', '11', '15'], ['Schritt', '', '+ 4', '+ 4', '+ 4']]}},
            {'text': 'Immer + 4. Das nächste Glied ist 15 + 4 = ⟦19⟧.'},
            {'text': 'Folge 2, 6, 18, 54, …: Die Differenzen 4, 12, 36 sind verschieden. Prüfe mit Teilen: 6 : 2 = 3, 18 : 6 = 3, 54 : 18 = 3. '
                     'Immer mal 3, das nächste Glied ist 54 · 3 = ⟦162⟧.'},
            {'text': 'Folge 1, 2, 4, 7, 11, …: Die Differenzen 1, 2, 3, 4 wachsen jedes Mal um 1. Die nächste Differenz ist 5: 11 + 5 = ⟦16⟧.',
             'bild': {'zeilen': [['Zahl', '1', '2', '4', '7', '11', '?'], ['Schritt', '', '+ 1', '+ 2', '+ 3', '+ 4', '+ 5']]}},
            {'text': 'Probe: Die Regel muss bei jedem Glied passen, nicht nur bei den ersten beiden.'},
        ],
        'fehler': 'Nur die erste Differenz benutzen: Bei 2, 6, 18, 54 ergibt 6 − 2 = 4 noch keine Regel, denn 18 − 6 = 12. '
                  'Erst wenn die Regel bei jedem Schritt passt (hier: immer mal 3), darfst du fortsetzen.',
        'regel': 'Rechne von Glied zu Glied: Bleibt die ⟦Differenz⟧ gleich, wird immer dasselbe addiert. Bleibt der Quotient gleich, wird immer mit derselben Zahl '
                 'malgenommen. Wachsen die Differenzen gleichmäßig, zähle sie weiter.',
    }
    kann = 'eine Zahlenfolge nach ihrer Regel (gleiche Differenz, gleicher Faktor, gleichmäßig wachsende Differenz) fortsetzen und fehlende Glieder bestimmen'
    A = Wahl()
    aufg = []
    U = U_(aufg)
    # ---- Stufe 1
    U(1, 'direkt', Z('Setze die Folge fort: 4, 9, 14, 19, … Welche Zahl kommt als Nächstes?', 24, '19 + 5',
                     'Die Differenzen sind 9 − 4 = 5, 14 − 9 = 5, 19 − 14 = 5. Also immer + 5: 19 + 5 = 24.',
                     'Rechne von Glied zu Glied den Unterschied aus.',
                     fb=[(38, '19 * 2', 'verdoppelt statt die Differenz 5 addiert'), (20, '19 + 1', 'nur um 1 weitergezählt')]))
    U(1, 'erkennen', A('Welche Regel gehört zur Folge 5, 10, 20, 40, 80, …?', 'immer mal 2',
                       [('immer plus 5', 'nur die erste Differenz 10 − 5 = 5 gesehen'), ('immer plus 10', 'die Differenz 20 − 10 = 10 für die Regel gehalten'),
                        ('immer mal 5', 'den ersten Faktor 5 für die Regel gehalten')],
                       'Teile von Glied zu Glied: 10 : 5 = 2, 20 : 10 = 2, 40 : 20 = 2, 80 : 40 = 2. Immer mal 2. Die Differenzen 5, 10, 20, 40 sind verschieden.',
                       'Prüfe Differenzen und Quotienten. Welche bleiben gleich?'))
    U(1, 'direkt', Z('Setze die Folge fort: 1, 3, 9, 27, … Welche Zahl kommt als Nächstes?', 81, '27 * 3',
                     'Die Differenzen 2, 6, 18 sind verschieden. Die Quotienten 3 : 1, 9 : 3, 27 : 9 sind immer 3. Also immer mal 3: 27 · 3 = 81.',
                     'Sind die Differenzen gleich? Wenn nicht: Teile von Glied zu Glied.',
                     fb=[(54, '27 * 2', 'mal 2 statt mal 3'), (45, '27 + 18', 'die letzte Differenz 18 noch einmal addiert')]))
    U(1, 'erkennen', A('Welche Folge hat die Regel „immer minus 3“?', '20, 17, 14, 11, …',
                       [('3, 6, 9, 12, …', 'plus 3 statt minus 3'), ('20, 10, 5, 0, …', 'durch 2 geteilt'), ('20, 18, 16, 14, …', 'minus 2 statt minus 3')],
                       'Bei 20, 17, 14, 11 ist jede Zahl um 3 kleiner als die davor: 20 − 3 = 17, 17 − 3 = 14, 14 − 3 = 11.',
                       'Rechne bei jeder Folge von Glied zu Glied.'))
    # ---- Stufe 2
    a5 = [3, 4, 6, 9, 13]
    U(2, 'mehrschritt', L('Bei der Folge 3, 4, 6, 9, 13, … werden die Schritte jedes Mal um 1 größer. Wie heißen das 6. und das 7. Glied?',
                          '6. Glied: □; 7. Glied: □', [18, 24], ['13 + 5', '13 + 5 + 6'],
                          'Die Schritte sind 1, 2, 3, 4. Der nächste Schritt ist 5: 13 + 5 = 18. Dann 6: 18 + 6 = 24.',
                          'Welcher Schritt kommt nach 1, 2, 3, 4? Dann der nächste.', 'Trage das 6. und das 7. Glied ein.',
                          fb=[(1, 17, '13 + 4', 'den letzten Schritt 4 noch einmal addiert'), (2, 23, '13 + 5 + 5', 'zweimal den Schritt 5 addiert')]))
    U(2, 'einkleidung', Z('In einer Spardose sind 12 €. Jede Woche kommen 5 € dazu. Wie viele Euro sind es nach 6 Wochen?', 42, '12 + 5 * 6',
                          'Nach 1 Woche: 17 €, dann 22 €, 27 €, 32 €, 37 €, nach 6 Wochen 42 €. Rechnung: 12 + 6 · 5 = 12 + 30 = 42.',
                          'Wie viele Male werden 5 € dazugelegt?', einheit='€',
                          fb=[(47, '12 + 5 * 7', 'eine Woche zu viel gezählt'), (30, '5 * 6', 'die 12 € vom Anfang vergessen')]))
    U(2, 'umkehr', Z('Eine Folge hat die Regel „immer plus 7“. Ihr 5. Glied ist 40. Welche Zahl ist das 1. Glied?', 12, '40 - 4 * 7',
                     'Vom 1. zum 5. Glied sind es 4 Schritte. Rückwärts: 40 − 4 · 7 = 40 − 28 = 12. Probe: 12, 19, 26, 33, 40.',
                     'Wie viele Schritte liegen zwischen dem 1. und dem 5. Glied?',
                     fb=[(33, '40 - 7', 'nur einen Schritt zurückgegangen'), (5, '40 - 5 * 7', 'fünf Schritte statt vier zurückgegangen')]))
    g4 = tab(['Figur', '1', '2', '3', '4'], [['Plättchen', '5', '8', '11', '14']])
    U(2, 'darstellung', Z('Die Tabelle zeigt, wie viele Plättchen die ersten vier Figuren einer Folge haben. Wie viele Plättchen hat Figur 6?', 20, '14 + 3 * 2',
                          'Von Figur zu Figur kommen 3 Plättchen dazu: 8 − 5 = 3, 11 − 8 = 3, 14 − 11 = 3. Figur 5: 17, Figur 6: 20.',
                          'Um wie viel wächst die Zahl der Plättchen von Figur zu Figur?', grafik=g4,
                          fb=[(17, '14 + 3', 'Figur 5 statt Figur 6'), (28, '14 * 2', 'die 14 verdoppelt')]))
    U(2, 'mehrschritt', Z('In der Folge 7, 13, ___, 25, 31 fehlt ein Glied. Die Folge hat eine feste Differenz. Welche Zahl fehlt?', 19, '13 + 6',
                          '13 − 7 = 6. Die Differenz ist 6. Das fehlende Glied: 13 + 6 = 19. Probe: 19 + 6 = 25.',
                          'Berechne zuerst die feste Differenz aus zwei Nachbarn, die du kennst.',
                          fb=[(18, '13 + 5', 'die Differenz 5 statt 6 benutzt'), (20, '25 - 5', 'rückwärts von 25 mit der falschen Differenz 5')]))
    U(2, 'einkleidung', Z('Eine Zelle teilt sich jede Stunde in zwei Zellen. Zu Beginn ist eine Zelle da. Nach 1 Stunde sind es 2 Zellen. '
                          'Wie viele Zellen sind es nach 6 Stunden, wenn sich alle Zellen jede Stunde teilen?', 64, '2 * 2 * 2 * 2 * 2 * 2',
                          'Anzahl nach 1, 2, 3, 4, 5, 6 Stunden: 2, 4, 8, 16, 32, 64. Jede Stunde mal 2.',
                          'Wird jede Stunde dieselbe Zahl addiert oder malgenommen?',
                          fb=[(12, '2 * 6', 'jede Stunde 2 addiert statt mal 2 gerechnet'), (32, '2 * 2 * 2 * 2 * 2', 'einen Schritt zu wenig')]))
    # ---- Stufe 3
    U(3, 'fehler', A('Ein Kind setzt die Folge 6, 9, 12, 15, … so fort: 18, 21, 25, 28. Was ist falsch?',
                     'Nach 21 muss 24 kommen, denn die Regel heißt immer plus 3.',
                     [('Nach 18 muss 20 kommen, denn die Schritte werden größer.', 'gleichmäßig wachsende Schritte angenommen'),
                      ('Die Folge muss mit mal 3 weitergehen, also 45, 135 und so weiter.', 'Faktor statt Differenz benutzt'),
                      ('Bei 21 beginnt eine neue Regel, deshalb stimmt die Fortsetzung.', 'Regelwechsel ohne Grund angenommen')],
                     'Die Differenz ist 15 − 12 = 3 und 9 − 6 = 3. Richtig: 18, 21, 24, 27. Das Kind hat nach 21 plötzlich 4 addiert.',
                     'Rechne die Differenzen der ersten Glieder und vergleiche mit der Fortsetzung.'))
    U(3, 'rueckwaerts', Z('Eine Folge wird immer verdoppelt. Ihr 5. Glied ist 96. Wie heißt das 2. Glied?', 12, '96 // 2 // 2 // 2',
                          'Rückwärts wird jedes Mal halbiert: 4. Glied 48, 3. Glied 24, 2. Glied 12. Probe: 12, 24, 48, 96.',
                          'Vom 5. zum 2. Glied sind es drei Schritte rückwärts.',
                          fb=[(48, '96 // 2', 'nur ein Schritt zurück'), (24, '96 // 4', 'nur zwei Schritte zurück')]))
    U(3, 'begruenden', A('Zwei Folgen beginnen beide mit 3, 6, …. Welche Aussage über ihr drittes Glied stimmt?',
                         'Das dritte Glied kann verschieden sein, zum Beispiel 9 oder 12.',
                         [('Das dritte Glied ist immer 9, denn zwei Glieder legen die Regel fest.', 'zwei Glieder für eindeutig gehalten'),
                          ('Das dritte Glied kann verschieden sein, aber nur, wenn man die ersten Glieder ändert.', 'gleicher Anfang mit gleicher Regel verwechselt'),
                          ('Das dritte Glied ist immer das Doppelte des zweiten, also 12.', 'eine Regel für alle Folgen angenommen')],
                         'Mit „immer plus 3“ ist es 6 + 3 = 9, mit „immer mal 2“ ist es 6 · 2 = 12. Zwei Glieder passen zu mehreren Regeln.',
                         'Was bestimmt, wie eine Folge nach 3, 6 weitergeht?'))
    U(3, 'verknuepfen', Z('Die Folge 1, 4, 9, 16, 25, … besteht aus Quadratzahlen. Zur Erinnerung: Die Quadratzahl von 3 ist 3 · 3 = 9. Wie heißt das 8. Glied?', 64, '8 * 8',
                          'Das 1. Glied ist 1 · 1, das 2. Glied 2 · 2, das 3. Glied 3 · 3. Das 8. Glied ist 8 · 8 = 64.',
                          'Welche Zahl wird bei Glied 1, 2, 3 mit sich selbst malgenommen?',
                          fb=[(16, '8 * 2', 'die 8 verdoppelt statt mit sich selbst malgenommen'), (49, '7 * 7', 'das 7. Glied statt des 8. berechnet')]))
    U(3, 'transfer', Z('Aus Streichhölzern wird eine Reihe von Quadraten gelegt. Das erste Quadrat braucht 4 Hölzer. Jedes weitere Quadrat hängt an der rechten Seite '
                       'des vorigen und braucht 3 neue Hölzer. Wie viele Hölzer braucht eine Reihe aus 9 Quadraten?', 28, '4 + 3 * 8',
                       'Das erste Quadrat: 4. Dann kommen 8 weitere Quadrate mit je 3 Hölzern: 4 + 8 · 3 = 4 + 24 = 28.',
                       'Wie viele Quadrate kommen nach dem ersten noch dazu?',
                       fb=[(31, '4 + 3 * 9', 'alle 9 Quadrate mit 3 Hölzern gezählt, das erste mit 4 vergessen'), (36, '4 * 9', 'jedes Quadrat mit 4 Hölzern gezählt')]))
    U(3, 'pruefung', L('Eine Folge beginnt mit 5, 8, 11, 14, … Bestimme das 7. Glied und die Zahl, die immer addiert wird.',
                       'Das 7. Glied ist □. Es wird immer □ addiert.', [23, 3], ['5 + 6 * 3', '8 - 5'],
                       'Die Differenz ist 8 − 5 = 3. Vom 1. zum 7. Glied sind es 6 Schritte: 5 + 6 · 3 = 23. Die Folge: 5, 8, 11, 14, 17, 20, 23.',
                       'Bestimme zuerst die Differenz.', 'Trage zuerst das 7. Glied, dann die Differenz ein.',
                       fb=[(1, 26, '5 + 7 * 3', 'sieben statt sechs Schritte gerechnet'), (2, 5, '5', 'das erste Glied statt der Differenz genannt')]))
    U(3, 'parameter', Z('Die Zahlen 5, a, 17 stehen in einer Folge unmittelbar hintereinander und haben dieselbe Differenz. Welche Zahl ist a?', 11, '5 + (17 - 5) // 2',
                        'Von 5 nach 17 sind es 17 − 5 = 12, aufgeteilt auf zwei gleiche Schritte: 6 und 6. Also a = 5 + 6 = 11. Probe: 11 − 5 = 6 und 17 − 11 = 6.',
                        'Von 5 bis 17 sind es zwei gleiche Schritte.',
                        fb=[(22, '5 + 17', 'die beiden Nachbarn addiert'), (12, '17 - 5', 'die Differenz der Nachbarn als a genommen')]))
    U(3, 'verknuepfen', A('Die Folge 7, 14, 21, 28, … geht immer weiter. Welche der Zahlen steht in dieser Folge?', '98',
                          [('96', 'nicht auf Teilbarkeit durch 7 geprüft'), ('99', 'nicht auf Teilbarkeit durch 7 geprüft'), ('101', 'nicht auf Teilbarkeit durch 7 geprüft')],
                          'Die Folge besteht aus den Vielfachen von 7: 98 = 7 · 14. Dagegen lassen 96, 99 und 101 bei der Division durch 7 einen Rest.',
                          'Welche Zahlen kommen in der 7er-Reihe vor? Teile durch 7.',
                          pruef=lambda x: int(x) % 7 == 0))
    # ---- Knobel
    aufg.append(('bonus', 3, 'knobel', Z('Die Folge 1, 3, 6, 10, 15, … hat die Schritte 2, 3, 4, 5, … Welche Zahl steht an 8. Stelle?', 36, '15 + 6 + 7 + 8',
                                         'Die Schritte wachsen um 1: 2, 3, 4, 5, 6, 7, 8. 6. Glied: 15 + 6 = 21. 7. Glied: 21 + 7 = 28. 8. Glied: 28 + 8 = 36.',
                                         'Schreibe die Schritte weiter auf und addiere sie der Reihe nach.',
                                         fb=[(28, '15 + 6 + 7', 'das 7. Glied statt des 8. angegeben'), (45, '15 + 6 + 7 + 8 + 9', 'das 9. Glied statt des 8. angegeben')])))
    aufg.append(('bonus', 3, 'knobel', Z('In der Folge 2, 3, 5, 8, 13, … ist jedes Glied ab dem dritten die Summe der beiden Glieder davor (2 + 3 = 5, 3 + 5 = 8, …). '
                                         'Welche Zahl steht an 10. Stelle?', 144, '55 + 89',
                                         '2, 3, 5, 8, 13, 21, 34, 55, 89, 144. Das 8. Glied ist 55, das 9. Glied 89, das 10. Glied 55 + 89 = 144.',
                                         'Setze die Folge Glied für Glied fort, immer die letzten zwei Zahlen addieren.',
                                         fb=[(89, '34 + 55', 'das 9. Glied statt des 10. angegeben'), (233, '89 + 144', 'das 11. Glied statt des 10. angegeben')])))
    # ---- Test, Korrektur, Sicherung (ohne Tipp)
    aufg.append(('test', 2, None, Z('Die Folge 2, 3, 5, 8, 12, 17, … hat Schritte, die jedes Mal um 1 größer werden. Welche Zahl steht an 9. Stelle?', 38, '17 + 6 + 7 + 8',
                                    'Die Schritte sind 1, 2, 3, 4, 5, dann 6, 7, 8. 7. Glied: 23. 8. Glied: 30. 9. Glied: 38.', None,
                                    fb=[(30, '17 + 6 + 7', 'das 8. Glied statt des 9. angegeben'), (25, '17 + 8', 'nur den letzten Schritt 8 addiert')])))
    aufg.append(('korrektur', 2, None, Z('Setze die Folge fort: 17, 24, 31, 38, … Welche Zahl kommt als Nächstes?', 45, '38 + 7',
                                         'Die Differenz ist 7: 38 + 7 = 45.', None, fb=[(52, '38 + 14', 'zweimal die Differenz addiert')])))
    aufg.append(('korrektur', 2, None, Z('In der Folge 3, 6, 12, ___, 48 fehlt ein Glied. Der Quotient von Glied zu Glied ist immer gleich. Welche Zahl fehlt?', 24, '12 * 2',
                                         'Immer mal 2: 3 · 2 = 6, 6 · 2 = 12, 12 · 2 = 24, 24 · 2 = 48.', None,
                                         fb=[(18, '12 + 6', 'die letzte Differenz 6 addiert'), (36, '12 * 3', 'mal 3 statt mal 2')])))
    aufg.append(('korrektur', 2, None, A('Welche Regel gehört zur Folge 100, 90, 80, 70, …?', 'immer minus 10',
                                         [('immer plus 10', 'Richtung verwechselt'), ('immer durch 10', '100 : 10 = 10 gerechnet'), ('immer minus 100', 'das erste Glied als Differenz benutzt')],
                                         'Jedes Glied ist um 10 kleiner als das davor: 100 − 10 = 90, 90 − 10 = 80, 80 − 10 = 70.')))
    aufg.append(('sicherung', 2, None, Z('Bei der Folge 1, 3, 7, 13, 21, … werden die Schritte jedes Mal um 2 größer. Welche Zahl kommt als Nächstes?', 31, '21 + 10',
                                         'Die Schritte sind 2, 4, 6, 8. Der nächste Schritt ist 10: 21 + 10 = 31.', None,
                                         fb=[(29, '21 + 8', 'den letzten Schritt 8 noch einmal addiert'), (23, '21 + 2', 'um 2 weitergezählt')])))
    aufg.append(('sicherung', 2, None, Z('Ein Tank enthält 90 l. Jede Stunde sinkt der Inhalt um 8 l. Wie viele Liter sind nach 5 Stunden noch drin?', 50, '90 - 8 * 5',
                                         'Nach 5 Stunden sind es 5 · 8 = 40 l weniger: 90 − 40 = 50. Die Folge: 82, 74, 66, 58, 50.', None, einheit='l',
                                         fb=[(58, '90 - 8 * 4', 'nur vier Stunden gerechnet'), (130, '90 + 8 * 5', 'addiert statt abgezogen')])))
    aufg.append(('sicherung', 2, None, Z('Eine Folge hat die Regel „immer mal 3“. Ihr 4. Glied ist 135. Wie heißt das 1. Glied?', 5, '135 // 3 // 3 // 3',
                                         'Rückwärts wird durch 3 geteilt: 135 : 3 = 45, 45 : 3 = 15, 15 : 3 = 5. Probe: 5, 15, 45, 135.', None,
                                         fb=[(45, '135 // 3', 'nur ein Schritt zurück'), (15, '135 // 9', 'nur zwei Schritte zurück')])))
    aufg.append(('sicherung', 2, None, A('Zu welcher Folge passt die Regel „immer mal 2“?', '3, 6, 12, 24, …',
                                         [('3, 6, 9, 12, …', 'immer plus 3'), ('3, 5, 7, 9, …', 'immer plus 2'), ('3, 5, 9, 17, …', 'Schritte werden verdoppelt statt die Glieder')],
                                         'In 3, 6, 12, 24 ist jedes Glied das Doppelte des vorigen: 3 · 2 = 6, 6 · 2 = 12, 12 · 2 = 24.')))
    aufg.append(('sicherung', 2, None, Z('Die Folge 20, 14, 8, 2, … hat die feste Differenz −6. Welche Zahl kommt als Nächstes?', -4, '2 - 6',
                                         '2 − 6 = −4. Die Zahlen werden um 6 kleiner und können negativ werden.', None,
                                         fb=[(8, '2 + 6', 'plus statt minus gerechnet'), (-2, '2 - 4', 'Schritt 4 statt 6')])))
    aufg.append(('sicherung', 2, None, A('Ist 52 ein Glied der Folge 4, 10, 16, 22, …?', 'Ja: 4 + 8 · 6 = 52, also ist 52 das 9. Glied.',
                                         [('Nein: Die Folge geht nur bis 22.', 'die gezeigten Glieder für alle gehalten'),
                                          ('Nein: Alle Glieder sind Vielfache von 6, aber 52 nicht.', 'falsche Eigenschaft der Folge angenommen'),
                                          ('Ja: Die Zahl 52 ist 4 + 52.', 'Scheinbegründung')],
                                         'Die Glieder sind 4 + 6 · k. Für k = 8 ist 4 + 48 = 52. Das ist das 9. Glied.')))
    return karte, kann, aufg, 'Zahlenfolgen: nach der Regel fortsetzen und Lücken füllen', 'sach'


# ================================================================== Karte 2: graph (26, Teil 2)  Nr. 9, RS M6 6.1
GA = [(0, 0), (6, 30)]
GB = [(0, 0), (4, 20), (6, 20), (8, 40)]
GC = [(0, 0), (3, 15), (5, 15), (9, 35)]
GD = [(0, 0), (5, 40)]
GE = [(0, 0), (3, 24), (6, 36)]
GH = [(0, 0), (2, 10), (4, 10), (6, 20)]      # Radfahrerin: Weg in km nach Zeit in h
GI = [(0, 40), (4, 24), (8, 8)]               # Heizöltank: Inhalt in l nach Zeit in h


def karte_graph():
    pk = [(2, 8), (4, 16), (6, 24)]
    bild = graph_pl([(0, 0), (6, 24)], 1, 4, punkte=[(x, y) for x, y in pk])
    karte = {
        'lernziel': 'graph', 'titel': 'Zuordnungen im Graphen lesen',
        'einstieg': 'Eine Badewanne wird gefüllt. Zu jeder Minute gehört eine Füllhöhe des Wassers. Zeichnest du diese Paare als Punkte in ein Koordinatensystem '
                    'und verbindest sie, entsteht der ⟦Graph⟧ der Zuordnung.',
        'woerter': [['Graph', 'die Linie im Koordinatensystem, die zeigt, welcher y-Wert zu welchem x-Wert gehört'],
                    ['x-Achse', 'die waagrechte Achse, hier die Zeit'], ['y-Achse', 'die senkrechte Achse, hier die Höhe des Wassers'],
                    ['Füllgraph', 'ein Graph, der zeigt, wie hoch eine Flüssigkeit in einem Gefäß nach einer gewissen Zeit steht']],
        'bild': bild,
        'schritte': [
            {'text': 'Die Tabelle: nach 2 Minuten 8 cm, nach 4 Minuten 16 cm, nach 6 Minuten 24 cm.',
             'bild': {'kopf': ['Zeit in min', '2', '4', '6'], 'zeilen': [['Höhe in cm', '8', '16', '24']]}},
            {'text': 'Jedes Paar ist ein Punkt (x | y): erst die Zeit nach rechts, dann die Höhe nach oben. Zum Beispiel (2 | 8).', 'bild': bild},
            {'text': 'Ablesen für 5 Minuten: Gehe bei 5 auf der x-Achse senkrecht nach oben bis zum Graphen und dann waagrecht zur y-Achse. Dort steht ⟦20 cm⟧.'},
            {'text': 'Ist der Graph ein Stück waagrecht, ändert sich die Höhe dort nicht: Der Hahn ist zu. Ein steilerer Graph heißt: In derselben Zeit steigt das Wasser um mehr. Bei einem Gefäß und gleichmäßigem Zulauf heißt das: Steigt das Wasser schnell, ist das Gefäß dort schmal; steigt es langsamer, ist es dort breiter.'},
        ],
        'fehler': 'Die Achsen vertauschen: Für 5 Minuten und 20 cm ist der Punkt (5 | 20), nicht (20 | 5). In diesen Graphen steht die Zeit immer auf der x-Achse.',
        'regel': 'Ein Paar (Zeit | Höhe) ist ein Punkt: erst nach ⟦rechts⟧, dann nach ⟦oben⟧. Zum Ablesen: vom x-Wert senkrecht zum Graphen, dann waagrecht zur y-Achse.',
    }
    kann = 'Zuordnungen im Koordinatensystem lesen: Punkte ablesen, Werte zu einer Zeit finden, umgekehrt die Zeit zu einem Wert finden, waagrechte und steile Stücke deuten'
    A = Wahl()
    aufg = []
    U = U_(aufg)
    gA, gB, gC, gD, gE = (graph_pl(GA, 1, 5), graph_pl(GB, 1, 5), graph_pl(GC, 1, 5), graph_pl(GD, 1, 8), graph_pl(GE, 1, 6))
    # ---- Stufe 1
    U(1, 'direkt', Z('Der Graph zeigt, wie hoch das Wasser in einer Wanne steht. Wie viele Zentimeter hoch steht das Wasser nach 4 Minuten?', 20, '20',
                     'Bei 4 auf der x-Achse senkrecht nach oben bis zum Graphen, dann waagrecht zur y-Achse: 20 cm.',
                     'Gehe bei 4 Minuten senkrecht nach oben bis zum Graphen.', einheit='cm', grafik=gA,
                     fb=[(4, '4', 'die Zeit (x-Wert) statt der Höhe genannt'), (24, '30 - 6', 'am Ende des Graphen abgelesen und gerechnet')]))
    U(1, 'erkennen', A('Nach 3 Minuten steht das Wasser 12 cm hoch. Welcher Punkt gehört dazu? Schreibweise (Zeit | Höhe).', '(3 | 12)',
                       [('(12 | 3)', 'Zeit und Höhe vertauscht'), ('(15 | 0)', 'beide Zahlen addiert'), ('(3 | 3)', 'die Zeit als Höhe genommen')],
                       'Erst die Zeit (x-Wert), dann die Höhe (y-Wert): (3 | 12).', 'Was steht auf der x-Achse?'))
    pg = graph_pl([(0, 0), (5, 15)], 1, 5, punkte=[(5, 15, 'P')])
    U(1, 'direkt', L('Lies die Koordinaten des Punktes P ab.', 'P(□ | □)', [5, 15], ['5', '15'],
                     'Von P senkrecht nach unten zur x-Achse: 5. Von P waagrecht zur y-Achse: 15. P(5 | 15).',
                     'Erst nach unten zur x-Achse, dann zur y-Achse.', 'Trage erst den x-Wert, dann den y-Wert ein.', grafik=pg,
                     fb=[(1, 15, '15', 'y-Wert zuerst genannt (Achsen vertauscht)')]))
    U(1, 'erkennen', A('Der Graph zeigt das Befüllen einer Wanne. Was geschieht zwischen Minute 4 und Minute 6?', 'Die Höhe bleibt gleich.',
                       [('Die Höhe sinkt langsam.', 'waagrecht als fallend gedeutet'), ('Die Höhe steigt gleichmäßig weiter.', 'den Verlauf davor fortgesetzt'),
                        ('Die Wanne läuft über.', 'Verlauf nicht gelesen')],
                       'Von Minute 4 bis 6 verläuft der Graph waagrecht auf 20 cm: Die Höhe ändert sich nicht, der Hahn ist zu.', 'Wie verläuft der Graph zwischen 4 und 6?', grafik=gB))
    # ---- Stufe 2
    U(2, 'umkehr', Z('Der Graph zeigt, wie hoch das Wasser in einem Tank steht. Nach wie vielen Minuten sind 25 cm erreicht?', 5, '25 // 5',
                     'Bei 25 cm auf der y-Achse waagrecht bis zum Graphen, dann senkrecht zur x-Achse: 5 Minuten.', 'Beginne diesmal auf der y-Achse.', einheit='min', grafik=gA,
                     fb=[(25, '25', 'den y-Wert als Zeit genommen'), (30, '30', 'das Ende des Graphen abgelesen')]))
    U(2, 'darstellung', A('Der Graph der Füllhöhe geht durch den Punkt (2 | 12). Welcher Satz beschreibt diesen Punkt?',
                          'Nach 2 Minuten steht das Wasser 12 cm hoch.',
                          [('Nach 12 Minuten steht das Wasser 2 cm hoch.', 'x- und y-Wert vertauscht'),
                           ('In 2 Minuten fließen insgesamt 12 Liter in die Wanne.', 'Höhe als Wassermenge gedeutet'),
                           ('Die Wanne ist 12 Minuten lang gefüllt worden und 2 cm breit.', 'Achsen falsch gedeutet')],
                          'Bei (x | y) ist x die Zeit und y die Höhe. Also: Nach 2 Minuten steht das Wasser 12 cm hoch.',
                          'Welche Zahl eines Punktes steht für die Zeit?'))
    U(2, 'mehrschritt', Z('Der Graph zeigt den Weg einer Radfahrerin. Wie viele Kilometer fährt sie von Stunde 4 bis Stunde 6?', 10, '20 - 10',
                          'Bei Stunde 4 hat sie 10 km zurückgelegt, bei Stunde 6 sind es 20 km. Unterschied: 20 − 10 = 10 km.',
                          'Lies beide Wege ab und bilde die Differenz.', einheit='km', grafik=graph_pl(GH, 1, 5, 'Zeit in h', 'Weg in km'),
                          fb=[(20, '20', 'nur den Weg bei Stunde 6 genannt'), (2, '6 - 4', 'die Zeitspanne statt des Wegs genannt')]))
    U(2, 'einkleidung', Z('Der Graph zeigt die Füllhöhe einer Wanne. Wie hoch steht das Wasser nach 5 Minuten?', 20, '20',
                          'Zwischen Minute 4 und 6 ist der Graph waagrecht. Bei Minute 5 steht das Wasser also noch auf 20 cm.', 'Wie verläuft der Graph bei Minute 5?', einheit='cm', grafik=gB,
                          fb=[(25, '25', 'weiter gleichmäßig steigend angenommen'), (5, '5', 'die Zeit als Höhe genannt')]))
    U(2, 'darstellung', A('Wasser fließt gleichmäßig in ein Gefäß. Der Graph zeigt die Füllhöhe. Wo das Wasser schneller steigt, ist das Gefäß schmaler. Welche Form hat das Gefäß?', 'Es ist unten schmal und oben breit.',
                          [('Es ist unten breit und oben schmal.', 'steilen Anfang als breiten Boden gedeutet'), ('Es ist überall gleich breit.', 'Knick im Graphen nicht beachtet'),
                           ('Es ist unten schmal und wird dann nach oben noch schmaler.', 'flacheres Stück als schmaler gedeutet')],
                          'Am Anfang steigt das Wasser schnell (steiler Graph): Das Gefäß ist unten schmal. Später steigt es langsamer (flacherer Graph): Dort ist das Gefäß breiter.',
                          'Wo steigt das Wasser schnell, wo langsam? Was sagt das über die Breite?', grafik=gE))
    U(2, 'umkehr', Z('Der Graph zeigt die Füllhöhe einer Wanne. Nach wie vielen Minuten steht das Wasser 30 cm hoch?', 7, '6 + (30 - 20) // 10',
                     'Bei 30 cm auf der y-Achse waagrecht bis zum Graphen, dann senkrecht zur x-Achse: 7 Minuten. (Von Minute 6 bis 8 steigt es um 10 cm je Minute.)',
                     'Beginne auf der y-Achse bei 30 cm.', einheit='min', grafik=gB,
                     fb=[(4, '4', 'bei 20 cm abgelesen (waagrechtes Stück)'), (30, '30', 'den y-Wert als Zeit genommen')]))
    # ---- Stufe 3
    U(3, 'fehler', A('Ein Kind sagt zum Graphen: „Zwischen Minute 4 und Minute 6 steigt das Wasser besonders schnell, weil der Graph dort flach ist.“ Was stimmt?',
                     'Zwischen Minute 4 und 6 bleibt die Höhe gleich, das Wasser steigt dort nicht.',
                     [('Zwischen Minute 4 und 6 steigt das Wasser am schnellsten, weil der Graph so flach ist.', 'flach mit schnell verwechselt'),
                      ('Zwischen Minute 4 und 6 läuft Wasser ab, deshalb sinkt die Höhe in dieser Zeit.', 'waagrecht als fallend gedeutet'),
                      ('Zwischen Minute 4 und 6 steigt das Wasser nur langsam, weil der Graph flach verläuft.', 'waagrecht als langsames Steigen gedeutet')],
                     'Zwischen Minute 4 und 6 liegt der Graph waagrecht auf 20 cm. Die Höhe ändert sich nicht. Steil wäre das Stück zwischen 6 und 8.',
                     'Wo ändert sich die Höhe, wo nicht?', grafik=gB))
    U(3, 'verknuepfen', Z('Das Wasser steigt gleichmäßig, und es gilt: Nach 2 Minuten stehen 6 cm, nach 4 Minuten 12 cm. Wie hoch steht es nach 10 Minuten, wenn es genauso weitersteigt?', 30,
                          '6 // 2 * 10', 'Pro Minute 6 : 2 = 3 cm (proportional, Dreisatz). Nach 10 Minuten: 3 · 10 = 30 cm.',
                          'Wie viel steigt das Wasser in einer Minute?', einheit='cm',
                          fb=[(60, '12 * 5', 'die Höhe von 12 cm mit 5 malgenommen, als wären es 20 statt 10 Minuten'), (22, '12 + 10', 'zur Höhe 12 cm die Zeit 10 min addiert')]))
    U(3, 'begruenden', A('Zwei Wannen werden gleichzeitig gefüllt und beginnen leer. Der Graph der Füllhöhe von Wanne A ist steiler als der von Wanne B. Was folgt daraus?',
                         'In gleicher Zeit steigt das Wasser in A um mehr cm als in B.',
                         [('Die Wanne A ist größer als die Wanne B und fasst deshalb mehr Wasser.', 'Steigung mit der Größe der Wanne verwechselt'),
                          ('Die Wanne A ist immer als Erste ganz voll, weil ihr Graph oben liegt.', 'Füllhöhe mit Wannenhöhe verwechselt'),
                          ('Wanne A bekommt mehr Wasser aus dem Hahn als die Wanne B.', 'Wassermenge aus der Höhe geschlossen')],
                         'Steiler heißt: Die Höhe wächst in jeder Minute um mehr. Über die Größe der Wannen oder den Zufluss sagt die Füllhöhe allein nichts.',
                         'Was misst die y-Achse: die Höhe oder die Wassermenge?'))
    pw = [(0, 0), (2, 6), (3, 6), (5, 12)]
    U(3, 'transfer', Z('Der Graph zeigt den Weg einer Wanderin: x ist die Zeit in Stunden, y der zurückgelegte Weg in Kilometern. Wie viele Stunden hat sie Pause gemacht?', 1, '3 - 2',
                       'Während der Pause bleibt der Weg gleich, der Graph ist waagrecht: von Stunde 2 bis Stunde 3. Die Pause dauerte 1 Stunde.',
                       'Wo verläuft der Graph waagrecht?', einheit='h', grafik=graph_pl(pw, 1, 3, 'Zeit in h', 'Weg in km'),
                       fb=[(6, '6', 'den Weg während der Pause genannt'), (2, '2', 'die Stunde des Pausenbeginns genannt')]))
    U(3, 'parameter', Z('Eine Wanne füllt sich gleichmäßig. Der Graph geht durch (0 | 0) und durch (4 | a). Nach 10 Minuten ist die Höhe 60 cm. Wie groß ist a?', 24, '60 * 4 // 10',
                        'In 10 Minuten steigt das Wasser um 60 cm, also in einer Minute um 6 cm. Nach 4 Minuten: 4 · 6 = 24 cm. Also a = 24.',
                        'Wie viel steigt das Wasser pro Minute?',
                        fb=[(40, '4 * 10', 'Zeiten malgenommen'), (6, '60 // 10', 'die Höhe pro Minute als a genommen')]))
    U(3, 'pruefung', L('Der Graph zeigt die Füllhöhe einer Wanne. a) Höhe nach 2 Minuten (cm). b) Höhe nach 7 Minuten (cm). c) Zeit, bis 35 cm erreicht sind (min).',
                       'a) □ b) □ c) □', [10, 25, 9], ['15 * 2 // 3', '15 + (7 - 5) * 5', '5 + (35 - 15) // 5'],
                       'a) Bis Minute 3 steigt es um 5 cm je Minute: 2 · 5 = 10 cm. b) Von Minute 3 bis 5 waagrecht auf 15 cm, danach 5 cm je Minute: 15 + 2 · 5 = 25 cm. c) 35 cm ist der Endpunkt: Minute 9.',
                       'Lies die Abschnitte nacheinander ab.', 'Trage a), b) und c) der Reihe nach ein.', grafik=gC,
                       fb=[(2, 15, '15', 'bei b) die Höhe des waagrechten Stücks statt der Höhe nach 7 Minuten genannt'), (3, 7, '7', 'bei c) die Zeit aus Teil b) übernommen')]))
    U(3, 'rueckwaerts', Z('Eine Wanne enthält schon 12 cm Wasser. Dann steigt das Wasser gleichmäßig um 6 cm pro Minute. Nach wie vielen Minuten (nach dem Start des Zulaufs) steht es 60 cm hoch?', 8,
                          '(60 - 12) // 6', 'Die Anfangshöhe zählt schon: 60 − 12 = 48 cm müssen noch dazukommen. 48 : 6 = 8 Minuten. Der Graph beginnt bei (0 | 12), nicht im Ursprung.',
                          'Wie viele Zentimeter müssen noch dazukommen?', einheit='min',
                          fb=[(10, '60 // 6', 'die Anfangshöhe 12 cm vergessen'), (9, '(60 - 12) // 6 + 1', 'eine Minute zu viel gezählt')]))
    U(3, 'fehler', A('Ein Kind liest im Graphen ab: „Nach 5 Minuten stehen 30 cm, also ist der Punkt (30 | 5).“ Was stimmt?',
                     'Der Punkt heißt (5 | 30), weil zuerst die Zeit angegeben wird.',
                     [('Der Punkt heißt (30 | 5), weil der größere Wert immer zuerst genannt wird.', 'Reihenfolge nach Größe der Zahlen gedacht'),
                      ('Der Punkt heißt (35 | 0), weil beide Werte zusammengehören.', 'beide Zahlen addiert'),
                      ('Der Punkt heißt (5 | 5), weil die Zeit gleich der Höhe ist.', 'Zeit als Höhe genommen')],
                     'Bei (x | y) steht zuerst der x-Wert. Hier ist x die Zeit (5 Minuten) und y die Höhe (30 cm): (5 | 30).', 'Was steht auf der x-Achse?'))
    # ---- Knobel
    aufg.append(('bonus', 3, 'knobel', Z('Becken A enthält 10 cm Wasser und steigt um 4 cm pro Minute. Becken B ist leer und steigt um 6 cm pro Minute. '
                                         'Nach wie vielen Minuten stehen beide gleich hoch?', 5, '10 // (6 - 4)',
                                         'B holt pro Minute 6 − 4 = 2 cm auf. Der Rückstand ist 10 cm. 10 : 2 = 5 Minuten. Probe: A: 10 + 20 = 30 cm, B: 30 cm.',
                                         'Wie viel holt B pro Minute auf A auf?', einheit='min',
                                         fb=[(10, '10', 'den Rückstand als Zeit genommen'), (2, '6 - 4', 'nur die Aufholrate genannt')])))
    aufg.append(('bonus', 3, 'knobel', Z('Eine Gerade geht durch die Punkte (2 | 6) und (6 | 14). Welchen y-Wert hat sie bei x = 0?', 2, '6 - 2 * (14 - 6) // (6 - 2)',
                                         'Von x = 2 bis x = 6 (4 Einheiten) steigt y um 8, also um 2 pro Einheit. Bei x = 0 liegt der y-Wert 2 · 2 = 4 unter dem bei x = 2: 6 − 4 = 2.',
                                         'Wie viel steigt y, wenn x um 1 größer wird?',
                                         fb=[(0, '6 - 6', 'die Gerade für proportional gehalten'), (4, '6 - 2', 'nur eine Einheit zurückgegangen')])))
    # ---- Test, Korrektur, Sicherung
    aufg.append(('test', 2, None, Z('Der Graph zeigt die Füllhöhe einer Wanne. Nach wie vielen Minuten stehen 25 cm?', 7, '5 + (25 - 15) // 5',
                                    'Bei 25 cm auf der y-Achse waagrecht bis zum Graphen: Der Graph steigt ab Minute 5 um 5 cm je Minute: 15 + 2 · 5 = 25. Das ist Minute 7.', None, einheit='min', grafik=gC,
                                    fb=[(5, '5', 'am Ende des waagrechten Stücks abgelesen'), (25, '25', 'den y-Wert als Zeit genommen')])))
    aufg.append(('korrektur', 2, None, Z('Der Graph zeigt die Füllhöhe. Wie hoch steht das Wasser nach 2 Minuten?', 10, '10', 'Bei 2 Minuten senkrecht nach oben: 10 cm.', None, einheit='cm', grafik=gA,
                                         fb=[(2, '2', 'die Zeit als Höhe genannt')])))
    aufg.append(('korrektur', 2, None, A('Zu 4 Minuten gehören 28 cm Füllhöhe. Welcher Punkt gehört dazu? Schreibweise (Zeit | Höhe).', '(4 | 28)',
                                         [('(28 | 4)', 'Zeit und Höhe vertauscht'), ('(32 | 0)', 'beide Zahlen addiert'), ('(4 | 4)', 'die Zeit als Höhe genommen')],
                                         'Erst die Zeit, dann die Höhe: (4 | 28).')))
    aufg.append(('korrektur', 2, None, Z('Der Graph zeigt den Inhalt eines Heizöltanks. Wie viele Liter sind nach 4 Stunden noch im Tank?', 24, '24', 'Bei 4 Stunden senkrecht nach oben bis zum Graphen, dann waagrecht zur y-Achse: 24 Liter.', None,
                                         einheit='l', grafik=graph_pl(GI, 1, 8, 'Zeit in h', 'Inhalt in l'), fb=[(4, '4', 'die Zeit als Inhalt genannt'), (40, '40', 'den Anfangsinhalt genannt')])))
    aufg.append(('sicherung', 2, None, Z('Der Graph zeigt den Weg einer Radfahrerin. Wie viele Kilometer hat sie nach 3 Stunden zurückgelegt?', 10, '10', 'Zwischen Stunde 2 und 4 ist der Graph waagrecht: Sie macht Pause und bleibt bei 10 km.', None,
                                         einheit='km', grafik=graph_pl(GH, 1, 5, 'Zeit in h', 'Weg in km'), fb=[(15, '5 * 3', 'gleichmäßige Fahrt angenommen, die Pause übersehen'), (3, '3', 'die Zeit als Weg genannt')])))
    aufg.append(('sicherung', 2, None, Z('Der Graph zeigt die Füllhöhe eines Beckens. Wie viele Minuten dauert es, bis 24 cm erreicht sind?', 3, '24 // 8',
                                         'Auf der y-Achse bei 24 cm waagrecht bis zum Graphen, dann nach unten zur x-Achse: 3 Minuten (8 cm je Minute).', None, einheit='min', grafik=gD,
                                         fb=[(24, '24', 'den y-Wert als Zeit genommen'), (5, '5', 'das Ende des Graphen abgelesen')])))
    aufg.append(('sicherung', 2, None, Z('Um wie viele Zentimeter steigt das Wasser von Minute 5 bis Minute 9?', 20, '35 - 15', 'Bei Minute 5 stehen 15 cm, bei Minute 9 stehen 35 cm: 35 − 15 = 20 cm.', None,
                                         einheit='cm', grafik=gC, fb=[(4, '9 - 5', 'die Zeitspanne statt der Höhenänderung genannt')])))
    aufg.append(('sicherung', 2, None, A('Die Tabelle gehört zu einem Graphen. Durch welche Punkte (Zeit | Höhe) geht der Graph?', '(1 | 4), (2 | 8), (3 | 12)',
                                         [('(4 | 1), (8 | 2), (12 | 3)', 'x- und y-Werte vertauscht'), ('(1 | 3), (2 | 6), (3 | 9)', 'die Höhen falsch übertragen'),
                                          ('(1 | 5), (2 | 10), (3 | 15)', 'die Höhen falsch übertragen')],
                                         'Jede Spalte der Tabelle ist ein Punkt (x | y): x die Zeit, y die Höhe.',
                                         grafik=tab(['Zeit in min', '1', '2', '3'], [['Höhe in cm', '4', '8', '12']]))))
    aufg.append(('sicherung', 2, None, Z('Wie hoch steht das Wasser nach 6 Minuten? Der Graph zeigt die Füllhöhe.', 36, '36', 'Der Endpunkt des Graphen liegt bei (6 | 36).', None, einheit='cm', grafik=gE,
                                         fb=[(6, '6', 'die Zeit als Höhe genannt'), (24, '24', 'die Höhe bei Minute 3 abgelesen')])))
    aufg.append(('sicherung', 2, None, A('Der Graph der Füllhöhe ist von Minute 2 bis Minute 5 waagrecht. Was heißt das?', 'Die Höhe ändert sich in dieser Zeit nicht.',
                                         [('Die Höhe steigt in dieser Zeit am stärksten.', 'waagrecht als steil gedeutet'), ('Die Höhe sinkt in dieser Zeit gleichmäßig.', 'waagrecht als fallend gedeutet'),
                                          ('Die Messung wurde in dieser Zeit nicht durchgeführt.', 'Verlauf als fehlende Daten gedeutet')],
                                         'Ein waagrechtes Stück heißt: Der y-Wert bleibt gleich, während die Zeit weiterläuft.')))
    return karte, kann, aufg, 'Zuordnungen im Koordinatensystem lesen und deuten', 'pruefen'


# ================================================================== Karte 3: faktor (26, Teil 2)  Nr. 9, RS M6 6.2
GF = graph_pl([(0, 0), (5, 20)], 1, 4, 'Menge', 'Preis')
GT = graph_pl([(0, 4), (5, 14)], 1, 4, 'km', 'Preis')


def karte_faktor():
    bild = graph_pl([(0, 0), (8, 24)], 1, 4, 'Menge', 'Preis', punkte=[(2, 6), (5, 15), (8, 24)])
    karte = {
        'lernziel': 'faktor', 'titel': 'Faktor und Ursprungshalbgerade',
        'einstieg': 'Ein Kilogramm Äpfel kostet 3 €. Zwei Kilogramm kosten 6 €, fünf Kilogramm 15 €. Der Preis für 1 kg ist immer derselbe. '
                    'Diese feste Zahl heißt ⟦Proportionalitätsfaktor⟧.',
        'woerter': [['Proportionalitätsfaktor', 'die feste Zahl, mit der man die Menge malnimmt, um den Preis zu bekommen'],
                    ['quotientengleich', 'bei jedem Paar kommt beim Teilen Preis : Menge dieselbe Zahl heraus'],
                    ['Ursprung', 'der Punkt (0 | 0) im Koordinatensystem'],
                    ['Halbgerade', 'eine Gerade, die an einem Punkt beginnt und nur in eine Richtung weitergeht']],
        'bild': bild,
        'schritte': [
            {'text': 'Die Tabelle: 2 kg kosten 6 €, 5 kg kosten 15 €, 8 kg kosten 24 €. Rechne bei jedem Paar Preis : Menge.',
             'bild': {'kopf': ['Menge in kg', '2', '5', '8'], 'zeilen': [['Preis in €', '6', '15', '24']]}},
            {'text': '6 : 2 = 3, 15 : 5 = 3, 24 : 8 = 3. Immer 3: Die Tabelle ist ⟦quotientengleich⟧, der Faktor ist 3.',
             'bild': {'kopf': ['Menge in kg', '2', '5', '8'], 'zeilen': [['Preis in €', '6', '15', '24'], ['Preis : Menge', '3', '3', '3']]}},
            {'text': 'Mit dem Faktor rechnest du jeden Preis: Preis = 3 € · Menge. Für 7 kg: 3 · 7 = ⟦21 €⟧.'},
            {'text': 'Zeichnest du die Punkte und den Ursprung (0 | 0), liegen alle auf einer Halbgeraden, die im Ursprung beginnt: der ⟦Ursprungshalbgerade⟧.', 'bild': bild},
        ],
        'fehler': 'Eine Gerade, die nicht im Ursprung beginnt, gehört nicht zu einer proportionalen Zuordnung. Beim Taxi mit 4 € Grundgebühr und 2 € je km liegt der Punkt (0 | 4), '
                  'nicht (0 | 0). Preis : km ist nicht immer gleich.',
        'regel': 'Proportional heißt: Preis : Menge ergibt immer denselben ⟦Faktor⟧. Der Graph ist eine Halbgerade, die im ⟦Ursprung⟧ (0 | 0) beginnt.',
    }
    kann = 'den Proportionalitätsfaktor berechnen, mit ihm Werte bestimmen und an der Tabelle und am Graphen (Ursprungshalbgerade) erkennen, ob eine Zuordnung proportional ist'
    A = Wahl()
    aufg = []
    U = U_(aufg)
    # ---- Stufe 1
    U(1, 'direkt', Z('6 kg Äpfel kosten 18 €. Wie viel Euro kostet 1 kg? Das ist der Proportionalitätsfaktor.', 3, '18 // 6',
                     'Preis : Menge = 18 € : 6 = 3 €. Der Faktor ist 3.', 'Teile den Preis durch die Menge.', einheit='€',
                     fb=[(108, '6 * 18', 'Preis und Menge malgenommen'), (12, '18 - 6', 'Preis minus Menge gerechnet')]))
    U(1, 'erkennen', A('Welche Tabelle ist quotientengleich, gehört also zu einer proportionalen Zuordnung?', 'Menge: 2, 4, 6 · Preis: 5, 10, 15',
                       [('Menge: 2, 4, 6 · Preis: 5, 9, 13', 'Preis wächst gleichmäßig, aber nicht im gleichen Verhältnis'),
                        ('Menge: 1, 2, 3 · Preis: 3, 5, 7', 'Preis wächst gleichmäßig, Faktor nicht gleich'),
                        ('Menge: 2, 4, 6 · Preis: 6, 10, 14', 'Preis wächst gleichmäßig, Faktor nicht gleich')],
                       'Preis : Menge: 5 : 2 = 2,5; 10 : 4 = 2,5; 15 : 6 = 2,5. Überall gleich. Bei den anderen Tabellen ändert sich der Quotient.',
                       'Rechne bei jeder Spalte Preis : Menge.'))
    U(1, 'direkt', Z('Der Proportionalitätsfaktor ist 4 € je kg. Wie viel Euro kosten 7 kg?', 28, '4 * 7',
                     'Preis = Faktor · Menge = 4 € · 7 = 28 €.', 'Nimm die Menge mit dem Faktor mal.', einheit='€',
                     fb=[(11, '4 + 7', 'addiert statt malgenommen'), (4, '4', 'nur den Faktor genannt')]))
    U(1, 'erkennen', A('Gehört der Graph zu einer proportionalen Zuordnung?', 'Nein, denn der Graph beginnt nicht im Ursprung (0 | 0).',
                       [('Ja, denn die Punkte (0 | 4) und (5 | 14) liegen auf einer geraden Linie.', 'jede Gerade für proportional gehalten'), ('Ja, denn der Preis steigt mit jedem weiteren Kilometer.', 'Anstieg mit Proportionalität verwechselt'),
                        ('Nein, denn der Graph steigt zu langsam an.', 'Steilheit als Kriterium genommen')],
                       'Der Graph beginnt bei (0 | 4): Schon bei 0 km ist ein Preis zu zahlen. Eine proportionale Zuordnung hat bei 0 den Wert 0 und beginnt im Ursprung.',
                       'Wo schneidet der Graph die y-Achse?', grafik=GT))
    # ---- Stufe 2
    U(2, 'umkehr', Z('Der Proportionalitätsfaktor ist 4 € je kg. Wie viele Kilogramm bekommst du für 36 €?', 9, '36 // 4',
                     'Menge = Preis : Faktor = 36 : 4 = 9 kg. Probe: 4 · 9 = 36.', 'Rückwärts: Womit musst du die Menge malnehmen, um 36 zu bekommen?', einheit='kg',
                     fb=[(144, '36 * 4', 'malgenommen statt geteilt'), (32, '36 - 4', 'abgezogen statt geteilt')]))
    U(2, 'darstellung', L('Die Tabelle ist quotientengleich. Ergänze die fehlenden Preise.', 'Preis bei 5 kg: □ €; Preis bei 7 kg: □ €', [20, 28], ['8 // 2 * 5', '8 // 2 * 7'],
                          'Faktor: 8 : 2 = 4. Preis bei 5 kg: 4 · 5 = 20. Preis bei 7 kg: 4 · 7 = 28.', 'Bestimme zuerst den Faktor aus der vollständigen Spalte.', 'Trage beide Preise ein.',
                          grafik=tab(['Menge in kg', '2', '5', '7'], [['Preis in €', '8', '?', '?']]),
                          fb=[(1, 13, '8 + 5', 'zum Preis die Menge addiert'), (2, 15, '8 + 7', 'zum Preis die Menge addiert')]))
    U(2, 'einkleidung', Z('Für 4 Stunden Arbeit bekommt man 52 €. Wie viel Euro bekommt man für 7 Stunden (gleicher Stundenlohn)?', 91, '52 // 4 * 7',
                          'Faktor = Lohn pro Stunde = 52 : 4 = 13 €. 7 Stunden: 13 · 7 = 91 €.', 'Wie viel verdient man in einer Stunde?', einheit='€',
                          fb=[(52 + 7, '52 + 7', 'die 7 Stunden zum Lohn addiert'), (28, '4 * 7', 'Stunden mit Stunden vermischt')]))
    U(2, 'mehrschritt', Z('Der Graph ist eine Ursprungshalbgerade durch den eingezeichneten Punkt (5 | 20). Wie viel Euro kosten 9 kg?', 36, '20 // 5 * 9',
                          'Faktor = 20 : 5 = 4. Preis für 9 kg: 4 · 9 = 36 €.', 'Lies zuerst den Punkt ab und berechne den Faktor.', einheit='€',
                          grafik={**GF, 'punkte': [{'x': 5, 'y': 20, 'name': 'Q'}]},
                          fb=[(29, '20 + 9', 'zum Preis die Menge addiert'), (45, '20 // 4 * 9', 'mit dem falschen Faktor 5 gerechnet')]))
    U(2, 'darstellung', A('Eine proportionale Zuordnung hat den Faktor 3. Welcher Punkt (Menge | Preis) liegt auf ihrem Graphen?', '(4 | 12)',
                          [('(4 | 7)', 'Faktor als Summand benutzt'), ('(12 | 4)', 'Menge und Preis vertauscht'), ('(3 | 6)', 'Menge verdoppelt statt mit 3 malgenommen')],
                          'Preis = 3 · Menge. Für Menge 4: 3 · 4 = 12. Der Punkt ist (4 | 12). Bei (4 | 7) wäre Preis : Menge nicht 3.',
                          'Prüfe bei jedem Punkt, ob Preis : Menge den Faktor 3 ergibt.'))
    U(2, 'umkehr', Z('Der Graph ist eine Ursprungshalbgerade durch den eingezeichneten Punkt (5 | 20). Bei welcher Menge kostet es 32 €?', 8, '32 // (20 // 5)',
                     'Faktor = 20 : 5 = 4. Menge = Preis : Faktor = 32 : 4 = 8 kg.', 'Bestimme erst den Faktor, dann rechne rückwärts.', einheit='kg',
                     grafik={**GF, 'punkte': [{'x': 5, 'y': 20, 'name': 'Q'}]},
                     fb=[(128, '32 * 4', 'malgenommen statt geteilt'), (12, '32 - 20', 'Preise subtrahiert')]))
    # ---- Stufe 3
    U(3, 'fehler', A('Ein Kind prüft die Tabelle Menge 2, 4, 6 und Preis 5, 9, 13 und sagt: „Das ist proportional, denn der Preis wird immer größer.“ Was stimmt?',
                     'Preis durch Menge ist nicht überall gleich, also nicht proportional.',
                     [('Der Preis wächst gleichmäßig, also ist die Zuordnung auf jeden Fall proportional.', 'gleichmäßiges Wachstum mit Proportionalität verwechselt'),
                      ('Das Kind hat recht, denn mehr Menge bedeutet immer mehr Preis.', 'Anstieg mit Proportionalität verwechselt'),
                      ('Der Faktor ist überall 2,5, also ist die Zuordnung proportional.', 'nur die erste Spalte gerechnet')],
                     'Preis : Menge: 5 : 2 = 2,5; 9 : 4 = 2,25; 13 : 6 ≈ 2,17. Die Quotienten sind verschieden. Dass der Preis größer wird, reicht nicht.',
                     'Rechne bei jeder Spalte Preis : Menge und vergleiche.'))
    U(3, 'rueckwaerts', Z('Bei einer proportionalen Zuordnung kosten 12 kg genau 84 €. Wie viele Kilogramm bekommt man für 126 €?', 18, '126 * 12 // 84',
                          'Faktor = 84 : 12 = 7 € je kg. Menge = 126 : 7 = 18 kg. Probe: 7 · 18 = 126.', 'Bestimme erst den Preis für 1 kg.', einheit='kg',
                          fb=[(42, '126 - 84', 'Preise subtrahiert'), (12, '12', 'die Menge aus der Aufgabe übernommen')]))
    U(3, 'begruenden', A('Alle Punkte einer proportionalen Zuordnung liegen auf einer Halbgeraden durch den Ursprung. Warum liegt der Punkt (0 | 0) immer dabei?',
                         'Zur Menge 0 gehört der Preis 0, denn nichts gekauft kostet nichts.',
                         [('Der Graph beginnt immer bei der kleinsten Zahl 1 auf der x-Achse.', 'Anfangspunkt mit kleinster Zahl verwechselt'),
                          ('Man darf jeden Graphen so verschieben, dass er durch den Ursprung geht.', 'Verschieben für erlaubt gehalten'),
                          ('Der Faktor ist bei jeder proportionalen Zuordnung gleich null.', 'Faktor mit Anfangswert verwechselt')],
                         'Preis = Faktor · Menge. Für Menge 0 ist der Preis Faktor · 0 = 0. Der Punkt (0 | 0) gehört also immer dazu.', 'Was kostet die Menge 0?'))
    U(3, 'transfer', Z('An einer Zapfsäule gilt: 4 Sekunden Zapfen ergeben 12 Liter, und es läuft gleichmäßig. Wie viele Sekunden dauert es, bis 60 Liter getankt sind?', 20, '60 * 4 // 12',
                       'Faktor: 12 : 4 = 3 Liter je Sekunde. Zeit = 60 : 3 = 20 Sekunden. Probe: 3 · 20 = 60.', 'Wie viele Liter fließen in einer Sekunde?', einheit='s',
                       fb=[(180, '60 * 12 // 4', 'mit dem Faktor malgenommen statt geteilt'), (5, '60 // 12', 'durch 12 geteilt, die 4 Sekunden vergessen')]))
    U(3, 'parameter', Z('Die Punkte (2 | a) und (6 | 18) liegen auf derselben Ursprungshalbgeraden. Wie groß ist a?', 6, '18 * 2 // 6',
                        'Faktor = 18 : 6 = 3. a = 3 · 2 = 6. Probe: 6 : 2 = 3.', 'Berechne den Faktor aus dem Punkt, der vollständig ist.',
                        fb=[(16, '18 - 2', 'von 18 die Menge 2 abgezogen'), (3, '18 // 6', 'nur den Faktor genannt')]))
    U(3, 'pruefung', L('Die Tabelle gehört zu einer proportionalen Zuordnung. Bestimme a) den Faktor, b) den Preis bei 8 kg, c) den Preis bei 12 kg.',
                       'a) □ b) □ c) □', [6, 48, 72], ['18 // 3', '18 // 3 * 8', '18 // 3 * 12'],
                       'a) 18 : 3 = 6. b) 6 · 8 = 48. c) 6 · 12 = 72.', 'Bestimme zuerst den Faktor aus der vollständigen Spalte.', 'Trage a), b) und c) der Reihe nach ein.',
                       grafik=tab(['Menge in kg', '3', '8', '12'], [['Preis in €', '18', '?', '?']]),
                       fb=[(2, 26, '18 + 8', 'zum Preis die Menge addiert'), (3, 30, '18 + 12', 'zum Preis die Menge addiert')]))
    U(3, 'verknuepfen', Z('Der Umfang eines Quadrats ist proportional zur Seitenlänge. Wie lang ist die Seite, wenn der Umfang 52 cm beträgt?', 13, '52 // 4',
                          'Faktor = 4 (4 gleiche Seiten): Umfang = 4 · Seite. Seite = 52 : 4 = 13 cm. Probe: 4 · 13 = 52.', 'Wie oft passt die Seite in den Umfang?', einheit='cm',
                          fb=[(208, '52 * 4', 'mit 4 malgenommen statt geteilt'), (48, '52 - 4', '4 abgezogen')]))
    U(3, 'fehler', A('Ein Kind sagt: „Der Graph vom Taxi (4 € Grundgebühr, 2 € je km) ist eine Gerade, also gehört er zu einer proportionalen Zuordnung.“ Was stimmt?',
                     'Der Graph beginnt bei (0 | 4), nicht im Ursprung, also nicht proportional.',
                     [('Jede gerade Linie im Koordinatensystem gehört zu einer proportionalen Zuordnung.', 'Gerade mit Ursprungshalbgerade verwechselt'),
                      ('Der Graph ist zu steil, deshalb ist die Zuordnung nicht proportional.', 'Steilheit als Kriterium genommen'),
                      ('Der Preis steigt gleichmäßig, deshalb ist die Zuordnung proportional.', 'gleichmäßiges Steigen mit Proportionalität verwechselt')],
                     'Beim Taxi kostet schon 0 km 4 €. Der Punkt (0 | 4) liegt nicht im Ursprung. Bei proportionalen Zuordnungen gehört zu 0 der Wert 0.',
                     'Welcher Preis gehört zu 0 km?'))
    # ---- Knobel
    aufg.append(('bonus', 3, 'knobel', Z('Zuordnung A hat den Faktor 3, Zuordnung B den Faktor 5 (beide proportional, gleiche Menge x). Für welche Menge x ist der B-Wert genau 24 größer als der A-Wert?', 12,
                                         '24 // (5 - 3)', 'Der Unterschied der Werte ist (5 − 3) · x = 2 · x. 2 · x = 24, also x = 12. Probe: 60 − 36 = 24.',
                                         'Wie groß ist der Unterschied der beiden Werte bei der Menge 1?',
                                         fb=[(24, '24', 'den Unterschied als Menge genommen'), (8, '24 // 3', 'nur durch den Faktor 3 geteilt')])))
    aufg.append(('bonus', 3, 'knobel', Z('Bei einer proportionalen Zuordnung wächst der Wert um 14, wenn die Menge um 4 wächst. Welchen Wert hat die Menge 10?', 35, '14 * 10 // 4',
                                         'Faktor = 14 : 4 = 3,5. Wert bei 10: 3,5 · 10 = 35.', 'Wie viel wächst der Wert, wenn die Menge um 1 wächst?',
                                         fb=[(24, '14 + 10', 'Werte addiert'), (140, '14 * 10', 'mit 10 malgenommen ohne den Faktor zu bilden')])))
    # ---- Test, Korrektur, Sicherung
    aufg.append(('test', 2, None, Z('Die Tabelle ist quotientengleich. Welche Menge gehört zum Preis 90 €?', 15, '90 * 4 // 24',
                                    'Faktor: 24 : 4 = 6 € je kg. Menge = 90 : 6 = 15 kg. Probe: 60 : 10 = 6.', None, einheit='kg',
                                    grafik=tab(['Menge in kg', '4', '10', '?'], [['Preis in €', '24', '60', '90']]),
                                    fb=[(30, '90 - 60', 'Preise subtrahiert'), (360, '90 * 4', 'mit der falschen Menge malgenommen')])))
    aufg.append(('korrektur', 2, None, Z('5 kg Kartoffeln kosten 35 €. Wie viel Euro kostet 1 kg?', 7, '35 // 5', 'Preis : Menge = 35 : 5 = 7 €.', None, einheit='€',
                                         fb=[(175, '35 * 5', 'malgenommen statt geteilt')])))
    aufg.append(('korrektur', 2, None, A('Welche Tabelle ist quotientengleich?', 'Menge: 3, 6, 9 · Preis: 4, 8, 12',
                                         [('Menge: 3, 6, 9 · Preis: 4, 7, 10', 'gleichmäßiges Wachstum, Faktor nicht gleich'), ('Menge: 3, 6, 9 · Preis: 5, 8, 11', 'gleichmäßiges Wachstum, Faktor nicht gleich'),
                                          ('Menge: 3, 6, 9 · Preis: 4, 9, 14', 'gleichmäßiges Wachstum, Faktor nicht gleich')],
                                         '4 : 3, 8 : 6 und 12 : 9 sind alle 4/3. Bei den anderen Tabellen ändern sich die Quotienten.')))
    aufg.append(('korrektur', 2, None, Z('Der Proportionalitätsfaktor ist 6 € je kg. Wie viel Euro kosten 8 kg?', 48, '6 * 8', 'Preis = 6 · 8 = 48 €.', None, einheit='€',
                                         fb=[(14, '6 + 8', 'addiert statt malgenommen')])))
    aufg.append(('sicherung', 2, None, Z('Der Graph ist eine Ursprungshalbgerade durch den Punkt R (6 | 18). Wie viel Euro kosten 11 kg?', 33, '18 // 6 * 11', 'Faktor 18 : 6 = 3. 3 · 11 = 33 €.', None, einheit='€',
                                         grafik={**graph_pl([(0, 0), (6, 18)], 1, 3, 'Menge', 'Preis'), 'punkte': [{'x': 6, 'y': 18, 'name': 'R'}]},
                                         fb=[(29, '18 + 11', 'zum Preis die Menge addiert'), (198, '18 * 11', 'Preis mit Menge malgenommen, den Faktor nicht gebildet')])))
    aufg.append(('sicherung', 2, None, A('Der Graph zeigt die Kosten eines Handyvertrags. Ist die Zuordnung Datenvolumen → Kosten proportional?', 'Nein, denn der Graph beginnt im Punkt (0 | 3) und nicht im Ursprung.',
                                         [('Ja, denn die Punkte (0 | 3) und (5 | 8) liegen auf einer geraden Linie.', 'Gerade mit Ursprungshalbgerade verwechselt'),
                                          ('Ja, denn die Kosten steigen mit jedem weiteren Gigabyte.', 'Anstieg mit Proportionalität verwechselt'),
                                          ('Nein, denn der Graph steigt nur sehr langsam nach oben.', 'Steilheit als Kriterium genommen')],
                                         'Bei 0 GB sind schon 3 € zu zahlen. Proportional wäre der Wert 0.', grafik=graph_pl([(0, 3), (5, 8)], 1, 2, 'Datenvolumen in GB', 'Kosten in €'))))
    aufg.append(('sicherung', 2, None, Z('Der Proportionalitätsfaktor ist 5 € je kg. Wie viele Kilogramm bekommst du für 45 €?', 9, '45 // 5', 'Menge = Preis : Faktor = 45 : 5 = 9 kg.', None, einheit='kg',
                                         fb=[(225, '45 * 5', 'malgenommen statt geteilt')])))
    aufg.append(('sicherung', 2, None, L('Die Tabelle ist quotientengleich. Ergänze die fehlenden Preise.', 'Preis bei 6 kg: □ €; Preis bei 9 kg: □ €', [18, 27], ['9 // 3 * 6', '9 // 3 * 9'],
                                         'Faktor: 9 : 3 = 3. 3 · 6 = 18 und 3 · 9 = 27.', None, 'Trage beide Preise ein.',
                                         grafik=tab(['Menge in kg', '3', '6', '9'], [['Preis in €', '9', '?', '?']]),
                                         fb=[(1, 15, '9 + 6', 'zum Preis die Menge addiert')])))
    aufg.append(('sicherung', 2, None, A('Eine proportionale Zuordnung hat den Faktor 5. Welcher Punkt (Menge | Preis) liegt auf ihrem Graphen?', '(3 | 15)',
                                         [('(3 | 8)', 'Faktor als Summand benutzt'), ('(15 | 3)', 'Menge und Preis vertauscht'), ('(3 | 5)', 'Faktor als Preis genommen')],
                                         'Preis = 5 · Menge. Für Menge 3: 15. Der Punkt ist (3 | 15).')))
    aufg.append(('sicherung', 2, None, Z('Für 3 Stunden Arbeit bekommt man 45 €. Wie viel Euro bekommt man für 8 Stunden (gleicher Stundenlohn)?', 120, '45 // 3 * 8',
                                         'Stundenlohn: 45 : 3 = 15 €. 8 Stunden: 15 · 8 = 120 €.', None, einheit='€',
                                         fb=[(53, '45 + 8', 'die Stunden zum Lohn addiert'), (24, '3 * 8', 'Stunden mit Stunden vermischt')])))
    return karte, kann, aufg, 'Proportionalitätsfaktor berechnen und Ursprungshalbgerade erkennen', 'graph'


# ================================================================== Karte 4: verhaeltnis (26, Teil 1)  Nr. 9, RS M6 6.3
def karte_verhaeltnis():
    karte = {
        'lernziel': 'verhaeltnis', 'titel': 'Verhältnisgleichungen lösen',
        'einstieg': 'Für 3 Pizzen brauchst du 750 g Mehl. Wie viel Mehl brauchst du für 5 Pizzen? Weil die Zuordnung proportional ist, bleibt das Verhältnis Mehl : Pizzen gleich: '
                    '750 : 3 = x : 5. Dabei steht x für die gesuchte Zahl. Eine Gleichung aus zwei gleichen Verhältnissen heißt ⟦Verhältnisgleichung⟧.',
        'woerter': [['Verhältnis', 'der Quotient zweier Größen, geschrieben a : b'],
                    ['Verhältnisgleichung', 'eine Gleichung, in der zwei gleiche Verhältnisse stehen'],
                    ['x', 'die gesuchte Zahl'], ['Probe', 'prüfen, ob beide Verhältnisse nach dem Einsetzen gleich sind']],
        'bild': tab(['', 'Pizzen', 'Mehl in g'], [['bekannt', '3', '750'], ['gesucht', '5', 'x']]),
        'schritte': [
            {'text': 'Rechne zuerst das bekannte Verhältnis aus: 750 : 3 = 250. Das ist der Faktor (Gramm Mehl je Pizza).'},
            {'text': 'Setze den Faktor in die andere Seite ein: x : 5 = 250.'},
            {'text': 'x steht vorn, also ⟦mal⟧ rechnen: x = 250 · 5 = ⟦1 250⟧ g.'},
            {'text': 'Steht die gesuchte Zahl hinten, zum Beispiel 750 : 3 = 1 250 : y, dann gilt 1 250 : y = 250. Hier rechnest du ⟦geteilt⟧: y = 1 250 : 250 = 5.'},
            {'text': 'Steht die gesuchte Zahl links, vertausche die beiden Seiten: Aus 30 : a = 10 : 2 wird 10 : 2 = 30 : a. Dann rechnest du wie gewohnt.'},
            {'text': 'Probe: 1 250 : 5 = 250. Beide Verhältnisse sind 250.'},
        ],
        'fehler': 'Addieren statt mit dem Faktor rechnen: „Von 3 auf 5 Pizzen sind es 2 mehr, also 750 + 2 = 752 g.“ Das ist falsch. Mehl und Pizzen wachsen im gleichen Verhältnis, nicht um dieselbe Zahl.',
        'regel': 'Rechne zuerst das bekannte Verhältnis aus (der ⟦Faktor⟧). Steht x vorn, ⟦multiplizierst⟧ du mit der Zahl dahinter. Steht x hinten, ⟦teilst⟧ du die Zahl davor durch den Faktor. Steht die gesuchte Zahl in der linken Hälfte der Gleichung, vertausche zuerst die beiden Seiten.',
    }
    kann = 'Verhältnisgleichungen der Form a : b = c : x und a : b = x : d (auch mit vertauschten Seiten) aufstellen und lösen und damit Aufgaben mit proportionalen Größen rechnen'
    A = Wahl()
    aufg = []
    U = U_(aufg)
    # ---- Stufe 1
    U(1, 'direkt', Z('Löse die Verhältnisgleichung 12 : 4 = x : 7. Wie groß ist x?', 21, '12 // 4 * 7', 'Das bekannte Verhältnis: 12 : 4 = 3. Also x : 7 = 3 und x = 3 · 7 = 21. Probe: 21 : 7 = 3.',
                     'Rechne zuerst 12 : 4.', fb=[(19, '12 + 7', 'zu 12 die 7 addiert'), (84, '12 * 7', '12 mit 7 malgenommen, das Verhältnis nicht ausgerechnet')]))
    U(1, 'erkennen', A('4 kg Äpfel kosten 20 €. Wie lautet die Verhältnisgleichung für den Preis x von 6 kg?', '20 : 4 = x : 6',
                       [('4 : 20 = x : 6', 'Menge und Preis auf beiden Seiten verschieden angeordnet'), ('20 : 6 = x : 4', 'Mengen vertauscht'), ('20 − 4 = x − 6', 'Unterschiede statt Verhältnisse gleichgesetzt')],
                       'Auf beiden Seiten steht Preis : Menge: 20 : 4 = x : 6. Daraus folgt x = 30.', 'Auf beiden Seiten muss dasselbe stehen: Preis durch Menge.'))
    U(1, 'direkt', Z('Löse die Verhältnisgleichung 15 : 5 = 24 : y. Wie groß ist y?', 8, '24 // (15 // 5)', 'Das bekannte Verhältnis: 15 : 5 = 3. Also 24 : y = 3 und y = 24 : 3 = 8. Probe: 24 : 8 = 3.',
                     'Rechne zuerst 15 : 5. Steht die gesuchte Zahl hinten, wird geteilt.', fb=[(72, '24 * 3', 'mit dem Faktor malgenommen statt geteilt'), (21, '24 - 3', 'den Faktor 3 abgezogen')]))
    U(1, 'erkennen', A('Welche Rechnung berechnet x aus 18 : 6 = x : 4?', '18 : 6 · 4', [('18 : 6 : 4', 'durch 4 geteilt statt malgenommen'), ('18 : 4 · 6', 'Zahlen vertauscht'), ('18 + 4 − 6', 'additiv gerechnet')],
                       'Das Verhältnis 18 : 6 = 3 ist der Faktor. Steht x vorn, multiplizierst du mit der Zahl dahinter: x = 3 · 4 = 12.', 'Wo steht x, vorn oder hinten?'))
    # ---- Stufe 2
    U(2, 'einkleidung', Z('Für 6 Portionen braucht man 900 g Kartoffeln. Wie viel Gramm braucht man für 10 Portionen?', 1500, '900 // 6 * 10', 'Verhältnisgleichung 900 : 6 = x : 10. 900 : 6 = 150, also x = 150 · 10 = 1 500 g.',
                          'Wie viel Gramm gehören zu einer Portion?', einheit='g', fb=[(904, '900 + 4', 'die zusätzlichen Portionen zu den Gramm addiert'), (900, '900', 'die Menge aus der Aufgabe übernommen')]))
    U(2, 'umkehr', Z('Für 4 m Stoff zahlt man 28 €. Wie viele Meter Stoff bekommt man für 63 €?', 9, '63 // (28 // 4)', 'Verhältnisgleichung 28 : 4 = 63 : y. 28 : 4 = 7, also 63 : y = 7 und y = 63 : 7 = 9 m.',
                     'Die gesuchte Zahl steht hinten.', einheit='m', fb=[(441, '63 * 7', 'malgenommen statt geteilt'), (35, '63 - 28', 'Preise subtrahiert')]))
    U(2, 'darstellung', L('Löse 24 : 8 = x : 5 in zwei Schritten.', 'Verhältnis: □; x = □', [3, 15], ['24 // 8', '24 // 8 * 5'],
                          '24 : 8 = 3. Dann x : 5 = 3, also x = 3 · 5 = 15.', 'Rechne zuerst die Seite aus, auf der keine gesuchte Zahl steht.', 'Trage zuerst das Verhältnis, dann x ein.',
                          fb=[(1, 32, '24 + 8', 'die beiden Zahlen addiert'), (2, 8, '24 // 8 + 5', 'zum Faktor 3 die Zahl 5 addiert statt malgenommen')]))
    U(2, 'mehrschritt', Z('Ein Auto fährt in 60 Minuten 90 km. Wie weit fährt es in 1 Stunde und 20 Minuten bei gleichbleibendem Tempo?', 120, '90 * 80 // 60',
                          '1 h 20 min sind 80 Minuten. Verhältnisgleichung 90 : 60 = x : 80. 90 : 60 = 1,5, also x = 1,5 · 80 = 120 km.', 'Wie viele Minuten sind 1 Stunde 20 Minuten?', einheit='km',
                          fb=[(135, '90 * 90 // 60', 'mit 90 statt 80 Minuten gerechnet'), (91, '90 + 1', 'die Stunden zu den km addiert')]))
    U(2, 'einkleidung', Z('3 Liter Farbe reichen für 24 m² Wand. Wie viele Liter braucht man für 56 m², wenn überall gleich dick gestrichen wird?', 7, '3 * 56 // 24',
                          'Verhältnisgleichung 24 : 3 = 56 : y. 24 : 3 = 8, also 56 : y = 8 und y = 56 : 8 = 7 Liter.', 'Wie viele m² schafft 1 Liter?', einheit='l',
                          fb=[(448, '8 * 56', 'mit dem Faktor malgenommen statt geteilt'), (35, '3 + 32', 'den Unterschied der Flächen zu den Litern addiert')]))
    U(2, 'umkehr', Z('Auf einer Karte sind 5 cm in Wirklichkeit 20 km. Wie viele Zentimeter auf der Karte entsprechen 52 km?', 13, '52 * 5 // 20',
                     '20 : 5 = 4 km je cm. Verhältnisgleichung 20 : 5 = 52 : y. 52 : 4 = 13 cm.', 'Wie viele Kilometer entsprechen 1 cm?', einheit='cm',
                     fb=[(208, '52 * 4', 'mit dem Faktor malgenommen statt geteilt'), (47, '52 - 5', 'von den 52 km die 5 cm der Karte abgezogen')]))
    # ---- Stufe 3
    U(3, 'fehler', A('Ein Kind löst 12 : 4 = x : 6 so: x = 12 : 4 + 6 = 9. Was ist falsch?', 'Man muss das Verhältnis 3 mit 6 malnehmen: x = 3 · 6 = 18.',
                     [('Man muss das Verhältnis 3 durch 6 teilen, nicht addieren: x = 3 : 6 = 0,5.', 'durch die Zahl dahinter geteilt statt malgenommen'), ('Von 3 muss man 6 abziehen, damit es stimmt: x = 3 − 6 = −3.', 'abgezogen statt malgenommen'),
                      ('Die 12 muss man durch die 6 teilen und fertig: x = 12 : 6 = 2.', 'die beiden bekannten Zahlen vermischt')],
                     '12 : 4 = 3 ist der Faktor. Steht x vorn, wird mit der Zahl dahinter malgenommen: 3 · 6 = 18. Probe: 18 : 6 = 3.', 'Rechne selbst und vergleiche mit der Lösung des Kindes.'))
    U(3, 'rueckwaerts', Z('Aus 300 g Mehl werden 900 g Brot. Wie viel Gramm Mehl braucht man für 2,1 kg Brot?', 700, '300 * 2100 // 900',
                          '2,1 kg sind 2 100 g. Verhältnisgleichung 900 : 300 = 2 100 : x. 900 : 300 = 3, also 2 100 : x = 3 und x = 2 100 : 3 = 700 g. Probe: 2 100 : 700 = 3.',
                          'Rechne zuerst in dieselbe Einheit um.', einheit='g', fb=[(6300, '2100 * 900 // 300', 'mit dem Faktor malgenommen statt geteilt'), (1200, '2100 - 900', 'Brotmengen subtrahiert')]))
    U(3, 'begruenden', A('Die Gleichung 5 : 2 = 10 : 4 stimmt, obwohl die Zahlen rechts größer sind. Warum?', 'Rechts wurden beide Zahlen mit 2 malgenommen, das Verhältnis bleibt gleich.',
                         [('Rechts ist jede Zahl um 5 größer als links, das ändert das Verhältnis nicht.', 'Addieren statt Malnehmen für verhältnistreu gehalten'),
                          ('Rechts stehen größere Zahlen, deshalb ist das Verhältnis automatisch größer.', 'Größe der Zahlen mit Größe des Verhältnisses verwechselt'),
                          ('Rechts sind beide Zahlen gerade, das reicht für gleiche Verhältnisse.', 'Gerade Zahlen für ein Kriterium gehalten')],
                         '5 : 2 = 2,5 und 10 : 4 = 2,5. Wer beide Zahlen mit derselben Zahl malnimmt, ändert das Verhältnis nicht. Addieren würde es ändern.', 'Rechne beide Verhältnisse aus.'))
    U(3, 'transfer', Z('Eine Ärztin zählt in 30 Sekunden 35 Herzschläge. Wie viele Schläge sind das bei gleichem Takt in einer Minute?', 70, '35 * 60 // 30',
                       'Eine Minute hat 60 Sekunden. Verhältnisgleichung 35 : 30 = x : 60. Die Sekunden verdoppeln sich (30 → 60), also auch die Schläge: x = 2 · 35 = 70.', 'Wie viele Sekunden hat eine Minute?',
                       fb=[(65, '35 + 30', 'die Zahlen addiert'), (1050, '35 * 30', 'die Zahlen malgenommen')]))
    U(3, 'parameter', Z('Für welche Zahl a gilt 36 : a = 12 : 3?', 9, '36 * 3 // 12', 'Seiten vertauschen: 12 : 3 = 36 : a. 12 : 3 = 4, also 36 : a = 4 und a = 36 : 4 = 9. Probe: 36 : 9 = 4 = 12 : 3.',
                        'Wo steht die gesuchte Zahl: vorn oder hinten, links oder rechts?', fb=[(108, '36 * 3', 'die Zahlen 36 und 3 malgenommen'), (24, '36 - 12', 'Unterschied der Zahlen genommen')]))
    U(3, 'pruefung', L('Ein Rezept für 4 Portionen braucht 600 g Reis. a) Wie viel Gramm Reis für 6 Portionen? b) Wie viel Gramm für 10 Portionen? c) Für wie viele Portionen reichen 1 800 g?',
                       'a) □ b) □ c) □', [900, 1500, 12], ['600 // 4 * 6', '600 // 4 * 10', '1800 * 4 // 600'],
                       'Faktor: 600 : 4 = 150 g je Portion. a) 150 · 6 = 900. b) 150 · 10 = 1 500. c) 1 800 : 150 = 12.', 'Wie viel Reis braucht eine Portion?', 'Trage a), b) und c) der Reihe nach ein.',
                       fb=[(1, 604, '600 + 4', 'die zusätzlichen Portionen zu den Gramm addiert'), (3, 3, '1800 // 600', 'nur durch die 600 g für 4 Portionen geteilt')]))
    U(3, 'verknuepfen', Z('Eine Farbmischung besteht aus Blau und Weiß im Verhältnis 2 : 3. Wie viele Liter Blau braucht man für 15 Liter Weiß?', 10, '2 * 15 // 3',
                          'Blau : Weiß = 2 : 3. Verhältnisgleichung 2 : 3 = x : 15. 15 : 3 = 5, also x = 2 · 5 = 10 Liter. Probe: 10 : 15 = 2 : 3.', 'Wie oft passen 3 Teile Weiß in 15 Liter?', einheit='l',
                          fb=[(5, '15 // 3', 'nur das Vielfache der Weißteile genannt'), (17, '2 + 15', 'addiert')]))
    U(3, 'fehler', A('Ein Kind rechnet: „3 Hefte kosten 6 €. Für 5 Hefte sind es 2 Hefte mehr, also 2 € mehr: x = 8.“ Was stimmt?', 'Ein Heft kostet 2 €, also kosten 5 Hefte 5 · 2 = 10 €.',
                     [('Zwei Hefte kosten zusammen 6 € mehr, also ist x = 12.', 'Preis für 2 Hefte falsch bestimmt'), ('Man zählt die Hefte zum Preis: x = 6 + 5 = 11.', 'Hefte zum Preis addiert'),
                      ('Der Preis bleibt gleich, denn nur die Anzahl ändert sich: x = 6.', 'Preis als konstant angenommen')],
                     'Der Preis wächst im gleichen Verhältnis wie die Zahl der Hefte: 6 : 3 = 2 € je Heft, 5 · 2 = 10 €.', 'Wie viel kostet ein Heft?'))
    # ---- Knobel
    aufg.append(('bonus', 3, 'knobel', Z('Saft und Wasser werden im Verhältnis 2 : 7 gemischt. Wie viel Milliliter Saft sind in 1,8 Litern der fertigen Mischung?', 400, '1800 // 9 * 2',
                                         'Zusammen sind es 2 + 7 = 9 Teile. 1 800 ml : 9 = 200 ml je Teil. Saft: 2 · 200 = 400 ml.', 'Wie viele gleiche Teile hat die ganze Mischung?', einheit='ml',
                                         fb=[(1400, '1800 // 9 * 7', 'die Wasserteile statt der Saftteile berechnet'), (200, '1800 // 9', 'nur den Inhalt eines Teils ausgerechnet')])))
    aufg.append(('bonus', 3, 'knobel', Z('Für eine natürliche Zahl a gilt 6 : a = a : 24. Welche Zahl ist a?', 12, '12',
                                         'Beide Verhältnisse müssen gleich sein: 6 · 24 = a · a, also a · a = 144 und a = 12. Probe: 6 : 12 = 0,5 und 12 : 24 = 0,5.',
                                         'Welche Zahl mit sich selbst malgenommen ergibt 6 · 24?', fb=[(15, '(6 + 24) // 2', 'den Mittelwert der Zahlen genommen'), (30, '6 + 24', 'die Zahlen addiert')])))
    # ---- Test, Korrektur, Sicherung
    aufg.append(('test', 2, None, Z('Eine Pumpe fördert in 6 Minuten 450 Liter. Wie viele Minuten braucht sie für 1 500 Liter?', 20, '1500 * 6 // 450',
                                    'Verhältnisgleichung 450 : 6 = 1 500 : y. 450 : 6 = 75 Liter je Minute. y = 1 500 : 75 = 20 Minuten.', None, einheit='min',
                                    fb=[(250, '1500 // 6', 'nur durch die 6 Minuten geteilt'), (1050, '1500 - 450', 'die Literangaben subtrahiert')])))
    aufg.append(('korrektur', 2, None, Z('Löse die Verhältnisgleichung 20 : 5 = x : 9. Wie groß ist x?', 36, '20 // 5 * 9', '20 : 5 = 4, also x = 4 · 9 = 36.', None, fb=[(24, '20 + 4', 'zur Zahl etwas addiert')])))
    aufg.append(('korrektur', 2, None, A('3 Hefte kosten 6 €. Wie lautet die Verhältnisgleichung für den Preis x von 7 Heften?', '6 : 3 = x : 7',
                                         [('3 : 6 = x : 7', 'Menge und Preis auf beiden Seiten verschieden angeordnet'), ('6 : 7 = x : 3', 'Mengen vertauscht'), ('6 − 3 = x − 7', 'Unterschiede statt Verhältnisse gleichgesetzt')],
                                         'Auf beiden Seiten steht Preis : Menge: 6 : 3 = x : 7. Daraus folgt x = 14.')))
    aufg.append(('korrektur', 2, None, Z('Für 8 m Zaun braucht man 32 Latten. Wie viele Meter Zaun kann man mit 80 Latten bauen?', 20, '80 * 8 // 32',
                                         '32 : 8 = 4 Latten je Meter. 80 : 4 = 20 m.', None, einheit='m', fb=[(320, '80 * 32 // 8', 'mit dem Faktor malgenommen statt geteilt'), (48, '80 - 32', 'die Latten subtrahiert')])))
    aufg.append(('sicherung', 2, None, Z('Löse die Verhältnisgleichung 28 : 7 = 40 : y. Wie groß ist y?', 10, '40 // (28 // 7)', '28 : 7 = 4. Dann 40 : y = 4 und y = 40 : 4 = 10.', None, fb=[(160, '40 * 4', 'malgenommen statt geteilt')])))
    aufg.append(('sicherung', 2, None, Z('Für 5 Hefte zahlt man 8 €. Wie viel Euro kosten 15 Hefte?', 24, '8 * 15 // 5', 'Verhältnisgleichung 8 : 5 = x : 15. 15 Hefte sind dreimal so viele: 3 · 8 = 24 €.', None, einheit='€',
                                         fb=[(18, '8 + 10', 'den Unterschied der Heftzahlen zum Preis addiert')])))
    aufg.append(('sicherung', 2, None, L('Löse 35 : 7 = x : 4 in zwei Schritten.', 'Verhältnis: □; x = □', [5, 20], ['35 // 7', '35 // 7 * 4'], '35 : 7 = 5. Dann x : 4 = 5, also x = 5 · 4 = 20.', None,
                                         'Trage zuerst das Verhältnis, dann x ein.', fb=[(1, 28, '35 - 7', 'Zahlen subtrahiert'), (2, 9, '35 // 7 + 4', 'zum Faktor 5 die Zahl 4 addiert statt malgenommen')])))
    aufg.append(('sicherung', 2, None, A('Welche Rechnung berechnet y aus 24 : 8 = 15 : y?', '15 : (24 : 8)', [('15 · (24 : 8)', 'malgenommen statt geteilt'), ('24 : 8 : 15', 'durch 15 geteilt'), ('24 + 8 − 15', 'additiv gerechnet')],
                                         'Das Verhältnis 24 : 8 = 3 ist der Faktor. Steht y hinten, wird geteilt: y = 15 : 3 = 5.')))
    aufg.append(('sicherung', 2, None, Z('Ein Zug fährt in 4 Stunden 520 km. Wie viele Kilometer fährt er in 7 Stunden bei gleichem Tempo?', 910, '520 // 4 * 7', '520 : 4 = 130 km je Stunde. 130 · 7 = 910 km.', None, einheit='km',
                                         fb=[(523, '520 + 3', 'die zusätzlichen Stunden zu den Kilometern addiert')])))
    aufg.append(('sicherung', 2, None, Z('Auf einer Karte sind 4 cm in Wirklichkeit 12 km. Wie viele Kilometer sind 18 cm auf der Karte?', 54, '12 * 18 // 4', '12 : 4 = 3 km je cm. 3 · 18 = 54 km.', None, einheit='km',
                                         fb=[(26, '12 + 14', 'den Unterschied der Längen (18 − 4 = 14) zu den Kilometern addiert')])))
    return karte, kann, aufg, 'Verhältnisgleichungen aufstellen und lösen', 'geschickt'


# ================================================================== Karte 5: herleiten (99)  Nr. 13, Gym M6 2.1/3
def fig_par(hilfe=True, breit=False):
    pk = {'A': [0, 0], 'B': [6, 0], 'C': [9, 3], 'D': [3, 3], '_H': [3, 0]} if breit else {'A': [0, 0], 'B': [5, 0], 'C': [7, 3], 'D': [2, 3], '_H': [2, 0]}
    g = {'typ': 'figur', 'punkte': pk, 'flaeche': ['A', 'B', 'C', 'D'],
         'linien': [['A', 'B', 'g'], ['B', 'C'], ['C', 'D'], ['D', 'A']]}
    if hilfe:
        g['linien'].append(['D', '_H', 'h', 'gestrichelt'])
        g['rechter_winkel'] = [['_H', 'B', 'D']]
    return g


def fig_dreieck_ergaenzt():
    pk = {'A': [0, 0], 'B': [6, 0], 'C': [2, 4], '_P': [8, 4]}
    return {'typ': 'figur', 'punkte': pk, 'flaeche': ['A', 'B', 'C'],
            'linien': [['A', 'B', 'g'], ['B', 'C'], ['C', 'A'], ['B', '_P', '', 'gestrichelt'], ['_P', 'C', '', 'gestrichelt']]}


def fig_trapez_rechteck():
    pk = {'A': [0, 0], 'B': [8, 0], 'C': [6, 5], 'D': [2, 5], '_E': [8, 5], '_F': [0, 5]}
    return {'typ': 'figur', 'punkte': pk, 'flaeche': ['A', 'B', 'C', 'D'],
            'linien': [['A', 'B', 'a'], ['B', 'C'], ['C', 'D', 'c'], ['D', 'A'], ['B', '_E', '', 'gestrichelt'], ['_E', 'C', '', 'gestrichelt'], ['D', '_F', '', 'gestrichelt'], ['_F', 'A', '', 'gestrichelt']]}


def fig_trapez_diagonale():
    pk = {'A': [0, 0], 'B': [7, 0], 'C': [5, 3], 'D': [2, 3]}
    return {'typ': 'figur', 'punkte': pk, 'flaeche': ['A', 'B', 'C', 'D'],
            'linien': [['A', 'B', 'a'], ['B', 'C'], ['C', 'D', 'c'], ['D', 'A'], ['A', 'C', '', 'gestrichelt']]}


def karte_herleiten():
    karte = {
        'lernziel': 'herleiten', 'titel': 'Warum gilt die Flächenformel?',
        'einstieg': 'Ein Gartenbeet hat die Form eines Parallelogramms. Du schneidest links ein Dreieck ab und legst es rechts wieder an. Aus dem schiefen Beet ist ein Rechteck geworden, '
                    'ohne dass etwas dazukam oder fehlt. Eine Linie, die du dafür zur Hilfe einzeichnest, heißt ⟦Hilfslinie⟧.',
        'woerter': [['Hilfslinie', 'eine Linie, die du nur zum Überlegen einzeichnest, zum Beispiel die Höhe'], ['zerlegen', 'eine Figur in Teile schneiden'],
                    ['ergänzen', 'zu einer Figur etwas hinzufügen, bis eine bekannte Figur entsteht'], ['Höhe', 'der senkrechte Abstand zur Grundseite']],
        'bild': fig_par(),
        'schritte': [
            {'text': 'Parallelogramm: Die Höhe h ist die Hilfslinie. Sie schneidet links ein Dreieck ab. Es passt rechts genau wieder an und ergibt ein Rechteck mit g und h.', 'bild': fig_par()},
            {'text': 'Das Rechteck hat g · h. Nichts kam dazu, nichts ging verloren: Für das Parallelogramm gilt ⟦A = g · h⟧.'},
            {'text': 'Dreieck: Ein zweites gleiches Dreieck, gedreht angelegt, ergänzt es zu einem Parallelogramm mit g · h. Das Dreieck ist die Hälfte: ⟦A = g · h : 2⟧.', 'bild': fig_dreieck_ergaenzt()},
            {'text': 'Trapez: Die Diagonale ist die Hilfslinie. Sie zerlegt das Trapez in zwei Dreiecke mit derselben Höhe h: a · h : 2 und c · h : 2. Zusammen ⟦A = (a + c) · h : 2⟧.', 'bild': fig_trapez_diagonale()},
        ],
        'fehler': 'Die Höhe muss senkrecht zur Grundseite stehen. Wer die schräge Seite als Höhe nimmt, rechnet mit einer zu großen Zahl und bekommt eine zu große Fläche.',
        'regel': 'Mit einer ⟦Hilfslinie⟧ führst du eine Figur auf eine zurück, deren Fläche du kennst: Parallelogramm → Rechteck, Dreieck → halbes Parallelogramm, Trapez → zwei Dreiecke.',
    }
    kann = 'begründen, warum die Flächenformeln von Parallelogramm, Dreieck und Trapez gelten: mit einer Hilfslinie zerlegen oder ergänzen und den passenden Begründungssatz wählen'
    A = Wahl()
    aufg = []
    U = U_(aufg)
    # ---- Stufe 1
    U(1, 'erkennen', A('Welche Hilfslinie verwandelt das Parallelogramm in ein Rechteck?', 'Die Höhe von einer oberen Ecke senkrecht zur Grundseite.',
                       [('Die Diagonale von einer Ecke zur gegenüberliegenden Ecke.', 'Zerlegung in zwei Dreiecke statt Rechteck'), ('Die schräge Seite, die man nach unten verlängert.', 'Seite mit der Höhe verwechselt'),
                        ('Die Mittellinie parallel zur Grundseite.', 'Zerlegung in zwei kleinere Parallelogramme')],
                       'Die Höhe schneidet ein Dreieck ab, das auf der anderen Seite wieder passt. So entsteht ein Rechteck mit derselben Grundseite und Höhe.', 'Mit welcher Linie schneidest du ein passendes Dreieck ab?',
                       grafik=fig_par(False)))
    U(1, 'direkt', Z('Ein Parallelogramm wird durch Abschneiden und Wiederanlegen eines Dreiecks zu einem Rechteck, das 9 cm lang und 4 cm breit ist. Wie groß ist die Fläche des Parallelogramms?', 36, '9 * 4',
                     'Das Rechteck hat dieselbe Fläche wie das Parallelogramm: 9 · 4 = 36 cm².', 'Welche Fläche hat das Rechteck?', einheit='cm²',
                     fb=[(26, '9 * 4 - 10', 'Umfang statt Fläche gerechnet'), (13, '9 + 4', 'die Seiten addiert')]))
    U(1, 'erkennen', A('Zwei gleiche Dreiecke werden zu einem Parallelogramm zusammengelegt. Wie hängt die Fläche des Dreiecks mit der des Parallelogramms zusammen?', 'Das Dreieck hat die Hälfte der Fläche des Parallelogramms.',
                       [('Das Dreieck hat die doppelte Fläche des Parallelogramms.', 'Hälfte und Doppeltes vertauscht'), ('Das Dreieck hat genau dieselbe Fläche wie das Parallelogramm.', 'ein Dreieck mit dem Ganzen gleichgesetzt'),
                        ('Das Dreieck hat ein Drittel der Fläche des Parallelogramms.', 'falschen Bruchteil gewählt')],
                       'Zwei gleiche Dreiecke füllen das Parallelogramm genau aus. Jedes Dreieck ist also die Hälfte.', 'Wie viele Dreiecke füllen das Parallelogramm?'))
    U(1, 'direkt', L('Zwei gleiche Dreiecke mit g = 10 cm und h = 6 cm ergeben ein Parallelogramm. Berechne die Fläche des Parallelogramms und die Fläche eines Dreiecks.',
                     'Parallelogramm: □ cm²; Dreieck: □ cm²', [60, 30], ['10 * 6', '10 * 6 // 2'], 'Parallelogramm: g · h = 10 · 6 = 60 cm². Dreieck: die Hälfte, 60 : 2 = 30 cm².',
                     'Welche Fläche hat das Parallelogramm aus den beiden Dreiecken?', 'Trage erst das Parallelogramm, dann das Dreieck ein.',
                     fb=[(2, 60, '10 * 6', 'die Fläche des Parallelogramms auch für das Dreieck genommen'), (2, 16, '10 + 6', 'die Seiten addiert')]))
    # ---- Stufe 2
    U(2, 'darstellung', A('Im Bild sind zu dem Dreieck zwei gestrichelte Linien gezeichnet. Welcher Satz beschreibt sie?', 'Ein gedrehtes zweites Dreieck macht daraus ein Parallelogramm.',
                          [('Das Dreieck wird in zwei kleinere Dreiecke gleicher Höhe zerlegt.', 'Ergänzen mit Zerlegen verwechselt'), ('Das Dreieck wird zu einem Rechteck mit derselben Höhe verlängert.', 'Parallelogramm als Rechteck gedeutet'),
                           ('Die Höhe des Dreiecks wird zur zweiten Grundseite gemacht.', 'Hilfslinie als Höhe gedeutet')],
                          'Die gestrichelten Linien gehören zu einem zweiten, gleichen und gedrehten Dreieck. Beide zusammen sind ein Parallelogramm.', 'Wie viele Dreiecke füllen die ganze Figur?', grafik=fig_dreieck_ergaenzt()))
    U(2, 'umkehr', Z('Zwei gleiche Trapeze ergeben zusammen ein Parallelogramm mit der Grundseite a + c = 11 cm und der Höhe 4 cm. Welche Fläche hat ein Trapez?', 22, '11 * 4 // 2',
                     'Das Parallelogramm hat 11 · 4 = 44 cm². Ein Trapez ist die Hälfte: 22 cm².', 'Welche Fläche hat das ganze Parallelogramm?', einheit='cm²',
                     fb=[(44, '11 * 4', 'die Fläche des ganzen Parallelogramms genannt'), (15, '11 + 4', 'die Zahlen addiert')]))
    U(2, 'einkleidung', Z('Ein dreieckiges Beet hat die Grundseite 12 m und die Höhe 7 m. Legt man ein gleiches Beet gedreht daneben, entsteht ein Parallelogramm. Wie viele Quadratmeter hat das dreieckige Beet?', 42, '12 * 7 // 2',
                          'Das Parallelogramm hat 12 · 7 = 84 m². Das Dreieck ist die Hälfte: 42 m².', 'Wie groß ist das Parallelogramm aus zwei Beeten?', einheit='m²',
                          fb=[(84, '12 * 7', 'die Fläche des Parallelogramms genannt'), (19, '12 + 7', 'die Seiten addiert')]))
    U(2, 'mehrschritt', Z('Ein Trapez hat a = 9 cm, c = 5 cm und h = 6 cm. Die Diagonale zerlegt es in zwei Dreiecke. Wie groß ist die Fläche beider Dreiecke zusammen?', 42, '9 * 6 // 2 + 5 * 6 // 2',
                          'Dreieck mit a: 9 · 6 : 2 = 27 cm². Dreieck mit c: 5 · 6 : 2 = 15 cm². Zusammen 42 cm².', 'Berechne zuerst jedes Dreieck einzeln.', einheit='cm²',
                          fb=[(54, '9 * 6', 'nur a · h gerechnet, ohne zu halbieren'), (27, '9 * 6 // 2', 'nur das Dreieck mit a gerechnet')]))
    U(2, 'darstellung', A('Welche Zerlegung des Trapezes gehört zur Formel A = (a + c) · h : 2?', 'Zwei Dreiecke mit den Grundseiten a und c und derselben Höhe h.',
                          [('Zwei Dreiecke mit den Grundseiten a und c und den Höhen a und c.', 'Höhen mit Grundseiten verwechselt'), ('Ein Rechteck a · h und ein Dreieck mit der Grundseite c.', 'Grundseiten falsch zugeordnet'),
                           ('Zwei Rechtecke mit den Grundseiten a und c und derselben Höhe h.', 'Dreiecke als Rechtecke gedeutet')],
                          'a · h : 2 + c · h : 2 = (a + c) · h : 2. Das sind zwei Dreiecke mit derselben Höhe h.', 'Welche Teilflächen ergeben zusammen (a + c) · h : 2?'))
    U(2, 'umkehr', Z('Ein Parallelogramm hat die Fläche 48 cm² und die Grundseite 8 cm. Es wird mit der Höhe als Hilfslinie zu einem Rechteck mit derselben Länge 8 cm. Wie breit ist das Rechteck?', 6, '48 // 8',
                     'Rechteck und Parallelogramm haben dieselbe Fläche. Breite = 48 : 8 = 6 cm.', 'Wie rechnet man die Breite aus Fläche und Länge?', einheit='cm',
                     fb=[(56, '48 + 8', 'addiert'), (384, '48 * 8', 'malgenommen')]))
    # ---- Stufe 3
    U(3, 'begruenden', A('Warum hat ein Parallelogramm dieselbe Fläche wie ein Rechteck mit gleicher Grundseite und gleicher Höhe?', 'Das abgeschnittene Dreieck passt an der anderen Seite genau wieder an.',
                         [('Beide Figuren haben vier Seiten, deshalb sind die Flächen gleich groß.', 'gleiche Eckenzahl für Flächengleichheit gehalten'),
                          ('Die schrägen Seiten des Parallelogramms sind so lang wie die Rechteckseiten.', 'schräge Seite mit Höhe verwechselt'),
                          ('Beide Figuren haben denselben Umfang, deshalb sind die Flächen gleich.', 'Umfang mit Fläche verwechselt')],
                         'Das abgeschnittene Dreieck wird auf der anderen Seite wieder angelegt. Dabei geht keine Fläche verloren und keine kommt dazu. Gleicher Umfang oder gleiche Eckenzahl sagen darüber nichts.', 'Was geschieht mit dem abgeschnittenen Dreieck?'))
    U(3, 'fehler', A('Ein Kind berechnet das Trapez im Bild (a = 8 cm, c = 4 cm, h = 5 cm) so: „Ich ergänze zum Rechteck (gestrichelt): 8 · 5 = 40 cm².“ Was ist falsch?', 'Das Rechteck ist größer, denn die Ecken außen gehören nicht zum Trapez.',
                     [('Das Rechteck ist kleiner als das Trapez, denn die schrägen Seiten sind länger.', 'Seitenlänge mit Fläche verwechselt'),
                      ('Das Rechteck ist richtig, denn das Trapez und das Rechteck haben dieselbe Höhe.', 'gleiche Höhe für gleiche Fläche gehalten'),
                      ('Das Rechteck passt nur, wenn man die Höhe verdoppelt.', 'falsche Korrektur der Höhe')],
                     'Das Rechteck mit a und h enthält außen zwei Dreiecke, die nicht zum Trapez gehören. Richtig: (8 + 4) · 5 : 2 = 30 cm².', 'Vergleiche das Rechteck mit dem Trapez: Was gehört nicht zum Trapez?', grafik=fig_trapez_rechteck()))
    U(3, 'verknuepfen', Z('Zur Erinnerung: Die Diagonalen einer Raute stehen senkrecht aufeinander und halbieren sich. Eine Raute hat die Diagonalen e = 10 cm und f = 6 cm. Die Diagonale e zerlegt sie in zwei Dreiecke mit der Grundseite e und der Höhe 3 cm. Wie groß ist die Fläche der Raute?', 30, '2 * (10 * 3 // 2)',
                          'Ein Dreieck: 10 · 3 : 2 = 15 cm². Zwei Dreiecke: 30 cm².', 'Wie groß ist eines der beiden Dreiecke?', einheit='cm²',
                          fb=[(15, '10 * 3 // 2', 'nur ein Dreieck gerechnet'), (60, '10 * 6', 'das Rechteck aus den Diagonalen genommen')]))
    U(3, 'transfer', Z('Ein Gartengrundstück ist ein Trapez: die parallelen Seiten sind 20 m und 12 m lang, ihr Abstand ist 9 m. Zwei senkrechte Hilfslinien zerlegen es in ein Rechteck von 12 m · 9 m '
                       'und zwei rechtwinklige Dreiecke. Die beiden Dreiecke haben zusammen die Grundseite 8 m und die Höhe 9 m. Wie groß ist das Grundstück?', 144, '12 * 9 + 8 * 9 // 2',
                       'Rechteck: 12 · 9 = 108 m². Die beiden Dreiecke zusammen sind wie ein Dreieck mit g = 8 m und h = 9 m: 8 · 9 : 2 = 36 m². Zusammen 144 m². Probe mit der Formel: (20 + 12) · 9 : 2 = 144.',
                       'Berechne erst das Rechteck, dann die beiden Dreiecke zusammen.', einheit='m²',
                       fb=[(108, '12 * 9', 'nur das Rechteck gerechnet'), (180, '20 * 9', 'das große Rechteck a · h gerechnet')]))
    U(3, 'parameter', Z('Zwei gleiche Dreiecke mit der Grundseite a cm und der Höhe 6 cm ergänzen sich zu einem Parallelogramm mit 54 cm². Wie groß ist a?', 9, '54 // 6',
                        'Das Parallelogramm hat a · 6 = 54 cm². Also a = 54 : 6 = 9 cm. Jedes Dreieck hat dann 27 cm².', 'Wie lautet die Formel für das Parallelogramm aus den zwei Dreiecken?',
                        fb=[(18, '54 // 3', 'mit der Hälfte der Höhe gerechnet'), (324, '54 * 6', 'malgenommen')]))
    U(3, 'pruefung', L('Ein Parallelogramm hat g = 14 cm und h = 5 cm. a) Fläche des Parallelogramms (cm²). b) Fläche eines Dreiecks mit g = 14 cm und h = 5 cm (cm²). c) Fläche eines Trapezes mit a = 14 cm, c = 6 cm und h = 5 cm (cm²).',
                       'a) □ b) □ c) □', [70, 35, 50], ['14 * 5', '14 * 5 // 2', '(14 + 6) * 5 // 2'],
                       'a) 14 · 5 = 70. b) Das Dreieck ist die Hälfte des Parallelogramms: 35. c) (14 + 6) · 5 : 2 = 50.', 'Rechne die drei Teile einzeln, einen nach dem anderen.', 'Trage a), b) und c) der Reihe nach ein.',
                       fb=[(2, 70, '14 * 5', 'beim Dreieck das Halbieren vergessen'), (3, 70, '14 * 5', 'beim Trapez nur a · h gerechnet')]))
    U(3, 'rueckwaerts', Z('Ein Trapez hat die Fläche 60 cm² und die Summe der parallelen Seiten a + c = 20 cm. Zwei dieser Trapeze ergeben ein Parallelogramm. Wie hoch ist das Trapez?', 6, '2 * 60 // 20',
                          'Zwei Trapeze: 120 cm². Parallelogramm: (a + c) · h = 20 · h = 120. Also h = 6 cm.', 'Welche Fläche hat das Parallelogramm aus zwei Trapezen?', einheit='cm',
                          fb=[(3, '60 // 20', 'die Fläche des Parallelogramms nicht verdoppelt'), (120, '2 * 60', 'die Fläche des Parallelogramms als Höhe genannt')]))
    U(3, 'begruenden', A('Warum zerlegt eine Diagonale ein Parallelogramm in zwei gleich große Dreiecke?', 'Nach einer halben Drehung liegt das eine Dreieck genau auf dem anderen.',
                         [('Die Diagonale halbiert in jedem Parallelogramm alle vier Winkel.', 'Winkelhalbierende mit Diagonale verwechselt'),
                          ('Beide Dreiecke haben immer einen rechten Winkel, deshalb sind sie gleich groß.', 'rechten Winkel in jedem Parallelogramm angenommen'),
                          ('Die Diagonale teilt jede Seite des Parallelogramms in zwei gleich lange Stücke.', 'Diagonale mit Mittellinie verwechselt')],
                         'Ein Parallelogramm ist punktsymmetrisch. Die Drehung um 180° um den Mittelpunkt führt das eine Dreieck in das andere über. Deshalb sind sie gleich groß.', 'Wie bekommst du das eine Dreieck auf das andere?'))
    # ---- Knobel
    aufg.append(('bonus', 3, 'knobel', Z('Ein Trapez hat a = 12 cm, c = 6 cm und h = 4 cm. Die Diagonale zerlegt es in zwei Dreiecke. Um wie viele Quadratzentimeter ist das größere Dreieck größer als das kleinere?', 12, '(12 - 6) * 4 // 2',
                                         'Das Dreieck mit a: 12 · 4 : 2 = 24. Das Dreieck mit c: 6 · 4 : 2 = 12. Unterschied: 12 cm².', 'Berechne beide Dreiecke und bilde die Differenz.', einheit='cm²',
                                         fb=[(36, '24 + 12', 'die beiden Dreiecke addiert'), (6, '12 - 6', 'nur die Seiten subtrahiert')])))
    aufg.append(('bonus', 3, 'knobel', Z('Ein Quadrat hat die Seitenlänge 8 cm. Man verbindet die Mitten der vier Seiten nacheinander. Wie viele Quadratzentimeter hat das Viereck, das dabei entsteht?', 32, '64 - 4 * (4 * 4 // 2)',
                                         'Die vier Ecken sind rechtwinklige Dreiecke, deren beide kurzen Seiten je 4 cm lang sind: je 4 · 4 : 2 = 8 cm². Quadrat 64 − 4 · 8 = 32 cm².',
                                         'Welche Dreiecke bleiben an den Ecken übrig?', einheit='cm²', fb=[(16, '4 * 4', 'nur ein Viertel-Quadrat gerechnet'), (48, '64 - 16', 'nur ein Dreieck-Paar abgezogen')])))
    # ---- Test, Korrektur, Sicherung
    aufg.append(('test', 2, None, A('Ein Trapez hat die parallelen Seiten a = 15 cm und c = 9 cm und die Höhe h = 8 cm. Welche Herleitung seiner Fläche ist richtig?',
                                    'Die Diagonale zerlegt es in zwei Dreiecke, eines mit Grundseite a und Höhe h, eines mit c und h: 15 · 8 : 2 + 9 · 8 : 2.',
                                    [('Die Höhe zerlegt es in zwei Rechtecke, eines mit Grundseite a und Höhe h, eines mit c und h: 15 · 8 : 2 + 9 · 8 : 2.', 'richtige Rechnung, aber Zerlegung in Rechtecke behauptet'),
                                     ('Die Diagonale zerlegt es in zwei Dreiecke, eines mit Grundseite a und Höhe h, eines mit c und h: 15 · 8 + 9 · 8.', 'beide Dreiecke ohne Halbieren gerechnet'),
                                     ('Man ergänzt es zum Rechteck mit a und h und nimmt davon die Hälfte: 15 · 8 : 2.', 'Hälfte des umschließenden Rechtecks genommen')],
                                    'Die Diagonale zerlegt das Trapez in ein Dreieck mit der Grundseite a und der Höhe h und eines mit c und h: 60 + 36 = 96 cm². Zerlegt man in Rechtecke, wäre der Term nicht zu halbieren, und ohne Halbieren oder mit nur einem halben Rechteck passt der Term nicht zur Zerlegung.')))
    aufg.append(('korrektur', 2, None, A('Aus dem Parallelogramm ABCD soll ein Rechteck mit derselben Grundseite AB werden. Welche Hilfslinie brauchst du?', 'Die Höhe von der Ecke D auf die Grundseite AB.',
                                         [('Die Diagonale von der Ecke A zur Ecke C.', 'Zerlegung in zwei Dreiecke statt Rechteck'), ('Die Verlängerung der Seite BC über C hinaus.', 'Seite mit der Höhe verwechselt'),
                                          ('Die Strecke von der Ecke D zur Mitte der Seite BC.', 'Zerlegung in ungleiche Teile')],
                                         'Die Höhe von D schneidet ein Dreieck ab, das auf der anderen Seite wieder passt.', grafik=fig_par(False, True))))
    aufg.append(('korrektur', 2, None, Z('Ein Parallelogramm wird zu einem Rechteck mit 7 cm Länge und 6 cm Breite verwandelt. Wie groß ist die Fläche des Parallelogramms?', 42, '7 * 6', 'Dieselbe Fläche wie das Rechteck: 7 · 6 = 42 cm².', None, einheit='cm²',
                                         fb=[(13, '7 + 6', 'die Seiten addiert')])))
    aufg.append(('korrektur', 2, None, Z('Ein Dreieck hat g = 12 cm und h = 5 cm. Mit einem gleichen, gedrehten Dreieck ergibt es ein Parallelogramm. Wie groß ist das Dreieck?', 30, '12 * 5 // 2', 'Parallelogramm 12 · 5 = 60 cm². Dreieck: die Hälfte, 30 cm².', None, einheit='cm²',
                                         fb=[(60, '12 * 5', 'die Fläche des Parallelogramms genannt')])))
    aufg.append(('sicherung', 2, None, Z('Zwei gleiche Trapeze ergeben ein Parallelogramm mit der Grundseite a + c = 13 cm und der Höhe 4 cm. Welche Fläche hat ein Trapez?', 26, '13 * 4 // 2',
                                         'Parallelogramm: 13 · 4 = 52 cm². Ein Trapez: 26 cm².', None, einheit='cm²', fb=[(52, '13 * 4', 'die Fläche des Parallelogramms genannt')])))
    aufg.append(('sicherung', 2, None, A('Welche Überlegung führt beim Dreieck zur Formel A = g · h : 2?', 'Zwei gleiche Dreiecke ergeben ein Parallelogramm, ein Dreieck ist die Hälfte.',
                                         [('Man verdoppelt die Höhe des Dreiecks, dann entsteht ein Rechteck mit g und 2h.', 'Verdoppeln statt Ergänzen'),
                                          ('Man spiegelt das Dreieck an seiner Höhe, dann entsteht ein Rechteck mit g und h.', 'Spiegeln statt Drehen und Ergänzen'),
                                          ('Man verlängert eine Seite, dann entsteht ein größeres Dreieck mit doppelter Fläche.', 'Verlängern statt Ergänzen')],
                                         'Zwei gleiche Dreiecke ergeben ein Parallelogramm mit g · h. Ein Dreieck ist die Hälfte: g · h : 2.')))
    aufg.append(('sicherung', 2, None, L('Zwei gleiche Dreiecke mit g = 8 cm und h = 7 cm ergeben ein Parallelogramm. Berechne die Fläche des Parallelogramms und die Fläche eines Dreiecks.',
                                         'Parallelogramm: □ cm²; Dreieck: □ cm²', [56, 28], ['8 * 7', '8 * 7 // 2'], 'Parallelogramm 8 · 7 = 56 cm². Dreieck 28 cm².', None, 'Trage erst das Parallelogramm, dann das Dreieck ein.',
                                         fb=[(2, 56, '8 * 7', 'das Halbieren vergessen')])))
    aufg.append(('sicherung', 2, None, Z('Ein Parallelogramm hat die Fläche 63 cm² und die Höhe 7 cm. Wie lang ist seine Grundseite?', 9, '63 // 7', 'Fläche = g · h, also g = 63 : 7 = 9 cm.', None, einheit='cm',
                                         fb=[(441, '63 * 7', 'malgenommen'), (56, '63 - 7', 'subtrahiert')])))
    aufg.append(('sicherung', 2, None, A('Zu welcher Zerlegung passt A = a · h : 2 + c · h : 2 beim Trapez?', 'Die Diagonale zerlegt das Trapez in zwei Dreiecke mit derselben Höhe.',
                                         [('Die Höhe zerlegt das Trapez in zwei Rechtecke mit derselben Grundseite.', 'Rechtecke statt Dreiecke'), ('Die Mittellinie zerlegt das Trapez in zwei Dreiecke mit verschiedener Höhe.', 'Mittellinie mit Diagonale verwechselt'),
                                          ('Die Diagonale zerlegt das Trapez in ein Dreieck und ein Rechteck.', 'Rechteck angenommen')],
                                         'Das Dreieck mit a hat die Fläche a · h : 2, das mit c hat c · h : 2. Beide haben dieselbe Höhe h, den Abstand der parallelen Seiten.', grafik=fig_trapez_diagonale())))
    aufg.append(('sicherung', 2, None, Z('Die Diagonale zerlegt ein Trapez in zwei Dreiecke mit derselben Höhe. Das Dreieck mit der Grundseite a = 11 cm hat die Fläche 22 cm². Welche Fläche hat das Dreieck mit der Grundseite c = 7 cm?', 14, '22 * 7 // 11',
                                         'Aus 11 · h : 2 = 22 folgt h = 4 cm. Das Dreieck mit c: 7 · 4 : 2 = 14 cm².', None, einheit='cm²',
                                         fb=[(22, '22', 'die Fläche des anderen Dreiecks genannt'), (29, '22 + 7', 'Fläche und Grundseite addiert')])))
    return karte, kann, aufg, 'Flächenformeln mit Hilfslinien begründen', 'trapez'


# ================================================================== Einsetzen
NEU = {
    'zahlen.rechengesetze': [karte_zahlenfolge],
    'groessen.proportional': [karte_graph, karte_faktor, karte_verhaeltnis],
    'messen.flaechen_vielecke': [karte_herleiten],
}
QUELLE = {
    'zahlen.rechengesetze': 'Kein Lehrplanpunkt für Zahlenfolgen gefunden (LehrplanPLUS Bayern Gymnasium M5 und Realschule M5 geprüft, siehe inhalte/recherche/lehrplan-2026-12/abgleich.md); Belege sind die Tests: '
                            'inhalte/pruefmaterial/gym/auswertung.md (Zahlenfolgen fortsetzen 8x, Kl. 5) und katalog.md (nur Typ und Niveau, eigene Zahlen und Einkleidung).',
    'groessen.proportional': 'LehrplanPLUS Realschule Bayern, M6 Lernbereich 6 (Funktionale Zusammenhänge, https://www.lehrplanplus.bayern.de/fachlehrplan/realschule/6/mathematik): Zuordnungen grafisch und '
                             'tabellarisch beschreiben, direkte Proportionalität, Proportionalitätsfaktor, Ursprungshalbgerade, Dreisatz und Verhältnisgleichungen (nur als Zusammenfassung des Abrufwerkzeugs gelesen, '
                             'nicht im Wortlaut). Eigene Zahlen, Einkleidungen und Texte.',
    'messen.flaechen_vielecke': 'LehrplanPLUS Gymnasium Bayern, M6 Lernbereich 2 (Flächeninhalte von Parallelogramm, Dreieck und Trapez herleiten und begründen; nur als Zusammenfassung des Abrufwerkzeugs gelesen, '
                                'siehe inhalte/recherche/lehrplan-2026-12/abgleich.md Nr. 13). Eigene Zahlen, Einkleidungen und Texte.',
}
OFFEN = {
    'zahlen.rechengesetze': ['Auftrag schreiber-luecken58 (02.12.): neue Lernkarte zahlenfolge (Zahlenfolgen fortsetzen) am Ende, im Abschnitt „Anwenden“. Kein Lehrplanpunkt gefunden, aber 8x in Tests: '
                             'als Kür (lernziele_vertiefung) für alle Gruppen. Regelarten: gleiche Differenz, gleicher Faktor, gleichmäßig wachsende Differenz; Fibonacci-Folge nur als Knobel.'],
    'groessen.proportional': ['Auftrag schreiber-luecken58 (02.12.): neue Lernkarten graph und faktor nach pruefen, verhaeltnis nach geschickt (RS M6 6.1 bis 6.3; im Gymnasium Kür, MYP Kür). '
                              'Zeichnen von Graphen durch das Kind kann die App nicht abfragen; das Kind liest ab und wählt aus. In der Datenbank liegen graph und faktor im Teil 2 (nach pruefen), verhaeltnis im Teil 1.'],
    'messen.flaechen_vielecke': ['Auftrag schreiber-luecken58 (02.12.): neue Lernkarte herleiten nach trapez (Gym M6 2.1/3 Flächenformeln mit Hilfslinien begründen). Pflicht im Gymnasium, Kür in der Realschule. '
                                 'Begründungen werden als Auswahl des richtigen Satzes abgefragt, nie als freier Text; Prüfregeln gegen Form-Verrat (V-L, V-K, V-E, V-D, V-Z, V-A, V-LL) beachtet.'],
}


def _schluessel(a):
    f = a['f']
    return f['text'].strip() + '|' + json.dumps(a.get('a'), ensure_ascii=False) + '|' + json.dumps(f.get('schablone'), ensure_ascii=False) + '|' + \
        json.dumps(f.get('grafik'), sort_keys=True)


def bauen(thema):
    """Liefert [(karte, kann, aufgaben-Liste fertig, tf_text, nach)] mit geprüften Mengen und Typen."""
    raus = []
    for fn in NEU[thema]:
        karte, kann, roh, tf, nach = fn()
        l = karte['lernziel']
        zaehl = collections.Counter((p, s) for p, s, g, a in roh)
        assert dict(zaehl) == {k: v for k, v in PLAN.items()}, (l, dict(zaehl))
        typen = collections.defaultdict(list)
        vorher = None
        for p, s, g, a in roh:
            if p == 'uebung':
                typen[s].append(g)
                assert g != vorher, f'{l}: zwei Übungen vom Typ {g} hintereinander'
                vorher = g
        assert len(set(typen[1])) >= 2 and len(set(typen[2])) >= 3 and len(set(typen[3])) >= 4, (l, dict(typen))
        fertig = []
        for p, s, g, a in roh:
            b = {'l': l, 't': l, 'p': p, 's': s}
            if g: b['g'] = g
            b.update(a)
            if p in ('uebung', 'bonus'):
                assert b.get('h'), f'{l}: Tipp fehlt ({b["f"]["text"][:40]})'
            else:
                b.pop('h', None)
            fertig.append(b)
        raus.append((karte, kann, fertig, tf, nach))
    return raus


def anhaengen(thema):
    """Abschnitt LUECKEN58 der Generatoren: setzt die Karten ein, hängt die Aufgaben an, schreibt Kann-Sätze und Fehlbilder."""
    pfad = THEMEN / f'{thema}.json'
    roh = pfad.read_text(encoding='utf-8')
    d = json.loads(roh)
    inh = d['inhalt']
    gesehen = {_schluessel(a) for a in d['aufgaben']}
    beispiele = set()
    fb_liste = []
    neu_k = neu_a = 0
    kann_neu = {}
    for karte, kann, aufg, tf, nach in bauen(thema):
        l = karte['lernziel']
        lz = [x['lernziel'] for x in inh['etappen']]
        assert l not in lz, f'{l} gibt es schon in {thema}'
        inh['etappen'].insert(lz.index(nach) + 1, karte)
        ab = [x for x in inh['abschnitte'] if nach in x['lernziele']]
        assert len(ab) == 1, (thema, nach)
        ab[0]['lernziele'].insert(ab[0]['lernziele'].index(nach) + 1, l)
        tfs = inh['teilfaehigkeiten']
        j = next(n for n, t in enumerate(tfs) if nach in t['lernziele'])
        tfs.insert(j + 1, {'k': l, 'text': tf, 'lernziele': [l]})
        inh['bewertung'].setdefault('lernziele_vertiefung', []).append(l)
        beispiele |= {(s['text'] if isinstance(s, dict) else s) for s in karte['schritte']}
        kann_neu[l] = kann
        neu_k += 1
        for a in aufg:
            fb = a.pop('_fb')
            k = _schluessel(a)
            assert k not in gesehen, f'doppelt: {a["f"]["text"][:60]}'
            assert a['f']['text'] not in beispiele, f'gleich dem Beispiel: {a["f"]["text"][:60]}'
            gesehen.add(k)
            i = len(d['aufgaben'])
            d['aufgaben'].append(a)
            neu_a += 1
            if fb:
                fb_liste.append({'schluessel': f'T:{thema}#{i}', 'thema': thema, 'lernkarte': l, 'pool': a['p'], 'stufe': a['s'], 'typ': a.get('g'),
                                 'antwortform': a['y'], 'frage': a['f']['text'], 'fehlbilder': fb})
    inh.setdefault('quellen', {})[QUELLE_SCHLUESSEL] = QUELLE[thema]
    d.setdefault('offen', []).extend(OFFEN[thema])
    pfad.write_text(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if roh.endswith('\n') else ''), encoding='utf-8')
    kp = KANN / f'{thema}.json'
    kr = kp.read_text(encoding='utf-8')
    kd = json.loads(kr)
    for l, s in kann_neu.items(): kd['etappen'].setdefault(l, s)
    kp.write_text(json.dumps(kd, ensure_ascii=False, indent=1) + ('\n' if kr.endswith('\n') else ''), encoding='utf-8')
    alt = json.loads(FEHLBILDER.read_text(encoding='utf-8')) if FEHLBILDER.exists() else {}
    eintraege = [e for e in alt.get('aufgaben', []) if e['thema'] != thema] + fb_liste
    eintraege.sort(key=lambda e: (e['thema'], int(e['schluessel'].split('#')[1])))
    aus = {'stand': '2026-12-02', 'auftrag': 'schreiber-luecken58',
           'hinweis': 'Typische falsche Antworten der neuen Aufgaben (Lernkarten zahlenfolge in zahlen.rechengesetze; graph, faktor, verhaeltnis in groessen.proportional; herleiten in messen.flaechen_vielecke). '
                      'Erzeugt von inhalte/generatoren/_luecken58.py, nicht von Hand ändern. Schlüssel wie im Aufgaben-Register (T:<thema>#<Index in aufgaben>). '
                      'zahl/luecken: antwort und Rechnung c (beim Bauen nachgerechnet); luecken: Nummer der Lücke (nur die erste falsche Lücke ist erkennbar); '
                      'auswahl: index der falschen Option. fehlbild = Kennung aus inhalte/mathe-profi/regeln-uebersicht/kennungen.json nur, wenn der Katalog genau '
                      'diesen Fehler beschreibt, sonst null (hier immer null). In die Datenbank kommen sie über tools/luecken58_sql.py.',
           'aufgaben': eintraege}
    FEHLBILDER.write_text(json.dumps(aus, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'  LUECKEN58 {thema}: {neu_k} neue Lernkarten, {neu_a} neue Aufgaben, {sum(len(e["fehlbilder"]) for e in fb_liste)} Fehlbilder')


def blind(ziel):
    """Blindlösungs-Datei: je Thema alle Lernkarten und die neuen Aufgaben OHNE Lösung, Tipp, Lösungsweg, Fehlbilder."""
    raus, soll = [], []
    nr = 0
    for thema in NEU:
        d = json.loads((THEMEN / f'{thema}.json').read_text(encoding='utf-8'))
        neue = {k['lernziel'] for k, *_ in bauen(thema)}
        karten = []
        for e in d['inhalt']['etappen']:
            karten.append({'lernziel': e['lernziel'], 'titel': e['titel'], 'einstieg': e.get('einstieg'), 'regel': e['regel'],
                           'schritte': [s['text'] if isinstance(s, dict) else s for s in e['schritte']], 'fehler': e['fehler'], 'woerter': e.get('woerter', [])})
        aufg = []
        for i, a in enumerate(d['aufgaben']):
            if a['l'] not in neue: continue
            nr += 1
            k = f'L58-{nr:03d}'
            frage = {x: a['f'][x] for x in ('text', 'schablone', 'hinweis', 'grafik') if x in a['f']}
            aufg.append({'kennung': k, 'etappe': a['l'], 'rolle': a['p'], 'stufe': a['s'], 'antwortform': a['y'], 'frage': frage, 'optionen': a.get('a')})
            soll.append({'kennung': k, 'schluessel': f'T:{thema}#{i}', 'o': a['o'], 'w': a['w']})
        raus.append({'thema': thema, 'klasse': d['klasse'], 'lernkarte_etappen_in_reihenfolge': karten, 'aufgaben': aufg})
    Path(ziel).parent.mkdir(parents=True, exist_ok=True)
    Path(ziel).write_text(json.dumps(raus, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    return soll


if __name__ == '__main__':
    if len(sys.argv) >= 3 and sys.argv[1] == '--blind':
        s = blind(sys.argv[2])
        if len(sys.argv) >= 4:
            Path(sys.argv[3]).write_text(json.dumps(s, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
        print(f'{len(s)} Aufgaben in {sys.argv[2]}')
    else:
        for t in NEU: bauen(t)
        print('Bau geprüft (nichts geschrieben).')
