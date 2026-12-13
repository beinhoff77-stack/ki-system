import sys; sys.path.insert(0,'/home/claude/skripte/analyse_verwechslung')
from lib import *
import re
L=lemmata()
SONDER_V={'esse','posse','velle','nolle','malle','ire','ferre','fieri','adesse','abesse','deesse','interesse','praeesse','superesse','prodesse','obesse'}
def ang(x): return x['stammformen_voll']['angabe'].replace('\n',' ')
def vklasse(x):
    g=strip(x['grundform']).split('/')[0]
    a=ang(x)
    parts=[p.strip() for p in re.sub(r'\(.*?\)','',a).split(';')[0].split(',')]
    inf=strip(parts[0]) if parts else g
    p1=strip(parts[1]) if len(parts)>1 else ''
    if g in SONDER_V or inf.endswith('ferre') or inf.endswith('esse') or inf in('ire','fieri') or (inf.endswith('ire') and p1.endswith('eo') and len(p1)<=5):
        return 'Sonder'
    if inf.endswith('ari') : return 'Dep. a-Konj.'
    if inf.endswith('eri'): return 'Dep. e-Konj.'
    if inf.endswith('iri'): return 'Dep. i-Konj.'
    if p1.endswith('or') or inf.endswith('i') and p1.endswith('or'):
        return 'Dep. kons. Konj.'
    if inf.endswith('are'): return 'a-Konj.'
    if inf.endswith('ere'):
        # lang e? Buchstabenform ohne Laenge -> Grundform mit Laengenzeichen pruefen
        orig=parts[0] if parts else x['grundform']
        if orig.endswith('ēre'): return 'e-Konj.'
        if p1.endswith('io') : return 'kons. Konj. (i)'
        return 'kons. Konj.'
    if inf.endswith('ire'): return 'i-Konj.'
    if inf.endswith('re') : return 'Sonder'
    return 'Sonder' if x['lemma_id'] in ('L-quaeso','L-licet','L-oportet','L-constat','L-inquam','L-pudet','L-aio','L-decet','L-meminisse','L-odisse','L-libet') else None
def nklasse(x):
    a=ang(x).replace(';',',')
    g=x['grundform']; s=strip(g)
    gen=x.get('genus') or []
    if re.search(r', -(ae|ārum)\b',a): return 'a-Dekl.'
    if s.endswith('ae') and ('Pl.' in a): return 'a-Dekl.'
    if s in ('liberi','superi'): return 'o-Dekl. (m.)'
    if s=='cornu': return 'u-Dekl.'
    if s in('parentes','maiores','patres'): return 'kons. Dekl. (m./f.)'
    if s=='moenia': return 'kons. Dekl. (n.)'
    if s=='vis': return 'Sonder'
    if (s.endswith('or') or s=='fur') and any('m' in g for g in gen): return 'kons. Dekl. (m./f.)'
    if re.search(r', -ae\b',a): return 'a-Dekl.'
    if re.search(r', -ōrum\b',a): return 'o-Dekl. (n.)' if 'n' in gen else 'o-Dekl. (m.)'
    if re.search(r', -ī\b',a): return 'o-Dekl. (n.)' if 'n' in gen else 'o-Dekl. (m.)'
    if re.search(r', -ūs\b',a) or re.search(r', -us\b',a): return 'u-Dekl.'
    if re.search(r',\s*\w*[eē][iī]\b',a): return 'e-Dekl.'
    if re.search(r',\s*\S*is\b',a) or re.search(r',\s*-is\b',a) or re.search(r',\s*-um\b',a) or re.search(r',\s*-ium\b',a):
        return 'kons. Dekl. (n.)' if 'n' in gen else 'kons. Dekl. (m./f.)'
    # ohne Genitivangabe
    if s.endswith('a') and 'f' in gen: return 'a-Dekl.'
    if (s.endswith('us') or s.endswith('um') or s.endswith('er') or s.endswith('ir')) : return 'o-Dekl. (n.)' if s.endswith('um') else 'o-Dekl. (m.)'
    if g.endswith('ūs'): return 'u-Dekl.'
    if g.endswith('ēs') and 'f' in gen: return 'e-Dekl.'
    return None
def aklasse(x):
    a=ang(x).replace('\n',' ')
    if re.search(r'-a, -um|, -a, -um|, -ra, -rum|, -era, -erum',a) or re.search(r', -a\b',a): return 'a/o-Adj.'
    if 'indekl' in a: return 'indekl.'
    if x['lemma_id'] in ('L-pulcher','L-miser','L-dexter','L-sinister','L-sacer','L-asper','L-creber','L-ater','L-liber-2'): return 'a/o-Adj.'
    if x['lemma_id'] in ('L-superior','L-inferior','L-singularis','L-caelestis'): return 'kons. Adj.'
    if re.search(r'Gen\.',a) or re.search(r', \w+e\b',a) or re.search(r'\w+is, \w+e',a) or 'ācer' in a : return 'kons. Adj.'
    return None
def klasse(x):
    w=x['wortart']
    if w.startswith('verb'): return vklasse(x)
    if w=='substantiv': return nklasse(x)
    if w=='adjektiv': return aklasse(x)
    return None
if __name__=='__main__':
    import collections
    c=collections.Counter(); un=[]
    for x in L:
        k=klasse(x)
        if x['wortart'] in('verb','verb (unpersoenlich)','verb (defektiv)','substantiv','adjektiv'):
            c[(x['wortart'][:4],k)]+=1
            if k is None: un.append((x['lemma_id'],ang(x)))
    for kk,v in sorted(c.items(),key=lambda t:str(t)): print(kk,v)
    print(len(un)); print(un[:80])
