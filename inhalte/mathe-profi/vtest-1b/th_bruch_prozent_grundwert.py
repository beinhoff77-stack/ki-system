T = "bruch.prozent_grundwert"
LP = "M7 3 Lineare Gleichungen und Vertiefung der Prozentrechnung (vermehrter und verminderter Grundwert, komplexere Prozentaufgaben)"
# Welle 3, Kind 2 (Klasse 8, Wiederholung Klasse 7). Lernziele vermehrt, zurueck, mehrfach, argumente (Muster RVRVRVRV; formel mit Zinseszins-Potenz bleibt R).
# Je Lernziel 1 Test + 2 Korrektur + 2 Sicherung, Feld schema.

REGEL[(T, "vermehrt")] = REGEL[(T, "mehrfach")] = REGEL[(T, "argumente")] = "id.verhaeltnisse.prozent"
REGEL[(T, "zurueck")] = "rr.gegenrechnung"
ABG[(T, "vermehrt")] = "Die Übungen rechnen einen vermehrten Grundwert aus; hier werden zwei Erhöhungen mit verschiedenen Grundwerten verglichen, aus dem Faktor die Erhöhung in Euro bestimmt, ein falscher Faktor gefunden und ein Faktor auf einen zweiten Preis übertragen."
ABG[(T, "zurueck")] = "Die Übungen teilen durch den Faktor; hier wird der Unterschied zum falschen Abziehen der Prozente ausgerechnet, nach Rabatt zurückgerechnet und eine falsche Begründung („die Prozente beziehen sich auf den neuen Preis“) erkannt."
ABG[(T, "mehrfach")] = "Die Übungen multiplizieren Faktoren; hier wird die nötige Gegenänderung bestimmt, aus einem Gesamtfaktor auf zwei gleiche Änderungen zurückgeschlossen und gezeigt, dass die Reihenfolge der Änderungen keine Rolle spielt."
ABG[(T, "argumente")] = "Die Übungen prüfen eine Werbeaussage; hier wird die wahre Ersparnis bei zwei Rabatten berechnet, rückwärts ein Einzelrabatt bestimmt, ein mathematisches von einem außermathematischen Argument getrennt und ein falscher Schluss in einer Rechnung gefunden."

# ───────── vermehrt ─────────
neu(T, "vermehrt", "test", "transfer", L(
    "Ein Koch verdient 2 400 € im Monat und bekommt 5 % mehr. Eine Gärtnerin verdient 2 300 € im Monat und bekommt 10 % mehr. Wie hoch ist danach das Gehalt des Kochs, und wie hoch das der Gärtnerin?",
    "Koch: □ €; Gärtnerin: □ €", [2520, 2530], ["2400 * 1.05", "2300 * 1.10"], [2400 + 2400 * 5 // 100, 2300 + 2300 * 10 // 100],
    "Koch: Faktor 1,05, also 2 400 € · 1,05 = 2 520 €. Gärtnerin: Faktor 1,10, also 2 300 € · 1,1 = 2 530 €. Obwohl sie vorher weniger verdiente, verdient die Gärtnerin danach 10 € mehr: "
    "Die Prozente beziehen sich jeweils auf das eigene Gehalt.",
    {0: [(2405, "5 % als 5 € gelesen", "2400 + 5"), (120, "nur die Erhöhung berechnet: 2 400 € · 0,05", "2400 * 0.05")],
     1: [(2310, "10 % als 10 € gelesen", "2300 + 10"), (230, "nur die Erhöhung berechnet: 2 300 € · 0,1", "2300 * 0.1")]}),
    lp=LP, idee="zwei_erhoehungen_vergleichen", schema=False)
neu(T, "vermehrt", "korrektur", "umkehr", Z(
    "Ein Preis von 350 € wird mit dem Wachstumsfaktor 1,12 erhöht. Um wie viel Euro steigt der Preis?",
    42, "350 * 1.12 - 350", "350 * 12 / 100",
    "Neuer Preis: 350 € · 1,12 = 392 €. Er steigt um 392 € − 350 € = 42 €. Der Faktor 1,12 bedeutet 12 % mehr, und 12 % von 350 € sind 42 €.",
    [B("350 * 1.12", "den neuen Preis statt der Erhöhung angegeben"), B("12", "12 % als 12 € gelesen")], einheit="€"),
    form="umkehren", lp=LP, idee="erhoehung_aus_faktor", schema=False)
neu(T, "vermehrt", "korrektur", "mehrschritt", L(
    "Kai berechnet den Preis eines Rads für 450 € nach einer Erhöhung um 6 %. Zeile 1: 6 % sind 6/100. Zeile 2: Der Faktor ist 1 + 6/100 = 1,6. Zeile 3: Neuer Preis: 450 € · 1,6 = 720 €. "
    "In welcher Zeile steckt der erste Fehler, und wie hoch ist der neue Preis richtig?",
    "Fehler in Zeile □; neuer Preis: □ €", [2, 477], ["2", "450 * 1.06"], [2, 450 + 450 * 6 // 100],
    "Zeile 1 stimmt. In Zeile 2 ist 6/100 = 0,06, also ist der Faktor 1,06 und nicht 1,6. Richtig: 450 € · 1,06 = 477 €. Kais 720 € wären 60 % mehr.",
    {0: [(3, "erst den Schluss in Zeile 3 für falsch gehalten", "3"), (1, "die Umrechnung der Prozente in Zeile 1 für falsch gehalten", "1")],
     1: [(720, "Kais Faktor 1,6 übernommen", "450 * 1.6"), (456, "6 % als 6 € gelesen", "450 + 6")]}),
    form="fehler_detektiv", lp=LP, idee="falscher_faktor", schema=False)
neu(T, "vermehrt", "sicherung", "parameter", Z(
    "Ein Preis von 80 € wird um einen Prozentsatz erhöht und beträgt danach 92 €. Ein zweiter Preis von 150 € wird um denselben Prozentsatz erhöht. Wie hoch ist er danach?",
    172.5, "150 * 92 / 80", "150 * 1.15",
    "Der Faktor ist 92 : 80 = 1,15, also 15 % mehr. Zweiter Preis: 150 € · 1,15 = 172,50 €. Gleich bleibt der Faktor, nicht der Betrag: Der erste Preis stieg um 12 €, der zweite um 22,50 €.",
    [B("150 + 12", "denselben Betrag von 12 € addiert statt denselben Prozentsatz"), B("150 + 15", "15 % als 15 € gelesen")], einheit="€"),
    lp=LP, idee="faktor_uebertragen", schema=False)
neu(T, "vermehrt", "sicherung", "darstellung", Z(
    "Im neuen Katalog sind alle Helme 25 % teurer. Wie viel kostet dort ein Helm, der bisher 64 € gekostet hat?",
    80, "64 * 1.25", "64 + 64 / 4",
    "Faktor 1 + 25/100 = 1,25. Neuer Preis: 64 € · 1,25 = 80 €. Probe: 25 % von 64 € sind 16 €, und 64 + 16 = 80.",
    [B("64 + 25", "25 % als 25 € gelesen"), B("64 * 0.25", "nur die Erhöhung berechnet")], einheit="€"),
    lp=LP, idee="vermehrt_rechnen", schema=True)

# ───────── zurueck ─────────
neu(T, "zurueck", "test", "rueckwaerts", L(
    "Ein Konzertticket ist um 25 % teurer geworden und kostet jetzt 60 €. Wie viel kostete es vorher? Lena rechnet anders: Sie zieht 25 % von 60 € ab. Um wie viel Euro liegt ihr Ergebnis unter dem richtigen Preis?",
    "Preis vorher: □ €; Lena liegt darunter um: □ €", [48, 3], ["60 / 1.25", "60 / 1.25 - 60 * 0.75"], [next(p for p in range(1, 200) if p * 125 == 6000), 48 - 45],
    "Neuer Preis = alter Preis · 1,25, also zurück: 60 € : 1,25 = 48 €. Probe: 48 € · 1,25 = 60 €. Lena rechnet 60 € · 0,75 = 45 €. Ihr Ergebnis liegt 3 € zu tief, "
    "weil sich die 25 % auf den kleineren alten Preis beziehen, nicht auf 60 €.",
    {0: [(45, "25 % von 60 € abgezogen wie Lena", "60 * 0.75"), (75, "mit 1,25 malgenommen statt geteilt", "60 * 1.25")],
     1: [(0, "geglaubt, beide Wege führten zum selben Preis", "0"), (15, "die 25 % von 60 € als Unterschied genommen", "60 * 0.25")]}),
    lp=LP, idee="teilen_statt_abziehen", schema=False)
neu(T, "zurueck", "korrektur", "umkehr", Z(
    "Ein Rucksack kostet mit 19 % Mehrwertsteuer 71,40 €. Wie hoch ist der Nettopreis?",
    60, "71.4 / 1.19", "7140 / 119",
    "Der Preis mit Steuer sind 119 % des Nettopreises. Zurück: 71,40 € : 1,19 = 60 €. Probe: 60 € · 1,19 = 71,40 €.",
    [B("71.4 * 0.81", "19 % vom Preis mit Steuer abgezogen"), B("71.4 * 1.19", "mit 1,19 malgenommen statt geteilt")], einheit="€"),
    lp=LP, idee="nettopreis", schema=True)
neu(T, "zurueck", "korrektur", "darstellung", Z(
    "Nach 30 % Rabatt zahlt man für eine Jacke 56 €. Wie hoch war der Preis vor dem Rabatt?",
    80, "56 / 0.7", "560 / 7",
    "Nach 30 % Rabatt bleiben 70 %, der Faktor ist 0,7. Zurück: 56 € : 0,7 = 80 €. Probe: 80 € · 0,7 = 56 €.",
    [B("56 * 1.3", "30 % auf 56 € aufgeschlagen statt durch 0,7 zu teilen"), B("56 * 0.7", "noch einmal den Rabatt abgezogen")], einheit="€"),
    lp=LP, idee="zurueck_nach_rabatt", schema=False)
neu(T, "zurueck", "sicherung", "begruenden", W(
    "Ein Preis ist um 20 % gestiegen und beträgt jetzt 60 €. Welche Aussage über den Preis vorher stimmt?",
    "Er war 50 €, denn 60 € sind 120 % des Preises vorher.",
    [("Er war 48 €, denn die 20 % beziehen sich auf den neuen Preis von 60 €.", "die 20 % auf den neuen statt auf den alten Preis bezogen"),
     ("Er war 72 €, denn zurück rechnet man 60 € mal 1,2.", "zurück malgenommen statt geteilt"),
     ("Er war 40 €, denn 20 % mehr heißt 20 € mehr.", "20 % als 20 € gelesen")],
    "Der neue Preis ist der alte Preis mal 1,2. Zurück: 60 € : 1,2 = 50 €. Probe: 20 % von 50 € sind 10 €, 50 € + 10 € = 60 €. Mit 48 € käme man auf 57,60 €, mit 72 € auf 86,40 €, mit 40 € auf 48 €.",
    lambda: F(60) / F(6, 5) == 50 and F(48) * F(6, 5) != 60 and F(72) * F(6, 5) != 60 and F(40) * F(6, 5) != 60, pos=3),
    lp=LP, idee="bezug_auf_alten_preis", schema=False)
neu(T, "zurueck", "sicherung", "mehrschritt", L(
    "Jan sucht den Nettopreis eines Mantels, der mit 19 % Mehrwertsteuer 107,10 € kostet. Zeile 1: Der Preis mit Steuer sind 119 % des Nettopreises. "
    "Zeile 2: Also ziehe ich 19 % von 107,10 € ab und rechne 107,10 € · 0,81. Zeile 3: Der Nettopreis ist rund 86,75 €. In welcher Zeile steckt der erste Fehler, und wie hoch ist der Nettopreis richtig?",
    "Fehler in Zeile □; Nettopreis: □ €", [2, 90], ["2", "107.1 / 1.19"], [2, next(p for p in range(1, 300) if p * 119 == 10710)],
    "Zeile 1 stimmt. In Zeile 2 zieht Jan die 19 % vom Preis mit Steuer ab; sie beziehen sich aber auf den kleineren Nettopreis. Richtig: 107,10 € : 1,19 = 90 €. Probe: 90 € · 1,19 = 107,10 €.",
    {0: [(1, "die Aussage in Zeile 1 für falsch gehalten; sie stimmt", "1"), (3, "erst den Schluss in Zeile 3 für falsch gehalten", "3")],
     1: [(87, "Jans Rechnung übernommen und auf Euro gerundet", "87")]}),
    form="fehler_detektiv", lp=LP, idee="steuer_falsch_abgezogen", schema=False)

# ───────── mehrfach ─────────
neu(T, "mehrfach", "test", "parameter", L(
    "Ein Preis sinkt zuerst um 20 %. Um wie viel Prozent muss er danach steigen, damit er wieder so hoch ist wie am Anfang? "
    "Steigt er nach der Senkung stattdessen um 20 %, um wie viel Prozent liegt er dann unter dem Anfangspreis?",
    "nötige Erhöhung: □ %; unter dem Anfangspreis: □ %", [25, 4], ["(1 / 0.8 - 1) * 100", "(1 - 0.8 * 1.2) * 100"], [next(p for p in range(0, 101) if F(8, 10) * (1 + F(p, 100)) == 1), 100 - 96],
    "Nach 20 % Senkung ist der Faktor 0,8. Damit wieder der Anfangspreis herauskommt, muss der zweite Faktor 1 : 0,8 = 1,25 sein, also 25 % mehr. "
    "Mit 20 % mehr ist der Gesamtfaktor 0,8 · 1,2 = 0,96, also 96 % des Anfangspreises, 4 % weniger. Die 20 % Erhöhung beziehen sich auf den schon gesenkten Preis.",
    {0: [(20, "geglaubt, gleiche Prozente höben sich auf", "20"), (80, "den Faktor 0,8 als Prozentsatz gelesen", "80")],
     1: [(0, "geglaubt, −20 % und +20 % höben sich auf", "0"), (40, "die Prozentsätze addiert", "20 + 20")]}),
    lp=LP, idee="gegenaenderung", schema=False)
neu(T, "mehrfach", "korrektur", "umkehr", Z(
    "Ein Preis steigt zweimal nacheinander um denselben Prozentsatz. Danach ist er 1,21-mal so hoch wie am Anfang. Um wie viel Prozent stieg er jedes Mal?",
    10, "(1.1 - 1) * 100", next(p for p in range(0, 101) if (1 + F(p, 100)) ** 2 == F(121, 100)),
    "Zweimal derselbe Faktor q: q · q = 1,21. Weil 1,1 · 1,1 = 1,21 ist, ist q = 1,1, also 10 % mehr. Die 21 % halbiert ergäben 10,5 %, aber 1,105 · 1,105 ist mehr als 1,21.",
    [B("21 / 2", "die Gesamtänderung halbiert, als ob man Prozente addieren dürfte"), B("21", "die Gesamtänderung als einzelne Änderung genommen")], einheit="%"),
    form="umkehren", lp=LP, idee="gleiche_aenderungen_rueckwaerts", schema=False)
neu(T, "mehrfach", "korrektur", "mehrschritt", Z(
    "Eine Eintrittskarte kostet 36 €. Im Sommer wird sie um 25 % teurer, im Herbst danach um 20 % billiger. Um wie viel Euro hat sich der Preis insgesamt geändert?",
    0, "36 * 1.25 * 0.8 - 36", "45 * 0.8 - 36",
    "Sommer: 36 € · 1,25 = 45 €. Herbst: 45 € · 0,8 = 36 €. Gesamtfaktor 1,25 · 0,8 = 1, der Preis ist wieder 36 €, die Änderung ist 0 €. Die 20 % Senkung beziehen sich auf die schon erhöhten 45 €.",
    [B("36 * (25 - 20) / 100", "die Prozentsätze verrechnet, als dürfe man sie addieren, und den Rest von 36 € genommen"), B("45 - 36", "nur die Erhöhung im Sommer betrachtet")], einheit="€"),
    lp=LP, idee="gesamtaenderung", schema=True)
neu(T, "mehrfach", "sicherung", "begruenden", Z(
    "Zwei Artikel kosten je 300 €. Der erste wird erst um 10 % billiger und dann um 10 % teurer. Der zweite wird erst um 10 % teurer und dann um 10 % billiger. "
    "Um wie viel Euro liegt der Endpreis des zweiten Artikels unter 300 €?",
    3, "300 - 300 * 1.1 * 0.9", "300 - 297",
    "Erster Artikel: 300 € · 0,9 · 1,1 = 297 €. Zweiter Artikel: 300 € · 1,1 · 0,9 = 297 €. Beide Gesamtfaktoren sind 0,99, die Reihenfolge spielt keine Rolle. Der zweite liegt 3 € unter 300 €, nicht bei 303 €.",
    [B("0", "geglaubt, +10 % und −10 % höben sich auf"), B("2 * 3", "beim zweiten Artikel 303 € statt 297 € gerechnet und den Abstand der beiden Endpreise genommen")], einheit="€"),
    lp=LP, idee="reihenfolge_egal", schema=False)
neu(T, "mehrfach", "sicherung", "mehrschritt", L(
    "Tim rechnet für einen Preis von 400 €, der erst um 30 % steigt und dann um 30 % sinkt. Zeile 1: Plus 30 % und minus 30 % heben sich auf. Zeile 2: Der Gesamtfaktor ist 1. "
    "Zeile 3: Der Preis bleibt 400 €. In welcher Zeile steckt der erste Fehler, und wie hoch ist der Endpreis richtig?",
    "Fehler in Zeile □; Endpreis: □ €", [1, 364], ["1", "400 * 1.3 * 0.7"], [1, 400 * 13 * 7 // 100],
    "Schon Zeile 1 ist falsch: Die 30 % Senkung beziehen sich auf den erhöhten Preis. Gesamtfaktor: 1,3 · 0,7 = 0,91. Endpreis: 400 € · 0,91 = 364 €. Zeile 2 und 3 folgen nur aus dem Fehler.",
    {0: [(2, "erst den Gesamtfaktor in Zeile 2 für falsch gehalten; er folgt aus Zeile 1", "2"), (3, "erst den Schluss in Zeile 3 für falsch gehalten", "3")],
     1: [(400, "Tim geglaubt und 400 € behalten", "400"), (280, "nur die Senkung auf 400 € angewandt", "400 * 0.7")]}),
    form="fehler_detektiv", lp=LP, idee="aufheben_falsch", schema=False)

# ───────── argumente ─────────
neu(T, "argumente", "test", "begruenden", L(
    "Ein Laden wirbt: „25 % Rabatt auf alles und an der Kasse noch einmal 20 %. Zusammen 45 % gespart!“ Wie viel Prozent spart man wirklich? Und wie viel Euro spart man bei einem Preis von 80 €?",
    "wirklich gespart: □ %; bei 80 €: □ €", [40, 32], ["(1 - 0.75 * 0.8) * 100", "80 * 0.4"], [100 - 75 * 80 // 100, 80 - 80 * 75 * 80 // 10000],
    "Nach 25 % Rabatt zahlt man 75 %, davon noch 80 %: 0,75 · 0,8 = 0,6. Man zahlt 60 % und spart 40 %, nicht 45 %. Bei 80 €: 80 € · 0,6 = 48 € zahlen, also 32 € gespart. "
    "Das Werbeschild ist kein mathematisches Argument; die Rechnung entscheidet.",
    {0: [(45, "der Werbung geglaubt und die Prozentsätze addiert", "25 + 20"), (60, "den gezahlten Anteil statt der Ersparnis angegeben", "0.75 * 0.8 * 100")],
     1: [(36, "mit den 45 % der Werbung gerechnet", "80 * 0.45"), (48, "den zu zahlenden Preis statt der Ersparnis angegeben", "80 * 0.6")]}),
    lp=LP, idee="werbung_nachrechnen", schema=False)
neu(T, "argumente", "korrektur", "umkehr", Z(
    "Ein Laden will mit zwei gleich großen Rabatten nacheinander insgesamt 36 % Rabatt geben. Wie viel Prozent muss jeder der beiden Rabatte sein?",
    20, "(1 - 0.8) * 100", next(p for p in range(0, 101) if (1 - F(p, 100)) ** 2 == F(64, 100)),
    "Nach 36 % Rabatt zahlt man 64 %, der Gesamtfaktor ist 0,64. Zweimal derselbe Faktor: 0,8 · 0,8 = 0,64, also jeder Rabatt 20 %. Die Hälfte von 36 % wären 18 %, das ergäbe 0,82 · 0,82, also weniger Rabatt.",
    [B("36 / 2", "den Gesamtrabatt halbiert, als ob man Prozente addieren dürfte"), B("64", "den gezahlten Anteil statt des Rabatts genommen")], einheit="%"),
    form="umkehren", lp=LP, idee="einzelrabatt_rueckwaerts", schema=False)
neu(T, "argumente", "korrektur", "darstellung", W(
    "Bei 20 % Rabatt auf 50 € zahlt man 40 €. Welche Begründung ist ein mathematisches Argument dafür?",
    "50 € · 0,8 = 40 €.",
    [("So steht es auf dem Preisschild.", "außermathematisch: ein Schild ist keine Rechnung, die jeder nachprüfen kann"), ("Die Verkäuferin hat es bestätigt.", "außermathematisch: eine Auskunft ist keine Rechnung"),
     ("40 € klingt für diesen Preis fair.", "außermathematisch: ein Gefühl ist keine Rechnung")],
    "Ein mathematisches Argument ist eine Rechnung, die jeder nachprüfen kann: Nach 20 % Rabatt bleiben 80 %, und 50 € · 0,8 = 40 €. Schild, Auskunft und Gefühl sind außermathematische Gründe.",
    lambda: F(50) * F(8, 10) == 40, pos=0),
    lp=LP, idee="mathematisch_oder_nicht", schema=True)
neu(T, "argumente", "sicherung", "begruenden", Z(
    "Ein Kind behauptet: „Erhöht man einen Preis um 50 % und senkt ihn danach um 50 %, kommt wieder der alte Preis heraus, weil 50 − 50 = 0 ist.“ "
    "Prüfe die Behauptung mit einer Rechnung: Welchen Endpreis hat ein Artikel, der vorher 120 € kostete?",
    90, "120 * 1.5 * 0.5", "180 / 2",
    "120 € · 1,5 = 180 €, dann 180 € · 0,5 = 90 €. Der Endpreis ist 90 €, nicht 120 €. Die Rechnung widerlegt die Behauptung; „50 − 50 = 0“ ist kein Argument, weil sich die zweite Änderung auf 180 € bezieht.",
    [B("120", "der Behauptung geglaubt"), B("120 * 1.5", "nur die Erhöhung gerechnet")], einheit="€"),
    lp=LP, idee="behauptung_pruefen", schema=False)
neu(T, "argumente", "sicherung", "mehrschritt", L(
    "Ein Verein hatte 400 Mitglieder. Ein Jahr später waren es 10 % mehr, im Jahr danach 10 % weniger als im Vorjahr. Der Vorstand rechnet: Zeile 1: Nach dem ersten Jahr: 400 · 1,1 = 440. "
    "Zeile 2: Nach dem zweiten Jahr: 440 − 40 = 400. Zeile 3: Also hat der Verein wieder genauso viele Mitglieder wie am Anfang. In welcher Zeile steckt der erste Fehler, und wie viele Mitglieder sind es richtig?",
    "Fehler in Zeile □; Mitglieder: □", [2, 396], ["2", "440 * 0.9"], [2, 440 - 44],
    "Zeile 1 stimmt. In Zeile 2 wurden 10 % von 400 statt von 440 abgezogen. 10 % von 440 sind 44, also 440 − 44 = 396 Mitglieder. Zeile 3 folgt nur aus dem Fehler.",
    {0: [(1, "Zeile 1 für falsch gehalten; sie stimmt", "1"), (3, "erst den Schluss in Zeile 3 für falsch gehalten", "3")],
     1: [(400, "dem Vorstand geglaubt", "400"), (440, "den Stand nach dem ersten Jahr genommen", "440")]}),
    form="fehler_detektiv", lp=LP, idee="schluss_pruefen", schema=False)
