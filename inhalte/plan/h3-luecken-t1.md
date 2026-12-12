# Tranche 1: Etappe aufteilen nach bruch.brueche (Einheit 9)

Generator: `tools/h3_luecken_t1.py` (ohne Argument schreibt Dateien, `--pruefen` prüft, `--themen` zieht die Themen-Datei nach).
Pakete (`tools/tests/aus/`), je Probe, Einspielen, Rücknahme. Reihenfolge Einspielen: auf_a, auf_b, etappe. Rücknahme umgekehrt: etappe, dann auf_b/auf_a. Probe und Einspielen unterscheiden sich nur in der Zeile `v_probe`.

| Datei | Bytes | md5 (Anfang) |
|---|---|---|
| auf_a probe / einspielen / ruecknahme | 19467 / 19468 / 18319 | f316551b / 2fc2cfa5 / 08a7bb11 |
| auf_b probe / einspielen / ruecknahme | 15055 / 15056 / 13904 | efcec1dc / 2eb62f6d / 5c9addb3 |
| etappe probe / einspielen / ruecknahme | 16387 / 16388 / 12919 | 50be8229 / 1b3b1761 / 1f542c5e |

Aufgaben: 34 freigegebene Entwurfs-Aufgaben (S1 4, S2 9, S3 9, Bonus 2, Test 1, Korrektur 3, Sicherung 6). Fünf gesperrte Entwurfs-Aufgaben werden nicht übernommen.
Nachrechnen unabhängig (`tools/h3_nachweis/nw_aufteilen.py`): 39 von 39 Entwurfs-Aufgaben richtig, 34 freigegebene richtig.
Bindung: Etappe prüft md5 des Einheit-Inhalts (alt `2a405ba7eec76c4086f27b3c3e8f5037`), Trigger-Fingerabdruck, feste Aufgaben-Menge.
Tests: `python3 -I tools/tests/h3_luecken_t1_test.py` gegen lokales PostgreSQL 16 mit echten Zeilen von Einheit 9 (übrige Daten synthetisch): 100 OK, 0 Fehler.

Offene Punkte
- Kann-Satz, Stadt (Oldenburg, GeoNames 2858732) nicht verifiziert (Zugriff blockiert).
- Keine Fehlbilder, Regeln, Voraussetzungen je Etappe für die neuen Aufgaben (Entwurf hat keine).
- Echte `einheit_lesen_intern` nicht ausgeführt, nur Nachbildung des Lesepfads.
- Themen-Datei `bruch.brueche.json` hat schon vorher keinen Schlüssel `quellen.aufgaben`, den die Datenbank hat (Abweichung Datei/Datenbank, nicht von diesem Paket).
- Nach dem Einspielen: Themen-Datei in eigenem Commit nachgezogen, damit `einheit_abgleichen` nichts zurückschreibt.
