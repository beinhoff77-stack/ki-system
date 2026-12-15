'use strict'
// Wunsch 183, Übergabe 1939. Reiner Planer, je Lernstand getrennt aufrufen.
// Lokalen Lerntag als YYYY-MM-DD übergeben. Keine Uhr, Datenbank oder Speicherung.
// Je eingeführtem Teilziel genau eine ID, z.B. W-B1-L01-01/bedeutung.
// Nach JEDER Antwort neu planen, nur plan(...)[0] beginnen. Für Vergleich und
// Grammatik muss der Unterricht ein anderes geeignetes Beispiel bereitstellen.
// Die Stufe plant Termine, sie verleiht keinen fachlichen Nachweis.
const Faelligkeit = (() => {
  const wort = {
    A:[1,2,4,7,14,30,60], B:[1,3,5,10,21,45,90],
    C:[1,3,7,14,30,60,120], D:[2,5,10,21,45,90,180]
  }
  const pilot = {
    abstand:{wort, grammatik:{...wort,A:[1,2,3,7,14,30,60], B:[1,2,5,10,21,45,90]}},
    sitzung:{wort:15, grammatik:5, sekunden:300},
    tag:{wort:30, grammatik:10, sekunden:600},
    dauer:{wort:12, grammatik:35}, aeltestesAlle:5, nachFehler:7
  }
  function fix(o) {
    for (const v of Object.values(o)) if (typeof v === 'object') fix(v)
    return Object.freeze(o)
  }
  fix(pilot)
  const ms = 86400000
  function datum(tag) {
    const t = Date.parse(tag+'T00:00:00Z')
    if (!Number.isFinite(t) || new Date(t).toISOString().slice(0,10)!==tag)
      throw Error('Lokaler Lerntag fehlt oder ist ungültig')
    return t/ms
  }
  function zahl(n,min=0) {
    if (!Number.isFinite(n) || n<min) throw Error('Ungültiger Zahlenwert')
    return n
  }
  function ganz(n,min=0) {
    if (!Number.isInteger(zahl(n,min))) throw Error('Ganze Zahl erwartet')
    return n
  }
  function pruefe(z) {
    if (typeof z.id!=='string' || !z.id.trim() || !['wort','grammatik'].includes(z.art) ||
      !['A','B','C','D','E'].includes(z.rang) || ganz(z.stufe)>7)
      throw Error('Ungültiges Teilziel')
    if (z.faellig!=null) datum(z.faellig)
  }
  const leer = () => ({wort:0, grammatik:0, sekunden:0})
  function start(tag, ziele=[]) {
    datum(tag)
    if (new Set(ziele.map(z=>z.id)).size!==ziele.length) throw Error('Doppelte Teilziel-ID')
    ziele.forEach(pruefe)
    return {tag, anzahl:0, ziele:ziele.map(z=>({...z})), heute:leer(), runde:leer()}
  }
  function sitzung(s,tag) {
    if (datum(tag)<datum(s.tag)) throw Error('Lerntag läuft rückwärts')
    return {...s,tag,heute:tag===s.tag?s.heute:leer(),runde:leer()}
  }
  function intervall(z,o) {
    const tage = o.abstand?.[z.art]?.[z.rang] ?? pilot.abstand[z.art][z.rang]
    return ganz(tage[Math.max(1,z.stufe)-1],1)
  }
  function plan(s,o={}) {
    const heute = datum(s.tag)
    const rest = k => Math.min(
      ganz(o.sitzung?.[k] ?? pilot.sitzung[k])-s.runde[k],
      ganz(o.tag?.[k] ?? pilot.tag[k])-s.heute[k])
    const frei = {wort:rest('wort'), grammatik:rest('grammatik'), sekunden:rest('sekunden')}
    const takt = ganz(o.aeltestesAlle ?? pilot.aeltestesAlle,1)
    const auswahl = []
    const pool = []
    for (const z of s.ziele) {
      if (z.eingefuehrt!==true || z.rang==='E') continue
      const vergleich = z.vergleichAm===s.tag
      if (!vergleich && (z.faellig==null || z.faellig>s.tag || z.versuchAm===s.tag)) continue
      const alter = vergleich ? 0 : heute-datum(z.faellig)
      const sekunden = zahl(z.sekunden ?? o.dauer?.[z.art] ?? pilot.dauer[z.art],1)
      const wichtig = 'DCBA'.indexOf(z.rang)
      const vorrang = vergleich ? 3 : z.fehlerfolge>0 ? 2 : o.voraussetzungen?.includes(z.id) ? 1 : 0
      pool.push({z,vergleich,alter,sekunden,vorrang,wert:wichtig+alter/intervall(z,o)})
    }
    const prioritaet = (a,b) => b.vorrang-a.vorrang || b.wert-a.wert || b.alter-a.alter
    while (frei.sekunden>0) {
      const platz = s.anzahl+auswahl.length+1
      let beste = null
      for (const k of pool) {
        if (k.genutzt || frei[k.z.art]<=0 || frei.sekunden<k.sekunden) continue
        const frist = beste && platz%takt===0 ? beste.alter-k.alter : 0
        if (!beste || (frist || prioritaet(k,beste))<0) beste=k
      }
      if (!beste) break
      beste.genutzt=true
      frei[beste.z.art]--
      frei.sekunden-=beste.sekunden
      auswahl.push({...beste.z,vergleich:beste.vergleich,sekunden:beste.sekunden})
    }
    return auswahl
  }
  // Unterricht zählt nur eindeutig nachgewiesene Teilziele. Er verbraucht
  // keinen weiteren Wiederholungsplatz. Korrekturzeit in sekunden einschließen.
  function buche(s,id,ergebnis,sekunden,o={}) {
    const z = s.ziele.find(x=>x.id===id)
    if (!z || z.eingefuehrt!==true || z.rang==='E') throw Error('Kein eingeführtes Pflichtziel')
    if (!['frei','unsicher','hilfe','offen','fehler'].includes(ergebnis)) throw Error('Ergebnis fehlt')
    zahl(sekunden)
    const plus = b => o.unterricht ? b : {...b,[z.art]:b[z.art]+1,sekunden:b.sekunden+sekunden}
    const tag=s.tag
    const inTagen = n=>new Date((datum(tag)+n)*ms).toISOString().slice(0,10)
    const neu={...z,versuchAm:tag,vergleichAm:z.vergleichAm===tag ? tag : null}
    const faellig=z.stufe===0 || (z.faellig!=null && z.faellig<=tag)
    if (z.vergleichAm===tag && !o.unterricht) {
      // Die Vergleichsaufgabe ist Übung. Sie hebt den Fehler nicht auf.
      neu.vergleichAm=null
      neu.vergleichErgebnis=ergebnis
    } else if (ergebnis==='fehler') {
      if (z.fehlerAm!==tag) {
        neu.fehlerfolge=Math.min(3,(z.fehlerfolge||0)+1)
        neu.stufe=Math.max(1,z.stufe-[0,1,2,7][neu.fehlerfolge])
        neu.fehlerAm=tag
        neu.vergleichAm=tag
        delete neu.vergleichErgebnis
      }
      neu.faellig=inTagen(1)
      neu.offen=true
    } else if (ergebnis==='frei') {
      if (faellig && z.erfolgAm!==tag && z.fehlerAm!==tag && z.versuchAm!==tag) {
        const stabilisieren=z.fehlerfolge>0
        neu.stufe=stabilisieren ? z.stufe : Math.min(7,z.stufe+1)
        const dauer=intervall(neu,o)
        neu.faellig=inTagen(stabilisieren ? Math.min(dauer,ganz(o.nachFehler ?? pilot.nachFehler,1)) : dauer)
        neu.erfolgAm=tag
        neu.fehlerfolge=0
        neu.offen=false
      }
    } else {
      neu.offen=true
      if (ergebnis==='offen' && z.faellig!=null && z.faellig<=tag) neu.faellig=z.faellig
      else neu.faellig=inTagen(ergebnis==='unsicher' && z.fehlerAm!==tag ? Math.ceil(intervall(z,o)/2) : 1)
    }
    // Vorzeitige unsichere oder weitere offene Antworten dürfen Termine nur vorziehen.
    const vorzeitig=ergebnis==='unsicher' && z.faellig>tag
    if ((vorzeitig || (z.versuchAm===tag && z.offen)) && z.faellig!=null && z.faellig<neu.faellig)
      neu.faellig=z.faellig
    return {...s,anzahl:s.anzahl+(o.unterricht?0:1),heute:plus(s.heute),runde:plus(s.runde),ziele:s.ziele.map(x=>x===z?neu:x)}
  }
  return {pilot,start,sitzung,plan,buche}
})()
if (typeof module!=='undefined' && module.exports) module.exports=Faelligkeit
