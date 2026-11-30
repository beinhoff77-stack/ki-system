# Bericht Welle 3 (Kind 2, Klasse 8) – `bruch.prozent_grundwert`

Kennungen VT1B-200 bis VT1B-219 (20 Aufgaben, je Lernziel 1 Test + 2 Korrektur + 2 Sicherung). Nichts eingespielt. Quelltext `th_bruch_prozent_grundwert.py`, Daten `bruch.prozent_grundwert.json`, Blind-Eingabe `blind-welle3-bruch.prozent_grundwert.md`.

## Auswahl der Lernziele

8 Lernziele (faktor, vermehrt, vermindert, zurueck, prozentsatz, mehrfach, formel, argumente) → ⌈8/2⌉ = 4: **vermehrt, zurueck, mehrfach, argumente** (Muster RVRVRVRV). `formel` (Zinseszins mit Potenz) bleibt bewusst Rechnen: Die Potenzschreibweise qⁿ geht über die Pflicht der Prozentrechnung hinaus (Lehre „keine Vertiefungs-Lernziele als Pflicht-Test“); `argumente` steht im Lehrplantext („mathematische und außermathematische Argumente trennen“). Die Einheit ist Klasse 7 und dient Kind 2 als Wiederholung. Sie steht nicht in `vtest-1/auswahl.json` (kein Vorschlag).

## Wortlisten (Vorgabe 1, aus den Erklärungen der Etappen)

- **faktor (1):** % (Hundertstel), Grundwert (zählt als 100 %), Wachstumsfaktor.
- **vermehrt (2):** vermehrter Grundwert, · (Malzeichen).
- **vermindert (3):** Rabatt, verminderter Grundwert.
- **zurueck (4):** Mehrwertsteuer (meist 19 %), Nettopreis; „Teilen macht das Malnehmen rückgängig“.
- **prozentsatz (5):** Prozentsatz.
- **mehrfach (6):** Gesamtfaktor; „Prozentsätze nicht addieren“.
- **formel (7):** Zinseszins, q, K₀, Kₙ (nicht benutzt).
- **argumente (8):** mathematisches Argument, außermathematisch.
- Zusätzlich: „Gehalt“, „Eintrittskarte“, „Verein, Mitglieder“ (Alltagswörter). In 203 (Etappe vermehrt) steht „Prozentsatz“ (Etappe 5) – als Alltagswort ohne Erklärung; bei Bedarf durch „um dieselben Prozent“ ersetzen.

## Angewandte Lehren (Urteile 1273/1275)

- Kein Ablenker mit richtigem Urteil oder richtigem Teilwert; Auswahl nur, wo die Möglichkeiten je für sich falsch sind (sonst Zahl oder Lücken).
- Richtige Möglichkeit nicht am Kartenwortlaut, an der Länge (Werkzeug) oder als einzige mit Begründung erkennbar.
- Kein bewertetes Feld wiederholt eine Zahl aus dem Text (Werkzeug für Zahl ≥ 10, von Hand für alle Felder).
- Test prüft die Entscheidung der Etappe (Umdrehen, Grenze dabei oder nicht, Auf- oder Abrunden, Faktor statt Prozent addieren), nicht nur Einsetzen.
- Wörter nur von der Karte oder als ein kurzer Satz in der Aufgabe; im Test nie die geprüfte Regel.


## Prüfläufe

- `bauen.py`: OK; ältere Einheiten byte-gleich.
- `gegenrechnung.py`: 0 Abweichungen; jede Zahl- und Lückenaufgabe dieser Einheit hat eine eigene Neuberechnung.
- `pruefen-aufgabentexte.py vtest-1b/bruch.prozent_grundwert.json`: OK.
- `tools/vtest_pruefen.py --runde 1b`: braucht den Eintrag der Einheit in `inhalte/mathe-profi/vtest-1/auswahl.json` (Runde 1b; außerhalb meines Ordners, nicht geändert). Mit einer ergänzten Kopie (`--auswahl /tmp/…`) ohne Fehler für diese Einheit.

## Blindlösung (Vorgabe 20)

1. Lauf (vom Koordinator veranlasst): alle Antworten wie Soll. Danach nach den Befunden geändert (Spalte „Blindlösung“); für die geänderten Aufgaben steht der 2. Lauf aus. Eingabe: `blind-welle3-bruch.prozent_grundwert.md` (neu erzeugt, ohne Lösungen).

Nach Urteil 1284 geändert (Blindlauf der Endfassung bestanden (30.11., Werkstatt-Nachricht 1285; Urteil 1288)): 200 und 214.

- **200 (Test „vermehrt“):** Beide Felder waren nur mit Erhöhungsbeträgen lösbar. Neu ist eine mittlere Lücke „neuer Preis bei 250 €“ (300 €, Faktor 1,2), die dritte fragt, um wie viel die Händler-Regel dort zu niedrig liegt (30 €). Damit verlangt der Test den vermehrten Grundwert selbst.
- **214 (Fehler-Detektiv, Durchsicht aller Fehler-Detektive):** Zeile 1 war ein Satz („heben sich auf“), keine Rechnung. Jetzt sind alle drei Zeilen vollständige Gleichungen; nur Zeile 1 (100 % + 30 % − 30 % = 100 %) ist auf jedem Weg falsch, Zeile 2 und 3 rechnen richtig weiter. Die übrigen Fehler-Detektive der Welle 3 (172, 180, 191, 202, 209, 219) durchgesehen: Jede Zeile vor dem Fehler stimmt, die Fehlerzeile ist auf jedem zulässigen Rechenweg falsch, die Zeilen danach folgen richtig – unverändert.

## Tabelle je Aufgabe (Vorgabe 19)

Eigenprüfung 1–17 vom Verfasser einzeln durchgegangen; „✓“ = kein Befund, Zweifel in der letzten Spalte.

| Kennung | Lernziel | Rolle | Typ / Form / Antwort | Schema | Soll | Eigenprüfung 1–17 | Blindlösung | offene Zweifel |
|---|---|---|---|---|---|---|---|---|
| VT1B-200 | vermehrt | Test | parameter / – / luecken | nein | [100, 300, 30] | ✓ | bestanden (1. Lauf), danach geändert: Test nur Formel anwenden → Entscheidung Prozent oder fester Betrag [100; 30]; nach Urteil 1284 geändert (Blindlauf der Endfassung bestanden (30.11., Werkstatt-Nachricht 1285; Urteil 1288)): Lücke „neuer Preis bei 250 €“ ergänzt [100; 300; 30] | – |
| VT1B-201 | vermehrt | Korrektur | umkehr / umkehren / zahl | nein | 42 | ✓ | bestanden (1. Lauf) | – |
| VT1B-202 | vermehrt | Korrektur | mehrschritt / fehler_detektiv / luecken | nein | [2, 477] | ✓ | bestanden (1. Lauf) | – |
| VT1B-203 | vermehrt | Sicherung | transfer / – / zahl | nein | 34 | ✓ | bestanden (1. Lauf), danach geändert: gehörte zu Etappe prozentsatz → zwei Vereine mit verschiedenen Grundwerten vergleichen (Soll 34), ohne „Prozentsatz“ | Wort „Prozentsatz“ ist erst in Etappe 5 erklärt; Aufgabe gehört zu Etappe 2. |
| VT1B-204 | vermehrt | Sicherung | darstellung / – / zahl | ja | 80 | ✓ | bestanden (1. Lauf) | – |
| VT1B-205 | zurueck | Test | rueckwaerts / – / luecken | nein | [48, 3] | ✓ | bestanden (1. Lauf) | – |
| VT1B-206 | zurueck | Korrektur | umkehr / – / zahl | ja | 60 | ✓ | bestanden (1. Lauf) | – |
| VT1B-207 | zurueck | Korrektur | darstellung / – / zahl | nein | 80 | ✓ | bestanden (1. Lauf) | – |
| VT1B-208 | zurueck | Sicherung | begruenden / – / auswahl | nein | Er war 50 €, denn 60 € sind 120 % des Preises vorher. | ✓ | bestanden (1. Lauf) | Begründungs-Auswahl; jede Möglichkeit nennt einen eigenen Preis und einen eigenen Grund, nur die richtige stimmt in beidem. |
| VT1B-209 | zurueck | Sicherung | mehrschritt / fehler_detektiv / luecken | nein | [2, 90] | ✓ | bestanden (1. Lauf) | – |
| VT1B-210 | mehrfach | Test | parameter / – / luecken | nein | [25, 4] | ✓ | bestanden (1. Lauf) | 210 (Faktor rückwärts, Test): belassen; 1 : 0,8 = 1,25 ist Teilen durch den Faktor wie in Etappe „zurueck“, also mit Kartenmitteln lösbar. |
| VT1B-211 | mehrfach | Korrektur | darstellung / – / zahl | nein | 21 | ✓ | bestanden (1. Lauf), danach geändert: brauchte Umkehrung des Quadrierens → vorwärts: zweimal 10 % ergibt insgesamt 21 % | – |
| VT1B-212 | mehrfach | Korrektur | mehrschritt / – / zahl | ja | 0 | ✓ | bestanden (1. Lauf) | Soll 0 € (Preis wieder gleich) – gewollt, Schema-Aufgabe. |
| VT1B-213 | mehrfach | Sicherung | begruenden / – / zahl | nein | 3 | ✓ | bestanden (1. Lauf) | – |
| VT1B-214 | mehrfach | Sicherung | mehrschritt / fehler_detektiv / luecken | nein | [1, 364] | ✓ | bestanden (1. Lauf); nach Urteil 1284 geändert (Blindlauf der Endfassung bestanden (30.11., Werkstatt-Nachricht 1285; Urteil 1288)): Zeilen als vollständige Gleichungen | – |
| VT1B-215 | argumente | Test | begruenden / – / luecken | nein | [40, 32] | ✓ | bestanden (1. Lauf) | – |
| VT1B-216 | argumente | Korrektur | einkleidung / bruecke / zahl | nein | 36 | ✓ | bestanden (1. Lauf), danach geändert: brauchte Umkehrung des Quadrierens → Werbung „zweimal 20 % = 40 %“ nachrechnen (Soll 36) | – |
| VT1B-217 | argumente | Korrektur | darstellung / – / auswahl | ja | 50 € · 0,8 = 40 € | ✓ | bestanden (1. Lauf), danach geändert: Ablenker ohne Rechnung → vier gleich gebaute Rechnungen, nur eine passt zum gezahlten Preis | Auswahl „mathematisches Argument“ ist Schema (Begriff der Karte); die richtige ist als einzige Rechnung erkennbar – das ist der Lerninhalt. |
| VT1B-218 | argumente | Sicherung | begruenden / – / zahl | nein | 90 | ✓ | bestanden (1. Lauf) | – |
| VT1B-219 | argumente | Sicherung | mehrschritt / fehler_detektiv / luecken | nein | [2, 396] | ✓ | bestanden (1. Lauf) | – |
