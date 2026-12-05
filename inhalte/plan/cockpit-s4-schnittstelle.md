# COCKPIT-S4 – Besprechung: Etappen sicher herausnehmen, Sammelaufruf, „angelegt von“

Stand 05.12.2026 (Gegenprüfung 1437). Gebaut und im Nachbau getestet, **nicht eingespielt**. Rückwärtsverträglich: Die App 0.99.8 läuft unverändert weiter.

## Was sich ändert (Überblick)
| Nr. | Wunsch | Umsetzung |
|---|---|---|
| 1 | erwartete Besprechung | optional `besprechung_id` in `schule_cockpit_besprechung_etappe` |
| 2 | leere Besprechung | letzte Etappe heraus → Besprechung geschlossen und „leer aufgelöst“ (neue Spalte `cockpit_besprechung.aufgeloest_am`) |
| 3 | eindeutige Antwort | `rest`, `abgelegt`, `aufgeloest`, `besprechung_offen`; Wiederholung liefert das ursprüngliche `geaendert` |
| 4 | Sammelaufruf | optional `etappen: [{einheit_id, lernziel}]` (1–60), eine Transaktion |
| 5 | „angelegt von“ | `schule_cockpit_lesen`: `besprechung.offen.von` |

## `schule_cockpit_besprechung_etappe`
**Eingabe** (alle bisherigen Formen gelten weiter):
```json
{"lernender_id": 1, "anfrage_id": "…", "einheit_id": 10, "lernziel": "A", "entfernen": true, "besprechung_id": 7}
{"lernender_id": 1, "anfrage_id": "…", "etappen": [{"einheit_id": 10, "lernziel": "A"}, {"einheit_id": 11, "lernziel": "X"}], "entfernen": true, "besprechung_id": 7}
```
- **Entweder** `einheit_id` + `lernziel` **oder** `etappen`; beides zusammen ist ein Fehler.
- `etappen`: 1–60 Einträge, je genau `{einheit_id (Zahl), lernziel (Text)}`.
- `besprechung_id` (optional): die Besprechung, die die App gerade zeigt.
- `entfernen` (optional, Boolean): wie bisher, gilt für alle Etappen des Aufrufs.

**Erwartete Besprechung** (`besprechung_id` gesetzt): Ist sie nicht die offene Besprechung des Kindes (oder es gibt keine offene), ändert der Server nichts:
```json
{"ok": true, "stand": 2, "geaendert": false, "grund": "andere_besprechung", "besprechung_id": 9, "besprechung_offen": true}
```
`besprechung_id` ist dann die offene Besprechung oder `null`. Das gilt auch fürs Aufnehmen: Mit `besprechung_id` legt der Server keine neue Besprechung an.

**Antwort, Einzelaufruf** – bisherige Felder unverändert, dazu:

| Feld | Bedeutung |
|---|---|
| `rest` | Zahl der Etappen, die danach in dieser Besprechung stehen (nicht entfernt) |
| `abgelegt` | `true`: durch diesen Aufruf abgelegt, weil alle übrigen besprochen sind |
| `aufgeloest` | `true`: die letzte Etappe wurde herausgenommen, die Besprechung ist leer aufgelöst |
| `besprechung_offen` | gibt es danach noch eine offene Besprechung (`false` bei abgelegt oder aufgelöst) |

Beispiel „letzte Etappe heraus“:
```json
{"ok": true, "stand": 2, "geaendert": true, "besprechung_id": 9, "rest": 0, "abgelegt": false, "aufgeloest": true, "besprechung_offen": false}
```
Die bisherigen `grund`-Texte bleiben: `keine offene Besprechung`, `nicht in der Besprechung`, `schon in der Besprechung`; neu ist nur `andere_besprechung`.

**Antwort, Sammelaufruf:**
```json
{"ok": true, "stand": 2, "sammel": true, "geaendert": true, "anzahl": 3, "geaendert_anzahl": 2, "unveraendert_anzahl": 0, "fehler_anzahl": 1,
 "besprechung_id": 9, "besprechung_offen": false, "rest": 1, "abgelegt": true, "aufgeloest": false,
 "ergebnisse": [{"einheit_id": 10, "lernziel": "B", "ok": true, "geaendert": true, "besprechung_id": 9},
                {"einheit_id": 10, "lernziel": "A", "ok": false, "geaendert": false, "fehler": "Etappe ist schon besprochen – erst zurücknehmen"},
                {"einheit_id": 11, "lernziel": "X", "ok": true, "geaendert": true, "besprechung_id": 9}]}
```
- Alle Etappen in **einer** Transaktion und unter der Sperre je Kind, in der gesendeten Reihenfolge.
- Ein Fehler einer Etappe („schon besprochen“, „Etappe nicht gefunden“) wird ihr Ergebnis (`ok: false`, `fehler`). Die übrigen laufen weiter; jede Etappe ist eine eigene Untertransaktion.
- Doppelte Einträge: der zweite ist `geaendert: false` mit `grund`.
- Gesamtzahlen und `rest`/`abgelegt`/`aufgeloest`/`besprechung_offen` beziehen sich auf den Stand **nach** allen Etappen.

**Wiederholung derselben `anfrage_id`** (gleiche Daten): die ursprüngliche Antwort mit **ihrem** `geaendert` und `wiederholt: true`. Bisher kam immer `geaendert: false`.
- `wiederholt: true` + `geaendert: true` = „war schon erledigt“.
- `wiederholt: true` + `geaendert: false` = „hat schon damals nichts geändert“.
- Gilt nur für diese Aktion; `schule_cockpit_besprochen` bleibt wie bisher (offene Entscheidung, siehe unten).

**Fehler** (Ausnahme, Edge-Antwort `{ok: false, fehler}`): `entweder einheit_id/lernziel oder etappen`, `etappen: Liste mit 1–60 Einträgen`, `etappen: jeder Eintrag {einheit_id (Zahl), lernziel (Text)}`, `besprechung_id: Zahl`; dazu alle bisherigen (`einheit_id: Zahl`, `entfernen: true oder false`, `anfrage_id …`, `Etappe nicht gefunden`, `Etappe ist schon besprochen – erst zurücknehmen` beim Einzelaufruf).

## Leer aufgelöste Besprechung
Wird die letzte nicht entfernte Etappe herausgenommen, setzt der Server `abgelegt_am` **und** `aufgeloest_am` (Prüfbedingung: `aufgeloest_am` nur bei `abgelegt_am`). Wirkung auf alle Leser (die zehn Funktionen mit Bezug zu `cockpit_besprechung`/`cockpit_anfrage`):

| Leser | Wirkung |
|---|---|
| `schule_cockpit_lesen` | `besprechung.offen`: keine (abgelegt). `besprechung.fruehere` zählt leer aufgelöste **nicht** mit. |
| `schule_cockpit_besprechung_lesen` | ohne id: keine offene. `fruehere` ohne leer aufgelöste. Mit ihrer id lesbar, dann `leer_aufgeloest: true`. `zuletzt_angelegt` und `zuruecknehmbar` übergehen sie. |
| `schule_cockpit_besprochen` (Zurücknehmen) | „zuletzt angelegte Besprechung“ = die jüngste **nicht** aufgelöste. Ohne diese Änderung würde eine leer aufgelöste das Zurücknehmen in der vorigen Besprechung sperren. |
| Nachprüfung (`cockpit_besprochen_stand`), Nachprüfungskarten (`mischkarten`) | keine: sie lesen nur besprochene, nicht entfernte Etappen; eine aufgelöste hat keine. Unverändert. |
| Ablegen (`cockpit_besprechung_ablegen`) | unverändert; gilt weiter, wenn mindestens eine Etappe bleibt und alle besprochen sind. |
| Aufnehmen danach | legt wie bisher eine neue Besprechung an. |

Im Bestand gibt es keine leere offene Besprechung (gelesen 5.12.). Das Paket meldet die Zahl nach dem Einspielen.

## `schule_cockpit_lesen`
`besprechung.offen` hat zusätzlich `von` = gespeicherter Anleger (`cockpit_besprechung.von`, Form `rolle:Bezeichnung`, z. B. `eltern:App`). Die App zeigt daraus „angelegt am … von …“; sie sollte nur den Teil vor dem Doppelpunkt als Rolle auswerten. Sonst unverändert (das Paket vergleicht die Ausgabe aller aktiven Kinder ohne `von` vorher/nachher).

## Was die App tun muss
- **Nichts für 0.99.8.** Sie schickt keine neuen Felder; Antworten haben nur zusätzliche Felder. Einziger Unterschied: Bei „Noch einmal“ mit derselben `anfrage_id` kommt jetzt `geaendert: true`, wenn der erste Versuch schon gespeichert hatte – die Meldung „aus der Besprechung genommen“ ist dann richtig (bisher „nichts geändert“).
- **Für das Herausnehmen (neue App-Fassung):**
  1. immer `besprechung_id` der angezeigten Besprechung mitschicken; bei `grund: andere_besprechung` neu laden und nichts melden außer „Die Besprechung hat sich inzwischen geändert“;
  2. nach dem Aufruf `besprechung_offen`/`aufgeloest`/`abgelegt`/`rest` auswerten statt die Etappen selbst zu zählen;
  3. mehrere angekreuzte Etappen mit **einem** Sammelaufruf senden; Ergebnisse mit `ok: false` einzeln anzeigen;
  4. bei `wiederholt: true` das ursprüngliche `geaendert` nehmen.
- **Neue Fassung erkennen:** `GET /hilfe` nennt nach dem Edge-Nachtrag `etappen?` und `besprechung_id?` in der Parameterliste. Ohne den Nachtrag die neuen Felder nicht schicken.

## Edge (eigener Schritt, Deploy nötig)
Die Edge reicht die Daten ungefiltert durch; die Parameterliste ist nur für `GET /hilfe`. Der Nachtrag (Version 0.10.5) ändert nur Liste, Hinweis und Kopfkommentar – genauer Diff: `tools/tests/aus/cockpit_s4_edge.diff` (gegen `index.ts` md5 bd038b9d…, danach d92aeb30…). Die Datei im Repo ist **nicht** geändert; erst nach dem Einspielen von COCKPIT-S4 anwenden und ausliefern.
```diff
-const VERSION = '0.10.4'
+const VERSION = '0.10.5'
-  schule_cockpit_besprechung_etappe: ['lernender_id', 'anfrage_id', 'einheit_id', 'lernziel', 'entfernen?'],
+  schule_cockpit_besprechung_etappe: ['lernender_id', 'anfrage_id', 'einheit_id?', 'lernziel?', 'etappen?', 'entfernen?', 'besprechung_id?'],
+  schule_cockpit_besprechung_etappe: 'Eine Etappe: einheit_id + lernziel. Mehrere in einem Aufruf: etappen [{einheit_id, lernziel}] (1–60). …',   (in HINWEISE)
```
Achtung: `einheit_id` und `lernziel` werden in der Liste optional. Liest eine App die Parameterliste als Pflichtliste, ändert sich für sie die Anzeige; 0.99.8 prüft nur den Aktionsnamen.

## Paket und Rücknahme
- **Paket** `tools/tests/aus/cockpit_s4_einspielen.sql` = `supabase/migrations/20261227_cockpit_s4.sql`, Probe `cockpit_s4_probe.sql`:
  - Vorbedingungen: die fünf geänderten Funktionen genau im Live-Stand (sonst Abbruch), fünf unveränderte Funktionen geprüft;
  - Weiche: alt → ändern, neu → nichts, sonst Abbruch. Spalte und neue Funktion zählen nicht zur Weiche (nach einer Rücknahme bleiben sie stehen und werden übernommen);
  - Selbstprüfung: md5, Einstellungen (`jit off`, `search_path`, security definer nur bei api) und Rechte; Ausgabe von Cockpit und Besprechung jedes aktiven Kindes vorher = nachher (ohne `von`);
  - Selbsttest am Testkind in einer Untertransaktion, am Ende zurückgerollt (Probe 5.12. live: Abbruch „frühere enthält die leer aufgelöste“ – Ursache war der Selbsttest: er las den Vergleichsstand „frühere“ VOR dem vorübergehenden Ablegen der offenen Besprechung des Testkinds; diese zählte danach zu Recht als frühere. Berichtigt, die Funktionen selbst waren richtig): andere Besprechung, Sammel-Aufnehmen mit Duplikat, `von`, Entfernen mit passender Besprechung, letzte heraus → leer aufgelöst, nicht „frühere“, Kennzeichen. Eine offene Besprechung des Testkinds wird dafür nur innerhalb der Untertransaktion abgelegt.
- **Rücknahme** `cockpit_s4_ruecknahme.sql`: die fünf Funktionen zurück auf den Live-Stand (md5 wie unten). Spalte und `schule.cockpit_besprechung_aufruf` bleiben ungenutzt stehen (kein DROP). Folge: leer aufgelöste Besprechungen zählen dann wieder als „frühere“ und „zuletzt angelegte“; die Meldung nennt ihre Zahl. Zuerst die App auf einen Stand ohne die neuen Felder bringen, dann die Edge zurück, dann die Rücknahme.

## Geänderte Funktionen (prosrc-md5)
| Funktion | vorher (live 5.12. bestätigt) | nachher |
|---|---|---|
| `api.schule_cockpit_besprechung_etappe(text, jsonb)` | c9de98bea32c5ef36de6819a342b6663 | 96c1f811f474b7039bc1299095cd5415 |
| `schule.cockpit_besprechung_etappe_setzen(bigint, bigint, text, boolean, text)` | de68c83a9c09e423f66072b4e0ec16b5 | 2712fa113aba3824ae35c9d74540db14 |
| `schule.cockpit_besprechung_lesen(bigint, bigint)` | 22ad96ae26222728547c8bac835abd00 | 892435b8a8f3ea35ebb0606445d179e3 |
| `schule.cockpit_besprochen_setzen(bigint, bigint, bigint, text, boolean, text)` | 9ce6a0fb61968dbf4f2a935ac6d9f98f | a320eeff939d8d9bf05b6cbd46ba18d4 |
| `schule.cockpit_lesen(bigint)` | 3d6dd3d3c2512b4c7b963f6cfad08eb4 | a81ffbecc47394f1bfbea1e2f6387a28 |
| `schule.cockpit_besprechung_aufruf(bigint, jsonb, text)` | – (neu) | b112a277ce48201a9547a37c34ec42c3 |

Unverändert und im Paket geprüft: `cockpit_besprechung_ablegen` c00e996a…, `cockpit_besprochen_stand` 0f71a11c…, `mischkarten` 80b78969…, `api.schule_cockpit_besprechung_lesen` f6b95cfe…, `api.schule_cockpit_besprochen` 9e596fdd….

**Folge für spätere Pakete:** `cockpit_lesen` hat danach den md5 a81ffbec…; ein Paket, das es bindet, braucht diesen Wert.

## Offene Entscheidungen
- **Wiederholung bei `schule_cockpit_besprochen`:** liefert weiter `geaendert: false` bei Wiederholung. Gleich umstellen (eigene kleine Änderung) oder so lassen?
- **Grenze 60** Etappen je Sammelaufruf (größte Besprechung heute 22). Passt das?
- **Sammelaufruf bei Teilfehlern:** heute „was geht, wird gespeichert“. Alternative „alles oder nichts“ wäre strenger, aber für die App unbequemer.
- **Rücknahme mit schon leer aufgelösten:** `zuruecknehmbar` in einer älteren Besprechung kann nach der Rücknahme wieder `false` werden (die aufgelöste zählt dann als „zuletzt angelegte“). Hinnehmen oder vor einer Rücknahme prüfen?

## Ausblick (nicht in diesem Paket)
- **„besprochen ohne Nachprüfung“** je Etappe: eigene Abschlussart beim Vermerk (z. B. `besprochen_art` = `mit_nachpruefung` | `ohne_nachpruefung` an `cockpit_besprechung_etappe`). Die Nachprüfung (`cockpit_besprochen_stand`, `mischkarten`) übergeht dann Etappen ohne Nachprüfung; das Cockpit zeigt sie nach dem Vermerk nicht mehr, neue Fehler zählen wieder nach der Eingangsregel.
- **„unter Beobachtung legen aus der Besprechung“:** Etappe aus der Besprechung nehmen und im selben Schritt einen Beobachten-Vermerk (`cockpit_beobachten`) anlegen – als Option `beobachten: true` beim Entfernen oder als eigene Abschlussart. Zu klären: ob die Etappe dann als „entfernt“ (nicht in der Historie der Besprechung) oder als „abgeschlossen: beobachten“ (in der Historie) gilt.
- Beides braucht eine neue Spalte an `cockpit_besprechung_etappe` und Änderungen an `cockpit_besprochen_setzen`, `cockpit_besprochen_stand`, `cockpit_lesen` und `mischkarten` (gebunden) – eigenes Paket mit eigener Gegenprüfung.

## Dateien
`tools/tests/cockpit_s4_einspielen.py` (Erzeuger), `tools/tests/cockpit_s4_test.py` (Nachbau-Test), `supabase/migrations/20261227_cockpit_s4.sql` = `tools/tests/aus/cockpit_s4_einspielen.sql`, `cockpit_s4_probe.sql`, `cockpit_s4_ruecknahme.sql`, `cockpit_s4_edge.diff`. Vorab: `inhalte/plan/cockpit-s4-bedarf.md`.
