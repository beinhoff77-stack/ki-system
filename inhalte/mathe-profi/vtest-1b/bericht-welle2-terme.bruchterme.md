# Bericht Welle 2 (Kind 2, Klasse 8) – `terme.bruchterme`

Kennungen VT1B-120 bis VT1B-139 (20 Aufgaben, je Lernziel 1 Test + 2 Korrektur + 2 Sicherung). Nichts eingespielt. Quelltext `th_terme_bruchterme.py`, Daten `terme.bruchterme.json`, Blind-Eingabe `blind-welle2-terme.bruchterme.md`.

## Auswahl der Lernziele

7 Lernziele (definitionsmenge, termwert, kuerzen, erweitern, addieren, multiplizieren, fehler_finden) → ⌈7/2⌉ = 4. Wie bei gleichungen.bruch die ungeraden Plätze (Muster VRVRVRV; das Werkzeug verbietet RR und VVV, bei ungeradem n ist das Muster damit festgelegt): **definitionsmenge, kuerzen, addieren, fehler_finden**. Die Einheit steht nicht in `vtest-1/auswahl.json`, es gibt also keinen Vorschlag zum Abgleichen.

## Wortlisten (Vorgabe 1, aus den Erklärungen der Etappen)

- **definitionsmenge (Etappe 1):** Bruchterm (Bruch mit x im Nenner), Nenner, Definitionsmenge D (alle Zahlen, die man für x einsetzen darf), ℚ \ {2} (alle Bruchzahlen außer der 2), verboten, „jeden Nenner gleich 0 setzen“, Zähler (Kl. 6). Merksatz: „Nenner darf nie 0 sein“.
- **termwert (2):** Termwert, T(26), nicht definiert.
- **kuerzen (3):** Faktor, ausklammern, Kürzen (oben und unten durch denselben Faktor teilen), Summe, „für alle x außer −2“.
- **erweitern (4):** Erweitern.
- **addieren (5):** Hauptnenner (ein gemeinsamer Nenner für alle Brüche), Zähler addieren; Merksatz „gleichnamig machen“.
- **multiplizieren (6):** Kehrbruch.
- **fehler_finden (7):** Gegenbeispiel, ≠, Einsetzen, Behauptung, Umformung.
- In den Aufgaben zusätzlich benutzt, als bekannt angenommen: Produkt, Quadrat x² (Kl. 7), „x² ist nie negativ“ (123), km/h (134), Punkt vor Strich. Erklärsatz nach Vorgabe 1 nach der Blindlösung in 123 („x² ist für jede Zahl größer als 0 oder gleich 0“); „gemeinsamer Nenner“ (133) ist das Wort der Karte für Hauptnenner. „Bruchzahl (auch negativ, ganz oder 0)“ steht wie in gleichungen.bruch bei jedem x.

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
| VT1B-120 | definitionsmenge | Test | parameter / – / luecken | nein | ✓ | bestanden (1. Lauf) | „feste Bruchzahl a“: Parameter ist Stoff der Karte nicht; im Bestand von gleichungen.bruch gleichartig. Im Test kein Erklärsatz. |
| VT1B-121 | definitionsmenge | Korrektur | einkleidung / bruecke / luecken | nein | ✓ | bestanden (1. Lauf) | Sachlage: bei x = 4 zahlt ein Kind allein 240 € – möglich, aber ungewohnt. „Mindestens ein Kind fährt mit“ steht im Text (sonst zweite Lesart x = 3). |
| VT1B-122 | definitionsmenge | Korrektur | mehrschritt / – / auswahl | ja | ✓ | bestanden (2×; 2. Lauf nach Änderung): doppeltes „x steht“ im Fragetext entfernt (Fehler in der Textbausteinkonstante) | Schema (D bestimmen). |
| VT1B-123 | definitionsmenge | Sicherung | begruenden / – / zahl | nein | ✓ | bestanden (2×), danach geändert: Auswahl → Zahl „Für wie viele Zahlen x ist 3/(x² + 1) nicht definiert?“ (Soll 0), Erinnerungssatz „x · x ist nie kleiner als 0“; keine Option wiederholt mehr den Satz | – |
| VT1B-124 | definitionsmenge | Sicherung | umkehr / umkehren / zahl | nein | ✓ | bestanden (2×; 2. Lauf nach Änderung): doppeltes „x steht“ entfernt | – |
| VT1B-125 | kuerzen | Test | rueckwaerts / – / luecken | nein | ✓ | bestanden (2×; 2. Lauf nach Änderung): doppeltes „x steht“ entfernt | Lücke 2: „nur 3/x ist definiert“ – Leser könnte 0 nennen; Fehlbild vorhanden. Für die Gegenprüfung: Die Aufgabe verlangt, x auszuklammern (x² + 4x = x(x + 4)); die Karte klammert nur Zahlen aus. Nach Absprache bleibt der Test so. |
| VT1B-126 | kuerzen | Korrektur | umkehr / umkehren / zahl | nein | ✓ | bestanden (1. Lauf) | „für alle diese x denselben Wert“ – ungewohnte Fragestellung, Blindlösung abwarten. |
| VT1B-127 | kuerzen | Korrektur | darstellung / – / auswahl | ja | ✓ | bestanden (1. Lauf) | Schema (ausklammern und vergleichen). |
| VT1B-128 | kuerzen | Sicherung | begruenden / – / auswahl | nein | ✓ | bestanden (1. Lauf) | Ablenker 2 („nichts dazugezählt“) liegt nah am Merksatz „nie aus Summen“ – gewollt als echte Fehlvorstellung; Gegenprüfung bitte ansehen. |
| VT1B-129 | kuerzen | Sicherung | mehrschritt / bruecke / luecken | nein | ✓ | bestanden (2×; 2. Lauf nach Änderung): doppeltes „x steht“ entfernt | „Zahl(en)“ in der Schablone; Lücke 1 hat nur ein Fehlbild. |
| VT1B-130 | addieren | Test | parameter / – / zahl | nein | ✓ | bestanden (1. Lauf) | Antwort 6 steht nicht im Text. |
| VT1B-131 | addieren | Korrektur | umkehr / umkehren / zahl | nein | ✓ | bestanden (1. Lauf) | „dessen Zähler eine Zahl ist“ ergänzt. |
| VT1B-132 | addieren | Korrektur | mehrschritt / – / luecken | ja | ✓ | bestanden (1. Lauf) | Schema (zusammenfassen). |
| VT1B-133 | addieren | Sicherung | begruenden / – / auswahl | nein | ✓ | bestanden (1. Lauf) | „gemeinsamer Nenner“ statt Hauptnenner (Karte: Hauptnenner = ein gemeinsamer Nenner). |
| VT1B-134 | addieren | Sicherung | einkleidung / bruecke / zahl | nein | ✓ | bestanden (1. Lauf) | Lösen von 24/x = 2 ist Bruchgleichung light; durch „18 : ? = 2“-Denken lösbar. |
| VT1B-135 | fehler_finden | Test | rueckwaerts / – / zahl | nein | ✓ | bestanden (1. Lauf) | Gleichung x² + 6 = x² + 6x aufstellen ist anspruchsvoll; durch Probieren auch findbar. |
| VT1B-136 | fehler_finden | Korrektur | mehrschritt / fehler_detektiv / luecken | nein | ✓ | bestanden (1. Lauf) | nah an der Karte (x = 0 passt zufällig), andere Zahlen. |
| VT1B-137 | fehler_finden | Korrektur | einkleidung / bruecke / zahl | nein | ✓ | bestanden (1. Lauf) | nah am Bestand („Kosten (8x + 16) €“), andere Zahlen und Sachlage. |
| VT1B-138 | fehler_finden | Sicherung | begruenden / – / auswahl | nein | ✓ | bestanden (1. Lauf) | – |
| VT1B-139 | fehler_finden | Sicherung | umkehr / – / zahl | ja | ✓ | bestanden (1. Lauf) | Schema (Ausnahme beim Kürzen). |

## Was für das Prüfwerkzeug noch fehlt (außerhalb meines Ordners, nicht geändert)

- Eintrag in `inhalte/mathe-profi/vtest-1/auswahl.json`, Liste `einheiten`, Runde `1b`: Schlüssel `terme.bruchterme`, `verstehen` = die Lernziele oben, mit Begründung.
