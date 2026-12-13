import json,os,collections
B='/home/claude/latein/bestand'; A=B+'/alt_v1'
def J(p): return json.load(open(p,encoding='utf-8'))
def diff(a,b,path,out):
    if isinstance(a,dict) and isinstance(b,dict):
        for k in sorted(set(a)|set(b)):
            if k not in b: out.append(('entfallen',path+'.'+k,a[k],None))
            elif k not in a: out.append(('neu',path+'.'+k,None,b[k]))
            else: diff(a[k],b[k],path+'.'+k,out)
    elif isinstance(a,list) and isinstance(b,list) and len(a)==len(b):
        for i,(x,y) in enumerate(zip(a,b)): diff(x,y,f'{path}[{i}]',out)
    elif a!=b: out.append(('geaendert',path,a,b))
res={}; alle={}; kenn_alt=set(); kenn_neu=set()
for fn,key in (('woerter',lambda e:e['id']),('lernziele',lambda e:e['id']),('uebungen',lambda e:e['id']),('einfuehrungen',lambda e:e['id'])):
    a=J(f'{A}/{fn}.json'); b=J(f'{B}/{fn}.json')
    ia={key(e):e for e in a}; ib={key(e):e for e in b}
    assert len(ia)==len(a) and len(ib)==len(b)
    kenn_alt|=set(ia); kenn_neu|=set(ib)
    out=[]
    for k in ia:
        if k in ib: 
            o=[]; diff(ia[k],ib[k],'',o)
            for t,p,x,y in o: out.append((k,t,p,x,y))
    res[fn+'.json']=dict(entfallene_eintraege=sorted(set(ia)-set(ib)),neue_eintraege=sorted(set(ib)-set(ia)),felder=out)
# lektionen: Schlüssel (band,lektion)
a=J(f'{A}/lektionen.json'); b=J(f'{B}/lektionen.json')
ia={(e['band'],e['lektion']):e for e in a['lektionen']}; ib={(e['band'],e['lektion']):e for e in b['lektionen']}
out=[]
for k in ia:
    o=[]; diff(ia[k],ib[k],'',o)
    for t,p,x,y in o: out.append((f'L{k[0]}.{k[1]}',t,p,x,y))
o=[]; diff(a['baende'],b['baende'],'.baende',o)
for t,p,x,y in o: out.append(('baende',t,p,x,y))
res['lektionen.json']=dict(entfallene_eintraege=sorted(set(map(str,ia))-set(map(str,ib))),neue_eintraege=sorted(set(map(str,ib))-set(map(str,ia))),felder=out)
je={}
for fn,v in res.items():
    c=collections.Counter(t for _,t,_,_,_ in v['felder'])
    je[fn]=dict(geaenderte_felder=c['geaendert'],neue_felder=c['neu'],entfallene_felder=c['entfallen'],neue_eintraege=len(v['neue_eintraege']),entfallene_eintraege=len(v['entfallene_eintraege']))
json.dump(dict(je_datei=je,kennungen_verschwunden=sorted(kenn_alt-kenn_neu),kennungen_neu=sorted(kenn_neu-kenn_alt),details=res),open('/home/claude/skripte/feinarbeit1/diff_v1_v2.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(json.dumps(je,indent=0,ensure_ascii=False)); print('verschwunden',sorted(kenn_alt-kenn_neu),'neu',sorted(kenn_neu-kenn_alt))
# (c) uebung_ziel_zuordnung
Z=J(B+'/uebung_ziel_zuordnung.json')['zuordnungen']
ids_u={e['id'] for e in J(B+'/uebungen.json')}; ids_z={e['id'] for e in J(B+'/lernziele.json')}
fehl_u=[z['uebung_id'] for z in Z if z['uebung_id'] not in ids_u]; fehl_z=sorted({x for z in Z for x in z['ziele_zugeordnet'] if x not in ids_z})
print('(c) Zuordnungen',len(Z),'fehlende Übungs-IDs',fehl_u,'fehlende Ziel-IDs',fehl_z)
json.dump(dict(zuordnungen=len(Z),fehlende_uebungen=fehl_u,fehlende_ziele=fehl_z),open('/home/claude/skripte/feinarbeit1/check_c.json','w'))
