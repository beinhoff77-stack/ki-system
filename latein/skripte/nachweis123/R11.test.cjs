'use strict'
// 1931 R11 · Produktion einer Form, keine Zwei-Teile-Sortierung.
// Verwendet die echte Spielfolge in der DOM-Simulation von R1.
const assert=require('node:assert/strict'), fs=require('node:fs'), vm=require('node:vm')
const prefix=fs.readFileSync(__dirname+'/R1.test.cjs','utf8').split('function run(')[0]
const {setup,original}=vm.runInThisContext('(function(require,__dirname){'+prefix+';return {setup,original}})')(require,__dirname)
const html=process.argv[2]==='--paket'?fs.readFileSync(process.argv[3],'utf8'):original
const cases=[
 ['Stamm','sedēre',['sedē','sedre','sedē re','clāmāre'],/Stamm/,/sedē-/],
 ['Mehrzahl auf -ae','dominae',['domina','dominī','domin ae','amīcae'],/Nominativ Plural/,/domina/],
 ['Verbzahl','clāmant',['clāmat','clāmāre','clāma nt','sedent'],/sie rufen/,/Mehrere/]
]
const norm=s=>s.normalize('NFD').replace(/\u0304/g,'').toLowerCase()
for(const [i,[goal,answer,wrong,question,cue]] of cases.entries()){
 const {read,doc,click}=setup(html)
 const a=read('DATA.map(tasks)')[i]
 const pos=a.findIndex(q=>q.phase==='ueben'&&q.ziel===goal)
 assert.ok(pos>=0)
 const q=a[pos], label='E'+(i+1)+' Schritt '+(pos+1)
 assert.equal(q.typ,'tippen',label)
 assert.equal(q.optionen.length,0)
 assert.ok(!q.join)
 assert.match(q.frage,question)
 assert.match(q.beispiel,cue)
 assert.ok(!norm(q.frage+' '+q.beispiel).includes(norm(answer)))
 // E1 kennt die Grundform von der Wortkarte. Neue Flexionsformen erst selbst bilden.
 if(i>0)for(const step of a.slice(0,pos)){
   const contents=JSON.stringify(step).replace(/\s*[|·-]\s*/gu,'')
   assert.ok(!norm(contents).includes(norm(answer)),label+' Lösung vorweggenommen')
 }
 assert.ok(a.slice(0,pos).some(r=>r.phase==='regel'&&r.x.body.includes(['-re','-ae','-nt'][i])))
 assert.ok(a.slice(pos+1).some(r=>r.phase==='pruefen'&&r.ziel===goal&&r.typ==='tippen'))
 const valid=read('valid')
 for(const input of [answer,norm(answer),answer.toUpperCase()+'.'])assert.ok(valid(input,q),input)
 for(const input of wrong)assert.ok(!valid(input,q),input)
 // Übung samt Unterstützung darf weder den ersten Nachweis noch den Nachholbedarf verändern.
 for(const mode of ['frei','Hilfe','Fehler','bekannt','auslassen']){
   read('current='+i+';state=session[current];state.queue=tasks(DATA[current]);state.at='+pos+';state.pending=null;state.choice=null;render()')
   const one=s=>doc.querySelector(s)
   assert.ok(one('#answer')&&!one('#pieces')&&!one('#act .wide'))
   if(mode==='auslassen')click('#act','Weiß ich noch nicht')
   else{
     one('#answer').value=mode==='frei'?norm(answer):mode==='bekannt'?wrong[0]:'qzxqzx'
     click('#act','Prüfen')
     if(mode!=='frei'&&mode!=='bekannt'){
       const opts=doc.querySelectorAll('#act .wide').map(b=>b.textContent)
       assert.equal(new Set(opts.map(norm)).size,3)
       assert.equal(opts.filter(v=>valid(v,q)).length,1)
       click('#act',mode==='Hilfe'?answer:opts.find(v=>!valid(v,q)))
     }
   }
   const result=one('#result').textContent
   assert.ok(result.includes(answer)&&result.includes(q.warum),label)
   assert.ok(result.startsWith({bekannt:'Noch nicht richtig',frei:'Richtig',Hilfe:'Richtig mit Auswahl',Fehler:'Diese Auswahl ist falsch',auslassen:'Schau noch einmal hin'}[mode]),result)
   assert.equal(read('Object.keys(state.results).length+Object.keys(state.practice).length'),0)
 }
 console.log(label,answer,'OK')
}
