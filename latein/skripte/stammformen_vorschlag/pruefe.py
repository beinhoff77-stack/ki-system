import json,re,unicodedata
from collections import Counter
P='/home/claude/latein/plan/formen_erzeugung/'
d=json.load(open(P+'stammformen_luecke.json'))
E={x['lemma_id']:x for x in d['verben']['einzelfaelle'] if x['status']!='geschlossen'}
V=json.load(open(P+'stammformen_vorschlag_autor.json'))['eintraege']
ids=[v['kennung'] for v in V]
fehler=[]
if len(V)!=219: fehler.append('Anzahl %d'%len(V))
if sorted(ids)!=sorted(E): fehler.append('Kennungen weichen ab')
if len(set(ids))!=len(ids): fehler.append('doppelt')
def na(s): return ''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c))
for v in V:
    x=E[v['kennung']]; ang=re.sub(r'\s+',' ',x['angabe_bestand'])
    if v['infinitiv']!=x['nennform']: fehler.append(('inf',v['kennung']))
    voll=', '.join([v['infinitiv'],v['praesens'],v['perfekt']])
    for t in [t.strip() for t in re.sub(r'\([^)]*\)','',ang).split(',')]:
        if t and t!='–' and t not in voll: fehler.append(('angabe',v['kennung'],t))
    for q in x['perfekt_quellen']:
        if q[1] not in v['perfekt'] and na(q[1])!=na(v['perfekt'].split()[0]): fehler.append(('quelle',v['kennung'],q[1]))
    for q in x['praesens_quellen']:
        if q[1]!=v['praesens']: fehler.append(('praes',v['kennung'],q[1]))
    if '?' in v['praesens'] or not v['perfekt']: fehler.append(('leer',v['kennung']))
    if v['sicherheit']=='unsicher' and not v['begruendung']: fehler.append(('grund',v['kennung']))
print('Fehler:',fehler)
print(Counter(v['sicherheit'] for v in V))
