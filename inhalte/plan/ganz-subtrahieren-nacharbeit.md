# Ganze Zahlen subtrahieren: Nacharbeit „Abziehen einer negativen Zahl“ (Vorschlag)

Stand 17.12.2026 (Karte 15.12.), Zweig `helfer-ganz-subtrahieren`. **Vorschlag, nichts eingespielt; die echte Datenbank wurde nur gelesen (SELECT), keine App-Datei, keine Versionsnummer.** Aufgaben: zwei Paketfamilien (Übungen, Ersatz-Test) getrennt von der Karte; Erzeuger `tools/ganz_subtrahieren_aufgaben.py`, Test `tools/tests/ganz_subtrahieren_aufgaben_test.py`. Erzeuger: `tools/ganz_subtrahieren.py`, Wortlaute und Aufgaben: `inhalte/generatoren/_ganz_subtrahieren_neu.py`, Test: `tools/tests/ganz_subtrahieren_test.py`.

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

## 3. Neue Aufgaben (17: 1 Ersatz-Test, 16 Übungen)

Alle Lösungen und Fehlbild-Antworten werden aus dem Rechenausdruck `c` berechnet (Ganzzahlen) und im Test von einem zweiten, unabhängigen Rechner (Brüche über `ast`) nachgerechnet: 17 Aufgaben, 42 Fehlbilder, 0 Abweichungen. Auswahl-Aufgaben: genau eine Option erfüllt die Behauptung (je Aufgabe nachgerechnet). Typen und Stufen nach inhalte/README.md („Stufe folgt aus dem Typ“). Fehlbild-Texte sind Prüfaufträge oder Möglichkeiten („Prüfe …“, „Kann es sein, dass …“), nie gesicherte Diagnosen. Fehlfall-Namen: `nicht_gedreht` = Vorzeichen des zweiten Minus nicht gedreht (− (−b) als − b gerechnet), `betraege_addiert` = Beträge addiert (bei negativem Start mit verlorenem Vorzeichen).

Alle Fehlbilder maschinenlesbar: `inhalte/plan/ganz-subtrahieren-fehlbilder.json` (Format wie `h3-luecken-t1-fehlbilder.json`; `platz` = geplante `reihenfolge`, `regel` = Regelbezug; erzeugt von `tools/ganz_subtrahieren_aufgaben.py --fehlbilder`).

### 3a. Etappe `subtrahieren`: 9 Aufgaben (1 Test, 8 Übungen)
- **Berechne (−15) − (−23).** (ERSATZ-TEST, ersetzt „Wie groß ist der Abstand zwischen −7 und 25 auf der Zahlengeraden?“)
  Pool test, Stufe 2, Typ –, Antwortform zahl, Lösung **8**, c `(-15) - (-23)`
  Lösungsweg: Gegenzahl addieren: (−15) − (−23) = (−15) + 23. Verschiedene Vorzeichen: Beträge subtrahieren, 23 − 15 = 8. Der größere Betrag (23) ist positiv, also 8.
  Fehlbilder:
   - Antwort −38 (Rechnung -15-23): [nicht_gedreht] Prüfe das zweite Minus: Aus − (−23) wird + 23. Schreibe um in (−15) + 23 und rechne dann.
   - Antwort 38 (Rechnung 15+23): [betraege_addiert] Kann es sein, dass du die Beträge 15 und 23 addiert hast? Das gilt nur bei gleichen Vorzeichen. Schreibe erst um in (−15) + 23: Die Vorzeichen sind verschieden.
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

### 3b. Etappe `umkehraufgabe`: 8 Übungen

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
- **Jemand löst x − (−6) = −2 so: x = −2 + 6 = 4. Was ist falsch?**
  Pool uebung, Stufe 3, Typ fehler, Antwortform auswahl, Lösung **Option 2** („Rückwärts wird aus + 6 ein − 6: x = −2 − 6 = −8.“); Optionen: Nichts, x = 4 stimmt. / Rückwärts wird aus + 6 ein − 6: x = −2 − 6 = −8. / Es muss x = 2 − 6 = −4 heißen.
  Lösungsweg: Aus − (−6) wird + 6, also x + 6 = −2. Umkehraufgabe von plus 6 ist minus 6: x = −2 − 6 = −8. Probe: (−8) − (−6) = −2 ✓. (Früherer Entwurf mit −8/−3 war zu nah an der bestehenden Aufgabe „x + 8 = −3“ und wurde ersetzt.)
  Fehlbilder: Option 1 (Rechnung stimmt), Option 3 (Vorzeichen der 2); Texte in `ganz-subtrahieren-fehlbilder.json`.
- **Für welche Zahl a hat die Gleichung x − (−a) = 10 die Lösung x = 3?**
  Pool uebung, Stufe 3, Typ parameter, Antwortform zahl, Lösung **7**, c `10 - 3`
  Lösungsweg: Mit x = 3 gilt 3 − (−a) = 10, also 3 + a = 10. Umkehraufgabe: a = 10 − 3 = 7. Probe: 3 − (−7) = 10 ✓
  Tipp: Setze x = 3 ein und schreibe um: Aus − (−a) wird + a.
  Fehlbilder:
   - Antwort 13 (Rechnung 10+3): [nicht_umgekehrt] Kann es sein, dass du 10 + 3 gerechnet hast? Aus 3 + a = 10 wird a = 10 − 3.
   - Antwort −7 (Rechnung 3-10): [vertauscht] Kann es sein, dass du 3 − 10 gerechnet hast? Gesucht ist die Zahl, die zu 3 addiert 10 ergibt. Probe: Setze a ein.

Prüfung gegen den Auftrag (17.12.): (a) **Test: genau EINE Ersatz-Aufgabe** mit negativem Subtrahend und negativem Minuend, (−15) − (−23) = 8, Stufe 2 wie die ersetzte; die zwei weiteren Entwürfe (38 − (−17); Vorzeichen-Aufgabe der Etappe umkehraufgabe) entfallen als Test. Grund: Auflage des Prüfers (keine zusätzlichen Test-Fragen) und `tools/vtest_pruefen.py` bricht bei mehr als einer Test-Aufgabe je Etappe ab. Als Übung sind sie nicht übernommen, weil die 16 Übungen die Muster schon abdecken (38 − (−17) ist die Standardform von (−9) − (−14) mit positivem Start; die Vorzeichen-Aufgabe prüft dieselbe Umkehrung wie „x − (−9) = 4“ und hatte eine knappe Eindeutigkeitsbegründung). (b) Übungen mit negativem Subtrahend: alle 16; mit negativem Minuend UND negativem Subtrahend in `subtrahieren`: (−9)−(−14), (−25)−(−6), (−40)−(−25), (−12)−(−30)−25, (−32)−(−19), −(15+36)−[−98−(14+126)] (6 von 8). Stufen: je Etappe 2 × S1, 3 × S2, 3 × S3. (c) umkehraufgabe: 8 Übungen. Alle Lösungen und Fehlbilder mit zweitem Rechner nachgerechnet. Regelbezug: `subtrahieren` → `rr.plusminus`, `umkehraufgabe` → `rr.gegenrechnung`; Fehlbild-Kennungen (`fb.plusminus.doppelminus_uebersehen`, `fb.plusminus.zeichen_des_ergebnisses`, `fb.gegenrechnung.gleiche_rechnung`) nur dort, wo die Zuordnung eindeutig ist, sonst leer. Keine Dubletten zu Datenbank-Aufgaben (Fragetext-Vergleich in den Paketen: „fremde Aufgabe gleichen Textes“ = Abbruch).

Nicht ergänzt, aber erwägenswert: Pool `sicherung` (Nachtest-Material) hat in `subtrahieren` nur 3 von 6 Aufgaben mit „− (−“, und `korrektur` 2 von 3. Auftrag war nur test und uebung.

## 4. Generator und Themen-Datei

- `inhalte/generatoren/zahlen_ganz.py`: Karte `subtrahieren` aus `_ganz_subtrahieren_neu.KARTE` (fünf Felder); am Ende `anhaengen('zahlen.ganz')`: tauscht die bisherige Test-Aufgabe (Abstand −7 und 25) an ihrem Platz gegen `ERSATZ_TEST` und stellt die 16 Übungen geschlossen ans Ende (zweiter Lauf ändert nichts). Themen-Datei: 481 Aufgaben (465 bisherige, davon 1 getauscht, + 16), 1 Test-Aufgabe je Etappe.
- Vorher/nachher-Vergleich im Test `tools/tests/ganz_subtrahieren_test.py`: 464 bisherige Aufgaben unverändert (Fingerabdruck), nur die Test-Aufgabe getauscht, Generator und Themen-Datei gleich.
- `tools/vtest_pruefen.py --runde 1a` und `--runde 3`: „OK – keine Fehler“ (genau eine Test-Aufgabe je Etappe).
- `einheit_abgleichen` ist **nicht** der Einspielweg (Abschnitt 6).

## 5. Auswirkung auf den Test (aus der echten Datenbank gelesen, 17.12.)

- Regel `verstehen_test_an` = 1 (Verstehens-Modus für alle), `verstehen_landung_an` = 0. In `schule.test_starten_intern` gilt im Modus 1: Hat eine Etappe eine freigegebene Test-Aufgabe mit `aufgabe_vtest.ersetzt_test`, wird nur die erste solche VTEST-Aufgabe gestellt; gewöhnliche Test-Aufgaben dieser Etappe werden NICHT gestellt. Im Modus 0 werden alle freigegebenen Test-Aufgaben ohne `aufgabe_vtest`-Eintrag gestellt.
- Etappe `subtrahieren` hat in der Datenbank 2 freigegebene Test-Aufgaben: die bisherige „Abstand zwischen −7 und 25“ und eine VTEST-Aufgabe (Typ begruenden, ersetzt die bisherige). **Folge: Im jetzigen Modus 1 wird die bisherige Test-Aufgabe gar nicht gestellt; die Ersatz-Aufgabe wirkt erst im Modus 0 (oder wenn die VTEST-Aufgabe zurückgezogen wird).** Die Fragenzahl des Blocktests bleibt in beiden Modi unverändert (eine je Etappe, 11 Etappen). Variante B′ (nicht gebaut, Entscheidung offen): die neue Aufgabe zusätzlich in `aufgabe_vtest` mit `ersetzt_test` = bisherige Aufgabe und kleinerer `reihenfolge` als die VTEST-Aufgabe eintragen; sie würde dann im Modus 1 die VTEST-Aufgabe verdrängen. Das ist eine inhaltliche Entscheidung (die VTEST-Aufgabe prüft das Begründen), deshalb nicht ohne Freigabe.
- Gentlere Art des Ersetzens: Die bisherige Test-Aufgabe wird **gesperrt** (`freigegeben = false`), nicht gelöscht und nicht umgehängt: Sie hat Antworten (insgesamt 1 Versuch, 1 abgeschlossene Test-Sitzung, 0 laufende), `aufgabe_vtest.ersetzt_test` verweist per Fremdschlüssel auf sie, und Aufgaben einer freigegebenen Einheit sind durch Auslöser geschützt. Sperren erhält den Verlauf, ist mit dem Paket-Rücknahme-Weg umkehrbar.
- Korrektur nimmt je Etappe die erste noch nicht gestellte Aufgabe aus `test` oder `korrektur`; Nachtest nur Pool `sicherung`; unverändert.
- **Nicht geprüft:** `test_abschliessen_intern` (nicht im Repository); `bewertung.testaufgaben_je_lernziel`; Anzeige in App.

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

### Aufgaben und Ersatz-Test (zwei getrennte Paketfamilien, nicht Teil des Karten-Pakets)
Erzeuger `tools/ganz_subtrahieren_aufgaben.py` (Flags `--abfragen`, `--fehlbilder`, `--pakete [--pruefen]`). Pro Paket vier Dateien in `tools/tests/aus/` (Probe, Einspielen, Rücknahme-Probe, Rücknahme; Probe und Einspielen nur in der Zeile `v_probe` verschieden). Ein do-Block, kein BEGIN/COMMIT, kein BEGIN/EXCEPTION, Abbruch bei vergebener Transaktions-ID, Bindung (md5 aller übrigen Aufgaben der Einheit, Einheitszeile, Auslöser, drei Bewertungsfunktionen) vor und nach den Änderungen, Fingerabdruck aller übrigen Tabellen, Schreibprüfung per xmin, Prüfung jeder neuen Aufgabe (Lösung richtig, jedes Fehlbild wird als falsch und eindeutig erkannt), zweiter Lauf schreibt nichts, Rücknahme bricht ab, wenn eine neue Aufgabe schon benutzt wurde. Neue Aufgaben werden **freigegeben** eingefügt (INSERT ist in freigegebenen Einheiten erlaubt); die Pakete schalten den Status der Einheit nur beim Sperren/Löschen kurz auf `geprueft` und zurück, Einheitszeile danach byte-gleich.

**Aufteilung wegen der 20-KB-Grenze:** 16 Übungen mit Daten und Prüfungen sind rund 28 KB; deshalb je Etappe ein Paket: `ganz_subtrahieren_aufgaben_subtrahieren_*` (8 Übungen, Plätze 90794–90801), `ganz_subtrahieren_aufgaben_umkehr_*` (8 Übungen, Plätze 90802–90809), `ganz_subtrahieren_testersatz_*` (1 Test-Aufgabe, Platz 489; sperrt die bisherige). Alle zusammen = 12 Dateien. Bindungen: `tools/ganz_subtrahieren_aufgaben_bindung.json` (Übungen, beide Pakete gemeinsam) und `tools/ganz_subtrahieren_testersatz_bindung.json`, jeweils unverändert aus der echten Datenbank (SELECT) gelesen mit den Abfragen `tools/tests/aus/ganz_subtrahieren_aufgaben_abfragen.sql` und `…_testersatz_abfragen.sql`; Ist-Stand-Abfragen: `…_ist_stand_abfragen.sql`.

**Reihenfolge:** Karte → Übungen (beide Pakete, beliebige Reihenfolge) → Ersatz-Test. Rücknahme umgekehrt. Jeweils Probe, dann Einspielen, frische Transaktion. Ändert sich die Datenbank zwischen Lesen und Einspielen, brechen die Pakete ab; dann Bindung neu lesen und `--pakete` neu erzeugen. (Die Bindung des Test-Pakets enthält einen Fingerabdruck der ganzen Tabelle `aufgabe_vtest`; jede fremde Änderung dort lässt das Paket abbrechen, ist also sicher, aber empfindlich.)

Test im lokalen Nachbau: `tools/tests/ganz_subtrahieren_aufgaben_test.py` (Probe rollt zurück; Einspielen ändert nur aufgabe, aufgabe_regel, aufgabe_fehlbild; zweiter Lauf nichts; Rücknahme md5-gleich in allen Tabellen; 26 Abbruchfälle).

## 7. Offene Fragen und Entscheidungen des Projektleiters

1. **Ersatz-Test im Verstehens-Modus:** Solange `verstehen_test_an` = 1 und die VTEST-Aufgabe freigegeben ist, wird die Ersatz-Aufgabe nicht gestellt (Abschnitt 5). Variante B′ bauen oder bewusst so lassen?
2. Darstellung der Tabelle als Schritt-Bild in der App (nur Checker geprüft); falls nicht darstellbar: Musterreihe als zwei Text-Schritte.
3. Ist-Zahlen der Datenbank (17.12., Regex `− (−` in Frage und Optionen): subtrahieren Übung 36, davon 28 freigegeben, davon 14 mit „− (−“; umkehraufgabe Übung 35, 34 freigegeben, 2 mit „− (−“. Nach den Paketen: +8 je Etappe. Test je Etappe 2 freigegeben (bisherige/Ersatz + VTEST), Themen-Datei 1.
4. `bewertung.testaufgaben_je_lernziel = 1`: bleibt, da die Zahl der Test-Aufgaben je Etappe gleich bleibt.
5. Pool `sicherung` und `korrektur` der Etappe `subtrahieren` mit weiteren „− (−“-Aufgaben auffüllen (nicht Teil dieses Auftrags)?
6. Wort „erlassen“ bleibt (Karte `ketten` setzt es voraus, bleibt unverändert; ihr Einstieg nennt weiter „Schulden erlassen“); soll der Einstieg dort langfristig anders formuliert werden?
7. Fehlerbild für den zweiten Fall (−18 − (−21)) auf der Karte: eigenes `fehler_bild` gewünscht?
8. Aufgaben mit Klammer-Ketten (35 − (8 − 19), −(15 + 36) − [ … ]) setzen „Minus vor Klammer“ voraus; die Karte `ketten` behandelt Klammern auflösen. Wenn Kinder die Aufgaben vor `ketten` sehen: Karte oder Lehrplan (LehrplanPLUS M5) auf Passung prüfen.

## 8. Nicht geprüft

Die Pakete wurden NICHT gegen die echte Datenbank ausgeführt (nur die Bindungsabfragen und Ist-Stand-Abfragen als SELECT); Paketläufe nur im lokalen Postgres-Nachbau, dessen Bewertungsfunktionen mit den echten Definitionen (Stand 17.12.) nachgebaut sind. Keine App ausgeführt (Darstellung von Karte, Tabellen-Schritt, Lücken- und Auswahl-Aufgaben nicht gesehen). Stufe-3-Kennzeichnung „nicht schwer“ (`aufgabe_nicht_schwer`) nicht gesetzt. Fehlbild-Kennungen aus dem Katalog nach eigener Zuordnung. Keine fachdidaktische Zweitprüfung durch eine zweite Person.
