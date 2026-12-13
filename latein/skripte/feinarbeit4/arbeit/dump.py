import json,sys
U={u['id']:u for u in json.load(open('eingang/uebungen.json'))}
Z={z['uebung_id']:z for z in json.load(open('eingang/uebung_ziel_zuordnung.json'))['zuordnungen']}
ids=[i for i in Z if Z[i]['sicherheit']=='niedrig' or U[i]['art']=='zwischen_uebung']
print(len(ids),file=sys.stderr)
cur=None
out=[]
for i in ids:
    u=U[i]; z=Z[i]
    key=(u['art'],u.get('abschnitt'))
    if u['art']=='zwischen_uebung':
        if key!=cur: out.append('\n=== B%d %s (S.%s)'%(u['band'],u['abschnitt'],u['seite'])); cur=key
        h='%s'%i.replace('U-','')
    else:
        h='%s'%i.replace('U-','')
    out.append('%s | %s | %s | %s | sym=%s | %s -> %s [%s/%s]'%(h,u['taetigkeit'],u['thema'],u['loesungsart'],u['symbole_roh'],z['faehigkeit'],[x.replace('Z-B%d-'%u['band'],'') for x in z['ziele_zugeordnet']],z['sicherheit'],z['quelle_zuordnung']))
open('arbeit/dump_%s.txt'%sys.argv[1],'w').write('\n'.join(out))
