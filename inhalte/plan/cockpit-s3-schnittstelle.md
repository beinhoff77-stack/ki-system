# COCKPIT-S3 – Zusatzfelder für das Lehrer-Cockpit (Fassung A, Entwurf 6)

Stand 04.12.2026 (nach Gegenprüfung 1400), gebaut, **nicht eingespielt**. Rein additiv in `schule.cockpit_lesen` und damit in `schule_cockpit_lesen`. Alle bisherigen Felder bleiben, wie sie sind; auch `stand` bleibt `2`.
- **Selbstprüfung** in Paket und Probe: je aktivem Kind ist die ganze Ausgabe ohne die neuen Felder vorher und nachher gleich.
- **Keine Änderung** an Wertung, Fenster oder Regeln.
- **Edge unverändert:** `lernen-api` prüft nur die Eingabe (`lernender_id`) und reicht das Ergebnis ungefiltert durch (`ergebnis: r`).
- **Erkennen auf der Seite:** Ein Server mit S3 liefert in jedem Flug den Schlüssel `stand` und in jeder Etappe den Schlüssel `antworten_gesamt`. Fehlen sie, ist es ein Server ohne S3.

## Je Etappe (`fluege[].etappen[]`)
Gilt für **jede** Etappe im Cockpit, auch für Etappen, die nur wegen Beobachten oder Besprechung dort stehen.

Alle acht Schlüssel sind **immer vorhanden**; `null` heißt „trifft nicht zu“. Das ist anders als bei den bisherigen Feldern, die bei `null` fehlen. Dafür steht `etappen` jetzt außerhalb des `jsonb_strip_nulls` des Flugs; der bisherige Inhalt jeder Etappe ist unverändert.

Quelle ist die Karte `schule.karte_stand` des Kindes für diese Etappe.

| Feld | Bedeutung | Beispiel |
|---|---|---|
| `gelandet_am` | Ortstag des Kindes (`schule.lern_datum`) von `sitzt_am`, **nur solange die Etappe sitzt**. `null` = nie gelandet oder **wieder offen**: Das alte Landedatum bleibt zwar in `karte_stand.sitzt_am` stehen, wird aber nicht als aktuelle Landung geliefert (im Test geprüft). Gespeichert ist nur die **letzte** Landung. | `"2026-11-21"` |
| `landung_art` | Wie die Etappe sitzt (Regel wie KIND-S1/ZD-S2), nur bei sitzender Etappe, sonst `null`. | `"sauber"` |
| `bordkarten` | Bordkarten der letzten **eigenen** Landung einer **sitzenden** Etappe, so wie sie bei der Landung gespeichert wurden (`karte_stand.landung.bordkarten`, `schule.landung_zaehlen`). Wieder offen: `null`. | `9` |
| `wdh_stufe` | `karte_stand.wdh_stufe` (0–4), nur bei sitzender Etappe. | `1` |
| `faellig_am` | Ortstag des gespeicherten `karte_stand.faellig_am`, nur bei sitzender Etappe. Siehe Hinweis unten. | `"2026-12-01"` |
| `wdh_faellig` | `schule.karte_faellig(karte_stand)`. Das ist dieselbe Entscheidung wie bei Mischkarten und Reisekarte, nicht nachgebaut. Ohne Karte `false`. | `true` |
| `wdh_in_lerntagen` | `schule.karte_wdh_in(karte_stand)` (LA-5): `0` = fällig – auf **beiden** Wegen, also auch bei einer schon fälligen Karte der alten Kalenderzählung; sonst Lerntage bis zur nächsten Wiederholung. `null` = Etappe sitzt nicht, oder Kalenderzählung (`faellig_am`) und noch **nicht** fällig. | `2` |
| `antworten_gesamt` | Wie viele Aufgaben dieser Etappe das Kind **tatsächlich bearbeitet** hat, über die ganze Zeit (siehe unten). | `19` |

### Werte von `landung_art`
- `direkt`, `sauber`, `sturm`: Art der letzten **eigenen** Landung. Eigen heißt: nicht gesetzt, Art gespeichert, und `landung.am` = `sitzt_am`.
- `gesetzt`: „Kann er“ oder „Kann er – aber wiederholen“ gesetzt (`gesetzt_am`), keine eigene Landung. Die Seite kennzeichnet das.
- `unbekannt`: Die Etappe sitzt, aber keine eigene Landung ist belegbar. Das betrifft Etappen, die vor AB-S gelandet sind, und „Sitzt wieder“ ohne neue Zählung. So bestätigt (Gegenprüfung 1400).

### `bordkarten`
- **Nur bei eigener Landung einer sitzenden Etappe**, sonst `null`.
- Gezählt werden die Übungen dieser Etappe ab Beginn bzw. ab „wieder offen“ bis zur Landung, ohne Mischkarten, Tests und 2. Anlauf.

### Was `antworten_gesamt` zählt
Gezählt werden die **tatsächlich bearbeiteten** Aufgaben: Grundmenge wie `bearbeitet` (`schule.cockpit_bearbeitungen`, eine Zeile je Bordkarte), über die ganze Zeit statt im Fenster und **ohne leere Testzeilen** (Gegenprüfung 1400).
- **Leere Testzeile:** die Zeile, die der Server beim Testabschluss für eine ausgelassene Testaufgabe anlegt. Erkannt wird sie mit **derselben Regel wie in der Cockpit-Nachprüfung** (Trigger `cockpit_versuch_erstwert`, COCKPIT-S2): `client_id` beginnt mit `srv:leer`, oder es ist eine Testantwort ohne `antwort`. Der Erzeuger übernimmt den Ausdruck wörtlich aus dem S2-Erzeuger; der Test prüft, dass er im S2-Trigger steht.
- **Zählt mit:**
  - beantwortete Aufgaben dieser Etappe (Einheit + Lernziel) aus Übung, Test, Korrektur und Sicherung;
  - tatsächlich abgeschickte Testaufgaben (Flugtest, Nachtragstest);
  - Wiederholungen und Mischkarten;
  - Antworten vor der Landung, mit Tipp gelöste Aufgaben.
- **Zählt nicht:**
  - ausgelassene Testaufgaben (leere Testzeilen);
  - der 2. Anlauf: Er gehört zur Bordkarte des 1. Anlaufs, die Bordkarte zählt einmal;
  - Knobelaufgaben (Typ `knobel`) und Expeditionen.
- **`bearbeitet` bleibt unverändert:** Die bisherige Kennzahl im Fenster zählt leere Testzeilen weiter mit. Deshalb kann `antworten_gesamt` kleiner sein als `bearbeitet`, wenn im Fenster ein Test mit ausgelassenen Aufgaben liegt.
- **Probe** (an den echten Daten, je Etappe):
  - `antworten_gesamt` = Zeilen von `cockpit_bearbeitungen(kind, 1900-01-01)` minus leere Testzeilen;
  - `antworten_gesamt` ≥ die im Fenster tatsächlich beantworteten (Bearbeitungen im Fenster minus leere Testzeilen).
- **Live-Hinweis** (Gegenprüfung 1400, vorher gezählt): Testkind 35 leere von 85 Testzeilen, Kind 1 und 2 derzeit 0. Die Lese-Datei zeigt je Kind `leere_testzeilen` / `testzeilen`.

### Fälligkeit: Lerntage haben Vorrang
Die Wiederholung zählt seit R3 in **Lerntagen** (`wdh_ab`, `wdh_lerntage`). **`wdh_faellig` und `wdh_in_lerntagen` haben Vorrang vor dem Kalenderdatum `faellig_am`.** `faellig_am` ist das daneben gespeicherte Kalenderdatum (Abstand 1/3/7/14/30 Kalendertage) und kann vom Lerntag-Stand abweichen.

| Lage | Anzeige |
|---|---|
| `wdh_faellig = true` (dann ist `wdh_in_lerntagen` immer `0`) | „fällig“ ohne Datum. Ob die Karte nach Lerntagen oder nach dem Kalender fällig wurde, ist an den Feldern nicht zu erkennen (Gegenprüfung 1405); `faellig_am` deshalb nicht als „fällig seit“ zeigen |
| `wdh_faellig = false`, `wdh_in_lerntagen` = n | „in n Lerntagen“, **nicht** `faellig_am` |
| `wdh_faellig = false`, `wdh_in_lerntagen = null`, Etappe sitzt | alte Kalenderzählung, noch nicht fällig: `faellig_am` als Datum („fällig am …“) |

Anzeige „↻ 2“: `wdh_stufe` 0–4; `thema_stufe` nennt `wdh_nr = wdh_stufe + 1` (höchstens 5). Welche Zahl die Seite zeigt, entscheidet der Entwurf.

## Je Flug (`fluege[].stand`)
`stand` steht in jedem Flug, als Objekt oder `null`.

Beispiel:

```json
{"art": "bei_etappe", "etappen_gesamt": 13, "gelandet": 4, "stufe": "dran", "fertig_am": null, "fertig_quelle": null}
```

**Beschriftung für die App: „4 von 13 gelandet“** (`gelandet` von `etappen_gesamt`).
- Das ist eine **Fortschrittszahl, keine Etappennummer**: Etappen werden in freier Reihenfolge gelandet, können gesetzt und wieder geöffnet werden.
- Das frühere Feld `etappe_nr` (= gelandet + 1) ist **gestrichen** (Gegenprüfung 1400). Es war nie live; eine „Etappe 5“ würde eine Reihenfolge behaupten, die es nicht gibt. Einfacher ist, nur `gelandet` zu liefern.

| Feld | Bedeutung | Beispiel |
|---|---|---|
| `art` | `fertig`, wenn `thema_stufe.stufe` `komplett` oder `wiederholung` ist – dieselbe Regel wie die Lehrplan-Matrix (SJ-S). Sonst `flugtest_offen`, wenn `thema_stufe.test_offen`. Sonst `bei_etappe`. | `"flugtest_offen"` |
| `etappen_gesamt` | `thema_stufe.etappen` (Etappen des Flugs, wie Reisekarte und Matrix). | `13` |
| `gelandet` | `thema_stufe.gelandet` (sitzende Etappen des Flugs); Fortschritt „4 von 13 gelandet“. | `4` |
| `stufe` | `thema_stufe.stufe` (`komplett`, `wiederholung`, `dran`, `kommt`, `nicht_im_plan`), zur Information. | `"dran"` |
| `fertig_am` | Nur bei `fertig`: Ortstag des Stempels (`schule.flug_erstabschluss.am`, wie `reise_karte.stempel_am`). Ohne Stempel das „Kann er“-Datum (`schule.kind_s1_flug_gesetzt`: `kann_schon_am`, sonst `wdh_gesetzt_am`), sonst `null`. | `"2026-11-22"` |
| `fertig_quelle` | `flugtest` (Stempel), `gesetzt` („Kann er“) oder `null`. | `"flugtest"` |

**Wann `stand` `null` ist:** wenn die Einheit des Flugs nicht die Einheit seines Themas ist (`schule.thema_einheit(thema_id) <> einheit_id`), zum Beispiel bei geteilten Flügen. Dann gäbe `thema_stufe` den Stand einer anderen Einheit. Die Lese-Datei zählt solche Flüge je Kind.

**Eine Wahrheit:** `thema_stufe` ist dieselbe Funktion, die Reisekarte und Lehrplan-Matrix je Flug aufrufen. Der Stempel ist derselbe wie in der Reisekarte. Die Regel für `fertig` ist die der Matrix. Eine Reihenfolge der Etappen wird nicht ausgewertet.

## Technik
- **Neu**, nur lesen, `jit off`, `revoke from public`; die Kette `api.schule_cockpit_lesen` (security definer) → `cockpit_lesen` läuft als Eigentümer:
  - `schule.cockpit_s3_etappe(kind, einheit, lernziel)`;
  - `schule.cockpit_s3_flug(kind, einheit, thema)`.
- **Geändert:** `schule.cockpit_lesen` an genau zwei Stellen:
  - hinter dem Etappen-Objekt `|| cockpit_s3_etappe(...)`;
  - `etappen` und `stand` des Flugs außerhalb von `jsonb_strip_nulls`.
- **Harte Bindung:** vorher prosrc-md5 `12ab7e2d22446b70baba35b1265f46bd`. Das ist der COCKPIT-S2-Stand; STUFE3-REGEL und KIND-S1 fassen `cockpit_lesen` nicht an, und auch keine spätere Migration. Nachher `3d6dd3d3c2512b4c7b963f6cfad08eb4`. Neue Funktionen (prosrc-md5): `cockpit_s3_etappe` `6460202249c378ccce4bc7d9e2331a9f`, `cockpit_s3_flug` `29adb33befd6d86cfeed02be3410486e`. Im Zweitlauf ändert sich nichts.
- **Voraussetzungen**, hart geprüft:
  - Funktionen: `cockpit_bearbeitungen`, `lern_datum`, `karte_faellig`, `karte_wdh_in`, `thema_stufe`, `thema_einheit`, `kind_s1_flug_gesetzt` (KIND-S1);
  - Spalten: `karte_stand` (`sitzt_am`, `landung_art`, `landung`, `gesetzt_am`, `wdh_stufe`, `faellig_am`), `flug_erstabschluss.am`, `versuch.anlauf`.
- **Laufzeit:**
  - Zusatz je Etappe: ein Zählen der Antworten (über `aufgabe` → `versuch` des Kindes) und ein Zugriff auf `karte_stand`.
  - Zusatz je Flug: ein Aufruf von `thema_stufe`.
  - Die Probe misst `cockpit_lesen` je Kind vorher und nachher (zweiter Aufruf). Im Nachbau wenige ms (Kind 1: 10 → 12 ms, Testkind 7 → 7 ms); die echte Messung macht der Koordinator nach dem Einbau.
- **Dateien:**
  - `tools/tests/cockpit_s3_einspielen.py` (Erzeuger), `tools/tests/cockpit_s3_test.py`;
  - `supabase/migrations/20261225_cockpit_s3.sql` = `tools/tests/aus/cockpit_s3_einspielen.sql`;
  - `cockpit_s3_probe.sql`;
  - `cockpit_s3_lesen.sql` (nur SELECT): md5 und Stellen, Voraussetzungen, je Kind Landungen nach Art, leere Testzeilen / Testzeilen, fällige Karten, Karten mit alter Zählung, Flüge ohne passende Einheit, nach dem Einspielen Zahl der Flüge ohne `stand`; Indizes auf `schule.versuch`.

## Nur an der echten Datenbank zu klären
- Ob `cockpit_lesen` live den prosrc-md5 `12ab7e2d…` hat (Lese-Datei, Feld `erwartet_vorher`).
- Laufzeit mit echten Daten. Die Probe meldet `ms vorher>nachher` je Kind. Die Lese-Datei zeigt die Indizes auf `schule.versuch` für das Zählen von `antworten_gesamt`.
- Wie viele Flüge im Cockpit keine passende Einheit ihres Themas haben (`stand` = `null`).
- Wie viele sitzende Etappen `unbekannt` sind (vor AB-S gelandet) und damit kein `bordkarten` haben.
