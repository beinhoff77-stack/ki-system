import json,re,sys
sys.argv=['x']
exec(open('pruefung_latein.py').read().split("funde=[]")[0])   # gleiche Erkennung
protokoll=[]
def kuerze(s):
    run=0;start=None;toks=list(re.finditer(r"[A-Za-zÄÖÜäöüßāēīōūĀĒĪŌŪăĕĭŏŭ]+",s));rs=[]
    for m in toks:
        if latein(m.group()):
            run+=1; rs.append(m)
            if run==9:
                cut=rs[7].end(); t=s[:cut].rstrip(' ,;')+' …'
                if t.count('(')>t.count(')'): t+=')'
                return t
        else: run=0; rs=[]
    return s
def setp(o,p,v):
    for k in p[:-1]: o=o[k]
    o[p[-1]]=v
for p,s in strs:
    if 'titel' in p or p[-1] in('abschnitt','quelle_datei'): continue
    n=kuerze(s)
    if n!=s:
        setp(d,p,n); protokoll.append({'pfad':'/'.join(map(str,p)),'vorher_woerter_laenge':len(tok(s)),'neu':n})
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)
json.dump(protokoll,open('/home/claude/skripte/lesetexte_bau/kuerzungen_protokoll.json','w'),ensure_ascii=False,indent=1)
print(len(protokoll),'gekürzt')
