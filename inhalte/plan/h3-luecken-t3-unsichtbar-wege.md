# Tranche 3/4 – Unsichtbarkeit nach Paket U: Funktionen außerhalb des bisherigen Nachbaus (Auflage 2243 D/U3)

Stand 18.12.2026. Grundlage: reine SELECT-Abfragen an der echten Datenbank (`pg_get_functiondef`, Aufrufgraph per Regex `schule.<name>(`), Zeilennummern = Zeilen von `pg_get_functiondef` der Funktion (md5 in der Bindung `tools/h3_nachweis/t3_funktionen.json` bzw. `tools/tests/h3_t3_live3/MANIFEST.json`). Keine Kinderdaten.

## Grundsatz
Paket U schreibt nur in `schule.aufgabe`, `schule.aufgabe_regel`, `schule.aufgabe_fehlbild` (Schreibprüfung per xmin im Paket; Inhalt der Einheit, Städte, Kann-Sätze, Kinderzeilen unverändert). Eine Funktion kann nach U also nur dann anders antworten, wenn sie eine dieser drei Tabellen liest – direkt oder über eine aufgerufene Funktion. Etappen kommen ausschließlich aus `einheit.inhalt` (unverändert bis Paket S).
- Funktionen in `schule` und `api`, deren Text eine der drei Tabellen nennt: **103** (8 in api, 95 in schule). Alle 103 sind seit diesem Stand in Paket U und S **md5-gebunden** (Abbruch bei jeder Abweichung, fehlender oder neuer Funktion).
- Dynamisches SQL (`execute`) in den von api erreichbaren Funktionen: 3 (`ueb_s3_pruefung` – im Nachbau, `ueb_s2_spruenge` Z. 16/19/24 liest regel_protokoll, wdh_test_sprung, abgelegt; `ueb_s1_r3` Z. 13–14 liest wdh_zurueckgabe_sicherung) – keine liest Aufgaben.
- Im Wege-Nachbau: 230 Funktionen, alle md5-gleich zur Datenbank (SELECT 18.12.), darunter 79 der 103 gebundenen. Die übrigen 24 sind unten Zeile für Zeile belegt.

## Familien (je Funktion: Weg zu Aufgaben?)
| Funktion | liest aufgabe/regel/fehlbild (direkt oder über Aufrufe) | Beleg | im Nachbau vor/nach U verglichen |
|---|---|---|---|
| zusatz_eingeplant, zusatz_ort, zusatz_gelandet, zusatz_plan_json, zusatz_geschafft_buchen, zusatz_plan_abgleich, zusatz_landung_ausloesen, zusatz_route_ausloesen, zusatz_gruppe_ausloesen (9) | nein (auch nicht transitiv) | Etappen nur über `etappen_alle(einheit)` = `einheit.inhalt` (zusatz_gelandet Z. 8–10, zusatz_plan_json Z. 10–12); sonst route, block_thema, thema.zusatz, karte_stand, zusatz_geschafft | ja: Zusatz-Kind (Thema als Zusatz eingeplant, 7 von 8 bzw. alle bis auf eine alte Etappe gelandet) in allen sechs Einheiten: alle Auskünfte wortgleich; Landung der letzten Etappe löst den Zusatz-Abschluss (Auslöser karte_zusatz_abschluss) ohne und mit U gleich aus (zusatz_geschafft, Sterne, Route, Flug-Stempel md5-gleich) |
| kind_s1_flug_gesetzt, kind_s1_landungen, kind_s1_tage (3) | nein | karte_stand des Kindes; kind_s1_tage zählt nur Antwortzeilen des Kindes (`from schule.versuch x … where x.lernender_id = p_l`, Z. 15–18) | ja, wortgleich |
| schuljahr_gruppe (1) | nein | lernender | ja, wortgleich |
| schuljahr_fluege, schuljahr_fluege_alle, schuljahr_stand (3) | nur über `karte_sicher` | Etappen aus `ein.inhalt->'etappen'` (schuljahr_fluege Z. 11, _alle Z. 15); `karte_sicher` (im Nachbau) liest aufgabe nur über misch_ausgabe, versuch, testsitzung des Kindes (Z. 11, 13, 18) | ja, wortgleich |
| wackelt_analyse, wackelt_fehler, wackelt_liste (3) | ja, nur über Versuche des Kindes | `from schule.versuch x join schule.aufgabe a on a.id = x.aufgabe_id … where x.lernender_id = p_l` (wackelt_analyse Z. 14; wackelt_fehler Z. 9; wackelt_liste Z. 9) | nein (nicht nachgebaut); ohne Versuch auf eine neue Aufgabe kein Weg – Versuche sind gesperrt (Wertungssperre) bzw. lassen Paket S abbrechen |
| wackelt_setzen (1) | über wackelt_liste | wie oben | nein |
| besprochen_aktiv, fehler_gruende, karten_wiederherstellen, versuch_regelbezug, ww_fehlerart (Aufrufziele der api) | ja, nur über Versuche | besprochen_aktiv Z. 9, fehler_gruende Z. 9, karten_wiederherstellen Z. 22: `schule.versuch v join schule.aufgabe a`; versuch_regelbezug Z. 7/9/12: Aufgabe des übergebenen Versuchs; ww_fehlerart: Zeile als Argument | nein |
| flug_abschluss | ja, nur über Sterne des Kindes | Sterne mit Bezug `aufgabe:<id>` (gebucht nur bei Versuchen) | ja (jetzt echter Text im Nachbau), wortgleich |

## api-Schicht (62 Funktionen `api.schule_*`)
- 31 ohne jeden Weg zu den drei Tabellen (u. a. 12 × advent, Zugänge, Einstellungen, Ziel lesen/ablösen, Notiz, Look).
- 3 (schule_wackelt_analyse, _lesen, _setzen) erreichen sie nur über wackelt_* (Zeile oben: nur Versuche des Kindes).
- 20 erreichen die Tabellen nur über schule-Funktionen des Nachbaus (Unsichtbar-Nachweis dort: wortgleich, keine neue Kennung): einheit_lesen, test_starten, test_antwort, test_abschliessen, uebung_pruefen (über uebung_pruefen_wd → uebung_pruefen_intern mit Wertungssperre), wiederholung, wiederholung_runde_fertig, merkheft, reise_karte, cockpit_*, lehrplan_matrix, lehrplan_thema, plan_setzen (zusätzlich karten_wiederherstellen, s. o.), expedition_spaeter, ziel_pflegen/setzen/vorschau (nur karte_sicher).
- 8 lesen die Tabellen selbst:

| api-Funktion | Wer darf aufrufen | Beleg (Zeile) | Folge nach Paket U |
|---|---|---|---|
| schule_konto | Kind (zugriff, Z. 9) | knobel_tag: `a.pool = 'bonus' and a.freigegeben` (Z. 21) und Karte der Etappe sitzt (Z. 20) | nichts Neues |
| schule_uebersicht | Kind/Eltern | Expeditions-Teile: `a.expedition_id = x.id and a.freigegeben` (Z. 30–32); neue Aufgaben haben keine expedition_id | nichts Neues |
| schule_lernstand | nur Eltern/Lehrer (Z. 11) | knobel_gesamt mit `a.freigegeben` (Z. 30); knobel_geloest, bis_sitzt, mit_tipp nur über Versuche des Kindes (Z. 31–36, 42) | nichts Neues |
| schule_rueckmeldung_geben | Kind/Eltern | Z. 13: Einheit zu einer vom Aufrufer genannten Aufgaben-Kennung | nur mit bekannter Kennung; eine solche Rückmeldung ließe Paket S und die U-Rücknahme abbrechen (Verweis-Wächter auf rueckmeldung.aufgabe_id) |
| schule_rueckmeldungen | Eltern/Lehrer | Z. 18: Aufgabentext zur Rückmeldung (r.aufgabe_id) | nur über vorhandene Rückmeldungen |
| **schule_inhalt_lesen** | **nur Eltern/Lehrer** (Z. 10) | Z. 17–19: ALLE Aufgaben der Einheit mit Feld `freigegeben` | **Befund:** Eltern/Lehrer sehen nach U die neuen Aufgaben in der Inhaltsansicht, gekennzeichnet `freigegeben: false`. Kinder nicht. |
| **schule_lehrplan_uebersicht** | **nur Eltern/Lehrer** (Z. 9) | Z. 21–22: Zähler `aufgaben` (alle) und `neu` (nicht freigegeben) je Einheit | **Befund:** Zähler steigen nach U um die Zahl der neuen Aufgaben (z. B. Einheit 60: +35 in beiden). |
| **schule_plan_lesen** | **nur Eltern/Lehrer** (Z. 10) | Z. 36–37: dieselben Zähler | **Befund:** wie oben. |

Ergebnis: Für Kinder gibt es nach Paket U keinen Weg, eine neue Aufgabe oder Etappe auszuwählen, zu zählen oder auszugeben, außer über eine Antwort auf eine bekannte Kennung (Wertungssperre für echte Kinder; Testkonto siehe Manifest §6). In drei Eltern-/Lehrer-Ansichten sind die unsichtbaren Aufgaben als „nicht freigegeben“ sichtbar bzw. mitgezählt (so gebaut für Entwürfe; vor U dem Nutzer sagen).

Nicht nachgebaut und nur am Text belegt: die 8 api-Funktionen oben, wackelt_*, besprochen_aktiv, fehler_gruende, karten_wiederherstellen, versuch_regelbezug, ww_fehlerart sowie die Werkzeug-Funktionen aufgaben_einfuegen, einheit_abgleichen, expedition_importieren, folge_nachrechnen, thema_teilen_*, tl_*, rueckmeldung_an_werkstatt (nur Pflege-/Werkzeugwege, kein Aufruf aus der App der Kinder).
