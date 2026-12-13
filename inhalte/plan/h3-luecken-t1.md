# Tranche 1: Etappe aufteilen nach bruch.brueche (Einheit 9)

Generator: `tools/h3_luecken_t1.py` (ohne Argument schreibt Dateien, `--pruefen` prüft, `--themen` zieht die Themen-Datei nach).
Stand nach Gegenprüfung (13.12.): atomare Einspielung. 15 Dateien in `tools/tests/aus/`, je Probe, Einspielen, Rücknahme. Je Datei genau eine `do`-Anweisung, unter 20000 Bytes; Probe und Einspielen unterscheiden sich nur in der Zeile `v_probe`.

| Datei | Bytes | md5 (Anfang) |
|---|---|---|
| auf_a probe / einspielen / ruecknahme | 14628 / 14629 / 14975 | 39224f39 / d4bd6e44 / 7a340510 |
| auf_b probe / einspielen / ruecknahme | 13313 / 13314 / 13665 | e1913e98 / 7f522528 / 98678631 |
| auf_c probe / einspielen / ruecknahme | 13805 / 13806 / 14173 | 1ebb759d / c17af3ae / 476eff53 |
| rf probe / einspielen / ruecknahme | 18573 / 18574 / 17549 | f75cd59f / d4855153 / a639a3ba |
| etappe probe / einspielen / ruecknahme | 19841 / 19842 / 19720 | a7445e5c / 2f6860d2 / d0c81b83 |

Ablauf Einspielen (Reihenfolge erzwungen über den Zustand = md5 über die vollständige kanonische Zeile jeder Aufgabe, sortiert, mit Anzahl; fünf feste Zustände):
1. auf_a (13 Übungen Stufe 1/2), auf_b (9 Übungen Stufe 3), auf_c (12: Bonus, Test, Korrektur, Sicherung): fügen die Aufgaben UNSICHTBAR ein (freigegeben = false).
2. rf: Regel `rr.verhaeltnis` (34) und 54 Fehlbilder an den unsichtbaren Aufgaben.
3. etappe: schaltet in EINER Transaktion alles zugleich sichtbar (Aufgaben, Inhalt/Pflichtliste, Kann-Satz, Stadt Oldenburg Platz 9 mit allen Feldern, 3 Kennzeichnungen "nicht schwer" mit Schlüssel `H3T1:…`), nachdem die genaue Gesamtmenge geprüft ist (Hash je Aufgabe inkl. Platz, Stufe, Typ, zaehlt, Pool, Metadaten, Lösungen; auch zusätzliche gesperrte Zeilen fallen auf; Regel/Fehlbilder per Hash).
Rücknahme umgekehrt: etappe (macht zuerst unsichtbar, baut dann ab), rf, auf_c, auf_b, auf_a. Alle Rücknahmen sind im Zustand "schon zurückgenommen" ein No-op.

Zwischenzustände (aus den echten Funktionsquellen gelesen, SELECT auf pg_proc): `einheit_lesen_intern`, `test_starten_intern` (Flugtest = alle freigegebenen Aufgaben Pool test der Einheit, nicht je Etappe eine), `mischkarten`, `misch_gueltig`, `nachtest_auswahl`, `etappen_stand`, `lehrplan_thema`, `test_bereit`, `wdh_aufgabe_*`, `karte_*` filtern alle auf `a.freigegeben`. Funktionen ohne Filter (np_runde_ergaenzen, ueb_s*_etappen, cockpit_nachpruefung*, tl_teilen, thema_teilen_*) starten von Kinderdaten zum Lernziel aufteilen, die vor der Auslieferung nicht existieren, oder sind Admin-Funktionen. `uebung_pruefen_intern` nimmt eine Aufgabe per bekannter id an, ausgeliefert wird sie nicht. Test: Nach auf_a, auf_b, auf_c, rf bleiben sichtbare Aufgaben, Flugtest-Zahl, Inhalt-md5 und Lesepfad unverändert.

Wirkung (Gegenprüfung; Flugtest per SELECT bestätigt): erster Flugtest Einheit 9 von 14 auf 15 Fragen (nicht 12 auf 13); Pflicht 12 auf 13, alle Etappen 14 auf 15. Kind 1: Gym-6-Pflicht 79 auf 80, alle Etappen der Pflichtflüge 83 auf 84, Zieldatum bleibt, Rest/Prognose kann steigen. Kind 2: bleibt über kann_schon komplett, die echten Kartenzähler zeigen 0/12 auf 0/13; keine künstliche Landung. (Zahlen zu Kind 1/2 aus der Gegenprüfung, nicht neu gerechnet.)

Entscheidungen des Nutzers: Zielthema bruch.brueche hinter gleichwertig; Pflicht; Stadt Oldenburg bleibt; Kann-Satz bleibt sinngemäß (Beispiel jetzt 220 im Verhältnis 8 : 3, kein Paar der 34 Aufgaben). Oldenburg GeoNames 2857458, 53.14118 / 8.21467 (Gegenprüfung bestätigt).
Nacharbeit fachlich: Bonusaufgabe Platz 386 eindeutig ("Vom jüngsten zum ältesten Kind …"), bei Mehrfeld-Aufgaben steht die Eingabereihenfolge im Text, 382/385 "größter Anteil", Erklärbild (1 Teil = 15 €, zweiter Streifen 75 €) und Erklärkarte mit drei Fällen (Summe, Unterschied, ein Anteil gegeben). Fehlbild-Texte alle neutral ("Prüfe …"/"Kann es sein, dass …?"), 54 auf 22 Übungen.
Plätze: neun bestehende Aufgaben (variante_gruppe `anteil_bestimmen`) haben schon die Plätze 379 bis 387; unschädlich, weil nach Etappe/Pool/Platz/id sortiert wird.

Entscheidungspunkte (Empfehlung)
- Punkt 6 (Aufgaben 381, 382, 384 nicht "schwer"): Weg (a) Kennzeichnung in `aufgabe_nicht_schwer` durch das Paket etappe (atomar, Schlüssel `H3T1:`). Weg (b) Umstufen verworfen: nur 6 Stufe-3-Übungen blieben, Hausregel 8 und 4 Typen verfehlt, Typänderung verzerrt die Aufgaben. 385 bleibt schwer (mehrschrittig). Nach (a) und Schalter 1 zählen 6 schwere (49, 52, 344, 345, 383, 385), bei Schalter 0 alle 9. Folge für das STUFE3-Einschalt-Paket: dessen Prüfung `count(*) = 380` bricht nach etappe mit 383 ab (nichts geändert, sicher); Änderung auf `count(*) filter (where schluessel not like 'H3T1:%') = 380` vorschlagen; Rücknahme v2 bindet 380 nicht.
- Punkt 10 (Statuswechsel freigegeben, geprueft, freigegeben): das kurze Umschalten ist gängig (ee1-29, bestand_berichtigung) und im Paket auf Eintrittszustand freigegeben/Version 1 gebunden; "neue Version anlegen" wurde nie benutzt (keine Einheit mit Status ersetzt, ein Datensatz je Thema) und würde alle 665 Aufgaben kopieren und Route/Stände umhängen. Echter Zielkonflikt, Nutzer entscheidet; Empfehlung kurzes Umschalten.

Bindung und Härtung: Trigger je Paket über Definition, Funktionskörper (md5 prosrc) und Aktivierung für 6 Trigger auf 8 Tabellen (md5 `1f900da7cccc361d207f1dce89c849a0`, SELECT-belegt); Fingerabdrücke der übrigen Tabellen vorher/nachher (auf_*: nur echte Ziel-Änderungen ausgenommen); Pflichtfunktionen (antwort_bewerten, fehlbild_*, aufgabe_schwer_zaehlt, karte_*) müssen da sein, sonst Abbruch. Stadt wird mit allen Feldern verglichen (auch im Zweitlauf), die Rücknahme prüft die alte Zuordnung 1 bis 14 und löscht keine fremd geänderte Stadt. Rücknahme-Kette: vor der ersten Rücknahme werden Verweise aller Kettenaufgaben geprüft (versuch, Tests …). Eine durch Lesen (lernziele_anlegen) angelegte unberührte lernziel_stand-Zeile (offen, 0 Fehler, 0 Sicherungen) wird mit entfernt; Zeilen mit Fortschritt stoppen die Rücknahme mit klarer Meldung.
Sequenzen: Probe und Rücknahme können Identity-Zähler (aufgabe, reise_stadt) verbrauchen; es gibt keine festen IDs (feste Größen sind Plätze und Inhalt), Lücken sind unschädlich.
Release: `daten/regelbezug.json` muss veröffentlicht werden (Versionswechsel empfohlen); betroffene ausgelieferte Dateien: `daten/regelbezug.json`, `inhalte/themen/bruch.brueche.json`, Lernkarten-Eintrag. Dafür wird hier nichts vorbereitet.

Nachrechnen unabhängig: `tools/h3_nachweis/nw_aufteilen.py` (34 von 34, liest die gepatchten Aufgaben, Bonbons-Aufgabe aus der Reihenfolge), `tools/h3_nachweis/nw_fehlbilder.py` (zwei getrennte Rechner, 54 Fehlbilder, 0 Abweichungen).
Tests: `python3 -I tools/tests/h3_luecken_t1_test.py` gegen lokales PostgreSQL 16 (Nachbau mit den echten Triggerfunktionen; übrige Daten synthetisch): 267 OK, 0 Fehler. fp/fp_je verlangen Rückgabewert 0 und 32 Hexzeichen, Selbsttest mit absichtlich kaputtem Aufruf. Frühere Fassungen: Fingerabdruck-Prüfungen waren wegen eines Quoting-Fehlers wirkungslos ("100 OK" nur eingeschränkt belastbar), behoben.

Offen / ungeprüft
- Echte `einheit_lesen_intern`, `test_starten_intern` nicht ausgeführt; antwort_bewerten/fehlbild_finden im Nachbau sind Abschriften.
- Pakete nie gegen die echte Datenbank gelaufen (nur SELECT dort). Lernt ein Kind während des Laufs, kann der Fingerabdruck abbrechen (sicher, nichts geändert).
- Themen-Datei hat vor diesem Paket keinen Schlüssel `quellen.aufgaben`, die Datenbank schon (Abweichung Datei/Datenbank): `quellen.aufgaben` nicht blind vergleichen; das Paket bindet den Inhalt per md5 der Datenbank.
- Keine Voraussetzungen je Etappe für die neuen Aufgaben. Hinweise der Karte: 6 Schritte, zwei Schritte länger als 15 Wörter (nur Hinweise).

## Nachtrag Runde 4 (Stand nach 39dc983f)

- Stadt-Hash: Koordinaten sind in der echten Datenbank numeric(9,5) (Text 6.95000). Generator und SQL normalisieren verlustfrei mit trim_scale in allen Vergleichen. Tests decken beide Darstellungen und eine echte Abweichung (0.00001, muss abbrechen) ab.
- Abgleich der Vorher-Hashes gegen die echte Datenbank (nur SELECT): tools/h3_nachweis/abgleich_t1.py erzeugt tools/tests/abgleich_t1.sql und die Erwartungswerte. Stand: inhalt, Trigger, Staedte alt/neu, Fehlbilder, Zustand 0 bis 4 stimmen mit dem Paket ueberein.
- Reihenfolge: Probe a, Einspielen a, Probe b, Einspielen b, Probe c, Einspielen c, Probe rf, Einspielen rf, Probe etappe, Einspielen etappe. Jede Probe setzt den installierten Vorgaenger voraus. Zusaetzlich h3_luecken_t1_kette_probe.psql (nur psql, eine Transaktion, Rollback; die xmin-Pruefung entfaellt dort, weil die Transaktion schon Schreibvorgaenge hat). Ein einzelnes do fuer alle fuenf Stufen passt nicht in 20 KB.
- Status-Ausnahme: der kurze Statuswechsel gilt ausschliesslich fuer Einheit 9, Version 1, gebunden an inhalt-md5; alle Updates tragen where id = 9. Freigabe der Ausnahme durch den Nutzer steht aus.
- Ruecknahme nur in einer Lernpause, danach offene Ansichten neu laden. Zeilen werden gesperrt (3 s Sperr-Timeout), nur unberuehrte lernziel_stand-Zeilen werden geloescht, Fortschritt bricht ab. Der RF-Sollbestand wird vor dem Unsichtbarmachen geprueft.
- Schwere Aufgaben: bei Schalter 1 genau 49, 52, 344, 345, 383, 385; bei Schalter 0 alle neun.
- Texte: 52 ohne Anteil, 384 Anteil beim kleinsten Einsatz, 382 Loesungsweg ueber Teile.
- Einschalt-Paket v3 (stufe3_regel_einschalten_v3.sql und _probe): Basis 380 per Inhalts-Hash plus genau 0 oder die drei H3T1-Zuordnungen. Aeltere Einschalt-Dateien tragen den Kopfvermerk ueberholt.
- Release: daten/regelbezug.json, inhalte/themen/bruch.brueche.json und der Lernkarten-Eintrag sind betroffen.
