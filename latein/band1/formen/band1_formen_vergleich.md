# Adeamus Band 1 – Formentabellen im Buch (S. 240–253) und Vergleich mit "Adeamus 1 Formen Musterwoerter.json"

Stand: 09.12.2026. Quelle: Cornelsen-E-Book im Reader mit Titel "Adeamus Allgemeine Ausgabe Band 1 | E-Book-Migration" (DEMO-Markierung); Seitenzahlen decken sich mit dem Auftrag. Abschrift per Sicht (Screenshot/Zoom) in `band1_formentabellen_buch.json`; Zellvergleich in `band1_vergleich_zellen.json` (Skripte: /home/claude/skripte/buch_teil_*.py, vgl_buch_datei.py).

## Befund S. 146 (Aufgabe 1)
Genau eine Wortangabe, Fußnote unten in der rechten Spalte von S. 146 (zu Aufg. 10c "Nubes et tempestates¹ mihi parent."):
`1) tempestās, -ātis f: Sturm`
Weitere Wortangaben (Fußnoten, Randglossen) stehen auf S. 146 nicht. Die linke Spalte hat keine Fußnote.

## a) Inventar der Buchtabellen (S. 240–253)
| Seite | Abschnitt | Musterwörter / Inhalt | Kasus / Zeiten |
|---|---|---|---|
| 240 | 1 Substantive: a-/o-Dekl. | domina (f), dominus (m), verbum (n), ager (m) | Nom.–Abl. Sg./Pl. (kein Vokativ) |
| 240 | 1 Substantive: kons. Dekl. | homō (m), nōmen (n), vestis (f), urbs (f), mare (n), Ausnahme vīs (f) | Nom.–Abl. Sg./Pl. (vīs: Gen./Dat. Sg. "–") |
| 240 | 2 Adjektive a-/o-Dekl. | bonus, -a, -um; pulcher, pulchra, pulchrum | Nom.–Abl. Sg./Pl., m/f/n |
| 241 | 2 Adjektive kons. Dekl. | ingēns (einendig), brevis, breve (zweiendig), ācer, ācris, ācre (dreiendig) | Nom.–Abl. Sg./Pl., m/f/n (kein Komparativ/Superlativ) |
| 241 | 3.1 Personalpronomina | ego, tū, (is,) sē: 1./2./3. Person nicht-reflexiv und reflexiv | Nom. (nur 1./2.), Dat., Akk., Abl. (mit -cum-Formen), Sg./Pl., mit deutscher Übersetzung |
| 241 | 3.2 Possessivpronomina | meus, tuus, noster, vester, eius/eōrum/eārum*, suus | Sg./Pl. als Formenreihe (m, f, n), keine Kasus |
| 242 | 3.3 Demonstrativpronomen | is, ea, id | Nom.–Abl. Sg./Pl., m/f/n |
| 242 | 3.4 Relativpronomen | quī, quae, quod | Nom.–Abl. Sg./Pl., m/f/n |
| 242 | 3.5 nūllus, -a, -um (Fußnote: ūnus wie nūllus) | nūllus | Nom.–Abl. Sg./Pl., m/f/n |
| 243 | 4.1 Numeralia 1, 2, 3 | ūnus, duo, trēs | Nom., Gen., Dat., Akk., Abl. (m/f/n) |
| 243 | 4.2 Numeralia 1–12 | römische/arabische Ziffern, Kardinal- und Ordinalzahlen | Fußnote: quattuor bis duodecim nicht dekliniert |
| 244 | 5 Präpositionen | ad, contrā, inter, per, post, prope, super; ā/ab, cum, dē, ē/ex, sine; in (Akk./Abl.), sub (Akk./Abl.) | örtlich / zeitlich / übertragen |
| 245 | 6 Konjunktionen, 7 Subjunktionen | et, etiam, -que, quoque, autem, sed, tamen, ergō, itaque, enim, nam; dum, postquam, quia, sī, quamquam | – |
| 246 | 8 Deutsche Verben | hören (schwach) / rufen (stark) | Inf. Präs./Perf., Präs., Prät., Perf., Plqupf., Fut. I/II, Imp., Partizip II |
| 247 | 9.1 Reguläre lat. Verben | vocāre (a), monēre (e), audīre (i), agere (kons.), capere (kons. ī) | Präsensstamm: Inf., Präs., Imperf., Fut. I, Imp. Sg./Pl.; Perfektstamm (nur vocāre): Inf., Perf., Plqupf., Fut. II – alles Indikativ Aktiv |
| 248 | 9.2.1 esse / posse | sum, possum | Inf. Präs./Perf., Präs., Imperf., Fut. I, Perf., Plqupf., Fut. II, Imp. (esse: es!/es-te!, posse: –) |
| 248 | 9.2.2 velle / nōlle / mālle | volō, nōlō, mālō | wie oben, Imp. nur nōlle: nōlī!/nōlī-te! |
| 249 | 9.2.3 īre | eō | wie oben, Imp. ī!/ī-te! |
| 250–253 | 9.3 Stammformen | 66 nummerierte Gruppen (a-, e-, i-Konj., kons. Konj., kons. Konj. (ī), unpersönliche Ausdrücke, Sonderkonjugationen) | Infinitiv, 1. Sg. Präs., Perfekt, deutsch; 109 Zeilen in der JSON unter `stammformen` |

Nicht im Anhang S. 240–253: Passiv, Konjunktiv, Partizipien, Gerundium/Gerundivum, Supinum, Vokativ-Spalte, Komparativ/Superlativ der Adjektive/Adverbien, ferre, Futur-I-Imperativ.

## d) Vergleich mit der Datei
### Welche der 29 Wörter sind Musterwörter des Buchs?
Ja (15, wörtlich im Buch als Muster; Datei ohne Längenzeichen): dominus, ager, mare, bonus, pulcher, ingens (Buch: ingēns), moneo, capio, audio, sum, possum, eo, nolo, malo, is.
Nein (14): rosa (Buch: domina), templum (Buch: verbum), rex, miles, mons, corpus (Buch: homō, nōmen, vestis, urbs), puer, miser (kein Muster im Anhang), fortis, facilis (Buch: brevis), celer (Buch: ācer), amo (Buch: vocāre), rego (Buch: agere), fero (kein Muster in Band 1).
Die nicht-buchgleichen Wörter bilden dieselben Klassen ab, sind aber keine Buchbeispiele. rex/miles/mons/corpus entsprechen den Klassen von homō/vestis/urbs/nōmen, aber nicht wortgleich.

### Welche Buchtabellen fehlen in der Datei?
Substantive: homō, nōmen, vestis, urbs, vīs, verbum, domina (nur über rosa/templum vertreten, nicht wortgleich). Adjektive: brevis (zweiendig), ācer (dreiendig). Pronomen: Personalpronomina (ego, tū, nōs, vōs, sē, sibi), Possessivpronomina, Relativpronomen quī, quae, quod, nūllus (und ūnus), Numeralia (ūnus/duo/trēs, 1–12), volō (es gibt nur nolo und malo), vocāre, agere (nur Analogie amo, rego), Perfektstamm-Formen für monēre/audīre/agere/capere (das Buch zeigt Perfektstamm nur für vocāre). Präpositionen, Konjunktionen, Subjunktionen, deutsche Verben und Stammformen sind in der Datei ebenfalls nicht enthalten (nicht Gegenstand dieser Datei).

### Formen in der Datei, die in Band-1-Buchtabellen nicht vorkommen
- Alle Konjunktiv-Formen (Präs., Imperf., Perf., Plqupf.): 36 je Vollverb, 24 bei sum/eo/nolo/malo.
- Alle Passiv-Formen (60 je Vollverb, bei possum 60, bei eo 2).
- Alle Partizipien (72 je Vollverb), Gerundium/Gerundivum (40), Supinum (2), Imperativ Futur I (4).
- Vokativ: 2 je Substantivmuster, 18 je Adjektiv.
- Komparativ und Superlativ: 72 je Adjektiv.
- Gesamt je Vollverb 254 Formen, davon im Buch (Ind. Akt. Präs. bis Fut. II, Inf. Präs./Perf., Imp. Präs.) nur 40. Beim Adjektiv 108 Formen, davon im Buch 36 (Positiv ohne Vokativ). Beim Substantiv 12 Formen, davon im Buch 10.
- Die Datei ist also eine Obermenge der Buchformen; die Buchformen sind darin enthalten, aber nicht abgegrenzt.

### Stimmen die vorhandenen Formen überein? (ohne Längenzeichen, v=u, j=i)
Verglichen wurden 471 Buchformen gegen die Datei (Skript vgl_buch_datei.py, Zellen in band1_vergleich_zellen.json). Für die a-Konjugation wurde vocāre gegen amo, agere gegen rego mit Stammtausch verglichen.
Übereinstimmung ohne Abweichung: dominus, ager, mare, bonus, ingens (außer Neutrum Nom./Akk. Sg.), moneo, audio, capio, rego (Präsensstamm), amo (Präsens, Imperfekt, Futur I, Perfekt, Plqupf., Fut. II, Imperative, Inf. Präs.), sum, possum, malo, is (Gen. Sg. in der Datei "eius", Dat./Abl. Pl. "eis/iis", Nom. Pl. "ei/ii" – deckt die Buchformen ab), eo (Präs., Imperf., Fut. I, Plqupf., Fut. II).
Abweichungen (39 von 471 Zellen):
1. pulcher: alle 108 Datei-Formen sind fehlerhaft (Rohformat des Lexikons): z. B. Nom. Sg. m. "pulcher,pulcer", Nom. Sg. f. "pulcher,pulcra", Akk. Sg. m. "pulcher,pulcrum". Es fehlen die sauberen Formen; außerdem ist die Stammschreibung "pulcr-" statt Buch "pulchr-" (Buch: pulchrum, pulchra …). Alle 30 Positivformen weichen ab.
2. ingens: Neutrum Nom./Vok./Akk. Sg. steht als "ingentns" (Buch: ingēns). Gen. Pl. enthält neben "ingentium" die Fehlform "ingentum3" (alle drei Genera).
3. amo: Inf. Perf. nur "amasse" (kontrahiert), Buch zeigt vocā-visse (Lesung unsicher, evtl. vocāv-isse).
4. nolo: Datei fehlen Präs. Ind. 2. Sg., 3. Sg., 2. Pl. (Buch: nōn vīs, nōn vult, nōn vultis; die Datei hat nur 3 Präsensformen: 1. Sg., 1. Pl., 3. Pl.). Das ist die bekannte "nolo (101 Formen)" Lücke der Datei.
5. eo: Perfekt-Kurzformen des Buchs fehlen: 2. Sg. istī, 2. Pl. istis, Inf. Perf. isse (Datei nur iisti/iuisti, iistis/iuistis, iisse/iuisse). Die Datei-Nebenformen mit iu- (iuisti …) kommen im Buch nicht vor.
6. Schreibweise: Die Datei nutzt u statt v (amaui, uita), j (ejus statt eius) und ist ohne Längenzeichen; nolo/volo-Reihe unvollständig (volo fehlt als Wort).
Das Dateiattribut "hinweise" behauptet "gegen die Buchtabellen S. 240–247 abgeglichen … ohne Abweichung": Das stimmt für die Substantive (soweit vorhanden), bonus, die regelmäßigen Verben, sum, possum, malo, is nicht aber für pulcher, ingens (Neutrum), nolo, eo (Kurzformen), amo (Inf. Perf.).

## Unsicherheiten
- Reader-Titel ist "Allgemeine Ausgabe Band 1" (E-Book-Migration, DEMO); Seiteninhalt passt zu Adeamus Band 1, Ausgabe-C-Zugehörigkeit nicht ausdrücklich bestätigt.
- vocā-visse (S. 247), pulch-e-r (S. 240), voca-t/mone-t/voca-nt/mone-nt ohne Längenzeichen (S. 247), intellegō/neglegō (S. 251): siehe `unsicher` im JSON.
- Die Längenzeichen wurden aus Zoom-Bildern gelesen; einzelne ī/ē können bei kleiner Schrift fehlerhaft gelesen sein. Für den Zellvergleich spielt das keine Rolle (Längenzeichen werden ignoriert).
