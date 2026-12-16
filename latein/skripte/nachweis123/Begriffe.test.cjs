'use strict'
const {test} = require('node:test')
const a = require('node:assert/strict')
const fs = require('node:fs')
const vm = require('node:vm')
const prefix = fs.readFileSync(__dirname + '/R1.test.cjs','utf8').split('function run(')[0]
const {setup,original} = vm.runInThisContext(
  '(function(require,__dirname){' + prefix + ';return {setup,original}})'
)(require,__dirname)
const h = setup(original)
const valid = h.read('valid')
const queue = i => h.read('tasks(DATA[' + i + '])')
const state = (i, overrides={}) => {
  const results = Object.fromEntries(queue(i).filter(q=>['pruefen','wortde','wortla'].includes(q.phase))
    .map(q=>[q.key,{first:true,ok:true}]))
  return '{queue:tasks(DATA['+i+']),results:'+JSON.stringify({...results,...overrides})+',done:true}'
}
function checkFree(i,q) {
  a.equal(q.typ,'tippen')
  a.ok(q.ok.length && q.hilfe && q.warum && q.alternativen.length>=2)
  q.ok.forEach(s=>a.ok(valid(s,q),s))
  q.alternativen.forEach(s=>a.ok(!valid(s,q),s))
  for (const mode of ['frei','hilfe','falsch','offen']) {
    const ui=setup(original)
    ui.read('current='+i+';state=session[current];state.active=true;state.queue=tasks(DATA[current]);state.at='+q.key+';render()')
    ui.doc.getElementById('answer').value=mode==='frei'?q.ok[0]:'qzxqzx'
    ui.click('#act','Prüfen')
    if(mode==='hilfe') ui.click('#act',q.ok[0])
    if(mode==='falsch') ui.click('#act',q.alternativen[0])
    if(mode==='offen') ui.click('#act','Auswahl überspringen')
    const r=ui.read('state.results[step.key]')
    a.equal(r.first,mode==='frei')
    a.equal(r.ok,mode==='frei')
    if(mode!=='frei') {
      const s=state(i,{[q.key]:r})
      a.equal(h.read('learningEvidence('+s+',DATA['+i+']).passed'),false)
      const p=h.read('correctionPlan('+s+',DATA['+i+'])')
      a.equal(p.items.length,1)
      a.equal(p.items[0].ziel,q.ziel)
      a.equal(p.items[0].vertiefung,true)
    }
  }
}
test('E2 · Fachsprache wird vorbereitet und frei nachgewiesen',()=>{
  const qs=queue(1), goal='Fachsprache'
  const checks=qs.filter(q=>q.ziel===goal && q.phase==='pruefen')
  a.ok(checks.length>=3,'Mindestens drei freie Prüfungen fehlen')
  for(const q of checks) {
    const before=qs.slice(0,qs.indexOf(q))
    a.ok(before.some(t=>t.ziel===goal && t.phase==='ueben'),'Übung fehlt')
    a.ok(!before.some(t=>t.beispiel && t.beispiel===q.beispiel),'Beispiel bereits gezeigt')
    checkFree(1,q)
  }
  const p=h.read('DATA[1].parallel').find(x=>x.ziel===goal)
  a.ok(p && p.typ==='tippen' && p.ok.length && p.hilfe && p.warum)
  const s=state(1,{[checks[0].key]:{first:false,ok:true,assisted:'right'}})
  const plan=h.read('correctionPlan('+s+',DATA[1])')
  a.equal(plan.items.length,1)
  a.equal(plan.items[0].beispiel,p.beispiel)
})
test('E3 · Wortvergleich prüft Satzrollen mit eigener Nachprobe',()=>{
  const q=queue(2).find(x=>x.slot==='wortvergleich')
  a.ok(q,'Wortvergleich fehlt')
  for(const [task,correct,incomplete] of [[q,'Artikel Pronomen Endung','Artikel Endung'],[q.nachprobe,'Endung Pronomen Artikel','Endung Artikel']]){
    a.equal(task.beispiel.match(/___/g).length,3)
    a.ok(valid(correct,task))
    a.ok(!valid(incomplete,task))
    for(const bad of task.alternativen)a.ok(!valid(bad,task))
  }
  a.equal(q.ziel,'Satzrollen')
  a.equal(q.phase,'pruefen')
  checkFree(2,q)
  const p=q.nachprobe
  a.ok(p && p.typ==='tippen' && p.ok.length && p.hilfe && p.warum)
  a.notEqual(p.beispiel,q.beispiel)
  p.alternativen.forEach(s=>a.ok(!valid(s,p),s))
  const s=state(2,{[q.key]:{first:false,ok:false,assisted:'skip'}})
  const plan=h.read('correctionPlan('+s+',DATA[2])')
  a.equal(plan.items.length,1)
  a.equal(plan.items[0].beispiel,p.beispiel)
  a.equal(plan.items[0].key,'vertiefung-'+q.key)
})
test('E2 · sechs offene Ziele bleiben unter dem Sofortbudget erhalten',()=>{
  const qs=queue(1)
  const goals=[...new Set(qs.filter(q=>q.phase==='pruefen').map(q=>q.ziel))]
  a.equal(goals.length,6)
  const s='{queue:tasks(DATA[1]),results:{},done:true}'
  const p=h.read('correctionPlan('+s+',DATA[1])')
  a.ok(p.items.filter(q=>q.vertiefung).length<=5)
  a.ok(p.seconds<=300)
  const covered=new Set([...p.items,...p.rest].filter(q=>q.phase==='pruefen').map(q=>q.ziel))
  goals.forEach(g=>a.ok(covered.has(g),'Ziel verloren: '+g))
  a.equal(p.seconds,p.items.reduce((n,q)=>n+(q.vertiefung?35:12),0))
})
test('1939 · Kasus, Numerus und Verbform getrennt fällig',()=>{
  const F=require('../../unterricht/klasse6/Faelligkeit.js')
  const tag='2026-12-15', morgen='2026-12-16'
  const ids=['Kasus','Numerus','Verbform']
  for(const due of [[],...ids.map(id=>[id])]) {
    const s=F.start(tag,ids.map(id=>({id,art:'grammatik',rang:'C',stufe:2,eingefuehrt:true,faellig:due.includes(id)?tag:morgen})))
    a.deepEqual(F.plan(s).map(z=>z.id),due)
    if(due.length) {
      const t=F.buche(s,due[0],'fehler',35+30)
      a.equal(t.heute.sekunden,65)
      a.deepEqual(F.plan(t).map(z=>[z.id,z.vergleich]),[[due[0],true]])
      const v=F.buche(t,due[0],'frei',10)
      a.equal(v.heute.sekunden,75)
      a.deepEqual(F.plan(F.sitzung(v,tag)),[])
      a.deepEqual(F.plan(F.sitzung(v,morgen)).map(z=>z.id).sort(),ids.slice().sort())
      const u=F.buche(s,due[0],'frei',35,{unterricht:true})
      a.equal(u.heute.grammatik,0)
      a.deepEqual(F.plan(u),[])
    }
  }
})

test('Nach Änderungen erneut blind gelöst – klare Trennung von Begriff und Tätigkeit',()=>{
  const qs=queue(1).filter(q=>q.ziel==='Fachsprache')
  const neu=[...qs,...queue(2).filter(q=>['konjugieren','verb-form','wortvergleich'].includes(q.slot))]
  const alle=[...neu,h.read('DATA[1].parallel').find(q=>q.ziel==='Fachsprache'),...neu.map(q=>q.nachprobe).filter(Boolean)]
  const blind=['Kasus und Numerus','Der Numerus','domin a','O','serv us','A O','deklinieren','Zahl Fall',
    'konjugieren','labōrat','Artikel – Personalpronomen – Personalendung','domin ae','O A','deklinieren','Kasus Numerus','konjugieren','clāmant','Personalendung – Personalpronomen – Artikel']
  a.equal(alle.length,blind.length)
  for(const [i,q] of alle.entries()){
    a.ok(valid(blind[i],q),q.slot)
    if(q.typ==='wahl')a.equal(q.optionen.filter(s=>valid(s,q)).length,1)
    else a.ok(q.alternativen.every(s=>!valid(s,q)))
  }
  a.ok(!valid('Deklination',alle[6]))
  a.ok(!valid('Konjugation labōrat',alle[8]))
  a.ok(!valid('konjugieren labōrant',alle[8]))
  a.ok(!valid('Anzahl Artikel',alle[17]))
  a.ok(valid('konjugieren',alle[8])&&valid('laborat',alle[9])&&!valid('laborant',alle[9]))
  a.ok(valid('serv-us',alle[4]))
  a.ok(!valid('ser vus',alle[4]))
})

test('Jede neue Teilfrage erhält bei einem einzelnen Ausfall die passende Nachprobe',()=>{
  for (const i of [1,2]){
    for(const q of queue(i).filter(q=>q.phase==='pruefen'&&(q.nachprobe||q.ziel==='Fachsprache'))){
      const ui=setup(original)
      const st=state(i,{[q.key]:{first:false,ok:false}})
      const p=q.nachprobe||h.read('DATA[1].parallel').find(x=>x.ziel===q.ziel)
      ui.read('current='+i+';state=session[current];state.active=true;Object.assign(state,'+st+');state.done=false;state.at=state.queue.length;render()')
      ui.click('#root','Weiter')
      a.equal(ui.read('step.beispiel'),p.beispiel)
      a.equal(ui.read('step.vertiefung'),true)
      ui.doc.getElementById('answer').value=p.ok[0]
      ui.click('#act','Prüfen')
      a.ok(ui.doc.querySelector('#result .right'))
      a.equal(ui.read('learningEvidence(state,DATA[current]).passed'),false)
      a.equal(ui.read('state.results['+q.key+'].first'),false)
    }
  }
})

test('U8 · eigener Text vor der Erklärung, keine Wertung oder Ablage der Notiz',()=>{
  for(const nachprobe of [false,true])for(const hilfe of [false,true]){
    const ui=setup(original)
    ui.read('current=2;state=session[current];state.active=true;state.queue=tasks(DATA[2]);state.at=46')
    if(nachprobe)ui.read('state.queue[46]={...state.queue[46].nachprobe,key:"test",vertiefung:true}')
    ui.read('render()')
    const get=id=>ui.doc.getElementById(id)
    const q=ui.read('step')
    a.equal(q.selbstvergleich,true)
    const [paar,luecken]=q.beispiel.split(' · ')
    a.ok(paar.includes('→')&&!paar.includes('___'))
    a.equal(get('root').querySelector('.example').textContent,paar)
    a.ok(get('abgleich').textContent.includes(luecken))
    a.ok(!Object.hasOwn(get('abgleich').attrs,'open'))
    const notiz='Probe <b>Gedanke</b>'
    get('erklaerung').value=notiz
    a.equal(ui.read('Object.keys(state.results).length'),0)
    get('abgleich').open=true
    get('answer').value=hilfe?'unbekannt':q.ok[0]
    ui.click('#act','Prüfen')
    if(hilfe){
      a.ok(get('abgleich').textContent.includes(notiz))
      a.equal(get('abgleich').querySelectorAll('b').length,0)
      ui.click('#act',q.ok[0])
    }
    a.ok(get('result').textContent.includes('Geprüfte Fachwörter'))
    a.ok(!ui.read('JSON.stringify(session)').includes(notiz))
    if(!nachprobe)a.equal(ui.read('state.results[step.key].first'),!hilfe)
  }
})
