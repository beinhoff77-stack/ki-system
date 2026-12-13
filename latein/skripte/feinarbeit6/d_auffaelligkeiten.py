# Feinarbeit 6, Schritt C: buch_auffaelligkeiten.json und .md (python3 -I)
import json
OUT='/home/claude/latein/bestand'
def s(band,seite,stelle,kennung,gedruckt,geprueft,beleg): return dict(band=band,seite=seite,stelle=stelle,kennung=kennung,gedruckt=gedruckt,am_druck_geprueft=geprueft,beleg_runde=beleg)
def e(id,titel,art,stellen,fuehrung,vermutung,sicher,ueblich='unbekannt',notiz=''):
    return dict(id=id,titel=titel,art=art,stellen=stellen,unsere_fuehrung=fuehrung,vermutung=vermutung,sicherheit_am_druck=sicher,empfehlung_fuer_app='',sprachlich_ueblich=ueblich,notiz=notiz)
A=[]; Bg=[]; C=[]; D=[]
VD='vermuteter Druckfehler des Buchs (Vermutung, nicht bewiesen)'
A.append(e('AUF-A01','Deutsche Verben, starkes Verb Passiv: Perfekt steht im Präteritum','vermuteter_druckfehler',
 [s(2,253,'Anhang Tabelle 9 Deutsche Verben (Fortsetzung): Perf. 1. Sg. (ich), alle sechs Personen','band2_formen_buch_konsens.json, Tabelle S.253','ich wurde gerufen / du wurdest gerufen / er/sie/es wurde gerufen / wir wurden gerufen / ihr wurdet gerufen / sie wurden gerufen',True,'Runde 6 Band 1/2, Nr.22 (sicher)'),
  s(3,189,'Anhang Tabelle 10 Deutsche Verben (Fortsetzung): Perf. – ich','band3_formen_buch_konsens.json, Tabelle S.189','ich wurde gerufen (alle sechs Personen)',True,'Runde 6 Band 3, T1-22 (sicher)')],
 'wie gedruckt (ich wurde gerufen)','Erwartet wäre das Perfekt Passiv „ich bin gerufen worden“; das schwache Verb daneben hat „ich bin gehört worden“, die Plusquamperfekt-Zeile ist korrekt. Alle sechs Personen betroffen, also kein Einzelfehler.','sicher (Wortlaut gedruckt); Fehlerdeutung ist Vermutung',
 'Perfekt Passiv: „ich bin gerufen worden“ (gedruckt ist die Präteritum-Form)'))
A.append(e('AUF-A02','praecipere: Perfekt im Anhang ohne Längenstrich','vermuteter_druckfehler',
 [s(3,204,'Anhang Stammformen Nr.113 praecipere','band3_formen_buch_konsens.json, Stammformen S.204','praecēpi (Schluss-i ohne Strich; Nachbarformen recēpī, accēpī, coepī mit Strich)',True,'Runde 3 Nr.5; Runde 6 Band 3, T1-14 (sicher)'),
  s(3,125,'Wortschatz L62, praecipere','W-B3-L62-02','praecēpī (Schluss-ī mit Strich)',True,'Runde 6 Band 3, T2-23b (sicher)')],
 'Anhang wie gedruckt (praecēpi), Wortschatz wie gedruckt (praecēpī)',VD,'sicher (beide Schreibungen gedruckt)','praecēpī (Schluss-ī lang)'))
A.append(e('AUF-A03','ōdisse: Perfekt im Anhang mit kurzem o','vermuteter_druckfehler',
 [s(3,206,'Anhang Stammformen Nr.164 ōdisse','band3_formen_buch_konsens.json, Stammformen S.206','ōdisse, –, odī (o ohne Strich, Schluss-ī mit Strich; Nachbar meminī mit Strich)',True,'Runde 3 Nr.6; Runde 6 Band 3, T1-15 (sicher)'),
  s(3,129,'Wortschatz L65, ōdisse','W-B3-L65-11','ōdisse, ōdī',False,'Wortschatz-Seite in Runde 6 nicht geprüft (siehe streitfaelle_rest.md)')],
 'Anhang wie gedruckt (odī); Wortschatz wie in der Datei (ōdī, am Druck nicht geprüft)','Ob odī Druckfehler ist oder bewusst kurz gedruckt, ist offen (Vermutung).','sicher (Anhang gedruckt); Wortschatz ungeprüft'))
A.append(e('AUF-A04','cōnsentīre: Präsensform im Wortschatz mit langem e, im Anhang mit kurzem','vermuteter_druckfehler',
 [s(3,132,'Wortschatz L68, cōnsentīre','W-B3-L68-19','cōnsentīre, cōnsēntiō, cōnsēnsī, cōnsēnsum (ē in cōnsēntiō mit Strich)',True,'Runde 6 Band 3, T1-3 (sicher)'),
  s(3,199,'Anhang Stammformen (eingerückt unter sentīre), cōnsentīre','band3_formen_buch_konsens.json, Stammformen S.199','cōnsentīre, cōnsentiō, cōnsēnsī, cōnsēnsum (e in cōnsentiō ohne Strich)',True,'Runde 6 Band 3, T2-x1 (sicher)')],
 'beides wie gedruckt (Wortschatz cōnsēntiō seit Fassung 4, Anhang cōnsentiō)','Vermutlich Druckfehler im Wortschatz S.132 (Präsens hat kurzes e, wie sentiō).','sicher (beide Schreibungen gedruckt)',
 'cōnsentiō mit kurzem e (wie sentiō); ē erst im Perfekt cōnsēnsī'))
A.append(e('AUF-A05','„Di meisten“ statt „Die meisten“','vermuteter_druckfehler',
 [s(2,240,'L50, Wiederholung WH1 F, Regel Punkt 4 („Di meisten Adjektive der kons. Deklination bilden den Abl. Sg. auf -ī (→ T2).“)','G-B2-L50-WH1F','Di meisten',True,'Runde 5 Nr.12 (sicher)')],
 'wie gedruckt (Di meisten); Vermerk im Feld unsicher','Tippfehler im Druck (Vermutung).','sicher','Die meisten'))
A.append(e('AUF-A06','„enstehen“ statt „entstehen“','vermuteter_druckfehler',
 [s(3,197,'Anhang Überschrift 11.3.5 fierī – „gemacht werden, werden; enstehen, geschehen“','band3_formen_buch_konsens.json, Tabelle fierī (Titel) und Hinweis','enstehen (ohne t)',True,'Runde 4 d (sicher)')],
 'wie gedruckt (enstehen)','Tippfehler im Druck (Vermutung).','sicher','entstehen'))
A.append(e('AUF-A07','„cum duōbus mīlibus mīlitibus“; Überschrift „11–19“ gegen Text „11 bis 17“','vermuteter_druckfehler',
 [s(2,197,'L29 G2 F, Nr.6: „mīlle … wird nur bei den Zahlen ab 2000 dekliniert: duo mīlia – „2000“, cum mīlle mīlitibus, aber: cum duōbus mīlibus mīlitibus.“','G-B2-L29-G2F','cum duōbus mīlibus mīlitibus (nicht mīlitum)',True,'Runde 5 Nr.9 (sicher)'),
  s(2,196,'L29 G2 F, Überschrift „11–19“ und Text Nr.2 „Die Zahlen 11 bis 17 werden mit dem Baustein -decim …“','G-B2-L29-G2F','Überschrift 11–19, Text 11 bis 17',True,'Runde 5 Nr.9 (sicher)')],
 'wie gedruckt, Regeltext unverändert; Vermerk im Feld unsicher','Genitiv mīlitum wäre zu erwarten (mīlia mit partitivem Genitiv); „11 bis 17“ gegen „11–19“ ist eine Unstimmigkeit im Buch (Vermutung).','sicher (Wortlaut gedruckt)','cum duōbus mīlibus mīlitum (Genitiv nach mīlia)'))
A.append(e('AUF-A08','„August sagt“ (Beispielkasten) statt „Augustus sagt“','vermuteter_druckfehler',
 [s(3,144,'L54 G2 F, Beispielkasten, deutscher Satz','G-B3-L54-G2F','August sagt',None,'band3_grammatik_L51-59_A.json, Feld unsicher (Helferlesung, in keiner Streitfall-Runde am Druck geprüft)')],
 'wie gedruckt (August sagt); Vermerk im Feld unsicher','Vermutlich Druckfehler (Vermutung der Helfer).','offen (nicht am Druck gegengeprüft)','üblich: Augustus (Kaiser Augustus)'))
A.append(e('AUF-A09','„span. olumna“ (ohne c) im Zusatz','vermuteter_druckfehler',
 [s(3,125,'L62, columna, -ae f; Zusatzspalte','W-B3-L62-12','span. olumna',None,'band3_wortschatz_v1.json, Feld unsicher (Abschrift A/B; keine Streitfall-Runde)')],
 'wie gedruckt; Vermerk im Feld unsicher','Fehlendes c (Vermutung).','offen (Abschrift A und B, nicht in Runde 6)','span. columna'))
A.append(e('AUF-A10','„lucundi acti labores.“ statt „iūcundī …“','vermuteter_druckfehler',
 [s(3,130,'L66, iūcundus, Spruch','W-B3-L66-02','lucundi acti labores.',None,'band3_wortschatz_v1.json, Feld unsicher (keine Streitfall-Runde)')],
 'wie gedruckt; Vermerk im Feld unsicher','Druckbild oder Druckfehler (Vermutung).','offen','Das Wort ist iūcundus (Spruchanfang vermutlich „Iūcundī …“)'))
A.append(e('AUF-A11','accidere: Akut statt Längenstrich über a','vermuteter_druckfehler',
 [s(2,179,'L46, accidere, áccidit','W-B2-L46-18','áccidit (Akut)',None,'band2_wortschatz_L38-50_B.json, Feld unsicher (keine Streitfall-Runde)')],
 'wie gedruckt; Vermerk im Feld unsicher','Helfer vermuteten Druckfehler; der Akut kann auch das Betonungszeichen des Buchs sein (wie intéllegō, néglegō, óccidō).','offen',
 'Betonung stimmt: áccidit (Betonung auf der drittletzten Silbe); Akut im Buch sonst Betonungszeichen'))
A.append(e('AUF-A12','Inhaltsverzeichnis Band 2 nennt „PPA“ statt „PPP“','vermuteter_druckfehler',
 [s(2,202,'L32 G1 S: Thema im Inhaltsverzeichnis','G-B2-L32-G1S','PPA (Inhaltsverzeichnis) gegen PPP (Seite 202)',None,'band2_grammatik_G_gegen_H.json, Hinweis der Helferfassung (kein Streitfall am Druck)')],
 'Datei führt den Seitentitel (PPP)','Druckfehler im Inhaltsverzeichnis (Vermutung der Helfer).','offen','PPP (laut Thema der Seite)',
 'Zuordnung der Notiz zu L32 G1 S aus der Stellung im Vergleichsdokument erschlossen.'))
A.append(e('AUF-A13','Gruppenüberschrift „ne“ ohne Längenstrich (Einleitende Wörter mit mehreren Bedeutungen)','vermuteter_druckfehler',
 [s(2,251,'Anhang 8 Einleitende Wörter, Überschrift ne','band2_formen_buch_konsens.json, Tabelle S.251','ne (ohne Strich); in derselben Gruppe „nē … quidem“ mit Strich',True,'Runde 5 Nr.14; Runde 6 Band 1/2, T-ne (sicher)'),
  s(3,187,'Anhang 9 Einleitende Wörter, Überschrift ne (im Druck eine Überschriftszeile über fünf Bedeutungszeilen)','band3_formen_buch_konsens.json, Tabelle S.187','ne (ohne Strich); nē … quidem mit Strich',True,'Runde 6 Band 3, T1-21 (sicher)')],
 'wie gedruckt (ne ohne Strich)','Die Überschrift fasst Subjunktion nē und Fragepartikel -ne zusammen; Schreibung ohne Strich kann Absicht oder Versehen sein (Vermutung offen).','sicher (Wortlaut gedruckt)',
 'Subjunktion nē mit langem ē; Fragepartikel -ne kurz'))
# ---- B: Bände / Stellen drucken verschieden
Bg.append(e('AUF-B01','cōnspicere: Perfekt cōnspēxī gegen cōnspexī','bandabweichung',
 [s(1,166,'Wortschatz L15, Kasten','W-B1-L15-19','cōnspicere, cōnspiciō, cōnspēxī',True,'Runde 6 Band 1/2, T1-9 (sicher; Allgemeine Ausgabe)'),
  s(1,252,'Anhang Stammformen Nr.55','band1_formen_buch_konsens.json, Stammformen S.252','cōnspēxī',True,'Runde 6 Band 1/2, T1-17 (sicher; Allgemeine Ausgabe)'),
  s(2,158,'Wortschatz L30','W-B2-L30-12','cōnspēxī',False,'nicht geprüft (Rest)'),
  s(2,266,'Anhang Stammformen Nr.98','band2_formen_buch_konsens.json, Stammformen S.266','cōnspexī (e ohne Strich)',True,'Runde 6 Band 1/2, T2-4 (sicher)'),
  s(3,204,'Anhang Stammformen (eingerückt), cōnspicere','band3_formen_buch_konsens.json, Stammformen S.204','cōnspexī (ebenso dēspexī, perspexī, prōspexī, respexī ohne Strich)',True,'Runde 6 Band 3, T1-9/17 (sicher)')],
 'jede Stelle wie gedruckt bzw. wie Datei (Wortschatz B2 L30 ungeprüft)','Band 1 druckt ē, Band 2 und 3 (Anhang) e; ob der Wortschatz B2 L30 dem Band-1-Muster oder dem eigenen Anhang folgt, ist offen.','sicher für die geprüften Stellen'))
Bg.append(e('AUF-B02','mihī gegen mihi','bandabweichung',
 [s(1,241,'Anhang Tabelle 3.1 Personalpronomina, Dat. Sg. 1. P.','band1_formen_buch_konsens.json, Tabelle S.241','mihī',True,'Runde 6 Band 1/2, T3-1 (sicher)'),
  s(1,253,'Anhang Stammformen Nr.62 placēre','band1_formen_buch_konsens.json, Stammformen S.253','mihī placet / mihī placuit',True,'Runde 6 Band 1/2, T1-18 (sicher)'),
  s(1,201,'L10 G1 F, Personalpronomina','G-B1-L10-G1F','mihī (mit Strich)',True,'Runde 5 Nr.4a (sicher)'),
  s(1,165,'Wortschatz L14','W-B1-L14-11','mihī placet',False,'nicht am Druck geprüft'),
  s(1,233,'L23 G3 S Beispielsätze','G-B1-L23-G3S','Mihī crēditis. / Crēdite mihī!',False,'nicht am Druck geprüft'),
  s(2,244,'Anhang Tabelle 3.1 Personalpronomina','band2_formen_buch_konsens.json, Tabelle S.244','mihi (ohne Strich)',True,'Runde 6 Band 1/2, T-mihi2 (sicher)'),
  s(2,267,'Anhang Stammformen Nr.110 placēre','band2_formen_buch_konsens.json, Stammformen S.267','mihi placet / mihi placuit',True,'Runde 6 Band 1/2, T1-18 (sicher)'),
  s(2,171,'Wortschatz L40','W-B2-L40-13','mihi opus est + Abl.',False,'nicht am Druck geprüft'),
  s(3,178,'Anhang Tabelle 3.1 Personalpronomina','band3_formen_buch_konsens.json, Tabelle S.178','mihi',True,'Runde 6 Band 3, T3-1 (sicher)'),
  s(3,206,'Anhang Stammformen Nr.161 placēre','band3_formen_buch_konsens.json, Stammformen S.206','mihi placet / mihi placuit',True,'Runde 6 Band 3, T1-18 (sicher)'),
  s(3,122,'Wortschatz L59','W-B3-L59-23','mihi persuāsum est',False,'nicht am Druck geprüft')],
 'jede Stelle wie gedruckt bzw. wie Datei','Band 1 (Allgemeine Ausgabe) druckt mihī, Band 2 und 3 mihi; in Band 2/3 tragen mē, tē, tū, nōs, vōs in derselben Tabelle Striche, es wird also nichts verschluckt.','sicher für die geprüften Stellen',
 'Schluss-i von mihi (ebenso tibi, sibi) kann lang oder kurz gemessen werden; beide Schreibungen sind vertretbar'))
Bg.append(e('AUF-B03','ūndecim gegen undecim','bandabweichung',
 [s(1,243,'Anhang Tabelle 4.2 Numeralia, Nr.11','band1_formen_buch_konsens.json, Tabelle S.243','ūndecim, ūndecimus, -a, -um',True,'Runde 6 Band 1/2, T3-2/3 (sicher)'),
  s(1,222,'L19 G2 F, Numeralia 1–12','G-B1-L19-G2F','ūndecim, ūndecimus',False,'nicht am Druck geprüft'),
  s(2,247,'Anhang Tabelle 4.2, XI','band2_formen_buch_konsens.json, Tabelle S.247','undecim, undecimus, -a, -um',True,'Runde 6 Band 1/2, T-undecim (sicher)'),
  s(2,196,'L29 G2 F Numeralia 11–2000','G-B2-L29-G2F','undecim',False,'nicht am Druck geprüft'),
  s(3,182,'Anhang Tabelle 4.2, Nr.11','band3_formen_buch_konsens.json, Tabelle S.182','undecim, undecimus, -a, -um (trēdecim, quīndecim mit Strich in derselben Tabelle)',True,'Runde 6 Band 3, T3-2/3 (sicher)')],
 'jede Stelle wie gedruckt bzw. wie Datei','Band 1 druckt ū, Band 2/3 u.','sicher für die geprüften Stellen'))
Bg.append(e('AUF-B04','ārdēre: Perfekt ārsī gegen arsī','bandabweichung',
 [s(1,175,'Wortschatz L22','W-B1-L22-04','ārdēre, ārdeō, ārsī (ā mit Strich)',True,'Runde 6 Band 1/2, T2-10 W (sicher; Allgemeine Ausgabe)'),
  s(1,250,'Anhang Stammformen Nr.5','band1_formen_buch_konsens.json, Stammformen S.250','ārdēre, ārdeō, arsī (a in arsī ohne Strich)',True,'Runde 6 Band 1/2, T2-10 (sicher)'),
  s(2,261,'Anhang Stammformen Nr.12','band2_formen_buch_konsens.json, Stammformen S.261','ārdēre, ārdeō, arsī',True,'Runde 6 Band 1/2, T2-10 (sicher)'),
  s(3,198,'Anhang Stammformen Nr.14','band3_formen_buch_konsens.json, Stammformen S.198','ārdēre, ārdeō, arsī',True,'Runde 6 Band 3, T2-10 (sicher)')],
 'jede Stelle wie gedruckt','Im Anhang aller drei Bände steht in derselben Zeile ā in ārdēre/ārdeō, aber a in arsī; nur der Wortschatz Band 1 druckt ārsī (echte Abweichung im Buch).','sicher'))
Bg.append(e('AUF-B05','īre: Perfekt 2. P. īstī/īstis gegen istī/istis','bandabweichung',
 [s(1,226,'L21 G2 F, Sonderkonjugation īre, Perfekt','G-B1-L21-G2F','istī / istis (istī mit Strich auf ī, istis ohne)',True,'Runde 5 Nr.6 (sicher)'),
  s(1,249,'Anhang 9.2.3 īre, Perfekt','band1_formen_buch_konsens.json, Tabelle 9.2.3','īstī / īstis; Inf. Perf. īsse',True,'Runde 2 Nr.1a–c (sicher)')],
 'beide wie gedruckt; Vermerk an beiden Stellen','Beide Schreibungen stehen im selben Band 1 (Allgemeine Ausgabe).','sicher'))
Bg.append(e('AUF-B06','tangere: Perfekt tétigī gegen tetigī','bandabweichung',
 [s(1,166,'Wortschatz L15','W-B1-L15-31','tangere, tangō, tétigī',True,'Runde 6 Band 1/2, W-L15-31 (sicher)'),
  s(1,252,'Anhang Nr.40','band1_formen_buch_konsens.json, Stammformen S.252','tétigī',True,'Runde 2 Nr.5; Runde 6 Band 1/2, T2-5 (sicher)'),
  s(2,265,'Anhang Nr.73','band2_formen_buch_konsens.json, Stammformen S.265','tétigī',True,'Runde 6 Band 1/2, T2-5 (sicher)'),
  s(3,202,'Anhang Nr.82','band3_formen_buch_konsens.json, Stammformen S.202','tétigī',True,'Runde 6 Band 3, T2-5 (sicher)'),
  s(2,168,'Wortschatz L38','W-B2-L38-03','tangere, tangō, tetigī, tāctum',False,'nicht geprüft (Rest)')],
 'jede Stelle wie gedruckt bzw. wie Datei','Anhang und Wortschatz B1 mit Akut; Wortschatz B2 L38 ohne (am Druck offen).','sicher für die geprüften Stellen','Akut ist im Buch das Betonungszeichen, keine Quantität'))
Bg.append(e('AUF-B07','intellegere / neglegere: Präsens mit Akut gegen ohne','bandabweichung',
 [s(1,157,'Wortschatz L7','W-B1-L07-21','intellegere, intéllegō',False,'nicht geprüft (Rest); Runde 1 Nr.16 sicher am Druck'),
  s(1,168,'Wortschatz L16','W-B1-L16-03','intéllegō, intellēxī',True,'Runde 6 Band 1/2, W-L16-03 (sicher)'),
  s(1,166,'Wortschatz L15','W-B1-L15-37','neglegere, néglegō, neglēxī',True,'Runde 6 Band 1/2, W-L15-37 (sicher)'),
  s(1,251,'Anhang Nr.28','band1_formen_buch_konsens.json, Stammformen S.251','intéllegō, néglegō',True,'Runde 2 Nr.2/3; Runde 6 Band 1/2 (sicher)'),
  s(2,263,'Anhang','band2_formen_buch_konsens.json, Stammformen S.263','intéllegō, néglegō',True,'Runde 6 Band 1/2, T2-2/6 (sicher)'),
  s(3,201,'Anhang Nr.54','band3_formen_buch_konsens.json, Stammformen S.201','intéllegō, néglegō',True,'Runde 6 Band 3, T2-2, T2-6 (sicher)'),
  s(2,161,'Wortschatz L32','W-B2-L32-02 / W-B2-L32-03','intellegō / neglegō (ohne Akut)',False,'nicht geprüft (Rest)')],
 'jede Stelle wie gedruckt bzw. wie Datei','Offen ist nur der Wortschatz B2 L32.','sicher für die geprüften Stellen','Akut ist Betonungszeichen des Buchs (Betonung intéllegō, néglegō stimmt)'))
Bg.append(e('AUF-B08','sinere: sinō, sīvī gegen sino, sivi','bandabweichung',
 [s(1,173,'Wortschatz L21','W-B1-L21-22','sinere, sinō, sīvī',False,'Zeile in Runde 6 am Druck nicht gefunden (Rest)'),
  s(1,251,'Anhang Nr.19','band1_formen_buch_konsens.json, Stammformen S.251','sinō, sīvī',True,'Runde 6 Band 1/2, T2-8/9 (sicher)'),
  s(2,263,'Anhang Nr.37','band2_formen_buch_konsens.json, Stammformen S.263','sinō, sīvī',True,'Runde 6 Band 1/2, T2-9 (sicher)'),
  s(3,200,'Anhang Nr.41','band3_formen_buch_konsens.json, Stammformen S.200','sinō, sīvī',True,'Runde 6 Band 3, T2-8/9 (sicher)'),
  s(2,166,'Wortschatz L36','W-B2-L36-01','sinere, sino, sivi, situm (ohne Zeichen)',False,'nicht geprüft (Rest)')],
 'jede Stelle wie Datei bzw. wie gedruckt','Im Anhang aller Bände mit Zeichen; Wortschatz B2 L36 ohne – am Druck offen.','sicher für die geprüften Stellen','sinō, sīvī (so üblich in Lehrbüchern)'))
Bg.append(e('AUF-B09','īre: PPP itum gegen ītum','bandabweichung',
 [s(2,267,'Anhang Nr.114 īre','band2_formen_buch_konsens.json, Stammformen S.267','īre, eō, iī, itum (kein Strich)',True,'Runde 6 Band 1/2, T2-20 (sicher)'),
  s(3,207,'Anhang Nr.168 īre','band3_formen_buch_konsens.json, Stammformen S.207','itum (ebenso abitum, aditum, exitum …)',True,'Runde 6 Band 3, T2-20 (sicher)'),
  s(2,164,'Wortschatz L35','W-B2-L35-02','īre, eō, iī, ītum',False,'nicht geprüft (Rest)')],
 'jede Stelle wie Datei bzw. wie gedruckt','Offen ist nur der Wortschatz B2 L35.','sicher für die geprüften Stellen'))
Bg.append(e('AUF-B10','parere (gebären): parĕre mit Breve gegen parere ohne Zeichen','bandabweichung',
 [s(2,156,'Wortschatz L28','W-B2-L28-09','parĕre, pariō, peperī (Breve; Breve oder Caron am Bild nicht eindeutig, kein Makron)',True,'Runde 3 Nr.3 (sicher); Runde 6 Band 1/2, T-parere (ziemlich sicher)'),
  s(2,167,'Wortschatz L37','W-B2-L37-06','parere, pariō, peperī, partum',False,'nicht am Druck geprüft'),
  s(2,266,'Anhang Nr.99','band2_formen_buch_konsens.json, Stammformen S.266','parere (ohne Zeichen)',True,'Runde 3 Zusatz; Runde 6 Band 1/2, T1-20/T2-15 (sicher)'),
  s(3,204,'Anhang Nr.111','band3_formen_buch_konsens.json, Stammformen S.204','parere (ohne Zeichen)',True,'Runde 6 Band 3, T2-15 (sicher)')],
 'jede Stelle wie gedruckt bzw. wie Datei','Nur Wortschatz B2 L28 trägt das Kürzezeichen.','sicher / ziemlich sicher (Breve gegen Caron)',
 'parĕre „gebären“ hat kurzes e; parēre „gehorchen“ hat langes e'))
# ---- C: Darstellung in unseren Dateien
C.append(e('AUF-C01','Klammer über vier Verben (L63): redaktionelle Beschreibung im Eintrag','darstellung_unserer_datei',
 [s(3,126,'Wortschatz L63, cūrāre / dare / suscipere / trādere','W-B3-L63-12','im Druck: vier kursive Verben untereinander, rechts geschweifte Klammer, daneben grau „(m. Gerundivum im Akk.)“; Datei: „trādere (zusammengefasst durch geschweifte Klammer: (m. Gerundivum im Akk.))“',True,'Runde 6 Band 3, T1-7 (sicher)')],
 'unverändert (Beschreibung steht in buch_latein)','Buchtext ist identisch; nur die Beschreibung der Klammer ist redaktioneller Zusatz.','sicher',notiz='Entscheidung, ob die Beschreibung aus buch_latein in ein eigenes Feld wandert, liegt beim Projektleiter.'))
C.append(e('AUF-C02','Überschrift „ne“ je Zeile wiederholt','darstellung_unserer_datei',
 [s(3,187,'Anhang 9 Einleitende Wörter, Gruppe ne','band3_formen_buch_konsens.json, Tabelle S.187','im Druck eine Überschriftszeile über fünf Bedeutungszeilen; Datei wiederholt „ne“ je Zeile',True,'Runde 6 Band 3, T1-21')],
 'unverändert','Darstellungsfrage, kein Inhaltsfehler.','sicher'))
C.append(e('AUF-C03','Auslassungszeichen: Ellipse oder drei Punkte','darstellung_unserer_datei',
 [s(3,114,'Wortschatz L53, trāns (m. Akk.)','W-B3-L53-19','„über … hinüber; jenseits“ – im Druck ein Auslassungszeichen mit Leerzeichen davor und danach; Zeichenart (Ellipse oder drei Punkte) am Bildschirmbild nicht entscheidbar',True,'Runde 6 Band 3, T1-6 (unsicher)')],
 'Ellipse „…“ (Abschrift A), B-Lesung drei Punkte','Rein typografisch.','unsicher'))
C.append(e('AUF-C04','Schriftbild „NcI“ oder „Ncl“','darstellung_unserer_datei',
 [s(3,206,'Anhang Stammformen Nr.156 ferre, fertur/feruntur (m. NcI)','band3_formen_buch_konsens.json, Stammformen S.206','im Druck letztes Zeichen ein glatter Strich, Tendenz kleines l; I und l in dieser Schrift fast gleich',True,'Runde 6 Band 3, T1-28 (unsicher)')],
 'NcI (Abkürzung Nominativus cum Infinitivo)','Inhaltlich ist NcI gemeint; die Schreibung im Druck ist nicht entscheidbar.','unsicher',notiz='Kein Eingriff empfohlen.'))
# ---- D: gleiche Schreibung, verschiedene Wörter
D.append(e('AUF-D01','hīc „hier“ gegen hic „dieser“ (zwei Wörter, kein Befund)','verschiedene_woerter',[s(1,150,'Wortschatz L1','W-B1-L01-13','hīc (Rest: Seite in Runde 6 nicht geprüft)',False,'Runde 6 Band 1/2: nicht geprüft'),s(2,156,'Wortschatz L28','W-B2-L28-11','hic, haec, hoc (ohne Zeichen)',True,'Runde 6 Band 1/2, T-hic28 (sicher)')],'wie Datei','zwei verschiedene Wörter','sicher (B2)'))
D.append(e('AUF-D02','causa „Grund“ gegen causā „wegen“ (kein Befund)','verschiedene_woerter',[s(1,176,'Wortschatz L23','W-B1-L23-03','causa',False,'Skriptsuche Runde 6 offen, Tabelle 2 Nr.11'),s(3,124,'Wortschatz L61','W-B3-L61-19','causā (m. Gen.; nachgestellt)',True,'Runde 6 Band 3, T2-11 (sicher)')],'wie Datei','Nominativ gegen Ablativ (Präposition)','sicher'))
D.append(e('AUF-D03','liber „Buch“ gegen līber „frei“ (kein Befund)','verschiedene_woerter',[s(2,160,'Wortschatz L31','W-B2-L31-17','liber',False,'Skriptsuche Runde 6 offen, Tabelle 2 Nr.19'),s(2,181,'Wortschatz L48','W-B2-L48-04','līber',False,'Skriptsuche Runde 6 offen, Tabelle 2 Nr.19')],'wie Datei','zwei verschiedene Wörter','nicht am Druck geprüft','liber „Buch“ kurz, līber „frei“ lang'))
D.append(e('AUF-D04','latus „Seite“ gegen lātus „breit“ (kein Befund)','verschiedene_woerter',[s(3,118,'Wortschatz L56','W-B3-L56-23','latus, lateris n',True,'Runde 6 Band 3, T2-22 (sicher)'),s(2,183,'Wortschatz L50','W-B2-L50-13','lātus',False,'nicht am Druck geprüft')],'wie Datei','zwei verschiedene Wörter','sicher (B3)','latus „Seite“ kurz, lātus „breit“ lang'))
D.append(e('AUF-D05','occidere „untergehen“ (óccidō, óccidī) gegen occīdere „töten“ (kein Befund)','verschiedene_woerter',[s(2,264,'Anhang Nr.64/69','band2_formen_buch_konsens.json, Stammformen S.264','occidere, óccidō, óccidī – occīdere, occīdō, occīdī, occīsum',False,'Runde 6 Band 3 prüft S.202 (T2-16/17/18, sicher)'),s(3,202,'Anhang Nr.73/78','band3_formen_buch_konsens.json, Stammformen S.202','occidere, óccidō, óccidī (Akut = Betonung) – occīdere, occīdō, occīdī, occīsum',True,'Runde 6 Band 3, T2-16/17/18 (sicher)')],'wie gedruckt','zwei verschiedene Verben','sicher (B3)'))
allg=A+Bg+C+D
data=dict(stand='11.12.2026 (Feinarbeit 6)',
 lesehinweis='Fakten (was am Druckbild gelesen wurde) stehen in „stellen“ mit Beleg-Runde und dem Vermerk am_druck_geprueft (true = am Druckbild belegt; false = nur in unserer Datei, am Druck nicht geprüft; null = nur Helferlesung, keine Streitfall-Runde). Vermutungen stehen im Feld „vermutung“. empfehlung_fuer_app bleibt leer (entscheidet der Projektleiter). sprachlich_ueblich ist nur gefüllt, wo es sicher ist, sonst „unbekannt“. Band 1 wurde am Druckbild nur in der Allgemeinen Ausgabe geprüft (Runde 1 und 6), nicht in Ausgabe C.',
 quellen=['band3/pruefung/streitfaelle_runde6_band3.md','band1/pruefung/streitfaelle_runde6_band1_2.md','bestand/streitfaelle_runde6_offen.md','bestand/korrekturen_offen.md','band1/pruefung/streitfaelle_runde1.md','band1/pruefung/streitfaelle_runde2.md','band3/pruefung/streitfaelle_runde3.md','band3/pruefung/streitfaelle_runde4.md','band1/pruefung/streitfaelle_runde5.md'],
 zaehlung=dict(vermutete_druckfehler=len(A),bandabweichungen=len(Bg),darstellung_unserer_dateien=len(C),verschiedene_woerter_kein_befund=len(D),gesamt=len(allg)),
 eintraege=allg)
json.dump(data,open(OUT+'/buch_auffaelligkeiten.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
o=['# Auffälligkeiten des Buchs (Adeamus! Ausgabe C, Band 1–3) – Stand 11.12.2026\n',data['lesehinweis']+'\n',
 f"Zählung: {len(A)} vermutete Druckfehler, {len(Bg)} Stellen mit bandabweichender Schreibung, {len(C)} Darstellungsfragen unserer Dateien, {len(D)} Gruppen verschiedener Wörter (kein Befund); zusammen {len(allg)} Einträge. Maschinenlesbar: buch_auffaelligkeiten.json.\n"]
for titel,L in (('A. Vermutete Druckfehler',A),('B. Dasselbe Wort, in den Bänden verschieden gedruckt',Bg),('C. Darstellung in unseren Dateien',C),('D. Gleiche Schreibung, verschiedene Wörter (kein Befund)',D)):
    o.append(f'\n## {titel}\n')
    for x in L:
        o.append(f"### {x['id']} – {x['titel']}\n")
        o.append('| Band | Seite | Stelle | Kennung | gedruckt / Datei | am Druck geprüft | Beleg |\n|---|---|---|---|---|---|---|')
        for t in x['stellen']:
            g={True:'ja',False:'nein',None:'nur Helferlesung'}[t['am_druck_geprueft']]
            o.append(f"| {t['band']} | {t['seite'] if t['seite'] else '–'} | {t['stelle']} | {t['kennung']} | {t['gedruckt']} | {g} | {t['beleg_runde']} |")
        o.append(f"\n- unsere Führung: {x['unsere_fuehrung']}\n- Vermutung: {x['vermutung']}\n- Sicherheit am Druck: {x['sicherheit_am_druck']}\n- sprachlich üblich: {x['sprachlich_ueblich']}\n- empfehlung_fuer_app: (leer, entscheidet der Projektleiter)"+(f"\n- Notiz: {x['notiz']}" if x['notiz'] else '')+'\n')
open(OUT+'/buch_auffaelligkeiten.md','w',encoding='utf-8').write('\n'.join(o))
print(data['zaehlung'])
