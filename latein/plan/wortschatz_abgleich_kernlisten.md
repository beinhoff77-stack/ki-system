# Wortschatz-Abgleich: Adeamus! Ausgabe C (Band 1-3) gegen frei lesbare Kernwortlisten
Stand 11.12.2026. Helfer-Ergebnis, ungeprüft. Alle Zahlen stammen aus den Skripten in `/home/claude/skripte/kernwortschatz/` (`abgleich_dcc.py`, `abgleich2.py`, `abgleich3.py`, `ausgabe.py`). Unsere Daten: `/home/claude/latein/bestand/lemmata.json` (1272 Lemmata), nur gelesen.

## 1. Quellenübersicht
Kennzeichnung: [ABGERUFEN] = Seite per WebFetch gelesen, [SNIPPET] = nur Suchtreffer-Text, [NICHT GEFUNDEN].

| Kürzel | Quelle (URL) | Umfang gelesen | Entstehung | Rechtehinweis laut Seite | Bedeutungen |
|---|---|---|---|---|---|
| DCC-1000 | Dickinson College Commentaries, Latin Core Vocabulary<br>https://dcc.dickinson.edu/latin-core-list1<br>[ABGERUFEN] | 997 Zeilen (Rang 1-997; Rang 12 nicht auffindbar, Rang 280 doppelt: quisquam und vērō) | Häufigkeitsränge aus LASLA Dictionnaire fréquentiel (ca. 794.662 Wortformen, 13.077 Lemmata); Diederich 1939 als Lemma-Leitfaden; Definitionen nach Lodge 1922 und OLD (https://dcc.dickinson.edu/node/3573) | CC BY-SA 3.0 laut https://dcc.dickinson.edu/node/3573; Bitte um Mitteilung der Nutzung | Englisch ja, Deutsch nein |
| RLP-500 | Die häufigsten 500 lateinischen Wörter (Bildungsserver Rheinland-Pfalz, Kim Barkowski 2018)<br>https://bildung.rlp.de/fileadmin/user_upload/gymnasium.bildung.rlp.de/Downloads/Latein/Latein_haeufigste_500_2018-11-19.pdf<br>[ABGERUFEN] (PDF per WebFetch gelesen, nichts gespeichert) | 500 von 500 Stichwörtern (nur Lemma, keine Bedeutungen übernommen) | Häufigkeit nach Delatte et al. 1981 (LASLA) laut Fußnote, also gleiche Häufigkeitsbasis wie DCC | "© 2018 Kim Barkowski" laut Seite; keine Lizenz erkennbar | Deutsch ja (nicht übernommen), Englisch nein |
| KWS-900 | Kieler Wortschatz (900er-Liste), Jesper/Kunz/Horstmann<br>https://fachportal.lernnetz.de/files/Inhalte%20der%20Unterrichtsf%C3%A4cher/Latein/Grundlagendokumente/KWS%20900.pdf<br>[ABGERUFEN] (PDF per WebFetch) | 900 von 900 Einträgen (nur Lemma), alphabetisch | Auswahlgrundlage im Dokument nicht angegeben [NICHT GEFUNDEN] | "© Jesper / Kunz / Horstmann" laut Dokument; keine Lizenz erkennbar | Deutsch ja (nicht übernommen) |
| OCR-AS | OCR AS Level Latin H043/01 Defined Vocabulary List (2015), gehostet bei Cambridge Classics<br>https://www.classics.cam.ac.uk/files/media/as_latin-defined-vocabulary-list.pdf<br>[ABGERUFEN] (PDF per WebFetch), Stichwörter erfasst, englische Bedeutungen nicht übernommen | 813 verschiedene Stichwörter erfasst (Dokument nennt laut Cambridge-Seite 799 Wörter; Zählweise bei Phrasen/Homographen abweichend) | Prüfungs-Pflichtwortschatz des englischen Examens (kuratiert, keine Frequenzliste) | "© OCR 2015" laut Dokument | Englisch ja (nicht übernommen) |

**Nicht oder nur teilweise nutzbar:**
- Grundwortschatz Latein Baden-Württemberg (Landesbildungsserver, latein-bw.de): [SNIPPET] – WebFetch für schule-bw.de gesperrt (SITE_BLOCKED); Kapitel liegen als HTML/Word/PDF-Download vor – thematisch geordnet, Kapitel von 12 bis 53 Wörtern (z. B. 6.1 Bewegung 53 Wörter), mit deutschen Bedeutungen; eine Seite des Portals trägt laut Suchtreffer "CC BY 4.0" (Schaubilder-Seite, nicht sicher für die Wortlisten) Gesamtumfang [NICHT GEFUNDEN].
- CALLIDUS, HU Berlin: [SNIPPET], Seite hinter Bot-Prüfung – Basiswortschatz 1248 Wörter für 83 % Textabdeckung aus 7154 Lemmata (Suchtreffer); Liste nicht gelesen
- Diederich 1939, 300 häufigste Wörter: nur per Download/Scan (https://users.drew.edu/jmuccigr/latin/diederich: zwei PDF-Scans) – nicht heruntergeladen
- Perseus Atlas Lemma List Latin: [ABGERUFEN] nur Seite 1 von 13.759 (20 Zeilen mit Vorkommenszahlen, enthält Satzzeichen); keine Lizenz auf der Seite; Korpus nicht benannt; keine Bedeutungen; Blättern nicht nutzbar -> nicht ausgewertet
- Wiktionary Frequency lists / Latein: [NICHT GEFUNDEN] – keine Latein-Lemma-Häufigkeitsliste gefunden
- Freund/Schröttel/Thier, 1000 häufigste Wörter (Query-Corpus), Heidelberg Forum Classicum: [SNIPPET] – Liste nicht gefunden
- Bamberger Wortschatz / adeo (C.C.Buchner): [SNIPPET] Nur belegt: ein Schülerzitat im Forum-Classicum-Artikel (journals.ub.uni-heidelberg.de/index.php/fc/article/view/37914/31580) nennt für das Wörterbuch "Grundwortschatz Adeo", dass die 500 häufigsten Wörter blau markiert seien. Umfang und Aufbau darüber hinaus [NICHT GEFUNDEN]; keine Liste übernommen.

**Ehrliche Einschränkungen zum Lesen:**
- WebFetch liefert keinen Rohtext, sondern die Wiedergabe durch ein kleines Modell. Die DCC-Tabelle (ca. 553.000 Zeichen) habe ich in 6 Abschnitten gelesen und von Hand in `dcc_roh.tsv` übertragen; Tippfehler sind möglich. Die Randzeilen zwischen den Abschnitten habe ich nachgeholt (cōnsilium 217, fundō 523, multitūdō 733, terra 70, vīcīnus 940). Rang 12 habe ich nicht gefunden (auch gezielte Suche ohne Treffer).
- Für RLP-500, KWS-900 und OCR-AS verweigerte das Lesewerkzeug die vollständige Wiedergabe mit Bedeutungen (Urheberrechtsvermerk). Ich habe daher nur die Stichwörter (Lemma bzw. Rang+Lemma) übernommen und keine Bedeutungen. Das ist ein Abgleich von Wortlisten (Fakten), keine Übernahme der Listen in die App.
- **Unabhängigkeit:** DCC und RLP-500 beruhen beide auf LASLA-Häufigkeiten (RLP nennt Delatte 1981). Streng gerechnet sind das also zwei Quellen mit gleicher Häufigkeitsbasis. KWS-900 (Basis unbekannt) und OCR-AS (Prüfungsliste) sind eigenständige Zusammenstellungen. Die RLP-Liste endet bei Rang 500; ein Fehlen dort sagt für Wörter jenseits von etwa Rang 500 nichts.

## 2. Abdeckung (Tabelle 3b)
Eine Kernliste-Zeile gilt als "bekannt", wenn ein Adeamus-Lemma mit gleichem Stichwort (ohne Längenzeichen, u/v, i/j gleich; Verben über Infinitiv und 1. Sg.) bis einschließlich dieses Bandes eingeführt wurde (kumuliert, `erste_einfuehrung`). Nenner = tatsächlich gelesene Zeilen.

| Teilmenge | Zeilen | Ende Band 1 | Ende Band 2 | Ende Band 3 |
|---|---|---|---|---|
| DCC Rang ≤ 100 | 99 | 73 (73.7 %) | 96 (97.0 %) | 97 (98.0 %) |
| DCC Rang ≤ 200 | 199 | 141 (70.9 %) | 187 (94.0 %) | 196 (98.5 %) |
| DCC Rang ≤ 300 | 300 | 183 (61.0 %) | 269 (89.7 %) | 291 (97.0 %) |
| DCC Rang ≤ 500 | 500 | 243 (48.6 %) | 412 (82.4 %) | 472 (94.4 %) |
| DCC Rang ≤ 1000 | 997 | 369 (37.0 %) | 676 (67.8 %) | 829 (83.1 %) |
| RLP-500 Rang ≤ 100 | 100 | 78 (78.0 %) | 97 (97.0 %) | 99 (99.0 %) |
| RLP-500 Rang ≤ 300 | 300 | 176 (58.7 %) | 266 (88.7 %) | 293 (97.7 %) |
| RLP-500 Rang ≤ 500 | 500 | 253 (50.6 %) | 413 (82.6 %) | 475 (95.0 %) |
| KWS-900 gesamt Rang ≤ 1 | 900 | 387 (43.0 %) | 704 (78.2 %) | 823 (91.4 %) |
| OCR-AS gesamt Rang ≤ 1 | 813 | 341 (41.9 %) | 587 (72.2 %) | 693 (85.2 %) |

(DCC "Rang ≤ 100" hat 99 Zeilen, weil Rang 12 fehlt; "Rang ≤ 1000" = alle 997 gelesenen Zeilen.)
Nicht in Adeamus (alle drei Bände): DCC 168 von 997 Zeilen; RLP-500 25 von 500; KWS-900 77 von 900; OCR-AS 120 von 813.

## 3. Kernwörter, die in Adeamus fehlen (Tabelle 3a)
Vollständige Liste mit allen Feldern in der JSON-Datei (`fehlende_kernwoerter`, 168 DCC-Zeilen, sortiert nach Listenzahl, dann Rang). Einstufung: klar = in ≥ 3 der 4 Listen, empfohlen = in 2 Listen, Randfall = nur in DCC. Wegen des Grundsatzes »im Zweifel mehr Wörter« sind klar + empfohlen die Kandidaten.
Verteilung: klar 23, empfohlen 50, Randfall 95. Zusätzlich 110 Wörter, die nicht in DCC stehen, aber in RLP/KWS/OCR und bei uns fehlen (davon 3 in 2 Listen).

| Listen | DCC-Rang | Wort | Wortart | Englisch (DCC) | RLP | KWS | OCR | Hinweis bei uns |
|---|---|---|---|---|---|---|---|---|
| 4 | 91 | prīmus -a -um | Adjective | first | 57 | x | x | bei uns nur prīmum/prīmō (Adv.) und Wendungen prīmā nocte/lūce; kein Lernwort prīmus |
| 4 | 234 | silva -ae f. | Noun | forest, grove | 319 | x | x | nichts Verwandtes gefunden |
| 4 | 268 | pereō -īre -iī -itum | Verb | perish, be lost | 311 | x | x | nichts Verwandtes gefunden |
| 4 | 274 | simul | Adverb | at the same time | 220 | x | x | nichts Verwandtes gefunden |
| 4 | 276 | mūnus mūneris n. | Noun | gift, offering; duty, obligation; (pl.)  | 339 | x | x | nichts Verwandtes gefunden |
| 4 | 307 | ve | Conjunction | or (postpositive enclitic) | 405 | x | x | nichts Verwandtes gefunden |
| 4 | 526 | prior prius | Adjective | earlier, preceding | 480 | x | x | nichts Verwandtes gefunden |
| 4 | 699 | interficiō -ficere -fēcī -fectum | Verb | kill | 449 | x | x | nichts Verwandtes gefunden |
| 3 | 183 | pectus -oris n. | Noun | chest, breast | 282 | x |  | nicht im Bestand |
| 3 | 221 | duo duae duo | Adjective | two | 181 | x |  | bei uns nur Wendung duōbus annīs post (B3 L53); kein Lernwort duo |
| 3 | 480 | rumpō rumpere rūpī ruptum | Verb | break, rupture |  | x | x | nichts Verwandtes gefunden |
| 3 | 509 | noceō nocēre nocuī | Verb | harm | 470 |  | x | nichts Verwandtes gefunden |
| 3 | 628 | dīvidō -ere dīvīsī dīvīsum | Verb | divide, separate |  | x | x | W-B2-L31-22: dīves; Gen. dīvitis (lernwort); W-B3-L56-25: dīvīnus, -a, -um (lernwort) |
| 3 | 632 | vehō vehere vēxī vectum | Verb | carry; vehor vehī vectus sum: travel, ri |  | x | x | W-B3-L51-12: vehemēns;
Gen. vehementis (lernwort) |
| 3 | 666 | cohors cohortis f. | Noun | cohort, band, troop |  | x | x | nichts Verwandtes gefunden |
| 3 | 788 | reliquus -a -um | Adjective | remaining, rest |  | x | x | bei uns relinquere, aber nicht reliquus |
| 3 | 791 | sīcut | Adverb | just as |  | x | x | nichts Verwandtes gefunden |
| 3 | 823 | rēctus -a -um | Adjective | straight, direct |  | x | x | bei uns nur als Stammform/PPP von regere (rēctum), kein Lernwort rēctus |
| 3 | 836 | secundus -a -um | Adjective | following; favorable; (as numeral) secon |  | x | x | nichts Verwandtes gefunden |
| 3 | 878 | praetor -ōris m. | Noun | praetor, one of the chief Roman magistra |  | x | x | W-B1-L21-04: praetereā (lernwort); W-B1-L21-13: praeterīre, praetereō, praeteriī (m. Akk.) |
| 3 | 879 | rūs rūris n. | Noun | country |  | x | x | nichts Verwandtes gefunden |
| 3 | 890 | comparō -āre | Verb | get ready, provide; compare |  | x | x | nichts Verwandtes gefunden |
| 3 | 936 | frūmentum -ī n. | Noun | grain |  | x | x | nichts Verwandtes gefunden |
| 2 | 99 | superus -a -um | Adjective | situated above, upper |  |  | x | bei uns stattdessen summus, suprēmus, superior, superī |
| 2 | 204 | parum | Adverb | too little | 148 |  |  | bei uns parvus, aber nicht parum |
| 2 | 312 | coepī coepisse coeptus | Verb | begin |  |  | x | bei uns als Stammform coepī unter incipere (B1 L22), kein eigenes Lemma |
| 2 | 335 | iugum -ī n. | Noun | yoke; ridge, chain of hills | 450 |  |  | nichts Verwandtes gefunden |
| 2 | 336 | quā | Pronoun | where, how | 446 |  |  | nichts Verwandtes gefunden |
| 2 | 356 | mollis -e | Adjective | soft, yielding, gentle |  | x |  | nichts Verwandtes gefunden |
| 2 | 389 | canō canere cecinī cantum | Verb | sing |  |  | x | W-B2-L39-04: cantāre, cantō (lernwort); W-B2-L44-18: canis, canis m/f (lernwort) |
| 2 | 396 | illīc | Adverb | at that place, there; illinc: from that  |  |  | x | nichts Verwandtes gefunden |
| 2 | 420 | aura -ae f. | Noun | breeze |  | x |  | W-B1-L17-19: aureus, -a, -um (lernwort); W-B2-L34-24: aurum, -ī n (lernwort); W-B2-L45-08: |
| 2 | 424 | aequor aequoris n. | Noun | level surface, sea, plain |  | x |  | W-B3-L57-08: aequus, -a, -um (lernwort); W-B3-L57-09: aequō animō (wendung) |
| 2 | 425 | misceō miscēre miscuī mixtum | Verb | mix |  | x |  | nichts Verwandtes gefunden |
| 2 | 467 | amnis -is m. | Noun | river, torrent | 473 |  |  | nichts Verwandtes gefunden |
| 2 | 483 | aspiciō -ere -spēxī -spectum | Verb | look to or at, behold |  | x |  | nichts Verwandtes gefunden |
| 2 | 507 | singulī -ae -a | Adjective | one each | 329 |  |  | W-B3-L68-05: singulāris, -e (lernwort) |
| 2 | 528 | dubius -a -um | Adjective | doubtful; (as subst.) a doubt; sine dubi |  |  | x | W-B2-L34-12: dubitāre, dubitō (lernwort); W-B2-L34-13: dubitāre dē fidē (wendung); W-B3-L6 |
| 2 | 531 | quemadmodum | Adverb | in what manner, how |  | x |  | nichts Verwandtes gefunden |
| 2 | 545 | nūdus -a -um | Adjective | naked, bare |  | x |  | nichts Verwandtes gefunden |
| 2 | 550 | pateō patēre patuī | Verb | lie open, extend; be evident or obvious |  | x |  | W-B1-L13-24: pater, patris m (lernwort) |
| 2 | 588 | suprā | Preposition | above, beyond (adv. and prep. +acc.) |  | x |  | W-B2-L39-24: suprēmus, -a, -um (lernwort) |
| 2 | 592 | ingrātus -a -um | Adjective | unpleasant, disagreeable | 456 |  |  | nichts Verwandtes gefunden |
| 2 | 612 | caedō caedere cecīdī caesum | Verb | strike, kill, cut down |  | x |  | W-B2-L46-20: caēdes, caedis f; Gen. Pl. caedium (lernwort) |
| 2 | 662 | rīpa -ae f. | Noun | bank of a river |  |  | x | nichts Verwandtes gefunden |
| 2 | 665 | vetō -āre vetuī vetītum | Verb | forbid |  |  | x | W-B2-L31-21: vetus; Gen. veteris (lernwort) |
| 2 | 679 | ideō | Adverb | for this reason | 475 |  |  | W-B2-L41-17: īdem, eadem, idem (lernwort); W-B2-L41-18: īdem ... ac ... (wendung) |
| 2 | 693 | interim | Adverb | meanwhile | 463 |  |  | W-B1-L18-23: intereā (lernwort); W-B1-L23-09: inter (m. Akk.) (lernwort); W-B1-L23-10: int |
| 2 | 695 | lateō latēre latuī | Verb | lie hidden, be hidden |  | x |  | W-B3-L56-23: latus, lateris n (lernwort); W-B3-L67-26: In latere meō haeret. (wendung) |
| 2 | 706 | fōns fontis m. | Noun | spring, fountain |  | x |  | nichts Verwandtes gefunden |
| 2 | 712 | dīvitiae -ārum f. pl. | Noun | riches, wealth |  |  | x | W-B2-L31-22: dīves; Gen. dīvitis (lernwort) |
| 2 | 731 | cōnstō -stāre -stitī | Verb | agree; constat, it is established that ( |  | x |  | W-B1-L09-04: cōnsul, -is m (lernwort); W-B1-L15-03: cōnspicere, cōnspiciō (lernwort); W-B1 |
| 2 | 752 | rārus -a -um | Adjective | wide apart, loose, thin; rare, seldom |  | x |  | nichts Verwandtes gefunden |
| 2 | 779 | cinis cineris m./f. | Noun | ashes, embers |  | x |  | bei uns nur als Lektüre-Wortangabe (B1 L25, cinis, -eris), nicht lemmatisiert |
| 2 | 781 | recēns -ntis | Adjective | fresh, new |  |  | x | W-B2-L35-26: recipere, recipiō, recēpī, receptum (lernwort) |
| 2 | 787 | antequam | Conjunction | before |  |  | x | nichts Verwandtes gefunden |
| 2 | 789 | semel | Adverb | once |  |  | x | nichts Verwandtes gefunden |
| 2 | 792 | peccō -āre | Verb | commit a wrong, injure |  | x |  | nichts Verwandtes gefunden |
| 2 | 803 | hiems hiemis f. | Noun | winter |  |  | x | nichts Verwandtes gefunden |
| 2 | 816 | validus -a -um | Adjective | strong |  |  | x | nichts Verwandtes gefunden |

**Von Hand geprüft: Rang 1-150.** Unter den ersten 150 DCC-Zeilen fehlen scheinbar nur prīmus (91), superus (99). Beide sind echte Lücken (siehe Hinweis in der JSON; prīmus steht nur als Adverb prīmum/prīmō und in Wendungen). Alle übrigen 147 Treffer habe ich einzeln durchgesehen. Zuordnungen mit Besonderheiten: sum→esse, possum→posse, eō→īre, volō→velle, nec/neque und ac/atque je ein Lemma bei uns, sui→sē, multus→multī (Plural-Eintrag), deus (DCC-Zeile "deus; dea") trifft deus und dea, hic/hīc und cum/ut/nē/quō/ubī sind bei uns als Homonym-Paare getrennt geführt. Rang 12 ist in der gelesenen Tabelle nicht vorhanden, daher nicht prüfbar.

Weitere scheinbare Fehltreffer, die durch Handprüfung zu echten Treffern wurden (Ableitung/Plural/Nebenform bei uns): parēns→parentēs, īnferus→īnferī, aedēs→aedis, castrum→castra, multus→multī, cūnctus→cūnctī, cēterus→cēterī, plērus→plērīque, inquam (Sammeleintrag inquam/inquīs/inquit).

## 4. Adeamus-Wörter ohne Kernlisten-Treffer (Tabelle 3c)
Gemeint: Lemma steht in keiner der vier Listen (großzügig gezählt: jeder Schlüsseltreffer in RLP/KWS/OCR zählt).

| | Band 1 | Band 2 | Band 3 | gesamt |
|---|---|---|---|---|
| Lemmata neu eingeführt | 452 | 457 | 363 | 1272 |
| nicht in DCC-1000 | 88 | 153 | 213 | 454 |
| in keiner der 4 Listen | 45 | 81 | 160 | 286 |

40 Beispiele (gleichmäßig aus der Liste gezogen, 14/13/13 je Band): serva (B1 L1, die Dienerin, die Sklavin); cessāre (B1 L2, zögern (zu tun), sich Zei); vendere (B1 L4, verkaufen); theātrum (B1 L5, das Theater); fūr (B1 L5, der Dieb / die Diebin); explicāre (B1 L6, erklären); sollicitāre (B1 L7, beunruhigen, erregen); rārō (B1 L8, selten); tunica (B1 L9, die Tunika); vīcus (B1 L9, die Gasse; das Dorf); mīrus (B1 L12, erstaunlich, sonderbar, w); scelerātus (B1 L13, verbrecherisch, frevelhaf); umerus (B1 L18, die Schulter); dēmittere (B1 L19, hinabschicken, sinken las); īgnōscere (B2 L27, verzeihen); praeclārus (B2 L31, vortrefflich, ausgezeichn); avāritia (B2 L34, die Habgier; der Geiz); complēre (B2 L34, ausfüllen, anfüllen (mit)); precēs (B2 L36, die Bitten); remanēre (B2 L39, zurückbleiben); praemittere (B2 L40, vorausschicken); prōspicere (B2 L42, (m. Dat.) sorgen für; (m.); flāgitium (B2 L43, die Schandtat, die Gemein); īnfēstus (B2 L45, feindselig; kampfbereit); appetere (B2 L46, begehren, anstreben, stre); ultrō (B2 L47, freiwillig; darüber hinau); obicere (B2 L48, entgegenwerfen, vorwerfen); inaudītus (B3 L51, unerhört, beispiellos); multō (B3 L52, viel, um vieles); vāstāre (B3 L53, verwüsten); lupus (B3 L54, der Wolf); inānis (B3 L56, sinnlos, wertlos; leer); conciliāre (B3 L58, (für sich) gewinnen); cervīx (B3 L59, der Nacken, der Hals); crēber (B3 L61, zahlreich, häufig); globus (B3 L62, die Kugel; die Erdkugel); ēvertere (B3 L63, umstürzen, zerstören); commodum (B3 L64, der Vorteil, die Annehmli); saevīre (B3 L66, wüten, toben); haerēre (B3 L67, hängen (an), stecken blei)

## 5. Reihenfolge: sehr häufige Wörter, die Adeamus erst spät bringt (Tabelle 3d)
Rang ≤ 200 und erst in Band 3 eingeführt (9 Wörter): aliquis (DCC 77, B3 L57); sequor (DCC 108, B3 L62); quīdam (DCC 126, B3 L60); quisquis (DCC 129, B3 L66); fīō (DCC 146, B3 L64); genus (DCC 170, B3 L62); ūllus (DCC 178, B3 L54); patior (DCC 185, B3 L63); quisque (DCC 197, B3 L65).
Bis Rang 200 sind es in Band 2 eingeführt: 46 Wörter (Rest Band 1 oder fehlend).
Rang 201-300 erst in Band 3: nātus (211); levis (220); premō (240); dūrus (249); morior (253); ratiō (256); quālis (263); nāscor (266); audeō (270); quisquam (280); vērō (280); quīcumque (284); certus (285).

## 6. Englische Bedeutungen (Aufgabe 4)
- Die DCC-Liste liefert für **828 von 1272** Lemmata eine englische Bedeutung (davon 60 mit unsicherer Zuordnung: Homonym, Plural-/Nebenform, abweichende Wortart oder mehrere Lemmata je DCC-Zeile). Eingetragen als `englisch_vorschlag` + `quelle` in der JSON, Status »VORSCHLAG, ungeprüft«.
- Lizenz: CC BY-SA 3.0 laut DCC (node/3573). Für die App hieße das Namensnennung und Weitergabe unter gleicher Lizenz; das ist eine Rechtsfrage, die ich nicht bewerte.
- Für weitere 114 Lemmata gibt es keinen DCC-Treffer, aber einen OCR-AS-Eintrag (englisch dort vorhanden, aber © OCR 2015, nicht übernommen). Rest ohne englische Quelle in dieser Arbeit: 444 Lemmata.
- **Mögliche Quellen für den Rest (nur genannt, nicht massenhaft abgerufen):** Wiktionary (en.wiktionary.org), Lewis & Short und Elementary Lewis über Perseus bzw. Logeion (https://logeion.uchicago.edu). Rechtehinweise dieser Seiten habe ich nicht abgerufen; vor einer Nutzung auf den Zielseiten prüfen.

## 7. Kurzfazit
**Fakten**
- Ende Band 3 kennt ein Kind von den DCC-Rängen ≤ 300 97.0 %, ≤ 500 94.4 %, gesamt (997 Zeilen) 83.1 %. Bei RLP-500: 95.0 %.
- 168 DCC-Zeilen fehlen in Adeamus; 23 davon stehen in ≥ 3 Listen, 50 in 2 Listen.
- Die größten Lücken bei häufigen Wörtern: prīmus (Rang 91), duo (221), silva (234), simul (274), pereō (268), mūnus (276), prior (526), interficiō (699). Von den Rängen ≤ 150 fehlen nur prīmus und superus.
- 286 von 1272 Adeamus-Lemmata stehen in keiner der vier Listen.
- Neun Wörter mit Rang ≤ 200 führt Adeamus erst in Band 3 ein (u. a. aliquis, sequor, quīdam, patior, fīō).
**Einschätzung (meine, nicht belegt)**
- Als Kern für Klasse 6-8 reicht der Adeamus-Wortschatz gut: die Abdeckung der 500 häufigsten Wörter liegt am Ende von Band 3 bei etwa 94-95 %.
- Für Lektüre in Klasse 9/10 ist er als alleinige Basis zu schmal: im Bereich Rang 501-997 fehlen laut Abgleich 140 von 497 Zeilen (28.2 %). Dort liegen viele Prosa-Wörter (cohors, praetor, frūmentum, reliquus, comparō, sīcut, rūs, interficiō), die in Caesar/Cicero-Texten vorkommen. Ein Zusatzmodul mit den Wörtern aus ≥ 2 Listen (siehe JSON) wäre eine vertretbare Ergänzung.
- Vermutung: DCC enthält viele Dichter-Wörter, (nicht belegt; die Wörter wirken poetisch, z. B. aequor, aethēr, amnis, tellus, vātēs, arvum); diese Wörter würde ich bei einem Prosa-Lernweg nachrangig behandeln, auch wenn sie in DCC hoch stehen. Das ist ein fachliches Urteil und nicht aus den Listen ablesbar.
- Die Abdeckungsprozente sind Mindestwerte der Passung, kein Maß für Textverständnis; sie sagen nichts darüber, wie sicher ein Wort tatsächlich sitzt.

## 8. Was nicht ging / offen
- BW-Grundwortschatz (WebFetch gesperrt), CALLIDUS (Bot-Prüfung), Diederich-300 (nur Scans), Perseus-Lemmaliste (nur Seite 1), Wiktionary (keine Latein-Frequenzliste), Bamberger Wortschatz (nur Schülerzitat im Snippet) wurden nicht ausgewertet.
- Rang 12 der DCC-Tabelle fehlt in meiner Übertragung; ein Doppelrang 280 (quisquam/vērō) kann ein Lesefehler oder ein Fehler der Quelle sein.
- Der Abgleich ist stichwortbasiert. Bedeutungsunterschiede bei Homonymen und Wortart-Abweichungen (17 DCC-Zeilen mit abweichender Wortart, 35 mehrdeutige Treffer) sind nur markiert, nicht jeweils im Buch geprüft. Die Lemma-Zuordnung in `lemmata.json` ist selbst eine Helferarbeit (laut ihrem Bericht nicht gegen das gedruckte Buch geprüft).
