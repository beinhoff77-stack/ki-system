'use strict'
const a=require('node:assert/strict'),fs=require('node:fs'),{test}=require('node:test')
const src=fs.readFileSync(__dirname+'/R1.test.cjs','utf8').split('const html=original;')[0]
const {setup,run,original}=new Function('require','__dirname',src+';return {setup,run,original}')(require,__dirname)
const start=()=>setup(original.replace('<script>','<script>window.VIA_Tag=()=>"2026-12-16";'))
const home=h=>h.doc.getElementById('home').click()
const enter=(h,i)=>h.doc.querySelectorAll('#list button')[i].click()
const button=h=>h.doc.querySelectorAll('#root button').find(x=>x.textContent.startsWith('Nur offene'))
const next=h=>h.click('#root','Weiter')
const skip=h=>h.click('#act','Weiß ich noch nicht')
const pending=h=>h.read('practiceList(state).length')
function checkBudget(queue,opts={}){
 const w=queue.filter(q=>q.la).length,g=queue.length-w
 a.ok(w<=(opts.wort??15)&&g<=(opts.grammatik??5)&&12*w+35*g<=(opts.sekunden??300))
 a.equal(new Set(queue.map(q=>q.key)).size,queue.length)
}
test('Keine der beiden Seiten von nōn unmittelbar nach der Auflösung. Zwei andere Antworten genügen.',()=>{
 const h=start()
 run(h,0,'pair');enter(h,0)
 const original=h.read('JSON.stringify(originalResult(state))')
 for(let j=0;j<3;j++){
   a.equal(pending(h),2);a.ok(!button(h))
   a.match(h.doc.querySelector('#root').textContent,/vorgemerkt/)
   a.doesNotMatch(h.doc.querySelector('#root').textContent,/nōn/)
   home(h);enter(h,0)
 }
 home(h);enter(h,1);h.click('#root','Etappe beginnen')
 // Erste E2-Aufgabe zeigt nōn noch einmal in der Auswahl.
 for(let i=0;i<3;i++){
   while(!h.btn('#act','Weiß ich noch nicht'))next(h)
   skip(h);home(h);enter(h,1)
   home(h);enter(h,0)
   a.equal(!!button(h),i===2)
   if(i<2){home(h);enter(h,1);next(h)}
 }
 button(h).click()
 a.equal(h.read('step.la'),'nōn')
 a.equal(h.read('step.phase'),'wortde')
 h.doc.getElementById('answer').value='nicht';h.click('#act','Prüfen');next(h)
 a.equal(pending(h),1);a.ok(!button(h))
 a.equal(h.read('JSON.stringify(state.snapshot)'),original)
 h.read('window.VIA_Tag=()=>"2026-12-17"');home(h);enter(h,0)
 button(h).click();a.equal(h.read('step.phase'),'wortla')
})
test('Kein verratener Wortabruf am Ende des Unterrichts, auch bei einem einzigen Ausfall',()=>{
 const h=start()
 let n=0
 for(const d of h.read('DATA')){
   const queue=h.read('tasks')(d)
   for(const x of queue.filter(q=>q.la)){
     const results=Object.fromEntries(queue.map(q=>[q.key,{first:q!==x,ok:q!==x}]))
     h.read('letzteAntworten=[]')
     queue.slice(-2).forEach(h.read('merkeAntwort'))
     const plan=h.read('correctionPlan')({queue,results,done:true},d)
     const leak=queue.slice(-2).some(q=>[q.la,q.beispiel,...q.ok||[]].join(' ').toLowerCase().match(/\p{L}+/gu)?.includes(x.la))
     if(leak){n++;a.equal(plan.items.length,0,x.la);a.equal(plan.rest[0].key,x.key)}
     a.equal(plan.items.length+plan.rest.length,1)
   }
 }
 a.ok(n>=8)
})
test('Alle Aufgabenpaare · keine Wiederholung einer eben gesehenen Lösung beim Rundenwechsel',()=>{
 const h=start(),batch=h.read('practiceBatch'),merken=h.read('merkeAntwort')
 let paare=0
 for(const d of h.read('DATA')){
   const qs=h.read('tasks')(d).filter(q=>q.la||q.phase==='pruefen')
   for(let i=0;i<qs.length;i++)for(const b of qs.slice(i+1)){
     paare++
     const queue=[qs[i],b],practice=Object.fromEntries(queue.map(q=>[q.key,{left:2}]))
     h.read('letzteAntworten=[]')
     const first=batch({queue,practice})
     first.forEach(merken)
     const second=batch({queue:first,snapshot:{queue},practice,focused:true})
     a.equal(second.length,0,'Beide Positionen entweder gerade gelöst oder vorweggenommen')
     a.ok(queue.every(q=>practice[q.key].left===2))
   }
 }
 a.equal(paare,1066)
})
test('E2 · nach 53 pausieren, 54 fortsetzen, vor 61 zuerst zwei andere Aufgaben',()=>{
 const h=start()
 run(h,0,'right');enter(h,1);h.click('#root','Etappe beginnen')
 for(let i=0;i<52;i++){
   if(h.btn('#act','Weiß ich noch nicht'))skip(h)
   next(h)
 }
 a.equal(h.read('step.key'),52);skip(h)
 const vor=h.read('JSON.stringify([state.practice,state.results])')
 h.click('#root','Pause machen');enter(h,1)
 a.equal(h.read('step.key'),53)
 a.equal(h.read('JSON.stringify([state.practice,state.results])'),vor)
 const q=h.read('state.queue')
 a.equal(q.length,67);a.equal(q[57].la,'dominus');a.equal(q[58].la,'familia')
 a.equal(q[60].slot,'artikel-bekannt')
})
test('Alle ausgelassen · Zeit und Platz begrenzen jede Runde, kein Verlust und keine Dauerverdrängung',()=>{
 for(const i of [0,1,2]){
   const h=start()
   for(let j=0;j<i;j++)run(h,j,'right')
   run(h,i,'skip');enter(h,i)
   const total=pending(h),before=h.read('JSON.stringify(originalResult(state))')
   a.equal(total,[24,31,26][i])
   checkBudget(h.read('practiceBatch(state)'))
   for(const opt of [{sekunden:0},{wort:0,grammatik:0},{sekunden:11}]){
     a.equal(h.read('practiceBatch(state,{sitzung:'+JSON.stringify(opt)+'}).length'),0)
   }
   h.read('limits.sitzung={wort:1,grammatik:1,sekunden:35};finish()')
   const seen=new Set()
   for(let k=0;k<2*total&&seen.size<total;k++){
     a.ok(button(h));button(h).click()
     checkBudget(h.read('state.queue'),{wort:1,grammatik:1,sekunden:35})
     seen.add(h.read('step.key'));skip(h);next(h)
     a.equal(pending(h),total)
   }
   a.equal(seen.size,total);a.equal(h.read('JSON.stringify(state.snapshot)'),before)
 }
})
test('Auswahlhilfe während der Übung verrät den Ablenker. Sein Platz bleibt offen.',()=>{
 const h=start()
 run(h,0,'words');enter(h,0)
 // Nur zwei offene Richtungen wählen. Der erste Abruf verrät per Hilfe den zweiten.
 h.read('for(const q of practiceList(state))if(!["labōrāre","sedēre"].includes(q.la))state.practice[q.key].left=0;window.VIA_Tag=()=>"2026-12-17";finish()')
 button(h).click()
 const qs=h.read('state.queue.slice()')
 a.equal(qs[0].la,'labōrāre');a.equal(qs[1].la,'sedēre')
 h.doc.getElementById('answer').value='qzx';h.click('#act','Prüfen')
 a.ok(h.read('state.choice.includes("sedēre")'))
 h.click('#act','Auswahl überspringen');next(h)
 a.ok(h.read('state.done'));a.equal(pending(h),2);a.ok(!button(h))
 a.equal(h.read('state.practice['+qs[1].key+'].left'),1)
})
test('Erneut geöffnete Rückmeldung schützt die Lösung, zählt aber keine neue Antwort',()=>{
 const h=start()
 run(h,0,'pair')
 function dazwischen(n){
   home(h);enter(h,1)
   if(h.btn('#root','Etappe beginnen'))h.click('#root','Etappe beginnen')
   for(let i=0;i<n;i++){
     while(!h.btn('#act','Weiß ich noch nicht'))next(h)
     skip(h);next(h)
   }
   home(h);enter(h,0)
 }
 dazwischen(3);button(h).click()
 h.doc.getElementById('answer').value='nicht';h.click('#act','Prüfen')
 const before=h.read('JSON.stringify(state.practice)')
 dazwischen(2)
 a.match(h.doc.getElementById('result').textContent,/nōn/)
 a.equal(h.read('JSON.stringify(state.practice)'),before)
 next(h);a.equal(pending(h),1);a.ok(!button(h))
 dazwischen(2);a.ok(button(h))
})
test('Gleiche Grammatiklösung unmittelbar nach der Erklärung bleibt vorgemerkt',()=>{
 const h=start()
 const d=h.read('DATA[1]'),queue=h.read('tasks')(d)
 const q=queue[65]
 a.equal(q.ok[0],'deklinieren')
 const results=Object.fromEntries(queue.map(x=>[x.key,{first:x!==q,ok:x!==q}]))
 queue.slice(-2).forEach(h.read('merkeAntwort'))
 const plan=h.read('correctionPlan')({queue,results,done:true},d)
 a.equal(plan.items.length,0);a.equal(plan.rest[0].key,q.key)
})
test('Direkte Nachproben nach Auswahlhilfe · Platz freigeben und jedes zurückgestellte Wort erhalten',()=>{
 let verschoben=0
 for(let i=0;i<3;i++){
   const h=start()
   for(let j=0;j<i;j++)run(h,j,'right')
   enter(h,i);h.click('#root','Etappe beginnen')
   while(!h.btn('#root','Später üben')){
     if(h.btn('#act','Weiß ich noch nicht'))skip(h)
     next(h)
   }
   const geplant=h.read('state.correction.items.length')
   next(h)
   while(!h.read('state.done')){
     a.ok(!h.read('zuNah(step,rueckblick())'))
     if(h.doc.getElementById('answer')){
       h.doc.getElementById('answer').value='qzx';h.click('#act','Prüfen')
       h.click('#act','Auswahl überspringen')
     }else skip(h)
     next(h)
   }
   const {items,rest,seconds}=h.read('state.correction')
   const ids=[...items,...rest].map(q=>q.originalKey??q.key)
   a.equal(new Set(ids).size,ids.length)
   a.equal(ids.length,pending(h))
   a.equal(seconds,items.reduce((s,q)=>s+(q.la?12:35),0))
   verschoben+=geplant-items.length
 }
 a.ok(verschoben>0)
})
