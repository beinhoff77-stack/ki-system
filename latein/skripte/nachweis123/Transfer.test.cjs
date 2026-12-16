'use strict'
const a=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),{test}=require('node:test');const base=fs.readFileSync(path.join(__dirname,'R1.test.cjs'),'utf8').split('const html=original;')[0]
const {setup,original,run}=vm.runInThisContext('(function(require,__dirname){'+base+';return {setup,original,run}})')(require,__dirname)
const F=require('../../unterricht/klasse6/Faelligkeit.js'),copy=x=>JSON.parse(JSON.stringify(x));const html=original.replace('<script>',`<script>window.tag='2026-12-15';window.ms=0;window.VIA_Tag=()=>window.tag;window.VIA_Zeit=()=>window.ms;for(const k of ['localStorage','sessionStorage'])Object.defineProperty(window,k,{get(){throw Error('Speicherung')}});\n`);function start(options={}){const h=setup(html.replace('<script>','<script>window.VIA_Einstellungen='+JSON.stringify(options)+';'));run(h,0,'right');return h};function day(h,d){h.read('window.tag='+JSON.stringify(d));h.read('nav()')}
function answer(h,s){h.doc.getElementById('tagesantwort').value=s;h.click('#root','Prüfen')}
const open=h=>h.doc.getElementById('tagesstart').click()
const home=h=>h.doc.getElementById('home').click()
const weiter=h=>h.click('#root','Weiter')
const status=h=>copy(h.read('tagesstand'))
const gross={wort:21,grammatik:13,sekunden:3000}
function alle(opts={}) {
 const h=start(opts)
 run(h,1,'right');run(h,2,'right')
 return h
}
const blind={
 et:'und',nōn:'nicht',properāre:'sich beeilen',labōrāre:'arbeiten',clāmāre:'rufen',
 sedēre:'sitzen',gaudēre:'sich freuen',dēbēre:'schulden',familia:'Familie',servus:'Sklave',
 serva:'Dienerin',domina:'Herrin',dominus:'Hausherr',amīcus:'Freund',amīca:'Freundin',
 negōtium:'Auftrag',nam:'denn',etiam:'auch',nunc:'jetzt',sed:'aber',ōtium:'Muße',
 'e2-ae':'dominae, domina','e2-i':'amicus amici','e3-et':'gaudent','e1-stamm':'sedē-',
 'e1-gruppe':'ā-Konjugation','e3-neutrum':'negōtia','e2-genus-f':'femininum, die','e2-genus-m':'masculinum, der'
}
test('Drei Fälligkeiten aller 34 Ziele, Kontext ersetzt genau einen Abruf',()=>{
 const h=alle({tag:gross,sitzung:gross})
 const vor=JSON.stringify(h.read('session'))
 a.equal(h.read('tagesplan().length'),0)
 const gesehen=new Set()
 for(const [i,tag] of ['2026-12-16','2026-12-19','2026-12-26'].entries()){
   day(h,tag)
   a.equal(h.read('tagesplan().length'),34)
   open(h)
   for(let n=0;n<34;n++){
     const {z,q}=h.read('tagesfrage')
     const name=h.read('DATA.flatMap(d=>d.words).find(w=>w.id+"/bedeutung"===tagesfrage.z.id)?.la')||z.id
     const transfer=i===2&&name in blind
     a.equal(!!z.transfer,transfer,name)
     a.equal(!!z.satz,i===2&&name.startsWith('e2-artikel-'))
     if(transfer){
       a.ok(!gesehen.has(name));gesehen.add(name)
       a.equal(z.sekunden,z.art==='wort'?25:45)
       a.ok(h.doc.querySelector('#root').textContent.includes(q.frage))
       a.ok(q.hilfe&&q.warum)
       a.equal(h.read('valid')('qzx',q),false)
     }
     const vorher=status(h).ziele
     answer(h,transfer?blind[name]:q.ok[0])
     a.equal(h.read('tagesfrage.ergebnis'),'frei',name);weiter(h)
     const nach=status(h).ziele
     a.deepEqual(nach.filter((x,j)=>x.stufe!==vorher[j].stufe).map(x=>x.id),[z.id])
   }
   a.equal(status(h).anzahl,34*(i+1))
   a.equal(h.read('tagesplan().length'),0);home(h)
 }
 a.equal(gesehen.size,29)
 a.equal(JSON.stringify(h.read('session')),vor)
})
test('Kein Zahlraten aus dem Nomen. Beide Formen müssen zum Prädikat passen',()=>{
 const h=setup(html)
 for(const [id,falsch] of [['e2-ae',['domina dominae','dominae','dominae dominae']],['e2-i',['amici amicus','amicus','amicus amicus']]]){
   const q=h.read('regelKontext')[id]
   for(const s of falsch)a.ok(!h.read('valid')(s,q))
 }
 for(const [la,s] of [['et','auch'],['sed','sondern'],['dēbēre','müssen'],['labōrāre','leiden']]){
   const w=h.read('DATA.flatMap(d=>d.words)').find(w=>w.la===la)
   a.ok(!h.read('valid')(s,h.read('wortImKontext')(w)))
 }
})
function einzeln(h,id){
 day(h,'2026-12-26')
 h.read('for(const z of tagesstand.ziele){if(z.id==='+JSON.stringify(id)+'){z.stufe=3;z.variante=2}else z.faellig="2027-01-01"};nav()')
}
test('Zeitbudget, Takt, offene Ziele, Vergleich ohne Bonus',()=>{
 for(const [id,dauer] of [['W-B1-L01-09/bedeutung',25],['e2-ae',45]]){
   const h=alle({sitzung:{sekunden:dauer-1}})
   einzeln(h,id)
   a.equal(h.read('tagesplan().length'),0)
   h.read('limits.sitzung.sekunden++;nav()')
   a.equal(h.read('tagesplan()[0].transfer'),true)
   h.read('limits.satzTakt=0')
   a.ok(!h.read('tagesplan()[0].transfer'))
   h.read('limits.satzTakt=3;tagesstand.ziele.find(z=>z.variante===2).offen=true')
   a.ok(!h.read('tagesplan()[0].transfer'))
   h.read('tagesstand.ziele.find(z=>z.variante===2).offen=false')
   open(h);answer(h,'qzx');h.click('#root','Meine Antwort war falsch')
   a.equal(h.read('tagesfrage.z.vergleich'),true)
   a.ok(!h.read('tagesfrage.z.transfer'))
   answer(h,h.read('tagesfrage.q.ok[0]'));weiter(h)
   const z=status(h).ziele.find(x=>x.id===id)
   a.equal(z.stufe,2);a.equal(z.faellig,'2026-12-27');a.ok(z.offen)
 }
})
test('Unterrichtstreffer isoliert, nur freie Bedeutungen und höchstens einmal pro Tag',()=>{
 const h=alle(),w=h.read('DATA.flatMap(d=>d.words)')
 day(h,'2026-12-16')
 const init=status(h)
 for(const [d,i,soll] of [[0,12,['nōn']],[1,13,['amīca','et','dominus']],[1,20,['serva']],[1,21,[]],[1,22,['amīcus']],[1,24,[]],[2,10,['gaudēre']],[2,15,['amīca','labōrāre','sedēre']],[2,24,['servus','et','amīcus','properāre']],[2,25,['serva']],[2,26,['amīcus','amīca','labōrāre']]]){
   h.read('tagesstand='+JSON.stringify(init)+';current='+d+';state=session[current]')
   const q=h.read('DATA[current].tasks['+i+']')
   a.equal(q.typ,'tippen');a.equal(q.phase,'pruefen')
   for(const ok of [false,true,true]){
     h.read('tagesbeleg')(q,ok,ok?null:'right')
     const s=status(h)
     a.deepEqual(s.ziele.filter(z=>z.art==='wort'&&z.stufe===2).map(z=>w.find(x=>x.id+'/bedeutung'===z.id).la).sort(),ok?soll.sort():[])
     a.ok(s.ziele.every(z=>z.stufe<=2))
     a.equal(s.anzahl,0);a.deepEqual(s.heute,init.heute)
   }
 }
 day(h,'2026-12-17')
 const vorher=status(h)
 h.read('tagesbeleg(DATA[2].tasks[26],true,null)')
 a.deepEqual(status(h),vorher)
})
test('Freiwilliges Neuüben verändert weder Tagesplan noch Entwurf',()=>{
 for(const mode of ['skip','right']){
   const h=alle()
   day(h,'2026-12-16');open(h)
   h.doc.getElementById('tagesantwort').value='angefangen'
   h.read('window.ms+=4000');home(h)
   const vorher=status(h)
   for(let d=0;d<3;d++){
     h.doc.querySelectorAll('#list button')[d].click()
     h.click('#root','Diese Etappe neu üben');home(h)
     run(h,d,mode)
     a.deepEqual(status(h),vorher)
   }
   open(h)
   a.equal(h.doc.getElementById('tagesantwort').value,'angefangen')
   a.equal(h.read('tagesfrage.ms'),4000)
 }
})
test('Pause vor E3 erhält die ursprünglich begonnene Kurzfrage bei 40 s Rest',()=>{
 const h=start();run(h,1,'right')
 einzeln(h,'e2-artikel-neu')
 h.read('tagesstand.runde.sekunden=260;nav()')
 open(h)
 h.doc.getElementById('tagesantwort').value='eine'
 h.read('window.ms+=5000');home(h);run(h,2,'right')
 a.ok(h.read('satzbereit()'));a.equal(h.read('tagesplan().length'),0)
 open(h);a.equal(h.doc.getElementById('tagesantwort').value,'eine')
 a.ok(!h.read('tagesfrage.z.satz'))
 answer(h,'eine Freundin');weiter(h)
 a.equal(status(h).runde.sekunden,265);a.equal(status(h).runde.grammatik,1)
})
test('Reguläre Frage über Mitternacht zählt am Abgabetag, kein Sofortaufstieg',()=>{
 for(const label of ['Weiter','Meine Antwort war falsch','richtig']){
   const h=start({tag:{wort:1,grammatik:0}})
   day(h,'2026-12-16');open(h)
   const id=h.read('tagesfrage.z.id')
   h.read('window.tag="2026-12-17";window.ms+=7000')
   answer(h,label==='richtig'?h.read('tagesfrage.q.ok[0]'):'qzx')
   h.click('#root',label==='richtig'?'Weiter':label)
   const s=status(h),z=s.ziele.find(x=>x.id===id)
   a.equal(z.versuchAm,'2026-12-17');a.equal(s.heute.wort,1)
   a.equal(s.heute.sekunden,7);a.equal(z.stufe,label==='richtig'?2:1)
   a.equal(h.read('tagesfrage'),null)
 }
})
if(process.argv.includes('--bestand')||process.argv.includes('--auszug')){
 test('Lektion 1 · jedes Kontextwort und alle lateinischen Zielformen aus dem eingeführten Bestand',()=>{
   const json=p=>JSON.parse(fs.readFileSync(p,'utf8'))
   const [buch,f]=process.argv.includes('--auszug')?json(process.argv[process.argv.indexOf('--auszug')+1]):
     [json(__dirname+'/../../bestand/woerter.json'),json(__dirname+'/../../plan/formen_erzeugung/formen_L01-L12.json')]
   const h=setup(html),ws=h.read('DATA.flatMap(d=>d.words)')
   const ids=new Set(ws.map(w=>buch.find(b=>b.id===w.id&&b.stichwort===w.la).lemma_id))
   a.equal(ids.size,21)
   const formen=new Map(f.formen.filter(x=>x.ab_lektion===1&&ids.has(x.lemma_id)).map(x=>[x.form,x.lemma_id]))
   for(const x of f.unveraenderlich)if(ids.has(x.lemma_id))formen.set(x.nennform,x.lemma_id)
   const pruefe=s=>{for(const w of s.toLowerCase().match(/\p{L}+/gu))a.ok(formen.has(w),w)}
   for(const w of ws){
     const q=h.read('wortImKontext')(w)
     a.equal(formen.get(q.form),buch.find(b=>b.id===w.id).lemma_id)
     const latein=q.beispiel.split(' · ').at(-1).replace(/^In der Werkstatt gibt es viel zu tun\. /,'')
     pruefe(latein)
     a.ok(latein.toLowerCase().match(/\p{L}+/gu).includes(q.form))
   }
   for(const [id,q] of Object.entries(h.read('regelKontext'))){
     pruefe(q.beispiel.replace('Zwei Aufgaben warten auf dich. ','').replace(/, (Freund|Sklavin)/,''))
     if(['e2-ae','e2-i','e3-neutrum','e3-et'].includes(id))pruefe(q.ok[0])
   }
 })
}
