# Zusatzregel ChatGPT (1718) fuer zusammengesetzte Verben, nur S3 wird geprueft.
import json,unicodedata,re
P='/home/claude/latein/'
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s) if unicodedata.category(c)!='Mn').lower()
w=json.load(open(P+'plan/wichtigkeit_woerter.json'))['lemmata']
lem={l['lemma_id']:l for l in json.load(open(P+'bestand/lemmata.json'))['lemmata']}
# Praefixe mit Lautvarianten (Bedeutung in Klammern; Quelle: Lehrbuchkenntnis, eigene Tabelle)
PRAE=[('circum','circum','herum'),('praeter','praeter','vorbei'),('prae','prae','vor'),('trans','trans','hinueber'),('inter','inter','dazwischen'),
 ('sub','sub','unter/von unten'),('suc','sub','unter (c-Assimilation)'),('sup','sub','unter (p-Assimilation)'),('sus','sub','unter (s-Assimilation)'),
 ('ab','ab','weg'),('abs','ab','weg'),('au','ab','weg (au-Variante)'),('a','ab','weg (a-Variante)'),
 ('ad','ad','hin/heran'),('ac','ad','hin (c-Assimilation)'),('af','ad','hin'),('ag','ad','hin'),('al','ad','hin'),('ap','ad','hin'),('as','ad','hin'),('at','ad','hin'),
 ('con','con','zusammen/(verstaerkend)'),('com','con','zusammen'),('cor','con','zusammen'),('col','con','zusammen'),('co','con','zusammen'),
 ('de','de','herab/weg'),('dis','dis','auseinander'),('dif','dis','auseinander'),('di','dis','auseinander'),
 ('ex','ex','heraus/hinaus'),('ec','ex','heraus'),('ef','ex','heraus'),('e','ex','heraus (e-Variante)'),
 ('in','in','hinein/auf'),('im','in','hinein'),('il','in','hinein'),('ir','in','hinein'),
 ('ob','ob','entgegen'),('oc','ob','entgegen'),('op','ob','entgegen'),('of','ob','entgegen'),
 ('per','per','durch/ganz'),('pro','pro','hervor/vor'),('re','re','zurueck/wieder'),('red','re','zurueck'),('se','se','weg/getrennt')]
# regelmaessige Stammvokalwechsel (Kompositum -> einfaches Verb): Rueckfuehrung
RUECK=[('ficere','facere'),('cipere','capere'),('spicere','specere'),('icere','iacere'),('tinere','tenere'),('tinēre','tenere'),
 ('stituere','statuere'),('quirere','quaerere'),('quaerere','quaerere'),('cludere','claudere'),('tingere','tangere'),('ripere','rapere'),
 ('petere','petere'),('gredi','gradi'),('sentire','sentire'),('spicere','specere'),('pellere','pellere'),('ducere','ducere'),
 ('rumpere','rumpere'),('ferre','ferre'),('currere','currere'),('scribere','scribere'),('sequi','sequi'),('loqui','loqui'),('dere','dare'),
 ('stare','stare'),('sistere','sistere'),('mittere','mittere'),('ponere','ponere'),('vertere','vertere'),('plere','plere'),('movere','movere'),
 ('cedere','cedere'),('ire','ire'),('regere','regere'),('rigere','regere'),('struere','struere'),('tribuere','tribuere'),('stinguere','stinguere'),
 ('terrere','terrere'),('suadere','suadere'),('manere','manere'),('vincere','vincere'),('iungere','iungere'),('vocare','vocare'),
 ('curare','curare'),('visere','visere'),('spicere','specere'),('tueri','tueri')]
STAMM_REG={'ficere':'a→i (Ablaut in offener Silbe)','cipere':'a→i (Ablaut)','spicere':'e→i (Ablaut)','icere':'ia→i (iacere→-icere)','tinere':'e→i (Ablaut)',
 'stituere':'a→i (Ablaut)','quirere':'ae→i (Ablaut)','cludere':'au→u (Ablaut)','tingere':'a→i (Ablaut)','ripere':'a→i (Ablaut)','gredi':'a→e','dere':'a→e (Ablaut dare→-dere wie tradere, reddere, addere im Buch)'}
def cands(l):
    g=norm(l['grundform']); out=[]
    for pre,pn,pm in sorted(PRAE,key=lambda x:-len(x[0])):
        if g.startswith(pre) and len(g)>len(pre)+3:
            rest=g[len(pre):]
            if pre=='a' and not rest.startswith(('v','ver','b')): pass
            out.append((pre,pn,pm,rest))
    return out
verbs={norm(x['grundform']):x for x in w if x['wortart'].startswith('verb')}
def basis(rest):
    # direkter Treffer oder Ablaut-Rueckfuehrung
    for k,r in RUECK:
        if rest.endswith(k):
            cand=rest[:-len(k)]+r
            if cand in verbs: return cand,k
    if rest in verbs: return rest,''
    return None,None
def zerlegen(l):
    res=[]
    for pre,pn,pm,rest in cands(l):
        b,k=basis(rest)
        if b: res.append(dict(praefix=pre,praefix_norm=pn,praefix_bed=pm,grundverb=verbs[b]['lemma_id'],grundverb_form=verbs[b]['grundform'],grundverb_stufe=verbs[b]['stufe'],grundverb_band=verbs[b]['band'],stammwechsel=STAMM_REG.get(k,'' if rest==b else 'unklar')))
    return res
if False:
    for l in w:
        if l['stufe']==3 and l['wortart'].startswith('verb'):
            z=zerlegen(l)
            print(l['lemma_id'],l['grundform'],'->',[(x['praefix'],x['grundverb_form'],x['grundverb_stufe'],x['stammwechsel']) for x in z])

# ---------------------------------------------------------------------------
# Teil 2: Regelanwendung. Handurteil je Kandidat (eigene Lektuere der Buchbedeutungen):
# (praefix_bedeutung 'ja'/'zweifel'/'nein', semantik 'ja'/'zweifel'/'nein', Grundverb-ID oder None, Notiz)
M={
'L-convincere':('zweifel','nein','L-vincere','con- hier verstaerkend; ueberfuehren nicht aus besiegen+zusammen erschliessbar'),
'L-recreare':('ja','zweifel','L-creare','re+creare = wieder erschaffen; Buchsinn erholen verschoben'),
'L-decedere':('ja','ja','L-cedere','de- weg + gehen = (weg-)gehen'),
'L-abdere':('zweifel','nein','L-dare','abdere gehoert nicht erschliessbar zu dare (verstecken); Ablaut e/a nur formal'),
'L-deponere':('ja','ja','L-ponere','de- herab/weg + setzen = ablegen, niederlegen'),
'L-instare':('zweifel','nein','L-stare','in+stare = darauf stehen; bevorstehen/bedraengen verschoben'),
'L-demittere':('ja','ja','L-mittere','de- herab + schicken = hinabschicken'),
'L-inire':('ja','ja','L-ire','in- hinein + gehen = hineingehen'),
'L-praeterire':('ja','ja','L-ire','praeter- (Praeposition praeter gelernt) vorbei + gehen'),
'L-restituere':('ja','ja','L-statuere','re- wieder + statuere (aufstellen) = wiederherstellen; Ablaut a/i wie in constituere/instituere'),
'L-perterrere':('zweifel','zweifel','L-terrere','per- hier verstaerkend (heftig), nicht durch/hindurch'),
'L-perturbare':('zweifel','zweifel','L-turbare','per- hier verstaerkend'),
'L-impellere':('ja','ja','L-pellere','in- an/hinein + treiben = antreiben'),
'L-expellere':('ja','ja','L-pellere','ex- hinaus + treiben = vertreiben (verbannen = zusaetzliche Bedeutung, Beispiel ChatGPT)'),
'L-repellere':('ja','ja','L-pellere','re- zurueck + stossen = zurueckstossen'),
'L-commovere':('zweifel','zweifel','L-movere','con- verstaerkend; Hauptbedeutung bewegen = Grundverb, Zusatzbedeutung beunruhigen'),
'L-abducere':('ja','ja','L-ducere','ab- weg + fuehren = wegfuehren'),
'L-remanere':('ja','ja','L-manere','re- zurueck + bleiben = zurueckbleiben'),
'L-conicere':('zweifel','zweifel',None,'Grundverb iacere (werfen) nicht gelernt: Lernwort iacere = liegen (iacere); Fehlfreund'),
'L-praemittere':('ja','ja','L-mittere','prae- vor + schicken = vorausschicken'),
'L-reducere':('ja','ja','L-ducere','re- zurueck + fuehren = zurueckfuehren (Beispiel ChatGPT)'),
'L-subicere':('ja','ja',None,'Grundverb iacere (werfen) nicht gelernt: nur iacere = liegen -> Bedingung 1 nicht erfuellt'),
'L-appetere':('ja','ja','L-petere','ad- hin (Lautvariante ap-) + streben'),
'L-incedere':('ja','ja','L-cedere','in- hinein + gehen = einherschreiten; eintreten'),
'L-restare':('ja','zweifel','L-stare','re- zurueck + stehen = zurueckbleiben ~ uebrig bleiben; widerstehen verschoben'),
'L-circumdare':('ja','ja','L-dare','circum- herum (Praeposition circum gelernt) + geben/legen'),
'L-dedere':('ja','ja','L-dare','de- weg + geben = ausliefern; Ablaut dare/-dere wie tradere/reddere/addere'),
'L-obicere':('ja','zweifel',None,'Grundverb iacere (werfen) nicht gelernt'),
'L-avertere':('ja','ja','L-vertere','a- = ab weg + wenden = abwenden'),
'L-perferre':('ja','zweifel','L-ferre','per- durch + tragen = hindurch/ans Ziel tragen; ertragen verschoben'),
'L-inducere':('ja','ja','L-ducere','in- hinein + fuehren'),
'L-conscribere':('zweifel','zweifel','L-scribere','con- zusammen; verfassen/anwerben verschoben'),
'L-convocare':('ja','ja','L-vocare','con- zusammen + rufen'),
'L-eicere':('ja','ja',None,'Grundverb iacere (werfen) nicht gelernt (nur iacere = liegen): Bedingung 1 nicht erfuellt'),
'L-adiungere':('ja','ja','L-iungere','ad- hin + verbinden = anbinden, anfuegen'),
'L-efferre':('ja','ja','L-ferre','ex- hinaus + tragen = hinaustragen'),
'L-excedere':('ja','ja','L-cedere','ex- hinaus + gehen'),
'L-attingere':('ja','ja','L-tangere','ad- hin + beruehren; Ablaut a/i wie in contingere'),
'L-deterrere':('ja','ja','L-terrere','de- weg + schrecken = abschrecken'),
'L-intueri':('ja','ja','L-tueri','in- + tueri; aber Grundverb tueri ist selbst Stufe 3'),
'L-expugnare':('zweifel','zweifel','L-pugnare','ex- hier vollstaendig; erobern verschoben'),
'L-conquirere':('zweifel','zweifel','L-quaerere','con- zusammen/verstaerkend; Buchsinn suchen = Grundverb'),
'L-succurrere':('zweifel','nein','L-currere','sub+currere = darunter laufen; zu Hilfe eilen verschoben'),
'L-evertere':('ja','zweifel','L-vertere','e- heraus + wenden; umstuerzen/zerstoeren verschoben'),
'L-erigere':('ja','nein','L-regere','e+regere: aufrichten nicht aus lenken/leiten erschliessbar'),
'L-requirere':('ja','zweifel','L-quaerere','re- zurueck/wieder + suchen/fragen = nachfragen; Buchsinn nahe am Grundverb'),
'L-praeferre':('ja','ja','L-ferre','prae- vor + tragen'),
'L-disponere':('ja','ja','L-ponere','dis- auseinander + setzen = verteilen, ordnen'),
'L-obtinere':('zweifel','zweifel','L-tenere','ob- ohne erkennbaren Beitrag; innehaben ~ festhalten'),
'L-insequi':('ja','ja','L-sequi','in- darauf/hinein + folgen'),
'L-inscribere':('ja','ja','L-scribere','in- hinein/auf + schreiben'),
'L-admirari':('zweifel','zweifel','L-mirari','ad- ohne erkennbaren Beitrag; Buchsinn identisch mit mirari'),
'L-alloqui':('ja','ja','L-loqui','ad- hin + sprechen = ansprechen'),
'L-producere':('ja','ja','L-ducere','pro- hervor + fuehren'),
'L-consentire':('ja','ja','L-sentire','con- zusammen + fuehlen = uebereinstimmen'),
'L-obire':('ja','ja','L-ire','ob- entgegen + gehen = entgegengehen'),
'L-convalescere':('zweifel','zweifel','L-valere','con- verstaerkend + valere + -scere (Inchoativ); gesund werden nahe'),
'L-constat':('zweifel','nein','L-stare','con+stare: es steht fest (unpersoenliche Wendung) nicht erschliessbar'),
'L-porrigere':('zweifel','zweifel','L-regere','por- (= pro) im Buch nicht als Praefix gelernt; ausstrecken ~ vorwaerts richten'),
'L-ignoscere':('nein','nein','L-noscere','in- verneinend + noscere ergibt nicht verzeihen'),
'L-disputare':('zweifel','nein','L-putare','dis+putare: diskutieren nicht aus auseinander+meinen erschliessbar'),
'L-coercere':('ja','zweifel','L-arcere','Grundverb arcere ist selbst Stufe 3'),
}
KEIN_GRUNDVERB=['L-comprehendere','L-reprehendere','L-exstinguere','L-prospicere','L-despicere','L-perspicere','L-circumspicere','L-exstruere','L-complere']
def anwenden():
    ausgabe=[]
    wid={l['lemma_id']:l for l in w}
    for l in w:
        if l['stufe']!=3 or not l['wortart'].startswith('verb'): continue
        i=l['lemma_id']; e={'lemma_id':i,'grundform':l['grundform'],'band':l['band']}
        if i in KEIN_GRUNDVERB:
            e.update(kompositum='ja (Grundverb nicht im Lernwortschatz)',bed1=False,bed2='-',bed3='-',bed4='-',entscheidung='bleibt S3',zweifel=True,
                     notiz='Grundverb (specere/struere/stinguere/prehendere/plere) ist kein Lemma: Bedingung 1 nicht erfuellt; Einzelfallpruefung moeglich')
        elif i in M:
            pb,sem,gv,note=M[i]
            e['kompositum']='ja'; e['notiz']=note
            if gv is None or gv not in wid:
                e.update(grundverb=None,bed1=False,bed2=pb,bed3='-',bed4=sem,entscheidung='bleibt S3',zweifel=True)
            else:
                g=wid[gv]; b1=g['stufe'] in (1,2) and g['band']<=3
                # Bedingung 3: Stammwechsel erklaerbar (Ablaut/Assimilation); abdere/ignoscere/erigere/porrigere unklar
                z=[x for x in zerlegen(l) if x['grundverb']==gv]
                st=z[0]['stammwechsel'] if z else ''
                b3='ja' if st in ('',) or 'Ablaut' in st else 'zweifel'
                if i in ('L-abdere','L-ignoscere','L-erigere','L-porrigere','L-coercere','L-constat'): b3='zweifel'
                e.update(grundverb=gv,grundverb_form=g['grundform'],grundverb_stufe=g['stufe'],bed1=b1,bed2=pb,bed3=b3,bed4=sem,stammwechsel=st)
                if b1 and pb=='ja' and b3=='ja' and sem=='ja': e.update(entscheidung='S3 -> S2',zweifel=False)
                else:
                    zw=b1 and ('zweifel' in (pb,b3,sem)) and 'nein' not in (pb,b3,sem)
                    e.update(entscheidung='bleibt S3',zweifel=zw or (not b1 and gv=='L-tueri'))
        else:
            continue
        e['mehrfach_im_buch']=len(lem[i]['auftreten'])>1 or bool(lem[i].get('wendungen'))
        ausgabe.append(e)
    return ausgabe
if __name__=='__main__':
    res=anwenden()
    json.dump(res,open(P+'plan/_komposita_zwischen.json','w'),ensure_ascii=False,indent=1)
    import collections
    print(len(res),collections.Counter(r['entscheidung'] for r in res),sum(r['zweifel'] for r in res))
    for r in res:
        if r['entscheidung']=='S3 -> S2': print(r['lemma_id'])
