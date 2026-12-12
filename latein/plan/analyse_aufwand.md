# Analyse Aufwand: Lernlast, Stammformen, Engpässe, Lektionslast, Übungsmix
Stand 12.12.2026. Helfer-Ergebnis, VORSCHLAG, ungeprüft. Alle Zahlen kommen aus Skripten in `/home/claude/skripte/analyse_aufwand/` (`a_lernlast.py`, `b_stammformen.py`, `c_graph_bau.py`, `c_metriken.py`, `d_lektion.py`, `e_uebungsmix.py`, `bericht.py`; Zwischenergebnisse `out_a..e.json`). Maschinenlesbar: `analyse_aufwand.json`. Keine bestehende Datei wurde geändert.

**Lesart.** Abschnitte "Fakt" sind aus den Daten gerechnet. Abschnitte "Einschätzung" sind mein Urteil und widerlegbar. "Annahme" markiert, wo ich etwas setzen musste. Stufe = `stufe_v2` aus `wichtigkeit_woerter_v2.json` (1 Kern, 2 wichtig, 3 Rand; ohne Kompositaregel) bzw. `wichtigkeit_grammatik_v2.json`.

## A. Lernlast je Wort (Merkeinheiten)
### A.1 Regel (offen gelegt)
Eine Merkeinheit ist ein Stück, das ein Kind getrennt behalten muss. Je Lemma (1272) gezählt:
| Posten | Punkte | Regel im Skript |
|---|---|---|
| Grundform | 1 | immer |
| weitere Hauptbedeutungen | +1 je | Bedeutungsangaben aller Auftreten; Semikolon (und Zeilenumbruch) trennt Hauptbedeutungen, Komma gilt als Synonym. Gruppen mit gemeinsamem deutschem Wort werden zu einer zusammengelegt (z. B. cum: 4 Gruppen = zeitlich, kausal, konzessiv, adversativ). Formeinträge sind keine Bedeutungen (esse: 2, ego: 1; ferre: 3 von Hand gesetzt) |
| Genus | +1 | wenn nicht ableitbar. Ableitbar nur: -a f, -us m, -um n der a-/o-Deklination (ergänzt: Plural -ae f, -ī m). Alles andere +1, auch 3. Deklination, puer/vir/ager (-er/-ir m), poēta, humus, Doppelgenus m/f |
| Genitiv/Stamm | +1 | wenn der Genitiv-Stamm vom Nominativ abweicht (rēx, rēgis; corpus, corporis; ager, agrī). Kein Punkt bei hostis, hostis; puer, puerī; pauper, pauperis; -or-Wörter ohne Genitivangabe (-or, -ōris regelhaft). u-/e-Deklination: +1 (Klasse nur am Genitiv erkennbar). Adjektive: Genitivstamm abweichend (ingēns, ingentis), Stammänderung (ācer, ācris; pulcher, pulchra), Gen. -īus (ūnus, nūllus …) |
| Stammformen (Verben) | +1 je nicht ableitbarer Form | Perfekt: 0 nur bei v-Perfekt der a-/i-Konjugation und u-Perfekt der e-Konjugation (Muster); alles andere +1 (auch u-Perfekt der a-Konj. wie cubuī, v-Perfekt der e-Konj. wie dēlēvī). PPP: 0 bei -ātum (a), -itum (e), -ītum (i), sonst +1. Konsonantische Konjugation: Perfekt +1, PPP +1. Präsensform (1. Sg.) +1 nur bei -iō-Verben (capiō) und Sonderverben (sum, volō, eō, ferō). Deponentien: Partizip regelmäßig (-ātus/-itus/-ītus) 0, sonst +1. Nur Formen, die das Buch angibt (Lemma-Angabe oder Stammformentabelle); fehlt sie bei a-/e-/i-Verben, gilt das Muster als regelmäßig (angenommen) |
| Kasusrektion | +1 je Typ | Klammerangaben "m. Akk./Dat./Gen./Abl./Inf./Konj./Ind.", "ā/ab", "m. Komparativ"; Präpositionen ohne Angabe (in, sub) +1 (ergänzt) |
| Besonderheiten | +1 je Art | Pluralwort, Deponens, Semideponens, unpersönlich, defektiv, Perfektpräsens, unregelmäßige Steigerung (Superlativ -limus), indeklinabel, nachgestellt (autem, enim, quoque, causā), eigene Pronomen-Deklination (ergänzt), Sonderzahlwort (trēs, ambō, mīlle), Zusatzformen im Eintrag (Gen. Pl. -ium, vīrēs …; ergänzt) |

Nicht gezählt: Wendungen (je Lemma als `wendungen_anzahl` im JSON), Fremd-/Erbwörter, Wortbildung. **Annahme:** Die Regel misst "wie viele getrennte Dinge", nicht "wie schwer ist jedes Ding". Ein Genus-Punkt (Nomen auf -tās f) ist leichter als ein Reduplikationsperfekt, zählt aber gleich.

### A.2 Zahlen (Fakt)
Gesamt **3064** Merkeinheiten über 1272 Lemmata; Mittel 2.41, Median 2, Maximum 9.
| Merkeinheiten | Wörter | Anteil |
|---|---|---|
| 1 | 420 | 33.0 % |
| 2 | 311 | 24.4 % |
| 3 | 274 | 21.5 % |
| 4 | 174 | 13.7 % |
| 5 | 67 | 5.3 % |
| 6 | 17 | 1.3 % |
| 7 | 6 | 0.5 % |
| 8 | 2 | 0.2 % |
| 9 | 1 | 0.1 % |

| Posten | Summe über alle Wörter | Anteil an Gesamtlast |
|---|---|---|
| grundform | 1272 | 42 % |
| stammformen | 601 | 20 % |
| bedeutungen_weitere | 560 | 18 % |
| genus | 215 | 7 % |
| genitiv_stamm | 188 | 6 % |
| besonderheiten | 133 | 4 % |
| rektion | 95 | 3 % |

| Wortart | Wörter | Σ | Mittel |
|---|---|---|---|
| verb | 457 | 1394 | 3.05 |
| substantiv | 407 | 1003 | 2.46 |
| adjektiv | 173 | 272 | 1.57 |
| adverb | 107 | 131 | 1.22 |
| pronomen | 28 | 71 | 2.54 |
| praeposition | 24 | 62 | 2.58 |
| subjunktion | 20 | 42 | 2.10 |
| verb (unpersoenlich) | 6 | 19 | 3.17 |
| konjunktion | 14 | 18 | 1.29 |
| partikel | 14 | 18 | 1.29 |
| mehrwortausdruck | 10 | 15 | 1.50 |
| numerale | 7 | 11 | 1.57 |
| verb (defektiv) | 3 | 6 | 2.00 |
| interjektion | 1 | 1 | 1.00 |
| adverb/praeposition | 1 | 1 | 1.00 |

**Fakt:** Verben tragen 46 % der Gesamtlast bei 37 % der Wörter; 42 % der Verb-Last sind Stammformen.

### A.3 Die 60 teuersten Wörter (Fakt)
Gleichstand (5 Punkte: 67 Wörter) sortiere ich nach Stufe (Kern zuerst), dann Lektion; der Schnitt bei Rang 60 liegt mitten in dieser Gruppe.
| Rang | Wort | Art | Lekt. | Stufe | Σ | Aufschlüsselung |
|---|---|---|---|---|---|---|
| 1 | dēficere | verb | 58 | wichtig | 9 | 1 Grundform + 2 Bed + 3 Stammf + 3 Rekt |
| 2 | ratiō | subst | 56 | Kern | 8 | 1 Grundform + 5 Bed + 1 Genus + 1 Gen/Stamm |
| 3 | interesse | verb | 40 | wichtig | 8 | 1 Grundform + 3 Bed + 2 Stammf + 2 Rekt |
| 4 | vīs | subst | 17 | Kern | 7 | 1 Grundform + 2 Bed + 1 Genus + 1 Gen/Stamm + 2 Bes |
| 5 | virtūs | subst | 32 | Kern | 7 | 1 Grundform + 4 Bed + 1 Genus + 1 Gen/Stamm |
| 6 | cum | subju | 37 | Kern | 7 | 1 Grundform + 4 Bed + 2 Rekt |
| 7 | cūrāre | verb | 3 | wichtig | 7 | 1 Grundform + 5 Bed + 1 Rekt |
| 8 | dēferre | verb | 51 | wichtig | 7 | 1 Grundform + 3 Bed + 3 Stammf |
| 9 | praeterīre | verb | 21 | Rand | 7 | 1 Grundform + 2 Bed + 3 Stammf + 1 Rekt |
| 10 | petere | verb | 7 | Kern | 6 | 1 Grundform + 3 Bed + 2 Stammf |
| 11 | fīnis | subst | 30 | Kern | 6 | 1 Grundform + 3 Bed + 1 Genus + 1 Bes |
| 12 | ops | subst | 33 | Kern | 6 | 1 Grundform + 2 Bed + 1 Genus + 1 Gen/Stamm + 1 Bes |
| 13 | ferre | verb | 49 | Kern | 6 | 1 Grundform + 2 Bed + 3 Stammf |
| 14 | afficere | verb | 8 | wichtig | 6 | 1 Grundform + 1 Bed + 3 Stammf + 1 Rekt |
| 15 | suscipere | verb | 18 | wichtig | 6 | 1 Grundform + 2 Bed + 3 Stammf |
| 16 | adīre | verb | 21 | wichtig | 6 | 1 Grundform + 2 Bed + 3 Stammf |
| 17 | cōnficere | verb | 36 | wichtig | 6 | 1 Grundform + 2 Bed + 3 Stammf |
| 18 | committere | verb | 41 | wichtig | 6 | 1 Grundform + 3 Bed + 2 Stammf |
| 19 | contendere | verb | 44 | wichtig | 6 | 1 Grundform + 3 Bed + 2 Stammf |
| 20 | superesse | verb | 53 | wichtig | 6 | 1 Grundform + 3 Bed + 2 Stammf |
| 21 | continēre | verb | 57 | wichtig | 6 | 1 Grundform + 3 Bed + 1 Stammf + 1 Rekt |
| 22 | meminisse | verb | 65 | wichtig | 6 | 1 Grundform + 2 Stammf + 2 Rekt + 1 Bes |
| 23 | prōspicere | verb | 42 | Rand | 6 | 1 Grundform + 2 Bed + 3 Stammf |
| 24 | perspicere | verb | 48 | Rand | 6 | 1 Grundform + 2 Bed + 3 Stammf |
| 25 | obīre | verb | 53 | Rand | 6 | 1 Grundform + 1 Bed + 3 Stammf + 1 Rekt |
| 26 | praeferre | verb | 65 | Rand | 6 | 1 Grundform + 2 Bed + 3 Stammf |
| 27 | esse | verb | 1 | Kern | 5 | 1 Grundform + 1 Bed + 3 Stammf |
| 28 | cupere | verb | 4 | Kern | 5 | 1 Grundform + 3 Stammf + 1 Rekt |
| 29 | agere | verb | 6 | Kern | 5 | 1 Grundform + 2 Bed + 2 Stammf |
| 30 | fugere | verb | 6 | Kern | 5 | 1 Grundform + 1 Bed + 2 Stammf + 1 Rekt |
| 31 | mittere | verb | 6 | Kern | 5 | 1 Grundform + 2 Bed + 2 Stammf |
| 32 | licet | verb  | 8 | Kern | 5 | 1 Grundform + 1 Bed + 2 Rekt + 1 Bes |
| 33 | cōgnōscere | verb | 11 | Kern | 5 | 1 Grundform + 2 Bed + 2 Stammf |
| 34 | perdere | verb | 13 | Kern | 5 | 1 Grundform + 2 Bed + 2 Stammf |
| 35 | urbs | subst | 13 | Kern | 5 | 1 Grundform + 1 Bed + 1 Genus + 1 Gen/Stamm + 1 Bes |
| 36 | accipere | verb | 21 | Kern | 5 | 1 Grundform + 1 Bed + 3 Stammf |
| 37 | ars | subst | 21 | Kern | 5 | 1 Grundform + 1 Bed + 1 Genus + 1 Gen/Stamm + 1 Bes |
| 38 | capere | verb | 22 | Kern | 5 | 1 Grundform + 1 Bed + 3 Stammf |
| 39 | aciēs | subst | 26 | Kern | 5 | 1 Grundform + 2 Bed + 1 Genus + 1 Gen/Stamm |
| 40 | vultus | subst | 26 | Kern | 5 | 1 Grundform + 2 Bed + 1 Genus + 1 Gen/Stamm |
| 41 | gēns | subst | 33 | Kern | 5 | 1 Grundform + 1 Bed + 1 Genus + 1 Gen/Stamm + 1 Bes |
| 42 | pars | subst | 36 | Kern | 5 | 1 Grundform + 1 Bed + 1 Genus + 1 Gen/Stamm + 1 Bes |
| 43 | sōl | subst | 36 | Kern | 5 | 1 Grundform + 3 Bed + 1 Genus |
| 44 | crīmen | subst | 42 | Kern | 5 | 1 Grundform + 2 Bed + 1 Genus + 1 Gen/Stamm |
| 45 | cīvitās | subst | 43 | Kern | 5 | 1 Grundform + 2 Bed + 1 Genus + 1 Gen/Stamm |
| 46 | iuvāre | verb | 44 | Kern | 5 | 1 Grundform + 1 Bed + 2 Stammf + 1 Rekt |
| 47 | caēdes | subst | 46 | Kern | 5 | 1 Grundform + 1 Bed + 1 Genus + 1 Gen/Stamm + 1 Bes |
| 48 | referre | verb | 49 | Kern | 5 | 1 Grundform + 1 Bed + 3 Stammf |
| 49 | patī | verb | 63 | Kern | 5 | 1 Grundform + 1 Bed + 2 Stammf + 1 Bes |
| 50 | fierī | verb | 64 | Kern | 5 | 1 Grundform + 1 Bed + 2 Stammf + 1 Bes |
| 51 | convenīre | verb | 10 | wichtig | 5 | 1 Grundform + 2 Bed + 2 Stammf |
| 52 | compōnere | verb | 13 | wichtig | 5 | 1 Grundform + 2 Bed + 2 Stammf |
| 53 | īnstituere | verb | 14 | wichtig | 5 | 1 Grundform + 2 Bed + 2 Stammf |
| 54 | subīre | verb | 21 | wichtig | 5 | 1 Grundform + 1 Bed + 3 Stammf |
| 55 | opprimere | verb | 27 | wichtig | 5 | 1 Grundform + 2 Bed + 2 Stammf |
| 56 | parĕre | verb | 28 | wichtig | 5 | 1 Grundform + 1 Bed + 3 Stammf |
| 57 | trānsīre | verb | 29 | wichtig | 5 | 1 Grundform + 3 Stammf + 1 Rekt |
| 58 | flēre | verb | 33 | wichtig | 5 | 1 Grundform + 2 Bed + 2 Stammf |
| 59 | commovēre | verb | 35 | wichtig | 5 | 1 Grundform + 2 Bed + 2 Stammf |
| 60 | respicere | verb | 37 | wichtig | 5 | 1 Grundform + 1 Bed + 3 Stammf |

### A.4 Vergleich mit der Wichtigkeitsstufe
| Stufe | Wörter | Σ Last | Mittel | davon teuer (≥4) |
|---|---|---|---|---|
| 1 Kern | 427 | 1056 | 2.47 | 92 |
| 2 wichtig | 586 | 1430 | 2.44 | 134 |
| 3 Rand | 259 | 578 | 2.23 | 41 |

**Fakt:** "teuer" = mindestens 4 Merkeinheiten (oberes Fünftel: 267 Wörter = 21 %). Kern und Rand kosten im Mittel ähnlich viel (Rand etwas weniger); die Last hängt kaum an der Wichtigkeit. Mit Kompositaregel (`stufe_v2_mit_komposita`) bliebe Rand mit 233 Wörtern, davon teuer 30.
**Teuer UND Kern (92 Wörter; hier muss am meisten geübt werden)**, sortiert nach Last, Klammer: Merkeinheiten, Lektion:

ratiō (8, L56); vīs (7, L17); virtūs (7, L32); cum (7, L37); petere (6, L7); fīnis (6, L30); ops (6, L33); ferre (6, L49); esse (5, L1); cupere (5, L4); fugere (5, L6); agere (5, L6); mittere (5, L6); licet (5, L8); cōgnōscere (5, L11); urbs (5, L13); perdere (5, L13); ars (5, L21); accipere (5, L21); capere (5, L22); aciēs (5, L26); vultus (5, L26); gēns (5, L33); pars (5, L36); sōl (5, L36); crīmen (5, L42); cīvitās (5, L43); iuvāre (5, L44); caēdes (5, L46); referre (5, L49); patī (5, L63); fierī (5, L64); gaudēre (4, L1); quis, quid (4, L2); colere (4, L4); facere (4, L4); incipere (4, L5); adesse (4, L5); abesse (4, L5); posse (4, L6); vōx (4, L7); crēdere (4, L7); corpus (4, L8); dē (4, L9); in (4, L9); is (4, L10); mōs (4, L11); scelus (4, L12); parāre (4, L12); quaerere (4, L12); invenīre (4, L12); iter (4, L15); mōns (4, L15); movēre (4, L15); trādere (4, L16); ager (4, L16); rapere (4, L16); iubēre (4, L17); pōnere (4, L18); tollere (4, L19); caput (4, L19); cēdere (4, L20); īre (4, L21); redīre (4, L21); nox (4, L22); mare (4, L22); gerere (4, L26); rēs (4, L26); fidēs (4, L26); manus (4, L26); comes (4, L28); eques (4, L29); agmen (4, L30); prō (4, L32); recipere (4, L35); laus (4, L35); sentīre (4, L36); ut (4, L38); nē (4, L38); cōgere (4, L39); ipse (4, L40); ōs (4, L40); impetus (4, L40); tegere (4, L44); sēdēs (4, L48); ōrdō (4, L49); inde (4, L55); prīnceps (4, L59); ūtī (4, L59); morī (4, L60); sequī (4, L62); quisquis (4, L66)

Wortarten: verb 43, substantiv 37, pronomen 4, subjunktion 3, praeposition 3, verb (unpersoenlich) 1, adverb 1

**Teuer UND Rand (41 Wörter; hier lohnt Aufwand am wenigsten)**:

praeterīre (7, L21); prōspicere (6, L42); perspicere (6, L48); obīre (6, L53); praeferre (6, L65); inīre (5, L21); temperāre (5, L33); complēre (5, L34); conicere (5, L40); perferre (5, L49); cubāre (5, L52); efferre (5, L54); valētūdō (5, L56); attingere (5, L56); īnsequī (5, L67); torquēre (4, L17); exstinguere (4, L28); flectere (4, L28); calamitās (4, L34); subicere (4, L45); cōnscius (4, L46); nex (4, L46); incēdere (4, L47); dēspicere (4, L47); pudet (4, L47); obicere (4, L48); cōnspectus (4, L49); indūcere (4, L51); cōnscrībere (4, L51); ēicere (4, L53); adiungere (4, L53); versārī (4, L58); porrigere (4, L58); secāre (4, L59); conquīrere (4, L60); tuērī (4, L63); facultās (4, L64); cōnsuēscere (4, L65); īnscrībere (4, L67); admīrārī (4, L68); circumspicere (4, L68)

Wortarten: verb 34, substantiv 5, adjektiv 1, verb (unpersoenlich) 1

**Einschätzung A.** (1) Die 92 Kern-Teuren sind 43 Verben und 37 Substantive. Verben: unregelmäßige Grundverben (petere, cupere, fugere, agere, mittere, cōgnōscere, perdere, accipere, capere, iuvāre, ferre, esse). Substantive: 3. Deklination mit mehreren Bedeutungen, Genus und Stamm (ratiō, vīs, virtūs, fīnis, urbs, ars). Das sind die Karten, die mehr Wiederholungen brauchen als der Durchschnitt: Wiederholungszahl etwa proportional zu den Merkeinheiten, nicht je Wort gleich. (2) Die 41 Rand-Teuren sind zu 34 Verben, überwiegend Komposita (praeterīre, prōspicere, perspicere, obīre, praeferre, perferre, efferre). Bei ihnen lohnt es, nur die Bedeutung zu lernen und die Stammformen aus dem Grundverb abzuleiten (siehe B.4). (3) Die Zählregel überschätzt Bedeutungsgruppen bei Wörtern mit Gerundiv-Konstruktionen (cūrāre: +5) und erfasst Rektionsfehler nur, wenn das Buch die Rektion ausweist; Zahlen nur als Rangfolge nutzen, nicht als Zeitmaß.

## B. Stammformen gezielt
### B.1 Verben je Konjugation und Regelmäßigkeit (Fakt)
466 Verb-Lemmata. "regelmäßig" = Stammform-Punkte 0 nach der A-Regel. "belegt" = das Buch gibt Perfekt/PPP an und sie passen zum Muster; "angenommen" = das Buch gibt keine Stammformen an (nur Infinitiv/Präsens), Muster unterstellt.
| Gruppe | Verben | regelmäßig | davon belegt | davon angenommen | unregelmäßig | Sonder/ohne Wertung | Σ Stammform-Punkte |
|---|---|---|---|---|---|---|---|
| a-Konjugation | 113 | 103 | 1 | 102 | 10 | 0 | 14 |
| e-Konjugation | 52 | 23 | 3 | 20 | 29 | 0 | 48 |
| i-Konjugation | 22 | 10 | 1 | 9 | 12 | 0 | 23 |
| kons. Konjugation | 158 | 1 | 1 | 0 | 157 | 0 | 296 |
| kons. Konjugation ĭ-Stamm (capiō) | 32 | 0 | 0 | 0 | 32 | 0 | 93 |
| Deponens a-Konj. | 13 | 13 | 13 | 0 | 0 | 0 | 0 |
| Deponens e-/i-Konj. | 11 | 4 | 4 | 0 | 7 | 0 | 7 |
| Deponens kons. | 13 | 0 | 0 | 0 | 13 | 0 | 15 |
| Semideponens (gaudēre, solēre, audēre, cōnfīdere, revertī, fierī) | 6 | 0 | 0 | 0 | 5 | 1 | 7 |
| Sonderverben: esse-Familie 9, īre-Familie 11, ferre-Familie 12, velle/nōlle/mālle 3, Perfektpräsens 2 | 37 | 0 | 0 | 0 | 0 | 37 | 98 |
| unpersönlich/defektiv | 9 | 0 | 0 | 0 | 0 | 9 | 0 |

**Fakt:** Stammform-Punkte gesamt 601; die konsonantische Konjugation (inkl. ĭ-Stamm) trägt 389 davon.

### B.2 Perfektbildungsarten (Fakt, Skriptklassifikation nach Oberfläche)
| Perfektart | Verben | Anteil | verteilt auf |
|---|---|---|---|
| s-Perfekt | 76 | 23 % | kons 58, e 10, kons_i 6, i 2 |
| Dehnungsperfekt | 52 | 16 % | kons_i 20, kons 13, e 7, i 7, a 2, sonder_perfektpraesens 2, kons_dep 1 |
| Perfekt ohne Veraenderung | 43 | 13 % | kons 30, sonder_ire 11, e 1, i 1 |
| u-Perfekt | 39 | 12 % | kons 11, e 10, sonder_esse 9, sonder_velle 3, kons_i 3, a 2, i 1 |
| Deponens-Partizip | 36 | 11 % | a_dep 13, kons_dep 11, e_dep 8, i_dep 2, kons_i_dep 2 |
| Reduplikationsperfekt | 35 | 11 % | kons 27, a 6, e 1, kons_i 1 |
| v-Perfekt | 24 | 7 % | kons 16, e 3, i 2, kons_i 2, a 1 |
| Suppletiv | 13 | 4 % | sonder_ferre 12, kons 1 |
| Semideponens-Partizip | 5 | 2 % | e 3, kons 1, sonder_fieri 1 |
| Sonstiges | 1 | 0 % | kons 1 |

Das Skript klassifiziert nach der Form (Perfekt gegen Präsensstamm: gleich = ohne Veränderung; nur Länge verschieden = Dehnung; -sī/-xī = s; -uī = u; -vī = v; Reduplikationssilbe). Es wurde gegen die Gruppenüberschriften der Stammformentabellen des Buchs (291 Verben) geprüft; Abweichungen (alle Zweifelsfälle):
| Verb | Skript | Buch (Tabellengruppe) | Lesart |
|---|---|---|---|
| respondēre, respondeō, respondī, respōnsum | Perfekt ohne Veraenderung | Reduplikationsperfekt | Buch ordnet nach dem Simplex ein (Reduplikation im Simplex, im Kompositum verloren) |
| occurrere, occurrō, occurrī, occursum | Perfekt ohne Veraenderung | Reduplikationsperfekt | Buch ordnet nach dem Simplex ein (Reduplikation im Simplex, im Kompositum verloren) |
| dēsinere, dēsinō, dēsiī, dēsitum | Perfekt ohne Veraenderung | v-Perfekt | Kontraktion/Sonderfall |
| occīdere, occīdō, occīdī, occīsum | Perfekt ohne Veraenderung | Reduplikationsperfekt | Buch ordnet nach dem Simplex ein (Reduplikation im Simplex, im Kompositum verloren) |
| occidere, óccidō, óccidī, occīsum | Perfekt ohne Veraenderung | Reduplikationsperfekt | Buch ordnet nach dem Simplex ein (Reduplikation im Simplex, im Kompositum verloren) |
| ostendere, ostendō, ostendī, ostentum | Perfekt ohne Veraenderung | Reduplikationsperfekt | Buch ordnet nach dem Simplex ein (Reduplikation im Simplex, im Kompositum verloren) |
| comperīre, comperiō, cómperī, compertum | Perfekt ohne Veraenderung | Reduplikationsperfekt | Buch ordnet nach dem Simplex ein (Reduplikation im Simplex, im Kompositum verloren) |
| reperīre, reperiō, répperī, repertum | Dehnungsperfekt | Reduplikationsperfekt | Buch ordnet nach dem Simplex ein (Reduplikation im Simplex, im Kompositum verloren) |
| contendere, contendō, contendī, contentum | Perfekt ohne Veraenderung | Reduplikationsperfekt | Buch ordnet nach dem Simplex ein (Reduplikation im Simplex, im Kompositum verloren) |
| succurrere, succurrō, succurrī, succursum | Perfekt ohne Veraenderung | Reduplikationsperfekt | Buch ordnet nach dem Simplex ein (Reduplikation im Simplex, im Kompositum verloren) |

Alle übrigen Verben mit Tabellenzeile stimmen mit dem Buch überein. Deponentien, Sonderkonjugationen und Perfektpräsentien führt das Buch als eigene Gruppen und sind hier getrennt gezählt. **Annahme:** Für die Lerngruppen gilt die Oberfläche (was das Kind sieht), nicht die Herkunft (ostendī, contendī, occurrī, succurrī, respondī zählen als "ohne Veränderung", obwohl das Buch sie unter Reduplikation führt).

### B.3 Lerngruppen (Verben mit demselben Muster) und Vorschlag für Reihen
Gruppiert nach Konjugation und Perfektart, bei s- und Dehnungsperfekt nach Untermuster. Klammer: Lektion der Einführung, Stufe (1 Kern, 2 wichtig, 3 Rand). Nur Reihen mit Stammform-Punkten; die Musterreihen (M) sind Regel, nicht Liste.
| Reihe | Verben | davon Kern | Σ Punkte |
|---|---|---|---|
| D Deponens/Semideponens a | 13 | 0 | 0 |
| D Deponens/Semideponens e/i | 14 | 3 | 10 |
| D Deponens/Semideponens kons. | 15 | 6 | 17 |
| M Muster a-Konjugation (v-Perfekt, regelmaessig) | 1 | 1 | 0 |
| M Muster e-Konjugation (u-Perfekt, regelmaessig) | 10 | 2 | 7 |
| M Muster i-Konjugation (v-Perfekt, regelmaessig) | 2 | 1 | 1 |
| M Muster ohne Buchangabe (a) | 102 | 11 | 0 |
| M Muster ohne Buchangabe (e) | 20 | 5 | 0 |
| M Muster ohne Buchangabe (i) | 9 | 2 | 0 |
| M Muster ohne Buchangabe (kons) | 1 | 0 | 0 |
| P1 s-Perfekt auf -nsī | 4 | 2 | 6 |
| P1 s-Perfekt auf -psī | 6 | 1 | 12 |
| P1 s-Perfekt auf -ssī | 12 | 4 | 24 |
| P1 s-Perfekt auf -sī | 18 | 2 | 35 |
| P1 s-Perfekt auf -xī | 36 | 5 | 76 |
| P2 Dehnungsperfekt Perfektstamm mit Kurzvokal (Ablaut) | 2 | 1 | 5 |
| P2 Dehnungsperfekt Perfektstamm mit ā | 1 | 0 | 2 |
| P2 Dehnungsperfekt Perfektstamm mit ē | 33 | 11 | 83 |
| P2 Dehnungsperfekt Perfektstamm mit ī | 5 | 3 | 10 |
| P2 Dehnungsperfekt Perfektstamm mit ō | 2 | 1 | 4 |
| P2 Dehnungsperfekt Perfektstamm mit ū | 6 | 2 | 12 |
| P3 Perfekt ohne Veraenderung (-uere: ja) | 8 | 0 | 14 |
| P3 Perfekt ohne Veraenderung (-uere: nein) | 24 | 3 | 46 |
| P4 Reduplikationsperfekt: andere Reduplikation | 16 | 4 | 28 |
| P4 Reduplikationsperfekt: dare-/-dere (dedī, -didī) | 13 | 6 | 24 |
| P4 Reduplikationsperfekt: stāre/sistere (stetī, -stitī) | 6 | 1 | 6 |
| P5 u-Perfekt der a-Konjugation (Ausreisser zum Muster) | 2 | 0 | 4 |
| P5 u-Perfekt der i-Konjugation (Ausreisser zum Muster) | 1 | 0 | 2 |
| P5 u-Perfekt der kons.-Konjugation | 14 | 3 | 30 |
| P6 v-Perfekt der e-Konjugation (Ausreisser zum Muster) | 3 | 0 | 6 |
| P6 v-Perfekt der kons.-Konjugation | 18 | 4 | 34 |
| S Perfektpraesens (meminisse, ōdisse) | 2 | 0 | 4 |
| S Sonderverb esse-Familie | 9 | 4 | 19 |
| S Sonderverb ferre-Familie | 12 | 2 | 36 |
| S Sonderverb fierī | 1 | 1 | 2 |
| S Sonderverb velle/nōlle/mālle | 3 | 3 | 6 |
| S Sonderverb īre-Familie | 11 | 2 | 33 |
| X Sonderfall: defektiv | 3 | 1 | 0 |
| X Sonderfall: unpersoenlich | 6 | 1 | 0 |
| X Sonstiges | 1 | 0 | 1 |
| X Suppletiv | 1 | 1 | 2 |

**D Deponens/Semideponens a** (13)

arbitrārī–arbitrātus sum (L58,S2); cōnārī–cōnātus sum (L58,S2); mīrārī–mīrātus sum (L58,S2); opīnārī–opīnātus sum (L58,S3); precārī–precātus sum (L58,S2); versārī–versātus sum (L58,S3); minārī–minātus sum (L60,S2); venerārī–venerātus sum (L60,S3); hortārī–hortātus sum (L61,S2); morārī–morātus sum (L61,S2); philosophārī–philosophātus sum (L64,S3); admīrārī–admīrātus sum (L68,S3); contemplārī–contemplātus sum (L68,S3)

**D Deponens/Semideponens e/i** (14)

gaudēre–gāvīsus sum (L1,S1); solēre–solitus sum (L37,S1); fatērī–fassus sum (L58,S2); intuērī–intuitus sum (L58,S3); pollicērī–pollicitus sum (L58,S2); verērī–veritus sum (L58,S2); orīrī–ortus sum (L59,S2); querī–questus sum (L59,S2); rērī–ratus sum (L59,S2); audēre–ausus sum (L60,S1); cōnfitērī–cōnfessus sum (L60,S2); vidērī–vīsus sum (L60,S2); experīrī–expertus sum (L61,S2); tuērī, tueor (L63,S3)

**D Deponens/Semideponens kons.** (15)

cōnsequī–cōnsecūtus sum (L59,S2); loquī–locūtus sum (L59,S1); proficīscī–profectus sum (L59,S2); ūtī–ūsus sum (L59,S1); cōnfīdere–cōnfīsus sum (L60,S2); morī–mortuus sum (L60,S1); revertī–revertī (L60,S2); sequī–secūtus sum (L62,S1); patī–passus sum (L63,S1); īrāscī–īrātus sum (L64,S2); adipīscī–adeptus sum (L67,S2); fruī–frūctus sum (L67,S2); nāscī–nātus sum (L67,S1); īnsequī–īnsecūtus sum (L67,S3); alloquī–allocūtus sum (L68,S3)

**P1 s-Perfekt auf -nsī** (4)

sentīre–sēnsī–sēnsum (L36,S1); remanēre–remānsī (L39,S3); manēre–mānsī (L41,S1); cōnsentīre–cōnsēnsī–cōnsēnsum (L68,S3)

**P1 s-Perfekt auf -psī** (6)

sūmere–sūmpsī–sūmptum (L11,S1); scrībere–scrīpsī–scrīptum (L31,S2); cōnscrībere–cōnscrīpsī–cōnscrīptum (L51,S3); contemnere–contempsī–contemptum (L57,S2); cōnsūmere–cōnsūmpsī–cōnsūmptum (L58,S2); īnscrībere–īnscrīpsī–īnscrīptum (L67,S3)

**P1 s-Perfekt auf -ssī** (12)

dēcēdere–dēcessī–dēcessum (L8,S2); accēdere–accessī–accessum (L13,S2); iubēre–iūssī–iussum (L17,S1); cēdere–cessī–cessum (L20,S1); gerere–gessī–gestum (L26,S1); opprimere–oppressī–oppressum (L27,S2); discēdere–discessī–discessum (L40,S2); concēdere–concessī–concessum (L43,S2); prōcēdere–prōcessī–prōcessum (L45,S2); incēdere–incessī–incessum (L47,S3); excēdere–excessī–excessum (L55,S3); premere–pressī–pressum (L67,S1)

**P1 s-Perfekt auf -sī** (18)

rīdēre–rīsī–rīsum (L2,S2); claudere–clausī–clausum (L5,S2); mittere–mīsī–missum (L6,S1); āmittere–āmīsī–āmissum (L9,S1); torquēre–torsī–tortum (L17,S3); dēmittere–dēmīsī–dēmissum (L19,S3); permittere–permīsī–permissum (L20,S2); ārdēre–ārsī (L22,S2); prōmittere–prōmīsī–prōmissum (L27,S2); dīmittere–dīmīsī–dīmissum (L32,S2); praemittere–praemīsī–praemissum (L40,S3); committere–commīsī–commissum (L41,S2); persuādēre–persuāsī–persuāsum (L41,S2); laedere–laesī–laesum (L43,S2); spargere–sparsī–sparsum (L49,S2); omittere–omīsī–omissum (L55,S2); suādēre–suāsī–suāsum (L61,S3); haerēre–haesī–(haesūrus) (L67,S3)

**P1 s-Perfekt auf -xī** (36)

dīcere–dīxī–dictum (L4,S1); intellegere–intellēxī–intellēctum (L7,S2); dīligere–dīlēxī–dīlēctum (L10,S2); pergere–perrēxī (L13,S2); cōnspicere–cōnspēxī–cōnspectum (L15,S2); dūcere–dūxī–ductum (L15,S1); neglegere–neglēxī–neglēctum (L15,S2); fingere–fīnxī–fictum (L16,S2); vīvere–vīxī (L16,S1); augēre–auxī–auctum (L19,S2); regere–rēxī–rēctum (L27,S2); exstinguere–exstīnxī–exstīnctum (L28,S3); flectere–flexī–flexum (L28,S3); trahere–trāxī–tractum (L34,S1); abdūcere–abdūxī–abductum (L36,S3); respicere–respexī–respectum (L37,S2); surgere–surrēxī–surrēctum (L37,S2); coniungere–coniūnxī–coniūnctum (L38,S2); redūcere–redūxī–reductum (L41,S2); prōspicere–prōspexī–prōspectum (L42,S3); tegere–tēxī–tēctum (L44,S1); addūcere–addūxī–adductum (L46,S2); dēspicere–dēspexī–dēspectum (L47,S3); perspicere–perspexī–perspectum (L48,S3); indūcere–indūxī–inductum (L51,S3); adiungere–adiūnxī–adiūnctum (L53,S3); iungere–iūnxī–iūnctum (L55,S2); porrigere–porrēxī–porrēctum (L58,S3); dēdūcere–dēdūxī–dēductum (L60,S2); exstruere–exstrūxī–exstrūctum (L62,S3); cingere–cīnxī–cīnctum (L63,S2); ēdīcere–ēdīxī–ēdictum (L63,S2); ērigere–ērēxī–ērēctum (L63,S3); īnstruere–īnstrūxī–īnstrūctum (L65,S2); circumspicere–circumspexī–circumspectum (L68,S3); prōdūcere–prōdūxī–prōductum (L68,S3)

**P2 Dehnungsperfekt Perfektstamm mit Kurzvokal (Ablaut)** (2)

incipere–coepī–coeptum (L5,S1); reperīre–répperī–repertum (L42,S2)

**P2 Dehnungsperfekt Perfektstamm mit ā** (1)

cavēre–cāvī–cautum (L38,S2)

**P2 Dehnungsperfekt Perfektstamm mit ē** (33)

sedēre–sēdī–sessum (L1,S2); venīre–vēnī–ventum (L2,S1); emere–ēmī–ēmptum (L4,S2); facere–fēcī–factum (L4,S1); agere–ēgī–āctum (L6,S1); afficere–affēcī–affectum (L8,S2); convenīre–convēnī–conventum (L10,S2); possidēre–possēdī–possessum (L10,S2); invenīre–invēnī–inventum (L12,S1); suscipere–suscēpī–susceptum (L18,S2); accipere–accēpī–acceptum (L21,S1); capere–cēpī–captum (L22,S1); colligere–collēgī–collēctum (L29,S2); pervenīre–pervēnī–perventum (L29,S1); legere–lēgī–lēctum (L31,S1); frangere–frēgī–frāctum (L32,S1); adicere–adiēcī–adiectum (L34,S2); recipere–recēpī–receptum (L35,S1); cōnficere–cōnfēcī–cōnfectum (L36,S2); cōnsīdere–cōnsēdī–cōnsessum (L37,S2); ēvenīre–ēvēnī–ēventum (L37,S2); cōgere–coēgī–coāctum (L39,S1); conicere–coniēcī–coniectum (L40,S3); perficere–perfēcī–perfectum (L45,S2); subicere–subiēcī–subiectum (L45,S3); obicere–obiēcī–obiectum (L48,S3); ēicere–ēiēcī–ēiectum (L53,S3); advenīre–advēnī–adventum (L56,S2); dēficere–dēfēcī–dēfectum (L58,S2); efficere–effēcī–effectum (L61,S2); excipere–excēpī–exceptum (L61,S2); praecipere–praecēpī–praeceptum (L62,S2); exigere–exēgī–exāctum (L65,S2)

**P2 Dehnungsperfekt Perfektstamm mit ī** (5)

vidēre–vīdī–vīsum (L5,S1); relinquere–relīquī–relictum (L6,S1); convincere–convīcī–convictum (L7,S3); vincere–vīcī–victum (L7,S1); prōvidēre–prōvīdī–prōvīsum (L42,S2)

**P2 Dehnungsperfekt Perfektstamm mit ō** (2)

movēre–mōvī–mōtum (L15,S1); commovēre–commōvī–commōtum (L35,S2)

**P2 Dehnungsperfekt Perfektstamm mit ū** (6)

effugere–effūgī (L5,S2); fugere–fūgī (L6,S1); adiuvāre–adiūvī–adiūtum (L27,S2); fundere–fūdī–fūsum (L36,S2); iuvāre–iūvī–iūtum (L44,S1); corrumpere–corrūpī–corruptum (L46,S2)

**P3 Perfekt ohne Veraenderung (-uere: ja)** (8)

īnstituere–īnstituī–īnstitūtum (L14,S2); ruere–ruī (L20,S3); restituere–restituī–restitūtum (L21,S2); tribuere–tribuī–tribūtum (L34,S3); metuere–metuī (L35,S2); cōnstituere–cōnstituī–cōnstitūtum (L43,S2); statuere–statuī–statūtum (L44,S2); minuere–minuī–minūtum (L58,S3)

**P3 Perfekt ohne Veraenderung (-uere: nein)** (24)

respondēre–respondī–respōnsum (L3,S2); incendere–incendī–incēnsum (L4,S2); occurrere–occurrī–occursum (L6,S2); comprehendere–comprehendī–comprehēnsum (L7,S2); dēsinere–dēsiī–dēsitum (L11,S2); bibere–bibī (L12,S2); dēscendere–dēscendī–dēscēnsum (L12,S2); reprehendere–reprehendī–reprehēnsum (L13,S3); dēfendere–dēfendī–dēfēnsum (L20,S2); vertere–vertī–versum (L23,S1); animadvertere–animadvertī–animadversum (L30,S2); occīdere–occīdī–occīsum (L30,S2); occidere–óccidī–occīsum (L32,S2); ostendere–ostendī–ostentum (L33,S1); ascendere–ascendī–ascēnsum (L36,S2); comperīre–cómperī–compertum (L36,S3); convertere–convertī–conversum (L37,S2); solvere–solvī–solūtum (L38,S1); contendere–contendī–contentum (L44,S2); āvertere–āvertī–āversum (L48,S3); vīsere–vīsī (L50,S3); volvere–volvī–volūtum (L52,S2); succurrere–succurrī–succursum (L61,S3); ēvertere–ēvertī–ēversum (L63,S3)

**P4 Reduplikationsperfekt: andere Reduplikation** (16)

pārēre–peperī–partum (L2,S2); pōscere–popōscī (L4,S1); currere–cucurrī–cursum (L9,S2); parcere–pepercī (L14,S1); tangere–tetigī–tāctum (L15,S2); fallere–fefellī (L27,S2); pellere–pepulī–pulsum (L27,S2); parere–peperī–partum (L28,S2); discere–didicī (L31,S1); expellere–expulī–expulsum (L34,S2); impellere–impulī–impulsum (L34,S2); repellere–reppulī–repulsum (L36,S2); cadere–cécidī (L38,S1); tendere–tetendī–tentum (L39,S2); contingere–contigī–contāctum (L48,S2); attingere–attigī–attāctum (L56,S3)

**P4 Reduplikationsperfekt: dare-/-dere (dedī, -didī)** (13)

vendere–vendidī–venditum (L4,S3); dare–dedī–datum (L6,S1); crēdere–crēdidī–crēditum (L7,S1); abdere–abdidī–abditum (L9,S3); perdere–perdidī–perditum (L13,S1); condere–condidī–conditum (L15,S2); trādere–trādidī–trāditum (L16,S1); reddere–reddidī–redditum (L39,S1); prōdere–prōdidī–prōditum (L40,S2); addere–addidī–additum (L41,S1); ēdere–ēdidī–ēditum (L43,S2); circumdare–circumdedī–circumdatum (L47,S3); dēdere–dēdidī–dēditum (L47,S3)

**P4 Reduplikationsperfekt: stāre/sistere (stetī, -stitī)** (6)

resistere–restitī (L6,S2); stāre–stetī (L9,S1); cōnsistere–cōnstitī (L15,S2); īnstāre–īnstitī (L17,S3); praestāre–praestitī (L35,S2); restāre–restitī (L47,S3)

**P5 u-Perfekt der a-Konjugation (Ausreisser zum Muster)** (2)

cubāre–cubuī–cubitum (L52,S3); secāre–secuī–sectum (L59,S3)

**P5 u-Perfekt der i-Konjugation (Ausreisser zum Muster)** (1)

aperīre–aperuī–apertum (L2,S2)

**P5 u-Perfekt der kons.-Konjugation** (14)

colere–coluī–cultum (L4,S1); dēpōnere–dēposuī–dēpositum (L11,S2); compōnere–composuī–compositum (L13,S2); alere–aluī–altum (L16,S2); rapere–rapuī–raptum (L16,S1); impōnere–imposuī–impositum (L18,S2); pōnere–posuī–positum (L18,S1); ēripere–ēripuī–ēreptum (L32,S2); dēserere–dēseruī–dēsertum (L38,S2); cōnsulere–cōnsuluī–cōnsultum (L42,S2); corripere–corripuī–correptum (L44,S2); convalēscere–convaluī (L56,S3); prōpōnere–prōposuī–prōpositum (L60,S2); dispōnere–disposuī–dispositum (L66,S3)

**P6 v-Perfekt der e-Konjugation (Ausreisser zum Muster)** (3)

dēlēre–dēlēvī–dēlētum (L30,S2); flēre–flēvī–flētum (L33,S2); complēre–complēvī–complētum (L34,S3)

**P6 v-Perfekt der kons.-Konjugation** (18)

cupere–cupīvī–cupītum (L4,S1); petere–petīvī–petītum (L7,S1); cōgnōscere–cōgnōvī–cōgnitum (L11,S1); arcessere–arcessīvī–arcessītum (L12,S2); quaerere–quaesīvī–quaesītum (L12,S1); sinere–sivi–situm (L21,S2); īgnōscere–īgnōvī (L27,S3); quiēscere–quiēvī (L37,S2); crēscere–crēvī (L38,S2); dēcernere–dēcrēvī–dēcrētum (L38,S2); nōscere–nōvī–nōtum (L39,S2); repetere–repetīvī–repetītum (L39,S2); appetere–appetīvī–appetītum (L46,S3); spernere–sprēvī–sprētum (L57,S2); conquīrere–conquīsīvī–conquīsītum (L60,S3); requīrere–requīsīvī–requīsītum (L64,S3); cōnsuēscere–cōnsuēvī–cōnsuētum (L65,S3); sapere–sapīvī (L65,S3)

**S Perfektpraesens (meminisse, ōdisse)** (2)

meminisse–meminī (L65,S2); ōdisse–odī (L65,S2)

**S Sonderverb esse-Familie** (9)

esse–fuī–(futūrus) (L1,S1); abesse–āfuī (L5,S1); adesse–affuī (L5,S1); posse–potuī (L6,S1); prōdesse–prōfuī (L10,S2); praeesse–praefuī (L30,S2); interesse–interfuī (L40,S2); dēesse–dēfuī (L48,S2); superesse–superfuī (L53,S2)

**S Sonderverb ferre-Familie** (12)

afferre–attulī–allātum (L49,S2); auferre–abstulī–ablātum (L49,S2); cōnferre–contulī–collātum (L49,S2); ferre–tulī–lātum (L49,S1); perferre–pertulī–perlātum (L49,S3); referre–rettulī–relātum (L49,S1); īnferre–intulī–illātum (L49,S2); dēferre–dētulī–dēlātum (L51,S2); efferre–extulī–ēlātum (L54,S3); differre–distulī–dīlātum (L65,S2); praeferre–praetulī–praelātum (L65,S3); offerre–obtulī–oblātum (L67,S2)

**S Sonderverb fierī** (1)

fierī–factus sum (L64,S1)

**S Sonderverb velle/nōlle/mālle** (3)

mālle–māluī (L14,S1); nōlle–nōluī (L14,S1); velle–voluī (L14,S1)

**S Sonderverb īre-Familie** (11)

abīre–abiī–abitum (L21,S2); adīre–adiī–aditum (L21,S2); inīre–iniī–initum (L21,S3); praeterīre–praeteriī–praeteritum (L21,S3); redīre–rediī–reditum (L21,S1); subīre–subiī–subitum (L21,S2); īre–iī–ītum (L21,S1); trānsīre–trānsiī–trānsitum (L29,S2); exīre–exiī–exitum (L45,S2); obīre–obiī–obitum (L53,S3); prōdīre–prōdiī–prōditum (L55,S2)

**X Sonderfall: defektiv** (3)

quaesō (L3,S3); inquam (L30,S1); āiō (L50,S2)

**X Sonderfall: unpersoenlich** (6)

licet (L8,S1); oportet, oportuit (L17,S2); cōnstat, cōnstitit (L18,S2); pudet, puduit (L47,S3); decet, decuit (L52,S2); libet, libuit (L65,S2)

**X Sonstiges** (1)

accidere–áccidit (L46,S2)

**X Suppletiv** (1)

tollere–sustulī–sublātum (L19,S1)

**Einschätzung B (Vorschlag: Reihen, die gemeinsam gelernt werden sollten).** Je Reihe eine Lerneinheit: erst die Merkregel, dann die Kern-Verben der Reihe zusammen als Karten-Satz, die übrigen und die Komposita danach (Komposita folgen dem Muster ihres Grundverbs, siehe B.4). Sortiert nach Zahl der Kern-Verben. Mitglieder, Kern-Zahl und Komposita stammen aus den Daten; die Merkregeln sind Schulwissen, nicht aus den Daten.

| Reihe | Merkregel (Schulwissen) | Verben | Kern-Verben der Reihe | davon Komposita |
|---|---|---|---|---|
| Dehnungsperfekt Perfektstamm mit ē | Stammvokal wird lang, a/e meist zu ē (agere ēgī, legere lēgī, capere cēpī) | 33 | venīre, facere, agere, invenīre, accipere, capere, pervenīre, legere, frangere, recipere, cōgere | 18 |
| Deponens/Semideponens kons. | Perfekt = Partizip + sum, Partizip nicht ableitbar (loquī locūtus sum) | 15 | loquī, ūtī, morī, sequī, patī, nāscī | 0 |
| Reduplikationsperfekt: dare-/-dere (dedī, -didī) | dare dedī; -dere-Komposita: -didī (vendere vendidī) | 13 | dare, crēdere, perdere, trādere, reddere, addere | 1 |
| s-Perfekt auf -xī | c/g + s ergibt x (dīcere dīxī) | 36 | dīcere, dūcere, vīvere, trahere, tegere | 8 |
| v-Perfekt der kons.-Konjugation | -īvī/-ēvī/-ōvī trotz kons. Konjugation (petere petīvī) | 18 | cupere, petere, cōgnōscere, quaerere | 4 |
| Reduplikationsperfekt: andere Reduplikation | Silbe verdoppelt (currere cucurrī, pellere pepulī) | 16 | pōscere, parcere, discere, cadere | 0 |
| s-Perfekt auf -ssī | Stamm auf d/t: vor s fällt der Konsonant aus oder es entsteht ss (cēdere cessī) | 12 | iubēre, cēdere, gerere, premere | 8 |
| Sonderverb esse-Familie | esse, sum, fuī und Komposita | 9 | esse, abesse, adesse, posse | 7 |
| Perfekt ohne Veraenderung (-uere: nein) | Perfekt = Präsensstamm + ī (vertere vertī) | 24 | vertere, ostendere, solvere | 4 |
| u-Perfekt der kons.-Konjugation | -uī, aber PPP unregelmäßig (colere coluī cultum) | 14 | colere, rapere, pōnere | 5 |
| Deponens/Semideponens e/i | Perfekt = Partizip + sum (-itus), mehrere Ausnahmen | 14 | gaudēre, solēre, audēre | 0 |
| Dehnungsperfekt Perfektstamm mit ī | i wird ī (vidēre vīdī) | 5 | vidēre, relinquere, vincere | 2 |
| Sonderverb velle/nōlle/mālle | volō, nōlō, mālō, Perfekt -uī | 3 | mālle, nōlle, velle | 0 |
| s-Perfekt auf -sī | Stamm auf d/t/r: Perfekt auf -sī (mittere mīsī) | 18 | mittere, āmittere | 9 |
| Sonderverb ferre-Familie | ferre, ferō, tulī, lātum und Komposita (Präfix assimiliert) | 12 | ferre, referre | 11 |
| Sonderverb īre-Familie | īre, eō, iī, ītum und Komposita | 11 | redīre, īre | 10 |
| Dehnungsperfekt Perfektstamm mit ū | u wird ū (fugere fūgī) | 6 | fugere, iuvāre | 2 |
| s-Perfekt auf -nsī | n + s ergibt ns (manēre mānsī) | 4 | sentīre, manēre | 2 |
| s-Perfekt auf -psī | b/m + s ergibt ps (scrībere scrīpsī) | 6 | sūmere | 3 |
| Reduplikationsperfekt: stāre/sistere (stetī, -stitī) | stāre stetī; Komposita -stitī | 6 | stāre | 0 |
| Dehnungsperfekt Perfektstamm mit ō | o wird ō (movēre mōvī) | 2 | movēre | 1 |
| Deponens/Semideponens a | Perfekt = Partizip auf -ātus + sum, regelmäßig (nur Regel) | 13 | - | 0 |
| Perfekt ohne Veraenderung (-uere: ja) | -uō wird -uī (statuere statuī) | 8 | - | 0 |

(Beispielverben in den Reihen oben sind Auswahl aus der Tabelle; die vollständigen Mitglieder stehen in der jeweiligen Reihenzeile. Mitgliedszahl und Kern-Anteil aus den Daten, Merkregeln sind Schulwissen.)

### B.4 Komposita teilen Muster mit ihrem Simplex (Fakt)
95 Verben sind Komposita eines Verbs im Bestand und haben dessen Perfektmuster (Perfekt endet wie das des Simplex; Ablaut facere/-ficere, capere/-cipere, legere/-ligere, tenēre/-tinēre zurückgeführt) oder gehören zu esse/īre/ferre (28 Komposita). Wer das Grundverb sicher kann, spart bis zu **218** der 601 Stammform-Punkte (Obergrenze; Voraussetzung: Grundverb früher oder gleichzeitig gelernt; nicht gezählt sind Komposita, deren Muster vom Simplex abweicht, z. B. contendere gegen tendere, tetendī).
| Simplex | Komposita im Bestand | spart max. Punkte |
|---|---|---|
| ferre, ferō, tulī, lātum | 11: īnferre, cōnferre, auferre, afferre, referre, perferre, dēferre, efferre, differre … | 33 |
| īre, eō, iī, ītum | 10: redīre, adīre, abīre, inīre, praeterīre, subīre, trānsīre, exīre, obīre … | 30 |
| mittere, mittō, mīsī, missum | 8: āmittere, dēmittere, permittere, prōmittere, dīmittere, praemittere, committere, omittere | 16 |
| cēdere, cēdō, cessī, cessum | 7: dēcēdere, accēdere, discēdere, concēdere, prōcēdere, incēdere, excēdere | 14 |
| esse, sum, fuī, (futūrus) | 7: adesse, abesse, prōdesse, praeesse, interesse, dēesse, superesse | 14 |
| dūcere, dūcō, dūxī, ductum | 6: abdūcere, redūcere, addūcere, indūcere, dēdūcere, prōdūcere | 12 |
| facere, faciō, fēcī, factum | 5: afficere, cōnficere, perficere, dēficere, efficere | 15 |
| venīre, veniō, vēnī, ventum | 5: convenīre, invenīre, pervenīre, ēvenīre, advenīre | 10 |
| pōnere, pōnō, posuī, positum | 5: dēpōnere, compōnere, impōnere, prōpōnere, dispōnere | 10 |
| capere, capiō, cēpī, captum | 5: suscipere, accipere, recipere, excipere, praecipere | 15 |
| vertere, vertō, vertī, versum | 4: animadvertere, convertere, āvertere, ēvertere | 8 |
| sedēre, sedeō, sēdī, sessum | 2: possidēre, cōnsīdere | 4 |
| nōscere, nōscō, nōvī, nōtum | 2: cōgnōscere, īgnōscere | 3 |
| iungere, iungō, iūnxī, iūnctum | 2: coniungere, adiungere | 4 |

Hinweis: dare-Komposita auf -didī (vendere, crēdere, trādere, reddere, addere, perdere, condere, abdere, prōdere, ēdere, dēdere) stehen als eigene Reihe unter B.3; das Skript führt sie nicht als Komposita, weil ihr Perfekt nicht auf -dedī endet.
## C. Engpässe der Grammatik
### C.1 Graph und Auflösung (Fakt)
Aus 356 Voraussetzungsangaben der 205 Schritte entstehen 571 Kanten: 183 explizit ("L13 G1 F"), 388 über eine von Hand angelegte Begriffstabelle ("PPP", "Dativ"). **Nicht auflösbar: 4** (B1-L13-G2F T9.3 Stammformentabelle; B1-L15-G2F Stammformen; B1-L24-G1S Subjunktionen (Verweis T7); B2-L27-G2F Tempuszeichen). Reine Übungs-/Tabellenverweise (Ü5b, T9.3): 12, ignoriert. Nach vorn/auf sich selbst zeigend verworfen: 8; zusätzlich 2 Kanten wegen Zyklus in der Reihenfolge. 12 Schritte ohne Voraussetzung, 94 ohne Abhängige. Das Skript ist eine Kopie von `gewichtung_gr/graph.py` (gleiche Begriffstabelle); Ergebnis identisch. Kennzahl "Abhängige" = spätere Neustoff-Schritte (Formenlehre/Satzlehre), die direkt oder über Ketten auf dem Schritt aufbauen; deckt sich mit `tragfaehigkeit` der Datei bis auf einen Schritt (G-B1-L01-G3Fb: 121 statt 134, wegen verworfener Rückkante).

### C.2 Die 20 Schritte, an denen am meisten Späteres hängt (Fakt)
| # | Schritt | Titel | Abhängige (ges.) | direkt | längste Folgekette | Stufe | Übungen später | Textvork. |
|---|---|---|---|---|---|---|---|---|
| 1 | B1-L01-G2F | Substantiv: Nominativ Singular (a-/o-Deklination | 152 | 13 | 17 | Kern | 3 | 21 |
| 2 | B1-L01-G4F | Substantiv: Nominativ Plural (a-/o-Deklination) | 151 | 10 | 16 | Kern | 3 | 21 |
| 3 | B1-L03-G2F | Substantiv: Akkusativ (a-/o-Deklination) | 149 | 14 | 15 | Kern | 3 | 20 |
| 4 | B1-L05-G1F | Substantiv: Nominativ und Akkusativ (konsonantis | 142 | 10 | 14 | Kern | 0 | 15 |
| 5 | B1-L01-G1F | Verb: Infinitiv (a-/e-Konjugation) | 139 | 14 | 15 | Kern | 4 | 31 |
| 6 | B1-L01-G3Fa | Verb: 3. Person (a-/e-Konjugation) | 134 | 4 | 14 | Kern | 3 | 33 |
| 7 | B1-L01-G3Fb | Verb: 3. Person (esse) | 121 | 3 | 14 | Kern | 1 | 40 |
| 8 | B1-L05-G2F | Verb: Sonderkonjugation des Verbs esse | 115 | 15 | 13 | Kern | 1 | 37 |
| 9 | B1-L06-G1F | Substantiv: Dativ (a-/o-/kons. Deklination) | 91 | 6 | 13 | Kern | 3 | 23 |
| 10 | B1-L07-G1F | Substantiv: Genitiv (a-/o-/kons. Deklination) | 87 | 9 | 12 | Kern | 4 | 10 |
| 11 | B1-L01-G3S | Subjekt und Prädikat | 85 | 6 | 12 | Kern | 1 | 1 |
| 12 | B1-L02-G+S | Substantiv: Die Apposition | 77 | 4 | 11 | wichtig | 0 | 1 |
| 13 | B1-L08-G1F | Substantiv: Ablativ (a-/o-/kons. Deklination) | 76 | 11 | 11 | Kern | 1 | 19 |
| 14 | B1-L05-G2S | esse als Voll- und Hilfsverb | 71 | 2 | 10 | Kern | 1 | 37 |
| 15 | B1-L13-G1F | Verb: v- und u-Perfekt (a-/e-/i-Konjugation) | 66 | 15 | 13 | Kern | 5 | 53 |
| 16 | B1-L11-G1F | Adjektiv (a-/o-Deklination) | 64 | 15 | 10 | Kern | 2 | 7 |
| 17 | B1-L13-G2F | Verb: v- und u-Perfekt (kons. Konjugation), Perf | 63 | 9 | 12 | Kern | 4 | 53 |
| 18 | B1-L15-G1F | Verb: Weitere Arten der Perfektbildung (Reduplik | 62 | 9 | 11 | Kern | 0 | 48 |
| 19 | B1-L11-G1S | Funktionen des Adjektivs: Attribut und Prädikats | 61 | 15 | 9 | Kern | 1 | 7 |
| 20 | B1-L15-G2F | Dehnungsperfekt; Perfekt ohne Veränderung des St | 61 | 9 | 10 | Kern | 1 | 48 |

Dieselben Schritte nach direkten Abhängigen (ohne Kettenaufblähung), erste 10: B1-L05-G2F (15); B1-L13-G1F (15); B1-L11-G1F (15); B1-L11-G1S (15); B1-L03-G2F (14); B1-L01-G1F (14); B1-L01-G2F (13); B2-L30-G1F (12); B1-L08-G1F (11); B2-L27-G1F (11)

**Engpässe nach Lektion 15** (die Spitzenliste oben ist fast nur Fundament aus L1–L15; hier die späteren):
| Schritt | Titel | Abhängige | direkt | Folgekette | Stufe |
|---|---|---|---|---|---|
| B1-L16-G1F | Verb: Imperfekt (a-/e-/i-/kons. Konjugation) | 34 | 7 | 8 | Kern |
| B1-L17-G1S | Accusativus cum Infinitivo (AcI) mit Zeitverhältnis im  | 29 | 8 | 9 | Kern |
| B1-L18-G1F | Verb: Infinitiv Perfekt | 29 | 6 | 9 | Kern |
| B2-L30-G1F | Partizip Perfekt Passiv (Partizip der Vorzeitigkeit) | 26 | 12 | 8 | Kern |
| B2-L27-G1F | Verb: Präsens Passiv (Personalformen des Präsens Passiv | 24 | 11 | 6 | Kern |
| B1-L18-G1S | Zeitverhältnis im AcI: Vorzeitigkeit | 24 | 2 | 8 | Kern |
| B1-L24-G1S | Adverbialsätze (kausal, konditional, konzessiv, tempora | 23 | 4 | 7 | Kern |
| B1-L16-G2F | Verb: Sonderkonjugation der Verben esse, posse, velle,  | 19 | 1 | 7 | Kern |
| B1-L22-G1F | Verb: Plusquamperfekt | 18 | 3 | 6 | Kern |
| B1-L21-G1F | Verb: Sonderkonjugation des Verbs īre (Tempora mit dem  | 17 | 1 | 6 | Kern |
| B1-L23-G1F | Verb: Futur I (i-/kons./Sonderkonjugationen) | 16 | 6 | 5 | wichtig |
| B2-L32-G1S | Verwendung des PPP als Participium coniunctum (PC): Att | 13 | 5 | 7 | Kern |

**Einschätzung C.2.** Alle 20 sind Stufe 1 (bis auf die Apposition, Stufe 2) und alle stammen aus L1–L15: Deklinationen a/o und konsonantisch, Verb-3.-Person, esse, Kasus, Perfekt. "Wenn das wackelt, wackelt alles danach" gilt für diese Fundamente; die hohen Zahlen entstehen durch Ketten (Nominativ → Akkusativ → … ) und sagen nur "alles baut darauf". Brauchbar ist die Rangfolge und der Abstand zu den Schritten mit null Abhängigen, nicht die Einzelzahl. Für die App: diese ~20 Schritte nie als "erledigt" abhaken, sondern in jede spätere Aufgabe als Nebenprüfung einstreuen.

### C.3 Sechs (sieben) Beispielketten (Fakt: längste Kette im Graphen bis zum Ziel)
**Ablativus absolutus (Abl. abs.)** (L43): Kette 15 Schritte, insgesamt 42 Schritte als Voraussetzung

L1 Substantiv: Nominativ Singular (a-/o-Dekli → L1 Substantiv: Nominativ Plural (a-/o-Deklina → L3 Substantiv: Akkusativ (a-/o-Deklination) → L5 Substantiv: Nominativ und Akkusativ (konso → L6 Substantiv: Dativ (a-/o-/kons. Deklination → L7 Substantiv: Genitiv (a-/o-/kons. Deklinati → L8 Substantiv: Ablativ (a-/o-/kons. Deklinati → L11 Adjektiv (a-/o-Deklination) → L11 Substantive und Adjektive auf -(e)r (o-Dek → L30 Partizip Perfekt Passiv (Partizip der Vorz → L32 Verwendung des PPP als Participium coniunc → L32 Verwendung des PPP als Participium coniunc → L33 Verwendung des PPA als PC: Adverbiale (Sin → L43 Partizip als PC → L43 Ablativus absolutus (Abl. abs.)

**Konjunktiv im Nebensatz: Nebensätze mit ut/nē** (L38): Kette 13 Schritte, insgesamt 23 Schritte als Voraussetzung

L1 Substantiv: Nominativ Singular (a-/o-Dekli → L1 Substantiv: Nominativ Plural (a-/o-Deklina → L3 Substantiv: Akkusativ (a-/o-Deklination) → L5 Substantiv: Nominativ und Akkusativ (konso → L5 Verb: Sonderkonjugation des Verbs esse → L13 Verb: v- und u-Perfekt (kons. Konjugation) → L15 Verb: Weitere Arten der Perfektbildung (Re → L15 Dehnungsperfekt; Perfekt ohne Veränderung  → L18 Verb: Infinitiv Perfekt → L18 Zeitverhältnis im AcI: Vorzeitigkeit → L24 Adverbialsätze (kausal, konditional, konze → L37 Adverbialsätze (temporal): cum → L38 Konjunktiv im Nebensatz: Nebensätze mit ut

**Konjunktiv im Nebensatz: Adverbialsätze mit cum** (L39): Kette 13 Schritte, insgesamt 23 Schritte als Voraussetzung

L1 Substantiv: Nominativ Singular (a-/o-Dekli → L1 Substantiv: Nominativ Plural (a-/o-Deklina → L3 Substantiv: Akkusativ (a-/o-Deklination) → L5 Substantiv: Nominativ und Akkusativ (konso → L5 Verb: Sonderkonjugation des Verbs esse → L13 Verb: v- und u-Perfekt (kons. Konjugation) → L15 Verb: Weitere Arten der Perfektbildung (Re → L15 Dehnungsperfekt; Perfekt ohne Veränderung  → L18 Verb: Infinitiv Perfekt → L18 Zeitverhältnis im AcI: Vorzeitigkeit → L24 Adverbialsätze (kausal, konditional, konze → L37 Adverbialsätze (temporal): cum → L39 Konjunktiv im Nebensatz: Adverbialsätze mi

**Konjunktiv im Nebensatz: Indirekte Fragesätze** (L47): Kette 14 Schritte, insgesamt 40 Schritte als Voraussetzung

L1 Substantiv: Nominativ Singular (a-/o-Dekli → L1 Substantiv: Nominativ Plural (a-/o-Deklina → L3 Substantiv: Akkusativ (a-/o-Deklination) → L5 Substantiv: Nominativ und Akkusativ (konso → L6 Substantiv: Dativ (a-/o-/kons. Deklination → L7 Substantiv: Genitiv (a-/o-/kons. Deklinati → L8 Substantiv: Ablativ (a-/o-/kons. Deklinati → L11 Adjektiv (a-/o-Deklination) → L11 Funktionen des Adjektivs: Attribut und Prä → L12 Relativsätze → L12 Pronomen: Relativpronomen quī, quae, quod  → L12 Pronomen: Relativpronomen quī, quae, quae  → L47 Formen (Interrogativpronomina) → L47 Konjunktiv im Nebensatz: Indirekte Fragesä

**NcI (Nominativus cum Infinitivo)** (L65): Kette 7 Schritte, insgesamt 13 Schritte als Voraussetzung

L1 Verb: Infinitiv (a-/e-Konjugation) → L1 Verb: 3. Person (a-/e-Konjugation) → L2 Verb: 3. Person, Infinitiv, Imperativ (i-K → L3 Verb: 1. und 2. Person (a-/e-/i-Konjugatio → L4 Verb: Konsonantische Konjugation → L27 Verb: Präsens Passiv (Personalformen des P → L65 NcI (Nominativus cum Infinitivo)

**Gerundivum mit esse** (L63): Kette 7 Schritte, insgesamt 12 Schritte als Voraussetzung

L1 Substantiv: Nominativ Singular (a-/o-Dekli → L1 Substantiv: Nominativ Plural (a-/o-Deklina → L3 Substantiv: Akkusativ (a-/o-Deklination) → L5 Substantiv: Nominativ und Akkusativ (konso → L6 Substantiv: Dativ (a-/o-/kons. Deklination → L6 Dativ als Objekt → L63 Gerundivum mit esse

**Verb: Deponentien der a-/e-Konjugation (Tempora mit dem Perfektstamm)** (L58): Kette 11 Schritte, insgesamt 26 Schritte als Voraussetzung

L1 Substantiv: Nominativ Singular (a-/o-Dekli → L1 Substantiv: Nominativ Plural (a-/o-Deklina → L3 Substantiv: Akkusativ (a-/o-Deklination) → L5 Substantiv: Nominativ und Akkusativ (konso → L6 Substantiv: Dativ (a-/o-/kons. Deklination → L7 Substantiv: Genitiv (a-/o-/kons. Deklinati → L8 Substantiv: Ablativ (a-/o-/kons. Deklinati → L11 Adjektiv (a-/o-Deklination) → L11 Substantive und Adjektive auf -(e)r (o-Dek → L30 Partizip Perfekt Passiv (Partizip der Vorz → L58 Verb: Deponentien der a-/e-Konjugation (Te

Längste Ketten überhaupt: Geschafft! Die beiden Partizipialkonstruktion (L44): 17; Ablativus absolutus (Abl. abs.): Übersetzung  (L44): 16; Nominaler Ablativus absolutus (Abl. abs.) (L44): 16; Geschafft! Alle Tempora im Konjunktiv Aktiv u (L45): 16; Partizipien: Funktionen und Übersetzungsmögli (L53): 16.

**Einschätzung C.3.** Der Ablativus absolutus hängt in dieser Lesart an 42 Schritten, 15 davon in der längsten Kette: Deklinationen L1–L8, Adjektiv (L11), PPP (L30), PC (L32/33). Die Konjunktivketten (ut/nē, cum, indirekte Fragen) laufen über Perfektformen (L13/L15), Infinitiv Perfekt und Zeitverhältnis im AcI (L18) sowie Adverbialsätze (L24, L37). Die Kette zum NcI (L65) ist mit 7 Schritten kurz (13 Schritte insgesamt, darunter AcI L17 und Passiv L27): das Buch setzt dort nur wenig voraus. Die Ketten zeigen, **welche Vorstufen vor dem Neuen kurz zu prüfen sind**, nicht die tatsächliche Lernreihenfolge; 68 % der Kanten sind Stichwort-Kanten (Handarbeit), die Kettenlängen sind also nur so gut wie diese Tabelle.

### C.4 Eingeführt, danach kaum geübt: Vergessensgefahr (Fakt)
Maßstab: zugeordnete Übungen in **späteren** Lektionen (Zwischen-Übungen "Üben und Vertiefen" zählen zur vorangehenden Lektion). Von 178 Neustoff-Schritten haben 74 keine, 57 genau eine, 21 zwei später zugeordnete Übungen. Zeilen unten: Stufe 1 oder mindestens 3 Abhängige, aber höchstens 1 spätere Übung (65 Schritte); sortiert nach später-Übungen, dann Abhängigen. Die Spalte Textvorkommen (Zahl späterer Lesetexte, in denen das Phänomen vermerkt ist) mildert die Gefahr, ist aber ein grobes Maß.
| Schritt | Titel | Stufe | Abhängige | Übungen ges. | Übungen später | Textvork. |
|---|---|---|---|---|---|---|
| B1-L05-G1F | Substantiv: Nominativ und Akkusativ (konsonantisch | Kern | 142 | 5 | 0 | 15 |
| B1-L02-G+S | Substantiv: Die Apposition | wichtig | 77 | 0 | 0 | 1 |
| B1-L15-G1F | Verb: Weitere Arten der Perfektbildung (Reduplikat | Kern | 62 | 6 | 0 | 48 |
| B1-L11-G2F | Substantive und Adjektive auf -(e)r (o-Deklination | wichtig | 37 | 2 | 0 | 7 |
| B1-L14-G2F | Verb: Sonderkonjugation der Verben velle, nōlle un | wichtig | 30 | 1 | 0 | 3 |
| B1-L18-G1F | Verb: Infinitiv Perfekt | Kern | 29 | 2 | 0 | 52 |
| B1-L18-G1S | Zeitverhältnis im AcI: Vorzeitigkeit | Kern | 24 | 4 | 0 | 52 |
| B1-L08-G1S | Ablativ als Adverbiale | Kern | 23 | 1 | 0 | 19 |
| B1-L24-G1S | Adverbialsätze (kausal, konditional, konzessiv, te | Kern | 23 | 7 | 0 | 6 |
| B1-L07-G2F | Substantiv: Der Basisteil in der kons. Deklination | Kern | 20 | 1 | 0 | 11 |
| B1-L16-G2F | Verb: Sonderkonjugation der Verben esse, posse, ve | Kern | 19 | 1 | 0 | 3 |
| B1-L21-G1F | Verb: Sonderkonjugation des Verbs īre (Tempora mit | Kern | 17 | 6 | 0 | 0 |
| B1-L12-G1F | Pronomen: Relativpronomen quī, quae, quod (Singula | Kern | 13 | 3 | 0 | 39 |
| B1-L03-G2S | Akkusativ als Objekt | Kern | 12 | 4 | 0 | 13 |
| B2-L31-G2F | Adjektiv: dīves, pauper, vetus (Kons. Deklination) | wichtig | 12 | 2 | 0 | 3 |
| B2-L37-G1S | Adverbialsätze (temporal): cum | wichtig | 9 | 2 | 0 | 4 |
| B2-L45-G1F | Verb: Bildung des Konjunktiv Präsens | Kern | 8 | 2 | 0 | 37 |
| B1-L02-G1F | Substantiv: Vokativ (a-/o-Deklination) | wichtig | 8 | 6 | 0 | 4 |
| B2-L33-G2S | Verwendung des PPA als PC: Adverbiale (Sinnrichtun | Kern | 6 | 5 | 0 | 14 |
| B1-L24-G2F | Verb: Futur II | wichtig | 6 | 4 | 0 | 11 |
| B2-L39-G1S | Konjunktiv im Nebensatz: Adverbialsätze mit cum | Kern | 5 | 6 | 0 | 31 |
| B2-L34-G2S | Verwendung des PC als Adverbiale: Übersetzungsmögl | wichtig | 5 | 4 | 0 | 12 |
| B2-L45-G2F | Verb: Bildung des Konjunktiv Perfekt | wichtig | 4 | 2 | 0 | 37 |
| B1-L10-G2S | Verwendung von is, ea, id | Kern | 4 | 4 | 0 | 2 |
| B3-L58-G1F | Verb: Deponentien der a-/e-Konjugation (Tempora mi | Kern | 3 | 8 | 0 | 13 |
| B1-L20-G2F | Pronomen: Reflexives Personalpronomen der 3. Perso | Kern | 2 | 1 | 0 | 6 |
| B2-L28-G2S | Verwendung von hic, haec, hoc und ille, illa, illu | Kern | 2 | 3 | 0 | 1 |
| B1-L10-G1F | Pronomen: Personalpronomina der 1. und 2. Person | Kern | 1 | 3 | 0 | 10 |
| B1-L20-G2S | Verwendung des reflexiven Personalpronomens | Kern | 1 | 3 | 0 | 6 |
| B2-L39-G2S | cum als Präposition und Subjunktion | Kern | 0 | 2 | 0 | 31 |

(Die ersten 30 von 65; vollständig im JSON unter graph_kennzahlen.vergessensgefahr.)
**Einschätzung C.4.** Ein Schritt ohne spätere Übung ist nicht automatisch vergessen: Er kann über Lesetexte präsent bleiben. Auffällig sind Schritte mit vielen Abhängigen und null späteren Übungen; dort soll die App selbst wiederholen. Die Übungszuordnung ist bei 250 von 779 Übungen nur "mittel" sicher, 107 Sach-/Textaufgaben sind gar nicht zugeordnet.

## D. Last je Lektion
### D.1 Teilgrößen und Lastwert (Regel offen gelegt)
Lastwert = Mittel der z-Werte (über die 68 Lektionen, Populations-Standardabweichung) von sechs Teilgrößen, gleich gewichtet:
| Teilgröße | Mittel | SD |
|---|---|---|
| Lernlast Wortschatz (Merkeinheiten, zeitlich verteilt) | 45.06 | 12.58 |
| neue Formen-Zellen (Formenlehre) | 25.38 | 31.9 |
| neue Satzlehre-Schritte | 1.35 | 0.84 |
| neue Kann-Ziele "bilden" | 1.87 | 1.04 |
| Wörter je Satz (Haupttext) | 7.45 | 2.65 |
| längster Satz (Wörter) | 17.4 | 7.31 |

Die Lernlast Wortschatz ist **zeitlich verteilt**: Jede Merkeinheit zählt in der Lektion, in der sie im Buch erstmals vorkommt (zweite Bedeutung, Perfekt, PPP, Rektion können später folgen). Summe zeitlich = Summe bei Ersteinführung = **3064** (Probe). Formen-Zellen: Zellen der Formentabellen der Formenlehre-Schritte ohne Beschriftungsspalte, Bedeutungs- und Beispielspalten (Näherung: Tabellenaufbau uneinheitlich). Fehlt ein Wert, gilt z = 0. "schwer" = Lastwert ≥ 75. Perzentil (≥ 0.262).
**Annahme:** Gleichgewichtung ist eine Setzung. Die Teilgrößen sind nur schwach verwandt (siehe Korrelationen im JSON), sie messen also Verschiedenes; ein einziger Wert verdeckt, **was** eine Lektion schwer macht. Deshalb unten auch die Teilwerte.

### D.2 Tabelle aller 68 Lektionen (Fakt)
| L | neue Wörter | Σ Last (Ersteinf.) | Ø je Wort | Σ Last (zeitl.) | Formenl.-Schr. | Satzl.-Schr. | Formen-Zellen | Kann bilden | Wö./Satz | längster Satz | Lastwert |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 26 | 43 | 1.65 | 39 | 5 | 1 | 38 | 4 | 5.3 | 12 | -0.00 |
| 2 | 23 | 40 | 1.74 | 31 | 3 | 1 | 14 | 3 | 4.1 | 10 | -0.51 |
| 3 | 21 | 38 | 1.81 | 31 | 2 | 1 | 39 | 2 | 4.0 | 15 | -0.44 |
| 4 | 24 | 47 | 1.96 | 32 | 2 | 0 | 32 | 2 | 5.1 | 15 | -0.59 |
| 5 | 22 | 52 | 2.36 | 42 | 2 | 1 | 12 | 2 | 4.6 | 11 | -0.48 |
| 6 | 19 | 41 | 2.16 | 29 | 2 | 1 | 38 | 2 | 4.1 | 10 | -0.58 |
| 7 | 23 | 56 | 2.43 | 44 | 2 | 1 | 48 | 2 | 5.0 | 11 | -0.24 |
| 8 | 21 | 47 | 2.24 | 42 | 2 | 2 | 58 | 2 | 4.4 | 9 | -0.10 |
| 9 | 26 | 60 | 2.31 | 53 | 0 | 2 | 0 | 0 | 5.4 | 12 | -0.45 |
| 10 | 23 | 48 | 2.09 | 41 | 2 | 1 | 46 | 2 | 8.4 | 17 | +0.06 |
| 11 | 21 | 46 | 2.19 | 37 | 3 | 1 | 115 | 2 | 6.2 | 11 | +0.09 |
| 12 | 18 | 40 | 2.22 | 31 | 2 | 2 | 30 | 2 | 7.0 | 14 | -0.12 |
| 13 | 18 | 45 | 2.5 | 45 | 2 | 1 | 33 | 2 | 5.2 | 13 | -0.25 |
| 14 | 21 | 48 | 2.29 | 48 | 2 | 1 | 24 | 2 | 4.7 | 13 | -0.29 |
| 15 | 18 | 46 | 2.56 | 55 | 2 | 0 | 18 | 2 | 4.8 | 11 | -0.47 |
| 16 | 18 | 43 | 2.39 | 44 | 2 | 1 | 27 | 2 | 4.8 | 11 | -0.37 |
| 17 | 14 | 35 | 2.5 | 37 | 0 | 2 | 0 | 0 | 4.9 | 10 | -0.74 |
| 18 | 17 | 32 | 1.88 | 35 | 1 | 2 | 2 | 1 | 5.3 | 14 | -0.48 |
| 19 | 19 | 42 | 2.21 | 43 | 2 | 0 | 177 | 2 | 7.4 | 9 | +0.32 * |
| 20 | 17 | 36 | 2.12 | 38 | 2 | 3 | 9 | 2 | 6.2 | 12 | -0.03 |
| 21 | 18 | 62 | 3.44 | 52 | 2 | 1 | 14 | 2 | 5.6 | 15 | -0.19 |
| 22 | 9 | 22 | 2.44 | 24 | 1 | 3 | 33 | 1 | 6.9 | 14 | -0.16 |
| 23 | 10 | 17 | 1.7 | 18 | 2 | 2 | 34 | 2 | 6.3 | 10 | -0.40 |
| 24 | 6 | 10 | 1.67 | 11 | 1 | 2 | 22 | 1 | 6.4 | 13 | -0.65 |
| 25 | 0 | 0 | - | 0 | 0 | 0 | 0 | 0 | 6.1 | 12 | -1.51 |
| 26 | 23 | 64 | 2.78 | 63 | 2 | 0 | 20 | 2 | 9.7 | 36 | +0.53 * |
| 27 | 21 | 47 | 2.24 | 42 | 2 | 2 | 32 | 3 | 6.8 | 16 | +0.23 |
| 28 | 22 | 55 | 2.5 | 51 | 2 | 2 | 60 | 4 | 6.1 | 13 | +0.54 * |
| 29 | 20 | 44 | 2.2 | 41 | 1 | 1 | 60 | 2 | 8.7 | 15 | +0.10 |
| 30 | 18 | 45 | 2.5 | 59 | 2 | 0 | 24 | 2 | 6.9 | 12 | -0.23 |
| 31 | 18 | 44 | 2.44 | 57 | 2 | 1 | 30 | 3 | 5.7 | 13 | +0.08 |
| 32 | 18 | 50 | 2.78 | 59 | 0 | 2 | 0 | 2 | 7.1 | 13 | +0.08 |
| 33 | 18 | 46 | 2.56 | 55 | 1 | 2 | 42 | 3 | 6.4 | 14 | +0.39 * |
| 34 | 19 | 47 | 2.47 | 53 | 0 | 2 | 0 | 2 | 6.5 | 16 | +0.03 |
| 35 | 19 | 48 | 2.53 | 58 | 0 | 1 | 0 | 2 | 6.2 | 13 | -0.19 |
| 36 | 18 | 56 | 3.11 | 61 | 2 | 2 | 73 | 4 | 7.6 | 15 | +0.89 * |
| 37 | 19 | 50 | 2.63 | 52 | 0 | 2 | 0 | 2 | 6.4 | 17 | +0.03 |
| 38 | 22 | 54 | 2.45 | 60 | 0 | 2 | 0 | 2 | 9.6 | 21 | +0.43 * |
| 39 | 17 | 45 | 2.65 | 52 | 0 | 2 | 0 | 2 | 7.2 | 16 | +0.06 |
| 40 | 21 | 61 | 2.9 | 64 | 1 | 2 | 30 | 3 | 8.3 | 17 | +0.63 * |
| 41 | 20 | 48 | 2.4 | 50 | 1 | 1 | 30 | 2 | 4.0 | 11 | -0.32 |
| 42 | 16 | 44 | 2.75 | 47 | 0 | 3 | 0 | 3 | 6.2 | 17 | +0.32 * |
| 43 | 18 | 46 | 2.56 | 46 | 0 | 1 | 0 | 3 | 10.8 | 24 | +0.35 * |
| 44 | 15 | 40 | 2.67 | 40 | 0 | 2 | 0 | 2 | 4.6 | 16 | -0.26 |
| 45 | 13 | 35 | 2.69 | 35 | 2 | 3 | 128 | 4 | 8.5 | 19 | +1.18 * |
| 46 | 21 | 55 | 2.62 | 58 | 1 | 1 | 30 | 2 | 5.5 | 16 | -0.01 |
| 47 | 14 | 35 | 2.5 | 37 | 1 | 2 | 10 | 3 | 7.3 | 20 | +0.17 |
| 48 | 15 | 44 | 2.93 | 44 | 0 | 0 | 0 | 2 | 8.0 | 14 | -0.44 |
| 49 | 17 | 66 | 3.88 | 65 | 2 | 0 | 48 | 2 | 4.2 | 12 | -0.19 |
| 50 | 15 | 35 | 2.33 | 35 | 0 | 0 | 0 | 3 | 9.5 | 25 | -0.05 |
| 51 | 18 | 43 | 2.39 | 43 | 3 | 1 | 72 | 4 | 12.2 | 28 | +1.03 * |
| 52 | 19 | 40 | 2.11 | 40 | 1 | 1 | 20 | 1 | 9.6 | 18 | -0.15 |
| 53 | 20 | 49 | 2.45 | 49 | 0 | 0 | 0 | 1 | 12.1 | 27 | +0.02 |
| 54 | 19 | 36 | 1.89 | 36 | 2 | 2 | 0 | 1 | 10.2 | 35 | +0.31 * |
| 55 | 21 | 50 | 2.38 | 52 | 1 | 2 | 13 | 1 | 10.4 | 20 | +0.26 * |
| 56 | 23 | 57 | 2.48 | 57 | 0 | 2 | 0 | 0 | 7.9 | 19 | -0.08 |
| 57 | 21 | 49 | 2.33 | 52 | 1 | 2 | 40 | 1 | 8.0 | 18 | +0.21 |
| 58 | 24 | 64 | 2.67 | 64 | 2 | 0 | 22 | 2 | 9.0 | 31 | +0.39 * |
| 59 | 20 | 62 | 3.1 | 62 | 2 | 0 | 6 | 2 | 10.4 | 24 | +0.21 |
| 60 | 23 | 53 | 2.3 | 55 | 2 | 1 | 35 | 2 | 12.8 | 31 | +0.78 * |
| 61 | 18 | 48 | 2.67 | 48 | 0 | 2 | 0 | 0 | 8.9 | 16 | -0.20 |
| 62 | 22 | 36 | 1.64 | 36 | 1 | 1 | 12 | 2 | 16.5 | 37 | +0.78 * |
| 63 | 20 | 44 | 2.2 | 49 | 0 | 2 | 0 | 0 | 9.5 | 16 | -0.15 |
| 64 | 18 | 38 | 2.11 | 38 | 1 | 2 | 17 | 1 | 11.4 | 20 | +0.16 |
| 65 | 20 | 62 | 3.1 | 64 | 1 | 1 | 7 | 0 | 7.1 | 30 | +0.05 |
| 66 | 18 | 36 | 2.0 | 36 | 1 | 1 | 2 | 1 | 11.8 | 35 | +0.22 |
| 67 | 19 | 49 | 2.58 | 49 | 0 | 2 | 0 | 0 | 8.3 | 17 | -0.21 |
| 68 | 20 | 48 | 2.4 | 48 | 0 | 2 | 0 | 0 | 14.6 | 36 | +0.61 * |

(* = schwer; Lektion 25 ist eine reine Lektüre-Lektion ohne neue Wörter oder Schritte und deshalb der tiefste Wert; Schritte = Neustoff, ohne "Geschafft!"/Wiederholung.)

### D.3 Je Band
| Band | Lektionen | neue Wörter | Σ Last | Ø Last/Lektion | Formen-Zellen | neue Schritte | Kann bilden | Ø Lastwert |
|---|---|---|---|---|---|---|---|---|
| 1 | 25 | 452 | 902 | 36.1 | 863 | 78 | 44 | -0.34 |
| 2 | 25 | 457 | 1284 | 51.4 | 617 | 58 | 64 | 0.17 |
| 3 | 18 | 363 | 878 | 48.8 | 246 | 42 | 19 | 0.24 |

### D.4 Die 10 schwersten und 10 leichtesten Lektionen
**Schwerste 10:**
| L | Lastwert | Last Wortschatz | Formen-Zellen | Satzl.-Schr. | Kann bilden | Wö./Satz | längster Satz | Lesetext |
|---|---|---|---|---|---|---|---|---|
| 45 | +1.18 | 35 | 128 | 3 | 4 | 8.5 | 19 | Will Alexander zu viel? |
| 51 | +1.03 | 43 | 72 | 1 | 4 | 12.2 | 28 | Die Athener – Freunde oder Feinde? |
| 36 | +0.89 | 61 | 73 | 2 | 4 | 7.6 | 15 | Ein Entfuehrer aus der Unterwelt |
| 60 | +0.78 | 55 | 35 | 1 | 2 | 12.8 | 31 | Soll ich die Christen hinrichten las |
| 62 | +0.78 | 36 | 12 | 1 | 2 | 16.5 | 37 | Kaiser Konstantin baut ein zweites R |
| 40 | +0.63 | 64 | 30 | 2 | 3 | 8.3 | 17 | Ein Blinder zeigt Jason den Weg |
| 68 | +0.61 | 48 | 0 | 2 | 0 | 14.6 | 36 | Ein großes Wunder: Der Mensch |
| 28 | +0.54 | 51 | 60 | 2 | 4 | 6.1 | 13 | Coriolan - ein Verraeter? |
| 26 | +0.53 | 63 | 20 | 0 | 2 | 9.7 | 36 | Was macht Rom stark? |
| 38 | +0.43 | 60 | 0 | 2 | 2 | 9.6 | 21 | Wenn alle Wege versperrt sind |

**Leichteste 10:**
| L | Lastwert | Last Wortschatz | Formen-Zellen | Satzl.-Schr. | Kann bilden | Wö./Satz | längster Satz | Lesetext |
|---|---|---|---|---|---|---|---|---|
| 25 | -1.51 | 0 | 0 | 0 | 0 | 6.1 | 12 | Auf der Flucht vor dem Vulkan |
| 17 | -0.74 | 37 | 0 | 2 | 0 | 4.9 | 10 | Was haben die Götter gegen die Mensc |
| 24 | -0.65 | 11 | 22 | 2 | 1 | 6.4 | 13 | Warum Rom nicht Remora heißt |
| 4 | -0.59 | 32 | 32 | 0 | 2 | 5.1 | 15 | Geheimnisvolle Bücher auf dem Kapito |
| 6 | -0.58 | 29 | 38 | 1 | 2 | 4.1 | 10 | Feuer auf dem Forum |
| 2 | -0.51 | 31 | 14 | 1 | 3 | 4.1 | 10 | Terentia hat alles im Griff |
| 5 | -0.48 | 42 | 12 | 1 | 2 | 4.6 | 11 | Ein Theater voller Esel |
| 18 | -0.48 | 35 | 2 | 2 | 1 | 5.3 | 14 | Wer hält den Himmel? |
| 15 | -0.47 | 55 | 18 | 0 | 2 | 4.8 | 11 | Auf dem Weg in eine andere Welt |
| 9 | -0.45 | 53 | 0 | 2 | 0 | 5.4 | 12 | In Toga auf Verbrecherjagd |

### D.5 Schwere Lektionen direkt hintereinander (Fakt)
Direkt aufeinander folgende schwere Lektionen (beide ≥ P75): **L42+L43, L54+L55**. Dichte Häufungen (mindestens 3 schwere Lektionen in 4 aufeinanderfolgenden): L40/42/43; L42/43/45. Alle schweren Lektionen: L19, L26, L28, L33, L36, L38, L40, L42, L43, L45, L51, L54, L55, L58, L60, L62, L68.
**Einschätzung D.** (1) Die Teilgrößen sind fast unabhängig voneinander (Korrelationen im JSON; Ausnahme: Wörter je Satz und längster Satz 0,82 – die beiden Textmaße zählen praktisch doppelt und haben zusammen ein Drittel des Gewichts). Ein einziger Lastwert verdeckt deshalb, **was** eine Lektion schwer macht; die Teilwerte in D.4 mitlesen. Ohne Textmaße (nur die vier Lehrstoff-Größen) wären die schwersten zehn: L45, L36, L28, L40, L33, L19, L51, L42, L11, L27. (2) Formen-Zellen: L19 (177), L45 (128), L11 (115); die Formenlast liegt in L11, L19 und L45, im Konjunktiv-Block L36/L45 und bei den Steigerungsformen L51. (3) Lange Sätze: L62 (16.5 Wörter je Satz), L68 (14.6 Wörter je Satz), L60 (12.8 Wörter je Satz); in Band 3 schwer durch Satzbau, nicht durch Formen. (4) Schwere Lektionen direkt hintereinander: L42+L43, L54+L55; dort sollte die App Entlastung einplanen (kleinere Päckchen, mehr Wiederholung statt neuer Wörter). (5) Bei den "neuen Wörtern" ist die Last gleichmäßiger als in Grammatik und Text: Lernlast je Lektion liegt in Band 2 und 3 meist zwischen 35 und 65.

## E. Übungsmix
### E.1 Verteilung nach Fähigkeit (Fakt)
886 Übungen insgesamt; Fähigkeit nach `uebung_ziel_zuordnung.json` (Fassung 2). Gruppen: bilden = form_bilden; erkennen = form_erkennen; übersetzen lat→dt / dt→lat; Wortschatz = wortschatz_abrufen + wortbildung; Satzanalyse = satz_analysieren; Text/Sach/Sonstiges = textverstaendnis, kultur_sachwissen, frei_schreiben_sprechen, sprachvergleich, methode_lernen, sonstiges; ohne Zuordnung = 107 Sach-/Textaufgaben ohne Eintrag.
| Fähigkeit | Übungen | Anteil | Band 1 | Band 2 | Band 3 |
|---|---|---|---|---|---|
| bilden | 149 | 17 % | 83 | 45 | 21 |
| erkennen | 133 | 15 % | 55 | 43 | 35 |
| uebersetzen lat->dt | 234 | 26 % | 71 | 88 | 75 |
| uebersetzen dt->lat | 13 | 1 % | 9 | 3 | 1 |
| Wortschatz | 148 | 17 % | 41 | 60 | 47 |
| Satzanalyse | 19 | 2 % | 7 | 11 | 1 |
| Text/Sach/Sonstiges | 83 | 9 % | 40 | 28 | 15 |
| ohne Zuordnung (Sach-/Textaufgabe) | 107 | 12 % | 107 | 0 | 0 |

Band 1 hat 413 Übungen, Band 2 278, Band 3 195. **Fakt:** dt→lat übersetzen kommt nur 13 mal vor (1.5 %); Bilde-Übungen fallen von 83 (Band 1) auf 21 (Band 3), obwohl Band 3 weiter Neues bildet (Deponentien, nd-Formen, Konjunktive).

### E.2 Je Lektion (Fakt)
| Lektion | Übungen | bilden | erkennen | lat→dt | dt→lat | Wortschatz | Satzanalyse | Text/Sach/Sonst. | ohne Zuord. | Kann-Ziele bilden |
|---|---|---|---|---|---|---|---|---|---|---|
| vor L1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | - |
| 1 | 8 | 2 | 2 | 1 | 0 | 0 | 0 | 3 | 0 | 4 |
| 2 | 12 | 5 | 2 | 1 | 2 | 1 | 0 | 1 | 0 | 3 |
| 3 | 9 | 2 | 2 | 3 | 0 | 1 | 0 | 1 | 0 | 2 |
| 4 | 9 | 3 | 3 | 1 | 0 | 2 | 0 | 0 | 0 | 2 |
| 5 | 44 | 11 | 8 | 1 | 0 | 5 | 0 | 2 | 17 | 2 |
| 6 | 9 | 3 | 1 | 2 | 0 | 1 | 0 | 2 | 0 | 2 |
| 7 | 9 | 2 | 3 | 0 | 1 | 1 | 0 | 2 | 0 | 2 |
| 8 | 9 | 1 | 2 | 3 | 0 | 3 | 0 | 0 | 0 | 2 |
| 9 | 8 | 1 | 1 | 4 | 0 | 0 | 0 | 2 | 0 | 0 |
| 10 | 43 | 5 | 5 | 7 | 1 | 3 | 1 | 3 | 18 | 2 |
| 11 | 11 | 4 | 1 | 3 | 1 | 1 | 1 | 0 | 0 | 2 |
| 12 | 9 | 3 | 0 | 3 | 1 | 1 | 1 | 0 | 0 | 2 |
| 13 | 9 | 4 | 1 | 3 | 0 | 1 | 0 | 0 | 0 | 2 |
| 14 | 8 | 3 | 0 | 2 | 0 | 2 | 0 | 1 | 0 | 2 |
| 15 | 44 | 5 | 7 | 4 | 0 | 4 | 1 | 5 | 18 | 2 |
| 16 | 8 | 2 | 1 | 2 | 0 | 1 | 0 | 2 | 0 | 2 |
| 17 | 8 | 1 | 0 | 2 | 0 | 3 | 1 | 1 | 0 | 0 |
| 18 | 8 | 1 | 0 | 2 | 1 | 2 | 1 | 1 | 0 | 1 |
| 19 | 10 | 3 | 3 | 0 | 1 | 2 | 0 | 1 | 0 | 2 |
| 20 | 8 | 2 | 1 | 4 | 0 | 1 | 0 | 0 | 0 | 2 |
| 21 | 50 | 7 | 4 | 10 | 0 | 4 | 0 | 1 | 24 | 2 |
| 22 | 8 | 3 | 1 | 3 | 0 | 0 | 0 | 1 | 0 | 1 |
| 23 | 9 | 3 | 2 | 2 | 0 | 1 | 0 | 1 | 0 | 2 |
| 24 | 50 | 5 | 4 | 8 | 1 | 0 | 1 | 1 | 30 | 1 |
| 25 | 13 | 2 | 1 | 0 | 0 | 1 | 0 | 9 | 0 | 0 |
| 26 | 12 | 2 | 3 | 3 | 0 | 1 | 0 | 3 | 0 | 2 |
| 27 | 12 | 2 | 3 | 2 | 2 | 2 | 0 | 1 | 0 | 3 |
| 28 | 9 | 1 | 1 | 4 | 0 | 1 | 0 | 2 | 0 | 4 |
| 29 | 8 | 1 | 0 | 2 | 0 | 3 | 0 | 2 | 0 | 2 |
| 30 | 30 | 11 | 7 | 8 | 0 | 3 | 0 | 1 | 0 | 2 |
| 31 | 9 | 2 | 0 | 4 | 0 | 1 | 0 | 2 | 0 | 3 |
| 32 | 8 | 0 | 1 | 4 | 0 | 1 | 1 | 1 | 0 | 2 |
| 33 | 10 | 1 | 1 | 4 | 1 | 2 | 1 | 0 | 0 | 3 |
| 34 | 8 | 0 | 0 | 5 | 0 | 3 | 0 | 0 | 0 | 2 |
| 35 | 23 | 2 | 2 | 5 | 0 | 10 | 0 | 4 | 0 | 2 |
| 36 | 10 | 2 | 2 | 2 | 0 | 2 | 1 | 1 | 0 | 4 |
| 37 | 6 | 1 | 0 | 4 | 0 | 1 | 0 | 0 | 0 | 2 |
| 38 | 6 | 1 | 1 | 3 | 0 | 1 | 0 | 0 | 0 | 2 |
| 39 | 20 | 4 | 2 | 4 | 0 | 8 | 0 | 2 | 0 | 2 |
| 40 | 7 | 1 | 1 | 2 | 0 | 1 | 1 | 1 | 0 | 3 |
| 41 | 7 | 1 | 1 | 3 | 0 | 1 | 0 | 1 | 0 | 2 |
| 42 | 18 | 5 | 2 | 6 | 0 | 4 | 1 | 0 | 0 | 3 |
| 43 | 9 | 0 | 2 | 2 | 0 | 2 | 3 | 0 | 0 | 3 |
| 44 | 13 | 1 | 3 | 4 | 0 | 3 | 1 | 1 | 0 | 2 |
| 45 | 7 | 1 | 2 | 3 | 0 | 1 | 0 | 0 | 0 | 4 |
| 46 | 7 | 1 | 1 | 3 | 0 | 1 | 0 | 1 | 0 | 2 |
| 47 | 8 | 1 | 1 | 3 | 0 | 1 | 1 | 1 | 0 | 3 |
| 48 | 7 | 0 | 1 | 2 | 0 | 2 | 1 | 1 | 0 | 2 |
| 49 | 9 | 2 | 2 | 3 | 0 | 2 | 0 | 0 | 0 | 2 |
| 50 | 15 | 2 | 4 | 3 | 0 | 3 | 0 | 3 | 0 | 3 |
| 51 | 10 | 1 | 4 | 3 | 0 | 2 | 0 | 0 | 0 | 4 |
| 52 | 7 | 3 | 1 | 1 | 0 | 2 | 0 | 0 | 0 | 1 |
| 53 | 7 | 2 | 1 | 1 | 1 | 2 | 0 | 0 | 0 | 1 |
| 54 | 23 | 3 | 5 | 8 | 0 | 5 | 0 | 2 | 0 | 1 |
| 55 | 7 | 0 | 1 | 5 | 0 | 1 | 0 | 0 | 0 | 1 |
| 56 | 9 | 1 | 2 | 4 | 0 | 2 | 0 | 0 | 0 | 0 |
| 57 | 8 | 0 | 2 | 5 | 0 | 1 | 0 | 0 | 0 | 1 |
| 58 | 21 | 3 | 4 | 6 | 0 | 7 | 0 | 1 | 0 | 2 |
| 59 | 7 | 1 | 1 | 2 | 0 | 1 | 1 | 1 | 0 | 2 |
| 60 | 7 | 1 | 1 | 2 | 0 | 2 | 0 | 1 | 0 | 2 |
| 61 | 8 | 1 | 1 | 3 | 0 | 2 | 0 | 1 | 0 | 0 |
| 62 | 8 | 1 | 2 | 2 | 0 | 2 | 0 | 1 | 0 | 2 |
| 63 | 22 | 2 | 5 | 8 | 0 | 4 | 0 | 3 | 0 | 0 |
| 64 | 8 | 0 | 1 | 4 | 0 | 2 | 0 | 1 | 0 | 1 |
| 65 | 7 | 1 | 1 | 3 | 0 | 1 | 0 | 1 | 0 | 0 |
| 66 | 7 | 0 | 1 | 2 | 0 | 3 | 0 | 1 | 0 | 1 |
| 67 | 6 | 0 | 0 | 3 | 0 | 2 | 0 | 1 | 0 | 0 |
| 68 | 23 | 1 | 2 | 13 | 0 | 6 | 0 | 1 | 0 | 0 |

Zwischen-Übungen ("Üben und Vertiefen") sind der vorangehenden Lektion zugeschlagen (nach Seitenzahl); Übungen vor Lektion 1 stehen unter "vor L1". Lektionen mit Kann-Zielen "bilden", aber ohne eine einzige Bilde-Übung: L32, L34, L43, L48, L55, L57, L64, L66.

### E.3 Lücken: Kann-Ziele "bilden" ohne Bilde-Übung (Fakt)
127 Kann-Ziele der Art "bilden". Bilde-Übung = Fähigkeit form_bilden oder Lösungsart enthält "bilden". **12** haben gar keine zugeordnete Übung, **27** haben Übungen, aber keine Bilde-Übung (zusammen 39 in 39 Schritten, davon 8 mit Zielstufe "aktiv bilden"). Streng nur nach Fähigkeit form_bilden: 46.
| Schritt | Titel | Stufe | Zielstufe | Befund | Kann-Ziel(e) |
|---|---|---|---|---|---|
| B1-L08-G+F | Substantiv: Neutra der kons. Deklination | Kern | aktiv bilden | keine Übung | Neutra der kons. Deklination |
| B1-L10-G1F | Pronomen: Personalpronomina der 1. und 2. Pers | Kern | aktiv bilden | keine Übung | cum an den Ablativ anhängen (mēcum) |
| B1-L19-G2F | Numeralia 1–12 | wichtig | aktiv bilden | nur andere Fähigkeit | ūnus, duo, trēs deklinieren; Ordinalzahlen wie a-/ |
| B2-L27-G1Sa | Verb: Passiv | Kern | sicher erkennen und übersetzen | nur andere Fähigkeit | Eine Person als Urheber mit ā oder ab anschließen |
| B2-L28-G+S | Besonderheiten bei der Übersetzung des Passivs | wichtig | sicher erkennen und übersetzen | nur andere Fähigkeit | Eine deutsche reflexive Aussage zum lateinischen S |
| B2-L28-G2S | Verwendung von hic, haec, hoc und ille, illa,  | Kern | sicher erkennen und übersetzen | nur andere Fähigkeit | Für einen gegebenen Bezug das passende Pronomen ei |
| B2-L29-G1S | Prädikativum (Substantiv als Prädikativum; Adj | wichtig | sicher erkennen und übersetzen | nur andere Fähigkeit | Ein Prädikativum kongruent an Subjekt oder Objekt  |
| B2-L31-G2F | Adjektiv: dīves, pauper, vetus (Kons. Deklinat | wichtig | sicher erkennen und übersetzen | nur andere Fähigkeit | Formen von dīves bilden |
| B2-L32-G1S | Verwendung des PPP als Participium coniunctum  | Kern | sicher erkennen und übersetzen | nur andere Fähigkeit | Das Partizip zum Prädikat eines Relativsatzes umfo |
| B2-L33-G1S | Verwendung des PPA als PC: Attribut | wichtig | sicher erkennen und übersetzen | keine Übung | Aus dem PPA einen Relativsatz bilden |
| B2-L33-G2S | Verwendung des PPA als PC: Adverbiale (Sinnric | Kern | sicher erkennen und übersetzen | nur andere Fähigkeit | Einen passenden Adverbialsatz bilden |
| B2-L34-G1S | Weitere Sinnrichtungen des PC | wichtig | sicher erkennen und übersetzen | nur andere Fähigkeit | Eine passende deutsche Subjunktion einsetzen |
| B2-L34-G2S | Verwendung des PC als Adverbiale: Übersetzungs | wichtig | sicher erkennen und übersetzen | nur andere Fähigkeit | PC als Beiordnung oder Präpositionalgruppe formuli |
| B2-L35-GS | Subjekts- und Objektsgenitiv (Genitivus subiec | wichtig | sicher erkennen und übersetzen | nur andere Fähigkeit | Die passende deutsche Ergänzung formulieren |
| B2-L35-WHF | Verb: Konjugation | Kern | sicher erkennen und übersetzen | nur andere Fähigkeit | Verbformen nach dem Bausteinprinzip in allen Tempo |
| B2-L37-G2S | Adverbialsätze mit quod (kausales quod: 'weil' | wichtig | sicher erkennen und übersetzen | keine Übung | Den Nebensatz als Begründung oder Sachverhalt ansc |
| B2-L38-G2S | Konjunktiv im Nebensatz: Nebensätze mit nē nac | wichtig | sicher erkennen und übersetzen | keine Übung | Einen abhängigen Satz mit nē und Konjunktiv anschl |
| B2-L39-G1S | Konjunktiv im Nebensatz: Adverbialsätze mit cu | Kern | sicher erkennen und übersetzen | nur andere Fähigkeit | Den passenden deutschen Nebensatz bilden |
| B2-L40-G2S | Doppelter Akkusativ und doppelter Nominativ | wichtig | sicher erkennen und übersetzen | keine Übung | Die Konstruktion ins Passiv umformen |
| B2-L41-G1F | Pronomen: Demonstrativpronomen īdem, eadem, id | wichtig | sicher erkennen und übersetzen | nur andere Fähigkeit | īdem aus is, ea, id + -dem bilden (m vor -dem zu n |
| B2-L42-G1S | Dativ des Vorteils (Dativus commodi) | wichtig | sicher erkennen und übersetzen | nur andere Fähigkeit | Eine solche Person oder Sache im Dativ anschließen |
| B2-L42-G3S | Verben mit Dativ und Akkusativ | wichtig | sicher erkennen und übersetzen | nur andere Fähigkeit | Den passenden Kasus zur gewählten Bedeutung einset |
| B2-L43-WHF | Partizipien | wichtig | sicher erkennen und übersetzen | nur andere Fähigkeit | PPP aus Präsensstamm + -tus (e-Konj.: ē -> i) bzw. |
| B2-L43-WHS | Partizip als PC | Kern | sicher erkennen und übersetzen | nur andere Fähigkeit | Eine der drei Satzformen bilden |
| B2-L44-G1S | Ablativus absolutus (Abl. abs.): Übersetzung m | wichtig | sicher erkennen und übersetzen | nur andere Fähigkeit | Partizipialvorgang nominalisieren |
| B2-L44-G2S | Nominaler Ablativus absolutus (Abl. abs.) | wichtig | sicher erkennen und übersetzen | keine Übung | Einen Nebensatz mit sein oder eine Präpositionalgr |
| B2-L45-G1S | Verb: Konjunktiv Präsens | Kern | aktiv bilden | nur andere Fähigkeit | Konjunktiv Präsens in einem passenden Nebensatz ei |
| B2-L45-G2Sa | Verb: Konjunktiv Perfekt | wichtig | sicher erkennen und übersetzen | keine Übung | Das passende Nebensatztempus auswählen |
| B2-L46-G2S | Adjektive mit Genitiv | Rand | sicher erkennen und übersetzen | nur andere Fähigkeit | Adjektiv und Genitivergänzung verbinden |
| B2-L47-G1F | Formen (Interrogativpronomina) | wichtig | sicher erkennen und übersetzen | nur andere Fähigkeit | die Formen des substantivischen Interrogativpronom |
| B2-L48-WH1S | Konjunktiv im Nebensatz | Kern | sicher erkennen und übersetzen | keine Übung | Passenden Nebensatzanschluss wählen |
| B2-L48-WH2F | Konsonantische Konjugation | Kern | sicher erkennen und übersetzen | nur andere Fähigkeit | Formen des Präsensstamms (Präs., Imperf., Fut. I,  |
| B2-L50-WH2F | Substantive | Kern | sicher erkennen und übersetzen | keine Übung | Aus dem Stamm die passende Kasusform bilden |
| B3-L51-G1F | Adjektiv: Steigerung (Komparation) | wichtig | aktiv bilden | nur andere Fähigkeit | Komparativ nach der kons. Deklination (Nom. long-i |
| B3-L54-G1F | Verb: Infinitiv Futur Aktiv | wichtig | aktiv bilden | keine Übung | Den Infinitiv Futur Aktiv bilden (PFA + esse), auc |
| B3-L58-G2F | Verb: Deponentien der a-/e-Konjugation (Tempor | Kern | aktiv bilden | nur andere Fähigkeit | Perfektstammtempora eines Deponens aus PPP + Form  |
| B3-L59-G2F | Verb: Partizipien der Deponentien | Kern | sicher erkennen und übersetzen | keine Übung | Die drei Partizipien eines Deponens nennen. |
| B3-L62-GF | nd-Form: Gerundivum | wichtig | aktiv bilden | nur andere Fähigkeit | Gerundivum in allen Konjugationen bilden und dekli |
| B3-L66-G1F | Pronomen: Relativpronomina quisquis, quidquid  | wichtig | sicher erkennen und übersetzen | nur andere Fähigkeit | quisquis aus quis, quid und quīcumque aus Relativp |

### E.4 Lücken: Übersetzungsziele ohne Übersetzungsübung (Fakt)
166 Kann-Ziele der Art "uebersetzen"; **9** ohne jede Übung, **7** nur mit Nicht-Übersetzungsübungen (zusammen 16 in 16 Schritten).
| Schritt | Titel | Stufe | Befund | Kann-Ziel(e) |
|---|---|---|---|---|
| B1-L01-G2F | Substantiv: Nominativ Singular (a-/o-Deklinati | Kern | andere Fähigkeit | Nom. Sg. mit passendem Artikel übersetzen |
| B1-L02-G+S | Substantiv: Die Apposition | wichtig | keine Übung | Apposition vor das Bezugswort stellen |
| B1-L05-G2F | Verb: Sonderkonjugation des Verbs esse | Kern | andere Fähigkeit | ab-esse: weg sein / fehlen |
| B1-L05-G2S | esse als Voll- und Hilfsverb | Kern | keine Übung | est/sunt mit 'es gibt/es findet statt' bzw. 'ist/s |
| B1-L16-G2F | Verb: Sonderkonjugation der Verben esse, posse | Kern | andere Fähigkeit | diese Formen mit Präteritum übersetzen |
| B1-L24-G2F | Verb: Futur II | wichtig | andere Fähigkeit | Futur II mit Perfekt oder Futur II übersetzen |
| B2-L29-G2F | Numeralia 11–2000 | Rand | andere Fähigkeit | Zahlen übersetzen; mille/mīlia richtig deklinieren |
| B2-L32-GESCHAFFT | Geschafft! Du kennst nun das PC und die versch | Kern | keine Übung | PC in sieben Schritten (PC-Bonbon) übersetzen |
| B2-L34-GESCHAFFT | Geschafft! Vier Sinnrichtungen und fünf Überse | Kern | keine Übung | für jede Sinnrichtung die passende Subjunktion, da |
| B2-L37-GESCHAFFT | Geschafft! Vier Sinnrichtungen für Adverbialsä | wichtig | keine Übung | Subjunktionen richtig übersetzen |
| B2-L39-G2S | cum als Präposition und Subjunktion | Kern | andere Fähigkeit | cum je nach Funktion und Modus richtig übersetzen |
| B2-L44-G2S | Nominaler Ablativus absolutus (Abl. abs.) | wichtig | andere Fähigkeit | nominalen Abl. abs. meist als Präpositionalausdruc |
| B2-L44-GESCHAFFT | Geschafft! Die beiden Partizipialkonstruktione | Kern | keine Übung | PC und Abl. abs. mit den passenden Übersetzungsmög |
| B2-L45-G1F | Verb: Bildung des Konjunktiv Präsens | Kern | keine Übung | Mehrdeutige Formen im Satz deuten |
| B2-L45-G2F | Verb: Bildung des Konjunktiv Perfekt | wichtig | keine Übung | Tempus und Modus aus Form und Zusammenhang erschli |
| B2-L50-WH2F | Substantive | Kern | keine Übung | Die Aufgabe des Kasus im Satz wiedergeben |

**Einschätzung E.** Die 39 Bilde-Lücken verteilen sich auf Band 1: 3, Band 2: 30, Band 3: 6 Kann-Ziele. Davon sind nur 8 Schritte mit Zielstufe "aktiv bilden" (**dort lohnt eine App-Aufgabe zuerst**): B1-L08-G+F Substantiv: Neutra der kons. D; B1-L10-G1F Pronomen: Personalpronomina de; B3-L54-G1F Verb: Infinitiv Futur Aktiv; B1-L19-G2F Numeralia 1–12; B2-L45-G1S Verb: Konjunktiv Präsens; B3-L51-G1F Adjektiv: Steigerung (Komparat; B3-L58-G2F Verb: Deponentien der a-/e-Kon; B3-L62-GF nd-Form: Gerundivum. Die übrigen Lücken sind meist Satzlehre-Ziele mit "bilden" im Sinn von "einen deutschen Satz/Nebensatz formulieren" (Zielstufe "sicher erkennen und übersetzen"); sie sind eher Übersetzungs- als Formenübungen. Dt→lat-Aufgaben fehlen im Buch fast ganz (13 von 886); ob das Lernziel sie braucht, ist eine fachliche Entscheidung (für Kleines Latinum meist nur lat→dt).

## Grenzen der Daten
- Die Lernlast zählt nur, was das Buch **ausweist**. Bei 131 a-/e-/i-Verben gibt das Buch keine Stammformen an (nur Infinitiv/Präsens); ich unterstelle das Muster (a: -āvī/-ātum, e: -uī/-itum, i: -īvī/-ītum). Ich habe die Liste gegen bekannte Ausreißer gelesen (dare, stāre, iuvāre, secāre, cubāre usw. sind im Buch ausgewiesen und gezählt; unter den 131 ist mir kein Ausreißer aufgefallen), aber das ist Fachwissen, kein Datenbefund. Die Zahl der unregelmäßigen a-/e-/i-Verben ist deshalb eher eine untere Grenze.
- Bedeutungen: Semikolon als Trennzeichen ist eine Konvention des Buchs, keine Garantie. cūrāre (+5) und ratiō (+5) zeigen die Streuung; Formeinträge (esse, ego) habe ich von Hand korrigiert.
- Genus-, Genitiv- und Besonderheiten-Regeln sind meine Setzungen (siehe A.1); Ergänzungen zur Vorgabe sind benannt (Plural -ae/-ī, Pronomen-Deklination, Zusatzformen, Präpositionsrektion). Wer sie weglässt, senkt die Summe um etwa 2 % (57 von 3064 Merkeinheiten); von den 93 Wörtern mit mindestens 5 Merkeinheiten bleiben 87 darüber, die Spitze ändert sich kaum.
- Stufen sind VORSCHLAG ungeprüft (v2); 84 Wörter und 73 Grammatikschritte sind strittig. "Teuer und Kern/Rand" ändert sich mit jeder Stufenänderung.
- Graph: 68 % der Kanten sind Stichwort-Kanten aus einer Handtabelle; die Abhängigenzahlen sind aufgebläht durch Ketten; der Graph bildet "das Buch sagt, es braucht das", nicht die logische Abhängigkeit (Beispiel: beim NcI sind AcI und Passiv Voraussetzungen, siehe C.3).
- Übungen: Zuordnung zu Zielen ist teils "mittel" (250 von 779) oder fehlt (55 "nicht zugeordnet", 107 Sach-/Textaufgaben). Zwischen-Übungen sind nur über die Seitenzahl einer Lektion zugeordnet. "Spätere Übung" = Lektion des Buchs, nicht Zeitpunkt der App.
- Textmaße kommen aus `niveau_je_lektion.csv` (Haupttext je Lektion, ohne Einstiegsstücke und Zusatztexte). Wörter je Satz und längster Satz sind Mittel bzw. Maximum eines Textes und hängen von der Satzzählung ab.
- Formen-Zellen sind eine Näherung (Tabellenaufbau uneinheitlich); Lektionen ohne Formentabellen im Bestand (z. B. L9, L17) erscheinen mit 0 Zellen, auch wo Formen geübt werden.
- Lektion 25 enthält laut Daten keine neuen Wörter, Schritte oder Kann-Ziele (Lektüre-Lektion); ihr Lastwert ist ein Randfall.
