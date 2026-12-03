# Blindlösung gleichungen.formeln (Klasse 8)

Hinweis: Die Bilder der Lernkarten (Zahlengeraden, Skizzen) sind in dieser Textfassung nicht abgedruckt; der Schritt-Text dazu steht da.
Du bist ein Kind der genannten Klassenstufe und löst Aufgaben nur mit dem, was in den Lernkarten (Erklärungen) und im Aufgabentext steht.
Du hast keine anderen Hilfen. Für JEDE Aufgabe gib an:
1. deine Antwort (Auswahl: der Buchstabe A–D; Zahl: die Zahl; Lücken: die Zahlen in der Reihenfolge der Felder □),
2. jedes Wort oder Zeichen, das du aus den Lernkarten nicht kennst oder nicht verstehst (oder „keins“),
3. jede zweite mögliche Lesart des Textes oder der Optionen, bei der eine andere Antwort herauskäme (oder „keine“),
4. wenn du dir bei der Antwort unsicher bist: warum.
Gib das Ergebnis als JSON aus: {"VT3-xxx": {"antwort": ..., "unbekannte_woerter": [...], "zweite_lesart": "...", "unsicher": "..."}, ...}


## Lernkarten bis „zwei_schritte“
Ziel des Themas: Formeln aus Geometrie, Physik und Alltag nach einer gesuchten Größe auflösen und damit rechnen.
Merke: Umkehrrechnung: Mal ↔ Geteilt, Plus ↔ Minus. | Rückwärts vorgehen: Was zuletzt gerechnet wurde, wird zuerst rückgängig gemacht. | Probe mit Zahlen zeigt, ob eine Umstellung stimmt.
### Lernkarte „Formeln in einem Schritt umstellen“
Einstieg: An der Obsttheke gilt Preis = Kilopreis · Menge. Bei 2 € pro kg willst du wissen, wie viel du für 5 € bekommst. Dafür musst du die Formel umstellen.
Regel: Mach die Rechnung mit der Umkehrrechnung rückgängig. Mal wird zu geteilt, plus wird zu minus – auf beiden Seiten.
Wörter: Formel: eine Rechenvorschrift mit Buchstaben, z. B. P = k · m; umstellen: so umschreiben, dass das Gesuchte allein steht; Umkehrrechnung: die Rechnung, die etwas rückgängig macht: mal ↔ geteilt
Schritt 1: Die Formel ist P = k · m. Gesucht ist die Menge m.
Schritt 2: m wird mit k malgenommen. Die Umkehrrechnung ist: durch k teilen.
Schritt 3: Beide Seiten durch k teilen: m = P : k.
Schritt 4: Mit Zahlen: m = 5 : 2 = 2,5. Du bekommst 2,5 kg. [Tabelle: Größe / Zeichen / Wert; Preis / P / 5 €; Kilopreis / k / 2 €/kg; Menge / m / 2,5 kg]
Typischer Fehler: m = P · k wäre 5 · 2 = 10 kg für 5 € – viel zu viel. Was malgenommen wird, wird beim Umstellen geteilt.
### Lernkarte „Formeln in zwei Schritten umstellen“
Einstieg: Ein Taxi kostet 4 € Grundgebühr und 2 € pro Kilometer. Du hast 20 € bezahlt – wie weit bist du gefahren? Dafür machst du zwei Rechenschritte rückwärts.
Regel: Gehe rückwärts vor: Was zuletzt gerechnet wurde, kommt zuerst weg. Meist erst plus oder minus, dann mal oder geteilt.
Wörter: Grundgebühr: Betrag, den man immer zahlt, auch für 0 km; rückwärts: was zuletzt gerechnet wurde, machst du zuerst rückgängig
Schritt 1: Die Formel ist K = G + p · s. Gesucht ist die Strecke s.
Schritt 2: + G kam zuletzt dazu, also zuerst abziehen: K − G = p · s.
Schritt 3: Dann beide Seiten durch p teilen: s = (K − G) : p.
Schritt 4: Mit Zahlen: (20 − 4) : 2 = 8. Du bist 8 km gefahren. [Tabelle: Größe / Zeichen / Wert; Kosten / K / 20 €; Grundgebühr / G / 4 €; Preis je km / p / 2 €; Strecke / s / 8 km]
Typischer Fehler: s = K : p − G ist falsch: 20 : 2 − 4 = 6 km statt 8 km. Die Grundgebühr muss zuerst weg.

## Aufgabe VT3-127
Für Taxifahrten gilt K = G + p · s: K sind die Gesamtkosten in €, G die Grundgebühr in €, p der Preis für 1 km in € und s die Strecke in km. Ben stellt die Formel nach s um und schreibt s = K : p − G : p. Welche Aussage stimmt?
A) Ben hat sich geirrt, denn die Grundgebühr G darf beim Umstellen nicht durch p geteilt werden, nur K.
B) Ben hat sich geirrt, denn beim Umstellen darf die Größe p nur einmal in der Formel vorkommen.
C) Ben hat sich geirrt, denn mit K = 20, G = 4 und p = 2 ergibt seine Formel 6 km, die richtige Umstellung aber 8 km.
D) Ben hat recht, denn K − G durch p zu teilen heißt, K und G einzeln durch p zu teilen und abzuziehen.

## Aufgabe VT3-128
Für ein Rechteck mit den Seiten a und b gilt U = 2 · a + 2 · b; U ist der Umfang in cm. Ein Kind will b ausrechnen, wenn a = 8 cm und U = 30 cm sind. Zeile 1: Zuerst wird 2 · a abgezogen: U − 2 · a = 2 · b. Zeile 2: Dann wird durch 2 geteilt: b = (U − a) : 2. Zeile 3: Einsetzen ergibt b = (30 − 8) : 2 = 22 : 2 = 11. Zeile 4: Die Seite b ist 11 cm lang. In welcher Zeile steckt der erste Fehler, und wie lang ist b richtig?
Antwort-Schablone: Fehler in Zeile □, richtig: b = □ cm  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-129
Zwei Zahlenrätsel mit natürlichen Zahlen. Rätsel A: Man verdoppelt eine Zahl und addiert dann 6. Das Ergebnis ist 30. Rätsel B: Man addiert zu einer Zahl zuerst 6 und verdoppelt dann. Das Ergebnis ist 30. Wie heißt die gesuchte Zahl bei Rätsel A, und wie heißt sie bei Rätsel B?
Antwort-Schablone: Rätsel A: □, Rätsel B: □  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-130
Im Kletterpark gilt K = G + p · h: K sind die Kosten in €, G die Grundgebühr in €, p der Preis für 1 Stunde in € und h die Zeit in Stunden. Mara zahlt 30 € bei G = 6 € und p = 4 €. Sie rechnet h = 30 : 4 − 6 = 1,5 und merkt, dass 1,5 Stunden zu wenig sind. Warum muss man die 6 € zuerst abziehen, bevor man durch 4 € teilt?
A) Weil nur 24 der 30 € zu den Stunden gehören; die Grundgebühr wird schon für 0 Stunden bezahlt.
B) Weil in jeder Rechnung das Minus vor dem Geteilt gerechnet wird, nicht umgekehrt.
C) Weil man beim Umstellen mit der kleineren Zahl beginnt, und 6 ist die kleinste Zahl der Aufgabe.
D) Weil die 6 € und die 4 € zusammengehören; man teilt zuerst durch 4 + 6 = 10 und rechnet dann weiter.

## Aufgabe VT3-131
Ein Fotoladen berechnet für n Abzüge die Kosten K = G + 0,2 · n: K sind die Kosten in €, G die Grundgebühr in €, und ein Abzug kostet 0,20 €. Normalerweise ist G = 3 €. Mit einem Gutschein sinkt G auf 1 €. Wie viele Abzüge mehr bekommt man mit dem Gutschein für 12 €?
Antwort: eine Zahl

## Lernkarten bis „einsetzen“
Ziel des Themas: Formeln aus Geometrie, Physik und Alltag nach einer gesuchten Größe auflösen und damit rechnen.
Merke: Umkehrrechnung: Mal ↔ Geteilt, Plus ↔ Minus. | Rückwärts vorgehen: Was zuletzt gerechnet wurde, wird zuerst rückgängig gemacht. | Probe mit Zahlen zeigt, ob eine Umstellung stimmt.
### Lernkarte „Formeln in einem Schritt umstellen“
Einstieg: An der Obsttheke gilt Preis = Kilopreis · Menge. Bei 2 € pro kg willst du wissen, wie viel du für 5 € bekommst. Dafür musst du die Formel umstellen.
Regel: Mach die Rechnung mit der Umkehrrechnung rückgängig. Mal wird zu geteilt, plus wird zu minus – auf beiden Seiten.
Wörter: Formel: eine Rechenvorschrift mit Buchstaben, z. B. P = k · m; umstellen: so umschreiben, dass das Gesuchte allein steht; Umkehrrechnung: die Rechnung, die etwas rückgängig macht: mal ↔ geteilt
Schritt 1: Die Formel ist P = k · m. Gesucht ist die Menge m.
Schritt 2: m wird mit k malgenommen. Die Umkehrrechnung ist: durch k teilen.
Schritt 3: Beide Seiten durch k teilen: m = P : k.
Schritt 4: Mit Zahlen: m = 5 : 2 = 2,5. Du bekommst 2,5 kg. [Tabelle: Größe / Zeichen / Wert; Preis / P / 5 €; Kilopreis / k / 2 €/kg; Menge / m / 2,5 kg]
Typischer Fehler: m = P · k wäre 5 · 2 = 10 kg für 5 € – viel zu viel. Was malgenommen wird, wird beim Umstellen geteilt.
### Lernkarte „Formeln in zwei Schritten umstellen“
Einstieg: Ein Taxi kostet 4 € Grundgebühr und 2 € pro Kilometer. Du hast 20 € bezahlt – wie weit bist du gefahren? Dafür machst du zwei Rechenschritte rückwärts.
Regel: Gehe rückwärts vor: Was zuletzt gerechnet wurde, kommt zuerst weg. Meist erst plus oder minus, dann mal oder geteilt.
Wörter: Grundgebühr: Betrag, den man immer zahlt, auch für 0 km; rückwärts: was zuletzt gerechnet wurde, machst du zuerst rückgängig
Schritt 1: Die Formel ist K = G + p · s. Gesucht ist die Strecke s.
Schritt 2: + G kam zuletzt dazu, also zuerst abziehen: K − G = p · s.
Schritt 3: Dann beide Seiten durch p teilen: s = (K − G) : p.
Schritt 4: Mit Zahlen: (20 − 4) : 2 = 8. Du bist 8 km gefahren. [Tabelle: Größe / Zeichen / Wert; Kosten / K / 20 €; Grundgebühr / G / 4 €; Preis je km / p / 2 €; Strecke / s / 8 km]
Typischer Fehler: s = K : p − G ist falsch: 20 : 2 − 4 = 6 km statt 8 km. Die Grundgebühr muss zuerst weg.
### Lernkarte „Ist die Umstellung richtig?“
Einstieg: Ein quadratisches Beet bekommt einen Zaun: Umfang = 4 · Seitenlänge. Jemand stellt die Formel um und ist unsicher. Er probiert es aus – das ist die Probe mit Zahlen.
Regel: Prüfe mit zwei erfundenen Zahlen. Original und Umstellung müssen dasselbe ergeben. Nimm keine 0 und keine 1.
Wörter: Umfang: die Länge einmal um die Figur herum; Probe mit Zahlen: erfundene Werte einsetzen und vergleichen
Schritt 1: Behauptung: Aus u = 4 · a folgt a = u − 4.
Schritt 2: Erfinde a = 3 m. Dann ist u = 4 · 3 = 12 m. [Bild: Zahlengerade bzw. Skizze, hier nur als Text wiedergegeben]
Schritt 3: In die Umstellung: 12 − 4 = 8. Herauskommen müsste aber 3.
Schritt 4: Also ist die Umstellung falsch. Richtig ist a = u : 4.
Typischer Fehler: Ein Beispiel kann zufällig passen: a = u − 12 klappt bei a = 4. Mit a = 5 aber nicht mehr. Teste zwei verschiedene Zahlen.
### Lernkarte „Umstellen und Werte einsetzen“
Einstieg: Deine Radtour ist 45 km lang, du fährst im Schnitt 18 km pro Stunde. Wie lange bist du unterwegs? Erst umstellen, dann die Zahlen mit Einheiten einsetzen.
Regel: Erst nach der gesuchten Größe umstellen, dann einsetzen. Die Einheit des Ergebnisses zeigt, ob es stimmt.
Wörter: Einheit: was hinter der Zahl steht: km, h, km/h; v = s : t: Geschwindigkeit = Strecke : Zeit; h: Abkürzung für Stunde
Schritt 1: Die Formel ist v = s : t. Gesucht ist die Zeit t.
Schritt 2: Mal t, dann durch v teilen: t = s : v.
Schritt 3: Einsetzen: t = 45 km : 18 km/h = 2,5 h. [Tabelle: Größe / Zeichen / Wert; Strecke / s / 45 km; Geschwindigkeit / v / 18 km/h; Zeit / t / 2,5 h]
Schritt 4: km geteilt durch km/h ergibt h, also eine Zeit. Das passt.
Typischer Fehler: t = v : s ergibt 0,4 h. Das ist falsch: 45 km in 24 Minuten schafft niemand. Die Einheit wäre auch keine Zeit.

## Aufgabe VT3-132
Für die Geschwindigkeit gilt v = s : t (v in km/h, s in km, t in h). Zur Erinnerung: Die Durchschnittsgeschwindigkeit einer ganzen Fahrt ist die ganze Strecke geteilt durch die ganze Fahrzeit. Ein Lieferwagen fährt 60 km zu einem Lager und denselben Weg zurück. Hin fährt er mit 30 km/h, zurück mit 20 km/h. Wie groß ist seine Durchschnittsgeschwindigkeit auf der ganzen Fahrt (Hinweg und Rückweg zusammen)?
Antwort: eine Zahl (Einheit km/h)

## Aufgabe VT3-133
Eine Wanderin geht 3 000 m weit, ihre Geschwindigkeit ist 6 km/h. Ein Kind berechnet die Gehzeit t. Zeile 1: Gegeben sind s = 3 000 m und v = 6 km/h, gesucht ist die Zeit t. Zeile 2: Umgestellt gilt t = s : v. Zeile 3: Einsetzen ergibt t = 3 000 : 6 = 500. Zeile 4: Es sind also 500 Stunden. In welcher Zeile steckt der erste Fehler, und wie viele Minuten dauert die Wanderung richtig?
Antwort-Schablone: Fehler in Zeile □, richtig: □ Minuten  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-134
Für die Geschwindigkeit gilt v = s : t (v in km/h, s in km, t in h). Ein Radfahrer fährt gleichmäßig. Bei 12 km/h braucht er für eine Strecke 3 Stunden. Wie viele Stunden braucht er für dieselbe Strecke bei 18 km/h?
Antwort: eine Zahl (Einheit h)

## Aufgabe VT3-135
Für die Dichte eines Körpers gilt ρ = m : V: ρ ist die Dichte in g/cm³, m die Masse in g und V das Volumen in cm³. Ein Kind will die Masse m berechnen und schreibt m = ρ : V. Woran erkennt man schon an den Einheiten, dass das nicht stimmen kann?
A) Die Einheit g kommt in ρ : V nicht vor, deshalb kann nur eine Zahl ohne Einheit herauskommen.
B) Eine Masse ergibt sich nur aus Größen mit gleicher Einheit, und ρ und V haben verschiedene Einheiten.
C) Beim Umstellen ändert sich die Einheit der gesuchten Größe nicht, deshalb müsste m dann g/cm³ haben.
D) Nur wenn man ρ mit V malnimmt, kürzen sich die cm³ weg, und es bleibt g übrig.

## Aufgabe VT3-136
Für ein rechteckiges Beet mit der Länge l und der Breite b gilt: Der Umfang ist u = 2 · (l + b), die Fläche ist A = l · b (Längen in m, A in m²). Ein Beet ist 6 m lang. Der Zaun rings um das Beet ist 26 m lang. Wie breit ist das Beet, und wie groß ist seine Fläche?
Antwort-Schablone: Breite □ m, Fläche □ m²  (Hinweis: Je Feld eine ganze Zahl.)
