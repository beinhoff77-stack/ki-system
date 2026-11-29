# Korrektur nach der Gegenprüfung, Urteil 1233, Runde VT1A

Stand 29.11.2026. Der Zweig enthält `origin/lernen-app` (gemergt). Der Maßstab ist neu (Entscheidung des Nutzers, sinngemäß in der README):
- Einsetzen, Probieren oder ein eigenes Beispiel machen eine Aufgabe nicht zu Schema.
- Gleichartige Aufgaben sind erlaubt; verboten ist nur die wörtliche oder zahlengleiche Wiederholung.

Die lange Schema-Liste der Gegenprüfung habe ich deshalb nicht umgesetzt. Behoben sind die konkreten Fehler und die Ablenker.

Prüfläufe:
- `bauen.py`: OK
- `gegenrechnung.py`: 55 Sollantworten, 0 Abweichungen
- `tools/vorrat_pruefen.py`: 0 Meldungen
- `tools/vtest_pruefen.py --runde 1a`: OK – keine Fehler

Hinweise des Werkzeugs: Regel fehlt bei `ueberschlag`; Regel von 053 weicht von der Lernkarte ab; Auswahl der Lernziele und Rhythmus.

## Kennungen

Weil Tests getauscht wurden, sind in vier Lernzielen Kennungen weitergerückt:

| Lernziel | neu | früher |
|---|---|---|
| schreibweise | Test 001 = Potenz gegen Basis · Hochzahl | 004 |
| schreibweise | 004 = 2²⁰ | Test 001 |
| sach (Potenzen) | Test 016 = Schale A/B | 020 |
| sach (Potenzen) | 019 = Faktoren 2 | Test 016 |
| sach (Potenzen) | 020 = Netzwerk | 019 |
| termaufbau | Test 026 = Aussagen über Terme | 030 |
| termaufbau | 029 = Rabatt-Term | Test 026 |
| termaufbau | 030 = Benennungsregel | 029 |
| umkehraufgabe_mal | Test 041 = Lösung gegen b | 045 |
| umkehraufgabe_mal | 044 = Teiler | Test 041 |
| umkehraufgabe_mal | 045 = a verdreifacht | 044 |

Die Lage der richtigen Antwort ist neu ausgelost (Saat 13), weil sich die Reihenfolge der Auswahl-Aufgaben geändert hat.

## Befund → geschlossen wie

| Befund (Urteil 1233) | geschlossen wie |
|---|---|
| 022 nicht eindeutig | Ein drittes Beispiel hat zwei Klammerpaare: „(2 + 3) · (4 + 1) ergibt 15“. Damit passt nur „alle Klammern weglassen“; „nur das erste Paar“ gäbe 17. Gefragt ist weiter der Unterschied zum richtigen Ergebnis (3). |
| 049 falsche richtige Aussage | Die Frage bezieht sich jetzt auf ein festgelegtes Vorgehen: Alle zweistelligen Zahlen werden auf Zehner aufgerundet. „Bei welcher Frage zeigt dieser aufgerundete Überschlag nicht, dass es reicht?“ – 30 · 20 = 600 > 500. Die als richtig gewertete Aussage ist jetzt wahr. Der Lösungsweg nennt, dass es trotzdem reicht (26 · 20 − 26). |
| 042 Grundmenge | „positive ganze Zahl □“ und „Lösung x, die ebenfalls eine positive ganze Zahl ist“. |
| 002 Grundmenge | „beliebige natürliche Hochzahl“. |
| 034 Bestandsnähe | Nach dem Nachtrag zum Maßstab nicht ersetzt, sondern umformuliert: neuer Text, neue Zahlen (845 − 367 + 155), neue Fehlbilder. |
| Test 001 ausrechenbar | Getauscht: Test ist jetzt die anspruchsvollere Aufgabe (Lea: Potenz gegen Basis · Hochzahl); 2²⁰ ist Sicherung 004. |
| 015 vorgedruckte Beispiele | Gegenbeispiel-Aufgabe ohne vorgedruckte Beispiele. Lenas Satz ist auf „endet auf genau n Nullen“ geschärft. Richtig ist: „Das stimmt nicht immer: Endet □ selbst auf 0, endet die Zahl auf mehr als n Nullen.“ |
| 045 Teilklauseln | (jetzt Test 041) Alle Ablenker sind ganz falsch: „bei a = 1 kleiner, sonst größer“, „bei jedem a größer“, „bei jedem a gleich groß“. |
| Test 026 < 030 | Getauscht: Test ist jetzt 026 (Aussagen über alle Terme). |
| Test 041 < 045 | Getauscht: Test ist jetzt 041 (Lösung gegen b). |
| Test 016 < 017/020 | Getauscht: Test ist jetzt 016 (linear gegen Verdoppeln, langfristig). |
| 036 | Neu als Urteil am Rechteckbild (Zeichnung im Text beschrieben): zu klein, weil die Teilrechtecke 300 mal 7 und 68 mal 40 fehlen. Ablenker: richtig, zu groß, nicht entscheidbar. Keine ausgerechneten Werte. |
| Regelverweis 046–050 | Kein Katalogeintrag trägt das Überschlagen; die Lernkarte nennt `id.zahlen.buendeln` (Stellenwert), das passt nicht. Vorschlag für den Katalog: einen Eintrag „Überschlag (runden, dann rechnen)“ anlegen. Den Katalog habe ich nicht geändert. |
| Regelverweis 053 | Die Lernkarte nennt `rr.gegenrechnung`. Die Aufgabe braucht das Verteilungsgesetz, darum bleibt `rr.ausmultiplizieren`; das Werkzeug meldet einen Hinweis, keinen Fehler. |

## Durchsicht aller 38 Auswahl-Aufgaben (Punkt 3 des Maßstabs)

Geprüft auf fünf Punkte: richtiges Urteil am Anfang, richtiges Teilurteil, wahre Teilklausel, wahres Einzelbeispiel als Begründung, austauschbare Ablenker.

| Aufgabe | Befund | geändert |
|---|---|---|
| 008 | „ein Rechteck 30 × 7“ war ein richtiges Teilurteil | jetzt „zwei Quadrate mit je 7 cm“ |
| 012 | Bereichsoptionen enthalten immer eine wahre Grenze | als Zahlaufgabe gebaut: größte Hochzahl n mit „jede achtstellige Zahl ist mindestens 10ⁿ“ → 7 |
| 016 | „B überholt A, aber …“ (wahrer erster Teil), „A fängt mit mehr an“ (wahre Begründung) | ersetzt |
| 027 (Schema) | „Genau ② …“ usw. enthielten richtige Teile | als Zahlaufgabe „Wie viele Terme passen?“ (2) |
| 029 | Begründungen waren wahre Teilklauseln | Optionen ohne Begründung |
| 032 | Begründungen waren wahre Teilklauseln | Optionen ohne Begründung |
| 038 (Schema) | zwei Ablenker mit richtigem ersten oder zweiten Teil | als Wahl der Rechnung zum genannten Bezahlweg |
| 040 | „der breitere Teil wird dreimal so groß“ war ein wahrer Teil | jetzt „Er bleibt gleich.“ |
| 046 | „Der Überschlag hat 7 Stellen“ war wahr | jetzt falsche Begründung („hat immer genauso viele Stellen“) |
| 048 (Schema) | „Tausender einfacher zu rechnen“ und „beide auf volle Stellen gerundet“ waren wahr | ersetzt |
| 050 | „Die 9 wurde aufgerundet“ und „einmal ab-, einmal aufgerundet“ waren wahr | ersetzt |
| 053 | „Mia zahlt 16 € mehr“ begann mit dem richtigen Urteil | jetzt „Mia und Tom zahlen gleich viel.“ |
| 054 | „doppelt so groß“ enthielt „Mia größer“ | jetzt „Toms Ergebnis ist um 6 größer“ |
| übrige 25 | ohne Befund | – |

## Schema je Lernziel (Maßstab A, eine je Lernziel, nie im Test)

| Lernziel | Schema-Aufgabe |
|---|---|
| schreibweise | 005 |
| quadrat | 009 |
| zehner | 014 |
| sach (Potenzen) | 018 |
| klammern | 023 |
| termaufbau | 027 |
| vorteil | 033 |
| verteilen | 038 |
| umkehraufgabe_mal | 043 |
| ueberschlag | 048 |
| sach (Rechengesetze) | 055 |
