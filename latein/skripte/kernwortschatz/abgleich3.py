import json, re, pickle, unicodedata, collections
BASE='/home/claude/skripte/kernwortschatz/'
P=pickle.load(open(BASE+'zwischen.pkl','rb'))
dcc=P['dcc']
def norm(s):
    s=unicodedata.normalize('NFD',s); s=''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z]','',s.lower().replace('j','i').replace('v','u'))
w=json.load(open('/home/claude/latein/bestand/woerter.json',encoding='utf8'))
# Tokenliste unserer Buchwörter inkl. Wendungen
toks=collections.defaultdict(set)
for x in w:
    for t in re.split(r'[\s,;/()\n…\.!?]+', x['buch_latein']):
        n=norm(t)
        if n: toks[n].add((x['id'],x['buch_latein'][:45],x['art']))
def hinweis(d):
    first=d['headword'].split()[0].strip(',;')
    k=norm(first)
    if len(k)<4: return ''
    stem=k[:-2] if len(k)>5 else k[:-1]
    hits=[]
    for t,v in toks.items():
        if t.startswith(stem) and abs(len(t)-len(k))<=4:
            for i in v:
                hits.append(i)
    hits=sorted(set(hits))[:3]
    return '; '.join(f"{i[0]}: {i[1]} ({i[2]})" for i in hits)
miss=[d for d in dcc if d['treffer'] is None]
for d in miss: d['hinweis']=hinweis(d)
miss.sort(key=lambda d:(-d['n_listen'], d['rank']))
print(len(miss))
for d in miss[:70]:
    print(d['n_listen'], d['rank'], d['headword'].split(',')[0][:30], '|', d['pos'][:4], '|', d['eng'][:35], '|RLP',d['in_rlp'][:1],'KWS',len(d['in_kws'])>0,'OCR',len(d['in_ocr'])>0,'|',d['hinweis'][:90])
pickle.dump(miss,open(BASE+'miss.pkl','wb'))
print(collections.Counter(d['n_listen'] for d in miss))
