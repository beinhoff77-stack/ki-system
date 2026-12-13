import sys, json, statistics
sys.path.insert(0,'/home/claude/skripte/grammatik_vergleich')
from daten import *
OUT='/home/claude/latein/plan/grammatik_vergleich/'
L2=["PON","ROM","NOV","LAT"]
def cell(b,d):
    v=d.get(b)
    if not v: return "–"
    return "L%d (%d%%)"%(v,round(100*v/BOOKS[b]["N"]))
# ---------- andere_lehrwerke.md + json
md=["# Andere Lehrwerke: Grammatik-Reihenfolge je Lektion","",
"Stand 13.12.2026. Recherche-Helfer, ungeprüft. Skripte: `/home/claude/skripte/grammatik_vergleich/` (daten.py, bauen.py, auswerten.py). Maschinenlesbar: `andere_lehrwerke.json`.","",
"**Lesart.** BELEGT = aus der verlinkten Quelle. Wichtig: Das Abrufwerkzeug lieferte meist eine **Zusammenfassung** der Seite, keinen Volltext; die Zeilen unten sind meine Kurzfassung dieser Zusammenfassungen (keine Wortlautzitate). Ein Strich bedeutet: im abgerufenen Auszug nicht ausgewiesen, **nicht** 'fehlt im Buch'. EIGENE AUSWERTUNG und EINSCHÄTZUNG stehen nur in vergleich.md und sind dort gekennzeichnet.","",
"## 0. Übersicht der verwendeten Lehrwerke","",
"| Kürzel | Lehrwerk | Zielgruppe | Lektionen bis Ende Spracherwerb | Quelle | Status |","|---|---|---|---|---|---|",
f"| PON | Pontes Gesamtband 2020 (Klett) | Latein 2. FS (Verlagsplan Niedersachsen) | 31 + T1-T6 = 37 | [Klett Stoffverteilung NI]({SRC['PONTES_GES']}) | abgerufen (Zusammenfassung) |",
f"| PON_BY1 | Pontes Bayern Band 1 (2. FS, ab Kl. 6) | Bayern | Band 1 = 17 Lektionen; Bd. 2/3 nicht gefunden | [Klett Inhaltsverzeichnis, vorläufige Fassung]({SRC['PONTES_BY1']}) | abgerufen, nur Bd. 1 |",
f"| ROM | ROMA Ausgabe A (Buchner) | Latein 2. FS (Synopsen BW) | 30 (L29/30 ohne neue Grammatik) | [Synopse L1-12]({SRC['ROMA_1']}), [L13-30]({SRC['ROMA_2']}), [Konzeption]({SRC['ROMA_K']}) | abgerufen |",
f"| ROMA B | ROMA B (Bayern) | Bayern | Band 1 = 12 Lektionen; Gesamtzahl nicht gefunden | [Verlagsprospekt]({SRC['ROMAB']}) | nur Konzept, keine Stoffliste |",
f"| NOV | prima.nova (Buchner), 2011 | Latein 2. FS | 44 + Additum = 45; ca. 2,5 Jahre, ca. 280 Std. | [Inhaltsverzeichnis]({SRC['NOVA_TOC']}), [Konzeption]({SRC['NOVA_K']}) | Titel steht nicht im Dokument; Zuordnung per Abgleich mit [prima.nova-Synopse]({SRC['NOVA_SYN']}) (Lektion 2 stimmt überein) und der Lektionszahl 45 |",
f"| LAT | LATEIN (Buchner, neu 2025/26) | im Text nicht genannt | Teil 1: 20 Stofflektionen (+6 Lese-, +6 Übergangslektüre); Teil 2: +3 Stofflektionen | [Konzeption]({SRC['LAT_K']}), [Synopse Hessen]({SRC['LAT_SYN']}) | Teil-2-Stoff nicht abrufbar |",
f"| CAM | Campus B 1-3 (Buchner, Bayern) | **Latein als 1. Fremdsprache** (Kontrast) | mindestens 102 (Quelle endet; L76-79 fehlen) | [Campus 1]({SRC['C1']}), [Campus 2]({SRC['C2']}), [Campus 3]({SRC['C3']}) (LMU, Projekt Latein plus) | nur Kontrast, nicht gleichrangig |",
"","Nicht verwertet: Buchner-Dokument [2270.pdf](https://www.ccbuchner.de/_files_media/mediathek/downloads/2270.pdf) (28 Lektionen, Spätbeginner-Lehrgang, Titel nicht im Dokument) und [1714.pdf](https://www.ccbuchner.de/_files_media/mediathek/downloads/1714.pdf) (30 Lektionen, Titel nicht im Dokument): Zuordnung zu einem Lehrwerk nicht gesichert und kein L2-Kurs belegt.","",
"Mit Zeitrahmen: Adeamus 68 Lektionen; ROMA 30; Pontes 37; prima.nova 45; LATEIN 20 (+3). Lektionen sind **nicht gleich groß** (Adeamus im Schnitt etwa 3 Grammatikschritte je Lektion, laut lernziele.json 205 Schritte in 67 Lektionen mit Grammatik).",""]
order=["PON_BY1","PON","ROM","NOV","LAT","CAM"]
for k in order:
    t=TAB[k]
    md+=[f"## {t['name']}","",f"Quelle: {t['quelle']}  ","Lektionen: "+t['n'],"","| Lektion | Neue Grammatik (Kurzfassung) |","|---|---|"]
    for n in sorted(t['rows']): md.append(f"| {n} | {t['rows'][n]} |")
    md.append("")
md+=["## ROMA B (Bayern), soweit belegt","",
f"Quelle: [{SRC['ROMAB']}]({SRC['ROMAB']}). ROMA B Band 1 hat 12 Lektionen zu je drei Doppelseiten (ca. 8-9 Stunden je Lektion). Eine vollständige Stoffliste enthält der Prospekt nicht. Belegte Einzelstellen: Lektion 2 Akkusativ a/o (Sg. und Pl.) mit Präpositionen; Lektion 4 Unterscheidung der Endung -ae; Lektion 6 Ablativ mit Präpositionen und Neutra; Adjektive und KNG-Kongruenz an anderer Stelle. Gesucht, aber nicht gefunden: Synopse zum LehrplanPLUS Bayern für ROMA B.",""]
md+=["## Nicht gefunden / nicht abrufbar","",
"- Pontes Bayern Band 2 und 3 (Inhaltsverzeichnis): Suchtreffer führten nur zu Band 1; ersatzweise Pontes Gesamtband (NI-Plan) und [Pontes Band 2 allgemein]("+SRC['PONTES_B2']+") (12 Lektionen: Passiv, Relativsätze, PPP, PC, PPA, Abl. abs., Irrealis, ut, cum, u-Deklination; Lektionsnummern dort nicht gedruckt).",
"- ROMA B Band 2/3, Campus C, Cursus (Bayern-Ausgabe B), VIA MEA (Cornelsen): keine Lektion-für-Lektion-Liste gefunden. Für Cursus Neue Ausgabe (Lektion 1-36) nur eine NRW-Synopse gefunden, die Grammatikthemen je Lektion nicht benennt ([5824.pdf](https://www.ccbuchner.de/_files_media/mediathek/downloads/5824.pdf)).",
"- prima. (2020, 28 Lektionen): Konzeption abgerufen ([5901.PDF]("+SRC['PRIMA_K']+")), Stoffliste je Lektion nicht lesbar (Synopsen als Binärdaten geliefert).",
"- ISB-Stoffverteilungen für Bayern zu diesen Lehrwerken: nicht gefunden.",
"- Heidelberger Studienbuch zur Grammatikeinführung (Kuhlmann u. a.): Zugriff verweigert (Bot-Schutz), siehe einfuehrungsarten.md."]
open(OUT+'andere_lehrwerke.md','w').write("\n".join(md)+"\n")
js={"stand":"2026-12-13","hinweis":"Kurzfassungen aus Zusammenfassungen des Abrufwerkzeugs; kein Volltext","lehrwerke":{}}
for k in order:
    t=TAB[k]
    js["lehrwerke"][k]={"name":t["name"],"quelle":t["quelle"],"lektionen":t["n"],"tabelle":[{"lektion":n,"grammatik":t["rows"][n]} for n in sorted(t["rows"])]}
js["vergleichsbasis"]={b:{"name":v["name"],"N":v["N"],"hinweis":v["hinweis"]} for b,v in BOOKS.items()}
js["erste_einfuehrung_je_thema"]=[{"thema":n,"gruppe":g,"lektion":d} for n,g,d in T]
js["nicht_gefunden"]=["Pontes Bayern Bd 2/3","ROMA B Bd 2/3 Stoffliste","Campus C","Cursus B Bayern","VIA MEA","ISB-Stoffverteilung","prima. 2020 Stoffliste je Lektion"]
json.dump(js,open(OUT+'andere_lehrwerke.json','w'),ensure_ascii=False,indent=1)
