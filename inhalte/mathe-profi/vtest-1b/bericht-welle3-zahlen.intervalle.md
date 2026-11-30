# Bericht Welle 3 (Kind 2, Klasse 8) – `zahlen.intervalle`

Kennungen VT1B-190 bis VT1B-199 (10 Aufgaben, je Lernziel 1 Test + 2 Korrektur + 2 Sicherung). Nichts eingespielt. Quelltext `th_zahlen_intervalle.py`, Daten `zahlen.intervalle.json`, Blind-Eingabe `blind-welle3-zahlen.intervalle.md`.

## Auswahl der Lernziele

4 Lernziele (lesen, schreiben, enthalten, beurteilen) → ⌈4/2⌉ = 2: **schreiben, beurteilen** (Muster RVRV). `schreiben` verlangt die Entscheidung „Grenze dabei oder nicht“ aus einer Angabe in Worten, `beurteilen` das Gegenbeispiel; `lesen` und `enthalten` sind die Grundlagen dafür. Die Einheit steht nicht in `vtest-1/auswahl.json` (kein Vorschlag). Laut `themenliste.json` hat die Einheit für das Gymnasium keinen eigenen Lehrplansatz (Lernbereich M8 2); das ist im Feld `lehrplan` vermerkt.

## Wortlisten (Vorgabe 1, aus den Erklärungen der Etappen)

- **lesen (1):** Intervall (lückenloser Zahlenbereich), [3; 6[, Grenze; „Klammer zeigt zur Zahl hin / weg“.
- **schreiben (2):** ∞ (unendlich), x ≥ 140; bei ∞ und −∞ Klammer nach außen.
- **enthalten (3):** ]1; 3], einschließlich; „nicht nur ganze Zahlen“.
- **beurteilen (4):** Gegenbeispiel, [0; 4[.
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

Steht aus. Eingabe: `blind-welle3-zahlen.intervalle.md` (ohne Lösungen).

## Tabelle je Aufgabe (Vorgabe 19)

Eigenprüfung 1–17 vom Verfasser einzeln durchgegangen; „✓“ = kein Befund, Zweifel in der letzten Spalte.

| Kennung | Lernziel | Rolle | Typ / Form / Antwort | Schema | Soll | Eigenprüfung 1–17 | Blindlösung | offene Zweifel |
|---|---|---|---|---|---|---|---|---|
| VT1B-190 | schreiben | Test | darstellung / – / luecken | nein | [9, 14] | ✓ | steht aus | Test zählt ganze Altersjahre; die Entscheidung über die Grenzen steckt im Zählen. Alter „mit Bruchteilen“ ausdrücklich erlaubt. |
| VT1B-191 | schreiben | Korrektur | mehrschritt / fehler_detektiv / luecken | nein | [3, 9] | ✓ | steht aus | „x ≤ 8“ in Zeile 1 nutzt das Zeichen ≤ (Karte schreiben: x ≥ 140). |
| VT1B-192 | schreiben | Korrektur | umkehr / umkehren / zahl | nein | 3 | ✓ | steht aus | – |
| VT1B-193 | schreiben | Sicherung | transfer / – / luecken | nein | [11, 12] | ✓ | steht aus | – |
| VT1B-194 | schreiben | Sicherung | darstellung / – / zahl | ja | 10 | ✓ | steht aus | – |
| VT1B-195 | beurteilen | Test | begruenden / – / luecken | nein | [0, 9] | ✓ | steht aus | Gegenbeispiel 9/2 als Lücke „□/2“ (Bestand nutzt „□/□“). |
| VT1B-196 | beurteilen | Korrektur | umkehr / umkehren / zahl | nein | -1 | ✓ | steht aus | – |
| VT1B-197 | beurteilen | Korrektur | darstellung / – / zahl | nein | 2 | ✓ | steht aus | – |
| VT1B-198 | beurteilen | Sicherung | begruenden / – / zahl | nein | 0.5 | ✓ | steht aus | Zahl 0,5 als Gegenbeispiel; Komma-Eingabe. |
| VT1B-199 | beurteilen | Sicherung | mehrschritt / – / zahl | ja | 8 | ✓ | steht aus | – |
