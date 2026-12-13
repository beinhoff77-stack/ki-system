# Expeditionen: Staffelung (eine neue Expedition alle N Lerntage)

Stand: überarbeitete Fassung des Helfers, nichts eingespielt. Zweig `helfer-expeditionen-staffel`. Keine Kinderdaten in dieser Datei.
Entscheidung des Nutzers: Abstand 15 Lerntage, auf der Einstellungsseite änderbar.

## Regel (fünf Sätze)
1. Regel `expedition_abstand_lerntage` (Zahl 0 bis 40, Standard 15, 0 = keine Staffelung), auf der Einstellungsseite unter "Üben und Landung", Untergruppe "Expeditionen"; gezählt in Lerntagen (`schule.lerntag`, Fach Mathematik).
2. Sichtbar ("angeboten") ist eine Expedition nur mit einer Zeile in `expedition_angebot`; sind die Voraussetzungen erfüllt und es gibt keine Zeile, wartet sie ("bald"). Keine neue Spalte.
3. Es wird höchstens eine Wartende freigegeben, sobald seit dem Angebot der zuletzt freigegebenen Expedition mindestens N Lerntage vergangen sind (der Tag des Angebots zählt nicht); das erste Angebot eines Kindes kommt sofort. Zeitanker ist immer `now()` der vergebenden Transaktion, bei Landung und Lerntag gleich.
4. Reihenfolge: am längsten bereit zuerst (jüngste Landung der Voraussetzungen), bei Gleichstand kleinere Expeditions-Nr.; N = 0 gibt alle Wartenden frei.
5. Anstöße (kein Cron): jede Landung und der erste Versuch eines Lerntags; der Anstoß blockiert nie und ist zustandsbasiert, ein verpasster Anstoß wird beim nächsten nachgeholt; sichtbare Angebote werden nie zurückgenommen.

## Entscheidungen mit Gründen
- Zählung ab Angebot, nicht ab Abschluss: gleichmäßig, offene oder begonnene Expeditionen blockieren nichts, "später" hält die Uhr nicht an.
- Keine Sonderbehandlung von N = 0 in der Sichtbarkeit (früher: sichtbar ohne Zeile). Grund: sonst verschwände bei 15 -> 0 -> 15 ohne Anstoß dazwischen eine sichtbare Expedition, und es gäbe zwei Zeitanker. Folge: auch bei 0 erscheint Neues erst beim nächsten Anstoß.
- Wirkung einer Änderung von N: Anzeige ("bald in etwa N Tagen") sofort, Vergabe beim nächsten Anstoß. Ein gesenktes N, eine reine Inhaltsfreigabe (Status auf freigegeben) und das Lesen lösen selbst nichts aus. Lesefunktionen sind STABLE und laufen auch in Lese-Transaktionen; sie sollen nicht schreiben. Der erste Versuch jedes Lerntags genügt: Verzögerung höchstens bis zum nächsten Lerntag.
- Rücknahme einer Expedition (Löschen ihrer Angebotszeile): der Zeitanker fällt auf das vorherige Angebot zurück; ohne jedes Angebot gilt wieder "erstes sofort". Das ist gewollt und getestet.
- Voraussetzungen werden für unbegonnene Angebote auch mit Zeile weiter geprüft (Verhalten wie bisher); entfällt eine Voraussetzung, verschwindet das Angebot, kehrt sie zurück, ist es ohne neue Staffelung wieder da (Zeile bleibt, Anker alt). Gewollt: die Staffelung regelt nur das erste Erscheinen.
- Zeitzonen: `lerntage_seit` (unverändert) zählt Tage, deren Mitternacht in der gespeicherten Tageszone nach dem Angebot liegt. Bei einem Zonenwechsel kann ein Lerntag höchstens einen Tag früher zählen als nach der neuen Zone; getestet (Fälle in Teil 4 des Tests).
- Einstellungsseite ohne Änderung von `einst_lesen`: Gruppe, Titel und Texte kommen aus `regel_katalog`; die Regel liegt in der bestehenden Gruppe "ueben" (Stufe 1, schreibbar). Mehrere andere Pakete binden an den Hash von `einst_lesen`; er bleibt unverändert.

## Antwortpfad (Sperren, Zeitgrenze)
- Nachziehen ist zweistufig: erst billig (Regel lesen, letztes Angebot, Tageszählung; Median 0,07 ms im Nachbau), die Suche nur bei Fälligkeit (Median 1,7 ms, so teuer wie die bisherige Prüfung bei jeder Landung).
- Sperre `pg_try_advisory_xact_lock` je Kind, nie wartend; nach der Sperre wird das letzte Angebot neu gelesen (verhindert Doppelvergabe nach einem knapp abgeschlossenen anderen Anstoß). Belegt die Sperre ein anderer Anstoß, kehrt der Aufruf sofort zurück.
- Fehler beim Nachziehen werden zur Warnung (die Antwort des Kindes bleibt), ebenso die Zeitgrenze der Anweisung (`statement_timeout`); ein Abbruch durch Nutzer oder Server läuft durch.
- Restrisiko: Eine Abbruchanforderung von außen oder ein anderes Zeitlimit rollt die ganze Antwort-Transaktion zurück, wie bei jeder anderen Abfrage.

## Pakete (tools/tests/aus/)
- `ex_staffel_regel_*` (probe, einspielen, ruecknahme): Zeilen in `schule.regel` und `schule.regel_katalog`; Sollinhalt der Katalogzeile ist eingebettet und wird in jedem Zustand verglichen (fremde Änderung -> Abbruch; Revision und Zeit ausgenommen). Rücknahme meldet Wert und Revision, bricht ab, solange die Funktionen eingespielt sind.
- `ex_staffel_funktionen_*`: 4 neue Funktionen, 3 geänderte, Trigger `expedition_lerntag_angebot` auf `schule.lerntag`; verlangt die installierte Regel. Bestandsangebote: sichtbare Expeditionen ohne Zeile bekommen vorher eine Zeile. Fingerabdrücke: Sichtbarkeit, Stand, Funktionen samt Attributen und jede Tabelle des Schemas (Einfügen, Ändern, Löschen), alte Angebotszeilen unverändert.
- Rücknahme der Funktionen: wartende Expeditionen werden wieder sichtbar (alte Funktion). Der erwartete alte Stand je Kind (Sichtbarkeit, angeboten, vorn, oben_id) wird vor der Rücknahme berechnet und danach verglichen. Angebotszeilen bleiben erhalten.
- Reihenfolge: Regel einspielen, dann Funktionen. Zurück: Funktionen, dann Regel.
- Erzeugt von `tools/expedition_staffel.py`, getestet von `tools/tests/expedition_staffel_test.py`.

## App
Wartende erscheinen ohne Titel: Chip "Nächste Expedition in etwa N Lerntagen" (Startkarte; bei "später" und bei mehreren offenen als Zeile zusätzlich), im Reisepass Platz "bald" (Beschriftung ohne Namen). Wartende ohne bekannte Station erscheinen als namenloser Platz ihrer Klasse. Fehlen die neuen Felder (alte Datenbank), ändert sich nichts. Alte App mit neuer Datenbank: Wartende fehlen in der Liste und werden nicht gesehen, die neuen Felder werden ignoriert.
Abstimmung mit den Klasse-7-Stationen: Die Stationsliste der App filtert Stationen ab Nr. 22 danach, ob der Server sie kennt; dort muss zusätzlich der Schlüssel in `expeditionen_stand.wartend` genügen (eine Bedingung in `lernExStationenFuer`).

## Zusammenspiel mit neuen Expeditionen
Ein Statuswechsel auf freigegeben erzeugt bei aktiver Staffelung noch kein Angebot, die Expedition wartet sichtbar als "bald" bis zum nächsten Anstoß. Löscht die Rücknahme einer Expedition ihre Angebotszeile, kann sich der Zeitanker verschieben (siehe oben).
