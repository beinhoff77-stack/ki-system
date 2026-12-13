import json
r=json.load(open('/tmp/res.json')); c=r['cnt']
devs=[d for d in r['devs']+r['sfdevs']]
devs.sort(key=lambda d:d['seite'])
def short(o): return o.replace(' | ',' – ').replace(' (Seitenkopf: Tabellen: Präpositionen; Überschrift Kleine Wörter)','').replace(' (Seitenkopf: Tabellen: Konju…)','').replace(' (Seitenkopf: Tabellen: Verben; Überschrift Verben)','')
L=[]
L+=["# Vergleich Abschrift A / B – Adeamus Band 1, Formentabellen S.240–249 und Stammformen S.250–253","",
"Skript: /home/claude/skripte/band1_AB_vergleich.py (Zahlen), /home/claude/skripte/band1_AB_md.py (diese Datei). Konsens: /home/claude/ergebnisse/band1_formen_buch_konsens.json","",
"## Zahlen","",
"| Größe | Anzahl |","|---|---|",
f"| Formen-Zellen verglichen (S.240–243, 247–249; nicht-leere Zellen, Zusätze abgetrennt) | {c['zellen']} |",
f"| davon identisch | {c['gleich']} |",f"| davon abweichend | {c['abw']} |",
f"| Deutsche Bedeutungen an Pronomen-Zellen (S.241) getrennt verglichen | {c['de_zellen']} (identisch {c['de_gleich']}, abweichend {c['de_abw'] if 'de_abw' in c else 0}) |",
f"| Zellen nur in A vorhanden (S.244–246, B hat dort nur Titel/Inhaltsnotiz) | {c['nur_A_zellen']} (nicht verglichen, siehe Abweichung „fehlt in B“) |",
f"| Stammformenzeilen verglichen (S.250–253) | {c['sf_zeilen']} |",
f"| davon identisch (Infinitiv, Präsens, Perfekt, Deutsch, Nr.) | {c['sf_gleich']} |",f"| davon abweichend | {c['sf_abw']} (je 1 Feld) |",
f"| Hinweiszeilen zu Stammformen-Gruppen (S.250) | 3 von 3 identisch |","",
"Je Seite (Formen-Zellen): "+"; ".join(f"S.{k}: {v['zellen']} Zellen, {v.get('abw',0)} abweichend" for k,v in r['page'].items()),"",
"## Strukturunterschiede ohne Inhaltsunterschied (nicht als Abweichung gezählt)","",
"- A: Zeilen als Strings mit ` | ` / ` || ` (links Präsensstamm, rechts Perfektstamm); B: Objekte mit `bezeichnung` + `formen` pro Spalte, Perfektstamm als eigene Spalte(n), Zeilenbezeichnung kombiniert („Präs. / Perf. 1. Sg.“).",
"- Verbundene Zellen: A listet die Form einmal (Zusatz „(verbunden)“, „(jeweils verbunden)“, „(m/f)“, „(n)“ usw.), B setzt sie in die erste Spalte mit „(m/f/n verbunden)“ und lässt die übrigen leer. Die Zusätze (A 55, B 52 Stück) wurden vor dem Vergleich abgetrennt; als Zusatztexte unterscheiden sie sich nur in der Schreibweise und wurden nicht als Abweichung gewertet.",
"- A-Zeilen „Kopf:“, „Spalten:“, „Hinweis:“, „Fußnote:“ sind Metazeilen (nicht gezählt); B legt diese Angaben in `spalten`, Titel und `hinweise`.",
"- S.243 Numeralia 1–12: A führt die römische Zahl als Zeilenbezeichnung, B als eigene Zelle; Inhalt gleich.",
"- Stammformen: A als Textzeile mit „[Gruppe]“, „nr.“ und „(Hinweis: …)“; B als Felder (gruppe, nr, infinitiv, praesens, perfekt, deutsch, eingerueckt). Eingerückte Zeilen (Kompositum) sind in A durch Leerzeichen, in B durch `eingerueckt` markiert; die Folge der 109 Zeilen ist identisch.",
"- Die Hinweise unter Nr. 1, 4, 14 stehen in A in der Zeile, in B in `hinweise` (Wortlaut identisch).",
"- Titel/Musterwort-Zeilen weichen in der Schreibweise des Titels leicht ab („:“ vs „–“); Spaltenköpfe wurden nicht Zelle für Zelle verglichen.","",
"## Abweichungen (nach Seite sortiert)","",
f"Gesamt: {len(devs)+1} Einträge; je Art: ",""]
from collections import Counter
cc=Counter(d['art'] for d in devs); cc['Längenzeichen']+=1
L[-2]+= ", ".join(f"{k}: {v}" for k,v in cc.items())+"  (Der Eintrag zur Überschrift S.252 zählt als Längenzeichen und ist in der Liste unten mit enthalten.)"
L+=["","| Nr | Seite | Tabelle/Zeile | Fassung A | Fassung B | Art |","|---|---|---|---|---|---|"]
rows=[]
for d in devs:
    a=d['a'] if d['a'] is not None else '–'; b=d['b'] if d['b'] is not None else '–'
    rows.append((d['seite'],short(d['ort']),a,b,d['art']))
rows.append((252,'Überschrift Stammformen „Kons. Konjugation (…)“ (Gruppen Nr. 53–56, 4 Zeilen)','(ī)','(ĭ) Breve','Längenzeichen'))
rows.sort(key=lambda x:x[0])
for i,x in enumerate(rows,1): L.append(f"| {i} | {x[0]} | {x[1]} | {x[2]} | {x[3]} | {x[4]} |")
L+=["","## Anmerkungen zu den Abweichungen (Fakten / Annahmen getrennt)","",
"Fakten:","- S.249 īre: A schreibt isse/istī/istis, B īsse/īstī/īstis; B vermerkt in `unsicher`, dass im Druck kontrahiert und ohne Strich „īstī, īstis, īsse“ stehe. Entscheidung nur am Buch möglich.",
"- S.251 intellegō/neglegō: B mit Akut (intéllegō, néglegō), A ohne Zeichen; B vermerkt, die Akzente seien so gedruckt, A hält sie für Anzeigeartefakt.",
"- S.251 fingere: A finxī, B fīnxī. S.252 tangere: A tetigī, B tétigī (Akut).",
"- S.252/253 Überschrift: B (ĭ) mit Breve, A (ī).",
"- S.244–246: B hat keine Zellen erfasst (nur Titel/Inhalt), A 153 Zellen. Für diese Seiten gibt es keinen Zweitabgleich.","",
"Annahmen:","- Die Akut-Zeichen (intéllegō, néglegō, tétigī) könnten Bildschirmartefakte sein; beide Helfer vermerken Artefakte bei ī/ē/ō. Nicht belegt.","- Hinweis aus den Notizen beider Helfer: nur ein Durchlauf je Seite, keine voneinander unabhängige Prüfung am Original über die zwei Abschriften hinaus; gleich heißt nur „beide haben dasselbe gelesen“."]
open('/home/claude/ergebnisse/band1_formen_AB_vergleich.md','w').write("\n".join(L)+"\n")
print(len(rows),cc)
