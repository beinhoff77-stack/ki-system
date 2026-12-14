import json, unicodedata, re
BASE='/home/claude/latein'
def norm(s):
    s=unicodedata.normalize('NFD', s or '')
    s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z]','', s.lower())
vg=json.load(open(f'{BASE}/plan/formen_erzeugung/stammformen_vergleich_kurz.json',encoding='utf-8'))
vorschlag=json.load(open(f'{BASE}/plan/formen_erzeugung/stammformen_vorschlag_autor.json',encoding='utf-8'))['eintraege']
vgl=json.load(open(f'{BASE}/plan/formen_erzeugung/stammformen_vergleich.json',encoding='utf-8'))
einord=json.load(open(f'{BASE}/plan/formen_erzeugung/stammformen_einordnung.json',encoding='utf-8'))
lemmata=json.load(open(f'{BASE}/bestand/lemmata.json',encoding='utf-8'))['lemmata']
lem={x['lemma_id']:x for x in lemmata}
VORS={e['kennung']:e for e in vorschlag}
GPT=vgl['gpt']
anhang={}
for b in (1,2,3):
    d=json.load(open(f'{BASE}/band{b}/formen/band{b}_formen_buch_konsens.json',encoding='utf-8'))
    anhang[b]=d['stammformen']
EXCL={'L-ardere','L-odisse','L-occidere-2','L-occidere','L-cadere','L-accidere'}
def anhang_hits(nennform):
    key=norm(nennform)
    hits=[]
    for b,lst in anhang.items():
        for s in lst:
            if norm(s.get('infinitiv',''))==key:
                hits.append((b,s.get('seite'),s.get('infinitiv'),s.get('perfekt'),s.get('ppp'),s.get('status')))
    return hits
def build():
    rows=[]
    echte=[]
    for kid,diffs,sa,sg in vg['echte_abweichungen']:
        echte.append((kid,sa,sg,diffs))
    liste=[x['kennung'] for x in einord['liste_nicht_per_regel']]
    zusatz=[]
    for x in einord['liste_nicht_per_regel']:
        kid=x['kennung']
        sa=VORS.get(kid,{}).get('sicherheit')
        sg=(GPT.get(kid) or [None]*6)[5]
        if sa in ('unsicher','wahrscheinlich') or sg in ('unsicher','wahrscheinlich'):
            zusatz.append((kid,sa,sg))
    return echte, zusatz, liste
if __name__=='__main__':
    echte, zusatz, liste = build()
    print('echte', len(echte))
    for kid,sa,sg,d in echte:
        nf=(VORS.get(kid) or {}).get('nennform_bestand')
        print('E', kid, nf, sa, sg, 'EXCL' if kid in EXCL else '', [ (h[0],h[1],h[2],h[3],h[4],h[5]) for h in anhang_hits(nf or '')][:4] if nf else '')
    print('zusatz', len(zusatz))
    for kid,sa,sg in zusatz:
        nf=(VORS.get(kid) or {}).get('nennform_bestand')
        print('Z', kid, nf, sa, sg, 'EXCL' if kid in EXCL else '', [(h[0],h[1],h[2],h[5]) for h in anhang_hits(nf or '')][:3])
