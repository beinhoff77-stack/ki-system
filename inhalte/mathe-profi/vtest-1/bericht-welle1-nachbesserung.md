# Welle 1: Nachbesserung von sieben Test-Aufgaben nach der Blindlösung

Stand 01.12.2026, Zweig `schreiber-w1-fix`. Nicht eingespielt; SQL-Pakete (`tools/tests/aus/`) nicht angefasst.

Anlass: Der Blindlöser hat sieben Test-Aufgaben (Pool `test`, `ersetzt_test: true`) der Welle 1 als zu schwer oder als nicht passend zur Etappe eingestuft. Je Aufgabe wurde zuerst geprüft, ob eine Geschwister-Aufgabe derselben Etappe die Test-Rolle übernehmen kann (Weg A). Das ging in keinem Fall, also wurde jedes Mal neu geschrieben (Weg B). Kennung, Etappe und Antwortform bleiben gleich, ebenso der Pool (`test`) und die Stufe (3). Geändert wurden nur diese sieben Aufgaben.

| Kennung | Runde / Einheit / Etappe | Weg | Antwortform | Lösung |
|---|---|---|---|---|
| VT1A-031 | 1a / zahlen.rechengesetze / vorteil | B | zahl | 177 600 |
| VT1A-051 | 1a / zahlen.rechengesetze / sach | B | zahl | 130 (€) |
| VT1B-027 | 1b / gleichungen.bruch / ueber_kreuz | B | Lücken (vorher Auswahl) | Zeile 2; x = −7 |
| VT1B-032 | 1b / gleichungen.bruch / scheinloesung | B | Lücken | 0; 7 |
| VT1B-037 | 1b / gleichungen.bruch / verhaeltnis | B | zahl | 60 (g) |
| VT2-098 | 2 / zahlen.natuerlich / strahl_eintragen | B | zahl | 6 |
| VT2-038 | 2 / terme.umformen / minusklammer | B | Lücken | 39; 1 |

## Warum nirgends ein Rollentausch (Weg A)

In 1a und 1b vergibt `bauen.py` die Kennungen nach dem Pool (Test zuerst). Ein Tausch hätte dort also auch die Kennungen der beiden Aufgaben getauscht. Den Ausschlag gab aber in allen sieben Fällen der Inhalt:

- **VT1A-031 (vorteil):** Die Geschwister 032 und 033 sind Korrektur und müssen Stufe 2 haben. 034 ist die Schema-Aufgabe der Etappe und darf nie Test sein. Würde 035 (Stufe 2) Test, blieben in der Sicherung 031 und 034, beide Stufe 3; vorgeschrieben ist aber eine Mischung aus Stufe 2 und 3. Außerdem ist 031 auch als Sicherung zu schwer.
- **VT1A-051 (sach):** Keine Geschwister-Aufgabe prüft das Rückwärtsarbeiten, das die Karte lehrt. 054 verlangt das Verteilungsgesetz, 055 ist die Schema-Aufgabe. Der Tarifvergleich passt auch als Sicherung nicht zur Etappe.
- **VT1B-027 (ueber_kreuz):** 030, die einzige andere Aufgabe mit Stufe 3, ist mit p und q ebenso abstrakt. Die alte Test-Aufgabe ist auch als Sicherung zu abstrakt.
- **VT1B-032 (scheinloesung):** 035 (Fehler-Detektiv, Stufe 3) wäre als Test geeignet. Dann müsste aber 032 in die Sicherung, und als Sicherung ist 032 nicht vertretbar (zu schwer, Parameter k, Kürzen). Nach der Vorgabe ist das Weg B.
- **VT1B-037 (verhaeltnis):** 040, die einzige andere Aufgabe mit Stufe 3, prüft „zu beiden Zahlen dasselbe addieren“, nicht die Verhältnisgleichung der Karte. Die Mischungsaufgabe ist auch als Sicherung zu schwer.
- **VT2-098 (strahl_eintragen):** 099 (Stufe 3) prüft den Maßstab des Strahls, nicht das Eintragen. Die alte Aufgabe mit dem kleinsten gemeinsamen Vielfachen ist in Klasse 5 auch als Sicherung kein Stoff.
- **VT2-038 (minusklammer):** Kein Geschwister hat Stufe 3, alle Tests der Runde 2 haben aber Stufe 3. Für einen Tausch hätte man also auch Typ und Stufe ändern müssen. Die Zählaufgabe ist auch als Sicherung zu hart.

## Je Aufgabe

### VT1A-031 (zahlen.rechengesetze, vorteil) – B

- **Alter Mangel:** Gefragt war □ · 23 · △ = 4 600. Man musste 4 600 : 23 rechnen und alle Faktorpaare von 200 suchen. Das ist schriftliches Teilen und Zerlegen und nicht „tauschen und zusammenfassen, um vorteilhaft zu rechnen“. Für einen Abschlusstest der Klasse 5 war es zu schwer.
- **Neue Idee (Bauplan e, Wirkung/Invarianz):** Ein Teilprodukt ist schon bekannt: „Ein Kind hat schon ausgerechnet: 37 · 48 = 1 776. Welchen Wert hat 25 · 37 · 4 · 48?“ Wer verstanden hat, dass Tauschen und Zusammenfassen den Wert nicht ändern, sieht (25 · 4) · (37 · 48) und braucht nur noch 100 · 1 776. Wer von links rechnet, hat einen langen Weg. Die Aufgabe ist kein Rechne-geschickt-Format des Bestands; dort sind alle Faktoren klein.
- **Lösung:** 25 · 37 · 4 · 48 = (25 · 4) · (37 · 48) = 100 · 1 776 = **177 600**.
- **Fehlbilder:** 1 876 (100 zu 1 776 addiert statt malgenommen), 44 400 (nur mit 25 malgenommen, die 4 vergessen), 51 504 (25 und 4 addiert statt malgenommen: 1 776 · (25 + 4)).
- **Geschwister:** 032 vergleicht zwei Produkte, 033 bewertet einen Ausgleich, 034 beurteilt Zeilen (Schema), 035 ändert beide Faktoren. Neu ist hier, ein bekanntes Ergebnis wiederzuverwenden. Am nächsten liegt 032 (auch Umordnen bei großen Zahlen), die Frage ist aber eine andere: dort wird verglichen, hier ein Wert bestimmt.

### VT1A-051 (zahlen.rechengesetze, sach) – B

- **Alter Mangel:** Der Tarifvergleich mit Grundgebühr und Preis je Gigabyte prüft, zwei Modelle zu vergleichen. Die Karte `sach` lehrt etwas anderes: Rückwärtsarbeiten, den letzten Schritt zuerst umkehren, Probe. Ihr Fehlerbild ist die falsche Reihenfolge beim Umkehren.
- **Neue Idee (Bauplan b, Fehlvorstellung aufdecken; Typ `rueckwaerts`, Form `umkehren`):** „Bei einem Losverkauf gehen von den Einnahmen zuerst 60 € für die Preise ab. Den Rest teilen 5 Gruppen gleich auf. Ein Kind will die Einnahmen rückwärts finden. Es beginnt mit dem Betrag einer Gruppe, rechnet zuerst plus 60 € und danach mal 5 und erhält 370 €. Wie viel Euro wurden wirklich eingenommen?“ Den Betrag je Gruppe nennt der Text nicht. Man muss den falschen Weg des Kindes zurückgehen und dann richtig rückwärts rechnen, oder sehen, dass das Kind die 60 € fünfmal statt einmal gezählt hat. Das geübte Rückwärts-Format lässt sich deshalb nicht direkt anwenden (kein Schema).
- **Lösung:** 370 : 5 = 74, 74 − 60 = 14 € je Gruppe. Richtig rückwärts: 14 · 5 = 70, dann 70 + 60 = **130 €**. Probe: 130 − 60 = 70, 70 : 5 = 14. Zweiter Weg: 370 − 4 · 60 = 130.
- **Fehlbilder:** 370 (dem Kind geglaubt), 14 (nur den Betrag je Gruppe bestimmt), 70 (die 60 € nicht wieder dazugezählt), 310 (nur einmal 60 € abgezogen).
- **Geschwister:** 052 (Wirkung doppelt so vieler Kinder), 053 (Kosten vergleichen mit dem Verteilungsgesetz), 054 (zwei Vorwärts-Reihenfolgen, Auswahl), 055 (Gleichung wählen). 054 hat denselben algebraischen Kern (Reihenfolge von Plus und Mal), geht ihn aber vorwärts und als Urteil an; hier wird ein falscher Rückweg nachvollzogen und berichtigt.

### VT1B-027 (gleichungen.bruch, ueber_kreuz) – B

- **Alter Mangel:** Die Aussage betraf alle Gleichungen (x + a)/(x + b) = (x + c)/(x + d) mit vier Parametern und Nebenbedingungen. Das ist für Klasse 8 zu abstrakt; der Blindlöser fand die Antwort nur durch Ausschluss.
- **Neue Idee (Fehler-Detektiv an einer konkreten Gleichung; Antwortform Lücken statt Auswahl):** „Jan löst die Gleichung 6/(x − 2) = 4/(x + 1).“ In Zeile 2 nimmt Jan jeden Zähler mit seinem eigenen Nenner mal. Das ist genau der Fehler, den die Karte nennt. Gefragt sind die Fehlerzeile und die richtige Lösung. Die Antwortform wechselt von Auswahl zu Lücken, weil ein Fehler-Detektiv in 1b nur als Lücken oder als Auswahl mit mindestens 4 Zeilen und Begründung je Möglichkeit erlaubt ist, und weil Tests in 1b laut README Zahl oder Lücken sein sollen. Die alte Auswahl-Aufgabe hatte ihren Platz fest gesetzt (`pos=0`), also verschiebt sich die Lage bei keiner anderen Auswahl-Aufgabe.
- **Lösung:** Richtig über Kreuz: 6 · (x + 1) = 4 · (x − 2), also 6x + 6 = 4x − 8, 2x = −14 und **x = −7**. Die −7 ist erlaubt (D = ℚ \ {−1; 2}). Probe: 6/(−9) = −2/3 = 4/(−6). Erster Fehler in **Zeile 2**; Zeile 3 und 4 sind richtig gerechnete Folgen. Jans Zahl 8 besteht die Probe nicht (6/6 = 1, 4/9 < 1).
- **Fehlbilder:** Zeile 3 oder 4 (Folgezeile für den Fehler gehalten); x = 8 (Jans Gleichung übernommen), 7 (beim Umstellen das Minus verloren), −1 (die 6 mit falschem Vorzeichen nach rechts gebracht).
- **Geschwister:** 028 (Parameter für „keine Lösung“), 029 (Kehrwert oder über Kreuz), 030 (Zählerverhältnis rückwärts), 031 (wann darf man direkt über Kreuz). Einen Fehler-Detektiv gab es in dieser Etappe noch nicht.

### VT1B-032 (gleichungen.bruch, scheinloesung) – B

- **Alter Mangel:** (x² + 4x)/(x² − 4x) = k mit Parameter k. Man musste kürzen, sehen, dass dabei die 0 als Kandidat frei wird, und zwei Ausnahmewerte für k finden. Das war zu schwer.
- **Neue Idee (Typ `transfer`):** Zwei fast gleiche Gleichungen, A: x/(x − 5) = 5/(x − 5) + 2 und B: x/(x − 5) = 3/(x − 5) + 2. Beide rechnet man gleich; erst der Vergleich der errechneten Zahl mit D entscheidet, ob sie eine Lösung oder eine Scheinlösung ist. Gefragt: Wie viele Lösungen hat A, und welche Zahl löst B? Der Text schreibt das Verfahren nicht vor.
- **Lösung:** Verboten ist x = 5. A: x = 5 + 2(x − 5) = 2x − 5, also x = 5. Die 5 ist eine Scheinlösung, A hat also **0** Lösungen (L = { }). B: x = 3 + 2(x − 5) = 2x − 7, also **x = 7**; die 7 liegt in D. Probe: 7/2 = 3,5 = 3/2 + 2.
- **Fehlbilder:** A: 1 (die 5 als Lösung gezählt). B: 5 (die 2 nicht mit (x − 5) malgenommen), −13 (2 · (x − 5) als 2x + 10 ausmultipliziert), −7 (beim Umstellen das Vorzeichen verloren).
- **Geschwister:** 033 (c so wählen, dass 4 eine Scheinlösung wird), 034 (bei welchem Schritt keine Scheinlösung entstehen kann), 035 (Probe am falschen Ort, Fehler-Detektiv), 036 (welche Bedingung zur Gleichung ohne Brüche gehört). Neu ist hier der Vergleich zweier Gleichungen mit gleichem Rechenweg. Wie 035 fragt die Aufgabe nach der Zahl der Lösungen, aber mit einem anderen Zugang.

### VT1B-037 (gleichungen.bruch, verhaeltnis) – B

- **Alter Mangel:** Gefragt war eine Mischung aus zwei Mischungen (1 : 1 und 1 : 3 ergibt 1 : 2). Das braucht Anteile und eine Gleichung mit Brüchen. Die Karte lehrt nur einfache Verhältnisgleichungen wie x : 6 = 10 : 4.
- **Neue Idee (Typ `transfer`):** „Für einen Teig sollen Mehl und Zucker im Verhältnis 5 : 2 stehen. In der Schüssel sind schon 400 g Mehl und 100 g Zucker. Wie viel Gramm Zucker muss man noch dazugeben?“ Es ist eine einfache Verhältnisgleichung mit Außen- und Innengliedern. Verstehen muss man, dass das Verhältnis für die ganze Menge im Teig gilt und nicht für die Menge, die noch fehlt.
- **Lösung:** 5 : 2 = 400 : z, also 5 · z = 2 · 400 = 800 und z = 160 g Zucker insgesamt. Es fehlen 160 − 100 = **60 g**. Probe: 400 · 2 = 800 = 160 · 5.
- **Fehlbilder:** 160 (die 100 g nicht abgezogen), 900 (Glieder vertauscht: 400 · 5 : 2 − 100), 250 (vom Zucker aus gerechnet und die passende Menge Mehl genannt).
- **Geschwister:** 038 (Alter oder Rezept: additiv oder multiplikativ), 039 (Saftanteil halbieren: Verhältnis und Anteil), 040 (zu beiden Zahlen 10 addieren), 041 (Verhältnis als Prozent). 039 lässt ebenfalls etwas dazugeben, fragt aber nach dem neuen Verhältnis bei halbiertem Anteil. Hier wird eine Verhältnisgleichung mit vorhandener Menge gelöst.

### VT2-098 (zahlen.natuerlich, strahl_eintragen) – B

- **Alter Mangel:** Gefragt war, wie viele Zahlen bei zwei Teilungen (60 und 80 Abschnitte) auf beiden Strichen liegen. Das läuft auf das kleinste gemeinsame Vielfache von 200 und 150 hinaus und ist kein Stoff der Klasse 5 an dieser Stelle.
- **Neue Idee (Typ `transfer`):** „Auf einem Zahlenstrahl haben alle Striche den gleichen Abstand. An einem Strich steht 340, an einem Strich weiter rechts steht 400. Zwischen diesen beiden Strichen liegen genau 2 weitere Striche. Wie viele Abschnitte rechts vom Strich mit 400 liegt die Zahl 520?“ Den Abschnittswert muss man erst erschließen und dabei Abschnitte zählen, nicht Striche (das ist das Fehlerbild der Karte). Danach wird mit (Zahl − Anfang) : Abschnittswert eingetragen, wobei der Bezugsstrich nicht der Anfang des Strahls ist. Wörter: „Abschnitt“ und „Strich“ stehen in den Karten `strahl_ablesen` und `strahl_eintragen`.
- **Lösung:** 2 Striche dazwischen ergeben 3 Abschnitte. (400 − 340) : 3 = 20. Dann (520 − 400) : 20 = **6**. Probe: 400 + 6 · 20 = 520.
- **Fehlbilder:** 4 (die 2 Striche als 2 Abschnitte gezählt, Abschnitt 30), 8 (alle 4 Striche als Abschnitte gezählt, Abschnitt 15), 9 (vom Strich mit 340 aus gezählt), 26 (von 0 aus gezählt).
- **Geschwister:** 095 (zwei Strahlen, Maßstab umgekehrt), 096 (Verdoppeln bei Anfang 300), 097 (Lena zählt Striche statt Abstände: Urteil über eine falsche Regel), 099 (falsch beschrifteter Strahl). 097 berührt dieselbe Fehlvorstellung, aber als Urteil über eine fremde Regel. Hier muss man selbst richtig zählen und dann eintragen.

### VT2-038 (terme.umformen, minusklammer) – B

- **Alter Mangel:** „Wie viele verschiedene Werte kann 20 − (a − b) annehmen …“ ist eine Zählaufgabe mit 38 Werten. Sie prüft das Zählen von Differenzen statt der Minusklammer und war für einen Abschlusstest zu hart.
- **Neue Idee (Typ `transfer`, Lücken):** „Für a und b darf man jede ganze Zahl von 1 bis 20 einsetzen, auch zweimal dieselbe. Welches ist der größte Wert, und welches der kleinste Wert, den der Term 20 − (a − b) annehmen kann?“ Wer die Klammer richtig auflöst (20 − a + b), sieht sofort, dass b mit Plus wirkt und a mit Minus. Wer nur das erste Vorzeichen wechselt (20 − a − b), wählt beide Zahlen in dieselbe Richtung und kommt auf andere Werte. Durchprobieren ist nicht nötig.
- **Lösung:** 20 − (a − b) = 20 − a + b. Größter Wert bei a = 1, b = 20: **39**. Kleinster Wert bei a = 20, b = 1: **1**. Probe: 20 − (1 − 20) = 20 + 19 = 39 und 20 − (20 − 1) = 20 − 19 = 1.
- **Fehlbilder:** größter Wert 20 (a und b beide klein), 18 (als 20 − a − b aufgelöst, beide klein); kleinster Wert −20 (als 20 − a − b aufgelöst, beide groß), 0 („von 20 genau 20 abziehen“).
- **Geschwister:** 034 (Tims falsche Regel rückwärts), 035 (Fehler-Detektiv), 036 (Pfand im Sachzusammenhang), 037 (Muster immer neuer Minusklammern). Neu ist, aus dem aufgelösten Term abzulesen, in welche Richtung jede Variable den Wert verändert.

## Gegenrechnung und Prüfungen

- `vtest-1a/gegenrechnung.py`: 031 rechnet 25 · 37 · 4 · 48 von links aus und prüft dagegen (25 · 4) · 1 776. 051 probiert alle Einnahmen durch, bis der falsche Rückweg des Kindes 370 ergibt (genau eine Lösung, Betrag je Gruppe 14). Ergebnis: 195 Sollantworten, **0 Abweichungen**.
- `vtest-1b/gegenrechnung.py`: Für 027 kommt ein neuer Schlüssel dazu: Die Lösungsmenge jeder Zeile wird auf einem Bruch-Raster mit der Ausgangsgleichung verglichen (erste abweichende Zeile 2, Lösung −7). Bei 032 und 037 sind die alten Schlüssel ersetzt: Für 032 werden die Lösungsmengen von A und B auf dem Raster mit Nennerprüfung bestimmt, für 037 wird der Zucker in Gramm durchprobiert. Ergebnis: 211 Aufgaben, davon 137 zusätzlich ganz neu (vorher 136), **0 Abweichungen**.
- `vtest-2/gegenrechnung.py`: 038 setzt alle 400 Paare (a, b) ein. 098 baut den Strahl Strich für Strich auf und sucht dabei den Abstand, bei dem zwischen 340 und 400 genau 2 Striche liegen. Ergebnis: 113 Aufgaben, **0 Abweichungen**.
- `bauen.py` in vtest-1a, vtest-1b und vtest-2: jeweils „OK“. In 1b meldet `tools/vorrat_pruefen.py` 0 Meldungen; die Fehlbild-Texte nennen dazu Rechnungen, die genau die falsche Zahl ergeben.
- `python3 -I tools/vtest_pruefen.py --runde 1a | 1b | 2`: jeweils „OK – keine Fehler“. Die Hinweise sind dieselben wie vorher.
- `pruefen-aufgabentexte.py`: vtest-1a und vtest-2 „OK“, `vtest-1b/gleichungen.bruch.json` 0 auffällig. Im Ordner vtest-1b gibt es 5 ältere R2-Treffer (benannte Darstellungen, u. a. „Koordinatensystem“) in anderen Einheiten (VT1B-003, 010 und 088 ff.). Sie bestehen schon auf `lernen-app` und gehören nicht zu diesem Auftrag.
- Die JSON-Dateien unterscheiden sich vom Stand `lernen-app` nur in den sieben Kennungen (maschinell verglichen). Mitgeschrieben wurden die erzeugten Begleitdateien: `vtest-1a/bestandsvergleich.md`, `vtest-1b/README.md` und `vtest-1b/sonderfaelle.md`. Von Hand angepasst wurden `vtest-1a/README.md` (Baupläne vorteil/sach), `vtest-1b/readme_vorlage.md` (027 ist keine Parameter-Aufgabe mehr) und `vtest-2/ideen.py` (Ideen 38 und 98).

## Offen

1. **Blindlösung (Vorgabe D20) steht noch aus.** Die sieben neuen Texte hat noch kein zweiter Leser ohne Lösung gesehen.
2. **„Test ist die anspruchsvollste Aufgabe“:** Bei ueber_kreuz (030, p und q) und scheinloesung (033, Parameter c) bleiben Sicherungs- bzw. Korrektur-Aufgaben abstrakter als der neue Test. Sie lagen außerhalb dieses Auftrags. Wenn der Blindlöser sie ebenso streng beurteilt, sind sie die nächsten Kandidaten.
3. **Nähe unter Geschwistern** (verschiedene Zugänge, aber gleicher Kern): 031 und 032 (Umordnen bei mal), 051 und 054 (Reihenfolge von Plus und Mal), 098 und 097 (Striche statt Abschnitte), 037 und 039 (etwas dazugeben). Die Gegenprüfung soll entscheiden, ob das reicht.
4. **SQL-Pakete** für die sieben Kennungen sind nicht gebaut (laut Auftrag).
