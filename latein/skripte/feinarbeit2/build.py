import json,re,unicodedata,sys,collections
sys.path.insert(0,'/home/claude/skripte/feinarbeit2')
import regeln as R
BASE='/home/claude/skripte/feinarbeit2/'
W=json.load(open(BASE+'eingang/woerter.json'))
G=json.load(open(BASE+'eingang/stichwort_gruppen.json'))
D={x['id']:x for x in W}
ORDER={x['id']:i for i,x in enumerate(W)}
def strip(s):
    s=unicodedata.normalize('NFD',s)
    return ''.join(c for c in s if unicodedata.category(c)!='Mn').lower()
def flat(s): return re.sub(r'\s+',' ',s.replace('\n',' ')).strip()
def defkey(x):
    xid=x['id'][2:]
    if xid in R.ASSIGN: return R.ASSIGN[xid]
    s=x['stichwort'].replace('(e)','e')
    s=re.sub(r'\([^)]*\)','',s); s=strip(s)
    s=re.sub(r'\badv\.?(?=\s|$)','',s); s=re.sub(r'[?!.…,]','',s).strip()
    s=re.sub(r'\s*/\s*','-',s); s=re.sub(r'\s+','-',s).strip('-')
    if s.startswith('inquam'): s='inquam'
    return {'quaeso-quaesumus':'quaeso','satis-sat':'satis'}.get(s,s)
LW=[x for x in W if x['art'] in('lernwort','kasten_stammform')]
lem=collections.OrderedDict()
for x in LW:
    k=defkey(x)
    lem.setdefault(k,{'key':k,'entries':[]})['entries'].append(x)
# ---------- Wortart ----------
def tokens_of(bl):
    s=flat(bl); s=re.sub(r'\([^)]*\)','',s)
    s=s.split(';')[0]
    t=[a.strip() for a in s.split(',') if a.strip()]
    return [a for a in t if not a.startswith('aber')]
DEP=re.compile(r'(ī|rī)$')
def is_verb_entry(x):
    if x['wortart_grob']=='verb': return True
    bl=flat(x['buch_latein']); st=x['stichwort']
    if re.search(r'(āre|ēre|ere|īre|ārī|ērī|ī|rī|esse|sse)$',st) and re.search(r',\s*-?\w*(ō|or|eō|iō|m|ī)\b',bl) and ',' in bl: return True
    if re.search(r'(āre|ēre|īre|ārī|ērī)$',st) and ',' not in bl: return True
    return False
ADJ_P=[r', -?a, -?um',r', -?[^,\s]*a, -?[^,\s]*um',r', -?is, -?e\b',r', -?\w*is, -?\w*e\b',r'^\S+is, \S+e$',r'Gen\.',r'ior, \w+ius',r', -e\b',r', -?ae, -?a\b',r', \w+e$']
def is_adj_entry(x):
    bl=flat(x['buch_latein'])
    return any(re.search(p,bl) for p in ADJ_P)
SPECIAL={'prope':'adverb/praeposition','quam':'partikel'}
def wortart(l):
    k=l['key']; E=l['entries']
    if k in SPECIAL: return SPECIAL[k]
    if k in R.MEHRWORT: return 'mehrwortausdruck'
    if k in R.INTERJ: return 'interjektion'
    if k in R.VERB_SONST: return 'verb (unpersoenlich)'
    if k in R.VERB_DEF: return 'verb (defektiv)'
    if k in R.PRON: return 'pronomen'
    if k in R.NUMER: return 'numerale'
    if k in R.PRAEP: return 'praeposition'
    if k in R.KONJ: return 'konjunktion'
    if k in R.SUBJ: return 'subjunktion'
    if k in R.PARTIKEL: return 'partikel'
    if k in R.ADJ_EXTRA: return 'adjektiv'
    if any(x['wortart_grob']=='substantiv' for x in E): return 'substantiv'
    if any(is_verb_entry(x) for x in E): return 'verb'
    if k in R.ADV: return 'adverb'
    if any(is_adj_entry(x) for x in E): return 'adjektiv'
    return None

# ---------- Bedeutungen / Formen ----------
def split_top(s,seps=';,'):
    out=[];cur='';d=0
    for ch in s:
        if ch=='(':d+=1
        if ch==')':d=max(0,d-1)
        if ch in seps and d==0:
            out.append(cur);cur=''
        else: cur+=ch
    out.append(cur)
    return [a.strip() for a in out if a.strip()]
def atom_norm(a):
    a=re.sub(r'\([^)]*\)','',a)
    a=re.sub(r'[^\w/ ]',' ',a.lower())
    return re.sub(r'\s+',' ',a).strip()
def atoms(txt):
    return [a for a in split_top(flat(txt)) ]
def anorm(txt): return {atom_norm(a) for a in atoms(txt)} - {''}
def cosm(txt): return re.sub(r'[^\w]+',' ',flat(txt).lower()).strip()

def forms(x):
    """Stammformen-Stufe aus buch_latein (nur Verben)"""
    t=tokens_of(x['buch_latein'])
    lev=0;perf=ppp=None
    if len(t)>=2: lev=1
    if len(t)>=3: lev=2; perf=t[2]
    if len(t)>=4:
        ppp=t[3]
        lev=3 if ppp not in('–','-','—') else 2
        if lev==2: ppp=None
    return {'tokens':t,'lev':lev,'perf':perf,'ppp':ppp}

def stk(x): return re.sub(r'[^\w ]','',strip(x['stichwort'])).strip()
def parens(x): return set(re.findall(r'\(([^)]*)\)',flat(x['buch_latein'])))

def ref(x): return {'band':x['band'],'lektion':x['lektion'],'wort_id':x['id']}

def build_lemma(l):
    E=l['entries']; k=l['key']; wa=l['wortart']
    isverb=wa=='verb'
    aufs=[];maxlev=0;prev_union=set();prev_txt=None;prev_x=None;seen_par=set();seen_form=set()
    bed=collections.OrderedDict()
    diffs=[]
    firstform={}   # Stufe -> entry
    for i,x in enumerate(E):
        flags=[];extra={}
        f=forms(x) if isverb else None
        cur_atoms=anorm(x['buch_deutsch'])
        if i==0:
            flags=['erstes_auftreten']
        else:
            # Formen
            if isverb:
                if f['lev']>=2 and maxlev<2: flags.append('stammform_perfekt_neu')
                if f['lev']>=3 and maxlev<3: flags.append('stammform_ppp_neu')
                if f['lev']>=1 and maxlev<1: flags.append('formangabe_neu')
            else:
                fa=flat(x['formangaben'])
                if fa and cosm(fa) not in seen_form: flags.append('formangabe_neu')
            newpar=parens(x)-seen_par
            if newpar and 'formangabe_neu' not in flags: flags.append('formangabe_neu')
            # Bedeutung
            if flat(x['buch_deutsch'])!=flat(prev_x['buch_deutsch']):
                added=cur_atoms-prev_union
                dropped=anorm(prev_x['buch_deutsch'])-cur_atoms
                formeintrag = stk(x)!=stk(prev_x)       # andere Form/Konstruktion als Stichwort (est/sunt, mē, fertur ...)
                if cosm(x['buch_deutsch'])==cosm(prev_x['buch_deutsch']):
                    flags.append('sonstiges'); extra['hinweis']='Bedeutungstext nur in Klammern/Zeichensetzung abweichend'
                else:
                    if added: flags.append('bedeutung_neu')
                    if dropped and not formeintrag and not newpar and not added: flags.append('bedeutung_geaendert')
                    elif dropped and not formeintrag and not newpar and added: flags.append('bedeutung_geaendert')
                    if not added and not dropped: flags.append('sonstiges'); extra['hinweis']='Bedeutungstext nur in Klammern/Zeichensetzung abweichend'
                    if added or dropped:
                        extra['bedeutung_diff']={'neu':sorted(added),'entfallen':sorted(dropped)}
            # lateinische Schreibung
            if isverb and prev_x is not None:
                pf=forms(prev_x)
                for j in range(min(len(pf['tokens']),len(f['tokens']))):
                    a,b=pf['tokens'][j],f['tokens'][j]
                    if a!=b and strip(a)==strip(b) and not a.startswith('-') and not b.startswith('-'):
                        if 'sonstiges' not in flags: flags.append('sonstiges')
                        extra.setdefault('hinweis','')
                        extra['hinweis']=(extra['hinweis']+'; ' if extra['hinweis'] else '')+f'Schreibung/Laengenzeichen abweicht: {a} / {b}'
            if not flags: flags=['nur_wiederholung']
        aufs.append(dict({'wort_id':x['id'],'band':x['band'],'lektion':x['lektion'],'art':x['art'],'buch_latein':x['buch_latein'],'buch_deutsch':x['buch_deutsch'],'was_neu':flags},**extra))
        if isverb:
            for st,thr in(('praesens',1),('perfekt',2),('ppp',3)):
                if f['lev']>=thr and st not in firstform: firstform[st]=x
            maxlev=max(maxlev,f['lev'])
        seen_par|=parens(x)
        if flat(x['formangaben']): seen_form.add(cosm(x['formangaben']))
        prev_union|=cur_atoms; prev_x=x
        key=flat(x['buch_deutsch'])
        if key not in bed: bed[key]={'deutsch':x['buch_deutsch'],'erste_nennung':{'band':x['band'],'lektion':x['lektion'],'wort_id':x['id']},'wiederholt_in':[]}
        else: bed[key]['wiederholt_in'].append(x['id'])
    return aufs,list(bed.values()),firstform,maxlev

# =====================================================================
#  Assemblierung
# =====================================================================
for k,l in lem.items():
    l['wortart']=wortart(l)
    assert l['wortart'], k
KEY_OF={x['id']:k for k,l in lem.items() for x in l['entries']}
# --- IDs ---
bases=collections.defaultdict(list)
for k in lem: bases[k.split('#')[0]].append(k)
for b,ks in bases.items():
    ks.sort(key=lambda k:ORDER[lem[k]['entries'][0]['id']])
    for i,k in enumerate(ks):
        lem[k]['lemma_id']='L-'+b+('-%d'%(i+1) if len(ks)>1 else '')
assert len({l['lemma_id'] for l in lem.values()})==len(lem)
HOMBASES={b:ks for b,ks in bases.items() if len(ks)>1}

def clean_sw(x):
    s=x['stichwort']
    s=re.sub(r'\s+Adv\.$','',s).strip()
    return s
def grundform(l):
    k=l['key']
    if k in R.GRUNDFORM: return R.GRUNDFORM[k]
    return re.sub(r'[?!]+$','',clean_sw(l['entries'][0])).strip()
CROSS=json.load(open(BASE+'kreuz.json')) if False else {}
# verwandte Lemmata (informativ, KEIN Merge)
VERW={
 'liberi':['liber#frei'],'liber#frei':['liberi'],'domum':['domus'],'domi':['domus'],'domus':['domum','domi'],
 'humum':['humus'],'humus':['humum'],'certe':['certus'],'certo':['certus'],'certus':['certe','certo'],
 'primum':['primo'],'primo':['primum'],'multo':['multi'],'multi':['multo'],'dictum':['dicere'],'natus':['nasci'],
 'opera':['opus'],'opus':['opera','opus-est'],'opus-est':['opus'],'quod':['qui'],'quaeso':['quaerere'],'quaerere':['quaeso'],
 'causa#postp':['causa#subst'],'causa#subst':['causa#postp'],'eo':['is','eo-magis'],'eo-magis':['eo'],'futurus':['esse'],
 'cupido':['cupidus','cupiditas'],'cupidus':['cupido'],'ne-quidem':['ne#konj','quidem'],'quo-eo':['quo#adv','quo#konj'],
 'quo#adv':['quo#konj','quo-eo'],'quo#konj':['quo#adv','quo-eo'],'utrum-an':['an','num'],'an':['utrum-an'],
 'post#praep':['post#adv'],'post#adv':['post#praep'],'ut#wie':['ut#konj'],'ut#konj':['ut#wie'],'ubi#adv':['ubi#konj'],'ubi#konj':['ubi#adv'],
 'sapiens':['sapientia'],'postremo':['posterus'],'usque-ad':['ad'],'tempus':[],
}
DEC={}   # key -> (sicherheit, begruendung)
def D_(k,s,b): DEC[k]=(s,b)
D_('esse','mittel','Formeintraege est (B1-L01-07) und sunt (B1-L01-19) sind Formen von esse und werden mit dem Lernwort esse (B1-L05-12) und dem Kasteneintrag (B1-L13-20) zu einem Lemma zusammengefasst; das Buch fuehrt sie vor esse als eigene Lernwoerter. Alternative: est/sunt als eigene Formlemmata.')
D_('ego','mittel','mē (Akk.) ist Akkusativ von ego und wird mit ego zusammengefasst; nōs/vōs/tū/sē bleiben eigene Lemmata, da suppletive bzw. eigene Buch-Lernwoerter.')
D_('quis','mittel','Interrogativpronomen: quid? (B1-L02-07), quis? (B1-L03-18) und das adjektivische quī, quae, quod? (B2-L47-11) gehoeren zu einem Paradigma (quis, quid / adj. quī, quae, quod) und werden zusammengefasst; das Relativpronomen quī (B1-L12-17) bleibt eigenes Lemma.')
D_('qui','hoch','Relativpronomen quī, quae, quod (B1-L12-17); getrennt vom interrogativen quī (Lemma quis) und von der Subjunktion quod.')
D_('aliquis','mittel','aliquis, aliquid (substantivisch, B3-L57-13) und aliquī, aliqua, aliquod (adjektivisch, B3-L57-14) sind ein Pronomen mit zwei Formreihen.')
D_('ferre','mittel','fertur/feruntur (m. NcI, B3-L65-12) sind Passivformen von ferre und werden dem Lemma ferre zugeordnet (Bedeutung neu). Alternative: eigenes Lemma.')
D_('praebere','mittel','sē praebēre (m. dopp. Akk., B3-L55-27) ist ein reflexiver Gebrauch von praebēre; als Lernwort-Eintrag dem Verb zugeordnet. Alternative: eigenes Mehrwort-Lemma.')
D_('interesse','mittel','interest (m. Gen., B2-L40-30) ist der unpersoenliche Gebrauch von interesse (B2-L40-28, gleiche Lektion); zusammengefasst, Bedeutung neu.')
D_('curare','mittel','Sammeleintrag B3-L63-12 (cūrāre/dare/suscipere/trādere + Gerundivum, Klammer) ist im Bestand ein einziger Eintrag und kann nur einem Lemma zugeordnet werden; Hauptlemma cūrāre, die anderen drei Lemmata verweisen ueber "verweise_sammeleintrag".')
D_('sol','mittel','sōl oriēns (B3-L57-25) ist ein Mehrwort-Lernwort (Stichwort im Bestand auf sōl gekuerzt); dem Lemma sōl zugeordnet, Wendung sōl occidēns haengt daran.')
D_('dexter','mittel','Stichwort im Bestand ist "dext" (am "(" abgeschnitten); Grundform im Buch dext(e)r, dext(e)ra, dext(e)rum; Lemma-ID L-dexter.')
D_('num','mittel','num? (direkte Frage, "etwa?", B1-L02-21) und num (indirekte Frage, "ob", B2-L47-13) = dieselbe Fragepartikel; zusammengefasst. Alternative: Trennung nach Konstruktion.')
D_('an','mittel','an (B2-L28-26) und an? (B3-L65-18): dieselbe Partikel im Fragesatz; zusammengefasst.')
D_('quam','hoch','quam (bei Vergleichen) "als" (B1-L13-31) und quam "wie, als" (B2-L34-19): gleiche Vergleichspartikel; zusammengefasst, Bedeutung "wie" neu.')
D_('quod','hoch','Subjunktion quod (weil; dass), formgleich mit dem Neutrum von quī, aber eigenes Lemma.')
D_('quaeso','mittel','quaesō/quaesumus (B1-L03-22) ist die alte Nebenform zu quaerere und im Buch ein eigenes Lernwort mit eigener Bedeutung ("(ich) bitte"); kein Stammformen-Paradigma; deshalb eigenes Lemma (defektiv).')
D_('inquam','hoch','defektives Verb mit Formreihe inquam/inquīs/inquit/inquiunt; ein Eintrag.')
D_('aio','hoch','defektives Verb āiō (āis, āit, āiunt); ein Eintrag.')
D_('utrum-an','mittel','Doppelfrage (utrum) … an …: zwei Eintraege (direkte Frage B2-L47-12, indirekte Frage B2-L47-15) ohne Stichwort im Bestand; eigenes Mehrwort-Lemma, getrennt von an (B2-L28-26) und num.')
D_('ne-quidem','hoch','Korrelativ nē … quidem "nicht einmal"; eigenes Mehrwort-Lemma, getrennt von nē und quidem.')
D_('opus-est','mittel','opus est (m. Abl.) "es ist nötig" ist Wendung-artiges Lernwort mit eigener Konstruktion; eigenes Lemma, verwandt mit opus (B2-L50-06).')
D_('necesse-est','mittel','necesse est: Lernwort aus zwei Woertern; als Mehrwort-Lemma gefuehrt.')
D_('res-gestae','mittel','rēs gestae (Pl.) "die Taten": eigenes Pluralwort-Lemma, getrennt von rēs (B2-L26-11).')
D_('sponte-mea','mittel','sponte meā (tuā, …) "freiwillig": festes Mehrwort; eigenes Lemma.')
D_('usque-ad','mittel','ūsque ad (m. Akk.) "bis zu": Mehrwort-Praeposition; eigenes Lemma, verwandt mit ad.')
D_('nullo-pacto','mittel','nūllō pactō "auf keine Weise": festes Mehrwort als Lernwort.')
D_('eo-magis','mittel','eō magis "umso mehr": festes Mehrwort; verwandt mit eō (B3-L53-23).')
D_('quo-eo','mittel','quō …, eō "je …, desto": Korrelativpaar (B3-L64-19); getrennt von quō (wohin?) und quō (m. Konj.).')
D_('hortus','hoch','Lernwort B3-L67-08; die Lektuere-Wortangabe B1-L25-06 (hortus, -ī m) ist nicht lemmatisiert (Verweis).')
D_('tempestas','hoch','Lernwort B2-L26-28 "das Unwetter, das Gewitter"; die Lektuere-Wortangabe B1-L25-05 "Sturm" ist nicht lemmatisiert (Verweis).')
D_('cogere','hoch','Lernwort B2-L39-11; Lektuere-Wortangabe B1-L25-09 (cōgere, -ō, coēgī: zwingen) ist nicht lemmatisiert (Verweis).')
D_('liber#buch','hoch','liber, librī m "Buch" (B2-L31-17); Lektuere-Wortangabe B1-L25-04 gehoert hierher (Verweis). Homonym zu līber (frei).')
D_('liber#frei','hoch','līber, lībera, līberum "frei" (B2-L48-04): Adjektiv, lange erste Silbe; Homonym zu liber (Buch). līberī (Pl.) bleibt eigenes Lemma.')
D_('cum#praep','hoch','Praeposition cum (m. Abl.) "mit" (B1-L09-15): andere Wortart als die Subjunktion cum.')
D_('cum#konj','hoch','Subjunktion cum: m. Ind. (B2-L37-19), cum prīmum (B2-L37-20), m. Konj. (B2-L39-12) = ein Lemma mit modusabhaengigen Bedeutungen.')
D_('hic#adv','hoch','hīc "hier" (Adverb, B1-L01-13): eigenes Wort (lange Silbe), nicht das Demonstrativpronomen.')
D_('hic#pron','hoch','hic, haec, hoc (Demonstrativpronomen, B2-L28-11).')
D_('latus#adj','hoch','lātus, -a, -um "breit" (B2-L50-13): Adjektiv.')
D_('latus#subst','hoch','latus, lateris n "Seite, Flanke" (B3-L56-23): Substantiv n., kurze erste Silbe.')
D_('occidere#toeten','hoch','occīdere, occīdō, occīdī, occīsum "niederschlagen, töten" (Kompositum von caedere, 3. Konj.).')
D_('occidere#untergehen','hoch','occidere, óccidō, óccidī, – "untergehen; umkommen" (Kompositum von cadere); anderes Verb, Perfektform homograph occidī, kein PPP.')
D_('parere#gehorchen','hoch','pārēre "gehorchen" (2. Konj., B1-L02-10): anderes Verb als parere "gebären".')
D_('parere#gebaeren','hoch','parere/parĕre, pariō, peperī, partum "zur Welt bringen" (3. Konj. i-Stamm); in B2-L28-09 mit Breve "parĕre" geschrieben (Auffaelligkeit).')
D_('post#praep','mittel','post (m. Akk.) "nach; hinter" (B1-L09-12): Praeposition; getrennt vom Adverb wegen Kriterium "gleiche Wortart" (im Woerterbuch ueblich ein Eintrag; Alternative: zusammenlegen).')
D_('post#adv','mittel','post (Adv.) "später" (B3-L53-13): Adverb; Alternative: mit post#praep zusammenlegen.')
D_('quo#adv','mittel','quō "wohin?; dorthin" (Interrogativ-/Relativadverb, B1-L21-07).')
D_('quo#konj','mittel','quō (m. Konj.) "damit umso" (finale Subjunktion, B3-L67-18); anderes Funktionswort als quō (wohin?).')
D_('ubi#adv','mittel','ubī? "wo?" (Interrogativadverb, B1-L01-11); im Bestand-Stichwort "ubī?" (nicht in der mechanischen Gruppe).')
D_('ubi#konj','mittel','ubī (Subj.) "sobald" (B2-L29-24): Subjunktion; Wendung ubī (prīmum) (B2-L37-21) haengt hier.')
D_('ut#wie','mittel','ut "wie" (B1-L10-19; Vergleichs-/Modaladverb m. Ind.); Wendung ut (prīmum) m. Ind. Perf. "sobald" (B2-L37-22) hierher. Getrennt von ut (m. Konj.) wegen Wortart/Konstruktion; Alternative: ein Lemma ut.')
D_('ut#konj','mittel','ut (m. Konj.) "dass; sodass; damit, um … zu" (Subjunktion, B2-L38-18).')
D_('causa#subst','hoch','causa, -ae f "Grund, Ursache" (B1-L23-03).')
D_('causa#postp','mittel','causā (m. Gen.; nachgestellt) "wegen" (B3-L61-19): erstarrter Ablativ als Postposition, eigenes Lernwort; Alternative: unter causa-1.')
D_('ne#frage','hoch','-ne (enklitische Fragepartikel, B1-L23-14).')
D_('ne#konj','hoch','nē (m. Konj.) (Subjunktion/Verneinung, B2-L38-19): anderes Wort als -ne.')
D_('liberi','hoch','līberī m (Pl.) "die Kinder": Pluralwort, eigenes Lemma; verwandt (nicht gleich) mit līber-2.')

UML=[('gebaeren','gebären'),('Wendungs-Zuordnungen','Wendungs-Zuordnungen'),('Formeintraege','Formeinträge'),('Eintraege','Einträge'),('Eintraegen','Einträgen'),('Praeposition','Präposition'),('Lektuere','Lektüre'),
('gehoert','gehört'),('gefuehrt','geführt'),('fuehrt','führt'),('ueber','über'),('Auffaelligkeit','Auffälligkeit'),('koennen','können'),
('Woerterbuch','Wörterbuch'),('Woertern','Wörtern'),('Lernwoerter','Lernwörter'),('Lernwoerter','Lernwörter'),('unpersoenliche','unpersönliche'),
('haengt','hängt'),('haengen','hängen'),('moeglich','möglich'),('waehrend','während'),('Gebrauch','Gebrauch'),('abhaengig','abhängig'),
('modusabhaengig','modusabhängig'),('zusaetzlich','zusätzlich'),('Beispielsaetze','Beispielsätze'),('Saetze','Sätze'),('Geschwistereintrag','Geschwistereintrag'),
('Bedeutungstraeger','Bedeutungsträger'),('Bedeutungstext','Bedeutungstext'),('fachlich korrigiert','fachlich korrigiert'),('verbessert','verbessert'),
('Laengenzeichen','Längenzeichen'),('laengenzeichen','längenzeichen'),('Schreibung/Laengenzeichen abweicht','Schreibung/Längenzeichen abweichend'),
('Kuerzung','Kürzung'),('gekuerzt','gekürzt'),('Zusaetze','Zusätze'),('Zusatz','Zusatz'),('fuer','für'),('Gerundivum','Gerundivum'),('Verben','Verben'),
('Praeposition','Präposition'),('noetig','nötig'),('spaeter','später'),('Spaeter','Später'),('zugehoerig','zugehörig'),('ausfuehrlich','ausführlich'),
('Klammer','Klammer'),('Formgleichheit','Formgleichheit'),('Bestand-Stichwort','Bestand-Stichwort'),('Verwandtschaft','Verwandtschaft'),('Pluralwort','Pluralwort'),
('Perfektform','Perfektform'),('homograph','homograph'),('Vergleichspartikel','Vergleichspartikel'),('abgeschnitten','abgeschnitten'),('Hauptlemma','Hauptlemma'),
('ueblich','üblich'),('Woerterbuch','Wörterbuch'),('Baende','Bände'),('waere','wäre'),('muessen','müssen'),('duerfen','dürfen'),('koennte','könnte'),
('verwandt (nicht gleich)','verwandt (nicht gleich)'),('Laenge','Länge'),('lange erste Silbe','lange erste Silbe')]
def umlaut(s):
    if not isinstance(s,str): return s
    for a,b in UML: s=s.replace(a,b)
    return s

# ---------- Lemma-Records ----------
for k,l in lem.items():
    aufs,bed,ff,ml=build_lemma(l)
    l['auftreten']=aufs; l['bed']=bed; l['ff']=ff; l['maxlev']=ml
# Wendungen -> Lemma
WD=[x for x in W if x['art']=='wendung']
wend_of=collections.defaultdict(list)    # lemma key -> [(id,quelle)]
wend_info={}                             # id -> dict
unklar=[]
for x in WD:
    xid=x['id'][2:]
    if xid in R.WEND:
        v=R.WEND[xid]
        if v[0] is None:
            cands=[]
            for c in v[2]:
                assert c in lem, (xid,c)
                cands.append(lem[c]['lemma_id'])
            wend_info[x['id']]={'zuordnung':'unklar','kernwort_lemma':[],'hinweis':v[1]}
            unklar.append({'wort_id':x['id'],'art':'wendung','buch_latein':x['buch_latein'],'buch_deutsch':x['buch_deutsch'],'frage':v[1],'kandidaten_lemma_ids':cands})
        else:
            for c in v[0]:
                assert c in lem, (xid,c)
                wend_of[c].append((x['id'],'fachlich_zugeordnet'))
            wend_info[x['id']]={'zuordnung':'fachlich_zugeordnet','kernwort_lemma':[lem[c]['lemma_id'] for c in v[0]],'hinweis':v[1]}
    else:
        g=x['gehoert_zu']
        assert g and g in KEY_OF, xid
        c=KEY_OF[g]
        wend_of[c].append((x['id'],'gehoert_zu'))
        wend_info[x['id']]={'zuordnung':'gehoert_zu','kernwort_lemma':[lem[c]['lemma_id']],'hinweis':''}
# Sammeleintrag-Verweise
VERWEISE_SAMMEL={'dare':'B3-L63-12','suscipere':'B3-L63-12','tradere':'B3-L63-12'}
# stammformen_voll
def stamm(l):
    E=l['entries'];wa=l['wortart']
    if wa=='verb':
        ff=l['ff'];ml=l['maxlev']
        stufe={0:'nur_infinitiv',1:'praesens',2:'perfekt',3:'ppp'}[ml]
        top=ff.get({1:'praesens',2:'perfekt',3:'ppp'}.get(ml,'praesens'),E[0]) if ml>0 else E[0]
        perf=forms(top)['perf'] if ml>=2 else None
        dep = bool(perf and re.search(r'\bsum\b',perf))
        return {'angabe':top['buch_latein'],'stufe':stufe,'ab':ref(top),
                'stufen_ab':{st:(ref(ff[st]) if st in ff else None) for st in ('praesens','perfekt','ppp')},
                'ppp_im_buch':ml>=3,'hinweis':('Deponens/Semideponens: Perfekt mit sum, kein eigenes PPP' if dep else ('kein PPP im Buch angegeben' if ml<3 else ''))}
    # Nicht-Verb: Eintrag mit laengster Formangabe, sonst erster
    best=None
    for x in E:
        if flat(x['formangaben']) and (best is None): best=x
    best=best or E[0]
    return {'angabe':best['buch_latein'],'stufe':'nicht_verb','ab':ref(best),'stufen_ab':None,'ppp_im_buch':None,'hinweis':''}
# Auffaelligkeiten
FORMEINTR={'B1-L01-07','B1-L01-19','B3-L63-12','B3-L55-27','B2-L40-30','B3-L65-12'}
AUFF=[]
def auf(kind,lid,ids,text): AUFF.append({'art':kind,'lemma_id':lid,'wort_ids':ids,'text':text})
for k,l in lem.items():
    E=l['entries']
    # Stichwort-Schreibung
    grp=collections.defaultdict(set)
    for x in E: grp[strip(re.sub(r'[?!]','',clean_sw(x)))].add(re.sub(r'[?!]','',clean_sw(x)))
    for g,vs in grp.items():
        if len(vs)>1:
            auf('laengenzeichen',l['lemma_id'],[x['id'] for x in E if re.sub(r'[?!]','',clean_sw(x)) in vs],'Stichwort-Schreibung abweichend: '+' / '.join(sorted(vs)))
    if l['wortart']=='verb':
        # Stammformen Position fuer Position (ab Perfekt)
        pos=collections.defaultdict(list)
        for x in E:
            if x['id'][2:] in FORMEINTR: continue
            t=forms(x)['tokens']
            for j,tok in enumerate(t):
                if tok.startswith('-') : continue
                pos[j].append((x['id'],tok))
        for j,lst in pos.items():
            ex=collections.defaultdict(list)
            for i,tok in lst: ex[tok].append(i)
            if len(ex)>1:
                st=collections.defaultdict(set)
                for tok in ex: st[strip(tok)].add(tok)
                name={0:'Infinitiv',1:'1. Sg.',2:'Perfekt',3:'PPP'}.get(j,'Form%d'%j)
                if len(st)==1:
                    auf('laengenzeichen',l['lemma_id'],sorted({i for v in ex.values() for i in v}),f'{name}: nur Längenzeichen/Akzent abweichend: '+' / '.join(sorted(ex)))
                else:
                    auf('widerspruch_form',l['lemma_id'],sorted({i for v in ex.values() for i in v}),f'{name}: unterschiedliche Formen: '+' / '.join(sorted(ex)))
    # Bedeutung gekuerzt/ersetzt
    for a in l['auftreten']:
        if 'bedeutung_geaendert' in a['was_neu']:
            auf('bedeutung_geaendert',l['lemma_id'],[a['wort_id']],'Bedeutungsangabe gegenüber früherem Auftreten verkürzt/ersetzt: '+json.dumps(a.get('bedeutung_diff'),ensure_ascii=False))
    # Genus
    gs={x['genus'] for x in E if x['genus']}
    if len(gs)>1: auf('widerspruch_genus',l['lemma_id'],[x['id'] for x in E],'Genus uneinheitlich: '+'/'.join(sorted(gs)))
    # leere Bedeutung
    for x in E:
        if not flat(x['buch_deutsch']): auf('bestandsluecke',l['lemma_id'],[x['id']],'buch_deutsch leer im Bestand')

# ---------- Lektuere-Wortangaben / nicht_lemmatisiert ----------
LEK=[x for x in W if x['art']=='wortangabe_lektuere']
LEK_MAP={}
for x in LEK:
    k=defkey(x)
    if x['id']=='W-B1-L25-04': k='liber#buch'
    LEK_MAP[x['id']]=k if k in lem else None
nicht=[]
for x in W:
    if x['art']=='wendung':
        wi=wend_info[x['id']]
        nicht.append({'wort_id':x['id'],'art':'wendung','band':x['band'],'lektion':x['lektion'],'buch_latein':x['buch_latein'],'buch_deutsch':x['buch_deutsch'],
                      'grund':'Wendung/Beispiel: kein eigenes Lemma (Auftrag); dem Kernwort-Lemma als Verweis zugeordnet' if wi['kernwort_lemma'] else 'Wendung/Beispiel: kein eigenes Lemma; Kernwort unklar (siehe unklar)',
                      'kernwort_lemma_ids':wi['kernwort_lemma'],'zuordnung':wi['zuordnung'],'zuordnung_hinweis':umlaut(wi['hinweis']),'gehoert_zu_im_bestand':x['gehoert_zu']})
    elif x['art']=='wortangabe_lektuere':
        k=LEK_MAP[x['id']]
        nicht.append({'wort_id':x['id'],'art':'wortangabe_lektuere','band':x['band'],'lektion':x['lektion'],'buch_latein':x['buch_latein'],'buch_deutsch':x['buch_deutsch'],
                      'grund':'Wortangabe zur Lektüre (kein Lernwort); kein eigenes Lemma','entspricht_lemma_id':(lem[k]['lemma_id'] if k else None),
                      'hinweis':('gleiches Wort wird später als Lernwort geführt' if k else 'kein entsprechendes Lernwort-Lemma im Bestand')})
# ---------- Lemma-Records ----------
out=[]
for k,l in lem.items():
    E=l['entries'];x0=E[0]
    sich,beg=DEC.get(k,(None,None))
    if sich is None:
        sich='hoch'
        arts=collections.Counter(x['art'] for x in E)
        if len(E)>1: beg=f"{len(E)} Auftreten ({arts.get('lernwort',0)}x Lernwort, {arts.get('kasten_stammform',0)}x Stammformenkasten): gleiche Grundform, Wortart und Konjugation."
        else: beg=''
    if k in HOMBASES.get(k.split('#')[0],[]) and len(HOMBASES[k.split('#')[0]])>1 and not beg: beg='Homonym (siehe homonym_entscheidungen).'
    rec={'lemma_id':l['lemma_id'],'grundform':grundform(l),'wortart':l['wortart'],
         'genus':sorted({x['genus'] for x in E if x['genus']}) or None,
         'erste_einfuehrung':ref(x0),
         'auftreten':l['auftreten'],
         'bedeutungen_gesamt':l['bed'],
         'stammformen_voll':stamm(l),
         'wendungen':[i for i,q in wend_of.get(k,[])],
         'wendungen_zuordnung':{i:q for i,q in wend_of.get(k,[])},
         'sicherheit':sich,'begruendung':umlaut(beg)}
    if k in VERW: rec['verwandt_mit_lemma_ids']=[lem[v]['lemma_id'] for v in VERW[k] if v in lem]
    if k in VERWEISE_SAMMEL: rec['verweise_sammeleintrag']=[{'wort_id':'W-'+VERWEISE_SAMMEL[k],'hinweis':'Klammer-Sammeleintrag (m. Gerundivum im Akk.): cūrāre/dare/suscipere/trādere "lassen/geben/auf sich nehmen/übergeben"; ist im Lemma L-curare gezählt, hier nur Verweis'}]
    lek=[i for i,m in LEK_MAP.items() if m==k]
    if lek: rec['vorher_als_lektuere_wortangabe']=lek
    af=[a for a in AUFF if a['lemma_id']==l['lemma_id']]
    if af: rec['auffaelligkeiten']=[{'art':a['art'],'wort_ids':a['wort_ids'],'text':a['text']} for a in af]
    out.append(rec)

# ---------- Gruppenpruefung (132 mechanische Gruppen) ----------
GNOTE={
 18:'Getrennt: causa, -ae f (Substantiv) und causā (m. Gen., nachgestellt; erstarrter Ablativ als Postposition). Wortart verschieden.',
 21:'Nur B2-L39-11 ist Lernwort-Lemma; B1-L25-09 ist wortangabe_lektuere (kein Lemma, nur Verweis).',
 32:'Getrennt: cum (m. Abl.) Präposition vs. cum Subjunktion (m. Ind. / cum prīmum / m. Konj. = 1 Lemma).',
 42:'dext(e)r ist Lernwort; dext(e)ra, -ae f "die rechte Hand" ist Wendung zu diesem Lemma. Stichwort im Bestand abgeschnitten ("dext").',
 55:'Ein Lemma; B3-L60-11 ergänzt Semideponens-Form gāvīsus sum (formangabe_neu).',
 57:'Getrennt: hīc (Adverb "hier") vs. hic, haec, hoc (Pronomen).',
 58:'B1-L25-06 ist wortangabe_lektuere (nicht lemmatisiert); Lernwort B3-L67-08 = 1 Lemma.',
 68:'Getrennt: lātus, -a, -um (Adjektiv) vs. latus, lateris n (Substantiv).',
 69:'Getrennt: liber, librī m (Buch) vs. līber, -a, -um (frei); B1-L25-04 ist wortangabe_lektuere (Buch).',
 73:'Getrennt: occīdere (töten) vs. occidere (untergehen) – verschiedene Verben mit homographem Perfekt occidī.',
 75:'Nur Wendungen (Kernwort opera, B3-L62-03); kein Lemma.',
 78:'Getrennt: pārēre (2. Konj., gehorchen) vs. parere (3. Konj., gebären); B2-L28-09 schreibt "parĕre" mit Breve.',
 89:'Getrennt: post (m. Akk.) Präposition vs. post (Adv.).',
 94:'Ein Lemma (Vergleichspartikel quam); B2-L34-19 ergänzt "wie".',
 95:'Nicht gleich: quī (Relativpronomen, B1-L12-17) vs. quī, quae, quod? (interrogativ, B2-L47-11 -> Lemma quis).',
 96:'Getrennt: quō "wohin?" (Adverb) vs. quō (m. Konj.) "damit umso"; dazu quō …, eō (eigenes Korrelativ-Lemma, nicht in der mechanischen Gruppe).',
 107:'Nur Wendungen/Beispielsätze (zu num, B2-L47-13); kein Lemma.',
 108:'sē (Lernwort) = Lemma sē; Wendung "sē (pārem) praestāre" gehört fachlich zu praestāre, nicht zu sē.',
 111:'sōl und sōl oriēns (B3-L57-25) = 1 Lemma sōl; sōl occidēns ist Wendung dazu.',
 112:'Ein Lemma; B3-L60-10 ergänzt solitus sum (Semideponens).',
 116:'1 Lemma superāre + Wendung (m. Abl.) vī superāre.',
 120:'B1-L25-05 ist wortangabe_lektuere (Sturm, nicht lemmatisiert); Lernwort B2-L26-28 = 1 Lemma.',
 125:'Lernwort ubī (Subj.) "sobald" = Lemma ubī-2; ubī? "wo?" (B1-L01-11) fehlt in der mechanischen Gruppe und ist ubī-1; Wendung ubī (prīmum) -> ubī-2.',
 126:'Getrennt: ut "wie" (ut-1; dazu Wendung ut (prīmum) m. Ind. Perf.) vs. ut (m. Konj.) (ut-2).',
 15:'Ein Lemma; Kasten B2-L30-10 ergänzt Bedeutung "fördern".',
 22:'Ein Lemma; Kasten ergänzt "Perf. auch: wissen, kennen".',
 98:'Ein Lemma; Kasten B2-L35-07 kürzt die Bedeutung ("zurückkehren" fehlt) = bedeutung_geaendert.',
 8:'Ein Lemma; B2-L31-04 schreibt "versehen mit" statt "versehen (mit)" (nur Schreibung).',
 64:'Ein Lemma; B1-L16-03 "intéllegō" mit Akzent statt Längenzeichen (Auffälligkeit).',
 72:'Ein Lemma; B1-L15-37 "néglegō" mit Akzent (Auffälligkeit).',
 119:'Ein Lemma; B1-L15-31 "tétigī" mit Akzent (Auffälligkeit).',
 110:'Ein Lemma; Kasten B2-L36-01 ohne Längenzeichen "sino, sivi, situm" (Auffälligkeit).',
 61:'Ein Lemma; Perfekt coepī (defektiv/suppletiv) im Kasten.',
 21:'Nur B2-L39-11 ist Lernwort-Lemma; B1-L25-09 ist wortangabe_lektuere (kein Lemma, nur Verweis).',
 10:'Ein Lemma; PPP al(i)tum mit Klammer im Kasten.',
 45:'Ein Lemma; Lernwort docēre ohne Formen, Kasten mit allen Stammformen.',
 7:'Ein Lemma (adiuvāre ≠ iuvāre).',
}
GRP=[]
for i,g in enumerate(G):
    ids=[w['wort_id'] for w in g['woerter']]
    ents=[D[i2] for i2 in ids]
    lm=[]
    for e in ents:
        if e['art'] in('lernwort','kasten_stammform'):
            lid=lem[KEY_OF[e['id']]]['lemma_id']
            if lid not in lm: lm.append(lid)
    arts=collections.Counter(e['art'] for e in ents)
    if not lm: res='kein Lemma (nur Wendungen/Lektüre)'
    elif len(lm)==1: res='1 Lemma: '+lm[0]
    else: res=f'{len(lm)} Lemmata: '+', '.join(lm)
    if i in GNOTE: why=GNOTE[i]
    elif set(arts)<= {'lernwort','kasten_stammform'} and len(lm)==1:
        why='Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP).'
    else: why='siehe Einzelentscheidung'
    GRP.append({'nr':i,'stichwort':g['stichwort'],'anzahl':g['anzahl'],'zusammensetzung':dict(arts),'wort_ids':ids,'ergebnis':res,'lemma_ids':lm,'begruendung':why})
# uebersehene Gruppen: Lemmata, deren Eintraege nicht alle in derselben mechanischen Gruppe liegen
GID={}
for i,g in enumerate(G):
    for w in g['woerter']: GID[w['wort_id']]=i
MISS=[]
for k,l in lem.items():
    if len(l['entries'])<2: continue
    gs={GID.get(x['id']) for x in l['entries']}
    if len(gs)>1 or None in gs:
        MISS.append({'lemma_id':l['lemma_id'],'wort_ids':[x['id'] for x in l['entries']],'stichworte':[x['stichwort'] for x in l['entries']],'mechanische_gruppen':sorted(g for g in gs if g is not None),'ohne_gruppe':[x['id'] for x in l['entries'] if GID.get(x['id']) is None]})
# ---------- Homonym-Entscheidungen ----------
HOMO=[]
for b,ks in sorted(HOMBASES.items(),key=lambda kv:ORDER[lem[kv[1][0]]['entries'][0]['id']]):
    HOMO.append({'basis':b,'lemma_ids':[lem[k]['lemma_id'] for k in ks],'wort_ids':{lem[k]['lemma_id']:[x['id'] for x in lem[k]['entries']] for k in ks},
                 'begruendung':{lem[k]['lemma_id']:umlaut(DEC[k][1]) for k in ks},'sicherheit':{lem[k]['lemma_id']:DEC[k][0] for k in ks}})
ZUSAMMEN=[]
for k in ['esse','ego','quis','aliquis','ferre','praebere','interesse','curare','sol','dexter','num','an','quam']:
    l=lem[k]
    ZUSAMMEN.append({'lemma_id':l['lemma_id'],'wort_ids':[x['id'] for x in l['entries']],'sicherheit':DEC[k][0],'begruendung':umlaut(DEC[k][1])})
# ---------- Zahlen ----------
lektionen=[]
for x in W:
    t=(x['band'],x['lektion'])
    if t not in lektionen: lektionen.append(t)
neu=collections.Counter((r['erste_einfuehrung']['band'],r['erste_einfuehrung']['lektion']) for r in out)
tab=[];cum=0
for (b,le) in lektionen:
    cum+=neu.get((b,le),0)
    tab.append({'band':b,'lektion':le,'neue_lemmata':neu.get((b,le),0),'summe_bis_dahin':cum})
band_neu=collections.Counter(r['erste_einfuehrung']['band'] for r in out)
multi=[r for r in out if len(r['auftreten'])>1]
mult_dist=collections.Counter(len(r['auftreten']) for r in out)
from math import comb
flagc=collections.Counter(f for r in out for a in r['auftreten'] for f in a['was_neu'])
geaend=[a['wort_id'] for r in out for a in r['auftreten'] if 'bedeutung_geaendert' in a['was_neu']]
wa_c=collections.Counter(r['wortart'] for r in out)
stufe_c=collections.Counter(r['stammformen_voll']['stufe'] for r in out if r['wortart']=='verb')
wzu=collections.Counter(v['zuordnung'] for v in wend_info.values())
gz_korr=[i for i,v in wend_info.items() if v['hinweis'].startswith('gehoert_zu war')]
ZAHLEN={
 'eintraege_gesamt':len(W),
 'eintraege_lemmatisiert':sum(len(r['auftreten']) for r in out),
 'nicht_lemmatisiert':{'gesamt':len(nicht),'wendung':sum(1 for n in nicht if n['art']=='wendung'),'wortangabe_lektuere':sum(1 for n in nicht if n['art']=='wortangabe_lektuere')},
 'lemmata_gesamt':len(out),
 'lemmata_neu_je_band':{'Band 1':band_neu[1],'Band 2':band_neu[2],'Band 3':band_neu[3]},
 'lemmata_mit_mehreren_auftreten':len(multi),
 'auftreten_verteilung':{str(k):v for k,v in sorted(mult_dist.items())},
 'homonym_gruppen':len(HOMBASES),
 'homonym_paare':sum(comb(len(v),2) for v in HOMBASES.values()),
 'homonym_lemmata':sum(len(v) for v in HOMBASES.values()),
 'faelle_bedeutung_geaendert':{'anzahl':len(geaend),'wort_ids':geaend},
 'was_neu_haeufigkeit':dict(flagc.most_common()),
 'wortart_verteilung':dict(wa_c.most_common()),
 'verben_stammformen_stufe':dict(stufe_c),
 'wendungen_zuordnung':dict(wzu),
 'wendungen_gehoert_zu_korrigiert':{'anzahl':len(gz_korr),'wort_ids':gz_korr},
 'mechanische_gruppen_geprueft':len(G),
 'lemmata_aus_mechanischer_gruppe_uebersehen':len(MISS),
 'kumuliert_je_lektion':tab,
}
RESULT={'stand':'11.12.2026','lemmata':out,'nicht_lemmatisiert':nicht,'unklar':unklar,'auffaelligkeiten':[dict(a,text=umlaut(a['text'])) for a in AUFF],
        'homonym_entscheidungen':HOMO,'zusammenlegungen_formeintraege':ZUSAMMEN,'gruppenpruefung':GRP,'uebersehene_gruppen':MISS,'zahlen':ZAHLEN}
if __name__=='__main__' or True:
    import os
    if os.environ.get('SCHREIBEN')=='1':
        json.dump(RESULT,open('/home/claude/latein/bestand/lemmata.json','w'),ensure_ascii=False,indent=1)
        print('geschrieben')
