import sys, json, re, collections; sys.path.insert(0,'/home/claude/skripte/analyse_verwechslung')
from lib import *
import klassen
L=klassen.L; S=stufen(); idx={x['lemma_id']:x for x in L}
PERS=['1. Sg.','2. Sg.','3. Sg.','1. Pl.','2. Pl.','3. Pl.']
def lemmalek(x): return x['erste_einfuehrung']['lektion']
def bed(x): return '; '.join(b['deutsch'] for b in x['bedeutungen_gesamt']).replace('\n',' ')
EXCL={'L-deus','L-domus','L-vis','L-bos','L-dare','L-circumdare','L-iter','L-os','L-senex','L-sol'}

def kgen(x,g,parts,a):
    if re.search(r'\(Pl\.\)|Pl\.$',a) or x['lemma_id'] in EXCL: return None
    t=parts[1].split()[0] if len(parts)>1 else ''
    if re.match(r'^[^\s\-]+is$',t): return t
    if t=='-is': return g if g.endswith('s') else g+'is'
    if t in ('-ōris','-ōnis'): return g[:-2]+t[1:]
    if not t and g.endswith('or'): return g[:-2]+'ōris'
    return None
forms=[]   # dict(form, lemma_id, lesart, art, ab)
def F(form,lid,lesart,ab,art):
    if not form or ' ' in form or '/' in form: return
    forms.append({'form':form,'form_roh':strip(form),'lemma_id':lid,'lesart':lesart,'ab_lektion':ab,'form_art':art})
CASES=['Nom. Sg.','Gen. Sg.','Dat. Sg.','Akk. Sg.','Abl. Sg.','Nom. Pl.','Gen. Pl.','Dat. Pl.','Akk. Pl.','Abl. Pl.']
def caselek_ao(lab): return {'Nom.':1,'Akk.':3,'Dat.':6,'Gen.':7,'Abl.':8}[lab.split()[0]]
def caselek_k(lab): return {'Nom.':5,'Akk.':5,'Dat.':6,'Gen.':7,'Abl.':8}[lab.split()[0]]
def pl_only(x):
    a=klassen.ang(x)
    return bool(re.search(r'\(Pl\.\)|\bPl\.$',a))
def endings(table,stem,lid,x,lekfun,art,pl,skip=()):
    for lab,e in zip(CASES,table):
        if e is None or lab in skip: continue
        if pl and 'Sg.' in lab: continue
        F(stem+e,lid,lab,max(lemmalek(x),lekfun(lab)),art)
A_F=['a','ae','ae','am','ā','ae','ārum','īs','ās','īs']
O_M=['us','ī','ō','um','ō','ī','ōrum','īs','ōs','īs']
O_N=['um','ī','ō','um','ō','a','ōrum','īs','a','īs']
U_M=['us','ūs','uī','um','ū','ūs','uum','ibus','ūs','ibus']
E_F=['ēs','eī','eī','em','ē','ēs','ērum','ēbus','ēs','ēbus']
for x in L:
    lid=x['lemma_id']
    if lid in EXCL: continue
    w=x['wortart']; k=klassen.klasse(x); g=x['grundform']; a=klassen.ang(x)
    parts=[p.strip() for p in re.sub(r'\(.*?\)','',a).replace(';',',').split(',')]
    if w=='substantiv' and k:
        pl=pl_only(x)
        if k=='a-Dekl.' and g.endswith('a'): endings(A_F,g[:-1],lid,x,caselek_ao,'Substantiv',pl)
        elif k=='o-Dekl. (m.)':
            if g.endswith('us'): endings(O_M,g[:-2],lid,x,caselek_ao,'Substantiv',pl)
            elif g.endswith('ī') and pl: endings(O_M,g[:-1],lid,x,caselek_ao,'Substantiv',pl)
            elif len(parts)>1 and parts[1]=='-ī': endings(O_M,g,lid,x,caselek_ao,'Substantiv',pl)
            elif len(parts)>1 and parts[1].endswith('ī') and not parts[1].startswith('-'): endings(O_M,parts[1][:-1],lid,x,caselek_ao,'Substantiv',pl)
        elif k=='o-Dekl. (n.)' and g.endswith('um'): endings(O_N,g[:-2],lid,x,caselek_ao,'Substantiv',pl)
        elif k=='o-Dekl. (n.)' and g.endswith('a') and pl: endings(O_N,g[:-1],lid,x,caselek_ao,'Substantiv',True)
        elif k=='u-Dekl.' and g.endswith('us'): endings(U_M,g[:-2],lid,x,lambda l:26,'Substantiv',pl)
        elif k=='e-Dekl.' and g.endswith('ēs'): endings(E_F,g[:-2],lid,x,lambda l:26,'Substantiv',pl)
        elif k.startswith('kons. Dekl.') and kgen(x,g,parts,a):
            gen=kgen(x,g,parts,a); st=gen[:-2]; neu='(n.)' in k
            gp='ium' if 'ium' in a else 'um'
            t=[g,'is','ī','em','e','ēs',gp,'ibus','ēs','ibus']
            if neu: t=[g,'is','ī',None,None,'a',gp,'ibus','a','ibus']
            for i,(lab,e) in enumerate(zip(CASES,t)):
                if e is None or (pl and 'Sg.' in lab): continue
                f=g if i==0 else (g if neu and lab=='Akk. Sg.' else st+e)
                F(f,lid,lab+(' (n.)' if neu else ''),max(lemmalek(x),caselek_k(lab) if not neu else max(caselek_k(lab),8)),'Substantiv')
            if neu and not pl: F(g,lid,'Akk. Sg. (n.)',max(lemmalek(x),8),'Substantiv')
    elif w=='adjektiv' and k=='a/o-Adj.' and x['lemma_id'] not in ('L-nullus','L-ullus','L-totus','L-solus','L-alius','L-alter','L-uter','L-sacer','L-ater'):
        if len(parts)>1 and parts[1]=='-a': st=g[:-2]
        elif len(parts)>1 and parts[1].endswith('a') and not parts[1].startswith('-'): st=parts[1][:-1]
        else: continue
        lk=lambda lab:max(11,caselek_ao(lab))
        for gen,tab,suf in (('m',O_M,''),('f',A_F,''),('n',O_N,'')):
            for lab,e in zip(CASES,tab):
                if x['grundform'].endswith('ī') and 'Sg.' in lab: continue
                F(st+e,lid,lab+' ('+gen+'.)',max(lemmalek(x),lk(lab)),'Adjektiv')
        if g.endswith('us'): F(st+'e',lid,'Vok. Sg. (m.)',max(lemmalek(x),11),'Adjektiv')
    elif w=='adjektiv' and k=='kons. Adj.' and x['lemma_id'] not in('L-superior','L-inferior','L-vetus','L-dives','L-pauper'):
        m=re.match(r'^(\w+is), (\w+e)',a.replace('\n',' '))
        st=None
        if m: st=m.group(1)[:-2]
        if st:
            lk=lambda lab:max(19,caselek_k(lab))
            for lab,e,en in zip(CASES,['is','is','ī','em',None,'ēs','ium','ibus','ēs',None],['e','is','ī','e',None,'ia','ium','ibus','ia',None]):
                if e is None: continue
                F(st+e,lid,lab+' (m./f.)',max(lemmalek(x),lk(lab)),'Adjektiv')
                F(st+(en if en!='is' else 'is'),lid,lab+' (n.)',max(lemmalek(x),lk(lab)),'Adjektiv') if lab not in('Nom. Sg.',) else F(st+'e',lid,lab+' (n.)',max(lemmalek(x),lk(lab)),'Adjektiv')
    elif w.startswith('verb') and k in ('a-Konj.','e-Konj.','i-Konj.','kons. Konj.','kons. Konj. (i)') and lid not in EXCL:
        if len(parts)<2: 
            # nur Infinitiv bekannt: Praesensstamm aus Infinitiv (nur a/e/i sicher)
            inf=parts[0]
            if k=='a-Konj.' and inf.endswith('āre'): st=inf[:-3]; p1=st+'ō'
            elif k=='e-Konj.' and inf.endswith('ēre'): st=inf[:-3]; p1=st+'eō'
            elif k=='i-Konj.' and inf.endswith('īre'): st=inf[:-3]; p1=st+'iō'
            else: continue
        else:
            p1=parts[1]
            if k=='a-Konj.' and p1.endswith('ō'): st=p1[:-1]
            elif k=='e-Konj.' and p1.endswith('eō'): st=p1[:-2]
            elif k=='i-Konj.' and p1.endswith('iō'): st=p1[:-2]
            elif k=='kons. Konj.' and p1.endswith('ō'): st=p1[:-1]
            elif k=='kons. Konj. (i)' and p1.endswith('iō'): st=p1[:-2]
            else: continue
        T={}
        if k=='a-Konj.':
            T['Präs. Akt.']=['ō','ās','at','āmus','ātis','ant']; T['Imperf. Akt.']=[ 'ābam','ābās','ābat','ābāmus','ābātis','ābant']
            T['Fut. I Akt.']=['ābō','ābis','ābit','ābimus','ābitis','ābunt']; T['Konj. Präs. Akt.']=['em','ēs','et','ēmus','ētis','ent']
            T['Konj. Imperf. Akt.']=['ārem','ārēs','āret','ārēmus','ārētis','ārent']
            T['Präs. Pass.']=['or','āris','ātur','āmur','āminī','antur']; T['Imperf. Pass.']=['ābar','ābāris','ābātur','ābāmur','ābāminī','ābantur']
            T['Fut. I Pass.']=['ābor','āberis','ābitur','ābimur','ābiminī','ābuntur']; T['Konj. Präs. Pass.']=['er','ēris','ētur','ēmur','ēminī','entur']
            T['Konj. Imperf. Pass.']=['ārer','ārēris','ārētur','ārēmur','ārēminī','ārentur']
            imp=['ā','āte']; inf_a,inf_p='āre','ārī'
        elif k=='e-Konj.':
            T['Präs. Akt.']=['eō','ēs','et','ēmus','ētis','ent']; T['Imperf. Akt.']=['ēbam','ēbās','ēbat','ēbāmus','ēbātis','ēbant']
            T['Fut. I Akt.']=['ēbō','ēbis','ēbit','ēbimus','ēbitis','ēbunt']; T['Konj. Präs. Akt.']=['eam','eās','eat','eāmus','eātis','eant']
            T['Konj. Imperf. Akt.']=['ērem','ērēs','ēret','ērēmus','ērētis','ērent']
            T['Präs. Pass.']=['eor','ēris','ētur','ēmur','ēminī','entur']; T['Imperf. Pass.']=['ēbar','ēbāris','ēbātur','ēbāmur','ēbāminī','ēbantur']
            T['Fut. I Pass.']=['ēbor','ēberis','ēbitur','ēbimur','ēbiminī','ēbuntur']; T['Konj. Präs. Pass.']=['ear','eāris','eātur','eāmur','eāminī','eantur']
            T['Konj. Imperf. Pass.']=['ērer','ērēris','ērētur','ērēmur','ērēminī','ērentur']
            imp=['ē','ēte']; inf_a,inf_p='ēre','ērī'
        elif k=='i-Konj.':
            T['Präs. Akt.']=['iō','īs','it','īmus','ītis','iunt']; T['Imperf. Akt.']=['iēbam','iēbās','iēbat','iēbāmus','iēbātis','iēbant']
            T['Fut. I Akt.']=['iam','iēs','iet','iēmus','iētis','ient']; T['Konj. Präs. Akt.']=['iam','iās','iat','iāmus','iātis','iant']
            T['Konj. Imperf. Akt.']=['īrem','īrēs','īret','īrēmus','īrētis','īrent']
            T['Präs. Pass.']=['ior','īris','ītur','īmur','īminī','iuntur']; T['Imperf. Pass.']=['iēbar','iēbāris','iēbātur','iēbāmur','iēbāminī','iēbantur']
            T['Fut. I Pass.']=['iar','iēris','iētur','iēmur','iēminī','ientur']; T['Konj. Präs. Pass.']=['iar','iāris','iātur','iāmur','iāminī','iantur']
            T['Konj. Imperf. Pass.']=['īrer','īrēris','īrētur','īrēmur','īrēminī','īrentur']
            imp=['ī','īte']; inf_a,inf_p='īre','īrī'
        elif k=='kons. Konj.':
            T['Präs. Akt.']=['ō','is','it','imus','itis','unt']; T['Imperf. Akt.']=['ēbam','ēbās','ēbat','ēbāmus','ēbātis','ēbant']
            T['Fut. I Akt.']=['am','ēs','et','ēmus','ētis','ent']; T['Konj. Präs. Akt.']=['am','ās','at','āmus','ātis','ant']
            T['Konj. Imperf. Akt.']=['erem','erēs','eret','erēmus','erētis','erent']
            T['Präs. Pass.']=['or','eris','itur','imur','iminī','untur']; T['Imperf. Pass.']=['ēbar','ēbāris','ēbātur','ēbāmur','ēbāminī','ēbantur']
            T['Fut. I Pass.']=['ar','ēris','ētur','ēmur','ēminī','entur']; T['Konj. Präs. Pass.']=['ar','āris','ātur','āmur','āminī','antur']
            T['Konj. Imperf. Pass.']=['erer','erēris','erētur','erēmur','erēminī','erentur']
            imp=['e','ite']; inf_a,inf_p='ere','ī'
        else:
            T['Präs. Akt.']=['iō','is','it','imus','itis','iunt']; T['Imperf. Akt.']=['iēbam','iēbās','iēbat','iēbāmus','iēbātis','iēbant']
            T['Fut. I Akt.']=['iam','iēs','iet','iēmus','iētis','ient']; T['Konj. Präs. Akt.']=['iam','iās','iat','iāmus','iātis','iant']
            T['Konj. Imperf. Akt.']=['erem','erēs','eret','erēmus','erētis','erent']
            T['Präs. Pass.']=['ior','eris','itur','imur','iminī','iuntur']; T['Imperf. Pass.']=['iēbar','iēbāris','iēbātur','iēbāmur','iēbāminī','iēbantur']
            T['Fut. I Pass.']=['iar','iēris','iētur','iēmur','iēminī','ientur']; T['Konj. Präs. Pass.']=['iar','iāris','iātur','iāmur','iāminī','iantur']
            T['Konj. Imperf. Pass.']=['erer','erēris','erētur','erēmur','erēminī','erentur']
            imp=['e','ite']; inf_a,inf_p='ere','ī'
        TL={'Präs. Akt.':None,'Imperf. Akt.':16,'Fut. I Akt.':23,'Konj. Präs. Akt.':45,'Konj. Imperf. Akt.':36,'Präs. Pass.':27,'Imperf. Pass.':27,'Fut. I Pass.':27,'Konj. Präs. Pass.':45,'Konj. Imperf. Pass.':36}
        def praes_lek(i):
            if k in('kons. Konj.','kons. Konj. (i)'): return 4
            if i in(2,5): return 1 if k in('a-Konj.','e-Konj.') else 2
            return 3
        for tn,es in T.items():
            for i,e in enumerate(es):
                ab=praes_lek(i) if tn=='Präs. Akt.' else TL[tn]
                F(st+e,lid,f'{tn} {PERS[i]}',max(lemmalek(x),ab),'Verb')
        F(st+imp[0],lid,'Imp. Sg.',max(lemmalek(x),2 if k not in('kons. Konj.','kons. Konj. (i)') else 4),'Verb'); F(st+imp[1],lid,'Imp. Pl.',max(lemmalek(x),2 if k not in('kons. Konj.','kons. Konj. (i)') else 4),'Verb')
        F(st+inf_a,lid,'Inf. Präs. Akt.',max(lemmalek(x),1 if k in('a-Konj.','e-Konj.') else (2 if k=='i-Konj.' else 4)),'Verb')
        F(st+inf_p,lid,'Inf. Präs. Pass.',max(lemmalek(x),27),'Verb')
        # Perfektstamm
        sa=(x['stammformen_voll'].get('stufen_ab') or {})
        if len(parts)>2 and parts[2].endswith('ī') and parts[2] not in('–',) and sa.get('perfekt'):
            ps=parts[2][:-1]; pl_=sa['perfekt']['lektion']
            PT={'Perf. Akt.':(['ī','istī','it','imus','istis','ērunt'],13),'Plqupf. Akt.':(['eram','erās','erat','erāmus','erātis','erant'],22),
                'Fut. II Akt.':(['erō','eris','erit','erimus','eritis','erint'],24),'Konj. Perf. Akt.':(['erim','erīs','erit','erīmus','erītis','erint'],45),
                'Konj. Plqupf. Akt.':(['issem','issēs','isset','issēmus','issētis','issent'],36)}
            for tn,(es,tl) in PT.items():
                for i,e in enumerate(es): F(ps+e,lid,f'{tn} {PERS[i]}',max(lemmalek(x),tl,pl_),'Verb')
            F(ps+'isse',lid,'Inf. Perf. Akt.',max(lemmalek(x),18,pl_),'Verb')
        if len(parts)>3 and parts[3].endswith('um') and sa.get('ppp'):
            ps=parts[3][:-2]; pl_=sa['ppp']['lektion']
            for gen,tab in (('m',O_M),('f',A_F),('n',O_N)):
                for lab,e in zip(CASES,tab): F(ps+e,lid,f'PPP {lab} ({gen}.)',max(lemmalek(x),30,pl_),'Verb (PPP)')
# --- Unveraenderliche Woerter (Adverb, Praeposition, Konjunktion, Subjunktion, Partikel) ---
for x in L:
    if x['wortart'] in('adverb','praeposition','konjunktion','subjunktion','partikel','adverb/praeposition','pronomen','interjektion','numerale'):
        k=klassen.klasse(x)
        for v in re.split(r'[/]',x['grundform']):
            v=v.strip()
            if ' ' in v or ',' in v or not v: continue
            F(v.strip('-'),x['lemma_id'],'unveränderlich ('+x['wortart']+')',lemmalek(x),'Wort')
json.dump(forms,open('/home/claude/skripte/analyse_verwechslung/c_formen_roh.json','w'),ensure_ascii=False)
print(len(forms))
