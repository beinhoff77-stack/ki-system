# Welle 3 (Klasse 5): gleichungen.einfach – Themenbericht

Stand 01.12.2026. Nichts ist eingespielt. 15 Aufgaben `VT1A-146` bis `VT1A-160` in `gleichungen.einfach.json` (Quelltext `th_gleichungen_einfach.py`). Lehrplan `M5 3`. Verbindlich: `inhalte/plan/aufgaben-vorgaben.md`, dazu die Lehren aus den Urteilen 1273 und 1275.

## Auswahl der Lernziele

`rollend-einheiten.json` zählt 5 Lernziele (waage, zwei_schritte, probe, aufstellen, ohne_loesung), also ⌈5/2⌉ = 3. `ohne_loesung` steht unter `lernziele_vertiefung` und bekommt keinen Test. Ist es R, muss aufstellen V sein (sonst zwei R nebeneinander). Gewählt: **waage, zwei_schritte, aufstellen**, Muster `VVRVR`.

| Lernziel | gewählt | Begründung |
|---|---|---|
| waage | ja | Entscheidung der Etappe: auf beiden Seiten dasselbe tun; Dosen auf beiden Seiten, Invarianz beim Dazulegen. |
| zwei_schritte | ja | Den letzten Schritt zuerst umkehren; die typische Verwechslung (erst teilen) führt auf andere Zahlen. |
| probe | nein | Einsetzen ist Verfahren; Proben stehen in den Lösungswegen der anderen Aufgaben. |
| aufstellen | ja | Reihenfolge im Text übersetzen (erst abziehen, dann verdoppeln), Gleichung ↔ Geschichte. |
| ohne_loesung | nein | Vertiefung. |

Die Alternative waage, probe, aufstellen (`VRVVR`) ginge auch; zwei_schritte prüft die Kern-Entscheidung des Rückwärtsrechnens besser als probe.

## Wortlisten (Vorgabe 1)

| Lernziel | neu in der Etappe | aus früheren Etappen | Erklärung in der Aufgabe (Regel 1) |
|---|---|---|---|
| waage | Gleichung, x (Murmeln in der Dose), Gleichgewicht, Lösung, „auf beiden Seiten dasselbe“ | – | keine nötig |
| zwei_schritte | Rechenkette, umkehren (plus ↔ minus, mal ↔ geteilt), „den letzten Schritt zuerst“, 3 · x | alle oben | keine nötig („verdoppeln“ ist Grundschulwort) |
| aufstellen | aufstellen, „das Dreifache“ = 3 · x, „ergibt“ = =, „vermindert um“ | + probe: einsetzen, Probe | 157: „Ihre Zahl heißt x.“; 158: „Dabei steht x für den Preis eines Hefts in Euro.“ (Vorgabe 3) |

## Lehren aus 1273/1275, so angewendet

- Kein Ablenker hat das richtige Urteil oder den richtigen Wert. Bei 150 und 160 ergibt jede falsche Gleichung eine andere Lösung.
- Die richtige Option ist nicht am Wortlaut der Karte zu erkennen. Bei 154 und 158 sind alle Optionen gleich gebaut; keine Option hat als einzige ein „denn“.
- Kein bewertetes Feld wiederholt eine Zahl aus dem Text (Zahl-Antworten von Hand geprüft; die 39 in 151 ist Angabe, gefragt ist 42).
- Die Tests prüfen die Entscheidung der Etappe: 146 beide Seiten, 151 Reihenfolge rückwärts, 156 Reihenfolge im Text.
- Regel-Kennungen nur aus dem Einheitenkatalog: waage `rr.waage`, zwei_schritte und aufstellen `rr.gegenrechnung`. Die Lernkarte aufstellen nennt `id.algebra.term`, die Regel steht im Katalog aber nicht bei dieser Einheit; `rr.gegenrechnung` führt die Lernkarte unter „weitere“.

## Tabelle je Aufgabe (Vorgabe 19)

| Kennung | Lernziel | Rolle | Schema | 1–17 | Blindlösung | offene Zweifel |
|---|---|---|---|---|---|---|
| VT1A-146 | waage | Test (St. 3) | nein | ok | bestanden; danach nur die Zahlen geändert (2 Dosen und 4 Murmeln gegen 1 Dose und 13 Murmeln, Lösung 9 statt 7 wie im Kartenbeispiel); Dosen-Satz und Fehlbilder gleich gebaut | – |
| VT1A-147 | waage | Korrektur (St. 2) | nein | ok | bestanden (nach Urteil 1284: „Dose mit Murmeln … die leere Dose wiegt nichts“ ergänzt) | – |
| VT1A-148 | waage | Korrektur (St. 2) | ja | 17: die eine Schema-Aufgabe | bestanden (nach Urteil 1284: „Dose mit x Murmeln … die leere Dose wiegt nichts“ ergänzt; x damit im Text erklärt) | – |
| VT1A-149 | waage | Sicherung (St. 2) | nein | ok | bestanden (nach Urteil 1284: „Dose mit Murmeln … die leere Dose wiegt nichts“ ergänzt) | – |
| VT1A-150 | waage | Sicherung (St. 3) | nein | ok | bestanden | – |
| VT1A-151 | zwei_schritte | Test (St. 3) | nein | 13: 39 steht als Ergebnis von Kette A im Text, gefragt ist Kette B (42) | bestanden | Anspruchsvoll: rückwärts und dann vorwärts in einer anderen Kette. |
| VT1A-152 | zwei_schritte | Korrektur (St. 2) | nein | ok | bestanden | – |
| VT1A-153 | zwei_schritte | Korrektur (St. 2) | ja | 17: die eine Schema-Aufgabe | bestanden, danach geändert: Optionen neu gebaut (jede Option hat einen anderen ersten und zweiten Schritt, keine „Mitte“), Ergebnis 17 statt 15 | – |
| VT1A-154 | zwei_schritte | Sicherung (St. 2) | nein | ok | bestanden | – |
| VT1A-155 | zwei_schritte | Sicherung (St. 3) | nein | ok | bestanden | Nah am Bonus; der Vergleich zweier Rückwege ist neu. |
| VT1A-156 | aufstellen | Test (St. 3) | nein | 10: kein Ablenker mit richtigem Teil, keine Option an der Form erkennbar (2 × 2 gekreuzt) | bestanden (nach Urteil 1284: gefragt ist die passende Gleichung; vier gleich gebaute Gleichungen kreuzen Reihenfolge (Klammer) und Rechenart (minus/plus), Lösungen 13, 5, 11, 7) | Klammern sind bekannt aus zahlen.rechengesetze, Etappe klammern („Klammern zuerst“, Klasse 5; Flug z1 der Route, vor a1): „Klammern rechnest du zuerst“, Einstieg „Erst den Preis pro Person, dann mal 5: Das zeigen Klammern“. |
| VT1A-157 | aufstellen | Korrektur (St. 2) | nein | 3: „Ihre Zahl heißt x.“ steht vor der Frage | bestanden | – |
| VT1A-158 | aufstellen | Korrektur (St. 2) | nein | 3: x wird im Text erklärt (Preis eines Hefts); Wortlaut geändert (Bestand „Welche Geschichte passt …“) | bestanden, danach geändert: Optionen gleich lang und alle im Stil der Karte; die richtige ist nicht mehr die längste | – |
| VT1A-159 | aufstellen | Sicherung (St. 2) | ja | 17: die eine Schema-Aufgabe | bestanden | – |
| VT1A-160 | aufstellen | Sicherung (St. 3) | nein | 10: kein Ablenker hat die Lösung 14 | bestanden | – |

## Blindlösung

Durchgeführt vom Auftraggeber (aus den JSON erzeugte Blind-Dateien). Alle Antworten stimmen mit dem Soll überein, keine Aufgabe ist als zu schwer gemeldet. Geändert nach der Blindlösung: siehe Spalte „Blindlösung“.

Prüfung von Passung und Transfer (Bitte des Auftraggebers):

- VT1A-146: Test: Dosen auf beiden Seiten wegnehmen ist die Entscheidung der Etappe („auf beiden Seiten dasselbe“) mit einem anderen Gegenstand; mit Kartenmitteln lösbar, bleibt.

## Nach Urteil 1284

Alle Waage-Aufgaben durchgesehen: 146, 147, 148 und 149 legen jetzt fest, dass die leere Dose nichts wiegt. 150 enthält nur Gleichungen ohne Dose und bleibt. 156 fragt nach der Gleichung statt nach der Zahl; die feste Lage (`lage=2`) hält die Lagen der übrigen Auswahl-Aufgaben gleich.

## Prüfläufe

- `bauen.py`: OK (155 Aufgaben; `vorrat_pruefen` 0 Meldungen; `vtest_pruefen --runde 1a` (ohne Hilfsdatei; die Einträge stehen in `vtest-1/auswahl.json`) keine Fehler).
- `gegenrechnung.py`: 155 neu gerechnet, 0 Abweichungen.
- `pruefen-aufgabentexte.py vtest-1a`: 0 auffällig.
- Welle 1 und Welle 2 sind byte-gleich; `auswahl-welle2/auswahl.json` wird nicht mehr geschrieben.
- Ohne `--auswahl` meldet `vtest_pruefen` „gehört nicht zu Runde 1a“, bis `gleichungen.einfach` in `vtest-1/auswahl.json` steht.


## Prüfvermerk (Stand 1.12.)

Blindlauf nach Urteil 1284: VT1A-146, 147, 148, 149, 156 (alle wie Soll). Ausgenommen: Bei VT1A-146 wurden danach nur noch die Zahlen geändert (2x + 4 = x + 13, Lösung 9) – diese letzte Fassung wurde nicht erneut blind gelesen, nur gegengerechnet. Gegenprüfung: Urteil 1288.
