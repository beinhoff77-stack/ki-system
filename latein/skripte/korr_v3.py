import json,sys,re,shutil
src='/home/claude/paket/';dst='/home/claude/band1_v3/'
LAT={ 'adulēscēns, adulēscentis m. (Gen. Pl. adulēscentium)':'adulēscēns, adulēscentis m; Gen. Pl. adulēscentium',
 'ūnus, -a, -um (Gen. ūnīus, Dat. ūnī)':'ūnus, -a, -um; Gen. ūnīus, Dat. ūnī',
 'nūllus, -a, -um (Gen. nūllīus, Dat. nūllī)':'nūllus, -a, -um; Gen. nūllīus, Dat. nūllī',
 'urbs, urbis f. (Gen. Pl. urbium)':'urbs, urbis f; Gen. Pl. urbium',
 'ars, artis f. (Gen. Pl. artium)':'ars, artis f; Gen. Pl. artium',
 'tam (bei Adjektiven)':'tam (bei Adj.)',
 'īnfēlīx; Gen. īnfēlīcis':'īnfēlix; Gen. īnfēlīcis',
 'hortus, -ī':'hortus, -ī m', 'cōgere, cōgō, coēgī':'cōgere, -ō, coēgī'}
log=[]
def fix(w,lek):
    o=dict(w)
    if w['latein'] in LAT and (lek==25 or not w['latein'].startswith(('hortus','cōgere'))): w['latein']=LAT[w['latein']]
    for f in ('latein','deutsch'):
        s=w[f]; s=s.replace('( ','(').replace('Gen.Pl.','Gen. Pl.').replace('...','…'); s=re.sub(r'\s*/\s*(?=(wir|die Diebin))',' / ',s); w[f]=s
    if lek==21 and w['latein']=='quō': w['deutsch']='wohin?; dorthin (rel. Satzanschluss)'
    if lek==25 and w['latein'].split(',')[0] in ('nūbēs','cinis','avunculus','liber'): w['deutsch_herkunft']='ergänzt, steht nicht im Buch (S.144 nur lateinische Form in Klammern)'
    if o!=w: log.append((lek,o,dict(w)))
for fn,key,nk in (('Adeamus 1 Lerndaten v2.json','lektionen','nummer'),('Adeamus 1 Lektionsdaten.json','lektionen','lektion')):
    j=json.load(open(src+fn,encoding='utf-8')); log.clear()
    for l in j[key]:
        for w in l['wortschatz']: fix(w,l[nk])
    j['korrekturen_9_12_fable']=[{'lektion':a,'alt':b,'neu':c} for a,b,c in log]
    json.dump(j,open(dst+fn.replace('v2','v3'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(fn,len(log))
for a,b,c in log: print(a,'|',b['latein'],'|',b['deutsch'],'\n   ->',c['latein'],'|',c['deutsch'],c.get('deutsch_herkunft',''))
