# ZD-S3 „Zieldatum mit festem Grundtempo“ – Schnittstelle

Stand 03.12.2026, Fassung 3 (nach Gegenprüfung 1361) · Zweig `helfer-zd-s3` (ab lernen-app 3febc093).

**Reihenfolge: App 0.99.3 zuerst live, dann ZD-S3.** Die ausgelieferte 0.99.2 zeigt nach ZD-S3 das Prognose-Datum aus dem Grundtempo und liest daneben das gemessene Tempo als „zurzeit“; das passt nicht zusammen. Erst 0.99.3 unterscheidet über `prognose_art`.

**Vor dem Einspielen einzutragen:** die Fingerabdrücke der Bedingungen der zwei belegten Ziele. Sie stehen als Konstanten `BEDINGUNGEN_MD5_ZIEL_1/_2` oben in `tools/tests/zd_s3_einspielen.py`; im Paket sind es die ersten Zeilen nach `declare`: `c_bedingungen_md5_ziel_1/_2`. Gelesen werden sie mit:
```sql
select id, lernender_id, md5(bedingungen::text) from schule.ziel where id in (1, 2) order by id;
```
Solange der Platzhalter `BITTE_EINTRAGEN` steht, brechen Paket und Probe sofort mit klarer Meldung ab.
**Eingetragen (Werkstatt, 03.12., live gelesen):**
- Ziel 1 / Kind 1: `3c39dc9161dc5029369b8719b670236e`
- Ziel 2 / Kind 2: `a7974eec0bade6b60d996927148fd1e5`

Der Test erzeugt sich seine Varianten selbst über `--variante MD5_1 MD5_2 VERZEICHNIS`. Sie gehen nur in ein temporäres Verzeichnis:
- Platzhalter;
- Fingerabdrücke der Nachbau-Ziele;
- Fingerabdruck passt nicht.

Zusätzlich prüft er, dass die ausgelieferten Dateien genau diese zwei Werte und keinen Platzhalter enthalten.

**Änderungen gegenüber Fassung 2:**
- Die Ablaufregel gilt unabhängig vom Grundtempo, auch ohne Ankunftsdatum.
- Die belegten Werte sind an die Paare Ziel/Kind 1/1 und 2/2 und an die Bedingungen gebunden.
- Neues Feld `grundtempo.nicht_bestimmbar_weil`.
- `tempo_seit_start` ist eine Zahl.
- Neues Feld `prognosen.grundtempo.jenseits_horizont`.

**Änderungen gegenüber Fassung 1:**
- `tempo` bleibt das gemessene Tempo wie bisher (kompatibel mit ausgelieferten Clients). Das Grundtempo kommt getrennt in `grundtempo`, gekennzeichnet durch `prognose_art: 'grundtempo'`.
- Ein abgelaufenes, nicht erreichtes Ziel ist immer `hinterher` (`zieldatum_vorbei`), vor dem Schwellenvergleich.
- Die zwei bestehenden Ziele bekommen die belegten Anfangsdaten statt des Bestands am Einspieltag.
- Migration `supabase/migrations/20261221_zd_s3_grundtempo.sql`, nicht eingespielt. Sie ist identisch mit `tools/tests/aus/zd_s3_einspielen.sql`.
- Probe: `tools/tests/aus/zd_s3_probe.sql`. md5-Abfrage: `tools/tests/aus/zd_s3_md5_lesen.sql`.
- Erzeuger: `tools/tests/zd_s3_einspielen.py`. Test: `tools/tests/zd_s3_test.py`.
- Setzt ZD-S2 voraus (`20261215_zd_s2_start_tag.sql`). Die Grundlagen stehen in `zd-s1-schnittstelle.md`.

## Entscheidung des Nutzers (02.12.)
- **Grundtempo:** Jedes Ziel hat ein festes Grundtempo in Etappen je Lerntag. Es ist das Tempo, das am Starttag nötig war: offene Etappen am Start ÷ verfügbare Lerntage bis zum Zieldatum.
- **Voraussichtliches Enddatum:**
  - offene Etappen jetzt ÷ Grundtempo = noch nötige Lerntage;
  - diese werden ab heute über den Lerntage-Kalender gezählt (`lerntage_woche`, Pausen wie bisher).
- **Gemessenes Tempo:** Es bestimmt das Datum nicht mehr. Es bleibt als Information für Eltern/Lehrer (Tempo seit dem Start).
- **Keine Anlaufzeit:** Die Prognose gilt ab dem ersten Tag. `gestartet`, `keine_landung` und `keine_landung_im_fenster` entfallen für die Hauptanzeige.
- **Neue Etappen** erhöhen die offenen Etappen und schieben das Datum nach hinten. Das ist gewollt.

## Rechnung (`schule.ziel_rechnen_aus`)
- **Grundtempo** `g` = `grund_offen` ÷ `grund_lerntage`, mit `grund_lerntage` = Tage ohne Pause von `grund_tag` bis einschließlich Zieldatum × n/7 (n = Lerntage je Woche).
  - Das ist dieselbe Rechnung wie `noetig_je_lerntag` am Tag der Bestimmung.
  - Gespeichert wird der ungerundete Wert.
- **Noch nötige Lerntage** `L` = offene Etappen jetzt ÷ g (Feld `lerntage_noetig`, eine Nachkommastelle).
- **Prognose:** Jeder Tag ohne Pause zählt n/7 Lerntag. Benötigt werden k = ⌈L ÷ (n/7)⌉ Tage ohne Pause.
  - Prognose = der k-te Tag ohne Pause ab heute (heute zählt mit).
  - Gerundet wird auf ganze Tage: Ein angebrochener Tag zählt als ganzer.
  - Folge: Am Tag der Bestimmung liegt die Prognose genau auf dem letzten Tag ohne Pause bis zum Zieldatum, also auf dem Zieldatum selbst, wenn es kein Pausentag ist. Die Lage ist dann `im_plan`.
- **Lage**, in dieser Reihenfolge:
  1. erreichtes Ziel: `geschafft`;
  2. **Zieldatum vorbei** (vor heute) und nicht erreicht: immer `hinterher`, Grund `zieldatum_vorbei`. Das gilt **unabhängig vom Grundtempo** (Gegenprüfung 1361) und auch innerhalb der Schwelle (1359).
     - Das Ankunftsdatum steht da, wenn es berechenbar ist; sonst ist `prognose_datum` null (kein Grundtempo oder jenseits von 1500 Tagen).
     - Getestet:
       - Zieldatum gestern, Prognose heute, Abstand +1;
       - Ziel mit durchgehender Pause bis zum Zieldatum, nach Ablauf gepflegt;
       - positives Grundtempo, abgelaufen, Prognose jenseits des Horizonts.
     - Der Zweitlauf des Pakets besteht in allen drei Fällen;
  3. Grundtempo nicht bestimmbar: `keine_prognose`, Grund `kein_grundtempo`;
  4. mehr als 1500 Tage: `keine_prognose`, Grund `zu_weit`;
  5. sonst Vergleich mit `schwelle_tage` (Standard 5): `schneller` (mehr als die Schwelle davor), `hinterher` (mehr als die Schwelle danach), sonst `im_plan`.
  - Liegt das Zieldatum heute, ist es noch nicht abgelaufen; dann gilt der Schwellenvergleich.
- **Zieldatum vorbei:** `noetig_je_lerntag` ist wie bisher null, `keine_lerntage_bis_ziel` ist true. `keine_lerntage_mehr` kommt in der Hauptanzeige nicht mehr vor.
- **Wirkung von Lernen und Inhalt:** Was das Kind landet, senkt die offenen Etappen und zieht das Datum vor. Wieder offene oder neue Etappen schieben es nach hinten. Eine neue Pause schiebt es um ihre Tage nach hinten.

## Wann das Grundtempo bestimmt wird (gespeichert)
- **Neu bestimmt** wird es aus dem Stand von jetzt, beim Setzen in `schule_ziel_setzen` (Antwort `grund_neu: true`):
  - neues Ziel;
  - `neu_zaehlen: true`;
  - geändertes Zieldatum;
  - geänderte Bedingungen;
  - geänderte Lerntage je Woche.
- **Nicht neu bestimmt** bei: Titel, `schwelle_tage`, `tempo_art`, Fenstergrößen, Pausen.
- **Vorschau:** dieselbe Regel, ohne zu speichern (`grund_neu`). Bei einem neuen Ziel liefert die Vorschau dasselbe Grundtempo und dieselbe Prognose wie das Setzen (getestet).
- **Nicht bestimmbar:** bis zum Zieldatum kein Tag ohne Pause, oder beim Setzen schon alles erreicht. Dann gilt:
  - gespeichert: `grund_tag` gesetzt, `grund_tempo` = null;
  - geliefert: `grundtempo.etappen_je_lerntag` = **null** und `grundtempo.nicht_bestimmbar_weil` = `keine_lerntage_bis_ziel` (beim Festlegen lagen keine Lerntage bis zum Ziel) oder `nichts_offen` (beim Festlegen war nichts offen);
  - das ist **historisch**, getrennt von `keine_lerntage_bis_ziel` auf oberster Ebene, das den **heutigen** Zustand beschreibt;
  - Lage `keine_prognose` / `kein_grundtempo`, nach Ablauf `hinterher` / `zieldatum_vorbei`;
  - Abhilfe: Zieldatum ändern oder `neu_zaehlen`.

## Datenmodell
Vier neue Spalten in `schule.ziel`, nullable. Es gibt kein DROP und keine Änderung der Prüfregel `ziel_tempo`.

| Spalte | Bedeutung |
|---|---|
| `grund_tempo` numeric | Grundtempo, Etappen je Lerntag (ungerundet); null = nicht bestimmbar |
| `grund_offen` int | offene Etappen am Tag der Bestimmung |
| `grund_lerntage` numeric | Lerntage von `grund_tag` bis zum Zieldatum (2 Nachkommastellen) |
| `grund_tag` date | Tag der Bestimmung (Zone des Kindes); null = noch nicht bestimmt (dann rechnet die Funktion aus dem Stand von heute, z. B. in der Vorschau) |

**Warum kein neuer Wert `tempo_art = 'fest'`:** Die Prüfregel `ziel_tempo` erlaubt nur `lerntag` und `woche`. Sie zu ändern bräuchte ein DROP CONSTRAINT, und das ist nicht erlaubt. Deshalb gilt das Grundtempo für **alle** Ziele („immer“). `tempo_art` wählt nur noch, welches gemessene Tempo in `tempo` steht (wie bisher) und welche gemessene Prognose die Lehrer-Ansicht zuerst zeigt.

## Felder (Änderungen am Feld `ziel`)
- **Aus dem Grundtempo** (Kind und Lehrer): `prognose_datum`, `tage_abstand`, `lage`, `grund`.
- **`tempo` bleibt das gemessene Tempo wie bisher** (Gegenprüfung 1359): `tempo` = `prognosen[tempo_art].tempo`, also `{etappen_je_lerntag, etappen_je_woche, landungen, lerntage, von, …}` seit dem Start. Ausgelieferte Clients, die es als „du“/„zurzeit“ beschriften, sagen damit weiter das Richtige.
- **Neue Felder:**
  - `prognose_art: 'grundtempo'`: Kennzeichen, dass Prognose und Lage aus dem Grundtempo stammen. Fehlt es, ist es der alte Server;
  - `grundtempo` = `{etappen_je_lerntag (6 Nachkommastellen, null wenn nicht bestimmbar), offen_am_start, lerntage, tag, gespeichert, nicht_bestimmbar_weil}`;
  - `lerntage_noetig` (noch nötige Lerntage bei Grundtempo).
- **Nur im Lehrer-Feld** (`prognosen` wird beim Kind entfernt, wie bisher):
  - `prognosen.grundtempo` = `{prognose_datum, tage_abstand, lage, grund, jenseits_horizont, grundtempo, lerntage_noetig, tage_ohne_pause_noetig, tempo_seit_start}`;
  - `tempo_seit_start` ist **eine Zahl oder null**: eigene Landungen seit dem Start ÷ Lerntage seit dem Start, 1 Nachkommastelle; null ohne Lerntag seit dem Start.
    - Getrennt vom Fensterwert `tempo.etappen_je_lerntag`: letzte n Lerntage bzw. Wochen, ebenfalls nur ab dem Start.
    - Die Grundlage steht in `seit_start` (`landungen`, `lerntage`);
  - `prognosen.lerntag` und `prognosen.woche` bleiben wie in ZD-S2 (nur Information).
- **Unverändert:** `noetig_je_lerntag`, `seit_start`, `offene_etappen`, `kalender`, `bedingungen`, `start_tag`.
- **Weitere Antworten:**
  - `schule_ziel_setzen` und `schule_ziel_vorschau` liefern `grund_neu`.
  - `schule_ziel_lesen.verlauf[]` liefert `grund_tempo`, `grund_offen`, `grund_lerntage` und `grund_tag`.

Beispiel (Zahlen wie Kind 1, Bestand erfunden):
```json
{"lage": "schneller", "prognose_datum": "2027-02-19", "tage_abstand": -9, "grund": null, "prognose_art": "grundtempo", "lerntage_noetig": 57.3,
 "tempo": {"etappen_je_lerntag": 1.5, "etappen_je_woche": 7.5, "landungen": 6, "lerntage": 4, "von": "2026-12-02", "…": "…"},
 "grundtempo": {"etappen_je_lerntag": 2.233708, "offen_am_start": 142, "lerntage": 63.57, "tag": "2026-12-02", "gespeichert": true},
 "noetig_je_lerntag": 2.1, "offene_etappen": 128, "start_tag": "2026-12-02",
 "prognosen": {"grundtempo": {"…": "…", "jenseits_horizont": false, "tempo_seit_start": 1.5},
               "woche": {"…": "…"}, "lerntag": {"…": "…"}}}
```

## Anzeige und Vorlesen (für den App-Helfer)
| | ausgelieferte App 0.99.2 (kennt `prognose_art` nicht) | App 0.99.3 (`prognose_art = 'grundtempo'`) |
|---|---|---|
| Stempel/Kopf | zeigt das Prognose-Datum, jetzt aus dem Grundtempo, ohne Hinweis darauf | „Voraussichtlich fertig am {prognose_datum} – {lage}“, dazu klein „bei {grundtempo.etappen_je_lerntag, 1 Nachkommastelle} Etappen je Lerntag (Plan seit {grundtempo.tag})“ |
| Zweite Zeile | „nötig {noetig_je_lerntag}, zurzeit {tempo.etappen_je_lerntag}“: liest das gemessene Tempo als „zurzeit“ **neben** einem Datum, das nicht mehr daraus folgt. Deshalb **App 0.99.3 zuerst live** | „Plan: {grundtempo} je Lerntag · bisher: {tempo.etappen_je_lerntag} je Lerntag“ (bisher nur, wenn > 0) |
| Lage `gestartet` | kommt in der Hauptanzeige nicht mehr vor (keine Anlaufzeit) | – |
| `hinterher` + `zieldatum_vorbei` | „hinterher“, mit Datum oder ohne | „Zieldatum vorbei – voraussichtlich fertig am …“; ohne `prognose_datum`: „Zieldatum vorbei“ |
| `keine_prognose` + `kein_grundtempo` | „noch keine Prognose“ | je nach `grundtempo.nicht_bestimmbar_weil`: „keine Prognose – beim Festlegen lagen bis zum Zieldatum keine Lerntage“ bzw. „… war nichts offen“ |

- **Vorlesen, neue App:** „Ziel {Zieldatum}. Voraussichtlich fertig am {prognose_datum}, {lage}. Plan {Grundtempo} Etappen je Lerntag, bisher {tempo}.“
- **Vorlesen, App 0.99.2:** unverändert („… voraussichtlich fertig am X … zurzeit Y je Lerntag“). Das Datum stammt dann aus dem Grundtempo, Y ist gemessen. Deshalb gilt die Reihenfolge App zuerst.
- **Lehrer-Ansicht, neu:** „Grundtempo {grundtempo.etappen_je_lerntag} (= {offen_am_start} Etappen ÷ {lerntage} Lerntage, bestimmt {tag})“; darunter „seit Start: {prognosen.grundtempo.tempo_seit_start} je Lerntag ({seit_start.landungen} gelandet an {seit_start.lerntage} Lerntagen)“, nur wenn die Zahl nicht null ist.
- **Unterscheidung alt/neu:** nur über `prognose_art`; die Feldnamen von `tempo` sind unverändert.

## Frisch gerechnet? (Stand heute)
- **Beim Lesen wird nicht gerechnet.** Konto, Übersicht und `schule_ziel_lesen` liefern das zuletzt **gepflegte** Ergebnis aus `schule.ziel_cache`, mit `gerechnet_am`, `stand_tag` und `stand_heute` (ZD-S1 Fassung 4). Eine gespeicherte Prognose gibt es also, als Cache.
- **Frisch gerechnet** wird bei jedem `schule_ziel_pflegen`, beim Setzen und in der Vorschau. Gespeichert ist nur das Grundtempo, nie das Datum.
- **Die App pflegt** (lernen.js, `lernZdPflegen`):
  - **nach einer Landung:** Zeile 5126, wenn die Antwort `karte.sitzt` neu wahr meldet und das Konto ein Ziel hat;
  - **beim Öffnen der Reisekarte:** wenn `stand_heute` = false oder `wird_berechnet`;
  - **in der Lehrer-Übersicht:** wenn `stand_heute` = false;
  - **nach dem Speichern oder Löschen einer Pause.**
- **Folge:** Nach jeder Landung steht das neue Datum sofort da. Neue Inhalte (mehr Etappen) wirken erst bei der nächsten Pflege, spätestens am nächsten Ortstag beim Öffnen der Karte.
- **Vorschlag:** Das kann so bleiben. Wer es strenger will, lässt die App auch beim Öffnen der Karte am selben Tag pflegen; Kosten im Nachbau rund 150–200 ms je Kind.

## Vorhandene Ziele beim Einspielen (Gegenprüfung 1359: belegte Anfangsdaten)
- Für die zwei bestehenden Ziele übernimmt das Paket ausdrücklich die belegten Anfangsdaten, nicht den Bestand am Einspieltag. Nach LUECKEN58 oder weiterem Lernen gingen die bestätigten Werte sonst verloren:

  | | Bestimmungstag | offen am Start | Tage ohne Pause × 5/7 | Grundtempo | App zeigte |
  |---|---|---|---|---|---|
  | Kind 1 | 2026-12-02 | 142 | 89 → 63,57 | 142 × 7 ÷ 445 = 2,233708 | 2,2 |
  | Kind 2 | 2026-12-02 | 166 | 89 → 63,57 | 166 × 7 ÷ 445 = 2,611236 | 2,6 |

- **Gebunden an die konkreten Paare** (Gegenprüfung 1361): Ziel-ID 1 / Kind-ID 1 → 142 und Ziel-ID 2 / Kind-ID 2 → 166. Die Sortierposition spielt keine Rolle.
- **Übernommen wird nur, wenn** die aktuellen Ziele genau diese zwei sind und jedes:
  - aktiv ist, mit `start_tag` 02.12.2026;
  - das Zieldatum 28.02.2027 und 5 Lerntage je Woche hat;
  - Bedingungen mit dem eingetragenen Fingerabdruck hat (`md5(bedingungen::text)`).
- **Sonst Abbruch mit klarer Meldung** (Ziel-ID, Kind-ID und was abweicht). Es wird nichts still neu gerechnet. Das gilt bei:
  - ersetztem oder abgelöstem Ziel;
  - einem weiteren Ziel;
  - einem passenden Ziel für ein anderes Kind;
  - geänderten Bedingungen;
  - anderem Zieldatum.
- Die Probe nennt je Kind-ID: Grundtempo, offen am Start und den heutigen Bestand.
- Die Prognose rechnet danach mit dem jeweils aktuellen offenen Bestand.
- Neue Ziele rechnen weiter aus dem Stand beim Anlegen.

## Was die App ändern müsste (nur beschrieben)
1. Neue Anzeige nach der Tabelle „Anzeige und Vorlesen“, erkannt an `prognose_art = 'grundtempo'`. Alte Clients brauchen nichts.
2. Lehrer-Ansicht: Grundtempo und Tempo seit dem Start, wie oben.
3. Edge-Funktion: keine Änderung nötig.

## Offene Fragen
1. **Grundtempo speichern** (so gebaut: vier Spalten) **oder jedes Mal aus dem Startstand herleiten?**
   - Herleiten ginge nicht verlässlich (siehe „Vorhandene Ziele“).
   - Neu bestimmt wird bei neuem Ziel, `neu_zaehlen`, Zieldatum, Bedingungen und Lerntagen je Woche.
   - Sollen auch **Pausen-Änderungen** neu bestimmen? So gebaut: nein, eine Pause schiebt das Datum.
2. **Bestehende zwei Ziele:** belegte Anfangsdaten, gebunden an Ziel/Kind 1/1 und 2/2 und an die Bedingungen (1359/1361, gebaut). Offen sind nur die zwei Fingerabdrücke, die die Werkstatt einträgt.
3. **Rundung:** Ein angebrochener Lerntag-Bruchteil zählt als ganzer Tag ohne Pause (Aufrunden, wie bisher bei der Tempo-Prognose). So liegt das Datum am Bestimmungstag genau auf dem Zieldatum.
   - Alternative: kaufmännisch runden. Dann wäre das Datum am Bestimmungstag gelegentlich einen Tag früher.
4. **Lage:** Vergleich Prognose gegen Zieldatum mit `schwelle_tage` (so gebaut, Standard 5): `schneller`/`im_plan`/`hinterher`. Bleibt die Schwelle bei 5 Tagen?
5. **`tempo_art` `woche`/`lerntag`:** Als Prognose-Art wirken sie nicht mehr; sie bleiben wählbar und bestimmen nur die zuerst gezeigte gemessene Prognose in `prognosen`.
   - Vorschlag: im Formular ausblenden und später zusammen mit `tempo_lerntage`, `tempo_wochen` und `mindest_lerntage` entfallen lassen (eigener Schritt, ohne DROP vorerst nur ignorieren).
6. **Zieldatum vorbei:** immer `hinterher` mit Prognose-Datum und Grund `zieldatum_vorbei` (so gebaut). Früher gab es kein Datum (`keine_lerntage_mehr`).

## ZD-S3b: Grundtempo aus dem offenen Bestand beim Setzen des Ziels (Berichtigung, Stand 03.12.)
**Befund (Werkstatt, korrigiert):**
- Die belegten Werte 142/166 sind **beides Abendwerte** des 02.12.
- Die Ziele wurden am 02.12. um 00:24 Ortszeit gesetzt (`ziel.am`), vor jedem Lernen des Tages.
- **Entscheidung des Nutzers:** Basis ist der offene Bestand zum Zeitpunkt des Setzens, für **beide** Kinder.

**Lese-Abfrage** `tools/tests/aus/zd_s3b_startstand_lesen.sql` (nur SELECT, rechnet ohne Annahmen der Werkstatt)
- **Ausgabe je Ziel:**
  - `offen_jetzt` (Kontrolle: = Feld `ziel.offene_etappen`);
  - `seit_setzen_gelandet`: jede seit `ziel.am` gelandete Etappe des Kindes mit `zaehlt` und `warum` (`zaehlt`, `flug_seither_per_flugtest_gutgeschrieben`, `flug_schon_vorher_gutgeschrieben`, `flug_nicht_pflicht_im_ziel`);
  - `gutschrift_seit_setzen` (Flüge, die seither per Flugtest erstmals gutgeschrieben wurden, mit Etappenzahl und damals sitzenden Etappen);
  - **`offen_beim_setzen`** und das Grundtempo ungerundet;
  - zum Vergleich `offen_alte_lesart` (Gutschrift als schon vorher vorhanden angenommen).
- **Regel:** dieselbe „offen“-Regel wie `ziel_rechnen_aus`. Je Pflicht-Flug gilt „gelandet beim Setzen“:
  - **seither per Flugtest gutgeschrieben** (`testsitzung.flug_geschafft`, letzte Antwort der Sitzung nach `ziel.am`): nur die damals sitzenden Etappen;
  - **schon vorher gutgeschrieben** (Stufe „wiederholung“): alle Etappen; Landungen darin zählen nicht;
  - **sonst:** gelandet jetzt − eigene Landungen (auch „kann schon“) seit `ziel.am`.
- **Wie ein bestandener Flugtest „offen“ verändert:**
  - Wird ein Flug durch den Flugtest erstmals fertig (Stufe „wiederholung“), zählt er ab da mit **allen** Etappen als gelandet (SJ-S3), auch mit den noch nicht gelandeten Pflicht- und Kür-Etappen.
  - „offen“ sinkt also beim Flugtest auf einmal um alle bis dahin offenen Etappen des Flugs, zusätzlich zu den vorher geübten Landungen.
  - Die Rückrechnung nimmt diese Gutschrift ganz zurück: Damals zählten nur die damals sitzenden Etappen.
  - Darum ist bei Kind 2 (Einheit 93: Landungen am 01. und 02.12., Flugtest danach) mehr als die vier Landungen des 02.12. zurückzurechnen.
  - Die Abfrage weist die Gutschrift getrennt aus.
- **Nicht rückrechenbar:**
  - seither wieder geöffnete Etappen (`karte_stand` kennt je Etappe nur die letzte Landung);
  - seither geänderte Inhalte;
  - Stufenwechsel ganzer Flüge über „kann schon“ (Route).
  - Flugtest-Sitzungen von vor dem AB-S-Nachtrag (`flug_geschafft` leer) gelten als vorher. Sie liegen alle vor dem 20.11., also vor dem Setzen.

**Ergebnis an der echten Datenbank (03.12.)**

| | offen jetzt | offen beim Setzen | Grundtempo | Rückrechnung |
|---|---|---|---|---|
| Ziel 1 / Kind 1 | 142 | **147** | 2,312360 | 5 zählende Landungen in Einheit 41; 1 Landung in Einheit 1 zählt nicht (Flug schon vorher gutgeschrieben); Einheit 44 wurde seither gutgeschrieben, damals saßen aber schon alle 14 Etappen, also ohne Wirkung |
| Ziel 2 / Kind 2 | 165 | **171** | 2,689888 | 5 Landungen in Einheit 93 und 1 in Einheit 21 (`ein_schritt`) |

- Bei Kind 2 sind es 6 statt 5, weil die Landung in Einheit 21 nach dem Abendwert 166 kam: 171 = 166 + 5, und 165 = 171 − 6.

**Warum bei Kind 2 fünf Etappen in Einheit 93 zurückgerechnet werden, obwohl eine davon Kür ist**
- In einem noch nicht gutgeschriebenen Pflicht-Flug zählen für „offen“ **alle** Etappen des Flugs, Pflicht und Kür. So rechnet SJ-S3 den Hauptring: `etappen` = alle Lernziele des Flugs, `gelandet` = gelandete Etappen.
  - Die Pflichtliste der Schulart wirkt nur auf die getrennten Felder `etappen_pflicht`/`gelandet_pflicht`, nicht auf „offen“ des Ziels.
- Einheit 93 hat 8 Etappen. Beim Setzen saßen 3, offen waren also 5, darunter `drachen_raute` (Kür).
- Danach landete Kind 2 genau diese 5 (4 Pflicht und 1 Kür) und bestand den Flugtest. Die Gutschrift zählt den Flug mit allen 8 Etappen.
- Die Rückrechnung setzt den Flug auf die 3 damals sitzenden zurück; das ergibt 5 Etappen mehr offen.
- Eine Kür-Landung senkt „offen“ also genauso wie eine Pflicht-Landung, solange der Flug nicht gutgeschrieben ist.

**Berichtigungspaket** `zd_s3b_einspielen.sql` mit Probe `zd_s3b_probe.sql` (Umbau nach Gegenprüfung 1365 und dem Abbruch nach LUECKEN58)
- **Anlass:**
  - Die Live-Probe nach LUECKEN58 brach ab: „nachgerechneter Bestand beim Setzen 152 statt eingetragen 147 / 175 statt 171“. Die Nachrechnung nahm den **heutigen** Etappen-Katalog; die 5 neuen Etappen (44 zahlenfolge, 67 verhaeltnis, 304 graph und faktor, 93 herleiten) gab es beim Setzen noch nicht.
  - Werkstatt-Urteil 1365: NEIN zum Einspielen, weil Sperren fehlten (gleichzeitiges Setzen) und der Cache-Vergleich nicht NULL-sicher war.
- **Startwerte belegt (1365):** 147 und 171 sind vom Prüfer live bestätigt.
  - Ziel 1: Einheit 41 damals 1 von 7 gelandet, Einheit 44 14 von 14.
  - Ziel 2: Einheit 93 damals 3 von 8 gelandet, erster erfolgreicher Flugtest nach dem Setzen.
  - Gesetzt 2026-12-01 13:54 UTC (02.12. 00:24 Ortszeit).
  - Grundtempo 147 ÷ 63,57 = 2,312360 und 171 ÷ 63,57 = 2,689888. Die Belege stehen im Kopf von Paket und Erzeuger.
- **Kein belastbarer Zeitpunkt je Etappe:** Etappen stehen in `einheit.inhalt->'etappen'`, ohne Anlage- oder Freigabezeitpunkt. Aufgaben und Lernkarten haben keinen verlässlichen Erstnachweis: Lernkarten gibt es erst nach dem ersten Lernen. Die Nachrechnung ist deshalb **kein Abbruchgrund mehr, nur Plausibilität**:
  - **heute nachgerechnet** mit Differenz zum Startwert (live erwartet +5/+4);
  - **„damals“ = Katalog beim Setzen**: heute ohne die ausdrücklich benannten, nach `ziel.am` hinzugekommenen Etappen. Die Liste `NEU_NACH_SETZEN` steht im Erzeuger und im Dateikopf; sie stammt aus der LUECKEN58-Migration 20261218. Erwartet sind 147/171.
  - Je Ziel werden die neuen Etappen in den Flügen seiner Bedingungen aufgelistet.
- **Harte Bindungen**, alle nach der Sperre geprüft:
  - genau zwei Ziele; Ziel/Kind 1/1 und 2/2;
  - Fingerabdrücke der Bedingungen;
  - `ziel.am` auf die Minute (UTC, `GESETZT_AM`; aus der Werkstatt-Nachricht für beide 13:54 – mit der Lese-Abfrage, Feld `gesetzt_am_minute_utc`, gegenlesen);
  - Start 02.12., Zieldatum 28.02.2027, 5 Lerntage je Woche;
  - `grund_tag` 02.12., `grund_lerntage` 63,57, 89 Tage ohne Pause, keine aktive Pause;
  - nur unter `read committed`.
- **Sperren VOR der ersten Prüfung:** `schule.lernender` 1, dann 2 (`for update`) – dieselbe Sperre wie `api.schule_ziel_setzen` und `ziel_pflegen`.
  - Ein gleichzeitiges Setzen wartet auf das Paket.
  - Hält ein Setzen die Sperre, wartet das Paket höchstens 3 s (`lock_timeout`) und bricht ab.
  - Wird das Ziel während des Wartens geändert, liest das Paket danach den neuen Stand und bricht an der Bindung ab. Es schreibt nie eine für ein altes Datum berechnete Basis.
  - Das UPDATE wiederholt die Bindungen in seiner Bedingung und muss genau so viele Zeilen ändern wie erwartet.
- **Weiche je Ziel:** Abendwert 142/166 (Tempo ·7/445) → Startwert; schon Startwert → nichts; sonst Abbruch.
- **Cache NULL-sicher** (`is distinct from`): Geprüft werden Ziel-ID, `offen_am_start`, Tempo (6 Stellen), `lerntage` und `gespeichert`.
  - Beim Ändern wird immer gepflegt.
  - Im Zweitlauf wird nur bei fehlendem oder widersprüchlichem Cache gezielt gepflegt („Cache gepflegt (Kind-ID …)“), danach erneut geprüft; sonst Abbruch.
- **Endkontrolle:**
  - genau zwei Ziele mit den Startwerten;
  - `ziel_abruf` liefert dieselbe Ziel-ID und `offen_am_start` und nicht `wird_berechnet`.
- **Meldung der Probe** (unter 600 Zeichen): je Kind Grundtempo und Prognose alt → neu, dann die Nachrechnung (heute, Differenz, damals, neue Etappen).
- **Test** (`zd_s3b_test.py`, Nachbau):
  - eine Etappe je Ziel nach `ziel.am` hinzugefügt: heute +1, damals = Startwert; offen jetzt enthält die neue Etappe, das Grundtempo nicht;
  - Paket bestanden; Prognose nachgerechnet;
  - zweite Sitzung hält die Sperre → Abbruch nach 3 s; zweite Sitzung ändert das Zieldatum während des Wartens → Abbruch, alte Basis nie geschrieben;
  - fehlender oder widersprüchlicher Cache im Zweitlauf → gepflegt;
  - Abbrüche: Platzhalter, Fingerabdruck, `ziel.am`, `repeatable read`, aktive Pause, drittes Ziel.
- Varianten erzeugt der Test über `--variante '<JSON>' VERZEICHNIS`, nur in ein temporäres Verzeichnis.

**Warum „damals“ bei Ziel 2 live 172 statt 171 ergab (berichtigt 03.12.)**
- **Ursache:** Ein Pflicht-Flug von Ziel 2 war beim Setzen schon fertig: alle Etappen gelandet, Blocktest abgeschlossen, also Stufe „wiederholung“. Darin hat das Kind seither eine Etappe erneut gelandet. Diese Landung zählt nicht, weil der Flug schon vorher gutgeschrieben war.
- Durch die neue LUECKEN58-Etappe in diesem Flug sind heute nicht mehr alle Etappen gelandet. `schule.thema_stufe` gibt deshalb „dran“, der Flug ist nicht mehr fertig.
- Die Rückrechnung fiel damit auf „gelandet jetzt − seither gelandete“ und zog die erneute Landung ab, die vorher nicht zählte: +1. Das Abziehen der neuen Etappe allein stellt den alten Stand nicht wieder her.
- Bei Einheit 93 (Flugtest-Gutschrift) ist das Ergebnis ohnehin gleich: damals 3 sitzend, also 5 bzw. heute 6 offen.
- **Berichtigung „damals“:** Ein Flug mit neuen Etappen, der heute nicht fertig ist, gilt damals als fertig, wenn
  - alle **alten** Etappen sitzen,
  - kein laufender Test, kein Lernziel-Fehler und keine Rückreise vorliegt,
  - und alle alten Etappen sicher sind (komplett) oder ein Blocktest abgeschlossen ist (wiederholung).
  - Dann gilt die Fertig-Regel von damals: wiederholung = alle Etappen; komplett = alle − seither gelandete; seither per Flugtest gutgeschrieben = damals sitzende.
  - Die Liste „seit dem Setzen gelandet“ führt solche Landungen wieder als `flug_schon_vorher_gutgeschrieben`.
- **Auch „heute“ zählt diese Landung mit.** Live +4 statt +5 heißt: Mindestens eine neue Etappe liegt in einem heute noch fertigen Flug (zählt als gelandet) oder in einer Teil-Bedingung.
- **Lese-Abfrage neu:**
  - `neu_etappen`: je benannte Etappe `gehoert_zum_ziel`, dazu die Flüge mit `stufe`, `fertig`, `in_bedingung`, `sitzt`, `in_heute_offen` (Flug-Ebene), `in_damals_abgezogen`, `g_heute`, `g_damals`, `damals_fertig`;
  - `fluege_mit_neuen`: heutige und damalige Rechnung je Flug mit `seit`.
- **Test:** Nachbau-Fall „fertiger Flug, erneute Landung seither, neue Etappe“. Damals ergibt wieder genau den Startwert, vorher lag er 1 darüber.

**Neue Etappen nach dem Setzen (Nutzerentscheidung)**
- Das Grundtempo bleibt beim Stand des Setzens (147/171). Später hinzugekommene Etappen erhöhen nur „offen jetzt“ und schieben das Datum nach hinten.
- `ziel_rechnen_aus` tut genau das: Das Grundtempo kommt aus `ziel.grund_*`, „offen“ aus dem heutigen Katalog (im Test geprüft).
- Live etwa: +5 Etappen bei 2,31 je Lerntag ≈ 2,2 Lerntage ≈ 3 Kalendertage später.

**Regel für neue Ziele – bestätigt**
- `schule_ziel_setzen` bestimmt das Grundtempo im selben Vorgang wie das Setzen, aus dem Stand **in diesem Augenblick**: `grund_offen` = offen jetzt, `grund_lerntage` ab heute.
- Das ist genau „Bestand beim Setzen“. Der Fehler entstand **nur** beim Nachtragen der zwei bestehenden Ziele mit den Abendwerten in ZD-S3 (Paket statt Setzen).
- Kleine Unschärfe, unabhängig davon: `seit_start` (Anzeige „seit Start: N gelandet“) zählt ab 0 Uhr des Starttags, nicht ab `ziel.am`. Bei einem Ziel, das mitten am Tag gesetzt wird, enthält sie Landungen vor dem Setzen. Vorschlag: ab `ziel.am` zählen (eigener kleiner Schritt).
- **`neu_zaehlen`:** Basis = Stand jetzt, Starttag = heute. Gleich richtig wie ein neues Ziel („von jetzt an“).
- **Zieldatum, Bedingungen oder Lerntage je Woche ändern (ohne `neu_zaehlen`):**
  - Basis = Stand jetzt, Starttag bleibt; das ist in sich stimmig.
  - Der bisherige Vorsprung oder Rückstand geht dabei verloren: Die Prognose zeigt danach wieder genau das Zieldatum.
  - Offene Frage: Soll eine Änderung den Vorsprung behalten? Das bräuchte eine Rückrechnung wie hier, mit denselben Grenzen.

**Befund für den Nutzer: Landungen in schon gutgeschriebenen Flügen senken „offen“ nicht**
- **Regel (SJ-S3):** Ein Flug in Stufe „komplett“ oder „wiederholung“ zählt mit **allen** Etappen als gelandet.
  - Landungen darin (Nachholen, Wiederholen) ändern „offen“ nicht; der Flug war schon voll angerechnet.
  - Umgekehrt senkt das Bestehen des Flugtests „offen“ auf einmal um alle übrigen Etappen des Flugs, auch Kür.
- **Erklärbar so:** „Diesen Flug hast du mit dem Flugtest geschafft – er zählt für dein Ziel ganz. Was du jetzt darin übst, festigt ihn, bringt das Zieldatum aber nicht weiter.“
- **Folge:** Das gemessene Tempo seit dem Start (`seit_start.landungen`, `tempo_seit_start`) zählt solche Landungen mit, die Prognose nicht. Vorschlag: zählende Landungen getrennt ausweisen (eigener Schritt).
