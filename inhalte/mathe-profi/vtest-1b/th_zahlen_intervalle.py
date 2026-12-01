T = "zahlen.intervalle"
ER = "Zur Erinnerung: Eine Zahl gehört zum Intervall, wenn sie zwischen den Grenzen liegt; liegt sie genau auf einer Grenze, entscheidet die Klammer. "
LP = "M8 2 Lineare Funktionen (Intervallschreibweise; laut themenliste ohne eigenen Lehrplansatz für das Gymnasium)"
# Welle 3, Kind 2 (Klasse 8). Lernziele schreiben, beurteilen (Muster RVRV, ⌈4/2⌉ = 2). Je Lernziel 1 Test + 2 Korrektur + 2 Sicherung, Feld schema.
# Die Einheit steht in der Reihenfolge vor gleichungen.ungleichungen: keine Aufgabe verlangt das Lösen einer Ungleichung.


def _in(x, a, a_dabei, b, b_dabei):
    """x liegt im Intervall mit den Grenzen a, b (None = unendlich); *_dabei: Grenze gehört dazu."""
    x = F(x)
    links = a is None or (x >= a if a_dabei else x > a)
    rechts = b is None or (x <= b if b_dabei else x < b)
    return links and rechts


def _ganz_in(a, a_dabei, b, b_dabei, von=-50, bis=50):
    return [k for k in range(von, bis + 1) if _in(k, a, a_dabei, b, b_dabei)]


REGEL[(T, "schreiben")] = REGEL[(T, "beurteilen")] = "id.algebra.gleichung_loesen"
ABG[(T, "schreiben")] = "Die Übungen schreiben eine Angabe als Intervall; hier wird an den ganzen Zahlen sichtbar, ob die Grenzen richtig gesetzt sind, ein Fehler bei ∞ gefunden, rückwärts eine Grenze bestimmt und eine Angabe aus zwei Bedingungen gebildet."
ABG[(T, "beurteilen")] = "Die Übungen beurteilen eine Aussage über ein Intervall; hier werden Gegenbeispiele gesucht, die keine ganzen Zahlen sind, Unterschiede nur an den Grenzen gezählt und rückwärts der kleinste Anfang bestimmt, für den eine Aussage stimmt."

# ───────── schreiben ─────────
neu(T, "schreiben", "test", "darstellung", W(
    "Ein Spielgerät ist für Kinder, die mindestens 1 Jahr alt und jünger als 4 Jahre sind. Welches Intervall beschreibt den erlaubten Bereich für das Alter in Monaten?",
    "[12; 48[",
    [("]12; 48]", "beide Klammern verkehrt herum gesetzt"), ("[12; 48]", "„jünger als 4 Jahre“ so gelesen, als gehöre die 48 dazu"),
     ("[1; 4[", "die Grenzen in Jahren statt in Monaten angegeben")],
    "1 Jahr = 12 Monate, 4 Jahre = 48 Monate. „Mindestens 1 Jahr“: 12 gehört dazu, die Klammer zeigt zur 12 hin. „Jünger als 4 Jahre“: 48 gehört nicht dazu, die Klammer zeigt weg. Das Intervall ist [12; 48[.",
    lambda: _in(12, 12, True, 48, False) and not _in(48, 12, True, 48, False) and _in(47, 12, True, 48, False) and not _in(5, 12, True, 48, False)),
    lp=LP, idee="angabe_zu_grenzen", schema=False)
neu(T, "schreiben", "korrektur", "mehrschritt", L(
    ER + "Ina schreibt die Angabe „höchstens 8 °C“ als Intervall. Zeile 1: Höchstens 8 heißt x ≤ 8. Zeile 2: Die 8 gehört dazu, die Klammer zeigt zur 8 hin. "
    "Zeile 3: Nach unten gibt es kein Ende, also schreibe ich −∞ mit einer Klammer, die zur −∞ hin zeigt: [−∞; 8]. In welcher Zeile steckt der erste Fehler, "
    "und wie viele der ganzen Zahlen 0, 1, 2, …, 10 liegen im richtigen Intervall?",
    "Fehler in Zeile □; Anzahl: □", [3, 9], ["3", "8 - 0 + 1"], [3, len(_ganz_in(None, False, 8, True, 0, 10))],
    "Zeile 1 und 2 stimmen. In Zeile 3 ist die Klammer bei −∞ falsch: Bei ∞ und −∞ zeigt sie immer nach außen. Richtig ist ]−∞; 8]. Von 0 bis 10 liegen 0, 1, …, 8 darin, das sind 9 Zahlen.",
    {0: [(2, "die Klammer bei der 8 für falsch gehalten; bei „höchstens“ gehört die 8 dazu", "2"), (1, "die Übersetzung in Zeile 1 für falsch gehalten", "1")],
     1: [(8, "die 8 nicht mitgezählt", "8 - 0"), (11, "alle Zahlen von 0 bis 10 gezählt", "10 - 0 + 1")]}),
    form="fehler_detektiv", lp=LP, idee="klammer_bei_unendlich", schema=False)
neu(T, "schreiben", "korrektur", "umkehr", Z(
    ER + "Das Intervall [a; 8[ enthält genau 5 ganze Zahlen; a ist eine ganze Zahl. Welche Zahl ist a?",
    3, "8 - 5", next(a for a in range(-20, 8) if len(_ganz_in(a, True, 8, False)) == 5),
    "Die 8 gehört nicht dazu, die Klammer zeigt weg. Die a gehört dazu. Fünf ganze Zahlen unter 8 sind 7, 6, 5, 4, 3, also a = 3. Probe: [3; 8[ enthält 3, 4, 5, 6, 7.",
    [B("8 - 5 + 1", "auch die 8 mitgezählt, als zeige die Klammer zu ihr hin"), B("8 - 5 - 1", "die a nicht mitgezählt, als zeige die Klammer von ihr weg")]),
    form="umkehren", lp=LP, idee="grenze_rueckwaerts", schema=False)
neu(T, "schreiben", "sicherung", "transfer", Z(
    ER + "Eine Klettergruppe nimmt Kinder auf, die mindestens 8 Jahre alt und jünger als 13 Jahre sind. Schreibe das als Intervall für das Alter in Jahren. "
    "Wie viele der Altersangaben 7,5 Jahre, 8 Jahre, 12,5 Jahre, 13 Jahre und 14 Jahre liegen darin?",
    2, "1 + 1", sum(1 for x in (F(15, 2), 8, F(25, 2), 13, 14) if _in(x, 8, True, 13, False)),
    "„Mindestens 8“: 8 gehört dazu. „Jünger als 13“: 13 gehört nicht dazu. Das Intervall ist [8; 13[. Darin liegen 8 und 12,5, also 2 der Angaben; 7,5 ist zu jung, 13 und 14 sind zu alt.",
    [B("3", "auch die 13 mitgezählt, als gehöre die Grenze dazu"), B("1", "die 8 nicht mitgezählt, als gehöre die Grenze nicht dazu")], einheit="Angaben"),
    lp=LP, idee="zwei_angaben", schema=False)
neu(T, "schreiben", "sicherung", "darstellung", Z(
    ER + "Wie viele ganze Zahlen liegen in dem Intervall, das „mindestens −5 und kleiner als 4,5“ beschreibt?",
    10, "4 - (-5) + 1", len(_ganz_in(-5, True, F(9, 2), False)),
    "„Mindestens −5“: −5 gehört dazu. „Kleiner als 4,5“: 4,5 gehört nicht dazu, die größte ganze Zahl darin ist 4. Intervall [−5; 4,5[. Ganze Zahlen: −5, −4, …, 4, also 10.",
    [B("4 - (-5) + 2", "bis 5 gezählt, als gehöre die nächste ganze Zahl über 4,5 dazu"), B("4 - (-5)", "die −5 nicht mitgezählt")], einheit="Zahlen"),
    lp=LP, idee="angabe_zaehlen", schema=True)

# ───────── beurteilen ─────────
neu(T, "beurteilen", "test", "begruenden", L(
    "Aussage: „Jede Zahl aus [−2; 5[ liegt auch in ]−3; 4].“ Prüfe die Aussage. Ein Gegenbeispiel ist eine Zahl aus [−2; 5[, die nicht in ]−3; 4] liegt. "
    "Wie viele ganze Zahlen sind Gegenbeispiele? Und wie viele Gegenbeispiele gibt es unter den halben Zahlen wie 3/2 oder 7/2 (Brüche mit dem Nenner 2, die keine ganzen Zahlen sind)?",
    "ganze Zahlen: □; halbe Zahlen: □", [0, 1], ["0", "(9 - 7) / 2"],
    [sum(1 for k in range(-20, 21) if _in(k, -2, True, 5, False) and not _in(k, -3, False, 4, True)),
     sum(1 for z in range(-40, 41) if z % 2 and _in(F(z, 2), -2, True, 5, False) and not _in(F(z, 2), -3, False, 4, True))],
    "Gegenbeispiele liegen in [−2; 5[, aber nicht in ]−3; 4]. Links ist alles in Ordnung, denn −2 liegt in ]−3; 4]. Rechts fehlen die Zahlen über 4 und unter 5. "
    "Die 4 gehört noch zu ]−3; 4], die 5 gehört nicht zu [−2; 5[. Ganze Gegenbeispiele gibt es also keine. Von den halben Zahlen liegt nur 9/2 = 4,5 dort; die nächste, 11/2, ist schon größer als 5. "
    "Die Aussage ist also falsch, obwohl keine ganze Zahl sie widerlegt: Ein Intervall enthält nicht nur ganze Zahlen.",
    {0: [(1, "die 5 als Gegenbeispiel gezählt; sie gehört nicht zu [−2; 5[", "1"), (2, "die 4 und die 5 gezählt", "2")],
     1: [(0, "nur ganze Zahlen im Blick und die Aussage für richtig gehalten", "0"), (2, "über die 5 hinaus weitergezählt; die 5 ist die rechte Grenze von [−2; 5[", "2")]}),
    lp=LP, idee="gegenbeispiel_nicht_ganz", schema=False)
neu(T, "beurteilen", "korrektur", "umkehr", Z(
    "Die Aussage „Alle ganzen Zahlen von a bis 7 liegen in ]−2; 7]“ ist richtig; a ist eine ganze Zahl, die kleiner als 7 ist. Welches ist die kleinste mögliche Zahl a?",
    -1, "-2 + 1", min(a for a in range(-20, 7) if all(_in(k, -2, False, 7, True) for k in range(a, 8))),
    "Die Klammer bei −2 zeigt weg: −2 gehört nicht dazu. Die kleinste ganze Zahl in ]−2; 7] ist −1. Also muss a mindestens −1 sein. Mit a = −2 wäre −2 ein Gegenbeispiel.",
    [B("-2", "die Grenze −2 mitgezählt, obwohl die Klammer von ihr weg zeigt"), B("-3", "noch eine Zahl unter der Grenze genommen")]),
    form="umkehren", lp=LP, idee="kleinster_anfang", schema=False)
neu(T, "beurteilen", "korrektur", "darstellung", Z(
    "Wie viele ganze Zahlen liegen in [−6; 9], aber nicht in ]−6; 9[?",
    2, "1 + 1", sum(1 for k in range(-20, 21) if _in(k, -6, True, 9, True) and not _in(k, -6, False, 9, False)),
    "Die beiden Intervalle unterscheiden sich nur an den Grenzen: −6 und 9 gehören zu [−6; 9], aber nicht zu ]−6; 9[. Das sind 2 ganze Zahlen.",
    [B("0", "geglaubt, die beiden Intervalle enthielten dieselben Zahlen"), B("1", "nur eine der beiden Grenzen beachtet")], einheit="Zahlen"),
    lp=LP, idee="unterschied_an_grenzen", schema=False)
neu(T, "beurteilen", "sicherung", "begruenden", Z(
    "Jemand behauptet: „Das Intervall ]0; 1[ enthält keine Zahl, weil zwischen 0 und 1 keine ganze Zahl liegt.“ Widerlege die Behauptung mit einem Gegenbeispiel: "
    "Gib die Zahl an, die genau in der Mitte zwischen den beiden Grenzen liegt.",
    0.5, "(0 + 1) / 2", next(F(k, 10) for k in range(0, 11) if F(k, 10) - 0 == 1 - F(k, 10) and _in(F(k, 10), 0, False, 1, False)),
    "Ein Gegenbeispiel ist eine Zahl, die in ]0; 1[ liegt. Die Mitte zwischen 0 und 1 ist 0,5; sie liegt zwischen den Grenzen und gehört dazu. Also ist die Behauptung falsch. "
    "0 und 1 selbst gehören nicht dazu, die Klammern zeigen von ihnen weg. Ein Intervall enthält nicht nur ganze Zahlen.",
    [B("0", "eine Grenze genommen; die 0 gehört nicht dazu"), B("1", "eine Grenze genommen; die 1 gehört nicht dazu")]),
    lp=LP, idee="gegenbeispiel_waehlen", schema=False)
neu(T, "beurteilen", "sicherung", "mehrschritt", Z(
    "Ein Kind zählt die ganzen Zahlen im Intervall ]−7; 2[. Wie viele sind es?",
    8, "2 - (-7) - 1", len(_ganz_in(-7, False, 2, False)),
    "Beide Klammern zeigen nach außen: −7 und 2 gehören nicht dazu. Ganze Zahlen: −6, −5, …, 1, das sind 8.",
    [B("2 - (-7) + 1", "beide Grenzen mitgezählt"), B("2 - (-7)", "eine Grenze mitgezählt")], einheit="Zahlen"),
    lp=LP, idee="ganze_zahlen_zaehlen", schema=True)
