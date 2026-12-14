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

## Pakete (je Teil 15 Dateien, je Datei eine do-Anweisung unter 20000 Bytes; Probe und Einspielen nur in der Zeile v_probe verschieden)
Teil er (Dateipräfix `h3_luecken_t2er_`)

| Datei | Bytes | md5 (Anfang) |
|---|---|---|
| auf_a probe / einspielen / ruecknahme | 13718 / 13719 / 13890 | 7bfd1b07 / a00818e4 / 6807c696 |
| auf_b probe / einspielen / ruecknahme | 13359 / 13360 / 13537 | e2dd6f0e / 3a61fd5a / d399cb9d |
| auf_c probe / einspielen / ruecknahme | 12903 / 12904 / 13096 | 5aff660e / d84369a1 / 26b0fa13 |
| rf probe / einspielen / ruecknahme | 17756 / 17757 / 16958 | dde1215d / 7896cc37 / 343bb6cd |
| etappe probe / einspielen / ruecknahme | 19934 / 19935 / 18677 | bfd82d14 / 43459242 / a2a973b8 |

Teil st (Dateipräfix `h3_luecken_t2st_`)

| Datei | Bytes | md5 (Anfang) |
|---|---|---|
| auf_a probe / einspielen / ruecknahme | 12870 / 12871 / 13054 | ef5ac7ed / 7ce75812 / 08b9d465 |
| auf_b probe / einspielen / ruecknahme | 12398 / 12399 / 12587 | 6963b773 / bef18fba / 8a07a614 |
| auf_c probe / einspielen / ruecknahme | 12634 / 12635 / 12839 | 8b5b18de / c9635c3c / 13674dc1 |
| rf probe / einspielen / ruecknahme | 16060 / 16061 / 15264 | 2bfaea20 / c45bcc73 / af847c98 |
| etappe probe / einspielen / ruecknahme | 19947 / 19948 / 18326 | 3ce3c962 / a7cc2643 / e26d21f5 |

Dazu je Teil `..._kette_probe.psql` (Ketten-Probe in einer Transaktion mit ROLLBACK): er 1315 Bytes / daddab0b, st 1311 Bytes / f0ff6c0f. Die Etappe-Pakete haben wenig Luft (19,9 KB); Kommentare im SQL entfallen deshalb, die Meldungen heißen "ABBRUCH, unverändert".

## Einspielreihenfolge (je Teil, die Teile sind voneinander unabhängig)
Probe A, Einspielen A, Probe B, Einspielen B, Probe C, Einspielen C, Probe RF, Einspielen RF, Probe ETAPPE, Einspielen ETAPPE.
AUF_A, AUF_B, AUF_C fügen die Aufgaben UNSICHTBAR ein, RF setzt Regel und Fehlbilder, ETAPPE schaltet in EINER Transaktion alles sichtbar (Aufgaben, Inhalt mit Pflicht, Kann-Satz, Stadt, nicht-schwer-Kennzeichnung). Reihenfolge erzwungen über fünf Zustände (md5 der kanonischen Aufgabenzeilen). Härtung wie Tranche 1: Trigger-Hash `1f900da7cccc361d207f1dce89c849a0` (6 Trigger auf 8 Tabellen), Pflichtfunktionen, Eintrittszustand freigegeben/Version 1 mit Inhalt-md5 (er `2c4df8c5...`, st `0416ac22...`), Fingerabdrücke von 34 Tabellen, Schreibprüfung, 3 s Sperr-Timeout, kurzer Statuswechsel freigegeben/geprueft/freigegeben (Ausnahme-Freigabe durch den Nutzer steht aus, wie in Tranche 1). Die Stadtprüfung betrachtet nur art = etappe (Kuba hat Reserve-Städte).

## Rücknahme
Umgekehrt: ETAPPE, RF, AUF_C, AUF_B, AUF_A. Nur in einer Lernpause; bricht ab bei Versuchen, Karten-Stand oder Lernfortschritt an den Aufgaben; unberührte lernziel_stand-Zeilen werden entfernt. Endzustand ist md5-gleich zum Ausgangszustand.

## Nachrechnen und Tests
- `tools/h3_nachweis/nw_t2.py`: alle 67 Aufgaben von zwei Rechnern (Brüche / Decimal mit Gegenweg) neu gerechnet, 0 Abweichungen.
- `tools/h3_nachweis/fb_t2.py` (Quelle), `nw_fb_t2.py`: 93 Fehlbilder, je Fehlbild zwei Rechner, 0 Abweichungen; Texte nur als Prüfaufträge. Ausgabe: `inhalte/plan/h3-luecken-t2-fehlbilder.json`.
- `tools/tests/h3_luecken_t2_test.py` gegen lokales PostgreSQL 16 (Nachbau `h3_luecken_t2_nachbau.py` mit den echten Triggerfunktionen und den gelesenen Zeilen, übrige Daten synthetisch): 511 OK, 0 Fehler. Enthalten: Probe ändert nichts, alle 120 Reihenfolgen je Teil, Zweitlauf, Rücknahme-Kette bis zum Ausgangszustand, Wiedereinspielen, Abbruchfälle (Inhalt, Status, Aufgaben, Trigger, Funktionen, Stadt, Kinderdaten), beide Teile zusammen in drei Reihenfolgen, alle Fehlbilder von fehlbild_finden erkannt, alle Lösungen von antwort_bewerten richtig gewertet.

## Offen / ungeprüft
- Nie gegen die echte Datenbank gelaufen (dort nur SELECT). Echte einheit_lesen_intern und test_starten_intern nicht ausgeführt; antwort_bewerten und fehlbild_finden im Nachbau sind Abschriften.
- Entscheidungen des Nutzers: Pflicht oder Vertiefung (gebaut: Pflicht wie Tranche 1); Position; Städte Bayamo und Kirkuk statt Reserve-Städte; Regel-Zuordnung (er: wert_fuer_eins, st: gleichung_form); nicht-schwer-Kennzeichnungen; Stichprobe der Entwurfsaufgaben wegen Überschneidung mit sach, aenderung und parameter.
- Release: `daten/regelbezug.json`, `inhalte/themen/groessen.proportional.json`, `inhalte/themen/funktionen.quadratisch.json` und der Lernkarten-Eintrag sind betroffen; keine Versions- oder Cache-Nummer wurde geändert. Die Themen-Dateien sind schon nachgezogen (`--themen`), nach dem Einspielen sind sie deckungsgleich mit der Datenbank bis auf `quellen`.
