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
- Live haben 3 249 Aufgaben Fehlbilder (Abschnitt 6).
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

## 5. Was ich brauchte (erledigt, Ergebnis siehe 6)
- Das Ergebnis der Abfrage an der echten Datenbank, alle JSON-Zeilen.
- Danach schreibe ich die Auswertung: welche Hypothese wie viel erklärt, und Vorschläge, z. B.:
  - Fehlbilder für die meistgeübten Bestandsaufgaben;
  - Nachtrag `fehlbild_nr` für alte Versuche als eigenes Paket;
  - Lücken-Regel lockern.

## 6. Auswertung (Ergebnis an der echten Datenbank, 03.12.)
Die Abfrage wurde mit unveränderter md5 ausgeführt; hier stehen nur Zahlen.

**Stand**
- Fehlbild-Daten seit 28.11.2026: an diesem Tag 6 341 Zeilen, danach 557 / 756 / 524 / 488 je Tag.
- Zusammen 8 666 Zeilen an 3 249 Aufgaben.
- Der Trigger ist an; der erste gespeicherte Treffer ist vom 28.11.

**Summe**

| | Fehler | endgültig | an Aufgaben mit Fehlbild | ohne | gespeichert | findet heute | lockere Nachrechnung | hätte treffen müssen |
|---|---|---|---|---|---|---|---|---|
| gesamt | 190 | 90 | 8 | 182 | 4 | 4 | 4 | **0** |
| Kind 1 | 109 | 53 | 4 | 105 | 2 | – | – | 0 |
| Kind 2 | 81 | 37 | 4 | 77 | 2 | – | – | 0 |

**Abdeckung der Fehler-Aufgaben**
- gesamt: 167 Aufgaben in 17 Flügen, davon 7 mit Fehlbild (in 5 Flügen);
- Kind 1: 95 Aufgaben in 4 Flügen, davon 3 mit Fehlbild (2 Flüge);
- Kind 2: 72 Aufgaben in 13 Flügen, davon 4 mit Fehlbild (3 Flüge).

**Je Antwortform** `[Fehler, mit Fehlbild, gespeichert, findet heute, locker]`

| Antwortform | Werte |
|---|---|
| Zahl | [108, 4, 0, 0, 0] |
| Auswahl | [58, 4, 4, 4, 4] |
| Lücken | [17, 0, 0, 0, 0] |
| Text | [7, 0, 0, 0, 0] |

**Je Weg**

| Weg | Werte |
|---|---|
| Übung | [126, 6, 3, 3, 3] |
| Wiederholung | [24, 2, 1, 1, 1] |
| Test | [11, 0, 0, 0, 0] |
| Knobel | [19, 0, 0, 0, 0] |
| Misch | [10, 0, 0, 0, 0] |

**Je Woche**

| Woche ab | Werte |
|---|---|
| 09.11. | [10, 0, …] |
| 16.11. | [98, 0, …] |
| 23.11. | [50, 3, 1, 1, 1] |
| 30.11. | [32, 5, 3, 3, 3] |

**Abdeckung aller Aufgaben** `[alle, mit Fehlbild]`

| Pool | Zahl | Auswahl | Lücken |
|---|---|---|---|
| Übung | [9 070, 1 323] | [6 004, 918] | [2 548, 494] |
| Sicherung | [2 398, 105] | [1 258, 72] | [730, 26] |
| Korrektur | [1 238, 93] | [645, 61] | [352, 25] |
| Test | [393, 35] | [208, 19] | [145, 28] |
| Knobel | [1 084, 6] | [152, 0] | [109, 0] |

- Expedition, Markierung und Bedingung haben keine Fehlbilder, Text fast keine.
- Je Klasse (gym_by): 5 [4 851, 893] · 6 [3 213, 372] · 7 [3 236, 658] · 8 [4 492, 737] · 9 [4 048, 313] · 10 [2 163, 137] · ohne Klasse [4 602, 97].

**Ergebnis je Hypothese**
- **(a) Abdeckung – Hauptursache, belegt.**
  - 182 von 190 Fehlern (96 %) liegen an Aufgaben ohne Fehlbild.
  - Von den 167 Aufgaben mit Fehlern haben nur 7 Fehlbilder.
  - Über alle Aufgaben sind etwa 11–15 % je Pool und Typ abgedeckt, im Übungspool rund 15 %, bei Sicherung, Korrektur und Test 4–19 %, bei Knobel praktisch 0.
- **(b) Kinder machen andere Fehler – beteiligt bei Zahl-Aufgaben.**
  - An Aufgaben mit Fehlbild trafen die 4 Auswahl-Fehler alle, die 4 Zahl-Fehler keinen, auch nicht in der lockeren Nachrechnung.
  - Bei Auswahl ist jede falsche Option ein Fehlbild; bei Zahl decken 2–3 hinterlegte Werte nur einen Teil der möglichen Fehler.
- **(c) Form – widerlegt.** Kein einziger „hätte treffen müssen“-Fall: 0 mehrdeutig, 0 Punkt, 0 spätere Lücke.
- **(d) Datum – erklärt die frühen Wochen.**
  - Die Wochen 09.11. und 16.11. (108 Fehler) liegen vor den Fehlbild-Daten (28.11.).
  - Ein Nachtrag alter Versuche brächte trotzdem nichts: `finden_jetzt` = 4 = gespeichert, die Aufgaben von damals haben auch heute keine Fehlbilder.
- **(e) Auswahl nicht geschrieben – widerlegt.** 4 von 4 gespeichert.
- **Wege:** Alle Wege speichern gleich (Übung 3/3, Wiederholung 1/1). Test, Knobel und Misch hatten keine Fehler an Aufgaben mit Fehlbild.

**Schluss:** Die Erkennung arbeitet richtig. Es fehlen Fehlbilder an genau den Aufgaben, die die Kinder üben. Mehr Treffer bringt nur ein gezielter Nachtrag (Abschnitt 7).

## 7. Plan: Fehlbilder gezielt an Bestandsaufgaben nachtragen

### 7.1 Reihenfolge nach Nutzen
1. **Auswahl der Etappen:** Lese-Abfrage `tools/tests/aus/fehlbild_etappen_lesen.sql` (nur SELECT, nur IDs und Zahlen). Je Kind:
   - `fehler_etappen`: höchstens 30 Etappen mit den meisten Fehlern an Aufgaben ohne Fehlbild, mit Fehlerzahl, endgültigen Fehlern, letztem Fehlertag, ob gelandet, Aufgaben der Etappe, davon ohne Fehlbild je Antwortform;
   - `naechste_etappen`: die nächsten höchstens 3 nicht gelandeten Etappen je Flug, in dem das Kind in den letzten 14 Tagen gearbeitet hat (Fahrplan-Reihenfolge).
2. **Erster Nachtrag:** die Schnittmenge, also Etappen mit aktuellen Fehlern, die noch nicht gelandet sind oder als Nächstes kommen. Danach die übrigen Fehler-Etappen, dann die nächsten Etappen ohne Fehler.
   - Kind 1 arbeitet in nur 4 Flügen, Kind 2 in 13. Der erste Nachtrag ist also klein: wenige Flüge, etwa 10–20 Etappen.
3. **Innerhalb einer Etappe:** zuerst die Pools, aus denen die Kinder wirklich Karten bekommen: Übung, dann Sicherung und Korrektur, dann Test. Knobel und Expedition zuletzt bzw. gar nicht.

### 7.2 Aufwand je Etappe (Schätzung)
Eine Etappe hat meist 15–60 Aufgaben über alle Pools; die genaue Zahl liefert `aufgaben`/`ohne_fb` aus der Abfrage.

| Antwortform | Vorgehen | Aufwand |
|---|---|---|
| **Auswahl** (höchste Trefferquote, 4 von 4) | Jede falsche Option ist ein Fehlbild-Kandidat (`art index`); der Wert ist fest. Es fehlt nur die Beschreibung je Option („warum sieht diese Option richtig aus?“) | etwa 1–2 Minuten je Aufgabe von Hand oder mit Schreiber-Entwurf und Prüfung; vollständig, weil jede falsche Antwort ein Fehlbild trifft |
| **Zahl** | 2–4 typische falsche Werte je Aufgabe, regelbasiert vorgeschlagen (7.3), Beschreibung je Lernkarte als Vorlage | mit Vorschlagswerkzeug etwa 1 Minute je Aufgabe Durchsicht; ohne Werkzeug 3–5 Minuten |
| **Lücken** | je Lücke 1–2 typische Werte (Vorzeichen, vertauschte Lücken, Teilergebnis) | etwa 2–3 Minuten je Aufgabe |

### 7.3 Was regelbasiert geht und was ein Schreiber braucht
- **Regelbasiert aus Lösung und Aufgabenstruktur** (Vorschlag mit Rechenweg, Schreiber bestätigt):
  - **Vorzeichen:** −Lösung, bei Aufgaben mit negativen Zwischenwerten.
  - **Halbieren vergessen bzw. doppelt:** Lösung × 2 bzw. ÷ 2 bei Lernkarten mit ½-Formeln (Dreieck, Trapez, Mittelwert aus zwei).
  - **Reihenfolge:** Ein Term ohne Punkt vor Strich, also von links nach rechts gerechnet. Rechenbar, wenn der Term als Text in der Frage steht.
  - **Stellenwert:** Lösung × 10ⁿ bzw. ÷ 10ⁿ, bei Einheiten-Umrechnung mit falschem Faktor (z. B. 100 statt 1 000).
  - **Rundung:** auf die falsche Stelle gerundet oder abgeschnitten statt gerundet.
  - **Prozent:** Grundwert und Prozentwert vertauscht, Prozentsatz als Zahl statt als Anteil.
- **Bereits ohne Fehlbild erkannt:** `antwort_bewerten` erkennt Vorzeichen, Komma verrutscht (×10, ×100, ×1 000) und gerundet schon jetzt als `grund`. Fehlbilder lohnen sich vor allem für **aufgabenspezifische** Fehler (Formel, Reihenfolge, Teilergebnis).
  - Die rein generischen Muster als Fehlbild-Zeilen zu speichern, brächte nur eine speziellere Beschreibung.
  - Vorschlag: generische Muster nicht als Zeilen, sondern als Fehlbild „light“ mitzählen. Ob `versuch.fehlbild` dafür eine Kennung wie `fb.vorzeichen` bekommen soll, ist eine eigene Entscheidung.
- **Von Hand bzw. vom Schreiber:**
  - Beschreibungen (kindgerecht, ohne Lösung zu verraten);
  - Fehler aus Textverständnis (falsche Größe genommen, Einheit vergessen);
  - Teilergebnisse mehrschrittiger Aufgaben;
  - alle Auswahl-Begründungen.
  - Jede regelbasierte Vorlage braucht eine Freigabe je Lernkarte, also einmal je Aufgabenfamilie, nicht je Aufgabe.

### 7.4 Prüfungen (Werkzeug, wie `tools/regelbezug_sql.py`)
- **Nie zufällig richtig:**
  - Zahl: |Wert − Lösung| > Toleranz;
  - Index: ≠ richtiger Index und gültig;
  - Lücke: ≠ richtiger Wert dieser Lücke, ganze Zahl.
  - Zusätzlich muss `antwort_bewerten` die nachgebaute Antwort (`schule.fehlbild_probeantwort`) als „gültig, falsch“ bewerten.
- **Nie doppeldeutig:**
  - Zwei Fehlbilder derselben Aufgabe liegen nie innerhalb der Toleranz zueinander (paarweise |w1 − w2| > Toleranz; bei Lücken je Lücke).
  - Dazu muss `schule.fehlbild_finden` für jede Probeantwort **genau dieses** Fehlbild finden; sonst Abbruch.
- **Gleiche Aufgabe wie gedacht:** Die Zuordnung Repo-Aufgabe → Datenbank prüft wie RB-S:
  - Einheit;
  - md5 des Fragetexts;
  - Antworttyp;
  - bei Auswahl md5 der Optionen;
  - Lösung als ganzes JSON.
  - Bei jeder Abweichung bricht das ganze Paket ab.
  - Einfacher für den Bestand: Die Abfrage liefert die Datenbank-IDs; das Paket prüft je ID md5(Frage) und Lösung gegen die Vorlage.

### 7.5 Freigegebene Aufgaben bleiben unverändert
- Fehlbilder sind **eigene Zeilen** in `schule.aufgabe_fehlbild`; der Aufgaben-Datensatz wird nicht berührt. `aufgabe_schutz` greift nicht.
- Der Schutz-Trigger `aufgabe_fehlbild_schutz` (`schule.regelbezug_schutz`) läuft nur **vor UPDATE oder DELETE**. **Einfügen ist an freigegebenen Einheiten erlaubt.** So steht es auch im RB-S-Paket („Einfügen ist erlaubt (Nachtrag)“), und so liefen die Nachträge seit 28.11.
- **Folge:** Ein eingefügtes Fehlbild an einer freigegebenen Aufgabe ist **unveränderlich**. Ein Fehler darin lässt sich nur durch eine neue Aufgabe berichtigen. Deshalb gelten die Prüfungen aus 7.4 vor dem Einspielen, mit Probelauf.
- **Pakete:** je Nachtrag eine Transaktion, Zweitlauf ändert nichts. Es kommen nur neue Zeilen in `aufgabe_fehlbild` (und gegebenenfalls `aufgabe_regel`) hinzu.
- **Berichtigungspakete**, die per xmin alle schule-Tabellen prüfen, dürfen nicht in derselben Transaktion laufen.

### 7.6 Nächste Schritte
1. Die Werkstatt lässt `fehlbild_etappen_lesen.sql` laufen; daraus wird die Liste für den ersten Nachtrag (Etappen und Aufgaben-IDs).
2. Für diese Etappen: Aufgaben aus dem Bestand bzw. der Datenbank holen. Auswahl-Aufgaben zuerst (Beschreibung je falscher Option), dann Zahl mit Vorschlagswerkzeug, dann Lücken.
3. Nachtrags-Werkzeug nach dem Muster `tools/regelbezug_sql.py`: Prüfungen aus 7.4, Probelauf, Abfrage vorher und nachher.
4. Nach 2 Wochen die Fehlbild-Analyse erneut laufen lassen. Erwartung: Der Anteil „mit_fb“ an den Fehlern steigt deutlich; die Trefferquote zeigt, ob die Zahl-Fehlbilder die echten Fehler treffen.
