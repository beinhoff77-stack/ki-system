import json
d=json.load(open('/home/claude/paket/Adeamus 1 Formen Musterwoerter.json'))
w=d['woerter']
def show(k,n=40):
    print('==',k)
    for x in w[k]['formen'][:n]: print(x['nr'],x['bezeichnung'],x['formen'])
show('dominus'); show('bonus',14); show('ingens',14); show('is',30); show('amo',14)
