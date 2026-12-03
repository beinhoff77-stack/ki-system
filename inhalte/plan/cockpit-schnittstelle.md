# Lehrer-Cockpit „Was wackelt“ (Nachbesprechung) – Server-Schnittstelle

Stand 03.12.2026, Fassung 10: Nacharbeit nach Gegenprüfung 1378 (Erstwert für jede neue Antwort; Zeilen ohne Erstwert zählen nie; leere Testzeilen sperren die Rücknahme nicht). Fassung 9: Nacharbeit nach Gegenprüfung 1374 (leere Testzeilen ausgelassen, Ereigniszeit, keine Sperre im Antwortweg, Erstwert nur beim echten INSERT, md5-Abfrage). Fassung 8: Nacharbeit nach Gegenprüfung 1372 (Kennzeichnung und Tagesbudget der Nachprüfungskarten, Erstwert, Tests erst nach Abschluss, Tipp ausgelassen, eine Aufgabenmenge, Sperre je Kind, JIT aus). Fassung 7: Schritt 2 gebaut (COCKPIT-S2); Nachprüfung ohne die Fehler-Aufgaben der Besprechung, jede Stufe zählt, 2 von 3 richtig = bestanden, „wieder da“ erst bei 2 falschen (Entscheidungen 3.12.). Davor Entscheidungen des Nutzers und Gegenprüfungen 1357, 1359, 1361. Vorlage ist der Entwurf 5j des Designers (Zweig `helfer-design-ww5`, `inhalte/design/wackelt/entwurf5/`), vom Nutzer bestätigt.

**Schritt 1 ist gebaut** (nicht eingespielt):
- Migration `supabase/migrations/20261220_cockpit_s1.sql` (= `tools/tests/aus/cockpit_s1_einspielen.sql`), Probe `cockpit_s1_probe.sql`, md5-Abfrage `cockpit_s1_md5_lesen.sql`
- Erzeuger `tools/tests/cockpit_s1_einspielen.py`, Test `tools/tests/cockpit_s1_test.py`
- Lese-Auswertung `tools/tests/aus/cockpit_auswertung_lesen.sql`: nur SELECT, läuft auch ohne eingespieltes Paket (siehe unten)
- Edge-Funktion 0.10.2 (zwei neue Aktionen), vorbereitet und nicht ausgeliefert

**Schritt 2 ist gebaut** (COCKPIT-S2, nicht eingespielt):
- Migration `supabase/migrations/20261222_cockpit_s2.sql` (= `tools/tests/aus/cockpit_s2_einspielen.sql`), Probe `cockpit_s2_probe.sql`, md5-Abfrage `cockpit_s2_md5_lesen.sql`
- Erzeuger `tools/tests/cockpit_s2_einspielen.py`, Test `tools/tests/cockpit_s2_test.py`
- Edge-Funktion 0.10.3 (drei neue Aktionen), vorbereitet und nicht ausgeliefert
- **Reihenfolge:** zuerst das Paket, dann Edge 0.10.3, dann die App.

## Änderungen gegenüber Fassung 1
- **Eingangsregel 2 (Quote) entfällt.** Feld `quote_letzte` und Grund `quote` gibt es nicht mehr.
- **Schwelle und Fenster sind einstellbare Serverregeln** in `schule.regel`, Standard 2 und 10, nicht mehr fest im Code. Der Grund heißt jetzt `fehler` (statt `drei_fehler`).
- **„Üblich“ = Median des Kindes selbst**, mit Rückfallstufe; neues Feld `ueblich_basis`.
- **Beobachten:**
  - verlangt `anfrage_id` (gleiche Anfrage noch einmal ändert nichts);
  - Zurückholen verlangt `beobachten_id` (beendet nie einen neueren Vermerk).
- **Neues Feld `kann`** je Etappe („Du kannst …“ aus `schule.etappe_text`).
- **Schritt 2:** Die Nachprüfung ist an Besprechung und Kartenausgabe gebunden. Festgelegt ist, welche Antwort einmalig zählt. Überfällige Nachprüfungen bleiben offen.

## Regeln (Entscheidungen des Nutzers)
- **Einheit ist die Etappe** (`einheit_id` + `lernziel`). Der Flug (Einheit, Titel des Themas) ist die Überschrift.
- **Fenster:** die letzten n Lerntage des Kindes (`schule.lerntag`, Mathematik), n = Regel `cockpit_lerntage`. Der Tag wird in der Zeitzone des Kindes gerechnet (`schule.lern_datum`).
- **Bearbeitung:** eine Bordkarte = eine Zeile.
  - Der 1. Anlauf und, falls vorhanden, der 2. Anlauf derselben Karte gehören zusammen; bei Tests zählt die Testantwort.
  - **Zuordnung des 2. Anlaufs** (Gegenprüfung 1359), in Paket und Lese-Auswertung gleich:
    - Ein 2. Anlauf (`anlauf = 2`) gehört genau zu dem **falschen 1. Anlauf mit zweiter Chance** (`anlauf = 1`, nicht richtig) derselben Aufgabe, auf den er als **nächster Versuch dieser Aufgabe** folgt, innerhalb von 30 Minuten.
    - Er wird nie einer richtigen Antwort zugeordnet und nie zwei 1. Anläufen.
    - **Festgeschriebene Wertung zählt** (Gegenprüfung 1361): Zugeordnet wird nur, wenn die Lernwertung den 1. Anlauf als `ersetzt` führt (`schule.versuch_wertung`, die zuerst `versuch.wertung_fest` liest).
      - Ist der 1. Anlauf schon endgültig `falsch` festgeschrieben, bleibt er ein Fehler. Das ist der Fall, wenn das Kind vorher eine andere Aufgabe beantwortet hat; ein späterer 2. Anlauf ist dann `neutral`.
      - Regulär ersetzte 1. Anläufe (2. Anlauf direkt danach richtig) bleiben `selbst_berichtigt`.
      - Getestet mit dem echten Wertungstrigger (I-3), in Paket und Lese-Auswertung.
    - Gegenbeispiel aus der Gegenprüfung (getestet): dieselbe Aufgabe zuerst richtig, 10 Minuten später neuer 1. Anlauf falsch, dessen 2. Anlauf falsch. Das ist **ein** Fehler, nicht zwei.
    - Ein 2. Anlauf ohne passenden 1. Anlauf (nur bei Datenfehlern möglich) wird nicht gezählt.
  - Die Lernphase zählt mit, also auch Antworten vor der Landung.
  - Es zählen die Vorräte `uebung`, `test`, `korrektur` und `sicherung`, auch Heft-Aufgaben.
  - **Nicht gezählt** werden Knobel-Aufgaben (Vorrat `bonus` oder Typ `knobel`) und Expeditionen (Vorrat `expedition`).
- **Fehler:**
  - Es zählt nur, was endgültig falsch ist (`schule.fehler_endgueltig_am`; der 2. Anlauf entscheidet).
  - **Zahlendreher** (dieselben Ziffern, mindestens zwei, andere Reihenfolge) zählen nicht und erscheinen nicht.
  - **Selbst berichtigt** (1. Anlauf falsch, 2. richtig):
    - Steht in der Fehlerliste mit `selbst_berichtigt: true`; `antwort` ist dann die erste, falsche Antwort.
    - Zählt nicht für den Eingang und nicht in „falsch“ der Etappen- und Stufenzahlen. Je Etappe gibt es `selbst_berichtigt` als Zahl.
    - Eine Etappe mit nur solchen Fehlern steht unten (`nur_selbst_berichtigt`). Getestet.
  - **Doppelt** zählen nur Flugtest und Nachtragstest (Testsitzung `art = 'blocktest'`); Korrektur und Nachtest zählen einfach.
- **Eingang „Zu besprechen“** (oben). Eine Bedingung reicht:
  1. `fehler`: gewichtete Fehler im Fenster ≥ Regel `cockpit_fehler` (Standard **2**);
  2. `gleiche_aufgabe`: dieselbe Aufgabe an zwei verschiedenen Tagen im Fenster falsch.
- **Unter Beobachtung** (unten) steht alles andere mit Fehlern:
  - `einzelne_fehler`;
  - `nur_selbst_berichtigt`;
  - `beobachtet`: kommt bei **jedem** neuen Fehler wieder nach oben (`neu_nach_beobachten`);
  - in Schritt 2 außerdem `besprochen`.
- **Zahlen:**
  - je Flug: alle Etappen des Katalogs, oben, unten, ohne Fehler, falsch/bearbeitet über den ganzen Flug im Fenster, je Stufe 1–3, Schnitt ohne diesen Flug;
  - je Etappe: falsch/bearbeitet gesamt und je Stufe.
  - Stufe ohne Angabe gilt als 2; Werte außerhalb 1–3 werden auf 1 bzw. 3 gesetzt.
- **Dauer** = erster Anlauf bzw. Testantwort (`dauer_ms`). Unterbrochene Messungen werden nicht gewertet.
- **„Üblich“** = Median der ungestörten Messungen **des Kindes** (alle Zeiten, 1. Anlauf/Testantwort, ohne Knobel und Expedition):
  1. dieselbe Etappe und Stufe, ab 5 Messungen (`ueblich_basis: 'etappe'`);
  2. sonst dieselbe Stufe über alle Etappen des Flugs, ab 5 Messungen (`'flug'`);
  3. sonst keine Angabe und keine Ampel.
- **Ampel:** bis 1,3 × üblich `gruen`, bis 2 × `gelb`, darüber `rot`.

### Einstellbare Regeln (`schule.regel`, gelesen über `schule.wd_regel`)
| Schlüssel | Standard | erlaubt | Rücknahmewert | Wirkung |
|---|---|---|---|---|
| `cockpit_fehler` | 2 | 1–10 | 3 (erste Festlegung) | Eingang ab so vielen gewichteten Fehlern |
| `cockpit_lerntage` | 10 | 3–60 | 10 | Fenster = letzte n Lerntage |

- **Anlegen:** Das Paket legt die Regeln nur an, wenn sie fehlen. Vorhandene Werte bleiben; ein ungültiger vorhandener Wert führt zum Abbruch.
- **Ändern** ohne Code: `update schule.regel set wert = '3' where schluessel = 'cockpit_fehler';` (Werkstatt-Weg wie bei den WD-Regeln).
- Die Antwort nennt die geltenden Werte unter `regeln`.

## Datenmodell
**Schritt 1:**
```
schule.cockpit_beobachten (id identity pk, lernender_id, einheit_id, lernziel, am, von, zurueck_am, zurueck_von, anfrage_id not null, zurueck_anfrage_id)
  unique (lernender_id, einheit_id, lernziel) where zurueck_am is null   -- je Kind und Etappe höchstens ein gültiger Vermerk
  unique (lernender_id, anfrage_id)                                       -- Gegenprüfung 1357: Anfrage-ID je Kind einmalig
```
- Ohne Fremdschlüssel, wie `schule.fehler_erledigt`; RLS an, keine Rechte für anon/authenticated.
- Es wird nichts gelöscht: Zurückholen und Ersetzen setzen `zurueck_am`.

**Schritt 2 (gebaut):**
```
schule.cockpit_besprechung        (id, lernender_id, angelegt_am, von, abgelegt_am)
                                   unique (lernender_id) where abgelegt_am is null          -- höchstens eine offene je Kind
schule.cockpit_besprechung_etappe (id, besprechung_id, lernender_id, einheit_id, lernziel, hinzugefuegt_am, hinzugefuegt_von, entfernt_am,
                                   stufe (Fehlerstufe), neue_aufgabe_id, neue_gesehen_am, fehler_aufgaben bigint[], besprochen_am, besprochen_von, zurueck_am)
                                   unique (besprechung_id, einheit_id, lernziel) where entfernt_am is null
schule.cockpit_anfrage            (lernender_id, anfrage_id, aktion, daten_md5, antwort, am)   pk (lernender_id, anfrage_id)   -- Idempotenz
schule.cockpit_np_ausgabe         (id, lernender_id, einheit_id, lernziel, aufgabe_id, misch_ausgabe_id, tag, am)   -- Fassung 8: ausgegebene Nachprüfungskarten
schule.cockpit_np_erstwert        (versuch_id pk, lernender_id, aufgabe_id, richtig, hilfe, anlauf, am, testsitzung_id, erfasst_am) -- Fassung 8: Erstwert
                                  -- Fassung 9: am = Ereigniszeit (clock_timestamp beim Eintragen), zeile_am = versuch.am, leer = Server-Zeile unbeantworteter Testaufgabe
Trigger cockpit_versuch_erstwert  AFTER INSERT ON schule.versuch FOR EACH ROW -> schule.cockpit_versuch_erstwert()   -- Fassung 9: Erstwert, keine Sperre
```
- Das **Ergebnis** der Nachprüfung wird weiter bei jedem Lesen gerechnet (`schule.cockpit_nachpruefung`), aber aus festen Werten:
  - aus dem **Erstwert** jeder Antwort (`cockpit_np_erstwert`, beim Eintragen festgehalten);
  - Testantworten erst nach Abschluss der Sitzung (siehe Nachprüfung).
  - Eine `versuch_id` zählt nie doppelt; spätere Änderungen einer Antwortzeile ändern die Wertung nicht.
- **Trigger** (der einzige, Fassung 9 nach Gegenprüfung 1374): `cockpit_versuch_erstwert` **nach** dem Eintragen einer Antwort, nur bei Kindern mit Etappen im Cockpit.
  - Er legt den Erstwert mit der Ereigniszeit ab – seit Fassung 10 für **jede** neue Antwort, nicht nur bei Kindern mit Etappen im Cockpit (wenige Dutzend Zeilen am Tag).
  - Er feuert nur beim echten INSERT: Ein UPSERT, der eine vorhandene Zeile ändert, löst ihn nicht aus, es entsteht also kein Erstwert ohne Versuch.
  - Er **nimmt keine Sperre** und ändert nichts an der Antwort. Er läuft als `security definer`.
  - Der Trigger `cockpit_versuch_vorher` aus Fassung 8 entfällt; ist er vorhanden, bricht das Paket ab.
- Ohne Fremdschlüssel auf bestehende Tabellen; RLS an. Es wird nichts gelöscht: Entfernen, Zurücknehmen und Ablegen setzen nur Zeitpunkte.
- **Vier neue Regeln** in `schule.regel`: `cockpit_nachpruefung_anzahl` 3 (1–10, höchstens so viele gezählte Antworten), `cockpit_nachpruefung_richtig` 2 (1–10, so viele richtige = bestanden; wird auf `anzahl` begrenzt), `cockpit_nachpruefung_lerntage` 10 (3–60), `cockpit_nachpruefung_je_lerntag` 3 (1–10).

## Aktionen (nur Eltern/Lehrer)
**Rechte** wie bei „Was wackelt“ (WW-S2):
- `schule.wer_tn` → „Nicht angemeldet“;
- `schule.ist_leiter` → sonst „Nur Eltern/Lehrer“;
- `schule.zugriff` → „Kein Zugriff auf diesen Lernenden“;
- Kind aktiv → sonst „Kind nicht gefunden“.

Die api-Funktionen sind `security definer`, Ausführrecht hat nur `council_mcp`. Die Edge-Funktion 0.10.2 kennt die neuen Aktionen.

### Schritt 1
`schule_cockpit_lesen {lernender_id}` (erfundene Daten):
```json
{"ok": true, "stand": 1, "lernender_id": 3, "heute": "2026-12-02", "fenster": {"lerntage": 10, "von": "2026-11-20"},
 "regeln": {"fehler": 2, "lerntage": 10, "flugtest_gewicht": 2, "ampel": {"gelb_ab": 1.3, "rot_ab": 2.0}, "ueblich_ab_messungen": 5, "ueblich_basis": ["etappe", "flug"]},
 "zahlen": {"oben": 3, "unten": 2}, "gesamt": {"falsch": 8, "bearbeitet": 12},
 "fluege": [
  {"einheit_id": 10, "thema_id": 1, "titel": "Brüche", "etappen_gesamt": 5, "etappen_oben": 3, "etappen_unten": 1, "etappen_ohne_fehler": 1,
   "falsch": 8, "bearbeitet": 11, "schnitt_ohne_flug": {"falsch": 0, "bearbeitet": 1},
   "stufen": {"1": {"falsch": 1, "bearbeitet": 3}, "2": {"falsch": 5, "bearbeitet": 6}, "3": {"falsch": 2, "bearbeitet": 2}},
   "etappen": [
    {"lernziel": "A", "titel": "Etappe A", "kann": "Du kannst …", "bereich": "oben", "zustand": "zu_besprechen", "gruende": ["fehler"],
     "falsch": 3, "gewicht": 3, "bearbeitet": 4, "selbst_berichtigt": 0,
     "stufen": {"1": {"falsch": 0, "bearbeitet": 1}, "2": {"falsch": 2, "bearbeitet": 2}, "3": {"falsch": 1, "bearbeitet": 1}},
     "fehler": [{"versuch_id": 901, "am": "…", "tag": "2026-12-01", "stufe": 2, "gewicht": 1,
                 "aufgabe": {"id": 102, "antworttyp": "zahl", "frage": {"text": "…"}, "loesung": {"wert": 12}, "loesungsweg": "…"},
                 "antwort": {"wert": "5"}, "dauer_ms": 25000, "ueblich_ms": 10000, "ueblich_basis": "etappe", "ampel": "rot"}]},
    {"lernziel": "P", "bereich": "unten", "zustand": "nur_selbst_berichtigt", "falsch": 0, "selbst_berichtigt": 1,
     "fehler": [{"selbst_berichtigt": true, "antwort": {"wert": "5"}, "…": "…"}]},
    {"lernziel": "B", "bereich": "unten", "zustand": "beobachtet", "beobachtet": {"id": 7, "am": "…", "von": "eltern:App"}, "…": "…"}]}]}
```
- `zustand` ist einer von: `zu_besprechen`, `neu_nach_beobachten`, `beobachtet`, `einzelne_fehler`, `nur_selbst_berichtigt`.
- Fehler-Einträge enthalten `test`, `gewicht`, `selbst_berichtigt`, `erst_antwort`, `dauer_unterbrochen`. Felder ohne Wert fehlen.
- Etappen ohne Fehler erscheinen nicht, nur ihre Zahl. Ausnahme: aktiv beobachtete Etappen.

`schule_cockpit_beobachten {lernender_id, einheit_id, lernziel, anfrage_id, zurueck?, beobachten_id?}`:
- **`anfrage_id` (Pflicht):** 8–100 Zeichen, von der Seite je Klick einmal erzeugt (z. B. UUID).
  - Dieselbe `anfrage_id` noch einmal (Netz-Wiederholung, Doppelklick) → `{"geaendert": false, "wiederholt": true, "beobachten_id": …, "am": …, "aktiv": …}`, nichts geändert.
  - Dieselbe `anfrage_id` für eine andere Anfrage → Fehler „anfrage_id schon für eine andere Anfrage verwendet“.
- **Beobachten** (neue `anfrage_id`): `{"geaendert": true, "beobachten_id": 7, "am": "…", "ersetzt_id": 5}`. Ein vorhandener Vermerk wird ersetzt; der neue Zeitpunkt gilt.
- **Zurückholen** (`zurueck: true`, **`beobachten_id` Pflicht** = der Vermerk, den die Seite anzeigt):
  - passt → `{"geaendert": true, "beobachten_id": 7}`;
  - inzwischen gibt es einen neueren Vermerk → `{"geaendert": false, "grund": "neuerer Vermerk", "beobachten_id": <neuer>, "am": …}`, der neuere bleibt;
  - kein Vermerk → `{"geaendert": false, "grund": "nicht beobachtet"}`.
- Alle Anfragen für dasselbe Kind laufen nacheinander (Sperre je Kind).
- **Fehlermeldungen:** „anfrage_id: 8–100 Zeichen …“, „beobachten_id nötig …“, „beobachten_id: Zahl“, „einheit_id: Zahl“, „Etappe nicht gefunden“, „zurueck: true oder false“.

### Lese-Auswertung `tools/tests/aus/cockpit_auswertung_lesen.sql`
- Reine SELECT-Abfrage: keine Funktion, kein Paket nötig, ohne „Beobachten“.
- Je aktivem Kind vier JSON-Zeilen, nur `lernender_id`, keine Aufgabentexte und keine Antworten:
  - `oben`: Etappen nach der Hauptregel (Schwelle 2, 10 Lerntage), je Etappe:
    - Flug und Etappe (Titel wie in der App, dazu `kann`);
    - Grund;
    - Fehler gewichtet und ungewichtet;
    - Antworten;
    - je Stufe `[falsch, bearbeitet]`.
  - `knapp`: genau 1 gewichteter Fehler, nicht oben.
  - `varianten`: `haupt`, `schwelle_3`, `fenster_20`, `selbst_mit`, `fenster_20_selbst_mit`.
  - `wegfall`: `zahlendreher`, `knobel`, `selbst_berichtigt`, `expedition` im Fenster.
- Im Nachbau-Test stimmt `oben` mit `schule_cockpit_lesen` überein.

### Schritt 2 (gebaut, COCKPIT-S2)
Alle drei Aktionen gibt es nur für Eltern/Lehrer (Rechte wie Schritt 1). Die schreibenden Aktionen verlangen `anfrage_id` (8–100 Zeichen):
- dieselbe Anfrage noch einmal → dieselbe Antwort mit `wiederholt: true`, nichts geändert;
- dieselbe ID mit anderen Daten → Fehler „anfrage_id schon für eine andere Anfrage verwendet“;
- Anfragen für dasselbe Kind laufen nacheinander (Sperre je Kind).

| Aktion | Eingabe | Antwort / Wirkung |
|---|---|---|
| `schule_cockpit_besprechung_etappe` | `{lernender_id, anfrage_id, einheit_id, lernziel, entfernen?}` | Nimmt die ganze Etappe in die offene Besprechung auf; gibt es keine, wird eine angelegt. Das geht auch aus „Unter Beobachtung“. Dabei werden Fehlerstufe und Neue Aufgabe bestimmt. `{ok, stand: 2, geaendert, besprechung_id, etappe_id}`; schon drin → `geaendert: false`. `entfernen: true` nur, solange die Etappe nicht besprochen ist. |
| `schule_cockpit_besprochen` | `{lernender_id, anfrage_id, besprechung_id, einheit_id, lernziel, zurueck?}` | Vermerk „besprochen“: alle bisherigen Fehler der Etappe sind erledigt, die Nachprüfung läuft. Sind alle Etappen besprochen → abgelegt. `{geaendert, besprochen_am, abgelegt}`. `zurueck: true` siehe unten. |
| `schule_cockpit_besprechung_lesen` | `{lernender_id, besprechung_id?}` | Ohne id die offene (oder `besprechung: null`), mit id eine frühere (nur lesen). Dazu `fruehere`: Liste der abgelegten, je mit Etappen und besprochenen. |

**Besprechung lesen, je Etappe:**
- `einheit_id`, `lernziel`, `flug`, `titel`, `kann`, `stufe`;
- `erklaerung` `{einheit_id, lernziel}`: Die App öffnet damit die Erklärkarte der Etappe;
- `besprochen_am`, `zuruecknehmbar`, `nachpruefung` (wenn besprochen);
- `fehler_aufgaben`: dieselben Aufgaben **ohne Antwort des Kindes**, mit `frage`, `antworten`, `loesung` (`loesung_sicht`), `loesungsweg` zum Aufklappen, `regel` (RB-S), `stufe`, `falsch`, `selbst_berichtigt` und `zuletzt`. Gezeigt werden die Fehler seit dem letzten früheren „Besprochen“ dieser Etappe;
- `neue_aufgabe`:
  - gleiche Etappe, Übung, Stufe ≥ Fehlerstufe, keine der Fehler-Aufgaben;
  - vom Kind noch nie beantwortet; gibt es keine solche, die am längsten nicht gesehene mit `schon_gesehen_am`;
  - gespeichert wird nur, welche es war.

**Zurücknehmen** (`zurueck: true`) ist nur erlaubt, wenn beides gilt:
- die Besprechung ist die **zuletzt angelegte** des Kindes (sonst Fehler „Zurücknehmen nur in der zuletzt angelegten Besprechung“);
- das Kind hat in der Etappe **seither nichts beantwortet** (sonst „Nachprüfung läuft schon …“).

Dann wird der Vermerk leer und eine dadurch abgelegte Besprechung ist wieder offen. Die App hält „Wieder öffnen“ bis zum Verlassen der Seite.

**`schule_cockpit_lesen` (stand 2), neu:**
- Oben `besprechung` = `{offen: {id, angelegt_am, etappen, besprochen} | null, fruehere: n}`.
- Neue Zustände:
  - **`in_besprechung`**: Die Etappe liegt in der offenen Besprechung, noch nicht besprochen. `bereich` bleibt wie vorher, ohne Fehler `unten`; `besprechung` = `{id, zustand_vorher}`.
  - **`besprochen`**: unten, Nachprüfung läuft, noch keine Antwort gezählt.
  - **`nachpruefung`**: unten, mindestens eine Antwort gezählt, Ergebnis steht noch nicht fest (z. B. 1 richtig, oder 1 falsch, oder 1 richtig + 1 falsch).
  - **`nachpruefung_ueberfaellig`**: unten. Seit dem Besprechungstag sind mehr als `cockpit_nachpruefung_lerntage` Lerntage vergangen und das Ergebnis steht noch nicht fest. Die Nachprüfung bleibt offen, die Karten kommen weiter.
  - **`wieder_da`**: oben. Die Nachprüfung ist **nicht bestanden** (2 von 3 falsch). Nie nach einem einzelnen Fehler: Solange die Nachprüfung läuft, holt auch ein neuer endgültiger Übungsfehler in der Etappe sie **nicht** nach oben (sie bleibt unten, der Fehler steht in den Zahlen der Etappe).
  - **Bestanden** (2 von 3 richtig): Die Etappe wird nicht mehr gezeigt. Der Verlauf bleibt in den Tabellen und in „Besprechung lesen“. Für **spätere** Fehler (nach der entscheidenden Antwort, `entschieden_am`) gilt wieder die normale Eingangsregel von Schritt 1 (`zu_besprechen`, `einzelne_fehler` …); Fehler während der Nachprüfung zählen dafür nicht mehr.
  - Den früheren Zustand `nachpruefung_nicht_bestanden` (unten) gibt es nicht mehr; er geht in `wieder_da` auf.
- `verlauf` je Etappe mit Besprechung: `{besprochen_anzahl, besprochen_am, besprechung_id, nachpruefung}`.
- Nach „Besprochen“ zählen in der Etappe nur Bearbeitungen **nach** dem Vermerk (die Fehler davor sind erledigt), nach bestandener Nachprüfung nur die nach `entschieden_am`. Die Flug- und Stufenzahlen bleiben die ganze Fenster-Statistik.
- **Vorrang:** Ist ein Beobachten-Vermerk jünger als „Besprochen“, gilt die Regel von Schritt 1 (Beobachten).

**Nachprüfung** (`nachpruefung` = `{soll, richtig_noetig, falsch_grenze, gezaehlt, richtig, falsch, status offen|bestanden|nicht_bestanden, entschieden_am, fehlerstufe, ueberfaellig, frist_lerntage, lerntage_seit, heute, mit_tipp_ausgelassen, aufgaben_verfuegbar, zu_wenige_aufgaben, antworten[{versuch_id, aufgabe_id, tag, richtig, test}]}`)
- **Eine Aufgabenmenge** (Fassung 8): `schule.cockpit_np_aufgabe(aufgabe, ohne)` umfasst Aufgaben, die freigegeben und zählend sind (`zaehlt` nicht „nein“), aus Übung, Test, Korrektur oder Sicherung, keine Knobelaufgabe, nicht in `ohne` (Fehler-Aufgaben, Neue Aufgabe). Wertung, `aufgaben_verfuegbar` und Kartenauswahl verwenden dieselbe Menge; die Auswahl verlangt zusätzlich Übung und Stufe 2/3.
- **Erstwert** (Fassung 8): gewertet wird der Wert beim Eintragen der Antwort (richtig, Tipp, Anlauf, Zeit), nicht der heutige Stand der Zeile.
- **Leere Testzeilen** (Fassung 9): Server-Zeilen für unbeantwortete Testaufgaben (`client_id` „srv:leer…“ oder Testantwort ohne `antwort`) werden ausgelassen – weder gezählt noch falsch noch „heute“.
- **Nur Antworten mit Erstwert** (Fassung 10, Gegenprüfung 1378): Zeilen ohne Erstwert sind vor dem Einspielen entstanden. Sie zählen für keine Nachprüfung und gelten nicht als „seither geantwortet“.
  - Das ist sicher, weil es vor dem Einspielen kein „Besprochen“ gab. Eine Antwort nach einem „Besprochen“ ist immer nach dem Einspielen eingetragen worden und hat deshalb einen Erstwert.
  - Wird eine alte Zeile später geändert (Test-UPSERT im Konfliktzweig, auch in einer vor dem Einspielen begonnenen Sitzung), entsteht kein Erstwert. Ihr geänderter Zeitstempel `am` wird nie herangezogen.
  - Eine Testantwort, die vor der ersten Etappe des Kindes eingetragen und nach „Besprochen“ korrigiert wurde, behält den Erstwert von damals. Sie zählt nicht, weil ihre Ereigniszeit vor „Besprochen“ liegt.
- **Rücknahmeprüfung** (Fassung 10): Eine gemeinsame Funktion `schule.cockpit_np_seither(kind, einheit, lernziel, seit)` prüft auf derselben Grundlage wie die Nachprüfung, ob seither geantwortet wurde: nur Erstwerte, Ereigniszeit, keine leeren Server-Testzeilen.
  - Eine echte Antwort mit Tipp sperrt die Rücknahme weiterhin, auch wenn sie in der Nachprüfung ausgelassen wird.
  - `zuruecknehmbar` in „Besprechung lesen“ nutzt dieselbe Funktion.
- **Ereigniszeit** (Fassung 9): Reihenfolge, Zählung „nach Besprochen“ und Rücknahmeprüfung verwenden die Ereigniszeit des Erstwerts. Das ist `clock_timestamp()` beim Eintragen, nicht `versuch.am` (= Beginn der Transaktion). Eine Antwort, deren Transaktion vor „Besprochen“ begann, die aber erst danach eingetragen wurde, zählt.
- **Testantworten** (Fassung 8): Sie zählen erst, wenn die Testsitzung abgeschlossen ist. Zeitpunkt, Reihenfolge und Lerntag ist dann der Abschluss der Sitzung. Laufende Tests zählen nicht. Weil Antworten in der Reihenfolge gezählt werden, in der sie endgültig werden, kann ein Ergebnis nachträglich nicht kippen.
- **Mit Tipp** (Fassung 8, entschieden): Eine Antwort mit Tipp wird ausgelassen; sie zählt weder richtig noch falsch und belegt weder Lerntag noch Aufgabe. `mit_tipp_ausgelassen` nennt die Zahl.
- **Nur andere Aufgaben** (Entscheidung des Nutzers 2.12.): Gezählt und als Nachprüfungskarte gewählt werden nur Aufgaben der Etappe, die **weder Fehler-Aufgabe dieser Besprechung noch die Neue Aufgabe** sind.
  - Die Fehler-Aufgaben werden beim „Besprochen“ festgehalten (`fehler_aufgaben`); Zurücknehmen leert sie.
- **Was gezählt wird:** nach „Besprochen“, in zeitlicher Reihenfolge, Erstantworten auf solche Aufgaben **jeder Stufe** (Entscheidung 3.12.: auch leichtere als der Fehler; Übung, Test, Korrektur, Sicherung; nicht Knobel). `fehlerstufe` bleibt gespeichert und steht in der Antwort, ist aber keine Schwelle mehr.
  - **Je Lerntag höchstens eine, jede Aufgabe höchstens einmal**, höchstens `cockpit_nachpruefung_anzahl` (3).
- **Ergebnis** (Entscheidung 3.12.) – die Nachprüfung **endet, sobald das Ergebnis feststeht**; spätere Antworten werden nicht mehr gezählt:
  - `cockpit_nachpruefung_richtig` (2) richtige → **bestanden** (bei 2 richtigen nacheinander schon nach der 2. Antwort);
  - so viele falsche, dass 2 richtige nicht mehr erreichbar sind (`falsch_grenze` = anzahl − richtig + 1 = **2**) → **nicht bestanden** → `wieder_da` (bei 2 falschen nacheinander schon nach der 2. Antwort);
  - 1 richtig + 1 falsch → die 3. Antwort entscheidet.
  - Gewählt, weil so nie mehr verlangt wird, als für das Ergebnis nötig ist, und das Ergebnis nicht von Antworten abhängt, die danach kommen. Ein einzelner Fehler entscheidet nie.
  - Erstantwort heißt: 1. Anlauf, eine Antwort ohne zweite Chance oder eine Testantwort; nie der 2. Anlauf.
  - Es zählt gleich über welchen Weg: Nachprüfungskarte, normale Bordkarte, Check-in-Wiederholung, Mischkarte oder Flugtest.
- **Zu wenige andere Aufgaben:** Bleiben weniger noch nicht gezählte andere Aufgaben, als für „bestanden“ noch richtige Antworten fehlen (`aufgaben_verfuegbar` − `gezaehlt` < `richtig_noetig` − `richtig`), kann sie nicht mehr bestanden werden. Da jetzt jede Stufe zählt, ist das seltener.
  - Vorsichtige Variante (gebaut): Sie bleibt `offen` (später `ueberfaellig`) mit `zu_wenige_aufgaben: true`, nie stillschweigend bestanden.
  - Rückfallregel als Vorschlag siehe offene Fragen.
- **Einmaligkeit:**
  - Eine Antwort (`versuch_id`) zählt höchstens einmal und immer nur für diese Etappe.
  - Eine erneute Zustellung derselben Karte erzeugt keine zweite Erstantwort am selben Lerntag, die zählt.
  - Ist eine Flugtest-Frage zugleich eine Wiederholung, ist es eine Antwort.
- **Richtig/falsch** nur bei Antworten ohne Tipp (mit Tipp: ausgelassen, siehe oben).

**Nachprüfungskarten** (Anschluss an die Mischkarten; Abweichung vom Auftrag mit Zustimmung der Werkstatt)
- `schule.mischkarten_waehlen` bleibt **unverändert** (WD-6, md5 1691aea3…, Voraussetzung des Pakets).
- `schule.mischkarten` stellt die Nachprüfungskarten beim Auffüllen voran (`schule.cockpit_np_karten`), aber nur, wenn das Kind besprochene Etappen hat. In der Antwort tragen sie `nachpruefung: true`. Die Reihenfolge (`rang`) ist: Nachprüfung, dann fällig, dann wie bisher. `faellig` bleibt die echte Fälligkeit.
- **Auswahl:**
  - je offener Nachprüfung (Ergebnis steht noch nicht fest, auch überfällig; ein einzelner neuer Fehler beendet sie nicht) **eine** Karte;
  - nur gelandete Etappen (Mischkarten-Regel);
  - nicht, wenn die Etappe heute schon dran war oder schon eine offene Mischkarte hat;
  - Aufgabe: Übung, freigegeben, zählend, als Mischkarte zulässig (Stufe 2/3 – Stufe 1 kommt nie als Mischkarte, zählt aber über Bordkarte/Check-in), keine Fehler-Aufgabe der Besprechung, nicht die Neue Aufgabe, nicht schon gezählt.
  - Reihenfolge der Auswahl (keine Zählregel): Stufe ≥ Fehlerstufe zuerst, dann ungesehene, dann die niedrigere Stufe; die älteste Besprechung zuerst. Gibt es keine solche Aufgabe, kommt keine Karte.
- **Tagesbudget** (Fassung 8): höchstens `cockpit_nachpruefung_je_lerntag` (3) Etappen je Kind und Lerntag. Gezählt werden
  - jede heute ausgegebene Nachprüfungskarte aus `cockpit_np_ausgabe`, auch wenn sie verfallen ist, eingelöst wurde oder aus einem anderen Flug stammt;
  - und jede Etappe mit einer heute gezählten Nachprüfungsantwort, auch wenn ihre Nachprüfung heute abgeschlossen wurde.
  - Je Etappe und Lerntag gibt es höchstens eine Karte: keine, wenn die Etappe heute im Budget steht, heute schon dran war oder eine gültige offene Mischkarte hat.
  - Das Budget hält damit über Flugwechsel und Abschlüsse hinweg.
- **Kennzeichnung** (Fassung 8): `mischkarten` schreibt jede neu ausgegebene Nachprüfungskarte mit ihrer `misch_ausgabe` ins Log.
  - `nachpruefung: true` und den Vorrang bekommt **nur** eine Karte, deren Aufgabe genau so ausgegeben wurde und deren Nachprüfung noch offen ist.
  - Andere Karten derselben Etappe – etwa eine schon offene normale Karte (die Neue Aufgabe) oder eine Fehler-Bordkarte – bleiben normale Mischkarten.
- **Stau-Takt:**
  - Nachprüfungskarten belegen normale Mischkarten-Plätze. Takt, Stau und die Zahl der Mischkarten bleiben unverändert (`misch_takt` wird nicht angefasst).
  - Karten, die heute schon ausgegeben und noch offen sind, bleiben stehen; Nachprüfungskarten kommen bei der nächsten Auffüllung.
- **Überfällig:** Die Nachprüfung bleibt offen, und die Karte kommt an jedem folgenden Lerntag weiter, solange ein Platz frei ist. Kein Eingriff in den Check-in.
- **Etappe nicht gelandet** (Fehler in der Lernphase): Es gibt keine Nachprüfungskarte. Gezählt werden trotzdem die normalen Bordkarten der Etappe, also die Erstantworten.
- **Ohne besprochene Etappe läuft `mischkarten` Schritt für Schritt wie bisher.** Paket und Probe vergleichen je aktivem Kind die Ausgabe vorher und nachher bei gleichem Zufallsstart, in Untertransaktionen; bei Abweichung bricht das Paket ab. Der Test tut das in 12 zufälligen Lagen.

**Offene Mischkarte und Nachprüfungskarte (Nachtrag 03.12., nach Live-Diagnose: Testkind 6 von 6 Etappen blockiert)**
- **Regel:** Hat eine Etappe eine offene Mischkarte, kommt für sie heute keine Nachprüfungskarte. Grund: höchstens eine Karte je Etappe und Lerntag, wie bei allen Mischkarten.
  - Die offene Karte wird ohnehin wieder ausgegeben, bis sie eingelöst wird oder verfällt.
  - Beantwortet das Kind sie, zählt die Antwort selbst als Nachprüfung, sofern es keine Fehler-Aufgabe der Besprechung und nicht die Neue Aufgabe ist.
- **Zu streng war (bis Probe 2b25775e):** `cockpit_np_karten` zählte jede Ausgabe mit `verfallen_am is null` als offen, auch alte und solche aus einem anderen Flug.
  - `mischkarten` markiert sie erst beim nächsten Abruf als verfallen, nämlich bei anderem Flug oder älter als 24 Stunden.
  - Im normalen Ablauf läuft dieser Schritt vor der Kartenauswahl. Bei einem Kind (oder Testkind), das länger keine Mischkarten abgerufen hat, blockieren solche Reste aber jeden Einzelaufruf. So sah die Diagnose 0 von 6.
  - Die Tageshöchstzahl war bei der Diagnose nicht der Grund: Sie zählt nur offene Karten in Etappen mit offener Nachprüfung, und live gab es keine.
- **Gebaut (Variante, gekennzeichnet „Nachtrag 03.12.“):** Als offen gilt nur eine **gültige** Ausgabe nach der Verfallsregel von `mischkarten`: dieser Flug (`misch_ausgabe.einheit_id` = aktueller Flug) und jünger als 24 Stunden. Dasselbe gilt für die Tageshöchstzahl.
  - Damit löst sich der Zustand **immer von selbst**: spätestens nach 24 Stunden, beim Flugwechsel oder wenn die Karte beantwortet ist.
  - Nach einer Besprechung kann eine Nachprüfungskarte also höchstens einen Tag lang durch eine schon ausgegebene Karte derselben Etappe verzögert werden.
  - Ein Dauerzustand ist nicht möglich.
- **Probe:** Sie sucht eine gelandete Etappe des Testkinds (Testkind über `ist_test`, nicht fest verdrahtet), die heute nicht dran war und eine mögliche Nachprüfungskarte hat.
  - Offene Mischkarten des Testkinds in dieser Etappe schließt sie in ihrer Untertransaktion ab (`verfallen_am`) und meldet deren Zahl.
  - Danach muss genau eine Nachprüfungskarte dieser Etappe kommen; sonst `CK_FALSCH`.
  - Endkontrolle: Die Mischkarten-Ausgaben des Testkinds sind nach dem Zurückrollen unverändert.
  - Nur wenn keine Etappe die Bedingungen erfüllt, meldet sie „NICHT vollständig (… Kartenprüfung übersprungen)“.
- **Diagnose** `tools/tests/aus/cockpit_s2_diagnose_lesen.sql` (ein SELECT, ein JSON, braucht nur S1):
  - je gelandeter Etappe die Gründe: `nicht_geprueft`, `heute_dran`, `offene_mischkarte_aktuell`, `offene_mischkarte_veraltet`, `keine_uebung_stufe_2_3`, `nicht_zaehlend`, `keine_kandidaten`, `tageshoechstzahl` (obere Schätzung);
  - Kandidaten und Aufgaben nur als Anzahl;
  - Gesamtzahlen vorher und nachher sowie die Etappe, die die Probe wählt.

## Was ersetzt wird, was bleibt (Nutzerentscheidung: neu beginnen)
- **Bleibt unverändert** in der Datenbank: `schule_wackelt_analyse`, `schule_fehler_abhaken` mit `schule.fehler_erledigt` (WW-S2/S3) sowie `schule_wackelt_lesen`, `schule_wackelt_setzen` mit `schule.wackelt_status` (LW-S).
- Die neue Seite nutzt nur die Cockpit-Aktionen.
- **Abhak-Markierungen und wackelt-Status werden nicht übernommen;** das Cockpit beginnt neu. Die alten Aktionen können später aus der Edge-Liste genommen werden, wenn die neue Seite live ist.

## Berührt die Lernlogik nicht
- Schritt 1 liest `versuch`, `aufgabe`, `einheit`, `thema`, `etappe_text`, `lerntag`, `testsitzung`, `lernender` und `regel`.
- Er schreibt nur `schule.cockpit_beobachten` und legt zwei neue Regeln an (nur wenn sie fehlen).
- Probe und Selbstprüfung vergleichen den Fingerabdruck aller schule-Daten (außer der neuen Tabelle) vor und nach Lesen und Beobachten.
- Schritt 2 ändert `schule.cockpit_lesen` und `schule.mischkarten`; `mischkarten_waehlen`, `misch_takt` und der Check-in bleiben unverändert.
  - Fassung 9: Dazu kommt der Trigger `cockpit_versuch_erstwert` nach dem Eintragen einer Antwort, nur für Kinder mit Etappen im Cockpit. Er ändert nichts an der Antwort und nimmt keine Sperre. Wartezeiten siehe „Gleichzeitigkeit und Laufzeit“.
  - `mischkarten` weicht nur ab, wenn es besprochene Etappen gibt (Nachprüfungskarten vorn).
  - Sonst ist die Ausgabe gleich, und Paket und Probe beweisen das je Kind.
  - Schritt 2 schreibt nur in seine fünf neuen Tabellen; die Nachprüfungskarten gehen wie alle Mischkarten in `misch_ausgabe`.

## Gleichzeitigkeit und Laufzeit (Fassung 9, Gegenprüfungen 1372 und 1374)
- **Keine Sperre im Antwortweg.** Die Fassung 8 ließ den Trigger die Zeile des Kindes sperren. Weil einige Antwortwege vorher schon Karte bzw. Ausgabe sperren (siehe Liste), konnten sich Karte→Kind und Kind→Karte gegenseitig blockieren (1374/3, im Nachbau als „deadlock detected“ nachgestellt).
  - Statt die Sperrfolge in allen Antwortwegen umzubauen, nimmt S2 im Antwortweg **gar keine** Sperre mehr. Die Antwortwege bleiben unverändert.
- **Ordnung Antwort ↔ „Besprochen“/„Zurücknehmen“:**
  - Die beiden Aktionen nehmen nach ihrer Advisory-Sperre je Kind die Tabellensperre `SHARE` auf `schule.versuch` (`lock_timeout` 3 s) und erst danach ihre Zeit.
  - `SHARE` wartet, bis alle laufenden Antwort-Transaktionen fertig sind, und hält neue Einträge bis zum Ende der Aktion an.
  - Jede Antwort bekommt ihre Ereigniszeit, während sie `ROW EXCLUSIVE` hält. Sie liegt damit eindeutig vor oder nach der Aktion.
  - Eine vorher eingetragene Antwort sieht „Zurücknehmen“ und weist ab; eine später eingetragene zählt.
- **Verklemmung ausgeschlossen:** Die Cockpit-Aktionen halten nur ihre Advisory-Sperre, `SHARE` auf `versuch` und Zeilen in den Cockpit-Tabellen. Kein Antwortweg wartet auf eines davon, darum kann kein Kreis entstehen.
- **Wartezeit:**
  - Die 3 s (`lock_timeout`) gelten **je Sperrversuch** nach dem Setzen, also für die Tabellensperre `SHARE`. Sie gelten nicht für die ganze Aktion und nicht für das Warten auf die Advisory-Sperre davor.
  - Wird die Zeit überschritten, bricht die Aktion ab. Über die Edge kommt das als allgemeiner Fehler mit dem Hinweis, es erneut zu versuchen.
  - Solange sie wartet oder läuft, warten neue Antwort-Einträge **aller** Kinder mit: höchstens 3 s plus die Dauer der Aktion (Millisekunden).
  - Im Normalfall dauern Antwort-Transaktionen Millisekunden. Die Aussage „wartet höchstens, solange eine Cockpit-Aktion desselben Kindes läuft“ aus Fassung 8 ist damit ersetzt.
  - Die Probe hält `SHARE` nur in ihrer Untertransaktion (Millisekunden).
- **Mischkarten:** Budgetprüfung und Ausgabe-Log der Nachprüfungskarten laufen nur mit der Reservierungs-Sperre je Kind (`pg_try_advisory_xact_lock(hashtext('schule.cockpit_np_ausgabe'), kind)`).
  - Läuft gleichzeitig ein zweiter Abruf desselben Kindes, gibt dieser keine Nachprüfungskarte aus: kein Warten, kein Überschreiten des Budgets.
  - Bewusst nicht dieselbe Sperre wie die Cockpit-Aktionen: Ein Abruf, der auf eine Aktion wartet, die selbst auf Antworten wartet, wäre ein neuer Wartepfad.

**Wege, die in `schule.versuch` schreiben oder Karte/Mischausgabe sperren, mit Sperrfolge.** Grundlage: Repo-Migrationen und die Beschreibung der Gegenprüfung 1374. Live nicht gegengelesen, weil einige Funktionen live per Textersetzung entstanden.

| Weg | Sperrfolge | durch S2 neu |
|---|---|---|
| `schule.uebung_pruefen_wd` (Übung/Mischantwort, FP-S3) | `karte_stand`-Zeile (for update) → `misch_ausgabe`-Zeile (for update) → INSERT `versuch` (ROW EXCLUSIVE) → Trigger | nur der AFTER-Trigger (Erstwert, keine Sperre) |
| `schule.uebung_pruefen_intern` (Übung, 2. Versuch) | INSERT `versuch` → Trigger (`versuch_karte` → `karte_buchen`: `karte_stand` for update) | wie oben |
| `test_antwort_intern` (Testantwort, UPSERT) | Testsitzung (`schule_test` advisory bzw. Zeile) → INSERT … ON CONFLICT DO UPDATE `versuch` → `versuch_test_wdh` (`karte_stand` for update) | Erstwert nur beim echten INSERT |
| Testabschluss (leere Zeilen `srv:leer`) | Testsitzung → INSERT `versuch` je unbeantworteter Aufgabe → Trigger | Erstwert mit `leer` = ja, wird ausgelassen |
| Weitere live vorhandene Trigger/Funktionen auf `versuch` (nur genannt; was sie sperren, ist live nicht gegengelesen) | `versuch_hilfe_merken` (BEFORE), `versuch_lerntag`, `versuch_misch_verfall`, `versuch_sterne` (AFTER) | – |
| Trigger auf `versuch` | BEFORE: `versuch_dauer`, `versuch_fehlbild`; AFTER: `cockpit_versuch_erstwert`, `versuch_karte` (→ `offene_entscheiden`: `versuch` for update skip locked; `versuch_buchen` → `karte_stand`), `versuch_test_wdh` (`karte_stand` for update) | `cockpit_versuch_erstwert` |
| `schule.mischkarten` (Flug lesen) | Advisory `cockpit_np_ausgabe` (nur versucht, nur mit besprochenen Etappen) → UPDATE/INSERT `misch_ausgabe` → INSERT `cockpit_np_ausgabe` | Reservierungs-Sperre, Log |
| Wiederholungsrunde (`wdh_runde_sperre`, WD-S4/WD-5) | Advisory `schule.wdh_runde` → alle `karte_stand` des Kindes (sortiert, for update) | – |
| `test_starten_intern` | Advisory `schule_test` → Testsitzung | – |
| Cockpit „Besprochen“/„Zurücknehmen“ | Advisory `schule.cockpit_besprechung` → `SHARE` auf `versuch` → Cockpit-Tabellen | ja (keine Zeilensperre an `lernender`, `karte_stand` oder `misch_ausgabe`) |
| Cockpit „Etappe aufnehmen/entfernen“ | Advisory `schule.cockpit_besprechung` → Cockpit-Tabellen | – |

- **Laufzeit:** Im Nachbau kostete erzwungenes JIT (jede Abfrage kompiliert) 12–32 s für Cockpit, Karten und Mischkarten, ohne JIT Millisekunden. Das ist die wahrscheinliche Ursache der einmal gemessenen 47,7 s.
  - Alle Einstiegsfunktionen haben jetzt `set jit to 'off'` (gilt auch für die darin gerufenen Funktionen).
  - Mit erzwungenem JIT jetzt etwa 70 / 10 / 20 ms.
  - Die Selbstprüfung des Pakets verlangt die Einstellung.
- **Messung vor dem Einspielen:** `tools/tests/aus/cockpit_s2_messung_lesen.sql`, eine Transaktion READ ONLY mit `rollback`.
  - `explain analyze` je aktivem Kind für die schon live vorhandenen Bausteine (`cockpit_lesen`, `cockpit_bearbeitungen`, `mischkarten_waehlen`);
  - einmal mit den eingestellten JIT-Werten, einmal mit `jit = off`.
- Die Probe meldet zusätzlich die Zeiten von Karten und Cockpit in der Probe-Lage.

## Offene Fragen
1. **Rückfallregel bei zu wenigen anderen Aufgaben:** Gebaut bleibt die vorsichtige Variante (offen bzw. überfällig mit `zu_wenige_aufgaben`). Da jetzt jede Stufe zählt, bleibt als Vorschlag nur noch: (b) nach 5 Lerntagen zählt eine Fehler-Aufgabe der Besprechung höchstens einmal; (c) sonst entscheidet die Lehrkraft in der nächsten Besprechung. Bitte bei Bedarf entscheiden.
2. **„Üblich“:** Zeitfenster für die Messungen – unverändert, alle Messungen des Kindes (Entscheidung 3.12.: so lassen).

Entschieden (3.12.): leichtere Aufgaben zählen; 2 von 3 richtig = bestanden, 2 falsch = wieder da (oben); Takt unverändert (kein Eingriff in `misch_takt`).
