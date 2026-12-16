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
test('E1–3 ohne Auffüllen, 21 Bedeutungen und 13 Teilziele, beide Pilotgrenzen',()=>{
 const h=start({sitzung:{wort:2,grammatik:1},tag:{wort:3,grammatik:2}})
 run(h,1,'right');run(h,2,'right')
 const initial=status(h)
 a.equal(initial.ziele.length,34)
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
 a.equal(status(h).ziele.filter(z=>z.stufe===1).length,29)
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
 const erwartet=['amīca','amīcus','et','gaudēre','labōrāre','properāre','sedēre','serva','servus'].sort()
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
   const ziele=status(h).ziele
   a.equal(ziele.length,10)
   a.ok(ziele.every(z=>z.stufe===0&&z.faellig<='2026-12-16'))
   const blockiert=ziele.filter(z=>!due(h).some(y=>y.id===z.id))
   const ids=mode==='skip'?['12','15','23']:['09','12','15','16','17']
   a.deepEqual(blockiert.map(z=>z.id).sort(),ids.map(id=>'W-B1-L01-'+id+'/bedeutung'))
   open(h);solve(h);solve(h)
   a.equal(due(h).length,8)
   a.ok(blockiert.every(z=>due(h).some(y=>y.id===z.id)||status(h).ziele.find(y=>y.id===z.id).erfolgAm==='2026-12-16'))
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
     if(q.form){a.ok(q.beispiel.includes(q.form));continue}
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
test('Die ersten zwei Varianten aller 13 Grammatikziele durch die Tagesrunde spielen',()=>{
 const h=start({sitzung:{wort:0,grammatik:13,sekunden:500},tag:{wort:0,grammatik:13,sekunden:500}})
 run(h,1,'right');run(h,2,'right')
 const beispiele=new Set()
 for(const tag of ['2026-12-16','2026-12-19']){
   day(h,tag);open(h)
   for(let i=0;i<13;i++){
     beispiele.add(h.read('tagesfrage.z.id+":"+tagesfrage.q.beispiel'))
     solve(h)
   }
   a.equal(status(h).heute.grammatik,13)
   a.equal(h.doc.getElementById('tagesantwort'),null)
 }
 a.equal(beispiele.size,26)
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
   for(const r of h.read('tagesregeln'))for(const v of [...r.varianten,...(r.satz?[r.satz]:[])]){
     if(v.form){
       const noun=f.formen.find(x=>x.form===v.form&&x.ab_lektion===1&&x.bestimmung_struktur.kasus==='nom')
       a.ok(noun,v.form)
       const wort=ds[r.etappe-1].words.find(w=>buch.some(x=>x.id===w.id&&x.lemma_id===noun.lemma_id))
       a.ok(wort,v.form)
       const {genus,numerus}=noun.bestimmung_struktur
       a.equal(numerus,r.id==='e2-artikel-plural'?'pl':'sg')
       if(r.id==='e3-genus-n'){
         a.equal(genus,'n')
         a.equal(buch.find(x=>x.id===wort.id).genus,'n')
         a.ok(['ōtium','negōtium'].includes(v.form))
         const bedeutung=v.beispiel.match(/\((Aufgabe|Geschäft|Muße)\)/)?.[1]
         a.ok(bedeutung&&wort.ok.includes(bedeutung))
         a.ok(buch.find(x=>x.id===wort.id).buch_deutsch.includes(bedeutung))
         a.equal(v.ok[0],bedeutung==='Geschäft'?'Neutrum Neutrum das':'Neutrum Femininum die')
       }
       if(r.id.startsWith('e2-genus-')){
         a.equal(genus,r.id.slice(-1))
         a.equal(v.ok[0],genus==='m'?'Maskulinum der':'Femininum die')
       }
       if(v.verb){
         const verb=f.formen.find(x=>x.ab_lektion===1&&x.form===v.verb)
         a.ok(verb,v.verb)
         a.ok(ds[0].words.some(w=>buch.some(x=>x.id===w.id&&x.lemma_id===verb.lemma_id)))
         const m=verb.bestimmung_struktur
         a.deepEqual([m.person,m.numerus,m.tempus,m.modus,m.genus_verbi],[3,numerus,'Präsens','Indikativ','Aktiv'])
         a.equal(v.beispiel.toLowerCase(),v.form+' '+v.verb+'.')
       }
       continue
     }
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

const ids=['e2-genus-f','e2-genus-m','e2-artikel-neu','e2-artikel-bekannt','e2-artikel-plural','e2-artikel-grund']
const indices=[16,17,20,21,22,24]
test('Sechs getrennte E2-Ziele und Aufgaben',()=>{
 const h=setup(html)
 for(let j=0;j<ids.length;j++){
   const r=h.read('tagesregeln.find(r=>r.id==='+JSON.stringify(ids[j])+')')
   a.ok(r,ids[j]);a.equal(r.etappe,2);a.ok(r.aufgaben.includes(indices[j]))
   const q=h.read('DATA[1].tasks['+indices[j]+']')
   a.equal(q.phase,'pruefen');a.equal(q.typ,'tippen')
   a.equal(h.read('tagesregeln.filter(r=>r.etappe===2&&r.aufgaben.includes('+indices[j]+')).length'),1)
 }
})
for(let j=0;j<ids.length;j++)for(const mode of ['skip','hilfe']){
 test(ids[j]+' bleibt nach '+mode+' allein offen',()=>{
   const condition="q.phase==='pruefen'&&!q.retry&&q.ok===read('DATA[current].tasks["+indices[j]+"].ok')"
   const intervention=mode==='skip'?'skip.click();':'doc.getElementById(\'answer\').value=\'qzxqzx\';click(\'#act\',\'Prüfen\');click(\'#act\',q.ok[0]);'
   const code=base.replace("if(mode==='skip' ||", "if("+condition+"){"+intervention+"} else if(mode==='skip' ||")
   const runner=vm.runInThisContext('(function(require,__dirname){'+code+';return run})')(require,__dirname)
   const h=start({sitzung:{wort:30,grammatik:20,sekunden:1000},tag:{wort:30,grammatik:20,sekunden:1000}})
   day(h,'2026-12-16')
   runner(h,1,'right')
   const zs=status(h).ziele.filter(z=>ids.includes(z.id))
   a.equal(zs.length,6)
   for(const z of zs){
     a.equal(z.stufe,z.id===ids[j]?0:1,z.id)
     a.equal(z.offen,z.id===ids[j],z.id)
   }

   day(h,'2026-12-17')
   a.ok(due(h).some(z=>z.id===ids[j]))
   // Allein dieses Ziel fällig stellen. Ohne freie Antwort blieben die Geschwister unabhängig.
   h.read('for(const z of tagesstand.ziele)if(z.id!=='+JSON.stringify(ids[j])+')z.faellig="2026-12-21";nav()')
   const siblings=()=>status(h).ziele.filter(z=>z.id!==ids[j])
   const before=siblings()
   open(h)
   a.equal(h.read('tagesfrage.z.id'),ids[j])
   solve(h)
   a.equal(status(h).ziele.find(z=>z.id===ids[j]).stufe,1)
   a.deepEqual(siblings(),before)
 })
}
test('Nachprobe hebt den Fehler nicht auf und Geschwister bleiben getrennt',()=>{
 const h=start({sitzung:{wort:0,grammatik:20},tag:{wort:0,grammatik:20}})
 run(h,1,'right')
 day(h,'2026-12-19')
 h.doc.getElementById('tagesstart').click()
 for(let n=0;h.read('tagesfrage.z.id')!==ids[0];n++){
   a.ok(n<20 && h.doc.getElementById('tagesantwort'))
   solve(h)
 }
 h.doc.getElementById('tagesantwort').value='qzxqzx'
 h.click('#root','Prüfen');h.click('#root','Meine Antwort war falsch')
 const vor=status(h).ziele.find(z=>z.id===ids[0])
 a.equal(h.read('tagesfrage.z.vergleich'),true)
 const siblings=copy(status(h).ziele.filter(z=>ids.includes(z.id)&&z.id!==ids[0]))
 solve(h)
 const nach=status(h).ziele.find(z=>z.id===ids[0])
 a.equal(nach.stufe,vor.stufe);a.equal(nach.faellig,vor.faellig);a.equal(nach.offen,true)
 a.deepEqual(status(h).ziele.filter(z=>ids.includes(z.id)&&z.id!==ids[0]),siblings)
})
test('Tagesrunde füllt 0, 1 oder 3 fällige Ziele nicht auf und beachtet Zeit',()=>{
 for(const [n,sek,erwartet] of [[0,31,0],[1,31,1],[3,31,3],[3,19,1]]){
   const h=start({sitzung:{wort:20,grammatik:20},tag:{wort:20,grammatik:20,sekunden:sek}})
   run(h,1,'right')
   day(h,'2026-12-19')
   // Kontrollierte Teilmenge eingeführter Ziele mit jeweils zehn Sekunden Bedarf.
   h.read("tagesstand.ziele=tagesstand.ziele.filter(z=>"+JSON.stringify(ids.slice(0,n))+".includes(z.id));for(const z of tagesstand.ziele){z.faellig=tagesstand.tag;z.sekunden=10}nav()")
   a.equal(due(h).length,erwartet)
   if(!erwartet){a.equal(h.doc.getElementById('tagesstart'),null);continue}
   h.doc.getElementById('tagesstart').click()
   let count=0
   while(h.doc.getElementById('tagesantwort')){
     a.ok(count<10)
     h.read('window.ms+=10000');solve(h);count++
   }
   a.equal(count,erwartet)
 }
})
const blindArtikel=["femininum die","femininum die","masculinum der","masculinum der","eine Freundin","eine Hausherrin","Ein Freund ruft. neu","die Freundin","der Hausherr","Die Herrin sitzt. bekannt","Familien","Freundinnen","Freundinnen freuen sich. allgemein","eine Dienerin neu","die Hausherrin bekannt","Der Hausherr eilt. bekannt"]
const falsch=["Maskulinum die","Femininum der","Femininum der","Maskulinum die","die Freundin","die Hausherrin","Der Freund ruft. neu","eine Freundin","ein Hausherr","Eine Hausherrin sitzt. bekannt","Die Familien","Die Freundinnen","Die Freundinnen freuen sich. allgemein","eine Dienerin bekannt","die Hausherrin neu","Der Hausherr eilt. neu"]
test('Artikelwahl und Genus in 16 Blindlösungen und 16 Gegenproben',()=>{
 const h=setup(html),valid=h.read('valid')
 let i=0
 for(const id of ids){
   const r=h.read('tagesregeln').find(x=>x.id===id)
   a.equal(r.varianten.length,2)
   for(const v of [...r.varianten,...(r.satz?[r.satz]:[])]){
     a.ok(valid(blindArtikel[i],v),v.beispiel)
     a.ok(!valid(falsch[i],v),v.beispiel)
     a.ok(v.ok.every(x=>valid(x,v)))
     a.ok(v.hilfe&&v.warum)
     i++
   }
 }
 a.equal(i,16)
})

// Die Satzfrage ersetzt genau einen ohnehin fälligen Abruf im selben Budget.
function satzFall({modus='right',sekunden=300,satzTakt,dauer}={}){
 const h=start({satzTakt,dauer,sitzung:{wort:0,grammatik:5,sekunden}})
 run(h,1,'right')
 if(modus!=='vorher')run(h,2,modus)
 day(h,'2026-12-16')
 h.read("for(const z of tagesstand.ziele)if(!z.id.startsWith('e2-artikel-'))z.faellig='2027-02-01';nav()")
 for(const tag of ['2026-12-16','2026-12-19']){
   day(h,tag)
   open(h)
   for(let n=0;n<4;n++){
     a.equal(h.read('tagesfrage.q.verb'),undefined)
     solve(h)
   }
   a.equal(h.doc.getElementById('tagesantwort'),null)
 }
 day(h,'2026-12-26')
 return h
}
test('Sätze erst nach der freien E3-Übersetzung, niemals nach bloßem Durchklicken',()=>{
 for(const modus of ['vorher','skip','nonsense']){
   const h=satzFall({modus})
   a.equal(h.read('satzbereit()'),false)
   a.equal(due(h).length,4)
   open(h)
   for(let n=0;n<4;n++){
     a.equal(h.read('tagesfrage.q.verb'),undefined)
     solve(h)
   }
 }
})
test('Vier fällige Artikelziele im Satz frei lösen, ohne zusätzliche Wort- oder Genuswertung',()=>{
 const h=satzFall()
 const rest=()=>status(h).ziele.filter(z=>!z.id.startsWith('e2-artikel-'))
 const vorher=rest()
 const eingaben=Object.fromEntries(ids.slice(2).map((id,i)=>[id,blindArtikel[6+3*i]]))
 a.equal(due(h).length,4)
 open(h)
 for(let i=0;i<4;i++){
   const id=h.read('tagesfrage.z.id')
   a.ok(h.read('tagesfrage.q.verb'))
   a.equal(h.read('tagesfrage.z.sekunden'),50)
   answer(h,eingaben[id])
   a.equal(h.read('tagesfrage.ergebnis'),'frei')
   h.click('#root','Weiter')
   delete eingaben[id]
 }
 a.deepEqual(eingaben,{})
 a.deepEqual(rest(),vorher)
 a.equal(status(h).heute.grammatik,4)
 a.equal(due(h).length,0)
})
test('Satz braucht Platz. Korrektur zählt, Vergleich wechselt zum anderen Beispiel',()=>{
 const klein=satzFall({sekunden:49})
 a.equal(due(klein).length,0)
 a.equal(klein.doc.getElementById('tagesstart'),null)
 const h=satzFall({sekunden:90})
 a.equal(due(h).length,1)
 open(h)
 const id=h.read('tagesfrage.z.id'),beispiel=h.read('tagesfrage.q.beispiel')
 h.read('window.ms+=35000')
 answer(h,'Die Freundin schläft')
 h.read('window.ms+=18000')
 h.click('#root','Meine Artikelwahl war falsch')
 a.equal(status(h).heute.sekunden,53)
 a.equal(h.read('tagesfrage.z.id'),id)
 a.equal(h.read('tagesfrage.z.vergleich'),true)
 a.notEqual(h.read('tagesfrage.q.beispiel'),beispiel)
 a.equal(h.read('tagesfrage.q.verb'),undefined)
 solve(h)
 const z=status(h).ziele.find(x=>x.id===id)
 a.equal(z.offen,true);a.equal(z.faellig,'2026-12-27')
 a.equal(z.fehlerfolge,1);a.equal(z.vergleichErgebnis,'frei')
 a.equal(h.doc.getElementById('tagesantwort'),null)
})
test('Unklare Satzübersetzung erzeugt ohne Bestätigung keinen Artikelfehler',()=>{
 const h=satzFall()
 open(h)
 const id=h.read('tagesfrage.z.id')
 const vor=status(h).ziele.find(x=>x.id===id)
 answer(h,'Ein Freund arbeitet.')
 h.click('#root','Weiter')
 const nach=status(h).ziele.find(x=>x.id===id)
 a.equal(nach.offen,true);a.equal(nach.stufe,vor.stufe)
 a.ok(!nach.vergleichAm&&!nach.fehlerfolge)
})
test('Richtige Auswahlhilfe bei der E3-Übersetzung genügt nicht, späterer freier Abruf schon',()=>{
 const code=base.replace("if(mode==='skip' ||",`if(q.phase==='pruefen'&&!q.retry&&q.ok===read('DATA[2].tasks[15].ok')){
   doc.getElementById('answer').value='qzxqzx'
   click('#act','Prüfen');click('#act',q.ok[0])
 }else if(mode==='skip' ||`)
 const runner=vm.runInThisContext('(function(require,__dirname){'+code+';return run})')(require,__dirname)
 const h=start()
 run(h,1,'right')
 runner(h,2,'right')
 a.equal(h.read('satzbereit()'),false)
 const before=status(h)
 h.doc.querySelectorAll('#list button')[2].click()
 h.click('#root','Nur offene Aufgaben üben (1)')
 h.doc.getElementById('home').click()
 run(h,2,'right',true)
 a.equal(h.read('satzbereit()'),true)
 a.deepEqual(status(h),before)
 a.equal(h.read('learningEvidence(session[2].snapshot,DATA[2]).passed'),false)
})
test('Vier kurze allgemeine Pluralantworten aus dem erneuten Blindtest',()=>{
 const h=setup(html),valid=h.read('valid'),d=h.read('DATA[1]')
 const qs=[d.tasks[22],d.parallel.find(q=>q.ziel==='Artikel'),...h.read("tagesregeln.find(r=>r.id==='e2-artikel-plural').varianten")]
 for(const [i,s] of ['Freunde','Hausherrinnen','Familien','Freundinnen'].entries()){
   a.match(qs[i].frage,/so kurz wie möglich/)
   a.ok(valid(s,qs[i]));a.ok(!valid('die '+s,qs[i]))
 }
})
test('Satzwechsel und Dauer sind veränderbare Pilotwerte, kein zusätzlicher Auftrag',()=>{
 const aus=satzFall({satzTakt:0})
 a.equal(due(aus).length,4)
 a.ok(due(aus).every(z=>!z.satz))
 const angepasst=satzFall({sekunden:89,dauer:{satz:45}})
 a.equal(due(angepasst).length,1)
 a.equal(due(angepasst)[0].sekunden,45)
})

// E3 · Genus und Übersetzung getrennt von Zahl und Wortbedeutung.
const neutId='e3-genus-n'
function neutRunner(mode){
 const intervention=mode==='skip'?"skip.click();":
   "doc.getElementById('answer').value='qzxqzx';click('#act','Prüfen');click('#act',q.ok[0]);"
 const code=base.replace("if(mode==='skip' ||",`if(q.phase==='pruefen'&&!q.retry&&!q.vertiefung&&q.ok===read('DATA[2].tasks[27].ok')){
   ${intervention}
 }else if(mode==='skip' ||`)
 a.notEqual(code,base)
 return vm.runInThisContext('(function(require,__dirname){'+code+';return run})')(require,__dirname)
}
test('E3 · Neutrum als eigenes Genus frei prüfen',()=>{
 const h=setup(html), q=h.read('DATA[2].tasks[27]'), reg=h.read('tagesregeln')
 a.equal(q.slot,'genus-frei');a.equal(q.phase,'pruefen');a.equal(q.typ,'tippen')
 const r=reg.find(r=>r.id===neutId)
 a.ok(r);a.deepEqual(copy(r.aufgaben),[27])
 a.equal(reg.filter(r=>r.etappe===3&&r.aufgaben.includes(27)).length,1)
 a.ok(reg.find(r=>r.id==='e3-neutrum').aufgaben.includes(8))
 const valid=h.read('valid')
 a.ok(valid('Neutrum Neutrum das',q))
 for(const s of ['Maskulinum der','Femininum die','Neutrum die','Neutrum das','Neutrum Femininum das','Neutrum Neutrum die','Femininum Neutrum das']) a.ok(!valid(s,q))
 a.ok(q.nachprobe && q.nachprobe.typ==='tippen')
 a.notEqual(q.nachprobe.beispiel,q.beispiel)
})
for(const mode of ['right','skip','hilfe']){
 test('E3 · Genus '+mode+' im vollständigen Durchlauf bleibt getrennt',()=>{
   const h=start({sitzung:{wort:30,grammatik:20,sekunden:1000},tag:{wort:30,grammatik:20,sekunden:1000}})
   run(h,1,'right')
   if(mode==='right')run(h,2,'right');else neutRunner(mode)(h,2,'right')
   if(mode!=='right'){
     a.equal(h.read('learningEvidence(session[2],DATA[2]).passed'),false)
     a.equal(h.read('session[2].results[session[2].queue.find(q=>q.ok===DATA[2].tasks[27].ok).key].first'),false)
     const plan=h.read('session[2].correction')
     a.ok(plan.items.some(q=>q.beispiel===h.read('DATA[2].tasks[27].nachprobe.beispiel')))
   }
   const z=status(h).ziele.find(z=>z.id===neutId)
   a.ok(z);a.equal(z.stufe,mode==='right'?1:0);a.equal(z.offen,mode!=='right')
   a.ok(status(h).ziele.find(z=>z.id==='e3-neutrum').stufe===1)
   day(h,'2026-12-16')
   // Die anderen Ziele bleiben während der gezielten Wiederholung unverändert.
   h.read('for(const z of tagesstand.ziele)if(z.id!=='+JSON.stringify(neutId)+')z.faellig="2027-02-01";nav()')
   const others=()=>status(h).ziele.filter(z=>z.id!==neutId)
   const before=others()
   a.equal(due(h).length,1)
   if(mode!=='right'){
     // Offene Unterrichtsaufgabe gezielt frei nachholen.
     h.doc.querySelectorAll('#list button')[2].click()
     h.click('#root','Nur offene Aufgaben üben (1)')
     h.doc.getElementById('home').click()
     run(h,2,'right',true)
     a.equal(status(h).ziele.find(z=>z.id===neutId).stufe,0)
   }else{
     open(h);solve(h)
     a.equal(status(h).ziele.find(z=>z.id===neutId).stufe,2)
   }
   a.deepEqual(others(),before)
 })
}
test('E3 · 0, 1, 2 fällige Ziele und Korrekturzeit getrennt',()=>{
 for(const n of [0,1,2]){
   const h=start({sitzung:{wort:30,grammatik:20,sekunden:1000},tag:{wort:30,grammatik:20,sekunden:1000}})
   run(h,1,'right');run(h,2,'right');day(h,'2026-12-16')
   const ids=[neutId,'e3-neutrum']
   h.read('for(const z of tagesstand.ziele)if(!'+JSON.stringify(ids.slice(0,n))+'.includes(z.id))z.faellig="2027-02-01";nav()')
   a.equal(due(h).length,n)
   if(!n){a.equal(h.doc.getElementById('tagesstart'),null);continue}
   open(h)
   const id=h.read('tagesfrage.z.id'),ex=h.read('tagesfrage.q.beispiel')
   const other=()=>status(h).ziele.filter(z=>z.id!==id)
   const before=other()
   h.read('window.ms+=35000')
   answer(h,'qzxqzx')
   h.read('window.ms+=18000');h.click('#root','Meine Antwort war falsch')
   a.equal(status(h).heute.sekunden,53)
   a.equal(h.read('tagesfrage.z.id'),id)
   a.equal(h.read('tagesfrage.z.vergleich'),true)
   a.notEqual(h.read('tagesfrage.q.beispiel'),ex)
   const prev=status(h).ziele.find(z=>z.id===id)
   solve(h)
   const after=status(h).ziele.find(z=>z.id===id)
   a.equal(after.stufe,prev.stufe);a.equal(after.offen,true)
   a.equal(after.vergleichErgebnis,'frei');a.equal(after.faellig,'2026-12-17')
   a.deepEqual(other(),before)
 }
})

test('E3 · Alle drei Genusvarianten rotieren ohne zusätzliche Fälligkeit',()=>{
 const h=start()
 run(h,1,'right');run(h,2,'right')
 const orig=copy(h.read('session[2].results'))
 const antworten=['Neutrum Femininum die','Neutrum Neutrum das','Neutrum Femininum die']
 const gesehen=new Set()
 for(const [i,datum] of ['2026-12-16','2026-12-19','2026-12-26'].entries()){
   day(h,datum)
   h.read('for(const z of tagesstand.ziele)if(z.id!=='+JSON.stringify(neutId)+')z.faellig="2027-02-01";nav()')
   a.equal(due(h).length,1)
   open(h)
   const q=h.read('tagesfrage.q')
   gesehen.add(q.beispiel)
   a.ok(!/\b(die|das|Neutrum|Femininum)\b/i.test(q.beispiel))
   a.ok(!h.read('valid')(i===1?antworten[0]:antworten[1],q))
   answer(h,antworten[i])
   a.equal(h.read('tagesfrage.ergebnis'),'frei')
   h.click('#root','Weiter')
   a.equal(status(h).heute.grammatik,1)
   a.equal(due(h).length,0)
 }
 a.equal(gesehen.size,3)
 a.deepEqual(copy(h.read('session[2].results')),orig)
})
test('E3 · Plural ausgelassen, Genus selbst gelöst. Die angezeigte Übung bucht kein Genus.',()=>{
 const code=base.replace("if(mode==='skip' ||",`if(q.slot==='genus-frei'&&!q.retry){
   assert.ok(!read("tagesstand.ziele.some(z=>z.id==='e3-genus-n')"))
 }
 if(q.phase==='pruefen'&&!q.retry&&q.ok===read('DATA[2].tasks[8].ok'))skip.click()
 else if(mode==='skip' ||`)
 a.notEqual(code,base)
 const runner=vm.runInThisContext('(function(require,__dirname){'+code+';return run})')(require,__dirname)
 const h=start()
 run(h,1,'right')
 runner(h,2,'right')
 const z=id=>status(h).ziele.find(x=>x.id===id)
 a.equal(z(neutId).stufe,1)
 a.equal(z(neutId).offen,false)
 a.equal(z('e3-neutrum').stufe,0)
 a.equal(z('e3-neutrum').offen,true)
 a.equal(z('W-B1-L01-06/bedeutung').stufe,1)
 a.equal(z('W-B1-L01-27/bedeutung').stufe,1)
 a.equal(due(h).length,0)
})

// Jede Satzfrage isoliert mit unvollständigen und widersprüchlichen Antworten prüfen.
for(const [ziel,grund] of [['e2-artikel-neu','neu'],['e2-artikel-bekannt','bekannt'],['e2-artikel-plural','allgemein'],['e2-artikel-grund','bekannt']]){
 test('Satzgrund und Artikel · '+ziel,()=>{
   const probe=satzFall()
   const q=probe.read('tagesregeln.find(r=>r.id==='+JSON.stringify(ziel)+').satz')
   const valid=probe.read('valid')
   a.equal(q.grund,grund)
   for(const s of q.ok){
     a.ok(valid(s,q),s)
     const ohne=s.replace(new RegExp('\\s+'+grund+'$','i'),'')
     a.notEqual(ohne,s)
     a.ok(!valid(ohne,q),ohne)
     a.ok(valid(ohne+' — '+grund,q))
     a.ok(valid(ohne+' '+grund,q))
     a.ok(!valid(ohne+' '+(grund==='neu'?'bekannt':'neu'),q))
   }
   for(const art of ['ohne','falsch','artikel','richtig']){
     const h=satzFall()
     h.read('for(const z of tagesstand.ziele)if(z.id!=='+JSON.stringify(ziel)+')z.faellig="2027-02-01";nav()')
     const rest=()=>status(h).ziele.filter(z=>z.id!==ziel)
     const vorher=rest(),alt=status(h).ziele.find(z=>z.id===ziel)
     a.equal(due(h).length,1)
     open(h)
     const frage=h.read('tagesfrage.q')
     a.equal(frage.grund,grund)
     const s=frage.ok[0],ohne=s.replace(new RegExp('\\s+'+grund+'$','i'),'')
     const falscherArtikel=grund==='allgemein'?'Die '+ohne:ohne.replace(/^(Ein|Eine|Der|Die) /i,(_,x)=>({ein:'Der',eine:'Die',der:'Ein',die:'Eine'}[x.toLowerCase()])+' ')
     const eingabe=art==='ohne'?ohne:art==='falsch'?ohne+' '+(grund==='neu'?'bekannt':'neu'):art==='artikel'?falscherArtikel+' '+grund:s
     a.notEqual(art==='artikel'?falscherArtikel:ohne,s)
     h.read('window.ms+=12000')
     answer(h,eingabe)
     a.equal(h.read('tagesfrage.ergebnis'),art==='richtig'?'frei':'offen')
     if(art==='ohne'||art==='falsch'){
       a.match(h.doc.querySelector('#root').textContent,/Deine Übersetzung stimmt/)
       a.ok(!h.doc.querySelectorAll('#root button').some(b=>b.textContent.includes('Meine Artikelwahl war falsch')))
     }
     h.click('#root','Weiter')
     const neu=status(h).ziele.find(z=>z.id===ziel)
     if(art!=='richtig'){
       a.equal(neu.offen,true);a.equal(neu.stufe,alt.stufe)
       a.ok(!neu.fehlerfolge&&!neu.vergleichAm)
     }else a.ok(neu.stufe>alt.stufe)
     a.equal(status(h).heute.grammatik,1)
     a.equal(status(h).heute.sekunden,12)
     a.deepEqual(rest(),vorher)
     a.equal(due(h).length,0)
   }
 })
}

test('Übung 6 · Kontexte nach Blindtest, kein Erfolg nur für Grund oder Satz',()=>{
 const h=setup(html),valid=h.read('valid')
 const eingaben=['Ein Freund ruft. neu','Die Herrin sitzt. bekannt','Freundinnen freuen sich. allgemein','Der Herr eilt. bekannt']
 const saetze=h.read('tagesregeln.filter(r=>r.satz).map(r=>r.satz)')
 a.equal(saetze.length,eingaben.length)
 for(const [i,q] of saetze.entries()){
   a.ok(valid(eingaben[i],q))
   a.ok(!valid(q.grund,q))
   a.ok(!valid(eingaben[i]+' '+q.grund,q))
   a.ok(!valid('Ein Freund sitzt. '+q.grund,q))
   a.ok(q.frage.includes('neu, bekannt oder allgemein'))
   a.ok(q.verb&&q.form)
   for(const x of q.ok){
     const s=x.slice(0,-q.grund.length-1)
     for(const g of ['neu','bekannt','allgemein'])a.equal(valid(s+'. '+g,q),g===q.grund)
   }
 }
})

test('dēbēre als einziges fälliges Wort nach Neuüben bleibt ohne Füllfrage vorgemerkt',()=>{
 const h=start()
 day(h,'2026-12-16')
 const id='W-B1-L01-23/bedeutung'
 h.read('for(const z of tagesstand.ziele)if(z.id!=='+JSON.stringify(id)+')z.faellig="2027-01-01";nav()')
 a.equal(due(h).length,1)
 const before=status(h)
 h.doc.querySelectorAll('#list button')[0].click()
 h.click('#root','Diese Etappe neu üben');h.doc.getElementById('home').click();run(h,0,'right')
 a.equal(h.read('rueckblick().at(-1).la'),'dēbēre')
 a.equal(due(h).length,0)
 a.equal(h.doc.getElementById('tagesstart'),null)
 a.deepEqual(status(h),before)
 day(h,'2026-12-17')
 a.deepEqual(due(h).map(z=>z.id),[id])
 open(h);solve(h)
 a.equal(status(h).ziele.find(z=>z.id===id).stufe,2)
})
test('Hinweis beim Pausieren · Entwurf erhalten, korrekt als Hilfe statt Aufstieg verbuchen',()=>{
 const h=start()
 day(h,'2026-12-16')
 const id='W-B1-L01-23/bedeutung'
 h.read('for(const z of tagesstand.ziele)if(z.id!=='+JSON.stringify(id)+')z.faellig="2027-01-01";nav()')
 open(h);h.doc.getElementById('tagesantwort').value='muss'
 h.read('window.ms+=2500');h.doc.getElementById('home').click()
 h.doc.querySelectorAll('#list button')[0].click()
 h.click('#root','Diese Etappe neu üben');h.doc.getElementById('home').click();run(h,0,'skip')
 open(h);a.equal(h.doc.getElementById('tagesantwort').value,'muss')
 a.match(h.doc.querySelector('#root').textContent,/Hinweis/)
 h.read('window.ms+=500');answer(h,'schulden')
 a.equal(h.read('tagesfrage.ergebnis'),'hilfe')
 h.click('#root','Weiter')
 const s=status(h),z=s.ziele.find(x=>x.id===id)
 a.equal(z.stufe,1);a.equal(z.faellig,'2026-12-17');a.ok(z.offen)
 a.equal(s.heute.wort,1);a.equal(s.heute.sekunden,3)
})
test('Grammatik · identisches Ergebnis zurückstellen, anderes fälliges Ziel zulassen',()=>{
 const h=start()
 day(h,'2026-12-16')
 const before=status(h)
 h.read('merkeAntwort({...tagesregeln.find(r=>r.id==="e1-stamm").varianten[0],phase:"ueben"});nav()')
 a.ok(!due(h).some(z=>z.id==='e1-stamm'))
 a.ok(due(h).some(z=>z.id==='e1-gruppe'))
 a.deepEqual(status(h),before)
 open(h);solve(h);solve(h)
 a.ok(due(h).some(z=>z.id==='e1-stamm'))
})

test('E2 · Tagesfrage zu familia und Regelkarte 28 mit sichtbarer Bedeutung',()=>{
 for(const pause of [true,false]){
   const h=start()
   run(h,1,'right')
   const etappe=()=>h.doc.querySelectorAll('#list button')[1].click()
   const home=()=>h.doc.getElementById('home').click()
   etappe();h.click('#root','Diese Etappe neu üben');h.click('#root','Etappe beginnen')
   for(let i=0;i<27;i++){
     if(h.btn('#act','Weiß ich noch nicht'))h.click('#act','Weiß ich noch nicht')
     if(i<26)h.click('#root','Weiter')
   }
   home()
   day(h,'2026-12-16')
   const id='W-B1-L01-01/bedeutung'
   h.read('for(const z of tagesstand.ziele)if(z.id!=='+JSON.stringify(id)+')z.faellig="2027-01-01";nav()')
   a.equal(due(h).length,1)
   const before=status(h)
   if(pause){open(h);home()}
   etappe();h.click('#root','Weiter')
   a.match(h.doc.querySelector('#root').textContent,/familia → eine Familie/)
   home()
   a.deepEqual(status(h),before)
   if(pause){
     open(h);answer(h,'die Familie')
     a.equal(h.read('tagesfrage.ergebnis'),'hilfe')
     h.click('#root','Weiter')
     const z=status(h).ziele.find(x=>x.id===id)
     a.equal(z.stufe,1);a.equal(z.faellig,'2026-12-17')
   }else{
     a.equal(due(h).length,0)
     day(h,'2026-12-17');a.equal(due(h).length,1)
   }
 }
})
