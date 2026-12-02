# DAUER-S – Bearbeitungszeit je Antwort (Schnittstelle)

Stand 02.12.2026 (Bau Server). Entscheidung des Nutzers vom 02.12.: „Die Dauer messen wir ab jetzt.“ Das Kind sieht davon nichts: keine Stoppuhr, keine Anzeige.

Pakete: `tools/tests/aus/dauer_probe.sql`, `dauer_einspielen.sql` (= Migration `supabase/migrations/20261219_dauer_s_antwortdauer.sql`), `dauer_md5_lesen.sql`. Erzeuger `tools/tests/dauer_einspielen.py`, Test `tools/tests/dauer_test.py`. Nichts eingespielt, nichts ausgeliefert.

## Datenbank
- `schule.versuch` bekommt zwei neue Spalten. Beide sind ohne Default, alte Zeilen bleiben null:
  - `dauer_ms integer`: Bearbeitungszeit dieser Antwort bzw. dieses Anlaufs in Millisekunden. Gespeichert wird sie nur als ganze Zahl von 0 bis 3 600 000, sonst null.
  - `dauer_unterbrochen boolean`: Während der Bearbeitung war die App im Hintergrund oder der Bildschirm aus. Diese Zeit ist in `dauer_ms` nicht enthalten.
- Neuer BEFORE-INSERT-Trigger `versuch_dauer` mit der Funktion `schule.versuch_dauer_merken()`.
  - Er übernimmt die transaktionslokalen Einstellungen `schule.antwort_dauer` und `schule.antwort_unterbrochen` in die neue Zeile.
  - Danach leert er sie. Eine zweite Zeile in derselben Transaktion bekommt den Wert also nicht.
- **Keine bestehende Funktion wird geändert.** Wertung, Sterne, Karten, Wiederholung und Tests bleiben unberührt. Der Server rechnet nichts mit der Dauer.

## Warum über die Edge-Funktion
Die Funktionen, die Antworten anlegen, stehen im Repo nicht vollständig (Grundstock und viele Text-Patches): `api.schule_uebung_pruefen`, `schule.uebung_pruefen_intern` und der ganze Test-Antwort-Weg `api.schule_test_antwort`. Eine md5-Weiche „alt → neu“ ist für sie nicht sicher möglich.

Alle Antwortwege laufen aber über genau zwei Aktionen der Edge-Funktion:

| Weg | App-Stelle (`lernen.js`) | Aktion |
|---|---|---|
| Übung, Mischkarte, Nachbessern | `zeichneUeben` (ca. Z. 4901 / 5019) | `schule_uebung_pruefen` |
| Check-in / Wiederholung | `viewWiederholen` → `zeige` (ca. Z. 8092 / 8132) | `schule_uebung_pruefen` |
| Knobel | `lernKnobel` (ca. Z. 491 / 503) | `schule_uebung_pruefen` |
| Expedition | `viewExpedition` → `zeichne` (ca. Z. 861 / 880) | `schule_uebung_pruefen` |
| Flugtest, Nachtragstest, Korrektur, Nachtest (Vorrat Sicherung) | `lernTestLauf` → `zeige` (ca. Z. 5720 / 5738) | `schule_test_antwort` |

Die Edge-Funktion `lernen-api` legt bei diesen zwei Aktionen `daten.dauer_ms` (nur, wenn es eine ganze Zahl ist) und `daten.dauer_unterbrochen` (nur, wenn es ein boolean ist) mit `set_config(…, true)` ab. Das geschieht in derselben Transaktion, direkt vor dem Aufruf der api-Funktion. Den Wertebereich prüft die Datenbank.

## Auslieferung und Verträglichkeit
- **Die Edge-Funktion muss neu ausgeliefert werden.** Sie lässt unbekannte Felder zwar unverändert an die api-Funktion durch, auch in der ausgelieferten 0.9.3 (`const daten = …`, `JSON.stringify(daten)`; die Liste `AKTIONEN` dient nur `/hilfe`). Die api-Funktionen lesen `dauer_ms` aber nicht. Erst die Edge-Funktion legt die Einstellung an.
  - Im Repo steht das jetzt als **0.10.1**, aufgesetzt auf die vorbereitete, noch nicht ausgelieferte 0.10.0 (ADVENT-S).
  - Soll vorher ausgeliefert werden, passen die fünf Zeilen unverändert auch auf 0.9.3: den Block `if (name === 'schule_uebung_pruefen' || name === 'schule_test_antwort') { … }` direkt nach `set local role council_mcp`.
- **Reihenfolge:** zuerst DAUER-S in die Datenbank, dann die Edge-Funktion, dann die App. Jede andere Reihenfolge schadet nicht:
  - Edge ohne DAUER-S: Niemand liest die Einstellung.
  - DAUER-S ohne Edge: Die Spalten bleiben null.
- **Heutige App (0.99.1):** Sie schickt nichts und läuft unverändert weiter. Die Spalten bleiben null.

## App-Teil (für den App-Helfer; hier NICHT gebaut)
1. **Uhr starten**, wenn die Bordkarte sichtbar ist, also nach `lernAufgabe(…)` und dem Einhängen in die Fläche:
   - `zeichneUeben`, `viewWiederholen`/`zeige`, `lernKnobel`, `viewExpedition`/`zeichne`, `lernTestLauf`/`zeige`
   - `const uhr = lernUhr();` mit `uhr = { ms: 0, seit: performance.now(), unterbrochen: false }`
2. **Unterbrechung:** In einem `document.addEventListener('visibilitychange', …)`, zusätzlich `pagehide`/`pageshow`:
   - beim Verstecken `uhr.ms += performance.now() - uhr.seit; uhr.seit = null; uhr.unterbrochen = true`
   - beim Zeigen `uhr.seit = performance.now()`
   - Der Listener gehört zur Karte und wird beim nächsten Zeichnen entfernt.
3. **Anhalten beim Abschicken**, direkt vor dem `lernCall`: `dauer_ms = Math.round(uhr.ms + (uhr.seit ? performance.now() - uhr.seit : 0))`. Dazu kommen `dauer_unterbrochen: uhr.unterbrochen`, nur wenn true.
4. **Zweiter Anlauf:** Nach dem ersten Abschicken startet die Uhr neu, bei 0, sobald der zweite Anlauf möglich ist. Jeder Anlauf schickt seine eigene Zeit.
   - Betroffen sind `zeichneUeben` und `viewExpedition`, wo `anlauf` mitgeht.
5. **Tests:** Die Uhr läuft je Bordkarte des Tests, ab der Anzeige der Karte bis `schule_test_antwort`.
   - Wird eine Karte später geändert und erneut geschickt, zählt die Zeit seit der letzten Anzeige.
6. **Felder** in die fünf Aufrufe: `{ …, dauer_ms, ...(unterbrochen ? { dauer_unterbrochen: true } : {}) }`.
   - Keine Anzeige, kein Text, keine Speicherung im Gerät.
   - Bei Werten über eine Stunde trotzdem schicken; der Server speichert dann null.

## Beispiel-Auswertung (noch nicht gebaut)
Median je Etappe und Stufe, nur ununterbrochene erste Anläufe von Übungsaufgaben der letzten 28 Tage:
```sql
select a.einheit_id, a.variante_gruppe as etappe, a.stufe, count(*) as n,
       percentile_cont(0.5) within group (order by v.dauer_ms) / 1000.0 as median_s
  from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id
 where v.dauer_ms is not null and coalesce(v.dauer_unterbrochen, false) = false
   and coalesce(v.anlauf, 1) = 1 and v.testsitzung_id is null and a.pool = 'uebung'
   and v.am >= now() - interval '28 days'
 group by 1, 2, 3 order by 1, 2, 3;
```
Für Kind, Testart, richtig/falsch oder Mischkarte gibt es schon die Spalten `lernender_id`, `testsitzung_id`, `richtig` und `misch`.

## Nicht geprüft / Live-Texte holen
Ob jede der beiden Aktionen je Aufruf **genau eine** Zeile in `schule.versuch` anlegt, lässt sich aus dem Repo nicht vollständig prüfen. Der Grundstock fehlt (vermutlich ja). Bei mehreren Zeilen bekäme nur die erste den Wert. Live gegenlesen:
```sql
-- alle Funktionen, die Antworten anlegen
select p.oid::regprocedure, md5(p.prosrc) from pg_proc p where p.prosrc ilike '%insert into schule.versuch%' order by 1;
-- Texte der beiden Aktionen und ihrer inneren Funktionen
select p.oid::regprocedure, p.prosrc from pg_proc p join pg_namespace n on n.oid = p.pronamespace
 where (n.nspname = 'api' and p.proname in ('schule_uebung_pruefen', 'schule_test_antwort'))
    or (n.nspname = 'schule' and p.proname in ('uebung_pruefen_intern', 'uebung_pruefen_wd', 'test_antwort_intern'));
-- Trigger an schule.versuch (versuch_dauer läuft BEFORE INSERT neben versuch_hilfe_merken und versuch_fehlbild)
select tgname, tgfoid::regprocedure, tgenabled from pg_trigger where tgrelid = 'schule.versuch'::regclass and not tgisinternal order by 1;
```
