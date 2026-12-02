/* Entwurf 5: erfundene Daten (Testkind, Mathe Klasse 8), gemeinsam für index.html und besprechung.html */
/* ---------- erfundene Daten (Testkind, Mathe Klasse 8) ---------- */
// Flug: f = falsch, a = Antworten im Flug (letzte Lerntage), sonst = eigener Schnitt des Kindes in %
const FLUEGE = {
  bruch: { n: 1, name: 'Bruchterme und Bruchgleichungen', etappen: 9, f: 13, a: 88, fs: [3, 6, 4], as: [40, 30, 18], sonst: 12 },
  lgs:   { n: 2, name: 'Lineare Gleichungssysteme', etappen: 5, f: 8, a: 41, fs: [3, 4, 1], as: [15, 16, 10], sonst: 12 },
  proz:  { n: 3, name: 'Prozent- und Zinsrechnung', etappen: 4, f: 6, a: 52, fs: [2, 2, 2], as: [20, 20, 12], sonst: 12 },
  prop:  { n: 4, name: 'Proportionalität', etappen: 5, f: 6, a: 60, fs: [1, 3, 2], as: [25, 22, 13], sonst: 12 },
  term:  { n: 5, name: 'Terme und Binome', etappen: 7, f: 4, a: 70, fs: [2, 2, 0], as: [32, 28, 10], sonst: 13 },
  fkt:   { n: 6, name: 'Lineare Funktionen', etappen: 4, f: 2, a: 40, fs: [1, 1, 0], as: [18, 14, 8], sonst: 12 },
};
// Fehler: [Stufe, Aufgabe, eingegeben, richtig, Datum, Sek. gebraucht, Sek. üblich, Lösungsweg]
const E = [
 { id: 'kuerzen', flug: 'bruch', titel: 'Bruchterme kürzen', ant: 14, warum: 'dieselbe Aufgabe an zwei Tagen', ort: 'liste', f: [
   [2, 'Kürze: (x² − 9)/(x + 3)', 'x + 3', 'x − 3', '28.11.', 102, 50, 'Zähler zerlegen: x² − 9 = (x − 3)(x + 3). Dann (x + 3) kürzen → x − 3.'],
   [1, 'Kürze: 4ab/(6b)', '4a/6', '2a/3', '26.11.', 31, 35, 'b kürzen, dann 4 und 6 durch 2 teilen → 2a/3.'],
   [2, 'Kürze: (x² − 9)/(x + 3)', 'x − 9', 'x − 3', '26.11.', 75, 50, 'Zähler zerlegen: x² − 9 = (x − 3)(x + 3). Dann (x + 3) kürzen → x − 3.']] },
 { id: 'addieren', flug: 'bruch', titel: 'Bruchterme addieren', ant: 6, wieder: true, warum: 'nach Besprechung am 24.11. · 2 neue Fehler',
   verlauf: '2× besprochen (12.11., 24.11.) · Nachprüfung 1 von 3 richtig', ort: 'liste', f: [
   [3, '1/x + 2/(x + 1)', '3/(2x + 1)', '(3x + 1)/(x(x + 1))', '1.12.', 155, 80, 'Hauptnenner x(x + 1): (x + 1)/(x(x + 1)) + 2x/(x(x + 1)) = (3x + 1)/(x(x + 1)).'],
   [2, '3/(2x) + 1/(3x)', '4/(5x)', '11/(6x)', '30.11.', 88, 60, 'Hauptnenner 6x: 9/(6x) + 2/(6x) = 11/(6x).']] },
 { id: 'defmenge', flug: 'bruch', titel: 'Definitionsmenge bestimmen', ant: 9, warum: '3 Fehler in 10 Lerntagen', ort: 'liste', f: [
   [2, 'Definitionsmenge von 5/(x² − 4)', 'ℚ∖{2}', 'ℚ∖{−2; 2}', '2.12.', 64, 45, 'x² − 4 = 0 ⇒ x = 2 oder x = −2. Beide Werte ausschließen.'],
   [3, 'Definitionsmenge von 1/x + 3/(x − 5)', 'ℚ∖{5}', 'ℚ∖{0; 5}', '30.11.', 96, 70, 'Nenner null setzen: x = 0 und x − 5 = 0 ⇒ x = 5. Beide ausschließen.'],
   [2, 'Definitionsmenge von 2/(3x − 6)', 'ℚ∖{6}', 'ℚ∖{2}', '27.11.', 52, 50, '3x − 6 = 0 ⇒ x = 2.']] },
 { id: 'loesen', flug: 'bruch', titel: 'Bruchgleichungen lösen', ant: 12, warum: '1 Fehler im Flugtest (zählt doppelt)', ort: 'liste', f: [
   [2, '3/(x − 2) = 6/x', 'x = −4', 'x = 4', '2.12.', 190, 95, 'Mit x(x − 2) multiplizieren: 3x = 6(x − 2) → 3x = 6x − 12 → x = 4.'],
   [3, '2/(x + 1) + 1/(x − 1) = 1', 'x = 3', 'x = 0 oder x = 3', '29.11.', 240, 150, 'Mit (x + 1)(x − 1) multiplizieren: 3x − 1 = x² − 1 → x² − 3x = 0 → x = 0 oder x = 3.']] },
 { id: 'einsetz', flug: 'lgs', titel: 'Einsetzungsverfahren', ant: 18, warum: '5 Fehler · über ein Viertel der Antworten', ort: 'liste', f: [
   [1, 'y = 2x − 1 und x + y = 5', 'x = 2; y = 4', 'x = 2; y = 3', '1.12.', 70, 75, 'y einsetzen: x + 2x − 1 = 5 → x = 2. Dann y = 2·2 − 1 = 3.'],
   [1, 'x = 3y und 2x − y = 10', 'x = 3; y = 1', 'x = 6; y = 2', '1.12.', 58, 70, 'x einsetzen: 6y − y = 10 → y = 2. Dann x = 6.'],
   [2, 'y = x + 4 und 3x − y = 2', 'x = 1; y = 5', 'x = 3; y = 7', '29.11.', 120, 80, '3x − (x + 4) = 2 → 2x = 6 → x = 3. Dann y = 7.'],
   [2, 'x = 2y − 3 und x + 3y = 7', 'x = 1; y = 4', 'x = 1; y = 2', '29.11.', 98, 85, '2y − 3 + 3y = 7 → 5y = 10 → y = 2. Dann x = 1.'],
   [3, 'y = 3x − 2 und 2y − x = 6', 'x = 2; y = 1', 'x = 2; y = 4', '27.11.', 175, 110, '2(3x − 2) − x = 6 → 5x = 10 → x = 2. Dann y = 4.']] },
 // erscheinen erst im Fall „10 Etappen in der Liste“ (sonst unter Beobachtung)
 { id: 'addver', flug: 'lgs', titel: 'Additionsverfahren', ant: 12, warum: '3 Fehler in 10 Lerntagen', ort: 'extra', abl: { art: 'beob', am: '27.11.' }, f: [
   [1, 'x + y = 7 und x − y = 1', 'x = 4; y = 4', 'x = 4; y = 3', '1.12.', 44, 50, 'Addieren: 2x = 8 → x = 4. Dann y = 3.'],
   [2, '2x + y = 9 und 3x − y = 6', 'x = 3; y = 2', 'x = 3; y = 3', '30.11.', 77, 65, 'Addieren: 5x = 15 → x = 3. Dann y = 3.'],
   [2, '3x + 2y = 12 und x − 2y = 4', 'x = 4; y = 2', 'x = 4; y = 0', '28.11.', 95, 70, 'Addieren: 4x = 16 → x = 4. Dann 4 − 2y = 4 → y = 0.']] },
 { id: 'prozsatz', flug: 'proz', titel: 'Prozentsatz bestimmen', ant: 15, warum: '3 Fehler in 10 Lerntagen', ort: 'extra', abl: { art: 'beob', am: '27.11.' }, f: [
   [1, '12 von 80 sind wie viel Prozent?', '1,5 %', '15 %', '2.12.', 40, 45, '12 : 80 = 0,15 = 15 %.'],
   [2, '45 von 60 sind wie viel Prozent?', '133 %', '75 %', '30.11.', 66, 50, '45 : 60 = 0,75 = 75 %.'],
   [1, '9 von 25 sind wie viel Prozent?', '0,36 %', '36 %', '29.11.', 38, 40, '9 : 25 = 0,36 = 36 %.']] },
 { id: 'zinsen', flug: 'proz', titel: 'Zinsen berechnen', ant: 10, warum: '3 Fehler · über ein Viertel der Antworten', ort: 'extra', abl: { art: 'beob', am: '27.11.' }, f: [
   [2, 'Zinsen für 800 € bei 3 % in 1 Jahr', '2,4 €', '24 €', '1.12.', 82, 60, '800 € · 0,03 = 24 €.'],
   [3, 'Zinsen für 1 500 € bei 2 % in 6 Monaten', '30 €', '15 €', '29.11.', 150, 90, 'Jahreszinsen 30 €, für ein halbes Jahr 15 €.'],
   [3, 'Zinsen für 600 € bei 4 % in 3 Monaten', '24 €', '6 €', '28.11.', 110, 90, 'Jahreszinsen 24 €, für ein Vierteljahr 6 €.']] },
 { id: 'dreisatz', flug: 'prop', titel: 'Dreisatz (proportional)', ant: 11, warum: '3 Fehler in 10 Lerntagen', ort: 'extra', abl: { art: 'beob', am: '27.11.' }, f: [
   [1, '5 Hefte kosten 4 €. Was kosten 8 Hefte?', '5,40 €', '6,40 €', '2.12.', 52, 55, '4 € : 5 = 0,80 € je Heft; 8 · 0,80 € = 6,40 €.'],
   [2, '150 km brauchen 9 l. Wie viel für 400 km?', '21 l', '24 l', '30.11.', 85, 70, '9 l : 150 = 0,06 l je km; 400 · 0,06 = 24 l.'],
   [2, '3 kg kosten 7,50 €. Preis für 5 kg?', '10,50 €', '12,50 €', '27.11.', 72, 60, '7,50 € : 3 = 2,50 € je kg; 5 · 2,50 € = 12,50 €.']] },
 { id: 'antipro', flug: 'prop', titel: 'Antiproportionale Zuordnung', ant: 9, warum: '3 Fehler in 10 Lerntagen', ort: 'extra', abl: { art: 'beob', am: '27.11.' }, f: [
   [3, '4 Arbeiter brauchen 6 Tage. Und 3 Arbeiter?', '4,5 Tage', '8 Tage', '1.12.', 130, 80, 'Arbeit insgesamt: 4 · 6 = 24 Arbeitertage; 24 : 3 = 8 Tage.'],
   [3, 'Vorrat reicht 12 Tage für 5 Personen. Für 8?', '19,2 Tage', '7,5 Tage', '29.11.', 160, 110, '5 · 12 = 60 Personentage; 60 : 8 = 7,5 Tage.'],
   [2, '6 Pumpen leeren in 10 h. Und 4 Pumpen?', '6,7 h', '15 h', '28.11.', 90, 75, '6 · 10 = 60 Pumpenstunden; 60 : 4 = 15 h.']] },
 // unter Beobachtung (zunächst nicht oben)
 { id: 'binom', flug: 'term', titel: 'Binomische Formeln', ant: 16, ort: 'ablage', abl: { art: 'bespr', am: '27.11.', nach: '3 von 3' }, f: [[1, '(a + 3)²', 'a² + 9', 'a² + 6a + 9', '27.11.', 40, 40, 'Mittelglied nicht vergessen: 2 · a · 3 = 6a.']] },
 { id: 'ausklam', flug: 'term', titel: 'Ausklammern', ant: 12, ort: 'ablage', abl: { art: 'bespr', am: '1.12.', nach: '1 von 3' }, f: [[2, '12x − 18', '6(2x − 3)', '6(2x − 3)', '1.12.', 45, 40, 'Größten gemeinsamen Teiler 6 ausklammern.']] },
 { id: 'steig', flug: 'fkt', titel: 'Steigung bestimmen', ant: 10, ort: 'ablage', abl: { art: 'bespr', am: '1.12.', nach: '0 von 3' }, f: [[1, 'Steigung durch (1|2) und (3|6)', '4', '2', '10.11.', 50, 60, 'm = (6 − 2) : (3 − 1) = 2.']] },
 { id: 'fktgl', flug: 'fkt', titel: 'Funktionsgleichung aufstellen', ant: 12, ort: 'ablage', abl: { art: 'einzeln', n: 2 }, f: [[2, 'Gerade durch (0|1) mit Steigung 3', 'y = x + 3', 'y = 3x + 1', '1.12.', 55, 45, 'y = m·x + b mit m = 3 und b = 1.']] },
 { id: 'erweitern', flug: 'bruch', titel: 'Brüche erweitern', ant: 14, ort: 'ablage', abl: { art: 'einzeln', n: 1 }, f: [[1, 'Erweitere 2/(x + 1) mit 3', '6/(x + 3)', '6/(3x + 3)', '2.12.', 35, 40, 'Zähler und Nenner mit 3 multiplizieren: 3 · (x + 1) = 3x + 3.']] },
 { id: 'gleichn', flug: 'bruch', titel: 'Brüche gleichnamig machen', ant: 14, ort: 'ablage', abl: { art: 'einzeln', n: 2 }, f: [
   [1, 'Mache gleichnamig: 2/3 und 3/4', '8/12 und 6/12', '8/12 und 9/12', '1.12.', 40, 40, 'Hauptnenner 3 · 4 = 12: 2/3 = 8/12 und 3/4 = 9/12.'],
   [3, 'Mache gleichnamig: 1/(x + 1) und 2/(x − 1)', '(x − 1)/(x² − 1) und 2/(x² − 1)', '(x − 1)/(x² − 1) und (2x + 2)/(x² − 1)', '28.11.', 120, 80, 'Hauptnenner (x + 1)(x − 1) = x² − 1. Den ersten Bruch mit (x − 1), den zweiten mit (x + 1) erweitern.']] },
 { id: 'klammer', flug: 'term', titel: 'Gleichungen mit Klammern', ant: 13, ort: 'ablage', abl: { art: 'bespr', am: '27.11.', nach: '2 von 3' }, f: [[1, '3(x − 2) = 9', 'x = 1', 'x = 5', '24.11.', 38, 40, '3x − 6 = 9 → x = 5.']] },
 { id: 'ungl', flug: 'term', titel: 'Einfache Ungleichungen', ant: 15, ort: 'ablage', abl: { art: 'bespr', am: '12.11.', nach: '3 von 3' }, f: [[2, '−2x < 8', 'x < −4', 'x > −4', '29.11.', 60, 50, 'Durch −2 teilen: Zeichen dreht sich → x > −4.']] },
];
const ORDER = E.map((e) => e.id);
E.forEach((e) => { e.f = e.f.map((x, i) => ({ id: e.id + i, s: x[0], aufg: x[1], ein: x[2], ric: x[3], dat: x[4], sek: x[5], ueb: x[6], weg: x[7] })); });


// Erklärung der Etappe, Regel (Regel-Universum) und je Etappe EINE neue Aufgabe [Stufe, Aufgabe, Lösungsweg, „gesehen am“ oder null] – erfunden
const EXTRA = {
 kuerzen: { erkl: 'Kürzen heißt: Zähler und Nenner durch denselben Faktor teilen – nur Faktoren, nie Summanden. Erst zerlegen (ausklammern, binomische Formel), dann kürzen.', regel: ['Kürzen nur bei Faktoren', 'Gekürzt wird, was im ganzen Zähler und im ganzen Nenner als Faktor steht. Summanden darf man nicht kürzen. Beispiel: (2x + 6)/(x + 3) = 2(x + 3)/(x + 3) = 2.'], neu: [2, 'Kürze: (x² − 16)/(x − 4)', 'Zähler zerlegen: x² − 16 = (x − 4)(x + 4). Dann (x − 4) kürzen → x + 4.', null] },
 addieren: { erkl: 'Gleichnamig machen: Hauptnenner bestimmen, jeden Bruch erweitern, Zähler addieren. Am Schluss prüfen, ob sich kürzen lässt.', regel: ['Hauptnenner finden', 'Der Hauptnenner enthält jeden Faktor der Nenner so oft, wie er in einem Nenner höchstens vorkommt. Beispiel: Nenner 2x und 3x → Hauptnenner 6x.'], neu: [3, '2/x + 3/(x − 1)', 'Hauptnenner x(x − 1): 2(x − 1)/(x(x − 1)) + 3x/(x(x − 1)) = (5x − 2)/(x(x − 1)).', null] },
 defmenge: { erkl: 'Die Definitionsmenge enthält alle Zahlen, für die kein Nenner null wird. Nenner null setzen, lösen, diese Werte ausschließen.', regel: ['Durch null teilt man nicht', 'Ein Bruch ist nur erklärt, wenn sein Nenner nicht 0 ist. Darum schließt man alle Werte aus, die einen Nenner zu 0 machen.'], neu: [3, 'Definitionsmenge von 4/(x² − 9) + 1/x', 'Nenner null: x² − 9 = 0 → x = 3 oder x = −3; außerdem x = 0. Also ℚ∖{−3; 0; 3}.', null] },
 loesen: { erkl: 'Bruchgleichung: erst Definitionsmenge, dann mit dem Hauptnenner multiplizieren, lösen und prüfen, ob die Lösung zur Definitionsmenge gehört.', regel: ['Mit dem Hauptnenner multiplizieren', 'Multipliziert man beide Seiten mit dem Hauptnenner, verschwinden die Brüche. Die Lösung muss zur Definitionsmenge gehören.'], neu: [3, '4/(x − 1) = 2/x', 'Mit x(x − 1) multiplizieren: 4x = 2(x − 1) → 2x = −2 → x = −1. Gehört zur Definitionsmenge ℚ∖{0; 1}.', '14.11.'] },
 einsetz: { erkl: 'Eine Gleichung nach einer Unbekannten auflösen, in die andere einsetzen, die erste Unbekannte berechnen, dann die zweite.', regel: ['Einsetzen', 'Steht eine Variable allein, ersetzt man sie in der anderen Gleichung durch ihren Term. So bleibt eine Gleichung mit einer Unbekannten.'], neu: [3, 'y = 2x + 1 und 3x − y = 4', '3x − (2x + 1) = 4 → x − 1 = 4 → x = 5. Dann y = 2 · 5 + 1 = 11.', null] },
 addver: { erkl: 'Die Gleichungen addieren, sodass eine Unbekannte wegfällt. Wenn nötig, vorher eine Gleichung mit einer Zahl multiplizieren.', regel: ['Addieren, damit etwas wegfällt', 'Stehen bei einer Variablen entgegengesetzte Zahlen, fällt sie beim Addieren weg.'], neu: [2, 'x + 2y = 8 und 3x − 2y = 4', 'Addieren: 4x = 12 → x = 3. Dann 3 + 2y = 8 → y = 2,5.', null] },
 prozsatz: { erkl: 'Prozentsatz = Prozentwert : Grundwert, als Dezimalzahl, dann mal 100.', regel: ['Prozentsatz', 'p % = W : G. Beispiel: 12 von 80 → 12 : 80 = 0,15 = 15 %.'], neu: [2, '18 von 24 sind wie viel Prozent?', '18 : 24 = 0,75 = 75 %.', null] },
 zinsen: { erkl: 'Jahreszinsen = Kapital · Zinssatz. Für Teile des Jahres rechnet man anteilig.', regel: ['Zinsformel', 'Z = K · p % · (t : 12), mit t in Monaten.'], neu: [3, 'Zinsen für 2 400 € bei 2,5 % in 9 Monaten', 'Jahreszinsen 60 €; 9 von 12 Monaten sind 45 €.', null] },
 dreisatz: { erkl: 'Erst auf eine Einheit rechnen, dann auf die gesuchte Menge.', regel: ['Je mehr, desto mehr', 'Bei proportionaler Zuordnung rechnet man erst auf 1 und dann auf die gewünschte Menge.'], neu: [2, '7 Brötchen kosten 4,20 €. Was kosten 12?', '4,20 € : 7 = 0,60 €; 12 · 0,60 € = 7,20 €.', null] },
 antipro: { erkl: 'Bei antiproportionalen Zuordnungen bleibt das Produkt gleich: erst multiplizieren, dann teilen.', regel: ['Je mehr, desto weniger', 'Bei antiproportionaler Zuordnung ist das Produkt beider Größen immer gleich.'], neu: [3, '8 Maler brauchen 9 Tage. Wie lange brauchen 6?', '8 · 9 = 72 Maler-Tage; 72 : 6 = 12 Tage.', null] },
 binom: { erkl: 'Summe quadrieren: erstes Quadrat, doppeltes Produkt, zweites Quadrat.', regel: ['Erste binomische Formel', '(a + b)² = a² + 2ab + b².'], neu: [1, '(x + 5)²', 'x² + 2 · x · 5 + 25 = x² + 10x + 25.', null] },
 ausklam: { erkl: 'Den größten gemeinsamen Faktor vor eine Klammer ziehen.', regel: ['Ausklammern', 'ab + ac = a(b + c).'], neu: [2, '15x + 25', '5(3x + 5).', null] },
 steig: { erkl: 'Die Steigung ist Höhenunterschied durch Breitenunterschied.', regel: ['Steigung', 'm = (y₂ − y₁) : (x₂ − x₁).'], neu: [1, 'Steigung durch (0|1) und (2|5)', 'm = (5 − 1) : (2 − 0) = 2.', null] },
 fktgl: { erkl: 'Steigung und y-Achsenabschnitt in y = m·x + b einsetzen.', regel: ['Geradengleichung', 'y = m·x + b: m ist die Steigung, b der Wert bei x = 0.'], neu: [2, 'Gerade durch (0|−2) mit Steigung 1,5', 'y = 1,5x − 2.', null] },
 gleichn: { erkl: 'Brüche auf denselben Nenner bringen: Hauptnenner bestimmen, jeden Bruch passend erweitern.', regel: ['Hauptnenner finden', 'Der Hauptnenner enthält jeden Faktor der Nenner so oft, wie er in einem Nenner höchstens vorkommt.'], neu: [2, 'Mache gleichnamig: 1/4 und 5/6', 'Hauptnenner 12: 3/12 und 10/12.', null] },
 erweitern: { erkl: 'Zähler und Nenner mit demselben Faktor multiplizieren.', regel: ['Erweitern', 'Zähler und Nenner mit derselben Zahl multiplizieren ändert den Wert nicht.'], neu: [1, 'Erweitere 3/(x − 2) mit 4', '12/(4x − 8).', null] },
 klammer: { erkl: 'Erst die Klammer auflösen, dann nach x umformen.', regel: ['Klammer auflösen', 'a(b + c) = ab + ac.'], neu: [1, '2(x + 3) = 14', '2x + 6 = 14 → x = 4.', null] },
 ungl: { erkl: 'Wie eine Gleichung lösen; bei Multiplikation oder Division mit einer negativen Zahl dreht sich das Zeichen.', regel: ['Negativ dreht das Zeichen', 'Teilt man eine Ungleichung durch eine negative Zahl, dreht sich das Ungleichheitszeichen um.'], neu: [2, '−3x ≤ 12', 'Durch −3 teilen, Zeichen dreht sich: x ≥ −4.', null] },
};
const STUFEN_BEARB = {kuerzen: [6, 8, 0], addieren: [0, 3, 3], defmenge: [0, 5, 4], loesen: [0, 5, 7], erweitern: [14, 0, 0], gleichn: [8, 2, 4], einsetz: [6, 7, 5], addver: [4, 6, 2], prozsatz: [10, 5, 0], zinsen: [0, 4, 6], dreisatz: [8, 3, 0], antipro: [0, 4, 5], binom: [10, 6, 0], ausklam: [0, 8, 4], klammer: [8, 5, 0], ungl: [0, 9, 6], steig: [8, 2, 0], fktgl: [4, 8, 0]}; // je Etappe: bearbeitete Aufgaben auf Stufe 1, 2, 3
E.forEach((e) => { Object.assign(e, EXTRA[e.id]); e.st = STUFEN_BEARB[e.id]; });
const fm = (t) => String(t).replace(/ ([−+=·<>≤≥]) /g, ' $1 ');
const mmss = (s) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;

/* ---------- Besprechungen (Ablage): höchstens EINE offene; neu Angekreuztes kommt in die offene hinein. Zustand in sessionStorage ---------- */
// ids = gewählte Aufgaben (Fehler-IDs), fertig = { Etappe: Datum „besprochen am“ }
const BESP_SEED = [
  { id: 'b5', am: '1.12.', ids: ['steig0', 'ausklam0', 'einsetz0', 'einsetz2'], fertig: { steig: '1.12.', ausklam: '1.12.' } },
  { id: 'b4', am: '27.11.', ids: ['binom0', 'klammer0'], fertig: { binom: '27.11.', klammer: '27.11.' } },
  { id: 'b3', am: '24.11.', ids: ['addieren0', 'addieren1'], fertig: { addieren: '24.11.' } },
  { id: 'b2', am: '12.11.', ids: ['addieren0', 'steig0', 'ungl0'], fertig: { addieren: '12.11.', steig: '12.11.', ungl: '12.11.' } },
  { id: 'b1', am: '5.11.', ids: ['ausklam0', 'ungl0'], fertig: { ausklam: '5.11.', ungl: '5.11.' } },
];
const bEtappen = (b) => [...new Set(b.ids.map((i) => E.find((e) => e.f.some((f) => f.id === i))?.id).filter(Boolean))];
const bAlleFertig = (b) => bEtappen(b).every((id) => b.fertig[id]);
const bLaden = () => { try { const x = JSON.parse(sessionStorage.getItem('wc5_b') || 'null'); if (Array.isArray(x)) return x; } catch (e) { /* neu */ } return JSON.parse(JSON.stringify(BESP_SEED)); };
const bSpeichern = (B) => sessionStorage.setItem('wc5_b', JSON.stringify(B));
const bDatumKey = (d) => { const m = d.match(/(\d+)\.(\d+)\./); return Number(m[2]) * 100 + Number(m[1]); };
