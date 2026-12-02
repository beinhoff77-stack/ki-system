# ZD-S3 „Zieldatum mit festem Grundtempo“ – Schnittstelle

Stand 02.12.2026, Fassung 2 (nach Gegenprüfung 1359) · Zweig `helfer-zd-s3` (ab lernen-app f3cb93a9).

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
  2. **Zieldatum vorbei** (vor heute) und nicht erreicht: immer `hinterher`, Grund `zieldatum_vorbei`, mit Prognose-Datum. Das gilt auch, wenn der Abstand innerhalb der Schwelle liegt (Gegenprüfung 1359; Test: Zieldatum gestern, Prognose heute, Abstand +1 → `hinterher`);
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
- **Nicht bestimmbar:** bis zum Zieldatum kein Tag ohne Pause, oder beim Setzen schon alles erreicht. Dann gilt `grund_tag` gesetzt und `grund_tempo` = null, und die Anzeige zeigt `keine_prognose` / `kein_grundtempo`. Abhilfe: Zieldatum ändern oder `neu_zaehlen`.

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
  - `grundtempo` = `{etappen_je_lerntag (6 Nachkommastellen), offen_am_start, lerntage, tag, gespeichert}`;
  - `lerntage_noetig` (noch nötige Lerntage bei Grundtempo).
- **Nur im Lehrer-Feld** (`prognosen` wird beim Kind entfernt, wie bisher):
  - `prognosen.grundtempo` = `{prognose_datum, tage_abstand, lage, grund, grundtempo, lerntage_noetig, tage_ohne_pause_noetig, tempo_seit_start}`;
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
 "prognosen": {"grundtempo": {"…": "…", "tempo_seit_start": {"etappen_je_lerntag": 1.5, "landungen": 6, "lerntage": 4, "von": "2026-12-02"}},
               "woche": {"…": "…"}, "lerntag": {"…": "…"}}}
```

## Anzeige und Vorlesen (für den App-Helfer)
| | alte App (bis 0.99.3, kennt `prognose_art` nicht) | neue App (`prognose_art = 'grundtempo'`) |
|---|---|---|
| Stempel/Kopf | „Voraussichtlich fertig am {prognose_datum} – {lage}“, wie bisher. Inhaltlich richtig, nur jetzt aus dem Grundtempo. | Gleich, dazu klein: „bei {grundtempo.etappen_je_lerntag, 1 Nachkommastelle} Etappen je Lerntag (Plan seit {grundtempo.tag})“ |
| Zweite Zeile | „nötig {noetig_je_lerntag}, zurzeit {tempo.etappen_je_lerntag}“: stimmt weiter, `tempo` ist gemessen | „Plan: {grundtempo} je Lerntag · bisher: {tempo.etappen_je_lerntag} je Lerntag“ (bisher nur, wenn > 0) |
| Lage `gestartet` | kommt in der Hauptanzeige nicht mehr vor (keine Anlaufzeit) | – |
| `hinterher` + `zieldatum_vorbei` | zeigt „hinterher“ mit Datum, richtig | „Zieldatum vorbei – voraussichtlich fertig am …“ |
| `keine_prognose` + `kein_grundtempo` | „noch keine Prognose“, richtig | „keine Prognose – bis zum Zieldatum sind keine Lerntage eingeplant“ |

- **Vorlesen, neue App:** „Ziel {Zieldatum}. Voraussichtlich fertig am {prognose_datum}, {lage}. Plan {Grundtempo} Etappen je Lerntag, bisher {tempo}.“
- **Vorlesen, alte App:** unverändert; der Satz bleibt korrekt, weil `tempo` gemessen bleibt.
- **Lehrer-Ansicht, neu:** „Grundtempo {grundtempo.etappen_je_lerntag} (= {offen_am_start} Etappen ÷ {lerntage} Lerntage, bestimmt {tag})“; darunter „seit Start: {prognosen.grundtempo.tempo_seit_start.etappen_je_lerntag} je Lerntag ({landungen} gelandet)“.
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

- **Übernommen wird nur, wenn** es genau zwei aktuelle Ziele gibt und jedes:
  - aktiv ist;
  - am 02.12.2026 (Ortszeit des Kindes) gesetzt wurde, mit `start_tag` 02.12.;
  - das Zieldatum 28.02.2027 und 5 Lerntage je Woche hat;
  - seit dem Setzen nie geändert wurde (`geaendert_am` leer, damit sind auch Bedingungen und Ziel-ID die ursprünglichen).
- Sonst **Abbruch mit klarer Meldung** (Ziel-ID, Kind-ID und was abweicht). Es wird nichts still neu gerechnet.
- **Zuordnung:** Kind 1 = kleinere `lernender_id`, Kind 2 = größere, wie in der Cockpit-Probe. Die Probe nennt je Kind-ID Grundtempo, offen am Start und den heutigen Bestand. Bitte vor dem Einspielen prüfen, dass 142 beim richtigen Kind steht.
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
2. **Bestehende zwei Ziele:** belegte Anfangsdaten (Entscheidung 1359, gebaut). Offen ist nur die Zuordnung Kind 1/Kind 2 über die `lernender_id`; sie wird in der Probe geprüft.
3. **Rundung:** Ein angebrochener Lerntag-Bruchteil zählt als ganzer Tag ohne Pause (Aufrunden, wie bisher bei der Tempo-Prognose). So liegt das Datum am Bestimmungstag genau auf dem Zieldatum.
   - Alternative: kaufmännisch runden. Dann wäre das Datum am Bestimmungstag gelegentlich einen Tag früher.
4. **Lage:** Vergleich Prognose gegen Zieldatum mit `schwelle_tage` (so gebaut, Standard 5): `schneller`/`im_plan`/`hinterher`. Bleibt die Schwelle bei 5 Tagen?
5. **`tempo_art` `woche`/`lerntag`:** Als Prognose-Art wirken sie nicht mehr; sie bleiben wählbar und bestimmen nur die zuerst gezeigte gemessene Prognose in `prognosen`.
   - Vorschlag: im Formular ausblenden und später zusammen mit `tempo_lerntage`, `tempo_wochen` und `mindest_lerntage` entfallen lassen (eigener Schritt, ohne DROP vorerst nur ignorieren).
6. **Zieldatum vorbei:** immer `hinterher` mit Prognose-Datum und Grund `zieldatum_vorbei` (so gebaut). Früher gab es kein Datum (`keine_lerntage_mehr`).
