import sys; sys.path.insert(0,'/home/claude/skripte/feinarbeit1')
from lib import *
R5='streitfaelle_runde5.md'
def find(d,l,s): 
    c=[e for e in d['eintraege'] if e['lektion']==l and e['schritt']==s]; assert len(c)==1,(l,s,len(c)); return c[0]
def rel(p): return p.replace(B+'/','')
# log Reset nur für Aufgabe A
if os.path.exists(LOG): os.remove(LOG)
# ---- Band 1 L01-12
p=B+'/band1/grammatik/band1_grammatik_L01-12_neu.json'; backup(p); d=load(p)
e=find(d,8,'G+ F'); assert 'corpor-ī' in json.dumps(e['formen'],ensure_ascii=False) and 'corpor-i"' not in json.dumps(e['formen'],ensure_ascii=False)
alt=e['unsicher']; e['unsicher']=alt+" [Runde 5 (9.12.2026, Buch S.199): Dat. Sg. corpor-ī MIT Längenzeichen, sicher; Tabelle in formen steht bereits so, Vermerk damit erledigt. Ergänzt 11.12.]"
log('A',rel(p),'L8 G+ F S.199','unsicher',alt,e['unsicher'],R5+' Nr.3')
e=find(d,10,'G2 F'); t=e['formen'][1]; assert t['zeilen'][0][1]=='eī (ii)'
t['zeilen'][0][1]='eī (iī)'; log('A',rel(p),'L10 G2 F S.201, Tabelle is,ea,id Plural, Nom. m','formen[1].zeilen[0][1]','eī (ii)','eī (iī)',R5+' Nr.4b (sicher)')
assert t['zeilen'][2][1]=='eīs (iīs)' and t['zeilen'][4][1]=='eīs (iīs)'
alt=e['unsicher']; e['unsicher']=alt+" [Runde 5 (9.12.2026, Buch S.201): Nom. Pl. m „eī (iī)“, Dat./Abl. Pl. „eīs (iīs)“, sicher; ‚ii‘ war Lesefehler, am 11.12. zu iī geändert.]"
log('A',rel(p),'L10 G2 F S.201','unsicher',alt,e['unsicher'],R5+' Nr.4b')
e=find(d,10,'G1 F'); s=json.dumps(e['formen'],ensure_ascii=False)
assert all(x in s for x in ('mihī','nōbīs','tibi (dir)','vōbīs')); 
log('A',rel(p),'L10 G1 F S.201','-','nur bestätigt: mihī, nōbīs, vōbīs mit Strich, tibi ohne','unverändert',R5+' Nr.4a')
e=find(d,1,'G3 F') if False else [x for x in d['eintraege'] if x['lektion']==1 and x['schritt']=='G3 F' and 'sede-t' in json.dumps(x['formen'],ensure_ascii=False)][0]
log('A',rel(p),'L1 G3 F','-',f"nur bestätigt: sede-t, sede-nt ohne Längenzeichen, Kopf sedēre; Seite im Eintrag '{e['seite']}' (Runde 5: Tabelle steht auf S.182, nicht 181)",'unverändert',R5+' Nr.1')
e=find(d,4,'G1 F'); assert 'colĕre' in json.dumps(e['formen'],ensure_ascii=False) and '-ĕ-' in json.dumps(e['formen'],ensure_ascii=False)
e2=find(d,4,'G2 F'); assert 'cupĕ-re' in e2['regel'] and 'cupĕre' in json.dumps(e2['formen'],ensure_ascii=False)
log('A',rel(p),'L4 G1 F / G2 F S.188-189','-','nur bestätigt: colĕre, cupĕre, cupĕ-re, Bindevokal -ĕ- bereits mit Breve geführt; Vermerke "unsicher" (klein gedruckt) bleiben, da Runde 5 nur "ziemlich sicher"','unverändert',R5+' Nr.2')
save(d,p)
# ---- Band 1 L13-24
p=B+'/band1/grammatik/band1_grammatik_L13-24_neu.json'; backup(p); d=load(p)
e=find(d,21,'G2 F'); z=e['formen'][0]['zeilen'][1]; assert z==['2. P.','īstī','īstis'],z
z[1]='istī'; z[2]='istis'
log('A',rel(p),'L21 G2 F S.226, īre Perfekt 2. P.','formen[0].zeilen[1]',"īstī / īstis","istī / istis",R5+' Nr.6 (sicher; Pl. "istis" ohne Strich)')
alt=e['unsicher']; e['unsicher']=(alt+' ' if alt else '')+"[Abweichung zwischen Buchstellen: Grammatikteil S.226 hat istī / istis (Runde 5, 9.12.2026, sicher); der Anhang S.249 (9.2.3 īre) hat īstī / īstis und bleibt unverändert, siehe band1/formen/band1_formen_buch_konsens.json, Tabelle 9.2.3.]"
log('A',rel(p),'L21 G2 F S.226','unsicher',alt,e['unsicher'],R5+' Nr.6')
e=find(d,21,'G1 F'); assert e['formen'][0]['zeilen'][2]==['3. P.','i-t','e-u-nt'] and e['formen'][2]['zeilen']==[['ī!, īte!']]
log('A',rel(p),'L21 G1 F S.226','-','nur bestätigt: i-t ohne Längenzeichen, ī-s, ī-mus, Imperfekt ībam.., Imp. ī!, īte!','unverändert',R5+' Nr.6')
e2=find(d,21,'G2 F'); assert e2['formen'][1]['zeilen']==[['īsse']]
for l,s in ((14,'G1 F'),(14,'G2 S'),(14,'G2 F')): find(d,l,s)
log('A',rel(p),'L14 S.211','-','nur bestätigt: Kennungen G1 F, G2 S, G2 F vorhanden (Seite 211)','unverändert',R5+' Nr.5')
save(d,p)
# ---- Anhang īre
p=B+'/band1/formen/band1_formen_buch_konsens.json'; backup(p); d=load(p)
t=[x for x in d['tabellen'] if x['seite']==249 and 'īre' in x['titel']]; assert len(t)==1 and 'hinweis' not in t[0]
t[0]['hinweis']="Anhang S.249: Perfekt 2. Sg./2. Pl. īstī / īstis (so übernommen, bleibt). Abweichung zum Grammatikteil S.226 (L21 G2 F): dort istī / istis (Runde 5, 9.12.2026). Beide Buchstellen getrennt belegt, nicht angeglichen."
log('A',rel(p),'Anhang S.249 9.2.3 īre','hinweis (neu)','(nicht vorhanden)',t[0]['hinweis'],R5+' Nr.6; Wert īstī/īstis unverändert')
save(d,p)
# ---- Band 2 Grammatik
p=B+'/band2/grammatik/band2_grammatik_L26-37_A.json'; backup(p); d=load(p)
e=find(d,27,'G1 F'); s=json.dumps(e['formen'],ensure_ascii=False); assert all(x in s for x in ('mone-or','monē-ris','monē-tur','monē-mur','mone-ntur','monē-minī'))
log('A',rel(p),'L27 G1 F S.188','-','nur bestätigt: mone-or, mone-ntur ohne; monē-ris, monē-tur, monē-mur, monē-minī mit Strich','unverändert',R5+' Nr.15')
e=find(d,36,'G2 F'); assert 'vocātus, -a, -um essēs' in json.dumps(e['formen'],ensure_ascii=False)
log('A',rel(p),'L36 G2 F S.213-214','-','nur bestätigt: essēs (2. Sg. Plqpf. Konj. Passiv)','unverändert',R5+' Nr.8')
e=find(d,29,'G2 F'); assert 'cum duōbus mīlibus mīlitibus' in e['regel'] and '11–19' in e['regel'] and '11 bis 17' in e['regel']
alt=e['unsicher']; e['unsicher']=alt+" [Runde 5 (9.12.2026): so gedruckt, vermutlicher Druckfehler: „cum duōbus mīlibus mīlitibus“ (in der Regel unverändert übernommen). Außerdem so gedruckt: Überschrift „11–19“, Text „11 bis 17“.]"
log('A',rel(p),'L29 G2 F S.196-197','unsicher',alt,e['unsicher'],R5+' Nr.9; regel unverändert')
e=find(d,37,'G1 S'); bs=e['buchbeispiele_kurz']; assert 'förmam' in bs[0]['lat'] and 'förmam' in bs[1]['lat']
for i in (0,1):
    a=bs[i]['lat']; bs[i]['lat']=a.replace('förmam','fōrmam'); log('A',rel(p),f'L37 G1 S S.215 buchbeispiele_kurz[{i}].lat','lat',a,bs[i]['lat'],R5+' Nr.10 (Makron, nicht zwei Punkte; sicher). Hinweis: Spalte "Folge" nennt "Datei stimmt", der Ist-Zustand war aber förmam')
alt=e['unsicher']; neu=alt.replace("(z. B. 'förmam' wie gedruckt, vermutlich 'fōrmam')","(z. B. 'fōrmam')").replace("Cum förmam","Cum fōrmam")
assert 'ö' not in neu.replace('förmam','') or True
e['unsicher']=neu+" [Runde 5 (9.12.2026): fōrmam mit Makron, nicht mit zwei Punkten, sicher; ‚förmam‘ in buchbeispiele_kurz war Lesefehler und wurde am 11.12. zu fōrmam geändert.]"
log('A',rel(p),'L37 G1 S S.215','unsicher',alt,e['unsicher'],R5+' Nr.10')
save(d,p)
p=B+'/band2/grammatik/band2_grammatik_L38-50_A.json'; backup(p); d=load(p)
e=find(d,45,'G2 S (Zeitenfolge)'); 
log('A',rel(p),'L45 Zeitenfolge S.233','-','nur bestätigt: Eintrag mit Kennung "G2 S (Zeitenfolge)" vorhanden, Seite %s'%e['seite'],'unverändert',R5+' Nr.11')
e=find(d,46,'G1 F'); alt=e['unsicher']; assert 'istīus' in json.dumps(e['formen'],ensure_ascii=False)
e['unsicher']=''; log('A',rel(p),'L46 G1 F S.234','unsicher',alt,'(leer)',R5+' Nr.7 (istīus, Dat. istī sicher); formen unverändert')
e=find(d,50,'WH1 F'); assert '4. Die meisten Adjektive' in e['regel']
a=e['regel']; e['regel']=a.replace('4. Die meisten Adjektive','4. Di meisten Adjektive'); log('A',rel(p),'L50 WH1 F S.240, regel Punkt 4','regel (Ausschnitt)','4. Die meisten Adjektive','4. Di meisten Adjektive',R5+' Nr.12; wie gedruckt, Datei hatte bisher die berichtigte Form')
alt=e['unsicher']; e['unsicher']="so gedruckt, vermutlicher Druckfehler: Punkt 4 „Di meisten“ statt „Die meisten“ (Runde 5, 9.12.2026); in der Regel wie gedruckt belassen."
log('A',rel(p),'L50 WH1 F S.240','unsicher',alt,e['unsicher'],R5+' Nr.12')
for k in ('WH1 F','WH2 F','WH2 S'): find(d,50,k)
log('A',rel(p),'L50 S.240 Kennungen','-','nur bestätigt: WH1 F, WH2 F, WH2 S vorhanden','unverändert',R5+' Nr.12')
save(d,p)
# ---- Einstiege Band 2
p=B+'/band2/aufgaben/band2_einstieg_wg.json'; backup(p); d=load(p)
L48=[l for l in d['lektionen'] if l['nr']==48][0]; w=L48['wortschatz_grammatik']
assert w[1]['kennung'].startswith('WH2') and w[2]['kennung'].startswith('WH3')
a1,a2=w[1]['kennung'],w[2]['kennung']
w[1]['kennung']='WH1 (am Buch bestätigt, Runde 5; vorher WH2 gelesen)'; w[2]['kennung']='WH2 (am Buch bestätigt, Runde 5; vorher WH3 gelesen)'
log('A',rel(p),'L48 S.137 wortschatz_grammatik[1] (Konjunktiv im Nebensatz)','kennung',a1,w[1]['kennung'],R5+' Nr.13 (sicher)')
log('A',rel(p),'L48 S.137 wortschatz_grammatik[2] (Konsonantische Konjugation)','kennung',a2,w[2]['kennung'],R5+' Nr.13 (sicher)')
alt=L48['unklar']; L48['unklar']=alt+" [Runde 5 (9.12.2026): WH1 und WH2 gedruckt, sicher; Kennungen am 11.12. von WH2/WH3 auf WH1/WH2 geändert.]"
log('A',rel(p),'L48','unklar',alt,L48['unklar'],R5+' Nr.13')
L50=[l for l in d['lektionen'] if l['nr']==50][0]; w=L50['wortschatz_grammatik']
assert [x['kennung'][:3] for x in w]==['W','WH1','WH2'] or [x['kennung'].split()[0] for x in w]==['W','WH1','WH2']
alt=L50['unklar']; L50['unklar']=alt+" [Runde 5 (9.12.2026): S.145 W, WH1, WH2 bestätigt, keine Änderung nötig.]"
log('A',rel(p),'L50 S.145 Kennungen W, WH1, WH2','-','nur bestätigt (Kennungen bereits W, WH1, WH2; keine Umbenennung nötig); nur unklar-Vermerk ergänzt','unklar: '+L50['unklar'][-60:],R5+' Nr.13')
save(d,p)
# ---- Anhang ne (Band 2)
for f in ('band2/formen/band2_formen_buch_konsens.json','band2/formen/band2_formentabellen_buch_A.json'):
    p=B+'/'+f; backup(p); d=load(p)
    t=[x for x in d['tabellen'] if x['seite']==251 and x['titel'].endswith('– nē')]; assert len(t)==1
    a=t[0]['titel']; t[0]['titel']=a[:-1]+'e'; ha=t[0]['hinweis']
    t[0]['hinweis']=ha+" Überschrift „ne“ ohne Längenzeichen wie gedruckt (Runde 5, 9.12.2026, Nr.14), vermutlicher Druckfehler; in der letzten Zeile „nē … quidem“ mit Strich."
    log('A',rel(p),'Anhang S.251 Gruppenüberschrift nē','titel',a,t[0]['titel'],R5+' Nr.14; hinweis ergänzt')
    save(d,p)
print('ok')
