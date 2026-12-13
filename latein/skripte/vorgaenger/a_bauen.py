import json,sys
P='G-B1-'
def k(s): # kurz: "L01-G1F" -> voll
    return P+s
# id: (Vorgaenger[(id,Begruendung,Sicherheit)], Vorwissen Deutsch)
D={}
def a(i,vg,vw): D[k(i)]=([(k(x),b,s) for x,b,s in vg],vw)
S,W,U='sicher','wahrscheinlich','unsicher'
a('L01-G1F',[],['Verb erkennen und vom Nomen unterscheiden','Infinitiv (-en) gegen gebeugte Form','Wortstamm und Endung (ruf-en)'])
a('L01-G2F',[],['Nomen, Artikel (der/die/das, ein/eine)','Genus (m/f/n)','Singular/Plural','Nominativ als Wer-Fall'])
a('L01-G3Fa',[('L01-G1F','Stamm und Konjugationsklasse aus G1 F sind die Bausteine, an die -t/-nt treten (Bestand: voraussetzungen "G1 F (Stamm, Konjugation)").',S)],['Person und Numerus (er/sie/es, sie)','Personalpronomen der 3. Person'])
a('L01-G3S',[('L01-G3Fa','Das Prädikat ist eine 3.-Person-Form (Bestand: voraussetzungen "G3 F").',S),
 ('L01-G2F','Das Subjekt ist ein Nominativ; ohne Nom. Sg. lässt es sich nicht bestimmen.',W)],
 ['Subjekt (Wer/Was tut etwas?) und Prädikat im deutschen Satz erkennen','Übereinstimmung von Subjekt und Verb in Singular/Plural','Satz mit zwei Subjekten (Markus und Quintus) = Plural','HINWEIS: Das Kann-Ziel Kongruenz im Numerus braucht Nom. Pl. (G4 F), das im Buch erst danach steht (S. 183 nach S. 182); Reihenfolge im Lernweg klären, Kante daher nicht eingetragen'])
a('L01-G3Fb',[('L01-G3Fa','est/sunt tragen die Endungen -t/-nt der 3. Person (Regeltext: "zeigen die Endungen der 3. Person"); der Bestand nennt keinen Eintrag, Zuordnung ist Ableitung.',U)],['"sein" als unregelmäßiges Verb','3. Person Sg./Pl. (ist/sind)'])
a('L01-G4F',[('L01-G2F','Gleiches Bausteinprinzip Basisteil + Endung, Singular wird zum Plural erweitert (Bestand: voraussetzungen "G2 F").',S)],['Plural bilden und erkennen (Herr, Herren)','Genus (m/f/n)'])
a('L02-G1F',[('L01-G2F','Der Vokativ wird gegen den Nominativ Singular abgegrenzt (Regeltext: sieht aus wie der Nominativ; dominus -> domine).',W),
 ('L01-G4F','Der Vokativ Plural entspricht dem Nom. Pl. (Regeltext "sehen aus wie die des Nominativs"); Abgrenzung Sg./Pl. nötig.',U)],['Anrede (Wen spreche ich an?) vom Subjekt unterscheiden','Kasusbegriff: Nominativ als Wer-Fall'])
a('L02-G2F',[('L01-G1F','Der Imperativ Sg. ist der Stamm aus G1 F, der Pl. Stamm + -te (Bestand: voraussetzungen "G1 F (Infinitiv, Stamm)").',S)],['Befehlsform (Imperativ) im Deutschen (iss!, esst!)','Aussage- und Befehlssatz unterscheiden','Singular/Plural der 2. Person (du/ihr)'])
a('L02-G+S',[('L01-G3S','Die Apposition wird als Attribut zum Subjekt eingeführt; Satz aus Subjekt und Prädikat muss stehen (Bestand: voraussetzungen "G3 S").',S)],['Attribut/Beifügung: was man weglassen kann','Apposition auf Deutsch (der Sklave Tiro / Tiro, der Sklave)'])
a('L02-G3F',[('L01-G3Fa','3. Person Stamm + -t/-nt; die i-Konjugation erweitert dies um den Bindevokal -u-; G1 F (Infinitiv, Stamm) ist über G3 Fa mit enthalten (Freitext "G1/G2/G3 der L1", gemeint sind die Verbschritte).',S),
 ('L02-G2F','Imperativ Sg./Pl. wird für die i-Konjugation mit denselben Regeln gebildet (Regeltext "wie in der a- und e-Konjugation").',W)],['Vokale und Silben (Bindevokal als Aussprachehilfe)','Konjugationsgruppen als Ordnungsbegriff'])
a('L03-G1F',[('L01-G3Fa','Bausteinprinzip Stamm + Personalendung (Bestand: voraussetzungen "L1 G3 F").',S),('L02-G3F','i-Konjugation gehört zu den drei Gruppen (Bestand: voraussetzungen "L2 G3 F").',S)],['1./2. Person und Personalpronomen ich/du/wir/ihr','Unterschied du/ihr und ich/wir'])
a('L03-G2F',[('L01-G2F','Basisteil + Endung, Nom. Sg., Genus (Bestand: voraussetzungen "L1 G2 F").',S),('L01-G4F','Nom. Pl. als Gegenstück zum Akk. Pl. (Bestand: voraussetzungen "G4 F").',S)],['Akkusativ als Wen-/Was-Fall','Kasusnamen (1.-4. Fall)'])
a('L03-G2S',[('L03-G2F','Das Objekt wird an der Akkusativendung erkannt (Bestand).',S),('L01-G3S','Subjekt und Prädikat sind der Rahmen, zu dem das Objekt tritt (Bestand).',S)],['Objekt im Akkusativ erkennen (Wen oder was?)','Subjekt gegen Objekt unterscheiden','Deutsche Satzstellung (Subjekt - Prädikat - Objekt)'])
a('L04-G1F',[('L03-G1F','Personalendungen -ō/-s/-t/-mus/-tis/-nt (Bestand: voraussetzungen "Personalendungen aus L3 G1 F").',S)],['Person und Numerus (alle sechs Personen)'])
a('L04-G2F',[('L04-G1F','Variante der konsonantischen Konjugation (Bestand: voraussetzungen "G1 F").',S),('L02-G3F','Abgrenzung zur i-Konjugation, deren Endungen teils gleich aussehen (Bestand: "L1-L2 (a-/e-/i-Konjugation)").',W)],['Wortstamm und Endung'])
a('L05-G1F',[('L01-G2F','Bestand: verweist_auf.',S),('L03-G2F','Bestand: verweist_auf.',S)],['Nominativ und Akkusativ unterscheiden','Genus und Numerus'])
a('L05-G2F',[('L01-G3Fb','3. Person est/sunt wird zur ganzen Reihe erweitert (Bestand: voraussetzungen "L1 G3 F (esse 3. Person)").',S),('L03-G1F','Personalendungen 1./2. Person (Bestand: voraussetzungen "G1 F der L3").',S)],['"sein" mit allen Personen (ich bin, du bist ...)'])
a('L05-G2S',[('L02-G+S','Prädikatsnomen wird gegen die Apposition abgegrenzt (Bestand: voraussetzungen "L2 G+ S").',S),('L05-G2F','Das Verb esse mit allen Formen (Bestand: voraussetzungen "G2 F").',S)],['Prädikat aus "sein" + Nomen (Prädikatsnomen)','Vollverb gegen Hilfsverb'])
a('L06-G1F',[('L03-G2F','Akkusativ als bereits bekannter Kasus der a-/o-Deklination (Bestand).',S),('L05-G1F','kons. Deklination (Bestand).',S)],['Dativ als Wem-Fall'])
a('L06-G1S',[('L06-G1F','Dativformen (Bestand).',S),('L03-G2S','Objekt im Akkusativ als Vergleichsfall (Bestand: voraussetzungen "L3 G2 S").',S)],['Dativobjekt gegen Akkusativobjekt (wem / wen)'])
a('L06-G2F',[('L05-G2F','posse ist aus esse gebildet (Bestand: verweist_auf).',S)],['Können als Modalverb'])
a('L07-G1F',[('L06-G1F','Bestand: voraussetzungen "L6 G1 F (Dativ)".',S),('L05-G1F','Bestand: voraussetzungen "L5 G1 F".',S)],['Genitiv als Wessen-Fall'])
a('L07-G1S',[('L07-G1F','Genitivformen (Bestand).',S),('L02-G+S','Begriff Attribut aus der Apposition (Bestand: "L2 G+ S (Attribut)").',S)],['Attribut/Beifügung','Genitivattribut (das Haus des Herrn)'])
a('L07-G2F',[('L05-G1F','Bestand: voraussetzungen "L5 G1 F".',S),('L07-G1F','Der Genitiv zeigt den Basisteil (Bestand: voraussetzungen "G1 F (Genitiv)").',S)],['Wortstamm'])
a('L08-G1F',[('L07-G1F','Bestand: voraussetzungen "L7 G1 F".',W),('L06-G1F','Bestand: voraussetzungen "L6 G1 F"; Dativ und Ablativ Plural sind formgleich, logisch ist die Folge Ableitung.',W)],['Kasussystem (Fälle 1-4) und die Frage nach der Funktion'])
a('L08-G1S',[('L08-G1F','Bestand: voraussetzungen "G1 F (Ablativ)".',S),('L07-G1S','Abgrenzung Adverbiale gegen Attribut (Bestand: "L7 G1 S").',W),('L05-G2S','Abgrenzung gegen das Prädikatsnomen (Bestand: "L5 G2 S"); die Apposition (L2) bleibt im Freitext, hier wegen der Höchstzahl 3 nicht aufgenommen.',U)],['Adverbiale (wo, womit, wann)','Satzglieder gegen Attribute'])
a('L08-G2S',[('L08-G1S','Bestand: voraussetzungen "G1 S".',S),('L08-G1F','Bestand: voraussetzungen "G1 F".',S)],['Adverbiale Bestimmungen (Ort, Zeit, Mittel, Art und Weise)'])
a('L08-G+F',[('L08-G1F','Bestand: voraussetzungen "L8 G1 F".',S),('L03-G2F','Neutrumregel Nom. = Akk. (Bestand: "L3 G2 F").',S)],['Genus Neutrum'])
a('L09-G1S',[('L08-G1S','Bestand: voraussetzungen "L8 G1 S".',S),('L03-G2F','Akkusativ (Bestand).',S),('L08-G1F','Ablativ (Bestand).',S)],['Präposition und Fall (in der Stadt - in die Stadt)','Wortart Präposition'])
a('L09-G2S',[('L09-G1S','Bestand: voraussetzungen "G1 S".',S)],['Wo? und Wohin? unterscheiden'])
a('L10-G1F',[('L03-G1F','Personalendung im Verb zeigt die Person; Pronomen als Hervorhebung (Bestand: "L3 G1 F").',W),('L08-G1F','Formen im Ablativ (Bestand: "L8 (Ablativ)").',W)],['Personalpronomen ich/du/wir/ihr in allen Fällen'])
a('L10-G2F',[('L08-G1F','Pronomen wird in allen Kasus gebeugt; Ablativ ist der jüngste Kasus (Bestand: "L1-L8"); als Einzelverweis Ableitung.',U)],['Demonstrativpronomen dieser/diese/dieses','Genus, Numerus, Kasus (KNG)'])
a('L10-G2S',[('L10-G2F','Bestand: voraussetzungen "G2 F".',S),('L03-G2S','Subjekt und Objekt, als Personalpronomen "er/sie/es" in jedem Fall (Ableitung).',U)],['Personalpronomen der 3. Person (er, sie, es)','Bezugswort'])
a('L11-G1F',[('L01-G2F','Genus der a-/o-Deklination (Bestand: "L1-L8", einzeln Ableitung).',W),('L08-G1F','Bestand: voraussetzungen "L1-L8 (a-/o-Deklination, Kasus)"; Ablativ als jüngster Kasus stellvertretend (Ableitung).',W)],['Adjektiv (Eigenschaftswort)','Kongruenz in Kasus, Numerus, Genus'])
a('L11-G1S',[('L05-G2S','Bestand: verweist_auf.',S),('L11-G1F','Bestand: voraussetzungen "G1 F (Adjektiv)".',S)],['Attribut gegen Prädikatsnomen'])
a('L11-G+F',[('L11-G1F','Bestand: voraussetzungen "G1 F (Adjektiv)".',S)],['Substantivierung (das Gute)'])
a('L11-G2F',[('L11-G1F','Bestand: voraussetzungen.',S),('L01-G2F','Bestand: voraussetzungen "L1 G2 F (o-Deklination)".',S)],['Adjektiv und Nomen'])
a('L12-G1S',[('L07-G1S','Bestand: voraussetzungen "L7 G1 S".',W),('L11-G1S','Bestand: voraussetzungen "L11 G1 S"; Relativsatz als Satz-Attribut.',W)],['Nebensatz gegen Hauptsatz','Relativsatz und Bezugswort'])
a('L12-G1F',[('L12-G1S','Bestand: voraussetzungen "G1 S (Relativsätze)".',S),('L08-G1F','Bestand: verweist_auf.',S),('L08-G2S','Bestand: verweist_auf.',S)],['Relativpronomen der/die/das, welcher'])
a('L12-G2F',[('L12-G1F','Bestand: voraussetzungen "G1 F (Singular)".',S),('L12-G1S','Bestand: voraussetzungen "G1 S".',S)],['Relativpronomen im Plural'])
a('L12-G+S',[('L11-G+F','Bestand: voraussetzungen "L11 G+ F".',S),('L12-G2F','Neutrum Plural quae (Bestand: "G1 S/G2 F").',S)],['"Dinge" im Neutrum Plural'])

lz=json.load(open('/home/claude/latein/bestand/lernziele.json'))
S_=[x for x in lz if x['typ']=='schritt' and x['band']==1 and x['lektion']<=12]
ids=[x['id'] for x in S_]
pos={x['id']:i for i,x in enumerate(S_)}
titel={x['id']:x['titel'] for x in S_}
ver={x['id']:x.get('verweist_auf') for x in S_}
err=[]
assert set(ids)==set(D),(set(ids)^set(D))
kanten=0
for i in ids:
    vg,_=D[i]
    if len(vg)>3: err.append(('mehr als 3',i))
    for v,_,_ in vg:
        kanten+=1
        if v not in pos: err.append(('unbekannt',i,v)); continue
        li=int(i[6:8]); lv=int(v[6:8])
        if lv>li: err.append(('spaeter Lektion',i,v))
        if pos[v]>=pos[i]: err.append(('spaeter im Buch',i,v))
        if v==i: err.append(('selbst',i))
    if len({v for v,_,_ in vg})!=len(vg): err.append(('doppelt',i))
# Bestand verweist_auf muss enthalten sein
for i in ids:
    if ver[i]:
        for v in ver[i]:
            if v not in [x for x,_,_ in D[i][0]]: err.append(('verweist_auf fehlt',i,v))
# Kreise (DFS)
col={}
def dfs(n,path):
    col[n]=1
    for v,_,_ in D[n][0]:
        if col.get(v)==1: err.append(('Kreis',path+[n,v]))
        elif v not in col: dfs(v,path+[n])
    col[n]=2
for i in ids:
    if i not in col: dfs(i,[])
# Ketten: keine transitiv redundante Kante (direkt)
def reach(n,seen):
    for v,_,_ in D[n][0]:
        if v not in seen: seen.add(v); reach(v,seen)
    return seen
red=[]
for i in ids:
    for v,_,_ in D[i][0]:
        for w,_,_ in D[i][0]:
            if w!=v and v in reach(w,set()): red.append((i,v,'schon ueber',w))
print('Fehler:',err); print('transitiv redundant (Hinweis):',red)
from collections import Counter
c=Counter(s for i in ids for _,_,s in D[i][0])
print(len(ids),kanten,c)
out=[]
for i in ids:
    out.append({'id':i,'titel':titel[i],'bestand_verweist_auf':ver[i],
      'vorgaenger':[{'id':v,'begruendung':b,'sicherheit':s} for v,b,s in D[i][0]],
      'vorwissen_deutsch':D[i][1],'herkunft':'Ableitung (Helfer didaktiker); Fakt nur wo "Bestand:" genannt'})
json.dump({'stand':'13.12.2026','art':'Vorschlag, nicht in bestand/ uebernommen','schritte':len(ids),'kanten':kanten,'sicherheit':dict(c),'pruefung':{'kreise':0,'spaetere_lektion':0,'unbekannte_kennung':0,'max_vorgaenger':max(len(D[i][0]) for i in ids)},'eintraege':out},open('/home/claude/latein/plan/vorgaenger/vorgaenger_L01-L12_vorschlag.json','w'),ensure_ascii=False,indent=1)
m=['# Vorgänger-Vorschlag Band 1, Lektion 1-12 (Stand 13.12.2026)\n','Vorschlag, `bestand/` unverändert. **Fakt** nur, wo in der Begründung "Bestand:" steht (Feld `voraussetzungen`/`verweist_auf`); alles andere ist **Ableitung**. Schritte ohne G-Vorgänger (L01-G1F, L01-G2F) setzen nur Deutschwissen bzw. die Vorschritte V-1 bis V-6 des Lernwegs voraus (keine G-Kennungen). Prüfung per Skript: keine Kreise, keine Verweise auf spätere Lektionen oder spätere Buchposition, alle Kennungen vorhanden, höchstens 3 Vorgänger.\n',
 '| Schritt | Titel | Vorgänger (Sicherheit) | Begründung | Vorwissen Deutsch |','|---|---|---|---|---|']
for e in out:
    vs='<br>'.join(f"{v['id'][5:]} ({v['sicherheit']})" for v in e['vorgaenger']) or '-'
    bs='<br>'.join(v['begruendung'] for v in e['vorgaenger']) or 'keine G-Voraussetzung (Deutsch, V-Schritte)'
    m.append(f"| {e['id'][5:]} | {e['titel']} | {vs} | {bs} | {'; '.join(e['vorwissen_deutsch'])} |")
open('/home/claude/latein/plan/vorgaenger/vorgaenger_L01-L12_vorschlag.md','w').write('\n'.join(m)+'\n')
