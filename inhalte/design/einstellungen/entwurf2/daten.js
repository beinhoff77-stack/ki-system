/* Entwurf Einstellungen: alle Namen und Verlaufseinträge erfunden. Werte und Standardwerte = heutige Serverregeln laut Auftrag.
   Bereiche (min/max/step) sind VORSCHLÄGE, außer „ab 2 Fehlern (1–10)“ und „über 10 Lerntage (3–60)“ (laut Auftrag). */
const HEUTE = '2.12.2026';
const KINDER = [{ id: 'k1', name: 'Kind 1', info: 'Kl. 6' }, { id: 'k2', name: 'Kind 2', info: 'Kl. 5' }, { id: 'tk', name: 'Testkind', info: 'Kl. 8' }];
const Z = (id, label, std, min, max, einheit, hilfe, extra) => Object.assign({ id, label, typ: 'zahl', std, min, max, step: 1, einheit: einheit || '', hilfe: hilfe || '' }, extra || {});
const J = (id, label, std, hilfe) => ({ id, label, typ: 'schalter', std, hilfe: hilfe || '' });
const D = (id, label, std, hilfe) => ({ id, label, typ: 'datum', std, hilfe: hilfe || '' });
const ST = (id, label, std) => Z(id, label, std, 0, 500, '', '', { step: 5, stern: true });

const GRUPPEN = [
  { id: 'besprechen', titel: 'Besprechen', wer: 'je Kind', zuletzt: '27.11.2026',
    info: 'Ab wann eine Etappe in „Was wackelt“ unter „Zu besprechen“ steht und was dafür als Fehler zählt. Gilt nur für das gewählte Kind.',
    felder: [
      Z('ab', 'Etappe „zu besprechen“ ab … Fehlern', 2, 1, 10, 'Fehler'),
      Z('tage', 'Gezählt über die letzten … Lerntage', 10, 3, 60, 'Lerntage'),
      J('knobel', 'Knobel-Aufgaben zählen mit', false),
      J('berichtigt', 'Im 2. Versuch selbst berichtigte Fehler zählen mit', false),
      J('zahlendreher', 'Zahlendreher zählen mit', false),
      J('ftdoppelt', 'Fehler im Flugtest zählen doppelt', true),
      J('expedition', 'Expeditionen zählen mit', false),
      J('zweitage', 'Dieselbe Aufgabe an zwei Tagen falsch bringt die Etappe nach oben', true)] },
  { id: 'wiederholung', titel: 'Wiederholung', wer: 'alle Kinder', zuletzt: '20.11.2026',
    info: 'Wie viele Wiederholungen die tägliche Runde enthält und wie oft beim Üben Mischaufgaben eingestreut werden.',
    felder: [
      Z('rmax', 'Tägliche Runde: höchstens', 12, 4, 30, 'Aufgaben'),
      Z('rmax6', 'Bis Klasse 6: höchstens', 10, 3, 30, 'Aufgaben', '', { grenze: (g) => [3, Math.min(30, g('rmax'))] }),
      Z('rmin', 'Mindestens', 6, 0, 12, 'Aufgaben', '', { grenze: (g) => [0, Math.min(12, g('rmax6'))] }),
      Z('mix', 'Beim Üben jede … Bordkarte eine Mischaufgabe', 4, 2, 10, '. Karte'),
      Z('mix6', 'Bis Klasse 6 jede … Bordkarte', 6, 2, 10, '. Karte'),
      Z('mixab', 'Mischaufgaben erst ab … gelandeten Etappen im Flug', 3, 0, 10, 'Etappen')] },
  { id: 'tests', titel: 'Tests', wer: 'alle Kinder', zuletzt: null,
    info: 'Nachtest, Bestehensgrenzen und was eine richtige Flugtest-Aufgabe bewirkt.',
    felder: [
      J('nachtest', 'Nachtest', false, 'Wenn an: nach 10, 25 und 60 Lerntagen (fest).'),
      Z('best', 'Flugtest bestanden ab', 80, 50, 100, '%', '', { step: 5 }),
      Z('rueck', 'Rückreise, wenn Flugtest unter', 60, 10, 95, '%', '', { step: 5, grenze: (g) => [10, Math.min(95, g('best') - 5)] }),
      J('stufe', 'Richtige Flugtest-Aufgabe bringt die Wiederholungsstufe voran', true)] },
  { id: 'sterne', titel: 'Sterne', wer: 'alle Kinder', zuletzt: '14.11.2026',
    info: 'Wie viele Sterne es wofür gibt. Als Tabelle: links die Aktion, rechts die Sterne.',
    felder: [
      { gruppe: 'Üben und Wiederholen' }, ST('s_ueb', 'Übung richtig', 10), ST('s_hilfe', 'Übung mit Hilfe / im 2. Versuch richtig', 5), ST('s_wdh', 'Wiederholung richtig', 10),
      { gruppe: 'Tests und Knobeln' }, ST('s_test', 'Testaufgabe richtig', 20), ST('s_knobel', 'Knobel-Aufgabe richtig', 30),
      { gruppe: 'Landung einer Etappe' }, ST('s_l0', 'ohne Fehler', 80), ST('s_l1', 'mit wenig Fehlern', 40), ST('s_l2', 'sonst', 10),
      { gruppe: 'Ablegen und Abschließen' }, ST('s_etappe', 'Etappe abgelegt', 30), ST('s_flug', 'Flug abgelegt', 100), ST('s_ort', 'Ort geschafft', 100),
      { gruppe: 'Expedition' }, ST('s_exp', 'Expedition geschafft', 150), ST('s_exp0', 'Expedition fehlerfrei', 200)] },
  { id: 'advent', titel: 'Advent', wer: 'alle Kinder', zuletzt: '1.12.2026',
    info: 'Adventskalender mit Türchen.',
    felder: [
      J('a_an', 'Kalender an', true),
      Z('a_je', 'Höchstens … Türchen je Tag', 2, 1, 5, 'Türchen'),
      D('a_start', 'Start', '2026-12-01'), D('a_nach', 'Nachholen bis', '2027-01-06'), D('a_sicht', 'Sichtbar bis', '2027-01-06'),
      J('a_tausch', 'Tauschkarte', false)] }
];

const INNEN = [
  ['Sperre 3 Lerntage', 'Eine gerade beantwortete Aufgabe kommt 3 Lerntage lang nicht wieder, sonst würde das Kind Antworten aus dem Kopf von gestern wiederholen statt zu rechnen.'],
  ['Stau-Takt jede 3.', 'Staut sich Wiederholungsstoff, kommt jede 3. Aufgabe aus dem Stau, damit er abgebaut wird, ohne das neue Lernen zu verdrängen.'],
  ['Erlass von Wiederholungen', 'Nach sauberer oder direkter Landung entfallen Wiederholungen: Wer es sofort kann, muss es nicht extra festigen.'],
  ['Fehler-Bordkarten mit 2 Lerntagen Pause', 'Fehler-Karten werden bevorzugt wiederholt, aber erst nach 2 Lerntagen Pause, damit das Gelernte wirklich abgerufen werden muss.']
];

// Erfundener Verlauf je Gruppe (neueste zuerst)
const VERLAUF = {
  besprechen: [['27.11.2026', 'Kind 2', 'ab … Fehlern', '2 → 3'], ['27.11.2026', 'Kind 2', 'Lerntage', '10 → 15'], ['12.11.2026', 'Testkind', 'Zahlendreher zählen mit', 'nein → ja']],
  wiederholung: [['20.11.2026', 'alle', 'Tägliche Runde: höchstens', '10 → 12']],
  tests: [],
  sterne: [['14.11.2026', 'alle', 'Flug abgelegt', '80 → 100'], ['14.11.2026', 'alle', 'Ort geschafft', '80 → 100']],
  advent: [['1.12.2026', 'alle', 'Start', '28.11. → 1.12.']]
};

// Gespeicherte Werte je Kind (Abweichungen vom Standard, erfunden)
const SEED_KIND = { k1: {}, k2: { ab: 3, tage: 15 }, tk: { zahlendreher: true } };
