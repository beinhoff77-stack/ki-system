import json
D='/home/claude/skripte/feinarbeit3/'
VF='vorhandene Zuordnung falsch';MF='meine falsch';BV='beides vertretbar';DN='Übungsbeschreibung zu dünn';ZF='Ziel fehlt im Bestand'
E={
1:(MF,'Randkennung G2 (kons. Perfekt) lag vor; meine zusätzlichen G1-Ziele widersprechen ihr, die vorhandene Zuordnung folgt der Randkennung.'),
2:(BV,'Beide treffen G2S-1; V ergänzt mehrdeutige Endungen (G2F-2, eher gestreckt), ich Akkusativbildung und Wortstellung.'),
3:(BV,'Beide haben G2F-1 (Plural des Relativpronomens); V zusätzlich mehrdeutiges quae (G2F-2), das die Übung nur am Rand berührt.'),
4:(BV,'Beide G2S-1/G2S-2; ich nehme das Übersetzungsziel G2F-3 dazu, nichts davon falsch.'),
5:(BV,'V nennt nur Imperativ-übersetzen, ich zusätzlich Imperativbildung; Übung ist reine Erkennen-Aufgabe, V knapper aber richtig.'),
6:(MF,'Randkennung G3 verweist auf G3S (Reflexivität im AcI); ich habe nach dem Thema Possessiv/Reflexiv geraten und die Randkennung nicht ausgewertet.'),
7:(BV,'Gleiche zwei Kernziele; ich nenne zusätzlich Wortstellung (G2S-2).'),
8:(BV,'Beide G1F-2 (ire bilden); V nimmt zusätzlich die Perfektformen von ire, was die Beschreibung offen lässt.'),
9:(BV,'Beide G1F-1; V ergänzt Funktion des Ablativs über die Frage (G2S-1), das die reine Bildeübung kaum trainiert.'),
10:(BV,'Beide G1S-2; ich nehme die Sinnrichtungs-Erkennung G1S-1 dazu, V lässt sie weg.'),
11:(BV,'Beide G1F-1 und W; ich zusätzlich G1F-2 (mehrdeutiges -ēs), das bei Kasus/Numerus-Zuordnung mitgeübt wird.'),
12:(BV,'Alle sechs Perfektarten betroffen; V und ich wählen unterschiedliche Teilmengen der gleichen drei Perfektziele.'),
13:(DN,'Beschreibung („Infinitive an Formen von esse angleichen“) lässt offen, welche Ziele gemeint sind; beide teilen G1F-2 und G2F-1 von esse.'),
14:(BV,'Beide G1F-3/G2S-2; ich nehme G1S-1 (Adverbiale) dazu.'),
15:(BV,'Beide G2F-2; V nennt Vokativ (G1F-1), ich Imperativbildung und i-Konjugation, Text nicht bekannt.'),
16:(BV,'Beide G1S-1/G1S-2; ich ergänze Kongruenz G1F-2.'),
17:(BV,'Beide G1F-3; V G1S-2, ich G1F-2 und L10-G1F-1, Text nicht bekannt.'),
18:(VF,'licet gehört zum Wortschatz der L8 (woerter.json); V ordnet L06-W zu, das Wort steht dort nicht.'),
19:(BV,'Beide G1F-1; ich nehme den Wortschatz L19 dazu, V lässt ihn weg.'),
20:(DN,'Szene mit vorgegebenen Wörtern: außer W lässt sich kein bestimmtes Grammatikziel ableiten; V und ich raten unterschiedlich.'),
21:(BV,'Beide G1F-2/G1S-1; ich ergänze Genitiv wiedergeben (G1S-2).'),
22:(BV,'Beide G1S-1 plus posse-Ziel (V: G2F-1 Formen, ich: G2F-2 können); beides plausibel.'),
23:(MF,'Fachbegriffe-Zuordnung hat kein einzelnes Grammatikziel; V mit „kein Ziel“ trifft es besser, meine drei Ziele sind erfunden.'),
24:(ZF,'Sinnrichtungen von Adverbien/Konjunktionen (Zeit, Ort, Grund) sind erst in L24 Ziel; im Abschnitt L11-15 gibt es dafür kein Ziel, V bleibt zu Recht leer.'),
25:(DN,'Antonyme zu Wörtern der Lektionen 1-5, die Lektionen sind nicht erkennbar; „kein Ziel“ (V) und W-Ziele (ich) sind beide nur Näherung.'),
26:(BV,'Randkennung G2 (nē nach Fürchten) widerspricht dem Thema (final/konsekutiv, G1); V folgt der Randkennung, ich dem Thema.'),
27:(BV,'Beide G1F-1; V ergänzt PPP bilden (G1F-2), das die Übung nicht verlangt.'),
28:(BV,'Beide WHS-2; V zusätzlich WHS-1, ich frühere PC-Ziele (L32/L34), Text nicht bekannt.'),
29:(BV,'utrum/an/num sind Einleitungswörter indirekter Fragen (V: G2S), quid/quae Interrogativpronomen (ich: G1); beide Lesarten passen, V ist treffender.'),
30:(BV,'Beide G1F-1/G1F-3; ich ergänze G1S-2.'),
31:(BV,'Beide G1Sb-2; V nimmt Urheber erkennen (G1Sb-1), ich Passiv wiedergeben; beides inhaltlich nah.'),
32:(BV,'Beide L45-G1S-2; ut/ne-Sätze, Rest nur Vermutung, Beschreibung dünn.'),
33:(BV,'Beide G2F-2 (Perfekt Passiv bilden); V G2F-3, ich G1F-2 (PPP).'),
34:(DN,'„weitere Pronomina“ nicht benannt: V nimmt idem (L41), ich ille (L28); beide teilen L46-G1F-1.'),
35:(BV,'Beide G1S-2/G2S-1; ich ergänze G2S-2 aus L32.'),
36:(BV,'Beide G1S-2/G2S-2; ich zusätzlich PC aus L32.'),
37:(BV,'Beide G2F-2 (Imperativ von ferre, Komposita); V Wortschatz L49, ich ut-Satz und Übersetzen.'),
38:(BV,'Beide G1S-2/G2S-2; ich zusätzlich G3S-2.'),
39:(BV,'Beide GESCHAFFT-1 (Wiederholung L26-27); ich zusätzlich zwei Deklinationsziele.'),
40:(ZF,'Fremdwörter/Wortbildung hat im Band 2 kein eigenes Ziel; mein L30-G1F-1 (PPP) ist eine Näherung, V bleibt leer.'),
41:(VF,'Wortfeld Wissen/Erkennen besteht aus Lernwörtern (noscere L39, cernere L40, reperire L42); passende Wortschatzziele fehlen in V.'),
42:(BV,'Beide G1F-1 (Gerund -nd-); V nennt Partizipienüberblick L53, ich Gerundium übersetzen.'),
43:(BV,'Beide GF-1; V GS-1/WHS-1, ich WHF-1/WHS-2, alle aus dem Gerund/Gerundiv-Block.'),
44:(BV,'Beide G1F-1/G1F-3; ich ergänze Stammformen (G1F-2), die die Aufgabe ausdrücklich verlangt, V lässt das aus.'),
45:(MF,'Randkennung G2 (erfüllbare Wünsche) liegt vor; mein zusätzliches G1S-1 (unerfüllbar) widerspricht ihr.'),
46:(BV,'Beide L66-G2S-1/-2; ich ergänze Gerundium.'),
47:(BV,'Beide G1F-1; V nimmt zusätzlich Relativpronomen bilden (G1F-2), das die Aufgabe nicht verlangt.'),
48:(BV,'Beide G1F-3; V G2F-2, ich G1F-1.'),
49:(BV,'Beide G2F-1/G2S-2; V Wortschatz L57, ich G2S-1.'),
50:(ZF,'Gemeint ist die Wiederholung der Konjunktivformen aus Band 2 (L45); V weicht auf L54-G3S-3 aus, ich lasse es leer, im Band 3 gibt es dafür kein Ziel.'),
51:(VF,'V nimmt L68-W, aber animus gehört zu Band 1 und anima zu L61, im Wortschatz der L68 stehen beide nicht.'),
52:(BV,'Beide G1F-3; V G2F-3, ich G1F-1.'),
53:(BV,'Aufgabe nennt „Wortschatz 63“ (V: L64-W, ich: L63-W); ideal wären beide.'),
54:(DN,'„Zwei Sprüche diskutieren“, Sprüche nicht bekannt; V lässt leer, ich nehme fieri.'),
55:(VF,'continere (L57) und excedere (L55) sind Lernwörter; die passenden Wortschatzziele fehlen in V, das leer bleibt.'),
56:(ZF,'dum mit Konjunktiv hat kein Ziel; ich nehme über oderint (Perfektpräsens von odi, L65) zwei Ziele, V bleibt leer.'),
57:(DN,'Spruch nicht bekannt; V schließt Ziele aus, ich nehme zwei frühere Gerundiv-Ziele an.'),
58:(DN,'„Aufforderungen“ ohne Text; ob Imperativ oder Jussiv, ist offen.'),
59:(DN,'Freies Sachfeld Erinnerung ohne Wörterliste; nur meminisse (L65) erkennbar.'),
}
ids=[]
r=json.load(open(D+'vergleich_roh.json'))
dev=[x for x in r if x['kat']!='identisch']
assert len(dev)==59 and set(E)==set(range(1,60))
FRAG={'U-B1-L03-07','U-B1-L12-05','U-B1-L08-05','U-B1-L02-07','U-B1-L05-11','U-B2-Z26-30-12','U-B3-Z64-68-07'}
einord={}
for n,x in enumerate(dev,1):
    einord[x['id']]={'kategorie':E[n][0],'begruendung':E[n][1]}
json.dump({'einordnung':einord,'fraglich':sorted(FRAG)},open(D+'einordnung.json','w'),ensure_ascii=False,indent=1)
from collections import Counter
print(Counter(v['kategorie'] for v in einord.values()))
# nach Sicherheit
byS=Counter((x['sicherheit'],einord[x['id']]['kategorie']) for x in dev);print(sorted(byS.items()))
