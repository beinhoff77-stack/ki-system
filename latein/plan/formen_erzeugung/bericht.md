# Formen-Erzeugung per Skript – Machbarkeitsprobe Band 1, L1–L3 (13.12.2026)

Skripte (python3 -I, nur Standardbibliothek): `/home/claude/skripte/formen/erzeuge_formen.py` (Erzeugung), `pruefe_formen.py` (Tests), `abdeckung_gesamt.py` (Zählung Gesamtbestand). Ausgabe: `formen_L01-L03.json`, `testergebnis.json`, `abdeckung_gesamt.json`. Bestand nur gelesen. Alle erzeugten Formen tragen den Status „erzeugt, nur gegen Buchtabellen L1–L3 getestet“. Eigenes Latein wurde nicht ergänzt; die Endungen sind aus den Bestandstabellen abgelesen.

## 1. Fakten L1–L3 (gezählt)
- 70 Lernwörter-Lemmata (Band 1, L1–L3): 16 Substantive, 31 Verben (30 + 1 defektiv), 3 Pronomen, 20 unveränderliche Wörter.
- 46 Lemmata mit Formen, **343 Formen** (341 herkunft „regel“, 2 „buchtabelle“: est, sunt). Verteilung ab_lektion: L1 109, L2 86, L3 148.
- Klassen (aus Nennform abgeleitet, nicht im Bestand angegeben): a-Dekl. 7, o-Dekl. m 5, o-Dekl. n 4; a-Konj. 16, e-Konj. 9, i-Konj. 4; esse 1.
- Bestand gibt in L1–L3 bei Substantiven nie einen Genitiv an (0 von 16), bei Verben nur den Infinitiv (22 von 31 „nur_infinitiv“). Die Klasse folgt allein aus Nennform + Genus bzw. Infinitiv-Ausgang.
- Grammatikschritte L1–L3: 13 (10 Formenlehre, 3 Satzlehre) mit 27 Formentabellen. Eingeführte Kategorien: Inf./3. P. a-/e-Konj. (L1), Nom. Sg./Pl. a-/o-Dekl. (L1), Vokativ, Imperativ, i-Konj. (L2), 1./2. P. Präsens, Akkusativ (L3). Tempus Präsens nennt nur L3-G1F ausdrücklich; für L1/L2 ist „Präsens“ Annahme.

## 2. Testergebnis (Fakt)
| Test | Ergebnis |
|---|---|
| 1 Alle Tabellen der Schritte L1–L3 (Musterwort durch Generator, Zelle für Zelle) | **26 von 27 Tabellen reproduziert, 0 Abweichungen**; 84 lateinische Zellen gleich, 58 deutsche/Etikett-Zellen übersprungen, 0 ungeprüft. Die 27. Tabelle (esse, L1-G3Fb) ist selbst die Quelle für est/sunt und wird nicht „reproduziert“. |
| 2 Buchtabellen S.240/247/248 (domina, dominus, verbum, vocāre, monēre, audīre, esse 3. P.) | 41 von 41 Zellen gleich (inkl. est/sunt gegen S.248) |
| 3 Nennformen Wortschatz L1–L3 in erzeugter Menge | 47 geprüft, 0 fehlen; 5 Nennformen ausgenommen (siehe 3.) |
| Kontrolle des Tests (Fehler eingebaut: Akk. Pl. -os statt -ōs) | Test meldet 2 Abweichungen, 24 statt 26 Tabellen: Test greift |

Einschränkung: Die Endungen stammen aus denselben Bestandstabellen, gegen die getestet wird. Test 1/2 prüfen also Stammbildung, Längenkürzung (voca-t, mone-ō, audi-u-nt), Segmentierung und Zuordnung, **nicht** die Endungen unabhängig. Die Buchtabellen S.240/247 sind eine zweite Abschrift, keine Prüfung am Druck.

## 3. Nicht erzeugbar / Lücken (Fakt)
- ego, tū, quis/quid (L-quis): Kasusformen in L1–L3 nicht eingeführt; Buchtabelle S.241/246 existiert, Schritt später. Nur Nennform.
- quaesō/quaesumus (defektiv): kein Infinitiv, keine Klasse im Bestand.
- Vokativ: für -a und -um nur über den Regeltext L2-G1F („sehen aus wie der Nominativ“) erzeugt, nicht über eine Tabelle; Vokativ Plural nicht erzeugt (Bestand sagt nur Sg. in der Tabelle). Unterscheidung -ius (Tull-ī) ist eingebaut, in L1–L3 aber kein Lemma.
- Imperativ i-Konj. und 1./2. P. stützen sich auf S.247/L3-Tabellen, nicht auf eine eigene Lernzieltabelle für den Imperativ der i-Konjugation (nur Titel L2-G3F).

## 4. Übertragbarkeit auf den Gesamtbestand (gezählt, `abdeckung_gesamt.py`)
| Wortart | Lemmata | Angaben reichen für Regelerzeugung | teilweise | nicht |
|---|---|---|---|---|
| Substantiv | 407 | 396 (188 Genitiv voll, 173 Genitivendung, 35 a/o ohne Genitiv) | – | 11 (10 ohne Genitiv, z. B. mercātor; vīs) |
| Verb | 457 | 205 (Inf., 1. Sg., Perfekt, PPP) | 70 Perfekt ohne PPP; 110 nur Präsensstamm; 30 nur Infinitiv | 42 (31 unregelmäßig/Sonderform, 11 īre+Komposita) |
| Verb defektiv/unpersönlich | 9 | – | – | 9 Einzelfall |
| Adjektiv | 173 | 171 (124 dreiendig, 30 zweiendig, 17 einendig) | – | 2 (tot, quot: unveränderlich) |
| Pronomen/Numerale | 35 | – | – | 35 brauchen Einzeltabelle; Grundform in Buchtabellen B1–B3 gefunden bei 30, nicht bei 5 (quisnam, ambō, quisque, quisquis, quisquam) |
| unveränderlich (Adverb 108, Konj. 14, Subj. 20, Präp. 24, Partikel 14, Interj. 1) | 181 | keine Formen nötig | | |
| Mehrwortausdruck | 10 | – | – | 10 Einzelfall |
Summe 1.272. Vollständig regelbasiert möglich: 772 (61 %) plus 181 unveränderliche = 953 (75 %). Teilweise (nur Präsens oder ohne PPP): 210 Verben. Nicht: 109.

Weitere Lücken (gezählt): 39 Deponentien (andere Formenbildung, in den Zahlen oben mitgezählt); 49 Verbangaben mit Zeilenumbruch/Klammer/Schrägstrich (nicht sauber parsbar); 6 Verben mit Druckakzent statt Längenzeichen (z. B. cécidī), 1 mit Kurzzeichen (parĕre), 1 Substantiv (iter); bei 151 konsonantischen Substantiven markiert der Bestand nur 22 mit „Gen. Pl. -ium“, ob der Rest nach einer Silben-/Konsonantenregel zu bilden ist, steht nicht im Bestand; 38 Substantive mit Sonderhinweis (Pl., Klammer). Adverbien sind nicht mit ihren Adjektiven verknüpft (Komparation/Adverbbildung B3).
Grammatik: 205 Schritte, 86 Formenlehre, davon 81 mit Tabelle (B1 46/46, B2 21/22, B3 14/18); ohne Tabelle: G-B2-L31-G1F, G-B3-L51-G2Fb, G-B3-L54-G1F, G-B3-L54-G2F, G-B3-L59-G1F (keine Prüfvorlage im Bestand). 290 Tabellen gesamt; Anhangstabellen der Bücher: B1 19, B2 56, B3 38.

## 5. Aufwand Vollausbau (Einschätzung, keine Messung)
Regelgruppen (geschätzt): Nomen ca. 14 (a, o m/n, -er-Typen, kons. m/f/n mit i-Stamm, u, e, -ius), Adjektive ca. 10 plus ca. 12 unregelmäßige Komparationen und Adverbbildung, Verben ca. 35–40 (Präsens, Imperfekt, Futur I, Perfekt, Plusquamperfekt, Futur II; Konjunktiv ×4; Passiv; Infinitive, Partizipien, Gerundium/Gerundiv; je 5 Klassen plus Deponentien). Unregelmäßige aus Buchtabellen: esse/posse, velle/nōlle/mālle, īre, ferre, fierī, Perfektpräsentien plus Komposita (ca. 45 Lemmata), Pronomen/Numeralia ca. 15 Mustertabellen als Daten.
| Block | Stunden (Helferzeit, Spanne) |
|---|---|
| Nomen und Adjektive (Regeln, Tests) | 10–20 |
| Verbregelwerk (alle Tempora/Modi/Genera, Deponentien, Längenkürzungen) | 25–45 |
| Unregelmäßige, Pronomen, Numeralia aus Tabellen als Daten | 12–25 |
| Testrahmen für ca. 290 Tabellen (hier 27 von Hand, besser generisches Einlesen) | 15–30 |
| Datenlücken schließen (140 Verben ohne Perfekt, 11 Substantive ohne Genitiv, Akzente, Gen. Pl.) und fachliche Prüfung (ChatGPT) | 8–15 |
| **Summe** | **70–135 h**, dazu Prüfpakete für ChatGPT |
Größte Risiken (Einschätzung): Perfekt-/PPP-Lücken bei 210 Verben (ohne Daten keine Perfektformen), unabhängige Prüfung der Endungen am Druck, Längenzeichen in Stämmen, die nur aus der Nennform kommen.
