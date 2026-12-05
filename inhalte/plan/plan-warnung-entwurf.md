# Entwurf: Warnung vor Verlust von Wiederholungs-Fortschritt beim Ändern des Lehrplans

Stand 05.12.2026. **Nur Entwurf, nichts gebaut.** Anlass: WDH-R3 (siehe `wdh-r3-beschreibung.md`). Ziel: Der Lehrer sieht **vor dem Speichern**, wenn die Änderung Wiederholungs-Fortschritt vernichtet („12 Etappen verlieren 30 bestandene Wiederholungen“), und muss das ausdrücklich bestätigen.

## Befund (Fakten, an den Quellen gelesen)
- Die drei Funktionen, die Wiederholungs-Stufen vernichten, werden **nur** von `schule.plan_setzen_intern` aufgerufen (Suche im Repo): `flug_wieder_wdh` („Wieder in die Wiederholung“), `flug_wdh_setzen` („Kann er – aber wiederholen“, setzt auch selbst gelandete Etappen auf Stufe 0) und `flug_wdh_zuruecknehmen` (macht unbelegte gesetzte Etappen wieder offen). Es gibt **einen** Server-Weg (`api.schule_plan_setzen` → `plan_setzen_intern`), also **einen** Ort für die Prüfung.
- Die App ruft `schule_plan_setzen` an zwei Stellen in `lernen.js`: der Matrix-/Plan-Editor (`speichere`, jede Änderung wird sofort gespeichert, mit „Rückgängig“) und „Neuer Plan aus Lehrplan-Vorlage“ (`setze`, mit eigener Rückfrage „Den ganzen Plan ersetzen?“; Orte, die in der Vorlage fehlen, werden entfernt und lösen dabei `flug_wdh_zuruecknehmen` aus).
- „Rückgängig“ (`karten_wiederherstellen`) stellt den Stand vor einem Schritt nur her, wenn das Kind seither an der Etappe nicht geübt hat. Es ist also ein Netz nur für den allerersten Moment und holt, wie bei den drei Einträgen, nichts mehr zurück.
- Muster im Bestand: `schule_einstellungen_setzen` kennt `bestaetigt` (Fehler `EINST_BESTAETIGUNG_FEHLT` bei „hohem Risiko“, App meldet „Bitte die Änderung bestätigen.“); `schule_ziel_vorschau` rechnet ohne zu schreiben.

## (a) Server – woher die Zahl kommt (kleinste Lösung)
**Empfehlung: `bestaetigt` in `schule_plan_setzen`, die Zahl aus demselben Lauf.** Eine Vorschau-Funktion, die Auswahl und Wirkung der drei Funktionen noch einmal nachrechnet (welche Themen sind neu in `kann_wdh_themen`, welche kommen aus `wieder_wdh_themen`, welche Orte fallen weg …), würde die lange Verzweigung von `plan_setzen_intern` doppeln und mit der Zeit abweichen. Stattdessen:
1. `plan_setzen_intern` rechnet am Ende **aus dem eigenen Schnappschuss** `v_snap` den Verlust: je Karte `vorher.wdh_stufe` minus heutige `wdh_stufe` (nur wenn größer 0) und zählt Etappen und Stufen, getrennt nach „zurückgesetzt“ (Karte sitzt weiter) und „wieder offen“ (Karte sitzt nicht mehr, nur Rücknahme). Je Flug (`thema_id`, `einheit_id`) mit Zahlen und Art. Rückgabe: neues Feld `verlust: {etappen, stufen, fluege: [...]}`. Schon beim ersten Schritt ohne Änderung des Verhaltens (Feld wird nur zusätzlich geliefert).
2. `api.schule_plan_setzen` bekommt `bestaetigt` (boolean). Ist `verlust.stufen > 0` und nicht bestätigt, bricht die Funktion **in einer Unter-Transaktion** ab (`begin … exception when sqlstate 'PV001'`): der ganze Schritt, auch das Protokoll, wird zurückgerollt; zurück kommt `{ok: false, bestaetigung_noetig: true, verlust: {…}}` (kein Fehler, keine Parser-Arbeit in der App). Mit `bestaetigt: true` läuft der Schritt wie heute durch und liefert `verlust` mit.
3. Kosten: ein Durchlauf mehr, nur wenn Verlust vorliegt. Sperren und Revisionsprüfung bleiben im selben Pfad (sie laufen im Versuch mit; nach dem Rückrollen ist nichts gesperrt).
Nicht empfohlen: ein getrennter Aufruf `schule_plan_vorschau` (zwei Wege, die auseinanderlaufen). Wenn doch gewünscht: dieselbe Unter-Transaktion, nur ohne Ausführen mit Bestätigung – `bestaetigt: false` plus `nur_vorschau: true` – ist derselbe Code.

## (b) App – wo die Rückfrage erscheint
- **Matrix/Plan-Editor** (`speichere` in `lernen.js`, Aufruf Z. ~7346): Die Änderung ist lokal schon angewendet (`aendere`) und wird sofort gespeichert. Kommt `bestaetigung_noetig`, zeigt die App im vorhandenen Meldungsfeld (`melde(...)`, `role="alert"`) den Text „12 Etappen verlieren 30 bestandene Wiederholungen (Flug …). Trotzdem speichern?“ mit **zwei Knöpfen**: „Ja, speichern“ (derselbe Aufruf mit `bestaetigt: true`) und „Nein, zurück“ (stellt den lokalen Stand aus `vorher` wieder her, ohne Server-Aufruf; es wurde ja nichts gespeichert). Solange die Frage offen ist, sperrt die App weitere Klicks (wie `gesperrt`).
- **Plan aus Vorlage** (`setze`, Z. ~2325): Die bestehende Rückfrage „Den ganzen Plan durch n Orte ersetzen?“ bleibt; beim Bestätigen kommt bei Bedarf eine zweite Zeile mit der Verlustzahl, bevor gespeichert wird (derselbe Rückgabewert).
- **Rückgängig** (`rueckgaengig`): ohne Rückfrage; stellt Stände wieder her, kann also nur Fortschritt zurückgeben.
- Text (Entwurf): Überschrift „Wiederholungs-Fortschritt geht verloren“, Zeile je Flug „Flug <Titel>: <n> Etappen, <m> bestandene Wiederholungen“; bei Rücknahme gesetzter Landungen die Art „werden wieder offen“ (absichtliche Wirkung, aber sichtbar).

## (c) Haben `flug_wdh_setzen` und `flug_wdh_zuruecknehmen` dieselbe Gefahr?
- **`flug_wdh_setzen`: ja, dieselbe.** Seit der LB-3-Nachbesserung (Muss 1) setzt er auch **bereits gelandete** Etappen auf Stufe 0 (Takt neu, `wdh_ab` jetzt). Wer einen fertigen Flug auf „Kann er – aber wiederholen“ stellt, verliert dieselben Stufen wie bei „Wieder in die Wiederholung“. (WD-4 staffelt nur den neuen Takt.)
- **`flug_wdh_zuruecknehmen`: andere Art.** Unbelegte gesetzte Etappen werden bewusst wieder offen (Stufe, Takt, Landung weg); für selbst gelandete bleibt alles. Der Fortschritt dort ist an eine vom Lehrer gesetzte Landung geknüpft, der Verlust ist Absicht, soll aber **sichtbar** sein (zweite Zeile „werden wieder offen“). Dasselbe gilt für Orte, die beim Speichern aus dem Plan fallen (Vorlage).
- Alle drei gehen durch `plan_setzen_intern`; die zentrale Prüfung (a) deckt sie ohne weitere Änderung ab.

## Funktionen, die zu ändern wären
| Ebene | Änderung |
|---|---|
| `schule.plan_setzen_intern(bigint, jsonb, text)` | Verlust aus `v_snap` rechnen, im Rückgabe-jsonb als `verlust` ausgeben; sonst unverändert |
| `api.schule_plan_setzen(text, jsonb)` | `bestaetigt` lesen, Unter-Transaktion, Antwort `bestaetigung_noetig` |
| `api.schule_plan_lesen(text, jsonb)` | Merker `kann_verlust_pruefen: true`, damit die App die Rückfrage erst nutzt, wenn der Server sie kennt (wie `kann_wdh`) |
| `lernen.js` | `speichere` (Matrix/Plan-Editor), `setze` (Vorlage), Meldung/Knöpfe, Wiederherstellen des lokalen Standes bei „Nein“ |
| `tests/lernen.test.cjs`, SQL-Rauchtest | Fälle: kein Verlust → wie bisher; Verlust ohne Bestätigung → nichts gespeichert, Zahl stimmt; mit Bestätigung → gespeichert; Rücknahme-Weg; Vorlage |
| `flug_wieder_wdh`, `flug_wdh_setzen`, `flug_wdh_zuruecknehmen` | **unverändert** (die Zahl kommt aus dem Schnappschuss) |

## Aufwand (Schätzung)
- Server: ein Paket in der Form WDH/COCKPIT (Weiche auf den geprüften Quelltext von `plan_setzen_intern`/`schule_plan_setzen` per md5, Textersatz an **drei** Stellen, Probe, Nachbau-Test mit den echten Funktionen): **ca. 1 Tag**. Die md5 beider Funktionen müssen live gelesen werden (nicht im Repo geprüft, ob nach LB-3 weitere Ersetzungen laufen; `plan_setzen_intern` ist in `20261120_lb3_kann_wiederholen.sql` zuletzt definiert).
- App: Rückfrage und lokales Zurückdrehen in `speichere`/`setze`, Texte, Tests: **ca. 0,5–1 Tag**.
- Gesamt **etwa 1,5 Tage**; kein Schema-Eingriff, kein neues Objekt.

## Offene Punkte
1. Ob die Rückfrage **immer** bei Verlust > 0 kommen soll oder erst ab einer Schwelle (Vorschlag: immer, die Zahl ist klein).
2. Ob die Rücknahme gesetzter Landungen ebenfalls bestätigt werden muss (Vorschlag: ja, als eigene Zeile).
3. Soll `route_aenderung` künftig mitschreiben, **welche** Funktion lief? Dann ist die Absicht eines Eintrags (wie bei 274/108) lesbar. Eine Zeile im Schnappschuss (`art: wieder | setzen | zurueck`) genügt; sie ändert die drei Funktionen.
