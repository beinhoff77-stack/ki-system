# Blindlösung messen.koerper_darstellung (Klasse 5)

Hinweis: Die Bilder der Lernkarten sind hier als Text wiedergegeben (Tabellen, Äste, Linien); Zeichnungen ohne Text fehlen.
Du bist ein Kind der 5. Klasse und löst Aufgaben nur mit dem, was in den Lernkarten (Erklärungen) und im Aufgabentext steht.
Du hast keine anderen Hilfen. Für JEDE Aufgabe gib an:
1. deine Antwort. FORMAT: Auswahl: ein Buchstabe "A" bis "D". Zahl: eine JSON-Zahl mit Dezimalpunkt (zum Beispiel 4 oder 2.5), ohne Einheit. Felder (□): eine JSON-Liste von Zahlen in der Reihenfolge der Felder, zum Beispiel [3, 9],
2. "unbekannte_woerter": jedes Wort oder Zeichen, das du aus den Lernkarten nicht kennst oder nicht verstehst (Liste; wenn keins: ["keins"]),
3. "zweite_lesart": jede zweite mögliche Lesart des Textes oder der Optionen, bei der eine andere Antwort herauskäme (Text; wenn keine: "keine"),
4. "lesen": "einmal", wenn du die Aufgabe beim ersten Lesen verstanden hast, sonst "zweimal",
5. "unsicher": wenn du dir bei der Antwort unsicher bist: warum (sonst "").
Gib das Ergebnis als JSON-Objekt aus, ein Eintrag je Aufgabe: {"VT5-001": {"antwort": ..., "unbekannte_woerter": [...], "zweite_lesart": "...", "lesen": "einmal", "unsicher": ""}, ...}


## Lernkarten bis „prisma“
Ziel des Themas: Prismen und Zylinder erkennen, ihre Netze verstehen und berechnen, Schrägbilder nach den Regeln anlegen und Ansichten zuordnen.
Merke: Prisma: 2 deckungsgleiche parallele Grundflächen, Mantel aus Rechtecken. n-seitig: 2n Ecken, 3n Kanten, n + 2 Flächen. | Zylindermantel abgewickelt: Rechteck mit Länge = Kreisumfang. | Schrägbild: Vorderfläche wahr, nach hinten unter 45° und mit q (meist 1/2) verkürzt.
### Lernkarte „Prismen: Ecken, Kanten, Flächen“
Einstieg: Eine dreieckige Schokopackung, ein Bleistift ohne Spitze, ein Schuhkarton. Vorne und hinten haben sie dieselbe Form, die Seiten sind Rechtecke. Solche Körper heißen Prismen.
Regel: n-Eck-Prisma: 2n Ecken, 3n Kanten, n + 2 Flächen. Die 2 steht für die beiden Grundflächen.
Wörter: Prisma: Körper mit zwei gleichen, parallelen Grundflächen und Rechtecken als Seiten; Grundfläche: die Form vorne und hinten, hier ein Dreieck; n: die Anzahl der Ecken der Grundfläche
Schritt 1: Die Schokopackung ist ein Prisma. Die Grundfläche ist ein Dreieck, also n = 3. [Fläche mit den Ecken A, B, C]
Schritt 2: Ecken: 3 vorn und 3 hinten, also 6.
Schritt 3: Kanten: 3 vorn, 3 hinten und 3 dazwischen, also 9.
Schritt 4: Flächen: 3 Rechtecke und 2 Dreiecke, zusammen 5.
Typischer Fehler: Ein Bleistift ohne Spitze hat nicht 6 Flächen. Zu den 6 Rechtecken kommen 2 Grundflächen, also 8.

## Aufgabe VT5-051
Ein Prisma hat doppelt so viele Kanten wie Flächen. Wie viele Ecken hat seine Grundfläche? Und wie viele Ecken hat das ganze Prisma?
Felder zum Ausfüllen: Ecken der Grundfläche: □, Ecken des Prismas: □  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-052
Ein Prisma hat ein Fünfeck (5 Ecken) als Grundfläche. Ein Kind zählt die Kanten.
Zeile 1: Vorn hat es 5 Kanten.
Zeile 2: Hinten hat es auch 5 Kanten.
Zeile 3: Dazwischen sind es 5 + 5 = 10 Kanten.
Zeile 4: Zusammen sind es 5 + 5 + 10 = 20 Kanten.
In welcher Zeile steckt der erste Fehler, und wie viele Kanten sind es richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ Kanten  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-053
Prisma A hat ein Sechseck (6 Ecken) als Grundfläche, Prisma B hat ein Viereck (4 Ecken). Wie viele Ecken, Kanten und Flächen hat A mehr als B?
Felder zum Ausfüllen: Ecken: □ mehr, Kanten: □ mehr, Flächen: □ mehr  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-054
Ein Prisma hat an den Seiten 5 Rechtecke (Boden und Deckel nicht mitgezählt). Wie viele Ecken hat das Prisma?
Antwort: eine Zahl

## Aufgabe VT5-055
Ein Prisma hat weniger als 20 Kanten. Wie viele Ecken kann es höchstens haben?
Antwort: eine Zahl

## Lernkarten bis „netz“
Ziel des Themas: Prismen und Zylinder erkennen, ihre Netze verstehen und berechnen, Schrägbilder nach den Regeln anlegen und Ansichten zuordnen.
Merke: Prisma: 2 deckungsgleiche parallele Grundflächen, Mantel aus Rechtecken. n-seitig: 2n Ecken, 3n Kanten, n + 2 Flächen. | Zylindermantel abgewickelt: Rechteck mit Länge = Kreisumfang. | Schrägbild: Vorderfläche wahr, nach hinten unter 45° und mit q (meist 1/2) verkürzt.
### Lernkarte „Prismen: Ecken, Kanten, Flächen“
Einstieg: Eine dreieckige Schokopackung, ein Bleistift ohne Spitze, ein Schuhkarton. Vorne und hinten haben sie dieselbe Form, die Seiten sind Rechtecke. Solche Körper heißen Prismen.
Regel: n-Eck-Prisma: 2n Ecken, 3n Kanten, n + 2 Flächen. Die 2 steht für die beiden Grundflächen.
Wörter: Prisma: Körper mit zwei gleichen, parallelen Grundflächen und Rechtecken als Seiten; Grundfläche: die Form vorne und hinten, hier ein Dreieck; n: die Anzahl der Ecken der Grundfläche
Schritt 1: Die Schokopackung ist ein Prisma. Die Grundfläche ist ein Dreieck, also n = 3. [Fläche mit den Ecken A, B, C]
Schritt 2: Ecken: 3 vorn und 3 hinten, also 6.
Schritt 3: Kanten: 3 vorn, 3 hinten und 3 dazwischen, also 9.
Schritt 4: Flächen: 3 Rechtecke und 2 Dreiecke, zusammen 5.
Typischer Fehler: Ein Bleistift ohne Spitze hat nicht 6 Flächen. Zu den 6 Rechtecken kommen 2 Grundflächen, also 8.
### Lernkarte „Netze von Prismen“
Einstieg: Schneide eine leere Müslischachtel an einigen Kanten auf und klappe sie flach. Die flache Figur heißt Netz. Ihre Fläche zeigt, wie viel Pappe du brauchst.
Regel: Das Netz besteht aus 2 Grundflächen und einem Streifen. Der Streifen ist so lang wie der Umfang der Grundfläche.
Wörter: Netz: der aufgeklappte, flache Körper; Oberfläche: alle Flächen des Körpers zusammen
Schritt 1: Die Schachtel ist 5 cm lang, 3 cm breit und 4 cm hoch.
Schritt 2: Boden und Deckel: je 5 · 3 = 15 cm², zusammen 30 cm². [Fläche mit den Ecken m, n, b, a]
Schritt 3: Die vier Seiten bilden einen Streifen: 16 cm lang, 4 cm hoch: 64 cm². [Fläche mit den Ecken a, e, f, j]
Schritt 4: Oberfläche: 30 + 64 = 94 cm².
Typischer Fehler: 5 · 3 · 4 = 60 ist das Volumen, nicht die Netzfläche. Für das Netz addierst du die sechs Rechtecke.

## Aufgabe VT5-056
Eine Schachtel hat einen rechteckigen Boden, der 8 cm lang ist, und ist 6 cm hoch. Im Netz ist der Streifen für die vier Seiten 28 cm lang. Wie breit ist der Boden? Wie groß ist die Oberfläche der Schachtel?
Felder zum Ausfüllen: Breite: □ cm, Oberfläche: □ cm²  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-057
Eine Schachtel ist 4 cm lang, 2 cm breit und 5 cm hoch. Ein Kind berechnet die Oberfläche.
Zeile 1: Boden und Deckel: je 4 · 2 = 8 cm², zusammen 16 cm².
Zeile 2: Der Streifen ist so lang wie der Umfang des Bodens: 4 + 2 = 6 cm.
Zeile 3: Streifen: 6 · 5 = 30 cm².
Zeile 4: Oberfläche: 16 + 30 = 46 cm².
In welcher Zeile steckt der erste Fehler, und wie groß ist die Oberfläche richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ cm²  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-058
Der Boden einer Schachtel ist 5 cm lang und 3 cm breit. Lena sagt: „Der Streifen im Netz ist 5 + 3 = 8 cm lang.“ Warum stimmt das nicht?
A) Weil der Streifen genauso lang sein muss wie die Fläche des Bodens, also 15 cm.
B) Weil man zu 5 + 3 noch die Höhe der Schachtel addieren muss.
C) Weil der Streifen nur 3 cm lang ist, so breit wie der Boden.
D) Weil der Streifen einmal um den Boden herumreicht: 5 + 3 + 5 + 3 = 16 cm.
Antwort: ein Buchstabe

## Aufgabe VT5-059
Eine Schachtel ohne Deckel ist 6 cm lang, 4 cm breit und 3 cm hoch. Wie viel cm² Pappe braucht man für Boden und vier Seiten?
Antwort: eine Zahl (Einheit cm², die Einheit nicht mitschreiben)

## Aufgabe VT5-060
Ein Würfel hat 3 cm Kantenlänge. Wie groß ist seine Oberfläche? Wie groß ist die Oberfläche, wenn jede Kante doppelt so lang ist?
Felder zum Ausfüllen: Kante 3 cm: □ cm², Kante 6 cm: □ cm²  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Lernkarten bis „zylinder“
Ziel des Themas: Prismen und Zylinder erkennen, ihre Netze verstehen und berechnen, Schrägbilder nach den Regeln anlegen und Ansichten zuordnen.
Merke: Prisma: 2 deckungsgleiche parallele Grundflächen, Mantel aus Rechtecken. n-seitig: 2n Ecken, 3n Kanten, n + 2 Flächen. | Zylindermantel abgewickelt: Rechteck mit Länge = Kreisumfang. | Schrägbild: Vorderfläche wahr, nach hinten unter 45° und mit q (meist 1/2) verkürzt.
### Lernkarte „Prismen: Ecken, Kanten, Flächen“
Einstieg: Eine dreieckige Schokopackung, ein Bleistift ohne Spitze, ein Schuhkarton. Vorne und hinten haben sie dieselbe Form, die Seiten sind Rechtecke. Solche Körper heißen Prismen.
Regel: n-Eck-Prisma: 2n Ecken, 3n Kanten, n + 2 Flächen. Die 2 steht für die beiden Grundflächen.
Wörter: Prisma: Körper mit zwei gleichen, parallelen Grundflächen und Rechtecken als Seiten; Grundfläche: die Form vorne und hinten, hier ein Dreieck; n: die Anzahl der Ecken der Grundfläche
Schritt 1: Die Schokopackung ist ein Prisma. Die Grundfläche ist ein Dreieck, also n = 3. [Fläche mit den Ecken A, B, C]
Schritt 2: Ecken: 3 vorn und 3 hinten, also 6.
Schritt 3: Kanten: 3 vorn, 3 hinten und 3 dazwischen, also 9.
Schritt 4: Flächen: 3 Rechtecke und 2 Dreiecke, zusammen 5.
Typischer Fehler: Ein Bleistift ohne Spitze hat nicht 6 Flächen. Zu den 6 Rechtecken kommen 2 Grundflächen, also 8.
### Lernkarte „Netze von Prismen“
Einstieg: Schneide eine leere Müslischachtel an einigen Kanten auf und klappe sie flach. Die flache Figur heißt Netz. Ihre Fläche zeigt, wie viel Pappe du brauchst.
Regel: Das Netz besteht aus 2 Grundflächen und einem Streifen. Der Streifen ist so lang wie der Umfang der Grundfläche.
Wörter: Netz: der aufgeklappte, flache Körper; Oberfläche: alle Flächen des Körpers zusammen
Schritt 1: Die Schachtel ist 5 cm lang, 3 cm breit und 4 cm hoch.
Schritt 2: Boden und Deckel: je 5 · 3 = 15 cm², zusammen 30 cm². [Fläche mit den Ecken m, n, b, a]
Schritt 3: Die vier Seiten bilden einen Streifen: 16 cm lang, 4 cm hoch: 64 cm². [Fläche mit den Ecken a, e, f, j]
Schritt 4: Oberfläche: 30 + 64 = 94 cm².
Typischer Fehler: 5 · 3 · 4 = 60 ist das Volumen, nicht die Netzfläche. Für das Netz addierst du die sechs Rechtecke.
### Lernkarte „Zylinder und sein Netz“
Einstieg: Eine Konservendose hat oben und unten einen Kreis. Ziehst du das Etikett ab und legst es flach hin, ist es ein Rechteck. Der Körper heißt Zylinder, das Etikett ist sein Mantel.
Regel: Der Mantel ist ein Rechteck aus Umfang mal Höhe. Dazu kommen zwei Kreise als Grundflächen.
Wörter: Zylinder: Körper mit zwei Kreisen als Grundflächen; Mantel: die gebogene Seitenfläche – flach ist sie ein Rechteck; u: der Umfang des Kreises: einmal ringsum
Schritt 1: Die Dose hat u = 18,8 cm Umfang und h = 10 cm Höhe.
Schritt 2: Das Etikett reicht einmal herum: Es ist 18,8 cm lang.
Schritt 3: Es ist so hoch wie die Dose: 10 cm.
Schritt 4: Mantelfläche: 18,8 cm · 10 cm = 188 cm². [Fläche mit den Ecken a, b, c, d]
Typischer Fehler: Den Durchmesser statt des Umfangs nehmen ist falsch. Dann reicht das Etikett nur etwa ein Drittel herum.

## Aufgabe VT5-061
Der Mantel eines Zylinders hat 240 cm². Der Kreis hat den Umfang u = 12 cm. Wie hoch ist der Zylinder? Wie groß ist der Mantel, wenn der Zylinder 5 cm höher wäre?
Felder zum Ausfüllen: Höhe: □ cm, Mantel bei 5 cm mehr Höhe: □ cm²  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-062
Eine Dose hat den Umfang u = 12 cm und ist 7 cm hoch. Ein Kind berechnet die Fläche des Mantels.
Zeile 1: Der Mantel ist ein Rechteck.
Zeile 2: Es ist 12 cm lang und 7 cm hoch.
Zeile 3: Die Fläche ist 12 + 7 = 19 cm².
Zeile 4: Der Mantel hat 19 cm².
In welcher Zeile steckt der erste Fehler, und wie viele cm² hat der Mantel richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ cm²  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-063
Eine Dose ist 6 cm breit (Durchmesser). Ben schneidet ein Etikett, das 6 cm lang ist, und will es einmal um die Dose kleben. Warum reicht es nicht?
A) Weil das Etikett einmal herumgehen muss: Der Umfang ist etwa dreimal so lang wie 6 cm.
B) Weil das Etikett nicht nur um die Dose herum, sondern auch auf Deckel und Boden kleben muss.
C) Weil das Etikett genauso hoch sein muss wie die Dose breit ist.
D) Weil der Umfang halb so lang ist wie die Breite der Dose.
Antwort: ein Buchstabe

## Aufgabe VT5-064
Dose A hat den Umfang u = 10 cm und ist 7 cm hoch. Dose B hat denselben Umfang, ist aber doppelt so hoch. Wie viele cm² mehr Mantel hat Dose B als Dose A?
Antwort: eine Zahl (Einheit cm², die Einheit nicht mitschreiben)

## Aufgabe VT5-065
Ein Blatt, 30 cm lang und 20 cm breit, wird ohne Überlappung zu einer Röhre gerollt: dem Mantel eines Zylinders. Bei Rolle A ist die lange Seite der Umfang u. Bei Rolle B ist die kurze Seite der Umfang u. Wie hoch ist Rolle A? Wie groß ist der Mantel von Rolle B?
Felder zum Ausfüllen: Höhe von A: □ cm, Mantel von B: □ cm²  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Lernkarten bis „schraegbild“
Ziel des Themas: Prismen und Zylinder erkennen, ihre Netze verstehen und berechnen, Schrägbilder nach den Regeln anlegen und Ansichten zuordnen.
Merke: Prisma: 2 deckungsgleiche parallele Grundflächen, Mantel aus Rechtecken. n-seitig: 2n Ecken, 3n Kanten, n + 2 Flächen. | Zylindermantel abgewickelt: Rechteck mit Länge = Kreisumfang. | Schrägbild: Vorderfläche wahr, nach hinten unter 45° und mit q (meist 1/2) verkürzt.
### Lernkarte „Prismen: Ecken, Kanten, Flächen“
Einstieg: Eine dreieckige Schokopackung, ein Bleistift ohne Spitze, ein Schuhkarton. Vorne und hinten haben sie dieselbe Form, die Seiten sind Rechtecke. Solche Körper heißen Prismen.
Regel: n-Eck-Prisma: 2n Ecken, 3n Kanten, n + 2 Flächen. Die 2 steht für die beiden Grundflächen.
Wörter: Prisma: Körper mit zwei gleichen, parallelen Grundflächen und Rechtecken als Seiten; Grundfläche: die Form vorne und hinten, hier ein Dreieck; n: die Anzahl der Ecken der Grundfläche
Schritt 1: Die Schokopackung ist ein Prisma. Die Grundfläche ist ein Dreieck, also n = 3. [Fläche mit den Ecken A, B, C]
Schritt 2: Ecken: 3 vorn und 3 hinten, also 6.
Schritt 3: Kanten: 3 vorn, 3 hinten und 3 dazwischen, also 9.
Schritt 4: Flächen: 3 Rechtecke und 2 Dreiecke, zusammen 5.
Typischer Fehler: Ein Bleistift ohne Spitze hat nicht 6 Flächen. Zu den 6 Rechtecken kommen 2 Grundflächen, also 8.
### Lernkarte „Netze von Prismen“
Einstieg: Schneide eine leere Müslischachtel an einigen Kanten auf und klappe sie flach. Die flache Figur heißt Netz. Ihre Fläche zeigt, wie viel Pappe du brauchst.
Regel: Das Netz besteht aus 2 Grundflächen und einem Streifen. Der Streifen ist so lang wie der Umfang der Grundfläche.
Wörter: Netz: der aufgeklappte, flache Körper; Oberfläche: alle Flächen des Körpers zusammen
Schritt 1: Die Schachtel ist 5 cm lang, 3 cm breit und 4 cm hoch.
Schritt 2: Boden und Deckel: je 5 · 3 = 15 cm², zusammen 30 cm². [Fläche mit den Ecken m, n, b, a]
Schritt 3: Die vier Seiten bilden einen Streifen: 16 cm lang, 4 cm hoch: 64 cm². [Fläche mit den Ecken a, e, f, j]
Schritt 4: Oberfläche: 30 + 64 = 94 cm².
Typischer Fehler: 5 · 3 · 4 = 60 ist das Volumen, nicht die Netzfläche. Für das Netz addierst du die sechs Rechtecke.
### Lernkarte „Zylinder und sein Netz“
Einstieg: Eine Konservendose hat oben und unten einen Kreis. Ziehst du das Etikett ab und legst es flach hin, ist es ein Rechteck. Der Körper heißt Zylinder, das Etikett ist sein Mantel.
Regel: Der Mantel ist ein Rechteck aus Umfang mal Höhe. Dazu kommen zwei Kreise als Grundflächen.
Wörter: Zylinder: Körper mit zwei Kreisen als Grundflächen; Mantel: die gebogene Seitenfläche – flach ist sie ein Rechteck; u: der Umfang des Kreises: einmal ringsum
Schritt 1: Die Dose hat u = 18,8 cm Umfang und h = 10 cm Höhe.
Schritt 2: Das Etikett reicht einmal herum: Es ist 18,8 cm lang.
Schritt 3: Es ist so hoch wie die Dose: 10 cm.
Schritt 4: Mantelfläche: 18,8 cm · 10 cm = 188 cm². [Fläche mit den Ecken a, b, c, d]
Typischer Fehler: Den Durchmesser statt des Umfangs nehmen ist falsch. Dann reicht das Etikett nur etwa ein Drittel herum.
### Lernkarte „Schrägbilder: Längen nach hinten“
Einstieg: Eine Schachtel ist räumlich, dein Heft aber flach. Damit die Zeichnung räumlich wirkt, zeichnest du Kanten nach hinten schräg und kürzer. Das ist ein Schrägbild.
Regel: Vorne wahre Größe, nach hinten 45° und halb so lang. Verdeckte Kanten zeichnest du gestrichelt.
Wörter: Schrägbild: räumlich wirkende Zeichnung eines Körpers; wahrer Größe: genau so lang wie in echt; gestrichelt: mit kurzen Strichen: Diese Kante ist verdeckt
Schritt 1: Der Quader ist 6 cm breit, 4 cm hoch und 8 cm tief.
Schritt 2: Die Vorderfläche zeichnest du in wahrer Größe: 6 cm × 4 cm. [Linien: A – B (6 cm); B – F (4 cm); F – E; E – A]
Schritt 3: Nach hinten: unter 45° und halb so lang, also 4 cm. [Linien: A – B (6 cm); B – F (4 cm); F – E; E – A; B – C (4 cm (45°)); C – G; G – F; E – H; H – G; B – _X [gestrichelt]]
Schritt 4: Verdeckte Kanten zeichnest du gestrichelt. [Linien: A – B (6 cm); B – F (4 cm); F – E; E – A; B – C (4 cm (45°)); C – G; G – F; E – H; H – G; A – D [gestrichelt]; D – C [gestrichelt]; D – H [gestrichelt]; B – _X [gestrichelt]]
Typischer Fehler: Die Kante nach hinten voll lang zeichnen ist falsch. Mit 8 statt 4 cm wirkt der Quader viel zu tief. Nur Kanten nach hinten werden verkürzt.

## Aufgabe VT5-066
Im Schrägbild eines Quaders ist die Kante nach hinten 3 cm lang gezeichnet. Wie tief ist der Quader wirklich? Der Quader wird 4 cm tiefer gemacht. Wie lang wird die Kante nach hinten dann gezeichnet?
Felder zum Ausfüllen: Wirkliche Tiefe: □ cm, neue gezeichnete Kante: □ cm  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-067
Ein Quader ist 8 cm breit, 3 cm hoch und 6 cm tief. Ein Kind zeichnet das Schrägbild.
Zeile 1: Die Vorderfläche wird 8 cm breit und 3 cm hoch gezeichnet.
Zeile 2: Nach hinten zeichnet es unter 45° die halbe Länge der Breite: 4 cm.
Zeile 3: Die Kanten, die man nicht sieht, werden gestrichelt.
Zeile 4: Die Höhe bleibt überall 3 cm.
In welcher Zeile steckt der erste Fehler, und wie lang wird die Kante nach hinten richtig gezeichnet?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ cm  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-068
Welche Kanten eines Quaders werden im Schrägbild halb so lang gezeichnet?
A) Alle Kanten, denn der Quader soll im Heft kleiner und nicht so groß wirken.
B) Nur die Kanten, die man nicht sieht, denn die sind weiter weg.
C) Nur die Kanten nach hinten, denn nur sie werden schräg unter 45° gezeichnet.
D) Nur die Kanten nach oben, denn die sind meist am längsten.
Antwort: ein Buchstabe

## Aufgabe VT5-069
Ein Würfel hat 4 cm Kantenlänge. Wie lang wird im Schrägbild eine Kante nach hinten gezeichnet, wie lang eine Kante nach oben?
Felder zum Ausfüllen: Nach hinten: □ cm, nach oben: □ cm  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-070
Lena zeichnet das Schrägbild eines Quaders (6 cm breit, 4 cm hoch, 8 cm tief). Die Kante nach hinten zeichnet sie unter 45° und 8 cm lang. Was ist falsch?
A) Die Kante nach hinten müsste 16 cm lang sein, denn sie wird doppelt so lang gezeichnet.
B) Die Höhe müsste auf 2 cm gekürzt werden, denn auch die Höhe wird halbiert.
C) Nichts, denn alle Kanten werden in wahrer Größe gezeichnet.
D) Die Kante nach hinten müsste 4 cm lang sein, denn sie wird halb so lang gezeichnet.
Antwort: ein Buchstabe

## Lernkarten bis „ansichten“
Ziel des Themas: Prismen und Zylinder erkennen, ihre Netze verstehen und berechnen, Schrägbilder nach den Regeln anlegen und Ansichten zuordnen.
Merke: Prisma: 2 deckungsgleiche parallele Grundflächen, Mantel aus Rechtecken. n-seitig: 2n Ecken, 3n Kanten, n + 2 Flächen. | Zylindermantel abgewickelt: Rechteck mit Länge = Kreisumfang. | Schrägbild: Vorderfläche wahr, nach hinten unter 45° und mit q (meist 1/2) verkürzt.
### Lernkarte „Prismen: Ecken, Kanten, Flächen“
Einstieg: Eine dreieckige Schokopackung, ein Bleistift ohne Spitze, ein Schuhkarton. Vorne und hinten haben sie dieselbe Form, die Seiten sind Rechtecke. Solche Körper heißen Prismen.
Regel: n-Eck-Prisma: 2n Ecken, 3n Kanten, n + 2 Flächen. Die 2 steht für die beiden Grundflächen.
Wörter: Prisma: Körper mit zwei gleichen, parallelen Grundflächen und Rechtecken als Seiten; Grundfläche: die Form vorne und hinten, hier ein Dreieck; n: die Anzahl der Ecken der Grundfläche
Schritt 1: Die Schokopackung ist ein Prisma. Die Grundfläche ist ein Dreieck, also n = 3. [Fläche mit den Ecken A, B, C]
Schritt 2: Ecken: 3 vorn und 3 hinten, also 6.
Schritt 3: Kanten: 3 vorn, 3 hinten und 3 dazwischen, also 9.
Schritt 4: Flächen: 3 Rechtecke und 2 Dreiecke, zusammen 5.
Typischer Fehler: Ein Bleistift ohne Spitze hat nicht 6 Flächen. Zu den 6 Rechtecken kommen 2 Grundflächen, also 8.
### Lernkarte „Netze von Prismen“
Einstieg: Schneide eine leere Müslischachtel an einigen Kanten auf und klappe sie flach. Die flache Figur heißt Netz. Ihre Fläche zeigt, wie viel Pappe du brauchst.
Regel: Das Netz besteht aus 2 Grundflächen und einem Streifen. Der Streifen ist so lang wie der Umfang der Grundfläche.
Wörter: Netz: der aufgeklappte, flache Körper; Oberfläche: alle Flächen des Körpers zusammen
Schritt 1: Die Schachtel ist 5 cm lang, 3 cm breit und 4 cm hoch.
Schritt 2: Boden und Deckel: je 5 · 3 = 15 cm², zusammen 30 cm². [Fläche mit den Ecken m, n, b, a]
Schritt 3: Die vier Seiten bilden einen Streifen: 16 cm lang, 4 cm hoch: 64 cm². [Fläche mit den Ecken a, e, f, j]
Schritt 4: Oberfläche: 30 + 64 = 94 cm².
Typischer Fehler: 5 · 3 · 4 = 60 ist das Volumen, nicht die Netzfläche. Für das Netz addierst du die sechs Rechtecke.
### Lernkarte „Zylinder und sein Netz“
Einstieg: Eine Konservendose hat oben und unten einen Kreis. Ziehst du das Etikett ab und legst es flach hin, ist es ein Rechteck. Der Körper heißt Zylinder, das Etikett ist sein Mantel.
Regel: Der Mantel ist ein Rechteck aus Umfang mal Höhe. Dazu kommen zwei Kreise als Grundflächen.
Wörter: Zylinder: Körper mit zwei Kreisen als Grundflächen; Mantel: die gebogene Seitenfläche – flach ist sie ein Rechteck; u: der Umfang des Kreises: einmal ringsum
Schritt 1: Die Dose hat u = 18,8 cm Umfang und h = 10 cm Höhe.
Schritt 2: Das Etikett reicht einmal herum: Es ist 18,8 cm lang.
Schritt 3: Es ist so hoch wie die Dose: 10 cm.
Schritt 4: Mantelfläche: 18,8 cm · 10 cm = 188 cm². [Fläche mit den Ecken a, b, c, d]
Typischer Fehler: Den Durchmesser statt des Umfangs nehmen ist falsch. Dann reicht das Etikett nur etwa ein Drittel herum.
### Lernkarte „Schrägbilder: Längen nach hinten“
Einstieg: Eine Schachtel ist räumlich, dein Heft aber flach. Damit die Zeichnung räumlich wirkt, zeichnest du Kanten nach hinten schräg und kürzer. Das ist ein Schrägbild.
Regel: Vorne wahre Größe, nach hinten 45° und halb so lang. Verdeckte Kanten zeichnest du gestrichelt.
Wörter: Schrägbild: räumlich wirkende Zeichnung eines Körpers; wahrer Größe: genau so lang wie in echt; gestrichelt: mit kurzen Strichen: Diese Kante ist verdeckt
Schritt 1: Der Quader ist 6 cm breit, 4 cm hoch und 8 cm tief.
Schritt 2: Die Vorderfläche zeichnest du in wahrer Größe: 6 cm × 4 cm. [Linien: A – B (6 cm); B – F (4 cm); F – E; E – A]
Schritt 3: Nach hinten: unter 45° und halb so lang, also 4 cm. [Linien: A – B (6 cm); B – F (4 cm); F – E; E – A; B – C (4 cm (45°)); C – G; G – F; E – H; H – G; B – _X [gestrichelt]]
Schritt 4: Verdeckte Kanten zeichnest du gestrichelt. [Linien: A – B (6 cm); B – F (4 cm); F – E; E – A; B – C (4 cm (45°)); C – G; G – F; E – H; H – G; A – D [gestrichelt]; D – C [gestrichelt]; D – H [gestrichelt]; B – _X [gestrichelt]]
Typischer Fehler: Die Kante nach hinten voll lang zeichnen ist falsch. Mit 8 statt 4 cm wirkt der Quader viel zu tief. Nur Kanten nach hinten werden verkürzt.
### Lernkarte „Ansichten von Körpern“
Einstieg: Wer ein Haus plant, zeichnet es flach von vorn, von der Seite und von oben. So erkennt man die Form genau. Diese Zeichnungen heißen Ansichten.
Regel: Ansichten sind flache Figuren. Jede zeigt den Körper aus einer Richtung: vorn, Seite, oben.
Wörter: Ansicht: eine flache Zeichnung aus einer Blickrichtung; Vorderansicht: die Ansicht von vorn; Draufsicht: die Ansicht von oben
Schritt 1: Eine Dose steht auf ihrem Boden.
Schritt 2: Von vorn siehst du Höhe und Breite: Die Vorderansicht ist ein Rechteck. [Linien: _a – _b (8 cm); _b – _c (12 cm); _c – _d; _d – _a]
Schritt 3: Von der Seite sieht sie genauso aus.
Schritt 4: Von oben siehst du den Deckel: Die Draufsicht ist ein Kreis. [Linien: _M – _R (r = 4 cm) | Kreis mit Mittelpunkt und Radius]
Typischer Fehler: Die Draufsicht einer stehenden Dose ist kein Rechteck. Von oben siehst du nur den Deckel, einen Kreis.

## Aufgabe VT5-071
Eine Dose liegt auf der Seite, der Deckel zeigt nach rechts. Welche Ansichten hat sie?
A) Von vorn: Rechteck. Von rechts: Rechteck. Von oben: Kreis.
B) Von vorn: Rechteck. Von rechts: Kreis. Von oben: Rechteck.
C) Von vorn: Kreis. Von rechts: Rechteck. Von oben: Rechteck.
D) Von vorn: Rechteck. Von rechts: Rechteck. Von oben: Rechteck.
Antwort: ein Buchstabe

## Aufgabe VT5-072
Eine Dose steht auf ihrem Boden. Sie ist 8 cm breit und 12 cm hoch. Ein Kind beschreibt die Ansichten.
Zeile 1: Von vorn: ein Rechteck, 8 cm breit und 12 cm hoch.
Zeile 2: Von der Seite: auch ein Rechteck, 8 cm breit und 12 cm hoch.
Zeile 3: Von oben: wieder ein Rechteck, 8 cm breit und 12 cm lang.
Zeile 4: Man sieht also von oben die Höhe der Dose.
In welcher Zeile steckt der erste Fehler, und wie breit ist die Figur von oben richtig?
Felder zum Ausfüllen: Fehler in Zeile □, von oben ein Kreis, □ cm breit  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-073
Mia sagt: „Die Draufsicht einer stehenden Dose ist ein Rechteck, weil man die Höhe der Dose sieht.“ Was stimmt?
A) Falsch, denn von oben sieht man nur den Deckel, und der ist ein Kreis.
B) Richtig, denn die Höhe der Dose sieht man auch von oben.
C) Falsch, denn von oben sieht man gar nichts von der Dose.
D) Richtig, denn Draufsicht und Vorderansicht sehen bei jedem Körper gleich aus.
Antwort: ein Buchstabe

## Aufgabe VT5-074
Welcher Körper hat von vorn, von der Seite und von oben jeweils ein Quadrat als Ansicht?
A) ein Quader, der 2 cm breit, 2 cm tief und 5 cm hoch ist, auf seinem Boden stehend
B) ein Würfel
C) ein Zylinder, der auf seinem Boden steht
D) eine Kugel
Antwort: ein Buchstabe

## Aufgabe VT5-075
Ein Quader steht auf dem Tisch. Die Vorderansicht ist ein Rechteck, 6 cm breit und 3 cm hoch. Die Ansicht von der Seite ist ein Rechteck, 4 cm breit und 3 cm hoch. Wie viele cm² hat die Draufsicht?
Antwort: eine Zahl (Einheit cm², die Einheit nicht mitschreiben)

## Lernkarten bis „beurteilen“
Ziel des Themas: Prismen und Zylinder erkennen, ihre Netze verstehen und berechnen, Schrägbilder nach den Regeln anlegen und Ansichten zuordnen.
Merke: Prisma: 2 deckungsgleiche parallele Grundflächen, Mantel aus Rechtecken. n-seitig: 2n Ecken, 3n Kanten, n + 2 Flächen. | Zylindermantel abgewickelt: Rechteck mit Länge = Kreisumfang. | Schrägbild: Vorderfläche wahr, nach hinten unter 45° und mit q (meist 1/2) verkürzt.
### Lernkarte „Prismen: Ecken, Kanten, Flächen“
Einstieg: Eine dreieckige Schokopackung, ein Bleistift ohne Spitze, ein Schuhkarton. Vorne und hinten haben sie dieselbe Form, die Seiten sind Rechtecke. Solche Körper heißen Prismen.
Regel: n-Eck-Prisma: 2n Ecken, 3n Kanten, n + 2 Flächen. Die 2 steht für die beiden Grundflächen.
Wörter: Prisma: Körper mit zwei gleichen, parallelen Grundflächen und Rechtecken als Seiten; Grundfläche: die Form vorne und hinten, hier ein Dreieck; n: die Anzahl der Ecken der Grundfläche
Schritt 1: Die Schokopackung ist ein Prisma. Die Grundfläche ist ein Dreieck, also n = 3. [Fläche mit den Ecken A, B, C]
Schritt 2: Ecken: 3 vorn und 3 hinten, also 6.
Schritt 3: Kanten: 3 vorn, 3 hinten und 3 dazwischen, also 9.
Schritt 4: Flächen: 3 Rechtecke und 2 Dreiecke, zusammen 5.
Typischer Fehler: Ein Bleistift ohne Spitze hat nicht 6 Flächen. Zu den 6 Rechtecken kommen 2 Grundflächen, also 8.
### Lernkarte „Netze von Prismen“
Einstieg: Schneide eine leere Müslischachtel an einigen Kanten auf und klappe sie flach. Die flache Figur heißt Netz. Ihre Fläche zeigt, wie viel Pappe du brauchst.
Regel: Das Netz besteht aus 2 Grundflächen und einem Streifen. Der Streifen ist so lang wie der Umfang der Grundfläche.
Wörter: Netz: der aufgeklappte, flache Körper; Oberfläche: alle Flächen des Körpers zusammen
Schritt 1: Die Schachtel ist 5 cm lang, 3 cm breit und 4 cm hoch.
Schritt 2: Boden und Deckel: je 5 · 3 = 15 cm², zusammen 30 cm². [Fläche mit den Ecken m, n, b, a]
Schritt 3: Die vier Seiten bilden einen Streifen: 16 cm lang, 4 cm hoch: 64 cm². [Fläche mit den Ecken a, e, f, j]
Schritt 4: Oberfläche: 30 + 64 = 94 cm².
Typischer Fehler: 5 · 3 · 4 = 60 ist das Volumen, nicht die Netzfläche. Für das Netz addierst du die sechs Rechtecke.
### Lernkarte „Zylinder und sein Netz“
Einstieg: Eine Konservendose hat oben und unten einen Kreis. Ziehst du das Etikett ab und legst es flach hin, ist es ein Rechteck. Der Körper heißt Zylinder, das Etikett ist sein Mantel.
Regel: Der Mantel ist ein Rechteck aus Umfang mal Höhe. Dazu kommen zwei Kreise als Grundflächen.
Wörter: Zylinder: Körper mit zwei Kreisen als Grundflächen; Mantel: die gebogene Seitenfläche – flach ist sie ein Rechteck; u: der Umfang des Kreises: einmal ringsum
Schritt 1: Die Dose hat u = 18,8 cm Umfang und h = 10 cm Höhe.
Schritt 2: Das Etikett reicht einmal herum: Es ist 18,8 cm lang.
Schritt 3: Es ist so hoch wie die Dose: 10 cm.
Schritt 4: Mantelfläche: 18,8 cm · 10 cm = 188 cm². [Fläche mit den Ecken a, b, c, d]
Typischer Fehler: Den Durchmesser statt des Umfangs nehmen ist falsch. Dann reicht das Etikett nur etwa ein Drittel herum.
### Lernkarte „Schrägbilder: Längen nach hinten“
Einstieg: Eine Schachtel ist räumlich, dein Heft aber flach. Damit die Zeichnung räumlich wirkt, zeichnest du Kanten nach hinten schräg und kürzer. Das ist ein Schrägbild.
Regel: Vorne wahre Größe, nach hinten 45° und halb so lang. Verdeckte Kanten zeichnest du gestrichelt.
Wörter: Schrägbild: räumlich wirkende Zeichnung eines Körpers; wahrer Größe: genau so lang wie in echt; gestrichelt: mit kurzen Strichen: Diese Kante ist verdeckt
Schritt 1: Der Quader ist 6 cm breit, 4 cm hoch und 8 cm tief.
Schritt 2: Die Vorderfläche zeichnest du in wahrer Größe: 6 cm × 4 cm. [Linien: A – B (6 cm); B – F (4 cm); F – E; E – A]
Schritt 3: Nach hinten: unter 45° und halb so lang, also 4 cm. [Linien: A – B (6 cm); B – F (4 cm); F – E; E – A; B – C (4 cm (45°)); C – G; G – F; E – H; H – G; B – _X [gestrichelt]]
Schritt 4: Verdeckte Kanten zeichnest du gestrichelt. [Linien: A – B (6 cm); B – F (4 cm); F – E; E – A; B – C (4 cm (45°)); C – G; G – F; E – H; H – G; A – D [gestrichelt]; D – C [gestrichelt]; D – H [gestrichelt]; B – _X [gestrichelt]]
Typischer Fehler: Die Kante nach hinten voll lang zeichnen ist falsch. Mit 8 statt 4 cm wirkt der Quader viel zu tief. Nur Kanten nach hinten werden verkürzt.
### Lernkarte „Ansichten von Körpern“
Einstieg: Wer ein Haus plant, zeichnet es flach von vorn, von der Seite und von oben. So erkennt man die Form genau. Diese Zeichnungen heißen Ansichten.
Regel: Ansichten sind flache Figuren. Jede zeigt den Körper aus einer Richtung: vorn, Seite, oben.
Wörter: Ansicht: eine flache Zeichnung aus einer Blickrichtung; Vorderansicht: die Ansicht von vorn; Draufsicht: die Ansicht von oben
Schritt 1: Eine Dose steht auf ihrem Boden.
Schritt 2: Von vorn siehst du Höhe und Breite: Die Vorderansicht ist ein Rechteck. [Linien: _a – _b (8 cm); _b – _c (12 cm); _c – _d; _d – _a]
Schritt 3: Von der Seite sieht sie genauso aus.
Schritt 4: Von oben siehst du den Deckel: Die Draufsicht ist ein Kreis. [Linien: _M – _R (r = 4 cm) | Kreis mit Mittelpunkt und Radius]
Typischer Fehler: Die Draufsicht einer stehenden Dose ist kein Rechteck. Von oben siehst du nur den Deckel, einen Kreis.
### Lernkarte „Aussagen über Körper prüfen“
Einstieg: Ist ein Würfel ein Prisma? Dafür vergleichst du ihn mit den Merkmalen eines Prismas. Fehlt ein Merkmal, ist der Körper ein Gegenbeispiel.
Regel: Ein Prisma braucht zwei gleiche, parallele Grundflächen. Die Seiten sind Rechtecke; Pyramide, Kegel und Kugel sind keine Prismen.
Wörter: Merkmal: eine Eigenschaft, die erfüllt sein muss; Gegenbeispiel: ein Fall, bei dem die Aussage nicht stimmt
Schritt 1: Aussage: „Ein Würfel ist ein Prisma.“
Schritt 2: Merkmal 1: Boden und Deckel sind gleiche, parallele Quadrate. Erfüllt. [Fläche mit den Ecken E, F, G, H]
Schritt 3: Merkmal 2: Die Seiten sind Quadrate, also besondere Rechtecke. Erfüllt. [Fläche mit den Ecken A, B, F, E]
Schritt 4: Kein Merkmal fehlt. Die Aussage ist richtig.
Typischer Fehler: Eine Pyramide ist kein Prisma, obwohl sie eine Grundfläche hat. Ihr fehlt die zweite, parallele Grundfläche.

## Aufgabe VT5-076
Mia sagt: „Jeder Körper mit einem Quadrat als Grundfläche ist ein Prisma.“ Ben sagt: „Eine Pyramide mit quadratischem Boden zeigt, dass das nicht stimmt.“ Wer hat recht?
A) Ben, denn die Pyramide hat ein Quadrat als Grundfläche, aber keine zweite Grundfläche.
B) Mia, denn jedes Quadrat gehört zu einem Prisma, das man darüber bauen kann.
C) Ben, denn eine Pyramide hat gar keine Seitenflächen, sondern nur den Boden.
D) Mia, denn die Pyramide hat zwei Grundflächen: den quadratischen Boden und die Spitze oben.
Antwort: ein Buchstabe

## Aufgabe VT5-077
Ein Kind prüft, welche der vier Körper Prismen sind: Quader, Würfel, Pyramide, Kugel.
Zeile 1: Der Quader hat zwei gleiche, parallele Grundflächen und Rechtecke an den Seiten: ein Prisma.
Zeile 2: Der Würfel auch: ein Prisma.
Zeile 3: Die Pyramide hat eine Grundfläche: ein Prisma.
Zeile 4: Die Kugel hat keine Grundfläche: kein Prisma.
In welcher Zeile steckt der erste Fehler, und wie viele der vier Körper sind richtig Prismen?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: □ Prismen  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-078
Ein neuer Bleistift ohne Spitze hat zwei gleiche, parallele Sechsecke als Grundflächen. Seine Seiten sind Rechtecke. Ist er ein Prisma?
A) Nein, denn ein Prisma hat immer nur vier Seitenflächen, und der Bleistift hat sechs.
B) Nein, denn die Grundfläche eines Prismas ist immer ein Dreieck, nicht ein Sechseck.
C) Ja, denn er hat zwei gleiche, parallele Grundflächen und Rechtecke an den Seiten.
D) Ja, denn er ist lang und gerade.
Antwort: ein Buchstabe

## Aufgabe VT5-079
Mia sagt: „Jeder Körper mit 8 Ecken ist ein Würfel.“ Welcher Körper zeigt, dass das nicht stimmt?
A) Ein Würfel mit 4 cm Kantenlänge, der auf dem Tisch steht.
B) Eine Kugel mit 4 cm Durchmesser, die ruhig auf dem Tisch liegt.
C) Ein Kegel mit 4 cm Höhe, der auf der Spitze steht.
D) Ein Quader, der 2 cm breit, 3 cm tief und 5 cm hoch ist.
Antwort: ein Buchstabe

## Aufgabe VT5-080
Sechs Körper: ein Würfel, ein Kegel, eine dreieckige Schokopackung, eine Pyramide, ein Quader und eine Kugel. Wie viele davon sind Prismen?
Antwort: eine Zahl
