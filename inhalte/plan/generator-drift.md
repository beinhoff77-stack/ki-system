# Generator-Drift: Dateien gegen Datenbank (Stand 19.12.2026)

Anlass: Generator-Sperre der Gegenprüfung (Werkstatt 1962): kein Generatorlauf und kein `einheit_abgleichen`, bis der Aufgaben-Generator gepflegt ist.
Alles hier ist **gemessen** (nur lesende SQL-Abfragen gegen die Datenbank, nichts geschrieben), außer wo „abgeleitet“ oder „angenommen“ steht. Keine Kinder- oder Lerndaten.
Zahlen je Thema: `inhalte/plan/generator-drift.csv` (Trennzeichen `;`).

## 1. Wie aus Dateien Datenbankzeilen werden

| Stufe | Datei / Werkzeug | Wirkung |
|---|---|---|
| Generator | `inhalte/generatoren/<thema>.py` (97 Themen) und rund 120 Nachbesserungs-Skripte `_*.py` | schreiben/ändern `inhalte/themen/<thema>.json` (Lernkarten = `inhalt.etappen`, `abschnitte`, `teilfaehigkeiten`, `merke`, `ziel`; dazu `aufgaben`) |
| Neue Einheit | `tools/inhalt_sql.py` | `insert` in `schule.einheit` (Entwurf) + `schule.aufgaben_einfuegen`; bricht ab, wenn es das Thema schon gibt |
| Bestehende Einheit | `schule.einheit_abgleichen(datei, 'lassen'｜'sperren'｜'loeschen')` (Migrationen 20261114, 20261118, 20261119) | siehe unten; wird vom Haupt-Chat mit dem Dateiinhalt aufgerufen, es gibt dafür kein eigenes Werkzeug im Repo |
| Pakete direkt in die DB | `tools/rollend_sql.py`, `rollend_paket_sql.py`, `bedingung.py`, `vtest_sql.py`, `regelbezug_sql.py`, `advent_belegung_sql.py`, `bestand_berichtigung{1,2,3}_sql.py`, `tools/tests/*_einspielen.py` | schreiben Aufgaben/Etappen/Zuordnungen **an den Themendateien vorbei** in die DB. Das ist die Quelle des Altdrifts. |

`einheit_abgleichen` (live, 19.12. aus der DB gelesen):

- **Inhalt**: `etappen`, `abschnitte`, `merke`, `ziel`, `teilfaehigkeiten` der Einheit werden gelöscht und durch die der Datei ersetzt. Eine Etappe, die nur in der DB steht, ist danach weg (samt Abschnitt und Teilfähigkeit).
- **Aufgaben** werden über (Frage, Antworten) erkannt, nur innerhalb der einen Einheit. Gleiche: Lösung, Tipp, Lösungsweg, Stufe, Lernziel, Pool, Typ werden mit den Dateiwerten überschrieben. Neue: eingefügt. Nicht in der Datei: bei `lassen` unberührt, bei `sperren` `freigegeben = false`, bei `loeschen` gelöscht (nur Entwurf).
- `form`/`zaehlt` (Form-Takt) übernimmt er nicht; `pool = 'expedition'` lässt er ganz in Ruhe.
- Auf freigegebenen Einheiten stehen die Trigger `einheit_schutz` und `aufgabe_schutz`; der Abgleich geht dort nur mit dem Sonderweg des Haupt-Chats.
- Geteilte Themen (Teil 2/3, `thema.teil_stamm`): 8 Teil-Einheiten (Themen 276–283, Einheiten 304–311) haben **keine eigene Datei**. Die Datei des Stamms enthält die Etappen und Aufgaben **aller** Teile. Ein Abgleich des Stamms würde die Teil-Etappen und Teil-Aufgaben ein zweites Mal in den Stamm schreiben.

## 2. Gemessener Drift

Methode (gemessen): Dateiseite lokal mit der Postgres-Textform von `jsonb` nachgebildet (`tools/pgjson.py`; 100 % der geprüften Etappen-Fingerabdrücke stimmen mit der DB überein), je Lernziel Anzahl und Summe der MD5-Schlüssel (Frage + Antworten) und der Werte (Lösung, Tipp, Weg, Stufe, Lernziel, Pool, Typ) in einer reinen SELECT-Abfrage gegen die DB gehalten. Für drei Familien (Themen 1, 7, 26) zusätzlich jeder einzelne Aufgabenschlüssel.

**Gesamt (gemessen)**

| | Dateien | Datenbank (ohne Expeditionen) |
|---|---|---|
| Themen / Einheiten | 97 | 105 (97 + 8 Teil-Einheiten ohne Datei) |
| Aufgaben | 26 458 | 34 593 (davon freigegeben 27 686, gesperrt 6 907) |
| Etappen | 675 (Stamm-Dateien geteilter Themen enthalten die Etappen aller Teile); 675 + 20 nur-DB = 695 | 695 |

- Aufgaben nur in der DB: **8 135** (34 593 − 26 458; **abgeleitet** unter der in der Stichprobe bestätigten Annahme, dass jede Dateiaufgabe in der DB steht). Wie viele davon freigegeben sind, ist nicht je Aufgabe gezählt; je Familie stehen DB-gesamt, DB-frei und DB-gesperrt in der CSV, bei den 45 reinen DB-Gruppen ist die Zahl der freigegebenen in `lernziel_gruppen_nur_db` (Anzahl/davon frei).
- Lernziel-Gruppen (675 in den Dateien): **73 identisch, 602 abweichend** (DB hat mehr), **45 Gruppen nur in der DB** (Lernziele ohne Dateigegenstück, Aufgaben dort überwiegend freigegeben).
- Stichprobe Themen 1, 7, 26 (746 Dateiaufgaben, Schlüssel einzeln): **746 von 746 stehen in der DB, 746 mit identischen Werten, 0 nur in der Datei, 0 mit abweichender Lösung** (gemessen). Die Dateien sind also nach heutigem Stand eine **Teilmenge** der DB; der Drift ist Verlust-Drift (DB hat mehr), kein Konflikt-Drift. Für die übrigen 94 Themen **angenommen**, Gruppensummen stützen es (Datenbank ≥ Datei in jeder Familie).
- In der Stichprobe stehen 110 der 303 Dateiaufgaben von Thema 26 in der Teil-Einheit 276, nicht im Stamm (gemessen): ein Abgleich des Stamms hätte sie doppelt eingefügt.

**Etappen (gemessen, Stamm-Einheit gegen Datei)**

- **20 Etappen nur in der DB** (Altdrift) in 12 Themen, 17 davon auf der bekannten Liste: 
  `gerundet`, `klammer` (Einheit 25, Thema 8) · `aufteilen` (Einheit 9, Thema 21) · `verhaeltnis`, `einheitsrate` (Einheit 67, Thema 26) und `graph`, `faktor` (Einheit 304, Teil 2) · `parallelenschar`, `sachaufgabe` (Einheit 17, Thema 33) · `strecken` (Einheit 19, Thema 35) · `exp_log` (Einheit 60, Thema 37) · `explizit`, `erkennen` (Einheit 85, Thema 76) · `bedingung_lesen` (Einheit 33, Thema 63) · `verketten`, `mittelpunkt`, `verschiebung_eigenschaften` (Einheit 307, Teil von Thema 46).
  **3 zusätzlich, nicht auf der bekannten Liste:** `zahlenfolge` (Einheit 44, Thema 18), `seite_winkel` (Einheit 57, Thema 44), `herleiten` (Einheit 93, Thema 99), je 30–34 freigegebene Aufgaben.
- **45 Etappen in 26 Themen mit anderem Wortlaut** als in der Datei (Datei älter oder neuer, nicht bestimmbar): u. a. Thema 34 (4 von 5), Thema 60 (4 von 7), Thema 43 (4 von 7), Thema 93/51/16/101/92/25/4/53 (2–3 je Thema).
- **18 Themen mit anderen `abschnitte`/`teilfaehigkeiten`** als in der Datei (Themen mit DB-only-Etappen sowie 47; die Abschnittsgliederung der Teil-Themen weicht je Einheit ab).
- **24 Etappen** stehen in der Stamm-Datei, leben aber in einer Teil-Einheit (Themen 26: 3, 29: 4, 44: 2, 46: 6, 61: 4, 91: 4, 101: 1).

**Aufgaben, größte Abweichungen (Datei / DB / nur DB / davon DB-gesperrt in der Familie)**

| Thema | Datei | DB | nur DB | gesperrt in DB | Bemerkung |
|---|---|---|---|---|---|
| 29 terme.umformen (+Teil 2) | 295 | 680 | 385 | 294 | Altaufgaben nur in der DB, vier Potenz-Lernkarten in Thema 102 umgezogen (je 42–44 Aufgaben, alle gesperrt) |
| 15 zahlen.natuerlich | 472 | 841 | 369 | 315 | Altbestand; `umkehr_*`-Gruppen nur DB |
| 46 abbildungen.kongruenz (+Teile 2, 3) | 405 | 686 | 281 | 121 | Teil-Einheiten; `verketten`, `mittelpunkt`, `verschiebung_eigenschaften`, `parkett` nur DB |
| 17 zahlen.teilbarkeit | 239 | 478 | 239 | 194 | `ggt`, `kgv` nur DB (47 je, gesperrt) |
| 26 groessen.proportional (+Teil 2) | 303 | 542 | 239 | 27 | `einheitsrate`, `verhaeltnis`, `faktor`, `graph` nur DB (je 35–37) |
| 30 terme.potenzgesetze | 114 | 328 | 214 | 205 | Potenz-Lernkarten umgezogen, alte Aufgaben gesperrt |
| 33 funktionen.linear | 445 | 656 | 211 | 45 | `parallelenschar`, `sachaufgabe` nur DB |
| 44 geometrie.konstruktion (+Teil 2) | 244 | 438 | 194 | 97 | `seite_winkel` (30 frei), `parallelen`, `winkelsumme` nur DB |
| 76 funktionen.reihen | 287 | 469 | 182 | 130 | `explizit`, `erkennen` nur DB |
| 70 zahlen.schranken | 180 | 338 | 158 | 170 | Altbestand |
| 18 zahlen.rechengesetze | 548 | 703 | 155 | 79 | `zahlenfolge` nur DB |
| 82 stochastik.bedingt | 214 | 368 | 154 | 171 | Altbestand (Entwurf) |

Kleinste Abweichung: 2 Aufgaben (Thema 7, 5 Gruppen identisch). Jedes Thema hat mindestens zwei DB-Aufgaben mehr als die Datei.

**Nicht einzeln gemessen:** Aufgabenreihenfolge (`reihenfolge`), Regelzuordnung und Fehlbilder pro Aufgabe (nur über Etappen-Gleichheit erfasst: `fehler`, `fehler_bild` liegen im Etappen-JSON), die 22 neuen Sachaufgaben (Einheiten 7, 22, 30, 49, 50, 51, 54, 58, 68; stecken in den „nur DB“-Zahlen der Familien, nicht einzeln herausgerechnet), `form`/`zaehlt`/`typ` je Aufgabe. Dafür das Prüfwerkzeug unten einsetzen.

## 3. Weg zur Aufhebung der Sperre

**Ergebnis der Messung:** Für `lassen` entsteht Verlust nur bei Etappen/Inhalt (Etappen nur in der DB, Teil-Doppelungen, überschriebene Erklärungen) und beim Überschreiben gleicher Aufgaben; die Aufgaben der DB bleiben. Für `sperren`/`loeschen` würden **bis zu 8 135 DB-Aufgaben** (davon der freigegebene Teil) gesperrt/gelöscht. Die Dateien aus der DB vollständig nachzuziehen ist über den Werkzeugkanal (execute_sql, Kontext) nicht in einem Zug möglich: Etappen 0,97 MB, Aufgaben 11 MB.

Gewählter einfachster sicherer Weg (umgesetzt, **nichts davon ist in der DB eingespielt**):

1. **Messen vor jedem Abgleich:** `python3 -I tools/abgleich_sql.py --messen <datei>.json [--fehlende …]` erzeugt einen reinen SELECT, der Etappen, Inhalt und Aufgaben der Datei gegen die DB hält und `verlust` ausgibt (per `execute_sql`, nur lesend; ohne Migration lauffähig, an der Live-Datenbank erprobt). `--auswerten` macht daraus eine Kurzfassung und Rückgabewert 1 bei Verlust.
2. **Abbruch bei Verlust:** Migration `supabase/migrations/20261219_abgleich_drift.sql` (nur zwei neue Funktionen, schreibt keine Daten): `schule.abgleich_drift` (dieselbe Messung) und `schule.einheit_abgleichen_geschuetzt(datei, modus, erlaubt)`: bricht ab, wenn ein Verlust-Code über der in `erlaubt` genannten Zahl liegt (Schutzliste, Beispiel `etappen_nur_db=1`), sonst ruft sie `einheit_abgleichen` unverändert auf und gibt die Messung mit zurück. Aufruf erzeugt `abgleich_sql.py --abgleich <datei> --erlaube …`.
3. **Sperre (optional, zweite Migration** `20261219_abgleich_sperre.sql`): `einheit_abgleichen` läuft nur noch über die geschützte Funktion (eine Zeile am Anfang, Schalter `schule.abgleich_geprueft`, wird nach dem Lauf zurückgesetzt). Erst einspielen, wenn Schritt 2 erprobt ist; Rückweg: die Zeile entfernen.
4. **Dateien nachziehen** (DB bleibt Wahrheit): je Thema nach der Messung. Reihenfolge nach Wirkung: (a) die 20 Etappen nur in der DB mit den zugehörigen `abschnitte`/`teilfaehigkeiten` aus der DB in die Dateien (reicht für `lassen`; mit `sperren` müssten auch ihre Aufgaben in die Datei, sonst meldet die Messung `aufgaben_nur_db_frei`; eine Datei mit Etappen ohne Aufgaben besteht `tools/inhalt_pruefen.py` nicht), (b) für Teil-Themen eine Teil-Zuordnung statt einer Stamm-Datei (Lernziele je Einheit), (c) die DB-Aufgaben je Lernziel in Blöcken von einigen Themen. Bis dahin gilt: nur `lassen` mit Messung, nie `sperren`/`loeschen` ohne ausdrückliche Erlaubnis in Höhe der gemessenen Zahl.

**Was noch eine DB-Aktion braucht:** Migration 1 (Funktionen) einspielen; optional Migration 2; danach der erste geschützte Abgleich je Thema. Die Messung selbst braucht keine.

## 4. Tests

`python3 -I tools/tests/abgleich_drift_test.py` (lokale Postgres-Instanz in /tmp mit Nachbau von Thema/Einheit/Aufgabe und den Live-Funktionen, nie die echte DB). Prüft Messung bei gleichem Stand, jeden Verlust-Code, Erlaubnis in Höhe, Teil-Einheiten (Doppelung), geänderte Aufgabe/Etappe, Gleichheit von Inline-Messung und Funktion, Sperre und Migrationsdateien = Werkzeugausgabe.
