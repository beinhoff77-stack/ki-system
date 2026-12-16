"""Run with Playwright and Chromium. No network or learner data."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
url=(Path(__file__).resolve().parents[2]/'unterricht/klasse6/Paket123.html').as_uri()
with sync_playwright() as engine:
    browser=engine.chromium.launch(executable_path=os.getenv('CHROMIUM'),args=['--disable-gpu'])
    for width in (320,390,1024):
        page=browser.new_page(viewport={'width':width,'height':800})
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto(url)
        print(width,page.evaluate("""()=>{
 const check=(v,m)=>{if(!v)throw Error(m)}
 const buttons=()=>[...document.querySelectorAll('button:not(:disabled)')]
 const click=t=>{const b=buttons().find(b=>b.textContent===t);check(b,t);b.click()}
 const focused=()=>buttons().find(b=>b.textContent.startsWith('Nur offene'))
 const resume=()=>{const i=current;$('home').click();document.querySelectorAll('#list button')[i].click()}
 const stats=[]
 let day=0
 window.VIA_Tag=()=>new Date(Date.UTC(2099,0,1+day)).toISOString().slice(0,10)
 for(let i=0;i<3;i++){
   document.querySelectorAll('#list button')[i].click();click('Etappe beginnen')
   const key=state.queue.find(q=>q.typ==='wahl'&&q.phase==='pruefen')?.key
   const word=state.queue.find(q=>q.phase==='wortla').key
   const submit=(q,fail)=>{
     if(q.selbstvergleich){
       check(!$('abgleich').open,'Erklärung vorab sichtbar')
       $('erklaerung').value='Probe'
       $('abgleich').open=true
     }
     if(fail&&q.key===key)click(q.optionen.find(x=>!valid(x,q)))
     else if(fail&&q.key===word){
       $('answer').value='?';click('Prüfen')
       click(state.choice.find(v=>!valid(v,q)))
     }
     else if(fail)click('Weiß ich noch nicht')
     else if(q.typ==='tippen'){$('answer').value=q.ok[0];click('Prüfen')}
     else if(q.typ==='wahl')click(q.ok[0])
     else{let s=q.ok[0];for(let j=0;j<q.optionen.length;j++){
       const a=q.optionen.find(v=>s.startsWith(v)&&buttons().some(b=>b.textContent===v))
       click(a);s=s.slice(a.length).trim()
     }click('Prüfen')}
   }
   let n=0
   while(step&&n++<120){
     if(!step.typ){click('Weiter');continue}
     submit(step,true)
     check(!document.querySelector('#result details[open]'),'first answer expanded')
     click('Weiter')
   }
   click('Später üben')
   for(const label of ['Latein → Deutsch','Deutsch → Latein']){
     check($('root').innerText.replace(/ +/g,' ').includes(label+' · 0 von '+DATA[i].words.length),'Erstbericht '+label)
   }
   const snapshot=JSON.stringify(state.results),initial=practiceList(state).length
   check(initial===learningEvidence(state,DATA[i]).required.length,'missing first misses')
   let counts=[]
   const failed=new Set()
   for(let round=0;practiceList(state).length;round++){
     check(round<20,'no progress')
     if(!focused()){day++;resume()}
     focused().click()
     counts.push(state.queue.length)
     const words=state.queue.filter(q=>q.la).length,rules=state.queue.length-words
     check(words<=15&&rules<=5&&words*12+rules*35<=300,'budget')
     check(new Set(state.queue.map(q=>q.key)).size===state.queue.length,'duplicates')
     while(!state.done){
       const q=step,fail=!failed.has(q.key)&&(q.key===word||q.key===key)
       if(fail)failed.add(q.key)
       submit(q,fail)
       check(!!document.querySelector('#result details[open]')===(fail&&q.key===key),'extra explanation '+JSON.stringify([i,q.key,key,word,state.practice[q.key],document.querySelector('details')?.outerHTML]))
       const before=JSON.stringify(state.practice)
       resume()
       check(before===JSON.stringify(state.practice),'pause counted twice')
       check(document.documentElement.scrollWidth<=innerWidth,'overflow '+q.key)
       click('Weiter')
     }
     check(JSON.stringify(state.snapshot.results)===snapshot,'original changed')
   }
   check(!focused()&&!learningEvidence(state.snapshot,DATA[i]).passed,'wrong credit')
   stats.push(counts)
   click('Zur Übersicht')
 }
 return stats
}"""))
        assert not errors,errors
        page.close()
    browser.close()
