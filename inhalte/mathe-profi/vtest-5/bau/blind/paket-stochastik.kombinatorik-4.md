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

## Aufgabe VT5-002
Zahlen aus den Ziffern 1, 2, 3 haben zwei Stellen. Eine Ziffer darf doppelt vorkommen, zum Beispiel 22. Ein Kind schreibt alle Zahlen auf. In welcher Zeile steckt der erste Fehler, und wie viele Zahlen sind es richtig?
[Tabelle: Zeile / Das Kind schreibt; 1 / Mit 1 vorn: 11, 12, 13.; 2 / Mit 2 vorn: 21, 22, 23.; 3 / Mit 3 vorn: 31, 32.; 4 / Das sind 8 Zahlen.]
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ Zahlen  (Hinweis: Je Feld eine ganze Zahl.)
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

## Aufgabe VT5-007
Eine Pizza bekommt einen Teig (2 Sorten), einen Käse (4 Sorten) und einen Belag (3 Sorten). Ein Kind zählt die Pizzen. In welcher Zeile steckt der erste Fehler, und wie viele Pizzen sind es richtig?
[Tabelle: Zeile / Das Kind schreibt; 1 / Teig: 2 Möglichkeiten.; 2 / Dazu der Käse: 2 · 4 = 8.; 3 / Dazu der Belag: 8 + 3 = 11.; 4 / Es gibt 11 verschiedene Pizzen.]
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ Pizzen  (Hinweis: Je Feld eine ganze Zahl.)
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

## Aufgabe VT5-012
Aus 6 Kindern werden die Plätze 1, 2 und 3 vergeben, jedes Kind bekommt höchstens einen Platz. Ein Kind zählt die Möglichkeiten. In welcher Zeile steckt der erste Fehler, und wie viele Möglichkeiten sind es richtig?
[Tabelle: Zeile / Das Kind schreibt; 1 / Für Platz 1 kommen alle 6 Kinder infrage.; 2 / Für Platz 2 bleiben 5 Kinder.; 3 / Für Platz 3 bleiben wieder 5 Kinder.; 4 / 6 · 5 · 5 = 150 Möglichkeiten.]
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ Möglichkeiten  (Hinweis: Je Feld eine ganze Zahl.)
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

## Aufgabe VT5-017
Drei Karten (1, 2, 3) liegen verdeckt. Du ziehst zwei Karten nacheinander. Die erste Karte legst du nicht zurück. Erst 1, dann 2 ist etwas anderes als erst 2, dann 1. Ein Kind zählt die Möglichkeiten. In welcher Zeile steckt der erste Fehler, und wie viele Möglichkeiten sind es richtig?
[Tabelle: Zeile / Das Kind schreibt; 1 / Für die erste Karte gibt es 3 Möglichkeiten.; 2 / Für die zweite Karte gibt es wieder 3 Möglichkeiten.; 3 / 3 · 3 = 9.; 4 / Es gibt 9 Möglichkeiten.]
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ Möglichkeiten  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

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

## Aufgabe VT5-022
Eine vierstellige Zahl ist eine Zahl von 1 000 bis 9 999. Ein Kind zählt, wie viele es gibt. In welcher Zeile steckt der erste Fehler, und wie viele vierstellige Zahlen gibt es richtig?
[Tabelle: Zeile / Das Kind schreibt; 1 / Die Zahl hat vier Stellen: Tausender bis Einer.; 2 / Der Tausender: jede Ziffer 0 bis 9, 10 Möglichkeiten.; 3 / Hunderter, Zehner und Einer haben je 10 Möglichkeiten.; 4 / 10 · 10 · 10 · 10 = 10 000 vierstellige Zahlen.]
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ Zahlen  (Hinweis: Je Feld eine ganze Zahl.)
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
In einem Schachklub spielt jedes Mitglied genau eine Partie gegen jedes andere Mitglied. Insgesamt werden 28 Partien gespielt. Wie viele Mitglieder hat der Klub? Wie viele Partien kämen dazu, wenn zwei Mitglieder mehr mitspielen würden?
Felder zum Ausfüllen: Mitglieder: □, zusätzliche Partien: □  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-027
6 Mannschaften spielen. Jede spielt genau einmal gegen jede andere. Ein Kind zählt die Spiele. In welcher Zeile steckt der erste Fehler, und wie viele Spiele sind es richtig?
[Tabelle: Zeile / Das Kind schreibt; 1 / Jede Mannschaft spielt gegen 5 andere.; 2 / Das sind 6 · 5 = 30.; 3 / Jedes Spiel ist doppelt gezählt (A–B und B–A).; 4 / Also teilt man 30 durch 3.]
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ Spiele  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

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

## Aufgabe VT5-032
Aus den Ziffern 1, 2, 3, 4 werden dreistellige Zahlen gebildet. Jede Ziffer darf höchstens einmal vorkommen. Ein Kind zählt sie. In welcher Zeile steckt der erste Fehler, und wie viele Zahlen sind es richtig?
[Tabelle: Zeile / Das Kind schreibt; 1 / Erste Stelle: 4 Möglichkeiten.; 2 / Zweite Stelle: auch 4 Möglichkeiten.; 3 / Dritte Stelle: 2 Möglichkeiten.; 4 / 4 · 4 · 2 = 32 Zahlen.]
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ Zahlen  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder
