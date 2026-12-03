# EINST-S1 – Server der Einstellungsseite des Lehrers, Stufe 1

Stand 04.12.2026 (Gegenprüfung 1403). Gebaut, **nicht eingespielt**. Edge 0.10.4 ist vorbereitet, aber **nicht ausgeliefert**; nach dem Einspielen ist ein Deploy von `lernen-api` nötig.

## Was gebaut ist
- **Zwei Aufrufe**, Form wie `schule_cockpit_besprochen`: Edge-Aktion → `api.schule_einstellungen_*(text schluessel, jsonb daten)` (security definer) → interne Funktion `schule.einst_*`.
- **Drei Tabellen**, RLS an, keine Rechte für anon, authenticated und council_mcp:
  - `schule.regel_katalog`: Katalog und Revision je Regel;
  - `schule.regel_protokoll`: jede Änderung;
  - `schule.regel_anfrage`: erfolgreiche Anfragen, für Wiederholungen.
- **Unverändert:** `schule.regel` (Spalten und Werte), `schule.wd_regel` und alle Leser. Es gibt keinen Trigger und keinen Umbau bestehender Funktionen.
- **Schreibbar ist nur Stufe 1** – genau 15 Werte:
  - `cockpit_fehler`, `cockpit_lerntage`;
  - die 13 Sterne-Tarife: `sterne_uebung_richtig`, `sterne_uebung_mit_hilfe`, `sterne_wdh_richtig`, `sterne_test_richtig`, `sterne_bonus_richtig`, `sterne_landung_ohne_fehler`, `sterne_landung_wenig_fehler`, `sterne_landung_sonst`, `sterne_etappe_abgelegt`, `sterne_flug_abgelegt`, `sterne_ort_geschafft`, `sterne_expedition_geschafft`, `sterne_expedition_fehlerfrei`.
- Alle 64 Katalog-Schlüssel stehen in `schule.regel_katalog`. Die übrigen lehnt der Server ab (`EINST_STUFE_NICHT_FREIGEGEBEN` bzw. `EINST_GESPERRT`).

## Entscheidungen
- **Katalog mit Texten in der Datenbank.** Titel, Erklärung, Einheit und Hinweise stehen in `regel_katalog.info` und kommen in `schule_einstellungen_lesen` mit.
  - Grund: eine Quelle für Grenzen **und** Texte. Die Seite zeigt nie einen Bereich, der nicht zur Prüfung passt.
  - Das SQL erzeugt `tools/tests/einst_s1_einspielen.py` aus `inhalte/plan/einstellungen-katalog.json` (je Eintrag `stand_md5`). Das Paket prüft die Prüfsumme des ganzen Katalogs.
  - Ein geänderter Katalog braucht ein neues Paket.
- **Revision in `schule.regel_katalog`, nicht in `schule.regel`.**
  - `schule.regel` hat über 60 Leser und wird von Paketen direkt geändert. Ihr Live-Aufbau steht nicht im Repo. Eine neue Spalte oder ein Trigger dort wäre ein Eingriff in fremde Wege.
  - **Änderung von außen** (z. B. ein Paket ändert `schule.regel` direkt): Der Katalog merkt sich zu jeder Revision den Stand (`revision_wert`). Weicht der Wert ab, zählt das als eine weitere Revision. Lesen zeigt sie sofort an; Setzen schreibt sie fest (Protokoll-Art `aussen`). So schützt die Revision auch dann gegen A→B→A.
  - **Grenze:** Geht eine Änderung von außen wieder auf den alten Wert zurück, bevor jemand liest oder setzt, bleibt sie unsichtbar. Dann hat sich am Wert nichts geändert.
- **Stufen-Freigabe** über die Katalogspalte `schreibbar` (Stufe 1: genau die 15).
  - Eine spätere Stufe schaltet ein eigenes Paket frei, mit den Prüfungen, die sie braucht (Stufe 3: Kriterien je Besprechung, Advent-Saisonregeln).
  - `freigegeben_stufen` in der Antwort wird daraus berechnet.
- **Berechtigung** (`schule.einst_berechtigt`), die engste saubere Regel. Die Werte gelten für alle Kinder, daher:
  - **Lern-Sitzung:** Rolle `eltern` oder `lehrer` **und** an kein einzelnes Kind gebunden (`lern_login.lernender_id` leer).
  - **App-Sitzung (Council-Zugang):** ausdrücklich das Recht `leiten` (`schule.ist_leiter`). Dass es kein Lernzugang ist, genügt nicht.
  - **In beiden Fällen:** sichtbar für **jedes** aktive Kind (`schule.sieht`).
  - **Abgelehnt:** ein an ein Kind gebundener Lehrer, ein Kind, ein Council-Zugang ohne `leiten`, keine Anmeldung.
  - Lesen und Setzen haben dieselbe Regel.
  - Heute sieht jeder Leiter ohnehin alle Kinder (`schule.sieht`). Die Prüfung hält die Regel aber fest, falls sich das ändert.
- **Gemeinsame Sperre:** eine Transaktionssperre für alle Einstellungs-Aufrufe, dazu die betroffenen Zeilen von `schule.regel` (`for update`, feste Reihenfolge). Das schützt auch gegen ein gleichzeitig laufendes Paket.
- **Weiche Hinweise** (Anreizreihenfolge der Sterne, `misch_jede_bis_kl6 >= misch_jede`) prüft der Server nicht hart. Er gibt sie nur als `hinweise` zurück.

## `schule_einstellungen_lesen {}`
```json
{"ok": true, "stand": "einst-s1", "freigegeben_stufen": [1],
 "gruppen": {"besprechen": "Besprechen", "sterne": "Sterne", "…": "…"}, "stufen": {"1": "Anzeigegrenzen des Cockpits und alle Sterne-Tarife", "…": "…"},
 "regeln": [{"schluessel": "cockpit_lerntage", "gruppe": "besprechen", "untergruppe": null, "einstellbar": "ja", "stufe": 1, "block": null,
             "typ": "zahl", "json_typ": null, "min": 3, "max": 60, "schritt": 1, "standard": 20, "aus_wert": null, "hat_aus": false,
             "risiko": "niedrig", "wirkung_ab": "sofort", "abhaengigkeit": [], "schreibbar": true,
             "wert": 20, "wert_vorhanden": true, "revision": 0, "geaendert_am": null,
             "titel": "Zeitraum des Cockpits: letzte … Lerntage", "erklaerung": "…", "einheit": "Lerntage", "wirkung_hinweis": "…", "risiko_grund": "…"}],
 "weitere": {"spaeter": 4, "nein-innere-Regel": 9, "nein-technisch": 3},
 "verlauf": [{"am": "2026-12-05T09:12:03+01:00", "wer": "eltern:…", "anfrage_id": "…", "gruppe_nr": 7, "schluessel": "cockpit_lerntage", "art": "seite",
              "alt": 20, "alt_vorhanden": true, "neu": 30, "revision_vorher": 0, "revision": 1, "wirkt_ab": "sofort", "bestaetigt": false}]}
```
- **`regeln`:** nur `einstellbar = ja` und die sichtbar gesperrten (`nein-gesperrt`), heute 48.
  - Später, innere und technische Regeln erscheinen nur als Zahl in `weitere`.
  - `schreibbar` sagt, ob die Seite den Wert ändern darf. Stufe 2 und 3 sind sichtbar, aber gesperrt.
- **`revision`** ist mit jedem Setzen zurückzuschicken.
- **`wert_vorhanden`:** `false` = keine Zeile in `schule.regel`; dann gilt der Rückfall im Code.
- **`abhaengigkeit`:** die Bedingungen in prüfbarer Form (`links`, `op`, `rechts`, `…_tage`, `art`, `bedingung`, `text`).
- **`verlauf`:** die letzten 50 Einträge, neueste zuerst.
  - `art: aussen` = eine von außen erkannte Änderung.
  - `wer` ist die Rolle und der Anzeigename (`schule.ww_von`), nie ein Zugangsschlüssel. Bei `aussen` ist es der Zugang, dessen Setzen die Änderung festgeschrieben hat.

## `schule_einstellungen_setzen {aenderungen, anfrage_id, bestaetigt?}`
```json
{"aenderungen": [{"schluessel": "cockpit_lerntage", "wert": 30, "revision": 0}], "anfrage_id": "einst-2026-12-05-0001"}
```
- **Mehrere abhängige Werte gehören in EINEN Aufruf.** Der Server prüft den ganzen Zielzustand (neue Werte plus unveränderte Partner) und ändert alles oder nichts.
- **`wert`** ist genau der JSON-Wert: Zahl als JSON-Zahl (keine Zeichenkette), ganzzahlig, im Schritt ab `min`, im Bereich. Ein fehlendes `wert` ist ein Eingabefehler; JSON-`null` ist nur erlaubt, wo der Katalog „aus“ als `null` führt (`hat_aus`, `aus_wert`).
- **`anfrage_id`:** 8–100 Zeichen. Gleiche Nummer mit gleicher Nutzlast und gleicher Kennung → die ursprüngliche Antwort mit `"wiederholt": true, "geaendert": false`. Andere Nutzlast oder andere Kennung → `EINST_ANFRAGE_ANDERS`.
  - Normalisiert werden: Einträge sortiert, nur `schluessel`, `wert`, `revision`, dazu `bestaetigt`.
  - Abgelehnte Anfragen werden nicht abgelegt; ein erneuter Versuch wird neu geprüft.
- **`bestaetigt: true`** braucht es nur bei Risiko `hoch`. In Stufe 1 ist keiner der Werte hoch.

**Erfolg:**
```json
{"ok": true, "geaendert": true, "anfrage_id": "einst-2026-12-05-0001", "gruppe_nr": 7, "am": "…",
 "aenderungen": [{"schluessel": "cockpit_lerntage", "alt": 20, "alt_vorhanden": true, "neu": 30, "revision_vorher": 0, "revision": 1, "wirkung_ab": "sofort"}],
 "hinweise": []}
```
- **Gleicher Wert wie gespeichert:** `"unveraendert": true`, keine neue Revision, keine Protokollzeile. Ist das der einzige Eintrag, ist `geaendert` `false`.
- **`hinweise`:** verletzte weiche Bedingungen, gespeichert wird trotzdem. Beispiel: `{"bedingung": "sterne_uebung_mit_hilfe <= sterne_uebung_richtig", "text": "Mit Hilfe sollte nicht mehr bringen als selbst gelöst."}`.

**Abgelehnt** (nichts geändert), mit einem Eintrag je Grund:
```json
{"ok": false, "geaendert": false, "anfrage_id": "…",
 "fehler": [{"code": "EINST_STAND_VERALTET", "schluessel": "cockpit_lerntage", "aktuell": {"wert": 30, "wert_vorhanden": true, "revision": 1}}]}
```

## Fehlercodes
**In `ergebnis.fehler[]`** (die Seite zeigt sie je Wert an):

| Code | Bedeutung | Was die Seite tut |
|---|---|---|
| `EINST_STAND_VERALTET` | Die Revision passt nicht: inzwischen geändert, auch A→B→A oder von außen. `aktuell` enthält Wert und Revision. | „Inzwischen geändert“ zeigen, neu laden |
| `EINST_TYP` | falscher JSON-Typ (Zeichenkette statt Zahl, Zahl statt Boolean, kein gültiges Datum) | Eingabe berichtigen |
| `EINST_GANZZAHL` | Zahl mit Nachkommastellen | |
| `EINST_SCHRITT` | nicht im Schritt ab `min` (Sterne: Fünferschritte) | |
| `EINST_BEREICH` | außerhalb von `min`–`max` | |
| `EINST_NULL_NICHT_ERLAUBT` | JSON-`null`, wo „aus“ nicht erlaubt ist | |
| `EINST_UNBEKANNT` | Schlüssel nicht im Katalog | |
| `EINST_GESPERRT` | Katalog führt ihn als gesperrt, später, innere oder technische Regel | |
| `EINST_STUFE_NICHT_FREIGEGEBEN` | Stufe 2/3, noch nicht freigegeben | gesperrt anzeigen |
| `EINST_ABHAENGIGKEIT` | harte Bedingung am Zielzustand verletzt (`bedingung`, `text`, `schluessel` [links, rechts]) | Partner im selben Aufruf mitschicken |
| `EINST_BESTAETIGUNG_FEHLT` | Risiko hoch ohne `bestaetigt: true` | Rückfrage zeigen |
| `EINST_ANFRAGE_ANDERS` | `anfrage_id` schon für andere Werte oder einen anderen Zugang verwendet | neue Nummer erzeugen |
| `EINST_BEDINGUNG_UNBEKANNT` | harte Bedingung, die der Server nicht prüfen kann. In Stufe 1 nicht möglich, der Erzeuger verhindert es. | |
| `EINST_TYP_NICHT_UNTERSTUETZT` | Typ ohne Server-Prüfung (`anteil`, `zahlenliste`, `liste_auswahl`, `objekt`, `text`). Keiner davon ist schreibbar. | |

**Als Ausnahme** (Edge-Antwort `{"ok": false, "fehler": "…"}`):
- `EINST_NICHT_BERECHTIGT: …` und `Nicht angemeldet`.
- `EINST_EINGABE: …`: `anfrage_id` falsch, `aenderungen` leer oder über 64 Einträge, Eintrag ohne `wert` oder `revision` bzw. mit fremden Feldern, Schlüssel doppelt, `bestaetigt` kein Boolean.

## Protokoll (`schule.regel_protokoll`)
Je geändertem Schlüssel eine Zeile, alle Zeilen eines Aufrufs mit derselben `gruppe_nr` (= `regel_anfrage.nr`). Inhalt:
- Serverzeit `am`;
- `wer_tn` (Kennung: Lern-Login negativ, Council-Teilnehmer positiv) und `wer` (Rolle:Name);
- `anfrage_id`, `schluessel`, `art` (`seite` | `aussen`);
- `alt` und `neu` als `{"w": wert}` (`null` = keine Zeile), Revision vorher und nachher, `wirkt_ab`, `bestaetigt`.
- Eindeutig ist (Schlüssel, Anfrage, Art). Es enthält keine Zugangsschlüssel, nichts wird gelöscht.

## Sonst geprüft
- **`cockpit_lerntage` mit Rückfall 10** (nur geprüft, nicht geändert):
  - Fundstellen: `schule.cockpit_fenster` (`wd_regel('cockpit_lerntage', 10)`, COCKPIT-S1) und `schule.cockpit_lesen` (`v_lt`, COCKPIT-S1/S2, unverändert in S3).
  - Der Rückfall greift nur, wenn die Zeile in `schule.regel` fehlt; über die Seite gesetzt, steht sie immer da.
  - **Vorschlag:** nicht mit diesem Paket ändern. `cockpit_lesen` ist an den S2/S3-Stand gebunden, und eine Angleichung wäre ein Eingriff in zwei gebundene Funktionen. Stattdessen prüft das Paket, dass jede schreibbare Regel eine Zeile in `schule.regel` hat; ohne Zeile bricht es ab. Angleichen auf 20 erst mit dem nächsten Paket, das `cockpit_lesen` ohnehin anfasst.
- **Edge:** `lernen-api` führt eine feste Aktionsliste. Die zwei Aktionen sind ergänzt (VERSION 0.10.4, Hinweis für `/hilfe`). **Deploy nötig**, erst nach dem Einspielen von EINST-S1.

## Dateien
- `tools/tests/einst_s1_einspielen.py` (Erzeuger), `tools/tests/einst_s1_test.py`.
- `supabase/migrations/20261226_einst_s1.sql` = `tools/tests/aus/einst_s1_einspielen.sql`.
- **`einst_s1_probe.sql`**: an echten Daten, rollt alles zurück. Sie prüft:
  - je Stufe-1-Schlüssel A→B→A mit Revision, Wiederholung, andere Nutzlast und alte Revision;
  - acht Ablehnungen;
  - lesen ohne Zugang;
  - am Ende sind die Werte gleich und die Revisionen um +2 gestiegen.
- `einst_s1_lesen.sql` (nur SELECT).
- **Gebunden** (prosrc-md5 laut Repo, live noch zu bestätigen): `schule.ist_lern`, `lern_ich`, `wer_tn`, `ist_leiter`, `sieht`, `ww_von`.

## An der echten Datenbank zu klären (Lese-Datei `einst_s1_lesen.sql`)
- Spalten, Schlüssel und Trigger von `schule.regel` (der Aufbau steht nicht im Repo). Das Paket verlangt `schluessel text` eindeutig, `wert jsonb` und keine weiteren Pflichtspalten ohne Standard.
- md5 der sechs Rechte-Funktionen (`gleich` = Repo-Stand). Weicht einer ab, trage ich den Live-Wert ein, nachdem ich die Abweichung geprüft habe.
- Zahl der Lern-Logins je Rolle und gebunden/ungebunden, und der Council-Zugänge mit `leiten`. Wer darf heute die Seite nutzen?
- Heutige Werte der 15 Stufe-1-Schlüssel. Fehlt einer, bricht das Paket ab.
- Katalog-Schlüssel, die in `schule.regel` fehlen, und Regeln, die nicht im Katalog stehen.
