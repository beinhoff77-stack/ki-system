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
