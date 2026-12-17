# Tranche 3 und 4: neun Etappen in sechs freigegebene Einheiten (gebündelt)

Gebaut, NICHT eingespielt. Nach `h3-luecken-plan.md` („Nur Lücken nachholen“), Muster Tranche 2 (`h3-luecken-t2.md`), aber GEBÜNDELT: je Einheit genau zwei Pakete.
Erzeuger: `tools/h3_luecken_t3.py` (ohne Argument schreibt die Pakete nach `tools/tests/aus/`, `--pruefen` prüft, `--themen` zieht die Themen-Dateien nach, `--sicherung` schreibt die Sicherungs-Abfragen).
Bindungswerte aus reinen SELECT-Abfragen am 17.12.2026: `tools/h3_nachweis/t3_stand.json`. Der aus Themen-Datei und gelesenen Teilen nachgebaute Inhalt ist bei allen sechs Einheiten md5-gleich zur Datenbank.

## Inhalt je Einheit
| Einheit | Etappe (Quelle) | Platz | Pflicht/Kür | Aufgaben (Übung S1/S2/S3) | Fehlbilder | Regel | Stadt (GeoNames) | nicht schwer |
|---|---|---|---|---|---|---|---|---|
| 25 gleichungen.quadratisch | gerundet (gleichungen.reinquadratisch/gerundet, Einheit 74) | 2 von 10 | Pflicht | 31 (4/7/8) | 57 | id.algebra.gleichung_loesen | Bucheon (1838716, 37.49889 / 126.78306) | 349, 394 |
| 25 gleichungen.quadratisch | klammer (gleichungen.reinquadratisch/klammer, Einheit 74) | 3 von 10 | Pflicht | 32 (6/6/8) | 57 | id.algebra.gleichung_loesen | Goyang (1842485, 37.65639 / 126.835) | – |
| 60 funktionen.exponential_log | exp_log (funktionen.umkehr/exp_log, Einheit 77) | 8 von 8 | Pflicht | 36 (7/9/8) | 54 | id.zahlen.hoch_zurueck | Al-Ain (292913, 24.19167 / 55.76056) | 85, 356 |
| 85 funktionen.reihen | explizit (funktionen.folgen/explizit, Einheit 84) | 1 von 10 | Kür (lernziele_vertiefung) | 36 (7/9/8) | 60 | id.funktionen.wachstum | Sumgait (584923, 40.58972 / 49.66861) | – |
| 85 funktionen.reihen | erkennen (funktionen.folgen/erkennen, Einheit 84) | 5 von 10 | Kür (lernziele_vertiefung) | 31 (4/6/9) | 48 | id.funktionen.wachstum | Göyçay (586427, 40.65055 / 47.74219) | – |
| 307 abbildungen.kongruenz | verschiebung_eigenschaften (abbildungen.vektoren/eigenschaften, Einheit 69) | 6 von 6 | Pflicht für rs_I, rs_II_III, myp_extended, myp_standard; Kür für gym_by (wie die Nachbar-Etappen) | 35 (9/6/8) | 68 | id.geometrie.deckungsgleich | Tébessa (2477461, 35.40417 / 8.12417) | 364, 402 |
| 17 funktionen.linear | parallelenschar (funktionen.scharen/parallelenschar, Einheit 71) | 9 von 13 | Pflicht | 33 (6/7/8) | 64 | id.funktionen.gleichung_form | Aksaray (324496, 38.37255 / 34.02537) | 347, 369 |
| 17 funktionen.linear | sachaufgabe (funktionen.scharen/sachaufgabe, Einheit 71) | 12 von 13 | Pflicht | 38 (7/10/9) | 76 | id.funktionen.wachstum | Çankırı (749748, 40.59995 / 33.6153) | 393 |
| 33 stochastik.verknuepft | bedingung_lesen (stochastik.bedingt/verstehen, Einheit 82) | 10 von 12 | Kür (lernziele_vertiefung) | 33 (7/6/8) | 63 | id.daten.anteil | Mount Isa (2065594, -20.72523 / 139.49727) | 485, 488 |

Summe: 305 Aufgaben, 305 Regelzeilen, 547 Fehlbilder. Jede Übung hat mindestens ein Fehlbild.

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
| h3_luecken_t3_e25_u_probe.sql | 56899 | 4f8563d6c33c1bfa715441d3476a85b1 |
| h3_luecken_t3_e25_u_einspielen.sql | 56905 | ddf828843a16f84456f8298739238717 |
| h3_luecken_t3_e25_u_ruecknahme.sql | 19739 | cca1614fafa1a2c81d3dc866026d0d0e |
| h3_luecken_t3_e25_s_probe.sql | 44315 | ca4d731cef5ded99fa560d7da5938177 |
| h3_luecken_t3_e25_s_einspielen.sql | 44321 | 6e7a6f4bee5958a80ee0a4a032b8b551 |
| h3_luecken_t3_e25_s_ruecknahme.sql | 39260 | 03320d11464342d48f546c1f01ebd85e |
| h3_luecken_t3_e60_u_probe.sql | 38197 | 79005e86bcdd3174791786401ab94a19 |
| h3_luecken_t3_e60_u_einspielen.sql | 38203 | 8e94beaef673a4ab5d89adda62f0c0b0 |
| h3_luecken_t3_e60_u_ruecknahme.sql | 19677 | a917ed87b97500692e64fb9deff6644f |
| h3_luecken_t3_e60_s_probe.sql | 41217 | b5eb509bd26e59f40b4e312593a71e7c |
| h3_luecken_t3_e60_s_einspielen.sql | 41223 | 0f24ec263c9cf13f158b6717f55fc87f |
| h3_luecken_t3_e60_s_ruecknahme.sql | 37539 | 7212fada4b18134d8a4fe0ad8dbb423c |
| h3_luecken_t3_e85_u_probe.sql | 55889 | 542fbcfda535df1a7761f297003a1a59 |
| h3_luecken_t3_e85_u_einspielen.sql | 55895 | 011b3040876a8c35e2dbd496de9eed3c |
| h3_luecken_t3_e85_u_ruecknahme.sql | 19731 | 7ab29416f10ffc8f83c9f8134d4b4000 |
| h3_luecken_t3_e85_s_probe.sql | 41413 | d169958359c9da15b51d87975ace4250 |
| h3_luecken_t3_e85_s_einspielen.sql | 41419 | 20cf35fe3f763f93d5bf0ac7578f92af |
| h3_luecken_t3_e85_s_ruecknahme.sql | 36527 | 2be3bda36a8f776477c77cac428cc63b |
| h3_luecken_t3_e307_u_probe.sql | 48339 | 393bd163dc46dce55fc990d8c0065b9d |
| h3_luecken_t3_e307_u_einspielen.sql | 48345 | 776ba801bbdca1a00a4a931151e6c1d8 |
| h3_luecken_t3_e307_u_ruecknahme.sql | 19763 | bda6b9c1b8fb5c4ab98d2ed4b34fcde7 |
| h3_luecken_t3_e307_s_probe.sql | 39830 | 323df3c88ce1595553ae8b43b5c5c5ce |
| h3_luecken_t3_e307_s_einspielen.sql | 39836 | ec55c580fc5fb24ef1ee67642f1f6db8 |
| h3_luecken_t3_e307_s_ruecknahme.sql | 35500 | 441419e958013a27b0f9540c47a6a18e |
| h3_luecken_t3_e17_u_probe.sql | 67389 | 7a25101f15e2562bc235fa80fb3148ad |
| h3_luecken_t3_e17_u_einspielen.sql | 67395 | 7ffd60734547b1d49d53bd01ff9980c2 |
| h3_luecken_t3_e17_u_ruecknahme.sql | 19767 | 7fba26e0e0a5a5f4fa0007f6574d14b1 |
| h3_luecken_t3_e17_s_probe.sql | 48793 | 2a7d864ecfe0a005c7310ed2aac42fde |
| h3_luecken_t3_e17_s_einspielen.sql | 48799 | 09358e4eaf794e1b5ff5ff4b62200486 |
| h3_luecken_t3_e17_s_ruecknahme.sql | 43420 | 1090f9091402619c0c4f230f9e345698 |
| h3_luecken_t3_e33_u_probe.sql | 47938 | 295ee95839448a0fc394ea2009dd75e9 |
| h3_luecken_t3_e33_u_einspielen.sql | 47944 | f2a048fe4718deb6801d6b02d778e55e |
| h3_luecken_t3_e33_u_ruecknahme.sql | 19689 | 6f272fa7bb92e4e04677b2281851382b |
| h3_luecken_t3_e33_s_probe.sql | 48231 | dd91caf80085379ab5d35eb164f2fa23 |
| h3_luecken_t3_e33_s_einspielen.sql | 48237 | 2026230259939ac173f84426c6f836cb |
| h3_luecken_t3_e33_s_ruecknahme.sql | 44367 | 27743068967cd4b075643652df48626b |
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
