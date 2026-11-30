# Bericht Welle 2 (Kind 2, Klasse 8) – `gleichungen.formeln`

Kennungen VT1B-140 bis VT1B-154 (15 Aufgaben, je Lernziel 1 Test + 2 Korrektur + 2 Sicherung). Nichts eingespielt. Quelltext `th_gleichungen_formeln.py`, Daten `gleichungen.formeln.json`, Blind-Eingabe `blind-welle2-gleichungen.formeln.md`.

## Auswahl der Lernziele

5 Lernziele (ein_schritt, zwei_schritte, pruefen, einsetzen, geometrie) → ⌈5/2⌉ = 3, ungerade Plätze VRVRV: **ein_schritt, pruefen, geometrie**. Die Einheit steht weder in `vtest-1/auswahl.json` noch in `inhalte/plan/rollend-einheiten.json`; `bauen.py` nimmt deshalb die Etappen der Lernkarte als Lernzielliste. Regel-Kennung: im Regelbezug für alle fünf Lernkarten offen, darum keine gesetzt.

## Wortlisten (Vorgabe 1, aus den Erklärungen der Etappen)

- **ein_schritt (Etappe 1):** Formel, umstellen, Umkehrrechnung (mal ↔ geteilt, plus ↔ minus), Größe/Zeichen/Wert, Preis, Kilopreis, Menge.
- **zwei_schritte (2):** Grundgebühr, rückwärts („was zuletzt gerechnet wurde, zuerst rückgängig“).
- **pruefen (3):** Umfang, Probe mit Zahlen, erfundene Zahlen („keine 0 und keine 1“), Umstellung.
- **einsetzen (4):** Einheit, v = s : t, h.
- **geometrie (5):** Flächenformel A = g · h : 2, Höhe, Grundseite.
- Erklärsätze nach Vorgabe 1 (je höchstens einer, nie im Test): 152 „Zur Erinnerung: Für ein Parallelogramm gilt A = g · h.“, 153 „Zur Erinnerung: Für einen Quader … gilt V = a · b · c.“, 154 „Die Höhe auf einer Seite ist der senkrechte Abstand der gegenüberliegenden Ecke von dieser Seite.“ Test 145 nach der Blindlösung neu: Idas Form K : 3 − 2 sieht aus wie der Kartenfehler K : p − G; der Text sagt ausdrücklich, dass Ida nicht die Grundgebühr abzieht. In 140–144 (Etappe 1) kommt kein Wort späterer Etappen vor; jede Formel wird im Text mit Bedeutung der Buchstaben eingeführt.

## Prüfläufe (Stand dieses Commits)

- `python3 -I inhalte/mathe-profi/vtest-1b/bauen.py` endet mit OK; die älteren Einheiten (`bruch.prozent`, `gleichungen.bruch`, `terme.potenzgesetze`, `zahlen.potenzen_zehner`, `messen.flaechen_vielecke`) und der Vorrat bleiben byte-gleich.
- `python3 -I inhalte/mathe-profi/vtest-1b/gegenrechnung.py`: 0 Abweichungen; jede neue Zahl- und Lückenaufgabe hat dort eine eigene Neuberechnung (Brute-Force über Bruchzahlen bzw. Exponenten).
- `python3 -I inhalte/mathe-profi/pruefen-aufgabentexte.py vtest-1b/<einheit>.json`: 0 auffällig.
- `python3 tools/vtest_pruefen.py --runde 1b`: „OK – keine Fehler“ (seit lernen-app die Einheiten in `auswahl.json` und `gleichungen.formeln` als Einheit 21 in `rollend-einheiten.json` führt).

## Blindlösung (Vorgabe 20)

Vom Koordinator veranlasst (zweiter Leser, nur Frage, Optionen und Lernkarte aus den JSON-Dateien), weil ich keinen Unter-Helfer starten kann: **alle Antworten stimmen mit dem Soll überein, keine Aufgabe „zu schwer“.** Nachgebessert wurden die Befunde des Lesers und der Koordination (Spalte „Blindlösung“). Zweiter Lauf (14 geänderte Aufgaben): alle Antworten stimmen mit dem Soll. Danach auf Hinweis der Koordination noch geändert: 123, 145, 159, 168 (dritter Lauf steht für diese vier aus). Nach Urteil 1273 der Gegenprüfung geändert: 145, 168; 125 mit Fundstelle belegt und unverändert. Nach dem dritten Blindlauf nochmals geändert: 145, 168. Eingabe: die neu erzeugte `blind-welle2-<einheit>.md`.

## Kennzeichen `schema`

Die Aufträge nennen `schema: true`. Das Prüfwerkzeug (`tools/vtest_pruefen.py`, V18) und vtest-1a verlangen die Werte `ja`/`nein`; darum steht in den JSON-Dateien `"schema": "ja"` bzw. `"nein"` bei jeder Welle-2-Aufgabe. `bauen.py` prüft: höchstens eine `ja` je Lernziel, nie der Test.

## Tabelle je Aufgabe (Vorgabe 19)

Eigenprüfung 1–17 = vom Verfasser einzeln durchgegangen: 1 Wörter (Liste oben), 2 kein Widerspruch zur Karte, 3 Variable eingeführt, 4 keine fremde Darstellung, 5 ≤ 4 Angaben je Block, 6 Sachlage möglich, 7 Zahlenbereich genannt, 8 Modell vollständig, 9 Frage trifft das Gemeinte, 10 Auswahl genau eine richtig/Ablenker ohne richtiges Urteil, 11 keine zu allgemeinen Sätze, 12 Fehlbild = Rechnung (Werkzeug), 13 Antwort nicht im Text, 14 Test anspruchsvollste, 15–17 Bauart/Schema (Werkzeug). „✓“ heißt: kein Befund; Zweifel stehen in der letzten Spalte.

| Kennung | Lernziel | Rolle | Typ / Form / Antwort | Schema | Eigenprüfung 1–17 | Blindlösung | offene Zweifel |
|---|---|---|---|---|---|---|---|
| VT1B-140 | ein_schritt | Test | parameter / – / zahl | nein | ✓ | bestanden (1. Lauf) | Antwort 2,5 (Komma-Eingabe). |
| VT1B-141 | ein_schritt | Korrektur | einkleidung / – / zahl | ja | ✓ | bestanden (1. Lauf) | Schema (umstellen, einsetzen). |
| VT1B-142 | ein_schritt | Korrektur | umkehr / umkehren / zahl | nein | ✓ | bestanden (1. Lauf) | – |
| VT1B-143 | ein_schritt | Sicherung | begruenden / – / auswahl | nein | ✓ | bestanden (1. Lauf) | „pro Person“ – keine Variable in einer Rate (R1 geprüft). |
| VT1B-144 | ein_schritt | Sicherung | mehrschritt / umkehren / luecken | nein | ✓ | bestanden (1. Lauf) | – |
| VT1B-145 | pruefen | Test | transfer / zwei_wege / luecken | nein | ✓ | bestanden (3×), danach geändert (Befund Blindleser: prüfte nur Einsetzen): dritte Lücke verlangt jetzt beide Proben und die eigene Entscheidung – „Um wie viele € verfehlt die falsche Umstellung die 30 €?“ [8; 4; 12]; „Form“ → „Umstellung“ (Wort der Karte); Hinweis ohne „mit Minus, falls negativ“ | – |
| VT1B-146 | pruefen | Korrektur | einkleidung / bruecke / luecken | ja | ✓ | bestanden (1. Lauf) | Schema (Probe ist vorgeschrieben). |
| VT1B-147 | pruefen | Korrektur | umkehr / umkehren / zahl | nein | ✓ | bestanden (1. Lauf) | – |
| VT1B-148 | pruefen | Sicherung | begruenden / – / auswahl | nein | ✓ | bestanden (1. Lauf) | – |
| VT1B-149 | pruefen | Sicherung | mehrschritt / fehler_detektiv / luecken | nein | ✓ | bestanden (1. Lauf) | Fehler ist ein Punkt-vor-Strich-Fehler in der Probe, nicht in der Umstellung – gewollt. |
| VT1B-150 | geometrie | Test | parameter / – / luecken | nein | ✓ | bestanden (1. Lauf) | – |
| VT1B-151 | geometrie | Korrektur | einkleidung / – / zahl | ja | ✓ | bestanden (1. Lauf) | Schema (Höhe aus A und g); Antwort 4,5. |
| VT1B-152 | geometrie | Korrektur | umkehr / umkehren / zahl | nein | ✓ | bestanden (1. Lauf) | Erklärsatz Parallelogramm. |
| VT1B-153 | geometrie | Sicherung | begruenden / – / auswahl | nein | ✓ | bestanden (2×; 2. Lauf nach Änderung): „ohne Klammer“ in den Text; richtige Option sagt „V : a · b bedeutet dasselbe wie (V : a) · b“; Würfel-Ablenker ersetzt durch „Klammern darf man beim Umstellen immer weglassen“ | Erklärsatz Quader; Klammerregel beim Teilen ist Vorwissen. |
| VT1B-154 | geometrie | Sicherung | darstellung / – / luecken | nein | ✓ | bestanden (1. Lauf) | Erklärsatz Höhe auf einer Seite; das Dreieck mit c = 10, h_c = 6, a = 12 existiert (nachgerechnet). |
