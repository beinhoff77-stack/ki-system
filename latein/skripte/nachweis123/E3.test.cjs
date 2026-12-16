'use strict'
const assert = require('node:assert/strict')
const fs = require('node:fs')
const vm = require('node:vm')
const prefix = fs.readFileSync(__dirname + '/R1.test.cjs', 'utf8').split('function run(')[0]
const { setup, original } = vm.runInThisContext(
  '(function(require,__dirname){' + prefix + ';return {setup,original}})'
)(require, __dirname)
const h = setup(original)
const data = h.read('DATA[2]')
const queue = h.read('tasks(DATA[2])')
const valid = h.read('valid')
const goals = ['Gemeinsames Subjekt', 'Wörtliche Rede']

for (const ziel of goals) {
  const checks = queue.filter(q => q.phase === 'pruefen' && q.ziel === ziel)
  assert.equal(checks.length, 2, ziel + ': zwei freie Prüfungen fehlen')
  const parallel = data.parallel.filter(q => q.ziel === ziel)
  assert.equal(parallel.length, 1, ziel + ': eigene Nachprobe fehlt')
  for (const q of [...checks, ...parallel]) {
    assert.equal(q.typ, 'tippen')
    assert.ok(q.ok.length && q.hilfe && q.warum && q.alternativen.length >= 2)
    for (const a of q.ok) assert.ok(valid(a, q))
    for (const a of q.alternativen) assert.ok(!valid(a, q), ziel + ': ' + a)
  }
  for (const q of checks) {
    for (const mode of ['frei', 'falsch', 'hilfe', 'offen']) {
      const ui = setup(original)
      ui.read('current=2;state=session[current];state.active=true;state.queue=tasks(DATA[current]);state.at=' + q.key + ';render()')
      ui.doc.getElementById('answer').value = mode === 'frei' ? q.ok[0] : 'qzxqzx'
      ui.click('#act', 'Prüfen')
      if (mode === 'offen') ui.click('#act', 'Auswahl überspringen')
      if (mode === 'falsch') ui.click('#act', q.alternativen[0])
      if (mode === 'hilfe') ui.click('#act', q.ok[0])
      const result = ui.read('state.results[step.key]')
      assert.equal(result.first, mode === 'frei')
      assert.equal(result.ok, mode === 'frei')
      if (mode === 'hilfe') assert.equal(result.assisted, 'right')
      if (mode === 'falsch') assert.equal(result.assisted, 'wrong')
      if (mode === 'offen') assert.equal(result.assisted, 'skip')
    }
  }
  const q = checks[0], ui = setup(original)
  ui.read('current=2;state=session[current];state.active=true;state.queue=tasks(DATA[current]);state.at=' + q.key + ';render()')
  ui.click('#act', 'Weiß ich noch nicht')
  const result = ui.read('state.results[step.key]')
  const results = Object.fromEntries(queue.filter(x => ['pruefen','wortde','wortla'].includes(x.phase))
    .map(x => [x.key, {first:true,ok:true}]))
  results[q.key] = result
  const state = '{queue:tasks(DATA[2]),results:' + JSON.stringify(results) + ',done:true}'
  assert.equal(h.read('learningEvidence(' + state + ',DATA[2]).passed'), false)
  const plan = h.read('correctionPlan(' + state + ',DATA[2])')
  assert.equal(plan.items.length, 1)
  assert.equal(plan.items[0].ziel, ziel)
  assert.equal(plan.items[0].vertiefung, true)
  assert.equal(plan.items[0].beispiel, (q.nachprobe||parallel[0]).beispiel)
  const after = JSON.stringify({...results, ['vertiefung-' + q.key]:{first:true,ok:true,vertiefung:true}})
  assert.equal(h.read('learningEvidence({queue:tasks(DATA[2]),results:' + after + ',done:true},DATA[2]).passed'), false)
}

// Vollständiges Auslassen, Standarddeckel und Korrekturzeiten.
const plan = h.read('correctionPlan({queue:tasks(DATA[2]),results:{},done:true},DATA[2])')
assert.equal(plan.items.length, 15)
assert.equal(plan.items.filter(x => x.vertiefung).length, 5)
assert.equal(plan.items.filter(x => x.la).length, 10)
assert.equal(plan.rest.filter(x=>x.la).length, 2)
assert.equal(plan.rest.filter(x=>!x.la).length, 8)
assert.equal(plan.seconds, 5*35 + 10*12)
const capped = h.read('correctionPlan({queue:tasks(DATA[2]),results:{},done:true},DATA[2],{sitzung:{wort:1,grammatik:1,sekunden:47}})')
assert.equal(capped.items.length, 2)
assert.equal(capped.seconds, 47)
assert.ok(capped.rest.length > 0)

const F = require('../../unterricht/klasse6/Faelligkeit.js')
const tag = '2026-12-15', morgen = '2026-12-16'
const cfg = {sitzung:{wort:1,grammatik:2,sekunden:82}}
for (const id of goals) {
  const other = goals.find(x => x !== id)
  const start = F.start(tag, [
    {id,art:'grammatik',rang:'C',stufe:2,eingefuehrt:true,faellig:tag},
    {id:other,art:'grammatik',rang:'C',stufe:2,eingefuehrt:true,faellig:morgen},
    {id:'Wort',art:'wort',rang:'C',stufe:2,eingefuehrt:true,faellig:tag}
  ])
  assert.deepEqual(F.plan(start,cfg).map(z => z.id).sort(), [id,'Wort'].sort())
  const s = F.buche(start,id,'fehler',35+30)
  assert.equal(s.heute.sekunden, 65)
  assert.deepEqual(F.plan(s,cfg).map(z => z.id), ['Wort'])
  const next = F.sitzung(s,morgen)
  assert.ok(F.plan(next,cfg).some(z => z.id === id))
  const free = F.buche(start,id,'frei',35,{unterricht:true})
  assert.ok(!F.plan(free,cfg).some(z => z.id === id))
  assert.equal(free.heute.grammatik, 0)
}
console.log('E3 · Freie Prüfungen, Hilfe, Nachproben und Fälligkeit OK')

// Antworten aus der unabhängigen Blindlösung, ohne Lösungslisten erhoben.
const blind = {
  'satz-gefuehrt': 'Die Sklaven arbeiten.',
  'subjekt-form': 'clāmant',
  'subjekt-grund': 'Kongruenz',
  'rede-rolle': 'die Hausherrin',
  'rede-satz': 'sagt',
  'subjekt-pruefung': 'gaudent',
  'subjekt-uebersetzung': 'Der Sklave und der Freund eilen.',
  'rede-pruefung': 'die Sklavin',
  'rede-uebersetzung': 'Der Freund sagt: „Die Freundin arbeitet.“',
  'subjekt-nachprobe': 'Die Freundin und die Sklavin freuen sich.',
  'rede-nachprobe': 'Der Sklave sagt: „Die Hausherrin ruft.“'
}
const aufgabe = slot => [...queue, ...data.parallel].find(q => q.slot === slot)
for (const [slot, answer] of Object.entries(blind)) {
  const q = aufgabe(slot)
  assert.ok(q && valid(answer, q), slot)
  assert.ok(q.alternativen.every(x => !valid(x, q)))
}
for (const q of queue.filter(x => goals.includes(x.ziel) && x.phase === 'pruefen')) {
  const i = queue.indexOf(q)
  assert.ok(queue.slice(0,i).some(t => t.x?.title === q.ziel))
  assert.ok(queue.slice(0,i).some(t => t.ziel === q.ziel && t.phase === 'ueben'))
  assert.ok(!queue.slice(0,i).some(t => JSON.stringify(t).includes(q.beispiel)))
}
const rede = aufgabe('rede-uebersetzung')
assert.doesNotMatch(rede.frage, /sagt/i)
for (const s of ['Der Freund sagt die Freundin arbeitet', 'Der Freund sagt : „Die Freundin leidet.“'])
  assert.ok(valid(s, rede), s)
for (const s of ['Der Freund: „Die Freundin arbeitet.“', 'Die Freundin sagt: „Der Freund arbeitet.“',
  'Der Freund sagt: „Die Freundin arbeitet nicht.“', 'Der Freund sagt: „Die Freundinnen arbeiten.“'])
  assert.ok(!valid(s, rede), s)
assert.ok(!valid('gaudet', aufgabe('subjekt-pruefung')))
assert.ok(!valid('Der Sklave und der Freund beeilt sich.', aufgabe('subjekt-uebersetzung')))
assert.ok(!valid('der Hausherr', aufgabe('rede-pruefung')))
console.log('G3S · 11 Blindantworten und gezielte Gegenproben OK')
assert.ok(valid('Der Freund sagt: ‚Die Freundin arbeitet.‘', rede))
for (const q of [rede, aufgabe('rede-nachprobe')]) assert.match(q.frage, /Beginne mit dem Sprecher/)
assert.match(data.lessons.find(l => l.title === 'Wörtliche Rede').body, /Sprecherangabe/)

// G2F/G4F · Keine Hilfen aus dem Prüfbeispiel, kein zusätzlicher Schritt.
const genus = aufgabe('genus-frei')
const vergleich = aufgabe('vergleich')
const satz = aufgabe('satz-gefuehrt')
assert.equal(queue.length,55)
assert.ok(queue.indexOf(vergleich)<queue.indexOf(genus))
assert.ok(queue.indexOf(genus)>queue.findIndex(x=>x.phase==='pause'))
assert.ok(queue.findIndex(x=>x.phase==='regel'&&x.x.body.includes('Neutrum'))<queue.indexOf(vergleich))
assert.ok(queue.findIndex(x=>x.phase==='regel'&&x.x.body.includes('Prädikat'))<queue.indexOf(satz))
assert.equal(satz.beispiel,'Amīca sedet. Labōrant servī.')
assert.ok(valid('Die Diener arbeiten.',satz))
assert.ok(!valid('Die Freundin arbeitet.',satz))
assert.ok(!valid('Der Sklave arbeitet.',satz))
assert.ok(satz.warum.includes('Subjekt')&&satz.warum.includes('Prädikat'))
assert.match(vergleich.beispiel,/die Freizeit/)
assert.equal(vergleich.phase,'ueben')
assert.equal(genus.phase,'pruefen')
const reg = h.read("tagesregeln.find(r=>r.id==='e3-genus-n')")
const fragen=[vergleich,genus,genus.nachprobe,...reg.varianten]
const loesungen=['Neutrum Femininum','Neutrum Neutrum das','Neutrum Femininum die',
  'Neutrum Femininum die','Neutrum Neutrum das','Neutrum Femininum die']
assert.equal(fragen.length,loesungen.length)
for(const [i,q] of fragen.entries()){
  const antwort=loesungen[i]
  for(const zeichen of [' ',' / ','|','–',' — ', ', '])assert.ok(valid(antwort.replaceAll(' ',zeichen),q),q.beispiel)
  assert.ok(!valid('Femininum Neutrum die',q))
  if(i===0)continue
  assert.doesNotMatch(q.beispiel,/\b(die|das|der|Femininum|Neutrum)\b/i)
  assert.ok(!valid(antwort.split(' ').slice(0,2).join(' '),q))
  assert.ok(!valid(antwort.endsWith('das')?'Neutrum Femininum die':'Neutrum Neutrum das',q))
  for(const falsch of q.alternativen||[])assert.ok(!valid(falsch,q))
}
console.log('E3 · Freier Genusvergleich, Artikel, Trennzeichen und Satzrollen OK')

// G3f und G4j. Die Reihenfolge ist Teil der Aufgabe.
const paar=aufgabe('nunc'), rueck=queue[13], erneut=data.parallel.find(x=>x.ziel==='Neutrum')
const erste=h.read('tasks(DATA[1])')[14], zweite=queue[3]
for(const [q,antwort,unpassend] of [
  [erste,'amīcī','amīcus'],
  [zweite,'negōtia','negōtium'],
  [paar,'Nunc properat. Nunc properant.','Nunc properant. Nunc properat.'],
  [rueck,'amīcus · negōtium','amīcī negōtia'],
  [erneut,'ōtium · domina','ōtia dominae']
]){
  assert.equal(q.typ,'tippen')
  assert.ok(valid(antwort,q)&&valid(h.read('norm')(antwort),q),antwort)
  assert.ok(!valid(unpassend,q))
  for(const falsch of q.alternativen)assert.ok(!valid(falsch,q))
}
assert.equal(paar.phase,'ueben')
for(const q of [rueck,erneut]){
  assert.equal(q.phase,'pruefen')
  assert.match(q.frage,/Nominativ/)
  assert.ok(!valid(q.ok[0].split(' ')[0],q))
}
console.log('G3f, G4j und beide Pluralübungen mit unbekannten Antworten OK')
// Keine vollständige Musterantwort in der direkten Vorgängerkarte.
for(const [i,at] of [[1,15],[1,21],[2,4]]){
 const folge=h.read('tasks(DATA['+i+'])')
 const davor=Object.values(folge[at-2].x).join(' ').toLowerCase()
 assert.ok(!davor.includes(folge[at-1].ok[0].toLowerCase()))
}
assert.ok(!valid('properat properant',paar))
assert.ok(!valid('Nunc properat. Nunc properat.',paar))
