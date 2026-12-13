import json,os,shutil
B='/home/claude/latein'
def load(p): return json.load(open(p,encoding='utf-8'))
def save(o,p): json.dump(o,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
def backup(p):
    q=p+'.vor_feinarbeit'
    if not os.path.exists(q): shutil.copy2(p,q)
LOG='/home/claude/skripte/feinarbeit1/protokoll_log.json'
def log(aufgabe,datei,stelle,feld,alt,neu,beleg):
    L=load(LOG) if os.path.exists(LOG) else []
    L.append(dict(aufgabe=aufgabe,datei=datei,stelle=stelle,feld=feld,alt=alt,neu=neu,beleg=beleg)); save(L,LOG)
