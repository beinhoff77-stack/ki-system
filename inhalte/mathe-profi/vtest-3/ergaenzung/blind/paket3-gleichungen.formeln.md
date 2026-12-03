# Blindlösung gleichungen.formeln (Klasse 8)

Hinweis: Die Bilder der Lernkarten (Zahlengeraden, Skizzen) sind in dieser Textfassung nicht abgedruckt; der Schritt-Text dazu steht da.
Du bist ein Kind der genannten Klassenstufe und löst Aufgaben nur mit dem, was in den Lernkarten (Erklärungen) und im Aufgabentext steht.
Du hast keine anderen Hilfen. Für JEDE Aufgabe gib an:
1. deine Antwort (Auswahl: der Buchstabe A–D; Zahl: die Zahl; Lücken: die Zahlen in der Reihenfolge der Felder □),
2. jedes Wort oder Zeichen, das du aus den Lernkarten nicht kennst oder nicht verstehst (oder „keins“),
3. jede zweite mögliche Lesart des Textes oder der Optionen, bei der eine andere Antwort herauskäme (oder „keine“),
4. ob du die Aufgabe beim ersten Lesen verstanden hast („einmal“) oder zweimal lesen musstest („zweimal“),
5. wenn du dir bei der Antwort unsicher bist: warum.
Format von "antwort" (bitte genau so): Auswahl = ein Buchstabe als Text, z. B. "C"; Zahl = eine Zahl; Lücken/Felder = eine Liste von Zahlen in der Reihenfolge der Felder, z. B. [2, -18] (keine Wörterbücher, kein Text).
Gib das Ergebnis als JSON aus: {"VT3-xxx": {"antwort": ..., "unbekannte_woerter": [...], "zweite_lesart": "...", "lesen": "einmal" oder "zweimal", "unsicher": "..."}, ...}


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
Für Taxifahrten gilt K = G + p · s (K Kosten in €, G Grundgebühr 6 €, p Preis 4 € für 1 km, s Strecke in km). Wie viele ganze km kann man höchstens fahren, wenn man höchstens 53 € zahlen will?
Antwort: eine Zahl (Einheit km)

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
Es gilt v = s : t (v in km/h, s in km, t in h). Eine Radfahrerin fährt 12 km in 30 Minuten. Wie groß ist v?
Antwort: eine Zahl (Einheit km/h)

## Aufgabe VT3-133
Für ein Rechteck gilt A = a · b (A Fläche in cm², a und b Seiten in cm). Ein Kind berechnet b für A = 48 cm² und a = 6 cm.
Zeile 1: Umgestellt gilt b = A − a.
Zeile 2: Einsetzen: b = 48 − 6.
Zeile 3: Also ist b = 42 cm.
In welcher Zeile steckt der erste Fehler, und wie lang ist b richtig?
Felder zum Ausfüllen: Fehler in Zeile □, richtig: b = □ cm  (Hinweis: Je Feld eine ganze Zahl.)

## Aufgabe VT3-135
Aus v = s : t soll s berechnet werden. Welche Umstellung stimmt?
A) s = v · t, denn Malnehmen mit t macht das Teilen durch t rückgängig.
B) s = v : t, denn man teilt beide Seiten der Formel noch einmal durch t.
C) s = t : v, denn s und v tauschen beim Umstellen einfach die Plätze.
D) s = v − t, denn das Gegenteil von „durch t“ ist „minus t“.
