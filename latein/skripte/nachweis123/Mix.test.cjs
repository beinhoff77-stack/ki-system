'use strict'
// Struktur und Fälligkeit des Mischblocks, ohne Netz oder Speicherung.
const assert = require('node:assert/strict')
const fs = require('node:fs')
const vm = require('node:vm')
const prefix = fs.readFileSync(__dirname+'/R1.test.cjs','utf8').split('function run(')[0]
const {setup,original} = vm.runInThisContext(
  '(function(require,__dirname){'+prefix+';return {setup,original}})'
)(require,__dirname)
const h=setup(original)
const queue=h.read('tasks(DATA[2])')
const data=h.read('DATA[2]')
const mix=queue.filter(q=>q.mix!=null)
assert.deepEqual(Array.from(mix,q=>q.mix),[1,2,3])
for (const q of mix) {
  assert.ok(q.beispiel && typeof q.beispiel==='string')
  assert.ok(q.beispiel.split(/\n/).some(s=>/[a-zāēīōū].*[.!?]/i.test(s)))
}
const latin=mix.map(q=>q.beispiel).join('\n')
assert.ok((latin.match(/[.!?]/g)||[]).length>=5)
for (const w of ['nam','sed','etiam']) assert.match(latin,new RegExp('\\b'+w+'\\b','i'))
const transfer=queue.find(q=>q.slot==='mix-transfer')
assert.ok(transfer)
assert.equal(transfer.typ,'tippen')
assert.equal(transfer.phase,'ueben')
assert.ok(!queue.some(q=>q.retry))
assert.ok(queue.length===57,'Erwartet 57 Schritte vor Nachproben')
const pause=queue.findIndex(q=>q.phase==='pause')
assert.ok(pause>=0 && queue.length-pause-1<=30,'Zu viele Schritte nach Pause')
const firstMix=queue.findIndex(q=>q.mix!=null)
assert.equal(new Set(queue.slice(0,firstMix).filter(q=>q.phase==='karte').map(q=>q.x.id)).size,data.words.length)
const positions=mix.map(q=>queue.indexOf(q))
assert.ok(positions[1]===positions[0]+1 && positions[2]===positions[1]+1,'Mischblock muss zusammenhängend sein')
assert.ok(positions[0]>pause)
// Der freie Transfer darf die Nachweiswertung nicht verändern.
const results=Object.fromEntries(queue.filter(q=>['pruefen','wortde','wortla'].includes(q.phase))
  .map(q=>[q.key,{first:true,ok:true}]))
const evidence=r=>h.read('learningEvidence({queue:tasks(DATA[2]),results:'+JSON.stringify(r)+',done:true},DATA[2]).passed')
assert.equal(evidence(results),true)
assert.equal(evidence({...results,[transfer.key]:{first:false,ok:false}}),true)
const F=require('../../unterricht/klasse6/Faelligkeit.js')
const tag='2026-12-15', morgen='2026-12-16'
const ids=['amīca/bedeutung','amīca/plural','verb/zahl','nunc/bedeutung']
const goals=ids.map(id=>({id,art:id==='verb/zahl'?'grammatik':'wort',rang:'C',stufe:2,eingefuehrt:true,faellig:tag}))
for (const n of [0,1,4]) {
  const start=F.start(tag,goals.map((z,i)=>({...z,faellig:i<n?tag:morgen})))
  assert.deepEqual(F.plan(start).map(z=>z.id).sort(),ids.slice(0,n).sort())
}
const start=F.start(tag,goals)
assert.equal(F.plan(start,{sitzung:{wort:2,grammatik:0,sekunden:24}}).length,2)
assert.equal(F.plan(start,{sitzung:{wort:4,sekunden:11}}).length,0)
assert.equal(F.plan(start,{tag:{wort:1,grammatik:0}}).length,1)
for (const id of ids) {
  const booked=F.buche(start,id,'frei',0,{unterricht:true})
  assert.deepEqual(F.plan(booked).map(z=>z.id).sort(),ids.filter(x=>x!==id).sort())
  assert.deepEqual(booked.heute,start.heute)
  assert.deepEqual(booked.ziele.filter(z=>z.id!==id),start.ziele.filter(z=>z.id!==id))
}
const corrected=F.buche(start,ids[0],'fehler',12+30)
assert.equal(corrected.heute.sekunden,42)
assert.equal(F.plan(corrected,{sitzung:{sekunden:53}}).length,0)
// Nach einem Fehler einschließlich Korrektur passt kein weiterer Regelabruf.
const mixed=F.start(tag,[{...goals[2],id:'regel1'},{...goals[2],id:'regel2'}])
const after=F.buche(mixed,'regel1','fehler',35+40)
assert.equal(after.heute.sekunden,75)
assert.equal(F.plan(after,{sitzung:{sekunden:106}}).length,0)
assert.ok(F.plan(F.sitzung(after,morgen)).some(z=>z.id==='regel1'))
const hit=F.buche(start,'amīca/bedeutung','fehler',0,{unterricht:true})
assert.deepEqual(hit.ziele.slice(1),start.ziele.slice(1))
console.log('E3 · Mischblock, Transfer und Teilziele OK')

// Tatsächliche Aufgaben und Hilfswege. Der erste freie Versuch allein ist kein
// Beleg dafür, welchem Wort oder welcher Form ein Fehler zuzuschreiben ist.
const valid=h.read('valid')
const aufgaben=[transfer,...mix]
const blind=['Jetzt arbeiten die Freundinnen.',
  'Eine Herrin arbeitet, aber ein Herr sitzt. Auch ein Freund sitzt.',
  'Die Herrin ruft. Nam',
  'Jetzt freut sich die Herrin. Denn auch der Herr arbeitet, aber der Freund sitzt.']
assert.ok(valid('Nun strengen sich die Freundinnen an.',transfer))
assert.ok(!valid('Nun strengen sich die Freundinnen.',transfer))
assert.ok(!valid('Jetzt arbeitet die Freundin.',transfer))
assert.ok(!valid('Jetzt sitzen die Freundinnen.',transfer))
assert.ok(!valid('Die Herrin ruft. Sed',mix[1]))
assert.ok(valid('Die Hausherrin schreit. Nam',mix[1]))
assert.equal(mix[1].rueckblick,mix[0].beispiel)
assert.equal(mix[2].rueckblick,mix.slice(0,2).map(q=>q.beispiel).join(' '))
const open=q=>{
  const ui=setup(original)
  ui.read('current=2;state=session[2];state.active=true;state.queue=tasks(DATA[2]);state.at='+q.key+';render()')
  return ui
}
function input(ui,q,x){
  if(q.typ==='wahl')return ui.click('#act',x)
  ui.doc.getElementById('answer').value=x
  ui.click('#act','Prüfen')
}
for(const [i,q] of aufgaben.entries()){
  const ui=open(q)
  assert.equal(q.phase,'ueben')
  assert.ok(valid(blind[i],q))
  input(ui,q,blind[i])
  assert.ok(ui.doc.querySelector('#result .right'))
  assert.equal(ui.doc.getElementById('teil0'),null)
  assert.equal(ui.read('Object.keys(state.results).length'),0)
  const wrong=q.alternativen||q.optionen.filter(v=>!valid(v,q))
  assert.equal(wrong.length,q.unterschied.length)
  for(const [j,x] of wrong.entries()){
    const z=open(q)
    if(q.typ==='tippen'){
      input(z,q,'?')
      assert.equal(z.doc.getElementById('teil0'),null)
      assert.ok(!z.doc.querySelector('#root').textContent.includes(q.unterschied[j]))
    }
    z.click('#act',x)
    assert.ok(z.doc.getElementById('result').textContent.includes(q.unterschied[j]))
    assert.equal(z.read('Object.keys(state.results).length'),0)
  }
}
for(const mode of ['auslassen','mit Hilfe']){
  const z=open(transfer)
  if(mode==='auslassen')z.click('#act','Weiß ich noch nicht')
  else{input(z,transfer,'?');z.click('#act',transfer.ok[0])}
  const before=z.read('JSON.stringify([state.results,state.at,state.aids,state.practice])')
  for(const [i,x] of ['nunc','amīcae','labōrant'].entries()){
    const q=transfer.teilfragen[i]
    assert.equal(q.ok,x)
    const sel='#teil'+i
    z.click(sel,q.wahl.find(v=>v!==x))
    assert.match(z.doc.querySelector(sel).textContent,/Schau noch einmal/)
    z.click(sel,x)
    assert.match(z.doc.querySelector(sel).textContent,/Richtig/)
  }
  assert.equal(z.read('JSON.stringify([state.results,state.at,state.aids,state.practice])'),before)
  z.click('#result','Weiter')
  assert.equal(z.read('step.phase'),'pause')
}
console.log('Mix · Eingaben, getrennte Hinweise, freiwillige Teilfragen und unveränderte Wertung OK')
