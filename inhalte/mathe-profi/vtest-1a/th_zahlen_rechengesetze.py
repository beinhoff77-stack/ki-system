from fractions import Fraction as F
T = "zahlen.rechengesetze"
RR, RT, RA, RG = "rr.reihenfolge", "rr.tauschen", "rr.ausmultiplizieren", "rr.gegenrechnung"
LAGE_053 = 0   # feste Lage der richtigen Option, damit die Lagen der übrigen Aufgaben unverändert bleiben (W1-4)
OU = "Kein Eintrag im Regelkatalog trägt das Überschlagen und Runden (id.zahlen.buendeln betrifft den Stellenwert, nicht den Überschlag)."
# Runde VT1A nach Vorprüfung W1: je Lernziel 5 Aufgaben (1 Test, 2 Korrektur, 2 Sicherung). Felder wie in th_zahlen_potenzen_basis.py.
# ═════════ klammern ═════════
neu(T, "klammern", "test", "parameter", Z(
    "Von einer Zahl, die größer als 10 000 ist, wird zuerst 4 800 abgezogen und danach 650 addiert. Nun setzt jemand ein Klammerpaar um 4 800 + 650 und rechnet: die Zahl − (4 800 + 650). Um wie viel ist das Ergebnis mit Klammer kleiner als das Ergebnis ohne Klammer?",
    1300, "2 * 650", lambda: (20000 - 4800 + 650) - (20000 - (4800 + 650)),
    "Ohne Klammer wird 4 800 abgezogen und 650 addiert. Mit Klammer wird die Summe abgezogen, also wird auch 650 abgezogen. "
    "Die 650 wird nicht mehr dazugezählt, sondern abgezogen; das macht zweimal 650 = 1 300 aus. Das gilt für jede Zahl, mit der man beginnt.",
    [(650, "Nur gesehen, dass 650 nicht mehr addiert wird, nicht dass sie jetzt abgezogen wird", "650"),
     (5450, "Den Wert der Klammer genannt: 4 800 + 650", "4800 + 650"),
     (0, "Gedacht, eine Klammer in einer Rechnung mit Plus und Minus ändert nichts", "0")]), regel=RR, idee="klammer_wirkung", bauplan="e", schema=False, alt=None,
    bestand="themen klammern „Jemand rechnet 30 − (10 − 4) = 30 − 10 − 4 = 16. Was ist falsch?“; rollend-12 „(48 − 12) : 6 auf zwei Wegen“",
    unterschied="Dort wird ein Term ausgerechnet oder ein Fehler benannt; hier wird die Wirkung einer Klammer über die Struktur bestimmt (eine Zahl wechselt von Plus zu Minus). Nach B6 ist die Anfangszahl unbekannt, schriftliches Ausrechnen führt nicht zum Ziel.")
neu(T, "klammern", "korrektur", "umkehr", W(
    "Ein Kind lässt beim Rechnen alle Klammern weg und rechnet dann Punkt vor Strich. Bei welchem Term bekommt es trotzdem das richtige Ergebnis, egal welche Zahl □ ist?",
    "(□ · 4) + 5",
    [("□ · (4 + 5)", "Gedacht, bei einem Malzeichen vor der Klammer sei die Klammer egal; ohne Klammer würde aber nur die 4 mit □ malgenommen", 3 * (4 + 5) != 3 * 4 + 5),
     ("(□ + 4) · 5", "Gedacht, eine Klammer ganz vorn sei egal; ohne Klammer würde aber nur die 4 mit 5 malgenommen", (3 + 4) * 5 != 3 + 4 * 5),
     ("□ − (4 + 5)", "Gedacht, bei Strichrechnungen sei die Klammer egal; ohne Klammer würde die 5 addiert statt abgezogen", 20 - (4 + 5) != 20 - 4 + 5)],
    "Ohne Klammern rechnet das Kind Punkt vor Strich. Bei (□ · 4) + 5 wird ohnehin zuerst □ · 4 gerechnet, die Klammer ändert also nichts. "
    "Bei den anderen Termen ändert das Weglassen das Ergebnis für mindestens eine eingesetzte Zahl (beim ersten bleibt es bei □ = 1 sogar gleich): □ · 4 + 5 statt □ · 9, □ + 20 statt (□ + 4) · 5, □ − 4 + 5 statt □ − 9.",
    all((a * 4) + 5 == a * 4 + 5 for a in range(0, 50))), form="umkehren", regel=RR, idee="fehlregel_erschliessen", bauplan="b", schema=False, alt=None,
    bestand="themen klammern „Jemand rechnet 30 − (10 − 4) = 30 − 10 − 4 = 16. Was ist falsch?“",
    unterschied="Die falsche Regel ist genannt; gefragt ist, bei welchem Term sie für jede Zahl □ zufällig nichts ausmacht (Urteil 1237: Regel vorgeben, Wirkung abfragen).")
neu(T, "klammern", "korrektur", "darstellung", W(
    "Mia hat 50 €. Sie kauft 3 Bücher zu je 9 €. Für jedes Buch bekommt sie 2 € Rabatt. Welcher Term gibt an, wie viel Geld ihr danach bleibt?",
    "50 − 3 · (9 − 2)",
    [("50 − 3 · 9 − 2", "Klammer vergessen: Der Rabatt wird nur einmal gezählt und sogar abgezogen statt gutgeschrieben (Wert 21)", 50 - 3 * 9 - 2 == 21),
     ("50 − 3 · 9 + 2", "Den Rabatt nur einmal statt für jedes Buch gutgeschrieben (Wert 25)", 50 - 3 * 9 + 2 == 25),
     ("50 − 3 · (9 + 2)", "Den Rabatt zum Preis addiert statt abgezogen (Wert 17)", 50 - 3 * (9 + 2) == 17)],
    "Ein Buch kostet nach dem Rabatt 9 € − 2 € = 7 €. Drei Bücher kosten 3 · (9 − 2) = 21 €. Es bleiben 50 − 3 · (9 − 2) = 50 − 21 = 29 €. "
    "Die Klammer ist nötig, weil der Rabatt bei jedem Buch abgezogen wird.",
    50 - 3 * (9 - 2) == 29), form="bruecke", regel=RR, idee="modellwahl_klammer", bauplan="h", schema=True, alt=None,
    bestand="themen sach „Ein Fest: 39 Gäste zahlen je 4 € Eintritt. Davon gehen 43 € für Getränke ab. Welcher Term …?“; themen termaufbau „24 Kinder zahlen je 7 € … Welcher Term …?“",
    unterschied="Gleiches Format (Text → Term), aber die Klammer ist hier nötig, weil der Rabatt je Stück gilt; die Ablenker sind Modellfehler mit eigenem Wert. Format des Bestands, darum als Schema gezählt.")
neu(T, "klammern", "sicherung", "begruenden", W(
    "Eine Rechenkette besteht aus mindestens drei Zahlen und nur einer Rechenart, zum Beispiel 20 − 8 − 3. In eine solche Kette wird ein Klammerpaar um zwei benachbarte Zahlen gesetzt. Welche Aussage stimmt?",
    "Bei einer Kette nur mit Plus ändert die Klammer den Wert nie.",
    [("Bei einer Kette nur mit Minus ändert die Klammer den Wert nie.", "Was bei Plus gilt, auf Minus übertragen; 20 − (8 − 3) = 15, aber 20 − 8 − 3 = 9", 20 - (8 - 3) != 20 - 8 - 3),
     ("Bei einer Kette nur mit Geteilt ändert die Klammer den Wert nie.", "Was bei Mal gilt, auf Geteilt übertragen; 48 : (8 : 2) = 12, aber 48 : 8 : 2 = 3", 48 // (8 // 2) != 48 // 8 // 2),
     ("Bei einer Kette nur mit Mal ändert die Klammer den Wert jedes Mal.", "Gedacht, eine Klammer verändert immer etwas; (2 · 3) · 4 = 2 · (3 · 4) = 24", (2 * 3) * 4 == 2 * (3 * 4))],
    "Bei Plus ist es egal, welche zwei Zahlen man zuerst rechnet: (5 + 7) + 3 = 5 + (7 + 3). Bei Mal ebenso: (2 · 3) · 4 = 2 · (3 · 4), dort ändert die Klammer also nicht jedes Mal etwas. "
    "Bei Minus und Geteilt kann sie den Wert ändern: 20 − (8 − 3) = 15, aber 20 − 8 − 3 = 9; 48 : (8 : 2) = 12, aber 48 : 8 : 2 = 3.",
    all((a + b) + c == a + (b + c) for a in range(1, 9) for b in range(1, 9) for c in range(1, 9))), regel=RR, idee="verbinden_in_ketten", bauplan="f", schema=False, alt=None,
    bestand="themen vorteil „Welche Gleichung ist falsch? (69 + 8) + 5 = 69 + (8 + 5) / 69 · 8 = 8 · 69 / 69 − 8 = 8 − 69 …“; themen klammern „30 − (10 − 4) = 30 − 10 − 4. Was ist falsch?“",
    unterschied="Dort wird eine einzelne Gleichung beurteilt; hier werden allgemeine Aussagen über alle Ketten einer Rechenart geprüft (immer – nie) und mit Gegenbeispielen widerlegt.")
neu(T, "klammern", "sicherung", "mehrschritt", Z(
    "Im Term (□ + 7) · 3 steht □ für eine beliebige Zahl. Die Zahl □ wird um 5 vergrößert. Um wie viel wird der Wert des Terms größer?",
    15, "5 * 3", lambda: ((10 + 5) + 7) * 3 - (10 + 7) * 3,
    "In der Klammer wird die Summe um 5 größer. Diese Summe wird mit 3 malgenommen, also wächst der Wert um 3 · 5 = 15, egal welche Zahl □ ist. "
    "Beispiel: (10 + 7) · 3 = 51 und (15 + 7) · 3 = 66, 66 − 51 = 15. Ohne Klammer, bei □ + 7 · 3, wüchse der Wert nur um 5.",
    [(5, "Die Klammer nicht beachtet und nur die Änderung der Zahl selbst genannt", "5"),
     (8, "Die 5 und die 3 addiert", "5 + 3"),
     (36, "Die 5 zur 7 gezählt und das mit 3 malgenommen", "(5 + 7) * 3")]), form="zwei_wege", regel=RR, idee="aenderung_in_klammer", bauplan="e", schema=False, alt=None,
    bestand="themen klammern „Für welche Zahl a ergeben (12 + a) · 2 und 12 + a · 2 zusammen 60?“",
    unterschied="Dort wird eine Zahl gesucht; hier wird die Wirkung einer Änderung in der Klammer bestimmt, die für jede Zahl □ gleich ist (□ unbekannt, Ausrechnen nicht möglich). Ersetzt den Termvergleich 97 · (348 + 6) (A1).")
# ═════════ termaufbau ═════════
neu(T, "termaufbau", "sicherung", "darstellung", Z(
    "Im Term (136 · 89 + 64 · 112 − 20) : 4 steht die 20 für einen Rabatt in Euro. Der Rabatt wird auf 36 € erhöht, sonst bleibt alles gleich. Dadurch wird der Wert des Terms kleiner. Um wie viel wird er kleiner? Überlege, ohne den Term auszurechnen.",
    4, "(36 - 20) // 4", lambda: (136 * 89 + 64 * 112 - 20) // 4 - (136 * 89 + 64 * 112 - 36) // 4,
    "Der Rabatt wird um 36 − 20 = 16 € größer. Diese 16 werden zusätzlich abgezogen, bevor durch 4 geteilt wird. Also wird der Wert um 16 : 4 = 4 kleiner. "
    "Probe: (12 104 + 7 168 − 20) : 4 = 4 813 und (12 104 + 7 168 − 36) : 4 = 4 809.",
    [(16, "Das Teilen durch 4 vergessen: 36 − 20", "36 - 20"),
     (36, "Den neuen Rabatt statt der Änderung genommen", "36"),
     (9, "Nur den neuen Rabatt durch 4 geteilt: 36 : 4", "36 // 4")]), regel=RR, idee="aenderungswirkung_im_term", bauplan="e", schema=False, alt="VT1A-042",
    bestand="themen termaufbau „24 Kinder zahlen je 7 € … Der Rest wird gleich auf 4 Gruppen verteilt. Welcher Term …?“; rollend-12 „Term A 6 + 4 · 5, Term B (6 + 4) · 5 … Um wie viel ist B größer?“",
    unterschied="Dort wird ein Term aufgestellt oder ausgerechnet; hier wird die Wirkung einer Änderung über den Aufbau (Differenz im Dividenden) bestimmt. Gegenüber der früheren Fassung große Zahlen, damit Ausrechnen nicht lohnt.")
neu(T, "termaufbau", "korrektur", "darstellung", Z(
    "Eine Geschichte: „Im Bus sitzen 30 Kinder. An der ersten Haltestelle steigen 6 Kinder aus, an der zweiten steigen 4 Kinder aus.“ Vier Terme stehen zur Wahl: ① 30 − 6 − 4  ② 30 − (6 + 4)  ③ 30 − 6 + 4  ④ 30 − (6 − 4). Wie viele der vier Terme passen zur Geschichte?",
    2, "2", lambda: sum(1 for w in (30 - 6 - 4, 30 - (6 + 4), 30 - 6 + 4, 30 - (6 - 4)) if w == 30 - 6 - 4),
    "Insgesamt steigen 6 + 4 = 10 Kinder aus, im Bus bleiben 30 − 10 = 20 Kinder. Term ① zieht nacheinander 6 und 4 ab: 20. Term ② zieht 6 + 4 = 10 auf einmal ab: 20. "
    "Term ③ addiert die 4 und ergibt 28, Term ④ zieht nur 6 − 4 = 2 ab und ergibt ebenfalls 28. Es passen also 2 Terme.",
    [(1, "Nur den Term mit Klammer gezählt, weil die Klammer beide Haltestellen zusammenfasst", "1"),
     (3, "Auch ③ mitgezählt, weil die 4 wie in der Geschichte am Schluss steht", "3"),
     (4, "Alle vier gezählt, weil überall dieselben Zahlen vorkommen", "4")]), regel=RR, idee="mehrere_terme_zur_geschichte", bauplan="d", schema=True, alt="VT1A-036",
    bestand="themen termaufbau „Welcher Term passt? Subtrahiere das Produkt aus 4 und 6 von 30.“; themen klammern „30 − (10 − 4) = 30 − 10 − 4. Was ist falsch?“",
    unterschied="Dort passt genau ein Term; hier passen zwei gleichwertige Terme, und die Ablenker sind Klammer- und Zeichenfehler. Weil man die vier Werte ausrechnen und mit der Geschichte vergleichen kann, zähle ich die Aufgabe im Zweifel als Schema.")
neu(T, "termaufbau", "korrektur", "umkehr", W(
    "Im Term (6 + 4) · 5 − 2 soll genau ein Rechenzeichen durch ein anderes ersetzt werden, sodass der Term ein Produkt ist, also die letzte Rechnung ein Mal. Welche Änderung erreicht das?",
    "Das − durch · ersetzen",
    [("Das + durch · ersetzen", "Gedacht, mehr Malzeichen machen ein Produkt; (6 · 4) · 5 − 2 bleibt eine Differenz", None),
     ("Das − durch : ersetzen", "Jede Punktrechnung für ein Malnehmen gehalten; (6 + 4) · 5 : 2 ist ein Quotient", None),
     ("Das · durch + ersetzen", "Das einzige Malzeichen entfernt; (6 + 4) + 5 − 2 ist eine Differenz", None)],
    "Gerechnet wird zuerst die Klammer, dann Punkt vor Strich, sonst von links nach rechts. Bei (6 + 4) · 5 · 2 ist der letzte Schritt das Malnehmen mit 2, der Term ist ein Produkt. "
    "Bei (6 · 4) · 5 − 2 und (6 + 4) + 5 − 2 ist der letzte Schritt das Minus (Differenz), bei (6 + 4) · 5 : 2 ist es das Teilen (Quotient).",
    (6 + 4) * 5 * 2 == 100), form="umkehren", regel=RR, idee="termart_herstellen", bauplan="c", schema=False, alt=None,
    bestand="themen termaufbau „Welche Art von Term ist (2 + 6) · 5?“; „Welcher Term ist ein Produkt, dessen erster Faktor eine Summe ist?“",
    unterschied="Dort wird die Art eines gegebenen Terms erkannt; hier wird rückwärts vom Ziel (Produkt) zur nötigen Änderung gedacht, die Ablenker sind Verwechslungen von Malzeichen, Punktrechnung und letztem Schritt.")
neu(T, "termaufbau", "sicherung", "begruenden", W(
    "Ein Kind benennt Terme nach einer falschen Regel. Es sagt: „4 + 6 · 2 ist ein Produkt, 12 : 3 − 1 ist eine Differenz, 20 − (5 + 3) ist eine Summe.“ Nach welcher Regel benennt es die Terme?",
    "Es benennt den Term nach dem Rechenzeichen, das ganz rechts steht.",
    [("Es benennt den Term nach dem Rechenzeichen, das ganz links steht.", "Nicht an allen Beispielen geprüft: Bei 4 + 6 · 2 steht links ein +, das Kind sagt aber Produkt", None),
     ("Es benennt den Term nach der Rechnung, die man zuerst ausrechnet.", "Nicht an allen Beispielen geprüft: Bei 12 : 3 − 1 rechnet man zuerst 12 : 3, das Kind sagt aber Differenz", None),
     ("Es benennt den Term nach der Rechnung, die man zuletzt ausrechnet.", "Die richtige Regel angenommen; mit ihr wäre 4 + 6 · 2 eine Summe, nicht ein Produkt", None)],
    "Prüfe jede Regel an allen drei Beispielen. Ganz rechts steht bei 4 + 6 · 2 das Malzeichen, bei 12 : 3 − 1 das Minus, bei 20 − (5 + 3) das Plus: Das passt zu Produkt, Differenz, Summe. "
    "Die anderen Regeln passen nicht zu allen drei. Richtig benannt (nach der letzten Rechnung) ist 4 + 6 · 2 eine Summe und 20 − (5 + 3) eine Differenz.",
    True), regel=RR, idee="fehlregel_benennen", bauplan="b", schema=False, alt=None,
    bestand="themen termaufbau „Jemand sagt: 7 + 3 · 5 ist ein Produkt, weil ein Malzeichen vorkommt. Was ist falsch?“; rollend-5 „Kim benennt den Term 3 · (5 + 2) … erster Fehler in Zeile …“",
    unterschied="Dort wird eine einzelne falsche Benennung beurteilt; hier muss aus drei Benennungen die verborgene Regel bestimmt werden, indem vier mögliche Regeln an allen Beispielen geprüft werden.")
neu(T, "termaufbau", "test", "begruenden", W(
    "Welche Aussage über Terme stimmt für jeden Term, ohne Ausnahme?",
    "Setzt man den ganzen Term in eine Klammer und schreibt „· 2“ dahinter, ist er danach immer ein Produkt.",
    [("Schreibt man „2 ·“ ohne Klammer vor den ganzen Term, ist er danach immer ein Produkt.", "Übersehen, dass ohne Klammer Punkt vor Strich gilt: 2 · 3 + 4 ist eine Summe", 2 * 3 + 4 == 10),
     ("Setzt man irgendwo eine Klammer in einen Term, ändert sich sein Name nie.", "Nicht nach einem Gegenbeispiel gesucht: 20 − 5 + 3 ist eine Summe, 20 − (5 + 3) eine Differenz", 20 - 5 + 3 != 20 - (5 + 3)),
     ("Kommt in einem Term ein Malzeichen vor, ist er immer ein Produkt.", "Nach dem Malzeichen statt nach der letzten Rechnung benannt: 7 + 3 · 5 ist eine Summe", 7 + 3 * 5 == 22)],
    "Der Name eines Terms richtet sich nach der letzten Rechnung. Steht der ganze Term in einer Klammer und dahinter „· 2“, wird zuerst die Klammer ausgerechnet und zuletzt mit 2 malgenommen, also ist es immer ein Produkt. "
    "Für die anderen Aussagen gibt es Gegenbeispiele: 2 · 3 + 4 ist eine Summe, 20 − (5 + 3) ist eine Differenz, 20 − 5 + 3 eine Summe, und 7 + 3 · 5 ist eine Summe.",
    True), form="bruecke", regel=RR, idee="termart_aussagen_pruefen", bauplan="f", schema=False, alt=None,
    bestand="themen termaufbau „Stimmt die Aussage? Jeder Term mit einer Klammer ist ein Produkt.“; „Jemand sagt: 7 + 3 · 5 ist ein Produkt, weil ein Malzeichen vorkommt.“",
    unterschied="Dort wird eine einzelne Aussage an einem genannten Term bestätigt oder widerlegt; hier gelten die Aussagen für alle Terme, und man muss selbst Gegenbeispiele finden. Warum kein Schema: Es ist kein konkreter Term zu benennen; die richtige Aussage braucht die Begründung über den letzten Rechenschritt, die falschen werden nur durch selbst gesuchte Gegenbeispiele widerlegt. Ersetzt 030 (A2).")
# ═════════ vorteil ═════════
# Nachbesserung Welle 1, Runde 5 (Gegenprüfung 1307): Die Zählfrage („bei wie vielen …“) ließ sich durch Einsetzen einer Zahl lösen.
# Runde 7 (Gegenprüfung 1313): Der Stamm verrät die Einordnung nicht mehr. Zwei Möglichkeiten haben dieselbe richtige Einordnung (A und C) und unterscheiden sich
# erst in der rechnerischen Wirkung bei B (50 statt 100 abgezogen) und D (links 16-mal so viel); die beiden übrigen ordnen B oder D falsch ein.
neu(T, "vorteil", "test", "begruenden", W(
    "□ steht für eine der Zahlen 200, 300, 400, … Ein Kind formt vier Rechnungen um und glaubt, der Wert bleibe jedes Mal gleich. "
    "A: 4 · □ · 25 = □ · 100. B: □ − 75 − 25 = □ − (75 − 25). C: 8 · □ · 125 · 3 = □ · 3 000. D: □ : 25 · 4 = □ : 100. "
    "Welche Aussage über die vier Umformungen stimmt für jede dieser Zahlen □?",
    "Gleich bleiben dabei nur A und C; bei B zieht man rechts 50 statt 100 ab, und bei D ist links 16-mal so viel wie rechts.",
    [("Gleich bleiben dabei nur A und C; bei B zieht man rechts 100 zu viel ab, und bei D ist links 4-mal so viel wie rechts.",
      "Die Einordnung stimmt, die Wirkung nicht: rechts werden 50 weniger abgezogen, nicht 100 mehr; und links ist □ : 25 · 4, also 16-mal so viel wie □ : 100, nicht 4-mal",
      all((q - 75 - 25) - (q - (75 - 25)) == -50 and F(q, 25) * 4 == 16 * F(q, 100) for q in range(200, 5001, 100))),
     ("Gleich bleiben dabei nur A, C und D; bei D wird 25 · 4 nur zu 100 zusammengefasst, und bei B zieht man rechts 100 zu viel ab.",
      "Bei D geteilt und mal zusammengefasst, als wäre es zweimal mal; dazu die Wirkung bei B falsch herum (rechts wird weniger abgezogen)",
      F(200, 25) * 4 != F(200, 100) and (200 - (75 - 25)) > (200 - 75 - 25)),
     ("Gleich bleiben dabei nur A, B und C; bei B wird 75 − 25 nur früher gerechnet, und bei D ist links 4-mal so viel wie rechts.",
      "Bei B bei minus zusammengefasst, als wäre es plus; links werden 100, rechts nur 50 abgezogen; bei D ist das Verhältnis 16, nicht 4",
      (200 - 75 - 25) != (200 - (75 - 25)) and F(200, 25) * 4 == 16 * F(200, 100))],
    "Tauschen und zusammenfassen darfst du nur bei plus und mal. A und C haben nur Malzeichen, ihr Wert bleibt gleich (4 · 25 = 100; 8 · 125 · 3 = 3 000). "
    "B: Links werden 75 und 25 abgezogen, zusammen 100. Rechts wird nur 75 − 25 = 50 abgezogen; das Ergebnis rechts ist für jede Zahl □ um 50 größer (□ = 200: links 100, rechts 150). "
    "D: Links wird durch 25 geteilt und dann mit 4 malgenommen, das ist 4 : 25 von □; rechts wird durch 100 geteilt, das ist 1 : 100 von □. Links ist also 16-mal so viel wie rechts (□ = 200: links 32, rechts 2). "
    "Die anderen Aussagen sagen eine falsche Wirkung voraus (100 zu viel abgezogen, 4-mal so viel) oder ordnen B oder D falsch ein.",
    all(4 * q * 25 == q * 100 and 8 * q * 125 * 3 == q * 3000 and q - 75 - 25 != q - (75 - 25) and F(q, 25) * 4 != F(q, 100) for q in range(200, 5001, 100)),
    lage=1), regel=RT, idee="wirkung_falscher_umformungen", bauplan="a", schema=False, alt=None,
    bestand="themen vorteil „Welche Gleichung ist falsch? … 69 − 8 = 8 − 69 …“; „Rechne geschickt: 1 + 2 + 3 + … + 19 + 20“; „Für welche Zahl a gilt 4 · a · 25 = 2 300?“",
    unterschied="Dort wird eine einzelne Gleichung beurteilt oder geschickt gerechnet; hier muss man für alle □ einordnen, welche Umformungen den Wert erhalten, und die Wirkung der falschen bei B (50 statt 100 abgezogen) und D (16-mal so viel) bestimmen; zwei Möglichkeiten haben dieselbe richtige Einordnung und unterscheiden sich erst an dieser Wirkung. "
    "Die Einordnung verrät der Text nicht mehr; zwischen den beiden Möglichkeiten mit richtiger Einordnung entscheidet erst die Wirkung (was bei B abgezogen wird, wie D teilt). Anders als 034 (eine richtige Zeile unter festen Rechnungen wählen) und 032 (zwei Produkte vergleichen). Warum kein Schema: kein Bestandsformat, keine Rechnung als Lösungsweg.")
neu(T, "vorteil", "korrektur", "mehrschritt", W(
    "Ohne die Produkte auszurechnen: Welche Aussage über 36 · 4 375 · 5 und 18 · 4 375 · 10 stimmt?",
    "Die Produkte sind gleich groß.",
    [("Das zweite Produkt ist größer.", "Nur 10 und 5 verglichen, 36 und 18 übersehen", 36 * 4375 * 5 == 18 * 4375 * 10),
     ("Das erste Produkt ist größer.", "Nur 36 und 18 verglichen, 5 und 10 übersehen", 36 * 4375 * 5 == 18 * 4375 * 10),
     ("Ohne vollständiges Ausrechnen lässt sich das nicht entscheiden.", "Das Vertauschen und Zusammenfassen der Faktoren nicht genutzt", 36 * 5 == 18 * 10)],
    "Tausche die Faktoren: 36 · 4 375 · 5 = (36 · 5) · 4 375 = 180 · 4 375 und 18 · 4 375 · 10 = (18 · 10) · 4 375 = 180 · 4 375. Beide sind gleich groß (787 500). "
    "36 ist zwar doppelt so groß wie 18, aber 5 ist nur halb so groß wie 10.",
    36 * 4375 * 5 == 18 * 4375 * 10 == 787500), form="zwei_wege", regel=RT, idee="umordnen_und_vergleichen", bauplan="g", schema=False, alt="VT1A-043",
    bestand="themen vorteil „Rechne geschickt: 125 · 15 · 8“; rollend-5 „Du rechnest 25 · 17 · 4 geschickt …“",
    unterschied="Dort wird ein Produkt geschickt ausgerechnet; hier werden zwei Produkte durch Umordnen verglichen. Gegenüber der früheren Fassung große Zahlen, damit Ausrechnen (über 700 000) nicht lohnt.")
neu(T, "vorteil", "korrektur", "mehrschritt", Z(
    "Ein Kind rechnet □ − 199 997 geschickt so: □ − 200 000 − 3. Dabei ist □ eine beliebige Zahl, die größer als 200 003 ist. Um wie viel ist sein Ergebnis zu klein?",
    6, "3 + 3", lambda: (748362 - 199997) - (748362 - 200000 - 3),
    "200 000 ist um 3 größer als 199 997. Wer 200 000 abzieht, hat also 3 zu viel abgezogen und muss 3 wieder addieren: □ − 200 000 + 3. "
    "Das Kind zieht die 3 aber noch einmal ab. Damit fehlen zweimal 3, sein Ergebnis ist um 6 zu klein.",
    [(3, "Nur gesehen, dass 3 zu viel abgezogen wurden, nicht dass das Kind die 3 noch einmal abzieht", "3"),
     (0, "Den Ausgleich mit „− 3“ für richtig gehalten", "0")]), form="zwei_wege", regel=RT, idee="ausgleich_richtung", bauplan="b", schema=False, alt=None,
    bestand="themen vorteil „Rechne geschickt: 198 + 467 + 2“",
    unterschied="Dort wird ein Rechenvorteil angewendet; hier wird ein Ausgleich in die falsche Richtung erkannt und seine Wirkung bestimmt. Nach Urteil 1237 mit beliebiger Zahl □, damit Ausrechnen nicht der Weg ist; Schema des Lernziels ist 034.")
neu(T, "vorteil", "sicherung", "begruenden", W(
    "Ein Kind will geschickt rechnen. Dafür tauscht es Zahlen oder fasst zwei Zahlen zusammen und schreibt jedes Mal auf: vorher = nachher. Welche Zeile stimmt?",
    "4 · 19 · 25 = 4 · 25 · 19",
    [("50 − 20 − 10 = 50 − (20 − 10)", "Bei minus zusammengefasst: links 20, rechts 40", 50 - 20 - 10 != 50 - (20 - 10)),
     ("72 : 12 · 2 = 72 : (12 · 2)", "Zusammengefasst, obwohl vorn geteilt wird: links 12, rechts 3", 72 // 12 * 2 != 72 // (12 * 2)),
     ("90 − 30 + 10 = 90 − 10 + 30", "Bei minus getauscht: links 70, rechts 110", 90 - 30 + 10 != 90 - 10 + 30)],
    "Tauschen und zusammenfassen darfst du nur bei plus und mal. In 4 · 19 · 25 wird nur bei mal getauscht, der Wert bleibt gleich: 4 · 25 · 19 = 100 · 19 = 1 900. "
    "In den anderen Zeilen wird bei minus oder geteilt getauscht oder zusammengefasst: 50 − 20 − 10 = 20, aber 50 − (20 − 10) = 40; 72 : 12 · 2 = 12, aber 72 : (12 · 2) = 3; 90 − 30 + 10 = 70, aber 90 − 10 + 30 = 110.",
    4 * 19 * 25 == 4 * 25 * 19 == 1900), regel=RT, idee="umstellen_mit_zeichen", bauplan="f", schema=True, alt=None,
    bestand="themen vorteil „Welche Gleichung ist falsch? … 69 − 8 = 8 − 69 …“; „Jemand rechnet 80 : 8 : 2 = 80 : 4 = 20. Was ist falsch?“",
    unterschied="Nachgebautes Bestandsformat (eine Gleichung unter vier beurteilen), darum Schema. Andere Zahlen; geprüft wird Tauschen und Zusammenfassen bei allen vier Rechenarten. Nach der Lese-Prüfung neu gebaut, weil die frühere Fassung das Mitwandern des Minus voraussetzte, das erst die Folgekarte lehrt.")
neu(T, "vorteil", "sicherung", "mehrschritt", Z(
    "Ein Kind soll 4 368 · 75 ausrechnen. Es rechnet stattdessen 1 456 · 25, weil es beide Faktoren durch 3 geteilt hat, und glaubt, der Wert bleibe gleich. Wievielmal so groß ist das richtige Ergebnis wie das Ergebnis des Kindes?",
    9, "3 * 3", lambda: (4368 * 75) // (1456 * 25),
    "Teilt man einen Faktor durch 3, wird das Produkt dreimal so klein. Das Kind teilt beide Faktoren durch 3, also wird das Produkt 3 · 3 = 9-mal so klein. Das richtige Ergebnis ist 9-mal so groß. "
    "Damit der Wert gleich bleibt, müsste man einen Faktor durch 3 teilen und den anderen mit 3 malnehmen.",
    [(3, "Nur eine der beiden Teilungen durch 3 berücksichtigt", "3"),
     (6, "Die beiden Faktoren 3 addiert statt malgenommen: 3 + 3", "3 + 3"),
     (1, "Dem Kind geglaubt, der Wert bleibe gleich", "1")]), form="zwei_wege", regel=RT, idee="beide_faktoren_aendern", bauplan="e", schema=False, alt=None,
    bestand="themen vorteil „Rechne geschickt: 5 · 17 · 200“ (Faktoren umordnen und zusammenfassen)",
    unterschied="Dort wird mit einer erlaubten Umformung gerechnet; hier wird die Wirkung einer unerlaubten (gleichsinnigen) Änderung beider Faktoren auf das Produkt bestimmt, ohne die Produkte auszurechnen.")
# ═════════ verteilen ═════════
neu(T, "verteilen", "test", "begruenden", W(
    "Nach dem Verteilungsgesetz ist 368 · 47 = 368 · (40 + 7) = 368 · 40 + 368 · 7. Ein Kind zerlegt dazu noch 368 in 300 + 68, rechnet dann aber nur 300 · 40 + 68 · 7. Welche Aussage über sein Ergebnis stimmt?",
    "Es ist zu klein, weil die Produkte aus 300 und 7 sowie aus 68 und 40 fehlen.",
    [("Es ist richtig, weil zwei Produkte für zwei zerlegte Zahlen genügen.", "Gedacht, beim Zerlegen beider Faktoren nehme man nur Teil mit Teil mal", 300 * 40 + 68 * 7 != 368 * 47),
     ("Es ist zu groß, weil beim Zerlegen beider Zahlen Teile doppelt gezählt werden.", "Gedacht, beim Zerlegen überlappten sich die Teile", 300 * 40 + 68 * 7 < 368 * 47),
     ("Ob es stimmt, lässt sich ohne vollständiges Ausrechnen nicht sagen.", "Nicht gesehen, dass beim Verteilen jeder Teil mit jedem Teil malgenommen werden muss", 300 * 7 + 68 * 40 > 0)],
    "Verteilt man noch einmal, ist 368 · 40 = 300 · 40 + 68 · 40 und 368 · 7 = 300 · 7 + 68 · 7. Zusammen sind das vier Produkte: 368 · 47 = 300 · 40 + 68 · 40 + 300 · 7 + 68 · 7. "
    "Dem Kind fehlen 300 · 7 = 2 100 und 68 · 40 = 2 720. Sein Ergebnis 12 476 ist darum zu klein, richtig ist 17 296.",
    300 * 40 + 300 * 7 + 68 * 40 + 68 * 7 == 368 * 47), regel=RA, idee="zerlegung_pruefen", bauplan="a", schema=False, alt=None,
    bestand="themen verteilen „Welcher Term ist gleich 3 · (10 + 3)?“; rollend-5 „Zwei Teile eines Rechtecks: Welcher Term gibt die ganze Fläche?“",
    unterschied="Dort wird ein Faktor zerlegt; hier werden beide zerlegt, und das Kind muss selbst erkennen, welche Teilprodukte fehlen. Nach Urteil 1237 schreibt der Text keine Zeichnung mehr vor. Nach der Lese-Prüfung macht der Text das erste Verteilen vor, weil die Lernkarte nur Zahl · Klammer zeigt.")
neu(T, "verteilen", "korrektur", "darstellung", Z(
    "Im Produkt 2 347 · 86 wird der zweite Faktor um 3 größer, aus 86 wird 89. Um wie viel wird das Produkt größer?",
    7041, "3 * 2347", lambda: 2347 * 89 - 2347 * 86,
    "2 347 · 89 = 2 347 · (86 + 3) = 2 347 · 86 + 2 347 · 3. Das Produkt wird also um 3 · 2 347 = 7 041 größer. "
    "",
    [(3, "Nur die Änderung des Faktors genannt: 89 − 86", "89 - 86"),
     (2347, "Nur einmal den ersten Faktor dazugezählt", "2347"),
     (258, "Die 3 mit 86 malgenommen statt mit 2 347", "3 * 86")]), form="bruecke", regel=RA, idee="faktor_aendern_wirkung", bauplan="e", schema=False, alt=None,
    bestand="themen verteilen „Rechne geschickt: 17 · 99 + 17“; „Rechne geschickt: 7 · 299“",
    unterschied="Dort wird ein Produkt mit dem Verteilungsgesetz ausgerechnet; hier wird nur die Wirkung einer Änderung eines Faktors bestimmt, ohne das Produkt auszurechnen.")
neu(T, "verteilen", "korrektur", "darstellung", W(
    "4 Kinder kaufen jeweils ein Eis für 2 € und ein Getränk für 3 €. An der Kasse werden erst alle Eis zusammen bezahlt und danach alle Getränke zusammen. Welche Rechnung passt genau zu diesem Bezahlweg?",
    "4 · 2 + 4 · 3",
    [("4 · (2 + 3)", "Die Rechnung zum anderen Bezahlweg gewählt (jedes Kind bezahlt Eis und Getränk zusammen); der Wert ist gleich, der Weg nicht", None),
     ("4 · 2 + 3", "Nur ein Getränk bezahlt", 4 * 2 + 3 != 4 * 2 + 4 * 3),
     ("2 + 4 · 3", "Nur ein Eis bezahlt", 2 + 4 * 3 != 4 * 2 + 4 * 3)],
    "Erst alle Eis: viermal 2 €, also 4 · 2. Danach alle Getränke: viermal 3 €, also 4 · 3. Zusammen 4 · 2 + 4 · 3 = 8 + 12 = 20 €. "
    "Bezahlt jedes Kind beides zusammen, rechnet man 4 · (2 + 3) = 20 €. Beide Wege ergeben dasselbe; das ist das Verteilungsgesetz.",
    4 * 2 + 4 * 3 == 4 * (2 + 3) == 20), form="bruecke", regel=RA, idee="terme_deuten", bauplan="d", schema=True, alt=None,
    bestand="themen verteilen „Ein Kino verkauft am Samstag 37 und am Sonntag 63 Karten zu je 9 €. Wie viel Geld …?“; rollend-5 „Zwei Teile eines Rechtecks: Welcher Term gibt die ganze Fläche?“",
    unterschied="Dort wird zur Situation ein Term gesucht oder ausgerechnet; hier werden zwei gleichwertige Terme nach ihrer Bedeutung (Bezahlweg) unterschieden. Format Term ↔ Text, nach C4 als Schema gezählt; einzige im Lernziel.")
neu(T, "verteilen", "sicherung", "begruenden", W(
    "Ein Kind wendet das Verteilungsgesetz auch an, wenn in der Klammer ein Produkt steht: Es rechnet 2 · (3 · 5) = 2 · 3 · 2 · 5 und 3 · (2 · 4) = 3 · 2 · 3 · 4. Mit dieser Regel rechnet es □ · (2 · 7) für eine beliebige der Zahlen □ = 1, 2, 3, … Wievielmal so groß ist sein Ergebnis wie das richtige?",
    "Es ist □-mal so groß.",
    [("Es ist doppelt so groß.", "Gedacht, weil in der Klammer zwei Faktoren stehen, werde das Ergebnis verdoppelt", 3 * 2 * 3 * 7 != 2 * 3 * (2 * 7)),
     ("Es ist 14-mal so groß.", "Das Produkt in der Klammer als Faktor des Fehlers genommen", 3 * 2 * 3 * 7 != 14 * 3 * (2 * 7)),
     ("Es ist um □ größer.", "Den zusätzlichen Faktor □ als Zahl zum Dazuzählen gedeutet", 3 * 2 * 3 * 7 - 3 * (2 * 7) != 3)],
    "Richtig ist □ · 2 · 7. Das Kind rechnet □ · 2 · □ · 7: Bei ihm steht der Faktor □ einmal zu viel. Ein Faktor □ mehr macht das Ergebnis □-mal so groß. "
    "Beispiel mit □ = 3: Das Kind erhält 3 · 2 · 3 · 7 = 126, richtig ist 42, und 126 = 3 · 42. Verteilen darf man nur über eine Summe oder Differenz.",
    all(a * 2 * a * 7 == a * (a * (2 * 7)) for a in range(1, 50))), regel=RA, idee="fehlregel_verteilen_produkt", bauplan="b", schema=False, alt=None,
    bestand="themen verteilen „Jemand rechnet 6 · (20 + 4) = 6 · 20 + 4 = 124. Was ist falsch?“; rollend-12 „Nina berechnet 6 · 43 … erster Fehler in Zeile …“",
    unterschied="Andere Fehlvorstellung als im Bestand (Verteilen über ein Produkt); gefragt ist nach der Wirkung der falschen Regel für jede Zahl □. Warum kein Schema: □ ist beliebig, die Antwort ist ein Zusammenhang (□-mal), kein Wert, der sich durch Einsetzen eines ersten Probierwerts ergibt. Ersetzt 039 (A4).")
neu(T, "verteilen", "sicherung", "darstellung", W(
    "Ein Verein kauft für jedes mitfahrende Kind eine Tasche und eine Mütze. Nun fahren dreimal so viele Kinder mit, die Preise für Tasche und Mütze bleiben gleich. Wie verändert sich der Gesamtpreis?",
    "Er wird dreimal so groß.",
    [("Er wird neunmal so groß.", "Gedacht, bei zwei Sachen wirke die Verdreifachung zweimal (3 · 3)", None),
     ("Er bleibt gleich.", "Gedacht, der Gesamtpreis hänge nur von den Preisen ab, die gleich bleiben", None),
     ("Er wird sechsmal so groß.", "Für jede der beiden Sachen den Faktor 3 gerechnet und die Faktoren addiert (3 + 3)", None)],
    "Gesamtpreis = Zahl der Kinder · Taschenpreis + Zahl der Kinder · Mützenpreis. Wird die Zahl der Kinder verdreifacht, wird jeder Teil dreimal so groß, also auch die Summe. "
    "Beispiel mit 8 Kindern, Tasche 30 €, Mütze 2 €: vorher 8 · 30 + 8 · 2 = 256 €, nachher 24 · 30 + 24 · 2 = 768 € = 3 · 256 €.",
    24 * 30 + 24 * 2 == 3 * (8 * 30 + 8 * 2)), regel=RA, idee="gemeinsamer_faktor_skalieren", bauplan="e", schema=False, alt="VT1A-054",
    bestand="rollend-5 verteilen „Die Tabelle beschreibt zwei Teile eines Rechtecks, die nebeneinander liegen. Welcher Term gibt die ganze Fläche?“",
    unterschied="Dort wird ein Term zur Fläche gewählt; hier wird ohne Zahlen die Wirkung einer Änderung des gemeinsamen Faktors auf die ganze Summe beurteilt. Gegenüber der früheren Fassung ohne Zahlen, damit Ausrechnen nicht genügt. Nach der Lese-Prüfung mit Preisen statt Rechteck erzählt, weil die Lernkarte die Rechteck-Darstellung nicht zeigt.")
# ═════════ umkehraufgabe_mal ═════════
neu(T, "umkehraufgabe_mal", "sicherung", "parameter", Z(
    "Für wie viele der Zahlen a = 1, 2, …, 12 gibt es in der Gleichung a · x = 36 eine passende Zahl x aus 1, 2, 3, …?",
    7, "7", lambda: sum(1 for a in range(1, 13) if 36 % a == 0),
    "Ein passendes x gibt es genau dann, wenn 36 in der Malreihe von a steht. Das ist bei a = 1, 2, 3, 4, 6, 9 und 12 so. Das sind 7 Zahlen.",
    [(6, "Die 12 nicht mitgezählt, obwohl sie mitzählt: 7 − 1", "7 - 1"),
     (12, "Alle Zahlen von 1 bis 12 gezählt: 13 − 1", "13 - 1"),
     (9, "Auch Zahlen über 12 gezählt, in deren Malreihe 36 steht", "9")]), form="umkehren", regel=RG, idee="loesbarkeit_teiler", bauplan="c", schema=False, alt="VT1A-057",
    bestand="themen umkehraufgabe_mal (Bonus) „Für wie viele ganze Zahlen x ist (−60) : x eine ganze Zahl, die größer als 5 ist?“",
    unterschied="Dort wird eine Divisionsaufgabe mit ganzen Zahlen durchsucht; hier wird die Lösbarkeit einer Gleichung mit Parameter als Teilbarkeit gedeutet (nur natürliche Zahlen, Grenzen eingeschlossen).")
neu(T, "umkehraufgabe_mal", "korrektur", "umkehr", W(
    "Die Zahl x ist eine der Zahlen 1, 2, 3, … und lässt sich ohne Rest durch 6 teilen: x : 6 = □. Welchen Wert hat dann x : 3?",
    "2 · □",
    [("□ : 2", "Gedacht, durch eine halb so große Zahl geteilt gebe ein halb so großes Ergebnis", None),
     ("□ + 3", "Den Unterschied von 6 und 3 zum Ergebnis addiert", None),
     ("□ · 3", "Mit 3 malgenommen statt verdoppelt", None)],
    "x : 6 = □ heißt x = 6 · □. Teilt man x nur durch 3, bekommt jeder Teil doppelt so viel, denn 6 = 2 · 3: x : 3 = 6 · □ : 3 = 2 · □. "
    "Beispiel: 48 : 6 = 8 und 48 : 3 = 16 = 2 · 8.",
    all((6 * q) // 3 == 2 * q for q in range(1, 100))), form="umkehren", regel=RG, idee="teiler_halbieren", bauplan="e", schema=False, alt=None,
    bestand="themen umkehraufgabe_mal „Löse 72 : x = 9“; „Welche Umkehraufgabe löst die Gleichung 5 · x = −10?“",
    unterschied="Dort wird eine Gleichung gelöst; hier wird für eine beliebige Zahl x bestimmt, wie sich das Ergebnis ändert, wenn der Teiler halbiert wird. Ersetzt die Wahl einer gleichwertigen Gleichung (zweite Schema-Aufgabe und gleichwertige Ablenker nach Urteil 1237).")
neu(T, "umkehraufgabe_mal", "korrektur", "darstellung", W(
    "Zu welcher Geschichte gehört die Gleichung 48 : x = 6?",
    "48 Murmeln werden gleichmäßig verteilt. Jedes Kind bekommt 6. Wie viele Kinder sind es?",
    [("Jedes Kind bekommt 48 Murmeln. Es gibt 6 Kinder. Wie viele Murmeln sind es?", "Mal statt geteilt: 48 · 6", 48 * 6 != 48 // 6),
     ("Ein Kind hat 48 Murmeln und verliert 6. Wie viele Murmeln bleiben ihm übrig?", "Minus statt geteilt: 48 − 6", 48 - 6 != 48 // 6),
     ("Jedes von 6 Kindern bekommt 8 Murmeln. Wie viele Murmeln sind es?", "Das gesuchte x = 8 schon in die Geschichte genommen: 6 · 8 = x", 6 * 8 == 48)],
    "48 : x = 6 heißt: 48 wird durch x geteilt, jeder Teil ist 6. Das passt zu 48 Murmeln, die gleichmäßig verteilt werden, wobei jedes Kind 6 bekommt. x = 48 : 6 = 8 Kinder. "
    "Die anderen Geschichten gehören zu 48 · 6 = x, 48 − 6 = x und 6 · 8 = x.",
    48 // 8 == 6), form="bruecke", regel=RG, idee="gleichung_zu_geschichte", bauplan="d", schema=True, alt="VT1A-061",
    bestand="themen umkehraufgabe_mal „Welche Gleichung passt zu: Das (−4)-Fache einer Zahl ist 28?“",
    unterschied="Umgekehrte Richtung (Gleichung → Geschichte), Ablenker vertauschen die Rollen von Gesamtzahl, Anteil und Anzahl. Weil es im Kern das Bestandsformat „Text ↔ Gleichung“ ist, zähle ich die Aufgabe als Schema.")
neu(T, "umkehraufgabe_mal", "sicherung", "umkehr", W(
    "In der Gleichung a · x = 360 ist die gesuchte Zahl x eine der Zahlen 1, 2, 3, … Nun wird a verdreifacht, die 360 bleibt gleich, und auch das neue x ist wieder eine dieser Zahlen. Was geschieht mit der gesuchten Zahl x?",
    "Sie wird durch 3 geteilt.",
    [("Sie wird dreimal so groß.", "Gedacht, x verändere sich wie a", 12 * 30 == 360 and 30 < 90),
     ("Sie bleibt gleich.", "Gedacht, nur die 360 bestimme x", 4 * 90 == 360 and 12 * 90 != 360),
     ("Sie wird um 3 kleiner.", "Verdreifachen mit dem Abziehen von 3 verwechselt", 90 - 3 != 30)],
    "Das Produkt a · x soll 360 bleiben. Wird a dreimal so groß, muss x durch 3 geteilt werden, damit das Produkt gleich bleibt. "
    "Beispiel: 4 · 90 = 360, und mit 12 statt 4 ist 12 · 30 = 360; aus 90 wird 30.",
    all((360 // a) == 3 * (360 // (3 * a)) for a in range(1, 121) if 360 % (3 * a) == 0)), regel=RG, idee="parameter_wirkung", bauplan="e", schema=False, alt=None,
    bestand="themen umkehraufgabe_mal „Für welche Zahl a hat die Gleichung a · x = −48 die Lösung x = −6?“",
    unterschied="Dort wird ein Parameter aus einer gegebenen Lösung bestimmt; hier wird ohne konkrete Zahlen beurteilt, wie sich die Lösung ändert, wenn sich der Parameter ändert.")
neu(T, "umkehraufgabe_mal", "test", "begruenden", W(
    "In der Gleichung a · x = b sind a, b und die gesuchte Zahl x jeweils eine der Zahlen 1, 2, 3, … Ein Kind behauptet: „x ist immer kleiner als b.“ Wie verhält sich x wirklich zu b?",
    "Bei a = 1 ist x so groß wie b, bei jedem größeren a ist x kleiner.",
    [("Bei a = 1 ist x kleiner als b, bei jedem größeren a ist x größer.", "x und b verwechselt: x ist ein Faktor von b, nicht das Produkt; bei 1 · x = 5 ist x = 5, bei 3 · x = 12 ist x = 4", 1 * 5 == 5 and 3 * 4 == 12),
     ("x ist bei jedem a größer als b.", "Gedacht, bei einer Mal-Gleichung sei x immer größer; bei 3 · x = 12 ist x = 4", 12 // 3 < 12),
     ("x ist bei jedem a genauso groß wie b.", "Nur an den Fall 1 · x = b gedacht; bei 3 · x = 12 ist x = 4", 12 // 3 != 12)],
    "Aus a · x = b folgt x = b : a. Ist a mindestens 2, dann ist b mindestens doppelt so groß wie x, also ist x kleiner als b. Nur bei a = 1 ist x = b. "
    "Die Behauptung des Kindes ist also falsch: Bei a = 1 (zum Beispiel 1 · x = 7, x = 7) ist x so groß wie b.",
    all((b // a < b) == (a > 1) for a in range(1, 30) for b in range(1, 200) if b % a == 0)), regel=RG, idee="loesung_gegen_b", bauplan="f", schema=False, alt=None,
    bestand="themen umkehraufgabe_mal „Stimmt die Aussage? Bei x : 8 = 5 rechnet man x = 5 : 8.“; „Löse 72 : x = 9“",
    unterschied="Dort wird eine Gleichung gelöst oder eine Rechenregel geprüft; hier wird eine allgemeine Aussage über die Größe der Lösung geprüft und das einzige Gegenbeispiel gesucht. Warum kein Schema: a und b sind beliebig, die Lösbarkeit (Test 041) spielt keine Rolle; entscheidend ist die Suche nach dem Gegenbeispiel a = 1 in einem offenen Suchraum. Ersetzt 045 (B1).")
# ═════════ ueberschlag ═════════
neu(T, "ueberschlag", "test", "begruenden", W(
    "Lena soll ohne genaues Rechnen herausfinden, wie viele Stellen das Ergebnis von 3 412 · 3 438 hat. Sie überschlägt 3 000 · 3 000 = 9 000 000 und sagt: „7 Stellen.“ Welche Aussage stimmt?",
    "Es sind 8 Stellen: Schon 3 400 · 3 400 hat 8 Stellen, und 3 500 · 3 500 hat auch 8.",
    [("Es sind 7 Stellen: Ein Überschlag wie 3 000 · 3 000 hat immer genauso viele Stellen wie das genaue Ergebnis.", "Dem groben Überschlag vertraut, obwohl beide Zahlen stark abgerundet sind und 9 000 000 nahe an 10 000 000 liegt", len(str(3412 * 3438)) == 8),
     ("Es sind 6 Stellen: Ein Überschlag ist immer größer als das genaue Ergebnis.", "Gedacht, ein Überschlag sei immer zu groß; hier wurde abgerundet, er ist zu klein", 3000 * 3000 < 3412 * 3438),
     ("Das lässt sich ohne genaue Rechnung nicht sagen: Ein Überschlag gibt nie die Stellenzahl an.", "Nicht gesehen, dass ein Überschlag, der sicher kleiner ist, schon 8 Stellen hat", len(str(3400 * 3400)) == 8 == len(str(3500 * 3500)))],
    "Lena hat 3 412 und 3 438 beide um über 400 abgerundet; ihr Überschlag ist deshalb zu klein und liegt knapp unter 10 000 000. Das entscheidet die Stellenzahl nicht. "
    "Rundet man nur auf Hunderter ab, ist 3 400 · 3 400 = 11 560 000 sicher kleiner als das genaue Ergebnis und hat schon 8 Stellen; 3 500 · 3 500 = 12 250 000 ist sicher größer und hat auch 8. Also hat das Ergebnis 8 Stellen (genau 11 730 456).",
    len(str(3412 * 3438)) == 8 and 3400 * 3400 <= 3412 * 3438 <= 3500 * 3500), regel=None, ohne=OU, idee="groessenordnung_eingrenzen", bauplan="a", schema=False, alt="VT1A-049",
    bestand="themen ueberschlag „Ein Stadion hat 18 900 Plätze. Wie oft passt eine Schule mit 612 Kindern ungefähr hinein?“",
    unterschied="Dort wird ein ungefährer Wert geschätzt; hier wird eine vorgerechnete grobe Schätzung beurteilt: Das Kind muss selbst erkennen, dass sie die Stellenzahl nicht entscheidet, und eine sichere Schranke finden. Warum kein Schema: Der Text nennt kein Verfahren; die Ablenker haben verschiedene Urteile (7, 6, nicht entscheidbar), und genaues Ausrechnen (vierstellig mal vierstellig) ist nicht verlangt und unattraktiv. Ersetzt den Text von 046 (A3).")
neu(T, "ueberschlag", "korrektur", "umkehr", Z(
    "Beim Überschlagen rundet ein Kind nicht, sondern streicht bei jeder Zahl alles hinter der Tausenderstelle weg; aus 6 812 + 3 487 macht es 6 000 + 3 000. Um wie viel kann sein Überschlag für eine Summe aus zwei vierstelligen Zahlen höchstens kleiner sein als der Überschlag mit richtigem Runden auf Tausender?",
    2000, "2 * 1000", lambda: max(((a + 500) // 1000 + (b + 500) // 1000 - a // 1000 - b // 1000) * 1000 for a in range(1000, 10000, 7) for b in range(1000, 10000, 13)),
    "Das Kind schneidet ab, statt zu runden. Ist die Hunderterziffer 0 bis 4, stimmt das mit richtigem Runden überein; ist sie 5 bis 9, wird richtig aufgerundet, und das Kind liegt um 1 000 darunter. "
    "Bei zwei Zahlen kann der Unterschied also höchstens 1 000 + 1 000 = 2 000 sein, zum Beispiel bei 6 812 + 2 587.",
    [(1000, "Nur an eine der beiden Zahlen gedacht", "1000"),
     (999, "Den größten Abstand einer Zahl zum Tausender darunter genommen", "1000 - 1"),
     (1998, "Bei beiden Zahlen den größten Abstand zum Tausender darunter addiert", "2 * 999")]), form="umkehren", regel=None, ohne=OU, idee="fehlregel_abschneiden", bauplan="b", schema=False, alt=None,
    bestand="rollend-5 ueberschlag „Kim überschlägt 4 987 · 21 … Zeile 1: Ich runde 4 987 auf Tausender: 4 000 … erster Fehler in Zeile …“",
    unterschied="Gleiche Fehlvorstellung (Abschneiden statt Runden), aber andere Leistung: Die Regel ist genannt, gefragt ist die größte mögliche Abweichung zum richtigen Runden (kein falscher Wert als Lösung, B1).")
neu(T, "ueberschlag", "korrektur", "mehrschritt", W(
    "Zwei Kinder überschlagen 4 812 + 3 487. Kind A rundet auf Tausender: 5 000 + 3 000. Kind B rundet auf Hunderter: 4 800 + 3 500. Das genaue Ergebnis ist 8 299. Welche Aussage stimmt?",
    "B ist genauer als A.",
    [("A ist genauer als B.", "Gedacht, der Überschlag mit Tausendern sei genauer (A ergibt 8 000, B 8 300)", abs(8000 - 8299) > abs(8300 - 8299)),
     ("A und B sind gleich genau.", "Gedacht, es sei egal, auf welche Stelle man rundet", abs(8000 - 8299) != abs(8300 - 8299)),
     ("B ist falsch, man darf nur auf Tausender runden.", "Eine falsche Rundungsregel erfunden", 4800 + 3500 == 8300)],
    "A ergibt 5 000 + 3 000 = 8 000, B ergibt 4 800 + 3 500 = 8 300. Das genaue Ergebnis ist 8 299. B liegt nur um 1 daneben, A um 299. "
    "Bei diesen beiden Zahlen ist der Überschlag auf Hunderter also genauer. Das ist nicht bei allen Zahlen so.",
    4812 + 3487 == 8299 and abs(8300 - 8299) < abs(8000 - 8299)), form="zwei_wege", regel=None, ohne=OU, idee="genauigkeit_der_rundung", bauplan="a", schema=True, alt="VT1A-067",
    bestand="rollend-5 ueberschlag „Überschlage 612 + 349 + 98. Weg A rundet auf Hunderter, Weg B auf Zehner. Um wie viel ist B größer?“",
    unterschied="Dort wird der Unterschied zweier Überschläge berechnet; hier wird die Genauigkeit beurteilt. Weil das genaue Ergebnis genannt ist, genügt Ausrechnen und Vergleichen; ich zähle die Aufgabe als Schema.")
neu(T, "ueberschlag", "sicherung", "transfer", W(
    "Ein Kind will wissen, ob ein Geldbetrag für einen Einkauf reicht. Es überschlägt die Kosten und rundet dabei alle Zahlen auf. Welche Aussage über so einen Überschlag stimmt?",
    "Liegt er unter dem Geldbetrag, reicht das Geld sicher.",
    [("Liegt er über dem Geldbetrag, reicht das Geld sicher nicht.", "Übersehen, dass der aufgerundete Überschlag zu groß ist: 26 Karten zu 19 € kosten 494 €, der Überschlag 30 · 20 = 600 liegt aber über 500 €", 26 * 19 <= 500 < 30 * 20),
     ("Er zeigt nie sicher, ob das Geld reicht.", "Nicht gesehen, dass ein zu großer Überschlag unter dem Betrag sicher reicht: 4 · 20 = 80 € für 4 Spiele zu 19 € bei 100 €", 4 * 19 <= 4 * 20 <= 100),
     ("Er ist immer kleiner als die genauen Kosten.", "Auf- und Abrunden verwechselt: Wer aufrundet, rechnet mit größeren Zahlen", 30 * 20 > 26 * 19)],
    "Wer alle Zahlen aufrundet, rechnet mit größeren Zahlen; der Überschlag ist also mindestens so groß wie die genauen Kosten. Liegt er trotzdem unter dem Geldbetrag, reicht das Geld sicher. "
    "Liegt er darüber, ist nichts entschieden: Bei 26 Karten zu 19 € ist 30 · 20 = 600 mehr als 500 €, genau kosten sie aber nur 494 €.",
    all(-(-a // 10) * 10 * (-(-b // 10) * 10) >= a * b for a in range(10, 99) for b in range(10, 99))), regel=None, ohne=OU, idee="sicher_entscheiden", bauplan="f", schema=False, alt=None,
    bestand="themen ueberschlag „Stimmt die Aussage? Rundet man beim Überschlag einer Summe beide Zahlen auf, ist der Überschlag größer als das genaue Ergebnis.“",
    unterschied="Ähnliche Einsicht (aufgerundet heißt zu groß), weitergeführt zur Folgerung, wann ein Überschlag eine Ja-Nein-Frage sicher entscheidet. Kein Verfahren ist vorgeschrieben, die Frage gilt für jeden Einkauf (Urteil 1237: vorher Schema nach A(c)).")
neu(T, "ueberschlag", "sicherung", "mehrschritt", W(
    "Ein Kind überschlägt 7 236 : 9 mit 7 000 : 10 = 700. Ist das genaue Ergebnis größer oder kleiner als 700?",
    "Größer: Beide Rundungen machen das Ergebnis des Überschlags kleiner.",
    [("Kleiner: Das Aufrunden von 9 auf 10 macht den Überschlag zu groß.", "Gedacht, Aufrunden mache immer ein zu großes Ergebnis; beim Teilen durch eine größere Zahl wird es aber kleiner", 7236 // 9 > 700),
     ("Genau gleich: Die beiden Rundungen gleichen sich aus.", "Gedacht, Ab- und Aufrunden höben sich auf", 7236 / 9 != 700),
     ("Das lässt sich ohne genaue Rechnung nicht sagen: Beim Teilen verrät ein Überschlag nie die Richtung.", "Nicht gesehen, dass beim Teilen beide Rundungen in dieselbe Richtung wirken", 7000 / 10 < 7236 / 10 < 7236 / 9)],
    "7 236 wurde auf 7 000 abgerundet: Wer weniger verteilt, bekommt je Teil weniger. 9 wurde auf 10 aufgerundet: Wer auf mehr Teile verteilt, bekommt je Teil auch weniger. "
    "Beide Rundungen machen den Überschlag kleiner, also ist das genaue Ergebnis größer als 700. Genau: 7 236 : 9 = 804.",
    7236 // 9 == 804 > 700 and 7236 % 9 == 0), form="zwei_wege", regel=None, ohne=OU, idee="richtung_beim_teilen", bauplan="g", schema=False, alt=None,
    bestand="themen ueberschlag „Stimmt die Aussage? Rundet man beim Überschlag einer Summe beide Zahlen auf, ist der Überschlag größer als das genaue Ergebnis.“; „Überschlage 4 812 : 6“",
    unterschied="Dort geht es um die Richtung bei einer Summe oder um das Bilden eines Überschlags; hier wird die Richtung beim Teilen beurteilt, wo Aufrunden des Teilers das Ergebnis kleiner macht.")
# ═════════ sach ═════════
# Nachbesserung Welle 1 (Blindlösung): bisher Tarifvergleich mit Grundgebühr – trifft die Etappe (Rückwärtsarbeiten) nicht.
# Jetzt: ein falscher Rückweg (Schritte in der Reihenfolge der Geschichte umgekehrt) ist gegeben; man muss ihn nachvollziehen und richtig rückwärts rechnen.
neu(T, "sach", "test", "rueckwaerts", Z(
    "Bei einem Losverkauf gehen von den Einnahmen zuerst 60 € für die Preise ab. Den Rest teilen 5 Gruppen gleich auf. "
    "Ein Kind will die Einnahmen rückwärts finden. Es beginnt mit dem Betrag einer Gruppe, rechnet zuerst plus 60 € und danach mal 5 und erhält 370 €. Wie viel Euro wurden wirklich eingenommen?",
    130, "(370 // 5 - 60) * 5 + 60", lambda: next(e for e in range(60, 1000) if (e - 60) % 5 == 0 and ((e - 60) // 5 + 60) * 5 == 370),
    "Das Kind hat die Schritte in der falschen Reihenfolge umgekehrt. Man geht seinen Weg zurück: 370 : 5 = 74 und 74 − 60 = 14. Jede Gruppe bekam also 14 €. "
    "Richtig rückwärts beginnt man mit dem letzten Schritt, dem Teilen: 14 · 5 = 70. Dann kommen die 60 € für die Preise wieder dazu: 70 + 60 = 130. "
    "Probe: 130 − 60 = 70 und 70 : 5 = 14. Das Kind hat die 60 € fünfmal statt einmal gezählt, darum ist sein Ergebnis um 240 € zu groß.",
    [(370, "Dem Kind geglaubt und seine Zahl übernommen, ohne den Weg zu prüfen", "370"),
     (14, "Nur den Betrag je Gruppe bestimmt: 370 : 5 − 60", "370 // 5 - 60"),
     (70, "Den Betrag je Gruppe richtig mal 5 genommen, die 60 € für die Preise aber nicht wieder dazugezählt", "(370 // 5 - 60) * 5"),
     (310, "Gedacht, das Kind habe nur die 60 € zu viel: 370 − 60", "370 - 60")]), form="umkehren", regel=RG, idee="falschen_rueckweg_nachvollziehen", bauplan="b", schema=False, alt=None,
    bestand="themen sach „Aus der Klassenkasse gehen 250 € an den Bus. Den Rest teilen 4 Gruppen gleich auf, jede bekommt 58 €. Wie viel Euro waren in der Kasse?“; Lernkarte sach, Fehler „35 + 180 = 215, dann 215 · 4 = 860 €“",
    unterschied="Dort ist der Betrag je Gruppe gegeben und wird rückwärts gerechnet; hier fehlt er, gegeben ist nur das Ergebnis eines Rückwegs in falscher Reihenfolge. Man muss den falschen Weg umkehren und dann richtig rückwärts rechnen. "
    "Warum kein Schema: Das geübte Rückwärts-Format ist nicht direkt anwendbar, weil der Endwert je Gruppe erst aus dem Fehler erschlossen werden muss. Ersetzt den Tarifvergleich (Blindlösung Welle 1: trifft die Etappe nicht).")
neu(T, "sach", "korrektur", "darstellung", W(
    "Eine Klasse mietet einen Bus zu einem festen Preis und teilt die Kosten gleichmäßig auf alle mitfahrenden Kinder auf. Wie ändert sich der Betrag für jedes Kind, wenn doppelt so viele Kinder mitfahren?",
    "Der Betrag halbiert sich.",
    [("Er wird doppelt so groß.", "Gedacht, mehr Kinder machten alles teurer", None),
     ("Er bleibt gleich.", "Gedacht, nur der Buspreis bestimme den Betrag", None),
     ("Er wird um 2 € kleiner.", "Verdoppeln mit Plus 2 verwechselt", None)],
    "Der Buspreis bleibt gleich und wird durch die Zahl der Kinder geteilt. Bei doppelt so vielen Kindern teilt man durch die doppelte Zahl, also bekommt jedes Kind die Hälfte des Betrags. "
    "Beispiel: 480 € für 20 Kinder sind 24 € je Kind, für 40 Kinder 12 € je Kind.",
    480 // 20 == 2 * (480 // 40)), form="bruecke", regel=RG, idee="aufteilen_wirkung", bauplan="e", schema=False, alt=None,
    bestand="themen sach „Aus der Klassenkasse gehen 250 € an den Bus. Den Rest teilen 4 Gruppen gleich auf …“",
    unterschied="Dort wird ein Betrag zurückgerechnet; hier wird ohne Zahlen beurteilt, wie sich der Anteil bei doppelter Zahl der Kinder ändert. Ersetzt die Deutung eines Rests (zweite Schema-Aufgabe nach Urteil 1237).")
neu(T, "sach", "korrektur", "mehrschritt", W(
    "Ein Heft kostet bei Mia □ €. Mia kauft 8 Hefte zu je □ € und 8 Stifte zu je 3 €. Tom kauft 8 Hefte zu je (□ + 1) € und 8 Stifte zu je 1 €. Für □ steht eine beliebige der Zahlen 1, 2, 3, … Welche Aussage stimmt?",
    "Mia bezahlt 8 € mehr als Tom.",
    [("Tom zahlt 8 € mehr.", "Den Unterschied richtig bestimmt, aber die Richtung vertauscht: Toms Hefte sind teurer, seine Stifte aber viel billiger", 8 * 3 > 8 * 1 + 8 * 1),
     ("Mia und Tom zahlen gleich viel.", "Gedacht, die teureren Hefte und die billigeren Stifte glichen sich genau aus", 8 * 3 - 8 * 1 == 16),
     ("Das hängt vom Heftpreis □ ab.", "Nicht gesehen, dass 8 · □ bei beiden vorkommt und sich beim Vergleich aufhebt", all((8 * h + 8 * 3) - (8 * (h + 1) + 8 * 1) == 8 for h in range(1, 100)))],
    "Mia zahlt 8 · □ + 8 · 3 = 8 · □ + 24 Euro. Tom zahlt 8 · (□ + 1) + 8 · 1 = 8 · □ + 8 + 8 = 8 · □ + 16 Euro, denn beim Verteilen wird auch die 1 mit 8 malgenommen. "
    "Beide zahlen 8 · □ für den Grundpreis der Hefte; Mia zahlt darüber hinaus 24 €, Tom nur 16 €. Also zahlt Mia 8 € mehr, egal welche Zahl □ ist.",
    all((8 * h + 8 * 3) - (8 * (h + 1) + 8 * 1) == 8 for h in range(1, 200)), lage=LAGE_053), form="zwei_wege", regel=RA, idee="ausklammern_im_sachkontext", bauplan="e", schema=False, alt=None,
    bestand="themen verteilen „Ein Kino verkauft am Samstag 37 und am Sonntag 63 Karten zu je 9 €“ (andere Etappe); themen sach „Ein Schulkino verkauft 249 Karten zu je 8 €. Die Filmmiete kostet 200 €.“",
    unterschied="Dort wird ein Betrag ausgerechnet; hier ist der Heftpreis □ unbekannt, und der Vergleich gelingt nur, wenn man 8 · (□ + 1) verteilt und 8 · □ auf beiden Seiten erkennt. Warum kein Schema: □ ist beliebig, nichts ist durchzuprobieren, kein Wert im Text verrät die Ersparnis; das Verteilungsgesetz trägt die Lösung (Vorschlag der Vorprüfung W1-4, A1).")
neu(T, "sach", "sicherung", "begruenden", W(
    "Mia und Tom starten mit derselben Zahl. Mia addiert zuerst 6 und verdoppelt dann. Tom verdoppelt zuerst und addiert dann 6. Welche Aussage über die beiden Ergebnisse stimmt?",
    "Mias Ergebnis ist immer um 6 größer als Toms.",
    [("Die Ergebnisse sind immer gleich groß.", "Die Reihenfolge der Schritte für egal gehalten", (9 + 6) * 2 != 9 * 2 + 6),
     ("Toms Ergebnis ist immer um 6 größer als Mias.", "Die Richtung vertauscht: Bei Mia wird auch die 6 verdoppelt, ihr Ergebnis ist größer", (9 + 6) * 2 != 2 * (9 * 2 + 6)),
     ("Mal ist Mias, mal Toms Ergebnis größer, je nach Startzahl.", "Gedacht, es hänge von der Startzahl ab; Mia hat aber immer 12 dazu, Tom nur 6", all((x + 6) * 2 > x * 2 + 6 for x in range(100)))],
    "Mia rechnet (Zahl + 6) · 2, das ist Zahl · 2 + 12, denn auch die 6 wird verdoppelt. Tom rechnet Zahl · 2 + 6. Beide haben das Doppelte der Zahl, Mia dazu 12, Tom nur 6. "
    "Also ist Mias Ergebnis immer um 6 größer, egal mit welcher Zahl beide starten. Beispiel mit 9: Mia 30, Tom 24.",
    all((x + 6) * 2 - (x * 2 + 6) == 6 for x in range(1000))), regel=RG, idee="reihenfolge_wirkung", bauplan="f", schema=False, alt=None,
    bestand="rollend-5 sach „Ich denke mir eine Zahl. Ich addiere 12 und multipliziere die Summe mit 4 …“",
    unterschied="Dort wird ein einzelnes Rätsel rückwärts gelöst; hier wird die Wirkung der Reihenfolge zweier Schritte für alle Startzahlen beurteilt (immer – manchmal), begründet mit dem Verteilungsgesetz.")
neu(T, "sach", "sicherung", "umkehr", W(
    "Vier Gruppen sammeln jede gleich viele Flaschen, x Flaschen je Gruppe. Dazu kommen 12 Flaschen vom Hausmeister, 4 Flaschen gehen kaputt. Am Ende sind es 108 Flaschen. Welche Gleichung beschreibt die Geschichte?",
    "4 · x + 12 − 4 = 108",
    [("4 · x − 12 − 4 = 108", "Die Flaschen vom Hausmeister abgezogen statt dazugezählt", 4 * 31 - 12 - 4 == 108),
     ("4 · x − 12 + 4 = 108", "Plus und Minus bei den 12 und den 4 vertauscht", 4 * 29 - 12 + 4 == 108),
     ("4 · x + 12 + 4 = 108", "Die kaputten Flaschen dazugezählt statt abgezogen", 4 * 23 + 12 + 4 == 108)],
    "Vier Gruppen mit je x Flaschen sind 4 · x. Dazu kommen 12 (plus), 4 gehen kaputt (minus): 4 · x + 12 − 4 = 108. Rückwärts: 108 − 12 + 4 = 100 und 100 : 4 = 25, also x = 25. "
    "Probe: 4 · 25 + 12 − 4 = 108.",
    4 * 25 + 12 - 4 == 108), regel=RG, idee="modellwahl_gleichung", bauplan="h", schema=True, alt="VT1A-076",
    bestand="themen sach „Ein Fest: 39 Gäste zahlen je 4 € Eintritt. Davon gehen 43 € für Getränke ab. Welcher Term …?“",
    unterschied="Modellwahl mit echten Modellfehlern, jede Option mit eigenem, im Modell richtig gerechnetem Ergebnis. Weil man die Geschichte auch direkt rückwärts lösen und die Option mit x = 25 suchen kann, zähle ich die Aufgabe als Schema.")
