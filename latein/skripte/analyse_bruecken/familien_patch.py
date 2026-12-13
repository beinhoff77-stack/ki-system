from familien_def import FAM as _F
FAM=[[n,list(ids),no] for n,ids,no in _F]
def fam(name):
    for f in FAM:
        if f[0].startswith(name): return f
    raise KeyError(name)
def add(name,ids,note=None):
    f=fam(name)
    for i in ids:
        if i not in f[1]: f[1].append(i)
    if note: f[2]=(f[2]+'; ' if f[2] else '')+note
def drop(name):
    FAM[:]=[f for f in FAM if not f[0].startswith(name)]
def new(name,ids,note=''):
    FAM.append([name,ids,note])
def remove_ids(name,ids):
    f=fam(name); f[1]=[i for i in f[1] if i not in ids]

# Bereinigungen
remove_ids("vertere",[545])          # animadvertere nur bei animus
remove_ids("super",[955])            # superesse nur bei esse
remove_ids("dūcere",[941]); new("aqua (Wasser)",[30,941],"aquaeductus=aqua+ductus (gehört auch zu dūcere)")
drop("portāre"); drop("hortus"); drop("inter (zwischen)")
drop("exercēre"); drop("supplex"); drop("timēre / metuere")
new("timēre (fürchten)",[78,203],"")
fam("scīre / nōscere")[0]="scīre (wissen)"
fam("ante / post")[0]="post (nach)"; remove_ids("post (nach)",[433,339]); new("ante (vor)",[433,339],"anteā")
# Ergänzungen aus Kandidatenlauf
add("vertere",[1172,1132],"advertere→adversus, contrā+vertere→contrōversia")
add("angustus",[],None) if False else None
new("angustus (eng)",[791,1257],"angustiae")
add("cēdere",[36],"cessāre=Intensivbildung zu cēdere")
new("scandere (steigen)",[256,655],"dēscendere=dē+scandere, ascendere=ad+scandere")
new("citāre (in Bewegung setzen)",[539,953,1210,1021],"excitāre, incitāre, recitāre, citō (schnell)")
add("mittere",[752],"committere")
add("dīcere",[721],"condiciō=con+dīcere (verabreden)")
new("prehendere (ergreifen)",[154,280,594],"comprehendere, reprehendere, praeda (=prae+hendere)")
new("tendere (spannen)",[713,807,716],"contendere=con+tendere, temptāre=Intensivbildung")
new("templum (Tempel)",[75,1252],"contemplārī=con+templārī")
add("tenēre",[1217],"contentus=con+tentus ('in sich gehalten', zufrieden)")
add("valēre",[1012],"convalēscere=con+valēscere")
add("crēscere",[172],"recreāre=re+creāre")
add("currere",[653],"currus")
add("causa",[1063],"recūsāre=re+causa")
new("sīdus (Stern)",[1183,695],"dēsīderāre=dē+sīdus (Einschätzung)")
new("putāre (meinen)",[352,935],"disputāre=dis+putāre")
new("arcēre (abhalten)",[1135,932,163,461,641],"coërcēre=co+arcēre, exercēre=ex+arcēre (Einschätzung), exercitus, arx (Einschätzung)")
add("facere",[1053,372,1080],"dēficere=dē+facere, profectō=prō+factō, proficīscī=prō+facere (Einschätzung)")
new("fīlius (Sohn)",[98,473],"fīlia")
new("forma (Form)",[596,1226],"fōrmāre")
new("gladius (Schwert)",[159,102],"gladiātor")
new("homō (Mensch)",[325,820,424],"hūmānus, nēmō=ne+homō")
new("pēs (Fuß)",[785,689],"impedīre=in+pēs ('in die Fußfessel')")
new("probus (anständig)",[936,871,895],"improbus=in+probus, probāre")
add("capere",[1150,603],"inceptum, occupāre=ob+capere")
new("inde (von dort)",[1003,788,738],"deinde, proinde")
new("intrā (innerhalb)",[48,516],"intrāre")
add("vidēre",[1207],"invidia=in+vidēre ('scheel ansehen')")
new("liber (Buch)",[560,1114],"libellus (kleines Buch) - NICHT zu līber (frei)")
new("licet (es ist erlaubt)",[169,1057],"pollicērī (Einschätzung)")
add("māgnus",[496],"magistrātus")
new("manēre (bleiben)",[750,722],"remanēre")
new("manus (Hand)",[462,863],"manifestus (=manu+festus, 'handgreiflich')")
new("mora (Verzögerung)",[662,1127],"morārī")
new("necesse",[407,976],"necessārius")
add("opus (Werk)",[731],"opus est")
new("parēre (gehorchen / erscheinen)",[35,1010],"apparēre (Einschätzung)")
add("parāre",[],None) if False else None
new("parāre (bereiten)",[254,34,538,540],"imperāre=in+parāre ('vorbereiten lassen')")
remove_ids("imperāre",[34,538,540])
drop("imperāre")
new("parĕre (gebären)",[503,212,766,648],"parentēs, reperīre=re+parīre (finden), comperīre")
new("suādēre (raten)",[1123,753],"persuādēre=per+suādēre")
new("philosophia",[1177,1178,1222],"")
new("placēre (gefallen)",[290,903],"placidus")
new("prīvāre (berauben)",[729,1254],"proprius (Einschätzung)")
add("prope",[783],"propter")
new("pulcher (schön)",[238,1261],"pulchritūdō")
new("quam (als, wie)",[284,449,1229,1147,1169],"quamquam, quamvīs, quamobrem, quasi")
new("quidem",[384,860,387],"equidem, nē … quidem")
new("numquam (niemals)",[481,926,1192],"umquam, nōnnumquam")
new("humus (Erde)",[809,1064],"humum")
new("spondēre (geloben)",[52,757],"respondēre=re+spondēre, sponte meā")
add("sentīre",[1218],"sententia")
add("specere",[129,450],"exspectāre, auspicium (=avis+specere)")
add("stāre",[1034],"dēstināre=dē+stāre") if False else None
add("stāre / sistere",[1034],"dēstināre=dē+stāre")
add("īre",[45],"subitō (=subīre, 'plötzlich')")
add("sedēre",[1122],"praesidium=prae+sedēre")
add("sūmere",[80,137],"emere ('sub+emere' → sūmere), praemium=prae+emere ('Herausgenommenes')")
fam("sūmere")[0]="sūmere / emere (nehmen)"
add("ōrāre",[737],"ōs (Mund)")
add("tuērī",[631],"tūtus")
add("velle",[1233],"voluptās (Einschätzung)")
add("esse",[1164],"praesēns=prae+esse")
new("caput (Kopf)",[391,780],"praeceps=prae+caput")
add("fātum",[],None) if False else None
new("tribus (Stamm, Bezirk)",[626,627],"tribūnus, tribuere (=zuteilen)")
new("venēnum / venus",[965,1095],"venerārī (Einschätzung)")
new("aurum (Gold)",[623,355],"aureus")
add("memor",[382],"mēns gehört zur gleichen Wurzel *men- wie monēre")
add("monēre",[],"gleiche Wurzel *men- wie memor, mēns")
new("Korrelative (tot–quot, tantus–quantus, tālis–quālis)",[847,1185,1066,943,637,751,907,1186],"Musterreihe: tot/quot, totiēns/quotiēns, tantus/quantus, tālis/quālis")
new("tam (so)",[298,225,1110,63,762],"tamen, tamquam, tandem, tantum")
new("Ortsadverbien (Musterreihe)",[12,311,1264,760,20,413,1247,10,537,132,963,412],"hīc/hūc/hinc, ibi, unde, ubī, quō, eō, adhūc … (Frage- und Antwortreihe)")
new("Demonstrativa (hic, ille, iste, is, īdem, ipse)",[505,506,832,217,754,734],"Musterreihe")
new("Possessiva (meus, tuus, suus, noster, vester)",[399,401,403,402,400],"Musterreihe")
new("sī (wenn)",[93,514,1231],"nisī, sīve")
new("et (und)",[8,19,1112],"etiam, etsī")
new("nōn (nicht)",[11,128,289],"nōndum, nōnne")
new("nam (denn)",[18,759],"namque")
new("ut",[219,693,1018],"utinam")
new("itaque",[255,223],"ita, itaque")
# -eā-Reihe
new("Adverbien auf -eā (Präposition + eā)",[339,480,371,410],"anteā, posteā, intereā, praetereā")
new("iubēre (befehlen)",[348,975],"iussū")
# Aufräumen: Familiengröße >= 2
FAM[:]=[f for f in FAM if len(f[1])>=2]
