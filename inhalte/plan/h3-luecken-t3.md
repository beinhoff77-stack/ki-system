# Tranche 3 und 4: neun Etappen in sechs freigegebene Einheiten (gebündelt)

Gebaut, NICHT eingespielt. Nach `h3-luecken-plan.md` („Nur Lücken nachholen“), Muster Tranche 2 (`h3-luecken-t2.md`), aber GEBÜNDELT: je Einheit genau zwei Pakete.
Erzeuger: `tools/h3_luecken_t3.py` (ohne Argument schreibt die Pakete nach `tools/tests/aus/`, `--pruefen` prüft, `--themen` zieht die Themen-Dateien nach, `--sicherung` schreibt die Sicherungs-Abfragen).
Bindungswerte aus reinen SELECT-Abfragen am 17.12.2026: `tools/h3_nachweis/t3_stand.json`. Der aus Themen-Datei und gelesenen Teilen nachgebaute Inhalt ist bei allen sechs Einheiten md5-gleich zur Datenbank.

## Inhalt je Einheit
| Einheit | Etappe (Quelle) | Platz | Pflicht/Kür | Aufgaben (Übung S1/S2/S3) | Fehlbilder | Regel | Stadt (GeoNames) | nicht schwer |
|---|---|---|---|---|---|---|---|---|
| 25 gleichungen.quadratisch | gerundet (gleichungen.reinquadratisch/gerundet, Einheit 74) | 2 von 10 | Pflicht | 31 (4/7/8) | 57 | id.algebra.gleichung_loesen | Bucheon (1838716, 37.49889 / 126.78306) | 349, 394 |
| 25 gleichungen.quadratisch | klammer (gleichungen.reinquadratisch/klammer, Einheit 74) | 3 von 10 | Pflicht | 32 (6/6/8) | 57 | id.algebra.gleichung_loesen | Goyang (1842485, 37.65639 / 126.835) | – |
| 60 funktionen.exponential_log | exp_log (funktionen.umkehr/exp_log, Einheit 77) | 8 von 8 | Pflicht | 35 (7/8/8; Platz 90 nicht übernommen, 18.12.) | 53 | id.zahlen.hoch_zurueck | Al-Ain (292913, 24.19167 / 55.76056) | 85, 356 |
| 85 funktionen.reihen | explizit (funktionen.folgen/explizit, Einheit 84) | 1 von 10 | Kür (lernziele_vertiefung) | 36 (7/9/8) | 60 | id.funktionen.wachstum | Sumgait (584923, 40.58972 / 49.66861) | – |
| 85 funktionen.reihen | erkennen (funktionen.folgen/erkennen, Einheit 84) | 5 von 10 | Kür (lernziele_vertiefung) | 31 (4/6/9) | 48 | id.funktionen.wachstum | Göyçay (586427, 40.65055 / 47.74219) | – |
| 307 abbildungen.kongruenz | verschiebung_eigenschaften (abbildungen.vektoren/eigenschaften, Einheit 69) | 6 von 6 | Pflicht für rs_I, rs_II_III, myp_extended, myp_standard; Kür für gym_by (wie die Nachbar-Etappen) | 35 (9/6/8) | 68 | id.geometrie.deckungsgleich | Tébessa (2477461, 35.40417 / 8.12417) | 364, 402 |
| 17 funktionen.linear | parallelenschar (funktionen.scharen/parallelenschar, Einheit 71) | 9 von 13 | Pflicht | 33 (6/7/8) | 64 | id.funktionen.gleichung_form | Aksaray (324496, 38.37255 / 34.02537) | 347, 369 |
| 17 funktionen.linear | sachaufgabe (funktionen.scharen/sachaufgabe, Einheit 71) | 12 von 13 | Pflicht | 38 (7/10/9) | 76 | id.funktionen.wachstum | Çankırı (749748, 40.59995 / 33.6153) | 393 |
| 33 stochastik.verknuepft | bedingung_lesen (stochastik.bedingt/verstehen, Einheit 82) | 10 von 12 | Kür (lernziele_vertiefung) | 33 (7/6/8) | 63 | id.daten.anteil | Mount Isa (2065594, -20.72523 / 139.49727) | 485, 488 |

Summe: 304 Aufgaben, 304 Regelzeilen, 546 Fehlbilder (bis 17.12.: 305/305/547). Jede Übung hat mindestens ein Fehlbild.

Kann-Sätze:
- 25/gerundet: eine Gleichung wie x² = 7 lösen, wenn die Wurzel nicht aufgeht, und beide Lösungen gerundet angeben
- 25/klammer: eine Gleichung wie (x − 3)² = 16 durch Wurzelziehen lösen und beide Lösungen angeben
- 60/exp_log: die Umkehrfunktion von bˣ mit dem Logarithmus angeben und Werte wie f⁻¹(68) für f(x) = 2ˣ + 4 berechnen
- 85/explizit: mit einer Formel wie aₙ = 3n − 2 jedes Glied einer Folge direkt berechnen und prüfen, ob eine Zahl in der Folge vorkommt
- 85/erkennen: an Differenzen und Quotienten erkennen, ob eine Folge arithmetisch oder geometrisch ist, und sie fortsetzen
- 307/verschiebung_eigenschaften: begründen, dass beim Verschieben Längen, Winkel und Flächen gleich bleiben und jede Strecke parallel zu ihrer Bildstrecke ist
- 17/parallelenschar: bei einer Schar paralleler Geraden y = m · x + t das t für die Gerade durch einen Punkt berechnen
- 17/sachaufgabe: bei Tarifen mit Grundgebühr aus einer Angabe den Preis pro Einheit oder die Grundgebühr berechnen und zwei Tarife vergleichen
- 33/bedingung_lesen: an einer Aussage wie „70 % der Hundebesitzer gehen spazieren“ erkennen, welche Gruppe die Bedingung ist, und P(A | B) nicht mit P(B | A) verwechseln

## Pakete (je Einheit 6 Dateien unter `tools/tests/aus/`, je Datei eine do-Anweisung, UTF-8, LF)
Paket U fügt alles UNSICHTBAR ein (Aufgaben mit freigegeben = false, Regel-Zuordnung, Fehlbilder). Paket S schaltet in EINER Transaktion sichtbar (Aufgaben, Karten im Inhalt, Pflicht/Kür, Kann-Sätze, Städte samt Verschieben, Kennzeichnung nicht schwer).
Reihenfolge je Einheit: U Probe, U Einspielen, S Probe, S Einspielen. Rücknahme: S, dann U. Die Einheiten sind voneinander unabhängig.

| Datei | Bytes | md5 |
|---|---|---|
| h3_luecken_t3_e25_u_probe.sql | 66995 | 5caf81bbc152cabb7b532c4d477e1f8a |
| h3_luecken_t3_e25_u_einspielen.sql | 67001 | 8756cf85009231ce32c33a47d36a797b |
| h3_luecken_t3_e25_u_ruecknahme.sql | 19739 | 13364f703ae82989308c23b5f0bbed19 |
| h3_luecken_t3_e25_s_probe.sql | 54443 | a8c26193d82a809ccc718a3457ceb142 |
| h3_luecken_t3_e25_s_einspielen.sql | 54449 | be36255d974c6b9eb3da017079085c52 |
| h3_luecken_t3_e25_s_ruecknahme.sql | 39260 | e83e47f9f2fac3ae4dad124edcf79dde |
| h3_luecken_t3_e60_u_probe.sql | 47686 | 54d7142cf812e51cf929556b2325c19a |
| h3_luecken_t3_e60_u_einspielen.sql | 47692 | 858fba5f69f5ae7e6c2ff991f7114b56 |
| h3_luecken_t3_e60_u_ruecknahme.sql | 19677 | 02abf208db49b0ecc8236d6e40fb63d5 |
| h3_luecken_t3_e60_s_probe.sql | 51386 | 14ac0e5e9e93a29fd7fe57fe56589760 |
| h3_luecken_t3_e60_s_einspielen.sql | 51392 | 8561f43e00fa1be412584dfa61b9faf6 |
| h3_luecken_t3_e60_s_ruecknahme.sql | 37539 | 98684dbb7da713b1bf3ab0cfac1deea8 |
| h3_luecken_t3_e85_u_probe.sql | 65948 | 3c57127f0187ba3f4a161d57319331c5 |
| h3_luecken_t3_e85_u_einspielen.sql | 65954 | a5835c01e97e010faec2d601542709b1 |
| h3_luecken_t3_e85_u_ruecknahme.sql | 19731 | 0fdd19aea4e4a20add463951c6e2c051 |
| h3_luecken_t3_e85_s_probe.sql | 51587 | e8705ea8d23758233de6bae26759925f |
| h3_luecken_t3_e85_s_einspielen.sql | 51593 | 7088e7cf9cc41a35b8bcc3349c0194f4 |
| h3_luecken_t3_e85_s_ruecknahme.sql | 36527 | 965fdb7218c30c4077ad89ec89cd9434 |
| h3_luecken_t3_e307_u_probe.sql | 58597 | c98af40e73df428ce4b7bc406709b48b |
| h3_luecken_t3_e307_u_einspielen.sql | 58603 | 115f92add7e63395f0cf62ee71ce611e |
| h3_luecken_t3_e307_u_ruecknahme.sql | 19763 | e2f0049af802d86bce5db175b12cdd0c |
| h3_luecken_t3_e307_s_probe.sql | 50068 | d7a00f2769bd4a57aa999b5ec514ac21 |
| h3_luecken_t3_e307_s_einspielen.sql | 50074 | d9562746dfe31b4663b298c1cec419a4 |
| h3_luecken_t3_e307_s_ruecknahme.sql | 35500 | 72783cb8628303a0fbe5454fc4d4e09b |
| h3_luecken_t3_e17_u_probe.sql | 77597 | 69155dca6a91f66271c08e14e3b938bf |
| h3_luecken_t3_e17_u_einspielen.sql | 77603 | 04bcee1d615896606d2871c5250de74c |
| h3_luecken_t3_e17_u_ruecknahme.sql | 19767 | c7fa8ddb1e283949b66ab6260fe7d792 |
| h3_luecken_t3_e17_s_probe.sql | 58899 | 52fd8bed18f77a8836a3c84079e95c45 |
| h3_luecken_t3_e17_s_einspielen.sql | 58905 | 0b3abd5d88978d8f43fa4c569cbcedb4 |
| h3_luecken_t3_e17_s_ruecknahme.sql | 43420 | f12b6b92e14ef4ecd7908f0277ce9e9f |
| h3_luecken_t3_e33_u_probe.sql | 57881 | 6874a371e31020a98f5e181304c0115a |
| h3_luecken_t3_e33_u_einspielen.sql | 57887 | dfe6723d95ab06f316a1a29f7f0b2ebd |
| h3_luecken_t3_e33_u_ruecknahme.sql | 19689 | f7e54888e4b7780f78c2865a7bb24437 |
| h3_luecken_t3_e33_s_probe.sql | 58274 | 0c610938a8631f2e22d01aa027227a97 |
| h3_luecken_t3_e33_s_einspielen.sql | 58280 | bd682202b76a50557a2ae5e498571aaa |
| h3_luecken_t3_e33_s_ruecknahme.sql | 44367 | 8db392176ed1bf59aad30c6e8d530ebe |
| h3_luecken_t3_sicherung_abfragen.sql (nur SELECT) | 4397 | 3cd2d65ee8c079eea917452cc94252f8 |

Härtung (wie Tranche 2, soweit nicht anders gesagt): Schalter `v_probe` (Probe endet mit Fehler „PROBELAUF bestanden … Bericht: {…}“; Probe und Einspielen unterscheiden sich nur in dieser Zeile und der Kopf-Kommentarzeile), Wächter gegen schon vergebene Transaktions-ID, Auslöser-md5 `1f900da7cccc361d207f1dce89c849a0`, Eingangszustand freigegeben/Version 1, Inhalt per md5 gebunden (NULL-sicher), Städte des Landes per md5 gebunden, Fingerabdrücke von 34 Tabellen vorher/nachher, Schreibprüfung per xmin, 3 s Sperr-Timeout, 120 s Zeitgrenze, kein exception-Block, kurzer Statuswechsel freigegeben/geprueft/freigegeben nur in Paket S und in den Rücknahmen.
Neu gegenüber Tranche 2:
- Paket S setzt den ganzen neuen Inhalt der Einheit (im Paket mitgeführt, md5-geprüft) statt ihn umzubauen; die S-Rücknahme führt den alten Inhalt mit (md5 = Vorzustand).
- Paket S bricht ab, wenn es zu den noch unsichtbaren Aufgaben schon einen Versuch, einen Erstwert, eine Misch-Ausgabe, eine Sitzung, einen Karten- oder Zielstand gibt (Lücke aus Tranche 2: Antwort auf eine unsichtbare Kennung). Dieselbe Sperre gilt für die U-Rücknahme.
- Die S-Rücknahme bricht bei jedem Versuch/Verweis, jedem Karten-Stand, jedem Zielstand mit Fortschritt und bei laufender Testsitzung der Einheit ab; nur unberührte offene Zielstände der neuen Etappen (entstehen durch Lesen von selbst) werden mit entfernt.
- Aufruf über `execute` (Text aus einer Tabelle, md5 geprüft) ist getestet. Ein Paket verlangt eine frische Transaktion: Das Holen des Textes (z. B. `net.http_get`) darf in derselben Transaktion nichts schreiben.

## Nachweise
- `tools/h3_nachweis/nw_fb_t3.py`: jedes Fehlbild mit zwei Rechnern (A: Zahlen aus dem Aufgabentext bzw. der Grafik, Decimal; B: von Hand hingeschriebene Rechnung, Brüche), Auswahl-Fehlbilder gegen den Wortlaut der Option. Quelle `fb_t3.py`, Ausgabe `h3-luecken-t3-fehlbilder.json`.
- `tools/h3_nachweis/nw_t3.py`: Nachrechnen der Aufgaben (Rechner C = Rechnung der Entwurfs-Datei, Rechner T = Zahlen aus dem Text je Aufgabenfamilie, Auswahl-Übungen über die einzeln begründeten falschen Optionen). NICHT jede Aufgabe ist zweifach bestätigt, siehe Ausgabe des Skripts.
- `tools/tests/h3_luecken_t3_test.py` gegen lokales PostgreSQL 16 (Nachbau `h3_luecken_t3_nachbau.py`): echte Funktionstexte antwort_bewerten, fehlbild_finden, fehlbild_probeantwort, aufgabe_schwer_zaehlt, aufgabe_zaehlt, wd_regel, karte_ziel, karte_typen_noetig, karte_schwer_noetig (md5 von pg_get_functiondef = Datenbank, im Test geprüft), echte Auslöser (md5). Fälle: Probe, Einspielen, Zweitlauf, Rücknahme bis zum Ausgangszustand, Wiedereinspielen, Lauf als Rolle ohne Superuser-Rechte, Abbrüche (Inhalt, Status, Auslöser, Tabelle, Fremd-Aufgabe, Versuch/Stand/Sitzung, Stadt, Kann-Satz, Regel, Fehlbild), Wächter Transaktions-ID, Aufruf über execute, alle Reihenfolgen der Einheiten.

## Themen-Dateien und Regelbezug
Die sechs Themen-Dateien sind nachgezogen (`--themen`, Stand NACH dem Einspielen; neue Aufgaben am Ende der Aufgabenliste, damit Stellen-Verweise gültig bleiben). `inhalte/plan/regelbezug-festlegungen.json` und `regelbezug-lernkarten.json` enthalten die neuen Etappen.
`daten/regelbezug.json` ist NICHT geändert. Vorbereitet für das Release: `daten/regelbezug.vorbereitet-h3-t34.json` (gebaut mit `REGELBEZUG_ZIEL=daten/regelbezug.vorbereitet-h3-t34.json node tools/regeln_bauen.cjs`; mit derselben Variable ist `--pruefen` grün). Ohne die Variable meldet `--pruefen` in diesem Zweig erwartungsgemäß, dass `daten/regelbezug.json` nicht zum Bau passt, bis die vorbereitete Datei beim Release an ihre Stelle tritt. Keine Versions- oder Cache-Nummer wurde geändert.

## Offen / nicht geprüft
- Nie gegen die echte Datenbank gelaufen (dort nur SELECT). thema, block, reise_land sind im Nachbau gekürzt; übrige Aufgaben und Kinderdaten synthetisch.
- Städte aus der lokalen GeoNames-Kopie (Python-Paket geonamescache 3.0.2), nicht online gegengeprüft; keine der Nummern steht in schule.reise_stadt (SELECT 17.12.).
- Überschneidungen der Entwurfs-Etappen mit vorhandenen Etappen (exp_log mit logfunktion; sachaufgabe Stufe 1 mit deuten) wurden nicht bereinigt.

## Nachweise vom 17.12. abends (Gesamtmanifest)
Siehe `h3-luecken-t3-manifest.md`: Nachrechnen 305 von 305 zweifach (`h3-luecken-t3-nachrechnen.json`), Unsichtbar-Nachweis und Wirkung von Paket S mit den echten Funktionstexten, Abruf-Weg für alle 36 Dateien, Soll-/Ist-Abgleich je Schritt, Bewertung der Überschneidungen. Die Paketdateien sind unverändert.

## Stand 18.12.2026 (Auflagen 2243 der Gegenprüfung, Durchsicht 132f6ef6)
Alle 36 Pakete neu erzeugt (md5 oben). Inhalt: exp_log Platz 90 nicht übernommen; Wortlaut 307/403, 17/104–105, 33/500–502 (+107/481/483) und die Funde der Durchsicht im Erzeuger (`weg=`, `wort=`, `alle=`, Karten-Funktionen) bzw. in `tools/h3_nachweis/fb_t3.py`.
Neu in Paket U und S (Probe, Einspielen): Funktionsbindung über 103 Funktionen (`tools/h3_nachweis/t3_funktionen.json`). Neu: vollständige Rohdaten-Sicherung (`h3_luecken_t3_sicherung_roh_abfrage.sql`, `…_roh_pruefen.sql`, Rücklese-Skript `tools/h3_nachweis/sicherung_roh_vergleich.py`).
Einzelheiten, Testzahlen und Stand je Auflage/Fund: `h3-luecken-t3-manifest.md` (Abschnitte 11, 13, 14); Unsichtbar-Belege außerhalb des Nachbaus: `h3-luecken-t3-unsichtbar-wege.md`.
