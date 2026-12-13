import json, re, sys, copy, collections
sys.path.insert(0,'/home/claude/skripte/feinarbeit4')
import s1_entscheidungen as E
EING='/home/claude/skripte/feinarbeit4/eingang/'
U={u['id']:u for u in json.load(open(EING+'uebungen.json'))}
Z1=json.load(open(EING+'uebung_ziel_zuordnung.json'))
LZ=json.load(open(EING+'lernziele.json'))
GOALS={g['id']:g for g in LZ if g['typ']!='schritt'}
old={z['uebung_id']:z for z in Z1['zuordnungen']}
order=[z['uebung_id'] for z in Z1['zuordnungen']]

def full(g,band):
    if g.startswith('Z-'): return g
    m=re.match(r'^B(\d):(.*)$',g)
    if m: return 'Z-B%s-%s'%(m.group(1),m.group(2))
    return 'Z-B%d-%s'%(band,g)
def lesson_of(gid):
    g=GOALS[gid]; return (g['band'],g['lektion'])
def bound(i):
    u=U[i]; b=u['band']
    if u['art']=='lektionsuebung': return (b,u['lektion'])
    m=re.match(r'^U-B(\d)-Z(\d+)(?:-(\d+))?-(\d+)$',i)
    if b==1:
        sec=int(m.group(2)); nr=int(m.group(4)) if m.group(3) is None else int(m.group(4))
        # B1: U-B1-Z35-01 -> group(2)=35, group(3)=None, group(4)=01 ... regex: Z(\d+)(?:-(\d+))?-(\d+)
        tab={35:[(5,2),(9,4),(99,5)],61:[(4,7),(7,9),(99,10)],87:[(4,12),(7,14),(99,15)],119:[(6,17),(9,19),(99,21)],140:[(99,24)],148:[(99,24)]}
        for lim,l in tab[sec]:
            if nr<=lim: return (1,l)
    else:
        return (b,int(m.group(3)))
def to_int_nr(i): return int(i.split('-')[-1])

new={}
log=[]   # Protokollzeilen
for i in order: new[i]=copy.deepcopy(old[i]); new[i]['stand']='fassung1'
touched=collections.defaultdict(list)
def fmt(e): return '%s [%s%s]'%(', '.join(x.replace('Z-','',1) for x in e['ziele_zugeordnet']) or '-', e['sicherheit'], (' +W-Bereich L%d-%d'%tuple(e['wortschatz_bereich'])) if e.get('wortschatz_bereich') else '')
rank={'hoch':2,'mittel':1,'nicht_zugeordnet':0}
for d in E.D:
    i=d['id']; assert i in new, i
    e=new[i]; b=U[i]['band']; before=fmt(e)
    if d['mode']=='set':
        assert old[i]['sicherheit']=='niedrig' or d['cat']=='e', i
        e['ziele_zugeordnet']=[full(g,b) for g in d['goals']]
        e['sicherheit']=d['s']; e['quelle_zuordnung']='fachlich'; e['begruendung']=d['b']
        e.pop('grund_ohne_ziel',None)
        if d.get('wb'): e['wortschatz_bereich']=d['wb']
        if d.get('f'): e['faehigkeit']=d['f']
    elif d['mode']=='none':
        assert old[i]['sicherheit']=='niedrig' and not old[i]['ziele_zugeordnet'], i
        e['ziele_zugeordnet']=[]; e['sicherheit']='nicht_zugeordnet'; e['grund_ohne_ziel']=d['grund']; e['anmerkung_nachbesserung']=d['b']
    elif d['mode']=='add':
        gs=[full(g,b) for g in d['goals']]
        for g in gs:
            if g not in e['ziele_zugeordnet']: e['ziele_zugeordnet'].append(g)
        assert len(e['ziele_zugeordnet'])<=5, i
        e['ergaenzte_ziele']=e.get('ergaenzte_ziele',[])+gs
        e['begruendung_ergaenzung']=d['b']
        if rank[d['s']]<rank[old[i]['sicherheit']]: e['sicherheit_ergaenzung']=d['s']
    elif d['mode']=='rem':
        gs=[full(g,b) for g in d['goals']]
        for g in gs: e['ziele_zugeordnet'].remove(g)
        e['entfernte_ziele']=gs; e['begruendung_korrektur']=d['b']
    elif d['mode']=='rep':
        rs=[full(g,b) for g in d['rem']]; gs=[full(g,b) for g in d['goals']]
        for g in rs: e['ziele_zugeordnet'].remove(g)
        for g in gs: e['ziele_zugeordnet'].append(g)
        e['entfernte_ziele']=rs; e['ergaenzte_ziele']=gs; e['sicherheit']=d['s']; e['begruendung_korrektur']=d['b']
    e['stand']='nachbesserung_11_12'
    touched[i].append(d)
    log.append(dict(id=i,cat=d['cat'],mode=d['mode'],alt=before,neu=fmt(e),grund=d['b'],grund_ohne=d.get('grund')))
# alle niedrig behandelt?
rest=[i for i in order if new[i]['sicherheit']=='niedrig']
assert not rest, rest
# Reihenfolge der Felder angenehm
out={'stand':'2026-12-10','fassung':2,'hinweis':'Fassung 2 (nachbesserung_11_12). Fassung 1 liegt in alt_v1/uebung_ziel_zuordnung_fassung1.json. Feld wortschatz_bereich [von,bis] = Wortschatz-Ziele Z-B<band>-L<n>-W aller Lektionen von..bis des Bandes der Übung (statt Einzelziele). sicherheit nicht_zugeordnet = kein Ziel; Grund in grund_ohne_ziel.','zuordnungen':[new[i] for i in order]}
json.dump(out,open('/home/claude/skripte/feinarbeit4/arbeit/zuordnung_v2.json','w'),ensure_ascii=False,indent=1)
json.dump(log,open('/home/claude/skripte/feinarbeit4/arbeit/log.json','w'),ensure_ascii=False,indent=1)
print('ok',len(log),'Aenderungen an',len(touched),'Eintraegen')
