'use strict';
// R2 + R3. Node >=18. Gemeinsame DOM-Simulation aus R1 laden, dessen Tests separat ausführen.
// Alle Zustandsänderungen erfolgen durch UI-Klicks. Kein Browser-/Layoutnachweis.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const base=fs.readFileSync(path.join(__dirname,'R1.test.cjs'),'utf8');
const prefix=base.split('function run(')[0];
assert.match(prefix,/function setup\(html\)/,'DOM-Testhilfe in R1 fehlt');
const {setup,original,normalize}=vm.runInThisContext(
  '(function(require,__dirname){'+prefix+'\nreturn {setup,original,normalize};})'
)(require,__dirname);
const stats={};
function route(mode) {
  const {doc,read,btn,click}=setup(original);
  const all=s=>doc.querySelectorAll(s), one=s=>doc.querySelector(s);
  const submit=s=>{one('#answer').value=s;click('#act','Prüfen');};
  const choices=()=>all('#act .wide').map(b=>b.textContent);
  const list=()=>all('#list button');
  const pause=stage=>{
    const at=read('state.at');
    one('#home').click(); assert.match(list()[stage].textContent,/Fortsetzen/);
    list()[stage].click(); assert.equal(read('state.at'),at);
  };
  const hits=stats[mode]={regular:0,extra:0,wordRetry:0};
  const single=mode==='einzeln';
  for(let stage=0;stage<3;stage++) {
    list()[stage].click(); click('#root','Etappe beginnen');
    const expected=read('state.queue.filter(q=>q.typ==="tippen").length');
    let count=0, extra=0, n=0, aids=0, singleRetry=0;
    while(!btn('#root','Zur Übersicht')) {
      assert.ok(++n<250,'Abbruchlimit');
      if(btn('#root','Weiter')) {click('#root','Weiter');continue;}
      const q=read('step');
      const where='E'+(stage+1)+' '+q.phase+' '+q.ziel+' '+q.beispiel;
      // Einzelne Auswahlhilfe, alle anderen Antworten korrekt.
      if(single && !(q.phase==='wortde' && count===0)){
        if(q.retry) {assert.equal(q.phase,'wortde');singleRetry++;}
        if(q.typ==='tippen') submit(q.ok[0]);
        else if(q.typ==='wahl') click('#act',q.ok[0]);
        else {
          for(const piece of q.ok[0].split(' ')) click('#pieces',piece);
          click('#act','Prüfen');
        }
        assert.ok(one('#result .right'),where);
        continue;
      }
      // Alle Ziele verfehlen. Der Sitzungsdeckel gilt auch bei sechs offenen Zielen.
      if(q.typ!=='tippen') {click('#act','Weiß ich noch nicht');continue;}
      const result=()=>read('state.results[step.key]');
      const at=read('state.at'), prev=JSON.stringify(result());
      if(q.vertiefung) {extra++;hits.extra++;}
      else if(q.retry) hits.wordRetry++;
      else {count++;hits.regular++;}
      if(count===1 && !q.retry){
        submit('   ');
        assert.ok(one('#answer') && !one('#result .fb'),where);
        assert.ok(one('#result').textContent.trim() || one('#act').textContent.includes('eingeben'),'Leerzeichen ohne Hinweis');
        assert.equal(read('state.at'),at);
        assert.equal(JSON.stringify(result()),prev);
      }
      const answer=stage===2 && q.beispiel==='Gaudent.'?'Sie sind voller Freude.':'qqq';
      submit(answer);
      assert.equal(JSON.stringify(result()),prev,where+' vor der Auswahl gewertet');
      assert.equal(read('state.at'),at);
      assert.ok(!one('#result .fb') && !one('#answer') && !btn('#root','Weiter'),where);
      assert.ok(!one('#root').textContent.includes(q.warum),where+' Erklärung vor Lösung');
      const opts=choices(), valid=s=>q.ok.some(v=>normalize(v)===normalize(s));
      assert.ok(opts.length>=2,where+' Auswahl fehlt');
      assert.match(one('#act .hint').textContent,/nicht sicher prüfen/);
      assert.match(one('#act .hint').textContent,/Hilfe/);
      assert.equal(new Set(opts.map(normalize)).size,opts.length,where+' Dopplung');
      assert.equal(opts.filter(valid).length,1,where+' Lösung fehlt oder mehrfach vorhanden');
      if(q.la) {
        const shown=read('session.slice(0,current+1).flatMap(s=>s.queue.slice(0,s.at)).filter(x=>x.phase==="karte").map(x=>x.x)');
        for(const option of opts) {
          assert.ok(shown.some(w=>option===(q.phase==='wortde'?w.de:w.la)),where+' Vorgriff auf '+option);
        }
      }
      assert.ok(one('#root').textContent.includes(q.frage),where+' Frage fehlt');
      pause(stage);
      assert.deepEqual(choices(),opts,where+' Pause verändert Auswahl');
      assert.equal(JSON.stringify(result()),prev);
      const aid=single?'right':mode;
      if(aid==='skip') click('#act','Auswahl überspringen');
      else click('#act',opts.find(s=>valid(s)===(aid==='right')));
      assert.ok(one('#result .fb') && btn('#root','Weiter'),where);
      assert.equal(!!one('#result .right'),aid==='right',where+' Feedback');
      assert.equal(one('#result h2').textContent,{right:'Richtig mit Auswahl',wrong:'Diese Auswahl ist falsch',skip:'Auswahl übersprungen'}[aid]);
      assert.equal(read('state.aids[state.at]'),aid,where);
      aids++;
      if(q.phase!=='ueben'){
        const r=result();
        assert.equal(r.ok,false,where+' Hilfe als freier Treffer');
        assert.equal(r.first,false,where+' Hilfe als Ersttreffer');
        assert.equal(r.pendingCheck,true,where+' unerkannte Eingabe ungeprüft umgewertet');
        assert.equal(r.assisted,aid,where+' Auswahl nicht getrennt');
      }
      const fb=one('#result').textContent, saved=JSON.stringify(result());
      pause(stage);
      assert.equal(one('#result').textContent,fb,where+' Rückmeldung nach Pause');
      assert.equal(JSON.stringify(result()),saved,where+' doppelte Wertung nach Pause');
      assert.equal(choices().length,0,where+' erneute Auswahl nach Lösung');
      click('#root','Weiter');
    }
    assert.equal(count,single?1:expected,'Abdeckung freie Eingaben');
    if(!single) {
      const goals=Array.from(read("state.queue.filter(q=>!q.retry&&q.phase==='pruefen')"),q=>q.key).sort();
      const played=Array.from(read('state.queue.filter(q=>q.vertiefung)'),q=>q.originalKey);
      const rest=Array.from(read('state.correction.rest.filter(q=>!q.la)'),q=>q.key);
      assert.equal(extra,Math.min(5,goals.length),'Sofortgrenze für Regeln');
      assert.equal(played.length,extra);
      assert.deepEqual([...played,...rest].sort(),goals,'Offene Regeln fehlen oder sind doppelt');
      for(const goal of rest) assert.ok(one('#root').textContent.includes('Schritt '+(goal+1)+')'),'Offenes Ziel unsichtbar');
    }
    assert.match(one('h1').textContent,/Durchlaufen · noch offen/);
    assert.equal(read('Object.keys(state.aids).length'),aids,'Hilfe doppelt oder verloren');
    const line=[single||mode==='right'?aids:0,mode==='wrong'?aids:0,mode==='skip'?aids:0];
    const report=line[0]+' richtig · '+line[1]+' falsch · '+line[2]+' übersprungen';
    assert.ok(one('#root').textContent.includes(report),'Falsche Hilfebilanz: '+report);
    if(single) {
      assert.equal(singleRetry,1,'Einzelne Auswahlhilfe ohne Nachprobe');
      assert.equal(read('learningEvidence(state,DATA[current]).open.length'),1);
      click('#root','Diese Etappe neu üben'); click('#root','Etappe beginnen');
      let k=0,secondAid=false;
      while(!btn('#root','Zur Übersicht')){
        assert.ok(++k<250);
        if(btn('#root','Weiter')) click('#root','Weiter');
        else if(!secondAid && one('#answer')){
          secondAid=true;
          submit('qqq');
          const opts=choices();
          click('#act',opts.find(v=>!read('step.ok').includes(v)));
          pause(stage);
          assert.equal(read('state.aids[state.at]'),'wrong');
        }
        else click('#act','Weiß ich noch nicht');
      }
      assert.match(one('h1').textContent,/Wiederholung abgeschlossen/);
      assert.ok(one('#root').textContent.includes(report),'Erstes Ergebnis verloren');
      assert.ok(one('#root').textContent.includes('0 richtig · 1 falsch · 0 übersprungen'),'Getrennte zweite Hilfebilanz fehlt');
    }
    click('#root','Zur Übersicht');
    assert.match(list()[stage].textContent,/Durchlaufen · noch offen/);
  }
}
for(const mode of ['right','wrong','skip','einzeln']) route(mode);

// Freie Nachprobe nach der Auswahl. Die Hilfe des ersten Versuchs muss erhalten bleiben.
{
  const {doc,read,btn,click}=setup(original);
  doc.querySelectorAll('#list button')[0].click(); click('#root','Etappe beginnen');
  let n=0,helped=0,second=0;
  while(!btn('#root','Zur Übersicht')){
    assert.ok(++n<250);
    if(btn('#root','Weiter')) {click('#root','Weiter');continue;}
    const q=read('step');
    if(q.typ!=='tippen') {click('#act','Weiß ich noch nicht');continue;}
    doc.getElementById('answer').value=q.retry?q.ok[0]:'qqq';
    click('#act','Prüfen');
    if(!q.retry) {click('#act',q.ok[0]);helped++;}
    else if(q.la){
      second++;
      const r=read('state.results[step.key]');
      assert.ok(r.ok && !r.first && !r.pendingCheck,'Nachprobe falsch angerechnet');
      assert.equal(read('state.aids[step.key]'),'right');
    }
  }
  assert.ok(second>0);
  assert.equal(read('Object.keys(state.aids).length'),helped);
  assert.match(doc.querySelector('h1').textContent,/Durchlaufen · noch offen/);
}
console.log('R2 OK',stats);

// R3. Ein oder drei ausgelassene Richtungen liegen in E1 oberhalb der alten 80%-Grenze.
// Nur reale übersprungene Ziele nachholen. Eine zweite richtige Antwort ist kein Erstnachweis.
function misses(number, config, expectWords, expectRules=0) {
  const html=config?original.replace('<script>','<script>window.VIA_Einstellungen='+JSON.stringify(config)+';\n'):original;
  const {doc,read,click,btn}=setup(html);
  doc.querySelectorAll('#list button')[0].click();click('#root','Etappe beginnen');
  const skipped=[],repeated=[],everything=number==='alle';
  let n=0,rules=0,preview=0;
  while(!btn('#root','Zur Übersicht')){
    assert.ok(++n<250,'Endlosschleife bei Nachprobe');
    if(doc.querySelector('h1').textContent==='Ein zweiter Versuch'){
      preview++;
      const text=doc.querySelector('#root').textContent;
      doc.getElementById('home').click();
      doc.querySelectorAll('#list button')[0].click();
      assert.equal(doc.querySelector('#root').textContent,text,'Nachproben bei Fortsetzen verändert');
    }
    if(btn('#root','Weiter')) {click('#root','Weiter');continue;}
    const q=read('step');
    if(q.retry) {
      if(q.la) {assert.ok(skipped.includes(q.key));repeated.push(q.key);}
      else {assert.ok(q.vertiefung);rules++;}
    }
    if(everything || (!q.retry && q.phase==='wortla' && skipped.length<number)) {
      if(q.la&&!q.retry) skipped.push(q.key);
      click('#act','Weiß ich noch nicht');
    } else {
      if(q.typ==='tippen') {doc.getElementById('answer').value=q.ok[0];click('#act','Prüfen');}
      else if(q.typ==='wahl') click('#act',q.ok[0]);
      else {
        for(const part of q.ok[0].split(' ')) click('#pieces',part);
        click('#act','Prüfen');
      }
      assert.ok(doc.querySelector('#result .right'));
      if(q.retry) {
        const r=read('state.results[step.key]');
        assert.ok(r.ok && !r.first,'Erfolgreiche Nachprobe als Erstnachweis gewertet');
      }
    }
  }
  assert.equal(skipped.length,everything?16:number);
  assert.equal(repeated.length,expectWords,'Anzahl Wortnachproben für '+number);
  assert.equal(rules,expectRules);
  assert.equal(preview,expectWords+expectRules>0?1:0,'Unnötige oder fehlende Nachprobe');
  const rest=Array.from(read('(state.correction?.rest||[]).filter(q=>q.la).map(q=>q.key)'));
  assert.deepEqual([...repeated,...rest].sort(),skipped.sort(),'Verlorene oder doppelte Richtung');
  const remaining=Array.from(read('state.correction.rest'));
  assert.equal(remaining.length,rest.length+(everything?8-expectRules:0));
  const notice=doc.querySelectorAll('#root .hint').find(x=>x.textContent.includes('Noch offen ohne Nachprobe'));
  assert.equal(!!notice,remaining.length>0,'Falsche Anzeige offener Nachproben');
  for(const q of remaining) assert.ok(notice.textContent.includes(q.la?'Schritt '+(q.key+1)+' · '+(q.phase==='wortde'?'Deutsch':'Latein'):q.ziel));
  const expectedSeconds=expectWords*12+expectRules*35;
  assert.equal(read('state.correction?.seconds||0'),expectedSeconds);
  assert.ok(expectedSeconds<=(config?.sitzung?.sekunden??300));
  assert.equal(read('learningEvidence(state,DATA[current]).passed'),number===0);
  assert.equal(doc.querySelector('h1').textContent,number===0?'Heute selbst gelöst':'Durchlaufen · noch offen');
  if(!everything) assert.equal(read('learningEvidence(state,DATA[current]).open.length'),number);
  else assert.equal(read('Object.values(state.results).filter(r=>r.word && !r.ok).length'),16);
}
misses(0,null,0);
misses(1,null,1);
misses(3,null,3);
misses('alle',null,10,5);
misses(3,{sitzung:{wort:0,grammatik:5,sekunden:300}},0);
misses(3,{sitzung:{wort:15,grammatik:5,sekunden:23}},1);
misses(3,{sitzung:{wort:15,grammatik:5,sekunden:24}},2);
misses('alle',{sitzung:{wort:15,grammatik:0,sekunden:24}},2);
misses('alle',{sitzung:{wort:15,grammatik:5,sekunden:0}},0);
misses('alle',{sitzung:{wort:15,grammatik:5,sekunden:47}},1,1);
console.log('R3 OK: 0/1/3/alle, Rest, getrennte Grenzen und Zeitbudget');
