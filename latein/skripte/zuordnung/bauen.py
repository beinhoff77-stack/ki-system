import json,sys,glob,re
B='/home/claude/latein/bestand/'
U={u['id']:u for u in json.load(open(B+'uebungen.json'))}
Zs={z['id'] for z in json.load(open(B+'lernziele.json'))}
FA={'wa':'wortschatz_abrufen','wbi':'wortbildung','fe':'form_erkennen','fb':'form_bilden','sa':'satz_analysieren','ul':'uebersetzen_lat_de','ud':'uebersetzen_de_lat','tv':'textverstaendnis','ks':'kultur_sachwissen','sv':'sprachvergleich','ml':'methode_lernen','fs':'frei_schreiben_sprechen','so':'sonstiges'}
SI={'h':'hoch','m':'mittel','n':'niedrig'}
def zid(tok,band,lek):
    if tok.startswith('@'):
        a,b=tok[1:].split(':')
        if a.startswith('B'):
            bb,ll=re.match(r'B(\d)L(\d+)',a).groups(); return f"Z-B{bb}-L{int(ll):02d}-{b}"
        return f"Z-B{band}-L{int(a):02d}-{b}"
    return f"Z-B{band}-L{lek:02d}-{tok}"
res=[];fehler=[]
for f in sorted(glob.glob('/home/claude/skripte/zuordnung/daten/*.txt')):
    for line in open(f,encoding='utf8'):
        line=line.strip()
        if not line: continue
        p=line.split('|')
        if len(p)!=5: fehler.append(('format',line));continue
        key,zs,fa,si,beg=p
        uid='U-B'+f.split('/')[-1][1]+'-'+key if not key.startswith('U-') else key
        if uid not in U: fehler.append(('uid',uid));continue
        u=U[uid]
        lek=u.get('lektion')
        band=u['band']
        ziele=[zid(t,band,lek) for t in zs.split(',') if t]
        for z in ziele:
            if z not in Zs: fehler.append(('zid',uid,z))
        kand=u.get('ziel_kandidaten',[])
        quelle='fachlich'
        if kand:
            quelle='randkennung'
            if not ziele or any(z not in kand for z in ziele): fehler.append(('kand',uid,ziele,kand))
            si='h'
        if fa not in FA: fehler.append(('fa',uid,fa))
        if len(ziele)>3: fehler.append(('>3',uid))
        res.append({'uebung_id':uid,'ziele_zugeordnet':ziele,'faehigkeit':FA.get(fa,fa),'sicherheit':SI[si],'quelle_zuordnung':quelle,'begruendung':beg})
print('Einträge',len(res),'Fehler',len(fehler))
for e in fehler[:60]: print(e)
json.dump({'stand':'2026-12-09','zuordnungen':res},open(B+'uebung_ziel_zuordnung.json','w'),ensure_ascii=False,indent=1)
