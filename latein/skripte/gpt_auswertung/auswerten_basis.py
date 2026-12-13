# Basismodul: lädt unsere maßgeblichen Dateien und die 72 ChatGPT-Nachrichten (nur lesen).
import json,re,glob,os,collections,unicodedata
L='/home/claude/latein/'
MSG='/home/claude/ergebnisse/gpt/'

def nachrichten():
    out={}
    for n in range(1637,1711):
        p=MSG+f'{n}.txt'
        if os.path.exists(p): out[n]=open(p,encoding='utf8').read()
    return out

def buchstaben(c):
    return re.sub(r'[^A-Za-zĀāĒēĪīŌōŪūĂăĔĕĬĭŎŏŬŭÄÖÜäöüß]','',c)

def seiten(e):
    return [int(x) for x in re.findall(r'\d+',str(e['seite']))]

def lade_grammatik():
    lek=json.load(open(L+'bestand/lektionen.json'))['lektionen']
    ids={(l['band'],l['lektion']):l['grammatikschritte'] for l in lek}
    out=[]
    for b,f in ((1,'band1/grammatik/band1_grammatik_L01-12_neu.json'),(1,'band1/grammatik/band1_grammatik_L13-24_neu.json'),
                (3,'band3/grammatik/band3_grammatik_L51-59_A.json'),(3,'band3/grammatik/band3_grammatik_L60-68_A.json')):
        d=json.load(open(L+f))
        for i,e in enumerate(d['eintraege']):
            e=dict(e); e['band']=b; e['_datei']=f.split('/')[-1]; e['_idx']=i
            out.append(e)
    pos=collections.Counter()
    for e in out:
        k=(e['band'],e['lektion']); e['_gid']=ids[k][pos[k]]; pos[k]+=1
    return out

def zellen(e):
    return [x for t in e.get('formen',[]) for z in t.get('zeilen',[]) for x in z]

def formwerte(e):
    """Rekonstruktion von ChatGPTs 'nichttrivialen Formwerten': Zellen der formen-Tabellen mit mindestens 2 Buchstaben."""
    return [c.strip() for c in zellen(e) if len(buchstaben(c.strip()))>=2]

def gram_get(G,b,l,s):
    r=[e for e in G if (e['band'],e['lektion'],e['schritt'])==(b,l,s)]
    return r[0]

def ws_v4():
    d=json.load(open(L+'band1/wortschatz/band1_wortschatz_v4.json'))
    return {(l['nr'],w['pos']):(w,l['seite']) for l in d['lektionen'] for w in l['woerter']}, d

def ws_str(W,l,pos):
    w,s=W[(l,pos)]
    z=f" | Zusatz: {w['zusatz']}" if w.get('zusatz') else ''
    return f"{w['latein']} | {w['deutsch']}{z}"

def cell_matches(e,sub):
    out=[]
    for c in zellen(e):
        if sub in c: out.append(c)
    for x in e['buchbeispiele_kurz']:
        if sub in x['lat']: out.append('[Bsp] '+x['lat'])
    return out
