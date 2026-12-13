import json,sys
d='/home/claude/latein/band2/grammatik/'
g=json.load(open(d+'band2_grammatik_GPT.json'))['eintraege']
h=json.load(open(d+'band2_grammatik_L26-37_A.json'))['eintraege']+json.load(open(d+'band2_grammatik_L38-50_A.json'))['eintraege']
a,b=int(sys.argv[1]),int(sys.argv[2])
for L in range(a,b+1):
    print('=========== LEKTION',L)
    for tag,lst in (('G',g),('H',h)):
        for e in lst:
            if e['lektion']==L:
                print(f"--[{tag}] {e['schritt']} S.{e['seite']} | {e['titel']}")
                print(' R:',e['regel'])
                print(' K:',' / '.join(k['art']+': '+k['text'] for k in e['kann']))
                if e.get('unsicher'): print(' U:',e['unsicher'])
