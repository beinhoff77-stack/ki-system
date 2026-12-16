const fs=require('node:fs'), path=require('node:path'), assert=require('node:assert/strict');
const file=path.join(__dirname,'R1.test.cjs');
const source=fs.readFileSync(file,'utf8').split('const html=original;')[0];
const {setup,run,html}=new Function('require','__dirname',source+'\nreturn {setup,run,html:original};')(require,__dirname);
const failures=[];
function test(name,fn){try{fn();console.log(name,'OK')}catch(e){failures.push(name+': '+e.message);console.error(name,e.message)}}
function finish(h,mode='skip'){
 for(let i=0;i<500;i++){
  if(h.btn('#root','Später üben')){h.click('#root','Später üben');continue}
  if(h.btn('#root','Zur Übersicht'))return;
  if(h.btn('#root','Weiter')){h.click('#root','Weiter');continue}
  const q=h.read('step');
  if(h.btn('#act','Weiß ich noch nicht')){
   if(mode==='help' && q.typ==='tippen'){
    h.doc.getElementById('answer').value='qzxqzx';h.click('#act','Prüfen');
    const b=h.btn('#act',q.ok[0]);assert.ok(b);b.click();
   } else h.click('#act','Weiß ich noch nicht');
   continue
  }
  throw Error('Unbekannte Ansicht '+h.doc.querySelector('h1').textContent)
 }
 throw Error('Schleifenlimit')
}
for(let stage=0;stage<3;stage++){
 test('Etappe '+(stage+1)+' überspringen und offene Aufgaben',()=>{
  const h=setup(html);for(let i=0;i<stage;i++)run(h,i,'right');
  h.doc.querySelectorAll('#list button')[stage].click();h.click('#root','Etappe beginnen');
  finish(h);
  assert.equal(h.read('completedStatus(state, DATA[current])'),'Durchlaufen · noch offen');
  const keys=JSON.parse(h.read('JSON.stringify(practiceList(state).map(q=>[q.key,q.phase]))'));
  assert.equal(new Set(keys.map(x=>x[0])).size,keys.length);
  assert.ok(keys.every(x=>['pruefen','wortde','wortla'].includes(x[1])));
  for(const phase of ['pruefen','wortde','wortla'])
   assert.equal(keys.filter(x=>x[1]===phase).length,h.read(phase==='pruefen'?"DATA[current].tasks.filter(q=>q.phase==='pruefen').length":"DATA[current].words.length"));
  const snapshot=h.read('JSON.stringify(originalResult(state))');
  const label=h.doc.querySelectorAll('#root button').find(b=>b.textContent.startsWith('Nur offene Aufgaben üben'));
  assert.ok(label);label.click();finish(h,'skip');
  assert.equal(h.read('JSON.stringify(originalResult(state))'),snapshot);
  assert.equal(h.read('completedStatus(state.snapshot, DATA[current])'),'Durchlaufen · noch offen');
 });
}
test('Pause nach Feedback',()=>{
 const h=setup(html);h.doc.querySelectorAll('#list button')[0].click();h.click('#root','Etappe beginnen');
 while(!h.btn('#act','Weiß ich noch nicht'))h.click('#root','Weiter');
 h.click('#act','Weiß ich noch nicht');
 const before=h.read('JSON.stringify([state.at,state.results,state.practice])');
 h.doc.getElementById('home').click();h.doc.querySelectorAll('#list button')[0].click();
 assert.equal(h.read('JSON.stringify([state.at,state.results,state.practice])'),before);
 h.click('#root','Weiter');
});
function openPractice(h){
 const b=h.doc.querySelectorAll('#root button').find(b=>b.textContent.startsWith('Nur offene Aufgaben üben'));
 assert.ok(b,'Offene Übung fehlt');b.click()
}
function naechsterTag(h){
 h.read('window.testTag=(window.testTag||0)+1;window.VIA_Tag=()=>new Date(Date.UTC(2099,0,window.testTag)).toISOString().slice(0,10);finish()')
}
function round(h,target,action){
 let seen=0;
 for(let i=0;i<500;i++){
  if(h.btn('#root','Zur Übersicht'))return seen;
  if(h.btn('#root','Weiter')){h.click('#root','Weiter');continue}
  const q=h.read('step');
  if(q.key===target){seen++;action(h,q)}
  else h.click('#act','Weiß ich noch nicht');
 }
 throw Error('Schleifenlimit')
}
test('Wort zweimal übersprungen benötigt einen freien Erfolg',()=>{
 const h=setup(html);h.doc.querySelectorAll('#list button')[0].click();h.click('#root','Etappe beginnen');finish(h);
 const key=h.read("practiceList(state).find(q=>q.phase==='wortla').key");
 openPractice(h);assert.equal(round(h,key,h=>h.click('#act','Weiß ich noch nicht')),1);
 assert.equal(h.read('state.practice['+key+'].left'),1);
});
test('Hilfswahl zweimal richtig benötigt einen freien Erfolg',()=>{
 const h=setup(html);h.doc.querySelectorAll('#list button')[0].click();h.click('#root','Etappe beginnen');finish(h);
 const key=h.read("practiceList(state).find(q=>q.typ==='tippen').key");
 for(let i=0;i<2;i++){
  openPractice(h);round(h,key,(h,q)=>{
   h.doc.getElementById('answer').value='qzxqzx';h.click('#act','Prüfen');
   h.click('#act',q.ok[0]);
  });
  assert.equal(h.read('state.practice['+key+'].left'),1);
 }
});
test('Falsche Auswahl zweimal verlangt zwei getrennte freie Erfolge',()=>{
 const h=setup(html);h.doc.querySelectorAll('#list button')[0].click();h.click('#root','Etappe beginnen');finish(h);
 const key=h.read("practiceList(state).find(q=>q.typ==='wahl' && q.phase==='pruefen')?.key");
 assert.notEqual(key,undefined);
 function bisZumZiel(){
  // Nur dieses Ziel durchgängig falsch lösen. Die übrigen Aufgaben bleiben
  // unter den normalen Grenzen erreichbar, auch wenn die Auswahl rotiert.
  naechsterTag(h)
  for(let i=0;!h.read('practiceBatch(state).some(q=>q.key==='+key+')');i++){
   assert.ok(i<10);openPractice(h);finish(h,'skip');naechsterTag(h)
  }
  openPractice(h)
 }
 for(let i=0;i<2;i++){
  bisZumZiel();assert.equal(round(h,key,(h,q)=>{
   const b=h.doc.querySelectorAll('#act button').find(b=>!q.ok.includes(b.textContent)&&b.textContent!=='Weiß ich noch nicht');
   assert.ok(b);b.click()
  }),1)
 }
 assert.equal(h.read('state.practice['+key+'].left'),2);
 const original=h.read('JSON.stringify(state.snapshot)');
 for(const left of [1,0]){
  bisZumZiel();
  assert.equal(round(h,key,(h,q)=>{
   h.click('#act',q.ok[0]);
   const before=h.read('JSON.stringify(state.practice)');
   h.doc.getElementById('home').click();h.doc.querySelectorAll('#list button')[0].click();
   assert.equal(h.read('JSON.stringify(state.practice)'),before);
   assert.equal(h.doc.getElementById('result').textContent.includes('weiteren Runde'),left===1);
  }),1);
  assert.equal(h.read('state.practice['+key+'].left'),left);
  assert.equal(h.read('JSON.stringify(state.snapshot)'),original);
 }
 assert.equal(h.read('practiceList(state).some(q=>q.key==='+key+')'),false);
});
test('Positivweg bleibt bei Übung unverändert',()=>{
 const h=setup(html);run(h,0,'right');
 const label=h.doc.querySelectorAll('#list button')[0].textContent;
 assert.ok(label.includes('Heute selbst gelöst'));
 h.doc.querySelectorAll('#list button')[0].click();h.click('#root','Diese Etappe neu üben');h.click('#root','Etappe beginnen');finish(h);h.click('#root','Zur Übersicht');
 assert.ok(h.doc.querySelectorAll('#list button')[0].textContent.includes('Heute selbst gelöst'));
});
test('Einzelne Wortseite, Hilfe und erfolgreicher Abschluss ohne Aufwertung',()=>{
 const h=setup(html);

 run(h,0,'words');
 h.doc.querySelectorAll('#list button')[0].click();
 assert.equal(h.read('state.queue.filter(q=>q.retry&&q.la).length'),4);
 assert.equal(h.read('practiceList(state).length'),4,'Direkte Wiederholung nach Lösung ist keine eigene Runde');
 const original=h.read('JSON.stringify(originalResult(state))');
 for(let i=0;i<4;i++){
  const offen=new Set(h.read('practiceList(state).map(q=>q.key)'))
  assert.equal(offen.size,4)
  // Gezeigte Auswahlalternativen können weitere Wörter vorwegnehmen.
  for(let r=0;offen.size;r++){
   assert.ok(r<6)
   naechsterTag(h);openPractice(h)
   assert.ok(h.read("state.queue.every(q=>q.phase==='wortla'&&q.retry)"))
   while(!h.read('state.done')){
    const q=h.read('step')
    if(!offen.delete(q.key))h.click('#act','Weiß ich noch nicht')
    else if(i<2){
     h.doc.getElementById('answer').value='?';h.click('#act','Prüfen')
     h.click('#act',h.read('state.choice.find(v=>!valid(v,step))'))
    }else{
     h.doc.getElementById('answer').value=q.ok[0];h.click('#act','Prüfen')
    }
    h.click('#root','Weiter')
   }
   assert.equal(h.read('JSON.stringify(state.snapshot)'),original)
  }
  assert.equal(h.read('practiceList(state).length'),i===3?0:4)
 }
 assert.ok(!h.read('learningEvidence(state.snapshot,DATA[0]).passed'));
 assert.ok(!h.doc.querySelectorAll('#root button').some(b=>b.textContent.startsWith('Nur offene')));
});
if(failures.length){console.error(failures.join('\n'));process.exitCode=1}
