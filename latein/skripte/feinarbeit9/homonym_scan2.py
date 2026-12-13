import json,re,unicodedata,collections
B='/home/claude/latein/bestand/'
D=json.load(open(B+'lemmata.json')); L=D['lemmata']
def strip(s):
    s=unicodedata.normalize('NFD',s); return ''.join(c for c in s if unicodedata.category(c)!='Mn').lower()
# A) gleiche Schreibung, getrennte Lemmata, nicht in homonym_entscheidungen
hom={i for h in D['homonym_entscheidungen'] for i in h['lemma_ids']}
g=collections.defaultdict(list)
for a in L: g[strip(a['grundform'])].append(a)
print('A: gleiche Schreibung ohne Homonym-Eintrag')
for k,v in g.items():
    if len(v)>1 and not all(x['lemma_id'] in hom for x in v):
        print(' ',k,[ (x['lemma_id'],x['wortart'],x['auftreten'][0]['buch_deutsch'][:30]) for x in v])
# B) Formgleichheit Lemma-Grundform mit Formen anderer Lemmata nicht pruefbar; Stichwortgleiche Lemma-IDs mit Suffix
print('B: lemma_ids mit -1/-2 ausserhalb der 12 Gruppen')
print([a['lemma_id'] for a in L if re.search(r'-\d$',a['lemma_id']) and a['lemma_id'] not in hom])
# C) paarweise disjunkte deutsche Bedeutungen innerhalb eines Lemmas (>=2 Auftreten)
def tok(de):
    de=re.sub(r'\(.*?\)',' ',de.lower()); return {t for t in re.findall(r'[a-zäöüß]{4,}',de)}
print('C: Lemmata mit >=3 Bedeutungsangaben ohne gemeinsame Wortstamm-Tokens zwischen irgendeiner Zeilenpaarung')
n=0
for a in L:
    bs=[b['deutsch'] for b in a['bedeutungen_gesamt']]
    if len(bs)<2: continue
    for i in range(len(bs)):
        for j in range(i+1,len(bs)):
            t,u=tok(bs[i]),tok(bs[j])
            if t and u and not(t&u):
                n+=1;print(' ',a['lemma_id'],'|',bs[i][:50].replace('\n','/'),'<>',bs[j][:50].replace('\n','/'));break
        else: continue
        break
print(n)
