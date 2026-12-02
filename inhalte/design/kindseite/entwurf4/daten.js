/* Kind-Seite, Entwurf 2: erfundene Daten (Testkind, Mathe Klasse 8, ca. 10 Lerntage). Keine echten Namen, keine echten Lerndaten.
   Flug = Land, Etappe = Stadt (Sprache des Kindes). off = vor wie vielen Tagen gelandet (0 = heute), null = nicht gelandet.
   art: 'g' gelandet, 'w' wieder gelandet, 'a' gerade in Arbeit. ft: Tage seit bestandenem Flugtest, null = Flugtest noch offen. */
const HEUTE = '2026-12-02';
const WOCHENTAG = ['So', 'Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa'];
const WOCHE = { bordkarten: 238, richtig: 85, zuletzt: 'heute', ampel: 'gruen', vorwoche: { lerntage: 4, etappen: 9, fluege: 1 } };
const E = (t, st, off, art) => ({ t, st, off, art: art || (off === null ? 'o' : 'g') });
const FLUEGE = [
  // fertig (alle Etappen gelandet, Flugtest bestanden)
  { id: 'fkt', name: 'Lineare Funktionen', land: 'Portugal', ft: 0, e: [E('Steigung bestimmen', 'Lissabon', 3), E('Funktionsgleichung aufstellen', 'Porto', 1), E('Geraden zeichnen', 'Faro', 0)] },
  { id: 'prop', name: 'Proportionalität', land: 'Peru', ft: 1, e: [E('Dreisatz (proportional)', 'Lima', 10), E('Verhältnisgleichungen', 'Arequipa', 10), E('Antiproportionale Zuordnung', 'Cusco', 1, 'w')] },
  { id: 'proz', name: 'Prozent- und Zinsrechnung', land: 'Kenia', ft: 3, e: [E('Prozentsatz bestimmen', 'Nairobi', 4), E('Grundwert bestimmen', 'Mombasa', 3), E('Zinsen berechnen', 'Kisumu', 3)] },
  { id: 'term', name: 'Terme und Binome', land: 'Chile', ft: 4, e: [E('Gleichungen mit Klammern', 'Puerto Montt', 6), E('Binomische Formeln', 'Santiago', 4), E('Ausklammern', 'Valparaíso', 4)] },
  { id: 'lgs', name: 'Lineare Gleichungssysteme', land: 'Vietnam', ft: 7, e: [E('Einsetzungsverfahren', 'Hanoi', 8), E('Additionsverfahren', 'Hue', 7), E('Gleichsetzungsverfahren', 'Da Nang', 7)] },
  { id: 'gl', name: 'Einfache Gleichungen', land: 'Thailand', ft: 11, e: [E('Gleichungen lösen', 'Bangkok', 11), E('Ungleichungen', 'Chiang Mai', 11)] },
  // dran (angefangen, nicht fertig)
  { id: 'umst', name: 'Formeln umstellen', land: 'Bhutan', ft: null, nr: 1, e: [E('Nach x auflösen', 'Thimphu', 0), E('Formeln mit Brüchen', 'Paro', 1), E('Physikformeln umstellen', 'Punakha', null, 'a'), E('Mehrfach umstellen', 'Bumthang', null), E('Gemischte Aufgaben', 'Haa', null)] },
  { id: 'bruch', name: 'Bruchterme und Bruchgleichungen', land: 'Norwegen', ft: null, nr: 2, e: [E('Bruchterme kürzen', 'Oslo', 6), E('Bruchterme addieren', 'Bergen', 6, 'w'), E('Brüche erweitern', 'Trondheim', 3), E('Brüche gleichnamig machen', 'Stavanger', 0, 'w')] },
  // als nächstes (noch keine Etappe gelandet)
  { id: 'binom', name: 'Binomische Formeln anwenden', land: 'Marokko', ft: null, nr: 3, e: [E('Quadrat einer Summe', 'Marrakesch', null), E('Quadrat einer Differenz', 'Fès', null), E('Dritte binomische Formel', 'Rabat', null), E('Rückwärts ausklammern', 'Tanger', null), E('Gemischte Aufgaben', 'Agadir', null)] },
  { id: 'pyth', name: 'Satz des Pythagoras', land: 'Ägypten', ft: null, nr: 4, e: [E('Hypotenuse berechnen', 'Kairo', null), E('Kathete berechnen', 'Gizeh', null), E('Umkehrung', 'Luxor', null), E('Anwendungsaufgaben', 'Assuan', null), E('Pythagoras im Raum', 'Hurghada', null), E('Gemischte Aufgaben', 'Alexandria', null)] },
  { id: 'qf', name: 'Quadratische Funktionen', land: 'Griechenland', ft: null, nr: 5, e: [E('Normalparabel', 'Athen', null), E('Scheitelpunktform', 'Korinth', null), E('Nullstellen ablesen', 'Delphi', null), E('Streckung und Verschiebung', 'Sparta', null), E('Parabel aus Punkten', 'Olympia', null), E('Anwendungen', 'Rhodos', null), E('Gemischte Aufgaben', 'Kreta', null)] },
];
// Lerntag ohne Landung (Fr 27.11.): nur für die Ansicht „nach Tag“
const LERNTAG_OHNE = [5];
const SICHT = 7;
const gel = (f) => f.e.filter((x) => x.off !== null).length;
const fertig = (f) => gel(f) === f.e.length && typeof f.ft === 'number';
const status = (f) => (fertig(f) ? 'fertig' : gel(f) > 0 || f.e.some((x) => x.art === 'a') ? 'dran' : 'naechst');
function datumVon(off) { const d = new Date(HEUTE + 'T12:00:00'); d.setDate(d.getDate() - off); return d; }
const kurz = (d) => `${WOCHENTAG[d.getDay()]} ${d.getDate()}.${d.getMonth() + 1}.`;
const kurzOff = (off) => kurz(datumVon(off));
const klein = (off) => { const d = datumVon(off); return `${d.getDate()}.${d.getMonth() + 1}.`; };
const fertigAm = (f) => Math.min(f.ft, ...f.e.map((x) => x.off));

/* ---- Entwurf 3: weitere Angaben der Übersichtsseite (erfunden) ---- */
const ZIEL = { datum: '28.2.2027', kurz: '28.2.', titel: 'Klasse 8 fertig', lage: 'IM PLAN', prognose: '25.2.', abstand: '3 Tage früher', noetig: '1,8', schafft: '2,1', offen: 68 };
const ZB = { n: 5, titel: ['Bruchterme kürzen', 'Bruchterme addieren', 'Definitionsmenge bestimmen', 'Bruchgleichungen lösen', 'Einsetzungsverfahren'] };
const STAND = [
  { kl: 7, pz: 100, fl: 'alle Flüge geschafft', et: '' },
  { kl: 8, pz: 41, fl: 'noch 12 von 20 Flügen', et: 'noch 63 von 108 Etappen', haupt: true },
  { kl: 9, pz: 6, fl: 'noch 19 von 20 Flügen', et: 'noch 99 von 105 Etappen' },
];
const EINSTUFUNG = 'Gymnasium Kl. 8 · Realschule Kl. 9 · IB MYP-Jahr 3';
const ZUSATZ = 'Prozentrechnung im Alltag (1 von 3 Etappen)';
const NOTIZ = 'Prüfung am 12.12.; braucht mehr Zeit bei Brüchen.';

/* ---- Entwurf 4 ---- */
// Stand je Klasse × Schulart: % der Pflicht-Etappen dieser Klasse, die in dieser Schulart gelandet sind. Hauptschulart des Kindes: Gymnasium (Spalte 0).
const SCHULARTEN = ['Gymnasium', 'Realschule', 'IB MYP'];
const STAND_T = { 5: [100, 100, 100], 6: [100, 100, 100], 7: [100, 100, 96], 8: [41, 55, 30], 9: [6, 12, 3], 10: [0, 0, 0] };
const KL_KIND = 8;
// Flüge „kann schon“ (ohne Datum)
const KANN = [{ name: 'Grundrechenarten', land: 'Schweden' }, { name: 'Dezimalzahlen', land: 'Finnland' }];
// Woche aus den Landungen der Etappen rechnen (letzte 7 Tage)
function wocheAusDaten() {
  const et = FLUEGE.reduce((a, f) => a + f.e.filter((x) => x.off !== null && x.off < 7).length, 0);
  const fl = FLUEGE.filter((f) => fertig(f) && fertigAm(f) < 7).length;
  const tage = new Set(); FLUEGE.forEach((f) => { f.e.forEach((x) => { if (x.off !== null && x.off < 7) tage.add(x.off); }); if (typeof f.ft === 'number' && f.ft < 7) tage.add(f.ft); }); LERNTAG_OHNE.forEach((o) => tage.add(o));
  return { etappen: et, fluege: fl, lerntage: tage.size };
}
