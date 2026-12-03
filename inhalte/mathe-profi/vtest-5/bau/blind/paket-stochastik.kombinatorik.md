# Blindlösung stochastik.kombinatorik (Klasse 5)

Hinweis: Die Bilder der Lernkarten sind hier als Text wiedergegeben (Tabellen, Äste, Linien); Zeichnungen ohne Text fehlen.
Du bist ein Kind der 5. Klasse und löst Aufgaben nur mit dem, was in den Lernkarten (Erklärungen) und im Aufgabentext steht.
Du hast keine anderen Hilfen. Für JEDE Aufgabe gib an:
1. deine Antwort. FORMAT: Auswahl: ein Buchstabe "A" bis "D". Zahl: eine JSON-Zahl mit Dezimalpunkt (zum Beispiel 4 oder 2.5), ohne Einheit. Felder (□): eine JSON-Liste von Zahlen in der Reihenfolge der Felder, zum Beispiel [3, 9],
2. "unbekannte_woerter": jedes Wort oder Zeichen, das du aus den Lernkarten nicht kennst oder nicht verstehst (Liste; wenn keins: ["keins"]),
3. "zweite_lesart": jede zweite mögliche Lesart des Textes oder der Optionen, bei der eine andere Antwort herauskäme (Text; wenn keine: "keine"),
4. "lesen": "einmal", wenn du die Aufgabe beim ersten Lesen verstanden hast, sonst "zweimal",
5. "unsicher": wenn du dir bei der Antwort unsicher bist: warum (sonst "").
Gib das Ergebnis als JSON-Objekt aus, ein Eintrag je Aufgabe: {"VT5-001": {"antwort": ..., "unbekannte_woerter": [...], "zweite_lesart": "...", "lesen": "einmal", "unsicher": ""}, ...}


## Lernkarten bis „systematisch“
Ziel des Themas: Anzahlen systematisch, mit dem Zählprinzip und mit Baumdiagrammen bestimmen und prüfen, ob das Zählprinzip anwendbar ist.
Merke: Systematisch zählen: erste Wahl festhalten, alle zweiten durchgehen. | Zählprinzip: Anzahlen der Schritte malnehmen. | Ohne Wiederholung: in jedem Schritt eine Möglichkeit weniger. | Baumdiagramm: Anzahl der Pfade = Anzahl der Möglichkeiten. | Reihenfolge egal (Händeschütteln): Zählprinzip zählt doppelt – durch 2 teilen.
### Lernkarte „Alle Möglichkeiten systematisch finden“
Einstieg: Du hast 2 Hosen und 3 T-Shirts. Wie viele Kombinationen kannst du anziehen? Mit einem festen Plan vergisst du keine: Du gehst systematisch vor.
Regel: Erste Wahl festhalten, alle zweiten Wahlen durchgehen. Dann kommt die nächste erste Wahl dran.
Wörter: systematisch: nach einem festen Plan, der Reihe nach; Outfit: eine Hose mit einem T-Shirt
Schritt 1: Halte die blaue Hose fest: dazu rot, weiß, grün. 3 Outfits. [Tabelle: blau / ✓ / ✓ / ✓; schwarz /  /  / ]
Schritt 2: Dann die schwarze Hose: wieder 3 Outfits. [Tabelle: blau / ✓ / ✓ / ✓; schwarz / ✓ / ✓ / ✓]
Schritt 3: Zusammen: 3 + 3 = 6 Outfits.
Typischer Fehler: 2 + 3 = 5 Outfits ist falsch. Zu jeder Hose passen alle 3 T-Shirts: 2 · 3 = 6.

## Aufgabe VT5-001
Mira hat 4 Hosen und 5 T-Shirts. Sie verschenkt entweder eine Hose oder ein T-Shirt. Sie will möglichst viele Outfits behalten (ein Outfit ist eine Hose mit einem T-Shirt). Wie viele Outfits behält sie dann?
Antwort: eine Zahl

## Aufgabe VT5-002
Zahlen aus den Ziffern 1, 2, 3 haben zwei Stellen. Eine Ziffer darf doppelt vorkommen, zum Beispiel 22. Ein Kind schreibt alle Zahlen auf.
Zeile 1: Mit 1 vorn: 11, 12, 13.
Zeile 2: Mit 2 vorn: 21, 22, 23.
Zeile 3: Mit 3 vorn: 31, 32.
Zeile 4: Das sind 8 Zahlen.
In welcher Zeile steckt der erste Fehler, und wie viele Zahlen sind es richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ Zahlen  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-003
Ben hat weniger Hosen als T-Shirts. Zusammen sind es 7 Stück. Er kann 12 verschiedene Outfits anziehen (ein Outfit ist eine Hose mit einem T-Shirt). Wie viele Hosen und wie viele T-Shirts hat er?
Felder zum Ausfüllen: Hosen: □, T-Shirts: □  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-004
Es gibt 2 Hosen: blau (B) und schwarz (S). Es gibt 3 T-Shirts: rot (r), weiß (w) und grün (g). „Br“ heißt: blaue Hose mit rotem T-Shirt. Welche Liste enthält jedes Outfit genau einmal?
A) Br, Bw, Bg, Sr, Sw, Sg
B) Br, Bw, Bg, Sr, Sw, Br
C) Br, Bw, Sr, Sw, Bg
D) Br, Bw, Bg, Sr, Sg
Antwort: ein Buchstabe

## Aufgabe VT5-005
Ein roter und ein blauer Würfel werden zusammen geworfen. Ein Ergebnis ist ein Paar, zum Beispiel (rot 2 | blau 5). Wie viele Paare haben rot 6, und wie viele Paare haben die Summe 8?
Felder zum Ausfüllen: Rot 6: □ Paare, Summe 8: □ Paare  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Lernkarten bis „zaehlprinzip“
Ziel des Themas: Anzahlen systematisch, mit dem Zählprinzip und mit Baumdiagrammen bestimmen und prüfen, ob das Zählprinzip anwendbar ist.
Merke: Systematisch zählen: erste Wahl festhalten, alle zweiten durchgehen. | Zählprinzip: Anzahlen der Schritte malnehmen. | Ohne Wiederholung: in jedem Schritt eine Möglichkeit weniger. | Baumdiagramm: Anzahl der Pfade = Anzahl der Möglichkeiten. | Reihenfolge egal (Händeschütteln): Zählprinzip zählt doppelt – durch 2 teilen.
### Lernkarte „Alle Möglichkeiten systematisch finden“
Einstieg: Du hast 2 Hosen und 3 T-Shirts. Wie viele Kombinationen kannst du anziehen? Mit einem festen Plan vergisst du keine: Du gehst systematisch vor.
Regel: Erste Wahl festhalten, alle zweiten Wahlen durchgehen. Dann kommt die nächste erste Wahl dran.
Wörter: systematisch: nach einem festen Plan, der Reihe nach; Outfit: eine Hose mit einem T-Shirt
Schritt 1: Halte die blaue Hose fest: dazu rot, weiß, grün. 3 Outfits. [Tabelle: blau / ✓ / ✓ / ✓; schwarz /  /  / ]
Schritt 2: Dann die schwarze Hose: wieder 3 Outfits. [Tabelle: blau / ✓ / ✓ / ✓; schwarz / ✓ / ✓ / ✓]
Schritt 3: Zusammen: 3 + 3 = 6 Outfits.
Typischer Fehler: 2 + 3 = 5 Outfits ist falsch. Zu jeder Hose passen alle 3 T-Shirts: 2 · 3 = 6.
### Lernkarte „Das Zählprinzip“
Einstieg: Ein Restaurant hat 3 Vorspeisen, 4 Hauptspeisen und 2 Nachspeisen. Jedes passt zu jedem. Statt alle Menüs aufzuschreiben, nimmst du mal: das Zählprinzip.
Regel: Wahlen nacheinander: Anzahlen malnehmen. Die Anzahlen dürfen in jedem Schritt verschieden sein.
Wörter: Zählprinzip: bei Wahlen nacheinander die Anzahlen malnehmen; Schritt: eine einzelne Wahl, zum Beispiel die Vorspeise
Schritt 1: Zu jeder der 3 Vorspeisen passen 4 Hauptspeisen: 3 · 4 = 12. [Tabelle: Vorspeise / 3 / 3; Hauptspeise / 4 / 12; Nachspeise / 2 / ?]
Schritt 2: Zu jedem davon passen 2 Nachspeisen: 12 · 2 = 24. [Tabelle: Vorspeise / 3 / 3; Hauptspeise / 4 / 12; Nachspeise / 2 / 24]
Schritt 3: Kurz mit dem Zählprinzip, Schritt für Schritt: 3 · 4 · 2 = 24 Menüs.
Typischer Fehler: 3 + 4 + 2 = 9 Menüs ist falsch. Jedes Menü hat eine Vorspeise und eine Hauptspeise und eine Nachspeise.

## Aufgabe VT5-006
Ein altes Zahlenschloss hat 3 Rädchen mit den Ziffern 0 bis 9. Ein neues Schloss hat 4 Rädchen, aber nur mit den Ziffern 0 bis 5. Welches Schloss hat mehr mögliche Codes?
A) Das alte, denn 10 · 3 = 30 ist mehr als 6 · 4 = 24.
B) Das neue, denn 6 · 6 · 6 · 6 = 1 296 ist mehr als 10 · 10 · 10 = 1 000.
C) Das alte, denn bei ihm hat jedes Rädchen mehr Ziffern.
D) Das lässt sich nicht sagen, denn die Schlösser haben verschieden viele Rädchen.
Antwort: ein Buchstabe

## Aufgabe VT5-007
Eine Pizza bekommt einen Teig (2 Sorten), einen Käse (4 Sorten) und einen Belag (3 Sorten). Ein Kind zählt die Pizzen.
Zeile 1: Teig: 2 Möglichkeiten.
Zeile 2: Dazu der Käse: 2 · 4 = 8.
Zeile 3: Dazu der Belag: 8 + 3 = 11.
Zeile 4: Es gibt 11 verschiedene Pizzen.
In welcher Zeile steckt der erste Fehler, und wie viele Pizzen sind es richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ Pizzen  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-008
Ein Menü besteht aus Suppe, Hauptgericht und Nachtisch. Es gibt 2 Suppen und 3 Nachtische. Insgesamt gibt es 24 verschiedene Menüs. Wie viele Hauptgerichte gibt es?
Antwort: eine Zahl

## Aufgabe VT5-009
In einem Restaurant gibt es 3 Vorspeisen, 4 Hauptspeisen und 2 Nachspeisen, also 24 Menüs. Von genau einer dieser drei Gruppen kommt ein Gericht dazu. Bei welcher Gruppe gibt es danach die meisten Menüs?
A) Bei den Nachspeisen, denn dann sind es 3 · 4 · 3 = 36 Menüs.
B) Bei den Hauptspeisen, denn die haben schon die meisten Gerichte.
C) Bei den Vorspeisen, denn sie kommen zuerst auf dem Tisch.
D) Bei allen gleich, denn es kommt jedes Mal ein Gericht dazu.
Antwort: ein Buchstabe

## Aufgabe VT5-010
Von A nach B führen 3 Wege, von B nach C führen 2 Wege und von C nach D führen 4 Wege. Wie viele Wege von A nach D gibt es? Und wie viele sind es, wenn einer der 3 Wege von A nach B gesperrt ist?
Felder zum Ausfüllen: Alle Wege: □, mit einem gesperrten Weg: □  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Lernkarten bis „reihenfolgen“
Ziel des Themas: Anzahlen systematisch, mit dem Zählprinzip und mit Baumdiagrammen bestimmen und prüfen, ob das Zählprinzip anwendbar ist.
Merke: Systematisch zählen: erste Wahl festhalten, alle zweiten durchgehen. | Zählprinzip: Anzahlen der Schritte malnehmen. | Ohne Wiederholung: in jedem Schritt eine Möglichkeit weniger. | Baumdiagramm: Anzahl der Pfade = Anzahl der Möglichkeiten. | Reihenfolge egal (Händeschütteln): Zählprinzip zählt doppelt – durch 2 teilen.
### Lernkarte „Alle Möglichkeiten systematisch finden“
Einstieg: Du hast 2 Hosen und 3 T-Shirts. Wie viele Kombinationen kannst du anziehen? Mit einem festen Plan vergisst du keine: Du gehst systematisch vor.
Regel: Erste Wahl festhalten, alle zweiten Wahlen durchgehen. Dann kommt die nächste erste Wahl dran.
Wörter: systematisch: nach einem festen Plan, der Reihe nach; Outfit: eine Hose mit einem T-Shirt
Schritt 1: Halte die blaue Hose fest: dazu rot, weiß, grün. 3 Outfits. [Tabelle: blau / ✓ / ✓ / ✓; schwarz /  /  / ]
Schritt 2: Dann die schwarze Hose: wieder 3 Outfits. [Tabelle: blau / ✓ / ✓ / ✓; schwarz / ✓ / ✓ / ✓]
Schritt 3: Zusammen: 3 + 3 = 6 Outfits.
Typischer Fehler: 2 + 3 = 5 Outfits ist falsch. Zu jeder Hose passen alle 3 T-Shirts: 2 · 3 = 6.
### Lernkarte „Das Zählprinzip“
Einstieg: Ein Restaurant hat 3 Vorspeisen, 4 Hauptspeisen und 2 Nachspeisen. Jedes passt zu jedem. Statt alle Menüs aufzuschreiben, nimmst du mal: das Zählprinzip.
Regel: Wahlen nacheinander: Anzahlen malnehmen. Die Anzahlen dürfen in jedem Schritt verschieden sein.
Wörter: Zählprinzip: bei Wahlen nacheinander die Anzahlen malnehmen; Schritt: eine einzelne Wahl, zum Beispiel die Vorspeise
Schritt 1: Zu jeder der 3 Vorspeisen passen 4 Hauptspeisen: 3 · 4 = 12. [Tabelle: Vorspeise / 3 / 3; Hauptspeise / 4 / 12; Nachspeise / 2 / ?]
Schritt 2: Zu jedem davon passen 2 Nachspeisen: 12 · 2 = 24. [Tabelle: Vorspeise / 3 / 3; Hauptspeise / 4 / 12; Nachspeise / 2 / 24]
Schritt 3: Kurz mit dem Zählprinzip, Schritt für Schritt: 3 · 4 · 2 = 24 Menüs.
Typischer Fehler: 3 + 4 + 2 = 9 Menüs ist falsch. Jedes Menü hat eine Vorspeise und eine Hauptspeise und eine Nachspeise.
### Lernkarte „Reihenfolgen ohne Wiederholung“
Einstieg: Beim Sportfest laufen 6 Kinder um die Wette, aufs Podest kommen drei. Wer Erster ist, kann nicht auch Zweiter sein. Das sind Reihenfolgen ohne Wiederholung.
Regel: Bei jedem Platz wird die Auswahl um eins kleiner. 4 Kinder auf 4 Plätzen: 4 · 3 · 2 · 1 = 24.
Wörter: ohne Wiederholung: jedes Kind darf nur einmal vorkommen; Podest: das Siegerpodest mit den Plätzen 1, 2 und 3
Schritt 1: Platz 1: Alle 6 Kinder kommen infrage. [Tabelle: 1. Platz / 6; 2. Platz / ?; 3. Platz / ?]
Schritt 2: Platz 2: Der Sieger ist vergeben, es bleiben 5. [Tabelle: 1. Platz / 6; 2. Platz / 5; 3. Platz / ?]
Schritt 3: Platz 3: Es bleiben 4. [Tabelle: 1. Platz / 6; 2. Platz / 5; 3. Platz / 4]
Schritt 4: 6 · 5 · 4 = 120 mögliche Siegerpodeste.
Typischer Fehler: 6 · 6 · 6 ist falsch. Ein Kind kann nicht Erster und Zweiter zugleich sein: Jedes Mal bleibt eins weniger.

## Aufgabe VT5-011
Bei einem Lauf werden Platz 1 und Platz 2 vergeben, kein Kind bekommt beide. Mit den Kindern der Gruppe gibt es dafür 20 mögliche Reihenfolgen. Dann kommt ein Kind dazu. Wie viele Reihenfolgen für Platz 1 und Platz 2 gibt es jetzt?
Antwort: eine Zahl

## Aufgabe VT5-012
Aus 6 Kindern werden die Plätze 1, 2 und 3 vergeben, jedes Kind bekommt höchstens einen Platz. Ein Kind zählt die Möglichkeiten.
Zeile 1: Für Platz 1 kommen alle 6 Kinder infrage.
Zeile 2: Für Platz 2 bleiben 5 Kinder.
Zeile 3: Für Platz 3 bleiben wieder 5 Kinder.
Zeile 4: 6 · 5 · 5 = 150 Möglichkeiten.
In welcher Zeile steckt der erste Fehler, und wie viele Möglichkeiten sind es richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ Möglichkeiten  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-013
4 Kinder setzen sich auf 4 Stühle in einer Reihe. Mia rechnet 4 · 4 · 4 · 4 = 256 Möglichkeiten. Ben rechnet 4 · 3 · 2 · 1 = 24 Möglichkeiten. Wer hat recht?
A) Mia, denn jeder der 4 Stühle kann mit jedem der 4 Kinder besetzt werden.
B) Ben, denn ein Kind sitzt nur auf einem Stuhl: Für jeden weiteren Stuhl bleibt ein Kind weniger.
C) Beide, denn man darf auf zwei Arten rechnen und bekommt dasselbe.
D) Keiner, denn bei Stühlen in einer Reihe kommt es nicht auf die Reihenfolge an.
Antwort: ein Buchstabe

## Aufgabe VT5-014
Mia sagt: „Wenn sich 5 Kinder in eine Reihe stellen, gibt es 5 · 4 · 3 = 60 Möglichkeiten.“ Was stimmt?
A) Richtig, denn die ersten drei Plätze entscheiden schon alles.
B) Falsch: Es sind 5 · 5 · 5 · 5 · 5 = 3 125, denn jedes Kind kann auf jedem Platz stehen.
C) Falsch: Es sind 5 + 4 + 3 + 2 + 1 = 15, denn die Kinder werden nacheinander gezählt.
D) Falsch: Es sind 5 · 4 · 3 · 2 · 1 = 120, denn alle 5 Kinder bekommen einen Platz.
Antwort: ein Buchstabe

## Aufgabe VT5-015
In einer Klasse mit 7 Kindern werden ein Sprecher und ein Stellvertreter gewählt, es sind zwei verschiedene Kinder. Wie viele Möglichkeiten gibt es? Und wie viele, wenn zusätzlich ein Kassenwart gewählt wird, wieder ein anderes Kind?
Felder zum Ausfüllen: Sprecher und Stellvertreter: □, mit Kassenwart: □  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Lernkarten bis „baumdiagramm“
Ziel des Themas: Anzahlen systematisch, mit dem Zählprinzip und mit Baumdiagrammen bestimmen und prüfen, ob das Zählprinzip anwendbar ist.
Merke: Systematisch zählen: erste Wahl festhalten, alle zweiten durchgehen. | Zählprinzip: Anzahlen der Schritte malnehmen. | Ohne Wiederholung: in jedem Schritt eine Möglichkeit weniger. | Baumdiagramm: Anzahl der Pfade = Anzahl der Möglichkeiten. | Reihenfolge egal (Händeschütteln): Zählprinzip zählt doppelt – durch 2 teilen.
### Lernkarte „Alle Möglichkeiten systematisch finden“
Einstieg: Du hast 2 Hosen und 3 T-Shirts. Wie viele Kombinationen kannst du anziehen? Mit einem festen Plan vergisst du keine: Du gehst systematisch vor.
Regel: Erste Wahl festhalten, alle zweiten Wahlen durchgehen. Dann kommt die nächste erste Wahl dran.
Wörter: systematisch: nach einem festen Plan, der Reihe nach; Outfit: eine Hose mit einem T-Shirt
Schritt 1: Halte die blaue Hose fest: dazu rot, weiß, grün. 3 Outfits. [Tabelle: blau / ✓ / ✓ / ✓; schwarz /  /  / ]
Schritt 2: Dann die schwarze Hose: wieder 3 Outfits. [Tabelle: blau / ✓ / ✓ / ✓; schwarz / ✓ / ✓ / ✓]
Schritt 3: Zusammen: 3 + 3 = 6 Outfits.
Typischer Fehler: 2 + 3 = 5 Outfits ist falsch. Zu jeder Hose passen alle 3 T-Shirts: 2 · 3 = 6.
### Lernkarte „Das Zählprinzip“
Einstieg: Ein Restaurant hat 3 Vorspeisen, 4 Hauptspeisen und 2 Nachspeisen. Jedes passt zu jedem. Statt alle Menüs aufzuschreiben, nimmst du mal: das Zählprinzip.
Regel: Wahlen nacheinander: Anzahlen malnehmen. Die Anzahlen dürfen in jedem Schritt verschieden sein.
Wörter: Zählprinzip: bei Wahlen nacheinander die Anzahlen malnehmen; Schritt: eine einzelne Wahl, zum Beispiel die Vorspeise
Schritt 1: Zu jeder der 3 Vorspeisen passen 4 Hauptspeisen: 3 · 4 = 12. [Tabelle: Vorspeise / 3 / 3; Hauptspeise / 4 / 12; Nachspeise / 2 / ?]
Schritt 2: Zu jedem davon passen 2 Nachspeisen: 12 · 2 = 24. [Tabelle: Vorspeise / 3 / 3; Hauptspeise / 4 / 12; Nachspeise / 2 / 24]
Schritt 3: Kurz mit dem Zählprinzip, Schritt für Schritt: 3 · 4 · 2 = 24 Menüs.
Typischer Fehler: 3 + 4 + 2 = 9 Menüs ist falsch. Jedes Menü hat eine Vorspeise und eine Hauptspeise und eine Nachspeise.
### Lernkarte „Reihenfolgen ohne Wiederholung“
Einstieg: Beim Sportfest laufen 6 Kinder um die Wette, aufs Podest kommen drei. Wer Erster ist, kann nicht auch Zweiter sein. Das sind Reihenfolgen ohne Wiederholung.
Regel: Bei jedem Platz wird die Auswahl um eins kleiner. 4 Kinder auf 4 Plätzen: 4 · 3 · 2 · 1 = 24.
Wörter: ohne Wiederholung: jedes Kind darf nur einmal vorkommen; Podest: das Siegerpodest mit den Plätzen 1, 2 und 3
Schritt 1: Platz 1: Alle 6 Kinder kommen infrage. [Tabelle: 1. Platz / 6; 2. Platz / ?; 3. Platz / ?]
Schritt 2: Platz 2: Der Sieger ist vergeben, es bleiben 5. [Tabelle: 1. Platz / 6; 2. Platz / 5; 3. Platz / ?]
Schritt 3: Platz 3: Es bleiben 4. [Tabelle: 1. Platz / 6; 2. Platz / 5; 3. Platz / 4]
Schritt 4: 6 · 5 · 4 = 120 mögliche Siegerpodeste.
Typischer Fehler: 6 · 6 · 6 ist falsch. Ein Kind kann nicht Erster und Zweiter zugleich sein: Jedes Mal bleibt eins weniger.
### Lernkarte „Mit dem Baumdiagramm zählen“
Einstieg: Du wirfst eine Münze dreimal. Jedes Mal fällt Kopf oder Zahl. Zeichnest du alle Möglichkeiten als Äste, entsteht ein Baumdiagramm.
Regel: Jeder Pfad vom Start bis zum Ende ist ein Ergebnis. Zähle die Pfade, die zur Frage passen.
Wörter: Stufe: ein Schritt im Baum, hier ein Wurf; Pfad: ein ganzer Weg vom Start bis zum Ende, zum Beispiel K → Z → K
Schritt 1: 1. Stufe, der erste Wurf: 2 Äste, K und Z.
Schritt 2: 2. und 3. Wurf: An jedem Ende wieder 2 Äste. [Baumdiagramm (Einrückung = Stufe):
- K
  - K
    - K
    - Z
  - Z
    - K
    - Z
- Z
  - K
    - K
    - Z
  - Z
    - K
    - Z]
Schritt 3: 2 · 2 · 2 = 8 Pfade. Gesucht ist genau zweimal K.
Schritt 4: Das passt bei KKZ, KZK und ZKK: 3 Pfade. [Baumdiagramm (Einrückung = Stufe):
- K
  - K
    - KKK
    - KKZ ✓
  - Z
    - KZK ✓
    - KZZ
- Z
  - K
    - ZKK ✓
    - ZKZ
  - Z
    - ZZK
    - ZZZ]
Typischer Fehler: Bei „genau zweimal Kopf“ nur KKZ zählen ist falsch. KZK und ZKK sind andere Pfade und zählen mit.

## Aufgabe VT5-016
Eine Münze wird 4-mal geworfen. Jeder Pfad im Baumdiagramm ist eine Folge aus K (Kopf) und Z (Zahl). Wie viele Pfade haben genau einmal K, und wie viele haben genau zweimal K?
Felder zum Ausfüllen: Genau einmal K: □ Pfade, genau zweimal K: □ Pfade  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-017
Drei Karten (1, 2, 3) liegen verdeckt. Du ziehst nacheinander zwei Karten. Die erste Karte bleibt draußen. Ein Kind zeichnet das Baumdiagramm.
Zeile 1: Erste Stufe: 3 Äste.
Zeile 2: Zweite Stufe: an jedem Ast wieder 3 Äste.
Zeile 3: Pfade: 3 · 3 = 9.
Zeile 4: Es gibt 9 mögliche Ziehungen.
In welcher Zeile steckt der erste Fehler, und wie viele Ziehungen sind es richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ Ziehungen  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-018
Eine Münze wird 3-mal geworfen. Es gibt 8 Pfade. Wie viele Pfade enden mit Z? Wie viele Pfade beginnen mit K und enden mit K?
Felder zum Ausfüllen: Enden mit Z: □ Pfade, K am Anfang und K am Ende: □ Pfade  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-019
Ein Baumdiagramm für 3 Würfe hat 3 Stufen mit je 2 Ästen. Lena zählt alle Äste: 2 + 4 + 8 = 14. Sie sagt: „Es gibt 14 Möglichkeiten.“ Warum stimmt das nicht?
A) Weil die Äste der ersten Stufe nicht zählen: Es sind 4 + 8 = 12.
B) Weil jeder Ast doppelt gezählt ist: Es sind 14 : 2 = 7.
C) Weil nur ganze Pfade zählen, und das sind die 8 Äste der letzten Stufe.
D) Weil die Zahl der Stufen mal 2 gilt: Es sind 3 · 2 = 6.
Antwort: ein Buchstabe

## Aufgabe VT5-020
Ein Baumdiagramm hat 3 Stufen. Auf der ersten Stufe gibt es 2 Äste, auf der zweiten 3 Äste und auf der dritten wieder 2 Äste. Welche Geschichte passt dazu?
A) Münze werfen, Rad mit 3 Feldern drehen, noch einmal Münze werfen.
B) Dreimal hintereinander eine Münze werfen und die Ergebnisse notieren.
C) Zweimal ein Rad mit 3 Feldern drehen, danach eine Münze werfen.
D) Eine Münze werfen, danach zweimal ein Rad mit 3 Feldern drehen.
Antwort: ein Buchstabe

## Lernkarten bis „bedingungen“
Ziel des Themas: Anzahlen systematisch, mit dem Zählprinzip und mit Baumdiagrammen bestimmen und prüfen, ob das Zählprinzip anwendbar ist.
Merke: Systematisch zählen: erste Wahl festhalten, alle zweiten durchgehen. | Zählprinzip: Anzahlen der Schritte malnehmen. | Ohne Wiederholung: in jedem Schritt eine Möglichkeit weniger. | Baumdiagramm: Anzahl der Pfade = Anzahl der Möglichkeiten. | Reihenfolge egal (Händeschütteln): Zählprinzip zählt doppelt – durch 2 teilen.
### Lernkarte „Alle Möglichkeiten systematisch finden“
Einstieg: Du hast 2 Hosen und 3 T-Shirts. Wie viele Kombinationen kannst du anziehen? Mit einem festen Plan vergisst du keine: Du gehst systematisch vor.
Regel: Erste Wahl festhalten, alle zweiten Wahlen durchgehen. Dann kommt die nächste erste Wahl dran.
Wörter: systematisch: nach einem festen Plan, der Reihe nach; Outfit: eine Hose mit einem T-Shirt
Schritt 1: Halte die blaue Hose fest: dazu rot, weiß, grün. 3 Outfits. [Tabelle: blau / ✓ / ✓ / ✓; schwarz /  /  / ]
Schritt 2: Dann die schwarze Hose: wieder 3 Outfits. [Tabelle: blau / ✓ / ✓ / ✓; schwarz / ✓ / ✓ / ✓]
Schritt 3: Zusammen: 3 + 3 = 6 Outfits.
Typischer Fehler: 2 + 3 = 5 Outfits ist falsch. Zu jeder Hose passen alle 3 T-Shirts: 2 · 3 = 6.
### Lernkarte „Das Zählprinzip“
Einstieg: Ein Restaurant hat 3 Vorspeisen, 4 Hauptspeisen und 2 Nachspeisen. Jedes passt zu jedem. Statt alle Menüs aufzuschreiben, nimmst du mal: das Zählprinzip.
Regel: Wahlen nacheinander: Anzahlen malnehmen. Die Anzahlen dürfen in jedem Schritt verschieden sein.
Wörter: Zählprinzip: bei Wahlen nacheinander die Anzahlen malnehmen; Schritt: eine einzelne Wahl, zum Beispiel die Vorspeise
Schritt 1: Zu jeder der 3 Vorspeisen passen 4 Hauptspeisen: 3 · 4 = 12. [Tabelle: Vorspeise / 3 / 3; Hauptspeise / 4 / 12; Nachspeise / 2 / ?]
Schritt 2: Zu jedem davon passen 2 Nachspeisen: 12 · 2 = 24. [Tabelle: Vorspeise / 3 / 3; Hauptspeise / 4 / 12; Nachspeise / 2 / 24]
Schritt 3: Kurz mit dem Zählprinzip, Schritt für Schritt: 3 · 4 · 2 = 24 Menüs.
Typischer Fehler: 3 + 4 + 2 = 9 Menüs ist falsch. Jedes Menü hat eine Vorspeise und eine Hauptspeise und eine Nachspeise.
### Lernkarte „Reihenfolgen ohne Wiederholung“
Einstieg: Beim Sportfest laufen 6 Kinder um die Wette, aufs Podest kommen drei. Wer Erster ist, kann nicht auch Zweiter sein. Das sind Reihenfolgen ohne Wiederholung.
Regel: Bei jedem Platz wird die Auswahl um eins kleiner. 4 Kinder auf 4 Plätzen: 4 · 3 · 2 · 1 = 24.
Wörter: ohne Wiederholung: jedes Kind darf nur einmal vorkommen; Podest: das Siegerpodest mit den Plätzen 1, 2 und 3
Schritt 1: Platz 1: Alle 6 Kinder kommen infrage. [Tabelle: 1. Platz / 6; 2. Platz / ?; 3. Platz / ?]
Schritt 2: Platz 2: Der Sieger ist vergeben, es bleiben 5. [Tabelle: 1. Platz / 6; 2. Platz / 5; 3. Platz / ?]
Schritt 3: Platz 3: Es bleiben 4. [Tabelle: 1. Platz / 6; 2. Platz / 5; 3. Platz / 4]
Schritt 4: 6 · 5 · 4 = 120 mögliche Siegerpodeste.
Typischer Fehler: 6 · 6 · 6 ist falsch. Ein Kind kann nicht Erster und Zweiter zugleich sein: Jedes Mal bleibt eins weniger.
### Lernkarte „Mit dem Baumdiagramm zählen“
Einstieg: Du wirfst eine Münze dreimal. Jedes Mal fällt Kopf oder Zahl. Zeichnest du alle Möglichkeiten als Äste, entsteht ein Baumdiagramm.
Regel: Jeder Pfad vom Start bis zum Ende ist ein Ergebnis. Zähle die Pfade, die zur Frage passen.
Wörter: Stufe: ein Schritt im Baum, hier ein Wurf; Pfad: ein ganzer Weg vom Start bis zum Ende, zum Beispiel K → Z → K
Schritt 1: 1. Stufe, der erste Wurf: 2 Äste, K und Z.
Schritt 2: 2. und 3. Wurf: An jedem Ende wieder 2 Äste. [Baumdiagramm (Einrückung = Stufe):
- K
  - K
    - K
    - Z
  - Z
    - K
    - Z
- Z
  - K
    - K
    - Z
  - Z
    - K
    - Z]
Schritt 3: 2 · 2 · 2 = 8 Pfade. Gesucht ist genau zweimal K.
Schritt 4: Das passt bei KKZ, KZK und ZKK: 3 Pfade. [Baumdiagramm (Einrückung = Stufe):
- K
  - K
    - KKK
    - KKZ ✓
  - Z
    - KZK ✓
    - KZZ
- Z
  - K
    - ZKK ✓
    - ZKZ
  - Z
    - ZZK
    - ZZZ]
Typischer Fehler: Bei „genau zweimal Kopf“ nur KKZ zählen ist falsch. KZK und ZKK sind andere Pfade und zählen mit.
### Lernkarte „Zählen mit Bedingungen“
Einstieg: Ein Zahlenschloss hat drei Räder mit 0 bis 9. Eine echte dreistellige Zahl darf vorne aber keine 0 haben. So eine Einschränkung heißt Bedingung.
Regel: Beginne mit dem Schritt mit der stärksten Einschränkung. Zähle für jeden Schritt, was übrig bleibt.
Wörter: Bedingung: eine Vorgabe, die die Auswahl einschränkt; dreistellige Zahl: eine Zahl von 100 bis 999
Schritt 1: Fang bei der Stelle mit Bedingung an: Hunderter nicht 0, also 9. [Tabelle: Hunderter / 9; Zehner / ?; Einer / ?]
Schritt 2: Zehner und Einer: je 10 Möglichkeiten. [Tabelle: Hunderter / 9; Zehner / 10; Einer / 10]
Schritt 3: 9 · 10 · 10 = 900 dreistellige Zahlen.
Typischer Fehler: 10 · 10 · 10 = 1 000 ist falsch. 047 ist keine dreistellige Zahl: Vorne gibt es nur 9 Möglichkeiten.

## Aufgabe VT5-021
Aus den Ziffern 1, 2, 3, 4, 5 werden dreistellige Zahlen gebildet. Jede Ziffer darf höchstens einmal vorkommen. Wie viele dieser Zahlen sind ungerade? Eine Zahl ist ungerade, wenn ihre letzte Ziffer 1, 3 oder 5 ist.
Antwort: eine Zahl

## Aufgabe VT5-022
Eine vierstellige Zahl ist eine Zahl von 1 000 bis 9 999. Ein Kind zählt, wie viele es gibt.
Zeile 1: Die Zahl hat vier Stellen: Tausender, Hunderter, Zehner, Einer.
Zeile 2: Der Tausender darf jede Ziffer von 0 bis 9 haben: 10 Möglichkeiten.
Zeile 3: Hunderter, Zehner und Einer haben je 10 Möglichkeiten.
Zeile 4: 10 · 10 · 10 · 10 = 10 000 vierstellige Zahlen.
In welcher Zeile steckt der erste Fehler, und wie viele vierstellige Zahlen gibt es richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ Zahlen  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-023
Aus den Ziffern 1, 2, 3, 4, 5 werden dreistellige gerade Zahlen mit lauter verschiedenen Ziffern gebildet. Mara fängt bei der ersten Stelle an und rechnet 5 · 4 · 2 = 40. Ben fängt bei der letzten Stelle an und rechnet 2 · 4 · 3 = 24. Wer rechnet richtig?
A) Mara, denn für die letzte Stelle bleiben immer 2 gerade Ziffern übrig, egal was vorn steht.
B) Ben, denn die letzte Ziffer ist 2 oder 4; danach bleiben vorn 4 und in der Mitte 3 Ziffern.
C) Beide, denn es ist egal, bei welcher Stelle man anfängt.
D) Keiner, denn es sind 5 · 4 · 3 = 60 Zahlen, die Bedingung ändert nichts.
Antwort: ein Buchstabe

## Aufgabe VT5-024
Ein Zahlenschloss hat 3 Rädchen mit den Ziffern 0 bis 9. Beim neuen Schloss darf das erste Rädchen nicht auf 0 stehen. Wie viele Codes hat das neue Schloss weniger als das alte?
Antwort: eine Zahl

## Aufgabe VT5-025
Ein Fahrradcode hat 3 Ziffern aus 1 bis 6. Wie viele Codes haben lauter verschiedene Ziffern? Wie viele Codes haben eine gerade erste Ziffer (hier dürfen Ziffern doppelt vorkommen)?
Felder zum Ausfüllen: Lauter verschiedene Ziffern: □ Codes, gerade erste Ziffer: □ Codes  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Lernkarten bis „grenzen“
Ziel des Themas: Anzahlen systematisch, mit dem Zählprinzip und mit Baumdiagrammen bestimmen und prüfen, ob das Zählprinzip anwendbar ist.
Merke: Systematisch zählen: erste Wahl festhalten, alle zweiten durchgehen. | Zählprinzip: Anzahlen der Schritte malnehmen. | Ohne Wiederholung: in jedem Schritt eine Möglichkeit weniger. | Baumdiagramm: Anzahl der Pfade = Anzahl der Möglichkeiten. | Reihenfolge egal (Händeschütteln): Zählprinzip zählt doppelt – durch 2 teilen.
### Lernkarte „Alle Möglichkeiten systematisch finden“
Einstieg: Du hast 2 Hosen und 3 T-Shirts. Wie viele Kombinationen kannst du anziehen? Mit einem festen Plan vergisst du keine: Du gehst systematisch vor.
Regel: Erste Wahl festhalten, alle zweiten Wahlen durchgehen. Dann kommt die nächste erste Wahl dran.
Wörter: systematisch: nach einem festen Plan, der Reihe nach; Outfit: eine Hose mit einem T-Shirt
Schritt 1: Halte die blaue Hose fest: dazu rot, weiß, grün. 3 Outfits. [Tabelle: blau / ✓ / ✓ / ✓; schwarz /  /  / ]
Schritt 2: Dann die schwarze Hose: wieder 3 Outfits. [Tabelle: blau / ✓ / ✓ / ✓; schwarz / ✓ / ✓ / ✓]
Schritt 3: Zusammen: 3 + 3 = 6 Outfits.
Typischer Fehler: 2 + 3 = 5 Outfits ist falsch. Zu jeder Hose passen alle 3 T-Shirts: 2 · 3 = 6.
### Lernkarte „Das Zählprinzip“
Einstieg: Ein Restaurant hat 3 Vorspeisen, 4 Hauptspeisen und 2 Nachspeisen. Jedes passt zu jedem. Statt alle Menüs aufzuschreiben, nimmst du mal: das Zählprinzip.
Regel: Wahlen nacheinander: Anzahlen malnehmen. Die Anzahlen dürfen in jedem Schritt verschieden sein.
Wörter: Zählprinzip: bei Wahlen nacheinander die Anzahlen malnehmen; Schritt: eine einzelne Wahl, zum Beispiel die Vorspeise
Schritt 1: Zu jeder der 3 Vorspeisen passen 4 Hauptspeisen: 3 · 4 = 12. [Tabelle: Vorspeise / 3 / 3; Hauptspeise / 4 / 12; Nachspeise / 2 / ?]
Schritt 2: Zu jedem davon passen 2 Nachspeisen: 12 · 2 = 24. [Tabelle: Vorspeise / 3 / 3; Hauptspeise / 4 / 12; Nachspeise / 2 / 24]
Schritt 3: Kurz mit dem Zählprinzip, Schritt für Schritt: 3 · 4 · 2 = 24 Menüs.
Typischer Fehler: 3 + 4 + 2 = 9 Menüs ist falsch. Jedes Menü hat eine Vorspeise und eine Hauptspeise und eine Nachspeise.
### Lernkarte „Reihenfolgen ohne Wiederholung“
Einstieg: Beim Sportfest laufen 6 Kinder um die Wette, aufs Podest kommen drei. Wer Erster ist, kann nicht auch Zweiter sein. Das sind Reihenfolgen ohne Wiederholung.
Regel: Bei jedem Platz wird die Auswahl um eins kleiner. 4 Kinder auf 4 Plätzen: 4 · 3 · 2 · 1 = 24.
Wörter: ohne Wiederholung: jedes Kind darf nur einmal vorkommen; Podest: das Siegerpodest mit den Plätzen 1, 2 und 3
Schritt 1: Platz 1: Alle 6 Kinder kommen infrage. [Tabelle: 1. Platz / 6; 2. Platz / ?; 3. Platz / ?]
Schritt 2: Platz 2: Der Sieger ist vergeben, es bleiben 5. [Tabelle: 1. Platz / 6; 2. Platz / 5; 3. Platz / ?]
Schritt 3: Platz 3: Es bleiben 4. [Tabelle: 1. Platz / 6; 2. Platz / 5; 3. Platz / 4]
Schritt 4: 6 · 5 · 4 = 120 mögliche Siegerpodeste.
Typischer Fehler: 6 · 6 · 6 ist falsch. Ein Kind kann nicht Erster und Zweiter zugleich sein: Jedes Mal bleibt eins weniger.
### Lernkarte „Mit dem Baumdiagramm zählen“
Einstieg: Du wirfst eine Münze dreimal. Jedes Mal fällt Kopf oder Zahl. Zeichnest du alle Möglichkeiten als Äste, entsteht ein Baumdiagramm.
Regel: Jeder Pfad vom Start bis zum Ende ist ein Ergebnis. Zähle die Pfade, die zur Frage passen.
Wörter: Stufe: ein Schritt im Baum, hier ein Wurf; Pfad: ein ganzer Weg vom Start bis zum Ende, zum Beispiel K → Z → K
Schritt 1: 1. Stufe, der erste Wurf: 2 Äste, K und Z.
Schritt 2: 2. und 3. Wurf: An jedem Ende wieder 2 Äste. [Baumdiagramm (Einrückung = Stufe):
- K
  - K
    - K
    - Z
  - Z
    - K
    - Z
- Z
  - K
    - K
    - Z
  - Z
    - K
    - Z]
Schritt 3: 2 · 2 · 2 = 8 Pfade. Gesucht ist genau zweimal K.
Schritt 4: Das passt bei KKZ, KZK und ZKK: 3 Pfade. [Baumdiagramm (Einrückung = Stufe):
- K
  - K
    - KKK
    - KKZ ✓
  - Z
    - KZK ✓
    - KZZ
- Z
  - K
    - ZKK ✓
    - ZKZ
  - Z
    - ZZK
    - ZZZ]
Typischer Fehler: Bei „genau zweimal Kopf“ nur KKZ zählen ist falsch. KZK und ZKK sind andere Pfade und zählen mit.
### Lernkarte „Zählen mit Bedingungen“
Einstieg: Ein Zahlenschloss hat drei Räder mit 0 bis 9. Eine echte dreistellige Zahl darf vorne aber keine 0 haben. So eine Einschränkung heißt Bedingung.
Regel: Beginne mit dem Schritt mit der stärksten Einschränkung. Zähle für jeden Schritt, was übrig bleibt.
Wörter: Bedingung: eine Vorgabe, die die Auswahl einschränkt; dreistellige Zahl: eine Zahl von 100 bis 999
Schritt 1: Fang bei der Stelle mit Bedingung an: Hunderter nicht 0, also 9. [Tabelle: Hunderter / 9; Zehner / ?; Einer / ?]
Schritt 2: Zehner und Einer: je 10 Möglichkeiten. [Tabelle: Hunderter / 9; Zehner / 10; Einer / 10]
Schritt 3: 9 · 10 · 10 = 900 dreistellige Zahlen.
Typischer Fehler: 10 · 10 · 10 = 1 000 ist falsch. 047 ist keine dreistellige Zahl: Vorne gibt es nur 9 Möglichkeiten.
### Lernkarte „Wann passt das Zählprinzip?“
Einstieg: Nach dem Spiel geben sich 5 Kinder gegenseitig die Hand. Jedes schüttelt 4 Hände, aber sind das 5 · 4 = 20 Handschläge? Das Zählprinzip stößt hier an Grenzen.
Regel: Ist die Reihenfolge egal, zählt das Zählprinzip doppelt. Dann durch 2 teilen oder alles auflisten.
Wörter: Reihenfolge egal: A–B und B–A sind dasselbe, wie beim Händeschütteln; doppelt gezählt: dieselbe Möglichkeit wurde zweimal mitgezählt
Schritt 1: Kind A gibt 4 Kindern die Hand. [Linien: A – B; A – C; A – D; A – E]
Schritt 2: 5 · 4 = 20 zählt A–B und B–A. Reihenfolge egal: derselbe Handschlag.
Schritt 3: Jeder ist doppelt gezählt: 20 : 2 = 10 Handschläge. [Linien: A – B; A – C; A – D; A – E; B – C; B – D; B – E; C – D; C – E; D – E]
Typischer Fehler: 5 · 4 = 20 Handschläge ist falsch. Gibt A der B die Hand, ist das derselbe Handschlag wie B mit A.

## Aufgabe VT5-026
Bei einem Turnier spielt jede Mannschaft genau einmal gegen jede andere Mannschaft. Es gibt insgesamt 21 Spiele. Wie viele Mannschaften nehmen teil?
Antwort: eine Zahl

## Aufgabe VT5-027
6 Mannschaften spielen. Jede spielt genau einmal gegen jede andere. Ein Kind zählt die Spiele.
Zeile 1: Jede Mannschaft spielt gegen 5 andere.
Zeile 2: Das sind 6 · 5 = 30.
Zeile 3: Jedes Spiel ist doppelt gezählt, zum Beispiel A gegen B und B gegen A.
Zeile 4: Also teilt man 30 durch 3.
In welcher Zeile steckt der erste Fehler, und wie viele Spiele sind es richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ Spiele  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-028
Aus 4 Kindern werden zwei ausgewählt. Fall 1: Beide wischen gemeinsam die Tafel (beide machen dasselbe). Fall 2: Eines wird Sprecher, das andere Stellvertreter. Wie viele Möglichkeiten gibt es in Fall 1, wie viele in Fall 2?
Felder zum Ausfüllen: Fall 1: □ Möglichkeiten, Fall 2: □ Möglichkeiten  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-029
4 Kinder: In Fall A schüttelt jedes Kind jedem anderen einmal die Hand. In Fall B schenkt jedes Kind jedem anderen ein Bild. Welche Aussage stimmt?
A) Beides 12, denn jedes der 4 Kinder hat 3 Partner, also 4 · 3 = 12 für beides.
B) Beides 6, denn bei Paaren teilt man durch 2, ob Hände oder Bilder.
C) Handschläge 12, Bilder 6, denn ein Handschlag braucht zwei Hände, ein Bild nicht.
D) Handschläge 6, Bilder 12, denn A–B und B–A ist ein Handschlag, aber zwei Bilder.
Antwort: ein Buchstabe

## Aufgabe VT5-030
Zuerst stoßen 6 Gäste mit ihren Gläsern an, jeder mit jedem anderen genau einmal. Später sind nur noch 4 Gäste da und stoßen ebenso an. Wie viele Anstöße gibt es dann weniger als zuerst?
Antwort: eine Zahl

## Lernkarten bis „verstehen“
Ziel des Themas: Anzahlen systematisch, mit dem Zählprinzip und mit Baumdiagrammen bestimmen und prüfen, ob das Zählprinzip anwendbar ist.
Merke: Systematisch zählen: erste Wahl festhalten, alle zweiten durchgehen. | Zählprinzip: Anzahlen der Schritte malnehmen. | Ohne Wiederholung: in jedem Schritt eine Möglichkeit weniger. | Baumdiagramm: Anzahl der Pfade = Anzahl der Möglichkeiten. | Reihenfolge egal (Händeschütteln): Zählprinzip zählt doppelt – durch 2 teilen.
### Lernkarte „Alle Möglichkeiten systematisch finden“
Einstieg: Du hast 2 Hosen und 3 T-Shirts. Wie viele Kombinationen kannst du anziehen? Mit einem festen Plan vergisst du keine: Du gehst systematisch vor.
Regel: Erste Wahl festhalten, alle zweiten Wahlen durchgehen. Dann kommt die nächste erste Wahl dran.
Wörter: systematisch: nach einem festen Plan, der Reihe nach; Outfit: eine Hose mit einem T-Shirt
Schritt 1: Halte die blaue Hose fest: dazu rot, weiß, grün. 3 Outfits. [Tabelle: blau / ✓ / ✓ / ✓; schwarz /  /  / ]
Schritt 2: Dann die schwarze Hose: wieder 3 Outfits. [Tabelle: blau / ✓ / ✓ / ✓; schwarz / ✓ / ✓ / ✓]
Schritt 3: Zusammen: 3 + 3 = 6 Outfits.
Typischer Fehler: 2 + 3 = 5 Outfits ist falsch. Zu jeder Hose passen alle 3 T-Shirts: 2 · 3 = 6.
### Lernkarte „Das Zählprinzip“
Einstieg: Ein Restaurant hat 3 Vorspeisen, 4 Hauptspeisen und 2 Nachspeisen. Jedes passt zu jedem. Statt alle Menüs aufzuschreiben, nimmst du mal: das Zählprinzip.
Regel: Wahlen nacheinander: Anzahlen malnehmen. Die Anzahlen dürfen in jedem Schritt verschieden sein.
Wörter: Zählprinzip: bei Wahlen nacheinander die Anzahlen malnehmen; Schritt: eine einzelne Wahl, zum Beispiel die Vorspeise
Schritt 1: Zu jeder der 3 Vorspeisen passen 4 Hauptspeisen: 3 · 4 = 12. [Tabelle: Vorspeise / 3 / 3; Hauptspeise / 4 / 12; Nachspeise / 2 / ?]
Schritt 2: Zu jedem davon passen 2 Nachspeisen: 12 · 2 = 24. [Tabelle: Vorspeise / 3 / 3; Hauptspeise / 4 / 12; Nachspeise / 2 / 24]
Schritt 3: Kurz mit dem Zählprinzip, Schritt für Schritt: 3 · 4 · 2 = 24 Menüs.
Typischer Fehler: 3 + 4 + 2 = 9 Menüs ist falsch. Jedes Menü hat eine Vorspeise und eine Hauptspeise und eine Nachspeise.
### Lernkarte „Reihenfolgen ohne Wiederholung“
Einstieg: Beim Sportfest laufen 6 Kinder um die Wette, aufs Podest kommen drei. Wer Erster ist, kann nicht auch Zweiter sein. Das sind Reihenfolgen ohne Wiederholung.
Regel: Bei jedem Platz wird die Auswahl um eins kleiner. 4 Kinder auf 4 Plätzen: 4 · 3 · 2 · 1 = 24.
Wörter: ohne Wiederholung: jedes Kind darf nur einmal vorkommen; Podest: das Siegerpodest mit den Plätzen 1, 2 und 3
Schritt 1: Platz 1: Alle 6 Kinder kommen infrage. [Tabelle: 1. Platz / 6; 2. Platz / ?; 3. Platz / ?]
Schritt 2: Platz 2: Der Sieger ist vergeben, es bleiben 5. [Tabelle: 1. Platz / 6; 2. Platz / 5; 3. Platz / ?]
Schritt 3: Platz 3: Es bleiben 4. [Tabelle: 1. Platz / 6; 2. Platz / 5; 3. Platz / 4]
Schritt 4: 6 · 5 · 4 = 120 mögliche Siegerpodeste.
Typischer Fehler: 6 · 6 · 6 ist falsch. Ein Kind kann nicht Erster und Zweiter zugleich sein: Jedes Mal bleibt eins weniger.
### Lernkarte „Mit dem Baumdiagramm zählen“
Einstieg: Du wirfst eine Münze dreimal. Jedes Mal fällt Kopf oder Zahl. Zeichnest du alle Möglichkeiten als Äste, entsteht ein Baumdiagramm.
Regel: Jeder Pfad vom Start bis zum Ende ist ein Ergebnis. Zähle die Pfade, die zur Frage passen.
Wörter: Stufe: ein Schritt im Baum, hier ein Wurf; Pfad: ein ganzer Weg vom Start bis zum Ende, zum Beispiel K → Z → K
Schritt 1: 1. Stufe, der erste Wurf: 2 Äste, K und Z.
Schritt 2: 2. und 3. Wurf: An jedem Ende wieder 2 Äste. [Baumdiagramm (Einrückung = Stufe):
- K
  - K
    - K
    - Z
  - Z
    - K
    - Z
- Z
  - K
    - K
    - Z
  - Z
    - K
    - Z]
Schritt 3: 2 · 2 · 2 = 8 Pfade. Gesucht ist genau zweimal K.
Schritt 4: Das passt bei KKZ, KZK und ZKK: 3 Pfade. [Baumdiagramm (Einrückung = Stufe):
- K
  - K
    - KKK
    - KKZ ✓
  - Z
    - KZK ✓
    - KZZ
- Z
  - K
    - ZKK ✓
    - ZKZ
  - Z
    - ZZK
    - ZZZ]
Typischer Fehler: Bei „genau zweimal Kopf“ nur KKZ zählen ist falsch. KZK und ZKK sind andere Pfade und zählen mit.
### Lernkarte „Zählen mit Bedingungen“
Einstieg: Ein Zahlenschloss hat drei Räder mit 0 bis 9. Eine echte dreistellige Zahl darf vorne aber keine 0 haben. So eine Einschränkung heißt Bedingung.
Regel: Beginne mit dem Schritt mit der stärksten Einschränkung. Zähle für jeden Schritt, was übrig bleibt.
Wörter: Bedingung: eine Vorgabe, die die Auswahl einschränkt; dreistellige Zahl: eine Zahl von 100 bis 999
Schritt 1: Fang bei der Stelle mit Bedingung an: Hunderter nicht 0, also 9. [Tabelle: Hunderter / 9; Zehner / ?; Einer / ?]
Schritt 2: Zehner und Einer: je 10 Möglichkeiten. [Tabelle: Hunderter / 9; Zehner / 10; Einer / 10]
Schritt 3: 9 · 10 · 10 = 900 dreistellige Zahlen.
Typischer Fehler: 10 · 10 · 10 = 1 000 ist falsch. 047 ist keine dreistellige Zahl: Vorne gibt es nur 9 Möglichkeiten.
### Lernkarte „Wann passt das Zählprinzip?“
Einstieg: Nach dem Spiel geben sich 5 Kinder gegenseitig die Hand. Jedes schüttelt 4 Hände, aber sind das 5 · 4 = 20 Handschläge? Das Zählprinzip stößt hier an Grenzen.
Regel: Ist die Reihenfolge egal, zählt das Zählprinzip doppelt. Dann durch 2 teilen oder alles auflisten.
Wörter: Reihenfolge egal: A–B und B–A sind dasselbe, wie beim Händeschütteln; doppelt gezählt: dieselbe Möglichkeit wurde zweimal mitgezählt
Schritt 1: Kind A gibt 4 Kindern die Hand. [Linien: A – B; A – C; A – D; A – E]
Schritt 2: 5 · 4 = 20 zählt A–B und B–A. Reihenfolge egal: derselbe Handschlag.
Schritt 3: Jeder ist doppelt gezählt: 20 : 2 = 10 Handschläge. [Linien: A – B; A – C; A – D; A – E; B – C; B – D; B – E; C – D; C – E; D – E]
Typischer Fehler: 5 · 4 = 20 Handschläge ist falsch. Gibt A der B die Hand, ist das derselbe Handschlag wie B mit A.
### Lernkarte „Zählaussagen prüfen“
Einstieg: Jemand sagt: Aus 1, 2 und 3 gibt es 9 zweistellige Zahlen ohne doppelte Ziffer. Ob das stimmt, hängt an „ohne doppelt“. Solche Zählaussagen prüfst du durch Auflisten.
Regel: Frag dich: Wiederholung erlaubt? Reihenfolge wichtig? Nacheinander wählen heißt mal. Kleine Fälle kannst du auflisten.
Wörter: Zählaussage: eine Behauptung über eine Anzahl von Möglichkeiten; auflisten: alle Möglichkeiten einzeln aufschreiben
Schritt 1: Erste Stelle: 3 Möglichkeiten. Zweite Stelle: nur noch 2.
Schritt 2: Zählprinzip: 3 · 2 = 6.
Schritt 3: Auflisten bestätigt es: 12, 13, 21, 23, 31, 32. [Tabelle: 1 / – / 12 / 13; 2 / 21 / – / 23; 3 / 31 / 32 / –]
Schritt 4: 6 statt 9: Die Aussage ist falsch.
Typischer Fehler: Nicht auf „ohne doppelt“ achten. Mit Wiederholung sind es 3 · 3 = 9. Ohne sind es nur 3 · 2 = 6.

## Aufgabe VT5-031
Welche dieser Aussagen über das Zählen stimmt?
A) Aus 5 Kindern werden ein Sprecher und ein Stellvertreter gewählt: Das sind 10 Möglichkeiten.
B) Aus den Ziffern 1, 2, 3 gibt es 6 zweistellige Zahlen, auch wenn eine Ziffer doppelt vorkommen darf.
C) 5 Kinder geben sich alle einmal die Hand: Das sind 10 Handschläge.
D) 5 Kinder können sich auf 25 Arten in eine Reihe stellen.
Antwort: ein Buchstabe

## Aufgabe VT5-032
Aus den Ziffern 1, 2, 3, 4 werden dreistellige Zahlen gebildet. Jede Ziffer darf höchstens einmal vorkommen. Ein Kind zählt sie.
Zeile 1: Erste Stelle: 4 Möglichkeiten.
Zeile 2: Zweite Stelle: auch 4 Möglichkeiten.
Zeile 3: Dritte Stelle: 2 Möglichkeiten.
Zeile 4: 4 · 4 · 2 = 32 Zahlen.
In welcher Zeile steckt der erste Fehler, und wie viele Zahlen sind es richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ Zahlen  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-033
Tom sagt: „Aus 3 Kindern gibt es gleich viele Möglichkeiten, ein Paar zu wählen, wie Platz 1 und Platz 2 zu vergeben.“ Beim Paar ist die Reihenfolge egal, bei den Plätzen nicht. Stimmt Toms Satz?
A) Ja, denn Paare und Plätze sind dasselbe, nur anders genannt.
B) Nein, denn Paare gibt es 6, aber für Platz 1 und Platz 2 gibt es nur 3 Möglichkeiten.
C) Ja, denn in beiden Fällen sind es 3 · 2 = 6 Möglichkeiten.
D) Nein, denn Paare gibt es 3, aber für Platz 1 und Platz 2 gibt es 6 Möglichkeiten.
Antwort: ein Buchstabe

## Aufgabe VT5-034
Ben sagt: „Aus den Ziffern 1, 2, 3, 4 gibt es 16 zweistellige Zahlen ohne doppelte Ziffer.“ Wie viele sind es richtig? Und wie viele sind es, wenn eine Ziffer doppelt vorkommen darf?
Felder zum Ausfüllen: Ohne doppelte Ziffer: □ Zahlen, mit doppelten Ziffern: □ Zahlen  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-035
Welche Zählaufgabe passt zur Rechnung 4 · 3 · 2?
A) Eine Münze wird 4-mal geworfen und alles aufgeschrieben.
B) Ein Zahlenschloss hat 3 Rädchen, jedes mit 0 bis 9.
C) Aus 4 Kindern werden die Plätze 1, 2 und 3 vergeben.
D) 4 Kinder geben sich alle einmal die Hand, keines doppelt.
Antwort: ein Buchstabe
