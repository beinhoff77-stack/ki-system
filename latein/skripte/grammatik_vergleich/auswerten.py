import sys, statistics, json
sys.path.insert(0,'/home/claude/skripte/grammatik_vergleich')
from daten import *
L2=["PON","ROM","NOV","LAT"]
rows=[]
for name,kat,d in T:
    pc={b:(round(100*d[b]/BOOKS[b]["N"]) if d.get(b) else None) for b in BOOKS}
    oth=[pc[b] for b in L2 if pc[b] is not None]
    med=statistics.median(oth) if oth else None
    diff=(pc["ADE"]-med) if med is not None else None
    rows.append((name,kat,d,pc,med,diff))
for r in sorted([r for r in rows if r[5] is not None],key=lambda r:r[5]):
    print("%-48s ADE %2d%% | L2-Median %4.0f%% | Diff %+4.0f | %s"%(r[0],r[3]["ADE"],r[4],r[5],{b:r[3][b] for b in L2}))
json.dump([{"thema":r[0],"gruppe":r[1],"lektion":r[2],"prozent":r[3],"median_L2":r[4],"diff_pp":r[5]} for r in rows],open('/tmp/gv/auswertung.json','w'),ensure_ascii=False)
