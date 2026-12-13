import json,re,sys,collections
sys.path.insert(0,'/home/claude/skripte/feinarbeit11')
d=json.load(open('/home/claude/latein/bestand/lernziele.json'))
G=[e for e in d if e['typ']=='schritt']; B={e['id']:e for e in G}
PAT=[('S.<Zahl>',r'\bS\.\s?\d+'),('Seite <Zahl>',r'\bSeite\s+\d+'),('Ü<Zahl>',r'Ü\s?\d+'),('Üb',r'\bÜb(?![a-zäöüß])\s?\d*[a-z]?'),
('T<Zahl>',r'\bT\s?\d+(\.\d+)?'),('Kasten',r'Kasten'),('Tabelle',r'[Tt]abelle'),('siehe Tabelle',r'siehe\s+Tabelle'),
('L<Zahl> G',r'\bL\s?\d+(\s?G|\s+und\s+L\d+)'),('siehe G<Zahl>',r'siehe\s+G\d'),('Formen-Verweis',r'(?i:siehe|unter|vgl\.)\s+(auch\s+)?(unter\s+)?Formen'),
('Grafik/Bild',r'Grafik|\bBild\b'),('Randhinweis/-merksatz',r'Randhinweis|Randmerksatz'),('Buch',r'im Buch'),('Geschafft-Bezug',r'Geschafft!?\s*\(S\.|Geschafft!?-Kasten|Geschafft!\)')]
ABK={'z','d','B','Pl','Sg','Akk','Nom','Gen','Dat','Abl','kons','vgl','u','a','bzw','usw','od','m','f','n','Inf','Pers','Nr','S','ggf','Pron','Konj','Ind','P'}
def spans(t):
    out=[];start=0
    for m in re.finditer(r'[.!?]["“”)]*\s+',t):
        tok=re.findall(r'(\S+)$',t[:m.start()+1])[0].rstrip('.!?').lstrip('(„"')
        nxt=t[m.end():m.end()+1]
        if m.group()[0]=='.' and (tok in ABK or len(tok)<=1 or tok.isdigit()) and not t[m.end():].startswith('Geschafft'): continue
        if not (nxt.isupper() or nxt in '„"–(' ): continue
        if nxt=='(' and tok=='Geschafft': continue
        out.append((start,m.end())); start=m.end()
    if start<len(t): out.append((start,len(t)))
    return out
def orte(e):
    yield 'regel',e['regel']
    for t in e.get('teilkarten') or []: yield 'teilkarte #%d'%t['nr'],t['text']
# Ersetzungen: (id, alt, neu, art, verweist_auf, hinweis)
Ue='uebung_gestrichen'
E=[
('G-B1-L01-G3Fa','(in den Tabellen als sede-t und sede-nt)','(in den Formen als sede-t und sede-nt geschrieben)','tabelle_zu_formen',[],''),
('G-B1-L03-G2S',' (L3 Ü7)','',Ue,[],''),
('G-B1-L05-G1F',' (L1 G2 F):',':','schrittverweis',['G-B1-L01-G2F'],'wie bei a- und o-Deklination bleibt im Satz'),
('G-B1-L05-G1F',' (L3 G2 F)','','schrittverweis',['G-B1-L03-G2F'],''),
('G-B1-L05-G2F',' (L5 Üb7b)','',Ue,[],''),
('G-B1-L06-G1S',' (L6 Ü4)','',Ue,[],''),
('G-B1-L06-G1S',' (S.193 oben)','','seite_gestrichen',[],''),
('G-B1-L06-G2F','die Formen von esse (L5 G2 F) an','die Formen von esse an','schrittverweis',['G-B1-L05-G2F'],''),
('G-B1-L08-G2S','Der zweite Geschafft!-Kasten (S.199) zählt alle sechs Kasus des Lateinischen auf:','Die sechs Kasus des Lateinischen im Überblick:','kasten_ersetzt',[],'Formen-Feld "Die sechs Kasus (Geschafft!)" ist gefüllt'),
('G-B1-L09-G1S',' (L9 Üb1)','',Ue,[],''),
('G-B1-L10-G1F','nicht in der Tabelle.','nicht in den Formen.','tabelle_zu_formen',[],''),
('G-B1-L10-G2S','Drei Fälle (L10 Ü6):','Drei Beispiele:',Ue,[],'Beispiele stehen im Satz selbst'),
('G-B1-L11-G1F','; L11 Ü2, Ü3)',')',Ue,[],''),
('G-B1-L11-G1F',' (L11 Ü4c)','',Ue,[],''),
('G-B1-L11-G1S','Genau wie ein Substantiv (L5 G2 S Geschafft!) kann','Genau wie ein Substantiv kann','schrittverweis',['G-B1-L05-G2S'],''),
('G-B1-L11-G+F','; das heißt Substantivierung des Adjektivs (L11 Üb5).','; das heißt Substantivierung des Adjektivs.',Ue,[],'Beispiel fehlt (Regeltext ohne Beispiel; Buchbeispiele nennen nur bonum, bonī, bona ohne Übersetzung; Formen-Feld "Substantivierung" ist gefüllt)'),
('G-B1-L12-G1F',' (L8 G1 F, G2 S);',';','schrittverweis',['G-B1-L08-G1F','G-B1-L08-G2S'],''),
('G-B1-L12-G2F','mehrdeutig (L12 Ü7):','mehrdeutig:',Ue,[],''),
('G-B1-L12-G+S',' (siehe L11 G+ F):',':','schrittverweis',['G-B1-L11-G+F'],''),
('G-B1-L12-G+S',' (L12 Ü7)','',Ue,[],''),
('G-B1-L14-G1F','(siehe Tabellen)','(siehe Formen)','tabelle_zu_formen',[],'Formen-Feld ist gefüllt'),
('G-B1-L14-G2S',' (L14 Ü5)','',Ue,[],''),
('G-B1-L15-G1F',' (L13 G1 F, G2 F)','','schrittverweis',['G-B1-L13-G1F','G-B1-L13-G2F'],''),
('G-B1-L16-G1F',' (siehe L13 und L15, jeweils G1 und G2)','','schrittverweis',['G-B1-L13-G1F','G-B1-L13-G2F','G-B1-L15-G1F','G-B1-L15-G2F'],'vom Muster "L<Zahl> G" zunächst nicht erfasst (Form "L13 und L15, jeweils G1 und G2")'),
('G-B1-L16-G1S',' (L16 Ü7b)','',Ue,[],''),
('G-B1-L18-G1F',' (zu den Perfektstämmen siehe L15 G1 F, G2 F; L14 G2 F; L13 G1 F, G2 F)',' (den Perfektstamm kennst du aus den bisherigen Perfektbildungen)','schrittverweis',['G-B1-L15-G1F','G-B1-L15-G2F','G-B1-L14-G2F','G-B1-L13-G1F','G-B1-L13-G2F'],''),
('G-B1-L18-G1S','Geschafft! (S.219):','Geschafft!:','seite_gestrichen',[],''),
('G-B1-L18-G1S',' (L18 Ü4)','',Ue,[],''),
('G-B1-L19-G2F','Anschließend zeigt eine Tabelle die Zahlen','Die Formen zeigen die Zahlen','tabelle_zu_formen',[],'Formen-Feld "Zahlen 1–12" ist gefüllt'),
('G-B1-L20-G2S',' (L10 G2 S; S.225)','','schrittverweis',['G-B1-L10-G2S'],''),
('G-B1-L20-G3S','Auch im AcI (L17 G1 S) wird','Auch im AcI wird','schrittverweis',['G-B1-L17-G1S'],''),
('G-B1-L20-G3S',' (L20 Ü6, 7)','',Ue,[],''),
('G-B1-L21-G2F',' (im Buch ohne Längenzeichen gedruckt)',' (ohne Längenzeichen geschrieben)','buchverweis',[],'Zweifelsfall: "im Buch" ist kein Auftragsmuster; sinngleiche Umformulierung vorgeschlagen'),
('G-B1-L21-G2F',' (L21 Ü3)','',Ue,[],''),
('G-B1-L22-G1S',' (L22 Ü3)','',Ue,[],''),
('G-B1-L24-G2F','(siehe Tabelle)','(siehe Formen)','tabelle_zu_formen',[],'Formen-Feld ist gefüllt'),
('G-B3-L51-G1F','Randmerksatz:','Merke:','randhinweis_ersetzt',[],''),
('G-B3-L52-G1F','(siehe Tabellen)','(siehe Formen)','tabelle_zu_formen',[],'Formen-Feld ist gefüllt'),
('G-B3-L52-G1F',' (vgl. L51 G1 S)','','schrittverweis',['G-B3-L51-G1S'],''),
('G-B3-L52-G2S','Geschafft! (S.140): Die Rubrik fasst','Geschafft!: Die Übersicht fasst','seite_gestrichen',[],'Formen-Feld "Funktionen des Ablativs (Geschafft!)" ist gefüllt'),
('G-B3-L54-G1S','Eine Tabelle stellt alle Infinitive des Lateinischen mit ihren Zeitverhältnissen im AcI zusammen (L54 Ü3).','Die Formen stellen alle Infinitive des Lateinischen mit ihren Zeitverhältnissen im AcI zusammen.','tabelle_zu_formen+uebung_gestrichen',[],'Formen-Feld "Infinitive und Zeitverhältnis im AcI (Geschafft!)" ist gefüllt'),
('G-B3-L54-G3S',' (L54 Ü6)','',Ue,[],''),
('G-B3-L54-G3S','In der Tabelle siehst du,','In den Formen siehst du,','tabelle_zu_formen',[],'Formen-Feld "Consecutio temporum (Geschafft!)" ist gefüllt'),
('G-B3-L55-G2S',' (L55 Ü5, Ü6)','',Ue,[],''),
('G-B3-L57-G1S',' (L57 Ü4b)','',Ue,[],''),
('G-B3-L57-G1S','Geschafft! (S.150):','Geschafft!:','seite_gestrichen',[],''),
('G-B3-L57-G2F',' (T3.4)','','tabellenkennung_gestrichen',[],'T3.4 ist eine Tabelle im Buch; Zuordnung zu einem Schritt nicht eindeutig (Interrogativpronomina: G-B2-L47-G1S/G1F), daher kein verweist_auf'),
('G-B3-L57-G2F','; T3.5)',')','tabellenkennung_gestrichen',[],'T3.5: Zuordnung nicht eindeutig'),
('G-B3-L57-G2F',' (L57 Ü7d)','',Ue,[],''),
('G-B3-L59-G1F','mit (L59 Ü3b):','mit:',Ue,[],''),
('G-B3-L60-G2F',' (T3.4)','','tabellenkennung_gestrichen',[],'T3.4 ist eine Tabelle im Buch (Relativpronomen quī, quae, quod); Zuordnung nicht eindeutig'),
('G-B3-L60-G2S','(Mehr Beispiele stehen auf Seite 156, siehe G2 F.)','Beispiel: Quīdam vir sē Chrīstiānum esse cōnfitētur.','seite_ersetzt',['G-B3-L60-G2F'],'Beispielsatz aus Buchbeispielen dieses Schritts; vom Muster "S.<Zahl>" zunächst nicht erfasst (Form "Seite 156, siehe G2 F"); Übersetzung im Bestand nicht vorhanden'),
('G-B3-L61-G1S','; L61 Ü5a)',')',Ue,[],''),
('G-B3-L62-WHS','Die Tabelle zeigt für jeden Kasus','Die Formen zeigen für jeden Kasus','tabelle_zu_formen',[],'Formen-Feld "Verwendung des Gerundiums" ist gefüllt'),
('G-B3-L66-G1F',' (T3.4)','','tabellenkennung_gestrichen',[],'T3.4: Zuordnung nicht eindeutig'),
('G-B2-L27-G1F','Die Tabellen stehen unter Formen.','Siehe Formen.','tabelle_zu_formen',[],'Formen-Feld ist gefüllt'),
('G-B2-L28-G1F','Die Tabellen stehen unter Formen.','Siehe Formen.','tabelle_zu_formen',[],'Formen-Feld ist gefüllt'),
('G-B2-L30-G2F','Die Beispieltabellen stehen unter Formen.','Beispiele siehe Formen.','tabelle_zu_formen',[],'Formen-Feld ist gefüllt'),
('G-B2-L33-G1F','Die Tabellen stehen unter Formen.','Siehe Formen.','tabelle_zu_formen',[],'Formen-Feld ist gefüllt'),
('G-B2-L40-G1F','Die Tabellen stehen unter Formen.','Siehe Formen.','tabelle_zu_formen',[],'Formen-Feld ist gefüllt'),
('G-B2-L41-G1F','Die Tabellen stehen unter Formen.','Siehe Formen.','tabelle_zu_formen',[],'Formen-Feld ist gefüllt'),
('G-B2-L43-WHS','Die Tabelle unter Formen ordnet jeder','Die Formen ordnen jeder','tabelle_zu_formen',[],'Formen-Feld ist gefüllt'),
('G-B2-L44-GESCHAFFT','Die Tabelle steht unter Formen.','Siehe Formen.','tabelle_zu_formen',[],'Formen-Feld ist gefüllt'),
('G-B2-L45-GESCHAFFT','Die Tabellen stehen unter Formen.','Siehe Formen.','tabelle_zu_formen',[],'Formen-Feld ist gefüllt'),
]
FALSCH=[('G-B1-L23-G1F','Als Bild:')]
def anwenden(t,edits):
    for a,n in edits:
        t=t.replace(a,n)
    return t
def baue():
    recs=[];neu={}  # neu[(id,ort)] = neuer Text
    for e in G:
        eds=[x for x in E if x[0]==e['id']]
        for ort,t in orte(e):
            used=[x for x in eds if x[1] in t]
            nt=t
            groups=collections.OrderedDict()
            for x in used:
                p=t.index(x[1])
                for s,en in spans(t):
                    if s<=p<en: groups.setdefault((s,en),[]).append(x)
            for (s,en),xs in groups.items():
                alt=t[s:en]; n=anwenden(alt,[(x[1],x[2]) for x in xs])
                va=[]; 
                for x in xs:
                    for v in x[4]:
                        if v not in va: va.append(v)
                hin=[x[5] for x in xs if x[5]]
                art='+'.join(dict.fromkeys(x[3] for x in xs))
                if re.search(r'uebung|seite_gestr',art) and not (e['buchbeispiele'] or []) and 'Beispiel fehlt' not in ' '.join(hin):
                    hin.append('Beispiel fehlt')
                recs.append(dict(id=e['id'],ort=ort,satz_alt=alt.strip(),satz_neu=n.strip(),art=art,verweist_auf=va,hinweis='; '.join(hin)))
            nt=anwenden(t,[(x[1],x[2]) for x in used]); neu[(e['id'],ort)]=nt
        for fid,fa in FALSCH:
            if fid==e['id']:
                for ort,t in orte(e):
                    for s,en in spans(t):
                        if fa in t[s:en]: recs.append(dict(id=e['id'],ort=ort,satz_alt=t[s:en].strip(),satz_neu=t[s:en].strip(),art='falsch_treffer',verweist_auf=[],hinweis='"Als Bild" beschreibt ein Merkbild (a-Kamel), kein Buchverweis; unverändert'))
    return recs,neu
def formen_verweis():
    out=[]
    for e in G:
        for ort,t in orte(e):
            for s,en in spans(t):
                sa=t[s:en]
                if re.search(PAT[10][1],sa) and not any(x[0]==e['id'] and x[1] in sa for x in E):
                    out.append(dict(id=e['id'],ort=ort,satz_alt=sa.strip(),satz_neu=sa.strip(),art='formen_verweis_bleibt' if e['formen'] else 'formen_verweis_ohne_formen',verweist_auf=[],hinweis='Formen-Feld gefüllt ('+str(len(e['formen']))+' Tabellen): Verweis stimmt, bleibt' if e['formen'] else 'Formen-Feld LEER: Verweis läuft ins Leere'))
    return out
if __name__=='__main__':
    recs,neu=baue(); fv=formen_verweis()
    # Nachweis, dass alle Ersetzungen gegriffen haben
    print('unbenutzte Ersetzungen:',[x[:2] for x in E if not any(x[1] in t for e in G if e['id']==x[0] for _,t in orte(e))])
    allr=recs+fv
    json.dump(allr,open('/home/claude/ergebnisse/feinarbeit11/verweise_ersatz.json','w'),ensure_ascii=False,indent=1)
    json.dump({'%s|%s'%k:v for k,v in neu.items() if v!=dict(orte(B[k[0]])).get(k[1])},open('/tmp/neu_texte.json','w'),ensure_ascii=False)
    print(len(recs),len(fv))
    for r in recs: print(r['id'],r['ort'],'|',r['satz_alt'][:110],'=>',r['satz_neu'][:110],'|',r['art'],r['verweist_auf'])
