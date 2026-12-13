# Manuelle Entscheidungen (Kern der Fachpruefung) - Schluessel = wort_id ohne 'W-' bzw. Lemma-Schluessel
# Lemma-Zuordnung abweichend von der Standardbildung (Stichwort -> Schluessel)
ASSIGN = {
 # Formen von esse -> Lemma esse
 'B1-L01-07':'esse','B1-L01-19':'esse',
 # mē = Akk. von ego
 'B1-L06-05':'ego',
 # quis/quid + interrogatives adjektivisches quī -> Lemma quis ; Relativpronomen quī bleibt eigenes Lemma
 'B1-L02-07':'quis','B1-L03-18':'quis','B2-L47-11':'quis',
 # aliquī = adjektivische Form von aliquis
 'B3-L57-14':'aliquis',
 # fertur/feruntur = Passivformen von ferre
 'B3-L65-12':'ferre',
 # sē praebēre = reflexiver Gebrauch von praebēre
 'B3-L55-27':'praebere',
 # interest = unpersoenlicher Gebrauch von interesse
 'B2-L40-30':'interesse',
 # Klammer-Sammeleintrag: Hauptlemma cūrāre
 'B3-L63-12':'curare',
 # sōl oriēns -> Lemma sōl
 'B3-L57-25':'sol',
 # dext(e)r: Stichwort im Bestand abgeschnitten ('dext')
 'B2-L37-32':'dexter',
 # --- Homonyme / Wortart-Trennungen ---
 'B1-L09-15':'cum#praep','B2-L37-19':'cum#konj','B2-L37-20':'cum#konj','B2-L39-12':'cum#konj',
 'B1-L01-13':'hic#adv','B2-L28-11':'hic#pron',
 'B2-L50-13':'latus#adj','B3-L56-23':'latus#subst',
 'B2-L31-17':'liber#buch','B2-L48-04':'liber#frei',
 'B2-L30-06':'occidere#toeten','B2-L30-21':'occidere#toeten','B2-L32-13':'occidere#untergehen',
 'B1-L02-10':'parere#gehorchen','B2-L28-09':'parere#gebaeren','B2-L37-06':'parere#gebaeren',
 'B1-L09-12':'post#praep','B3-L53-13':'post#adv',
 'B1-L21-07':'quo#adv','B3-L67-18':'quo#konj','B3-L64-19':'quo-eo',
 'B1-L01-11':'ubi#adv','B2-L29-24':'ubi#konj',
 'B1-L10-19':'ut#wie','B2-L38-18':'ut#konj',
 'B1-L23-03':'causa#subst','B3-L61-19':'causa#postp',
 'B1-L23-14':'ne#frage','B2-L38-19':'ne#konj',
 'B2-L47-12':'utrum-an','B2-L47-15':'utrum-an',
}
# Grundform-Korrekturen (Stichwort im Bestand abgeschnitten o.ae.)
GRUNDFORM = {'esse':'esse','quis':'quis, quid','aliquis':'aliquis, aliquid','dexter':'dext(e)r','sol':'sōl','quo-eo':'quō … eō','utrum-an':'(utrum) … an …','ne-quidem':'nē … quidem',
             'inquam':'inquam/inquīs/inquit/inquiunt','aio':'āiō','curare':'cūrāre'}
# Lemma-ID-Korrektur (Stichwort-Schluessel -> Basis fuer lemma_id)
IDBASE = {'quo-eo':'quo-eo','utrum-an':'utrum-an'}

# Wortart je Lemma-Schluessel (nur wo nicht aus Form ableitbar)
PRON = set('ego tu nos vos se is hic#pron ille iste ipse idem qui quis quisnam aliquis quidam quisque quisquam quisquis quicumque nemo nihil uterque meus tuus suus noster vester'.split())
NUMER = set('unus novem mille tres sex centum ambo'.split())
PRAEP = set('a-ab e-ex de ad per post#praep super cum#praep sine in sub contra ante inter intra pro praeter circum apud propter trans ob adversus causa#postp'.split())
KONJ = set('verum et sed nam namque enim autem aut vel atque-ac neque-nec que at sive-seu'.split())
SUBJ = set('quia quod quoniam si nisi dum postquam priusquam etsi quasi tamquam velut quamquam quamvis quin ne#konj ut#konj ubi#konj cum#konj quo#konj'.split())
PARTIKEL = set('num nonne an ne#frage ecce utinam quidem haud non immo equidem scilicet quippe quam ne-quidem utrum-an quo-eo'.split())
INTERJ = set('salve'.split())
VERB_SONST = set('oportet licet constat decet pudet libet'.split())   # unpersoenliche Verben ohne Infinitiv-Lemma
VERB_DEF = set('inquam aio quaeso'.split())
ADV = set('''etiam tum iam subito satis olim hinc ubi#adv hic#adv ibi nunc bene tandem semper iterum certe nondum statim adhuc nuper vix frustra denique forte solum quoque raro
domum domi hodie libenter paene saepe ita diu magis tam quondam huc antea sic procul interea profecto unde quo#adv mox praeterea modo fere maxime
rursus postea numquam ergo itaque igitur tamen proinde quare quamobrem ut#wie post#adv deinde demum adeo prope aliter alter?x
primum primo paulatim cottidie facile imprimis multo paulum-paulo sero iussu postremo certo posthac noctu tunc cito omnino repente umquam
quotiens totiens eo eo-magis undique illuc una tantum nimis inde palam pariter ultro vere vero valde interdum nonnumquam humum propius quando cur ubi?x
quandoque vere'''.split())
MEHRWORT = set('opus-est necesse-est ne-quidem res-gestae sponte-mea usque-ad nullo-pacto eo-magis quo-eo utrum-an'.split())
# Adjektiv-Sonderfaelle (Wortart Adjektiv, auch wenn Form wie Pronomen)
ADJ_EXTRA = set('ceteri nullus ullus alius alter totus solus tot quot multi pauci nonnulli cuncti plerique complures'.split())

# Wendungen: Kernwort-Zuordnung abweichend/ergaenzend zu gehoert_zu
# Wert: Liste von Lemma-Schluesseln (primaer zuerst); None = unklar mit Kandidaten
WEND = {
 'B1-L02-24':(['debere'],'gehoert_zu war intrāre (falsch)'),
 'B1-L02-25':(['salve'],'gehoert_zu war intrāre (falsch); salvēte! = Plural zu salvē!'),
 'B1-L03-15':(['docere'],'gehoert_zu war monēre (falsch)'),
 'B1-L05-24':(['iam'],'gehoert_zu war claudere (falsch); nōn iam = nicht mehr, Bedeutungsträger iam (mittel; Alternative nōn)'),
 'B1-L09-30':(['abdere'],'gehoert_zu war mūtāre (falsch)'),
 'B1-L13-33':(['facere'],'gehoert_zu war quam (falsch); Alternative verbum'),
 'B1-L14-30':(['agere'],'gehoert_zu war māter (falsch); Alternative tempus (mittel)'),
 'B1-L15-38':(['dicere'],'gehoert_zu war neglegere (falsch); ut dīcunt (mittel; Alternative ut-1)'),
 'B1-L20-26':(['amittere'],'gehoert_zu war novus (falsch); Alternative mens'),
 'B1-L21-23':(['mutare'],'gehoert_zu war sinere (falsch); Alternative mens'),
 'B1-L22-15':(['nox'],'gehoert_zu war pius (falsch); mittel'),
 'B1-L22-16':(['nox'],'gehoert_zu war pius (falsch); mittel; Alternative primus nicht lemmatisiert'),
 'B1-L22-17':(['lux'],'gehoert_zu war pius (falsch); mittel'),
 'B1-L22-18':(None,'nūllō modō: Kandidaten nullus / modus (Wendung ohne gehoert_zu)',['nullus','modus']),
 'B1-L22-19':(['meus'],'ohne gehoert_zu; meī = substantiviertes Plural von meus (fachlich eindeutig)'),
 'B1-L22-20':(['et'],'ohne gehoert_zu; et … et … (fachlich eindeutig)'),
 'B1-L22-21':(None,'ex eō tempore: Kandidaten tempus / is / ē-ex (Wendung ohne gehoert_zu)',['tempus','is','e-ex']),
 'B1-L22-22':(['decedere'],'ohne gehoert_zu; dē vītā dēcēdere (mittel; Alternative vita)'),
 'B1-L22-23':(['venire'],'ohne gehoert_zu; in mentem venīre (mittel; Alternative mens)'),
 'B1-L23-17':(['tenere'],'gehoert_zu war iūrāre (falsch); Alternative lacrima'),
 'B1-L24-09':(['procul'],'gehoert_zu war mūrus (falsch); Alternativen urbs, ā/ab'),
 'B2-L26-35':(['facere'],'gehoert_zu war spērāre (falsch); Alternative pax'),
 'B2-L27-11':(None,'rēs pūblica: Kandidaten res / publicus (gehoert_zu war fallere, falsch)',['res','publicus']),
 'B2-L27-26':(['habere'],'gehoert_zu war exilium (falsch); Alternative oratio'),
 'B2-L29-25':(None,'Beispielsatz "Amīcus mihi auxilium negat.": gehoert_zu war ubī, passt nicht erkennbar; Kandidaten negare / auxilium / ubi#konj',['negare','auxilium','ubi#konj']),
 'B2-L29-26':(['superare'],'gehoert_zu war ubī (falsch)'),
 'B2-L31-31':(['mos'],'gehoert_zu war carmen (falsch)'),
 'B2-L34-31':(['habere'],'gehoert_zu war prōvincia (falsch); mittel; Alternative consilium'),
 'B2-L34-32':(None,'homō dē plēbe: Kandidaten homo / plebs (gehoert_zu war prōvincia, falsch)',['homo','plebs']),
 'B2-L36-29':(None,'diēs noctēsque: Kandidaten dies / nox (gehoert_zu war apud, falsch)',['dies','nox']),
 'B2-L36-30':(None,'sub monte: Kandidaten sub / mons (gehoert_zu war apud, falsch)',['sub','mons']),
 'B2-L37-21':(['ubi#konj'],'gehoert_zu war cum (prīmum) (Geschwistereintrag); Kernwort ubī in der Bedeutung sobald'),
 'B2-L37-22':(['ut#wie'],'gehoert_zu war cum (prīmum) (Geschwistereintrag); Kernwort ut (m. Ind. Perf.) = sobald; mittel'),
 'B2-L37-37':(['dum'],'gehoert_zu war ventus (falsch); Alternative gerere'),
 'B2-L39-25':(['iterum'],'gehoert_zu war suprēmus (falsch)'),
 'B2-L40-17':(['vocare','dicere'],'gehoert_zu war ipse (falsch); Sammeleintrag mit zwei Verben'),
 'B2-L40-18':(['putare','ducere','habere'],'gehoert_zu war ipse (falsch); Sammeleintrag mit drei Verben'),
 'B2-L40-19':(['facere','reddere'],'gehoert_zu war ipse (falsch); Sammeleintrag mit zwei Verben'),
 'B2-L40-20':(['praestare'],'gehoert_zu war ipse (falsch)'),
 'B2-L42-10':(['dare'],'gehoert_zu war īgnōtus (falsch); Alternative crimen'),
 'B2-L42-21':(['deus'],'gehoert_zu war praeceps (falsch)'),
 'B2-L42-22':(['evenire'],'gehoert_zu war praeceps (falsch)'),
 'B2-L47-30':(['dicere'],'gehoert_zu war dēmōnstrāre (falsch); mittel; Alternative salus'),
 'B2-L47-31':(['fugere'],'gehoert_zu war dēmōnstrāre (falsch)'),
 'B2-L49-26':(None,'terrā marīque: Kandidaten terra / mare (gehoert_zu war sinus, falsch)',['terra','mare']),
 'B2-L50-18':(None,'in summō templō: Kandidaten summus / templum (gehoert_zu war cella, falsch)',['summus','templum']),
 'B2-L50-19':(['praestare'],'gehoert_zu war cella (falsch)'),
 'B3-L53-26':(['afferre'],'gehoert_zu war venēnum (falsch); Alternative vis'),
 'B3-L56-16':(['utinam'],'gehoert_zu utinam beibehalten; enthaelt zugleich velle/nolle (Konj. vellem/nōllem)'),
 'B3-L56-17':(['utinam'],'gehoert_zu utinam beibehalten; enthaelt zugleich velle/nolle (Konj. velim/nōlim)'),
 'B3-L57-29':(None,'vel etiam: Kandidaten vel / etiam (gehoert_zu war certus, falsch)',['vel','etiam']),
 'B3-L59-23':(['persuadere'],'gehoert_zu war captīvus (falsch)'),
 'B3-L61-21':(['animus'],'gehoert_zu war causā (falsch); mittel; Alternativen bonus, esse'),
}
