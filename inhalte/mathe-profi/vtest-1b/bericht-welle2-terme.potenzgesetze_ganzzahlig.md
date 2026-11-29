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
- Zusätzlich benutzt, als Vorwissen angenommen: Zehnerpotenz (Kl. 6), Würfel/Volumen (161), „sich verdreifachen“ (156), Klammer bei negativer Basis −2⁻² gegen (−2)⁻² (168, Kl. 7: −2² gegen (−2)²). Erklärsätze nach Vorgabe 1 waren nicht nötig.

## Prüfläufe (Stand dieses Commits)

- `python3 -I inhalte/mathe-profi/vtest-1b/bauen.py` endet mit OK; die älteren Einheiten (`bruch.prozent`, `gleichungen.bruch`, `terme.potenzgesetze`, `zahlen.potenzen_zehner`, `messen.flaechen_vielecke`) und der Vorrat bleiben byte-gleich.
- `python3 -I inhalte/mathe-profi/vtest-1b/gegenrechnung.py`: 0 Abweichungen; jede neue Zahl- und Lückenaufgabe hat dort eine eigene Neuberechnung (Brute-Force über Bruchzahlen bzw. Exponenten).
- `python3 -I inhalte/mathe-profi/pruefen-aufgabentexte.py vtest-1b/<einheit>.json`: 0 auffällig.
- `python3 tools/vtest_pruefen.py --runde 1b`: **ohne Zusatz nicht grün**, weil die drei Welle-2-Einheiten nicht in `inhalte/mathe-profi/vtest-1/auswahl.json` stehen (Runde 1b) und `gleichungen.formeln` nicht in `inhalte/plan/rollend-einheiten.json` steht. Beide Dateien liegen außerhalb meines Ordners; ich habe sie nicht geändert. Mit Kopien in `/tmp` (Auswahl um die drei Einheiten ergänzt, Plan um `gleichungen.formeln` mit id 4 und den fünf Etappen) meldet das Werkzeug „OK – keine Fehler“: `python3 tools/vtest_pruefen.py --runde 1b --auswahl /tmp/vt2/auswahl.json --plan /tmp/vt2/plan.json`. Die nötigen Einträge stehen im Schlussabschnitt.

## Blindlösung (Vorgabe 20)

**Nicht durchgeführt.** In meiner Umgebung gibt es kein Werkzeug, mit dem ich einen Unter-Helfer starten kann. Damit die Blindlösung ohne Vorarbeit gemacht werden kann, liegt `blind-welle2-<einheit>.md` bei: nur die Erklärungstexte der Lernkarte (alle Etappen) und je Aufgabe Text, Antwortform und Möglichkeiten – ohne Lösung, Lösungsweg, Fehlbilder und Rolle. Die Spalte „Blindlösung“ unten ist darum offen. Was ich selbst als Verfasser geprüft habe (keine Blindlösung!), steht in der Spalte „Eigenprüfung 1–17“.

## Kennzeichen `schema`

Die Aufträge nennen `schema: true`. Das Prüfwerkzeug (`tools/vtest_pruefen.py`, V18) und vtest-1a verlangen die Werte `ja`/`nein`; darum steht in den JSON-Dateien `"schema": "ja"` bzw. `"nein"` bei jeder Welle-2-Aufgabe. `bauen.py` prüft: höchstens eine `ja` je Lernziel, nie der Test.

## Tabelle je Aufgabe (Vorgabe 19)

Eigenprüfung 1–17 = vom Verfasser einzeln durchgegangen: 1 Wörter (Liste oben), 2 kein Widerspruch zur Karte, 3 Variable eingeführt, 4 keine fremde Darstellung, 5 ≤ 4 Angaben je Block, 6 Sachlage möglich, 7 Zahlenbereich genannt, 8 Modell vollständig, 9 Frage trifft das Gemeinte, 10 Auswahl genau eine richtig/Ablenker ohne richtiges Urteil, 11 keine zu allgemeinen Sätze, 12 Fehlbild = Rechnung (Werkzeug), 13 Antwort nicht im Text, 14 Test anspruchsvollste, 15–17 Bauart/Schema (Werkzeug). „✓“ heißt: kein Befund; Zweifel stehen in der letzten Spalte.

| Kennung | Lernziel | Rolle | Typ / Form / Antwort | Schema | Eigenprüfung 1–17 | Blindlösung | offene Zweifel |
|---|---|---|---|---|---|---|---|
| VT1B-155 | warum_gilt | Test | rueckwaerts / – / luecken | nein | ✓ | offen (kein Unter-Helfer) | – |
| VT1B-156 | warum_gilt | Korrektur | darstellung / – / luecken | nein | ✓ | offen (kein Unter-Helfer) | Lösungsweg nennt auch das Teilungsgesetz (Etappe 2); lösbar ohne es (Tage zählen). |
| VT1B-157 | warum_gilt | Korrektur | umkehr / umkehren / zahl | nein | ✓ | offen (kein Unter-Helfer) | – |
| VT1B-158 | warum_gilt | Sicherung | begruenden / – / auswahl | nein | ✓ | offen (kein Unter-Helfer) | – |
| VT1B-159 | warum_gilt | Sicherung | mehrschritt / – / luecken | ja | ✓ | offen (kein Unter-Helfer) | Schema (mit Werten nachrechnen); nah am Bestand „Berechne 3⁻¹ · 3³ mit Werten“. |
| VT1B-160 | exponent_und_potenz | Test | rueckwaerts / – / luecken | nein | ✓ | offen (kein Unter-Helfer) | Lücke 2: 1/10000 – große Zahl, Eingabe prüfen. |
| VT1B-161 | exponent_und_potenz | Korrektur | darstellung / – / luecken | nein | ✓ | offen (kein Unter-Helfer) | – |
| VT1B-162 | exponent_und_potenz | Korrektur | umkehr / umkehren / zahl | nein | ✓ | offen (kein Unter-Helfer) | „positive ganze Zahl b“ nötig (sonst auch −7). |
| VT1B-163 | exponent_und_potenz | Sicherung | begruenden / – / auswahl | nein | ✓ | offen (kein Unter-Helfer) | – |
| VT1B-164 | exponent_und_potenz | Sicherung | mehrschritt / – / luecken | ja | ✓ | offen (kein Unter-Helfer) | Schema; Schablone „10 hoch □“ statt hochgestellter Lücke. |
| VT1B-165 | fehler_ganz | Test | fehler / fehler_detektiv / luecken | nein | ✓ | offen (kein Unter-Helfer) | Zeile 2 (4² = 2⁴) braucht Potenz einer Potenz (Etappe 3) – erlaubt, frühere Etappe. |
| VT1B-166 | fehler_ganz | Korrektur | darstellung / – / luecken | ja | ✓ | offen (kein Unter-Helfer) | Schema (Zahlenprobe vorgeschrieben). |
| VT1B-167 | fehler_ganz | Korrektur | umkehr / umkehren / zahl | nein | ✓ | offen (kein Unter-Helfer) | zweistufig rückwärts; Blindlösung abwarten. |
| VT1B-168 | fehler_ganz | Sicherung | begruenden / – / auswahl | nein | ✓ | offen (kein Unter-Helfer) | Schreibweise −2⁻² muss das Kind kennen (Konvention); keine Erklärung im Text, weil sie die Antwort verriete. |
| VT1B-169 | fehler_ganz | Sicherung | darstellung / bruecke / zahl | nein | ✓ | offen (kein Unter-Helfer) | Teilen durch x⁻¹ gehört zu Etappe 2 (gleiche Basis) – frühere Etappe, erlaubt. |

## Was für das Prüfwerkzeug noch fehlt (außerhalb meines Ordners, nicht geändert)

- Eintrag in `inhalte/mathe-profi/vtest-1/auswahl.json`, Liste `einheiten`, Runde `1b`: Schlüssel `terme.potenzgesetze_ganzzahlig`, `verstehen` = die Lernziele oben, mit Begründung.
