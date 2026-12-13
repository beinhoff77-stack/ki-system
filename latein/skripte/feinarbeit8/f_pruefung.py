# Feinarbeit 8, Teil E: Prüfungen. python3 -I
import json,hashlib,collections,re
B='/home/claude/latein/bestand'
def J(p): return json.load(open(p,encoding='utf-8'))
W=J(B+'/woerter.json'); L=J(B+'/lernziele.json'); U=J(B+'/uebungen.json'); EF=J(B+'/einfuehrungen.json')
res={}
res['woerter']=len(W)
res['schritte']=sum(1 for e in L if e['id'].startswith('G-')); res['kann']=sum(1 for e in L if e['id'].startswith('Z-')); res['wortschatz_ziele']=sum(1 for e in L if e['id'].startswith('L-'))
res['lernziele_gesamt']=len(L); res['uebungen']=len(U)
res['einfuehrungen']=sum(1 for e in EF if e['id'].startswith('E-')); res['einstiege']=sum(1 for e in EF if e['id'].startswith('S-'))
print(res); print(collections.Counter(e['id'][:2] for e in L), collections.Counter(e['id'][:2] for e in EF))
A=B+'/alt_v5'
ids_ok=True
for fn in ('woerter','lernziele','uebungen','einfuehrungen'):
    a=[e['id'] for e in J(f'{A}/{fn}.json')]; b=[e['id'] for e in J(f'{B}/{fn}.json')]
    print(fn,'Kennungen identisch (Menge und Reihenfolge):',a==b); ids_ok&=(a==b)
# Feld-Diff gegen Log
D=J('/home/claude/skripte/feinarbeit8/diff_v5_v6.json')['details']['lernziele.json']['felder']
LOG=[x for x in J('/home/claude/skripte/feinarbeit8/a_quellen_log.json') if not x['datei'].startswith('fuer_gpt')]
logG=collections.defaultdict(set)
for x in LOG:
    kid=re.sub(r' \(.*','',x['kennung']); logG[kid].add(x['feld'].split(' (')[0].split('.')[0].split('[')[0])
dG=collections.defaultdict(set)
for k,t,p,a_,b_ in D:
    if k.startswith('G-'): dG[k].add(p.lstrip('.').split('.')[0].split('[')[0])
print('Diff G-Kennungen',len(dG),'Log-Kennungen',len(logG))
for k in sorted(set(dG)|set(logG)):
    # Feldnamen im Log: buchbeispiele_kurz -> buchbeispiele; kann -> (Kann-Eintrag Z-)
    lf={ {'buchbeispiele_kurz':'buchbeispiele'}.get(f,f) for f in logG.get(k,set())}
    lf={f for f in lf if f!='kann'}
    df=dG.get(k,set())
    if lf!=df: print('ABWEICHUNG',k,'Log',sorted(lf),'Diff',sorted(df))
z=[(k,t,p) for k,t,p,a_,b_ in D if k.startswith('Z-')]
print('Z-Diffs',len(z),collections.Counter((t,p) for k,t,p in z))
print('Gesamt Feld-Diff lernziele:',collections.Counter(t for k,t,p,a_,b_ in D))
# md5 der nicht betroffenen Dateien
vor={l.split()[1]:l.split()[0] for l in open('/tmp/md5_vor.txt')}
nach={}
import subprocess
for f in vor:
    nach[f]=hashlib.md5(open(f'{B}/{f}','rb').read()).hexdigest()
chg=[f for f in vor if vor[f]!=nach[f]]
print('geändert gegenüber Stand vor Feinarbeit 8:',chg)
print('byte-gleich:',len(vor)-len(chg),'von',len(vor))
for f in ('woerter.json','lemmata.json','uebungen.json','lesetexte.json','uebung_ziel_zuordnung.json','einfuehrungen.json','lektionen.json','stichwort_gruppen.json'): print(f,'byte-gleich',vor[f]==nach[f])
