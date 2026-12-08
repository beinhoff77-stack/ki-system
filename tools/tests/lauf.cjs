#!/usr/bin/env node
// Startskript für die Tests der Lern-App: Bereichs-Läufe, Rundgang und voller Lauf.
//
//   npm run test:bereiche                       – Bereiche mit Zahl der Tests anzeigen
//   npm run test:bereich -- cockpit besprechung – nur die Tests dieser Bereiche
//   npm run test:rundgang                       – kurzer Rundgang über alle Seiten (3–6 Minuten)
//   npm run test:voll                           – alle Tests (wie bisher: node --test tests/lernen*.test.cjs)
//   npm run test:voll:parallel                  – dasselbe in zwei Prozessen, Zeitmess-Tests danach einzeln
//   npm run test:zuordnung                      – nur prüfen, ob jeder Test in genau einem Bereich liegt
//   node tools/tests/lauf.cjs liste [bereich]   – Tests (Name, Datei:Zeile) je Bereich ausgeben
//
// Die Zuordnung Test → Bereich steht in tests/bereiche.json (die Tests selbst bleiben unverändert).
// Vor JEDEM Lauf wird geprüft: jeder Test der Dateien liegt in genau einem Bereich, Namen sind eindeutig,
// und in bereiche.json steht kein Name, den es nicht mehr gibt. Sonst Abbruch mit Liste (Exit-Code 2).
'use strict';
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { spawn } = require('node:child_process');
const { auflisten } = require('./auflisten.cjs');

const wurzel = path.resolve(__dirname, '..', '..');
const cfg = JSON.parse(fs.readFileSync(path.join(wurzel, 'tests', 'bereiche.json'), 'utf8'));
const bereiche = cfg.bereiche;

function dateienDerLauf() { // Glob-Muster aus bereiche.json (nur * im Dateinamen), sortiert wie die Shell
  const aus = new Set();
  for (const muster of [...cfg.dateien, cfg.rundgang.datei]) {
    const dir = path.join(wurzel, path.dirname(muster)); const rx = new RegExp('^' + path.basename(muster).replace(/[.+^${}()|[\]\\]/g, '\\$&').replace(/\*/g, '.*') + '$');
    for (const f of fs.readdirSync(dir)) if (rx.test(f)) aus.add(path.join(path.dirname(muster), f));
  }
  return [...aus].sort();
}

// Ordnet jeden Test genau einem Bereich zu. Liefert { tests, probleme }.
function zuordnen() {
  const probleme = []; const tests = [];
  const dateiBesitzer = new Map();
  for (const [id, b] of Object.entries(bereiche)) for (const d of b.dateien || []) {
    if (dateiBesitzer.has(d)) probleme.push(`Datei ${d} gehört zu zwei Bereichen: ${dateiBesitzer.get(d)} und ${id}`); dateiBesitzer.set(d, id);
  }
  const rx = {}; for (const [id, b] of Object.entries(bereiche)) rx[id] = (b.muster || []).map((m) => new RegExp(m));
  const namenIn = {}; for (const [id, b] of Object.entries(bereiche)) namenIn[id] = new Set(b.namen || []);
  for (const datei of dateienDerLauf()) {
    let liste; try { liste = auflisten(path.join(wurzel, datei)); } catch (e) { probleme.push(`Datei ${datei} lässt sich nicht einlesen: ${e.message}`); continue; }
    const besitzer = dateiBesitzer.get(path.basename(datei));
    for (const t of liste) {
      const treffer = besitzer ? [besitzer] : Object.keys(bereiche).filter((id) => namenIn[id].has(t.name) || rx[id].some((r) => r.test(t.name)));
      tests.push({ ...t, datei, bereiche: treffer });
    }
  }
  const nameAnzahl = new Map(); for (const t of tests) nameAnzahl.set(t.name, (nameAnzahl.get(t.name) || 0) + 1);
  const doppelt = [...nameAnzahl].filter(([, n]) => n > 1);
  for (const [n, c] of doppelt) probleme.push(`Testname kommt ${c}-mal vor (Namensfilter wäre mehrdeutig): ${n.slice(0, 120)}`);
  const ohne = tests.filter((t) => t.bereiche.length === 0); const mehrfach = tests.filter((t) => t.bereiche.length > 1);
  const aehnlich = (t) => { // Vorschlag: Bereich des Tests mit dem längsten gemeinsamen Namensanfang
    let beste = null, len = 0; for (const u of tests) { if (!u.bereiche.length) continue; let i = 0; while (i < t.name.length && t.name[i] === u.name[i]) i++; if (i > len) { len = i; beste = u.bereiche[0]; } } return len >= 4 ? beste : null; };
  if (ohne.length) probleme.push(`${ohne.length} Test(s) ohne Bereich – bitte in tests/bereiche.json eintragen (Name unter "namen" oder Muster unter "muster" des passenden Bereichs):\n` + ohne.map((t) => `    ${t.datei}:${t.zeile}  ${t.name.slice(0, 110)}${aehnlich(t) ? `   [Vorschlag: ${aehnlich(t)}]` : ''}`).join('\n'));
  if (mehrfach.length) probleme.push(`${mehrfach.length} Test(s) in mehreren Bereichen:\n` + mehrfach.map((t) => `    ${t.datei}:${t.zeile}  ${t.name.slice(0, 110)}  → ${t.bereiche.join(', ')}`).join('\n'));
  const vorhanden = new Set(tests.map((t) => t.name));
  const verwaist = (was, namen) => { const w = namen.filter((n) => !vorhanden.has(n)); if (w.length) probleme.push(`${w.length} Name(n) in bereiche.json (${was}) gibt es nicht mehr – Test umbenannt oder gelöscht?\n` + w.map((n) => '    ' + n.slice(0, 120)).join('\n')); };
  for (const [id, b] of Object.entries(bereiche)) verwaist(`Bereich ${id}`, b.namen || []);
  verwaist('rundgang.auswahl', cfg.rundgang.auswahl || []); verwaist('allein', cfg.allein || []);
  for (const [id, b] of Object.entries(bereiche)) for (const m of b.muster || []) if (!tests.some((t) => !dateiBesitzer.has(path.basename(t.datei)) && new RegExp(m).test(t.name))) probleme.push(`Muster ohne Treffer (Bereich ${id}): ${m}`);
  for (const g of (cfg.parallel?.gruppen || []).flat()) if (!bereiche[g]) probleme.push(`parallel.gruppen nennt unbekannten Bereich ${g}`);
  return { tests, probleme };
}

const esc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const bereichsZahl = (tests) => { const z = {}; for (const id of Object.keys(bereiche)) z[id] = 0; for (const t of tests) for (const b of t.bereiche) z[b]++; return z; };

function umgebung() {
  const env = { ...process.env };
  if (!env.PW_TEST_EXECUTABLE) { const m = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'; if (fs.existsSync(m)) env.PW_TEST_EXECUTABLE = m; }
  return env;
}

// Ein Lauf von `node --test` für die gegebenen Dateien; mit Namensliste nur diese Tests. Gibt { code, ok, rot, uebersprungen, ms, rote } zurück.
function lauf({ dateien, namen, bezeichnung, still = false, logDatei = null }) {
  return new Promise((resolve) => {
    const tap = path.join(os.tmpdir(), `lerntest-${process.pid}-${Math.random().toString(36).slice(2, 8)}.tap`);
    const args = ['--test', '--test-reporter=spec', '--test-reporter-destination=stdout', '--test-reporter=tap', `--test-reporter-destination=${tap}`];
    if (namen) for (const n of namen) args.push(`--test-name-pattern=^${esc(n)}$`);
    args.push(...dateien);
    const t0 = Date.now(); const out = logDatei ? fs.openSync(logDatei, 'w') : null;
    const kind = spawn(process.execPath, args, { cwd: wurzel, env: umgebung(), stdio: ['ignore', still ? (out ?? 'ignore') : 'inherit', still ? (out ?? 'ignore') : 'inherit'] });
    kind.on('close', (code) => {
      if (out !== null) fs.closeSync(out);
      let ok = 0, rot = 0, skip = 0; const rote = [];
      try { for (const z of fs.readFileSync(tap, 'utf8').split('\n')) { const m = z.match(/^(not )?ok \d+ - (.*)$/); if (!m) continue; if (m[1]) { rot++; rote.push(m[2]); } else if (/ # (SKIP|TODO)/.test(m[2])) skip++; else ok++; } fs.unlinkSync(tap); } catch { /* keine Auswertung möglich */ }
      resolve({ bezeichnung, code, ok, rot, uebersprungen: skip, ms: Date.now() - t0, rote });
    });
  });
}
const dateienMit = (tests, ausgewaehlt) => [...new Set(tests.filter((t) => ausgewaehlt.has(t.name)).map((t) => t.datei))].sort();
const min = (ms) => (ms / 60000).toFixed(1) + ' min';
function bericht(ergebnisse, erwartet) {
  let ok = 0, rot = 0, skip = 0, fehler = false; const rote = [];
  for (const e of ergebnisse) { ok += e.ok; rot += e.rot; skip += e.uebersprungen; rote.push(...e.rote); if (e.code !== 0) fehler = true; console.log(`  ${e.bezeichnung}: ${e.ok} bestanden, ${e.rot} rot, ${e.uebersprungen} übersprungen, ${min(e.ms)}`); }
  const summe = ok + rot + skip;
  console.log(`\nErgebnis: ${summe} Tests – ${ok} bestanden, ${rot} rot, ${skip} übersprungen` + (erwartet !== undefined ? ` (erwartet: ${erwartet}${summe === erwartet ? ', stimmt' : ', ABWEICHUNG – Tests fehlen oder doppelt'})` : ''));
  if (rote.length) console.log('Rote Tests:\n' + rote.map((n) => '  - ' + n.slice(0, 150)).join('\n'));
  const abweichung = erwartet !== undefined && summe !== erwartet;
  return fehler || rot > 0 || abweichung ? 1 : 0;
}

async function main() {
  const [befehl, ...rest] = process.argv.slice(2);
  const { tests, probleme } = zuordnen();
  if (probleme.length) { console.error('Zuordnung der Tests zu Bereichen stimmt nicht:\n\n' + probleme.join('\n\n') + '\n'); process.exit(2); }
  const zahl = bereichsZahl(tests);
  const mitDatei = (liste) => new Set(liste.map((t) => t.name));
  switch (befehl) {
    case 'pruefen': console.log(`Zuordnung in Ordnung: ${tests.length} Tests, jeder in genau einem Bereich.`); for (const [id, n] of Object.entries(zahl)) console.log(`  ${id.padEnd(16)} ${String(n).padStart(4)}  ${bereiche[id].titel}`); return 0;
    case 'bereiche': for (const [id, n] of Object.entries(zahl)) console.log(`${id.padEnd(16)} ${String(n).padStart(4)} Tests  ${bereiche[id].titel}\n${' '.repeat(22)}${bereiche[id].deckt}`); return 0;
    case 'liste': { const ids = rest.length ? rest : Object.keys(bereiche); for (const id of ids) { if (!bereiche[id]) { console.error('Unbekannter Bereich: ' + id); return 2; } console.log(`\n== ${id} (${zahl[id]})`); for (const t of tests.filter((x) => x.bereiche[0] === id)) console.log(`  ${t.datei}:${t.zeile}  ${t.name.slice(0, 140)}`); } return 0; }
    case 'bereich': {
      const ids = rest.filter((x) => !x.startsWith('--')); if (!ids.length) { console.error('Bitte Bereich(e) nennen, z. B.: npm run test:bereich -- cockpit besprechung\nBereiche: ' + Object.keys(bereiche).join(', ')); return 2; }
      const unbekannt = ids.filter((i) => !bereiche[i]); if (unbekannt.length) { console.error('Unbekannter Bereich: ' + unbekannt.join(', ') + '\nBereiche: ' + Object.keys(bereiche).join(', ')); return 2; }
      const sel = tests.filter((t) => t.bereiche.some((b) => ids.includes(b))); const namen = mitDatei(sel);
      console.log(`Bereiche ${ids.join(', ')}: ${sel.length} Tests`);
      return bericht([await lauf({ dateien: dateienMit(tests, namen), namen: [...namen], bezeichnung: ids.join('+') })], sel.length);
    }
    case 'rundgang': {
      const auswahl = new Set(cfg.rundgang.auswahl || []); const eigene = tests.filter((t) => path.basename(t.datei) === path.basename(cfg.rundgang.datei));
      console.log(`Rundgang: ${eigene.length} Seiten-Tests + ${auswahl.size} ausgewählte bestehende Tests`);
      const r1 = await lauf({ dateien: [cfg.rundgang.datei], bezeichnung: 'Seiten-Rundgang' });
      const r2 = auswahl.size ? await lauf({ dateien: dateienMit(tests, auswahl), namen: [...auswahl], bezeichnung: 'ausgewählte Tests' }) : null;
      return bericht([r1, r2].filter(Boolean), eigene.length + auswahl.size);
    }
    case 'voll': {
      const lern = tests.filter((t) => path.basename(t.datei) !== path.basename(cfg.rundgang.datei)); const dateien = [...new Set(lern.map((t) => t.datei))].sort();
      if (!rest.includes('--parallel')) { console.log(`Voller Lauf: ${lern.length} Tests in ${dateien.length} Dateien (ein Prozess, wie bisher)`); return bericht([await lauf({ dateien, bezeichnung: 'voll' })], lern.length); }
      const allein = new Set(cfg.allein || []); const gruppen = cfg.parallel.gruppen;
      const teile = gruppen.map((g) => lern.filter((t) => t.bereiche.some((b) => g.includes(b)) && !allein.has(t.name)));
      const rest2 = lern.filter((t) => !teile.some((x) => x.includes(t)) && !allein.has(t.name)); if (rest2.length) teile[teile.length - 1].push(...rest2); // nicht genannte Bereiche: in die letzte Gruppe
      const einzeln = lern.filter((t) => allein.has(t.name));
      console.log(`Voller Lauf parallel: ${lern.length} Tests – ${teile.map((x) => x.length).join(' + ')} in ${teile.length} Prozessen, danach ${einzeln.length} Zeitmess-Tests einzeln`);
      const logs = fs.mkdtempSync(path.join(os.tmpdir(), 'lerntest-parallel-'));
      const r = await Promise.all(teile.map((x, i) => { const n = mitDatei(x); return lauf({ dateien: dateienMit(tests, n), namen: [...n], bezeichnung: `Gruppe ${i + 1}`, still: true, logDatei: path.join(logs, `gruppe${i + 1}.log`) }); }));
      console.log(`Gruppen fertig (Ausgaben: ${logs}); jetzt die Zeitmess-Tests einzeln`);
      const n2 = mitDatei(einzeln); r.push(await lauf({ dateien: dateienMit(tests, n2), namen: [...n2], bezeichnung: 'einzeln (Zeitmessung)' }));
      return bericht(r, lern.length);
    }
    default: console.error('Befehle: pruefen | bereiche | liste [bereich] | bereich <id...> | rundgang | voll [--parallel]'); return 2;
  }
}
main().then((c) => process.exit(c), (e) => { console.error(e); process.exit(1); });
