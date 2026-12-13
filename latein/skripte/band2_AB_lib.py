import json, re, unicodedata
P='/home/claude/ergebnisse/'
def load(n): return json.load(open(P+f'band2_formentabellen_buch_{n}.json'))
def norm(s):
    s=unicodedata.normalize('NFC',str(s))
    s=s.replace('…','...').replace(' ',' ')
    s=re.sub(r'\s+',' ',s).strip()
    return s
def cells(d):
    out=[]  # (seite, tabidx, zeilenidx, spaltenidx, label, raw)
    for ti,t in enumerate(d['tabellen']):
        for zi,z in enumerate(t['zeilen']):
            for ci,f in enumerate(z['formen']):
                out.append((t['seite'],ti,zi,ci,z['bezeichnung'],f))
    return out
