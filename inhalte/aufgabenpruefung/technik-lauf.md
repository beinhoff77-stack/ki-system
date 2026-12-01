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
| T5_TERM | FEHLER | 111 | 111 |
| T6_TIPP_SOLL | LESEFALL | 221 | 205 |
| T7_PI | FEHLER | 77 | 77 |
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
| T7_PI_TASTE | LESEFALL | 0 | 0 |

Zählwerte: IP_FEHLER_alle 2, IP_WARN_alle 809, T2_entscheidbar 17, T2_keine_auswahl 20630, T2_nicht 9135, T3_mit_toleranz 1098, T5_term_vorlagen 487, T7_entscheidbar 285, T7_nicht 283, VP_standardumfang_dateien 33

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

## Regel 7 – Soll mit exaktem π, Kind rechnet mit 3,14 (vollständig; „Text sagt“ = Vorgabe im Aufgabentext)

| Schlüssel | Lernziel | Pool | Regel | Beleg |
|---|---|---|---|---|
| T:funktionen.trig#17 | bogenmass | uebung | T7_PI | Soll 280.7, mit π ≈ 3,14: 280.9 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:messen.kreisberechnung#14 | umfang | test | T7_PI | Soll 443, mit π ≈ 3,14: 442.7 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:messen.kreisberechnung#161 | sektor | uebung | T7_PI | Soll 265.1, mit π ≈ 3,14: 264.9 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:messen.kreisberechnung#165 | sektor | uebung | T7_PI | Soll 3017, mit π ≈ 3,14: 3015 (c mit 3,14); Toleranz 1; Text sagt: nichts |
| T:messen.kreisberechnung#172 | sektor | korrektur | T7_PI | Soll 316.8, mit π ≈ 3,14: 316.6 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:messen.kreisberechnung#178 | sektor | sicherung | T7_PI | Soll 307.9, mit π ≈ 3,14: 307.7 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:messen.kreisberechnung#18 | umfang | sicherung | T7_PI | Soll 465, mit π ≈ 3,14: 464.7 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:messen.kreisberechnung#200 | zusammengesetzt | uebung | T7_PI | Soll 505.8, mit π ≈ 3,14: 505.5 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:messen.kreisberechnung#202 | zusammengesetzt | uebung | T7_PI | Soll 480.7, mit π ≈ 3,14: 480.4 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:messen.kreisberechnung#207 | zusammengesetzt | uebung | T7_PI | Soll 452.4, mit π ≈ 3,14: 452.2 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:messen.kreisberechnung#209 | zusammengesetzt | uebung | T7_PI | Soll 254.5, mit π ≈ 3,14: 254.3 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:messen.kreisberechnung#211 | zusammengesetzt | uebung | T7_PI | Soll 603.2, mit π ≈ 3,14: 602.9 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:messen.kreisberechnung#225 | zusammengesetzt | sicherung | T7_PI | Soll 9617, mit π ≈ 3,14: 9615 (c mit 3,14); Toleranz 1; Text sagt: nichts |
| T:messen.kreisberechnung#33 | flaeche | uebung | T7_PI | Soll 706.9, mit π ≈ 3,14: 706.5 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:messen.kreisberechnung#34 | flaeche | uebung | T7_PI | Soll 452.4, mit π ≈ 3,14: 452.2 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:messen.kreisberechnung#41 | flaeche | uebung | T7_PI | Soll 907.9, mit π ≈ 3,14: 907.5 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:messen.kreisberechnung#45 | flaeche | test | T7_PI | Soll 506.7, mit π ≈ 3,14: 506.5 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:messen.kreisberechnung#46 | flaeche | korrektur | T7_PI | Soll 1385.4, mit π ≈ 3,14: 1384.7 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:messen.kreisberechnung#47 | flaeche | korrektur | T7_PI | Soll 2463, mit π ≈ 3,14: 2461.8 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:messen.kreisberechnung#50 | flaeche | sicherung | T7_PI | Soll 2123.7, mit π ≈ 3,14: 2122.6 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:messen.kreisberechnung#59 | flaeche | uebung | T7_PI | Soll 615.8, mit π ≈ 3,14: 615.4 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:messen.kreisberechnung#8 | umfang | uebung | T7_PI | Soll 370.7, mit π ≈ 3,14: 370.5 (c mit 3,14); Toleranz 0.1; Text sagt: nichts (Tipp nennt π-Taste – erst nach Knopfdruck) |
| T:messen.prisma_zylinder#181 | zylinder_oberflaeche | uebung | T7_PI | Soll 5655, mit π ≈ 3,14: 5652 (c mit 3,14); Toleranz 1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#102 | kegel_volumen | uebung | T7_PI | Soll 1647.2, mit π ≈ 3,14: 1646.4 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#114 | kegel_volumen | korrektur | T7_PI | Soll 2407.5, mit π ≈ 3,14: 2406.3 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#116 | kegel_volumen | korrektur | T7_PI | Soll 2111.2, mit π ≈ 3,14: 2110.1 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#117 | kegel_volumen | sicherung | T7_PI | Soll 2261.9, mit π ≈ 3,14: 2260.8 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#118 | kegel_volumen | sicherung | T7_PI | Soll 1272.3, mit π ≈ 3,14: 1271.7 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#120 | kegel_volumen | sicherung | T7_PI | Soll 301.6, mit π ≈ 3,14: 301.4 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#121 | kegel_volumen | sicherung | T7_PI | Soll 256.6, mit π ≈ 3,14: 256.4 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#125 | kegel_mantel | uebung | T7_PI | Soll 3769.9, mit π ≈ 3,14: 3768 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#126 | kegel_mantel | uebung | T7_PI | Soll 801.1, mit π ≈ 3,14: 800.7 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#127 | kegel_mantel | uebung | T7_PI | Soll 628.3, mit π ≈ 3,14: 628 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#131 | kegel_mantel | uebung | T7_PI | Soll 754, mit π ≈ 3,14: 753.6 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#133 | kegel_mantel | uebung | T7_PI | Soll 549.8, mit π ≈ 3,14: 549.5 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#139 | kegel_mantel | uebung | T7_PI | Soll 2261.9, mit π ≈ 3,14: 2260.8 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#141 | kegel_mantel | uebung | T7_PI | Soll 1822.1, mit π ≈ 3,14: 1821.2 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#143 | kegel_mantel | uebung | T7_PI | Soll 703.7, mit π ≈ 3,14: 703.4 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#145 | kegel_mantel | uebung | T7_PI | Soll 1885, mit π ≈ 3,14: 1884 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#155 | kegel_mantel | test | T7_PI | Soll 816.8, mit π ≈ 3,14: 816.4 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#156 | kegel_mantel | korrektur | T7_PI | Soll 3298.7, mit π ≈ 3,14: 3297 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#157 | kegel_mantel | korrektur | T7_PI | Soll 1960.4, mit π ≈ 3,14: 1959.4 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#158 | kegel_mantel | korrektur | T7_PI | Soll 490.1, mit π ≈ 3,14: 489.8 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#159 | kegel_mantel | sicherung | T7_PI | Soll 2714.3, mit π ≈ 3,14: 2713 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#160 | kegel_mantel | sicherung | T7_PI | Soll 1570.8, mit π ≈ 3,14: 1570 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#163 | kegel_mantel | sicherung | T7_PI | Soll 1913.2, mit π ≈ 3,14: 1912.3 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#164 | kegel_mantel | sicherung | T7_PI | Soll 1696.5, mit π ≈ 3,14: 1695.6 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#170 | kugel | uebung | T7_PI | Soll 26521.8, mit π ≈ 3,14: 26508.4 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#171 | kugel | uebung | T7_PI | Soll 254.5, mit π ≈ 3,14: 254.3 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#172 | kugel | uebung | T7_PI | Soll 33510.3, mit π ≈ 3,14: 33493.3 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#174 | kugel | uebung | T7_PI | Soll 523.6, mit π ≈ 3,14: 523.3 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#176 | kugel | uebung | T7_PI | Soll 5575.3, mit π ≈ 3,14: 5572.5 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#178 | kugel | uebung | T7_PI | Soll 4188.8, mit π ≈ 3,14: 4186.7 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#179 | kugel | uebung | T7_PI | Soll 1017.9, mit π ≈ 3,14: 1017.4 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#180 | kugel | uebung | T7_PI | Soll 3053.6, mit π ≈ 3,14: 3052.1 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#182 | kugel | uebung | T7_PI | Soll 2123.7, mit π ≈ 3,14: 2122.6 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#183 | kugel | uebung | T7_PI | Soll 1520.5, mit π ≈ 3,14: 1519.8 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#185 | kugel | uebung | T7_PI | Soll 4188.8, mit π ≈ 3,14: 4186.7 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#198 | kugel | korrektur | T7_PI | Soll 1809.6, mit π ≈ 3,14: 1808.6 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#199 | kugel | korrektur | T7_PI | Soll 4300.8, mit π ≈ 3,14: 4298.7 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#200 | kugel | korrektur | T7_PI | Soll 2144.7, mit π ≈ 3,14: 2143.6 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#201 | kugel | sicherung | T7_PI | Soll 113097, mit π ≈ 3,14: 113040 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#202 | kugel | sicherung | T7_PI | Soll 380.1, mit π ≈ 3,14: 379.9 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#203 | kugel | sicherung | T7_PI | Soll 5575.3, mit π ≈ 3,14: 5572.5 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#204 | kugel | sicherung | T7_PI | Soll 5026.5, mit π ≈ 3,14: 5024 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#213 | sachkontext | uebung | T7_PI | Soll 50.27, mit π ≈ 3,14: 50.24 (c mit 3,14); Toleranz 0.01; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#217 | sachkontext | uebung | T7_PI | Soll 78.54, mit π ≈ 3,14: 78.5 (c mit 3,14); Toleranz 0.01; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#221 | sachkontext | uebung | T7_PI | Soll 53.01, mit π ≈ 3,14: 52.99 (c mit 3,14); Toleranz 0.01; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#222 | sachkontext | uebung | T7_PI | Soll 4779.4, mit π ≈ 3,14: 4777 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#223 | sachkontext | uebung | T7_PI | Soll 91.63, mit π ≈ 3,14: 91.58 (c mit 3,14); Toleranz 0.01; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#84 | kegel_volumen | uebung | T7_PI | Soll 1151.9, mit π ≈ 3,14: 1151.3 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#86 | kegel_volumen | uebung | T7_PI | Soll 508.9, mit π ≈ 3,14: 508.7 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#88 | kegel_volumen | uebung | T7_PI | Soll 1393.8, mit π ≈ 3,14: 1393.1 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#93 | kegel_volumen | uebung | T7_PI | Soll 974.9, mit π ≈ 3,14: 974.4 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#97 | kegel_volumen | uebung | T7_PI | Soll 763.4, mit π ≈ 3,14: 763 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#98 | kegel_volumen | uebung | T7_PI | Soll 1206.4, mit π ≈ 3,14: 1205.8 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |
| T:raum.pyramide_kegel_kugel#99 | kegel_volumen | uebung | T7_PI | Soll 2407.5, mit π ≈ 3,14: 2406.3 (c mit 3,14); Toleranz 0.1; Text sagt: nichts |

## Regel 5 – Term-Eingabe nicht lesbar (T5_TERM), nach Schablone

Die App zeigt für diese Schablonen das freie Term-Feld (lernIstTermVorlage in lernen.js); der richtig getippte Term ergibt mit lernTermWerte nicht die Sollwerte, die Aufgabe ist so nicht lösbar.

| Schablone (Ziffern → #) | Ergebnis der App | Aufgaben | Beispiel |
|---|---|---|---|
| x³ + □x² + □x + □ | andere Zahl der Werte/andere Werte | 18 | T:funktionen.ganzrational#43, T:funktionen.ganzrational#45, T:funktionen.ganzrational#46 … |
| □ und □ | lesen | 16 | T:bruch.brueche#502, T:daten.standardabweichung#105, T:daten.standardabweichung#47 … |
| □ cm und □ cm | lesen | 8 | T:daten.darstellen#238, T:geometrie.ortslinien#118, T:geometrie.ortslinien#120 … |
| x² + □x + □ | andere Zahl der Werte/andere Werte | 8 | T:funktionen.ganzrational#49, T:funktionen.ganzrational#50, T:funktionen.ganzrational#51 … |
| (x + □)² | klammer | 8 | T:terme.quadratische_extreme#13, T:terme.quadratische_extreme#21, T:terme.quadratische_extreme#23 … |
| □ h □ min | lesen | 6 | T:groessen.einheiten#129, T:groessen.einheiten#135, T:groessen.einheiten#141 … |
| □(x − □) | andere Zahl der Werte/andere Werte | 5 | T:terme.aufstellen#48, T:terme.aufstellen#50, T:terme.aufstellen#66 … |
| □ kg □ g | lesen | 4 | T:groessen.einheiten#176, T:groessen.einheiten#182, T:groessen.einheiten#87 … |
| □ min bis □ min | lesen | 3 | T:daten.normalverteilung#34, T:daten.normalverteilung#42, T:daten.normalverteilung#59 |
| □ g bis □ g | lesen | 3 | T:daten.normalverteilung#41, T:daten.normalverteilung#60, T:daten.normalverteilung#63 |
| □(x − □)² + □ | klammer | 3 | T:funktionen.quadratisch#18, T:funktionen.quadratisch#19, T:funktionen.quadratisch#29 |
| □ min □ s | lesen | 3 | T:groessen.einheiten#128, T:groessen.einheiten#132, T:groessen.einheiten#158 |
| □ h bis □ h | lesen | 2 | T:daten.normalverteilung#43, T:daten.normalverteilung#62 |
| (x − □)(x − □)(x − □) | lesen | 2 | T:funktionen.ganzrational#64, T:funktionen.ganzrational#66 |
| □ m □ cm | lesen | 2 | T:groessen.einheiten#168, T:groessen.einheiten#43 |
| □ cm □ mm | lesen | 2 | T:groessen.einheiten#45, T:groessen.einheiten#48 |
| □ km □ m | lesen | 2 | T:groessen.einheiten#170, X:5-roemerstrasse:b |
| □(x + □) | andere Zahl der Werte/andere Werte | 2 | T:terme.aufstellen#57, T:terme.aufstellen#65 |
| □-mal u und □-mal w | lesen | 1 | T:abbildungen.kongruenz#187 |
| □ cm bis □ cm | lesen | 1 | T:daten.normalverteilung#38 |
| □ bis □ | lesen | 1 | T:daten.normalverteilung#50 |
| □ ml bis □ ml | lesen | 1 | T:daten.normalverteilung#55 |
| x(x + □)(x − □) | lesen | 1 | T:funktionen.ganzrational#71 |
| □ oder □ | lesen | 1 | T:gleichungen.potenz#201 |
| □ dm □ mm | lesen | 1 | T:groessen.einheiten#51 |
| □ cm² □ mm² | lesen | 1 | T:messen.flaechen#89 |
| □ a □ m² | lesen | 1 | T:messen.flaechen#93 |
| □ dm² □ cm² | lesen | 1 | T:messen.flaechen#98 |
| (x + □)(x − □) | lesen | 1 | T:terme.aufstellen#167 |
| □x − □ | andere Zahl der Werte/andere Werte | 1 | T:terme.bruchterme#131 |
| x(□x + □) | andere Zahl der Werte/andere Werte | 1 | T:terme.umformen#180 |
| □ m bis □ m | lesen | 1 | T:zahlen.wurzeln_basis#145 |

