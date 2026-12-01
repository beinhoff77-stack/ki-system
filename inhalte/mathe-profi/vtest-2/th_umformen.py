import kern
from kern import *

# Welle 1, Runde 2 (nach Vorprüfung W1 und Urteil 1222): je Lernziel 5 Aufgaben (1 Test, 2 Korrektur, 2 Sicherung).
# Kennungen VT2-029 … VT2-043. Damit die übrigen Einheiten (umformen_teil2, kreis) ihre Kennungen und die Plätze ihrer
# Auswahl-Möglichkeiten behalten, werden am Ende Zähler und Auswahl-Zähler auf den alten Stand (VT2-049, 2 gemischte
# Auswahlaufgaben) gesetzt. Zuordnung alt → neu: korrektur-nach-vorpruefung-w1.md.
ALT_ENDE = 49          # letzte Kennung der Einheit vor der Kürzung (VT2-049)
ALT_AUSWAHL = 2        # gemischte Auswahlaufgaben der Einheit vor der Kürzung (VT2-032, VT2-039)


def bauen():
    start_kennung, start_auswahl = kern.ZAEHLER[0], kern._AUSW[0]
    einheit('terme.umformen')
    LP = 'M7 1 (Terme)'
    # ---------------- zusammenfassen ----------------
    lz = 'zusammenfassen'
    Z(lz, 'korrektur', 'transfer', 'anwenden', 2, LP,
      'Ein Rechteck hat die Seitenlängen (3x + 2) cm und (x + 6) cm. Ein Quadrat hat die Seitenlänge (2x + a) cm. Für den Umfang zählt man alle vier Seitenlängen zusammen. Beide Figuren haben für jede positive Zahl x denselben Umfang. Welche Zahl ist a?',
      4, '16 : 4',
      [(16, '2 · (2 + 6)', 'den Teil ohne x (16) des Rechtecksumfangs als a eingetragen, ohne durch 4 zu teilen'),
       (8, '2 + 6', 'nur die Zahlen der beiden Rechteckseiten addiert'),
       (2, '8 : 4', 'die Zahl 8 vor x durch 4 geteilt statt den Teil ohne x')],
      'Umfang des Rechtecks: 2 · ((3x + 2) + (x + 6)) = 2 · (4x + 8) = 8x + 16. Umfang des Quadrats: 4 · (2x + a) = 8x + 4a. Die x-Glieder stimmen schon überein; beide Umfänge sind für jedes positive x gleich, wenn auch 4a = 16 gilt, also a = 4. '
      'Für positive x sind dann alle Seitenlängen positiv (das Quadrat hat die Seite 2x + 4).',
      'Die Übungen fassen gegebene Terme zusammen; hier müssen zwei Umfänge als Terme aufgestellt, zusammengefasst und für jedes positive x gleichgesetzt werden.')
    A(lz, 'korrektur', 'fehler', 'fehler_detektiv', 2, LP,
      'Tim fasst 6x − 4y + 2x + 5y zusammen. Zeile 1: Gleichartig sind 6x und 2x sowie −4y und 5y. Zeile 2: Für die x-Glieder gilt 6x + 2x = 8x. Zeile 3: Für die y-Glieder gilt −4y + 5y = −9y. Zeile 4: Also ist 6x − 4y + 2x + 5y = 8x − 9y. In welcher Zeile steckt der erste Fehler, und warum?',
      ['In Zeile 1, weil man x-Glieder und y-Glieder ebenfalls immer miteinander zusammenfassen darf.',
       'In Zeile 2, weil 6x + 2x = 8x nicht gilt, wenn im Term dazwischen noch y-Glieder stehen.',
       'In Zeile 3, weil −4y + 5y = 1y = y ist und Tim 4 und 5 addiert hat, statt sie zu verrechnen.',
       'In Zeile 4, weil im Ergebnis außer dem x-Glied kein weiteres Glied mehr stehen darf.'], 2,
      {0: 'Glaubt, alle Variablen seien gleichartig; gleichartig sind nur Glieder mit demselben Buchstabenteil.',
       1: 'Meint, die Reihenfolge im Term verbiete das Zusammenfassen; die Glieder dürfen vertauscht werden.',
       3: 'Meint, ein Ergebnis dürfe nur eine Variable enthalten; 8x und y-Glieder bleiben getrennt stehen.'},
      'Zeile 1 und 2 stimmen. In Zeile 3 gilt −4y + 5y = (−4 + 5)y = y. Das richtige Ergebnis ist 8x + y.',
      'Fehler-Detektiv mit Begründung; die Übungen enthalten keine Rechnung zum Prüfen.')
    L(lz, 'test', 'darstellung', None, 3, LP,
      'Im Term 3x² + 5x − 2 bedeutet x² dasselbe wie x · x und ist eine eigene Sorte: x²-Glieder sind nur zueinander gleichartig, nicht zu x-Gliedern. Zum Term wird genau ein weiteres Glied addiert: entweder a · x² oder a · x oder eine Zahl a (a ist eine ganze Zahl, aber nicht 0). Danach wird zusammengefasst. Wie viele Glieder kann das Ergebnis mindestens haben, und wie viele höchstens?',
      'mindestens □ Glieder, höchstens □ Glieder', [2, 3], ['3 − 1', '3'],
      [(1, 3, '3', 'übersehen, dass sich ein Glied ganz aufheben kann, zum Beispiel mit −3x²'),
       (1, 1, '3 − 2', 'gemeint, das neue Glied könne zwei Glieder auf einmal aufheben'),
       (2, 4, '3 + 1', 'das neue Glied als eigenes Glied gezählt, obwohl es mit einem gleichartigen Glied zusammengefasst wird')],
      'Jedes mögliche neue Glied ist gleichartig zu einem der drei vorhandenen (x²-Glied, x-Glied, Zahl) und wird mit ihm zusammengefasst; eine neue Art kommt nicht dazu. Also höchstens 3 Glieder. '
      'Ist das neue Glied genau das Gegenteil eines vorhandenen (−3x², −5x oder +2), hebt sich dieses Glied auf, zum Beispiel 3x² + 5x − 2 − 3x² = 5x − 2: 2 Glieder. Weniger geht nicht, weil nur ein Glied verändert wird.',
      'Die Übungen fassen gegebene Terme zusammen; hier wird über alle Möglichkeiten überlegt, was ein einziges gleichartiges Glied am Ergebnis ändern kann.')
    Z(lz, 'sicherung', 'parameter', None, 2, LP,
      'Im Term 6x + 4 − 2x + 1 wird das Glied −2x durch das Glied +2x ersetzt; alles andere bleibt. Um wie viel ändert sich dadurch der Wert des Terms für x = 25?',
      100, '4 · 25',
      [(4, '2 + 2', 'nur die Zahlen vor x verglichen und x = 25 nicht berücksichtigt'),
       (50, '2 · 25', 'nur das Wegfallen von −2x gezählt, nicht das Hinzukommen von +2x'),
       (0, '0', 'gemeint, ein Glied in der Mitte des Terms verändere den Wert nicht')],
      'Statt −2x steht jetzt +2x: Das Glied −2x fällt weg (der Wert wird um 2x größer), und +2x kommt dazu (noch einmal 2x). Zusammen wird der Wert um 4x größer, für x = 25 also um 4 · 25 = 100. '
      'Probe: vorher 6x − 2x + 5 = 4x + 5 = 105, nachher 6x + 2x + 5 = 8x + 5 = 205.',
      'Die Übungen fassen gegebene Terme zusammen; hier wird ohne ganzes Ausrechnen die Wirkung eines einzigen geänderten Glieds auf den Wert erschlossen.')
    Z(lz, 'sicherung', 'parameter', None, 2, LP,
      'Gegeben ist der Term 7a − 2b + 3 − 4a + 5b − a. Die Zahl a wird um 1 größer, gleichzeitig wird die Zahl b um 1 kleiner. Um wie viel wird der Wert des Terms dadurch kleiner?',
      1, '3 − 2',
      [(5, '2 + 3', 'beide Änderungen addiert, statt die Zunahme durch a gegen die Abnahme durch b zu verrechnen'),
       (3, '3', 'nur die Änderung durch b betrachtet'),
       (0, '3 − 3', 'beim Zusammenfassen das −a vergessen (3a statt 2a); dann heben sich die Änderungen scheinbar auf')],
      'Zusammengefasst: 7a − 4a − a = 2a und −2b + 5b = 3b, also 2a + 3b + 3. Wird a um 1 größer, wächst 2a um 2. Wird b um 1 kleiner, sinkt 3b um 3. Insgesamt + 2 − 3 = −1: Der Wert wird um 1 kleiner, ganz gleich, welche Zahlen a und b vorher waren.',
      'Die Übungen fassen Terme zusammen und setzen Zahlen ein; hier wird aus den Zahlen vor den Variablen abgelesen, wie sich der Wert bei einer Änderung verhält.')

    # ---------------- minusklammer ----------------
    lz = 'minusklammer'
    Z(lz, 'sicherung', 'rueckwaerts', None, 2, LP,
      'Tim löst Minusklammern falsch auf: Er kehrt nur das Vorzeichen des ersten Glieds in der Klammer um, beim zweiten Glied lässt er das Vorzeichen stehen. So wird bei ihm aus 20 − (x − 5) der Term 20 − x − 5. Beim Term 40 − (3x − a) ist Tims Ergebnis für jede Zahl x um 18 kleiner als das richtige; a ist eine positive Zahl. Welche Zahl ist a?',
      9, '18 : 2',
      [(18, '18', 'den Unterschied selbst als a genommen'),
       (6, '18 : 3', 'den Unterschied durch die 3 vor x geteilt'),
       (36, '2 · 18', 'den Unterschied verdoppelt statt halbiert'),
       (22, '40 − 18', 'die 18 von der 40 abgezogen')],
      'Richtig ist 40 − (3x − a) = 40 − 3x + a. Tim schreibt 40 − 3x − a. Das x-Glied ist bei beiden gleich; der Unterschied steckt nur im letzten Glied: +a gegen −a, das sind 2 · a. Aus 2 · a = 18 folgt a = 9. '
      'Probe mit x = 1: richtig 40 − (3 − 9) = 46, bei Tim 40 − 3 − 9 = 28, Unterschied 18.',
      'Die Übungen lösen Klammern richtig auf oder beurteilen eine falsche Umformung; hier wird aus der Wirkung einer falschen Regel rückwärts auf eine Zahl in der Klammer geschlossen.')
    L(lz, 'korrektur', 'fehler', 'fehler_detektiv', 2, LP,
      'Mia löst auf: 12 + (2x − 1) − (−3x + 4). Zeile 1: 12 + (2x − 1) = 12 + 2x − 1. Zeile 2: − (−3x + 4) = − 3x − 4. Zeile 3: Zusammen 12 + 2x − 1 − 3x − 4 = −x + 7. In welcher Zeile steckt der erste Fehler, und wie lautet das richtige Ergebnis?',
      'Fehler in Zeile □, richtig: □x + □', [2, 5, 7], ['2', '2 + 3', '12 − 1 − 4'],
      [(2, -1, '2 − 3', 'wie Mia das Minus vor −3x nicht umgekehrt: 2x − 3x = −x'),
       (1, 3, '3', 'den Folgefehler in Zeile 3 für den ersten Fehler gehalten'),
       (1, 1, '1', 'Zeile 1 für falsch gehalten, obwohl bei einem Plus vor der Klammer die Vorzeichen bleiben'),
       (3, 15, '12 − 1 + 4', 'auch die 4 aus der Minusklammer mit Plus gerechnet, statt ihr Vorzeichen umzukehren')],
      'Zeile 1 stimmt: Steht ein Plus vor der Klammer, bleiben die Vorzeichen. In Zeile 2 kehrt das Minus vor der Klammer jedes Vorzeichen in der Klammer um, auch das Minus vor 3x: − (−3x + 4) = + 3x − 4. '
      'Dann ist 12 + 2x − 1 + 3x − 4 = 5x + 7.',
      'Fehler-Detektiv in einer Minusklammer, deren erstes Glied schon ein Minus trägt; die Übungen haben in der Minusklammer vorn ein positives Glied.')
    A(lz, 'korrektur', 'darstellung', None, 2, LP,
      'Lisa hat 50 €. Ihr Einkauf kostet x €; an der Kasse werden davon 3 € Pfand für zurückgegebene Flaschen abgezogen. Ben schreibt für das Geld, das Lisa danach noch hat, den Term 50 − x − 3, Mia schreibt 50 − (x − 3). Welche Aussage stimmt?',
      ['Mia hat recht, denn Lisa zahlt x − 3 €, und durch das Pfand bleibt ihr mehr Geld übrig.',
       'Ben hat recht, denn das Pfand ist ebenfalls ein Betrag, der von Lisas 50 € abgeht.',
       'Beide haben recht, denn es ist egal, ob man um x − 3 eine Klammer schreibt oder nicht.',
       'Keiner hat recht, denn Lisa hat nach dem Einkauf 50 − x €, und das Pfand ändert daran nichts.'], 0,
      {1: 'Das Pfand wird vom Preis abgezogen, Lisa zahlt also weniger; Bens Term zieht die 3 € zusätzlich ab.',
       2: 'Die Klammer ändert das Vorzeichen der 3: 50 − (x − 3) = 50 − x + 3, das ist nicht 50 − x − 3.',
       3: 'Das Pfand senkt den Betrag, den Lisa zahlt; also hat sie danach mehr als 50 − x €.'},
      'Lisa zahlt den Preis minus Pfand, also (x − 3) €. Dieser ganze Betrag geht von 50 € ab: 50 − (x − 3) = 50 − x + 3 = 53 − x. Ben zieht die 3 € zusätzlich ab, als wäre das Pfand eine weitere Ausgabe. '
      'Beispiel x = 20: Lisa zahlt 17 € und hat danach 33 € (Mias Term: 50 − 17 = 33), Bens Term ergibt nur 27.',
      'Die Übungen rechnen mit fertigen Geld-Termen; hier muss man entscheiden, welcher Term die Sachlage beschreibt, und dabei die Wirkung der Minusklammer deuten.')
    L(lz, 'sicherung', 'transfer', None, 2, LP,
      'Aus dem Term T1 = x − 1 entsteht der nächste Term, indem man ihn in eine Klammer setzt und „x −“ davorschreibt: T2 = x − (x − 1), T3 = x − (x − (x − 1)), und so weiter. Welchen Wert haben T10 und T11 für x = 50?',
      'T10: □; T11: □', [1, 49], ['50 − 49', '50 − 1'],
      [(1, 49, '50 − 1', 'gerade und ungerade Nummern verwechselt: T10 hat wie T2 den Wert 1'),
       (1, 0, '50 − 50', 'gemeint, bei so vielen x hebe sich alles auf und es bleibe 0'),
       (2, 1, '50 − 49', 'gerade und ungerade Nummern verwechselt: T11 hat wie T1 den Wert x − 1'),
       (2, 51, '50 + 1', 'beim Auflösen die 1 mit dem falschen Vorzeichen genommen: x + 1 statt x − 1')],
      'T2 = x − (x − 1) = x − x + 1 = 1. T3 = x − T2 = x − 1, also wieder T1. T4 = x − T3 = 1, und so weiter: Jede gerade Nummer ergibt 1, jede ungerade x − 1. Also T10 = 1 und T11 = x − 1 = 49 für x = 50.',
      'Die Übungen lösen höchstens doppelt geschachtelte Klammern auf; hier wird ein Muster aus immer neuen Minusklammern erkannt und fortgesetzt.')
    # Nachbesserung Welle 1 (Blindlösung): bisher „Wie viele verschiedene Werte kann 20 − (a − b) annehmen“ (Zählaufgabe mit 38 Werten) – prüfte Zählen statt Minusklammer.
    # Jetzt: größter und kleinster Wert; man muss sehen, dass b nach dem Auflösen mit Plus wirkt und a mit Minus.
    L(lz, 'test', 'transfer', None, 3, LP,
      'Für a und b darf man jede ganze Zahl von 1 bis 20 einsetzen, auch zweimal dieselbe. Welches ist der größte Wert, und welches der kleinste Wert, den der Term 20 − (a − b) annehmen kann?',
      'größter Wert: □; kleinster Wert: □', [39, 1], ['20 − (1 − 20)', '20 − (20 − 1)'],
      [(1, 20, '20 − (1 − 1)', 'gemeint, a und b müssten beide möglichst klein sein, damit wenig abgezogen wird'),
       (1, 18, '20 − 1 − 1', 'die Klammer als 20 − a − b aufgelöst und dann a und b möglichst klein gewählt'),
       (2, -20, '20 − 20 − 20', 'die Klammer als 20 − a − b aufgelöst und dann a und b möglichst groß gewählt'),
       (2, 0, '20 − 20', 'gemeint, der kleinste Wert entstehe, wenn man von 20 genau 20 abzieht')],
      'Minus vor der Klammer: jedes Vorzeichen in der Klammer wechselt. 20 − (a − b) = 20 − a + b. Der Wert wird also größer, je größer b und je kleiner a ist. '
      'Größter Wert: a = 1 und b = 20 gibt 20 − 1 + 20 = 39. Kleinster Wert: a = 20 und b = 1 gibt 20 − 20 + 1 = 1. Probe: 20 − (1 − 20) = 20 − (−19) = 39 und 20 − (20 − 1) = 20 − 19 = 1.',
      'Die Übungen lösen eine Klammer für gegebene Zahlen auf; hier muss man am aufgelösten Term ablesen, in welche Richtung a und b den Wert verändern, und daraus größten und kleinsten Wert bestimmen, ohne Paare durchzuprobieren.')
    # ---------------- aequivalenz ----------------
    lz = 'aequivalenz'
    A(lz, 'test', 'begruenden', None, 3, LP,
      'Zwei Terme haben beide die Form a · x + b (a und b stehen jeweils für feste Zahlen, zum Beispiel 3x + 5 oder 2x − 1). Sie haben für x = 0 denselben Wert und auch für x = 1 denselben Wert. Welche Aussage stimmt?',
      ['Sie sind äquivalent, denn x = 0 zeigt, dass die Zahlen b gleich sind, und x = 1 dann, dass auch die a gleich sind.',
       'Das weiß man nicht, denn trotz der beiden Übereinstimmungen könnten die Zahlen a noch verschieden sein.',
       'Sie sind nicht äquivalent, denn äquivalente Terme müssen auch genau gleich aussehen.',
       'Sie haben für x = 2 sicher verschiedene Werte, denn nach zwei Übereinstimmungen müssen sich solche Terme unterscheiden.'], 0,
      {1: 'Bei Termen der Form a · x + b genügen zwei Zahlen: x = 0 liefert b, x = 1 liefert a + b und damit auch a.',
       2: 'Sind a und b bei beiden Termen gleich, stimmen die Werte für jede Zahl überein, nicht nur für 0 und 1.',
       3: 'Äquivalente Terme stimmen für jede Zahl überein, auch nach zwei Übereinstimmungen; hier sind die Terme äquivalent.'},
      'Für x = 0 hat a · x + b den Wert b. Gleiche Werte bei x = 0 heißen also: Beide Terme haben dasselbe b. Für x = 1 hat der Term den Wert a + b; sind diese Werte gleich und ist b gleich, muss auch a gleich sein. '
      'Dann sind es dieselben Terme, also äquivalent. Vorsicht: Das gilt nur, weil beide die Form a · x + b haben. x² und 3x − 2 haben zum Beispiel für x = 1 und x = 2 denselben Wert und sind trotzdem nicht äquivalent.',
      'Die Übungen zeigen, dass ein einzelnes Beispiel keine Äquivalenz beweist; hier wird begründet, warum bei Termen der Form a · x + b zwei Einsetzungen doch genügen.')
    A(lz, 'korrektur', 'darstellung', None, 2, LP,
      'Aus Streichhölzern werden Quadrate gelegt; jede Seite eines Quadrats ist ein Holz. Bei Figur n liegen n Quadrate nebeneinander in einer Reihe. Zwei Nachbarquadrate teilen sich die Seite zwischen ihnen, dort liegt nur ein Holz. So hat Figur 1 vier Hölzer und Figur 2 sieben Hölzer. Mia hat die Hölzer von Figur n von links nach rechts gezählt und dafür den Term 4 + 3 · (n − 1) aufgeschrieben, ohne ihn umzuformen. Wofür stehen in Mias Zählung die 4 und das 3 · (n − 1)?',
      ['Die 4 sind die Hölzer des ersten Quadrats, 3 · (n − 1) sind je 3 neue Hölzer für die übrigen n − 1 Quadrate.',
       'Die 4 sind die Hölzer jedes Quadrats, 3 · (n − 1) sind die gemeinsamen Hölzer, die Mia danach wieder abzieht.',
       'Die 4 sind die vier Ecken der ganzen Figur, 3 · (n − 1) sind die Hölzer oben und unten.',
       'Die 4 sind die Hölzer an den beiden Enden der Reihe, 3 · (n − 1) sind die Hölzer, die den Quadraten dazwischen fehlen.'], 0,
      {1: 'Im Term wird 3 · (n − 1) addiert, nicht abgezogen, und gemeinsame Hölzer gibt es nur n − 1, nicht 3 · (n − 1).',
       2: 'Ecken sind keine Hölzer. Oben und unten liegen je n Hölzer, zusammen 2n; 2n und 3 · (n − 1) zählen unterschiedliche Hölzer, bei Figur 4 ergeben sie 8 und 9.',
       3: 'An den Enden stehen nur 2 senkrechte Hölzer, und den Quadraten fehlt nichts; 3 · (n − 1) wird zu den 4 Hölzern des ersten Quadrats dazugezählt.'},
      'In 4 + 3 · (n − 1) steht die 4 einzeln, und 3 wird (n − 1)-mal genommen: erst ein ganzes Quadrat mit 4 Hölzern, dann kommen zu jedem der n − 1 weiteren Quadrate drei neue Hölzer (oben, unten und rechts; das linke teilt es mit dem Nachbarn). '
      'Probe: Figur 2 hat 4 + 3 = 7 Hölzer.',
      'Die Übungen prüfen, ob zwei Zählterme äquivalent sind; hier wird umgekehrt aus dem Aufbau eines Terms die Zählweise gedeutet.')
    A(lz, 'korrektur', 'begruenden', None, 2, LP,
      'Die Terme A und B sind äquivalent. In beiden Termen wird jedes x durch 2x ersetzt (zum Beispiel wird aus 3x + 1 dann 3 · 2x + 1). Welche Aussage über die beiden neuen Terme stimmt?',
      ['Sie sind wieder äquivalent, denn A und B haben für jede Zahl denselben Wert, also auch für das Doppelte jeder Zahl.',
       'Sie sind nicht mehr äquivalent, denn das Ersetzen wirkt in zwei verschiedenen Termen verschieden stark.',
       'Sie sind nur äquivalent, wenn A und B kein Glied ohne x haben, denn sonst passt das Verdoppeln nicht zusammen.',
       'Sie sind erst äquivalent, wenn man auch die Glieder ohne x verdoppelt, denn alle Teile müssen gleich behandelt werden.'], 0,
      {1: 'Äquivalente Terme haben für jede Zahl denselben Wert; setzt man in beide dieselbe Zahl 2x ein, kommt wieder in beiden dasselbe heraus.',
       2: 'Auch mit einem Glied ohne x bleibt es äquivalent: 2(x + 3) und 2x + 6 werden zu 2(2x + 3) und 4x + 6, beide 4x + 6.',
       3: 'Die Glieder ohne x bleiben, wie sie sind; trotzdem sind die neuen Terme äquivalent, zum Beispiel 4x + 6 und 2(2x + 3).'},
      'Äquivalent heißt: Für jede Zahl, die man für x einsetzt, haben A und B denselben Wert. Ersetzt man x durch 2x, setzt man für jede Zahl t in Wahrheit 2t in A und B ein – und dort stimmen A und B ja überein. '
      'Beispiel: 2(x + 3) und 2x + 6 werden zu 2(2x + 3) und 4x + 6, und beide sind 4x + 6.',
      'Die Übungen prüfen zwei feste Terme; hier wird aus der Bedeutung von „äquivalent“ geschlossen, ohne die Terme zu kennen.')
    A(lz, 'sicherung', 'begruenden', None, 3, LP,
      'Gegeben sind die Terme a · x + 9 und 2x + b; a und b sind feste Zahlen. Welche Aussage stimmt?',
      ['Ist a = 2 und b nicht 9, so haben die beiden Terme für keine Zahl x denselben Wert.',
       'Ist a nicht 2 und b = 9, so haben die beiden Terme für jede Zahl x denselben Wert.',
       'Ist a = 2 und b = 9, so haben die beiden Terme für genau eine Zahl x denselben Wert.',
       'Ist a nicht 2 und b nicht 9, so haben die beiden Terme für keine Zahl x denselben Wert.'], 0,
      {1: 'Gleiche Glieder ohne x genügen nicht: Für x = 0 haben beide den Wert 9, für jede andere Zahl unterscheiden sie sich, wenn a nicht 2 ist.',
       2: 'Bei a = 2 und b = 9 sind es dieselben Terme; sie stimmen für jede Zahl x überein, nicht nur für eine.',
       3: 'Bei verschiedenen Zahlen vor x gibt es genau eine Stelle, an der beide Werte gleich sind, zum Beispiel a = 3, b = 4: 3x + 9 = 2x + 4 für x = −5.'},
      'Der Unterschied der Terme ist (a · x + 9) − (2x + b) = (a − 2) · x + (9 − b). Ist a = 2, fällt das x weg, und der Unterschied ist immer 9 − b: für b = 9 immer 0 (äquivalent), für b nicht 9 nie 0 (keine Übereinstimmung). '
      'Ist a nicht 2, ändert sich der Unterschied mit x und ist an genau einer Stelle 0.',
      'Die Übungen suchen eine einzelne Übereinstimmung oder prüfen zwei feste Terme; hier werden alle Fälle (keine, genau eine, jede Zahl) nach den Zahlen vor x und den Zahlgliedern unterschieden.')
    Z(lz, 'sicherung', 'darstellung', None, 2, LP,
      'Anna schreibt sechs Terme auf: A = 2(x + 3), B = 2x + 6, C = 3(x + 2) − x, D = 5x − 2(x + 1), E = 3x − 2, F = 3x + 2. Zwei Terme bilden ein äquivalentes Paar, wenn sie für jede Zahl x denselben Wert haben (zum Beispiel A und B). Wie viele solche Paare gibt es insgesamt? Jedes Paar wird nur einmal gezählt.',
      4, '3 + 1',
      [(3, '3', 'nur die Gruppe A, B, C gezählt, das Paar D und E vergessen'),
       (15, '6 · 5 : 2', 'alle Paare aus sechs Termen gezählt'),
       (2, '1 + 1', 'nur die Paare A–B und D–E gezählt, C übersehen'),
       (5, '3 + 1 + 1', 'F mit E als Paar mitgezählt, weil 3x + 2 und 3x − 2 „fast gleich“ aussehen')],
      'Zusammengefasst: A = 2x + 6, B = 2x + 6, C = 3x + 6 − x = 2x + 6, D = 5x − 2x − 2 = 3x − 2, E = 3x − 2, F = 3x + 2. A, B und C sind äquivalent (3 Paare), D und E sind äquivalent (1 Paar), F ist zu keinem äquivalent. Zusammen 3 + 1 = 4 Paare.',
      'Die Übungen prüfen zwei Terme gegeneinander; hier werden sechs Terme vereinfacht, in Gruppen äquivalenter Terme eingeordnet und die Paare gezählt.')

    # Zähler auf den alten Stand setzen (die folgenden Einheiten bleiben unverändert)
    gemischt = kern._AUSW[0] - start_auswahl
    assert kern.ZAEHLER[0] <= ALT_ENDE, kern.ZAEHLER[0]
    assert start_kennung == 28, start_kennung
    kern.ZAEHLER[0] = ALT_ENDE
    kern._AUSW[0] = start_auswahl + ALT_AUSWAHL
    return gemischt
