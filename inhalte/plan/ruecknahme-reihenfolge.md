# Rücknahme-Reihenfolge am Stand der echten Datenbank (11.12.2026)

Stand (nur per SELECT gelesen, in `tools/tests/ruecknahme_live_stand.json`): NP-RUNDE, EINST-ERLASS, EINST-WDH2 Fassung 3, EINST-NP Teil A und B sind eingespielt. 68 Katalogzeilen, 24 schreibbar.
Alle Fingerabdrücke, die die Rücknahme-Dateien prüfen, stimmen mit dem Nachbau überein (Funktionstexte, Auslöser-Definitionen, 68 Katalogzeilen, Regelwerte). Test: `python3 -I tools/tests/ruecknahme_kette.py` (52 Prüfungen mit den alten Dateien, 56 mit `RUE=v2`, 56 mit `RUE=v3`; Negativtests v3: `tools/tests/rueck_v3_test.py`, 36 Prüfungen).
Nichts davon wurde in der echten Datenbank ausgeführt.

## Reihenfolge (jede Datei zweimal laufen lassen: Zweitlauf meldet „nichts zu tun“)

| Nr | Datei | md5 | Was verloren geht / bleibt |
|---|---|---|---|
| 0 | `einst_texte_b5_ruecknahme.sql` (nur, falls das Text-Paket eingespielt wurde; Fassung nach Gegenprüfung 1712: bricht ab, wenn die drei Zeilen nicht EXAKT der Neu-Fingerabdruck des Pakets sind) | 1004369e57e71865e5493a9a40aebc61 | Zusatzsatz und „wirkt nicht mehr“-Texte weg (die gespeicherten Alt-Texte werden wörtlich eingesetzt). Revision bleibt. |
| 1 | `einst_np_ruecknahme.sql` (EINST-NP B) | 6e7973aa5f004c43ce52c485742c778c | Katalogzeile `cockpit_np_runde_max` gelöscht; die drei Nachprüf-Zeilen wieder Stufe 3, gesperrt, alte Bereiche und Texte. Geänderte Werte in `schule.regel` bleiben stehen. |
| 2 | **`einst_np_werte_ruecknahme_v3.sql`** (EINST-NP A; maßgeblich; v3: fehlende Hülle = Abbruch, Sicherungsstand np0/np_runde_ab per md5) | 037e11655a812f6a40c64e11c01cd687 | (v2 130972ed399fa13184449d4f21ffa245 und alte 43e7b74d… nicht mehr verwenden)  Auslöser `np_werte_festhalten` weg; **festgehaltene Nachprüf-Werte (np_anzahl, np_richtig, np_lerntage) werden geleert**; Spalten bleiben. Nachprüfungen rechnen wieder mit den heutigen Regelwerten. |
| 3 | `einst_wdh2_ruecknahme.sql` (EINST-WDH2) | 21f5315c239a36008b21f5f582832cc8 | `karte_buchen` wieder alt (fester zweiter Fehler in Folge), Katalogzeile `wdh_fehler_bis_offen` gelöscht (Wert 2 in `schule.regel` ebenfalls, wenn er 2 ist). Schon vorhandene Fehlerzähler 2 oder 3 bleiben. |
| 4 | **`np_runde_ruecknahme_v3.sql`** (NP-RUNDE; maßgeblich; v3 vergleicht alle fünf *_np0 und die drei neuen Funktionen per md5, Auslöser muss hängen) | 3abfea02be038fa1b5f5c7c69be096f5 | (v2 e1b43ec18dbe0409dea1472d16da3683 nicht mehr verwenden)  Die fünf Hüllen wieder die Originale, Auslöser und neue Funktionen weg, Regeln `cockpit_np_runde`, `_max`, `_ab` gelöscht, **offene Nachprüf-Fragen der Runden gelöscht** (Rundenziel korrigiert), **Frist 7 wird 10, nur wenn der Wert genau 7 ist**. |
| 5 | `einst_erlass_ruecknahme_v2.sql` (EINST-ERLASS, relative Zählung) oder die alte `einst_erlass_ruecknahme.sql` (172e816eb55b496e33ca000b5c34a480; nur mit 66 Zeilen / 17 schreibbar) | 2057cc8f9ba9e8c6a0337c03d1e57fad | Die zwei Erlass-Zeilen wieder gesperrt mit alten Texten. **Die geänderten Erlass-Werte (heute 1 und 0) bleiben stehen und wirken weiter.** |

Danach wieder ein: ERLASS, WDH2, NP-RUNDE, A, B (ERLASS muss vor WDH2 und B kommen, solange die alte starre Zählung gilt; NP-RUNDE vor A).

## Wo eine Rücknahme am heutigen echten Stand abbrechen würde

- A vor B: Abbruch „zuerst Teil B zurücknehmen“ (Absicht, nichts geändert).
- NP-RUNDE vor B: Abbruch „EINST-NP ist eingespielt“ (Absicht). NP-RUNDE nach B, aber vor A: Abbruch „nicht im NP-RUNDE-Stand“, weil `cockpit_nachpruefung` noch A ist.
- **ERLASS (alte Datei) vor B und WDH2: Abbruch** (starre Zählung 66/17, heute 68/24). Dauerhaft blockiert die alte Datei jede Lage mit zusätzlicher Katalogzeile (auch eine künftige). Sie geht erst, wenn B und WDH2 zurück sind (dann ist NP-RUNDE egal: NP-RUNDE legt keine Katalogzeilen an). **v2 läuft in jeder Lage.**
- WDH2 und B gehen jeweils auch einzeln zuerst (nichts hängt voneinander ab, B ist nur an A gebunden).
- Das Text-Paket (`einst_texte_b5`) verändert die Erlass-Zeilen: solange es drin ist, brechen die Rücknahmen von WDH2 und ERLASS ab (Fingerabdruck der Erlass-Zeilen). Darum Nr 0 zuerst.
- Zweitlauf: alle außer der alten NP-RUNDE-Datei melden „nichts zu tun“.
- Gefunden: keine Rücknahme blockiert etwas dauerhaft, außer der alten ERLASS-Datei bei fremden Katalogzeilen. Auslöser regel_einst_revision wird von keiner Rücknahme geprüft.


## Stand nach Gegenprüfung 1712 (12.12.2026)
- Maßgeblich: ERLASS v2 (unverändert, JA), A v3, NP-RUNDE v3, Text-Paket (Einspielen/Probe/Rücknahme neu, exakte Fingerabdrücke). Nichts davon eingespielt.
- Text-Paket: Einspielen nur bei Fingerabdruck alt 0d4f77467cbcae61d688c4d43f4f7955 (live am 12.12.2026 erneut per SELECT bestätigt), Zweitlauf und Rücknahme nur bei exaktem Neu-Fingerabdruck 1de06f6a1ea5b1be060ff9f13c79ab2c.
