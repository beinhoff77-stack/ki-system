# Bericht band1_wortschatz_v4.json

Erzeugt mit /home/claude/skripte/b1w/bau_v4.py (python3 -I). Eingaben nur gelesen.

## Zahl je Art je Lektion
| Lekt. | Seite | gesamt | lernwort | wendung | kasten_stammform | wortangabe_lektuere | unsicher |
|---|---|---|---|---|---|---|---|
| 1 | 150 | 27 | 27 | 0 | 0 | 0 | 0 |
| 2 | 151 | 25 | 23 | 2 | 0 | 0 | 0 |
| 3 | 152 | 23 | 22 | 1 | 0 | 0 | 0 |
| 4 | 153 | 26 | 24 | 2 | 0 | 0 | 0 |
| 5 | 154 | 24 | 23 | 1 | 0 | 0 | 0 |
| 6 | 156 | 26 | 20 | 6 | 0 | 0 | 0 |
| 7 | 157 | 25 | 23 | 2 | 0 | 0 | 0 |
| 8 | 158 | 30 | 21 | 9 | 0 | 0 | 0 |
| 9 | 159 | 30 | 26 | 4 | 0 | 0 | 0 |
| 10 | 160 | 28 | 23 | 5 | 0 | 0 | 0 |
| 11 | 162 | 28 | 21 | 7 | 0 | 0 | 0 |
| 12 | 163 | 27 | 18 | 9 | 0 | 0 | 0 |
| 13 | 164 | 33 | 18 | 6 | 9 | 0 | 0 |
| 14 | 165 | 30 | 21 | 5 | 4 | 0 | 0 |
| 15 | 166 | 38 | 18 | 2 | 18 | 0 | 0 |
| 16 | 168 | 23 | 18 | 0 | 5 | 0 | 0 |
| 17 | 169 | 19 | 14 | 1 | 4 | 0 | 0 |
| 18 | 170 | 24 | 17 | 1 | 6 | 0 | 0 |
| 19 | 171 | 26 | 19 | 2 | 5 | 0 | 0 |
| 20 | 172 | 26 | 17 | 4 | 5 | 0 | 0 |
| 21 | 173 | 23 | 18 | 3 | 2 | 0 | 0 |
| 22 | 175 | 23 | 9 | 12 | 2 | 0 | 0 |
| 23 | 176 | 17 | 10 | 5 | 2 | 0 | 0 |
| 24 | 176 | 9 | 6 | 2 | 1 | 0 | 0 |
| 25 | – | 9 | 0 | 0 | 0 | 9 | 0 |
| Summe | | 619 | 456 | 91 | 63 | 9 | 0 |

## Unsicher
0 unsichere Zuordnungen; alle 610 Einträge von L1-24 wurden gegen B zugeordnet, kein B-Teil blieb übrig.
Kein Längenzeichen-Fall ging über Ähnlichkeit: alle Treffer sind nach Entfernen von Makron/Breve gleich. Einzige Normalisierung außer Längenzeichen: Auslassungszeichen "…" (v3) = "..." (B) in L8 Nr. 20 (nōn sōlum …, sed etiam …).

## Prüfung v3 gegen v4
latein, deutsch (und deutsch_herkunft) aller 619 Einträge sind byte-gleich zu v3 (Vergleich der UTF-8-Bytes, gleiche Reihenfolge und Anzahl je Lektion).

## Regeln und Hinweise
- Wendung: B-Eintrag mit Markierung "eingerückt (Wendung)" oder Teil nach Zeilenumbruch mit Einrückung (\n + Leerzeichen). Zeilenumbrüche ohne Einrückung in B (z. B. comprehendere, comprehendō,\ncomprehendī) sind reine Umbrüche, keine Wendung.
- Bei zerlegten B-Einträgen (Stichwort + Wendung) stehen zusatz, markierung und randverweis nur beim Stichwort; die Wendung hat sie leer.
- randverweis aus "Seitenverweis/Randverweis S.xx" der B-Markierung; markierung = B-Text unverändert.
- gehoert_zu_pos = pos (Reihenfolge v3) des vorangehenden Nicht-Wendungs-Eintrags.
- OFFEN, gehoert_zu_pos = null: L22 pos 18-23 (nūllo modō, meī -ōrum m (Pl.), et … et …, ex eō tempore, dē vītā dēcēdere, in mentem venīre). B kennzeichnet sie "kursiv, ohne fettes Stichwort"; ein Stichwort ist nicht ableitbar. art = wendung.
- L25 (9 Einträge): nicht in B; art = wortangabe_lektuere, zusatz/markierung/randverweis leer, abgleich "eindeutig" (kein Abgleich möglich, v3 ist alleinige Quelle), seite = null (nicht bekannt).
- Auffällig, nicht geändert: L23 "lacrimās tenēre" steht in B unter iūrāre (nicht unter tenēre) und ist deshalb dort zugeordnet; in v3 steht "nūllo modō" (L22) ohne Makron.
