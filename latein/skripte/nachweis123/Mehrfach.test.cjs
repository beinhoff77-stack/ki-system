'use strict'
const assert = require('node:assert/strict')
const fs = require('node:fs')
const vm = require('node:vm')
const prefix = fs.readFileSync(__dirname + '/R1.test.cjs', 'utf8').split('function run(')[0]
const { setup, original } = vm.runInThisContext(
  '(function(require,__dirname){' + prefix + ';return {setup,original}})'
)(require, __dirname)
const ui = setup(original)
const read = ui.read
const plain = x => JSON.parse(JSON.stringify(x))
const cfg = {sitzung:{wort:20,grammatik:20,sekunden:2000},dauer:{wort:12,grammatik:35}}
function fixture(stage) {
  const queue = read('tasks(DATA['+stage+'])')
  const required = queue.filter(q => ['pruefen','wortde','wortla'].includes(q.phase))
  const results = Object.fromEntries(required.map(q => [q.key,{first:true,ok:true}]))
  return {queue,required,results,stage}
}
function plan(f, config=cfg) {
  return plain(read('correctionPlan(' + JSON.stringify(f) + ',DATA['+f.stage+'],'+JSON.stringify(config)+')'))
}
function miss(f, qs) {
  for (const q of qs) f.results[q.key] = {first:false,ok:false,assisted:'right'}
}
function coverage(p, missed) {
  const counts = new Map(missed.map(q=>[q.key,0]))
  for (const q of p.items) {
    const key = q.vertiefung ? q.originalKey : q.key
    assert.ok(counts.has(key), 'Unbekannter Ursprung '+key)
    counts.set(key,counts.get(key)+1)
    if(q.vertiefung) assert.equal(q.key,'vertiefung-'+key)
  }
  for (const q of p.rest) {
    assert.ok(counts.has(q.key),'Unbekannter Rest '+q.key)
    assert.deepEqual(q,plain(missed.find(m=>m.key===q.key)))
    counts.set(q.key,counts.get(q.key)+1)
  }
  for (const [key,n] of counts) assert.equal(n,1,'Abdeckung '+key)
}
for (const stage of [0,1,2]) {
  const f=fixture(stage)
  miss(f,f.required)
  const p=plan(f)
  coverage(p,f.required)
  const seen=new Set()
  for(const q of p.items) {
    const id=JSON.stringify([q.frage,q.beispiel])
    assert.ok(!seen.has(id),'Doppelte Nachprobe '+id)
    seen.add(id)
  }
  for(const config of [
    {sitzung:{wort:0,grammatik:0,sekunden:0}},
    {sitzung:{wort:1,grammatik:1,sekunden:35},dauer:cfg.dauer}
  ]) {
    const limited=plan(f,config)
    coverage(limited,f.required)
    assert.ok(limited.seconds<=config.sitzung.sekunden)
    if(!config.sitzung.sekunden) assert.equal(limited.items.length,0)
  }
  // Aufschub über die echte Oberfläche mit ausschließlich falschen Antworten.
  const surface=setup(original)
  surface.read('current='+stage+';state=session[current];state.active=true;state.queue=tasks(DATA[current]);state.results='+JSON.stringify(f.results)+';state.at=state.queue.length;evaluate()')
  if(surface.btn('#act','Später üben')) surface.click('#act','Später üben')
  else {
    assert.ok(surface.btn('#root','Später üben') || surface.btn('#act','Später üben'),'Aufschub fehlt')
    surface.click('#root','Später üben')
  }
  const deferred=plain(surface.read('state.correction'))
  assert.equal(deferred.items.length,0)
  coverage(deferred,f.required)
  assert.equal(surface.read('learningEvidence(state,DATA[current]).passed'),false)
}
// E2 Fachsprache: vier verschiedene Prüfungen desselben Ziels.
{
  const f=fixture(1)
  const qs=f.required.filter(q=>q.phase==='pruefen' && q.ziel==='Fachsprache')
  assert.equal(qs.length,4)
  miss(f,qs)
  const p=plan(f,{...cfg,sitzung:{wort:0,grammatik:2,sekunden:70}})
  coverage(p,qs)
  assert.equal(p.items.length,2)
  assert.equal(p.rest.length,2)
  // Bei knappem Budget erhält jedes Regelziel zuerst eine Nachprobe.
  const other=f.required.find(q=>q.phase==='pruefen' && q.ziel!=='Fachsprache' && q.nachprobe)
  if(other) {
    miss(f,[other])
    const mixed=plan(f,{...cfg,sitzung:{wort:0,grammatik:2,sekunden:70}})
    coverage(mixed,[...qs,other])
    assert.equal(new Set(mixed.items.map(q=>q.ziel)).size,2)
  }
}
// Synthetisch gleiche Frage und gleiches Beispiel dürfen nur einmal erscheinen.
{
  const f=fixture(1)
  const qs=f.required.filter(q=>q.phase==='pruefen' && q.ziel==='Fachsprache').slice(0,2)
  const shared={ziel:'Fachsprache',frage:'Gemeinsame Frage',beispiel:'Beispiel',ok:['Antwort']}
  for(const q of qs) q.nachprobe={...shared}
  miss(f,qs)
  const p=plan(f)
  coverage(p,qs)
  assert.ok(p.items.filter(q=>q.frage===shared.frage && q.beispiel===shared.beispiel).length<=1)
}
// Nachprobe und Pause dürfen den ursprünglichen Erstversuch nicht aufwerten.
{
  const f=fixture(2)
  const q=f.required.find(q=>q.phase==='pruefen')
  miss(f,[q])
  f.done=true
  f.queue.push({...q,key:'vertiefung-'+q.key,vertiefung:true,retry:true})
  f.results['vertiefung-'+q.key]={first:true,ok:true,vertiefung:true}
  const evidence=()=>read('learningEvidence('+JSON.stringify(f)+',DATA[2]).passed')
  assert.equal(evidence(),false)
  assert.equal(evidence(),false)
}
console.log('Mehrfachkorrektur und Aufschub OK')
// Pause und Rückkehr über die Etappenübersicht behalten Ergebnisse und Position.
for (const stage of [1,2]) {
  const surface=setup(original)
  const f=fixture(stage)
  const q=f.required.find(q=>q.phase==='pruefen')
  miss(f,[q])
  const pause=f.queue.findIndex(q=>q.phase==='pause')
  assert.ok(pause>=0)
  surface.read('current='+stage+';state=session[current];state.active=true;state.queue=tasks(DATA[current]);state.results='+JSON.stringify(f.results)+';state.at='+pause+';render()')
  const before=plain(surface.read('state.results'))
  surface.click('#root','Pause machen')
  surface.doc.querySelectorAll('#list button')[stage].click()
  assert.equal(surface.read('state.at'),pause+1)
  assert.deepEqual(plain(surface.read('state.results')),before)
  surface.click('#root','Weiter')
  assert.equal(surface.read('state.at'),pause+2)
  assert.deepEqual(plain(surface.read('state.results')),before)
}

// Unabhängig gelöste Nachproben, nach gezielter Überarbeitung nochmals blind gelöst.
const blind={
 "1-8": "zu springen",
 "1-9": "sedēre und clāmāre",
 "1-10": "clāmā",
 "1-11": "sedē",
 "1-12": "nicht sitzen",
 "1-13": "nōn clāmāre",
 "1-14": "posse",
 "1-17": "ē-Konjugation",
 "2-7": "Nominativ",
 "2-8": "domina und servus",
 "2-9": "dominae",
 "2-10": "amīcae",
 "2-11": "dominī",
 "2-12": "amīcī",
 "2-13": "die Sklavin und der Freund",
 "2-16": "femininum die",
 "2-17": "maskulinum der",
 "2-20": "eine Freundin",
 "2-21": "die Sklavin",
 "2-22": "Herrinnen",
 "2-24": "der Freund bekannt",
 "2-28": "domin ae",
 "2-29": "o a",
 "2-30": "deklinieren",
 "2-32": "Kasus Numerus",
 "3-8": "negōtia",
 "3-9": "ōtium · domina",
 "3-10": "sie rufen",
 "3-11": "clāmant",
 "3-28": "konjugieren",
 "3-12": "amīcus amīcī – die Freunde",
 "3-13": "Properat sedent die Herrinnen",
 "3-14": "Personalendung – Personalpronomen – Artikel",
 "3-15": "Der Freund sitzt, aber die Herrinnen eilen",
 "3-23": "sedent",
 "3-24": "Die Freundin und die Sklavin freuen sich",
 "3-25": "der Herr",
 "3-26": "Der Sklave sagt: Die Herrin ruft",
 "3-27": "Neutrum Femininum die"
}
// Blindantworten, umgekehrte Rollen und unvollständige Lösungen.
{
 const queue=fixture(2).queue
 const valid=read('valid')
 for(const [at,antwort,fehler] of [
  [21,'properat – eilt',['eilt properat','properat','amīca die Freundin']],
  [39,'dominae domina – die Herrinnen',['dominae','dominae Herrinnen','die Herrinnen dominae','sedent sitzen']],
  [45,'sedet clāmant – die Sklavinnen',['clāmant sedet die Sklavinnen','sedet clāmant','sedet servae die Sklavinnen']]
 ]){
  const q=queue[at-1]
  assert.equal(q.typ,at===21?'wahl':'tippen')
  assert.equal(q.phase,at===21?'ueben':'pruefen')
  assert.equal(q.ziel,'Satzrollen')
  for(const s of [' – ',' / ',' ', ', '])assert.ok(valid(antwort.replace(' – ',s),q),antwort)
  for(const wrong of [...fehler,...q.alternativen])assert.ok(!valid(wrong,q),wrong)
 }
 const s=queue[48]
 assert.equal(s.beispiel,'Labōrat amīca, sed amīcae sedent.')
 assert.equal(s.nachprobe.beispiel,'Amīcus sedet, sed properant dominae.')
 for(const v of ['arbeitet','schuftet','leidet','müht sich ab','strengt sich an','plagt sich']){
   assert.ok(valid('Die Freundin '+v+', aber die Freundinnen sitzen.',s))
 }
 for(const q of [s,s.nachprobe])for(const a of q.alternativen)assert.ok(!valid(a,q))
 const p=queue[38].nachprobe
 assert.ok(valid('amicus amici die Freunde',p))
 for(const s of ['amīcī','Freunde amīcī','amīcī die Freunde',...p.alternativen])assert.ok(!valid(s,p),s)
}
let checks=0, pairs=0
for(const stage of [0,1,2]){
 const f=fixture(stage),rules=f.required.filter(q=>q.phase==='pruefen')
 const data=read('DATA['+stage+']')
 const all=fixture(stage)
 miss(all,rules)
 const complete=plan(all)
 assert.equal(complete.items.length,rules.length)
 assert.equal(complete.rest.length,0)
 const firstWave=complete.items.slice(0,new Set(rules.map(q=>q.ziel)).size)
 assert.equal(new Set(firstWave.map(q=>q.ziel)).size,firstWave.length)
 for(let i=0;i<rules.length;i++){
   const q=rules[i]
   const index=data.tasks.findIndex(x=>x.ok===q.ok)
   const id=(stage+1)+'-'+index
   const p=complete.items.find(x=>x.originalKey===q.key)
   assert.equal(p.ziel,q.ziel)
   assert.equal(p.typ,'tippen')
   assert.notEqual(p.beispiel,q.beispiel,id)
   assert.ok(read('valid')(blind[id],p),id)
   for(const s of p.alternativen)assert.ok(!read('valid')(s,p),id+' '+s)
   assert.equal(new Set([p.ok[0],...p.alternativen].map(read('norm'))).size,1+p.alternativen.length)
   checks++
   for(const other of rules.slice(i+1)){
     const two=fixture(stage)
     miss(two,[q,other])
     for(const slots of [0,1,2]){
       const limited=plan(two,{sitzung:{grammatik:slots,sekunden:70}})
       coverage(limited,[q,other])
       assert.equal(limited.items.length,slots)
     }
     pairs++
   }
 }
 // Alle Nachproben als Klickpfad mit großzügigem Testbudget, nie als Erst- oder Tageserfolg.
 const surface=setup(original.replace('<script>','<script>window.VIA_Einstellungen='+JSON.stringify(cfg)+';'))
 surface.read('current='+stage+';state=session[current];state.active=true;state.queue=tasks(DATA[current]);state.results='+JSON.stringify(all.results)+';state.at=state.queue.length;evaluate()')
 const initial=plain(surface.read('tagesstand'))
 surface.click('#root','Weiter')
 for(const probe of complete.items){
   const originalQuestion=rules.find(x=>x.key===probe.originalKey)
   const id=(stage+1)+'-'+data.tasks.findIndex(x=>x.ok===originalQuestion.ok)
   assert.equal(surface.read('step.key'),probe.key)
   surface.doc.getElementById('answer').value=blind[id]
   surface.click('#act','Prüfen')
   assert.ok(surface.doc.querySelector('#result .right'),id)
   surface.doc.getElementById('home').click()
   surface.doc.querySelectorAll('#list button')[stage].click()
   assert.equal(surface.read('step.key'),probe.key)
   assert.equal(surface.read('state.results[step.originalKey].first'),false)
   surface.click('#root','Weiter')
 }
 assert.deepEqual(plain(surface.read('tagesstand')),initial)
 assert.equal(surface.read('learningEvidence(state,DATA[current]).open.length'),rules.length)
 assert.equal(surface.read('learningEvidence(state,DATA[current]).passed'),false)
}
assert.equal(checks,39)
assert.equal(pairs,255)
console.log(checks+' Blindlösungen und '+pairs+' Aufgabenpaare bei 0/1/2 Plätzen OK')

{
 const q=fixture(2).queue,valid=read('valid')
 for(const [item,n] of [[q[22],24],[q[48],24],[q[48].nachprobe,60]]){
   assert.equal(new Set(item.ok).size,n)
   for(const s of item.ok)assert.ok(valid(s,item))
   for(const s of item.alternativen)assert.ok(!valid(s,item))
 }
 assert.ok(valid('Die Sklaven mühen sich ab.',q[22]))
 assert.ok(valid('Die Freundin arbeitet, aber die Freundinnen sitzen da.',q[48]))
 assert.ok(!valid('Die Freundin arbeitet, aber die Freundinnen sitzt da.',q[48]))
}
