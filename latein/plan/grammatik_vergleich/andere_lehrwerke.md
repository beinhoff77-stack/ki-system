# Andere Lehrwerke: Grammatik-Reihenfolge je Lektion

Stand 13.12.2026. Recherche-Helfer, ungeprüft. Skripte: `/home/claude/skripte/grammatik_vergleich/` (daten.py, bauen.py, auswerten.py). Maschinenlesbar: `andere_lehrwerke.json`.

**Lesart.** BELEGT = aus der verlinkten Quelle. Wichtig: Das Abrufwerkzeug lieferte meist eine **Zusammenfassung** der Seite, keinen Volltext; die Zeilen unten sind meine Kurzfassung dieser Zusammenfassungen (keine Wortlautzitate). Ein Strich bedeutet: im abgerufenen Auszug nicht ausgewiesen, **nicht** 'fehlt im Buch'. EIGENE AUSWERTUNG und EINSCHÄTZUNG stehen nur in vergleich.md und sind dort gekennzeichnet.

## 0. Übersicht der verwendeten Lehrwerke

| Kürzel | Lehrwerk | Zielgruppe | Lektionen bis Ende Spracherwerb | Quelle | Status |
|---|---|---|---|---|---|
| PON | Pontes Gesamtband 2020 (Klett) | Latein 2. FS (Verlagsplan Niedersachsen) | 31 + T1-T6 = 37 | [Klett Stoffverteilung NI](https://asset.klett.de/assets/1accc497/623301_Stoffverteilung_Niedersachsen.pdf) | abgerufen (Zusammenfassung) |
| PON_BY1 | Pontes Bayern Band 1 (2. FS, ab Kl. 6) | Bayern | Band 1 = 17 Lektionen; Bd. 2/3 nicht gefunden | [Klett Inhaltsverzeichnis, vorläufige Fassung](https://asset.klett.de/assets/39e73653/622401_Pontes_BY_Bd1_Inhaltsverzeichnis_161103.pdf) | abgerufen, nur Bd. 1 |
| ROM | ROMA Ausgabe A (Buchner) | Latein 2. FS (Synopsen BW) | 30 (L29/30 ohne neue Grammatik) | [Synopse L1-12](https://www.ccbuchner.de/_files_media/mediathek/downloads/1941.pdf), [L13-30](https://www.ccbuchner.de/_files_media/mediathek/downloads/2420.pdf), [Konzeption](https://ccbuchner.de/_files_media/mediathek/downloads/1170.pdf) | abgerufen |
| ROMA B | ROMA B (Bayern) | Bayern | Band 1 = 12 Lektionen; Gesamtzahl nicht gefunden | [Verlagsprospekt](https://ccbuchner.de/_files_media/mediathek/downloads/2417.pdf) | nur Konzept, keine Stoffliste |
| NOV | prima.nova (Buchner), 2011 | Latein 2. FS | 44 + Additum = 45; ca. 2,5 Jahre, ca. 280 Std. | [Inhaltsverzeichnis](https://www.ccbuchner.de/_files_media/mediathek/downloads/2266.pdf), [Konzeption](https://www.ccbuchner.de/_files_media/mediathek/downloads/376.pdf) | Titel steht nicht im Dokument; Zuordnung per Abgleich mit [prima.nova-Synopse](https://www.ccbuchner.de/_files_media/mediathek/downloads/2573.doc) (Lektion 2 stimmt überein) und der Lektionszahl 45 |
| LAT | LATEIN (Buchner, neu 2025/26) | im Text nicht genannt | Teil 1: 20 Stofflektionen (+6 Lese-, +6 Übergangslektüre); Teil 2: +3 Stofflektionen | [Konzeption](https://www.ccbuchner.de/_files_media/mediathek/downloads/27671.pdf), [Synopse Hessen](https://www.ccbuchner.de/_files_media/mediathek/downloads/28825.pdf) | Teil-2-Stoff nicht abrufbar |
| CAM | Campus B 1-3 (Buchner, Bayern) | **Latein als 1. Fremdsprache** (Kontrast) | mindestens 102 (Quelle endet; L76-79 fehlen) | [Campus 1](https://www.fachdidaktik.klassphil.uni-muenchen.de/forschung/latein_plus/materialien/syn_inhalt/campus_1_analyse.pdf), [Campus 2](https://www.fachdidaktik.klassphil.uni-muenchen.de/forschung/latein_plus/materialien/syn_inhalt/campus_2_analyse.pdf), [Campus 3](https://www.fachdidaktik.klassphil.uni-muenchen.de/forschung/latein_plus/materialien/syn_inhalt/campus_3_analyse.pdf) (LMU, Projekt Latein plus) | nur Kontrast, nicht gleichrangig |

Nicht verwertet: Buchner-Dokument [2270.pdf](https://www.ccbuchner.de/_files_media/mediathek/downloads/2270.pdf) (28 Lektionen, Spätbeginner-Lehrgang, Titel nicht im Dokument) und [1714.pdf](https://www.ccbuchner.de/_files_media/mediathek/downloads/1714.pdf) (30 Lektionen, Titel nicht im Dokument): Zuordnung zu einem Lehrwerk nicht gesichert und kein L2-Kurs belegt.

Mit Zeitrahmen: Adeamus 68 Lektionen; ROMA 30; Pontes 37; prima.nova 45; LATEIN 20 (+3). Lektionen sind **nicht gleich groß** (Adeamus im Schnitt etwa 3 Grammatikschritte je Lektion, laut lernziele.json 205 Schritte in 67 Lektionen mit Grammatik).

## Pontes Bayern Band 1 (2. FS, ab Kl. 6), vorläufiges Inhaltsverzeichnis

Quelle: https://asset.klett.de/assets/39e73653/622401_Pontes_BY_Bd1_Inhaltsverzeichnis_161103.pdf  
Lektionen: 17 in Bd. 1 (Bd. 2/3 nicht gefunden)

| Lektion | Neue Grammatik (Kurzfassung) |
|---|---|
| 1 | Satz: Subjekt, Prädikat, verstecktes Subjekt, Prädikatsnomen |
| 2 | Nom./Akk. Sg. a-/o-Dekl.; Verb 3. Sg./Pl., Infinitiv (a/e); Akkusativobjekt |
| 3 | Nom./Akk. Pl., Vokativ; Verb 1./2. Person; Personalpronomen 1./2. Person |
| 4 | i-Konjugation; esse; Neutra o-Dekl.; Richtungsangabe |
| 5 | kons. Konjugation; Imperativ; posse; Aufforderungs-/Satzfragen |
| 6 | Adjektive a/o Nom./Akk.; kons. Konj. mit i-Erweiterung; KNG |
| 7 | Dativ (a/o, Subst./Adj.); Dativobjekt; Dativus possessivus; Akk. der Ausdehnung |
| 8 | Genitiv; Possessivpronomen (refl./nicht refl.); Genitivattribut |
| 9 | Ablativ; velle, nolle/malle; Ablativ als Adverbiale |
| 10 | 3. Dekl. (-or, -oris; weitere Stämme) |
| 11 | Pronomen is; AcI |
| 12 | v-Perfekt und u-, s-, Dehnungs-, Stammperfekt (fast alle Arten zugleich); Infinitiv Perfekt; Zeitverhältnisse im AcI; adverbiale Nebensätze |
| 13 | Imperfekt; Reduplikationsperfekt; Perfekt von esse/posse/velle/nolle/malle; Perfekt vs. Imperfekt |
| 14 | Futur I |
| 15 | Relativpronomen/-sätze; Plusquamperfekt; Numeralia |
| 16 | ire; Adjektive 3. Dekl. (dreiendig) |
| 17 | Adjektive 3. Dekl. (ein-/zweiendig); Futur II; relativer Satzanschluss |

## Pontes Gesamtband 2020 (Klett), Stoffverteilung Niedersachsen

Quelle: https://asset.klett.de/assets/1accc497/623301_Stoffverteilung_Niedersachsen.pdf  
Lektionen: 31 + T1-T6 = 37 (+ Einführung Salve)

| Lektion | Neue Grammatik (Kurzfassung) |
|---|---|
| 1 | Akkusativobjekt; Nom./Akk. Sg. (o-, a-, kons. Dekl.); Genus; 3. Sg. |
| 2 | 3. Pl., Infinitiv; Nom./Akk. Pl.; Vokativ; Neutra o-Dekl. |
| 3 | 1./2. Pl.; esse; Personalpronomen; Richtung (Präp.+Akk.) |
| 4 | Befehl-/Verbotssätze; Fragesätze; posse |
| 5 | Adjektiv als Attribut, KNG; Prädikatsnomen; gemischte Konj. |
| 6 | Genitivattribut, Genitiv; Possessivpronomina |
| 7 | Ablativ (lok., sep., soc., instr., temp.); ire |
| 8 | AcI; Adverb zu a/o-Adjektiven |
| 9 | Dativobjekt; is |
| 10 | Perfekt Aktiv; Infinitiv Perfekt; Zeitverhältnisse im AcI |
| 11 | Perfekt (Redupl., esse, posse, ire); hic, ille; adverbiale Nebensätze |
| 12 | Imperfekt; Imperfekt/Perfekt im Text; Neutra kons. Dekl. |
| 13 | Substantivierung; Futur I; ipse; Komposita |
| 14 | Plusquamperfekt; Sinnrichtung Nebensätze |
| 15 | Passiv (Präs., Impf., Futur I, Inf. Präs.) |
| 16 | Passiv (Perf., Plusq., Inf. Perf.); PPP; Relativsätze |
| 17 | Adjektive i-Dekl.; relativer Satzanschluss; Zustandsperfekt |
| 18 | PPP als PC |
| 19 | iste; Gen. possessivus/subiectivus/obiectivus/partitivus; weitere PC-Übersetzungen |
| 20 | PPA als PC; dum; postquam |
| 21 | e-Deklination; Akk. der Ausdehnung |
| 22 | Ablativus absolutus |
| 23 | Reflexivität im AcI; se, sibi; velle |
| 24 | Konjunktiv Irrealis (Impf., Plusq.) |
| 25 | ut-Sätze (final, konsekutiv, Wunsch) |
| 26 | u-Deklination; cum-Sätze; Komposita von esse |
| 27 | Prädikativum; nominaler Abl. abs. |
| 28 | PPA/PPP als Attribut; Konjunktiv Präsens (Hauptsatz) |
| 29 | indirekte Fragesätze; cum + Konj. Perfekt; Zeitenfolge; Konj. Perfekt |
| 30 | Konjunktiv im Hauptsatz (Optativ, Iussiv, Adhortativ, Prohibitiv); ferre |
| 31 | Deponentien; fieri |
| 32 | T1: nolle; Dativfunktionen |
| 33 | T2: Gerundium; Gen. qualitatis |
| 34 | T3: Gerundivum (Attribut, Adverbiale, nd+esse); Dativus auctoris |
| 35 | T4: i-Dekl. Subst.; Komparation; Abl. comparationis |
| 36 | T5: Futur II; PFA; Inf. Futur Aktiv; Deliberativ |
| 37 | T6: Konjunktiv im Relativsatz; Genitiv als Prädikatsnomen; Abl. qualitatis |

## ROMA, Ausgabe A (Buchner), Synopsen Baden-Württemberg

Quelle: https://www.ccbuchner.de/_files_media/mediathek/downloads/1941.pdf ; https://www.ccbuchner.de/_files_media/mediathek/downloads/2420.pdf  
Lektionen: 30

| Lektion | Neue Grammatik (Kurzfassung) |
|---|---|
| 1 | Nom. a/o; Verb 3. Pers. a/e/i, esse, Infinitiv; Subjekt/Prädikat |
| 2 | Akk. a/o; 1./2. Pers.; Akk. als Objekt; Präp. mit Akk. |
| 3 | Imperativ; Vokativ; Dativ; Dativ als Objekt/Besitzer |
| 4 | Ablativ; velle, nolle; Präp. mit Abl.; Abl. des Mittels |
| 5 | Genitiv; kons. Konj.; Neutra auf -um; Genitiv als Attribut |
| 6 | Adjektive a/o (auch -er); kons. Konj. i-Erw.; KNG; Satz-/Wortfragen |
| 7 | 3. Dekl. (-or, -as); posse; AcI |
| 8 | Imperfekt; Perfekt (v, u, Hilfsverb); 3. Dekl. Erweiterung; Nebensätze als Adverbiale |
| 9 | Perfekt (s, Dehnung, Redupl., ohne Veränderung); Personalpronomen; AcI Erweiterungen, Zeitverhältnisse |
| 10 | is; Plusquamperfekt; Ablativ der Zeit |
| 11 | Relativpronomen/-satz; Futur |
| 12 | Adjektive 3. Dekl.; Reflexivpronomen; ire; Pronomina im AcI |
| 13 | e-Deklination; Passiv Impf. und Präs. |
| 14 | 3. Dekl. Neutra; PPP; Passiv Perf./Plusq. |
| 15 | 3. Dekl. i-Stämme; Adverbbildung; PPP als PC |
| 16 | u-Dekl.; ferre; PC als Adverbiale |
| 17 | hic, ille; PPA; PPA als PC; Dativ des Zwecks |
| 18 | Konj. Impf./Plusq. (Irrealis); Gen. subiectivus/obiectivus |
| 19 | Ablativus absolutus; cum + Konj.; Genitiv/Ablativ der Beschaffenheit |
| 20 | ut/ne-Sätze (Konj.); Abl. abs. Wiedergabe |
| 21 | Konj. Präs. und Perf.; indirekte Fragesätze; doppelter Akk.; Prädikativum |
| 22 | Interrogativpronomen; Passiv Futur; Prohibitiv; nominaler Abl. abs. |
| 23 | Gerundium; Deponentien (kons.); relativer Satzanschluss |
| 24 | Steigerung; Gerundivum attributiv; Abl. comparationis |
| 25 | Adverb-Steigerung; Optativ/Jussiv/Hortativ; Gerundivum prädikativ |
| 26 | PFA; fieri |
| 27 | Infinitiv Futur Aktiv; Potentialis, Deliberativ; satzwertige Konstruktionen (Übersicht) |
| 28 | Deponentien (alle Klassen); Relativsätze im Konj.; NcI |
| 29 | keine eigene Grammatik (Satzanalyse) |
| 30 | keine eigene Grammatik (Texterschließung) |

## prima.nova (Buchner), Identität per Abgleich (siehe BOOKS-Hinweis)

Quelle: https://www.ccbuchner.de/_files_media/mediathek/downloads/2266.pdf  
Lektionen: 44 + Additum (45)

| Lektion | Neue Grammatik (Kurzfassung) |
|---|---|
| 1 | Nom. Sg.; Verb 3. Pers. Sg.; Infinitiv |
| 2 | Nom. Pl.; 3. Pers. Pl.; kons. Konj. (3. Pers.); Subjekt/Prädikat, Prädikatsnomen |
| 3 | Akkusativ; Akk. als Objekt; Präpositionalausdruck |
| 4 | Ablativ; Abl. des Mittels; Verwendung der Präpositionen |
| 5 | 1./2. Pers. Präs.; Abl. des Grundes |
| 6 | Imperativ; Vokativ; o-Dekl. auf -er |
| 7 | Genitiv; velle, nolle; Gen. der Zugehörigkeit |
| 8 | i-Konjugation; 3. Dekl. Neutra und Wortstamm |
| 9 | Dativ; Dativ als Objekt/Besitzer |
| 10 | kons. Konj. i-Erweiterung; 3. Dekl. Zusammenfassung |
| 11 | Perfekt (v/u); posse; Verwendung des Perfekts |
| 12 | Infinitiv Perfekt; AcI |
| 13 | Adjektive a/o; KNG; Attribut; Prädikatsnomen |
| 14 | Perfekt (s, Dehnung); Personalpronomen |
| 15 | Relativpronomen; Relativsatz |
| 16 | Perfekt (Redupl., ohne Veränderung); is; Abl. der Zeit |
| 17 | Adjektive 3. Dekl. (einendig); Satzgefüge; Gliedsätze als Adverbiale |
| 18 | AcI: Erweiterung |
| 19 | Reflexivpronomen; Pronomina im AcI |
| 20 | Imperfekt |
| 21 | Adjektive 3. Dekl. (zwei-/dreiendig); ire |
| 22 | Plusquamperfekt; Adverbbildung |
| 23 | Futur; Übersicht Tempora Aktiv |
| 24 | Passiv (Präs., Impf., Futur) |
| 25 | PPP; Passiv (Perf., Plusq.) |
| 26 | hic, ille; Übersicht Passiv-Tempora |
| 27 | PPA |
| 28 | ipse; Partizip als Adverbiale (Überblick) |
| 29 | u-Dekl.; idem; Gen. subiectivus/obiectivus |
| 30 | Ablativus absolutus (1) |
| 31 | Ablativus absolutus (2), (3) |
| 32 | e-Dekl.; Interrogativpronomen; Wort-/Satzfragen |
| 33 | Steigerung (1) Adjektiv/Adverb; quam/Abl. comparationis; doppelter Akk. |
| 34 | Steigerung (2); Dativ des Zwecks/Vorteils |
| 35 | Indefinitpronomen (ali)quis; Gen. der Zugehörigkeit; Gen. partitivus |
| 36 | ferre; Abl./Gen. der Beschaffenheit |
| 37 | Konjunktiv Impf./Plusq.; Irrealis |
| 38 | esse/posse Zusammenfassung; Prädikativum |
| 39 | Konjunktiv Präsens; Konjunktiv in Gliedsätzen; Gliedsätze Übersicht |
| 40 | Konjunktiv Perfekt; indirekte Fragesätze; Tempusgebrauch im Konj. |
| 41 | iste; Konjunktiv im Hauptsatz (Hortativ, Jussiv, Optativ, Prohibitiv) |
| 42 | PFA; Infinitiv Futur Aktiv |
| 43 | Gerundium; Gerundiv(um); attributives Gerundiv |
| 44 | prädikatives Gerundiv; satzwertige Konstruktionen (Übersicht) |
| 45 | Additum: Potentialis/Deliberativ; fieri; Deponentien (1), (2); Part. Perf. der Deponentien; nd-Formen der Deponentien |

## LATEIN (Buchner, neu), Synopse Hessen, Teil 1

Quelle: https://www.ccbuchner.de/_files_media/mediathek/downloads/28825.pdf  
Lektionen: 20 Stofflektionen in Teil 1 (+3 in Teil 2)

| Lektion | Neue Grammatik (Kurzfassung) |
|---|---|
| 1 | Nom. a/o; Verb 3. Pers.; Infinitiv; Subjekt/Prädikat |
| 2 | Akk. a/o; 1./2. Pers.; Präp. mit Akk. |
| 3 | 3. Dekl.; Vokativ; Imperativ; velle, nolle |
| 4 | Ablativ (a/o/3.); posse; Präp. mit Abl.; Abl. des Mittels |
| 5 | Dativ (a/o/3.); kons. Konj. |
| 6 | Genitiv (a/o/3.); kons. Konj. i-Erweiterung |
| 7 | 3. Dekl. Wortstamm, Neutra; AcI; Abl. der Zeit |
| 8 | o-Dekl. auf -er; Adjektive a/o; ire; KNG |
| 9 | Imperfekt; Perfekt (v, u, Hilfsverb); Dativ des Besitzers |
| 10 | Perfekt (s, Dehnung, Redupl., ohne Veränderung); AcI Zeitverhältnisse und Pronomina; Gen. obiectivus |
| 11 | Adjektive 3. Dekl.; Plusquamperfekt; Nebensätze als Adverbiale |
| 12 | Futur; is; Gen. der Beschaffenheit |
| 13 | Relativpronomen; Adverbien; Relativsatz; relativer Anschluss |
| 14 | Passiv (Präs., Impf., Futur); hic, ille |
| 15 | e-Dekl.; Steigerung (Adj./Adv.); ferre; Abl. comparationis; Prädikativum |
| 16 | PPP; Passiv Perfekt/Plusq.; Konj. Impf./Plusq. (Irrealis) |
| 17 | u-Dekl.; PPP als PC; Nebensätze im Konj.: cum, ut, ne |
| 18 | Konj. Präs./Perf.; Interrogativpronomen; Deponentien a/e; indirekte Fragesätze |
| 19 | PPA; fieri; PPA als PC |
| 20 | Deponentien alle Klassen; Konjunktiv des Wollens; Part. Perf. der Deponentien als PC |

## Campus B 1-3 (Buchner, Bayern, L1), Analyse des LMU-Projekts Latein plus

Quelle: https://www.fachdidaktik.klassphil.uni-muenchen.de/forschung/latein_plus/materialien/syn_inhalt/campus_1_analyse.pdf ; https://www.fachdidaktik.klassphil.uni-muenchen.de/forschung/latein_plus/materialien/syn_inhalt/campus_2_analyse.pdf ; https://www.fachdidaktik.klassphil.uni-muenchen.de/forschung/latein_plus/materialien/syn_inhalt/campus_3_analyse.pdf  
Lektionen: mindestens 102 (Quelle endet; L76-79 fehlen)

| Lektion | Neue Grammatik (Kurzfassung) |
|---|---|
| 1 | Nom. a/o |
| 2 | e-Konj. + esse 3. Pers./Inf.; Subjekt/Prädikat |
| 3 | Akk. a/o |
| 4 | e-Konj. 1./2. Pers. |
| 5 | Dativ a/o |
| 6 | Imperativ; Vokativ |
| 7 | Genitiv a/o |
| 8 | a-Konjugation |
| 9 | Ablativ a/o |
| 11 | i-Konjugation |
| 12 | Neutra o-Dekl. |
| 13 | Präpositionen |
| 14 | Personalpronomen; Wort-/Satzfragen |
| 15 | Adjektive a/o; KNG |
| 16 | -er-Substantive/-Adjektive |
| 17 | kons. Konj. |
| 18 | Komposita von posse |
| 19 | kons. Konj. i-Erw. |
| 21 | 3. Dekl. -or, -oris |
| 22 | 3. Dekl.; velle; Gliedsätze |
| 23 | 3. Dekl. (-er/-ris, -as/-atis, -us/-utis) |
| 24 | Imperfekt a/e + esse |
| 25 | Imperfekt i/kons. |
| 26 | 3. Dekl. -o, -onis/-inis |
| 27 | Perfekt v |
| 28 | Perfekt u + esse |
| 29 | is, ea, id; Pluralwörter |
| 30 | Verwendung der Tempora |
| 31 | Perfekt s, Reduplikation |
| 32 | Perfekt Dehnung, ohne Veränderung |
| 34 | AcI |
| 35 | Reflexivpronomen |
| 36 | Plusquamperfekt |
| 37 | Adjektive 3. Dekl. dreiendig |
| 38 | Adjektive 3. Dekl. zweiendig; Gliedsätze |
| 39 | Relativpronomen |
| 40 | Futur I (a/e + esse) |
| 41 | Futur I (i/kons.) |
| 42 | Futur II; Dativ des Besitzers |
| 43 | u-Dekl. |
| 44 | e-Dekl. |
| 45 | ire und Komposita |
| 46 | hic, ille |
| 47 | einendige Adjektive 3. Dekl. |
| 48 | Passiv Präsens; AcI |
| 49 | Passiv Imperfekt |
| 50 | Hilfsverb werden |
| 51 | 3. Dekl. Neutra |
| 52 | Passiv Futur |
| 53 | 3. Dekl. i-Stämme; Zahlen 1-10 |
| 55 | Passiv Perfekt; AcI |
| 56 | Ordnungszahlen |
| 57 | Stammformen |
| 58 | Passiv Plusq. und Futur II |
| 59 | Gen./Abl. qualitatis |
| 60 | PPP |
| 61 | Wiedergabe von Partizipien |
| 62 | ipse; doppelter Akk. |
| 63 | PPA |
| 64 | Partizip als Adverbiale |
| 65 | abweichende Kasusrektion |
| 66 | Dativus finalis/commodi |
| 67 | idem; Korrelativa |
| 68 | Konj. Impf. (Irrealis Gegenwart) |
| 69 | Konj. Plusq. (Irrealis Vergangenheit) |
| 70 | Begehrsätze; Gen. possessivus |
| 71 | Wiedergabe der Modi |
| 72 | Gen. subiectivus/obiectivus; Konsekutiv-/Finalsätze |
| 73 | iste; Prädikativum |
| 74 | quidam; cum-Sätze |
| 75 | Pro-Formen |
| 80 | Interrogativpronomen; Fragen |
| 81 | Konj. Präsens (Gliedsätze) |
| 82 | Konj. Perfekt (Gliedsätze) |
| 84 | indirekte Fragesätze; Zeitenfolge |
| 85 | Adverbbildung |
| 86 | ferre |
| 88 | Indefinitpronomen (ali)quis |
| 89 | Steigerung (1) |
| 90 | Steigerung (2); quam/Abl. comparationis |
| 91 | Steigerung (3) |
| 92 | nolle; Prohibitiv |
| 93 | Konj. Hauptsatz: Hortativ, Jussiv |
| 95 | Optativ |
| 96 | PFA |
| 97 | Infinitiv Futur Aktiv |
| 99 | Adverbien: Steigerung |
| 100 | Gerundium (1) |
| 101 | Gerundium (2) |

## ROMA B (Bayern), soweit belegt

Quelle: [https://ccbuchner.de/_files_media/mediathek/downloads/2417.pdf](https://ccbuchner.de/_files_media/mediathek/downloads/2417.pdf). ROMA B Band 1 hat 12 Lektionen zu je drei Doppelseiten (ca. 8-9 Stunden je Lektion). Eine vollständige Stoffliste enthält der Prospekt nicht. Belegte Einzelstellen: Lektion 2 Akkusativ a/o (Sg. und Pl.) mit Präpositionen; Lektion 4 Unterscheidung der Endung -ae; Lektion 6 Ablativ mit Präpositionen und Neutra; Adjektive und KNG-Kongruenz an anderer Stelle. Gesucht, aber nicht gefunden: Synopse zum LehrplanPLUS Bayern für ROMA B.

## Nicht gefunden / nicht abrufbar

- Pontes Bayern Band 2 und 3 (Inhaltsverzeichnis): Suchtreffer führten nur zu Band 1; ersatzweise Pontes Gesamtband (NI-Plan) und [Pontes Band 2 allgemein](https://www.lehmanns.ch/media/375645/1) (12 Lektionen: Passiv, Relativsätze, PPP, PC, PPA, Abl. abs., Irrealis, ut, cum, u-Deklination; Lektionsnummern dort nicht gedruckt).
- ROMA B Band 2/3, Campus C, Cursus (Bayern-Ausgabe B), VIA MEA (Cornelsen): keine Lektion-für-Lektion-Liste gefunden. Für Cursus Neue Ausgabe (Lektion 1-36) nur eine NRW-Synopse gefunden, die Grammatikthemen je Lektion nicht benennt ([5824.pdf](https://www.ccbuchner.de/_files_media/mediathek/downloads/5824.pdf)).
- prima. (2020, 28 Lektionen): Konzeption abgerufen ([5901.PDF](https://www.ccbuchner.de/_files_media/mediathek/downloads/5901.PDF)), Stoffliste je Lektion nicht lesbar (Synopsen als Binärdaten geliefert).
- ISB-Stoffverteilungen für Bayern zu diesen Lehrwerken: nicht gefunden.
- Heidelberger Studienbuch zur Grammatikeinführung (Kuhlmann u. a.): Zugriff verweigert (Bot-Schutz), siehe einfuehrungsarten.md.
