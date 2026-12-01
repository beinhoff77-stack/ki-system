# Runde VT1A, Welle 3: Bestandsvergleich, Regel und Tabelle je Lernziel

Erzeugt von `bauen.py` aus den Feldern `bauplan`, `schema`, `idee`, `bestand`, `unterschied`, `regel` in `th_*.py` (Welle 3: `gleichungen.einfach`, `groessen.einheiten`, `messen.flaechen`). Bestand gelesen je Lernziel: `inhalte/themen/<einheit>.json` (alle Pools) und alle `inhalte/mathe-profi/rollend-*`. Schema = ruft ein geübtes Verfahren direkt ab, baut ein Bestandsformat nach, Text schreibt das Verfahren vor oder Optionen sind nur ausgerechnete Werte (aufgaben-vorgaben.md, Punkt 17).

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
| VT1A-156 | test | 3 | auswahl | d | reihenfolge_im_text | nein | `rr.gegenrechnung` | themen aufstellen (Fehlerbild) „Das Doppelte, vermindert um 4 … Falsch ist 2 · (x − 4)“; „Das 8-Fache einer Zahl, vermindert um 15, ergibt 105. Welche Gleichung passt?“ | Dort steht das Malnehmen vorne; hier wird erst abgezogen und dann verdoppelt. Die vier Gleichungen kreuzen Reihenfolge (Klammer ja/nein) und Rechenart (minus/plus), keine Option ist an der Form erkennbar. Fassung nach Urteil 1284: gefragt ist die Gleichung, nicht die Zahl. Warum kein Schema: Die Reihenfolge muss aus dem Text gelesen werden. |
| VT1A-157 | korrektur | 2 | auswahl | d | text_in_gleichung | nein | `rr.gegenrechnung` | themen aufstellen „Das 8-Fache einer Zahl, vermindert um 15, ergibt 105. Welche Gleichung passt?“ | Ähnliche Bauart wie der Bestand, aber in Alltagssprache („fünfmal nehmen“, „dann“) statt in Fachwörtern; die Ablenker trennen Reihenfolge, Vertauschen und „mal/plus“. Warum kein Schema: Die Übersetzung muss aus der Alltagssprache kommen. |
| VT1A-158 | korrektur | 2 | auswahl | c | gleichung_in_text | nein | `rr.gegenrechnung` | rollend-2 „Welcher Satz passt zur Gleichung (x + 6) · 3 = 27?“ | Wie rollend-2 von der Gleichung zum Satz (umgekehrt), hier ohne Klammer und mit den Verwechslungen Anzahl/Preis. Warum kein Schema: Die Richtung ist umgekehrt, kein Rechnen nötig. |
| VT1A-159 | sicherung | 2 | zahl | h | preis_aus_gleichung | ja | `rr.gegenrechnung` | themen aufstellen „Für 4 gleich teure Bälle und eine Pumpe für 6 € zahlt man zusammen 34 €. Wie viel kostet ein Ball?“ | Gleiche Leistung wie der Bestand, andere Zahlen und Einkleidung. Ich zähle sie als die eine Schema-Aufgabe des Lernziels. |
| VT1A-160 | sicherung | 3 | auswahl | h | zwei_personen_eine_gleichung | nein | `rr.gegenrechnung` | themen aufstellen (Bonus) „Drei Geschwister sind zusammen 30 Jahre alt …“ | Dort (Bonus) drei Personen; hier zwei Personen mit „5 mehr“, die Unbekannte kommt in der Gleichung zweimal vor. Warum kein Schema: Kein Bestandsformat, die Gleichung muss aus zwei Angaben gebaut werden. |

Schema: 1 von 5 · Denkfiguren: 5 verschieden · Baupläne: {'d': 2, 'c': 1, 'h': 2} · Test: VT1A-156

## groessen.einheiten / laenge

| Kennung | Pool | Stufe | Antwort | Bauplan | Denkfigur | Schema | Regel | nächstliegender Bestandskern | Unterschied |
|---|---|---|---|---|---|---|---|---|---|
| VT1A-161 | test | 3 | zahl | h | zwei_stufen_umrechnen | nein | `id.verhaeltnisse.groesse` | themen laenge (Test) „Rechne um: 13 km = ? m“; rollend-2 „Von einem 1,2 m langen Band werden Stücke von je 15 cm abgeschnitten …“ | Dort eine Umrechnung oder kleine Zahlen; hier zwei Umrechnungsstufen (km → m → cm) und danach eine Teilung, eingekleidet. Warum kein Schema: Kein Bestandsformat; man muss selbst die gemeinsame Einheit wählen. |
| VT1A-162 | korrektur | 2 | zahl | b | eine_spalte_zu_wenig | nein | `id.verhaeltnisse.groesse` | themen laenge (Fehlerbild) „7 m = 70 cm ist falsch: Das ist erst eine Spalte weiter, bei dm“ | Dort wird der Fehler erklärt; hier soll seine Größe bestimmt werden, und ein Fehlbild ist wieder eine Spalte daneben (dm). Warum kein Schema: Gefragt ist der Unterschied, nicht die Umrechnung. |
| VT1A-163 | korrektur | 2 | zahl | d | einheitentafel_lesen | nein | `id.verhaeltnisse.groesse` | themen laenge (Erklärung) „Einheitentafel: eine Tabelle mit einer Spalte je Einheit“ | Dort wird die Tafel erklärt; hier aus einer beschriebenen Tafel mit einer 0 in der Mitte abgelesen. Warum kein Schema: Die Tafel ist nur beschrieben, man muss sie sich vorstellen; die 0 ist der Prüfpunkt. |
| VT1A-164 | sicherung | 2 | zahl | d | km_und_m_zusammen | ja | `id.verhaeltnisse.groesse` | rollend-4 „Kim rechnet 3 km 40 m in Meter um …“ | Geübte Umrechnung mit gemischter Angabe. Ich zähle sie als die eine Schema-Aufgabe des Lernziels. |
| VT1A-165 | sicherung | 3 | auswahl | a | zahl_und_einheit_gegenlaeufig | nein | `id.verhaeltnisse.groesse` | themen laenge (Erklärung) „In die kleinere Einheit nimmst du mal, in die größere teilst du“ | Dort als Regel; hier wird gefragt, was mit der Zahl geschieht, wenn die Länge gleich bleibt (Zahl und Einheit gegenläufig). Warum kein Schema: Kein Rechnen, eine allgemeine Begründung. |

Schema: 1 von 5 · Denkfiguren: 5 verschieden · Baupläne: {'h': 1, 'b': 1, 'd': 2, 'a': 1} · Test: VT1A-161

## groessen.einheiten / zeit

| Kennung | Pool | Stufe | Antwort | Bauplan | Denkfigur | Schema | Regel | nächstliegender Bestandskern | Unterschied |
|---|---|---|---|---|---|---|---|---|---|
| VT1A-166 | test | 3 | zahl | h | ueber_mitternacht | nein | `id.verhaeltnisse.groesse` | themen zeit (Test) „Ein Film beginnt um 14:35 Uhr und dauert 1 h 20 min. Wann endet er?“; rollend-2 „Von 9:40 Uhr bis 11:15 Uhr: Bis 10:00 Uhr sind es ① min …“ | Dort innerhalb eines Tages und mit vorgegebenen Schritten; hier über Mitternacht und in Minuten, die Schritte muss man selbst wählen. Warum kein Schema: Kein Bestandsformat, der Weg über die volle Stunde ist nicht vorgegeben. |
| VT1A-167 | korrektur | 2 | zahl | b | stunde_hat_60 | nein | `id.verhaeltnisse.groesse` | themen zeit (Fehlerbild) „Uhrzeiten wie normale Zahlen abziehen: 2 015 − 1 840 = 175“; rollend-4 „Ein Zug fährt um 9:50 Uhr ab und kommt um 12:20 Uhr an …“ | Dort ist der Fehler erklärt oder ein Weg gefragt; hier ist der Fehlweg gegeben, und ein Fehlbild deutet das falsche Ergebnis weiter. Warum kein Schema: Der Fehlweg lenkt ab, die volle Stunde muss man selbst einsetzen. |
| VT1A-168 | korrektur | 2 | auswahl | c | zeitpunkt_rueckwaerts | nein | `id.verhaeltnisse.groesse` | rollend-2 „Ein Film dauert 1 h 50 min und endet um 21:15 Uhr. Wann hat er begonnen?“ | Ähnliche Bauart wie rollend-2 (rückwärts), hier mit Wahl unter Uhrzeiten, deren Ablenker je eine Verwechslung zeigen (100 Minuten, eine Stunde zu wenig, Richtung). Warum kein Schema: Rückwärts über die volle Stunde, nicht direkt ablesbar. |
| VT1A-169 | sicherung | 2 | zahl | d | minuten_in_sekunden | ja | `id.verhaeltnisse.groesse` | themen zeit „Wie viele Sekunden sind … min?“ (Übungen) | Geübte Umrechnung. Ich zähle sie als die eine Schema-Aufgabe des Lernziels. |
| VT1A-170 | sicherung | 3 | zahl | e | minuten_ueber_60 | nein | `id.verhaeltnisse.groesse` | themen zeit (Erklärung) „1 h = 60 min“; rollend-12 „Weg A: Ergänze bis zur vollen Stunde …“ | Dort eine Zeitspanne zwischen zwei Uhrzeiten; hier werden zwei Zeitspannen addiert (80 min über eine Stunde) und mit einer dritten verglichen. Warum kein Schema: Mehrere Schritte, kein Bestandsformat. |

Schema: 1 von 5 · Denkfiguren: 5 verschieden · Baupläne: {'h': 1, 'b': 1, 'c': 1, 'd': 1, 'e': 1} · Test: VT1A-166

## groessen.einheiten / kommaschreibweise

| Kennung | Pool | Stufe | Antwort | Bauplan | Denkfigur | Schema | Regel | nächstliegender Bestandskern | Unterschied |
|---|---|---|---|---|---|---|---|---|---|
| VT1A-171 | test | 3 | zahl | c | drei_stellen_bei_kg | nein | `rr.stellenwert` | themen kommaschreibweise (Test) „Rechne um: 21,866 t = ? kg“; rollend-12 „Tim rechnet: 3,08 kg sind 3 kg 8 g …“ | Dort wird umgerechnet oder eine fertige Umrechnung geprüft; hier muss man die Stellenzahl selbst richtig deuten und danach den Rest bis 4 kg bestimmen. Warum kein Schema: Zwei Schritte, die 0 an der dritten Stelle muss man selbst ergänzen. |
| VT1A-172 | korrektur | 2 | zahl | b | komma_fuenf_ist_fuenfzig | nein | `rr.stellenwert` | themen kommaschreibweise (Fehlerbild) „3 m 5 cm = 3,5 m ist falsch. 3,5 m sind 3 m 50 cm“; rollend-2 „Mia schreibt: 4 m 7 cm = 4,7 m. Was stimmt?“ | Dort wird die Schreibweise beurteilt; hier wird gefragt, welche Länge das Kind tatsächlich geschrieben hat (Zurückrechnen). Warum kein Schema: Gefragt ist die Folge des Fehlers in Zentimetern. |
| VT1A-173 | korrektur | 2 | auswahl | d | geld_zwei_stellen | ja | `rr.stellenwert` | themen kommaschreibweise (Erklärung) „Auf dem Preisschild steht 4,07 €: 4 Euro und 7 Cent“ | Nachbau des Beispiels aus der Erklärung mit anderen Zahlen. Ich zähle sie als die eine Schema-Aufgabe des Lernziels. |
| VT1A-174 | sicherung | 2 | auswahl | g | laengen_in_einer_einheit_vergleichen | nein | `rr.stellenwert` | rollend-2 „Welche Länge ist am größten?“ | Ähnliche Bauart wie rollend-2, hier mit 2,5 m gegen 2,05 m gegen 254 cm, sodass die Stellen hinter dem Komma den Ausschlag geben. Warum kein Schema: Kein Ausrechnen, sondern Deuten der Kommaschreibweise. |
| VT1A-175 | sicherung | 3 | auswahl | a | nullen_der_umrechnungszahl | nein | `rr.stellenwert` | themen kommaschreibweise (Erklärung) „Bei m und cm sind es zwei Stellen, bei kg und g drei“ | Dort als Regel; hier wird nach dem Grund gefragt (Umrechnungszahl), alle Optionen begründen mit „weil“. Warum kein Schema: Begründung statt Rechnung. |

Schema: 1 von 5 · Denkfiguren: 5 verschieden · Baupläne: {'c': 1, 'b': 1, 'd': 1, 'g': 1, 'a': 1} · Test: VT1A-171

## groessen.einheiten / massstab

| Kennung | Pool | Stufe | Antwort | Bauplan | Denkfigur | Schema | Regel | nächstliegender Bestandskern | Unterschied |
|---|---|---|---|---|---|---|---|---|---|
| VT1A-176 | test | 3 | zahl | c | massstab_rueckwaerts | nein | `id.verhaeltnisse.groesse` | themen massstab (Test) „Maßstab 1 : 5 000. Auf der Karte misst ein Weg 15 cm …“; rollend-2 „Zwei Orte liegen 4 km auseinander. Wie viele Zentimeter sind das auf einer Karte im Maßstab 1 : 50 000?“ | Dort ist der Maßstab gegeben; hier wird er aus Wirklichkeit und Karte zurückgerechnet, mit zwei Umrechnungsstufen. Warum kein Schema: Umkehrung der geübten Richtung. |
| VT1A-177 | korrektur | 2 | zahl | b | teilen_statt_mal | nein | `id.verhaeltnisse.groesse` | themen massstab (Fehlerbild) „Mit dem Maßstab teilen statt malnehmen ist falsch“ | Dort als Merksatz; hier mit vorgegebenem Fehlweg und Umrechnung des Ergebnisses in Meter. Warum kein Schema: Der Fehlweg lenkt ab, und die Einheit der Antwort ist eine andere als die der Rechnung. |
| VT1A-178 | korrektur | 2 | zahl | d | vergroesserung_zurueck | nein | `id.verhaeltnisse.groesse` | themen massstab (Erklärung) „Bei 10 : 1 ist das Bild 10-mal so groß“; rollend-2 „Ein Käfer ist in einem Buch im Maßstab 5 : 1 abgebildet …“ | Ähnlich zu rollend-2 (Vergrößerung), andere Zahlen; geprüft wird, dass bei einer Vergrößerung geteilt wird. Warum kein Schema: Richtung gegen die geübte Karten-Regel. |
| VT1A-179 | sicherung | 2 | zahl | d | karte_in_wirklichkeit | ja | `id.verhaeltnisse.groesse` | rollend-4 „Auf einer Karte 1 : 25 000 sind zwei Orte 6 cm voneinander entfernt …“ | Geübtes Verfahren mit anderen Zahlen. Ich zähle sie als die eine Schema-Aufgabe des Lernziels. |
| VT1A-180 | sicherung | 3 | zahl | g | zwei_massstaebe_vergleichen | nein | `id.verhaeltnisse.groesse` | themen massstab (Erklärung) „Maßstab: sagt, wie stark eine Karte verkleinert ist“ | Dort eine Karte; hier zwei Karten verglichen, ohne die Länge des Wegs zu kennen. Fassung nach Urteil 1284 als eine Zahl (keine Optionen mit richtigem Teilurteil). Warum kein Schema: Vergleich ohne Ausrechnen einer Länge. |

Schema: 1 von 5 · Denkfiguren: 5 verschieden · Baupläne: {'c': 1, 'b': 1, 'd': 2, 'g': 1} · Test: VT1A-176

## messen.flaechen / einheitsquadrate

| Kennung | Pool | Stufe | Antwort | Bauplan | Denkfigur | Schema | Regel | nächstliegender Bestandskern | Unterschied |
|---|---|---|---|---|---|---|---|---|---|
| VT1A-181 | test | 3 | zahl | c | reihen_rueckwaerts | nein | `id.flaeche_raum.auslegen` | rollend-4 „Ein Rechteck wird mit Quadraten von 1 cm² ausgelegt. In jede Reihe passen 6 Quadrate. Insgesamt sind es 42 …“ | Dort ist die Zahl pro Reihe gegeben; hier muss sie aus dem vergrößerten Rechteck erschlossen und dann auf das alte zurückgerechnet werden. Warum kein Schema: Zwei Schritte rückwärts, „Reihen mal Quadrate pro Reihe“ muss man selbst anwenden. |
| VT1A-182 | korrektur | 2 | zahl | b | plus_statt_mal | nein | `id.flaeche_raum.auslegen` | themen einheitsquadrate (Fehlerbild) „5 + 3 = 8 cm² ist falsch“; rollend-3 „Pia rechnet 5 + 3 + 5 + 3 = 16 …“ | Gleiche Fehlvorstellung wie im Bestand mit anderen Zahlen; das zweite Fehlbild (Rand gezählt) trennt Umfang und Fläche. Warum kein Schema: Der Fehlweg des Kindes ist gegeben und muss berichtigt werden. |
| VT1A-183 | korrektur | 2 | zahl | c | laenge_aus_flaeche | nein | `id.flaeche_raum.auslegen` | rollend-4 „Ein Rechteck wird mit Quadraten von 1 cm² ausgelegt. In jede Reihe passen 6 Quadrate. Insgesamt sind es 42 …“ | Dort ist die Zahl pro Reihe gegeben; hier die Breite, und man muss sie als Zahl der Reihen deuten, bevor man teilt. Warum kein Schema: Umkehrung mit Deutung der Breite. |
| VT1A-184 | sicherung | 2 | zahl | h | sticker_auslegen | ja | `id.flaeche_raum.auslegen` | themen einheitsquadrate (Test) „Ein Rechteck ist 5 cm lang und 2 cm breit. Wie viele Quadrate …“ | Gleiche Leistung wie der Test des Bestands, eingekleidet. Ich zähle sie als die eine Schema-Aufgabe des Lernziels. |
| VT1A-185 | sicherung | 3 | zahl | g | verschieden_aber_gleich_gross | nein | `id.flaeche_raum.auslegen` | rollend-12 „Ein Rechteck besteht aus 6 Reihen mit je 12 Einheitsquadraten. Weg A … Weg B …“ | Dort ein Rechteck auf zwei Wegen; hier zwei verschiedene Formen verglichen: Die längere Form hat weniger Fläche, Summen- und Längenvergleich führen in die Irre. Fassung nach Blindlösung 2 als Zahl-Aufgabe (keine Optionen, die an der Form erkennbar wären). Warum kein Schema: Vergleich mit einer Falle, nicht eine Fläche ausrechnen. |

Schema: 1 von 5 · Denkfiguren: 5 verschieden · Baupläne: {'c': 2, 'b': 1, 'h': 1, 'g': 1} · Test: VT1A-181

## messen.flaechen / einheiten

| Kennung | Pool | Stufe | Antwort | Bauplan | Denkfigur | Schema | Regel | nächstliegender Bestandskern | Unterschied |
|---|---|---|---|---|---|---|---|---|---|
| VT1A-186 | test | 3 | zahl | g | flaechen_vergleichen_mit_100 | nein | `id.flaeche_raum.auslegen` | themen einheiten (Test) „Rechne um: 29 ha = ? m²“; rollend-3 „Nenne eine Fläche in ganzen dm², die größer als 2,5 m² …“ | Dort wird umgerechnet; hier zwei Flächen in verschiedenen Einheiten verglichen, die falsche Umrechnungszahl 10 dreht sogar die Größenordnung um. Warum kein Schema: Vergleich mit Entscheidung, welche Zahl die Umrechnung trägt. |
| VT1A-187 | korrektur | 2 | zahl | b | zehn_statt_hundert | nein | `id.flaeche_raum.auslegen` | themen einheiten (Fehlerbild) „1 m² = 10 dm² ist falsch“; rollend-4 „Kim rechnet 4 m² in dm² um …“ | Gleiche Fehlvorstellung wie im Bestand, hier mit vorgegebenem falschem Ergebnis; das zweite Fehlbild (1 000) trennt eine andere Verwechslung. Warum kein Schema: Der Fehlweg ist gegeben, man muss die Umrechnungszahl begründet berichtigen. |
| VT1A-188 | korrektur | 2 | zahl | d | hundert_im_bild | nein | `id.flaeche_raum.auslegen` | themen einheiten (Erklärung) „Ein Quadrat mit 1 m Seite legst du mit Quadraten von 1 dm aus“; rollend-3 „Warum ist die Umrechnungszahl bei Flächen 100 und nicht 10?“ | Dort zwischen m² und dm²; hier zwischen dm² und cm² mit einer Fliese von 2 dm Seite, das Bild muss selbst gedacht werden. Warum kein Schema: Kein Umrechnen nach Regel, sondern Auslegen. |
| VT1A-189 | sicherung | 2 | zahl | d | hektar_in_ar | ja | `id.flaeche_raum.auslegen` | themen einheiten (Test) „Rechne um: 29 ha = ? m²“ | Geübte Umrechnung mit einem Schritt. Ich zähle sie als die eine Schema-Aufgabe des Lernziels. |
| VT1A-190 | sicherung | 3 | zahl | e | laenge_und_flaeche_umrechnen | nein | `id.flaeche_raum.auslegen` | rollend-3 „1 m² = ① dm², also 3 m² = 3 · ① = ② dm² …“ | Dort wird schrittweise mit vorgegebenen Lücken umgerechnet; hier ist nur die Seite in dm gegeben, und man muss Längen- und Flächenumrechnung selbst trennen. Warum kein Schema: Zwei mögliche Wege, keiner vorgegeben. |

Schema: 1 von 5 · Denkfiguren: 5 verschieden · Baupläne: {'g': 1, 'b': 1, 'd': 2, 'e': 1} · Test: VT1A-186

## messen.flaechen / zerlegen

| Kennung | Pool | Stufe | Antwort | Bauplan | Denkfigur | Schema | Regel | nächstliegender Bestandskern | Unterschied |
|---|---|---|---|---|---|---|---|---|---|
| VT1A-191 | test | 3 | zahl | c | ergaenzen_rueckwaerts | nein | `id.flaeche_raum.aus_dem_rechteck` | rollend-3 „Aus einem Rechteck von 10 cm mal 6 cm wird an einer Ecke ein kleineres Rechteck herausgeschnitten (ganze Zentimeter) …“ | Dort wird die übrige Fläche gesucht oder ein Rechteck gewählt; hier ist die übrige Fläche gegeben und die Seite des fehlenden Quadrats gesucht (ergänzen, dann rückwärts). Warum kein Schema: Umkehrung des Ergänzens, die Fläche muss in eine Seite zurückgeführt werden. |
| VT1A-192 | korrektur | 2 | zahl | b | alle_seiten_mal_fehler | nein | `id.flaeche_raum.aus_dem_rechteck` | themen zerlegen (Fehlerbild) „Alle Seiten der L-Form malnehmen ist falsch“; rollend-3 „Aus einem Rechteck von 8 m mal 6 m wird an einer Ecke ein Rechteck von 3 m mal 2 m herausgeschnitten …“ | Dort Fehlerbild oder zwei Wege; hier ein vorgegebener Fehlweg mit allen Zahlen und das Fehlbild „dazuzählen statt abziehen“. Warum kein Schema: Der Fehlweg ist gegeben, man muss das Ergänzen selbst wählen. |
| VT1A-193 | korrektur | 2 | zahl | d | zerlegen_und_ergaenzen_verbinden | nein | `id.flaeche_raum.aus_dem_rechteck` | themen zerlegen (Erklärung) „Zerlegen in Rechtecke und addieren oder ergänzen und abziehen“ | Dort zwei Wege für die Fläche; hier wird gefragt, wie groß das ergänzte Stück ist, sodass beide Wege zusammen gedacht werden müssen. Warum kein Schema: Das ergänzte Stück ist nicht direkt gegeben. |
| VT1A-194 | sicherung | 2 | zahl | h | zerlegt_addieren | ja | `id.flaeche_raum.aus_dem_rechteck` | rollend-4 „Eine L-förmige Fläche wird in zwei Rechtecke zerlegt: eines ist 6 m mal 3 m, das andere 2 m mal 4 m …“ | Gleiche Leistung wie rollend-4, andere Zahlen und Einkleidung. Ich zähle sie als die eine Schema-Aufgabe des Lernziels. |
| VT1A-195 | sicherung | 3 | zahl | a | beide_wege_gleich | nein | `id.flaeche_raum.aus_dem_rechteck` | themen zerlegen (Erklärung) „Beide Wege ergeben dasselbe“; rollend-12 „Ein rechteckiger Garten ist 12 m lang und 9 m breit. In einer Ecke liegt ein rechteckiger Teich …“ | Dort wird ein Weg gerechnet; hier liegen zwei falsche Ergebnisse auf zwei Wegen vor, und man muss die richtige Fläche finden und sehen, wo jeder Weg falsch lief. Fassung nach Blindlösung 2 mit Maßen und als Zahl-Aufgabe. Warum kein Schema: Zwei Fehlwege lenken ab. |

Schema: 1 von 5 · Denkfiguren: 5 verschieden · Baupläne: {'c': 1, 'b': 1, 'd': 1, 'h': 1, 'a': 1} · Test: VT1A-191

## messen.flaechen / verstehen

| Kennung | Pool | Stufe | Antwort | Bauplan | Denkfigur | Schema | Regel | nächstliegender Bestandskern | Unterschied |
|---|---|---|---|---|---|---|---|---|---|
| VT1A-196 | test | 3 | auswahl | f | umfang_gleich_flaeche_nicht | nein | `id.flaeche_raum.aus_dem_rechteck` | rollend-3 „Zwei Rechtecke haben beide den Umfang 20 cm …“; Erklärung verstehen (zwei Gärten mit 16 m Zaun) | Dort wird gerechnet, ein Beispiel genannt oder das Beispiel der Karte (Umfang 16) gezeigt; hier aus vier Paaren mit neuen Zahlen das eine gewählt, bei dem die Bedingung (gleicher Umfang) erfüllt ist und die Folgerung (gleiche Fläche) nicht; zwei Ablenker vertauschen Umfang und Fläche. Warum kein Schema: Für jedes Paar sind beide Größen zu prüfen und zu trennen. |
| VT1A-197 | korrektur | 2 | zahl | b | verdoppeln_vervierfacht | nein | `id.flaeche_raum.aus_dem_rechteck` | themen verstehen (Fehlerbild) „Doppelte Seiten, doppelte Fläche ist falsch“; rollend-12 „Bei einem Rechteck mit 5 cm Länge und 7 cm Breite werden Länge und Breite verdoppelt …“ | Ähnlich zu rollend-12, hier mit der Behauptung eines Kindes und gefragt nach der neuen Fläche (nicht nach dem Faktor). Warum kein Schema: Die Behauptung lenkt ab. |
| VT1A-198 | korrektur | 2 | zahl | d | rand_oder_flaeche | nein | `id.flaeche_raum.aus_dem_rechteck` | themen sachaufgaben (Fehlerbild) „Für den Zaun 12 · 7 = 84 rechnen ist falsch“ | Dort als Merksatz einer anderen Etappe; hier mit vorgegebenem Fehlweg und dem zweiten Fehlbild „halber Umfang“. Warum kein Schema: Man muss die Größe (Rand oder Fläche) selbst wählen. |
| VT1A-199 | sicherung | 2 | zahl | c | breite_aus_gleichem_umfang | ja | `id.flaeche_raum.aus_dem_rechteck` | rollend-12 „Ein Quadrat und ein Rechteck haben denselben Flächeninhalt von 36 cm² …“ | Ähnliche Bauart (eine Größe gleich, eine Seite gesucht), hier mit dem Umfang. Weil der Weg über den Umfang direkt ist, zähle ich sie als die eine Schema-Aufgabe des Lernziels. |
| VT1A-200 | sicherung | 3 | zahl | f | groesste_flaeche_bei_festem_umfang | nein | `id.flaeche_raum.aus_dem_rechteck` | rollend-3 „Nenne Länge und Breite (ganze Zentimeter) eines Rechtecks mit dem Umfang 24 cm und einer Fläche von weniger als …“ | Dort ein Rechteck unter einer Grenze; hier alle Rechtecke mit festem Umfang geprüft und das mit der größten Fläche gesucht. Warum kein Schema: Man muss alle Fälle bilden und vergleichen. |

Schema: 1 von 5 · Denkfiguren: 5 verschieden · Baupläne: {'f': 2, 'b': 1, 'd': 1, 'c': 1} · Test: VT1A-196
