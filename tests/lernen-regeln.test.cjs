// RU-App (0.95.0): Regel-Universum – Daten und Seiten ohne Browser (lernen-regeln.js, daten/regeln-universum.json, tools/regeln_bauen.cjs).
// Vorgabe inhalte/design/gesetzbuch/umsetzung7.md, Texte inhalte/mathe-profi/regeln-uebersicht/texte8/ (README: was der Bau übernehmen muss).
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname, '..');
const { bauen, ZIEL } = require(path.join(root, 'tools', 'regeln_bauen.cjs'));
const D = JSON.parse(fs.readFileSync(ZIEL, 'utf8'));
const L = new Function(fs.readFileSync(path.join(root, 'lernen-regeln.js'), 'utf8') + '\nreturn { ruIndex, ruSichten, ruEbene, ruKontext, ruFundstelle, ruVorsatz, RU_ARTEN };')();
const I = L.ruIndex(D);
const T8 = (f) => JSON.parse(fs.readFileSync(path.join(root, 'inhalte/mathe-profi/regeln-uebersicht/texte8', f), 'utf8'));
const leer = (s) => typeof s !== 'string' || !s.replace(/<[^>]+>/g, '').trim();

test('Abgelegte Datei passt zum Bau aus den Quellen (tools/regeln_bauen.cjs)', () => {
  assert.equal(fs.readFileSync(ZIEL, 'utf8'), bauen().text, 'node tools/regeln_bauen.cjs ausführen');
});

test('Daten vollständig: 14 Regeln, 4 Schichten, 7 Gebiete, 28 Ideen, 8 Arbeitsweisen; jede Regel mit Merksatz, Kurzbeschreibung, Beispiel', () => {
  assert.equal(D.regeln.length, 14); assert.equal(D.etagen.length, 4); assert.equal(D.planeten.length, 7); assert.equal(I.IDEEN.length, 28); assert.equal(D.arbeitsweisen.length, 8);
  assert.deepEqual([1, 2, 3, 4].map((n) => D.regeln.filter((r) => r.etage === n).length).reduce((a, b) => a + b), 14);
  for (const r of D.regeln) {
    assert.ok(!leer(r.satz), r.id + ' Merksatz'); assert.ok(!leer(I.KURZ[r.id]), r.id + ' Kurzbeschreibung'); assert.ok(!leer(r.name), r.id + ' Name');
    assert.ok(I.felder(r.id).length >= 1 || I.LEITER[r.id].stufen.some((s) => s.text), r.id + ' Beispiel');
    assert.ok(I.LEITER[r.id].stufen.some((s) => s.text), r.id + ' Klassenleiter');
    assert.ok(!leer(r.fehler) && !leer(r.warum) && !leer(r.voraus), r.id + ' Fehler/Warum/Wann');
    assert.ok(D.lehrer[r.id] && D.lehrer[r.id].kennung, r.id + ' Lehrer-Blatt');
  }
  for (const i of I.IDEEN) { assert.ok(!leer(i.satz) && !leer(i.kurz) && !leer(I.KURZ[i.id]), i.id); assert.ok(I.felder(i.id).length >= 1, i.id + ' Zeichnung'); assert.ok(i.gesetze.every((g) => I.GESETZ[g]), i.id + ' Gesetze'); }
  for (const a of D.arbeitsweisen) for (const f of ['name', 'satz', 'kurz', 'erklaerung']) assert.ok(!leer(a[f]), a.name + ' ' + f);
  for (const a of D.arbeitsweisen) assert.ok(!leer(a.beispiel.text) && a.beispiel.klasse, a.name + ' Beispiel');
  assert.equal(D.gesetze.filter((g) => g.beispiel).length, 30, '30 ausgearbeitete Einzelregeln');
});

test('Texte der achten Runde übernommen: Regel 10 kürzere Fassung, Regel 6 und 7 als Merksatz = Kurzfassung, 23 berichtigte Kurzbeschreibungen, 25 Lücken', () => {
  assert.equal(I.REGEL.R10.satz, 'Plus/Minus: erst gleiche Nenner. Mal: oben mal oben, unten mal unten. Geteilt: mal Kehrwert.');
  assert.equal(I.REGEL.R6.satz, 'Ein Faktor vor einer Summe multipliziert jeden Summanden.'); assert.equal(I.REGEL.R7.satz, 'Beim Auflösen einer Minusklammer wechselt jeder Summand sein Vorzeichen.');
  const kb = T8('kurzbeschreibungen.json').eintraege;
  assert.equal(kb.filter((e) => e.befund === 'berichtigt').length, 23);
  for (const e of kb) assert.equal(I.KURZ[e.entwurf_schluessel], e.endfassung, e.entwurf_schluessel);
  let n = 0;
  for (const m of T8('merksaetze.json').regeln) for (const l of m.luecken) { const t = l.text.slice(1, 40); assert.ok(I.REGEL[m.entwurf_schluessel][l.wo].includes(t), `${m.entwurf_schluessel} ${l.wo}`); n++; }
  assert.equal(n, 25);
  const er = T8('einzelregeln.json'); for (const e of [...er.klasse5, ...er.klasse8]) { const g = I.GESETZ[e.id]; assert.equal(g.beispiel, e.beispiel.text); assert.ok((g.voraus + ' ' + g.fehler).includes(e.grenze.text.slice(1, 40)), e.id); }
  // Lehrer-Blatt: Lehrplan für alle 14, Beispielaufgaben für Regel 10 und 14 aus beispielaufgaben.json, „nicht geprüft“ bleibt stehen
  for (const r of D.regeln) { const lp = D.lehrer[r.id].lehrplan; assert.ok(lp && lp.nicht_geprueft.length, r.id + ' Lehrplan'); }
  assert.equal(D.lehrer.R10.aufgaben.length, 3); assert.equal(D.lehrer.R14.aufgaben.length, 3);
  assert.equal(D.lehrer.R9.zuordnung.befund, 'passt nicht'); assert.ok(!D.lehrer.R9.aufgaben.some((a) => /BG-05/.test(a.kopf)), 'BG-05 gehört zu Regel 13, nicht zu Regel 9');
  assert.ok(D.lehrer.R13.aufgaben.length === 3 && D.lehrer.R9.aufgaben.length === 3 && D.lehrer.R11.aufgaben.length === 3);
  assert.equal(D.lehrer.R6.aufgaben.length, 3);
});

// Seit den Tafeln zum Nachschlagen stehen Tafel-Treffer vorn (eigener Test unten); diese Tests prüfen die Reihenfolge der Regel-Treffer dahinter.
const sucheRegeln = (q) => I.suche(q).filter((t) => !t.tafel);
test('Suche findet erwartete Treffer', () => {
  const erster = (q) => sucheRegeln(q)[0];
  assert.equal(erster('Kegelmantel').ziel.startsWith('regel-'), true); assert.match(erster('Kegelmantel').name + erster('Kegelmantel').satz, /Kegel/);
  assert.ok(I.suche('Klammer').slice(0, 5).some((t) => ['R6', 'R7'].includes(t.id)), 'Klammer → Regel 6 oder 7');
  assert.ok(I.suche('Probe').slice(0, 3).some((t) => t.art === 'Arbeitsweise' && t.name === 'Probe'), 'Probe → Arbeitsweise');
  assert.ok(I.suche('Kehrwert').slice(0, 5).some((t) => t.id === 'R10'), 'Kehrwert → Regel 10');
  assert.ok(I.suche('Prozent').length > 0); assert.ok(I.suche('Dreisatz').slice(0, 3).some((t) => t.id === 'R11'));
  assert.deepEqual(I.suche(''), []); assert.deepEqual(I.suche('xqzv'), []);
});

test('Alle Seiten bauen ohne leere Texte, ohne „undefined“/„NaN“, mit Brotkrumen ab „Universum“ und den Stufen in der Reihenfolge der Vorgabe', () => {
  const zustand = { klasse: 5, frage: 'Kegel' };
  const S = L.ruSichten(I, (h) => '#/regeln/1-' + h, zustand, 'kind');
  const adressen = ['universum', 'sonne', 'weisen', 'klassen', ...[5, 6, 7, 8, 9, 10].map((k) => 'klassen-' + k), 'suche',
    ...D.regeln.map((r) => r.id.toLowerCase()), ...I.IDEEN.map((i) => I.adr.idee(i.id)), ...D.arbeitsweisen.map((_, n) => 'weise-' + (n + 1)),
    ...D.planeten.map((p) => 'gebiet-' + p.kuerzel), ...D.gesetze.map((g) => I.adr.gesetz(g.id)), ...D.regeln.map((r) => I.adr.lehrer(r.id)), 'liste'];
  for (const h of adressen) {
    const html = S.seite(h);
    assert.doesNotMatch(html, /undefined|NaN|\[object/, h);
    assert.doesNotMatch(html, /<p class="ru-(kurz|merksatz|fliess|z-satz)"><\/p>/, h + ': leerer Text');
    if (!h.startsWith('lehrer') && h !== 'liste' && h !== 'universum') assert.match(html, /‹ Universum/, h + ': Brotkrume');
  }
  assert.equal(adressen.length, 4 + 6 + 1 + 14 + 28 + 8 + 7 + 152 + 14 + 1);
  const r6 = S.seite('r6');
  const pos = ['ru-kurz', 'Merksatz', 'Beispiel', 'data-stufe="klassen"', 'data-stufe="genau"', 'data-stufe="fehler"', 'data-stufe="aufbau"'].map((x) => r6.indexOf(x));
  assert.deepEqual([...pos].sort((a, b) => a - b), pos); assert.ok(pos.every((p) => p > 0));
  assert.doesNotMatch(r6, /<details[^>]* open/, 'Stufen 4–7 zu');
  // Liste der 14 Regeln: kein Bild, kein Beispiel; Merksatz in der Zeile (Regel 10 eine Zeile)
  const sonne = S.seite('sonne'); assert.equal((sonne.match(/class="ru-zeile ru-mit-satz"/g) || []).length, 14); assert.doesNotMatch(sonne, /ru-z-teil/);
  assert.match(sonne, /Plus\/Minus: erst gleiche Nenner\. Mal: oben mal oben, unten mal unten\. Geteilt: mal Kehrwert\./);
  // Lehrer-Blatt: fünf Abschnitte, vier Knöpfe „Ändern lassen“ in den Abschnittsköpfen, nichts zugeklappt, „Nicht geprüft“ offen
  const bl = L.ruSichten(I, (h) => '#/regeln/kind-' + h, zustand, 'ansicht').seite('lehrer-r6'); assert.equal((bl.match(/class="ru-l-abschnitt"/g) || []).length, 5);
  assert.equal((bl.match(/<h2>[^<]*<\/h2><button class="ru-ae"/g) || []).length, 4);
  assert.doesNotMatch(bl, /<details/); assert.match(bl, /Nicht geprüft:/); assert.match(bl, /Stand folgt/);
  // Ohne Lernstand: keine Platzhalter, die einen Stand vortäuschen
  for (const h of ['universum', 'sonne', 'r6', 'idee-fur-2']) assert.doesNotMatch(S.seite(h), /sitzt|geschafft|in Arbeit|Fortschritt/i, h);
  // Suche zeigt Treffer der Frage
  assert.match(S.seite('suche'), /Treffer für „Kegel“/);
});

test('Adressen und Ebenen; Rückmeldung nennt Regel, Name, Kennung und Abschnitt am Anfang des Textes', () => {
  assert.deepEqual(L.ruKontext('1'), { art: 'kind', kindId: 1, h: 'universum', praefix: '1-' });
  assert.deepEqual(L.ruKontext('12-idee-geo-1'), { art: 'kind', kindId: 12, h: 'idee-geo-1', praefix: '12-' });
  assert.equal(L.ruKontext('3-lehrer-r6').h, 'universum', 'Kind sieht kein Lehrer-Blatt');
  assert.deepEqual(L.ruKontext(null), { art: 'lehrer', h: 'liste', praefix: 'kind-' });
  assert.deepEqual(L.ruKontext('lehrer-r6'), { art: 'lehrer', h: 'lehrer-r6', praefix: 'kind-' });
  assert.equal(L.ruKontext('kind-r6').art, 'ansicht');
  assert.deepEqual(['universum', 'sonne', 'gebiet-geo', 'weisen', 'klassen-7', 'suche', 'r6', 'idee-geo-1', 'weise-3', 'lehrer-r6', 'regel-f17'].map(L.ruEbene), [0, 1, 1, 1, 1, 1, 2, 2, 2, 2, 3]);
  assert.equal(L.ruVorsatz(L.ruFundstelle('Rechenregel', 'R6 (rr.ausmultiplizieren)', 'Ausmultiplizieren und Ausklammern', 'Abschnitt Karte'))('Fehler'),
    'Regel-Universum · Rechenregel R6 (rr.ausmultiplizieren) · Ausmultiplizieren und Ausklammern · Feld Abschnitt Karte · Fehler: ');
  // Arten passen zur Prüfbedingung der Tabelle schule.rueckmeldung (Migration 20261114_w150_lern_zugaenge_plan.sql)
  const erlaubt = fs.readFileSync(path.join(root, 'supabase/migrations/20261114_w150_lern_zugaenge_plan.sql'), 'utf8').match(/art text not null check \(art in \(([^)]*)\)\)/)[1];
  for (const a of L.RU_ARTEN) assert.ok(erlaubt.includes(`'${a[2]}'`), a[2]);
  assert.match(fs.readFileSync(path.join(root, 'supabase/migrations/20261117_w150_e3_auftraege_bezug.sql'), 'utf8'), /'plan', 'allgemein'\) then raise exception 'Unbekannter Bezug'/);
});

// ---------- Gegenprüfung (Werkstatt 1078/1079): geprüft wird, was die App anzeigt (daten/regeln-universum.json) ----------
const alleLeiterTexte = () => Object.entries(D.leitern).flatMap(([k, l]) => l.stufen.filter((s) => s.text).map((s) => ({ k, klasse: s.klasse, text: s.text })));
const text = (k, kl) => D.leitern[k].stufen.find((s) => s.klasse === kl && s.text).text;

test('Grenztexte stehen im aufgeschlagenen Text der Regel (Genau gesagt, Wann sie gilt, Typische Fehler)', () => {
  assert.match(D.regeln.find((r) => r.id === 'R4').voraus, /Beim Bruch fasst der Strich Zähler und Nenner jeweils zusammen\. Unter der Wurzel und zwischen Betragsstrichen gehört jeweils der ganze eingeschlossene Ausdruck zusammen/);
  assert.match(I.REGEL.R4.voraus, /2 hoch \(3²\) = 2 hoch 9 = 512|2 hoch \(3²\) = 2⁹ = 512/);
  assert.match(I.REGEL.R6.voraus, /5 \+ \(x − 2\) = 5 \+ x − 2/); assert.match(I.REGEL.R6.voraus, /3 · \(2 · 5\) = 3 · 10 = 30/);
  assert.match(I.REGEL.R10.voraus, /Gemischte Zahlen zuerst in einen Bruch/); assert.match(I.REGEL.R10.fehler, /Kehrwert|kehren/);
  assert.match(I.REGEL.R11.voraus, /umgekehrt\w* Proportionalität/);
  assert.doesNotMatch(Object.values(I.REGEL.R11).filter((v) => typeof v === 'string').join(' '), /nur bei direkter Proportionalität/i, 'R11: alter Bestandstext muss weg');
  assert.match(I.REGEL.R12.voraus, /Runden lässt sich nicht eindeutig rückgängig machen/); assert.match(I.REGEL.R12.voraus, /\|x\| = 3 hat die Lösungen x = −3 und x = 3/);
  assert.doesNotMatch(I.REGEL.R12.voraus, /Betrag lassen sich nicht umkehren/);
  assert.match(I.REGEL.R14.fehler, /nicht durch x teilen|durch x teilen/);
  // jeder Grenztext aus texte8 steht im Feld, das die Seite zeigt: genau → „Genau gesagt“, voraus → „Wann sie gilt“, fehler → Stufe „Typische Fehler“
  for (const m of T8('merksaetze.json').regeln) for (const l of m.luecken) assert.ok(I.REGEL[m.entwurf_schluessel][l.wo].includes(l.text.slice(1)), m.entwurf_schluessel + ' ' + l.wo);
  const S = L.ruSichten(I, (h) => '#/regeln/1-' + h, { klasse: 5, frage: '' }, 'kind');
  for (const [id, stuecke] of [['r4', ['Betragsstrichen', 'Potenzen übereinander|Hochzahlen übereinander']], ['r6', ['Plus davor']], ['r10', ['Gemischte Zahlen']], ['r11', ['umgekehrter Proportionalität']], ['r14', ['[Dd]urch x teilen']]]) {
    const html = S.seite(id).replace(/&#124;/g, '|'); for (const st of stuecke) assert.match(html, new RegExp(st), id + ': ' + st);
  }
});

test('Klassenbeispiele kommen aus einer Quelle (Leiter-Datei); regeln[].klassen ist nicht mehr in den App-Daten', () => {
  for (const r of D.regeln) assert.ok(!('klassen' in r), r.id + ' hat noch regeln[].klassen');
  const ld = JSON.parse(fs.readFileSync(path.join(root, 'inhalte/mathe-profi/regeln-uebersicht/klassenleiter.json'), 'utf8')).leitern;
  const nachKennung = Object.fromEntries(Object.values(D.leitern).map((l) => [l.kennung, l]));
  for (const q of ld) { const l = nachKennung[q.kennung]; assert.ok(l, q.kennung); assert.deepEqual(l.stufen.map((s) => s.text || null), q.stufen.map((s) => (s.kommt_vor ? s.text : null)), q.kennung); }
  assert.equal(text('R7', 8), '7 − (2x − 6) = 7 − 2x + 6 = 13 − 2x');
});

test('Berichtigte Klassenbeispiele: Oberflächen eindeutig, Hochzahlen und Brüche mit Klammern, Nenner-Nullstellen gekennzeichnet', () => {
  assert.equal(text('I-fur-4', 5), 'Quader 5 · 4 · 3 cm: 2 · 20 + 2 · 15 + 2 · 12 = 94 cm²');
  assert.equal(2 * 20 + 2 * 15 + 2 * 12, 2 * (5 * 4 + 5 * 3 + 4 * 3)); assert.equal(2 * 6 + 18 + 24 + 30, 84); assert.equal(36 + 4 * (6 * 5 / 2), 96);
  assert.match(text('I-fur-4', 8), /^Gerades Prisma \(Dreiecksseiten 3, 4, 5 cm, Höhe 6 cm\): 2 · 6 \+ 18 \+ 24 \+ 30 = 84 cm²$/);
  assert.match(text('I-fur-4', 10), /36 \+ 60 = 96 cm²/);
  assert.equal(text('R8', 10), '2ˣ · 2³ = 2⁽ˣ⁺³⁾');
  assert.equal(text('R10', 8), '1/x + 1/(2x) = 2/(2x) + 1/(2x) = 3/(2x), für x ≠ 0');
  assert.match(text('R14', 8), /ist null für x = 0 oder x = 4: beide Werte sind ausgeschlossen/);
  assert.equal(text('R6', 8), 'x · (3/x + ½) = x · (3/x) + x · ½, für x ≠ 0');
  for (const { k, klasse, text: t } of alleLeiterTexte()) { assert.doesNotMatch(t, /\d\/\d?[a-z]\d?x|\/\d+x[ ,]|hoch x \+ 3/, `${k} Klasse ${klasse}: mehrdeutige Schreibweise ${t}`); }
  // markierte Stellen liegen im Text
  for (const [k, l] of Object.entries(D.leitern)) for (const s of l.stufen) if (s.text) for (const [a, b] of s.pos) assert.ok(a >= 0 && b <= s.text.length && b > a, `${k} ${s.klasse}`);
});

test('Nur Endfassungen der Kurzbeschreibungen werden angezeigt (nie die alte Designer-Fassung)', () => {
  const alt = JSON.parse(fs.readFileSync(path.join(root, 'inhalte/design/gesetzbuch/entwurf7/teile/kurz.json'), 'utf8')).texte;
  const kb = T8('kurzbeschreibungen.json').eintraege;
  for (const e of kb) { assert.equal(D.kurz[e.entwurf_schluessel], e.endfassung, e.entwurf_schluessel); assert.ok(e.endfassung.length <= 110, e.entwurf_schluessel + ' Länge');
    if (e.befund === 'berichtigt') assert.notEqual(D.kurz[e.entwurf_schluessel], alt[e.entwurf_schluessel].text, e.entwurf_schluessel + ' zeigt noch die alte Fassung'); }
  assert.equal(Object.keys(D.kurz).length, 42);
  const S = L.ruSichten(I, (h) => '#/regeln/1-' + h, { klasse: 5, frage: '' }, 'kind');
  for (const id of ['r3', 'r5', 'r8', 'r9', 'r10', 'r11']) assert.ok(S.seite(id).includes(D.kurz[id.toUpperCase()].replace(/&/g, '&amp;')), id);
  assert.match(D.kurz['I-algebra-2'], /Quadratwurzel über den reellen Zahlen/);
  assert.match(D.kurz['I-geo-5'], /^Mit Pythagoras berechnet man/); assert.match(D.kurz['I-daten-3'], /gleich wahrscheinlich/);
});

test('Lehrplan-Bezug ist als redaktionelle Einordnung gekennzeichnet; Arbeitsweisen und Einzelregeln berichtigt', () => {
  for (const r of D.regeln) { const lp = D.lehrer[r.id].lehrplan; assert.match(lp.befund, /Redaktionelle Einordnung/); assert.match(lp.befund, /nicht hinterlegt/); assert.doesNotMatch(lp.befund, /gegen den Lehrplan geprüft(?!“)/); }
  const S = L.ruSichten(I, (h) => '#/regeln/1-' + h, { klasse: 5, frage: '' }, 'lehrer');
  assert.match(S.seite('lehrer-r6'), /Redaktionelle Einordnung/);
  const w = D.arbeitsweisen.find((a) => a.name === 'Begründen'); assert.match(w.kurz, /allgemeine Behauptung widerlegt ein Gegenbeispiel/);
  assert.match(D.arbeitsweisen.find((a) => a.name === 'Einheiten').beispiel.text, /im Durchschnitt/);
  assert.match(I.GESETZ.V1.fehler, /Faktor 10/); assert.match(I.GESETZ.V1.fehler, /Zeit wird nicht dezimal umgerechnet/);
  assert.match(I.GESETZ.Z6.fehler, /positive natürliche Zahlen/); assert.match(I.GESETZ.V7.satz, /Klasse 5/); assert.match(I.GESETZ.D9.satz, /n − 1/);
});

// ---------- Zweite Gegenprüfung (Werkstatt 1090): wieder an den angezeigten Daten ----------
test('1090: Kurzkarten, Ideen-Texte und Einzelregeln zeigen die berichtigten Fassungen', () => {
  assert.equal(D.kurz.R6, 'Ein Faktor vor einer Summe multipliziert jeden Summanden.');
  assert.equal(D.kurz.R7, 'Beim Auflösen einer Minusklammer wechselt jeder Summand sein Vorzeichen.');
  assert.match(D.kurz.R3, /ungleich null/); assert.match(D.kurz.R8, /positiver ganzzahliger Hochzahl/);
  assert.match(D.kurz['I-funktionen-2'], /gleichen x-Schritten/); assert.match(D.kurz['I-fur-2'], /Grenzwert folgt exakt A = πr²/);
  assert.match(I.REGEL.R7.genau, /−\(a \+ \(b − c\)\) = −a − \(b − c\)/);
  assert.match(I.REGEL.R11.fehler, /Produkt beider Größen konstant/); assert.match(I.REGEL.R11.voraus, /Bei gleicher Leistung jeder Person/);
  assert.match(I.REGEL.R9.fehler, /= 3 für x ≠ −2/); assert.match(I.REGEL.R9.genau, /gemeinsamen Teiler/);
  const ide = (id) => D.planeten.flatMap((p) => p.ideen).find((i) => i.id === id);
  assert.match(ide('I-algebra-4').warum, /jeden Faktor einzeln gleich null/); assert.doesNotMatch(ide('I-algebra-4').warum, /Jeder Faktor liefert eine Lösung/);
  assert.match(ide('I-funktionen-1').warum, /y = x als auch y = x² passen zu \(0 \| 0\) und \(1 \| 1\)/);
  assert.match(ide('I-funktionen-2').genau, /A > 0.*q > 1.*0 < q < 1.*q = 1/); assert.match(ide('I-funktionen-3').genau, /a ≠ 0 und x ≠ 0/);
  assert.match(ide('I-geo-5').genau, /zwei Seiten oder eine Seite und ein spitzer Winkel/); assert.match(ide('I-geo-2').warum, /zwei Winkelhalbierende/);
  assert.match(I.GESETZ.G8.satz, /zwei Winkelhalbierende/);
  assert.match(ide('I-daten-2').genau, /keine Auswahlverzerrung/); assert.match(ide('I-daten-3').satz, /^Bei gleich wahrscheinlichen Ergebnissen: günstige durch mögliche\.$/);
  assert.match(ide('I-fur-3').satz, /Pyramide und Kegel/); assert.match(ide('I-fur-4').genau, /Kugel nicht/);
  assert.equal(I.GESETZ.A4.satz.split('<br>').length, 3); assert.doesNotMatch(I.GESETZ.A4.satz, / · /);
  assert.match(I.GESETZ.E4.satz, /beschränktes Vieleck/); assert.match(I.GESETZ.E5.satz, /höchstens eine halbe Rundungseinheit/);
  assert.match(ide('I-zahlen-5').satz, /√\(x²\) = \|x\|/); assert.match(I.GESETZ.V8.satz, /Grundwert 0/);
  assert.match(I.GESETZ.V1.satz, /1 kg = 1 000 g/); assert.match(I.GESETZ.V1.satz, /1 h = 60 min/); assert.match(I.GESETZ.V1.satz, /1 d = 24 h/);
  assert.match(I.GESETZ.D9.satz, /Nenner n/); assert.match(I.GESETZ.D9.satz, /n > 1/);
  assert.match(I.GESETZ.Z23.satz, /positive ganze Zahl n/); assert.match(I.GESETZ.G6.satz, /einfache[nm] n-Eck/); assert.match(I.GESETZ.G6.voraus, /Beim konvexen n-Eck gelingt das von jeder Ecke aus/); assert.match(I.GESETZ.G6.warum, /durch Diagonalen in n − 2 Dreiecke zerlegen/);
  assert.match(I.GESETZ.E3.satz, /zusammenhängender ungerichteter Graph.*genau dann.*jeder Knotengrad gerade/);
  assert.equal(I.GESETZ.G16.klassen.find((k) => k.klasse === 5).text, 'Ein nichtquadratisches Rechteck hat zwei Symmetrieachsen, ein Quadrat vier.');
  assert.equal(I.GESETZ.F3.klassen.find((k) => k.klasse === 9).text, 'Unter allen Rechtecken mit Umfang 20 cm hat das Quadrat die größte Fläche (25 cm²).');
  const bg = (r, k) => D.lehrer[r].aufgaben.find((a) => a.kopf.startsWith(k));
  assert.match(bg('R13', 'BG-01').text, /^Es gilt x ≠ 3 und x ≠ −3\. /); assert.match(bg('R13', 'BG-02').text, /^Es gilt x ≠ −4 und x ≠ 2\. /);
  assert.match(D.arbeitsweisen.find((a) => a.name === 'Begründen').satz, /allgemeinen Behauptung/); assert.match(D.arbeitsweisen.find((a) => a.name === 'Einheiten').satz, /unpassende Dimension.*zeigt einen Fehler an/);
  assert.match(text('I-geo-4', 10), /Schnitt parallel zur Grundfläche auf halber Höhe.*⅛ des ursprünglichen Volumens, der Stumpf ⅞/);
  assert.match(text('I-geo-3', 7), /^Spiegeln: \|AB\| = 3, danach \|A′B′\| = 3$/);
  // in den Texten der App steht kein Verweis auf interne Prüfnummern
  assert.doesNotMatch(JSON.stringify(D.lehrer), /Gegenprüfung|umhaengen|1078|1090/);
});

// ---------- Dritte Gegenprüfung (Werkstatt 1112): derselbe Inhalt in allen angezeigten Feldern ----------
test('1112: Merksatz, Kurzbeschreibung und Langtexte widersprechen sich nicht (R6, R7, Wachstum, G6, D9, Z19, Aufgaben, Einheiten)', () => {
  for (const r of ['R6', 'R7']) assert.equal(D.kurz[r], I.REGEL[r].satz, r + ': Kurzbeschreibung und Merksatz');
  assert.match(I.REGEL.R7.genau, /Alle Plus und Minus der Summanden in der gerade aufgelösten Klammer tauschen/);
  assert.match(I.REGEL.R7.warum, /jeder Summand sein Vorzeichen/); assert.doesNotMatch(JSON.stringify(D.regeln.filter((r) => ['R6', 'R7'].includes(r.id))), /nimmt jeden in der Klammer mal|dreht alle Zeichen um/);
  const w = D.planeten.flatMap((p) => p.ideen).find((i) => i.id === 'I-funktionen-2');
  assert.equal(w.satz, 'Bei y = A · qˣ mit A > 0 steigt der Graph für q > 1, fällt für 0 < q < 1 und bleibt für q = 1 konstant.');
  assert.match(w.warum, /Schrittweite h ist der Faktor qʰ/);
  assert.match(I.GESETZ.D9.satz, /unabhängigen Zufallsstichprobe \(n > 1\).*vom Stichprobenmittel durch n − 1.*korrigierte Stichprobenvarianz.*Stichprobenstandardabweichung/);
  assert.match(I.GESETZ.Z19.voraus, /erst nach einer passenden Umformung anwendbar: 2³ · 4² = 2³ · \(2²\)² = 2⁷/); assert.match(I.GESETZ.Z19.voraus, /Mit positiver Basis gelten die Potenzgesetze für alle rationalen Exponenten/); assert.match(I.GESETZ.Z19.voraus, /ungeraden Nenner/);
  // 1121/1122: stehen gebliebene pauschale Altsätze dürfen nicht wieder auftauchen
  assert.doesNotMatch(I.GESETZ.Z19.voraus, /Verschiedene Basis und verschiedene Hochzahl lassen sich nicht zusammenfassen|Für rationale Exponenten muss die Basis positiv sein/);
  assert.doesNotMatch(w.warum, /Wird in jedem gleich großen x-Schritt mit derselben Zahl q malgenommen/); assert.match(w.warum, /^.*Multipliziert sich der Funktionswert bei jedem x-Schritt der Länge 1 mit demselben positiven Faktor q, beschreibt y = A · qˣ das exponentielle Modell mit Anfangswert A > 0\./);
  assert.doesNotMatch(I.REGEL.R6.voraus, /malt man nur einen Faktor/); assert.match(I.REGEL.R6.voraus, /kann man zuerst die Faktoren in der Klammer multiplizieren: 3 · \(2 · 5\) = 3 · 10 = 30/);
  assert.equal(D.kurz['I-geo-2'], 'Kreis um einen Punkt, Mittelsenkrechte zweier Punkte, Winkelhalbierende zweier sich schneidender Geraden.');
  const bg = (k) => Object.values(D.lehrer).flatMap((l) => l.aufgaben).find((a) => a.kopf.startsWith(k));
  for (const [k, t] of [['BG-01', 'x ≠ 3 und x ≠ −3'], ['BG-02', 'x ≠ −4 und x ≠ 2'], ['BG-03', 'x ≠ 0'], ['BG-13', 'x ≠ 0 und x ≠ −9'], ['PG-01', 'a ≠ 0'], ['PG-02', 'x ≠ 0'], ['PG-03', 'a ≠ 0']]) assert.ok(bg(k).text.startsWith('Es gilt ' + t + '. '), k);
  assert.doesNotMatch(JSON.stringify(D.lehrer), /Ausgeschlossen: x|Alle Basen sind/);
  const e = D.arbeitsweisen.find((a) => a.name === 'Einheiten');
  assert.match(e.erklaerung, /umrechenbare Einheit wie cm statt m beweist keinen falschen Ansatz/); assert.doesNotMatch(JSON.stringify(e), /falsche Einheit/);
});

// ---------- „Ändern lassen“ überall im Regel-Universum (nur Eltern und Lehrer) ----------
const knoepfe = (html) => [...html.matchAll(/<button class="ru-ae" type="button" data-wo="([^"]+)"/g)].map((m) => m[1].replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&'));
test('„Ändern lassen“: Knopf an jeder Elementart für Erwachsene, mit eindeutiger Fundstelle; das Kind sieht ihn nie', () => {
  const zustand = { klasse: 5, frage: 'Dreisatz' };
  const E = L.ruSichten(I, (h) => '#/regeln/kind-' + h, zustand, 'ansicht'), K = L.ruSichten(I, (h) => '#/regeln/1-' + h, zustand, 'kind');
  const S = (h) => knoepfe(E.seite(h));
  const hat = (h, wo) => assert.ok(S(h).includes(wo), `${h}: ${wo}\n  vorhanden: ${S(h).slice(0, 40).join('\n  ')}`);
  // Rechenregel (Schüleransicht für Erwachsene und Lehrer-Blatt), je Feld
  for (const f of ['kurz', 'satz', 'genau', 'warum', 'voraus', 'verwandt', 'fehler', 'weg (Aufbau, Verweise)']) hat('r6', `Regel-Universum · Rechenregel R6 (rr.ausmultiplizieren) · Ausmultiplizieren und Ausklammern · Feld ${f}`);
  hat('lehrer-r6', 'Regel-Universum · Rechenregel R6 (rr.ausmultiplizieren) · Ausmultiplizieren und Ausklammern · Feld Abschnitt Merksatz');
  // Idee: Kurzbeschreibung, genau, warum, Beispiele je Klasse (Leiter), Zeichnung
  const i = I.IDEE['I-fur-2'];
  for (const f of ['kurz', 'satz', 'genau', 'warum']) hat('idee-fur-2', `Regel-Universum · Idee I-fur-2 · ${i.kurz} · Feld ${f}`);
  const st6 = I.LEITER['I-fur-2'].stufen; const nr = (s) => (st6.filter((x) => x.klasse === s.klasse).length > 1 ? ' Beispiel ' + (st6.filter((x) => x.klasse === s.klasse).indexOf(s) + 1) : '');
  for (const s of st6) hat('idee-fur-2', `Regel-Universum · Leiter I-fur-2 Klasse ${s.klasse}${nr(s)} · ${i.kurz} · Feld ${s.text ? 'Beispiel' : 'Lücke (kommt nicht vor)'}${s.thema ? ` (Thema ${s.thema})` : ''}`);
  assert.ok(S('idee-fur-2').some((w) => w.startsWith('Regel-Universum · Zeichnung I-fur-2 Bild 1 · ' + i.kurz + ' · Feld Bild')), 'Zeichnung');
  assert.ok(S('idee-fur-2').some((w) => w.startsWith('Regel-Universum · Zeichnung I-fur-2 Bild 2 ')), 'weitere Bilder');
  // Einzelregel, Formel, Stichwort, Arbeitsweise, Schicht (Etage), Gebiet (Planet), Thema, Leiter der Einzelregel
  hat('regel-f17', 'Regel-Universum · Einzelregel F17 · Pyramide und Kegel · Feld satz');
  const fo = D.formeln.find((f) => f.ziel === 'F17'); hat('regel-f17', `Regel-Universum · Formel zu F17 · ${fo.fuer} · Feld formel`);
  const st = D.stichwoerter.find((x) => x.ziel === 'R11'); hat('r11', `Regel-Universum · Stichwort zu R11 (${D.lehrer.R11.kennung}) · ${st.wort} · Feld wort`);
  for (const f of ['kurz', 'satz', 'beispiel', 'erklaerung']) hat('weise-1', `Regel-Universum · Arbeitsweise 1 · ${D.arbeitsweisen[0].name} · Feld ${f}`);
  for (const e of D.etagen) hat('sonne', `Regel-Universum · Schicht ${e.nr} · ${e.name} · Feld name`);
  hat('gebiet-fur', 'Regel-Universum · Gebiet fur · Fläche und Raum · Feld name und Ideen');
  const th = D.lehrer.R6.themen[0]; hat('lehrer-r6', `Regel-Universum · Thema ${th.schluessel} · ${th.titel} · Feld Zuordnung zu Rechenregel R6`);
  const g = D.gesetze.find((x) => x.beispiel && (x.klassen || []).length > 1);
  if (g) assert.ok(S(I.adr.gesetz(g.id)).some((w) => w.startsWith(`Regel-Universum · Leiter ${g.id} Klasse `)), g.id + ' Leiter');
  // Treffer der Suche: Knopf je Treffer, über ein Stichwort gefunden → Stichwort
  assert.ok(S('suche').includes(`Regel-Universum · Stichwort zu R11 (${D.lehrer.R11.kennung}) · Dreisatz · Feld wort`), 'Suche: Stichwort');
  // Fundstellen eindeutig: auf keiner Seite zweimal dieselbe
  for (const h of ['r6', 'idee-fur-2', 'regel-f17', 'weise-1', 'sonne', 'lehrer-r6', 'r10', 'idee-geo-1']) assert.equal(new Set(S(h)).size, S(h).length, h + ': doppelte Fundstelle');
  // Kind: auf keiner Seite ein Knopf, keine Formel-/Stichwortliste für Erwachsene
  const alle = ['universum', 'sonne', 'weisen', 'klassen', 'suche', ...D.regeln.map((r) => r.id.toLowerCase()), ...I.IDEEN.map((x) => I.adr.idee(x.id)), ...D.arbeitsweisen.map((_, n) => 'weise-' + (n + 1)),
    ...D.planeten.map((p) => 'gebiet-' + p.kuerzel), ...D.gesetze.map((x) => I.adr.gesetz(x.id))];
  for (const h of alle) { const html = K.seite(h); assert.doesNotMatch(html, /ru-ae|ru-erw|Ändern lassen/, h); }
  // Erwachsene: jede Regel-, Ideen-, Einzelregel- und Arbeitsweisen-Seite hat Knöpfe; kein Knopf in einem Link (ungültiges HTML)
  for (const h of alle.filter((x) => /^(r\d|idee-|regel-|weise-)/.test(x))) { const html = E.seite(h); assert.ok(knoepfe(html).length >= (h.startsWith("regel-") ? 2 : 4), h); assert.doesNotMatch(html, /<a [^>]*>(?:(?!<\/a>).)*<button/s, h + ': Knopf im Link'); }
  // Fundstelle: Art, Kennung, Name, Feld; Sonderzeichen sicher im Attribut
  assert.equal(L.ruFundstelle('Idee', 'I-funktionen-2', 'Wachstum', 'warum'), 'Regel-Universum · Idee I-funktionen-2 · Wachstum · Feld warum');
  assert.match(E.seite('suche'), /data-wo="[^"<>]*"/);
});

test('Suche: kurze Wörter und Einheiten (cm, kg, m, %) als ganzes Wort; Name und Stichwort vor Fließtext; Umlaute und Groß/klein egal', () => {
  const ids = (q) => sucheRegeln(q).map((t) => t.id);
  for (const q of ['cm', 'kg', 'm', 'km', 'mm', 'dm', 'ml', 'l', 'g', 'h', 'min', 's', '%']) assert.ok(I.suche(q).length > 0, q + ' findet etwas');
  assert.equal(ids('cm')[0], 'V1', 'cm → Größe und Einheit zuerst'); assert.equal(ids('kg')[0], 'V1'); assert.equal(ids('m')[0], 'V1');
  // ganzes Wort: „m“ leuchtet nicht bei jeder Regel mit dem Buchstaben m auf
  const mitM = sucheRegeln('m'); assert.ok(mitM.length <= 14);
  const text = (t) => (t.name + ' ' + t.satz + ' ' + t.mehr + ' ' + t.stich.join(' ')).toLowerCase();
  for (const t of mitM) assert.match(text(t), /(^|[^a-zäöüß])m(²|³)?([^a-zäöüß]|$)/, t.id + ' enthält „m“ als Wort');
  const alleMitBuchstabeM = [...D.regeln, ...D.gesetze].filter((x) => /m/i.test(x.name + x.satz)).length; assert.ok(alleMitBuchstabeM > 40 && mitM.length < alleMitBuchstabeM);
  for (const t of sucheRegeln('kg')) assert.match(text(t), /(^|[^a-z])kg([^a-z]|$)/, t.id);
  assert.ok(!ids('cm').some((id) => /^R(2|3|4|5|6|7)$/.test(id)), 'cm: keine Rechenregel ohne cm');
  assert.ok(ids('%').some((id) => ['V8', 'V9', 'Z12'].includes(id)), '% → Prozent');
  assert.deepEqual(ids('m²'), ids('m2')); assert.ok(ids('m²').includes('F1'));
  // Groß/klein, Umlaute
  assert.deepEqual(ids('CM'), ids('cm')); assert.deepEqual(ids('Fläche'), ids('flaeche')); assert.deepEqual(ids('FLÄCHE'), ids('fläche'));
  // Name/Stichwort vor Fließtext
  const tr = sucheRegeln('Dreisatz'); assert.equal(tr[0].id, 'R11'); const kopf = tr.map((t) => t.kopf > 0); assert.deepEqual(kopf, [...kopf].sort((a, b) => b - a), 'erst Kopf-Treffer');
  // Füllwörter zählen nicht neben einem anderen Wort
  assert.deepEqual(ids('Fläche in cm').slice(0, 3), ids('Fläche cm').slice(0, 3));
});

// ---------- Tafeln zum Nachschlagen ----------
const TQ = (f) => JSON.parse(fs.readFileSync(path.join(root, 'inhalte/mathe-profi/regeln-uebersicht', f), 'utf8'));
test('Tafeln: Gesamtübersicht Formeln + 8 Tafeln in den Daten, Inhalte wörtlich aus den Vorschlägen', () => {
  assert.deepEqual(D.tafeln.map((t) => t.id), ['formeln', 'einheiten', 'formeln-flaechen', 'formeln-koerper', 'zahlen', 'stellenwert', 'bruch-dezimal-prozent', 'figuren', 'zeichen-woerter']);
  const eh = TQ('einheiten/einheiten.json'), T = I.TAFEL;
  assert.deepEqual(T.einheiten.arten.map((x) => x.art), eh.arten.map((x) => x.art));
  for (const [i, x] of eh.arten.entries()) { const y = T.einheiten.arten[i]; assert.equal(y.merksatz, x.merksatz); assert.deepEqual(y.treppe, x.treppe); assert.deepEqual(y.beispiele.map((b) => b.text), x.beispiele.map((b) => b.text)); }
  for (const id of ['zahlen', 'stellenwert', 'bruch-dezimal-prozent', 'figuren', 'zeichen-woerter']) {
    const q = TQ(`tafeln/${id}/${id}.json`); assert.deepEqual(T[id].eintraege.map((e) => e.kennung), q.eintraege.map((e) => e.kennung), id);
    for (const [i, e] of q.eintraege.entries()) for (const f of ['titel', 'formel', 'merksatz', 'bedeutung', 'satz', 'regel_text']) if (e[f]) assert.equal(T[id].eintraege[i][f], e[f], `${id} ${e.kennung} ${f}`);
  }
  for (const id of ['formeln-flaechen', 'formeln-koerper']) { // jede Formel genau einmal auf einer Karte, wörtlich
    const q = TQ(`tafeln/${id}/${id}.json`), auf = T[id].karten.flatMap((k) => [...k.zeilen, ...k.zusatz]);
    assert.deepEqual(auf.map((f) => f.kennung).sort(), q.eintraege.map((e) => e.kennung).sort(), id);
    for (const f of auf) assert.equal(f.formel, q.eintraege.find((e) => e.kennung === f.kennung).formel);
  }
  // Universum-Formeln (Schlüssel formeln) stehen alle auf den Formeltafeln
  const alle = [...T['formeln-flaechen'].karten, ...T['formeln-koerper'].karten].flatMap((k) => [...k.zeilen, ...k.zusatz]);
  for (const f of D.formeln) assert.ok(alle.some((x) => x.fuer === f.fuer && x.formel === f.formel), f.fuer);
  // Gesamtübersicht: nur vorhandene Formeln (Tafel-Einträge oder Einzelregeln)
  for (const z of T.formeln.sonst) assert.ok(z.gesetz ? I.GESETZ[z.gesetz] : T[z.tafel].eintraege.some((e) => e.kennung === z.kennung), JSON.stringify(z));
  assert.ok(!JSON.stringify(D.tafeln).includes('"beleg"'), 'Belege bleiben in den Vorschlägen');
});

test('Tafeln: Kreuztabellen der Maßeinheiten rechnen richtig (gegen die Gleichungen der Vorschläge)', () => {
  const S = L.ruSichten(I, (h) => '#/regeln/1-' + h, { klasse: 5, frage: '' }, 'kind'), html = S.seite('tafel-einheiten');
  const zelle = (von, nach) => { const m = html.match(new RegExp(`title="1 ${von.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')} = ([^"]+) ${nach.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}"`)); return m && m[1]; };
  const zahl = (s) => { const t = s.replace(/\s/g, '').replace(',', '.'); const m = t.match(/^(\d+)(Mio\.|Mrd\.|Bio\.)$/); if (m) return Number(m[1]) * { 'Mio.': 1e6, 'Mrd.': 1e9, 'Bio.': 1e12 }[m[2]]; if (/^1\/\d+$/.test(t)) return 1 / Number(t.slice(2)); return Number(t); };
  let n = 0;
  for (const x of TQ('einheiten/einheiten.json').arten.filter((a) => !['Geschwindigkeit', 'Dichte'].includes(a.art))) for (const g of x.gleichungen) {
    const m = g.match(/^1 (\S+) = ([\d ,]+) (\S+)$/); if (!m) continue; const w = zelle(m[1], m[3]); if (!w) continue;
    assert.ok(Math.abs(zahl(w) - zahl(m[2])) < 1e-9 * zahl(m[2]), `${g}: Tafel zeigt ${w}`); n++;
  }
  assert.ok(n >= 25, n + ' Gleichungen gegengeprüft');
  assert.equal(zelle('m', 'cm'), '100'); assert.equal(zelle('mm', 'm'), '0,001'); assert.equal(zelle('min', 'h'), '1/60'); assert.equal(zelle('t', 'mg'), '1 Mrd.');
  assert.equal(zelle('mm', 'km'), null, 'kleiner als ein Tausendstel bleibt leer');
});

test('Tafeln: Suche liefert die passende Tafel als ersten Treffer und springt an die Stelle', () => {
  const erster = (q) => I.suche(q)[0].ziel;
  assert.equal(erster('cm'), 'tafel-einheiten.laenge'); assert.equal(erster('kg'), 'tafel-einheiten.masse'); assert.equal(erster('Liter'), 'tafel-einheiten.volumen');
  assert.equal(erster('Kreis'), 'tafel-formeln.kreis'); assert.equal(erster('Volumen'), 'tafel-formeln.koerper'); assert.equal(erster('Fläche'), 'tafel-formeln.flaechen');
  assert.equal(erster('Umfang'), 'tafel-formeln.flaechen'); assert.equal(erster('Prozent'), 'tafel-bruch-dezimal-prozent'); assert.equal(erster('Primzahl'), 'tafel-zahlen.zz-06');
  assert.equal(erster('römisch'), 'tafel-stellenwert.sw-06'); assert.equal(erster('Raute').startsWith('tafel-'), true);
  for (const q of ['cm', 'Kreis', 'Volumen']) assert.ok(I.suche(q).some((t) => !t.tafel), q + ': Regeln folgen hinter den Tafeln');
  // jeder Sprung führt auf eine Stelle, die es auf der Seite gibt
  const S = L.ruSichten(I, (h) => '#/regeln/1-' + h, { klasse: 5, frage: '' }, 'kind');
  for (const q of ['cm', 'kg', 'Liter', 'Kreis', 'Volumen', 'Fläche', 'Umfang', 'Prozent', 'Primzahl', 'römisch', 'Quader', 'Zinseszins', 'Winkel', 'gleich']) for (const t of I.suche(q).filter((x) => x.tafel)) {
    const [, id, anker] = t.ziel.match(/^tafel-([a-z-]+?)(?:\.([a-z0-9-]+))?$/); const html = S.seite('tafel-' + id);
    assert.ok(html.includes('data-tafel="' + id + '"'), t.ziel); if (anker) assert.ok(html.includes(`id="ru-tf-${anker}"`), t.ziel);
  }
});

test('Tafeln: Seiten bauen für Kind und Erwachsene; Knopf „Ändern lassen“ nur für Erwachsene; Einstieg und Verweise', () => {
  const kind = L.ruSichten(I, (h) => '#/regeln/1-' + h, { klasse: 5, frage: '' }, 'kind'), erw = L.ruSichten(I, (h) => '#/regeln/kind-' + h, { klasse: 5, frage: '' }, 'leitung');
  for (const h of ['tafeln', ...I.TAFELN.map((t) => 'tafel-' + t.id)]) {
    const k = kind.seite(h), e = erw.seite(h);
    assert.ok(!/undefined|NaN|\[object/.test(k), h); assert.ok(!k.includes('class="ru-ae"'), h + ': Kind ohne Knopf'); assert.ok(!k.includes('ru-tafel-erw'), h + ': Kind ohne Hinweise für Eltern');
    if (h !== 'tafeln') { assert.ok((e.match(/class="ru-ae"/g) || []).length >= 3, h + ': Erwachsene mit Knopf'); assert.ok(e.includes(`data-wo="Regel-Universum · Tafel ${h.slice(6)} · `), h); }
    assert.ok(!/style="/.test(k.replace(/<svg[\s\S]*?<\/svg>/g, '')), h + ': keine Inline-Stile');
  }
  assert.doesNotMatch(kind.seite('universum'), /ru-umsch-tafeln|ru-tafel-station/, 'kein Reiter „Tafeln“'); assert.match(kind.seite('universum'), /ru-blick-hinweis/);
  assert.equal(kind.seite('tafeln'), kind.seite('universum'), 'alte Übersicht → Startseite');
  for (const t of I.TAFELN) assert.ok(t.gebiete.length && t.gebiete.some((g) => kind.seite(g === 'Sonne' ? 'sonne' : 'gebiet-' + I.PLANET[g].kuerzel).includes(`href="#/regeln/1-tafel-${t.id}"`)), t.id + ': aus einem Gebiet erreichbar');
  assert.match(kind.seite('idee-fur-1'), /ru-tafel-v" href="#\/regeln\/1-tafel-formeln/, 'Flächen-Idee → Formeln');
  assert.match(kind.seite('idee-geld-1'), /ru-tafel-v" href="#\/regeln\/1-tafel-einheiten/, 'Idee Größe → Maßeinheiten');
  assert.match(kind.seite('regel-v1'), /ru-tafel-v" href="#\/regeln\/1-tafel-einheiten/, 'Größe und Einheit → Maßeinheiten');
  assert.equal(L.ruEbene('tafel-einheiten.laenge'), 2);
});

// ---------- Auflagen aus Werkstatt 1152 ----------
test('Zeichensuche: jedes Zeichen, jeder griechische Buchstabe und jedes Alias der Tafel „Zeichen und Wörter“ findet die eigene Zeile (zuerst), dazu µm, m², %, °', () => {
  const Q = TQ('tafeln/zeichen-woerter/zeichen-woerter.json').eintraege, S = L.ruSichten(I, (h) => '#/regeln/1-' + h, { klasse: 5, frage: '' }, 'kind'), seite = S.seite('tafel-zeichen-woerter');
  const ziel = (e) => 'tafel-zeichen-woerter.' + e.kennung, n = { zeichen: 0, griechisch: 0, alias: 0, erster: 0, faelle: 0 };
  const pruefe = (q, e, art) => { const tr = I.suche(q).filter((t) => t.tafel), i = tr.findIndex((t) => t.ziel === ziel(e));
    assert.ok(i >= 0, `${art} „${q}“ findet ${e.kennung} nicht: ${tr.map((t) => t.ziel).join(', ')}`); n[art]++; n.faelle++;
    // „zuerst“: der erste Treffer ist die eigene Zeile oder eine Zeile mit demselben eigenen Zeichen (π steht als Zeichen und als griechischer Buchstabe)
    const vorn = i === 0 || Q.some((x) => (x.zeichen || x.buchstabe) === (e.zeichen || e.buchstabe) && tr[0].ziel === ziel(x)); if (vorn) n.erster++; return vorn ? 0 : i; };
  const zeichen = Q.filter((e) => e.art === 'zeichen'), griech = Q.filter((e) => e.art === 'griechisch');
  assert.equal(zeichen.length, 40); assert.equal(griech.length, 11);
  for (const e of zeichen) assert.equal(pruefe(e.zeichen, e, 'zeichen'), 0, e.zeichen + ': eigene Zeile zuerst');
  for (const e of griech) assert.equal(pruefe(e.buchstabe, e, 'griechisch'), 0, e.buchstabe + ': eigene Zeile zuerst');
  // Aliasse: jedes Suchwort der Tafel mit einem Zeichen oder aus Großbuchstaben (∢, 3,14, N, Z, Q, R …), dazu Tastatur-Schreibweisen
  for (const e of [...zeichen, ...griech]) for (const s of e.stichwoerter) if (s !== (e.zeichen || e.buchstabe) && (/[^A-Za-zÄÖÜäöüß0-9\s]/.test(s) || /^[A-ZÄÖÜ]{1,3}$/.test(s))) pruefe(s, e, 'alias');
  const E = Object.fromEntries(Q.map((e) => [e.kennung, e]));
  for (const [q, k] of [['∢', 'zw-28'], ['<=', 'zw-06'], ['>=', 'zw-07'], ['!=', 'zw-02'], ['+-', 'zw-10'], ['=>', 'zw-38'], ['<=>', 'zw-39'], ['*', 'zw-08'], ['pi', 'zw-13'], ['alpha', 'zw-g1'], ['{}', 'zw-21']]) pruefe(q, E[k], 'alias');
  assert.ok(n.alias >= 19, n.alias + ' Aliasse');
  assert.equal(I.suche('∢')[0].ziel, 'tafel-zeichen-woerter.zw-28'); assert.equal(I.suche('<=')[0].ziel, 'tafel-zeichen-woerter.zw-06');
  // jeder Treffer springt an eine Zeile, die es auf der Seite gibt (aufklappbar)
  for (const e of [...zeichen, ...griech]) assert.ok(seite.includes(`id="ru-tf-${e.kennung}"`) && new RegExp(`id="ru-tf-${e.kennung}"[^>]*><tr><th scope="row" class="ru-tafel-fest"><button type="button" class="ru-tafel-auf"`).test(seite), e.kennung + ': Zeile mit Aufklapper');
  // Groß/klein, wo es Verschiedenes meint
  const ersterT = (q) => (I.suche(q).find((t) => t.tafel) || {}).ziel, alleT = (q) => I.suche(q).filter((t) => t.tafel).map((t) => t.ziel);
  assert.equal(ersterT('Δ'), 'tafel-zeichen-woerter.zw-g8'); assert.ok(!alleT('Δ').includes('tafel-zeichen-woerter.zw-g4'));
  assert.equal(ersterT('δ'), 'tafel-zeichen-woerter.zw-g4'); assert.ok(!alleT('δ').includes('tafel-zeichen-woerter.zw-g8'));
  assert.ok(!alleT('Π').some((z) => /zw-13|zw-g7/.test(z)), 'Π ist nicht π'); assert.ok(!alleT('Σ').includes('tafel-zeichen-woerter.zw-g9'), 'Σ ist nicht σ');
  assert.equal(ersterT('N'), 'tafel-zeichen-woerter.zw-22'); assert.equal(ersterT('n'), 'tafel-stellenwert.sw-16'); assert.ok(!alleT('n').includes('tafel-zeichen-woerter.zw-22'), 'n ist nicht ℕ');
  assert.equal(ersterT('M'), 'tafel-stellenwert.sw-13'); assert.equal(ersterT('m'), 'tafel-einheiten.laenge');
  // Einheiten und Zeichen mit Sonderzeichen
  assert.equal(ersterT('µm'), 'tafel-stellenwert.sw-15', 'µm (Mikrozeichen) → Vorsilbe Mikro'); assert.equal(ersterT('μm'), 'tafel-stellenwert.sw-15', 'μm (griechisch) → Vorsilbe Mikro');
  assert.equal(ersterT('m²'), 'tafel-einheiten.flaeche'); assert.equal(ersterT('%'), 'tafel-zeichen-woerter.zw-14'); assert.equal(ersterT('°'), 'tafel-zeichen-woerter.zw-37');
  // bisherige Wortsuche unverändert
  assert.equal(ersterT('cm'), 'tafel-einheiten.laenge'); assert.equal(ersterT('kg'), 'tafel-einheiten.masse');
  assert.ok(sucheRegeln('π').some((t) => t.id === 'F9'), 'π: Regel Kreis folgt hinter der Tafel');
  assert.equal(n.zeichen + n.griechisch, 51); console.log(`Zeichensuche: ${n.zeichen} Zeichen, ${n.griechisch} griechische Buchstaben, ${n.alias} Aliasse – ${n.erster} von ${n.faelle} Fällen als erster Treffer`);
});

test('Suche ohne Absenden: ab drei Zeichen, kürzer nur bei Tafel-Zeichen, Einheiten und Kurzwörtern', () => {
  for (const q of ['π', '≤', '∢', '<=', 'cm', 'kg', 'm', '%', '°', 'µm', 'm²', 'h', 'N', 'Kre']) assert.equal(I.sofort(q), true, q);
  for (const q of ['', ' ', 'qz', 'Π', 'Kr']) assert.equal(I.sofort(q), false, q);
});

test('Tafeln: Auflagen aus Werkstatt 1152 (Dezimalkomma, Kreisausschnitt, Kreisring, Pyramide, Körper-Satz, Kurzformen, Vierecke, n = 0, Einheiten-Ketten)', () => {
  const S = L.ruSichten(I, (h) => '#/regeln/1-' + h, { klasse: 5, frage: '' }, 'kind'), text = (h) => h.replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, ' ').replace(/ /g, ' ').replace(/&shy;/g, '').replace(/\s+/g, ' ');
  const zeile = (h, a) => { const i = h.indexOf(`id="ru-tf-${a}"`); assert.ok(i >= 0, a); return text(h.slice(i, h.indexOf('</tr>', i))); };
  for (const t of I.TAFELN) { const h = S.seite('tafel-' + t.id).replace(/<svg[\s\S]*?<\/svg>/g, ''); assert.doesNotMatch(h, /\d\.\d/, t.id + ': Dezimalpunkt'); }
  const eh = S.seite('tafel-einheiten'); assert.match(text(eh), /km\/h ·3,6 m\/s/); assert.match(eh, /title="1 m\/s = 3,6 km\/h"/);
  assert.equal((text(eh).match(/zusammengesetzte Einheit – rechne über die Kette/g) || []).length, 2, 'Geschwindigkeit und Dichte: Satz zur Kette');
  const fo = S.seite('tafel-formeln');
  const aus = zeile(fo, 'ausschnitt'); assert.match(aus, /u = 2 · r \+ b Bogenlänge b = α : 360° · 2 · π · r/, 'Umfang u = 2 · r + b, b getrennt benannt');
  assert.match(zeile(fo, 'kreisring'), /u = 2 · π · \(R \+ r\)/); assert.match(fo, /äußerer Rand 2 · π · R, innerer Rand 2 · π · r/);
  assert.match(zeile(fo, 'pyramide'), /Sonderfall: gerade quadratische Pyramide O = a² \+ 2 · a · hₛ/);
  assert.match(text(fo), /G ist der Flächeninhalt der Grundfläche, M der Mantelflächeninhalt des Körpers\./); assert.doesNotMatch(fo, /beide stehen bei den ebenen Figuren/);
  assert.match(zeile(fo, 'so-d4'), /der geordneten Liste; bei gerader Anzahl der Mittelwert der beiden mittleren Werte/);
  assert.match(zeile(fo, 'so-d13'), /P = Anzahl günstiger Ergebnisse : Anzahl aller möglichen Ergebnisse nur wenn alle Ergebnisse gleich wahrscheinlich sind/);
  assert.match(zeile(fo, 'so-g25'), /im rechtwinkligen Dreieck, für den betrachteten spitzen Winkel α/);
  assert.match(zeile(fo, 'so-a19'), /D = b² − 4ac: D &lt; 0 keine, D = 0 eine, D &gt; 0 zwei Lösungen/);
  const fg = S.seite('tafel-figuren'), vk = text(fg);
  assert.match(vk, /parallele Seitenpaare \(mindestens\)/); assert.match(vk, /Symmetrieachsen \(mindestens\)/); assert.match(vk, /beide Paare gegenüberliegender Winkel gleich/); assert.doesNotMatch(vk, /Gegenwinkel gleich/);
  assert.match(vk, /✓ = gilt immer, – = gilt nicht immer/); assert.doesNotMatch(fg, /aria-label="nein"/); assert.match(fg, /class="ru-tafel-nein" role="img" aria-label="gilt nicht immer">–/);
  const za = S.seite('tafel-zahlen'), i0 = za.indexOf('<span class="ru-tafel-zk">0</span>'); assert.ok(i0 >= 0);
  assert.equal(text(za.slice(i0, za.indexOf('</tr>', i0))).trim(), '0 0 0 1', 'n = 0: 0² = 0, 0³ = 0, 2⁰ = 1');
  // Hilfe-Text: „Knobeln des Tages“ wird nicht mehr versprochen
  const hilfe = fs.readFileSync(path.join(root, 'lernen.js'), 'utf8').split('\n').find((z) => z.includes("'**Knobel-Bordkarten.**"));
  assert.ok(hilfe && !hilfe.includes('des Tages'), 'Hilfe (Info-Seite, Text vom 4.12.) ohne „Knobeln des Tages“');
});

test('Tafel „Zeichen und Wörter“: Schaubild „Wie die Teile heißen“ ist die erste Karte, sechs Rechenarten, alle 15 Fachwörter, Ergebnis rechts vom „=“', () => {
  const S = L.ruSichten(I, (h) => '#/regeln/1-' + h, { klasse: 5, frage: '' }, 'kind'), html = S.seite('tafel-zeichen-woerter');
  const karten = [...html.matchAll(/<section class="ru-tafel-karte([^"]*)" id="ru-tf-([^"]+)"/g)];
  assert.equal(karten[0][2], 'schaubild', 'erste Karte'); assert.match(karten[0][1], /ru-tafel-erste/); assert.ok(karten.slice(1).every((k) => !/ru-tafel-erste/.test(k[1])), 'nur die erste Karte hat den Kopfstrich');
  assert.deepEqual(karten.slice(1).map((k) => k[2]), ['ab-zeichen', 'ab-griechisch', 'ab-fachwort'], 'übrige Karten unverändert');
  const sb = html.slice(html.indexOf('id="ru-tf-schaubild"'), html.indexOf('id="ru-tf-ab-zeichen"'));
  assert.match(sb, /Wie die Teile heißen/); assert.equal((sb.match(/class="ru-sb-zeile"/g) || []).length, 6);
  assert.deepEqual([...sb.matchAll(/<h3 class="ru-sb-art">([^<]+)</g)].map((m) => m[1]), ['Addieren', 'Subtrahieren', 'Multiplizieren', 'Dividieren', 'Potenzieren', 'Wurzel ziehen']);
  const woerter = ['Summand', 'Summe', 'Minuend', 'Subtrahend', 'Differenz', 'Faktor', 'Produkt', 'Dividend', 'Divisor', 'Quotient', 'Basis', 'Exponent', 'Potenzwert', 'Radikand', 'Wurzelwert'];
  assert.equal(new Set(woerter).size, 15);
  const gezeigt = [...sb.matchAll(/<b>([^<]+)<\/b><span class="ru-sb-z">/g)].map((m) => m[1]);
  assert.deepEqual([...new Set(gezeigt)].sort(), [...woerter].sort(), 'genau diese 15 Fachwörter'); assert.equal(gezeigt.length, 17, '17 Kästchen (Summand und Faktor je zweimal)');
  // je Zeile die Elemente der Reihe in ihrer Reihenfolge: Teile links, dann „=“, dann das Ergebnis-Kästchen; Operatoren und „hoch“ einzeln gezählt
  const erwartet = [
    ['teil:Summand:3', 'op:+', 'teil:Summand:4', 'op:=', 'erg:Summe:7'], ['teil:Minuend:9', 'op:−', 'teil:Subtrahend:4', 'op:=', 'erg:Differenz:5'],
    ['teil:Faktor:3', 'op:·', 'teil:Faktor:4', 'op:=', 'erg:Produkt:12'], ['teil:Dividend:12', 'op::', 'teil:Divisor:4', 'op:=', 'erg:Quotient:3'],
    ['teil:Basis:2', 'wort:hoch', 'teil:Exponent:3', 'op:=', 'erg:Potenzwert:8'], ['op:√', 'teil:Radikand:9', 'op:=', 'erg:Wurzelwert:3']];
  const zeilen = sb.slice(0, sb.indexOf('</ul>')).split('<li class="ru-sb-zeile">').slice(1); assert.equal(zeilen.length, 6);
  const reihe = (z) => [...z.slice(z.indexOf('<div class="ru-sb-reihe">')).matchAll(/<span class="ru-sb-k ru-sb-(teil|erg)"><b>([^<]+)<\/b><span class="ru-sb-z">([^<]+)<\/span><\/span>|<span class="ru-sb-(op|wort)">([^<]+)<\/span>/g)]
    .map((m) => (m[1] ? `${m[1]}:${m[2]}:${m[3]}` : `${m[4]}:${m[5]}`));
  zeilen.forEach((z, i) => assert.deepEqual(reihe(z), erwartet[i], 'Zeile ' + (i + 1)));
  const potenz = reihe(zeilen[4]); assert.equal(potenz.filter((x) => x.startsWith('op:')).length, 1, 'Potenzzeile: nur das „=“ als Operator'); assert.deepEqual(potenz.slice(0, 3), ['teil:Basis:2', 'wort:hoch', 'teil:Exponent:3'], 'zwischen Basis und Exponent nur „hoch“');
  assert.match(sb, /2³ = 8/); assert.match(sb, /√9 = 3/); assert.match(sb, /Teile der Rechnung/); assert.match(sb, /Ergebnis<\/span>/);
  assert.ok(!/undefined|NaN/.test(sb));
});

// ---------- Auflagen aus Werkstatt 1156 a: Wort-Aliasse der Tafel „Zeichen und Wörter“ ----------
test('Suche: jedes Stichwort jeder Zeile der Tafel „Zeichen und Wörter“ erreicht die eigene Zeile (Sammelbegriff: das ganze Verzeichnis)', () => {
  const Q = TQ('tafeln/zeichen-woerter/zeichen-woerter.json').eintraege, S = L.ruSichten(I, (h) => '#/regeln/1-' + h, { klasse: 5, frage: '' }, 'kind'), seite = S.seite('tafel-zeichen-woerter');
  const n = { paare: 0, direkt: 0, sammel: 0 }, fehlt = [];
  for (const e of Q) for (const s of e.stichwoerter) {
    n.paare++; const tr = I.suche(s), ziel = 'tafel-zeichen-woerter.' + e.kennung;
    if (tr.some((t) => t.ziel === ziel)) { n.direkt++; continue; }
    const sm = tr.find((t) => t.sammel && t.sammel.includes(e.kennung));
    if (sm) { n.sammel++; const [, anker] = sm.ziel.split('.'); assert.ok(seite.includes(`id="ru-tf-${anker}"`), sm.ziel + ': Abschnitt auf der Seite'); continue; }
    fehlt.push(`„${s}“ → ${e.kennung}`);
  }
  assert.deepEqual(fehlt, [], 'Stichwörter ohne eigene Zeile');
  // die zwölf Fälle der Gegenprüfung ausdrücklich
  const hat = (q, k) => I.suche(q).some((t) => t.ziel === 'tafel-zeichen-woerter.' + k);
  for (const [q, k] of [['Prozent', 'zw-14'], ['Winkel', 'zw-28'], ['kongruent', 'zw-30'], ['deckungsgleich', 'zw-30'], ['ist kongruent zu', 'zw-30']]) assert.ok(hat(q, k), `${q} → ${k}`);
  const g = I.suche('griechischer Buchstabe').filter((t) => t.tafel);
  assert.equal(g[0].ziel, 'tafel-zeichen-woerter.ab-griechisch', 'Sammelbegriff: zuerst das Verzeichnis'); assert.equal(g[0].name, 'Griechische Buchstaben');
  for (const k of ['zw-g1', 'zw-g5', 'zw-g8', 'zw-g11']) assert.ok(g[0].sammel.includes(k), k);
  assert.equal(L.ruEbene('tafel-zeichen-woerter.ab-griechisch'), 2);
  // bisherige Reihenfolge vorn unverändert (vier beste Treffer, dann genaue Stichwörter)
  assert.equal(I.suche('Prozent')[0].ziel, 'tafel-bruch-dezimal-prozent'); assert.equal(I.suche('Kreis')[0].ziel, 'tafel-formeln.kreis');
  assert.ok(n.paare >= 400 && n.sammel === 11, JSON.stringify(n));
  console.log(`Stichwort-Zeilen-Paare „Zeichen und Wörter“: ${n.paare} (Zeichen/Buchstaben ${Q.filter((e) => e.art !== 'fachwort').reduce((a, e) => a + e.stichwoerter.length, 0)}), direkt ${n.direkt}, über das Verzeichnis ${n.sammel}`);
});

test('Kreisring-Beispiel (Werkstatt 1156, Empfehlung): R = 5 cm, r = 2 cm – Rand und Fläche ergeben verschiedene Zahlen', () => {
  const q = TQ('tafeln/formeln-flaechen/formeln-flaechen.json').eintraege, A = q.find((e) => e.kennung === 'ff-18'), u = q.find((e) => e.kennung === 'ff-20');
  for (const e of [A, u]) assert.deepEqual(e.beispiel.werte, { R: '5 cm', r: '2 cm' }, e.kennung);
  assert.equal(A.beispiel.ergebnis, '21π cm² ≈ 65,97 cm²'); assert.equal(u.beispiel.ergebnis, '14π cm ≈ 43,98 cm');
  assert.equal((Math.PI * (25 - 4)).toFixed(2), '65.97'); assert.equal((2 * Math.PI * 7).toFixed(2), '43.98');
  assert.ok(!JSON.stringify(D.tafeln).includes('50,27'), 'altes Beispiel nirgends mehr');
});

// ---------- App-20 (0.98.0): Regelbezug der Etappen (daten/regelbezug.json) ----------
test('App-20: daten/regelbezug.json passt zum Bau; jede Kennung führt auf ein Blatt des Universums; „keine Regel“ hat keinen Eintrag; Rückfall über das Grundthema', () => {
  const { bauenBezug, ZIEL_BEZUG } = require(path.join(root, 'tools', 'regeln_bauen.cjs'));
  const bezug = bauenBezug(D); assert.equal(fs.readFileSync(ZIEL_BEZUG, 'utf8'), bezug.text, 'node tools/regeln_bauen.cjs ausführen');
  const B = JSON.parse(bezug.text); const LK = JSON.parse(fs.readFileSync(path.join(root, 'inhalte/plan/regelbezug-lernkarten.json'), 'utf8'));
  const sichten = L.ruSichten(I, (h) => '#/regeln/1-' + h, { klasse: 5, frage: '', bis: 'alle' }, 'kind');
  const uni = sichten.seite('universum');
  for (const [k, r] of Object.entries(B.regeln)) { assert.match(r.h, /^(r\d+|idee-[a-z]+-\d+)$/, k); assert.notEqual(sichten.seite(r.h), uni, `${k} → ${r.h}: eigenes Blatt`); }
  let ohne = 0, mit = 0;
  for (const t of Object.values(LK.themen)) for (const [lz, z] of Object.entries(t.lernkarten)) {
    if (!z.regel) { ohne++; assert.equal(B.karten[t.thema_id]?.[lz], undefined, `${t.thema_id}/${lz}: keine Regel, kein Verweis`); }
    else { mit++; assert.equal(B.karten[t.thema_id][lz], z.regel); assert.ok(B.etappen[z.regel].some((x) => x[0] === t.thema_id && x[2] === lz)); }
  }
  assert.equal(ohne, 18); assert.equal(mit, bezug.zahlen.mit); // 0.99.4: Redaktion (df31a1d9) – 665 mit, 18 bewusst ohne Regel
  const R = new Function(fs.readFileSync(path.join(root, 'lernen-regeln.js'), 'utf8') + '\nreturn { ruRegelDerEtappe };')();
  const [t0, lz0] = [Object.keys(B.karten)[0], Object.keys(B.karten[Object.keys(B.karten)[0]])[0]];
  assert.equal(R.ruRegelDerEtappe(B, [99999, Number(t0)], lz0).kennung, B.karten[t0][lz0], 'Teil-Thema ohne eigenen Eintrag → Grundthema');
  assert.equal(R.ruRegelDerEtappe(B, [Number(t0)], 'gibt-es-nicht'), null);
});
