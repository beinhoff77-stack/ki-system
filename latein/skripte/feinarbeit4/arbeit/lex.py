import json,sys,unicodedata
def norm(s):
    s=unicodedata.normalize('NFD',s.lower())
    return ''.join(c for c in s if unicodedata.category(c)!='Mn')
W=json.load(open('/home/claude/skripte/feinarbeit4/eingang/woerter.json'))
L=json.load(open('/home/claude/skripte/feinarbeit4/eingang/lemmata.json'))['lemmata']
for q in sys.argv[1:]:
    nq=norm(q)
    found=False
    for l in L:
        if norm(l['grundform'])==nq or norm(l['grundform']).startswith(nq+' '):
            e=l['erste_einfuehrung']
            occ=[(a['band'],a['lektion'],a['art'][:4]) for a in l['auftreten']]
            print(q,'->',l['grundform'],'erste B%s L%s'%(e['band'],e['lektion']),'| alle:',occ[:8]); found=True
    if not found:
        for w in W:
            if nq in norm(w['buch_latein']) or nq==norm(w['stichwort']):
                print(q,'~',w['id'],w['art'],w['buch_latein'],'|',w['buch_deutsch'][:30]); found=True
    if not found: print(q,'-- nichts')
