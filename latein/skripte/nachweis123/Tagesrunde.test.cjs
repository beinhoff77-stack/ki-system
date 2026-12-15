'use strict'
const a=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),{test}=require('node:test');const base=fs.readFileSync(path.join(__dirname,'R1.test.cjs'),'utf8').split('const html=original;')[0]
const {setup,original,run}=vm.runInThisContext('(function(require,__dirname){'+base+';return {setup,original,run}})')(require,__dirname)
const F=require('../../unterricht/klasse6/Faelligkeit.js'),copy=x=>JSON.parse(JSON.stringify(x));const html=original.replace('<script>',`<script>window.tag='2026-12-15';window.ms=0;window.VIA_Tag=()=>window.tag;window.VIA_Zeit=()=>window.ms;for(const k of ['localStorage','sessionStorage'])Object.defineProperty(window,k,{get(){throw Error('Speicherung')}});\n`);function start(options={}){const h=setup(html.replace('<script>','<script>window.VIA_Einstellungen='+JSON.stringify(options)+';'));run(h,0,'right');return h};function day(h,d){h.read('window.tag='+JSON.stringify(d));h.read('nav()')}
function answer(h,s){h.doc.getElementById('tagesantwort').value=s;h.click('#root','Prüfen')}
test('Planer im HTML entspricht Faelligkeit.js',()=>{const src=fs.readFileSync(require.resolve('../../unterricht/klasse6/Faelligkeit.js'),'utf8').split("if (typeof module")[0].trim();a.ok(original.includes(src),'Planercode fehlt oder weicht ab')})
test('Tagesrunde nach echter E1, Zeit, Korrektur und Tagesgrenzen',()=>{
 const h=start(),first=JSON.stringify(h.read('session'));a.equal(h.doc.getElementById('tagesstart'),null);day(h,'2026-12-16')
 const state=()=>copy(h.read('tagesstand')),initial=state(),opts=copy(h.read('window.VIA_Einstellungen||{}')),expected=F.plan(initial,opts)
 a.equal(expected.filter(z=>z.art==='wort').length,8);a.ok(expected.filter(z=>z.art==='wort').every(z=>z.id.endsWith('/bedeutung')));a.equal(expected.filter(z=>z.art==='grammatik').length,2)
 h.doc.getElementById('tagesstart').click();h.read('window.ms=12000');answer(h,'qzxqzx');h.read('window.ms=18000');h.click('#root','Weiter')
 a.equal(state().runde.sekunden,18);a.equal(state().runde.wort+state().runde.grammatik,1)
 for(let n=0;h.doc.getElementById('tagesantwort');n++){a.ok(n<30);h.read('window.ms+=12000');answer(h,h.read('tagesfrage.q.ok[0]'));h.click('#root','Weiter')}
 a.equal(state().runde.wort+state().runde.grammatik,10);h.read('nav()');a.equal(h.doc.getElementById('tagesstart'),null);a.equal(JSON.stringify(h.read('session')),first); const booked=state();h.read('nav()');a.deepEqual(state(),booked);day(h,'2026-12-17');a.deepEqual(state().runde,{wort:0,grammatik:0,sekunden:0});a.equal(JSON.stringify(h.read('session')),first)
})

function open(h){h.doc.getElementById('tagesstart').click()}
function solve(h){answer(h,h.read('tagesfrage.q.ok[0]'));h.click('#root','Weiter')}
const status=h=>copy(h.read('tagesstand'))
const due=h=>copy(h.read('tagesplan()'))
const count=b=>b.wort+b.grammatik
test('E1–3 ohne Auffüllen, 21 Bedeutungen und 6 Teilziele, beide Pilotgrenzen',()=>{
 const h=start({sitzung:{wort:2,grammatik:1},tag:{wort:3,grammatik:2}})
 run(h,1,'right');run(h,2,'right')
 const initial=status(h)
 a.equal(initial.ziele.length,27)
 a.ok(initial.ziele.every(z=>z.stufe===1&&z.eingefuehrt))
 a.equal(initial.anzahl,0);a.equal(due(h).length,0)
 day(h,'2026-12-29')
 for(const n of [3,2]){
   a.equal(due(h).length,n===3?3:0)
   open(h)
   for(let j=0;j<n;j++)solve(h)
   a.equal(h.doc.getElementById('tagesantwort'),null)
   h.click('#root','Zur Übersicht')
 }
 a.deepEqual(status(h).heute,{wort:3,grammatik:2,sekunden:0})
 a.equal(h.doc.getElementById('tagesstart'),null)
 a.equal(status(h).ziele.filter(z=>z.stufe===1).length,22)
 day(h,'2026-12-30');a.equal(due(h).length,3)
})
test('Pause im Menü, ausgeblendete Seite, Korrektur und Ende per Etappen',()=>{
 const h=start({tag:{sekunden:31}})
 day(h,'2026-12-16');open(h)
 h.doc.getElementById('tagesantwort').value='Entwurf'
 h.read('window.ms=4000');h.doc.getElementById('home').click()
 h.read('window.ms=90000');open(h)
 a.equal(h.doc.getElementById('tagesantwort').value,'Entwurf')
 h.read('window.ms+=8000;document.hidden=true;tageszeit(false);window.ms+=80000;document.hidden=false;tageszeit(true)')
 answer(h,h.read('tagesfrage.q.ok[0]'))
 h.read('window.ms+=8000');h.doc.getElementById('home').click()
 a.equal(status(h).heute.sekunden,20);a.equal(status(h).anzahl,1)
 a.equal(h.doc.getElementById('tagesstart'),null)
 h.read('nav()');a.equal(status(h).anzahl,1)
})
test('Nur fällige Bedeutungen aus der freien Übersetzung, kein Extra-Platz',()=>{
 const h=start();run(h,1,'right');day(h,'2026-12-16')
 const vorher=status(h);run(h,2,'right')
 const nachher=status(h)
 const la=h.read('DATA.flatMap(d=>d.words)')
 const w=z=>la.find(x=>x.id+'/bedeutung'===z.id)?.la
 const erwartet=['amīca','amīcus','et','labōrāre','properāre','sedēre','servus'].sort()
 a.deepEqual(nachher.ziele.filter(z=>z.stufe===2).map(w).sort(),erwartet)
 a.deepEqual(nachher.heute,vorher.heute)
 a.ok(due(h).every(z=>!erwartet.includes(w(z))))
 a.ok(nachher.ziele.filter(z=>z.art==='grammatik').every(z=>z.stufe===1))
 a.equal(nachher.ziele.find(z=>w(z)==='sed').stufe,1)
})
test('Auslassen, Auswahl und Nachprobe sind kein freier Tageserfolg',()=>{
 for(const mode of ['skip','nonsense']){
   const h=setup(html);run(h,0,mode)
   a.equal(status(h).ziele.length,10)
   a.ok(status(h).ziele.every(z=>z.offen&&z.stufe===0))
   a.equal(due(h).length,0)
   day(h,'2026-12-16')
   h.doc.querySelectorAll('#list button')[0].click()
   h.doc.querySelectorAll('#root button').find(x=>x.textContent.startsWith('Nur offene')).click()
   h.doc.getElementById('home').click();run(h,0,'right',true)
   a.equal(due(h).length,10)
   a.ok(status(h).ziele.every(z=>z.stufe===0))
 }
})
test('Falsche Antwort nur nach Bestätigung, Vergleich ohne Aufstieg, morgen erneut',()=>{
 for(const art of ['wort','grammatik']){
   const h=start({sitzung:art==='wort'?{grammatik:0}:{wort:0}})
   day(h,'2026-12-16');open(h)
   const id=h.read('tagesfrage.z.id'),beispiel=h.read('tagesfrage.q.beispiel')
   answer(h,'qzxqzx');h.click('#root','Meine Antwort war falsch')
   a.equal(h.read('tagesfrage.z.id'),id)
   a.notEqual(h.read('tagesfrage.q.beispiel'),beispiel)
   solve(h)
   const z=status(h).ziele.find(z=>z.id===id)
   a.equal(z.vergleichErgebnis,'frei');a.equal(z.stufe,1);a.equal(z.offen,true)
   a.equal(z.faellig,'2026-12-17');a.equal(status(h).heute[art],2)
   day(h,'2026-12-17');a.equal(due(h)[0].id,id)
 }
})
test('Unsicher, übersprungen und nicht erkannt steigen nicht auf',()=>{
 for(const kind of ['unsicher','skip','unbekannt']){
   const h=start()
   day(h,'2026-12-16');open(h)
   const id=h.read('tagesfrage.z.id')
   if(kind==='skip')h.click('#root','Weiß ich noch nicht')
   else answer(h,kind==='unsicher'?h.read('tagesfrage.q.ok[0]'):'qzxqzx')
   h.click('#root',kind==='unsicher'?'Richtig, aber unsicher':'Weiter')
   const z=status(h).ziele.find(z=>z.id===id)
   a.equal(z.stufe,1);a.equal(z.offen,true);a.ok(!z.fehlerfolge)
   a.equal(z.vergleichAm,null);a.ok(!due(h).some(z=>z.id===id))
 }
})
test('Blindlösungen, freie Ausgangsaufgaben und eingeführte Wörter der Varianten',()=>{
 const h=setup(html),regeln=copy(h.read('tagesregeln')),ds=copy(h.read('DATA'))
 const expected=['dēbē','clāmā','ē-Konjugation','ā-Konjugation','amīcae','dominae','amīcī','servī','negōtia','ōtia','clāmant','sedent']
 for(const r of regeln){
   for(const i of r.aufgaben){
     const q=ds[r.etappe-1].tasks[i]
     a.equal(q.phase,'pruefen');a.equal(q.typ,'tippen')
   }
   const bekannt=ds.slice(0,r.etappe).flatMap(d=>d.words.map(w=>w.la))
   a.notEqual(r.varianten[0].beispiel,r.varianten[1].beispiel)
   for(const q of r.varianten){
     const answer=expected.shift()
     a.ok(h.read('valid('+JSON.stringify(answer)+','+JSON.stringify(q)+')'),answer)
     for(const wort of q.beispiel.toLowerCase().replace(/\((einzahl|mehrzahl|freizeit)\)/g,'').match(/\p{L}+/gu)||[])a.ok(bekannt.includes(wort),wort)
   }
 }
 a.equal(expected.length,0)
})
test('Über Mitternacht bleibt ein Vergleich Übung des Vortags, auch nach der Auflösung',()=>{
 for(const mittenImFeedback of [true,false]){
   const h=start()
   day(h,'2026-12-16');open(h)
   const id=h.read('tagesfrage.z.id')
   answer(h,'qzxqzx');h.click('#root','Meine Antwort war falsch')
   a.equal(h.read('tagesfrage.z.vergleich'),true)
   if(mittenImFeedback)answer(h,h.read('tagesfrage.q.ok[0]'))
   h.read("window.tag='2026-12-17';window.ms+=30000")
   if(!mittenImFeedback)answer(h,h.read('tagesfrage.q.ok[0]'))
   h.click('#root','Weiter')
   const s=status(h),z=s.ziele.find(z=>z.id===id)
   a.equal(s.tag,'2026-12-17');a.equal(s.heute.sekunden,0)
   a.equal(z.versuchAm,'2026-12-16');a.equal(z.fehlerfolge,1)
   a.equal(h.read('tagesfrage.z.id'),id);a.equal(h.read('tagesfrage.z.vergleich'),false)
 }
})
test('Mehrere Aufgaben eines Teilziels, erster Fehlversuch bleibt offen',()=>{
 const code=base.replace("if(mode==='skip' ||", "if((mode==='einmal'&&q.beispiel==='properāre'&&q.phase==='pruefen'&&!q.retry)||mode==='skip'||")
 const runner=vm.runInThisContext('(function(require,__dirname){'+code+';return run})')(require,__dirname)
 const h=setup(html)
 runner(h,0,'einmal')
 const z=status(h).ziele.find(x=>x.id==='e1-stamm')
 a.equal(z.stufe,0);a.equal(z.offen,true)
 a.equal(status(h).ziele.filter(x=>x.stufe===1).length,9)
})
test('Alle zwölf Grammatikvarianten durch die Tagesrunde spielen',()=>{
 const h=start({sitzung:{wort:0,grammatik:6},tag:{wort:0,grammatik:6}})
 run(h,1,'right');run(h,2,'right')
 const beispiele=new Set()
 for(const tag of ['2026-12-16','2026-12-19']){
   day(h,tag);open(h)
   for(let i=0;i<6;i++){
     beispiele.add(h.read('tagesfrage.z.id+":"+tagesfrage.q.beispiel'))
     solve(h)
   }
   a.equal(status(h).heute.grammatik,6)
   a.equal(h.doc.getElementById('tagesantwort'),null)
 }
 a.equal(beispiele.size,12)
})
test('Pausierter Entwurf vom Vortag erzeugt keinen Versuch und belastet den neuen Tag nicht',()=>{
 const h=start();day(h,'2026-12-16');open(h)
 h.doc.getElementById('tagesantwort').value='Entwurf'
 h.read('window.ms=30000');h.doc.getElementById('home').click()
 day(h,'2026-12-17')
 a.equal(status(h).anzahl,0);a.equal(status(h).heute.sekunden,0)
 a.equal(due(h).length,10);open(h)
 a.equal(h.doc.getElementById('tagesantwort').value,'')
})
test('Eine begonnene Antwort darf überziehen, dann keine weitere Aufgabe',()=>{
 const h=start({tag:{sekunden:15}})
 day(h,'2026-12-16');open(h)
 h.read('window.ms=20000');answer(h,h.read('tagesfrage.q.ok[0]'))
 h.read('window.ms+=6000');h.click('#root','Weiter')
 a.equal(status(h).heute.sekunden,26);a.equal(count(status(h).heute),1)
 a.equal(h.doc.getElementById('tagesantwort'),null)
 h.click('#root','Zur Übersicht');a.equal(h.doc.getElementById('tagesstart'),null)
 day(h,'2026-12-17');a.equal(due(h).length,1)
})
if(process.argv.includes('--bestand')||process.argv.includes('--auszug')){
 test('Alle Varianten mit der richtigen Grundform und L1-Form verbinden',()=>{
   const json=p=>JSON.parse(fs.readFileSync(p,'utf8'))
   const [buch,f]=process.argv.includes('--auszug')?json(process.argv[process.argv.indexOf('--auszug')+1]):
     [json(__dirname+'/../../bestand/woerter.json'),json(__dirname+'/../../plan/formen_erzeugung/formen_L01-L12.json')]
   const h=setup(html),ds=copy(h.read('DATA'))
   for(const r of h.read('tagesregeln'))for(const v of r.varianten){
     const w=ds.slice(0,r.etappe).flatMap(d=>d.words).find(w=>v.beispiel.includes(w.la)&&w.la!=='et')
     const lemma=f.lemmata.find(x=>x.wort_id===w.id)
     a.equal(lemma.lemma_id,buch.find(x=>x.id===w.id).lemma_id)
     const formen=f.formen.filter(x=>x.lemma_id===lemma.lemma_id&&x.ab_lektion===1)
     if(r.id==='e1-stamm')a.equal(formen.find(x=>x.bestimmung_struktur.modus==='Infinitiv').segmentiert.split('-')[0],v.ok[0])
     else if(r.id==='e1-gruppe')a.equal(lemma.klasse,v.ok[0])
     else a.ok(formen.some(x=>x.form===v.ok[0]),v.beispiel)
   }
 })
}
