# Tranche 3 und 4 – Gesamtmanifest (neun Etappen in sechs freigegebenen Einheiten)

Stand 18.12.2026: Auflagen 2243 der Gegenprüfung und Durchsicht 132f6ef6 eingearbeitet (Abschnitte 13 und 14). Erzeugt von `tools/h3_nachweis/manifest_t3.py`. Ergänzt `h3-luecken-t3.md` (Bauplan). **Nichts davon ist eingespielt.** Echte Datenbank: nur SELECT.
Die 36 Paketdateien sind am 18.12. neu erzeugt (md5 unten = md5 im Bauplan = md5 des Abrufs von raw.githubusercontent.com für Commit `e35b2d31fb1d9ef9fae4ff1dfa5b56eb6f999d00`, Rahmen-Test --netz).

## 1 Inhalt je Einheit und Lernziel
| Einheit | Etappe | Platz | Pflicht/Kür | Stadt (GeoNames) | Übung S1/S2/S3 | Test | Korrektur | Sicherung | Bonus | Summe | Fehlbilder | nicht schwer (Plätze) | Regel (weitere) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 25 gleichungen.quadratisch | gerundet | 2 von 10 | Pflicht | Bucheon (1838716, 37.49889 / 126.78306) | 4/7/8 | 1 | 3 | 6 | 2 | 31 | 57 | 349, 394 | id.algebra.gleichung_loesen (id.zahlen.hoch_zurueck) |
| 25 gleichungen.quadratisch | klammer | 3 von 10 | Pflicht | Goyang (1842485, 37.65639 / 126.835) | 6/6/8 | 1 | 3 | 6 | 2 | 32 | 57 | – | id.algebra.gleichung_loesen (id.zahlen.hoch_zurueck) |
| 60 funktionen.exponential_log | exp_log | 8 von 8 | Pflicht | Al-Ain (292913, 24.19167 / 55.76056) | 7/8/8 | 1 | 3 | 6 | 2 | 35 | 53 | 85, 356 | id.zahlen.hoch_zurueck (id.funktionen.zuordnung) |
| 85 funktionen.reihen | explizit | 1 von 10 | Kür (lernziele_vertiefung) | Sumgait (584923, 40.58972 / 49.66861) | 7/9/8 | 1 | 3 | 6 | 2 | 36 | 60 | – | id.funktionen.wachstum |
| 85 funktionen.reihen | erkennen | 5 von 10 | Kür (lernziele_vertiefung) | Göyçay (586427, 40.65055 / 47.74219) | 4/6/9 | 1 | 3 | 6 | 2 | 31 | 48 | – | id.funktionen.wachstum |
| 307 abbildungen.kongruenz | verschiebung_eigenschaften | 6 von 6 | Pflicht für rs_I, rs_II_III, myp_extended, myp_standard; Kür für gym_by | Tébessa (2477461, 35.40417 / 8.12417) | 9/6/8 | 1 | 3 | 6 | 2 | 35 | 68 | 364, 402 | id.geometrie.deckungsgleich |
| 17 funktionen.linear | parallelenschar | 9 von 13 | Pflicht | Aksaray (324496, 38.37255 / 34.02537) | 6/7/8 | 1 | 3 | 6 | 2 | 33 | 64 | 347, 369 | id.funktionen.gleichung_form |
| 17 funktionen.linear | sachaufgabe | 12 von 13 | Pflicht | Çankırı (749748, 40.59995 / 33.6153) | 7/10/9 | 1 | 3 | 6 | 2 | 38 | 76 | 393 | id.funktionen.wachstum (id.algebra.gleichung_loesen) |
| 33 stochastik.verknuepft | bedingung_lesen | 10 von 12 | Kür (lernziele_vertiefung) | Mount Isa (2065594, -20.72523 / 139.49727) | 7/6/8 | 1 | 3 | 6 | 2 | 33 | 63 | 485, 488 | id.daten.anteil |

Summe: 304 Aufgaben (196 Übung, 9 Test, 27 Korrektur, 54 Sicherung, 18 Bonus), 304 Regelzeilen (eine je Aufgabe), 546 Fehlbilder, 11 Kennzeichnungen „nicht schwer“. Bei „Übung“ zählt die Tabelle nur den Pool uebung.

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
| h3_luecken_t3_sicherung_roh_abfrage.sql (nur SELECT) | 7211 | bde94adccc00e6b27ea65d4a45bdd88c |
| h3_luecken_t3_sicherung_roh_pruefen.sql (nur SELECT) | 6879 | cd28c849603d2dbdc8df8385c6c0fbac |
| h3_luecken_t3_sicherung_abfragen.sql (nur SELECT) | 4397 | 3cd2d65ee8c079eea917452cc94252f8 |
| h3_luecken_t3_abgleich_abfragen.sql (nur SELECT) | 4288 | 1e4e21c8e7d87107ab50804a2888667f |

## 3 Ausgangs- und Zielhashes
| Einheit | Inhalt md5 vorher (= Datenbank 17.12.) | Inhalt md5 nach Paket S | Etappen-Städte des Landes md5 vorher | nachher | neue Aufgaben: Anzahl, Satz-md5 unsichtbar | Satz-md5 sichtbar |
|---|---|---|---|---|---|---|
| 25 | d8678d8dee436d4c0bbc968d090ee1bf | e24c9aba05cf3e6de7e9343aef71cfde | c77b09c8c0b7ab3c4f25297c5880f434 | e1f7492e29110a9acaaa6ad6380defb4 | 63, 96266e2fc4c89cd078fb145ce6f9c2f8 | d2e5d89f35f310fac18a13a30005821d |
| 60 | ae5c24d653d924acb093afa742c2466c | a49c85ff8d199c2e48e86489140b6090 | ec9ea7b5f7f4452a394f22dc4ffece60 | ec9ea7b5f7f4452a394f22dc4ffece60 | 35, 01a387c2998ff86eca2bb92da1ba060e | eb34fade9c9a7a1ad7f4c7fb0e4e47e0 |
| 85 | bf463299bf0e080d7ed6f916e18bc07b | d7605a3cbd4883725359a5a80aa113d6 | 4fcd2a4c7816f737ea44fdc5244bfc81 | c107c7eebad54e110a09c7ff3b860134 | 67, e4dbe7f66480fc8fb61b629774ac48c4 | 4ba6e30b929f6872d9fc8efe49b5bc8c |
| 307 | d7a0de6a8d8f6a375395d4da0c837b77 | 85b260a814ff64d8d6866e770df03722 | 69e4ff2ee8b6e7e6f9d45866b2a11bff | 69e4ff2ee8b6e7e6f9d45866b2a11bff | 35, f4e862f169f97b9c54263690609ee545 | 191393c77a8e9a15fd3eb7e1229e3ccf |
| 17 | 077014b1aaaf41bd138fb4764e69dbda | e59c272afe86b17f2b4a13572aa0813e | 180d7f8830afb0c390a8980e82589711 | 799e66ff41c4a515323d361e200ba17e | 71, 2ca93b08e0e9511d7e1cfb8efeaeec64 | 3bf5d3e2782bbe77c7bb1099d4649ab3 |
| 33 | db10dadce65464bce4fd15e0b0597f72 | 1c4645d16e421cce1f3c70f82948e6a2 | bbb01c5c46a0409e337338e8de1bff74 | 2200c60161f6a946bff37864759cec80 | 33, 34f924f0b54ceadc747b133610a5d93e | 30a7a4ddfd5acc6675fade9eef0da75c |

Gemeinsam gebunden: Auslöser-md5 `1f900da7cccc361d207f1dce89c849a0` (acht Tabellen); Einheiten im Zustand freigegeben, Version 1. Funktionen der Wertungssperre vom 17.12. (im Nachbau md5-gleich): `uebung_pruefen_intern` 2ae0d814a2afc3cb700610bc55b11745, `wdh_aufgabe_waehlen` 2c3d5198dfbd724c06d0349a22a01689.
Die Satz-md5 sind die der Pakete (md5 über die sortierten md5 der kanonischen Aufgabenzeilen ohne id).
**Funktionsbindung (Auflage 2243 C):** Paket U und S (Probe und Einspielen, nicht die Rücknahmen) prüfen am Anfang md5(pg_get_functiondef) ALLER 103 Funktionen in schule und api, deren Text schule.aufgabe, aufgabe_regel oder aufgabe_fehlbild nennt (Liste mit md5: `tools/h3_nachweis/t3_funktionen.json`, SELECT 18.12.), und brechen bei jeder abweichenden, fehlenden oder neuen Funktion ab; zusätzlich ausdrücklich `uebung_pruefen_intern` = 2ae0d814a2afc3cb700610bc55b11745 und `wdh_aufgabe_waehlen` = 2c3d5198dfbd724c06d0349a22a01689. Die Liste umfasst alle Funktionen, auf denen der Unsichtbar-Nachweis beruht (79 davon im Nachbau, die übrigen 24 in `h3-luecken-t3-unsichtbar-wege.md` Zeile für Zeile belegt). Rücknahmen sind nicht gebunden, damit sie auch nach einem App-Update laufen.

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
10. **Zusatzflug (neu gemessen 18.12.):** Ein schon „geschaffter“ Zusatzflug bleibt nach Paket S geschafft (zusatz_geschafft bleibt, Sterne nicht zurück), zeigt aber die neuen Etappen als nicht gelandet (z. B. 85: 8 von 10) und zusatz_gelandet = false. Ein Zusatzflug, der noch nicht geschafft ist, braucht nach Paket S auch die neuen Etappen. Beide echten Kinder haben in 85/307 heute keine Landung (SELECT 17.12.).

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

**Neu (Auflage 2243 D):** Der Wege-Nachbau hat jetzt 230 Funktionen, alle md5-gleich zur Datenbank (SELECT 18.12.), darunter die echten Texte von aufgabe_bedingung_schutz, bed_gueltig, flug_abschluss und die Zusatzflug-, Schuljahr- und Kind-S1-Funktionen samt Auslösern (karte_zusatz_abschluss, route_zusatz_abschluss, lernender_zusatz_abgleich). Je Einheit ein Kind mit Zusatzflug (Thema als Zusatz eingeplant, wie 85 bei Kind 1 und 2, 307 bei Kind 2): alle Zusatz-/Schuljahr-/Kind-S1-/Flug-Auskünfte vor und nach U wortgleich, der Zusatz-Abschluss durch die letzte Landung bucht ohne und mit U dasselbe. Belege je Funktion und api-Schicht: `h3-luecken-t3-unsichtbar-wege.md`. **Befund:** In drei Eltern-/Lehrer-Ansichten (api.schule_inhalt_lesen, schule_lehrplan_uebersicht, schule_plan_lesen) erscheinen die unsichtbaren Aufgaben nach U als „nicht freigegeben“ bzw. in den Zählern; Kinder sehen nichts.

Frühere Einteilung (17.12., 215 Funktionen des Nachbaus, 212 davon md5-gleich zur Datenbank): 67 lesen `schule.aufgabe`. 33 davon filtern selbst auf `freigegeben` (darunter alle, die Aufgaben einer Etappe AUSWÄHLEN: `einheit_lesen_intern`, `etappen_stand`, `mischkarten`, `wdh_aufgabe_da`, `wdh_aufgabe_waehlen(_np0)`, `nachtest_auswahl`, `test_starten_intern`, `test_bereit`, `cockpit_neue_aufgabe`, `karte_ziel`, `karte_typen_noetig`, `karte_schwer_noetig`, `uebung_pruefen_intern`). Die übrigen 34 greifen nur über eine Kennung zu, die aus einem Versuch, einer Testsitzung oder einer Karte des Kindes stammt (Cockpit, Überblick, Buchung, Auslöser) – ohne Versuch auf eine neue Aufgabe erreichen sie keine; `np_runde_ergaenzen` wählt über `cockpit_np_aufgabe` (filtert freigegeben) und nur für Etappen mit sitzender Karte. Diese Einteilung ist maschinell nach Textmuster erstellt, nicht Zeile für Zeile gelesen; maßgeblich ist der Wortvergleich oben.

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
1. Sicherung: `h3_luecken_t3_sicherung_roh_abfrage.sql` (ALLE Rohzeilen, Ergebnis privat ablegen, NIE ins Repository; enthält Kinderdaten), Rücklesen sofort: `python3 -I tools/h3_nachweis/sicherung_roh_vergleich.py <Datei> <Ergebnis von h3_luecken_t3_sicherung_roh_pruefen.sql>` → „alle gleich“. Abgleich: alle sechs Zeilen = SOLL „vor“.
2. Je Einheit: U Probe → U Einspielen → Abgleich (diese Einheit = SOLL „nach U“, alle anderen unverändert).
3. Kontrolle nach allen U: 304 neue Aufgaben, 0 sichtbar; Inhalt-md5 aller sechs Einheiten wie vorher; App-Stichprobe (nichts Neues sichtbar).
4. Später, wieder mit Lernpause: Rohdaten-Sicherung erneut (und zurücklesen). Abgleich: versuche_neu, staende_neu, laufende_tests = 0 (sonst bricht Paket S ab).
5. Je Einheit: S Probe → S Einspielen → Abgleich (diese Einheit = SOLL „nach S“).
6. Rücknahme, falls nötig: je Einheit S-Rücknahme, dann U-Rücknahme (bricht ab, sobald ein Kind die neue Etappe berührt hat; unberührte offene Zielstände werden mit entfernt).

Abgleich-Abfrage: `tools/tests/aus/h3_luecken_t3_abgleich_abfragen.sql` (eine SELECT-Abfrage, je Einheit eine Zeile). SOLL (auch als `h3-luecken-t3-abgleich-soll.json`); in allen Ständen status = freigegeben, version = 1, versuche_neu = staende_neu = laufende_tests = 0 (staende_neu wächst nach Paket S durch Lesen von selbst):
Die neuen Aufgaben werden wie in Paket und Sicherung über `variante_gruppe ODER teilfaehigkeit` erfasst; Spalte neu_abweichend (variante_gruppe ≠ teilfaehigkeit) muss in jedem Stand 0 sein.
| Einheit | Stand | inhalt_md5 | etappen | pflicht | kuer | neu_aufgaben | neu_sichtbar | neu_regel | neu_fehlbild | neu_nicht_schwer | neu_kann | staedte | neu_test_sichtbar | flugtest_fragen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 25 | vor | d8678d8dee436d4c0bbc968d090ee1bf | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 8 |
| 25 | nach U | d8678d8dee436d4c0bbc968d090ee1bf | 8 | 8 | 0 | 63 | 0 | 63 | 114 | 0 | 0 | 8 | 0 | 8 |
| 25 | nach S | e24c9aba05cf3e6de7e9343aef71cfde | 10 | 10 | 0 | 63 | 63 | 63 | 114 | 2 | 2 | 10 | 2 | 10 |
| 60 | vor | ae5c24d653d924acb093afa742c2466c | 7 | 6 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 7 |
| 60 | nach U | ae5c24d653d924acb093afa742c2466c | 7 | 6 | 1 | 35 | 0 | 35 | 53 | 0 | 0 | 7 | 0 | 7 |
| 60 | nach S | a49c85ff8d199c2e48e86489140b6090 | 8 | 7 | 1 | 35 | 35 | 35 | 53 | 2 | 1 | 8 | 1 | 8 |
| 85 | vor | bf463299bf0e080d7ed6f916e18bc07b | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 8 |
| 85 | nach U | bf463299bf0e080d7ed6f916e18bc07b | 8 | 8 | 0 | 67 | 0 | 67 | 108 | 0 | 0 | 8 | 0 | 8 |
| 85 | nach S | d7605a3cbd4883725359a5a80aa113d6 | 10 | 8 | 2 | 67 | 67 | 67 | 108 | 0 | 2 | 10 | 2 | 10 |
| 307 | vor | d7a0de6a8d8f6a375395d4da0c837b77 | 5 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 5 |
| 307 | nach U | d7a0de6a8d8f6a375395d4da0c837b77 | 5 | 0 | 5 | 35 | 0 | 35 | 68 | 0 | 0 | 5 | 0 | 5 |
| 307 | nach S | 85b260a814ff64d8d6866e770df03722 | 6 | 0 | 6 | 35 | 35 | 35 | 68 | 2 | 1 | 6 | 1 | 6 |
| 17 | vor | 077014b1aaaf41bd138fb4764e69dbda | 11 | 8 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 0 | 11 |
| 17 | nach U | 077014b1aaaf41bd138fb4764e69dbda | 11 | 8 | 3 | 71 | 0 | 71 | 140 | 0 | 0 | 11 | 0 | 11 |
| 17 | nach S | e59c272afe86b17f2b4a13572aa0813e | 13 | 10 | 3 | 71 | 71 | 71 | 140 | 3 | 2 | 13 | 2 | 13 |
| 33 | vor | db10dadce65464bce4fd15e0b0597f72 | 11 | 5 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 0 | 11 |
| 33 | nach U | db10dadce65464bce4fd15e0b0597f72 | 11 | 5 | 6 | 33 | 0 | 33 | 63 | 0 | 0 | 11 | 0 | 11 |
| 33 | nach S | 1c4645d16e421cce1f3c70f82948e6a2 | 12 | 5 | 7 | 33 | 33 | 33 | 63 | 2 | 1 | 12 | 1 | 12 |

Das SOLL „vor“ wurde am 18.12.2026 mit genau dieser Abfrage an der echten Datenbank bestätigt (alle sechs Zeilen gleich, neu_abweichend 0).

## 8 Sicherungs-Abfragen
**Vollständig (Auflage 2243 B):** `tools/tests/aus/h3_luecken_t3_sicherung_roh_abfrage.sql` (nur SELECT, erzeugt von `tools/h3_nachweis/sicherung_roh_t3.py`): je Einheit und Tabelle eine Zeile mit anzahl, md5 und ALLEN Rohzeilen (jsonb) für 28 Tabellen: einheit, aufgabe (alle der Einheit), aufgabe_regel, aufgabe_fehlbild, aufgabe_vtest, aufgabe_nicht_schwer, etappe_text (Thema), reise_stadt (Land), reise_land, block_thema, dazu die Kinderdaten mit Bezug auf Einheit oder ihre Aufgaben: karte_stand, lernziel_stand, versuch, testsitzung, misch_ausgabe, abgelegt, besprochen, cockpit_besprechung_etappe, cockpit_np_ausgabe, cockpit_np_erstwert, flug_erstabschluss, rueckmeldung, wdh_runde_etappe, wdh_staffel_sicherung, wiederholung, sterne (Bezug aufgabe:/sitzung:/block:), route (Block), zusatz_geschafft (Thema). Gegenstück ohne Zeilen: `h3_luecken_t3_sicherung_roh_pruefen.sql`. Rücklese-Skript: `tools/h3_nachweis/sicherung_roh_vergleich.py` (prüft die Datei in sich – Anzahl, md5 aus den Zeilen – und vergleicht Anzahl+md5 je Tabelle mit der Datenbank; Test `tools/tests/h3_luecken_t3_sicherung_roh_test.py`). Größenmessung (einmal lesend, 18.12., Ergebnis nicht gespeichert): zusammen etwa 2,0 MB jsonb-Text (Einheit 17: 0,57 MB; 33: 0,45; 25: 0,31; 85: 0,27; 60: 0,25; 307: 0,19); Kinderzeilen heute nur route (je Block 1–2). Bei Größengrenzen des Werkzeugs je Einheit ausführen (Zeile in cfg auswählen).

Bisherige Kurz-Sicherung `tools/tests/aus/h3_luecken_t3_sicherung_abfragen.sql` (nur SELECT): je Einheit ein JSON mit Einheitszeile samt Inhalt, neuen Aufgaben, Regel-/Fehlbild-/Nicht-schwer-Zeilen, Kann-Sätzen des Themas, Städten des Landes und Zählern (Versuche, Stände, laufende Tests), dazu md5. Zweimal ausführen: vor Paket U und vor Paket S. Enthält Aufgaben- und Einheitsinhalt, keine Namen.

## 9 Nachrechnen der Aufgaben
`tools/h3_nachweis/nw2_t3.py`, Nachweis-Datei `h3-luecken-t3-nachrechnen.json`: **304 von 304 Aufgaben mindestens zweifach bestätigt**, einfach 0, ohne 0; Abweichungen 0. 113 Aufgaben über die neue Gegenprobe (Rechner Z: Einsetzen, Durchzählen, Nachstellen; exakte Brüche), die übrigen 191 wie bisher (Rechner C + Rechner T bzw. Auswahl über die Fehlbilder).
Bei Auswahl-Aufgaben ist jede Option einzeln rechnerisch als wahr oder falsch belegt; genau die gespeicherte Lösung bleibt übrig. Schärfe-Probe: 261 absichtlich veränderte Lösungen (Zahl ± 1, jede Lücke + 1, jeder andere Index) werden alle abgelehnt.
Grenzen: (a) Rechner C wertet die Rechnung der Entwurfs-Datei aus – unabhängig im Auswerter, nicht im Ansatz. (b) Bei den acht Ablese-Aufgaben (Einheit 17, parallelenschar 25, 27, 102, 204, 205, 308, 311, 312) prüft die Gegenprobe die Zeichnungs-ANGABE (Steigung = Schar im Text, t ganzzahlig und im Bildausschnitt), nicht das gezeichnete Bild in der App. (c) Sprache, Altersangemessenheit und Tipp-Texte sind nicht Teil des Nachrechnens.

Keine falsche Lösung gefunden. Hinweise auf Wortlaut vom 17.12. – am 18.12. im Erzeuger UMGESETZT (Auflage 2243 A2, Wortlaut siehe Abschnitt 13):
| Einheit | Etappe | Platz | Hinweis | Vorschlag |
|---|---|---|---|---|
| 307 | verschiebung_eigenschaften | 403 | „fünfmal hintereinander verschoben … alle Dreiecke zusammen“: Lösung 36 zählt das Original mit (6 Dreiecke). Ein Kind kann 30 rechnen; das Fehlbild dazu ist vorhanden („Original nicht mitgezählt“). Leicht mehrdeutig. | Text ergänzen: „Welche Fläche bedecken das Original und die fünf Bilder zusammen?“ |
| 17 | sachaufgabe | 104, 105 | „Bei welcher Menge kosten beide gleich viel?“ – „Menge“ ist ungenau (Kilometer bzw. Stunden), Rechnung eindeutig. | „Bei wie vielen Kilometern/Stunden …“ |
| 33 | bedingung_lesen | 500–502 | „Also gehören 60 % aller mit „Helm“ zur Gruppe „Radfahrer“.“ – holprig, aber eindeutig. | „Also sind 60 % aller Helmträger Radfahrer.“ |

## 10 Überschneidungen (nur gelesen, Vorschlag)
**Einheit 60, exp_log gegen logfunktion.** Von den 24 Übungen von exp_log sind 9 nach Aufgabenart und Rechnung nahezu gleich zu logfunktion: 6 × „f⁻¹(v) = log_b v berechnen“ (Stufe 1; logfunktion: „f(v) für f(x) = log_b(x)“), 2 × „Punkt auf bˣ gegeben, Punkt auf log_b gesucht“ (Plätze 87, 90), 1 × „Basis b aus einem Punkt“ (Platz 390; logfunktion mit anderen Zahlen). Wortgleich in den Zahlen:
- Platz 90 (Übung, Stufe 2: P(2 | 9) auf 3ˣ → Punkt auf log₃) hat dieselben Zahlen wie die freigegebene FLUGTEST-Aufgabe von logfunktion (Datenbank-Aufgabe 10069, SELECT 17.12.). **Seit 18.12. nicht mehr im Paket** (Auflage 2243 A1; exp_log Stufe 2 jetzt 8 Übungen, landbar: Ziel 6, 2 Typen, 6 zählende schwere Übungen).
- Platz 87 (P(2 | 100) auf 10ˣ) hat dieselben Zahlen wie eine freigegebene Übung von logfunktion (10016). Empfehlung: so lassen (Übung gegen Übung, unschädlich) oder mit sperren.
- Plätze 74, 75 (log₅ 125, log₃ 27): die gleichlautenden logfunktion-Aufgaben sind in der Datenbank nicht freigegeben – kein Doppel.
Eigenständig sind 15 Übungen (Umkehrwert mit Verschiebung wie 2ˣ + 4, Umkehrfunktion angeben, Einkleidung, Rückwärts, Begründen, Prüfungsaufgabe) ; die 12 Test-/Korrektur-/Sicherungs-/Bonus-Aufgaben haben kein Zahlen-Doppel in der Themen-Datei. Der am 17.12. vorgeschlagene Nachschritt (Platz 90 nach Paket S sperren) entfällt, weil Platz 90 gar nicht mehr übernommen wird.

**Einheit 17, sachaufgabe Stufe 1 gegen deuten.** sachaufgabe hat 7 Übungen in Stufe 1: 6 × „Grundgebühr + m je Einheit, Kosten für x berechnen“, 1 × „welcher Term“. In deuten gibt es dieselbe Rechnung (Wert einsetzen) nur zweimal (Kerze, Stufe 1; Lieferdienst, Stufe 3) und immer mit fertiger Formel; deuten Stufe 1 fragt sonst nach der Bedeutung von m und t. Kein Paar mit gleichen Zahlen oder gleichem Kontext-Wortlaut. Nahezu gleich nach Art: 6 (die Einstiegs-Rechnungen); wortgleich: 0. **Empfehlung: so lassen** – der Text-zu-Term-Schritt ist neu, und Stufe 1 ist der Einstieg der Etappe. Am Rand ähnlich: sachaufgabe 104/105 (zwei Tarife gleich teuer) und deuten Stufe 3 (Taxi A/B, Kerze A/B) – andere Zahlen, so lassen.

## 11 Testzahlen (18.12.2026, nach allen Änderungen)
| Test | Ergebnis |
|---|---|
| `tools/tests/h3_luecken_t3_test.py --ohne-ordnungen` (Pakete: Probe, Einspielen, Zweitlauf, Rücknahme, Abbrüche, Wächter, Nicht-Superuser, NEU Funktionsbindung) | 994 OK, 0 Fehler (ein Lauf über alle sechs Einheiten) |
| dieselbe Datei, alle Reihenfolgen der Einheiten (`--nur-ordnungen`, auf drei Läufe verteilt) | 720 Reihenfolgen + verschränkt OK (3 Läufe: 251 + 250 + 250 OK, darin je 10 Nachbau-Prüfungen), 0 Fehler |
| `tools/tests/h3_luecken_t3_rahmen_test.py --netz` (Abruf-Weg, 36 Dateien, Gegenproben, unveränderte Datei bricht am Nachbau an der Bindung ab; Abruf von raw.githubusercontent.com md5-gleich) | 249 OK, 0 Fehler (mit --netz) |
| `tools/tests/h3_luecken_t3_wege_test.py` (Unsichtbar nach U, Zusatzflug, Wirkung von S; 230 von 230 Funktionen md5-gleich zur Datenbank) | 275 OK, 0 Fehler (davon Zusatzflug je Einheit 5 Prüfungen) |
| `tools/tests/h3_luecken_t3_abgleich_test.py` (Abgleich nach jedem der 12 Schritte) | 25 OK, 0 Fehler |
| `tools/tests/h3_luecken_t3_sicherung_roh_test.py` (Rohdaten-Sicherung und Rücklesen) | 10 OK, 0 Fehler |
| `tools/h3_nachweis/nw2_t3.py --pruefen --mutation` | 304 von 304 zweifach (bis 17.12.: 305 von 305); 261 veränderte Lösungen abgelehnt |
| `tools/h3_nachweis/nw_fb_t3.py` (Fehlbilder, zwei Rechner) | 546 Fehlbilder, 0 Abweichungen |
| `tools/h3_luecken_t3.py --pruefen`, `--themen --pruefen`, `--sicherung --pruefen`; `abgleich_t3.py --pruefen`; `sicherung_roh_t3.py --pruefen` | alle deckungsgleich mit dem Erzeuger |

**972 OK gegen 922 OK (Auflage 2243 E/U4):** Beide Zahlen stammen aus derselben Testdatei vom 17.12. ohne Fehler. 972 = Summe von sechs EINZELLÄUFEN je Einheit (163 + 163 + 161 + 161 + 161 + 163, Protokolle /tmp/t3/log/e*.log des Bau-Helfers); jeder Einzellauf zählt die 10 Prüfungen des Nachbaus selbst (Auslöser-md5 und 9 Funktions-md5) mit. 922 = EIN Lauf über alle sechs Einheiten, in dem diese 10 Prüfungen nur einmal zählen: 972 − 5 × 10 = 922. Es fehlt also kein Fall.

## 12 Was nicht geprüft ist
- Kein Lauf an der echten Datenbank (auch keine Probe). `pg_net` selbst ist nicht nachgebaut: Im Nachbau ersetzt eine Tabelle `net._http_response(id, content)` die Antwort; dass `net.http_get` den Text unverändert ablegt, ist nur über den Abruf per curl belegt (md5/Bytes gleich).
- Funktionsbindung am Nachbau: Der Nachbau hat 79 der 103 gebundenen Funktionen. Die Tests ersetzen deshalb GENAU die eine Zeile `v_fn` durch die Werte des Nachbaus (alles andere Byte für Byte gleich, im Test geprüft) und zeigen getrennt: unveränderte Datei bricht ab; geänderte, neue oder fehlende Funktion bricht ab. Dass die 103 md5-Werte der Datei zur echten Datenbank passen, ist per SELECT vom 18.12. belegt (`t3_funktionen.json`), nicht durch einen Lauf dort.
- Nicht nachgebaut (nur am Text belegt, `h3-luecken-t3-unsichtbar-wege.md`): die api.*-Schicht (Rollenprüfung, Anmeldung), wackelt_*, besprochen_aktiv, fehler_gruende, karten_wiederherstellen, versuch_regelbezug, ww_fehlerart, Werkzeug-Funktionen (aufgaben_einfuegen, einheit_abgleichen, expedition_importieren, folge_nachrechnen, thema_teilen_*, tl_*), Sterne nach Tests (`sterne_aus_test`), `plan_setzen_intern`, die App selbst. bed_bewerten fehlt im Nachbau (nur für Antworttyp bedingung, kommt nicht vor).
- Die alten Etappen des Nachbaus haben erfundene Aufgaben (je Etappe drei Übungen, eine Test-, eine Korrektur-Aufgabe). In Einheit 17 hat die Datenbank je alter Etappe zwei Test-Aufgaben mit Verstehens-Ersatz (aufgabe_vtest); der Nachbau hat eine – die Zahl der Flugtest-Fragen ist gleich (11, per SELECT bestätigt), die Auswahl der alten Fragen nicht nachgestellt.
- Lehrplan-Ansichten (`thema_lage*`): Kein Lehrplan-Eintrag nennt eine der neun Etappen (SELECT); die Ansichten selbst sind nur als Gerüst vorhanden.
- Städte: aus der lokalen GeoNames-Kopie, nicht online gegengeprüft (wie im Bauplan).
- Die Rohdaten-Sicherung selbst ist nicht ausgeführt (macht der Nutzer); nur einmal lesend die Größe gemessen.
- Die Frage „Kür sperrt den ersten Flugtest“ (FT-A, Durchsicht §3) ist offen und wird vom Nutzer gesondert entschieden; an Paketen und Funktionen dazu nichts geändert.

## 13 Auflagen 2243 – Stand
| Punkt | Auflage | Stand | Ergebnis |
|---|---|---|---|
| A1 | exp_log Platz 90 (Zahlen = Flugtest 10069) nicht übernehmen; Landbarkeit, Soll, Hashes, Rücknahme neu | erledigt | Erzeuger `weg=[90]`, Fehlbild-Quelle bereinigt. Einheit 60: 35 statt 36 Aufgaben, 53 statt 54 Fehlbilder, Übung S1/S2/S3 7/8/8; karte_ziel 6, Typen 2, zählende schwere Übungen 86, 88, 89, 390, 391, 392 (mit Schalter stufe3_nicht_schwer_an) bzw. 8 ohne. Pakete, Soll, Hashes neu (Abschnitte 2, 3, 7). |
| A2 | Wortlaut 307/403, 17/104–105, 33/500–502 in der Quelle | erledigt | Im Erzeuger (`wort=`; die Entwurfs-Themen-Dateien bleiben, weil ihre Aufgaben per Inhalts-md5 an die freigegebenen Entwurfs-Aufgaben der Datenbank gebunden sind). 403: „Für einen Fries wird ein Dreieck mit 6 cm² Flächeninhalt fünfmal hintereinander um (4 \| 0) cm verschoben; so entstehen fünf Bilder. Wie groß ist die Summe der Flächeninhalte des Originals und der fünf Bilder?“ – Überlappung spielt keine Rolle, 30 ist keine vertretbare Lesart mehr, Fehlbild „30 = Original nicht mitgezählt“ bleibt passend. 104/105: „Bei wie vielen Kilometern …“ / „Bei wie vielen Stunden Leihdauer kosten beide Tarife gleich viel?“. 500–502 und die gleich gebauten Übungen 107, 481, 483: „Also sind 60 % aller Helmträger Radfahrer.“ usw. Nachrechnen angepasst (Folgerung von Hand zugeordnet). |
| A3 | Soll/Ist-Abfrage über variante_gruppe ODER teilfaehigkeit | erledigt | wie Paket/Sicherung; neue Spalte neu_abweichend (Soll 0); Abgleich-Test 25 OK; an der Datenbank (SELECT 18.12.) alle sechs Zeilen = Soll „vor“. |
| B (U1) | vollständige Rohdaten-Sicherung, nur SELECT, Rücklese-Skript | erledigt (Ausführung beim Nutzer) | Abschnitt 8; 28 Tabellen je Einheit, Anzahl + md5 + Zeilen; Rücklese-Skript und Test (10 OK). Keine Daten im Repository. |
| C (U2) | Funktionsbindung in U und S | erledigt | 103 Funktionen md5-gebunden (Abschnitt 3); ausdrücklich uebung_pruefen_intern und wdh_aufgabe_waehlen; Tests: unverändert → Abbruch, geänderte/neue Funktion → Abbruch, geänderte Wertungssperre → Abbruch. |
| D (U3) | Unsichtbarkeit zusatz_*, wackelt_*, schuljahr_*, kind_s1_*, api.* | erledigt, mit Befund | `h3-luecken-t3-unsichtbar-wege.md`; Nachbau 230/230 echt (auch aufgabe_bedingung_schutz, bed_gueltig, flug_abschluss); Zusatzflug-Szenario je Einheit vor/nach U wortgleich. Befund: drei Eltern-/Lehrer-Ansichten zeigen bzw. zählen die unsichtbaren Aufgaben. wackelt_* und api nicht nachgebaut, nur am Text belegt. |
| E (U4) | 972 vs 922 erklären; alle Tests neu | erledigt | Abschnitt 11. |
| F | Manifest neu mit allen md5/Bytes, Hashes, Sollzahlen, Stand der Auflagen | erledigt | dieses Dokument. |

## 14 Durchsicht 132f6ef6 – Stand
| Fund | Stand | Umsetzung |
|---|---|---|
| M1 25 gerundet 395 (Beispiel verrät Lösung) | erledigt | „(z. B. 3,47 als 347)“ |
| M2 17 sachaufgabe Karte ohne Graph | erledigt | Karten-bild `streckung: 1` (neu gerendert: x 0 … 12 km) |
| S1 25 klammer Merke q < 0 | erledigt | Ersatztext übernommen |
| S2 25 gerundet Merke | erledigt | Ersatztext übernommen |
| S3 25 klammer 401 Lösungsweg | erledigt | Ersatztext übernommen |
| S4 60 exp_log Karte Beispiel 2ˣ + 4 | erledigt | Schritt 4 ergänzt |
| S5 60 „log_b x“ (Merke, 390) | erledigt | „Logarithmus zur Basis b“; Nachrechnen angepasst |
| S6 60/356 Ablenker | erledigt | Option „Weil man −4 nicht durch 2 teilen kann.“, Fehlbild-Text ersetzt |
| S7 85 explizit Karte „Zahl kommt vor?“ | erledigt | Schritt ergänzt (40 = a₁₄) |
| S8 85 erkennen 79 Fehlbild 2 | erledigt | Ersatztext |
| S9 307 Wörter Umlaufsinn/Urbild/…treu | erledigt | drei Wörter ergänzt |
| S10 307 „Prüfe am Bild“ ohne Bild | erledigt | 97, 98, 99, 100: „Prüfe mit einer Skizze …“ (Fehlbild-Texte müssen mit „Prüfe“/„Kann es sein“ beginnen, daher nicht „Zeichne …“ am Anfang); ebenso 97 Fehlbild 2 |
| S11 307/405 Schablone | erledigt | „C′(□ \| □); Fläche = □ FE; A′B′ = □ LE“ |
| S12 17 sachaufgabe Merke | erledigt | Ersatztext |
| S13 17 Ablesegrafiken schritt_y 1 | erledigt | alle acht; PNG neu unter /home/claude/h3t34-bilder/neu/ (nicht im Repository) |
| S14 33 480/482 Fehlbild 3 | erledigt | „… Anzahlen von A und B addiert …“ |
| S15 33/107 „Personen“ bei Flügen; Satzschablone 107/481/483 | erledigt | Option „Ja, wenn mehr als 70 Flüge gezählt wurden.“ (Fehlbild-Text dazu angepasst); Satzschablone wie 500–502 geglättet |
| St1 307 A′ statt A' | erledigt | in allen Aufgaben der Etappe |
| St2 307 108/362 „die Zahlen des Vektors“ | erledigt | eigener Fehlbild-Text für beide |
| St3 17 „Tippe den Term ein“ bei Lücken | nicht übernommen | bestehende Konvention (152× im Bestand); Änderung gehört in die App/alle Themen |
| St4 85 erkennen Wörter | erledigt | „nächstes Glied minus/geteilt durch Glied davor“ |
| St5 25/392 Fehlbild 3 | erledigt | Ersatztext |
| St6 25/67 „≈ 9,10“ | erledigt | |
| St7 17 Graphnamen überdecken Linie/Punkt | nicht übernommen | braucht Lage-/Darstellungsänderung der Grafik (neue Koordinaten bzw. App-Darstellung), nicht nur Wortlaut |
| St8 17 „0,35 € pro kWh“ | erledigt | 97 und 217 |
| St9 85/438 Quotienten als Brüche | erledigt | „16/19; 13/16; 10/13“ |
| St10 25 Toleranz | erledigt | antwort_bewerten wertet Betrag(Antwort − Lösung) ≤ Toleranz (einschließlich); in gerundet Toleranz 0,05 bei „eine Dezimale“ (55, 56), 0,005 bei „zwei Dezimalen“ (18 Aufgaben); so gilt nur der richtig gerundete Wert |
| §3 Kür sperrt den ersten Flugtest | offen | Entscheidung des Nutzers; nichts geändert |
