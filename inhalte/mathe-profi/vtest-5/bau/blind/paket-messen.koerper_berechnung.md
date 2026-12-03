# Blindlösung messen.koerper_berechnung (Klasse 5)

Hinweis: Die Bilder der Lernkarten sind hier als Text wiedergegeben (Tabellen, Äste, Linien); Zeichnungen ohne Text fehlen.
Du bist ein Kind der 5. Klasse und löst Aufgaben nur mit dem, was in den Lernkarten (Erklärungen) und im Aufgabentext steht.
Du hast keine anderen Hilfen. Für JEDE Aufgabe gib an:
1. deine Antwort. FORMAT: Auswahl: ein Buchstabe "A" bis "D". Zahl: eine JSON-Zahl mit Dezimalpunkt (zum Beispiel 4 oder 2.5), ohne Einheit. Felder (□): eine JSON-Liste von Zahlen in der Reihenfolge der Felder, zum Beispiel [3, 9],
2. "unbekannte_woerter": jedes Wort oder Zeichen, das du aus den Lernkarten nicht kennst oder nicht verstehst (Liste; wenn keins: ["keins"]),
3. "zweite_lesart": jede zweite mögliche Lesart des Textes oder der Optionen, bei der eine andere Antwort herauskäme (Text; wenn keine: "keine"),
4. "lesen": "einmal", wenn du die Aufgabe beim ersten Lesen verstanden hast, sonst "zweimal",
5. "unsicher": wenn du dir bei der Antwort unsicher bist: warum (sonst "").
Gib das Ergebnis als JSON-Objekt aus, ein Eintrag je Aufgabe: {"VT5-001": {"antwort": ..., "unbekannte_woerter": [...], "zweite_lesart": "...", "lesen": "einmal", "unsicher": ""}, ...}


## Lernkarten bis „quader“
Ziel des Themas: Quader und Würfel beschreiben und ihren Oberflächeninhalt berechnen – auch bei zusammengesetzten Körpern und im Alltag. Das Volumen kommt in Klasse 6.
Merke: Quader: 6 Flächen, 12 Kanten, 8 Ecken. Kantenlänge gesamt: 4 · (a + b + c). | Oberfläche Quader: O = 2ab + 2ac + 2bc. Würfel: O = 6a². | Zusammengesetzt: Berührflächen fallen weg (je zweimal).
### Lernkarte „Quader und Würfel beschreiben“
Einstieg: Ein Schuhkarton, ein Ziegelstein, eine Milchpackung: Sie haben sechs rechteckige Seiten. Ein Spielwürfel ist ein besonders regelmäßiger Fall. Diese Form heißt Quader.
Regel: Ein Quader hat 6 Flächen, 12 Kanten und 8 Ecken. Je 4 Kanten sind gleich lang.
Wörter: Kante: die Linie, an der zwei Flächen zusammenstoßen; Ecke: der Punkt, an dem drei Kanten zusammenstoßen; Würfel: ein Quader mit lauter gleich langen Kanten
Schritt 1: Ein Quader hat 12 Kanten, 8 Ecken und 6 Flächen.
Schritt 2: Je 4 Kanten sind gleich lang: hier 5 cm, 3 cm und 2 cm.
Schritt 3: Jede Länge viermal: 20 cm, 12 cm und 8 cm.
Schritt 4: Zusammen sind alle Kanten 40 cm lang.
Typischer Fehler: 5 + 3 + 2 = 10 cm ist falsch. Jede Kantenlänge kommt viermal vor: 4 · 10 cm = 40 cm.

## Aufgabe VT5-111
Man baut zwei Kantenmodelle aus Draht. Für jede Kante braucht man ein Stück Draht. Beide Modelle brauchen gleich viel Draht. Das eine ist ein Würfel mit der Kantenlänge 6 cm. Das andere ist ein Quader, der 8 cm lang und 5 cm breit ist. Wie hoch ist der Quader?
Antwort: eine Zahl

## Aufgabe VT5-112
Ein Kind soll ausrechnen, wie lang alle Kanten eines Würfels mit der Kantenlänge 5 cm zusammen sind.
Zeile 1: Ein Würfel hat 8 Kanten.
Zeile 2: Alle Kanten sind gleich lang, nämlich 5 cm.
Zeile 3: 8 · 5 cm = 40 cm.
Zeile 4: Alle Kanten zusammen sind 40 cm lang.
In welcher Zeile steckt der erste Fehler, und wie lang sind alle Kanten richtig?
Felder zum Ausfüllen: Fehler in Zeile □, alle Kanten zusammen □ cm  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-113
Ein Würfel hat die Kantenlänge 4 cm. Jede Kante wird 1 cm länger. Um wie viel cm werden alle Kanten zusammen länger?
Antwort: eine Zahl

## Aufgabe VT5-114
Ein Quader ist 6 cm lang, 3 cm breit und 2 cm hoch. Die Tabelle zeigt, wie lang die Kanten jeder Sorte zusammen sind. Wie lang sind die vier Kanten mit 3 cm zusammen? Und wie lang sind alle 12 Kanten?
[Tabelle: Länge einer Kante / 6 cm / 3 cm / 2 cm; Zahl solcher Kanten / 4 / 4 / 4; zusammen / 24 cm / ? / ?]
Felder zum Ausfüllen: 4 Kanten mit 3 cm: □ cm, alle 12 Kanten: □ cm  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-115
Mia sagt: „Ein Würfel ist auch ein Quader.“ Stimmt das?
A) Nein, denn ein Würfel hat nur Quadrate als Flächen, ein Quader nur Rechtecke.
B) Nein, denn ein Würfel hat 12 Kanten, ein Quader dagegen nur 8 Kanten.
C) Ja, denn ein Würfel hat 6 Flächen, 12 Kanten und 8 Ecken wie jeder Quader.
D) Ja, denn jeder Körper mit genau 6 Flächen ist ein Quader.
Antwort: ein Buchstabe

## Lernkarten bis „oberflaeche“
Ziel des Themas: Quader und Würfel beschreiben und ihren Oberflächeninhalt berechnen – auch bei zusammengesetzten Körpern und im Alltag. Das Volumen kommt in Klasse 6.
Merke: Quader: 6 Flächen, 12 Kanten, 8 Ecken. Kantenlänge gesamt: 4 · (a + b + c). | Oberfläche Quader: O = 2ab + 2ac + 2bc. Würfel: O = 6a². | Zusammengesetzt: Berührflächen fallen weg (je zweimal).
### Lernkarte „Quader und Würfel beschreiben“
Einstieg: Ein Schuhkarton, ein Ziegelstein, eine Milchpackung: Sie haben sechs rechteckige Seiten. Ein Spielwürfel ist ein besonders regelmäßiger Fall. Diese Form heißt Quader.
Regel: Ein Quader hat 6 Flächen, 12 Kanten und 8 Ecken. Je 4 Kanten sind gleich lang.
Wörter: Kante: die Linie, an der zwei Flächen zusammenstoßen; Ecke: der Punkt, an dem drei Kanten zusammenstoßen; Würfel: ein Quader mit lauter gleich langen Kanten
Schritt 1: Ein Quader hat 12 Kanten, 8 Ecken und 6 Flächen.
Schritt 2: Je 4 Kanten sind gleich lang: hier 5 cm, 3 cm und 2 cm.
Schritt 3: Jede Länge viermal: 20 cm, 12 cm und 8 cm.
Schritt 4: Zusammen sind alle Kanten 40 cm lang.
Typischer Fehler: 5 + 3 + 2 = 10 cm ist falsch. Jede Kantenlänge kommt viermal vor: 4 · 10 cm = 40 cm.
### Lernkarte „Oberflächeninhalt des Quaders“
Einstieg: Du willst einen Schuhkarton ganz mit Geschenkpapier bekleben. Oben, unten, vorne, hinten, links und rechts: Alle sechs Flächen zusammen ergeben den Oberflächeninhalt.
Regel: Addiere alle 6 Flächen, je zwei sind gleich groß. Beim Würfel: O = 6 · a · a.
Wörter: Oberflächeninhalt: alle 6 Flächen zusammengezählt; abgekürzt O; Flächenpaar: zwei gegenüberliegende, gleich große Flächen
Schritt 1: Oben und unten: 2 · 5 cm · 3 cm = 30 cm². [Tabelle: oben und unten / 2 / 5 cm · 3 cm / 30 cm²; vorne und hinten / 2 / 5 cm · 2 cm / ?; links und rechts / 2 / 3 cm · 2 cm / ?]
Schritt 2: Vorne und hinten: 2 · 5 cm · 2 cm = 20 cm². [Tabelle: oben und unten / 2 / 5 cm · 3 cm / 30 cm²; vorne und hinten / 2 / 5 cm · 2 cm / 20 cm²; links und rechts / 2 / 3 cm · 2 cm / ?]
Schritt 3: Links und rechts: 2 · 3 cm · 2 cm = 12 cm². [Tabelle: oben und unten / 2 / 5 cm · 3 cm / 30 cm²; vorne und hinten / 2 / 5 cm · 2 cm / 20 cm²; links und rechts / 2 / 3 cm · 2 cm / 12 cm²]
Schritt 4: Jedes Flächenpaar addiert: 30 + 20 + 12 = 62 cm². [Tabelle: oben und unten / 2 / 5 cm · 3 cm / 30 cm²; vorne und hinten / 2 / 5 cm · 2 cm / 20 cm²; links und rechts / 2 / 3 cm · 2 cm / 12 cm²; alle 6 /  /  / 62 cm²]
Typischer Fehler: Nur die drei sichtbaren Flächen addieren ergibt 31 cm². Auch der Boden will beklebt werden: Es ist doppelt so viel.

## Aufgabe VT5-116
Ein Würfel hat die Kantenlänge 4 cm. Ein Quader ist 8 cm lang, 4 cm breit und 2 cm hoch. Um wie viele cm² ist die Oberfläche des Quaders größer als die des Würfels?
Antwort: eine Zahl

## Aufgabe VT5-117
Ein Quader ist 6 cm lang, 4 cm breit und 3 cm hoch. Ein Kind berechnet die Oberfläche.
Zeile 1: Ein Quader hat 6 Flächen.
Zeile 2: Beim Würfel rechnet man O = 6 · a · a.
Zeile 3: Hier gilt das auch: O = 6 · 6 · 4 = 144 cm².
Zeile 4: Die Oberfläche ist 144 cm².
In welcher Zeile steckt der erste Fehler, und wie groß ist die Oberfläche richtig?
Felder zum Ausfüllen: Fehler in Zeile □, Oberfläche □ cm²  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-118
Ein Quader ist 5 cm lang, 3 cm breit und 2 cm hoch. Welche Rechnung gibt seinen Oberflächeninhalt?
A) 2 · 5 · 3 + 2 · 5 · 2 + 2 · 3 · 2, denn jedes Flächenpaar kommt zweimal vor.
B) 5 · 3 · 2, denn man multipliziert alle drei Kantenlängen miteinander.
C) 5 · 3 + 5 · 2 + 3 · 2, denn man addiert die drei verschiedenen Flächen einmal.
D) 6 · 5 · 5, denn ein Quader hat 6 gleich große Flächen.
Antwort: ein Buchstabe

## Aufgabe VT5-119
Ein Quader ist 8 cm lang, 5 cm breit und 3 cm hoch. Die Tabelle zeigt die Flächenpaare. Wie groß sind die Flächen vorne und hinten zusammen? Und wie groß ist die ganze Oberfläche?
[Tabelle: Flächenpaar / Anzahl / Rechnung / cm²; oben und unten / 2 / 8 · 5 / 80; vorne und hinten / 2 / 8 · 3 / ?; links und rechts / 2 / 5 · 3 / ?]
Felder zum Ausfüllen: vorne und hinten: □ cm², ganze Oberfläche: □ cm²  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-120
Ein Würfel hat einen Oberflächeninhalt von 150 cm². Wie lang ist eine Kante in cm?
Antwort: eine Zahl

## Lernkarten bis „sachaufgaben“
Ziel des Themas: Quader und Würfel beschreiben und ihren Oberflächeninhalt berechnen – auch bei zusammengesetzten Körpern und im Alltag. Das Volumen kommt in Klasse 6.
Merke: Quader: 6 Flächen, 12 Kanten, 8 Ecken. Kantenlänge gesamt: 4 · (a + b + c). | Oberfläche Quader: O = 2ab + 2ac + 2bc. Würfel: O = 6a². | Zusammengesetzt: Berührflächen fallen weg (je zweimal).
### Lernkarte „Quader und Würfel beschreiben“
Einstieg: Ein Schuhkarton, ein Ziegelstein, eine Milchpackung: Sie haben sechs rechteckige Seiten. Ein Spielwürfel ist ein besonders regelmäßiger Fall. Diese Form heißt Quader.
Regel: Ein Quader hat 6 Flächen, 12 Kanten und 8 Ecken. Je 4 Kanten sind gleich lang.
Wörter: Kante: die Linie, an der zwei Flächen zusammenstoßen; Ecke: der Punkt, an dem drei Kanten zusammenstoßen; Würfel: ein Quader mit lauter gleich langen Kanten
Schritt 1: Ein Quader hat 12 Kanten, 8 Ecken und 6 Flächen.
Schritt 2: Je 4 Kanten sind gleich lang: hier 5 cm, 3 cm und 2 cm.
Schritt 3: Jede Länge viermal: 20 cm, 12 cm und 8 cm.
Schritt 4: Zusammen sind alle Kanten 40 cm lang.
Typischer Fehler: 5 + 3 + 2 = 10 cm ist falsch. Jede Kantenlänge kommt viermal vor: 4 · 10 cm = 40 cm.
### Lernkarte „Oberflächeninhalt des Quaders“
Einstieg: Du willst einen Schuhkarton ganz mit Geschenkpapier bekleben. Oben, unten, vorne, hinten, links und rechts: Alle sechs Flächen zusammen ergeben den Oberflächeninhalt.
Regel: Addiere alle 6 Flächen, je zwei sind gleich groß. Beim Würfel: O = 6 · a · a.
Wörter: Oberflächeninhalt: alle 6 Flächen zusammengezählt; abgekürzt O; Flächenpaar: zwei gegenüberliegende, gleich große Flächen
Schritt 1: Oben und unten: 2 · 5 cm · 3 cm = 30 cm². [Tabelle: oben und unten / 2 / 5 cm · 3 cm / 30 cm²; vorne und hinten / 2 / 5 cm · 2 cm / ?; links und rechts / 2 / 3 cm · 2 cm / ?]
Schritt 2: Vorne und hinten: 2 · 5 cm · 2 cm = 20 cm². [Tabelle: oben und unten / 2 / 5 cm · 3 cm / 30 cm²; vorne und hinten / 2 / 5 cm · 2 cm / 20 cm²; links und rechts / 2 / 3 cm · 2 cm / ?]
Schritt 3: Links und rechts: 2 · 3 cm · 2 cm = 12 cm². [Tabelle: oben und unten / 2 / 5 cm · 3 cm / 30 cm²; vorne und hinten / 2 / 5 cm · 2 cm / 20 cm²; links und rechts / 2 / 3 cm · 2 cm / 12 cm²]
Schritt 4: Jedes Flächenpaar addiert: 30 + 20 + 12 = 62 cm². [Tabelle: oben und unten / 2 / 5 cm · 3 cm / 30 cm²; vorne und hinten / 2 / 5 cm · 2 cm / 20 cm²; links und rechts / 2 / 3 cm · 2 cm / 12 cm²; alle 6 /  /  / 62 cm²]
Typischer Fehler: Nur die drei sichtbaren Flächen addieren ergibt 31 cm². Auch der Boden will beklebt werden: Es ist doppelt so viel.
### Lernkarte „Oberflächen im Alltag“
Einstieg: Ein Aquarium ist oben offen, es hat keinen Deckel. Wer das Glas ausrechnet, darf den Deckel nicht mitzählen. Überlege zuerst, welche Flächen wirklich da sind.
Regel: Zähle nur die Flächen, die wirklich da sind. Aquarium ohne Deckel, Zimmer ohne Boden, Fenster abziehen.
Wörter: Aquarium: ein Glasbehälter für Fische; keinen Deckel: die obere Fläche fehlt
Schritt 1: Das Aquarium ist 60 cm lang, 30 cm breit und 40 cm hoch.
Schritt 2: Boden: 60 · 30 = 1 800 cm². [Tabelle: Boden / 60 · 30 / 1 800; vorne, hinten / 2 · 60 · 40 / ?; links, rechts / 2 · 30 · 40 / ?; Deckel / fehlt / 0; Glas / zusammen / ?]
Schritt 3: Wände: 4 800 cm² vorne und hinten, 2 400 cm² links und rechts. [Tabelle: Boden / 60 · 30 / 1 800; vorne, hinten / 2 · 60 · 40 / 4 800; links, rechts / 2 · 30 · 40 / 2 400; Deckel / fehlt / 0; Glas / zusammen / ?]
Schritt 4: Glas zusammen: 1 800 + 4 800 + 2 400 = 9 000 cm². [Tabelle: Boden / 60 · 30 / 1 800; vorne, hinten / 2 · 60 · 40 / 4 800; links, rechts / 2 · 30 · 40 / 2 400; Deckel / fehlt / 0; Glas / zusammen / 9 000]
Typischer Fehler: Die volle Oberfläche nehmen, obwohl der Deckel fehlt, ist falsch. Zähle nur das Glas, das es wirklich gibt.

## Aufgabe VT5-121
Ein Zimmer ist 5 m lang, 4 m breit und 3 m hoch. Die vier Wände und die Decke werden gestrichen, der Boden nicht. Eine Tür von 2 m² und ein Fenster von 3 m² werden nicht gestrichen. Wie viele m² werden gestrichen?
Antwort: eine Zahl

## Aufgabe VT5-122
Eine Holzkiste ist oben offen, sie hat keinen Deckel. Sie ist 50 cm lang, 30 cm breit und 20 cm hoch. Ein Kind berechnet das Holz.
Zeile 1: Boden: 50 · 30 = 1 500 cm².
Zeile 2: Vorne und hinten: 2 · 50 · 20 = 2 000 cm².
Zeile 3: Links und rechts: 2 · 30 · 20 = 1 200 cm².
Zeile 4: Der Deckel gehört auch dazu: 1 500 cm². Zusammen sind es 6 200 cm².
In welcher Zeile steckt der erste Fehler, und wie viel cm² Holz braucht man richtig?
Felder zum Ausfüllen: Fehler in Zeile □, Holz □ cm²  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-123
Ein Aquarium ist oben offen. Es ist 50 cm lang, 30 cm breit und 40 cm hoch. Ben rechnet das Glas mit 2 · 50 · 30 + 2 · 50 · 40 + 2 · 30 · 40. Sein Ergebnis ist zu groß. Warum?
A) Der Boden braucht kein Glas, denn das Aquarium steht ja darauf.
B) Oben fehlt das Glas, denn deshalb darf man die Fläche 50 · 30 nur einmal rechnen.
C) Die Wände zählt man nur einmal, denn sie liegen doppelt aufeinander.
D) Das Ergebnis ist nicht zu groß, denn zu einem Aquarium gehören alle sechs Flächen.
Antwort: ein Buchstabe

## Aufgabe VT5-124
Ein Schwimmbecken ist 10 m lang, 5 m breit und 2 m tief. Es ist oben offen. Innen werden Boden und Wände gefliest. Wie viel m² sind die langen Wände zusammen? Und wie viel m² werden insgesamt gefliest?
[Tabelle: Fläche / Rechnung / m²; Boden / 10 · 5 / 50; lange Wände / 2 · 10 · 2 / ?; kurze Wände / 2 · 5 · 2 / ?; oben / fehlt / 0]
Felder zum Ausfüllen: lange Wände: □ m², insgesamt: □ m²  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-125
Eine Kiste ist oben offen und hat einen quadratischen Boden: 20 cm lang und 20 cm breit. Für Boden und Wände braucht man zusammen 1 200 cm² Holz. Wie hoch ist die Kiste in cm?
Antwort: eine Zahl

## Lernkarten bis „zusammengesetzt“
Ziel des Themas: Quader und Würfel beschreiben und ihren Oberflächeninhalt berechnen – auch bei zusammengesetzten Körpern und im Alltag. Das Volumen kommt in Klasse 6.
Merke: Quader: 6 Flächen, 12 Kanten, 8 Ecken. Kantenlänge gesamt: 4 · (a + b + c). | Oberfläche Quader: O = 2ab + 2ac + 2bc. Würfel: O = 6a². | Zusammengesetzt: Berührflächen fallen weg (je zweimal).
### Lernkarte „Quader und Würfel beschreiben“
Einstieg: Ein Schuhkarton, ein Ziegelstein, eine Milchpackung: Sie haben sechs rechteckige Seiten. Ein Spielwürfel ist ein besonders regelmäßiger Fall. Diese Form heißt Quader.
Regel: Ein Quader hat 6 Flächen, 12 Kanten und 8 Ecken. Je 4 Kanten sind gleich lang.
Wörter: Kante: die Linie, an der zwei Flächen zusammenstoßen; Ecke: der Punkt, an dem drei Kanten zusammenstoßen; Würfel: ein Quader mit lauter gleich langen Kanten
Schritt 1: Ein Quader hat 12 Kanten, 8 Ecken und 6 Flächen.
Schritt 2: Je 4 Kanten sind gleich lang: hier 5 cm, 3 cm und 2 cm.
Schritt 3: Jede Länge viermal: 20 cm, 12 cm und 8 cm.
Schritt 4: Zusammen sind alle Kanten 40 cm lang.
Typischer Fehler: 5 + 3 + 2 = 10 cm ist falsch. Jede Kantenlänge kommt viermal vor: 4 · 10 cm = 40 cm.
### Lernkarte „Oberflächeninhalt des Quaders“
Einstieg: Du willst einen Schuhkarton ganz mit Geschenkpapier bekleben. Oben, unten, vorne, hinten, links und rechts: Alle sechs Flächen zusammen ergeben den Oberflächeninhalt.
Regel: Addiere alle 6 Flächen, je zwei sind gleich groß. Beim Würfel: O = 6 · a · a.
Wörter: Oberflächeninhalt: alle 6 Flächen zusammengezählt; abgekürzt O; Flächenpaar: zwei gegenüberliegende, gleich große Flächen
Schritt 1: Oben und unten: 2 · 5 cm · 3 cm = 30 cm². [Tabelle: oben und unten / 2 / 5 cm · 3 cm / 30 cm²; vorne und hinten / 2 / 5 cm · 2 cm / ?; links und rechts / 2 / 3 cm · 2 cm / ?]
Schritt 2: Vorne und hinten: 2 · 5 cm · 2 cm = 20 cm². [Tabelle: oben und unten / 2 / 5 cm · 3 cm / 30 cm²; vorne und hinten / 2 / 5 cm · 2 cm / 20 cm²; links und rechts / 2 / 3 cm · 2 cm / ?]
Schritt 3: Links und rechts: 2 · 3 cm · 2 cm = 12 cm². [Tabelle: oben und unten / 2 / 5 cm · 3 cm / 30 cm²; vorne und hinten / 2 / 5 cm · 2 cm / 20 cm²; links und rechts / 2 / 3 cm · 2 cm / 12 cm²]
Schritt 4: Jedes Flächenpaar addiert: 30 + 20 + 12 = 62 cm². [Tabelle: oben und unten / 2 / 5 cm · 3 cm / 30 cm²; vorne und hinten / 2 / 5 cm · 2 cm / 20 cm²; links und rechts / 2 / 3 cm · 2 cm / 12 cm²; alle 6 /  /  / 62 cm²]
Typischer Fehler: Nur die drei sichtbaren Flächen addieren ergibt 31 cm². Auch der Boden will beklebt werden: Es ist doppelt so viel.
### Lernkarte „Oberflächen im Alltag“
Einstieg: Ein Aquarium ist oben offen, es hat keinen Deckel. Wer das Glas ausrechnet, darf den Deckel nicht mitzählen. Überlege zuerst, welche Flächen wirklich da sind.
Regel: Zähle nur die Flächen, die wirklich da sind. Aquarium ohne Deckel, Zimmer ohne Boden, Fenster abziehen.
Wörter: Aquarium: ein Glasbehälter für Fische; keinen Deckel: die obere Fläche fehlt
Schritt 1: Das Aquarium ist 60 cm lang, 30 cm breit und 40 cm hoch.
Schritt 2: Boden: 60 · 30 = 1 800 cm². [Tabelle: Boden / 60 · 30 / 1 800; vorne, hinten / 2 · 60 · 40 / ?; links, rechts / 2 · 30 · 40 / ?; Deckel / fehlt / 0; Glas / zusammen / ?]
Schritt 3: Wände: 4 800 cm² vorne und hinten, 2 400 cm² links und rechts. [Tabelle: Boden / 60 · 30 / 1 800; vorne, hinten / 2 · 60 · 40 / 4 800; links, rechts / 2 · 30 · 40 / 2 400; Deckel / fehlt / 0; Glas / zusammen / ?]
Schritt 4: Glas zusammen: 1 800 + 4 800 + 2 400 = 9 000 cm². [Tabelle: Boden / 60 · 30 / 1 800; vorne, hinten / 2 · 60 · 40 / 4 800; links, rechts / 2 · 30 · 40 / 2 400; Deckel / fehlt / 0; Glas / zusammen / 9 000]
Typischer Fehler: Die volle Oberfläche nehmen, obwohl der Deckel fehlt, ist falsch. Zähle nur das Glas, das es wirklich gibt.
### Lernkarte „Zusammengesetzte Körper“
Einstieg: Du klebst drei Spielwürfel zu einer Reihe zusammen und malst sie an. Die Klebeflächen kannst du nicht anmalen, sie liegen innen. Sie heißen Berührflächen.
Regel: Einzeloberflächen addieren, dann jede Berührfläche zweimal abziehen.
Wörter: Berührfläche: eine Fläche, an der zwei Körper aneinanderstoßen; sie liegt innen
Schritt 1: Jeder Würfel hat 6 Quadrate zu 1 cm²: zusammen 18.
Schritt 2: An 2 Klebestellen liegen je 2 Quadrate aufeinander: 4 fallen weg.
Schritt 3: 18 − 4 = 14. Die Oberfläche ist 14 cm².
Typischer Fehler: 3 · 6 cm² = 18 cm² ist falsch. Die Berührflächen liegen innen und gehören nicht zur Oberfläche.

## Aufgabe VT5-126
Aus vier gleichen Würfeln mit der Kantenlänge 1 cm werden zwei Körper geklebt. Körper A ist eine Reihe aus 4 Würfeln. Körper B ist ein flaches Quadrat aus 2 mal 2 Würfeln. Um wie viele cm² ist die Oberfläche von B kleiner als die von A?
Antwort: eine Zahl

## Aufgabe VT5-127
Zwei Würfel mit der Kantenlänge 3 cm werden mit einer Fläche zusammengeklebt. Ein Kind berechnet die Oberfläche.
Zeile 1: Ein Würfel hat O = 6 · 3 · 3 = 54 cm².
Zeile 2: Zwei Würfel haben 2 · 54 = 108 cm².
Zeile 3: Die Berührfläche ist 3 · 3 = 9 cm².
Zeile 4: Die Oberfläche ist 108 − 9 = 99 cm².
In welcher Zeile steckt der erste Fehler, und wie groß ist die Oberfläche richtig?
Felder zum Ausfüllen: Fehler in Zeile □, Oberfläche □ cm²  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-128
Drei Würfel mit der Kantenlänge 1 cm sind in einer Reihe verklebt. Ein vierter Würfel wird an das Ende der Reihe geklebt. Um wie viele cm² wird die Oberfläche größer?
Antwort: eine Zahl

## Aufgabe VT5-129
Würfel mit der Kantenlänge 1 cm liegen in einer Reihe. Die Tabelle zeigt die Oberfläche für 1, 2, 3 und 4 Würfel. Welche Oberfläche hat die Reihe aus 4 Würfeln? Und die aus 6 Würfeln?
[Tabelle: Zahl der Würfel / 1 / 2 / 3 / 4; Oberfläche in cm² / 6 / 10 / 14 / ?]
Felder zum Ausfüllen: 4 Würfel: □ cm², 6 Würfel: □ cm²  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-130
Zwei Würfel werden mit einer Fläche zusammengeklebt. Warum zieht man die Berührfläche bei der Oberfläche zweimal ab?
A) Denn Flächen, die innen liegen, zählen doppelt so viel wie die außen.
B) Denn dann ist die Oberfläche am Ende immer eine gerade Zahl.
C) Denn die Berührfläche ist beim zweiten Würfel größer als beim ersten.
D) Denn an der Klebestelle verschwindet je eine Fläche von jedem der beiden Würfel.
Antwort: ein Buchstabe

## Lernkarten bis „verstehen“
Ziel des Themas: Quader und Würfel beschreiben und ihren Oberflächeninhalt berechnen – auch bei zusammengesetzten Körpern und im Alltag. Das Volumen kommt in Klasse 6.
Merke: Quader: 6 Flächen, 12 Kanten, 8 Ecken. Kantenlänge gesamt: 4 · (a + b + c). | Oberfläche Quader: O = 2ab + 2ac + 2bc. Würfel: O = 6a². | Zusammengesetzt: Berührflächen fallen weg (je zweimal).
### Lernkarte „Quader und Würfel beschreiben“
Einstieg: Ein Schuhkarton, ein Ziegelstein, eine Milchpackung: Sie haben sechs rechteckige Seiten. Ein Spielwürfel ist ein besonders regelmäßiger Fall. Diese Form heißt Quader.
Regel: Ein Quader hat 6 Flächen, 12 Kanten und 8 Ecken. Je 4 Kanten sind gleich lang.
Wörter: Kante: die Linie, an der zwei Flächen zusammenstoßen; Ecke: der Punkt, an dem drei Kanten zusammenstoßen; Würfel: ein Quader mit lauter gleich langen Kanten
Schritt 1: Ein Quader hat 12 Kanten, 8 Ecken und 6 Flächen.
Schritt 2: Je 4 Kanten sind gleich lang: hier 5 cm, 3 cm und 2 cm.
Schritt 3: Jede Länge viermal: 20 cm, 12 cm und 8 cm.
Schritt 4: Zusammen sind alle Kanten 40 cm lang.
Typischer Fehler: 5 + 3 + 2 = 10 cm ist falsch. Jede Kantenlänge kommt viermal vor: 4 · 10 cm = 40 cm.
### Lernkarte „Oberflächeninhalt des Quaders“
Einstieg: Du willst einen Schuhkarton ganz mit Geschenkpapier bekleben. Oben, unten, vorne, hinten, links und rechts: Alle sechs Flächen zusammen ergeben den Oberflächeninhalt.
Regel: Addiere alle 6 Flächen, je zwei sind gleich groß. Beim Würfel: O = 6 · a · a.
Wörter: Oberflächeninhalt: alle 6 Flächen zusammengezählt; abgekürzt O; Flächenpaar: zwei gegenüberliegende, gleich große Flächen
Schritt 1: Oben und unten: 2 · 5 cm · 3 cm = 30 cm². [Tabelle: oben und unten / 2 / 5 cm · 3 cm / 30 cm²; vorne und hinten / 2 / 5 cm · 2 cm / ?; links und rechts / 2 / 3 cm · 2 cm / ?]
Schritt 2: Vorne und hinten: 2 · 5 cm · 2 cm = 20 cm². [Tabelle: oben und unten / 2 / 5 cm · 3 cm / 30 cm²; vorne und hinten / 2 / 5 cm · 2 cm / 20 cm²; links und rechts / 2 / 3 cm · 2 cm / ?]
Schritt 3: Links und rechts: 2 · 3 cm · 2 cm = 12 cm². [Tabelle: oben und unten / 2 / 5 cm · 3 cm / 30 cm²; vorne und hinten / 2 / 5 cm · 2 cm / 20 cm²; links und rechts / 2 / 3 cm · 2 cm / 12 cm²]
Schritt 4: Jedes Flächenpaar addiert: 30 + 20 + 12 = 62 cm². [Tabelle: oben und unten / 2 / 5 cm · 3 cm / 30 cm²; vorne und hinten / 2 / 5 cm · 2 cm / 20 cm²; links und rechts / 2 / 3 cm · 2 cm / 12 cm²; alle 6 /  /  / 62 cm²]
Typischer Fehler: Nur die drei sichtbaren Flächen addieren ergibt 31 cm². Auch der Boden will beklebt werden: Es ist doppelt so viel.
### Lernkarte „Oberflächen im Alltag“
Einstieg: Ein Aquarium ist oben offen, es hat keinen Deckel. Wer das Glas ausrechnet, darf den Deckel nicht mitzählen. Überlege zuerst, welche Flächen wirklich da sind.
Regel: Zähle nur die Flächen, die wirklich da sind. Aquarium ohne Deckel, Zimmer ohne Boden, Fenster abziehen.
Wörter: Aquarium: ein Glasbehälter für Fische; keinen Deckel: die obere Fläche fehlt
Schritt 1: Das Aquarium ist 60 cm lang, 30 cm breit und 40 cm hoch.
Schritt 2: Boden: 60 · 30 = 1 800 cm². [Tabelle: Boden / 60 · 30 / 1 800; vorne, hinten / 2 · 60 · 40 / ?; links, rechts / 2 · 30 · 40 / ?; Deckel / fehlt / 0; Glas / zusammen / ?]
Schritt 3: Wände: 4 800 cm² vorne und hinten, 2 400 cm² links und rechts. [Tabelle: Boden / 60 · 30 / 1 800; vorne, hinten / 2 · 60 · 40 / 4 800; links, rechts / 2 · 30 · 40 / 2 400; Deckel / fehlt / 0; Glas / zusammen / ?]
Schritt 4: Glas zusammen: 1 800 + 4 800 + 2 400 = 9 000 cm². [Tabelle: Boden / 60 · 30 / 1 800; vorne, hinten / 2 · 60 · 40 / 4 800; links, rechts / 2 · 30 · 40 / 2 400; Deckel / fehlt / 0; Glas / zusammen / 9 000]
Typischer Fehler: Die volle Oberfläche nehmen, obwohl der Deckel fehlt, ist falsch. Zähle nur das Glas, das es wirklich gibt.
### Lernkarte „Zusammengesetzte Körper“
Einstieg: Du klebst drei Spielwürfel zu einer Reihe zusammen und malst sie an. Die Klebeflächen kannst du nicht anmalen, sie liegen innen. Sie heißen Berührflächen.
Regel: Einzeloberflächen addieren, dann jede Berührfläche zweimal abziehen.
Wörter: Berührfläche: eine Fläche, an der zwei Körper aneinanderstoßen; sie liegt innen
Schritt 1: Jeder Würfel hat 6 Quadrate zu 1 cm²: zusammen 18.
Schritt 2: An 2 Klebestellen liegen je 2 Quadrate aufeinander: 4 fallen weg.
Schritt 3: 18 − 4 = 14. Die Oberfläche ist 14 cm².
Typischer Fehler: 3 · 6 cm² = 18 cm² ist falsch. Die Berührflächen liegen innen und gehören nicht zur Oberfläche.
### Lernkarte „Quader-Aussagen prüfen“
Einstieg: Zwei Geschenkkartons sind Würfel, der große hat doppelt so lange Kanten. Braucht er doppelt so viel Papier? Das prüfst du mit einem Zahlenbeispiel.
Regel: Prüfe Aussagen mit einem Zahlenbeispiel. Achte darauf, ob cm, cm² oder cm³ gefragt ist.
Wörter: Zahlenbeispiel: eine Rechnung mit ausgedachten, bequemen Zahlen
Schritt 1: Kante 1 cm: O = 6 · 1 · 1 = 6 cm².
Schritt 2: Kante 2 cm: O = 6 · 2 · 2 = 24 cm². [Bild ohne Text]
Schritt 3: 24 ist viermal 6. Doppelt so viel Papier stimmt also nicht.
Typischer Fehler: Kanten, Oberfläche und Volumen wachsen verschieden. Bei doppelter Kante: Oberfläche vierfach, Volumen achtfach.

## Aufgabe VT5-131
Mia sagt: „Wenn ich bei einem Würfel jede Kante dreimal so lang mache, wird die Oberfläche auch dreimal so groß.“ Was stimmt?
A) Richtig, denn bei 1 cm Kante ist O = 6 cm², bei 3 cm Kante 18 cm², und 18 ist das Dreifache von 6.
B) Richtig, denn wenn jede Kante dreimal so lang ist, wird auch jede Fläche dreimal so lang.
C) Falsch, denn bei 1 cm Kante ist O = 6 cm², bei 3 cm Kante 54 cm², und 54 ist das Neunfache von 6.
D) Falsch, denn die Oberfläche wird dann sechsmal so groß, weil ein Würfel sechs Flächen hat.
Antwort: ein Buchstabe

## Aufgabe VT5-132
Würfel A hat die Kantenlänge 3 cm, Würfel B die Kantenlänge 6 cm. Ein Kind berechnet die Oberfläche von Würfel B.
Zeile 1: Würfel A: O = 6 · 3 · 3 = 54 cm².
Zeile 2: Die Kante von B ist doppelt so lang, also ist auch die Oberfläche doppelt so groß.
Zeile 3: Würfel B: O = 2 · 54 = 108 cm².
Zeile 4: Würfel B hat die Oberfläche 108 cm².
In welcher Zeile steckt der erste Fehler, und wie groß ist die Oberfläche von Würfel B richtig?
Felder zum Ausfüllen: Fehler in Zeile □, Oberfläche von B □ cm²  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-133
Tom rechnet die Oberfläche eines Quaders mit den Kanten 2 cm, 3 cm und 4 cm so: 2 · 3 · 4 = 24 cm². Was stimmt?
A) Falsch, denn die sechs Flächen müssen addiert werden: Es sind 52 cm².
B) Richtig, denn man muss die drei Kantenlängen miteinander malnehmen.
C) Falsch, denn nur die Einheit stimmt nicht: Es müsste cm sein, die 24 bleibt.
D) Richtig, denn die Oberfläche rechnet man mit Länge mal Breite mal Höhe.
Antwort: ein Buchstabe

## Aufgabe VT5-134
Ein Würfel hat die Kantenlänge 6 cm. Dann wird die Kante halbiert. Wie groß ist die Oberfläche des kleinen Würfels? Wievielmal so groß ist die Oberfläche des großen Würfels?
Felder zum Ausfüllen: kleiner Würfel: □ cm², großer Würfel: □-mal so groß  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT5-135
Lena sagt: „Wenn bei zwei Quadern alle Kanten zusammen gleich lang sind, haben sie auch dieselbe Oberfläche.“ Prüfe das mit zwei Quadern. Quader A ist 6 cm lang, 2 cm breit und 2 cm hoch. Quader B ist 4 cm lang, 3 cm breit und 3 cm hoch. Wie lang sind alle Kanten von A zusammen? Wie groß ist die Oberfläche von A? Und die von B?
Felder zum Ausfüllen: Kanten von A: □ cm, O von A: □ cm², O von B: □ cm²  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder
