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

Steht aus. Eingabe: `blind-welle3-gleichungen.ungleichungen.md` (ohne Lösungen).

## Tabelle je Aufgabe (Vorgabe 19)

Eigenprüfung 1–17 vom Verfasser einzeln durchgegangen; „✓“ = kein Befund, Zweifel in der letzten Spalte.

| Kennung | Lernziel | Rolle | Typ / Form / Antwort | Schema | Soll | Eigenprüfung 1–17 | Blindlösung | offene Zweifel |
|---|---|---|---|---|---|---|---|---|
| VT1B-170 | umdrehen | Test | parameter / – / luecken | nein | [-3, 10] | ✓ | steht aus | Parameter a vor x ist Stufe-3-Denken, auf der Karte nicht gezeigt; im Text erklärt („feste Zahl ungleich 0“). |
| VT1B-171 | umdrehen | Korrektur | umkehr / umkehren / zahl | nein | -17.5 | ✓ | steht aus | Antwort −17,5 (Komma-Eingabe). |
| VT1B-172 | umdrehen | Korrektur | mehrschritt / fehler_detektiv / luecken | nein | [2, -3] | ✓ | steht aus | – |
| VT1B-173 | umdrehen | Sicherung | begruenden / – / auswahl | nein | Umgedreht wird, weil beide Seiten durch die Zahl −4 geteilt werden. | ✓ | steht aus | Begründungs-Auswahl; die richtige nennt das Teilen durch −4 nicht mit Kartenwortlaut („negative Zahl“) – Blindlesung bitte auf Erkennbarkeit achten. |
| VT1B-174 | umdrehen | Sicherung | mehrschritt / – / zahl | ja | -4 | ✓ | steht aus | – |
| VT1B-175 | intervall | Test | transfer / – / luecken | nein | [-4, -3] | ✓ | steht aus | – |
| VT1B-176 | intervall | Korrektur | umkehr / umkehren / zahl | nein | -13 | ✓ | steht aus | – |
| VT1B-177 | intervall | Korrektur | darstellung / – / zahl | nein | 6 | ✓ | steht aus | – |
| VT1B-178 | intervall | Sicherung | parameter / – / luecken | nein | [15, 16] | ✓ | steht aus | Parameter k mit zwei Grenzfällen; anspruchsvoll für Sicherung. |
| VT1B-179 | intervall | Sicherung | mehrschritt / – / zahl | ja | -5 | ✓ | steht aus | – |
| VT1B-180 | pruefen | Test | fehler / fehler_detektiv / luecken | nein | [2, 9] | ✓ | steht aus | – |
| VT1B-181 | pruefen | Korrektur | umkehr / umkehren / zahl | nein | 8 | ✓ | steht aus | – |
| VT1B-182 | pruefen | Korrektur | einkleidung / bruecke / zahl | nein | 54 | ✓ | steht aus | – |
| VT1B-183 | pruefen | Sicherung | begruenden / – / auswahl | nein | Sie zeigt nur, dass 10 eine Lösung ist; ob die Grenze 4 stimmt, sieht man erst an Zahlen wie 4 und 5. | ✓ | steht aus | Auswahl ohne Bindewort; jede Möglichkeit mit eigener (falscher) Begründung. |
| VT1B-184 | pruefen | Sicherung | mehrschritt / – / zahl | ja | 4 | ✓ | steht aus | – |
| VT1B-185 | sachaufgabe | Test | transfer / – / luecken | nein | [4, 5] | ✓ | steht aus | – |
| VT1B-186 | sachaufgabe | Korrektur | einkleidung / – / zahl | ja | 15 | ✓ | steht aus | – |
| VT1B-187 | sachaufgabe | Korrektur | darstellung / – / zahl | nein | 4 | ✓ | steht aus | „Ab wie vielen Stunden … mehr als“ verlangt Aufrunden – bewusst Gegenstück zur Karte (abrunden bei höchstens). |
| VT1B-188 | sachaufgabe | Sicherung | transfer / – / zahl | nein | 13 | ✓ | steht aus | Aufrunden bei „mindestens“ steht nicht auf der Karte; ist der Prüfkern der Sicherung. |
| VT1B-189 | sachaufgabe | Sicherung | umkehr / umkehren / zahl | nein | 0.72 | ✓ | steht aus | – |
