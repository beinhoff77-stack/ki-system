# Teil B Bibliothek: Referenzmaterial (geprüft) und Grammatik-Tokens. python3 -I
import json,re,unicodedata,collections,os
B='/home/claude/latein'
def J(p): return json.load(open(p,encoding='utf-8'))
LONG='āēīōūȳĀĒĪŌŪ'; MARKS='̄̆'
def nfc(s): return unicodedata.normalize('NFC',s)
def base(s):
    s=unicodedata.normalize('NFD',s)
    return unicodedata.normalize('NFC',''.join(c for c in s if c not in MARKS)).lower()
TOK=re.compile(r"-?[^\W\d_]+(?:-[^\W\d_]+)*-?")
GERM=set('äöüßÄÖÜ')
def tokens(text):
    text=nfc(text)
    out=[]
    for m in TOK.finditer(text):
        raw=m.group(); lead=raw.startswith('-'); trail=raw.endswith('-')
        core=raw.strip('-'); joined=core.replace('-','').lower()
        out.append(dict(raw=raw,core=core.lower(),join=joined,frag=lead or trail,lead=lead,trail=trail,pos=m.start()))
    return out
# ---------------- Referenz ----------------
class Ref:
    def __init__(s):
        s.exact=collections.defaultdict(list)      # exakte Form -> [(rolle,quelle,gueltigkeit)]
        s.norm=collections.defaultdict(set)        # normalisiert -> {exakte Formen}
        s.seg=collections.defaultdict(list); s.segnorm=collections.defaultdict(set)   # Hyphen-Segmente (Anhang)
        s.end=collections.Counter(); s.endnorm=collections.defaultdict(collections.Counter)
        s.prefix=collections.defaultdict(set)
    def add(s,text,rolle,quelle,gueltig='geprueft',segmente=False):
        for t in tokens(text):
            if segmente and '-' in t['core'] and not t['frag']:
                parts=t['core'].split('-')
                for i,p in enumerate(parts):
                    if p: s.seg[p].append((rolle,quelle)); s.segnorm[base(p)].add(p)
                if len(parts)>1 and parts[-1]:
                    s.end[parts[-1]]+=1; s.endnorm[base(parts[-1])][parts[-1]]+=1
            if t['frag'] or len(t['join'])<2: continue
            j=t['join']
            if any(c in GERM for c in j): continue
            L=s.exact[j]
            if len(L)<4: L.append((rolle,quelle,gueltig))
            s.norm[base(j)].add(j)
    def finish(s):
        for j in s.exact:
            n=base(j)
            for k in range(4,len(n)+1): s.prefix[n[:k]].add(j)
def build_ref():
    R=Ref(); stat=collections.Counter()
    W=J(B+'/bestand/woerter.json')
    for w in W:
        if w['art'] in ('lernwort','wendung','kasten_stammform','wortangabe_lektuere'):
            R.add(w['buch_latein'],'wortschatz_'+w['art'],w['id']); stat['woerter']+=1
    Lm=J(B+'/bestand/lemmata.json')
    for l in Lm['lemmata']:
        R.add(l['grundform'],'lemma_grundform',l['lemma_id'])
        sv=l.get('stammformen_voll') or {}
        if sv.get('angabe'): R.add(sv['angabe'],'lemma_stammformen',l['lemma_id'])
        stat['lemmata']+=1
    for b in (1,2,3):
        d=J(f'{B}/band{b}/formen/band{b}_formen_buch_konsens.json')
        for t in d['tabellen']:
            for z in t['zeilen']:
                for f in z['formen']:
                    v=f.get('wert',f.get('form'))
                    if not isinstance(v,str): continue
                    g='geprueft' if f['status'] in ('beide_gleich','entschieden') else 'schwach_'+f['status']
                    if f['status']=='bezeichnung_kein_inhalt': continue
                    if f.get('spalte') and False: pass
                    R.add(v,'anhang_tabelle',f"band{b}_formen_buch_konsens.json S.{t['seite']} {t['titel'][:40]} / {z['bezeichnung']}",g,segmente=True); stat['zellen']+=1
        for s in d['stammformen']:
            for rolle in ('infinitiv','praesens','perfekt','ppp'):
                v=s.get(rolle)
                if isinstance(v,str) and v.strip() and v.strip() not in ('–','-'):
                    R.add(v,'anhang_stamm_'+rolle,f"band{b}_formen_buch_konsens.json S.{s['seite']} Nr.{s['nr']}",'geprueft' if s['status'] in('beide_gleich','entschieden') else 'schwach_'+s['status']); stat['stamm']+=1
    R.finish(); return R,stat
# ---------------- Grammatik ----------------
FILES={1:['band1/grammatik/band1_grammatik_L01-12_neu.json','band1/grammatik/band1_grammatik_L13-24_neu.json'],
       2:['band2/grammatik/band2_grammatik_L26-37_A.json','band2/grammatik/band2_grammatik_L38-50_A.json'],
       3:['band3/grammatik/band3_grammatik_L51-59_A.json','band3/grammatik/band3_grammatik_L60-68_A.json']}
def kenn(e):
    s=re.sub(r'\s*\(.*?\)','',e['schritt']).strip(); return re.sub(r'\s+','',s).replace('/','-')
def seitenum(e):
    s=e['seite']
    if isinstance(s,int): return s
    m=re.match(r'\d+',str(s)); return int(m.group()) if m else 0
def grammar_fields(dir_override=None,suffix=''):
    """liefert Liste (band, datei, eintrag, feldpfad, text, latein_sicher)"""
    out=[]
    for b,fl in FILES.items():
        for f in fl:
            p=f'{B}/{f}{suffix}'
            d=J(p if os.path.exists(p) else f'{B}/{f}')
            ids=collections.Counter((e['lektion'],kenn(e)) for e in d['eintraege'])
            for e in d['eintraege']:
                gid=f"G-B{b}-L{e['lektion']:02d}-{kenn(e)}"
                meta=dict(band=b,datei=f.split('/')[-1],lektion=e['lektion'],schritt=e['schritt'],gid=gid,seite=e['seite'],seite_num=seitenum(e))
                out.append((meta,'titel',e['titel'],False))
                out.append((meta,'regel',e['regel'],False))
                for i,k in enumerate(e['kann']): out.append((meta,f'kann[{i}].text',k['text'],False))
                for i,x in enumerate(e.get('buchbeispiele_kurz') or []): out.append((meta,f'buchbeispiele_kurz[{i}].lat',x['lat'],True))
                for i,t in enumerate(e.get('formen') or []):
                    out.append((meta,f'formen[{i}].titel',t['titel'],False))
                    for j,sp in enumerate(t['spalten']): out.append((meta,f'formen[{i}].spalten[{j}]',sp,False))
                    for j,z in enumerate(t['zeilen']):
                        for k,c in enumerate(z):
                            if isinstance(c,str): out.append((meta,f'formen[{i}].zeilen[{j}][{k}]',c,False))
    return out

def deutsch_vokabular():
    W=J(B+'/bestand/woerter.json'); GV=set()
    for w in W:
        for t in tokens(w['buch_deutsch']+' '+(w.get('buch_zusatz') or '')): GV.add(t['join'])
    for b,fl in FILES.items():
        for fn in fl:
            for e in J(f'{B}/{fn}')['eintraege']:
                for x in e.get('buchbeispiele_kurz') or []:
                    for t in tokens(x['de']): GV.add(t['join'])
    return GV
