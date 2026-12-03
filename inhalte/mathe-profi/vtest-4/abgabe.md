# Abgabe vtest-4 (VT4) zur Gegenprüfung

Zweig `schreiber-vtest-4-k8`, nichts eingespielt, vtest-3 und App-Code unverändert. Stand: Runde 4 (nach Werkstatt-Urteil 1368). Aufruf der Werkzeuge siehe `README.md`; alle vier grün (bauen, gegenrechnung 80 Aufgaben 0 Abweichungen, `tools/vtest_pruefen.py --runde 4`, `pruefen-aufgabentexte.py vtest-4` 0 auffällig).

## Je Thema

| Thema | Aufgaben | Kennungen | md5 der Datei | Lehrplan |
|---|---|---|---|---|
| funktionen.linear | 55 (11 Etappen) | VT4-001 bis 055 | cf29f28964c619c6bb91136856c09ec6 | M8 2 |
| terme.umformen_teil2 | 10 (2 Etappen) | VT4-056 bis 065 | 39a0ca8f3097df9eadfaefb96a9cabba | M7 1 |
| stochastik.grundbegriffe | 15 (3 Etappen) | VT4-066 bis 080 | 320648fa84cabe6a2a6d4da3a0e3a769 | M8 5 |

Je Etappe 1 Test (Stufe 3), 2 Korrektur, 2 Sicherung (eine Stufe 2, eine Stufe 3). Die Datei steht unter `inhalte/mathe-profi/vtest-4/<thema>.json`.

## Etappen (Lernziel, Teilfähigkeit)

Die Teilfähigkeit `t` einer Aufgabe wird in `kern.py` (`_tf`) aus der alten Test-Aufgabe des Lernziels in `inhalte/themen/<thema>.json` gelesen. Im Repo ist `t` für jedes dieser Lernziele gleich dem Lernzielnamen. Was die Datenbank unter diesen Teilfähigkeiten führt, ist aus dem Repo nicht belegbar (kein DB-Zugriff in dieser Arbeit).

| Thema | Etappe (Lernkarte) = Lernziel | Teilfähigkeit t (Repo) | Aufgaben |
|---|---|---|---|
| funktionen.linear | ablesen | ablesen | 001-005 |
| | graph_ablesen | graph_ablesen | 006-010 |
| | zwei_punkte | zwei_punkte | 011-015 |
| | proportional | proportional | 016-020 |
| | aufstellen | aufstellen | 021-025 |
| | schnittpunkte | schnittpunkte | 026-030 |
| | lage | lage | 031-035 |
| | einsetzen | einsetzen | 036-040 |
| | wirkung | wirkung | 041-045 |
| | bueschel | bueschel | 046-050 |
| | deuten | deuten | 051-055 |
| terme.umformen_teil2 | summe_mal_summe | summe_mal_summe | 056-060 |
| | gleichungen_binomisch | gleichungen_binomisch | 061-065 |
| stochastik.grundbegriffe | begriffe | begriffe | 066-070 |
| | rel_haeufigkeit | rel_haeufigkeit | 071-075 |
| | darstellen | darstellen | 076-080 |

## Verlauf der Blindläufe (Zahlen)

Der Blindleser bekommt die Lernkarten in Lernreihenfolge und je Aufgabe nur Text und Optionen (Bilder als Textbeschreibung).

| Lauf | Aufgaben | richtig wie Soll | „zweimal gelesen“ | mit unbekanntem Wort | mit zweiter Lesart | Schwierigkeit leicht / mittel / schwer |
|---|---|---|---|---|---|---|
| 1 (alle 80) | 80 | 80 | 10 (4 linear, 3 umformen, 3 stochastik) | 11 | 34 | 28 / 48 / 4 (Angabe des Lesers) |
| 2 (26 geänderte) | 26 | 26 | 0 | 8 | 16 | 9 / 16 / 1 |
| 3 (13 geänderte plus VT4-009 wegen neuer Bildbeschreibung) | 14 | 14 | 0 | 7 | 9 | 6 / 7 / 1 |
| 4 (27 geänderte, Paket 4) | steht aus | steht aus | steht aus | steht aus | steht aus | steht aus |

Lauf 2: Wörter wie Vorzeichen, ganze Zahl, gerade Zahl und das Rechnen mit negativen Zahlen gelten nach Rückmeldung der Koordination für Klasse 8 als Vorwissen (kein Handlungsbedarf).

Geänderte Aufgaben je Lauf:
- Runde 2 (26): funktionen.linear 001, 009, 010, 011, 013, 016, 024, 028, 029, 035, 037, 041, 048; terme.umformen_teil2 056, 057, 059, 061, 064; stochastik.grundbegriffe 066, 067, 068, 069, 070, 074, 076, 079.
- Runde 3 (13): 006, 008, 011, 016, 024, 029, 041 (funktionen.linear), 066, 067, 068, 070, 074, 076 (stochastik.grundbegriffe). Davon neu geschrieben: 006 und 008 (mit Bild), 011, 016, 041, 067, 076; nur im Text geschlossen: 024, 029, 066, 068, 070, 074.
- Als blind geprüft gelten alle übrigen Aufgaben (Lauf 1 oder Lauf 2). Paketdateien: `blind/paket-<thema>.md` (alle), `paket2-<thema>.md`, `paket3-<thema>.md` (nur geänderte; umformen hat in Runde 3 keine Änderung).

## Was in Runde 3 geändert wurde (zu den Punkten 1 bis 4 der Rückmeldung)

- VT4-010: unverändert. Die „gekippte Stufe“ (3 nach rechts, 4 nach oben, Ergebnis 5) ist dort das beabsichtigte Fehlbild (Option 5, „12 : 3 + 1“).
- VT4-016: neu (Test). Zwei Ursprungsgeraden, gefragt „um wie viel ist der y-Wert von h bei x = 3 größer als der y-Wert von g“; ein Neuwert von y ist keine zweite Lesart mehr, weil nach einem Unterschied zweier Geraden gefragt wird.
- VT4-024: „genau festlegt“ ersetzt durch „reicht aus, um m und t auszurechnen“; Option D lautet „schneidet irgendwo die x-Achse“ und nennt keinen Punkt.
- VT4-029: Zusatz „(nicht auf der y-Achse)“.
- VT4-041: neu (Test, war „leicht“): Die Gerade der Schar y = (k − 4) · x + 2k geht durch P(3 | 8); aus dem Einsetzen folgt k = 4, dann ist die Steigung k − 4 = 0 zu deuten (waagrecht). Fehlbilder: 2k nur als k gerechnet, 5k = 20 nicht geteilt, k − 4 = 0 zu k = −4 gelöst.
- VT4-056: war schon geschlossen („a ist kleiner als b“, so im Lauf 2 bestätigt); das Format erlaubt keine beiden Reihenfolgen als richtig, deshalb bleibt die Angabe im Text.
- VT4-066: Zusatz „bei gleichen Zahlen gehört das Paar nicht zu E“; „größer“ ist damit nicht als „größer oder gleich“ lesbar.
- VT4-067: neu, ohne Baum und ohne den Fehler, den die Karte wörtlich nennt: Glücksrad und Münze, Paare entstehen durch mal (3 · 2 = 6), nicht durch plus (3 + 2).
- VT4-068: E₁ und E₂ sind im Text benannt.
- VT4-070: „Mindestens einer der beiden Würfe zeigt eine Sechs“, dazu der Satz, dass (6 | 6) dazugehört.
- VT4-074: zweite Reihe mit 200 Würfen und gleicher relativer Häufigkeit; gefragt sind die Sechsen der zweiten Reihe.
- VT4-076: neu (Test): „genau eines von beiden“ mit 30 Kindern, 18 Fahrrad, 17 Roller, 12 beides (Antwort 11).

## Grafik (f.grafik)

`f.grafik` (typ koordinaten, wie bei den Übungen) ist in Verstehens-Aufgaben erlaubt. Etappe graph_ablesen: VT4-006 (Steigung am Graphen lesen, Zielpunkt liegt außerhalb des Ausschnitts), VT4-008 (fallende Gerade, Gleichung ablesen) und VT4-009 (Gleichung mit gezeichnetem Steigungsdreieck) lesen aus einem Graphen. VT4-007 (Fehler in einer Zeichenbeschreibung) und VT4-010 (Gitterpunkte zählen) lesen nichts aus einem Graphen und bleiben Text. Der Blindleser bekommt für die Bilder eine Textbeschreibung („Gitterpunkte der Geraden, die im Bild liegen“). Ob die App die Bilder dieser Verstehens-Aufgaben so zeichnet wie die der Übungen, habe ich nicht in der App geprüft.

## Test gegen die übrigen vier Aufgaben der Etappe

Schwierigkeit = Einschätzung des Blindlesers im Feld „unsicher“ (L1 = Lauf 1, L2 = Lauf 2, wo die Aufgabe geändert wurde; „neu“ = noch nicht gelesen). Schritte = meine Zählung der Rechen- und Denkschritte bis zur Antwort. Urteil: „klar“ = Test hat die meisten Schritte und ist nicht leichter eingestuft als eine andere Aufgabe; „gleichauf“ = gleiche Einstufung und gleiche Schrittzahl wie mindestens eine andere Aufgabe; „neu“ = in Runde 3 neu geschrieben, weil der Test leichter eingestuft war oder gleichauf lag.

| Test | Leser Test (L1 / L2) | Leser übrige vier (jeweils neueste Einstufung) | Schritte Test / übrige | Urteil |
|---|---|---|---|---|
| VT4-001 ablesen | leicht / mittel | 002 mittel; 003, 004, 005 leicht | 3 / 2, 2, 2, 2 | klar (mehr Schritte, 002 gleich eingestuft) |
| VT4-006 graph_ablesen | mittel / mittel (Lauf 3) | 007 leicht; 008 leicht (Lauf 3); 009 leicht; 010 mittel | 3 / 2, 2, 2, 2 | gleichauf mit 010 in der Einstufung, mehr Schritte |
| VT4-011 zwei_punkte | mittel / leicht; Lauf 3 mittel | 012 mittel; 013, 014, 015 leicht | 3 / 2, 2, 2, 2 | klar nach Schritten |
| VT4-016 proportional | mittel / mittel | 017 mittel; 018, 019 leicht; 020 mittel | 3 / 3, 2, 2, 2 | neu, aber gleichauf mit 017 in den Schritten |
| VT4-021 aufstellen | mittel / – | 022 mittel; 023 leicht; 024 mittel; 025 mittel | 3 / 2, 2, 2, 2 | klar nur nach Schritten (vier gleich eingestuft) |
| VT4-026 schnittpunkte | mittel / – | 027 mittel; 028 leicht; 029 mittel; 030 mittel | 3 / 2, 1, 2, 2 | klar nur nach Schritten |
| VT4-031 lage | mittel / – | 032, 033, 034 leicht; 035 mittel | 3 / 2, 1, 1, 3 | gleichauf mit 035 |
| VT4-036 einsetzen | mittel / – | 037 schwer (Vorzeichenregel, gilt als Vorwissen); 038 leicht; 039 mittel; 040 mittel | neu 3 / 2, 1, 2, 2 | neu in Runde 4 (k steht zweimal; anderer Rechenweg als 039) |
| VT4-041 wirkung | mittel / leicht; Lauf 3 schwer | 042 mittel; 043 leicht; 044 mittel; 045 mittel | 4 / 2, 1, 2, 3 | klar |
| VT4-046 bueschel | mittel / – | 047 mittel; 048 mittel; 049 leicht; 050 mittel | neu 3 / 2, 1, 1, 2 | neu in Runde 4 (ohne Kenntnis des Büschelpunkts nicht lösbar) |
| VT4-051 deuten | mittel / – | 052, 053 leicht; 054 mittel; 055 mittel | 3 / 2, 1, 3, 2 | gleichauf mit 054 |
| VT4-056 summe_mal_summe | schwer / mittel | 057 mittel; 058 leicht; 059 mittel; 060 mittel | 3 / 2, 1, 3, 2 | gleichauf mit 059 |
| VT4-061 gleichungen_binomisch | schwer / mittel | 062 mittel; 063 mittel; 064 mittel; 065 mittel | 4 / 3, 2, 3, 3 | klar nach Schritten (alle mittel) |
| VT4-066 begriffe | leicht / mittel (Text in Runde 3 geschlossen) | 067 neu; 068, 069 leicht; 070 mittel | 3 / 2, 1, 1, 2 | klar (mehr Schritte); 070 gleich eingestuft |
| VT4-071 rel_haeufigkeit | mittel / – | 072, 073 leicht; 074 leicht (L2); 075 leicht | 3 / 2, 1, 2, 1 | klar |
| VT4-076 darstellen | mittel / mittel; Lauf 3 leicht (Fassung „genau eines“) | 077 mittel; 078 leicht; 079 mittel; 080 leicht | neu 3 / 2, 1, 3, 2 | neu in Runde 4 (Tafel mit gegebenem Feld „weder noch“, Frage „Roller, aber kein Fahrrad“) |

Bei VT4-041, 016 und 076 liegt die neue Fassung erst im Paket 3; die Einstufung des Blindlesers dazu steht aus. Die Spalte „Leser übrige vier“ ist aus `blind/antworten-*.json` und `blind/antworten2-*.json` gelesen.

## Offene Zweifel

1. 036, 046 und 076 sind in Runde 4 neu geschrieben; 016, 031, 051 und 056 bleiben unverändert (Einzelheiten zu 1368 siehe Werkstatt).
2. VT4-066 (Test) liegt in den Schritten (3) nur knapp über 070 (2); beide sind im Lauf 2 „mittel“.
3. VT4-002: Der Leser erwog „Betrag 2, also kein Fehler“. Das widerspricht der Frage nach dem Fehler; unverändert.
4. VT4-006, 007, 012, 048, 051, 071: Zweite Lesarten sind dort die beabsichtigten Fehlbilder (gekippte Stufe, Zeile 3 als erster Fehler, „unendlich viele“, vertauschte Koordinaten, Mittelwert der Anteile) und bleiben.
5. Kehrwert in VT4-031, 045 und 050 kommt nur aus dem Fehlerhinweis der Karte 7 („Produkt −1“), nicht aus dem Aufgabentext; der Leser kam damit zurecht, die Karte erklärt das Wort aber nicht.
6. VT4-056 ist eine Rückwärts-Aufgabe (a und b aus x² + 7x + 12) und durch Probieren lösbar; die Karte zeigt nur die Vorwärtsrichtung.
7. VT4-022 und 025: unverändert („gleichmäßig“ steht in 025 im Text).
8. Die Bilder in VT4-006, 008 und 009 sind nur über die Textbeschreibung blind geprüft; ein Blick auf die gezeichneten Bilder in der App steht aus.
9. Die Bestandsprüfung `tools/vtest_pruefen.py` (V13, V15) lief grün; Hinweis: `vtest-1/auswahl.json` trägt die Runde „4“ und drei Ergänzungs-Einträge (nicht eingespielt).

## Runde 4: Werkstatt-Urteil 1368, je Punkt erledigt wie

Die Einzelheiten des Urteils stehen in der Werkstatt unter 1368 und sind hier nicht wiedergegeben; unten steht je Thema, was geändert wurde.

- **terme.umformen_teil2:** 056 und 061 bleiben. Zusätzlich Denkhilfe im Lösungsweg („Welche Faktorpaare hat 12? Nur bei einem Paar ist die Summe 7.“ bei 056; „Erst beide Quadrate ausmultiplizieren; die x²-Glieder heben sich auf.“ bei 061).
- **VT4-006:** Text ergänzt: „jedes Mal bis zum nächsten Gitterpunkt der Geraden“. Damit ist (4 | 6) nicht mehr als Stufe lesbar. Denkhilfe im Lösungsweg.
- **VT4-036:** neu. Schar y = (k + 1) · x + k durch P(2 | 11); k steht zweimal in der Gleichung und muss zusammengefasst werden (k = 3), dann y bei x = 5 (23). In 039 steht k nur im Faktor.
- **VT4-046:** neu. g: y = 2x + 1 und h: y = −x + 7 gehören zu einem Büschel; gesucht sind der gemeinsame Punkt Z (2 | 5) und der y-Wert bei x = 0 einer dritten Geraden mit m = 4 (−3). Die Aufgabe setzt voraus, dass alle Geraden des Büschels durch Z gehen.
- **VT4-076:** neu. 30 Kinder, 17 Fahrrad, 15 Roller, 6 weder noch; gefragt: Roller, aber kein Fahrrad (7). Das Feld „weder noch“ ist gegeben, die anderen folgen aus den Summen (drei Schritte, rückwärts), 079 braucht nur Differenzen.
- **VT4-071:** „Gib sie als Dezimalzahl an.“ im Text (die Bewertung nimmt 0,15, aber nicht 15 % oder 3/20).
- **VT4-066:** keine Änderung.
- **Denkhilfen bei Rückwärts- und Umkehraufgaben (im Lösungsweg `w`):** VT4-006, 011, 023, 026, 029, 036, 046, 056, 061.
- **Gliederung der Fehlerzeilen-Aufgaben** (VT4-002, 007, 012, 017, 022, 027, 032, 037, 042, 047, 052, 057, 062, 067, 072, 077): Die Zeilen stehen jetzt in einer Tabelle in `f.grafik` (`typ: "tabelle"`, `kopf: ["Zeile", "Das Kind schreibt"]`, `zeilen: [["1", "…"], …]`), genau wie der Bestand es schon tut (zum Beispiel `inhalte/mathe-profi/aufgaben-auftrag1.json`, dort mit erster Spalte „Zeile 1“). `lernen.js` zeichnet diese Tabelle heute (`lernAufgabe` ruft für `f.grafik` mit Typ ungleich Zahlenstrahl `lernBild` auf, und dort `lernTafelRoll(lernTabelle(b))`). Der Fragetext besteht nur noch aus Einleitung und Frage (höchstens etwa 130 Zeichen bis auf 067 und die Aufgaben mit langer Frage), die Zeilen sind auf höchstens etwa 55 Zeichen gekürzt. Damit hängt die Freigabe nicht von App 0.99.5 ab. `kern.py` (`_zeilen_gliedern`) erzeugt die Tabelle beim Bauen aus den „Zeile n:“-Zeilen der Quelltexte. `tools/vtest_pruefen.py` liest für V8 die Zeilen jetzt auch aus einer Tabelle in `f.grafik` (neue Funktion `zeilen_text`); für die Blindleser gibt `blind_pakete.py` die Tabelle als „Zeile n: …“ aus.
- **Abschlussprotokolle der Blindläufe:** `blind/antworten3-*.json` und `blind/auswertung3-*.txt` sind eingecheckt (14 von 14 wie Soll).
- **Blindpaket 4:** `blind/paket4-<thema>.md`, 27 geänderte Aufgaben (18 funktionen.linear, 4 terme.umformen_teil2, 5 stochastik.grundbegriffe).

## Runde 4, Nachbesserung nach Urteil 1374 (nur VT4-076)

- **VT4-076 (Test darstellen):** Mit den alten Zahlen genügte 30 − 17 − 6 = 7; weder die zweite Angabe (15 Roller) noch die Überschneidung wurden gebraucht. Jetzt zwei Felder, "Beides: □ Kinder, nur Roller: □ Kinder", Antwort [8, 7]. Nachgerechnet: beides 17 + 15 − (30 − 6) = 8, nur Roller 15 − 8 = 7; Probe 9 (nur Fahrrad) + 8 + 7 + 6 = 30. Die Zahlen blieben unverändert. Fehlbilder je Feld mit Rechnung (24, 32, 2 bei "beides"; 13, 15, 9 bei "nur Roller").
- Änderung in `e_stochastik.py`, Erwartungswert in `gegenrechnung.py` (Brute-Force über die Zahl der Kinder mit beidem, genau eine Lösung). Alle anderen Themendateien unverändert (md5 wie vorher).
- Blindpaket 5: `blind/paket5-stochastik.grundbegriffe.md` (nur VT4-076), noch ungelesen. Offen: ob der Weg über die Vierfeldertafel ohne Hinweis gefunden wird (Karte "darstellen").
