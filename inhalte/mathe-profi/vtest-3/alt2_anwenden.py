"""Einmaliges Änderungsskript (Runde vtest-3, nach Blindlauf alt): ersetzt/kürzt Aufgaben in e_winkel.py, e_darstellen.py,
e_grundbegriffe.py und passt ideen.py an. Aufruf einmal: python3 -I alt2_anwenden.py. Ersetzte Blöcke behalten Lernziel und Pool,
damit die Kennungen stabil bleiben."""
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

# =============================== geometrie.winkel ===============================
blk(W, "Mia behauptet: „Wenn einer der vier Winkel 90° groß ist", '''
B.zahl("kreuzung", "test", 3, "rueckwaerts", None,
       "Zwei Geraden schneiden sich. Einer der vier Winkel ist um 30° größer als sein Nachbarwinkel. Wie groß ist der kleinste der vier Winkel?",
       75, "(180 − 30) : 2",
       [(105, "(180 + 30) : 2", "den größeren Winkel statt des kleineren angegeben"),
        (150, "180 − 30", "den Unterschied nur von 180° abgezogen und nicht halbiert"),
        (90, "180 : 2", "den Unterschied von 30° nicht beachtet")],
       "Ein Winkel und sein Nachbarwinkel ergeben zusammen 180°. Ohne den Unterschied von 30° wären beide gleich groß: (180° − 30°) : 2 = 75° ist der kleinere. Der größere ist 75° + 30° = 105°. Die beiden übrigen Winkel liegen gegenüber und sind ebenso groß. Der kleinste Winkel ist 75°.", einheit="°")
''')
blk(W, "Drei verschiedene Geraden gehen durch denselben Punkt S", '''
B.zahl("kreuzung", "korrektur", 2, "transfer", "anwenden",
       "Zwei Geraden schneiden sich. Einer der vier Winkel ist 100° groß. Wie viele der vier Winkel sind kleiner als 90°?",
       2, "4 − 2",
       [(3, "4 − 1", "den gegenüberliegenden 100°-Winkel vergessen"),
        (1, "4 − 3", "nur einen der beiden Nachbarwinkel gezählt"),
        (4, "4", "angenommen, alle vier Winkel seien kleiner als 90°")],
       "Der gegenüberliegende Winkel ist ebenfalls 100°. Die beiden Nachbarwinkel sind je 180° − 100° = 80°. Also sind 2 Winkel kleiner als 90° und 2 Winkel größer als 90°.")
''')
ers(W, "Zeile 4: Probe: 60° + 100°", "Zeile 4: Nachrechnen: 60° + 100°")
ers(W, "Mindestens einer der Winkel ist spitz, denn die vier Winkel ergeben zusammen 360°.",
    "Mindestens einer der Winkel ist kleiner als 90°, denn die vier Winkel ergeben zusammen 360°.")
ers(W, "Bei zwei senkrechten Geraden gibt es keinen spitzen Winkel und Nachbarwinkel sind gleich groß.",
    "Bilden die Geraden einen rechten Winkel, so ist kein Winkel kleiner als 90° und Nachbarwinkel sind gleich groß.")
blk(W, "Die Geraden g und h stehen senkrecht aufeinander", '''
B.zahl("kreuzung", "sicherung", 3, "transfer", "anwenden",
       "Zwei Geraden schneiden sich in S. Zwei gegenüberliegende Winkel sind zusammen 140° groß. Wie groß ist einer der beiden anderen Winkel?",
       110, "180 − 140 : 2",
       [(70, "140 : 2", "einen der beiden gegebenen Winkel angegeben"),
        (40, "180 − 140", "die Summe der beiden gegebenen Winkel von 180° abgezogen"),
        (220, "360 − 140", "die Summe der beiden anderen Winkel angegeben")],
       "Gegenüberliegende Winkel sind gleich groß, jeder der beiden ist also 140° : 2 = 70°. Der Nachbarwinkel ergänzt 70° zu 180°: 180° − 70° = 110°. Kontrolle: 70° + 110° + 70° + 110° = 360°.", einheit="°")
''')
blk(W, "Eine Uhr geht jede Stunde 10 Minuten vor", '''
B.zahl("uhr", "test", 3, "transfer", "anwenden",
       "Wie groß ist um 4:30 Uhr der kleinere Winkel zwischen den beiden Zeigern? (Der Stundenzeiger wandert gleichmäßig weiter.)",
       45, "6 · 30 − (4 · 30 + 30 · 0,5)",
       [(60, "6 · 30 − 4 · 30", "den Stundenzeiger auf der 4 stehen lassen, obwohl er um 4:30 Uhr schon weitergewandert ist"),
        (75, "6 · 30 − (4 · 30 − 30 · 0,5)", "die Wanderung des Stundenzeigers abgezogen statt addiert"),
        (135, "4 · 30 + 30 · 0,5", "den Winkel des Stundenzeigers statt des Winkels zwischen den Zeigern angegeben")],
       "Minutenzeiger: 30 Minuten sind 30 · 6° = 180°. Stundenzeiger: 4 · 30° = 120°, dazu in 30 Minuten noch 30 · 0,5° = 15°, also 135°. Der Winkel zwischen den Zeigern ist 180° − 135° = 45°.", einheit="°")
''')
blk(W, "Mia sagt: „Um 9:00 Uhr und um 3:00 Uhr bilden", '''
B.auswahl("uhr", "korrektur", 2, "begruenden", None,
          "Um 3:00 Uhr bilden die Zeiger einen Winkel von 90°. Welche Aussage über 3:15 Uhr stimmt?",
          ["Der kleinere Winkel ist 15°, denn der Minutenzeiger hat sich um 15 Minuten gedreht.",
           "Der kleinere Winkel ist 7,5°, denn der Stundenzeiger ist schon weitergewandert.",
           "Der kleinere Winkel ist 0°, denn beide Zeiger zeigen genau auf die 3.",
           "Der kleinere Winkel ist 90°, denn der Stundenzeiger bleibt bis 4:00 Uhr auf der 3."],
          1,
          {0: "die Minutenzahl 15 als Winkel angegeben",
           2: "den Stundenzeiger auf der 3 stehen lassen",
           3: "übersehen, dass sich der Minutenzeiger weiterbewegt hat"},
          "Um 3:15 Uhr steht der Minutenzeiger bei 15 · 6° = 90°. Der Stundenzeiger steht bei 3 · 30° + 15 · 0,5° = 97,5°. Der kleinere Winkel zwischen den Zeigern ist 97,5° − 90° = 7,5°.")
''')
blk(W, "zu den vollen Stunden (1:00 Uhr bis 12:00 Uhr) stimmt?", '''
B.auswahl("uhr", "sicherung", 3, "begruenden", None,
          "Welche Aussage über den kleineren Winkel zwischen den Zeigern zu einer vollen Stunde (1:00 Uhr bis 12:00 Uhr) stimmt?",
          ["Er ist durch 30 teilbar, denn der Minutenzeiger steht auf der 12 und der Stundenzeiger auf einer Zahl.",
           "Er ist bei jeder vollen Stunde stumpf, also größer als 90°, denn die Zeiger stehen weit auseinander.",
           "Zu jeder vollen Stunde gibt es eine andere volle Stunde mit demselben Winkel, denn 5:00 Uhr und 7:00 Uhr haben beide 150°.",
           "Er ist bei jeder vollen Stunde kleiner als 180°, denn der größere Winkel wird nicht mitgezählt."],
          0,
          {1: "3:00 Uhr ist ein Gegenbeispiel: Dort beträgt der Winkel 90°",
           2: "6:00 Uhr (180°) und 12:00 Uhr (0°) haben keine andere Stunde mit demselben Winkel",
           3: "6:00 Uhr ist ein Gegenbeispiel: Dort beträgt der kleinere Winkel genau 180°"},
          "Zu einer vollen Stunde steht der Minutenzeiger auf der 12, der Stundenzeiger auf einer Zahl: Der Winkel ist 0°, 30°, 60°, … oder 180°, also durch 30 teilbar. Gegenbeispiele für die anderen Aussagen: 3:00 Uhr (90°), 6:00 Uhr (180°, keine zweite Stunde).")
''')
blk(W, "Ein rechter Winkel wird durch drei Strahlen in vier Teile geteilt", '''
B.zahl("figuren", "test", 3, "transfer", "anwenden",
       "Ein rechter Winkel wird in drei Teilwinkel geteilt. Der zweite Teilwinkel ist doppelt so groß wie der erste, der dritte dreimal so groß wie der erste. Wie groß ist der dritte Teilwinkel?",
       45, "90 : 6 · 3",
       [(30, "90 : 3", "in drei gleich große Teile geteilt"),
        (15, "90 : 6", "den ersten Teilwinkel angegeben"),
        (75, "90 − 90 : 6", "vom rechten Winkel nur den ersten Teilwinkel abgezogen")],
       "Der erste Teilwinkel sei ein Stück, dann ist der zweite 2 Stücke und der dritte 3 Stücke groß. Zusammen sind es 1 + 2 + 3 = 6 Stücke, und sie ergeben 90°. Ein Stück ist 90° : 6 = 15°, der dritte Teilwinkel 3 · 15° = 45°.", einheit="°")
''')
blk(W, "Eine kreisförmige Torte", '''
B.zahl("figuren", "korrektur", 2, "umkehr", "umkehren",
       "Eine runde Torte wird vom Mittelpunkt aus in gleich große Stücke geteilt. Jedes Stück hat am Mittelpunkt einen Winkel von 20°. Wie viele Stücke sind es?",
       18, "360 : 20",
       [(17, "360 : 20 − 1", "ein Stück zu wenig gezählt"),
        (9, "360 : 20 : 2", "die Zahl der Stücke halbiert"),
        (72, "360 : 5", "mit 5° statt mit 20° gerechnet")],
       "Rund um den Mittelpunkt liegt ein Vollwinkel von 360°. Jedes Stück hat 20°, also gibt es 360 : 20 = 18 Stücke.")
''')
blk(W, "Von einem Quadrat liegt nur die Ecke A auf der Geraden g", '''
B.auswahl("figuren", "sicherung", 3, "begruenden", None,
          "Ein gestreckter Winkel wird in drei Winkel geteilt, die nebeneinander liegen: α, ein rechter Winkel und β. Welche Aussage stimmt immer?",
          ["α und β ergeben zusammen 90°, denn alle drei Winkel ergeben zusammen 180°.",
           "α und β sind gleich groß, denn sie liegen links und rechts vom rechten Winkel.",
           "α und β ergeben zusammen 180°, denn sie liegen an derselben Geraden.",
           "α ist größer als β, denn α wird zuerst genannt."],
          0,
          {1: "α und β für gleich groß gehalten: Bei α = 30° ist β = 60°",
           2: "den rechten Winkel vergessen: α + 90° + β = 180°",
           3: "die Reihenfolge der Namen mit der Größe verwechselt: Es kann auch α = 30° und β = 60° sein"},
          "Die drei Winkel liegen nebeneinander und füllen den gestreckten Winkel aus: α + 90° + β = 180°, also α + β = 90°. Die einzelnen Winkel können verschieden sein, zum Beispiel 30° und 60°.")
''')
ers(W, "Ein rechter Winkel wird lückenlos in drei Teilwinkel zerlegt (jeder Teilwinkel ist größer als 0°). Welche Aussage gilt für jede solche Zerlegung?",
    "Ein rechter Winkel wird in drei Teilwinkel geteilt, die nebeneinander liegen (jeder Teilwinkel ist größer als 0°). Welche Aussage gilt für jede solche Teilung?")
ers(W, "Die drei Teilwinkel sind paarweise verschieden groß.", "Keine zwei der Teilwinkel sind gleich groß.")
blk(W, "Zwei gleich große Quadrate haben die Ecke A gemeinsam", '''
B.zahl("figuren", "sicherung", 3, "transfer", "anwenden",
       "Von der Ecke A eines Rechtecks ABCD geht eine Linie ins Innere und teilt den rechten Winkel an A in zwei Teile. Der Teil an der Seite [AB] ist um 20° größer als der Teil an der Seite [AD]. Wie groß ist der Teil an [AB]?",
       55, "(90 + 20) : 2",
       [(35, "(90 − 20) : 2", "den kleineren Teil angegeben"),
        (70, "90 − 20", "den Unterschied nur von 90° abgezogen und nicht halbiert"),
        (45, "90 : 2", "den Unterschied von 20° nicht beachtet")],
       "Beide Teile ergeben zusammen 90°. Ohne den Unterschied von 20° wären sie gleich groß: (90° − 20°) : 2 = 35° ist der kleinere Teil, der größere ist 35° + 20° = 55°.", einheit="°")
''')
ers(W, "Nebenwinkel", "Nachbarwinkel", anz=lesen(W).count("Nebenwinkel"))
blk(W, "Ein Winkel sieht deutlich stumpf aus", '''
B.auswahl("verstehen", "korrektur", 2, "begruenden", None,
          "Mia sagt: „Ein Winkel von 135° ist überstumpf, denn er ist größer als 90°.“ Welche Antwort stimmt?",
          ["Mia hat recht, denn jeder Winkel über 90° ist überstumpf, also auch 135°.",
           "Mia hat nicht recht, denn 135° liegt zwischen 90° und 180°, ist also stumpf.",
           "Mia hat nicht recht, denn 135° ist größer als 90° und damit ein gestreckter Winkel.",
           "Mia hat nicht recht, denn überstumpf heißt kleiner als 90° und 135° ist größer."],
          1,
          {0: "die Winkelarten nur an 90° getrennt: Überstumpf beginnt erst bei 180°",
           2: "den stumpfen Winkel mit dem gestreckten Winkel (180°) verwechselt",
           3: "überstumpf mit spitz verwechselt"},
          "Ein stumpfer Winkel liegt zwischen 90° und 180°, ein überstumpfer ist größer als 180°. Der Winkel 135° ist also stumpf.")
''')
ers(W, "Ein spitzer und ein stumpfer Winkel liegen nebeneinander.",
    "Ein spitzer Winkel (kleiner als 90°) und ein stumpfer Winkel (zwischen 90° und 180°) liegen nebeneinander.")
blk(W, "Mia ordnet fünf Winkel nach ihrer Art", '''
B.zahl("verstehen", "korrektur", 2, "transfer", None,
       "Fünf Winkel sind 35°, 90°, 110°, 180° und 250° groß. Wie viele davon sind stumpfe Winkel?",
       1, "5 − 4",
       [(2, "5 − 3", "den gestreckten Winkel 180° zu den stumpfen Winkeln gezählt"),
        (3, "5 − 2", "auch den rechten Winkel 90° mitgezählt"),
        (4, "5 − 1", "alle Winkel ab 90° als stumpf gezählt")],
       "Stumpf ist ein Winkel zwischen 90° und 180°. 35° ist spitz, 90° ist ein rechter Winkel, 180° ist ein gestreckter Winkel und 250° ist überstumpf. Nur 110° ist stumpf.")
''')
idee(99, "ansetzen|Winkel um 30° größer als sein Nachbarwinkel, kleinster Winkel")
idee(100, "zusammenhang|vier Winkel, wie viele sind kleiner als 90° bei einem 100°-Winkel")
idee(104, "transfer|zwei gegenüberliegende Winkel zusammen 140°, Nachbarwinkel")
idee(106, "transfer|Winkel um 4:30 Uhr, Stundenzeiger wandert weiter")
idee(109, "pruefen|Winkel um 3:15 Uhr gegen 3:00 Uhr")
idee(110, "immer_nie|Winkel zu den vollen Stunden")
idee(113, "zusammenhang|rechter Winkel in drei Teile im Verhältnis 1 : 2 : 3")
idee(115, "umkehr|Torte: Zahl der Stücke aus dem Winkel je Stück")
idee(117, "begruenden|gestreckter Winkel in α, 90° und β geteilt")
idee(119, "transfer|rechter Winkel in zwei Teile, Unterschied 20°")
idee(121, "begruenden|135° ist stumpf, nicht überstumpf")
idee(123, "pruefen|Winkelarten zuordnen: wie viele stumpfe Winkel")

# =============================== daten.darstellen ===============================
blk(D, "Bei 50 Würfen eines Würfels fiel die Sechs 10-mal.", '''
B.zahl("relative_haeufigkeit", "test", 3, "parameter", None,
       "Ein Würfel wird 100-mal geworfen. Am Ende soll die relative Häufigkeit der Sechs genau 25 % betragen. Bisher sind 10 Sechsen gefallen. Wie viele Sechsen müssen noch fallen?",
       15, "0,25 · 100 − 10",
       [(25, "0,25 · 100", "die Sechsen insgesamt angegeben, die schon gefallenen 10 nicht abgezogen"),
        (35, "25 + 10", "die schon gefallenen Sechsen zu 25 addiert statt abgezogen"),
        (2.5, "25 : 10", "25 durch die schon gefallenen 10 geteilt")],
       "Bei 100 Würfen sind 25 % genau 25 Sechsen. Davon sind schon 10 gefallen, also müssen noch 25 − 10 = 15 Sechsen fallen.")
''')
ers(D, "kann bei jeder Versuchsreihe jeden Wert zwischen 0 % und 100 % haben", "kann bei jeder Zahl von Würfen jeden Wert zwischen 0 % und 100 % haben")
blk(D, "In der Klasse 6a wählen 8 von 25 Kindern", '''
B.auswahl("relative_haeufigkeit", "sicherung", 3, "begruenden", None,
          "In der Klasse 6a wählen 8 von 25 Kindern Fußball, in der 6b 9 von 30 Kindern. Jonas sagt: „In der 6b ist Fußball beliebter, denn dort wählen mehr Kinder Fußball.“ Stimmt das?",
          ["Ja, denn in der 6b wählen mit 9 mehr Kinder Fußball als mit 8 in der 6a.",
           "Nein, denn 8 von 25 und 9 von 30 sind derselbe Anteil, nämlich 30 %.",
           "Das lässt sich nicht sagen, denn die beiden Klassen haben verschieden viele Kinder.",
           "Nein, denn 8 : 25 ergibt 32 % und 9 : 30 ergibt 30 %."],
          3,
          {0: "nur die Anzahlen verglichen",
           1: "8 von 25 und 9 von 30 für denselben Anteil gehalten",
           2: "übersehen, dass man Anteile vergleichen kann"},
          "Wegen der verschiedenen Klassengrößen vergleicht man Anteile: 8 : 25 = 0,32 = 32 % und 9 : 30 = 0,30 = 30 %. In der 6a ist Fußball beliebter.")
''')
blk(D, "Ein Würfel wird 120-mal geworfen. Welche Aussage", '''
B.auswahl("relative_haeufigkeit", "sicherung", 3, "begruenden", None,
          "Ein Würfel wird 120-mal geworfen. Welche Aussage über die relative Häufigkeit der Sechs stimmt auf jeden Fall?",
          ["Sie liegt im Bereich von 0 % bis 100 %, denn es können nicht mehr Sechsen fallen, als Würfe gemacht werden.",
           "Sie beträgt genau 1/6, denn die Sechs hat die Wahrscheinlichkeit 1/6.",
           "Sie ist größer als 0, denn die Sechs steht auf dem Würfel.",
           "Sie ist kleiner als die relative Häufigkeit der Eins, denn die Sechs ist die größte Zahl."],
          0,
          {1: "relative Häufigkeit und Wahrscheinlichkeit gleichgesetzt: Bei 120 Würfen sind 20 Sechsen möglich, aber nicht sicher",
           2: "übersehen, dass bei 120 Würfen auch keine Sechs fallen kann",
           3: "die Augenzahl mit der Häufigkeit verwechselt"},
          "Bei 120 Würfen fallen k Sechsen mit k von 0 bis 120. Die relative Häufigkeit k : 120 liegt also im Bereich von 0 % bis 100 %. Dass sie genau 1/6 beträgt (20 Sechsen), ist möglich, aber nicht sicher; auch 0 Sechsen sind möglich.")
''')
blk(D, "wird mit einem anderen Maßstab neu gezeichnet", '''
B.zahl("saeulendiagramm", "test", 3, "parameter", None,
       "In einem Säulendiagramm (Achse beginnt bei 0) ist die Säule für 18 Kinder 6 cm hoch. Das Diagramm wird mit einem anderen Maßstab neu gezeichnet, nun ist diese Säule 9 cm hoch. Wie hoch wird dann die Säule für 30 Kinder (in cm)?",
       15, "30 : (18 : 9)",
       [(10, "30 : (18 : 6)", "mit dem alten Maßstab gerechnet"),
        (5, "30 : 6", "durch die alte Säulenhöhe statt durch die Kinderzahl je cm geteilt"),
        (21, "9 + (30 − 18)", "den Unterschied der Kinderzahlen als cm zur neuen Höhe addiert")],
       "Im neuen Diagramm ist die Säule für 18 Kinder 9 cm hoch, also steht 1 cm für 18 : 9 = 2 Kinder. Die Säule für 30 Kinder ist 30 : 2 = 15 cm hoch.", einheit="cm")
''')
ers(D, "Eine gestapelte Säule", "Eine Säule")
blk(D, "Die Hochachse beginnt bei 4 700", '''
B.zahl("irrefuehrend", "test", 3, "darstellung", None,
       "Ein Säulendiagramm zeigt die Besucher eines Museums. Die Achse beginnt bei 4 600, 1 cm steht für 100 Besucher. Die Säule für Mai ist 4 cm hoch, die für Juni 6 cm. Um wie viel Prozent sind es im Juni wirklich mehr als im Mai?",
       4, "(6 − 4) · 100 : (4600 + 4 · 100) · 100",
       [(50, "(6 − 4) : 4 · 100", "die Säulenhöhen verglichen und den Achsenbeginn ignoriert"),
        (2, "6 − 4", "den Höhenunterschied von 2 cm als Prozentzahl angegeben"),
        (200, "(6 − 4) · 100", "die Zunahme von 200 Besuchern als Prozentzahl angegeben")],
       "Die Achse beginnt nicht bei 0. Im Mai kamen 4 600 + 4 · 100 = 5 000 Besucher, im Juni 4 600 + 6 · 100 = 5 200. Der Unterschied ist 200 Besucher, das sind 200 : 5 000 = 4 % mehr. Die Säulen sehen aus, als hätte sich die Zahl um die Hälfte erhöht.", einheit="%")
''')
blk(D, "Auf einer Hochachse stehen die Marken", '''
B.zahl("irrefuehrend", "korrektur", 2, "darstellung", None,
       "Auf der Achse eines Säulendiagramms stehen von unten nach oben im gleichen Abstand die Zahlen 0, 10, 20, 40, 80 und 160. Eine Säule reicht bis zur 80, eine andere bis zur 20. Wie viel Mal so groß ist der Wert der ersten Säule wie der Wert der zweiten?",
       4, "80 : 20",
       [(2, "4 : 2", "die Nummern der Striche (vierter und zweiter) statt der Zahlen verglichen"),
        (60, "80 − 20", "den Unterschied der Werte statt ihr Verhältnis angegeben"),
        (8, "160 : 20", "die oberste Zahl der Achse statt der 80 genommen")],
       "Die Zahlen auf der Achse wachsen nicht gleichmäßig, obwohl die Striche gleiche Abstände haben. Der Wert der ersten Säule ist 80, der der zweiten 20: 80 : 20 = 4. Die Säulen sind aber nur 4 und 2 Striche hoch, sie täuschen also nur das Doppelte vor.")
''')
ers(D, "Zwei Vereine werben mit ihrem Zuwachs.", "Zwei Vereine werben mit ihren neuen Mitgliedern.")
ers(D, r"Zeile 1: Das sind 10 Prozentpunkte mehr.\nZeile 2: Der Anteil ist also um 10 % gestiegen.\nZeile 3: Der Verein darf werben: „Nur 10 % mehr Fußballer.“\nZeile 4: Eine Zunahme von 10 Prozentpunkten ist immer eine Zunahme um 10 %. ",
    r"Zeile 1: Der Anteil ist um 10 gestiegen, denn 30 − 20 = 10.\nZeile 2: Der Anteil ist also um 10 % gestiegen.\nZeile 3: Der Verein darf werben: „Nur 10 % mehr Fußballer.“\nZeile 4: Das klingt nach wenig. ")
ers(D, "Prozentpunkte mit Prozent verwechselt", "den Unterschied 10 als Prozentzahl angegeben")
ers(D, "Zeile 2 ist falsch: 10 Prozentpunkte sind eine Zunahme von 10 : 20 = 0,5, also um 50 %.", "Zeile 2 ist falsch: Der Anteil steigt um 10 von 20, das ist 10 : 20 = 0,5, also um 50 %.")
ers(D, "als Zuwachs angegeben", "als Zunahme angegeben")
blk(D, "Eine Zeitung zeigt nur die letzten drei Monate", '''
B.zahl("irrefuehrend", "sicherung", 2, "darstellung", None,
       "Eine Zeitung zeigt nur die letzten drei Monate: Dort steigen die Verkäufe von 60 auf 66 Stück. Im ganzen Jahr stiegen sie von 40 auf 66 Stück. Um wie viel Prozent sind die Verkäufe im ganzen Jahr gestiegen?",
       65, "26 : 40 · 100",
       [(10, "6 : 60 · 100", "nur den Anstieg im gezeigten Ausschnitt angegeben"),
        (26, "66 − 40", "den Anstieg von 26 Stück als Prozentzahl angegeben"),
        (6, "66 − 60", "den Anstieg von 6 Stück im Ausschnitt als Prozentzahl angegeben")],
       "Im ganzen Jahr: 26 : 40 = 0,65 = 65 % Anstieg. Im Ausschnitt: 6 : 60 = 10 %. Der Ausschnitt lässt den Anstieg viel kleiner wirken, als er im ganzen Jahr war.", einheit="%")
''')
blk(D, "Zwei Diagramme zeigen denselben Verkauf von 40 auf 60 Stück", '''
B.auswahl("irrefuehrend", "sicherung", 3, "begruenden", None,
          "Zwei Säulendiagramme zeigen denselben Verkauf von 40 auf 60 Stück. In A steht 1 cm für 10 Stück, in B steht 1 cm für 50 Stück. Welche Aussage ist richtig?",
          ["In A sieht der Anstieg größer aus, die Zahlen sind aber dieselben, denn nur der Maßstab ist anders.",
           "In B ist der Anstieg stärker, denn dort steht 1 cm für mehr Stück.",
           "In A ist der Verkauf stärker gestiegen, denn der Anstieg ist dort 2 cm hoch und in B nur 0,4 cm.",
           "Eines der beiden Diagramme ist falsch, denn die Säulen sind verschieden hoch."],
          0,
          {1: "den größeren Maßstab als stärkeren Anstieg gedeutet",
           2: "den Unterschied der Zeichnungen als Unterschied der Verkäufe gelesen",
           3: "nicht erkannt, dass nur der Maßstab verschieden ist"},
          "Der Verkauf steigt von 40 auf 60, das sind 20 mehr, also 20 : 40 = 50 %. In A sind die Säulen 4 cm und 6 cm hoch, in B 0,8 cm und 1,2 cm. Der Maßstab ändert den Eindruck, nicht die Daten.")
''')
ers(D, "Hochachse", "Achse", anz=lesen(D).count("Hochachse"))
idee(34, "immer_nie|Aussage über jede Versuchsreihe: Wert liegt von 0 % bis 100 %")
idee(36, "was_waere_wenn|anderer Maßstab: neue Höhe einer Säule")
idee(43, "darstellung|abgeschnittene Achse, Höhen in Besucher übersetzen, wahre Änderung in Prozent")
idee(44, "pruefen|Strich auf der Achse gegen Zahl an der Achse")
idee(47, "groessenvergleich|Ausschnitt des Jahres täuscht: Anstieg im ganzen Jahr in Prozent")
idee(49, "zwei_wege|dieselben Daten, zwei Maßstäbe")

# =============================== funktionen.grundbegriffe ===============================
ers(G, "Element von D", "Zahl aus D", anz=lesen(G).count("Element von D"))
ers(G, "Elemente von D", "Zahlen in D", anz=lesen(G).count("Elemente von D"))
ers(G, "nur 1 Element", "nur 1 Wert")
ers(G, "Elemente", "verschiedene Werte", anz=lesen(G).count("Elemente"))
blk(G, "4/(2x − 6) + 1/x", '''
B.luecken("mengen", "sicherung", 3, "transfer", "anwenden",
          "Gegeben ist f(x) = 6/(x − 4) + 1/(x + 2). Für welche zwei Zahlen darf man x nicht einsetzen? Gib die kleinere zuerst an.",
          "□ und □", [-2, 4], ["0 − 2", "4"],
          [(1, 2, "2", "das Vorzeichen bei x + 2 nicht gedreht"),
           (2, -4, "0 − 4", "das Vorzeichen bei x − 4 gedreht")],
          "Unten darf keine 0 stehen. Aus x − 4 = 0 folgt x = 4, aus x + 2 = 0 folgt x = −2. Diese beiden Zahlen darf man nicht einsetzen.")
''')
blk(G, "Für f(x) = x² − 6x gilt f(4)", '''
B.zahl("stelle", "test", 3, "umkehr", "umkehren",
       "Ein Taxi kostet t(x) = 3 + 2x Euro für x Kilometer. Eine Fahrt kostete 8 Euro weniger als eine Fahrt über 10 Kilometer. Wie viele Kilometer war sie lang?",
       6, "(3 + 2 · 10 − 8 − 3) : 2",
       [(2, "10 − 8", "die 8 Euro als Kilometer abgezogen"),
        (4, "8 : 2", "den Preisunterschied durch 2 geteilt und als Strecke genommen"),
        (7.5, "(3 + 2 · 10 − 8) : 2", "den Grundpreis von 3 Euro nicht abgezogen")],
       "Die Fahrt über 10 km kostet t(10) = 3 + 2 · 10 = 23 €. Die gesuchte Fahrt kostet 23 − 8 = 15 €. Aus 3 + 2x = 15 folgt 2x = 12 und x = 6.", einheit="km")
''')
ers(G, "Für f(x) = 2x − 6 (D = ℚ) gilt f(a) = 8", "Für f(x) = 2x − 6 gilt f(a) = 8")
ers(G, r"Zeile 2: Der gesuchte Funktionswert 36 ist doppelt so groß wie 18.\nZeile 3: Also ist auch die gesuchte Stelle doppelt so groß wie 4, das ist x = 8.",
    r"Zeile 2: Es ist 36 = 2 · 18.\nZeile 3: Weil 36 doppelt so groß ist wie 18, ist auch die gesuchte Stelle doppelt so groß wie 4: x = 8.")
ers(G, "Welcher Ansatz führt zur Lösung?", "Welcher Weg führt zur Lösung?")
blk(G, "20 : (x − 1)", '''
B.luecken("stelle", "sicherung", 3, "umkehr", "umkehren",
          "Für f(x) = 4 − 3x gilt f(a) = 13 und f(b) = −8. Bestimme a und b.",
          "a = □, b = □", [-3, 4], ["(4 − 13) : 3", "(4 + 8) : 3"],
          [(1, 3, "(13 − 4) : 3", "das Vorzeichen vertauscht: 4 − 3a = 13 ergibt a = −3, nicht 3"),
           (2, -4, "(−8 − 4) : 3", "das Vorzeichen bei b vertauscht"),
           (1, 9, "13 − 4", "nur 4 von 13 abgezogen und nicht durch 3 geteilt")],
          "Aus 4 − 3a = 13 folgt −3a = 9, also a = −3. Aus 4 − 3b = −8 folgt −3b = −12, also b = 4. Kontrolle: 4 − 3 · (−3) = 13 und 4 − 3 · 4 = −8.")
''')
blk(G, "Für f(x) = −2x² mit D = ℚ soll", '''
B.auswahl("stelle", "sicherung", 2, "begruenden", None,
          "Für f(x) = 2x + 1 darf man nur die Zahlen 0, 1, 2 und 3 einsetzen (D = {0; 1; 2; 3}). Gibt es ein x mit f(x) = 8? Welche Antwort stimmt?",
          ["Ja, x = 3,5, denn 2 · 3,5 + 1 = 8.",
           "Nein, denn 2x + 1 = 8 ergibt x = 3,5 und die Zahl 3,5 darf man nicht einsetzen.",
           "Ja, x = 4, denn 2 · 4 + 1 = 9 und das liegt nahe bei 8.",
           "Ja, x = 8, denn man setzt das Ergebnis 8 für x ein."],
          1,
          {0: "übersehen, dass 3,5 nicht zur Definitionsmenge gehört",
           2: "einen Näherungswert als Lösung gelten lassen: 9 ist nicht 8",
           3: "das Ergebnis für x eingesetzt: f(8) = 17"},
          "Aus 2x + 1 = 8 folgt 2x = 7, also x = 3,5. Diese Zahl gehört nicht zu D, man darf sie nicht einsetzen. Mit den erlaubten Zahlen kommt 1, 3, 5 oder 7 heraus, nie 8.")
''')
blk(G, "Die Gerade g geht durch den Punkt P(2 | 5)", '''
B.luecken("graph_lesen", "test", 3, "umkehr", "umkehren",
          "Auf dem Graphen einer Funktion f liegen die Punkte (0 | 8), (1 | 5), (2 | 3), (3 | 5) und (4 | 8). Für welche zwei Stellen ist f(x) um 2 größer als f(2)? Gib die kleinere zuerst an.",
          "x = □ und x = □", [1, 3], ["5 − 4", "5 − 2"],
          [(1, 2, "2", "die Stelle 2 selbst genannt: Dort ist f(2) = 3, gesucht ist aber der Wert 5"),
           (2, 4, "4", "beim Wert 8 statt beim Wert 5 abgelesen")],
          "f(2) = 3, also sucht man die Stellen mit f(x) = 3 + 2 = 5. Im Graphen liegen (1 | 5) und (3 | 5). Also x = 1 und x = 3.")
''')
ers(G, "Eine lineare Funktion hat die Wertetabelle: x = 1, 3, 5, 7 und y = 5, 1, −3, −7. Welchen Funktionswert hat sie an der Stelle x = 0?",
    "Eine Funktion hat diese Wertetabelle: x = 1, 3, 5, 7 und y = 5, 1, −3, −7. Bei gleichen x-Schritten ändert sich y immer um gleich viel. Welchen Funktionswert hat sie an der Stelle x = 0?")
blk(G, "Die Gerade geht durch P(0 | 4) und Q(2 | 0)", '''
B.zahl("graph_lesen", "korrektur", 2, "transfer", "anwenden",
       "Die Punkte (0 | 3), (2 | 7) und (6 | 15) liegen auf einer geraden Linie, die der Graph einer Funktion ist. Welchen y-Wert hat der Punkt dieser Linie mit x = 4?",
       11, "7 + 4",
       [(9, "7 + 2", "die Änderung von y für einen Schritt in x statt für zwei Schritte addiert"),
        (13, "15 − 2", "vom y-Wert bei x = 6 nur 2 statt 4 abgezogen"),
        (14, "7 + 7", "den y-Wert des Punktes (2 | 7) verdoppelt")],
       "Von x = 0 bis x = 2 steigt y um 4, also um 2 je Schritt in x. Von x = 2 bis x = 4 sind es zwei Schritte: y = 7 + 2 · 2 = 11. Kontrolle: von x = 4 bis x = 6 steigt y um 4 auf 15.")
''')
blk(G, "Gegeben sind f(x) = 2x + 1 und g(x) = 2x − 3", '''
B.zahl("graph_lesen", "korrektur", 2, "darstellung", None,
       "Zwei Funktionen haben diese Wertetabellen. f: x = 0, 1, 2, 3 und y = 1, 3, 5, 7. g: x = 0, 1, 2, 3 und y = −3, −1, 1, 3. Die y-Werte ändern sich bei beiden gleichmäßig weiter. Um wie viel ist f(10) größer als g(10)?",
       4, "(1 + 2 · 10) − (−3 + 2 · 10)",
       [(-4, "(−3 + 2 · 10) − (1 + 2 · 10)", "g(10) minus f(10) gerechnet"),
        (2, "1 − (−1)", "f(0) mit g(1) verglichen, also verschiedene Stellen"),
        (21, "1 + 2 · 10", "nur f(10) angegeben")],
       "Beide y-Werte steigen je Schritt in x um 2. Also ist f(10) = 1 + 2 · 10 = 21 und g(10) = −3 + 2 · 10 = 17. Der Unterschied ist 21 − 17 = 4, genauso groß wie bei x = 0.")
''')
blk(G, "y = 1, 3, 9, 27. Welche Aussage stimmt?", '''
B.auswahl("graph_lesen", "sicherung", 3, "begruenden", None,
          "Eine Funktion hat die Wertetabelle x = 0, 1, 2, 3 und y = 1, 3, 9, 27. Welche Aussage stimmt?",
          ["Die Punkte liegen auf einer geraden Linie, denn y wird mit wachsendem x immer größer.",
           "Die Punkte liegen nicht auf einer geraden Linie, denn y wächst bei gleichen x-Schritten um 2, um 6, um 18.",
           "Die Punkte liegen auf der Linie y = 2x + 1, denn die Punkte (0 | 1) und (1 | 3) liegen darauf.",
           "Die Punkte liegen auf einer geraden Linie, denn alle y-Werte sind positiv."],
          1,
          {0: "Größerwerden mit gleichmäßigem Größerwerden verwechselt: Auch Punkte mit wachsendem y müssen nicht auf einer geraden Linie liegen",
           2: "nur zwei Punkte geprüft: Für x = 2 gibt y = 2x + 1 den Wert 5, in der Tabelle steht 9",
           3: "positive y-Werte sagen nichts über gleichmäßiges Wachsen"},
          "Auf einer geraden Linie wächst y bei gleichen Schritten in x immer um gleich viel. Hier sind die Änderungen 2, 6 und 18, also liegen die Punkte nicht auf einer geraden Linie.")
''')
blk(G, "Welche Aussage über die Schnittpunkte", '''
B.auswahl("graph_lesen", "sicherung", 2, "darstellung", None,
          "Wo trifft der Graph von f(x) = 2x − 4 die y-Achse und wo die x-Achse?",
          ["Der Graph trifft die y-Achse bei −4 und die x-Achse bei 2, denn f(0) = −4 und 2x − 4 = 0 ergibt x = 2.",
           "Der Graph trifft die y-Achse bei 2 und die x-Achse bei −4, denn die Zahlen des Terms gehören in dieser Reihenfolge zu den Achsen.",
           "Der Graph trifft beide Achsen bei −4, denn die Zahl −4 gilt für die x-Achse genauso.",
           "Der Graph trifft die y-Achse bei 4 und die x-Achse bei 2, denn beim Ablesen ändert man das Vorzeichen."],
          0,
          {1: "die Zahlen 2 und −4 den Achsen vertauscht: Die y-Achse wird bei x = 0 getroffen, also bei f(0) = −4",
           2: "geglaubt, die Zahl −4 gelte für beide Achsen",
           3: "bei der y-Achse das Vorzeichen geändert"},
          "Die y-Achse wird bei x = 0 getroffen: f(0) = −4. Die x-Achse wird bei y = 0 getroffen: 2x − 4 = 0, also x = 2. Die 2 vor dem x ist weder ein y-Wert noch eine Stelle auf der x-Achse.")
''')
blk(G, "Jonas sagt: „Der Graph von f(x) = −3x + 1", '''
B.auswahl("graph_lesen", "sicherung", 3, "begruenden", None,
          "Jonas sagt: „Bei f(x) = −3x + 1 wird f(x) größer, wenn x größer wird, denn 3 ist eine große Zahl.“ Welche Antwort stimmt?",
          ["Jonas hat recht, denn je größer die Zahl vor x ist, desto größer werden die Funktionswerte.",
           "Jonas hat recht, denn die +1 am Ende macht jeden Funktionswert größer.",
           "Jonas hat nicht recht, denn f(0) = 1, f(1) = −2 und f(2) = −5: Die Funktionswerte werden kleiner.",
           "Jonas hat nicht recht, denn die Funktionswerte bleiben gleich, weil −3 kleiner als 0 ist."],
          2,
          {0: "die Zahl vor x ohne ihr Vorzeichen betrachtet",
           1: "die +1 am Ende für die Richtung der Änderung gehalten",
           3: "aus dem negativen Vorzeichen geschlossen, dass sich nichts ändert"},
          "Man setzt Zahlen ein: f(0) = 1, f(1) = −3 + 1 = −2, f(2) = −6 + 1 = −5. Die Funktionswerte werden kleiner, der Graph fällt von links nach rechts. Das liegt an der −3: Das Minuszeichen kehrt die Richtung um.")
''')
blk(G, "b · x² − 5", '''
B.zahl("punkt_graph", "test", 3, "transfer", None,
       "Der Graph von f(x) = 5 − 2x soll durch fünf Punkte laufen: A(3 | −1), B(−2 | 9), C(0 | 5), D(−1 | 3) und E(4 | −3). Wie viele dieser fünf Punkte liegen wirklich auf dem Graphen?",
       4, "5 − 1",
       [(5, "5", "alle fünf Punkte als zutreffend angenommen"),
        (3, "5 − 2", "bei zwei Punkten falsch gerechnet"),
        (1, "5 − 4", "gezählt, wie viele Punkte nicht auf dem Graphen liegen")],
       "Man setzt x ein: f(3) = −1 stimmt, f(−2) = 5 + 4 = 9 stimmt, f(0) = 5 stimmt, f(−1) = 5 + 2 = 7 passt nicht zu 3, f(4) = 5 − 8 = −3 stimmt. Vier Punkte liegen auf dem Graphen, nur D nicht.")
''')
blk(G, "Der Punkt P(a | b) liegt auf dem Graphen von f(x) = 2x + 1", '''
B.auswahl("punkt_graph", "korrektur", 2, "begruenden", None,
          "Auf dem Graphen von f(x) = 2x + 1 liegt ein Punkt P(a | b). Welche Aussage über a und b stimmt für jeden solchen Punkt?",
          ["Es gilt b = 2a + 1, denn man setzt a in den Term ein und erhält b.",
           "Es gilt a = 2b + 1, denn die erste Zahl ist der Funktionswert.",
           "Es gilt b = a + 1, denn die 2 gehört nicht zum Punkt.",
           "Es gilt a = 2b, denn die 1 gehört nicht zum Punkt."],
          0,
          {1: "x und y vertauscht: Die erste Zahl ist x, nicht der Funktionswert",
           2: "den Faktor 2 weggelassen",
           3: "x und y vertauscht und die 1 weggelassen"},
          "Bei P(a | b) ist a die Stelle und b der Funktionswert. Also gilt b = f(a) = 2a + 1. Zum Beispiel liegt (3 | 7) auf dem Graphen: 2 · 3 + 1 = 7.")
''')
blk(G, "Eine Jahreskarte im Schwimmbad", '''
B.zahl("sachzusammenhang", "test", 3, "transfer", "anwenden",
       "Eine Jahreskarte im Schwimmbad kostet 60 €, danach kostet jeder Besuch 1,50 €. Ohne Karte kostet jeder Besuch 4 €. Wie viel Euro spart man mit der Karte bei 40 Besuchen im Jahr?",
       40, "40 · 4 − (60 + 40 · 1,5)",
       [(100, "40 · 4 − 60", "den Preis je Besuch mit Karte vergessen"),
        (160, "40 · 4", "nur den Preis ohne Karte angegeben"),
        (-40, "(60 + 40 · 1,5) − 40 · 4", "den Unterschied falsch herum gebildet")],
       "Ohne Karte: 40 · 4 € = 160 €. Mit Karte: 60 € + 40 · 1,50 € = 120 €. Man spart 160 € − 120 € = 40 €.", einheit="€")
''')
ers(G, "Welcher der folgenden Zusammenhänge lässt sich durch eine lineare Funktion beschreiben?",
    "Bei welchem der folgenden Zusammenhänge ändert sich die zweite Größe bei gleich großen Schritten der ersten immer um gleich viel?")
ers(G, "Bei einer linearen Funktion ändert sich der Funktionswert bei gleichen Schritten in x immer um dasselbe.",
    "Dann ändert sich der Funktionswert bei gleichen Schritten in x immer um dasselbe.")
ers(G, "und für welche Zeiten ist er sinnvoll?", "und wann ist das Fass leer?")
ers(G, ", sinnvoll für 0 ≤ t ≤ 15", ", leer nach 15 Stunden")
ers(G, ", sinnvoll für 0 ≤ t ≤ 8", ", leer nach 8 Stunden", anz=3)
ers(G, "Danach gäbe es negative Inhalte, also nur 0 ≤ t ≤ 8.", "Das Fass ist also nach 8 Stunden leer.")
idee(69, "mengen_deuten|Definitionslücken zweier Nenner")
idee(71, "umkehr|Fahrt, die 8 Euro weniger kostet als eine Fahrt über 10 Kilometer")
idee(75, "umkehr|zwei Stellen zu gegebenen Werten bei 4 − 3x")
idee(76, "begruenden|Gleichung hat eine Lösung, die nicht zur Definitionsmenge gehört")
idee(78, "umkehr|Stellen mit f(x) um 2 größer als f(2), aus Punkten des Graphen")
idee(80, "zusammenhang|y-Wert auf gerader Linie aus drei Punkten")
idee(81, "groessenvergleich|Unterschied zweier Wertetabellen bleibt gleich")
idee(82, "gegenbeispiel|Wertetabelle: liegen die Punkte auf einer geraden Linie")
idee(84, "begruenden|Funktionswerte von −3x + 1 werden kleiner")
idee(85, "pruefen|wie viele von fünf Punkten liegen auf dem Graphen")
idee(88, "pruefen|Beziehung zwischen a und b eines Punktes auf dem Graphen")
idee(92, "transfer|Jahreskarte: Ersparnis bei 40 Besuchen")
print("alt2: ok")
