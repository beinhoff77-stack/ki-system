# Lemma-Liste Adeamus! Ausgabe C – Bericht
Stand 11.12.2026. Datenbasis: Arbeitskopie von `woerter.json` (1753 Einträge) und `stichwort_gruppen.json` (132 Gruppen), beide zum Lesezeitpunkt identisch mit dem Bestand. Ergebnis: `lemmata.json`. Erzeugung: `skripte/feinarbeit2/build.py`, Prüfung: `skripte/feinarbeit2/checks.py` (alle Prüfungen bestanden).

**Wichtig zur Einordnung:** Die Zusammenfassung der Lernwort-/Kasten-Einträge zu Lemmata und die Homonym-Entscheidungen sind meine fachliche Zuordnung (Regeln + Einzelentscheidungen), nicht verifiziert gegen das gedruckte Buch. Die Wortart je Lemma ist von mir zugeordnet (der Bestand-Wert `wortart_grob` kennt nur verb/substantiv/sonst und ist in 3 Fällen falsch, s. u.).

## 1. Zahlen

| Größe | Wert |
|---|---|
| Einträge gesamt | 1753 |
| davon lemmatisiert (lernwort + kasten_stammform) | 1451 |
| nicht_lemmatisiert | 302 (293 Wendungen, 9 Lektüre-Wortangaben) |
| **Lemmata gesamt** | **1272** |
| neu eingeführt Band 1 | 452 |
| neu eingeführt Band 2 | 457 |
| neu eingeführt Band 3 | 363 |
| Lemmata mit mehreren Auftreten | 125 (Verteilung Auftreten→Lemmata: 1→1147, 2→72, 3→52, 4→1) |
| Homonym-Gruppen / Paare / Lemmata darin | 12 / 12 / 24 (jeweils Zweiergruppen; dazu kommt `quō … eō` als eigenes Lemma) |
| Fälle `bedeutung_geaendert` | 1 (B2-L35-07) |
| Fälle `bedeutung_neu` / `formangabe_neu` / `sonstiges` | 18 / 21 / 6 |
| `stammform_perfekt_neu` / `stammform_ppp_neu` | 68 / 97 |
| Verben nach höchster Stammformen-Stufe im Buch | perfekt: 84, nur_infinitiv: 30, ppp: 231, praesens: 112 |
| Wendungen: Zuordnung | fachlich_zugeordnet: 43, gehoert_zu: 240, unklar: 10 (davon 37 mit korrigiertem `gehoert_zu`) |
| Wortart-Verteilung | verb: 457, substantiv: 407, adjektiv: 173, adverb: 107, pronomen: 28, praeposition: 24, subjunktion: 20, konjunktion: 14, partikel: 14, mehrwortausdruck: 10, numerale: 7, verb (unpersoenlich): 6, verb (defektiv): 3, interjektion: 1, adverb/praeposition: 1 |

Definitionen: `bedeutung_neu` = mindestens eine Bedeutungsangabe (an `;` und `,` getrennt, Klammern ignoriert) kommt in keinem früheren Auftreten vor. `bedeutung_geaendert` = eine früher genannte Bedeutungsangabe fehlt bzw. ist ersetzt, ohne dass eine neue Konstruktion/Form der Grund ist. `formangabe_neu` = erstmals 1. Sg. oder neue Klammerangabe (z. B. m. Konj.). `sonstiges` = nur Schreibung/Längenzeichen/Klammer-Zeichensetzung abweichend. Bei Form-/Konstruktionseinträgen (est, sunt, mē, fertur …) wird nur `bedeutung_neu` gesetzt.

## 2. Homonym-Entscheidungen (getrennte Lemmata, mit Begründung)

### ubi  →  L-ubi-1, L-ubi-2
- **L-ubi-1** (mittel; B1-L01-11): ubī? "wo?" (Interrogativadverb, B1-L01-11); im Bestand-Stichwort "ubī?" (nicht in der mechanischen Gruppe).
- **L-ubi-2** (mittel; B2-L29-24): ubī (Subj.) "sobald" (B2-L29-24): Subjunktion; Wendung ubī (prīmum) (B2-L37-21) hängt hier.

### hic  →  L-hic-1, L-hic-2
- **L-hic-1** (hoch; B1-L01-13): hīc "hier" (Adverb, B1-L01-13): eigenes Wort (lange Silbe), nicht das Demonstrativpronomen.
- **L-hic-2** (hoch; B2-L28-11): hic, haec, hoc (Demonstrativpronomen, B2-L28-11).

### parere  →  L-parere-1, L-parere-2
- **L-parere-1** (hoch; B1-L02-10): pārēre "gehorchen" (2. Konj., B1-L02-10): anderes Verb als parere "gebären".
- **L-parere-2** (hoch; B2-L28-09, B2-L37-06): parere/parĕre, pariō, peperī, partum "zur Welt bringen" (3. Konj. i-Stamm); in B2-L28-09 mit Breve "parĕre" geschrieben (Auffälligkeit).

### post  →  L-post-1, L-post-2
- **L-post-1** (mittel; B1-L09-12): post (m. Akk.) "nach; hinter" (B1-L09-12): Präposition; getrennt vom Adverb wegen Kriterium "gleiche Wortart" (im Wörterbuch üblich ein Eintrag; Alternative: zusammenlegen).
- **L-post-2** (mittel; B3-L53-13): post (Adv.) "später" (B3-L53-13): Adverb; Alternative: mit post#praep zusammenlegen.

### cum  →  L-cum-1, L-cum-2
- **L-cum-1** (hoch; B1-L09-15): Präposition cum (m. Abl.) "mit" (B1-L09-15): andere Wortart als die Subjunktion cum.
- **L-cum-2** (hoch; B2-L37-19, B2-L37-20, B2-L39-12): Subjunktion cum: m. Ind. (B2-L37-19), cum prīmum (B2-L37-20), m. Konj. (B2-L39-12) = ein Lemma mit modusabhängigen Bedeutungen.

### ut  →  L-ut-1, L-ut-2
- **L-ut-1** (mittel; B1-L10-19): ut "wie" (B1-L10-19; Vergleichs-/Modaladverb m. Ind.); Wendung ut (prīmum) m. Ind. Perf. "sobald" (B2-L37-22) hierher. Getrennt von ut (m. Konj.) wegen Wortart/Konstruktion; Alternative: ein Lemma ut.
- **L-ut-2** (mittel; B2-L38-18): ut (m. Konj.) "dass; sodass; damit, um … zu" (Subjunktion, B2-L38-18).

### quo  →  L-quo-1, L-quo-2
- **L-quo-1** (mittel; B1-L21-07): quō "wohin?; dorthin" (Interrogativ-/Relativadverb, B1-L21-07).
- **L-quo-2** (mittel; B3-L67-18): quō (m. Konj.) "damit umso" (finale Subjunktion, B3-L67-18); anderes Funktionswort als quō (wohin?).

### causa  →  L-causa-1, L-causa-2
- **L-causa-1** (hoch; B1-L23-03): causa, -ae f "Grund, Ursache" (B1-L23-03).
- **L-causa-2** (mittel; B3-L61-19): causā (m. Gen.; nachgestellt) "wegen" (B3-L61-19): erstarrter Ablativ als Postposition, eigenes Lernwort; Alternative: unter causa-1.

### ne  →  L-ne-1, L-ne-2
- **L-ne-1** (hoch; B1-L23-14): -ne (enklitische Fragepartikel, B1-L23-14).
- **L-ne-2** (hoch; B2-L38-19): nē (m. Konj.) (Subjunktion/Verneinung, B2-L38-19): anderes Wort als -ne.

### occidere  →  L-occidere-1, L-occidere-2
- **L-occidere-1** (hoch; B2-L30-06, B2-L30-21): occīdere, occīdō, occīdī, occīsum "niederschlagen, töten" (Kompositum von caedere, 3. Konj.).
- **L-occidere-2** (hoch; B2-L32-13): occidere, óccidō, óccidī, – "untergehen; umkommen" (Kompositum von cadere); anderes Verb, Perfektform homograph occidī, kein PPP.

### liber  →  L-liber-1, L-liber-2
- **L-liber-1** (hoch; B2-L31-17): liber, librī m "Buch" (B2-L31-17); Lektüre-Wortangabe B1-L25-04 gehört hierher (Verweis). Homonym zu līber (frei).
- **L-liber-2** (hoch; B2-L48-04): līber, lībera, līberum "frei" (B2-L48-04): Adjektiv, lange erste Silbe; Homonym zu liber (Buch). līberī (Pl.) bleibt eigenes Lemma.

### latus  →  L-latus-1, L-latus-2
- **L-latus-1** (hoch; B2-L50-13): lātus, -a, -um "breit" (B2-L50-13): Adjektiv.
- **L-latus-2** (hoch; B3-L56-23): latus, lateris n "Seite, Flanke" (B3-L56-23): Substantiv n., kurze erste Silbe.

### quō … eō (kein Zweiergruppen-Homonym, aber dasselbe Schriftbild)
- **L-quo-eo** (mittel; B3-L64-19): quō …, eō "je …, desto": Korrelativpaar (B3-L64-19); getrennt von quō (wohin?) und quō (m. Konj.).

### Geprüft, kein Konflikt im Bestand
- os: nur ein Eintrag im Bestand (B2-L40-23); keine Trennung nötig.
- populus: nur ein Eintrag im Bestand (B1-L08-05); keine Trennung nötig.
- quod (Subjunktion, B2-L37-23) ist formgleich mit dem Neutrum von quī, bleibt aber eigenes Lemma `L-quod`; quī (B1-L12-17) = Relativpronomen `L-qui`; das interrogative quī, quae, quod? (B2-L47-11) steht im Lemma `L-quis`.
- Verb gegen Substantiv/Adjektiv bei gleicher Form: dictum (Subst.), futūrus, nātus, inceptum, ūsus, cultus … sind eigene Lemmata (Buch führt sie als eigene Lernwörter), siehe `verwandt_mit_lemma_ids` im JSON.
- Adverbien neben Adjektiv/Substantiv (certē/certō–certus, prīmum/prīmō, multō–multī, domum/domī–domus, humum–humus, postrēmō, citō …): eigene Lemmata wegen verschiedener Wortart; `verwandt_mit_lemma_ids` gesetzt, nicht zusammengelegt.

## 3. Zusammenlegungen von Form-/Konstruktionseinträgen (kein Homonym, aber Entscheidung)

- **L-esse** (mittel; B1-L01-07, B1-L01-19, B1-L05-12, B1-L13-20): Formeinträge est (B1-L01-07) und sunt (B1-L01-19) sind Formen von esse und werden mit dem Lernwort esse (B1-L05-12) und dem Kasteneintrag (B1-L13-20) zu einem Lemma zusammengefasst; das Buch führt sie vor esse als eigene Lernwörter. Alternative: est/sunt als eigene Formlemmata.
- **L-ego** (mittel; B1-L03-12, B1-L06-05): mē (Akk.) ist Akkusativ von ego und wird mit ego zusammengefasst; nōs/vōs/tū/sē bleiben eigene Lemmata, da suppletive bzw. eigene Buch-Lernwörter.
- **L-quis** (mittel; B1-L02-07, B1-L03-18, B2-L47-11): Interrogativpronomen: quid? (B1-L02-07), quis? (B1-L03-18) und das adjektivische quī, quae, quod? (B2-L47-11) gehoeren zu einem Paradigma (quis, quid / adj. quī, quae, quod) und werden zusammengefasst; das Relativpronomen quī (B1-L12-17) bleibt eigenes Lemma.
- **L-aliquis** (mittel; B3-L57-13, B3-L57-14): aliquis, aliquid (substantivisch, B3-L57-13) und aliquī, aliqua, aliquod (adjektivisch, B3-L57-14) sind ein Pronomen mit zwei Formreihen.
- **L-ferre** (mittel; B2-L49-08, B3-L65-12): fertur/feruntur (m. NcI, B3-L65-12) sind Passivformen von ferre und werden dem Lemma ferre zugeordnet (Bedeutung neu). Alternative: eigenes Lemma.
- **L-praebere** (mittel; B1-L21-19, B3-L55-27): sē praebēre (m. dopp. Akk., B3-L55-27) ist ein reflexiver Gebrauch von praebēre; als Lernwort-Eintrag dem Verb zugeordnet. Alternative: eigenes Mehrwort-Lemma.
- **L-interesse** (mittel; B2-L40-28, B2-L40-30): interest (m. Gen., B2-L40-30) ist der unpersönliche Gebrauch von interesse (B2-L40-28, gleiche Lektion); zusammengefasst, Bedeutung neu.
- **L-curare** (mittel; B1-L03-11, B3-L63-12): Sammeleintrag B3-L63-12 (cūrāre/dare/suscipere/trādere + Gerundivum, Klammer) ist im Bestand ein einziger Eintrag und kann nur einem Lemma zugeordnet werden; Hauptlemma cūrāre, die anderen drei Lemmata verweisen über "verweise_sammeleintrag".
- **L-sol** (mittel; B2-L36-13, B3-L57-25): sōl oriēns (B3-L57-25) ist ein Mehrwort-Lernwort (Stichwort im Bestand auf sōl gekürzt); dem Lemma sōl zugeordnet, Wendung sōl occidēns hängt daran.
- **L-dexter** (mittel; B2-L37-32): Stichwort im Bestand ist "dext" (am "(" abgeschnitten); Grundform im Buch dext(e)r, dext(e)ra, dext(e)rum; Lemma-ID L-dexter.
- **L-num** (mittel; B1-L02-21, B2-L47-13): num? (direkte Frage, "etwa?", B1-L02-21) und num (indirekte Frage, "ob", B2-L47-13) = dieselbe Fragepartikel; zusammengefasst. Alternative: Trennung nach Konstruktion.
- **L-an** (mittel; B2-L28-26, B3-L65-18): an (B2-L28-26) und an? (B3-L65-18): dieselbe Partikel im Fragesatz; zusammengefasst.
- **L-quam** (hoch; B1-L13-31, B2-L34-19): quam (bei Vergleichen) "als" (B1-L13-31) und quam "wie, als" (B2-L34-19): gleiche Vergleichspartikel; zusammengefasst, Bedeutung "wie" neu.

## 4. Abweichende Längenzeichen und widersprüchliche Angaben innerhalb eines Lemmas
Nicht vereinheitlicht, nur gemeldet (Buchunterschied oder Abschreibfehler möglich).

- **L-intellegere** [laengenzeichen] B1-L07-21, B1-L16-03, B2-L32-02: 1. Sg.: nur Längenzeichen/Akzent abweichend: intellegō / intéllegō
- **L-tangere** [laengenzeichen] B1-L15-31, B2-L38-03: Perfekt: nur Längenzeichen/Akzent abweichend: tetigī / tétigī
- **L-neglegere** [laengenzeichen] B1-L15-37, B2-L32-03: 1. Sg.: nur Längenzeichen/Akzent abweichend: neglegō / néglegō
- **L-redire** [bedeutung_geaendert] B2-L35-07: Bedeutungsangabe gegenüber früherem Auftreten verkürzt/ersetzt: {"neu": [], "entfallen": ["zurückkehren"]}
- **L-sinere** [laengenzeichen] B1-L21-22, B2-L36-01: 1. Sg.: nur Längenzeichen/Akzent abweichend: sino / sinō
- **L-sinere** [laengenzeichen] B1-L21-22, B2-L36-01: Perfekt: nur Längenzeichen/Akzent abweichend: sivi / sīvī
- **L-parere-2** [laengenzeichen] B2-L28-09, B2-L37-06: Stichwort-Schreibung abweichend: parere / parĕre
- **L-parere-2** [laengenzeichen] B2-L28-09, B2-L37-06: Infinitiv: nur Längenzeichen/Akzent abweichend: parere / parĕre

Weitere Auffälligkeiten außerhalb von Lemma-Vergleichen (Einzeleinträge):
- W-B2-L32-13 `occidere, óccidō, óccidī, –` trägt Akzent statt Längenzeichen (Lemma L-occidere-2, nur ein Eintrag).
- Bestandsfehler `wortart_grob`: cēterī (W-B1-L23-04) und ille (W-B2-L28-12) stehen als `verb`, rēs gestae (W-B2-L46-09) als `substantiv`; `stichwort` von dext(e)r (W-B2-L37-32) ist zu "dext" abgeschnitten, von sōl oriēns (W-B3-L57-25) zu "sōl".
- Einträge mit leerem `buch_deutsch`: B3-L52-18, B3-L52-19, B3-L54-13, B3-L57-26, B3-L58-15, B3-L58-16, B3-L58-27, B3-L58-28, B3-L66-21, B3-L66-22.
- `gehoert_zu` bei Wendungen ist in 37 Fällen fachlich falsch (zeigt auf das positionell vorangehende Lernwort, nicht auf das Kernwort); korrigiert in den Wendungs-Zuordnungen, Originalwert bleibt in `nicht_lemmatisiert[].gehoert_zu_im_bestand`: B1-L02-24, B1-L02-25, B1-L03-15, B1-L05-24, B1-L09-30, B1-L13-33, B1-L14-30, B1-L15-38, B1-L20-26, B1-L21-23, B1-L22-15, B1-L22-16, B1-L22-17, B1-L23-17, B1-L24-09, B2-L26-35, B2-L27-26, B2-L29-26, B2-L31-31, B2-L34-31, B2-L37-21, B2-L37-22, B2-L37-37, B2-L39-25, B2-L40-17, B2-L40-18, B2-L40-19, B2-L40-20, B2-L42-10, B2-L42-21, B2-L42-22, B2-L47-30, B2-L47-31, B2-L50-19, B3-L53-26, B3-L59-23, B3-L61-21.

## 5. Unklar

Wendungen ohne sichere Kernwort-Zuordnung (nicht in `wendungen` eines Lemmas geführt, nur in `unklar` und `nicht_lemmatisiert`):

- B1-L22-18 „nūllo modō“ – nūllō modō: Kandidaten nullus / modus (Wendung ohne gehoert_zu) → Kandidaten: L-nullus, L-modus
- B1-L22-21 „ex eō tempore“ – ex eō tempore: Kandidaten tempus / is / ē-ex (Wendung ohne gehoert_zu) → Kandidaten: L-tempus, L-is, L-e-ex
- B2-L27-11 „rēs pūblica, reī pūblicae f“ – rēs pūblica: Kandidaten res / publicus (gehoert_zu war fallere, falsch) → Kandidaten: L-res, L-publicus
- B2-L29-25 „Amīcus mihi auxilium negat.“ – Beispielsatz "Amīcus mihi auxilium negat.": gehoert_zu war ubī, passt nicht erkennbar; Kandidaten negare / auxilium / ubi#konj → Kandidaten: L-negare, L-auxilium, L-ubi-2
- B2-L34-32 „homō dē plēbe“ – homō dē plēbe: Kandidaten homo / plebs (gehoert_zu war prōvincia, falsch) → Kandidaten: L-homo, L-plebs
- B2-L36-29 „diēs noctēsque“ – diēs noctēsque: Kandidaten dies / nox (gehoert_zu war apud, falsch) → Kandidaten: L-dies, L-nox
- B2-L36-30 „sub monte“ – sub monte: Kandidaten sub / mons (gehoert_zu war apud, falsch) → Kandidaten: L-sub, L-mons
- B2-L49-26 „terrā marīque“ – terrā marīque: Kandidaten terra / mare (gehoert_zu war sinus, falsch) → Kandidaten: L-terra, L-mare
- B2-L50-18 „in summō templō“ – in summō templō: Kandidaten summus / templum (gehoert_zu war cella, falsch) → Kandidaten: L-summus, L-templum
- B3-L57-29 „vel etiam“ – vel etiam: Kandidaten vel / etiam (gehoert_zu war certus, falsch) → Kandidaten: L-vel, L-etiam

Lemma-Ebene unsicher (Entscheidung mittel, Alternative im JSON unter `begruendung`): est/sunt in esse; mē in ego; quid?/quis?/quī…? in quis; aliquī in aliquis; fertur in ferre; sē praebēre in praebēre; interest in interesse; Sammeleintrag W-B3-L63-12 (cūrāre/dare/suscipere/trādere) nur in L-curare gezählt, in L-dare/L-suscipere/L-tradere als `verweise_sammeleintrag`; Trennung post-1/2, ubī-1/2, ut-1/2, causa-1/2 (Wortart-Kriterium; Zusammenlegung wäre vertretbar); num und an zusammengelegt (Alternative: nach direkter/indirekter Frage trennen).

## 6. Prüfung der 132 mechanischen Gruppen (Einzelentscheidung)

| Nr | Stichwort | Einträge | Ergebnis | Begründung |
|---|---|---|---|---|
| 0 | abdere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-abdere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 1 | abesse | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-abesse | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 2 | abire | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-abire | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 3 | accedere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-accedere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 4 | accipere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-accipere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 5 | adesse | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-adesse | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 6 | adire | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-adire | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 7 | adiuvare | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-adiuvare | Ein Lemma (adiuvāre ≠ iuvāre). |
| 8 | afficere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-afficere | Ein Lemma; B2-L31-04 schreibt "versehen mit" statt "versehen (mit)" (nur Schreibung). |
| 9 | agere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-agere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 10 | alere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-alere | Ein Lemma; PPP al(i)tum mit Klammer im Kasten. |
| 11 | amittere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-amittere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 12 | animadvertere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-animadvertere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 13 | aperire | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-aperire | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 14 | arcessere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-arcessere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 15 | augere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-augere | Ein Lemma; Kasten B2-L30-10 ergänzt Bedeutung "fördern". |
| 16 | bibere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-bibere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 17 | capere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-capere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 18 | causa | 2× lernwort | 2 Lemmata: L-causa-1, L-causa-2 | Getrennt: causa, -ae f (Substantiv) und causā (m. Gen., nachgestellt; erstarrter Ablativ als Postposition). Wortart verschieden. |
| 19 | cedere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-cedere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 20 | claudere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-claudere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 21 | cogere | 1× wortangabe_lektuere, 1× lernwort | 1 Lemma: L-cogere | Nur B2-L39-11 ist Lernwort-Lemma; B1-L25-09 ist wortangabe_lektuere (kein Lemma, nur Verweis). |
| 22 | cognoscere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-cognoscere | Ein Lemma; Kasten ergänzt "Perf. auch: wissen, kennen". |
| 23 | colere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-colere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 24 | colligere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-colligere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 25 | componere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-componere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 26 | comprehendere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-comprehendere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 27 | condere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-condere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 28 | conspicere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-conspicere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 29 | convenire | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-convenire | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 30 | convincere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-convincere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 31 | credere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-credere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 32 | cum | 4× lernwort | 2 Lemmata: L-cum-1, L-cum-2 | Getrennt: cum (m. Abl.) Präposition vs. cum Subjunktion (m. Ind. / cum prīmum / m. Konj. = 1 Lemma). |
| 33 | cupere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-cupere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 34 | currere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-currere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 35 | dare | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-dare | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 36 | decedere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-decedere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 37 | defendere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-defendere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 38 | demittere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-demittere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 39 | deponere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-deponere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 40 | descendere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-descendere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 41 | desinere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-desinere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 42 | dext | 1× lernwort, 1× wendung | 1 Lemma: L-dexter | dext(e)r ist Lernwort; dext(e)ra, -ae f "die rechte Hand" ist Wendung zu diesem Lemma. Stichwort im Bestand abgeschnitten ("dext"). |
| 43 | dicere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-dicere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 44 | diligere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-diligere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 45 | docere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-docere | Ein Lemma; Lernwort docēre ohne Formen, Kasten mit allen Stammformen. |
| 46 | ducere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-ducere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 47 | effugere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-effugere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 48 | emere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-emere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 49 | esse | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-esse | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 50 | exstinguere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-exstinguere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 51 | facere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-facere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 52 | fingere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-fingere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 53 | flectere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-flectere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 54 | fugere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-fugere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 55 | gaudere | 2× lernwort | 1 Lemma: L-gaudere | Ein Lemma; B3-L60-11 ergänzt Semideponens-Form gāvīsus sum (formangabe_neu). |
| 56 | gerere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-gerere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 57 | hic | 2× lernwort | 2 Lemmata: L-hic-1, L-hic-2 | Getrennt: hīc (Adverb "hier") vs. hic, haec, hoc (Pronomen). |
| 58 | hortus | 1× wortangabe_lektuere, 1× lernwort | 1 Lemma: L-hortus | B1-L25-06 ist wortangabe_lektuere (nicht lemmatisiert); Lernwort B3-L67-08 = 1 Lemma. |
| 59 | imponere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-imponere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 60 | incendere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-incendere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 61 | incipere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-incipere | Ein Lemma; Perfekt coepī (defektiv/suppletiv) im Kasten. |
| 62 | inire | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-inire | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 63 | instituere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-instituere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 64 | intellegere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-intellegere | Ein Lemma; B1-L16-03 "intéllegō" mit Akzent statt Längenzeichen (Auffälligkeit). |
| 65 | invenire | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-invenire | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 66 | ire | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-ire | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 67 | iubere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-iubere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 68 | latus | 2× lernwort | 2 Lemmata: L-latus-1, L-latus-2 | Getrennt: lātus, -a, -um (Adjektiv) vs. latus, lateris n (Substantiv). |
| 69 | liber | 1× wortangabe_lektuere, 2× lernwort | 2 Lemmata: L-liber-1, L-liber-2 | Getrennt: liber, librī m (Buch) vs. līber, -a, -um (frei); B1-L25-04 ist wortangabe_lektuere (Buch). |
| 70 | mittere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-mittere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 71 | movere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-movere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 72 | neglegere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-neglegere | Ein Lemma; B1-L15-37 "néglegō" mit Akzent (Auffälligkeit). |
| 73 | occidere | 2× lernwort, 1× kasten_stammform | 2 Lemmata: L-occidere-1, L-occidere-2 | Getrennt: occīdere (töten) vs. occidere (untergehen) – verschiedene Verben mit homographem Perfekt occidī. |
| 74 | occurrere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-occurrere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 75 | operam dare | 2× wendung | kein Lemma (nur Wendungen/Lektüre) | Nur Wendungen (Kernwort opera, B3-L62-03); kein Lemma. |
| 76 | opprimere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-opprimere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 77 | parcere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-parcere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 78 | parere | 2× lernwort, 1× kasten_stammform | 2 Lemmata: L-parere-1, L-parere-2 | Getrennt: pārēre (2. Konj., gehorchen) vs. parere (3. Konj., gebären); B2-L28-09 schreibt "parĕre" mit Breve. |
| 79 | pellere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-pellere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 80 | perdere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-perdere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 81 | pergere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-pergere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 82 | permittere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-permittere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 83 | pervenire | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-pervenire | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 84 | petere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-petere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 85 | ponere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-ponere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 86 | poscere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-poscere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 87 | posse | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-posse | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 88 | possidere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-possidere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 89 | post | 2× lernwort | 2 Lemmata: L-post-1, L-post-2 | Getrennt: post (m. Akk.) Präposition vs. post (Adv.). |
| 90 | praeterire | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-praeterire | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 91 | prodesse | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-prodesse | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 92 | promittere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-promittere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 93 | quaerere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-quaerere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 94 | quam | 2× lernwort | 1 Lemma: L-quam | Ein Lemma (Vergleichspartikel quam); B2-L34-19 ergänzt "wie". |
| 95 | qui | 2× lernwort | 2 Lemmata: L-qui, L-quis | Nicht gleich: quī (Relativpronomen, B1-L12-17) vs. quī, quae, quod? (interrogativ, B2-L47-11 -> Lemma quis). |
| 96 | quo | 2× lernwort | 2 Lemmata: L-quo-1, L-quo-2 | Getrennt: quō "wohin?" (Adverb) vs. quō (m. Konj.) "damit umso"; dazu quō …, eō (eigenes Korrelativ-Lemma, nicht in der mechanischen Gruppe). |
| 97 | rapere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-rapere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 98 | redire | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-redire | Ein Lemma; Kasten B2-L35-07 kürzt die Bedeutung ("zurückkehren" fehlt) = bedeutung_geaendert. |
| 99 | regere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-regere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 100 | relinquere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-relinquere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 101 | reprehendere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-reprehendere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 102 | resistere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-resistere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 103 | respondere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-respondere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 104 | restituere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-restituere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 105 | retinere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-retinere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 106 | ridere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-ridere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 107 | rogo | 2× wendung | kein Lemma (nur Wendungen/Lektüre) | Nur Wendungen/Beispielsätze (zu num, B2-L47-13); kein Lemma. |
| 108 | se | 1× lernwort, 1× wendung | 1 Lemma: L-se | sē (Lernwort) = Lemma sē; Wendung "sē (pārem) praestāre" gehört fachlich zu praestāre, nicht zu sē. |
| 109 | sedere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-sedere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 110 | sinere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-sinere | Ein Lemma; Kasten B2-L36-01 ohne Längenzeichen "sino, sivi, situm" (Auffälligkeit). |
| 111 | sol | 2× lernwort, 1× wendung | 1 Lemma: L-sol | sōl und sōl oriēns (B3-L57-25) = 1 Lemma sōl; sōl occidēns ist Wendung dazu. |
| 112 | solere | 2× lernwort | 1 Lemma: L-solere | Ein Lemma; B3-L60-10 ergänzt solitus sum (Semideponens). |
| 113 | stare | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-stare | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 114 | subire | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-subire | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 115 | sumere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-sumere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 116 | superare | 1× lernwort, 1× wendung | 1 Lemma: L-superare | 1 Lemma superāre + Wendung (m. Abl.) vī superāre. |
| 117 | suscipere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-suscipere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 118 | sustinere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-sustinere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 119 | tangere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-tangere | Ein Lemma; B1-L15-31 "tétigī" mit Akzent (Auffälligkeit). |
| 120 | tempestas | 1× wortangabe_lektuere, 1× lernwort | 1 Lemma: L-tempestas | B1-L25-05 ist wortangabe_lektuere (Sturm, nicht lemmatisiert); Lernwort B2-L26-28 = 1 Lemma. |
| 121 | tollere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-tollere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 122 | torquere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-torquere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 123 | tradere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-tradere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 124 | transire | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-transire | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 125 | ubi | 1× lernwort, 1× wendung | 1 Lemma: L-ubi-2 | Lernwort ubī (Subj.) "sobald" = Lemma ubī-2; ubī? "wo?" (B1-L01-11) fehlt in der mechanischen Gruppe und ist ubī-1; Wendung ubī (prīmum) -> ubī-2. |
| 126 | ut | 2× lernwort, 1× wendung | 2 Lemmata: L-ut-1, L-ut-2 | Getrennt: ut "wie" (ut-1; dazu Wendung ut (prīmum) m. Ind. Perf.) vs. ut (m. Konj.) (ut-2). |
| 127 | vendere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-vendere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 128 | venire | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-venire | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 129 | vertere | 1× lernwort, 1× kasten_stammform | 1 Lemma: L-vertere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 130 | videre | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-videre | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |
| 131 | vincere | 1× lernwort, 2× kasten_stammform | 1 Lemma: L-vincere | Gleiche Grundform und Konjugation; Wiederholung Lernwort -> Stammformenkasten (Perfekt, dann PPP). |

### Von der mechanischen Bildung übersehene Gruppen (Lemma umfasst Einträge außerhalb einer gemeinsamen mechanischen Gruppe)

- L-esse: B1-L01-07, B1-L01-19, B1-L05-12, B1-L13-20 – Stichwörter im Bestand: 'est' | 'sunt' | 'esse' | 'esse'; ohne Gruppe: B1-L01-07, B1-L01-19
- L-quis: B1-L02-07, B1-L03-18, B2-L47-11 – Stichwörter im Bestand: 'quid?' | 'quis?' | 'quī'; ohne Gruppe: B1-L02-07, B1-L03-18
- L-num: B1-L02-21, B2-L47-13 – Stichwörter im Bestand: 'num?' | 'num'; ohne Gruppe: B1-L02-21, B2-L47-13
- L-curare: B1-L03-11, B3-L63-12 – Stichwörter im Bestand: 'cūrāre' | 'cūrāre dare suscipere trādere'; ohne Gruppe: B1-L03-11, B3-L63-12
- L-ego: B1-L03-12, B1-L06-05 – Stichwörter im Bestand: 'ego' | 'mē'; ohne Gruppe: B1-L03-12, B1-L06-05
- L-praebere: B1-L21-19, B3-L55-27 – Stichwörter im Bestand: 'praebēre' | 'sē praebēre'; ohne Gruppe: B1-L21-19, B3-L55-27
- L-an: B2-L28-26, B3-L65-18 – Stichwörter im Bestand: 'an' | 'an?'; ohne Gruppe: B2-L28-26, B3-L65-18
- L-interesse: B2-L40-28, B2-L40-30 – Stichwörter im Bestand: 'interesse' | 'interest'; ohne Gruppe: B2-L40-28, B2-L40-30
- L-utrum-an: B2-L47-12, B2-L47-15 – Stichwörter im Bestand: '' | ''; ohne Gruppe: B2-L47-12, B2-L47-15
- L-ferre: B2-L49-08, B3-L65-12 – Stichwörter im Bestand: 'ferre' | 'fertur/feruntur'; ohne Gruppe: B2-L49-08, B3-L65-12
- L-aliquis: B3-L57-13, B3-L57-14 – Stichwörter im Bestand: 'aliquis' | 'aliquī'; ohne Gruppe: B3-L57-13, B3-L57-14

Hinweis: Die mechanischen Gruppen „rogo“ (Nr. 107) und „operam dare“ (Nr. 75) enthalten nur Wendungen; ubī? (B1-L01-11), quō (B3-L67-18), -ne und die Stichwort-Varianten sōl oriēns/dext(e)r wurden von der mechanischen Bildung falsch oder gar nicht erfasst.

## 7. Neue Lemmata je Lektion

| Band | Lektion | neue Lemmata | Summe bis dahin |
|---|---|---|---|
| 1 | 1 | 26 | 26 |
| 1 | 2 | 23 | 49 |
| 1 | 3 | 21 | 70 |
| 1 | 4 | 24 | 94 |
| 1 | 5 | 22 | 116 |
| 1 | 6 | 19 | 135 |
| 1 | 7 | 23 | 158 |
| 1 | 8 | 21 | 179 |
| 1 | 9 | 26 | 205 |
| 1 | 10 | 23 | 228 |
| 1 | 11 | 21 | 249 |
| 1 | 12 | 18 | 267 |
| 1 | 13 | 18 | 285 |
| 1 | 14 | 21 | 306 |
| 1 | 15 | 18 | 324 |
| 1 | 16 | 18 | 342 |
| 1 | 17 | 14 | 356 |
| 1 | 18 | 17 | 373 |
| 1 | 19 | 19 | 392 |
| 1 | 20 | 17 | 409 |
| 1 | 21 | 18 | 427 |
| 1 | 22 | 9 | 436 |
| 1 | 23 | 10 | 446 |
| 1 | 24 | 6 | 452 |
| 1 | 25 | 0 | 452 |
| 2 | 26 | 23 | 475 |
| 2 | 27 | 21 | 496 |
| 2 | 28 | 22 | 518 |
| 2 | 29 | 20 | 538 |
| 2 | 30 | 18 | 556 |
| 2 | 31 | 18 | 574 |
| 2 | 32 | 18 | 592 |
| 2 | 33 | 18 | 610 |
| 2 | 34 | 19 | 629 |
| 2 | 35 | 19 | 648 |
| 2 | 36 | 18 | 666 |
| 2 | 37 | 19 | 685 |
| 2 | 38 | 22 | 707 |
| 2 | 39 | 17 | 724 |
| 2 | 40 | 21 | 745 |
| 2 | 41 | 20 | 765 |
| 2 | 42 | 16 | 781 |
| 2 | 43 | 18 | 799 |
| 2 | 44 | 15 | 814 |
| 2 | 45 | 13 | 827 |
| 2 | 46 | 21 | 848 |
| 2 | 47 | 14 | 862 |
| 2 | 48 | 15 | 877 |
| 2 | 49 | 17 | 894 |
| 2 | 50 | 15 | 909 |
| 3 | 51 | 18 | 927 |
| 3 | 52 | 19 | 946 |
| 3 | 53 | 20 | 966 |
| 3 | 54 | 19 | 985 |
| 3 | 55 | 21 | 1006 |
| 3 | 56 | 23 | 1029 |
| 3 | 57 | 21 | 1050 |
| 3 | 58 | 24 | 1074 |
| 3 | 59 | 20 | 1094 |
| 3 | 60 | 23 | 1117 |
| 3 | 61 | 18 | 1135 |
| 3 | 62 | 22 | 1157 |
| 3 | 63 | 20 | 1177 |
| 3 | 64 | 18 | 1195 |
| 3 | 65 | 20 | 1215 |
| 3 | 66 | 18 | 1233 |
| 3 | 67 | 19 | 1252 |
| 3 | 68 | 20 | 1272 |

Lektion 25 (Band 1) enthält nur Lektüre-Wortangaben, daher 0 neue Lemmata.

## 8. Wo ein Zweiter nachsehen sollte
- Alle Zusammenlegungen und Trennungen aus Abschnitt 2/3 mit Sicherheit „mittel“.
- Die 43 fachlich zugeordneten Wendungen (davon 37 mit korrigiertem `gehoert_zu`, 4 ohne `gehoert_zu` im Bestand, 2 Beispiel-Wendungen zu utinam mit zusätzlichem velle/nōlle) und die 10 unklaren (Abschnitt 4/5); nur die 240 unveränderten `gehoert_zu`-Zuordnungen wurden per Textabgleich (Kernwort-Stamm im Wendungstext) plausibilisiert, nicht inhaltlich gelesen.
- Wortart-Zuordnung der 408 Lemmata, die weder Verb noch Substantiv sind (Adverb/Partikel/Konjunktion-Grenzfälle, z. B. itaque, igitur, quam, prope, ut „wie“).
- Lemmata mit Stammformen-Stufe „nur_infinitiv“ (30 Verben, überwiegend a-/e-Konjugation ohne Formangabe): Buch gibt dort keine Formen; Perfekt/PPP sind hier nicht aus dem Buch belegt.
