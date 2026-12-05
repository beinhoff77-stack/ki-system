# UEB-S2 – Überblick Stufe 2 (nur lesen): Änderungen gegenüber UEB-S1

Stand 05.12.2026. Alles aus `inhalte/plan/ueb-s1-schnittstelle.md` gilt weiter (Rechte nur `ist_leiter`, Kind-Antwort Byte für Byte gleich, keine neue Aktion, Edge unverändert, R3-Vorrangregel, `erlass_genau`). Hier steht nur, was neu oder geändert ist. Wiederholungen heißen A–E (`wdh_stufe` 0–4).

## Wie eingebaut
`api.schule_reise_karte` wird **nicht** angefasst. Ersetzt wird genau eine Funktion: `schule.ueb_s1_karte(boolean, bigint)` (Anknüpfungspunkt der api seit UEB-S1); sie leitet jetzt an die neue `schule.ueb_s2_karte` weiter. Neu (nur lesend, jit off): `ueb_s2_spruenge` (liefert Sprünge und die Liste schon abgelegter Etappen), `ueb_s2_etappen`, `ueb_s2_schleifen`, `ueb_s2_wdh_tage`, `ueb_s2_karte`. Die UEB-S1-Funktionen `ueb_s1_etappen`, `ueb_s1_wdh_tage`, `ueb_s1_r3` bleiben unverändert (S2 ruft `ueb_s1_wdh_tage` und `ueb_s1_r3` weiter auf). Rücknahme: `ueb_s1_karte` im UEB-S1-Wortlaut zurück, sonst nichts. Gebunden an die live vorhandenen S1-Fassungen (md5(prosrc), im Paketkopf).

## Neue und geänderte Felder
Je Etappe in `wdh_matrix.etappen[]`:

| Feld | Bedeutung |
|---|---|
| `wdh[].fragen`, `fragen_falsch`, `fragen_tipp` | aus `karte_stand.wdh_fragen` (WDH-R2) für den Buchstaben: `fragen` = richtig + falsch + tipp. **Nur wenn für den Buchstaben gezählt wurde, sonst alle drei `null`** (App: weiter Haken). Auch bei `dran`. |
| `wdh[].weg` | `runde` \| `misch` \| `test` \| `null`, nur bei `status` bestanden und nur bei zeitlich belegter Position (siehe unten) |
| `aufgaben_danach`, `fehler_danach` | **geändert**: zählen jetzt auch Flugtest- und Korrekturaufgaben (pool `test`, `korrektur`) seit der ersten Landung |
| `aufgaben_danach_test`, `fehler_danach_test` | neu: nur dieser Test-/Korrektur-Anteil (ist in den Zahlen oben enthalten) |
| `landung_alte_regel` | `true` / `false` / `null` (siehe unten) |
| `loesungen_bei_landung`, `loesungen_ziel_heute` | eigene Lösungen bis zur Landung und das Ziel der heutigen Regel (`karte_ziel`, 2–6) |
| `wdh_test_spruenge` | Zahl der Flugtest-Sprünge seit der Landung (`wdh_test_sprung`); `null`, wenn die Tabelle fehlt |

Oben in `wdh_matrix`: `weg_ab` (Zeitpunkt, ab dem `weg` hergeleitet wird, siehe unten) und `fragen_ab` (Datum, seit dem gezählt wird; fest im Paket: 2026-12-05, per `--fragen-ab` im Erzeuger änderbar; die Datenbank hat kein Einspieldatum). Davor gibt es keine Zahlen.

In `wdh_tage`: `schleifen_anzahl` (statt `null`) und `schleifen[]` (höchstens 20): `{einheit_id, lernziel, grund, fragen_max}`, `grund` = `fragen` (3 oder mehr Fragen bei einer Wiederholung), `wieder_auf` (wieder aufgegangen) oder `beides`; beides zuerst. Zählt jede Etappe, die nicht abgelegt ist und (`fragen_max` ≥ 3 oder `geoeffnet_am` gesetzt oder `landung.wieder_gelandet`) – auch eine gerade wieder offene. `schleifen_anzahl` ist die volle Zahl (kann über 20 liegen).

## „danach“ vollständig (Punkt 3)
Test- und Korrekturaufgaben gehören über `aufgabe.einheit_id` + `aufgabe.variante_gruppe` (= Lernziel) zur Etappe, genau wie die Übungsaufgaben (`pool 'uebung'`); ihre Versuche haben meist eine `testsitzung_id`. Gezählt: `pool in ('test','korrektur')`, `am` nach der ersten Landung, ohne 2. Anlauf. **Fehler** bei Testantworten: nicht richtig (für Versuche mit Testsitzung liefert `versuch_wertung` immer `test`, nie `falsch`). Nicht gezählt: `bonus` (Knobel), `sicherung`, Expeditionen. Übungsaufgaben unverändert (ohne Testsitzung, Mischkarten zählen wie in S1).

## Herkunft `weg` (Punkt 4) – Fassung 3: nur Landungen nach WDH-R2, nur wo die Position zeitlich belegt ist
`weg` steht nur bei `bestanden` und ist sonst `null` (lieber null als falsch). **Die App zeigt das Sternchen (über den Flugtest bestanden) damit nur für Landungen ab dem 5.12.2026.**
Drei Sätze: (1) `weg` wird nur für Etappen hergeleitet, deren (nicht geschätzte, nicht wieder aufgegangene) Landung **nach** `wdh_matrix.weg_ab` liegt (WDH-R2 wirksam, live Änderung 489, 2026-12-05 06:31:42.996498 UTC; im Paket fest, Erzeuger-Option `--weg-ab`) und nur, solange die Rückfallregel (`wdh_rueckfall`) seit der Landung aus war – vorher konnte ein Stufenverlust nach der alten Regel Sprünge und Aufstiege vertauschen (A Check-in, B Test, Verlust auf Stufe 1, B wieder per Runde: in den Daten nicht von „B per Test“ zu unterscheiden), deshalb für alle früheren Landungen `null`. (2) Danach gilt die Zeitregel: ohne Vermerk der ersten fälligen Wiederholung sind die bestandenen Positionen `test`, wenn die Zahl der Flugtest-Sprünge seit der Landung (`schule.wdh_test_sprung.am`) gleich der Zahl der bestandenen Positionen ist; mit Vermerk (bestanden, kein Fehlstart) sind die Positionen vor dem Vermerk so viele `test`, wie Sprünge vor `wdh_erlass.am` liegen, die Vermerk-Position bekommt dessen Weg (checkin -> `runde`, misch -> `misch`, test -> `test`; ein Sprung bei `am` ± 1 s gehört genau dann dazu, wenn der Weg `test` ist, sonst Widerspruch -> alles `null`), und weitere bestandene Positionen sind `test`, aber nur wenn alle davon Sprünge nach dem Vermerk waren. (3) **Immer `null`**: Rückwirkung (R1), wirksame R3-Rückgabe, Fehlstart, gesetzt, wieder aufgegangen, schon einmal abgelegt gewesen (Rückfall auf Stufe 2; Beleg `schule.abgelegt`), Belege nicht lesbar, erlassene Wiederholungen vor dem Vermerk.
`schule.regel_protokoll` (und seine Spalten am, schluessel, alt, neu) ist **Voraussetzung des Pakets** (fehlt es: Abbruch ohne Änderung); verschwindet es später trotzdem, ist `weg` überall `null` (kein lesbares Protokoll = Rückfallphase unbekannt).
Rückfallregel seit der Landung: `wdh_rueckfall` heute 1 -> `null`; gibt es `schule.regel_protokoll` (EINST-S1), dann auch `null`, wenn es seit der Landung eine Phase mit Wert 1 gab oder der Wert bei der Landung 1 war. Ohne dieses Protokoll (oder für Änderungen vor dessen Einführung) wäre ein zwischenzeitliches Ein- und wieder Ausschalten **nicht erkennbar**. Unter R2 gibt es keinen Stufenverlust durch Fehler mehr (nur Wiederaufgehen, Ablegen/Rückfall, R1/R3 – alle oben ausgeschlossen); darum gibt es keine weitere Verlust-Erkennung.
Beispiele (gleiche Summe: eine Stufe 2, ein Sprung; Landung nach WDH-R2): erst Sprung (nicht fällig, Stufe 0 -> 1), dann Check-in -> A `test`, B `runde`; erst Check-in, dann Sprung -> A `runde`, B `test`. Stufe 3, Vermerk checkin, nur ein Sprung nach dem Vermerk: A `runde`, B und C `null`. Dieselben Daten bei einer Landung vor `weg_ab`: alles `null`.
Ehrlich: `runde` und `misch` sind für spätere Positionen nie belegbar (nichts gespeichert), `runde` gibt es nur für die Vermerk-Position.

## Alte Landeregel (Punkt 6)
Herleitung: `karte_stand.gezaehlt` = `{aufgabe_id: Zeit}` (W176 H3: jede eigene Lösung – richtig im 1. Versuch ohne Tipp, ohne Mischkarte – zählt je Etappe einmal). Zahl der Einträge mit Zeit bis zur (ersten) Landung = `loesungen_bei_landung`; Vergleich mit `schule.karte_ziel(einheit_id, lernziel)` heute (6, bei wenigen freigegebenen Übungen mindestens 2).
- `true`: nicht gesetzt, Beleg vorhanden, weniger Lösungen als das heutige Ziel.
- `false`: nicht gesetzt, Etappe nie wieder aufgegangen (Landung exakt), Lösungen ≥ Ziel.
- `null` (im Zweifel): gesetzt (keine eigene Landung); `gezaehlt` leer (kein Beleg); **wieder aufgegangen**, ohne dass `true` sicher ist. Bei wieder aufgegangenen Etappen zählt die **erste** Landung (geschätzt wie in S1, `landung_genau` false): die Zahl bis zur geschätzten Zeit ist nie zu klein, daher ist `true` verlässlich (auch wenn beim Nachbessern später mehr Lösungen dazukamen), `false` nicht, dann `null`; `loesungen_bei_landung` ist dort `null`. „Nachbessern“ nach dem Wiederaufgehen (nur 3 in Folge) spielt keine Rolle, weil die erste Landung zählt.
- Nur näherungsweise: Das Ziel ist das **heutige** (`karte_ziel` zählt die jetzt freigegebenen Übungen, es kann sich seit der Landung geändert haben); verglichen wird nur die Zahl der Lösungen, nicht Typen, schwere Aufgabe und Folge; wer vor H3 (19.11.) landete, hat `gezaehlt` aus dem Bestand (Zeit = erste richtige Antwort).

**App-Text:** Der Hinweis „alte Regel“ wird in der App als Vergleich mit dem heutigen Lösungsziel formuliert (z. B. „2 von heute 6 Lösungen“, aus `loesungen_bei_landung` und `loesungen_ziel_heute`), nicht als Aussage über eine damals geltende Regel.

Beispiele: Landung mit 2 gezählten Lösungen, Ziel 6 -> `true` (2 von 6); 6 Lösungen -> `false`; Ziel 2 (nur zwei Übungsaufgaben) und 2 Lösungen -> `false`.

## Probe und Laufzeit
Probe (rollt zurück): vergleicht je aktivem Kind die **ganze** UEB-S1-Antwort vor der Änderung mit der UEB-S2-Antwort (normalisiert, vollständig, nicht nur Matrixfelder) – alles außer `aufgaben_danach`, `fehler_danach` (= bisher + Test-Anteil, geprüft), den neuen Feldern, `fragen`, `weg`, `schleifen_anzahl`, `schleifen` ist gleich; Kind-Antwort gleich `reise_karte`; Kurzzeile je Kind: Etappen, Etappen mit Zählerdaten, Schleifen, Etappen mit alter Regel, Test-/Korrekturaufgaben danach.
