'use strict'
const fs=require('node:fs'),a=require('node:assert/strict')
const src=fs.readFileSync(__dirname+'/R1.test.cjs','utf8').split('const html=original;')[0]
const {setup,run,original}=new Function('require','__dirname',src+';return {setup,run,original}')(require,__dirname)
const h=setup(original),isWrong=h.read('eindeutigerTagesfehler')
for(const z of h.read('tagesregeln')){
 for(const q of z.varianten){
  for(const s of [...q.ok,'qqq',''])a.equal(isWrong(q,s,z),false,z.id+' '+s)
 }
}
const et=h.read("tagesregeln.find(x=>x.id==='e3-et').varianten[1]")
a.equal(isWrong(et,'sedet',{id:'e3-et'}),true)
a.equal(isWrong(et,'sedet',{id:'e3-et',vergleich:true}),false)
for(const mode of ['falsch','offen','mit Hinweis','frei']){
 const u=setup(original.replace('<script>',"<script>window.tag='2026-12-15';window.VIA_Tag=()=>window.tag;"))
 run(u,0,'right')
 u.read("window.tag='2026-12-16';for(const z of tagesstand.ziele)if(z.id!=='e1-stamm')z.faellig='2027-02-01';nav()")
 u.doc.getElementById('tagesstart').click()
 const f=u.read('tagesfrage')
 a.equal(f.z.id,'e1-stamm')
 if(mode==='mit Hinweis')u.read('tagesfrage.hinweis=true')
 u.doc.getElementById('tagesantwort').value=mode==='offen'?'qqq':mode==='frei'?f.q.ok[0]:f.q.ok[0]+'re'
 u.click('#root','Prüfen')
 a.equal(u.read('tagesfrage.ergebnis'),mode==='frei'?'frei':mode==='falsch'?'fehler':'offen')
 u.click('#root','Weiter')
 const z=()=>u.read("tagesstand.ziele.find(z=>z.id==='e1-stamm')")
 a.equal(z().fehlerfolge||0,mode==='falsch'?1:0)
 if(mode==='falsch'){
  const stufe=z().stufe
  a.ok(u.read('tagesfrage.z.vergleich'))
  u.doc.getElementById('tagesantwort').value=u.read('tagesfrage.q.ok[0]')
  u.click('#root','Prüfen');u.click('#root','Weiter')
  a.equal(z().stufe,stufe);a.equal(z().fehlerfolge,1)
 }
}
console.log('G7 OK')
