import json,collections
d=json.load(open('/home/claude/paket/Adeamus 1 Formen Musterwoerter.json'))
print(d['hinweise'])
w=d['woerter']
for k in ['amo','sum','possum','eo','fero','is','nolo','malo','capio','ingens','celer','mare']:
    bz=[x['bezeichnung'] for x in w[k]['formen']]
    print('\n==',k,len(bz))
    # print summary categories
    cats=collections.Counter(b.split(' ')[0] if not b[0].isupper() else ' '.join(b.split(' ')[:3]) for b in bz)
    print(bz[:3], '...', bz[-3:])
    # unique non-case words
    keys=collections.Counter(' '.join(x for x in b.split() if x not in('Singular','Plural','Nominativ','Genitiv','Dativ','Akkusativ','Ablativ','Vokativ','1.','2.','3.','Person','Maskulinum','Femininum','Neutrum')) for b in bz)
    print(dict(keys))
