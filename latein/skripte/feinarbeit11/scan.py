import json,re
d=json.load(open('/home/claude/latein/bestand/lernziele.json'))
G=[e for e in d if e['typ']=='schritt']
PAT=[('S.<Zahl>',r'\bS\.\s?\d+'),('Ü<Zahl>',r'Ü\s?\d+'),('Üb',r'\bÜb(?![a-zäöüß])\s?\d*[a-z]?'),('T<Zahl>',r'\bT\s?\d+(\.\d+)?'),
('Kasten',r'Kasten'),('Tabelle',r'[Tt]abelle'),('siehe Tabelle',r'siehe\s+Tabelle'),('L<Zahl> G',r'\bL\s?\d+\s?G'),
('Formen-Verweis',r'(siehe|unter|vgl\.)\s+Formen|auch\s+unter\s+Formen'),('Grafik/Bild',r'Grafik|\bBild\b'),('Randhinweis',r'Randhinweis|Randmerksatz'),
('Geschafft-Bezug',r'Geschafft!?[-\s]*(Kasten|\()|\(S\.\d+\)|Geschafft!\)')]
ABK={'z','d','B','Pl','Sg','Akk','Nom','Gen','Dat','Abl','kons','vgl','u','a','bzw','usw','od','m','f','n','Inf','Pers','Nr','S','ggf','Pron','Konj','Ind'}
def sents(t):
    out=[];start=0
    for m in re.finditer(r'[.!?]\s+',t):
        pre=t[start:m.start()+1]
        tok=re.findall(r'(\S+)$',t[:m.start()+1])[0].rstrip('.!?')
        nxt=t[m.end():m.end()+1]
        if m.group()[0]=='.' and (tok in ABK or len(tok)<=1): continue
        if m.group()[0]=='.' and tok.isdigit() : continue
        out.append(t[start:m.end()].rstrip()); start=m.end()
    if start<len(t): out.append(t[start:])
    return out
def stellen(e):
    yield 'regel',e['regel']
    for t in e.get('teilkarten',[]) or []:
        yield 'teilkarte #%d'%t['nr'],t['text']
def treffer():
    out=[]
    for e in G:
        for ort,t in stellen(e):
            for s in sents(t):
                ms=[n for n,p in PAT if re.search(p,s)]
                if ms: out.append(dict(id=e['id'],ort=ort,muster=ms,satz=s))
    return out
if __name__=='__main__':
    o=treffer()
    for i,x in enumerate(o): print(i,x['id'],x['ort'],x['muster'],'|',x['satz'])
    print(len(o))
