import json,collections,sys,random
sys.path.insert(0,'/home/claude/skripte/stufen_v2')
from parse import load_all
import urteile_englisch as UE
import komposita as KP
P='/home/claude/latein/plan/'
W,Gr,E1,E2,bad=load_all()
w=json.load(open(P+'wichtigkeit_woerter_v2.json')); g=json.load(open(P+'wichtigkeit_grammatik_v2.json')); e=json.load(open(P+'englisch_v2.json'))
WL={x['lemma_id']:x for x in w['lemmata']}; GL={x['g_id']:x for x in g['schritte']}; EL={x['lemma_id']:x for x in e['lemmata']}
def c(s): return str(s).replace('|','/').replace('\n',' ') if s is not None else ''
o=[]; A=o.append
wz=w['meta']['zahlen']; gz=g['meta']['zahlen']; ez=e['meta']['zahlen']
A('# Stufen und Englisch, Fassung 2 (Wörter, Grammatik, englische Kurzbedeutungen)\n')
A('Stand 12.12.2026. Status: VORSCHLAG, ungeprüft. Bestand und Fassung 1 unverändert; Ergebnisdateien `wichtigkeit_woerter_v2.json`, `wichtigkeit_grammatik_v2.json`, `englisch_v2.json` in diesem Ordner. Skripte: `/home/claude/skripte/stufen_v2/` (`parse.py`, `komposita.py`, `build.py`, `bericht.py`, Urteilsdateien `urteile_*.py`).\n')
A('Kennzeichnung: **Fakt** = aus Dateien oder ChatGPTs Nachrichten gezählt/zitiert; **Annahme** = nicht belegt; **Urteil** = Fachurteil (ChatGPT oder Helfer 3). „Helfer“ = die zwei Claude-Helfer der Fassung 1, „Helfer 3“ = ich als dritter Leser.\n')
# ---------------- 0 Kontrollsummen
A('## 0. Zerlegung der Nachrichten und Kontrollsummen\n')
A('**Fakt.** Alle 19 Nachrichten (1718–1736) wurden vollständig gelesen. Format je Nachricht: Kopfzeile, danach eine Zeile je Eintrag, Felder durch ` | ` getrennt (Wörter 5 Felder, Grammatik 6, Englisch-Beanstandung 6, Englisch neu 3). Per Skript (`parse.py`) wurden alle Zeilen mit der erwarteten Feldzahl zerlegt: **0 Zeilen waren nicht sauber zerlegbar, 0 Handnachträge.** Keine Kennung kommt doppelt vor.\n')
A('| Nachricht | Inhalt | Zeilen zerlegt | ChatGPT-Angabe / Soll | Befund |\n|---|---|---|---|---|')
A('| 1718 | Urteil zur Wortregel, Zusatzregel Komposita | (Fließtext) | Basis 419/568/285 wird 430/565/277 | stimmt mit `wichtigkeit_woerter.json` (`zahlen.je_stufe`) überein |')
A('| 1719 | Wörter Block 1, Abweichungen | 43 | — | — |')
A('| 1720 | Wörter Block 2, Abweichungen | 41 | 84 Abweichungen bei 291 gelesenen | 43+41 = **84** ✓ |')
A('| 1721 | Autorenlektüre entfällt | (Fließtext) | gemäß 1717 | ✓ |')
A('| 1722 | Quellen Grammatikhäufigkeit | (Fließtext) | — | — |')
A('| 1723 | Grammatik A (alle 34 S3) | 34 | — | — |')
A('| 1724 | Grammatik B (Streitfälle) | 33 | — | — |')
A('| 1725 | Grammatik C (übrige Abweichungen) | 30 | 97 Zeilen | 34+33+30 = **97** ✓ |')
A('| 1726 | Englisch 1–210, Beanstandungen | 33 | — | — |')
A('| 1727 | Englisch 211–420 | 35 | — | — |')
A('| 1728 | Englisch 421–630 | 31 | — | — |')
A('| 1729 | Englisch 631–828 | 44 | 143 Beanstandungen | 33+35+31+44 = **143** ✓ (Schlusszeile: „828 geprüft, 143 beanstandet“) |')
A('| 1730–1734 | Englisch neu, je 80 | 5 x 80 = 400 | — | — |')
A('| 1735 | Englisch neu, Rest | 44 | 444 neue Bedeutungen | 400+44 = **444** ✓ |')
A('| 1736 | Stand | (Fließtext) | alle Zahlen | s. unten |\n')
A('**Prüfungen gegen die Dateien (Fakt):**\n')
A('- Wörter: Alle 84 Kennungen existieren in `wichtigkeit_woerter.json`; die von ChatGPT genannte „bisherige Stufe“ stimmt in allen 84 Zeilen mit der Helferstufe überein. Die Verteilung der ChatGPT-Abweichungen: 3→2: 57, 2→1: 14, 1→2: 8, 3→1: 5.')
A('- **291 gelesene Lemmata**: ChatGPT nennt die Menge nicht einzeln. Rekonstruktion aus dem Auftrag 1716 (alle 126 `unsicher=true` + 60 Stufe 2 mit DCC-Rang 301–500 + 119 Stufe 3 aus Band 1 und 2): 126 + 60 + 119 = 305, abzüglich 14 Überschneidungen = **291**, genau ChatGPTs Zahl. Alle 84 Abweichungen liegen in dieser Menge. 291 − 84 = **207 unverändert** ✓.')
A('- Grammatik: Alle 97 g_id und alle Titel stimmen mit `wichtigkeit_grammatik.json` überein, ebenso die Altstufe. Alle 34 Stufe-3-Schritte der Helferdatei sind unter den 97 (0 fehlen) ✓. Von den 97 Zeilen weichen **73** in der Stufe von der Helferdatei ab, **24** haben gleiche Stufe (darunter 2 Schritte, die beide auf Stufe 3 lassen). Die übrigen 108 der 205 Schritte hat ChatGPT nicht aufgeführt („nur Abweichungen“, Kopf 1725): **Annahme**, dass dort keine Abweichung besteht.')
A('- Englisch: Alle 143 Beanstandungen betreffen Lemmata mit Vorschlag; der zitierte Vorschlag („DCC“-Feld) stimmt in allen 143 Zeilen wörtlich mit `wortschatz_abgleich_kernlisten.json` überein. Die 444 neuen Kennungen sind **genau** die 444 Lemmata ohne Vorschlag (Mengengleichheit geprüft); 828 + 444 = 1272 ✓; 828 − 143 = **685** ohne Einwand ✓.')
A('- Zitierte deutsche Bedeutung in den 143 Beanstandungszeilen: in 135 Zeilen identisch mit `bedeutungen_gesamt` aus `lemmata.json`, in **8 Zeilen** nur im Trennzeichen verschieden (ChatGPT setzt ` / ` oder Leerzeichen, wo die Datei `;` oder einen Zeilenumbruch hat: L-num, L-afficere, L-cognoscere, L-quam, L-regio, L-continere, L-aliquis, L-mirari). Kein inhaltlicher Unterschied.')
A('- 60 Vorschläge mit unsicherer Zuordnung: 33 davon stehen unter den 143 Beanstandungen (ChatGPT: „einschließlich aller 60 unsicheren geprüft“).')
A('- Punkt 3 (Autorenliste) entfällt laut 1717; 1721 dokumentiert das. Keine Differenz.')
A('- ChatGPT zählt „143 beanstandet (einschließlich Teiltreffern und irreführender Zusätze, keine reine Fehlerzahl)“. **Einschätzung:** Die 143 sind kein Maß für Fehlerquote; bei meiner Gegenlesung hielt ich 109 ihrer Ersatzwerte unverändert (nur Form), 32 änderte ich inhaltlich, 2 sind unklar.')
A('- ChatGPT schreibt, es habe „alle 18 Nachrichten 1718–1735 zurückgelesen“; vorliegen 19 Dateien (1718–1736), 1736 ist der Stand. Keine inhaltliche Differenz.\n')
A('**Differenzen:** keine Zahl weicht ab. Offene Punkte nur: (1) die 291 sind rekonstruiert, nicht von ChatGPT aufgelistet; (2) die 108 nicht aufgeführten Grammatikschritte sind als „keine Abweichung“ gelesen.\n')
# ---------------- 1 Wörter
A('## 1. Wörter, Fassung 2\n')
A('### 1a. ChatGPTs Urteil zur Regel (Nachricht 1718, in meinen Worten)\n')
A('**Bestätigt:** Die Drei-Stufen-Regel (Rang in der Häufigkeitsliste, Schullisten, Sonderregeln für Satzbau-, Muster- und Dichterwörter) ist als **erste Sortierung tragfähig**; die Grenzen 300/500/1000 sollen bleiben, aber nicht als natürliche Grenzen ausgegeben werden. Die Zahlen 430/565/277 stimmen mit den Dateien überein.')
A('**Kritisiert / zu ändern:** (1) Die 17 „Zweifel unter 60 Stichproben“ sind Selbstzweifel des Helfers, keine gemessene Fehlerquote. (2) DCC und RLP sind nicht unabhängig (zählen zusammen als eine Quelle); die statistische Unabhängigkeit der Schullisten ist nicht belegt. (3) Vor jeder Einstufung Wortart und Buchsinn prüfen; bei Alias und Homonym keinen fremden Einzelrang vererben; RLP-Rang nur bei gesicherter Identität als Ersatz, markiert. (4) Stufe 1 auch ohne hohen Rang, wenn ein Wort regelmäßig Satzgrenzen, Rollen, Negation oder Zeitverhältnis entscheidet; eine Liste allein macht eine seltene Präposition nicht zum Kern; Partikeln nach Funktion. (5) Musterwörter als Bildungsmodell mindestens S2, die Wortbedeutung getrennt bewerten; Dichterabschlag nur bei wirklich poetischem Buchsinn; Zahlen als System lernen; domī/domum und feste Wendungen einzeln nach Funktion einstufen, weil der häufigste Bestandteil kein Beleg für die ganze Wendung ist. (6) Eine auf S1-Grundverben beschränkte Kompositaregel scheitert, weil z. B. dūcere S1, pellere aber S2 ist (expellere).')
A('**Zusatzregel für zusammengesetzte Verben (ChatGPT, ausdrücklich „Fachvorschlag“, keine gemessene Häufigkeit):** Nur Stufe-3-Verben prüfen. Auf **S2 anheben**, wenn alle vier Bedingungen gelten: (1) Grundverb S1 oder S2 und bis Ende Band 3 gelernt; (2) Präfix mit genau dieser Bedeutung bekannt (einschließlich Lautvarianten); (3) Stammwechsel erklärbar; (4) mindestens eine zentrale Buchbedeutung ist aus beiden Teilen ohne zusätzliche Bedeutungsverschiebung erschließbar. Sonst S3 und Einzelfallprüfung bei wichtiger Konstruktion oder mehrfacher Verwendung in verschiedenen Lektionstexten. **Nie allein dadurch S1.** Beispiele: redūcere = zurück + führen, expellere = hinaus + treiben, beide S2; „verbannen“ als zusätzliche Bedeutung sichern. Transparenz getrennt von Wichtigkeit markieren.\n')
A('### 1b. Zusatzregel auf alle Lemmata angewendet\n')
k=w['komposita_pruefung']; nraise=sum(1 for x in k if x['entscheidung']=='S3 -> S2')
A(f'**Vorgehen (Fakt/Annahme getrennt).** Fakt: Geprüft wurden alle 120 Stufe-3-Verben (Wortart verb). `komposita.py` zerlegt automatisch Präfix + Grundverb (Präfixtabelle mit Lautvarianten, Ablaut-Rückführung) und prüft Bedingung 1 gegen die Daten (Grundverb als Lemma vorhanden, Stufe 1/2, Band ≤ 3). Bedingungen 2–4 sind **mein Handurteil** je Kandidat (Tabelle unten). Als Kompositum erkannt: **{len(k)}** der 120 Stufe-3-Verben. Es ändert sich nur, wenn alle vier Bedingungen eindeutig „ja“ sind; jedes „zweifel“ lässt das Wort auf S3 und markiert es als Zweifelsfall.')
A(f'**Ergebnis:** **{nraise} Wörter wechseln von S3 auf S2**, {sum(1 for x in k if x["entscheidung"]!="S3 -> S2" and x["zweifel"])} bleiben als Zweifelsfall auf S3, {sum(1 for x in k if x["entscheidung"]!="S3 -> S2" and not x["zweifel"])} bleiben klar auf S3. Auffälligkeit: Die Grundverben von eicere/subicere/obicere/conicere fehlen im Buch, denn das Lernwort `iacēre` heißt „liegen“, die Komposita gehören zu `iacere` „werfen“ (kein Lemma): Bedingung 1 nicht erfüllt. Ebenso fehlen specere, struere, stinguere, prehendere, plēre als Lemma (comprehendere, reprehendere, prōspicere, dēspicere, perspicere, circumspicere, exstruere, exstinguere, complēre bleiben S3, Einzelfallprüfung).\n')
A('**Wechsel S3 → S2 durch die Regel (von Fassung 1 aus):**\n')
A('| lemma_id | Grundform | deutsch | Grundverb (Stufe) | Präfix | 1 | 2 | 3 | 4 | Fassung 2 ohne Regel | mit Regel |\n|---|---|---|---|---|---|---|---|---|---|---|')
for x in k:
    if x['entscheidung']=='S3 -> S2':
        l=WL[x['lemma_id']]
        A(f"| {x['lemma_id']} | {c(l['grundform'])} | {c(l['deutsch'])[:50]} | {c(x.get('grundverb_form'))} ({x.get('grundverb_stufe')}) | {c(([z['praefix'] for z in KP.zerlegen(KP.w[[q['lemma_id'] for q in KP.w].index(x['lemma_id'])]) if z['grundverb']==x.get('grundverb')] or ['?'])[0])}- | ja | ja | ja | ja | {l['stufe_v2']} | {l['stufe_v2_mit_komposita']} |")
dv=[x['lemma_id'] for x in k if x['entscheidung']=='S3 -> S2' and WL[x['lemma_id']]['stufe_v2']<3]
A(f'\nVon diesen {nraise} hebt bei {len(dv)} bereits die Mehrheit der drei Urteile auf S2 an ({", ".join(dv)}); durch die Regel kommen also **{nraise-len(dv)}** zusätzliche Wechsel hinzu (stufe_v2 → stufe_v2_mit_komposita).\n')
A('**Zweifelsfälle und Verneinungen (bleiben S3):**\n')
A('| lemma_id | Grundform | Grundverb | 1 | 2 | 3 | 4 | Zweifel | Grund |\n|---|---|---|---|---|---|---|---|---|')
for x in k:
    if x['entscheidung']!='S3 -> S2':
        l=WL[x['lemma_id']]; b=x['bedingungen'] if 'bedingungen' in x else None
        A(f"| {x['lemma_id']} | {c(l['grundform'])} | {c(x.get('grundverb_form') or x.get('grundverb') or '-')} | {'ja' if x['bed1'] else 'nein'} | {x['bed2']} | {x['bed3']} | {x['bed4']} | {'ja' if x['zweifel'] else 'nein'} | {c(x['notiz'])} |")
A('\n**Einschätzung.** Die Regel erfasst Transparenz, nicht Wichtigkeit: Sie hebt seltene, aber durchsichtige Komposita (z. B. praemittere, abdūcere) an, die ich als drittes Urteil bewusst auf S3 ließ (siehe 1c). Der Projektleiter sollte entscheiden, ob stufe_v2 oder stufe_v2_mit_komposita gelten soll; ich habe beide gerechnet. ChatGPTs eigene Beispiele redūcere und expellere liegen bei allen drei Lesern bzw. durch Mehrheit schon auf S2.\n')
# 1c
A('### 1c. Die 84 Abweichungen mit drittem Urteil\n')
A('Maßstab (Helfer 3): Wie wichtig ist das Wort, um lateinische Lehrbuchtexte bis Ende Klasse 8 zu lesen und als Grundlage für späteres Latein? Alle Begründungen sind **Fachurteil**; Häufigkeitsaussagen sind Einschätzungen, keine Zählungen.\n')
A('| lemma_id | Grundform | deutsch | Helfer | ChatGPT | ChatGPTs Grund | Helfer 3 | Begründung Helfer 3 | Fassung 2 |\n|---|---|---|---|---|---|---|---|---|')
for n,p in W:
    l=WL[p[0]]
    A(f"| {p[0]} | {c(l['grundform'])} | {c(l['deutsch'])[:45]} | {l['stufe_helfer']} | {l['stufe_chatgpt']} | {c(l['chatgpt_grund'])} | {l['stufe_helfer3']} | {c(l['helfer3_begruendung'])} | {l['stufe_v2']} |")
cc=collections.Counter()
for n,p in W:
    l=WL[p[0]]; v=[l['stufe_helfer'],l['stufe_chatgpt'],l['stufe_helfer3']]
    cc['Helfer 3 gleich Helfer' if v[2]==v[0] else ('Helfer 3 gleich ChatGPT' if v[2]==v[1] else 'Helfer 3 dritte Stufe')]+=1
A(f'\n**Fakt:** Helfer 3 schließt sich in {cc["Helfer 3 gleich Helfer"]} Fällen dem Helfer an, in {cc["Helfer 3 gleich ChatGPT"]} ChatGPT an und urteilt in {cc["Helfer 3 dritte Stufe"]} Fällen anders als beide (dann gilt die mittlere Stufe 2). **Einschätzung:** ChatGPT hebt Rand-Wörter (3→2) überwiegend wegen Alltags-/Rollenwörtern an; ich folge dem nur bei Wörtern, die in Erzähl- und Kriegstexten der Bände 2/3 häufig sind (Verben wie expellere, commovēre, reducere), nicht bei Sachwortschatz und durchsichtigen Ableitungen (serva, cēnāre, vendere, nūper).\n')
A('### 1d. Fassung 2 der Wörter\n')
A('Regel: Mehrheit der drei Urteile; bei drei verschiedenen Urteilen die mittlere Stufe; `strittig=true`, wenn nicht alle drei gleich. Für von ChatGPT gelesene, nicht beanstandete Lemmata (207) gilt ChatGPT = Helfer (`leser=2`, nicht strittig). Für die 981 nicht gelesenen bleibt die Helferstufe (`gelesen_von_chatgpt=false`, `leser=1`). Alle 84 Abweichungen sind damit strittig, da die drei Urteile nie identisch sind.\n')
def tab(zz,titel,keys):
    A(f'**{titel}**\n'); A('| Stufe | '+' | '.join(n for n,_ in keys)+' |\n|---|'+'---|'*len(keys))
    for s in ('1','2','3'):
        A(f'| {s} ({ {"1":"Kern","2":"wichtig","3":"Rand"}[s]}) | '+' | '.join(str(f(s)) for _,f in keys)+' |')
    A('')
tab(wz,'Wörter gesamt (1272)',[('Fassung 1',lambda s:wz['gesamt']['v1'][s]),('Fassung 2 (Mehrheit)',lambda s:wz['gesamt']['v2'][s]),('Fassung 2 + Komposita-Regel',lambda s:wz['gesamt']['v2_mit_komposita'][s])])
for b,n in (('1',452),('2',457),('3',363)):
    tab(wz,f'Band {b} ({n} Lemmata eingeführt)',[('Fassung 1',lambda s,b=b:wz['je_band'][b]['v1'][s]),('Fassung 2',lambda s,b=b:wz['je_band'][b]['v2'][s]),('Fassung 2 + Komposita',lambda s,b=b:wz['je_band'][b]['v2_mit_komposita'][s])])
A(f"**Strittig:** {wz['strittig']} Lemmata (alle von ChatGPT abweichenden). **Stufenwechsel gegenüber Fassung 1:** {wz['wechsel_v1_v2']} durch die Mehrheit ({wz['wechsel_matrix_v1_v2']}), {wz['wechsel_mit_komposita']} mit Komposita-Regel ({wz['wechsel_matrix_v1_v2_mit_komposita']}). Die übrigen {84-wz['wechsel_v1_v2']} Abweichungen bleiben auf der Helferstufe, weil Helfer 3 dem Helfer folgt (z. B. serva, cēnāre, nūper).\n")
A('**Alle 29 Wörter, deren Stufe sich durch die Mehrheit ändert:**\n')
A('| lemma_id | Grundform | Fassung 1 | ChatGPT | Helfer 3 | Fassung 2 |\n|---|---|---|---|---|---|')
for l in w['lemmata']:
    if l['wechsel_v1_v2']: A(f"| {l['lemma_id']} | {c(l['grundform'])} | {l['stufe_v1']} | {l['stufe_chatgpt']} | {l['stufe_helfer3']} | {l['stufe_v2']} |")
A('')
# ---------------- 2 Grammatik
A('## 2. Grammatik, Fassung 2\n')
A('### 2a. ChatGPTs Quellenurteil (Nachricht 1722)\n')
A('**Zusätzliche Quelle (Angabe ChatGPT, von mir nicht nachgeprüft, kein Internet):** J. J. Schlicher (1936), *The Development of Caesar’s Narrative Style*, Classical Philology 31(3), 212–224, nur **indirekt** belegt über Anjalie Field, *An Automated Approach to Syntax-based Analysis of Classical Latin*, Digital Classics Online 2(3), 2016, §5.1 S. 69–70 (https://journals.ub.uni-heidelberg.de/index.php/dco/article/view/32315/28166). Dazu hat ChatGPT Field §§4.2–5.1, Tab. 3–4, Abb. 4–5 im Volltext geprüft und als weitere Spur J. C. McKeown, *Classical Latin*, Kap. 20 (https://www.jcmckeown.com/fch20.php).')
A('**Was die Quellen hergeben:** Schlicher zählt von Hand in Caesar BG I–VII temporale/begleitende Nebensätze, Ablativi absoluti und Partizipialgruppen (Anteile bezogen auf die Summe der gezählten Konstruktionen, nicht auf alle Sätze). Field wertet cum-Sätze und Abl. abs. bei Caesar und Cicero automatisch aus (Vergleich nach Textlänge). Der Abl.-abs.-Anteil bei Caesar steigt von I bis III, fällt bis V und steigt bis VII, bei Schlicher und Field trotz verschiedener Nenner ähnlich; Buch VIII (Hirtius) getrennt betrachten. McKeown nennt für Cicero 2048 Gerundiva und 1020 Gerundien.')
A('**Was sie nicht hergeben:** Keine umfassende moderne Häufigkeitstabelle passend zu den 205 Schritten; Schlichers Originalzahlen hat ChatGPT nicht selbst eingesehen; Fields Genauigkeitstabellen sind keine Vorkommenszahlen; McKeowns Zahlen sind ohne dokumentierte Zählmethodik, daher „kein belastbares Lerngewicht“. Die Aussage in `wichtigkeit_grammatik.md` §0, Byrne sei die „einzige echte Zählung“, sei zu weitgehend.')
A('**Fachurteil ChatGPT zu §§2–3:** ODER-Regel (Häufigkeit hoch ODER Voraussetzungsrolle hoch) als Vorauswahl behalten; späte Einführung mit wenigen Folgeschritten als fehlende Beobachtungszeit behandeln; S3 nur nach zusätzlicher Prüfung, dass der Ausfall den Satzsinn kaum gefährdet; je Phänomen Treffer je 1000 Wörter und Zahl der Texte in den letzten Buchtexten zählen (fehlende Annotation ist nicht null); direkte Voraussetzungen stärker gewichten als lange Ketten; die Metaregel „Übersichten erben die kleinste Stufe“ widerspricht „häufigste Stufe“ (§3), Übersichten nicht zusätzlich als Stoff gewichten. **Einschätzung:** Die zusätzliche Quelle stützt allenfalls Abl. abs./cum-Sätze bei Caesar; für alle übrigen Schritte bleibt die Gewichtung ein Fachurteil.\n')
A('### 2b. Die 97 ChatGPT-Zeilen\n')
A('Zielstufe-Skala (aufsteigend anspruchsvoll): nur erkennen < sicher erkennen und übersetzen < aktiv bilden. ChatGPT benutzt nur „aktiv bilden“ (34) und „sicher erkennen und übersetzen“ (63), nie „nur erkennen“; es erklärt „aktiv“ ausdrücklich als „umfasst auch Verstehen“.\n')
A('| g_id | Titel | Helfer | ChatGPT | Ziel ChatGPT | Ziel Helfer | Ziel Fassung 2 | ChatGPTs Grund |\n|---|---|---|---|---|---|---|---|')
for n,p in Gr:
    s=GL[p[0]]
    A(f"| {p[0]} | {c(p[1])[:70]} | {p[2]} | {p[3]} | {c(p[4])} | {c(s['zielstufe_helfer'])} | {c(s['zielstufe_v2'])}{' (strittig)' if s['zielstufe_strittig'] else ''} | {c(p[5])} |")
A('')
A('### 2c. Drittes Urteil (nur die 73 Zeilen mit abweichender Stufe)\n')
A('Maßstab: was muss ein Kind Ende Klasse 8 sicher können; Schritte mit Lehrplanbezug (`lehrplan_klasse` gesetzt) kann ich nicht auf 3 setzen. **Fakt:** ChatGPT stuft die 34 Stufe-3-Schritte so ein: 28 → S2, 4 → S1, 2 bleiben S3. **Einschätzung:** Von 34 helfer-S3-Schritten haben 30 einen Lehrplanbezug Klasse 6–8 und sind schon deshalb nicht Rand.\n')
A('| g_id | Titel | Lehrplan | Helfer | ChatGPT | Helfer 3 | Begründung Helfer 3 | Fassung 2 |\n|---|---|---|---|---|---|---|---|')
for n,p in Gr:
    s=GL[p[0]]
    if s['strittig']: A(f"| {p[0]} | {c(p[1])[:60]} | {s['lehrplan_klasse'] or '-'} | {s['stufe_helfer']} | {s['stufe_chatgpt']} | {s['stufe_helfer3']} | {c(s['helfer3_begruendung'])} | {s['stufe_v2']} |")
A('')
A('### 2d. Fassung 2 der Grammatik\n')
A('Regel wie bei den Wörtern. Für die 24 Zeilen mit gleicher Stufe (zwei Leser einig, `leser=2`, nicht strittig) und die 108 nicht aufgeführten Schritte gilt Helfer = ChatGPT; eine dritte Lesung fand dort nicht statt. Zielstufe: bei Abweichung die anspruchsvollere, `zielstufe_strittig=true`.\n')
tab(gz,'Grammatik gesamt (205 Schritte)',[('Fassung 1',lambda s:gz['gesamt']['v1'][s]),('Fassung 2',lambda s:gz['gesamt']['v2'][s])])
for b in '123':
    tab(gz,f'Band {b}',[('Fassung 1',lambda s,b=b:gz['je_band'][b]['v1'][s]),('Fassung 2',lambda s,b=b:gz['je_band'][b]['v2'][s])])
A(f"**Strittig (Stufe):** {gz['strittig']}; **Zielstufe strittig:** {gz['zielstufe_strittig']} (von 97 Zeilen); **Stufenwechsel gegenüber Fassung 1:** {gz['wechsel_v1_v2']} ({gz['wechsel_matrix']}). Zielstufe Fassung 2: {gz['zielstufe_v2']} (Helferdatei: {gz['zielstufe_helfer']}).\n")
A('**Einschätzung:** Das Ergebnis verschiebt die Grammatik deutlich nach oben (Stufe 1: 82 → 102; Stufe 3: 34 → 3). Der Hauptgrund ist der Maßstab „Lehrplan Klasse 6–8“: Beide Leser und ich lassen keinen Lehrplanschritt als Rand stehen. Verbleibende Stufe 3: Numeralia 11–2000 (G-B2-L29-G2F), Imperativ von dīcere/dūcere/facere/ferre (G-B2-L49-G2F), Adjektive mit Genitiv (G-B2-L46-G2S). Die 108 ungelesenen Schritte sind unverändert; das Ergebnis hängt daher stark an meinem Einzelurteil bei den 73 strittigen Schritten.\n')
A('**Alle Stufenwechsel (Fassung 1 → 2):**\n')
A('| g_id | Titel | Fassung 1 | ChatGPT | Helfer 3 | Fassung 2 |\n|---|---|---|---|---|---|')
for s in g['schritte']:
    if s['wechsel_v1_v2']: A(f"| {s['g_id']} | {c(s['titel'])[:70]} | {s['stufe_v1']} | {s['stufe_chatgpt']} | {s['stufe_helfer3']} | {s['stufe_v2']} |")
A('')
# ---------------- 3 Englisch
A('## 3. Englisch, Fassung 2\n')
A('### 3a. Ausgangsvorschläge und Beanstandungen\n')
A('**Fakt:** 828 Vorschläge (Quelle DCC Latin Core Vocabulary, CC BY-SA 3.0 laut Dateiangabe) sind übernommen (Feld `englisch_dcc`); bei den 143 Beanstandungen steht ChatGPTs „bessere Entsprechung“ in `englisch_chatgpt`, mein Urteil in `urteil_helfer3`/`englisch_helfer3`. Form von `englisch_v2`: Kleinschreibung, Verben mit „to“, Substantive ohne Artikel; **Semikolon** trennt Bedeutungen in der Reihenfolge der deutschen Buchbedeutungen, **Komma** trennt Synonyme derselben Bedeutung, höchstens drei. Rein formale Anpassungen (to, Semikolon, Kleinschreibung) zählen als „übernehmen“.\n')
A('### 3b. Die 143 Beanstandungen, dritte Lesung\n')
A('Urteil: **übernehmen** (ChatGPT-Ersatz, ggf. nur Form angepasst) / **ändern** / **unklar**.\n')
A('| # | lemma_id | Grundform | deutsch | DCC | ChatGPT-Ersatz (Problem) | Urteil | englisch_v2 | Grund / Status |\n|---|---|---|---|---|---|---|---|---|')
for i,(n,p) in enumerate(E1):
    x=EL[p[0]]
    A(f"| {i+1} | {p[0]} | {c(p[1])} | {c(x['deutsch'])[:45]} | {c(p[3])[:40]} | {c(p[5])} ({c(p[4])[:40]}) | {x['urteil_helfer3']} | {c(x['englisch_v2'])} | {c(x['begruendung_helfer3'])[:60]}; {x['status']} |")
A(f"\n**Fakt:** übernehmen {ez['beanstandungen_urteil_helfer3'].get('übernehmen',0)}, ändern {ez['beanstandungen_urteil_helfer3'].get('ändern',0)}, unklar {ez['beanstandungen_urteil_helfer3'].get('unklar',0)}. **Einschätzung:** ChatGPTs Beanstandungen sind überwiegend berechtigt (falsche Hauptbedeutung, Homonymvermischung, Mischglossen wie vine/wine, Femininum/Maskulinum bei dea/deus, domina/dominus, filius/filia). Meine Änderungen betreffen meist fehlende Buchbedeutungen im Ersatz (z. B. valēre „Einfluss haben“, agmen „Schar“), Infinitivform (dēbēre, „to have to“) und unidiomatische Ersatzwerte (domina, dominus, errāre).\n")
A('### 3c. Die 444 neuen Vorschläge, dritte Lesung\n')
A(f"**Fakt:** Alle 444 Zeilen wurden einzeln gegen `bedeutungen_gesamt` (erste Bedeutung = Hauptbedeutung), Wortart und Homonyme gelesen. Ergebnis: übernehmen {ez['neue_vorschlaege_urteil_helfer3'].get('übernehmen',0)}, ändern {ez['neue_vorschlaege_urteil_helfer3'].get('ändern',0)}. Die Änderungen sind überwiegend **ergänzte Buchbedeutungen** (ChatGPT gibt oft nur 1–2 Entsprechungen, wo das Buch 3 Bedeutungen führt), Reihenfolgekorrekturen und falsche Freunde (convincere ≠ convince, sollicitāre ≠ solicit, terribilis; grandis = groß). **Übernehmen** schließt Form ein: Verben erhalten „to“ (aus „dine“ wird „to dine“). Alle übrigen Zeilen: Urteil und Text je Lemma in `englisch_v2.json` (`urteil_helfer3`, `englisch_v2`).\n")
A('Änderungen und offene Fälle:\n')
A('| lemma_id | Grundform | deutsch | ChatGPT | Urteil | englisch_v2 | Grund |\n|---|---|---|---|---|---|---|')
for n,p in E2:
    x=EL[p[0]]
    if x['urteil_helfer3']!='übernehmen' or x['englisch_v2']!=x['englisch_chatgpt'] and x['status']!='strittig' and False: pass
    if x['urteil_helfer3'] in ('ändern','unklar') or p[0]=='L-quo-eo':
        A(f"| {p[0]} | {c(p[1])} | {c(x['deutsch'])[:50]} | {c(p[2])} | {x['urteil_helfer3']} | {c(x['englisch_v2'])} | {c(x['begruendung_helfer3'])} |")
A('')
A('### 3d. Stichprobe aus den 685 nicht beanstandeten Vorschlägen\n')
st=ez['stichprobe']
A(f"**Verfahren (Fakt):** Grundgesamtheit = die 685 Lemmata mit DCC-Vorschlag ohne ChatGPT-Beanstandung, in der Reihenfolge von `adeamus_lemmata`; `random.seed(1213)`, `random.sample(liste, 100)`. Jede der 100 Zeilen habe ich gegen deutsche Hauptbedeutung, Wortart und Homonym gelesen.")
A(f"**Ergebnis (Fakt):** **{len(st['fehler'])} Fehler von 100 = {st['fehlerquote']*100:.0f} %** (Hauptbedeutung fehlt oder falscher Sinn): L-porta (DCC „gate“, Buch: **die Tür**, das Tor, der Eingang; Tür fehlt) und L-sinere (DCC „allow, let go“; „let go“ = loslassen, falscher Sinn). Zusätzlich **unscharf, aber kein Fehler:** {', '.join(st['unscharf_kein_fehler'])} (vester: kein Plural-Hinweis „your“; cursus: „advance“ nicht im Buch, „Fahrt“ fehlt; auctoritas: „clout“ umgangssprachlich; gratus: Reihenfolge). Mit Unschärfen {st['quote_inkl_unscharf']*100:.0f} %.")
A('**Einschätzung:** Bei 2 von 100 liegt das 95-%-Intervall grob zwischen 0,5 und 7 %; auf 685 hochgerechnet etwa 4–50 betroffene Einträge, Punktschätzung rund 14. Zusätzlich habe ich die 140 formal auffälligen DCC-Einträge (Klammern, Querverweise, Mehrfachbedeutungen) **alle** gelesen: in 20 davon außerhalb der Stichprobe weicht die Reihenfolge oder der Sinn vom Buch ab (z. B. templum „consecrated ground“ vor „temple“, iam „now“ vor „already“, hospes „stranger“, cōgere „drive together“, poscere „inquire into“, aureus „splendid“, princeps als Adjektiv vor Substantiv): '+', '.join(e['meta']['zahlen']['ausserhalb_stichprobe_geaendert'])+'. Diese 20 stehen in `englisch_v2.json` mit Status strittig, `ausserhalb_stichprobe_geaendert=true`. Die übrigen 545 formal unauffälligen Einträge habe ich nur über die Stichprobe geprüft: 74 der 100 Stichprobenzeilen liegen in dieser Gruppe, beide harten Fehler (porta, sinere) ebenfalls, also 2 von 74 = 2,7 % dort; die 26 Stichprobenzeilen aus der Gruppe der 140 sind zusätzlich vollständig gelesen.\n')
sam=[x['lemma_id'] for x in e['lemmata'] if x['in_stichprobe']]
A('Stichprobe (100): '+', '.join(sam)+'\n')
A('### 3e. Ergebnis je Lemma und Status\n')
A('Jedes der 1272 Lemmata hat einen Eintrag (`englisch_v2`, `quelle`, `status`); „fehlt“ kommt **0**-mal vor (828 + 444 = 1272).\n')
A('| Status | Zahl | Bedeutung |\n|---|---|---|')
bed=e['meta']['status_bedeutung']
for s in ('drei_leser_einig','zwei_leser_einig','strittig','unklar','fehlt'):
    A(f"| {s} | {ez['status'].get(s,0)} | {bed[s]} |")
A(f"\nQuelle des Endtexts: dcc {ez['quelle'].get('dcc',0)}, chatgpt {ez['quelle'].get('chatgpt',0)}, helfer3 {ez['quelle'].get('helfer3',0)}.")
A('\n**Einschätzung:** „zwei_leser_einig“ ist bei 685 nicht beanstandeten Vorschlägen schwächer, als es klingt: ChatGPT hat nur nichts beanstandet (stille Zustimmung). Echte Dreifach-Prüfung liegt nur bei den 97 Stichproben-Lemmata und den 143+444 Zeilen mit eigenem ChatGPT-Text vor. Alle Englischwerte sind Modellvorschläge; kein Muttersprachler und kein Wörterbuch-Abgleich (kein Internet).\n')
A('**Lemmata mit Status unklar:** '+', '.join(f"{x['lemma_id']} (v2: {x['englisch_v2']})" for x in e['lemmata'] if x['status']=='unklar')+'.\n')
A('**Strittig (Helfer 3 weicht von DCC/ChatGPT ab):** Liste = alle Zeilen mit `status=strittig` in `englisch_v2.json` (32 Beanstandungen, 44 neue Vorschläge, 20 außerhalb der Stichprobe, 3 in der Stichprobe).\n')
# ---------------- 4 Zahlen und strittige Listen
A('## 4. Zahlen und Entscheidungslisten\n')
A('| Größe | Fassung 1 | Fassung 2 |\n|---|---|---|')
A(f"| Wörter Stufe 1 / 2 / 3 | {wz['gesamt']['v1']['1']} / {wz['gesamt']['v1']['2']} / {wz['gesamt']['v1']['3']} | {wz['gesamt']['v2']['1']} / {wz['gesamt']['v2']['2']} / {wz['gesamt']['v2']['3']} (mit Komposita-Regel {wz['gesamt']['v2_mit_komposita']['1']} / {wz['gesamt']['v2_mit_komposita']['2']} / {wz['gesamt']['v2_mit_komposita']['3']}) |")
A(f"| Wörter strittig | — | {wz['strittig']} |")
A(f"| Grammatik Stufe 1 / 2 / 3 | {gz['gesamt']['v1']['1']} / {gz['gesamt']['v1']['2']} / {gz['gesamt']['v1']['3']} | {gz['gesamt']['v2']['1']} / {gz['gesamt']['v2']['2']} / {gz['gesamt']['v2']['3']} |")
A(f"| Grammatik strittig (Stufe / Zielstufe) | — | {gz['strittig']} / {gz['zielstufe_strittig']} |")
A(f"| Englisch Status | — | drei {ez['status'].get('drei_leser_einig')}, zwei {ez['status'].get('zwei_leser_einig')}, strittig {ez['status'].get('strittig')}, unklar {ez['status'].get('unklar')}, fehlt 0 |\n")
A('### 4a. Die 40 strittigsten Wörter\n')
A('Reihenfolge nach: (1) Abstand zwischen höchstem und niedrigstem Urteil, (2) Zahl verschiedener Urteile, (3) Stufe ändert sich gegenüber Fassung 1, (4) Zahl der Buchvorkommen (Lernwort + Wendungen), (5) frühere Bände zuerst. Das sind **Kriterien für die Reihenfolge, keine Messung**; in der Mitte der Liste sind die Plätze beliebig vertauschbar.\n')
A('| Nr | lemma_id | Grundform | deutsch | Band | Helfer | ChatGPT | Helfer 3 | Fassung 2 | Hinweis |\n|---|---|---|---|---|---|---|---|---|---|')
for i,li in enumerate(w['meta']['strittigste_40']):
    l=WL[li]; hint=''
    if l['komposita_regel'] and l['komposita_regel']['entscheidung_regel']=='S3 -> S2': hint='Komposita-Regel würde S2 setzen'
    A(f"| {i+1} | {li} | {c(l['grundform'])} | {c(l['deutsch'])[:40]} | {l['band']} | {l['stufe_helfer']} | {l['stufe_chatgpt']} | {l['stufe_helfer3']} | {l['stufe_v2']} | {hint} |")
A('\n### 4b. Die 20 strittigsten Grammatikschritte\n')
A('Reihenfolge nach: Abstand, Zahl verschiedener Urteile, Stufenwechsel, Zielstufe strittig, Textvorkommen.\n')
A('| Nr | g_id | Titel | Lehrplan | Helfer | ChatGPT | Helfer 3 | Fassung 2 | Zielstufe (Helfer / ChatGPT) |\n|---|---|---|---|---|---|---|---|---|')
for i,gi in enumerate(gz['strittigste_20']):
    s=GL[gi]
    A(f"| {i+1} | {gi} | {c(s['titel'])[:65]} | {s['lehrplan_klasse'] or '-'} | {s['stufe_helfer']} | {s['stufe_chatgpt']} | {s['stufe_helfer3']} | {s['stufe_v2']} | {c(s['zielstufe_helfer'])} / {c(s['zielstufe_chatgpt'])} |")
A('\n## 5. Grenzen\n')
A('- Kein Internet, keine Quellenprüfung: Schlicher/Field/McKeown sind ChatGPTs Angaben, DCC-Daten stehen so in der Helferdatei.')
A('- Meine Wort- und Grammatikurteile sind ein dritter Fachlesevorschlag, kein Messwert; Häufigkeitsaussagen („häufig in Kriegstexten“) sind Einschätzungen und nicht gegen die Lesetexte gezählt (`lesetexte.json` enthält keine Lemmabelege).')
A('- „Mehrfache Verwendung in verschiedenen Lektionstexten“ (Komposita-Regel) konnte nur über die Zahl der Buchvorkommen im Wortschatz (`auftreten`, `wendungen`) angenähert werden (Feld `mehrfach_im_buch`).')
A('- Alle Dateien sind Vorschläge zur Entscheidung des Projektleiters; Bestand und Fassung 1 wurden nicht geändert.')
open(P+'stufen_und_englisch_v2.md','w',encoding='utf-8').write('\n'.join(o)+'\n')
print(len(o))
