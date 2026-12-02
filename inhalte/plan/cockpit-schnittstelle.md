# Lehrer-Cockpit „Was wackelt“ (Nachbesprechung) – Server-Schnittstelle

Stand 02.12.2026 (Bau Server). Vorlage ist der Entwurf 5j des Designers (Zweig `helfer-design-ww5`, `inhalte/design/wackelt/entwurf5/`), vom Nutzer bestätigt, dazu die Festlegungen des Nutzers vom 02.12.

**Schritt 1 ist gebaut** (nicht eingespielt):
- Migration `supabase/migrations/20261220_cockpit_s1.sql` (= `tools/tests/aus/cockpit_s1_einspielen.sql`), Probe `cockpit_s1_probe.sql`
- Erzeuger `tools/tests/cockpit_s1_einspielen.py`, Test `tools/tests/cockpit_s1_test.py`
- Edge-Funktion 0.10.2 (zwei neue Aktionen), vorbereitet und nicht ausgeliefert

**Schritt 2** ist unten beschrieben und noch nicht gebaut.

## Grundsätze
- **Einheit ist die Etappe** (`einheit_id` + `lernziel`). Der Flug (Einheit, Titel des Themas) ist die Überschrift.
- **Fenster:** die letzten 10 Lerntage des Kindes (`schule.lerntag`, Mathematik). Der Tag wird in der Zeitzone des Kindes gerechnet (`schule.lern_datum`).
- **Bearbeitung:** eine Bordkarte = eine Zeile. Der 1. Anlauf und, falls vorhanden, der 2. Anlauf derselben Karte (innerhalb von 30 Minuten) gehören zusammen; bei Tests zählt die Testantwort. Die Lernphase zählt mit, also auch Antworten vor der Landung. Die Vorräte `uebung`, `test`, `korrektur` und `sicherung` zählen.
  - **Nicht gezählt** werden Knobel-Aufgaben (Vorrat `bonus` oder Typ `knobel`) und Expeditionen (siehe offene Fragen).
- **Fehler:**
  - Es zählt nur, was endgültig falsch ist (`schule.fehler_endgueltig_am`, die bestehende Regel; der 2. Anlauf entscheidet). Ein 1. Anlauf, dessen Wertung noch offen ist, zählt nicht.
  - **Zahlendreher** (dieselben Ziffern, mindestens zwei, in anderer Reihenfolge als die Lösung) zählen nicht und erscheinen nicht.
  - **Selbst berichtigt** (1. Anlauf falsch, 2. Anlauf richtig) steht in der Fehlerliste mit Kennzeichen, ist aber kein Fehler: kein Eingang und nicht in „falsch“.
  - **Flugtest-Fehler zählen doppelt:** Testsitzung `art = 'blocktest'`, auch der Nachtragstest.
- **Eingang „Zu besprechen“** (oben). Eine Bedingung reicht, alle gelten im Fenster:
  1. `drei_fehler`: Fehler (gewichtet, Flugtest doppelt) ≥ 3;
  2. `quote`: Fehler (gewichtet) ≥ 4 **und** mindestens ein Viertel der letzten 20 Bearbeitungen der Etappe im Fenster falsch;
  3. `gleiche_aufgabe`: dieselbe Aufgabe an zwei verschiedenen Tagen falsch.
- **Unter Beobachtung** (unten) steht alles andere mit Fehlern:
  - `einzelne_fehler`;
  - `nur_selbst_berichtigt`;
  - `beobachtet`: mit „Beobachten“ abgelegt. Die Etappe kommt erst bei einem **neuen** Fehler wieder nach oben (`neu_nach_beobachten`), gleich wie viele;
  - in Schritt 2 außerdem `besprochen`.
- **Zahlen:**
  - je Flug: alle Etappen des Katalogs, oben, unten, ohne Fehler, falsch/bearbeitet über den **ganzen** Flug im Fenster, je Stufe 1–3, „Schnitt des Kindes ohne diesen Flug“;
  - je Etappe: falsch/bearbeitet gesamt und je Stufe;
  - je Fehler: Aufgabe, eingegebene und richtige Antwort (über `loesung_sicht`), Stufe, Dauer.
  - Stufe ohne Angabe gilt als 2; Werte außerhalb 1–3 werden auf 1 bzw. 3 gesetzt.
- **Dauer** (aus DAUER-S): `dauer_ms` des 1. Anlaufs bzw. der Testantwort.
  - Unterbrochene Messungen werden nicht gewertet (`dauer_unterbrochen: true`, keine Ampel).
  - „Üblich“ ist der Median aller ungestörten Messungen **aller Kinder** zu dieser Etappe und Stufe, erst ab 5 Messungen.
  - Ampel: bis 1,3 × üblich `gruen`, bis 2 × `gelb`, darüber `rot`.
  - Die Werte stehen in der Antwort unter `regeln`.

## Datenmodell
**Schritt 1:**
```
schule.cockpit_beobachten (id identity pk, lernender_id, einheit_id, lernziel, am, von, zurueck_am, zurueck_von)
  unique (lernender_id, einheit_id, lernziel) where zurueck_am is null   -- je Kind und Etappe höchstens ein gültiger Vermerk
```
- Ohne Fremdschlüssel, wie `schule.fehler_erledigt`: Es entstehen keine internen Trigger an bestehenden Tabellen.
- RLS ist an, keine Rechte für anon/authenticated.
- Zurückholen und erneutes Beobachten setzen `zurueck_am`. Es wird nichts gelöscht; der Verlauf bleibt.

**Schritt 2 (Vorschlag):**
```
schule.cockpit_besprechung   (id, lernender_id, angelegt_am, von, abgelegt_am)         -- höchstens eine offene je Kind: unique (lernender_id) where abgelegt_am is null
schule.cockpit_besprechung_etappe (besprechung_id, einheit_id, lernziel, aufgaben bigint[] (gewählte Fehler-Aufgaben), neue_aufgabe_id,
                                   hinzugefuegt_am, besprochen_am, besprochen_von, zurueck_am)   -- pk (besprechung_id, einheit_id, lernziel)
schule.cockpit_nachpruefung  (besprechung_id, einheit_id, lernziel, stufe, start_tag, frist_tag, ausgegeben bigint[], ergebnis jsonb)   -- je besprochener Etappe
```
`abgelegt_am` wird gesetzt, sobald alle Etappen der Besprechung besprochen sind. Es gibt kein automatisches Ablegen nach Zeit.

## Aktionen (nur Eltern/Lehrer)
Rechte wie bei „Was wackelt“ (WW-S2):
- `schule.wer_tn` → „Nicht angemeldet“
- `schule.ist_leiter` → sonst „Nur Eltern/Lehrer“
- `schule.zugriff` → „Kein Zugriff auf diesen Lernenden“
- Kind aktiv → sonst „Kind nicht gefunden“

Das Kind sieht und ändert nichts davon. Die api-Funktionen sind `security definer`, Ausführrecht hat nur `council_mcp`. Die Edge-Funktion (0.10.2) kennt die neuen Aktionen; ohne gültige Sitzung antwortet sie 401.

### Schritt 1
`schule_cockpit_lesen {lernender_id}` (erfundene Daten):
```json
{"ok": true, "stand": 1, "lernender_id": 3, "heute": "2026-12-02", "fenster": {"lerntage": 10, "von": "2026-11-20"},
 "regeln": {"fehler": 3, "quote_fehler": 4, "quote_antworten": 20, "quote": 0.25, "flugtest_gewicht": 2, "ampel": {"gelb_ab": 1.3, "rot_ab": 2.0}, "ueblich_ab_messungen": 5},
 "zahlen": {"oben": 3, "unten": 2}, "gesamt": {"falsch": 8, "bearbeitet": 12},
 "fluege": [
  {"einheit_id": 10, "thema_id": 1, "titel": "Brüche", "etappen_gesamt": 5, "etappen_oben": 3, "etappen_unten": 1, "etappen_ohne_fehler": 1,
   "falsch": 8, "bearbeitet": 11, "schnitt_ohne_flug": {"falsch": 0, "bearbeitet": 1},
   "stufen": {"1": {"falsch": 1, "bearbeitet": 3}, "2": {"falsch": 5, "bearbeitet": 6}, "3": {"falsch": 2, "bearbeitet": 2}},
   "etappen": [
    {"lernziel": "A", "titel": "Etappe A", "bereich": "oben", "zustand": "zu_besprechen", "gruende": ["drei_fehler"],
     "falsch": 3, "gewicht": 3, "bearbeitet": 4, "selbst_berichtigt": 0, "quote_letzte": 0.75,
     "stufen": {"1": {"falsch": 0, "bearbeitet": 1}, "2": {"falsch": 2, "bearbeitet": 2}, "3": {"falsch": 1, "bearbeitet": 1}},
     "fehler": [{"versuch_id": 901, "am": "2026-12-01T17:05:00+01:00", "tag": "2026-12-01", "stufe": 2, "gewicht": 1,
                 "aufgabe": {"id": 102, "antworttyp": "zahl", "frage": {"text": "…"}, "loesung": {"wert": 12}, "loesungsweg": "…"},
                 "antwort": {"wert": "5"}, "dauer_ms": 25000, "ueblich_ms": 10000, "ampel": "rot"},
                {"versuch_id": 899, "stufe": 3, "…": "…", "dauer_unterbrochen": true}]},
    {"lernziel": "D", "titel": "Etappe D", "bereich": "unten", "zustand": "einzelne_fehler", "gruende": [], "falsch": 1, "…": "…"},
    {"lernziel": "B", "bereich": "unten", "zustand": "beobachtet", "beobachtet": {"id": 7, "am": "2026-11-30T19:00:00+01:00", "von": "eltern:App"}, "…": "…"}]}]}
```
- `bereich` ist `oben` oder `unten`. `zustand` ist einer von `zu_besprechen`, `neu_nach_beobachten`, `beobachtet`, `einzelne_fehler`, `nur_selbst_berichtigt`; in Schritt 2 kommt `besprochen` dazu. `gruende` nennt die Regeln, die gegriffen haben.
- Fehler-Einträge: `test` (`blocktest`, `korrektur`, `nachtest`), `gewicht`, `selbst_berichtigt: true` (dann ist `antwort` die erste, falsche Antwort), `erst_antwort` (1. Anlauf, wenn auch der 2. falsch war).
- Felder ohne Wert fehlen (`jsonb_strip_nulls`).
- Reihenfolge der Flüge: die mit den meisten Etappen oben zuerst, dann nach Fehlern. Etappen: oben vor unten, dann nach Gewicht.
- Etappen ohne Fehler im Fenster erscheinen nicht, nur ihre Zahl (`etappen_ohne_fehler`). Ausnahme: aktiv beobachtete Etappen stehen unten, auch ohne Fehler im Fenster.
- Für die Fußzeile des Entwurfs („3 weitere Fehler in 2 Etappen“) rechnet der Client Flug minus oben.

`schule_cockpit_beobachten {lernender_id, einheit_id, lernziel, zurueck?}`:
- Beobachten: `{"ok": true, "stand": 1, "geaendert": true, "beobachten_id": 7, "am": "…", "ersetzt_id": 5}`
  - Erneutes Beobachten ersetzt den alten Vermerk; der neue Zeitpunkt gilt.
- Zurückholen (`zurueck: true`): `{"ok": true, "stand": 1, "geaendert": true, "beobachten_id": 7}`, oder `{"geaendert": false, "grund": "nicht beobachtet"}`.
- Fehler: „einheit_id: Zahl“, „Etappe nicht gefunden“, „zurueck: true oder false“.
- Das „Rückgängig“ des Entwurfs ruft Zurückholen auf.

### Schritt 2 (geplant)
| Aktion | Eingabe | Ausgabe / Wirkung |
|---|---|---|
| `schule_cockpit_besprechung` | `{lernender_id, etappen: [{einheit_id, lernziel, aufgaben?: [aufgabe_id]}]}` | Legt in die offene Besprechung oder legt eine neue an. Bei Etappen, die schon drin sind, werden die Aufgaben ergänzt. Antwort: Besprechung mit Etappen. |
| `schule_cockpit_besprechung_lesen` | `{lernender_id, besprechung_id?}` | Ohne id: die offene, sonst eine frühere (nur lesen). Je Etappe: Titel, Flug, Grund, die gewählten Aufgaben **ohne Antwort des Kindes** (Frage, Lösung, Lösungsweg), Erklärung und Regel-Kennung, „Neue Aufgabe“ (siehe unten), `besprochen_am`. Liste früherer Besprechungen (Datum, Etappen, „n von m“). |
| `schule_cockpit_besprochen` | `{lernender_id, besprechung_id, einheit_id, lernziel, zurueck?}` | Vermerk „besprochen“. Alle bisherigen Fehler der Etappe gelten als erledigt; die Etappe steht unter Beobachtung als `besprochen`; die Nachprüfung startet. Sind alle Etappen besprochen, wird die Besprechung abgelegt. Zurücknehmen nach der Regel unten. |

**Neue Aufgabe:**
- Gleiche Etappe, gleiche oder höhere Stufe als der höchste Fehler.
- Freigegeben, zählend, vom Kind nie bearbeitet und in keiner Testsitzung.
- Sie wird **nur gezeigt**; gespeichert wird nur `neue_aufgabe_id`. Beim erneuten Öffnen ist es dieselbe Aufgabe.
- Gibt es keine ungesehene, kommt die am längsten nicht gesehene mit Datum („schon einmal gesehen am …“).

**Wieder öffnen (Regel-Vorschlag):**
- Der Client hält „Wieder öffnen“ bis zum Verlassen der Seite.
- Serverseitig ist Zurücknehmen erlaubt, solange
  - die Besprechung die **zuletzt angelegte** des Kindes ist (offen oder gerade dadurch abgelegt) und
  - seit dem Vermerk **keine Antwort** des Kindes in dieser Etappe gebucht ist.
- Dann werden `besprochen_am` und die Nachprüfung zurückgesetzt, und eine dadurch abgelegte Besprechung ist wieder offen.
- Sonst lautet die Meldung „Nachprüfung läuft schon“. So entsteht nie ein Widerspruch zu gebuchten Nachprüfungsantworten.

**Nachprüfung (festgelegt: als Mischkarten, Vorrang vor den übrigen Mischkarten):**
- **3 Aufgaben** in 10 Lerntagen ab dem Besprechungstag:
  - andere Aufgaben derselben Etappe auf der Stufe der Fehler (bei mehreren Stufen die höchste);
  - die „Neue Aufgabe“ der Besprechung ist ausgeschlossen;
  - freigegeben, zählend, möglichst ungesehen.
- **Zählen auch:** Wiederholungsfragen der Etappe in dieser Zeit (Check-in, Mischkarte, Flugtest-Aufgabe der Etappe). Es zählt die erste Antwort je Bordkarte; mit Tipp oder im 2. Anlauf richtig gilt als nicht bestanden. Was zu 3 fehlt, kommt zusätzlich als Mischkarte.
- **Zuspielen – Anschluss an `schule.mischkarten_waehlen`** (WD-6, Paket im Stand von lernen-app, noch nicht eingespielt). Neue Vorrangstufe vor „fällig“:
  - Reihenfolge: offene Nachprüfung (älteste Besprechung zuerst) → fällige Wiederholungen (älteste zuerst, WD-6) → übrige.
  - In `mischkarten()` erscheint die Karte mit `nachpruefung: true` und `rang` 1. Die App braucht dafür nichts Neues, weil sie die WD-6-Reihenfolge übernimmt.
- **Menge je Tag:** höchstens **eine Nachprüfungskarte je Etappe und Lerntag**. Der Abstand verteilt die drei Aufgaben und vermeidet „dreimal hintereinander richtig“ aus dem Kurzzeitgedächtnis. Insgesamt höchstens **3 je Lerntag** (Vorschlag, Regelwert `nachpruefung_je_lerntag`).
- **Stau-Takt (WD-6):**
  - Nachprüfungskarten belegen normale Mischkarten-Plätze; sie verdrängen fällige Wiederholungen nur nach vorne, die Gesamtzahl der Mischkarten steigt nicht.
  - Ist für eine Etappe eine Nachprüfung offen, gilt für das Kind der Mischkarten-Takt so, als wäre Stau (jede 3. Karte), höchstens bis die Tagesmenge an Nachprüfungen ausgegeben ist. Vorschlag: ein Regelwert `misch_jede_nachpruefung` = 3. So kommen die Karten auch an Tagen ohne Wiederholungs-Stau.
  - `misch_ab_gelandet` gilt für Nachprüfungen nicht, wie bei Stau.
- **Nicht genug Mischkarten in 10 Lerntagen:** Die Nachprüfung bleibt offen und läuft nach dem 10. Lerntag weiter, bis 3 Antworten vorliegen. Das Cockpit zeigt dann „Nachprüfung 1 von 3 · Frist überschritten“.
  - Vorschlag zusätzlich: Ab dem 11. Lerntag kommt die fehlende Nachprüfungskarte im Check-in, als eigene Pflicht-Etappe der Runde.
  - Das wäre ein Eingriff in `wdh_runde_holen`, also eigene Entscheidung, siehe offene Fragen.
- **Ergebnis:**
  - 3 von 3 richtig → die Etappe verschwindet aus „Unter Beobachtung“; der Verlauf bleibt gespeichert.
  - Ein neuer Fehler in der Etappe, auch während der Nachprüfung → zurück nach oben als `wieder_da` mit Verlauf (wie oft besprochen, wann, Nachprüfung n von 3).
  - Ist die Nachprüfung beendet, ohne dass 3 von 3 richtig sind, und kommt kein neuer Fehler: Die Etappe bleibt unten als `besprochen` mit dem Ergebnis.

## Was ersetzt wird, was bleibt
- **Bleibt unverändert** in der Datenbank. Schritt 1 ändert keine bestehende Funktion und löscht nichts:
  - `schule_wackelt_analyse` und `schule_fehler_abhaken` mit der Tabelle `schule.fehler_erledigt` (WW-S2/S3);
  - `schule_wackelt_lesen` und `schule_wackelt_setzen` mit der Tabelle `schule.wackelt_status` (LW-S).
- **Ersetzt für die neue Seite:** Das Cockpit liest nur `schule_cockpit_lesen`. Die alten Aktionen nutzt die neue Seite nicht mehr; sie bleiben, bis der Nutzer entscheidet (siehe offene Fragen).
- **Abhak-Markierungen** (`fehler_erledigt`) und **wackelt-Status** (`wackelt_status`) gehen in Schritt 1 **nicht** in das Cockpit ein. Vorschlag für Schritt 2: Etappen mit LW-S-Status `besprochen` oder mit abgehakten Fehlern werden nicht übernommen (das Cockpit beginnt neu). Die alten Daten bleiben lesbar.

## Berührt die Lernlogik nicht
- Schritt 1 liest `versuch`, `aufgabe`, `einheit`, `thema`, `lerntag`, `testsitzung`, `lernender` und schreibt nur `schule.cockpit_beobachten`.
- Probe und Selbstprüfung vergleichen den Fingerabdruck aller Daten im Schema `schule` (außer der neuen Tabelle) vor und nach dem Lesen und dem Beobachten.
- Kein Trigger, keine Regel, keine bestehende Funktion wird angefasst.
- Schritt 2 greift mit der Nachprüfung in `mischkarten_waehlen` ein; das ist bewusst ein eigenes Paket.

## Offene Fragen
1. **Eingangsregel 2 ist bei wörtlicher Lesart überflüssig:** Wer ≥ 4 Fehler hat, erfüllt schon Regel 1 (≥ 3). So gebaut, steht `quote` nur zusätzlich in `gruende`. Gemeint ist vielleicht:
   - Regel 1 = 3 Fehler **an einem Lerntag** oder **in Folge**, oder
   - Regel 2 zählt selbst berichtigte Fehler mit („allein kein Eingang“), oder
   - Regel 2 zählt ungewichtet.
   Bitte festlegen.
2. „Beobachten“: kommt eine Etappe bei **jedem** neuen Fehler wieder nach oben (so gebaut), oder nur, wenn danach die Eingangsregel wieder greift?
3. Flugtest doppelt: nur `blocktest` (Flugtest und Nachtragstest; so gebaut) – oder auch Korrektur und Nachtest?
4. Expeditionen und Heft-Aufgaben (`zaehlt = nein`): Expedition zählt derzeit nicht, Heft-Aufgaben zählen. Richtig so?
5. „Üblich“ aus **allen Kindern** (so gebaut, mehr Messungen) oder nur aus dem Kind selbst? Ab wie vielen Messungen?
6. Dauer bei zwei Anläufen: Nur der 1. Anlauf wird gezeigt (so gebaut), oder die Summe beider?
7. Nachprüfung: Reicht ein Rest an Mischkarten-Plätzen, oder sollen fehlende Nachprüfungen nach der Frist in den Check-in (Eingriff in `wdh_runde_holen`)?
8. Abhak-Markierungen und wackelt-Status: neu beginnen (Vorschlag) oder übernehmen? Sollen die alten Aktionen später abgeschaltet werden (Edge-Liste), wenn die neue Seite live ist?
9. Selbst berichtigte Fehler: in „falsch/bearbeitet“ nicht als falsch gezählt (so gebaut) – richtig?
