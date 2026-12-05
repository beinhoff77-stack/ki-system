# UEB-S1 – Überblick Stufe 1: Wiederholungs-Matrix und Wiederholungs-Leiste (nur lesen)

Stand 05.12.2026, gebaut, **nicht eingespielt**. Nur lesende Erweiterung der Antwort von `schule_reise_karte`, abwärtsverträglich: neue Felder zusätzlich, bestehende unverändert. Die App-Entwürfe (`LERN_WDH_MATRIX_AN`, Zweig `helfer-app-ueberblick2`) erwarten genau diese Form.

## Stand der Überarbeitung (nach Gegenprüfung 1456)
Das Paket läuft am Stand „WDH-R1 und WDH-R2 eingespielt“ (Nachbau mit Spalte `wdh_fragen`, Tabelle `schule.wdh_rueckwirkung_sicherung`, Zähler-Trigger `karte_wdh_zaehler` ohne Spaltenliste, Regeln `wdh_rueckfall`/`wdh_fragen_zaehlen`, Tabelle der R3-Sicherung). Das Paket legt keinen Trigger an und liest nur; Trigger und neue Spalten stören nicht. Neue Vorbedingung: die R1-Tabelle `schule.wdh_rueckwirkung_sicherung` muss da sein (sonst Abbruch ohne Änderung). Migration heißt jetzt `20261231_ueb_s1.sql` (20261229 gehört WDH-R2, 20261230 WDH-R3).

**Welcher md5 gemeint ist:** überall in Paketkopf, Probe-, Einspiel- und Rücknahme-Meldung ist **md5(prosrc)** (Quelltext der Funktion) gemeint, **nicht** `md5(pg_get_functiondef)`. Probe und Einspielen melden beide Werte vorher -> nachher. Nachbau (RD-S-Fassung): prosrc `2088eae1…` -> `e5a20703…`, pg_get_functiondef `b1c51c34…` -> `095b658b…`; die Werte vor dem Einspielen sind dieselben wie live gelesen. `--live-md5` erwartet md5(prosrc).

## Was geändert wird
- **Eine** Stelle in `api.schule_reise_karte` (Anker `schule.reise_karte(v_l);` genau einmal, sonst Abbruch). `schule.reise_karte`, alle schreibenden Funktionen und alle Regeln (WDH-R1/R2, `karte_buchen`, `karte_wdh_ereignis`) bleiben unberührt.
- Drei neue Lesefunktionen (jit off): `schule.ueb_s1_etappen(kind)`, `schule.ueb_s1_wdh_tage(kind)`, `schule.ueb_s1_karte(ist_leiter, kind)`.
- **Edge `lernen-api`: keine Änderung.** Es gibt keine neue Aktion; `schule_reise_karte` steht schon in der Liste, die Edge reicht das Ergebnis unverändert durch (VERSION bleibt 0.10.5/0.10.4 je nach Auslieferungsstand, 0.10.6 wird nicht gebraucht).

## Entscheidung: `wdh_tage` in derselben Antwort
Die App liest `rk.wdh_tage` aus der Reisekarte (eine Anfrage, ein Stand). Gemessen im Nachbau (400 Etappen, 30 000 Versuche, 20 Runden, Index `versuch_kind_aufgabe_idx` wie live): `wdh_tage` rund 0,1 s, `wdh_matrix` aller Flüge rund 0,3 s, zusammen rund 0,4 s zusätzlich – nur für Eltern/Lehrer, das Kind zahlt nichts (2 ms). Die eigentliche `schule.reise_karte` ist im Nachbau nur ein kleiner Stub; ihre echte Laufzeit ist nicht gemessen. Wird es live zu langsam, ist die Alternative eine eigene Leseaktion (dann Edge 0.10.6) – nicht nötig, solange der Index da ist. **Ohne den Index** dauert `ueb_s1_etappen` im Nachbau ca. 36 s (`versuch_wertung` sucht je Fehlerzeile in `versuch`); die Lese-Datei zeigt nicht den Index – vor dem Einspielen `\d schule.versuch` prüfen.

## Rechte
Die neuen Felder gibt es nur, wenn `schule.ist_leiter(schluessel)` wahr ist (Eltern/Lehrer bzw. Council-Leitung), also dieselbe Prüfung, die schon für „alle Kinder sehen“ gilt. Das Kind ruft `schule_reise_karte` selbst für seine Weltkarte auf und braucht die Felder nicht; ebenso Zugänge, die ein Kind nur über `schule.zugang` sehen. Für sie liefert `ueb_s1_karte(false, …)` genau `schule.reise_karte` (Test: Antwort Byte für Byte wie bisher). Die Prüfung steht in der Datenbank, nicht in der App.

## Felder
**Je Flug** (`kontinente[].fluege[]`, nur wenn `stufe` = `komplett` oder `wiederholung`; sonst fehlt der Schlüssel): `wdh_matrix: { etappen: [ … ] }`, Reihenfolge wie im Flug. Enthalten sind alle Etappen, die sitzen (gelandet, gesetzt oder abgelegt); nicht gelandete fehlen.

| Feld je Etappe | Bedeutung |
|---|---|
| `lernziel` | Schlüssel (wie `staedte[].lernziel`) |
| `landung_am` | Ortstag der **ersten** Landung (`lern_datum`), `YYYY-MM-DD` |
| `landung_genau` | `true` = gespeichert und sicher; `false` = geschätzt oder nur die letzte Landung bekannt |
| `landung_art` | `direkt` \| `sauber` \| `sturm` \| `gesetzt` \| `null` (Altbestand). **`sturm` ist zusätzlich zur Vorgabe**, damit nichts verschluckt wird |
| `wieder_auf_am` | Ortstag, an dem die Etappe wieder aufging (`geoeffnet_am`), nur wenn sie danach neu gelandet wurde, sonst `null` |
| `aufgaben_bis`, `fehler_bis` | Übungsaufgaben bis zur ersten Landung (ohne Mischkarten, Tests, 2. Anlauf als eigene Karte); `null` bei `gesetzt` |
| `aufgaben_danach`, `fehler_danach` | alles seit der Landung: Runden, Mischkarten, weiteres Üben (ohne Test-Antworten, ohne 2. Anlauf) |
| `erlass_genau` | `true` = Position der erlassenen Wiederholungen gesichert; `false` = Näherung (siehe unten) |
| `wdh` | genau 5 Einträge `{name: A–E, status, fragen: null}`; `status` = `bestanden` \| `erlassen` \| `dran` \| `spaeter` |
| `naechste_in` | Lerntage bis zur nächsten Wiederholung (`karte_wdh_in`; 0 = fällig; `null` = keine, z. B. abgelegt) |

Fehler = endgültig falsch (`versuch_wertung = 'falsch'`), Aufgaben = Antwortzeilen ohne 2. Anlauf – dieselbe Zählung wie `schule.landung_zaehlen`.

`wdh`: Es zählt `wdh_stufe` (0–4 = bestandene oder erlassene). **Erlassen** (Zahl aus `wdh_erlass.erlassen`):
- normaler Erlass (WD-6, `weg` checkin/misch/test): die Positionen direkt nach der ersten bestandenen (ab B);
- WDH-R1-Rückwirkung (`weg` = `rueckwirkung`, Teil A und B): die Positionen **alte Stufe bis alte Stufe + erlassen − 1** (alte Stufe 2, 2 erlassen: C und D; Teil B ohne alte Stufe: A und B). Die alte Stufe steht in `schule.wdh_rueckwirkung_sicherung.vorher.wdh_stufe`; benutzt wird nur die Zeile ohne `zurueck_am`, deren `nachher.wdh_erlass.am` gleich dem `am` des Vermerks ist (eine alte Zeile eines früheren Vermerks wirkt nicht). Fehlt eine solche Zeile: die **letzten** erreichten Positionen, `erlass_genau: false`;
- wird eine Etappe wieder geöffnet oder neu gelandet, setzt der Trigger `wdh_erlass` auf null: dann gibt es keine erlassenen Positionen mehr (alles Erreichte `bestanden`);
- **Vorrangregel WDH-R3** (R3 ist optional: UEB-S1 liest `schule.wdh_zurueckgabe_sicherung` nur, wenn die Tabelle da ist, geprüft mit `to_regclass`; fehlt sie, gilt alles ohne diesen Absatz; das Paket hängt nicht von R3 ab; Funktion `schule.ueb_s1_r3`). Eine Position steht nur dann auf `erlassen`, wenn sie nie bestanden wurde. Gibt es eine gültige, nicht zurückgenommene R3-Zeile (`lauf` = `wdh_r3`, ohne `zurueck_am`) und wurde die Etappe seitdem nicht neu gelandet (`sitzt_am` älter als `am` der R3-Zeile), so sind die ersten `nachher.wdh_stufe − vorher.wdh_stufe` Positionen (A, B, ...) `bestanden`, auch wenn R1 dort „erlassen“ vermerkt hat. Die Zahl der erreichten Positionen bleibt `wdh_stufe`; übrig bleibende Erlass-Positionen zählen weder doppelt noch gehen sie über die erreichte Stufe hinaus.
  - Beispiel 1: alte Stufe 2, R1 erließ 2 (C und D, Stufe jetzt 4); R3 gab 1 Stufe zurück: A ist `bestanden`, C und D bleiben `erlassen` -> `bbeed`. Gab R3 3 Stufen zurück (nachher 3, D noch nicht erreicht): A bis C `bestanden`, D `dran` -> `bbbds` (so im Test r8).
  - Beispiel 2: alte Stufe 1, R1 erließ 2 (B und C); R3 gab 2 Stufen zurück (A, B): B wird `bestanden`, nur C bleibt `erlassen` -> `bbeds`.
  - Fehlt der R1-Vermerk (R3 allein): alles Erreichte `bestanden`. Ist die R3-Zeile zurückgenommen oder die Etappe neu gelandet: R3 wird ignoriert, es gilt R1 wie oben. Reicht die Sicherung nicht (keine passende R1-Zeile für den Erlass): `erlass_genau: false`, die Näherung „letzte erreichte Positionen“ gilt, und für exakte Positionen fehlt die alte Stufe aus `schule.wdh_rueckwirkung_sicherung`.
  - Wirklichkeit heute: die 11 Etappen, die R3 zurückgeben würde, haben keinen R1-Vermerk; der gemischte Fall kommt heute nicht vor, ist aber getestet (r8, r12 bis r17, R3-Tabelle fehlt).
- Genau eine Position ist `dran` (die nächste, auch wenn sie noch nicht fällig ist), alle weiteren `spaeter`. **Gesetzt** gilt, sobald `gesetzt_am` ODER `wdh_gesetzt_am` gefüllt ist (auch bei vorher eigener Landung); `landung_am` ist dann das frühere der beiden Daten, `landung_art` `gesetzt`, keine Zahlen „bis“. **Abgelegte** Etappe (Stufe 4, kein `wdh_ab`/`wdh_lerntage`/`faellig_am`): alle fünf bestanden/erlassen, kein `dran`.

**Oben in der Antwort** (`wdh_tage`):
- `tage`: genau 15 **Kalendertage** (Ortstag des Kindes), Index 0–6 die 7 Tage davor, Index 7 heute, 8–14 die 7 Tage danach (so liest es die App; der Auftrag sprach von „Lerntagen“ – ob ein Tag Lerntag war, steht im Feld `lerntag`). Je Eintrag: `datum`, `lerntag`, `neu_faellig`, `uebertrag`, `in_runde`, `gemacht` (Zukunft `null`), `liegen_geblieben`, `runde_max`; zusätzlich `runde` (gab es eine gespeicherte Runde) und `voraussichtlich`.
- `rueckstand_heute` = `liegen_geblieben` von heute (Stand jetzt), `rueckstand_vor_7` = `liegen_geblieben` von Index 0, `abbau_lerntage`, `faellig_7`, `schaffbar_7` (= 7 × `runde_max`), `verteilung {A..E}`, `schleifen_anzahl` (`null`).

## Rechnung der Vergangenheit
`in_runde` = Etappen der Runde des Tages, `gemacht` = davon bearbeitet, `faellig` = `wdh_runde.faellig` (alle fälligen inklusive liegen gebliebener), `liegen_geblieben` = `faellig − gemacht` (nicht negativ), `uebertrag` = `liegen_geblieben` des Vortags, `neu_faellig` = `faellig − uebertrag` (nicht negativ). Heute ohne Runde: `faellig` live aus `karte_faellig`, `in_runde` = Rundengröße.

## Was nur näherungsweise stimmt (ehrlich)
1. **Erste Landung.** Gespeichert ist nur die letzte (`sitzt_am` wird überschrieben). Ohne Wiederöffnen ist sie exakt (`landung_genau: true`). Ging die Etappe wieder auf, wird sie geschätzt: früheste Wiederholungs-Sterne-Buchung (Bezug `wdh:`/`wdh_erlass:`/`wdh_r1:` mit der Epoche) oder früheste Mischkarte **vor** dem Wiederöffnen – beides gibt es erst nach einer Landung, die wahre Landung liegt also davor oder genau dort (exakt, wenn die erste Wiederholung direkt nach der Landung bestanden wurde). Ohne Spur: die gespeicherte (spätere) Landung. In beiden Fällen `landung_genau: false`. Mehrfaches Wiederöffnen sieht nur die früheste Spur. `aufgaben_bis` zählt bei Schätzung bis zum geschätzten Zeitpunkt (kann einige Aufgaben „danach“ noch dazurechnen).
2. **Gesetzte** Etappen: Datum = `gesetzt_am`/`wdh_gesetzt_am`, `landung_genau: true`, keine Zahlen „bis“.
3. **Erlassen**: Ohne Sicherungszeile (oder bei zurückgenommener/fremder) sind die Positionen eine Näherung (`erlass_genau: false`). Flugtest-Sprünge nicht fälliger Etappen (`wdh_sprung` über den Erlass hinaus) erscheinen als `bestanden`; Altvermerk `{"vor_wd6": true}` heißt: kein Erlass sichtbar.
4. **Tage ohne Runde** (`runde: false`): was an dem Tag neu fällig wurde, ist unbekannt – `neu_faellig` 0, der Rückstand bleibt liegen; die neu fälligen erscheinen am nächsten Tag mit Runde. **Wiederholungen, die am Vortag per Mischkarte oder freiwillig erledigt wurden**, sind in `gemacht` nicht enthalten; `neu_faellig` kann dadurch zu klein sein (Untergrenze 0).
5. **Zukunft**: Annahme jeder Tag ist Lerntag, jede Runde wird voll gemacht, heutige Runde gilt als gemacht, älteste fällige zuerst; Folgeabstände 1/3/7/14/30 mit Erlass wie `karte_wdh_ereignis` (Stand lernen-app, ohne WDH-R1/R2-Änderungen). Wer an Wochenenden nicht lernt, hat dort weniger – die Zahlen sind eine Vorschau, kein Versprechen. Fehler in Wiederholungen und neue Landungen sind nicht vorhergesagt.
6. `abbau_lerntage`: Zahl der Lerntage ab heute (heute zählt), nach denen bei voller Runde nichts mehr liegt; 0 = kein Rückstand; `null` = in 90 Tagen nicht.
7. `verteilung`: nächste anstehende Wiederholung je Etappe im Takt (nicht nur fällige), ohne abgelegte.
8. Der Live-Stand von `api.schule_reise_karte` steht nicht im Repo (nur die RD-S-Fassung). Das Paket bindet nur an den Anker; mit `--live-md5` (aus `ueb_s1_lesen.sql`) lässt es sich zusätzlich an den gelesenen Ausgangs-md5 binden.

## Gemessene und angenommene Werte unterscheiden (Felder für die App)
- `landung_genau` false = erste Landung geschätzt; `erlass_genau` false = Position der erlassenen Wiederholungen angenommen; Tage mit `voraussichtlich` true = Prognose (Annahmen siehe oben); `runde` false = keine gespeicherte Runde.
- Laufzeit im Nachbau mit R1/R2-Stand (400 Etappen, 30 000 Versuche, Index wie live): `etappen` 209 ms, `wdh_tage` 80 ms, mit Stub-Reisekarte zusammen 301 ms. Die echte `schule.reise_karte` steht nicht im Repo (live mehrfach per Textersetzung gepatcht, md5 `83b4bcd8…`), ihre Laufzeit ist nicht gemessen; im Nachbau ist sie ein Stub.

## Stufe 2 (kommt mit dem Zähler aus WDH-R2)
Sobald der Zähler aus dem Paket **WDH-R2** (Fragen je Wiederholung) in der Datenbank ist, kommen dazu:
- `wdh[i].fragen`: Zahl der Fragen, mit denen die Wiederholung A–E bestanden wurde (bisher `null`); die App färbt ab 3 Fragen gelb.
- `wdh_tage.schleifen_anzahl`: Zahl der Etappen, die 3 oder mehr Fragen brauchten oder wieder aufgingen (bisher `null`).
Beides kommt aus dem Server-Zähler, nicht aus einer Rekonstruktion; bis dahin bleiben die Felder `null` und die App zeigt „–“. Keine weitere Änderung der Form.

## Paket
`tools/tests/aus/ueb_s1_einspielen.sql` (= `supabase/migrations/20261231_ueb_s1.sql`), `ueb_s1_probe.sql` (rollt alles zurück; vergleicht je Kind Kind-Ansicht und bisherige Felder vorher/nachher, prüft Form: je Etappe 5 Einträge, höchstens ein `dran`, Reihenfolge, 15 Tage, Übertragskette, Kopfwerte; Kurzzeile je Kind), `ueb_s1_ruecknahme.sql` (stellt die alte Fassung von `api.schule_reise_karte` her; neue Funktionen bleiben ungenutzt), `ueb_s1_lesen.sql` (nur SELECT). Erzeuger `tools/tests/ueb_s1_einspielen.py`, Test `tools/tests/ueb_s1_test.py`.
