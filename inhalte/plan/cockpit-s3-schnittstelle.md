# COCKPIT-S3 – Zusatzfelder für das Lehrer-Cockpit (Fassung A, Entwurf 6)

Stand 03.12.2026, gebaut, **nicht eingespielt**. Rein additiv in `schule.cockpit_lesen` und damit in `schule_cockpit_lesen`. Alle bisherigen Felder bleiben, wie sie sind; auch `stand` bleibt `2`.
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
| `gelandet_am` | Ortstag des Kindes (`schule.lern_datum`) von `sitzt_am`, solange die Etappe sitzt. `null` = nie gelandet oder wieder offen. Gespeichert ist nur die **letzte** Landung. | `"2026-11-21"` |
| `landung_art` | Wie die Etappe sitzt (Regel wie KIND-S1/ZD-S2), nur bei sitzender Etappe, sonst `null`. | `"sauber"` |
| `bordkarten` | Bordkarten der letzten **eigenen** Landung, so wie sie bei der Landung gespeichert wurden (`karte_stand.landung.bordkarten`, `schule.landung_zaehlen`). | `9` |
| `wdh_stufe` | `karte_stand.wdh_stufe` (0–4), nur bei sitzender Etappe. | `1` |
| `faellig_am` | Ortstag des gespeicherten `karte_stand.faellig_am`, nur bei sitzender Etappe. Siehe Hinweis unten. | `"2026-12-01"` |
| `wdh_faellig` | `schule.karte_faellig(karte_stand)`. Das ist dieselbe Entscheidung wie bei Mischkarten und Reisekarte, nicht nachgebaut. Ohne Karte `false`. | `true` |
| `wdh_in_lerntagen` | `schule.karte_wdh_in(karte_stand)` (LA-5): `0` = fällig, sonst Lerntage bis zur nächsten Wiederholung; `null` = nicht sitzend oder alte Zählung über `faellig_am`. | `2` |
| `antworten_gesamt` | Alle Bordkarten des Kindes zu dieser Etappe **überhaupt**, ohne Fenster (siehe unten). | `19` |

### Werte von `landung_art`
- `direkt`, `sauber`, `sturm`: Art der letzten **eigenen** Landung. Eigen heißt: nicht gesetzt, Art gespeichert, und `landung.am` = `sitzt_am`.
- `gesetzt`: „Kann er“ oder „Kann er – aber wiederholen“ gesetzt (`gesetzt_am`), keine eigene Landung. Die Seite kennzeichnet das.
- `unbekannt`: Die Etappe sitzt, aber keine eigene Landung ist gespeichert. Das betrifft Etappen, die vor AB-S gelandet sind, und „Sitzt wieder“ ohne neue Zählung.

### `bordkarten`
- **Nur bei eigener Landung**, sonst `null`.
- Gezählt werden die Übungen dieser Etappe ab Beginn bzw. ab „wieder offen“ bis zur Landung, ohne Mischkarten, Tests und 2. Anlauf.

### Was `antworten_gesamt` zählt
Gezählt wird **dieselbe Menge wie `bearbeitet`** (`schule.cockpit_bearbeitungen`, eine Zeile je Bordkarte), nur über die ganze Zeit statt im Fenster.
- **Zählt mit:**
  - Antworten des Kindes auf Aufgaben dieser Etappe (Einheit + Lernziel) aus Übung, Test, Korrektur und Sicherung;
  - Flugtests und Nachtragstests;
  - Wiederholungen und Mischkarten;
  - Antworten vor der Landung;
  - leere Server-Zeilen für unbeantwortete Testaufgaben. Sie zählen auch bei `bearbeitet` mit.
- **Zählt nicht:**
  - der 2. Anlauf (er gehört zur Bordkarte des 1. Anlaufs);
  - Knobelaufgaben (Typ `knobel`) und Expeditionen.
- Mit Tipp gelöste Bordkarten zählen mit.
- Die Probe prüft an den echten Daten je Etappe, dass `antworten_gesamt` = Zahl der Zeilen von `cockpit_bearbeitungen(kind, 1900-01-01)` ist und mindestens `bearbeitet`.

### Hinweis zu „fällig“
Die Wiederholung zählt seit R3 in **Lerntagen** (`wdh_ab`, `wdh_lerntage`). `faellig_am` ist das daneben gespeicherte Kalenderdatum (Abstand 1/3/7/14/30 Kalendertage) und kann vom Lerntag-Stand abweichen. Für die Seite:
- `wdh_faellig = true` → „fällig“. `faellig_am` ist dann nur genau, wenn `wdh_in_lerntagen` `null` ist (alte Zählung); sonst ohne Datum anzeigen.
- `wdh_faellig = false` und `wdh_in_lerntagen` = n → „in n Lerntagen“.
- `wdh_in_lerntagen = null` (alte Zählung) → `faellig_am` als Datum.
- Anzeige „↻ 2“: `wdh_stufe` 0–4; `thema_stufe` nennt `wdh_nr = wdh_stufe + 1` (höchstens 5). Welche Zahl die Seite zeigt, entscheidet der Entwurf.

## Je Flug (`fluege[].stand`)
`stand` steht in jedem Flug, als Objekt oder `null`.

Beispiel für „Etappe 5 von 13“:

```json
{"art": "bei_etappe", "etappe_nr": 5, "etappen_gesamt": 13, "gelandet": 4, "stufe": "dran", "fertig_am": null, "fertig_quelle": null}
```

| Feld | Bedeutung | Beispiel |
|---|---|---|
| `art` | `fertig`, wenn `thema_stufe.stufe` `komplett` oder `wiederholung` ist – dieselbe Regel wie die Lehrplan-Matrix (SJ-S). Sonst `flugtest_offen`, wenn `thema_stufe.test_offen`. Sonst `bei_etappe`. | `"flugtest_offen"` |
| `etappe_nr` | Nur bei `bei_etappe`: gelandete Etappen + 1, höchstens `etappen_gesamt`. | `5` |
| `etappen_gesamt` | `thema_stufe.etappen` (Etappen des Flugs, wie Reisekarte und Matrix). | `13` |
| `gelandet` | `thema_stufe.gelandet` (sitzende Etappen des Flugs). | `4` |
| `stufe` | `thema_stufe.stufe` (`komplett`, `wiederholung`, `dran`, `kommt`, `nicht_im_plan`), zur Information. | `"dran"` |
| `fertig_am` | Nur bei `fertig`: Ortstag des Stempels (`schule.flug_erstabschluss.am`, wie `reise_karte.stempel_am`). Ohne Stempel das „Kann er“-Datum (`schule.kind_s1_flug_gesetzt`: `kann_schon_am`, sonst `wdh_gesetzt_am`), sonst `null`. | `"2026-11-22"` |
| `fertig_quelle` | `flugtest` (Stempel), `gesetzt` („Kann er“) oder `null`. | `"flugtest"` |

**Wann `stand` `null` ist:** wenn die Einheit des Flugs nicht die Einheit seines Themas ist (`schule.thema_einheit(thema_id) <> einheit_id`), zum Beispiel bei geteilten Flügen. Dann gäbe `thema_stufe` den Stand einer anderen Einheit. Die Lese-Datei zählt solche Flüge je Kind.

**Eine Wahrheit:** `thema_stufe` ist dieselbe Funktion, die Reisekarte und Lehrplan-Matrix je Flug aufrufen. Der Stempel ist derselbe wie in der Reisekarte. Die Regel für `fertig` ist die der Matrix. `etappe_nr` ist nur die Zählweise „gelandet + 1“; eine Reihenfolge der Etappen wird nicht ausgewertet.

## Technik
- **Neu**, nur lesen, `jit off`, `revoke from public`; die Kette `api.schule_cockpit_lesen` (security definer) → `cockpit_lesen` läuft als Eigentümer:
  - `schule.cockpit_s3_etappe(kind, einheit, lernziel)`;
  - `schule.cockpit_s3_flug(kind, einheit, thema)`.
- **Geändert:** `schule.cockpit_lesen` an genau zwei Stellen:
  - hinter dem Etappen-Objekt `|| cockpit_s3_etappe(...)`;
  - `etappen` und `stand` des Flugs außerhalb von `jsonb_strip_nulls`.
- **Harte Bindung:** vorher prosrc-md5 `12ab7e2d22446b70baba35b1265f46bd`. Das ist der COCKPIT-S2-Stand; STUFE3-REGEL und KIND-S1 fassen `cockpit_lesen` nicht an, und auch keine spätere Migration. Nachher `3d6dd3d3c2512b4c7b963f6cfad08eb4`. Im Zweitlauf ändert sich nichts.
- **Voraussetzungen**, hart geprüft:
  - Funktionen: `cockpit_bearbeitungen`, `lern_datum`, `karte_faellig`, `karte_wdh_in`, `thema_stufe`, `thema_einheit`, `kind_s1_flug_gesetzt` (KIND-S1);
  - Spalten: `karte_stand` (`sitzt_am`, `landung_art`, `landung`, `gesetzt_am`, `wdh_stufe`, `faellig_am`), `flug_erstabschluss.am`, `versuch.anlauf`.
- **Laufzeit:**
  - Zusatz je Etappe: ein Zählen der Antworten (über `aufgabe` → `versuch` des Kindes) und ein Zugriff auf `karte_stand`.
  - Zusatz je Flug: ein Aufruf von `thema_stufe`.
  - Die Probe misst `cockpit_lesen` je Kind vorher und nachher (zweiter Aufruf). Im Nachbau: 15 → 22 ms und 6 → 14 ms.
- **Dateien:**
  - `tools/tests/cockpit_s3_einspielen.py` (Erzeuger), `tools/tests/cockpit_s3_test.py`;
  - `supabase/migrations/20261225_cockpit_s3.sql` = `tools/tests/aus/cockpit_s3_einspielen.sql`;
  - `cockpit_s3_probe.sql`;
  - `cockpit_s3_lesen.sql` (nur SELECT): md5 und Stellen, Voraussetzungen, je Kind Landungen nach Art, fällige Karten, Karten mit alter Zählung, Flüge ohne passende Einheit, nach dem Einspielen Zahl der Flüge ohne `stand`; Indizes auf `schule.versuch`.

## Nur an der echten Datenbank zu klären
- Ob `cockpit_lesen` live den prosrc-md5 `12ab7e2d…` hat (Lese-Datei, Feld `erwartet_vorher`).
- Laufzeit mit echten Daten. Die Probe meldet `ms vorher>nachher` je Kind. Die Lese-Datei zeigt die Indizes auf `schule.versuch` für das Zählen von `antworten_gesamt`.
- Wie viele Flüge im Cockpit keine passende Einheit ihres Themas haben (`stand` = `null`).
- Wie viele sitzende Etappen `unbekannt` sind (vor AB-S gelandet) und damit kein `bordkarten` haben.
