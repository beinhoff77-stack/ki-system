"""Einmaliges Änderungsskript (Runde vtest-3, nach Blindlauf alt2): schließt zweite Lesarten, ersetzt Stoff außerhalb der Lernkarten, macht Tests anspruchsvoller."""
import re
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent


def lesen(n):
    return (HIER / n).read_text(encoding="utf-8")


def schreiben(n, s):
    (HIER / n).write_text(s, encoding="utf-8")


def ers(datei, alt, neu, anz=1):
    s = lesen(datei)
    n = s.count(alt)
    if n != anz:
        sys.exit(f"{datei}: {n}x gefunden statt {anz}x: {alt[:70]}")
    schreiben(datei, s.replace(alt, neu))


def blk(datei, anker, neu):
    s = lesen(datei)
    z = s.split("\n")
    treffer = [i for i, l in enumerate(z) if anker in l]
    if not treffer:
        sys.exit(f"{datei}: Anker nicht gefunden: {anker[:70]}")
    i = treffer[0]
    a = i
    while not z[a].startswith("B."):
        a -= 1
    e = i + 1
    while e < len(z) and not (z[e].startswith("B.") or z[e].startswith("#")):
        e += 1
    while z[e - 1].strip() == "":
        e -= 1
    # alle Treffer müssen im selben Block liegen
    assert all(a <= t < e for t in treffer), (anker, treffer, a, e)
    z[a:e] = neu.strip("\n").split("\n")
    schreiben(datei, "\n".join(z))


def idee(n, text):
    s = lesen("ideen.py")
    m = re.search(rf"^{n:03d} .*$", s, re.M)
    assert m, n
    schreiben("ideen.py", s[:m.start()] + f"{n:03d} {text}" + s[m.end():])


W = "e_winkel.py"
D = "e_darstellen.py"
G = "e_grundbegriffe.py"
K = "e_kennwerte.py"
V = "e_volumen.py"

# ---- daten.darstellen
blk(D, "Ein Würfel wird 100-mal geworfen. Am Ende soll", '''
B.zahl("relative_haeufigkeit", "test", 3, "parameter", None,
       "Bei 80 Würfen fiel die Sechs 10-mal. Wie viele Sechsen wären es bei 200 Würfen, wenn die relative Häufigkeit der Sechs gleich bliebe?",
       25, "10 : 80 · 200",
       [(10, "10", "die Sechsen unverändert übernommen"),
        (120, "200 − 80", "den Unterschied der Würfe als Sechsen angegeben"),
        (20, "200 : 10", "die Zahl der Würfe durch die Sechsen geteilt")],
       "Die relative Häufigkeit ist 10 : 80 = 0,125 = 12,5 %. Bei 200 Würfen sind 12,5 % davon 0,125 · 200 = 25 Sechsen.")
''')
ers(D, "Jonas sagt: „In der 6b ist Fußball beliebter, denn dort wählen mehr Kinder Fußball.“ Stimmt das?",
    "Jonas sagt: „In der 6b wählen mehr Kinder Fußball, also ist Fußball dort bei einem größeren Teil der Klasse beliebt.“ Stimmt das?")
ers(D, "denn die Sechs hat die Wahrscheinlichkeit 1/6.", "denn bei einem Würfel fällt die Sechs in einem von sechs Fällen.")
ers(D, "relative Häufigkeit und Wahrscheinlichkeit gleichgesetzt: Bei 120 Würfen", "die relative Häufigkeit mit dem Anteil 1/6 gleichgesetzt, der nur im Durchschnitt zu erwarten ist: Bei 120 Würfen")
ers(D, "In einem Säulendiagramm, dessen Achse bei 0 beginnt, ist", "In einem Säulendiagramm mit einem einzigen Maßstab, dessen Achse bei 0 beginnt, ist")
blk(D, "Auf der Achse eines Säulendiagramms stehen", '''
B.zahl("irrefuehrend", "korrektur", 2, "darstellung", None,
       "Ein Diagramm zeigt statt Säulen Geldsäcke. Der Sack für 2 Millionen Euro ist doppelt so hoch und doppelt so breit gezeichnet wie der Sack für 1 Million Euro. Wie viel Mal so groß ist die gezeichnete Fläche des größeren Sacks?",
       4, "2 · 2",
       [(2, "2", "nur die Höhe beachtet"),
        (3, "2 + 1", "die Zahlen addiert statt die beiden Faktoren zu multiplizieren"),
        (8, "2 · 2 · 2", "wie bei einem Volumen mit drei Faktoren gerechnet")],
       "Höhe und Breite werden beide verdoppelt, die Fläche wird also 2 · 2 = 4-mal so groß. Gezeigt wird aber nur das Doppelte an Geld. Bilder statt Säulen täuschen den Eindruck.")
''')
ers(D, "(von 200 auf 220 Mitglieder). Welche Aussage stimmt?", "(von 200 auf 220 Mitglieder). Welcher Verein hat, in Personen gezählt, mehr neue Mitglieder dazubekommen? Welche Aussage stimmt?")
ers(D, r"Zeile 2: Der Anteil ist also um 10 % gestiegen.", r"Zeile 2: Der Anteil ist also um 10 % seines alten Werts gestiegen.")
ers(D, "um wie viel Prozent ist der Anteil wirklich gestiegen?", "um wie viel Prozent seines alten Werts ist der Anteil wirklich gestiegen?")
ers(D, "Um wie viel Prozent sind die Verkäufe im ganzen Jahr gestiegen?", "Um wie viel Prozent ihres Anfangswerts (40 Stück) sind die Verkäufe im ganzen Jahr gestiegen?")
idee(29, "parameter|gleiche relative Häufigkeit bei mehr Würfen")
idee(44, "pruefen|Bilder statt Säulen: Fläche wächst quadratisch")

# ---- funktionen.grundbegriffe
ers(G, "(als Zahl von 1 bis 12). Welche Aussage über die Wertemenge W stimmt?", "(als Zahl von 1 bis 12). Zur Wertemenge W zählen nur Zahlen, die wirklich herauskommen. Welche Aussage über W stimmt?")
ers(G, "W hat höchstens 12 verschiedene Werte", "W hat 12 oder weniger verschiedene Werte")
ers(G, "W hat mindestens 12 verschiedene Werte", "W hat 12 oder mehr verschiedene Werte")
ers(G, "W hat höchstens 5 verschiedene Werte, denn jede", "W hat 5 oder weniger verschiedene Werte, denn jede")
ers(G, "W hat mindestens 6 verschiedene Werte", "W hat 6 oder mehr verschiedene Werte")
ers(G, "W hat höchstens 3 verschiedene Werte", "W hat 3 oder weniger verschiedene Werte")
ers(G, r"Zeile 3: Also hat W fünf verschiedene Werte.", r"Zeile 3: Also sind die fünf aufgeschriebenen Werte alle verschieden und W hat fünf Zahlen.")
blk(G, "6/(x − 4) + 1/(x + 2)", '''
B.luecken("mengen", "sicherung", 3, "transfer", "anwenden",
          "Gegeben ist f(x) = 6/(x − 4) + 1/(x − 1). Für welche zwei Zahlen darf man x nicht einsetzen? Gib die kleinere zuerst an.",
          "□ und □", [1, 4], ["1", "4"],
          [(1, -1, "0 − 1", "das Vorzeichen gedreht: −1 statt 1"),
           (2, -4, "0 − 4", "das Vorzeichen gedreht: −4 statt 4")],
          "Unten darf keine 0 stehen. Aus x − 4 = 0 folgt x = 4, aus x − 1 = 0 folgt x = 1. Diese beiden Zahlen darf man nicht einsetzen.")
''')
blk(G, "Ein Taxi kostet t(x) = 3 + 2x Euro für x Kilometer. Eine Fahrt kostete", '''
B.zahl("stelle", "test", 3, "umkehr", "umkehren",
       "Für f(x) = 3x − 5 ist der Funktionswert an einer Stelle a um 6 größer als der Funktionswert an der Stelle 4. Wie heißt a?",
       6, "(3 · 4 − 5 + 6 + 5) : 3",
       [(10, "4 + 6", "die 6 zur Stelle 4 addiert statt zum Funktionswert"),
        (13, "3 · 4 − 5 + 6", "den gesuchten Funktionswert 13 als Stelle angegeben"),
        (7, "3 · 4 − 5", "den Funktionswert f(4) als Stelle angegeben")],
       "f(4) = 3 · 4 − 5 = 7. An der Stelle a soll der Funktionswert 7 + 6 = 13 sein: 3a − 5 = 13, also 3a = 18 und a = 6.")
''')
ers(G, "Um wie viel ist a größer als b? Du kannst", "Wie groß ist der Unterschied a − b? Du kannst")
ers(G, "V(t) = 8 + 2 · t", "f(t) = 8 + 2 · t")
ers(G, "V(30) = 8 + 2 · 30", "f(30) = 8 + 2 · 30")
ers(G, "mit V(t) = 30", "mit f(t) = 30")
ers(G, "I(t)", "f(t)", anz=lesen(G).count("I(t)"))
blk(G, "Für f(x) = 4 − 3x gilt", '''
B.luecken("stelle", "sicherung", 3, "umkehr", "umkehren",
          "Für f(x) = 2x − 10 gilt f(a) = 4 und f(b) = −6. Bestimme a und b.",
          "a = □, b = □", [7, 2], ["(4 + 10) : 2", "(−6 + 10) : 2"],
          [(1, -3, "(4 − 10) : 2", "die 10 abgezogen statt addiert"),
           (2, -8, "(−6 − 10) : 2", "die 10 abgezogen statt addiert"),
           (1, 14, "4 + 10", "nur 10 addiert und nicht durch 2 geteilt")],
          "Aus 2a − 10 = 4 folgt 2a = 14, also a = 7. Aus 2b − 10 = −6 folgt 2b = 4, also b = 2. Kontrolle: 2 · 7 − 10 = 4 und 2 · 2 − 10 = −6.")
''')
blk(G, "Auf dem Graphen einer Funktion f liegen die Punkte (0 | 8)", '''
B.zahl("graph_lesen", "test", 3, "umkehr", "umkehren",
       "Auf dem Graphen einer Funktion f liegen die Punkte (0 | 9), (1 | 6), (2 | 4), (3 | 3), (4 | 4), (5 | 6) und (6 | 9). Für wie viele dieser sieben Stellen ist f(x) kleiner als f(1)?",
       3, "7 − 4",
       [(5, "7 − 2", "auch die Stellen mit f(x) = 6 mitgezählt"),
        (4, "7 − 3", "die Stelle x = 1 selbst mitgezählt"),
        (1, "7 − 6", "nur den kleinsten Wert gezählt")],
       "f(1) = 6. Kleiner als 6 sind f(2) = 4, f(3) = 3 und f(4) = 4. Das sind 3 Stellen. Die Stellen 0 und 6 (Wert 9) und die Stellen 1 und 5 (Wert 6) zählen nicht.")
''')
blk(G, "Die Punkte (0 | 3), (2 | 7) und (6 | 15)", '''
B.zahl("graph_lesen", "korrektur", 2, "transfer", "anwenden",
       "Auf dem Graphen von f liegen die Punkte (−2 | 4), (−1 | 1), (0 | 0), (1 | 1) und (2 | 4). Für wie viele der Stellen −2, −1, 0, 1 und 2 ist f(x) größer als f(0)?",
       4, "5 − 1",
       [(5, "5", "auch die Stelle 0 selbst mitgezählt"),
        (2, "5 − 3", "nur die Stellen mit dem größten y-Wert gezählt"),
        (1, "5 − 4", "nur die Stelle 0 gezählt")],
       "f(0) = 0. Bei allen anderen vier Stellen ist der y-Wert größer als 0: 4, 1, 1 und 4. Das sind 4 Stellen.")
''')
ers(G, "Um wie viel ist f(10) größer als g(10)?", "Wie groß ist der Unterschied f(10) − g(10)?")
ers(G, "wird f(x) größer, wenn x größer wird, denn 3 ist eine große Zahl.", "steigt der Funktionswert, wenn x größer wird, denn 3 ist eine große Zahl.")
blk(G, "Der Graph von f(x) = 5 − 2x soll durch fünf Punkte", '''
B.auswahl("punkt_graph", "test", 3, "begruenden", None,
          "Welche der folgenden Funktionen hat die beiden Punkte P(2 | 6) und Q(3 | 9) auf ihrem Graphen?",
          ["f(x) = 3x, denn f(2) = 6 und f(3) = 9.",
           "g(x) = x + 4, denn g(2) = 6 und g(3) = 9.",
           "h(x) = 2x + 2, denn h(2) = 6 und h(3) = 9.",
           "k(x) = 4x − 2, denn k(2) = 6 und k(3) = 9."],
          0,
          {1: "nur P geprüft: g(3) = 7, nicht 9",
           2: "nur P geprüft: h(3) = 8, nicht 9",
           3: "nur P geprüft: k(3) = 10, nicht 9"},
          "Man setzt beide Stellen ein. Bei f(x) = 3x gilt f(2) = 6 und f(3) = 9. Bei g, h und k passt nur P: g(3) = 7, h(3) = 8, k(3) = 10.")
''')
blk(G, "Eine Jahreskarte im Schwimmbad", '''
B.zahl("sachzusammenhang", "test", 3, "transfer", "anwenden",
       "Tarif A kostet 5 € Grundgebühr und 2 € je GB. Tarif B kostet 11 € Grundgebühr und 1 € je GB. Mia braucht 8 GB. Um wie viel Euro ist der billigere Tarif billiger?",
       2, "(5 + 2 · 8) − (11 + 1 · 8)",
       [(6, "11 − 5", "nur die Grundgebühren verglichen"),
        (8, "2 · 8 − 1 · 8", "nur die Kosten je GB verglichen"),
        (-2, "(11 + 1 · 8) − (5 + 2 · 8)", "den Unterschied falsch herum gebildet")],
       "Tarif A: 5 + 2 · 8 = 21 €. Tarif B: 11 + 1 · 8 = 19 €. Tarif B ist billiger, und zwar um 21 − 19 = 2 €.", einheit="€")
''')
idee(69, "mengen_deuten|Definitionslücken zweier Nenner")
idee(71, "umkehr|Funktionswert 6 größer als bei x = 4, gesuchte Stelle")
idee(75, "umkehr|zwei Stellen zu gegebenen Werten bei 2x − 10")
idee(78, "groessenvergleich|Stellen mit f(x) kleiner als f(1), aus Punkten gelesen")
idee(80, "zusammenhang|Stellen mit f(x) größer als f(0), aus Punkten gelesen")
idee(85, "pruefen|welche Funktion enthält beide Punkte")
idee(92, "transfer|zwei Handytarife bei 8 GB vergleichen")

# ---- daten.kennwerte
ers(K, "Fünf Zahlen werden jeweils verdreifacht und danach um 4 verkleinert.", "Jede von fünf Zahlen wird erst mit 3 multipliziert und dann um 4 verringert.")
ers(K, "denn (50 + 60) : 6 ist etwa 18,3 und das liegt über fünf Hunden.", "denn (50 + 60) : 6 ist etwa 18,3 und das ist mehr als der bisherige Mittelwert von 10 kg.")
blk(K, "Ein Kind legt jede Woche gleich viel mehr", '''
B.zahl("mittelwert", "sicherung", 3, "transfer", "anwenden",
       "Vier Kinder haben im Mittel 9 € gespart. Ein fünftes Kind kommt dazu, jetzt haben alle fünf im Mittel 10 € gespart. Wie viel Euro hat das fünfte Kind gespart?",
       14, "5 · 10 − 4 · 9",
       [(10, "10", "den neuen Mittelwert als Betrag des fünften Kindes angegeben"),
        (1, "10 − 9", "den Unterschied der Mittelwerte angegeben"),
        (19, "9 + 10", "die beiden Mittelwerte addiert")],
       "Vorher: 4 · 9 = 36 € zusammen. Jetzt: 5 · 10 = 50 € zusammen. Das fünfte Kind hat 50 − 36 = 14 € gespart.", einheit="€")
''')
blk(K, "In einer Klasse mit 24 Kindern haben die Mädchen", '''
B.zahl("mittel_rueckwaerts", "test", 3, "umkehr", "umkehren",
       "Fünf Kinder schreiben einen Test. Das beste Kind hat 20 Punkte. Ohne das beste Kind ist der Mittelwert der übrigen vier 10 Punkte, ohne das schlechteste Kind ist der Mittelwert der übrigen vier 13 Punkte. Wie viele Punkte hat das schlechteste Kind?",
       8, "(4 · 10 + 20) − 4 · 13",
       [(3, "13 − 10", "den Unterschied der beiden Mittelwerte angegeben"),
        (12, "(4 · 10 + 20) : 5", "den Mittelwert aller fünf Kinder angegeben"),
        (52, "4 · 13", "die Summe der vier besten Kinder angegeben")],
       "Alle fünf zusammen: 4 · 10 + 20 = 60 Punkte. Die vier besten zusammen: 4 · 13 = 52 Punkte. Das schlechteste Kind hat 60 − 52 = 8 Punkte.", einheit="Punkte")
''')
ers(K, "Welche Aussage über diese vier Zahlen stimmt auf jeden Fall?", "Welche Aussage über diese vier Zahlen stimmt auf jeden Fall? („Mindestens eine“ heißt: eine oder mehrere. „Höchstens zwei“ heißt: zwei oder weniger.)")
ers(K, "Welche Aussage über den Mittelwert der übrigen vier Zahlen stimmt auf jeden Fall?", "Welche Aussage über den Mittelwert der übrigen vier Zahlen stimmt auf jeden Fall? („Höchstens 12“ heißt: 12 oder weniger. „Mindestens 1 unter 12“ heißt: 1 oder mehr unter 12.)")
ers(K, "Summe der Abweichungen: □, Mittelwert: □", "Summe der Abstände: □, Mittelwert: □")
ers(K, "die Zahlen selbst addiert statt ihrer Abweichungen", "die Zahlen selbst addiert statt ihrer Abstände")
idee(55, "umkehr|Mittelwert nach einem weiteren Kind, Betrag des neuen Kindes")
idee(57, "umkehr|Punkte des schlechtesten Kindes aus zwei Mittelwerten")

# ---- messen.volumen
blk(V, "Bei einem Quader wird die Länge um 50 % vergrößert", '''
B.zahl("quader", "test", 3, "parameter", None,
       "Bei einem Quader wird die Länge verdoppelt, die Breite verdreifacht und die Höhe halbiert. Das Volumen wird dadurch wie viel Mal so groß?",
       3, "2 · 3 · 0,5",
       [(5.5, "2 + 3 + 0,5", "die Faktoren addiert statt multipliziert"),
        (6, "2 · 3", "die Halbierung der Höhe vergessen"),
        (12, "2 · 3 · 2", "die Höhe verdoppelt statt halbiert")],
       "Jede Kante ändert das Volumen mit ihrem Faktor: 2 · 3 · 0,5 = 3. Das Volumen wird 3-mal so groß.")
''')
blk(V, "Die drei Kanten eines Quaders verhalten sich wie 1 : 2 : 3", '''
B.zahl("quader", "korrektur", 2, "transfer", "anwenden",
       "Wie viele Würfel mit 2 cm Kante passen genau in einen Quader, der 6 cm lang, 4 cm breit und 8 cm hoch ist?",
       24, "6 · 4 · 8 : 8",
       [(192, "6 · 4 · 8", "das Volumen in cm³ als Zahl der Würfel angegeben"),
        (96, "6 · 4 · 8 : 2", "durch die Kante 2 cm statt durch das Würfelvolumen 8 cm³ geteilt"),
        (18, "6 + 4 + 8", "die Kanten addiert")],
       "Der Quader hat 6 · 4 · 8 = 192 cm³. Ein Würfel mit 2 cm Kante hat 2 · 2 · 2 = 8 cm³. Es passen 192 : 8 = 24 Würfel. Probe: 3 · 2 · 4 = 24.")
''')
blk(V, "Ein Papierstapel ist 21 cm lang", '''
B.zahl("quader", "korrektur", 2, "transfer", "anwenden",
       "Ein Quader ist 4 cm lang, 5 cm breit und 6 cm hoch. Er wird 2 cm höher. Wie viele Würfel mit 1 cm Kante passen danach mehr hinein?",
       40, "4 · 5 · 2",
       [(160, "4 · 5 · 8", "das neue Volumen statt des Unterschieds angegeben"),
        (8, "4 · 2", "nur mit einer Kante und der Höhenzunahme gerechnet"),
        (2, "2", "die Höhenzunahme als Zahl der Würfel angegeben")],
       "Die neue Schicht ist 4 cm lang, 5 cm breit und 2 cm hoch: 4 · 5 · 2 = 40 cm³. Es passen 40 Würfel mehr hinein.")
''')
ers(V, "Ein Quader ist 2 m lang, 30 cm breit und 50 cm hoch. Welche", "Ein Quader ist 2 m lang, 30 cm breit und 50 cm hoch (1 m = 10 dm, 1 dm = 10 cm). Welche")
blk(V, "Aus lauter gleichen Quadern mit den Kanten", '''
B.zahl("quader", "sicherung", 3, "transfer", "anwenden",
       "Ein Quader besteht aus lauter gleichen Würfeln, die jeweils 8 cm³ Volumen haben. Er hat 3 Schichten, in jeder Schicht liegen 4 Reihen mit je 5 Würfeln. Wie groß ist das Volumen des Quaders in cm³?",
       480, "3 · 4 · 5 · 8",
       [(60, "3 · 4 · 5", "die Zahl der Würfel als Volumen angegeben"),
        (12, "3 + 4 + 5", "die Zahlen addiert statt multipliziert"),
        (96, "(3 + 4 + 5) · 8", "die Zahlen addiert und mit 8 malgenommen")],
       "Je Schicht 4 · 5 = 20 Würfel, bei 3 Schichten 60 Würfel. Jeder Würfel hat 8 cm³: 60 · 8 = 480 cm³.", einheit="cm³")
''')
blk(V, "Ein Quader ist 10 cm lang und hat das Volumen 270 cm³", '''
B.zahl("rueckwaerts", "test", 3, "umkehr", "umkehren",
       "Ein Aquarium hat innen eine Grundfläche von 8 dm mal 5 dm und enthält 48 Liter Wasser. Wie viele Liter müssen noch hinein, damit das Wasser 4 dm hoch steht?",
       112, "8 · 5 · 4 − 48",
       [(160, "8 · 5 · 4", "das schon vorhandene Wasser nicht abgezogen"),
        (208, "8 · 5 · 4 + 48", "das vorhandene Wasser addiert statt abgezogen"),
        (2.8, "4 − 48 : 40", "die fehlende Höhe in dm statt der fehlenden Liter angegeben")],
       "Bei 4 dm Höhe passen 8 · 5 · 4 = 160 dm³ = 160 Liter hinein. Schon drin sind 48 Liter. Es fehlen 160 − 48 = 112 Liter.", einheit="l")
''')
blk(V, "Kantenlängen, die alle ganze Zahlen in cm sind", '''
B.auswahl("rueckwaerts", "sicherung", 2, "rueckwaerts", None,
          "Die Quader A und B sind gleich hoch. Das Volumen von A ist doppelt so groß wie das Volumen von B. Welche Aussage über die Grundflächen stimmt?",
          ["Die Grundfläche von A ist doppelt so groß, denn Grundfläche = Volumen : Höhe und die Höhe ist gleich.",
           "Die Grundflächen sind gleich groß, denn die Höhe ist bei beiden Quadern gleich und nur die Höhe zählt.",
           "Die Grundfläche von A ist halb so groß, denn A hat das größere Volumen und braucht weniger Platz am Boden.",
           "Das lässt sich nicht sagen, denn man kennt weder die Länge noch die Breite der beiden Quader."],
          0,
          {1: "übersehen, dass bei gleicher Höhe das Volumen von der Grundfläche abhängt",
           2: "größeres Volumen mit kleinerer Grundfläche verwechselt",
           3: "nicht erkannt, dass man nur Volumen und Höhe braucht"},
          "Rückwärts gilt: Grundfläche = Volumen : Höhe. Bei gleicher Höhe hat der Quader mit dem doppelten Volumen auch die doppelte Grundfläche. Beispiel: B hat 20 cm³, A hat 40 cm³, beide 5 cm hoch: 4 cm² gegen 8 cm².")
''')
blk(V, "Ein Quader hat das Volumen 180 cm³. Bei gleicher", '''
B.luecken("rueckwaerts", "sicherung", 3, "parameter", None,
          "Ein Quader hat die Grundfläche 12 cm² und das Volumen 84 cm³. Wie hoch ist er, und welches Volumen hätte er bei halb so großer Höhe und gleicher Grundfläche?",
          "Höhe □ cm, Volumen □ cm³", [7, 42], ["84 : 12", "84 : 12 : 2 · 12"],
          [(1, 72, "84 − 12", "das Volumen minus die Grundfläche gerechnet"),
           (2, 84, "84", "das Volumen nicht verändert"),
           (2, 168, "84 · 2", "das Volumen verdoppelt statt halbiert")],
          "Höhe = Volumen : Grundfläche = 84 : 12 = 7 cm. Bei halber Höhe 3,5 cm ist das Volumen 12 · 3,5 = 42 cm³, also halb so groß.")
''')
ers(V, "In der Länge liegen 3 Würfel, in der Breite 2 Würfel.", "Die Länge besteht aus 3 Würfeln, die Breite aus 2 Würfeln.")
ers(V, "Wie viele Päckchen passen höchstens hinein?", "Wie viele Päckchen passen hinein? Es zählen nur ganze Päckchen.")
ers(V, "viele m³ hat das Zimmer richtig?", "viele m³ hat das Zimmer richtig? (1 m = 100 cm)")
ers(V, "mit gleichmäßigem Zufluss gefüllt. Nach 2 Stunden steht das Wasser", "mit gleichmäßigem Zufluss gefüllt, das Wasser steigt in jeder Stunde gleich viel. Nach 2 Stunden steht das Wasser")
idee(1, "was_waere_wenn|Kanten verdoppelt, verdreifacht, halbiert: Faktor für das Volumen")
idee(2, "zusammenhang|Würfel mit 2 cm Kante in einem Quader")
idee(3, "transfer|Quader wird höher: zusätzliche Einheitswürfel")
idee(6, "transfer|Würfel mit 8 cm³ in Schichten und Reihen")
idee(15, "umkehr|Wasser nachfüllen bis 4 dm Höhe")
idee(19, "was_waere_wenn|gleiche Höhe, doppeltes Volumen: Grundfläche")
idee(20, "was_waere_wenn|halbe Höhe bei gleicher Grundfläche")
print("alt3: ok")
