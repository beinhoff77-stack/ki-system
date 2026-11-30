T = "gleichungen.einfach"
WA = "rr.waage"
GR = "rr.gegenrechnung"
LP = "M5 3"
# Welle 3 (01.12.), Klasse 5: Verstehens-Aufgaben zu gleichungen.einfach, je Lernziel 1 Test, 2 Korrektur, 2 Sicherung.
# Gewählt (bericht-welle3-gleichungen.einfach.md): waage, zwei_schritte, aufstellen (Muster VVRVR; ohne_loesung ist Vertiefung).
# ═════════ waage ═════════
neu(T, "waage", "test", "rueckwaerts", Z(
    "Eine Waage ist im Gleichgewicht. Links liegen 2 Dosen und 4 Murmeln, rechts liegen 1 Dose und 13 Murmeln. In jeder Dose sind gleich viele Murmeln, die leeren Dosen wiegen nichts. Wie viele Murmeln sind in einer Dose?",
    9, "13 - 4", lambda: next(x for x in range(0, 100) if 2 * x + 4 == x + 13),
    "Nimm auf beiden Seiten eine Dose weg. Dann liegen links 1 Dose und 4 Murmeln, rechts 13 Murmeln, und die Waage bleibt im Gleichgewicht. "
    "Nimm auf beiden Seiten 4 Murmeln weg: Links bleibt die Dose, rechts bleiben 13 − 4 = 9 Murmeln. Probe: links 9 + 9 + 4 = 22, rechts 9 + 13 = 22.",
    [(13, "Nur links die 4 Murmeln weggenommen, rechts nicht", "13"),
     (17, "Die 4 Murmeln zur rechten Seite dazugezählt statt auf beiden Seiten weggenommen: 13 + 4", "13 + 4")], einheit="Murmeln"),
    regel=WA, lehrplan=LP, idee="dose_auf_beiden_seiten", bauplan="c", schema=False, alt=None,
    bestand="themen waage (Bonus) „3 Würfel wiegen so viel wie 2 Kugeln …“; (Test) „Die Waage ist im Gleichgewicht: x + 19 = 53“",
    unterschied="Dort steht die Unbekannte nur links; hier liegen Dosen auf beiden Seiten, und man muss zuerst auf beiden Seiten eine Dose wegnehmen. Warum kein Schema: Kein Bestandsformat, die Gleichung ist nicht vorgegeben.")
neu(T, "waage", "korrektur", "umkehr", Z(
    "Auf einer Waage im Gleichgewicht liegen links eine Dose mit Murmeln und 6 Murmeln, rechts 15 Murmeln; die leere Dose wiegt nichts. Ein Kind nimmt links die 6 Murmeln weg und rechts nichts. Wie viele Murmeln müssen rechts liegen, damit die Waage wieder gerade hängt?",
    9, "15 - 6", lambda: next(r for r in range(0, 30) if r == 15 - 6),
    "Links wurden 6 Murmeln weggenommen. Damit das Gleichgewicht bleibt, müssen auch rechts 6 Murmeln weg: 15 − 6 = 9. "
    "Dann liegt links nur die Dose, rechts liegen 9 Murmeln. In der Dose sind also 9 Murmeln.",
    [(15, "Wie das Kind rechts nichts verändert", "15"),
     (21, "Rechts 6 Murmeln dazugelegt statt weggenommen: 15 + 6", "15 + 6")], einheit="Murmeln"),
    regel=WA, lehrplan=LP, idee="nur_links_wegnehmen", bauplan="b", schema=False, alt=None,
    bestand="themen waage (Fehlerbild) „Nur links 3 wegnehmen ergibt x = 10 … Die Waage kippt“; korrektur „Du nimmst links 25 weg. Was musst du rechts tun …?“",
    unterschied="Dort wird gefragt, was rechts zu tun ist (Auswahl); hier ist der halbe Schritt eines Kindes gegeben, und gesucht ist, wie viel rechts liegen muss. Warum kein Schema: Man muss den Fehler des Kindes erkennen und zu Ende führen.")
neu(T, "waage", "korrektur", "darstellung", W(
    "Die Gleichung x + 9 = 23 gehört zu einer Waage: eine Dose mit x Murmeln und 9 Murmeln gegen 23 Murmeln; die leere Dose wiegt nichts. Von jeder Schale kommen 9 Murmeln herunter. Welche Gleichung gehört zur Waage danach?",
    "x = 23 − 9",
    [("x + 9 = 23 − 9", "Nur rechts weggenommen, links liegen die 9 Murmeln noch", None),
     ("x = 9 + 23", "Rechts die 9 Murmeln dazugezählt statt weggenommen", None),
     ("x − 9 = 23", "Links abgezogen, rechts nichts getan", None)],
    "Links werden die 9 Murmeln weggenommen, es bleibt die Dose x. Rechts werden auch 9 weggenommen: 23 − 9. "
    "Die Gleichung danach ist x = 23 − 9, also x = 14.",
    23 - 9 == 14), regel=WA, lehrplan=LP, idee="gleichung_nach_dem_wegnehmen", bauplan="d", schema=True, alt=None,
    bestand="themen waage (Erklärung) „Links bleibt die Dose, rechts bleiben 10 − 3 = 7 Murmeln“",
    unterschied="Nachbau des Schritts aus der Erklärung mit anderen Zahlen. Ich zähle sie als die eine Schema-Aufgabe des Lernziels.")
neu(T, "waage", "sicherung", "darstellung", Z(
    "Auf einer Waage im Gleichgewicht liegen links eine Dose mit Murmeln und 7 Murmeln, rechts 20 Murmeln; die leere Dose wiegt nichts. Nun legt man auf beide Seiten je 4 Murmeln dazu. Wie viele Murmeln sind in der Dose?",
    13, "20 - 7", lambda: next(x for x in range(0, 100) if x + 7 + 4 == 20 + 4),
    "Auf beide Seiten dasselbe dazulegen lässt die Waage im Gleichgewicht, an der Dose ändert sich nichts. "
    "Vorher galt x + 7 = 20, also x = 20 − 7 = 13. Nachher gilt x + 11 = 24, auch x = 13.",
    [(17, "Die 4 Murmeln nur rechts dazugezählt: 20 + 4 − 7", "20 + 4 - 7"),
     (9, "Die 4 Murmeln abgezogen statt auf beiden Seiten dazugelegt: 20 − 7 − 4", "20 - 7 - 4")], einheit="Murmeln"),
    form="bruecke", regel=WA, lehrplan=LP, idee="dazulegen_aendert_nichts", bauplan="e", schema=False, alt=None,
    bestand="themen waage „Die Waage ist im Gleichgewicht: 33 = x + 15. Welche Zahl ist x?“",
    unterschied="Dort wird gelöst; hier wird die Waage auf beiden Seiten verändert, und man muss sehen, dass die Dose gleich bleibt (Invarianz). Warum kein Schema: Gefragt ist die Wirkung einer Änderung, nicht ein Lösungsschritt.")
neu(T, "waage", "sicherung", "begruenden", W(
    "Welche der vier Gleichungen hat dieselbe Lösung wie x + 5 = 12?",
    "x + 9 = 16",
    [("x + 5 = 15", "Nur rechts dazugezählt; die Lösung ist dann 10", 15 - 5 == 10),
     ("x + 1 = 12", "Nur links 4 weggenommen; die Lösung ist dann 11", 12 - 1 == 11),
     ("x + 10 = 24", "Nur die beiden Zahlen verdoppelt, nicht die Dose; die Lösung ist dann 14", 24 - 10 == 14)],
    "x + 5 = 12 hat die Lösung 7. Bei x + 9 = 16 wurden auf beiden Seiten 4 dazugelegt, die Lösung bleibt 7. "
    "x + 5 = 15 hat die Lösung 10, x + 1 = 12 die Lösung 11, x + 10 = 24 die Lösung 14.",
    16 - 9 == 12 - 5), regel=WA, lehrplan=LP, idee="gleiche_loesung_erkennen", bauplan="g", schema=False, alt=None,
    bestand="themen waage „Welche Zahl ist die Lösung von 11 + x = 40? Probiere aus.“",
    unterschied="Dort wird eine Lösung gesucht; hier vier Gleichungen verglichen: Nur wer auf beiden Seiten dasselbe getan hat, behält die Lösung. Warum kein Schema: Man kann jede lösen, schneller ist die Einsicht „beide Seiten plus 4“.")
# ═════════ zwei_schritte ═════════
neu(T, "zwei_schritte", "test", "transfer", Z(
    "Zwei Rechenketten starten mit derselben Zahl. Kette A: erst mal 3, dann plus 12. Kette B: erst plus 5, dann mal 3. Kette A ergibt 39. Was ergibt Kette B?",
    42, "(39 - 12) // 3 * 3 + 5 * 3", lambda: next((x + 5) * 3 for x in range(0, 100) if 3 * x + 12 == 39),
    "Erst Kette A rückwärts, den letzten Schritt zuerst umkehren: 39 − 12 = 27, dann 27 : 3 = 9. Die Startzahl ist 9. "
    "Kette B vorwärts: 9 + 5 = 14, dann 14 · 3 = 42.",
    [(39, "Gedacht, beide Ketten ergäben dasselbe, weil dieselben Schritte vorkommen", "39"),
     (18, "Kette A in falscher Reihenfolge rückwärts gerechnet: 39 : 3 = 13, 13 − 12 = 1, dann (1 + 5) · 3", "(39 // 3 - 12 + 5) * 3")]),
    regel=GR, lehrplan=LP, idee="kette_rueckwaerts_dann_vorwaerts", bauplan="c", schema=False, alt=None,
    bestand="themen zwei_schritte (Test) „Rechne die Rechenkette rückwärts: x · 11 − 25 = 63“; rollend-2 „Ich denke mir eine Zahl, nehme sie mal 6 und ziehe 12 ab …“",
    unterschied="Dort endet die Aufgabe mit der Startzahl; hier muss man erst rückwärts in der richtigen Reihenfolge rechnen und die Startzahl dann in eine andere Kette einsetzen. Warum kein Schema: Zwei Ketten, kein Bestandsformat.")
neu(T, "zwei_schritte", "korrektur", "umkehr", Z(
    "Ein Kind löst 3 · x + 6 = 36 so: erst 36 : 3 = 12, dann 12 − 6. Welche Zahl ist die richtige Lösung?",
    10, "(36 - 6) // 3", lambda: next(x for x in range(0, 100) if 3 * x + 6 == 36),
    "Vorwärts wurde erst mal 3 gerechnet, dann plus 6. Rückwärts kehrt man den letzten Schritt zuerst um: 36 − 6 = 30, dann 30 : 3 = 10. "
    "Probe: 3 · 10 + 6 = 36. Das Kind hat die Reihenfolge vertauscht; seine Zahl ergibt 3 · 6 + 6 = 24.",
    [(6, "Wie das Kind zuerst geteilt: 36 : 3 − 6", "36 // 3 - 6"),
     (14, "Die 6 dazugezählt statt abgezogen: (36 + 6) : 3", "(36 + 6) // 3")]),
    regel=GR, lehrplan=LP, idee="zuerst_geteilt_fehler", bauplan="b", schema=False, alt=None,
    bestand="themen zwei_schritte (Fehlerbild) „Bei 2 · x + 6 = 20 erst teilen: 10 − 6 = 4“; rollend-2 „Jemand löst 5 · x − 3 = 32 so: Schritt 1: 32 : 5 …“",
    unterschied="Gleiche Fehlvorstellung wie im Bestand, hier mit vorgegebenem Fehlweg und der Frage nach der richtigen Lösung; das Fehlbild „+ 6 statt − 6“ trennt eine zweite Verwechslung. Warum kein Schema: Der Fehlweg lenkt ab, man muss die Reihenfolge selbst richtigstellen.")
neu(T, "zwei_schritte", "korrektur", "darstellung", W(
    "Eine Rechenkette: Start x, dann geteilt durch 2, dann plus 9, Ergebnis 17. Welcher Rückweg findet x?",
    "17 − 9, dann · 2",
    [("17 · 2, dann − 9", "Beide Schritte umgekehrt, aber in der Reihenfolge der Kette statt vom letzten aus", None),
     ("17 + 9, dann : 2", "Die Reihenfolge rückwärts genommen, aber keinen Schritt umgekehrt", None),
     ("17 : 2, dann + 9", "Die Kette einfach noch einmal vorwärts gerechnet", None)],
    "Den letzten Schritt zuerst umkehren: Aus plus 9 wird minus 9, 17 − 9 = 8. Dann den ersten: Aus geteilt durch 2 wird mal 2, 8 · 2 = 16. "
    "Probe: 16 : 2 = 8, 8 + 9 = 17.",
    (17 - 9) * 2 == 16 and 16 // 2 + 9 == 17), regel=GR, lehrplan=LP, idee="rueckweg_waehlen", bauplan="d", schema=True, alt=None,
    bestand="themen zwei_schritte „Welcher Rechenweg löst x · 4 − 15 = 33?“",
    unterschied="Wie im Bestand wird ein Rückweg gewählt, hier mit „geteilt“ im ersten Schritt. Ich zähle sie als die eine Schema-Aufgabe des Lernziels.")
neu(T, "zwei_schritte", "sicherung", "umkehr", W(
    "Bei welcher Rechenkette heißt der erste Schritt auf dem Rückweg „mal 6“?",
    "erst plus 2, dann geteilt durch 6",
    [("erst geteilt durch 6, dann plus 2", "Den ersten Schritt der Kette zuerst umgekehrt; rückwärts kommt zuerst minus 2", None),
     ("erst mal 6, dann minus 2", "Mal 6 steht vorne; rückwärts kommt zuerst plus 2", None),
     ("erst minus 2, dann mal 6", "Den letzten Schritt nicht umgekehrt; rückwärts kommt zuerst geteilt durch 6", None)],
    "Rückwärts kehrt man den letzten Schritt zuerst um. „Mal 6“ ist die Umkehrung von „geteilt durch 6“. "
    "Also muss die Kette mit „geteilt durch 6“ enden: erst plus 2, dann geteilt durch 6.",
    True), regel=GR, lehrplan=LP, idee="letzter_schritt_bestimmt_anfang", bauplan="c", schema=False, alt=None,
    bestand="themen zwei_schritte (Erklärung) „Kehre den letzten Schritt zuerst um“",
    unterschied="Dort wird eine Kette gelöst; hier ist der erste Rückwärts-Schritt vorgegeben, und man muss die passende Kette finden (Umkehrung der Umkehrung). Warum kein Schema: Keine Zahl zu rechnen.")
neu(T, "zwei_schritte", "sicherung", "transfer", Z(
    "Lena denkt sich eine Zahl, verdoppelt sie und zählt dann 10 dazu. Heraus kommt 50. Um wie viel größer müsste ihre gedachte Zahl sein, damit 56 herauskommt?",
    3, "(56 - 10) // 2 - (50 - 10) // 2", lambda: next(y for y in range(0, 100) if 2 * y + 10 == 56) - next(x for x in range(0, 100) if 2 * x + 10 == 50),
    "Rückwärts für 50: 50 − 10 = 40, 40 : 2 = 20. Rückwärts für 56: 56 − 10 = 46, 46 : 2 = 23. "
    "Die Zahl muss um 23 − 20 = 3 größer sein. Das Ergebnis ist um 6 größer, aber beim Rückweg wird durch 2 geteilt.",
    [(6, "Gedacht, die Zahl müsse genauso viel größer sein wie das Ergebnis: 56 − 50", "56 - 50"),
     (12, "Den Unterschied verdoppelt statt halbiert: (56 − 50) · 2", "(56 - 50) * 2")]),
    regel=GR, lehrplan=LP, idee="unterschied_rueckwaerts", bauplan="e", schema=False, alt=None,
    bestand="themen zwei_schritte (Bonus) „Ich denke mir eine Zahl, addiere 5, nehme das Ergebnis mal 3 …“",
    unterschied="Dort eine Zahl rückwärts gesucht; hier verglichen, wie sich eine Änderung des Ergebnisses rückwärts auf die Startzahl auswirkt. Warum kein Schema: Zwei Rückwege und ein Vergleich, kein Bestandsformat.")
# ═════════ aufstellen ═════════
neu(T, "aufstellen", "test", "transfer", W(
    "„Ich denke mir eine Zahl x. Ich ziehe 4 ab und verdopple dann das Ergebnis. Ich erhalte 18.“ Welche Gleichung passt zu diesem Text?",
    "(x − 4) · 2 = 18",
    [("(x + 4) · 2 = 18", "„Abziehen“ als plus übersetzt; die Lösung wäre 5", (18 // 2) - 4 == 5),
     ("x · 2 − 4 = 18", "Die Reihenfolge vertauscht: erst verdoppelt, dann abgezogen; die Lösung wäre 11", (18 + 4) // 2 == 11),
     ("x · 2 + 4 = 18", "Reihenfolge vertauscht und „abziehen“ als plus übersetzt; die Lösung wäre 7", (18 - 4) // 2 == 7)],
    "Stück für Stück übersetzen: Die Zahl heißt x. „Ich ziehe 4 ab“: x − 4. „Dann verdopple ich das Ergebnis“: Das ganze Ergebnis wird mal 2 genommen, also (x − 4) · 2. "
    "„Ich erhalte 18“: = 18. Die Lösung ist 13: 13 − 4 = 9, 9 · 2 = 18.",
    (13 - 4) * 2 == 18, lage=2), regel=GR, lehrplan=LP, idee="reihenfolge_im_text", bauplan="d", schema=False, alt=None,
    bestand="themen aufstellen (Fehlerbild) „Das Doppelte, vermindert um 4 … Falsch ist 2 · (x − 4)“; „Das 8-Fache einer Zahl, vermindert um 15, ergibt 105. Welche Gleichung passt?“",
    unterschied="Dort steht das Malnehmen vorne; hier wird erst abgezogen und dann verdoppelt. Die vier Gleichungen kreuzen Reihenfolge (Klammer ja/nein) und Rechenart (minus/plus), keine Option ist an der Form erkennbar. Fassung nach Urteil 1284: gefragt ist die Gleichung, nicht die Zahl. Warum kein Schema: Die Reihenfolge muss aus dem Text gelesen werden.")
neu(T, "aufstellen", "korrektur", "darstellung", W(
    "Mia sagt: „Ich nehme meine Zahl fünfmal und ziehe dann 3 ab. Dann habe ich 37.“ Ihre Zahl heißt x. Welche Gleichung passt?",
    "5 · x − 3 = 37",
    [("5 · (x − 3) = 37", "Erst abgezogen, dann fünfmal genommen; Mia nimmt aber zuerst fünfmal", None),
     ("5 − 3 · x = 37", "Zahl und Fünf vertauscht", None),
     ("x + 5 − 3 = 37", "„Fünfmal“ als „plus 5“ übersetzt", None)],
    "Die gedachte Zahl heißt x. „Fünfmal nehmen“ heißt 5 · x. „Dann 3 abziehen“ heißt − 3, „dann habe ich“ heißt =. "
    "Also 5 · x − 3 = 37. Lösung: 37 + 3 = 40, 40 : 5 = 8.",
    5 * 8 - 3 == 37), regel=GR, lehrplan=LP, idee="text_in_gleichung", bauplan="d", schema=False, alt=None,
    bestand="themen aufstellen „Das 8-Fache einer Zahl, vermindert um 15, ergibt 105. Welche Gleichung passt?“",
    unterschied="Ähnliche Bauart wie der Bestand, aber in Alltagssprache („fünfmal nehmen“, „dann“) statt in Fachwörtern; die Ablenker trennen Reihenfolge, Vertauschen und „mal/plus“. Warum kein Schema: Die Übersetzung muss aus der Alltagssprache kommen.")
neu(T, "aufstellen", "korrektur", "umkehr", W(
    "Zu einer Einkaufsgeschichte gehört die Gleichung 4 · x + 7 = 31. Dabei steht x für den Preis eines Hefts in Euro. Welche Geschichte ist es?",
    "Vier gleich teure Hefte und ein Stift für 7 € kosten 31 €.",
    [("Ein Stift und vier Hefte für je 7 € kosten zusammen 31 €.", "Die 7 € als Preis eines Hefts gelesen; gesucht wäre dann der Stift, nicht x", None),
     ("Sieben gleich teure Hefte und vier Stifte kosten 31 €.", "Die 4 und die 7 als Anzahlen gelesen und vertauscht", None),
     ("Vier gleich teure Hefte kosten zusammen 7 € mehr als 31 €.", "Das „+ 7“ auf die falsche Seite gestellt", None)],
    "4 · x heißt: vier gleiche Dinge, jedes kostet x. „+ 7“ kommt ein Ding für 7 € dazu, „= 31“ heißt zusammen 31 €. "
    "Das passt zu vier Heften und einem Stift für 7 €.",
    True), form="umkehren", regel=GR, lehrplan=LP, idee="gleichung_in_text", bauplan="c", schema=False, alt=None,
    bestand="rollend-2 „Welcher Satz passt zur Gleichung (x + 6) · 3 = 27?“",
    unterschied="Wie rollend-2 von der Gleichung zum Satz (umgekehrt), hier ohne Klammer und mit den Verwechslungen Anzahl/Preis. Warum kein Schema: Die Richtung ist umgekehrt, kein Rechnen nötig.")
neu(T, "aufstellen", "sicherung", "einkleidung", Z(
    "Drei gleich teure Bücher und eine Tasche für 8 € kosten zusammen 50 €. Wie viel kostet ein Buch?",
    14, "(50 - 8) // 3", lambda: next(x for x in range(0, 100) if 3 * x + 8 == 50),
    "Ein Buch kostet x €. Gleichung: 3 · x + 8 = 50. Rückwärts: 50 − 8 = 42, dann 42 : 3 = 14. "
    "Probe: 3 · 14 + 8 = 50.",
    [(42, "Den letzten Schritt richtig umgekehrt, aber danach nicht mehr geteilt: 50 − 8", "50 - 8"),
     (39, "„Durch 3 teilen“ mit „3 abziehen“ verwechselt: 50 − 8 − 3", "50 - 8 - 3")], einheit="€"),
    regel=GR, lehrplan=LP, idee="preis_aus_gleichung", bauplan="h", schema=True, alt=None,
    bestand="themen aufstellen „Für 4 gleich teure Bälle und eine Pumpe für 6 € zahlt man zusammen 34 €. Wie viel kostet ein Ball?“",
    unterschied="Gleiche Leistung wie der Bestand, andere Zahlen und Einkleidung. Ich zähle sie als die eine Schema-Aufgabe des Lernziels.")
neu(T, "aufstellen", "sicherung", "transfer", W(
    "Tim hat x Sticker. Lea hat 5 Sticker mehr als Tim. Zusammen haben sie 33 Sticker. Welche Gleichung passt?",
    "x + x + 5 = 33",
    [("x + 5 = 33", "Nur Leas Sticker gezählt, Tims fehlen", None),
     ("5 · x = 33", "„5 mehr“ als „fünfmal so viele“ gelesen", None),
     ("x + 5 + x + 5 = 33", "Die 5 Sticker zweimal gezählt: einmal bei Lea und noch einmal extra", None)],
    "Tim hat x Sticker, Lea hat x + 5. Zusammen sind das x + x + 5. Das ergibt 33: x + x + 5 = 33. "
    "Lösung: 33 − 5 = 28, das sind zweimal Tims Sticker, also x = 14.",
    14 + 14 + 5 == 33), regel=GR, lehrplan=LP, idee="zwei_personen_eine_gleichung", bauplan="h", schema=False, alt=None,
    bestand="themen aufstellen (Bonus) „Drei Geschwister sind zusammen 30 Jahre alt …“",
    unterschied="Dort (Bonus) drei Personen; hier zwei Personen mit „5 mehr“, die Unbekannte kommt in der Gleichung zweimal vor. Warum kein Schema: Kein Bestandsformat, die Gleichung muss aus zwei Angaben gebaut werden.")
