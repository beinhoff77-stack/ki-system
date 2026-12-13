import sys,re,unicodedata,json
sys.path.insert(0,'/home/claude/skripte/gpt_auswertung')
from gram_laden import *
def strip(w):
    n=unicodedata.normalize('NFD',w)
    return ''.join(c for c in n if not unicodedata.combining(c)).lower()
def worte(t):
    t=t.replace('-','')
    return re.findall(r"[A-Za-zĀāĒēĪīŌōŪūĂăĔĕĬĭŎŏŬŭÁÉÍÓÚáéíóúǎěǐǒǔ]+",t)
E=laden()
out=[]
for e in E:
    quelle={}
    texts=[e['regel']]+[c for c in zellen(e)]+[x['lat'] for x in e['buchbeispiele_kurz']]
    for t in texts:
        for w in worte(t):
            quelle.setdefault(strip(w),set()).add(w)
    for k,v in quelle.items():
        if len(v)>1 and len(k)>=3:
            # Schreibungen, die sich nur durch Längenzeichen unterscheiden, hier: alles in diesem Eintrag
            out.append((e['band'],e['lektion'],e['schritt'],e['seite'],sorted(v)))
for o in out: print(o)
print(len(out))
