# Erzeugt skripte/bestand_v3/korrekturen_abgeleitet.json (Korrekturtabelle für abgeleitete Felder, wird von bestand_v3/bauen.py angewandt)
import json,re,collections
B='/home/claude/latein'
def J(p): return json.load(open(p,encoding='utf-8'))
W={w['id']:w for w in J(B+'/bestand/alt_v2/woerter.json')}   # Fassung 2 (Ausgangsstand)
L=J(B+'/bestand/lemmata.json')
LM={l['lemma_id']:l for l in L['lemmata']}
def key(wid):
    m=re.match(r'W-B(\d)-L(\d+)-(\d+)',wid); return tuple(int(x) for x in m.groups())
def zielwort(lemma_id,wendung_id):
    """wort_id des Kernwort-Lernworts: jüngstes Auftreten (lernwort/kasten_stammform) nicht nach der Wendung, sonst frühestes"""
    occ=[a['wort_id'] for a in LM[lemma_id]['auftreten'] if a['art'] in ('lernwort','kasten_stammform')]
    occ=sorted(occ,key=key)
    vor=[o for o in occ if key(o)<key(wendung_id)]
    return (vor[-1] if vor else occ[0]), bool(vor)
# ---- 1. gehoert_zu
GZ=[]
# Eigene Beurteilung der 10 'unklar' (Hauptkernwort zuerst; Rest = gehoert_zu_weitere), Sicherheit
UNKLAR={
 'W-B1-L22-18':(['L-modus','L-nullus'],'hoch','nūllō modō: beide Wörter sind Lernwörter (modus L12, nūllus L19); Substantiv als Hauptkernwort'),
 'W-B1-L22-21':(['L-tempus','L-e-ex','L-is'],'hoch','ex eō tempore: Inhaltswort tempus als Hauptkernwort; ē/ex und is (eō) als weitere'),
 'W-B2-L27-11':(['L-res','L-publicus'],'hoch','rēs pūblica: feste Verbindung; rēs Hauptkernwort (Substantiv), pūblicus (Lernwort derselben Lektion, L27-02) weiteres'),
 'W-B2-L29-25':(['L-negare','L-auxilium'],'zweifelhaft','Beispielsatz Amīcus mihi auxilium negat.: enthält negāre (hier „verweigern“, B1 nur „leugnen; sagen, dass nicht“) und auxilium; zu welchem Lernwort der Satz im Buch gehört, ist aus den Daten nicht zu erkennen (steht unter ubī (Subj.), das im Satz nicht vorkommt) -> gehoert_zu bleibt leer (Zweifel), Wörter des Satzes in kernwort_lemma_ids'),
 'W-B2-L34-32':(['L-homo','L-plebs'],'hoch','homō dē plēbe: beide Nomen Lernwörter; homō Hauptkernwort'),
 'W-B2-L36-29':(['L-dies','L-nox'],'hoch','diēs noctēsque: zwei gleichrangige Substantive; in Reihenfolge der Wendung'),
 'W-B2-L36-30':(['L-mons','L-sub'],'hoch','sub monte: Substantiv mōns Hauptkernwort, Präposition sub weiteres'),
 'W-B2-L49-26':(['L-terra','L-mare'],'hoch','terrā marīque: zwei gleichrangige Substantive; in Reihenfolge der Wendung'),
 'W-B2-L50-18':(['L-templum','L-summus'],'hoch','in summō templō: Substantiv templum Hauptkernwort, summus weiteres'),
 'W-B3-L57-29':(['L-vel','L-etiam'],'hoch','vel etiam: zwei Adverbien/Partikeln, gleichrangig; in Reihenfolge der Wendung'),
}
for x in L['nicht_lemmatisiert']:
    if x['art']!='wendung': continue
    wid=x['wort_id']; alt=W[wid]['gehoert_zu']
    if x['zuordnung']=='fachlich_zugeordnet':
        ids=x['kernwort_lemma_ids']; herk='lemmata.json fachlich_zugeordnet, einzeln gegengelesen'; sich='hoch'; beg=x['zuordnung_hinweis']
        if 'mittel' in x['zuordnung_hinweis']: sich='mittel'
    elif x['zuordnung']=='unklar':
        ids,sich,beg=UNKLAR[wid]; herk='lemmata.json unklar, eigene Beurteilung (Feinarbeit 5)'
    else: continue
    ziele=[zielwort(i,wid)[0] for i in ids]
    if sich=='zweifelhaft': ziele=['']+[]
    # Wendung steht im Bestand nie vor ihrem Kernwort? (zielwort nimmt sonst frühestes Auftreten)
    spaet=[i for i in ids if not zielwort(i,wid)[1]]
    e=dict(wort_id=wid,buch_latein=x['buch_latein'],gehoert_zu_alt=alt,gehoert_zu_neu=ziele[0],gehoert_zu_weitere=ziele[1:] if sich!='zweifelhaft' else [],kernwort_lemma_ids=ids,
           herkunft=herk,sicherheit=sich,begruendung=beg,kernwort_erst_nach_wendung=spaet)
    if e['gehoert_zu_neu']==alt and not e['gehoert_zu_weitere']: e['hinweis']='unverändert (Kernwort = bisheriges gehoert_zu)'
    GZ.append(e)
# ---- 2. stichwort
ST=[
 ('W-B2-L37-32','dext(e)r','dext(e)ra, dext(e)rum','Stichwort bei „(“ im Wort abgeschnitten (dext); Wortform steht so im Buch'),
 ('W-B2-L37-33','dext(e)ra','-ae f','Stichwort bei „(“ im Wort abgeschnitten (dext)'),
 ('W-B3-L57-25','sōl oriēns','(-is) (-entis) m','Stichwort bei „(-is)“ abgeschnitten (sōl); zweites Wort oriēns gehört zum Stichwort'),
 ('W-B3-L57-26','sōl occidēns','(-is) (-entis) m','Stichwort bei „(-is)“ abgeschnitten (sōl); zweites Wort occidēns gehört zum Stichwort'),
 ('W-B3-L63-08','exter(us)','-era, -erum','Stichwort bei „(“ im Wort abgeschnitten (exter); Wortform exter(us) steht so im Buch'),
 ('W-B1-L17-06','in memoriā tenēre','','Zeile beginnt mit Klammer, Stichwort war leer; Klammer-Zeichen entfernt, Wortlaut sonst gleich (Wendung)'),
 ('W-B2-L43-10','līberōs ēdere','','Zeile beginnt mit Klammer, Stichwort war leer; Klammer-Zeichen entfernt (Wendung)'),
 ('W-B2-L43-11','verba ēdere','','Zeile beginnt mit Klammer, Stichwort war leer; Klammer-Zeichen entfernt (Wendung)'),
 ('W-B2-L47-06','id/hoc restat','ut ...','Zeile beginnt mit Klammer, Stichwort war leer; Wortlaut bis zum Komma ohne Klammer-Zeichen, Rest in formangaben'),
 ('W-B2-L47-12','utrum ... an','','Zeile beginnt mit Klammer, Stichwort war leer; Korrelativpaar utrum ... an (utrum im Buch eingeklammert)'),
 ('W-B2-L47-15','utrum ... an','(indirekte Frage)','Zeile beginnt mit Klammer, Stichwort war leer; Korrelativpaar utrum ... an, Zusatz in formangaben'),
]
STK=[]
for wid,neu,fa,grund in ST:
    w=W[wid]; STK.append(dict(wort_id=wid,buch_latein=w['buch_latein'],stichwort_alt=w['stichwort'],stichwort_neu=neu,formangaben_alt=w['formangaben'],formangaben_neu=fa,begruendung=grund))
ST_LEER_BEWUSST=[dict(wort_id='W-B3-L66-22',buch_latein=W['W-B3-L66-22']['buch_latein'],begruendung='Grammatikhinweis „(im Relativsatz im Konj.)“ ohne lateinisches Wort; Stichwort bleibt leer')]
# ---- 3. wortart_grob
def grob(wa): return 'verb' if wa.startswith('verb') else ('substantiv' if wa=='substantiv' else 'sonst')
WA=[]; WA_BEWUSST=[]
for l in L['lemmata']:
    for a in l['auftreten']:
        w=W[a['wort_id']]; n=grob(l['wortart'])
        if w['wortart_grob']!=n:
            if a['wort_id']=='W-B2-L46-09':
                WA_BEWUSST.append(dict(wort_id=a['wort_id'],buch_latein=w['buch_latein'],wortart_grob=w['wortart_grob'],lemma_wortart=l['wortart'],begruendung='rēs gestae, rērum gestārum f (Pl.) ist ein Substantiv (Genus f angegeben, Pluralwort, feste Verbindung); „mehrwortausdruck“ ist eine Strukturangabe des Lemma-Helfers, keine Wortart; im groben Schema (verb/substantiv/sonst) bleibt substantiv'))
                continue
            WA.append(dict(wort_id=a['wort_id'],buch_latein=w['buch_latein'],lemma_id=l['lemma_id'],lemma_wortart=l['wortart'],wortart_grob_alt=w['wortart_grob'],wortart_grob_neu=n,
              begruendung='mechanische Regel (Komma/Endung -re/-ri) erkennt das Verb nicht' if n=='verb' else 'Regel hat das Wort fälschlich als Verb gelesen (Endung -rī/-lle)'))
json.dump(dict(beschreibung='Korrekturtabelle für abgeleitete Felder von woerter.json (Feinarbeit 5, 10.12.2026). Wird von skripte/bestand_v3/bauen.py nach dem Aufbau angewandt; der Bau prüft, dass der alte Wert zutrifft. buch_latein, buch_deutsch und alle Buchabschriften werden nicht verändert. gehoert_zu_neu/weitere sind wort_ids der Kernwort-Lernwörter (jüngstes Auftreten nicht nach der Wendung); gehoert_zu_alt bleibt im neuen Feld gehoert_zu_positionell.',
   gehoert_zu=GZ,stichwort=STK,stichwort_leer_bewusst=ST_LEER_BEWUSST,wortart_grob=WA,wortart_grob_bewusst_unveraendert=WA_BEWUSST),
   open('/home/claude/skripte/bestand_v3/korrekturen_abgeleitet.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('gehoert_zu',len(GZ),'davon geändert',sum(1 for e in GZ if 'hinweis' not in e),'mit weiteren',sum(1 for e in GZ if e['gehoert_zu_weitere']),'| stichwort',len(STK),'| wortart_grob',len(WA),'bewusst',len(WA_BEWUSST))
print('Kernwort erst nach Wendung:',[(e['wort_id'],e['kernwort_erst_nach_wendung']) for e in GZ if e['kernwort_erst_nach_wendung']])
print(collections.Counter((e['herkunft'][:12],e['sicherheit']) for e in GZ))
for e in GZ:
    if 'hinweis' in e: print('unverändert:',e['wort_id'],e['buch_latein'])
