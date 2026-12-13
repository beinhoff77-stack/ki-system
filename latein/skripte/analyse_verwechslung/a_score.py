import sys; sys.path.insert(0,'/home/claude/skripte/analyse_verwechslung')
from a_pool import *
def score(k,e):
    a,b=k; A,B=idx[a],idx[b]
    s=0
    arten=e['arten']
    base={'T3_identisch_praesens':7,'T3_identisch_perfekt':9,'T3_identisch_ppp':8,'T1_laengenzeichen':10,'T2_abstand1':6 if wa(A)==wa(B) else 4,'T2_abstand2':3,'T3_stammform_perfekt':5,'T3_stammform_ppp':3}
    s+=max(base[x] for x in arten)+2*(len(arten)-1)
    for l in (a,b): s+={1:3,2:1.5,3:0}[stufe(l)]
    if wa(A)==wa(B): s+=1
    if abs(lek(A)-lek(B))<=5: s+=1
    return s
if __name__=='__main__':
    rows=sorted(((score(k,e),k,e) for k,e in pool.items()),reverse=True)
    for sc,k,e in rows[:90]:
        print(sc,short(idx[k[0]])[:44],'||',short(idx[k[1]])[:44],list(e['arten']))
