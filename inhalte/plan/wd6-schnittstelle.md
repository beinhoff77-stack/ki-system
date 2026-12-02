# WD-6 „Wiederholung gezielt“ – Schnittstelle Server ↔ App

Stand 02.12.2026 (Bau Server). Pakete: `tools/tests/aus/wd6_probe.sql`, `wd6_einspielen.sql` (= Migration `supabase/migrations/20261217_wd6_wiederholung_gezielt.sql`), `wd6_md5_lesen.sql`. Erzeuger `tools/tests/wd6_einspielen.py`, Test `tools/tests/wd6_test.py`. Nichts eingespielt.

Umfang nach der Entscheidung des Nutzers: Mischkarten bauen fällige Wiederholungen ab, im Stau häufiger; richtige Testaufgaben zählen als Wiederholung. **Kein Erlass**, die **Check-in-Größe bleibt** (12 / bis Kl. 6: 10).

## 1. Mischkarten: Reihenfolge kommt verbindlich vom Server

`schule_einheit_lesen.mischkarten` (über `schule.mischkarten`) ist **schon sortiert**. Jede Karte hat neue Felder:

| Feld | Bedeutung |
|---|---|
| `rang` | 1, 2, 3 … – die Reihenfolge, in der die Karten kommen sollen (= Reihenfolge im Array) |
| `faellig` | `true`: Die Etappe ist zur Wiederholung fällig. Richtig im 1. Versuch ohne Tipp = bestandene Wiederholung (wie bisher). |
| `misch_jede` | Takt dieses Abrufs: jede n-te Bordkarte ist eine Mischkarte |
| `misch_ab` | Mischkarten erst ab so vielen gelandeten Etappen im Flug |
| `stau` | `true`: Es sind mehr Wiederholungen fällig, als der Check-in schafft |

Die Reihenfolge des Servers:
1. Zuerst die fälligen Etappen, über alle Flüge. Die am längsten fälligen kommen zuerst (`faellig_am`, dann Stufe, dann Etappe – wie das „älteste Drittel“ im Check-in).
2. Danach die nicht fälligen: dieser Flug, dieser Kontinent, älter (zufällig wie bisher).

Die alten Felder (`quelle`, `stadt`, `etappe`, `einheit_id`) bleiben. Ausgegebene Karten von einem früheren Lerntag verfallen. Die Liste wird dann neu gezogen, weil heute andere Etappen fällig sind.

### Was die App ändern muss (`lernen.js`)
1. **`lernMischWahl`**: nicht mehr nach `quelle` umsortieren (die Wunschliste `flug/kontinent/aelter` und der Zähler „jede 3. aus älterem Flug“ fallen weg). Die App nimmt immer die **erste** Karte aus `rest`. `rest` behält die Server-Reihenfolge, die Filter `mischRest` bleiben: nicht die gerade geübte Etappe, nicht `bonus`, nicht schon gezeigt.
2. **`mischDran`**: Den Takt aus der Liste nehmen, nicht mehr aus den Flug-Feldern. `jede = Number(rest[0]?.misch_jede ?? ctx.daten.misch_jede ?? 0)` und `ab = Number(rest[0]?.misch_ab ?? ctx.daten.misch_ab ?? 3)`. Die Flug-Felder `misch_jede`/`misch_ab` aus `schule_einheit_lesen` bleiben als Rückfall, enthalten aber keinen Stau.
3. Beim Nachladen (`lernMischNachladen`) kommen Liste und Takt neu. Nichts weiter zu tun.
4. Optional: Bei `faellig` einen Hinweis zeigen wie „Wiederholung“. Das ist nicht nötig, die Buchung macht der Server.

Ohne diese App-Änderung funktioniert der Server-Teil trotzdem. Die App sortiert dann aber weiter nach Quelle, und der Stau-Takt wirkt nicht.

## 2. Häufigkeit bei Stau

Neue Funktion `schule.misch_takt(lernender)`. Sie liefert `{stau, faellig, im_checkin, ueberhang, jede, ab}`.

- **Stau** = fällige Wiederholungen − im Check-in > `misch_stau_ab` (0).
  - „Im Check-in“ heißt: offene, noch fällige Etappen der heutigen Runde.
  - Gibt es heute noch keine Runde, zählt die Rundengröße, die sich ergäbe.
  - Beim Anlegen der Runde ist das genau „fällige > Rundengröße + misch_stau_ab“. Im Lauf des Tages zählt nur, was der Check-in nicht mehr abdeckt. Wer seine Runde fertig hat und trotzdem noch Fälliges hat, ist im Stau.
- Bei Stau gilt `jede = misch_jede_stau` (3, für alle Klassen) und `ab = misch_ab_stau` (0). Die Bedingung „3 Etappen im Flug gelandet“ fällt bei Stau weg. Sonst würden Flüge mit wenigen Etappen und jeder neue Flug kaum Mischkarten bringen, obwohl Wiederholungen warten.
- Ohne Stau gilt wie bisher `misch_jede` (4) bzw. `misch_jede_bis_kl6` (6) und `misch_ab_gelandet` (3).
- Obergrenze `p_anzahl` 8 je Flug-Lesung, dazu einmal Nachladen je Sitzung (bis 16): Bei „jede 3.“ reicht das für rund 48 Bordkarten je Flug-Sitzung. Deshalb bleibt die Grenze.

## 3. Testaufgaben zählen als Wiederholung

Neuer Trigger `versuch_test_wdh` (nach dem Speichern eines Testversuchs) mit der Funktion `schule.versuch_test_wdh()`. Bestehende Funktionen bleiben unverändert.

Die Aufgabe zählt als bestandene Wiederholung, wenn alles zutrifft:
- Die Antwort ist richtig, im 1. Versuch, ohne Tipp.
- Die Testart steht in der Regel `wdh_test_arten`.
- Die Aufgabe kommt aus den Vorräten `test`, `korrektur` oder `sicherung` und zählt (Heft-Aufgaben mit `zaehlt = nein` nie).
- Die Etappe (`einheit_id` + `variante_gruppe`) ist gelandet **und fällig**.
- Die Etappe wurde heute noch nicht als Übung, im Check-in oder als Mischkarte beantwortet.

Die Buchung ist dieselbe wie bei einer Mischkarte (WD-3): Stufe + 1, nächster Abstand, Wiederholungs-Sterne und nach der fünften Wiederholung ablegen. Das alles macht der bestehende Trigger `karte_wdh_ereignis`. Die Etappe ist danach nicht mehr fällig: kein zweites Mal, und sie ist im heutigen Check-in abgehakt. `karte_stand.richtig` zählt um 1 hoch wie bei der Mischkarte; es gibt keinen Mischkarten-Beleg.

Falsch, mit Tipp oder im 2. Versuch: nichts. Ein Test verschlechtert den Takt nie. Nachweis, `lernziel_stand` und Testergebnis bucht der Test wie bisher. `karte_sicher` hängt wie immer an der Wiederholungsstufe.

**Testarten** (Spalte `testsitzung.art`):

| Art | Was | zählt |
|---|---|---|
| `blocktest` | Flugtest. Der Nachtragstest ist ebenfalls `blocktest` (nach abgeschlossenem Flugtest). | ja |
| `nachtest` | Nachtest; die Aufgaben kommen aus dem Vorrat `sicherung` | ja |
| `korrektur` | Verbessern nach Fehlern | nein (eintragbar) |

„Sicherung“ ist keine eigene Testart, sondern der Vorrat des Nachtests. Mit dem Nachtest zählt er also mit.

Regel ändern ohne neues Paket: `update schule.regel set wert = '["blocktest", "nachtest", "korrektur"]' where schluessel = 'wdh_test_arten';` – `'[]'` schaltet ab.

**App: keine Änderung.** Die Antwort des Tests bleibt wie bisher, ohne Wiederholungs-Einblendung.

## 4. Neue Regeln

`misch_jede_stau` 3, `misch_stau_ab` 0, `misch_ab_stau` 0, `wdh_test_arten` `["blocktest", "nachtest"]`. Das Paket legt sie nur an, wenn sie fehlen. Die Werte der Check-in-Regeln fasst es nicht an.

## 5. Hinweis für die App: Zeitansage im Check-in

Die Anzeige „ca. N Min.“ (`lernen.js`, zwei Stellen: `Math.ceil(ws.offen * 0.5)`) rechnet mit 30 s je Karte. Echt sind es rund 2 Minuten je Karte. Vorschlag: `Math.max(1, Math.round(ws.offen * 2))`.

## 6. Verhalten, das bleibt (geprüft im Nachbau)
- Eine per Mischkarte erledigte Etappe kommt am selben Tag nicht mehr im Check-in: Sie ist nicht mehr fällig, und die Runden-Etappe ist abgehakt.
- Eine im Check-in beantwortete Etappe kommt am selben Tag nicht als Mischkarte.
- **Offen:** Ist eine Mischkarte falsch, *bevor* die Tagesrunde angelegt ist, bleibt die Etappe fällig. Sie kann dann am selben Tag noch in den Check-in kommen (zweite Chance). Siehe offene Entscheidungen.
- Heft-Aufgaben (`zaehlt = nein`) und die Sperre der letzten 3 Lerntage gelten weiter. Fehler-Bordkarten (FB-S) bleiben die erste Wahl innerhalb einer Etappe.
- Unverändert bleiben Nachbessern (NB-S2) und Zieldatum (ZD-S2).

## 7. Später möglich (nicht gebaut)
**Erlass:** Nach direkter oder sauberer Landung und bestandener erster Wiederholung könnten 1–2 Wiederholungen entfallen. Die kleinste Form wäre eine Bedingung im Trigger `karte_wdh_ereignis` (Sprung auf Stufe 2 bzw. 3) und ein Vermerk in einer jsonb-Spalte. „Wieder gelandet“ lässt sich über `landung.wieder_gelandet` unterscheiden. Auf Wunsch des Nutzers zurückgestellt.

## 8. Offene Entscheidungen für den Nutzer
1. Ist eine Mischkarte falsch, bevor die Tagesrunde angelegt wird, darf die Etappe am selben Tag noch in den Check-in (Vorschlag des Projektleiters: so lassen).
2. Soll `korrektur` mitzählen? (Standard nein.)
