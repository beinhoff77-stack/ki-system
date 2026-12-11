# Stufen und Englisch, Fassung 2 (Wörter, Grammatik, englische Kurzbedeutungen)

Stand 12.12.2026. Status: VORSCHLAG, ungeprüft. Bestand und Fassung 1 unverändert; Ergebnisdateien `wichtigkeit_woerter_v2.json`, `wichtigkeit_grammatik_v2.json`, `englisch_v2.json` in diesem Ordner. Skripte: `/home/claude/skripte/stufen_v2/` (`parse.py`, `komposita.py`, `build.py`, `bericht.py`, Urteilsdateien `urteile_*.py`).

Kennzeichnung: **Fakt** = aus Dateien oder ChatGPTs Nachrichten gezählt/zitiert; **Annahme** = nicht belegt; **Urteil** = Fachurteil (ChatGPT oder Helfer 3). „Helfer“ = die zwei Claude-Helfer der Fassung 1, „Helfer 3“ = ich als dritter Leser.

## 0. Zerlegung der Nachrichten und Kontrollsummen

**Fakt.** Alle 19 Nachrichten (1718–1736) wurden vollständig gelesen. Format je Nachricht: Kopfzeile, danach eine Zeile je Eintrag, Felder durch ` | ` getrennt (Wörter 5 Felder, Grammatik 6, Englisch-Beanstandung 6, Englisch neu 3). Per Skript (`parse.py`) wurden alle Zeilen mit der erwarteten Feldzahl zerlegt: **0 Zeilen waren nicht sauber zerlegbar, 0 Handnachträge.** Keine Kennung kommt doppelt vor.

| Nachricht | Inhalt | Zeilen zerlegt | ChatGPT-Angabe / Soll | Befund |
|---|---|---|---|---|
| 1718 | Urteil zur Wortregel, Zusatzregel Komposita | (Fließtext) | Basis 419/568/285 wird 430/565/277 | stimmt mit `wichtigkeit_woerter.json` (`zahlen.je_stufe`) überein |
| 1719 | Wörter Block 1, Abweichungen | 43 | — | — |
| 1720 | Wörter Block 2, Abweichungen | 41 | 84 Abweichungen bei 291 gelesenen | 43+41 = **84** ✓ |
| 1721 | Autorenlektüre entfällt | (Fließtext) | gemäß 1717 | ✓ |
| 1722 | Quellen Grammatikhäufigkeit | (Fließtext) | — | — |
| 1723 | Grammatik A (alle 34 S3) | 34 | — | — |
| 1724 | Grammatik B (Streitfälle) | 33 | — | — |
| 1725 | Grammatik C (übrige Abweichungen) | 30 | 97 Zeilen | 34+33+30 = **97** ✓ |
| 1726 | Englisch 1–210, Beanstandungen | 33 | — | — |
| 1727 | Englisch 211–420 | 35 | — | — |
| 1728 | Englisch 421–630 | 31 | — | — |
| 1729 | Englisch 631–828 | 44 | 143 Beanstandungen | 33+35+31+44 = **143** ✓ (Schlusszeile: „828 geprüft, 143 beanstandet“) |
| 1730–1734 | Englisch neu, je 80 | 5 x 80 = 400 | — | — |
| 1735 | Englisch neu, Rest | 44 | 444 neue Bedeutungen | 400+44 = **444** ✓ |
| 1736 | Stand | (Fließtext) | alle Zahlen | s. unten |

**Prüfungen gegen die Dateien (Fakt):**

- Wörter: Alle 84 Kennungen existieren in `wichtigkeit_woerter.json`; die von ChatGPT genannte „bisherige Stufe“ stimmt in allen 84 Zeilen mit der Helferstufe überein. Die Verteilung der ChatGPT-Abweichungen: 3→2: 57, 2→1: 14, 1→2: 8, 3→1: 5.
- **291 gelesene Lemmata**: ChatGPT nennt die Menge nicht einzeln. Rekonstruktion aus dem Auftrag 1716 (alle 126 `unsicher=true` + 60 Stufe 2 mit DCC-Rang 301–500 + 119 Stufe 3 aus Band 1 und 2): 126 + 60 + 119 = 305, abzüglich 14 Überschneidungen = **291**, genau ChatGPTs Zahl. Alle 84 Abweichungen liegen in dieser Menge. 291 − 84 = **207 unverändert** ✓.
- Grammatik: Alle 97 g_id und alle Titel stimmen mit `wichtigkeit_grammatik.json` überein, ebenso die Altstufe. Alle 34 Stufe-3-Schritte der Helferdatei sind unter den 97 (0 fehlen) ✓. Von den 97 Zeilen weichen **73** in der Stufe von der Helferdatei ab, **24** haben gleiche Stufe (darunter 2 Schritte, die beide auf Stufe 3 lassen). Die übrigen 108 der 205 Schritte hat ChatGPT nicht aufgeführt („nur Abweichungen“, Kopf 1725): **Annahme**, dass dort keine Abweichung besteht.
- Englisch: Alle 143 Beanstandungen betreffen Lemmata mit Vorschlag; der zitierte Vorschlag („DCC“-Feld) stimmt in allen 143 Zeilen wörtlich mit `wortschatz_abgleich_kernlisten.json` überein. Die 444 neuen Kennungen sind **genau** die 444 Lemmata ohne Vorschlag (Mengengleichheit geprüft); 828 + 444 = 1272 ✓; 828 − 143 = **685** ohne Einwand ✓.
- Zitierte deutsche Bedeutung in den 143 Beanstandungszeilen: in 135 Zeilen identisch mit `bedeutungen_gesamt` aus `lemmata.json`, in **8 Zeilen** nur im Trennzeichen verschieden (ChatGPT setzt ` / ` oder Leerzeichen, wo die Datei `;` oder einen Zeilenumbruch hat: L-num, L-afficere, L-cognoscere, L-quam, L-regio, L-continere, L-aliquis, L-mirari). Kein inhaltlicher Unterschied.
- 60 Vorschläge mit unsicherer Zuordnung: 33 davon stehen unter den 143 Beanstandungen (ChatGPT: „einschließlich aller 60 unsicheren geprüft“).
- Punkt 3 (Autorenliste) entfällt laut 1717; 1721 dokumentiert das. Keine Differenz.
- ChatGPT zählt „143 beanstandet (einschließlich Teiltreffern und irreführender Zusätze, keine reine Fehlerzahl)“. **Einschätzung:** Die 143 sind kein Maß für Fehlerquote; bei meiner Gegenlesung hielt ich 109 ihrer Ersatzwerte unverändert (nur Form), 32 änderte ich inhaltlich, 2 sind unklar.
- ChatGPT schreibt, es habe „alle 18 Nachrichten 1718–1735 zurückgelesen“; vorliegen 19 Dateien (1718–1736), 1736 ist der Stand. Keine inhaltliche Differenz.

**Differenzen:** keine Zahl weicht ab. Offene Punkte nur: (1) die 291 sind rekonstruiert, nicht von ChatGPT aufgelistet; (2) die 108 nicht aufgeführten Grammatikschritte sind als „keine Abweichung“ gelesen.

## 1. Wörter, Fassung 2

### 1a. ChatGPTs Urteil zur Regel (Nachricht 1718, in meinen Worten)

**Bestätigt:** Die Drei-Stufen-Regel (Rang in der Häufigkeitsliste, Schullisten, Sonderregeln für Satzbau-, Muster- und Dichterwörter) ist als **erste Sortierung tragfähig**; die Grenzen 300/500/1000 sollen bleiben, aber nicht als natürliche Grenzen ausgegeben werden. Die Zahlen 430/565/277 stimmen mit den Dateien überein.
**Kritisiert / zu ändern:** (1) Die 17 „Zweifel unter 60 Stichproben“ sind Selbstzweifel des Helfers, keine gemessene Fehlerquote. (2) DCC und RLP sind nicht unabhängig (zählen zusammen als eine Quelle); die statistische Unabhängigkeit der Schullisten ist nicht belegt. (3) Vor jeder Einstufung Wortart und Buchsinn prüfen; bei Alias und Homonym keinen fremden Einzelrang vererben; RLP-Rang nur bei gesicherter Identität als Ersatz, markiert. (4) Stufe 1 auch ohne hohen Rang, wenn ein Wort regelmäßig Satzgrenzen, Rollen, Negation oder Zeitverhältnis entscheidet; eine Liste allein macht eine seltene Präposition nicht zum Kern; Partikeln nach Funktion. (5) Musterwörter als Bildungsmodell mindestens S2, die Wortbedeutung getrennt bewerten; Dichterabschlag nur bei wirklich poetischem Buchsinn; Zahlen als System lernen; domī/domum und feste Wendungen einzeln nach Funktion einstufen, weil der häufigste Bestandteil kein Beleg für die ganze Wendung ist. (6) Eine auf S1-Grundverben beschränkte Kompositaregel scheitert, weil z. B. dūcere S1, pellere aber S2 ist (expellere).
**Zusatzregel für zusammengesetzte Verben (ChatGPT, ausdrücklich „Fachvorschlag“, keine gemessene Häufigkeit):** Nur Stufe-3-Verben prüfen. Auf **S2 anheben**, wenn alle vier Bedingungen gelten: (1) Grundverb S1 oder S2 und bis Ende Band 3 gelernt; (2) Präfix mit genau dieser Bedeutung bekannt (einschließlich Lautvarianten); (3) Stammwechsel erklärbar; (4) mindestens eine zentrale Buchbedeutung ist aus beiden Teilen ohne zusätzliche Bedeutungsverschiebung erschließbar. Sonst S3 und Einzelfallprüfung bei wichtiger Konstruktion oder mehrfacher Verwendung in verschiedenen Lektionstexten. **Nie allein dadurch S1.** Beispiele: redūcere = zurück + führen, expellere = hinaus + treiben, beide S2; „verbannen“ als zusätzliche Bedeutung sichern. Transparenz getrennt von Wichtigkeit markieren.

### 1b. Zusatzregel auf alle Lemmata angewendet

**Vorgehen (Fakt/Annahme getrennt).** Fakt: Geprüft wurden alle 120 Stufe-3-Verben (Wortart verb). `komposita.py` zerlegt automatisch Präfix + Grundverb (Präfixtabelle mit Lautvarianten, Ablaut-Rückführung) und prüft Bedingung 1 gegen die Daten (Grundverb als Lemma vorhanden, Stufe 1/2, Band ≤ 3). Bedingungen 2–4 sind **mein Handurteil** je Kandidat (Tabelle unten). Als Kompositum erkannt: **71** der 120 Stufe-3-Verben. Es ändert sich nur, wenn alle vier Bedingungen eindeutig „ja“ sind; jedes „zweifel“ lässt das Wort auf S3 und markiert es als Zweifelsfall.
**Ergebnis:** **33 Wörter wechseln von S3 auf S2**, 29 bleiben als Zweifelsfall auf S3, 9 bleiben klar auf S3. Auffälligkeit: Die Grundverben von eicere/subicere/obicere/conicere fehlen im Buch, denn das Lernwort `iacēre` heißt „liegen“, die Komposita gehören zu `iacere` „werfen“ (kein Lemma): Bedingung 1 nicht erfüllt. Ebenso fehlen specere, struere, stinguere, prehendere, plēre als Lemma (comprehendere, reprehendere, prōspicere, dēspicere, perspicere, circumspicere, exstruere, exstinguere, complēre bleiben S3, Einzelfallprüfung).

**Wechsel S3 → S2 durch die Regel (von Fassung 1 aus):**

| lemma_id | Grundform | deutsch | Grundverb (Stufe) | Präfix | 1 | 2 | 3 | 4 | Fassung 2 ohne Regel | mit Regel |
|---|---|---|---|---|---|---|---|---|---|---|
| L-decedere | dēcēdere | (weg-)gehen; sterben | cēdere (1) | de- | ja | ja | ja | ja | 2 | 2 |
| L-deponere | dēpōnere | ablegen, niederlegen | pōnere (1) | de- | ja | ja | ja | ja | 2 | 2 |
| L-demittere | dēmittere | hinabschicken, sinken lassen | mittere (1) | de- | ja | ja | ja | ja | 3 | 2 |
| L-inire | inīre | hineingehen, betreten; beginnen | īre (1) | ?- | ja | ja | ja | ja | 3 | 2 |
| L-praeterire | praeterīre | vorbeigehen; vergehen; übergehen | īre (1) | ?- | ja | ja | ja | ja | 3 | 2 |
| L-restituere | restituere | wiederherstellen | statuere (2) | re- | ja | ja | ja | ja | 2 | 2 |
| L-impellere | impellere | in Bewegung setzen; antreiben, veranlassen | pellere (2) | im- | ja | ja | ja | ja | 2 | 2 |
| L-expellere | expellere | vertreiben, verjagen, verbannen | pellere (2) | ex- | ja | ja | ja | ja | 2 | 2 |
| L-repellere | repellere | zurückstoßen, abwehren, zurückweisen | pellere (2) | re- | ja | ja | ja | ja | 2 | 2 |
| L-abducere | abdūcere | wegführen, wegbringen, entführen | dūcere (1) | ab- | ja | ja | ja | ja | 3 | 2 |
| L-remanere | remanēre | zurückbleiben | manēre (1) | re- | ja | ja | ja | ja | 3 | 2 |
| L-praemittere | praemittere | vorausschicken | mittere (1) | prae- | ja | ja | ja | ja | 3 | 2 |
| L-reducere | redūcere | zurückführen | dūcere (1) | re- | ja | ja | ja | ja | 2 | 2 |
| L-appetere | appetere | begehren, anstreben, streben nach | petere (1) | ap- | ja | ja | ja | ja | 3 | 2 |
| L-incedere | incēdere | einherschreiten; eintreten | cēdere (1) | in- | ja | ja | ja | ja | 3 | 2 |
| L-circumdare | circumdare | umgeben, umzingeln, umschließen | dare (1) | circum- | ja | ja | ja | ja | 3 | 2 |
| L-dedere | dēdere | ausliefern, übergeben | dare (1) | de- | ja | ja | ja | ja | 3 | 2 |
| L-avertere | āvertere | abwenden, fernhalten | vertere (1) | a- | ja | ja | ja | ja | 3 | 2 |
| L-inducere | indūcere | hineinführen; veranlassen | dūcere (1) | in- | ja | ja | ja | ja | 3 | 2 |
| L-convocare | convocāre | herbeirufen, zusammenrufen, versammeln | vocāre (1) | con- | ja | ja | ja | ja | 3 | 2 |
| L-obire | obīre | entgegengehen; sterben | īre (1) | ?- | ja | ja | ja | ja | 3 | 2 |
| L-adiungere | adiungere | anbinden, anfügen, anschließen | iungere (2) | ad- | ja | ja | ja | ja | 3 | 2 |
| L-efferre | efferre | hinaustragen, hinausbringen; beerdigen | ferre (1) | ef- | ja | ja | ja | ja | 3 | 2 |
| L-excedere | excēdere | herausgehen, hinausgehen | cēdere (1) | ex- | ja | ja | ja | ja | 3 | 2 |
| L-attingere | attingere | berühren; grenzen an; gelangen an/nach | tangere (2) | at- | ja | ja | ja | ja | 3 | 2 |
| L-deterrere | dēterrēre | abschrecken; abbringen | terrēre (2) | de- | ja | ja | ja | ja | 3 | 2 |
| L-praeferre | praeferre | vorantragen; vorziehen; zur Schau stellen | ferre (1) | prae- | ja | ja | ja | ja | 3 | 2 |
| L-disponere | dispōnere | verteilen, ordnen | pōnere (1) | dis- | ja | ja | ja | ja | 3 | 2 |
| L-insequi | īnsequī | unmittelbar folgen, verfolgen; (mit Worten) angrei | sequī (1) | in- | ja | ja | ja | ja | 3 | 2 |
| L-inscribere | īnscrībere | auf/in etwas schreiben; betiteln | scrībere (2) | in- | ja | ja | ja | ja | 3 | 2 |
| L-alloqui | alloquī | ansprechen | loquī (1) | al- | ja | ja | ja | ja | 3 | 2 |
| L-producere | prōdūcere | hervorbringen, vorführen, ausdehnen | dūcere (1) | pro- | ja | ja | ja | ja | 3 | 2 |
| L-consentire | cōnsentīre | übereinstimmen, einverstanden sein | sentīre (1) | con- | ja | ja | ja | ja | 3 | 2 |

Von diesen 33 hebt bei 7 bereits die Mehrheit der drei Urteile auf S2 an (L-decedere, L-deponere, L-restituere, L-impellere, L-expellere, L-repellere, L-reducere); durch die Regel kommen also **26** zusätzliche Wechsel hinzu (stufe_v2 → stufe_v2_mit_komposita).

**Zweifelsfälle und Verneinungen (bleiben S3):**

| lemma_id | Grundform | Grundverb | 1 | 2 | 3 | 4 | Zweifel | Grund |
|---|---|---|---|---|---|---|---|---|
| L-comprehendere | comprehendere | - | nein | - | - | - | ja | Grundverb (specere/struere/stinguere/prehendere/plere) ist kein Lemma: Bedingung 1 nicht erfuellt; Einzelfallpruefung moeglich |
| L-convincere | convincere | vincere | ja | zweifel | ja | nein | nein | con- hier verstaerkend; ueberfuehren nicht aus besiegen+zusammen erschliessbar |
| L-recreare | recreāre | creāre | ja | ja | ja | zweifel | ja | re+creare = wieder erschaffen; Buchsinn erholen verschoben |
| L-abdere | abdere | dare | ja | zweifel | zweifel | nein | nein | abdere gehoert nicht erschliessbar zu dare (verstecken); Ablaut e/a nur formal |
| L-reprehendere | reprehendere | - | nein | - | - | - | ja | Grundverb (specere/struere/stinguere/prehendere/plere) ist kein Lemma: Bedingung 1 nicht erfuellt; Einzelfallpruefung moeglich |
| L-instare | īnstāre | stāre | ja | zweifel | ja | nein | nein | in+stare = darauf stehen; bevorstehen/bedraengen verschoben |
| L-constat | cōnstat | stāre | ja | zweifel | zweifel | nein | nein | con+stare: es steht fest (unpersoenliche Wendung) nicht erschliessbar |
| L-ignoscere | īgnōscere | nōscere | ja | nein | zweifel | nein | nein | in- verneinend + noscere ergibt nicht verzeihen |
| L-exstinguere | exstinguere | - | nein | - | - | - | ja | Grundverb (specere/struere/stinguere/prehendere/plere) ist kein Lemma: Bedingung 1 nicht erfuellt; Einzelfallpruefung moeglich |
| L-perterrere | perterrēre | terrēre | ja | zweifel | ja | zweifel | ja | per- hier verstaerkend (heftig), nicht durch/hindurch |
| L-perturbare | perturbāre | turbāre | ja | zweifel | ja | zweifel | ja | per- hier verstaerkend |
| L-complere | complēre | - | nein | - | - | - | ja | Grundverb (specere/struere/stinguere/prehendere/plere) ist kein Lemma: Bedingung 1 nicht erfuellt; Einzelfallpruefung moeglich |
| L-commovere | commovēre | movēre | ja | zweifel | ja | zweifel | ja | con- verstaerkend; Hauptbedeutung bewegen = Grundverb, Zusatzbedeutung beunruhigen |
| L-conicere | conicere | - | nein | zweifel | - | zweifel | ja | Grundverb iacere (werfen) nicht gelernt: Lernwort iacere = liegen (iacere); Fehlfreund |
| L-prospicere | prōspicere | - | nein | - | - | - | ja | Grundverb (specere/struere/stinguere/prehendere/plere) ist kein Lemma: Bedingung 1 nicht erfuellt; Einzelfallpruefung moeglich |
| L-subicere | subicere | - | nein | ja | - | ja | ja | Grundverb iacere (werfen) nicht gelernt: nur iacere = liegen -> Bedingung 1 nicht erfuellt |
| L-restare | restāre | stāre | ja | ja | ja | zweifel | ja | re- zurueck + stehen = zurueckbleiben ~ uebrig bleiben; widerstehen verschoben |
| L-despicere | dēspicere | - | nein | - | - | - | ja | Grundverb (specere/struere/stinguere/prehendere/plere) ist kein Lemma: Bedingung 1 nicht erfuellt; Einzelfallpruefung moeglich |
| L-perspicere | perspicere | - | nein | - | - | - | ja | Grundverb (specere/struere/stinguere/prehendere/plere) ist kein Lemma: Bedingung 1 nicht erfuellt; Einzelfallpruefung moeglich |
| L-obicere | obicere | - | nein | ja | - | zweifel | ja | Grundverb iacere (werfen) nicht gelernt |
| L-perferre | perferre | ferre | ja | ja | ja | zweifel | ja | per- durch + tragen = hindurch/ans Ziel tragen; ertragen verschoben |
| L-conscribere | cōnscrībere | scrībere | ja | zweifel | ja | zweifel | ja | con- zusammen; verfassen/anwerben verschoben |
| L-coercere | coërcēre | arcēre | nein | ja | zweifel | zweifel | nein | Grundverb arcere ist selbst Stufe 3 |
| L-disputare | disputāre | putāre | ja | zweifel | ja | nein | nein | dis+putare: diskutieren nicht aus auseinander+meinen erschliessbar |
| L-eicere | ēicere | - | nein | ja | - | ja | ja | Grundverb iacere (werfen) nicht gelernt (nur iacere = liegen): Bedingung 1 nicht erfuellt |
| L-convalescere | convalēscere | valēre | ja | zweifel | ja | zweifel | ja | con- verstaerkend + valere + -scere (Inchoativ); gesund werden nahe |
| L-intueri | intuērī | tuērī | nein | ja | ja | ja | ja | in- + tueri; aber Grundverb tueri ist selbst Stufe 3 |
| L-porrigere | porrigere | regere | ja | zweifel | zweifel | zweifel | ja | por- (= pro) im Buch nicht als Praefix gelernt; ausstrecken ~ vorwaerts richten |
| L-expugnare | expūgnāre | pūgnāre | ja | zweifel | ja | zweifel | ja | ex- hier vollstaendig; erobern verschoben |
| L-conquirere | conquīrere | quaerere | ja | zweifel | ja | zweifel | ja | con- zusammen/verstaerkend; Buchsinn suchen = Grundverb |
| L-succurrere | succurrere | currere | ja | zweifel | ja | nein | nein | sub+currere = darunter laufen; zu Hilfe eilen verschoben |
| L-exstruere | exstruere | - | nein | - | - | - | ja | Grundverb (specere/struere/stinguere/prehendere/plere) ist kein Lemma: Bedingung 1 nicht erfuellt; Einzelfallpruefung moeglich |
| L-evertere | ēvertere | vertere | ja | ja | ja | zweifel | ja | e- heraus + wenden; umstuerzen/zerstoeren verschoben |
| L-erigere | ērigere | regere | ja | ja | zweifel | nein | nein | e+regere: aufrichten nicht aus lenken/leiten erschliessbar |
| L-requirere | requīrere | quaerere | ja | ja | ja | zweifel | ja | re- zurueck/wieder + suchen/fragen = nachfragen; Buchsinn nahe am Grundverb |
| L-obtinere | obtinēre | tenēre | ja | zweifel | ja | zweifel | ja | ob- ohne erkennbaren Beitrag; innehaben ~ festhalten |
| L-admirari | admīrārī | mīrārī | ja | zweifel | ja | zweifel | ja | ad- ohne erkennbaren Beitrag; Buchsinn identisch mit mirari |
| L-circumspicere | circumspicere | - | nein | - | - | - | ja | Grundverb (specere/struere/stinguere/prehendere/plere) ist kein Lemma: Bedingung 1 nicht erfuellt; Einzelfallpruefung moeglich |

**Einschätzung.** Die Regel erfasst Transparenz, nicht Wichtigkeit: Sie hebt seltene, aber durchsichtige Komposita (z. B. praemittere, abdūcere) an, die ich als drittes Urteil bewusst auf S3 ließ (siehe 1c). Der Projektleiter sollte entscheiden, ob stufe_v2 oder stufe_v2_mit_komposita gelten soll; ich habe beide gerechnet. ChatGPTs eigene Beispiele redūcere und expellere liegen bei allen drei Lesern bzw. durch Mehrheit schon auf S2.

### 1c. Die 84 Abweichungen mit drittem Urteil

Maßstab (Helfer 3): Wie wichtig ist das Wort, um lateinische Lehrbuchtexte bis Ende Klasse 8 zu lesen und als Grundlage für späteres Latein? Alle Begründungen sind **Fachurteil**; Häufigkeitsaussagen sind Einschätzungen, keine Zählungen.

| lemma_id | Grundform | deutsch | Helfer | ChatGPT | ChatGPTs Grund | Helfer 3 | Begründung Helfer 3 | Fassung 2 |
|---|---|---|---|---|---|---|---|---|
| L-serva | serva | die Dienerin, die Sklavin | 3 | 2 | Das feminine Gegenstück zu servus gehört zum Grundbestand der Haushaltsgeschichten. | 3 | Femininum von servus, ueber servus erschliessbar und in keiner Liste; fuer das Lesen kaum eigener Lernaufwand. | 3 |
| L-domina | domina | die Herrin; die Hausherrin | 1 | 2 | Den gemeinsamen Rang mit dominus würde ich für die Hausherrin nicht als eigenen Kernbeleg werten. | 2 | Musterwort der a-Deklination und haeufig in Hausszenen, aber der hohe Rang gehoert zu dominus; als eigener Beleg schwaecher. | 2 |
| L-cenare | cēnāre | essen, speisen | 3 | 2 | Das Verb erschließt mit cēna eine grundlegende Alltagshandlung. | 3 | Von cena abgeleitetes Sachverb des Alltags, in keiner Liste, im Text aus cena erschliessbar. | 3 |
| L-num | num | etwa?; ob | 2 | 1 | Die Partikel entscheidet über Frageerwartung und indirekte Frage. | 2 | Wichtig fuer Frageerwartung und indirekte Frage, aber nur Rang 924 und selten; Fragezeichen und Kontext tragen viel. | 2 |
| L-quaeso | quaesō/quaesumus | (ich) bitte / wir bitten | 3 | 2 | Die feste Bitte sollte in Dialogen auch eingeschoben erkannt werden. | 3 | Feste Hoeflichkeitsformel im Dialog, aus dem Kontext sofort verstaendlich, in keiner Liste. | 3 |
| L-dea | dea | die Göttin | 1 | 2 | Den geteilten Rang mit deus würde ich für die spezielle feminine Bezeichnung nicht übernehmen. | 2 | Rang gehoert zu deus; dea ist Musterwort (Dat./Abl. Pl. -abus) und im Mythos haeufig, aber kein eigener Kernbeleg. | 2 |
| L-vendere | vendere | verkaufen | 3 | 2 | Das Gegenstück zu kaufen trägt den Handlungssinn in Handelsszenen. | 3 | Gegenstueck zu emere; in Handelsszenen noetig, aber selten und in keiner Liste. | 3 |
| L-ludus | lūdus | das Spiel; die Schule; Pl. die (Zirkus-)Spiel | 3 | 2 | Schule und Spiele lassen sich ohne Kenntnis der Mehrdeutigkeit leicht verwechseln. | 2 | Mehrdeutig (Spiel/Schule) und in mehreren Lektionen thematisch; Verwechslung kostet Verstaendnis, daher wichtig. | 2 |
| L-filius | fīlius | der Sohn | 2 | 1 | Verwandtschaftsbezüge sind für die Zuordnung handelnder Personen grundlegend. | 1 | In allen vier Listen, RLP-Rang 237; Verwandtschaftsbezug entscheidet oft ueber Personenzuordnung. | 1 |
| L-orator | ōrātor | der Redner | 3 | 2 | Die Rollenbezeichnung verbindet öffentliche Rede und römisches Leben. | 3 | Berufsbezeichnung aus dem Sachfeld Rede/Politik, ueber orare/oratio erschliessbar und in keiner Liste. | 3 |
| L-explicare | explicāre | erklären | 3 | 2 | Erklären ist auch als Arbeitsanweisung nutzbar. | 3 | Seltenes Kompositum von plicare (nicht gelernt), im Lesetext kaum noetig, nur als Arbeitsanweisung relevant. | 3 |
| L-nuper | nūper | neulich | 3 | 2 | Das Adverb verankert die Erzählung in der jüngsten Vergangenheit. | 3 | Seltenes Zeitadverb, in keiner Liste, im Kontext leicht ersetzbar durch Zeitangaben. | 3 |
| L-comprehendere | comprehendere | ergreifen, festnehmen; erfassen | 3 | 2 | Die konkrete Festnahme und das geistige Erfassen erfordern Kontextwahl. | 2 | Haeufiges Verb der Festnahme/des Begreifens in Erzaehl- und Kriegstexten; Grundverb prehendere fehlt, also nicht ableitbar. | 2 |
| L-raro | rārō | selten | 3 | 2 | Das Häufigkeitsadverb modifiziert die Geltung einer ganzen Aussage. | 3 | Seltenes Adverb zu rarus, leicht ableitbar, in keiner Liste. | 3 |
| L-domum | domum | heim, nach Hause | 3 | 1 | Der präpositionslose Richtungsakkusativ ist zusammen mit domī zu sichern. | 2 | Richtungsakkusativ ohne Praeposition ist lehrplannah und in Erzaehltexten haeufig, aber auf wenige Woerter beschraenkt; Kern bleibt domus. | 2 |
| L-decedere | dēcēdere | (weg-)gehen; sterben | 3 | 2 | Der übertragene Sinn sterben lässt sich aus der Bewegung allein kaum erschließen. | 2 | Haeufiges Verb mit uebertragenem Sinn (sterben, weichen); Grundbedeutung ueber cedere erschliessbar, Zusatzbedeutung muss gelernt werden. | 2 |
| L-domi | domī | daheim, zu Hause | 3 | 1 | Der Lokativ ist für die Unterscheidung von Ort und Richtung zentral. | 2 | Lokativ fuer Ort ohne Praeposition, in Erzaehlungen haeufig, aber feste Einzelform; wichtig, nicht Kern. | 2 |
| L-deponere | dēpōnere | ablegen, niederlegen | 3 | 2 | dē und pōnere erschließen die Grundbedeutung niederlegen. | 2 | Haeufiges Verb (arma deponere, consilium deponere) mit ponere als gelerntem Grundverb; wichtig fuer Handlungstexte. | 2 |
| L-copia | cōpia | die Menge, der Vorrat; Pl. auch: die Truppen | 2 | 1 | Der Bedeutungswechsel zu Truppen im Plural verändert den Handlungsträger. | 1 | RLP-Rang 224 und in drei Listen; Plural copiae = Truppen ist in Kriegstexten der letzten Baende dauernd gebraucht. | 1 |
| L-instare | īnstāre | bevorstehen, drohen, bedrängen | 3 | 2 | Das Verb verbindet zeitliches Bevorstehen mit persönlichem Bedrängen. | 3 | Seltenes Verb, Bedeutungen bevorstehen/bedraengen nur in wenigen Texten. | 3 |
| L-constat | cōnstat | es steht fest, es ist bekannt | 3 | 1 | Die unpersönliche Formel eröffnet eine für das Satzverständnis zentrale AcI-Aussage. | 2 | Leitet als unpersoenliche Formel einen AcI ein und ist wichtig, aber viele andere AcI-Einleiter tragen dieselbe Struktur. | 2 |
| L-demittere | dēmittere | hinabschicken, sinken lassen | 3 | 2 | Die Richtung hinab ist mit mittere erschließbar. | 3 | Transparentes Kompositum (de + mittere), in Lehrbuchtexten selten. | 3 |
| L-necesse-est | necesse est | es ist nötig | 2 | 1 | Die Notwendigkeitsformel steuert die Auslegung der zugehörigen Infinitivgruppe. | 1 | In drei Listen; steuert die folgende Infinitiv-/AcI-Konstruktion und kehrt in Gerundiv- und Konjunktivkapiteln wieder. | 1 |
| L-inire | inīre | hineingehen, betreten; beginnen | 3 | 2 | Das Kompositum von īre verbindet Eintritt und Beginn. | 3 | Transparentes ire-Kompositum, nur in Wendungen wie consilium inire haeufiger. | 3 |
| L-praeterire | praeterīre | vorbeigehen; vergehen; übergehen | 3 | 2 | Die räumliche Ableitung hilft auch beim zeitlichen Vergehen. | 3 | Transparentes ire-Kompositum, Bedeutung aus praeter + ire erschliessbar, selten. | 3 |
| L-restituere | restituere | wiederherstellen | 3 | 2 | Der Wiederherstellungssinn ist auf Zustände und Ordnungen übertragbar. | 2 | Wiederherstellen ist in Staats- und Kriegstexten haeufig; Stammformen muessen gelernt werden, Ablautverb. | 2 |
| L-filia | fīlia | die Tochter | 2 | 1 | Die Tochter sollte wie fīlius als grundlegende Verwandtschaftsbezeichnung verfügbar sein. | 2 | Wichtig im Familienkontext, aber seltener als filius und ueber den Alias-Rang nur mitgezogen. | 2 |
| L-ignoscere | īgnōscere | verzeihen | 3 | 2 | Der lateinische Dativ des Betroffenen verdient eigenes Training. | 3 | Dativrektion wird an haeufigeren Verben (parcere, credere, persuadere) geuebt; ignoscere selbst ist selten. | 3 |
| L-transire | trānsīre | hinübergehen, überqueren, überschreiten | 2 | 1 | Das Überschreiten ist ein grundlegendes Muster für īre mit direktem Objekt. | 2 | Rang 431 und in zwei Listen, aber nicht in beiden Schullisten; als ire-Kompositum ableitbar, daher wichtig, nicht Kern. | 2 |
| L-perterrere | perterrēre | (jemanden) heftig erschrecken; einschüchtern | 3 | 2 | Die verstärkende Vorsilbe erschließt den Sinn über terrēre. | 3 | Seltene Verstaerkungsform von terrere, im Text aus terrere erschliessbar. | 3 |
| L-maxime | maximē | am meisten; ganz besonders | 3 | 1 | Das unregelmäßige Steigerungsadverb entscheidet über Höchstmaß und Hervorhebung. | 2 | Haeufiges Superlativadverb (quam maxime, maxime omnium); wichtig, aber aus magnus/Steigerung ableitbar. | 2 |
| L-spoliare | spoliāre | (einer Sache) berauben, (aus)rauben | 3 | 2 | Die Trennung von beraubter Person und entzogener Sache übt den Ablativ der Trennung. | 3 | Seltenes Verb mit Trennungsablativ, in wenigen Texten. | 3 |
| L-temperare | temperāre | (m. Dat.) mäßigen; schonen; (m. Akk.) mischen | 3 | 2 | Die wechselnde Rektion bestimmt die Übersetzung. | 3 | Seltenes Verb mit wechselnder Rektion, fuer die Lektuere der Lehrbuchtexte kaum noetig. | 3 |
| L-impellere | impellere | in Bewegung setzen; antreiben, veranlassen | 3 | 2 | Der Übergang vom Antreiben zum Veranlassen ist für Motivangaben wichtig. | 2 | Typisch fuer Motivangaben (his rebus impulsus) in Kriegs- und Geschichtstexten; ableitbar, aber haeufig. | 2 |
| L-patres | patrēs | die Senatoren | 3 | 2 | Im politischen Kontext wäre die bloße Übersetzung Väter irreführend. | 3 | Politische Sonderbedeutung (Senatoren) in Sachtexten; im Normalfall genuegt pater, Wendung patres conscripti separat. | 3 |
| L-expellere | expellere | vertreiben, verjagen, verbannen | 3 | 2 | Aus ex und pellere ist das Hinaustreiben erschließbar. | 2 | Haeufiges Verb (vertreiben, verbannen) in Geschichtstexten; Bedeutung ableitbar, Zusatzsinn verbannen sichern. | 2 |
| L-commovere | commovēre | bewegen; beunruhigen; veranlassen | 3 | 2 | Die übertragene Bedeutung veranlassen ergänzt das konkrete Bewegen. | 2 | Participium commotus ist in Erzaehl- und Geschichtstexten sehr haeufig (bewegt, erregt); Bedeutungsverschiebung bedenken. | 2 |
| L-comperire | comperīre | erfahren, in Erfahrung bringen | 3 | 2 | Als Verb des Erfahrens kann es eine indirekte Aussage einleiten. | 3 | Verb des Erfahrens mit AcI, aber viele haeufigere Einleiter (audire, scire, cognoscere) tragen dieselbe Konstruktion. | 3 |
| L-repellere | repellere | zurückstoßen, abwehren, zurückweisen | 3 | 2 | re und pellere erschließen das Zurückstoßen. | 2 | Haeufig in Kampfschilderungen, ableitbar aus re + pellere; wichtig fuer Handlungstexte. | 2 |
| L-abducere | abdūcere | wegführen, wegbringen, entführen | 3 | 2 | ab und dūcere ergeben die gelernte Richtungsbedeutung wegführen. | 3 | Transparentes Kompositum von ducere, im Lesetext selten. | 3 |
| L-primum | prīmum | zuerst, zum ersten Mal, erstmals | 2 | 1 | Die Form gliedert Handlungsfolgen und ist vom Adjektiv zu unterscheiden. | 2 | Gliederungsadverb (primum, deinde) wichtig, aber Rang 252 gehoert vor allem zum Adjektiv primus; nur eine Schulliste. | 2 |
| L-dexter | dext(e)r | rechts | 1 | 2 | Die Richtungsangabe ist als Gegenstück zu links wichtig, aber kein allgemeines Satzsignal. | 2 | Richtungswort ohne Satzsignalfunktion; haeufig im Woerterbuch, im Lehrbuchtext aber selten. | 2 |
| L-adeo | adeō | so sehr | 2 | 1 | adeō kündigt im Zusammenhang mit ut einen Folgesatz an. | 2 | Kuendigt Folgesaetze an, aber tam/ita/sic tragen dieselbe Funktion haeufiger; Rang 555, daher wichtig statt Kern. | 2 |
| L-primo | prīmō | zuerst | 3 | 2 | Das Adverb markiert den Anfang einer Entwicklung im Gegensatz zum späteren Zustand. | 2 | Gliederungsadverb (primo ... deinde) kehrt in vielen Erzaehlungen wieder; Gegenstueck zu primum. | 2 |
| L-noscere | nōscere | kennenlernen; erkennen; Perf. kennen | 2 | 1 | Der Wechsel von kennenlernen zu kennen im Perfekt ist für das Zeitverständnis zentral. | 2 | Perfektbedeutung kennen ist wichtig, wird aber an cognoscere (Kern) mitgelernt; Simplex ist seltener als Komposita. | 2 |
| L-remanere | remanēre | zurückbleiben | 3 | 2 | Das Zurückbleiben ist über manēre und re erschließbar. | 3 | Transparentes Kompositum von manere, im Lesetext selten. | 3 |
| L-supremus | suprēmus | der oberste; der letzte, der äußerste | 3 | 2 | Der unregelmäßige Superlativ hat auch zeitlichen Sinn. | 3 | Selten neben summus; uebertragener Sinn (letzter) nur in wenigen Texten. | 3 |
| L-privare | prīvāre | (einer Sache) berauben | 3 | 2 | Der Ablativ der entzogenen Sache gehört zum Verständnis des Verbs. | 3 | Seltenes Verb mit Ablativ der Trennung, ueber den Ablativ erschliessbar. | 3 |
| L-proinde | proinde | deshalb | 3 | 2 | Das Schlusswort verknüpft Begründung und Folgerung. | 3 | Seltenes Schlusswort, durch ergo/itaque/igitur ersetzbar. | 3 |
| L-conicere | conicere | werfen; vermuten | 3 | 2 | Der Übergang von werfen zu vermuten erfordert bewusste Kontextwahl. | 3 | Zwei auseinanderliegende Bedeutungen, in den Lehrbuchtexten selten; Grundverb iacere (werfen) fehlt im Buch. | 3 |
| L-praemittere | praemittere | vorausschicken | 3 | 2 | prae und mittere erschließen die Richtung voraus. | 3 | Transparentes Kompositum von mittere, im Lesetext selten. | 3 |
| L-reducere | redūcere | zurückführen | 3 | 2 | re und dūcere ergeben zurückführen. | 2 | Haeufiges Verb in Kriegs- und Reisetexten (exercitum reducere); ableitbar, aber oft gebraucht. | 2 |
| L-sponte-mea | sponte meā | von selbst, freiwillig, auf eigenen Entschlus | 3 | 2 | Die feste Wendung kennzeichnet die Freiwilligkeit einer Handlung. | 3 | Feste seltene Wendung, im Kontext ableitbar. | 3 |
| L-namque | namque | denn, nämlich | 1 | 2 | Die Erweiterung von nam ist gut erkennbar und hat keinen gesicherten eigenen Spitzenrang. | 2 | Variante von nam, erschliessbar; eigener Rang nicht gesichert, bleibt aber Konjunktion mit Signalfunktion. | 2 |
| L-prospicere | prōspicere | (m. Dat.) sorgen für; (m. Akk.) vor sich erbl | 3 | 2 | Dativ und Akkusativ trennen Fürsorge und Sehen. | 3 | Seltenes Kompositum mit zwei Rektionen; Grundverb specere fehlt im Buch. | 3 |
| L-demum | dēmum | endlich, erst | 3 | 2 | Erst und endlich verändern die zeitliche Begrenzung der Aussage. | 3 | Seltenes Adverb (tum demum), im Kontext ersetzbar. | 3 |
| L-futurus | futūrus | künftig, zukünftig | 3 | 1 | Als Zukunftsform von esse ist das Wort für zukünftiges Sein und den Infinitiv Futur wesentlich. | 2 | Wichtig als Teil des Infinitivs Futur (futurum esse), die Funktion traegt aber esse; Wort selbst nicht Kern. | 2 |
| L-res-gestae | rēs gestae | die Taten; die Geschichte | 1 | 2 | Der Rang von rēs allein belegt die Bedeutung der ganzen Wendung nicht. | 2 | Feste Wendung, der Rang von res (38) belegt sie nicht; in Geschichtstexten wichtig, aber fachsprachlich. | 2 |
| L-appetere | appetere | begehren, anstreben, streben nach | 3 | 2 | Die übertragene Zielrichtung anstreben erschließt Handlungsmotive. | 3 | Seltenes Kompositum von petere, Bedeutung ueber ad + petere erschliessbar. | 3 |
| L-facile | facile | einfach, leicht, mühelos | 3 | 2 | Das Adverb verknüpft die Form von facilis mit dem Wie der Handlung. | 3 | Adverbform von facilis (Kern), formal und inhaltlich ableitbar. | 3 |
| L-restare | restāre | übrig bleiben; widerstehen | 3 | 2 | Übrig bleiben ist auch für unpersönliche Restangaben wichtig. | 3 | Seltenes Kompositum von stare, Bedeutung uebrig bleiben nur gelegentlich. | 3 |
| L-pariter | pariter | in gleicher Weise | 3 | 2 | Das Adverb setzt zwei Handlungen oder Eigenschaften in Beziehung. | 3 | Seltenes Adverb, im Kontext durch similiter/simul ersetzbar. | 3 |
| L-utrum-an | (utrum) … an … | ... oder ...?; ob ... oder ... | 2 | 1 | Das Paar legt die Glieder einer direkten oder indirekten Alternativfrage fest. | 2 | Zeigt Alternativfragen an und ist fuer indirekte Fragen wichtig, tritt aber nur selten auf (Rang 827). | 2 |
| L-circumdare | circumdare | umgeben, umzingeln, umschließen | 3 | 2 | Die räumliche Grundvorstellung von circum erleichtert das Erschließen des Umgebens. | 3 | Transparentes Kompositum, circum ist gelernte Praeposition; selten. | 3 |
| L-despicere | dēspicere | herabsehen (auf), verachten | 3 | 2 | Der Übergang von Herabsehen zu Verachtung ist eine produktive Bedeutungsbrücke. | 3 | Seltenes Kompositum; Grundverb specere fehlt im Buch. | 3 |
| L-pudet | pudet | es beschämt (jemanden) | 3 | 2 | Die Person steht beim unpersönlichen Ausdruck anders als im Deutschen im Akkusativ. | 3 | Seltenes unpersoenliches Verb; Konstruktion wird an haeufigeren Verben geuebt. | 3 |
| L-perspicere | perspicere | durchschauen; untersuchen; erkennen | 3 | 2 | Der übertragene Erkenntnissinn kann eine indirekte Aussage eröffnen. | 3 | Seltenes Kompositum; Grundverb specere fehlt im Buch. | 3 |
| L-obicere | obicere | entgegenwerfen, vorwerfen | 3 | 2 | Der Wechsel von entgegenwerfen zu vorwerfen ist für die Rollenverteilung wichtig. | 3 | Selten in Lehrbuchtexten; Grundverb iacere (werfen) fehlt im Buch. | 3 |
| L-ius | iūs | das Recht | 2 | 1 | Das Wort trägt zentrale Rechtsbegriffe und ist von iūstus zu unterscheiden. | 1 | In drei Listen (RLP-Rang 281), Kernbegriff des roemischen Rechts und Basis von iustus, iudex, iniuria. | 1 |
| L-deesse | dēesse | fehlen | 2 | 1 | Die Formen von esse und der Dativ bestimmen gemeinsam, wem etwas fehlt. | 2 | Rang 463, aber als esse-Kompositum mit Dativ eher Muster; wichtig, nicht Kern. | 2 |
| L-avertere | āvertere | abwenden, fernhalten | 3 | 2 | Die Trennungsrichtung von ā lässt sich mit vertere verbinden. | 3 | Transparentes Kompositum von vertere, im Lesetext selten. | 3 |
| L-legio | legiō | die Legion | 1 | 2 | Die militärische Einheit ist thematisch enger als allgemeine Personenbezeichnungen. | 1 | In allen vier Listen, Rang 370; in Kriegs- und Geschichtstexten unvermeidlich, trotz Sachfeld Kern. | 1 |
| L-perferre | perferre | überbringen; ertragen | 3 | 2 | Die unregelmäßigen Stämme von ferre müssen auch im Kompositum erkannt werden. | 3 | Transparentes Kompositum von ferre, Zusatzsinn ertragen gelegentlich; selten. | 3 |
| L-multo | multō | viel, um vieles | 3 | 2 | Der Ablativ bezeichnet das Ausmaß eines Unterschieds beim Komparativ. | 2 | Ablativ der Differenz beim Komparativ ist im Stoff wiederkehrend; multo + Komparativ haeufig, wichtig. | 2 |
| L-sero | sērō | spät, zu spät | 3 | 2 | Die Unterscheidung spät und zu spät verändert das Handlungsergebnis. | 3 | Seltenes Adverb, im Kontext ersetzbar. | 3 |
| L-tunc | tunc | dann, darauf; da; damals | 2 | 1 | Das Zeitwort im Sinne von damals oder dann ist funktional ebenso grundlegend wie tum. | 2 | Rang 56 ist mit tum gemeinsam gezaehlt; tunc selbst Variante, wichtig, aber kein eigener Kern. | 2 |
| L-utinam | utinam | (erfüllbar) hoffentlich, doch bitte; (unerfül | 2 | 1 | Das Signal weist unmittelbar auf Wunsch und mögliche Unerfüllbarkeit. | 2 | Signalwort fuer Wunschsaetze, aber nur in einem kurzen Lehrplanabschnitt; wichtig, nicht Kern. | 2 |
| L-cito | citō | schnell | 3 | 2 | Das Adverb ist als Ausgangspunkt der Steigerung citius nützlich. | 3 | Seltenes Adverb neben celeriter; Steigerung citius braucht es nicht fuer das Lesen. | 3 |
| L-latus-2 | latus | die Seite; die Flanke | 1 | 2 | Die konkrete Seitenangabe sollte vor allem gegen das Adjektiv lātus abgegrenzt werden. | 2 | Rang 382 gehoert unsicher zu latus (Seite) / lātus / PPP von ferre; das Substantiv ist in Kriegstexten (Flanke) nuetzlich, aber nicht Kern. | 2 |
| L-eo-magis | eō magis | umso mehr | 1 | 2 | Die feste Gradangabe ist als Sonderverwendung des allgemeinen Vergleichsmusters ausreichend gewichtet. | 2 | Feste Gradangabe, der haeufigste Bestandteil belegt nicht die Wendung; wichtig neben dem Vergleichsmuster quo ... eo. | 2 |
| L-superior | superior | der höhere; der frühere | 3 | 2 | Der Komparativ hat neben der räumlichen eine leicht übersehene zeitliche Bedeutung. | 2 | Haeufiger Komparativ in Beschreibungen und Zeitangaben (superiore anno); Wortfamilie, aber im Text oft. | 2 |
| L-nullo-pacto | nūllō pactō | auf keine Weise | 3 | 2 | Die ganze Wendung negiert eine Möglichkeit kategorisch. | 3 | Seltene Variante von nullo modo, im Kontext ersetzbar. | 3 |
| L-propius | propius | näher | 3 | 2 | Das Richtungsadverb gehört zur unregelmäßigen Steigerung von prope. | 3 | Seltene Steigerungsform von prope, aus prope erschliessbar. | 3 |
| L-inferior | īnferior | der untere; der geringere | 3 | 2 | Der unregelmäßige Komparativ verbindet räumliche und wertende Einordnung. | 3 | Seltener als superior, aus inferus erschliessbar. | 3 |

**Fakt:** Helfer 3 schließt sich in 55 Fällen dem Helfer an, in 24 ChatGPT an und urteilt in 5 Fällen anders als beide (dann gilt die mittlere Stufe 2). **Einschätzung:** ChatGPT hebt Rand-Wörter (3→2) überwiegend wegen Alltags-/Rollenwörtern an; ich folge dem nur bei Wörtern, die in Erzähl- und Kriegstexten der Bände 2/3 häufig sind (Verben wie expellere, commovēre, reducere), nicht bei Sachwortschatz und durchsichtigen Ableitungen (serva, cēnāre, vendere, nūper).

### 1d. Fassung 2 der Wörter

Regel: Mehrheit der drei Urteile; bei drei verschiedenen Urteilen die mittlere Stufe; `strittig=true`, wenn nicht alle drei gleich. Für von ChatGPT gelesene, nicht beanstandete Lemmata (207) gilt ChatGPT = Helfer (`leser=2`, nicht strittig). Für die 981 nicht gelesenen bleibt die Helferstufe (`gelesen_von_chatgpt=false`, `leser=1`). Alle 84 Abweichungen sind damit strittig, da die drei Urteile nie identisch sind.

**Wörter gesamt (1272)**

| Stufe | Fassung 1 | Fassung 2 (Mehrheit) | Fassung 2 + Komposita-Regel |
|---|---|---|---|
| 1 (Kern) | 430 | 427 | 427 |
| 2 (wichtig) | 565 | 586 | 612 |
| 3 (Rand) | 277 | 259 | 233 |

**Band 1 (452 Lemmata eingeführt)**

| Stufe | Fassung 1 | Fassung 2 | Fassung 2 + Komposita |
|---|---|---|---|
| 1 (Kern) | 234 | 235 | 235 |
| 2 (wichtig) | 177 | 184 | 187 |
| 3 (Rand) | 41 | 33 | 30 |

**Band 2 (457 Lemmata eingeführt)**

| Stufe | Fassung 1 | Fassung 2 | Fassung 2 + Komposita |
|---|---|---|---|
| 1 (Kern) | 145 | 143 | 143 |
| 2 (wichtig) | 234 | 244 | 252 |
| 3 (Rand) | 78 | 70 | 62 |

**Band 3 (363 Lemmata eingeführt)**

| Stufe | Fassung 1 | Fassung 2 | Fassung 2 + Komposita |
|---|---|---|---|
| 1 (Kern) | 51 | 49 | 49 |
| 2 (wichtig) | 154 | 158 | 173 |
| 3 (Rand) | 158 | 156 | 141 |

**Strittig:** 84 Lemmata (alle von ChatGPT abweichenden). **Stufenwechsel gegenüber Fassung 1:** 29 durch die Mehrheit ({'1->2': 7, '2->1': 4, '3->2': 18}), 55 mit Komposita-Regel ({'1->2': 7, '2->1': 4, '3->2': 44}). Die übrigen 55 Abweichungen bleiben auf der Helferstufe, weil Helfer 3 dem Helfer folgt (z. B. serva, cēnāre, nūper).

**Alle 29 Wörter, deren Stufe sich durch die Mehrheit ändert:**

| lemma_id | Grundform | Fassung 1 | ChatGPT | Helfer 3 | Fassung 2 |
|---|---|---|---|---|---|
| L-domina | domina | 1 | 2 | 2 | 2 |
| L-dea | dea | 1 | 2 | 2 | 2 |
| L-ludus | lūdus | 3 | 2 | 2 | 2 |
| L-filius | fīlius | 2 | 1 | 1 | 1 |
| L-comprehendere | comprehendere | 3 | 2 | 2 | 2 |
| L-domum | domum | 3 | 1 | 2 | 2 |
| L-decedere | dēcēdere | 3 | 2 | 2 | 2 |
| L-domi | domī | 3 | 1 | 2 | 2 |
| L-deponere | dēpōnere | 3 | 2 | 2 | 2 |
| L-copia | cōpia | 2 | 1 | 1 | 1 |
| L-constat | cōnstat | 3 | 1 | 2 | 2 |
| L-necesse-est | necesse est | 2 | 1 | 1 | 1 |
| L-restituere | restituere | 3 | 2 | 2 | 2 |
| L-maxime | maximē | 3 | 1 | 2 | 2 |
| L-impellere | impellere | 3 | 2 | 2 | 2 |
| L-expellere | expellere | 3 | 2 | 2 | 2 |
| L-commovere | commovēre | 3 | 2 | 2 | 2 |
| L-repellere | repellere | 3 | 2 | 2 | 2 |
| L-dexter | dext(e)r | 1 | 2 | 2 | 2 |
| L-primo | prīmō | 3 | 2 | 2 | 2 |
| L-reducere | redūcere | 3 | 2 | 2 | 2 |
| L-namque | namque | 1 | 2 | 2 | 2 |
| L-futurus | futūrus | 3 | 1 | 2 | 2 |
| L-res-gestae | rēs gestae | 1 | 2 | 2 | 2 |
| L-ius | iūs | 2 | 1 | 1 | 1 |
| L-multo | multō | 3 | 2 | 2 | 2 |
| L-latus-2 | latus | 1 | 2 | 2 | 2 |
| L-eo-magis | eō magis | 1 | 2 | 2 | 2 |
| L-superior | superior | 3 | 2 | 2 | 2 |

## 2. Grammatik, Fassung 2

### 2a. ChatGPTs Quellenurteil (Nachricht 1722)

**Zusätzliche Quelle (Angabe ChatGPT, von mir nicht nachgeprüft, kein Internet):** J. J. Schlicher (1936), *The Development of Caesar’s Narrative Style*, Classical Philology 31(3), 212–224, nur **indirekt** belegt über Anjalie Field, *An Automated Approach to Syntax-based Analysis of Classical Latin*, Digital Classics Online 2(3), 2016, §5.1 S. 69–70 (https://journals.ub.uni-heidelberg.de/index.php/dco/article/view/32315/28166). Dazu hat ChatGPT Field §§4.2–5.1, Tab. 3–4, Abb. 4–5 im Volltext geprüft und als weitere Spur J. C. McKeown, *Classical Latin*, Kap. 20 (https://www.jcmckeown.com/fch20.php).
**Was die Quellen hergeben:** Schlicher zählt von Hand in Caesar BG I–VII temporale/begleitende Nebensätze, Ablativi absoluti und Partizipialgruppen (Anteile bezogen auf die Summe der gezählten Konstruktionen, nicht auf alle Sätze). Field wertet cum-Sätze und Abl. abs. bei Caesar und Cicero automatisch aus (Vergleich nach Textlänge). Der Abl.-abs.-Anteil bei Caesar steigt von I bis III, fällt bis V und steigt bis VII, bei Schlicher und Field trotz verschiedener Nenner ähnlich; Buch VIII (Hirtius) getrennt betrachten. McKeown nennt für Cicero 2048 Gerundiva und 1020 Gerundien.
**Was sie nicht hergeben:** Keine umfassende moderne Häufigkeitstabelle passend zu den 205 Schritten; Schlichers Originalzahlen hat ChatGPT nicht selbst eingesehen; Fields Genauigkeitstabellen sind keine Vorkommenszahlen; McKeowns Zahlen sind ohne dokumentierte Zählmethodik, daher „kein belastbares Lerngewicht“. Die Aussage in `wichtigkeit_grammatik.md` §0, Byrne sei die „einzige echte Zählung“, sei zu weitgehend.
**Fachurteil ChatGPT zu §§2–3:** ODER-Regel (Häufigkeit hoch ODER Voraussetzungsrolle hoch) als Vorauswahl behalten; späte Einführung mit wenigen Folgeschritten als fehlende Beobachtungszeit behandeln; S3 nur nach zusätzlicher Prüfung, dass der Ausfall den Satzsinn kaum gefährdet; je Phänomen Treffer je 1000 Wörter und Zahl der Texte in den letzten Buchtexten zählen (fehlende Annotation ist nicht null); direkte Voraussetzungen stärker gewichten als lange Ketten; die Metaregel „Übersichten erben die kleinste Stufe“ widerspricht „häufigste Stufe“ (§3), Übersichten nicht zusätzlich als Stoff gewichten. **Einschätzung:** Die zusätzliche Quelle stützt allenfalls Abl. abs./cum-Sätze bei Caesar; für alle übrigen Schritte bleibt die Gewichtung ein Fachurteil.

### 2b. Die 97 ChatGPT-Zeilen

Zielstufe-Skala (aufsteigend anspruchsvoll): nur erkennen < sicher erkennen und übersetzen < aktiv bilden. ChatGPT benutzt nur „aktiv bilden“ (34) und „sicher erkennen und übersetzen“ (63), nie „nur erkennen“; es erklärt „aktiv“ ausdrücklich als „umfasst auch Verstehen“.

| g_id | Titel | Helfer | ChatGPT | Ziel ChatGPT | Ziel Helfer | Ziel Fassung 2 | ChatGPTs Grund |
|---|---|---|---|---|---|---|---|
| G-B1-L18-G2S | Akkusativ der zeitlichen Ausdehnung | 3 | 2 | sicher erkennen und übersetzen | nur erkennen | sicher erkennen und übersetzen (strittig) | Dauer und Zeitpunkt müssen auseinandergehalten werden. |
| G-B1-L19-G2F | Numeralia 1–12 | 3 | 2 | aktiv bilden | nur erkennen | aktiv bilden (strittig) | Insbesondere ūnus, duo und trēs verlangen eigene Kongruenzformen. |
| G-B1-L24-G2S | Verwendung des Futur II | 3 | 2 | sicher erkennen und übersetzen | nur erkennen | sicher erkennen und übersetzen (strittig) | Bei künftigen Vorgängen muss die Vorzeitigkeit verständlich bleiben. |
| G-B2-L29-G2F | Numeralia 11–2000 | 3 | 3 | sicher erkennen und übersetzen | nur erkennen | sicher erkennen und übersetzen (strittig) | Das Bauprinzip der größeren Zahlen genügt für Mengen und Reihenfolgen. |
| G-B2-L35-GS | Subjekts- und Objektsgenitiv (Genitivus subiectivus und obiectivus) | 3 | 2 | sicher erkennen und übersetzen | nur erkennen | sicher erkennen und übersetzen (strittig) | Wer liebt und wer geliebt wird, kann sich sonst umkehren. |
| G-B2-L36-G1S | Irrealis der Gegenwart | 3 | 1 | sicher erkennen und übersetzen | nur erkennen | sicher erkennen und übersetzen (strittig) | Die unwirkliche Gegenwart verändert Bedingung und Folge. |
| G-B2-L36-G2S | Irrealis der Vergangenheit | 3 | 1 | sicher erkennen und übersetzen | nur erkennen | sicher erkennen und übersetzen (strittig) | Die nicht eingetretene Vergangenheit darf nicht als Ereignis erscheinen. |
| G-B2-L38-G2S | Konjunktiv im Nebensatz: Nebensätze mit nē nach Ausdrücken des Fürchte | 3 | 2 | sicher erkennen und übersetzen | nur erkennen | sicher erkennen und übersetzen (strittig) | Nach Furcht und Hindernis darf nē nicht mechanisch negativ übersetzt werden. |
| G-B2-L40-G2S | Doppelter Akkusativ und doppelter Nominativ | 3 | 2 | sicher erkennen und übersetzen | nur erkennen | sicher erkennen und übersetzen (strittig) | Objekt und Gleichsetzung müssen auch bei Passivierung zugeordnet werden. |
| G-B2-L41-G2S | Ortsangaben: Ablativ und Akkusativ | 3 | 2 | sicher erkennen und übersetzen | nur erkennen | sicher erkennen und übersetzen (strittig) | Richtung und Ort sind gerade ohne Präposition zu unterscheiden. |
| G-B2-L42-G1S | Dativ des Vorteils (Dativus commodi) | 3 | 2 | sicher erkennen und übersetzen | nur erkennen | sicher erkennen und übersetzen (strittig) | Der Begünstigte ist vom Empfänger abzugrenzen. |
| G-B2-L42-G2S | Dativ des Zwecks (Dativus finalis) | 3 | 2 | sicher erkennen und übersetzen | nur erkennen | sicher erkennen und übersetzen (strittig) | Der Zweckdativ erklärt feste Verbindungen mit esse. |
| G-B2-L42-G3S | Verben mit Dativ und Akkusativ | 3 | 1 | sicher erkennen und übersetzen | nur erkennen | sicher erkennen und übersetzen (strittig) | Empfänger und übergebene Sache bestimmen die Rollen im Satz. |
| G-B2-L46-G1F | Pronomen: Demonstrativpronomen iste, ista, istud | 3 | 2 | aktiv bilden | nur erkennen | aktiv bilden (strittig) | Der Bezug zum Angesprochenen ergänzt hic und ille bei ähnlicher Flexion. |
| G-B2-L46-G2S | Adjektive mit Genitiv | 3 | 2 | sicher erkennen und übersetzen | nur erkennen | sicher erkennen und übersetzen (strittig) | Der Genitiv kann direkt vom Adjektiv abhängen. |
| G-B2-L49-G2F | Verb: Imperativ Singular von dīcere, dūcere, facere, ferre | 3 | 3 | sicher erkennen und übersetzen | nur erkennen | sicher erkennen und übersetzen (strittig) | Die vier Kurzbefehle sind als feste Formen verständlich zu machen. |
| G-B3-L52-G2S | Ablativ des Vergleichs (Ablativus comparationis) | 3 | 2 | sicher erkennen und übersetzen | nur erkennen | sicher erkennen und übersetzen (strittig) | Ohne quam muss das zweite Vergleichsglied erkannt werden. |
| G-B3-L53-GS-F | Partizip Futur Aktiv (Partizip der Nachzeitigkeit) / Bildung des PFA | 3 | 2 | aktiv bilden | nur erkennen | aktiv bilden (strittig) | Der Futurstamm liefert die Grundlage für PC und Infinitiv Futur. |
| G-B3-L54-G1F | Verb: Infinitiv Futur Aktiv | 3 | 2 | aktiv bilden | nur erkennen | aktiv bilden (strittig) | PFA und esse bilden das Signal für nachzeitigen aktiven AcI. |
| G-B3-L54-G2F | Verb: PFA mit einer Form von esse | 3 | 2 | sicher erkennen und übersetzen | nur erkennen | sicher erkennen und übersetzen (strittig) | Bevorstehen oder Absicht sind vom einfachen Futur zu unterscheiden. |
| G-B3-L54-G3S | Konjunktiv im Nebensatz: Nachzeitigkeit | 3 | 2 | sicher erkennen und übersetzen | nur erkennen | sicher erkennen und übersetzen (strittig) | Der Bezugspunkt ist das übergeordnete Verb. |
| G-B3-L56-G1S | Konjunktiv im Hauptsatz: Unerfüllbarer Wunsch (Optativ) | 3 | 2 | sicher erkennen und übersetzen | nur erkennen | sicher erkennen und übersetzen (strittig) | Tempus und Wunschpartikel zeigen die Unerfüllbarkeit. |
| G-B3-L56-G2S | Konjunktiv im Hauptsatz: Erfüllbarer Wunsch (Optativ) | 3 | 2 | sicher erkennen und übersetzen | nur erkennen | sicher erkennen und übersetzen (strittig) | Der erfüllbare Wunsch darf nicht zur Tatsachenaussage werden. |
| G-B3-L60-G1F | Verb: Semideponentien | 3 | 2 | aktiv bilden | nur erkennen | aktiv bilden (strittig) | Der Wechsel im Perfektsystem verlangt gezielte Bildung an Musterverben. |
| G-B3-L61-G1S | Genitiv und Ablativ der Eigenschaft (Genitivus/Ablativus qualitatis) | 3 | 2 | sicher erkennen und übersetzen | nur erkennen | sicher erkennen und übersetzen (strittig) | Beide Kasus können eine Eigenschaft einer Person bezeichnen. |
| G-B3-L64-G1F | Verb: Sonderkonjugation des Verbs fierī | 3 | 1 | aktiv bilden | nur erkennen | aktiv bilden (strittig) | Das unregelmäßige Paradigma verbindet werden, geschehen und das Passiv zu facere. |
| G-B3-L64-G1S | Verwendung des unpersönlichen fit | 3 | 2 | sicher erkennen und übersetzen | nur erkennen | sicher erkennen und übersetzen (strittig) | fit ut eröffnet ein Ereignis mit eigenem Nebensatz. |
| G-B3-L64-G2S | Korrelativa | 3 | 2 | sicher erkennen und übersetzen | nur erkennen | sicher erkennen und übersetzen (strittig) | Die Paarung ordnet einander auch entfernte Vergleichsglieder zu. |
| G-B3-L65-G1F | Verb: Perfektpräsentien | 3 | 2 | aktiv bilden | nur erkennen | aktiv bilden (strittig) | Die Zeitverschiebung erfordert sichere Muster wie meminī und memineram. |
| G-B3-L65-G2S | NcI (Nominativus cum Infinitivo) | 3 | 2 | sicher erkennen und übersetzen | nur erkennen | sicher erkennen und übersetzen (strittig) | Persönliches Passiv mit Infinitiv erfordert eine eigene deutsche Satzlösung. |
| G-B3-L66-G1F | Pronomen: Relativpronomina quisquis, quidquid und quīcumque, quaecumqu | 3 | 2 | sicher erkennen und übersetzen | nur erkennen | sicher erkennen und übersetzen (strittig) | Der verallgemeinernde Bezug geht mit einem schlichten Relativpronomen verloren. |
| G-B3-L67-G1S | Konjunktiv im Hauptsatz: Möglichkeit (Potentialis) | 3 | 2 | sicher erkennen und übersetzen | nur erkennen | sicher erkennen und übersetzen (strittig) | Eine abgeschwächte Möglichkeit ist keine Behauptung. |
| G-B3-L67-G2S | Konjunktiv im Hauptsatz: Überlegung (Deliberativ) | 3 | 2 | sicher erkennen und übersetzen | nur erkennen | sicher erkennen und übersetzen (strittig) | Eine beratende Frage verlangt im Deutschen meist sollen. |
| G-B3-L67-GESCHAFFT | Geschafft! – Funktionen des Konjunktivs im Hauptsatz | 3 | 2 | sicher erkennen und übersetzen | nur erkennen | sicher erkennen und übersetzen (strittig) | Der Überblick dient der Wahl zwischen Wunsch, Aufforderung, Möglichkeit und Überlegung. |
| G-B1-L02-G+S | Substantiv: Die Apposition | 1 | 2 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Eine Beifügung im gleichen Kasus erklärt ein Nomen, die indirekte Abhängigkeitszahl überzeichnet ihre Rolle. |
| G-B1-L10-G2F | Pronomen: Demonstrativpronomen is, ea, id | 1 | 1 | aktiv bilden | aktiv bilden | aktiv bilden | Die Formen müssen auch in obliquen Kasus verfügbar sein. |
| G-B1-L10-G2S | Verwendung von is, ea, id | 1 | 1 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Rückverweis und nichtreflexiver Besitz tragen die Personenbezüge. |
| G-B1-L22-G1F | Verb: Plusquamperfekt | 2 | 1 | aktiv bilden | sicher erkennen und übersetzen | aktiv bilden (strittig) | Der Perfektstamm mit eram sichert die Formen der Vorvergangenheit. |
| G-B1-L22-G1S | Verwendung des Plusquamperfekts | 2 | 1 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Vorzeitigkeit ordnet die Handlung auch bei Rückblenden. |
| G-B1-L23-G1F | Verb: Futur I (i-/kons./Sonderkonjugationen) | 2 | 2 | aktiv bilden | sicher erkennen und übersetzen | aktiv bilden (strittig) | Das a/e-Muster ist vom Konjunktiv abzugrenzen. |
| G-B1-L23-G1S | Übersetzung des Futur I | 2 | 2 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Der Zukunftsbezug muss auch bei deutschem Präsens erhalten bleiben. |
| G-B1-L23-G2F | Verb: Futur I (a-/e-Konjugation) | 2 | 2 | aktiv bilden | sicher erkennen und übersetzen | aktiv bilden (strittig) | Das b-Futur bildet ein eigenes produktives Muster. |
| G-B1-L24-G2F | Verb: Futur II | 2 | 2 | aktiv bilden | sicher erkennen und übersetzen | aktiv bilden (strittig) | Die Formähnlichkeit mit dem Konjunktiv Perfekt verlangt gezielte Gegenüberstellung. |
| G-B2-L27-G2F | Verb: Imperfekt Passiv und Futur I Passiv | 2 | 2 | aktiv bilden | sicher erkennen und übersetzen | aktiv bilden (strittig) | Beide Reihen sichern die Unterscheidung von Hintergrund und Zukunft im Passiv. |
| G-B2-L28-G1F | Pronomen: Demonstrativpronomen hic, haec, hoc | 1 | 1 | aktiv bilden | aktiv bilden | aktiv bilden | Die unregelmäßigen Formen dienen der Nahdeixis. |
| G-B2-L28-G2F | Pronomen: Demonstrativpronomen ille, illa, illud | 1 | 1 | aktiv bilden | aktiv bilden | aktiv bilden | Die Formen bilden das Gegenstück zu hic. |
| G-B2-L28-G2S | Verwendung von hic, haec, hoc und ille, illa, illud | 1 | 1 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Die Zuordnung zweier zuvor genannter Personen hängt oft am Gegensatz der Pronomen. |
| G-B2-L30-G2F | Verb: Perfekt, Plusquamperfekt, Futur II Passiv (Perfekt Passiv; Plusq | 1 | 1 | aktiv bilden | aktiv bilden | aktiv bilden | PPP und Zeitform von esse müssen zusammenpassen, besonders im Perfekt und Plusquamperfekt. |
| G-B2-L36-G2F | Verb: Konjunktiv Plusquamperfekt (Aktiv; Sonderkonjugationen; Passiv) | 1 | 1 | aktiv bilden | aktiv bilden | aktiv bilden | Die Formen sind für Irrealis und Vorzeitigkeit in Nebensätzen notwendig. |
| G-B2-L43-GS | Ablativus absolutus (Abl. abs.) | 1 | 1 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Der vom Hauptsatz gelöste Block verlangt eigene Zuordnung von Zeit und Sinn. |
| G-B2-L44-G1S | Ablativus absolutus (Abl. abs.): Übersetzung mit Präpositionalausdruck | 2 | 2 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Eine Präpositionalgruppe ist eine mögliche Verdichtung neben der Nebensatzlösung. |
| G-B2-L44-G2S | Nominaler Ablativus absolutus (Abl. abs.) | 2 | 2 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Ohne Partizip muss die unausgedrückte Verbindung erschlossen werden. |
| G-B2-L44-GESCHAFFT | Geschafft! Die beiden Partizipialkonstruktionen (PC und Abl. abs.) | 2 | 1 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Die Wahl zwischen PC und absoluter Gruppe steuert die Subjektzuordnung. |
| G-B3-L55-G1F | nd-Form: Gerundium | 2 | 2 | aktiv bilden | sicher erkennen und übersetzen | aktiv bilden (strittig) | Die Kasus des Verbalsubstantivs bilden ein überschaubares produktives Muster. |
| G-B3-L55-G1S | Verwendung des Gerundiums | 2 | 2 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Der Kasus steuert die Auflösung in eine deutsche Infinitivgruppe. |
| G-B3-L55-G2S | nd-Form: Erweitertes Gerundium | 2 | 2 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Ergänzungen bleiben auch beim substantivierten Verb abhängig. |
| G-B3-L57-G1S | Konjunktiv im Hauptsatz: Aufforderungen (Hortativ, Iussiv, Prohibitiv) | 2 | 1 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Person und Negation unterscheiden gemeinsame Aufforderung, Anordnung und Verbot. |
| G-B3-L58-G1F | Verb: Deponentien der a-/e-Konjugation (Tempora mit dem Präsensstamm) | 2 | 1 | aktiv bilden | sicher erkennen und übersetzen | aktiv bilden (strittig) | Bei aktiver Bedeutung müssen passive Formen sicher verfügbar sein. |
| G-B3-L58-G2F | Verb: Deponentien der a-/e-Konjugation (Tempora mit dem Perfektstamm) | 2 | 1 | aktiv bilden | sicher erkennen und übersetzen | aktiv bilden (strittig) | Partizip und esse ergeben hier keine gewöhnliche Passivaussage. |
| G-B3-L59-G1F | Verb: Deponentien (i-/kons. Konjugation) | 2 | 1 | aktiv bilden | sicher erkennen und übersetzen | aktiv bilden (strittig) | Die anderen Konjugationen übertragen das Grundprinzip auf neue Stämme. |
| G-B3-L59-G2F | Verb: Partizipien der Deponentien | 2 | 1 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Beim Partizip Perfekt kippt sonst die Täterrolle. |
| G-B3-L62-WHF | nd-Form: Gerundium | 1 | 2 | aktiv bilden | sicher erkennen und übersetzen | aktiv bilden (strittig) | Die Wiederholung muss dieselbe Gewichtung wie der Erstaufbau in L55 haben. |
| G-B3-L62-WHS | Verwendung des Gerundiums | 2 | 2 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Die Wiederholung festigt die syntaktische Einbindung ohne neues Gewicht. |
| G-B3-L62-GF | nd-Form: Gerundivum | 2 | 2 | aktiv bilden | sicher erkennen und übersetzen | aktiv bilden (strittig) | Die Kongruenz unterscheidet das Verbaladjektiv vom Gerundium. |
| G-B3-L62-GS | Verwendung des Gerundivums | 2 | 2 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Das Bezugswort muss in der deutschen Auflösung seine Rolle wechseln können. |
| G-B3-L63-G1S | Gerundivum mit esse | 2 | 1 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Notwendigkeit, Verbot und handelnde Person im Dativ bestimmen den Satzsinn. |
| G-B3-L63-G2S | Gerundivum zum Ausdruck eines Zwecks | 2 | 2 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Nach Übergabeverben ist Zweck von Verpflichtung zu trennen. |
| G-B1-L06-G1S | Dativ als Objekt | 2 | 1 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Der Empfänger ist für die Rollenverteilung ebenso wichtig wie das direkte Objekt. |
| G-B1-L08-G+F | Substantiv: Neutra der kons. Deklination | 2 | 1 | aktiv bilden | aktiv bilden | aktiv bilden | Gleichheit von Nominativ und Akkusativ und Plural auf -a sind grundlegende Muster. |
| G-B1-L10-G1F | Pronomen: Personalpronomina der 1. und 2. Person | 2 | 1 | aktiv bilden | sicher erkennen und übersetzen | aktiv bilden (strittig) | Sprecher und Adressat müssen in allen Kasus verfügbar sein. |
| G-B1-L11-G2F | Substantive und Adjektive auf -(e)r (o-Deklination) | 1 | 2 | aktiv bilden | aktiv bilden | aktiv bilden | Die Sondergruppe erfordert Stammkenntnis, trägt aber nicht die ganze Deklination. |
| G-B1-L14-G2F | Verb: Sonderkonjugation der Verben velle, nōlle und mālle (Perfekt) | 1 | 2 | aktiv bilden | aktiv bilden | aktiv bilden | Die speziellen Perfektstämme genügen als Teil der Stammformenarbeit. |
| G-B1-L16-G2F | Verb: Sonderkonjugation der Verben esse, posse, velle, nōlle und mālle | 2 | 1 | aktiv bilden | sicher erkennen und übersetzen | aktiv bilden (strittig) | Insbesondere erat und poterat sind grundlegende Erzählformen. |
| G-B1-L20-G1S | Verwendung des Possessivpronomens (mit Reflexivität) | 2 | 1 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | suus gegenüber eius kann den Besitzer wechseln. |
| G-B1-L20-G2F | Pronomen: Reflexives Personalpronomen der 3. Person | 2 | 1 | aktiv bilden | sicher erkennen und übersetzen | aktiv bilden (strittig) | Die Formen von sē tragen den Rückbezug über mehrere Satzglieder hinweg. |
| G-B1-L20-G2S | Verwendung des reflexiven Personalpronomens | 2 | 1 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Das Subjekt als Bezugsgröße entscheidet über die Person. |
| G-B1-L20-G3S | Reflexivität im AcI | 2 | 1 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Im AcI droht eine Verwechslung von Sprecher und besprochener Person. |
| G-B1-L21-G1F | Verb: Sonderkonjugation des Verbs īre (Tempora mit dem Präsensstamm) | 2 | 1 | aktiv bilden | sicher erkennen und übersetzen | aktiv bilden (strittig) | Der Stammwechsel gilt auch für zahlreiche Zusammensetzungen. |
| G-B2-L27-G1Sb | Angabe des Urhebers | 2 | 1 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Handelnder und Mittel sind im Passiv zu unterscheiden. |
| G-B2-L31-G1F | Verb: Infinitiv Perfekt Passiv | 2 | 1 | aktiv bilden | sicher erkennen und übersetzen | aktiv bilden (strittig) | PPP mit esse sichert die Vorzeitigkeit im passiven AcI. |
| G-B2-L31-G1S | Der Infinitiv Passiv im AcI | 2 | 1 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Beim passiven Infinitiv darf der Subjektsakkusativ nicht als Täter gelesen werden. |
| G-B2-L33-G1F | Partizip Präsens Aktiv (Partizip der Gleichzeitigkeit) | 2 | 1 | aktiv bilden | sicher erkennen und übersetzen | aktiv bilden (strittig) | Der nt-Stamm ist die Formbasis des gleichzeitigen PC. |
| G-B2-L33-G1S | Verwendung des PPA als PC: Attribut | 2 | 1 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Das Bezugswort muss auch bei Distanz erkennbar sein. |
| G-B2-L33-G2S | Verwendung des PPA als PC: Adverbiale (Sinnrichtungen) | 2 | 1 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Die gleichzeitige Begleithandlung gehört zum Kern der Satzerschließung. |
| G-B2-L37-G1S | Adverbialsätze (temporal): cum | 2 | 1 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Zeitliche Verknüpfungen sind von präpositionalem cum zu unterscheiden. |
| G-B2-L37-G2S | Adverbialsätze mit quod (kausales quod: 'weil'; faktisches quod: 'dass | 2 | 1 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Begründung und Inhaltssatz haben verschiedene logische Funktionen. |
| G-B2-L39-G2S | cum als Präposition und Subjunktion | 2 | 1 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Wortart und Satzgrenze müssen vor jeder Detailübersetzung feststehen. |
| G-B2-L43-WHS | Partizip als PC | 2 | 1 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Das PC bindet eine weitere Handlung an ein Satzglied. |
| G-B2-L45-G1S | Verb: Konjunktiv Präsens | 2 | 1 | aktiv bilden | sicher erkennen und übersetzen | aktiv bilden (strittig) | Die Grundform dient mehreren Hauptsatzfunktionen und Nebensatzarten. |
| G-B2-L47-G2S | Konjunktiv im Nebensatz: Indirekte Fragesätze | 2 | 1 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Fragewort und Konjunktiv strukturieren abhängige Fragen. |
| G-B3-L51-G1F | Adjektiv: Steigerung (Komparation) | 2 | 1 | aktiv bilden | sicher erkennen und übersetzen | aktiv bilden (strittig) | Komparativ und Superlativ bilden produktive Reihen im aktuellen Stoff. |
| G-B3-L51-G1S | Verwendung der Komparationsformen | 2 | 1 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Vergleich und absoluter Grad führen zu unterschiedlichen Aussagen. |
| G-B3-L53-WHF | Alle Partizipien im Überblick: Deklination und Zeitverhältnis | 2 | 1 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Die drei Zeitverhältnisse müssen im Zusammenhang unterschieden werden. |
| G-B3-L53-WHS | Partizipien: Funktionen und Übersetzungsmöglichkeiten | 2 | 1 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Die Satzfunktion entscheidet über die deutsche Konstruktion. |
| G-B3-L54-G1S | Zeitverhältnis im AcI: Nachzeitigkeit | 2 | 1 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Auch die dritte Zeitrelation sollte im AcI sicher abrufbar sein. |
| G-B3-L61-WHS | Funktionen des Genitivs und des Ablativs | 1 | 2 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Die Sammelübersicht braucht neben den einzelnen Grundfunktionen kein eigenes Kerngewicht. |
| G-B3-L63-GESCHAFFT | Geschafft! – Funktionen des Dativs | 1 | 2 | sicher erkennen und übersetzen | sicher erkennen und übersetzen | sicher erkennen und übersetzen | Die Übersicht bündelt auch speziellere Dative und ist kein eigener Kernstoff. |

### 2c. Drittes Urteil (nur die 73 Zeilen mit abweichender Stufe)

Maßstab: was muss ein Kind Ende Klasse 8 sicher können; Schritte mit Lehrplanbezug (`lehrplan_klasse` gesetzt) kann ich nicht auf 3 setzen. **Fakt:** ChatGPT stuft die 34 Stufe-3-Schritte so ein: 28 → S2, 4 → S1, 2 bleiben S3. **Einschätzung:** Von 34 helfer-S3-Schritten haben 30 einen Lehrplanbezug Klasse 6–8 und sind schon deshalb nicht Rand.

| g_id | Titel | Lehrplan | Helfer | ChatGPT | Helfer 3 | Begründung Helfer 3 | Fassung 2 |
|---|---|---|---|---|---|---|---|
| G-B1-L18-G2S | Akkusativ der zeitlichen Ausdehnung | 6 | 3 | 2 | 2 | Lehrplan Kl. 6; Dauer gegen Zeitpunkt (Abl.) ist beim Lesen von Erzaehltexten oft zu klaeren. | 2 |
| G-B1-L19-G2F | Numeralia 1–12 | 6 | 3 | 2 | 2 | Lehrplan Kl. 6; unus/duo/tres haben eigene Formen, die Zahlen kehren dauernd wieder. | 2 |
| G-B1-L24-G2S | Verwendung des Futur II | - | 3 | 2 | 2 | 11 Textvorkommen, ohne sicheres Erkennen des Futur II wird die Vorzeitigkeit falsch uebersetzt. | 2 |
| G-B2-L35-GS | Subjekts- und Objektsgenitiv (Genitivus subiectivus und obie | 7 | 3 | 2 | 2 | Lehrplan Kl. 7; Subjekts- gegen Objektsgenitiv kehrt die Rollen um. | 2 |
| G-B2-L36-G1S | Irrealis der Gegenwart | 7 | 3 | 1 | 2 | Lehrplan Kl. 7, 18 Textvorkommen; wichtig, aber seltener als die tragenden Nebensatzkonstruktionen, daher nicht Kern. | 2 |
| G-B2-L36-G2S | Irrealis der Vergangenheit | 7 | 3 | 1 | 2 | Lehrplan Kl. 7, 18 Textvorkommen; wichtig fuer das Verstehen von Bedingungsgefuegen, nicht Kern. | 2 |
| G-B2-L38-G2S | Konjunktiv im Nebensatz: Nebensätze mit nē nach Ausdrücken d | 7 | 3 | 2 | 2 | Lehrplan Kl. 7, 33 Textvorkommen; ne nach Furcht/Hindern darf nicht falsch verneint werden, aber nur an wenigen Verben. | 2 |
| G-B2-L40-G2S | Doppelter Akkusativ und doppelter Nominativ | 7 | 3 | 2 | 2 | Lehrplan Kl. 7; Doppelkonstruktion muss sicher erkannt werden, nur wenige Verben betroffen. | 2 |
| G-B2-L41-G2S | Ortsangaben: Ablativ und Akkusativ | - | 3 | 2 | 2 | Unterscheidung Ort/Richtung ohne Praeposition (Staedtenamen) ist fuer Erzaehltexte noetig, ohne Lehrplanzeile aber nur wichtig. | 2 |
| G-B2-L42-G1S | Dativ des Vorteils (Dativus commodi) | 7 | 3 | 2 | 2 | Lehrplan Kl. 7; Dativ des Vorteils ist an Kontext erkennbar, aber im Lehrplan gefordert. | 2 |
| G-B2-L42-G2S | Dativ des Zwecks (Dativus finalis) | 7 | 3 | 2 | 2 | Lehrplan Kl. 7; Zweckdativ in festen Verbindungen (auxilio esse) muss erkannt werden. | 2 |
| G-B2-L42-G3S | Verben mit Dativ und Akkusativ | - | 3 | 1 | 2 | Dativ und Akkusativ am selben Verb ist bekanntes Muster (dare); als Wiederholung wichtig, aber kein neues Gewicht. | 2 |
| G-B2-L46-G1F | Pronomen: Demonstrativpronomen iste, ista, istud | 7 | 3 | 2 | 2 | Lehrplan Kl. 7; iste folgt dem Muster von hic/ille, Wort selten, aber vollstaendig zu erkennen. | 2 |
| G-B2-L46-G2S | Adjektive mit Genitiv | - | 3 | 2 | 3 | Kein Lehrplanbezug, nur wenige Adjektive (cupidus, plenus, memor); Genitiv ist als Abhaengigkeit leicht zu verstehen. | 3 |
| G-B3-L52-G2S | Ablativ des Vergleichs (Ablativus comparationis) | 8 | 3 | 2 | 2 | Lehrplan Kl. 8; Vergleich ohne quam muss beim Lesen auffallen. | 2 |
| G-B3-L53-GS-F | Partizip Futur Aktiv (Partizip der Nachzeitigkeit) / Bildung | 8 | 3 | 2 | 2 | Lehrplan Kl. 8; PFA ist Bauteil von Infinitiv Futur und coniugatio periphrastica. | 2 |
| G-B3-L54-G1F | Verb: Infinitiv Futur Aktiv | 8 | 3 | 2 | 2 | Lehrplan Kl. 8, 16 Textvorkommen; Infinitiv Futur ist unverzichtbar fuer nachzeitigen AcI, aber hinter Praesens/Perfekt-AcI. | 2 |
| G-B3-L54-G2F | Verb: PFA mit einer Form von esse | 8 | 3 | 2 | 2 | Lehrplan Kl. 8; PFA + esse bezeichnet Absicht/Bevorstehendes und darf nicht als Futur missdeutet werden. | 2 |
| G-B3-L54-G3S | Konjunktiv im Nebensatz: Nachzeitigkeit | 8 | 3 | 2 | 2 | Lehrplan Kl. 8, 19 Textvorkommen; Nachzeitigkeit im Konjunktiv gehoert zum Zeitverhaeltnis in Nebensaetzen. | 2 |
| G-B3-L56-G1S | Konjunktiv im Hauptsatz: Unerfüllbarer Wunsch (Optativ) | 8 | 3 | 2 | 2 | Lehrplan Kl. 8; Wunschsaetze sind wenig frequent, aber nicht auslassbar. | 2 |
| G-B3-L56-G2S | Konjunktiv im Hauptsatz: Erfüllbarer Wunsch (Optativ) | 8 | 3 | 2 | 2 | Lehrplan Kl. 8; erfuellbarer Wunsch muss vom Tatsachensatz unterschieden werden. | 2 |
| G-B3-L60-G1F | Verb: Semideponentien | 8 | 3 | 2 | 2 | Lehrplan Kl. 8, 11 Textvorkommen; wenige Verben (audere, gaudere, fidere), aber haeufig. | 2 |
| G-B3-L61-G1S | Genitiv und Ablativ der Eigenschaft (Genitivus/Ablativus qua | 8 | 3 | 2 | 2 | Lehrplan Kl. 8; Eigenschaftsgenitiv/-ablativ ist kontextuell erkennbar, aber geforderter Stoff. | 2 |
| G-B3-L64-G1F | Verb: Sonderkonjugation des Verbs fierī | 8 | 3 | 1 | 1 | fieri ist im Wortschatz selbst Kern; fit, fiunt, fieri und factus est kommen in den letzten Lektionen sehr oft vor. | 1 |
| G-B3-L64-G1S | Verwendung des unpersönlichen fit | 8 | 3 | 2 | 2 | Lehrplan Kl. 8; fit ut leitet einen Folgesatz ein, wichtig aber selten. | 2 |
| G-B3-L64-G2S | Korrelativa | 8 | 3 | 2 | 2 | Lehrplan Kl. 8; tantus-quantus und aehnliche Paare ordnen Satzglieder zu, wichtig fuer Vergleichssaetze. | 2 |
| G-B3-L65-G1F | Verb: Perfektpräsentien | 8 | 3 | 2 | 2 | Lehrplan Kl. 8; memini, odi, novi sind haeufige Verben mit abweichender Zeitbedeutung. | 2 |
| G-B3-L65-G2S | NcI (Nominativus cum Infinitivo) | 8 | 3 | 2 | 2 | Lehrplan Kl. 8; der NcI ist typisch fuer spaetere Texte, aber nur an wenigen Verben (dicitur, videtur). | 2 |
| G-B3-L66-G1F | Pronomen: Relativpronomina quisquis, quidquid und quīcumque, | 8 | 3 | 2 | 2 | Lehrplan Kl. 8; quisquis, quicumque kommen in den Lehrbuchtexten selten, aber die Verallgemeinerung muss erkannt werden. | 2 |
| G-B3-L67-G1S | Konjunktiv im Hauptsatz: Möglichkeit (Potentialis) | 8 | 3 | 2 | 2 | Lehrplan Kl. 8; Potentialis ist wenig haeufig, darf aber nicht als Tatsache gelesen werden. | 2 |
| G-B3-L67-G2S | Konjunktiv im Hauptsatz: Überlegung (Deliberativ) | 8 | 3 | 2 | 2 | Lehrplan Kl. 8; Deliberativ wird im Deutschen mit sollen wiedergegeben, selten, aber geforderter Stoff. | 2 |
| G-B3-L67-GESCHAFFT | Geschafft! – Funktionen des Konjunktivs im Hauptsatz | 8 | 3 | 2 | 2 | Ueberblick; die Einzelschritte (Wunsch, Potentialis, Deliberativ, Aufforderung) sind ueberwiegend Stufe 2, kein eigener Kernstoff. | 2 |
| G-B1-L02-G+S | Substantiv: Die Apposition | 6 | 1 | 2 | 2 | Apposition ist einfach und gut erkennbar; die hohe Voraussetzungszahl (77) ueberzeichnet ihre Rolle. | 2 |
| G-B1-L22-G1F | Verb: Plusquamperfekt | 6 | 2 | 1 | 1 | Plusquamperfekt ist eine der sechs Haupttempora, 14 Textvorkommen, Voraussetzung fuer Konj. Plusquamperfekt. | 1 |
| G-B1-L22-G1S | Verwendung des Plusquamperfekts | - | 2 | 1 | 2 | Verwendung (Vorzeitigkeit in der Vergangenheit) ist im Deutschen parallel und leicht zu verstehen. | 2 |
| G-B2-L44-GESCHAFFT | Geschafft! Die beiden Partizipialkonstruktionen (PC und Abl. | 7 | 2 | 1 | 1 | Ueberblick; die Grundschritte PC (PPP) und Abl. abs. (L43) sind Stufe 1 bei Helfer und ChatGPT, der Ueberblick soll nicht darunter liegen. | 1 |
| G-B3-L57-G1S | Konjunktiv im Hauptsatz: Aufforderungen (Hortativ, Iussiv, P | 8 | 2 | 1 | 2 | Lehrplan Kl. 8, nur 5 Textvorkommen; Hortativ/Prohibitiv sind am Kontext meist erkennbar. | 2 |
| G-B3-L58-G1F | Verb: Deponentien der a-/e-Konjugation (Tempora mit dem Präs | 8 | 2 | 1 | 1 | Deponentien tragen viele Kernverben (loqui, uti, sequi, mori, nasci, pati); Formen mit Aktivbedeutung muessen sitzen. | 1 |
| G-B3-L58-G2F | Verb: Deponentien der a-/e-Konjugation (Tempora mit dem Perf | 8 | 2 | 1 | 1 | Perfekt der Deponentien (locutus sum) ist in den letzten Lektionen sehr haeufig (13 Textvorkommen). | 1 |
| G-B3-L59-G1F | Verb: Deponentien (i-/kons. Konjugation) | 8 | 2 | 1 | 1 | Gleiches Muster fuer i-/kons. Deponentien (sequi, loqui, uti, pati); Teil derselben Kernmenge. | 1 |
| G-B3-L59-G2F | Verb: Partizipien der Deponentien | 8 | 2 | 1 | 1 | Partizip der Deponentien (conatus, secutus) ist hochfrequent und kippt sonst die Rolle. | 1 |
| G-B3-L62-WHF | nd-Form: Gerundium | - | 1 | 2 | 2 | Wiederholung teilt das Gewicht des Erstaufbaus (Gerundium L55 = 2 bei beiden Lesern). | 2 |
| G-B3-L63-G1S | Gerundivum mit esse | 8 | 2 | 1 | 1 | Gerundivum mit esse (Notwendigkeit) ist ein Kennzeichen lateinischer Syntax und im Lehrplan Kl. 8 verlangt. | 1 |
| G-B1-L06-G1S | Dativ als Objekt | 6 | 2 | 1 | 1 | Dativ als Objekt ist Grundfunktion, 23 Textvorkommen; ohne ihn bleiben Rollen unklar. | 1 |
| G-B1-L08-G+F | Substantiv: Neutra der kons. Deklination | 6 | 2 | 1 | 1 | Lehrplan verlangt Bilden; Neutra (tempus, corpus, nomen) sind haeufig, Nom.=Akk. und Plural -a muessen sitzen. | 1 |
| G-B1-L10-G1F | Pronomen: Personalpronomina der 1. und 2. Person | 6 | 2 | 1 | 1 | ego, tu, nos, vos tragen jeden Dialog; Formen aller Kasus noetig. | 1 |
| G-B1-L11-G2F | Substantive und Adjektive auf -(e)r (o-Deklination) | 6 | 1 | 2 | 2 | puer/ager/liber-Gruppe ist eine abgegrenzte Sondergruppe, Bilden gefordert; Kern ist die o-Deklination selbst. | 2 |
| G-B1-L14-G2F | Verb: Sonderkonjugation der Verben velle, nōlle und mālle (P | 6 | 1 | 2 | 2 | Perfektstaemme von velle/nolle/malle sind regelmaessig; bei den Stammformen mitzulernen. | 2 |
| G-B1-L16-G2F | Verb: Sonderkonjugation der Verben esse, posse, velle, nōlle | 6 | 2 | 1 | 1 | erat und poterat sind Erzaehlformen in fast jedem Text; esse/posse sind Kernverben. | 1 |
| G-B1-L20-G1S | Verwendung des Possessivpronomens (mit Reflexivität) | 6 | 2 | 1 | 2 | suus gegen eius ist wichtig, aber haeufig am Kontext zu klaeren; Hauptlast tragen die reflexiven Formen. | 2 |
| G-B1-L20-G2F | Pronomen: Reflexives Personalpronomen der 3. Person | 6 | 2 | 1 | 1 | se/sibi/suus-Formen kommen in allen Satzarten vor (AcI, Nebensaetze). | 1 |
| G-B1-L20-G2S | Verwendung des reflexiven Personalpronomens | 6 | 2 | 1 | 1 | Der Rueckbezug auf das Subjekt entscheidet ueber Personenzuordnung in vielen Satzarten. | 1 |
| G-B1-L20-G3S | Reflexivität im AcI | 6 | 2 | 1 | 1 | 49 Textvorkommen; Reflexivitaet im AcI ist eine der haeufigsten Fehlerquellen. | 1 |
| G-B1-L21-G1F | Verb: Sonderkonjugation des Verbs īre (Tempora mit dem Präse | 6 | 2 | 1 | 1 | ire ist Kernverb und Basis zahlreicher Komposita (abire, exire, redire, transire). | 1 |
| G-B2-L27-G1Sb | Angabe des Urhebers | - | 2 | 1 | 2 | a/ab + Ablativ bei Personen ist durch die bekannte Praeposition erkennbar; wichtig, aber kein Kern. | 2 |
| G-B2-L31-G1F | Verb: Infinitiv Perfekt Passiv | 7 | 2 | 1 | 1 | 34 Textvorkommen; Infinitiv Perfekt Passiv ist Teil jedes vorzeitigen passiven AcI. | 1 |
| G-B2-L31-G1S | Der Infinitiv Passiv im AcI | 7 | 2 | 1 | 1 | 34 Textvorkommen; passiver Infinitiv im AcI darf nicht als Taeter gelesen werden. | 1 |
| G-B2-L33-G1F | Partizip Präsens Aktiv (Partizip der Gleichzeitigkeit) | 7 | 2 | 1 | 1 | PPA ist Basis des gleichzeitigen PC, 17 Textvorkommen; Form muss sicher erkannt werden. | 1 |
| G-B2-L33-G1S | Verwendung des PPA als PC: Attribut | 7 | 2 | 1 | 2 | Attributiver Gebrauch ist unproblematisch, ueber die Kongruenz erschliessbar. | 2 |
| G-B2-L33-G2S | Verwendung des PPA als PC: Adverbiale (Sinnrichtungen) | 7 | 2 | 1 | 1 | Adverbiale Sinnrichtungen des PC sind Kern der Satzerschliessung (14 Textvorkommen). | 1 |
| G-B2-L37-G1S | Adverbialsätze (temporal): cum | 7 | 2 | 1 | 2 | cum temporale mit Indikativ ist einfach; die eigentliche Schwierigkeit liegt bei cum + Konjunktiv und der Wortart. | 2 |
| G-B2-L37-G2S | Adverbialsätze mit quod (kausales quod: 'weil'; faktisches q | - | 2 | 1 | 2 | quod kausal gegen quod faktisch ist wichtig, aber an Wenigem zu klaeren. | 2 |
| G-B2-L39-G2S | cum als Präposition und Subjunktion | 7 | 2 | 1 | 1 | 31 Textvorkommen; Wortart und Satzgrenze bei cum entscheiden jede Satzanalyse. | 1 |
| G-B2-L43-WHS | Partizip als PC | - | 2 | 1 | 1 | PC gehoert zu den haeufigsten Konstruktionen; Wiederholung teilt dieses Gewicht. | 1 |
| G-B2-L45-G1S | Verb: Konjunktiv Präsens | - | 2 | 1 | 1 | 26 Textvorkommen; Konjunktiv ist Voraussetzung fuer fast alle Nebensatzarten der Baende 2 und 3. | 1 |
| G-B2-L47-G2S | Konjunktiv im Nebensatz: Indirekte Fragesätze | 7 | 2 | 1 | 1 | 24 Textvorkommen; indirekte Fragesaetze sind fuer Lehrbuchtexte unverzichtbar. | 1 |
| G-B3-L51-G1F | Adjektiv: Steigerung (Komparation) | 8 | 2 | 1 | 2 | Regelmaessige Bildung, Lehrplan Kl. 8; Formen gut erschliessbar, unregelmaessige Faelle separat. | 2 |
| G-B3-L51-G1S | Verwendung der Komparationsformen | - | 2 | 1 | 2 | Verwendung des Komparativs/Superlativs ist an Form und Kontext erkennbar. | 2 |
| G-B3-L53-WHF | Alle Partizipien im Überblick: Deklination und Zeitverhältni | - | 2 | 1 | 1 | Ueberblick ueber alle Partizipien; PPP ist 1, PPA nach meiner Wertung 1, PFA 2 - der Ueberblick traegt die Kernteile. | 1 |
| G-B3-L53-WHS | Partizipien: Funktionen und Übersetzungsmöglichkeiten | 8 | 2 | 1 | 1 | Ueberblick der Partizipfunktionen (PC, Abl. abs.), deren Grundschritte Stufe 1 sind. | 1 |
| G-B3-L54-G1S | Zeitverhältnis im AcI: Nachzeitigkeit | 8 | 2 | 1 | 2 | 16 Textvorkommen, aber Nachzeitigkeit ist die seltenste der drei AcI-Zeiten; wichtig, nicht Kern. | 2 |
| G-B3-L61-WHS | Funktionen des Genitivs und des Ablativs | - | 1 | 2 | 2 | Sammelueberblick; die Bezugsschritte (Genitiv- und Ablativfunktionen) sind ueberwiegend Stufe 2, nur die Grundfunktionen 1. | 2 |
| G-B3-L63-GESCHAFFT | Geschafft! – Funktionen des Dativs | 8 | 1 | 2 | 2 | Ueberblick; die Bezugsschritte (Dativfunktionen) sind ueberwiegend Stufe 2, nur Dativ als Objekt 1. | 2 |

### 2d. Fassung 2 der Grammatik

Regel wie bei den Wörtern. Für die 24 Zeilen mit gleicher Stufe (zwei Leser einig, `leser=2`, nicht strittig) und die 108 nicht aufgeführten Schritte gilt Helfer = ChatGPT; eine dritte Lesung fand dort nicht statt. Zielstufe: bei Abweichung die anspruchsvollere, `zielstufe_strittig=true`.

**Grammatik gesamt (205 Schritte)**

| Stufe | Fassung 1 | Fassung 2 |
|---|---|---|
| 1 (Kern) | 82 | 102 |
| 2 (wichtig) | 89 | 100 |
| 3 (Rand) | 34 | 3 |

**Band 1**

| Stufe | Fassung 1 | Fassung 2 |
|---|---|---|
| 1 (Kern) | 49 | 55 |
| 2 (wichtig) | 26 | 23 |
| 3 (Rand) | 3 | 0 |

**Band 2**

| Stufe | Fassung 1 | Fassung 2 |
|---|---|---|
| 1 (Kern) | 30 | 39 |
| 2 (wichtig) | 34 | 35 |
| 3 (Rand) | 13 | 3 |

**Band 3**

| Stufe | Fassung 1 | Fassung 2 |
|---|---|---|
| 1 (Kern) | 3 | 8 |
| 2 (wichtig) | 29 | 42 |
| 3 (Rand) | 18 | 0 |

**Strittig (Stufe):** 73; **Zielstufe strittig:** 53 (von 97 Zeilen); **Stufenwechsel gegenüber Fassung 1:** 62 ({'1->2': 6, '2->1': 25, '3->1': 1, '3->2': 30}). Zielstufe Fassung 2: {'aktiv bilden': 67, 'sicher erkennen und übersetzen': 138} (Helferdatei: {'aktiv bilden': 41, 'sicher erkennen und übersetzen': 130, 'nur erkennen': 34}).

**Einschätzung:** Das Ergebnis verschiebt die Grammatik deutlich nach oben (Stufe 1: 82 → 102; Stufe 3: 34 → 3). Der Hauptgrund ist der Maßstab „Lehrplan Klasse 6–8“: Beide Leser und ich lassen keinen Lehrplanschritt als Rand stehen. Verbleibende Stufe 3: Numeralia 11–2000 (G-B2-L29-G2F), Imperativ von dīcere/dūcere/facere/ferre (G-B2-L49-G2F), Adjektive mit Genitiv (G-B2-L46-G2S). Die 108 ungelesenen Schritte sind unverändert; das Ergebnis hängt daher stark an meinem Einzelurteil bei den 73 strittigen Schritten.

**Alle Stufenwechsel (Fassung 1 → 2):**

| g_id | Titel | Fassung 1 | ChatGPT | Helfer 3 | Fassung 2 |
|---|---|---|---|---|---|
| G-B1-L02-G+S | Substantiv: Die Apposition | 1 | 2 | 2 | 2 |
| G-B1-L06-G1S | Dativ als Objekt | 2 | 1 | 1 | 1 |
| G-B1-L08-G+F | Substantiv: Neutra der kons. Deklination | 2 | 1 | 1 | 1 |
| G-B1-L10-G1F | Pronomen: Personalpronomina der 1. und 2. Person | 2 | 1 | 1 | 1 |
| G-B1-L11-G2F | Substantive und Adjektive auf -(e)r (o-Deklination) | 1 | 2 | 2 | 2 |
| G-B1-L14-G2F | Verb: Sonderkonjugation der Verben velle, nōlle und mālle (Perfekt) | 1 | 2 | 2 | 2 |
| G-B1-L16-G2F | Verb: Sonderkonjugation der Verben esse, posse, velle, nōlle und mālle | 2 | 1 | 1 | 1 |
| G-B1-L18-G2S | Akkusativ der zeitlichen Ausdehnung | 3 | 2 | 2 | 2 |
| G-B1-L19-G2F | Numeralia 1–12 | 3 | 2 | 2 | 2 |
| G-B1-L20-G2F | Pronomen: Reflexives Personalpronomen der 3. Person | 2 | 1 | 1 | 1 |
| G-B1-L20-G2S | Verwendung des reflexiven Personalpronomens | 2 | 1 | 1 | 1 |
| G-B1-L20-G3S | Reflexivität im AcI | 2 | 1 | 1 | 1 |
| G-B1-L21-G1F | Verb: Sonderkonjugation des Verbs īre (Tempora mit dem Präsensstamm) | 2 | 1 | 1 | 1 |
| G-B1-L22-G1F | Verb: Plusquamperfekt | 2 | 1 | 1 | 1 |
| G-B1-L24-G2S | Verwendung des Futur II | 3 | 2 | 2 | 2 |
| G-B2-L31-G1F | Verb: Infinitiv Perfekt Passiv | 2 | 1 | 1 | 1 |
| G-B2-L31-G1S | Der Infinitiv Passiv im AcI | 2 | 1 | 1 | 1 |
| G-B2-L33-G1F | Partizip Präsens Aktiv (Partizip der Gleichzeitigkeit) | 2 | 1 | 1 | 1 |
| G-B2-L33-G2S | Verwendung des PPA als PC: Adverbiale (Sinnrichtungen) | 2 | 1 | 1 | 1 |
| G-B2-L35-GS | Subjekts- und Objektsgenitiv (Genitivus subiectivus und obiectivus) | 3 | 2 | 2 | 2 |
| G-B2-L36-G1S | Irrealis der Gegenwart | 3 | 1 | 2 | 2 |
| G-B2-L36-G2S | Irrealis der Vergangenheit | 3 | 1 | 2 | 2 |
| G-B2-L38-G2S | Konjunktiv im Nebensatz: Nebensätze mit nē nach Ausdrücken des Fürchte | 3 | 2 | 2 | 2 |
| G-B2-L39-G2S | cum als Präposition und Subjunktion | 2 | 1 | 1 | 1 |
| G-B2-L40-G2S | Doppelter Akkusativ und doppelter Nominativ | 3 | 2 | 2 | 2 |
| G-B2-L41-G2S | Ortsangaben: Ablativ und Akkusativ | 3 | 2 | 2 | 2 |
| G-B2-L42-G1S | Dativ des Vorteils (Dativus commodi) | 3 | 2 | 2 | 2 |
| G-B2-L42-G2S | Dativ des Zwecks (Dativus finalis) | 3 | 2 | 2 | 2 |
| G-B2-L42-G3S | Verben mit Dativ und Akkusativ | 3 | 1 | 2 | 2 |
| G-B2-L43-WHS | Partizip als PC | 2 | 1 | 1 | 1 |
| G-B2-L44-GESCHAFFT | Geschafft! Die beiden Partizipialkonstruktionen (PC und Abl. abs.) | 2 | 1 | 1 | 1 |
| G-B2-L45-G1S | Verb: Konjunktiv Präsens | 2 | 1 | 1 | 1 |
| G-B2-L46-G1F | Pronomen: Demonstrativpronomen iste, ista, istud | 3 | 2 | 2 | 2 |
| G-B2-L47-G2S | Konjunktiv im Nebensatz: Indirekte Fragesätze | 2 | 1 | 1 | 1 |
| G-B3-L52-G2S | Ablativ des Vergleichs (Ablativus comparationis) | 3 | 2 | 2 | 2 |
| G-B3-L53-GS-F | Partizip Futur Aktiv (Partizip der Nachzeitigkeit) / Bildung des PFA | 3 | 2 | 2 | 2 |
| G-B3-L53-WHF | Alle Partizipien im Überblick: Deklination und Zeitverhältnis | 2 | 1 | 1 | 1 |
| G-B3-L53-WHS | Partizipien: Funktionen und Übersetzungsmöglichkeiten | 2 | 1 | 1 | 1 |
| G-B3-L54-G1F | Verb: Infinitiv Futur Aktiv | 3 | 2 | 2 | 2 |
| G-B3-L54-G2F | Verb: PFA mit einer Form von esse | 3 | 2 | 2 | 2 |
| G-B3-L54-G3S | Konjunktiv im Nebensatz: Nachzeitigkeit | 3 | 2 | 2 | 2 |
| G-B3-L56-G1S | Konjunktiv im Hauptsatz: Unerfüllbarer Wunsch (Optativ) | 3 | 2 | 2 | 2 |
| G-B3-L56-G2S | Konjunktiv im Hauptsatz: Erfüllbarer Wunsch (Optativ) | 3 | 2 | 2 | 2 |
| G-B3-L58-G1F | Verb: Deponentien der a-/e-Konjugation (Tempora mit dem Präsensstamm) | 2 | 1 | 1 | 1 |
| G-B3-L58-G2F | Verb: Deponentien der a-/e-Konjugation (Tempora mit dem Perfektstamm) | 2 | 1 | 1 | 1 |
| G-B3-L59-G1F | Verb: Deponentien (i-/kons. Konjugation) | 2 | 1 | 1 | 1 |
| G-B3-L59-G2F | Verb: Partizipien der Deponentien | 2 | 1 | 1 | 1 |
| G-B3-L60-G1F | Verb: Semideponentien | 3 | 2 | 2 | 2 |
| G-B3-L61-WHS | Funktionen des Genitivs und des Ablativs | 1 | 2 | 2 | 2 |
| G-B3-L61-G1S | Genitiv und Ablativ der Eigenschaft (Genitivus/Ablativus qualitatis) | 3 | 2 | 2 | 2 |
| G-B3-L62-WHF | nd-Form: Gerundium | 1 | 2 | 2 | 2 |
| G-B3-L63-G1S | Gerundivum mit esse | 2 | 1 | 1 | 1 |
| G-B3-L63-GESCHAFFT | Geschafft! – Funktionen des Dativs | 1 | 2 | 2 | 2 |
| G-B3-L64-G1F | Verb: Sonderkonjugation des Verbs fierī | 3 | 1 | 1 | 1 |
| G-B3-L64-G1S | Verwendung des unpersönlichen fit | 3 | 2 | 2 | 2 |
| G-B3-L64-G2S | Korrelativa | 3 | 2 | 2 | 2 |
| G-B3-L65-G1F | Verb: Perfektpräsentien | 3 | 2 | 2 | 2 |
| G-B3-L65-G2S | NcI (Nominativus cum Infinitivo) | 3 | 2 | 2 | 2 |
| G-B3-L66-G1F | Pronomen: Relativpronomina quisquis, quidquid und quīcumque, quaecumqu | 3 | 2 | 2 | 2 |
| G-B3-L67-G1S | Konjunktiv im Hauptsatz: Möglichkeit (Potentialis) | 3 | 2 | 2 | 2 |
| G-B3-L67-G2S | Konjunktiv im Hauptsatz: Überlegung (Deliberativ) | 3 | 2 | 2 | 2 |
| G-B3-L67-GESCHAFFT | Geschafft! – Funktionen des Konjunktivs im Hauptsatz | 3 | 2 | 2 | 2 |

## 3. Englisch, Fassung 2

### 3a. Ausgangsvorschläge und Beanstandungen

**Fakt:** 828 Vorschläge (Quelle DCC Latin Core Vocabulary, CC BY-SA 3.0 laut Dateiangabe) sind übernommen (Feld `englisch_dcc`); bei den 143 Beanstandungen steht ChatGPTs „bessere Entsprechung“ in `englisch_chatgpt`, mein Urteil in `urteil_helfer3`/`englisch_helfer3`. Form von `englisch_v2`: Kleinschreibung, Verben mit „to“, Substantive ohne Artikel; **Semikolon** trennt Bedeutungen in der Reihenfolge der deutschen Buchbedeutungen, **Komma** trennt Synonyme derselben Bedeutung, höchstens drei. Rein formale Anpassungen (to, Semikolon, Kleinschreibung) zählen als „übernehmen“.

### 3b. Die 143 Beanstandungen, dritte Lesung

Urteil: **übernehmen** (ChatGPT-Ersatz, ggf. nur Form angepasst) / **ändern** / **unklar**.

| # | lemma_id | Grundform | deutsch | DCC | ChatGPT-Ersatz (Problem) | Urteil | englisch_v2 | Grund / Status |
|---|---|---|---|---|---|---|---|---|
| 1 | L-servus | servus | der Diener, der Sklave | slave | servant, slave (Diener fehlt als erster Wert) | übernehmen | servant, slave | Diener als erster Wert, passt zu DE; zwei_leser_einig |
| 2 | L-domina | domina | die Herrin; die Hausherrin | household master, lord; mistress | mistress of household (Maskulinum beigemischt) | ändern | mistress; lady of the house | GPT-Ersatz "mistress of household" ist kein idiomatisches En; strittig |
| 3 | L-dominus | dominus | der Herr; der Hausherr | household master, lord; mistress | master of household (Femininum beigemischt) | ändern | master; master of the house | wie domina; strittig |
| 4 | L-negotium | negōtium | die Aufgabe; das Geschäft | business | task, business (Aufgabe fehlt) | übernehmen | task; business | Semikolon wie im Deutschen; zwei_leser_einig |
| 5 | L-amicus | amīcus | der Freund | friendly; (as subst.) friend | friend (Adjektiv vor Substantiv) | übernehmen | friend | Substantiv, passt; zwei_leser_einig |
| 6 | L-ubi-1 | ubī | wo? | where, when | where? (Frage nach dem Ort, nicht der Zeit) | übernehmen | where? | Fragewort; zwei_leser_einig |
| 7 | L-hic-1 | hīc | hier | here; hinc: from here | here (hinc ist eigener Richtungsbegriff) | übernehmen | here | passt; zwei_leser_einig |
| 8 | L-debere | dēbēre | müssen; schulden | owe, be obliged | must, owe (Pflicht als erster Buchsinn) | ändern | to have to; to owe | "must" ist kein Infinitiv; Pflicht zuerst wie im Buch; strittig |
| 9 | L-vinum | vīnum | der Wein | vine, wine | wine (vine wäre Weinstock) | übernehmen | wine | vine waere Weinstock; zwei_leser_einig |
| 10 | L-parere-1 | pārēre | gehorchen, folgen | bring forth, give birth to; accomplish | obey (Mit parĕre verwechselt) | übernehmen | to obey | Homonym parere-2 getrennt; zwei_leser_einig |
| 11 | L-num | num | etwa?; ob | interrogative particle implying negative | surely not? / whether (Indirektes ob fehlt) | übernehmen | surely not?; whether | beide Buchsinne; zwei_leser_einig |
| 12 | L-monere | monēre | (er)mahnen, erinnern | warn, advise | admonish, remind (Erinnern fehlt, advise verschiebt Sinn) | ändern | to warn, admonish; to remind | warn ist der Hauptsinn, Erinnern ergaenzt; strittig |
| 13 | L-dea | dea | die Göttin | god; goddess | goddess (Gemeinsame Geschlechtsglosse) | übernehmen | goddess | passt; zwei_leser_einig |
| 14 | L-deus | deus | der Gott | god; goddess | god (Gemeinsame Geschlechtsglosse) | übernehmen | god | passt; zwei_leser_einig |
| 15 | L-colere | colere | bebauen, pflegen; verehren | inhabit, cultivate | cultivate, tend, worship (inhabit verdrängt Pflege und Kult) | übernehmen | to cultivate, tend; to worship | bebauen/pflegen; verehren in DE-Reihenfolge; zwei_leser_einig |
| 16 | L-filius | fīlius | der Sohn | daughter; son | son (Tochter vor Sohn) | übernehmen | son | passt; zwei_leser_einig |
| 17 | L-studere | studēre | sich bemühen, (tun) wollen; sich (wissenschaf | be eager, be zealous, care for (+ dat.) | strive, study (care for kann Pflege nahelegen) | übernehmen | to strive; to study | passt zu DE; zwei_leser_einig |
| 18 | L-petere | petere | (er)bitten; verlangen, streben nach, erreiche | seek, aim at | request, seek, attack (Bitte fehlt als zentraler Sinn) | ändern | to request; to seek; to attack | drei Entsprechungen in DE-Reihenfolge; strittig |
| 19 | L-afficere | afficere | versehen (mit); versehen mit | affect, visit with (+ abl.) | provide with (affect ist zu unspezifisch) | übernehmen | to provide with | passt zu DE versehen mit; zwei_leser_einig |
| 20 | L-cum-1 | cum | (zusammen) mit | with (prep. + abl.); when, since, althou | with (Separate Konjunktion vermischt) | übernehmen | with | nur Praeposition; zwei_leser_einig |
| 21 | L-amittere | āmittere | verlieren | let go, send away | lose (Verlust fehlt) | übernehmen | to lose | passt; zwei_leser_einig |
| 22 | L-studium | studium | die Bemühung, das Streben; die (wissenschaftl | eagerness, zeal | effort, study (Eifer statt Bemühung und Studium) | übernehmen | effort; study | passt; zwei_leser_einig |
| 23 | L-convenire | convenīre | passen; zusammenkommen; treffen | assemble, meet; agree | fit, meet (Passen fehlt) | ändern | to fit; to come together, meet | Passen, Zusammenkommen, Treffen; strittig |
| 24 | L-parentes | parentēs | die Eltern | parent | parents (Numerus falsch) | übernehmen | parents | Plural; zwei_leser_einig |
| 25 | L-nos | nōs | Nom. wir; Akk. uns | we | we, us (Objektform fehlt) | übernehmen | we; us | Nom. und Akk.; zwei_leser_einig |
| 26 | L-is | is | dieser; der(jenige); er | he, she, it | this one, he (Demonstrativer Leitwert fehlt) | ändern | this one, that one; he, she, it | Demonstrativum vor Personalpronomen wie im Buch; strittig |
| 27 | L-ut-1 | ut | wie | as (+ indic.); so that, with the result  | as, like (Hier Vergleich, andere Subjunktion separ) | übernehmen | as, like | Vergleichs-ut; zwei_leser_einig |
| 28 | L-gratia | grātia | der Dank; die Anmut | favor, influence, gratitude | gratitude, grace (Dank nachrangig, Anmut fehlt) | übernehmen | gratitude; grace | passt; zwei_leser_einig |
| 29 | L-diligere | dīligere | lieben, (sehr) schätzen | choose, cherish, love | love, cherish (choose lenkt vom Buchsinn weg) | übernehmen | to love, cherish | passt; zwei_leser_einig |
| 30 | L-puer | puer | der Junge, der Bub | boy; slave | boy (Sklave hier nicht Buchsinn) | übernehmen | boy | passt; zwei_leser_einig |
| 31 | L-magister | magister | der Lehrer | master, chief | teacher (Schulrolle unklar) | übernehmen | teacher | passt; zwei_leser_einig |
| 32 | L-cognoscere | cōgnōscere | kennenlernen, erkennen; erfahren; kennenlerne | learn, understand | recognize, learn, know (Kennenlernen und Perfektwert unscharf) | ändern | to get to know, recognize; to learn; (perf.) to know | Perfektwert ausdruecklich; strittig |
| 33 | L-multi | multī | viele | much, many; multō, by far | many (Plural mit Singular und Adverb vermischt) | übernehmen | many | passt; zwei_leser_einig |
| 34 | L-componere | compōnere | zusammenstellen; verfassen; ordnen | build, construct, arrange | assemble, compose, arrange (Verfassen fehlt, Bauen zu konkret) | übernehmen | to assemble; to compose; to arrange | alle drei DE-Sinne; zwei_leser_einig |
| 35 | L-pergere | pergere | fortsetzen (zu tun), weitermachen; aufbrechen | continue, proceed; awaken | continue, set off (awaken gehört nicht zum Buchsinn) | übernehmen | to continue; to set off | passt; zwei_leser_einig |
| 36 | L-quam | quam | als; wie, als (bei Vergleichen) | how?; (after comparative) than | than, as (Vergleich statt Frage) | übernehmen | than; as | passt; zwei_leser_einig |
| 37 | L-sustinere | sustinēre | aushalten, ertragen | hold up, sustain | endure, withstand (aushalten unklar) | übernehmen | to endure, withstand | passt; zwei_leser_einig |
| 38 | L-instituere | īnstituere | unterrichten; einführen; errichten | undertake; equip | teach, introduce, establish (Buchsinne verfehlt) | übernehmen | to teach; to introduce; to establish | passt; zwei_leser_einig |
| 39 | L-condere | condere | gründen; bestatten | build, found; store up; hide, conceal | found, bury (Verbergen statt bestatten) | übernehmen | to found; to bury | passt; zwei_leser_einig |
| 40 | L-consistere | cōnsistere | stehen bleiben; sich aufstellen | take position; consist in, be composed o | stop, take position (Anhalten fehlt, bestehen aus sachfremd) | übernehmen | to stop; to take position | passt; zwei_leser_einig |
| 41 | L-inferi | īnferī | die (Bewohner der) Unterwelt | low; īnferior: lower; īnfimus or īmus: l | underworld inhabitants (Adjektiv statt substantiviertem Plural) | unklar | the underworld, its inhabitants | Plural-Substantiv; Buch nennt Unterwelt bzw. Bewohner, engli; unklar |
| 42 | L-voluntas | voluntās | der Wille | wish, desire | will, intention (Wunsch statt Wille) | übernehmen | will, intention | passt; zwei_leser_einig |
| 43 | L-tectum | tēctum | das Haus | roof; building, house | house (Dach statt Buchleitwert) | übernehmen | house | Buchsinn Haus; zwei_leser_einig |
| 44 | L-alere | alere | aufziehen, (er)nähren | nourish | raise, feed (Aufziehen fehlt) | übernehmen | to raise; to feed | passt; zwei_leser_einig |
| 45 | L-rapere | rapere | rauben | seize, tear away | steal, snatch (Raub nur angedeutet) | ändern | to rob; to snatch | steal waere furari, rapere ist rauben/raffen; strittig |
| 46 | L-negare | negāre | leugnen; (m. AcI) sagen, dass nicht | deny, refuse | deny, say not (refuse statt verneinter Aussage) | ändern | to deny; to say that ... not | zweiter Buchsinn praezisiert; strittig |
| 47 | L-iuvenis | iuvenis | der junge Mann | youth | young man (youth auch Lebensphase) | übernehmen | young man | passt; zwei_leser_einig |
| 48 | L-socius | socius | der Gefährte, der Kamerad; der Bundesgenosse | friendly, allied; socius -ī m.: partner, | companion, ally (Adjektiv statt Personenbezeichnung) | übernehmen | companion; ally | passt; zwei_leser_einig |
| 49 | L-saeculum | saeculum | das Jahrhundert; das Zeitalter | generation, age, century | century, age (generation überlagert Jahrhundert) | übernehmen | century; age | passt; zwei_leser_einig |
| 50 | L-quidem | quidem | zwar, freilich | certainly, at least | admittedly, indeed (Einräumendes zwar fehlt) | übernehmen | admittedly; indeed | zwar/freilich; zwei_leser_einig |
| 51 | L-tollere | tollere | hochheben, aufheben; beseitigen, wegnehmen | raise up, destroy | raise, remove (destroy zu stark für wegnehmen) | übernehmen | to raise; to remove | passt; zwei_leser_einig |
| 52 | L-fatum | fātum | das Schicksal; das Verhängnis | fate; death | fate, doom (Tod zu eng für Verhängnis) | übernehmen | fate; doom | passt; zwei_leser_einig |
| 53 | L-valere | valēre | gesund sein; vermögen; Einfluss haben | be strong, excel, be valid, prevail; val | be well, can (Gesundheit fehlt) | ändern | to be well; to be able; to have influence | Einfluss haben fehlte bei GPT; strittig |
| 54 | L-necesse-est | necesse est | es ist nötig | necessary | it is necessary (Prädikat statt isoliertem Adjektiv) | übernehmen | it is necessary | Formel; zwei_leser_einig |
| 55 | L-ars | ars | die Kunst; die Fertigkeit, die Geschicklichke | skill | art, skill (Kunst fehlt) | übernehmen | art; skill | passt; zwei_leser_einig |
| 56 | L-quo-1 | quō | wohin?; dorthin (rel. Satzanschluss) | for which reason; to or in what place; t | where to? (Richtung statt Begründung) | unklar | where to?; to that place | relativer Anschluss "dorthin" ohne Beispielsatz nicht sicher; unklar |
| 57 | L-errare | errāre | sich irren, (umher)irren | go astray, wander | err, wander (Sachlicher Irrtum fehlt) | ändern | to be mistaken; to wander | "err" ist fuer Kinder wenig gelaeufig; strittig |
| 58 | L-quamquam | quamquam | obwohl | however, although | although (however als selbständiges jedoch irrefüh) | übernehmen | although | passt; zwei_leser_einig |
| 59 | L-hostis | hostis | der (Landes-)Feind, die (Landes-)Feindin | stranger, enemy | enemy (stranger ist kein Buchwert) | übernehmen | enemy | passt; zwei_leser_einig |
| 60 | L-brevis | brevis | kurz | short, shallow, brief | short, brief (shallow sachfremd) | übernehmen | short, brief | passt; zwei_leser_einig |
| 61 | L-fama | fāma | das Gerücht; der (gute oder schlechte) Ruf | rumor, fame | rumor, reputation (fame deckt schlechten Ruf schlecht ab) | übernehmen | rumor; reputation | passt; zwei_leser_einig |
| 62 | L-tempestas | tempestās | das Unwetter, das Gewitter | period of time, season; bad weather, sto | storm, thunderstorm (Zeitspanne und Jahreszeit überlagern Wet) | übernehmen | storm, thunderstorm | passt; zwei_leser_einig |
| 63 | L-filia | fīlia | die Tochter | daughter; son | daughter (Sohn beigemischt) | übernehmen | daughter | passt; zwei_leser_einig |
| 64 | L-promittere | prōmittere | versprechen | send forth, offer | promise (Versprechen fehlt ganz) | übernehmen | to promise | passt; zwei_leser_einig |
| 65 | L-modo | modo | nur; eben noch, gerade | just, just now; modo ... modo: now ... n | only, just now (nur nicht eindeutig) | übernehmen | only; just now | passt; zwei_leser_einig |
| 66 | L-alter | alter | der eine (von beiden); der andere | other of two | one / the other (Erstes Glied der Paarung fehlt) | ändern | the one (of two); the other | Paarung ausdruecklich; strittig |
| 67 | L-castra | castra | das Lager, das Kriegslager | fortress, (regularly plural, castra camp | military camp (Singularsinn fortress vor Lager) | ändern | camp, military camp | camp als Leitwert, Plural lat.; strittig |
| 68 | L-pugna | pūgna | der Kampf, die Schlacht | fist-fight; battle | fight, battle (Faustkampf zu eng) | übernehmen | fight, battle | passt; zwei_leser_einig |
| 69 | L-fuga | fuga | die Flucht | flight, route | flight, escape (route wäre Strecke) | übernehmen | flight, escape | passt; zwei_leser_einig |
| 70 | L-consilium | cōnsilium | der Rat, der Ratschlag; der Plan; der Beschlu | plan; council, group of advisors | advice, plan, decision (Rat als Gremium statt Ratschlag) | übernehmen | advice; plan; decision | passt; zwei_leser_einig |
| 71 | L-portare | portāre | tragen; bringen | carry a load | carry, bring (Last nicht vorausgesetzt) | übernehmen | to carry; to bring | passt; zwei_leser_einig |
| 72 | L-agmen | agmen | der Heereszug; die Schar | line of march | marching column (Marschroute statt Personengruppe) | ändern | marching column; throng | Schar fehlte; strittig |
| 73 | L-exemplum | exemplum | das Beispiel; das Vorbild | example, sample, copy | example, model (Kopie statt Vorbild) | übernehmen | example; model | passt; zwei_leser_einig |
| 74 | L-legere | legere | lesen | gather, choose, read | read (Sammeln und Auswählen hier fremd) | übernehmen | to read | passt; zwei_leser_einig |
| 75 | L-carmen | carmen | das Lied; das Gedicht | song | song, poem (Gedicht als zweiter Hauptwert fehlt) | übernehmen | song; poem | passt; zwei_leser_einig |
| 76 | L-pro | prō | vor; für; statt, an Stelle von | for, on behalf of, in proportion to (+ab | before, for, instead of (Örtlicher Sinn und Stellvertretung fehle) | übernehmen | before; for; instead of | passt; zwei_leser_einig |
| 77 | L-victor | victor | der Sieger | conqueror | winner, victor (Eroberer enger als Sieger) | übernehmen | winner, victor | passt; zwei_leser_einig |
| 78 | L-furor | furor | der Wahnsinn, das Wüten, die Wut | rage, fury | madness, rage (Wahnsinn fehlt) | übernehmen | madness, rage | passt; zwei_leser_einig |
| 79 | L-praestare | praestāre | (m. Dat.) übertreffen (m. Abl. an); (m. Akk.) | excel, exhibit | surpass, provide (Objektbezug und Geben unklar) | ändern | to surpass; to show, provide | erweisen/geben genauer als provide allein; strittig |
| 80 | L-quando | quandō | wann? | when?; since; sī quandō: if ever | when? (Fragewort mit Konjunktion vermischt) | übernehmen | when? | Fragewort; zwei_leser_einig |
| 81 | L-cuncti | cunctī | alle | entire all together | all together (Formulierung ungrammatisch) | ändern | all, all together | Buch: alle; together nur als Zusatz; strittig |
| 82 | L-conficere | cōnficere | anfertigen, vollenden; aufbrauchen; erschöpfe | complete, accomplish; destroy, kill, con | make, finish, exhaust (Töten verdrängt Herstellen) | ändern | to make, complete; to use up; to exhaust | aufbrauchen als eigener Sinn; strittig |
| 83 | L-mora | mora | die Verzögerung; der Aufenthalt | delay, hindrance | delay, stay (Hindernis statt Aufenthalt) | übernehmen | delay; stay | passt; zwei_leser_einig |
| 84 | L-quiescere | quiēscere | ruhen, sich ausruhen | keep quiet; sleep | rest (Schweigen und Schlafen statt Ruhen) | übernehmen | to rest | passt; zwei_leser_einig |
| 85 | L-bos | bōs | das Rind; der Ochse, die Kuh | ox; gen. pl. boum | ox, cow (Nur männliches Tier) | übernehmen | ox, cow | passt; zwei_leser_einig |
| 86 | L-ut-2 | ut | dass; sodass; damit, um ... zu | as (+ indic.); so that, with the result  | that, so that (Vergleichs-ut mit Nebensatzeinleiter ver) | ändern | that; so that; in order to | um...zu fehlte; strittig |
| 87 | L-ne-2 | nē | dass nicht; damit nicht, um nicht ... zu; (na | lest, that not | lest / that (fear) (Nach Fürchten/Hindern kann die Negation ) | ändern | that not; so that not; (after fear) that | dass nicht, damit nicht, nach Fuerchten dass; strittig |
| 88 | L-solvere | solvere | lösen, auflösen | release, set sail | loosen, dissolve (Segeln statt Lösen) | übernehmen | to loosen; to dissolve | passt; zwei_leser_einig |
| 89 | L-barbarus | barbarus | fremd; barbarisch; Subst. der Barbar | foreigner, barbarian | foreign, barbaric (Adjektivischer Leitwert fehlt) | ändern | foreign; barbaric; (noun) barbarian | Substantiv ergaenzt; strittig |
| 90 | L-opus-est | opus est | (m. Dat.) es ist nötig (für jemanden); (m. Ab | work | it is necessary (Substantiv statt Bedarfsformel) | ändern | it is necessary; to need (something) | beide Konstruktionen; strittig |
| 91 | L-ipse | ipse | selbst; gerade; persönlich | him- her- itself | oneself (emphatic) (Betonung mit Reflexivum verwechselbar) | ändern | -self (emphatic); just; in person | drei Buchsinne; strittig |
| 92 | L-prodere | prōdere | verraten, preisgeben; überliefern | publish, hand down; give over, betray | betray, hand down (Verrat zu nachrangig) | übernehmen | to betray; to hand down | passt; zwei_leser_einig |
| 93 | L-impetus | impetus | der Schwung; der Angriff, der Ansturm | attack | momentum, attack (Schwung fehlt) | übernehmen | momentum; attack | passt; zwei_leser_einig |
| 94 | L-addere | addere | hinzufügen | give to | add (Hinzufügen fehlt) | übernehmen | to add | passt; zwei_leser_einig |
| 95 | L-salus | salūs | die Rettung; das Wohl(ergehen); der Gruß | health, safety | rescue, welfare, greeting (Rettung fehlt) | übernehmen | rescue; welfare; greeting | passt; zwei_leser_einig |
| 96 | L-crimen | crīmen | das Verbrechen; der Vorwurf; die Anklage | verdict, accusation | crime, accusation (Urteil statt Verbrechen) | ändern | crime; reproach, accusation | Vorwurf = reproach; strittig |
| 97 | L-vitium | vitium | der Fehler, das Laster, die schlechte Eigensc | flaw, fault, crime | fault, vice (Verbrechen statt Laster) | übernehmen | fault, vice | passt; zwei_leser_einig |
| 98 | L-quare | quārē | weswegen?; deswegen (rel. Satzanschluss) | how? why? | why? / therefore (how statt folgerndem Anschluss) | übernehmen | why?; therefore | passt; zwei_leser_einig |
| 99 | L-classis | classis | die Flotte; die Abteilung | class, division, fleet | fleet, division (class vor Flotte missverständlich) | übernehmen | fleet; division | passt; zwei_leser_einig |
| 100 | L-res-gestae | rēs gestae | die Taten; die Geschichte | thing (rēs pūblica, commonwealth; rēs fa | deeds, history (Nur rēs ausgewertet) | übernehmen | deeds; history | passt; zwei_leser_einig |
| 101 | L-accidere | accidere | geschehen, sich ereignen; zustoßen | fall; happen | happen, befall (fall lenkt vom Ereignis ab) | übernehmen | to happen; to befall | passt; zwei_leser_einig |
| 102 | L-corrumpere | corrumpere | verderben; bestechen | break up, destroy, ruin | corrupt, bribe (Bestechung fehlt) | ändern | to spoil, corrupt; to bribe | verderben als Hauptsinn; strittig |
| 103 | L-aedis | aedis | der Tempel; Pl. das Haus | building; (pl.) house | temple, house (pl.) (building zu allgemein für Tempel) | übernehmen | temple; (pl.) house | passt; zwei_leser_einig |
| 104 | L-liber-2 | līber | frei (von) | free; līberī (m. pl.): freeborn children | free (Kinder sind separater Pluraleintrag) | übernehmen | free | passt; zwei_leser_einig |
| 105 | L-contingere | contingere | berühren; gelingen | touch, be contiguous to | touch, succeed (Nachbarschaft statt Gelingen) | übernehmen | to touch; to succeed | passt; zwei_leser_einig |
| 106 | L-inferre | īnferre | hineintragen; einflößen | bring upon, against; bellum īnferre: mak | carry in, instill (Kriegswendung statt Buchsinn) | übernehmen | to carry in; to instill | passt; zwei_leser_einig |
| 107 | L-sinus | sinus | der Bogen; die Bucht; die Brust | fold of a garment; lap, bay, gulf | curve, bay, chest (Kleiderfalte statt Bogen und Brust) | übernehmen | curve; bay; chest | passt; zwei_leser_einig |
| 108 | L-felix | fēlīx | glücklich; erfolgreich | lucky | happy, successful (lucky nur Glück haben) | ändern | happy, lucky; successful | lucky ist Hauptsinn von felix; strittig |
| 109 | L-probare | probāre | billigen, gutheißen; prüfen | approve, prove; convince one (dat.) of a | approve, test (Beweisen statt Prüfen) | übernehmen | to approve; to test | passt; zwei_leser_einig |
| 110 | L-usus | ūsus | der Gebrauch, der Nutzen | use, experience | use, benefit (Erfahrung statt Nutzen) | übernehmen | use, benefit | passt; zwei_leser_einig |
| 111 | L-initium | initium | der Eingang; der Anfang | beginning | entrance, beginning (Eingang fehlt) | übernehmen | entrance; beginning | passt zu DE; zwei_leser_einig |
| 112 | L-post-2 | post | später | after (adv. and prep. +acc.) | later, afterwards (Präposition überlagert selbständiges Adv) | übernehmen | later, afterwards | passt; zwei_leser_einig |
| 113 | L-eo | eō | deswegen; dorthin | (adv.) there, to that place | therefore, there (Kausaler Leitwert fehlt) | übernehmen | therefore; there | passt; zwei_leser_einig |
| 114 | L-regio | regiō | das Gebiet, die Gegend; die Richtung | boundary, region | region, direction (Grenze statt Gebiet und Richtung) | übernehmen | region; direction | passt; zwei_leser_einig |
| 115 | L-optare | optāre | wünschen | choose, select | wish (Auswahl statt Wunsch) | übernehmen | to wish | passt; zwei_leser_einig |
| 116 | L-existimare | exīstimāre | einschätzen, meinen | think, believe | assess, believe (Bewertung fehlt) | übernehmen | to assess; to believe | passt; zwei_leser_einig |
| 117 | L-natus | nātus | geboren; Subst. Sohn/Tochter | son | born, child (Geboren fehlt, Geschlecht eingeengt) | übernehmen | born; (noun) child | passt; zwei_leser_einig |
| 118 | L-continere | continēre | zusammenhalten; festhalten, im Zaum halten; e | contain, restrain | hold together, contain (Zusammenhalten fehlt) | ändern | to hold together; to hold back, restrain; to contain | drei DE-Sinne; strittig |
| 119 | L-aliquis | aliquis, aliquid | irgendjemand, irgendetwas; irgendein, irgende | some, any; si quis, si quid: anyone who, | someone, something, some (Indefinitpronomen mit Bedingung vermisch) | übernehmen | someone, something; some | passt; zwei_leser_einig |
| 120 | L-mirari | mīrārī | bewundern; sich wundern (über), staunen | wonder at, marvel at (+ acc.) | admire, marvel at (Bewunderung fehlt) | ändern | to admire; to be surprised (at), marvel | sich wundern = be surprised; strittig |
| 121 | L-oriri | orīrī | geboren werden, entstehen; aufgehen | arise, begin | be born, arise (Geburt fehlt) | ändern | to be born; to arise; to rise | aufgehen als eigener Sinn; strittig |
| 122 | L-vero | vērō | wirklich; aber | in fact, certainly, without doubt | indeed, but (Gegensatz fehlt) | übernehmen | indeed; but | passt; zwei_leser_einig |
| 123 | L-usque-ad | ūsque ad | bis nach, bis zu | up to; continuously | up to (Fortdauer statt fester Grenze) | übernehmen | up to | passt; zwei_leser_einig |
| 124 | L-deducere | dēdūcere | hinabführen, wegführen; geleiten | launch, lead away | lead down/away (launch statt Hinabführen) | ändern | to lead down, lead away; to escort | geleiten fehlte; strittig |
| 125 | L-audere | audēre | wagen | dare, be eager | dare (be eager kein Buchwert) | übernehmen | to dare | passt; zwei_leser_einig |
| 126 | L-tamquam | tamquam | wie, als ob | so as, just as | like, as if (so as suggeriert Zweck) | übernehmen | like; as if | passt; zwei_leser_einig |
| 127 | L-morari | morārī | aufhalten; sich aufhalten, verweilen; zögern | delay | delay, linger, hesitate (Nur Verzögerung, Verweilen fehlt) | übernehmen | to delay; to linger; to hesitate | passt; zwei_leser_einig |
| 128 | L-quin | quīn | dass | (adv.) indeed, in fact; (conjunction) so | that (Negatives Ergebnis statt Inhaltssatz) | übernehmen | that | Buchsinn dass; zwei_leser_einig |
| 129 | L-praecipere | praecipere | vorschreiben, lehren | anticipate, advise, warn | instruct, prescribe (Vorschrift und Lehre fehlen) | ändern | to prescribe; to teach | DE-Reihenfolge vorschreiben, lehren; strittig |
| 130 | L-merere | merēre | verdienen, erwerben, gewinnen | deserve, merit; serve as a soldier | earn, deserve (Militärdienst statt Erwerb) | übernehmen | to earn, deserve | passt; zwei_leser_einig |
| 131 | L-foedus | foedus | das Bündnis, der Vertrag | foul | alliance, treaty (Adjektiv statt Substantiv) | übernehmen | alliance, treaty | passt; zwei_leser_einig |
| 132 | L-certo | certō | sicher, gewiss | decide by contest; fight, compete, vie | certainly (Verb statt Adverb) | übernehmen | certainly | Adverb; zwei_leser_einig |
| 133 | L-fructus | frūctus | die Frucht; der Ertrag, der Gewinn | fruit, crops; enjoyment, delight | fruit, yield, profit (Genuss statt Gewinn) | übernehmen | fruit; yield, profit | passt; zwei_leser_einig |
| 134 | L-differre | differre | aufschieben, verschieben; sich unterscheiden | scatter; publish, divulge; differ; defer | postpone, differ (Fremde Bedeutungen im Vordergrund) | übernehmen | to postpone; to differ | passt; zwei_leser_einig |
| 135 | L-exigere | exigere | vollenden; einfordern, eintreiben | drive out; collect | complete, collect (Vertreiben statt Vollenden) | übernehmen | to complete; to collect | passt; zwei_leser_einig |
| 136 | L-sententia | sententia | der Satz; der Sinnspruch; die Meinung | opinion, judgment | sentence, maxim, opinion (Satz und Sinnspruch fehlen) | übernehmen | sentence; maxim; opinion | passt; zwei_leser_einig |
| 137 | L-quamvis | quamvīs | wenn auch; wenn auch noch so | however you like; although | although, however much (Belieben statt Einräumung) | übernehmen | although; however much | passt; zwei_leser_einig |
| 138 | L-sive-seu | sīve/seu | oder, beziehungsweise | whether; seu ... seu: whether ... or → s | or, alternatively (Einfaches oder fehlt) | übernehmen | or; alternatively | passt; zwei_leser_einig |
| 139 | L-frui | fruī | genießen | enjoy the produce of, profit by, use (+  | enjoy (Genuss unnötig auf Ertrag begrenzt) | übernehmen | to enjoy | passt; zwei_leser_einig |
| 140 | L-quisquam | quisquam | irgendjemand, irgendetwas | any (single) person, anyone at all | anyone, anything (Sachbezug fehlt) | übernehmen | anyone, anything | passt; zwei_leser_einig |
| 141 | L-quo-2 | quō | damit umso | for which reason; to or in what place; t | so that … more (Finaler Komparativanschluss fehlt) | ändern | so that ... the more | finaler Komparativanschluss; strittig |
| 142 | L-diversus | dīversus | entgegengesetzt; verschieden | different, diverse | opposite, different (Gegensatz fehlt) | übernehmen | opposite; different | passt; zwei_leser_einig |
| 143 | L-votum | vōtum | das Gelübde; das Gebet | solemn promise, vow; hope | vow, prayer (Hoffnung statt Gebet) | übernehmen | vow; prayer | passt; zwei_leser_einig |

**Fakt:** übernehmen 109, ändern 32, unklar 2. **Einschätzung:** ChatGPTs Beanstandungen sind überwiegend berechtigt (falsche Hauptbedeutung, Homonymvermischung, Mischglossen wie vine/wine, Femininum/Maskulinum bei dea/deus, domina/dominus, filius/filia). Meine Änderungen betreffen meist fehlende Buchbedeutungen im Ersatz (z. B. valēre „Einfluss haben“, agmen „Schar“), Infinitivform (dēbēre, „to have to“) und unidiomatische Ersatzwerte (domina, dominus, errāre).

### 3c. Die 444 neuen Vorschläge, dritte Lesung

**Fakt:** Alle 444 Zeilen wurden einzeln gegen `bedeutungen_gesamt` (erste Bedeutung = Hauptbedeutung), Wortart und Homonyme gelesen. Ergebnis: übernehmen 400, ändern 44. Die Änderungen sind überwiegend **ergänzte Buchbedeutungen** (ChatGPT gibt oft nur 1–2 Entsprechungen, wo das Buch 3 Bedeutungen führt), Reihenfolgekorrekturen und falsche Freunde (convincere ≠ convince, sollicitāre ≠ solicit, terribilis; grandis = groß). **Übernehmen** schließt Form ein: Verben erhalten „to“ (aus „dine“ wird „to dine“). Alle übrigen Zeilen: Urteil und Text je Lemma in `englisch_v2.json` (`urteil_helfer3`, `englisch_v2`).

Änderungen und offene Fälle:

| lemma_id | Grundform | deutsch | ChatGPT | Urteil | englisch_v2 | Grund |
|---|---|---|---|---|---|---|
| L-serva | serva | die Dienerin, die Sklavin | female servant, slave | ändern | maidservant, female slave | zwei DE-Bedeutungen, "female servant, slave" laesst offen, ob female fuer beide gilt |
| L-ludus | lūdus | das Spiel; die Schule; Pl. die (Zirkus-)Spiele | game, school | ändern | game; school; (pl.) public games | Reihenfolge und Plural wie im Buch |
| L-sollicitare | sollicitāre | beunruhigen, erregen | disturb, excite | ändern | to disturb, worry; to stir up | beunruhigen = worry |
| L-convincere | convincere | überführen | prove guilty | ändern | to convict, prove guilty | falscher Freund convince; ueberfuehren = convict |
| L-deponere | dēpōnere | ablegen, niederlegen | put down | ändern | to put down, lay aside | ablegen fehlte |
| L-immo | immō | im Gegenteil; ja sogar | on the contrary | ändern | on the contrary; even | ja sogar fehlte |
| L-praeterire | praeterīre | vorbeigehen; vergehen; übergehen | pass, skip | ändern | to go past; to pass away; to pass over | drei DE-Sinne |
| L-parere-2 | parĕre | zur Welt bringen, erzeugen; erwerben | give birth, produce | ändern | to give birth to; to produce; to acquire | erwerben fehlte |
| L-mandare | mandāre | übergeben, anvertrauen; auftragen | entrust, instruct | ändern | to entrust; to charge, order | uebergeben/anvertrauen vor auftragen |
| L-tacitus | tacitus | schweigend; still | silent | ändern | silent; quiet | zweiter DE-Wert |
| L-praeesse | praeesse | an der Spitze stehen, leiten | lead | ändern | to be in charge of, lead | Spitze stehen |
| L-animadvertere | animadvertere | wahrnehmen, bemerken; (in m. Akk.) vorgehen gegen, | notice, intervene | ändern | to notice; to take action (against) | vorgehen gegen, nicht intervene |
| L-plerique | plērīque | die meisten, sehr viele | most | ändern | most; very many | zweiter DE-Wert |
| L-grandis | grandis | groß; großartig; wichtig | great, important | ändern | large; magnificent; important | grandis ist gross, great zu unscharf |
| L-occidere-2 | occidere | untergehen; umkommen, sterben | set, perish | ändern | to set (sun); to perish, die | set allein mehrdeutig |
| L-temperare | temperāre | (m. Dat.) mäßigen; schonen; (m. Akk.) mischen; ord | moderate, spare, mix | ändern | to moderate, spare; to mix; to refrain from | Hauptsinne mit Rektion |
| L-impellere | impellere | in Bewegung setzen; antreiben, veranlassen | drive, prompt | ändern | to set in motion, drive; to prompt | erster Buchsinn |
| L-repellere | repellere | zurückstoßen, abwehren, zurückweisen | repel, reject | ändern | to push back, repel; to reject | zurueckstossen zuerst |
| L-sponte-mea | sponte meā | von selbst, freiwillig, auf eigenen Entschluss | voluntarily | ändern | of my own accord, voluntarily | Idiom |
| L-prospicere | prōspicere | (m. Dat.) sorgen für; (m. Akk.) vor sich erblicken | provide for, foresee | ändern | to provide for; to catch sight of; to foresee | drei DE-Sinne |
| L-familiaris | familiāris | freundschaftlich, verwandt; Subst. der Freund, der | friendly, related | ändern | friendly, related; (noun) friend, relative | Substantiv ergaenzt |
| L-contendere | contendere | sich anstrengen; kämpfen; eilen; (m. AcI) behaupte | strive, fight, claim | ändern | to strive; to fight, hurry; to claim | eilen fehlte |
| L-infestus | īnfēstus | feindselig; kampfbereit | hostile | ändern | hostile; ready to fight | kampfbereit |
| L-memor | memor | eingedenk, in Erinnerung (an), (sich einer Sache)  | mindful of | ändern | mindful (of), remembering | Genitivrektion deutlich |
| L-conscius | cōnscius | mitwissend, eingeweiht; sich bewusst; Subst. der M | aware, privy | ändern | privy to; conscious (of); (noun) accomplice | drei DE-Sinne |
| L-despicere | dēspicere | herabsehen (auf), verachten | look down on | ändern | to look down on, despise | despise = verachten |
| L-equidem | equidem | (ich) allerdings, freilich | indeed | ändern | for my part, indeed | equidem = ich fuer meinen Teil |
| L-perspicere | perspicere | durchschauen; untersuchen; erkennen | see through, examine | ändern | to see through; to examine; to perceive | erkennen fehlte |
| L-simulacrum | simulācrum | das Bild; das Götterbild, die Götterstatue | image, idol | ändern | image; statue of a god | Goetterbild |
| L-multo | multō | viel, um vieles | much, far | ändern | much, by far | um vieles = by far |
| L-ambulare | ambulāre | spazieren gehen | stroll | ändern | to go for a walk, stroll | spazieren gehen |
| L-obire | obīre | entgegengehen; sterben | meet, die | ändern | to go to meet; to die | entgegengehen |
| L-necessarius | necessārius | nötig, notwendig; Subst. der Freund, der Verwandte | necessary, friend, relative | ändern | necessary; (noun) friend, relative | Substantiv ergaenzt |
| L-oliva | olīva | die Olive; der Olivenbaum; der Olivenzweig | olive, olive tree | ändern | olive; olive tree; olive branch | drei DE-Sinne |
| L-valetudo | valētūdō | das Befinden; die Gesundheit, die Krankheit | health, illness | ändern | state of health; health, illness | Befinden zuerst |
| L-supplicare | supplicāre | demütig bitten; Dankopfer darbringen | beg humbly | ändern | to beg humbly; to offer thanksgiving | Dankopfer fehlte |
| L-causa-2 | causā | um ... willen, wegen | for …’s sake | ändern | for the sake of; because of | um...willen, wegen |
| L-nocturnus | nocturnus | nächtlich | nocturnal | ändern | nightly, nocturnal | nocturnal wirkt fremd, nightly zuerst |
| L-quo-eo | quō … eō | je ..., desto | the more…, the… | übernehmen | the more ..., the more ... | Vergleichsmuster, siehe Hinweis in 1736 |
| L-consuescere | cōnsuēscere | sich gewöhnen an; Perf. gewohnt sein | get used to | ändern | to get used to; (perf.) to be accustomed | Perfektbedeutung ausdruecklich |
| L-praeferre | praeferre | vorantragen; vorziehen; zur Schau stellen | carry ahead, prefer | ändern | to carry before; to prefer; to display | drei DE-Sinne |
| L-insequi | īnsequī | unmittelbar folgen, verfolgen; (mit Worten) angrei | follow, pursue, attack | ändern | to follow closely; to pursue; to attack (verbally) | drei DE-Sinne |
| L-inscribere | īnscrībere | auf/in etwas schreiben; betiteln | inscribe, title | ändern | to write on; to entitle | zwei DE-Sinne |
| L-angustiae | angustiae | die Enge, die Engstelle | narrow passage | ändern | narrow pass; narrowness | Engstelle |
| L-hinc | hinc | von hier; hierauf; daher | from here, hence | ändern | from here; thereupon; hence | drei DE-Sinne |

### 3d. Stichprobe aus den 685 nicht beanstandeten Vorschlägen

**Verfahren (Fakt):** Grundgesamtheit = die 685 Lemmata mit DCC-Vorschlag ohne ChatGPT-Beanstandung, in der Reihenfolge von `adeamus_lemmata`; `random.seed(1213)`, `random.sample(liste, 100)`. Jede der 100 Zeilen habe ich gegen deutsche Hauptbedeutung, Wortart und Homonym gelesen.
**Ergebnis (Fakt):** **2 Fehler von 100 = 2 %** (Hauptbedeutung fehlt oder falscher Sinn): L-porta (DCC „gate“, Buch: **die Tür**, das Tor, der Eingang; Tür fehlt) und L-sinere (DCC „allow, let go“; „let go“ = loslassen, falscher Sinn). Zusätzlich **unscharf, aber kein Fehler:** L-auctoritas, L-cursus, L-gratus, L-vester (vester: kein Plural-Hinweis „your“; cursus: „advance“ nicht im Buch, „Fahrt“ fehlt; auctoritas: „clout“ umgangssprachlich; gratus: Reihenfolge). Mit Unschärfen 6 %.
**Einschätzung:** Bei 2 von 100 liegt das 95-%-Intervall grob zwischen 0,5 und 7 %; auf 685 hochgerechnet etwa 4–50 betroffene Einträge, Punktschätzung rund 14. Zusätzlich habe ich die 140 formal auffälligen DCC-Einträge (Klammern, Querverweise, Mehrfachbedeutungen) **alle** gelesen: in 20 davon außerhalb der Stichprobe weicht die Reihenfolge oder der Sinn vom Buch ab (z. B. templum „consecrated ground“ vor „temple“, iam „now“ vor „already“, hospes „stranger“, cōgere „drive together“, poscere „inquire into“, aureus „splendid“, princeps als Adjektiv vor Substantiv): L-laborare, L-iam, L-templum, L-poscere, L-occurrere, L-hospes, L-ducere, L-aureus, L-mortalis, L-ardere, L-dum, L-acies, L-creare, L-censere, L-cogere, L-consulere, L-frons, L-pretium, L-ob, L-princeps. Diese 20 stehen in `englisch_v2.json` mit Status strittig, `ausserhalb_stichprobe_geaendert=true`. Die übrigen 545 formal unauffälligen Einträge habe ich nur über die Stichprobe geprüft: 74 der 100 Stichprobenzeilen liegen in dieser Gruppe, beide harten Fehler (porta, sinere) ebenfalls, also 2 von 74 = 2,7 % dort; die 26 Stichprobenzeilen aus der Gruppe der 140 sind zusätzlich vollständig gelesen.

Stichprobe (100): L-non, L-ibi, L-cur, L-curare, L-ara, L-videre, L-retinere, L-vita, L-porta, L-denique, L-currere, L-sub, L-itaque, L-prodesse, L-iacere, L-mos, L-saepe, L-descendere, L-vinculum, L-accedere, L-ergo, L-nolle, L-ecce, L-tradere, L-ager, L-vis, L-ponere, L-gloria, L-lux, L-cedere, L-vester, L-adire, L-accipere, L-sinere, L-capere, L-causa-1, L-umbra, L-iurare, L-murus, L-auctoritas, L-fides, L-sperare, L-fere, L-neque-nec, L-nobilis, L-hic-2, L-intra, L-onus, L-inquam, L-forma, L-turbare, L-nuntius, L-provincia, L-recipere, L-unda, L-spes, L-adeo, L-rursus, L-numen, L-noscere, L-saxum, L-interesse, L-discedere, L-committere, L-membrum, L-reperire, L-pes, L-laedere, L-ferus, L-campus, L-ultimus, L-flumen, L-perpetuus, L-adducere, L-multitudo, L-regius, L-auferre, L-longus, L-dignus, L-iudicare, L-deferre, L-sanctus, L-decet, L-convivium, L-paulum-paulo, L-tenebrae, L-plenus, L-cursus, L-gratus, L-nimis, L-difficilis, L-precari, L-reri, L-proficisci, L-uti, L-mori, L-libet, L-quisquis, L-offerre, L-nasci

### 3e. Ergebnis je Lemma und Status

Jedes der 1272 Lemmata hat einen Eintrag (`englisch_v2`, `quelle`, `status`); „fehlt“ kommt **0**-mal vor (828 + 444 = 1272).

| Status | Zahl | Bedeutung |
|---|---|---|
| drei_leser_einig | 97 | DCC-Vorschlag, von ChatGPT nicht beanstandet und von Helfer 3 in der Stichprobe geprueft und uebernommen |
| zwei_leser_einig | 1074 | zwei der drei Leser stimmen ueberein (DCC+ChatGPT bei nicht Beanstandeten ohne Stichprobe; ChatGPT+Helfer 3 bei Beanstandungen und neuen Vorschlaegen) |
| strittig | 99 | Helfer 3 weicht von dem Text ab, auf den sich sonst zwei Leser stuetzen oder den ChatGPT vorschlug; englisch_v2 ist der Text von Helfer 3, die anderen Fassungen stehen daneben |
| unklar | 2 | ohne Beispielsatz im Buch nicht sicher entscheidbar |
| fehlt | 0 | kein Eintrag |

Quelle des Endtexts: dcc 662, chatgpt 511, helfer3 99.

**Einschätzung:** „zwei_leser_einig“ ist bei 685 nicht beanstandeten Vorschlägen schwächer, als es klingt: ChatGPT hat nur nichts beanstandet (stille Zustimmung). Echte Dreifach-Prüfung liegt nur bei den 97 Stichproben-Lemmata und den 143+444 Zeilen mit eigenem ChatGPT-Text vor. Alle Englischwerte sind Modellvorschläge; kein Muttersprachler und kein Wörterbuch-Abgleich (kein Internet).

**Lemmata mit Status unklar:** L-inferi (v2: the underworld, its inhabitants), L-quo-1 (v2: where to?; to that place).

**Strittig (Helfer 3 weicht von DCC/ChatGPT ab):** Liste = alle Zeilen mit `status=strittig` in `englisch_v2.json` (32 Beanstandungen, 44 neue Vorschläge, 20 außerhalb der Stichprobe, 3 in der Stichprobe).

## 4. Zahlen und Entscheidungslisten

| Größe | Fassung 1 | Fassung 2 |
|---|---|---|
| Wörter Stufe 1 / 2 / 3 | 430 / 565 / 277 | 427 / 586 / 259 (mit Komposita-Regel 427 / 612 / 233) |
| Wörter strittig | — | 84 |
| Grammatik Stufe 1 / 2 / 3 | 82 / 89 / 34 | 102 / 100 / 3 |
| Grammatik strittig (Stufe / Zielstufe) | — | 73 / 53 |
| Englisch Status | — | drei 97, zwei 1074, strittig 99, unklar 2, fehlt 0 |

### 4a. Die 40 strittigsten Wörter

Reihenfolge nach: (1) Abstand zwischen höchstem und niedrigstem Urteil, (2) Zahl verschiedener Urteile, (3) Stufe ändert sich gegenüber Fassung 1, (4) Zahl der Buchvorkommen (Lernwort + Wendungen), (5) frühere Bände zuerst. Das sind **Kriterien für die Reihenfolge, keine Messung**; in der Mitte der Liste sind die Plätze beliebig vertauschbar.

| Nr | lemma_id | Grundform | deutsch | Band | Helfer | ChatGPT | Helfer 3 | Fassung 2 | Hinweis |
|---|---|---|---|---|---|---|---|---|---|
| 1 | L-futurus | futūrus | künftig, zukünftig | 2 | 3 | 1 | 2 | 2 |  |
| 2 | L-domum | domum | heim, nach Hause | 1 | 3 | 1 | 2 | 2 |  |
| 3 | L-domi | domī | daheim, zu Hause | 1 | 3 | 1 | 2 | 2 |  |
| 4 | L-constat | cōnstat | es steht fest, es ist bekannt | 1 | 3 | 1 | 2 | 2 |  |
| 5 | L-maxime | maximē | am meisten; ganz besonders | 2 | 3 | 1 | 2 | 2 |  |
| 6 | L-decedere | dēcēdere | (weg-)gehen; sterben | 1 | 3 | 2 | 2 | 2 | Komposita-Regel würde S2 setzen |
| 7 | L-comprehendere | comprehendere | ergreifen, festnehmen; erfassen | 1 | 3 | 2 | 2 | 2 |  |
| 8 | L-deponere | dēpōnere | ablegen, niederlegen | 1 | 3 | 2 | 2 | 2 | Komposita-Regel würde S2 setzen |
| 9 | L-copia | cōpia | die Menge, der Vorrat; Pl. auch: die Tru | 1 | 2 | 1 | 1 | 1 |  |
| 10 | L-restituere | restituere | wiederherstellen | 1 | 3 | 2 | 2 | 2 | Komposita-Regel würde S2 setzen |
| 11 | L-dexter | dext(e)r | rechts | 2 | 1 | 2 | 2 | 2 |  |
| 12 | L-reducere | redūcere | zurückführen | 2 | 3 | 2 | 2 | 2 | Komposita-Regel würde S2 setzen |
| 13 | L-ius | iūs | das Recht | 2 | 2 | 1 | 1 | 1 |  |
| 14 | L-multo | multō | viel, um vieles | 3 | 3 | 2 | 2 | 2 |  |
| 15 | L-domina | domina | die Herrin; die Hausherrin | 1 | 1 | 2 | 2 | 2 |  |
| 16 | L-dea | dea | die Göttin | 1 | 1 | 2 | 2 | 2 |  |
| 17 | L-ludus | lūdus | das Spiel; die Schule; Pl. die (Zirkus-) | 1 | 3 | 2 | 2 | 2 |  |
| 18 | L-filius | fīlius | der Sohn | 1 | 2 | 1 | 1 | 1 |  |
| 19 | L-necesse-est | necesse est | es ist nötig | 1 | 2 | 1 | 1 | 1 |  |
| 20 | L-impellere | impellere | in Bewegung setzen; antreiben, veranlass | 2 | 3 | 2 | 2 | 2 | Komposita-Regel würde S2 setzen |
| 21 | L-expellere | expellere | vertreiben, verjagen, verbannen | 2 | 3 | 2 | 2 | 2 | Komposita-Regel würde S2 setzen |
| 22 | L-commovere | commovēre | bewegen; beunruhigen; veranlassen | 2 | 3 | 2 | 2 | 2 |  |
| 23 | L-repellere | repellere | zurückstoßen, abwehren, zurückweisen | 2 | 3 | 2 | 2 | 2 | Komposita-Regel würde S2 setzen |
| 24 | L-primo | prīmō | zuerst | 2 | 3 | 2 | 2 | 2 |  |
| 25 | L-namque | namque | denn, nämlich | 2 | 1 | 2 | 2 | 2 |  |
| 26 | L-res-gestae | rēs gestae | die Taten; die Geschichte | 2 | 1 | 2 | 2 | 2 |  |
| 27 | L-latus-2 | latus | die Seite; die Flanke | 3 | 1 | 2 | 2 | 2 |  |
| 28 | L-eo-magis | eō magis | umso mehr | 3 | 1 | 2 | 2 | 2 |  |
| 29 | L-superior | superior | der höhere; der frühere | 3 | 3 | 2 | 2 | 2 |  |
| 30 | L-praeterire | praeterīre | vorbeigehen; vergehen; übergehen | 1 | 3 | 2 | 3 | 3 | Komposita-Regel würde S2 setzen |
| 31 | L-temperare | temperāre | (m. Dat.) mäßigen; schonen; (m. Akk.) mi | 2 | 3 | 2 | 3 | 3 |  |
| 32 | L-num | num | etwa?; ob | 1 | 2 | 1 | 2 | 2 |  |
| 33 | L-vendere | vendere | verkaufen | 1 | 3 | 2 | 3 | 3 |  |
| 34 | L-demittere | dēmittere | hinabschicken, sinken lassen | 1 | 3 | 2 | 3 | 3 | Komposita-Regel würde S2 setzen |
| 35 | L-transire | trānsīre | hinübergehen, überqueren, überschreiten | 2 | 2 | 1 | 2 | 2 |  |
| 36 | L-restare | restāre | übrig bleiben; widerstehen | 2 | 3 | 2 | 3 | 3 |  |
| 37 | L-utrum-an | (utrum) … an … | ... oder ...?; ob ... oder ... | 2 | 2 | 1 | 2 | 2 |  |
| 38 | L-utinam | utinam | (erfüllbar) hoffentlich, doch bitte; (un | 3 | 2 | 1 | 2 | 2 |  |
| 39 | L-inire | inīre | hineingehen, betreten; beginnen | 1 | 3 | 2 | 3 | 3 | Komposita-Regel würde S2 setzen |
| 40 | L-spoliare | spoliāre | (einer Sache) berauben, (aus)rauben | 2 | 3 | 2 | 3 | 3 |  |

### 4b. Die 20 strittigsten Grammatikschritte

Reihenfolge nach: Abstand, Zahl verschiedener Urteile, Stufenwechsel, Zielstufe strittig, Textvorkommen.

| Nr | g_id | Titel | Lehrplan | Helfer | ChatGPT | Helfer 3 | Fassung 2 | Zielstufe (Helfer / ChatGPT) |
|---|---|---|---|---|---|---|---|---|
| 1 | G-B2-L36-G1S | Irrealis der Gegenwart | 7 | 3 | 1 | 2 | 2 | nur erkennen / sicher erkennen und übersetzen |
| 2 | G-B2-L36-G2S | Irrealis der Vergangenheit | 7 | 3 | 1 | 2 | 2 | nur erkennen / sicher erkennen und übersetzen |
| 3 | G-B2-L42-G3S | Verben mit Dativ und Akkusativ | - | 3 | 1 | 2 | 2 | nur erkennen / sicher erkennen und übersetzen |
| 4 | G-B3-L64-G1F | Verb: Sonderkonjugation des Verbs fierī | 8 | 3 | 1 | 1 | 1 | nur erkennen / aktiv bilden |
| 5 | G-B2-L31-G1F | Verb: Infinitiv Perfekt Passiv | 7 | 2 | 1 | 1 | 1 | sicher erkennen und übersetzen / aktiv bilden |
| 6 | G-B2-L38-G2S | Konjunktiv im Nebensatz: Nebensätze mit nē nach Ausdrücken des Fü | 7 | 3 | 2 | 2 | 2 | nur erkennen / sicher erkennen und übersetzen |
| 7 | G-B2-L45-G1S | Verb: Konjunktiv Präsens | - | 2 | 1 | 1 | 1 | sicher erkennen und übersetzen / aktiv bilden |
| 8 | G-B3-L54-G3S | Konjunktiv im Nebensatz: Nachzeitigkeit | 8 | 3 | 2 | 2 | 2 | nur erkennen / sicher erkennen und übersetzen |
| 9 | G-B2-L33-G1F | Partizip Präsens Aktiv (Partizip der Gleichzeitigkeit) | 7 | 2 | 1 | 1 | 1 | sicher erkennen und übersetzen / aktiv bilden |
| 10 | G-B3-L54-G1F | Verb: Infinitiv Futur Aktiv | 8 | 3 | 2 | 2 | 2 | nur erkennen / aktiv bilden |
| 11 | G-B1-L22-G1F | Verb: Plusquamperfekt | 6 | 2 | 1 | 1 | 1 | sicher erkennen und übersetzen / aktiv bilden |
| 12 | G-B3-L58-G1F | Verb: Deponentien der a-/e-Konjugation (Tempora mit dem Präsensst | 8 | 2 | 1 | 1 | 1 | sicher erkennen und übersetzen / aktiv bilden |
| 13 | G-B3-L58-G2F | Verb: Deponentien der a-/e-Konjugation (Tempora mit dem Perfektst | 8 | 2 | 1 | 1 | 1 | sicher erkennen und übersetzen / aktiv bilden |
| 14 | G-B3-L59-G1F | Verb: Deponentien (i-/kons. Konjugation) | 8 | 2 | 1 | 1 | 1 | sicher erkennen und übersetzen / aktiv bilden |
| 15 | G-B1-L24-G2S | Verwendung des Futur II | - | 3 | 2 | 2 | 2 | nur erkennen / sicher erkennen und übersetzen |
| 16 | G-B3-L60-G1F | Verb: Semideponentien | 8 | 3 | 2 | 2 | 2 | nur erkennen / aktiv bilden |
| 17 | G-B1-L10-G1F | Pronomen: Personalpronomina der 1. und 2. Person | 6 | 2 | 1 | 1 | 1 | sicher erkennen und übersetzen / aktiv bilden |
| 18 | G-B3-L62-WHF | nd-Form: Gerundium | - | 1 | 2 | 2 | 2 | sicher erkennen und übersetzen / aktiv bilden |
| 19 | G-B1-L20-G2F | Pronomen: Reflexives Personalpronomen der 3. Person | 6 | 2 | 1 | 1 | 1 | sicher erkennen und übersetzen / aktiv bilden |
| 20 | G-B3-L52-G2S | Ablativ des Vergleichs (Ablativus comparationis) | 8 | 3 | 2 | 2 | 2 | nur erkennen / sicher erkennen und übersetzen |

## 5. Grenzen

- Kein Internet, keine Quellenprüfung: Schlicher/Field/McKeown sind ChatGPTs Angaben, DCC-Daten stehen so in der Helferdatei.
- Meine Wort- und Grammatikurteile sind ein dritter Fachlesevorschlag, kein Messwert; Häufigkeitsaussagen („häufig in Kriegstexten“) sind Einschätzungen und nicht gegen die Lesetexte gezählt (`lesetexte.json` enthält keine Lemmabelege).
- „Mehrfache Verwendung in verschiedenen Lektionstexten“ (Komposita-Regel) konnte nur über die Zahl der Buchvorkommen im Wortschatz (`auftreten`, `wendungen`) angenähert werden (Feld `mehrfach_im_buch`).
- Alle Dateien sind Vorschläge zur Entscheidung des Projektleiters; Bestand und Fassung 1 wurden nicht geändert.
