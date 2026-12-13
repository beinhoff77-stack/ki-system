# Einordnung der 219 offenen Verben (Stand 13.12.2026)

Quellen: `stammformen_luecke.json` (einzelfaelle mit Status ungleich geschlossen), `bestand/lemmata.json` (erste Einfuehrung, Stammformen), `bestand/lernziele.json` (Schritte Perfekt / PPP / Deponentien). Skripte: `/home/claude/skripte/stammformen_luecke/` (einordnung.py, gegenprobe.py, zusammen.py, ausgabe.py). Die volle Liste steht in `stammformen_einordnung.json`.

## 1. Gruppen nach Infinitiv (Fakt, gezaehlt)

| Gruppe | nur PPP fehlt | beides fehlt | gesamt |
|---|---|---|---|
| -āre | 4 | 102 | 106 |
| -īre | 0 | 9 | 9 |
| -ēre | 7 | 21 | 28 |
| -ere (ohne Länge im Bestand, 15 davon) | 22 | 2 | 24 |
| Deponens -ārī | 13 | 0 | 13 |
| Deponens -ērī/-erī | 9 | 1 | 10 |
| Deponens -ī | 14 | 0 | 14 |
| Deponens -īrī | 2 | 0 | 2 |
| sonstige (esse, posse, velle, nōlle, mālle, meminisse, ōdisse, Komposita) | 13 | 0 | 13 |
| **Summe** | **84** | **135** | **219** |

## 2. Lektionen (Fakt)

- Perfekt als Grammatikschritt: B1 L13 (G-B1-L13-G1F, S. 208). Perfektstamm der Deponentien: B3 L58 (G-B3-L58-G2F, S. 152).
- PPP als Grammatikschritt: B2 L30 (G-B2-L30-G1F, S. 198). PPP der Deponentien: B3 L59 (G-B3-L59-G2F, S. 153).
- Vor der Perfekt-Einfuehrung gelernt: **48 von 219** (-āre 28, -ēre 9, -ere 5, sonstige 4, -īre 2, Deponentien 0).
- Vor der PPP-Einfuehrung gelernt: **94 von 219** (-āre 44, -ēre 16, -ere 12, -īre 5, sonstige 7, Deponens -ārī 6, Deponens -ērī 4).

## 3. Gegenprobe am Bestand (Fakt, gezaehlt; Länge ignoriert)

- -āre mit Perfekt im Bestand (11): -āvī 1 (vocāre), uebrige andere (dedī, stetī, -stitī, iūvī, cubuī, secuī, circumdedī, -ī).
- -āre mit PPP im Bestand (7): -ātum 3 (vocātum, datum, circumdatum), -ītum 1 (cubitum), sonst 3 (iūtum, sectum, u. a.).
- -īre mit Perfekt im Bestand (24): -īvī 2 (audīvī, sepelīvī), -iī 11 (Komposita von īre), sonst 11 (venīre vēnī, sentīre sēnsī, aperīre aperuī u. a.).
- -īre mit PPP im Bestand (24): -ītum 12 (davon 11 Komposita von īre), sonst 12.
- Ausnahmen-Liste: `gegenprobe.ausnahmen_are` und `gegenprobe.ausnahmen_ire` in der JSON.

## 4. Ableitung (nicht gezaehlt, Einschaetzung)

- Die Vermutung "regulaer -āvī/-ātum bzw. -īvī/-ītum" trifft im Bestand kaum zu. Bei den -āre-Verben mit Perfekt nur 1 von 11, bei den -īre-Verben nur 2 von 24.
- Regel-Hypothese vertretbar, aber nur mit Einzelpruefung: **115** (-āre 106, -īre 9). Der Befund stuetzt sie nicht.
- Sicher nicht per Regel (-ēre, -ere, sonstige, Deponentien): **104**. Diese Liste (Kennung, Nennform, Lektion) steht in `liste_nicht_per_regel`. Deponens -ārī (13) und -ērī (10) koennten als Analogie zu -āre gelten; hier nicht mitgezaehlt.

## 5. Zweifel

- 15 Nennformen im Bestand ohne Laengenzeichen auf -ere (z. B. fugere, cadere, sapere). Ob kurz oder -ēre, ist aus dem Bestand nicht ablesbar.
- Lektion = erstes Auftreten als Lernwort in lemmata.json. Die Fundstellen der Grammatik kommen aus Titelsuche in lernziele.json; eine Inhaltspruefung der Schritte habe ich nicht gemacht.
- Keine lateinischen Formen ergaenzt; alle Formen sind aus dem Bestand uebernommen.
