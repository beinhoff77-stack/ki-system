# VT3-Ergänzung (VT3-127 bis 176)

Neue Verstehens-Aufgaben für Lernziele ohne Verstehens-Aufgaben in den Runden 1a, 1b, 2 und 3 (VT3-001..126). Nichts eingespielt, `tools/vtest_sql.py` unberührt.

| Thema | Lernziele | Aufgaben | Kennungen |
|---|---|---|---|
| gleichungen.formeln | zwei_schritte, einsetzen | 10 | VT3-127..136 |
| zahlen.ganz | deuten, ordnen, schriftlich_plus_minus, umkehraufgabe, sach | 25 | VT3-137..161 |
| zahlen.potenzen_basis | berechnen, vertauschen, negativ | 15 | VT3-162..176 |
| terme.umformen_teil2 | nicht bearbeitet | 0 | - |

Je Lernziel: 1 Test (Stufe 3), 2 Korrektur, 2 Sicherung.

## Prüfung
- `python3 -I bauen.py` (baut die JSONs, feste Prüfungen), `gegenrechnung.py` (unabhängige Werte, 0 Abweichungen), `tools/vtest_pruefen.py --runde 3`, `pruefen-aufgabentexte.py vtest-3`.
- `pruefung-<thema>.md`: eigene Tabelle zu Punkten 1-17 (Autor-Selbstprüfung, gleiche Blickrichtung wie der Autor).
- Textlast-Regel: höchstens etwa drei kurze Sätze vor der Frage, keine Platzhalter im Fließtext, Rechenschritte je Zeile.

## Offen
- Blind-Lösung (Punkt 20) NICHT gemacht: Unterhelfer ohne Zugang. Pakete in `blind/`, Auswertung mit `blind_auswerten.py <antworten.json>` (meldet auch "zweimal gelesen").
- App: `.lern-frage` (style.css) hat kein `white-space: pre-line`, die Zeilenumbrüche in den Texten würden sonst zusammenfallen.
- Prüfwerkzeug: `ergaenzung`-Einträge in `vtest-1/auswahl.json` (Runde 3) werden von `tools/vtest_pruefen.py` anders geprüft.
