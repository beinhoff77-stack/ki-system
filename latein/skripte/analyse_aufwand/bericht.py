# -*- coding: utf-8 -*-
"""Fuehrt out_a..e zusammen: schreibt /home/claude/latein/plan/analyse_aufwand.json und .md"""
import sys; sys.path.insert(0,'/home/claude/skripte/analyse_aufwand')
from common import *
A=json.load(open(OUT+'out_a.json')); Bv=json.load(open(OUT+'out_b.json')); C=json.load(open(OUT+'out_c.json'))
D=json.load(open(OUT+'out_d.json')); E=json.load(open(OUT+'out_e.json'))
P=B+'plan/'
byid={x['lemma_id']:x for x in A}
def fmt(x): 
    a=x['aufschluesselung']; t=[]
    names={'bedeutungen_weitere':'Bed','genus':'Genus','genitiv_stamm':'Gen/Stamm','stammformen':'Stammf','rektion':'Rekt','besonderheiten':'Bes'}
    for k,n in names.items():
        if a[k]: t.append(f'{a[k]} {n}')
    return '1 Grundf'+(' + '+' + '.join(t) if t else '') if False else ('1 Grundform'+''.join(' + '+s for s in t))
STN={1:'Kern',2:'wichtig',3:'Rand'}
md=[]
def p(s=''): md.append(s)
def table(head,rows):
    p('| '+' | '.join(head)+' |'); p('|'+'|'.join('---' for _ in head)+'|')
    for r in rows: p('| '+' | '.join(str(c) for c in r)+' |')
    p()
mw=[x['merkeinheiten'] for x in A]; N=len(A); tot=sum(mw)
import statistics
# ---------- Kopf
p('# Analyse Aufwand: Lernlast, Stammformen, Engpässe, Lektionslast, Übungsmix')
p('Stand 12.12.2026. Helfer-Ergebnis, VORSCHLAG, ungeprüft. Alle Zahlen kommen aus Skripten in `/home/claude/skripte/analyse_aufwand/` (`a_lernlast.py`, `b_stammformen.py`, `c_graph_bau.py`, `c_metriken.py`, `d_lektion.py`, `e_uebungsmix.py`, `bericht.py`; Zwischenergebnisse `out_a..e.json`). Maschinenlesbar: `analyse_aufwand.json`. Keine bestehende Datei wurde geändert.')
p()
p('**Lesart.** Abschnitte "Fakt" sind aus den Daten gerechnet. Abschnitte "Einschätzung" sind mein Urteil und widerlegbar. "Annahme" markiert, wo ich etwas setzen musste. Stufe = `stufe_v2` aus `wichtigkeit_woerter_v2.json` (1 Kern, 2 wichtig, 3 Rand; ohne Kompositaregel) bzw. `wichtigkeit_grammatik_v2.json`.')
p()
# ---------- A
p('## A. Lernlast je Wort (Merkeinheiten)')
p('### A.1 Regel (offen gelegt)')
p('Eine Merkeinheit ist ein Stück, das ein Kind getrennt behalten muss. Je Lemma (1272) gezählt:')
table(['Posten','Punkte','Regel im Skript'],[
 ['Grundform','1','immer'],
 ['weitere Hauptbedeutungen','+1 je','Bedeutungsangaben aller Auftreten; Semikolon (und Zeilenumbruch) trennt Hauptbedeutungen, Komma gilt als Synonym. Gruppen mit gemeinsamem deutschem Wort werden zu einer zusammengelegt (z. B. cum: 4 Gruppen = zeitlich, kausal, konzessiv, adversativ). Formeinträge sind keine Bedeutungen (esse: 2, ego: 1; ferre: 3 von Hand gesetzt)'],
 ['Genus','+1','wenn nicht ableitbar. Ableitbar nur: -a f, -us m, -um n der a-/o-Deklination (ergänzt: Plural -ae f, -ī m). Alles andere +1, auch 3. Deklination, puer/vir/ager (-er/-ir m), poēta, humus, Doppelgenus m/f'],
 ['Genitiv/Stamm','+1','wenn der Genitiv-Stamm vom Nominativ abweicht (rēx, rēgis; corpus, corporis; ager, agrī). Kein Punkt bei hostis, hostis; puer, puerī; pauper, pauperis; -or-Wörter ohne Genitivangabe (-or, -ōris regelhaft). u-/e-Deklination: +1 (Klasse nur am Genitiv erkennbar). Adjektive: Genitivstamm abweichend (ingēns, ingentis), Stammänderung (ācer, ācris; pulcher, pulchra), Gen. -īus (ūnus, nūllus …)'],
 ['Stammformen (Verben)','+1 je nicht ableitbarer Form','Perfekt: 0 nur bei v-Perfekt der a-/i-Konjugation und u-Perfekt der e-Konjugation (Muster); alles andere +1 (auch u-Perfekt der a-Konj. wie cubuī, v-Perfekt der e-Konj. wie dēlēvī). PPP: 0 bei -ātum (a), -itum (e), -ītum (i), sonst +1. Konsonantische Konjugation: Perfekt +1, PPP +1. Präsensform (1. Sg.) +1 nur bei -iō-Verben (capiō) und Sonderverben (sum, volō, eō, ferō). Deponentien: Partizip regelmäßig (-ātus/-itus/-ītus) 0, sonst +1. Nur Formen, die das Buch angibt (Lemma-Angabe oder Stammformentabelle); fehlt sie bei a-/e-/i-Verben, gilt das Muster als regelmäßig (angenommen)'],
 ['Kasusrektion','+1 je Typ','Klammerangaben "m. Akk./Dat./Gen./Abl./Inf./Konj./Ind.", "ā/ab", "m. Komparativ"; Präpositionen ohne Angabe (in, sub) +1 (ergänzt)'],
 ['Besonderheiten','+1 je Art','Pluralwort, Deponens, Semideponens, unpersönlich, defektiv, Perfektpräsens, unregelmäßige Steigerung (Superlativ -limus), indeklinabel, nachgestellt (autem, enim, quoque, causā), eigene Pronomen-Deklination (ergänzt), Sonderzahlwort (trēs, ambō, mīlle), Zusatzformen im Eintrag (Gen. Pl. -ium, vīrēs …; ergänzt)'],
])
p('Nicht gezählt: Wendungen (je Lemma als `wendungen_anzahl` im JSON), Fremd-/Erbwörter, Wortbildung. **Annahme:** Die Regel misst "wie viele getrennte Dinge", nicht "wie schwer ist jedes Ding". Ein Genus-Punkt (Nomen auf -tās f) ist leichter als ein Reduplikationsperfekt, zählt aber gleich.')
p()
p('### A.2 Zahlen (Fakt)')
c=collections.Counter(mw)
p(f'Gesamt **{tot}** Merkeinheiten über {N} Lemmata; Mittel {statistics.mean(mw):.2f}, Median {statistics.median(mw):.0f}, Maximum {max(mw)}.')
table(['Merkeinheiten','Wörter','Anteil'],[[k,c[k],f'{100*c[k]/N:.1f} %'] for k in sorted(c)])
comp=collections.Counter()
for x in A:
    for k,v in x['aufschluesselung'].items(): comp[k]+=v
table(['Posten','Summe über alle Wörter','Anteil an Gesamtlast'],[[k,v,f'{100*v/tot:.0f} %'] for k,v in sorted(comp.items(),key=lambda kv:-kv[1])])
bw=collections.defaultdict(list)
for x in A: bw[x['wortart']].append(x['merkeinheiten'])
table(['Wortart','Wörter','Σ','Mittel'],[[k,len(v),sum(v),f'{statistics.mean(v):.2f}'] for k,v in sorted(bw.items(),key=lambda kv:-sum(kv[1]))])
vl=sum(sum(v) for k,v in bw.items() if k.startswith('verb'))
p('**Fakt:** Verben tragen {0} % der Gesamtlast bei {1} % der Wörter; {2} % der Verb-Last sind Stammformen.'.format(round(100*vl/tot),round(100*sum(len(v) for k,v in bw.items() if k.startswith('verb'))/N),round(100*comp['stammformen']/vl)))
p()
p('### A.3 Die 60 teuersten Wörter (Fakt)')
p('Gleichstand (5 Punkte: 67 Wörter) sortiere ich nach Stufe (Kern zuerst), dann Lektion; der Schnitt bei Rang 60 liegt mitten in dieser Gruppe.')
top=sorted(A,key=lambda x:(-x['merkeinheiten'],x['stufe_v2'],x['lektion'],x['grundform']))[:60]
table(['Rang','Wort','Art','Lekt.','Stufe','Σ','Aufschlüsselung'],[[i+1,x['grundform'],x['wortart'][:5],x['lektion'],STN[x['stufe_v2']],x['merkeinheiten'],fmt(x)] for i,x in enumerate(top)])
p('### A.4 Vergleich mit der Wichtigkeitsstufe')
bs=collections.defaultdict(list)
for x in A: bs[x['stufe_v2']].append(x['merkeinheiten'])
SCHW=4
teuer=[x for x in A if x['merkeinheiten']>=SCHW]
table(['Stufe','Wörter','Σ Last','Mittel','davon teuer (≥4)'],[[f'{k} {STN[k]}',len(bs[k]),sum(bs[k]),f'{statistics.mean(bs[k]):.2f}',sum(1 for x in teuer if x['stufe_v2']==k)] for k in (1,2,3)])
p(f'**Fakt:** "teuer" = mindestens {SCHW} Merkeinheiten (oberes Fünftel: {len(teuer)} Wörter = {100*len(teuer)/N:.0f} %). Kern und Rand kosten im Mittel ähnlich viel (Rand etwas weniger); die Last hängt kaum an der Wichtigkeit. Mit Kompositaregel (`stufe_v2_mit_komposita`) bliebe Rand mit {sum(1 for x in A if x["stufe_v2_mit_komposita"]==3)} Wörtern, davon teuer {sum(1 for x in teuer if x["stufe_v2_mit_komposita"]==3)}.')
kt=sorted([x for x in teuer if x['stufe_v2']==1],key=lambda x:(-x['merkeinheiten'],x['lektion']))
rt=sorted([x for x in teuer if x['stufe_v2']==3],key=lambda x:(-x['merkeinheiten'],x['lektion']))
def liste(xs): return '; '.join(f"{x['grundform']} ({x['merkeinheiten']}, L{x['lektion']})" for x in xs)
p(f'**Teuer UND Kern ({len(kt)} Wörter; hier muss am meisten geübt werden)**, sortiert nach Last, Klammer: Merkeinheiten, Lektion:')
p(); p(liste(kt)); p()
p(f'Wortarten: '+', '.join(f'{k} {v}' for k,v in collections.Counter(x['wortart'] for x in kt).most_common()))
p()
p(f'**Teuer UND Rand ({len(rt)} Wörter; hier lohnt Aufwand am wenigsten)**:')
p(); p(liste(rt)); p()
p(f'Wortarten: '+', '.join(f'{k} {v}' for k,v in collections.Counter(x['wortart'] for x in rt).most_common()))
p()
p(f'**Einschätzung A.** (1) Die {len(kt)} Kern-Teuren sind {collections.Counter(x["wortart"] for x in kt)["verb"]} Verben und {collections.Counter(x["wortart"] for x in kt)["substantiv"]} Substantive. Verben: unregelmäßige Grundverben (petere, cupere, fugere, agere, mittere, cōgnōscere, perdere, accipere, capere, iuvāre, ferre, esse). Substantive: 3. Deklination mit mehreren Bedeutungen, Genus und Stamm (ratiō, vīs, virtūs, fīnis, urbs, ars). Das sind die Karten, die mehr Wiederholungen brauchen als der Durchschnitt: Wiederholungszahl etwa proportional zu den Merkeinheiten, nicht je Wort gleich. (2) Die {len(rt)} Rand-Teuren sind zu {collections.Counter(x["wortart"] for x in rt)["verb"]} Verben, überwiegend Komposita (praeterīre, prōspicere, perspicere, obīre, praeferre, perferre, efferre). Bei ihnen lohnt es, nur die Bedeutung zu lernen und die Stammformen aus dem Grundverb abzuleiten (siehe B.4). (3) Die Zählregel überschätzt Bedeutungsgruppen bei Wörtern mit Gerundiv-Konstruktionen (cūrāre: +5) und erfasst Rektionsfehler nur, wenn das Buch die Rektion ausweist; Zahlen nur als Rangfolge nutzen, nicht als Zeitmaß.')
p()
# ---------- B
p('## B. Stammformen gezielt')
Z=Bv['zaehlung_je_konjugation']
def zz(*keys):
    r=collections.Counter()
    for k in keys:
        for f,v in Z.get(k,{}).items(): r[f]+=v
    return r
rows=[]
GRPS=[('a-Konjugation',['a']),('e-Konjugation',['e']),('i-Konjugation',['i']),('kons. Konjugation',['kons']),('kons. Konjugation ĭ-Stamm (capiō)',['kons_i']),
     ('Deponens a-Konj.',['a_dep']),('Deponens e-/i-Konj.',['e_dep','i_dep']),('Deponens kons.',['kons_dep','kons_i_dep']),('Semideponens (gaudēre, solēre, audēre, cōnfīdere, revertī, fierī)',['e_semi','kons_semi','kons_dep_semi','sonder_fieri_semi']),
     ('Sonderverben: esse-Familie 9, īre-Familie 11, ferre-Familie 12, velle/nōlle/mālle 3, Perfektpräsens 2',['sonder_esse','sonder_ire','sonder_ferre','sonder_velle','sonder_perfektpraesens']),('unpersönlich/defektiv',['unpers','defekt'])]
rows=[]
for name,keys in GRPS:
    z=zz(*keys)
    rows.append([name,z['anzahl'],z['regelmaessig'],z['regelmaessig_belegt'],z['regelmaessig_angenommen'],z['unregelmaessig'],z['sonder'],z['stammform_punkte']])
assert sum(r[1] for r in rows)==Bv['verben_gesamt'],sum(r[1] for r in rows)

p('### B.1 Verben je Konjugation und Regelmäßigkeit (Fakt)')
p(f'{Bv["verben_gesamt"]} Verb-Lemmata. "regelmäßig" = Stammform-Punkte 0 nach der A-Regel. "belegt" = das Buch gibt Perfekt/PPP an und sie passen zum Muster; "angenommen" = das Buch gibt keine Stammformen an (nur Infinitiv/Präsens), Muster unterstellt.')
table(['Gruppe','Verben','regelmäßig','davon belegt','davon angenommen','unregelmäßig','Sonder/ohne Wertung','Σ Stammform-Punkte'],rows)
tot_reg=sum(r[2] for r in rows); 
p(f'**Fakt:** Stammform-Punkte gesamt {Bv["stammform_punkte_gesamt"]}; die konsonantische Konjugation (inkl. ĭ-Stamm) trägt {Z["kons"]["stammform_punkte"]+Z["kons_i"]["stammform_punkte"]} davon.')
p()
p('### B.2 Perfektbildungsarten (Fakt, Skriptklassifikation nach Oberfläche)')
pa=Bv['perfektarten']; tp=sum(pa.values())
pk=Bv['perfektarten_je_konjugation']
table(['Perfektart','Verben','Anteil','verteilt auf'],[[k,v,f'{100*v/tp:.0f} %',', '.join(f'{a} {b}' for a,b in sorted(pk[k].items(),key=lambda kv:-kv[1]))] for k,v in sorted(pa.items(),key=lambda kv:-kv[1])])
p('Das Skript klassifiziert nach der Form (Perfekt gegen Präsensstamm: gleich = ohne Veränderung; nur Länge verschieden = Dehnung; -sī/-xī = s; -uī = u; -vī = v; Reduplikationssilbe). Es wurde gegen die Gruppenüberschriften der Stammformentabellen des Buchs (291 Verben) geprüft; Abweichungen (alle Zweifelsfälle):')
ab=Bv['abweichungen_skript_buch']
table(['Verb','Skript','Buch (Tabellengruppe)','Lesart'],[[a['verb'],a['skript'],a['buch'],'Buch ordnet nach dem Simplex ein (Reduplikation im Simplex, im Kompositum verloren)' if a['buch']=='Reduplikationsperfekt' else 'Kontraktion/Sonderfall'] for a in ab])
p('Alle übrigen Verben mit Tabellenzeile stimmen mit dem Buch überein. Deponentien, Sonderkonjugationen und Perfektpräsentien führt das Buch als eigene Gruppen und sind hier getrennt gezählt. **Annahme:** Für die Lerngruppen gilt die Oberfläche (was das Kind sieht), nicht die Herkunft (ostendī, contendī, occurrī, succurrī, respondī zählen als "ohne Veränderung", obwohl das Buch sie unter Reduplikation führt).')
p()
p('### B.3 Lerngruppen (Verben mit demselben Muster) und Vorschlag für Reihen')
p('Gruppiert nach Konjugation und Perfektart, bei s- und Dehnungsperfekt nach Untermuster. Klammer: Lektion der Einführung, Stufe (1 Kern, 2 wichtig, 3 Rand). Nur Reihen mit Stammform-Punkten; die Musterreihen (M) sind Regel, nicht Liste.')
R=Bv['reihen']
p('| Reihe | Verben | davon Kern | Σ Punkte |'); p('|---|---|---|---|')
for r in R: p(f'| {r["reihe"]} | {r["anzahl"]} | {r["stufe1_kern"]} | {r["stammform_punkte"]} |')
p()
for r in R:
    if r['reihe'].startswith('M ') or r['reihe'].startswith('D ') and False: continue
    if r['anzahl']==0: continue
    p(f'**{r["reihe"]}** ({r["anzahl"]})')
    p()
    def short(v):
        s=v['str'].split(', ')
        return f"{'–'.join(s[:1]+s[2:])} (L{v['lektion']},S{v['stufe']})" if len(s)>=3 else f"{v['str']} (L{v['lektion']},S{v['stufe']})"
    mem=r['verben']
    if r['reihe'].startswith('M Muster ohne'): p(f'Beispiele: '+'; '.join(short(v) for v in mem[:6])+' …'); p(); continue
    p('; '.join(short(v) for v in mem)); p()
p('**Einschätzung B (Vorschlag: Reihen, die gemeinsam gelernt werden sollten).** Je Reihe eine Lerneinheit: erst die Merkregel, dann die Kern-Verben der Reihe zusammen als Karten-Satz, die übrigen und die Komposita danach (Komposita folgen dem Muster ihres Grundverbs, siehe B.4). Sortiert nach Zahl der Kern-Verben. Mitglieder, Kern-Zahl und Komposita stammen aus den Daten; die Merkregeln sind Schulwissen, nicht aus den Daten.')
p()
RR={r['reihe']:r for r in R}
MERK={'P1 s-Perfekt auf -xī':'c/g + s ergibt x (dīcere dīxī)','P1 s-Perfekt auf -ssī':'Stamm auf d/t: vor s fällt der Konsonant aus oder es entsteht ss (cēdere cessī)','P1 s-Perfekt auf -sī':'Stamm auf d/t/r: Perfekt auf -sī (mittere mīsī)','P1 s-Perfekt auf -psī':'b/m + s ergibt ps (scrībere scrīpsī)','P1 s-Perfekt auf -nsī':'n + s ergibt ns (manēre mānsī)',
 'P2 Dehnungsperfekt Perfektstamm mit ē':'Stammvokal wird lang, a/e meist zu ē (agere ēgī, legere lēgī, capere cēpī)','P2 Dehnungsperfekt Perfektstamm mit ī':'i wird ī (vidēre vīdī)','P2 Dehnungsperfekt Perfektstamm mit ū':'u wird ū (fugere fūgī)','P2 Dehnungsperfekt Perfektstamm mit ō':'o wird ō (movēre mōvī)',
 'P3 Perfekt ohne Veraenderung (-uere: nein)':'Perfekt = Präsensstamm + ī (vertere vertī)','P3 Perfekt ohne Veraenderung (-uere: ja)':'-uō wird -uī (statuere statuī)',
 'P4 Reduplikationsperfekt: dare-/-dere (dedī, -didī)':'dare dedī; -dere-Komposita: -didī (vendere vendidī)','P4 Reduplikationsperfekt: andere Reduplikation':'Silbe verdoppelt (currere cucurrī, pellere pepulī)','P4 Reduplikationsperfekt: stāre/sistere (stetī, -stitī)':'stāre stetī; Komposita -stitī',
 'P5 u-Perfekt der kons.-Konjugation':'-uī, aber PPP unregelmäßig (colere coluī cultum)','P6 v-Perfekt der kons.-Konjugation':'-īvī/-ēvī/-ōvī trotz kons. Konjugation (petere petīvī)',
 'S Sonderverb esse-Familie':'esse, sum, fuī und Komposita','S Sonderverb ferre-Familie':'ferre, ferō, tulī, lātum und Komposita (Präfix assimiliert)','S Sonderverb īre-Familie':'īre, eō, iī, ītum und Komposita','S Sonderverb velle/nōlle/mālle':'volō, nōlō, mālō, Perfekt -uī',
 'D Deponens/Semideponens kons.':'Perfekt = Partizip + sum, Partizip nicht ableitbar (loquī locūtus sum)','D Deponens/Semideponens e/i':'Perfekt = Partizip + sum (-itus), mehrere Ausnahmen','D Deponens/Semideponens a':'Perfekt = Partizip auf -ātus + sum, regelmäßig (nur Regel)'}
rowsv=[]
for k,m in MERK.items():
    r=RR.get(k)
    if not r: continue
    kern=[v['str'].split(',')[0] for v in r['verben'] if v['stufe']==1]
    comp=sum(1 for v in r['verben'] if v['komposita_von'])
    rowsv.append((len(kern),r['anzahl'],[k.split(' ',1)[1],m,r['anzahl'],', '.join(kern) or '-',comp]))
rowsv.sort(key=lambda t:(-t[0],-t[1]))
table(['Reihe','Merkregel (Schulwissen)','Verben','Kern-Verben der Reihe','davon Komposita'],[t[2] for t in rowsv])
p('(Beispielverben in den Reihen oben sind Auswahl aus der Tabelle; die vollständigen Mitglieder stehen in der jeweiligen Reihenzeile. Mitgliedszahl und Kern-Anteil aus den Daten, Merkregeln sind Schulwissen.)')
p()
p('### B.4 Komposita teilen Muster mit ihrem Simplex (Fakt)')
sondern=sum(len(f['verben']) for f in Bv['komposita_familien'] if f['basis'].split(',')[0] in ('esse','īre','ferre'))
p(f'{Bv["komposita_anzahl"]} Verben sind Komposita eines Verbs im Bestand und haben dessen Perfektmuster (Perfekt endet wie das des Simplex; Ablaut facere/-ficere, capere/-cipere, legere/-ligere, tenēre/-tinēre zurückgeführt) oder gehören zu esse/īre/ferre ({sondern} Komposita). Wer das Grundverb sicher kann, spart bis zu **{Bv["ersparte_punkte_max"]}** der {Bv["stammform_punkte_gesamt"]} Stammform-Punkte (Obergrenze; Voraussetzung: Grundverb früher oder gleichzeitig gelernt; nicht gezählt sind Komposita, deren Muster vom Simplex abweicht, z. B. contendere gegen tendere, tetendī).')
table(['Simplex','Komposita im Bestand','spart max. Punkte'],[[f['basis'],f"{len(f['verben'])}: "+', '.join(v['str'].split(', ')[0] for v in f['verben'][:9])+(' …' if len(f['verben'])>9 else ''),f['ersparte_punkte_max']] for f in Bv['komposita_familien'][:14]])
p('Hinweis: dare-Komposita auf -didī (vendere, crēdere, trādere, reddere, addere, perdere, condere, abdere, prōdere, ēdere, dēdere) stehen als eigene Reihe unter B.3; das Skript führt sie nicht als Komposita, weil ihr Perfekt nicht auf -dedī endet.')

# ---------- C
p('## C. Engpässe der Grammatik')
au=C['aufloesung']; M=C['metriken']
p('### C.1 Graph und Auflösung (Fakt)')
p(f'Aus {au["angaben_gesamt"]} Voraussetzungsangaben der 205 Schritte entstehen {au["kanten"]} Kanten: {au["explizit"]} explizit ("L13 G1 F"), {au["stichwort"]} über eine von Hand angelegte Begriffstabelle ("PPP", "Dativ"). **Nicht auflösbar: {len(au["nicht_aufloesbar"])}** ({"; ".join(a[0].replace("G-","")+" "+a[1] for a in au["nicht_aufloesbar"])}). Reine Übungs-/Tabellenverweise (Ü5b, T9.3): {len(au["verweise_auf_uebungen_tabellen"])}, ignoriert. Nach vorn/auf sich selbst zeigend verworfen: {len(au["nach_vorn_oder_selbst_verworfen"])}; zusätzlich {len(au["kanten_im_dag_verworfen_wegen_reihenfolge"])} Kanten wegen Zyklus in der Reihenfolge. {au["schritte_ohne_voraussetzung"]} Schritte ohne Voraussetzung, {au["schritte_ohne_abhaengige"]} ohne Abhängige. Das Skript ist eine Kopie von `gewichtung_gr/graph.py` (gleiche Begriffstabelle); Ergebnis identisch. Kennzahl "Abhängige" = spätere Neustoff-Schritte (Formenlehre/Satzlehre), die direkt oder über Ketten auf dem Schritt aufbauen; deckt sich mit `tragfaehigkeit` der Datei bis auf einen Schritt (G-B1-L01-G3Fb: 121 statt 134, wegen verworfener Rückkante).')
p()
p('### C.2 Die 20 Schritte, an denen am meisten Späteres hängt (Fakt)')
rows=[]
for i,sid in enumerate(C['top20_abhaengige']):
    m=M[sid]; rows.append([i+1,sid.replace('G-',''),m['titel'][:48],m['abhaengige_neustoff'],m['direkt_abhaengige_neustoff'],m['laengste_folgekette'],STN.get(m['stufe_v2'],'-'),m['uebungen_spaeter'],m['textvorkommen']])
table(['#','Schritt','Titel','Abhängige (ges.)','direkt','längste Folgekette','Stufe','Übungen später','Textvork.'],rows)
p('Dieselben Schritte nach direkten Abhängigen (ohne Kettenaufblähung), erste 10: '+'; '.join(f"{s.replace('G-','')} ({M[s]['direkt_abhaengige_neustoff']})" for s in C['top20_direkt'][:10]))
p()
later=[s for s in sorted([i for i in M if M[i]['art'] in('formenlehre','satzlehre') and M[i]['lektion']>=16],key=lambda i:(-M[i]['abhaengige_neustoff'],-M[i]['direkt_abhaengige_neustoff']))[:12]]
p('**Engpässe nach Lektion 15** (die Spitzenliste oben ist fast nur Fundament aus L1–L15; hier die späteren):')
table(['Schritt','Titel','Abhängige','direkt','Folgekette','Stufe'],[[s.replace('G-',''),M[s]['titel'][:55],M[s]['abhaengige_neustoff'],M[s]['direkt_abhaengige_neustoff'],M[s]['laengste_folgekette'],STN.get(M[s]['stufe_v2'],'-')] for s in later])
p('**Einschätzung C.2.** Alle 20 sind Stufe 1 (bis auf die Apposition, Stufe 2) und alle stammen aus L1–L15: Deklinationen a/o und konsonantisch, Verb-3.-Person, esse, Kasus, Perfekt. "Wenn das wackelt, wackelt alles danach" gilt für diese Fundamente; die hohen Zahlen entstehen durch Ketten (Nominativ → Akkusativ → … ) und sagen nur "alles baut darauf". Brauchbar ist die Rangfolge und der Abstand zu den Schritten mit null Abhängigen, nicht die Einzelzahl. Für die App: diese ~20 Schritte nie als "erledigt" abhaken, sondern in jede spätere Aufgabe als Nebenprüfung einstreuen.')
p()
p('### C.3 Sechs (sieben) Beispielketten (Fakt: längste Kette im Graphen bis zum Ziel)')
for k in C['ketten']:
    p(f'**{k["titel"]}** (L{M[k["ziel"]]["lektion"]}): Kette {k["laenge"]} Schritte, insgesamt {k["voraussetzungen_gesamt"]} Schritte als Voraussetzung')
    p()
    p(' → '.join(f'L{x["lektion"]} {x["titel"][:42]}' for x in k['kette']))
    p()
p('Längste Ketten überhaupt: '+'; '.join(f'{x["titel"][:45]} (L{x["lektion"]}): {x["laenge"]}' for x in C['laengste_ketten'][:5])+'.')
p()
p('**Einschätzung C.3.** Der Ablativus absolutus hängt in dieser Lesart an 42 Schritten, 15 davon in der längsten Kette: Deklinationen L1–L8, Adjektiv (L11), PPP (L30), PC (L32/33). Die Konjunktivketten (ut/nē, cum, indirekte Fragen) laufen über Perfektformen (L13/L15), Infinitiv Perfekt und Zeitverhältnis im AcI (L18) sowie Adverbialsätze (L24, L37). Die Kette zum NcI (L65) ist mit 7 Schritten kurz (13 Schritte insgesamt, darunter AcI L17 und Passiv L27): das Buch setzt dort nur wenig voraus. Die Ketten zeigen, **welche Vorstufen vor dem Neuen kurz zu prüfen sind**, nicht die tatsächliche Lernreihenfolge; {0} % der Kanten sind Stichwort-Kanten (Handarbeit), die Kettenlängen sind also nur so gut wie diese Tabelle.'.format(round(100*au["stichwort"]/au["kanten"])))
p()
p('### C.4 Eingeführt, danach kaum geübt: Vergessensgefahr (Fakt)')
sv=C['uebungen_spaeter_verteilung_neustoff']
p(f'Maßstab: zugeordnete Übungen in **späteren** Lektionen (Zwischen-Übungen "Üben und Vertiefen" zählen zur vorangehenden Lektion). Von {C["neustoff_anzahl"]} Neustoff-Schritten haben {sv.get("0",0)} keine, {sv.get("1",0)} genau eine, {sv.get("2",0)} zwei später zugeordnete Übungen. Zeilen unten: Stufe 1 oder mindestens 3 Abhängige, aber höchstens 1 spätere Übung ({len(C["vergessensgefahr"])} Schritte); sortiert nach später-Übungen, dann Abhängigen. Die Spalte Textvorkommen (Zahl späterer Lesetexte, in denen das Phänomen vermerkt ist) mildert die Gefahr, ist aber ein grobes Maß.')
rows=[[m['id'].replace('G-',''),m['titel'][:50],STN.get(m['stufe_v2'],'-'),m['abhaengige_neustoff'],m['uebungen_gesamt'],m['uebungen_spaeter'],m['textvorkommen']] for m in C['vergessensgefahr'][:30]]
table(['Schritt','Titel','Stufe','Abhängige','Übungen ges.','Übungen später','Textvork.'],rows)
p(f'(Die ersten 30 von {len(C["vergessensgefahr"])}; vollständig im JSON unter graph_kennzahlen.vergessensgefahr.)')
p('**Einschätzung C.4.** Ein Schritt ohne spätere Übung ist nicht automatisch vergessen: Er kann über Lesetexte präsent bleiben. Auffällig sind Schritte mit vielen Abhängigen und null späteren Übungen; dort soll die App selbst wiederholen. Die Übungszuordnung ist bei 250 von 779 Übungen nur "mittel" sicher, 107 Sach-/Textaufgaben sind gar nicht zugeordnet.')
p()
# ---------- D
p('## D. Last je Lektion')
p('### D.1 Teilgrößen und Lastwert (Regel offen gelegt)')
p('Lastwert = Mittel der z-Werte (über die 68 Lektionen, Populations-Standardabweichung) von sechs Teilgrößen, gleich gewichtet:')
table(['Teilgröße','Mittel','SD'],[[t['name'],t['mittel'],t['sd']] for t in D['teilgroessen']])
p('Die Lernlast Wortschatz ist **zeitlich verteilt**: Jede Merkeinheit zählt in der Lektion, in der sie im Buch erstmals vorkommt (zweite Bedeutung, Perfekt, PPP, Rektion können später folgen). Summe zeitlich = Summe bei Ersteinführung = **3064** (Probe). Formen-Zellen: Zellen der Formentabellen der Formenlehre-Schritte ohne Beschriftungsspalte, Bedeutungs- und Beispielspalten (Näherung: Tabellenaufbau uneinheitlich). Fehlt ein Wert, gilt z = 0. "schwer" = Lastwert ≥ 75. Perzentil (≥ '+str(D['schwelle_schwer_p75'])+').')
p('**Annahme:** Gleichgewichtung ist eine Setzung. Die Teilgrößen sind nur schwach verwandt (siehe Korrelationen im JSON), sie messen also Verschiedenes; ein einziger Wert verdeckt, **was** eine Lektion schwer macht. Deshalb unten auch die Teilwerte.')
p()
p('### D.2 Tabelle aller 68 Lektionen (Fakt)')
rows=[]
for r in D['lektionen']:
    rows.append([r['lektion'],r['neue_woerter'],r['lernlast_ersteinfuehrung'],r['lernlast_mittel_je_wort'] if r['lernlast_mittel_je_wort'] is not None else '-',r['lernlast_zeitlich'],r['schritte_formenlehre'],r['schritte_satzlehre'],r['formen_zellen'],r['kann_bilden'],r['woerter_je_satz'],int(r['laengster_satz']) if r['laengster_satz'] else '-',f"{r['lastwert']:+.2f}"+(' *' if r['schwer'] else '')])
table(['L','neue Wörter','Σ Last (Ersteinf.)','Ø je Wort','Σ Last (zeitl.)','Formenl.-Schr.','Satzl.-Schr.','Formen-Zellen','Kann bilden','Wö./Satz','längster Satz','Lastwert'],rows)
p('(* = schwer; Lektion 25 ist eine reine Lektüre-Lektion ohne neue Wörter oder Schritte und deshalb der tiefste Wert; Schritte = Neustoff, ohne "Geschafft!"/Wiederholung.)')
p()
p('### D.3 Je Band')
table(['Band','Lektionen','neue Wörter','Σ Last','Ø Last/Lektion','Formen-Zellen','neue Schritte','Kann bilden','Ø Lastwert'],[[b,v['lektionen'],v['neue_woerter'],v['lernlast_zeitlich'],v['lernlast_mittel_je_lektion'],v['formen_zellen'],v['schritte_neu'],v['kann_bilden'],v['lastwert_mittel']] for b,v in D['je_band'].items()])
L={r['lektion']:r for r in D['lektionen']}
p('### D.4 Die 10 schwersten und 10 leichtesten Lektionen')
def tl(k,r): return [k,f"{r['lastwert']:+.2f}",r['lernlast_zeitlich'],r['formen_zellen'],r['schritte_satzlehre'],r['kann_bilden'],r['woerter_je_satz'],int(r['laengster_satz']) if r['laengster_satz'] else '-',r['titel'][:36]]
p('**Schwerste 10:**'); table(['L','Lastwert','Last Wortschatz','Formen-Zellen','Satzl.-Schr.','Kann bilden','Wö./Satz','längster Satz','Lesetext'],[tl(k,L[k]) for k in D['schwerste10']])
p('**Leichteste 10:**'); table(['L','Lastwert','Last Wortschatz','Formen-Zellen','Satzl.-Schr.','Kann bilden','Wö./Satz','längster Satz','Lesetext'],[tl(k,L[k]) for k in D['leichteste10']])
heavy={r['lektion'] for r in D['lektionen'] if r['schwer']}
fenster=[]
for a in range(1,66):
    w=[k for k in range(a,a+4) if k in heavy]
    if len(w)>=3: fenster.append(tuple(w))
fenster=sorted(set(fenster))
p('### D.5 Schwere Lektionen direkt hintereinander (Fakt)')
p(f'Direkt aufeinander folgende schwere Lektionen (beide ≥ P75): **{", ".join(f"L{a}+L{b}" for a,b in D["schwere_paare"])}**. Dichte Häufungen (mindestens 3 schwere Lektionen in 4 aufeinanderfolgenden): '+('; '.join('L'+'/'.join(str(x) for x in w) for w in fenster) if fenster else 'keine')+'. Alle schweren Lektionen: '+', '.join(f'L{k}' for k in sorted(heavy))+'.')
fz=sorted(D['lektionen'],key=lambda r:-r['formen_zellen'])[:3]; ws=sorted(D['lektionen'],key=lambda r:-(r['woerter_je_satz'] or 0))[:3]
p('**Einschätzung D.** (1) Die Teilgrößen sind fast unabhängig voneinander (Korrelationen im JSON; Ausnahme: Wörter je Satz und längster Satz 0,82 – die beiden Textmaße zählen praktisch doppelt und haben zusammen ein Drittel des Gewichts). Ein einziger Lastwert verdeckt deshalb, **was** eine Lektion schwer macht; die Teilwerte in D.4 mitlesen. Ohne Textmaße (nur die vier Lehrstoff-Größen) wären die schwersten zehn: '+', '.join('L'+str(k) for k in D['schwerste10_ohne_textmasse'])+'. (2) Formen-Zellen: '+', '.join(f"L{r['lektion']} ({r['formen_zellen']})" for r in fz)+'; die Formenlast liegt in L11, L19 und L45, im Konjunktiv-Block L36/L45 und bei den Steigerungsformen L51. (3) Lange Sätze: '+', '.join(f"L{r['lektion']} ({r['woerter_je_satz']} Wörter je Satz)" for r in ws)+'; in Band 3 schwer durch Satzbau, nicht durch Formen. (4) Schwere Lektionen direkt hintereinander: '+', '.join(f"L{a}+L{b}" for a,b in D['schwere_paare'])+'; dort sollte die App Entlastung einplanen (kleinere Päckchen, mehr Wiederholung statt neuer Wörter). (5) Bei den "neuen Wörtern" ist die Last gleichmäßiger als in Grammatik und Text: Lernlast je Lektion liegt in Band 2 und 3 meist zwischen 35 und 65.')
p()
# ---------- E
p('## E. Übungsmix')
p('### E.1 Verteilung nach Fähigkeit (Fakt)')
g=E['gruppen_gesamt']; ug=E['uebungen_gesamt']
p(f'{ug} Übungen insgesamt; Fähigkeit nach `uebung_ziel_zuordnung.json` (Fassung 2). Gruppen: bilden = form_bilden; erkennen = form_erkennen; übersetzen lat→dt / dt→lat; Wortschatz = wortschatz_abrufen + wortbildung; Satzanalyse = satz_analysieren; Text/Sach/Sonstiges = textverstaendnis, kultur_sachwissen, frei_schreiben_sprechen, sprachvergleich, methode_lernen, sonstiges; ohne Zuordnung = 107 Sach-/Textaufgaben ohne Eintrag.')
table(['Fähigkeit','Übungen','Anteil']+['Band 1','Band 2','Band 3'],[[k,v,f'{100*v/ug:.0f} %',E['je_band']['1'][k],E['je_band']['2'][k],E['je_band']['3'][k]] for k,v in g.items()])
p(f'Band 1 hat {E["je_band"]["1"]["gesamt"]} Übungen, Band 2 {E["je_band"]["2"]["gesamt"]}, Band 3 {E["je_band"]["3"]["gesamt"]}. **Fakt:** dt→lat übersetzen kommt nur {g["uebersetzen dt->lat"]} mal vor ({100*g["uebersetzen dt->lat"]/ug:.1f} %); Bilde-Übungen fallen von {E["je_band"]["1"]["bilden"]} (Band 1) auf {E["je_band"]["3"]["bilden"]} (Band 3), obwohl Band 3 weiter Neues bildet (Deponentien, nd-Formen, Konjunktive).')
p()
p('### E.2 Je Lektion (Fakt)')
rows=[[r['lektion'] or 'vor L1',r['gesamt'],r['bilden'],r['erkennen'],r['uebersetzen lat->dt'],r['uebersetzen dt->lat'],r['Wortschatz'],r['Satzanalyse'],r['Text/Sach/Sonstiges'],r['ohne Zuordnung (Sach-/Textaufgabe)'],L[r['lektion']]['kann_bilden'] if r['lektion'] else '-'] for r in E['je_lektion']]
table(['Lektion','Übungen','bilden','erkennen','lat→dt','dt→lat','Wortschatz','Satzanalyse','Text/Sach/Sonst.','ohne Zuord.','Kann-Ziele bilden'],rows)
p('Zwischen-Übungen ("Üben und Vertiefen") sind der vorangehenden Lektion zugeschlagen (nach Seitenzahl); Übungen vor Lektion 1 stehen unter "vor L1". Lektionen mit Kann-Zielen "bilden", aber ohne eine einzige Bilde-Übung: '+', '.join(f'L{r["lektion"]}' for r in E['je_lektion'] if r['lektion'] and L[r['lektion']]['kann_bilden'] and r['bilden']==0)+'.')
p()
p('### E.3 Lücken: Kann-Ziele "bilden" ohne Bilde-Übung (Fakt)')
b=E['bilden']
p(f'{b["ziele_gesamt"]} Kann-Ziele der Art "bilden". Bilde-Übung = Fähigkeit form_bilden oder Lösungsart enthält "bilden". **{b["ohne_jede_uebung"]}** haben gar keine zugeordnete Übung, **{b["mit_uebung_aber_ohne_bilde_uebung"]}** haben Übungen, aber keine Bilde-Übung (zusammen {b["zusammen"]} in {b["schritte_betroffen"]} Schritten, davon {b["schritte_betroffen_zielstufe_aktiv_bilden"]} mit Zielstufe "aktiv bilden"). Streng nur nach Fähigkeit form_bilden: {b["streng_nur_faehigkeit_form_bilden"]["zusammen"]}.')
rows=[]
for x in sorted(b['liste_ohne_jede']+b['liste_ohne_bilde'],key=lambda x:(x['lektion'],x['schritt'])):
    rows.append([x['schritt'].replace('G-',''),x['titel'][:46],STN.get(x['stufe_v2'],'-'),x['zielstufe_v2'] or '-','keine Übung' if x in b['liste_ohne_jede'] else 'nur andere Fähigkeit',' / '.join(t[:50] for t in x['ziele'][:2])])
table(['Schritt','Titel','Stufe','Zielstufe','Befund','Kann-Ziel(e)'],rows)
p('### E.4 Lücken: Übersetzungsziele ohne Übersetzungsübung (Fakt)')
u=E['uebersetzen']
p(f'{u["ziele_gesamt"]} Kann-Ziele der Art "uebersetzen"; **{u["ohne_jede_uebung"]}** ohne jede Übung, **{u["mit_uebung_aber_ohne_uebersetzung"]}** nur mit Nicht-Übersetzungsübungen (zusammen {u["zusammen"]} in {u["schritte_betroffen"]} Schritten).')
rows=[]
for x in sorted(u['liste_ohne_jede']+u['liste_ohne_uebersetzung'],key=lambda x:(x['lektion'],x['schritt'])):
    rows.append([x['schritt'].replace('G-',''),x['titel'][:46],STN.get(x['stufe_v2'],'-'),'keine Übung' if x in u['liste_ohne_jede'] else 'andere Fähigkeit',' / '.join(t[:50] for t in x['ziele'][:2])])
table(['Schritt','Titel','Stufe','Befund','Kann-Ziel(e)'],rows)
allg=b['liste_ohne_jede']+b['liste_ohne_bilde']
bnd=collections.Counter(1 if x['lektion']<=25 else 2 if x['lektion']<=50 else 3 for x in allg)
ak=[x for x in allg if x['zielstufe_v2']=='aktiv bilden']
p(f'**Einschätzung E.** Die {b["zusammen"]} Bilde-Lücken verteilen sich auf Band 1: {bnd[1]}, Band 2: {bnd[2]}, Band 3: {bnd[3]} Kann-Ziele. Davon sind nur {len(ak)} Schritte mit Zielstufe "aktiv bilden" (**dort lohnt eine App-Aufgabe zuerst**): '+'; '.join(x["schritt"].replace("G-","")+' '+x["titel"][:30] for x in ak)+'. Die übrigen Lücken sind meist Satzlehre-Ziele mit "bilden" im Sinn von "einen deutschen Satz/Nebensatz formulieren" (Zielstufe "sicher erkennen und übersetzen"); sie sind eher Übersetzungs- als Formenübungen. Dt→lat-Aufgaben fehlen im Buch fast ganz (13 von 886); ob das Lernziel sie braucht, ist eine fachliche Entscheidung (für Kleines Latinum meist nur lat→dt).')
p()
# ---------- Grenzen
p('## Grenzen der Daten')
for t in [
 'Die Lernlast zählt nur, was das Buch **ausweist**. Bei 131 a-/e-/i-Verben gibt das Buch keine Stammformen an (nur Infinitiv/Präsens); ich unterstelle das Muster (a: -āvī/-ātum, e: -uī/-itum, i: -īvī/-ītum). Ich habe die Liste gegen bekannte Ausreißer gelesen (dare, stāre, iuvāre, secāre, cubāre usw. sind im Buch ausgewiesen und gezählt; unter den 131 ist mir kein Ausreißer aufgefallen), aber das ist Fachwissen, kein Datenbefund. Die Zahl der unregelmäßigen a-/e-/i-Verben ist deshalb eher eine untere Grenze.',
 'Bedeutungen: Semikolon als Trennzeichen ist eine Konvention des Buchs, keine Garantie. cūrāre (+5) und ratiō (+5) zeigen die Streuung; Formeinträge (esse, ego) habe ich von Hand korrigiert.',
 'Genus-, Genitiv- und Besonderheiten-Regeln sind meine Setzungen (siehe A.1); Ergänzungen zur Vorgabe sind benannt (Plural -ae/-ī, Pronomen-Deklination, Zusatzformen, Präpositionsrektion). Wer sie weglässt, senkt die Summe um etwa 2 % (57 von 3064 Merkeinheiten); von den 93 Wörtern mit mindestens 5 Merkeinheiten bleiben 87 darüber, die Spitze ändert sich kaum.',
 'Stufen sind VORSCHLAG ungeprüft (v2); 84 Wörter und 73 Grammatikschritte sind strittig. "Teuer und Kern/Rand" ändert sich mit jeder Stufenänderung.',
 'Graph: 68 % der Kanten sind Stichwort-Kanten aus einer Handtabelle; die Abhängigenzahlen sind aufgebläht durch Ketten; der Graph bildet "das Buch sagt, es braucht das", nicht die logische Abhängigkeit (Beispiel: beim NcI sind AcI und Passiv Voraussetzungen, siehe C.3).',
 'Übungen: Zuordnung zu Zielen ist teils "mittel" (250 von 779) oder fehlt (55 "nicht zugeordnet", 107 Sach-/Textaufgaben). Zwischen-Übungen sind nur über die Seitenzahl einer Lektion zugeordnet. "Spätere Übung" = Lektion des Buchs, nicht Zeitpunkt der App.',
 'Textmaße kommen aus `niveau_je_lektion.csv` (Haupttext je Lektion, ohne Einstiegsstücke und Zusatztexte). Wörter je Satz und längster Satz sind Mittel bzw. Maximum eines Textes und hängen von der Satzzählung ab.',
 'Formen-Zellen sind eine Näherung (Tabellenaufbau uneinheitlich); Lektionen ohne Formentabellen im Bestand (z. B. L9, L17) erscheinen mit 0 Zellen, auch wo Formen geübt werden.',
 'Lektion 25 enthält laut Daten keine neuen Wörter, Schritte oder Kann-Ziele (Lektüre-Lektion); ihr Lastwert ist ein Randfall.',
]: p('- '+t)
open(P+'analyse_aufwand.md','w',encoding='utf-8').write('\n'.join(md)+'\n')
# ---------- JSON
def verb_kurz(v): 
    return None if not v else {k:v[k] for k in ('konj','flags','perfart_skript','perfart_buch','praes','perf','ppp','quelle','in_tabelle')}
woerter=[]
for x in A:
    d=x['details']
    woerter.append({'lemma_id':x['lemma_id'],'grundform':x['grundform'],'wortart':x['wortart'],'band':x['band'],'lektion':x['lektion'],'stufe_v2':x['stufe_v2'],'stufe_v2_mit_komposita':x['stufe_v2_mit_komposita'],'strittig':x['strittig'],
      'merkeinheiten':x['merkeinheiten'],'aufschluesselung':x['aufschluesselung'],'bedeutungsgruppen':d['bedeutungsgruppen'],'stammform_posten':d['stammform_posten'],'rektion_typen':d['rektion_typen'],'besonderheiten':d['besonderheiten'],
      'verb':verb_kurz(d['verb']),'last_nach_lektion':x['last_nach_lektion'],'wendungen_anzahl':x['wendungen_anzahl'],'teuer':x['merkeinheiten']>=SCHW,
      'teuer_und_kern':x['merkeinheiten']>=SCHW and x['stufe_v2']==1,'teuer_und_rand':x['merkeinheiten']>=SCHW and x['stufe_v2']==3})
out={'meta':{'stand':'12.12.2026','status':'VORSCHLAG, ungeprueft','skripte':OUT,'quellen':['bestand/lemmata.json','bestand/lernziele.json','bestand/uebungen.json','bestand/uebung_ziel_zuordnung.json','bestand/niveau_je_lektion.csv','band*/formen/band*_formen_buch_konsens.json','plan/wichtigkeit_woerter_v2.json','plan/wichtigkeit_grammatik_v2.json'],
 'schwelle_teuer':SCHW},
 'zusammenfassung':{'woerter':N,'merkeinheiten_gesamt':tot,'mittel':round(statistics.mean(mw),3),'verteilung':{str(k):v for k,v in sorted(c.items())},'teuer':len(teuer),'teuer_und_kern':len(kt),'teuer_und_rand':len(rt),
   'verben':Bv['verben_gesamt'],'stammform_punkte':Bv['stammform_punkte_gesamt'],'komposita_mit_simplex':Bv['komposita_anzahl'],'ersparte_punkte_max':Bv['ersparte_punkte_max'],
   'schwerste_lektionen':D['schwerste10'],'leichteste_lektionen':D['leichteste10'],'schwere_paare':D['schwere_paare']},
 'woerter':woerter,
 'verb_lerngruppen':{'zaehlung_je_konjugation':Bv['zaehlung_je_konjugation'],'perfektarten':Bv['perfektarten'],'perfektarten_je_konjugation':Bv['perfektarten_je_konjugation'],'abweichungen_skript_buch':Bv['abweichungen_skript_buch'],'reihen':Bv['reihen'],'komposita_familien':Bv['komposita_familien'],'verben':Bv['verben']},
 'graph_kennzahlen':{'aufloesung':C['aufloesung'],'je_schritt':C['metriken'],'top20_abhaengige':C['top20_abhaengige'],'ketten':C['ketten'],'laengste_ketten':C['laengste_ketten'],'vergessensgefahr':C['vergessensgefahr'],'uebungen_spaeter_verteilung':C['uebungen_spaeter_verteilung_neustoff']},
 'lastwert_je_lektion':{'teilgroessen':D['teilgroessen'],'lektionen':D['lektionen'],'schwerste10':D['schwerste10'],'leichteste10':D['leichteste10'],'schwere_paare':D['schwere_paare'],'korrelationen':D['korrelationen'],'je_band':D['je_band']},
 'uebungsmix':E}
sj(out,P+'analyse_aufwand.json')
print('md zeilen',len(md))
