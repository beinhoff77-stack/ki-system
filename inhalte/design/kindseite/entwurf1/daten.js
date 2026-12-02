/* Kind-Seite, Entwurf 1: erfundene Daten (Testkind, Mathe Klasse 8, ca. 10 Lerntage). Keine echten Namen, keine echten Lerndaten. */
const HEUTE = '2026-12-02'; // „heute“ im Entwurf (fest, damit die Bilder gleich bleiben)
const WOCHENTAG = ['So', 'Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa'];
const FLUEGE = {
  bruch: 'Bruchterme und Bruchgleichungen', lgs: 'Lineare Gleichungssysteme', prop: 'Proportionalität',
  proz: 'Prozent- und Zinsrechnung', term: 'Terme und Binome', fkt: 'Lineare Funktionen',
};
/* Gerade dran, Diese Woche (kompakt, wie die zwei Streifen) */
const DRAN = { titel: 'Formeln umstellen', n: 5, g: 0, thema: 'Gleichungen' };
const WOCHE = { lerntage: 5, bordkarten: 205, richtig: 85, zuletzt: 'heute', ampel: 'gruen' };
/* Als nächstes: die nächsten 3 Flüge des Fahrplans; e = Etappen (Unterthemen), ok = schon gelandet */
const NAECHSTE = [
  { nr: 2, titel: 'Binomische Formeln anwenden', e: [['Quadrat einer Summe', 1], ['Quadrat einer Differenz', 1], ['Dritte binomische Formel', 0], ['Rückwärts ausklammern', 0], ['Gemischte Aufgaben', 0]] },
  { nr: 3, titel: 'Satz des Pythagoras', e: [['Hypotenuse berechnen', 0], ['Kathete berechnen', 0], ['Umkehrung', 0], ['Anwendungsaufgaben', 0], ['Pythagoras im Raum', 0], ['Gemischte Aufgaben', 0]] },
  { nr: 4, titel: 'Quadratische Funktionen', e: [['Normalparabel', 1], ['Scheitelpunktform', 1], ['Nullstellen ablesen', 1], ['Streckung und Verschiebung', 0], ['Parabel aus Punkten', 0], ['Anwendungen', 0], ['Gemischte Aufgaben', 0]] },
];
/* Geschafft je Tag: d = Datum, L = Landungen je Flug. art: 'g' gelandet, 'w' wieder gelandet. t = Flugtest bestanden.
   Tage ohne Eintrag = kein Lerntag; lt = true: Lerntag ohne Landung. */
const TAGE = [
  { off: 0, fl: [{ f: 'bruch', e: [['Brüche erweitern', 'g'], ['Brüche gleichnamig machen', 'w']] }, { f: 'prop', e: [['Dreisatz (proportional)', 'g'], ['Antiproportionale Zuordnung', 'g']] }] },
  { off: 1, fl: [{ f: 'lgs', e: [['Einsetzungsverfahren', 'g'], ['Additionsverfahren', 'g']] }] },
  { off: 2, fl: [] },
  { off: 3, fl: [{ f: 'fkt', t: true, e: [['Steigung bestimmen', 'g'], ['Funktionsgleichung aufstellen', 'g'], ['Geraden zeichnen', 'g']] }] },
  { off: 4, fl: [{ f: 'term', e: [['Binomische Formeln', 'g'], ['Ausklammern', 'g']] }, { f: 'proz', e: [['Prozentsatz bestimmen', 'g']] }] },
  { off: 5, fl: [], lt: true },
  { off: 6, fl: [{ f: 'bruch', e: [['Bruchterme kürzen', 'g'], ['Bruchterme addieren', 'w']] }] },
  // ältere (nur nach „Ältere anzeigen“)
  { off: 7, fl: [{ f: 'lgs', e: [['Gleichsetzungsverfahren', 'g'], ['Gleichungssysteme aufstellen', 'g']] }, { f: 'term', e: [['Gleichungen mit Klammern', 'g']] }] },
  { off: 8, fl: [{ f: 'proz', e: [['Zinsen berechnen', 'g'], ['Grundwert bestimmen', 'g']] }] },
  { off: 9, fl: [] },
  { off: 10, fl: [{ f: 'prop', e: [['Verhältnisgleichungen', 'g'], ['Maßstab', 'g']] }] },
  { off: 11, fl: [{ f: 'term', t: true, e: [['Einfache Ungleichungen', 'g']] }] },
  { off: 12, fl: [] },
  { off: 13, fl: [] },
];
const SICHT = 7; // letzte 7 Tage sichtbar, älter nur zum Aufklappen
function datumVon(off) { const d = new Date(HEUTE + 'T12:00:00'); d.setDate(d.getDate() - off); return d; }
const kurz = (d) => `${WOCHENTAG[d.getDay()]} ${d.getDate()}.${d.getMonth() + 1}.`;
