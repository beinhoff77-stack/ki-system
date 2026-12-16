'use strict'
const fs=require('node:fs'),a=require('node:assert/strict')
const src=fs.readFileSync(__dirname+'/R1.test.cjs','utf8').split('const html=original;')[0]
const {setup,run,original}=new Function('require','__dirname',src+';return {setup,run,original}')(require,__dirname)
const h=setup(original),{read,doc,click}=h,qs=read('DATA.map(tasks)')
for(const e of qs){
 for(const [i,q] of e.entries()){
  if(q.phase==='regel')a.notEqual(e[i+1]?.phase,'regel')
  for(const x of q.alternativen||[])a.ok(read('knownWrong')(x,q))
  if(q.teile)for(const x of q.ok)a.doesNotMatch(read('teilhinweis')(q,x),/fehlt|prüfen/)
 }
}
a.deepEqual(Array.from(qs,e=>e.filter(q=>q.typ==='tippen').length),[25,36,35])
run(h,0,'right');run(h,1,'right')
doc.querySelectorAll('#list button')[2].click();click('#root','Etappe beginnen')
function probe(n,x,re){
 read('state.at='+(n-1)+';state.pending=null;state.choice=null;render()')
 doc.getElementById('answer').value=x;click('#act','Prüfen')
 a.match(doc.querySelector('#root').textContent,re)
 a.notEqual(read('state.results['+(n-1)+']?.first'),true)
}
probe(18,'laborant',/Noch nicht richtig/)
probe(39,'dominae domina die Freunde',/richtig.*richtig.*noch einmal prüfen/)
probe(51,'gaudet',/Noch nicht richtig/)
probe(51,'xyz',/nicht sicher prüfen/)
a.ok(read('knownWrong')('sedet',qs[2][50].nachprobe))
const config=require('../../VOKABELSCORE.json')
for(const [i,expected] of [[4,10,38,78,142],[4,8,32,64,112],[3,7,27,59,107],[2,6,22,46,94]].entries()){
 let start=0,score=0
 for(const [j,s] of config.stufen.entries()){
  const end=s.lernzielABCD[i]
  a.ok(end>start)
  score+=(end-start)*s.faktorBisZiel
  a.equal(score,expected[j])
  start=end
 }
}
console.log('G5 OK')
