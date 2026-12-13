import json,sys,glob,re,collections,random
sys.path.insert(0,'/home/claude/skripte/analyse_bruecken_v2')
import lexikon as L
LEXFIX_DE_E={'Salut','Kollektion','Virgo (Sternzeichen)','religiös'}   # Korrekturen am Lexikon (siehe Block-Notizen)
def load():
    d=json.load(open('/home/claude/latein/plan/analyse_bruecken.json'))
    return d
DE_TXT={'S':'kennt ein Sechstklässler sicher','E':'kennt eher ein Achtklässler','X':'Erwachsenenwort – streichen'}
EN_TXT={'G':'Grundwortschatz der ersten zwei Lernjahre','M':'bis Klasse 8 wahrscheinlich bekannt','X':'zu schwer – streichen'}
LEXFIX_DE_S={'Religion'}
def delev(w):
    if w in LEXFIX_DE_S: return 'S'
    if w in LEXFIX_DE_E: return 'E'
    return L.de_level(w)
def parse():
    P={}
    for f in sorted(glob.glob('/home/claude/latein/plan/ab_v2/b*.txt')):
        for line in open(f,encoding='utf-8'):
            line=line.strip()
            if not line: continue
            parts=line.split('|')
            n=int(parts[0]); rec={}
            for p in parts[1:]:
                k,_,v=p.partition('=')
                if k in('T','X'): rec[k]=[t.strip() for t in v.split(',') if t.strip()]
                elif k=='e': rec[k]=[x for x in v.split(';') if x]
                elif k in('a','ae','F','K','g'): rec[k]=v
            if n in P: P[n].update(rec)
            else: P[n]=rec
    for n,r in P.items():
        for k,dv in (('T',[]),('e',[]),('X',[]),('g','')): r.setdefault(k,dv)
    return P
def matches(w,T): return any(w==t or w.startswith(t+' ') for t in T)
def find(idx,bs):
    if bs in idx: return idx[bs]
    for g,j in idx.items():
        if g.startswith(bs+' ') or g.startswith(bs+','): return j
    return None
def build():
    d=load(); W=d['woerter']; P=parse()
    idx={x['grundform']:i for i,x in enumerate(W)}
    out=[]
    for i,x in enumerate(W):
        n=i+1; r=P.get(n,{'T':[],'e':[],'X':[],'g':''})
        br=x['brücken']; B=[]
        for w in br['deutsche_fremdwoerter']:
            lv=delev(w); B.append(dict(wort=w,sprache='de',bekanntheit=DE_TXT[lv],stufe_bekanntheit=lv,traegt='trägt die Bedeutung' if matches(w,r['T']) else 'nur Merkhilfe',ergaenzt=False,gestrichen=(lv=='X' or matches(w,r['X']),)[0]))
        for e in br['englische_woerter']:
            w=e['wort']; lv=L.en_level(w); B.append(dict(wort=w,sprache='en',bedeutung=e['deutsch'],bekanntheit=EN_TXT[lv],stufe_bekanntheit=lv,traegt='trägt die Bedeutung' if matches(w,r['T']) else 'nur Merkhilfe',ergaenzt=False,gestrichen=(lv=='X' or matches(w,r['X']),)[0]))
        for ev in r['e']:
            w,s,lv,t=ev.split('@')
            B.append(dict(wort=w,sprache=s,bekanntheit=(DE_TXT if s=='de' else EN_TXT)[lv],stufe_bekanntheit=lv,traegt='trägt die Bedeutung' if t=='T' else 'nur Merkhilfe',ergaenzt=True,gestrichen=False))
        # Ableitung
        ab=None; ab_ok=False
        er=x['erschliessung']
        basis_txt=None; frueher=None
        if er:
            basis_txt=er['text']; frueher=er['basis_frueher']
        if 'ae' in r:
            bs=re.split(r'[+-]',r['ae'])[0]
            j=find(idx,bs)
            frueher = (j is not None and j<i); basis_txt=r['ae']
        if basis_txt:
            code=r.get('a')
            if code=='d' and not frueher: code='e'
            if code is None: code='e' if frueher else 'n'
            urt={'d':'durchsichtig','e':'erklärungsbedürftig','u':'undurchsichtig','n':'nicht nutzbar (Grundwort kommt später)'}[code]
            if not frueher and code in('e','u'): urt='nicht nutzbar (Grundwort kommt später)' if code=='e' else 'undurchsichtig'
            ab=dict(text=basis_txt,grundwort_frueher=bool(frueher),urteil=urt,ergaenzt='ae' in r)
        elif r.get('a')=='d':
            ab=dict(text='(ohne Angabe)',grundwort_frueher=True,urteil='durchsichtig',ergaenzt=True)
        live=[b for b in B if not b['gestrichen']]
        tr=[b for b in live if b['traegt'].startswith('trägt')]
        if 'K' in r: kl=r['K']
        elif ab and ab['urteil']=='durchsichtig': kl='A'
        elif any((b['sprache']=='de' and b['stufe_bekanntheit']=='S') or (b['sprache']=='en' and b['stufe_bekanntheit']=='G') for b in tr): kl='A'
        elif tr: kl='B'
        elif live or (ab and ab['urteil']=='erklärungsbedürftig') or r.get('F')=='y': kl='C'
        else: kl='D'
        out.append(dict(lemma_id=x['lemma_id'],grundform=x['grundform'],deutsch=x['deutsch'],band=x['band'],lektion=x['lektion'],stufe=x['stufe'],
            bruecken_bewertet=B,ableitung_bewertet=ab,familie_merkhilfe=(r.get('F')=='y'),klasse_neu=kl,klasse_alt=x['erschliessbarkeit']['klasse'],grund=r['g'] or '',gelesen=n in P))
    return d,out,P
if __name__=='__main__':
    d,out,P=build()
    print(len(P),'Zeilen')
    sub=[o for o in out if o['gelesen']]
    print(collections.Counter((o['klasse_alt'],o['klasse_neu']) for o in out[:150]))
