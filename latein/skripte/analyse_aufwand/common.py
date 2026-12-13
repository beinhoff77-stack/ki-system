# -*- coding: utf-8 -*-
"""Gemeinsame Helfer fuer die Aufwandsanalyse (nur lesen aus /home/claude/latein)."""
import json, re, unicodedata, collections, statistics
B='/home/claude/latein/'
OUT='/home/claude/skripte/analyse_aufwand/'
def jl(p): return json.load(open(B+p,encoding='utf-8'))
def sj(obj,path): json.dump(obj,open(path,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
def nm(s):
    """ohne Laengenzeichen/Akzente, klein"""
    s=unicodedata.normalize('NFD',s or '')
    s=''.join(c for c in s if not unicodedata.combining(c))
    return s.lower().replace('\n',' ').strip()
def clean(s): return re.sub(r'\s+',' ',(s or '').replace('\n',' ')).strip()
STUFE={1:'Kern',2:'wichtig',3:'Rand'}
def band_of(l): return 1 if l<=25 else (2 if l<=50 else 3)
def load_lemmata(): return jl('bestand/lemmata.json')['lemmata']
def load_stufen():
    d=jl('plan/wichtigkeit_woerter_v2.json')['lemmata']
    return {x['lemma_id']:x for x in d}

def uebungen_mit_lektion():
    """Liste der Uebungen mit 'lek' (Lektion der Uebung; Zwischenuebungen nach Seite = vorangehende Lektion, 0 vor Lektion 1)
       und 'zuordnung' (Eintrag aus uebung_ziel_zuordnung, falls vorhanden)."""
    U=jl('bestand/uebungen.json'); Z={z['uebung_id']:z for z in jl('bestand/uebung_ziel_zuordnung.json')['zuordnungen']}
    LK=jl('bestand/lektionen.json')['lektionen']
    start={}
    for l in LK: start.setdefault(l['band'],[]).append((l['lektion'],l['startseite']))
    out=[]
    for u in U:
        if 'lektion' in u: lek=u['lektion']; how='lektion'
        else:
            try: p=int(re.match(r'\d+',str(u['seite'])).group(0))
            except Exception: p=None
            lek=None
            if p is not None:
                cand=[k for k,s in start[u['band']] if s<=p]
                lek=max(cand) if cand else (min(k for k,s in start[u['band']])-1)
            how='seite'
        out.append(dict(u,lek=lek,lek_herkunft=how,zuordnung=Z.get(u['id'])))
    return out
def schritt_von_ziel():
    return {x['id']:x for x in jl('bestand/lernziele.json')}
