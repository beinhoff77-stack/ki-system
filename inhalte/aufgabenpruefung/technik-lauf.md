# Technikprüfung – Lauf über alle Aufgaben

Erzeugt von `tools/aufgaben_technik.py --schreiben` (Regeln: Kopf des Skripts; Verfahren: `inhalte/plan/aufgabenpruefung-verfahren.md`). Register: 29782 Aufgaben. Alle Treffer: `inhalte/aufgabenpruefung/erzeugt/technik.jsonl` (nicht im Repo, erzeugbar).

## Zahlen je Regel

| Regel | Art | Treffer | Aufgaben |
|---|---|---|---|
| IP_FEHLER | FEHLER | 1 | 1 |
| IP_WARN | HINWEIS | 9 | 9 |
| PA_R1 | LESEFALL | 30 | 30 |
| PA_R2 | LESEFALL | 30 | 30 |
| T2_AUSSAGEN | FEHLER | 8 | 8 |
| T3_TOLERANZ | FEHLER | 11 | 11 |
| T4_VERWEIS | LESEFALL | 147 | 147 |
| T5_STELLEN | LESEFALL | 65 | 65 |
| T6_TIPP_SOLL | LESEFALL | 221 | 205 |
| VP_i | HINWEIS | 2 | 1 |
| VP_ii | HINWEIS | 8 | 8 |
| VP_iii | HINWEIS | 54 | 45 |
| VP_iv | HINWEIS | 47 | 46 |
| VT_HINWEIS | HINWEIS | 76 | 74 |
| T1_INDEX | FEHLER | 0 | 0 |
| T1_LUECKEN | FEHLER | 0 | 0 |
| T1_DOPPELT | FEHLER | 0 | 0 |
| T2_SOLL | FEHLER | 0 | 0 |
| T5_GANZZAHL | FEHLER | 0 | 0 |
| T5_TEXT | FEHLER | 0 | 0 |
| T5_TERM | FEHLER | 0 | 0 |

Zählwerte: IP_FEHLER_alle 2, IP_WARN_alle 809, T2_entscheidbar 17, T2_keine_auswahl 20630, T2_nicht 9135, T3_mit_toleranz 1098, T5_term_vorlagen 376, VP_standardumfang_dateien 33

T6 nach Sichtbarkeit: nach Knopfdruck: 116, nein (App blendet aus): 90, ja: 15

## Regel 2 – Zahlenaussagen in Auswahl-Aufgaben (vollständig)

| Schlüssel | Lernziel | Pool | Regel | Beleg |
|---|---|---|---|---|
| T:gleichungen.ungleichungen#48 | umdrehen | uebung | T2_AUSSAGEN | 2 Optionen wahr: Frage „wahr“; [0] 12 > 6 → wahr; [1] −12 < −6 → wahr; [2] 12 = 6 → falsch; [3] 12 < 6 → falsch; Soll [0] |
| T:gleichungen.ungleichungen#53 | umdrehen | uebung | T2_AUSSAGEN | 2 Optionen wahr: Frage „wahr“; [0] −1 > −9 → wahr; [1] 1 < 9 → wahr; [2] −1 < −9 → falsch; [3] −1 = −9 → falsch; Soll [0] |
| T:gleichungen.ungleichungen#61 | umdrehen | test | T2_AUSSAGEN | 2 Optionen wahr: Frage „wahr“; [0] −10 > −25 → wahr; [1] −10 = −25 → falsch; [2] 10 < 25 → wahr; [3] −10 < −25 → falsch; Soll [0] |
| T:gleichungen.ungleichungen#62 | umdrehen | korrektur | T2_AUSSAGEN | 2 Optionen wahr: Frage „wahr“; [0] −4 < −6 → falsch; [1] −4 > −6 → wahr; [2] −4 = −6 → falsch; [3] 4 < 6 → wahr; Soll [1] |
| T:gleichungen.ungleichungen#64 | umdrehen | korrektur | T2_AUSSAGEN | 2 Optionen wahr: Frage „wahr“; [0] 2 > 0 → wahr; [1] 2 < 0 → falsch; [2] −2 < 0 → wahr; [3] 2 = 0 → falsch; Soll [0] |
| T:gleichungen.ungleichungen#66 | umdrehen | sicherung | T2_AUSSAGEN | 2 Optionen wahr: Frage „wahr“; [0] −15 = −45 → falsch; [1] 15 < 45 → wahr; [2] −15 > −45 → wahr; [3] −15 < −45 → falsch; Soll [2] |
| T:gleichungen.ungleichungen#69 | umdrehen | sicherung | T2_AUSSAGEN | 2 Optionen wahr: Frage „wahr“; [0] −4 < 1 → wahr; [1] 4 > −1 → wahr; [2] 4 < −1 → falsch; [3] 4 = −1 → falsch; Soll [1] |
| T:gleichungen.ungleichungen#77 | umdrehen | uebung | T2_AUSSAGEN | 2 Optionen wahr: Frage „wahr“; [0] 3 < −4 → falsch; [1] 3 = −4 → falsch; [2] −3 < 4 → wahr; [3] 3 > −4 → wahr; Soll [3] |

## Regel 3 – Toleranz bei Grenze/Rundungsrichtung (vollständig)

| Schlüssel | Lernziel | Pool | Regel | Beleg |
|---|---|---|---|---|
| T:gleichungen.ungleichungen#311 | sachaufgabe | uebung | T3_TOLERANZ | Toleranz 0.1 bei Soll 32.7 (angenommen 32.6 … 32.8); Text: abrunden, höchstens |
| T:messen.prisma_zylinder#123 | zylinder_volumen | uebung | T3_TOLERANZ | Toleranz 0.1 bei Soll 31.8 (angenommen 31.7 … 31.9); Text: mindestens |
| T:messen.prisma_zylinder#210 | sach | uebung | T3_TOLERANZ | Toleranz 0.1 bei Soll 11.7 (angenommen 11.6 … 11.8); Text: mindestens |
| T:raum.pyramide_kegel_kugel#150 | kegel_mantel | uebung | T3_TOLERANZ | Toleranz 1 bei Soll 613 (angenommen 612 … 614); Text: mindestens |
| T:raum.schraegbilder#133 | rotation | uebung | T3_TOLERANZ | Toleranz 1 bei Soll 942 (angenommen 941 … 943); Text: höchstens |
| T:stochastik.mehrstufig#152 | gegenereignis | uebung | T3_TOLERANZ | Toleranz 0.001 bei Soll 0.558 (angenommen 0.557 … 0.559); Text: mindestens |
| T:trigo.pythagoras#251 | anwendung | bonus | T3_TOLERANZ | Toleranz 1 bei Soll 35 (angenommen 34 … 36); Text: höchstens |
| T:trigo.rechtwinklig#117 | seite | uebung | T3_TOLERANZ | Toleranz 0.1 bei Soll 4.2 (angenommen 4.1 … 4.3); Text: höchstens, mindestens |
| T:zahlen.schranken#114 | produkt | uebung | T3_TOLERANZ | Toleranz 0.01 bei Soll 8.05 (angenommen 8.04 … 8.06); Text: mindestens |
| T:zahlen.schranken#126 | produkt | uebung | T3_TOLERANZ | Toleranz 0.01 bei Soll 12.38 (angenommen 12.37 … 12.39); Text: mindestens |
| T:zahlen.schranken#140 | produkt | uebung | T3_TOLERANZ | Toleranz 0.01 bei Soll 5.42 (angenommen 5.41 … 5.43); Text: mindestens |

