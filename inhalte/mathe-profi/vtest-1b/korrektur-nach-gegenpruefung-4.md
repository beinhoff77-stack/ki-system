# Korrektur nach der Gegenprüfung (Urteil 1240) – Einheit 20 `gleichungen.bruch`

Laut Urteil stimmen alle Sollantworten. Geändert habe ich nur Erklär- und Rückmeldetexte sowie die Optionen von 036. Sollwerte, Pools, Etiketten und die anderen Aufgaben sind unverändert. Die anderen Einheiten und der Vorrat sind byte-gleich.

| Befund | geschlossen wie |
|---|---|
| 026: Der Lösungsweg stellte eine falsche Rechenregel auf („mit einem Nenner multipliziert, hebt dessen Einschränkung auf“) | Der Lösungsweg unterscheidet jetzt zwei Dinge. Die neu hingeschriebene Gleichung hat eine Definitionsmenge, die nur 1 bzw. nur −4 ausschließt. Für die ursprüngliche Gleichung bleiben −4 und 1 trotzdem verboten; die neue Schreibweise zeigt diese Einschränkung nur nicht mehr. Ein Fehlbild ist entsprechend umformuliert („… die neu hingeschriebene Gleichung habe dieselbe Definitionsmenge wie die Ausgangsgleichung“). |
| 034: Jede weggefallene Einschränkung wurde als entstandene Scheinlösung erklärt | Der Lösungsweg sagt jetzt: Eine Zahl, die die umgeformte Gleichung nicht mehr verbietet, kann nur als zusätzlicher Kandidat herauskommen; sie wird dadurch nicht von selbst zur Scheinlösung. Beispiel: Bei 1/x = 1 bleibt nach dem Malnehmen 1 = x, die 0 ist kein Kandidat. Beide betroffenen Fehlrückmeldungen (Hauptnenner, Kürzen) sagen jetzt „… kann als Kandidat herauskommen“. |
| Alle Erklär- und Rückmeldetexte auf dieselbe Ungenauigkeit geprüft | 032: Der Lösungsweg sagt jetzt: „Die gekürzte Gleichung verbietet die 0 nicht mehr, darum kann 0 dort als Kandidat herauskommen; in der Ausgangsgleichung ist 0 verboten, also ist sie eine Scheinlösung.“ 022: Statt „… ist keine Äquivalenzumformung“ steht jetzt „… kann die Lösungsmenge verändern“. Zwei Quellcode-Kommentare sind entsprechend angepasst. 033 und 035 waren in Ordnung: Dort wird ein tatsächlich herausgekommener Kandidat als Scheinlösung bezeichnet. |
| Auflage 036: In den Optionen nur die Ergänzungen nennen | Der Fragetext fragt nach der Ergänzung zu 5x + 2 = c. Die Optionen lauten: „die Bedingung x ≠ −2 und x ≠ 0“ (richtig), „die Zahlen −2 und 0 als zusätzliche Lösungen“, „die Bedingung, dass c positiv ist“, „gar keine; die Zahlen −2 und 0 braucht man nur für die Probe“. Die richtige Bedingung steht in keinem Ablenker mehr. Den Ablenker „nur bei positivem c“ habe ich durch die Fehlvorstellung ersetzt, die Bedingung betreffe c statt x. Die Probe im Bauskript prüft weiter für c von −12 bis 12, dass nur die richtige Option immer stimmt. |

Prüfläufe:
- `bauen.py` endet mit OK.
- `gegenrechnung.py` meldet 0 Abweichungen.
- `tools/vtest_pruefen.py --runde 1b` meldet „OK – keine Fehler“.
