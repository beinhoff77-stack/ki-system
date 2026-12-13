# -*- coding: utf-8 -*-
"""Verb-Stammformen: Parsing, Konjugation, Perfektart (Skript) gegen Buchgruppe, Regelmaessigkeit."""
import sys; sys.path.insert(0,'/home/claude/skripte/analyse_aufwand')
from common import *

ESSE_FAM={'esse','adesse','abesse','prodesse','praeesse','interesse','deesse','superesse','posse'}
def konj_of(inf,praes,wortart):
    """Rueckgabe (konj, flags) ; konj in a,e,i,kons,kons_i,sonder,unpers,defekt"""
    n=nm(inf); pn=nm(praes or ''); fl=set()
    if wortart.startswith('verb (unpers'): return 'unpers',fl
    if wortart.startswith('verb (defekt'): return 'defekt',fl
    if n in ESSE_FAM: return 'sonder_esse',fl
    if n in ('velle','nolle','malle'): return 'sonder_velle',fl
    if n=='fieri': return 'sonder_fieri',fl
    if n.endswith('ferre'): return 'sonder_ferre',fl
    if n in ('meminisse','odisse'): return 'sonder_perfektpraesens',fl
    if n.endswith('ire') and pn.endswith('eo') and n not in('sepelire',): return 'sonder_ire',fl
    # Deponentien / Passivlemma
    if n.endswith('ari'): fl.add('dep'); return 'a',fl
    if n.endswith('eri'): fl.add('dep'); return 'e',fl
    if n.endswith('iri'): fl.add('dep'); return 'i',fl
    if n.endswith('i') and not n.endswith('are') :
        fl.add('dep'); return ('kons_i' if pn.endswith('ior') else 'kons'),fl
    if n.endswith('are'): return 'a',fl
    if n.endswith('ere') and (len(inf)>1 and inf[-3] in 'ē' or inf.endswith('ēre')): return 'e',fl
    if inf.endswith('īre'): return 'i',fl
    if n.endswith('ere'): return ('kons_i' if pn.endswith('io') else 'kons'),fl
    return 'sonst',fl
SEMIDEP={'gaudere','audere','solere','confidere','fieri','reverti'}
REDUP_END=['peperi','dedi','didi','steti','stiti','cucurri','peperci','tetigi','tigi','tetendi','pepuli','puli','fefelli','didici','poposci','cecidi','cidi']
def parse_verb(angabe,wortart):
    a=clean(angabe).replace('*','')
    ann=re.findall(r'\(([^)]*)\)',a)
    core=re.sub(r'\([^)]*\)','',a)
    toks=[t.strip() for t in core.split(',')]
    toks=[t for t in toks]
    d={'inf':toks[0] if toks else '', 'praes':None,'perf':None,'ppp':None,'ann':ann}
    if len(toks)>1: d['praes']=toks[1] or None
    if len(toks)>2: d['perf']=toks[2] or None
    if len(toks)>3: d['ppp']=toks[3] or None
    for k in ('praes','perf','ppp'):
        if d[k] is not None and not re.search(r'[A-Za-zāēīōū]',d[k]): d[k]=None
    d['inf']=d['inf'].split('/')[0]
    return d
def acc(x):
    x=unicodedata.normalize('NFD',x or '')
    x=''.join(c for c in x if c not in ('\u0301','\u0306'))
    return unicodedata.normalize('NFC',x)
def perf_stem_cut(praes):
    if not praes: return ''
    return re.sub(r'(iō|eō|ō)$','',acc(praes))
def perfart(inf,praes,perf):
    """Skript-Klassifikation nach dem Muster; Rueckgabe Name oder None"""
    if not perf: return None
    p=acc(perf); pn=nm(p)
    if nm(inf).endswith('tollere') or nm(inf).endswith('ferre'): return 'Suppletiv'
    if pn.endswith(' sum'): return 'Partizip (Deponens/Semideponens)'
    if not p.endswith('ī') and not p.endswith('i'): return 'Sonstiges'
    st=perf_stem_cut(praes); base=p[:-1]
    if st and base==st and not re.search(r'(.)\1$',''): return 'Perfekt ohne Veraenderung'
    if st and nm(base)==nm(st): return 'Dehnungsperfekt'
    if pn.endswith('si') or pn.endswith('xi'): return 's-Perfekt'
    if pn.endswith('ui') and not pn.endswith('qui') and not pn.endswith('gui'): return 'u-Perfekt'
    if pn.endswith('vi'): return 'v-Perfekt'
    if any(pn.endswith(e) for e in REDUP_END):
        ni=nm(inf)
        if (pn.endswith(('dedi','didi')) and nm(praes or '').endswith('do')) or pn.endswith(('steti','stiti')) or ni.endswith('currere') or ni.endswith(('parere','pellere','tangere','tingere','tendere','fallere','discere','poscere','parcere','cadere')):
            return 'Reduplikationsperfekt'
    if pn.endswith('ii'): return 'Perfekt ohne Veraenderung'
    return 'Dehnungsperfekt'
BUCH_ART=[('v-Perfekt','v-Perfekt'),('u-Perfekt','u-Perfekt'),('s-Perfekt','s-Perfekt'),('Reduplikationsperfekt','Reduplikationsperfekt'),('Dehnungsperfekt','Dehnungsperfekt'),('Perfekt ohne Veränderung','Perfekt ohne Veraenderung')]
def buch_art(gruppe):
    for k,v in BUCH_ART:
        if k in gruppe: return v
    if 'Deponentien' in gruppe: return 'Deponens'
    if 'Semideponentien' in gruppe: return 'Semideponens'
    if 'Sonderkonj' in gruppe: return 'Sonderkonjugation'
    if 'Perfektopr' in gruppe: return 'Perfektpraesens'
    if 'Unpers' in gruppe: return 'unpersoenlich'
    return gruppe
def load_tables():
    tabs={}
    for b in (1,2,3):
        F=jl(f'band{b}/formen/band{b}_formen_buch_konsens.json')
        for s in F['stammformen']:
            inf=re.sub(r'\([^)]*\)','',s['infinitiv']).replace('*','').strip().split('/')[0].strip(' ()')
            key=nm(inf)
            s=dict(s); s['band']=b
            tabs.setdefault(key,[]).append(s)
    return tabs
def best_table(entries):
    if not entries: return None
    entries=sorted(entries,key=lambda s:(bool(s.get('ppp')),bool(s.get('perfekt')),s['band']))
    return entries[-1]
