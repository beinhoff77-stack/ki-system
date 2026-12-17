#!/usr/bin/env node
// RU-App (0.95.0): baut die Daten des Regel-Universums für die App (daten/regeln-universum.json) aus den Quellen.
//   node tools/regeln_bauen.cjs            schreibt die Datei, endet mit „OK“
//   node tools/regeln_bauen.cjs --pruefen  schreibt nichts, prüft nur, ob die abgelegte Datei zum Bau passt (sonst Fehler)
// Quellen (nur gelesen):
//   inhalte/design/gesetzbuch/entwurf/teile/inhalt.json   Mathe-Inhalt (Regeln, Ideen, Leitern, Gesetze, Arbeitsweisen)
//   inhalte/design/gesetzbuch/entwurf/teile/ideen.js, zeichnen*.js   Zeichnungen des Entwurfs (hier einmal gezeichnet, in der App nur noch SVG-Text)
//   inhalte/design/gesetzbuch/entwurf7/teile/kurz.json   Kurzbeschreibungen (Designer)
//   inhalte/mathe-profi/regeln-uebersicht/texte8/*.json  Berichtigungen und Ergänzungen des Mathe-Profis (README dort, Punkte 1–6)
//   inhalte/mathe-profi/regeln-uebersicht/kennungen.json, inhalte/mathe-profi/schritt1/*, inhalte/themen/*.json   Lehrer-Blatt
//   inhalte/mathe-profi/regeln-uebersicht/einheiten/einheiten.json, …/tafeln/*/*.json   Tafeln zum Nachschlagen (über tools/tafeln_bauen.cjs)
//   inhalte/mathe-profi/regeln-uebersicht/nachtrag/klassen-nachtrag.json   Berichtigungen (berichtigungen: Satz alt → neu, z. B. V1 Flächen Klasse 5)
// Entscheidungen des Projektleiters (27.11.): Regel 10 bekommt die kürzere Merksatz-Fassung; Regel 6 und 7 (1112): Merksatz = Kurzbeschreibung (inhalt.json).
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const { tafelnBauen } = require('./tafeln_bauen.cjs'); // Tafeln zum Nachschlagen: Quellen und Zeichnungen dort

const repo = path.resolve(__dirname, '..');
const lies = (...p) => fs.readFileSync(path.join(repo, ...p), 'utf8');
const json = (...p) => JSON.parse(lies(...p));
const ZIEL = path.join(repo, 'daten', 'regeln-universum.json');
const ALT = ['inhalte', 'design', 'gesetzbuch', 'entwurf', 'teile'];
const T8 = ['inhalte', 'mathe-profi', 'regeln-uebersicht', 'texte8'];

function bauen() {
  const inhalt = json(...ALT, 'inhalt.json');
  const kurzAlt = json('inhalte', 'design', 'gesetzbuch', 'entwurf7', 'teile', 'kurz.json').texte;
  const kurzT8 = json(...T8, 'kurzbeschreibungen.json').eintraege;
  const merkT8 = json(...T8, 'merksaetze.json').regeln;
  const weisenT8 = json(...T8, 'arbeitsweisen.json').arbeitsweisen;
  const einzelT8 = json(...T8, 'einzelregeln.json');
  const lehrplanT8 = json(...T8, 'lehrplan.json').regeln;
  const aufgT8 = json(...T8, 'beispielaufgaben.json');

  // ---------- Zeichnungen des Entwurfs einmal ausführen (ohne Browser: sie bauen nur SVG-Text) ----------
  const ctx = vm.createContext({});
  vm.runInContext(['ideen.js', 'zeichnen.js', 'zeichnen2.js', 'zeichnen3.js'].map((f) => lies(...ALT, f)).join('\n;\n') +
    '\n;globalThis.__z = { KUERZEL, PLANET_BILD, ZEICHNUNGEN };', ctx);
  const { KUERZEL, PLANET_BILD, ZEICHNUNGEN } = ctx.__z;

  // ---------- Texte, achte Runde ----------
  const kurz = Object.fromEntries(Object.entries(kurzAlt).map(([k, v]) => [k, v.text]));
  for (const e of kurzT8) kurz[e.entwurf_schluessel] = e.endfassung; // nur die Endfassungen aus texte8 (berichtigte und unveränderte)
  assert.equal(kurzT8.length, 42); assert.deepEqual(Object.keys(kurz).sort(), kurzT8.map((e) => e.entwurf_schluessel).sort(), 'jede Kurzbeschreibung kommt aus texte8');
  // Klassenbeispiele kommen aus EINER Quelle: inhalt.leitern (= klassenleiter.json). regeln[].klassen wird nicht in die App-Daten übernommen.
  const regeln = inhalt.regeln.map((r) => { const { klassen, ...rest } = r; return rest; });
  const regel = Object.fromEntries(regeln.map((r) => [r.id, r]));
  const anhaengen = (x, feld, text) => { const alt = (x[feld] || '').trim();
    x[feld] = !alt ? text : feld === 'fehler' ? `${alt} Und: ${text.charAt(0).toLowerCase()}${text.slice(1)}` : `${alt} ${text}`; };
  let luecken = 0;
  for (const m of merkT8) { const r = regel[m.entwurf_schluessel]; assert.ok(r, m.entwurf_schluessel);
    for (const l of m.luecken) { assert.ok(['genau', 'voraus', 'fehler'].includes(l.wo), l.wo); anhaengen(r, l.wo, l.text); luecken++; } }
  const r10 = merkT8.find((m) => m.entwurf_schluessel === 'R10');
  regel.R10.satz = r10.kurzfassung.haupt; // Entscheidung Projektleiter: kürzere Fassung
  const arbeitsweisen = inhalt.arbeitsweisen.map((a, i) => { const w = weisenT8[i]; assert.equal(w.name, a.name);
    return { name: a.name, satz: a.satz, kurz: w.kurz, beispiel: { klasse: w.beispiel.klasse, text: w.beispiel.text }, erklaerung: w.erklaerung }; });
  const gesetze = inhalt.gesetze.map((g) => ({ ...g }));
  const gesetz = Object.fromEntries(gesetze.map((g) => [g.id, g]));
  const einzel = [...einzelT8.klasse5, ...einzelT8.klasse8];
  for (const e of einzel) { const g = gesetz[e.id]; assert.ok(g, e.id);
    g.beispiel = e.beispiel.text;
    if (e.grenze.art === 'gilt nicht') anhaengen(g, 'voraus', e.grenze.text); else anhaengen(g, 'fehler', e.grenze.text);
    g.ausgearbeitet = 8; }
  // Berichtigungen des Mathe-Profis (nachtrag/klassen-nachtrag.json, Schlüssel „berichtigungen“): Satz alt → neu im genannten Feld einer Einzelregel.
  // V1: Flächeneinheiten ab Klasse 5 (nicht 6). Die Textquelle (texte8) bleibt, wie sie ist; der Bau setzt den berichtigten Satz ein.
  for (const b of json('inhalte', 'mathe-profi', 'regeln-uebersicht', 'nachtrag', 'klassen-nachtrag.json').berichtigungen || []) {
    const m = /Gesetz (\w+) .*Feld (\w+)/.exec(b.ziel || ''); assert.ok(m, 'Berichtigung ohne Ziel: ' + b.ziel);
    const g = gesetz[m[1]]; assert.ok(g && typeof g[m[2]] === 'string', b.ziel);
    if (!g[m[2]].includes(b.neu)) { assert.ok(g[m[2]].includes(b.alt), `Berichtigung ${m[1]}.${m[2]}: alter Satz nicht gefunden`); g[m[2]] = g[m[2]].replace(b.alt, b.neu); } }

  // ---------- Planeten und Ideen (nur, was die App zeigt) ----------
  const planeten = inhalt.planeten.filter((p) => PLANET_BILD[p.name]).map((p) => ({ name: p.name, kuerzel: KUERZEL[p.name], farbe: PLANET_BILD[p.name].farbe, zeichen: PLANET_BILD[p.name].zeichen,
    ideen: p.ideen.map((i) => ({ id: `I-${KUERZEL[p.name]}-${i.nr}`, nr: i.nr, kurz: i.kurz, satz: i.satz, genau: i.genau, warum: i.warum, voraus: i.voraus, fehler: i.fehler, verwandt: i.verwandt, gesetze: i.gesetze })) }));

  // ---------- Zeichnungen: Felder als fertiger SVG-Text ----------
  const zeichnungen = {};
  for (const id of Object.keys(ZEICHNUNGEN).sort()) {
    const z = ZEICHNUNGEN[id](); zeichnungen[id] = z.felder.map((f) => Object.fromEntries(['neu', 'pfeil', 'kopf', 'svg', 'gl', 'satz'].filter((k) => f[k]).map((k) => [k, f[k]])));
  }

  // ---------- Lehrer-Blatt ----------
  const mp = ['inhalte', 'mathe-profi'];
  const ken = Object.fromEntries(json(...mp, 'regeln-uebersicht', 'kennungen.json').kennungen.map((k) => [k.kennung, k]));
  const etik = json(...mp, 'schritt1', 'etiketten.json').aufgaben;
  const zuord = Object.fromEntries(json(...mp, 'schritt1', 'kennungen-zuordnung.json').aufgaben.map((a) => [a.kennung_aufgabe, a.regel]));
  Object.assign(zuord, aufgT8.umhaengen.regel_von_aufgabe); // Korrekturen des Mathe-Profis (Gegenprüfung): texte8/beispielaufgaben.json
  const stich = Object.fromEntries(aufgT8.stichprobe_bestehende_zuordnung.ergebnis.map((s) => [s.regel, s]));
  const themenIds = {};
  for (const f of fs.readdirSync(path.join(repo, 'inhalte', 'themen')).filter((f) => f.endsWith('.json')).sort()) {
    try { const d = json('inhalte', 'themen', f); if (d.thema_schluessel && d.thema_id) themenIds[d.thema_schluessel] = d.thema_id; } catch { /* keine Themen-Datei */ }
  }
  const loesungVon = (a) => { const o = a.o || {}; return 'werte' in o ? o.werte.join(', ') : 'wert' in o ? String(o.wert) : 'index' in o && a.a ? a.a[o.index] : ''; };
  const vorn = aufgT8.umhaengen.text_voranstellen || {}; // Ausschlüsse der Definitionsmenge stehen vor der Aufgabe (Gegenprüfung 1090)
  const aufgabe = (a, kopf, kennung) => ({ kopf, text: (vorn[kennung] || '') + a.f.text, auswahl: a.a || null, loesung: loesungVon(a), weg: a.w || '' });
  const dateien = {};
  const lehrer = {};
  for (const r of regeln) {
    const L = inhalt.leitern[r.id], k = ken[L.kennung] || {}, s = stich[L.kennung];
    const aufgaben = [];
    for (const e of etik) { // Reihenfolge in etiketten.json = Reihenfolge in <thema>.neu.json (wie entwurf7/bauen.py)
      if (zuord[e.kennung] !== L.kennung || aufgaben.length >= 3) continue;
      if (s && s.befund === 'passt nicht') continue; // Stichprobe des Mathe-Profis: Zuordnung falsch → nicht als Beispiel zeigen
      if (!(e.thema in dateien)) { const p = path.join(repo, ...mp, 'schritt1', e.thema + '.neu.json'); dateien[e.thema] = fs.existsSync(p) ? JSON.parse(fs.readFileSync(p, 'utf8')) : []; }
      const liste = etik.filter((x) => x.thema === e.thema), a = dateien[e.thema][liste.indexOf(e)];
      if (a) aufgaben.push(aufgabe(a, `${e.kennung} · Klasse ${e.klasse} · Lernkarte „${e.lernkarte}“`, e.kennung));
    }
    const z = aufgT8.zuordnung.find((x) => x.entwurf_schluessel === r.id);
    if (z) for (const x of z.aufgaben.slice(0, 3 - aufgaben.length)) {
      const d = JSON.parse(fs.readFileSync(path.join(repo, x.datei), 'utf8')), a = d.aufgaben[x.index_in_aufgaben];
      assert.ok(a && a.l === x.lernkarte, `${x.datei} Stelle ${x.index_in_aufgaben}`);
      aufgaben.push(aufgabe(a, `${path.basename(x.datei, '.json')} · Stelle ${x.index_in_aufgaben} · Klasse ${x.klasse} · Lernkarte „${x.lernkarte}“`, `${path.basename(x.datei, '.json')}#${x.index_in_aufgaben}`));
    }
    const lp = lehrplanT8.find((x) => x.entwurf_schluessel === r.id);
    lehrer[r.id] = { kennung: L.kennung, klassen: k.klassen || {}, grundlage: k.klassen_grundlage || '',
      themen: (k.themen || []).map((t) => ({ schluessel: t, titel: inhalt.themen[t] ? inhalt.themen[t].titel : t, ort: inhalt.themen[t] ? inhalt.themen[t].ort : '', thema_id: themenIds[t] || null })),
      fehlbilder: k.fehlbilder || [], aufgaben,
      zuordnung: s && s.befund !== 'passt' ? { befund: s.befund, text: s.text } : null,
      lehrplan: lp ? { einfuehrung: lp.einfuehrung, neu_in_jahr: lp.lehrplan_kopie_neu_in_jahr, klassen: lp.klassen_in_denen_die_regel_vorkommt, befund: lp.befund, nicht_geprueft: lp.nicht_geprueft } : null };
  }

  const daten = {
    hinweis: 'Erzeugt mit tools/regeln_bauen.cjs – nicht von Hand ändern. Mathe-Inhalt vom Mathe-Profi (inhalt.json Stand ' + inhalt.stand + ', texte8), Darstellung vom Designer (entwurf7).',
    etagen: inhalt.etagen, regeln, leitern: inhalt.leitern, planeten, gesetze, stichwoerter: inhalt.stichwoerter, formeln: inhalt.formeln, arbeitsweisen, themen: inhalt.themen,
    kurz, zeichnungen, lehrer, tafeln: tafelnBauen(json),
  };
  // Klassen der Daten-HTML bekommen das Präfix der App (ru-), damit keine Stilregel der App hineinwirkt
  const text = JSON.stringify(daten).replace(/class=\\"([^"\\]*)\\"/g, (_, c) => `class=\\"${c.split(/\s+/).filter(Boolean).map((x) => 'ru-' + x).join(' ')}\\"`);
  const zahlen = { regeln: regeln.length, schichten: inhalt.etagen.length, gebiete: planeten.length, ideen: planeten.reduce((n, p) => n + p.ideen.length, 0), arbeitsweisen: arbeitsweisen.length,
    gesetze: gesetze.length, zeichnungen: Object.keys(zeichnungen).length, luecken, einzelregeln: einzel.length, kurz: Object.keys(kurz).length,
    aufgaben: Object.fromEntries(Object.entries(lehrer).map(([k, v]) => [k, v.aufgaben.length])) };
  assert.deepEqual([zahlen.regeln, zahlen.schichten, zahlen.gebiete, zahlen.ideen, zahlen.arbeitsweisen, zahlen.luecken, zahlen.einzelregeln, zahlen.kurz], [14, 4, 7, 28, 8, 25, 30, 42]);
  for (const t of daten.tafeln) { assert.ok(t.gebiete && t.gebiete.length, t.id + ': gebiete'); for (const g of t.gebiete) assert.ok(g === 'Sonne' || planeten.some((p) => p.name === g), t.id + ': Gebiet ' + g); }
  zahlen.tafeln = daten.tafeln.length; assert.equal(zahlen.tafeln, 9); // Tafeln (Gesamtübersicht Formeln + 8) getrennt gezählt, keine Regel-Nummer (einheiten/vorschlag.md, Abschnitt 5)
  return { text: text + '\n', zahlen };
}

// App-20 (0.98.0): Regelbezug der Etappen für die App – klein und getrennt von regeln-universum.json, weil die Erklärung einer Etappe ihn braucht,
// ohne das ganze Universum zu laden. Quellen (nur gelesen): inhalte/plan/regelbezug-lernkarten.json (Hauptregel je Thema und Lernkarte, Festlegungen
// aus regelbezug-festlegungen.json sind dort schon eingearbeitet; regel null = keine Regel, kein Verweis), kennungen.json (Kennung → Rechenregel/Idee),
// inhalte/themenliste.json (Thema: Titel, Ort, Klassen), inhalte/themen/<thema>.json (Etappen: Reihenfolge = Nummer, Titel).
// Ergebnis daten/regelbezug.json: regeln {kennung: {name, h}} (h = Adresse im Universum ohne Präfix: r<n> | idee-<gebiet>-<n>),
// karten {thema_id: {lernziel: kennung}}, etappen {kennung: [[thema_id, nr, lernziel, titel], …]}, themen {thema_id: {titel, ort, kl}}.
// Geteilte Themen (<thema>_teilN) stehen unter dem Grundthema; die App schlägt über teil_stamm nach.
// REGELBEZUG_ZIEL (optional, Pfad ab Repo-Wurzel): vorbereitete Datei statt daten/regelbezug.json bauen/prüfen (Inhalte, die noch nicht eingespielt sind; die ausgelieferte Datei bleibt unberührt)
const ZIEL_BEZUG = process.env.REGELBEZUG_ZIEL ? path.resolve(repo, process.env.REGELBEZUG_ZIEL) : path.join(repo, 'daten', 'regelbezug.json');
function bauenBezug(D = JSON.parse(bauen().text)) {
  const lk = json('inhalte', 'plan', 'regelbezug-lernkarten.json');
  const ken = json('inhalte', 'mathe-profi', 'regeln-uebersicht', 'kennungen.json').kennungen;
  const liste = Object.fromEntries(json('inhalte', 'themenliste.json').map((t) => [t.thema_schluessel, t]));
  const rNachKennung = Object.fromEntries(Object.entries(D.lehrer).map(([id, L]) => [L.kennung, id]));
  const gebiet = Object.fromEntries(D.planeten.map((p) => [p.name, p]));
  const regeln = {};
  for (const k of ken) {
    if (k.art === 'rechenregel') { const id = rNachKennung[k.kennung]; assert.ok(id, 'Rechenregel ohne Leiter: ' + k.kennung); regeln[k.kennung] = { name: D.regeln.find((r) => r.id === id).name, h: id.toLowerCase() }; }
    else { const p = gebiet[k.ort]; assert.ok(p, 'Gebiet fehlt: ' + k.ort); const id = `I-${p.kuerzel}-${k.nr_in_der_uebersicht}`;
      const i = p.ideen.find((x) => x.id === id); assert.ok(i, 'Idee fehlt: ' + id); regeln[k.kennung] = { name: i.kurz, h: 'idee-' + id.slice(2) }; }
  }
  const karten = {}, etappen = {}, themen = {}; let mit = 0, ohne = 0;
  for (const [schl, t] of Object.entries(lk.themen)) {
    const tl = liste[schl]; assert.ok(tl && tl.thema_id === t.thema_id, 'Thema fehlt in der Themenliste: ' + schl);
    const et = json('inhalte', 'themen', schl + '.json').inhalt.etappen;
    for (const [lz, z] of Object.entries(t.lernkarten)) {
      if (!z.regel) { ohne++; continue; }
      assert.ok(regeln[z.regel], `${schl}/${lz}: unbekannte Kennung ${z.regel}`);
      const nr = et.findIndex((e) => e.lernziel === lz) + 1; assert.ok(nr > 0, `${schl}/${lz}: Etappe fehlt`);
      (karten[t.thema_id] ||= {})[lz] = z.regel; (etappen[z.regel] ||= []).push([t.thema_id, nr, lz, et[nr - 1].titel]);
      themen[t.thema_id] ||= { titel: tl.titel, ort: tl.ort, kl: tl.klasse }; mit++;
    }
  }
  const daten = { hinweis: 'Erzeugt mit tools/regeln_bauen.cjs aus inhalte/plan/regelbezug-lernkarten.json – nicht von Hand ändern.', regeln, karten, etappen, themen };
  return { text: JSON.stringify(daten) + '\n', zahlen: { mit, ohne, regeln: Object.keys(etappen).length, themen: Object.keys(themen).length } };
}

if (require.main === module) {
  const { text, zahlen } = bauen(); const bezug = bauenBezug(JSON.parse(text));
  if (process.argv.includes('--pruefen')) {
    const da = fs.existsSync(ZIEL) ? fs.readFileSync(ZIEL, 'utf8') : '';
    if (da !== text) { console.error('daten/regeln-universum.json passt nicht zum Bau – bitte node tools/regeln_bauen.cjs ausführen'); process.exit(1); }
    const db = fs.existsSync(ZIEL_BEZUG) ? fs.readFileSync(ZIEL_BEZUG, 'utf8') : '';
    if (db !== bezug.text) { console.error(path.relative(repo, ZIEL_BEZUG) + ' passt nicht zum Bau – bitte node tools/regeln_bauen.cjs ausführen'); process.exit(1); }
  } else { if (!process.env.REGELBEZUG_ZIEL) fs.writeFileSync(ZIEL, text); fs.writeFileSync(ZIEL_BEZUG, bezug.text); }
  console.log(JSON.stringify(zahlen), Math.round(text.length / 1024) + ' kB');
  console.log('Regelbezug:', JSON.stringify(bezug.zahlen), Math.round(bezug.text.length / 1024) + ' kB');
  console.log('OK');
}
module.exports = { bauen, ZIEL, bauenBezug, ZIEL_BEZUG };
