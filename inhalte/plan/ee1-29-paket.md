# EE1-29: Einspiel-Paket für 29 Erklärungs-Ergänzungen

Stand 12.12.2026. Gebaut und getestet von einem Helfer; eingespielt wird vom Projektleiter. Zweig `helfer-ee1-30` (ab origin/lernen-app 0a77e829; der Zweigname stammt aus der ersten Fassung).

## Was das Paket tut
Ergänzt in `schule.einheit.inhalt` (Erklärkarten je Etappe) 29 Wörterbuch- bzw. Regel-Einträge aus `erklaerung-ergaenzungen-vorschlag.json`: Nr. 1-25, 27, 28, 30, 31. **Zurückgestellt (Entscheidung des Nutzers): Nr. 26, 29, 32, 33.** Wortlaute unverändert. 16 Einheiten, 29 Etappen (Einheit 91 / zahlen.schranken fällt ganz heraus). Nr. 28 ersetzt den vorhandenen Eintrag „Zeichen umdrehen“ (so steht es im Vorschlag). Danach Themen-Dateien nachziehen (eigener Commit).

## Dateien (Generator: `python3 -I tools/erklaerung_ee1_29.py --pakete [--pruefen]`)
| Datei | Bytes | md5 |
|---|---|---|
| `tools/erklaerung_ee1_29.py` | 17107 | `b67bde092e9c633724c26ff79b63e0ec` |
| `tools/tests/aus/erklaerung_ee1_29_probe.sql` | 17282 | `6daa1097ae458aabd2b136a850853ffd` |
| `tools/tests/aus/erklaerung_ee1_29_einspielen.sql` | 17283 | `61623434f4c2410157a55c59be9dd431` |
| `tools/tests/aus/erklaerung_ee1_29_ruecknahme.sql` | 16817 | `71b55924ba0051861e108a5d90c3760d` |

Probe und Einspielen sind byte-gleich bis auf die Zeile `v_probe`. Je Datei ein `do`-Block, kein BEGIN/COMMIT, unter 20 KB. Die Daten und Wortlaute kommen aus `tools/erklaerung_sql.py`; dessen Schreibwege `--pakete` und `--themen` (33er-Fassung) sind gesperrt und verweisen auf den neuen Generator. Das alte Paket `erklaerung_ee1_*.sql` (33) darf nicht mehr eingespielt werden.

## Bindungen
- Je Ergänzung genau eine nicht ersetzte Einheit des Themas (oder seiner Teile 2/3) mit genau einer Etappe dieses Lernziels. Die Einheiten werden gesperrt (`for no key update`); die beim Sperren gefundene ID-Menge wird festgehalten, findet die Zielsuche danach andere IDs: Abbruch ohne Änderung.
- md5 des jsonb-Textes des betroffenen Feldes: Ist = `m_alt` → ergänzen; Ist = `m_neu` → schon eingespielt; alles andere (auch NULL, fehlendes Feld) → Abbruch. Das Soll-Feld wird in SQL gebaut und muss `m_neu` ergeben. Kollision (Wort schon im Wörterbuch) → Abbruch.
- Trigger auf `schule.einheit`: nur `einheit_schutz` (freigegebene Einheit darf `inhalt` nicht ändern): je Einheit kurz `geprueft` und zurück; Version und Freigabespalten bleiben gleich.
- Selbstprüfung: jedes Feld = `m_neu`, Ergänzung genau einmal enthalten.

## Nebenwirkungs-Erkennung (Umfang, ehrlich)
Erkannt, mit Abbruch und Rückrollen:
- Jede Änderung, auch Löschung, an `schule.einheit` (Zeilen ohne `inhalt`; Inhalt der übrigen Einheiten; Inhalt der betroffenen Einheiten außer den 29 Feldern), `schule.aufgabe`, `schule.aufgabe_fehlbild`, `schule.aufgabe_regel`: vollständiger, stabil nach Primärschlüssel sortierter md5-Fingerabdruck vorher/nachher (md5 über je Zeile-md5; NULL-sicher; keine festen Zahlen).
- Neu eingefügte oder geänderte Zeilen in irgendeiner Tabelle von `schule` (xmin der laufenden Transaktion; erwartet nur `einheit`, so viele Zeilen wie geänderte Einheiten).
Nicht erkannt: reine Löschungen in anderen Tabellen von `schule` als den vier genannten (xmin sieht sie nicht), Änderungen in anderen Schemas, DDL, Sequenzen, Benachrichtigungen und andere nicht rückrollbare Nebenwirkungen, Änderungen anderer Sitzungen nach dem Sperren der Einheiten (nur die Einheitszeilen sind gesperrt, die Aufgaben-Tabellen nicht). Bekannt ist als Nebenwirkung nur `einheit_schutz`, das nichts schreibt.
- Laufzeit lokal (Nachbau mit 34 240 / 10 709 / 3 377 Zeilen): Fingerabdrücke 119 + 27 + 6 ms, ganzer Lauf rund 0,35 s. Echte Größenordnung per SELECT gezählt: 34 240 / 10 709 / 3 377 Zeilen (25 MB / 2,7 MB / 0,4 MB), `statement_timeout` im Paket 120 s.

## Rücknahme
Alle 29 Felder müssen `m_neu` sein (schon `m_alt` → nichts zu tun; gemischt oder anderes → Abbruch ohne Änderung). Baut den Vorzustand zurück, prüft `m_alt`; gleiche Sperre, ID-Menge, Fingerabdrücke, Schreibprüfung.

## Befund gegen die echte Datenbank (nur SELECT, 12.12.)
Alle 29: genau 1 Treffer, Feld-md5 = `m_alt` (29 von 29), Soll-Feld = `m_neu` (29 von 29), keine Kollision, keine schon eingespielt. Gleich der Themen-Datei und dem Stand vom 2.12.

## Tests (lokal PostgreSQL 16.15; Nachbau mit den echten Feldern der 29 Zieletappen, echten Einheits-/Themen-IDs, Status, Trigger, Constraints)
- Probe: nichts geändert. Einspielen: Soll == Ist (alle Einheiten, 29 Felder). Zweitlauf: 0 neu / 29 schon ergänzt, nichts geändert. Rücknahme: Gesamtzustand md5-gleich Vorzustand; Zweitlauf und Rücknahme im Vorzustand ändern nichts; Wiedereinspielen identisch.
- 10 Abbruchfälle beim Einspielen (Wort geändert, JSON-null, Feld fehlt, Regel +1 Zeichen, 0 Treffer, `etappen` fehlt, 2 Treffer doppelt, 2 Treffer in zweiter Einheit des Themas, Nr. 28 anders, zwei Felder), 4 bei der Rücknahme (Eintrag verändert, NULL, Nr. 28 verändert, gemischt): jeweils nichts geändert.
- Negativtests Nebenwirkung (AFTER-Trigger auf `einheit`): Löschung einer Zeile in `aufgabe`, `aufgabe_fehlbild`, `aufgabe_regel` je in Probe, Einspielen und Rücknahme: Abbruch mit Benennung der Tabelle, alle vier Tabellen unverändert. Außerdem Fremdzeile in `einheit`, Änderung von `version`, Update in `aufgabe_regel`.
- Gesperrte ID-Menge: zweite Sitzung ändert während der Sperre die Zuordnung der Etappe (andere Einheit): Abbruch „Ziel-Einheiten nach dem Sperren andere als vorher“, nichts geändert.
- Teilzustand (1 schon eingespielt) ergänzt den Rest; Status `geprueft` läuft ohne Statuswechsel; ersetzte Altversion mit gleichem Lernziel wird ignoriert.
Grenzen: Die Zielfelder sind echt, übrige Karteninhalte und die Zeilen der drei Aufgaben-Tabellen im Nachbau sind synthetisch (nur Größenordnung). Nicht getestet: Lauf gegen die echte Datenbank, Supabase-Ausführungsweg (ein `execute`), echte Laufzeit dort, Anzeige in der App.

## Themen-Dateien und Release
- `python3 -I tools/erklaerung_ee1_29.py --themen` schreibt die 29 Ergänzungen in 15 Dateien `inhalte/themen/*.json` (`--themen --pruefen`: „29 von 29“); `zahlen.schranken.json` bleibt im Urzustand. Die Dateien sind nur Quelle für `schule.einheit_abgleichen`, nicht Teil der ausgelieferten App; ohne Nachziehen würde ein späterer Abgleich die Ergänzungen zurückschreiben.
- Die App liest die Erklärkarten zur Laufzeit aus der Datenbank (`schule_einheit_lesen` → `inhalt.etappen`): kein Release, keine Versions-/Cache-Nummer. Sichtbar nach dem nächsten Abruf (Kurzspeicher 15 s).

## Spätere Präzisierungen (notiert, NICHT umgesetzt; Wortlaute unverändert)
- Nr. 12 (Querschnitt): „quer durchschneidet“ präzisieren: Schnitt parallel zur Grundfläche.
- Nr. 20 (Asymptote): Regel gilt für a ≠ 0.
- Nr. 30 (π): 3,14 ist nur ein Näherungswert.
