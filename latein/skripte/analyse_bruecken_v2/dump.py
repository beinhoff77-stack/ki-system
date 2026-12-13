import json,sys
sys.path.insert(0,'/home/claude/skripte/analyse_bruecken_v2')
import lexikon as L
d=json.load(open('/home/claude/latein/plan/analyse_bruecken.json'))
W=d['woerter']
fam={}
for f in d['familien']:
    for m in f['mitglieder']: fam.setdefault(m['lemma_id'],[]).append(f)
a,b=int(sys.argv[1]),int(sys.argv[2])
for i in range(a,b):
    x=W[i]; br=x['brücken']
    de=' '.join(f"{w}[{L.de_level(w)}]" for w in br['deutsche_fremdwoerter'])
    en=' '.join(f"{e['wort']}={e['deutsch']}[{L.en_level(e['wort'])}]" for e in br['englische_woerter'])
    s=f"{i+1}|{x['grundform']}|{x['deutsch']}|L{x['lektion']} s{x['stufe']}|{x['erschliessbarkeit']['klasse']}|DE:{de}|EN:{en}"
    if br['warnung']: s+=f"|WARN({br['warnung_art']}):{br['warnung']}"
    e=x['erschliessung']
    if e: s+=f"|ABL:{e['text']}{'' if e['basis_frueher'] else ' (Basis SPAETER)'}"
    fs=fam.get(x['lemma_id'],[])
    if fs:
        mem=[m['grundform'] for m in fs[0]['mitglieder'] if m['lemma_id']!=x['lemma_id']][:5]
        if mem: s+=f"|FAM:{','.join(mem)}"
    print(s)
