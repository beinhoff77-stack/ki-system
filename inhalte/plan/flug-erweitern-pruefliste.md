# Prüfliste: Etappen in bestehende Flüge einfügen

Gilt für **jedes** Paket, das einem bestehenden Flug (Einheit) Etappen hinzufügt oder Pflicht/Kür ändert (Entscheidung des Nutzers 02.12.2026, FT-A). Jeder Punkt steht im Probe-Bericht, je Kind nur als `lernender_id`. Ein Punkt mit „Abbruch“ beendet Probe und Einspielen ohne Änderung.

| # | Prüfung | je | Wirkung |
|---|---|---|---|
| 1 | Pflicht oder Kür der neuen Etappe, wirksam je Kind (`pflicht_lernziele`: Gruppe → Schulart → `lernziele_pflicht`), mit der Vorgabe des Auftrags verglichen | Kind und Gruppe | Abweichung = Abbruch |
| 2 | Flugtest des Flugs schon bestanden (`testsitzung art blocktest, status abgeschlossen`)? Pflicht-Etappe: Es entsteht ein Nachtragstest, der aber erst nach der Landung kommt (FT-A). Kür-Etappe: kein Test. Noch nicht bestanden: Seit FT-A sperrt **jede** neue Etappe, auch Kür, den Flugtest, bis sie gelandet ist. | Kind | Bericht (Zahl der Kinder, deren Flug „Test möglich“ verliert, über `schule.test_bereit` vorher/nachher) |
| 3 | Offene Testsitzung (`status laeuft`) im Flug | Kind | Abbruch (erst abschließen lassen) |
| 4 | Vorrat je neuer Etappe: mindestens 1 freigegebene Test-Aufgabe und Korrektur-Aufgaben. Für Kinder mit bestandenem Flugtest muss mindestens eine davon **ungesehen** sein, sonst `vorrat_erschoepft` im Nachtragstest. Dazu freigegebene, zählende Übungsaufgaben (sonst kann die Etappe nie landen: `ohne_uebung`) und Sicherung für den Nachtest. | Etappe; Kind | fehlende Übung oder Test = Abbruch; „ungesehen fehlt“ = Bericht |
| 5 | `thema_stufe` vorher/nachher | Kind und Flug | Bericht; „komplett/wiederholung → offen“ siehe 8 |
| 6 | `nachbessern` vorher/nachher | Kind | Änderung = Abbruch |
| 7 | Zieldatum (`ziel_rechnen` bzw. `ziel_abruf`) vorher/nachher | Kind | Bericht |
| 8 | „Wieder offen“: Ein geflogener Flug oder fertiger Ort wäre danach nicht mehr fertig. Das muss im Auftrag **ausdrücklich entschieden** sein (je Flug: erlaubt / nicht erlaubt). | Kind und Flug | nicht entschieden = Abbruch; entschieden = Bericht |
| 9 | `schule.test_bereit` je Kind und Flug vorher/nachher: Welche Flüge verlieren „Test möglich“, welche bekommen einen Nachtragstest (nach Landung)? | Kind und Flug | Bericht |
| 10 | Bestehendes Zeile für Zeile gleich (Prüfsummen über Karten, Lernstände, Sterne, Tests, Plan) | gesamt | Abweichung = Abbruch |
| 11 | Nach dem Einspielen `schule.ziel_pflegen` je Kind mit Ziel | Kind | im Einspiel-Paket |
| 12 | Nach dem Einspielen **Stichprobe als Kind** in der App: Flug öffnen, neue Etappe sichtbar, Testknopf und Hinweis wie erwartet | je Gruppe ein Kind | Projektleiter, von Hand |

## Abgleich mit LÜCKEN58 (`origin/schreiber-luecken58`, `tools/luecken58_sql.py`)
**Schon erfüllt:**
- 1 – Pflicht je Gruppe fest je Etappe und je Kind geprüft
- 3 – Abbruch bei offener Testsitzung in den Einheiten
- 4 teilweise – je Etappe fest 18 Übung, 1 Test, 3 Korrektur, 6 Sicherung
- 5 – Stufe je Teil vorher/nachher
- 6 – `nachbessern` vorher/nachher, Änderung = Befund
- 7 – Ziel (`ziel_rechnen`) als Bericht
- 8 teilweise – „wieder offen“ wird erkannt (Probe: nicht bestanden, Einspielen: Abbruch)
- 10 – Prüfsummen
- 11 – `ziel_pflegen` nach dem Einspielen

**Fehlt:**
- 2, 4 und 9 – Seit dem Stand schreiber-luecken58 berichtet die Probe je Kind (nur `lernender_id`) und Teil: Flugtest bestanden, Test läuft, neue Pflicht-Etappen, ob ein Nachtragstest entsteht, `test_bereit` vorher/nachher und ob eine ungesehene Test- oder Korrektur-Aufgabe der neuen Pflicht-Etappe fehlt. Fehlt `schule.test_bereit`, brechen Probe und Einspielen ab. Offen bleibt die Wirkung der Kür-Etappe `zahlenfolge` (Thema 18) auf Kinder ohne bestandenen Flugtest: Das zeigt erst der Probelauf an der Datenbank.
- 8 – Für Thema 99 ist der Fall entschieden (Werkstatt 1353): Hat ein Kind den Flugtest bestanden, darf der Flug wegen der neuen Pflicht-Etappe `herleiten` (gym_by) von „wiederholung/komplett“ auf „dran“ gehen; es landet die Etappe und macht danach nur den Nachtragstest (FT-A). Das Paket lässt genau diesen Übergang durch und berichtet ihn je Kind (Stufe, Etappen und Ziel vorher/nachher, `test_bereit`/Art nachher); jeder andere Wechsel bricht weiter ab. Gegenprüfung 1357: Die Ausnahme gilt nur für `lernender_id` 2, Thema 99 / Einheit 93 und genau die offene Pflichtliste [herleiten]; derselbe Übergang bei Kind 1 oder einem anderen Kind bricht ab. Die Probe prüft je betroffenem Kind nach dem Einspielen verbindlich `test_art` = nachtrag, `test_bereit` = false, offen = herleiten und nach simulierter (zurückgerollter) Landung nachtrag, true, leer. Das gilt nur beim Ersteinspielen (Zustand alt); Nachprobe und Wiederanlauf im Zustand neu bewahren den inzwischen erworbenen Stand und prüfen nichts davon (Gegenprüfung 1359). Nur die Probedatei simuliert die Landung. Für andere Flüge gilt weiter: nicht entschieden = Abbruch. (Früher: eine **ausdrückliche Entscheidung je Flug** ist nicht vorgesehen; „wieder offen“ wird nur pauschal abgelehnt.)
- 12 – Die Stichprobe als Kind steht nicht im Paket. Das ist richtig so (Handarbeit), sollte aber im Auftrag stehen.
- Reihenfolge: Wird LÜCKEN58 **vor** FT-A eingespielt, zeigt die App 0.99.1 bei Kür-Etappen weiter „Jetzt zum Test“, und der Test zieht die neue Kür-Testaufgabe mit, ohne dass die Etappe geübt ist. Das ist genau der Anlassfall. Vorschlag: FT-A vor LÜCKEN58.
