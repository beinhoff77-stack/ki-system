'use strict'
// Node >=18. Aufruf: node e123check.cjs [Paket123.html]. Exit 1 Fehler, 2 offene Sichtprüfung.
// Referenz: latein/plan/klasse6/Unterricht.md 369e7d4, korrigierter Verlauf gemäß 1914.
const fs = require('node:fs'), path = require('node:path')
const file=(process.argv[2]!=='--browser'&&process.argv[2])||path.join(__dirname,'Paket123.html')
const html=fs.readFileSync(file,'utf8')
const data=JSON.parse(html.match(/const DATA=([\s\S]*?), version=/)[1])
console.log('SHA256',require('node:crypto').createHash('sha256').update(html).digest('hex'))
const [words,lessons,tasks]=['words','lessons','tasks'].map(key=>data.map(d=>d[key]))
const plan=['09:et 12:nōn 14:properāre 15:labōrāre 16:clāmāre 17:sedēre 18:gaudēre 23:dēbēre','01:familia 02:servus 03:serva 04:domina 05:dominus 08:amīcus 10:amīca','06:negōtium 20:nam 21:etiam 24:nunc 25:sed 27:ōtium'].map(s=>s.split(' ').map(k=>k.split(':')))
const de=new Set('ab aber achte alle allein alles als also am an anders angabe angegebenen antwort anzahl arbeiten arbeitet auch auf aufgabe aus ausgesagt aussage aussagen ausschließlich aussprichst austauschen baue bedeuten bedeutet bedeutung beeilt beginne beginnt behalte bei beide beiden beides beim beispiele benennt beschäftigung beschäftigungen besser bestehen besteht bestimmte betrachte bezeichnen bezeichnet bilde bilden bleiben bleibt brauchst buchstaben da dafür danach dann daraus das dass dasselbe davor dazu deinen dem den denn der des deutsche dich die diese diesem diesen dieser dieses ding dir direkt drei dritte du durch e ebenso ein eine einem einen einer eins einzahl einzelne einzelnen einzige einziges en ende endet endung entferne enthält entscheide entscheidet er ergeben ergibt ergänze erkennst ersetzt erst erste ersten erzählst es etwas fachbegriff fall falls falsche familie familien fehlen fehlende finde form frage fragst frau freie fremden freuen freund freunde freunden freundin freundinnen freut führen für ganze ganzer gaudent gaudet gedächtnis gefragt gegen gegenwart gehe geht gehören gehört gemeinsame gemeint genannten genau gerufen geschichte geschieht gesucht gesuchte getrennt gibt gilt gleich grund grundform grundformen gruppe gruppen haltung handlung hat heißen heißt heraus herr herren herrin herrinnen herrn hier hinter hund hörst ich ihn ihre im immer in infinitiv ins ist jedem jeder jedes jemandem jemanden jetzt kann kannst karte keine klar kleine kurz kurzen können lang lange langes latein lateinische lateinischen lateinisches laut lautet leiden leiten letzte letzten liefert lies macht man manchmal mann markiert markierten meer mehrere mehreren mehrzahl mehrzahlendung meint menschen mit muss musst möchte möchten möglich müssen n nach name namen namensschild namenwort namenwörter nennen nennt nicht nimmst noch nomen nominativ nominativs nur ob oder offen ohne paar passen passende passt person personen plural pronomen properat prädikat prädikate präsens prüfe reichen reihenfolge richtig richtige ruf rufe rufen rufst ruft sagen sagst sagt satz satzes satzteile saß schild schluss schreibe schulden sein seine seiner selbst setze setzt sich sie sieht sind singular situation sitzen sitzt sklave sklavin sklavinnen so solche solches soll spur stamm stammvokal steckt stehen steht stelle strich subjekt suche suchst sächliche sächlichen sätzen tausche team teil teile tippe trenne trennstrich trägt tun tut tätigkeit tätigkeiten und unsere unseren unterschied verb verben verbinde verbindet verbindungswort verbs vergleiche vergleichen verneint verneinung verrät versklavte versklavten verwende viele vielen vokal vom von vor vorne was weg welche welchem welchen welcher welches wem wenn wer werden wie wieder wir wird wo woran wort wortanfang wortform wortgruppe wortliste wähle wörter wörtern zahl zehn zeigen zeigt zeile zeit zeitangabe zeiten zu zuerst zum zur zurück zusammen zusammenhang zwei zweiten zwischen zählt ändert über übersetze übersetzung'.split(' ')) // Sichtgeprüfte deutsche Wörter. Niemals automatisch um unbekannte Aufgabenwörter erweitern.
for(const x of 'male bestimmten artikel hausherr jeweils hauses sächlich neutrum vertritt verbinden zeigst gegensatz erklärst sitze froh glücklich fröhlich erfreut deutschen ausdruck wortstellung genügt verbzahl seiten endungen leidet'.split(' ')) de.add(x)
for(const x of 'schuften abmühen unter plagen anstrengen wollen je rolle ändern möchtest aufgaben machen brauchen'.split(' '))de.add(x)
de.add('springst').add('springen')
// R4/R6 · Geprüfte deutsche Ergänzungen. a und um nur im benannten Kontext.
for(const x of 'sitz versuche ähnlichen formen konjugation bus erreichen bist spät dran schnell wenig hast beeilen szene bäcker brot geholt bezahlst morgen bekommt schuld schuldest geld freust substantive geschäft einzahlform satzenden ganz hinten andere richtiges übst verbindung erklärt'.split(' '))de.add(x)
// R5 · Nur gesichtete deutsche Texte. Lateinische Ausnahmen gesondert am Fundort.
for(const x of 'springt probiere laufen garten keinen sinn ort reicht blick sogar angegebene versucht kommt lücke markierte malst versuchst malen werkstatt heute geschlossen passend arbeit kurze tätig leisten buchstabe akonjugation lass sieh stamms daher kein leerzeichen meinst einzigen hausherrn denke sklaven entsteht freizeit frei ruhe einzahlendung'.split(' '))de.add(x)
// 1934 · Deutsche Erklärungen, Aufgabentexte und Fachbegriffe einschließlich Schreibvariante.
for(const x of 'abend artikelwahl begründe dahinter darum deine dieselbe dieselben genannt kennen kisten packt wiedererwähnt zieht leser bereits vorher erwähnt neuen allgemein anderes beginnen begründung bekannt bekannte bekannten bezug bisher buch decke dein deiner denken deshalb deutsch dienerin dort einander eingeführt einmal erfährst erfährt ergänzung etappe fachbegriffe femininum gedanken gedanklich gegenüber genus geschlecht grammatische halte haus hausherrin hausherrinnen helfen hilft hört ihm ihr jemand kinder kommen könnte lachen lebt leitet lässt mal maskulinum masculinum meinen männlich neu neue niemand oft pausen platz schau schon schreibst spiel spielen sprachen sprichst stellst tor unbestimmte unbestimmten vergleich verschieden vorgestellt warum weiblich weiß weißt wen winkt wohnt wortenden wählst würde zeige zweite übersetzen übersetzt'.split(' '))de.add(x)
// 1934 G3S · Gesichtet in den deutschen Aufgaben, Hilfen und Übersetzungen.
for(const x of 'fehlt dialog lateinischen sprecherangabe anführungszeichen artikeln berichtet bestimmtem bis brüllt dabei diener doppelpunkt eilen einfach ergänzt ersetze ganzen geben gelernt gemeinsam gemeinsames handeln handelt hasten hetzen ihrer innerhalb insgesamt jede kongruenz mensch männer müht numerus passenden plagt rede regelkarte schreit schuftet sprechen sprecher spricht sputen strengt subjekts tritt verbendung vollständig weil werte wörtliche zusammenpassen äußerung übereinstimmung'.split(' '))de.add(x)
// Satzrollen im Sprachvergleich, deutsche Erklärungen und Fragen.
for(const x of 'passiert subjekte antworten stellung seinem zweiter hinzu länger personalpronomen beginnst ersetzen ersetzt ergänzen'.split(' '))de.add(x)
// G4 i · deutsche Anweisung und freie deutsche Übersetzungsvariante.
for(const x of ['kopf','verbendungen','damen'])de.add(x)
// Rückrichtung und Wechsel vom Plural zum Singular.
for(const x of 'lernwörtern lernform mehrzahlformen einzahlformen neutrums jeden'.split(' '))de.add(x)
// Mischtext E3 · Gesichtet in deutschen Aufträgen, Hilfen und Übersetzungen.
for(const x of 'sätze anfang einfache einleiten einleitet einzeln erzählt folgt gelesen gerade geändert handlungen könntest mühen nun prüfen satzrollen seit strengen verneinst verschiedene verwendet wann weiter weiterhin wäre'.split(' '))de.add(x)
// G2F/G4F und Übung 7/8 · gesichtete Fachwörter und deutsche Hinweise.
for(const x of 'anderen art basisteil begriff beispiel bestimmter bildest bildet braucht dagegen dazwischen deklination deklinationen deklinieren deklinierst demselben eigenes eilt eines erklärung fachwort fachwörter fehlenden fragt fälle haben hin kasus konjugieren konjugierst konjugiert lücken mehr muster nenne nimm nomens nötig o passendes personalendung reihe setzen trennst verbformen verschwindet verändern wechselt weist wortstock zahlen zerlege zweimal'.split(' '))de.add(x)
// Gesicherte deutsche Zusätze aus den Nachproben je Teilfrage.
for(const x of 'ordne ekonjugation dasitzen still wortart findest passendem tür war wartet öffnet wurde derselbe überlege lernwort geschäfte schreien brüllen'.split(' '))de.add(x)
// Gesicherte deutsche Ergänzungen und Fachbegriffe der Tagesrunde.
for(const x of 'formenreihe verlangt statt verbunden verbform fenster beginn textes erfahren wissen draußen klopft hof später begrüßt gäste leiterin erzählung unterschiedlich groß hausgemeinschaften haushalte überschrift freundschaft kürzeste gibst allgemeine nahelegen voller freude erscheint betritt hastet sputet hetzt lateinisch handel muße weglassen stichwort kindern schlaf kennst figuren gestern derselben verschiedenen geschichten'.split(' '))de.add(x)
const wrong=new Set()
const chunks=['re āre ēre ā ē','a ae us ī domin amīc serv','um t nt clāma negōti ōti'].map(s=>s.split(' '))
const forms=new Map(), latin=new Set(), errors=[],manual=[],distractors=[]
const add=(x,i)=>forms.set(x,Math.min(i,forms.get(x)??3))
for (const [i,items] of plan.entries()) for (const [,x] of items){
  add(x,i)
  if(i===0&&x.endsWith('re')){
    add(x.slice(0,-2),0)
    const root=x.slice(0,-3)+(x.endsWith('āre')?'a':'e')
    add(root+'t',2);add(root+'nt',2)
  }
  if(i===1)add(x.endsWith('us')?x.slice(0,-2)+'ī':x+'e',1)
  if(i===2&&x.endsWith('um'))add(x.slice(0,-2)+'a',2)
}
const tokens=s=>s.normalize('NFC').toLowerCase().match(/\p{L}+/gu)||[]
function check(s,i,where,allowError=false){
  for(const x of tokens(s)){
    if(forms.has(x)){
      if(forms.get(x)>i)errors.push(where+' Vorgriff '+x)
      else latin.add(x)
    }else if(chunks.slice(0,i+1).flat().includes(x)||de.has(x)||(x==='um'&&s.includes('geht es um mehrere Gruppen'))) continue
    else if(i===0&&((x==='a'&&(s.includes('a-Konjugation')||where==='E1 Aufgabe 18 Lösung'||where==='E1 Nachprobe 2 Ersatz'))||(x==='um'&&(s.includes('um den Bus')||s.includes('um eine Schuld')||s.includes('um Arbeit')))))continue
    else if(i===0&&where.includes('Erklärung')&&s.includes('posse heißt „können“')&&x==='posse')continue
    else if(i===0&&where.startsWith('E1 Nachprobe ')&&(
      (where.endsWith(' beispiel')&&s==='mare (das Meer) · posse (können)'&&['mare','posse'].includes(x))||
      (where.endsWith(' Ersatz')&&s==='mare'&&x==='mare')||
      (where.endsWith(' Lösung')&&s==='posse'&&x==='posse')
    )&&tasks[0].some(q=>q.nachprobe?.beispiel==='mare (das Meer) · posse (können)'&&q.nachprobe.ziel==='Grundform'))continue
    else if(where==='Tagesrunde e1-gruppe'&&['a','a Konjugation'].includes(s)&&x==='a')continue
    else if(where==='Tagesrunde e2-artikel-plural'&&x==='um'&&s.includes('geht um'))continue
    else if(allowError&&wrong.has(x))distractors.push(where+' '+x)
    else if(i===0 && ['mare','velle'].includes(x) && tasks[i].some((a,j)=>
      a.beispiel==='velle (wollen) · mare (das Meer)'&&a.ziel==='Grundform'&&
      (where==='E1 Aufgabe '+(j+1)+' beispiel'||(where==='E1 Aufgabe '+(j+1)+' Ersatz'&&s==='mare')||(where==='E1 Aufgabe '+(j+1)+' Lösung'&&s==='velle'))))continue
    else manual.push(where+' '+x)
  }
}
for(const [k,v] of Object.entries({words,lessons,tasks})) if(!Array.isArray(v)||v.length!==3) errors.push(k+' Paketgröße')
for(let i=0;i<3;i++){
  const p='E'+(i+1)+' ', goals=new Map()
  if(words[i].length!==plan[i].length)errors.push(p+' Wortzahl')
  for(const [id,la] of plan[i]){
    const w=words[i].find(x=>x.id==='W-B1-L01-'+id)
    if(!w||w.la!==la||!w.ok.includes(w.de))errors.push(p+' Wortzuordnung '+id+' '+la)
  }
  if(!lessons[i].length||!tasks[i].length)errors.push(p+' Inhalt fehlt')
  for(const k of [['Grundform','Stamm','Übersetzen'],['Nominativ','Genus','Artikel','Mehrzahl auf -ae','Mehrzahl auf -ī','Fachsprache'],['Neutrum','Verbzahl','Satzrollen','Gemeinsames Subjekt','Wörtliche Rede']][i]){
    if(!tasks[i].some(x=>x.ziel===k))manual.push(p+' Kernziel fehlt oder umbenannt '+k)
  }
  lessons[i].forEach((l,j)=>Object.entries(l).forEach(([k,s])=>check(s,i,p+'Erklärung '+(j+1)+' '+k)))
  const parallel=data[i].parallel
  const gezielt=tasks[i].filter(a=>a.nachprobe).map(a=>{
    if(a.nachprobe.ziel!==a.ziel||a.beispiel===a.nachprobe.beispiel)errors.push(p+' unpassende Nachprobe '+a.slot)
    return a.nachprobe
  })
  ;[...tasks[i],...parallel,...gezielt].forEach((a,j)=>{
    const extra=j>=tasks[i].length
    const loc=p+(extra?'Nachprobe '+(j+1-tasks[i].length):'Aufgabe '+(j+1))+' '
    if(!a.ziel||!['ueben','pruefen'].includes(a.phase)||!a.ok.length)errors.push(loc+' Format')
    if(!extra){
      const z=goals.get(a.ziel)||{ueben:0,pruefen:0,frei:0}; z[a.phase]++
      if(a.phase==='pruefen'&&a.typ==='tippen')z.frei++
      goals.set(a.ziel,z)
    } else {
      if(!goals.has(a.ziel)||a.phase!=='pruefen'||a.typ!=='tippen')errors.push(loc+' Nachprobenformat')
    }
    for(const k of ['frage','beispiel','hilfe','warum']) check(a[k],i,loc+k,true)
    if(a.rueckblick)check(a.rueckblick,i,loc+'Rückblick')
    for(const q of a.teilfragen||[]){
      for(const s of [q.frage,...q.wahl,q.ok,q.warum])check(s,i,loc+'Teilfrage')
      if(q.wahl.length<2||q.wahl.filter(x=>x===q.ok).length!==1)errors.push(loc+' Teilfrage ohne eindeutige Lösung')
    }
    for(const s of a.unterschied||[])check(s,i,loc+'Hinweis')
    if(a.typ==='tippen'){
      if(!a.alternativen?.length)errors.push(loc+' fehlende Ersatzoption')
      for(const s of a.alternativen||[])check(s,i,loc+'Ersatz')
    }
    for(const s of a.ok)check(s,i,loc+'Lösung')
    for(const s of a.optionen||[])check(s,i,loc+'Option',!a.ok.includes(s))
    if(a.typ==='wahl'&&(!a.ok.every(x=>a.optionen.includes(x))||a.optionen.length===a.ok.length))errors.push(loc+' Auswahl')
  })
  for(const [k,z] of goals)if(!z.ueben||z.pruefen<2||!z.frei)manual.push(p+k+' Abdeckung '+JSON.stringify(z))
  for(const k of goals.keys())if(parallel.filter(a=>a.ziel===k).length!==1)errors.push(p+' fehlende oder doppelte Nachprobe für '+k)
  console.log(p,words[i].length,'Wörter,',tasks[i].length,'Aufgaben',parallel.length,'Standardnachproben',gezielt.length,'gezielte Varianten',Object.fromEntries(goals))
}
// Tagesziele brauchen eine eindeutige freie Ausgangsaufgabe.
// Eine Satzvariante aus E3 wird erst nach der Satzarbeit verwendet.
const regeln=JSON.parse(html.split('const tagesregeln=')[1].split('\n// Tagesrunde im Arbeitsspeicher')[0])
const ids=new Set(), urspruenge=new Set()
for(const r of regeln){
  const i=r.etappe-1
  if(!r.id||ids.has(r.id)||!r.aufgaben.length||r.varianten.length<2)errors.push('Tagesregel '+r.id)
  ids.add(r.id)
  for(const j of r.aufgaben){
    const a=tasks[i]?.[j], key=r.etappe+'-'+j
    if(!a||a.phase!=='pruefen'||a.typ!=='tippen'||urspruenge.has(key))errors.push('Tagesbeleg '+key)
    urspruenge.add(key)
  }
  if(r.id==='e3-genus-n'&&tasks[i][r.aufgaben[0]].slot!=='genus-frei')errors.push('Genusbeleg fehlt')
  if(r.id.startsWith('e2-artikel-')){
    const s=r.satz,grund={'e2-artikel-neu':'neu','e2-artikel-bekannt':'bekannt','e2-artikel-plural':'allgemein','e2-artikel-grund':'bekannt'}[r.id]
    if(!grund||s?.grund!==grund||!s.ok.every(x=>x.endsWith(' '+grund))||!['neu','bekannt','allgemein'].every(x=>s.frage.includes(x)))errors.push('Satzgrund '+r.id)
  }
  for(const v of [...r.varianten,...(r.satz?[r.satz]:[])]){
    if(!v.ok?.length||!v.frage||!v.beispiel||!v.hilfe||!v.warum)errors.push('Tagesvariante '+r.id)
    for(const s of [v.frage,v.beispiel,v.hilfe,v.warum,...v.ok])check(s,v===r.satz?2:i,'Tagesrunde '+r.id)
  }
}
console.log('Erlaubte Formen im Inhalt:',[...latin].join(' '))
console.log('Als Fehlformen markiert:',distractors)
console.log('Sichtprüfung:',[...new Set(manual)])
console.log('Fehler:',errors)
process.exitCode=errors.length?1:manual.length?2:0

// Zusätzliche Browserprüfung im 360px-Frame. Aus diesem Verzeichnis mit node Pruefung123.cjs --browser aufrufen.
// E123-run.html öffnen. RESULT zeigt Etappe, Lösungsweg, Schritte und Zahl der Antworten. ERROR ist ein Sperrgrund.
if(process.argv.includes('--browser')&&!process.exitCode){
const fs=require('fs')
const src=html
function test(){
 let report=[],stage=-1,last=''
 try{
 const verify=(b,m)=>{if(!b)throw Error(m+' / '+last)}
 function tap(s){let b=root.querySelector(s);verify(b&&!b.disabled,s);b.click()}
 for(const ok of [true,false]){
 nav()
 for(let i=0;i<3;i++){
 stage=i
 if(ok){nav();tap('#list button:nth-child('+(i+1)+')')}
 else{session[i]={at:0,results:{},added:false,active:false,done:false,queue:[]};start(i)}
 tap('.next')
 let n=0,seen=0,resumed=false
 while(!state.done&&n++<95){
 last=i+':'+state.at+' '+step?.frage
 verify(document.documentElement.scrollWidth<=innerWidth+1,'overflow')
 if(!step||step.phase==='karte'||step.phase==='regel'||step.phase==='pause'){tap('.next');continue}
 seen++
 if(!ok)tap('.reset:last-child')
 else if(step.typ==='tippen'){
 $('answer').value=norm(step.ok[0]);root.querySelector('form').requestSubmit()
 }else if(step.typ==='wahl'){[...$('act').querySelectorAll('.wide')].find(b=>b.textContent===step.ok[0]).click()}
 else{for(let v of step.ok[0].split(' '))[...$('pieces').children].find(b=>b.textContent===v&&!b.disabled).click();tap('#act .next')}
 verify(!!root.querySelector('.right')===ok,'feedback')
 if(!resumed){resumed=true;$('home').click();tap('#list button:nth-child('+(i+1)+')');verify(!!$('result').querySelector('.fb'),'pause')}
 tap('.next')
 }
 verify(state.done&&n<95,'end')
 verify(seen===DATA[i].tasks.length+2*DATA[i].words.length+(ok?0:[15,15,15][i]),'count '+seen)
 verify(Object.values(state.results).every(r=>r.ok===ok),'result')
 report.push([i+1,ok,n,seen])
 }
 }
 for(let i=0;i<3;i++){
 current=i;state=session[i];let q=state.queue.find(x=>x.vertiefung)
 verify(!!q,'vertiefung fehlt');let old=q.key.split('-')[1]
 state.done=false;state.at=state.queue.indexOf(q);render()
 $('answer').value=q.ok[0];root.querySelector('form').requestSubmit()
 verify(state.results[q.key].ok&&!state.results[old].ok,'vertiefung ersetzt alten Fehler')
}
document.body.innerHTML='<pre>RESULT '+JSON.stringify(report)+'</pre>'
 }catch(e){document.body.innerHTML='<pre>ERROR '+stage+' '+last+' '+e.message+'</pre>'}
}
const inner=src.replace('</body>',()=>'<script>('+test.toString()+')()</script></body>');fs.writeFileSync('E123-run.html',`<iframe width="360" height="780"></iframe><script>const f=document.querySelector('iframe');f.onload=()=>{document.body.innerHTML=f.contentDocument.body.innerHTML.includes('<pre>')?f.contentDocument.querySelector('pre').outerHTML:'<pre>ERROR no test</pre>'};f.srcdoc=${JSON.stringify(inner).replaceAll('<','\\u003c')}</script>`)
fs.writeFileSync('E123-phone.html','<body style="margin:0"><iframe style="width:360px;height:820px;border:0" src="Paket123.html"></iframe></body>')



}
