# Bericht Welle 3 (Kind 2, Klasse 8) – `gleichungen.ungleichungen`

Kennungen VT1B-170 bis VT1B-189 (20 Aufgaben, je Lernziel 1 Test + 2 Korrektur + 2 Sicherung). Nichts eingespielt. Quelltext `th_gleichungen_ungleichungen.py`, Daten `gleichungen.ungleichungen.json`, Blind-Eingabe `blind-welle3-gleichungen.ungleichungen.md`.

## Auswahl der Lernziele

7 Lernziele (umformen, umdrehen, klammern, intervall, pruefen, grafisch, sachaufgabe) → ⌈7/2⌉ = 4: **umdrehen, intervall, pruefen, sachaufgabe** (Muster RVRVVRV, kein RR, kein VVV). Abweichend von den ungeraden Plätzen gewählt: `umdrehen` ist die Kernentscheidung der Einheit (Zeichen umdrehen), `grafisch` braucht ein gezeichnetes Bild und bleibt Rechnen; `umformen` und `klammern` sind Verfahren. Die Einheit steht nicht in `vtest-1/auswahl.json` (kein Vorschlag).

## Wortlisten (Vorgabe 1, aus den Erklärungen der Etappen)

- **umformen (1):** Ungleichung (Vergleich mit <, >, ≤, ≥), <, x; „wie eine Gleichung lösen“.
- **umdrehen (2):** ≤ (höchstens), ≥ (mindestens), Zeichen umdrehen; Teilen durch negative Zahl.
- **klammern (3):** Klammer auflösen, x-Glied.
- **intervall (4):** Intervall, Grenze, ∞, „Klammer zeigt zur Zahl hin / weg“.
- **pruefen (5):** Probe, Grenze; „teste nahe der Grenze“.
- **grafisch (6):** Schnittpunkt, waagrecht (nicht benutzt).
- **sachaufgabe (7):** höchstens, mindestens, mehr als, weniger als, abrunden. „Aufrunden“ (187, 188) als Gegenteil von abrunden ohne eigene Erklärung; „angefangene Stunde“ (187) Alltagswort.
- Zusätzlich: „Zahlengerade“ kommt nicht mehr vor; „fest“ für Parameter wie in Welle 2.

## Angewandte Lehren (Urteile 1273/1275)

- Kein Ablenker mit richtigem Urteil oder richtigem Teilwert; Auswahl nur, wo die Möglichkeiten je für sich falsch sind (sonst Zahl oder Lücken).
- Richtige Möglichkeit nicht am Kartenwortlaut, an der Länge (Werkzeug) oder als einzige mit Begründung erkennbar.
- Kein bewertetes Feld wiederholt eine Zahl aus dem Text (Werkzeug für Zahl ≥ 10, von Hand für alle Felder).
- Test prüft die Entscheidung der Etappe (Umdrehen, Grenze dabei oder nicht, Auf- oder Abrunden, Faktor statt Prozent addieren), nicht nur Einsetzen.
- Wörter nur von der Karte oder als ein kurzer Satz in der Aufgabe; im Test nie die geprüfte Regel.


## Prüfläufe

- `bauen.py`: OK; ältere Einheiten byte-gleich.
- `gegenrechnung.py`: 0 Abweichungen; jede Zahl- und Lückenaufgabe dieser Einheit hat eine eigene Neuberechnung.
- `pruefen-aufgabentexte.py vtest-1b/gleichungen.ungleichungen.json`: OK.
- `tools/vtest_pruefen.py --runde 1b`: braucht den Eintrag der Einheit in `inhalte/mathe-profi/vtest-1/auswahl.json` (Runde 1b; außerhalb meines Ordners, nicht geändert). Mit einer ergänzten Kopie (`--auswahl /tmp/…`) ohne Fehler für diese Einheit.

## Blindlösung (Vorgabe 20)

1. Lauf (vom Koordinator veranlasst): alle Antworten wie Soll. Danach nach den Befunden geändert (Spalte „Blindlösung“); für die geänderten Aufgaben steht der 2. Lauf aus. Eingabe: `blind-welle3-gleichungen.ungleichungen.md` (neu erzeugt, ohne Lösungen).

## Tabelle je Aufgabe (Vorgabe 19)

Eigenprüfung 1–17 vom Verfasser einzeln durchgegangen; „✓“ = kein Befund, Zweifel in der letzten Spalte.

| Kennung | Lernziel | Rolle | Typ / Form / Antwort | Schema | Soll | Eigenprüfung 1–17 | Blindlösung | offene Zweifel |
|---|---|---|---|---|---|---|---|---|
| VT1B-170 | umdrehen | Test | parameter / – / luecken | nein | [-3, 10] | ✓ | bestanden (1. Lauf) | Parameter a vor x ist Stufe-3-Denken, auf der Karte nicht gezeigt; im Text erklärt („feste Zahl ungleich 0“). |
| VT1B-171 | umdrehen | Korrektur | umkehr / umkehren / zahl | nein | -17.5 | ✓ | bestanden (1. Lauf) | Antwort −17,5 (Komma-Eingabe). |
| VT1B-172 | umdrehen | Korrektur | mehrschritt / fehler_detektiv / luecken | nein | [2, -3] | ✓ | bestanden (1. Lauf) | – |
| VT1B-173 | umdrehen | Sicherung | begruenden / – / zahl | nein | 3 | ✓ | bestanden (1. Lauf), danach geändert: Auswahl → Zahl: bei wie vielen von fünf Ungleichungen hat die Lösung die Form „x < …“ (Soll 3); prüft das Umdrehen selbst | Begründungs-Auswahl; die richtige nennt das Teilen durch −4 nicht mit Kartenwortlaut („negative Zahl“) – Blindlesung bitte auf Erkennbarkeit achten. |
| VT1B-174 | umdrehen | Sicherung | mehrschritt / – / zahl | ja | -5 | ✓ | bestanden (1. Lauf), danach geändert: Schablone „x ≤ □“ verriet die Richtung → größte ganze Lösung von −6x + 5 > 29 (Soll −5) | – |
| VT1B-175 | intervall | Test | transfer / – / luecken | nein | [-4, -3] | ✓ | bestanden (1. Lauf) | – |
| VT1B-176 | intervall | Korrektur | umkehr / umkehren / zahl | nein | -13 | ✓ | bestanden (1. Lauf) | – |
| VT1B-177 | intervall | Korrektur | darstellung / – / zahl | nein | 6 | ✓ | bestanden (1. Lauf) | – |
| VT1B-178 | intervall | Sicherung | parameter / – / zahl | nein | 21 | ✓ | bestanden (1. Lauf), danach geändert: Parameter mit Randfall vereinfacht → k aus dem Intervall ]−∞; 3,5[ (Soll 21) | Parameter k mit zwei Grenzfällen; anspruchsvoll für Sicherung. |
| VT1B-179 | intervall | Sicherung | mehrschritt / – / zahl | ja | -4 | ✓ | bestanden (1. Lauf), danach geändert: Schablone „]□; ∞[“ verriet die Richtung → kleinste ganze Zahl der Lösungsmenge (Soll −4) | – |
| VT1B-180 | pruefen | Test | fehler / fehler_detektiv / luecken | nein | [2, 9] | ✓ | bestanden (1. Lauf) | – |
| VT1B-181 | pruefen | Korrektur | umkehr / umkehren / zahl | nein | 8 | ✓ | bestanden (1. Lauf) | – |
| VT1B-182 | pruefen | Korrektur | einkleidung / bruecke / zahl | nein | 54 | ✓ | bestanden (1. Lauf) | – |
| VT1B-183 | pruefen | Sicherung | begruenden / – / zahl | nein | 5 | ✓ | bestanden (1. Lauf), danach geändert: Auswahl → Zahl: welche ganze Zahl nahe der Grenze zeigt Sams Fehler (Soll 5) | Auswahl ohne Bindewort; jede Möglichkeit mit eigener (falscher) Begründung. |
| VT1B-184 | pruefen | Sicherung | mehrschritt / – / zahl | ja | 4 | ✓ | bestanden (1. Lauf) | – |
| VT1B-185 | sachaufgabe | Test | transfer / – / luecken | nein | [4, 5] | ✓ | bestanden (1. Lauf) | – |
| VT1B-186 | sachaufgabe | Korrektur | einkleidung / – / zahl | ja | 15 | ✓ | bestanden (1. Lauf) | – |
| VT1B-187 | sachaufgabe | Korrektur | darstellung / – / zahl | nein | 4 | ✓ | bestanden (1. Lauf), danach geändert: „angefangene Stunde“ doppeldeutig → „rechnet nur ganze Stunden ab; wie viele mindestens“ | „Ab wie vielen Stunden … mehr als“ verlangt Aufrunden – bewusst Gegenstück zur Karte (abrunden bei höchstens). |
| VT1B-188 | sachaufgabe | Sicherung | transfer / – / zahl | nein | 13 | ✓ | bestanden (1. Lauf) | 188 (Aufrunden bei „mindestens“): belassen; die Sicherung prüft gewollt das Gegenstück zur Karte (dort Abrunden bei „höchstens“), lösbar mit 12x ≥ 150 und Probe. |
| VT1B-189 | sachaufgabe | Sicherung | umkehr / umkehren / zahl | nein | 0.72 | ✓ | bestanden (1. Lauf) | – |
