'use strict'
// E-B1-L01-G4 i, G3 g. Simulierte Bedienung ohne Speicherung.
const a=require('node:assert/strict'),fs=require('node:fs'),{test}=require('node:test')
const src=fs.readFileSync(__dirname+'/R1.test.cjs','utf8').split('const html=original;')[0]
const {setup,run,original}=new Function('require','__dirname',src+';return {setup,run,original}')(require,__dirname)
const start=()=>setup(original.replace('<script>','<script>window.VIA_Tag=()=>"2026-12-16";'))
const h=start(),ds=h.read('DATA'),queues=h.read('DATA.map(tasks)'),e=queues[2]
const valid=h.read('valid'),norm=h.read('norm')
test('Lernweg und Vorwissen vor dem ersten freien Versuch',()=>{
 a.equal(e.length,55)
 a.match(e[18].x.body,/-nt.*-t.*Verbendung.*Nominativ/)
 a.match(e[19].beispiel,/Labōrant ___/)
 a.match(e[19].frage,/servus oder servī/)
 a.ok(valid('Die Sklaven arbeiten.',e[19]))
 a.ok(!valid('Der Sklave arbeitet.',e[19]))
 a.ok(queues[1].some(q=>q.phase==='pruefen'&&q.ok.includes('servī')))
 for(const q of [e[36],e[36].nachprobe]){
   a.equal(q.typ,'tippen')
   a.equal(q.phase,'pruefen')
   a.equal(q.beispiel.match(/___/g).length,2)
   a.doesNotMatch(q.beispiel,/dominae|amīcī|Herrin|Freund/)
   a.match(q.frage,/Nominativ/)
   a.match(q.warum,/Subjekt/)
 }
 a.ok(!e.slice(0,36).some(q=>JSON.stringify(q).includes(e[36].beispiel)))
})
test('Beide Formen, Reihenfolge und Übersetzung. Getrennte Blindantworten',()=>{
 for(const [q,antwort,falsch] of [
   [e[36],'dominae domina die Herrinnen',['domina dominae die Herrinnen','dominae domina','dominae die Herrinnen','dominae domina die Herrin','dominae domina Herrinnen']],
   [e[36].nachprobe,'amīcus amīcī die Freunde',['amici amicus die Freunde','amicus amici der Freund','amici amici die Freunde','amicus amici','amici die Freunde']],
   [e[42],'sedet clāmant die Sklavinnen',['sedet clāmant','clāmant sedet die Sklavinnen','sedet clāmant der Herr','sedet clāmant servae']],
   [ds[2].parallel.find(q=>q.ziel==='Satzrollen'),'Properat sedent die Herrinnen',['properat sedent','properat sedent der Freund','sedent properat die Herrinnen']]
 ]){
   for(const sep of [' ',' / ',' – ',', ',' | '])a.ok(valid(antwort.split(' ').join(sep),q))
   a.ok(valid(norm(antwort),q))
   for(const s of [...q.alternativen,...falsch])a.ok(!valid(s,q),s)
 }
 a.ok(valid('dominae domina die Hausherrinnen',e[36]))
})
test('Alle 42 Wortabrufe und die freien Übersetzungen ohne unmittelbar vorgegebene Auswahlantwort',()=>{
 let n=0
 for(const folge of queues)for(const [j,q] of folge.entries()){
   if(q.la)n++
   else if(q.phase!=='pruefen'||q.typ!=='tippen')continue
   for(const x of folge.slice(0,j).filter(y=>y.phase!=='pause').slice(-2)){
     const opts=x.typ==='tippen'?h.read('choiceOptions')(x):x.optionen||[]
     for(const opt of opts)for(const ok of q.ok){
       const verraten=q.la?norm(ok)===norm(opt):(' '+norm(ok)+' ').includes(' '+norm(opt)+' ')
       a.equal(verraten,false,'Schritt '+(j+1)+' nach '+(x.key+1)+' mit '+opt)
     }
   }
 }
 a.equal(n,42)
})
test('Jede tatsächliche Wortauswahl enthält ausschließlich bereits gezeigte Lernwörter',()=>{
 const bekannt=new Map()
 for(const folge of queues)for(const q of folge){
   if(q.phase==='karte')bekannt.set(q.x.la,q.x)
   if(!q.la)continue
   const options=h.read('choiceOptions')(q)
   a.equal(options.filter(s=>valid(s,q)).length,1)
   for(const la of h.read('hilfswoerter')(q)){
     a.ok(bekannt.has(la),la)
     a.ok(options.includes(q.phase==='wortde'?bekannt.get(la).de:la))
   }
 }
})
for(const modus of ['frei','hilfe','falsch','auslassen']){
 test('E3/37 · '+modus+' mit Pause, Nachprobe und unverändertem Tagesplan',()=>{
   const ui=start(),{doc,read,click}=ui
   run(ui,0,'right');run(ui,1,'right')
   doc.querySelectorAll('#list button')[2].click();click('#root','Etappe beginnen')
   const antwort=s=>{doc.getElementById('answer').value=s;click('#act','Prüfen')}
   let gesehen=0
   for(let i=0;i<180&&!read('state.done');i++){
     if(ui.btn('#root','Weiter')){click('#root','Weiter');continue}
     const q=read('step')
     if(q.key===36||q.originalKey===36){
       const before=read('JSON.stringify(tagesstand)')
       gesehen++
       if(q.retry)antwort('amicus amici die Freunde')
       else if(modus==='frei')antwort('dominae domina die Hausherrinnen')
       else if(modus==='auslassen')click('#act','Weiß ich noch nicht')
       else{
         antwort('domina dominae die Herrinnen')
         click('#act',modus==='hilfe'?q.ok[0]:q.alternativen[0])
       }
       const first=read('state.results[36].first')
       doc.getElementById('home').click();doc.querySelectorAll('#list button')[2].click()
       a.equal(first,modus==='frei')
       a.equal(read('state.results[36].first'),first)
       a.equal(read('JSON.stringify(tagesstand)'),before)
       continue
     }
     if(q.typ==='tippen')antwort(q.ok[0])
     else if(q.typ==='wahl')click('#act',q.ok[0])
     else if(q.typ==='bauen'){for(const part of q.ok[0].split(' '))click('#pieces',part);click('#act','Prüfen')}
     else throw Error(q.typ)
   }
   a.ok(read('state.done'))
   a.equal(gesehen,modus==='frei'?1:2)
   a.equal(read('learningEvidence(state,DATA[2]).passed'),modus==='frei')
   a.equal(read('tagesstand.ziele.length'),34)
   a.equal(read('tagesplan().length'),0)
   read('window.VIA_Tag=()=>"2026-12-17";nav()')
   const plan=read('tagesplan()')
   a.ok(plan.length>0&&plan.filter(z=>z.art==='wort').length<=15&&plan.filter(z=>z.art==='grammatik').length<=5)
   a.ok(plan.reduce((s,z)=>s+z.sekunden,0)<=300)
 })
}
if(process.argv.includes('--bestand')||process.argv.includes('--auszug')){
 test('G4 i · Nominativ und 3. Person aus L1 mit gleicher Zahl',()=>{
   const json=p=>JSON.parse(fs.readFileSync(p,'utf8'))
   const [buch,f]=process.argv.includes('--auszug')?json(process.argv[process.argv.indexOf('--auszug')+1]):
     [json(__dirname+'/../../bestand/woerter.json'),json(__dirname+'/../../plan/formen_erzeugung/formen_L01-L12.json')]
   const lookup=form=>{
     const r=f.formen.find(x=>x.form===form&&x.ab_lektion===1)
     a.ok(r,form)
     const w=buch.find(b=>b.lemma_id===r.lemma_id)
     a.ok(ds.flatMap(d=>d.words).some(x=>x.id===w.id))
     return r.bestimmung_struktur
   }
   for(const [verb,nomen] of [['labōrant','servī'],['sedent','dominae'],['sedet','domina'],['gaudet','amīcus'],['gaudent','amīcī'],['sedet','dominus'],['clāmant','servae'],['properat','amīcus']]){
     const v=lookup(verb),n=lookup(nomen)
     a.equal(n.kasus,'nom');a.equal(v.person,3);a.equal(n.numerus,v.numerus)
   }
 })
}
test('E2 · Singular erst mit der deutschen Erklärung in Schritt 7',()=>{
 a.doesNotMatch(JSON.stringify(queues[1].slice(0,6)),/\bSingular\b/)
 a.match(queues[1][6].x.body,/Einzahl.*Singular/)
 a.equal(queues[1][8].beispiel,'amīcae')
})
