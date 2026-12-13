import json, sys, re, unicodedata, csv, difflib
from collections import defaultdict, Counter
pa, pb, pr, pf, out_md, out_csv = sys.argv[1:7]
A=json.load(open(pa,encoding='utf-8')); B=json.load(open(pb,encoding='utf-8'))
R=json.load(open(pr,encoding='utf-8')); F=json.load(open(pf,encoding='utf-8'))
L=[]  # md lines
def P(s=''): L.append(s)
def tbl(head,rows):
    P('| '+' | '.join(head)+' |'); P('|'+'---|'*len(head))
    for r in rows: P('| '+' | '.join(str(x).replace('|','\\|') for x in r)+' |')
    P()
def cp(s): return ' '.join('U+%04X'%ord(c) for c in s)

wa={l['nummer']:l['wortschatz'] for l in A['lektionen']}
wb={l['lektion']:l['wortschatz'] for l in B['lektionen']}
P('# Band 1 – technische Datenprüfung'); P()
P('Alle Zahlen per Skript gezählt (/home/claude/skripte/pruefung.py). Quelle: /home/claude/paket/ (nur gelesen).'); P()
# ---------- 1
P('## 1. Wortschatz-Abgleich beider JSON-Dateien'); P()
P('Lektionsnummern v2: %s | Lektionsdaten: %s | gleich: %s'%(sorted(wa)==list(range(1,26)),sorted(wb)==list(range(1,26)),sorted(wa)==sorted(wb))); P()
diffs=[]
for n in sorted(set(wa)|set(wb)):
    x=wa.get(n,[]); y=wb.get(n,[])
    if len(x)!=len(y): diffs.append((n,'-','Anzahl v2=%d, Lektionsdaten=%d'%(len(x),len(y))))
    for i in range(max(len(x),len(y))):
        ex=x[i] if i<len(x) else None; ey=y[i] if i<len(y) else None
        if ex!=ey: diffs.append((n,i+1,'v2=%s | LD=%s'%(json.dumps(ex,ensure_ascii=False),json.dumps(ey,ensure_ascii=False))))
    kx={tuple(sorted(e.keys())) for e in x}|{tuple(sorted(e.keys())) for e in y}
    if kx!={('deutsch','latein')}: diffs.append((n,'-','abweichende Felder: %s'%kx))
P('Abweichungen (Reihenfolge, latein, deutsch, zeichengenau): **%d**'%len(diffs)); P()
if diffs: tbl(['Lektion','Position','Abweichung'],diffs)
rows=[(n,len(wa[n]),len(wb[n])) for n in range(1,26)]
tbl(['Lektion','Anzahl v2','Anzahl Lektionsdaten'],rows)
s1=sum(len(wa[n]) for n in range(1,25)); s2=len(wa[25])
P('Summe L1–24: **%d** (erwartet 610) | L25: **%d** (erwartet 9) | gesamt: **%d** (erwartet 619) | Lektionsdaten gesamt: %d'%(s1,s2,s1+s2,sum(len(v) for v in wb.values()))); P()
# check kann-W counts vs wortschatz
for l in B['lektionen']:
    for k in l['kann']:
        if k['id'].endswith('-W'):
            m=re.search(r'Die (\d+) Lernwörter',k['text'])
            if not m or int(m.group(1))!=len(wb[l['lektion']]): P('- Kann-W Lektion %d nennt %s Wörter, Wortschatz hat %d'%(l['lektion'],m.group(1) if m else '?',len(wb[l['lektion']])))
P()
# ---------- 2
P('## 2. Auffälligkeiten im Wortschatz (Basis: v2; identisch mit Lektionsdaten, siehe Punkt 1)'); P()
ent=[(n,i+1,e['latein'],e['deutsch']) for n in range(1,26) for i,e in enumerate(wa[n])]
def strip_acc(s):
    s=unicodedata.normalize('NFD',s); s=''.join(c for c in s if unicodedata.category(c)!='Mn'); return s.lower()
# 2a duplicates
P('### 2a Doppelte lateinische Einträge'); P()
byl=defaultdict(list)
for n,i,l,d in ent: byl[l].append((n,i))
exact=[(l,v) for l,v in byl.items() if len(v)>1]
P('Exakt gleicher lateinischer Text: **%d** Gruppen'%len(exact))
tbl(['latein','Fundstellen (Lektion/Pos.)','innerhalb/übergreifend'],[(l,', '.join('L%d/%d'%x for x in v),'innerhalb' if len({x[0] for x in v})==1 else 'übergreifend') for l,v in exact])
byn=defaultdict(list)
for n,i,l,d in ent: byn[strip_acc(l)].append((n,i,l))
norm=[(k,v) for k,v in byn.items() if len(v)>1 and len({x[2] for x in v})>1]
P('Gleich nach Entfernen der Längenzeichen/Groß-Klein, aber unterschiedlich geschrieben: **%d**'%len(norm))
tbl(['normalisiert','Fundstellen'],[(k,'; '.join('L%d/%d „%s“'%x for x in v)) for k,v in norm])
# headword duplicates (first token)
def head(l):
    t=re.split(r'[,\s(]',l.strip())[0]; return strip_acc(t)
byh=defaultdict(list)
for n,i,l,d in ent: byh[head(l)].append((n,i,l))
hd=[(k,v) for k,v in byh.items() if len(v)>1 and k not in {strip_acc(e) for e in byl if len(byl[e])>1}]
P('Zusatz (Stichwort = erstes Wort, ohne Längenzeichen, gleich aber Gesamteintrag verschieden): **%d** – Homonyme/Varianten, nur zur Sichtung'%len(hd))
tbl(['Stichwort','Fundstellen'],[(k,'; '.join('L%d/%d „%s“'%x for x in v)) for k,v in sorted(hd)])
# 2b whitespace
P('### 2b Leerzeichen'); P()
ws=[]
for n,i,l,d in ent:
    for fld,s in (('latein',l),('deutsch',d)):
        pr_=[]
        if s!=s.strip(): pr_.append('führend/abschließend')
        if '  ' in s: pr_.append('doppelt')
        if re.search('[   \t\n]',s): pr_.append('Sonderleerzeichen/Tab/Umbruch')
        if re.search(r'\s[,;!?)]|\s\.(?!\.)',s) : pr_.append('Leerzeichen vor Satzzeichen')
        if re.search(r'\(\s|\s\)',s): pr_.append('Leerzeichen innen an Klammer')
        if re.search(r'[,;][^\s]',s) and not re.search(r'[,;]\s',s)==None and re.search(r'[,;][A-Za-zāēīōūăĕĭŏŭäöüß]',s): pr_.append('kein Leerzeichen nach , ;')
        if pr_: ws.append((n,i,fld,' / '.join(pr_),repr(s)))
P('Treffer: **%d**'%len(ws)); tbl(['Lektion','Pos.','Feld','Art','Text'],ws)
# 2c brackets & quotes
P('### 2c Klammern und Anführungszeichen'); P()
br=[]; qc=Counter(); ql=[]
QUOTES='"\'‘’‚‛“”„‟«»‹›`´'
for n,i,l,d in ent:
    for fld,s in (('latein',l),('deutsch',d)):
        pairs={'(':')','[':']','{':'}'}
        iss=[]
        for o,c in pairs.items():
            if s.count(o)!=s.count(c): iss.append('unausgewogen %s%s (%d/%d)'%(o,c,s.count(o),s.count(c)))
        if re.search(r'[（）【】]',s): iss.append('Sonderklammer')
        # depth check
        dep=0
        for ch in s:
            if ch=='(': dep+=1
            elif ch==')':
                dep-=1
                if dep<0: iss.append('")" vor "("'); break
        if '(' in s and re.search(r'\(\s*\)',s): iss.append('leere Klammer')
        if iss: br.append((n,i,fld,'; '.join(iss),s))
        qs=[ch for ch in s if ch in QUOTES]
        if qs:
            for ch in qs: qc[(fld,ch,cp(ch))]+=1
            ql.append((n,i,fld,' '.join(qs),s))
P('Klammer-Auffälligkeiten: **%d**'%len(br)); tbl(['Lektion','Pos.','Feld','Befund','Text'],br)
P('Anführungs-/Apostrophzeichen (Zählung nach Zeichen):')
tbl(['Feld','Zeichen','Codepoint','Anzahl'],[(a,'`%s`'%b,c,v) for (a,b,c),v in sorted(qc.items())] or [('–','–','–',0)])
kinds={k[1] for k in qc}
P('Verschiedene Zeichenarten im Bestand: %d (uneinheitlich, wenn >1 je Funktion)'%len(kinds)); P()
tbl(['Lektion','Pos.','Feld','Zeichen','Text'],ql)
# 2d unicode
P('### 2d Unicode-Schreibweisen (Längenzeichen)'); P()
MAC_PRE=set('āēīōūĀĒĪŌŪ'); 
ents_all=[(n,i,fld,s) for n,i,l,d in ent for fld,s in (('latein',l),('deutsch',d))]
nonnfc=[(n,i,f,s) for n,i,f,s in ents_all if unicodedata.normalize('NFC',s)!=s]
comb=[(n,i,f,s) for n,i,f,s in ents_all if '̄' in s]
pre=[(n,i,f,s) for n,i,f,s in ents_all if any(c in MAC_PRE for c in s)]
both=[x for x in comb if any(c in MAC_PRE for c in x[3])]
other_marks=Counter()
for n,i,f,s in ents_all:
    for c in unicodedata.normalize('NFD',s):
        if unicodedata.category(c)=='Mn': other_marks[(f,'U+%04X %s'%(ord(c),unicodedata.name(c)))]+=1
P('Felder gesamt: %d | nicht NFC: **%d** | mit kombinierendem Makron U+0304: **%d** | mit vorkomponiertem Makron-Buchstaben (āēīōū): **%d** | beide Schreibweisen im selben Feld: **%d**'%(len(ents_all),len(nonnfc),len(comb),len(pre),len(both))); P()
cc=Counter(c for n,i,f,s in ents_all if f=='latein' for c in s if c in MAC_PRE or c=='̄')
tbl(['Zeichen','Codepoint','Anzahl (latein)'],[(c,cp(c),v) for c,v in sorted(cc.items())])
for name,lst in (('nicht NFC',nonnfc),('kombinierendes Makron',comb)):
    if lst: P('Fundstellen %s:'%name); tbl(['Lektion','Pos.','Feld','Text'],lst)
P('Andere kombinierende Zeichen (nach NFD, Kategorie Mn):'); tbl(['Feld','Zeichen','Anzahl'],[(a,b,v) for (a,b),v in sorted(other_marks.items())])
# Breve/andere Diakritika (ă etc.)
ND=Counter()
for n,i,f,s in ents_all:
    for c in s:
        if ord(c)>127 and c not in MAC_PRE and c not in 'äöüÄÖÜß': ND[(f,c,cp(c),unicodedata.name(c,'?'))]+=1
P('Weitere Nicht-ASCII-Zeichen (ohne ā ē ī ō ū ä ö ü ß):'); tbl(['Feld','Zeichen','Codepoint','Name','Anzahl'],[(a,b,c,d,v) for (a,b,c,d),v in sorted(ND.items())] or [('–','–','–','–',0)])
# 2e Akut
P('### 2e Akut-Zeichen'); P()
AK='áéíóúýÁÉÍÓÚÝ'
ak=[(n,i,f,''.join(c for c in s if c in AK),s) for n,i,f,s in ents_all if any(c in AK for c in s)]
P('Treffer: **%d**'%len(ak)); tbl(['Lektion','Pos.','Feld','Zeichen','Text'],ak)
# 2f nouns without gender / verbs
GEN=re.compile(r'(?<![\w])(?:m|f|n)(?:/(?:m|f|n))?(?![\w])')
def nopar(s): return re.sub(r'\([^)]*\)','',s)
def words(s): return nopar(s).replace(',',' ').split()
P('### 2f Substantive ohne Genus / Verben ohne Stammformen / „Plural“ / „…“'); P()
nounpat=re.compile(r'^[^\s,()]+,\s*-?[^\s,()]+')   # wort, genitiv
nog=[]
for n,i,l,d in ent:
    if nounpat.match(l) and not GEN.search(nopar(l)):
        nog.append((n,i,l,d))
P('Muster „wort, …“ ohne m/f/n (Kandidaten Substantiv ohne Genus; enthält auch Adjektive/Pronomen/Verben mit Stammformen, daher mit Sortierung):')
def cls_guess(l):
    h=strip_acc(re.split(r'[,\s]',l)[0])
    if re.search(r'(re|sse|lle)$',h): return 'Verb mit Stammformen (kein Substantiv)'
    if re.search(r'^[^,]+,\s*-?(a|ae),?\s*-?(um|a)',strip_acc(l)) or re.search(r', ?a, ?um',strip_acc(l)): return 'Adjektiv (a, um)'
    return 'prüfen'
cg=Counter(cls_guess(x[2]) for x in nog)
P('Aufteilung: '+', '.join('%s: %d'%kv for kv in sorted(cg.items()))+' (Verben/Adjektive werden unten bzw. in Punkt 6 behandelt)'); P()
P('Nur Einordnung „prüfen“ (Substantiv ohne m/f/n, Pronomen, Adjektive 2./3. Dekl., unpersönliche Verben):')
tbl(['Lektion','Pos.','latein','deutsch'],[(n,i,l,d[:50]) for n,i,l,d in nog if cls_guess(l)=='prüfen'])
P('Davon Einordnung „prüfen“ (nicht als Verb/Adjektiv erkennbar): **%d**'%sum(1 for x in nog if cls_guess(x[2])=='prüfen')); P()
pl=[(n,i,f,s) for n,i,f,s in ents_all if re.search(r'plural',s,re.I)]
plp=[(n,i,f,s) for n,i,f,s in ents_all if re.search(r'\bPl\.',s)]
P('Einträge mit ausgeschriebenem „Plural“ (alle Felder): **%d** | mit „Pl.“: **%d**'%(len(pl),len(plp)))
tbl(['Lektion','Pos.','Feld','Text'],pl)
ell=[(n,i,f,s) for n,i,f,s in ents_all if '…' in s or '...' in s or '…' in s]
P('Einträge mit „…“ / „...“: **%d**  (U+2026: %d, drei Punkte: %d)'%(len(ell),sum(1 for x in ell if '…' in x[3]),sum(1 for x in ell if '...' in x[3])))
tbl(['Lektion','Pos.','Feld','Zeichen','Text'],[(n,i,f,'U+2026' if '…' in s else '...',s) for n,i,f,s in ell])
# ---------- 6 classification (needed for verbs list)
def classify(l):
    s=l.strip()
    core=nopar(s).strip()
    ws_=words(s)
    hasg=bool(GEN.search(core))
    first=strip_acc(re.sub(r'^[^\wāēīōū]+','',core.split()[0] if core.split() else ''))
    first=first.rstrip(',')
    isinf=bool(re.search(r'(re|sse|lle)$',first)) and not hasg and first not in ('mille',)
    wend = (',' not in core) and (len([w for w in ws_ if not GEN.fullmatch(w)])>1)
    if wend: art='Wendung'
    elif hasg: art='Substantiv'
    elif isinf: art='Verb'
    else: art='Rest'
    return art,hasg,isinf
vt=defaultdict(list)
for n,i,l,d in ent:
    art,hasg,isinf=classify(l)
    if art=='Verb':
        k=len([p for p in nopar(l).split(',') if p.strip()])
        vt[min(k,3)].append((n,i,l))
P('Verben (Heuristik, ohne Wendungen): **%d**'%sum(len(v) for v in vt.values()))
tbl(['Teile','Bedeutung','Anzahl'],[(1,'nur Infinitiv (keine Stammformen)',len(vt[1])),(2,'Inf. + 1.Sg. (unvollständige Stammformen)',len(vt[2])),('3+','Inf. + 1.Sg. + Perfekt (vollständig)',len(vt[3]))])
bk=defaultdict(Counter)
for k,v in vt.items():
    for n,i,l in v: bk[n][k]+=1
tbl(['Lektion','nur Inf.','Inf.+1.Sg.','vollständig'],[(n,bk[n][1],bk[n][2],bk[n][3]) for n in range(1,26)])
P('Verben nur mit Infinitiv (Stammformen fehlen), nach Lektion:')
b1=defaultdict(list)
for n,i,l in vt[1]: b1[n].append(l)
tbl(['Lektion','Anzahl','Einträge'],[(n,len(v),'; '.join(v)) for n,v in sorted(b1.items())])
P('Verben mit nur 2 Teilen (Inf. + 1.Sg., ohne Perfekt), nach Lektion:')
b2=defaultdict(list)
for n,i,l in vt[2]: b2[n].append(l)
tbl(['Lektion','Anzahl','Einträge'],[(n,len(v),'; '.join(v)) for n,v in sorted(b2.items())])
vno=vt[1]; vmit=vt[2]+vt[3]
# verdächtige -re ohne a/e/i-Stamm
P('Heuristik-Verdächtige (Wort auf -re/-sse/-lle, aber Endung nicht -āre/-ēre/-ere/-īre/-sse/-lle, oder Wendung beginnt mit Infinitiv):')
susp=[(n,i,l) for n,i,l,d in ent if re.search(r'(re|sse|lle)$',strip_acc(l.split()[0].rstrip(','))) and not re.search(r'(are|ere|ire|sse|lle)$',strip_acc(l.split()[0].rstrip(',')))]
tbl(['Lektion','Pos.','latein'],susp or [('–','–','–')])
# ---------- 3
P('## 3. Kann-Einträge'); P()
pat_g=re.compile(r'^B1-L(\d\d)-G(\d+)$'); pat_w=re.compile(r'^B1-L(\d\d)-W$')
kann=[]; bad=[]
for l in B['lektionen']:
    for k in l['kann']:
        m=pat_g.match(k['id']); m2=pat_w.match(k['id'])
        art='G' if m else 'W' if m2 else '?'
        if art=='?': bad.append((k['id'],'Muster verletzt'))
        else:
            ln=int((m or m2).group(1))
            if ln!=l['lektion']: bad.append((k['id'],'Lektionsnummer der ID %d != Lektion %d'%(ln,l['lektion'])))
        if art=='G' and set(k.keys())!={'id','schritt','text'}: bad.append((k['id'],'Felder %s'%list(k.keys())))
        kann.append((l['lektion'],art,k))
ids=Counter(k['id'] for _,_,k in kann)
dupids=[i for i,c in ids.items() if c>1]
# Reihenfolge/Lückenfreiheit
gaps=[]
for l in B['lektionen']:
    nums=[int(pat_g.match(k['id']).group(2)) for k in l['kann'] if pat_g.match(k['id'])]
    if nums!=list(range(1,len(nums)+1)): gaps.append((l['lektion'],nums))
    w=sum(1 for k in l['kann'] if pat_w.match(k['id']))
    if w!=1: gaps.append((l['lektion'],'W-Anzahl %d'%w))
P('Kann-Einträge gesamt: **%d** | G: **%d** (erwartet 67) | W: **%d** (erwartet 25)'%(len(kann),sum(1 for x in kann if x[1]=='G'),sum(1 for x in kann if x[1]=='W')))
P('IDs eindeutig: **%s** (Duplikate: %s) | Muster-/Lektionsverstöße: **%d** %s | Lücken/Reihenfolge/W-Anzahl-Auffälligkeiten: **%d** %s'%(not dupids,dupids,len(bad),bad,len(gaps),gaps)); P()
cnt=[]
for l in B['lektionen']:
    g=sum(1 for k in l['kann'] if pat_g.match(k['id'])); w=sum(1 for k in l['kann'] if pat_w.match(k['id']))
    cnt.append((l['lektion'],g,w,g+w))
cnt.append(('Summe',sum(x[1] for x in cnt),sum(x[2] for x in cnt),sum(x[3] for x in cnt)))
tbl(['Lektion','G','W','gesamt'],cnt)
# schritt-Werte
sc=Counter(k['schritt'] for _,a_,k in kann if a_=='G')
P('Werte im Feld „schritt“ (G-Einträge): '+', '.join('%s: %d'%kv for kv in sorted(sc.items()))); P()
# Zuordnung
rules=R['eintraege']
rk=defaultdict(list)
for idx,r in enumerate(rules): rk[(r['lektion'],r['schritt'])].append((idx,r))
def sim(a,b): return difflib.SequenceMatcher(None,a,b).ratio()
rows=[];csvrows=[];used=set();textused=set()
kcount=Counter((lek,k['schritt']) for lek,a_,k in kann if a_=='G')
nokey=[]
for lek,a_,k in kann:
    if a_!='G': continue
    cands=rk.get((lek,k['schritt']),[])
    seiten=[c[1]['seite'] for c in cands]
    for c in cands: used.add(c[0])
    ex=[(i,r) for i,r in enumerate(rules) if r['regel']==k['text']]
    best='; '.join(r['seite'] for i,r in ex); bs='%d Treffer, Schlüssel %s'%(len(ex),'passt' if ex and all((r['lektion'],r['schritt'])==(lek,k['schritt']) for i,r in ex) else 'passt NICHT')
    textused.update(i for i,r in ex)
    zu='eindeutig' if len(cands)==1 else 'mehrere Kandidaten' if len(cands)>1 else 'keine'
    gk=int(pat_g.match(k['id']).group(2))
    csvrows.append([k['id'],lek,k['schritt'],k['text'][:60],'; '.join(seiten),zu,best,bs,kcount[(lek,k['schritt'])]])
    rows.append(csvrows[-1][:6]+[best,bs])
with open(out_csv,'w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f,delimiter=';'); w.writerow(['Kann-ID','Lektion','Schritt','Kurztext (60 Zeichen)','Seite laut Regeldatei','Zuordnung','Seite bei exakt gleichem Regeltext (Zusatz)','Textgleichheit (Zusatz)','Kann-Einträge mit gleichem (Lektion,Schritt) (Zusatz)']); w.writerows(csvrows)
P('### Zuordnung der 67 Grammatik-Kann-Einträge zu Regeln (Schlüssel: Lektion + Schritt)'); P()
zc=Counter(r[5] for r in rows)
P('Ergebnis: eindeutig **%d** | mehrere Kandidaten **%d** | keine **%d**'%(zc['eindeutig'],zc['mehrere Kandidaten'],zc['keine'])); P()
P('Hinweis: „eindeutig“ = genau eine Regel mit gleichem (Lektion, Schritt). Zusatzspalten: Seite der Regel, deren Text zeichengenau dem Kann-Text entspricht (und ob deren Lektion/Schritt dem Kann-Eintrag entspricht); Kurztext = erste 60 Zeichen.'); P()
tbl(['Kann-ID','Lektion','Schritt','Kurztext (60)','Seite(n) Regeldatei','Zuordnung','Seite bei Textgleichheit','Textgleichheit'],rows)
# Regeln ohne Kann
P('Textabgleich: Kann-Texte, die zeichengenau einer Regel entsprechen: %d von 67; Regeln, die so keinem Kann-Eintrag entsprechen: %s'%(sum(1 for lek,a_,k in kann if a_=='G' and any(r['regel']==k['text'] for r in rules)),[(i,r['lektion'],r['schritt'] or '(leer)',r['seite']) for i,r in enumerate(rules) if i not in textused])); P()
kkeys={(lek,k['schritt']) for lek,a_,k in kann if a_=='G'}
rno=[(i,r) for i,r in enumerate(rules) if (r['lektion'],r['schritt']) not in kkeys]
P('### Regeln ohne Kann-Eintrag (über Schlüssel Lektion+Schritt)'); P()
P('Regeln gesamt: %d | ohne passenden Kann-Schlüssel: **%d**'%(len(rules),len(rno)))
tbl(['Index','Lektion','Schritt','Seite','Regel (80)'],[(i,r['lektion'],r['schritt'] or '(leer)',r['seite'],r['regel'][:80]) for i,r in rno])
# Kann ohne Regel
kno=[(k['id'],lek,k['schritt']) for lek,a_,k in kann if a_=='G' and (lek,k['schritt']) not in rk]
P('### Kann-Einträge ohne Regel'); P(); P('**%d**'%len(kno)); tbl(['Kann-ID','Lektion','Schritt'],kno or [('–','–','–')])
# Regeln: Schlüssel mit Mehrfach
P('### Mehrfachbelegung der Schlüssel'); P()
mk=[]
for key in sorted(set(rk)|kkeys):
    nr=len(rk.get(key,[])); nk=kcount.get(key,0)
    if nr>1 or nk>1: mk.append((key[0],key[1] or '(leer)',nk,nr,', '.join(r['seite'] for _,r in rk.get(key,[]))))
tbl(['Lektion','Schritt','Kann-Einträge','Regeln','Seiten'],mk)
# ID-Nr vs schritt
P('### ID-Nummer passt nicht zu „schritt“'); P()
mm=[]
for lek,a_,k in kann:
    if a_!='G': continue
    gk=int(pat_g.match(k['id']).group(2))
    if k['schritt']!='G%d'%gk: mm.append((k['id'],'G%d'%gk,k['schritt']))
P('Erwartung: laufende Nummer k in ID ...-Gk entspricht schritt = „Gk“. Abweichungen: **%d** von 67; Übereinstimmung: %d'%(len(mm),67-len(mm))); P()
tbl(['Kann-ID','Nummer laut ID','schritt'],mm)
byl_=Counter(int(x[0][4:6]) for x in mm)
P('Je Lektion Abweichungen: '+', '.join('L%d: %d'%kv for kv in sorted(byl_.items()))); P()
# Regeln Zusatz: seite Verteilung, Lektion 0
P('Regeldatei: Lektion-Verteilung: '+', '.join('L%d: %d'%kv for kv in sorted(Counter(r['lektion'] for r in rules).items()))); P()
# ---------- 4
P('## 4. Aufgabentypen'); P()
ta=A['aufgabentypen']; tb=B['aufgabentypen']
P('Anzahl v2: %d | Lektionsdaten: %d | Listen zeichengenau gleich (Reihenfolge + alle Felder): **%s**'%(len(ta),len(tb),ta==tb))
dd=[(i+1,json.dumps(x,ensure_ascii=False),json.dumps(y,ensure_ascii=False)) for i,(x,y) in enumerate(zip(ta,tb)) if x!=y]
if dd: tbl(['Pos.','v2','LD'],dd)
P('Felder je Typ (v2): %s'%Counter(tuple(sorted(t.keys())) for t in ta)); P('Felder je Typ (LD): %s'%Counter(tuple(sorted(t.keys())) for t in tb)); P()
P('Typ-Namen eindeutig: %s'%(len({t['typ'] for t in ta})==len(ta))); P()
# Verknüpfung
def walk(o,path=''):
    if isinstance(o,dict):
        for k,v in o.items(): yield from walk(v,path+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from walk(v,path+'[%d]'%i)
    else: yield path,o
hits=[]
kid=re.compile(r'B1-L\d\d-')
for name,obj in (('v2',A),('LD',B)):
    for p,v in walk(obj):
        if isinstance(v,str) and p.startswith('/aufgabentypen') and (kid.search(v) or re.search(r'\bL(ektion)?\s?\d+\b',v)): hits.append((name,p,v))
P('Strings in Aufgabentypen mit Kann-ID oder „Lektion/Lnn“-Bezug: **%d**'%len(hits)); tbl(['Datei','Pfad','Text'],hits[:30])
keyhits=sorted({(name,p.split('/')[-1] if True else p) for name,obj in (('v2',A),('LD',B)) for p,_ in walk(obj) if p.startswith('/aufgabentypen') and re.search(r'lektion|kann|id\b|schritt|typ_id|nr',p.split('/')[-1],re.I)})
P('Feldnamen in Aufgabentypen mit Bezug (lektion/kann/id/schritt/nr): %s'%(keyhits or 'keine')); P()
refs=[]
for name,obj in (('v2',A),('LD',B)):
    for p,v in walk(obj):
        if not p.startswith('/aufgabentypen') and isinstance(v,str) and re.search(r'Aufgabentyp|aufgabentyp',v): refs.append((name,p,v[:100]))
        if not p.startswith('/aufgabentypen') and re.search(r'aufgabe',p,re.I): refs.append((name,p,str(v)[:100]))
P('Stellen außerhalb von „aufgabentypen“, die Aufgabentypen erwähnen oder Feldnamen mit „aufgabe“ haben: **%d**'%len(refs)); tbl(['Datei','Pfad','Text'],refs)
lkeys=Counter(tuple(sorted(l.keys())) for l in B['lektionen']); P('Felder je Lektion (LD): %s'%lkeys)
lkeys=Counter(tuple(sorted(l.keys())) for l in A['lektionen']); P('Felder je Lektion (v2): %s'%lkeys); P()
# ---------- 5
P('## 5. Formen-Datei (Musterwörter)'); P()
W=F['woerter']
P('Oberste Felder: %s | Anzahl Wörter: **%d**'%(list(F.keys()),len(W))); P()
P('Hinweise (Wortlaut): '); [P('- '+h) for h in F['hinweise']]; P()
def grp(k,v):
    nf=len(v['formen']); return nf
rows=[(k,v['modell'],len(v['formen']),sum(len(x['formen']) for x in v['formen']),'/'.join(sorted({kk for x in v['formen'] for kk in x.keys()}))) for k,v in W.items()]
tbl(['Wort','modell (Quelle)','Anzahl Positionen','Anzahl Formen gesamt','Felder je Position'],rows)
P('Struktur: woerter{Wort}{modell, formen[{nr, bezeichnung, formen[str]}]}. Felder je Wort: %s; Summe Positionen: %d; Summe Formstrings: %d'%(Counter(tuple(sorted(v.keys())) for v in W.values()),sum(r[2] for r in rows),sum(r[3] for r in rows))); P()
fh=[(p,str(v)[:80]) for p,v in walk(F) if re.search(r'lektion|ab_l|bekannt|stufe|schritt',p,re.I) or (isinstance(v,str) and re.search(r'Lektion|\bL\d+\b|ab L',v))]
P('Angabe, ab welcher Lektion eine Form bekannt ist: **%s** (Treffer auf lektion/bekannt/stufe/schritt in Feldnamen oder Werten: %d) %s'%('JA' if fh else 'NEIN',len(fh),fh[:5])); P()
# grundformen-Match mit Wortschatz
allw=' '.join(strip_acc(e['latein']) for n in wa for e in wa[n])
miss=[k for k in W if not re.search(r'(?<![a-z])'+k+r'(?![a-z])',allw)]
P('Musterwörter, die (ohne Längenzeichen) nicht als eigenes Wort im Wortschatz vorkommen: %s'%miss); P()
# ---------- 6
P('## 6. Wortarten (Heuristik) je Lektion'); P()
P('Regeln: Wendung = nach Entfernen von Klammerinhalt und Genusangabe mehr als ein lateinisches Wort und kein Komma; Substantiv = Genusangabe m/f/n (auch „m/f“); Verb = erstes Wort endet (ohne Längenzeichen) auf -re/-sse/-lle, keine Genusangabe; Rest = alles andere (Adjektive, Adverbien, Präpositionen, Pronomen, Konjunktionen, Interjektionen ...). Priorität: Wendung > Substantiv > Verb > Rest.'); P()
res=defaultdict(Counter); wend=[]; verbsub=defaultdict(Counter)
for n,i,l,d in ent:
    art,hasg,isinf=classify(l); res[n][art]+=1
    if art=='Wendung': wend.append((n,i,l,d))
    if art=='Verb': verbsub[n]['mit' if ',' in l else 'ohne']+=1
rows=[];tot=Counter()
for n in range(1,26):
    c=res[n]; tot.update(c)
    rows.append((n,sum(c.values()),c['Substantiv'],c['Verb'],'%d/%d'%(verbsub[n]['mit'],verbsub[n]['ohne']),c['Rest'],c['Wendung'],sum(c.values())-c['Wendung']))
t24=Counter(); [t24.update(res[n]) for n in range(1,25)]
rows.append(('Summe L1–24',sum(t24.values()),t24['Substantiv'],t24['Verb'],'%d/%d'%(sum(verbsub[n]['mit'] for n in range(1,25)),sum(verbsub[n]['ohne'] for n in range(1,25))),t24['Rest'],t24['Wendung'],sum(t24.values())-t24['Wendung']))
rows.append(('Summe L1–25',sum(tot.values()),tot['Substantiv'],tot['Verb'],'%d/%d'%(sum(verbsub[n]['mit'] for n in range(1,26)),sum(verbsub[n]['ohne'] for n in range(1,26))),tot['Rest'],tot['Wendung'],sum(tot.values())-tot['Wendung']))
tbl(['Lektion','Einträge','Substantiv','Verb','Verb mit/ohne Stammformen','Rest','Wendung','ohne Wendungen'],rows)
P('**Eigenständige Wörter ohne Wendungen, L1–24: %d** (von %d Einträgen; %d Wendungen). Mit L25: %d von %d.'%(sum(t24.values())-t24['Wendung'],sum(t24.values()),t24['Wendung'],sum(tot.values())-tot['Wendung'],sum(tot.values()))); P()
P('Wendungen (alle):'); tbl(['Lektion','Pos.','latein','deutsch (50)'],[(n,i,l,d[:50]) for n,i,l,d in wend])
rest=[(n,i,l) for n,i,l,d in ent if classify(l)[0]=='Rest']
P('Rest-Einträge zur Sichtprüfung (%d):'%len(rest)); bl=defaultdict(list)
for n,i,l in rest: bl[n].append(l)
tbl(['Lektion','Rest-Einträge'],[(n,'; '.join(v)) for n,v in sorted(bl.items())])
open(out_md,'w',encoding='utf-8').write('\n'.join(L))
print('OK',len(L))
