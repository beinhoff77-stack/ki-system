# -*- coding: utf-8 -*-
"""Fassung 7, Teil C: lemmata.json und woerter.json (keine Kennung wird geaendert oder geloescht)."""
import json,copy,collections
B='/home/claude/latein/bestand/'
L=json.load(open(B+'alt_v6/lemmata.json'))
W=json.load(open(B+'alt_v6/woerter.json'))
lm={x['lemma_id']:x for x in L['lemmata']}
wm={x['id']:x for x in W}
nl={x['wort_id']:x for x in L['nicht_lemmatisiert']}
LOG=[]
def log(*a): LOG.append(' | '.join(str(x) for x in a))
# ---------- C1 Homonyme ----------
EIN={ # 5 Paare: gemeinsames Wort, getrennte Uebungsfaelle (1775)
 'L-ubi-1':('L-ubi-2','Ort: ubī? – „wo?“ (Interrogativadverb)'),
 'L-ubi-2':('L-ubi-1','Zeit: ubī (Subj.) – „sobald“'),
 'L-post-1':('L-post-2','mit Akkusativ (Präposition): post + Akk. – „nach; hinter“'),
 'L-post-2':('L-post-1','ohne Akkusativ (Adverb): post – „später“'),
 'L-ut-1':('L-ut-2','nach Modus: ut mit Indikativ, Adverb – „wie“'),
 'L-ut-2':('L-ut-1','nach Modus: ut mit Konjunktiv – „dass; sodass; damit, um ... zu“'),
 'L-causa-1':('L-causa-2','als Nomen: causa, -ae f – „der Grund, die Ursache“'),
 'L-causa-2':('L-causa-1','causā nachgestellt nach einem Genitiv – „um ... willen, wegen“'),
 'L-quo-1':('L-quo-2','Richtung: quō – „wohin?“'),
 'L-quo-2':('L-quo-1','Zweck mit Komparativ: quō (m. Konj.) – „damit umso“'),
}
GETRENNT={
 'hic':('Flexion: hīc ist ein unveränderliches Adverb („hier“), hic, haec, hoc ein flektiertes Demonstrativpronomen','L-hic-1','L-hic-2'),
 'parere':('Flexion und Stammformen: pārēre (e-Konjugation, „gehorchen“) und parĕre, pariō, peperī (kons. Konjugation, „gebären; erwerben“) sind verschiedene Verben','L-parere-1','L-parere-2'),
 'cum':('Herkunft und Konstruktion: cum + Abl. (Präposition „mit“) und cum als Subjunktion (älter quom) sind historisch verschiedene Wörter','L-cum-1','L-cum-2'),
 'ne':('Vokallänge und Funktion: -ne ist die angehängte Fragepartikel, nē (langes ē) die Verneinung bzw. der Einleiter von Nebensätzen','L-ne-1','L-ne-2'),
 'occidere':('Vokallänge und Funktion: occīdere (von caedere, „töten“) und occidere (von cadere, „untergehen; sterben“); die Perfektformen occīdī und occidī sind nur ohne Längenzeichen gleich (ChatGPT 1775)','L-occidere-1','L-occidere-2'),
 'liber':('Flexion: liber, librī m („Buch“) und līber, lībera, līberum („frei“) sind verschiedene Wörter','L-liber-1','L-liber-2'),
 'latus':('Flexion: lātus, -a, -um (Adjektiv „breit“) und latus, lateris n (Substantiv „Seite“); lātus als PPP von ferre ist eine dritte Form, aber kein Lemma','L-latus-1','L-latus-2'),
}
for k,(partner,text) in EIN.items():
    lm[k]['gleiches_wort_wie']=[partner]; lm[k]['verwendung']=text
for b,(grund,a,c) in GETRENNT.items():
    lm[a]['homonym_getrennt_weil']=grund+' (Partner: %s)'%c
    lm[c]['homonym_getrennt_weil']=grund+' (Partner: %s)'%a
log('C1 Homonyme: 10 Lemmata mit gleiches_wort_wie/verwendung (ubi, post, ut, causa, quo), 14 Lemmata mit homonym_getrennt_weil (hic, parere, cum, ne, occidere, liber, latus)')
# ---------- C2 Kernwoerter ----------
ZUSATZ={ # wort_id -> neue Kernwoerter (angehaengt)
 'W-B2-L37-24':['L-evenire'],'W-B3-L64-10':['L-ut-2'],'W-B3-L51-11':['L-cupido'],'W-B3-L67-15':['L-neque-nec'],'W-B3-L67-16':['L-neque-nec'],
 'W-B3-L62-05':['L-dare'],'W-B1-L10-04':['L-afficere'],'W-B2-L36-19':['L-ducere'],'W-B3-L67-26':['L-latus-2'],
 'W-B2-L47-19':['L-afficere','L-honor'],'W-B2-L38-08':['L-deponere'],
 'W-B3-L56-16':['L-velle','L-nolle'],'W-B3-L56-17':['L-velle','L-nolle'],
}
QU='ChatGPT 1761/1775'
def link(wid,kern):
    """Kernwort in woerter (Feld), nicht_lemmatisiert (Spiegel) und Lemma (wendungen/-zuordnung) eintragen"""
    w=wm[wid]; e=nl[wid]
    ids=w.setdefault('kernwort_lemma_ids',[])
    if kern not in ids: ids.append(kern)
    e['kernwort_lemma_ids']=list(ids)
    l=lm[kern]
    if wid not in l['wendungen']: l['wendungen'].append(wid); l['wendungen'].sort()
    l['wendungen_zuordnung'][wid]=e['zuordnung']
def hinweis_add(e,txt):
    e['zuordnung_hinweis']=(e.get('zuordnung_hinweis','')+('; ' if e.get('zuordnung_hinweis') else '')+txt)
for wid,ks in ZUSATZ.items():
    for kern in ks:
        assert kern in lm,kern
        link(wid,kern)
    hinweis_add(nl[wid],'F7: Kernwort ergänzt: %s (%s)'%(', '.join(ks),QU))
# utinam nur Querverweis bei vellem/nollem
for wid in ('W-B3-L56-16','W-B3-L56-17'):
    wm[wid]['kernwort_lemma_ids'].remove('L-utinam'); nl[wid]['kernwort_lemma_ids']=list(wm[wid]['kernwort_lemma_ids'])
    wm[wid]['querverweis_lemma_ids']=['L-utinam']; nl[wid]['querverweis_lemma_ids']=['L-utinam']
    u=lm['L-utinam']; u['wendungen'].remove(wid); u['wendungen_zuordnung'].pop(wid)
    u.setdefault('querverweis_wendungen',[]).append(wid)
    hinweis_add(nl[wid],'F7: utinam nur Querverweis (steht nicht im Text), Kernwörter velle + nolle')
# B1-L12-24: is nur Notiz
wm['W-B1-L12-24']['notiz_lemma_ids']=['L-is']; wm['W-B1-L12-24']['notiz']='ēiusmodī = ēius + modī; is nur als Bildungsnotiz, kein eigenes Abrufziel; Kernwort bleibt modus'
nl['W-B1-L12-24']['notiz_lemma_ids']=['L-is']; nl['W-B1-L12-24']['notiz']=wm['W-B1-L12-24']['notiz']
# B2-L47-19: Kasus am Druck pruefen
for d in (wm['W-B2-L47-19'],nl['W-B2-L47-19']):
    d['am_druck_pruefen']='Kasus Caesarī/Caesarem'; d['keine_kasusaufgabe']=True
# 10 Wendungen ohne Kernwort (in woerter.json bereits gesetzt; in lemmata.json nachgezogen)
ZEHN=['W-B1-L22-18','W-B1-L22-21','W-B2-L27-11','W-B2-L29-25','W-B2-L34-32','W-B2-L36-29','W-B2-L36-30','W-B2-L49-26','W-B2-L50-18','W-B3-L57-29']
uk={u['wort_id']:u for u in L['unklar']}
for wid in ZEHN:
    assert nl[wid]['zuordnung']=='unklar' and not nl[wid]['kernwort_lemma_ids']
    nl[wid]['zuordnung']='fachlich_zugeordnet'
    nl[wid]['zuordnung_hinweis']='F7: zuvor „unklar“; Kernwörter nach ChatGPT 1775 (Einzelabnahme)'
    for kern in list(wm[wid]['kernwort_lemma_ids']): link(wid,kern)
    uk[wid]['aufgeloest_f7']='Kernwörter gesetzt: '+', '.join(wm[wid]['kernwort_lemma_ids'])+' (ChatGPT 1775)'
nl['W-B1-L22-21']['zuordnung_hinweis']+='; e-ex nur Funktionswort, optional (ChatGPT 1761)'
# ---------- C4 ist_notiz_zu ----------
wm['W-B3-L66-22']['ist_notiz_zu']='W-B3-L66-21'; nl['W-B3-L66-22']['ist_notiz_zu']='W-B3-L66-21'
# ---------- C3 curare-Sammelzeile ----------
SZ='W-B3-L63-12'
VIER=[('L-curare','cūrāre','lassen'),('L-dare','dare','geben'),('L-suscipere','suscipere','auf sich nehmen'),('L-tradere','trādere','übergeben')]
HINW='mit Gerundivum im Akkusativ'
wm[SZ]['weitere_lemma_ids']=['L-dare','L-suscipere','L-tradere']
wm[SZ]['gemeinsamer_hinweis']=HINW
wm[SZ]['bedeutung_je_lemma']={k:d for k,_,d in VIER}
for k,gf,de in VIER:
    l=lm[k]
    quell={'buch_latein':wm[SZ]['buch_latein'],'buch_deutsch':wm[SZ]['buch_deutsch']}
    if k=='L-curare':
        a=[x for x in l['auftreten'] if x['wort_id']==SZ][0]
        a['quellzeile']=quell; a['buch_latein']=gf; a['buch_deutsch']=de; a['gemeinsamer_hinweis']=HINW
        a['bedeutung_diff']['neu']=[de]
        l['bedeutungen_gesamt'][1]['deutsch']=de; l['bedeutungen_gesamt'][1]['zusatz']=HINW
        l['begruendung']='Buchzeile W-B3-L63-12 ist EINE Klammerzeile mit vier Verben (cūrāre/dare/suscipere/trādere, m. Gerundivum im Akk.); in Fassung 7 ist sie vier Lemmata zugeordnet (weitere_lemma_ids), bei cūrāre gilt nur „lassen“ (ChatGPT 1762/1776).'
    else:
        l['auftreten'].append({'wort_id':SZ,'band':3,'lektion':63,'art':'lernwort','buch_latein':gf,'buch_deutsch':de,'was_neu':[],'quellzeile':quell,'gemeinsamer_hinweis':HINW})
        for b in l['bedeutungen_gesamt']:
            if de in b['deutsch'].split('; '): b['wiederholt_in'].append(SZ); break
        else: raise SystemExit('Bedeutung nicht gefunden '+k)
        l['verweise_sammeleintrag']=[{'wort_id':SZ,'hinweis':'Klammer-Sammelzeile (m. Gerundivum im Akk.): cūrāre/dare/suscipere/trādere „lassen/geben/auf sich nehmen/übergeben“; Buchzeile unverändert, hier als Auftreten L63 mit der Bedeutung „%s“ gezählt'%de}]
# abgeleitete Zahlen
cnt=collections.Counter(len(x['auftreten']) for x in L['lemmata'])
L['zahlen']['auftreten_verteilung']={str(k) if isinstance(k,str) else k:v for k,v in sorted(cnt.items())}
# json-Schluessel der alten Verteilung waren int-artig (JSON: Strings)
zc=collections.Counter(e['zuordnung'] for e in L['nicht_lemmatisiert'] if 'zuordnung' in e)
L['zahlen']['wendungen_zuordnung']={'fachlich_zugeordnet':zc['fachlich_zugeordnet'],'gehoert_zu':zc['gehoert_zu'],'unklar':zc.get('unklar',0)}
json.dump(L,open(B+'lemmata.json','w'),ensure_ascii=False,indent=1)
json.dump(W,open(B+'woerter.json','w'),ensure_ascii=False,indent=1)
open('/home/claude/skripte/feinarbeit9/f7/lemma_log.txt','w').write('\n'.join(LOG))
print('fertig',L['zahlen']['auftreten_verteilung'],L['zahlen']['wendungen_zuordnung'])
