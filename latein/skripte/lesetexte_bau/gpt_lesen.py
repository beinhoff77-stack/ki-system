import json,re,sys
def lies(fn):
    s=open(fn,encoding='utf-8').read()
    dec=json.JSONDecoder()
    i=0;out=[];vor=None
    # Vorspann = bis zum ersten Zeilenanfang mit { oder [
    m=re.search(r'^[\[{]',s,re.M)
    vor=s[:m.start()] if m else s
    i=m.start() if m else len(s)
    while i<len(s):
        m=re.compile(r'[\[{]').search(s,i)
        if not m: break
        try:
            o,e=dec.raw_decode(s,m.start())
            out.append(o);i=e
        except Exception as ex:
            i=m.start()+1
    return vor.strip(),out
if __name__=='__main__':
    for n in sys.argv[1:]:
        v,o=lies(n)
        print(n,'VOR:',v[:400]);print(' objekte',[type(x).__name__+(str(len(x)) if isinstance(x,list) else '') for x in o])
        for x in o:
            for y in (x if isinstance(x,list) else [x]):
                print('   ',y.get('band'),y.get('lektion'),y.get('seiten'),[(t.get('seite'),t.get('titel')[:25]) for t in y.get('lesetexte',[])] , list(y.keys())[:3] if 'lektion' not in y else '')
