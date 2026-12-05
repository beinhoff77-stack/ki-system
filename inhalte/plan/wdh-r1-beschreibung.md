# WDH-R1 – einmalige Rückwirkung des Wiederholungs-Erlasses

Stand 05.12.2026 (nachgebessert nach der Gegenprüfung, Nachricht 1452). Gebaut und im Nachbau getestet, **nicht eingespielt**. Entscheidungen des Nutzers vom 5.12.; Festlegungen des Projektleiters im Datenbank-Stand vom 5.12.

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
  - Etappe in der **heutigen offenen Runde** (Eintrag in `wdh_runde_etappe` von heute, nicht bearbeitet, **und** `wdh_runde.fertig_am` leer) – sonst passte die Runde nicht mehr zum Takt. Verwaiste Einträge aus einer geschlossenen Runde zählen nicht. Ein späterer Lauf holt die übersprungenen nach; der Zweitlauf ändert nur, was noch offen ist. Etappen der heutigen offenen Runde gehen im ersten Lauf **leer aus** (keine Stufe, keine Sterne);
  - Obergrenze schon erreicht.
- **Sicherung** `schule.wdh_rueckwirkung_sicherung` (lauf `wdh_r1`): je Etappe Teil, Art, die fünf Spalten vorher und nachher, Sterne-Bezug und -Menge. RLS an, keine Rechte für Clients.
- **Sperre und Abbruch (Schreib-Rennen, Gegenprüfung 1452):**
  - Problem: Die 15-Minuten-Prüfung und die Rundensperre (Advisory Lock) schützen nicht gegen gleichzeitige Buchungen; `karte_buchen` und `misch_buchen` sperren nur ihre eigene Kartenzeile (`FOR UPDATE`) und nehmen den Runden-Lock nicht.
  - Lösung im Paket, die Buchungsfunktionen bleiben unverändert: Zuerst `schule.wdh_runde_sperre` je aktivem Kind (aufsteigend), dann **alle Karten dieser Kinder mit `FOR UPDATE`** in fester Reihenfolge (Kind, `einheit_id`, `lernziel`, wie `wdh_staffel_strecken`). **Erst danach** werden Kandidaten, Eignung, Stufe und Sprungzahl gelesen und geschrieben.
  - Warum kein Versuch mehr dazwischen liegen kann: Jede Buchung sperrt ihre Karte, bevor sie schreibt. Was vor unserer Sperre fertig war, ist sichtbar und geht in die Rechnung ein (READ COMMITTED, neue Momentaufnahme je Anweisung; das Paket bricht ab, wenn die Transaktion anders eingestellt ist). Was später kommt, wartet bis zum Ende der Paket-Transaktion.
  - Grenze: Zeilensperren erfassen keine Karten, die erst nach dem Sperren angelegt werden. Sie können nie Kandidat sein (der Vermerk `vor_wd6` wird nirgends neu geschrieben; Teil B braucht ein vorhandenes `gesetzt_am`).
  - Abbruch ohne Änderung bei Sperrkonflikt (`lock_timeout` 3 s, Meldung „Sperrkonflikt …“), wenn ein betroffenes Kind in den letzten 15 Minuten geantwortet hat oder ein Test läuft. Eine Transaktion, auch die Sicherungstabelle wird dann nicht angelegt.
- **Vorbedingungen (md5 live, 5.12.):** `karte_wdh_ereignis` 80e2d20d…, `karte_faellig` 3f038037…, `karte_wdh_in` 39d2e6f2…, `wdh_runde_sperre` a6640129…. Außerdem: kein anderer Trigger auf `karte_stand` reagiert auf die fünf Spalten. Live gibt es nur zwei weitere, beide auf `sitzt`/`gesetzt_am`.

## Variante „streng“ (nur gezählt)
- **Bedingung:** Die **erste Antwort** der Etappe an einem späteren Ortstag als die Landung war richtig, im 1. Anlauf und ohne Tipp. Übungs- und Mischkarten zählen, Testantworten nicht.
- **Näherung:** Die erste Antwort nach dem Landetag muss nicht genau die erste *fällige* Wiederholung gewesen sein. Ein Üben am Folgetag, bevor die Etappe fällig war, zählt mit.
- Die Probe meldet für beide Varianten je Kind Etappen und erlassene Wiederholungen (Kandidaten vor den Ausschlüssen „heutige Runde“ und „ohne `wdh_ab`“).

## Zahlen (geprüft, Datenbank-Stand 5.12., großzügig, mit Obergrenze 4)
Gesamt: **77 Etappen, 510 Sterne**.

| | Teil A Etappen | A erlassene | A Sterne | Teil B Etappen | B Sprünge | B Sterne |
|---|---|---|---|---|---|---|
| Kind 1 | 20 | 24 | 240 | – | – | – |
| Kind 2 | 18 | 27 | 270 | 39 | 78 (0→2: 14, 1→3: 4, 2→4: 21) | 0 |

Die frühere Hochrechnung aus dem Datenbank-Stand (Kind 1: 22 / 26 / 260, Kind 2: 19 / 28 / 280) zählte die Kandidaten vor den Ausschlüssen; maßgeblich sind die geprüften Zahlen oben. Welche Etappen im Einzelfall übersprungen werden, meldet die Probe je Kind (`in_runde`, `ohne_wdh_ab`, `obergrenze`).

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
- **Sterne-Stand:** A bringt live 510 Sterne (Kind 1: 240, Kind 2: 270). Das wirkt auf Konto und Belohnungen wie normale Wiederholungs-Sterne. B bringt keine.
- **Abgelegt:** nichts. `wdh_ablegen` wird nicht aufgerufen; Flug und Ort bleiben unberührt.

## Vermerk nach R1 – Weiterverwendung (Gegenprüfung 1452)
Nach R1 ist `wdh_erlass` nicht mehr `{"vor_wd6": true}`, sondern `{erlassen, bestanden: true, art: direkt|sauber|gesetzt, weg: 'rueckwirkung', am, sterne, vorher: <alter Vermerk>}`. Geprüft an den Quellen im Repo (jüngste Fassung `20261217_wd6_wiederholung_gezielt.sql`; spätere Migrationen fassen den Trigger nicht an):
- **`karte_wdh_ereignis`:** liest den Vermerk nur an zwei Stellen. `v_erst := old.wdh_erlass is null and old.sitzt_am is not null` ist nach R1 falsch (Vermerk nicht leer): kein zweiter Erlass, keine zweiten Erlass-Sterne. Bei neuer Landung oder Wiederöffnen (`sitzt` oder `sitzt_am` ändert sich) setzt der Trigger Vermerk und `wdh_sprung` zurück; dann gilt der Erlass für die neue Landung wieder normal.
- **Weitere Leser:** nur die Zählung `anspruch_offen` / `rueckwirkung_betraefe` im Probe-Teil des WD-6-Pakets (`wdh_erlass is null`, `wdh_erlass ? 'vor_wd6'`). Sie ist eine einmalige Statistik, wirkt nicht auf Daten und zählt R1-Etappen nicht mehr als `vor_wd6` (der Schlüssel steckt nur noch in `vorher`). In App, Funktionen und Edge-Code im Repo liest sonst niemand `wdh_erlass` oder `vor_wd6` (Suche über das ganze Repo; Einstellungs-Katalog kennt nur die Regelschlüssel).
- **Nicht im Repo:** Funktionsquellen, die nur live stehen, konnte ich nicht lesen. Die md5 von `karte_wdh_ereignis` live ist gleich dem Repo (80e2d20d…); ein Leser, der live existiert und im Repo fehlt, ist nicht ausgeschlossen.
- **Test** (`wdh_r1_test.py`, „Fortsetzung“): echte Antworten über `versuch` → `karte_buchen` → Trigger auf R1-Karten. (1) sauber/R1 Stufe 2, richtig: Stufe 3, Vermerk unverändert, kein `wdh_erlass:`-Stern, nur der normale `wdh:`-Stern, im Ergebnis kein `erlassen`. (2) gesetzt/R1: Stufe 3. (3) Stufe 4 richtig: jetzt erst abgelegt (echte fünfte Wiederholung). (4) Fehler: Vermerk bleibt, kein neuer Erlass. (5) neue Landung: Vermerk und Sprung zurückgesetzt.

## Rücknahme
`tools/tests/aus/wdh_r1_ruecknahme.sql`:
- **Teilweise**, wenn eine Etappe inzwischen weitergewandert ist: Es werden nur Etappen zurückgesetzt, deren sechs Spalten (mit `wdh_ab`) noch genau dem Stand „nachher“ der Sicherung entsprechen. Veränderte werden gemeldet und bleiben **samt Karte und Sternen unangetastet** (keine Gegenbuchung für sie);
- Sterne: **Gegenbuchung** mit negativer Menge (Grund `korrektur_hand`, Bezug `wdh_r1_zurueck:…`; die Tabelle erlaubt negative Mengen) – Vorschlag, Entscheidung offen;
- gleiche Sperre wie das Einspielen (Rundensperre, dann die betroffenen Karten `FOR UPDATE`, Sperrkonflikt = Abbruch ohne Änderung) und gleiche Übt-Prüfung; der Zweitlauf ändert nichts.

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
