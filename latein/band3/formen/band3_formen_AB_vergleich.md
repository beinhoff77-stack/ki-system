# Vergleich Abschrift A / B – Adeamus Band 3, Formentabellen S.176–197

Skripte: /home/claude/skripte/band3_AB_vergleich.py (Ergebnisdaten: /home/claude/skripte/band3_AB_ergebnis.json). Konsens: /home/claude/ergebnisse/band3_formen_buch_konsens.json

Verglichen wurde nur das Feld "tabellen" (A: 38 Tabellen, B: 39 Tabellen); "stammformen" aus A ist nicht Teil des Vergleichs. Normalisierung: Unicode NFC, Leerzeichen und Zeilenumbrüche vereinheitlicht, "..." gleich "…". Zuordnung je Seite per Sequenzabgleich (difflib) der Inhaltszellen in Lesereihenfolge, nicht über Titel.

Inhaltszellen: alle lateinischen Formen und deutschen Einträge. Nicht gezählt: Zeilenbezeichnungen, Spaltenköpfe, Musterwort, hinweis/fussnoten, Gruppenüberschriften (z. B. "temporal"), die Bezeichnungsspalten der rechten Blöcke (S.192 beide Fassungen, S.193–197 in B) bzw. linken/rechten Bezeichnungen in A (S.192). Als Inhalt gezählt: bei Präpositionen (S.183/184) das Stichwort (in A erste Zelle, in B die Zeilenbezeichnung), bei S.187 das einleitende Wort (Zeilenbezeichnung in beiden). Zellen mit Lateinisch+Deutsch (S.178 Personal-/Possessivpronomina: A "ego | ich", B "ego\nich") sind in zwei Zellen geteilt; deshalb ist die Zahl dort höher als die Zahl der Tabellenfelder.

## Zahlen je Seite

| Seite | Zellen A | Zellen B | übereinstimmend | abweichend |
|---|---|---|---|---|
| 176 | 190 | 190 | 190 | 0 |
| 177 | 150 | 150 | 148 | 2 |
| 178 | 166 | 166 | 166 | 0 |
| 179 | 165 | 165 | 165 | 0 |
| 180 | 150 | 150 | 150 | 0 |
| 181 | 59 | 59 | 59 | 0 |
| 182 | 160 | 160 | 160 | 0 |
| 183 | 114 | 114 | 114 | 0 |
| 184 | 72 | 72 | 72 | 0 |
| 185 | 40 | 40 | 39 | 1 |
| 186 | 36 | 36 | 36 | 0 |
| 187 | 78 | 78 | 78 | 0 |
| 188 | 136 | 136 | 136 | 0 |
| 189 | 128 | 128 | 128 | 0 |
| 190 | 170 | 170 | 170 | 0 |
| 191 | 155 | 155 | 155 | 0 |
| 192 | 80 | 80 | 80 | 0 |
| 193 | 132 | 132 | 132 | 0 |
| 194 | 204 | 204 | 204 | 0 |
| 195 | 66 | 66 | 66 | 0 |
| 196 | 136 | 136 | 136 | 0 |
| 197 | 66 | 66 | 65 | 1 |
| **gesamt** | **2653** | **2653** | **2649** | **4** |

Leere Zellen und "–" zählen als Zelle (S.193–197 Imperativ-Zeilen rechts), sie stimmen in beiden Fassungen überein.

## Abweichungen (sortiert nach Seite)

| Nr. | Seite | Tabelle | Zeile | Spalte | Fassung A | Fassung B | Art | Einschätzung |
|---|---|---|---|---|---|---|---|---|
| 1 | 177 | Tabellen: Adjektive – 2.1 Positiv – kons. Dekl. (Fortsetzung) | Dat. Sg. | ācer m | ācr-ī | ācr-is | Buchstabe | Dat. Sg. von ācer: -ī (A) ist die erwartete Form, B ("ācr-is") vermutlich Abschreibfehler (Gen.-Form); am Buchbild prüfen |
| 2 | 177 | Tabellen: Adjektive – 2.1 Positiv – kons. Dekl. (Fortsetzung) | Dat. Sg. | ācer f | ācr-ī | ācr-is | Buchstabe | Dat. Sg. von ācer: -ī (A) ist die erwartete Form, B ("ācr-is") vermutlich Abschreibfehler (Gen.-Form); am Buchbild prüfen |
| 3 | 185 | 8 Subjunktionen – 8.1 Subjunktionen mit Indikativ | temporal | Deutsch | während (Übs. gleichzeitig zur übergeordneten Handlung | während (Übs. gleichzeitig zur übergeordneten Handlung) | deutsche Bedeutung (Satzzeichen) | Schlussklammer fehlt in A (Klammer öffnet "(Übs. …"); B vermutlich richtig |
| 4 | 197 | 11.3.5 fierī – „gemacht werden, werden; enstehen, geschehen“ | Präs. | Perf. – 3. Sg. | Form links | fi-t | fī-t | Längenzeichen | fīt hat langes ī; B vermutlich richtig, A ohne Längenzeichen; am Buchbild prüfen |

Arten: Buchstabe 2 (beide S.177, Dat. Sg. ācer m und ācer f), Satzzeichen (deutsche Bedeutung) 1 (S.185), Längenzeichen 1 (S.197). Fehlt in A / fehlt in B: 0.

## Strukturunterschiede (nicht als Abweichung gezählt)

- Tabellenaufteilung S.176: A fasst konsonantische Deklination und Ausnahmen (domus, vīs) in einer Tabelle mit 7 Spalten zusammen, B trennt sie in zwei Tabellen (5 und 2 Spalten); daher 39 statt 38 Tabellen. Für den Abgleich wurden die B-Tabellen zeilenweise vereinigt.
- S.181: A führt "Wörter wie nūllus" mit Titel-Präfix "Pronomina, Numeralia" (Musterwort = Einleitungssatz), B mit eigener Überschrift und Musterwort nūllus. Inhalt gleich.
- Titel: A mit Kapitelpräfix ("Tabellen: …", Gliederung mit " – "), B mit " / "; A-Titel und B-Titel zum Teil nur Seitenzusammenfassungen.
- Spaltenköpfe: B ergänzt Genus/Bedeutung ("ācer f (ācris)", "hic f (haec)", "illa f", "ista f", "ea f", "id n", "pulchra f" statt A "ācer f", "hic f", "ille f", "iste f", "is f", "is n", "pulcher f"), Reihenfolge der Zusätze bei Indefinitpronomina (A "aliquis m (subst.)", B "aliquis (subst.) m"); Spalten Deutsch/Latein bei S.177 und S.183 als "(Latein)/(Deutsch)" (B) statt "Bedeutung Positiv" (A); S.182 Zahlzeichen "(römisch)/(arabisch)" (B).
- Zeilenbezeichnungen: A "Perf. – 1. Sg.", B "Perf. 1. Sg."; S.182 A Nummern 1–40, B römische Zahlen; bei zweiblöckigen Tabellen (S.193–197) A "Präs. | Perf. – 1. Sg." in einer Bezeichnung, B linke Bezeichnung als Zeilenbezeichnung plus eigene Spalte "Bezeichnung (rechter Block)"; S.192 Deponentien: A hat zwei Bezeichnungsspalten in formen, B eine.
- Präpositionen S.183/184: A Spalte "Präposition" in formen und Gruppe als Zeilenbezeichnung, B Präposition als Zeilenbezeichnung und Gruppe in eigenem Feld. Konjunktionen/Subjunktionen: Gruppenname in A als bezeichnung, in B zusätzlich Feld "gruppe".
- Mehrzeilige Zellen: B trennt Latein und Deutsch durch "\n", A durch " | ". Auslassungszeichen: A "…", B "..." (30 Zellen, nur Schreibweise).
- Zusatzfelder: A "hinweis" (Hinweise zu verbundenen Zellen), B "fussnoten". Verbundene Zellen sind in beiden Fassungen je Spalte wiederholt, daher gleiche Zellenzahlen.
- Titel-Unterschied ohne Zellenbezug: S.197 Überschrift "enstehen" (A, zeichengetreu laut Buch) / "entstehen" (B); S.187 Stichwort "ne" in beiden Fassungen ohne Makron (A und B markieren es als unsicher, gemeint wohl nē). In den Zellen ist kein Unterschied.
