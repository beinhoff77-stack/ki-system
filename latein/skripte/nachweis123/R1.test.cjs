const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const original = fs.readFileSync(path.resolve(__dirname, '../../unterricht/klasse6/Paket123.html'), 'utf8');

// Kleiner DOM-Ersatz für die tatsächlich verwendeten Ansichten und Klicks.
// Kein Browserlayout, keine Netzverbindung.
const decode = s => s.replace(/&quot;/g,'"').replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&amp;/g,'&');
class Element {
  constructor(tag, doc) { this.tag=tag; this.doc=doc; this.children=[]; this.attrs={}; this.disabled=false; this.own=''; }
  set innerHTML(html) {
    this.children=[]; this.own='';
    const stack=[this];
    for (const token of String(html).match(/<[^>]+>|[^<]+/g)||[]) {
      if (token.startsWith('</')) { if(stack.length>1) stack.pop(); }
      else if (token.startsWith('<')) {
        const m=token.match(/^<([\w-]+)([\s\S]*)>/); if(!m) continue;
        const e=new Element(m[1].toLowerCase(),this.doc);
        for(const a of m[2].matchAll(/([\w-]+)="([^"]*)"/g)) e.attrs[a[1]]=decode(a[2]);
        e.className=e.attrs.class||''; e.id=e.attrs.id;
        stack.at(-1).append(e);
        if(!['input','br','hr','img','meta','link'].includes(e.tag) && !token.endsWith('/>')) stack.push(e);
      } else stack.at(-1).own+=decode(token);
    }
  }
  set textContent(s) { this.children=[]; this.own=String(s); }
  get textContent() { return this.own+this.children.map(c=>c.textContent).join(''); }
  append(e) { e.parent=this; this.children.push(e); }
  replaceChildren() { this.children=[]; this.own=''; }
  matches(s) { return s[0]==='#' ? this.id===s.slice(1) : s[0]==='.' ? (this.className||'').split(' ').includes(s.slice(1)) : this.tag===s; }
  querySelectorAll(selector) {
    const parts=selector.split(/\s+/), found=[];
    function visit(e) {
      if(e.matches(parts.at(-1))) {
        let p=e.parent, i=parts.length-2;
        while(p && i>=0) { if(p.matches(parts[i])) i--; p=p.parent; }
        if(i<0) found.push(e);
      }
      e.children.forEach(visit);
    }
    this.children.forEach(visit); return found;
  }
  querySelector(s) { return this.querySelectorAll(s)[0]||null; }
  get isConnected() { return this === this.doc || !!this.parent?.isConnected; }
  focus() {}
  click() {
    assert.ok(!this.disabled,'Gesperrter Klick');
    if(this.onclick) return this.onclick();
    if(this.tag==='button' && this.attrs.type==='submit') {
      let p=this.parent; while(p && p.tag!=='form') p=p.parent;
      if(p && p.onsubmit) return p.onsubmit({preventDefault(){}});
    }
  }
}
function setup(html) {
  const doc=new Element('document');
  doc.doc=doc; doc.createElement=tag=>new Element(tag,doc);
  doc.getElementById=id=>doc.querySelector('#'+id);
  doc.innerHTML='<header><button id="home">Etappen</button></header><main id="root"></main>';
  const ctx=vm.createContext({document:doc, window:{scrollTo(){}}, console});
  const script=html.match(/<script>([\s\S]*?)<\/script>/)[1];
  vm.runInContext(script,ctx);
  const read=s=>vm.runInContext(s,ctx);
  const btn=(scope,label)=>doc.querySelectorAll(scope+' button').find(b=>b.textContent.trim()===label);
  return {doc,read,btn,click:(scope,label)=>{const b=btn(scope,label); assert.ok(b,'Fehlt: '+label); b.click();}};
}
const normalize=s=>s.toLowerCase().normalize('NFD').replace(/\u0304/g,'').normalize('NFC').replace(/ß/g,'ss').replace(/[.,!?„“”"«»]/g,' ').trim().replace(/\s+/g,' ');
function run(h,stage,mode,resume=false) {
  const {doc,read,btn,click}=h;
  doc.querySelectorAll('#list button')[stage].click();
  if(!resume) click('#root','Etappe beginnen');
  let missedWords=[], rule=false, deep=0, retries=0, nonsense=0;
  for(let count=0;count<300;count++) {
    if(btn('#root','Zur Übersicht')) {
      const heading=doc.querySelector('h1').textContent;
      const body=doc.querySelector('#root').textContent;
      const next=btn('#root','Zur nächsten Etappe');
      if(stage<2) assert.ok(next && !next.disabled,'Weiterlernen fehlt');
      click('#root','Zur Übersicht');
      return {heading,body,overview:doc.querySelectorAll('#list button')[stage].textContent,missedWords,rule,deep,retries,nonsense};
    }
    const skip=btn('#act','Weiß ich noch nicht');
    if(skip) {
      const q=read('step');
      if(q.retry) retries++;
      if(q.vertiefung) deep++;
      if(!q.retry && ((mode==='only'+q.phase && !missedWords.length)||(mode==='pair'&&q.la==='nōn'))){
        missedWords.push(q.la);skip.click()
      } else if(mode==='skip' || (mode==='rule' && !rule && q.phase==='pruefen' && read('DATA[current].parallel').some(p=>p.ziel===q.ziel))) {
        if(mode==='rule') rule=true;
        skip.click();
      } else if(mode==='words' && !q.retry && q.phase==='wortla' && missedWords.length<4) {
        missedWords.push(q.la); skip.click();
      } else if(mode==='nonsense' && q.typ==='tippen' && !q.retry) {
        doc.getElementById('answer').value='qzxqzx'; nonsense++; click('#act','Prüfen');
        click('#act','Auswahl überspringen');
      } else if(q.typ==='tippen') {
        doc.getElementById('answer').value=q.ok[0]; click('#act','Prüfen');
      } else if(q.typ==='wahl') {
        const b=doc.querySelectorAll('#act button').find(b=>normalize(b.textContent)===normalize(q.ok[0]));
        assert.ok(b,'Antwort fehlt'); b.click();
      } else {
        const pieces=doc.querySelectorAll('#pieces button');
        const normPieces=s=>q.join?normalize(s).replace(/ /g,''):normalize(s);
        function order(prefix,left) {
          const joined=prefix.map(b=>b.textContent).join(q.join?'':' ');
          if(!left.length) return normPieces(joined)===normPieces(q.ok[0]) ? prefix : null;
          for(const b of left) {
            const next=[...prefix,b].map(x=>x.textContent).join(q.join?'':' ');
            if(normPieces(q.ok[0]).startsWith(normPieces(next))) {
              const found=order([...prefix,b],left.filter(x=>x!==b)); if(found) return found;
            }
          }
          return null;
        }
        const seq=order([],pieces); assert.ok(seq,'Bausteine fehlen: '+JSON.stringify({q,pieces:pieces.map(b=>b.textContent)}));
        seq.forEach(b=>b.click()); click('#act','Prüfen');
      }
    } else if(btn('#root','Weiter')) click('#root','Weiter');
    else throw Error('Unbekannte Ansicht bei Schritt '+count+': '+doc.querySelector('#root').textContent.slice(0,160));
  }
  throw Error('Abbruchlimit erreicht');
}
const html=original;
assert.ok(!html.includes("version='1.0.0-rc3'"), 'Produktionsfassung erwartet');

{
  const h=setup(html), list=()=>h.doc.querySelectorAll('#list button');
  assert.ok(list()[0].textContent.includes('Beginnen'));
  assert.ok(list()[1].disabled && list()[1].textContent.includes('nach Etappe 1'));
  list()[0].click(); h.click('#root','Etappe beginnen'); h.click('#root','Weiter');
  h.doc.getElementById('home').click();
  assert.ok(list()[0].textContent.includes('Fortsetzen'));
  list()[0].click(); assert.ok(h.doc.querySelector('h1').textContent.includes('Wort 2'));
}
const failures=[];
for(let stage=0;stage<3;stage++) for(const mode of ['skip','right','rule','words','nonsense']) {
  try {
  const h=setup(html);
  for(let prior=0;prior<stage;prior++) run(h,prior,'skip');
  const r=run(h,stage,mode);
  const expected=mode==='right'?'Heute selbst gelöst':'Durchlaufen · noch offen';
  assert.ok(r.heading.includes(expected),JSON.stringify({stage,mode,heading:r.heading}));
  assert.ok(r.overview.includes(expected),JSON.stringify({stage,mode,overview:r.overview}));
  if(mode==='rule') assert.ok(r.rule && r.deep>0,'Vertiefung fehlt');
  if(mode==='words') {
    assert.equal(r.missedWords.length,4); assert.ok(r.retries>0);
    for(const word of r.missedWords){
      const q=h.read('state.queue').find(x=>x.la===word&&x.phase==='wortla')
      assert.ok(r.body.includes('Schritt '+(q.key+1)+' · Latein'))
      assert.ok(!r.body.includes(word+' · Latein'))
    }
  }
  if(mode==='nonsense') assert.ok(r.nonsense>0);
  if(mode==='right') {
    h.doc.querySelectorAll('#list button')[stage].click();
    h.click('#root','Diese Etappe neu üben');
    h.click('#root','Etappe beginnen');
    h.doc.getElementById('home').click();
    const activeLabel=h.doc.querySelectorAll('#list button')[stage].textContent;
    assert.ok(activeLabel.includes(expected),'Erstnachweis während Wiederholung nicht sichtbar: '+activeLabel);
    const replay=run(h,stage,'skip',true);
    assert.ok(replay.heading.includes('Wiederholung abgeschlossen'));
    assert.ok(replay.overview.includes(expected),'Erstnachweis nach Wiederholung verloren');
  }
  console.log('Etappe',stage+1,mode,'OK');
  } catch(e) { failures.push({stage:stage+1,mode,error:e.message}); }
}
assert.deepEqual(failures,[],'Fehlgeschlagene Lernwege');

// Getrennte Erstversuche. Auch eine erfolgreiche Nachprobe behält den ersten Stand.
const blindWort=[
 'laborare clamare non sedere et gaudere properare debere',
 'domina amica servus amicus serva dominus familia',
 'otium sed nam negotium etiam nunc'
]
for(const [stage,zeile] of blindWort.entries()){
 const w=zeile.split(' '), n=w.length
 for(const phase of ['wortde','wortla']){
  const h=setup(html)
  for(let i=0;i<stage;i++)run(h,i,'right')
  const {read,doc,click}=h
  const lat=read('tasks(DATA['+stage+']).filter(q=>q.phase==="wortla")')
  assert.equal(lat.length,n)
  for(const [j,q] of lat.entries()){
    assert.match(q.frage,/Lernwort/)
    assert.ok(read('valid')(w[j],q),w[j])
  }
  const mode='only'+phase
  const result=run(h,stage,mode)
  assert.equal(result.retries,1)
  const seen=body=>{
   for(const [p,label] of [['wortla','Deutsch → Latein'],['wortde','Latein → Deutsch']]){
     assert.ok(body.includes(label+' · '+(p===phase?n-1:n)+' von '+n),body)
   }
  }
  seen(result.body)
  doc.querySelectorAll('#list button')[stage].click()
  const snapshot=read('JSON.stringify(originalResult(state))')
  assert.ok(!h.btn('#root','Nur offene Aufgaben üben (1)'))
  read('window.VIA_Tag=()=>"2099-01-01";finish()')
  click('#root','Nur offene Aufgaben üben (1)')
  doc.getElementById('answer').value=read('step.ok[0]')
  click('#act','Prüfen');click('#root','Weiter')
  seen(doc.querySelector('#root').textContent)
  assert.equal(read('JSON.stringify(state.snapshot)'),snapshot)
  assert.equal(read('practiceList(state).length'),0)
  assert.equal(read('learningEvidence(state.snapshot,DATA[current]).passed'),false)
 }
}
{
 const h=setup(html),{read,click,doc}=h
 const result=run(h,0,'pair')
 assert.equal(result.retries,1)
 assert.equal(read("state.correction.rest.length"),1)
 doc.querySelectorAll('#list button')[0].click()
 const base=read('JSON.stringify(originalResult(state))')
 for(const phase of ['wortde','wortla']){
   assert.ok(!h.btn('#root','Nur offene Aufgaben üben (1)'))
   read('window.VIA_Tag=()=>"2099-01-0'+(phase==='wortde'?1:2)+'";finish()')
   click('#root','Nur offene Aufgaben üben (1)')
   assert.equal(read('step.phase'),phase)
   assert.equal(read('step.la'),'nōn')
   doc.getElementById('answer').value=read('step.ok[0]')
   click('#act','Prüfen');click('#root','Weiter')
   assert.equal(read('JSON.stringify(state.snapshot)'),base)
 }
 assert.equal(read('practiceList(state).length'),0)
 read('window.VIA_Tag=()=>"2099-01-03"')
 for(const gap of [0,1,2]){
   const sample=read('tasks(DATA[0])')
   const both=sample.filter(q=>q.la==='nōn')
   const queue=[both[0],...[sample[26],sample[31]].slice(0,gap),both[1]]
   const practice=Object.fromEntries(queue.map(q=>[q.key,{left:1}]))
   const batch=read('practiceBatch')
   const first=batch({queue,practice})
   assert.equal(first.length,gap+(gap<2?1:2))
   const second=batch({focused:true,queue:first,practice,snapshot:{queue}})
   if(gap<2)assert.equal(second[0].phase,'wortla')
 }
}
console.log('21 Rückrichtungen, sechs getrennte Erstberichte und beide offenen Wortseiten OK')

// Auch die Lösung einer Wortgruppe kann die Antwort der nächsten Wortkarte sein.
{
 const h=setup(html),queue=h.read('tasks(DATA[0])')
 const batch=h.read('practiceBatch')
 for(const [steps,expected] of [[[39,42],[39]],[[39,42,27,32],[39,27,32,42]],[[26,27,31,34],[26,27,31]]]){
   const subset=steps.map(n=>queue[n-1])
   const practice=Object.fromEntries(subset.map(q=>[q.key,{left:1}]))
   assert.deepEqual(Array.from(batch({queue:subset,practice}),q=>q.key+1),expected)
 }
}
