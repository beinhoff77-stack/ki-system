# Feinarbeit 7, Teil A: Ergänzungen in bestand/lesetexte.json (Sicherung: bestand/alt_v4/lesetexte.json). python3 -I
import json
P='/home/claude/latein/bestand/lesetexte.json'
s=open(P,encoding='utf-8').read(); d=json.loads(s); assert json.dumps(d,ensure_ascii=False,indent=1)==s
LOG=[]
def find(i):
    r=[t for l in d['lektionen'] for t in ([l] if l.get('id')==i else [])]
    if not r:
        def walk(o):
            if isinstance(o,dict):
                if o.get('id')==i: yield o
                for v in o.values(): yield from walk(v)
            elif isinstance(o,list):
                for v in o: yield from walk(v)
        r=list(walk(d))
    assert len(r)==1,(i,len(r)); return r[0]
def rep(tid,feld,alt,neu,beleg,idx=None):
    t=find(tid)
    if idx is None:
        v=t[feld]; assert v.count(alt)==1,(tid,alt); t[feld]=v.replace(alt,neu); LOG.append(dict(datei='bestand/lesetexte.json',kennung=tid,feld=feld,alt=alt,neu=neu,beleg=beleg))
    else:
        assert t[feld][idx]==alt; t[feld][idx]=neu; LOG.append(dict(datei='bestand/lesetexte.json',kennung=tid,feld=f'{feld}[{idx}]',alt=alt,neu=neu,beleg=beleg))
G='gpt_pruefung_1637-1710.md Abschnitt 5 (Punkt 7)'
R7='streitfaelle_runde7.md EA-079 (Druckbild S.79, hoch)'
rep('T-B1-L14-H','inhalt','und erklärt, sie fühle sich als Gast, nicht als Hausherrin. ','und erklärt, sie fühle sich als Gast, nicht als Hausherrin. Die Stelle „Nōs mātrōnae domī dominae esse volumus, nōn hospitēs!“ spricht nicht Pomponia, sondern Terentia; sie redet damit für die Matronen. ',R7)
t=find('T-B1-L14-H'); i=t['personen'].index('Terentia')
rep('T-B1-L14-H','personen','Terentia','Terentia (spricht für die Matronen, Z. 11-12)',R7,idx=i)
rep('T-B1-L12-H','inhalt','als eine Nachbarin sie anspricht','als die Nachbarin Fannia sie anspricht',G+' (Vorschlag e, Quelle: ChatGPT-Lesung des deutschen Vorspanns; passt zu L12 E; am Druckbild noch nicht eigens geprüft)')
rep('T-B1-L12-H','personen','Mulier (Nachbarin)','Mulier (Nachbarin, laut Vorspann Fannia)',G+' (Vorschlag e)',idx=find('T-B1-L12-H')['personen'].index('Mulier (Nachbarin)'))
rep('T-B1-L13-H','inhalt','Er lobt ihre Hilfe für Rom, kann Cratinus aber mangels Beweisen noch nicht überführen,','Er tadelt zuerst, dass sie sich in Gefahr gebracht haben, lobt dann aber ihre Hilfe für Rom, kann Cratinus mangels Beweisen aber noch nicht überführen,',G+' (Vorschlag e; Textebene nennt beide Reaktionen)')
rep('T-B1-L16-H','inhalt','Jupiter ruft ihn zur Rede und lässt sich vom Sohn Vulcanus helfen.','Jupiter ruft ihn zur Rede und befiehlt dem Sohn Vulcanus, Prometheus zu fesseln.',G+' (Vorschlag e)')
rep('T-B1-L16-H','inhalt','Epimetheus durchschaut die List nicht, das Gefäß wird geöffnet.','Epimetheus durchschaut die List nicht und öffnet das Gefäß.',G+' (Vorschlag e)')
open(P,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=1))
json.dump(LOG,open('/home/claude/skripte/feinarbeit7/b_lesetexte_log.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(LOG),'Änderungen')
