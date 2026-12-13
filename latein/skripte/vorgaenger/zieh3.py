import json
d=json.load(open('/home/claude/latein/bestand/lernziele.json'))
w=['G-B1-L10-G1F','G-B1-L10-G2F','G-B1-L10-G2S','G-B1-L11-G1F','G-B1-L11-G+F','G-B1-L12-G1S','G-B1-L12-G1F','G-B1-L12-G+S','G-B1-L07-G2F','G-B1-L08-G+F','G-B1-L01-G3Fb','G-B1-L04-G2F']
for x in d:
    if x['id'] in w: print(x['id'],x['regel'][:420],'\n')
