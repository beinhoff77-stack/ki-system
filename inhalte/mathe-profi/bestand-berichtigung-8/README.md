# Bestands-Berichtigung 8 – Begründen-Aufgaben ohne Verrat (Stufe 1 + Paket BB8A; NICHTS eingespielt)

Stand 02.12.2026. Anlass: Auswertung der 942 Begründen-Aufgaben (richtige Option in 60 % die längste; 123 Aufgaben mit ≥ 4 Verrat-Punkten).
Entscheidung des Nutzers: (1) Prüfregel für alles Neue, (2) die 123 schlechtesten ersetzen. Verfahren wie BB3–BB6: neue Aufgabe in derselben Etappe
(Einheit, Lernkarte, Teilfähigkeit, Vorrat uebung, Stufe 3, Denk-Art begruenden, Antwortform auswahl) mit derselben Idee, alte sperren.

## Prüfregel (tools/inhalt_pruefen.py, `verrat_meldungen`)
V-L richtige Option ≤ 1,3 × Schnitt der falschen · V-K keine falsche < 35 % der richtigen · V-E kein Etikett (Ja/Nein, Richtig/Falsch, Stimmt), bei dem genau
eine Option anders beginnt · V-D keine zwei fast gleichen falschen Optionen (≥ 0,85, Ziffern gleichgesetzt). Bestand (inhalte/themen): HINWEIS
(`inhalt_pruefen.py --alle`, Info `verrat_hinweise`); neue Runden: FEHLER (`bauen.py` hier; allgemein `inhalt_pruefen.py --verrat --streng DATEI`).
Geprüft wird die Denk-Art begruenden; `--alle-verstehen` nimmt die übrigen Verstehens-Arten mit Satz-Optionen dazu (Bestand: 1 729 von 2 180 mit Befund –
zu viele Fehlalarme für eine Pflicht, darum nur auf Wunsch). Zählung `inhalt_pruefen.py --verrat --alle`: vorher 629 von 868 Auswahl-Aufgaben mit Hinweis
(V-L 482, V-K 211, V-E 145, V-D 215); nach Einspielen von BB8 (123 gesperrt, 123 neue ohne Befund) 506 (V-L 360, V-K 116, V-E 101, V-D 176).
`bauen.py` prüft zusätzlich über die Runde: richtige Option höchstens in 35 % die einzige längste (hier 32 von 123 = 26 %), keine Aufgabe, in der alle falschen
gleich beginnen und die richtige anders (hier 0). Nach den Regeln der Auswertung (analyse.py): gut 80, brauchbar 43, schwach 0 (alt: 123 schwach).
Test: `python3 -I tools/tests/inhalt_verrat_test.py`.

## Inhalt
`inhalt.py`: 124 Kandidaten = die 123 mit ≥ 4 Verrat-Punkten + T:bruch.rechnen#293 (zwei vertretbare Antworten: 1,00 hat zwei Nachkommastellen).
T:stochastik.simulation#58 (fachlich angreifbar) ist unter den 123 und neu eindeutig gebaut (p = 0,25 mit zwei Münzen).
**Ausgesetzt (1):** T:abbildungen.kongruenz#417 – Lernkarte verketten gehört zur neuen Etappe aus KL7-L (`tools/kl7l_sql.py`); die alte Aufgabe kommt erst mit
KL7-L in die Datenbank. Ersatz liegt in `inhalt.py` (Feld `aus`). Entscheidung offen.
Je Aufgabe: vier gleich gebaute Optionen mit Begründung, jede falsche ein benannter Denkfehler mit Fehlbild (Beschreibung = Rückmeldung), Tipp, Lösungsweg,
Regel der Lernkarte (inhalte/plan/regelbezug-lernkarten.json; 120 von 123), Gegenrechnung (`c` in inhalt.py, `gegenrechnung.py`: 479 Rechnungen, 0 Abweichungen).
Keine Ja/Nein-Urteile als Optionsanfang (sonst entweder Etikett-Verrat oder falsche Option mit richtigem Urteil, Vorgabe B10). Stelle der richtigen Option fest
gemischt: 31/31/31/30. Zeichnungen nur, wo die alte eine hatte (5).

## Zwei Hälften
- **BB8A** (91 Paare, 49 Einheiten): Einheit steht im Repo. Paket `tools/tests/aus/bb8/bestand_berichtigung8a_{probe,einspielen}.sql`, OHNE Kennnummern gebaut (wie BB3):
  der Probelauf darf live laufen (rollt zurück, endet mit „PROBELAUF bestanden“, meldet `alte_ids`); das Einspiel-Paket bricht ab, solange
  `bb8a.ohne_kennnummern` nicht gesetzt ist. Nach dem Eintragen der Kennnummern: `python3 -I tools/bestand_berichtigung8_sql.py --teil a --pakete` (ohne Schalter).
- **BB8B** (32 Paare, 20 Themen ohne bekannte Einheit-id): Die Lese-Abfragen liefern Einheit und Kennnummer; dann `kennnummern.json` (Felder einheiten,
  kennnummern) füllen und `--teil b --pakete` bauen. Kennungen/Plätze werden über beide Hälften fest vergeben (a vor b).

## Stufe 1 – Lese-Abfragen
`kennnummern_lesen/01–16.sql` (nur SELECT, je ≤ 4 kB, alle 123): treffer, treffer_frei (0 = live schon gesperrt → entfällt), kennnummer, einheit,
Tipp/Weg gleich, keine Fehlbilder, nicht in aufgabe_vtest, Eintrag für kennnummern.json. Einheit null = Suche in den Einheiten des Themas (zwei Themenpaare
haben wortgleiche Vorgänger: exponential_log#265/transformation#217, linear#420/#428 und scharen#85/#94).

## Betrieb
Wie BB3/BB6: eine Transaktion, Lernpause, alle oder keins, Voraussetzung NF-S und VTEST-S. Erwarteter Bericht BB8A am Live-Stand: neu_eingefuegt 91,
alte_gesperrt 91, regeln_neu 91, fehlbilder_neu 273, einheiten_geaendert 49, zurueckgestellt []; BB8B: 32 / 32 / 29 / 96 / 20.

## Prüfungen
`bauen.py --pruefen` OK; `gegenrechnung.py` 0 Abweichungen; `pruefen-aufgabentexte` 0 auffällig; `tools/tests/bestand_berichtigung8_test.py` OK (Nachbau: Lese-Abfragen
123 × treffer_frei 1 und Einheit richtig; Probelauf BB8A aus der Datei, Einspielen ohne Freigabe verweigert, Negativfälle; mit Kennnummern BB8A und BB8B
eingespielt, Antwortprobe im Paket, Vorrat je Etappe gleich, zweiter Lauf schon berichtigt). Blindlösung: `/home/claude/arbeit/blind-bb8/a.json`
(Soll getrennt: `/home/claude/arbeit/blind-bb8-soll.json`).
