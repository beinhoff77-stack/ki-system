# Bericht Welle 2 (Kind 2, Klasse 8) – `terme.potenzgesetze_ganzzahlig`

Kennungen VT1B-155 bis VT1B-169 (15 Aufgaben, je Lernziel 1 Test + 2 Korrektur + 2 Sicherung). Nichts eingespielt. Quelltext `th_terme_potenzgesetze_ganzzahlig.py`, Daten `terme.potenzgesetze_ganzzahlig.json`, Blind-Eingabe `blind-welle2-terme.potenzgesetze_ganzzahlig.md`.

## Auswahl der Lernziele

5 Lernziele (warum_gilt, gleiche_basis_ganz, exponent_und_potenz, terme_vereinfachen, fehler_ganz) → ⌈5/2⌉ = 3, ungerade Plätze VRVRV: **warum_gilt, exponent_und_potenz, fehler_ganz**. Nicht in `vtest-1/auswahl.json` (dort nur `terme.potenzgesetze`, Klasse 6), also kein Vorschlag.

## Wortlisten (Vorgabe 1, aus den Erklärungen der Etappen)

- **warum_gilt (Etappe 1):** Potenzgesetze (aᵐ · aⁿ = aᵐ⁺ⁿ, bekannt für natürliche Exponenten), ganzzahlig, Exponent, „mit Werten prüfen“; Merksatz a⁻ⁿ = 1/aⁿ, Kehrbruch; Vorwissen Kl. 6/7 (negative Exponenten, Potenzgesetze).
- **gleiche_basis_ganz (2):** gleiche Basis, subtrahieren (3 − (−5) = 8).
- **exponent_und_potenz (3):** Potenz einer Potenz, gleicher Exponent.
- **terme_vereinfachen (4):** Bruch (mit Variable im Nenner), Koeffizient.
- **fehler_ganz (5):** Zahlenprobe.
- Zusätzlich benutzt, als Vorwissen angenommen: Zehnerpotenz (Kl. 6), Würfel/Volumen (161), „sich verdreifachen“ (156), Klammer bei negativer Basis −2⁻² gegen (−2)⁻² (168, Kl. 7: −2² gegen (−2)²). Nach der Blindlösung: „Zehnerpotenz“ (nicht auf der Karte) durch „Potenz von 10“ ersetzt; die Regel a⁻ⁿ = 1/aⁿ steht erst in Etappe 4 – darum Erinnerungssatz in 157, 159, 161, 162 (nicht im Test 160, der jetzt ohne die Regel auskommt); 168 mit Klammern −(2⁻²) statt der Konvention −2⁻².

## Prüfläufe (Stand dieses Commits)

- `python3 -I inhalte/mathe-profi/vtest-1b/bauen.py` endet mit OK; die älteren Einheiten (`bruch.prozent`, `gleichungen.bruch`, `terme.potenzgesetze`, `zahlen.potenzen_zehner`, `messen.flaechen_vielecke`) und der Vorrat bleiben byte-gleich.
- `python3 -I inhalte/mathe-profi/vtest-1b/gegenrechnung.py`: 0 Abweichungen; jede neue Zahl- und Lückenaufgabe hat dort eine eigene Neuberechnung (Brute-Force über Bruchzahlen bzw. Exponenten).
- `python3 -I inhalte/mathe-profi/pruefen-aufgabentexte.py vtest-1b/<einheit>.json`: 0 auffällig.
- `python3 tools/vtest_pruefen.py --runde 1b`: **ohne Zusatz nicht grün**, weil die drei Welle-2-Einheiten nicht in `inhalte/mathe-profi/vtest-1/auswahl.json` stehen (Runde 1b) und `gleichungen.formeln` nicht in `inhalte/plan/rollend-einheiten.json` steht. Beide Dateien liegen außerhalb meines Ordners; ich habe sie nicht geändert. Mit Kopien in `/tmp` (Auswahl um die drei Einheiten ergänzt, Plan um `gleichungen.formeln` mit id 4 und den fünf Etappen) meldet das Werkzeug „OK – keine Fehler“: `python3 tools/vtest_pruefen.py --runde 1b --auswahl /tmp/vt2/auswahl.json --plan /tmp/vt2/plan.json`. Die nötigen Einträge stehen im Schlussabschnitt.

## Blindlösung (Vorgabe 20)

Vom Koordinator veranlasst (zweiter Leser, nur Frage, Optionen und Lernkarte aus den JSON-Dateien), weil ich keinen Unter-Helfer starten kann: **alle Antworten stimmen mit dem Soll überein, keine Aufgabe „zu schwer“.** Nachgebessert wurden die Befunde des Lesers und der Koordination (Spalte „Blindlösung“). Zweiter Lauf (14 geänderte Aufgaben): alle Antworten stimmen mit dem Soll. Danach auf Hinweis der Koordination noch geändert: 123, 145, 159, 168 (dritter Lauf steht für diese vier aus). Eingabe: die neu erzeugte `blind-welle2-<einheit>.md`.

## Kennzeichen `schema`

Die Aufträge nennen `schema: true`. Das Prüfwerkzeug (`tools/vtest_pruefen.py`, V18) und vtest-1a verlangen die Werte `ja`/`nein`; darum steht in den JSON-Dateien `"schema": "ja"` bzw. `"nein"` bei jeder Welle-2-Aufgabe. `bauen.py` prüft: höchstens eine `ja` je Lernziel, nie der Test.

## Tabelle je Aufgabe (Vorgabe 19)

Eigenprüfung 1–17 = vom Verfasser einzeln durchgegangen: 1 Wörter (Liste oben), 2 kein Widerspruch zur Karte, 3 Variable eingeführt, 4 keine fremde Darstellung, 5 ≤ 4 Angaben je Block, 6 Sachlage möglich, 7 Zahlenbereich genannt, 8 Modell vollständig, 9 Frage trifft das Gemeinte, 10 Auswahl genau eine richtig/Ablenker ohne richtiges Urteil, 11 keine zu allgemeinen Sätze, 12 Fehlbild = Rechnung (Werkzeug), 13 Antwort nicht im Text, 14 Test anspruchsvollste, 15–17 Bauart/Schema (Werkzeug). „✓“ heißt: kein Befund; Zweifel stehen in der letzten Spalte.

| Kennung | Lernziel | Rolle | Typ / Form / Antwort | Schema | Eigenprüfung 1–17 | Blindlösung | offene Zweifel |
|---|---|---|---|---|---|---|---|
| VT1B-155 | warum_gilt | Test | rueckwaerts / – / luecken | nein | ✓ | bestanden (1. Lauf) | – |
| VT1B-156 | warum_gilt | Korrektur | darstellung / – / luecken | nein | ✓ | bestanden (1. Lauf) | Lösungsweg nennt auch das Teilungsgesetz (Etappe 2); lösbar ohne es (Tage zählen). |
| VT1B-157 | warum_gilt | Korrektur | umkehr / umkehren / zahl | nein | ✓ | bestanden (2×; 2. Lauf nach Änderung): Erinnerungssatz a⁻ⁿ = 1/aⁿ (Etappe 1, Regel steht erst in Etappe 4) | – |
| VT1B-158 | warum_gilt | Sicherung | begruenden / – / auswahl | nein | ✓ | bestanden (1. Lauf) | – |
| VT1B-159 | warum_gilt | Sicherung | mehrschritt / – / luecken | ja | ✓ | bestanden (2×), danach geändert: rechte Seite „= 4²“ entfernt; vierte Lücke: Ergebnis als Potenz von 4, Exponent 2 | – |
| VT1B-160 | exponent_und_potenz | Test | rueckwaerts / – / luecken | nein | ✓ | bestanden (2×; 2. Lauf nach Änderung): Test: Teil 2 ohne a⁻ⁿ = 1/aⁿ umgebaut – „welche Potenz von 10 ist 4ᵏ · 25ᵏ“, Lösung jetzt [−2; −4] statt [−2; 10000]; kein Erklärsatz im Test | – |
| VT1B-161 | exponent_und_potenz | Korrektur | darstellung / – / luecken | nein | ✓ | bestanden (2×; 2. Lauf nach Änderung): „Zehnerpotenz“ → „Potenz von 10“; Erinnerungssatz a⁻ⁿ = 1/aⁿ | – |
| VT1B-162 | exponent_und_potenz | Korrektur | umkehr / umkehren / zahl | nein | ✓ | bestanden (2×; 2. Lauf nach Änderung): Erinnerungssatz a⁻ⁿ = 1/aⁿ (Beispiel 3⁻² = 1/9) | „positive ganze Zahl b“ nötig (sonst auch −7). |
| VT1B-163 | exponent_und_potenz | Sicherung | begruenden / – / auswahl | nein | ✓ | bestanden (1. Lauf) | – |
| VT1B-164 | exponent_und_potenz | Sicherung | mehrschritt / – / luecken | ja | ✓ | bestanden (2×; 2. Lauf nach Änderung): „Zehnerpotenz“ → „Potenz von 10“ | Schema; Schablone „10 hoch □“ statt hochgestellter Lücke. |
| VT1B-165 | fehler_ganz | Test | fehler / fehler_detektiv / luecken | nein | ✓ | bestanden (1. Lauf) | Zeile 2 (4² = 2⁴) braucht Potenz einer Potenz (Etappe 3) – erlaubt, frühere Etappe. |
| VT1B-166 | fehler_ganz | Korrektur | darstellung / – / luecken | ja | ✓ | bestanden (1. Lauf) | Schema (Zahlenprobe vorgeschrieben). |
| VT1B-167 | fehler_ganz | Korrektur | umkehr / umkehren / zahl | nein | ✓ | bestanden (1. Lauf) | zweistufig rückwärts; Blindlösung abwarten. |
| VT1B-168 | fehler_ganz | Sicherung | begruenden / – / auswahl | nein | ✓ | bestanden (2×), danach geändert: Erinnerungssatz a⁻ⁿ = 1/aⁿ (z. B. 3⁻² = 1/9) ergänzt; die Klammer-Deutung bleibt der Prüfkern | – |
| VT1B-169 | fehler_ganz | Sicherung | darstellung / bruecke / zahl | nein | ✓ | bestanden (1. Lauf) | Teilen durch x⁻¹ gehört zu Etappe 2 (gleiche Basis) – frühere Etappe, erlaubt. |

## Was für das Prüfwerkzeug noch fehlt (außerhalb meines Ordners, nicht geändert)

- Eintrag in `inhalte/mathe-profi/vtest-1/auswahl.json`, Liste `einheiten`, Runde `1b`: Schlüssel `terme.potenzgesetze_ganzzahlig`, `verstehen` = die Lernziele oben, mit Begründung.
