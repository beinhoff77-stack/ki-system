'use strict'
// Node >=18, synthetische Zustände. Keine Speicherung.
const {test}=require('node:test')
const a=require('node:assert/strict')
const {start,sitzung,plan,buche}=require('../../unterricht/klasse6/Faelligkeit.js')
const tag='2026-12-15', morgen='2026-12-16'
const ziel=(id,extra={})=>({id,art:'wort',rang:'C',stufe:3,eingefuehrt:true,faellig:tag,...extra})
const grammatik=id=>ziel(id,{art:'grammatik'})
const menge=(n,fn=ziel)=>Array.from({length:n},(_,i)=>fn('z'+i))
const laden=s=>JSON.parse(JSON.stringify(s))
const ids=(s,o)=>plan(s,o).map(z=>z.id)
const frei=(s,id)=>buche(s,id,'frei',12)
function spiele(s,o) {
  for(let z;(z=plan(s,o)[0]);) s=buche(s,z.id,'frei',z.sekunden,o)
  return s
}
test('0 oder 3 fällig, kein Auffüllen und keine Vorgriffe',()=>{
  const rest=[ziel('spaeter',{faellig:morgen}),ziel('zusatz',{rang:'E'}),ziel('neu',{eingefuehrt:false}),ziel('erst',{stufe:0,faellig:null})]
  a.deepEqual(plan(start(tag,rest)),[])
  a.deepEqual(ids(start(tag,rest.concat(menge(3)))),['z0','z1','z2'])
  a.deepEqual(plan(start(tag,menge(3)),{sitzung:{wort:0}}),[])
})
test('100 fällig, Rest bleibt über JSON-Rundreise und getrennte Stände',()=>{
  const alt=start(tag,menge(100)), b=start(tag,[grammatik('anderes')])
  let s=spiele(alt)
  a.equal(s.runde.wort,15)
  a.equal(s.ziele.filter(x=>x.faellig===tag).length,85)
  a.deepEqual(plan(laden(s)),[])
  a.deepEqual(ids(laden(b)),['anderes'])
  s=spiele(sitzung(laden(s),tag))
  a.equal(s.heute.wort,30)
  a.deepEqual(plan(sitzung(s,tag)),[])
  a.equal(s.ziele.filter(x=>x.faellig===tag).length,70)
  a.equal(alt.ziele.filter(x=>x.faellig===tag).length,100)
})
test('Grammatik 0–5/10, beide Zeitgrenzen samt Korrektur',()=>{
  const mix=start(tag,[...menge(20,grammatik),...menge(30,i=>ziel('w'+i))])
  const s=spiele(mix)
  a.deepEqual(s.runde,{wort:10,grammatik:5,sekunden:295})
  const t=spiele(sitzung(s,tag))
  a.deepEqual(t.heute,{wort:20,grammatik:10,sekunden:590})
  a.deepEqual(plan(sitzung(t,tag)),[])
  a.deepEqual(plan(mix,{sitzung:{sekunden:11}}),[])
  const lang=buche(mix,'z0','fehler',312)
  a.deepEqual(plan(lang),[])
  a.equal(plan(sitzung(lang,tag))[0].vergleich,true)
})
test('Fehler und Voraussetzungen vor Wichtigkeit, älteste mitbedenken',()=>{
  const s=start(tag,[ziel('alt',{rang:'D',faellig:'2026-12-13'}),ziel('B',{rang:'B'}),ziel('A',{rang:'A'}),ziel('C'),ziel('vor',{rang:'D'}),ziel('fehler',{fehlerfolge:1})])
  a.deepEqual(ids(s,{voraussetzungen:['vor']}),['fehler','vor','A','B','alt','C'])
  a.equal(ids(start(tag,[ziel('A',{rang:'A'}),ziel('C',{faellig:'2026-11-01'})]))[0],'C')
})
test('14 Tage Pause ohne Abstieg. Datum ab Abruf, Erfolg nur einmal',()=>{
  const s=sitzung(start(tag,[ziel('x')]),'2026-12-29')
  a.equal(plan(s)[0].stufe,3)
  const t=frei(s,'x')
  a.equal(t.ziele[0].faellig,'2027-01-12')
  a.equal(frei(t,'x').ziele[0].stufe,4)
  a.deepEqual(plan(t),[])
})
test('Unterricht zählt nur belegtes Teilziel, keine zusätzliche Wiederholung',()=>{
  const s=start(tag,['genitiv','bedeutung','genus'].map(x=>ziel(x)))
  const t=buche(s,'genitiv','fehler',0,{unterricht:true})
  a.deepEqual(t.ziele.slice(1),s.ziele.slice(1))
  const u=buche(s,'bedeutung','frei',0,{unterricht:true})
  a.deepEqual(ids(u),['genitiv','genus'])
  a.deepEqual(u.heute,s.heute)
  a.equal(u.ziele[1].stufe,4)
})
test('Drei Fehler bei 97 Erfolgen bleiben einzeln offen, Vergleich nur im Budget',()=>{
  let s=start(tag,menge(100))
  for (let i=0;i<100;i++) s=buche(s,'z'+i,i<3?'fehler':'frei',0,{unterricht:true})
  a.deepEqual(ids(s),['z0','z1','z2'])
  s=spiele(s,{sitzung:{wort:2}})
  a.equal(s.ziele.filter(x=>x.offen).length,3)
  a.deepEqual(ids(sitzung(s,morgen)),['z0','z1','z2'])
})
test('Fehlerfolge −1, −2, zurück auf 1. Vergleich ist kein freier Nachweis',()=>{
  let s=start(tag,[ziel('x',{stufe:7})])
  for (const [d,stufe] of [[tag,6],[morgen,4],['2026-12-17',1]]) {
    s=buche(sitzung(s,d),'x','fehler',9)
    a.equal(plan(s)[0].vergleich,true)
    s=frei(s,'x')
    a.deepEqual(plan(s),[])
    a.equal(s.ziele[0].stufe,stufe)
  }
  s=frei(sitzung(s,'2026-12-18'),'x')
  a.equal(s.ziele[0].stufe,1)
  a.equal(frei(sitzung(s,'2026-12-19'),'x').ziele[0].stufe,2)
  const hoch=buche(start(tag,[ziel('x',{stufe:7})]),'x','fehler',12)
  a.equal(frei(sitzung(hoch,morgen),'x').ziele[0].faellig,'2026-12-23')
})
test('Unsicher, Hilfe, Überspringen und ungeklärt ohne Aufstieg',()=>{
  const s=start(tag,[ziel('x',{stufe:3})])
  for (const [erg,datum] of [['unsicher','2026-12-19'],['hilfe',morgen],['offen',tag]]) {
    const t=buche(s,'x',erg,20)
    a.equal(t.ziele[0].stufe,3)
    a.equal(t.ziele[0].faellig,datum)
    a.deepEqual(plan(t),[])
    a.equal(plan(sitzung(t,datum===tag?morgen:datum))[0].id,'x')
  }
})
test('Pilotwerte je Bereich überschreibbar. Stufe 0 nach Erstabruf',()=>{
  const s=start(tag,[ziel('w',{rang:'A'}),{...grammatik('g'),rang:'A'},ziel('n',{stufe:0,faellig:null})])
  a.equal(frei(s,'w').ziele[0].faellig,'2026-12-22')
  a.equal(frei(s,'g').ziele[1].faellig,'2026-12-22')
  a.equal(frei(s,'n').ziele[2].faellig,morgen)
  a.equal(buche(s,'g','frei',25,{abstand:{grammatik:{A:[1,3,5,9,15,30,90]}}}).ziele[1].faellig,'2026-12-24')
  const t=start(tag,[ziel('w',{rang:'A',stufe:2}),{...grammatik('g'),rang:'A',stufe:2}])
  a.equal(frei(t,'w').ziele[0].faellig,'2026-12-19')
  a.equal(frei(t,'g').ziele[1].faellig,'2026-12-18')
})
test('Fehlerhafte Eingaben verändern den Stand nicht',()=>{
  a.throws(()=>start(tag,[ziel('x'),ziel('x')]))
  a.throws(()=>start('2027-02-29'))
  a.throws(()=>start(tag,[ziel('x',{stufe:8})]))
  a.throws(()=>buche(start(tag,[ziel('x')]),'x','frei',-1))
  a.throws(()=>sitzung(start(tag),'2026-12-14'))
})
test('Auch bei nur einem Abruf je Lerntag wird das älteste Ziel berücksichtigt',()=>{
  let s=start(tag,[ziel('alt',{rang:'D',stufe:7,faellig:'2026-12-10'}),...menge(10,i=>ziel(i,{rang:'A'}))])
  for (let i=15;i<=18;i++) {
    s=sitzung(s,'2026-12-'+i)
    s=spiele(s,{tag:{wort:1}})
  }
  a.equal(plan(sitzung(laden(s),'2026-12-19'))[0].id,'alt')
})
test('Mehrere offene Versuche am selben Tag verschieben den frühesten Termin nicht',()=>{
  const s=start(tag,[ziel('x',{stufe:7})])
  for (const [erster,termin] of [['hilfe',morgen],['offen',tag]]) {
    const t=buche(s,'x',erster,10)
    for (const folge of ['unsicher','hilfe','offen','fehler']) {
      const u=buche(t,'x',folge,0,{unterricht:true})
      a.equal(u.ziele[0].faellig,termin,erster+' → '+folge)
      a.equal(plan(sitzung(u,morgen))[0].id,'x')
    }
  }
  const unsicher=buche(s,'x','unsicher',12)
  a.equal(unsicher.ziele[0].faellig,'2027-02-13')
  a.equal(buche(unsicher,'x','hilfe',0,{unterricht:true}).ziele[0].faellig,morgen)
})
test('Weitere Unterrichtsantworten verbrauchen den Vergleich nicht',()=>{
  const t=buche(start(tag,[ziel('x')]),'x','fehler',5)
  for (const erg of ['frei','hilfe','offen','unsicher','fehler']) {
    const u=buche(t,'x',erg,0,{unterricht:true})
    a.equal(plan(u)[0]?.vergleich,true,erg)
    const v=frei(u,'x')
    a.deepEqual(plan(v),[])
    a.equal(v.ziele[0].vergleichErgebnis,'frei')
    a.equal(v.ziele[0].faellig,morgen)
    a.deepEqual(plan(buche(v,'x','fehler',0,{unterricht:true})),[])
  }
})
test('Ein neuer Vergleich übernimmt kein früheres Ergebnis',()=>{
  const t=frei(buche(start(tag,[ziel('x')]),'x','fehler',5),'x')
  a.equal(t.ziele[0].vergleichErgebnis,'frei')
  const u=buche(sitzung(laden(t),morgen),'x','fehler',7)
  a.equal(plan(u)[0].vergleich,true)
  a.equal(plan(u)[0].vergleichErgebnis,undefined)
  a.equal(t.ziele[0].vergleichErgebnis,'frei')
})
test('Vorzeitige unsichere Unterrichtsantwort verschiebt den nächsten Abruf nicht nach hinten',()=>{
  const s=start(tag,[ziel('x',{stufe:7,faellig:morgen})])
  const t=buche(s,'x','unsicher',0,{unterricht:true})
  a.equal(t.ziele[0].faellig,morgen)
  a.equal(t.ziele[0].stufe,7)
  a.deepEqual(ids(sitzung(t,morgen)),['x'])
})
