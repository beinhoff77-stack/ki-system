# Tranche 3 und 4 – Gesamtmanifest (neun Etappen in sechs freigegebenen Einheiten)

Stand 17.12.2026 abends. Erzeugt von `tools/h3_nachweis/manifest_t3.py`. Ergänzt `h3-luecken-t3.md` (Bauplan). **Nichts davon ist eingespielt.** Echte Datenbank: nur SELECT.
Die 36 Paketdateien sind unverändert seit Commit `c9906d34d35a94c525bc6bb83e574587d271b171` (md5 unten = md5 im Bauplan = md5 des Abrufs von raw.githubusercontent.com).

## 1 Inhalt je Einheit und Lernziel
| Einheit | Etappe | Platz | Pflicht/Kür | Stadt (GeoNames) | Übung S1/S2/S3 | Test | Korrektur | Sicherung | Bonus | Summe | Fehlbilder | nicht schwer (Plätze) | Regel (weitere) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 25 gleichungen.quadratisch | gerundet | 2 von 10 | Pflicht | Bucheon (1838716, 37.49889 / 126.78306) | 4/7/8 | 1 | 3 | 6 | 2 | 31 | 57 | 349, 394 | id.algebra.gleichung_loesen (id.zahlen.hoch_zurueck) |
| 25 gleichungen.quadratisch | klammer | 3 von 10 | Pflicht | Goyang (1842485, 37.65639 / 126.835) | 6/6/8 | 1 | 3 | 6 | 2 | 32 | 57 | – | id.algebra.gleichung_loesen (id.zahlen.hoch_zurueck) |
| 60 funktionen.exponential_log | exp_log | 8 von 8 | Pflicht | Al-Ain (292913, 24.19167 / 55.76056) | 7/9/8 | 1 | 3 | 6 | 2 | 36 | 54 | 85, 356 | id.zahlen.hoch_zurueck (id.funktionen.zuordnung) |
| 85 funktionen.reihen | explizit | 1 von 10 | Kür (lernziele_vertiefung) | Sumgait (584923, 40.58972 / 49.66861) | 7/9/8 | 1 | 3 | 6 | 2 | 36 | 60 | – | id.funktionen.wachstum |
| 85 funktionen.reihen | erkennen | 5 von 10 | Kür (lernziele_vertiefung) | Göyçay (586427, 40.65055 / 47.74219) | 4/6/9 | 1 | 3 | 6 | 2 | 31 | 48 | – | id.funktionen.wachstum |
| 307 abbildungen.kongruenz | verschiebung_eigenschaften | 6 von 6 | Pflicht für rs_I, rs_II_III, myp_extended, myp_standard; Kür für gym_by | Tébessa (2477461, 35.40417 / 8.12417) | 9/6/8 | 1 | 3 | 6 | 2 | 35 | 68 | 364, 402 | id.geometrie.deckungsgleich |
| 17 funktionen.linear | parallelenschar | 9 von 13 | Pflicht | Aksaray (324496, 38.37255 / 34.02537) | 6/7/8 | 1 | 3 | 6 | 2 | 33 | 64 | 347, 369 | id.funktionen.gleichung_form |
| 17 funktionen.linear | sachaufgabe | 12 von 13 | Pflicht | Çankırı (749748, 40.59995 / 33.6153) | 7/10/9 | 1 | 3 | 6 | 2 | 38 | 76 | 393 | id.funktionen.wachstum (id.algebra.gleichung_loesen) |
| 33 stochastik.verknuepft | bedingung_lesen | 10 von 12 | Kür (lernziele_vertiefung) | Mount Isa (2065594, -20.72523 / 139.49727) | 7/6/8 | 1 | 3 | 6 | 2 | 33 | 63 | 485, 488 | id.daten.anteil |

Summe: 305 Aufgaben (197 Übung, 9 Test, 27 Korrektur, 54 Sicherung, 18 Bonus), 305 Regelzeilen (eine je Aufgabe), 547 Fehlbilder, 11 Kennzeichnungen „nicht schwer“. Bei „Übung“ zählt die Tabelle nur den Pool uebung.

Kann-Sätze (Tabelle etappe_text, je Thema und Etappe):
- 25/gerundet: eine Gleichung wie x² = 7 lösen, wenn die Wurzel nicht aufgeht, und beide Lösungen gerundet angeben
- 25/klammer: eine Gleichung wie (x − 3)² = 16 durch Wurzelziehen lösen und beide Lösungen angeben
- 60/exp_log: die Umkehrfunktion von bˣ mit dem Logarithmus angeben und Werte wie f⁻¹(68) für f(x) = 2ˣ + 4 berechnen
- 85/explizit: mit einer Formel wie aₙ = 3n − 2 jedes Glied einer Folge direkt berechnen und prüfen, ob eine Zahl in der Folge vorkommt
- 85/erkennen: an Differenzen und Quotienten erkennen, ob eine Folge arithmetisch oder geometrisch ist, und sie fortsetzen
- 307/verschiebung_eigenschaften: begründen, dass beim Verschieben Längen, Winkel und Flächen gleich bleiben und jede Strecke parallel zu ihrer Bildstrecke ist
- 17/parallelenschar: bei einer Schar paralleler Geraden y = m · x + t das t für die Gerade durch einen Punkt berechnen
- 17/sachaufgabe: bei Tarifen mit Grundgebühr aus einer Angabe den Preis pro Einheit oder die Grundgebühr berechnen und zwei Tarife vergleichen
- 33/bedingung_lesen: an einer Aussage wie „70 % der Hundebesitzer gehen spazieren“ erkennen, welche Gruppe die Bedingung ist, und P(A | B) nicht mit P(B | A) verwechseln

## 2 Paketdateien (je Einheit sechs, unter `tools/tests/aus/`)
| Datei | Bytes (= octet_length) | md5 |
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
| h3_luecken_t3_abgleich_abfragen.sql (nur SELECT) | 3883 | 44a2f5463304761a51d604d0d690e35c |

## 3 Ausgangs- und Zielhashes
| Einheit | Inhalt md5 vorher (= Datenbank 17.12.) | Inhalt md5 nach Paket S | Etappen-Städte des Landes md5 vorher | nachher | neue Aufgaben: Anzahl, Satz-md5 unsichtbar | Satz-md5 sichtbar |
|---|---|---|---|---|---|---|
| 25 | d8678d8dee436d4c0bbc968d090ee1bf | 11a614e31f341a9ae07d19f462f79c69 | c77b09c8c0b7ab3c4f25297c5880f434 | e1f7492e29110a9acaaa6ad6380defb4 | 63, 1b803ce74cfb9ef53b7da55e491551e9 | c43ee04d374e53981c38e415a12b4536 |
| 60 | ae5c24d653d924acb093afa742c2466c | 22cd9ed70b36721dc7db44df76ea644f | ec9ea7b5f7f4452a394f22dc4ffece60 | ec9ea7b5f7f4452a394f22dc4ffece60 | 36, 54a81992a52bd0a64a4aced68932bbbb | 7fac5b9f5d37bf78b2f7d9846bfae3e7 |
| 85 | bf463299bf0e080d7ed6f916e18bc07b | 45384a579a40d67012cd9cf431e9a741 | 4fcd2a4c7816f737ea44fdc5244bfc81 | c107c7eebad54e110a09c7ff3b860134 | 67, cc26520d45a88eecac36a1772dce05d4 | 40e91f19a53627f008513811d9a59e06 |
| 307 | d7a0de6a8d8f6a375395d4da0c837b77 | 701b468d8d3ff489a2a0070c6fcb6006 | 69e4ff2ee8b6e7e6f9d45866b2a11bff | 69e4ff2ee8b6e7e6f9d45866b2a11bff | 35, 8cd3492a3d7fd2c6cf9b876d3663a422 | a8c6f576d8f406fe84a7f2a029d27f46 |
| 17 | 077014b1aaaf41bd138fb4764e69dbda | 79a74292296b2c11e7fa881a29a47d8f | 180d7f8830afb0c390a8980e82589711 | 799e66ff41c4a515323d361e200ba17e | 71, 24081be1ac306a8de6b898916fff1b62 | 759724beaa66ac1d212c21a0c1b07509 |
| 33 | db10dadce65464bce4fd15e0b0597f72 | 1c4645d16e421cce1f3c70f82948e6a2 | bbb01c5c46a0409e337338e8de1bff74 | 2200c60161f6a946bff37864759cec80 | 33, 60322956847270c56b2c420a1a81efb5 | 9dd809c9d096cca411ecf114fde2a262 |

Gemeinsam gebunden: Auslöser-md5 `1f900da7cccc361d207f1dce89c849a0` (acht Tabellen); Einheiten im Zustand freigegeben, Version 1. Funktionen der Wertungssperre vom 17.12. (im Nachbau md5-gleich): `uebung_pruefen_intern` 2ae0d814a2afc3cb700610bc55b11745, `wdh_aufgabe_waehlen` 2c3d5198dfbd724c06d0349a22a01689.
Die Satz-md5 sind die der Pakete (md5 über die sortierten md5 der kanonischen Aufgabenzeilen ohne id).

## 4 Flugtest und Pflicht vorher/nachher
Fakten aus dem Wege-Test (Nachbau mit echten Funktionstexten, erfundene Kinder) und aus SELECT an der Datenbank (Zahl der Flugtest-Fragen heute).
| Einheit | Etappen | Pflichtziele (gym_by) | Kür-Liste | Flugtest-Fragen (Erstflug) | davon neu | neue Pflicht-Etappen (gym_by) | neue Kür-Etappen (gym_by) | Nachtragstest für Kind mit bestandenem Flugtest (gym_by) |
|---|---|---|---|---|---|---|---|---|
| 25 | 8 → 10 | 8 → 10 | 0 → 0 | 8 → 10 | 2 | gerundet, klammer | – | ja, 2 Frage(n), erst nach Landung der neuen Pflicht-Etappen |
| 60 | 7 → 8 | 6 → 7 | 1 → 1 | 7 → 8 | 1 | exp_log | – | ja, 1 Frage(n), erst nach Landung der neuen Pflicht-Etappen |
| 85 | 8 → 10 | 8 → 8 | 0 → 2 | 8 → 10 | 2 | – | explizit, erkennen | nein („Der Blocktest ist schon abgeschlossen“) |
| 307 | 5 → 6 | 0 → 0 | 5 → 6 | 5 → 6 | 1 | – | verschiebung_eigenschaften | nein („Der Blocktest ist schon abgeschlossen“) |
| 17 | 11 → 13 | 8 → 10 | 3 → 3 | 11 → 13 | 2 | parallelenschar, sachaufgabe | – | ja, 2 Frage(n), erst nach Landung der neuen Pflicht-Etappen |
| 33 | 11 → 12 | 5 → 5 | 6 → 7 | 11 → 12 | 1 | – | bedingung_lesen | nein („Der Blocktest ist schon abgeschlossen“) |

Einheit 307 für rs_I (ebenso rs_II_III, myp_*): Pflichtziele 5 → 6, Nachtragstest ja (1 Frage). Beide echten Kinder sind gym_by: für sie ist die neue Etappe in 307 Kür.

## 5 Wirkung von Paket S (Befunde, im Nachbau gemessen)
1. **Flugtest (Erstflug):** je neuer Etappe eine Frage mehr, auch bei Kür-Etappen (der Flugtest nimmt alle freigegebenen Test-Aufgaben der Einheit). Zahlen in Abschnitt 4.
2. **Flugtest wartet auf alle Etappen, auch Kür:** Ein Kind, das alle alten Etappen gelandet, den Flugtest aber noch nicht gemacht hat, bekommt nach Paket S „etappen_offen“ mit ALLEN neuen Etappen (Pflicht und Kür) und muss sie erst landen. Grund: Regel FT-A in `test_bereit` („Flugtest erst, wenn ALLE Etappen der Einheit geschafft sind“). Gemessen in allen sechs Einheiten.
3. **Kind mit bestandenem Flugtest, neue PFLICHT-Etappe (25, 60, 17; 307 nur rs/myp):** Flug springt von „erledigt“ auf „läuft“, der Ort ist nicht mehr abgeschlossen, Testart „nachtrag“. Nach Landung der neuen Pflicht-Etappen genau ein Nachtragstest mit einer Frage je neuer Pflicht-Etappe; nach Bestehen ist alles wieder „erledigt“/abgeschlossen. Sterne für Flug/Ort werden dabei nicht erneut geprüft (nicht gemessen).
4. **Kind mit bestandenem Flugtest, nur neue KÜR-Etappen (85, 33; 307 für gym_by):** Flug bleibt „erledigt“, Ort-Stand unverändert, kein Nachtragstest. Die Kür-Etappe erscheint offen in der Etappenliste.
5. **Kür-Frage im Flugtest falsch, sonst alles richtig:** Einheit trotzdem abgeschlossen (85: 8 von 10, 33: 11 von 12), Zielstand der Kür-Etappe „fehler“ (pflicht false), Flug „erledigt“. Einheit 307 für gym_by hat keine Pflicht-Etappe: dort ist „einheit_abgeschlossen“ schon heute false (vor und nach dem Paket gleich).
6. **Zielstände:** Das Lesen der Einheit legt je Kind und neuer Etappe eine Zeile „offen“ an (Pflicht wie die Liste der Gruppe); alte Zielstände, Karten, Versuche, Sterne bleiben unverändert (Fingerabdruck aller Kinderzeilen gleich).
7. **Wiederholung, Mischkarten, Nachprüfung:** für die alten Etappen unverändert. Neue Aufgaben kommen erst in Wiederholung und Mischkarten, wenn die Karte der neuen Etappe sitzt (dann ja: gemessen). Vorher enthält die Mischkarten-Wahl keine neue Aufgabe.
8. **Expeditionen:** Keine der 37 Expeditionen nennt eine der neun neuen Etappen (SELECT 17.12.; in den sechs Themen nennen 7 Expeditionen nur verschiebung, zwei_punkte, aufstellen, graph_ablesen, schnittpunkte). Im Nachbau mit genau diesen Voraussetzungen: Angebote, Zustände, Staffel und Katalog vor und nach Paket S gleich.
9. **Route/Reisekarte:** neue Stadt je Etappe am vorgesehenen Platz; der Ort eines Kindes mit bestandenem Flugtest wird bei neuer Pflicht-Etappe wieder „nicht abgeschlossen“ (Punkt 3).

### Die drei Konten in der echten Datenbank (SELECT 17.12.2026, nur Anzahlen)
| Konto | Einheit im Plan (Route-Zeile des Ortes) | Zielstände / Karten / Tests / Versuche in den sechs Einheiten |
|---|---|---|
| Kind 1 (gym_by, Klasse 5) | Ort der Einheit 85 als Zusatz (offen); die anderen fünf nicht | keine (0 / 0 / 0 / 0) |
| Kind 2 (gym_by, Klasse 8) | Ort der Einheit 17 (normal, offen), Ort der Einheit 307 (normal, offen; Thema als Zusatz eingeplant), Ort der Einheit 85 als Zusatz (offen); 25, 60, 33 nicht | keine (0 / 0 / 0 / 0) |
| Testkonto | keine der sechs | keine (0 / 0 / 0 / 0) |

Folge (Annahme, solange das so bleibt): Kein Konto hat in den sechs Einheiten einen bestandenen Flugtest oder eine Landung, also entsteht durch Paket S heute kein Nachtragstest und kein Rückfall eines Fluges. Die Route-Zeile gilt je Ort (Block); ob das Thema innerhalb des Ortes ausgelassen ist, wurde mitgelesen (bei keinem ausgelassen). Vor Paket S erneut prüfen: Abgleich-Abfrage, Spalten versuche_neu, staende_neu, laufende_tests.

## 6 Unsichtbar-Nachweis nach Paket U
Am Nachbau (je Einheit vier bis acht erfundene Kinder: Flugtest bestanden / alles gelandet / mittendrin mit Fehlern / neu):
- Alle Lese-Auskünfte sind nach Paket U WORTGLEICH zum Stand davor (je Einheit 397 bis 651 Aufrufe, zusammen 3 065): `einheit_lesen_intern` (Etappenliste, Übungsauswahl, Bonus, Erklärkarten, Kann-Sätze), `etappen_stand`, `etappen_alle`, `etappe_jetzt`, `stufe_etappen`, `pflicht_lernziele`, `test_bereit`, `nachtest_stand`, `nachtest_auswahl`, `thema_stand`, `thema_stufe`, `ort_stand`, `flug_karte`, `cockpit_lesen`, `cockpit_bearbeitungen`, `cockpit_np_karten`, `cockpit_besprechung_lesen`, `cockpit_s3_flug`, `cockpit_s3_etappe`, `cockpit_neue_aufgabe`, `cockpit_nachpruefung`, `ueb_s1_etappen`, `ueb_s2_etappen`, `ueb_s2_karte`, `ueb_s3_pruefung`, `reise_karte`, `reiseoptionen`, `lehrplan_thema`, `lehrplan_matrix`, Expeditionen, `nachbessern`, `wdh_aufgabe_da`, `karte_ziel`.
- In keiner Antwort steht die Kennung einer neuen Aufgabe (Suche über alle Zahlen; neue Aufgaben haben im Test Kennungen ab 5 000 001). Das gilt auch für die Wege mit Zufallswahl und die schreibenden Wege: `mischkarten_waehlen`, `mischkarten`, `wdh_aufgabe_waehlen`, `wiederholung_intern`, Flugtest-Start und -Ergebnis, Korrektur-Start, Nachtest-Start; keine Zeile in misch_ausgabe zeigt auf eine neue Aufgabe.
- Gezielte Abfrage der NEUEN Etappe liefert nichts: `wdh_aufgabe_da` false, `wdh_aufgabe_waehlen` null, Nachtest-Auswahl leer, Nachprüfung/neue Aufgabe leer.
- Flugtest nach Paket U: weiter eine Frage je alter Etappe; Kind mit bestandenem Flugtest: kein Nachtragstest.
- **Wertungssperre:** Die Antwort eines echten Kindes auf die Kennung einer unsichtbaren Aufgabe wird abgewiesen („Diese Aufgabe ist noch nicht freigegeben“ bei Übung und Bonus, „Keine Übungsaufgabe“ bei Test/Korrektur/Sicherung); alle Tabellen md5-gleich.
- **Befund Testkonto:** Das Testkonto darf eine unsichtbare Aufgabe weiter beantworten (Sperre gilt nur für echte Kinder; so gewollt am 17.12.). Geschieht das zwischen U und S, bricht Paket S ab (Wächter „Versuch auf neue Aufgabe“). Die Kennung bekommt das Testkonto über keinen Leseweg; trotzdem zwischen U und S mit dem Testkonto nichts in den sechs Einheiten beantworten.

Am Funktionstext (215 Funktionen des Nachbaus, 212 davon md5-gleich zur Datenbank): 67 lesen `schule.aufgabe`. 33 davon filtern selbst auf `freigegeben` (darunter alle, die Aufgaben einer Etappe AUSWÄHLEN: `einheit_lesen_intern`, `etappen_stand`, `mischkarten`, `wdh_aufgabe_da`, `wdh_aufgabe_waehlen(_np0)`, `nachtest_auswahl`, `test_starten_intern`, `test_bereit`, `cockpit_neue_aufgabe`, `karte_ziel`, `karte_typen_noetig`, `karte_schwer_noetig`, `uebung_pruefen_intern`). Die übrigen 34 greifen nur über eine Kennung zu, die aus einem Versuch, einer Testsitzung oder einer Karte des Kindes stammt (Cockpit, Überblick, Buchung, Auslöser) – ohne Versuch auf eine neue Aufgabe erreichen sie keine; `np_runde_ergaenzen` wählt über `cockpit_np_aufgabe` (filtert freigegeben) und nur für Etappen mit sitzender Karte. Diese Einteilung ist maschinell nach Textmuster erstellt, nicht Zeile für Zeile gelesen; maßgeblich ist der Wortvergleich oben.

## 7 Reihenfolge des Einspielens und Abgleich
Abruf-Weg je Datei (getestet für alle 36): `net.http_get` auf `https://raw.githubusercontent.com/beinhoff77-stack/ki-system/<commit>/tools/tests/aus/<datei>`, danach in einer EIGENEN frischen Transaktion:
```sql
begin; set local statement_timeout='120s'; set local lock_timeout='3s';
do $abs$ declare t text; begin select content into t from net._http_response where id = <ID>;
  if md5(t) is distinct from '<MD5>' or octet_length(t) <> <BYTES> then raise exception 'RAHMEN: Text weicht ab'; end if;
  <Lernpause prüfen>; if pg_current_xact_id_if_assigned() is not null then raise exception 'RAHMEN: Transaktions-ID schon vergeben'; end if;
  execute t; end $abs$; commit;
```
MD5 und BYTES aus Abschnitt 2. Die Lernpause-Prüfung darf nur lesen. Die Probe endet gewollt mit dem Fehler „PROBELAUF bestanden … Bericht: {…}“ (Transaktion wird zurückgerollt).

Schritte (jede Einheit ist unabhängig; Reihenfolge der Einheiten beliebig, im Test 25, 60, 85, 307, 17, 33):
1. Sicherung: `h3_luecken_t3_sicherung_abfragen.sql` (Ergebnis privat ablegen, nicht ins Repository). Abgleich: alle sechs Zeilen = SOLL „vor“.
2. Je Einheit: U Probe → U Einspielen → Abgleich (diese Einheit = SOLL „nach U“, alle anderen unverändert).
3. Kontrolle nach allen U: 305 neue Aufgaben, 0 sichtbar; Inhalt-md5 aller sechs Einheiten wie vorher; App-Stichprobe (nichts Neues sichtbar).
4. Später, wieder mit Lernpause: Sicherung erneut. Abgleich: versuche_neu, staende_neu, laufende_tests = 0 (sonst bricht Paket S ab).
5. Je Einheit: S Probe → S Einspielen → Abgleich (diese Einheit = SOLL „nach S“).
6. Rücknahme, falls nötig: je Einheit S-Rücknahme, dann U-Rücknahme (bricht ab, sobald ein Kind die neue Etappe berührt hat; unberührte offene Zielstände werden mit entfernt).

Abgleich-Abfrage: `tools/tests/aus/h3_luecken_t3_abgleich_abfragen.sql` (eine SELECT-Abfrage, je Einheit eine Zeile). SOLL (auch als `h3-luecken-t3-abgleich-soll.json`); in allen Ständen status = freigegeben, version = 1, versuche_neu = staende_neu = laufende_tests = 0 (staende_neu wächst nach Paket S durch Lesen von selbst):
| Einheit | Stand | inhalt_md5 | etappen | pflicht | kuer | neu_aufgaben | neu_sichtbar | neu_regel | neu_fehlbild | neu_nicht_schwer | neu_kann | staedte | neu_test_sichtbar | flugtest_fragen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 25 | vor | d8678d8dee436d4c0bbc968d090ee1bf | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 8 |
| 25 | nach U | d8678d8dee436d4c0bbc968d090ee1bf | 8 | 8 | 0 | 63 | 0 | 63 | 114 | 0 | 0 | 8 | 0 | 8 |
| 25 | nach S | 11a614e31f341a9ae07d19f462f79c69 | 10 | 10 | 0 | 63 | 63 | 63 | 114 | 2 | 2 | 10 | 2 | 10 |
| 60 | vor | ae5c24d653d924acb093afa742c2466c | 7 | 6 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 7 |
| 60 | nach U | ae5c24d653d924acb093afa742c2466c | 7 | 6 | 1 | 36 | 0 | 36 | 54 | 0 | 0 | 7 | 0 | 7 |
| 60 | nach S | 22cd9ed70b36721dc7db44df76ea644f | 8 | 7 | 1 | 36 | 36 | 36 | 54 | 2 | 1 | 8 | 1 | 8 |
| 85 | vor | bf463299bf0e080d7ed6f916e18bc07b | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 8 |
| 85 | nach U | bf463299bf0e080d7ed6f916e18bc07b | 8 | 8 | 0 | 67 | 0 | 67 | 108 | 0 | 0 | 8 | 0 | 8 |
| 85 | nach S | 45384a579a40d67012cd9cf431e9a741 | 10 | 8 | 2 | 67 | 67 | 67 | 108 | 0 | 2 | 10 | 2 | 10 |
| 307 | vor | d7a0de6a8d8f6a375395d4da0c837b77 | 5 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 5 |
| 307 | nach U | d7a0de6a8d8f6a375395d4da0c837b77 | 5 | 0 | 5 | 35 | 0 | 35 | 68 | 0 | 0 | 5 | 0 | 5 |
| 307 | nach S | 701b468d8d3ff489a2a0070c6fcb6006 | 6 | 0 | 6 | 35 | 35 | 35 | 68 | 2 | 1 | 6 | 1 | 6 |
| 17 | vor | 077014b1aaaf41bd138fb4764e69dbda | 11 | 8 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 0 | 11 |
| 17 | nach U | 077014b1aaaf41bd138fb4764e69dbda | 11 | 8 | 3 | 71 | 0 | 71 | 140 | 0 | 0 | 11 | 0 | 11 |
| 17 | nach S | 79a74292296b2c11e7fa881a29a47d8f | 13 | 10 | 3 | 71 | 71 | 71 | 140 | 3 | 2 | 13 | 2 | 13 |
| 33 | vor | db10dadce65464bce4fd15e0b0597f72 | 11 | 5 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 0 | 11 |
| 33 | nach U | db10dadce65464bce4fd15e0b0597f72 | 11 | 5 | 6 | 33 | 0 | 33 | 63 | 0 | 0 | 11 | 0 | 11 |
| 33 | nach S | 1c4645d16e421cce1f3c70f82948e6a2 | 12 | 5 | 7 | 33 | 33 | 33 | 63 | 2 | 1 | 12 | 1 | 12 |

Das SOLL „vor“ wurde am 17.12.2026 mit genau dieser Abfrage an der echten Datenbank bestätigt (alle sechs Zeilen gleich).

## 8 Sicherungs-Abfragen
`tools/tests/aus/h3_luecken_t3_sicherung_abfragen.sql` (nur SELECT): je Einheit ein JSON mit Einheitszeile samt Inhalt, neuen Aufgaben, Regel-/Fehlbild-/Nicht-schwer-Zeilen, Kann-Sätzen des Themas, Städten des Landes und Zählern (Versuche, Stände, laufende Tests), dazu md5. Zweimal ausführen: vor Paket U und vor Paket S. Enthält Aufgaben- und Einheitsinhalt, keine Namen.

## 9 Nachrechnen der Aufgaben
`tools/h3_nachweis/nw2_t3.py`, Nachweis-Datei `h3-luecken-t3-nachrechnen.json`: **305 von 305 Aufgaben mindestens zweifach bestätigt**, einfach 0, ohne 0; Abweichungen 0. 113 Aufgaben über die neue Gegenprobe (Rechner Z: Einsetzen, Durchzählen, Nachstellen; exakte Brüche), die übrigen 192 wie bisher (Rechner C + Rechner T bzw. Auswahl über die Fehlbilder).
Bei Auswahl-Aufgaben ist jede Option einzeln rechnerisch als wahr oder falsch belegt; genau die gespeicherte Lösung bleibt übrig. Schärfe-Probe: 261 absichtlich veränderte Lösungen (Zahl ± 1, jede Lücke + 1, jeder andere Index) werden alle abgelehnt.
Grenzen: (a) Rechner C wertet die Rechnung der Entwurfs-Datei aus – unabhängig im Auswerter, nicht im Ansatz. (b) Bei den acht Ablese-Aufgaben (Einheit 17, parallelenschar 25, 27, 102, 204, 205, 308, 311, 312) prüft die Gegenprobe die Zeichnungs-ANGABE (Steigung = Schar im Text, t ganzzahlig und im Bildausschnitt), nicht das gezeichnete Bild in der App. (c) Sprache, Altersangemessenheit und Tipp-Texte sind nicht Teil des Nachrechnens.

Keine falsche Lösung gefunden. Hinweise auf Wortlaut (nicht geändert, Vorschlag):
| Einheit | Etappe | Platz | Hinweis | Vorschlag |
|---|---|---|---|---|
| 307 | verschiebung_eigenschaften | 403 | „fünfmal hintereinander verschoben … alle Dreiecke zusammen“: Lösung 36 zählt das Original mit (6 Dreiecke). Ein Kind kann 30 rechnen; das Fehlbild dazu ist vorhanden („Original nicht mitgezählt“). Leicht mehrdeutig. | Text ergänzen: „Welche Fläche bedecken das Original und die fünf Bilder zusammen?“ |
| 17 | sachaufgabe | 104, 105 | „Bei welcher Menge kosten beide gleich viel?“ – „Menge“ ist ungenau (Kilometer bzw. Stunden), Rechnung eindeutig. | „Bei wie vielen Kilometern/Stunden …“ |
| 33 | bedingung_lesen | 500–502 | „Also gehören 60 % aller mit „Helm“ zur Gruppe „Radfahrer“.“ – holprig, aber eindeutig. | „Also sind 60 % aller Helmträger Radfahrer.“ |

## 10 Überschneidungen (nur gelesen, Vorschlag)
**Einheit 60, exp_log gegen logfunktion.** Von den 24 Übungen von exp_log sind 9 nach Aufgabenart und Rechnung nahezu gleich zu logfunktion: 6 × „f⁻¹(v) = log_b v berechnen“ (Stufe 1; logfunktion: „f(v) für f(x) = log_b(x)“), 2 × „Punkt auf bˣ gegeben, Punkt auf log_b gesucht“ (Plätze 87, 90), 1 × „Basis b aus einem Punkt“ (Platz 390; logfunktion mit anderen Zahlen). Wortgleich in den Zahlen:
- Platz 90 (Übung, Stufe 2: P(2 | 9) auf 3ˣ → Punkt auf log₃) hat dieselben Zahlen wie die freigegebene FLUGTEST-Aufgabe von logfunktion (Datenbank-Aufgabe 10069, SELECT 17.12.). **Empfehlung: diese eine Aufgabe sperren** (sonst übt das Kind die Testfrage vorab).
- Platz 87 (P(2 | 100) auf 10ˣ) hat dieselben Zahlen wie eine freigegebene Übung von logfunktion (10016). Empfehlung: so lassen (Übung gegen Übung, unschädlich) oder mit sperren.
- Plätze 74, 75 (log₅ 125, log₃ 27): die gleichlautenden logfunktion-Aufgaben sind in der Datenbank nicht freigegeben – kein Doppel.
Eigenständig sind 15 Übungen (Umkehrwert mit Verschiebung wie 2ˣ + 4, Umkehrfunktion angeben, Einkleidung, Rückwärts, Begründen, Prüfungsaufgabe) ; die 12 Test-/Korrektur-/Sicherungs-/Bonus-Aufgaben haben kein Zahlen-Doppel in der Themen-Datei. Sperren heißt hier: nach Paket S ein eigener kleiner Schritt (freigegeben = false für Platz 90), NICHT Paket ändern; danach Landbarkeit von exp_log neu prüfen (Stufe 2 hätte dann 8 statt 9 Übungen, der Typ „darstellung“ bliebe über Platz 87).

**Einheit 17, sachaufgabe Stufe 1 gegen deuten.** sachaufgabe hat 7 Übungen in Stufe 1: 6 × „Grundgebühr + m je Einheit, Kosten für x berechnen“, 1 × „welcher Term“. In deuten gibt es dieselbe Rechnung (Wert einsetzen) nur zweimal (Kerze, Stufe 1; Lieferdienst, Stufe 3) und immer mit fertiger Formel; deuten Stufe 1 fragt sonst nach der Bedeutung von m und t. Kein Paar mit gleichen Zahlen oder gleichem Kontext-Wortlaut. Nahezu gleich nach Art: 6 (die Einstiegs-Rechnungen); wortgleich: 0. **Empfehlung: so lassen** – der Text-zu-Term-Schritt ist neu, und Stufe 1 ist der Einstieg der Etappe. Am Rand ähnlich: sachaufgabe 104/105 (zwei Tarife gleich teuer) und deuten Stufe 3 (Taxi A/B, Kerze A/B) – andere Zahlen, so lassen.

## 11 Testzahlen (17.12.2026)
| Test | Ergebnis |
|---|---|
| `tools/tests/h3_luecken_t3_test.py` (Pakete: Probe, Einspielen, Zweitlauf, Rücknahme, Abbrüche, Wächter, Nicht-Superuser) | 922 OK, 0 Fehler (alle sechs Einheiten, ohne Reihenfolgen; Lauf dieses Helfers) |
| dieselbe Datei, alle Reihenfolgen der Einheiten | 720 Reihenfolgen + verschränkt OK (Lauf des Bau-Helfers, Commit c9906d34; hier nicht wiederholt) |
| `tools/tests/h3_luecken_t3_rahmen_test.py --netz` (Abruf-Weg, 36 Dateien, Gegenproben; Abruf von raw.githubusercontent.com md5-gleich) | 211 OK, 0 Fehler (ohne --netz 175) |
| `tools/tests/h3_luecken_t3_wege_test.py` (Unsichtbar nach U, Wirkung von S; 212 von 215 Funktionen md5-gleich zur Datenbank) | 233 OK, 0 Fehler |
| `tools/tests/h3_luecken_t3_abgleich_test.py` (Abgleich nach jedem der 12 Schritte) | 25 OK, 0 Fehler |
| `tools/h3_nachweis/nw2_t3.py --pruefen --mutation` | 305 von 305 zweifach; 261 veränderte Lösungen abgelehnt |
| `tools/h3_nachweis/nw_fb_t3.py` (Fehlbilder, zwei Rechner) | 547 Fehlbilder, 0 Abweichungen |
| `tools/h3_luecken_t3.py --pruefen` | 36 Dateien deckungsgleich mit dem Erzeuger |

## 12 Was nicht geprüft ist
- Kein Lauf an der echten Datenbank (auch keine Probe). `pg_net` selbst ist nicht nachgebaut: Im Nachbau ersetzt eine Tabelle `net._http_response(id, content)` die Antwort; dass `net.http_get` den Text unverändert ablegt, ist nur über den Abruf per curl belegt (md5/Bytes gleich).
- Der Nachbau hat die echten Funktionstexte (212 von 215; nicht echt: `aufgabe_bedingung_schutz`, `bed_gueltig`, `flug_abschluss`), aber nachgebaute Tabellen und nur 215 der 338 Funktionen. Nicht nachgebaut und damit nicht geprüft: Zusatz-Flüge (`zusatz_*`, Auslöser karte_zusatz_abschluss – betrifft Kind 2 in Einheit 307 und beide Kinder in Einheit 85, dort heute ohne Stände), Sterne nach Tests (`sterne_aus_test`), Routen-Auslöser, `wackelt_*`, `schuljahr_*`, `kind_s1_*`, `plan_setzen_intern`, die api.*-Schicht und die App selbst.
- Die alten Etappen des Nachbaus haben erfundene Aufgaben (je Etappe drei Übungen, eine Test-, eine Korrektur-Aufgabe). In Einheit 17 hat die Datenbank je alter Etappe zwei Test-Aufgaben mit Verstehens-Ersatz (aufgabe_vtest); der Nachbau hat eine – die Zahl der Flugtest-Fragen ist gleich (11, per SELECT bestätigt), die Auswahl der alten Fragen nicht nachgestellt.
- Lehrplan-Ansichten (`thema_lage*`): Kein Lehrplan-Eintrag nennt eine der neun Etappen (SELECT); die Ansichten selbst sind nur als Gerüst vorhanden.
- Städte: aus der lokalen GeoNames-Kopie, nicht online gegengeprüft (wie im Bauplan).
- Wortlaut, Tipps, Erklärkarten und Fehlbild-Texte sind nicht erneut gelesen; das Nachrechnen betrifft nur Lösung und Optionen.
- Die Überschneidungs-Bewertung vergleicht mit der Themen-Datei im Zweig; gegen die Datenbank geprüft wurden nur die genannten Einzelaufgaben der Einheit 60.
