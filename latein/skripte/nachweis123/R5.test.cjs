'use strict'
// R5 · Sichtbare Inhalte der spielbaren Folge einschließlich Hilfen und Rückmeldungen.
const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm')
const prefix=fs.readFileSync(__dirname+'/R1.test.cjs','utf8').split('function run(')[0]
const {setup,original}=vm.runInThisContext('(function(require,__dirname){'+prefix+';return {setup,original}})')(require,__dirname)
const {read}=setup(original)
const ds=read('DATA'), qs=read('DATA.map(tasks)'), hilfswoerter=read('hilfswoerter')
const errors=[]
const check=(ok,msg)=>{if(!ok)errors.push(msg)}
const words=s=>String(s??'').toLowerCase().match(/\p{L}+/gu)||[]
const norm=s=>String(s).toLowerCase().normalize('NFD').replace(/\u0304/g,'').normalize('NFC').trim()
const tokens=s=>{
 const source=norm(s), joined=[]
 for(const m of source.matchAll(/(\p{L}+)\s*[|·-]\s*(\p{L}+)/gu))joined.push(m[1]+m[2])
 return [...words(source),...joined]
}
function visible(q){
 if(q.phase==='pause')return ''
 if(q.x)return Object.values(q.x).flat().join(' ')
 // Alle möglichen Antwortwege, einschließlich der Hilfen bei einer nicht erkannten Eingabe.
 const s=[q.frage,q.beispiel,q.hilfe,q.warum,...q.ok||[],...q.alternativen||[],...q.optionen||[]]
 if(q.la){
  s.push(q.la)
  for(const la of hilfswoerter(q)){
   const w=ds.flatMap(d=>d.words).find(w=>w.la===la)
   if(w)s.push(q.phase==='wortde'?w.de:w.la)
  }
 }
 return s.flat().join(' ')
}
function before(a,end){return a.slice(0,end).map(q=>{
 let s=visible(q)
 // Bei der Bauaufgabe wird die Antwort auch ohne Leerzeichen angezeigt.
 if(q.join)s+=' '+(q.ok||[]).map(x=>x.replaceAll(' ','')).join(' ')
 return s
}).join(' ')}
const index=(i,t)=>qs[i].findIndex(q=>q.ok===ds[i].tasks[t].ok)
function noLeak(a,end,answers,label){
 const seen=tokens(before(a,end))
 for(const answer of answers)check(!seen.includes(norm(answer)),label+' vor Schritt '+(end+1)+': '+answer)
}
for(const [i,targets] of [[1,['familiae','dominī','servae','servī']],[2,['ōtia']]]){
 for(const target of targets){
  const t=ds[i].tasks.findIndex(q=>q.phase==='pruefen'&&q.ok.some(s=>norm(s)===norm(target)))
  check(t>=0,'Pluralprüfung fehlt '+target)
  if(t<0)continue
  noLeak(qs[i],index(i,t),[target],'E'+(i+1))
  const q=ds[i].tasks[t], german={familiae:['Familien'],dominī:['Herren','Hausherren'],servae:['Sklavinnen','Dienerinnen'],servī:['Sklaven','Diener'],ōtia:['Freizeit','Zeiten','Muße']}[target]
  check(q.typ==='tippen','Keine freie Eingabe '+target)
  check(german.some(g=>norm(q.frage+' '+q.beispiel).includes(norm(g))),'Deutscher Auslöser fehlt '+target)
  const lemmas={familiae:'familia',dominī:'dominus',servae:'serva',servī:'servus',ōtia:'ōtium'}
  check(!tokens(q.frage+' '+q.beispiel).includes(norm(lemmas[target])),'Grundform verrät '+target)
  // Tatsächliche Eingabeprüfung, mit und ohne Längenstrich und falscher Form.
  const valid=read('valid')
  for(const input of [target,norm(target)])check(valid(input,q),'Gültige Form abgewiesen '+input)
  for(const input of [lemmas[target],target+'x'])check(!valid(input,q),'Falsche Form angenommen '+input)
 }
}
const e1end=index(0,14)
check(e1end>=0,'Glossierte Prüfung fehlt')
noLeak(qs[0],e1end,['mare','velle'],'E1')
for(const [i,t,lemmas] of [[0,12,['nōn','labōrāre']],[0,13,['sedēre','et','clāmāre']],[1,13,['amīca','et','dominus']],[2,15,['amīca','labōrāre','sed','sedēre']]]){
 const end=index(i,t)
 check(end>=0,'Übersetzung fehlt '+i+'/'+t)
 if(end<0)continue
 for(const q of qs[i].slice(0,end).filter(q=>q.phase!=='pause').slice(-2)){
  const exposed=tokens(visible(q))
  for(const lemma of lemmas){
   const forms=[lemma]
   if(lemma.endsWith('re')){const stem=norm(lemma).slice(0,-2);forms.push(stem,stem+'t',stem+'nt')}
   if(lemma==='amīca')forms.push('amīcae')
   if(lemma==='dominus')forms.push('dominus','dominī','dominum')
   check(!forms.some(f=>exposed.includes(norm(f))),'E'+(i+1)+' t'+t+' unmittelbarer Abruf '+lemma+' ('+q.phase+')')
  }
 }
}
// Negativkontrolle für den Prüfer selbst
check(tokens('servae').includes(norm('servae'))&&!tokens('serva').includes(norm('servae')),'Tokenprüfung defekt')
if(errors.length)throw Error(errors.join('\n'))
console.log('R5 Folge, Pluralformen und Abstand der Übersetzungen OK')
// Gezielte Gegenproben für die Erkennung geteilter Schreibweisen und versteckter Hilfen.
for(const [q,expected] of [
 {x:{example:'domin | ī'}}, {optionen:['ōtia']}, {alternativen:['familiae']},
 {warum:'serv-ae'}, {join:true,ok:['serv ī']}
].map((q,i)=>[q,['domini','otia','familiae','servae','servi'][i]])){
 assert.ok(tokens(before([q],1)).includes(expected),'Leck nicht erkannt: '+expected)
}
assert.match(ds[0].tasks[14].beispiel,/velle \(wollen\).*mare \(das Meer\)/)
assert.ok(!before(qs[0],index(0,8)).includes('zu malen'))
// Jeder Zieltyp mit Eingabe, Irrtum und Hilfswahl über die DOM-Simulation.
const cases=[
 [0,8,'zu malen','malen'],[0,12,'nicht arbeiten','arbeiten'],[0,14,'velle','mare'],
 [0,17,'a-Konjugation','e-Konjugation'],[1,9,'servae','serva'],[1,10,'familiae','familia'],
 [1,11,'servi','servus'],[1,12,'domini','dominus'],[2,8,'otia','ōtium']
]
for(const [i,t,yes,no] of cases){
 for(const mode of ['frei','falsch','hilfe']){
  const correct=mode==='frei'
  const known=mode==='falsch'&&ds[i].tasks[t].alternativen.some(x=>norm(x)===norm(no))
  const h=setup(original)
  h.read('current='+i+';state=session[current];state.active=true;state.queue=tasks(DATA[current]);state.at='+index(i,t)+';render()')
  const key=h.read('step.key')
  h.doc.getElementById('answer').value=correct?yes:mode==="hilfe"?"qzxqzx":no
  h.click('#act','Prüfen')
  if(known){
   assert.equal(h.read('state.choice'),null)
   assert.match(h.doc.getElementById('result').textContent,/Noch nicht richtig/)
  }else if(!correct){
   assert.equal(h.read('state.results[step.key]'),undefined)
   assert.ok(h.read('state.choice.length')>=2)
   h.click('#act',ds[i].tasks[t].ok[0])
  }
  const r=h.read('state.results['+key+']')
  assert.equal(r.first,correct)
  assert.equal(r.ok,correct)
  assert.equal(r.assisted,correct||known?null:'right')
 }
}
console.log('R5: 5 Leck-Gegenproben und 27 Eingabewege OK')

// Mit --bestand im Repo gegen die vollständigen Dateien prüfen.
// --auszug DATEI akzeptiert für isolierte Läufe [Wörter, Formenbestand] aus L1.
// Die Vergleichsformen sind erzeugt und keine externe Freigabe.
if(process.argv.includes('--bestand')||process.argv.includes('--auszug')){
 const json=p=>JSON.parse(fs.readFileSync(p,'utf8'))
 const [buch,f]=process.argv.includes('--auszug')?json(process.argv[process.argv.indexOf('--auszug')+1]):
  [json(__dirname+'/../../bestand/woerter.json'),json(__dirname+'/../../plan/formen_erzeugung/formen_L01-L12.json')]
 const refs=new Map(), found=new Set()
 for(const w of ds.flatMap(d=>d.words)){
  const b=buch.find(x=>x.id===w.id)
  const l=f.lemmata.find(x=>x.wort_id===w.id)
  assert.equal(b.stichwort,w.la);assert.equal(l.nennform,w.la)
  assert.equal(b.lemma_id,l.lemma_id)
  if(w.la.endsWith('re'))assert.equal(l.klasse,w.la.endsWith('āre')?'a-Konjugation':'e-Konjugation')
  refs.set(l.lemma_id,w.la)
 }
 assert.equal(refs.size,21)
 const allowed=new Set(f.unveraenderlich.filter(z=>refs.has(z.lemma_id)).map(z=>z.nennform))
 const stems=new Set()
 for(const z of f.formen.filter(z=>refs.has(z.lemma_id)&&z.ab_lektion===1)){
  const m=z.bestimmung_struktur
  assert.ok(m.kasus==='nom'||m.modus==='Infinitiv'||(m.person===3&&m.modus==='Indikativ'&&m.tempus==='Präsens'&&m.genus_verbi==='Aktiv'),z.form)
  allowed.add(z.form)
  if(m.modus==='Infinitiv')stems.add(z.segmentiert.split('-')[0])
 }
 for(const la of refs.values())assert.ok(allowed.has(la),la)
 const variants=new Set([...allowed,...stems].map(norm))
 const checkedStems=new Set()
 for(const [i,d] of ds.entries())for(const q of [...qs[i],...d.parallel,...d.tasks.map(x=>x.nachprobe).filter(Boolean)]){
  const s=visible(q)+(q.join?' '+q.ok[0].replaceAll(' ',''):'')
  for(const x of words(s)){
   if(!variants.has(norm(x)))continue
   // Einziger gekürzter Teil in der Bauaufgabe. Die zusammengesetzte Form zählt separat.
   if(x==='clāma'&&q.join&&q.ok[0]==='clāma nt')continue
   assert.ok(allowed.has(x)||stems.has(x),'Schreibweise nicht im Bestand: '+x)
   if(stems.has(x))checkedStems.add(x)
   else found.add(x)
  }
 }
 for(const x of ['familiae','dominī','servae','servī','ōtia']){
  assert.ok(found.has(x))
  assert.ok(f.formen.some(z=>z.form===x&&z.ab_lektion===1&&z.bestimmung_struktur.kasus==='nom'&&z.bestimmung_struktur.numerus==='pl'))
 }
 console.log('L1 · 21 Wort-IDs,',found.size,'Wortformen einschließlich unveränderlicher Wörter,',checkedStems.size,'Infinitivstämme:',[...found].join(' '))
}

// 1939 · Jede Kombination tatsächlich fälliger Ziele des Pakets simulieren.
// Die Zuordnung zu einer Regel ist ein Testfall, keine Einstufung eines Kindes.
const F=require('../../unterricht/klasse6/Faelligkeit.js')
const wid=ds.flatMap(d=>d.words.map(w=>w.id+'/bedeutung'))
const gid=ds.flatMap((d,i)=>d.parallel.map(p=>'E'+(i+1)+'/'+p.ziel))
const tag='2026-12-15',morgen='2026-12-16'
function pool(ids,n,art){return ids.map((id,j)=>({id,art,eingefuehrt:true,rang:'C',stufe:2,faellig:j<n?tag:morgen}))}
let runs=0
for(let w=0;w<=wid.length;w++)for(let g=0;g<=gid.length;g++){
 let s=F.start(tag,[...pool(wid,w,'wort'),...pool(gid,g,'grammatik')])
 const due=new Set(s.ziele.filter(z=>z.faellig===tag).map(z=>z.id))
 const cfg={sitzung:{wort:4,grammatik:2,sekunden:118},tag:{wort:6,grammatik:3,sekunden:177}}
 for(let k=0;k<2;k++){
  s=F.sitzung(JSON.parse(JSON.stringify(s)),tag)
  for(let z;(z=F.plan(s,cfg)[0]);){
   assert.ok(due.delete(z.id),'Doppelt oder vorzeitig: '+z.id)
   s=F.buche(s,z.id,'frei',z.sekunden,cfg)
  }
  assert.ok(s.runde.wort<=4&&s.runde.grammatik<=2&&s.runde.sekunden<=118)
 }
 assert.equal(s.heute.wort,Math.min(w,6))
 assert.equal(s.heute.grammatik,Math.min(g,3))
 assert.equal(s.ziele.filter(z=>z.faellig===tag).length,due.size)
 runs++
}
console.log('1939 · Fälligkeitskombinationen ohne Auffüllen, Doppelung oder Verlust:',runs)
