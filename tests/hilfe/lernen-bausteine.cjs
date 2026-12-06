// Holt Bausteine (Server-Nachbau, Hilfsfunktionen, Beispieldaten) aus tests/lernen.test.cjs, OHNE diese große Datei zu verändern
// und ohne deren Tests auszuführen.
//
// Vorgehen: Der Kopf der Datei (alles vor dem ersten test(...)) wird unverändert übernommen – darin stehen der Testserver, der
// Browser (before/after), setup() mit dem Nachbau der Lern-API, AUFG, ETAPPEN u. a. Von den späteren Definitionen
// (const/let/function auf oberster Ebene) werden nur die gebraucht, die von den angeforderten Namen erreicht werden
// (Abhängigkeiten werden aufgelöst). Alle test(...)-Blöcke werden ausgelassen.
//
//   const B = require('./hilfe/lernen-bausteine.cjs').laden(['ckServer', 'ckOeffnen']);   // B.setup, B.origin(), B.ckServer, …
//
// Ändert jemand den Aufbau von lernen.test.cjs so, dass ein Baustein fehlt, bricht laden() mit einer klaren Meldung ab.
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const Module = require('node:module');

const quelle = path.join(__dirname, '..', 'lernen.test.cjs');
const STARTER = /^(const|let|var|function|async function|class)\s/;

function zerlegen(text) {
  const zeilen = text.split('\n');
  const ersterTest = zeilen.findIndex((z) => /^test\(/.test(z));
  if (ersterTest < 0) throw new Error('lernen-bausteine: kein test(...) in lernen.test.cjs gefunden');
  const kopf = zeilen.slice(0, ersterTest).join('\n');
  const bloecke = []; let akt = null;
  for (let i = ersterTest; i < zeilen.length; i++) {
    const z = zeilen[i];
    const beginnt = /^(const|let|var|function|async function|class|test|before|after)\b/.test(z) || /^test\./.test(z);
    if (beginnt) {
      if (akt) { akt.ende = i; bloecke.push(akt); }
      const m = z.match(/^(?:const|let|var|function|async function|class)\s+([A-Za-z_$][\w$]*)/);
      const m2 = !m && z.match(/^(?:const|let|var)\s*\{([^}]*)\}/); // const { a, b } = …
      akt = { start: i, namen: m ? [m[1]] : m2 ? m2[1].split(',').map((x) => x.split(':').pop().trim()).filter(Boolean) : [], istTest: /^(test|before|after)\b|^test\./.test(z) };
    }
  }
  if (akt) { akt.ende = zeilen.length; bloecke.push(akt); }
  for (const b of bloecke) b.text = zeilen.slice(b.start, b.ende).join('\n');
  return { kopf, bloecke };
}

function laden(namen) {
  const text = fs.readFileSync(quelle, 'utf8');
  const { kopf, bloecke } = zerlegen(text);
  const definiert = new Map(); for (const b of bloecke) if (!b.istTest) for (const n of b.namen) definiert.set(n, b);
  const imKopf = new Set([...kopf.matchAll(/^(?:const|let|var|function|async function)\s+([A-Za-z_$][\w$]*)/gm)].map((m) => m[1]));
  for (const m of kopf.matchAll(/^(?:let|var)\s+([A-Za-z_$][\w$]*(?:\s*,\s*[A-Za-z_$][\w$]*)+)\s*;/gm)) for (const n of m[1].split(',')) imKopf.add(n.trim()); // let a, b, c;
  for (const m of kopf.matchAll(/^let\s+[^;\n]*?;\s*let\s+([A-Za-z_$][\w$]*)/gm)) imKopf.add(m[1]);
  const gebraucht = new Set(); const stapel = [];
  const vormerken = (n) => { if (imKopf.has(n)) return; const b = definiert.get(n); if (!b) throw new Error(`lernen-bausteine: „${n}“ steht weder im Kopf noch als Definition in lernen.test.cjs`); if (!gebraucht.has(b)) { gebraucht.add(b); stapel.push(b); } };
  for (const n of namen) vormerken(n);
  // Kopf-Verweise auf spätere Definitionen (z. B. let lernenJsErsatz, das der Testserver braucht)
  for (const m of kopf.matchAll(/[A-Za-z_$][\w$]*/g)) if (!imKopf.has(m[0]) && definiert.has(m[0])) vormerken(m[0]);
  while (stapel.length) { const b = stapel.pop(); for (const m of b.text.matchAll(/[A-Za-z_$][\w$]*/g)) if (!imKopf.has(m[0]) && definiert.has(m[0]) && definiert.get(m[0]) !== b) vormerken(m[0]); }
  const geordnet = [...gebraucht].sort((a, b) => a.start - b.start);
  // Die Kopf-Bausteine, die später gebraucht werden (let lernenJsErsatz = null; …) stehen dann vor ihrer Verwendung, weil sie hier vor allem anderen kommen.
  const vor = geordnet.filter((b) => /^let\s/.test(b.text)); const nach = geordnet.filter((b) => !vor.includes(b));
  const alle = [...new Set([...imKopf, ...namen, ...[...gebraucht].flatMap((b) => b.namen)])];
  const ausgabe = `\n;module.exports = { ${alle.filter((n) => !/^(test|before|after)$/.test(n)).map((n) => `get ${n}() { return ${n}; }`).join(', ')} };\n`;
  const code = [vor.map((b) => b.text).join('\n'), kopf, nach.map((b) => b.text).join('\n'), ausgabe].join('\n');
  const m = new Module(quelle, module); m.filename = quelle; m.paths = Module._nodeModulePaths(path.dirname(quelle));
  m._compile(code, quelle);
  const E = m.exports;
  for (const n of namen) if (!(n in E)) throw new Error(`lernen-bausteine: „${n}“ nicht verfügbar`);
  return E;
}
module.exports = { laden, zerlegen };
