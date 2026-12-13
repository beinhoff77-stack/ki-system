import sys,random
sys.path.insert(0,'/home/claude/skripte/analyse_bruecken_v2')
import build
d,out,P=build.build()
A=[o for o in out if o['klasse_neu']=='A']
random.seed(1215)
S=random.sample(A,60)
for k,o in enumerate(S,1):
    tr=[b['wort'] for b in o['bruecken_bewertet'] if b['traegt'].startswith('trägt') and not b['gestrichen'] and (b['stufe_bekanntheit'] in 'SG')]
    ab=o['ableitung_bewertet']
    print(k,o['lemma_id'],o['grundform'],'=',o['deutsch'][:40],'| Brücken:',tr,'| Abl:',(ab['text'],ab['urteil']) if ab and ab['urteil']=='durchsichtig' else '-')
