// Tests für tools/kinderansicht.cjs (Werkstatt 1295/1297).
// Aufruf: PW_TEST_EXECUTABLE=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome node --test tools/tests/kinderansicht_test.cjs
//  1. Gegenprobe zum Fehlalarm der Lesprüfung Bestand 2 (funktionen.linear, „Hinweis ↔ Schablone“): die 38 Aufgaben mit Schablone „□x + □“ und
//     Hinweis „Tippe (den ganzen) Term ein …“ zeigen in der App genau EIN Termfeld, keine Lücken-Kästchen und keinen sichtbaren Feldhinweis.
//  2. Die Sichtbarkeitsregel in tools/aufgaben_technik.py (hinweis_sichtbar, ist_term_vorlage; Grundlage von T6 und T5_TERM) stimmt an einer
//     Stichprobe aller Vorlagen mit Feldhinweis mit dem echten Render-Code überein.
//  2b. App-19: dieselbe Regel für JEDE Lücken-Schablone des Registers (Termfeld ja/nein, Kästchenzahl).
//  3. Die Blind-Datei enthält keine Lösung; das Soll-Blatt legt Soll, Tipp und Lösungsweg zu denselben Schlüsseln daneben.
const { test } = require('node:test');
const assert = require('node:assert/strict');
const path = require('node:path');
const fs = require('node:fs');
const os = require('node:os');
const { execFileSync } = require('node:child_process');
const K = require('../kinderansicht.cjs');

const WURZEL = path.resolve(__dirname, '..', '..');
const py = (code, input = '') => JSON.parse(execFileSync('python3', ['-I', '-c', `import sys, json; sys.path.insert(0, ${JSON.stringify(path.join(WURZEL, 'tools'))})\n${code}`],
  { input, encoding: 'utf8', maxBuffer: 1 << 30 }));

test('funktionen.linear: die 38 Fälle „Tippe den Term ein“ bei „□x + □“ zeigen ein Termfeld und keinen Feldhinweis', async () => {
  const schl = py(`import aufgaben_register as AR
print(json.dumps([z['schluessel'] for z in AR.lade(True) if z['quelle'] == 'thema' and z['thema'] == 'funktionen.linear' and z['antwortform'] == 'luecken'
  and z['schablone'] == '□x + □' and str(z['_a']['f'].get('hinweis', '')).startswith('Tippe')]))`);
  assert.equal(schl.length, 38);
  const sicht = await K.ansehen(K.exportiere({ schluessel: schl }));
  for (const x of sicht) {
    const felder = x.sicht.felder;
    assert.equal(felder.length, 1, x.schluessel);
    assert.equal(felder[0].art, 'term', x.schluessel);
    assert.equal(x.sicht.hinweis, null, x.schluessel);
    assert.ok(!JSON.stringify(x.sicht).includes('Tippe den'), x.schluessel);
    assert.equal(x.seitenfehler, undefined, x.schluessel);
  }
});

test('Sichtbarkeit von Feldhinweis und Termfeld: Python-Regel = App (Stichprobe je Vorlage mit Hinweis)', async () => {
  const liste = py(`import aufgaben_register as AR, aufgaben_technik as T
z = AR.lade(True); seen = set(); out = []
for x in z:
    a = x['_a']; f = a.get('f') or {}
    if not f.get('hinweis') or a.get('y') not in ('luecken', 'zahl', 'auswahl', 'text'): continue
    k = (a['y'], T.ist_term_vorlage(f.get('schablone')), bool(T.GANZER_TERM.search(f['hinweis'])), x['vorlage'])
    if k[:3] in seen and len(out) > 260: continue
    if sum(1 for o in out if o['k'][:3] == list(k[:3])) >= 40: continue
    seen.add(k[:3]); out.append({'schluessel': x['schluessel'], 'k': list(k), 'hinweis': T.hinweis_sichtbar(a), 'term': T.ist_term_vorlage(f.get('schablone')) and a['y'] == 'luecken'})
print(json.dumps(out))`);
  assert.ok(liste.length > 50);
  const sicht = await K.ansehen(K.exportiere({ schluessel: liste.map((x) => x.schluessel) }));
  const arten = new Set();
  sicht.forEach((x, i) => {
    const soll = liste[i];
    assert.equal(x.sicht.hinweis !== null, soll.hinweis, `${x.schluessel}: Hinweis sichtbar`);
    assert.equal(x.sicht.felder.some((f) => f.art === 'term'), soll.term, `${x.schluessel}: Termfeld`);
    arten.add(soll.k.slice(0, 3).join('/'));
  });
  assert.ok(arten.size >= 4, [...arten].join(', '));
});

test('App-19 (T5_TERM): je Lücken-Schablone (alle) Python ist_term_vorlage = App (Termfeld ja/nein); Kästchenzahl = Zahl der □', async () => {
  const liste = py(`import aufgaben_register as AR, aufgaben_technik as T
seen = {}; out = []
for x in AR.lade(True):
    a = x['_a']; f = a.get('f') or {}
    if a.get('y') != 'luecken' or not f.get('schablone') or f['schablone'] in seen: continue
    seen[f['schablone']] = 1; out.append({'schluessel': x['schluessel'], 'schablone': f['schablone'], 'term': T.ist_term_vorlage(f['schablone'])})
print(json.dumps(out))`);
  assert.ok(liste.length >= 51, String(liste.length));
  const sicht = await K.ansehen(K.exportiere({ schluessel: liste.map((x) => x.schluessel) }));
  sicht.forEach((x, i) => {
    const soll = liste[i];
    assert.equal(x.seitenfehler, undefined, x.schluessel);
    assert.equal(x.sicht.felder.some((f) => f.art === 'term'), soll.term, `${soll.schablone}: Termfeld`);
    if (!soll.term) assert.equal(x.sicht.felder.length, (soll.schablone.match(/□/g) || []).length, `${soll.schablone}: Kästchen`);
  });
});

test('Blind-Datei ohne Lösung; Soll-Blatt legt Soll, Tipp, Lösungsweg daneben', async () => {
  const aus = fs.mkdtempSync(path.join(os.tmpdir(), 'ka-'));
  execFileSync('node', [path.join(WURZEL, 'tools/kinderansicht.cjs'), '--thema', 'gleichungen.ungleichungen', '--je-vorlage', '--grenze', '12', '--aus', aus, '--fotos'],
    { encoding: 'utf8', env: process.env });
  const blind = fs.readFileSync(path.join(aus, 'blind.jsonl'), 'utf8').trim().split('\n').map(JSON.parse);
  assert.equal(blind.length, 12);
  for (const x of blind) {
    for (const k of ['loesung', 'loesungsweg', 'werte', 'index', 'wert']) assert.ok(!(k in x) && !(k in x.sicht), `${x.schluessel}: ${k}`);
    assert.ok(fs.existsSync(path.join(aus, x.foto)));
    assert.ok(x.sicht.text && x.sicht.felder.length >= 1);
  }
  const soll = execFileSync('python3', ['-I', path.join(WURZEL, 'tools/aufgaben_register.py'), '--soll-blatt', path.join(aus, 'blind.jsonl')], { encoding: 'utf8' })
    .trim().split('\n').map(JSON.parse);
  assert.deepEqual(soll.map((x) => x.schluessel), blind.map((x) => x.schluessel));
  for (const x of soll) { assert.ok(x.soll && x.loesungsweg && x.hash === x.hash_bei_ansicht, x.schluessel); }
  fs.rmSync(aus, { recursive: true, force: true });
});
