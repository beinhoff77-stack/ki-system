# Korrektur nach der Prüfung auf Lesbarkeit (Welle 1) – Einheit 20 `gleichungen.bruch`

Maßstab: `inhalte/plan/aufgabentexte-regeln.md`. Ein Aufgabentext benutzt nur Wörter und Darstellungen, die die Erklärung der Lernkarte (`inhalte/themen/gleichungen.bruch.json`, Etappe des Lernziels) einführt, und widerspricht ihr nicht. Lösungen, Pools, Typen, Schema-Rollen und die fachlichen Korrekturen aus den Urteilen 1240 und 1243 bleiben unverändert; das Bauskript bestätigt gleiche Sollwerte, Pools und Typen. Die anderen Einheiten und der Vorrat sind byte-gleich.

## Wortschatz der Lernkarte

- **definitionsmenge:** Bruchgleichung, Nenner, verboten, Definitionsmenge („alle Zahlen, die man für x einsetzen darf“), ℚ \ {…} („alle Bruchzahlen außer …“).
- **ueber_kreuz:** über Kreuz multiplizieren, ausmultiplizieren, Zähler, Nenner; „bei Summen geht das nicht“.
- **scheinloesung:** in D liegen, Scheinlösung („eine errechnete Zahl, die nicht in D liegt“), L = { }.
- **verhaeltnis:** Verhältnis, Verhältnisgleichung, Außenglieder, Innenglieder.
- **Merksätze der Karte:** (Haupt-)Nenner, linear lösen.

## Befund → geschlossen wie

| Befund | geschlossen wie |
|---|---|
| „Grundmenge ℚ“ in 022, 025, 027, 028, 032, 033, 034, 036 | Das Wort „Grundmenge“ steht nicht mehr in den Texten. Statt dessen heißt es jetzt, wofür x (und der Parameter) stehen: „x steht für eine Bruchzahl“ bzw. „stehen x und k (c) für Bruchzahlen“. Das ist der Wortschatz der Karte: Sie erklärt ℚ als „alle Bruchzahlen“, und dazu gehören dort auch negative Zahlen (ℚ \ {−4; 1}). |
| 028: „dieser Zahlen“ ohne klaren Bezug | Der Text lautet jetzt: „… steht x für eine Bruchzahl und a für eine Bruchzahl ungleich 0. Für welche Zahl a ≠ 0 hat die Gleichung keine Lösung?“ |
| 038: „In beiden Fällen … 2 : 3“ ließ sich als „bleibt so“ lesen | Der Satz lautet jetzt: „Im Moment stehen also bei beiden Angaben die Zahlen im Verhältnis 2 : 3.“ Damit ist nur der Ausgangszustand beschrieben. |
| Eigener Abgleich: „Kandidat“ kommt in der Karte nicht vor | In der Option von 034 steht jetzt „als errechnete Zahl“, das ist das Wort der Karte. In zwei Fehlrückmeldungen von 034 steht ebenfalls „als errechnete Zahl“ bzw. „die einzige errechnete Zahl“. In den Lösungswegen von 026, 032, 033 und 034 bleibt das Wort, weil es Teil der fachlichen Korrektur aus 1240/1243 ist; es wird beim ersten Vorkommen erklärt („Kandidat (eine errechnete Zahl, die man noch prüfen muss)“). |
| Eigener Abgleich: „Glieder mit x“ (027, Ablenker) | „Glieder“ meint in der Karte von verhaeltnis etwas anderes (Außen- und Innenglieder). Darum heißt es jetzt „die Teile mit x“. |
| Eigener Abgleich, ohne Änderung | Lösungsmenge (025, 036): Die Karte nennt L = { } „leere Lösungsmenge“. Hauptnenner (034, 036): Merksatz der Karte „(Haupt-)Nenner“; in 036 steht der Hauptnenner x² + 2x in der Gleichung. Kehrwert (029): Stoff der 6. Klasse, das Ergebnis (x − 2)/3 = (x + 4)/5 steht im Text. Term, Probe, Prozent, Anteil, Mischung: allgemein bekannte Wörter bzw. älterer Stoff. Keine benannte Darstellung (R2), keine Variable in einer Rate (R1). Keine Aufgabe widerspricht der Karte. |

## Ersetzte Fachwörter

| alt | neu |
|---|---|
| Grundmenge ℚ | „x steht für eine Bruchzahl“ |
| Kandidat (in Option und Rückmeldung von 034) | errechnete Zahl |
| Glieder mit x | Teile mit x |

## Prüfläufe

- `bauen.py` endet mit OK.
- `gegenrechnung.py` meldet 0 Abweichungen.
- `tools/vtest_pruefen.py --runde 1b` meldet „OK – keine Fehler“.
- `pruefen-aufgabentexte.py vtest-1b/gleichungen.bruch.json` meldet 20 geprüft, 0 auffällig.
