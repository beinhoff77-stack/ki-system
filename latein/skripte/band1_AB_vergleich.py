import json, re, unicodedata, difflib, sys
from collections import Counter, defaultdict
E='/home/claude/ergebnisse/'
A=json.load(open(E+'band1_formentabellen_buch.json'))
B=json.load(open(E+'band1_formentabellen_buch_B.json'))

def nfc(s):
    s=unicodedata.normalize('NFC',s)
    return re.sub(r'\s+',' ',s).strip()
ANN=re.compile(r'\s*\((?:jeweils verbunden|(?:[mfn/, ]+)?verbunden(?:[mfn/, ]+)?|[mfn/]+)\)')
def split_cell(s):
    """-> (latein, deutsch, zusaetze)"""
    s=nfc(s); zus=ANN.findall(s); s=nfc(ANN.sub('',s))
    if ' / ' in s:
        l,d=s.split(' / ',1)
    else: l,d=s,''
    return nfc(l),nfc(d),[nfc(z) for z in zus]

def strip_marks(s):
    return ''.join(c for c in unicodedata.normalize('NFD',s) if unicodedata.category(c)!='Mn')
def art(a,b):
    if a is None: return 'fehlt in A'
    if b is None: return 'fehlt in B'
    if strip_marks(a)==strip_marks(b): return 'Längenzeichen'
    if a.replace('-','')==b.replace('-','') or strip_marks(a).replace('-','')==strip_marks(b).replace('-',''):
        return 'Trennstrich' if a.replace('-','')==b.replace('-','') else 'Längenzeichen + Trennstrich'
    pa=re.sub(r'[\w]','',a); 
    wa=re.sub(r'[^\w]','',strip_marks(a)); wb=re.sub(r'[^\w]','',strip_marks(b))
    if wa==wb: return 'Satzzeichen'
    return 'Buchstabe'

META=('Kopf:','Spalten:','Hinweis:','Fußnote:')
def a_rows(t):
    rows=[]
    for z in t['zeilen']:
        if z.startswith(META): continue
        parts=[p for p in z.split(' || ')]
        left=[nfc(x) for x in parts[0].split(' | ')]
        label,cells=left[0],left[1:]
        if len(parts)>1:
            right=[nfc(x) for x in parts[1].split(' | ')]
            if right[0]!='(leer)': cells+=right[1:]
        if t['titel'].startswith('4.2'): cells=[label]+cells; label=cells[1] if False else label
        rows.append((label,cells))
    return rows
def b_rows(t):
    return [(nfc(z['bezeichnung']),[nfc(x) for x in z['formen']]) for z in t['zeilen']]

def pairs(la,lb):
    """Align two lists; returns list of (ia|None, ib|None)"""
    sm=difflib.SequenceMatcher(None,la,lb,autojunk=False); out=[]
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op=='equal': out+= [(i1+k,j1+k) for k in range(i2-i1)]
        elif op=='replace':
            n=min(i2-i1,j2-j1)
            out+=[(i1+k,j1+k) for k in range(n)]
            out+=[(i1+k,None) for k in range(n,i2-i1)]
            out+=[(None,j1+k) for k in range(n,j2-j1)]
        elif op=='delete': out+=[(i,None) for i in range(i1,i2)]
        else: out+=[(None,j) for j in range(j1,j2)]
    return out

# tabellen paaren: (seite, Reihenfolge auf Seite)
def by_page(ts):
    d=defaultdict(list)
    for t in ts: d[t['seite']].append(t)
    return d
pa,pb=by_page(A['tabellen']),by_page(B['tabellen'])
devs=[]   # dict(seite,ort,a,b,art,typ)
cnt=Counter()
struct_notes=[]
konsens_tabs=[]
pagecnt=defaultdict(Counter)
add_a=Counter(); add_b=Counter()
for seite in sorted(set(pa)|set(pb)):
    ta,tb=pa.get(seite,[]),pb.get(seite,[])
    for k in range(max(len(ta),len(tb))):
        t1=ta[k] if k<len(ta) else None; t2=tb[k] if k<len(tb) else None
        if t2 is None:
            rows=a_rows(t1); n=sum(len(c) for _,c in rows)
            cnt['nur_A_zellen']+=n
            devs.append(dict(seite=seite,ort=t1['titel'],a=f'{n} Zellen in {len(rows)} Zeilen abgeschrieben',b='nur Titel/Inhaltsnotiz, keine Zellen',art='fehlt in B',typ='tabelle'))
            konsens_tabs.append(dict(seite=seite,titel=t1['titel'],status='nur_in_A',zeilen=[dict(bezeichnung=l,formen=[dict(wert=c,status='nur_in_A',a=c,b=None) for c in cs]) for l,cs in rows]))
            continue
        r1,r2=a_rows(t1),b_rows(t2)
        if len(r1)!=len(r2): struct_notes.append(f'S.{seite} {t2["titel"]}: Zeilenzahl A {len(r1)} / B {len(r2)}')
        kt=dict(seite=seite,titel=t2['titel'],musterwort=t2['musterwort'],spalten=t2['spalten'],zeilen=[])
        for ri in range(max(len(r1),len(r2))):
            la,ca=r1[ri] if ri<len(r1) else (None,[])
            lb,cb=r2[ri] if ri<len(r2) else (None,[])
            ort=f'{t2["titel"].split(" – ")[0] if "–" in t2["titel"] else t2["titel"]} | Zeile „{lb or la}“'
            if la is not None and lb is not None and la!=lb and nfc(la).rstrip('.')!=nfc(lb).rstrip('.'): pass
            # B: nicht-leere Positionen
            bpos=[j for j,c in enumerate(cb) if c!='']
            sa=[split_cell(c) for c in ca]; sb=[split_cell(cb[j]) for j in bpos]
            for s in sa: add_a.update(s[2])
            for s in sb: add_b.update(s[2])
            al=pairs([s[0] for s in sa],[s[0] for s in sb])
            bcells=[dict(wert='',status='beide_gleich',verbunden=True) if c=='' else None for c in cb]
            for ia,ib in al:
                col=None
                if ib is not None:
                    col=t2['spalten'][bpos[ib]] if bpos[ib]<len(t2['spalten']) else str(bpos[ib])
                la_=sa[ia][0] if ia is not None else None; lb_=sb[ib][0] if ib is not None else None
                da=sa[ia][1] if ia is not None else ''; db=sb[ib][1] if ib is not None else ''
                cnt['zellen']+=1; pagecnt[seite]['zellen']+=1
                same=(la_==lb_)
                cell=dict(spalte=col)
                if ia is not None and ib is not None:
                    cell['wert']=lb_
                    if da or db: cell['deutsch']=db
                    if same and da==db: cell['status']='beide_gleich'
                    else:
                        cell['status']='strittig'; cell['a']=(ca[ia]);cell['b']=cb[bpos[ib]]
                    if same: cnt['gleich']+=1; pagecnt[seite]['gleich']+=1
                    else:
                        cnt['abw']+=1; pagecnt[seite]['abw']+=1
                        devs.append(dict(seite=seite,ort=ort+f' | Sp. {col}',a=la_,b=lb_,art=art(la_,lb_),typ='form'))
                    if da or db:
                        cnt['de_zellen']+=1
                        if da==db: cnt['de_gleich']+=1
                        else:
                            cnt['de_abw']+=1
                            devs.append(dict(seite=seite,ort=ort+f' | Sp. {col} (deutsch)',a=da,b=db,art=art(da,db),typ='deutsch'))
                    bcells[bpos[ib]]=cell
                elif ia is None:
                    cnt['abw']+=1; pagecnt[seite]['abw']+=1
                    devs.append(dict(seite=seite,ort=ort,a=None,b=lb_,art='fehlt in A',typ='form'))
                    cell.update(wert=lb_,status='strittig',a=None,b=cb[bpos[ib]]); bcells[bpos[ib]]=cell
                else:
                    cnt['abw']+=1; pagecnt[seite]['abw']+=1
                    devs.append(dict(seite=seite,ort=ort,a=la_,b=None,art='fehlt in B',typ='form'))
                    bcells.append(dict(spalte=None,wert=la_,status='strittig',a=ca[ia],b=None))
            kt['zeilen'].append(dict(bezeichnung=lb or la,bezeichnung_A=la,formen=bcells))
        konsens_tabs.append(kt)

# Stammformen
def parse_a(z):
    z=nfc(z); hin=None
    m=re.search(r'\s*\(Hinweis: (.*?)\)\s*$',z)
    if m: hin=m.group(1); z=z[:m.start()]
    m=re.search(r'\s*\[Klammer wie gedruckt[^\]]*\]\s*$',z)
    if m: z=z[:m.start()]
    grp=None
    m=re.match(r'\[(.*?)\]\s*',z)
    if m: grp=m.group(1); z=z[m.end():]
    m=re.match(r'(\d+)\.\s*',z); nr=''
    if m: nr=m.group(1); z=z[m.end():]
    ein=z!=z.lstrip(); 
    p=[nfc(x) for x in z.split(' | ')]
    return dict(seite=None,nr=nr,infinitiv=p[0],praesens=p[1],perfekt=p[2],deutsch=p[3] if len(p)>3 else '',npart=len(p),gruppe=grp,hinweis=hin)
SA=[]
for x in A['stammformen']:
    d=parse_a(x['zeile']); d['seite']=x['seite']; d['roh']=x['zeile']; SA.append(d)
SB=[dict(x,infinitiv=nfc(x['infinitiv']),praesens=nfc(x['praesens']),perfekt=nfc(x['perfekt']),deutsch=nfc(x['deutsch'])) for x in B['stammformen']]
# ausrichten über Infinitiv-Folge
al=pairs([s['infinitiv'] for s in SA],[s['infinitiv'] for s in SB])
cnt['sf_zeilen']=0; kons_sf=[]
FIELDS=['nr','infinitiv','praesens','perfekt','deutsch']
sfdevs=[]; gruppen_abw=[]
for ia,ib in al:
    sa=SA[ia] if ia is not None else None; sb=SB[ib] if ib is not None else None
    cnt['sf_zeilen']+=1
    seite=(sb or sa)['seite']
    label=(sb or sa)['infinitiv']; nrl=(sb or sa)['nr']
    ort=f'Stammformen Nr. {nrl or "(Zusatz)"} {label}'
    if sa is None or sb is None:
        cnt['sf_abw']+=1
        sfdevs.append(dict(seite=seite,ort=ort,a=None if sa is None else sa['roh'],b=None if sb is None else f"{sb['infinitiv']} | {sb['praesens']} | {sb['perfekt']} | {sb['deutsch']}",art='fehlt in A' if sa is None else 'fehlt in B',typ='stamm'))
        kons_sf.append(dict(seite=seite,status='strittig',a=sa and sa['roh'],b=sb))
        continue
    diffs=[]
    if sa['seite']!=sb['seite']: diffs.append(('Seite',sa['seite'],sb['seite'],'Struktur'))
    for f in FIELDS:
        if sa[f]!=sb[f]: diffs.append((f,sa[f],sb[f],art(sa[f],sb[f]) if sa[f] and sb[f] else ('fehlt in A' if not sa[f] else 'fehlt in B')))
    if sa['gruppe'] and not sb['gruppe'].endswith(sa['gruppe'].replace('Kons.','Kons.')):
        gruppen_abw.append((seite,ort,sa['gruppe'],sb['gruppe']))
    if diffs:
        cnt['sf_abw']+=1
        for f,x,y,ar in diffs:
            sfdevs.append(dict(seite=seite,ort=ort+f' | Feld {f}',a=x,b=y,art=ar,typ='stamm'))
            cnt['sf_feld_abw']+=1
    else: cnt['sf_gleich']+=1
    e=dict(sb); e['status']='beide_gleich' if not diffs else 'strittig'
    if diffs: e['a']={f:x for f,x,y,ar in diffs}; e['b']={f:y for f,x,y,ar in diffs}
    if sa['hinweis']: e['hinweis_A']=sa['hinweis']
    kons_sf.append(e)
# Hinweise (Zusätze) vergleichen
hinA=[(x['seite'],x['hinweis']) for x in SA if x['hinweis']]
hinB=[(h['seite'],nfc(h['text'])) for h in B['hinweise'] if h['text'].startswith('Nach')]
hin_res=[]
for (s1,t1),(s2,t2) in zip(hinA,hinB):
    t2c=t2.split(': ',1)[1]
    hin_res.append((s1,t1,t2c,t1==t2c))
cnt['hinweise_gleich']=sum(1 for h in hin_res if h[3]); cnt['hinweise']=len(hin_res)

out=dict(quelle='Konsens aus Fassung A und B (Struktur B)',tabellen=konsens_tabs,stammformen=kons_sf,
         hinweise_B=B['hinweise'],seiten_244_246_B=B['seiten_244_246'])
json.dump(out,open(E+'band1_formen_buch_konsens.json','w'),ensure_ascii=False,indent=1)
json.dump(dict(cnt=cnt,devs=devs,sfdevs=sfdevs,struct=struct_notes,add_a=add_a,add_b=add_b,hin=hin_res,grp=gruppen_abw,page={k:dict(v) for k,v in pagecnt.items()}),open('/tmp/res.json','w'),ensure_ascii=False,indent=1)
print(dict(cnt)); print('GRUPPEN',gruppen_abw)
print(struct_notes); print(dict(add_a),dict(add_b)); print(hin_res)
for d in devs+sfdevs: print(d['seite'],'|',d['ort'],'|',d['a'],'|',d['b'],'|',d['art'])
