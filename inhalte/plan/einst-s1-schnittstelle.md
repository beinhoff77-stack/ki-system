# EINST-S1 – Server der Einstellungsseite des Lehrers, Stufe 1

Stand 04.12.2026 (Gegenprüfungen 1403, 1409 und 1413). Gebaut, **nicht eingespielt**. Edge 0.10.4 ist vorbereitet, aber **nicht ausgeliefert**; nach dem Einspielen ist ein Deploy von `lernen-api` nötig.

## Was gebaut ist
- **Zwei Aufrufe**, Form wie `schule_cockpit_besprochen`: Edge-Aktion → `api.schule_einstellungen_*(text schluessel, jsonb daten)` (security definer) → interne Funktion `schule.einst_*`.
- **Vier Tabellen**, RLS an, keine Rechte für anon, authenticated und council_mcp:
  - `schule.regel_katalog`: Katalog und Revision je Regel;
  - `schule.regel_protokoll`: jede Wertänderung in `schule.regel`, von der Seite oder von außen;
  - `schule.regel_anfrage`: erfolgreiche Anfragen, für Wiederholungen;
  - `schule.regel_schreibauftrag` (1413): je geändertem Schlüssel ein Schreibauftrag der Seite. Nur `schule.einst_setzen` schreibt ihn; der Trigger ordnet darüber die Seite zu.
- **Ein Trigger** `regel_einst_revision` auf `schule.regel` (Funktion `schule.einst_regel_geaendert`, siehe Entscheidungen). Er ist der einzige Weg zu Revision und Historie.
- **Unverändert:** Spalten und Werte von `schule.regel`, `schule.wd_regel` und alle Leser. Keine bestehende Funktion wird umgebaut.
- **Schreibbar ist nur Stufe 1** – genau 15 Werte:
  - `cockpit_fehler`, `cockpit_lerntage`;
  - die 13 Sterne-Tarife: `sterne_uebung_richtig`, `sterne_uebung_mit_hilfe`, `sterne_wdh_richtig`, `sterne_test_richtig`, `sterne_bonus_richtig`, `sterne_landung_ohne_fehler`, `sterne_landung_wenig_fehler`, `sterne_landung_sonst`, `sterne_etappe_abgelegt`, `sterne_flug_abgelegt`, `sterne_ort_geschafft`, `sterne_expedition_geschafft`, `sterne_expedition_fehlerfrei`.
- Alle 64 Katalog-Schlüssel stehen in `schule.regel_katalog`. Die übrigen lehnt der Server ab (`EINST_STUFE_NICHT_FREIGEGEBEN` bzw. `EINST_GESPERRT`).

## Entscheidungen
- **Katalog mit Texten in der Datenbank.** Titel, Erklärung, Einheit und Hinweise stehen in `regel_katalog.info` und kommen in `schule_einstellungen_lesen` mit.
  - Grund: eine Quelle für Grenzen **und** Texte. Die Seite zeigt nie einen Bereich, der nicht zur Prüfung passt.
  - Das SQL erzeugt `tools/tests/einst_s1_einspielen.py` aus `inhalte/plan/einstellungen-katalog.json`.
  - Erst- und Zweitlauf vergleichen die **tatsächlichen Metadaten**: eine Prüfsumme über alle Spalten der Tabelle (ohne Revision) gegen dieselbe Prüfsumme der Soll-Werte, im selben SQL gebildet. Eine von Hand geänderte Grenze oder Freigabe bricht ab.
  - Ein geänderter Katalog braucht ein neues Paket.
- **Revision dauerhaft im Katalog, geführt von einem Trigger auf `schule.regel`** (Gegenprüfung 1409).
  - **Warum:** Nur so sind **alle** Schreiber an dieselbe Revision und Historie gebunden, auch Pakete und Hand-Änderungen. Die erste Fassung erkannte Änderungen von außen nur beim Lesen und schrieb sie erst beim Setzen fest. Zwei Gegenbeispiele zeigten den Fehler: Zwei Außenwerte mit einem Lesen dazwischen ergaben dieselbe Revision, und eine Rückkehr von außen auf den Ausgangswert ließ die Revision sinken.
  - **Wie:** `AFTER INSERT OR UPDATE OR DELETE` je Zeile. Bei jeder **tatsächlichen** Wertänderung gilt:
    - Die Revision im Katalog steigt um 1; sie sinkt nie.
    - Eine Protokollzeile entsteht.
    - Ein gleicher Wert ändert nichts.
  - **Wer (verbindlich, Gegenprüfung 1413):** Die Sitzungseinstellung der ersten Fassung entfällt ganz; nichts wird mehr aus einer Einstellung gelesen oder geparst.
    - `schule.einst_setzen` legt vor dem Schreiben je Schlüssel einen Schreibauftrag in `schule.regel_schreibauftrag` an: `txid_current()`, Anfrage, Gruppe, Akteur, Bestätigung, erwarteter alter und neuer Wert.
    - Der Trigger (security definer) sucht einen unverbrauchten Auftrag **dieser Transaktion, dieses Schlüssels und genau dieser Änderung (alt → neu)** und verbraucht ihn. Akteur, Anfrage und Bestätigung entnimmt er ausschließlich dieser Zeile → `art: seite`.
    - Passt nichts: `art: aussen` mit `wer = 'aussen:' || session_user`, ohne Seiten-Akteur und ohne Anfrage.
    - Die Tabelle hat keine Rechte für irgendwen außer dem Eigentümer. Ein gewöhnlicher Regelschreiber (eigene Rolle mit Schreibrecht nur auf `schule.regel`) kann sie weder lesen noch beschreiben, `einst_setzen` nicht aufrufen und den Katalog nicht ändern. Was er an Kennungen setzt (alte Kennung, ungültige, leere), bleibt wirkungslos: Seine Änderung geht durch und wird als `aussen` gebucht, ohne Abbruch (getestet).
    - `einst_setzen` prüft am Ende, dass alle seine Aufträge verbraucht sind; sonst bricht es ab.
    - **Außerhalb der Zusage:** ein Datenbank-Administrator (Eigentümer oder Superuser). Er kann jede Tabelle beschreiben, also auch Schreibaufträge anlegen.
  - **Leser** bremst der Trigger nicht; er feuert nur beim Schreiben.
  - **Rekursion** gibt es nicht: Er schreibt nur Katalog und Protokoll, nie `schule.regel`.
  - **Schlüssel außerhalb des Katalogs:** nur eine Protokollzeile (`im_katalog = false`, ohne Revision), kein Fehler. Ein Paket, das eine neue Regel anlegt, scheitert so nicht an der Einstellungsseite, und die Historie bleibt vollständig. Im Verlauf der Seite erscheinen sie nicht.
  - **Mehrere Regeln in einer Transaktion:** je Zeile eine Revision und eine Protokollzeile.
  - **Löschen** einer Zeile: protokolliert (`neu = null`), Revision +1.
  - **Umbenennen** von `schluessel`: abgelehnt, weil Revision und Historie daran hängen.
  - **Vorbedingung:** `schule.regel` hat keine anderen Trigger (live gelesen: keine). Erst- und Zweitlauf prüfen, dass der Trigger da, aktiv und richtig gebaut ist: AFTER INSERT/UPDATE/DELETE je Zeile, ohne Bedingung, ohne Spaltenbeschränkung, richtige Funktion. Außerdem prüfen sie, was der prosrc-Hash nicht erfasst (1413): SECURITY DEFINER genau bei Trigger- und api-Funktionen, fester `search_path = ''` bei allen, und denselben Eigentümer wie `schule.regel` bei Funktionen und Tabellen.
- **Stufen-Freigabe** über die Katalogspalte `schreibbar` (Stufe 1: genau die 15).
  - Eine spätere Stufe schaltet ein eigenes Paket frei, mit den Prüfungen, die sie braucht (Stufe 3: Kriterien je Besprechung, Advent-Saisonregeln).
  - `freigegeben_stufen` in der Antwort wird daraus berechnet.
- **Berechtigung** (`schule.einst_berechtigt`), die engste saubere Regel. Die Werte gelten für alle Kinder, daher:
  - **Lern-Sitzung:** Rolle `eltern` oder `lehrer` **und** an kein einzelnes Kind gebunden (`lern_login.lernender_id` leer).
  - **App-Sitzung (Council-Zugang):** ausdrücklich das Recht `leiten` (`schule.ist_leiter`). Dass es kein Lernzugang ist, genügt nicht.
    - Alle App-Sitzungen lösen auf **genau einen gemeinsamen App-Zugang** auf: dieselbe Kennung `wer_tn`, im Verlauf `eltern:App`. Wer am Gerät saß, unterscheidet der Server dort nicht.
    - Verlauf und Wiederholung (`anfrage_id`) unterscheiden nur die von `wer_tn` aufgelöste Identität: Lern-Logins einzeln, die App als eine.
  - **In beiden Fällen:** sichtbar für **jedes** aktive Kind (`schule.sieht`).
  - **Abgelehnt:** ein an ein Kind gebundener Lehrer, ein Kind, ein Council-Zugang ohne `leiten`, keine Anmeldung.
  - Lesen und Setzen haben dieselbe Regel.
  - Heute sieht jeder Leiter ohnehin alle Kinder (`schule.sieht`). Die Prüfung hält die Regel aber fest, falls sich das ändert.
- **Gemeinsame Sperre** mit fester Reihenfolge:
  1. eine Transaktionssperre für alle Einstellungs-Aufrufe;
  2. die betroffenen Zeilen von `schule.regel` (`for update`, nach Schlüssel sortiert);
  3. dann ihre Katalogzeilen. Das ist dieselbe Reihenfolge, die der Trigger nimmt (erst die Regelzeile, dann ihre Katalogzeile).
  - **Pakete** schreiben ohne diese Sperre. Ändert ein Paket gleichzeitig dieselben Regeln, muss die Seite warten. Ändert es mehrere in anderer Reihenfolge, kann es zur Verklemmung kommen; die Datenbank bricht dann einen der beiden ab.
  - **`EINST_BESETZT` gilt für den ganzen Schreibweg** (1413): Der Fehlerhandler umfasst Sperren, Schreibauftrag, Ändern, Einfügen und Antwort. Abgefangen werden Sperrwartezeit überschritten, Verklemmung, Schlüsselkonflikt (z. B. extern gelöschte Regelzeile, die gleichzeitig wieder angelegt wird – der Konflikt zeigt sich erst beim INSERT) und Serialisierungsfehler.
  - Dann gilt: Ausnahme `EINST_BESETZT`, nichts geändert (keine Anfrage, kein Auftrag, kein Protokoll), gleiche `anfrage_id` noch einmal senden. Es gibt keinen Hänger.
  - **Die 3 s gelten je Sperrwartezeit** (`lock_timeout`), nicht für den ganzen Aufruf. Ein Aufruf mit mehreren Wartestellen kann insgesamt länger dauern.
  - **Empfehlung für Pakete:** Regeln in Schlüssel-Reihenfolge ändern.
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
- `EINST_BESETZT: …` (neu, 1409; ab 1413 für den ganzen Schreibweg): Regeln werden gerade anderweitig geändert – Sperre länger als 3 s, Verklemmung oder Konflikt beim Wiederanlegen. Nichts geändert; dieselbe Anfrage noch einmal senden.
- `EINST_EINGABE: …`: `anfrage_id` falsch, `aenderungen` leer oder über 64 Einträge, Eintrag ohne `wert` oder `revision` bzw. mit fremden Feldern, Schlüssel doppelt, `bestaetigt` kein Boolean.

## Protokoll (`schule.regel_protokoll`)
Der Trigger schreibt je Wertänderung eine Zeile. Inhalt:
- Serverzeit `am`;
- `art`: `seite` oder `aussen`;
- bei `seite`: `wer_tn` (Kennung: Lern-Login negativ, der gemeinsame App-Zugang positiv), `wer` (Rolle:Name), `anfrage_id`, `gruppe_nr` (= `regel_anfrage.nr`, alle Zeilen eines Aufrufs);
- bei `aussen`: `wer = 'aussen:<Datenbank-Nutzer>'`; `wer_tn`, `anfrage_id` und `gruppe_nr` leer;
- immer:
  - `schluessel`;
  - `alt` und `neu` als `{"w": wert}` (`null` = keine Zeile, d. h. angelegt bzw. gelöscht);
  - Revision vorher und nachher (leer außerhalb des Katalogs);
  - `wirkt_ab`, `bestaetigt`, `im_katalog`, `db_nutzer`.
- Eindeutig ist (Schlüssel, Anfrage, Art). Es enthält keine Zugangsschlüssel, nichts wird gelöscht.

## Was sich für die App ändert (1409)
- **`revision`** ist jetzt dauerhaft und steigt bei **jeder** Änderung, auch durch Pakete; sie sinkt nie. Die Seite schickt wie bisher die gelesene Revision; bei Abweichung kommt `EINST_STAND_VERALTET` mit `aktuell`.
- **`verlauf`** enthält Außenänderungen. Bei `art: aussen` ist `wer` z. B. `aussen:postgres`, `anfrage_id` und `gruppe_nr` sind `null`. Neu ist `neu_vorhanden` (`false` = Zeile gelöscht).
- **Neue Ausnahme `EINST_BESETZT`.** Die Seite soll „gleich noch einmal“ anbieten, mit derselben `anfrage_id`.
- Die übrigen Fehlercodes und Felder sind unverändert.
- **1413:** keine Änderung für die App. Die Zuordnung „seite“ ist nur fester geworden; `EINST_BESETZT` deckt mehr Fälle ab, mit demselben Code.

## Rücknahme der Seite
Die Seite ist fehlerhaft, der Trigger nicht.
1. Zuerst den **Edge-Einstieg** zurücknehmen: Edge 0.10.3 ohne die zwei Aktionen ausliefern. Danach kann niemand mehr über die Seite schreiben.
2. **Trigger, Verlauf, Revisionen und Werte bleiben.** Tabellen, Trigger und Protokoll bleiben stehen (kein DROP, kein DELETE). Der Trigger protokolliert weiter, auch Paket-Änderungen.
3. **Werte per Gegenbuchung:** jeden geänderten Wert auf seinen alten Wert zurücksetzen – über die Seite, solange sie da ist, sonst per Paket. Beides wird protokolliert, die Revision steigt weiter.

## Reparatur des Triggers (Notfall)
Der Fehler liegt im Trigger selbst, z. B. wenn er Regeländerungen abbricht. Dann genügt die Edge-Rücknahme **nicht**: Jedes Paket, das `schule.regel` schreibt, ist betroffen.
1. Edge-Einstieg zurück (wie oben). Sonst könnte die Seite während der Reparatur auf veraltete Revisionen hin schreiben.
2. Trigger **abschalten, nicht löschen:** `alter table schule.regel disable trigger regel_einst_revision;`. Danach schreiben Pakete wieder ungehindert, aber ohne Revision und ohne Verlauf.
3. Das EINST-S1-Paket lehnt diesen Zustand ab. Beim nächsten Lauf (auch Zweitlauf oder Probe) bricht es mit „Trigger regel_einst_revision … abgeschaltet“ ab.
4. **Verlangt ist dann ein Reparatur-Paket.** Es muss:
   - die berichtigte Triggerfunktion einspielen (neuer prosrc-md5 im Erzeuger);
   - den Trigger wieder einschalten;
   - für jeden Katalog-Schlüssel, dessen Wert vom letzten Protokollstand abweicht, eine `aussen`-Zeile nachtragen;
   - die Revision **aller** Katalog-Schlüssel um 1 erhöhen, damit keine vorher gelesene Revision mehr passt. Änderungen aus der abgeschalteten Zeit stehen sonst nicht im Verlauf.
5. Erst danach die Edge wieder ausliefern.

## Hinweise für Paketbauer
- **TRUNCATE ist für Regelpakete ausgeschlossen.** Es feuert keine Zeilen-Trigger und läge außerhalb des zeilenweisen Verlaufs.
- **Löschen und Wiederanlegen** von Regelzeilen wird protokolliert (Revision je Schritt +1). Umbenennen eines Schlüssels lehnt der Trigger ab.
- **Reihenfolge:** Regeln in Schlüssel-Reihenfolge ändern; das vermeidet Verklemmungen mit der Seite.
- **xmin-Zählung:** Jede Regeländerung schreibt zusätzlich in `schule.regel_katalog` und `schule.regel_protokoll` (bei Seitenänderungen auch in `regel_schreibauftrag` und `regel_anfrage`). Pakete, die schemaweit Zeilen über `xmin` zählen („hat sich in `schule` etwas geändert?“), müssen getrennt von Regeländerungen laufen.
- **Eingeschränkter Paketprüfer:** Ein Prüfer mit eigener Rolle, der alle Schultabellen liest, braucht Leserecht auf die vier neuen Tabellen. Sie haben ab Werk keine Rechte außer für den Eigentümer.

## Hinweis zu einzelnen Werten
- **`sterne_test_richtig`:** Der Wert gilt beim **Abschluss** eines Tests, also auch für Tests, die beim Ändern schon laufen.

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
  - Außenänderungen an `cockpit_lerntage`: zwei Außenwerte mit Lesen dazwischen → Auftrag abgelehnt; Rückkehr zum Ausgangswert → Revision steigt weiter; alles im Verlauf als `aussen`;
  - am Ende sind die Werte gleich und die Revisionen gestiegen (+2 je Schlüssel, `cockpit_lerntage` +5).
- `einst_s1_lesen.sql` (nur SELECT); zeigt auch die Zahl offener (unverbrauchter) Schreibaufträge (muss 0 sein) und Bedingung/Spalten des Triggers.
- **Gebunden** (prosrc-md5 laut Repo, live noch zu bestätigen): `schule.ist_lern`, `lern_ich`, `wer_tn`, `ist_leiter`, `sieht`, `ww_von`.

## An der echten Datenbank zu klären (Lese-Datei `einst_s1_lesen.sql`)
- **Geklärt (1409):** `schule.regel` hat `schluessel text not null` (Primärschlüssel), `wert jsonb not null`, `hinweis text`, keine Trigger, 64 Zeilen. Die Lese-Datei zeigt weiter Spalten, Trigger (`regel_trigger_fremd` muss 0 sein) und nach dem Einspielen `einst_trigger`.
- md5 der sechs Rechte-Funktionen (`gleich` = Repo-Stand). Weicht einer ab, trage ich den Live-Wert ein, nachdem ich die Abweichung geprüft habe.
- Zahl der Lern-Logins je Rolle und gebunden/ungebunden, und der Council-Zugänge mit `leiten`. Wer darf heute die Seite nutzen?
- Heutige Werte der 15 Stufe-1-Schlüssel. Fehlt einer, bricht das Paket ab.
- Katalog-Schlüssel, die in `schule.regel` fehlen, und Regeln, die nicht im Katalog stehen.
