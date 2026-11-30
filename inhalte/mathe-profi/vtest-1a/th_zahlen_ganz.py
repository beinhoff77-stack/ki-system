from fractions import Fraction as F
T = "zahlen.ganz"
ZG = "id.zahlen.zahlengerade"
PM = "rr.plusminus"
LP = "M5 1"
# Welle 2 (30.11.), Kind 1: Verstehens-Aufgaben zu zahlen.ganz, je Lernziel 1 Test, 2 Korrektur, 2 Sicherung.
# Gewählt (bericht-welle2-zahlen.ganz.md): zahlengerade, betrag, addieren, subtrahieren, ketten, verstehen (Muster RVRVRVVRVVR).
# Wörter nur aus der Erklärung der Etappe und der früheren Etappen (Wortlisten in bericht-welle2-zahlen.ganz.md).
# ═════════ zahlengerade ═════════
neu(T, "zahlengerade", "test", "transfer", Z(
    "Auf einer Zahlengeraden sind alle Abschnitte gleich lang. Die Striche werden von links gezählt. Am 2. Strich steht −14, am 6. Strich steht 6. Welche Zahl gehört zum 10. Strich?",
    26, "6 + (10 - 6) * ((6 - (-14)) // (6 - 2))", lambda: next(-14 + (n - 2) * w for w in range(1, 50) if -14 + 4 * w == 6 for n in [10]),
    "Vom 2. bis zum 6. Strich sind es 4 Abschnitte. Von −14 bis 6 sind es 14 + 6 = 20, also ist ein Abschnitt 20 : 4 = 5 wert. "
    "Vom 6. bis zum 10. Strich sind es wieder 4 Abschnitte, also 4 · 5 = 20 weiter nach rechts: 6 + 20 = 26.",
    [(14, "Den Weg von −14 bis 6 als 14 − 6 = 8 gerechnet, also 2 je Abschnitt: 6 + 4 · 2", "6 + 4 * ((14 - 6) // 4)"),
     (10, "Jeden Abschnitt als 1 gezählt: 6 + 4", "6 + 4"),
     (46, "Vom 6. Strich aus gleich 10 − 2 = 8 Abschnitte weitergezählt (vom 2. Strich aus gerechnet): 6 + 8 · 5", "6 + 8 * 5")]),
    regel=ZG, lehrplan=LP, idee="abschnittswert_aus_zwei_strichen", bauplan="c", schema=False, alt=None,
    bestand="themen zahlengerade „Die Zahlengerade beginnt bei −40 und endet bei 80. Welche Zahl gehört zum Punkt A?“; „Auf einer Zahlengeraden sind −60 und 40 markiert. Dazwischen liegen 4 gleich lange Abschnitte …“",
    unterschied="Dort sind Anfang und Ende (oder zwei Marken mit gegebener Abschnittszahl) bekannt; hier stehen zwei Zahlen an Strichen mitten auf der Geraden, die Zahl der Abschnitte muss man aus den Strich-Nummern erschließen und über die 0 hinweg rechnen. Warum kein Schema: Kein Bestandsformat, der Text gibt den Weg nicht vor.")
neu(T, "zahlengerade", "korrektur", "darstellung", Z(
    "Eine Zahlengerade beginnt bei −20 und endet bei 20. Sie hat 10 gleich lange Abschnitte. Ein Kind soll −16 eintragen. Es geht vom linken Ende aus 4 Abschnitte nach rechts, weil es jeden Abschnitt als 1 zählt. Bei welcher Zahl landet es wirklich?",
    -4, "-20 + 4 * ((20 - (-20)) // 10)", lambda: [-20 + i * 4 for i in range(11)][4],
    "Von −20 bis 20 sind es 40, verteilt auf 10 Abschnitte: Ein Abschnitt ist 4 wert. 4 Abschnitte nach rechts sind 4 · 4 = 16. "
    "Das Kind landet bei −20 + 16 = −4. Für −16 hätte es nur 1 Abschnitt gehen dürfen.",
    [(-16, "Geglaubt, das Kind lande wirklich bei −16, weil jeder Abschnitt 1 wert sei: −20 + 4", "-20 + 4"),
     (-12, "Nur die halbe Zahlengerade geteilt: 20 : 10 = 2 je Abschnitt, also −20 + 4 · 2", "-20 + 4 * (20 // 10)")]),
    form="bruecke", regel=ZG, lehrplan=LP, idee="jeder_abschnitt_eins", bauplan="b", schema=False, alt=None,
    bestand="themen zahlengerade (Fehlerbild) „Jeden Strich als 1 zählen ergibt −7 statt −4“; „Tippe die Markierung an, an der die Zahl −8 liegt“",
    unterschied="Dort wird eine Zahl gesucht und eingetragen; hier wird der Fehlweg eines Kindes zu Ende gedacht: Wo landet man, wenn man die Abschnitte falsch bewertet? Warum kein Schema: Gefragt ist die Folge eines Fehlers, kein geübter Rechenweg.")
neu(T, "zahlengerade", "korrektur", "umkehr", Z(
    "Auf einer Zahlengeraden sind alle Abschnitte gleich lang. Von −9 bis 15 sind es genau 8 Abschnitte. Wie viele Abschnitte sind es von −9 bis 0?",
    3, "(0 - (-9)) // ((15 - (-9)) // 8)", lambda: sum(1 for x in range(-9, 0, (15 + 9) // 8)),
    "Von −9 bis 15 sind es 9 + 15 = 24. Auf 8 Abschnitte verteilt ist ein Abschnitt 24 : 8 = 3 wert. "
    "Von −9 bis 0 sind es 9, das sind 9 : 3 = 3 Abschnitte. Die 0 liegt also nicht in der Mitte.",
    [(9, "Jeden Abschnitt als 1 gezählt: von −9 bis 0 sind es 9", "0 - (-9)"),
     (4, "Gedacht, die 0 liege in der Mitte der Strecke: 8 : 2", "8 // 2")]),
    regel=ZG, lehrplan=LP, idee="null_nicht_in_der_mitte", bauplan="d", schema=False, alt=None,
    bestand="themen zahlengerade „Wie viel ist ein Abschnitt dieser Zahlengeraden wert?“ (mit Bild); „Welche Zahl liegt genau in der Mitte zwischen −8 und 16?“",
    unterschied="Dort ist ein Abschnittswert oder eine Mitte gesucht; hier wird von der Zahl der Abschnitte zurück auf die Lage der 0 geschlossen (rückwärts), ohne Bild. Warum kein Schema: Zwei Schritte in umgekehrter Richtung, der Text nennt keinen davon.")
neu(T, "zahlengerade", "sicherung", "darstellung", W(
    "Vier Zahlengeraden haben jeweils gleich lange Abschnitte. Auf welcher von ihnen liegt die Zahl −5 genau auf einem Strich?",
    "Von −20 bis 20 mit 8 Abschnitten",
    [("Von −20 bis 20 mit 10 Abschnitten", "Gedacht, bei 40 und 10 Abschnitten gehe es in Fünferschritten; ein Abschnitt ist aber 40 : 10 = 4 wert (−20, −16, …, −8, −4)",
      -5 not in range(-20, 21, 4)),
     ("Von −10 bis 20 mit 10 Abschnitten", "Gedacht, −5 liege als Mitte von −10 und 0 auf einem Strich; ein Abschnitt ist aber 3 wert (−10, −7, −4)", -5 not in range(-10, 21, 3)),
     ("Von −12 bis 12 mit 8 Abschnitten", "Nur auf die 8 Abschnitte geachtet wie bei der richtigen Geraden; hier ist ein Abschnitt 3 wert (−12, −9, −6, −3)", -5 not in range(-12, 13, 3))],
    "Erst ausrechnen, wie viel ein Abschnitt wert ist. Von −20 bis 20 sind es 40; bei 8 Abschnitten ist einer 5 wert: −20, −15, −10, −5. "
    "Bei 10 Abschnitten ist einer 4 wert, die Striche sind −20, −16, …, −4. Von −10 bis 20 mit 10 Abschnitten: je 3, also −10, −7, −4. Von −12 bis 12 mit 8 Abschnitten: je 3, also −12, −9, −6, −3.",
    -5 in range(-20, 21, 5)), regel=ZG, lehrplan=LP, idee="strich_treffen", bauplan="g", schema=True, alt=None,
    bestand="themen zahlengerade „Wie viel ist ein Abschnitt dieser Zahlengeraden wert?“; „Eine Zahlengerade beginnt bei −12 und endet bei 18. Dazwischen liegen 6 gleich lange Abschnitte. Welche Zahlen …“",
    unterschied="Dort wird eine Gerade ausgewertet; hier werden vier Geraden verglichen. Weil der direkte Weg das geübte Ausrechnen des Abschnittswerts ist, zähle ich sie als die eine Schema-Aufgabe des Lernziels.")
neu(T, "zahlengerade", "sicherung", "begruenden", W(
    "Eine Zahlengerade beginnt bei −10 und endet bei 10. Alle Abschnitte sind gleich lang, wie viele es sind, ist nicht bekannt. Bei welcher Anzahl von Abschnitten liegt die 0 genau auf einem Strich?",
    "Bei 2, 4, 6, 8, … Abschnitten, sonst nicht",
    [("Bei jeder Anzahl von Abschnitten", "Gedacht, in der Mitte sei immer ein Strich; bei 5 Abschnitten sind die Striche −10, −6, −2, 2, 6, 10", 0 not in [-10 + i * 4 for i in range(6)]),
     ("Bei 1, 3, 5, 7, … Abschnitten", "Gerade und ungerade verwechselt; bei 3 Abschnitten liegt kein Strich in der Mitte", all(F(-10) + F(20 * i, 3) != 0 for i in range(4))),
     ("Bei 10 oder 20 Abschnitten, sonst nicht", "Gedacht, ein Abschnitt müsse 1 oder 2 wert sein; auch bei 4 Abschnitten (je 5) ist die 0 ein Strich", 0 in range(-10, 11, 5))],
    "Die 0 liegt genau in der Mitte zwischen −10 und 10. Ein Strich ist dort nur, wenn die Mitte nach einer ganzen Zahl von Abschnitten erreicht wird, also nach der Hälfte der Abschnitte. "
    "Das geht bei 2, 4, 6, … Abschnitten. Bei 3 oder 5 Abschnitten liegt die Mitte zwischen zwei Strichen, zum Beispiel bei 5: −10, −6, −2, 2, 6, 10.",
    all((0 in [F(-10) + F(20 * i, n) for i in range(n + 1)]) == (n % 2 == 0) for n in range(1, 60))), regel=ZG, lehrplan=LP, idee="null_auf_einem_strich", bauplan="f", schema=False, alt=None,
    bestand="themen zahlengerade „Stimmt die Aussage? Zwischen zwei negativen ganzen Zahlen liegt immer mindestens eine weitere ganze Zahl.“",
    unterschied="Dort wird eine Aussage über ganze Zahlen geprüft; hier wird für alle möglichen Einteilungen derselben Geraden entschieden, wann die 0 ein Strich ist (immer – manchmal – nie). Warum kein Schema: Die Zahl der Abschnitte ist offen, man muss den Zusammenhang Mitte – Hälfte der Abschnitte sehen.")
# ═════════ betrag ═════════
neu(T, "betrag", "test", "verknuepfen", W(
    "Auf der Zahlengeraden liegen zwei Zahlen. Die eine hat den Betrag 6, die andere den Betrag 9. Wie viele Schritte sind es von der einen Zahl zur anderen, wenn jeder Schritt 1 lang ist?",
    "3 oder 15 Schritte",
    [("3 Schritte, egal wo die Zahlen liegen", "Nur an Zahlen auf derselben Seite der 0 gedacht: 9 − 6; liegen sie auf verschiedenen Seiten, sind es 6 + 9", abs(6 - (-9)) == 15),
     ("15 Schritte, egal wo die Zahlen liegen", "Die Beträge immer addiert; liegen beide auf derselben Seite, sind es nur 9 − 6", abs(6 - 9) == 3),
     ("Jede Anzahl von 3 bis 15 Schritten", "Gedacht, die Zahlen könnten irgendwo liegen; mit Betrag 6 gibt es aber nur 6 und −6, mit Betrag 9 nur 9 und −9", {abs(a - b) for a in (6, -6) for b in (9, -9)} == {3, 15})],
    "Betrag 6 haben die Zahlen 6 und −6, Betrag 9 haben 9 und −9. Liegen beide auf derselben Seite der 0 (6 und 9 oder −6 und −9), sind es 9 − 6 = 3 Schritte. "
    "Liegen sie auf verschiedenen Seiten (6 und −9 oder −6 und 9), sind es 6 + 9 = 15 Schritte. Andere Möglichkeiten gibt es nicht.",
    {abs(a - b) for a in (6, -6) for b in (9, -9)} == {3, 15}), form="viele_antworten", regel=ZG, lehrplan=LP, idee="zwei_betraege_lage", bauplan="e", schema=False, alt=None,
    bestand="themen betrag (Bonus) „Zwei ganze Zahlen haben die Beträge 6 und 9. Wie viele verschiedene Werte kann ihre Summe haben?“; „Welche Zahlen haben den Betrag 23?“",
    unterschied="Dort wird eine Summe (Bonus, andere Etappe des Rechnens) oder die Zahl zu einem Betrag gesucht; hier wird der Abstand zweier Zahlen mit bekannten Beträgen für alle Lagen bestimmt (zwei Fälle). Warum kein Schema: Man muss die Fälle selbst bilden; kein Bestandsformat.")
neu(T, "betrag", "korrektur", "darstellung", Z(
    "Eine Zahl liegt auf der Zahlengeraden 5 Schritte links von 2. Wie groß ist ihr Betrag?",
    3, "abs(2 - 5)", lambda: [abs(x) for x in range(-20, 20) if x + 5 == 2][0],
    "5 Schritte links von 2: 2, 1, 0, −1, −2, −3. Die Zahl ist −3. Sie liegt 3 Schritte von der 0 weg, also ist ihr Betrag 3.",
    [(7, "In die falsche Richtung gegangen: 2 + 5 = 7", "abs(2 + 5)"),
     (-3, "Die Zahl selbst genannt statt ihres Betrags; ein Betrag ist nie kleiner als null", "2 - 5")]),
    regel=ZG, lehrplan=LP, idee="erst_lage_dann_betrag", bauplan="d", schema=False, alt=None,
    bestand="themen betrag „Wie groß ist der Betrag von −45?“; zahlengerade „Du startest auf der Zahlengeraden bei 8 und gehst 10 Schritte nach links. Wo landest du?“",
    unterschied="Dort ist die Zahl gegeben oder nur die Lage gesucht; hier muss erst die Lage über die 0 hinweg gefunden und dann der Betrag als Abstand zur 0 gedeutet werden. Warum kein Schema: Zwei Vorstellungen (Schritte, Abstand) werden verbunden, kein geübter Rechenweg.")
neu(T, "betrag", "korrektur", "einkleidung", Z(
    "Am Morgen war es genauso viele Grad unter null, wie es am Mittag über null war. Am Mittag zeigte das Thermometer 4 °C. Um wie viel Grad ist es vom Morgen bis zum Mittag wärmer geworden?",
    8, "4 - (-4)", lambda: sum(1 for t in range(-4, 4)),
    "Am Morgen waren es 4 Grad unter null, also −4 °C. Die −4 ist die Gegenzahl von 4: gleich weit von der 0 weg, aber auf der anderen Seite. "
    "Von −4 bis 0 sind es 4 Grad, von 0 bis 4 noch einmal 4 Grad. Zusammen ist es 8 Grad wärmer geworden.",
    [(0, "Morgens und mittags für gleich warm gehalten, weil beide 4 Grad von der 0 entfernt sind: 4 − 4", "4 - 4"),
     (4, "Nur von 0 bis 4 gezählt und den Weg von −4 bis 0 vergessen", "4")], einheit="Grad"), form="bruecke", regel=ZG, lehrplan=LP, idee="gegenzahl_am_thermometer", bauplan="h", schema=False, alt=None,
    bestand="themen betrag „Ein Taucher ist auf −14 m. Wie viele Meter ist er von der Wasseroberfläche entfernt?“; Erklärung betrag (Taucher −7 m, Vogel 7 m)",
    unterschied="Dort wird ein einzelner Abstand zur 0 gelesen; hier muss man aus „genauso weit unter wie über null“ die Gegenzahl erschließen und beide Abstände zusammensetzen. Warum kein Schema: Die Temperatur am Morgen steht nicht im Text.")
neu(T, "betrag", "sicherung", "darstellung", Z(
    "Auf einer Zahlengeraden steht bei jeder Zahl ohne Komma ein Strich, die Striche haben den Abstand 1. Wie viele Striche liegen zwischen −6 und der Gegenzahl von −6? Die Striche bei den beiden Zahlen selbst zählen nicht mit.",
    11, "(6 - 1) + 1 + (6 - 1)", lambda: len(range(-5, 6)),
    "Die Gegenzahl von −6 ist 6. Dazwischen liegen die Striche bei −5, −4, −3, −2, −1, dann die 0, dann 1, 2, 3, 4, 5. "
    "Das sind 5 Zahlen links von 0, die 0 selbst und 5 Zahlen rechts von 0, zusammen 11.",
    [(12, "Die Schritte von −6 bis 6 gezählt statt der Zahlen dazwischen: 6 + 6", "6 + 6"),
     (10, "Die 0 vergessen: 5 + 5", "5 + 5"),
     (5, "Nur die Zahlen links von 0 gezählt: 6 − 1", "6 - 1")]),
    regel=ZG, lehrplan=LP, idee="zahlen_zwischen_gegenzahlen", bauplan="d", schema=False, alt=None,
    bestand="themen betrag „Wie viele ganze Zahlen haben einen Betrag kleiner als 4?“; rollend-5 „Zwei Zahlen sind Gegenzahlen und liegen 18 Einheiten auseinander …“",
    unterschied="Dort wird über den Betrag gezählt oder aus dem Abstand zurückgerechnet; hier werden die Zahlen zwischen einer Zahl und ihrer Gegenzahl gezählt (Schritte gegen Zahlen, die 0 in der Mitte). Warum kein Schema: Der Unterschied zwischen Schritten und Zahlen muss erkannt werden.")
neu(T, "betrag", "sicherung", "begruenden", W(
    "Welche Aussage über den Betrag stimmt für jede Zahl auf der Zahlengeraden?",
    "Der Betrag ist nie kleiner als die Zahl selbst.",
    [("Der Betrag ist immer größer als die Zahl selbst.", "Nur an negative Zahlen gedacht; bei 5 ist der Betrag 5, also gleich groß", abs(5) == 5),
     ("Der Betrag ist immer die Gegenzahl der Zahl.", "Betrag und Gegenzahl verwechselt; bei 5 ist der Betrag 5, die Gegenzahl −5", abs(5) != -5),
     ("Der Betrag ist nie gleich der Zahl selbst.", "Nur an negative Zahlen gedacht; bei 5 und bei 0 ist der Betrag gleich der Zahl", abs(5) == 5 and abs(0) == 0)],
    "Bei einer negativen Zahl ist der Betrag größer als die Zahl, zum Beispiel |−7| = 7. Bei 0 und bei Zahlen rechts von 0 ist der Betrag gleich der Zahl, zum Beispiel |5| = 5. "
    "Kleiner als die Zahl ist der Betrag also nie. „Immer größer“ und „nie gleich“ scheitern an 5, „immer die Gegenzahl“ scheitert auch an 5.",
    all(abs(z) >= z for z in range(-100, 101))), regel=ZG, lehrplan=LP, idee="betrag_nie_kleiner", bauplan="f", schema=False, alt=None,
    bestand="themen betrag „Welche Aussage über die Zahl −3 stimmt?“; „Welche Aussage ist falsch?“; Bonus verstehen „|a| ≥ a …“",
    unterschied="Dort geht es um eine einzelne Zahl oder um Buchstaben (Bonus einer anderen Etappe); hier wird ohne Buchstaben eine Aussage für alle ganzen Zahlen gesucht, die Fälle negativ, 0 und positiv müssen getrennt bedacht werden. Warum kein Schema: Kein Ausrechnen, nur Abwägen der Fälle.")
# ═════════ addieren ═════════
neu(T, "addieren", "test", "rueckwaerts", Z(
    "Eine Zahl liegt links von 0. Addiert man zu ihr 14, landet man genauso weit rechts von 0, wie die Zahl vorher links von 0 lag. Welche Zahl ist es?",
    -7, "-(14 // 2)", lambda: next(x for x in range(-30, 0) if x + 14 == -x),
    "Plus 14 heißt 14 Schritte nach rechts. Die Zahl und das Ergebnis sind gleich weit von der 0 weg, auf verschiedenen Seiten. "
    "Die 14 Schritte teilen sich also in zwei gleiche Teile: 7 Schritte bis zur 0 und 7 Schritte danach. Die Zahl ist −7. Probe: (−7) + 14 = 7.",
    [(-14, "Gedacht, man müsse mit den 14 Schritten genau bei 0 ankommen: Die Zahl sei −14", "-14"),
     (7, "Die Hälfte richtig gefunden, aber das Ergebnis statt der Zahl genannt: 14 : 2", "14 // 2")]),
    regel=PM, lehrplan=LP, idee="gegenzahl_rueckwaerts", bauplan="c", schema=False, alt=None,
    bestand="themen addieren „Ergänze die Lücke: (−18) + □ = −5“; rollend-5 „Zu einer Zahl wird 9 addiert. Das Ergebnis ist −2. Wie heißt die Zahl?“",
    unterschied="Dort ist das Ergebnis als Zahl gegeben; hier ist nur eine Beziehung gegeben (Ergebnis ist die Gegenzahl der Zahl), die man auf der Zahlengeraden in zwei gleiche Teile zerlegen muss. Warum kein Schema: Weder Ergebnis noch Rechenweg stehen im Text.")
neu(T, "addieren", "korrektur", "darstellung", W(
    "Schulden schreibt man mit Minus. Tom hat 15 € Schulden. Er bekommt 6 € geschenkt und zahlt sie sofort zurück. Welche Rechnung passt dazu, wenn sie mit Toms Geld am Anfang beginnt?",
    "(−15) + 6",
    [("15 + (−6)", "Schulden und Geschenk vertauscht: Toms Geld am Anfang ist −15, das Geschenk ist +6", 15 + (-6) != -15 + 6),
     ("(−15) + (−6)", "Auch das Geschenk als Schulden geschrieben; Tom hätte dann mehr Schulden statt weniger", -15 + (-6) < -15),
     ("15 + 6", "Das Minus für die Schulden vergessen", 15 + 6 > 0)],
    "Die 15 € Schulden sind −15 €, dort startet die Rechnung. Das Geschenk kommt dazu, also plus 6. "
    "Die Rechnung ist (−15) + 6 = −9: Tom hat danach noch 9 € Schulden.",
    -15 + 6 == -9), regel=PM, lehrplan=LP, idee="rechnung_zur_geschichte", bauplan="d", schema=False, alt=None,
    bestand="themen addieren „Ein Konto steht bei −85 €. Es werden 120 € eingezahlt. Wie ist der neue Kontostand?“; rollend-5 „Der Sprung auf der Zahlengeraden beginnt bei −6 und endet bei 2. Welche Rechnung gehört dazu?“",
    unterschied="Dort wird ausgerechnet oder ein Sprungbild übersetzt; hier wird eine Geschichte in eine Rechnung übersetzt, ohne zu rechnen; jede falsche Rechnung steht für eine andere Verwechslung. Warum kein Schema: Die Optionen sind Rechnungen, keine Werte; gefragt ist die Übersetzung.")
neu(T, "addieren", "korrektur", "umkehr", Z(
    "Auf der Zahlengeraden startet man bei 4 und addiert eine Zahl. Man landet bei −7. Welche Zahl wurde addiert?",
    -11, "-7 - 4", lambda: next(x for x in range(-30, 30) if 4 + x == -7),
    "Von 4 bis −7 geht es nach links: 4 Schritte bis zur 0 und noch 7 Schritte. Das sind 11 Schritte nach links. "
    "Nach links heißt plus eine negative Zahl. Addiert wurde −11. Probe: 4 + (−11) = −7.",
    [(11, "Die Schritte richtig gezählt, aber die Richtung nach links vergessen", "4 + 7"),
     (-3, "Start und Ziel zusammengezählt: (−7) + 4", "-7 + 4")]),
    regel=PM, lehrplan=LP, idee="summand_aus_start_und_ziel", bauplan="c", schema=False, alt=None,
    bestand="themen addieren „Ergänze die Lücke: □ + (−47) = −12“; „Du startest auf der Zahlengeraden bei −13 und gehst 20 nach rechts. Wo landest du?“",
    unterschied="Dort ist ein Summand oder das Ziel gesucht, als Lücke geschrieben; hier wird aus Start und Ziel auf der Zahlengeraden auf die Richtung und damit auf das Minus geschlossen. Warum kein Schema: Keine Lückengleichung vorgegeben, die Richtung muss gedeutet werden.")
neu(T, "addieren", "sicherung", "darstellung", W(
    "Welche Summe ist am größten?",
    "(−25) + 40",
    [("(−40) + 25", "Mit (−25) + 40 verwechselt: dieselben Zahlen, aber hier ist die negative Zahl weiter von 0 weg, das Ergebnis −15", -40 + 25 == -15),
     ("(−40) + (−25)", "40 und 25 zusammengezählt und das Minus übersehen; beide sind negativ, es kommt −65 heraus", -40 + (-25) == -65),
     ("40 + (−50)", "Wegen der großen Zahlen 40 und 50 für groß gehalten; es kommt −10 heraus", 40 + (-50) == -10)],
    "(−25) + 40: 40 ist weiter von 0 weg als −25, das Ergebnis ist positiv, 15. (−40) + 25 = −15, (−40) + (−25) = −65 und 40 + (−50) = −10 sind alle negativ. "
    "Am größten ist also (−25) + 40.",
    -25 + 40 == max(-25 + 40, -40 + 25, -40 - 25, 40 - 50)), regel=PM, lehrplan=LP, idee="summen_vergleichen", bauplan="g", schema=True, alt=None,
    bestand="themen addieren „Welche Rechnung hat das kleinste Ergebnis?“; „Ist (−26) + 2 positiv oder negativ? Entscheide, ohne auszurechnen.“",
    unterschied="Ähnlich zum Bestand (größte statt kleinste Summe, andere Zahlen). Weil Ausrechnen der direkte Weg ist, zähle ich sie als die eine Schema-Aufgabe des Lernziels.")
neu(T, "addieren", "sicherung", "begruenden", W(
    "Eine negative Zahl und eine Zahl über null werden addiert. Wann ist das Ergebnis negativ?",
    "Wenn die negative Zahl weiter von 0 weg ist als die Zahl über null",
    [("Wenn die negative Zahl in der Rechnung vorne steht", "Gedacht, die Reihenfolge entscheide; (−3) + 8 = 5 ist positiv, obwohl die negative Zahl vorne steht", -3 + 8 > 0),
     ("Wenn die Zahl über null weiter von 0 weg ist als die negative", "Die beiden Zahlen vertauscht; dann führt der Schritt nach rechts über die 0 hinaus: (−3) + 8 = 5", -3 + 8 > 0),
     ("Wenn die Zahl über null kleiner als 10 ist", "Gedacht, eine kleine Zahl reiche nicht bis über die 0; (−3) + 8 = 5 liegt über null", -3 + 8 > 0)],
    "Plus eine Zahl über null führt nach rechts. Startet man bei der negativen Zahl, kommt man nur dann nicht bis zur 0, wenn die Zahl über null näher an der 0 liegt. "
    "Beispiel: (−9) + 4 = −5, denn −9 ist weiter von 0 weg als 4. Ist die Zahl über null weiter weg, liegt das Ergebnis über null: (−3) + 8 = 5. Auf die Größe der Zahl über null allein kommt es nicht an.",
    all((a + b < 0) == (-a > b) for a in range(-30, 0) for b in range(1, 30))), regel=PM, lehrplan=LP, idee="wann_negativ_begruenden", bauplan="a", schema=False, alt=None,
    bestand="themen addieren „Ist (−52) + 43 positiv oder negativ? Entscheide, ohne auszurechnen.“ (mehrfach, mit anderen Zahlen)",
    unterschied="Dort wird für eine bestimmte Rechnung entschieden; hier wird die Regel selbst begründet, für alle Paare, mit den Verwechslungen Reihenfolge und Kleiner-als. Warum kein Schema: Keine Rechnung gegeben, nur die Regel ist gefragt.")
# ═════════ subtrahieren ═════════
neu(T, "subtrahieren", "test", "begruenden", W(
    "Von 6 wird eine ganze Zahl subtrahiert. Das Ergebnis ist größer als 6. Was weißt du sicher über die Zahl, die subtrahiert wurde?",
    "Sie ist kleiner als 0.",
    [("Sie ist größer als 0.", "Gedacht, wer mehr herausbekommen will, müsse eine positive Zahl nehmen; 6 − 2 = 4 ist aber kleiner als 6", 6 - 2 < 6),
     ("Sie ist größer als 6.", "Gedacht, eine große Zahl mache das Ergebnis groß; 6 − 10 = −4 ist aber kleiner als 6", 6 - 10 < 6),
     ("Sie ist kleiner als −6.", "Das kann sein, ist aber nicht sicher; auch 6 − (−1) = 7 ist größer als 6", 6 - (-1) > 6)],
    "Minus eine Zahl heißt plus die Gegenzahl. Damit das Ergebnis größer als 6 wird, muss die Gegenzahl positiv sein. Das ist genau dann so, wenn die subtrahierte Zahl negativ ist, also kleiner als 0. "
    "Beispiel: 6 − (−1) = 6 + 1 = 7. Bei 0 bleibt es 6, bei einer positiven Zahl wird es weniger.",
    all((6 - x > 6) == (x < 0) for x in range(-100, 101))), regel=PM, lehrplan=LP, idee="was_sicher_bei_minus", bauplan="c", schema=False, alt=None,
    bestand="themen subtrahieren „Welche Zahl musst du von −14 subtrahieren, um 9 zu erhalten?“; „Stimmt die Aussage? Die Differenz zweier negativer Zahlen ist immer negativ.“",
    unterschied="Dort ist eine bestimmte Zahl gesucht oder eine Aussage über zwei negative Zahlen zu prüfen; hier wird aus „Ergebnis größer“ rückwärts geschlossen, was sicher gilt (notwendig gegen nur möglich). Warum kein Schema: Kein Wert gesucht, man muss zwischen sicher und möglich unterscheiden.")
neu(T, "subtrahieren", "korrektur", "umkehr", W(
    "Ein Kind sagt: „7 − (−5) ist kleiner als 7, weil man etwas abzieht.“ Welche Antwort stimmt?",
    "Abgezogen wird −5, das wirkt wie plus 5. Es kommt 12 heraus.",
    [("Abziehen macht eine Zahl immer kleiner. Es kommt 2 heraus.", "Wie das Kind gedacht und −5 wie 5 abgezogen: 7 − 5", 7 - (-5) != 7 - 5),
     ("Die beiden Minus heben sich auf. Es kommt 7 heraus.", "Gedacht, Minus minus ergebe gar keine Änderung", 7 - (-5) != 7),
     ("Das doppelte Minus wirkt wie minus 10. Es kommt −3 heraus.", "Die beiden Minus zusammengezählt: 7 − 5 − 5", 7 - (-5) != 7 - 10)],
    "Minus eine Zahl heißt plus die Gegenzahl. Die Gegenzahl von −5 ist 5, also ist 7 − (−5) = 7 + 5 = 12. "
    "Werden dir 5 € Schulden erlassen, hast du 5 € mehr. Das Kind hat −5 wie 5 abgezogen.",
    7 - (-5) == 12), regel=PM, lehrplan=LP, idee="minus_minus_fehlvorstellung", bauplan="b", schema=False, alt=None,
    bestand="themen subtrahieren „Ein Kind rechnet 9 − (−12) = −3. Was stimmt?“; „Jemand rechnet 4 − (−9) = −5. Was ist falsch?“",
    unterschied="Dort ist ein falsch ausgerechnetes Ergebnis gegeben; hier eine falsche Begründung („abziehen macht kleiner“), die drei falschen Antworten stehen für drei verschiedene Fehlvorstellungen über das doppelte Minus. Warum kein Schema: Gefragt ist die Deutung, das Ausrechnen allein entscheidet nicht zwischen den Begründungen.")
neu(T, "subtrahieren", "korrektur", "darstellung", W(
    "Tim hat bei seiner Schwester 20 € Schulden, also −20 €. Sie erlässt ihm 8 € davon. Mit welcher Rechnung erhält man Tims neuen Schuldenstand, mit Minus geschrieben?",
    "(−20) − (−8)",
    [("(−20) − 8", "Erlassen mit Abziehen von Geld verwechselt; dann hätte Tim 28 € Schulden statt weniger", -20 - 8 == -28),
     ("(−8) − (−20)", "Die Zahlen vertauscht: Man startet bei den 20 € Schulden, nicht bei den 8 €", -8 - (-20) == 12),
     ("8 − (−20)", "Bei den 8 € gestartet und das Minus der 8 € vergessen", 8 - (-20) == 28)],
    "Der Schuldenstand startet bei −20 €. Erlassen heißt: Schulden werden abgezogen, also minus (−8). "
    "(−20) − (−8) = (−20) + 8 = −12. Der neue Schuldenstand ist −12 €, Tim hat noch 12 € Schulden.",
    -20 - (-8) == -12), regel=PM, lehrplan=LP, idee="erlassen_als_rechnung", bauplan="d", schema=False, alt=None,
    bestand="themen subtrahieren „Ein Konto steht bei 25 €. Es werden 60 € abgebucht. Wie ist der Kontostand jetzt?“; Erklärung subtrahieren „Werden dir 3 € Schulden erlassen …“",
    unterschied="Dort wird ein Kontostand ausgerechnet; hier wird „Schulden erlassen“ in eine Minus-Rechnung mit negativer Zahl übersetzt; jede falsche Rechnung führt auf einen anderen Wert. Warum kein Schema: Gefragt ist die Übersetzung, nicht der Wert.")
neu(T, "subtrahieren", "sicherung", "einkleidung", Z(
    "Die Höhe 0 m ist die Wasseroberfläche eines Sees. Ein Taucher ist bei −23 m, ein Vogel fliegt bei 14 m. Wie viele Meter liegen der Höhe nach zwischen den beiden?",
    37, "14 - (-23)", lambda: len(range(-23, 14)),
    "Der Unterschied ist die obere Höhe minus die untere Höhe: 14 − (−23) = 14 + 23 = 37. "
    "Auf der Zahlengeraden: von −23 bis 0 sind es 23 m, von 0 bis 14 noch 14 m, zusammen 37 m.",
    [(9, "Die Zahlen ohne Minus voneinander abgezogen: 23 − 14", "23 - 14"),
     (-37, "Untere minus obere Höhe gerechnet: (−23) − 14", "-23 - 14")], einheit="m"), form="bruecke", regel=PM, lehrplan=LP, idee="hoehenunterschied", bauplan="h", schema=True, alt=None,
    bestand="themen subtrahieren (Test) „Wie groß ist der Abstand zwischen −7 und 25 auf der Zahlengeraden?“; betrag „Ein Taucher ist bei −14 m, eine Möwe fliegt bei 9 m …“",
    unterschied="Gleiche Leistung wie die Abstands-Aufgaben des Bestands, nur eingekleidet. Weil das geübte Verfahren (oben minus unten) direkt zum Ziel führt, zähle ich sie als die eine Schema-Aufgabe des Lernziels.")
neu(T, "subtrahieren", "sicherung", "transfer", W(
    "In Ort A sind es −3 °C, in Ort B sind es −11 °C. Mit welcher Rechnung findet man heraus, um wie viel Grad es in A wärmer ist als in B?",
    "(−3) − (−11)",
    [("(−11) − (−3)", "Die Reihenfolge vertauscht; das ergibt −8, also wie viel es in B wärmer wäre", -11 - (-3) == -8),
     ("(−3) + (−11)", "Die beiden Temperaturen zusammengezählt statt den Unterschied gebildet; das ergibt −14", -3 + (-11) == -14),
     ("11 − (−3)", "Das Minus vor der 11 vergessen; das ergibt 14", 11 - (-3) == 14)],
    "Um wie viel A wärmer ist, rechnet man mit Temperatur in A minus Temperatur in B: (−3) − (−11) = (−3) + 11 = 8. "
    "Probe auf dem Thermometer: Von −11 °C bis −3 °C steigt es um 8 Grad.",
    -3 - (-11) == 8 == len(range(-11, -3))), regel=PM, lehrplan=LP, idee="temperaturunterschied_modell", bauplan="h", schema=False, alt=None,
    bestand="themen subtrahieren „Um wie viel ist −6 größer als −20?“; rollend-5 „Ein Taucher ist bei −18 m. Er steigt auf −7 m. Um wie viele Meter ist er gestiegen? Rechne Ende minus Anfang.“",
    unterschied="Dort wird ausgerechnet (rollend-5 gibt den Weg vor); hier wird die passende Rechnung mit zwei negativen Zahlen gewählt, die falschen Rechnungen führen auf drei verschiedene Werte. Warum kein Schema: Der Text nennt den Weg nicht, die Optionen sind Rechnungen.")
# ═════════ ketten ═════════
neu(T, "ketten", "test", "transfer", Z(
    "Die Rechenkette 12 − (−3) + (−8) − 1 ergibt 6. Nun werden nur die Zahlen 3 und 8 vertauscht, die Rechenzeichen und Klammern bleiben stehen: 12 − (−8) + (−3) − 1. Was ergibt diese Rechenkette?",
    16, "12 - (-8) + (-3) - 1", lambda: 12 + 8 - 3 - 1,
    "Erst jede Klammer auflösen: Aus − (−8) wird + 8, aus + (−3) wird − 3. Also 12 + 8 − 3 − 1. "
    "Plus-Zahlen: 12 + 8 = 20. Minus-Zahlen: 3 + 1 = 4. 20 − 4 = 16. Vorher kam die 3 dazu und die 8 weg, jetzt kommt die 8 dazu und die 3 weg.",
    [(6, "Gedacht, Vertauschen ändere nichts; hier wandern die Rechenzeichen aber nicht mit", "12 - (-3) + (-8) - 1"),
     (0, "Die Klammern falsch aufgelöst: aus − (−8) wurde − 8", "12 - 8 - 3 - 1")]),
    regel=PM, lehrplan=LP, idee="vertauschen_ohne_zeichen", bauplan="e", schema=False, alt=None,
    bestand="themen ketten „Stimmt die Aussage? In einer Kette nur mit + und − darf man die Zahlen mit ihrem Rechenzeichen beliebig umstellen“; rollend-5 „Berechne 8 − (−5) + (−12) − 3. Weg A … Weg B …“",
    unterschied="Dort wird das Umstellen mit Rechenzeichen bestätigt oder zweimal gerechnet; hier werden nur die Zahlen getauscht, die Zeichen bleiben stehen, und man muss sehen, dass sich das Ergebnis ändert. Warum kein Schema: Wer nur die bekannte Regel „Umstellen ist erlaubt“ anwendet, landet bei 6.")
neu(T, "ketten", "korrektur", "umkehr", Z(
    "In der Rechenkette 5 − (−7) + 2 vergisst ein Kind die Klammer. Es rechnet 5 − 7 + 2. Um wie viel ist sein Ergebnis zu klein?",
    14, "(5 - (-7) + 2) - (5 - 7 + 2)", lambda: 2 * 7,
    "Richtig ist 5 − (−7) + 2 = 5 + 7 + 2 = 14. Das Kind rechnet 5 − 7 + 2 = 0. "
    "Es zieht 7 ab, statt 7 dazuzuzählen. Das macht 7 + 7 = 14 weniger.",
    [(7, "Nur einmal die 7 gezählt; das Kind zieht 7 ab statt 7 dazuzuzählen, das sind 7 und noch einmal 7", "7"),
     (0, "Das Ergebnis des Kindes genannt statt des Unterschieds", "5 - 7 + 2")]),
    regel=PM, lehrplan=LP, idee="klammer_vergessen_wirkung", bauplan="e", schema=False, alt=None,
    bestand="themen ketten (Fehlerbild) „Eine Klammer vergessen: 12 + 5 + 9 − 4 = 22 ist falsch“; rollend-12 „Ben berechnet −14 + 20 − 9 − (−6). Zeile 1 …“",
    unterschied="Dort wird der Fehler gesucht; hier ist er bekannt, und es wird seine Wirkung bestimmt (doppelter Unterschied). Warum kein Schema: Man kann beide Ketten ausrechnen, die Einsicht ist aber der doppelte Schritt in die falsche Richtung.")
neu(T, "ketten", "korrektur", "darstellung", W(
    "In einer Woche passiert mit Mias Geld Folgendes: Sie bekommt 8 €. Ihr werden 3 € Schulden erlassen. Sie gibt 5 € aus. Sie bekommt noch 2 €. Welche Rechenkette beschreibt, wie viel Geld Mia am Ende der Woche mehr hat als am Anfang?",
    "8 − (−3) − 5 + 2",
    [("8 + (−3) − 5 + 2", "Erlassen mit neuen Schulden verwechselt: aus − (−3) wurde + (−3)", 8 + (-3) - 5 + 2 != 8 - (-3) - 5 + 2),
     ("8 + (−3) + 5 + 2", "Erlassen als neue Schulden und Ausgeben als Bekommen geschrieben", 8 + (-3) + 5 + 2 != 8 - (-3) - 5 + 2),
     ("8 + (−3) + (−5) − 2", "Bei jeder Änderung nach der ersten das Rechenzeichen umgedreht", 8 + (-3) + (-5) - 2 != 8 - (-3) - 5 + 2)],
    "Bekommen ist plus: + 8 und + 2. Ausgeben ist minus: − 5. Erlassene Schulden werden abgezogen: − (−3), das wirkt wie + 3. "
    "Die Kette ist 8 − (−3) − 5 + 2 = 8 + 3 − 5 + 2 = 8. Mia hat am Ende 8 € mehr.",
    8 - (-3) - 5 + 2 == 8), regel=PM, lehrplan=LP, idee="kette_zur_geschichte", bauplan="d", schema=False, alt=None,
    bestand="themen ketten „Welche Rechnung gehört zu: Starte bei −4, gehe 6 nach rechts und dann 9 nach links?“; rollend-5 „Dein Kontostand ist −20 €. Dann kommen 85 € …“",
    unterschied="Dort werden Schritte auf der Zahlengeraden oder ein Kontostand gerechnet; hier wird eine Geschichte mit „erlassen“ in eine Kette mit Klammern übersetzt; die falschen Ketten führen auf verschiedene Werte. Warum kein Schema: Die Optionen sind Ketten, keine Werte; gefragt ist die Übersetzung.")
neu(T, "ketten", "sicherung", "einkleidung", Z(
    "Bei einem Spiel steht Ben bei −13 Punkten. Minuspunkte zählen wie negative Zahlen. In den −13 stecken 9 Minuspunkte, die er in Runde 1 auf einmal bekommen hat. Nun bekommt Ben 8 Punkte. Dann werden die 9 Minuspunkte aus Runde 1 gestrichen, sie zählen also nicht mehr. Zuletzt bekommt er 11 Minuspunkte. Wie ist sein Punktestand jetzt? Schreibe ihn als Zahl, mit Minus, wenn er unter null liegt.",
    -7, "-13 + 8 - (-9) + (-11)", lambda: (8 + 9) - (13 + 11),
    "Als Rechenkette: −13 + 8 − (−9) + (−11). Nach den 8 Punkten steht Ben bei −5. Die gestrichenen Minuspunkte aus Runde 1 werden abgezogen, das wirkt wie plus 9. Neue Minuspunkte sind plus (−11), also minus 11. "
    "Plus-Zahlen: 8 + 9 = 17. Minus-Zahlen: 13 + 11 = 24. 17 − 24 = −7. Ben hat jetzt −7 Punkte.",
    [(-25, "Die gestrichenen Minuspunkte auch abgezogen: aus − (−9) wurde − 9", "-13 + 8 - 9 - 11"),
     (15, "Die neuen Minuspunkte dazugezählt: aus + (−11) wurde + 11", "-13 + 8 + 9 + 11")], einheit="Punkte"),
    form="verfahren_waehlen", regel=PM, lehrplan=LP, idee="kette_sammeln", bauplan="h", schema=True, alt=None,
    bestand="themen ketten „Berechne −3 − 18 − (−11) + (−40).“; „Ein Aufzug startet in Stockwerk 2. Er fährt 5 Stockwerke nach unten …“",
    unterschied="Gleiche Leistung wie die Rechenketten des Bestands, in eine Punkte-Geschichte mit „gestrichen“ gekleidet. Ich zähle sie als die eine Schema-Aufgabe des Lernziels (geübtes Verfahren: Kette aufschreiben, Klammern auflösen, sammeln).")
neu(T, "ketten", "sicherung", "begruenden", W(
    "Drei der vier Rechenketten haben dasselbe Ergebnis. Welche Rechenkette hat ein anderes Ergebnis?",
    "128 − 347 + (−59)",
    [("347 − 128 + (−59)", "Für anders gehalten, weil sie vorne steht; sie ist die Ausgangskette, die anderen sind aus ihr umgestellt", 347 - 128 + (-59) == 347 + (-59) - 128),
     ("347 + (−59) − 128", "Für anders gehalten, weil die Klammerzahl jetzt in der Mitte steht; jede Zahl ist aber mit ihrem Rechenzeichen umgezogen", 347 + (-59) - 128 == 347 - 128 + (-59)),
     ("(−59) − 128 + 347", "Für anders gehalten, weil die Kette mit einer negativen Zahl beginnt; auch hier hat jede Zahl ihr Rechenzeichen behalten", -59 - 128 + 347 == 347 - 128 + (-59))],
    "In einer Kette mit Plus und Minus darf man jede Zahl mit ihrem Rechenzeichen an eine andere Stelle setzen. In drei Ketten heißt es jedes Mal + 347, − 128 und + (−59). "
    "Nur in 128 − 347 + (−59) haben 347 und 128 ihre Rechenzeichen getauscht: + 128 und − 347. Diese Kette ergibt −278, die anderen 160.",
    len({347 - 128 + (-59), 347 + (-59) - 128, -59 - 128 + 347}) == 1 and 128 - 347 + (-59) != 347 - 128 + (-59)), regel=PM, lehrplan=LP, idee="umstellen_mit_zeichen", bauplan="g", schema=False, alt=None,
    bestand="themen ketten „Stimmt die Aussage? In einer Kette nur mit + und − darf man die Zahlen mit ihrem Rechenzeichen beliebig umstellen“; „Berechne geschickt: (−17) + 43 + 17 − 7“",
    unterschied="Dort wird die Regel bestätigt oder zum geschickten Rechnen benutzt; hier wird sie auf vier Ketten mit dreistelligen Zahlen angewendet, wo Ausrechnen mühsam ist und das Erkennen der mitgewanderten Zeichen schneller. Warum kein Schema: Kein geübtes Format; die Einsicht ist der kurze Weg.")
# ═════════ verstehen ═════════
neu(T, "verstehen", "test", "parameter", Z(
    "Aussage: „Zieht man von −5 eine ganze Zahl ab, ist das Ergebnis kleiner als −5.“ Für manche Zahlen stimmt die Aussage nicht. Welches ist die größte Zahl, die ein Gegenbeispiel ist? Erlaubt sind alle ganzen Zahlen, also auch 0 und negative Zahlen.",
    0, "0", lambda: max(x for x in range(-100, 101) if not (-5 - x < -5)),
    "Für 1, 2, 3, … stimmt die Aussage: −5 − 1 = −6 ist kleiner als −5. Für 0 kommt −5 − 0 = −5 heraus, das ist nicht kleiner als −5, sondern gleich. "
    "Also ist 0 ein Gegenbeispiel. Negative Zahlen sind auch Gegenbeispiele, zum Beispiel −5 − (−1) = −4, aber sie sind kleiner als 0. Das größte Gegenbeispiel ist 0.",
    [(-1, "Die 0 nicht als Gegenbeispiel gezählt; zieht man 0 ab, bleibt aber −5 stehen, und das ist nicht kleiner als −5", "-1"),
     (-5, "Nur Zahlen als Gegenbeispiel gezählt, bei denen das Ergebnis mindestens 0 ist; die größte davon ist −5", "-5")]),
    regel=PM, lehrplan=LP, idee="groesstes_gegenbeispiel", bauplan="f", schema=False, alt=None,
    bestand="themen verstehen (Test) „Stimmt diese Aussage immer? Sind a und b negativ, dann ist auch a − b negativ.“; rollend-5 „Kim behauptet: a − 7 ist immer negativ. Für welche kleinste Zahl a …“",
    unterschied="Dort wird mit Buchstaben gearbeitet oder die Grenze bei einer Aussage über das Vorzeichen gesucht; hier ohne Buchstaben die Grenze der Gegenbeispiele, einschließlich des Grenzfalls „gleich ist nicht kleiner“. Warum kein Schema: Man muss die Gegenbeispiele als Bereich sehen und den Grenzfall prüfen.")
neu(T, "verstehen", "korrektur", "umkehr", W(
    "Aussage: „Zieht man von einer der Zahlen 1, 2, 3, … die Zahl 3 ab, hat das Ergebnis einen kleineren Betrag als die Zahl vorher.“ Welche Zahl ist ein Gegenbeispiel?",
    "Die Zahl 1",
    [("Die Zahl 2", "Gedacht, ein negatives Ergebnis sei schon ein Gegenbeispiel; 2 − 3 = −1, der Betrag 1 ist aber kleiner als 2", abs(2 - 3) < 2),
     ("Die Zahl 4", "Gedacht, ab 4 werde der Betrag größer; 4 − 3 = 1 hat den Betrag 1, kleiner als 4", abs(4 - 3) < 4),
     ("Die Zahl 9", "Eine große Zahl gewählt, weil man viel abzieht; 9 − 3 = 6 hat den Betrag 6, kleiner als 9", abs(9 - 3) < 9)],
    "Prüfe jede Zahl. 1 − 3 = −2, der Betrag ist 2, und 2 ist größer als 1: Hier wird der Betrag größer. Also ist 1 ein Gegenbeispiel. "
    "Bei 2 ist der Betrag von −1 gleich 1, kleiner als 2. Bei 4 und 9 ist das Ergebnis positiv und kleiner als die Zahl.",
    abs(1 - 3) > 1), regel=PM, lehrplan=LP, idee="gegenbeispiel_mit_betrag", bauplan="c", schema=False, alt=None,
    bestand="themen verstehen „Aussage: Ist a positiv und b negativ, dann ist a + b negativ. Welches Zahlenpaar ist ein Gegenbeispiel?“; „Stimmt diese Aussage immer? Ist a kleiner als b, dann ist auch |a| kleiner als |b|.“",
    unterschied="Dort werden Zahlenpaare für Buchstaben geprüft; hier wird eine einzelne Zahl gesucht, und nur die kleinste Zahl widerlegt die Aussage; das Ablenk-Paar 2 (negatives Ergebnis, aber kleinerer Betrag) prüft, ob Betrag und Lage getrennt werden. Warum kein Schema: Jede Option muss gedeutet werden; kein Bestandsformat mit einzelnen Zahlen.")
neu(T, "verstehen", "korrektur", "umkehr", W(
    "Lina prüft die Aussage: „Die Gegenzahl einer Zahl ist immer kleiner als die Zahl selbst.“ Sie findet drei Beispiele, bei denen es stimmt: 5, 12 und 30. Welche Antwort stimmt?",
    "Die Aussage ist falsch: Bei −4 ist die Gegenzahl 4 größer.",
    [("Die Aussage stimmt immer: Bei 5, 12 und 30 ist die Gegenzahl kleiner.", "Gedacht, passende Beispiele beweisen eine „immer“-Aussage", -(-4) > -4),
     ("Man weiß es nicht: Man müsste noch viel mehr Zahlen prüfen.", "Nicht gesehen, dass ein einziges Gegenbeispiel genügt", -(-4) > -4),
     ("Die Aussage stimmt bis 30: Danach hat Lina nicht geprüft.", "Gedacht, die Aussage hänge von der Größe der Zahl ab; sie scheitert aber an negativen Zahlen", -(-4) > -4 and -(31) < 31)],
    "Ein Gegenbeispiel genügt, um eine Aussage zu widerlegen. Bei −4 ist die Gegenzahl 4, und 4 ist größer als −4. "
    "Also stimmt die Aussage nicht immer. Linas drei Beispiele sind richtig, beweisen aber nichts für alle Zahlen.",
    -(-4) > -4), regel=PM, lehrplan=LP, idee="beispiele_beweisen_nicht", bauplan="a", schema=False, alt=None,
    bestand="themen verstehen „Jemand prüft … mit a = −4 und b = 10 und sagt: Passt, also …“; Erklärung verstehen „Bei 5 und 3 stimmt die Aussage zufällig“",
    unterschied="Dort prüft jemand mit einem Zahlenpaar für Buchstaben; hier mit drei einzelnen Zahlen ohne Buchstaben, und gefragt ist, was daraus folgt (richtig, unentschieden, falsch, nur teilweise). Warum kein Schema: Gefragt ist das Urteil über den Beweis, nicht eine Rechnung.")
neu(T, "verstehen", "sicherung", "mehrschritt", Z(
    "Aussage: „Addiert man 6 zu einer Zahl, liegt das Ergebnis rechts von 0.“ Wie viele der Zahlen −10, −8, −6, −4, −2 und 0 sind Gegenbeispiele?",
    3, "3", lambda: sum(1 for x in (-10, -8, -6, -4, -2, 0) if not (x + 6 > 0)),
    "Prüfe jede Zahl. −10 + 6 = −4 und −8 + 6 = −2 liegen links von 0: Gegenbeispiele. −6 + 6 = 0 liegt nicht rechts von 0: auch ein Gegenbeispiel. "
    "−4 + 6 = 2, −2 + 6 = 4 und 0 + 6 = 6 liegen rechts von 0. Es sind 3 Gegenbeispiele.",
    [(2, "Die −6 nicht gezählt; mit ihr landet man genau auf der 0, und die liegt nicht rechts von 0", "3 - 1"),
     (4, "Auch −4 gezählt, weil −4 noch weiter links ist als −2", "3 + 1")]),
    form="viele_antworten", regel=PM, lehrplan=LP, idee="gegenbeispiele_zaehlen", bauplan="f", schema=True, alt=None,
    bestand="themen verstehen „Wird es um 5 Grad kälter, ist die neue Temperatur negativ. Bei welcher Starttemperatur stimmt das nicht?“",
    unterschied="Dort wird ein Gegenbeispiel gewählt; hier werden alle Gegenbeispiele unter sechs Zahlen gezählt, mit dem Grenzfall 0. Weil man jede Zahl der Reihe nach einsetzt, zähle ich sie als die eine Schema-Aufgabe des Lernziels.")
neu(T, "verstehen", "sicherung", "begruenden", W(
    "Für welche Aussage ist die Zahl −3 ein Gegenbeispiel?",
    "Jede Zahl ist größer als ihre Gegenzahl.",
    [("Jede Zahl ist kleiner als 0.", "Eine falsche Aussage gewählt; bei −3 stimmt sie aber, −3 ist kleiner als 0. Ein Gegenbeispiel wäre 2", -3 < 0),
     ("Der Betrag jeder Zahl ist mindestens 0.", "Diese Aussage stimmt für jede Zahl, auch für −3 (Betrag 3)", all(abs(z) >= 0 for z in range(-50, 51))),
     ("Jede Zahl plus 3 ergibt mindestens 0.", "Den Grenzfall übersehen: (−3) + 3 = 0 ist mindestens 0, bei −3 stimmt die Aussage; erst −4 widerlegt sie", -3 + 3 >= 0 and -4 + 3 < 0)],
    "Ein Gegenbeispiel ist ein Fall, in dem die Aussage nicht stimmt. Die Gegenzahl von −3 ist 3, und −3 ist nicht größer als 3. Also ist −3 ein Gegenbeispiel zu „Jede Zahl ist größer als ihre Gegenzahl“. "
    "Bei den anderen Aussagen stimmt es für −3: −3 ist kleiner als 0, der Betrag 3 ist mindestens 0, und (−3) + 3 = 0.",
    not (-3 > 3)), regel=PM, lehrplan=LP, idee="aussage_zum_gegenbeispiel", bauplan="c", schema=False, alt=None,
    bestand="themen verstehen „Das Paar a = −5, b = 2 ist ein Gegenbeispiel. Zu welcher Aussage?“",
    unterschied="Dort ist ein Zahlenpaar für Buchstaben gegeben; hier eine einzelne Zahl, und unter den Ablenkern ist eine falsche Aussage, die bei −3 trotzdem stimmt (falsch ist nicht dasselbe wie widerlegt) sowie ein Grenzfall. Warum kein Schema: Man muss zwischen „Aussage falsch“ und „durch −3 widerlegt“ unterscheiden.")
