# Expeditionen: Staffelung (eine neue Expedition alle N Lerntage)

Stand: Entwurf des Helfers, nichts eingespielt. Zweig `helfer-expeditionen-staffel`. Keine Kinderdaten in dieser Datei.

## Regel (fünf Sätze)
1. Regel `expedition_abstand_lerntage` (Zahl 0 bis 40, Standard 15, 0 = keine Staffelung wie bisher), auf der Einstellungsseite änderbar, gezählt in Lerntagen (`schule.lerntag`, Fach Mathematik).
2. Eine Expedition, deren Voraussetzungen erfüllt sind, ist nur sichtbar ("angeboten"), wenn für sie eine Zeile in `expedition_angebot` steht; die übrigen warten und gelten als "bald".
3. Es wird höchstens eine wartende Expedition freigegeben, und zwar wenn seit dem Angebot der zuletzt freigegebenen Expedition mindestens N Lerntage vergangen sind (der Tag des Angebots zählt nicht); das erste Angebot eines Kindes kommt sofort.
4. Reihenfolge der Wartenden: am längsten bereit zuerst (jüngste Landung der Voraussetzungen), bei Gleichstand nach fester Reihenfolge (Expeditions-Nr.).
5. Geprüft wird bei jeder Landung und beim ersten Versuch eines Lerntags (zweiter Anstoß, kein Cron, kein Dauerläufer); sichtbare Angebote werden nie zurückgenommen, auch nicht bei Änderung von N.

## Entscheidungen mit Gründen
- Zählung ab dem Angebot, nicht ab Abschluss: gleichmäßig über das Jahr, Trödeln oder Warten des Kindes verschiebt nichts; ein "später" hält die Uhr nicht an.
- Offene oder begonnene Expedition sperrt nichts: sonst würde eine liegengelassene Expedition alles blockieren.
- Bestehendes Angebot bleibt; die Uhr startet bei dessen Angebotsdatum.
- N ändern: wirkt beim nächsten Anstoß; kleineres N gibt früher frei, größeres N hält nur Wartende zurück.
- Aufholen: der Lerntag-Anstoß gibt eine überfällige Expedition schon beim ersten Versuch des Tages frei, auch wenn keine Landung stattfindet.
- Keine neue Spalte: "Zeile vorhanden" = freigegeben. Backfill beim Einspielen: sichtbare Expeditionen ohne Zeile bekommen eine (Angebotszeit = jetzt).
- "Später" bleibt wie heute (bis Tagesende ausgeblendet); auf Wartenden nicht möglich.

## Pakete (tools/tests/aus/)
`ex_staffel_regel_*` (Regel, Katalogzeile, Texte der Einstellungsseite, `einst_lesen` Gruppe "Expeditionen") und `ex_staffel_funktionen_*` (je `probe`, `einspielen`, `ruecknahme`): neue Funktionen `expedition_wartend`, `expedition_staffel_nachziehen`, `expedition_staffel`, `expedition_lerntag_ausloesen`, Trigger `expedition_lerntag_angebot` auf `schule.lerntag`; geändert `expedition_zustand`, `expedition_angebot_pruefen`, `expedition_stand` (neue Schlüssel `abstand_lerntage`, `wartend`, `bald_lerntage`). Erzeugt von `tools/expedition_staffel.py`; Tests `tools/tests/expedition_staffel_test.py`.
Reihenfolge: erst Regel-Paket, dann Funktions-Paket. Rücknahme: umgekehrt; angelegte Angebotszeilen bleiben (harmlos).

## App
Wartende erscheinen ohne Titel: Chip "Nächste Expedition in etwa N Lerntagen" (Startkarte), im Reisepass Station "bald" mit Hinweisblatt. Fehlen die neuen Felder (alte Datenbank), ändert sich nichts. Alte App mit neuer Datenbank sieht Wartende gar nicht (Zustand leer).

## Risiken
Zwei neue Anstöße schreiben in `expedition_angebot`; Fehler dort werden beim Lerntag-Anstoß abgefangen (Warnung), die Antwort des Kindes geht nie verloren. Wirkung auf bald erreichte Expeditionen: sie erscheinen später als bisher.
