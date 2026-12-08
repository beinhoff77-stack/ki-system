# Überblick: Tabelle „Aufgaben nach Art“ (Anzeige fertig, Lesepaket UEB-S3 vorbereitet, nicht eingespielt)

Stand 6.12.2026. Anzeige im Zweig `helfer-ueb-arten-entwurf` (lernen.js `lernArtenBlock`, Tests „UEB-ARTEN“). Das Lesepaket UEB-S3 liegt als Dateien vor und ist an der echten Datenbank NICHT eingespielt; an Datenbank und Server ist nichts geändert.

## Was die App zeigt
Auf der Überblicksseite eines Kindes (nur Eltern/Lehrer) steht unter „Fertig“ ein Block „Aufgaben nach Art“, immer offen (kein Auf-/Zuklappen): Zeilen Etappenfragen, Bonuskarten, Wiederholung A bis E, Tests, darin Mischfragen (gedämpft, direkt über Gesamt; Mischfragen sind seit Beginn gezählt, A–E erst seit 5.12.), Gesamt; Spalten Art, Aufgaben, Fehlerquote, Ø Stufe (Schwierigkeit 1 bis 3). Keine Spalte „Anteil“.
Fehlerquote ab 25 % (`LERN_AR_ROT`; gerundet wie angezeigt) UND mindestens 10 Aufgaben in der Zeile (`LERN_AR_ROT_AB`) erscheint rot (Klasse `ka-rot`, Rot `#B23A2E` wie `.kwl-rot`, fett), nur die Zahl in der Spalte Fehlerquote, in allen Zeilen; „–“ bleibt neutral.

## Lesefeld `arten` (Antwort von `api.schule_reise_karte`, oberste Ebene, nur Leiter-Ansicht)
Liste von Objekten in fester Reihenfolge (die App ordnet nach `art`, nicht nach Position):

| Feld | Bedeutung |
|---|---|
| `art` | `etappe`, `bonus`, `wdh_a` bis `wdh_e`, `misch`, `test`, `gesamt` |
| `aufgaben` | Zahl der Antworten (≥ 0) |
| `falsch` | davon falsch (≤ aufgaben); die App rechnet falsch / aufgaben |
| `stufe_mittel` | Durchschnitt `aufgabe.stufe` (1 bis 3, vier Nachkommastellen), sonst `null` (immer `null` bei `wdh_*`) |
| `seit` | nur bei `wdh_*`: Datum (JJJJ-MM-TT), ab dem gezählt wird |

Fehlt `arten` (Kind-Ansicht, Altserver) oder ist nichts Brauchbares darin: kein Block, Seite wie bisher. Unbrauchbare Einzelwerte, 0 Aufgaben und `null` erscheinen als „–“ (nie als 0 %).

## Zählweise im Paket (festgelegt)
- Jede Antwort (jede Zeile in `schule.versuch` des Kindes, auch Zweitversuche) zählt einzeln. Fehler = `versuch.richtig` ist falsch; richtig mit Tipp ist KEIN Fehler (bestätigt vom Nutzer).
- `gesamt` = alle Antworten des Kindes seit Beginn der Aufzeichnung, direkt gezählt (Testkinder wie echte).
- `test` = `versuch.testsitzung_id` gesetzt (Flugtest- und Korrekturaufgaben). `bonus` = ohne Test, `aufgabe.pool = 'bonus'`. `misch` = ohne Test, `versuch.misch` wahr (Hinweiszeile, nicht in Summen).
- `wdh_a` bis `wdh_e` = ausschließlich der Zähler `karte_stand.wdh_fragen` (WDH-R2), über alle Karten summiert: aufgaben = richtig + falsch + tipp, falsch = falsch. `seit` = Datum des ersten Eintrags `wdh_fragen_zaehlen` mit w = 1 im Regelprotokoll (live: 2026-12-05), sonst fest 2026-12-05.
- `etappe` = gesamt − bonus − test − Summe A–E (nie unter 0). Das sind alle übrigen Übungsantworten: auch Wiederholungsantworten vor dem 5.12., Antworten auf gelandete, noch nicht fällige Etappen (zählt der Zähler nicht) und Mischfragen, die der Zähler nicht erfasst. falsch entsprechend (Übungs-falsch − A–E-falsch); stufe_mittel aus allen Übungsantworten (ohne Test/Bonus), enthält also die Wiederholungsantworten, weil der Zähler keine Stufe kennt.
- Summe etappe + bonus + A–E + test = gesamt, für Aufgaben UND Fehler. Es gibt kein Begrenzen oder Kappen mehr: Entweder stimmt alles, oder das Feld `arten` fehlt in der Antwort (dann zeigt die App keinen Block, der übrige Überblick bleibt).
- Gültigkeit (sonst kein `arten`): Zählerwerte nur als ganze JSON-Zahl 0 bis 1 000 000 (Obergrenze weit über jeder echten Karte; alle Summen rechnen in bigint), nur Buchstaben A–E und Felder richtig/falsch/tipp (unbekannte Schlüssel gelten als ungültig, weil der Zähler-Trigger nur diese schreibt); Summe A–E Aufgaben <= Übungsantworten und A–E falsch <= Übungs-falsch; Etappe falsch <= Etappe aufgaben; Mischzeile <= Übung; Gesamt = Zahl der Antworten. Stufen außerhalb 1 bis 3 gehen nicht in den Mittelwert ein. `seit` kommt aus dem Regelprotokoll (nur Datum zwischen 2020 und 2100, sonst fest 2026-12-05).
- Beide Funktionen werfen nie (äußerer Fehlerfang, Abbruch und Zeitlimit ausgenommen); `ueb_s3_pruefung` liefert zusätzlich einen Grund (zaehler_ungueltig, zaehler_groesser_als_uebung, zaehler_falsch_groesser_als_uebung, etappe_unstimmig, misch_unstimmig, summe_ungleich_gesamt, fehler), den die Probe je Kind meldet.

## Paket UEB-S3
Erzeuger `tools/tests/ueb_s3_einspielen.py`, Test `tools/tests/ueb_s3_test.py`, Dateien `supabase/migrations/20270102_ueb_s3.sql` (= `tools/tests/aus/ueb_s3_einspielen.sql`), `ueb_s3_probe.sql` (rollt alles zurück), `ueb_s3_ruecknahme.sql`, `ueb_s3_lesen.sql` (nur SELECT). Neu: `schule.ueb_s3_pruefung(bigint)` (liefert {arten, grund}) und `schule.ueb_s3_arten(bigint)` (nur die Liste oder NULL), beide nur lesend. Ersetzt wird genau eine Funktion: `schule.ueb_s2_karte(boolean, bigint)` (hängt `arten` an die Leiter-Antwort an, nur wenn die Liste nicht NULL ist). `api.schule_reise_karte`, `ueb_s1_karte`, `reise_karte`, Tabellen und Edge bleiben unberührt; kein Index. Kind-Ansicht Byte für Byte unverändert, ohne `arten`.

## Nachbesserung nach Gegenprüfung (App 0.99.18)
- Der Server liefert die mittlere Stufe der Etappenfragen über alle Übungsantworten ohne Bonus und Test, also einschließlich der Wiederholungs-Antworten. Ist die Summe der Aufgaben in Wiederholung A–E größer als 0, trägt die Zelle ein gedämpftes Sternchen (Beschriftung: „Durchschnitt über Etappenfragen und Wiederholungen“) und die Fußzeile den Zusatz „* Etappenfragen und Wiederholungen zusammen“. Bei Summe 0 ist der Wert genau, dann gibt es beides nicht. Ist eine Wiederholungs-Zeile unbrauchbar, steht das Sternchen vorsichtshalber.
- Fußzeile außerdem: Etappenfragen enthalten auch ältere Wiederholungen. Die Erklärung „Ø Stufe = Schwierigkeit 1 bis 3“ steht nicht mehr in der Fußzeile (am Handy sonst vier Zeilen), sondern im Kopf der Spalte (Titel), in der unsichtbaren Tabellenbeschriftung und in der Info-Seite.
- Unbrauchbare Serverwerte: Aufgaben und falsch nur als nichtnegative sichere Ganzzahlen, falsch höchstens gleich Aufgaben, sonst ist die ganze Zeile „–“. Widersprüchliche Doppelzeilen einer Art: „–“; gleiche zählen einmal. Wiederholung A–E zeigt nie eine Ø Stufe. stufe_mittel nur als Zahl von 1 bis 3. seit nur als gültiges Datum. Die Gesamtzahl im Kopf folgt denselben Regeln.
