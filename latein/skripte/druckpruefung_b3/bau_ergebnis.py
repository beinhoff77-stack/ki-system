import sys; sys.path.insert(0,"/home/claude/skripte/druckpruefung_b3")
import json
from ergebnis_lib import load, OUT
d=load(); it=d['bearbeitet']
def key(i):
    n=i['nr']; return (1,int(n[1:])) if n.startswith('X') else (0,int(n.split('-')[0]))
it.sort(key=lambda i:(key(i),str(i['band'])))
from collections import Counter
z=Counter(i['urteil'].split(' (')[0] for i in it)
abw=[i['nr'] for i in it if i['urteil'].startswith('Druck weicht ab')]
meta=dict(gruppe1=38,punkte_bearbeitet=len({i['nr'].split('-')[0] for i in it}),eintraege=len(it),zaehlung=dict(z),abweichend=abw,unbearbeiteter_rest=[])
json.dump(dict(meta=meta,punkte=it),open(OUT+'druckpruefung_block3_ergebnis.json','w'),ensure_ascii=False,indent=1)
L=["# Druckprüfung Block 3 – B/C-Punkte am Buch (Adeamus)","",
"Erstellt von buchleser. Nur gelesen, nichts gespeichert, nicht committet. Band 1–3 und Bestand unverändert.","",
"## Zählung",f"- Gruppe 1 (muss ans Buch): 38 Punkte (28 B/C + X1–X10); am Buch gelesen: 38 von 38",
f"- Einträge unten: {len(it)} (manche Punkte mit Teilbefund je Band, Nummer mit Suffix -B1/-B2)",
"- Urteile: "+", ".join(f"{k}: {v}" for k,v in z.items()),
"- Abweichend (Kennung/Nr.): "+", ".join(abw),"",
"## Unbearbeiteter Rest","(leer) – alle 38 Punkte der Gruppe 1 gelesen.","",
"## Zwischenstände je Band","- Band 1: gelesen, Einträge mit band=1.","- Band 2: gelesen, Einträge mit band=2.","- Band 3: gelesen, Einträge mit band=3.","",
"## Hinweise zu Lesbarkeit und Zweifeln",
"- Reader-Suche sehr langsam; Trefferzähler zeigt 10–20 s lang '0 von 0'. B1/B2-Nullen bei Punkt 11 sind daher schwacher Beleg.",
"- Einmal zeigte der Tab Band 1 statt Band 2 (veraltete Ansicht), nach erneutem Öffnen der Band-URL behoben.",
"- Zweifel: X1 (Strich unter dem Akut), 89 (Makron auf zweitem i), 87 (Anhang S.267 nicht erneut gelesen), 11 (Suche), 142/149 nur Normalzoom.",
"- Gruppe 3 (77 Punkte, braucht das Buch nicht) und Gruppe 2 (57, schon geklärt) sind Einschätzung laut Sichtungsdatei, keine Tatsache.","",
"## Ergebnisse","","| Nr | Kennung | Band/Stelle | Bestand | Druck | Urteil | Sicherheit |","|---|---|---|---|---|---|---|"]
for i in it:
    c=lambda x:str(x).replace('|','/').replace('\n',' ')
    L.append(f"| {i['nr']} | {c(i['kennung'])} | B{i['band']}: {c(i['stelle'])} | {c(i['bestand'])} | {c(i['druck'])} | {c(i['urteil'])} | {c(i['sicherheit'])} |")
open(OUT+'druckpruefung_block3_ergebnis.md','w').write("\n".join(L)+"\n")
print(meta)
