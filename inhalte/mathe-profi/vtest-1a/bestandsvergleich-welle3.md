# Runde VT1A, Welle 3: Bestandsvergleich, Regel und Tabelle je Lernziel

Erzeugt von `bauen.py` aus den Feldern `bauplan`, `schema`, `idee`, `bestand`, `unterschied`, `regel` in `th_*.py` (Welle 3: `gleichungen.einfach`). Bestand gelesen je Lernziel: `inhalte/themen/<einheit>.json` (alle Pools) und alle `inhalte/mathe-profi/rollend-*`. Schema = ruft ein geübtes Verfahren direkt ab, baut ein Bestandsformat nach, Text schreibt das Verfahren vor oder Optionen sind nur ausgerechnete Werte (aufgaben-vorgaben.md, Punkt 17).

Baupläne: a Begründung wählen/geben; b Fehlvorstellung aufdecken; c Rückwärts mit Wahl; d Darstellungswechsel; e Was-wäre-wenn/Invarianz; f Gegenbeispiel/immer–manchmal–nie; g Vergleichen ohne Ausrechnen; h Modellwahl.

Regeln der Lernkarten, die im Katalog nicht mit der Einheit in der Themenliste stehen (trotzdem vergeben, weil die Lernkarte sie führt): keine.

## gleichungen.einfach / waage

| Kennung | Pool | Stufe | Antwort | Bauplan | Denkfigur | Schema | Regel | nächstliegender Bestandskern | Unterschied |
|---|---|---|---|---|---|---|---|---|---|
| VT1A-146 | test | 3 | zahl | c | dose_auf_beiden_seiten | nein | `rr.waage` | themen waage (Bonus) „3 Würfel wiegen so viel wie 2 Kugeln …“; (Test) „Die Waage ist im Gleichgewicht: x + 19 = 53“ | Dort steht die Unbekannte nur links; hier liegen Dosen auf beiden Seiten, und man muss zuerst auf beiden Seiten eine Dose wegnehmen. Warum kein Schema: Kein Bestandsformat, die Gleichung ist nicht vorgegeben. |
| VT1A-147 | korrektur | 2 | zahl | b | nur_links_wegnehmen | nein | `rr.waage` | themen waage (Fehlerbild) „Nur links 3 wegnehmen ergibt x = 10 … Die Waage kippt“; korrektur „Du nimmst links 25 weg. Was musst du rechts tun …?“ | Dort wird gefragt, was rechts zu tun ist (Auswahl); hier ist der halbe Schritt eines Kindes gegeben, und gesucht ist, wie viel rechts liegen muss. Warum kein Schema: Man muss den Fehler des Kindes erkennen und zu Ende führen. |
| VT1A-148 | korrektur | 2 | auswahl | d | gleichung_nach_dem_wegnehmen | ja | `rr.waage` | themen waage (Erklärung) „Links bleibt die Dose, rechts bleiben 10 − 3 = 7 Murmeln“ | Nachbau des Schritts aus der Erklärung mit anderen Zahlen. Ich zähle sie als die eine Schema-Aufgabe des Lernziels. |
| VT1A-149 | sicherung | 2 | zahl | e | dazulegen_aendert_nichts | nein | `rr.waage` | themen waage „Die Waage ist im Gleichgewicht: 33 = x + 15. Welche Zahl ist x?“ | Dort wird gelöst; hier wird die Waage auf beiden Seiten verändert, und man muss sehen, dass die Dose gleich bleibt (Invarianz). Warum kein Schema: Gefragt ist die Wirkung einer Änderung, nicht ein Lösungsschritt. |
| VT1A-150 | sicherung | 3 | auswahl | g | gleiche_loesung_erkennen | nein | `rr.waage` | themen waage „Welche Zahl ist die Lösung von 11 + x = 40? Probiere aus.“ | Dort wird eine Lösung gesucht; hier vier Gleichungen verglichen: Nur wer auf beiden Seiten dasselbe getan hat, behält die Lösung. Warum kein Schema: Man kann jede lösen, schneller ist die Einsicht „beide Seiten plus 4“. |

Schema: 1 von 5 · Denkfiguren: 5 verschieden · Baupläne: {'c': 1, 'b': 1, 'd': 1, 'e': 1, 'g': 1} · Test: VT1A-146

## gleichungen.einfach / zwei_schritte

| Kennung | Pool | Stufe | Antwort | Bauplan | Denkfigur | Schema | Regel | nächstliegender Bestandskern | Unterschied |
|---|---|---|---|---|---|---|---|---|---|
| VT1A-151 | test | 3 | zahl | c | kette_rueckwaerts_dann_vorwaerts | nein | `rr.gegenrechnung` | themen zwei_schritte (Test) „Rechne die Rechenkette rückwärts: x · 11 − 25 = 63“; rollend-2 „Ich denke mir eine Zahl, nehme sie mal 6 und ziehe 12 ab …“ | Dort endet die Aufgabe mit der Startzahl; hier muss man erst rückwärts in der richtigen Reihenfolge rechnen und die Startzahl dann in eine andere Kette einsetzen. Warum kein Schema: Zwei Ketten, kein Bestandsformat. |
| VT1A-152 | korrektur | 2 | zahl | b | zuerst_geteilt_fehler | nein | `rr.gegenrechnung` | themen zwei_schritte (Fehlerbild) „Bei 2 · x + 6 = 20 erst teilen: 10 − 6 = 4“; rollend-2 „Jemand löst 5 · x − 3 = 32 so: Schritt 1: 32 : 5 …“ | Gleiche Fehlvorstellung wie im Bestand, hier mit vorgegebenem Fehlweg und der Frage nach der richtigen Lösung; das Fehlbild „+ 6 statt − 6“ trennt eine zweite Verwechslung. Warum kein Schema: Der Fehlweg lenkt ab, man muss die Reihenfolge selbst richtigstellen. |
| VT1A-153 | korrektur | 2 | auswahl | d | rueckweg_waehlen | ja | `rr.gegenrechnung` | themen zwei_schritte „Welcher Rechenweg löst x · 4 − 15 = 33?“ | Wie im Bestand wird ein Rückweg gewählt, hier mit „geteilt“ im ersten Schritt. Ich zähle sie als die eine Schema-Aufgabe des Lernziels. |
| VT1A-154 | sicherung | 2 | auswahl | c | letzter_schritt_bestimmt_anfang | nein | `rr.gegenrechnung` | themen zwei_schritte (Erklärung) „Kehre den letzten Schritt zuerst um“ | Dort wird eine Kette gelöst; hier ist der erste Rückwärts-Schritt vorgegeben, und man muss die passende Kette finden (Umkehrung der Umkehrung). Warum kein Schema: Keine Zahl zu rechnen. |
| VT1A-155 | sicherung | 3 | zahl | e | unterschied_rueckwaerts | nein | `rr.gegenrechnung` | themen zwei_schritte (Bonus) „Ich denke mir eine Zahl, addiere 5, nehme das Ergebnis mal 3 …“ | Dort eine Zahl rückwärts gesucht; hier verglichen, wie sich eine Änderung des Ergebnisses rückwärts auf die Startzahl auswirkt. Warum kein Schema: Zwei Rückwege und ein Vergleich, kein Bestandsformat. |

Schema: 1 von 5 · Denkfiguren: 5 verschieden · Baupläne: {'c': 2, 'b': 1, 'd': 1, 'e': 1} · Test: VT1A-151

## gleichungen.einfach / aufstellen

| Kennung | Pool | Stufe | Antwort | Bauplan | Denkfigur | Schema | Regel | nächstliegender Bestandskern | Unterschied |
|---|---|---|---|---|---|---|---|---|---|
| VT1A-156 | test | 3 | zahl | b | reihenfolge_im_text | nein | `rr.gegenrechnung` | themen aufstellen (Fehlerbild) „Das Doppelte, vermindert um 4 … Falsch ist 2 · (x − 4)“; „Ich denke mir eine Zahl, nehme sie mal 3 und addiere dann 17 …“ | Dort steht das Malnehmen vorne; hier wird erst abgezogen und dann verdoppelt, und die falsche Übersetzung (verdoppeln zuerst) führt auf eine andere Zahl. Warum kein Schema: Die Reihenfolge muss aus dem Text gelesen werden. |
| VT1A-157 | korrektur | 2 | auswahl | d | text_in_gleichung | nein | `rr.gegenrechnung` | themen aufstellen „Das 8-Fache einer Zahl, vermindert um 15, ergibt 105. Welche Gleichung passt?“ | Ähnliche Bauart wie der Bestand, aber in Alltagssprache („fünfmal nehmen“, „dann“) statt in Fachwörtern; die Ablenker trennen Reihenfolge, Vertauschen und „mal/plus“. Warum kein Schema: Die Übersetzung muss aus der Alltagssprache kommen. |
| VT1A-158 | korrektur | 2 | auswahl | c | gleichung_in_text | nein | `rr.gegenrechnung` | rollend-2 „Welcher Satz passt zur Gleichung (x + 6) · 3 = 27?“ | Wie rollend-2 von der Gleichung zum Satz (umgekehrt), hier ohne Klammer und mit den Verwechslungen Anzahl/Preis. Warum kein Schema: Die Richtung ist umgekehrt, kein Rechnen nötig. |
| VT1A-159 | sicherung | 2 | zahl | h | preis_aus_gleichung | ja | `rr.gegenrechnung` | themen aufstellen „Für 4 gleich teure Bälle und eine Pumpe für 6 € zahlt man zusammen 34 €. Wie viel kostet ein Ball?“ | Gleiche Leistung wie der Bestand, andere Zahlen und Einkleidung. Ich zähle sie als die eine Schema-Aufgabe des Lernziels. |
| VT1A-160 | sicherung | 3 | auswahl | h | zwei_personen_eine_gleichung | nein | `rr.gegenrechnung` | themen aufstellen (Bonus) „Drei Geschwister sind zusammen 30 Jahre alt …“ | Dort (Bonus) drei Personen; hier zwei Personen mit „5 mehr“, die Unbekannte kommt in der Gleichung zweimal vor. Warum kein Schema: Kein Bestandsformat, die Gleichung muss aus zwei Angaben gebaut werden. |

Schema: 1 von 5 · Denkfiguren: 5 verschieden · Baupläne: {'b': 1, 'd': 1, 'c': 1, 'h': 2} · Test: VT1A-156
