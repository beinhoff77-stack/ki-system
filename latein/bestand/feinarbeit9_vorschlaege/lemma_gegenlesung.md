# Lemma-Gegenlesung (Feinarbeit 9)

Stand 12.12.2026. Nur Vorschläge; `lemmata.json` und alle maßgeblichen Dateien unverändert. Urteile: eigene Fachkenntnis (Lewis & Short, Wiktionary-Praxis), online nicht nachgeprüft. Skripte: `/home/claude/skripte/feinarbeit9/`. Stichprobe seed 1212.

## 1. Zahlen

- homonym_paare: 12
- trennung_richtig: 7
- zusammenlegen_empfohlen: 5
- skript_treffer_uebersehene_homonyme: 9
- davon_echter_befund: 1
- wendungen_gesamt: 293
- wendungen_ohne_kernwort: 10
- wendungen_mit_mehr_als_3: 0
- wendungen_mit_2_oder_3: 3
- stichprobe_80_ok: 69
- stichprobe_80_befunde: 11
- stichprobe_80_fehlendes_kernwort: 9
- stichprobe_80_falsch_zugeordnet: 0
- weitere_befunde_ausserhalb_stichprobe: 4

## 2. Die 12 Homonym-Paare

| Basis | Kennungen | Urteil | Sicherheit | Begründung |
|---|---|---|---|---|
| ubi | L-ubi-1, L-ubi-2 | zusammenlegen | mittel | Ein Wort: ubī ist Interrogativ- und Relativadverb ("wo?", "wo, als, sobald") und Subjunktion ("sobald"). Wörterbücher führen einen Eintrag ubi (adv. und conj.). Die Trennung beruht nur auf dem Kriterium "gleiche Wortart"; Bedeutungen sind verwandt (Ort -> Zeit). |
| hic | L-hic-1, L-hic-2 | Trennung richtig | mittel | hīc (Adverb, "hier", lange Silbe) und hic, haec, hoc (Demonstrativpronomen) werden in Wörterbüchern als eigene Einträge geführt; historisch Lokativ des Pronomens, aber heute eigene Lernwörter mit anderer Flexion. Für Schüler Trennung sinnvoll. |
| parere | L-parere-1, L-parere-2 | Trennung richtig | hoch | pārēre (2. Konj., gehorchen) und parere/pariō (3. Konj., gebären) sind verschiedene Wörter mit verschiedenen Stammformen. |
| post | L-post-1, L-post-2 | zusammenlegen | mittel | Ein Wort mit zwei Verwendungen (Präposition m. Akk. und Adverb, "danach, später"); Wörterbücher: post, adv. und praep. Gleiche Herkunft, gleiche Form; nur die Funktion unterscheidet sich. Wortart-Kriterium trennt hier ein Wort künstlich. |
| cum | L-cum-1, L-cum-2 | Trennung richtig | hoch | Präposition cum (m. Abl., "mit") und Subjunktion cum (früher quom) sind verschiedene Wörter (verschiedene Herkunft). Zusammenfassung der drei Subjunktions-Zeilen unter cum-2 ist richtig. |
| ut | L-ut-1, L-ut-2 | zusammenlegen | mittel | ut ist ein Wort: Adverb/Subjunktion "wie" (m. Ind.) und "dass, damit, sodass" (m. Konj.) werden in Wörterbüchern unter einem Eintrag geführt. Inkonsequent zu cum-2, wo modusabhängige Bedeutungen in einem Lemma stehen. Als Lernkarte sind zwei Einträge vertretbar. |
| quo | L-quo-1, L-quo-2 | zusammenlegen (vertretbar getrennt) | niedrig | quō = Ablativ des Relativ-/Interrogativpronomens: "wohin?" und "damit umso (m. Komparativ)" sind Verwendungen desselben Wortes; Wörterbücher führen quo adv. und conj. in einem Eintrag. Wegen sehr verschiedener Funktion für Schüler getrennt noch vertretbar. |
| causa | L-causa-1, L-causa-2 | zusammenlegen (als Verwendung) | mittel | causā ist der erstarrte Ablativ von causa; ein Wort, nur grammatikalisiert (Postposition m. Gen., "wegen"). Besser als Unterpunkt von causa-1 oder als Wendung; als eigene Lernkarte vertretbar. |
| ne | L-ne-1, L-ne-2 | Trennung richtig | hoch | -ne (enklitische Fragepartikel) und nē (Verneinung/Subjunktion) sind verschiedene Wörter; Schreibung "ne" ist nur ohne Bindestrich/Längenzeichen gleich. |
| occidere | L-occidere-1, L-occidere-2 | Trennung richtig | hoch | occīdere (ob+caedere, töten, PPP occīsum) und occidere (ob+cadere, untergehen, kein PPP) sind verschiedene Verben; nur die Perfektform occidī ist gleich. |
| liber | L-liber-1, L-liber-2 | Trennung richtig | hoch | liber, librī (Buch) und līber, -a, -um (frei) sind verschiedene Wörter. |
| latus | L-latus-1, L-latus-2 | Trennung richtig | hoch | lātus (breit, Adjektiv) und latus, lateris n (Seite) sind verschiedene Wörter; zugleich ist lātus PPP von ferre (anderes, eigenes Thema, nicht Lemma). |

Konsistenzhinweis: Das Kriterium "gleiche Wortart" trennt post, ut, quo, ubi und causa künstlich; cum (Präposition/Subjunktion) wird zu Recht getrennt, weil dort zwei verschiedene Wörter vorliegen. Empfehlung: Kriterium "gleiches Wort" statt "gleiche Wortart" (Wörterbuchpraxis).

## 3. Mögliche übersehene Homonyme (Skript)

Skript homonym_scan2.py: Gleiche (akzentfreie) Schreibung der Grundform bei getrennten Lemmata kommt nur in den 12 bekannten Paaren vor; keine weitere Lemma-ID mit Suffix -1/-2. Skript homonym_scan.py (Zeilen eines Lemmas mit abweichender Wortart, Genus, Stammform, Infinitiv oder ohne gemeinsame Bedeutungswörter): 9 Treffer, nur 1 echter Befund (curare). Grenze: Gleichklang einer Verbform mit einem Substantiv anderer Lemmata (z. B. Verbform = anderes Lemma) wird so nicht erfasst.

| Lemma | Urteil | Sicherheit | Begründung |
|---|---|---|---|
| L-esse | kein Homonym | hoch | est/sunt (Formeinträge) und esse/sum gehören zum selben Verb; Zusammenfassung richtig. |
| L-curare | falsch zusammengefasst (Bedeutungen) | mittel | W-B3-L63-12 "cūrāre/dare/suscipere/trādere (m. Gerundiv) = lassen/geben/auf sich nehmen/übergeben" ist eine Sammelzeile aus vier Verben. Dem Lemma cūrāre sollte nur "lassen" (cūrāre + Gerundiv) zugeschrieben werden; "geben", "auf sich nehmen", "übergeben" gehören zu dare, suscipere, trādere und stehen derzeit als Bedeutungen von cūrāre. Kein Homonym, aber Bedeutungsfehler im Lemma. |
| L-prodesse | kein Homonym | hoch | Zusatz "aber: prōdes (-d- nur vor Formen mit e)" ist Formhinweis, kein anderes Wort. |
| L-praebere | kein Homonym | hoch | sē praebēre = reflexive Verwendung desselben Verbs. |
| L-sol | kein Homonym | hoch | sōl oriēns ist Wendungs-Kasten zum selben Wort. |
| L-cum-2 | kein Homonym | hoch | Subjunktion mit modusabhängiger Bedeutung, ein Wort. |
| L-interesse | kein Homonym (optional Untergruppe) | mittel | interesse (dazwischen sein) und unpersönliches interest (es liegt daran, m. Gen.) sind dasselbe Verb; Bedeutung weicht stark ab, eigene Untergruppe "unpersönlich" möglich. |
| L-ferre | kein Homonym | hoch | fertur/feruntur (m. NcI) = Passiv von ferre, Sonderbedeutung "man sagt". |
| L-aliquis | kein Homonym | hoch | aliquis (subst.) und aliquī (adj.) = ein Pronomen mit zwei Gebrauchsweisen. |

## 4. Wendungen: Stichprobe 80 (seed 1212)

Befunde (die übrigen 69 sind in Ordnung; vollständige Liste in der JSON):

| Wort-ID | Latein | Kernwort jetzt | Vorschlag Zusatz | Sicherheit | Begründung |
|---|---|---|---|---|---|
| W-B2-L37-24 | bene ēvenit, quod | L-quod | L-evenire (ergaenzen) | hoch | "bene ēvenit, quod": das Verb ist ēvenīre (lemma vorhanden, dessen Wendungsliste enthält die Zeile nicht); quod bleibt als Konjunktion richtig. |
| W-B3-L64-10 | factum est, ut | L-fieri | L-ut-2 (pruefen) | niedrig | "factum est, ut": fieri als Zuordnung vertretbar (Passiv von facere), die Konstruktion mit ut-2 fehlt; Hinweis, kein Fehler. |
| W-B3-L51-11 | cupīdine inductus, -a, -um | L-inducere | L-cupido (ergaenzen) | mittel | "cupīdine inductus": cupīdine ist Form von cupīdō (Lemma vorhanden, ohne Wendung); inducere bleibt richtig. |
| W-B3-L67-16 | neque quicquam | L-quisquam | L-neque-nec (ergaenzen) | niedrig | "neque quicquam": wie W-B3-L67-15. |
| W-B3-L62-05 | operam dare (m. Dat.) | L-opera | L-dare (ergaenzen) | niedrig | "operam dare": opera ist richtig, die Wendung ist zugleich eine Konstruktion von dare. |
| W-B1-L10-04 | poenā/poenīs afficere | L-poena | L-afficere (ergaenzen) | hoch | "poenā/poenīs afficere = bestrafen": die Wendung gehört zu afficere (Wendungsliste von afficere enthält nur W-B1-L08-14..17); poena bleibt zweites Kernwort. |
| W-B2-L36-19 | uxōrem dūcere | L-uxor | L-ducere (ergaenzen) | hoch | "uxōrem dūcere = heiraten": die Redewendungs-Bedeutung hängt an dūcere; bisher nur uxor zugeordnet, ducere hat die Wendung nicht. |
| W-B3-L67-26 | In latere meō haeret. | L-haerere | L-latus-2 (ergaenzen) | mittel | "In latere meō haeret": latere = Form von latus, lateris (latus-2, ohne Wendung); haerere bleibt. |
| W-B2-L47-19 | Rōmānī Caesarī ultrō honōribus afficiunt. | L-ultro | L-afficere, L-honor (ergaenzen) | mittel | "honōribus afficiunt": Kernwort ultrō passt zur Beispielfunktion, die Form afficiunt (Lemma afficere) und honōribus (honor) fehlen. |
| W-B3-L67-15 | neque quisquam | L-quisquam | L-neque-nec (ergaenzen) | niedrig | "neque quisquam": Kernwort ist die Verbindung neque + quisquam; neque fehlt als Kernwort. |
| W-B1-L12-24 | ēiusmodī arma | L-modus | L-is (pruefen) | niedrig | "ēiusmodī arma": ēiusmodī = ēius + modī; modus als Kernwort richtig, is optional. |

Kein zugeordnetes Kernwort in der Stichprobe war falsch (nicht in der Wendung enthalten); Fehlerart ausschließlich "weiteres wichtiges Kernwort fehlt".

## 5. Weitere Befunde aus der Formprüfung aller Wendungen

| Wort-ID | Latein | Kernwort jetzt | Vorschlag Zusatz | Sicherheit | Begründung |
|---|---|---|---|---|---|
| W-B2-L38-08 | spem dēpōnere = die Hoffnung aufgeben | L-spes | L-deponere (ergaenzen) | hoch | Das Verb dēpōnere trägt die Wendungsbedeutung "aufgeben"; Lemma deponere hat keine Wendung. |
| W-B3-L56-16 | vellem/nōllem | L-utinam | L-velle, L-nolle (ergaenzen) | hoch | vellem/nōllem sind Formen von velle/nōlle; Kernwort utinam nur als Funktionsbezug (Wunsch). velle/nolle haben keine Wendung. |
| W-B3-L56-17 | velim/nōlim | L-utinam | L-velle, L-nolle (ergaenzen) | hoch | wie W-B3-L56-16. |
| W-B3-L66-22 | (im Relativsatz im Konj.) | L-quippe |  (kein_lateinischer_text) | hoch | Eintrag hat keinen lateinischen Text und keine deutsche Bedeutung, nur einen Grammatikhinweis zu quippe quī; sollte als Anmerkung zu W-B3-L66-21 geführt werden, nicht als Wendung. |

## 6. Wendungen ohne Kernwort (10)

| Wort-ID | Latein | Vorschlag Kernwörter | Sicherheit | Begründung |
|---|---|---|---|---|
| W-B1-L22-18 | nūllo modō | L-nullus, L-modus | hoch | nūllō modō = Abl. von nullus + modus; beide Kernwörter. |
| W-B1-L22-21 | ex eō tempore | L-tempus, L-is | mittel | ex eō tempore: Kernwort tempus; is (eō) mit; ē/ex nur als Funktionswort, optional. |
| W-B2-L27-11 | rēs pūblica, reī pūblicae f | L-res, L-publicus | hoch | rēs pūblica = feste Verbindung; beide Kernwörter. Alternative: als eigenes Lemma/Mehrwortausdruck führen (mittel). |
| W-B2-L29-25 | Amīcus mihi auxilium negat. | L-negare, L-auxilium | hoch | Beispielsatz zu negāre (+ Dat. + Akk.) "verweigern"; auxilium zweites Kernwort; ubi-2 war falsch. |
| W-B2-L34-32 | homō dē plēbe | L-homo, L-plebs | hoch | homō dē plēbe; dē optional. |
| W-B2-L36-29 | diēs noctēsque | L-dies, L-nox | hoch | diēs noctēsque, beide Kernwörter. |
| W-B2-L36-30 | sub monte | L-sub, L-mons | hoch | sub monte = Bedeutung "am Fuß des Berges"; beide Kernwörter. |
| W-B2-L49-26 | terrā marīque | L-terra, L-mare | hoch | terrā marīque, beide Kernwörter. |
| W-B2-L50-18 | in summō templō | L-summus, L-templum | hoch | in summō templō; summus trägt die Bedeutung "oben/am höchsten". |
| W-B3-L57-29 | vel etiam | L-vel, L-etiam | hoch | vel etiam, beide Kernwörter. |

## 7. Wendungen mit mehr als 3 Kernwörtern

Keine (Maximum 3). Mit 2 oder 3 Kernwörtern: 3 Sammelzeilen (doppelter Akkusativ), alle in Ordnung:

- W-B2-L40-17 vocāre/dīcere (m. dopp. Akk.): L-vocare, L-dicere - Sammelzeile aus zwei Verben, beide enthalten; Konstruktion doppelter Akkusativ.
- W-B2-L40-18 putāre/dūcere/habēre (m. dopp. Akk.): L-putare, L-ducere, L-habere - drei Verben, alle enthalten; Bedeutung "halten für" gilt für jedes Verb in dieser Konstruktion.
- W-B2-L40-19 facere/reddere (m. dopp. Akk.): L-facere, L-reddere - zwei Verben, beide enthalten.
