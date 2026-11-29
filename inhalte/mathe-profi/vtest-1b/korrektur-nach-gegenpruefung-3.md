# Korrektur nach der Gegenprüfung (Urteil 1237) – Einheit 20 `gleichungen.bruch`

Der Maßstab A gilt weiter (siehe `korrektur-nach-gegenpruefung-2.md`). Neu klargestellt ist: Ein nachgebautes Bestandsformat ist erlaubt, zählt aber als die eine Schema-Aufgabe des Lernziels. Laut Urteil bestätigt und darum nicht berührt: 022, 025, Test 027, Test 032, 037, 038. Die anderen Einheiten und der Vorrat sind byte-gleich, die Etiketten der übrigen Aufgaben unverändert.

| Befund | geschlossen wie |
|---|---|
| 024: Die Zahl der ausgeschlossenen Werte hing von der selbst aufgestellten Gleichung ab | Die Gleichung 36/x = 24/(x − 3) steht jetzt im Text; gefragt sind deren Definitionsmenge, der sinnvolle Bereich und die Breite. |
| 029: Der als falsch gewertete Ablenker beschrieb Beas Rechnung zutreffend | Der Ablenker lautet jetzt „Beide Wege führen auf verschiedene Lösungen, denn eine Gleichung und ihre Kehrwert-Gleichung haben nie dieselben Lösungen.“ Begründung und Folgerung sind falsch. |
| 036: 5x + 2 = c stand in jeder Möglichkeit | Die Gleichung 5x + 2 = c steht jetzt im Fragetext. Die Möglichkeiten nennen nur noch die Ergänzung: Bedingung x ≠ −2 und x ≠ 0 / −2 und 0 als zusätzliche Lösungen / Bedingung nur bei positivem c / nichts, nur für die Probe. |
| 040: Teile des 1-km/h-Ablenkers waren wahr | 040 ist ersetzt, siehe die nächste Zeile; der Ablenker entfällt damit. |
| Schema doppelt in verhaeltnis (040, 041) | 040 ist neu: a : b = 3 : 5, zu beiden wird 10 addiert. Ist (a + 10)/(b + 10) größer, gleich oder kleiner als 3/5, oder hängt das von a und b ab? Richtig ist „größer“, mit Begründung. Keine Routine; Schema bleibt nur 041. |
| Schema doppelt in definitionsmenge (023, 026) | 026 ist neu: rückwärts von der Wirkung einer Umformung. Ben multipliziert 5/(x + 4) = 2/(x − 1) mit (x + p), danach schließt D nur noch 1 aus; gesucht ist p, dazu die Zahl der ausgeschlossenen Werte beim Malnehmen mit (x − 1). Lösung [4; 1]. Schema bleibt nur 023 (direkte Nennernullstelle). |
| Schema doppelt in scheinloesung (033, 034) | 034 ist neu: Bei welchem Schritt kann keine Scheinlösung entstehen? Malnehmen mit dem Hauptnenner / Kürzen durch einen Term mit x / Malnehmen mit einem Nenner, der nur eine Zahl ausschließt / Addieren derselben Zahl. Richtig ist das Addieren. Schema bleibt nur 033 (Parameter für einen vorgegebenen verbotenen Kandidaten, Bestandsformat). |
| Alle Auswahl-Aufgaben eng durchgesehen | 025, 027, 029, 031, 034, 036 und 040 sind geprüft. Kein Ablenker enthält eine für sich wahre Begründung, eine wahre Teilbeobachtung oder ein richtiges Teilergebnis. Im neuen 040 habe ich deshalb zwei Begründungen umformuliert: „Nenner größer als Zähler“ war wahr, jetzt steht dort „b wächst stärker“; „man kennt nur ihr Verhältnis“ war wahr, jetzt steht dort „große Zahlen machen den Bruch kleiner“. Keine zwei Möglichkeiten sind gleichwertig. In 036 teilen nicht alle Möglichkeiten denselben richtigen Teil. |

## Neu oder geändert

- Neu: 026, 034, 040.
- Geändert: 024, 029, 036.

## Die eine Schema-Aufgabe je Lernziel

| Lernziel | Schema |
|---|---|
| definitionsmenge | 023 |
| ueber_kreuz | 031 |
| scheinloesung | 033 |
| verhaeltnis | 041 |

## Etiketten

Etiketten der neuen Aufgaben, ehrlich innerhalb der jetzigen Werkzeugregel:

| Aufgabe | typ | form |
|---|---|---|
| 026 | umkehr | – |
| 034 | mehrschritt | verfahren_waehlen |
| 040 | begruenden | – |

Für die geplante Werkzeugänderung (B6 in `korrektur-nach-vorpruefung-w1-3.md`) bekommen das Schema-Kennzeichen jetzt 023, 031, 033 und 041; 034 braucht es nicht mehr.

## Prüfläufe

- `bauen.py` endet mit OK.
- `gegenrechnung.py` meldet 0 Abweichungen.
- `tools/vtest_pruefen.py --runde 1b` meldet „OK – keine Fehler“.
