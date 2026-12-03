# Blindlösung messen.koerper_darstellung (Klasse 8)

Hinweis: Die Bilder der Lernkarten sind hier als Text wiedergegeben (Tabellen, Äste, Linien); Zeichnungen ohne Text fehlen.
Du bist ein Kind der 5. Klasse und löst Aufgaben nur mit dem, was in den Lernkarten (Erklärungen) und im Aufgabentext steht.
Du hast keine anderen Hilfen. Für JEDE Aufgabe gib an:
1. deine Antwort. FORMAT: Auswahl: ein Buchstabe "A" bis "D". Zahl: eine JSON-Zahl mit Dezimalpunkt (zum Beispiel 4 oder 2.5), ohne Einheit. Felder (□): eine JSON-Liste von Zahlen in der Reihenfolge der Felder, zum Beispiel [3, 9],
2. "unbekannte_woerter": jedes Wort oder Zeichen, das du aus den Lernkarten nicht kennst oder nicht verstehst (Liste; wenn keins: ["keins"]),
3. "zweite_lesart": jede zweite mögliche Lesart des Textes oder der Optionen, bei der eine andere Antwort herauskäme (Text; wenn keine: "keine"),
4. "lesen": "einmal", wenn du die Aufgabe beim ersten Lesen verstanden hast, sonst "zweimal",
5. "unsicher": wenn du dir bei der Antwort unsicher bist: warum (sonst "").
Gib das Ergebnis als JSON-Objekt aus, ein Eintrag je Aufgabe: {"VT5-001": {"antwort": ..., "unbekannte_woerter": [...], "zweite_lesart": "...", "lesen": "einmal", "unsicher": ""}, ...}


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
Ein gerades Prisma hat als Grundfläche ein Dreieck mit den Seiten 3 cm, 4 cm und 5 cm. Die Seiten 3 cm und 4 cm stehen senkrecht aufeinander, das Dreieck ist ein halbes Rechteck. Das Prisma ist 10 cm hoch. Wie lang ist der Streifen im Netz (alle Seitenflächen)? Wie groß ist die Oberfläche?
Felder zum Ausfüllen: Streifen: □ cm lang, Oberfläche: □ cm²  (Hinweis: Je Feld eine ganze Zahl.)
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
Zwei Quader sind als Schrägbild gezeichnet, die Vorderfläche in wahrer Größe: 6 cm breit und 4 cm hoch. Bei Quader A ist die Kante nach hinten auf dem Papier 3 cm lang, bei Quader B 2 cm. Wie tief ist jeder Quader in Wirklichkeit? Um wie viele cm² ist die Oberfläche von A größer als die von B?
Felder zum Ausfüllen: Tiefe von A: □ cm, Tiefe von B: □ cm, Unterschied der Oberflächen: □ cm²  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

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
Ein Quader hat von vorn die Ansicht „Rechteck, 6 cm breit und 4 cm hoch“ und von oben die Ansicht „Rechteck, 6 cm breit und 3 cm tief“. Wie sieht er von rechts aus?
A) Rechteck, 6 cm breit und 4 cm hoch, denn die Breite 6 cm bleibt aus jeder Richtung gleich.
B) Rechteck, 3 cm breit und 4 cm hoch, denn von rechts sieht man die Tiefe und die Höhe.
C) Rechteck, 6 cm breit und 3 cm hoch, denn von rechts sieht man die Breite und die Tiefe.
D) Quadrat mit 4 cm Kantenlänge, denn von rechts sieht man nur die Höhe.
Antwort: ein Buchstabe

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
Mia sagt: „Wenn ein Körper von vorn und von rechts ein Rechteck zeigt, dann zeigt er von oben auch ein Rechteck.“ Welcher Körper zeigt, dass das nicht stimmt?
A) Ein stehender Zylinder, denn von vorn und von rechts ist er ein Rechteck, aber von oben ein Kreis.
B) Ein Würfel, denn er ist von vorn und von rechts ein Quadrat, und ein Quadrat ist ein besonderes Rechteck.
C) Eine Kugel, denn sie ist von oben ein Kreis, also kein Rechteck.
D) Ein liegender Zylinder, denn er ist von rechts ein Kreis, also kein Rechteck.
Antwort: ein Buchstabe

## Aufgabe VT5-080
Sechs Körper: ein Würfel, ein Kegel, ein Körper mit zwei gleichen parallelen Dreiecksflächen und Rechtecken an den Seiten, eine Pyramide, ein Quader und eine Kugel. Wie viele davon sind Prismen?
Antwort: eine Zahl
