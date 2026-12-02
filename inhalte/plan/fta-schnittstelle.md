# FT-A „Flugtest erst, wenn alle Etappen geschafft sind“ – Regel und Schnittstelle

Stand 02.12.2026 (Bau Server). Pakete: `tools/tests/aus/fta_probe.sql`, `fta_einspielen.sql` (= Migration `supabase/migrations/20261218_fta_flugtest_alle_etappen.sql`), `fta_md5_lesen.sql`. Erzeuger `tools/tests/fta_einspielen.py`, Test `tools/tests/fta_test.py`. Nichts eingespielt.

## Anlass
Die App bot den Flugtest an, sobald alle **Pflicht**-Etappen saßen. Der erste Flugtest zieht aber alle freigegebenen `pool = 'test'`-Aufgaben der Einheit, also auch die der Kür-Etappen (`test_starten_intern`, Zweig Flugtest). Der Server selbst prüfte beim Start nichts.

Nach bestandenem Flugtest bot die App bei einer neuen Pflicht-Etappe sofort den Nachtragstest an, auch wenn die Etappe noch ungeübt war.

## Regel (Entscheidung des Nutzers, 02.12.)
1. **Flugtest** (`art blocktest`, noch kein abgeschlossener Flugtest): erst, wenn **alle** Etappen des Flugs geschafft sind, auch die Kür-Etappen. Das ersetzt für den Teststart die Regel vom 22.11. „Kür sperrt nichts“.
2. **Nachtragstest** (`art blocktest` nach abgeschlossenem Flugtest, neue Pflicht-Etappen mit Status `offen`): erst, wenn **alle neuen Pflicht-Etappen** geschafft sind.
3. Der Server prüft dieselbe Regel wie die App. Es gibt sie nur einmal, in `schule.test_bereit(lernender, einheit)`.

### Was „geschafft“ heißt
Es gilt `schule.etappe_fertig(karte_stand, lernziel_stand.status)`, genau wie das Feld `fertig` in `etappen_stand`, das die App schon nutzt:
- geschafft ist eine Etappe, die `sitzt` – eigene Landung oder gesetzt („Kann er – wiederholen“),
- oder eine Etappe, die nie gelandet ist (`sitzt_am` leer) und im Test schon nachgewiesen, korrigiert oder gesichert wurde (Altbestand, Teilung).

Eine **nach zwei Wiederholungsfehlern wieder geöffnete** Etappe (`sitzt = false`, `sitzt_am` gesetzt) ist **nicht** geschafft. Das passt zu „Nachbessern zuerst“: Der Hauptknopf führt erst zum Nachbessern. Ist die Etappe wieder gelandet, kommt der Test. Die Antwort kennzeichnet solche Etappen mit `wieder_offen: true`.

### Welche Etappen zählen
- Es zählen die Etappen in `einheit.inhalt->'etappen'` der Einheit, deren Test gestartet wird.
- Bei **geteilten Flügen** hat jeder Teil eine eigene Einheit (TL-S), also zählen nur die Etappen dieses Teils. `teil_stamm` spielt dafür keine Rolle.
- Pflicht oder Kür: `lernziel_stand.pflicht`; fehlt die Zeile, gilt `pflicht_lernziele` (gleiche Regel wie `lernziele_anlegen`).
- **Etappen ohne freigegebene, zählende Übungsaufgabe** (keine, nur gesperrte oder nur Heft-Aufgaben mit `zaehlt = nein`) können nie landen. Sie **sperren nicht**: Sie stehen in `ohne_uebung` und bleiben im Test, wenn es dort Testaufgaben gibt. So sperrt kein Vorratsloch einen Flug auf Dauer. Kommt später eine Übungsaufgabe dazu, zählt die Etappe ab dann.
  - Hinweis: `thema_stufe` (Stufe „Test offen“, Hauptknopf) zählt heute alle Katalog-Etappen, auch solche ohne Übung. Das ist nicht angeglichen; siehe offene Fragen.

### Was bleibt
- **Laufende Testsitzungen** werden fortgesetzt wie bisher, auch wenn inzwischen eine Etappe offen ist. Die Sperre prüft nur, wenn keine Sitzung läuft. Beim Einspielen bricht keine Sitzung ab, das Paket ändert keine Daten.
- **„Kann er – wiederholen“** (`flug_ohne_test`): wie bisher kein Test (`nichts_zu_testen`); `test_bereit` = false, `ohne_test` = true.
- **Korrektur und Nachtest:** keine FT-A-Sperre (Nachtest nur nach dem Flugtest, Korrektur nur für Fehler).
- **Schon bestandene Flüge** bleiben bestanden. Eine dort offene **Kür**-Etappe löst wie bisher keinen Nachtragstest aus, weil der Nachtragstest nur neue Pflicht-Etappen prüft. Das ist auch eine Frage an den Nutzer, siehe unten.

## Server (Paket FT-A)
Neue Funktion `schule.test_bereit(p_l, p_e)`: nur lesend, gibt jsonb zurück.
```
{ test_bereit: bool, test_art: 'blocktest' | 'nachtrag' | null, laeuft: bool, ohne_test: bool, blocktest_fertig: bool,
  offene_etappen: [{lernziel, titel, pflicht, wieder_offen}], ohne_uebung: [lernziel] }
```
`test_bereit` = keine laufende Sitzung, kein „ohne Test“, eine Testart steht an und keine offene Etappe. `test_art` ist null, wenn kein Flug- oder Nachtragstest ansteht.

**Auskunft und Start entscheiden gleich** (Gegenprüfung 1351). Beide benutzen dieselbe innere Funktion `test_bereit`, und die Testart wird genau wie beim Start abgeleitet:
- kein abgeschlossener Flugtest → `blocktest`;
- sonst `nachtrag`, sobald es eine offene Pflicht-Etappe gibt – auch eine ohne zählende Übung. Sie sperrt nicht (`ohne_uebung`), ist aber Grund für den Nachtragstest;
- sonst null; der Start antwortet dann wie bisher „Der Blocktest ist schon abgeschlossen“.

Der Start sperrt genau dann mit `etappen_offen`, wenn die Auskunft offene Etappen nennt und keine Sitzung läuft. Das Probe-Paket prüft das in jedem Fall. Der frühere Fehler – nur die neue Pflicht-Etappe N ohne Übung offen: Auskunft „kein Test“, Start eröffnet trotzdem – steht als eigener Fall in Probe und Nachbau-Test.

**Pflicht/Kür wie nach dem Abgleich** (Gegenprüfung 1353): Der Start ruft zuerst `lernziele_anlegen` auf, das die Pflicht-Zeilen nach der aktuellen Gruppenliste abgleicht. Die Auskunft rechnet denselben Abgleich vorweg, ohne zu schreiben:
- Bei Einheiten mit Listen je Gruppe/Schulart gilt die Pflicht laut aktueller Liste, auch wenn die gespeicherte Zeile noch Kür sagt.
- Fehlende Zeilen der Listen zählen als neu, mit Status `offen`.
- Sonst gilt die gespeicherte Zeile.

Probe und Nachbau prüfen beide Varianten: gelandet → beide melden Nachtrag; nicht gelandet → beide melden `etappen_offen`.

`test_bereit` sagt nichts über den Vorrat. Fehlt eine ungesehene Test- oder Korrekturkarte, antwortet der Start wie bisher mit `vorrat_erschoepft`.

Geändert wird `schule.test_starten_intern` (über `schule_test_starten`), an zwei Stellen:
1. `art: 'bereit'` liest nur: Antwort `{ok: true, …test_bereit}`. Es entsteht keine Sitzung und keine Lernziel-Zeile, und die Funktion setzt keine Sperre. Die Edge Function lässt `art` schon heute durch (`schule_test_starten: ['lernender_id', 'einheit_id', 'art?']`), eine neue Edge-Fassung ist nicht nötig.
2. `art: 'blocktest'` ohne laufende Sitzung und mit offenen Etappen:
   ```
   {ok: false, grund: 'etappen_offen', offene_etappen: [...], test_art: 'blocktest'|'nachtrag', vorrat_erschoepft: [], noch_nicht_faellig: []}
   ```
   Es wird keine Sitzung angelegt. Nachtragstest: nur die neuen Pflicht-Etappen. Sind sie alle gelandet, startet er wie bisher (eine Bordkarte je neuer Etappe).

Das lesende Feld steht bewusst **nicht** in `schule_einheit_lesen`. Der Grund: `einheit_lesen_intern` ist über viele Text-Patches entstanden, und im Repo gibt es keine vollständige Fassung (siehe `tools/tests/form_takt_anker.py`). Eine md5-Weiche „alt → neu“ ist dafür also nicht möglich. Vorschlag für später: Den Live-Text einmal ins Repo legen (wie `tools/tests/nf_nachtest_stand_alt.prosrc.txt`), dann eine Zeile `'test_bereit', schule.test_bereit(p_lernender, p_einheit),` einfügen. Bis dahin fragt die App über `art: 'bereit'` (ein Aufruf je Flug-Ansicht).

**Abwärtsverträglich:**
- Die App 0.99.1 sendet nie `bereit`.
- Bei `grund: 'etappen_offen'` zeigt sie im Testbereich den Rückfalltext „Gerade gibt es nichts zu testen.“ (`lernTestStart`, letzter Zweig). Sie bricht nicht ab.
- Bis zur neuen App sieht ein Kind also bei offener Kür kurz „Jetzt zum Test“ und danach diesen Satz.

## App-Teil (für den App-Helfer; hier NICHT gebaut)
0. **Die App verwendet die Auskunft, bevor sie einen Startknopf zeigt** (Flugtest und Nachtragstest). Ist `test_bereit` false und `offene_etappen` nicht leer, zeigt sie statt des Knopfs: „Erst ‹Titel der ersten offenen Etappe› landen, dann kommt der Test.“ (bei `wieder_offen`: „… nachbessern …“).
1. **Laden:** Beim Öffnen eines Flugs (wo heute `ctx.daten` aus `schule_einheit_lesen` kommt) zusätzlich `lernCall('schule_test_starten', {lernender_id, einheit_id, art: 'bereit'})` aufrufen und in `ctx.daten.testBereit` ablegen.
   - Fehler oder alter Server („Unbekannte Testart“): `testBereit = null`, dann gilt die bisherige Herleitung.
2. **`lernTestFaellig`** (ca. Z. 4773):
   - Mit `testBereit` gilt: `laeuft` → `{art: 'laeuft'}`; `test_bereit` → `{art: test_art === 'nachtrag' ? 'nachtrag' : 'test', n}`; sonst `null`.
   - n = Zahl der Etappen im Test. Bei `blocktest` alle Etappen außer `ohne_uebung` mit Testaufgabe; einfacher: die Zahl der Pflicht- und Kür-Etappen. Bei `nachtrag` die Zahl der neuen Etappen.
3. **`lernTestTeil`** (ca. Z. 4795):
   - Den Sperrtext auf **alle** Etappen beziehen: „Der Test kommt, wenn alle Etappen sitzen – auch die Zusatz-Etappen (noch N).“
   - Bei offenen Etappen die erste nennen: „Erst ‹Titel› landen, dann kommt der Test.“
   - Ist eine wieder geöffnete Etappe dabei: „Erst ‹Titel› nachbessern, dann kommt der Test.“
4. **Nachtragstest** (`lernTestTeil` und `lernTestStart`, Zweig `lernNeueEtappen`): nur anbieten, wenn `testBereit.test_bereit && test_art === 'nachtrag'`. Sonst Hinweis: „Erst ‹Titel› landen, dann kommt der Test zu den neuen Etappen.“
5. **`lernTestDran`** (ca. Z. 980) und **Hauptknopf:** dieselbe Quelle (`testBereit`) statt eigener Zählung.
6. **`lernTestStart` → `start()`:** Für `r.grund === 'etappen_offen'` den Text „Erst noch ‹Titel 1›, ‹Titel 2› landen – dann kommt der Test.“ zeigen, mit Knopf zur ersten offenen Etappe.

## Probe-Paket
- Das Paket ändert, prüft acht Fälle am Testkind und einen „Kann er – wiederholen“-Flug (beliebiges Kind, nur lesen). Jeder Fall läuft in einer eigenen Untertransaktion.
  - Fälle: alle sitzen, Kür offen, Pflicht offen, wieder geöffnet, geteilter Flug, Nachtrag ungeübt, Nachtrag gelandet, laufende Sitzung.
- Es meldet je Kind (`lernender_id`), welche Flüge **heute** „Test möglich“ zeigen (Regel der App 0.99.1) und nach FT-A gesperrt wären, mit Einheit und offenen Etappen.
- Abschlussmeldung unter 600 Zeichen. Die Fälle zählen eigene Zähler, keine Transaktions-IDs, deshalb ergibt sich dieselbe Meldung auch in einer umschließenden Untertransaktion (im Test geprüft).
- Kann ein Fall wegen der Live-Daten nicht gebaut werden (z. B. keine geteilte Einheit ohne Sitzung des Testkinds), steht er als „nicht geprüft“ in der Meldung. Ein falsches Ergebnis bricht ab.

## Entschieden (Projektleiter, 02.12.)
1. Bestandene Flüge mit offener Kür bleiben ohne Nachtragstest. 2. Gemeinsamer Nachtragstest, wenn alle neuen Pflicht-Etappen gelandet sind. 3. `thema_stufe` wird jetzt nicht angefasst.

## Frühere offene Fragen (erledigt)
1. Schon bestandene Flüge mit offener **Kür**-Etappe: Bleiben sie ohne Test für diese Etappe (Vorschlag: ja, wie bisher), oder soll auch eine neue Kür-Etappe einen Nachtragstest auslösen?
2. Mehrere neue Pflicht-Etappen nach dem Flugtest: Nachtragstest erst, wenn **alle** gelandet sind (so gebaut, eine Sitzung)? Oder je gelandeter Etappe sofort (mehrere kleine Tests)?
3. Soll `thema_stufe` (Hauptknopf „Test offen“) Etappen ohne Übungsaufgabe ebenso ausnehmen? Heute sperren sie dort. Das wäre ein eigener kleiner Schritt.
