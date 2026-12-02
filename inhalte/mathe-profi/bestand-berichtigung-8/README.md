# Bestands-Berichtigung 8 – Begründen-Aufgaben ohne Verrat (Stufe 2: Kennnummern eingetragen, Pakete BB8A und BB8B gebaut; NICHTS eingespielt)

Stand 02.12.2026. Anlass: Auswertung der 942 Begründen-Aufgaben (richtige Option in 60 % die längste; 123 Aufgaben mit ≥ 4 Verrat-Punkten).
Entscheidung des Nutzers: (1) Prüfregel für alles Neue, (2) die 123 schlechtesten ersetzen. Verfahren wie BB3–BB6: neue Aufgabe in derselben Etappe
(Einheit, Lernkarte, Teilfähigkeit, Vorrat uebung, Stufe 3, Denk-Art begruenden, Antwortform auswahl) mit derselben Idee, alte sperren.

## Prüfregel (tools/inhalt_pruefen.py, `verrat_meldungen`)
V-L richtige Option ≤ 1,3 × Schnitt der falschen · V-K keine falsche < 35 % der richtigen · V-E kein Etikett (Ja/Nein, Richtig/Falsch, Stimmt), bei dem genau
eine Option anders beginnt · V-D keine zwei fast gleichen falschen Optionen (≥ 0,85, Ziffern gleichgesetzt) · V-Z die richtige ist nicht die einzige Option mit
(oder ohne) Rechnung · V-A nicht alle falschen mit demselben Anfangswort und die richtige anders · V-LL je Datei/Runde: richtige höchstens in 35 % die einzige längste
(V-Z, V-A, V-LL nach der Blindlösung vom 02.12. dazugekommen). Bestand (inhalte/themen): HINWEIS
(`inhalt_pruefen.py --alle`, Info `verrat_hinweise`); neue Runden: FEHLER (`bauen.py` hier; allgemein `inhalt_pruefen.py --verrat --streng DATEI`).
Geprüft wird die Denk-Art begruenden; `--alle-verstehen` nimmt die übrigen Verstehens-Arten mit Satz-Optionen dazu (Bestand: 1 729 von 2 180 mit Befund –
zu viele Fehlalarme für eine Pflicht, darum nur auf Wunsch). Zählung `inhalt_pruefen.py --verrat --alle`: vorher 629 von 868 Auswahl-Aufgaben mit Hinweis
(V-L 482, V-K 211, V-E 145, V-D 215); mit V-Z und V-A 658 (V-Z 117, V-A 152), V-LL in 84 Themen-Dateien. Nach Einspielen von BB8 (124 gesperrt, 124 neue ohne
Befund): 534 (V-L 359, V-K 116, V-E 101, V-D 176, V-Z 85, V-A 109), V-LL in 73 Dateien.
Für BB8 gelten alle Regeln als FEHLER: 0 Befunde; richtige Option einzige längste 38 von 124 (31 %). Blindlösung 02.12.: 123 von 123 wie Soll, Raten nach Länge 27 %.
Test: `python3 -I tools/tests/inhalt_verrat_test.py`.

## Inhalt
`inhalt.py`: 124 = die 123 mit ≥ 4 Verrat-Punkten + T:bruch.rechnen#293 (zwei vertretbare Antworten: 1,00 hat zwei Nachkommastellen).
T:stochastik.simulation#58 (fachlich angreifbar) ist unter den 123 und neu eindeutig gebaut (p = 0,25 mit zwei Münzen).
T:abbildungen.kongruenz#417 (Lernkarte verketten, KL7-L, seit 02.12. live, Teil-Einheit 307) ist BB8-124 (zuerst ausgesetzt, Kennungen der übrigen unverändert).
**Nachbesserung nach der Blindlösung (02.12.):** BB8-017/-020 definitionsunabhängig (eindeutiger Modalwert; Datenreihe, bei der jede Quartilsdefinition 8 ergibt),
-053 „genau zwei“, -046 Option bereinigt, -012/-013/-024/-075 falsche Teile vorn und klar, -063/-108/-123/-062/-028/-029/-080/-122 als Begründungsfrage,
Form-Verrat (V-Z, Länge) bei -006/-007/-015/-023/-025/-026/-032/-037/-038/-039/-040/-067/-071/-085/-091/-092/-096/-098/-099/-101/-104/-110 angeglichen,
-003 kindgerechter, -065 schwerer (2x auf beiden Seiten), -036 „nicht definiert“, -059 Option 2 neu. Grafiken -048/-049/-057/-100 nachgemessen.
Je Aufgabe: vier gleich gebaute Optionen mit Begründung, jede falsche ein benannter Denkfehler mit Fehlbild (Beschreibung = Rückmeldung), Tipp, Lösungsweg,
Regel der Lernkarte (inhalte/plan/regelbezug-lernkarten.json; 121 von 124), Gegenrechnung (`c` in inhalt.py, `gegenrechnung.py`: 506 Rechnungen, 0 Abweichungen).
Keine Ja/Nein-Urteile als Optionsanfang (sonst entweder Etikett-Verrat oder falsche Option mit richtigem Urteil, Vorgabe B10). Stelle der richtigen Option fest
gemischt: 31/31/31/30. Zeichnungen nur, wo die alte eine hatte (5).

## Zwei Hälften
- **BB8A** (90 Paare, 50 Einheiten): Einheit steht im Repo. Paket `tools/tests/aus/bb8/bestand_berichtigung8a_{probe,einspielen}.sql`, OHNE Kennnummern gebaut (wie BB3):
  der Probelauf darf live laufen (rollt zurück, endet mit „PROBELAUF bestanden“, meldet `alte_ids`); das Einspiel-Paket bricht ab, solange
  `bb8a.ohne_kennnummern` nicht gesetzt ist. Nach dem Eintragen der Kennnummern: `python3 -I tools/bestand_berichtigung8_sql.py --teil a --pakete` (ohne Schalter).
- **BB8B** (32 Paare, 20 Themen ohne bekannte Einheit-id): Die Lese-Abfragen liefern Einheit und Kennnummer; dann `kennnummern.json` (Felder einheiten,
  kennnummern) füllen und `--teil b --pakete` bauen. Kennungen/Plätze werden über beide Hälften fest vergeben (a vor b).

## Stufe 1 – Lese-Abfrage
`kennnummern_lesen/alle.sql` (nur SELECT, alle 124, EINE Ergebniszeile JSON): je BB8-nnn [id, einheit_id, gesperrt], bei 0 oder mehreren Treffern die Liste;
`_abweichend` = Schlüssel mit anderem Tipp/Lösungsweg. Einheit null = Suche in den Einheiten des Themas (zwei Themenpaare
haben wortgleiche Vorgänger: exponential_log#265/transformation#217, linear#420/#428 und scharen#85/#94).

## Betrieb
Wie BB3/BB6: eine Transaktion, Lernpause, alle oder keins, Voraussetzung NF-S und VTEST-S. Erwarteter Bericht BB8A am Live-Stand: neu_eingefuegt 90,
alte_gesperrt 90, regeln_neu 90, fehlbilder_neu 270, einheiten_geaendert 50, zurueckgestellt []; BB8B: 32 / 32 / 29 / 96 / 20.

## Prüfungen
`bauen.py --pruefen` OK; `gegenrechnung.py` 0 Abweichungen; `pruefen-aufgabentexte` 0 auffällig; `tools/tests/bestand_berichtigung8_test.py` OK (Nachbau: Lese-Abfrage
124 × genau ein freigegebener Treffer und Einheit richtig; Probelauf BB8A aus der Datei, Einspielen ohne Freigabe verweigert, Negativfälle; mit Kennnummern BB8A und BB8B
eingespielt, Antwortprobe im Paket, Vorrat je Etappe gleich, zweiter Lauf schon berichtigt). Blindlösung: `/home/claude/arbeit/blind-bb8/a.json`
(Soll getrennt: `/home/claude/arbeit/blind-bb8-soll.json`).

## Stufe 2 (02.12., nach der Lese-Abfrage)
- `kennnummern.json`: 122 Kennnummern und die 20 Einheiten von Teil b aus `alle.sql` (live, md5 c8ac4912…, wird nicht neu erzeugt; `--kennnummern-sql --pruefen`).
  `_abweichend` war leer (Tipp und Lösungsweg überall wie im Repo).
- **BB8-048/-049 ausgesetzt** (T:geometrie.konstruktion#42/#48): je zwei Treffer in Einheit 57 mit gleichem Fragetext, gleichen Optionen und gleicher Lösung
  (25041 gesperrt / 27838 frei, 25053 gesperrt / 27836 frei). Im Repo gibt es keinen früheren Ersatz dieser Aufgaben; ob die freien Zeilen sich im Frage-JSON
  (Zeichnung) unterscheiden, ist ohne Lesen nicht zu klären. Das Paket erkennt den Vorgänger über das ganze Frage-JSON und bräche bei zwei gleichen ab;
  eine Kette alt → frei → neu kennt es nicht. Kennung (GE4-V044/-V045) und Platz (90619/90620) sind reserviert (`abbildung.json`, Feld ausgesetzt), die
  übrigen Kennungen unverändert. Zum Klären: `select id, freigegeben, md5(frage::text), frage->'grafik' from schule.aufgabe where id in (25041, 27838, 25053, 27836);`
- Pakete (mit Kennnummer-Probe): `tools/tests/aus/bb8/bestand_berichtigung8{a,b}_{probe,einspielen}.sql`. Erwarteter Bericht BB8A: 90 / 90 / Regeln 90 /
  Fehlbilder 270 / Einheiten 50; BB8B: 32 / 32 / 29 / 96 / 20. Teil b: Plätze ab 90 010 (max_r unbekannt; das Paket prüft, dass der Platz frei ist).

## Nach den Live-Probeläufen (02.12.)
- BB8A-Probelauf live bestanden (90 Paare, 0 Befunde). Paket unverändert.
- BB8B-Probelauf live: Abbruch „Einheit ist nicht freigegeben“ bei 8 Paaren. **Ausgesetzt – Einheit nicht freigegeben** (die Kinder sehen diese Einheiten
  nicht): BB8-006 (Einheit 69), BB8-042 und -043 (71), BB8-044 (73), BB8-077 und -078 (74), BB8-088 (79), BB8-096 (82). Ersatz liegt in `inhalt.py`
  (Feld `aus`), Kennung und Platz sind reserviert (`abbildung.json`, ausgesetzt). BB8B neu mit 24 Paaren: erwarteter Bericht 24 / 24 / Regeln 21 /
  Fehlbilder 72 / Einheiten 14.
- Nur die BB8B-Probe: Schreibprüfung auch in einer Untertransaktion richtig (Zeilen mit age(xmin) ≤ 0 und pg_xact_status = in progress statt xmin = oberste
  xid), Abschlussmeldung unter 600 Zeichen (ohne alte_ids, Trigger-Liste, Grenzen). Der Test lässt die Probe zusätzlich in einem umschließenden
  EXCEPTION-Block laufen.

## Nach der Gegenprüfung 1351 (fachlich)
Alle 114 Aufgaben (A und B) einzeln fachlich nachgelesen: richtige Option richtig und richtig begründet, jede falsche Option falsch, Voraussetzungen
vollständig, keine zweite Lesart; Zahlenbeispiele über `gegenrechnung.py` (Feld c) und von Hand. Geändert:
- BB8-092 (Freigabehindernis): Radius 4 cm über den Abstand der Seitenkanten zur Achse (nicht „jeder Randpunkt“; die Mitten der oberen und unteren Kante
  liegen auf der Achse); Fehlbilder zu „Radius 8 cm“ und „Kegel“ und der Lösungsweg entsprechend.
- BB8-103 (Freigabehindernis): „vier Faktoren b³“ statt „viermal b³“ in richtiger Option und Fehlbild; Lösungsweg mit Probe b = 2 (4096 = 2¹², 128 = 2⁷).
- BB8-067 (Freigabehindernis): Voraussetzung „genau vierfache Nullstelle“, gefolgert wird eine weitere, von a verschiedene Nullstelle; Beispiel (x − 1)⁴ · (2x − 6).
- BB8-123: Frage nach der ganzen Zahl (1,00 wäre sonst eine zweite Schreibweise); Optionen 1 / 100 / 0 / 10 mit Fehlbildern.
- Zusätzlich gefunden: BB8-015 „positiven Bruch“ (ein negativer Bruch verkleinert auch); BB8-021 die Erklärung („Achse beginnt bei 30 %, deshalb …“) stand
  im Fragetext und verriet die Antwort (Vorgabe B13) – jetzt nur noch die Beobachtung, die Achse zeigt die Zeichnung; BB8-058 falsche Option nannte noch
  „−4“ aus den alten Zahlen, jetzt „−6“.
- Längenangleich (V-LL) bei BB8-007, -039, -062, -071, -103 (je ein Wort in einer falschen Option).
Geprüft und belassen: BB8-016 („kein Modalwert“, wenn jeder Wert einmal vorkommt – wie der Vorgänger; die Lesart „alle sind Modalwerte“ ist keine Option),
BB8-024 („etwa 95 %“ / „etwa 2,5 %“, Faustregel), BB8-047 (Begründung „einmal hinein, einmal hinaus“ für Klasse 5 anschaulich, nicht beweisend).
- Nach dem Live-Lauf der B-Probe: auch die A-Probe mit untertransaktionsfester Schreibprüfung und Meldung unter 600 Zeichen (A-Einspiel-Paket unverändert).

## Nach der zweiten Gegenprüfung (Werkstatt 1353)
BB8B freigegeben, Dateien unverändert. BB8A:
- BB8-087: Die richtige Antwort nennt jetzt die fehlende Voraussetzung: 1 600 s gelten nur bei gleichem mittlerem Tempo, und das ist nicht bekannt (nicht
  „man wird sicher langsamer“). Neue falsche Option „sicher feststeht, dass jedes Kind langsamer wird“; Fehlbilder und Lösungsweg angepasst.
- BB8-010: Zahl und Schreibweise getrennt: 34 und 34,0 sind dieselbe Zahl; eine angehängte Null verzehnfacht nur, wenn ohne Komma geschrieben wird.
- BB8A neu gebaut: 90 Paare, 90 Regeln, 270 Fehlbilder, 50 Einheiten; Probe weiter untertransaktionsfest.
