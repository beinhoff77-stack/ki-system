# Feinarbeit 8, Teil D: Abgleich-Skript (feinarbeit7) nach den Änderungen erneut laufen lassen. Schreibt NICHT in streitfaelle_runde8_offen.*. python3 -I
import sys,json,collections; sys.path.insert(0,'/home/claude/skripte/feinarbeit7')
from laengen_bericht import *
R,st,G,recs,hits=lauf(); rows=gruppieren(hits)
c=collections.Counter(r['einschaetzung'] for r in rows)
print(dict(c))
out=[]
for r in rows:
    if r['einschaetzung'] in (F,M):
        out.append(dict(band=r['band'],seite=r['seite'],gid=r['gid'],feld=r['feld'],wortform=r['wortform'],n=r['anzahl_vorkommen'],einschaetzung=r['einschaetzung'],kontext=r['kontext'],vergleich=[v['form'] for v in r['vergleich'][:3]]))
        print(r['band'],r['seite'],r['gid'],r['feld'],r['wortform'],r['anzahl_vorkommen'],r['einschaetzung'],'|',[v['form'] for v in r['vergleich'][:2]])
json.dump(dict(zaehlung=dict(c),offen=out,alle_zeilen=len(rows)),open('/home/claude/skripte/feinarbeit8/d_kontrolle.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
