import re
PRE_VAR={
'ab-':['ab','abs','au','a'],'ad-':['ad','ac','af','ag','al','an','ap','ar','as','at'],
'circum-':['circum'],'con-':['con','com','col','cor','co'],'contra-':['contra'],'dē-':['de'],
'dis-':['dis','dif','di'],'ex-':['ex','ef','e'],'in- (hinein)':['in','im','il','ir'],'inter-':['inter'],
'ob-':['ob','oc','of','op','o'],'per-':['per'],'prae-':['prae'],'prō-':['pro','prod','por'],
're-':['re','red'],'sub-':['sub','suc','sup','sus','sur','suf'],'super-':['super'],'trāns-':['trans','tra'],'sē-':['se']}
ORDER=['circum-','contra-','inter-','super-','prae-','trāns-','sub-','ex-','con-','dis-','per-','prō-','re-','ab-','ad-','in- (hinein)','ob-','dē-','sē-']
BED={'ab-':'weg, von … weg','ad-':'hin, heran, zu','circum-':'rings herum','con-':'zusammen, mit (auch verstärkend)','contra-':'gegen',
'dē-':'von … herab, weg; ab-','dis-':'auseinander, weg','ex-':'heraus, aus','in- (hinein)':'hinein, hinauf, gegen','inter-':'zwischen, dazwischen',
'ob-':'entgegen, gegen, vor','per-':'durch, hindurch; ganz (verstärkend)','prae-':'vor, voran','prō-':'vor, vorwärts, hervor',
're-':'zurück, wieder','sub-':'unter, von unten, darunter','super-':'über, darüber hinaus','trāns-':'hinüber, hindurch','sē-':'beiseite, weg'}
def skel(s):
    s=re.sub(r'(ae|oe|au|eu)','_',s)
    s=re.sub(r'[aeiou_]','',s)
    return s
def stem(s):
    return re.sub(r'(ere|are|ire|ari|eri|iri|i|e|a|um|us|)$','',s)
BASIC={'ab','ad','con','dis','ex','in','inter','ob','per','prae','pro','re','sub','super','trans','circum','contra','de','se','prod','red','abs'}
def ok_variant(v,rest):
    if v in BASIC: 
        if v=='in' : return True
        return True
    if v in ('a',): return rest[0] in 'mv'
    if v=='au': return rest.startswith('f')
    if v=='o': return rest[0]=='m'
    if v=='e': return rest[0] in 'vbdgilmnrjv' 
    if v=='co': return rest[0] in 'aeiougn'
    if v=='di': return rest[0] in 'mvlgn'
    if v=='tra': return rest[0] in 'dn'
    if v=='por': return rest[0]=='r'
    if v=='im': return rest[0] in 'pmb'
    return rest[0]==v[-1]
def prefix_proposals(g):
    out=[]
    for code in ORDER:
        for v in sorted(PRE_VAR[code],key=len,reverse=True):
            if g.startswith(v) and len(g)-len(v)>=3:
                rest=g[len(v):]
                if v in ('ab','ad') and False: pass
                if ok_variant(v,rest): out.append((code,v,rest))
    return out
def match(rest,x):
    if rest==x: return True
    a=skel(stem(rest)); b=skel(stem(x))
    if not a or not b: return False
    if len(a)<3 or len(b)<3: return a==b
    return a[:3]==b[:3]
