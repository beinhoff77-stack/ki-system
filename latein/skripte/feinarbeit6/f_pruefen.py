# Feinarbeit 6, Schritt E: Prüfungen am neu gebauten Bestand (Fassung 4)  (python3 -I)
import json,os,subprocess,collections,hashlib
B='/home/claude/latein'; BE=B+'/bestand'; A=BE+'/alt_v3'
J=lambda p:json.load(open(p,encoding='utf-8'))
R=[]
def ok(n,c,d=''): R.append((n,bool(c),str(d))); print('OK ' if c else 'FEHLER',n,d)
W=J(BE+'/woerter.json'); W3=J(A+'/woerter.json'); L=J(BE+'/lernziele.json'); U=J(BE+'/uebungen.json'); E=J(BE+'/einfuehrungen.json')
ok('Wörter 1753',len(W)==1753,len(W))
steps=[z for z in L if z['typ']=='schritt']; kann=[z for z in L if z['typ']=='kann']; ziel=[z for z in L if z['typ'] not in('schritt','kann')]
ok('Schritte 205',len(steps)==205,len(steps)); ok('Kann 496',len(kann)==496,len(kann)); ok('Wortschatz-Ziele 67',len(ziel)==67,len(ziel))
ok('Übungen 886',len(U)==886,len(U)); ok('Einführungen 201',sum(1 for x in E if x['typ']=='einfuehrung')==201); ok('Einstiege 68',sum(1 for x in E if x['typ']=='einstieg')==68)
for n,(a,b) in {'woerter':(W3,W),'lernziele':(J(A+'/lernziele.json'),L),'uebungen':(J(A+'/uebungen.json'),U),'einfuehrungen':(J(A+'/einfuehrungen.json'),E)}.items():
    ia={x['id'] for x in a}; ib={x['id'] for x in b}
    ok(f'Kennungen {n}: 0 verschwunden, 0 neu',ia==ib and len(a)==len(b),f'{len(ia-ib)}/{len(ib-ia)}')
for n in ('uebungen','einfuehrungen'):
    ok(f'{n}.json byte-gleich zu alt_v3',open(f'{BE}/{n}.json','rb').read()==open(f'{A}/{n}.json','rb').read())
ok('lektionen.json inhaltsgleich zu alt_v3',J(BE+'/lektionen.json')==J(A+'/lektionen.json'))
# Feld-Diff gegen Protokoll
D=J('/home/claude/skripte/feinarbeit6/diff_v3_v4.json')['details']
got_w={(k,p) for k,t,p,x,y in D['woerter.json']['felder']}
got_l={(k,p) for k,t,p,x,y in D['lernziele.json']['felder']}
exp_w={('W-B3-L55-13','.buch_latein'),('W-B3-L55-13','.stichwort'),('W-B3-L59-18','.buch_latein'),('W-B3-L59-18','.stichwort'),('W-B3-L68-19','.buch_latein'),('W-B3-L68-19','.formangaben')}
for i in ('W-B3-L52-18','W-B3-L52-19','W-B3-L54-13','W-B3-L57-26','W-B3-L58-15','W-B3-L58-16','W-B3-L58-27','W-B3-L58-28','W-B3-L66-21'): exp_w|={(i,'.buch_deutsch'),(i,'.bemerkung_bestand')}
exp_w|={('W-B3-L66-22','.bemerkung_bestand')}
exp_l={('G-B3-L60-G2F','.buchbeispiele[0].lat'),('G-B3-L64-G1F','.formen[0].zeilen[2][1]')}
ok('Feld-Diff woerter.json = Protokoll (genau)',got_w==exp_w,f'{len(got_w)} Felder; fehlt {sorted(exp_w-got_w)} überzählig {sorted(got_w-exp_w)}')
ok('Feld-Diff lernziele.json = Protokoll (genau)',got_l==exp_l,f'{len(got_l)} Felder; fehlt {sorted(exp_l-got_l)} überzählig {sorted(got_l-exp_l)}')
ok('Diff uebungen/einfuehrungen/lektionen leer',not D['uebungen.json']['felder'] and not D['einfuehrungen.json']['felder'] and not D['lektionen.json']['felder'])
d3={w['id']:w for w in W3}
ok('buch_zusatz und buch_deutsch_block aller 1753 unverändert',all(w.get('buch_zusatz')==d3[w['id']].get('buch_zusatz') and w.get('buch_deutsch_block')==d3[w['id']].get('buch_deutsch_block') for w in W))
ok('Buchwortlaut (buch_latein/buch_deutsch) nur an den 12 protokollierten Einträgen verändert',sorted(w['id'] for w in W if w['buch_latein']!=d3[w['id']]['buch_latein'] or w['buch_deutsch']!=d3[w['id']]['buch_deutsch'])==sorted(['W-B3-L55-13','W-B3-L59-18','W-B3-L68-19','W-B3-L52-18','W-B3-L52-19','W-B3-L54-13','W-B3-L57-26','W-B3-L58-15','W-B3-L58-16','W-B3-L58-27','W-B3-L58-28','W-B3-L66-21']))
# Quelle -> Bestand
v1=J(B+'/band3/wortschatz/band3_wortschatz_v1.json')
wid={w['id']:w for w in W}
ok('Quelle band3_wortschatz_v1.json: 3 neue Latein-Werte im Bestand',all(wid[i]['buch_latein']==v for i,v in (('W-B3-L55-13','fīdūcia, -ae f'),('W-B3-L59-18','īgnōminia, -ae f'),('W-B3-L68-19','cōnsentīre, cōnsēntiō, cōnsēnsī, cōnsēnsum'))))
g=J(B+'/band3/grammatik/band3_grammatik_L60-68_A.json')
ok('Grammatikquelle L60/L64 = Bestand (quādam, fi-t)','quādam religiōne' in json.dumps(g,ensure_ascii=False) and 'quōdam religiōne' not in json.dumps(g,ensure_ascii=False))
# lemma_id beide Richtungen
Lm=J(BE+'/lemmata.json'); wi=wid
f1=[];f2=[]
ids=set()
for l in Lm['lemmata']:
    lid=l['lemma_id']; ids.add(lid)
    for a in l['auftreten']:
        if wi.get(a['wort_id'],{}).get('lemma_id')!=lid: f1.append((a['wort_id'],lid))
        if wi[a['wort_id']]['buch_latein']!=a['buch_latein'] or wi[a['wort_id']]['buch_deutsch']!=a['buch_deutsch']: f2.append(a['wort_id'])
ok('lemmata -> woerter: jede wort_id trägt passende lemma_id',not f1,f1[:3])
ok('woerter -> lemmata: jede lemma_id existiert und jedes lernwort/kasten_stammform ist in auftreten',all(w['lemma_id'] in ids for w in W if 'lemma_id' in w) and {a['wort_id'] for l in Lm['lemmata'] for a in l['auftreten']}=={w['id'] for w in W if 'lemma_id' in w})
ok('Kopien in lemmata.json (auftreten buch_latein/buch_deutsch) = woerter.json',not f2,f2[:3])
ok('lemmata.nicht_lemmatisiert buch_deutsch/buch_latein = woerter.json',all(wi[x['wort_id']]['buch_deutsch']==x['buch_deutsch'] and wi[x['wort_id']]['buch_latein']==x['buch_latein'] for x in Lm['nicht_lemmatisiert']))
ok('lemmata stammformen_voll.angabe der 3 geänderten Lemmata = neuer buch_latein',all(next(l for l in Lm['lemmata'] if l['lemma_id']==i)['stammformen_voll']['angabe']==wi[w]['buch_latein'] for i,w in (('L-fiducia','W-B3-L55-13'),('L-ignominia','W-B3-L59-18'),('L-consentire','W-B3-L68-19'))))
ok('grundform von L-fiducia/L-ignominia im Bestand',[l['grundform'] for l in Lm['lemmata'] if l['lemma_id'] in ('L-fiducia','L-ignominia')]==['fīdūcia','īgnōminia'])
ok('lernwort/kasten_stammform ohne lemma_id: 0',not [w['id'] for w in W if w['art'] in('lernwort','kasten_stammform') and 'lemma_id' not in w])
ok('Wendungen: 293 mit kernwort_lemma_ids',sum(1 for w in W if 'kernwort_lemma_ids' in w)==293)
ok('gehoert_zu/weitere verweisen auf vorhandene IDs',all((not w.get('gehoert_zu') or w['gehoert_zu'] in wi) and all(x in wi for x in w.get('gehoert_zu_weitere',[])) for w in W))
# Zählungen leere Bedeutung
ok('Band-3-Wendungen mit leerem buch_deutsch: nur W-B3-L66-22',[w['id'] for w in W if w['band']==3 and w['art']=='wendung' and not w['buch_deutsch']]==['W-B3-L66-22'],[w['id'] for w in W if w['band']==3 and w['art']=='wendung' and not w['buch_deutsch']])
# fuer_gpt
for b in '123':
    ok(f'fuer_gpt Band {b} Formentabellen-Prüfdatei = Konsens',open(f'{B}/band{b}/formen/band{b}_formen_buch_konsens.json','rb').read()==open(f'{B}/fuer_gpt/band{b}_formentabellen_pruefdatei.json','rb').read())
import importlib.util
sp=importlib.util.spec_from_file_location('cf','/home/claude/skripte/feinarbeit6/c_fuer_gpt.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
ok('fuer_gpt Band 3 Wortschatz-Prüfdatei = aus band3_wortschatz_v1.json erzeugt',open(B+'/fuer_gpt/band3_wortschatz_v1_pruefdatei.txt',encoding='utf-8').read()==m.gen(J(B+'/band3/wortschatz/band3_wortschatz_v1.json')))
ok('fuer_gpt Band 3 Grammatik L60-68 = Quelle',open(B+'/fuer_gpt/band3_grammatik_L60-68_A.json','rb').read()==open(B+'/band3/grammatik/band3_grammatik_L60-68_A.json','rb').read())
# md5 aller Dateien
vor={}
for line in open('/home/claude/tmp_f6/md5_vorher.txt',encoding='utf-8'):
    h,p=line.rstrip('\n').split('  ',1); vor[p]=h
nach={}
for r,_,fs in os.walk(B):
    for f in fs:
        p=os.path.join(r,f); nach[os.path.relpath(p,'/home/claude')]=hashlib.md5(open(p,'rb').read()).hexdigest()
geaendert=sorted(p for p in vor if p in nach and vor[p]!=nach[p]); neu=sorted(p for p in nach if p not in vor); weg=sorted(p for p in vor if p not in nach)
GESCH=['lemmata.json (nur protokollierte Einzelkorrekturen)','lesetexte.json','niveau_je_lektion.csv','niveau_je_lektion.md','vorgriffe_pruefung.md','lesetexte_bericht.md','uebung_ziel_zuordnung.json','stichwort_gruppen.json']
import glob
gp=[f'latein/bestand/{x}' for x in ('lesetexte.json','niveau_je_lektion.csv','niveau_je_lektion.md','vorgriffe_pruefung.md','lesetexte_bericht.md','uebung_ziel_zuordnung.json','stichwort_gruppen.json')]+[os.path.relpath(p,'/home/claude') for p in glob.glob(BE+'/uebung_ziel_*')]
ok('md5 der geschützten Dateien vorher = nachher (ohne lemmata.json)',all(vor.get(p)==nach.get(p) for p in gp),f'{len(set(gp))} Dateien geprüft')
ok('lemmata.json geändert (protokollierte Einzelkorrekturen)','latein/bestand/lemmata.json' in geaendert)
exp_ae={'latein/band3/wortschatz/band3_wortschatz_v1.json','latein/band3/grammatik/band3_grammatik_L60-68_A.json','latein/bestand/lemmata.json','latein/bestand/woerter.json','latein/bestand/lernziele.json','latein/bestand/BERICHT.md','latein/bestand/streitfaelle_runde6_offen.md','latein/fuer_gpt/band3_wortschatz_v1_pruefdatei.txt','latein/fuer_gpt/band3_grammatik_L60-68_A.json'}
ok('geänderte Dateien in latein/ = erwarteter Satz (9)',set(geaendert)==exp_ae,f'überzählig {sorted(set(geaendert)-exp_ae)} fehlt {sorted(exp_ae-set(geaendert))}')
ok('keine Datei entfernt',not weg,weg)
ok('streitfaelle_runde6_band2b-Datei des anderen Helfers nicht von mir angefasst',not any('streitfaelle_runde6b_band2' in p for p in geaendert) )
print('\nneu angelegt:',*neu,sep='\n  '); print('geändert:',*geaendert,sep='\n  ')
json.dump(dict(ergebnisse=R,geaendert=geaendert,neu=neu,md5_nachher={p:nach[p] for p in geaendert}),open('/home/claude/skripte/feinarbeit6/f_ergebnis.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('Fehler:',sum(1 for r in R if not r[1]))
