# WD-6 „Wiederholung gezielt“ – Schnittstelle Server ↔ App

Stand 02.12.2026 (Bau Server). Pakete: `tools/tests/aus/wd6_probe.sql`, `wd6_einspielen.sql` (= Migration `supabase/migrations/20261217_wd6_wiederholung_gezielt.sql`), `wd6_md5_lesen.sql`. Erzeuger `tools/tests/wd6_einspielen.py`, Test `tools/tests/wd6_test.py`. Nichts eingespielt.

Umfang nach den Entscheidungen des Nutzers: Mischkarten bauen fällige Wiederholungen ab, bei Stau kommen sie häufiger. Eine richtige Flugtest-Aufgabe bringt die Etappe eine Wiederholungsstufe nach vorn. Die Check-in-Größe bleibt dynamisch wie bisher (alle fälligen bis 12, bis Kl. 6 bis 10). Neu ist der **Erlass**: Nach guter Landung und bestandener erster Wiederholung entfallen Wiederholungen (Abschnitt 7).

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

## 3. Flugtest: eine richtige Lösung bringt die Etappe eine Stufe nach vorn

Neu sind der Trigger `versuch_test_wdh` (läuft nach dem Speichern eines Testversuchs) und die Funktion `schule.versuch_test_wdh()`. Bestehende Funktionen bleiben unverändert.

**Wann es zählt:**
- Die Antwort ist richtig, im 1. Versuch, ohne Tipp.
- Die Testart steht in der Regel `wdh_test_arten`.
- Die Aufgabe kommt aus den Vorräten `test`, `korrektur` oder `sicherung` und zählt. Heft-Aufgaben (`zaehlt = nein`) zählen nie.
- Die Etappe (`einheit_id` + `variante_gruppe`) ist gelandet.

Dann springt die Etappe **immer** eine Stufe nach vorn, egal ob sie fällig ist (Entscheidung des Nutzers). Der neue Abstand zählt ab dem Testtag. Die Buchung ist dieselbe wie bei der Mischkarte (WD-3).

| Lage der Etappe | Wirkung |
|---|---|
| fällig | Bestandene Wiederholung: Stufe + 1, Wiederholungs-Sterne (einmal je Fälligkeit), Etappe im heutigen Check-in abgehakt; nach der fünften Wiederholung abgelegt. Das macht der bestehende Trigger `karte_wdh_ereignis`. |
| nicht fällig | Nur der Sprung: Stufe + 1, neuer Abstand, **ohne Wiederholungs-Sterne**. Den Test belohnt schon der Test selbst; die Wiederholungs-Sterne gibt es dann bei der nächsten fälligen Wiederholung. |
| letzte Stufe und nicht fällig | Nichts. Ein Test legt nicht vorzeitig ab. |
| abgelegt (ohne Takt) oder nicht gelandet | Nichts |
| heute schon im Check-in, als Mischkarte oder beim Üben beantwortet | Springt trotzdem, weil der Nutzer „immer“ sagt. |
| dieselbe Etappe ein zweites Mal in **derselben** Testsitzung | Nichts – höchstens ein Sprung je Etappe und Testsitzung, **dauerhaft** (Vermerk in `schule.wdh_test_sprung`, auch wenn die Antwort später geändert wird) |

**Es zählt die Erstantwort einer Testkarte** (Gegenprüfung 1351):
- Gezählt wird nur die erste Antwort, mit der die Zeile in `schule.versuch` angelegt wird. Der Trigger läuft nach dem Anlegen.
- Ändert das Kind die Antwort vor dem Abgeben, überschreibt `test_antwort_intern` die vorhandene Zeile. Das ist keine neue Antwort und keine neue Buchung:
  - richtig → falsch nimmt den Sprung nicht zurück,
  - falsch → richtig bringt keinen Sprung.
- Der Vermerk je Testsitzung und Etappe entsteht **nur zusammen mit einer tatsächlichen Buchung** (Gegenprüfung 1353). Der Trigger sperrt erst die Karte der Etappe, prüft dann den Vermerk, bucht und legt den Vermerk nur an, wenn eine Zeile gebucht wurde. Danach bucht keine andere Karte derselben Etappe in dieser Sitzung mehr.
- Bucht eine richtige Erstantwort nicht, weil die Etappe gerade nicht sitzt, abgelegt ist oder die Obergrenze erreicht ist, bleibt der Weg frei. Eine spätere richtige Erstantwort auf eine andere Karte derselben Sitzung kann dann buchen.
- Geprüft sind die Folgen richtig→falsch→zweite Karte richtig (ein Sprung) und falsch→richtig (kein Sprung, eine andere Karte richtig = ein Sprung), im Nachbau und im Probe-Paket.

Falsch, mit Tipp oder im 2. Versuch: nichts. Ein Test verschlechtert den Takt nie. Nachweis, `lernziel_stand` und Testergebnis bucht der Test wie bisher. `karte_stand.richtig` zählt um 1 hoch wie bei der Mischkarte; es gibt keinen Mischkarten-Beleg. `karte_sicher` hängt wie immer an der Wiederholungsstufe.

**Testarten** (Spalte `testsitzung.art`):

| Art | Was | zählt |
|---|---|---|
| `blocktest` | Flugtest. Der Nachtragstest ist ebenfalls `blocktest` (nach abgeschlossenem Flugtest). | **ja** (Standard) |
| `nachtest` | Nachtest; die Aufgaben kommen aus dem Vorrat `sicherung`. Bei den Kindern bisher nie gelaufen. | nein, zuschaltbar |
| `korrektur` | Verbessern nach Fehlern | nein, zuschaltbar |

Zuschalten ohne neues Paket: `update schule.regel set wert = '["blocktest", "nachtest"]' where schluessel = 'wdh_test_arten';`. Mit `'[]'` ist es aus.

**App: keine Änderung.** Die Antwort des Tests bleibt wie bisher, ohne Wiederholungs-Einblendung.

## 3a. Check-in: unverändert (Entscheidung des Nutzers)

Das Paket fasst `wdh_runde_*` nicht an. Es gilt weiter:
- alle fälligen Etappen bis zur Obergrenze: `wdh_runde_max` 12, bis Kl. 6 `wdh_runde_max_bis_kl6` 10
- Teiler 1
- `wdh_runde_min` 6

**Ist an einem Lerntag nichts fällig, gibt es keinen Check-in:**
- Server: `wdh_runde_groesse(l, 0)` ergibt 0. `wdh_runde_min` ist keine Mindestrunde, sondern bedeutet „bis zu dieser Zahl alle“ (`20261122_wd_s_wiederholungen.sql`, `wdh_runde_groesse`).
- `wdh_runde_holen` legt eine Runde mit `ziel` 0 an, ohne Etappen (`20261122_wd_s3_frische_aufgaben.sql`, `v_ziel := least(...)` / `insert into schule.wdh_runde`).
- `wiederholung_intern` liefert dann `runde` 0 und `aufgaben` [] (Bedingung: offene Runden-Etappe oder fällig).
- App: `lernWdhStand` (`lernen.js`) rechnet `offen` = 0. Die Ansage „Erst N Bordkarten Check-in“ erscheint nur bei `ws.offen` > 0, also nicht. Auch Extras gibt es nur, wenn etwas fällig ist.
- Mischkarten kommen weiter aus gelandeten, nicht fälligen Etappen, ohne Wiederholungs-Buchung.

Das Probe-Paket zeigt je Lernendem die Rundengröße (vorher/nachher gleich), die Testaufgaben der letzten 28 Tage, die gesprungen wären (Näherung), und zum Erlass den offenen Anspruch sowie die Zahl, die eine Rückwirkung beträfe.

## 4. Neue Regeln

`misch_jede_stau` 3, `misch_stau_ab` 0, `misch_ab_stau` 0, `wdh_test_arten` `["blocktest"]`. Das Paket legt sie nur an, wenn sie fehlen. Die Check-in-Regeln fasst es nicht an.

## 5. Hinweis für die App: Zeitansage im Check-in

Die Anzeige „ca. N Min.“ (`lernen.js`, zwei Stellen: `Math.ceil(ws.offen * 0.5)`) rechnet mit 30 s je Karte. Echt sind es rund 2 Minuten je Karte. Vorschlag: `Math.max(1, Math.round(ws.offen * 2))`.

## 6. Verhalten, das bleibt (geprüft im Nachbau)
- Eine per Mischkarte erledigte Etappe kommt am selben Tag nicht mehr im Check-in: Sie ist nicht mehr fällig, und die Runden-Etappe ist abgehakt.
- Eine im Check-in beantwortete Etappe kommt am selben Tag nicht als Mischkarte.
- **Offen:** Ist eine Mischkarte falsch, *bevor* die Tagesrunde angelegt ist, bleibt die Etappe fällig. Sie kann dann am selben Tag noch in den Check-in kommen (zweite Chance). Siehe offene Entscheidungen.
- Heft-Aufgaben (`zaehlt = nein`) und die Sperre der letzten 3 Lerntage gelten weiter. Fehler-Bordkarten (FB-S) bleiben die erste Wahl innerhalb einer Etappe.
- Unverändert bleiben Nachbessern (NB-S2) und Zieldatum (ZD-S2).

## 7. Erlass (Entscheidung des Nutzers: „Schwerpunkt auf das, wo es wirklich üben muss“)

Gebaut im Trigger `karte_wdh_ereignis`. Neue Spalten in `schule.karte_stand`:
- `wdh_erlass` (jsonb) – der Vermerk
- `wdh_sprung` (smallint, Standard 0) – Zähler der übersprungenen Wiederholungen

**Regel:**
- „Erste Wiederholung“ ist die erste fällige Wiederholung seit der Landung, egal ob im Check-in, als Mischkarte oder im Flugtest (Etappe fällig).
- Wird sie bestanden (richtig, 1. Versuch, ohne Tipp), entfallen Wiederholungen:
  - **direkt** gelandet: `wdh_erlass_direkt` = 2. Die Etappe geht nach der 1-Tages-Wiederholung auf Stufe 3 (Abstand 14 Lerntage), dann 30, dann abgelegt.
  - **sauber** gelandet: `wdh_erlass_sauber` = 1. Stufe 2, Abstand 7.
- Kein Erlass bei:
  - sturm, ohne Landungsart (Altbestand) und gesetzten Etappen
  - „wieder gelandet“ (Nachbessern: `landung.wieder_gelandet`)
  - wenn die erste Wiederholung falsch, mit Tipp oder im 2. Versuch beantwortet wurde
- Einmal je Landung. Eine neue Landung, Wiederöffnen oder eine Rücknahme setzt Vermerk und Zähler zurück.
- Fehler nach dem Erlass: normaler Takt (Stufe − 1).

**Vermerk** `wdh_erlass`: `{erlassen 0–2, bestanden, art, weg: checkin|misch|test, am, sterne}`. Bedeutung der Werte:
- null: Die erste Wiederholung steht noch aus.
- `{"vor_wd6": true}`: Die Etappe wurde vor WD-6 schon wiederholt. Es gibt keine Rückwirkung; das Probe-Paket zählt je Lernendem, wie viele es beträfe.

**Obergrenze mit dem Flugtest-Sprung:** `wdh_spruenge_max` = 2 übersprungene Wiederholungen je Landung insgesamt. Es zählen:
- Erlass
- Flugtest-Sprünge einer **nicht fälligen** Etappe

Ein Flugtest-Sprung einer fälligen Etappe ist eine echte bestandene Wiederholung und zählt nicht. So bleiben jeder Etappe mindestens drei echte Abrufe.

**Reihenfolge:**
- Flugtest vor der ersten Wiederholung (Stufe 0, nicht fällig):
  - Die Etappe springt auf Stufe 1, der Zähler steht auf 1.
  - Die nächste tatsächlich abgelegte fällige Wiederholung ist die „erste“ und löst den Erlass aus. Wegen der Obergrenze entfällt dann nur noch 1 (direkt: Stufe 3, 14).
- Flugtest nach dem Erlass (direkt: Zähler 2): Die nicht fällige Etappe springt nicht mehr. Ist sie fällig, zählt der Test als echte Wiederholung.

**Sterne:** Vorschlag und Standard: Für erlassene Wiederholungen werden die Wiederholungs-Sterne gutgeschrieben (`wdh_erlass_sterne` = 1). Sonst würde der Erlass gerade die Kinder bestrafen, die sauber gelandet sind. Die Gutschrift kommt zusammen mit der bestandenen ersten Wiederholung: 10 je erlassener Wiederholung, Grund `wdh`, Bezug `wdh_erlass:…`. `0` schaltet sie ab.
- Flugtest-Sprünge nicht fälliger Etappen bringen keine Wiederholungs-Sterne.
- In der Antwort von `schule_uebung_pruefen` zählen die Erlass-Sterne in `wiederholung.sterne` mit. `stufe_neu` und `naechste_in` zeigen den Sprung (z. B. „nächste in 14“).

**App:** keine Änderung nötig.

## 8. Offene Entscheidungen für den Nutzer
1. Ist eine Mischkarte falsch, bevor die Tagesrunde angelegt wird, darf die Etappe am selben Tag noch in den Check-in (Vorschlag des Projektleiters: so lassen).
2. Sterne für den Sprung einer nicht fälligen Etappe: Vorschlag keine (siehe Abschnitt 3).
3. Nachtest oder Korrektur zuschalten? (Standard: nur Flugtest und Nachtragstest.)
4. Obergrenze `wdh_spruenge_max` = 2 (mindestens drei echte Abrufe je Etappe).

Entschieden (02.12.): Erlass-Sterne ja; Check-in-Größe dynamisch wie bisher (12/10).
