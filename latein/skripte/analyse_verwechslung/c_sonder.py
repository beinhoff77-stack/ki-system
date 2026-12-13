import sys, json, re; sys.path.insert(0,'/home/claude/skripte/analyse_verwechslung')
from lib import *
L={x['lemma_id']:x for x in lemmata()}
forms=json.load(open('/home/claude/skripte/analyse_verwechslung/c_formen_roh.json'))
G3=lade('band3/formen/band3_formen_buch_konsens.json'); T=G3['tabellen']
def F(form,lid,lesart,ab,art):
    form=form.strip()
    if not form or ' ' in form or '/' in form or form in('–','-') or lid not in L: return
    forms.append({'form':form,'form_roh':strip(form),'lemma_id':lid,'lesart':lesart,'ab_lektion':max(ab,L[lid]['erste_einfuehrung']['lektion']),'form_art':art})
def cell(f):
    if f.get('status')=='strittig': return None
    return f.get('form')
def clean(c):
    if not c: return None
    c=c.split(' (')[0].replace('-','').replace('!','').strip()
    if c in('–','') : return None
    if ',' in c or 'sum' in c.split() : return None
    return c
# Pronomen (Tab. 9,10,11,12,13,14,15,17)
SPEC=[(9,0,'L-hic-2',28),(9,3,'L-ille',28),(9,6,'L-iste',46),(10,0,'L-is',10),(10,3,'L-idem',41),(10,6,'L-ipse',40),(11,0,'L-qui',12),
 (13,0,'L-aliquis',57),(13,3,'L-aliquis',57),(14,0,'L-quidam',60),(15,3,'L-nullus',19),(17,0,'L-unus',19),(17,3,'L-duo',19),(17,6,'L-tres',19)]
for tidx,c0,lid,lek in SPEC:
    for z in T[tidx]['zeilen']:
        lab=z['bezeichnung']
        for g,ci in enumerate(range(c0,c0+3)):
            if ci>=len(z['formen']): continue
            f=clean(cell(z['formen'][ci]))
            if f: F(f,lid,f"{lab} ({'mfn'[g]}.)",lek,'Pronomen')
for z in T[12]['zeilen']:
    for g,ci in enumerate(range(3)):
        f=clean(cell(z['formen'][ci])); 
        if f: F(f.replace('?',''),'L-quis',f"{z['bezeichnung']} ({'mfn'[g]}.)",47,'Pronomen')
# Personalpronomina (von Hand nach Tab. 7)
PP=[('L-ego',[('ego','Nom. Sg.'),('mihi','Dat. Sg.'),('mē','Akk./Abl. Sg.')],10),('L-tu',[('tū','Nom. Sg.'),('tibi','Dat. Sg.'),('tē','Akk./Abl. Sg.')],10),
    ('L-nos',[('nōs','Nom./Akk. Pl.'),('nōbīs','Dat./Abl. Pl.')],10),('L-vos',[('vōs','Nom./Akk. Pl.'),('vōbīs','Dat./Abl. Pl.')],10),('L-se',[('sē','Akk./Abl. (reflexiv)'),('sibi','Dat. (reflexiv)')],20)]
for lid,fl,l in PP:
    for f,lab in fl: F(f,lid,lab,l,'Pronomen')
# Sonderkonjugationen (Tab. 33-37)
def sonder(tidx,colmap,lek_l,lek_r=None):
    t=T[tidx]
    for z in t['zeilen']:
        lab=z['bezeichnung']
        if lab.startswith('Imp.') : left,right,pers=lab,None,''
        else:
            if ' – ' in lab: head,pers=lab.split(' – '); 
            else: head,pers=lab,''
            if '|' in head: left,right=[h.strip() for h in head.split('|')]
            else: left,right=head,None
        for ci,(lid,side,passiv) in colmap.items():
            if ci>=len(z['formen']): continue
            f=clean(cell(z['formen'][ci]))
            if not f: continue
            tn=left if side=='L' else right
            if tn is None: continue
            label=f"{tn} {'Pass.' if passiv else 'Akt.'} {pers}".strip()
            lk=lek_l if side=='L' else (lek_r or lek_l)
            F(f.replace('nōn vīs','nōnvīs') if False else f,lid,label,lk,'Verb (Sonderkonjugation)')
sonder(33,{0:('L-esse','L',False),1:('L-posse','L',False),2:('L-esse','R',False),3:('L-posse','R',False)},5,13)
sonder(34,{0:('L-velle','L',False),1:('L-nolle','L',False),2:('L-malle','L',False),3:('L-velle','R',False),4:('L-nolle','R',False),5:('L-malle','R',False)},14,14)
sonder(35,{0:('L-ire','L',False),1:('L-ire','R',False)},21,21)
sonder(36,{0:('L-ferre','L',False),1:('L-ferre','L',True),2:('L-ferre','R',False)},49,49)
sonder(37,{0:('L-fieri','L',False)},64,64)
json.dump(forms,open('/home/claude/skripte/analyse_verwechslung/c_formen_alle.json','w'),ensure_ascii=False)
print(len(forms))
