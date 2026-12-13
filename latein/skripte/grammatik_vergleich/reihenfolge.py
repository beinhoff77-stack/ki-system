import json
d=json.load(open('/home/claude/latein/bestand/lernziele.json'))
g=[x for x in d if x['typ']=='schritt']
by={}
for x in g: by.setdefault((x['band'],x['lektion']),[]).append(x)
out=["# Reihenfolge der Grammatik in Adeamus! Ausgabe C, Band 1-3","",
"Stand 13.12.2026. Erzeugt per Skript `/home/claude/skripte/grammatik_vergleich/reihenfolge.py` aus `/home/claude/latein/bestand/lernziele.json` (205 Schritte vom Typ `schritt`). Fakt = aus der Datei. Titel sind die Schritt-Titel der Datei, leicht gekürzt (nur `Verb:`/`Substantiv:` usw. behalten). WH = Wiederholung im Buch, `Geschafft!` = Zwischenübersicht; beides ist nicht neu eingeführt und in der Spalte `neu` nicht mitgezählt.","",
"Lektion 25 hat keine Grammatikschritte (reine Lektüre-Lektion, laut analyse_aufwand.md). Lektionen 1-24 = Band 1, 26-50 = Band 2, 51-68 = Band 3. Prozent = Lektionsnummer / 68.","",
"| Bd | L | % | neu | Neu eingeführte Themen (Schritt-Titel) | Schritt-IDs |","|---|---|---|---|---|---|"]
for k in sorted(by,key=lambda k:k[1]):
    s=by[k]; neu=[x for x in s if not x['schritt'].startswith(('WH','GESCHAFFT'))]
    t="; ".join(x['titel'].replace('Geschafft! ','Geschafft: ') for x in s)
    ids=", ".join(x['id'].split('-',2)[2] for x in s)
    out.append(f"| {k[0]} | {k[1]} | {round(100*k[1]/68)} | {len(neu)} | {t} | {ids} |")
out+=["","Gesamt: %d Schritte in 67 Lektionen mit Grammatik."%len(g)]
open('/home/claude/latein/plan/grammatik_vergleich/adeamus_reihenfolge.md','w').write("\n".join(out)+"\n")
