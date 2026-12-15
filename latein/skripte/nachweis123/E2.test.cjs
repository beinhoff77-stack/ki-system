'use strict'
const assert = require('node:assert/strict')
const fs = require('node:fs')
const vm = require('node:vm')
const prefix = fs.readFileSync(__dirname + '/R1.test.cjs', 'utf8').split('function run(')[0]
const { setup, original } = vm.runInThisContext(
  '(function(require,__dirname){' + prefix + ';return {setup,original}})'
)(require, __dirname)
const h = setup(original)
const ds = h.read('DATA')
const queue = h.read('tasks(DATA[1])')

// Eingaben und Hilfswahl über dieselbe Oberfläche wie im Unterricht.
for (const ziel of ['Genus', 'Artikel']) {
  const q = queue.find(q => q.phase === 'pruefen' && q.ziel === ziel)
  assert.ok(q, ziel + ' fehlt')
  assert.equal(q.typ, 'tippen')
  assert.ok(q.ok.length && q.hilfe && q.warum)
  for (const richtig of [true, false]) {
    const ui = setup(original)
    ui.read('current=1;state=session[current];state.active=true;state.queue=tasks(DATA[current]);state.at=' + q.key + ';render()')
    ui.doc.getElementById('answer').value = richtig ? q.ok[0] : 'qzxqzx'
    ui.click('#act', 'Prüfen')
    if (!richtig) ui.click('#act', q.ok[0])
    const r = ui.read('state.results[step.key]')
    assert.equal(r.first, richtig)
    assert.equal(r.ok, richtig)
    assert.equal(r.assisted, richtig ? null : 'right')
  }
}

// Nachprobe aus den tatsächlichen Ergebnissen der ursprünglichen Aufgaben.
for (const ziel of ['Genus', 'Artikel']) {
  const ui = setup(original)
  ui.read('current=1;state=session[current];state.active=true;state.queue=tasks(DATA[current]);state.at=' +
    queue.find(q => q.phase === 'pruefen' && q.ziel === ziel)?.key + ';render()')
  const q = queue.find(q => q.phase === 'pruefen' && q.ziel === ziel)
  ui.doc.getElementById('answer').value = 'qzxqzx'
  ui.click('#act', 'Prüfen')
  ui.click('#act', q.ok[0])
  const results = Object.fromEntries(queue.filter(q => ['pruefen', 'wortde', 'wortla'].includes(q.phase))
    .map(q => [q.key, { first: true, ok: true }]))
  results[q.key] = ui.read('state.results[step.key]')
  const st = '{queue:tasks(DATA[1]),results:' + JSON.stringify(results) + ',done:true}'
  assert.equal(h.read('learningEvidence(' + st + ', DATA[1]).passed'), false)
  const plan = h.read('correctionPlan(' + st + ', DATA[1])')
  const parallel = q.nachprobe || ds[1].parallel.find(p => p.ziel === ziel)
  assert.ok(parallel && parallel.typ === 'tippen' && parallel.ok.length && parallel.hilfe)
  assert.equal(plan.items.length, 1)
  assert.equal(plan.rest.length, 0)
  for (const key of Object.keys(parallel)) assert.equal(
    JSON.stringify(plan.items[0][key]), JSON.stringify(parallel[key]), key
  )
  assert.equal(plan.items[0].vertiefung, true)
  assert.equal(plan.items[0].key, 'vertiefung-' + q.key)
}

// Unabhängige Blindantworten zu den Änderungen in 1934.
// Bei der Grammatikübung in E3 ist die deutsche Bedeutung mitgegeben.
const valid = h.read('valid')
const blind = {
  'genus-uebung': 'Masculinum der',
  'genus-begruendung': 'Die Einzahl endet hier auf -a.',
  'artikel-uebung': 'eine Hausherrin',
  'artikel-begruendung': 'Die Person wird neu vorgestellt.',
  'artikel-kontrast': 'Die Freunde',
  'genus-pruefung': 'Femininum die',
  'genus-nachprobe': 'Masculinum der',
  'artikel-neu': 'eine Sklavin',
  'artikel-bekannt': 'Der Herr',
  'artikel-plural': 'Freunde',
  'artikel-grund': 'die Familie bekannt',
  'genus-vertiefung': 'Femininum die',
  'artikel-vertiefung': 'Hausherrinnen',
  vergleich: 'Neutrum Femininum'
}
const neu = [...queue, ...ds[1].parallel, ...h.read('tasks(DATA[2])')].filter(q => Object.hasOwn(blind, q.slot))
assert.equal(neu.length, Object.keys(blind).length)
for (const [slot, antwort] of Object.entries(blind)) {
  const q = neu.find(q => q.slot === slot)
  assert.ok(q && valid(antwort, q), slot)
  if (q.typ === 'wahl') {
    assert.equal(q.optionen.filter(x => valid(x, q)).length, 1)
    continue
  }
  assert.ok(q.alternativen.length >= 2)
  for (const x of q.alternativen) assert.ok(!valid(x, q), slot + ' ' + x)
}
for (const [slot, wrong] of Object.entries({
  'artikel-neu': 'die Dienerin', 'artikel-bekannt': 'ein Herr',
  'artikel-plural': 'die Freunde', 'artikel-grund': 'die Familie neu',
  'genus-pruefung': 'Femininum der', 'genus-nachprobe': 'Maskulinum die',
  vergleich: 'Neutrum Neutrum'
})) assert.ok(!valid(wrong, neu.find(q => q.slot === slot)), slot)
console.log('1934 · Eingaben, Hilfen, Nachproben und Blindvergleich OK')

// Gezielter Zusatz zur vollständigen Kombinationstabelle aus R5.
// Nur eines ist fällig. Ein Fehler braucht Zeit und macht das andere nicht fällig.
const F = require('../../unterricht/klasse6/Faelligkeit.js')
const tag = '2026-12-15', morgen = '2026-12-16'
const cfg = { sitzung: { wort: 4, grammatik: 2, sekunden: 90 } }
for (const id of ['Genus', 'Artikel']) {
  const ziele = ds[1].parallel.map(p => ({
    id:p.ziel, art:'grammatik', rang:'C', stufe:2, eingefuehrt:true,
    faellig:p.ziel === id ? tag : morgen
  }))
  const start = F.start(tag, ziele)
  assert.deepEqual(F.plan(start, cfg).map(z => z.id), [id])
  const s = F.buche(start, id, 'fehler', 35 + 30)
  assert.equal(F.plan(s, cfg).length, 0)
  const nachher = F.sitzung(JSON.parse(JSON.stringify(s)), tag)
  assert.deepEqual(F.plan(nachher, cfg).map(z => z.id), [id])
  const treffer = F.buche(start, id, 'frei', 35, {unterricht:true})
  assert.equal(F.plan(treffer, cfg).length, 0)
  assert.equal(treffer.heute.grammatik, 0)
}
console.log('1939 · Genus und Artikel getrennt fällig, Zeit einschließlich Korrektur und Unterrichtstreffer OK')
