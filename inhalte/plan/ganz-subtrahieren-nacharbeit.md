# Ganze Zahlen subtrahieren: Nacharbeit „Abziehen einer negativen Zahl“ (Vorschlag)

Stand 15.12.2026, Zweig `helfer-ganz-subtrahieren` (von `helfer-ee1-nacharbeit`, Kopf 193c95e4). **Vorschlag, nichts eingespielt, keine Datenbank angefasst, keine App-Datei, keine Versionsnummer.** Erzeuger: `tools/ganz_subtrahieren.py`, Wortlaute und Aufgaben: `inhalte/generatoren/_ganz_subtrahieren_neu.py`, Test: `tools/tests/ganz_subtrahieren_test.py`.

## 1. Anlass

Eine Papierprobe zur Etappe „Ganze Zahlen subtrahieren“ (Thema `zahlen.ganz`, Lernziel `subtrahieren`, Einheit 39, Etappe Nr. 7; Themen-Datei `inhalte/themen/zahlen.ganz.json`) zeigte: Das Abziehen einer negativen Zahl, also „− (−…)“, wird auf der Karte nicht tragfähig vermittelt und in den Aufgaben zu wenig geprüft. Beobachtete Fehlbilder (allgemein): die Aufgabe wird ausgelassen; bei negativem Start werden die Beträge addiert und ein Vorzeichen davorgesetzt; in Lücken-Aufgaben werden Vorzeichen falsch gesetzt; in verschachtelten Klammern werden alle Zahlen addiert.

**Ist-Zustand der Karte:** Die Themen-Datei entspricht Wort für Wort dem Ist-Zustand, den der Projektleiter aus der Datenbank genannt hat (Einstieg, Regel, vier Schritte, Fehlerhinweis, drei Wörter; bei `woerter` ist der alte Wert der Datenbank noch nicht per md5 belegt: der Projektleiter muss die erweiterte Bindungs-Abfrage neu ausführen). Die Datenbank selbst wurde NICHT gelesen; die Bindung (Abschnitt 6) prüft das beim Einspielen über md5.

**Befund Aufgaben (Themen-Datei vor dieser Arbeit; je Pool Zahl der Aufgaben / davon mit „− (−“ im Fragetext, in der Schablone oder in den Optionen):** subtrahieren: Übungen 30/14, Test 1/0, Korrektur 3/2, Sicherung 6/1, Bonus 2/0. umkehraufgabe: Übungen 30/2, Test 1/1, Korrektur 3/1, Sicherung 6/4. ketten: Übungen 31/5. Die Zahlen des Projektleiters aus der Datenbank (subtrahieren: Übungen 28/13, Test 2/0, Korrektur 5/3, Sicherung 8/1) weichen in der Gesamtzahl ab (Themen-Datei: Test 1, Korrektur 3, Sicherung 6); Ursache nicht geklärt (nicht freigegebene oder gesperrte Aufgaben, andere Pools durch spätere Einspielungen, Zählweise). Gemeinsamer Befund: Beim Test fehlt der Rechenschritt „minus eine negative Zahl“ ganz, und kaum eine Aufgabe hat einen negativen Start.

## 2. Karte, Feld für Feld (Etappe `subtrahieren`)

Geändert werden fünf Felder: `einstieg`, `regel`, `schritte`, `fehler`, `woerter`. Unverändert: `titel`, `bild`, `fehler_bild`. **`woerter`:** Die ersten beiden Einträge (subtrahieren; 5 − (−3)) bleiben wortgleich, der Eintrag „erlassen“ ändert sich (siehe unten). Das Wort „erlassen“ bleibt in der Liste: Die Karte „ketten“ (spätere Karte desselben Themas, wird NICHT geändert) benutzt „Schulden erlassen“ im Einstieg und setzt das Wort aus dieser Karte voraus. Die neue Schritt 4 benutzt es („Gebühr erlassen“), und die Wörterliste erklärt es ohne das Schulden-Bild.

Regeln eingehalten (inhalte/README.md, „Vorgabe seit 16.11.“; geprüft vom Test und von `tools/inhalt_pruefen.py`, keine neue Warnung): Einstieg ≤ 35 Wörter und 2–3 Sätze; Schritte 2–5, je ≤ 15 Wörter; Fehler ≤ 30 Wörter; Regel ≤ 25 Wörter, erster Satz ≤ 12 Wörter; Sätze ≤ 15 Wörter; höchstens 2 Lücken ⟦…⟧ je Feld; jeder Schritt hat ein Bild; kein Fachwort ohne Erklärung; „Minus mal Minus“ kommt nicht vor.

### einstieg
- **Alt:** Du hast 3 € und kaufst etwas für 8 €. Danach fehlen dir 5 €. Abziehen heißt ⟦subtrahieren⟧ – auch negative Zahlen kann man abziehen.
- **Neu:** Du hast 5 € und gibst 2 € aus: 5 − 2 = 3. Abziehen heißt ⟦subtrahieren⟧. Aber was ergibt 5 − (−2)?

### regel
- **Alt:** Minus eine Zahl heißt: plus die ⟦Gegenzahl⟧. 3 − 8 = 3 + (−8) und 5 − (−3) = 5 + 3.
- **Neu:** Minus eine Zahl heißt: plus die ⟦Gegenzahl⟧. Aus − (−3) wird + 3. Erst umschreiben, dann rechnen: 5 − (−3) = 5 + 3.

### schritte (alt: 4 Schritte, neu: 5 Schritte)
Alt:
1. 3 − 8: Starte bei 3 und gehe 8 Schritte nach links. [Bild Zahlenstrahl: Punkt 3 (Start); Bogen 3 nach −5 (−8)]
2. Du landest bei ⟦−5⟧. Dir fehlen 5 €. [Bild Zahlenstrahl: Punkt 3 (Start); Punkt −5 (Ziel)]
3. 5 − (−3): Werden dir 3 € Schulden erlassen, hast du 3 € mehr. [Bild Zahlenstrahl: Punkt 5 (Start); Bogen 5 nach 8 (+3)]
4. Minus minus 3 wird plus 3: 5 + 3 = ⟦8⟧. [Bild Zahlenstrahl: Punkt 5 (Start); Punkt 8 (Ziel)]

Neu:
1. 3 − 8: Von 3 gehst du 8 Schritte nach links, zu ⟦−5⟧. [Bild Zahlenstrahl: Punkt 3 (Start); Punkt −5 (Ziel); Bogen 3 nach −5 (−8)]
2. Beobachte: Wird die abgezogene Zahl um 1 kleiner, wird das Ergebnis um 1 größer. [Bild: Tabelle Rechnung | 5 − 2 | 5 − 1 | 5 − 0 | 5 − (−1) | 5 − (−2) / Ergebnis | 3 | 4 | 5 | 6 | 7]
3. Also gilt 5 − (−2) = 5 + 2 = ⟦7⟧: Minus minus wird plus. [Bild Zahlenstrahl: Punkt 5 (Start); Punkt 7 (Ziel); Bogen 5 nach 7 (+2)]
4. Nach 3 € Abo-Gebühr bleiben 5 €. Gebühr erlassen: 5 − (−3) = ⟦8 €⟧. [Bild Zahlenstrahl: Punkt 5 (Start); Punkt 8 (Ziel); Bogen 5 nach 8 (+3)]
5. −4 − (−6): Erst umschreiben zu −4 + 6, dann rechnen. Ergebnis: ⟦2⟧. [Bild Zahlenstrahl: Punkt −4 (Start); Punkt 2 (Ziel); Bogen −4 nach 2 (+6)]

Die Musterreihe (Schritt 2) wird als Tabelle gezeigt, weil sie in einen Satz von 15 Wörtern nicht passt. Das Schritt-Bild vom Typ „tabelle“ ersetzt das Kartenbild nur für diesen Schritt; in den Schritten 3 bis 5 gilt wieder der Zahlenstrahl. **Nicht geprüft:** Wie die App eine Tabelle als Schritt-Bild zwischen Zahlenstrahl-Schritten darstellt (nur der Checker `tools/inhalt_pruefen.py` kennt den Typ als gültig).

### fehler
- **Alt:** 5 − (−3) = 2 ist falsch. Abgezogen werden 3 € Schulden, nicht 3 €. Weniger Schulden heißt mehr Geld.
- **Neu:** 5 − (−3) = 2 ist falsch: Die Gebühr fällt weg. Du hast 3 € mehr. Aus −18 − (−21) wird −18 + 21 = 3.

`fehler_bild` (Pfeil von 5 in die falsche Richtung bis 2) bleibt; es zeigt den Fehler 5 − (−3) = 2. Der zweite Fall (−18 − (−21)) erscheint nur noch als Rechenweg (−18 + 21 = 3, nicht −39); die Auflage des Prüfers war „Rechnung nennen, wenn die Wortgrenze es erlaubt“: 26 Wörter, Satz 3 hat 10 Wörter.

### woerter
- **Alt:** [subtrahieren: minus rechnen, abziehen] [5 − (−3): gelesen „fünf minus minus drei“: Die −3 wird abgezogen] [erlassen: Schulden streichen: Du musst sie nicht mehr zurückzahlen]
- **Neu:** [subtrahieren: minus rechnen, abziehen] [5 − (−3): gelesen „fünf minus minus drei“: Die −3 wird abgezogen] [erlassen: Du musst einen Betrag nicht mehr bezahlen.]

Jedes Wort der Liste kommt im Einstieg oder in den Schritten vor (Test). Der alte Wert von `woerter` in der Datenbank ist von der Themen-Datei übernommen, nicht gelesen: md5 `152aae37ff88936f56fc017a2870a45c` ist berechnet, nicht aus der Datenbank bestätigt.

Fachlich: 5 − 2 … 5 − (−2) = 3, 4, 5, 6, 7; 3 − 8 = −5; 5 − (−3) = 8; −4 − (−6) = −4 + 6 = 2; −18 − (−21) = −18 + 21 = 3 (nicht −39). Alles im Test nachgerechnet.

## 3. Neue Aufgaben (19: 3 Test, 16 Übungen)

Alle Lösungen und Fehlbild-Antworten werden aus dem Rechenausdruck `c` berechnet (Ganzzahlen) und im Test von einem zweiten, unabhängigen Rechner (Brüche über `ast`) nachgerechnet: 19 Aufgaben, 46 Fehlbilder, 0 Abweichungen. Auswahl-Aufgaben: genau eine Option erfüllt die Behauptung (je Aufgabe nachgerechnet). Typen und Stufen nach inhalte/README.md („Stufe folgt aus dem Typ“). Fehlbild-Texte sind Prüfaufträge oder Möglichkeiten („Prüfe …“, „Kann es sein, dass …“), nie gesicherte Diagnosen. Fehlfall-Namen: `nicht_gedreht` = Vorzeichen des zweiten Minus nicht gedreht (− (−b) als − b gerechnet), `betraege_addiert` = Beträge addiert (bei negativem Start mit verlorenem Vorzeichen).

Alle Fehlbilder maschinenlesbar: `inhalte/plan/ganz-subtrahieren-fehlbilder.json` (Format wie `h3-luecken-t1-fehlbilder.json`, `platz` leer, bis die Datenbank gelesen ist).

### 3a. Etappe `subtrahieren`: 10 Aufgaben (2 Test, 8 Übungen)
- **Berechne (−15) − (−23).**
  Pool test, Stufe 2, Typ –, Antwortform zahl, Lösung **8**, c `(-15) - (-23)`
  Lösungsweg: Gegenzahl addieren: (−15) − (−23) = (−15) + 23. Verschiedene Vorzeichen: Beträge subtrahieren, 23 − 15 = 8. Der größere Betrag (23) ist positiv, also 8.
  Fehlbilder:
   - Antwort −38 (Rechnung -15-23): [nicht_gedreht] Prüfe das zweite Minus: Aus − (−23) wird + 23. Schreibe um in (−15) + 23 und rechne dann.
   - Antwort 38 (Rechnung 15+23): [betraege_addiert] Kann es sein, dass du die Beträge 15 und 23 addiert hast? Das gilt nur bei gleichen Vorzeichen. Schreibe erst um in (−15) + 23: Die Vorzeichen sind verschieden.
- **Berechne 38 − (−17).**
  Pool test, Stufe 2, Typ –, Antwortform zahl, Lösung **55**, c `38 - (-17)`
  Lösungsweg: Gegenzahl addieren: 38 − (−17) = 38 + 17. Gleiche Vorzeichen: Beträge addieren, 38 + 17 = 55.
  Fehlbilder:
   - Antwort 21 (Rechnung 38-17): [nicht_gedreht] Prüfe das zweite Minus: Aus − (−17) wird + 17. Schreibe um in 38 + 17 und rechne dann.
   - Antwort −21 (Rechnung 17-38): [vertauscht] Kann es sein, dass du die kleinere von der größeren Zahl abgezogen hast? Es wird die −17 von der 38 abgezogen, nicht umgekehrt.
- **Berechne (−9) − (−14).**
  Pool uebung, Stufe 1, Typ direkt, Antwortform zahl, Lösung **5**, c `(-9) - (-14)`
  Lösungsweg: Gegenzahl addieren: (−9) − (−14) = (−9) + 14. Verschiedene Vorzeichen: Beträge subtrahieren, 14 − 9 = 5. Der größere Betrag (14) ist positiv, also 5.
  Tipp: Schreibe zuerst um: Aus − (−14) wird + 14. Dann gelten die Regeln fürs Addieren.
  Fehlbilder:
   - Antwort −23 (Rechnung -9-14): [nicht_gedreht] Prüfe das zweite Minus: Aus − (−14) wird + 14. Schreibe um in (−9) + 14 und rechne dann.
   - Antwort 23 (Rechnung 9+14): [betraege_addiert] Kann es sein, dass du die Beträge 9 und 14 addiert hast? Das gilt nur bei gleichen Vorzeichen. Schreibe erst um in (−9) + 14: Die Vorzeichen sind verschieden.
   - Antwort −5 (Rechnung -(14-9)): [vorzeichen_falsch] Prüfe das Vorzeichen des Ergebnisses: Der größere Betrag 14 gehört zur positiven Zahl +14, nicht zur negativen.
- **Welche Rechnung hat dasselbe Ergebnis wie (−25) − (−6)?**
  Pool uebung, Stufe 1, Typ erkennen, Antwortform auswahl, Lösung **Option 1** („(−25) + 6“); Optionen: (−25) + 6 / (−25) − 6 / 25 + 6 / (−25) + (−6)
  Lösungsweg: Minus eine negative Zahl heißt: plus die Gegenzahl. Aus (−25) − (−6) wird (−25) + 6 = −19.
  Tipp: Was wird aus „− (−6)“, wenn du die Subtraktion als Addition schreibst?
  Fehlbilder:
   - Option 2 „(−25) − 6“: [nicht_gedreht] Prüfe das zweite Minus: Bei − (−6) wird aus den zwei Minuszeichen ein Plus. Hier ist es ein Minus geblieben.
   - Option 3 „25 + 6“: [betraege_addiert] Kann es sein, dass du nur die Beträge 25 und 6 addiert hast? Die −25 bleibt negativ.
   - Option 4 „(−25) + (−6)“: [falsch_umgekehrt] Prüfe die zweite Zahl: Bei − (−6) wird die −6 abgezogen, also kommt + 6 dazu, nicht + (−6).
- **Auf einem Konto stehen −40 €. Die Bank nimmt eine Abbuchung von 25 € zurück. Wie viel Euro zeigt das Konto danach?**
  Pool uebung, Stufe 2, Typ einkleidung, Antwortform zahl, Lösung **−15**, c `(-40) - (-25)`
  Lösungsweg: Die Abbuchung ist −25 €. Sie wird zurückgenommen, also abgezogen: (−40) − (−25) = (−40) + 25 = −15.
  Tipp: Eine Abbuchung ist eine negative Zahl. Zurücknehmen heißt: diese Zahl abziehen.
  Fehlbilder:
   - Antwort −65 (Rechnung -40-25): [nicht_gedreht] Kann es sein, dass du noch einmal 25 € abgezogen hast? Die Abbuchung wird zurückgenommen, das Konto wird besser, nicht schlechter.
   - Antwort 65 (Rechnung 40+25): [betraege_addiert] Prüfe das Vorzeichen: Das Konto steht im Minus und bleibt es, denn die Rückbuchung von 25 € gleicht nicht die ganzen 40 € aus.
   - Antwort 15 (Rechnung 40-25): [minus_vergessen] Kann es sein, dass du das Minus des Ergebnisses vergessen hast? Es fehlen weiterhin Euro auf dem Konto.
- **Berechne (−12) − (−30) − 25.**
  Pool uebung, Stufe 2, Typ mehrschritt, Antwortform zahl, Lösung **−7**, c `(-12) - (-30) - 25`
  Lösungsweg: Erst umschreiben: (−12) − (−30) − 25 = (−12) + 30 − 25. Dann von links: (−12) + 30 = 18 und 18 − 25 = −7.
  Tipp: Schreibe zuerst um: Aus − (−30) wird + 30. Rechne dann von links nach rechts.
  Fehlbilder:
   - Antwort −67 (Rechnung -12-30-25): [nicht_gedreht] Prüfe das zweite Minus: Aus − (−30) wird + 30. Schreibe um in (−12) + 30 und rechne dann.
   - Antwort 7 (Rechnung 25-18): [vertauscht] Kann es sein, dass du 25 − 18 gerechnet hast? Von 18 werden 25 abgezogen, das Ergebnis liegt unter null.
- **Schreibe die Subtraktion als Addition und rechne. Trage die fehlenden Zahlen in der Reihenfolge der Lücken ein.** Schablone: `(−32) − (−19) = (−32) + □ = □`
  Pool uebung, Stufe 2, Typ darstellung, Antwortform luecken, Lösung **19 ; −13**, c `19; (-32) + 19`
  Lösungsweg: Aus − (−19) wird + 19: (−32) − (−19) = (−32) + 19. Verschiedene Vorzeichen: 32 − 19 = 13, der größere Betrag gehört zu −32, also −13.
  Tipp: Die erste Lücke ist die Gegenzahl von −19.
  Fehlbilder:
   - Lücke 1: Antwort −19 (Rechnung -19): [nicht_gedreht] Prüfe das zweite Minus: Aus − (−19) wird + 19. Die Gegenzahl von −19 ist 19.
   - Lücke 2: Antwort −51 (Rechnung -32-19): [nicht_gedreht] Kann es sein, dass du −32 − 19 gerechnet hast? Aus − (−19) wird + 19: Rechne (−32) + 19.
   - Lücke 2: Antwort 51 (Rechnung 32+19): [betraege_addiert] Kann es sein, dass du die Beträge 32 und 19 addiert hast? Die Vorzeichen von −32 und +19 sind verschieden.
   - Lücke 2: Antwort 13 (Rechnung 32-19): [minus_vergessen] Prüfe das Vorzeichen: Der größere Betrag 32 gehört zur negativen Zahl −32.
- **Berechne 35 − (8 − 19).**
  Pool uebung, Stufe 3, Typ verknuepfen, Antwortform zahl, Lösung **46**, c `35 - (8 - 19)`
  Lösungsweg: Erst die Klammer: 8 − 19 = −11. Dann 35 − (−11) = 35 + 11 = 46.
  Tipp: Rechne zuerst in der Klammer. Was wird dann aus „35 − (…)“?
  Fehlbilder:
   - Antwort 24 (Rechnung 35-11): [nicht_gedreht] Prüfe das Ergebnis der Klammer: 8 − 19 ist negativ. Aus 35 − (−11) wird 35 + 11.
   - Antwort 8 (Rechnung 35-8-19): [klammer_nicht_beachtet] Kann es sein, dass du die Klammer weggelassen hast? Das Minus vor der Klammer gilt für die ganze Klammer.
- **Berechne −(15 + 36) − [−98 − (14 + 126)].**
  Pool uebung, Stufe 3, Typ pruefung, Antwortform zahl, Lösung **187**, c `-(15 + 36) - (-98 - (14 + 126))`
  Lösungsweg: Innen zuerst: 15 + 36 = 51 und 14 + 126 = 140. Dann −51 − (−98 − 140) = −51 − (−238) = −51 + 238 = 187.
  Tipp: Rechne zuerst in den runden Klammern, dann in der eckigen. Das Minus vor einer Klammer gehört zu ihrem Ergebnis.
  Fehlbilder:
   - Antwort 289 (Rechnung 15+36+98+14+126): [alle_addiert] Kann es sein, dass du alle Zahlen addiert hast? Rechne klammerweise von innen nach außen und beachte jedes Minus vor einer Klammer.
   - Antwort −289 (Rechnung -51-238): [nicht_gedreht] Prüfe das letzte Minus: Vor der eckigen Klammer steht − (−238). Daraus wird + 238.
- **Jemand rechnet −(6 − 15) − (−4) = 9 − 4 = 5. Was ist falsch?**
  Pool uebung, Stufe 3, Typ fehler, Antwortform auswahl, Lösung **Option 2** („Aus − (−4) wird + 4, richtig ist 9 + 4 = 13.“); Optionen: Nichts, 5 stimmt. / Aus − (−4) wird + 4, richtig ist 9 + 4 = 13. / Die Klammer ergibt −9, es muss −9 − (−4) = −5 heißen.
  Lösungsweg: Die Klammer ist 6 − 15 = −9, mit dem Minus davor wird daraus 9. Dann gilt: 9 − (−4) = 9 + 4 = 13. Der Fehler liegt im letzten Schritt: − (−4) ist + 4.
  Tipp: Prüfe jeden Schritt einzeln: erst die Klammer, dann das letzte Minus.
  Fehlbilder:
   - Option 1 „Nichts, 5 stimmt.“: [rechnung_stimmt] Prüfe den letzten Schritt: Was wird aus „9 − (−4)“? Rechne die Aufgabe noch einmal selbst.
   - Option 3 „Die Klammer ergibt −9, es muss −9 − (−4) = −5 heißen.“: [minus_vor_klammer_vergessen] Prüfe das Minus vor der Klammer: −(6 − 15) ist −(−9) und damit +9, nicht −9.

### 3b. Etappe `umkehraufgabe`: 9 Aufgaben (1 Test, 8 Übungen)

- **In der Rechnung fehlen zwei Vorzeichen: (? 13) − (−26) = ? 13. Welche Vorzeichen gehören an die Stellen?**
  Pool test, Stufe 2, Typ –, Antwortform auswahl, Lösung **Option 1** („erstes −, zweites +“); Optionen: erstes −, zweites + / erstes +, zweites + / erstes −, zweites − / erstes +, zweites −
  Lösungsweg: Probe: (−13) − (−26) = (−13) + 26 = 13. Mit +13 am Anfang käme 13 + 26 = 39 heraus, das ist weder 13 noch −13.
  Fehlbilder:
   - Option 2 „erstes +, zweites +“: [vorzeichen_verloren] Prüfe die Rechnung links: Mit +13 am Anfang kommt 13 − (−26) = 13 + 26 heraus. Passt das Ergebnis?
   - Option 3 „erstes −, zweites −“: [falsch_umgekehrt] Prüfe das Ergebnis rechts: Rechne die linke Seite aus. Kommt −13 oder 13 heraus?
   - Option 4 „erstes +, zweites −“: [vorzeichen_verloren] Prüfe die linke Seite: Mit +13 am Anfang wird 13 + 26 gerechnet. Das kann weder 13 noch −13 sein.
- **Löse die Gleichung x − (−9) = 4. Wie groß ist x?**
  Pool uebung, Stufe 1, Typ direkt, Antwortform zahl, Lösung **−5**, c `4 - 9`
  Lösungsweg: Aus − (−9) wird + 9, also x + 9 = 4. Umkehraufgabe von plus 9 ist minus 9: x = 4 − 9 = −5. Probe: (−5) − (−9) = 4 ✓
  Tipp: Schreibe zuerst um: Aus − (−9) wird + 9. Dann kehrst du plus mit minus um.
  Fehlbilder:
   - Antwort 13 (Rechnung 4+9): [nicht_umgekehrt] Kann es sein, dass du 4 + 9 gerechnet hast? Die Gleichung heißt x + 9 = 4, also wird 9 abgezogen.
   - Antwort −13 (Rechnung -(4+9)): [vorzeichen_falsch] Prüfe die Probe: Setze dein Ergebnis für x ein und rechne x − (−9) aus.
- **Welche Rechnung löst die Gleichung x − (−12) = 5?**
  Pool uebung, Stufe 1, Typ erkennen, Antwortform auswahl, Lösung **Option 2** („x = 5 − 12“); Optionen: x = 5 + 12 / x = 5 − 12 / x = 12 − 5 / x = −5 − 12
  Lösungsweg: Aus − (−12) wird + 12, also x + 12 = 5. Umkehraufgabe: x = 5 − 12 = −7. Probe: (−7) − (−12) = 5 ✓
  Tipp: Schreibe die Gleichung zuerst um. Aus − (−12) wird + 12.
  Fehlbilder:
   - Option 1 „x = 5 + 12“: [nicht_umgekehrt] Prüfe die Umkehrung: Aus x + 12 = 5 wird x = 5 − 12, nicht 5 + 12. Probe: Setze x ein.
   - Option 3 „x = 12 − 5“: [vertauscht] Kann es sein, dass du die Zahlen vertauscht hast? Gesucht ist x = 5 − 12.
   - Option 4 „x = −5 − 12“: [vorzeichen_falsch] Prüfe das Vorzeichen der 5: Die Zahl rechts vom Gleichheitszeichen ist +5.
- **Auf einem Konto steht nach einer Rückbuchung von 18 € der Kontostand 7 €. Die Bank hat eine Abbuchung von 18 € zurückgenommen. Wie viel Euro standen vorher auf dem Konto?**
  Pool uebung, Stufe 2, Typ einkleidung, Antwortform zahl, Lösung **−11**, c `7 - 18`
  Lösungsweg: Zurückgenommen heißt: − (−18) wurde gerechnet. Also x − (−18) = 7, das ist x + 18 = 7. Umkehraufgabe: x = 7 − 18 = −11. Probe: (−11) + 18 = 7 ✓
  Tipp: Die zurückgenommene Abbuchung ist −18. Aufgabe: x − (−18) = 7.
  Fehlbilder:
   - Antwort 25 (Rechnung 7+18): [nicht_umgekehrt] Kann es sein, dass du 7 + 18 gerechnet hast? Vorher war weniger auf dem Konto, nicht mehr.
   - Antwort 11 (Rechnung 18-7): [vertauscht] Prüfe die Probe: Mit 11 € vorher hätte die Rückbuchung von 18 € das Konto nicht auf 7 € gebracht.
- **Löse die Gleichung x − (−16) = −7 − 12. Wie groß ist x?**
  Pool uebung, Stufe 2, Typ mehrschritt, Antwortform zahl, Lösung **−35**, c `(-7 - 12) - 16`
  Lösungsweg: Rechts: −7 − 12 = −19. Links: x − (−16) = x + 16, also x + 16 = −19. Umkehraufgabe: x = −19 − 16 = −35. Probe: (−35) − (−16) = −19 ✓
  Tipp: Rechne zuerst die rechte Seite aus. Schreibe dann links um: Aus − (−16) wird + 16.
  Fehlbilder:
   - Antwort −3 (Rechnung -19+16): [nicht_umgekehrt] Kann es sein, dass du −19 + 16 gerechnet hast? Aus x + 16 = −19 wird x = −19 − 16.
   - Antwort 35 (Rechnung 19+16): [vorzeichen_falsch] Prüfe das Vorzeichen: Die rechte Seite ist −19, nicht 19.
- **Löse durch Umkehren. Trage die fehlenden Zahlen in der Reihenfolge der Lücken ein.** Schablone: `x − (−21) = −8 wird zu x = −8 − □ = □`
  Pool uebung, Stufe 2, Typ darstellung, Antwortform luecken, Lösung **21 ; −29**, c `21; -8 - 21`
  Lösungsweg: Aus − (−21) wird + 21, also x + 21 = −8. Umkehraufgabe: x = −8 − 21 = −29. Probe: (−29) − (−21) = −8 ✓
  Tipp: Die erste Lücke ist die Zahl, die in x + □ = −8 steht.
  Fehlbilder:
   - Lücke 1: Antwort −21 (Rechnung -21): [nicht_gedreht] Prüfe das zweite Minus: Aus − (−21) wird + 21. Die Zahl, die abgezogen wird, ist 21.
   - Lücke 2: Antwort 13 (Rechnung -8+21): [nicht_umgekehrt] Kann es sein, dass du −8 + 21 gerechnet hast? Aus x + 21 = −8 wird x = −8 − 21.
   - Lücke 2: Antwort 29 (Rechnung 8+21): [vorzeichen_falsch] Prüfe das Vorzeichen: Die rechte Seite ist −8, nicht 8.
- **Von einer Zahl wird −9 abgezogen, danach werden 14 addiert. Das Ergebnis ist −20. Wie heißt die Zahl?**
  Pool uebung, Stufe 3, Typ rueckwaerts, Antwortform zahl, Lösung **−43**, c `-20 - 14 - 9`
  Lösungsweg: Rückwärts: Erst − 14 (Umkehrung von + 14): −20 − 14 = −34. Dann Umkehrung von − (−9): minus 9. −34 − 9 = −43. Probe: (−43) − (−9) = −34 und −34 + 14 = −20 ✓
  Tipp: Gehe die Schritte rückwärts. Die Umkehrung von „− (−9)“ ist „− 9“.
  Fehlbilder:
   - Antwort −25 (Rechnung -20-14+9): [falsch_umgekehrt] Kann es sein, dass du bei „− (−9)“ plus 9 zurückgerechnet hast? Aus x + 9 wird beim Rückwärtsrechnen − 9.
   - Antwort 3 (Rechnung -20+14+9): [nicht_umgekehrt] Prüfe die Richtung: Rückwärts wird aus plus 14 ein minus 14.
- **Jemand löst x − (−8) = −3 so: x = −3 + 8 = 5. Was ist falsch?**
  Pool uebung, Stufe 3, Typ fehler, Antwortform auswahl, Lösung **Option 2** („Rückwärts wird aus + 8 ein − 8: x = −3 − 8 = −11.“); Optionen: Nichts, x = 5 stimmt. / Rückwärts wird aus + 8 ein − 8: x = −3 − 8 = −11. / Es muss x = 3 − 8 = −5 heißen.
  Lösungsweg: Aus − (−8) wird + 8, also x + 8 = −3. Die Umkehraufgabe von plus 8 ist minus 8: x = −3 − 8 = −11. Probe: (−11) − (−8) = −3 ✓. Mit x = 5 käme 5 + 8 = 13 heraus.
  Tipp: Mach die Probe: Setze x = 5 in die Gleichung ein.
  Fehlbilder:
   - Option 1 „Nichts, x = 5 stimmt.“: [rechnung_stimmt] Prüfe mit der Probe: Setze x = 5 ein und rechne 5 − (−8) aus. Kommt −3 heraus?
   - Option 3 „Es muss x = 3 − 8 = −5 heißen.“: [vorzeichen_falsch] Prüfe das Vorzeichen der 3: Rechts vom Gleichheitszeichen steht −3.
- **Für welche Zahl a hat die Gleichung x − (−a) = 10 die Lösung x = 3?**
  Pool uebung, Stufe 3, Typ parameter, Antwortform zahl, Lösung **7**, c `10 - 3`
  Lösungsweg: Mit x = 3 gilt 3 − (−a) = 10, also 3 + a = 10. Umkehraufgabe: a = 10 − 3 = 7. Probe: 3 − (−7) = 10 ✓
  Tipp: Setze x = 3 ein und schreibe um: Aus − (−a) wird + a.
  Fehlbilder:
   - Antwort 13 (Rechnung 10+3): [nicht_umgekehrt] Kann es sein, dass du 10 + 3 gerechnet hast? Aus 3 + a = 10 wird a = 10 − 3.
   - Antwort −7 (Rechnung 3-10): [vertauscht] Kann es sein, dass du 3 − 10 gerechnet hast? Gesucht ist die Zahl, die zu 3 addiert 10 ergibt. Probe: Setze a ein.

Anforderungen aus dem Auftrag: (a) Test subtrahieren: 2 neue, beide mit „− (−“, eine mit negativem Start (−15). (b) Übungen mit negativem Start und „− (−“: Stufe 1 (2), Stufe 2 (3), Stufe 3 (3, davon zwei mit Minus vor einer Klammer, in der wieder subtrahiert wird: 35 − (8 − 19) und −(6 − 15) − (−4), dazu eine Prüfungsaufgabe mit verschachtelten Klammern). (c) umkehraufgabe: 8 Übungen (verlangt: mindestens 6) und 1 Testaufgabe „Welche Vorzeichen fehlen?“ (eindeutig lösbar: nur −13 − (−26) = 13; mit +13 käme 39 heraus). Die Lücken-Aufgabe „x − (−21) = −8“ ist ebenfalls eindeutig (zwei Lücken, beide durch die Umkehrung festgelegt). Eine Lücken-Aufgabe der Form „(□) − (−26) = □“ ohne vorgegebene Beträge wäre NICHT eindeutig lösbar und wurde deshalb nicht gebaut.

Nicht ergänzt, aber erwägenswert: Pool `sicherung` (Nachtest-Material) hat in `subtrahieren` nur 3 von 6 Aufgaben mit „− (−“, und `korrektur` 2 von 3. Auftrag war nur test und uebung.

## 4. Generator und Themen-Datei

- `inhalte/generatoren/zahlen_ganz.py`: Karte `subtrahieren` aus `_ganz_subtrahieren_neu.KARTE` (fünf Felder), am Ende ein Aufruf `anhaengen('zahlen.ganz')` (wie `_frisch_2211.py`: nur anhängen, zweiter Lauf hängt nichts doppelt an). Der Zufallsgenerator `R` wird nicht berührt; die neuen Aufgaben sind fest berechnet, nicht gewürfelt.
- **Vorher/nachher-Vergleich** (im Test, in einer Kopie): Die 465 bisherigen Aufgaben sind nach dem Lauf Byte für Byte gleich und in gleicher Reihenfolge (Plätze bleiben); alle Karten außer `subtrahieren` unverändert; bei `subtrahieren` ändern sich genau die fünf Felder. Die Themen-Datei im Zweig hat dieselben Aufgaben wie der Generator-Lauf. (Bekannte, schon vorher bestehende Abweichung zwischen Generator und Themen-Datei: das von EE1 eingespielte Wort „Gegenzahl“ in der Karte `zahlengerade`; die Themen-Datei wurde nicht aus dem Generator neu geschrieben, sondern mit `tools/ganz_subtrahieren.py --themen` nachgezogen.)
- **Die 3 Test-Aufgaben stehen vorerst nicht in Themen-Datei und Generator** (`TEST_IN_THEMENDATEI = False`). Grund: Mit mehr als einer Test-Aufgabe je Etappe bricht `tools/vtest_pruefen.py` (Verstehens-Test, Runde 3) ab („zahlen.ganz/subtrahieren und /umkehraufgabe: mehrere Test-Aufgaben im Bestand – welche ersetzt wird, ist nicht eindeutig“), und `tools/tests/vtest6_test.py` wird rot (mit False grün, geprüft). Daten, Lösung und Fehlbilder der 3 Test-Aufgaben liegen vollständig in dieser Datei und in `ganz-subtrahieren-fehlbilder.json` (`in_themen_datei: false`).
- `einheit_abgleichen` (aus der Themen-Datei) ist **nicht** der Einspielweg für die Aufgaben (Abschnitt 6).

## 5. Auswirkung auf den Test

Gelesen in `supabase/migrations/20261218_fta_flugtest_alle_etappen.sql` (`schule.test_starten_intern`, Stand des Zweigs) und `20261212_vtest_s.sql`:
- **Blocktest (Flugtest) = ALLE freigegebenen Aufgaben des Pools `test` der Einheit**, geordnet nach `reihenfolge`; nicht „eine je Etappe“ und nicht zufällig aus einem Pool. Heute 11 Fragen (eine je Etappe). Mit den 3 neuen Test-Aufgaben: **14 Fragen** (subtrahieren 3, umkehraufgabe 2). Kinder, die den Blocktest dieser Einheit schon abgeschlossen haben, sind nicht betroffen; alle anderen bekommen die längere Fassung. Eine laufende Sitzung behält ihre Aufgaben.
- **Korrektur** nimmt je Etappe mit Status „fehler“ die erste noch nicht gestellte Aufgabe aus `test` oder `korrektur` (test zuerst). Nach dem Blocktest sind die Test-Aufgaben gestellt; es ändert sich dort nichts.
- **Nachtest** nimmt nur Aufgaben des Pools `sicherung` (`nachtest_auswahl`); unverändert.
- **Verstehens-Test (VTEST-S):** siehe Abschnitt 4: mit mehreren Test-Aufgaben je Etappe nicht eindeutig.
- `inhalt.bewertung.testaufgaben_je_lernziel` steht für die Einheit auf 1. In den gelesenen Funktionen wird der Wert nicht ausgewertet (nur bei Etappen-Verschiebungen kopiert); ob etwas anderes (App, Lehreransicht) ihn liest: **nicht geprüft**.
- **Nicht geprüft:** Wie `test_abschliessen_intern` (Funktion steht nicht im Repository) eine Etappe bewertet, wenn zwei Test-Aufgaben derselben Etappe verschieden beantwortet werden (eine falsch: Etappe „fehler“?), und ob der Blocktest-Ausgang von der Fragenzahl abhängt.

## 6. Einspielweg

### Karte (Paket nach dem Muster `tools/ee1_nacharbeit.py`)
Erzeuger `tools/ganz_subtrahieren.py`; Pakete: `ganz_subtrahieren_probe.sql`, `_einspielen.sql`, `_ruecknahme_probe.sql`, `_ruecknahme.sql` (in `tools/tests/aus/`, entstehen erst mit der Bindung). Eigenschaften wie EE1: ein do-Block je Datei, kein BEGIN/EXCEPTION, Probe und Einspielen nur in der Zeile `v_probe` verschieden (ebenso Rücknahme), Abbruch bei vergebener Transaktions-ID, Bindung an md5 der alten Feldwerte je Feld sowie an Einheit-ID und Version, Abbruch bei gemischtem Zustand, Fingerabdruck aller übrigen Tabellen und Einheiten vorher/nachher, Schreibprüfung per xmin (nur die Zeile der Einheit 39 darf geschrieben werden). Zweiter Lauf: alles schon im Zielzustand, nichts geschrieben. Größen im Nachbau (Pseudo-Bindung): Probe 11 719 B, Einspielen 11 720 B, Rücknahme-Probe 11 094 B, Rücknahme 11 095 B (Grenze 19 000).

Schritte für den Projektleiter:
1. Rein lesende Abfrage (jetzt mit fünf Zeilen in `ziele`, neu: `woerter`; der alte `woerter`-Wert in `tools/ganz_subtrahieren_bindung.json` ist vorläufig aus der Themen-Datei eingetragen und muss durch die Antwort der Datenbank ersetzt werden) `tools/tests/aus/ganz_subtrahieren_bindung_abfragen.sql` ausführen (EIN SELECT, EINE Zeile, EINE JSON-Spalte `bindung`), den Wert unverändert als `tools/ganz_subtrahieren_bindung.json` speichern.
2. `python3 -I tools/ganz_subtrahieren.py --pakete` (bricht ab, wenn die Datenbank nicht dem Ist-Zustand entspricht, wenn die Treffer nicht genau 1 sind oder die Einheit nicht 39 ist) und `--pakete --pruefen`.
3. Probe, dann Einspielen, jeweils als frische Transaktion (begin; set local statement_timeout; do-Block mit execute des Pakettextes; commit). Danach `python3 -I tools/ganz_subtrahieren.py --themen --pruefen`.
4. Die App liest die Karte zur Laufzeit aus der Datenbank (`inhalt.etappen`): kein Release, keine Versionsnummer.

md5 des jsonb-Textes (Stand der Pakete; alt = Bindung, neu = Ziel; `woerter`-alt noch nicht aus der Datenbank bestätigt):

| Feld | md5 alt | md5 neu |
|---|---|---|
| einstieg | `d37c22c7e5587758d5599bbe5ad2cb81` | `e5634585b8e3f122c3fe221fc3783e70` |
| regel | `b088188f4318a34f2bc0f8b003ae0809` | `6396022888d9d02f683f9929a61e3767` |
| schritte | `9a4984881feb6c1a9fe3c2ccc90811cf` | `39df4f0b2fbefffb81e9f510f2ebe60a` |
| fehler | `957a9f4052c9166e0b9034de8d5ab659` | `d77b86d3e37fa878638e6fe80abcc3a4` |
| woerter | `152aae37ff88936f56fc017a2870a45c` (vorläufig) | `a0109c558645654222b7d8e02a5db893` |

Test im lokalen Nachbau (`tools/tests/ganz_subtrahieren_test.py`): Probe rollt zurück; Einspielen ändert genau die 5 Felder; zweites Einspielen ändert nichts; Rücknahme stellt den Vorzustand in allen Tabellen her; 17 Abbruchfälle (abweichender Text je Feld, null, Version, zwei Treffer, kein Treffer, Transaktions-ID in allen 4 Paketen, Rücknahme im falschen Zustand, gemischter Zustand, zwei Nebenwirkungen).

### Aufgaben (noch nicht gebaut; Daten liegen vor)
Passendes vorhandenes Muster: die Lücken-Pakete auf dem Zweig `helfer-h3-luecken` (`tools/h3_luecken_t2.py`, Fehlbilder `tools/h3_nachweis/fb_t2.py`, Nachrechnen `nw_fb_t2.py`): Aufgaben UNSICHTBAR einfügen, Regel und Fehlbilder anhängen, dann in einer Transaktion freischalten. Vorschlag in Schritten:
1. **Lesen (nur SELECT):** `reihenfolge` und Zahl der Aufgaben je Etappe in Einheit 39 (höchster Platz; die neuen bekommen die folgenden Plätze, bestehende bleiben); ob die 16 Fragetexte schon vorkommen; Trigger-Fingerabdruck wie in `h3_luecken_t2.py`; Zahl der Aufgaben mit `aufgabe_vtest`-Eintrag in diesen Etappen; welche Regel (`aufgabe_regel`) die bestehenden Aufgaben der beiden Etappen tragen.
2. **Pakete AUF (unsichtbar):** 16 Übungen (und, falls entschieden, die 3 Test-Aufgaben) mit allen Feldern (Pool, Stufe, Typ `g`, Antwortform, Lösung, Tipp, Lösungsweg) als nicht freigegebene Zeilen einfügen; je Paket unter 20 KB, voraussichtlich 2 bis 3 Pakete.
3. **Paket RF:** Regel (`aufgabe_regel`) und die 46 Fehlbilder (`aufgabe_fehlbild`, Rechnung `c`, Beschreibung) an die unsichtbaren Aufgaben hängen; Plätze aus Schritt 1 in `ganz-subtrahieren-fehlbilder.json` eintragen; unabhängiges Nachrechnen mit zwei Rechnern wie `nw_fb_t2.py`.
4. **Paket ETAPPE (Freischalten):** in EINER Transaktion alle neuen Aufgaben sichtbar machen, nachdem die genaue Gesamtmenge per Hash geprüft ist; Kennzeichnung „nicht schwer“ nur dort, wo die Regel `stufe3_regel` es verlangt (die Stufe-3-Typen `fehler`, `verknuepfen`, `pruefung`, `rueckwaerts`, `parameter` zählen als schwer).
5. **Reihenfolge Karte/Aufgaben:** erst Aufgaben unsichtbar (Schritte 2 und 3), dann Karte einspielen, dann freischalten (Schritt 4): So tauchen die neuen Aufgaben nie vor der neuen Erklärung auf. Rücknahme in umgekehrter Reihenfolge.
6. Nach Freigabe der Test-Aufgaben: Blocktest hat 14 statt 11 Fragen (Abschnitt 5); VTEST-Planung für Runde 3 vorher klären.

## 7. Offene Fragen und Entscheidungen des Projektleiters

1. **Test-Aufgaben:** 3 zusätzliche Test-Aufgaben (Blocktest 11 → 14 Fragen) einspielen, und dann `vtest_pruefen`/Verstehens-Test Runde 3 für `subtrahieren` und `umkehraufgabe` anpassen? Oder die Zusatzfragen als `korrektur`/`sicherung` einspielen (Vorschlag der Alternative: gleiche Aufgaben, anderer Pool; Fehlbilder gelten unverändert)? Schalter im Generator: `TEST_IN_THEMENDATEI`.
2. Darstellung der Tabelle als Schritt-Bild in der App (nur Checker geprüft); falls nicht darstellbar: Musterreihe als zwei Text-Schritte.
3. Zahlen der Datenbank (28 Übungen / 13 mit „− (−“; Test 2, Korrektur 5, Sicherung 8) und der Themen-Datei (30 / 14; Test 1, Korrektur 3, Sicherung 6) weichen ab; Ursache klären (freigegeben/gesperrt, Zählweise).
4. `bewertung.testaufgaben_je_lernziel = 1`: bei mehreren Test-Aufgaben je Etappe anpassen oder bewusst lassen.
5. Pool `sicherung` und `korrektur` der Etappe `subtrahieren` mit weiteren „− (−“-Aufgaben auffüllen (nicht Teil dieses Auftrags)?
6. Wort „erlassen“ bleibt (Karte `ketten` setzt es voraus, bleibt unverändert; ihr Einstieg nennt weiter „Schulden erlassen“); soll der Einstieg dort langfristig anders formuliert werden?
7. Fehlerbild für den zweiten Fall (−18 − (−21)) auf der Karte: eigenes `fehler_bild` gewünscht?
8. Aufgaben mit Klammer-Ketten (35 − (8 − 19), −(15 + 36) − [ … ]) setzen „Minus vor Klammer“ voraus; die Karte `ketten` behandelt Klammern auflösen. Wenn Kinder die Aufgaben vor `ketten` sehen: Karte oder Lehrplan (LehrplanPLUS M5) auf Passung prüfen.

## 8. Nicht geprüft

Keine echte Datenbank gelesen oder beschrieben; Bindung, Paketlauf und Abbrüche nur im lokalen Postgres-Nachbau mit Pseudo-Bindung. Keine App ausgeführt (Darstellung von Karte und Tabellen-Schritt, Aufgaben-Oberfläche für Lücken- und Auswahl-Aufgaben nicht gesehen). Aufgaben-Pakete nicht gebaut. Keine fachdidaktische Zweitprüfung durch eine zweite Person.
