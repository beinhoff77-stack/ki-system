# -*- coding: utf-8 -*-
"""Teil A: Lernlast (Merkeinheiten) je Lemma. Schreibt out_a.json"""
import sys; sys.path.insert(0,'/home/claude/skripte/analyse_aufwand')
from common import *
from stamm import *
L=load_lemmata(); ST=load_stufen(); tabs=load_tables()

ART=re.compile(r'^(der|die|das|ein|eine|einen|dem|den|des)\s+')
def syn_groups(deutsch):
    out=[]
    for part in re.split(r';|\n',deutsch or ''):
        p=re.sub(r'\([^)]*\)','',part).lower()
        p=re.sub(r'perf\.\s*auch:','',p)
        syns=set()
        if '...' in p or '…' in p: p=p.replace(',',' ').replace('/','_')
        for s in re.split(r',|/',p):
            s=s.strip(' .?!…'); s=ART.sub('',s).strip()
            if s: syns.add(s)
        if syns: out.append(syns)
    return out
BED_OVR={'L-esse':2,'L-ego':1,'L-ferre':3}   # Formeintraege (est/sunt, ich/mich) sind keine Hauptbedeutungen
def bedeutungen(l):
    """Rueckgabe: Liste Hauptbedeutungs-Gruppen [(synonymmenge, erste_lektion)], nach Zusammenlegen ueberschneidender Gruppen"""
    gl=[]
    for b in l['bedeutungen_gesamt']:
        lek=b['erste_nennung']['lektion']
        for g in syn_groups(b['deutsch']):
            gl.append([set(g),lek])
    merged=[]
    for g,lek in gl:
        hit=[m for m in merged if m[0]&g]
        if not hit: merged.append([set(g),lek])
        else:
            m=hit[0]; m[0]|=g; m[1]=min(m[1],lek)
            for h in hit[1:]:
                m[0]|=h[0]; m[1]=min(m[1],h[1]); merged.remove(h)
    merged.sort(key=lambda m:m[1])
    n=len(merged)
    if l['lemma_id'] in BED_OVR:
        k=BED_OVR[l['lemma_id']]; merged=merged[:k]
    return merged
RKT=[('Akk','Akk.'),('Abl','Abl.'),('Dat','Dat.'),('Gen','Gen.'),('Inf','Inf.'),('Konj','Konj.'),('Ind','Ind.'),('Komp','Komparativ'),('ā/ab','ā/ab')]
def rektion_types(l):
    """Rektionstypen aus Klammerangaben 'm. ...' aller Auftreten + Angabe; Rueckgabe {typ: erste_lektion}"""
    res={}
    texts=[(a['buch_latein'],a['lektion']) for a in l['auftreten']]+[(l['stammformen_voll']['angabe'],l['erste_einfuehrung']['lektion'])]
    for t,lek in texts:
        for par in re.findall(r'\(([^)]*)\)',clean(t)):
            if not (re.search(r'\bm\. ',par) or 'ā/ab' in par or par.strip().startswith('in m.')): continue
            for key,pat in RKT:
                if pat in par:
                    res[key]=min(res.get(key,99),lek)
    # "m. Gen./Akk." usw. in anderen Schreibungen
    return res
def analyse_noun(l):
    a=clean(l['stammformen_voll']['angabe']); seg=a.split(';')[0].strip()
    pl=bool(re.search(r'\(Pl\.\)|\bPl\.$',seg)) or bool(re.search(r'\bf Pl\.$',seg))
    seg2=re.sub(r'\s*\(?Pl\.\)?\s*$','',seg)
    seg2=re.sub(r'\([^)]*\)','',seg2).strip()
    m=re.search(r'\s(m/f|m|f|n)\s*(?:\S*)$',seg2)
    genus=m.group(1) if m else (l['genus'] or [''])[0]
    before=seg2[:m.start()] if m else seg2
    parts=[p.strip() for p in before.split(',')]
    nom=parts[0]; gen=parts[1] if len(parts)>1 else None
    if l['lemma_id']=='L-vis': gen='–'
    info={'nom':nom,'gen':gen,'genus':genus,'pl':pl,'extra':a.split(';')[1:] }
    nn=nm(nom)
    # Deklinationsklasse
    if gen is None:
        if nn.endswith('or'): kl='3'
        elif nn.endswith(('a',)) and not pl: kl='a'
        elif nn.endswith(('us','um')): kl='o'
        elif pl and nn.endswith('i'): kl='o'
        else: kl='?'
    else:
        g=nm(gen)
        if g in ('-',): kl='?'
        elif g.endswith(('ae','arum')): kl='a'
        elif g.endswith(('orum',)) or (g.endswith('i') and not g.endswith('ei') and (nn.endswith(('us','um','er','ir','ur')) or g=='-i')): kl='o'
        elif g.endswith('us') : kl='u'
        elif g.endswith('ei'): kl='e'
        else: kl='3'
    info['klasse']=kl
    # Genus ableitbar? (Spec: -a f, -us m, -um n der a/o-Deklination; ergaenzt: Plural -ae f, -i m)
    ab=False
    if kl in ('a','o'):
        if (nn.endswith('a') and genus=='f' and not pl) or (nn.endswith('us') and genus=='m') or (nn.endswith('um') and genus=='n'): ab=True
        if pl and ((nn.endswith('ae') and genus=='f') or (nn.endswith('i') and genus=='m')): ab=True
    info['genus_ableitbar']=ab
    # Genitiv/Stamm abweichend
    gp=0; note=''
    if gen is None:
        gp=0; note='kein Genitiv im Buch (a/o-Dekl. bzw. -or -> -oris regelhaft)'
    elif nm(gen)=='-':
        gp=1; note='unregelmaessig (vis)'
    else:
        g=nm(gen)
        if g.startswith('-'): g=nn+g[1:] if kl not in ('a','o') else None
        if kl in ('a','o'):
            if gen.startswith('-') : gp=0
            else:
                gst=g[:-1] if g.endswith('i') else g
                gp=0 if gst==nn else 1       # puer,pueri 0 ; ager,agri 1
                if gp==1 and not nn.endswith(('er','ir','ur')): gp=0
        elif kl in ('u','e'): gp=1; note='Deklinationsklasse nur am Genitiv erkennbar'
        else:
            if g is None: gp=0
            else:
                if pl:
                    stem_n=re.sub(r'(es|ia|a|ae|i)$','',nn); stem_g=re.sub(r'(ium|um|orum|arum)$','',g)
                    gp=0 if stem_n==stem_g else 1
                else:
                    stem=g[:-2] if g.endswith('is') else g
                    gp=0 if (nn==stem or nn==g) else 1
    info['genitiv_pkt']=gp; info['genitiv_note']=note
    return info
def analyse_adj(l):
    a=clean(l['stammformen_voll']['angabe']); seg=a.split(';')[0]
    seg=re.sub(r'\([^)]*\)','',seg)
    parts=[p.strip() for p in seg.split(',')]
    gp=0; note=''
    nom=nm(parts[0]); 
    if len(parts)>=2 and parts[1].startswith('-a') or (len(parts)>=2 and nm(parts[1]).endswith('a') and len(parts)>=3 and nm(parts[2]).endswith('um')):
        f=nm(parts[1]).lstrip('-')
        if nom.endswith('er') and not nm(parts[1]).startswith('-'):
            fs=f[:-1] if f.endswith('a') else f
            if fs!=nom: gp=1; note='Stammaenderung (-er/-ra)'
    elif len(parts)>=3 and nm(parts[0]).endswith(('er','is')) and nm(parts[2]).endswith('e'):
        # 3 Endungen celer, celeris, celere / acer, acris, acre
        fs=nm(parts[1])[:-2]
        if fs!=nom: gp=1; note='Stammaenderung (acer, acris)'
    a_nopar=re.sub(r'\([^)]*\)','',a)
    m=re.search(r'Gen\.\s*([^\s,;]+)',a_nopar)
    if m:
        g=nm(m.group(1))
        if g.endswith('ium'): g=g[:-3]+'is'
        stem=g[:-2] if g.endswith('is') else (g[:-3] if g.endswith('ius') else g)
        if 'ius' in g or g.endswith('ius'): gp=1; note='Gen. -ius / Dat. -i (Pronominaladjektiv)'
        elif stem!=nom and not (nom.startswith(stem) and len(nom)-len(stem)<=1 and nom!=stem and False): 
            gp=1 if re.sub(r'(ens|ex|x|s)$','',nom)!=re.sub(r'(ent|ec|ic|c)$','',stem) or True else 0
            if stem==nom: gp=0
            note='Genitivstamm abweichend'
        else: gp=0
        if stem==nom or (nom.endswith('es') and stem==nom[:-2]): gp=0; note=''
    return {'genitiv_pkt':gp,'genitiv_note':note}
IRR_STEIG={'L-facilis','L-difficilis','L-similis'}
PRON_EIGENE=True
NUM_SOND={'trēs','ambō','mīlle'}
def verb_info(l):
    d=parse_verb(l['stammformen_voll']['angabe'],l['wortart'])
    inf=d['inf']; t=best_table(tabs.get(nm(inf)))
    def tv(k):
        v=(t.get(k) or None) if t else None
        return v if v and re.search(r'[A-Za-zāēīōū]',v) else None
    praes=d['praes'] or tv('praesens')
    perf=d['perf'] or tv('perfekt')
    ppp=d['ppp'] or tv('ppp')
    quelle={'praes':'angabe' if d['praes'] else ('tabelle' if praes else None),
            'perf':'angabe' if d['perf'] else ('tabelle' if perf else None),
            'ppp':'angabe' if d['ppp'] else ('tabelle' if ppp else None)}
    k,fl=konj_of(inf,praes,l['wortart'])
    if nm(inf) in SEMIDEP or (perf and nm(perf).endswith(' sum') and 'dep' not in fl): fl.add('semidep')
    if nm(inf) in ('revertī','reverti'): fl.add('semidep')
    sa=perfart(inf,praes,perf)
    if 'dep' in fl and perf and nm(perf).endswith(' sum'): sa='Deponens-Partizip'
    if 'semidep' in fl and perf and nm(perf).endswith(' sum'): sa='Semideponens-Partizip'
    ba=buch_art(t['gruppe']) if t else None
    return dict(inf=inf,praes=praes,perf=perf,ppp=ppp,quelle=quelle,konj=k,flags=sorted(fl),perfart_skript=sa,perfart_buch=ba,
                buch_gruppe=(t['gruppe'] if t else None),ann=d['ann'],in_tabelle=bool(t))
CANON={'a':'v-Perfekt','i':'v-Perfekt','e':'u-Perfekt'}
def stammform_punkte(v):
    """Rueckgabe Liste Posten {form, punkte, grund}"""
    k=v['konj']; posten=[]
    if k in ('unpers','defekt'): return posten
    dep='dep' in v['flags'] or 'semidep' in v['flags']
    # Praesens-Form
    if k in ('kons_i',) or k.startswith('sonder'):
        posten.append({'form':'praes','punkte':1,'grund':f'1. Sg. {v["praes"]} nicht aus dem Infinitiv ableitbar'})
    # Perfekt
    if v['perf']:
        if k in ('a','e','i') and v['perfart_skript'] in ('Deponens-Partizip',):
            reg=(k=='a' and nm(v['perf']).split()[0].endswith('atus')) or (k=='e' and nm(v['perf']).split()[0].endswith('itus')) or (k=='i' and nm(v['perf']).split()[0].endswith('itus'))
            posten.append({'form':'perf','punkte':0 if reg else 1,'grund':'Partizip regelmaessig (-atus/-itus)' if reg else 'Partizip nicht regelmaessig'})
        elif k in ('a','e','i') and v['perfart_skript']==CANON[k]:
            posten.append({'form':'perf','punkte':0,'grund':f'{CANON[k]} der {k}-Konjugation (Muster)'})
        else:
            posten.append({'form':'perf','punkte':1,'grund':f'{v["perfart_skript"]}, nicht aus dem Muster ableitbar ({k})'})
    elif k in ('a','e','i') and not dep:
        posten.append({'form':'perf','punkte':0,'grund':'im Buch nicht angegeben; Muster angenommen','angenommen':True})
    # PPP
    if v['ppp']:
        reg=k in ('a','e','i') and nm(v['ppp']).endswith('atum' if k=='a' else 'itum')
        posten.append({'form':'ppp','punkte':0 if reg else 1,'grund':'regelmaessig (-atum/-itum)' if reg else 'nicht aus dem Muster ableitbar'})
    elif k in ('a','e','i') and not dep and not v['perf']:
        posten.append({'form':'ppp','punkte':0,'grund':'im Buch nicht angegeben; Muster angenommen','angenommen':True})
    return posten
def run():
    res=[]
    for l in L:
        lid=l['lemma_id']; wa=l['wortart']; e1=l['erste_einfuehrung']['lektion']
        comp={'grundform':{'p':1,'lek':e1}}
        det={}
        bed=bedeutungen(l)
        comp['bedeutungen_weitere']={'p':max(0,len(bed)-1),'lek':[m[1] for m in bed[1:]] ,'gruppen':[sorted(m[0]) for m in bed]}
        gen_p=0;genpkt=0;bes=[]; stamm=[]; verb=None
        if wa=='substantiv':
            n=analyse_noun(l); det['nomen']=n
            gen_p=0 if n['genus_ableitbar'] else 1
            genpkt=n['genitiv_pkt']
            if n['pl']: bes.append('Pluralwort')
            if n['extra']: bes.append('Sonderformen im Eintrag ('+'; '.join(x.strip() for x in n['extra'])[:60]+')')
            if l['lemma_id']=='L-vis': bes.append('unregelmaessige Deklination')
        elif wa=='adjektiv':
            n=analyse_adj(l); det['adj']=n; genpkt=n['genitiv_pkt']
            a=clean(l['stammformen_voll']['angabe'])
            if 'Superlativ' in a or lid in IRR_STEIG: bes.append('unregelmaessige Steigerung (Superlativ -limus)')
            if re.search(r'\(Pl\.\)',a): bes.append('Pluralwort')
            if 'indekl' in a: bes.append('indeklinabel')
        elif wa.startswith('verb'):
            verb=verb_info(l); det['verb']=verb
            stamm=stammform_punkte(verb)
            if 'dep' in verb['flags']: bes.append('Deponens')
            if 'semidep' in verb['flags']: bes.append('Semideponens')
            if verb['konj']=='unpers': bes.append('unpersoenlich')
            if verb['konj']=='defekt': bes.append('defektiv')
            if verb['konj']=='sonder_perfektpraesens': bes.append('Perfektpraesens (Form Perfekt, Sinn Praesens)')
        elif wa=='pronomen':
            if lid not in ('L-nihil','L-nemo'): bes.append('eigene Deklination (Pronomen)')
            a=re.sub(r'\([^)]*\)','',clean(l['stammformen_voll']['angabe']))
            if re.search(r'Gen\.',a): genpkt=1
        elif wa=='numerale':
            if l['grundform'] in NUM_SOND: bes.append('Sonderdeklination (Zahlwort)')
            a=re.sub(r'\([^)]*\)','',clean(l['stammformen_voll']['angabe']))
            if re.search(r'Gen\.',a): genpkt=1
        a_all=clean(l['stammformen_voll']['angabe'])+' '+' '.join(clean(x['buch_latein']) for x in l['auftreten'])
        if 'nachgestellt' in a_all: bes.append('Stellung (nachgestellt)')
        if 'indekl' in a_all and 'indeklinabel' not in bes: bes.append('indeklinabel')
        if wa=='mehrwortausdruck': pass
        rk=rektion_types(l)
        if wa=='praeposition' and not rk: rk={'Kasus (Praeposition, im Buch nicht ausgewiesen)':e1}
        if wa=='adverb/praeposition' and not rk: rk={}
        comp['genus']={'p':gen_p,'lek':e1}
        comp['genitiv_stamm']={'p':genpkt,'lek':e1}
        comp['stammformen']={'p':sum(x['punkte'] for x in stamm),'posten':stamm,
                              'lek':{'praes':e1,'perf':(l['stammformen_voll']['stufen_ab'] or {}).get('perfekt',{}) and l['stammformen_voll']['stufen_ab']['perfekt']['lektion'] if l['stammformen_voll'].get('stufen_ab') and l['stammformen_voll']['stufen_ab'].get('perfekt') else e1,
                                     'ppp':l['stammformen_voll']['stufen_ab']['ppp']['lektion'] if l['stammformen_voll'].get('stufen_ab') and l['stammformen_voll']['stufen_ab'].get('ppp') else e1}}
        comp['rektion']={'p':len(rk),'typen':rk}
        comp['besonderheiten']={'p':len(bes),'liste':bes}
        total=sum(comp[k]['p'] for k in comp)
        # Lastverteilung nach Lektion (Zeitpunkt, an dem der Posten im Buch erstmals vorkommt)
        vt=collections.Counter()
        vt[e1]+=1+comp['genus']['p']+comp['genitiv_stamm']['p']+comp['besonderheiten']['p']
        for lek in comp['bedeutungen_weitere']['lek']: vt[lek]+=1
        for x in stamm:
            if x['form']=='praes': vt[e1]+=x['punkte']
            else: vt[comp['stammformen']['lek'][x['form']]]+=x['punkte']
        for typ,lek in rk.items(): vt[lek]+=1
        assert sum(vt.values())==total,(lid,vt,total)
        s=ST[lid]
        res.append({'lemma_id':lid,'grundform':l['grundform'],'wortart':wa,'band':l['erste_einfuehrung']['band'],'lektion':e1,
                    'stufe_v2':s['stufe_v2'],'stufe_v2_mit_komposita':s['stufe_v2_mit_komposita'],'strittig':s['strittig'],
                    'merkeinheiten':total,
                    'aufschluesselung':{'grundform':1,'bedeutungen_weitere':comp['bedeutungen_weitere']['p'],'genus':comp['genus']['p'],
                         'genitiv_stamm':comp['genitiv_stamm']['p'],'stammformen':comp['stammformen']['p'],'rektion':comp['rektion']['p'],'besonderheiten':comp['besonderheiten']['p']},
                    'details':{'bedeutungsgruppen':comp['bedeutungen_weitere']['gruppen'],'stammform_posten':stamm,'rektion_typen':list(rk),'besonderheiten':bes,
                               'nomen':det.get('nomen'),'adj':det.get('adj'),'verb':verb},
                    'last_nach_lektion':{str(k):v for k,v in sorted(vt.items())},
                    'wendungen_anzahl':len(l.get('wendungen') or [])})
    return res
if __name__=='__main__':
    r=run(); sj(r,OUT+'out_a.json')
    c=collections.Counter(x['merkeinheiten'] for x in r); print(sorted(c.items()))
    print(sum(x['merkeinheiten'] for x in r))
