# Wichtigkeitsstufen für den Lateinwortschatz (Adeamus! C, Bd. 1-3)
Stand 11.12.2026. Helfer-Ergebnis, VORSCHLAG, ungeprüft. Grundlage: `wortschatz_abgleich_kernlisten.json` (DCC-1000, RLP-500, KWS-900, OCR-AS) und `lemmata.json`. Skripte: `/home/claude/skripte/gewichtung/stufen.py`, `ergebnis.py`. Alle Zahlen kommen aus dem Skript.

## 1. Regel (10 Zeilen)
1. Rang = DCC-Rang; fehlt er (Homonym-Lücke), ersatzweise der RLP-500-Rang (markiert). DCC und RLP zählen als EINE Quelle (LASLA); KWS-900 und OCR-AS sind zwei weitere. Maximal also 3 unabhängige Quellen.
2. **Stufe 1 Kern**: Rang <= 300 und mind. eine Schulliste (KWS oder OCR) bestätigt; oder Rang <= 500 und in KWS und OCR.
3. **Stufe 2 wichtig**: Rang <= 1000 (auch ohne Schulliste), oder in mind. einer Schulliste ohne Rang.
4. **Stufe 3 Rand**: in keiner der vier Listen.
5. Abweichung vom Vorschlag: "in allen unabhängigen Quellen" allein ergäbe auch bei Rang 501-1000 Stufe 1 (+170 Wörter, Kern wäre rund 600 = 47 %). Mit Rangdeckel 500 bleibt der Kern bei etwa einem Drittel. Hoher Rang ohne jede Schulliste (nur LASLA) reicht nicht für Stufe 1 (zwei unabhängige Quellen müssen übereinstimmen).
6. (a) Signalwörter (Präp., Konj., Subj., Pronomen, esse/posse/velle/nolle/malle/ire/ferre/fieri): Stufe 1 sobald in irgendeiner Liste; sonst mind. Stufe 2. Partikeln mind. Stufe 2.
7. (b) Musterwörter der Formentabellen: mind. Stufe 2. (c) Dichterwörter mit Rang <= 300: Stufe 2. (d) Kardinalzahlen mind. Stufe 2.
8. Nur markiert, nicht verschoben: Sachwortschatz Römerleben, Eigennamen-nahe Wörter, Verben aus den Stammform-Kästen.
9. Unsichere Zuordnung (DCC unsicher, Homonym -1/-2, Rang nur RLP, Wortfamilie, Alias-Zeile "x or y"): `unsicher=true` mit Gründen; Stufe nach Regel, nicht geraten. Die Basisstufe vor den Sonderregeln steht in `stufe_nur_rangregel`.
10. Ergänzungswörter (73 fehlende Kernwörter aus >= 2 Listen) und Wendungen (Stufe = höchste Stufe der Kernwörter) nach derselben Regel bzw. als Vorschlag.

## 2. Zahlen
**Fakten.** Lemmata je Stufe (Basisregel -> nach Sonderregeln): Kern 419 -> 430, wichtig 568 -> 565, Rand 285 -> 277 (gesamt 1272).

| Band | neu eingeführt | Stufe 1 Kern | Stufe 2 wichtig | Stufe 3 Rand | Anteil Kern |
|---|---|---|---|---|---|
| 1 | 452 | 234 | 177 | 41 | 52 % |
| 2 | 457 | 145 | 234 | 78 | 32 % |
| 3 | 363 | 51 | 154 | 158 | 14 % |

- Stufe-1-Wörter, die erst in Band 3 eingeführt werden: **51** (in Band 2 oder 3: 196). Liste: ūsus, umquam, iniūria, post, trāns, eō, dūrus, spatium, plēnus, ūllus, inde, facilis, ratiō, latus, aliquis, aliquid, certus, ob, eō magis, prīnceps, loquī, ūtī, vērō, morī, satis/sat, audēre, quīdam, tamquam, etsī, quīn, causā, sequī, genus, similis, patī, arbor, quasi, adversus, fierī, quālis, levis, quō … eō, quisque, quisquis, quīcumque, quamvīs, sīve/seu, premere, quisquam, quō, nāscī, hinc.
- Stufe-3-Wörter, die schon in Band 1 stehen: **41**. Liste: serva, lectus, cēnāre, cessāre, quaesō/quaesumus, vendere, theātrum, lūdus, gladiātor, fūr, bestia, ōrātor, explicāre, nūper, comprehendere, sollicitāre, convincere, recreāre, rārō, domum, dēcēdere, tunica, toga, abdere, vīcus, domī, dēpōnere, mīrus, indicium, reprehendere, scelerātus, torquēre, īnstāre, umerus, cōnstat, dēmittere, ruere, inīre, praeterīre, restituere, auspicium.
- Unabhängige Quellen je Lemma (0/1/2/3): 0: 285, 1: 160, 2: 255, 3: 572
- Als unsicher markiert: 126 Lemmata, davon Homonyme (-1/-2): 24. Sonderfall-Markierungen: dichtersprache 4, eigenname_nah 4, funktionswort 95, funktionswort_partikel 15, musterwort 56, sachwortschatz 52, stammform_kasten 110, wortfamilie 27, zahlwort 7.
- Ergänzungswörter (73): Kern 14, wichtig 59. Wendungen (293, Stufe-Vorschlag): Stufe 1: 123, Stufe 2: 118, Stufe 3: 42, Stufe None: 10 (None = kein Kernwort zugeordnet).

### Verteilung je Buchlektion (68 Zeilen)

| Bd | L | Kern | wichtig | Rand | gesamt |
|---|---|---|---|---|---|
| 1 | 1 | 16 | 9 | 1 | 26 |
| 1 | 2 | 7 | 13 | 3 | 23 |
| 1 | 3 | 13 | 7 | 1 | 21 |
| 1 | 4 | 12 | 11 | 1 | 24 |
| 1 | 5 | 9 | 8 | 5 | 22 |
| 1 | 6 | 11 | 5 | 3 | 19 |
| 1 | 7 | 9 | 11 | 3 | 23 |
| 1 | 8 | 9 | 8 | 4 | 21 |
| 1 | 9 | 16 | 6 | 4 | 26 |
| 1 | 10 | 15 | 7 | 1 | 23 |
| 1 | 11 | 14 | 6 | 1 | 21 |
| 1 | 12 | 9 | 8 | 1 | 18 |
| 1 | 13 | 11 | 4 | 3 | 18 |
| 1 | 14 | 13 | 8 | 0 | 21 |
| 1 | 15 | 8 | 10 | 0 | 18 |
| 1 | 16 | 8 | 10 | 0 | 18 |
| 1 | 17 | 9 | 3 | 2 | 14 |
| 1 | 18 | 4 | 11 | 2 | 17 |
| 1 | 19 | 11 | 7 | 1 | 19 |
| 1 | 20 | 8 | 8 | 1 | 17 |
| 1 | 21 | 7 | 8 | 3 | 18 |
| 1 | 22 | 6 | 3 | 0 | 9 |
| 1 | 23 | 5 | 5 | 0 | 10 |
| 1 | 24 | 4 | 1 | 1 | 6 |
| 1 | 25 | 0 | 0 | 0 | 0 |
| 2 | 26 | 14 | 9 | 0 | 23 |
| 2 | 27 | 6 | 14 | 1 | 21 |
| 2 | 28 | 12 | 8 | 2 | 22 |
| 2 | 29 | 10 | 9 | 1 | 20 |
| 2 | 30 | 5 | 12 | 1 | 18 |
| 2 | 31 | 4 | 11 | 3 | 18 |
| 2 | 32 | 6 | 10 | 2 | 18 |
| 2 | 33 | 6 | 10 | 2 | 18 |
| 2 | 34 | 3 | 8 | 8 | 19 |
| 2 | 35 | 8 | 8 | 3 | 19 |
| 2 | 36 | 7 | 7 | 4 | 18 |
| 2 | 37 | 7 | 12 | 0 | 19 |
| 2 | 38 | 10 | 10 | 2 | 22 |
| 2 | 39 | 4 | 10 | 3 | 17 |
| 2 | 40 | 6 | 10 | 5 | 21 |
| 2 | 41 | 8 | 9 | 3 | 20 |
| 2 | 42 | 1 | 9 | 6 | 16 |
| 2 | 43 | 4 | 11 | 3 | 18 |
| 2 | 44 | 4 | 9 | 2 | 15 |
| 2 | 45 | 2 | 9 | 2 | 13 |
| 2 | 46 | 6 | 8 | 7 | 21 |
| 2 | 47 | 0 | 6 | 8 | 14 |
| 2 | 48 | 2 | 8 | 5 | 15 |
| 2 | 49 | 6 | 8 | 3 | 17 |
| 2 | 50 | 4 | 9 | 2 | 15 |
| 3 | 51 | 2 | 8 | 8 | 18 |
| 3 | 52 | 0 | 8 | 11 | 19 |
| 3 | 53 | 4 | 5 | 11 | 20 |
| 3 | 54 | 4 | 8 | 7 | 19 |
| 3 | 55 | 1 | 14 | 6 | 21 |
| 3 | 56 | 3 | 11 | 9 | 23 |
| 3 | 57 | 2 | 13 | 6 | 21 |
| 3 | 58 | 2 | 12 | 10 | 24 |
| 3 | 59 | 4 | 9 | 7 | 20 |
| 3 | 60 | 6 | 9 | 8 | 23 |
| 3 | 61 | 2 | 8 | 8 | 18 |
| 3 | 62 | 2 | 5 | 15 | 22 |
| 3 | 63 | 5 | 7 | 8 | 20 |
| 3 | 64 | 4 | 4 | 10 | 18 |
| 3 | 65 | 1 | 12 | 7 | 20 |
| 3 | 66 | 4 | 7 | 7 | 18 |
| 3 | 67 | 4 | 9 | 6 | 19 |
| 3 | 68 | 1 | 5 | 14 | 20 |

### Die 40 auffälligsten Fälle
**A. Sehr häufig, aber spät** (Stufe 1, erst Band 3; sortiert nach Rang):

| Wort | Rang | Einführung | Hinweis |
|---|---|---|---|
| aliquis, aliquid | 77 | B3 L57 | Lemmabildung im Bestand "mittel" |
| causā | 96 | B3 L61 | Homonym (-1/-2); Rang nur aus RLP-500 (Homonym-/Zuordnungslücke in DCC); Lemmabildung im Bestand "mittel" |
| sequī | 108 | B3 L62 |  |
| quīdam | 126 | B3 L60 |  |
| quisquis | 129 | B3 L66 |  |
| fierī | 146 | B3 L64 |  |
| post | 164 | B3 L53 | DCC-Zuordnung unsicher (Homonym/Alias/Plural/Wortart); Homonym (-1/-2); Lemmabildung im Bestand "mittel" |
| genus | 170 | B3 L62 |  |
| ūllus | 178 | B3 L54 |  |
| patī | 185 | B3 L63 |  |
| quisque | 197 | B3 L65 |  |
| levis | 220 | B3 L64 |  |
| premere | 240 | B3 L67 |  |
| dūrus | 249 | B3 L54 |  |
| morī | 253 | B3 L60 |  |
| ratiō | 256 | B3 L56 |  |
| quālis | 263 | B3 L64 |  |
| nāscī | 266 | B3 L67 |  |
| audēre | 270 | B3 L60 |  |
| hinc | 280 | B3 L68 | Rang nur aus RLP-500 (Homonym-/Zuordnungslücke in DCC) |

**B. Selten, aber früh** (Stufe 3, Band 1; die 20 frühesten, ohne Wortfamilien-Verdachtsfälle):

| Wort | Einführung | Markierung |
|---|---|---|
| cessāre | B1 L2 |  |
| lectus | B1 L2 | sachwortschatz |
| quaesō/quaesumus | B1 L3 |  |
| vendere | B1 L4 | stammform_kasten |
| bestia | B1 L5 | sachwortschatz |
| fūr | B1 L5 |  |
| gladiātor | B1 L5 | sachwortschatz |
| lūdus | B1 L5 | sachwortschatz |
| theātrum | B1 L5 | sachwortschatz |
| explicāre | B1 L6 |  |
| nūper | B1 L6 |  |
| ōrātor | B1 L6 | sachwortschatz |
| comprehendere | B1 L7 | stammform_kasten |
| convincere | B1 L7 | stammform_kasten |
| sollicitāre | B1 L7 |  |
| dēcēdere | B1 L8 | stammform_kasten |
| recreāre | B1 L8 |  |
| rārō | B1 L8 |  |
| abdere | B1 L9 | stammform_kasten |
| toga | B1 L9 | sachwortschatz |

Einschätzung: Bei B ist Frühe oft sachlich begründet (Handlung in Lektion 1-9 spielt im Haus, Theater, Amphitheater). Stufe 3 heißt dort nicht "weglassen", sondern "geringere Prüfstrenge, seltene Wiederholung". Bei A sind mehrere Wörter durch Lemma-Zuordnung (Formen, Alias) verzerrt, siehe Hinweisspalte.

## 3. Sonderfälle (Listen)

### (a) Funktionswörter: 110 Lemmata. Frage: unabhängig vom Rang in Stufe 1?
Entscheidung (Einschätzung): Ja für Signalwörter, die in irgendeiner Liste stehen, weil ein falsch gelesenes cum/ut/quod/quamquam den ganzen Satz kippt; hier zählt nicht die Häufigkeit, sondern die Wirkung auf das Satzverständnis. Nein für Partikeln und Adverbien (nur Mindeststufe 2). Hochgestuft durch die Regel (Stufe -> 1 bzw. 2):
salvē (S2 statt S3, B1L2), super (S1 statt S2, B1L9), mālle (S1 statt S2, B1L14), immō (S2 statt S3, B1L19), quamquam (S1 statt S2, B1L24), intrā (S1 statt S2, B2L28), praeter (S1 statt S2, B2L32), circum (S1 statt S2, B2L35), quoniam (S1 statt S2, B2L37), namque (S1 statt S2, B2L41), quisnam (S2 statt S3, B2L42), propter (S1 statt S2, B2L43), equidem (S2 statt S3, B2L47), trāns (S1 statt S2, B3L53), utinam (S2 statt S3, B3L56), tamquam (S1 statt S2, B3L60), etsī (S1 statt S2, B3L60), quīn (S1 statt S2, B3L61), quasi (S1 statt S2, B3L63), quamvīs (S1 statt S2, B3L66), vērum (S2 statt S3, B3L68).
Unverändert Stufe 1 bleibt der Rest (89 Wörter, u. a. et, in, ad, qui, ego, esse). Funktionswörter ohne jeden Listentreffer (nur Mindeststufe 2 durch Setzung, Fachprüfung nötig): salvē, immō, quisnam, equidem, utinam, vērum.

### (b) Musterwörter der Formentabellen: 56 Lemmata gefunden (Quelle: Tabellentitel/Musterwort-Felder in `band1-3_formen_buch_konsens.json`, Zuordnung per Hand-Liste in `stufen.py`).
Davon durch die Regel hochgestuft (Basis Stufe 3): keines. Weitere Musterwörter mit Stufe 2 (nicht Kern): monēre, trēs, pulcher, ācer, brevis, dīves. Nicht als Lemma im Bestand (Muster steckt nur in den Tabellen): longior, longissimus (Komparation), duo; sie brauchen als Formenbeispiele einen eigenen Pfad (Ergänzungswort oder Formenkarte).
Einschätzung: pulcher, ācer, brevis, dīves, vestis, ager sind nur Beispiel für ein Formenmuster; das Wort selbst bleibt Stufe 2, das Muster (Formen) sollte als eigenes Lernziel unabhängig von der Wortstufe streng geprüft werden.

### (c) Rang nur wegen Dichtersprache: fātum (Rang 157), umbra (Rang 257), carmen (Rang 254), ferus (Rang 222)
Verfahren: Kandidaten = Rang <= 1000 ohne KWS und OCR (56 Lemmata, im Skript geprüft), davon fachlich als dichterlastig gesetzt: nur die vier Wörter mit Rang <= 300 (S1 -> S2). Übrige Verdachtsfälle mit Rang 301-1000 bleiben Stufe 2: certē, supplicium, vinculum, quondam, poēta, impōnere, subīre, creāre, trānsīre, ēripere, flēre, adicere, cornū, tendere, illūc, membrum, ēdere, addūcere, spargere, amplus, āiō, cupīdō, dēferre, decet, tenebrae, fūnus, nimis, medicus, vacāre, mundus, lapis, contemnere, extrēmus, rērī, cōnfitērī, dēdūcere, revertī, merēre, ēdīcere, certō, animal, lūna, īrāscī, differre, vērē, quippe, fruī, proprius, caelestis, vōtum.
Nicht erkennbar mit den Daten: ob Wörter wie tunc, namque (Rang entstammt der "x or y"-Zeile von tum/nam) dichtersprachlich sind; sie sind als Alias markiert.

### (d) Zahlwörter, Eigennamen-nahe Wörter, Sachwortschatz
- Zahlwörter (7): novem (S2 statt S3, B1L4), mīlle (S1, B1L4), trēs (S2, B1L4), sex (S2 statt S3, B1L4), ūnus (S1, B1L13), centum (S2, B2L29), ambō (S3, B3L53). duo, quattuor ... duodecim stehen nur in der Tabelle 4 (nicht als Lemma); Vorschlag: Zahlenreihe 1-12 als ein Block Stufe 2.
- Eigennamen-nahe (2): Rōmānus (S2, B1L4), Chrīstiānus (S3, B3L60). Römische Namen und Orte sind im Bestand sonst nicht lemmatisiert.
- Sachwortschatz Römerleben/Kultur (52 markiert, von Hand gesetzte Wortliste in `stufen.py`; Stufe unverändert). Davon in Stufe 3: serva, lectus, theātrum, lūdus, gladiātor, bestia, ōrātor, tunica, toga, vīcus, auspicium, cella, crux, aquaeductus, thermae, venēnum, statua, olīva, ōrāculum, fossa, Chrīstiānus, libellus, ecclēsia, columna, versus, pānis. Vorschlag: eigene Kultur-Schiene (Bildkarten, Sachwissen), nicht über die Prüfstrenge steuern.
- Verben aus den Stammform-Kästen der Lektionen (110 markiert; Stammformen sind ein eigenes Lernziel). Davon in Stufe 3: vendere, comprehendere, convincere, dēcēdere, abdere, dēpōnere, reprehendere, torquēre, dēmittere, inīre, praeterīre, restituere, exstinguere, flectere.

### Wortfamilien-/Formverdacht (Stufe nicht geändert, 27 Lemmata, von Hand gesetzt)
serva (S3, B1L1), cēnāre (S3, B1L2), domum (S3, B1L8), domī (S3, B1L10), cōnstat (S3, B1L18), maximē (S3, B2L31), prīmum (S2, B2L37), prīmō (S3, B2L38), suprēmus (S3, B2L39), futūrus (S3, B2L46), cōnscius (S3, B2L46), facile (S3, B2L46), multō (S3, B3L52), vāstāre (S3, B3L53), sērō (S3, B3L53), valētūdō (S3, B3L56), sānāre (S3, B3L56), citō (S3, B3L56), superior (S3, B3L59), dīligentia (S3, B3L60), iūstitia (S3, B3L60), philosophārī (S3, B3L64), philosophus (S3, B3L64), propius (S3, B3L64), philosophia (S3, B3L66), īnferior (S3, B3L68), vērum (S2 statt S3, B3L68).

## 4. Ergänzungswörter (73 fehlende Kernwörter, Stufe nach derselben Regel)

| DCC | Wort | Stufe | Listen | Sonderfall | Hinweis bei uns |
|---|---|---|---|---|---|
| 91 | prīmus -a -um | 1 | 4 |  | bei uns nur prīmum/prīmō (Adv.) und Wendungen prīmā nocte/lūce; kein L |
| 99 | superus -a -um | 1 | 2 |  | bei uns stattdessen summus, suprēmus, superior, superī |
| 183 | pectus -oris n. | 1 | 3 |  | nicht im Bestand |
| 221 | duo duae duo | 1 | 3 |  | bei uns nur Wendung duōbus annīs post (B3 L53); kein Lernwort duo |
| 234 | silva -ae f. | 1 | 4 |  | nichts Verwandtes gefunden |
| 268 | pereō -īre -iī -itum | 1 | 4 |  | nichts Verwandtes gefunden |
| 274 | simul | 1 | 4 |  | nichts Verwandtes gefunden |
| 276 | mūnus mūneris n. | 1 | 4 |  | nichts Verwandtes gefunden |
| 307 | ve | 1 | 4 | funktionswort | nichts Verwandtes gefunden |
| 336 | quā | 1 | 2 | funktionswort | nichts Verwandtes gefunden |
| 480 | rumpō rumpere rūpī ruptum | 1 | 3 |  | nichts Verwandtes gefunden |
| 588 | suprā | 1 | 2 | funktionswort | W-B2-L39-24: suprēmus, -a, -um (lernwort) |
| 787 | antequam | 1 | 2 | funktionswort | nichts Verwandtes gefunden |
| 831 | quōmodo | 1 | 2 | funktionswort | nichts Verwandtes gefunden |
| 204 | parum | 2 | 2 |  | bei uns parvus, aber nicht parum |
| 312 | coepī coepisse coeptus | 2 | 2 |  | bei uns als Stammform coepī unter incipere (B1 L22), kein eigenes Lemm |
| 335 | iugum -ī n. | 2 | 2 |  | nichts Verwandtes gefunden |
| 356 | mollis -e | 2 | 2 |  | nichts Verwandtes gefunden |
| 389 | canō canere cecinī cantum | 2 | 2 |  | W-B2-L39-04: cantāre, cantō (lernwort); W-B2-L44-18: canis, canis m/f  |
| 396 | illīc | 2 | 2 |  | nichts Verwandtes gefunden |
| 420 | aura -ae f. | 2 | 2 |  | W-B1-L17-19: aureus, -a, -um (lernwort); W-B2-L34-24: aurum, -ī n (ler |
| 424 | aequor aequoris n. | 2 | 2 |  | W-B3-L57-08: aequus, -a, -um (lernwort); W-B3-L57-09: aequō animō (wen |
| 425 | misceō miscēre miscuī mixtum | 2 | 2 |  | nichts Verwandtes gefunden |
| 467 | amnis -is m. | 2 | 2 |  | nichts Verwandtes gefunden |
| 483 | aspiciō -ere -spēxī -spectum | 2 | 2 |  | nichts Verwandtes gefunden |
| 507 | singulī -ae -a | 2 | 2 |  | W-B3-L68-05: singulāris, -e (lernwort) |
| 509 | noceō nocēre nocuī | 2 | 3 |  | nichts Verwandtes gefunden |
| 526 | prior prius | 2 | 4 |  | nichts Verwandtes gefunden |
| 528 | dubius -a -um | 2 | 2 |  | W-B2-L34-12: dubitāre, dubitō (lernwort); W-B2-L34-13: dubitāre dē fid |
| 531 | quemadmodum | 2 | 2 |  | nichts Verwandtes gefunden |
| 545 | nūdus -a -um | 2 | 2 |  | nichts Verwandtes gefunden |
| 550 | pateō patēre patuī | 2 | 2 |  | W-B1-L13-24: pater, patris m (lernwort) |
| 592 | ingrātus -a -um | 2 | 2 |  | nichts Verwandtes gefunden |
| 612 | caedō caedere cecīdī caesum | 2 | 2 |  | W-B2-L46-20: caēdes, caedis f; Gen. Pl. caedium (lernwort) |
| 628 | dīvidō -ere dīvīsī dīvīsum | 2 | 3 |  | W-B2-L31-22: dīves; Gen. dīvitis (lernwort); W-B3-L56-25: dīvīnus, -a, |
| 632 | vehō vehere vēxī vectum | 2 | 3 |  | W-B3-L51-12: vehemēns;
Gen. vehementis (lernwort) |
| 662 | rīpa -ae f. | 2 | 2 |  | nichts Verwandtes gefunden |
| 665 | vetō -āre vetuī vetītum | 2 | 2 |  | W-B2-L31-21: vetus; Gen. veteris (lernwort) |
| 666 | cohors cohortis f. | 2 | 3 |  | nichts Verwandtes gefunden |
| 679 | ideō | 2 | 2 |  | W-B2-L41-17: īdem, eadem, idem (lernwort); W-B2-L41-18: īdem ... ac .. |
| 693 | interim | 2 | 2 |  | W-B1-L18-23: intereā (lernwort); W-B1-L23-09: inter (m. Akk.) (lernwor |
| 695 | lateō latēre latuī | 2 | 2 |  | W-B3-L56-23: latus, lateris n (lernwort); W-B3-L67-26: In latere meō h |
| 699 | interficiō -ficere -fēcī -fectum | 2 | 4 |  | nichts Verwandtes gefunden |
| 706 | fōns fontis m. | 2 | 2 |  | nichts Verwandtes gefunden |
| 712 | dīvitiae -ārum f. pl. | 2 | 2 |  | W-B2-L31-22: dīves; Gen. dīvitis (lernwort) |
| 731 | cōnstō -stāre -stitī | 2 | 2 |  | W-B1-L09-04: cōnsul, -is m (lernwort); W-B1-L15-03: cōnspicere, cōnspi |
| 752 | rārus -a -um | 2 | 2 |  | nichts Verwandtes gefunden |
| 779 | cinis cineris m./f. | 2 | 2 |  | bei uns nur als Lektüre-Wortangabe (B1 L25, cinis, -eris), nicht lemma |
| 781 | recēns -ntis | 2 | 2 |  | W-B2-L35-26: recipere, recipiō, recēpī, receptum (lernwort) |
| 788 | reliquus -a -um | 2 | 3 |  | bei uns relinquere, aber nicht reliquus |
| 789 | semel | 2 | 2 |  | nichts Verwandtes gefunden |
| 791 | sīcut | 2 | 3 |  | nichts Verwandtes gefunden |
| 792 | peccō -āre | 2 | 2 |  | nichts Verwandtes gefunden |
| 803 | hiems hiemis f. | 2 | 2 |  | nichts Verwandtes gefunden |
| 816 | validus -a -um | 2 | 2 |  | nichts Verwandtes gefunden |
| 823 | rēctus -a -um | 2 | 3 |  | bei uns nur als Stammform/PPP von regere (rēctum), kein Lernwort rēctu |
| 833 | forsitan, fortasse | 2 | 2 |  | nichts Verwandtes gefunden |
| 836 | secundus -a -um | 2 | 3 |  | nichts Verwandtes gefunden |
| 867 | quattuor | 2 | 2 |  | nichts Verwandtes gefunden |
| 876 | audāx audācis | 2 | 2 |  | W-B2-L33-10: audācia, -ae f (lernwort) |
| 878 | praetor -ōris m. | 2 | 3 |  | W-B1-L21-04: praetereā (lernwort); W-B1-L21-13: praeterīre, praetereō, |
| 879 | rūs rūris n. | 2 | 3 |  | nichts Verwandtes gefunden |
| 882 | prīvātus -a -um | 2 | 2 |  | W-B2-L40-10: Iāsōn rēgem pelle prīvat. (wendung) |
| 885 | ingredior -gredī -gressus sum | 2 | 2 |  | nichts Verwandtes gefunden |
| 890 | comparō -āre | 2 | 3 |  | nichts Verwandtes gefunden |
| 912 | ēgredior ēgredī ēgressus sum | 2 | 2 |  | nichts Verwandtes gefunden |
| 914 | decem | 2 | 2 |  | W-B1-L08-30: dēcēdere, dēcēdō (lernwort); W-B1-L20-01: dēcēdere, dēcēd |
| 918 | frequēns -ntis | 2 | 2 |  | nichts Verwandtes gefunden |
| 935 | ēdūcō -dūcere -dūxī -ductum | 2 | 2 |  | nichts Verwandtes gefunden |
| 936 | frūmentum -ī n. | 2 | 3 |  | nichts Verwandtes gefunden |
| 954 | cōnsuētūdo -inis f. | 2 | 2 |  | W-B3-L65-05: cōnsuēscere, cōnsuēscō, cōnsuēvī, cōnsuētum (lernwort) |
| 979 | fidēlis -e | 2 | 2 |  | nichts Verwandtes gefunden |
| 991 | vulgō | 2 | 2 |  | W-B3-L56-09: vulgus, -ī n (lernwort) |

Drei weitere Wörter stehen nicht in DCC, aber in zwei anderen Listen (z. B. potius): potius; extra/extrā; pons/pōns.

## 5. Wendungen
Stufe-Vorschlag = höchste Stufe (kleinste Zahl) der zugeordneten Kernwörter. Verteilung: Stufe 1: 123, Stufe 2: 118, Stufe 3: 42, Stufe None: 10. Einzelzeilen in der JSON (`wendungen_vorschlag`); unsicher bei 0 oder mehreren Kernwörtern oder Zuordnung "unklar": 13. Einschätzung: Eine Wendung aus lauter Kernwörtern kann selbst selten sein (Beispiel unten), die Ableitung ist nur ein Startwert; eine Wendung ist zusätzlich ein eigener Merkposten.

## 6. Stichprobe (random.seed(1212), 20 je Stufe aus der Reihenfolge von lemmata.json)
Urteil = meine fachliche Einschätzung, ob eine Lateinlehrkraft zustimmen würde (kein externer Fachmensch befragt).

**Stufe 1 (Kern)**

| Wort | Bedeutung | Rang | Listen | Bd/L | Urteil |
|---|---|---|---|---|---|
| quīdam | ein gewisser, Pl. einige; (abschwäc | 126 | DRKO | 3/60 | ok |
| spatium | der Raum; der Zeitraum | 426 | DRKO | 3/54 | leichter Zweifel: Rang 426, Stufe 1/2 Grenzfall |
| placēre | gefallen | 287 | DRK | 1/14 | ok |
| diū | lange (Zeit) | 361 | DRKO | 1/13 | ok |
| tantus | so groß | 105 | DRKO | 2/35 | ok |
| vester | euer | 282 | DRKO | 1/20 | ok |
| arma | die Waffen | 98 | DRKO | 1/8 | ok |
| umquam | jemals | 482 | DRKO | 3/51 | Zweifel: Rang 482, eher Stufe 2 (selten im Alltagssatz) |
| comes | der Gefährte/die Gefährtin; der Beg | 448 | DKO | 2/28 | Zweifel: Rang 448, eher Stufe 2 |
| vērō | wirklich; aber | 280 | DRO | 3/59 | ok |
| fīnis | das Ende; die Grenze; das Ziel; Pl. | 236 | DRKO | 2/30 | ok |
| equus | das Pferd | 248 | DRKO | 1/7 | ok |
| terra | das Land; die Erde | 70 | DRKO | 1/15 | ok |
| accipere | annehmen, empfangen, erhalten; vern | 110 | DRKO | 1/21 | ok |
| animus | der Geist, die Gesinnung; der Sinn; | 40 | DRKO | 1/13 | ok |
| fēlīx | glücklich; erfolgreich | 309 | DRKO | 2/50 | Zweifel: Rang 309, eher Stufe 2; im Schulstoff kaum zentral |
| bene | gut | 235 | DO | 1/3 | ok |
| esse | er/sie/es ist; es gibt/findet statt | 2 | DRKO | 1/1 | ok |
| sentīre | fühlen, spüren; meinen | 302 | DRKO | 2/36 | ok |
| īgnis | das Feuer | 151 | DRKO | 1/16 | ok |

**Stufe 2 (wichtig)**

| Wort | Bedeutung | Rang | Listen | Bd/L | Urteil |
|---|---|---|---|---|---|
| contingere | berühren; gelingen | 494 | DRK | 2/48 | ok |
| voluntās | der Wille | 859 | DK | 1/16 | ok |
| cupīdō | die Gier, die Begierde, das Verlang | 906 | D | 3/51 | Zweifel: Rang vermutlich durch den Gott Cupido (Name) erhöht, Stufe 3 wäre plausibel; Wort im Schulstoff eher "Begierde" |
| claudere | schließen, einschließen, versperren | 392 | DRK | 1/5 | ok |
| corrumpere | verderben; bestechen | 870 | DK | 2/46 | ok |
| laedere | verletzen; beschädigen | 783 | DKO | 2/43 | ok |
| properāre | eilen, sich beeilen | 537 | DK | 1/1 | ok |
| sacerdōs | der Priester/die Priesterin | 939 | DKO | 3/57 | ok |
| posterus | der nachfolgende, der nächste | 877 | DK | 2/32 | ok |
| pulcher | schön | 569 | DK | 1/11 | Zweifel: zu niedrig; häufiges Adjektiv, Lehrkraft würde Stufe 1 erwarten |
| neglegere | vernachlässigen, gering schätzen, n | - | KO | 1/15 | ok |
| continēre | zusammenhalten; festhalten, im Zaum | 804 | DK | 3/57 | ok |
| ōlim | einst; (früher/später) einmal | 574 | DO | 3/62 | ok |
| superbus | hochmütig; stolz | 656 | DK | 1/23 | ok |
| cōnservāre | retten (vor); bewahren, beschützen  | - | K | 3/57 | ok |
| invidia | der Neid, die Missgunst; die Anfein | 707 | DK | 3/65 | ok |
| amīcitia | die Freundschaft | 690 | DRK | 3/63 | Zweifel: zu niedrig; Cicero-Kernwort, Lehrkraft würde Stufe 1 erwarten (Rang 690 nur LASLA-Zählung) |
| āra | der Altar | 374 | DO | 1/4 | ok |
| subitō | plötzlich | 848 | DKO | 1/2 | ok |
| aetās | das Lebensalter; das Zeitalter; die | 308 | DRK | 2/50 | ok |

**Stufe 3 (Rand)**

| Wort | Bedeutung | Rang | Listen | Bd/L | Urteil |
|---|---|---|---|---|---|
| opportūnus | günstig | - | - | 3/62 | ok, aber Grenzfall zu 2 (Cicero/Caesar) |
| īnferior | der untere; der geringere | - | - | 3/68 | Zweifel: Komparativ zu īnferus (Wortfamilie), Komparation ist Grammatikstoff; Stufe 3 zu niedrig |
| expellere | vertreiben, verjagen, verbannen | - | - | 2/34 | Kompositum von pellere: vertretbar mit Kompositaregel |
| praedicāre | rühmen, verkünden; predigen | - | - | 2/44 | ok |
| excēdere | herausgehen, hinausgehen | - | - | 3/55 | Kompositum von cēdere: gleiches Muster, vertretbar |
| nūper | neulich | - | - | 1/6 | ok |
| dēlīberāre | überlegen; abwägen | - | - | 3/62 | Zweifel: in Caesar/Cicero-Prosa häufig, Stufe 2 plausibler |
| expūgnāre | erobern | - | - | 3/59 | Zweifel: Caesar-Wortschatz, Stufe 2 plausibler (Kompositum, Lektürerelevanz) |
| suprēmus | der oberste; der letzte, der äußers | - | - | 2/39 | Zweifel: Superlativ zu superus, im Text häufig (suprēmus, summus), Stufe 3 zu niedrig |
| ambō | beide | - | - | 3/53 | leichter Zweifel: in Cicero/Ovid häufiger als die Listen zeigen, Stufe 2 plausibel; Dual-Rest, deklinationsatypisch |
| exstinguere | löschen, auslöschen; vernichten | - | - | 2/28 | ok |
| attingere | berühren; grenzen an; gelangen an/n | - | - | 3/56 | ok |
| supplicāre | demütig bitten; Dankopfer darbringe | - | - | 3/60 | ok |
| lūdus | das Spiel; die Schule; Pl. die (Zir | - | - | 1/5 | Zweifel: ludus (Spiel/Schule) ist Alltagswort in der Lektüre, Stufe 2 erwartbar (Sachwortschatz) |
| pudet | es beschämt (jemanden) | - | - | 2/47 | ok |
| redūcere | zurückführen | - | - | 2/41 | Zweifel: Kompositum von dūcere, wird in Lektüre oft gebraucht; Stufe 3 nur vertretbar, wenn Kompositaregel gilt |
| libellus | das Büchlein | - | - | 3/60 | ok |
| interdum | manchmal | - | - | 3/67 | ok |
| cōnscrībere | verfassen; anwerben, ausheben | - | - | 3/51 | ok |
| celeritās | die Schnelligkeit | - | - | 3/57 | ok |

Ergebnis: 17 von 60 mit Zweifel.

## 7. Offene Zweifel (Einschätzung)
1. **Rangzählung ist LASLA-lastig.** LASLA enthält viel Dichtung und Geschichtsschreibung; Alltags-/Schulprosa-Wörter (amīcitia, pulcher, dēlīberāre, expūgnāre) können zu niedrig, Dichter- und Eigennamen-Wörter (cupīdō, fātum) zu hoch liegen. Die Listen KWS/OCR korrigieren nur teilweise. Fachmensch sollte besonders Stufe 2 (565 Wörter, breite Mitte) auf "gehört eigentlich in 1 oder 3" durchsehen.
2. **Kompositaregel fehlt.** Verben wie reducere, expellere, excedere, conscribere, attingere stehen in Stufe 3, obwohl Grundverb und Präfix Kern sind. Eine Lehrkraft würde sie eher als "ableitbar" führen; das ist eine eigene Dimension (Ableitbarkeit), die die Daten nicht liefern. Entscheidung offen: Kompositum automatisch eine Stufe höher behandeln ODER Stufe 3 belassen und über Ableitungsregel prüfen.
3. **Wortfamilie/Formen** (27 gekennzeichnet): primō/prīmum, domum/domī, multō, supremus/superior/īnferior, serva u. a. stehen nur wegen Lemmazuordnung in Stufe 3 bzw. falscher Stufe. Ich habe nicht geraten; die Lehrkraft sollte entscheiden, ob solche Formen dem Hauptwort folgen.
4. **Alias-Zeilen:** namque und tunc tragen den Rang von nam/tum ("x or y" in DCC). Durch die Signalwort-Regel kommt namque trotzdem in Stufe 1; tunc bleibt Stufe 2. Zu prüfen.
5. **Signalwort-Regel (a)** hebt 21 Wörter an (15 von Stufe 2 auf 1, z. B. quamquam, quasi, tamquam, quīn, intrā, circum, super; 6 von 3 auf 2). Das ist eine didaktische Setzung, keine Datenfolge; netto wächst der Kern um 11 (15 mehr, 4 Dichterwörter weniger), wird aber von der Praxis ("Subjunktionen sind Pflicht") gedeckt. Gegenlesen durch eine Lehrkraft empfohlen.
6. **Musterwörter-Liste** habe ich aus Tabellentiteln von Hand gesammelt (56 Lemmata). Pronomen- und Zahlenmuster sind enthalten, Komparativ-/Superlativmuster (longior, longissimus) und duo stehen nicht als Lemma im Bestand.
7. **Sachwortschatz-Liste (52 markiert) ist meine Handliste**, nicht aus den Daten abgeleitet; sie ist unvollständig (z. B. Namen und Orte sind nicht lemmatisiert).
8. **Schwellen 300/500/1000** sind begründet, aber Setzungen. Eine Schwelle 400 statt 300 (bei Bestätigung durch eine Schulliste) würde Stufe 1 um 29 Wörter erhöhen (aus dem Skript prüfbar: Basisregel in `basis()`).
9. **Dichterliste (4 Wörter)** ist eine fachliche Einzelentscheidung. Für Rang 301-1000 ohne Schulliste (49 Lemmata, Liste unter 3c) habe ich nicht herabgestuft.
10. **Wendungen:** Ableitung aus dem Kernwort sagt nichts darüber, wie schwer die Wendung selbst ist; 10 Wendungen haben kein Kernwort (Stufe offen).
11. **Zweites Modell/Fachmensch:** (a) Stufe-1/2-Grenze der 50 Wörter mit Rang 301-500 und nur einer Schulliste, (b) Funktionswörter und Signalwortregel, (c) Kompositaregel. Rechtlich/Quellen: Listen sind Abgleich, nicht übernommen.

