# Korrektur nach der Prüfung auf Lesbarkeit (Welle 1, vtest-2: zahlen.natuerlich, terme.umformen)

Stand 29.11.2026, Zweig `schreiber-w1-r2` (mit `origin/lernen-app` zusammengeführt). Grundlage: `inhalte/plan/aufgabentexte-regeln.md` und `inhalte/mathe-profi/pruefung-aufgabentexte-welle1.md`. Nur Wortlaut geändert; Lösungen, Pools und Schema-Rollen sind unverändert.

## Befund → geschlossen wie
| Befund | geschlossen wie |
|---|---|
| 039, 041 „gleichwertig“ (Karte: „äquivalent“) | in allen Aufgaben von terme.umformen überall „äquivalent“ (Text, Möglichkeiten, Lösungsweg, Rückmeldungen), auch in 040, 042, 043. |
| 092 „Millionenklasse …“ (Karte: Dreiergruppen) | Zeile 1 führt die drei Dreiergruppen ein; danach Millionen-, Tausender-, Einergruppe. Ebenso in 090, 091, 093, 094 („Klasse“ → „Dreiergruppe“, „Klassenwort“ → „Gruppenwort“). |
| 108 überladen | auf Tom allein gestrafft („Malaufgabe mit zwei natürlichen Zahlen; keine endet auf 0“), Satz über die zweite Schätzerin gestrichen. Erhalten: „nicht immer“ und alle drei Fälle im Lösungsweg (zu klein, zu groß, genau gleich). |
| 040 Figur ohne Bild | Figur in Worten: jede Seite ein Holz, n Quadrate nebeneinander, Nachbarquadrate teilen ein Holz; Figur 1 vier, Figur 2 sieben Hölzer. |
| 090 verschachtelte Verneinung | „Bei wie vielen … fehlt im Zahlwort das Wort tausend? Dabei zählt auch tausend als Teil eines Wortes …“ |
| 110, 113 lange Sätze | in kurze Sätze geteilt; Wörter der Karte („Paare zum Abziehen“, die sechs Paare ausgeschrieben in 113). |
| 031 x²-Glieder | Text sagt: x² ist eine eigene Sorte, x²-Glieder sind nur zueinander gleichartig. Lösung unverändert (2 und 3). |

## Wortschatz-Abgleich aller 50 Aufgaben gegen die Erklärungen der Lernkarten
Alle Texte, Möglichkeiten, Hinweise, Lösungswege und Rückmeldungen durchgesehen. Zusätzlich ersetzt:
| ersetzt | durch | Aufgaben |
|---|---|---|
| gleichwertig, Gleichwertigkeit | äquivalent, Äquivalenz | 039–043 |
| Millionen-/Tausender-/Einerklasse, Klasse, Klassenwort | Millionen-/Tausender-/Einergruppe, Dreiergruppe, Gruppenwort | 090–094 |
| gleichmäßige Skala, Marke, Maßstab, Teilstrich | gleich große Abschnitte, eingetragene Zahl/Eintrag, Wert von 1 cm, Strich | 095, 097, 098 |
| regelgerecht | nach den Regeln richtig/falsch geschrieben | 111 |
| Subtraktionsregel, Abziehen-Regeln | Paare zum Abziehen | 110, 113 |
| im Zehnersystem | als gewöhnliche Zahl | 115, 116, 117, 119 |
| Achterstelle | Stelle mit dem Wert 8 | 116 |
| Platzhalter | hält Stellen frei | 088 |
| Produkt, Faktor, Zehnerzahl | Malaufgabe, Zahl, „endet auf 0“ | 108 |
| Plusklammer | Plus vor der Klammer | 035 |
| Zahlglied, konstanter Teil, Faktor vor x, Hochzahl | Glied ohne x, Zahl vor x, Buchstabenteil | 029, 030, 041, 042 |
| „durch 3 teilbar“ | „3, 6 oder 9 Stellen“ | 093 |
| Gegenbeispiel (in natuerlich) | Beispiel / „aus der Aufgabe“ | 096, 112 |

Geprüft und belassen (Wörter der Karte oder Alltagswörter): Stellenwerttafel, Spalte, Stelle, Ziffer (stellenwert); Dreiergruppe, Gruppenwort (ziffern); Zahlenstrahl, Abschnitt, Strich (strahl); Rundungsstelle, aufrunden, abrunden (runden); römische Zeichen, Paar zum Abziehen (römisch); Zweiersystem, Zweierzahl, Stellenwerte (dual); Term, Glied, gleichartige Glieder, Buchstabenteil, Vorzeichen, Minusklammer, äquivalent, Gegenbeispiel (terme). „Zeile“ steht nur für Zeilen einer Rechnung eines Kindes.

Prüfläufe: bauen.py ok, gegenrechnung.py 0 Abweichungen, vtest_pruefen --runde 2 ohne Fehler, pruefen-aufgabentexte.py vtest-2 OK.
