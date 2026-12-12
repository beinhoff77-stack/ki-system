# Analyse Verwechslungsgefahr (Latein-App)

Stand: 12.12.2026, Fassung 1, ungeprüft. Maschinenlesbar: `/home/claude/latein/plan/analyse_verwechslung.json`. Skripte: `/home/claude/skripte/analyse_verwechslung/`.

**Lesehinweis.** In jedem Abschnitt gilt: **Fakten** = per Skript aus `lemmata.json`, `woerter.json`, `lernziele.json` und den Band-3-Formentabellen berechnet. **Einschätzung** = mein Fachurteil (handgeschriebene Tipps, Gefahrenbeschreibungen, Prioritäten, Kasus-Hinweise) und steht in eigenen Kästen bzw. Spalten.

Wichtige Grenzen: (1) Die Wichtigkeitsstufen (S1 Kern, S2 wichtig, S3 Rand) stammen aus `wichtigkeit_woerter_v2.json`, einem *Vorschlag Fassung 2, ungeprüft*. (2) Längenzeichen werden beim Vergleich ignoriert, sofern nicht anders vermerkt (so sieht es ein Kind beim Hören/Tippen ohne Makron). (3) „ab Lektion“ = Lektion, in der das zweite Wort bzw. die zweite Lesart erstmals verfügbar ist (Wortschatz laut `erste_einfuehrung`, Kasus/Tempus laut `lernziele.json`). (4) Formen in C sind nur regelmäßig gebildete Formen; Sonderfälle (deus, domus, bos, dare-Komposita, iter, os, senex, sol) sind ausgenommen.

## 1. Zahlen

| Liste | Anzahl | Bemerkung |
|---|---|---|
| A Wortpaare (VW) | 290 | Einschätzung Priorität: hoch 41, mittel 206, niedrig 43; 79 Kandidaten nach Durchsicht gestrichen |
| A Bedeutungsgruppen (VG) | 36 | Typ 4, ähnliche deutsche Bedeutung |
| A Komposita-Familien (VF) | 27 | Typ 5, gleiche Stammform + verschiedene Präfixe |
| B Endungen (ME) | 228 | ohne Längenzeichen zusammengefasst; 20 mit mindestens 3 Lesarten |
| B Pronomen-Ganzformen (MP) | 47 | davon 25 nur regelhafte Neutrum-/Dat.-Abl.-Pl.-Gleichheit |
| C formgleiche Wortformen (FG) | 322 Formgruppen | 114 verschiedene Wortpaare/-gruppen; 217 Formgruppen auch mit Längenzeichen identisch |
| D Kasus-Fallen (KF) | 79 | 24 Präpositionen, Rest Verben/Adjektive |

Typen der Wortpaare (ein Paar kann mehrere Typen haben): T2_abstand1 204; T2_abstand2 47; T3_stammform_perfekt 39; T3_stammform_ppp 30; T1_laengenzeichen 11; T3_identisch_praesens 2; T3_identisch_perfekt 2; T3_identisch_ppp 2.

## 2. Teil A: Verwechselbare Wörter

### 2.1 Die 30 wichtigsten Wortpaare

Fakten: Wörter, Typ, Lektion des zweiten Wortes, Stufen. Einschätzung: Score (Skript-Heuristik: Typ + Stufe + Nähe der Einführung) und Tipp (handgeschrieben, soweit `tipp_quelle` = hand).

| ID | Wörter | Typ | ab L | Stufen | Score | Tipp (Einschätzung) |
|---|---|---|---|---|---|---|
| VW-001 | occīdere (niederschlagen, töten) / occidere (untergehen; umkommen, sterbe) | laengenzeichen, identisch_praesens, identisch_perfekt | 32 | 2/2 | 19.0 | Mit Längenzeichen: occīdere (von caedere, Perf. occīdī) = töten, erschlagen; óccidere (von cadere, Perf. óccidī) = untergehen, umkommen – im Text zeigt ein Akkusativobjekt „töten“. |
| VW-002 | mittere (schicken; loslassen, laufen ) / āmittere (verlieren) | abstand1, stammform_perfekt, stammform_ppp | 9 | 1/1 | 18 | Die Vorsilbe ā- heißt „weg“: āmittere = wegschicken, also verlieren (Perfekt āmīsī, PPP āmissum); mittere = schicken (mīsī, missum). |
| VW-003 | dīcere (sagen, sprechen, reden) / dūcere (führen, ziehen) | abstand1, stammform_perfekt, stammform_ppp | 15 | 1/1 | 17 | dīcere = sagen (Merkwort „Diktat“), dūcere = führen (Merkwort „Aquädukt“); Perfekt dīxī/dūxī, PPP dictum/ductum unterscheiden sich nur im Vokal. |
| VW-011 | docēre (lehren, beibringen, unterric) / dīcere (sagen, sprechen, reden) | abstand1, stammform_ppp | 4 | 1/1 | 16 | docēre (e-Konj., Perfekt docuī, PPP doctum) = lehren; dīcere (kons. Konj., dīxī, dictum) = sagen – auf Konjugation und Perfekt achten. |
| VW-012 | abesse (fort sein, weg sein; fehlen) / adesse (da sein; helfen) | abstand1, stammform_perfekt | 5 | 1/1 | 16 | ab- = weg, ad- = hin/dabei: abesse = fern sein, fehlen (Perf. āfuī); adesse = da sein, helfen (Perf. affuī). |
| VW-005 | hīc (hier) / hic (dieser (hier), diese (hier),) | laengenzeichen | 28 | 1/1 | 16 | hīc (langes ī, Adverb) = „hier“; hic (kurz, Pronomen) = „dieser“ und steht bei einem Substantiv oder ersetzt es. |
| VW-004 | ubī (wo?) / ubī (sobald) | laengenzeichen | 29 | 1/1 | 16 | ubī? als Frage = „wo?“; ubī als Einleitung eines Nebensatzes (meist mit Perfekt) = „sobald“. |
| VW-007 | cum ((zusammen) mit) / cum ((damals,) als/(dann,) wenn; ) | laengenzeichen | 37 | 1/1 | 16 | cum + Ablativ (Substantiv) = „mit“; cum + Nebensatz mit finitem Verb = „als/wenn/da/obwohl“. |
| VW-008 | ut (wie) / ut (dass; sodass; damit, um ... ) | laengenzeichen | 38 | 1/1 | 16 | ut + Indikativ = „wie“; ut + Konjunktiv = „dass/damit/sodass“ – den Modus des Verbs im Nebensatz prüfen. |
| VW-006 | post (nach; hinter) / post (später) | laengenzeichen | 53 | 1/1 | 16 | post + Akkusativ = „nach/hinter“; post allein (ohne Substantiv) = „später“. |
| VW-013 | prōdere (verraten, preisgeben; überli) / prōdīre (vortreten, auftreten) | abstand1, stammform_perfekt, identisch_ppp | 55 | 2/2 | 16.0 | prōditum kann zu prōdere (verraten) oder prōdīre (hervortreten) gehören – Infinitiv lernen, im Text nach dem Sinn. |
| VW-010 | causa (der Grund, die Ursache) / causā (um ... willen, wegen) | laengenzeichen | 61 | 1/1 | 16 | causa (Nom./Akk.) = „der Grund“; causā (Abl., steht nach einem Genitiv) = „wegen/um … willen“ – steht ein Genitiv davor, heißt es „wegen“. |
| VW-009 | quō (wohin?; dorthin (rel. Satzan) / quō (damit umso) | laengenzeichen | 67 | 1/1 | 16 | quō? / quō als Relativanschluss = „wohin/dorthin“; quō + Komparativ im Nebensatz = „damit umso“. |
| VW-014 | venīre (kommen) / ēvenīre (geschehen, sich ereignen) | abstand1, stammform_perfekt, stammform_ppp | 37 | 1/2 | 15.5 | ē- = heraus: ēvenīre = sich ereignen/geschehen (nur 3. Person üblich); venīre = kommen. |
| VW-018 | regere (lenken, leiten; beherrschen) / tegere (bedecken, schützen; verberge) | abstand1, stammform_perfekt, stammform_ppp | 44 | 2/1 | 15.5 | regere = lenken, beherrschen (Perf. rēxī, PPP rēctum); tegere = bedecken, schützen (tēxī, tēctum) – r/t am Anfang und rēx/tēctum merken. |
| VW-019 | solvere (lösen, auflösen) / volvere (wälzen, rollen) | abstand1, stammform_perfekt, stammform_ppp | 52 | 1/2 | 15.5 | solvere = lösen (Perf. solvī, PPP solūtum), volvere = wälzen (volvī, volūtum); nur s-/v- am Anfang trennt sie. |
| VW-016 | mittere (schicken; loslassen, laufen ) / omittere (aufgeben, unterlassen) | abstand1, stammform_perfekt, stammform_ppp | 55 | 1/2 | 15.5 | o(b)- bedeutet „weg/entgegen“: omittere = fallen lassen, aufgeben; mittere = schicken. |
| VW-017 | āmittere (verlieren) / omittere (aufgeben, unterlassen) | abstand1, stammform_perfekt, stammform_ppp | 55 | 1/2 | 15.5 | āmittere = verlieren (weg-schicken), omittere = aufgeben/auslassen – a- und o- sind die einzigen Unterscheider, Bedeutung mit „verlieren“ vs. „aufgeben“ koppeln. |
| VW-015 | dīcere (sagen, sprechen, reden) / ēdīcere (bekannt machen, erlassen) | abstand1, stammform_perfekt, stammform_ppp | 63 | 1/2 | 15.5 | ēdīcere = heraus-sagen = bekannt machen/erlassen (Edikt); dīcere = sagen. |
| VW-020 | docēre (lehren, beibringen, unterric) / dūcere (führen, ziehen) | abstand1, stammform_ppp | 15 | 1/1 | 15 | docēre = lehren (lange e-Konjugation); dūcere = führen (kons. Konjugation, Infinitiv -ere kurz). |
| VW-021 | vidēre (sehen) / vīvere (leben) | abstand1, stammform_perfekt | 16 | 1/1 | 15 | vidēre = sehen (vīdī, vīsum), vīvere = leben (vīxī) – d/v. |
| VW-023 | abīre (weggehen) / adīre (herangehen (an), aufsuchen; ) | abstand1, stammform_perfekt, stammform_ppp | 21 | 2/2 | 15.0 | ab- = weg, ad- = heran: abīre = weggehen, adīre = herangehen/aufsuchen (beide Perfekt -iī). |
| VW-022 | rapere (rauben) / capere (nehmen, fangen, ergreifen; e) | abstand1, stammform_ppp | 22 | 1/1 | 15 | capere = nehmen, fangen (cēpī, captum); rapere = rauben (rapuī, raptum): „Kaper-fahrt“ nimmt, „Raub“ raubt. |
| VW-024 | legere (lesen) / tegere (bedecken, schützen; verberge) | abstand1, stammform_ppp | 44 | 1/1 | 15 | legere = lesen (lēgī, lēctum); tegere = bedecken (tēxī, tēctum): l-/t- sowie das Perfekt trennen sie. |
| VW-026 | rīdēre (lachen (über); auslachen) / vidēre (sehen) | abstand1, stammform_ppp | 5 | 2/1 | 14.5 | rīdēre = lachen (rīsī, rīsum) ≠ vidēre = sehen (vīdī, vīsum); r/v am Anfang, Bild „Ridikül = lachhaft“. |
| VW-027 | regere (lenken, leiten; beherrschen) / legere (lesen) | abstand1, stammform_ppp | 31 | 2/1 | 14.5 | legere = lesen, regere = lenken – Wortanfang l/r und das Perfekt lēgī/rēxī merken. |
| VW-025 | liber (das Buch) / līber (frei (von)) | laengenzeichen | 48 | 2/1 | 14.5 | liber (Subst., kurzes i) = das Buch; līber (Adj., langes ī) = frei; ein Adjektiv richtet sich nach einem Bezugswort, das Substantiv steht allein oder mit Attribut. |
| VW-028 | referre (zurückbringen; berichten) / dēferre ((weg)bringen; abführen; meld) | abstand1, stammform_ppp | 51 | 1/2 | 14.5 | dē- = hinab/weg, re- = zurück: dēferre = (weg)bringen, melden; referre = zurückbringen, berichten (Perf. rettulī). |
| VW-039 | nōs (Nom. wir; Akk. uns) / vōs (Nom. ihr; Akk. euch) | abstand1 | 10 | 1/1 | 14 | nōs = wir/uns; vōs = ihr/euch – n-/v-; Pendant zu mē/tē, nōbīs/vōbīs. |
| VW-038 | vir (der Mann) / via (der Weg, die Straße) | abstand1 | 13 | 1/1 | 14 | Auf die abweichende Stelle: „a“ ↔ „r“ achten: via = „der Weg, die Straße“, vir = „der Mann“; beide Bedeutungen an den unterscheidenden Buchstaben koppeln (Karte mit Beispielsatz). |

### 2.2 Bedeutungsgruppen (Typ 4)

| ID | Gruppe | Mitglieder | ab L (2. Wort) | Gefahr / Unterscheidung (Einschätzung) |
|---|---|---|---|---|
| VG-29 | jeder / irgendein / kein / alle | nihil, nūllus, omnis, nēmō, alius, alter, tōtus, cunctī, ūniversus, uterque, ambō, ūllus, aliquis, aliquid, quīdam, quisque, quisquam | 19 | quisque, quisquam, aliquis, quīdam, ūllus, nūllus, omnis, cūnctī, tōtus: Mengen- und Indefinitwörter. quisque = jeder (einzelne), quisquam/ūllus = irgendeiner (nur in verneinten Sätzen), aliquis = irgendjemand (bejaht), quīdam = ein gewisser, omnis = jeder/alle, cūnctī = alle zusammen, tōtus = ganz. |
| VG-33 | Zeitwörter (Zeit / Tag / Nacht / jetzt) | nunc, iam, tum, semper, tempus, diū, quondam, hōra, saeculum, annus, lūx, nox, mox, diēs, numquam, aetās, tunc, ōlim | 2 | tempus, hōra, diēs, annus, aetās, saeculum und nunc/iam/tum/tunc/mox: viele Zeitangaben. Zeit-Substantive nach Dauer ordnen (hōra < diēs < annus < saeculum), Zeitadverbien nach Bezug: nunc = jetzt, iam = schon, tum/tunc = damals/dann, mox = bald, quondam = einst. |
| VG-25 | wenn / als / sobald / nachdem / während | sī, dum, postquam, priusquam, nisī, ubī, quandō, cum, ut, etsī, tamquam, quamvīs | 24 | sī, cum, ubī, postquam, dum, ut: temporale und konditionale Wörter, im Deutschen „wenn/als/sobald/nachdem“. sī = wenn/falls (Bedingung), cum = als/wenn/da (Zeit/Grund; Modus beachten), ubī = sobald, postquam = nachdem (Perfekt!), dum = während/solange/bis, nisī = wenn nicht. |
| VG-34 | Körper / Geist / Seele | corpus, oculus, animus, caput, mēns, manus, vultus, cor, ōs, spīritus, pēs, ingenium, anima | 9 | animus, mēns, anima, cor, spīritus: „Geist/Seele/Herz/Atem“. animus = Geist/Mut (Sitz des Denkens und Fühlens), mēns = Verstand, anima = Atem/Seele, spīritus = Hauch/Leben, cor = Herz; ōs (Mund/Gesicht) ≠ os (Knochen). |
| VG-22 | Herr / Sklave / Freund / Feind / Anführer | amīca, amīcus, domina, dominus, serva, servus, rēx, socius, hostis, comes, dux, inimīcus, prīnceps | 1 | hostis/inimīcus (Feind), amīcus/socius/comes (Freund/Gefährte), dux/rēx/prīnceps (Anführer). hostis = Staatsfeind, inimīcus = persönlicher Feind (Gegenteil von amīcus), socius = Verbündeter, comes = Begleiter, dux = Anführer, rēx = König. |
| VG-26 | und / oder / auch | et, etiam, quoque, -que, vel, neque/nec, atque/ac, aut, sīve/seu | 1 | et, -que, atque/ac, neque/nec, aut, vel, sīve: Aufzählungs- und Wahlwörter. et = und, -que = und (angehängt!), atque/ac = und auch, neque = und nicht, aut = entweder–oder (ausschließend), vel = oder (frei wählbar), etiam/quoque = auch. |
| VG-23 | denn / weil / also / deshalb | nam, enim, itaque, ergō, quia, igitur, quod, quoniam, proinde, namque, quārē, eō, quippe | 3 | nam, enim, namque (denn) und quia, quod, quoniam (weil) sowie itaque, ergō, igitur (also). Stellung und Funktion: enim steht nie am Satzanfang (nachgestellt), nam steht vorn; quia/quod/quoniam leiten Nebensätze ein (weil) – quod kann auch „dass“ heißen; itaque/igitur/ergō folgern („deshalb“). |
| VG-15 | kämpfen / Krieg / Schlacht | arma, bellum, aciēs, exercitus, hostis, mīles, castra, pūgna, agmen, praeda, proelium, certāmen | 16 | bellum, proelium, pūgna, certāmen: Krieg – Schlacht – Kampf – Wettstreit. bellum = der ganze Krieg, proelium/pūgna = die einzelne Schlacht/der Kampf, certāmen = Wettkampf/Streit, aciēs = Schlachtreihe, agmen = marschierendes Heer, exercitus = das Heer insgesamt. |
| VG-21 | Mensch / Mann / Frau / Kind | puella, fīlius, līberī, adulēscēns, senex, puer, vir, mulier, homō, iuvenis, mortālis, fīlia, cīvis, fēmina | 5 | homō, vir, mulier, fēmina, iuvenis, adulēscēns: „Mensch/Mann/Frau/junger Mann“. homō = Mensch (allgemein), vir = Mann (erwachsen, auch „Held“), mulier/fēmina = Frau, iuvenis/adulēscēns = junger Mann, līberī = Kinder (Pl.). |
| VG-16 | Volk / Menge / Staat | turba, populus, plēbs, cōpia, exercitus, manus, gēns, cīvitās, multitūdō, nātiō, vulgus, genus | 8 | populus, plēbs, vulgus, gēns, nātiō, cīvitās, multitūdō: alle „Volk/Menge“. populus = das Staatsvolk, plēbs = einfaches Volk, vulgus/turba = Menge/Masse, gēns/nātiō = Stamm/Volk nach Abstammung, cīvitās = Bürgerschaft/Staat. |
| VG-19 | Macht / Herrschaft / Recht | honor, potentia, vīs, glōria, rēgnum, auctōritās, lēx, imperium, ops, laus, dīgnitās, iūs, potestās | 15 | imperium, potestās, potentia, auctōritās, rēgnum, iūs, lēx: „Macht/Herrschaft/Recht/Gesetz“. imperium = Befehlsgewalt, potestās = Amts-/Handlungsmacht, potentia = Macht/Einfluss, auctōritās = Ansehen, rēgnum = Königsherrschaft, iūs = Recht (Ordnung), lēx = geschriebenes Gesetz, vīs = Kraft/Gewalt. |
| VG-27 | hier / dort / hierhin / dorthin / woher | hīc, ibi, ubī, hūc, quō, unde, illūc, undique, eō, inde, hinc | 1 | hīc/hūc, ibi, eō, inde, hinc, unde: Ortsadverbien mit Frage nach wo/wohin/woher. Drei Fragen trennen: wo? (hīc, ibi, ubī), wohin? (hūc, eō, illūc, quō), woher? (hinc, inde, unde); Länge: hīc (hier) ≠ hūc (hierher) ≠ hic (dieser). |
| VG-06 | nehmen / fassen / ergreifen | comprehendere, sūmere, rapere, suscipere, tollere, accipere, capere, ēripere, occupāre, recipere, excipere | 11 | capere, sūmere, accipere, recipere, suscipere: im Deutschen alle „nehmen“. Vorsilbe beachten: accipere = erhalten/annehmen, recipere = zurücknehmen/aufnehmen, suscipere = auf sich nehmen, sūmere = (zu sich) nehmen, capere = fangen/ergreifen, rapere = rauben, tollere = aufheben. |
| VG-36 | groß / viel / hoch / lang / breit | māgnus, multī, altus, ingēns, plērīque, tantus, tot, longus, amplus, lātus, quot | 11 | māgnus, multus, altus, longus, lātus, amplus, ingēns: Größen- und Mengenwörter. māgnus = groß (Ausdehnung/Bedeutung), multus = viel (Menge), altus = hoch/tief, longus = lang, lātus = breit, tantus/tot = so groß/so viele (Pl.!), quot = wie viele. |
| VG-24 | aber / jedoch / zwar | sed, autem, tamen, quidem, at, equidem, vērō, vērum | 3 | sed, autem, at, tamen, vērum, vērō: alle „aber/jedoch“. sed = aber/sondern (Satzanfang), autem = aber/jedoch (nachgestellt, 2. Stelle), at = aber (emotional), tamen = dennoch, vērum = aber/sondern, quidem = zwar (nachgestellt). |
| VG-30 | wollen / wünschen / streben | cupere, petere, studēre, mālle, nōlle, velle, appetere, optāre, cōnārī, audēre | 7 | velle, nōlle, mālle, cupere, optāre, studēre: „wollen/wünschen/streben“. velle/nōlle/mālle = unregelmäßige Reihe (wollen / nicht wollen / lieber wollen), cupere = begehren, optāre = wünschen, studēre (m. Dat.) = sich bemühen, audēre = wagen, cōnārī = versuchen. |
| VG-07 | tragen / bringen / führen | agere, dūcere, gerere, portāre, trahere, afferre, ferre, referre | 15 | ferre, portāre, dūcere, agere, gerere: „tragen/bringen/führen/treiben/führen“. Richtung und Objekt: portāre = Last tragen, ferre = tragen/ertragen (unregelmäßig), dūcere = Personen führen, agere = treiben/handeln, gerere = tragen/führen/ausführen, trahere = ziehen/schleppen. |
| VG-28 | dieser / jener / derselbe / selbst | is, hic, ille, ipse, īdem, iste | 28 | hic, ille, iste, is, īdem, ipse: Demonstrativpronomina – im Deutschen „dieser/jener/der/derselbe/selbst“. hic = dieser hier (nah), ille = jener dort (fern), iste = dieser da (beim Angesprochenen, oft abwertend), is = er/dieser/derjenige, īdem = derselbe (is + -dem), ipse = selbst (nachgestellt, betonend). |
| VG-08 | gehen / kommen / laufen | properāre, venīre, currere, accēdere, cēdere, abīre, adīre, īre, redīre, pervenīre, trānsīre, exīre, ambulāre, advenīre, festīnāre, proficīscī | 2 | īre, venīre, cēdere, ambulāre …: viele Bewegungsverben mit „gehen/kommen“. Richtungspräfix lesen: ab- weg, ad- hin, ex- heraus, re- zurück, trāns- hinüber, per- hindurch; venīre = kommen, īre = gehen, cēdere = weichen. |
| VG-09 | bleiben / stehen / sitzen / liegen | sedēre, exspectāre, habitāre, stāre, iacēre, cōnsistere, remanēre, manēre, restāre, cubāre, morārī | 6 | manēre, stāre, sedēre, iacēre, exspectāre, restāre: ruhige Zustandsverben. Bild dazu: stāre = stehen, sedēre = sitzen, iacēre = liegen (nicht iacere = werfen!), manēre = bleiben, exspectāre = warten auf (Akk.), restāre = übrig bleiben. |
| VG-17 | Stadt / Haus / Burg | templum, vīcus, urbs, vīlla, tēctum, patria, mūrus, domus, moenia, aedificium, oppidum, arx, aedis | 9 | urbs, oppidum, vīcus, domus, tēctum, aedificium, vīlla: „Stadt/Haus“. urbs = (Groß-)Stadt, oppidum = Stadt mit Befestigung, vīcus = Dorf/Gasse, domus = Haus als Heimat (u-Dekl.!), tēctum = Dach/Haus, aedificium = Gebäude, arx = Burg. |
| VG-01 | sagen / sprechen / erzählen | nārrāre, respondēre, dīcere, explicāre, inquam/inquīs/inquit/inquiunt, praedicāre, āiō, disputāre, loquī | 3 | Alle übersetzt man mit „sagen/sprechen“; Kinder greifen zum zuerst gelernten dīcere. Je Wort die Besonderheit merken: dīcere = allgemein sagen, loquī = (Deponens!) sprechen, nārrāre = erzählen, respondēre = antworten, āiō/inquam = Einschub „sagt ich/er“ bei wörtlicher Rede. |
| VG-03 | melden / zeigen / anzeigen | docēre, monēre, indicāre, nūntiāre, ostendere, referre | 3 | nūntiāre, indicāre, ostendere, referre: „melden/zeigen/berichten“. nūntiāre = eine Nachricht überbringen, indicāre = anzeigen/verraten, ostendere = zeigen/darlegen, referre = zurückbringen → berichten. |
| VG-04 | fragen / bitten / fordern | quaesō/quaesumus, rogāre, pōscere, petere, quaerere, ōrāre, interrogāre, precārī, pōstulāre, requīrere, exigere | 3 | Deutsch „bitten/fragen/fordern“ deckt viele Wörter; Kinder vertauschen rogāre (fragen/bitten), petere (erbitten), pōscere (fordern), quaerere (suchen/fragen). Nach dem Objekt entscheiden: rogāre = jemanden fragen/bitten (Akk. der Person), petere = etwas erbitten (a/ab + Abl. der Person), pōscere/pōstulāre = dringend fordern, quaerere = suchen, ē/ex + Abl. erfragen. |
| VG-05 | suchen / finden / erfahren | cōgnōscere, invenīre, quaerere, comperīre, nōscere, reperīre, experīrī | 12 | quaerere (suchen) steht neben invenīre, reperīre (finden) und cōgnōscere/comperīre (erfahren). Suchen → finden → erkennen als Kette lernen: quaerere – invenīre/reperīre – cōgnōscere; comperīre = in Erfahrung bringen. |
| VG-18 | Weg / Reise / Lauf | via, iter, spatium, cursus | 15 | via, iter, cursus: „Weg/Reise/Lauf“. via = gebaute Straße, iter = Reise/Marsch (Gen. itineris!), cursus = Lauf/Fahrt. |
| VG-31 | geben / übergeben / zurückgeben | dare, trādere, praebēre, mandāre, dōnāre, praestāre, reddere, prōdere, ēdere, dēdere | 16 | dare, dōnāre, trādere, dēdere, reddere, praebēre, mandāre: „geben/übergeben“. dare = geben, dōnāre = schenken, trādere = übergeben/überliefern, dēdere = ausliefern, reddere = zurückgeben, praebēre = darbieten, mandāre = anvertrauen – Vorsilbe -dere zeigt die Richtung. |
| VG-10 | glauben / meinen / denken | crēdere, putāre, spērāre, cēnsēre, aestimāre, sentīre, cōgitāre, iūdicāre, exīstimāre, arbitrārī, opīnārī, rērī, vidērī | 17 | putāre, crēdere, cēnsēre, exīstimāre, arbitrārī, opīnārī, rērī: alle „glauben/meinen“. crēdere (m. Dat.) = jemandem glauben/vertrauen, putāre/exīstimāre/arbitrārī = meinen/halten für, cēnsēre = einschätzen/beschließen, sentīre = fühlen/meinen, spērāre = hoffen; viele davon sind Deponentien (-or). |
| VG-32 | helfen / schützen / bewahren | servāre, custōdīre, dēfendere, prohibēre, adiuvāre, cavēre, iuvāre, tegere, tuērī | 18 | iuvāre, adiuvāre, servāre, tegere, cavēre: „helfen/schützen/bewahren“. iuvāre/adiuvāre = helfen, servāre = retten/bewahren (≠ servīre = dienen!), tegere = bedecken/schützen, cavēre = sich hüten. |
| VG-12 | sehen / schauen / blicken | spectāre, vidēre, cōnspicere, animadvertere, respicere, cernere, prōspicere, prōvidēre, dēspicere, perspicere, intuērī, vidērī, tuērī, circumspicere | 5 | vidēre, spectāre, cōnspicere, cernere, respicere: alles „sehen/schauen“. spectāre = hinschauen/betrachten (aktiv), vidēre = wahrnehmen/sehen, cōnspicere = erblicken (plötzlich), respicere = zurückblicken, cernere = unterscheiden/erkennen; vidērī = scheinen. |
| VG-11 | wissen / kennen / erkennen / verstehen | īgnōrāre, intellegere, cōgnōscere, scīre, nescīre, comperīre, nōscere, sapere | 7 | scīre, cōgnōscere, nōscere, intellegere: „wissen/kennen/erkennen“. scīre = wissen, cōgnōscere = kennenlernen (Perfekt cōgnōvī = ich kenne!), intellegere = durchschauen/verstehen, īgnōrāre = nicht kennen, nescīre = nicht wissen. |
| VG-14 | töten / vernichten / besiegen | convincere, vincere, perdere, superāre, necāre, opprimere, pellere, exstinguere, dēlēre, occīdere, occidere | 7 | necāre, occīdere (töten), dēlēre, perdere (vernichten), vincere, superāre (besiegen). necāre/occīdere = Lebewesen töten, dēlēre/perdere = Sachen/Städte zerstören (perdere auch verlieren), vincere = im Kampf siegen, superāre = überwinden/übertreffen. |
| VG-13 | Furcht / Angst | timēre, timor, terrēre, perterrēre, metuere, terror, metus, verērī | 9 | timēre, metuere, verērī (fürchten) und timor, metus, terror (Furcht): fast gleichbedeutend. Verb und Substantiv paaren: timēre–timor, metuere–metus, terrēre (erschrecken, jemanden) – terror; verērī = scheuen/verehren (Deponens). |
| VG-35 | gut / schlecht / schön / schlimm | bonus, malus, pulcher, honestus, turpis, improbus, probus | 11 | bonus/malus und ihre Verwandten (probus, improbus, honestus, turpis): Wertungsadjektive. bonus ↔ malus, probus ↔ improbus (anständig/unanständig), honestus ↔ turpis (ehrenhaft/schändlich); malus (Adj.) ≠ mālus (Mastbaum) ≠ mālle. |
| VG-02 | rufen / nennen | clāmāre, vocāre, arcessere, appellāre, nōmināre, convocāre | 2 | vocāre, clāmāre, appellāre, nōmināre: alle „rufen/nennen“. clāmāre = laut schreien (Geräusch), vocāre = herbeirufen/nennen, appellāre = ansprechen, nōmināre = einen Namen geben (m. dopp. Akk.), arcessere = herbeiholen lassen. |
| VG-20 | Götter / heilig | dea, deus, nūmen, superī, sacer, sānctus, dīvīnus, religiō | 4 | deus, dea, nūmen, superī, dīvīnus, sacer, sānctus: „Gott/göttlich/heilig“. deus/dea = die Gottheit, nūmen = göttlicher Wille/Macht, superī = Götter der Oberwelt, sacer = der Gottheit geweiht, sānctus = unverletzlich/heilig, religiō = Gottesfurcht. |

### 2.3 Komposita-Familien (Typ 5)

| ID | Familie | Mitglieder | ab L (2. Wort) |
|---|---|---|---|
| VF-01 | ferre | afferre, auferre, cōnferre, ferre, īnferre, perferre, referre, dēferre, efferre, differre, praeferre, offerre | 49 |
| VF-02 | mittere | mittere, āmittere, dēmittere, permittere, prōmittere, dīmittere, praemittere, committere, omittere | 9 |
| VF-03 | cedere (gehen/weichen) | dēcēdere, accēdere, cēdere, praeterīre, discēdere, concēdere, prōcēdere, incēdere, excēdere | 13 |
| VF-04 | ducere (führen) | dūcere, abdūcere, redūcere, addūcere, indūcere, dēdūcere, prōdūcere | 36 |
| VF-05 | capere / -cipere (nehmen) | incipere, suscipere, accipere, capere, recipere, excipere, praecipere | 18 |
| VF-06 | venire (kommen) | venīre, convenīre, invenīre, pervenīre, ēvenīre, advenīre | 10 |
| VF-07 | ponere (setzen) | dēpōnere, compōnere, impōnere, pōnere, prōpōnere, dispōnere | 13 |
| VF-08 | specere (sehen) | cōnspicere, respicere, prōspicere, dēspicere, perspicere, circumspicere | 37 |
| VF-09 | tenere (halten) | retinēre, sustinēre, tenēre, continēre, obtinēre, pertinēre | 14 |
| VF-10 | facere / -ficere (machen) | facere, afficere, cōnficere, perficere, dēficere, efficere | 8 |
| VF-11 | iacere / -icere (werfen) | adicere, conicere, subicere, obicere, ēicere | 40 |
| VF-12 | stare (stehen) | stāre, īnstāre, praestāre, restāre | 17 |
| VF-13 | pellere (treiben) | pellere, expellere, impellere, repellere | 34 |
| VF-14 | vertere (wenden) | vertere, convertere, āvertere, ēvertere | 37 |
| VF-15 | currere (laufen) | occurrere, currere, succurrere | 9 |
| VF-16 | statuere (stellen) | īnstituere, restituere, cōnstituere, statuere | 21 |
| VF-17 | petere (erstreben) | petere, repetere, appetere, impetrāre | 39 |
| VF-18 | pugnare (kämpfen) | pūgnāre, oppūgnāre, expūgnāre | 44 |
| VF-19 | scribere (schreiben) | scrībere, cōnscrībere, īnscrībere | 51 |
| VF-20 | sequi (folgen) | cōnsequī, sequī, īnsequī | 62 |
| VF-21 | iungere (verbinden) | coniungere, adiungere, iungere | 53 |
| VF-22 | terrere (erschrecken) | terrēre, perterrēre, dēterrēre | 30 |
| VF-23 | cidere / caedere | occīdere, occidere, cadere, accidere | 32 |
| VF-24 | citare (antreiben) | excitāre, incitāre, recitāre | 53 |
| VF-25 | perire / -perire (öffnen/erfahren) | aperīre, comperīre, reperīre | 36 |
| VF-26 | -dere (dare-Komposita, Perfekt -didī) | dare, abdere, perdere, condere, trādere, reddere, prōdere, addere, ēdere, dēdere | 9 |
| VF-27 | esse (sein) | esse, abesse, adesse, posse, prōdesse, praeesse, interesse, dēesse, superesse | 5 |

### 2.4 Gestrichene Kandidaten

79 automatisch gefundene Kandidaten habe ich nach Durchsicht gestrichen (Gründe mit Häufigkeit, vollständige Liste im JSON unter `A_woerter.gestrichen`):

- 45x: Randwort (Stufe 3) im Paar und nur lose Ähnlichkeit: für gezielte Unte
- 34x: Sachlich unwahrscheinlich: nur eine zufällige Ähnlichkeit einzelner St

## 3. Teil B: Mehrdeutige Endungen

Fakten: Lesarten je Endung (Funktionsbezeichnung ohne Rücksicht auf Deklinations-/Konjugationsklasse gezählt), Zeitstrahl nach `lernziele.json`, betroffene Wörter = Lemmata, die diese Endung in irgendeiner regelmäßigen Form tragen und bis zu dieser Lektion bekannt sind (Gesamtzahl). Rangfolge = Lesarten × betroffene Wörter, Endungen ohne Längenzeichen. Verbalendungen (-et, -ent, -ētur …) kommen je Person mehrfach vor und erscheinen deshalb als Familie weit oben: Einschätzung dazu in Abschnitt 8.

| Rang | ID | Endung | Lesarten | Wörter | Produkt | Zeitstrahl (Lektion: neue Lesarten) |
|---|---|---|---|---|---|---|
| 1 | ME-001 | -ī | 7 | 873 | 6111 | L1: Nom. Pl.; L2: Imp. Akt. Sg.; L6: Dat. Sg.; L7: Gen. Sg.; L8: Abl. Sg.; L13: Perf. Akt. 1. Sg.; L27: Inf. Präs. Pass. |
| 2 | ME-002 | -e/ē | 6 | 661 | 3966 | L2: Imp. Akt. Sg., Vok. Sg.; L8: Abl. Sg., Akk. Sg., Nom. Sg.; L51: Adverb zum Adjektiv (altus – altē) |
| 3 | ME-003 | -is/īs | 5 | 780 | 3900 | L3: Präs. Akt. 2. Sg.; L5: Nom. Sg.; L6: Dat. Pl.; L7: Gen. Sg.; L8: Abl. Pl. |
| 4 | ME-004 | -ēs | 6 | 637 | 3822 | L3: Präs. Akt. 2. Sg.; L5: Akk. Pl., Nom. Pl.; L23: Fut. I Akt. 2. Sg.; L26: Nom. Sg.; L45: Konj. Präs. Akt. 2. Sg. |
| 5 | ME-005 | -a/ā | 6 | 474 | 2844 | L1: Nom. Pl., Nom. Sg.; L2: Imp. Akt. Sg., Vok. Sg.; L3: Akk. Pl.; L8: Abl. Sg. |
| 6 | ME-006 | -ō | 4 | 557 | 2228 | L3: Präs. Akt. 1. Sg.; L5: Nom. Sg.; L6: Dat. Sg.; L8: Abl. Sg. |
| 7 | ME-007 | -eris/ēris | 5 | 420 | 2100 | L24: Fut. II Akt. 2. Sg.; L27: Fut. I Pass. 2. Sg., Präs. Pass. 2. Sg.; L45: Konj. Perf. Akt. 2. Sg., Konj. Präs. Pass. 2. Sg. |
| 8 | ME-008 | -ās | 4 | 497 | 1988 | L3: Akk. Pl., Präs. Akt. 2. Sg.; L5: Nom. Sg.; L45: Konj. Präs. Akt. 2. Sg. |
| 9 | ME-009 | -um | 3 | 480 | 1440 | L1: Nom. Sg.; L3: Akk. Sg.; L7: Gen. Pl. |
| 10 | ME-010 | -am | 3 | 370 | 1110 | L3: Akk. Sg.; L23: Fut. I Akt. 1. Sg.; L45: Konj. Präs. Akt. 1. Sg. |
| 11 | ME-011 | -ēminī | 3 | 363 | 1089 | L27: Fut. I Pass. 2. Pl., Präs. Pass. 2. Pl.; L45: Konj. Präs. Pass. 2. Pl. |
| 12 | ME-012 | -ēmur | 3 | 363 | 1089 | L27: Fut. I Pass. 1. Pl., Präs. Pass. 1. Pl.; L45: Konj. Präs. Pass. 1. Pl. |
| 13 | ME-013 | -entur | 3 | 363 | 1089 | L27: Fut. I Pass. 3. Pl., Präs. Pass. 3. Pl.; L45: Konj. Präs. Pass. 3. Pl. |
| 14 | ME-014 | -ētur | 3 | 363 | 1089 | L27: Fut. I Pass. 3. Sg., Präs. Pass. 3. Sg.; L45: Konj. Präs. Pass. 3. Sg. |
| 15 | ME-015 | -ēmus | 3 | 327 | 981 | L3: Präs. Akt. 1. Pl.; L23: Fut. I Akt. 1. Pl.; L45: Konj. Präs. Akt. 1. Pl. |
| 16 | ME-016 | -ent | 3 | 327 | 981 | L1: Präs. Akt. 3. Pl.; L23: Fut. I Akt. 3. Pl.; L45: Konj. Präs. Akt. 3. Pl. |
| 17 | ME-017 | -et | 3 | 327 | 981 | L1: Präs. Akt. 3. Sg.; L23: Fut. I Akt. 3. Sg.; L45: Konj. Präs. Akt. 3. Sg. |
| 18 | ME-018 | -ētis | 3 | 327 | 981 | L3: Präs. Akt. 2. Pl.; L23: Fut. I Akt. 2. Pl.; L45: Konj. Präs. Akt. 2. Pl. |
| 19 | ME-019 | -us/ūs | 4 | 215 | 860 | L1: Nom. Sg.; L26: Akk. Pl., Gen. Sg., Nom. Pl. |
| 20 | ME-020 | -em | 2 | 423 | 846 | L5: Akk. Sg.; L45: Konj. Präs. Akt. 1. Sg. |
| 21 | ME-021 | -erimus | 2 | 384 | 768 | L24: Fut. II Akt. 1. Pl.; L45: Konj. Perf. Akt. 1. Pl. |
| 22 | ME-022 | -erint | 2 | 384 | 768 | L24: Fut. II Akt. 3. Pl.; L45: Konj. Perf. Akt. 3. Pl. |
| 23 | ME-023 | -erit | 2 | 384 | 768 | L24: Fut. II Akt. 3. Sg.; L45: Konj. Perf. Akt. 3. Sg. |
| 24 | ME-024 | -eritis | 2 | 384 | 768 | L24: Fut. II Akt. 2. Pl.; L45: Konj. Perf. Akt. 2. Pl. |
| 25 | ME-025 | -imus/īmus | 2 | 384 | 768 | L3: Präs. Akt. 1. Pl.; L13: Perf. Akt. 1. Pl. |

Beispiel Zeitstrahl-Satz (aus den Daten): ab Lektion 6 hat -ī drei Lesarten (Nom. Pl., Imp. Sg. der i-Konjugation, Dat. Sg. der konsonantischen Deklination), ab Lektion 7 vier (Gen. Sg.), ab 8 fünf (Abl. Sg.).

### 3.2 Pronomen-Ganzformen mit mehreren Lesarten

47 Ganzformen. Nicht-regelhafte (also wirklich irritierende) Beispiele: ea (is, ea, id, ab L10: Akk. Pl. n, Nom. Pl. n, Nom. Sg. f); quae (quī, quae, quod, ab L12: Akk. Pl. n, Nom. Pl. fn, Nom. Sg. f); nūlla (nūllus, -a, -um, ab L19: Akk. Pl. n, Nom. Pl. n, Nom. Sg. f); haec (hic, haec, hoc, ab L28: Akk. Pl. n, Nom. Pl. n, Nom. Sg. f); illa (ille, illa, illud, ab L28: Akk. Pl. n, Nom. Pl. n, Nom. Sg. f); ipsa (ipse, ipsa, ipsum, ab L40: Akk. Pl. n, Nom. Pl. n, Nom. Sg. f); eadem (īdem, eadem, idem, ab L41: Akk. Pl. n, Nom. Pl. n, Nom. Sg. f); ista (iste, ista, istud, ab L46: Akk. Pl. n, Nom. Pl. n, Nom. Sg. f); aliqua (aliquī (adj.), ab L57: Akk. Pl. n, Nom. Pl. n, Nom. Sg. f); quaedam (quīdam, quaedam, quoddam, ab L60: Akk. Pl. n, Nom. Pl. fn, Nom. Sg. f); eī (is, ea, id, ab L10: Dat. Sg. fmn, Nom. Pl. m); quī (quī, quae, quod, ab L12: Nom. Pl. m, Nom. Sg. m); nūllum (nūllus, -a, -um, ab L19: Akk. Sg. mn, Nom. Sg. n); nūllī (nūllus, -a, -um, ab L19: Dat. Sg. fmn, Nom. Pl. m); trēs (trēs, trēs, tria, ab L19: Akk. (Zahlwort) fm, Nom. (Zahlwort) fm); illī (ille, illa, illud, ab L28: Dat. Sg. fmn, Nom. Pl. m); ipsum (ipse, ipsa, ipsum, ab L40: Akk. Sg. mn, Nom. Sg. n); ipsī (ipse, ipsa, ipsum, ab L40: Dat. Sg. fmn, Nom. Pl. m); eīdem (īdem, eadem, idem, ab L41: Dat. Sg. fmn, Nom. Pl. m); istī (iste, ista, istud, ab L46: Dat. Sg. fmn, Nom. Pl. m); aliquī (aliquī (adj.), ab L57: Nom. Pl. m, Nom. Sg. m); quīdam (quīdam, quaedam, quoddam, ab L60: Nom. Pl. m, Nom. Sg. m).

## 4. Teil C: Formgleiche Wortformen verschiedener Wörter

Fakten: Formen aus regelmäßiger Bildung; Vergleich ohne Längenzeichen („streng“ = auch mit Längenzeichen identisch). Pro Wortpaar steht eine Beispielform (die übrigen Formen der Paarung siehe JSON, Feld `n_formen_im_lemmapaar`). Sortierung nach Score (Stufen, strenge Gleichheit, Wortart-Wechsel, frühe Lektion).

| ID | Form | streng | ab L | Lesarten je Wort | weitere Formen |
|---|---|---|---|---|---|
| FG-001 | quō | ja | 21 | quī (S1): Abl. Sg. (m.), Abl. Sg. (n.) <br> quis, quid (S1): Abl. Sg. (n.) <br> quō (S1): unveränderlich (adverb) <br> quō (S1): unveränderlich (subjunktion) | 0 |
| FG-002 | eō | ja | 21 | eō (S1): unveränderlich (adverb) <br> īre (S1): Präs. Akt. 1. Sg. <br> is (S1): Abl. Sg. (m.), Abl. Sg. (n.) | 0 |
| FG-003 | servō | ja | 7 | servāre (S1): Präs. Akt. 1. Sg. <br> servus (S1): Dat. Sg., Abl. Sg. | 0 |
| FG-004 | quod | ja | 37 | quī (S1): Nom. Sg. (n.), Akk. Sg. (n.) <br> quod (S1): unveränderlich (subjunktion) | 0 |
| FG-005 | tantum | ja | 41 | tantum (S1): unveränderlich (adverb) <br> tantus (S1): Akk. Sg. (m.), Nom. Sg. (n.), Akk. Sg. (n.) | 0 |
| FG-006 | quam | ja | 13 | quam (S1): unveränderlich (partikel) <br> quī (S1): Akk. Sg. (f.) | 0 |
| FG-007 | laudēs | ja | 45 | laudāre (S1): Konj. Präs. Akt. 2. Sg. <br> laus (S1): Nom. Pl., Akk. Pl. | 1 |
| FG-008 | vīs | ja | 17 | velle (S1): Präs. Akt. 2. Sg. <br> vīs (S1): Nom. Sg. | 0 |
| FG-009 | līberī | ja | 48 | līber (S1): Gen. Sg. (m.), Nom. Pl. (m.), Gen. Sg. (n.) <br> līberī (S1): Nom. Pl. | 3 |
| FG-012 | servīs | ja | 6 | serva (S3): Dat. Pl., Abl. Pl. <br> servīre (S2): Präs. Akt. 2. Sg. <br> servus (S1): Dat. Pl., Abl. Pl. | 0 |
| FG-013 | eam | ja | 21 | īre (S1): Konj. Präs. Akt. 1. Sg. <br> is (S1): Akk. Sg. (f.) | 2 |
| FG-015 | capitis | ja | 22 | capere (S1): Präs. Akt. 2. Pl. <br> caput (S1): Gen. Sg. (n.) | 0 |
| FG-016 | amor | ja | 27 | amāre (S1): Präs. Pass. 1. Sg. <br> amor (S1): Nom. Sg. | 0 |
| FG-017 | vērō | ja | 59 | vērō (S1): unveränderlich (adverb) <br> vērus (S1): Dat. Sg. (m.), Abl. Sg. (m.), Dat. Sg. (n.), Abl. Sg. (n.) | 0 |
| FG-018 | servī | ja | 17 | servīre (S2): Imp. Sg. <br> servus (S1): Gen. Sg., Nom. Pl. | 0 |
| FG-019 | forte | ja | 28 | forte (S2): unveränderlich (adverb) <br> fortis (S1): Nom. Sg. (n.), Akk. Sg. (n.) | 0 |
| FG-021 | dōnō | ja | 31 | dōnāre (S2): Präs. Akt. 1. Sg. <br> dōnum (S1): Dat. Sg., Abl. Sg. | 1 |
| FG-023 | ferrī | ja | 49 | ferre (S1): Inf. Präs. Pass. <br> ferrum (S1): Gen. Sg. | 1 |
| FG-024 | metuī | ja | 36 | metuere (S2): Inf. Präs. Pass., Perf. Akt. 1. Sg. <br> metus (S1): Dat. Sg. | 0 |
| FG-025 | cōnsulēs | ja | 42 | cōnsul (S1): Nom. Pl., Akk. Pl. <br> cōnsulere (S2): Fut. I Akt. 2. Sg. | 3 |
| FG-026 | vīvō | ja | 44 | vīvere (S1): Präs. Akt. 1. Sg. <br> vīvus (S2): Dat. Sg. (m.), Abl. Sg. (m.), Dat. Sg. (n.), Abl. Sg. (n.) | 5 |
| FG-029 | labōrēs | ja | 45 | labor (S1): Nom. Pl., Akk. Pl. <br> labōrāre (S2): Konj. Präs. Akt. 2. Sg. | 1 |
| FG-030 | līberō | ja | 48 | līber (S1): Dat. Sg. (m.), Abl. Sg. (m.), Dat. Sg. (n.), Abl. Sg. (n.) <br> līberāre (S2): Präs. Akt. 1. Sg. | 2 |
| FG-031 | ferō | ja | 49 | ferre (S1): Präs. Akt. 1. Sg. <br> ferus (S2): Dat. Sg. (m.), Abl. Sg. (m.), Dat. Sg. (n.), Abl. Sg. (n.) | 2 |
| FG-033 | intrā | ja | 28 | intrā (S1): unveränderlich (praeposition) <br> intrāre (S2): Imp. Sg. | 0 |
| FG-034 | vīcī | ja | 15 | vīcus (S3): Gen. Sg., Nom. Pl. <br> vincere (S1): Perf. Akt. 1. Sg. | 0 |
| FG-035 | cuius | ja | 47 | quī (S1): Gen. Sg. (m.), Gen. Sg. (f.), Gen. Sg. (n.) <br> quis, quid (S1): Gen. Sg. (m.), Gen. Sg. (f.), Gen. Sg. (n.) | 2 |
| FG-038 | turbās | ja | 33 | turba (S1): Akk. Pl. <br> turbāre (S2): Präs. Akt. 2. Sg. | 1 |
| FG-039 | certō | ja | 63 | certō (S2): unveränderlich (adverb) <br> certus (S1): Dat. Sg. (m.), Abl. Sg. (m.), Dat. Sg. (n.), Abl. Sg. (n.) | 0 |
| FG-040 | dominīs | ja | 6 | domina (S2): Dat. Pl., Abl. Pl. <br> dominus (S1): Dat. Pl., Abl. Pl. | 0 |

Genannte Beispiele der Auftraggeber: līberī (FG-FG-009), dūcis (dūcere / dux), legī (legere Inf. Pass. und Perf. / lēx Dat.), amor (amāre Pass. 1. Sg. / amor), regēs (regere Fut. / rēx Pl.), vīs (velle / vīs) sind alle erfasst (JSON, Suche nach `form_ohne_laengenzeichen`).

## 5. Teil D: Kasus-Fallen

Fakten: Angaben „(m. Dat./Abl./Akk./Gen.)“ aus `woerter.json` und den Bedeutungsangaben; Lektion = erste Fundstelle der Kasusangabe. Nicht aufgenommen: „(m. Konj.)“, „(m. Ind.)“, „(m. Inf.)“, AcI, NcI, Komparativ, Gerundivum. Einschätzung: Spalte „Deutsch legt anderen Kasus nahe“ (stark = deutsches Verb/Adjektiv regiert anderen Kasus bzw. Präposition, leicht = nur Präposition/Stil weicht ab, leer = deckungsgleich).

### 5.1 Erster Kasus Akk. (37)

| ID | Wort | Art | ab L | Kasus | Deutsch | Falle | Hinweis (Einschätzung) |
|---|---|---|---|---|---|---|---|
| KF-001 | effugere | verb | 5 | Akk. | (jemandem) entkommen | stark | Deutsch: jemandem entkommen (Dativ); Latein Akkusativ. |
| KF-002 | fugere | verb | 6 | Akk. | fliehen (vor); meiden | leicht | Deutsch: fliehen VOR + Dat.; Latein Akkusativ ohne Präposition. |
| KF-005 | ad | prae | 9 | Akk. | zu (… hin); bei, an | leicht | ad + Akk.; Deutsch „zu“ + Dat. – Latein Akkusativ. |
| KF-008 | in | prae | 9 | Akk./Abl. | (m. Akk.) in; auf; nach; gegen (wohin?); (m. Abl.) in, an, a | stark | in + Akk. = wohin?, in + Abl. = wo?; Deutsch „in“ unterscheidet ebenso (Akk./Dat.), aber „auf die Frage wohin/wo“ muss aktiv gewählt werden. |
| KF-009 | per | prae | 9 | Akk. | durch (… hindurch) | - | per + Akk.; „durch“ + Akk. passt. |
| KF-010 | post | prae | 9 | Akk. | nach; hinter | leicht | post + Akk.; Deutsch „nach“ + Dat. |
| KF-012 | sub | prae | 9 | Akk./Abl. | (m. Akk.) unter (wohin?); (m. Abl.) unter (wo?) | stark | sub + Akk. = wohin?, sub + Abl. = wo? |
| KF-013 | super | prae | 9 | Akk. | über | - | super + Akk. (hier „über“). |
| KF-017 | iubēre | verb | 17 | Akk. | befehlen, anordnen | stark | Deutsch: jemandem befehlen (Dativ); Latein Akkusativ (+ Inf./AcI). |
| KF-018 | contrā | prae | 18 | Akk. | gegen | - | contrā + Akk.; „gegen“ + Akk. passt. |
| KF-020 | praeterīre | verb | 21 | Akk. | vorbeigehen; vergehen; übergehen | - | vorbeigehen an + Akk.; Akkusativ passt zu „übergehen“. |
| KF-021 | ante | prae | 22 | Akk. | vor | - | ante + Akk.; „vor“ (örtlich/zeitlich). |
| KF-022 | inter | prae | 23 | Akk. | zwischen; während | leicht | inter + Akk.; Deutsch „zwischen“ + Dat. (wo?). |
| KF-023 | adiuvāre | verb | 27 | Akk. | helfen, unterstützen | stark | Deutsch: jemandem helfen (Dativ); Latein Akkusativ. |
| KF-024 | intrā | prae | 28 | Akk. | innerhalb | leicht | intrā + Akk.; Deutsch „innerhalb“ + Gen. |
| KF-025 | trānsīre | verb | 29 | Akk. | hinübergehen, überqueren, überschreiten | - | überqueren + Akk.; passt. |
| KF-027 | praeter | prae | 32 | Akk. | an … vorbei; außer, gegen | - | praeter + Akk.; „außer“, „an … vorbei“. |
| KF-032 | circum | prae | 35 | Akk. | rings um, um … herum | - | circum + Akk.; „um … herum“. |
| KF-034 | apud | prae | 36 | Akk. | bei | leicht | apud + Akk.; Deutsch „bei“ + Dat. (Wo?-Frage, trotzdem Akkusativ). |
| KF-035 | cavēre | verb | 38 | Akk. | sich hüten (vor), sich in Acht nehmen (vor) | leicht | Deutsch: sich hüten VOR + Dat.; Latein Akkusativ ohne Präposition. |
| KF-036 | temptāre | verb | 39 | Akk. | (m. Inf.) versuchen (zu tun); (m. Akk.) angreifen; betasten | - | m. Akk. angreifen/betasten; m. Inf. versuchen. |
| KF-044 | propter | prae | 43 | Akk. | wegen | leicht | propter + Akk.; Deutsch „wegen“ + Gen./Dat. |
| KF-045 | iuvāre | verb | 44 | Akk. | helfen, unterstützen; erfreuen | stark | Deutsch: jemandem helfen (Dativ); Latein Akkusativ. |
| KF-050 | pudet | verb | 47 | Akk./Gen. | es beschämt (jemanden) | stark | Person im Akkusativ, Grund im Genitiv („es beschämt mich der Sache“); Deutsch macht die Person zum Subjekt (ich schäme mich). |
| KF-053 | decet | verb | 52 | Akk. | es schickt sich (für jemanden), es steht (jemandem) | stark | Deutsch: es steht jemandem an (Dativ); Latein Akkusativ. |
| KF-055 | obīre | verb | 53 | Akk. | entgegengehen; sterben | - | entgegengehen + Akk.; Deutsch Dativ „entgegen“, Akkusativ für Kinder ungewohnt. |
| KF-057 | trāns | prae | 53 | Akk. | über … hinüber; jenseits | - | trāns + Akk.; „über … hinüber, jenseits“. |
| KF-063 | dēficere | verb | 58 | Akk./Abl. | ausgehen; (m. Akk.) fehlen; (ā/ab m. Abl.) abfallen (von) | stark | m. Akk. fehlen (Deutsch: jemandem fehlt, Dativ), m. ā/ab + Abl. abfallen von. |
| KF-064 | mīrārī | verb | 58 | Akk. | bewundern; sich wundern (über), staunen | leicht | Deutsch: sich wundern ÜBER; Latein Akkusativ. |
| KF-065 | ob | prae | 58 | Akk. | wegen; entgegen | leicht | ob + Akk.; Deutsch „wegen“ + Gen./Dat. |
| KF-066 | cōnsequī | verb | 59 | Akk. | (ver)folgen; erreichen | - | verfolgen/erreichen + Akk.; passt. |
| KF-067 | querī | verb | 59 | Akk. | klagen (über), sich beklagen | leicht | Deutsch: klagen ÜBER; Latein Akkusativ. |
| KF-068 | ūsque ad | mehr | 59 | Akk. | bis nach, bis zu | - | ūsque ad + Akk.; „bis zu“. |
| KF-074 | sequī | verb | 62 | Akk. | folgen | stark | Deutsch: jemandem folgen (Dativ); Latein Akkusativ. |
| KF-075 | adversus | prae | 63 | Akk. | gegen | - | adversus + Akk.; „gegen“. |
| KF-078 | īnsequī | verb | 67 | Akk. | unmittelbar folgen, verfolgen; (mit Worten) angreifen | stark | Deutsch: jemandem folgen/nachsetzen (Dativ); Latein Akkusativ. |
| KF-079 | admīrārī | verb | 68 | Akk. | bewundern; sich wundern (über) | leicht | Deutsch: sich wundern ÜBER; Latein Akkusativ. |

### 5.2 Erster Kasus Abl. (19)

| ID | Wort | Art | ab L | Kasus | Deutsch | Falle | Hinweis (Einschätzung) |
|---|---|---|---|---|---|---|---|
| KF-003 | afficere | verb | 8 | Abl. | versehen (mit); versehen mit | - | Deutsch: versehen MIT; Ablativ des Mittels passt zum „mit“. |
| KF-006 | cum | prae | 9 | Abl. | (zusammen) mit | leicht | cum + Abl.; Deutsch „mit“ + Dat. (passt zum Ablativ als „Mittel/Begleitung“). Achtung: cum ist auch Subjunktion (L-cum-2). |
| KF-007 | dē | prae | 9 | Abl. | von … herab; von, über; um/wegen | - | dē + Abl.; Deutsch „von/über“ (kein Hinweis auf Kasus). |
| KF-011 | sine | prae | 9 | Abl. | ohne | stark | Deutsch: ohne + Akk.; Latein Ablativ. |
| KF-014 | ē/ex | prae | 9 | Abl. | aus, aus … heraus; von … her | - | ē/ex + Abl.; Deutsch „aus“ + Dat. |
| KF-015 | ā/ab | prae | 10 | Abl. | von, von … her, von … weg | - | ā/ab + Abl.; „von“ + Dat. |
| KF-019 | prohibēre | verb | 20 | Abl. | abhalten (von), hindern (an), verhindern | leicht | Deutsch: abhalten VON / hindern AN; Ablativ der Trennung (ā/ab fehlt!). |
| KF-028 | prō | prae | 32 | Abl. | vor; für; statt, an Stelle von | stark | Deutsch: für + Akk.; Latein prō + Ablativ. |
| KF-029 | spoliāre | verb | 32 | Abl. | (einer Sache) berauben, (aus)rauben | stark | Deutsch: jemanden einer Sache berauben (Genitiv); Latein Ablativ der Trennung. |
| KF-031 | complēre | verb | 34 | Abl. | ausfüllen, anfüllen (mit); erfüllen | - | Deutsch: anfüllen MIT; passt (Ablativ des Mittels). |
| KF-039 | prīvāre | verb | 40 | Abl. | (einer Sache) berauben | stark | Deutsch: jemanden einer Sache berauben (Genitiv); Latein Ablativ der Trennung. |
| KF-051 | līber | adje | 48 | Abl. | frei (von) | - | frei VON; Ablativ der Trennung (ā/ab möglich). |
| KF-052 | dīgnus | adje | 50 | Abl. | würdig, wert (einer Sache) | stark | Deutsch: einer Sache würdig (Genitiv); Latein Ablativ. |
| KF-054 | indīgnus | adje | 53 | Abl. | unwürdig, empörend | stark | Deutsch: einer Sache unwürdig (Genitiv); Latein Ablativ. |
| KF-060 | vacāre | verb | 56 | Abl. | leer sein, frei sein (von etw.); Zeit haben | - | leer/frei sein von; Ablativ der Trennung. |
| KF-061 | continēre | verb | 57 | Abl. | zusammenhalten; festhalten, im Zaum halten; enthalten | leicht | Ablativ steht bei „bestehen/beruhen“-Gebrauch; Deutsch hat Präposition. |
| KF-069 | ūtī | verb | 59 | Abl. | gebrauchen, benutzen | stark | Deutsch: etwas benutzen/gebrauchen (Akkusativ); Latein Ablativ. |
| KF-071 | gaudēre | verb | 60 | Abl. | sich freuen, froh sein | stark | Deutsch: sich freuen ÜBER + Akk.; Latein: Ablativ der Ursache. |
| KF-077 | fruī | verb | 67 | Abl. | genießen | stark | Deutsch: etwas genießen (Akkusativ); Latein Ablativ. |

### 5.3 Erster Kasus Dat. (14)

| ID | Wort | Art | ab L | Kasus | Deutsch | Falle | Hinweis (Einschätzung) |
|---|---|---|---|---|---|---|---|
| KF-004 | licet | verb | 8 | Dat. | es ist (jemandem) möglich (, zu tun); es ist (jemandem) erla | - | Deutsch: (jemandem) erlaubt; Dativ passt. Dazu Infinitiv. |
| KF-016 | parcere | verb | 14 | Dat. | (ver)schonen, sparen | stark | Deutsch: jemanden schonen (Akkusativ); Latein Dativ. |
| KF-026 | praeesse | verb | 30 | Dat. | an der Spitze stehen, leiten | stark | Deutsch: etwas leiten (Akkusativ); Latein Dativ. |
| KF-030 | temperāre | verb | 33 | Dat./Akk. | (m. Dat.) mäßigen; schonen; (m. Akk.) mischen; ordnen; (ā/ab | stark | Zwei Kasus je nach Bedeutung: m. Dat. mäßigen/schonen, m. Akk. mischen/ordnen. |
| KF-033 | praestāre | verb | 35 | Dat./Abl./Akk. | (m. Dat.) übertreffen (m. Abl. an); (m. Akk.) erweisen, gebe | stark | Drei Konstruktionen: m. Dat. übertreffen (Deutsch Akkusativ), m. Abl. an etwas, m. Akk. erweisen. |
| KF-037 | interesse | verb | 40 | Dat./Gen. | dazwischen sein; teilnehmen (an); es ist wichtig (für) (m. G | stark | Zwei Bedeutungen, zwei Kasus: m. Dat. dazwischen sein/teilnehmen; m. Gen. es ist wichtig für (Person im Genitiv). |
| KF-038 | opus est | mehr | 40 | Dat./Abl. | (m. Dat.) es ist nötig (für jemanden); (m. Abl.) jemand brau | stark | Person im Dativ, Sache im Ablativ („jemandem ist etwas nötig“); Deutsch macht die Person zum Subjekt (jemand braucht etwas). |
| KF-040 | persuādēre | verb | 41 | Dat. | (m. ut) überreden; (m. AcI) überzeugen | stark | Deutsch: jemanden überreden/überzeugen (Akkusativ); Latein Dativ. |
| KF-041 | cōnsulere | verb | 42 | Dat./Akk. | (m. Dat.) sorgen für; (m. Akk.) um Rat fragen; (dē) beraten  | stark | Zwei Kasus je nach Bedeutung: m. Dat. sorgen für, m. Akk. um Rat fragen. |
| KF-042 | prōspicere | verb | 42 | Dat./Akk. | (m. Dat.) sorgen für; (m. Akk.) vor sich erblicken; vorherse | stark | Zwei Kasus je nach Bedeutung: m. Dat. sorgen für, m. Akk. vorhersehen. |
| KF-043 | prōvidēre | verb | 42 | Dat./Akk. | (m. Dat.) sorgen für; (m. Akk.) vorhersehen | stark | Zwei Kasus je nach Bedeutung: m. Dat. sorgen für, m. Akk. vorhersehen. |
| KF-056 | superesse | verb | 53 | Dat. | übrig sein; im Überfluss vorhanden sein; überleben (m. Dat.) | stark | Deutsch: jemanden überleben (Akkusativ); Latein Dativ. |
| KF-070 | cōnfīdere | verb | 60 | Dat. | vertrauen (auf) | stark | Deutsch: AUF jemanden vertrauen (Präposition + Akk.); Latein Dativ. |
| KF-072 | supplicāre | verb | 60 | Dat. | demütig bitten; Dankopfer darbringen | stark | Deutsch: jemanden bitten (Akkusativ); Latein Dativ. |

### 5.4 Erster Kasus Gen. (8)

| ID | Wort | Art | ab L | Kasus | Deutsch | Falle | Hinweis (Einschätzung) |
|---|---|---|---|---|---|---|---|
| KF-046 | cupidus | adje | 46 | Gen. | gierig, begierig (nach) | leicht | Deutsch: begierig NACH + Dat.; Latein Genitiv. |
| KF-047 | cōnscius | adje | 46 | Gen. | mitwissend, eingeweiht; sich bewusst; Subst. der Mitwisser | leicht | Deutsch: sich einer Sache bewusst (Genitiv, gehoben) – im Alltagsdeutsch „über/von“. |
| KF-048 | memor | adje | 46 | Gen. | eingedenk, in Erinnerung (an), (sich einer Sache) bewusst | - | eingedenk einer Sache: Genitiv, Deutsch gehoben ähnlich. |
| KF-049 | īgnārus | adje | 46 | Gen. | unwissend, ohne Wissen | leicht | Deutsch: unwissend (über) etwas; Latein Genitiv. |
| KF-058 | plēnus | adje | 54 | Gen. | voll (von/mit) | leicht | Deutsch: voll VON/MIT; Latein meist Genitiv. |
| KF-062 | perītus | adje | 57 | Gen. | erfahren, kundig (in) | leicht | Deutsch: erfahren IN + Dat.; Latein Genitiv. |
| KF-073 | causā | prae | 61 | Gen. | um ... willen, wegen | stark | causā steht NACH dem Genitiv („um … willen“): Wort im Genitiv + causā. |
| KF-076 | meminisse | verb | 65 | Gen./Akk. | sich erinnern (an) | leicht | Deutsch: sich erinnern AN + Akk.; Latein Genitiv oder Akkusativ. |

Sonderfall: KF-059 praebēre (ab L55): Deutsch: jemandem etwas geben (Dativ); beim Sinn „sich erweisen als“ steht der doppelte Akkusativ.

## 6. Teil E: Auswertung pro Lektion

Fakten (Skript-Zählung). Spalten: P = neue verwechselbare Wortpaare (davon Priorität hoch, Einschätzung), G = neue Bedeutungsgruppen/Familien (nur Info), L = neue Lesarten mehrdeutiger Endungen (ab der zweiten Lesart je Endung), F = neue formgleiche Wortpaare aus C, K = neue Kasus-Regeln; Summe = P + L + F + K.

| Lektion | P | davon hoch | G | L | F | K | Summe |
|---|---|---|---|---|---|---|---|
| 1 | 4 | 0 | 3 | 1 | 0 | 0 | 5 |
| 2 | 0 | 0 | 3 | 4 | 0 | 0 | 4 |
| 3 | 1 | 0 | 5 | 3 | 0 | 0 | 4 |
| 4 | 2 | 1 | 1 | 0 | 0 | 0 | 2 |
| 5 | 2 | 2 | 3 | 5 | 0 | 1 | 8 |
| 6 | 4 | 0 | 1 | 4 | 3 | 1 | 12 |
| 7 | 2 | 0 | 3 | 4 | 2 | 0 | 8 |
| 8 | 1 | 0 | 2 | 9 | 0 | 2 | 12 |
| 9 | 1 | 1 | 6 | 0 | 0 | 10 | 11 |
| 10 | 1 | 1 | 1 | 0 | 0 | 1 | 2 |
| 11 | 3 | 0 | 3 | 0 | 0 | 0 | 3 |
| 12 | 3 | 0 | 1 | 0 | 0 | 0 | 3 |
| 13 | 3 | 1 | 2 | 3 | 1 | 0 | 7 |
| 14 | 8 | 1 | 1 | 0 | 2 | 1 | 11 |
| 15 | 5 | 3 | 3 | 0 | 1 | 0 | 6 |
| 16 | 6 | 1 | 2 | 0 | 1 | 0 | 7 |
| 17 | 7 | 1 | 2 | 0 | 2 | 1 | 10 |
| 18 | 7 | 0 | 2 | 0 | 1 | 1 | 9 |
| 19 | 4 | 1 | 1 | 0 | 0 | 0 | 4 |
| 20 | 8 | 1 | 0 | 0 | 0 | 1 | 9 |
| 21 | 4 | 1 | 1 | 0 | 3 | 1 | 8 |
| 22 | 6 | 1 | 0 | 0 | 1 | 1 | 8 |
| 23 | 2 | 0 | 0 | 6 | 0 | 1 | 9 |
| 24 | 0 | 0 | 1 | 0 | 1 | 0 | 1 |
| 26 | 12 | 0 | 0 | 6 | 3 | 0 | 21 |
| 27 | 1 | 0 | 0 | 8 | 4 | 1 | 14 |
| 28 | 8 | 2 | 1 | 0 | 4 | 1 | 13 |
| 29 | 2 | 1 | 0 | 0 | 4 | 1 | 7 |
| 30 | 1 | 0 | 1 | 0 | 1 | 1 | 3 |
| 31 | 3 | 1 | 0 | 0 | 3 | 0 | 6 |
| 32 | 5 | 1 | 1 | 0 | 1 | 3 | 9 |
| 33 | 4 | 0 | 0 | 0 | 3 | 1 | 8 |
| 34 | 2 | 0 | 1 | 0 | 1 | 1 | 4 |
| 35 | 4 | 1 | 0 | 0 | 0 | 2 | 6 |
| 36 | 5 | 0 | 2 | 0 | 5 | 1 | 11 |
| 37 | 6 | 2 | 2 | 0 | 3 | 0 | 9 |
| 38 | 12 | 2 | 0 | 0 | 4 | 1 | 17 |
| 39 | 12 | 0 | 1 | 0 | 3 | 1 | 16 |
| 40 | 2 | 0 | 1 | 0 | 0 | 3 | 5 |
| 41 | 4 | 0 | 0 | 0 | 2 | 1 | 7 |
| 42 | 2 | 0 | 0 | 0 | 1 | 3 | 6 |
| 43 | 7 | 1 | 0 | 0 | 1 | 1 | 9 |
| 44 | 5 | 2 | 1 | 0 | 3 | 1 | 9 |
| 45 | 1 | 0 | 0 | 30 | 7 | 0 | 38 |
| 46 | 8 | 0 | 0 | 0 | 3 | 4 | 15 |
| 47 | 2 | 0 | 0 | 0 | 2 | 1 | 5 |
| 48 | 3 | 1 | 0 | 0 | 4 | 1 | 8 |
| 49 | 5 | 0 | 1 | 0 | 3 | 0 | 8 |
| 50 | 4 | 0 | 0 | 0 | 1 | 1 | 6 |
| 51 | 5 | 1 | 1 | 3 | 3 | 0 | 11 |
| 52 | 2 | 1 | 0 | 0 | 1 | 1 | 4 |
| 53 | 2 | 1 | 2 | 0 | 1 | 4 | 7 |
| 54 | 2 | 0 | 0 | 0 | 2 | 1 | 5 |
| 55 | 9 | 3 | 0 | 0 | 2 | 1 | 12 |
| 56 | 15 | 0 | 0 | 0 | 0 | 1 | 16 |
| 57 | 2 | 0 | 0 | 0 | 3 | 2 | 7 |
| 58 | 1 | 0 | 0 | 0 | 2 | 3 | 6 |
| 59 | 1 | 0 | 0 | 0 | 2 | 4 | 7 |
| 60 | 15 | 1 | 0 | 0 | 0 | 3 | 18 |
| 61 | 6 | 2 | 0 | 0 | 3 | 1 | 10 |
| 62 | 2 | 0 | 1 | 3 | 2 | 1 | 8 |
| 63 | 5 | 1 | 0 | 0 | 1 | 1 | 7 |
| 64 | 3 | 0 | 0 | 0 | 2 | 0 | 5 |
| 65 | 5 | 0 | 0 | 0 | 2 | 1 | 8 |
| 66 | 2 | 0 | 0 | 0 | 2 | 0 | 4 |
| 67 | 9 | 1 | 0 | 0 | 1 | 2 | 12 |
| 68 | 0 | 0 | 0 | 0 | 1 | 1 | 2 |

Stärkste Konzentration nach Summe: L45 (38), L26 (21), L60 (18), L38 (17), L39 (16), L56 (16).

## 7. Einschätzung (Fachurteil, keine Skript-Fakten)

**Wo die Kinder am ehesten stolpern**

1. **Lektion 45 (Konjunktiv Präsens/Perfekt)** ist die mit Abstand dichteste Stelle: Jede Personalendung bekommt eine weitere Lesart (30 neue in der Zählung), und die neuen Formen kollidieren mit bekannten (Konj. Präs. -ēs/-et/-ent der a-Konjugation gegen Indikativ der e-/kons. Konjugation; Konj. Perf. -erimus/-erint gegen Futur II). Außerdem 7 neue formgleiche Wortpaare (z. B. eam/eās: is gegen Konj. von īre). Empfehlung: Unterscheidungsübung Futur I gegen Konj. Präs. gegen Futur II gegen Konj. Perf. direkt in Lektion 45, mit Kontextsätzen (Nebensatz mit ut/nē/cum gegen Hauptsatz).
2. **Lektion 26** (e-/u-Deklination) bringt 12 neue Wortpaare gleichzeitig plus -ēs und -us/-ūs als neue Lesarten. Die Paare sind überwiegend mittel gewichtet, aber die Menge neuer, ähnlicher Wörter ist hoch.
3. **Lektion 60** (quīdam, Dat.-Verben confīdere/supplicāre, 15 neue Paare) und die Lektionen 38/39 (ut/nē/cum, je 12 neue Paare, zusammen 7 neue formgleiche Wortpaare) sind die nächsten Brennpunkte. Lektion 9 ist die dichteste Stelle für Kasus-Fallen (zehn Präpositionen mit Kasus auf einmal, darunter in/sub mit zwei Kasus).

**Endungen.** -ī (7 Lesarten) und -e/-is/-ēs/-a/-ō sind die großen Brocken der Nomen-Seite; diese sollte die App nie als Einzelendung abfragen, sondern immer mit Kontext (Kongruenz mit Adjektiv, Subjekt-/Objekt-Position, Präposition). Die vielen Verb-Endungen im Ranking (-ētur, -ēmur, -ent, -et …) sind **eine** Erscheinung: Futur I gegen Konj. Präs. gegen Präsens Passiv. Ich würde sie als Paradigmen-Familie üben, nicht als 18 Einzelposten. Die Ranglistenzahl (Lesarten × Wörter) überbewertet Verbalendungen, weil jede Person einzeln zählt.

**Wortpaare.** Echte Längenzeichen-Homonyme (Typ 1) sind selten (11), aber gefährlich, weil das Kind sie sehen *und* hören kann; die hoch priorisierten Paare (41) sind fast alle Kernwörter beider Seiten. Bei den Typ-2-Paaren (ein Buchstabe Unterschied) sind die Verb-Paare mit gleichem Anfang (z. B. mittere/āmittere, abesse/adesse, Komposita) wichtiger als zufällige Nomen-Ähnlichkeiten. Die Komposita-Familien (VF) lohnen sich als Übung „gleiche Stammform, anderes Präfix“.

**Formgleiche Wortformen (C).** Die gefährlichsten sind die, die zwei Kernwörter betreffen *und* verschiedene Wortarten (eō: Adverb/īre/is; servō: servāre/servus; vīcī: vīcus/vincere; ferrī: ferre Pass./ferrum; līberī: Kinder/Adjektiv; vīs: velle/vīs). Gruppen, in denen nur ein PPP mit einem Adjektiv/Substantiv der gleichen Wortfamilie zusammenfällt (altus/alere, cultus/colere, nōtus/nōscere), sind Wortfamilie, keine Verwechslung; sie stehen mit abgesenkter Gewichtung in der Liste.

**Kasus-Fallen (D).** 35 der 79 Einträge sind nach meinem Urteil „stark“ (Deutsch regiert anders). Für Anfänger am wichtigsten: iuvāre/adiuvāre (Akk., Deutsch „helfen“ + Dat.), parcere und persuādēre (Dat., Deutsch Akk.), sine und prō (Abl., Deutsch Akk.), ūtī/fruī (Abl., Deutsch Akk.), sequī (Akk., Deutsch Dat.), in/sub (wohin/wo), causā (nachgestellt, Gen.).

## 8. Grenzen und Stellen für eine zweite Lesung

- Stufen S1–S3 sind ein ungeprüfter Vorschlag; Priorität „hoch/mittel/niedrig“ und Score hängen daran.
- Typ-4-Gruppen (Bedeutung), Komposita-Familien, Tipps (118 von 290 handgeschrieben, Rest automatisch) und die 79 Streichungen sind Fachurteil und sollten von einer zweiten Person gegengelesen werden.
- B zählt Lesarten als funktionale Bezeichnung ohne Klassen und stützt sich auf die Band-3-Formentabellen; Hand ergänzt: Vokativ -a/-e, Adverb -ē, Gerundium/Gerundivum, Nom. Sg. der kons. Deklination. Die Lektionszuordnung folgt `lernziele.json` (Mapping von mir erstellt).
- C: nur regelmäßige Formen; i-Stämme (Gen. Pl. -ium, Neutra) sind angenähert; PPP intransitiver Verben (ventus von venīre) sind unsicher; Homonym-Lemmapaare (occīdere 1/2, pārēre/parēre) sind aus der Liste ausgenommen.
- D: Es zählen nur Angaben mit Kasuswort; Kasus bei „(m. Konj./Ind./Inf./AcI/NcI)“ gehören nicht in D.
