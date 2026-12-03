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
Mira hat 3 Hosen und 4 T-Shirts. Ein Outfit ist eine Hose mit einem T-Shirt. Mira verschenkt genau zwei Teile: zwei Hosen, zwei T-Shirts oder eine Hose und ein T-Shirt. Sie kann frei wählen. Um wie viele Outfits unterscheidet sich das größtmögliche Ergebnis vom kleinstmöglichen Ergebnis der übrig bleibenden Outfits?
Antwort: eine Zahl

## Aufgabe VT5-005
Ein roter und ein blauer Würfel (jeder zeigt 1 bis 6) werden zusammen geworfen. Ein Ergebnis ist ein Paar, zum Beispiel (rot 2 | blau 5). Die Summe zählt beide Zahlen zusammen, hier 2 + 5 = 7. Wie viele Paare haben rot 6, und wie viele Paare haben die Summe 8?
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
Bei einem Zahlenschloss stellt man auf jedem Rädchen eine Ziffer ein. Der Code ist die Reihe dieser Ziffern. Ein altes Schloss hat 3 Rädchen mit den Ziffern 0 bis 9. Ein neues Schloss hat 4 Rädchen, aber nur mit den Ziffern 0 bis 5. Welches Schloss hat mehr mögliche Codes?
A) Das alte, denn 10 · 3 = 30 ist mehr als 6 · 4 = 24.
B) Das neue, denn 6 · 6 · 6 · 6 = 1 296 ist mehr als 10 · 10 · 10 = 1 000.
C) Das alte, denn bei ihm hat jedes Rädchen mehr Ziffern.
D) Das lässt sich nicht sagen, denn die Schlösser haben verschieden viele Rädchen.
Antwort: ein Buchstabe

## Aufgabe VT5-009
In einem Restaurant gibt es 3 Vorspeisen, 4 Hauptspeisen und 2 Nachspeisen, also 24 Menüs. Zu genau einer dieser drei Gruppen kommt ein neues Gericht dazu. Zu welcher Gruppe soll es kommen, damit es danach insgesamt die meisten Menüs gibt?
A) Bei den Nachspeisen, denn dann sind es 3 · 4 · 3 = 36 Menüs.
B) Bei den Hauptspeisen, denn die haben schon die meisten Gerichte.
C) Bei den Vorspeisen, denn sie kommen zuerst auf dem Tisch.
D) Bei allen gleich, denn es kommt jedes Mal ein Gericht dazu.
Antwort: ein Buchstabe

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

## Aufgabe VT5-015
In einer Klasse mit 7 Kindern werden ein Sprecher und ein Stellvertreter gewählt, es sind zwei verschiedene Kinder. Wie viele Möglichkeiten gibt es? Und wie viele, wenn zusätzlich ein Kassenwart (er verwaltet die Klassenkasse) gewählt wird, wieder ein anderes Kind?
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
Eine Münze wird 4-mal geworfen. Das Baumdiagramm hat dafür 4 Stufen. Jeder Pfad ist eine Folge aus K (Kopf) und Z (Zahl). Wie viele Pfade haben genau einmal K, und wie viele haben genau zweimal K?
Felder zum Ausfüllen: Genau einmal K: □ Pfade, genau zweimal K: □ Pfade  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-017
Drei Karten (1, 2, 3) liegen verdeckt. Du ziehst zwei Karten nacheinander. Die erste Karte legst du nicht zurück, sie bleibt draußen. Ein Kind zählt die Ziehungen.
Zeile 1: Für die erste Karte gibt es 3 Möglichkeiten.
Zeile 2: Für die zweite Karte gibt es wieder 3 Möglichkeiten.
Zeile 3: 3 · 3 = 9.
Zeile 4: Es gibt 9 Ziehungen.
In welcher Zeile steckt der erste Fehler, und wie viele Ziehungen sind es richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ Ziehungen  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-020
Ein Baumdiagramm hat 3 Stufen. Auf der ersten Stufe gibt es 2 Äste, auf der zweiten 3 Äste und auf der dritten wieder 2 Äste. Welche Geschichte passt dazu?
A) Münze werfen, eine Kugel aus 3 Kugeln ziehen, noch einmal Münze werfen.
B) Dreimal hintereinander eine Münze werfen und die Ergebnisse notieren.
C) Zweimal eine Kugel aus 3 Kugeln ziehen, danach eine Münze werfen.
D) Eine Münze werfen, danach zweimal eine Kugel aus 3 Kugeln ziehen.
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
Aus den Ziffern 0, 1, 2, 3, 4 werden dreistellige Zahlen gebildet. Jede Ziffer darf höchstens einmal vorkommen, und vorn darf keine 0 stehen. Eine Zahl ist gerade, wenn ihre letzte Ziffer 0, 2 oder 4 ist. Wie viele dieser Zahlen sind gerade?
Antwort: eine Zahl

## Aufgabe VT5-023
Aus den Ziffern 1, 2, 3, 4, 5 werden dreistellige Zahlen mit lauter verschiedenen Ziffern gebildet. Gerade Zahlen enden auf 2 oder 4. Mara rechnet für die geraden Zahlen: 5 · 4 · 2 = 40. Was stimmt?
A) Das stimmt, denn vorn gibt es 5 Ziffern, in der Mitte 4 und hinten 2 gerade Ziffern.
B) Das stimmt nicht, denn man fängt bei der letzten Stelle an: 2 · 4 · 3 = 24 Zahlen.
C) Das stimmt nicht, denn es sind 5 · 4 · 3 : 2 = 30 Zahlen, weil die Hälfte gerade ist.
D) Das stimmt nicht, denn die Bedingung ändert nichts: Es sind 5 · 4 · 3 = 60 Zahlen.
Antwort: ein Buchstabe

## Aufgabe VT5-025
Ein Fahrradschloss hat 3 Stellen, jede mit einer Ziffer von 1 bis 6. Wie viele Codes haben lauter verschiedene Ziffern? Wie viele Codes beginnen mit 2, 4 oder 6 (hier dürfen Ziffern doppelt vorkommen)?
Felder zum Ausfüllen: Lauter verschiedene Ziffern: □ Codes, Beginn mit 2, 4 oder 6: □ Codes  (Hinweis: Je Feld eine ganze Zahl.)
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

## Aufgabe VT5-029
4 Kinder: In Fall A schüttelt jedes Kind jedem anderen einmal die Hand. In Fall B malt jedes Kind für jedes andere Kind ein eigenes Bild und schenkt es ihm. Welche Aussage stimmt?
A) Beides 12, denn jedes der 4 Kinder hat 3 Partner, also 4 · 3 = 12 für beides.
B) Beides 6, denn bei Paaren teilt man durch 2, ob Hände oder Bilder.
C) Handschläge 12, Bilder 6, denn ein Handschlag braucht zwei Hände, ein Bild nicht.
D) Handschläge 6, Bilder 12, denn A–B und B–A ist ein Handschlag, aber zwei Bilder.
Antwort: ein Buchstabe
