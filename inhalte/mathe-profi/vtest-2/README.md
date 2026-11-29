# Verstehen in Tests, Stufe 1, Runde 2 (VT2-001 bis VT2-119)

Nicht eingespielt. 19 Lernziele. **Welle 1, Runde 2 (Entscheidung des Nutzers):** zahlen.natuerlich und terme.umformen haben je Lernziel genau 5 Aufgaben (1 Test, 2 Korrektur, 2 Sicherung), Kennungen VT2-029 … 043 und VT2-085 … 119 (VT2-044 … 049 und 120 … 133 sind frei). Die übrigen drei Einheiten haben weiter 7 je Lernziel: 1 Test (`ersetzt_test: true`), 3 Korrektur, 3 Sicherung. Zuordnung alt → neu, abgearbeitete Befunde und die Tabelle je Lernziel: `korrektur-nach-vorpruefung-w1.md`, danach gezielte Ersätze nach der zweiten Vorprüfung: `korrektur-nach-vorpruefung-w1-2.md`; gestrichene, brauchbare Aufgaben: `vorrat-folgerunde/`. Auswahl und Gründe stehen in `auswahl.md`. Die Überarbeitung nach der Vorprüfung (Zweig `vorpruefer-vt2`) steht Kennung für Kennung in `korrektur-nach-vorpruefung.md` `korrektur-nach-vorpruefung-2.md` und `korrektur-nach-vorpruefung-3.md`; der Handvergleich mit dem Bestand steht in `bestandsvergleich.md`.

## Übersicht

| Einheit | Lernziele | Aufgaben | Lehrplan |
|---|---|---|---|
| finanzen.zinsen | rollen, jahreszinsen_komma, kapital, zeitanteil | 28 | M6 3 (Zinsen) |
| terme.umformen | zusammenfassen, minusklammer, aequivalenz | 15 | M7 1 (Terme) |
| terme.umformen_teil2 | ausklammern, binomisch | 14 | M7 1 (Terme) |
| geometrie.kreis | umkehrung, lage, umkreis_inkreis | 21 | M7 5 (Kreis) |
| zahlen.natuerlich | stellenwert, ziffern_zu_zahlwort, strahl_eintragen, runden_regel, runden_sinnvoll, roemisch_schreiben, dualsystem | 35 | M5 1 (Natürliche Zahlen) |
| Summe | 19 | 113 | |

Nummerierung nach der Themenliste im Repo (Gymnasium).

## Verteilung (Stand nach der Überarbeitung)

Stand Welle 1, Runde 2 (113 Aufgaben): Pool test 19, korrektur 47, sicherung 47; Stufe 2: 71, Stufe 3: 42, alle 19 Tests Stufe 3; Antwortform luecken 39, auswahl 44, zahl 30 (Test-Pool: luecken 10, zahl 8, auswahl 1); Plätze der richtigen Möglichkeit A–D 11/13/10/10; richtige strikt am längsten in 9 von 44; Länge richtig/falsch 1,06; denn/weil 80/77 %, Absolutwörter 39/39 %, Nebensatz-Marker 8/11 %; Sammel-Möglichkeiten 7, davon 5 richtig; Fehler-Detektive 11 (Zeile 1: 3, Zeile 2: 4, Zeile 3: 4). Die Angaben darunter beschreiben den Stand vor Welle 1, Runde 2.

- Pool: test 19, korrektur 57, sicherung 57.
- Stufe: 2 hat 81, 3 hat 52. Alle 19 Tests sind Stufe 3.
- Antwortform gesamt: luecken 54, auswahl 41, zahl 38. Im Test-Pool: luecken 10, zahl 7, auswahl 2.
- Platz der richtigen Möglichkeit bei den 41 Auswahlaufgaben: A 8, B 12, C 10, D 11. Richtige strikt am längsten in 7 von 41; mittleres Längenverhältnis richtig/falsch 1,04; mindestens 25 % länger als die längste falsche nur in 1 (059).
- Muster: denn/weil falsch/richtig 59/59 %; Absolutwörter 33/32 %; Nebensatz-Marker (Semikolon, „aber“, „, nicht“) 11/2 %; Sammel-Möglichkeiten nach dem Anfangswort (Beide, Alle, Keine, Gleich) 5, davon 2 richtig (115, 129). Zählt man „Weder …“ und Ähnliches mit, nennt die Vorprüfung 7, davon 3 richtig (110, 115, 129).
- Fehler-Detektive: 18; Fehlerzeile 1 dreimal (018, 052, 081), Zeile 2 siebenmal, Zeile 3 siebenmal, Zeile 4 einmal (120). Tests: 008 Zeile 3, 036 Zeile 2, 057 Zeile 2, 120 Zeile 4.
- Typ: transfer 36, begruenden 33, fehler 18, darstellung 15, rueckwaerts 13, parameter 9, umkehr 7, pruefung 2.
- Form: ohne 89, anwenden 20, fehler_detektiv 18, umkehren 2, bruecke 2, verfahren_waehlen 1, zwei_wege 1.

## Denkfiguren

Jede Aufgabe trägt das Feld `idee` (Liste in `ideen.py`). Je Lernziel gibt es mindestens fünf verschiedene, keine öfter als zweimal; das prüft `bauen.py` fest (in den 5er-Sätzen sind alle fünf verschieden). Umkehr- und Rückwärtsaufgaben zählen als eine Idee. Der Vorprüfer hatte bei umkehrung und jahreszinsen_komma nur 2–3 echte Denkfiguren gesehen; beide Lernziele wurden neu aufgebaut:
- umkehrung: Länge MC aus rechtem Winkel (064), Koordinate (065), Umkreisradius und Hypotenuse (066), Fehlersuche Radius/Durchmesser (067), Ortslinie aller Punkte mit rechtem Winkel (068), Hypotenuse als Durchmesser des Umkreises (069), Winkel in den gleichschenkligen Teildreiecken (070).
- jahreszinsen_komma: Fehlersuche Faktor (008), Zehnerpotenzen (009), Zinssatz als Faktor (010), Ergebnis mit Begründung (011), Zinssatz aus dem Zinsbetrag (012), Kapital und Zinssatz verrechnen (013), Zinssatz zerlegen (014).

## Feste Prüfungen

- `python3 -I inhalte/mathe-profi/vtest-2/bauen.py` baut die JSON-Dateien und bricht mit Fehler ab, wenn: die richtige Möglichkeit in mehr als 35 % der Auswahlaufgaben die eindeutig längste ist, ein Platz A bis D unter 16 % oder über 34 % liegt, mehr als die Hälfte aller Aufgaben Auswahl ist, mehr als 7 Test-Aufgaben Auswahl sind, ein Lernziel weniger als 5 verschiedene Ideen oder eine Idee öfter als zweimal hat, die richtige Möglichkeit als einzige mit oder ohne denn/weil gebaut ist, die Lücke bei denn/weil oder Absolutwörtern über 12 Punkte liegt, Sammel-Möglichkeiten (ab 5) unter 25 % richtig sind die mittlere Länge richtig/falsch außerhalb 0,90 bis 1,15 liegt, eine Lücke kein Fehlbild hat, die Fehlerzeilen der Fehler-Detektive ungünstig verteilt sind (mindestens zwei Aufgaben mit Zeile 1, keine Zeile über 45 %, in den Tests mindestens drei verschiedene Zeilen), die richtige Möglichkeit in mehr als 15 % der Auswahlaufgaben mindestens 25 % länger als die längste falsche ist oder die Nebensatz-Marker (Semikolon, „aber“, „, nicht“, „, auch“) zwischen richtigen und falschen um mehr als 12 Punkte abweichen.
- `python3 -I tools/vtest_pruefen.py --runde 2`: Seit Welle 1, Runde 2 meldet das Werkzeug für die zehn Lernziele von zahlen.natuerlich und terme.umformen erwartungsgemäß „2 sicherung-Aufgaben, Soll 3“ (5er-Regel des Nutzers; `auswahl.json` verlangt noch 3); sonst keine Fehler. Zwei Hinweise „Text verlangt Runden, Feld runden fehlt“ (VT2-100, 101, vorher 106, 108). Falscher Alarm: Gerundet wird nur in der Voraussetzung, die Soll-Antwort ist eine exakte ganze Zahl (Anzahl, größte Abweichung, Euro-Unterschied). Ein Feld `runden` würde die Prüfung der Fehlbilder verfälschen.
- `python3 -I inhalte/mathe-profi/vtest-2/gegenrechnung.py`: rechnet alle 113 Sollwerte auf einem anderen Weg nach (Bruchrechnung, Aufzählen, Einsetzen, Zeichenketten), prüft zusätzlich, dass jede Aufgabe abgedeckt ist und keine zwei Aufgaben im selben Pool und Lernziel dieselbe Sollantwort haben. Ausgabe: „0 Abweichungen“.
- `sonderfaelle.md`: zu jeder Aufgabe ein Satz zum geprüften Sonderfall.

## Lehrplan und Zweifel

1. **Umkehrung des Satzes des Thales und Lage Gerade/Kreis (VT2-064 bis 077):** Laut `inhalte/themen/geometrie.kreis.json` (Merke und Abschnitte „Satz des Thales“, „Tangenten“) und Themenliste (Lernbereich M7 5, Zeile „Satz des Thales und seine Umkehrung beweisen und anwenden“) gehören beide Teile zur Einheit. Der Vorprüfer hat den Originaltext des Lehrplans nicht abrufen können und ist nur zu etwa 75 % sicher; ich habe ihn ebenfalls nicht abgerufen. Passante/Tangente/Sekante stehen in der Merke der Einheit, im Gymnasium-Zitat der Themenliste aber nur „Tangente von einem äußeren Punkt konstruieren“. **Offen, die Gegenprüfung entscheidet.** Die Aufgaben benutzen weder Pythagoras noch Wurzeln.
2. **Sammel-Möglichkeiten:** nach dem Anfangswort 5, davon 2 richtig (115, 129); die Vorprüfung zählt 7 mit „Weder …“, davon 3 richtig (110, 115, 129). Die Verteilung wird fest geprüft.
3. **Auswahlzahl:** 41 von 133 (31 %). Wo eine Zahl- oder Lückenaufgabe dieselbe Einsicht prüft, wurde sie bevorzugt. Die App mischt die Optionen im Test nach Auskunft des Koordinators nicht; die Positionen sind deshalb im Bauskript fest gesetzt, nicht erst beim Anzeigen.
4. **Handvergleich mit dem Bestand:** je Lernziel alle sieben Aufgaben gegen Übung, Test und `rollend-*` gelesen, Ergebnis in `bestandsvergleich.md`; dabei wurden weitere Doppelungen ersetzt. Eine Restunsicherheit bleibt bei den dort genannten nahen, aber im Fragefokus verschiedenen Aufgaben.
5. **Schema-nahe Aufgaben:** höchstens zwei je Lernziel nach meiner Einschätzung; die Einschätzung ist nicht unabhängig. Nach der dritten Vorprüfung höchstens zwei je Lernziel: zeitanteil 023, 026; minusklammer 037, 040 (042 Grenzfall); aequivalenz 043, 045; ausklammern 053, 056; runden_sinnvoll 113, 114. Weiter zu prüfen: VT2-006, 010, 032, 056, 060, 061, 087/090, 093, 104.
6. **Gleiche Lückenwerte:** VT2-023 hat absichtlich zwei gleiche Lückenwerte (50/50), weil genau das die Einsicht ist; VT2-013 hat die Werte 36 und 39; VT2-046 hat ebenfalls zwei gleiche Werte beim Zahlenrätsel (3 und 3), weil der Wert unabhängig von der gedachten Zahl ist. Das Prüfwerkzeug nimmt es an.
7. **Zahlen ohne Zinseszins:** Alle Zinsaufgaben bleiben innerhalb eines Jahres (VT2-025 jetzt 3, 8, 9 Monate).
8. **Lehrplan (offen, nichts geraten):** (a) Lage Gerade/Kreis (VT2-071 bis 077): Der Vorprüfer fand die Wörter Passante und Sekante nicht im Text der Jahrgangsstufe 7 und kann nicht bestätigen, dass die Lage Gerade/Kreis dort steht (etwa 50 %, Jahrgangsstufe 8 nicht abrufbar). (b) Umkreis und Inkreis (VT2-078 bis 084): im Lernbereich nur als Beispielliste, die Lage des Umkreismittelpunkts nicht im Wortlaut (etwa 65 %). (c) Die Umkehrung des Satzes des Thales (VT2-064 bis 070) steht im Lehrplan (etwa 90 %). Der alte Zweifel zu VT2-005 (vermehrter Grundwert) entfällt, weil die Aufgabe ersetzt ist. Die Gegenprüfung soll (a) und (b) mit Schulbuch oder Schule klären.
9. **Überschneidung VT2-079/081 behoben:** 079 zählt Dreiecke nach der Lage des Umkreismittelpunkts, 081 (jetzt sicherung) sucht den Fehler in der Umkreiskonstruktion.
10. **Eigene Zahlen und Texte:** nichts aus Schulbüchern oder Prüfungen. Namen sind neutral (Mia, Ben, Jonas, Frau Berger, Familie Koch).

## Was die Gegenprüfer ansehen sollten

- Die Aufgaben der geometrie.kreis (VT2-064 bis 084): Lehrplan, Fehlbild-Texte, Lage der Punkte in 068.
- Die ersetzten Test-Aufgaben: VT2-001, 008, 015, 022, 029, 043, 050, 071, 078, 085, 092, 099, 106, 120, 127 (Schwierigkeit, Eindeutigkeit).
- Die Lücken-Aufgaben mit Zeilenfehlern (VT2-081, 120) und die Aufgaben mit zwei gleichen Lückenwerten (023, 046).
- Doppelungen mit `rollend-*` und `themen`, die das Werkzeug nicht erkennt.

## Welle 1, Runde 2: Bauweise

- `th_umformen.py` setzt am Ende Kennungs- und Auswahl-Zähler auf den alten Stand (VT2-049, zwei gemischte Auswahlaufgaben), damit terme.umformen_teil2 und geometrie.kreis ihre Kennungen behalten.
- `kern.EINGEFROREN`: finanzen.zinsen, terme.umformen_teil2 und geometrie.kreis werden nicht neu geschrieben, sondern von der Platte gelesen. Grund: Schon der Stand `88ec767c` ließ sich nicht genau nachbauen (unter Python 3.13 ändert sich die Reihenfolge der Möglichkeiten bei VT2-010, 017, 054, 069). `kern._einfrieren` prüft, dass sich der Neubau nur in dieser Reihenfolge unterscheidet; die festen Prüfungen laufen damit über genau die Dateien im Repo.
- `bauen.py`: Fehlerzeilen der Auswahl-Detektive jetzt `VT2-030` und `VT2-092` (vorher 032, 094).
- `gegenrechnung.py`: neuer Abschnitt für VT2-029 … 043 und 085 … 119 mit eigenem Rechenweg (Aufzählen, echte Zahlwörter, Rekursion); die alten Zeilen dieser Kennungen sind entfernt.
- `bauen.py` prüft seit der zweiten Vorprüfung W1 auch, dass „nicht entscheidbar / nichts Sicheres“ nicht systematisch falsch ist (ab 4 Vorkommen mindestens 2 Aufgaben und 20 % richtig).

## Maßstab für Verstehens-Aufgaben (gilt ab Urteil 1232, Entscheidung des Nutzers)

- Bewertet wird nur eine Zahl, Lücken oder eine Auswahl. Dass man die Antwort zur Not auch mit einem selbst gewählten Beispiel, durch Einsetzen oder Probieren finden kann, macht eine Aufgabe noch nicht zu einer Routine. Es kommt darauf an, dass der naheliegende, schnelle Weg über die Einsicht führt und kein eingeübtes Verfahren abgefragt wird.
- Als Schema zählt: ein eingeübtes Rechenverfahren anwenden (ausrechnen, umformen, runden, umrechnen, in eine Formel einsetzen); eine Routine-Rechenaufgabe aus dem Bestand mit neuen Zahlen nachbauen; ein Text, der das Vorgehen selbst vorschreibt; eine Auswahl aus ausgerechneten Werten, bei der Ausrechnen der direkte Weg ist. Je Lernziel höchstens eine solche Aufgabe unter den fünf, nie der Test.
- Gleichartige Aufgaben, die dem Verständnis dienen, dürfen mehrfach vorkommen, auch gegenüber dem Übungsbestand und innerhalb eines Lernziels, solange nicht Zahlen und Frage zugleich übereinstimmen.
- Weiter Pflicht: eindeutige Aufgabe mit allen Voraussetzungen und einer möglichen Ausgangslage; genau eine richtige Möglichkeit, die ganz wahr ist; kein Ablenker, der mit dem richtigen Urteil beginnt, ein richtiges Teilurteil enthält, sich auf ein wahres Einzelbeispiel stützt oder mit einem anderen Ablenker austauschbar ist; der Test ist die anspruchsvollste Aufgabe und trifft den Kern des Lernziels; die Antwort steht nicht im Text; jede Lücke hat ein passendes Fehlbild; ein gutes Kind der Klassenstufe löst die Aufgabe in 2 bis 4 Minuten.
- Möglichst verschiedene Denkleistungen je Lernziel (Soll, kein Grund zum Ersetzen).
