# Berichtigung: Rate als Term, ohne dass die Variable eingeführt ist

Anlass: Der Nutzer fand in der laufenden App die Aufgabe „Ein Drucker druckt 60/x Seiten pro Sekunde, und
zwar 5x/2 Sekunden lang. Das Papier wiegt 80 g pro m². Wie viele Seiten druckt er?“
(`terme.bruchterme` / `multiplizieren`, Stufe 3) und fragte, wer das verstehen soll.

Bauen und prüfen: `python3 -I inhalte/mathe-profi/berichtigung-einkleidung/berichtigung.py` → endet mit „OK“
und schreibt `berichtigung.json`. **Nicht eingespielt.**

## Der Mangel

Die Rechnung stimmt: (60/x) · (5x/2) = 300x/(2x) = 150. Falsch ist die Einkleidung. Drei Dinge zusammen:

1. **x wird nie eingeführt.** „60/x Seiten pro Sekunde“ ist eine Geschwindigkeit, die von einer Größe
   abhängt, die im Text nicht vorkommt. Bei x = 2 wären es 30 Seiten pro Sekunde, bei x = 60 eine.
2. Die überflüssige Angabe (Papiergewicht) ist **Absicht** – die Aufgabe hat die Art `pruefung`, der Hinweis
   lautet „Welche Angabe brauchst du nicht?“. Der Aufgabentyp ist richtig; er wirkt aber nur, wenn die übrige
   Geschichte trägt.
3. „und zwar 5x/2 Sekunden lang“ ist auch sprachlich keine Aufgabenstellung.

## Die Regel, damit das nicht wiederkommt

> **Kommt in einer Sachaufgabe eine Variable vor, muss der Text sagen, wofür sie steht – bevor sie in einer
> Größe oder Rate benutzt wird.** Eine Länge, die als Term angegeben ist („(x + 1)/2 m lang“), ist in Ordnung:
> das ist eine Maßangabe. Eine Geschwindigkeit, ein Preis oder eine Menge **pro** Zeit oder Stück ist es nur
> dann, wenn im Satz davor steht, was die Variable zählt oder misst.

Maschinell prüfbar: Enthält der Aufgabentext eine Rate („… pro Sekunde/Minute/Stunde/Stück/Person“), in der
eine Variable vorkommt, muss derselbe Text die Variable einführen („für 90 km genau x Minuten“, „bei x
Kindern“, „x = Anzahl der …“). Sonst Abbruch. Der Prüfausdruck steht in `berichtigung.py` als `EINGEFUEHRT`.

## Umfang: drei Aufgaben, eine Lernkarte

Gemessen über alle 675 Lernkarten des Bestands: 11 Sachaufgaben enthalten eine Rate mit einer Variablen.
Acht davon sind in Ordnung – dort führt der Text oder die Frage die Variable ein, oder die Variable wird nie
als Größe gebraucht (nur der Nenner ist gefragt). **Drei sind fehlerhaft, alle drei auf derselben Lernkarte**
`terme.bruchterme` / `multiplizieren`: Zug, Drucker, Becken. Auf derselben Karte steht mit „Ein Rechteck ist
(x + 1)/2 m lang und 4/(x + 1) m breit“ das Gegenbeispiel, wie es richtig geht.

## Was die Berichtigung ändert

Nur **Aufgabentext, Hinweis und Lösungsweg**. Lösung, Stufe, Art (`g`), Antwortform und Lernkarte bleiben
gleich – 180 km, 150 Seiten, 400 Liter wie bisher. Beim Einspielen wird die Aufgabe über den **alten Text**
gefunden, nicht über die Stelle im Bestand (Stellen verschieben sich).

| Lernkarte | alt | neu |
|---|---|---|
| multiplizieren (S2) | Ein Zug fährt 90/x km pro Minute, und zwar 2x Minuten lang. | Ein Zug braucht für 90 km genau x Minuten. Er fährt doppelt so lange, also 2x Minuten. |
| multiplizieren (S3) | Ein Drucker druckt 60/x Seiten pro Sekunde, und zwar 5x/2 Sekunden lang. | Ein Drucker braucht für 60 Seiten genau x Sekunden. Er läuft zweieinhalbmal so lange, also 5x/2 Sekunden. |
| multiplizieren (S3) | Ein Becken wird erst 2x/3 Minuten lang mit 300/x Litern pro Minute gefüllt … | Eine Pumpe braucht für 300 Liter genau x Minuten. Sie läuft zwei Drittel dieser Zeit, also 2x/3 Minuten. Danach füllt eine zweite Pumpe … |

## Grenzfälle – gemeldet, nicht geändert

Sechs weitere Aufgaben nennen die Variable erst in der Frage („Bei wie vielen Kindern …“) oder brauchen sie
nie als Größe. Sie sind verständlich, aber nicht vorbildlich; `berichtigung.json` enthält je einen Vorschlag
für eine Zeile. Entscheidung liegt beim Projektleiter.

## Geprüft

- Jede Lösung mit Brüchen nachgerechnet und gegen den Wert im Bestand gestellt: 180, 150, 400 – unverändert.
- Alter Text kommt im Bestand genau einmal vor; neuer Text kommt dort nicht vor.
- Stufe und Art der Berichtigung stimmen mit dem Bestand überein.
- Neue Variablen-Regel auf alle drei neuen Texte angewandt.
- `tools/inhalt_pruefen.py` an einer Kopie von `terme.bruchterme.json` mit den drei neuen Texten: **Code 0**.

## Nicht geprüft

- Keine Prüfung in der App und nicht durch Kinder.
- Die Berichtigung ist **live in der Datenbank nicht angekommen** – eine Änderung im Repo erreicht die Kinder
  nicht. Dafür braucht es die Freigabe des Nutzers zum Einspielen.
- Die Regel ist nur für Sachaufgaben mit Raten formuliert. Andere Formen schlechter Einkleidung (unrealistische
  Zahlen, Kontext ohne Bezug zur Frage) prüft sie nicht.

---

# Berichtigung 2: Aufgabe nennt eine Darstellung, die die Lernkarte nicht einführt

Anlass: Der Nutzer fand in der laufenden App die Aufgabe **S3-V013** („Das Malgitter gehört zu einer
schriftlichen Multiplikation …“, `zahlen.rechengesetze` / `schriftlich`, Stufe 3, Typ Brücke) – aus meinem
eigenen Vorrat `rollend-11`. Prüfen: `python3 -I inhalte/mathe-profi/berichtigung-einkleidung/darstellung.py`
→ „OK“, schreibt `darstellung.json`. **Nicht eingespielt.**

## Der Mangel

Die Rechnung stimmt (1 380 − 1 200 = 180; die Aufgabe beschreibt 46 · 38). Vier Dinge sind falsch:

1. **„Malgitter“ kommt im ganzen Bestand nicht vor** – nicht in der Erklärung dieser Lernkarte, in keiner
   anderen Aufgabe. Die Aufgabe verlangt eine Darstellung, die das Kind nie gesehen hat. Vom Programm geprüft.
2. **Sie widerspricht dem Gelernten.** Die Erklärung zeigt die Teilprodukte als **Zeilen** (347 · 20, dann
   347 · 6, dann „zusammen“). Die Aufgabe nennt den Zehnerwert eine **Spalte**.
3. **Fünf Bedingungen in einem Textblock**, dazu eine zweite Person mit einem zweiten Verfahren.
4. „das Feld unten rechts ist verdeckt“ wird für die Lösung nicht gebraucht.

## Die zweite Regel

> **Ein Aufgabentext darf keine Darstellung und kein Fachwort benutzen, das die Erklärung seiner Lernkarte
> nicht einführt.** Gitter, Schema, Diagramm, Netz, Strahl, Tabelle, Zeile, Spalte, Teilprodukt und
> dergleichen müssen in der Erklärung vorkommen, bevor eine Aufgabe sie verlangt.

Maschinell prüfbar: Jedes Wort des Aufgabentexts, das auf `-gitter`, `-schema`, `-diagramm`, `-netz`,
`-strahl`, `-raster`, `-skala` endet oder zu einer kurzen Liste von Darstellungswörtern gehört, muss im
`inhalt` der zugehörigen Etappe stehen. Der Prüfausdruck steht als `DARSTELLUNG` in `darstellung.py`.

## Was die Berichtigung ändert

| | |
|---|---|
| alt | Das Malgitter gehört zu einer schriftlichen Multiplikation. Die Zahlen am Rand fehlen, das Feld unten rechts ist verdeckt. Die linke Spalte gehört zum Zehnerwert des zweiten Faktors, die rechte Spalte zum Einerwert. Kim rechnet dieselbe Aufgabe schriftlich. Seine erste Zeile (die Multiplikation mit dem Zehnerwert) ergibt 1 380. Welche Zahl gehört in das Feld mit dem Fragezeichen? **+ Tabelle** |
| neu | Kim rechnet 46 · 38 schriftlich. Seine erste Zeile ist das Teilprodukt 46 · 30 = 1 380. Diese Zeile lässt sich noch einmal zerlegen: 40 · 30 = 1 200 und 6 · 30 = ?. Welche Zahl gehört an die Stelle des Fragezeichens? **ohne Tabelle** |

Lösung 180, Lernkarte, Stufe, Art und Antwortform bleiben. Der neue Text benutzt nur Wörter, die die
Erklärung einführt („Teilprodukt“, „Zeile“, „zerlegen“) – vom Programm geprüft.

## Nicht geprüft

- Ob die Aufgabe nach der Kürzung noch Stufe 3 trägt. Sie ist leichter geworden; Stufe 2 wäre vertretbar.
  Die Lernkarte hat im Bestand zehn weitere Stufe-3-Aufgaben, der Platz ist also nicht knapp.
- **Beobachtung zur App, nicht zum Inhalt:** Das Zahlenfeld zeigte vier Kästchen (T H Z E) für die
  dreistellige Antwort 180. Woher die Zahl der Kästchen kommt, habe ich nicht geprüft.
