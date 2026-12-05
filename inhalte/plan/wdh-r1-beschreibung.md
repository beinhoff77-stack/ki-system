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
- **Geändert werden nur** `wdh_stufe`, `wdh_lerntage` (= 1/3/7/14/30 je neuer Stufe), `faellig_am` (= `wdh_ab` + `wdh_lerntage` Tage, wie im Trigger), `wdh_erlass` und `wdh_sprung`. `wdh_ab` bleibt.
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
- Rundengröße nach der Regel vorher und nachher (`wdh_runde_groesse`).

## Nebenwirkungen
- **Fällig und Runde:** Höhere Stufen bedeuten längere Abstände ab dem gleichen `wdh_ab`. Fällige Etappen werden weniger (im Nachbau Kind 1: 7 → 5, Kind 2: 5 → 2), und die Tagesrunde wird kleiner. Keine Etappe wird früher fällig.
- **Cockpit „↻“:** zeigt die neue `wdh_stufe` und die neue Fälligkeit; `wdh_in_lerntagen` wird größer.
- **Mischkarten:** Sie wählen nach Fälligkeit; nicht mehr fällige Etappen kommen dort seltener.
- **Zieldatum / Lehrplan:** Die Stufen „wiederholung“/„komplett“ in `thema_stufe` hängen an gelandet/sicher, nicht an `wdh_stufe`. Keine Änderung erwartet. `wdh_nr` und „nächste in“ ändern sich mit der Stufe.
- **Sterne-Stand:** A bringt live rund 540 Sterne (Kind 1 ≈ 260, Kind 2 ≈ 280). Das wirkt auf Konto und Belohnungen wie normale Wiederholungs-Sterne. B bringt keine.
- **Abgelegt:** nichts. `wdh_ablegen` wird nicht aufgerufen; Flug und Ort bleiben unberührt.

## Rücknahme
`tools/tests/aus/wdh_r1_ruecknahme.sql`:
- setzt nur Etappen zurück, deren fünf Spalten noch genau dem Stand „nachher“ der Sicherung entsprechen; veränderte werden gemeldet und bleiben;
- Sterne: **Gegenbuchung** mit negativer Menge (Grund `korrektur_hand`, Bezug `wdh_r1_zurueck:…`; die Tabelle erlaubt negative Mengen) – Vorschlag, Entscheidung offen;
- gleiche Sperre und Übt-Prüfung; der Zweitlauf ändert nichts.

## Offene Entscheidungen
1. **Sterne der Rücknahme:** Gegenbuchung (gebaut, Schalter `GEGENBUCHUNG` im Erzeuger) oder stehen lassen?
2. **Teil B ohne Sterne:** vom Nutzer bestätigt.
3. **Kind-ID für Teil B** = 2 (laut Lese-Abfragen; bitte bestätigen).
4. **Variante streng statt großzügig?** Großzügig ist eingespielt; streng nur als Zahl.
5. **Etappen in der offenen Runde von heute** werden übersprungen. Ein zweiter Lauf an einem späteren Tag holt sie nach – gewünscht?

## Dateien
| Datei | Inhalt |
|---|---|
| `tools/tests/wdh_r1_einspielen.py` | Erzeuger |
| `tools/tests/wdh_r1_test.py` | Nachbau-Test |
| `supabase/migrations/20261228_wdh_r1.sql` = `tools/tests/aus/wdh_r1_einspielen.sql` | Einspielen |
| `tools/tests/aus/wdh_r1_probe.sql` | Probe, rollt alles zurück |
| `tools/tests/aus/wdh_r1_ruecknahme.sql` | Rücknahme |
| `inhalte/plan/wdh-r1-bedarf.md` | vorab: Bedarf an Live-Definitionen |
