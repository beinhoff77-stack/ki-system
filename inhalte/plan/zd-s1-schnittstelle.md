# ZD-S1 „Zieldatum je Kind“ – Schnittstelle für die App

Stand 01.12.2026, Fassung 7 (nach Gegenprüfung Werkstatt 1328; davor 1326, 1324, 1322, 1319) · Zweig `helfer-zd1` · Migration `supabase/migrations/20261213_zd_s1_zieldatum.sql` (nicht eingespielt)
Pakete: `tools/tests/aus/zd_s1_probe.sql`, `tools/tests/aus/zd_s1_einspielen.sql` (= Migration), `zd_s1_md5_lesen.sql` (nur SELECT).
Erzeuger: `tools/tests/zd_s1_einspielen.py` · Test: `tools/tests/zd_s1_test.py`.
Voraussetzung: SJ-S3 Fassung 2 (live seit 01.12.; geprüft über die md5 von `schuljahr_stand` und `schuljahr_fluege_alle`, sonst Abbruch).

**Wunsch des Nutzers (dauerhaftes Feature):**
- Der Lehrer legt je Kind Ziele an, ändert sie und setzt nach einem erreichten Ziel ein neues.
- Ein Ziel hat ein Zieldatum und Bedingungen. Bedingung = Schulart, Klasse und Mindest-Prozent. Erfüllt sein müssen ALLE (UND).
- Über der Landkarte und in der Lehrer-Übersicht steht ein voraussichtliches Fertig-Datum mit Lage. Es rechnet sich nach jeder Landung neu.
- Nichts ist fest verdrahtet: keine Daten, Klassen oder Kinder im Code. Die App rechnet nichts selbst.

## ZD-S2: Ab dem Setzen zählen (für den App-Helfer)

Paket `supabase/migrations/20261215_zd_s2_start_tag.sql` (Probe `tools/tests/aus/zd_s2_probe.sql`, Test `tools/tests/zd_s2_test.py`), nicht eingespielt.
Setzt ZD-S1 Fassung 7 voraus.

**Regel des Nutzers:** Das Tempo eines Ziels zählt erst ab dem Tag, an dem das Ziel gesetzt wurde. Der bisherige Durchschnitt zählt nicht. Am Starttag stehen nur das Zieldatum und der Bedarf je Lerntag.

**Neue Felder in `ziel`** (Kind- und Lehrer-Feld; Konto, Übersicht, Lesen, Pflegen, Vorschau):

| Feld | Bedeutung |
|---|---|
| `start_tag` | Tag des Setzens bzw. des ausdrücklichen Neubeginns (Zone des Kindes) |
| `seit_start` `{lerntage, landungen, tage_ohne_pause}` | Lerntage, eigene Landungen und Tage ohne Pause von `start_tag` bis heute |
| `soll_ist.basis_tag` | Tag, ab dem Soll/Ist läuft: Tag, an dem `start_offen` festgehalten wurde – beim Setzen = Starttag; neu bei `neu_zaehlen` oder geänderten Bedingungen; bei den vorhandenen Zielen = Tag des Einspielens |
| `soll_ist.start_offen` | offene Etappen am `basis_tag` |
| `soll_ist.umfang` | Umfang des Ziels heute in Etappen (alle Etappen der Flüge der 100-%-Bedingungen, je Flug einmal, + Ziel-Etappen der Teil-Bedingungen) |
| `soll_ist.umfang_aenderung` | Umfang heute − Umfang am `basis_tag` (neue Etappen +, entfallene −; z. B. durch eine Inhaltsänderung) |
| `soll_ist.soll_bis_heute` | Etappen, die bei gleichmäßigem Tempo bis gestern hätten wegfallen sollen: (`start_offen` + `umfang_aenderung`) × (Tage ohne Pause von `basis_tag` bis gestern) ÷ (Tage ohne Pause von `basis_tag` bis Zieldatum) |
| `soll_ist.ist_bis_heute` | tatsächlich weggefallene offene Etappen (`start_offen` + `umfang_aenderung` − `offene_etappen`) – neue Etappen in den Inhalten senken das Ist also nicht |
| `soll_ist.differenz` | Ist − Soll; > 0 = vor dem Plan |
| `keine_lerntage_bis_ziel` | true, wenn von heute bis zum Zieldatum kein Tag ohne Pause liegt (Zieldatum vorbei oder nur Pausen); dann `noetig_je_lerntag` = null (nicht berechenbar, nicht 0) |
| `soll_ist.tage_ohne_pause_gesamt`, `tage_ohne_pause_vergangen` | die beiden Tageszahlen der Rechnung |

**Neue Lage:** `lage = 'gestartet'` mit `grund = 'seit_start_zu_wenig'`.
- Bedingung (geprüft über die GESAMTE Zeit seit dem Start, nicht im rollenden Fenster):
  - am lokalen Starttag ausnahmslos (einzige Ausnahme: das Ziel ist schon erreicht → `geschafft`), unabhängig von Mindestzahl, Landungen und Pausen – auch wenn bis zum Zieldatum nur Pausen liegen;
  - sonst, solange seit dem Start weniger als `mindest_lerntage` Lerntage liegen oder bei Tempo je Woche weniger als 7 Tage ohne Pause.
- Der gespeicherte `start_tag` wird unverändert ausgegeben. Liegt er nach dem heutigen Ortsdatum (Zeitzone nach Westen gewechselt), ist die Zeit seit dem Start leer und die Lage neutral.
- Dann gibt es kein `prognose_datum` und kein `tage_abstand`. Geliefert werden `zieldatum`, `offene_etappen`, `verbleibende_lerntage`, `noetig_je_lerntag`, `keine_lerntage_bis_ziel`, `seit_start` und `soll_ist`.
- Anzeige z. B.: „Ziel gestartet am … – nötig 1,6 Etappen je Lerntag“. Neutral, nicht als „hinterher“.
- Ist `keine_lerntage_bis_ziel` true (am Starttag nur Pausen bis zum Zieldatum), ist `noetig_je_lerntag` null: keinen Bedarf anzeigen und nicht „0“ sagen, sondern z. B. „Ziel gestartet am … – bis zum Zieldatum sind keine Lerntage eingeplant (nur Pause)“.
- **Vorlesetext der App:** Bei `gestartet` nie „hinterher“ vorlesen. Den Bedarf nur vorlesen, wenn `noetig_je_lerntag` nicht null ist; sonst bei `keine_lerntage_bis_ziel` den Satz „bis zum Zieldatum sind keine Lerntage eingeplant“.
- `grund = 'noch_kein_lerntag'` gibt es nicht mehr (fällt unter `gestartet`).
- `hinterher` ohne Prognose bleibt bei:
  - `keine_lerntage_mehr` (Zieldatum vorbei oder nur Pausen) – erst ab dem Tag nach dem Start; `keine_lerntage_bis_ziel` ist dann true, `noetig_je_lerntag` null;
  - `keine_landung` (Startphase vorbei, seit dem Start keine eigene Landung);
  - neu: `keine_landung_im_fenster` (Startphase vorbei, seit dem Start gelandet, aber im aktuellen Tempo-Fenster nicht).

**Tempo** (beide Arten) nur ab `start_tag`:
- `lerntag`: die letzten n Lerntage, nur solche ab Start.
- `woche`: Fenster von max(Start, heute − n Wochen) bis heute, ohne Pausen.
- `tempo.von` liegt nie vor `start_tag`. Landungen vor dem Start zählen nie zum Tempo; welche Etappen schon gelandet sind (Stand), bleibt unverändert.

**Setzen:**
- Ein neues Ziel beginnt immer heute.
- Ändern (`ziel_id`) behält den Starttag. Nur mit `neu_zaehlen: true` beginnt die Zählung heute neu (`start_offen` neu).
- Die Antwort hat `neu_gezaehlt`.
- Edge-Funktion: `neu_zaehlen?` bei `schule_ziel_setzen` und `schule_ziel_vorschau` ergänzen.

**Vorschau:**
- Gleiche Regel wie Setzen: Ein neues Ziel startet heute, ist also `gestartet` ohne Prognose.
- Neu: `tempo_bisher: {lerntag, woche}`. Das ist das Tempo der letzten Lerntage bzw. Wochen ohne Starttag, nur als Information für den Leiter (getrennt anzeigen, z. B. „bisher etwa 1,2 je Lerntag“). Es geht in nichts ein.
- Dazu `neu_gezaehlt`.

**Lesen:** `verlauf[]` enthält `start_tag`, `start_offen`, `start_offen_am` und `start_umfang`.

**Soll/Ist bei geänderten Bedingungen:** Ändert der Leiter die Bedingungen (ohne `neu_zaehlen`), bleibt der Starttag für das Tempo. Die Soll/Ist-Basis (`start_offen`, `basis_tag`) wird aber neu festgehalten, damit die Differenz nicht aus dem geänderten Umfang stammt. Ändern nur des Zieldatums lässt die Basis stehen.

**Soll/Ist bei geänderten Inhalten:** Bekommt ein Flug neue Etappen (oder verliert welche, z. B. durch eine Inhaltsänderung wie KL7-L), ändert sich `offene_etappen` ohne Zutun des Kindes. Die Pflege hält deshalb mit `start_offen` auch den Umfang fest (Spalte `start_umfang`); die Differenz `umfang_aenderung` wird der Basis zugeschlagen. Ergebnis: Das Ist bleibt, das Soll wächst anteilig mit, `start_offen` und `basis_tag` bleiben stehen. Die Reihenfolge der Einspielung von KL7-L und ZD-S2 ist damit gleichgültig.

**Zweitlauf des Pakets:** Funktionen und Spalten unverändert, keine Ziele neu gepflegt.

**Vorhandene Ziele beim Einspielen:**
- `start_tag` = Tag von `am` (Setzen) in der Zone des Kindes.
- `start_offen` wird bei der Pflege am Ende des Pakets festgehalten. Für diese Ziele beginnt `soll_ist` also beim Einspielen, nicht beim Setzen.

## 0e. Änderungen gegenüber Fassung 6 (für den App-Helfer)

- **Keine Feldänderung.** Die Zeitzone des Kindes wird je Vorgang (Vorschau, Lesen, Setzen, Pflegen) EINMAL gelesen und zusammen mit dem Zeitpunkt weitergereicht: an Eingabeprüfung, Formulargrenzen, Kalender, Landungsdaten und Tagesvergleich.
  - Ändert sich die Zone während einer Vorschau oder eines Lesens, entspricht die Antwort vollständig dem alten oder vollständig dem neuen Ortstag.
- **Beim expliziten Lesen** (`schule_ziel_lesen`) bekommt `ziel_abruf` Zeitpunkt und Zeitzone vom Aufrufbeginn. Die ganze Antwort (Ziel, Verlauf, Pausen) ist eine Anweisung, also ein Snapshot.

## 0d. Änderungen gegenüber Fassung 5 (für den App-Helfer)

- **Ein fachlicher Zeitpunkt je Vorgang:**
  - Setzen: nach der Sperre.
  - Vorschau und Lesen: beim Aufruf.
  - Daraus kommen, in der Zeitzone des Kindes: die Prüfung des Zieldatums, die zurückgegebenen Grenzen `heute`/`spaetestes_zieldatum` sowie `ziel.heute` und `ziel.stand_tag`. Beim Setzen gehören dazu auch die erste Rechnung, `am`, `geaendert_am` und `abgeloest_am`.
  - Vorher konnten Prüfung (Transaktionsbeginn) und Rechnung um Mitternacht verschiedene Ortstage haben.
- **Neu:** Die Antwort von `schule_ziel_setzen` enthält ebenfalls `heute` und `spaetestes_zieldatum`, aus demselben Zeitpunkt wie die Prüfung.
- **`stand_heute`** wird in Pflege, Vorschau und Abruf nach derselben Regel gebildet: `stand_tag` = Ortsdatum beim Ausliefern der Antwort. Die Vorschau setzt es nicht mehr fest auf true.
- Feldnamen sonst unverändert.

## 0c. Änderungen gegenüber Fassung 4 (für den App-Helfer)

**Neue Felder**
- `schule_ziel_lesen` und `schule_ziel_vorschau` liefern auf oberster Ebene `heute` (Ortsdatum des Kindes) und `spaetestes_zieldatum` (heute + 5 Jahre).
- Das sind dieselben Grenzen, die der Server beim Speichern prüft: Zieldatum ≥ `heute` und ≤ `spaetestes_zieldatum`. Die Maske nimmt ihre Datumsgrenzen von dort.

**Geänderte Bedeutung**
- `gerechnet_am` ist jetzt der Zeitpunkt der Rechnung **nach** Erwerb der Sperre, nicht mehr der Transaktionsbeginn.
  - Damit ist die frühere Vertauschung behoben: Eine ältere Transaktion, die nach einer jüngeren pflegt, legt nicht mehr mit früherem Zeitpunkt ab.
  - Die Systemuhr ist kein garantierter Versionszähler. Welches Ergebnis zuletzt abgelegt wurde, entscheidet die Sperre, nicht der Zeitstempel.
  - `stand_tag` und `heute` im Ergebnis sowie alle Datumsrechnungen folgen aus diesem Zeitpunkt in der Zeitzone des Kindes.
- `stand_heute` wird abgeleitet (`stand_tag` = Ortsdatum jetzt), auch in der Antwort der Pflege. Es sagt nur etwas über den Kalendertag, nicht darüber, ob seit der Rechnung etwas geändert wurde.

**Unverändert:** Feldnamen, Aktionen, Regeln, Auslöser der Pflege.

## 0b. Änderungen gegenüber 3a (für den App-Helfer)

Die Gegenprüfung 1322 hat gezeigt, dass ein Fingerabdruck als Gültigkeitsbeweis nie sicher vollständig ist. Die Kette schuljahr_fluege_alle → thema_stufe → karte_sicher liest u. a. aufgabe und versuch und kann sich künftig ändern. Deshalb gilt jetzt:

- **Kein Fingerabdruck mehr.** `schule.ziel_pflegen` ist die einzige Stelle, die rechnet und ablegt.
  - Sie arbeitet unter der Sperre des Lernenden.
  - Die Rechnung läuft in einer Anweisung: `ziel_rechnen_aus` und alles darunter sind STABLE und sehen deshalb einen einzigen Snapshot.
- **`schule_konto.ziel` und `schule_uebersicht…ziel` sind das zuletzt gepflegte Ergebnis.** Es wird nicht mehr beim Lesen gerechnet; es ist „Stand von `gerechnet_am`“.
- **Neue Felder:**
  - `gerechnet_am` (Zeitpunkt der Rechnung; ersetzt `berechnet_am`, das die App nicht nutzt);
  - `stand_tag` (Ortsdatum des Kindes bei der Rechnung);
  - `stand_heute` (true, wenn `stand_tag` = heute).
- **Neuer Wert `lage = 'wird_berechnet'`:** Es gibt ein aktuelles Ziel, aber noch kein abgelegtes Ergebnis. Das ist ein Sonderfall, denn Setzen rechnet sofort. Dann kommen nur `ziel_id`, `titel`, `status`, `erreicht_gesichert`, `zieldatum`, `tempo_art`, `lage`, `geschafft_am`, `bedingungen_gesamt`, `gerechnet_am` = null, `stand_tag` = null, `stand_heute` = false. Anzeige: „Ziel wird berechnet …“.
- **Wann die App `schule_ziel_pflegen` aufruft** (Antwort = frisches Feld `ziel`):
  1. nach einer Antwort mit gelandeter Etappe (wie bisher);
  2. beim Öffnen der Reisekarte, wenn `ziel` ≠ null und (`stand_heute` = false oder `lage` = `wird_berechnet`);
  3. in der Lehrer-Übersicht je Kind mit `ziel` ≠ null und `stand_heute` = false; Lehrer dürfen pflegen;
  4. nach dem Speichern oder Löschen einer Pause für ein Kind mit Ziel.
  - Setzen und Ändern rechnen schon selbst. Ablösen braucht keine Pflege: Das Feld ist sofort null.
- **Folge:** Inhalts- oder Lehrplan-Änderungen und Pausen wirken bis zur nächsten Pflege nicht. Ohne weiteren Auslöser (Landung, Setzen, Lehrer-Übersicht, Pausen-Änderung) greifen sie beim ersten Öffnen der Karte an einem späteren Ortstag. Ein am selben Ortstag schon gepflegtes Ziel wird beim Wiederöffnen nicht neu gerechnet. Bis dahin ist der Stand mit `gerechnet_am` benannt.
- `stand_heute` sagt nur etwas über den Kalendertag der Rechnung.
- `schule_ziel_vorschau` liefert eine frische Rechnung, dazu `gerechnet_am` und `stand_tag`. `stand_heute` folgt seit Fassung 6 derselben Regel wie in der Pflege (`stand_tag` = Ortsdatum beim Ausliefern) und ist nicht mehr fest true.
- Alle übrigen Felder, Aktionen und Regeln sind unverändert.

## 0a. Änderung 3 → 3a (nur Server, für die App ohne Folgen; in Fassung 4 überholt)

- Die Anweisungs-Trigger und die Tabelle `schule.ziel_lehrplan_stand` sind entfallen.
- **Grund:** Die Inhalts- und Berichtigungspakete prüfen am Ende per xmin über alle schule-Tabellen, dass nur erwartete Zeilen geschrieben wurden (u. a. `tools/erklaerung_sql.py`, `tools/bestand_berichtigung*_sql.py`, `tools/vtest_sql.py`). `tools/vtest_sql.py` prüft außerdem eine feste Trigger-Liste auf einheit. Ein Trigger hätte in ihrer Transaktion geschrieben, und jedes dieser Pakete wäre abgebrochen.
- **In 3a:** Der Fingerabdruck las die Inhaltstabellen über (Schlüssel, xmin). Die Formulierung „jede Änderung“ war zu stark: Mehrere Änderungen in einer Transaktion teilen die ID, und es gibt Wraparound. Seit Fassung 4 gibt es keinen Fingerabdruck mehr.
- ZD-S1 schreibt nie in fremden Transaktionen und legt keinen Trigger an.
- Fremde Pakete bleiben unverändert.
- Feldnamen, Aktionen und Verhalten für die App sind gleich wie in Fassung 3.

## 0. Änderungen gegenüber Fassung 2 (für den App-Helfer)

**Neue Aktion**
- `schule_ziel_pflegen {lernender_id}`: Kind für sich selbst oder Eltern/Lehrer. Antwort `{ok, ziel}`; das Kind bekommt das Kind-Feld.
- Sie ist der **einzige schreibende Zeitpunkt** für „erreicht“ und für den Cache.
- Die App ruft sie auf:
  - nach jeder Antwort, in der eine Etappe gelandet ist (`karte.sitzt` wurde wahr);
  - beim Öffnen der Reisekarte, wenn `schule_konto.ziel` ≠ null.
- Edge-Funktion: `schule_ziel_pflegen: ['lernender_id']`.

**Neues Feld**
- `ziel.erreicht_gesichert` (true/false).
  - `status = erreicht` und `erreicht_gesichert = false`: Alle Bedingungen sind gerade erfüllt, aber noch nicht festgehalten. Die Anzeige ist trotzdem `geschafft`.
  - Erst nach `schule_ziel_pflegen` (oder Lehrer-Speichern) bleibt es dauerhaft `geschafft`.

**Geändertes Verhalten**
1. **`status`** ist jetzt immer in sich stimmig mit `lage`: `lage = geschafft` ⇔ `status = erreicht` (gesichert oder nicht). Vorher war `geschafft` zusammen mit `aktiv` möglich.
2. **Konto und Übersicht** lesen nur noch und schreiben nie, auch nicht im Cache.
   - Das Feld ist trotzdem immer aktuell: Ist der Cache veraltet, wird frisch gerechnet.
   - In einer schreibgeschützten Transaktion gibt es keinen Fehler.
3. **`schule_uebersicht` für Nicht-Leiter** (Kind-Zugang) liefert jetzt das Kind-Feld ohne `prognosen` und `wieder_offen`, wie das Konto. Für Eltern/Lehrer bleibt es vollständig.
4. **Kein `prognose_datum` und kein `tage_abstand`** (in beiden `prognosen`) mehr bei:
   - `lage = geschafft`;
   - `grund = keine_lerntage_mehr` (Zieldatum vorbei oder bis dahin nur Pausentage). Dann ist `grund` immer `keine_lerntage_mehr` und `noetig_je_lerntag` = null.
5. **`noetig_je_lerntag`** = null, wenn das Ziel erreicht ist.
6. **Vorschau = Speichern:**
   - Ein neues, schon erfülltes Ziel meldet in beiden `status = erreicht`, `lage = geschafft`. Die Vorschau hat `erreicht_gesichert = false`, das Speichern `true`.
   - Ein erreichtes Ziel lässt sich auch in der Vorschau nicht ändern (gleiche Fehlermeldung wie beim Speichern).
7. **`zieldatum`** (Anlegen und Ändern): Format JJJJ-MM-TT, nicht vor heute (Ortsdatum des Kindes), höchstens 5 Jahre voraus.
   - Begründung: Klasse 5–10 passt in 5 Jahre; das schließt `infinity` und Tippfehler aus.
   - Fehlermeldung „zieldatum muss zwischen heute und 5 Jahren voraus liegen“.
   - Ein später ablaufendes Ziel bleibt gültig und zeigt `hinterher`/`keine_lerntage_mehr`.
8. **Vorschau-`pausen`:** je Pause höchstens 366 Tage, `bis` nicht vor `von`.
9. **Ablösen** geht für ein aktives UND ein erreichtes Ziel. Danach liefern Konto und Übersicht sofort `ziel = null`; der Verlauf zeigt das Ziel mit Status, `erreicht_am` und `abgeloest_am`.

Unverändert: alle übrigen Feldnamen, Aktionen, Standardwerte und Rechenregeln.

## 1. Datenmodell

`schule.ziel`: ein Datensatz je Ziel. Er bleibt immer gespeichert; es gibt kein DELETE.

| Feld | Bedeutung |
|---|---|
| `id`, `lernender_id`, `titel` (frei, höchstens 80 Zeichen) | |
| `status` | `aktiv` · `erreicht` (mit `erreicht_am`) · `abgeloest` (mit `abgeloest_am`) |
| `zieldatum`, `bedingungen` | `bedingungen` = [{schulart, klasse, prozent}] |
| `lerntage_woche` | 1–7, Standard 5 |
| `tempo_art` | `woche` \| `lerntag`, Standard **`woche`** |
| `tempo_lerntage` | 10 |
| `tempo_wochen` | 4 |
| `mindest_lerntage` | 3 |
| `schwelle_tage` | 5 |
| `wer`, `am`, `geaendert_am`, `geaendert_von` | angelegt/geändert |

- **Je Kind höchstens ein aktuelles Ziel** (Status `aktiv` oder `erreicht`); ein eindeutiger Index sichert das ab.
- **Neues Ziel:** Das bisherige wird `abgeloest`. Seine Einstellungen (Lerntage je Woche, Tempo, Schwelle) werden übernommen, solange sie nicht neu angegeben sind.
- **Erreicht:** wird beim Abruf automatisch erkannt (alle Bedingungen erfüllt). Status und Datum werden festgehalten.
  - Die Anzeige bleibt danach auf `geschafft`, auch wenn später wieder Etappen offen sind, bis der Lehrer ein neues Ziel setzt.
  - Ein erreichtes Ziel lässt sich nicht mehr ändern, nur ablösen.
- **Ändern** des aktiven Ziels (Datum, Bedingungen, Einstellungen) und neue oder geänderte **Pausen** wirken sofort auf die Rechnung.
- **Pausen** kommen aus der vorhandenen Tabelle `schule.pause` (I-10, eingetragen über `schule_notiz_setzen {pause}`). Es gibt keine zweite Liste.

## 2. Aktionen (Edge-Funktion `lernen-api`: in `AKTIONEN` ergänzen – nicht Teil dieses Pakets)

Alle Aktionen außer `schule_ziel_pflegen` nur für Eltern/Lehrer mit Zugriff auf das Kind. `schule_ziel_pflegen` darf auch das Kind, aber nur für sich selbst.

| Aktion | Felder | Ergebnis |
|---|---|---|
| `schule_ziel_setzen` | `lernender_id`, ohne `ziel_id` = **neues Ziel** (`zieldatum`, `bedingungen` Pflicht; `titel?`, `lerntage_woche?`, `tempo_art?`, `tempo_lerntage?`, `tempo_wochen?`, `mindest_lerntage?`, `schwelle_tage?`); mit `ziel_id` = **aktives Ziel ändern** (nur die angegebenen Felder) | `{ok, ziel_id, abgeloest (id des abgelösten Ziels), ziel}` |
| `schule_ziel_vorschau` | wie `schule_ziel_setzen`, dazu `pausen?` [{von, bis}] (ersetzt für die Vorschau die gespeicherten Pausen) | `{ok, vorschau: true, ziel}`; **schreibt nichts** |
| `schule_ziel_abloesen` | `lernender_id` | `{ok, abgeloest}`; Kind hat danach kein Ziel (`ziel` null) |
| `schule_ziel_lesen` | `lernender_id` | `{ok, ziel, verlauf[] (alle Ziele, neuestes zuerst), standard, pausen[]}` |
| `schule_ziel_pflegen` | `lernender_id` | `{ok, ziel}`; hält „erreicht“ fest, legt den Cache ab (Kind: Kind-Feld) |

Vorschlag Edge-Funktion:
```
schule_ziel_setzen:   ['lernender_id', 'ziel_id?', 'titel?', 'zieldatum?', 'bedingungen?', 'lerntage_woche?', 'tempo_art?', 'tempo_lerntage?', 'tempo_wochen?', 'mindest_lerntage?', 'schwelle_tage?'],
schule_ziel_vorschau: [… dieselben …, 'pausen?'],
schule_ziel_abloesen: ['lernender_id'],
schule_ziel_lesen:    ['lernender_id'],
schule_ziel_pflegen:  ['lernender_id'],
```

**Vorschau beim Eingeben:**
- Gleiche Eingabe-Prüfung (`schule.ziel_eingabe`) und gleiche Rechnung (`schule.ziel_rechnen_aus`) wie beim gespeicherten Ziel.
- Der Test prüft: gleiche Eingabe → gleiches Ergebnis (bis auf `ziel_id`/`gerechnet_am`/`erreicht_gesichert`), für neue Ziele und für Änderungen.
- Die App kann die Vorschau bei jeder Änderung im Formular abrufen und z. B. „nötig 1,4 Etappen je Lerntag, schafft gerade 1,1“ zeigen.

**Eingaberegeln** (sonst lesbare Fehlermeldung):
- `bedingungen`: 1–36 Einträge, frei wählbar, keine Bedingung ist Pflicht.
  - `schulart`: `gym_by`, `rs_by` oder `ib_myp`.
  - `klasse`: 5–10; bei IB 6–10 (MYP-Jahr = Klasse − 5).
  - `prozent`: 1–100.
  - Je Schulart und Klasse nur einmal.
- Kurzformen wie „Klassen 5–8 je 100 % in allen Schularten“ klappt die App selbst in Einzel-Bedingungen auf.
- Grenzen: `lerntage_woche` 1–7, `tempo_lerntage` 3–60, `tempo_wochen` 1–26, `mindest_lerntage` 1 bis `tempo_lerntage`, `schwelle_tage` 0–60.

## 3. Das Feld `ziel`

- **Kind:** `schule_konto.ziel` enthält nur die eingestellte Tempo-Art, ohne `prognosen` und ohne `wieder_offen`.
- **Lehrer:** `schule_uebersicht.lernende[].ziel` sowie `schule_ziel_lesen`/`_setzen`/`_vorschau` enthalten zusätzlich `prognosen.lerntag`,
  `prognosen.woche` und `wieder_offen` (bei einem erreichten Ziel: Zahl der inzwischen wieder offenen Etappen, sonst 0).

**Änderungen gegenüber Fassung 1:**
- Standard `tempo_art` ist jetzt `woche` (auch in `standard`).
- Neu im Lehrer-Feld: `wieder_offen` (Zahl).
- Neuer `grund`: `noch_kein_lerntag`.
- Bei `grund` = `zu_wenig_lerntage` oder `keine_landung` ist die Lage jetzt `hinterher` statt `keine_prognose`; `prognose_datum` bleibt null.
- Alle übrigen Feldnamen sind unverändert.
- Ohne aktuelles Ziel ist `ziel` = `null` (nichts anzeigen).

```json
{ "ziel_id": 12, "titel": "Klasse 5 fertig", "status": "aktiv", "zieldatum": "2027-01-31", "tempo_art": "woche",
  "prognose_datum": "2027-01-27", "tage_abstand": -4, "lage": "im_plan", "grund": null, "geschafft_am": null,
  "offene_etappen": 46, "wieder_offen": 0, "offene_etappen_teile": {"voll": 40, "teilweise": 6},
  "verbleibende_tage_ohne_pause": 50, "verbleibende_lerntage": 35.7, "noetig_je_lerntag": 1.3,
  "tempo": {"etappen_je_lerntag": 1.4, "etappen_je_woche": 7.0, "landungen": 14, "lerntage": 10, "von": "2026-11-17", "bis": "2026-12-01",
            "fenster": 10, "fenster_einheit": "lerntage", "tage_ohne_pause": null},
  "kalender": {"lerntage_woche": 5, "schwelle_tage": 5, "mindest_lerntage": 3, "pausen": [{"von": "2026-12-23", "bis": "2027-01-02"}]},
  "bedingungen": [
    {"schulart": "gym_by", "klasse": 5, "myp_jahr": null, "soll_prozent": 100, "ist_prozent": 93, "fluege": 13, "etappen_gesamt": 84,
     "etappen_gelandet": 78, "etappen_ziel": 84, "etappen_fehlen": 6, "ohne_pflicht": false, "erfuellt": false},
    {"schulart": "rs_by", "klasse": 6, "soll_prozent": 50, "ist_prozent": 55, "etappen_fehlen": 0, "erfuellt": true, "…": "…"}],
  "bedingungen_erfuellt": 1, "bedingungen_gesamt": 4, "bedingungen_ohne_pflicht": 0, "alle_erfuellt": false,
  "heute": "2026-12-01", "gerechnet_am": "2026-12-01T09:14:03Z", "stand_tag": "2026-12-01", "stand_heute": true, "regel": "…",
  "prognosen": { "lerntag": {"prognose_datum": "…", "tage_abstand": -4, "lage": "im_plan", "grund": null, "tempo": {"…": "…"}, "tage_ohne_pause_noetig": 33},
                 "woche":   {"prognose_datum": "…", "tage_abstand": 3, "lage": "im_plan", "grund": null, "tempo": {"…": "…"}, "tage_ohne_pause_noetig": 40} } }
```
(Zahlen erfunden.)

**`lage` und `grund`:**

| `lage` | Bedeutung | `grund` |
|---|---|---|
| `geschafft` | Ziel erreicht (`geschafft_am` = Datum, `status` = `erreicht`) | – |
| `schneller` | Prognose mehr als `schwelle_tage` vor dem Zieldatum | – |
| `im_plan` | Abstand höchstens ± `schwelle_tage` (Standard 5) | – |
| `hinterher` | Prognose mehr als `schwelle_tage` nach dem Zieldatum | – |
| `hinterher` (ohne `prognose_datum`) | keine Tage mehr bis zum Zieldatum | `keine_lerntage_mehr`; `noetig_je_lerntag` = null |
| `hinterher` (ohne `prognose_datum`) | Kind hat schon gelernt, braucht noch Etappen, aber es gibt kein Tempo | `zu_wenig_lerntage` (unter `mindest_lerntage` im Fenster) oder `keine_landung` (keine eigene Landung im Fenster) |
| `keine_prognose` | „noch keine Prognose“; `prognose_datum` = null | `noch_kein_lerntag` (ganz neues Kind ohne jeden Lerntag) oder `zu_weit` (über 1500 Tage) |

- Ist `lage` = `hinterher` und `prognose_datum` = null: „hängt hinterher – zurzeit kein Tempo“ zeigen, kein Datum.
- Bei `geschafft` zeigt die App keine offenen Etappen. `offene_etappen` kann nach einem erreichten Ziel > 0 sein.

**Anzeige** (Vorschlag):
- **Über der Landkarte:** „Ziel 31.01.: voraussichtlich fertig am 27.01. – im Plan“.
- **Zweite Zeile:** „Du brauchst 1,3 Etappen je Lerntag, du schaffst gerade 1,4.“ Werte aus `noetig_je_lerntag` und `tempo.etappen_je_lerntag`.
- **Farben:** `schneller` grün, `im_plan` neutral, `hinterher` orange; `keine_prognose` „noch keine Prognose“; `geschafft` „Ziel geschafft am …“.
- **Bedingungen:** „Gymnasium Kl. 5: 93 % von 100 %“; bei `ohne_pflicht` „– (keine Pflicht-Etappen, zählt als erfüllt)“; IB als „MYP-Jahr n“.
- **Lehrer-Übersicht:** eingestellte Prognose, darunter klein die andere aus `prognosen`. Bei `wieder_offen` > 0 Hinweis „geschafft, n Etappen wieder offen“.
  Verlauf über `schule_ziel_lesen`.
- **Vorlesetext:** „Ziel 31. Januar. Voraussichtlich fertig am 27. Januar, im Plan. Noch 46 Etappen, nötig 1,3 je Lerntag, zurzeit 1,4.“

## 4. Rechenregeln (begründet)

1. **Ist-Prozent je Bedingung** = `schuljahr_stand.schularten[schulart].klassen[klasse].prozent` (SJ-S3 Fassung 2).
   - Gezählt werden die Etappen der Pflicht-Flüge der Klasse im Lehrplan dieser Schulart. Fertige Flüge zählen vollständig.
   - Der Test vergleicht beide Werte.
2. **Erfüllt**, wenn gelandet ≥ ⌈Soll % × Etappen gesamt⌉.
   - `etappen_fehlen` = ⌈Soll % × gesamt⌉ − gelandet, mindestens 0. Aufgerundet, also eher eine Etappe mehr.
   - Eine Klasse ohne Pflicht-Etappen gilt als erfüllt (`ohne_pflicht`).
3. **Offene Etappen** (eine Etappe = Einheit + Lernziel; ein Flug, der in mehreren Schularten/Klassen vorkommt, zählt EINMAL):
   - a) Bedingungen mit 100 %: alle offenen Etappen der Vereinigung ihrer Flüge (`voll`).
   - b) Bedingungen unter 100 %:
     - Lücke minus die offenen Etappen ihrer Flüge, die schon in a) stehen.
     - Die Reste werden addiert (konservativ: Teil-Bedingungen teilen sich keine Etappen).
     - Die Summe ist begrenzt auf die übrigen offenen Etappen ihrer Flüge (`teilweise`).
   - Für reine 100-%-Ziele ist das genau. Bei Teilzielen ist die kleinste Zahl ein Optimierungsproblem; die Regel unterschätzt nie.
   - Prüfung: Das Ergebnis liegt zwischen der größten Einzel-Lücke und der Summe der Lücken.
4. **Kalender:**
   - Jeder Kalendertag außerhalb der Pausen zählt als n/7 Lerntag (n = `lerntage_woche`). Kein Wochentag muss festgelegt werden.
   - Begründung: Die Familie ist auf Reisen, feste Wochentage passen nicht. Für die Prognose ist nur die Menge je Woche wichtig.
   - `verbleibende_lerntage` = Tage ohne Pause von **heute** bis einschließlich Zieldatum × n/7 (eine Nachkommastelle).
   - `noetig_je_lerntag` = offene Etappen ÷ (Tage ohne Pause × n/7), eine Nachkommastelle.
5. **Lerntag (Messung)** = Tag mit mindestens einem Versuch (`schule.lerntag`).
   - Dieselbe Zählung wie „Lernt“, Wiederholungs-Abstände und Nachtests.
   - Üben ohne Landung bremst das Tempo; das ist ehrlich.
6. **Landung** = eigene Landung:
   - Die Karte sitzt, ist nicht gesetzt („kann schon“ zählt nicht), hat `landung_art`, und `landung.am` = `sitzt_am`.
   - „Sitzt wieder!“ nach dem Nachbessern zählt mit.
   - Grenze der Daten: Je Etappe gibt es nur die letzte Landung. Eine Etappe, die im Fenster landete und jetzt wieder offen ist, zählt nicht.
7. **Tempo:** Einstellung `tempo_art`; beide Arten werden immer gerechnet.
   - `lerntag`: Landungen an den letzten `tempo_lerntage` Lerntagen ÷ Zahl dieser Lerntage → je Woche = × n.
   - `woche`: Landungen in den letzten `tempo_wochen` × 7 Kalendertagen (Pausentage ausgenommen) ÷ (Tage ohne Pause ÷ 7). Ausgefallene Tage zählen als null.
   - **Prognose** (beide Arten): je Tag ohne Pause schafft das Kind „je Woche ÷ 7“. Prognose = der k-te Tag ohne Pause ab heute, mit k = ⌈offen ÷ (je Woche ÷ 7)⌉.

## 5. Laufzeit, Neuberechnung, Schreiben (Fassung 4)

- **Lesen** (`schule_konto`, `schule_uebersicht`, `schule_ziel_lesen`) über `schule.ziel_abruf`:
  - STABLE; liest nur das abgelegte Ergebnis des aktuellen Ziels (`ziel_cache.ziel_id` = aktuelles Ziel);
  - rechnet nicht, schreibt nicht, behauptet keine Aktualität (`gerechnet_am`, `stand_heute`);
  - im Nachbau etwa 2–3 ms je Kind.
- **Rechnen und Ablegen** nur über `schule.ziel_pflegen`:
  - Sperre des Lernenden (gleiche Sperre wie Setzen/Ablösen); Ziel nach der Sperre lesen;
  - Rechnung in einer Anweisung (ein Snapshot);
  - „erreicht“ festhalten (nur aus `aktiv`); Ergebnis mit `gerechnet_am`/`stand_tag` ablegen.
  - Im Nachbau 150–210 ms.
- **Aufrufer:** `schule_ziel_setzen` und `api.schule_ziel_pflegen` (Kind für sich, Eltern/Lehrer).
  - **Entscheidung:** Das Kind löst die Pflege über diese eigene, schreibende Aktion aus. Konto und Übersicht (STABLE) schreiben nie.
- **Keine unvollständige Invalidierung möglich**, weil es keine Invalidierung gibt. Jede Änderung irgendwo in der Rechenkette wirkt beim nächsten Pflegen.
- **Getestet:** Eine Berichtigung von `aufgabe.variante_gruppe` macht über karte_sicher → thema_stufe komplett ein Ziel erreicht – beim nächsten Pflegen. Ebenso ein paralleler Commit während einer Pflege.

## 6. Was die App ändern müsste (nur beschrieben)

1. Edge-Funktion `lernen-api`: fünf Aktionen ergänzen (Abschnitt 2).
2a. `schule_ziel_pflegen` aufrufen, wie in Abschnitt 0b beschrieben: nach einer Landung; beim Öffnen der Karte, wenn `stand_heute` = false oder `wird_berechnet`; in der Lehrer-Übersicht, wenn `stand_heute` = false; nach einer Pausen-Änderung. Danach das gelieferte `ziel` anzeigen.
2. Reisekarte des Kindes (oberhalb der Karte): Zeile aus `schule_konto.ziel`; nichts anzeigen bei `null`.
3. Lehrer-Übersicht je Kind: `ziel` aus `schule_uebersicht.lernende[]`, beide Prognosen.
4. Lehrer-Formular „Ziel“ je Kind:
   - Titel, Zieldatum;
   - Bedingungen als Tabelle Schulart × Klasse mit Prozent, mit Kurzwahl;
   - Lerntage je Woche, Tempo-Art, Fenster, Schwelle;
   - Live-Vorschau über `schule_ziel_vorschau`;
   - Speichern, „Ziel ablösen“, Verlauf;
   - Link zum bestehenden Pausen-Formular.

## 7. Entscheidungen des Nutzers (01.12., „alle wie empfohlen“)

1. **Standard-Tempo-Art `woche`:** ausgefallene Tage zählen als null.
2. **Tempo aus allen eigenen Landungen** (nicht nur Ziel-Flüge).
3. **Teil-Bedingungen bei Überschneidung:** konservativ addiert.
4. **Kein Tempo bei einem Kind, das schon gelernt hat und noch Etappen braucht:** `hinterher` ohne Prognose-Datum (`grund` `zu_wenig_lerntage` bzw. `keine_landung`). Ganz neues Kind ohne Lerntag: `keine_prognose` (`noch_kein_lerntag`).
5. **Erreichtes Ziel:** Das Kind-Feld bleibt `geschafft`. Das Lehrer-Feld zeigt zusätzlich `wieder_offen`.
