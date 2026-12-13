import json,re,unicodedata,collections,sys
B='/home/claude/latein'
def J(p): return json.load(open(p,encoding='utf-8'))
def strip(s): return ''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c))
def nfc(s): return unicodedata.normalize('NFC',s)
def clean(t):
    t=re.sub(r'\([^)]*\)','',t); t=t.replace('\n',' ')
    return nfc(t).strip(' ;,.')
def key(t): return strip(t).lower().strip()
occ=collections.defaultdict(list)   # (role, key) -> list of (form, quelle, band, ref, seite, deutsch)
W=J(B+'/bestand/woerter.json')
for w in W:
    if w['art'] not in ('lernwort','kasten_stammform'): continue
    parts=[clean(p) for p in re.split(r'[,;]|\n',w['buch_latein'])]
    parts=[p for p in parts if p]
    if not parts: continue
    head=parts[0].split()[0] if parts[0].split() else ''
    if not head: continue
    isverb=bool(re.search(r're$|rī$|ī$',key(head))) and len(parts)>=2 and (key(head).endswith('re') or key(head).endswith('ri'))
    if isverb:
        roles=['inf','praes','perf','ppp']
        pp=[p.split()[0] if p.split() else '' for p in parts[:4]]
        # Perfekt von Deponentia (z.B. 'cōnfīsus sum') -> erstes Wort
        for r,f in zip(roles,pp):
            if f and not f.startswith('-') and f not in ('–','-'): occ[(r,key(pp[0]))].append((f,'woerter.json',w['band'],w['id'],f"S.{w.get('seite','?')}",w['buch_deutsch'][:40]))
    else:
        h=head
        if h.startswith('-') : continue
        occ[('lemma',key(h))].append((h,'woerter.json',w['band'],w['id'],f"S.{w.get('seite','?')}",w['buch_deutsch'][:40]))
srcs=[(1,'band1/formen/band1_formen_buch_konsens.json','band1_formen_buch_konsens.json'),(1,'band1/formen/band1_formentabellen_buch_B.json','band1_formentabellen_buch_B.json'),(2,'band2/formen/band2_formentabellen_buch_A.json','band2_formentabellen_buch_A.json'),(2,'band2/formen/band2_stammformen_B.json','band2_stammformen_B.json'),(3,'band3/formen/band3_formentabellen_buch_A.json','band3_formentabellen_buch_A.json'),(3,'band3/formen/band3_stammformen_B.json','band3_stammformen_B.json')]
def clean2(t): return nfc(re.sub(r'[()]','',t.replace('\n',' '))).strip(' ;,.')
for b,p,n in srcs:
    for e in J(B+'/'+p)['stammformen']:
        inf=clean2(e['infinitiv']).split()[0] if clean2(e['infinitiv']) else ''
        if not inf: continue
        ref=f"{n} S.{e['seite']} Nr.{e.get('nr') or '-'}"
        for r,fld in (('inf','infinitiv'),('praes','praesens'),('perf','perfekt'),('ppp','ppp')):
            f=e.get(fld)
            if f in (None,'','–','-'): continue
            f=clean2(f); f=f.split()[0] if f.split() else ''
            if f: occ[(r,key(inf))].append((f,n,b,ref,f"S.{e['seite']}",e.get('deutsch','')[:40]))
out=[]
grp=collections.defaultdict(list)
for (role,k),L in occ.items():
    for o in L:
        f=o[0]; f=f[0].lower()+f[1:] if f else f
        grp[(role,k,key(f))].append(o)
for (role,k,kf),L in grp.items():
    forms=collections.defaultdict(list)
    for o in L:
        f=o[0]; f=f[0].lower()+f[1:] if f else f
        forms[f].append(o)
    if len(forms)>1: out.append(dict(role=role,key=k,varianten={f:[dict(quelle=o[1],band=o[2],ref=o[3],seite=o[4],deutsch=o[5]) for o in v] for f,v in forms.items()}))
json.dump(out,open('/home/claude/skripte/feinarbeit1/abweichungen_roh.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(grp),len(out))
c=collections.Counter(x['role'] for x in out); print(c)
for x in out[:60]: print(x['role'],x['key'],{f:len(v) for f,v in x['varianten'].items()})
