import json,re,unicodedata,sys
B='/home/claude/latein/bestand/'
L=json.load(open(B+'lemmata.json'))['lemmata']
W={x['id']:x for x in json.load(open(B+'woerter.json'))}
def strip(s):
    s=unicodedata.normalize('NFD',s)
    s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    return s.lower()
def clean(s): return re.sub(r'\(.*?\)','',s).strip()
def tok(de):
    de=re.sub(r'\(.*?\)',' ',de.lower())
    return {t for t in re.findall(r'[a-zäöüß]{4,}',de) if t not in('sich','jemandem','jemanden','etwas','einer','sache','eine','einen','dass','nicht')}
hits=[]
for a in L:
    if len(a['auftreten'])<2: continue
    ws=[W[t['wort_id']] for t in a['auftreten'] if t['wort_id'] in W]
    ws=[w for w in ws if w['art'] in('lernwort','kasten_stammform')]
    if len(ws)<2: continue
    gruende=[]
    heads={strip(clean(w['buch_latein']).split(',')[0].split()[0]) if clean(w['buch_latein']) else '' for w in ws}
    # Wortart/Genus
    wa={w['wortart_grob'] for w in ws}
    if len(wa)>1: gruende.append('wortart_grob verschieden: '+','.join(sorted(wa)))
    ge={w['genus'] for w in ws if w['genus']}
    if len(ge)>1: gruende.append('genus verschieden: '+','.join(sorted(ge)))
    # Stammformen: 1.Sg./Perfekt vergleichen
    forms=[]
    for w in ws:
        f=[clean(x).strip() for x in w['formangaben'].split(',') if clean(x).strip()]
        forms.append([strip(x) for x in f])
    for i in range(2):
        vals={f[i] for f in forms if len(f)>i}
        if len(vals)>1: gruende.append(f'Stammform {i+1} verschieden: '+'/'.join(sorted(vals)))
    # Infinitiv/Kopf bei Verben
    if a['wortart'].startswith('verb'):
        inf={strip(clean(w['buch_latein']).split(',')[0].strip()) for w in ws if w['art']=='lernwort' or w['art']=='kasten_stammform'}
        inf={x for x in inf if ' ' not in x}
        if len(inf)>1: gruende.append('Infinitiv verschieden: '+'/'.join(sorted(inf)))
    # Bedeutungen ohne Ueberlappung
    t0=tok(ws[0]['buch_deutsch'])
    for w in ws[1:]:
        t1=tok(w['buch_deutsch'])
        if t0 and t1 and not (t0&t1):
            gruende.append(f"Bedeutung ohne Ueberlappung: '{ws[0]['buch_deutsch']}' vs '{w['buch_deutsch']}'"); break
    if gruende:
        hits.append({'lemma_id':a['lemma_id'],'wortart':a['wortart'],'gruende':gruende,
          'zeilen':[{'wort_id':w['id'],'latein':w['buch_latein'],'deutsch':w['buch_deutsch']} for w in ws]})
json.dump(hits,open('/home/claude/ergebnisse/feinarbeit9/_homonym_treffer.json','w'),ensure_ascii=False,indent=1)
print(len(hits))
for h in hits:
    print(h['lemma_id'],h['wortart'],'|',' ; '.join(h['gruende'])[:230])
    for z in h['zeilen']: print('    ',z['wort_id'],z['latein'][:50].replace('\n','/'),'=',z['deutsch'][:60].replace('\n','/'))
