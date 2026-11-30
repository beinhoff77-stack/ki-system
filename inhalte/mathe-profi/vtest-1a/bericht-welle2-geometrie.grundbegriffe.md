# Welle 2, Kind 1 (Klasse 5): geometrie.grundbegriffe – Themenbericht

Stand 30.11.2026. Nichts ist eingespielt. 20 Aufgaben `VT1A-086` bis `VT1A-105` in `geometrie.grundbegriffe.json` (Quelltext `th_geometrie_grundbegriffe.py`). Lehrplan `M5 2`.

## Auswahl der Lernziele

7 Pflicht-Lernziele, also ⌈7/2⌉ = 4. Das Thema steht nicht in `vtest-1/auswahl.json`. Gewählt: Muster `RVRVRVV`.

| Nr. | Lernziel | gewählt | Begründung |
|---|---|---|---|
| 1 | koordinaten | nein | Ablesen und Eintragen; die Reihenfolge x vor y prüft `strecken` mit. |
| 2 | strecken | ja | „Liegt die 0 dazwischen, addieren, sonst abziehen“: beide Hälften der Regel, Teilpunkte, zwei Lagen. |
| 3 | lagebeziehungen | nein | Abstand als Lot wird in `kreis_lage` gebraucht (Abstand zum Mittelpunkt). |
| 4 | kreis_lage | ja | Abstand gegen Radius, auch rückwärts (vom Namen zum Abstand), zwei Kreise. |
| 5 | winkelarten | nein | Einordnen nach Grenzen; eine Aufgabe dazu steht in `verstehen` (Winkel halbieren). |
| 6 | vierecke | ja | Nachbar- gegen Gegenseiten, Quadrat ist Raute und Rechteck, genauester Name. |
| 7 | verstehen | ja | Gegenbeispiel muss die Voraussetzung erfüllen; Beispiele beweisen nicht. |

Mit `lagebeziehungen` statt `strecken` stünden `lagebeziehungen`, `kreis_lage` nebeneinander und davor zwei R (`koordinaten`, `strecken`): verboten.

## Darstellung der Figuren

Keine Grafik. Jede Figur ist in Worten beschrieben (Radien, Abstände, Seitenlängen mit Namen wie [AB]) oder über Koordinaten (das Koordinatensystem führt die Etappe `koordinaten` ein). So muss keine neue Darstellungsart her. Die Bestandsformate `koordinaten` und `figur` hätte `bauen.py` derzeit gar nicht angenommen (dort ist nur `tabelle` zugelassen); ich habe das nicht erweitert, weil keine Aufgabe ein Bild braucht.

## Wortlisten (Vorgabe 1)

| Lernziel | neu in der Etappe | aus früheren Etappen | Erklärung in der Aufgabe (Regel 1) |
|---|---|---|---|
| strecken | Strecke [AB], Einheit (Kästchen), „auf gleicher Höhe“, 0 dazwischen → addieren, sonst abziehen | Koordinatensystem, x-Achse, y-Achse, Ursprung, P(3 \| −2), erste Zahl x (rechts/links), zweite Zahl y (oben/unten), verschieben | 086: „erste Zahl (x)“ statt „x-Koordinate“ (das Wort steht nur im Merke) |
| kreis_lage | Radius r, Mittelpunkt M, Abstand d, Tangente, Sekante, Passante, zwei Kreise „berühren sich“ / „getrennt“ | + parallel, senkrecht, Lot, Abstand = Länge des Lots | keine nötig („Durchmesser“, im Bestand benutzt, kommt nicht vor) |
| vierecke | Raute, Quadrat, rechter Winkel, genauester Name (Tabelle im Bild: Rechteck, Parallelogramm, Trapez, Drachen; laut Blindleser nicht als Erklärung lesbar, darum nicht mehr benutzt) | + Winkel, Schenkel, °, spitz, recht, stumpf, gestreckt, überstumpf | 096: „Zur Erinnerung: Ein Rechteck ist ein Viereck mit 4 rechten Winkeln.“ (nur das Wort). Drachen, Parallelogramm, Trapez, Gegenseiten kommen nicht mehr vor. |
| verstehen | Aussage, Gegenbeispiel, Skizze | alle oben | keine nötig („halbieren“ ist Alltagswort) |

## Tabelle je Aufgabe (Vorgabe 19)

| Kennung | Lernziel | Rolle | Schema | 1–17 | Blindlösung | offene Zweifel |
|---|---|---|---|---|---|---|
| VT1A-086 | strecken | Test (St. 3) | nein | ok | bestanden; danach nur die Regel-Kennung geändert (Urteil 1273), Text unverändert | – |
| VT1A-087 | strecken | Korrektur (St. 2) | nein | ok | bestanden; danach nur die Regel-Kennung geändert (Urteil 1273), Text unverändert | – |
| VT1A-088 | strecken | Korrektur (St. 2) | nein | 1: „geradeaus“ statt „senkrecht“ (kommt erst in `lagebeziehungen`) | bestanden, danach geändert: Erklärsatz zur senkrechten Strecke (zweite Zahl y) ergänzt; danach nur die Regel-Kennung geändert (Urteil 1273), Text unverändert | – |
| VT1A-089 | strecken | Sicherung (St. 2) | ja | 17: die eine Schema-Aufgabe | bestanden; danach nur die Regel-Kennung geändert (Urteil 1273), Text unverändert | – |
| VT1A-090 | strecken | Sicherung (St. 3) | nein | 10: Den Ablenker „Bei (2 \| 4), weil man nach rechts zählt“ (richtiges Teilurteil) beim eigenen Durchlesen ersetzt durch „Bei (5 \| 4) oder bei (−5 \| 4)“ | bestanden; danach nur die Regel-Kennung geändert (Urteil 1273), Text unverändert | – |
| VT1A-091 | kreis_lage | Test (St. 3) | nein | 10: „Immer eine Sekante“ trifft einen der beiden Fälle; das „immer“ macht die Option falsch | geändert nach Blindlesung 2 (Antwortverrat/Passung), Blindlösung ausstehend: eigene Prüfung: einziges „weil“ eines Ablenkers entfernt („Wieder eine Tangente, genau wie g“) | Wie bei VT1A-061: Ablenker, die einen Fall nennen; für eine Aufgabe mit mehreren Antworten halte ich das für zulässig. |
| VT1A-092 | kreis_lage | Korrektur (St. 2) | nein | ok | bestanden, danach geändert: Frage auf „alle möglichen Abstände“ gestellt; teilrichtiger Ablenker „Genau 12 cm“ ersetzt | – |
| VT1A-093 | kreis_lage | Korrektur (St. 2) | nein | ok | bestanden | Fehlbild 2 („überlappen“) nennt einen Fall, den die Karte in dieser Etappe nicht benennt (nur „berühren“ und „getrennt“). |
| VT1A-094 | kreis_lage | Sicherung (St. 2) | ja | 17: die eine Schema-Aufgabe; Zahlen zweimal geändert, weil `bauen.py`/`vtest_pruefen.py` „dieselben Zahlen“ wie im Bestand meldeten | bestanden | – |
| VT1A-095 | kreis_lage | Sicherung (St. 3) | nein | ok | geändert nach Blindlesung 2 (Antwortverrat/Passung), Blindlösung ausstehend: eigene Prüfung: „weil“-Begründungen der Ablenker umformuliert (Verteilung denn/weil) | – |
| VT1A-096 | vierecke | Test (St. 3) | nein | ok | geändert nach Blindlesung 2 (Antwortverrat/Passung), Blindlösung ausstehend: Test neu als Zahl-Aufgabe: fünf Vierecke mit Angaben, wie viele sind sicher eine Raute (3); positive Frage, kein Erklärsatz, nur Wörter der Karte | Nah an 097 (beide Raute/Quadrat); 096 fragt nach der fehlenden Eigenschaft, 097 nach dem richtigen Namen. |
| VT1A-097 | vierecke | Korrektur (St. 2) | nein | ok | geändert nach Blindlesung 2 (Antwortverrat/Passung), Blindlösung ausstehend: eigene Prüfung: Kartenwort „genauester Name“ stand nur in der richtigen Option, jetzt auch in einem Ablenker | – |
| VT1A-098 | vierecke | Korrektur (St. 2) | nein | ok | bestanden | – |
| VT1A-099 | vierecke | Sicherung (St. 2) | ja | 17: die eine Schema-Aufgabe (Bestandsformat, umformuliert) | bestanden, danach geändert: Ablenker „Parallelogramm“ ersetzt durch „Ein Viereck ohne besonderen Namen“ | – |
| VT1A-100 | vierecke | Sicherung (St. 3) | nein | 1/2: Ablenker „Gegenseiten parallel“ ersetzt durch „Kein rechter Winkel“, weil die Tabelle der Karte „parallel“ bei Raute und Rechteck nicht nennt | bestanden, danach geändert: „Gegenseiten“ und „Nachbarseiten“ entfernt; Optionen nur mit Wörtern der Karte | – |
| VT1A-101 | verstehen | Test (St. 3) | nein | ok | bestanden; danach nur die Regel-Kennung geändert (Urteil 1273), Text unverändert | – |
| VT1A-102 | verstehen | Korrektur (St. 2) | nein | 1: „Quadrat hat zwei Paare paralleler Seiten“ steht nicht in der Tabelle; es ist anschaulich klar | bestanden, danach geändert: ersetzt (Parallelogramm nicht in der Erklärung): Aussage „4 gleich lange Seiten ⇒ rechter Winkel“, Gegenbeispiel Raute | – |
| VT1A-103 | verstehen | Korrektur (St. 2) | nein | ok | geändert nach Blindlesung 2 (Antwortverrat/Passung), Blindlösung ausstehend: eigene Prüfung: richtige Option war deutlich die längste; Ablenker verlängert, richtige Option mit „trifft den Kreis nicht“ | – |
| VT1A-104 | verstehen | Sicherung (St. 2) | ja | 17: die eine Schema-Aufgabe | bestanden; danach nur die Regel-Kennung geändert (Urteil 1273), Text unverändert | – |
| VT1A-105 | verstehen | Sicherung (St. 3) | nein | ok | bestanden; danach nur die Regel-Kennung geändert (Urteil 1273), Text unverändert | – |

Regel-Kennungen (nach Urteil 1273): nur Regeln, die der Katalog `regeln-uebersicht/kennungen.json` für `geometrie.grundbegriffe` führt (`id.geometrie.winkel`, `id.geometrie.abstand`, `id.geometrie.deckungsgleich`). `tools/vtest_pruefen.py` meldet dort, wo die Lernkarte etwas anderes nennt, nur einen HINWEIS. Zuordnung je Aufgabe:

| Kennung | Regel | Begründung |
|---|---|---|
| VT1A-086 bis 090 (strecken) | `id.geometrie.abstand` | Die Länge einer Strecke ist der Abstand ihrer Endpunkte (086 Teilpunkt nach Abständen, 087/088/089 Längen, 090 Punkte mit Abstand 5 auf gleicher Höhe). Die Lernkarte nennt `rr.plusminus`, die Regel steht im Katalog aber nicht bei dieser Einheit. |
| VT1A-091 bis 095 (kreis_lage) | `id.geometrie.abstand` | wie die Lernkarte: Abstand zum Mittelpunkt gegen Radius |
| VT1A-096 bis 100 (vierecke) | `id.geometrie.deckungsgleich` | wie die Lernkarte |
| VT1A-101 | `id.geometrie.abstand` | Abstand 0 zum Mittelpunkt, also Sekante |
| VT1A-102 | `id.geometrie.deckungsgleich` | Vierecke (Raute, rechter Winkel), wie die Lernkarte |
| VT1A-103 | `id.geometrie.abstand` | Abstand der Geraden zum Mittelpunkt gegen Radius |
| VT1A-104 | `id.geometrie.abstand` | Lage zu den Achsen, wie die Lernkarte `koordinaten` (dort `id.geometrie.abstand`) |
| VT1A-105 | `id.geometrie.winkel` | Winkelarten beim Halbieren eines Winkels |

## Blindlösung (Vorgabe 20)

Durchgeführt vom Auftraggeber (zweiter Leser, nur Text, Optionen und Erklärung der Lernkarte). Alle Antworten stimmen mit dem Soll überein. Gemeldete Wörter und Lesarten habe ich nachgebessert (Spalte „Blindlösung“). Geänderte Aufgaben der ganzen Welle 2, die erneut blind gelöst werden sollen: VT1A-061, 064, 070, 079, 081, 088, 091, 092, 096, 097, 099, 100, 102, 110, 111, 124. Geprüft und unverändert gelassen: VT1A-078 und VT1A-084 (eindeutig; bei 078 legt „wie viel Geld Mia am Ende mehr hat“ die Rechnung fest, bei 084 ist der Grenzfall −6 + 6 = 0 im Text als „rechts von 0“ entschieden).

## Prüfläufe

`bauen.py` OK (105 Aufgaben, `vorrat_pruefen` 0 Meldungen, `vtest_pruefen --auswahl auswahl-welle2/auswahl.json` keine Fehler); `gegenrechnung.py` 105 neu gerechnet, 0 Abweichungen; `pruefen-aufgabentexte.py vtest-1a` 0 auffällig. Welle 1 und `zahlen.ganz.json` sind byte-gleich geblieben.
