# Teil B: Längenzeichen-Abgleich Grammatik gegen geprüftes Material. python3 -I
import sys; sys.path.insert(0,'/home/claude/skripte/feinarbeit7')
from laengen_lib import *
VOW='aeiouāēīōūȳ'
def diffpos(a,b):
    n=min(len(a),len(b)); return [i for i in range(n) if a[i]!=b[i]]
def classify(t,R):
    """t: Token-Dict. Rückgabe dict(status, ...)"""
    j=t['join']
    if len(j)<3: return dict(status='zu_kurz')
    if any(c in GERM for c in j): return dict(status='deutsch_umlaut')
    if j in R.exact: return dict(status='exakt',quellen=R.exact[j])
    n=base(j)
    if n in R.norm:
        return dict(status='klasse1',varianten=sorted(R.norm[n]))
    # Stammvergleich
    best=None
    for k in range(len(n)-1,3,-1):
        cands=R.prefix.get(n[:k])
        if not cands: continue
        for r in cands:
            nr=base(r)
            if k<max(4,len(nr)-3): continue
            if len(r)<k: continue
            ok=(j[:k]==r[:k])
            if ok: return dict(status='stamm_ok',ref=r,k=k)
            if best is None or k>best[1]: best=(r,k)
        if best: break
    if best:
        r,k=best
        # alle Kandidaten gleicher Länge sammeln
        cs=sorted(c for c in R.prefix[n[:k]] if k>=max(4,len(base(c))-3) and len(c)>=k)
        return dict(status='klasse2',ref=r,k=k,kandidaten=cs[:6])
    return dict(status='unpruefbar')

HASMARK=re.compile('[āēīōūȳĕĭŏŭăĀĒĪŌŪ̄̆]')
def zitat_spannen(txn):
    sp=[]
    for m in re.finditer(r"'[^']{2,200}'|„[^“]{1,200}“|“[^”]{1,200}”",txn): sp.append((m.start(),m.end()))
    return sp
def analyse(G,R):
    """G=grammar_fields(); liefert Token-Records"""
    recs=[]
    for m,f,tx,lat in G:
        txn=nfc(tx)
        cell_latin = lat or bool(HASMARK.search(txn)) or ('-' in txn and f.startswith('formen') and re.search(r'[a-zA-Zāēīōū]-[a-zA-Zāēīōū]',txn) is not None)
        zit=zitat_spannen(txn)
        for t in tokens(tx):
            rec=dict(meta=m,feld=f,ctx=txn[max(0,t['pos']-45):t['pos']+len(t['raw'])+45].replace('\n',' '),tok=t['raw'],join=t['join'],frag=t['frag'],core=t['core'])
            marked=bool(HASMARK.search(t['join']))
            rec['marked']=marked
            rec['im_zitat']=any(a<=t['pos']<b for a,b in zit) and not lat
            rec['latein_sicher']= marked or lat or (cell_latin and f.startswith('formen') and not f.endswith('titel') and '.spalten' not in f)
            if t['frag']: rec['status']='fragment'
            else:
                c=classify(t,R); rec.update(c)
                if rec['status'] in('klasse1','klasse2','unpruefbar') and rec['im_zitat'] and not marked and not t['core']!=t['join']: rec['status']='deutsch_zitat'
                if rec['status']=='klasse2' and not rec['latein_sicher']: rec['status']='fliesstext_ohne_zeichen_stamm'
                if rec['status']=='unpruefbar' and not rec['latein_sicher']: rec['status']='fliesstext_unbekannt'
            recs.append(rec)
    return recs

# ---------------- Regeln: erklärbare Unterschiede ----------------
V='aeiouy'
def kurz(c): return c in V
def lang(c): return c in 'āēīōūȳ'
def erklaerung(j,r,k):
    """j Token, r Referenzform (exakt, mit Zeichen), k verglichene Länge (normalisiert). Erklärung oder ''."""
    D=[i for i in range(min(k,len(j),len(r))) if j[i]!=r[i]]
    lj,lr=len(j),len(r)
    if not D: return ''
    tk=all(kurz(j[i]) and lang(r[i]) for i in D)      # Token kürzer
    tl=all(lang(j[i]) and kurz(r[i]) for i in D)      # Token länger
    if tk and all(i==lj-2 for i in D) and j[-1] in 'tmr': return 'Kürzung vor auslautendem -t/-m/-r (Token)'
    if tk and all(i==lj-3 for i in D) and j.endswith('nt'): return 'Kürzung vor -nt (Token)'
    if tk and all(j[i+1:i+3] in ('nt','nd','ns','nf') for i in D): return 'Kürzung vor nt/nd/ns (Token)'
    if tk and all(i+1<lj and j[i+1] in V for i in D): return 'Kürzung vor Vokal (Token)'
    if tl and all(i==lr-2 for i in D) and r[-1] in 'tmrlnsxcd': return 'Referenz mit Auslautkürzung (Nom. Sg. o. ä.), Token mit Stammlänge'
    if tl and all(i==lr-3 for i in D) and r.endswith('nt'): return 'Referenz mit Kürzung vor -nt'
    if tl and all(i+1<lr and r[i+1:i+3] in ('nt','nd','ns','nf') for i in D): return 'Referenz mit Kürzung vor nt/nd/ns'
    if tl and all(i+1<lr and r[i+1] in V for i in D): return 'Referenz mit Kürzung vor Vokal'
    if all(i==k-1 for i in D): return 'letzter gemeinsamer Vokal liegt im Endungsbereich (Endung wechselt)'
    return ''

# ---------------- Verdachtsfälle sammeln ----------------
def quelle_text(R,form):
    q=R.exact[form][0]; return f"{q[1]} ({q[0]})"
def snippet(tx,pos,n=60):
    return tx[max(0,pos-n):pos+n+len(tx[pos:pos+1])].replace('\n',' ')
BG=None
def sammle(recs,R,G,GV=frozenset()):
    global BG
    txt={(m['gid'],f):t for m,f,t,l in G}
    hits=[]
    bg=collections.Counter()
    for j in R.exact:
        for m in re.finditer('[āēīōū](?=[aeiouāēīōū])',j): bg[j[m.start():m.start()+2]]+=1
    for r in recs:
        m=r['meta']; st=r['status']; j=r['join']
        base_h=dict(kontext=r['ctx'],band=m['band'],datei=m['datei'],lektion=m['lektion'],schritt=m['schritt'],gid=m['gid'],seite=m['seite'],seite_num=m['seite_num'],feld=r['feld'],wortform=r['tok'].strip('-'),wortform_join=j,latein_sicher=r['latein_sicher'],markiert=r['marked'])
        tx=txt[(m['gid'],r['feld'])]; 
        if st=='klasse1':
            vs=r['varianten']
            base_h.update(klasse=1,vergleich=[dict(form=v,quelle=quelle_text(R,v)) for v in vs],unterklasse='gleiche Buchstabenfolge, andere Längenzeichen')
            fin=all(len(v)==len(j) and v[:-1]==j[:-1] for v in vs) and j[-1] in 'aeiou' and all(v[-1] in 'āēīōū' for v in vs) or all(len(v)==len(j) and v[:-1]==j[:-1] for v in vs) and j[-1] in 'āēīōū'
            base_h['endvokal_nur']=bool(fin)
            hits.append(base_h)
        elif st in ('klasse2','fliesstext_ohne_zeichen_stamm'):
            if st!='klasse2' and (j in GV or r['im_zitat']): continue
            cands=r['kandidaten']
            ex=[erklaerung(j,c,min(r['k'],len(base(c)))) for c in cands]
            base_h.update(fliesstext=(st!='klasse2'),klasse=2,vergleich=[dict(form=c,quelle=quelle_text(R,c)) for c in cands],k=r['k'],unterklasse='Stamm (≥4 Buchstaben) gleich, Längenzeichen im Stamm anders',erklaerung='; '.join(sorted({e for e in ex if e})) if all(ex) else '')
            hits.append(base_h)
        if r['frag']: continue
        if re.search('[aeiou]gn',j) and st not in ('deutsch_zitat',):
            if (r['latein_sicher'] or st in('klasse1','klasse2','fliesstext_ohne_zeichen_stamm')) and not j.startswith('signal') and not r['im_zitat']:
                h=dict(base_h); h.update(klasse=3,unterklasse='Vokal vor gn ohne Längenzeichen (alle 32 geprüften Formen mit Vokal+gn haben es)',vergleich=[dict(form=v,quelle=quelle_text(R,v)) for v in sorted(R.exact) if re.search('[āēīōūȳ]gn',v) and base(v)[:3]==base(j)[:3]][:4]); hits.append(h)
        if r['marked'] and st!='exakt':
            for mm in re.finditer('[āēīōū](?=[aeiouāēīōū])',j):
                b=j[mm.start():mm.start()+2]
                if b not in bg:
                    h=dict(base_h); h.update(klasse=3,unterklasse=f'langer Vokal vor Vokal ({b}) nicht im geprüften Material belegt',vergleich=[]); hits.append(h); break
        if '-' in r['core']:
            parts=r['core'].split('-')
            for i,p in enumerate(parts):
                if i and p and base(p) in R.segnorm and p not in R.seg:
                    h=dict(base_h); h.update(klasse=3,unterklasse='Endung/Bildungssilbe nicht in Anhangstabellen belegt',vergleich=[dict(form=v,quelle='Anhangssegmente') for v in sorted(R.segnorm[base(p)])]); hits.append(h); break
    return hits
