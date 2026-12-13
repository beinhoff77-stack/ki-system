import json,os,hashlib,glob
B='/home/claude/latein/bestand'; A=B+'/alt_v2'
J=lambda p:json.load(open(p,encoding='utf-8'))
R=[]
def ok(n,c,d=''): R.append((n,bool(c),d)); print('OK ' if c else 'FEHLER',n,d)
W=J(B+'/woerter.json'); W0=J(A+'/woerter.json')
L=J(B+'/lernziele.json'); U=J(B+'/uebungen.json'); E=J(B+'/einfuehrungen.json')
ok('Wörter 1753',len(W)==1753,len(W))
steps=[z for z in L if z['typ']=='schritt']; kann=[z for z in L if z['typ']=='kann']; ziel=[z for z in L if z['typ'] not in('schritt','kann')]
ok('Schritte 205',len(steps)==205,len(steps)); ok('Kann 496',len(kann)==496,len(kann)); ok('Wortschatz-Ziele 67',len(ziel)==67,len(ziel))
ok('Übungen 886',len(U)==886); ok('Einführungen 201',sum(1 for x in E if x['typ']=='einfuehrung')==201); ok('Einstiege 68',sum(1 for x in E if x['typ']=='einstieg')==68)
for n,(a,b) in {'woerter':(W0,W),'lernziele':(J(A+'/lernziele.json'),L),'uebungen':(J(A+'/uebungen.json'),U),'einfuehrungen':(J(A+'/einfuehrungen.json'),E)}.items():
    ia={x['id'] for x in a}; ib={x['id'] for x in b}
    ok(f'Kennungen {n}: 0 verschwunden, 0 neu',ia==ib,f'{len(ia-ib)}/{len(ib-ia)}')
for n in ('lernziele','uebungen','einfuehrungen'):
    ok(f'{n}.json byte-gleich zu alt_v2',open(f'{B}/{n}.json','rb').read()==open(f'{A}/{n}.json','rb').read())
d0={w['id']:w for w in W0}
bad=[(w['id'],k) for w in W for k in ('buch_latein','buch_deutsch','buch_zusatz','buch_deutsch_block') if w.get(k)!=d0[w['id']].get(k)]
ok('Buchwortlaut aller 1753 byte-gleich zu Fassung 2',not bad,bad[:3])
# Feld-Diff gegen Korrekturtabelle
K=J('/home/claude/skripte/bestand_v3/korrekturen_abgeleitet.json')
erlaubt={'gehoert_zu','gehoert_zu_positionell','gehoert_zu_weitere','gehoert_zu_sicherheit','stichwort','formangaben','wortart_grob','lemma_id','kernwort_lemma_ids','entspricht_lemma_id'}
fremd=[(w['id'],k) for w in W for k in set(w)|set(d0[w['id']]) if k not in erlaubt and w.get(k)!=d0[w['id']].get(k)]
ok('keine Änderung außerhalb der Fassung-3-Felder',not fremd,fremd[:3])
# lemmata
Lm=J(B+'/lemmata.json'); wi={w['id']:w for w in W}
f1=[];f2=[]
for l in Lm['lemmata']:
    lid=l.get('lemma_id') or l.get('id')
    for a in l['auftreten']:
        wid=a if isinstance(a,str) else a.get('wort_id')
        if wi.get(wid,{}).get('lemma_id')!=lid: f1.append((wid,lid))
ok('jede wort_id aus lemmata trägt passende lemma_id',not f1,f1[:3]); 
ids={l.get('lemma_id') or l.get('id') for l in Lm['lemmata']}
ok('jede lemma_id existiert in lemmata.json',all(w['lemma_id'] in ids for w in W if 'lemma_id' in w))
ok('lernwort/kasten_stammform ohne lemma_id: 0',not [w['id'] for w in W if w['art'] in('lernwort','kasten_stammform') and 'lemma_id' not in w],sum(1 for w in W if w['art'] in('lernwort','kasten_stammform') and 'lemma_id' not in w))
ok('kernwort_lemma_ids existieren',all(i in ids for w in W for i in w.get('kernwort_lemma_ids',[])))
ok('Wendungen: 293 mit kernwort_lemma_ids',sum(1 for w in W if 'kernwort_lemma_ids' in w)==293)
ok('gehoert_zu/weitere verweisen auf vorhandene IDs',all((not w.get('gehoert_zu') or w['gehoert_zu'] in wi) and all(x in wi for x in w.get('gehoert_zu_weitere',[])) for w in W))
# fuer_gpt = Konsens
for b in '123':
    k=f'/home/claude/latein/band{b}/formen/band{b}_formen_buch_konsens.json'
    ok(f'fuer_gpt Band {b} Formentabellen-Prüfdatei = Konsens',open(k,'rb').read()==open(f'/home/claude/latein/fuer_gpt/band{b}_formentabellen_pruefdatei.json','rb').read())
for f in ('uebung_ziel_zuordnung.json','uebung_ziel_zuordnung_bericht.md','uebung_ziel_nachbesserung_protokoll.md'): print('nicht von mir angefasst (keine .vor_feinarbeit5):',f,not os.path.exists(B+'/'+f+'.vor_feinarbeit5'))
json.dump(R,open('/home/claude/skripte/feinarbeit5/c_ergebnis.json','w'),ensure_ascii=False,indent=1)
print('Fehler:',sum(1 for r in R if not r[1]))
