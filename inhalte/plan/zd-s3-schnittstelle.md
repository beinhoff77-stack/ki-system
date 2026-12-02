# ZD-S3 „Zieldatum mit festem Grundtempo“ – Schnittstelle

Stand 02.12.2026 · Zweig `helfer-zd-s3` (ab lernen-app 7e5c26ae).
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
- **Lage:** Die Prognose wird mit dem Zieldatum verglichen, mit `schwelle_tage` (Standard 5).
  - `schneller`: mehr als die Schwelle davor; `hinterher`: mehr als die Schwelle danach; sonst `im_plan`.
  - Erreichtes Ziel: `geschafft`.
  - Grundtempo nicht bestimmbar (siehe unten): `keine_prognose`, Grund `kein_grundtempo`.
  - Mehr als 1500 Tage: `keine_prognose`, Grund `zu_weit`.
- **Zieldatum vorbei:** Die Prognose wird trotzdem geliefert, die Lage ist `hinterher` mit Datum. `keine_lerntage_mehr` gibt es in der Hauptanzeige nicht mehr. `noetig_je_lerntag` ist dann wie bisher null, und `keine_lerntage_bis_ziel` ist true.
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

**Warum kein neuer Wert `tempo_art = 'fest'`:** Die Prüfregel `ziel_tempo` erlaubt nur `lerntag` und `woche`. Sie zu ändern bräuchte ein DROP CONSTRAINT, und das ist nicht erlaubt. Deshalb gilt das Grundtempo für **alle** Ziele („immer“). `tempo_art` wählt nur noch, welche gemessene Prognose in `prognosen` die Lehrer-Ansicht zuerst zeigt (siehe offene Fragen).

## Felder (Änderungen am Feld `ziel`)
- **Hauptfelder** (Kind und Lehrer), jetzt immer aus dem Grundtempo:
  - `prognose_datum`, `tage_abstand`, `lage`, `grund`;
  - `tempo` = `{art: 'grundtempo', etappen_je_lerntag, etappen_je_woche}`.
- **Neue Felder:**
  - `prognose_art: 'fest'`;
  - `lerntage_noetig`;
  - `grundtempo` = `{je_lerntag (2 Nachkommastellen), offen, lerntage, tag, gespeichert}`.
- **Nur im Lehrer-Feld** (`prognosen` wird beim Kind entfernt, wie bisher):
  - `prognosen.fest` = `{prognose_datum, tage_abstand, lage, grund, tempo, lerntage_noetig, tage_ohne_pause_noetig, tempo_seit_start: {etappen_je_lerntag, landungen, lerntage, von}}`.
  - `tempo_seit_start` ist das gemessene Tempo seit dem Start, nur zur Anzeige.
  - `prognosen.lerntag` und `prognosen.woche` bleiben wie in ZD-S2, also mit `gestartet` usw. Sie dienen nur der Information.
- **Unverändert:** `noetig_je_lerntag` (Bedarf ab heute), `seit_start`, `offene_etappen`, `kalender`, `bedingungen`, `start_tag`.
- **Weitere Antworten:**
  - `schule_ziel_setzen` und `schule_ziel_vorschau` liefern zusätzlich `grund_neu`.
  - `schule_ziel_lesen.verlauf[]` liefert `grund_tempo` (2 Nachkommastellen), `grund_offen`, `grund_lerntage` und `grund_tag`.

Beispiel (erfunden):
```json
{"lage": "im_plan", "prognose_datum": "2027-02-26", "tage_abstand": -2, "grund": null, "prognose_art": "fest", "lerntage_noetig": 61.9,
 "tempo": {"art": "grundtempo", "etappen_je_lerntag": 2.3, "etappen_je_woche": 11.5},
 "grundtempo": {"je_lerntag": 2.31, "offen": 147, "lerntage": 63.57, "tag": "2026-12-02", "gespeichert": true},
 "noetig_je_lerntag": 2.3, "offene_etappen": 143, "start_tag": "2026-12-02",
 "prognosen": {"fest": {"…": "…", "tempo_seit_start": {"etappen_je_lerntag": 1.5, "landungen": 6, "lerntage": 4, "von": "2026-12-02"}},
               "woche": {"…": "…"}, "lerntag": {"…": "…"}}}
```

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

## Vorhandene Ziele beim Einspielen
- Das Grundtempo wird aus dem Stand **beim Einspielen** bestimmt, `grund_tag` = Einspieltag in der Zone des Kindes. Danach werden alle aktuellen Ziele gepflegt.
- **Wie verlässlich das ist:**
  - Wird am Starttag (02.12.) eingespielt, ist das genau der Startstand.
  - An einem späteren Tag lässt sich der Startstand nicht sicher zurückrechnen:
    - `karte_stand` kennt je Etappe nur die letzte Landung;
    - inzwischen neue oder entfallene Etappen sind nicht protokolliert;
    - Pausen können sich geändert haben.
  - Dann ist es das Tempo „ab Einspieltag“, und die Prognose zeigt am Einspieltag das Zieldatum.
  - Wer den Starttag will, setzt danach `neu_zaehlen` nicht, sondern lässt es so. Eine Rückrechnung wäre nur eine Schätzung (siehe offene Fragen).
- Die Probe zeigt je Kind:
  - das Grundtempo ungerundet (6 Stellen) und so, wie die App es zeigt (1 Nachkommastelle);
  - den vorher angezeigten Bedarf `noetig_je_lerntag`;
  - offene Etappen ÷ Lerntage;
  - die Prognose alt → neu.
- Am Starttag ist das Grundtempo genau der bisher angezeigte Bedarf („nötig X je Lerntag“): gleiche Formel, gleicher Stand. Abweichungen gegen die App-Anzeige kommen nur von:
  - einem anderen Einspieltag (weniger Lerntage bis zum Ziel);
  - inzwischen gelandeten oder neuen Etappen;
  - geänderten Pausen.

## Was die App ändern müsste (nur beschrieben)
1. **Text:** „zurzeit X je Lerntag“ (aus `tempo.etappen_je_lerntag`) wird zu „Grundtempo X je Lerntag“, weil `tempo` jetzt das Grundtempo ist.
   - Beim Kind sonst nichts Neues.
   - Die neutrale Anzeige `gestartet` kommt in der Hauptanzeige nicht mehr vor; die App behandelt sie weiter, das schadet nicht.
   - `keine_prognose` mit Grund `kein_grundtempo`: „keine Prognose – bis zum Zieldatum sind keine Lerntage eingeplant“.
2. **Lehrer-Ansicht:** zusätzlich „bisher seit Start: Y je Lerntag (N gelandet)“ aus `prognosen.fest.tempo_seit_start` sowie „Grundtempo X (seit TT.MM.)“ aus `grundtempo`.
3. **Edge-Funktion:** keine Änderung nötig. Es gibt keine neuen Aktionen oder Parameter; die Repo-Fassung 0.10.2 bleibt.

## Offene Fragen
1. **Grundtempo speichern** (so gebaut: vier Spalten) **oder jedes Mal aus dem Startstand herleiten?**
   - Herleiten ginge nicht verlässlich (siehe „Vorhandene Ziele“).
   - Neu bestimmt wird bei neuem Ziel, `neu_zaehlen`, Zieldatum, Bedingungen und Lerntagen je Woche.
   - Sollen auch **Pausen-Änderungen** neu bestimmen? So gebaut: nein, eine Pause schiebt das Datum.
2. **Bestehende zwei Ziele:** Grundtempo aus dem Stand beim Einspielen (so gebaut). Am 02.12. eingespielt ist das genau der Startstand; später ist es „ab Einspieltag“.
   - Alternative wäre eine Schätzung: offen jetzt + seit dem Start gelandete Ziel-Etappen. Nicht gebaut, weil inzwischen geänderte Inhalte nicht erkennbar sind.
3. **Rundung:** Ein angebrochener Lerntag-Bruchteil zählt als ganzer Tag ohne Pause (Aufrunden, wie bisher bei der Tempo-Prognose). So liegt das Datum am Bestimmungstag genau auf dem Zieldatum.
   - Alternative: kaufmännisch runden. Dann wäre das Datum am Bestimmungstag gelegentlich einen Tag früher.
4. **Lage:** Vergleich Prognose gegen Zieldatum mit `schwelle_tage` (so gebaut, Standard 5): `schneller`/`im_plan`/`hinterher`. Bleibt die Schwelle bei 5 Tagen?
5. **`tempo_art` `woche`/`lerntag`:** Als Prognose-Art wirken sie nicht mehr; sie bleiben wählbar und bestimmen nur die zuerst gezeigte gemessene Prognose in `prognosen`.
   - Vorschlag: im Formular ausblenden und später zusammen mit `tempo_lerntage`, `tempo_wochen` und `mindest_lerntage` entfallen lassen (eigener Schritt, ohne DROP vorerst nur ignorieren).
6. **Zieldatum vorbei:** Prognose mit Datum und `hinterher` (so gebaut). Früher gab es kein Datum (`keine_lerntage_mehr`). Ist das gewünscht?
