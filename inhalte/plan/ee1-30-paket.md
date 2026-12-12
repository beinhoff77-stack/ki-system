# EE1-30: Einspiel-Paket für 30 Erklärungs-Ergänzungen

Stand 12.12.2026. Gebaut und getestet von einem Helfer; eingespielt wird vom Projektleiter. Zweig `helfer-ee1-30` (ab origin/lernen-app 0a77e829).

## Was das Paket tut
Ergänzt in `schule.einheit.inhalt` (Erklärkarten je Etappe) 30 Wörterbuch- bzw. Regel-Einträge aus `erklaerung-ergaenzungen-vorschlag.json` (Nr. 1-25, 27, 28, 30, 31, 33; **ohne 26, 29, 32**, Entscheidung des Nutzers). Wortlaute unverändert. 17 Einheiten, 30 Etappen. Nr. 28 ersetzt den vorhandenen Eintrag „Zeichen umdrehen“ (so steht es im Vorschlag). Danach sind die Themen-Dateien nachzuziehen (eigener Commit, siehe unten).

## Dateien (Generator: `python3 -I tools/erklaerung_ee1_30.py --pakete [--pruefen]`)
| Datei | Bytes | md5 |
|---|---|---|
| `tools/erklaerung_ee1_30.py` | 16144 | `2f00747a70ab0e3bc637498b39946076` |
| `tools/tests/aus/erklaerung_ee1_30_probe.sql` | 16596 | `2de743fd36f1bfe51b8cf5c5ac337e7c` |
| `tools/tests/aus/erklaerung_ee1_30_einspielen.sql` | 16597 | `0c0dccc649b47d214fe5ec28218475c6` |
| `tools/tests/aus/erklaerung_ee1_30_ruecknahme.sql` | 16079 | `917571788d7c8306d7a25b3327c645ba` |

Probe und Einspielen sind byte-gleich bis auf die Zeile `v_probe`. Je Datei genau ein `do`-Block, kein BEGIN/COMMIT, kein Aufteilen nötig (unter 20 KB). Der Generator holt Daten und Wortlaute aus `tools/erklaerung_sql.py` (unverändert); das alte Paket (`erklaerung_ee1_*.sql`, 33) bleibt unangetastet und darf nicht mehr eingespielt werden.

## Bindungen (am Inhalt, nicht an der Existenz)
- Je Ergänzung genau eine nicht ersetzte Einheit des Themas (oder seiner Teile 2/3) mit genau einer Etappe dieses Lernziels; sonst Abbruch.
- md5 des jsonb-Textes des betroffenen Feldes: Ist = `m_alt` → ergänzen; Ist = `m_neu` → schon eingespielt, nichts tun; alles andere (auch NULL, fehlendes Feld) → Abbruch ohne Änderung. Das neue Feld wird in SQL aus Ist + Zusatz gebaut und muss `m_neu` ergeben (prüft den Wortlaut im Paket).
- Einheiten werden vor den Prüfungen gesperrt (`for no key update`). Kollision (Wort schon im Wörterbuch) → Abbruch.
- Trigger auf `schule.einheit`: nur `einheit_schutz` (BEFORE UPDATE: freigegebene Einheit darf `inhalt` nicht ändern). Alle 17 Einheiten sind `freigegeben`; das Paket setzt je Einheit kurz `geprueft` und zurück, Version/Freigabespalten bleiben gleich. Weitere Trigger oder Revisionsspalten gibt es nicht (pg_get_triggerdef gelesen).
- Rest-Fingerabdrücke vorher/nachher: Einheitszeilen ohne inhalt, Inhalt der übrigen Einheiten, Inhalt der betroffenen Einheiten ohne die 30 Felder. Schreibprüfung per xmin über alle Tabellen von `schule` (erwartet nur `einheit`, so viele Zeilen wie geänderte Einheiten; keine festen Gesamtzahlen). Selbstprüfung am Ende: md5 jedes Feldes = `m_neu`, Ergänzung genau einmal enthalten.
- Nicht mehr enthalten gegenüber dem alten Paket: Fingerabdruck von `aufgabe`, `aufgabe_fehlbild`, `aufgabe_regel` (die xmin-Schreibprüfung deckt Schreibzugriffe dort ab).
- Rücknahme: alle 30 Felder müssen `m_neu` sein (schon `m_alt` → nichts zu tun; gemischt oder anderes → Abbruch ohne Änderung); baut den Vorzustand zurück, prüft `m_alt`, gleiche Rest- und Schreibprüfungen.

## Befund gegen die echte Datenbank (nur SELECT, 12.12.)
Alle 30: genau 1 Treffer, Feld-md5 = `m_alt` (also identisch mit der Themen-Datei und mit dem Stand vom 2.12.), Soll-Feld ergibt `m_neu`, keine Kollision. Die Fachwörter vom 9.12. und die Katalogpakete haben keine der 30 Etappen berührt (die FBR-Etappen sind andere). Nr. 28: vorhandener Eintrag „Zeichen umdrehen“ = Wortlaut vor EE1, wird wie vorgesehen ersetzt.

## Test (lokal PostgreSQL 16.15, Nachbau mit den echten Feldern der 30 Etappen, echte Einheits-/Themen-IDs, Status, Trigger, Constraints)
Läufe: Probe → Zustand md5-gleich. Einspielen → Soll == Ist (ganze Inhalte aller 18 Einheiten, 30 Felder verschieden), Zeilen außer inhalt md5-gleich. Zweitlauf → 0 neu / 30 schon ergänzt, nichts geändert. Probe nach Einspielen → bestanden. Rücknahme → Gesamtzustand md5-gleich Vorzustand. Rücknahme-Zweitlauf und Rücknahme im Vorzustand → nichts geändert. Wiedereinspielen → identisch.
Abbrüche ohne Änderung (alle bestätigt): Wort geändert; Feld JSON-null; Feld fehlt (NULL); Regel um ein Zeichen verändert; Etappe 0 Treffer (umbenannt / `etappen` fehlt); Etappe 2 Treffer (doppelt / zweite aktive Einheit des Themas); Nr. 28 anders formuliert; zwei Felder gleichzeitig (2 Befunde); Probe bei verändertem Feld; Sabotage-Trigger (Fremdzeile in Einheit, Schreiben in `aufgabe`, Änderung von `version`) → Rest-/Schreibprüfung/Zeilenprüfung greifen; Rücknahme bei verändertem Eintrag, bei NULL, bei verändertem Ersatzeintrag (Nr. 28), gemischt (29 eingespielt, 1 nicht), Sabotage. Teilzustand (1 schon eingespielt) → ergänzt den Rest (29 neu, 1 fertig), Endstand = Volleinspielung. Einheit `geprueft` statt `freigegeben` → läuft ohne Statuswechsel. Ersetzte Altversion mit gleichem Lernziel wird ignoriert.

## Themen-Dateien (`--themen`) und Release
- `python3 -I tools/erklaerung_ee1_30.py --themen` schreibt dieselben 30 Ergänzungen in 16 Dateien `inhalte/themen/*.json` (Commit auf diesem Zweig: 121 Zeilen +, 5 −, nur die Ergänzungen). `--themen --pruefen`: „30 von 30“. `tools/inhalt_pruefen.py` auf diesen Dateien: Exit 0.
- Diese Dateien sind nur Quelle für `schule.einheit_abgleichen(p)` (ersetzt `inhalt` vollständig aus der Datei). Sie stehen nicht in der Service-Worker-Hülle und werden nicht ausgeliefert. Ohne Nachziehen würde ein späterer Abgleich die Ergänzungen zurückschreiben. Reihenfolge: Paket einspielen, dann Themen-Commit übernehmen; die Bindung (`m_alt`) kommt aus dem Vorzustand der Datenbank, nicht aus den Dateien, das Paket ist also unabhängig davon, ob die Dateien schon nachgezogen sind.
- Die App liest die Erklärkarten zur Laufzeit aus der Datenbank (`schule_einheit_lesen` liefert `inhalt.etappen`; `lernErklaerung` zeigt `woerter`/`regel`). Kein Release, keine Versions-/Cache-Nummer nötig; sichtbar nach dem nächsten Abruf (lokaler Kurzspeicher 15 s, Service Worker cached die Datenbank-Abrufe nicht). Die Themen-Dateien wirken ohne Release, weil sie nur Quelle sind.

## Bekannte Grenzen
- Die Erklärkarten im Nachbau enthalten nur die 30 Zielfelder echt; übrige Karteninhalte (Titel, Einstieg, andere Etappen, Aufgaben) sind Platzhalter. Der Rest-Fingerabdruck ist damit strukturell, nicht an den echten Resttexten getestet.
- Nicht getestet: Lauf gegen die echte Datenbank (verboten), parallele Zugriffe/Sperrwartezeit, Supabase-Ausführungsweg (ein `execute` mit dem ganzen Dateiinhalt), `aufgabe`-Fingerabdrücke (entfallen), Anzeige in der App.
- Die Etappe wird nur über das Lernziel gefunden; legt jemand später eine zweite aktive Einheit mit gleichem Lernziel an, bricht das Paket ab (gewollt).
- `m_alt`/`m_neu` setzen voraus, dass `jsonb::text` und Python-`json.dumps` gleich ausgeben (für die hier vorkommenden Texte durch den Lauf gegen die echte Datenbank bestätigt).
