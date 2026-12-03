# Blindlösung bruch.brueche (Klasse 6)

Hinweis: Die Bilder der Lernkarten sind hier als Text wiedergegeben (Tabellen, Äste, Linien); Zeichnungen ohne Text fehlen.
Du bist ein Kind der 6. Klasse und löst Aufgaben nur mit dem, was in den Lernkarten (Erklärungen) und im Aufgabentext steht.
Du hast keine anderen Hilfen. Für JEDE Aufgabe gib an:
1. deine Antwort. FORMAT: Auswahl: ein Buchstabe "A" bis "D". Zahl: eine JSON-Zahl mit Dezimalpunkt (zum Beispiel 4 oder 2.5), ohne Einheit. Felder (□): eine JSON-Liste von Zahlen in der Reihenfolge der Felder, zum Beispiel [3, 9],
2. "unbekannte_woerter": jedes Wort oder Zeichen, das du aus den Lernkarten nicht kennst oder nicht verstehst (Liste; wenn keins: ["keins"]),
3. "zweite_lesart": jede zweite mögliche Lesart des Textes oder der Optionen, bei der eine andere Antwort herauskäme (Text; wenn keine: "keine"),
4. "lesen": "einmal", wenn du die Aufgabe beim ersten Lesen verstanden hast, sonst "zweimal",
5. "unsicher": wenn du dir bei der Antwort unsicher bist: warum (sonst "").
Gib das Ergebnis als JSON-Objekt aus, ein Eintrag je Aufgabe: {"VT8-001": {"antwort": ..., "unbekannte_woerter": [...], "zweite_lesart": "...", "lesen": "einmal", "unsicher": ""}, ...}


## Lernkarten bis „ggt“
Ziel des Themas: Anteile als Brüche deuten und berechnen, Brüche erweitern, kürzen, vergleichen und am Zahlenstrahl darstellen.
Merke: Bruchteil von: durch den Nenner, mal den Zähler. | Anteil = Teil : Ganzes, dann kürzen. | Ganzes: durch den Zähler, mal den Nenner. | ggT: größter gemeinsamer Teiler – damit kürzt du vollständig. kgV: kleinstes gemeinsames Vielfaches – der Hauptnenner. | Erweitern und Kürzen ändern den Wert nicht. | Vergleichen: auf den Hauptnenner bringen, dann Zähler vergleichen.
### Lernkarte „Bruchteil einer Größe berechnen“
Einstieg: In der Klassenkasse liegen 20 €. Drei Viertel davon sollen für Getränke ausgegeben werden. Das ist ein Bruchteil von 20 €.
Regel: Erst durch den Nenner, dann mal den Zähler. So sind 3/4 von 20 € genau 15 €.
Wörter: Bruchteil: ein Teil eines Ganzen, z. B. 3/4 von 20 €; Nenner: die Zahl unter dem Strich: in wie viele gleiche Teile du das Ganze teilst; Zähler: die Zahl über dem Strich: wie viele Teile du nimmst
Schritt 1: Der Nenner 4 sagt: Teile die 20 € in 4 gleiche Teile.
Schritt 2: Ein Teil ist 20 € : 4 = 5 €. [Bild ohne Text]
Schritt 3: Der Zähler 3 sagt: Nimm 3 Teile. 3 · 5 € = 15 €. [Bild ohne Text]
Typischer Fehler: Erst durch 3, dann mal 4 ergibt etwa 26,67 €. Das ist mehr, als in der Kasse liegt!
### Lernkarte „Welcher Anteil ist das?“
Einstieg: Von den 30 Kindern der Klasse spielen 12 ein Instrument. Sie gründen eine Band für das Fest. Welcher Anteil der Klasse ist das?
Regel: Anteil ist Teil durch Ganzes. Der Teil kommt in den Zähler, das Ganze in den Nenner. Dann kürzen.
Wörter: Anteil: Teil durch Ganzes, als Bruch geschrieben; kürzen: Zähler und Nenner durch dieselbe Zahl teilen; der Wert bleibt gleich
Schritt 1: 12 von 30 Kindern spielen ein Instrument. Das ist der Bruch 12/30. [Bild ohne Text]
Schritt 2: Fasse je 6 Kinder zusammen. Dann gibt es 5 Gruppen, 2 davon spielen. [Tabelle: teile / gefaerbt / teil_text]
Schritt 3: Das heißt: durch 6 kürzen. Der Anteil ist 2/5.
Typischer Fehler: 30/12 hieße „30 von 12“. Dann gäbe es mehr Musiker als Kinder. Der Teil steht oben, das Ganze unten.
### Lernkarte „Das Ganze aus einem Teil finden“
Einstieg: Die Band sagt: „Wir sind 2/5 der Klasse, nämlich 12 Kinder“. Wie viele Kinder hat die Klasse? Du suchst rückwärts das Ganze.
Regel: Rückwärts teilst du durch den Zähler und nimmst mal den Nenner. So kommst du vom Teil zum Ganzen.
Wörter: Ganze: alles zusammen, hier die ganze Klasse; rückwärts: vom bekannten Teil zurück zum Ganzen rechnen
Schritt 1: 2 Fünftel sind 12 Kinder. Ein Fünftel sind 12 : 2 = 6 Kinder. [Bild ohne Text]
Schritt 2: Die ganze Klasse hat 5 Fünftel: 6 · 5 = 30 Kinder. [Bild ohne Text]
Typischer Fehler: 2/5 von 12 sind 4,8 Kinder – weniger als die Band selbst! Rückwärts heißt: durch den Zähler, mal den Nenner.
### Lernkarte „Brüche erweitern“
Einstieg: Eine Tafel Schokolade hat 4 Riegel, du bekommst 3. Dann wird jeder Riegel in 5 Stücke gebrochen. Du hast mehr Stücke, aber gleich viel Schokolade: Erweitern.
Regel: Beim Erweitern nimmst du Zähler und Nenner mit derselben Zahl mal. Der Wert bleibt gleich.
Wörter: Erweitern: Zähler und Nenner mit derselben Zahl malnehmen; der Wert bleibt gleich
Schritt 1: Du hast 3 von 4 Riegeln, also 3/4 der Tafel.
Schritt 2: Jeder Riegel wird in 5 Stücke gebrochen: 4 · 5 = 20 Stücke. [Tabelle: teile / gefaerbt]
Schritt 3: Deine 3 Riegel sind jetzt 3 · 5 = 15 Stücke. Also 3/4 = 15/20. [Tabelle: teile / gefaerbt / teil_text]
Typischer Fehler: 3/4 = 3/20 ist falsch: Dann hättest du nur 3 kleine Stücke. Zähler und Nenner werden mit derselben Zahl malgenommen.
### Lernkarte „Größter gemeinsamer Teiler (ggT)“
Einstieg: Für das Fest gibt es 12 Muffins und 18 Kekse. Möglichst viele Teller sollen gleich aussehen, und nichts bleibt übrig. Gesucht ist der größte gemeinsame Teiler.
Regel: Schreib die Teiler beider Zahlen auf. Der größte in beiden Listen ist der ggT.
Wörter: gemeinsame Teiler: Zahlen, die beide Zahlen ohne Rest teilen; ggT(12, 18): der größte gemeinsame Teiler von 12 und 18
Schritt 1: Teiler von 12: 1, 2, 3, 4, 6, 12. [Tabelle: 12 / 1, 2, 3, 4, 6, 12; 18 / ?]
Schritt 2: Teiler von 18: 1, 2, 3, 6, 9, 18. [Tabelle: 12 / 1, 2, 3, 4, 6, 12; 18 / 1, 2, 3, 6, 9, 18]
Schritt 3: In beiden stehen 1, 2, 3 und 6. ggT(12, 18) = 6.
Schritt 4: Also 6 Teller mit je 2 Muffins und 3 Keksen.
Typischer Fehler: Die größte Zahl aus nur einer Liste nehmen: 12 teilt 18 nicht. Bei 12 Tellern blieben Kekse übrig.

## Aufgabe VT8-021
In einer Dose liegen 36 Schokokekse, in einer zweiten mehr als 40 und weniger als 60 Butterkekse. Daraus entstehen möglichst viele gleiche Tüten mit je gleich vielen Keksen jeder Sorte, ohne Rest. Es sind genau 12 Tüten. Wie viele Butterkekse sind es? Wie viele Kekse jeder Sorte kommen in eine Tüte?
Felder zum Ausfüllen: Butterkekse: □, je Tüte Schokokekse: □, je Tüte Butterkekse: □  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Lernkarten bis „verhaeltnis_kuerzen“
Ziel des Themas: Anteile als Brüche deuten und berechnen, Brüche erweitern, kürzen, vergleichen und am Zahlenstrahl darstellen.
Merke: Bruchteil von: durch den Nenner, mal den Zähler. | Anteil = Teil : Ganzes, dann kürzen. | Ganzes: durch den Zähler, mal den Nenner. | ggT: größter gemeinsamer Teiler – damit kürzt du vollständig. kgV: kleinstes gemeinsames Vielfaches – der Hauptnenner. | Erweitern und Kürzen ändern den Wert nicht. | Vergleichen: auf den Hauptnenner bringen, dann Zähler vergleichen.
### Lernkarte „Bruchteil einer Größe berechnen“
Einstieg: In der Klassenkasse liegen 20 €. Drei Viertel davon sollen für Getränke ausgegeben werden. Das ist ein Bruchteil von 20 €.
Regel: Erst durch den Nenner, dann mal den Zähler. So sind 3/4 von 20 € genau 15 €.
Wörter: Bruchteil: ein Teil eines Ganzen, z. B. 3/4 von 20 €; Nenner: die Zahl unter dem Strich: in wie viele gleiche Teile du das Ganze teilst; Zähler: die Zahl über dem Strich: wie viele Teile du nimmst
Schritt 1: Der Nenner 4 sagt: Teile die 20 € in 4 gleiche Teile.
Schritt 2: Ein Teil ist 20 € : 4 = 5 €. [Bild ohne Text]
Schritt 3: Der Zähler 3 sagt: Nimm 3 Teile. 3 · 5 € = 15 €. [Bild ohne Text]
Typischer Fehler: Erst durch 3, dann mal 4 ergibt etwa 26,67 €. Das ist mehr, als in der Kasse liegt!
### Lernkarte „Welcher Anteil ist das?“
Einstieg: Von den 30 Kindern der Klasse spielen 12 ein Instrument. Sie gründen eine Band für das Fest. Welcher Anteil der Klasse ist das?
Regel: Anteil ist Teil durch Ganzes. Der Teil kommt in den Zähler, das Ganze in den Nenner. Dann kürzen.
Wörter: Anteil: Teil durch Ganzes, als Bruch geschrieben; kürzen: Zähler und Nenner durch dieselbe Zahl teilen; der Wert bleibt gleich
Schritt 1: 12 von 30 Kindern spielen ein Instrument. Das ist der Bruch 12/30. [Bild ohne Text]
Schritt 2: Fasse je 6 Kinder zusammen. Dann gibt es 5 Gruppen, 2 davon spielen. [Tabelle: teile / gefaerbt / teil_text]
Schritt 3: Das heißt: durch 6 kürzen. Der Anteil ist 2/5.
Typischer Fehler: 30/12 hieße „30 von 12“. Dann gäbe es mehr Musiker als Kinder. Der Teil steht oben, das Ganze unten.
### Lernkarte „Das Ganze aus einem Teil finden“
Einstieg: Die Band sagt: „Wir sind 2/5 der Klasse, nämlich 12 Kinder“. Wie viele Kinder hat die Klasse? Du suchst rückwärts das Ganze.
Regel: Rückwärts teilst du durch den Zähler und nimmst mal den Nenner. So kommst du vom Teil zum Ganzen.
Wörter: Ganze: alles zusammen, hier die ganze Klasse; rückwärts: vom bekannten Teil zurück zum Ganzen rechnen
Schritt 1: 2 Fünftel sind 12 Kinder. Ein Fünftel sind 12 : 2 = 6 Kinder. [Bild ohne Text]
Schritt 2: Die ganze Klasse hat 5 Fünftel: 6 · 5 = 30 Kinder. [Bild ohne Text]
Typischer Fehler: 2/5 von 12 sind 4,8 Kinder – weniger als die Band selbst! Rückwärts heißt: durch den Zähler, mal den Nenner.
### Lernkarte „Brüche erweitern“
Einstieg: Eine Tafel Schokolade hat 4 Riegel, du bekommst 3. Dann wird jeder Riegel in 5 Stücke gebrochen. Du hast mehr Stücke, aber gleich viel Schokolade: Erweitern.
Regel: Beim Erweitern nimmst du Zähler und Nenner mit derselben Zahl mal. Der Wert bleibt gleich.
Wörter: Erweitern: Zähler und Nenner mit derselben Zahl malnehmen; der Wert bleibt gleich
Schritt 1: Du hast 3 von 4 Riegeln, also 3/4 der Tafel.
Schritt 2: Jeder Riegel wird in 5 Stücke gebrochen: 4 · 5 = 20 Stücke. [Tabelle: teile / gefaerbt]
Schritt 3: Deine 3 Riegel sind jetzt 3 · 5 = 15 Stücke. Also 3/4 = 15/20. [Tabelle: teile / gefaerbt / teil_text]
Typischer Fehler: 3/4 = 3/20 ist falsch: Dann hättest du nur 3 kleine Stücke. Zähler und Nenner werden mit derselben Zahl malgenommen.
### Lernkarte „Größter gemeinsamer Teiler (ggT)“
Einstieg: Für das Fest gibt es 12 Muffins und 18 Kekse. Möglichst viele Teller sollen gleich aussehen, und nichts bleibt übrig. Gesucht ist der größte gemeinsame Teiler.
Regel: Schreib die Teiler beider Zahlen auf. Der größte in beiden Listen ist der ggT.
Wörter: gemeinsame Teiler: Zahlen, die beide Zahlen ohne Rest teilen; ggT(12, 18): der größte gemeinsame Teiler von 12 und 18
Schritt 1: Teiler von 12: 1, 2, 3, 4, 6, 12. [Tabelle: 12 / 1, 2, 3, 4, 6, 12; 18 / ?]
Schritt 2: Teiler von 18: 1, 2, 3, 6, 9, 18. [Tabelle: 12 / 1, 2, 3, 4, 6, 12; 18 / 1, 2, 3, 6, 9, 18]
Schritt 3: In beiden stehen 1, 2, 3 und 6. ggT(12, 18) = 6.
Schritt 4: Also 6 Teller mit je 2 Muffins und 3 Keksen.
Typischer Fehler: Die größte Zahl aus nur einer Liste nehmen: 12 teilt 18 nicht. Bei 12 Tellern blieben Kekse übrig.
### Lernkarte „Brüche vollständig kürzen“
Einstieg: Von 24 Muffins sind 18 gegessen. „18 von 24“ ist unhandlich. Mit Gruppen zu je 6 Muffins sind 3 von 4 Gruppen weg: Kürzen.
Regel: Beim Kürzen teilst du Zähler und Nenner durch dieselbe Zahl. Kürze, bis es nicht mehr geht.
Wörter: Kürzen: Zähler und Nenner durch dieselbe Zahl teilen; der Wert bleibt gleich; vollständig gekürzt: Zähler und Nenner haben keinen gemeinsamen Teiler außer 1 mehr
Schritt 1: 18 von 24 Muffins sind gegessen. Das ist 18/24.
Schritt 2: 18 und 24 lassen sich beide durch 6 teilen.
Schritt 3: Je 6 Muffins bilden eine Gruppe: 3 von 4 Gruppen sind gegessen. [Tabelle: teile / gefaerbt / teil_text]
Schritt 4: Vollständig gekürzt ist 18/24 = 3/4.
Typischer Fehler: 18/24 = 9/12 stimmt, ist aber nicht vollständig gekürzt. 9 und 12 lassen sich noch durch 3 teilen: 3/4.
### Lernkarte „Verhältnisse kürzen“
Einstieg: In der Klasse sind 12 Mädchen und 18 Jungen. Auf 2 Mädchen kommen also 3 Jungen. So einen Vergleich nennt man Verhältnis, geschrieben 2 : 3.
Regel: Verhältnis kürzen: beide Zahlen durch dieselbe Zahl teilen. Vorher gleiche Einheiten herstellen.
Wörter: Verhältnis: Vergleich zweier Größen, geschrieben a : b; kürzen: beide Zahlen durch dieselbe Zahl teilen
Schritt 1: Mädchen : Jungen = 12 : 18.
Schritt 2: Zum Kürzen: Beide Zahlen sind durch 6 teilbar.
Schritt 3: 12 : 6 = 2 und 18 : 6 = 3. Gekürzt: 2 : 3. [Tabelle: teile / gefaerbt]
Typischer Fehler: 1 m : 25 cm ist nicht 1 : 25. Erst gleiche Einheiten: 100 cm : 25 cm = 4 : 1.

## Aufgabe VT8-031
Ein Seil ist 2 m lang. Es wird in zwei Stücke geschnitten, das erste Stück ist 60 cm lang. Wie verhalten sich die Längen erstes Stück : zweites Stück? Kürze so weit wie möglich. Ein zweites Seil wird im selben Verhältnis geschnitten, sein erstes Stück ist 90 cm lang. Wie lang ist sein zweites Stück?
Felder zum Ausfüllen: erstes : zweites = □ : □, zweites Stück beim zweiten Seil: □ cm  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Lernkarten bis „gleichwertig“
Ziel des Themas: Anteile als Brüche deuten und berechnen, Brüche erweitern, kürzen, vergleichen und am Zahlenstrahl darstellen.
Merke: Bruchteil von: durch den Nenner, mal den Zähler. | Anteil = Teil : Ganzes, dann kürzen. | Ganzes: durch den Zähler, mal den Nenner. | ggT: größter gemeinsamer Teiler – damit kürzt du vollständig. kgV: kleinstes gemeinsames Vielfaches – der Hauptnenner. | Erweitern und Kürzen ändern den Wert nicht. | Vergleichen: auf den Hauptnenner bringen, dann Zähler vergleichen.
### Lernkarte „Bruchteil einer Größe berechnen“
Einstieg: In der Klassenkasse liegen 20 €. Drei Viertel davon sollen für Getränke ausgegeben werden. Das ist ein Bruchteil von 20 €.
Regel: Erst durch den Nenner, dann mal den Zähler. So sind 3/4 von 20 € genau 15 €.
Wörter: Bruchteil: ein Teil eines Ganzen, z. B. 3/4 von 20 €; Nenner: die Zahl unter dem Strich: in wie viele gleiche Teile du das Ganze teilst; Zähler: die Zahl über dem Strich: wie viele Teile du nimmst
Schritt 1: Der Nenner 4 sagt: Teile die 20 € in 4 gleiche Teile.
Schritt 2: Ein Teil ist 20 € : 4 = 5 €. [Bild ohne Text]
Schritt 3: Der Zähler 3 sagt: Nimm 3 Teile. 3 · 5 € = 15 €. [Bild ohne Text]
Typischer Fehler: Erst durch 3, dann mal 4 ergibt etwa 26,67 €. Das ist mehr, als in der Kasse liegt!
### Lernkarte „Welcher Anteil ist das?“
Einstieg: Von den 30 Kindern der Klasse spielen 12 ein Instrument. Sie gründen eine Band für das Fest. Welcher Anteil der Klasse ist das?
Regel: Anteil ist Teil durch Ganzes. Der Teil kommt in den Zähler, das Ganze in den Nenner. Dann kürzen.
Wörter: Anteil: Teil durch Ganzes, als Bruch geschrieben; kürzen: Zähler und Nenner durch dieselbe Zahl teilen; der Wert bleibt gleich
Schritt 1: 12 von 30 Kindern spielen ein Instrument. Das ist der Bruch 12/30. [Bild ohne Text]
Schritt 2: Fasse je 6 Kinder zusammen. Dann gibt es 5 Gruppen, 2 davon spielen. [Tabelle: teile / gefaerbt / teil_text]
Schritt 3: Das heißt: durch 6 kürzen. Der Anteil ist 2/5.
Typischer Fehler: 30/12 hieße „30 von 12“. Dann gäbe es mehr Musiker als Kinder. Der Teil steht oben, das Ganze unten.
### Lernkarte „Das Ganze aus einem Teil finden“
Einstieg: Die Band sagt: „Wir sind 2/5 der Klasse, nämlich 12 Kinder“. Wie viele Kinder hat die Klasse? Du suchst rückwärts das Ganze.
Regel: Rückwärts teilst du durch den Zähler und nimmst mal den Nenner. So kommst du vom Teil zum Ganzen.
Wörter: Ganze: alles zusammen, hier die ganze Klasse; rückwärts: vom bekannten Teil zurück zum Ganzen rechnen
Schritt 1: 2 Fünftel sind 12 Kinder. Ein Fünftel sind 12 : 2 = 6 Kinder. [Bild ohne Text]
Schritt 2: Die ganze Klasse hat 5 Fünftel: 6 · 5 = 30 Kinder. [Bild ohne Text]
Typischer Fehler: 2/5 von 12 sind 4,8 Kinder – weniger als die Band selbst! Rückwärts heißt: durch den Zähler, mal den Nenner.
### Lernkarte „Brüche erweitern“
Einstieg: Eine Tafel Schokolade hat 4 Riegel, du bekommst 3. Dann wird jeder Riegel in 5 Stücke gebrochen. Du hast mehr Stücke, aber gleich viel Schokolade: Erweitern.
Regel: Beim Erweitern nimmst du Zähler und Nenner mit derselben Zahl mal. Der Wert bleibt gleich.
Wörter: Erweitern: Zähler und Nenner mit derselben Zahl malnehmen; der Wert bleibt gleich
Schritt 1: Du hast 3 von 4 Riegeln, also 3/4 der Tafel.
Schritt 2: Jeder Riegel wird in 5 Stücke gebrochen: 4 · 5 = 20 Stücke. [Tabelle: teile / gefaerbt]
Schritt 3: Deine 3 Riegel sind jetzt 3 · 5 = 15 Stücke. Also 3/4 = 15/20. [Tabelle: teile / gefaerbt / teil_text]
Typischer Fehler: 3/4 = 3/20 ist falsch: Dann hättest du nur 3 kleine Stücke. Zähler und Nenner werden mit derselben Zahl malgenommen.
### Lernkarte „Größter gemeinsamer Teiler (ggT)“
Einstieg: Für das Fest gibt es 12 Muffins und 18 Kekse. Möglichst viele Teller sollen gleich aussehen, und nichts bleibt übrig. Gesucht ist der größte gemeinsame Teiler.
Regel: Schreib die Teiler beider Zahlen auf. Der größte in beiden Listen ist der ggT.
Wörter: gemeinsame Teiler: Zahlen, die beide Zahlen ohne Rest teilen; ggT(12, 18): der größte gemeinsame Teiler von 12 und 18
Schritt 1: Teiler von 12: 1, 2, 3, 4, 6, 12. [Tabelle: 12 / 1, 2, 3, 4, 6, 12; 18 / ?]
Schritt 2: Teiler von 18: 1, 2, 3, 6, 9, 18. [Tabelle: 12 / 1, 2, 3, 4, 6, 12; 18 / 1, 2, 3, 6, 9, 18]
Schritt 3: In beiden stehen 1, 2, 3 und 6. ggT(12, 18) = 6.
Schritt 4: Also 6 Teller mit je 2 Muffins und 3 Keksen.
Typischer Fehler: Die größte Zahl aus nur einer Liste nehmen: 12 teilt 18 nicht. Bei 12 Tellern blieben Kekse übrig.
### Lernkarte „Brüche vollständig kürzen“
Einstieg: Von 24 Muffins sind 18 gegessen. „18 von 24“ ist unhandlich. Mit Gruppen zu je 6 Muffins sind 3 von 4 Gruppen weg: Kürzen.
Regel: Beim Kürzen teilst du Zähler und Nenner durch dieselbe Zahl. Kürze, bis es nicht mehr geht.
Wörter: Kürzen: Zähler und Nenner durch dieselbe Zahl teilen; der Wert bleibt gleich; vollständig gekürzt: Zähler und Nenner haben keinen gemeinsamen Teiler außer 1 mehr
Schritt 1: 18 von 24 Muffins sind gegessen. Das ist 18/24.
Schritt 2: 18 und 24 lassen sich beide durch 6 teilen.
Schritt 3: Je 6 Muffins bilden eine Gruppe: 3 von 4 Gruppen sind gegessen. [Tabelle: teile / gefaerbt / teil_text]
Schritt 4: Vollständig gekürzt ist 18/24 = 3/4.
Typischer Fehler: 18/24 = 9/12 stimmt, ist aber nicht vollständig gekürzt. 9 und 12 lassen sich noch durch 3 teilen: 3/4.
### Lernkarte „Verhältnisse kürzen“
Einstieg: In der Klasse sind 12 Mädchen und 18 Jungen. Auf 2 Mädchen kommen also 3 Jungen. So einen Vergleich nennt man Verhältnis, geschrieben 2 : 3.
Regel: Verhältnis kürzen: beide Zahlen durch dieselbe Zahl teilen. Vorher gleiche Einheiten herstellen.
Wörter: Verhältnis: Vergleich zweier Größen, geschrieben a : b; kürzen: beide Zahlen durch dieselbe Zahl teilen
Schritt 1: Mädchen : Jungen = 12 : 18.
Schritt 2: Zum Kürzen: Beide Zahlen sind durch 6 teilbar.
Schritt 3: 12 : 6 = 2 und 18 : 6 = 3. Gekürzt: 2 : 3. [Tabelle: teile / gefaerbt]
Typischer Fehler: 1 m : 25 cm ist nicht 1 : 25. Erst gleiche Einheiten: 100 cm : 25 cm = 4 : 1.
### Lernkarte „Gleichwertige Verhältnisse“
Einstieg: Für Saft mischst du 3 Becher Sirup mit 5 Bechern Wasser. Für eine große Kanne nimmst du von beidem viermal so viel. Der Saft schmeckt gleich: Die Verhältnisse sind gleichwertig.
Regel: Gleichwertig: beide Zahlen mit derselben Zahl malnehmen oder teilen. Addieren verändert das Verhältnis.
Wörter: gleichwertig: beide Zahlen mit derselben Zahl malgenommen; das Verhältnis bleibt gleich
Schritt 1: Gesucht: 3 : 5 = □ : 20.
Schritt 2: Von 5 nach 20 nimmt man mal 4.
Schritt 3: Also auch 3 · 4 = 12: 3 : 5 = 12 : 20. [Tabelle: teile / gefaerbt]
Typischer Fehler: 18 : 20 ist falsch: Zu beiden 15 addieren verändert den Geschmack. Bei Verhältnissen wird multipliziert.

## Aufgabe VT8-039
Es gilt 4 : 9 = □ : 27 und ebenfalls 4 : 9 = 20 : □. Ergänze die fehlende Zahl im ersten und dann die im zweiten Verhältnis.
Felder zum Ausfüllen: Erstes Verhältnis: □, zweites Verhältnis: □  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Lernkarten bis „gemischte_zahlen“
Ziel des Themas: Anteile als Brüche deuten und berechnen, Brüche erweitern, kürzen, vergleichen und am Zahlenstrahl darstellen.
Merke: Bruchteil von: durch den Nenner, mal den Zähler. | Anteil = Teil : Ganzes, dann kürzen. | Ganzes: durch den Zähler, mal den Nenner. | ggT: größter gemeinsamer Teiler – damit kürzt du vollständig. kgV: kleinstes gemeinsames Vielfaches – der Hauptnenner. | Erweitern und Kürzen ändern den Wert nicht. | Vergleichen: auf den Hauptnenner bringen, dann Zähler vergleichen.
### Lernkarte „Bruchteil einer Größe berechnen“
Einstieg: In der Klassenkasse liegen 20 €. Drei Viertel davon sollen für Getränke ausgegeben werden. Das ist ein Bruchteil von 20 €.
Regel: Erst durch den Nenner, dann mal den Zähler. So sind 3/4 von 20 € genau 15 €.
Wörter: Bruchteil: ein Teil eines Ganzen, z. B. 3/4 von 20 €; Nenner: die Zahl unter dem Strich: in wie viele gleiche Teile du das Ganze teilst; Zähler: die Zahl über dem Strich: wie viele Teile du nimmst
Schritt 1: Der Nenner 4 sagt: Teile die 20 € in 4 gleiche Teile.
Schritt 2: Ein Teil ist 20 € : 4 = 5 €. [Bild ohne Text]
Schritt 3: Der Zähler 3 sagt: Nimm 3 Teile. 3 · 5 € = 15 €. [Bild ohne Text]
Typischer Fehler: Erst durch 3, dann mal 4 ergibt etwa 26,67 €. Das ist mehr, als in der Kasse liegt!
### Lernkarte „Welcher Anteil ist das?“
Einstieg: Von den 30 Kindern der Klasse spielen 12 ein Instrument. Sie gründen eine Band für das Fest. Welcher Anteil der Klasse ist das?
Regel: Anteil ist Teil durch Ganzes. Der Teil kommt in den Zähler, das Ganze in den Nenner. Dann kürzen.
Wörter: Anteil: Teil durch Ganzes, als Bruch geschrieben; kürzen: Zähler und Nenner durch dieselbe Zahl teilen; der Wert bleibt gleich
Schritt 1: 12 von 30 Kindern spielen ein Instrument. Das ist der Bruch 12/30. [Bild ohne Text]
Schritt 2: Fasse je 6 Kinder zusammen. Dann gibt es 5 Gruppen, 2 davon spielen. [Tabelle: teile / gefaerbt / teil_text]
Schritt 3: Das heißt: durch 6 kürzen. Der Anteil ist 2/5.
Typischer Fehler: 30/12 hieße „30 von 12“. Dann gäbe es mehr Musiker als Kinder. Der Teil steht oben, das Ganze unten.
### Lernkarte „Das Ganze aus einem Teil finden“
Einstieg: Die Band sagt: „Wir sind 2/5 der Klasse, nämlich 12 Kinder“. Wie viele Kinder hat die Klasse? Du suchst rückwärts das Ganze.
Regel: Rückwärts teilst du durch den Zähler und nimmst mal den Nenner. So kommst du vom Teil zum Ganzen.
Wörter: Ganze: alles zusammen, hier die ganze Klasse; rückwärts: vom bekannten Teil zurück zum Ganzen rechnen
Schritt 1: 2 Fünftel sind 12 Kinder. Ein Fünftel sind 12 : 2 = 6 Kinder. [Bild ohne Text]
Schritt 2: Die ganze Klasse hat 5 Fünftel: 6 · 5 = 30 Kinder. [Bild ohne Text]
Typischer Fehler: 2/5 von 12 sind 4,8 Kinder – weniger als die Band selbst! Rückwärts heißt: durch den Zähler, mal den Nenner.
### Lernkarte „Brüche erweitern“
Einstieg: Eine Tafel Schokolade hat 4 Riegel, du bekommst 3. Dann wird jeder Riegel in 5 Stücke gebrochen. Du hast mehr Stücke, aber gleich viel Schokolade: Erweitern.
Regel: Beim Erweitern nimmst du Zähler und Nenner mit derselben Zahl mal. Der Wert bleibt gleich.
Wörter: Erweitern: Zähler und Nenner mit derselben Zahl malnehmen; der Wert bleibt gleich
Schritt 1: Du hast 3 von 4 Riegeln, also 3/4 der Tafel.
Schritt 2: Jeder Riegel wird in 5 Stücke gebrochen: 4 · 5 = 20 Stücke. [Tabelle: teile / gefaerbt]
Schritt 3: Deine 3 Riegel sind jetzt 3 · 5 = 15 Stücke. Also 3/4 = 15/20. [Tabelle: teile / gefaerbt / teil_text]
Typischer Fehler: 3/4 = 3/20 ist falsch: Dann hättest du nur 3 kleine Stücke. Zähler und Nenner werden mit derselben Zahl malgenommen.
### Lernkarte „Größter gemeinsamer Teiler (ggT)“
Einstieg: Für das Fest gibt es 12 Muffins und 18 Kekse. Möglichst viele Teller sollen gleich aussehen, und nichts bleibt übrig. Gesucht ist der größte gemeinsame Teiler.
Regel: Schreib die Teiler beider Zahlen auf. Der größte in beiden Listen ist der ggT.
Wörter: gemeinsame Teiler: Zahlen, die beide Zahlen ohne Rest teilen; ggT(12, 18): der größte gemeinsame Teiler von 12 und 18
Schritt 1: Teiler von 12: 1, 2, 3, 4, 6, 12. [Tabelle: 12 / 1, 2, 3, 4, 6, 12; 18 / ?]
Schritt 2: Teiler von 18: 1, 2, 3, 6, 9, 18. [Tabelle: 12 / 1, 2, 3, 4, 6, 12; 18 / 1, 2, 3, 6, 9, 18]
Schritt 3: In beiden stehen 1, 2, 3 und 6. ggT(12, 18) = 6.
Schritt 4: Also 6 Teller mit je 2 Muffins und 3 Keksen.
Typischer Fehler: Die größte Zahl aus nur einer Liste nehmen: 12 teilt 18 nicht. Bei 12 Tellern blieben Kekse übrig.
### Lernkarte „Brüche vollständig kürzen“
Einstieg: Von 24 Muffins sind 18 gegessen. „18 von 24“ ist unhandlich. Mit Gruppen zu je 6 Muffins sind 3 von 4 Gruppen weg: Kürzen.
Regel: Beim Kürzen teilst du Zähler und Nenner durch dieselbe Zahl. Kürze, bis es nicht mehr geht.
Wörter: Kürzen: Zähler und Nenner durch dieselbe Zahl teilen; der Wert bleibt gleich; vollständig gekürzt: Zähler und Nenner haben keinen gemeinsamen Teiler außer 1 mehr
Schritt 1: 18 von 24 Muffins sind gegessen. Das ist 18/24.
Schritt 2: 18 und 24 lassen sich beide durch 6 teilen.
Schritt 3: Je 6 Muffins bilden eine Gruppe: 3 von 4 Gruppen sind gegessen. [Tabelle: teile / gefaerbt / teil_text]
Schritt 4: Vollständig gekürzt ist 18/24 = 3/4.
Typischer Fehler: 18/24 = 9/12 stimmt, ist aber nicht vollständig gekürzt. 9 und 12 lassen sich noch durch 3 teilen: 3/4.
### Lernkarte „Verhältnisse kürzen“
Einstieg: In der Klasse sind 12 Mädchen und 18 Jungen. Auf 2 Mädchen kommen also 3 Jungen. So einen Vergleich nennt man Verhältnis, geschrieben 2 : 3.
Regel: Verhältnis kürzen: beide Zahlen durch dieselbe Zahl teilen. Vorher gleiche Einheiten herstellen.
Wörter: Verhältnis: Vergleich zweier Größen, geschrieben a : b; kürzen: beide Zahlen durch dieselbe Zahl teilen
Schritt 1: Mädchen : Jungen = 12 : 18.
Schritt 2: Zum Kürzen: Beide Zahlen sind durch 6 teilbar.
Schritt 3: 12 : 6 = 2 und 18 : 6 = 3. Gekürzt: 2 : 3. [Tabelle: teile / gefaerbt]
Typischer Fehler: 1 m : 25 cm ist nicht 1 : 25. Erst gleiche Einheiten: 100 cm : 25 cm = 4 : 1.
### Lernkarte „Gleichwertige Verhältnisse“
Einstieg: Für Saft mischst du 3 Becher Sirup mit 5 Bechern Wasser. Für eine große Kanne nimmst du von beidem viermal so viel. Der Saft schmeckt gleich: Die Verhältnisse sind gleichwertig.
Regel: Gleichwertig: beide Zahlen mit derselben Zahl malnehmen oder teilen. Addieren verändert das Verhältnis.
Wörter: gleichwertig: beide Zahlen mit derselben Zahl malgenommen; das Verhältnis bleibt gleich
Schritt 1: Gesucht: 3 : 5 = □ : 20.
Schritt 2: Von 5 nach 20 nimmt man mal 4.
Schritt 3: Also auch 3 · 4 = 12: 3 : 5 = 12 : 20. [Tabelle: teile / gefaerbt]
Typischer Fehler: 18 : 20 ist falsch: Zu beiden 15 addieren verändert den Geschmack. Bei Verhältnissen wird multipliziert.
### Lernkarte „Gemischte Zahlen umwandeln“
Einstieg: Nach dem Fest bleiben 2 ganze Pizzen und 3/4 Pizza übrig. Man schreibt kurz 2 3/4 Pizzen. So eine Zahl heißt gemischte Zahl.
Regel: Gemischte Zahl in Bruch: Ganze mal Nenner plus Zähler. Rückwärts teilst du mit Rest.
Wörter: gemischte Zahl: Ganze und ein Bruch zusammen: 2 3/4 heißt 2 + 3/4; unechter Bruch: ein Bruch mit Zähler größer als der Nenner, z. B. 11/4
Schritt 1: Jede ganze Pizza hat 4 Viertel. 2 Pizzen sind 8 Viertel.
Schritt 2: Dazu kommen noch 3 Viertel: 8 + 3 = 11 Viertel. [Tabelle: teile / gefaerbt / teil_text; teile / gefaerbt / teil_text]
Schritt 3: Also ist 2 3/4 = 11/4. Das ist ein unechter Bruch.
Schritt 4: Rückwärts: 11 : 4 = 2 Rest 3. Also 11/4 = 2 3/4.
Typischer Fehler: 2 3/4 heißt nicht 2 · 3/4. Zwei Pizzen und drei Viertel sind 2 + 3/4, also mehr als 2 Pizzen.

## Aufgabe VT8-041
Die gemischte Zahl 3 2/7 soll als Bruch mit dem Nenner 7 geschrieben werden. Dann soll man bestimmen, wie viele Siebtel noch bis zur 4 fehlen. Ein zweiter Bruch mit dem Nenner 7 liegt genau 3 Siebtel unter der 6. Welchen Zähler hat er?
Felder zum Ausfüllen: 3 2/7 = □/7, bis zur 4 fehlen □ Siebtel, zweiter Bruch: □/7  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT8-044
Der unechte Bruch 47/9 liegt zwischen zwei benachbarten ganzen Zahlen (die zweite ist um 1 größer als die erste). Welche sind das, zuerst die kleinere? Wie lautet die gemischte Zahl?
Felder zum Ausfüllen: Benachbarte ganze Zahlen: □ und □, gemischte Zahl: □ □/9  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Lernkarten bis „kgv“
Ziel des Themas: Anteile als Brüche deuten und berechnen, Brüche erweitern, kürzen, vergleichen und am Zahlenstrahl darstellen.
Merke: Bruchteil von: durch den Nenner, mal den Zähler. | Anteil = Teil : Ganzes, dann kürzen. | Ganzes: durch den Zähler, mal den Nenner. | ggT: größter gemeinsamer Teiler – damit kürzt du vollständig. kgV: kleinstes gemeinsames Vielfaches – der Hauptnenner. | Erweitern und Kürzen ändern den Wert nicht. | Vergleichen: auf den Hauptnenner bringen, dann Zähler vergleichen.
### Lernkarte „Bruchteil einer Größe berechnen“
Einstieg: In der Klassenkasse liegen 20 €. Drei Viertel davon sollen für Getränke ausgegeben werden. Das ist ein Bruchteil von 20 €.
Regel: Erst durch den Nenner, dann mal den Zähler. So sind 3/4 von 20 € genau 15 €.
Wörter: Bruchteil: ein Teil eines Ganzen, z. B. 3/4 von 20 €; Nenner: die Zahl unter dem Strich: in wie viele gleiche Teile du das Ganze teilst; Zähler: die Zahl über dem Strich: wie viele Teile du nimmst
Schritt 1: Der Nenner 4 sagt: Teile die 20 € in 4 gleiche Teile.
Schritt 2: Ein Teil ist 20 € : 4 = 5 €. [Bild ohne Text]
Schritt 3: Der Zähler 3 sagt: Nimm 3 Teile. 3 · 5 € = 15 €. [Bild ohne Text]
Typischer Fehler: Erst durch 3, dann mal 4 ergibt etwa 26,67 €. Das ist mehr, als in der Kasse liegt!
### Lernkarte „Welcher Anteil ist das?“
Einstieg: Von den 30 Kindern der Klasse spielen 12 ein Instrument. Sie gründen eine Band für das Fest. Welcher Anteil der Klasse ist das?
Regel: Anteil ist Teil durch Ganzes. Der Teil kommt in den Zähler, das Ganze in den Nenner. Dann kürzen.
Wörter: Anteil: Teil durch Ganzes, als Bruch geschrieben; kürzen: Zähler und Nenner durch dieselbe Zahl teilen; der Wert bleibt gleich
Schritt 1: 12 von 30 Kindern spielen ein Instrument. Das ist der Bruch 12/30. [Bild ohne Text]
Schritt 2: Fasse je 6 Kinder zusammen. Dann gibt es 5 Gruppen, 2 davon spielen. [Tabelle: teile / gefaerbt / teil_text]
Schritt 3: Das heißt: durch 6 kürzen. Der Anteil ist 2/5.
Typischer Fehler: 30/12 hieße „30 von 12“. Dann gäbe es mehr Musiker als Kinder. Der Teil steht oben, das Ganze unten.
### Lernkarte „Das Ganze aus einem Teil finden“
Einstieg: Die Band sagt: „Wir sind 2/5 der Klasse, nämlich 12 Kinder“. Wie viele Kinder hat die Klasse? Du suchst rückwärts das Ganze.
Regel: Rückwärts teilst du durch den Zähler und nimmst mal den Nenner. So kommst du vom Teil zum Ganzen.
Wörter: Ganze: alles zusammen, hier die ganze Klasse; rückwärts: vom bekannten Teil zurück zum Ganzen rechnen
Schritt 1: 2 Fünftel sind 12 Kinder. Ein Fünftel sind 12 : 2 = 6 Kinder. [Bild ohne Text]
Schritt 2: Die ganze Klasse hat 5 Fünftel: 6 · 5 = 30 Kinder. [Bild ohne Text]
Typischer Fehler: 2/5 von 12 sind 4,8 Kinder – weniger als die Band selbst! Rückwärts heißt: durch den Zähler, mal den Nenner.
### Lernkarte „Brüche erweitern“
Einstieg: Eine Tafel Schokolade hat 4 Riegel, du bekommst 3. Dann wird jeder Riegel in 5 Stücke gebrochen. Du hast mehr Stücke, aber gleich viel Schokolade: Erweitern.
Regel: Beim Erweitern nimmst du Zähler und Nenner mit derselben Zahl mal. Der Wert bleibt gleich.
Wörter: Erweitern: Zähler und Nenner mit derselben Zahl malnehmen; der Wert bleibt gleich
Schritt 1: Du hast 3 von 4 Riegeln, also 3/4 der Tafel.
Schritt 2: Jeder Riegel wird in 5 Stücke gebrochen: 4 · 5 = 20 Stücke. [Tabelle: teile / gefaerbt]
Schritt 3: Deine 3 Riegel sind jetzt 3 · 5 = 15 Stücke. Also 3/4 = 15/20. [Tabelle: teile / gefaerbt / teil_text]
Typischer Fehler: 3/4 = 3/20 ist falsch: Dann hättest du nur 3 kleine Stücke. Zähler und Nenner werden mit derselben Zahl malgenommen.
### Lernkarte „Größter gemeinsamer Teiler (ggT)“
Einstieg: Für das Fest gibt es 12 Muffins und 18 Kekse. Möglichst viele Teller sollen gleich aussehen, und nichts bleibt übrig. Gesucht ist der größte gemeinsame Teiler.
Regel: Schreib die Teiler beider Zahlen auf. Der größte in beiden Listen ist der ggT.
Wörter: gemeinsame Teiler: Zahlen, die beide Zahlen ohne Rest teilen; ggT(12, 18): der größte gemeinsame Teiler von 12 und 18
Schritt 1: Teiler von 12: 1, 2, 3, 4, 6, 12. [Tabelle: 12 / 1, 2, 3, 4, 6, 12; 18 / ?]
Schritt 2: Teiler von 18: 1, 2, 3, 6, 9, 18. [Tabelle: 12 / 1, 2, 3, 4, 6, 12; 18 / 1, 2, 3, 6, 9, 18]
Schritt 3: In beiden stehen 1, 2, 3 und 6. ggT(12, 18) = 6.
Schritt 4: Also 6 Teller mit je 2 Muffins und 3 Keksen.
Typischer Fehler: Die größte Zahl aus nur einer Liste nehmen: 12 teilt 18 nicht. Bei 12 Tellern blieben Kekse übrig.
### Lernkarte „Brüche vollständig kürzen“
Einstieg: Von 24 Muffins sind 18 gegessen. „18 von 24“ ist unhandlich. Mit Gruppen zu je 6 Muffins sind 3 von 4 Gruppen weg: Kürzen.
Regel: Beim Kürzen teilst du Zähler und Nenner durch dieselbe Zahl. Kürze, bis es nicht mehr geht.
Wörter: Kürzen: Zähler und Nenner durch dieselbe Zahl teilen; der Wert bleibt gleich; vollständig gekürzt: Zähler und Nenner haben keinen gemeinsamen Teiler außer 1 mehr
Schritt 1: 18 von 24 Muffins sind gegessen. Das ist 18/24.
Schritt 2: 18 und 24 lassen sich beide durch 6 teilen.
Schritt 3: Je 6 Muffins bilden eine Gruppe: 3 von 4 Gruppen sind gegessen. [Tabelle: teile / gefaerbt / teil_text]
Schritt 4: Vollständig gekürzt ist 18/24 = 3/4.
Typischer Fehler: 18/24 = 9/12 stimmt, ist aber nicht vollständig gekürzt. 9 und 12 lassen sich noch durch 3 teilen: 3/4.
### Lernkarte „Verhältnisse kürzen“
Einstieg: In der Klasse sind 12 Mädchen und 18 Jungen. Auf 2 Mädchen kommen also 3 Jungen. So einen Vergleich nennt man Verhältnis, geschrieben 2 : 3.
Regel: Verhältnis kürzen: beide Zahlen durch dieselbe Zahl teilen. Vorher gleiche Einheiten herstellen.
Wörter: Verhältnis: Vergleich zweier Größen, geschrieben a : b; kürzen: beide Zahlen durch dieselbe Zahl teilen
Schritt 1: Mädchen : Jungen = 12 : 18.
Schritt 2: Zum Kürzen: Beide Zahlen sind durch 6 teilbar.
Schritt 3: 12 : 6 = 2 und 18 : 6 = 3. Gekürzt: 2 : 3. [Tabelle: teile / gefaerbt]
Typischer Fehler: 1 m : 25 cm ist nicht 1 : 25. Erst gleiche Einheiten: 100 cm : 25 cm = 4 : 1.
### Lernkarte „Gleichwertige Verhältnisse“
Einstieg: Für Saft mischst du 3 Becher Sirup mit 5 Bechern Wasser. Für eine große Kanne nimmst du von beidem viermal so viel. Der Saft schmeckt gleich: Die Verhältnisse sind gleichwertig.
Regel: Gleichwertig: beide Zahlen mit derselben Zahl malnehmen oder teilen. Addieren verändert das Verhältnis.
Wörter: gleichwertig: beide Zahlen mit derselben Zahl malgenommen; das Verhältnis bleibt gleich
Schritt 1: Gesucht: 3 : 5 = □ : 20.
Schritt 2: Von 5 nach 20 nimmt man mal 4.
Schritt 3: Also auch 3 · 4 = 12: 3 : 5 = 12 : 20. [Tabelle: teile / gefaerbt]
Typischer Fehler: 18 : 20 ist falsch: Zu beiden 15 addieren verändert den Geschmack. Bei Verhältnissen wird multipliziert.
### Lernkarte „Gemischte Zahlen umwandeln“
Einstieg: Nach dem Fest bleiben 2 ganze Pizzen und 3/4 Pizza übrig. Man schreibt kurz 2 3/4 Pizzen. So eine Zahl heißt gemischte Zahl.
Regel: Gemischte Zahl in Bruch: Ganze mal Nenner plus Zähler. Rückwärts teilst du mit Rest.
Wörter: gemischte Zahl: Ganze und ein Bruch zusammen: 2 3/4 heißt 2 + 3/4; unechter Bruch: ein Bruch mit Zähler größer als der Nenner, z. B. 11/4
Schritt 1: Jede ganze Pizza hat 4 Viertel. 2 Pizzen sind 8 Viertel.
Schritt 2: Dazu kommen noch 3 Viertel: 8 + 3 = 11 Viertel. [Tabelle: teile / gefaerbt / teil_text; teile / gefaerbt / teil_text]
Schritt 3: Also ist 2 3/4 = 11/4. Das ist ein unechter Bruch.
Schritt 4: Rückwärts: 11 : 4 = 2 Rest 3. Also 11/4 = 2 3/4.
Typischer Fehler: 2 3/4 heißt nicht 2 · 3/4. Zwei Pizzen und drei Viertel sind 2 + 3/4, also mehr als 2 Pizzen.
### Lernkarte „Kleinstes gemeinsames Vielfaches (kgV)“
Einstieg: Lena läuft eine Runde in 4 Minuten, Tim in 6 Minuten. Sie starten gleichzeitig. Gemeinsam am Start sind sie wieder beim kleinsten gemeinsamen Vielfachen.
Regel: Geh die Vielfachen der größeren Zahl durch. Das erste, das auch zur kleineren passt, ist das kgV.
Wörter: gemeinsame Vielfache: Zahlen, die in beiden Einmaleins-Reihen vorkommen; kgV(4, 6): das kleinste gemeinsame Vielfache von 4 und 6
Schritt 1: Nimm die größere Zahl: Tim ist nach 6, 12, 18 Minuten am Start. [Tabelle: Tim (6 min) / 6 / 12 / 18; Lena (4 min) / ? / ? / ?]
Schritt 2: Lena ist nach 4, 8, 12 Minuten am Start. [Tabelle: Tim (6 min) / 6 / 12 / 18; Lena (4 min) / 4 / 8 / 12]
Schritt 3: 12 steht in beiden Reihen: das erste gemeinsame Vielfache.
Schritt 4: kgV(4, 6) = 12: Lena läuft 3 Runden, Tim 2.
Typischer Fehler: 4 · 6 = 24 ist gemeinsam, aber nicht das kleinste Vielfache. Die beiden treffen sich schon nach 12 Minuten.

## Aufgabe VT8-046
Zwei Läufer starten gleichzeitig am Start. Läufer A braucht für eine Runde 12 Minuten, Läufer B eine ganze Zahl von Minuten, mehr als 12 und weniger als 20. Zum ersten Mal wieder gleichzeitig am Start sind sie nach genau 60 Minuten. Wie viele Minuten braucht B für eine Runde? Wie viele Runden sind dann A und B gelaufen?
Felder zum Ausfüllen: B braucht □ Minuten je Runde, A läuft □ Runden, B läuft □ Runden  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Lernkarten bis „vergleichen“
Ziel des Themas: Anteile als Brüche deuten und berechnen, Brüche erweitern, kürzen, vergleichen und am Zahlenstrahl darstellen.
Merke: Bruchteil von: durch den Nenner, mal den Zähler. | Anteil = Teil : Ganzes, dann kürzen. | Ganzes: durch den Zähler, mal den Nenner. | ggT: größter gemeinsamer Teiler – damit kürzt du vollständig. kgV: kleinstes gemeinsames Vielfaches – der Hauptnenner. | Erweitern und Kürzen ändern den Wert nicht. | Vergleichen: auf den Hauptnenner bringen, dann Zähler vergleichen.
### Lernkarte „Bruchteil einer Größe berechnen“
Einstieg: In der Klassenkasse liegen 20 €. Drei Viertel davon sollen für Getränke ausgegeben werden. Das ist ein Bruchteil von 20 €.
Regel: Erst durch den Nenner, dann mal den Zähler. So sind 3/4 von 20 € genau 15 €.
Wörter: Bruchteil: ein Teil eines Ganzen, z. B. 3/4 von 20 €; Nenner: die Zahl unter dem Strich: in wie viele gleiche Teile du das Ganze teilst; Zähler: die Zahl über dem Strich: wie viele Teile du nimmst
Schritt 1: Der Nenner 4 sagt: Teile die 20 € in 4 gleiche Teile.
Schritt 2: Ein Teil ist 20 € : 4 = 5 €. [Bild ohne Text]
Schritt 3: Der Zähler 3 sagt: Nimm 3 Teile. 3 · 5 € = 15 €. [Bild ohne Text]
Typischer Fehler: Erst durch 3, dann mal 4 ergibt etwa 26,67 €. Das ist mehr, als in der Kasse liegt!
### Lernkarte „Welcher Anteil ist das?“
Einstieg: Von den 30 Kindern der Klasse spielen 12 ein Instrument. Sie gründen eine Band für das Fest. Welcher Anteil der Klasse ist das?
Regel: Anteil ist Teil durch Ganzes. Der Teil kommt in den Zähler, das Ganze in den Nenner. Dann kürzen.
Wörter: Anteil: Teil durch Ganzes, als Bruch geschrieben; kürzen: Zähler und Nenner durch dieselbe Zahl teilen; der Wert bleibt gleich
Schritt 1: 12 von 30 Kindern spielen ein Instrument. Das ist der Bruch 12/30. [Bild ohne Text]
Schritt 2: Fasse je 6 Kinder zusammen. Dann gibt es 5 Gruppen, 2 davon spielen. [Tabelle: teile / gefaerbt / teil_text]
Schritt 3: Das heißt: durch 6 kürzen. Der Anteil ist 2/5.
Typischer Fehler: 30/12 hieße „30 von 12“. Dann gäbe es mehr Musiker als Kinder. Der Teil steht oben, das Ganze unten.
### Lernkarte „Das Ganze aus einem Teil finden“
Einstieg: Die Band sagt: „Wir sind 2/5 der Klasse, nämlich 12 Kinder“. Wie viele Kinder hat die Klasse? Du suchst rückwärts das Ganze.
Regel: Rückwärts teilst du durch den Zähler und nimmst mal den Nenner. So kommst du vom Teil zum Ganzen.
Wörter: Ganze: alles zusammen, hier die ganze Klasse; rückwärts: vom bekannten Teil zurück zum Ganzen rechnen
Schritt 1: 2 Fünftel sind 12 Kinder. Ein Fünftel sind 12 : 2 = 6 Kinder. [Bild ohne Text]
Schritt 2: Die ganze Klasse hat 5 Fünftel: 6 · 5 = 30 Kinder. [Bild ohne Text]
Typischer Fehler: 2/5 von 12 sind 4,8 Kinder – weniger als die Band selbst! Rückwärts heißt: durch den Zähler, mal den Nenner.
### Lernkarte „Brüche erweitern“
Einstieg: Eine Tafel Schokolade hat 4 Riegel, du bekommst 3. Dann wird jeder Riegel in 5 Stücke gebrochen. Du hast mehr Stücke, aber gleich viel Schokolade: Erweitern.
Regel: Beim Erweitern nimmst du Zähler und Nenner mit derselben Zahl mal. Der Wert bleibt gleich.
Wörter: Erweitern: Zähler und Nenner mit derselben Zahl malnehmen; der Wert bleibt gleich
Schritt 1: Du hast 3 von 4 Riegeln, also 3/4 der Tafel.
Schritt 2: Jeder Riegel wird in 5 Stücke gebrochen: 4 · 5 = 20 Stücke. [Tabelle: teile / gefaerbt]
Schritt 3: Deine 3 Riegel sind jetzt 3 · 5 = 15 Stücke. Also 3/4 = 15/20. [Tabelle: teile / gefaerbt / teil_text]
Typischer Fehler: 3/4 = 3/20 ist falsch: Dann hättest du nur 3 kleine Stücke. Zähler und Nenner werden mit derselben Zahl malgenommen.
### Lernkarte „Größter gemeinsamer Teiler (ggT)“
Einstieg: Für das Fest gibt es 12 Muffins und 18 Kekse. Möglichst viele Teller sollen gleich aussehen, und nichts bleibt übrig. Gesucht ist der größte gemeinsame Teiler.
Regel: Schreib die Teiler beider Zahlen auf. Der größte in beiden Listen ist der ggT.
Wörter: gemeinsame Teiler: Zahlen, die beide Zahlen ohne Rest teilen; ggT(12, 18): der größte gemeinsame Teiler von 12 und 18
Schritt 1: Teiler von 12: 1, 2, 3, 4, 6, 12. [Tabelle: 12 / 1, 2, 3, 4, 6, 12; 18 / ?]
Schritt 2: Teiler von 18: 1, 2, 3, 6, 9, 18. [Tabelle: 12 / 1, 2, 3, 4, 6, 12; 18 / 1, 2, 3, 6, 9, 18]
Schritt 3: In beiden stehen 1, 2, 3 und 6. ggT(12, 18) = 6.
Schritt 4: Also 6 Teller mit je 2 Muffins und 3 Keksen.
Typischer Fehler: Die größte Zahl aus nur einer Liste nehmen: 12 teilt 18 nicht. Bei 12 Tellern blieben Kekse übrig.
### Lernkarte „Brüche vollständig kürzen“
Einstieg: Von 24 Muffins sind 18 gegessen. „18 von 24“ ist unhandlich. Mit Gruppen zu je 6 Muffins sind 3 von 4 Gruppen weg: Kürzen.
Regel: Beim Kürzen teilst du Zähler und Nenner durch dieselbe Zahl. Kürze, bis es nicht mehr geht.
Wörter: Kürzen: Zähler und Nenner durch dieselbe Zahl teilen; der Wert bleibt gleich; vollständig gekürzt: Zähler und Nenner haben keinen gemeinsamen Teiler außer 1 mehr
Schritt 1: 18 von 24 Muffins sind gegessen. Das ist 18/24.
Schritt 2: 18 und 24 lassen sich beide durch 6 teilen.
Schritt 3: Je 6 Muffins bilden eine Gruppe: 3 von 4 Gruppen sind gegessen. [Tabelle: teile / gefaerbt / teil_text]
Schritt 4: Vollständig gekürzt ist 18/24 = 3/4.
Typischer Fehler: 18/24 = 9/12 stimmt, ist aber nicht vollständig gekürzt. 9 und 12 lassen sich noch durch 3 teilen: 3/4.
### Lernkarte „Verhältnisse kürzen“
Einstieg: In der Klasse sind 12 Mädchen und 18 Jungen. Auf 2 Mädchen kommen also 3 Jungen. So einen Vergleich nennt man Verhältnis, geschrieben 2 : 3.
Regel: Verhältnis kürzen: beide Zahlen durch dieselbe Zahl teilen. Vorher gleiche Einheiten herstellen.
Wörter: Verhältnis: Vergleich zweier Größen, geschrieben a : b; kürzen: beide Zahlen durch dieselbe Zahl teilen
Schritt 1: Mädchen : Jungen = 12 : 18.
Schritt 2: Zum Kürzen: Beide Zahlen sind durch 6 teilbar.
Schritt 3: 12 : 6 = 2 und 18 : 6 = 3. Gekürzt: 2 : 3. [Tabelle: teile / gefaerbt]
Typischer Fehler: 1 m : 25 cm ist nicht 1 : 25. Erst gleiche Einheiten: 100 cm : 25 cm = 4 : 1.
### Lernkarte „Gleichwertige Verhältnisse“
Einstieg: Für Saft mischst du 3 Becher Sirup mit 5 Bechern Wasser. Für eine große Kanne nimmst du von beidem viermal so viel. Der Saft schmeckt gleich: Die Verhältnisse sind gleichwertig.
Regel: Gleichwertig: beide Zahlen mit derselben Zahl malnehmen oder teilen. Addieren verändert das Verhältnis.
Wörter: gleichwertig: beide Zahlen mit derselben Zahl malgenommen; das Verhältnis bleibt gleich
Schritt 1: Gesucht: 3 : 5 = □ : 20.
Schritt 2: Von 5 nach 20 nimmt man mal 4.
Schritt 3: Also auch 3 · 4 = 12: 3 : 5 = 12 : 20. [Tabelle: teile / gefaerbt]
Typischer Fehler: 18 : 20 ist falsch: Zu beiden 15 addieren verändert den Geschmack. Bei Verhältnissen wird multipliziert.
### Lernkarte „Gemischte Zahlen umwandeln“
Einstieg: Nach dem Fest bleiben 2 ganze Pizzen und 3/4 Pizza übrig. Man schreibt kurz 2 3/4 Pizzen. So eine Zahl heißt gemischte Zahl.
Regel: Gemischte Zahl in Bruch: Ganze mal Nenner plus Zähler. Rückwärts teilst du mit Rest.
Wörter: gemischte Zahl: Ganze und ein Bruch zusammen: 2 3/4 heißt 2 + 3/4; unechter Bruch: ein Bruch mit Zähler größer als der Nenner, z. B. 11/4
Schritt 1: Jede ganze Pizza hat 4 Viertel. 2 Pizzen sind 8 Viertel.
Schritt 2: Dazu kommen noch 3 Viertel: 8 + 3 = 11 Viertel. [Tabelle: teile / gefaerbt / teil_text; teile / gefaerbt / teil_text]
Schritt 3: Also ist 2 3/4 = 11/4. Das ist ein unechter Bruch.
Schritt 4: Rückwärts: 11 : 4 = 2 Rest 3. Also 11/4 = 2 3/4.
Typischer Fehler: 2 3/4 heißt nicht 2 · 3/4. Zwei Pizzen und drei Viertel sind 2 + 3/4, also mehr als 2 Pizzen.
### Lernkarte „Kleinstes gemeinsames Vielfaches (kgV)“
Einstieg: Lena läuft eine Runde in 4 Minuten, Tim in 6 Minuten. Sie starten gleichzeitig. Gemeinsam am Start sind sie wieder beim kleinsten gemeinsamen Vielfachen.
Regel: Geh die Vielfachen der größeren Zahl durch. Das erste, das auch zur kleineren passt, ist das kgV.
Wörter: gemeinsame Vielfache: Zahlen, die in beiden Einmaleins-Reihen vorkommen; kgV(4, 6): das kleinste gemeinsame Vielfache von 4 und 6
Schritt 1: Nimm die größere Zahl: Tim ist nach 6, 12, 18 Minuten am Start. [Tabelle: Tim (6 min) / 6 / 12 / 18; Lena (4 min) / ? / ? / ?]
Schritt 2: Lena ist nach 4, 8, 12 Minuten am Start. [Tabelle: Tim (6 min) / 6 / 12 / 18; Lena (4 min) / 4 / 8 / 12]
Schritt 3: 12 steht in beiden Reihen: das erste gemeinsame Vielfache.
Schritt 4: kgV(4, 6) = 12: Lena läuft 3 Runden, Tim 2.
Typischer Fehler: 4 · 6 = 24 ist gemeinsam, aber nicht das kleinste Vielfache. Die beiden treffen sich schon nach 12 Minuten.
### Lernkarte „Brüche vergleichen“
Einstieg: Vom Apfelkuchen ist noch 3/4 übrig, vom Schokokuchen 5/6. Die Stücke sind verschieden groß. Schneidest du beide gleich fein, heißt die Stückzahl Hauptnenner.
Regel: Bei gleichem Nenner gewinnt der größere Zähler. Sonst erweiterst du zuerst auf den Hauptnenner.
Wörter: Hauptnenner: die kleinste Zahl, in die beide Nenner passen; Primfaktorzerlegung: eine Zahl als Produkt von Primzahlen schreiben: 12 = 2 · 2 · 3
Schritt 1: 12 steht in der Viererreihe und in der Sechserreihe. 12 ist der Hauptnenner.
Schritt 2: Oder mit der Primfaktorzerlegung: 4 = 2 · 2 und 6 = 2 · 3.
Schritt 3: Jeder Faktor so oft wie nötig: 2 · 2 · 3 = 12.
Schritt 4: Erweitere beide: 3/4 = 9/12 und 5/6 = 10/12. [Tabelle: teile / gefaerbt / teil_text]
Schritt 5: 10 Stücke sind mehr als 9. Also ist 5/6 größer.
Typischer Fehler: „3/8 ist größer als 3/5, weil 8 > 5“ ist falsch. Achtel sind kleinere Stücke als Fünftel.

## Aufgabe VT8-051
Drei gleich große Kuchen: Von Tims Kuchen ist 5/6 gegessen, von Evas 7/9 und von Pauls 11/12. Auf welchen Hauptnenner kann man alle drei bringen? Welchen Zähler hat der größte der drei Brüche dann?
Felder zum Ausfüllen: Hauptnenner: □, Zähler des größten Bruchs: □  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Lernkarten bis „zahlenstrahl“
Ziel des Themas: Anteile als Brüche deuten und berechnen, Brüche erweitern, kürzen, vergleichen und am Zahlenstrahl darstellen.
Merke: Bruchteil von: durch den Nenner, mal den Zähler. | Anteil = Teil : Ganzes, dann kürzen. | Ganzes: durch den Zähler, mal den Nenner. | ggT: größter gemeinsamer Teiler – damit kürzt du vollständig. kgV: kleinstes gemeinsames Vielfaches – der Hauptnenner. | Erweitern und Kürzen ändern den Wert nicht. | Vergleichen: auf den Hauptnenner bringen, dann Zähler vergleichen.
### Lernkarte „Bruchteil einer Größe berechnen“
Einstieg: In der Klassenkasse liegen 20 €. Drei Viertel davon sollen für Getränke ausgegeben werden. Das ist ein Bruchteil von 20 €.
Regel: Erst durch den Nenner, dann mal den Zähler. So sind 3/4 von 20 € genau 15 €.
Wörter: Bruchteil: ein Teil eines Ganzen, z. B. 3/4 von 20 €; Nenner: die Zahl unter dem Strich: in wie viele gleiche Teile du das Ganze teilst; Zähler: die Zahl über dem Strich: wie viele Teile du nimmst
Schritt 1: Der Nenner 4 sagt: Teile die 20 € in 4 gleiche Teile.
Schritt 2: Ein Teil ist 20 € : 4 = 5 €. [Bild ohne Text]
Schritt 3: Der Zähler 3 sagt: Nimm 3 Teile. 3 · 5 € = 15 €. [Bild ohne Text]
Typischer Fehler: Erst durch 3, dann mal 4 ergibt etwa 26,67 €. Das ist mehr, als in der Kasse liegt!
### Lernkarte „Welcher Anteil ist das?“
Einstieg: Von den 30 Kindern der Klasse spielen 12 ein Instrument. Sie gründen eine Band für das Fest. Welcher Anteil der Klasse ist das?
Regel: Anteil ist Teil durch Ganzes. Der Teil kommt in den Zähler, das Ganze in den Nenner. Dann kürzen.
Wörter: Anteil: Teil durch Ganzes, als Bruch geschrieben; kürzen: Zähler und Nenner durch dieselbe Zahl teilen; der Wert bleibt gleich
Schritt 1: 12 von 30 Kindern spielen ein Instrument. Das ist der Bruch 12/30. [Bild ohne Text]
Schritt 2: Fasse je 6 Kinder zusammen. Dann gibt es 5 Gruppen, 2 davon spielen. [Tabelle: teile / gefaerbt / teil_text]
Schritt 3: Das heißt: durch 6 kürzen. Der Anteil ist 2/5.
Typischer Fehler: 30/12 hieße „30 von 12“. Dann gäbe es mehr Musiker als Kinder. Der Teil steht oben, das Ganze unten.
### Lernkarte „Das Ganze aus einem Teil finden“
Einstieg: Die Band sagt: „Wir sind 2/5 der Klasse, nämlich 12 Kinder“. Wie viele Kinder hat die Klasse? Du suchst rückwärts das Ganze.
Regel: Rückwärts teilst du durch den Zähler und nimmst mal den Nenner. So kommst du vom Teil zum Ganzen.
Wörter: Ganze: alles zusammen, hier die ganze Klasse; rückwärts: vom bekannten Teil zurück zum Ganzen rechnen
Schritt 1: 2 Fünftel sind 12 Kinder. Ein Fünftel sind 12 : 2 = 6 Kinder. [Bild ohne Text]
Schritt 2: Die ganze Klasse hat 5 Fünftel: 6 · 5 = 30 Kinder. [Bild ohne Text]
Typischer Fehler: 2/5 von 12 sind 4,8 Kinder – weniger als die Band selbst! Rückwärts heißt: durch den Zähler, mal den Nenner.
### Lernkarte „Brüche erweitern“
Einstieg: Eine Tafel Schokolade hat 4 Riegel, du bekommst 3. Dann wird jeder Riegel in 5 Stücke gebrochen. Du hast mehr Stücke, aber gleich viel Schokolade: Erweitern.
Regel: Beim Erweitern nimmst du Zähler und Nenner mit derselben Zahl mal. Der Wert bleibt gleich.
Wörter: Erweitern: Zähler und Nenner mit derselben Zahl malnehmen; der Wert bleibt gleich
Schritt 1: Du hast 3 von 4 Riegeln, also 3/4 der Tafel.
Schritt 2: Jeder Riegel wird in 5 Stücke gebrochen: 4 · 5 = 20 Stücke. [Tabelle: teile / gefaerbt]
Schritt 3: Deine 3 Riegel sind jetzt 3 · 5 = 15 Stücke. Also 3/4 = 15/20. [Tabelle: teile / gefaerbt / teil_text]
Typischer Fehler: 3/4 = 3/20 ist falsch: Dann hättest du nur 3 kleine Stücke. Zähler und Nenner werden mit derselben Zahl malgenommen.
### Lernkarte „Größter gemeinsamer Teiler (ggT)“
Einstieg: Für das Fest gibt es 12 Muffins und 18 Kekse. Möglichst viele Teller sollen gleich aussehen, und nichts bleibt übrig. Gesucht ist der größte gemeinsame Teiler.
Regel: Schreib die Teiler beider Zahlen auf. Der größte in beiden Listen ist der ggT.
Wörter: gemeinsame Teiler: Zahlen, die beide Zahlen ohne Rest teilen; ggT(12, 18): der größte gemeinsame Teiler von 12 und 18
Schritt 1: Teiler von 12: 1, 2, 3, 4, 6, 12. [Tabelle: 12 / 1, 2, 3, 4, 6, 12; 18 / ?]
Schritt 2: Teiler von 18: 1, 2, 3, 6, 9, 18. [Tabelle: 12 / 1, 2, 3, 4, 6, 12; 18 / 1, 2, 3, 6, 9, 18]
Schritt 3: In beiden stehen 1, 2, 3 und 6. ggT(12, 18) = 6.
Schritt 4: Also 6 Teller mit je 2 Muffins und 3 Keksen.
Typischer Fehler: Die größte Zahl aus nur einer Liste nehmen: 12 teilt 18 nicht. Bei 12 Tellern blieben Kekse übrig.
### Lernkarte „Brüche vollständig kürzen“
Einstieg: Von 24 Muffins sind 18 gegessen. „18 von 24“ ist unhandlich. Mit Gruppen zu je 6 Muffins sind 3 von 4 Gruppen weg: Kürzen.
Regel: Beim Kürzen teilst du Zähler und Nenner durch dieselbe Zahl. Kürze, bis es nicht mehr geht.
Wörter: Kürzen: Zähler und Nenner durch dieselbe Zahl teilen; der Wert bleibt gleich; vollständig gekürzt: Zähler und Nenner haben keinen gemeinsamen Teiler außer 1 mehr
Schritt 1: 18 von 24 Muffins sind gegessen. Das ist 18/24.
Schritt 2: 18 und 24 lassen sich beide durch 6 teilen.
Schritt 3: Je 6 Muffins bilden eine Gruppe: 3 von 4 Gruppen sind gegessen. [Tabelle: teile / gefaerbt / teil_text]
Schritt 4: Vollständig gekürzt ist 18/24 = 3/4.
Typischer Fehler: 18/24 = 9/12 stimmt, ist aber nicht vollständig gekürzt. 9 und 12 lassen sich noch durch 3 teilen: 3/4.
### Lernkarte „Verhältnisse kürzen“
Einstieg: In der Klasse sind 12 Mädchen und 18 Jungen. Auf 2 Mädchen kommen also 3 Jungen. So einen Vergleich nennt man Verhältnis, geschrieben 2 : 3.
Regel: Verhältnis kürzen: beide Zahlen durch dieselbe Zahl teilen. Vorher gleiche Einheiten herstellen.
Wörter: Verhältnis: Vergleich zweier Größen, geschrieben a : b; kürzen: beide Zahlen durch dieselbe Zahl teilen
Schritt 1: Mädchen : Jungen = 12 : 18.
Schritt 2: Zum Kürzen: Beide Zahlen sind durch 6 teilbar.
Schritt 3: 12 : 6 = 2 und 18 : 6 = 3. Gekürzt: 2 : 3. [Tabelle: teile / gefaerbt]
Typischer Fehler: 1 m : 25 cm ist nicht 1 : 25. Erst gleiche Einheiten: 100 cm : 25 cm = 4 : 1.
### Lernkarte „Gleichwertige Verhältnisse“
Einstieg: Für Saft mischst du 3 Becher Sirup mit 5 Bechern Wasser. Für eine große Kanne nimmst du von beidem viermal so viel. Der Saft schmeckt gleich: Die Verhältnisse sind gleichwertig.
Regel: Gleichwertig: beide Zahlen mit derselben Zahl malnehmen oder teilen. Addieren verändert das Verhältnis.
Wörter: gleichwertig: beide Zahlen mit derselben Zahl malgenommen; das Verhältnis bleibt gleich
Schritt 1: Gesucht: 3 : 5 = □ : 20.
Schritt 2: Von 5 nach 20 nimmt man mal 4.
Schritt 3: Also auch 3 · 4 = 12: 3 : 5 = 12 : 20. [Tabelle: teile / gefaerbt]
Typischer Fehler: 18 : 20 ist falsch: Zu beiden 15 addieren verändert den Geschmack. Bei Verhältnissen wird multipliziert.
### Lernkarte „Gemischte Zahlen umwandeln“
Einstieg: Nach dem Fest bleiben 2 ganze Pizzen und 3/4 Pizza übrig. Man schreibt kurz 2 3/4 Pizzen. So eine Zahl heißt gemischte Zahl.
Regel: Gemischte Zahl in Bruch: Ganze mal Nenner plus Zähler. Rückwärts teilst du mit Rest.
Wörter: gemischte Zahl: Ganze und ein Bruch zusammen: 2 3/4 heißt 2 + 3/4; unechter Bruch: ein Bruch mit Zähler größer als der Nenner, z. B. 11/4
Schritt 1: Jede ganze Pizza hat 4 Viertel. 2 Pizzen sind 8 Viertel.
Schritt 2: Dazu kommen noch 3 Viertel: 8 + 3 = 11 Viertel. [Tabelle: teile / gefaerbt / teil_text; teile / gefaerbt / teil_text]
Schritt 3: Also ist 2 3/4 = 11/4. Das ist ein unechter Bruch.
Schritt 4: Rückwärts: 11 : 4 = 2 Rest 3. Also 11/4 = 2 3/4.
Typischer Fehler: 2 3/4 heißt nicht 2 · 3/4. Zwei Pizzen und drei Viertel sind 2 + 3/4, also mehr als 2 Pizzen.
### Lernkarte „Kleinstes gemeinsames Vielfaches (kgV)“
Einstieg: Lena läuft eine Runde in 4 Minuten, Tim in 6 Minuten. Sie starten gleichzeitig. Gemeinsam am Start sind sie wieder beim kleinsten gemeinsamen Vielfachen.
Regel: Geh die Vielfachen der größeren Zahl durch. Das erste, das auch zur kleineren passt, ist das kgV.
Wörter: gemeinsame Vielfache: Zahlen, die in beiden Einmaleins-Reihen vorkommen; kgV(4, 6): das kleinste gemeinsame Vielfache von 4 und 6
Schritt 1: Nimm die größere Zahl: Tim ist nach 6, 12, 18 Minuten am Start. [Tabelle: Tim (6 min) / 6 / 12 / 18; Lena (4 min) / ? / ? / ?]
Schritt 2: Lena ist nach 4, 8, 12 Minuten am Start. [Tabelle: Tim (6 min) / 6 / 12 / 18; Lena (4 min) / 4 / 8 / 12]
Schritt 3: 12 steht in beiden Reihen: das erste gemeinsame Vielfache.
Schritt 4: kgV(4, 6) = 12: Lena läuft 3 Runden, Tim 2.
Typischer Fehler: 4 · 6 = 24 ist gemeinsam, aber nicht das kleinste Vielfache. Die beiden treffen sich schon nach 12 Minuten.
### Lernkarte „Brüche vergleichen“
Einstieg: Vom Apfelkuchen ist noch 3/4 übrig, vom Schokokuchen 5/6. Die Stücke sind verschieden groß. Schneidest du beide gleich fein, heißt die Stückzahl Hauptnenner.
Regel: Bei gleichem Nenner gewinnt der größere Zähler. Sonst erweiterst du zuerst auf den Hauptnenner.
Wörter: Hauptnenner: die kleinste Zahl, in die beide Nenner passen; Primfaktorzerlegung: eine Zahl als Produkt von Primzahlen schreiben: 12 = 2 · 2 · 3
Schritt 1: 12 steht in der Viererreihe und in der Sechserreihe. 12 ist der Hauptnenner.
Schritt 2: Oder mit der Primfaktorzerlegung: 4 = 2 · 2 und 6 = 2 · 3.
Schritt 3: Jeder Faktor so oft wie nötig: 2 · 2 · 3 = 12.
Schritt 4: Erweitere beide: 3/4 = 9/12 und 5/6 = 10/12. [Tabelle: teile / gefaerbt / teil_text]
Schritt 5: 10 Stücke sind mehr als 9. Also ist 5/6 größer.
Typischer Fehler: „3/8 ist größer als 3/5, weil 8 > 5“ ist falsch. Achtel sind kleinere Stücke als Fünftel.
### Lernkarte „Brüche am Zahlenstrahl“
Einstieg: Der Weg zur Festwiese ist 1 km lang. 4 Schilder teilen ihn in 5 gleich lange Stücke. So eine Linie mit Strichen heißt Zahlenstrahl.
Regel: Der Nenner teilt die Strecke, der Zähler zählt die Stücke. Zähle von 0 aus nach rechts.
Wörter: Zahlenstrahl: eine Linie, auf der die Zahlen der Reihe nach in gleichen Abständen liegen
Schritt 1: Der Nenner 5 sagt: Teile die Strecke von 0 bis 1 in 5 Stücke.
Schritt 2: Der Zähler 3 sagt: Geh 3 Stücke nach rechts. [Bild ohne Text]
Schritt 3: Beim 3. Strich liegt 3/5. [Bild ohne Text]
Schritt 4: Hat der Strahl 10 Teile, erweitere zuerst: 3/5 = 6/10, also der 6. Strich. [Bild ohne Text]
Schritt 5: Brüche über 1: 7/5 sind 5 Stücke bis 1 und noch 2 weiter. [Bild ohne Text]
Typischer Fehler: 3/5 beim 5. Strich ist falsch. Dort bist du schon an der Festwiese, also bei 1.

## Aufgabe VT8-056
Ein Zahlenstrahl geht von 0 bis 3. Jede Einheit ist in 6 gleiche Stücke geteilt. Der Punkt P liegt bei 2 1/3. Wie viele Schritte (jeder Schritt ist ein Stück) liegt P rechts von der 0? Q liegt 3 Schritte weiter rechts als P. Welchen Zähler hat Q als Bruch mit dem Nenner 6?
Felder zum Ausfüllen: P liegt □ Schritte rechts von 0, Q = □/6  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT8-057
Ein Zahlenstrahl geht von 0 bis 2 und ist in 10 gleiche Stücke geteilt. Ein Punkt liegt 7 Schritte rechts von der 0 (jeder Schritt ist ein Stück). In welcher Zeile steckt der erste Fehler, und welcher Bruch ist der Punkt richtig (Nenner 5)?
[Tabelle: Zeile / Das Kind schreibt; 1 / Ein Stück ist 1/10.; 2 / 7 Stücke sind 7/10.; 3 / Der Punkt ist 7/10.]
Felder zum Ausfüllen: Fehler in Zeile □, der Punkt ist □/□  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder

## Aufgabe VT8-058
Ein Zahlenstrahl reicht von 0 bis 2 und ist in Viertel geteilt. Ina sagt: „7/4 liegt zwischen 0 und 1, denn ein Bruch ist immer kleiner als 1.“ Was stimmt?
A) Richtig, denn ein Bruch ist immer kleiner als 1.
B) Falsch, denn 7/4 liegt genau bei der 2, denn 7 ist fast 8.
C) Richtig, denn man zählt 7 Schritte von der 2 nach links.
D) Falsch, denn 4 Viertel sind schon 1, und 7/4 liegt weiter rechts.
Antwort: ein Buchstabe

## Aufgabe VT8-059
Ein Zahlenstrahl geht von 0 bis 3. Jede Einheit ist in 6 gleiche Stücke geteilt. Der Punkt P liegt 14 Schritte rechts von der 0 (jeder Schritt ist ein Stück). Schreibe P als gemischte Zahl, den Bruchteil so einfach wie möglich (Zähler und Nenner durch dieselbe Zahl geteilt, bis es nicht mehr geht).
Felder zum Ausfüllen: P = □ □/□  (Hinweis: Je Feld eine ganze Zahl.)
Antwort: Liste der Zahlen in der Reihenfolge der Felder
