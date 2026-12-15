'use strict'
// 1932 · Prüft die tatsächlich spielbare Folge einschließlich der Auswahlhilfen.
// Anwendung = fachlich zugeordnete Tätigkeit. Bloße Erwähnung reicht nicht.
const assert=require('node:assert/strict'), fs=require('node:fs'), vm=require('node:vm')
const prefix=fs.readFileSync(__dirname+'/R1.test.cjs','utf8').split('function run(')[0]
const {setup,original}=vm.runInThisContext('(function(require,__dirname){'+prefix+';return {setup,original}})')(require,__dirname)
const {read,doc,click}=setup(original)
const ds=read('DATA'), queues=read('DATA.map(tasks)')
const uses=[
 {sedēre:3,clāmāre:2,properāre:'proper',labōrāre:4,gaudēre:6,dēbēre:'debere',et:6,nōn:7},
 {amīca:0,familia:1,domina:2,amīcus:4,dominus:5,servus:6,serva:6},
 {negōtium:0,ōtium:1,nunc:'nunc',sed:'sed',nam:6,etiam:'sed'}
]
const forms=new Map(),known=new Set()
for(const [i,d] of ds.entries())for(const {la} of d.words){
 forms.set(la,la)
 if(i===0&&la.endsWith('re')){
   const stem=la.slice(0,-2)
   forms.set(stem,la)
   for(const end of ['t','nt'])forms.set(stem.normalize('NFD').replace(/\u0304$/,'').normalize('NFC')+end,la)
 }
 if(i===1)forms.set(la.endsWith('us')?la.slice(0,-2)+'ī':la+'e',la)
 if(i===2&&la.endsWith('um'))forms.set(la.slice(0,-2)+'a',la)
}
const at=(a,p)=>{const xs=a.flatMap((q,j)=>p(q)?[j]:[]);assert.equal(xs.length,1,'Nicht eindeutig: '+p+' → '+xs);return xs[0]}
for(const [i,d] of ds.entries()){
 const a=queues[i],e='E'+(i+1)
 assert.equal(a.filter(q=>q.phase==='pause').length,i>0?1:0)
 assert.equal(a.length,d.words.length*3+d.tasks.length+d.lessons.length+(i>0?1:0))
 for(const l of d.lessons)at(a,q=>q.phase==='regel'&&q.x===l)
 for(const t of d.tasks)at(a,q=>q.ok===t.ok)
 let n=0
 for(const [j,q] of a.entries()){
   if(q.phase==='karte'){
     assert.equal(q.index,n++);assert.ok(q.x.de&&q.x.szene);known.add(q.x.la)
   }
   const texts=q.x?Object.values(q.x):[q.beispiel,q.frage,q.hilfe,q.warum,...q.optionen||[],...q.ok||[],...q.alternativen||[]]
   for(const s of texts.flat())for(const token of String(s).toLowerCase().match(/\p{L}+/gu)||[]){
     if(forms.has(token))assert.ok(known.has(forms.get(token)),e+' Schritt '+(j+1)+' Vorgriff '+token)
   }
 }
 assert.equal(n,d.words.length)
 console.log(e,'Karte / Anwendung / Deutsch / Latein (Schritt)')
 for(const {la} of d.words){
   const id=uses[i][la],t=typeof id==='string'?d.tasks.find(x=>x.slot===id):d.tasks[id]
   assert.equal(t.phase,'ueben')
   if(['nam','sed','etiam'].includes(la)){
     const tokens=t.beispiel.toLowerCase().match(/\p{L}+/gu)||[]
     assert.ok(tokens.includes(la),e+' Mischtext ohne '+la)
   }
   const c=at(a,q=>q.phase==='karte'&&q.x.la===la),u=at(a,q=>q.ok===t.ok)
   const de=at(a,q=>q.la===la&&q.phase==='wortde'),lt=at(a,q=>q.la===la&&q.phase==='wortla')
   const steps=[c,u,de,lt].map(x=>x+1)
   console.log(la,...steps)
   assert.ok(c<u&&u<de&&de<lt,e+' Reihenfolge '+la+' '+steps)
   // Pilot-Gegenprobe gegen unmittelbares Abschreiben, keine Tagesquote
   assert.ok(a.slice(u+1,de).filter(q=>q.phase!=='pause').length>=2,e+' zu dicht: '+la)
   assert.ok(a.slice(de+1,lt).filter(q=>q.phase!=='pause').length>=2,e+' Rückrichtung zu dicht: '+la)
 }
}
assert.equal(known.size,21)
for(const i of [1,2]){
read('session[0].done=true;session[1].done='+(i===2)+';start('+i+')')
click('#root','Etappe beginnen')
const pause=at(queues[i],q=>q.phase==='pause')
read('state.at='+pause+';render()')
click('#root','Pause machen')
doc.querySelectorAll('#list button')[i].click()
assert.equal(read('step.phase'),'pause')
click('#root','Weiter')
assert.equal(read('state.at'),pause+1)
assert.equal(read('Object.keys(state.results).length'),0)
console.log('E'+(i+1)+' Pause und Rückkehr ohne Wertung OK')
}
// Auch dazwischen liegende Aufgaben und Ersatzoptionen können die Antwort zeigen.
const contrasts=read('contrasts')
for(const a of queues)for(const [j,q] of a.entries())if(q.la){
 for(const x of a.slice(0,j).filter(x=>x.phase!=='pause').slice(-2)){
   // Erst am Etappenende sind die Nachproben sichtbar. Alle sichtbaren Hilfen bleiben im Test.
   const {nachprobe,...shown}=x
   const visible=JSON.stringify(shown).toLowerCase().match(/\p{L}+/gu)||[]
   if(x.phase==='wortla')visible.push(...contrasts[x.la])
   assert.ok(!visible.includes(q.la),'Unmittelbarer Hinweis auf '+q.la+' vor Schritt '+(j+1))
 }
}
// 1939 · Simulation mit den tatsächlichen Teilzielen des Pakets.
// Fälligkeit und Rang synthetisch. Keine Fortschrittsdaten und kein UI-Nachweis.
const F=require('../../unterricht/klasse6/Faelligkeit.js')
const day='2026-12-15'
const pool=[]
for(const [i,d] of ds.entries()){
 for(const w of d.words)pool.push({id:w.id+'/bedeutung',art:'wort'})
 for(const p of d.parallel)pool.push({id:'E'+(i+1)+'/'+p.ziel,art:'grammatik'})
}
const limits={sitzung:{wort:3,grammatik:2,sekunden:106},tag:{wort:4,grammatik:3,sekunden:153}}
function stand(w,g){
 const n={wort:w,grammatik:g}
 return F.start(day,pool.map(z=>({...z,rang:'C',eingefuehrt:true,stufe:2,
   faellig:n[z.art]-->0?day:'2026-12-16'})))
}
function spiele(s,extra=0){
 for(let z;(z=F.plan(s,limits)[0]);)s=F.buche(s,z.id,'frei',z.sekunden+extra)
 return s
}
for(const [w,g] of [[0,0],[0,1],[2,0],[1,2],[3,2],[21,9]]){
 const s=spiele(stand(w,g))
 assert.equal(s.runde.wort,Math.min(w,3))
 assert.equal(s.runde.grammatik,Math.min(g,2))
 assert.equal(s.ziele.filter(z=>z.faellig===day).length,w+g-s.anzahl)
}
const full=stand(21,9)
const next=spiele(F.sitzung(JSON.parse(JSON.stringify(spiele(full))),day))
assert.deepEqual(next.heute,{wort:4,grammatik:3,sekunden:153})
assert.equal(next.ziele.filter(z=>z.faellig===day).length,23)
// Korrekturzeit verbraucht das gemeinsame Budget. Keine neue Aufgabe anbrechen.
const longer=spiele(stand(0,9),40)
assert.equal(longer.runde.grammatik,1)
assert.equal(longer.runde.sekunden,75)
const hit=F.plan(full,limits)[0]
const used=F.buche(full,hit.id,'frei',12,{unterricht:true})
assert.ok(!F.plan(used,limits).some(z=>z.id===hit.id))
assert.deepEqual(used.heute,full.heute)
console.log('1939 Simulation 21 Wort- und 9 Regelziele: kein Auffüllen, Zeit, Tagesrest und Unterrichtstreffer OK')
