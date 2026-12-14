function audit(data,lem,mod,verbs){
const n=s=>s.normalize('NFD').replace(/[\u0300-\u036f0-9]/g,'').toLowerCase().replaceAll('v','u').replaceAll('j','i')
const dict={},models={},vars={};let cur
for(let line of lem.split(/\r?\n/)){
 if(line.startsWith('!'))continue
 let [l,m,p,q]=line.split('|');if(!m)continue
 for(let key of l.split('=')[0].split(',')) (dict[n(key)]??=[]).push([n(key),m,n(p||''),n(q||'')])
}
const ids=s=>s.split(',').flatMap(x=>{let [a,b]=x.split('-').map(Number);return Array.from({length:(b||a)-a+1},(_,i)=>a+i)})
for(let line of mod.split(/\r?\n/)){
 if(!line||line.startsWith('!'))continue
 if(line.startsWith('$')){let [k,v]=line.split('=');vars[k]=v;continue}
 let [op,a,b,c]=line.split(':')
 if(op==='modele')cur=models[a]={r:{},d:{},abs:[]}
 if(op==='pere')Object.assign(cur,JSON.parse(JSON.stringify(models[a])))
 if(op==='abs')cur.abs.push(...ids(a))
 if(op==='R')cur.r[a]=b
 if(op==='des'||op==='des+'){
 let es=c.replace(/\$\w+/g,k=>vars[k]||'?').split(';')
 ids(a).forEach((id,j)=>{if(id>187)return
 let entries=(es[j]??es.at(-1)).split(',').map(e=>[b,n(e.replace('-',''))])
 cur.d[id]=[...(op==='des+'?cur.d[id]||[]:[]),...entries]})
 }
}
function expand([head,m,p,q],id){
 const model=models[m];if(!model||model.abs.includes(id))return []
 return (model.d[id]||[]).flatMap(([r,e])=>{
 let rule=model.r[r],base=r==='1'?p:r==='2'?q:''
 if(!base&&rule&&rule!=='-'){let [drop,add]=rule.split(',');base=rule==='K'?head:head.slice(0,head.length-Number(drop))+n(add||'')}
 else if(!base)return []
 return base.split(',').map(s=>s+e)
 })
}
const forms=[],miss=[],tally={}
for(let l of data.lemmata){
 let arr=data.formen.filter(f=>f.lemma_id===l.lemma_id)
 if(!arr.length)continue
 let key=n(l.nennform.split(/[, ]/)[0])
 let entries=dict[key]||[]
 if(l.wortart==='verb'){
 key=n(l.lemma_id.slice(2).split('-')[0]);entries=Object.values(dict).flat().filter(e=>expand(e,187).includes(key))
 if(key==='afficere')entries=dict.adficio
 if(key==='iacere')entries=entries.filter(e=>e[1]==='moneo')
 }
 if(key==='multi')entries=dict.multus
 if(key==='parentes')entries=dict.parentes||dict.parens
 for(let f of arr){
 let h=f.bestimmung_struktur,pl=h.numerus==='pl',id=h.modus?(h.modus==='Infinitiv'?187:h.modus==='Imperativ'?181+Number(pl):120+h.person+(pl?3:0)):1+['nom','vok','akk','gen','dat','abl'].indexOf(h.kasus)+(pl?6:0)
 let match=entries.filter(e=>{let pos=models[e[1]]?.d||{}
 let offset=!h.modus&&!pos[1]&&!pos[7]&&pos[13]||(!h.modus&&['nos','uos','se'].includes(e[1]))
 return expand(e,id+(offset?({f:24,n:36}[h.genus]||12):0)).includes(n(f.form).replace(/^affic/,'adfic'))})
 let status=match.length===1?'einfach':match.length?'mehrfach':entries.length?'abweichend':'ohne Zuordnung'
 tally[status]=(tally[status]||0)+1
 if(!match.length)miss.push([l.lemma_id,f.form,f.bestimmung,entries.map(e=>e[1])])
 forms.push([f.lemma_id,f.form,f.bestimmung,status])
 }
}
let perf=verbs.zeilen.filter(x=>x[7]).map(([id,inf,pres,perfect,sup])=>{
 let key=({ 'L-accidere':'accido','L-videor':'video','L-odisse':'odi','L-meminisse':'memini','L-videri':'uideo','L-alloqui':'adloquor'})[id]||n(pres||perfect)
 let candidates=dict[key]||[]
 let ends=candidates.flatMap(e=>perfect?.endsWith(' sum')?e[3].split(',').filter(Boolean).map(s=>s+'us sum'):e[2].split(',').filter(Boolean).map(s=>s+(id==='L-accidere'?'it':'i')))
 let outcome=!perfect?'ausgeschlossen':!ends.length?'kein Beleg':!ends.includes(n(perfect).replace(/^affu/,'adfu').replace(/^alloc/,'adloc'))?'abweichend':candidates.length>1?'mehrdeutig':'Treffer'
 return [id,perfect,outcome,!sup?'kein Soll':candidates.some(e=>e[3].split(',').includes(n(sup)))?'Stamm belegt':'offen']
})
return {tally,miss,forms,perf}
}
const fs=require('node:fs')
const [file,lem,mod,verbs]=process.argv.slice(2).map(p=>fs.readFileSync(p,'utf8'))
const {tally,miss,perf}=audit(JSON.parse(file),lem,mod,JSON.parse(verbs))
console.log(JSON.stringify({tally,miss,perf},null,2))