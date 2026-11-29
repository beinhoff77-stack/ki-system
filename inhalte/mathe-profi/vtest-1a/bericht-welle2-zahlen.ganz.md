# Welle 2, Kind 1 (Klasse 5): zahlen.ganz – Themenbericht

Stand 30.11.2026. Nichts ist eingespielt. 30 Aufgaben `VT1A-056` bis `VT1A-085` in `zahlen.ganz.json` (Quelltext `th_zahlen_ganz.py`).
Verbindlich: `inhalte/plan/aufgaben-vorgaben.md` (Punkte 1–21, mit der neuen Regel 1 aus Commit 6cc207ff).

## Auswahl der Lernziele

11 Pflicht-Lernziele, also ⌈11/2⌉ = 6 Verstehens-Lernziele. Das Thema steht nicht in `vtest-1/auswahl.json`, es gibt also keinen Vorschlag.
Gewählt nach Verstehensgehalt, zugleich ohne zwei R oder drei V nebeneinander (Muster `RVRVRVVRVVR`):

| Nr. | Lernziel | gewählt | Begründung |
|---|---|---|---|
| 1 | deuten | nein | Vorzeichen als „unter null“ lesen; wenig zu begründen. |
| 2 | zahlengerade | ja | Abschnittswert erschließen, die 0 liegt nicht immer in der Mitte. |
| 3 | ordnen | nein | Die Fehlvorstellung „−8 > −3“ prüft `verstehen` mit. Mit `ordnen` statt `zahlengerade` wäre `RR` am Anfang. |
| 4 | betrag | ja | Betrag als Abstand, Gegenzahl, Fallunterscheidung. |
| 5 | schriftlich_plus_minus | nein | Verfahren. |
| 6 | addieren | ja | Was über das Ergebnis entscheidet: Welche Zahl ist weiter von 0 weg? |
| 7 | subtrahieren | ja | Minus heißt plus die Gegenzahl; häufigste Fehlvorstellung (5 − (−3) = 2). |
| 8 | umkehraufgabe | nein | Inhaltlich nah an der Test-Aufgabe von `addieren`. Mit `umkehraufgabe` statt `ketten` gäbe es `RR` bei 9/10 oder eine andere Lücke. |
| 9 | ketten | ja | Klammern auflösen; Zahlen dürfen nur mit ihren Rechenzeichen den Platz wechseln. |
| 10 | verstehen | ja | Gegenbeispiel, Grenzfall „gleich ist nicht kleiner“. |
| 11 | sach | nein | Rechnen in Geschichten; Geschichten kommen schon in `addieren`, `subtrahieren`, `ketten` vor. |

Hinweis zu `tools/vtest_pruefen.py`: Das Werkzeug kennt nur Einheiten, die in `inhalte/mathe-profi/vtest-1/auswahl.json` stehen. Die Datei liegt außerhalb meines Ordners. Darum schreibt `bauen.py` eine Kopie mit dem Eintrag für `zahlen.ganz` nach `auswahl-welle2/auswahl.json` und prüft mit `--auswahl` gegen diese Kopie: **keine Fehler**. Der Aufruf ohne `--auswahl` meldet je Aufgabe „Einheit zahlen.ganz gehört nicht zu Runde 1a“, bis der Eintrag in `vtest-1/auswahl.json` steht (das muss der Auftraggeber machen).

## Wortlisten (Vorgabe 1)

Gelesen: die Erklärung (einstieg, regel, schritte, fehler, woerter) der Etappe und aller früheren Etappen. Das Wort der Karte geht vor: „Betrag“ erst ab der Etappe `betrag`. „Vorzeichen“ führt keine Etappe ein (nur Bestandsaufgaben und das Merke), also benutzt keine Aufgabe das Wort. Ebenso „positiv“: Ich schreibe „rechts von 0“ oder „eine der Zahlen 1, 2, 3, …“. „Ganze Zahl“ erst ab `addieren` (Etappentitel „Ganze Zahlen addieren“).

| Lernziel | neu in der Etappe | aus früheren Etappen | Erklärung in der Aufgabe (Regel 1) |
|---|---|---|---|
| zahlengerade | Zahlengerade, Abschnitt („das Stück zwischen zwei Strichen; alle sind gleich lang“), Strich, ein Abschnitt ist … wert, Zweierschritte | negative Zahl, Minus, unter null, Thermometer, −3 °C | keine nötig |
| betrag | Betrag (Abstand zur 0, ohne Minus), \|−7\|, Gegenzahl (gleich weit weg, andere Seite), Schritte bis 0 | + ordnen: kleiner (weiter links), „<“ | 061: „wenn jeder Schritt 1 lang ist“ (Länge eines Schritts, keine Regel) |
| addieren | addieren, plus = nach rechts, plus eine negative Zahl = nach links, Schulden, (−7) + 4, „weiter weg von 0“ | + schriftlich: Übertrag, Überschlag; Betrag, Gegenzahl | 067: „Schulden schreibt man mit Minus.“ (steht als Regel in `deuten`, zur Erinnerung) |
| subtrahieren | subtrahieren, minus eine Zahl = plus die Gegenzahl, 5 − (−3), erlassen | alle oben | keine nötig |
| ketten | Rechenkette, Klammer auflösen, Plus-Zahlen und Minus-Zahlen sammeln | + umkehraufgabe: Gleichung, x, Umkehraufgabe, Probe | keine nötig („gestrichen“, „Minuspunkte“ sind Alltagswörter) |
| verstehen | Aussage, Gegenbeispiel, „stimmt immer“, ein Beispiel beweist nicht | alle oben | keine nötig |

Keine Aufgabe benutzt Buchstaben für Zahlen (der Bestand von `verstehen` arbeitet mit a und b, ohne dass die Karte sie einführt).

## Tabelle je Aufgabe (Vorgabe 19)

„1–17“ = Punkte 1 bis 17 der Vorgaben einzeln geprüft; vermerkt ist nur, was nicht glatt war. Die Werkzeuge decken 7 (Zahlenbereich, teilweise), 10 (Bauart), 12 (Fehlbild-Rechnung), 13 (Ergebnis im Text ab 10), 16 (Bauart höchstens zweimal, neu in `bauen.py`) und 17 (Schema) ab; den Rest habe ich von Hand gelesen.

| Kennung | Lernziel | Rolle | Schema | 1–17 | Blindlösung | offene Zweifel |
|---|---|---|---|---|---|---|
| VT1A-056 | zahlengerade | Test (St. 3) | nein | ok | nicht durchgeführt, siehe unten | „Die Striche werden von links gezählt“: Dass der linke Endstrich der 1. Strich ist, steht nicht da; es geht aber ohne ihn, weil nur Abstände zwischen Strich-Nummern zählen. |
| VT1A-057 | zahlengerade | Korrektur (St. 2) | nein | 13: Das Ergebnis −4 kommt nicht im Text vor | nicht durchgeführt | – |
| VT1A-058 | zahlengerade | Korrektur (St. 2) | nein | ok | nicht durchgeführt | Kleines Ergebnis (3); das Fehlbild 4 („0 in der Mitte“) ist der eigentliche Prüfpunkt. |
| VT1A-059 | zahlengerade | Sicherung (St. 2) | ja | 17: die eine Schema-Aufgabe | nicht durchgeführt | – |
| VT1A-060 | zahlengerade | Sicherung (St. 3) | nein | ok | nicht durchgeführt | Die Option „Bei 10 oder 20 Abschnitten, sonst nicht“ stimmt für 10 und 20, ist aber als Ganzes falsch (Punkt 10: kein wahres Teilurteil?). Ich halte sie für zulässig, weil „sonst nicht“ zum Urteil gehört. |
| VT1A-061 | betrag | Test (St. 3) | nein | 1: „ganze Zahl“ gestrichen (Karte führt es erst später), Schrittlänge erklärt | nicht durchgeführt | – |
| VT1A-062 | betrag | Korrektur (St. 2) | nein | ok | nicht durchgeführt | – |
| VT1A-063 | betrag | Korrektur (St. 2) | nein | 6: vorstellbar (−4 °C morgens, 4 °C mittags) | nicht durchgeführt | – |
| VT1A-064 | betrag | Sicherung (St. 2) | nein | ok | nicht durchgeführt | – |
| VT1A-065 | betrag | Sicherung (St. 3) | nein | 7: „jede Zahl auf der Zahlengeraden“ (auch Brüche); die richtige Aussage gilt auch dort | nicht durchgeführt | – |
| VT1A-066 | addieren | Test (St. 3) | nein | ok | nicht durchgeführt | – |
| VT1A-067 | addieren | Korrektur (St. 2) | nein | 9: Lesart „15 + (−6) = 9 € Schulden“ gefunden, darum „wenn sie mit Toms Geld am Anfang beginnt“ ergänzt | nicht durchgeführt | – |
| VT1A-068 | addieren | Korrektur (St. 2) | nein | ok | nicht durchgeführt | – |
| VT1A-069 | addieren | Sicherung (St. 2) | ja | 17: die eine Schema-Aufgabe (Ausrechnen ist der direkte Weg) | nicht durchgeführt | – |
| VT1A-070 | addieren | Sicherung (St. 3) | nein | ok | nicht durchgeführt | – |
| VT1A-071 | subtrahieren | Test (St. 3) | nein | 10: „kleiner als −6“ ist möglich, aber nicht sicher; Frage „sicher“ trägt das | nicht durchgeführt | Ob Kinder „sicher“ von „kann sein“ trennen, ist genau der Prüfpunkt. |
| VT1A-072 | subtrahieren | Korrektur (St. 2) | nein | ok | nicht durchgeführt | – |
| VT1A-073 | subtrahieren | Korrektur (St. 2) | nein | 10: (−20) + 8 wäre auch richtig, steht aber nicht zur Wahl | nicht durchgeführt | – |
| VT1A-074 | subtrahieren | Sicherung (St. 2) | ja | 17: die eine Schema-Aufgabe | nicht durchgeführt | – |
| VT1A-075 | subtrahieren | Sicherung (St. 3) | nein | 10: (−3) + 11 wäre auch richtig, steht nicht zur Wahl | nicht durchgeführt | – |
| VT1A-076 | ketten | Test (St. 3) | nein | 13: Die 6 im Text ist das Ergebnis der ersten Kette, nicht die Antwort (16) | nicht durchgeführt | – |
| VT1A-077 | ketten | Korrektur (St. 2) | nein | ok | nicht durchgeführt | – |
| VT1A-078 | ketten | Korrektur (St. 2) | nein | 5: vier Ereignisse, je Satz eines; 10: 8 + 3 − 5 + 2 wäre auch richtig, steht nicht zur Wahl | nicht durchgeführt | – |
| VT1A-079 | ketten | Sicherung (St. 2) | ja | 17: die eine Schema-Aufgabe; ersetzt eine reine „Berechne …“-Kette, die `bauen.py` als zu nah am Bestand abgelehnt hat | nicht durchgeführt | – |
| VT1A-080 | ketten | Sicherung (St. 3) | nein | ok | nicht durchgeführt | – |
| VT1A-081 | verstehen | Test (St. 3) | nein | 11: Lösungsweg begrenzt auf „ganze Zahl“ | nicht durchgeführt | Der Grenzfall 0 (gleich ist nicht kleiner) ist streng; ein Kind mit richtigem Verständnis könnte −1 nennen. Genau das soll der Test trennen. |
| VT1A-082 | verstehen | Korrektur (St. 2) | nein | 9: Lesart „der Betrag (wovon?)“ gefunden, darum „hat das Ergebnis einen kleineren Betrag als die Zahl vorher“ | nicht durchgeführt | – |
| VT1A-083 | verstehen | Korrektur (St. 2) | nein | ok | nicht durchgeführt | Auch 0 ist ein Gegenbeispiel; die richtige Option nennt −4, das stimmt. |
| VT1A-084 | verstehen | Sicherung (St. 2) | ja | 17: die eine Schema-Aufgabe (jede Zahl einsetzen) | nicht durchgeführt | – |
| VT1A-085 | verstehen | Sicherung (St. 3) | nein | ok | nicht durchgeführt | – |

Bauart je Lernziel (Punkt 16, höchstens zwei gleiche Baupläne): Den Nachweis schreibt `bauen.py` in `bestandsvergleich-welle2.md`.

## Blindlösung (Vorgabe 20)

**Nicht durchgeführt.** In dieser Sitzung hatte ich kein Agent-Werkzeug, also keinen Unter-Helfer, den ich hätte starten können. Statt dessen habe ich alle 30 Aufgaben selbst nach zweiten Lesarten durchgelesen; das ist nicht blind. Geändert habe ich dabei 067, 082 (zweite Lesart), 061, 065 (Wort, das die Karte noch nicht einführt). Die Blindlösung muss der Auftraggeber machen lassen. Für den Blindleser sind nur `aufgabe.f.text` und `aufgabe.a` (bei Auswahl) weiterzugeben, dazu die Erklärungen der Lernkarte aus `inhalte/themen/zahlen.ganz.json` – nicht `w`, nicht `fehlbilder`, nicht `o`.

## Prüfläufe

- `python3 -I inhalte/mathe-profi/vtest-1a/bauen.py` → OK (85 Aufgaben; `tools/vorrat_pruefen.py` 0 Meldungen; `tools/vtest_pruefen.py --auswahl …` keine Fehler)
- `python3 -I inhalte/mathe-profi/vtest-1a/gegenrechnung.py` → 85 Sollantworten neu gerechnet, 0 Abweichungen
- `python3 -I inhalte/mathe-profi/pruefen-aufgabentexte.py vtest-1a` → 85 Aufgaben, 0 auffällig
- Welle 1 unverändert: `zahlen.potenzen_basis.json`, `zahlen.rechengesetze.json`, `th_*.py` der Welle 1, `regeln-zuordnung.md`, `bestandsvergleich.md` laut `git diff` byte-gleich. `kern.py` hat eine eigene Lagenfolge für Welle 2 (die der Welle 1 bleibt gleich). `bauen.py` prüft die Bauart-Verteilung je Welle getrennt.
