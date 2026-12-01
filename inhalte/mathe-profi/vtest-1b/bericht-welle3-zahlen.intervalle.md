# Bericht Welle 3 (Kind 2, Klasse 8) – `zahlen.intervalle`

Kennungen VT1B-190 bis VT1B-199 (10 Aufgaben, je Lernziel 1 Test + 2 Korrektur + 2 Sicherung). Nichts eingespielt. Quelltext `th_zahlen_intervalle.py`, Daten `zahlen.intervalle.json`, Blind-Eingabe `blind-welle3-zahlen.intervalle.md`.

## Auswahl der Lernziele

4 Lernziele (lesen, schreiben, enthalten, beurteilen) → ⌈4/2⌉ = 2: **schreiben, beurteilen** (Muster RVRV). `schreiben` verlangt die Entscheidung „Grenze dabei oder nicht“ aus einer Angabe in Worten, `beurteilen` das Gegenbeispiel; `lesen` und `enthalten` sind die Grundlagen dafür. Die Einheit steht nicht in `vtest-1/auswahl.json` (kein Vorschlag). Laut `themenliste.json` hat die Einheit für das Gymnasium keinen eigenen Lehrplansatz (Lernbereich M8 2); das ist im Feld `lehrplan` vermerkt.

## Wortlisten (Vorgabe 1, aus den Erklärungen der Etappen)

- **lesen (1):** Intervall (lückenloser Zahlenbereich), [3; 6[, Grenze; „Klammer zeigt zur Zahl hin / weg“.
- **schreiben (2):** ∞ (unendlich), x ≥ 140; bei ∞ und −∞ Klammer nach außen.
- **enthalten (3):** ]1; 3], einschließlich; „nicht nur ganze Zahlen“.
- **beurteilen (4):** Gegenbeispiel, [0; 4[.
- Nach der Blindlösung: Zählen ganzer Zahlen und „einschließlich“ gehören zur Etappe `enthalten` (3). Darum steht in 191, 192, 193, 194 (nicht im Test) der Erinnerungssatz „Eine Zahl gehört zum Intervall, wenn sie zwischen den Grenzen liegt; liegt sie genau auf einer Grenze, entscheidet die Klammer.“; der Test 190 fragt nur noch nach Grenzen und Klammern (Code 1 = gehört dazu, 0 = nicht).
- Zusätzlich benutzt: „mindestens“, „höchstens“, „jünger als“, „über“ (Alltagswörter; „über 1“ steht auf der Karte enthalten), „Bruch mit dem Nenner 2“ (Klasse 6). Keine Aufgabe verlangt das Lösen einer Ungleichung, weil die Einheit vor `gleichungen.ungleichungen` steht.

## Angewandte Lehren (Urteile 1273/1275)

- Kein Ablenker mit richtigem Urteil oder richtigem Teilwert; Auswahl nur, wo die Möglichkeiten je für sich falsch sind (sonst Zahl oder Lücken).
- Richtige Möglichkeit nicht am Kartenwortlaut, an der Länge (Werkzeug) oder als einzige mit Begründung erkennbar.
- Kein bewertetes Feld wiederholt eine Zahl aus dem Text (Werkzeug für Zahl ≥ 10, von Hand für alle Felder).
- Test prüft die Entscheidung der Etappe (Umdrehen, Grenze dabei oder nicht, Auf- oder Abrunden, Faktor statt Prozent addieren), nicht nur Einsetzen.
- Wörter nur von der Karte oder als ein kurzer Satz in der Aufgabe; im Test nie die geprüfte Regel.


## Prüfläufe

- `bauen.py`: OK; ältere Einheiten byte-gleich.
- `gegenrechnung.py`: 0 Abweichungen; jede Zahl- und Lückenaufgabe dieser Einheit hat eine eigene Neuberechnung.
- `pruefen-aufgabentexte.py vtest-1b/zahlen.intervalle.json`: OK.
- `tools/vtest_pruefen.py --runde 1b`: braucht den Eintrag der Einheit in `inhalte/mathe-profi/vtest-1/auswahl.json` (Runde 1b; außerhalb meines Ordners, nicht geändert). Mit einer ergänzten Kopie (`--auswahl /tmp/…`) ohne Fehler für diese Einheit.

## Blindlösung (Vorgabe 20)

1. Lauf (vom Koordinator veranlasst): alle Antworten wie Soll. Danach nach den Befunden geändert (Spalte „Blindlösung“); für die geänderten Aufgaben steht der 2. Lauf aus. Eingabe: `blind-welle3-zahlen.intervalle.md` (neu erzeugt, ohne Lösungen).

Nach Urteil 1284 geändert (Blindlauf der Endfassung bestanden (30.11., Werkstatt-Nachricht 1285; Urteil 1288)): 190 und 195.

- **190 (Test „schreiben“):** Der Test prüfte mit 12/1/48/0 nur Grenzen und Zugehörigkeit; die Klammer-Schreibweise stand erklärt im Text. Jetzt wählt das Kind das Intervall selbst aus vier gleich gebauten Schreibweisen in Monaten: [12; 48[ (richtig), ]12; 48] (beide Klammern verkehrt), [12; 48] (48 mitgezählt), [1; 4[ (Jahre statt Monate). Ein Antwortformat, in dem das Kind die Klammern selbst setzt, gibt es im Bestand nicht (zahlen.intervalle: 139 Auswahl, 45 Zahl, 1 Markierung; „schreiben“ im Bestand immer als Auswahl aus vier Intervallen). **Festlegung: Bei dieser Intervall-Auswahl zählt nur das ganze Intervall als Urteil.** Jeder Ablenker enthält genau einen typischen Fehler (Klammerrichtung, Grenze „jünger als“, Einheit); dass ein Ablenker dabei andere Teile richtig hat (z. B. die Grenzen 12 und 48), ist kein Teilurteil, das bewertet wird – gewählt wird nur die vollständige Schreibweise. Erklärt wird im Text nichts zur Klammer.
- **195 (Test „beurteilen“):** „Die Aussage ist trotzdem falsch“ gab das Urteil vor. Jetzt prüft das Kind die Aussage selbst und gibt zwei Anzahlen an: ganze Gegenbeispiele (0) und Gegenbeispiele unter den halben Zahlen (1, nämlich 9/2). Wer die Aussage für richtig hält, trägt 0 und 0 ein; die zweite Lücke stimmt nur mit dem richtigen Urteil. Kein Ja/Nein-Format.

## Tabelle je Aufgabe (Vorgabe 19)

Eigenprüfung 1–17 vom Verfasser einzeln durchgegangen; „✓“ = kein Befund, Zweifel in der letzten Spalte.

| Kennung | Lernziel | Rolle | Typ / Form / Antwort | Schema | Soll | Eigenprüfung 1–17 | Blindlösung | offene Zweifel |
|---|---|---|---|---|---|---|---|---|
| VT1B-190 | schreiben | Test | darstellung / – / auswahl | nein | [12; 48[ (Index 2) | ✓ | bestanden (1. Lauf), danach geändert: Test zählte ganze Zahlen (Etappe enthalten) → Grenzen und Zugehörigkeit als Lücken; nach Urteil 1284 geändert (Blindlauf der Endfassung bestanden (30.11., Werkstatt-Nachricht 1285; Urteil 1288)): Intervall selbst aus vier Schreibweisen in Monaten wählen | Nur das ganze Intervall zählt als Urteil (siehe oben). |
| VT1B-191 | schreiben | Korrektur | mehrschritt / fehler_detektiv / luecken | nein | [3, 9] | ✓ | bestanden (1. Lauf), danach geändert: „einschließlich“ entfernt, Erinnerungssatz zur Zugehörigkeit ergänzt | „x ≤ 8“ in Zeile 1 nutzt das Zeichen ≤ (Karte schreiben: x ≥ 140). |
| VT1B-192 | schreiben | Korrektur | umkehr / umkehren / zahl | nein | 3 | ✓ | bestanden (1. Lauf), danach geändert: Erinnerungssatz zur Zugehörigkeit ergänzt | – |
| VT1B-193 | schreiben | Sicherung | transfer / – / zahl | nein | 2 | ✓ | bestanden (1. Lauf), danach geändert: „ganzes Alter“ mehrdeutig und Schnitt zweier Intervalle → eine Gruppe, fünf Altersangaben prüfen (Soll 2), Erinnerungssatz | – |
| VT1B-194 | schreiben | Sicherung | darstellung / – / zahl | ja | 10 | ✓ | bestanden (1. Lauf), danach geändert: Erinnerungssatz zur Zugehörigkeit ergänzt | – |
| VT1B-195 | beurteilen | Test | begruenden / – / luecken | nein | [0, 1] | ✓ | bestanden (1. Lauf); nach Urteil 1284 geändert (Blindlauf der Endfassung bestanden (30.11., Werkstatt-Nachricht 1285; Urteil 1288)): Urteil nicht mehr vorgegeben, Anzahl ganzer und halber Gegenbeispiele | „halbe Zahlen“ im Text erklärt (Brüche mit dem Nenner 2, die keine ganzen Zahlen sind). |
| VT1B-196 | beurteilen | Korrektur | umkehr / umkehren / zahl | nein | -1 | ✓ | bestanden (1. Lauf) | – |
| VT1B-197 | beurteilen | Korrektur | darstellung / – / zahl | nein | 2 | ✓ | bestanden (1. Lauf) | – |
| VT1B-198 | beurteilen | Sicherung | begruenden / – / zahl | nein | 0.5 | ✓ | bestanden (1. Lauf) | Zahl 0,5 als Gegenbeispiel; Komma-Eingabe. |
| VT1B-199 | beurteilen | Sicherung | mehrschritt / – / zahl | ja | 8 | ✓ | bestanden (1. Lauf) | – |
