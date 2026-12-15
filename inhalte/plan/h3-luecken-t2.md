# Tranche 2: Etappen einheitsrate (Einheit 67) und strecken (Einheit 19)

Gebaut, NICHT eingespielt. Nach dem Plan `h3-luecken-plan.md` ("Nur Lücken nachholen"), Muster Tranche 1 (`h3-luecken-t1.md`).
Erzeuger: `tools/h3_luecken_t2.py` (ohne Argument schreibt Dateien nach `tools/tests/aus/`, `--pruefen` prüft, `--themen` zieht die Themen-Dateien nach, `er` oder `st` wählt einen Teil).
Bindungswerte aus reinen SELECT-Abfragen am 14.12.2026: `tools/h3_nachweis/t2_stand.json`. Gegenprobe: md5 des Inhalts von Einheit 67 und 19 sowie die Stadt-Hashes von Kuba (Land 15) und Irak (Land 44) stimmen mit den Paketwerten überein.

## Inhalt
| | Teil er | Teil st |
|---|---|---|
| Etappe | einheitsrate (Entwurf verhaeltnisse, Einheit 79) | strecken (Entwurf transformation, Einheit 73) |
| Ziel | Einheit 67 (groessen.proportional Teil 1, Thema 26), Platz 5 hinter verhaeltnis | Einheit 19 (funktionen.quadratisch, Thema 35), Platz 3 hinter parameter |
| Kann-Satz | Preise und Geschwindigkeiten pro Einheit ausrechnen und Angebote über den Preis pro 100 g oder pro kg vergleichen | bei y = a · x² den Streckfaktor a aus einem Punkt berechnen und Parabeln nach ihrer Enge vergleichen |
| Aufgaben | 37: Übung 9 / 6 / 10 (Stufe 1/2/3), Bonus 2, Test 1, Korrektur 3, Sicherung 6 | 30: Übung 4 / 6 / 8, Bonus 2, Test 1, Korrektur 3, Sicherung 6 |
| Regel (aufgabe_regel) | id.verhaeltnisse.wert_fuer_eins an 37 (Lernkarte: weitere rr.verhaeltnis) | id.funktionen.gleichung_form an 30 |
| Fehlbilder | 50 an allen 25 Übungen | 43 an 17 der 18 Übungen (Platz 45 ohne eindeutiges Fehlbild) |
| Stadt | Bayamo (GeoNames 3567597, 20.37368 / -76.64272), Platz 5, danach Santa Clara 6, Cienfuegos 7; Reserve-Städte bleiben unberührt | Kirkuk (GeoNames 94787, 35.46806 / 44.39222), Platz 3, danach Stadt 3 bis 9 auf 4 bis 10 |
| Pflicht | Pflicht in der Standardliste und in allen 5 Schulart-Listen (wie Tranche 1) | Pflicht (9 Pflicht-Etappen) |
| nicht schwer | Plätze 82, 83 (Schlüssel H3T2ER:...) | Platz 52 (Schlüssel H3T2ST:...) |
| schwere Übungen | Schalter 1: 89, 350, 352, 354, 355, 394, 395, 396; Schalter 0: zusätzlich 82, 83 | Schalter 1: 50, 373 bis 378; Schalter 0: zusätzlich 52 |
| Plätze | Plätze des Entwurfs (wie Tranche 1), gesperrte Entwurfs-Aufgaben fehlen | wie er |

Plätze: drei (er) bzw. acht (st) Entwurfs-Aufgaben sind in der Datenbank gesperrt und fehlen absichtlich. Eine Etappe wurde fachlich nicht umgeschrieben (`text_neu` ist die Identität); `strecken` überschneidet sich teilweise mit der Etappe parameter, die Karte wurde auf "Streckfaktor a bestimmen und vergleichen" zugeschnitten, einheitsrate teilweise mit sach/aenderung.

## Pakete (je Teil 15 Dateien, je Datei eine do-Anweisung, höchstens 19000 Bytes, UTF-8, LF; Probe und Einspielen nur in der Zeile v_probe verschieden)
Teil er (Dateipräfix `h3_luecken_t2er_`)

| Datei | Bytes | md5 (Anfang) |
|---|---|---|
| auf_a probe / einspielen / ruecknahme | 13228 / 13229 / 13320 | 13570c4c / 1586be4a / f394af63 |
| auf_b probe / einspielen / ruecknahme | 12869 / 12870 / 12967 | 4b8531b9 / 72ebbbea / 2e4893c3 |
| auf_c probe / einspielen / ruecknahme | 12413 / 12414 / 12526 | 94bca006 / 5ab840a3 / fa6230c6 |
| rf probe / einspielen / ruecknahme | 17362 / 17363 / 16450 | de3258b9 / 60ce87a4 / 64faf169 |
| etappe probe / einspielen / ruecknahme | 18907 / 18908 / 17922 | 07b5c339 / fdf4f21f / 36011356 |

Teil st (Dateipräfix `h3_luecken_t2st_`)

| Datei | Bytes | md5 (Anfang) |
|---|---|---|
| auf_a probe / einspielen / ruecknahme | 12377 / 12378 / 12484 | 84ecf79b / b153afb3 / b5c16395 |
| auf_b probe / einspielen / ruecknahme | 11905 / 11906 / 12017 | 86a2ce4a / 8655646f / a9a21314 |
| auf_c probe / einspielen / ruecknahme | 12141 / 12142 / 12269 | 097e2e19 / 3a140951 / 981953ee |
| rf probe / einspielen / ruecknahme | 15666 / 15667 / 14756 | 3d1f043e / 80265059 / 9fcdbba5 |
| etappe probe / einspielen / ruecknahme | 18989 / 18990 / 17571 | e26a04f6 / 821e9ffa / 18d410a6 |

Die Ketten-Probe (`..._kette_probe.psql`) entfällt: Jedes Paket bricht gleich zu Beginn mit einer Ausnahme ab, wenn `pg_current_xact_id_if_assigned()` nicht NULL ist (Transaktions-ID schon vergeben), weil sonst die Schreibprüfung per xmin wirkungslos wäre. Mehrere Pakete in einer Transaktion gehen damit nicht mehr; der dokumentierte Aufruf (`begin; set local statement_timeout='120s'; do-Block mit execute des Textes; commit`) bleibt möglich (getestet). Die Abbruchmeldungen teilen sich die Vorsilbe in der Konstante `v_t`; Kommentare im SQL-Text entfallen, ebenso nicht benutzte Variablen. Die ETAPPE-Pakete haben damit rund 1 KB Reserve unter 20000 Bytes. Die AUF-Köpfe nennen Einheit und Etappe (nicht mehr "bruch.brueche").

## Einspielreihenfolge (je Teil, die Teile sind voneinander unabhängig)
Probe A, Einspielen A, Probe B, Einspielen B, Probe C, Einspielen C, Probe RF, Einspielen RF, Probe ETAPPE, Einspielen ETAPPE.
AUF_A, AUF_B, AUF_C fügen die Aufgaben UNSICHTBAR ein, RF setzt Regel und Fehlbilder, ETAPPE schaltet in EINER Transaktion alles sichtbar (Aufgaben, Inhalt mit Pflicht, Kann-Satz, Stadt, nicht-schwer-Kennzeichnung). Reihenfolge erzwungen über fünf Zustände (md5 der kanonischen Aufgabenzeilen). Härtung wie Tranche 1 (neu: Wächter gegen schon vergebene Transaktions-ID): Trigger-Hash `1f900da7cccc361d207f1dce89c849a0` (6 Trigger auf 8 Tabellen), Pflichtfunktionen, Eintrittszustand freigegeben/Version 1 mit Inhalt-md5 (er `2c4df8c5...`, st `0416ac22...`), Fingerabdrücke von 34 Tabellen, Schreibprüfung, 3 s Sperr-Timeout, kurzer Statuswechsel freigegeben/geprueft/freigegeben (Ausnahme-Freigabe durch den Nutzer steht aus, wie in Tranche 1). Die Stadtprüfung betrachtet nur art = etappe (Kuba hat Reserve-Städte).

## Rücknahme
Umgekehrt: ETAPPE, RF, AUF_C, AUF_B, AUF_A. Nur in einer Lernpause; die ETAPPE-Rücknahme bricht VOR jeder Änderung ab bei Versuchen und anderen Verweisen auf die Aufgaben, Karten-Stand zur Etappe, Lernfortschritt (Zielstand nicht offen, Fehler, Sicherungen oder Sitzungsbezug), Testsitzungen mit Aufgaben der Etappe und jeder laufenden Testsitzung der Einheit; nur unberührte offene lernziel_stand-Zeilen der neuen Etappe werden entfernt (gezählt, Abweichung = Abbruch). AUF- und RF-Rücknahme brechen bei Verweisen und Sitzungen ab. Endzustand ist md5-gleich zum Ausgangszustand.

## Nachrechnen und Tests
- `tools/h3_nachweis/nw_t2.py`: alle 67 Aufgaben von zwei Rechnern (Brüche / Decimal mit Gegenweg) neu gerechnet, 0 Abweichungen.
- `tools/h3_nachweis/fb_t2.py` (Quelle), `nw_fb_t2.py`: 93 Fehlbilder, je Fehlbild zwei Rechner, 0 Abweichungen; Texte nur als Prüfaufträge. Ausgabe: `inhalte/plan/h3-luecken-t2-fehlbilder.json`.
- `tools/tests/h3_luecken_t2_test.py` gegen lokales PostgreSQL 16 (Nachbau `h3_luecken_t2_nachbau.py`; Server und Vorlage h3_tpl wie im Kopf der Datei, PGHOST/PGPORT/PGUSER): 668 OK, 0 Fehler. Neu: Größe/LF/Wächter je Datei, Regeltext, Wächter-Abbruch bei vergebener Transaktions-ID (alle 30 Pakete, mit und ohne Schreibzugriff), dokumentierter Aufruf einspielen und zurücknehmen, Rücknahme-Sperren (Sitzungsbezug, Sicherung, Sitzungen), nur neue unberührte Zielstände entfernt.
- `tools/tests/h3_luecken_t2_wirkung_test.py` (eigener temporärer PostgreSQL, echte Texte von lernziele_anlegen, pflicht_*, test_starten_intern, test_bereit; Stände VTEST-S und FT-A; Einheit 67 für alle 5 Gruppen, Einheit 19 für 2): 235 OK, 0 Fehler. Fälle je Einheit: (a) Blocktest schon abgeschlossen: alte Erfolge unverändert, neue Etappe offen; (b) genau ein Nachtrag mit der Test-Aufgabe der Etappe; (c) nach Bestehen keiner mehr; (d) Erstflug; (e) laufender Test unverändert. Nachgestellt, nicht echt: die Wirkung des ETAPPE-Pakets auf Inhalt und Sichtbarkeit (die Pakete selbst laufen im anderen Test), Abschluss einer Sitzung und Landung. `einheit_lesen_intern` läuft nicht (hängt an Funktionen/Tabellen, die das Gerüst nicht hat); getestet ist sein einziger Schreibaufruf `lernziele_anlegen`. Enthalten: Probe ändert nichts, alle 120 Reihenfolgen je Teil, Zweitlauf, Rücknahme-Kette bis zum Ausgangszustand, Wiedereinspielen, Abbruchfälle (Inhalt, Status, Aufgaben, Trigger, Funktionen, Stadt, Kinderdaten), beide Teile zusammen in drei Reihenfolgen, alle Fehlbilder von fehlbild_finden erkannt, alle Lösungen von antwort_bewerten richtig gewertet.

## Offen / ungeprüft
- Nie gegen die echte Datenbank gelaufen (dort nur SELECT). Echte einheit_lesen_intern nicht ausgeführt, test_starten_intern/test_bereit nur in den Repo-Fassungen (unbekannt, welcher Stand live ist); antwort_bewerten und fehlbild_finden im Nachbau sind Abschriften.
- Entscheidungen des Nutzers: Pflicht oder Vertiefung (gebaut: Pflicht wie Tranche 1); Position; Städte Bayamo und Kirkuk statt Reserve-Städte; Regel-Zuordnung (er: wert_fuer_eins, st: gleichung_form); nicht-schwer-Kennzeichnungen; Stichprobe der Entwurfsaufgaben wegen Überschneidung mit sach, aenderung und parameter.
- Release: `daten/regelbezug.json`, `inhalte/themen/groessen.proportional.json`, `inhalte/themen/funktionen.quadratisch.json` und der Lernkarten-Eintrag sind betroffen; keine Versions- oder Cache-Nummer wurde geändert. Die Themen-Dateien sind schon nachgezogen (`--themen`), nach dem Einspielen sind sie deckungsgleich mit der Datenbank bis auf `quellen`.

## Echt-Nachweis vor dem Sichtbarschalten (ergänzt)
Test: `tools/tests/h3_luecken_t2_echt_test.py` (Nachbau `h3_luecken_t2_echt_nachbau.py`, eigener temporärer PostgreSQL-16, keine echte Datenbank, keine Lerndaten). Anders als der Wirkungstest laufen in EINEM Nachbau zusammen:
- das ECHTE ETAPPE-Paket (unveränderter Dateitext) nach den echten Paketen AUF_A/B/C/RF, und das echte Rücknahme-Paket;
- das Lesen der Einheit über die echte `einheit_lesen_intern` (Live-Text 12.12., md5 dbd307dd) samt Helfern (Herkunft je Funktion: Ausgabe am Ende des Tests, `HERKUNFT`);
- echtes `test_starten_intern` (VTEST-S, md5 = live; Stand FT-A nach dem echten FT-A-Paket) und `test_bereit`;
- echte Landung: Antworten über `uebung_pruefen_wd` -> `uebung_pruefen_intern` -> Auslöser -> `karte_buchen` (Live-Texte aus `tools/tests/np_runde_live`), die neue Etappe wird mit ihren echten Aufgaben gelandet.
Fälle je Einheit (67, 19), je Stand VTEST-S und FT-A: (a) Blocktest vor dem Paket abgeschlossen; (b) genau ein Nachtrag mit der Test-Aufgabe der neuen Etappe; (c) nach Bestehen kein zweiter; (d) Erstflug; (e) laufender Test unverändert; (f) vor dem Paket keine neue Aufgabe über Lesen/Mischkarten, danach alle; (g) Rücknahme bei unberührtem/nur gelesenem Stand md5-gleich, bei Versuch, laufender Sitzung und Zielstand mit Fortschritt Abbruch.
NICHT echt: der Testabschluss. `test_antwort_intern` und `test_abschliessen_intern` haben im Repo keinen Ausgangstext (nur Teil-Änderungen per pg_get_functiondef-Ersetzung, die den Datenbanktext voraussetzen). "Bestanden" wird in (a), (c), (e) nachgestellt (testsitzung abgeschlossen, Zielstände nachgewiesen); der Fall "Bestehen des Nachtrags über die App" ist deshalb NICHT belegt. Ebenfalls nachgestellt: `lerntage_seit` (nur Feld nachtest), `sterne_regel` (nur Sternezahl). Die Füll-Aufgaben der alten Etappen sind erfunden.
Kindersicht für die echte Datenbank (nur SELECT): `tools/tests/aus/h3_luecken_t2_kindersicht_abfragen.sql`; `einheit_lesen_intern` schreibt (lernziele_anlegen, offene_entscheiden), darum direkte SELECTs mit denselben Filtern.
Beobachtung: `uebung_pruefen_intern` wertet in einer freigegebenen Einheit auch eine unsichtbare Aufgabe (Regel vom 18.11.); ein Kind bekommt die Kennungen aber nicht geliefert.

## Gegenprüfung 15.12.2026: echter Testabschluss, echte Ersatzfunktionen, Kennung unsichtbarer Aufgaben, Sicherung
Stand der Tests (alle ohne echte Datenbank, keine Lerndaten): `h3_luecken_t2_echt_test.py` 564 OK / 0 Fehler (vorher 358), `h3_luecken_t2_test.py` 668 OK, `h3_luecken_t2_wirkung_test.py` 235 OK. Die 30 Pakete `h3_luecken_t2{er,st}_*.sql` sind byte-gleich (md5 vorher/nachher je Datei verglichen, 30 von 30 gleich).

### 1. Echte Funktionen im Nachbau (md5 belegt)
Funktionstexte per reiner Leseabfrage `pg_get_functiondef` aus der Datenbank geholt, unverändert unter `tools/tests/h3_t2_live/<name>.sql` abgelegt; `h3_luecken_t2_echt_nachbau.echt()` prüft beim Laden md5 (UTF-8) und Zeichenzahl gegen die gemessenen Werte (sonst Abbruch):
| Funktion | md5 | Zeichen |
|---|---|---|
| test_antwort_intern(bigint,jsonb) | 95a68f1b43d65a16ac1ae67b120c57b0 | 1756 |
| test_abschliessen_intern(bigint,jsonb) | 9eceffa5171517148bd373a3755e0919 | 8148 |
| lerntage_seit(bigint,timestamptz) | e1a43fd30e6ebc58a8fa0f4d7878f7e1 | 359 |
| sterne_regel(text) | b557bc980f872e4b8438ef90b35d7f1e | 426 |
| uebung_pruefen_intern(bigint,jsonb) | 50cd286313bee9902a2a8437bee97dce | 10145 |
Der Funktionskörper von uebung_pruefen_intern ist gleich dem bisher benutzten Text unter `tools/tests/np_runde_live` (md5 des Körpers e9db410f).
Weiterhin NICHT echt: `nachtest_einstufung` (Text nicht im Repo, nicht in der freigegebenen Abfrage; wird nur bei art = nachtest aufgerufen, in den Fällen a bis h nie), `flug_abschluss` (nur Anzeige-Zusatz zum Ergebnis, stable, schreibt nichts; im Nachbau leer), `ort_stand` (Repo-Text der Migration 20261120_lb3, Datenbankstand nicht abgefragt; die Testkinder haben keine Route, daher kein Einfluss auf Zielstände und Sitzungen). Tabellen/Spalten für den Abschluss (route_aenderung, flug_erstabschluss mit Schlüssel, Spalten quote, flug_geschafft, ort_geschafft, sicherungen u. a.) sind in `COLS` ergänzt (Struktur nach den Migrationen).

Fälle über ECHTE Antworten (test_antwort_intern) und ECHTEN Abschluss (test_abschliessen_intern), je Einheit 67 (5 Gruppen) und 19 (2 Gruppen), je Stand VTEST-S und FT-A, alle belegt:
- (a) Blocktest vor dem ETAPPE-Paket echt bestanden (alle Antworten richtig, Einheit abgeschlossen, alle Pflicht-Zielstände nachgewiesen); nach dem Paket: Karten, Zielstände und Sitzungen der alten Etappen unverändert, neue Pflicht-Etappe offen.
- (c) Nachtrag echt bestanden (1 von 1, Zielstand nachgewiesen, Einheit abgeschlossen, flug_geschafft false): danach kein zweiter Nachtrag (Meldung "Der Blocktest ist schon abgeschlossen", keine neue Sitzung; FT-A: test_bereit false, keine Testart).
- (e) laufender Test beim Paket: Sitzung, Aufgaben und Zeile bleiben unverändert; regulär echt abgeschlossen (alle richtig), neue Etappe bleibt offen, Einheit nicht abgeschlossen; danach (FT-A nach Landung) genau ein Nachtrag mit der Test-Aufgabe der neuen Etappe.
- (h) Nachtrag NICHT bestanden (falsche Antwort, echter Abschluss), beobachtet und nicht gewertet: Zielstand der neuen Etappe `fehler`, fehler_anzahl 1, Sicherungen 0; alte Etappen bleiben nachgewiesen; Einheit nicht abgeschlossen; Karte der neuen Etappe bleibt "sitzt". Kein automatischer erneuter Nachtrag: ein erneuter Start der Art blocktest wird mit "Der Blocktest ist schon abgeschlossen. Weiter mit Korrektur oder Nachtest." abgelehnt (keine neue Sitzung); FT-A: test_bereit false, test_art leer, offene_etappen leer. Start der Art korrektur (hier von Hand aufgerufen; ob die App ihn anbietet, ist nicht geprüft) liefert eine Sitzung mit der Korrektur-Aufgabe der Etappe; richtig abgeschlossen setzt den Zielstand auf `korrigiert`, die Einheit ist dann abgeschlossen. Gleich in beiden Einheiten, beiden Ständen und allen Gruppen.

### 2. Einfluss der Ersatzfunktionen
lerntage_seit und sterne_regel laufen jetzt mit den echten Texten (Tabelle lerntag, regel im Nachbau vorhanden). Die Ergebnisse der Fälle a bis g änderten sich dadurch nicht (alle Prüfungen weiter OK). Offen bleibt nur: Werte der Tabelle `regel` im Nachbau sind nachgestellt (Sternezahlen), Lerntag-Zeilen fehlen im Nachbau (lerntage_seit liefert 0 statt echter Zahl; wirkt nur auf das Feld nachtest und das Fälligwerden von Nachtests, nicht auf a bis h).

### 3. Gezielter Abruf und Antwortannahme, getrennt
Bedingung in uebung_pruefen_intern (Zeilen im Text unter `h3_t2_live/uebung_pruefen_intern.sql`): Zeile 11: nur Pool uebung, bonus, expedition werden angenommen (test, korrektur, sicherung: "Keine Übungsaufgabe"). Zeilen 21 bis 23: eine Aufgabe mit freigegeben = false wird nur abgewiesen, wenn ALLE drei gelten: Aufgabe nicht freigegeben UND Einheit weder geprueft noch freigegeben UND das Kind kein Testkind. Ist die Einheit freigegeben (bei 67 und 19 vor dem ETAPPE-Paket der Fall), greift die Abweisung nie; die Kennung genügt (Kommentar im Text: "gesperrt nach dem Laden ... trotzdem werten (18.11.)"). Die Etappe der Aufgabe wird nicht geprüft. Zeile 44: der Versuch wird danach geschrieben; Auslöser buchen Karte, Sterne und Erstwert.

(i) Leseweg VOR dem ETAPPE-Paket, Kinderzugang, echte Funktionen: Lesen (einheit_lesen_intern, Übungen und Bonus), Mischkarten (mischkarten, mischkarten_waehlen), Test-Start Blocktest, Korrektur-Start (nach falschem Blocktest), Nachtest-Start und Nachtest-Auswahl, Test-Ergebnis, Wiederholung (wiederholung_intern, Karten künstlich fällig) liefern in beiden Einheiten und beiden Ständen KEINE Kennung der 37 bzw. 30 neuen Aufgaben (belegt, Gegenprobe: Lesen und Test-Start liefern Kennungen alter Aufgaben). Nicht geprüft: Wege, die nicht Teil der Funktionsliste sind (Cockpit-Sichten für Eltern, Fehlerkarten aus altem Versuchsbestand, Expeditionen).

(ii) Antwort auf eine solche Kennung (Kinderzugang uebung_pruefen_wd, vor dem Paket): 
- Pool test, korrektur, sicherung: abgewiesen, kein Versuch, nichts gebucht.
- Pool uebung (freigegeben = false): GEWERTET (richtig/falsch), Versuch entsteht, Erstwert-Zeile entsteht, Zeile in karte_stand zur neuen Etappe (Serie zählt), Sterne-Zeile "uebung" (im Nachbau mit Menge 0, die echte Menge hängt an den Regelwerten). Alle 25 bzw. 18 Übungen richtig beantwortet: Karte der neuen Etappe "sitzt" (Landung direkt), Landungs-Sterne gebucht; Zielstand-Zeile entsteht erst beim späteren Lesen nach dem Paket (offen, Pflicht).
- Pool bonus: gewertet, Versuch, Bonus-Sterne-Zeile; keine Karte.
- Bewertung: LÜCKE JA (nur über das Raten oder Weitergeben einer Kennung; ein Kind bekommt Kennungen über keinen Leseweg).
- Folge für das ETAPPE-Paket: Das Paket lässt sich trotzdem einspielen (kein Wächter gegen solche Versuche). Danach ist die Rücknahme gesperrt (ABBRUCH, nichts geändert): bei einer einzigen Antwort auf eine unsichtbare Übung melden versuch.aufgabe_id, cockpit_np_erstwert.aufgabe_id und karte_stand je mindestens eine Zeile. Und schon vor dem Paket würden die AUF- und RF-Rücknahmen an Verweisen abbrechen. Außerdem steht nach dem Paket die Karte der Etappe auf "sitzt", während der Zielstand "offen" ist (Kind 3030 im Test): die Pflicht-Etappe wäre ohne Zielstand-Nachweis gelandet.
- Änderungsvorschlag (NICHT eingespielt, nicht in diesem Zweig repariert; im Nachbau nur erprobt): in uebung_pruefen_intern die Bedingung der Zeilen 21 bis 23 so einengen, dass die Ausnahme "Einheit geprueft/freigegeben" nur gilt, wenn die Etappe der Aufgabe schon im Inhalt der Einheit steht. Minimal: Zeile 21 `... where e.id = a.einheit_id and e.status in ('geprueft', 'freigegeben'))` ersetzen durch `... where e.id = a.einheit_id and e.status in ('geprueft', 'freigegeben') and exists (select 1 from jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) et where et->>'lernziel' = a.variante_gruppe))`. Erprobt: neue Übungen und Bonus vor dem Paket werden mit "noch nicht freigegeben" abgewiesen, nichts gebucht; eine nach dem Laden gesperrte Aufgabe einer bestehenden Etappe wird weiter gewertet (Regel vom 18.11.); nach dem ETAPPE-Paket werden die neuen Übungen normal gewertet. Ungeprüft: Wirkung auf andere Einheiten (z. B. Aufgaben mit abweichender variante_gruppe, Expeditionen); vor dem Einspielen in der echten Datenbank mit reiner Leseabfrage prüfen, ob in freigegebenen Einheiten Aufgaben mit freigegeben = false existieren, deren variante_gruppe nicht im Inhalt steht (die würden dann nicht mehr gewertet).
- Alternative ohne Änderung der Funktion: vor dem ETAPPE-Paket in einer reinen Leseabfrage prüfen, dass es keinen Versuch auf die neuen Aufgaben und keine karte_stand-Zeile zur neuen Etappe gibt (Versuche auf Aufgaben mit freigegeben = false).

### 5. Sicherung der Zeilen schule.einheit 67 und 19, Rückweg-Entwurf
- `tools/tests/aus/h3_luecken_t2_sicherung_abfragen.sql`: reine SELECTs. S1 liefert je Zeile id, die ganze Zeile als ein JSON (`zeile_json`), `md5_json` (md5 des JSON-Textes) und den Zeitpunkt; S2 vergleicht die Spaltenzahl der Tabelle mit der Zahl der JSON-Schlüssel. Der Projektleiter führt beide vor dem ETAPPE-Paket aus und legt das Ergebnis privat ab (die Zeile enthält den Inhalt der Einheit, nicht ins öffentliche Repo).
- `tools/tests/aus/h3_luecken_t2_einheit_wiederherstellen_entwurf.sql` (ENTWURF, nicht eingespielt): Platzhalter `__JSON__` (zeile_json) und `__MD5__` (md5_json) per Textersatz einsetzen. In einer Transaktion: Prüfung md5 des JSON, nur Einheit 19 oder 67, keine laufende Testsitzung der Einheit, alle Spalten vorhanden; Status wie im ETAPPE-Paket kurz freigegeben -> geprueft, alle Spalten außer id und status aus dem JSON, Status zuletzt; am Ende muss md5 der Zeile genau dem gesicherten md5 entsprechen, sonst Ausnahme und Rollback.
- Gegen den Nachbau getestet (je Einheit): Zeile sichern -> echtes ETAPPE-Paket -> Zeile verändert -> Wiederherstellen aus dem JSON -> md5 gleich dem gesicherten Wert, Status wieder freigegeben, alle Zeilen von einheit md5-gleich zum Zustand vor dem Paket. Abbruchfälle (falscher md5, veränderter JSON-Text, nicht ersetzter Platzhalter, laufende Testsitzung) ändern nichts.
- Reichweite: nur die Zeile schule.einheit. Aufgaben, Kann-Satz (etappe_text), Stadt (reise_stadt), Regeln und alle Kinderdaten bleiben auf dem Stand nach dem ETAPPE-Paket; das Rücknahme-Paket bleibt der reguläre Weg. Ungeprüft: Verhalten der echten Tabelle (zusätzliche Auslöser, Spalten, die ein Auslöser setzt); der md5-Abschluss bricht dann ab und rollt zurück.

### Weiterhin nicht geprüft oder nachgestellt
Echte Datenbank (nirgends ausgeführt, außer den fünf Leseabfragen auf Funktionstexte); nachtest_einstufung und flug_abschluss (Ersatz), ort_stand (Repo-Text); Werte der Tabelle regel, Lerntage, Routen der Kinder; die Füll-Aufgaben der alten Etappen (erfunden); die App-Oberfläche (ob nach nicht bestandenem Nachtrag eine Korrektur angeboten wird); das Verhalten des einheit-Auslösers der echten Tabelle (Nachbau-Fassung gekürzt).
