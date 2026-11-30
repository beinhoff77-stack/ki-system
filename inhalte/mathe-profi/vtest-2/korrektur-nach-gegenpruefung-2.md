# Korrektur nach Urteil 1232 (Gegenprüfung zahlen.natuerlich und terme.umformen)

Stand 29.11.2026, Zweig `schreiber-w1-r2` (mit `origin/lernen-app` zusammengeführt). Maßstab: der neue Maßstab des Nutzers (README, Abschnitt „Maßstab für Verstehens-Aufgaben“) mit dem Nachtrag, dass gleichartige Aufgaben mehrfach vorkommen dürfen. Die lange Schema-Liste des Urteils beruhte auf der Regel „Antwort durch Einsetzen feststellbar“ und wird deshalb nicht umgesetzt. Ersetzt wurde nichts nur wegen Bestandsnähe.

## Befund → geschlossen wie

| Befund (Urteil 1232) | geschlossen wie |
|---|---|
| 041 Kern einer Bestandsaufgabe (Zahlenrätsel) | nach dem Nachtrag des Nutzers kein Ersatzgrund; Zahlen und Wortlaut sind eigene (k gesucht, Ergebnis 10). Bleibt. |
| 108 unmögliche Ausgangslage (zwei Kinder runden dieselben Zahlen verschieden), Option mit richtigem Teilurteil | Lea und Tom haben jetzt verschiedene Zahlenpaare und runden beide nach der Regel; Leas Fall steht als Information im Text, gefragt ist nur nach Tom. Vier Möglichkeiten mit je einem Urteil (offen / zu groß / zu klein / genau), keine mit Teilurteil. |
| 103 Ablenker beginnt mit dem richtigen Urteil | ersetzt; alle drei Ablenker sind einzelne falsche Aussagen (immer größer / nie größer / nie gleich). |
| 116 zwei austauschbare Ablenker | „111 ist größer …“ (gleiches Urteil wie „0111 ist kleiner“) ersetzt durch „Man kann 0111 gar nicht bewerten …“. |
| 112 richtige Option ohne Gegenbeispiel; Ablenker „unter 10 … erst ab X“ schon widerlegt | richtige Möglichkeit mit III → IV; alle Möglichkeiten gleich gebaut, jede mit Beispiel, die falschen mit falschem Beispiel (IV → V, IX → X, VIII → IX „länger“). Der Ablenker „unter 10“ ist ersetzt. |
| 035 Fehler in einer Plusklammer | neu: 12 + (2x − 1) − (−3x + 4), Fehler in Zeile 2 in der Minusklammer (Minus vor −3x nicht umgekehrt), richtig 5x + 7. |
| 090 „natürliche Zahlen“; 093 ernster Konkurrent zum Test | „natürliche Zahlen“ im Text. 093 ist anspruchsvoller (Einsicht, warum von rechts gruppiert wird, und Teilbarkeit der Stellenzahl durch 3): Pools getauscht, 093 Test, 090 Sicherung (Stufe 2). |
| Tests 085 und 110 | 110: Die Umschreibungen (IIII, IV, …) stehen nicht mehr im Text, nur die Regeln; das Kind muss selbst sehen, dass nur 4 und 9 Zeichen sparen. 085 bleibt, Begründung nach dem neuen Maßstab: Die drei Fälle (Stellen 1/4, 2/5, 3/6) entstehen erst durch die Einsicht „1 000-mal so viel = drei Stellen weiter links“; kein geübtes Verfahren, und das Bauen der größten Zahl verlangt eine zweite Überlegung. |
| 030 schwacher Abstand zum Bestand | nach dem Nachtrag kein Ersatzgrund (andere Zahlen, anderer Fehler). Bleibt. |
| 042 gleicher Koeffizientenvergleich wie Test 039 | nach dem Nachtrag kein Ersatzgrund; Ablenker neu geprüft und einer geändert (siehe unten). |
| 109 Routine | neu gebaut: Klasse A „rund 300 €“ (Hunderter), Klasse B „rund 280 €“ (Zehner) – wer hat mehr? Richtig: nicht entscheidbar (Bereiche 250–349 und 275–284 überschneiden sich). 106 bleibt die eine Schema-Aufgabe von runden_sinnvoll. |
| 095 schlichtes Skalenverhältnis | als die eine Schema-Aufgabe von strahl_eintragen ausgewiesen (Sicherung). |

## Durchsicht aller Auswahl-Aufgaben nach den Ablenker-Regeln

Zusätzlich geändert:
- 039: „Das weiß man erst, wenn … x = 2“ war mit „Das weiß man nicht …“ austauschbar → ersetzt durch „Das hängt noch von a ab …“.
- 042: Zwei Ablenker sagten „für keine Zahl“ → einer sagt jetzt „für jede Zahl x“ (gleiche Zahlglieder genügen nicht).
- 097: „genau 10 zu weit rechts“ enthielt das richtige Teilurteil „genau 10 daneben“ → ersetzt durch „nur bei großen Zahlen daneben“.
- 104: Drei Ablenker liefen auf „nie gleich“ hinaus → ein Ablenker neu („immer gleich bei Abstand unter 100“), einer ohne den Zusatz „ist nie gleich“.
- 117: „A ist mindestens doppelt so groß“ war mit „A ist größer“ austauschbar → ersetzt durch „A ist nur dann größer, wenn A auch mehr Stellen hat“.
Geprüft und ohne Änderung: 030, 036, 040, 086, 088, 091, 092, 096, 099, 107, 111.

## Neue oder geänderte Kennungen

Neu gebaut: 035, 109. Geändert: 039, 042 (je ein Ablenker), 090/093 (Pooltausch, 090 Text), 097, 103, 104, 108, 110 (Text), 112, 116, 117. Technik: `gegenrechnung.py` (035, 108, 109, 112), `sonderfaelle.md`, README.

## Die eine Schema-Aufgabe je Lernziel (neuer Maßstab)

| Lernziel | Schema | Test |
|---|---|---|
| zusammenfassen | 030 (Fehler-Detektiv) | 029 |
| minusklammer | 035 (Fehler-Detektiv) | 034 |
| aequivalenz | 043 (vereinfachen und gruppieren) | 039 |
| stellenwert | 087 (Fehler-Detektiv) | 085 |
| ziffern_zu_zahlwort | 092 (Fehler-Detektiv) | 093 |
| strahl_eintragen | 095 (Skalenverhältnis) | 098 |
| runden_regel | 102 (Fehler-Detektiv) | 100 |
| runden_sinnvoll | 106 (Division mit Rest deuten) | 105 |
| roemisch_schreiben | 111 (Regelverstoß erkennen) | 110 |
| dualsystem | 116 (führende Null) | 115 |

## Offene Zweifel
- 109 und der Test 105 nutzen beide Rundungsbereiche (andere Denkleistung: Vergleich zweier verschieden genauer Angaben gegen Teilen mit Rest).
- 112: Drei Ablenker laufen auf „länger“ hinaus, mit verschiedenen Begründungen und Reichweiten (nie kürzer / jedes Mal länger / länger bei mehr Ziffern); ein strenger Prüfer könnte zwei davon austauschbar nennen.
- 088 und 107 haben je zwei spiegelbildliche Ablenker (nur die mittlere / nur die letzte Null; nur die erste / nur die zweite Angabe); die Urteile sind verschieden, daher belassen.
- 085: Begründung nach dem neuen Maßstab statt Umbau.
