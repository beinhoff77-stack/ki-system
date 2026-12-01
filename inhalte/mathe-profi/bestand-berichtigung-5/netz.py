"""Würfelnetze aus der Grafik lesen (Zellen = Einheitsquadrate mit allen vier Kanten), falten (Würfel abrollen) und auf 2 × 2-Blöcke prüfen."""
import json
def zellen(g):
    P=g['punkte']; L={frozenset(x[:2]) for x in g['linien']}
    pos={tuple(v):k for k,v in P.items()}
    out=[]
    for (x,y),k in pos.items():
        ecken=[(x,y),(x+1,y),(x+1,y+1),(x,y+1)]
        if all(e in pos for e in ecken):
            kanten=[frozenset((pos[ecken[i]],pos[ecken[(i+1)%4]])) for i in range(4)]
            if all(kk in L for kk in kanten): out.append((x,y))
    return out
def falten(cells):
    # Würfel rollen: Zustand = (unten, vorne, rechts) als Vektoren; Fläche = Richtung der Normalen
    S=set(cells); start=cells[0]
    # Flächennormale der Zelle im Würfelkoordinatensystem; rollen über Kante
    import collections
    face={start:(0,0,-1)}  # Boden
    # Orientierung: Abbildung der Ebenenrichtungen +x,+y auf Würfelrichtungen
    orient={start:((1,0,0),(0,1,0))}
    Q=collections.deque([start])
    def neg(v): return tuple(-a for a in v)
    while Q:
        c=Q.popleft(); n=face[c]; ex,ey=orient[c]
        for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
            d=(c[0]+dx,c[1]+dy)
            if d not in S or d in face: continue
            step=ex if dx==1 else neg(ex) if dx==-1 else ey if dy==1 else neg(ey)
            # beim Hochklappen: neue Normale = Schrittrichtung, neue Schrittrichtung = -alte Normale
            nn=step; ns=neg(n)
            if dx!=0: nex=(ns if dx==1 else neg(ns)); ney=ey
            else: ney=(ns if dy==1 else neg(ns)); nex=ex
            face[d]=nn; orient[d]=(nex,ney); Q.append(d)
    return len(face)==6 and len(set(face.values()))==6
def block(cells):
    S=set(cells); return any({(x,y),(x+1,y),(x,y+1),(x+1,y+1)}<=S for x,y in S)
if __name__=='__main__':
    from pathlib import Path
    A=json.load(open(Path(__file__).resolve().parent.parent.parent / 'themen/messen.koerper_darstellung.json'))['aufgaben']
    for i,a in enumerate(A):
        if a['l']=='netz' and a['y']=='auswahl' and 'grafik' in a['f'] and any('überlappen' in x for x in a['a']):
            c=zellen(a['f']['grafik']); ok=falten(c); b=block(c)
            soll=a['a'][a['o']['index']][:30]
            print(i,a['p'],len(c),'gueltig' if ok else 'ungueltig','block' if b else '-','| soll:',soll)
