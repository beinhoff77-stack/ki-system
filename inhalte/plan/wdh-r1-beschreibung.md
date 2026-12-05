# WDH-R1 – einmalige Rückwirkung des Wiederholungs-Erlasses

Stand 05.12.2026. Gebaut und im Nachbau getestet, **nicht eingespielt**. Entscheidungen des Nutzers vom 5.12.; Festlegungen des Projektleiters im Datenbank-Stand vom 5.12.

## Was und warum
Der Erlass aus WD-6 (Abschnitt 7 von `wd6-schnittstelle.md`) gilt nur für Landungen, deren erste Wiederholung nach WD-6 kam. Etappen, die vorher gelandet und schon wiederholt waren, tragen den Vermerk `{"vor_wd6": true}` und bekamen nichts. Das holt WDH-R1 einmalig nach.

**Teil A – Rückwirkung des Erlasses** (alle aktiven Kinder außer dem Testkind):
- **Welche Etappen:** sitzend, Vermerk `vor_wd6`, eigene Landung (wie im Trigger: nicht gesetzt, nicht „wieder gelandet“, `landung.am = sitzt_am`) und `wdh_stufe ≥ 1` („großzügig“: erste Wiederholung gilt als bestanden).
- **Wie viele erlassen:** direkt → `wdh_erlass_direkt` (2), sauber → `wdh_erlass_sauber` (1).
- **Nicht:** sturm, ohne Landungsart, gesetzte (für sie gilt B), Stufe 0.
- **Sterne** wie beim Erlass: `sterne_wdh_richtig` (10) je erlassener Wiederholung, Grund `wdh`, Bezug `wdh_r1:<einheit>:<lernziel>:<sitzt_am als Epoche>`, einmalig je Etappe. Mit `wdh_erlass_sterne = 0` keine Sterne.

**Teil B – gesetzte Etappen von Kind 2** (`gesetzt_am`, sitzend, Vermerk leer oder `vor_wd6`): 2 Wiederholungen vor, **ohne Sterne** (Entscheidung des Nutzers).

**Grenzen (für A und B):**
- je Landung höchstens `wdh_spruenge_max` (2) übersprungene Wiederholungen insgesamt; ein vorhandenes `wdh_sprung` wird abgezogen;
- Stufe höchstens 4, **nie ablegen** (die echte fünfte Wiederholung bleibt immer). Wer auf Stufe 3 steht und 2 bekäme, bekommt 1; wer auf 4 steht, nichts.

## Wie
- **Geändert werden nur** `wdh_stufe`, `wdh_lerntage`, `faellig_am`, `wdh_erlass`, `wdh_sprung` und – nur bei schon fälligen Etappen – `wdh_ab`.
- **Fälligkeit: nie früher als bisher** (Regel des Projektleiters nach der ersten Probe, 5.12.). Abstand = 1/3/7/14/30 je Stufe, Differenz = Abstand(neu) − Abstand(alt).
  - **Nicht fällig:** Der bisherige Fälligkeitspunkt bleibt die Basis und rückt um die Differenz nach hinten: `wdh_lerntage` + Differenz, `faellig_am` + Differenz Tage, `wdh_ab` bleibt. Gestaffelte oder gestreckte Abstände (WD-4b/WD-5) bleiben so erhalten; jede Etappe wartet genau so viele Lerntage länger, wie die erlassenen Wiederholungen gedauert hätten.
  - **Altweg** (`wdh_lerntage` leer, nur `faellig_am`): `faellig_am` + Differenz Tage; `wdh_lerntage` bleibt leer.
  - **Schon fällig:** `wdh_ab` = jetzt, `wdh_lerntage` = Differenz, `faellig_am` = jetzt + Differenz. Begründung: Mit dem alten `wdh_ab` wäre eine überfällige Etappe oft weiter fällig, weil seither mehr Lerntage verstrichen sind als die verlängerte Frist. `karte_faellig` zählt Lerntage nach `wdh_ab`; der heutige Tag zählt nicht mit (gleicher Kalendertag). Die Etappe wird also nach genau „Differenz“ Lerntagen wieder fällig. `wdh_ab` ist auch der Beginn, an dem der Trigger die Sterne der nächsten Wiederholung festmacht; das bleibt einmalig je Beginn.
  - Der Trigger reagiert auch auf die Änderung von `wdh_ab` nicht: Der Rückfall-Zweig greift nur bei bisher leerem `wdh_ab`.
  - **Selbstprüfung:** Keine Etappe ist nachher fällig, die vorher nicht fällig war, und je Kind sind nachher höchstens so viele Etappen fällig wie vorher. Sonst Abbruch.
- **Erste Probe 5.12.:** Mit „Standardabstand ab altem `wdh_ab`“ wären bei Kind 2 14 Etappen sofort fällig geworden (Runde 0 → 12), weil die gestaffelten Abstände länger waren als der Standard. Deshalb die neue Regel.
- **Vermerk:** `wdh_erlass = {erlassen, bestanden: true, art: direkt|sauber|gesetzt, weg: 'rueckwirkung', am, sterne, vorher: <alter Vermerk>}`; `wdh_sprung += erlassen`.
- **Trigger `karte_wdh_ereignis` bucht dabei nichts.** Er reagiert nur auf diese Fälle:
  - Änderungen von `sitzt`/`sitzt_am` oder `richtig`/`falsch`;
  - den Rückfall einer abgelegten Etappe ohne `wdh_ab` – solche Zeilen werden übersprungen.
  Es gibt keinen Umgehungsschalter und kein Abschalten. Das Paket prüft danach, dass sich an allen Karten aller Kinder keine andere Spalte geändert hat.
- **Übersprungen und gemeldet:**
  - ohne `wdh_ab` – live keine, alle 39 gesetzten haben eines;
  - Etappe in der **offenen Runde von heute** – sonst passte die Runde nicht mehr zum Takt. Ein späterer Lauf holt sie nach; der Zweitlauf ändert nur, was noch offen ist;
  - Obergrenze schon erreicht.
- **Sicherung** `schule.wdh_rueckwirkung_sicherung` (lauf `wdh_r1`): je Etappe Teil, Art, die fünf Spalten vorher und nachher, Sterne-Bezug und -Menge. RLS an, keine Rechte für Clients.
- **Sperre und Abbruch:**
  - je betroffenem Kind `schule.wdh_runde_sperre` (dieselbe Sperre wie der Rundenstart);
  - Abbruch, wenn ein betroffenes Kind in den letzten 15 Minuten geantwortet hat oder ein Test läuft;
  - eine Transaktion, `lock_timeout` 3 s.
- **Vorbedingungen (md5 live, 5.12.):** `karte_wdh_ereignis` 80e2d20d…, `karte_faellig` 3f038037…, `karte_wdh_in` 39d2e6f2…, `wdh_runde_sperre` a6640129…. Außerdem: kein anderer Trigger auf `karte_stand` reagiert auf die fünf Spalten. Live gibt es nur zwei weitere, beide auf `sitzt`/`gesetzt_am`.

## Variante „streng“ (nur gezählt)
- **Bedingung:** Die **erste Antwort** der Etappe an einem späteren Ortstag als die Landung war richtig, im 1. Anlauf und ohne Tipp. Übungs- und Mischkarten zählen, Testantworten nicht.
- **Näherung:** Die erste Antwort nach dem Landetag muss nicht genau die erste *fällige* Wiederholung gewesen sein. Ein Üben am Folgetag, bevor die Etappe fällig war, zählt mit.
- Die Probe meldet für beide Varianten je Kind Etappen und erlassene Wiederholungen (Kandidaten vor den Ausschlüssen „heutige Runde“ und „ohne `wdh_ab`“).

## Zahlen (Datenbank-Stand 5.12., großzügig, mit Obergrenze 4)
| | Teil A Etappen | A erlassen | A Sterne | Teil B Etappen | B erlassen |
|---|---|---|---|---|---|
| Kind 1 | 22 | 26 | 260 | – | – |
| Kind 2 | 19 | 28 | 280 | 39 | 78 (0→2: 14, 1→3: 4, 2→4: 21) |

Das Paket zählt selbst und meldet je Kind:
- Etappen und erlassene Wiederholungen je Teil;
- Sterne;
- Verschiebungen von→auf;
- fällige Etappen vorher und nachher;
- fällig in den nächsten 1–5 / 6–10 / 11–20 / >20 Lerntagen vorher → nachher (`karte_wdh_in`), damit kein Klumpen entsteht;
- Rundengröße nach der Regel vorher und nachher (`wdh_runde_groesse`).

## Nebenwirkungen
- **Fällig und Runde:** Keine Etappe wird früher fällig (geprüft). Schon fällige rücken um die Differenz nach hinten, die Tagesrunde wird kleiner (im Nachbau Kind 1: 6 → 4, Kind 2: 5 → 1).
- **Cockpit „↻“:** zeigt die neue `wdh_stufe` und die neue Fälligkeit; `wdh_in_lerntagen` wird größer.
- **Mischkarten:** Sie wählen nach Fälligkeit; nicht mehr fällige Etappen kommen dort seltener.
- **Zieldatum / Lehrplan:** Die Stufen „wiederholung“/„komplett“ in `thema_stufe` hängen an gelandet/sicher, nicht an `wdh_stufe`. Keine Änderung erwartet. `wdh_nr` und „nächste in“ ändern sich mit der Stufe.
- **Sterne-Stand:** A bringt live rund 540 Sterne (Kind 1 ≈ 260, Kind 2 ≈ 280). Das wirkt auf Konto und Belohnungen wie normale Wiederholungs-Sterne. B bringt keine.
- **Abgelegt:** nichts. `wdh_ablegen` wird nicht aufgerufen; Flug und Ort bleiben unberührt.

## Rücknahme
`tools/tests/aus/wdh_r1_ruecknahme.sql`:
- setzt nur Etappen zurück, deren sechs Spalten (mit `wdh_ab`) noch genau dem Stand „nachher“ der Sicherung entsprechen; veränderte werden gemeldet und bleiben;
- Sterne: **Gegenbuchung** mit negativer Menge (Grund `korrektur_hand`, Bezug `wdh_r1_zurueck:…`; die Tabelle erlaubt negative Mengen) – Vorschlag, Entscheidung offen;
- gleiche Sperre und Übt-Prüfung; der Zweitlauf ändert nichts.

## Entscheidungen (5.12.)
1. Sterne bei der Rücknahme: Gegenbuchung (gebaut).
2. Teil B ohne Sterne.
3. Kind-ID für Teil B = 2 (bestätigt).
4. Großzügig eingespielt, streng nur als Zahl in der Probe.
5. Etappen der offenen Runde von heute werden übersprungen; ein späterer Lauf holt sie nach.
6. Meldung der Probe bis 1200 Zeichen.

## Dateien
| Datei | Inhalt |
|---|---|
| `tools/tests/wdh_r1_einspielen.py` | Erzeuger |
| `tools/tests/wdh_r1_test.py` | Nachbau-Test |
| `supabase/migrations/20261228_wdh_r1.sql` = `tools/tests/aus/wdh_r1_einspielen.sql` | Einspielen |
| `tools/tests/aus/wdh_r1_probe.sql` | Probe, rollt alles zurück |
| `tools/tests/aus/wdh_r1_ruecknahme.sql` | Rücknahme |
| `inhalte/plan/wdh-r1-bedarf.md` | vorab: Bedarf an Live-Definitionen |
