import json,sys,re
U={u['id']:u for u in json.load(open('../eingang/uebungen.json'))}
Z={z['uebung_id']:z for z in json.load(open('../eingang/uebung_ziel_zuordnung.json'))['zuordnungen']}
G={g['id']:g for g in json.load(open('../eingang/lernziele.json')) if g['typ']!='schritt'}
def show(i):
    u=U[i]; z=Z.get(i)
    b=u['band']
    print('%s | %s | %s | %s | sym=%s | %s -> %s [%s]'%(i.replace('U-',''),u['taetigkeit'],u['thema'],u['loesungsart'],u['symbole_roh'],z['faehigkeit'] if z else '-',[x.replace('Z-B%d-'%b,'') for x in z['ziele_zugeordnet']] if z else '-', z['sicherheit'] if z else '-'))
for a in sys.argv[1:]:
    if a.startswith('Z-'):
        g=G[a]; print('\n## ZIEL',a,'|',g.get('art'),'|',g['text'][:200])
    else:
        # lesson tag like B1-L05 or id
        if re.match(r'^B\d-L\d+$',a):
            for i in sorted(U):
                if i.startswith('U-'+a+'-') and i in Z: show(i)
        else:
            show('U-'+a)
