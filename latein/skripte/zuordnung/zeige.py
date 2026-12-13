import json,sys
B='/home/claude/latein/bestand/'
U=json.load(open(B+'uebungen.json'));Z=json.load(open(B+'lernziele.json'))
def ziele(band,lek):
    out=[]
    for z in Z:
        if z['band']==band and z.get('lektion')==lek:
            if z['typ']=='schritt': out.append(f"S {z['id'][5:]} {z['titel']}")
            else: out.append(f"  {z['id'].split('-',3)[-1] if False else z['id']} [{z.get('art','')}] {z.get('text','')[:110]}")
    return out
def ueb(band,lek):
    for u in U:
        if u['art']=='lektionsuebung' and u['band']==band and u['lektion']==lek:
            ck=','.join(k.replace(f'Z-B{band}-L{lek:02d}-','') for k in u['ziel_kandidaten'])
            print(f"{u['id'][5:]}|{u['taetigkeit'][:150]}|T:{u['thema']}|{u['loesungsart']}|S:{u['symbole']}|K:{ck}")
if __name__=='__main__':
    band=int(sys.argv[1])
    for lek in map(int,sys.argv[2:]):
        print(f"=== B{band} L{lek}")
        print('\n'.join(ziele(band,lek)))
        print('--')
        ueb(band,lek)
