import json,os,sys
OUT='/home/claude/latein/bestand/feinarbeit12_vorschlaege/'
STORE='/home/claude/skripte/druckpruefung_b3/ergebnisse.json'
def load():
    return json.load(open(STORE)) if os.path.exists(STORE) else {'bearbeitet':[],'rest':'','meta':{}}
def add(items):
    d=load()
    ids={i['nr'] for i in d['bearbeitet']}
    for i in items:
        d['bearbeitet']=[x for x in d['bearbeitet'] if x['nr']!=i['nr']]
        d['bearbeitet'].append(i)
    json.dump(d,open(STORE,'w'),ensure_ascii=False,indent=1)
