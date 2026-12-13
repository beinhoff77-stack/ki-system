# Formen-Erzeugung Band 1, L1–L12 (14.12.2026)

Skripte (python3 -I, nur Standardbibliothek, Kopie, alte Skripte/Ausgaben unverändert): `/home/claude/skripte/formen_b1/` mit `erzeuge_formen.py`, `pruefe_formen.py` (Tests a–e), `erkenne_form.py` (Rückwärts-Suche), `pruefe_erkenne.py`. Ausgabe: `formen_L01-L12.json`, `testergebnis_L01-L12.json`. Bestand nur gelesen. Alle Formen: **„erzeugt, nur gegen Bestandstabellen getestet“**; kein eigenes Latein ergänzt, Endungen stammen aus Lernzieltabellen, Regeltexten der Schritte und Anhang S.240–248.

## 1. Zahlen (Fakt, gezählt)
- 267 Lernwort-Lemmata L1–L12: 91 Substantive, 8 Adjektive, 99 Verben (inkl. defektiv/unpersönlich), 9 Pronomen, 4 Numeralia, 56 Wörter ohne Beugung (Adverbien, Präp., Konj. u. a.), plus 3 unbeugbare Zahlwörter = 59 in der Liste „unveränderlich“. **203 Lemmata mit Formen, 2115 Formen** (herkunft: 2013 regel, 97 buchtabelle, 5 wortschatz [dare, dō, sē, 2× trēs]).
- Schritte: 41 Schritte L1–L12 (L4–L12: 28; davon 17 Formenlehre), 75 Tabellen. L4–L12 führen ein: kons. Konjugation und i-Erweiterung (L4), kons. Deklination Nom./Akk. (L5), esse vollständig (L5), Dativ (L6), posse (L6), Genitiv + Stamm (L7), Neutra kons., Ablativ (L8), Personalpronomen, is/ea/id (L10), Adjektive a/o, -(e)r-Typ (L11), Relativpronomen (L12). Neue Lemmata L4–L12: 197.
- Klassen (aus Wortschatz abgeleitet): a-Dekl. 23, o-Dekl. m 21/n 19, kons. Dekl. m/f 23/n 4, Adj. 8; a-Konj. 29, e-Konj. 18, i-Konj. 7, kons. Konj. 31 (+6 mit i-Erweiterung), 5 Sonderfälle (esse, posse, 3 Komposita).

## 2. Testergebnis je Lektion (Test a/b/c jeweils mit Generator `maxl = Lektion`)
| L | Formen (kum.) | (a) Tabellen reproduziert | (b) Anhangzellen gleich | (c) Nenn-/Stammformen fehlend |
|---|---|---|---|---|
| 1 | 38 | 13/14 | 13/14 | 0 von 17 |
| 2 | 136 | 18/19 | 22/23 | 0 von 34 |
| 3 | 343 | 26/27 | 42/43 | 0 von 47 |
| 4 | 469 | 32/33 | 62/64 | 0 von 72 |
| 5 | 596 | 35/36 | 84/86 | 0 von 102 |
| 6 | 784 | 41/42 | 108/110 | 0 von 128 |
| 7 | 1029 | 47/48 | 124/126 | 0 von 163 |
| 8 | 1273 | 56/57 | 142/144 | 0 von 194 |
| 9 | 1432 | 58/59 | 142/144 | 0 von 227 |
| 10 | 1594 | 61/62 | 188/190 | 0 von 259 |
| 11 | 1919 | 70/71 | 248/250 | 0 von 306 |
| 12 | 2115 | **74/75** | **278/280** | **0 von 340** |
- (a) L12: 486 lateinische Zellen gleich, 0 abweichend, 0 ungeprüft, 262 deutsche/Etikett-Zellen übersprungen. Die 75. Tabelle ist `esse` L1-G3Fb (Quelle für est/sunt, wird nicht „reproduziert“; L5-G2F stimmt mit ihr überein, per Assertion geprüft). 4 der 74 Tabellen enthalten kein Latein (Satzlehre-Begriffe, Beispielsätze), die Präpositionstabelle L9 wurde gegen den Wortschatz geprüft. 3 Zellen stimmen nur nach Normierung Breve ĕ→e (Tabelle L4 druckt colĕre, Wortschatz colere).
- (b) 2 Zellen unterscheiden sich nur im Trennstrich, beide Fälle liegen im Anhang selbst: Nom. Sg. `ager` (Anhang) gegen `ag-e-r`; Inf. `cape-re` gegen `ag-e-re` derselben Tabelle S.247. Keine inhaltliche Abweichung. Nicht verglichen (Stoff > L12 oder kein Wortschatz): mare/vīs, kons. Adjektive, Possessiv, nūllus, velle/īre, Perfektzeilen, Reflexiv/trēs-Deklination.
- (c) Prüft Nennform und Stammformen jedes Wortschatzeintrags (z. B. senis, -ae, virī, adulēscentium, prōdes). 5 Lemmata (7 Wortformen) ausgenommen (siehe 3). Einziger Sonderfall: `intéllegō` (Druckakzent im Wortschatz) wird mit Akzent-Normierung gefunden.
- (d) Kontrolle: 4 absichtliche Fehler (Akk. Pl. -os; Gen. Sg. kons. -es; Abl. Sg. a-Dekl. -a; kons. 3. Pl. -i-nt) wurden von (a) und (b) jeweils bemerkt (10/5/6/3 Zellen in (a), 4/4/3/1 in (b)).
- (e) Regression: Lauf `maxl=3` ist mit `formen_L01-L03.json` **identisch** (343 von 343, Lemmaliste, nicht erzeugbar, unveränderlich; nur das Statusfeld hat neuen Text). Im L12-Lauf gefiltert auf ab_lektion ≤3 ebenfalls 343 identisch. Eine begründete Abweichung: ego, tū haben im L12-Lauf Formen (ab L10); sie fallen für L1–3 weiterhin aus der gefilterten Menge heraus, dort bleibt nur die Nennform.
- Einschränkung (Fakt): Endungen und Pronomen-/esse-Formen kommen aus denselben Bestandstabellen, gegen die (a) prüft. Für Pronomen, esse L5 und Endungstabellen ist (a) zirkulär; unabhängig sind nur (b) (Anhang gegen Lernzieltabelle: is/ea/id, quī, ego/tū/nōs/vōs, Deklinationen, Verben S.247, esse/posse S.248), die Regel pot-/pos- für posse (gegen Tabelle L6) und est/sunt (L1 gegen L5).

## 3. Nicht (voll) erzeugbar und Lücken (Fakt)
- Nur Nennform: quis/quid (keine Tabelle), quaesō/quaesumus, licet (defektiv), nihil, fūr (Genitiv/Stamm fehlt im Bestand: kein -ūr-Muster).
- Teilweise: dare (nur dare, dō; Länge dās/damus nicht im Bestand), sē (nur sē; Formenlehre erst L20), trēs (nur trēs; Deklination erst L19-G2F).
- Weitere Lücken: Imperativ dīc!/fac! (Bestand L49, nicht erzeugt; Imperativ aller anderen kons. Verben aus L4-Regeltext/Anhang erzeugt); Vokativ Plural, Vokativ von deus und von kons. Substantiven/Adjektiven; multī nur Plural (Singular im Bestand nicht angegeben); Genitiv der Personalpronomen (Bestand: „selten“, fehlt); Gen. Pl. -ium nur dort, wo der Wortschatz es nennt (adulēscēns, vestis, parentēs), sonst -um; Druckakzent intéllegō.
- Regeln ohne direkten Beleg je Lektion (Abbruchschwelle ≈5 nie erreicht): L4 0; L5 2 (Stamm -ōr- für amor, dolor, clāmor, senātor, gladiātor, honor aus mercātor/ōrātor und Wortschatz-Genitiven; Präsensformen der Komposita adesse/abesse/prōdesse nach Regeltext L5, nicht tabelliert); L6 0; L7 1 (Gen. Pl. -um als Standard); L8–L12 0.

## 4. Rückwärts-Suche und Mehrdeutigkeit
`erkenne_form.py <Form> --bis N`: liefert Lemma, Bestimmung, Herkunft, ab-Lektion; Eingabe mit Längenzeichen = genau, ohne = alle Schreibungen; Großschreibung/Trennstrich egal. Filter nach Lemma-Lektion und Einführung der Form (bei mē L6, ego/tū L3 gilt das frühere Wortschatzauftreten).
- Test: 30 zufällige Formen (Seed 20261214) hin und zurück: 30/30 ok (mit/ohne Länge, mit Lektionsgrenze, eine Lektion darunter nicht mehr gefunden). Zusatz: alle 2115 Formen 2115/2115 ok.
- Mehrdeutigkeit bei Stoff bis L12: 1631 Schreibungen mit Längenzeichen, davon 1291 mit 1, 242 mit 2, 74 mit 3, 24 mit 4–6 Bestimmungen (340 mehrdeutig, Maximum 6, z. B. quibus, pulchrīs, māgnīs). **Ohne Längenzeichen** (Schülereingabe): 1600 Schreibungen, 1261 / 218 / 88 / 33. Entwicklung der mehrdeutigen Schreibungen (mit Länge): L3 15, L6 57, L9 201, L12 340. Dazu 7 Schreibungen mit 2 Lemmata (servō, servīs, servā, servās, dominīs, amīcīs, deīs).

## 5. Zweifel (Einschätzung, fachlich prüfen lassen)
dea Dat./Abl. Pl. regelmäßig deīs erzeugt (klassisch auch deābus; im Bestand nicht genannt); Vok. -ī für alle Wörter auf -ius (fīlī nach Bestandtext, gladī fraglich; als hinweis markiert); Gen. Sg. fīlius → fīliī nach Regeltext L7 (nicht kontrahiert); Gen. Pl. -um bei plēbs, mōs, vōx u. a. ohne Beleg für -ium; Imperativ kons. Konjugation nur aus Regeltext L4 und Anhang (keine Lernzieltabelle).

## 6. Was für L13–25 fehlt (Fakt/Einschätzung)
- Schritte: Perfekt (v/u/s/Redupl./Dehnung/ohne Änderung), Imperfekt, Plusquamperfekt, Futur I/II, Inf. Perfekt, velle/nōlle/mālle, īre, Komposita von esse im Perfekt, kons. Adjektive (ein-/zwei-/dreiendig), Numeralia, Possessiv, Reflexiv: keine dieser Bildungen ist im Generator.
- Datenlage: von 99 Verben L1–12 haben im Bestand 56 Perfektangaben (44 mit PPP, 12 nur Perfekt), 41 nicht (25 nur Infinitiv, 16 nur Präsens). Probelauf mit Wortschatz bis L25 (nur Präsensregeln): 31 Lemmata nicht erzeugbar, davon 23 aus L13–25 (8 Adjektive kons./Sonderformen, 6 Pronomen/Possessiva, 4 Verben ohne Klasse, 3 Substantive wie vīs/mare/īnferī, 2 unpersönliche).
- Aufwand: Regeln je Schritt klein (Endungen stehen in Tabellen); Hauptrisiko sind Datenlücken bei Perfekt-Stammformen und die unabhängige Prüfung der Endungen am Druck.
