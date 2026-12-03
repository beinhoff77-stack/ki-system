# KIND-S1 – lesende Zusatzfelder für die Kind-Seite des Lehrers

Stand 03.12.2026, gebaut, **nicht eingespielt**. Nur lesende Erweiterungen, abwärtsverträglich: neue Felder zusätzlich, bestehende unverändert. Die Edge braucht keine Änderung (keine neue Aktion).

## Wie heute gerechnet wird (Repo-Migrationen)
- **`api.schule_lernstand`** (W150, `20261114_w150_lernstand.sql`, danach mehrfach per Textersetzung ergänzt):
  - `lerntage`: verschiedene `lerntag.datum` mit `datum > current_date - 28`. `current_date` ist das Datum des **Servers**, nicht der Ortstag des Kindes; kein Filter auf `fach`.
  - `woche`: alle Zeilen von `schule.versuch` mit `am > now() - 7 Tage` (gleitende 7 × 24 Stunden, nicht Ortstage). Gezählt werden alle Antwortzeilen (auch Tests und 2. Anlauf): `aufgaben`, `richtig`, `mit_tipp` (`hilfe > 0`).
- **`schule.reise_karte`** (RD-S, ergänzt von ZP-S, NB-S, RK-D): je Flug ein Aufruf von `schule.thema_stufe(kind, thema)` – Stufe, Zeichen, `gesetzt` („komplett“ = Kann er, „wiederholen“), Etappen, gelandet, sicher, im Plan. Dazu der Stempel aus `flug_erstabschluss`. `test_offen` gab sie bisher nicht aus.
- **Lehrplan-Matrix** (`schule.lehrplan_matrix`, LM-S): je Kind und Thema die Ausgabe von `schule.thema_stufe` (ohne einige Felder). `test_offen` kommt also aus `thema_stufe` (LB-3) und ist wahr, solange die Stufe nicht „komplett“ (Kann er) ist und einer dieser Fälle zutrifft:
  - eine Testsitzung des Flugs läuft;
  - ein Lernziel steht auf „fehler“;
  - alle Etappen sind gelandet, aber kein Blocktest ist abgeschlossen.
- **Ortstag des Kindes:** `schule.lern_datum(kind, zeit)` = `(zeit at time zone lernender.zeitzone)::date` (Rückfall Europe/Berlin) und `schule.heute_tag(kind)` (WD-S3/I-2). Dieselbe Regel verwenden Wiederholung, Cockpit, Tagesbudget und – über die Zone des Kindes – das Zieldatum.
  - `lerntag.datum` schreibt der Trigger `versuch_lerntag`. Seine Live-Fassung steht nicht im Repo; die Tabelle hat eine Spalte `zeitzone`. Ob `lerntag.datum` immer gleich `lern_datum` der Antwort ist, kann nur die Lese-Datei an der echten Datenbank zeigen (Felder `lerntag_ohne_versuch_14`, `versuchstage_ohne_lerntag_14`).

## Neue Felder
**`api.schule_lernstand`** (eingebaut an genau einer Stelle, vor `woche`):
- `tage`: 14 Einträge, die Ortstage des Kindes bis heute (einschließlich, aufsteigend). Je Tag:
  - `datum`;
  - `lerntag`: es gibt eine Zeile in `schule.lerntag` mit diesem Datum (Regel wie `lerntage`);
  - `bordkarten`, `richtig`, `mit_tipp`: dieselbe Zählung wie `woche` (alle Antwortzeilen), aber je Ortstag (`lern_datum`);
  - `etappen_gelandet`: eigene Landungen mit `sitzt_am` an diesem Ortstag (Regel wie ZD-S2: sitzt, nicht gesetzt, `landung_art` vorhanden, `landung.am = sitzt_am`). Es zählt nur die letzte Landung je Etappe, siehe unten;
  - `fluege_bestanden`: abgeschlossene Flugtests (`blocktest`/`korrektur`) mit `flug_geschafft`, abgeschlossen an diesem Ortstag.
- `landungen`: `{"<einheit_id>": {"<lernziel>": [ {am, tag, art, eigene, gesetzt_am?, wdh_gesetzt_am?, landung?} ]}}` für sitzende Etappen.
  - **Gespeichert ist nur die letzte Landung je Etappe** (`karte_stand.sitzt_am`, `landung_art`, `landung`). Frühere Landungen derselben Etappe stehen in keiner Tabelle und werden nicht rekonstruiert. Die Liste hat deshalb höchstens einen Eintrag.
  - `eigene` = selbst gelandet; `gesetzt_am` = durch „Kann er“ gesetzt.
- Bestehende Felder (`woche`, `lerntage`, `einheiten`, `pausen` …) bleiben unverändert. Der Test vergleicht das ganze Ergebnis ohne die neuen Felder vor und nach dem Einbau.

**`schule.reise_karte`** (je Flug, eingebaut an genau einer Stelle, nach `golden`):
- `test_offen`: aus derselben `thema_stufe`-Ausgabe, die die Funktion ohnehin je Flug holt. Gleiche Quelle wie die Matrix, kein zweiter Aufruf, keine Kopie der Regel.
- `kann_schon_am` / `wdh_gesetzt_am`: frühestes `karte_stand.gesetzt_am` bzw. `wdh_gesetzt_am` der Etappen des Flugs. **Soweit gespeichert:** Etappen, die beim „Kann er“ schon saßen, bekommen kein `gesetzt_am`. Saßen alle schon, ist das Datum `null`. `route_aenderung` hält den Planschritt fest, aber nicht je Flug, und wird nicht herangezogen.

## Technik
- **Neue Funktionen** (nur lesen, `set jit = off`): `schule.kind_s1_tage(kind, bis)`, `schule.kind_s1_landungen(kind)`, `schule.kind_s1_flug_gesetzt(kind, einheit)`.
- **Geändert:** `api.schule_lernstand` und `schule.reise_karte`, je an genau einer Ankerstelle (Paket bricht ab, wenn sie nicht genau einmal vorkommt); dazu `jit = off` für beide.
  - Ihr md5 ändert sich; künftige Pakete, die einen dieser md5 binden, brauchen den neuen Wert. Paket und Probe melden den md5 vorher.
  - **Harte Bindung an den Live-Stand** (wie STUFE3-REGEL): vorher genau `api.schule_lernstand` = `e1576bedfd35ac4b9b9a18dae1f4fa06` und `schule.reise_karte` = `83b4bcd8ca47f71095f7c83e60dacbcd`. Im Zweitlauf muss das Zurückersetzen der einen Stelle genau diesen Stand ergeben, sonst Abbruch. Die Probe meldet je Funktion „md5 vorher -> nachher“.
- **Nicht angefasst:** `etappen_stand`, `karte_landet`, `test_starten_intern`, `karte_buchen`, `thema_stufe` und alle übrigen Funktionen. Keine Daten, kein Trigger, kein DROP/DELETE.
- **Laufzeit** im Nachbau (20 000 Versuche eines Kindes, ohne Index): `kind_s1_tage` 8 ms (65 ms mit erzwungenem JIT), `schule_lernstand` 30–35 ms, Nachbau-Reisekarte 1–6 ms.
- **Dateien:** `tools/tests/kind_s1_einspielen.py` (Erzeuger), `tools/tests/kind_s1_test.py`, `supabase/migrations/20261224_kind_s1.sql` = `tools/tests/aus/kind_s1_einspielen.sql`, `kind_s1_probe.sql`, `kind_s1_lesen.sql` (nur SELECT: md5 und Anker beider Funktionen, je Kind Abgleich Lerntag ↔ Ortstag der Versuche, Zahl der gespeicherten Landungen und gesetzten Flüge).

## Live-Werte der Lese-Datei (03.12., vor dem Einspielen)
- **Funktionen:**
  - `schule.reise_karte`: md5 `83b4bcd8ca47f71095f7c83e60dacbcd`, Anker 1, neu 0, Einstellungen nur `search_path`.
  - `api.schule_lernstand`: md5 `e1576bedfd35ac4b9b9a18dae1f4fa06`, Anker 1, neu 0, Einstellungen nur `search_path`.
- **Kinder 1/2/3:**

| | Kind 1 | Kind 2 | Kind 3 |
|---|---|---|---|
| Zeitzone gesetzt | ja | ja | ja |
| Lerntage (14 Ortstage) | 12 | 12 | 5 |
| Versuche (14 Ortstage) | 460 | 568 | 79 |
| Lerntag ohne Versuch | 0 | 0 | 0 |
| Versuchstag ohne Lerntag | 0 | 0 | 0 |
| Landungen gespeichert | 45 | 90 | 6 |
| Flüge mit „Kann er“-Datum | 0 | 7 | 0 |

- `lerntag.datum` entspricht damit live dem Ortstag der Antworten.

## Nur an der echten Datenbank zu klären
- Erledigt am 3.12. (siehe oben): Ankerstellen, md5 vorher, `lerntag.datum` = Ortstag, Zeitzonen.
- Laufzeit mit den echten Daten (Probe meldet die Werte je Kind; die Reisekarte live ist größer als der Nachbau).
