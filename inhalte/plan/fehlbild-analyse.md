# Fehlbild-Analyse: Warum treffen nur wenige falsche Antworten ein Fehlbild?

Stand 03.12.2026 · Zweig `helfer-fehlbild-analyse` (ab lernen-app 08a5a8ee). Es ist eine reine Untersuchung: Es wird nichts eingespielt, und es wurde nichts in der Datenbank gelesen.

**Befund (Werkstatt):** Bei einer Zählung trafen nur 4 von 186 Fehlern ein Fehlbild.

**Lese-Abfrage:** `tools/tests/aus/fehlbild_analyse_lesen.sql`
- nur SELECT, braucht kein Paket;
- liefert nur Zählungen und IDs, keine Aufgabentexte und keine Antworten;
- Test im Nachbau mit erfundenen Daten: `tools/tests/fehlbild_analyse_test.py`.

## 1. So funktioniert die Zuordnung heute (aus dem Repo)

**Seit wann:** Paket RB-S (`supabase/migrations/20261204_rb_s_regelbezug.sql`). Dazu kommen die Daten-Nachträge:
- `tools/regelbezug_sql.py` → `tools/tests/aus/rb_nachtrag_r01…r15.sql`, `rb_nachtrag_formeln.sql`, `rb_nachtrag_heft7.sql`;
- danach mit den Inhalten selbst: KL7-L, HEFT7, LUECKEN58, rollend 14/15.

**Wo bestimmt und gespeichert:**
- **Trigger `versuch_fehlbild`** (BEFORE INSERT auf `schule.versuch`).
  - Er läuft bei **jeder** falschen Antwort, egal auf welchem Weg: Übung, Mischkarte, Wiederholung, Expedition, Test. Er hängt am Speichern, nicht an der Aktion.
  - Er ruft `schule.fehlbild_finden(aufgabe, antwort)` und schreibt `fehlbild_nr` und `fehlbild`.
  - Fehler im Trigger werden geschluckt; der Versuch wird dann ohne Fehlbild gespeichert.
- **Rückmeldung an das Kind:** `uebung_pruefen_intern` liefert `regelbezug`, nur beim endgültigen Fehler. Tests und Expeditionen bekommen keine Rückmeldung, speichern aber das Fehlbild.
- **Nachträglich:** Alte Versuche wurden **nicht** umgeschrieben (kein UPDATE). `schule.versuch_regelbezug` rechnet für „Was wackelt“ beim Lesen nach (`nachtraeglich: true`). `fehlbild_nr` bleibt also bei allem leer, was vor RB-S gespeichert wurde.

**Antwortformen in `fehlbild_finden`:**

| Antworttyp | Vergleich |
|---|---|
| `zahl` | wie `antwort_bewerten`: Leerzeichen weg, Einheit weg, − → -, Komma → Punkt; **ein Punkt in der Eingabe → kein Fehlbild** (gilt in der App als Formatfehler); Wert innerhalb der Toleranz der Aufgabe |
| `auswahl`, `markierung` | Index gleich |
| `luecken` | ganze Zahlen; **nur die erste falsche Lücke** zählt (spätere gelten als Folgefehler) |
| `text` | ohne Leerzeichen, Groß/Klein egal |
| `bedingung` | keine Fehlbilder |

Es gibt keine Antwortform „Term“ oder „Bruch“; Brüche stehen als Zahl oder Lücken.

**Weitere Regeln:**
- **Mehrdeutig → kein Treffer:** Passen zwei Fehlbilder derselben Aufgabe (bei Toleranz möglich), liefert die Funktion null.
- **Normalisierung:** Sie ist dieselbe wie bei der Bewertung. Was die Bewertung annimmt, kann die Fehlbild-Suche lesen. Ein Formatproblem zwischen Speichern und Suchen ist daher bei Übung, Mischkarte und Wiederholung unwahrscheinlich.
  - Die Testantwort-Funktion (`schule_test_antwort`) steht nicht in den Repo-Migrationen. Wie sie die Antwort speichert, habe ich nicht gesehen. Die Abfrage zeigt die Antwortform je Weg (`je_form`, nur die Schlüssel).

**Welche Aufgaben überhaupt Fehlbilder haben:**
- Nur die **neu geschriebenen Vorrats-Aufgaben**:
  - rollend Runden 1–15, Pool `uebung`;
  - die Pakete Formeln, HEFT7, KL7-L, LUECKEN58.
- Laut `inhalte/plan/regelbezug.md`: 2 028 Aufgaben der Runden 1–13 mit 5 047 übernehmbaren Fehlbildern.
- Der **Bestand** in `inhalte/themen/*.json` (97 Dateien, **26 698 Aufgaben**: 14 407 Zahl, 8 217 Auswahl, 3 939 Lücken, 116 Markierung, 19 Text) hat in den Dateien **keine Fehlbilder**. Er bekam in RB-S keine.
- **Test-Aufgaben** (Pool `test`/`korrektur`) kommen aus dem Bestand bzw. den Flugtest-Paketen. Fehlbilder gibt es dort nur, wenn ein Paket sie ausdrücklich mitgebracht hat.

## 2. Hypothesen und ihre Prüfung (Teil der Abfrage)

| | Hypothese | Prüfung in der Abfrage | Einschätzung ohne Daten |
|---|---|---|---|
| a | Viele Aufgaben haben gar keine Fehlbilder | `summe.mit_fb`/`ohne_fb`, `abdeckung_fehleraufgaben`, `abdeckung_alle_aufgaben` (je Pool/Typ und Klasse) | **sehr wahrscheinlich Hauptursache.** Fehlbilder gibt es nur für die neuen Vorrats-Aufgaben (wenige Tausend von etwa 29 000); der Bestand und die Tests haben keine |
| b | Fehlbilder da, aber die Kinder machen andere Fehler | `summe.mit_fb` gegen `summe.einfach`: Fehler an Aufgaben mit Fehlbild, die auch mit lockerer Nachrechnung keines treffen | plausibel als zweite Ursache: 2–3 Fehlbilder je Aufgabe decken nur typische Fehler ab |
| c | Vergleich scheitert an der Form | `haette` mit Gründen `punkt_als_dezimal`, `mehrdeutig`, `nicht_erste_falsche_luecke`, `sonst`; `je_form` | wenig wahrscheinlich (gleiche Normalisierung wie die Bewertung). Möglich bei Lücken (nur die erste falsche zählt) und bei mehrdeutigen Toleranzen |
| d | Zuordnung erst seit einem Datum / nur auf bestimmten Wegen | `stand` (Trigger an?, erster gespeicherter Treffer, an welchen Tagen Fehlbild-Daten eingetragen wurden), `je_woche`, `je_weg`, Grund `trigger_nicht_gelaufen` | **wahrscheinlich beteiligt:** Alles vor RB-S bzw. vor dem jeweiligen Nachtrag hat kein `fehlbild_nr`, es wurde nicht nachgetragen. Die Wege selbst sind gleich behandelt (Trigger) |
| e | Bei Auswahl sind Fehlbilder da, werden aber nicht geschrieben | `je_antwortform.auswahl`: `[fehler, mit_fb, gespeichert, finden_jetzt, einfach]` | unwahrscheinlich: Index-Vergleich ist einfach; `finden_jetzt` > `gespeichert` hieße Trigger/Datum (d) |

**Lesart der Gründe für „hätte treffen müssen“ (`haette_gruende`):**
- `trigger_nicht_gelaufen`: `fehlbild_finden` findet es **heute**, gespeichert ist es nicht. Der Versuch ist älter als Trigger oder Fehlbild-Daten (oder der Trigger hat einen Fehler geschluckt).
- `mehrdeutig`: mehrere Fehlbilder passen; die Funktion gibt bewusst keines aus.
- `punkt_als_dezimal`: Zahl mit Punkt. Auf dem Übungsweg kann das nicht gespeichert sein (Formatfehler); taucht es auf, kommt es von einem anderen Weg, z. B. Test.
- `nicht_erste_falsche_luecke`: Das Fehlbild passt an einer späteren Lücke, davor ist schon eine Lücke falsch.
- `sonst`: z. B. Einheit oder Schreibweise, die nur die lockere Nachrechnung annimmt.

## 3. Die Abfrage
Datei `tools/tests/aus/fehlbild_analyse_lesen.sql` (md5 im Commit-Bericht).

**Gruppen:** Kind 1, Kind 2 und „gesamt“ (alle Lernenden ohne Testkind).

**Ausgabe:** Zeilen `{"teil": …}`:
- `stand`:
  - Fehlbild-Zeilen und Aufgaben mit Fehlbild;
  - ob der Trigger an ist;
  - erster gespeicherter Treffer;
  - Tage, an denen Fehlbild-Daten eingetragen wurden.
- `summe` je Gruppe:
  - `fehler` (alle falschen Versuche) und `endgueltig`;
  - `mit_fb` / `ohne_fb`, `gespeichert`, `finden_jetzt`, `einfach`;
  - `haette` mit Gründen und bis zu 20 Aufgaben-IDs.
- `je_antwortform`, `je_weg`, `je_pool`, `je_woche`, `je_form` je Gruppe: jeweils `[fehler, mit_fb, gespeichert, finden_jetzt, einfach]`.
  - Weg: test, misch, expedition, bonus, wiederholung (angenähert über die Wiederholungs-Runde, ±5 s) oder uebung.
- `abdeckung_alle_aufgaben`: freigegebene Aufgaben je Pool:Typ und je Klasse (gym_by), jeweils `[Aufgaben, mit Fehlbild]`.
- `abdeckung_fehleraufgaben` je Gruppe: verschiedene Aufgaben und Einheiten mit Fehlern, davon mit Fehlbild.

**Nutzt nur live vorhandene, lesende Funktionen:** `fehlbild_finden` (RB-S), `fehler_endgueltig_am` (LW-S 2), `thema_jahrgang`.

**Vorsicht bei der Laufzeit:** `fehlbild_finden` und `fehler_endgueltig_am` laufen je falschem Versuch, `thema_jahrgang` je Einheit. Bei einigen hundert Fehlern unkritisch.

## 4. Was schon ohne Daten sicher ist
1. Der Bestand (26 698 Aufgaben in `inhalte/themen`) hat keine Fehlbilder. Fehler an Bestandsaufgaben können nie ein Fehlbild treffen.
2. Fehlbilder hängen nur an Übungsaufgaben der neuen Pakete. Testfragen treffen nur, wenn ihr Paket Fehlbilder mitgebracht hat.
3. Versuche von vor RB-S bzw. vor dem Nachtrag der jeweiligen Aufgabe haben kein gespeichertes Fehlbild. Es wurde nicht nachgetragen; nur „Was wackelt“ rechnet es beim Lesen nach.
4. Bei Lücken zählt nur die erste falsche Lücke, bei mehreren passenden Fehlbildern keines. Beides ist bewusst so gebaut (RB-S, „lieber keins als ein falsches“).

## 5. Was ich brauche
- Das Ergebnis der Abfrage an der echten Datenbank, alle JSON-Zeilen.
- Danach schreibe ich die Auswertung: welche Hypothese wie viel erklärt, und Vorschläge, z. B.:
  - Fehlbilder für die meistgeübten Bestandsaufgaben;
  - Nachtrag `fehlbild_nr` für alte Versuche als eigenes Paket;
  - Lücken-Regel lockern.
