# Teil B Gesamtlauf. python3 -I
import sys; sys.path.insert(0,'/home/claude/skripte/feinarbeit7')
from laengen_pruefen import *
from handurteile import H,F,M,E,X
OUTD='/home/claude/latein/bestand'
KEEP_FLIESS={'cupite','misissem','narrat'}
def lauf(suffix=''):
    R,st=build_ref(); G=grammar_fields(suffix=suffix); recs=analyse(G,R); GV=deutsch_vokabular()
    hits=sammle(recs,R,G,GV)
    hits=[h for h in hits if not (h['klasse']==2 and h.get('fliesstext') and h['wortform_join'] not in KEEP_FLIESS)]
    # interne Schreibweisen
    var=collections.defaultdict(collections.Counter)
    for r in recs:
        if not r['frag'] and r['latein_sicher']: var[base(r['join'])][r['join']]+=1
    for h in hits:
        v=var.get(base(h['wortform_join']),{}); h['grammatik_intern']={k:c for k,c in v.items()}
    return R,st,G,recs,hits
def bewerten(h):
    j=h['wortform_join']
    key=(h['gid'],j)
    if key in H: return H[key]
    if j in H: return H[j]
    if h['klasse']==1:
        if h.get('endvokal_nur'): return (E,'nur der Endvokal weicht ab (-a/-ā, -e/-ē usw.): Nominativ/Ablativ o. ä., Endung bestimmt die Länge')
        return (F,'gleiche Buchstabenfolge wie geprüfte Form, Längenzeichen abweichend') if h['latein_sicher'] else (M,'Fließtext, Lateinisch oder Deutsch nicht sicher; gleiche Buchstabenfolge wie geprüfte Form mit anderen Zeichen')
    if h['klasse']==2:
        if h['erklaerung']: return (E,'durch Regel erklärbar: '+h['erklaerung'])
        return (M,'Stamm stimmt in den Buchstaben mit geprüfter Form überein, Längenzeichen im Stamm anders; keine Regel erklärt es')
    if h['klasse']==3:
        if 'gn' in h['unterklasse']: return (F,'Muster Vokal vor gn: alle geprüften Formen mit Vokal+gn tragen das Längenzeichen')
        return (M,'langer Vokal vor Vokal im geprüften Material in dieser Folge nicht belegt')
    return (M,'')

RANK={F:0,M:1,E:2,X:3}
def gruppieren(hits):
    for h in hits: h['einschaetzung'],h['begruendung']=bewerten(h)
    g={}
    for h in hits:
        k=(h['gid'],h['feld'],h['wortform_join'])
        if k not in g:
            g[k]=dict(band=h['band'],lektion=h['lektion'],schritt=h['schritt'],gid=h['gid'],datei=h['datei'],seite=h['seite'],seite_num=h['seite_num'],feld=h['feld'],
                      wortform=h['wortform'],wortform_ohne_trennstriche=h['wortform_join'],kontext=h['kontext'],anzahl=0,klassen=[],unterklassen=[],vergleich=[],einschaetzung=h['einschaetzung'],begruendung=h['begruendung'],grammatik_intern=h['grammatik_intern'],latein_sicher=h['latein_sicher'])
        r=g[k]; r['anzahl']+=1
        if h['klasse'] not in r['klassen']: r['klassen'].append(h['klasse']); r['unterklassen'].append(h['unterklasse'])
        for v in h['vergleich']:
            if v not in r['vergleich']: r['vergleich'].append(v)
        if RANK[h['einschaetzung']]<RANK[r['einschaetzung']]: r['einschaetzung'],r['begruendung']=h['einschaetzung'],h['begruendung']
    # Anzahl zählt Treffer-Zeilen (mehrere Klassen derselben Stelle nicht doppelt): auf Zahl der Vorkommen korrigieren
    for r in g.values(): r['anzahl_vorkommen']=max(1,r['anzahl']//len(r['klassen']))
    rows=list(g.values())
    for r in rows: r['klassen'].sort(); r['vergleich']=r['vergleich'][:6]
    rows.sort(key=lambda r:(r['band'],r['seite_num'],r['gid'],r['feld'],r['wortform_ohne_trennstriche']))
    return rows
GVS=deutsch_vokabular()
def statistik(recs):
    S=collections.defaultdict(lambda: collections.Counter()); forms=collections.defaultdict(lambda: collections.defaultdict(set)); unp=collections.defaultdict(collections.Counter)
    for r in recs:
        b=r['meta']['band']; st=r['status']
        if r['frag']: S[b]['fragment']+=1; continue
        if st in ('zu_kurz',): S[b]['zu_kurz (<3 Buchstaben, nicht geprüft)']+=1; continue
        if st=='deutsch_umlaut' or st=='deutsch_zitat': S[b]['deutsch (Umlaut/Zitat)']+=1; continue
        if st=='unpruefbar' and not r['marked'] and (r['join'] in GVS or re.search(r'dekl|konj|^kons$|satz$|endig|^aktiv$|^form$|verdoppelt|^pp[ap]$|^pfa$|^deren$|^sohn$|^freundin$|^lieber$|^feind$|^rom$|^doch$|^sorgen$|^wollen|^kommen$|^gewollt|^wollte$',r['join'])):
            S[b]['deutsch (Umlaut/Zitat)']+=1; continue
        lat=r['latein_sicher'] or st=='exakt'
        if lat:
            S[b]['latein_gesamt']+=1; forms[b]['latein_gesamt'].add(r['join'])
            key={'exakt':'exakt belegt','stamm_ok':'Stamm belegt','klasse1':'gleiche Buchstaben, andere Zeichen (Klasse 1)','klasse2':'Stamm, andere Zeichen (Klasse 2)','unpruefbar':'unprüfbar'}.get(st,'sonst')
            S[b][key]+=1; forms[b][key].add(r['join'])
            if st=='unpruefbar': unp[b][r['join']]+=1
        else: S[b]['Fließtext ohne Zeichen/ohne Treffer (nicht auswertbar)']+=1
    return S,forms,unp
