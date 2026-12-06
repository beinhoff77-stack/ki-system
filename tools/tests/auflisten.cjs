// Listet alle Tests einer Testdatei (Name, Zeile, übersprungen?), OHNE Browser und ohne Tests auszuführen:
// "node:test" wird beim Laden durch eine Aufzeichnung ersetzt. Aufruf: node tools/tests/auflisten.cjs <datei> -> JSON auf stdout
// Auch als Modul: require('./auflisten.cjs').auflisten(datei)
const path = require('node:path');
const Module = require('node:module');

function auflisten(datei) {
  const liste = [];
  const orig = Module._load;
  const aufnehmen = (art) => (...args) => {
    const name = typeof args[0] === 'string' ? args[0] : (args[0] && args[0].name) || '';
    const opt = args.find((a) => a && typeof a === 'object' && !Array.isArray(a)) || {};
    const zeile = (new Error().stack.split('\n').find((z) => z.includes(path.resolve(datei))) || '').match(/:(\d+):\d+\)?$/);
    liste.push({ name, zeile: zeile ? Number(zeile[1]) : 0, skip: !!(opt.skip || opt.todo || art === 'skip' || art === 'todo') });
  };
  const test = aufnehmen('test'); test.skip = aufnehmen('skip'); test.todo = aufnehmen('todo'); test.only = aufnehmen('test');
  const leer = () => {};
  const stub = { test, it: test, before: leer, after: leer, beforeEach: leer, afterEach: leer, describe: leer, suite: leer };
  Module._load = function (request, ...rest) { return (request === 'node:test' || request === 'test') ? stub : orig.call(this, request, ...rest); };
  try { require(path.resolve(datei)); } finally { Module._load = orig; delete require.cache[path.resolve(datei)]; }
  return liste;
}
module.exports = { auflisten };
if (require.main === module) console.log(JSON.stringify(auflisten(process.argv[2]), null, 0));
