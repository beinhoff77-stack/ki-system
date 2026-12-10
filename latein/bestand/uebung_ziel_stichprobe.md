# Zweitprüfung der Übung-Ziel-Zuordnung (Stichprobe n=120)

Stand: 2026-12-10. Prüfer: unabhängiger Zweitprüfer im Blindverfahren. Geprüft wurde `uebung_ziel_zuordnung.json` (Stand 2026-12-09, 779 Übungen). Es wurde keine bestehende Datei verändert.

## Kurzfazit in Zahlen

- Stichprobe 120 Übungen (je Band 40; hoch 48, mittel 36, niedrig 36; 79 Lektionsübungen, 41 Zwischenübungen).
- Zielmengen **identisch**: 61 von 120 = 51 % (davon 25 mal beide ohne Ziel, 36 mal identische nicht leere Mengen).
- **Überlappend** (Schnittmenge nicht leer, aber verschieden): 42 = 35 %. **Disjunkt**: 4 = 3 %. **Einer von beiden ohne Ziel**: 13 = 11 %.
- Fähigkeit gleich: 100 von 120 = 83 %.
- Nach meiner Einordnung der 59 Abweichungen ist die **vorhandene Zuordnung in 4 von 120 Fällen wirklich falsch** (3 % (1-8 %)), meine eigene in 4 von 120 (3 %); 39 Abweichungen sind beides vertretbar, 8 wegen zu dünner Beschreibung nicht entscheidbar, 4 betreffen ein im Bestand fehlendes Ziel.
- Gewichtet auf alle 779 Übungen (Schichten Band x Sicherheit): identisch 45 %, identisch oder überlappend 90 %, disjunkt 5 %, einer ohne Ziel 5 %.
- Wichtigster Befund zur Stufe: In der gesamten Datei hat **jede der 113 Übungen mit Sicherheit „niedrig“ null Ziele**, und jede mit „hoch“ oder „mittel“ mindestens eines. „niedrig“ ist also kein Vertrauensmaß, sondern bedeutet „kein Ziel zugeordnet“.

## 1. Verfahren

1. Kopien von `uebungen.json`, `lernziele.json`, `uebung_ziel_zuordnung.json` nach `/home/claude/skripte/feinarbeit3/eingang/` (Arbeit nur mit den Kopien).
2. Geschichtete Stichprobe per Skript `s1_stichprobe.py` mit `random.seed(1112)`: je Band 16 hoch, 12 mittel, 12 niedrig (aus den nach Kennung sortierten Listen, `random.sample`). Keine Schicht war zu klein, kein Auffüllen nötig. Beide Übungsarten sind vertreten (Lektionsübungen 79, Zwischenübungen 41; je Band 13-14 Zwischenübungen). Die 107 Sach-/Textaufgaben der Datei `uebungen.json` sind in der Zuordnung nicht enthalten und waren nicht ziehbar.
3. `blind.json`: nur die Übungsbeschreibung (Kennung, Band, Lektion bzw. Abschnitt, Seite, Nr., Tätigkeit, Thema, Lösungsart, Art, Symbole) plus Liste der in Frage kommenden Ziele (Kennung, Art, Titel, Text). **Bewusst weggelassen**: die Felder `schritt_kandidaten` und `ziel_kandidaten` der Übungsdatei, weil sie die Randkennung bereits in Ziele auflösen. Das Symbol (z. B. „G2“) blieb als Beschreibung erhalten.
4. Obergrenze der Kandidaten: Lektionsübung = alle Ziele des Bandes bis zur eigenen Lektion. Zwischenübung = alle Ziele des Bandes bis zur höchsten im Abschnittstitel genannten Lektion; bei Teilbereichen („Lektionen 6-7: Üb. 1-4; 8-9: Üb. 5-7; 6-10: Üb. 8-16“) nach der Übungsnummer eingegrenzt; „Was weißt du über Italien?“ = bis L24. Kandidaten stammen nur aus demselben Band (Vorgabe). Folge: Wiederholungswörter aus früheren Bänden (z. B. animus, nondum, tum) haben in dieser Stichprobe kein Wortschatzziel.
5. Eigene Zuordnung (`meine_zuordnung.json`) von Hand, jede Beschreibung und die Zieltexte gelesen (Zieltexte komplett je Band durchgesehen; zur Lektionszugehörigkeit einzelner Wörter zusätzlich `woerter.json` nachgeschlagen, nicht die vorhandene Zuordnung). Gespeichert **vor** dem Vergleich. Alle von mir gewählten Ziele liegen im erlaubten Kandidatenkreis (per Skript geprüft).
6. Vergleich per Skript (`s4_vergleich.py`), Einzelfallprüfung aller 59 Abweichungen von Hand (`s6_einordnung.py`), Skriptprüfungen über alle 779 (`s5_alle.py`).
7. Grenzen: Ich war Zweitprüfer, aber nicht Wahrheit. Bei „beides vertretbar“ sind beide Seiten fachlich verteidigbar; die Einordnung ist mein Urteil auf Basis der Beschreibung, nicht des Buchs. Eine Randkennung habe ich als stärkeres Indiz gewertet als das Thema.

## 2. Ergebnisse des Vergleichs (Schritt 3)

### Gesamt

| Gruppe | n | identisch | überlappend | disjunkt | einer ohne Ziel | identisch+überl. | Fähigkeit gleich |
|---|---|---|---|---|---|---|---|
| alle 120 | 120 | 61 (51 %) | 42 | 4 | 13 | 86 % | 83 % |

### Je Band

| Gruppe | n | identisch | überlappend | disjunkt | einer ohne Ziel | identisch+überl. | Fähigkeit gleich |
|---|---|---|---|---|---|---|---|
| Band 1 | 40 | 15 (38 %) | 21 | 1 | 3 | 90 % | 80 % |
| Band 2 | 40 | 24 (60 %) | 12 | 2 | 2 | 90 % | 85 % |
| Band 3 | 40 | 22 (55 %) | 9 | 1 | 8 | 78 % | 85 % |

### Je Sicherheitsstufe der vorhandenen Zuordnung

| Gruppe | n | identisch | überlappend | disjunkt | einer ohne Ziel | identisch+überl. | Fähigkeit gleich |
|---|---|---|---|---|---|---|---|
| hoch | 48 | 22 (46 %) | 23 | 3 | 0 | 94 % | 81 % |
| mittel | 36 | 14 (39 %) | 19 | 1 | 2 | 92 % | 83 % |
| niedrig | 36 | 25 (69 %) | 0 | 0 | 11 | 69 % | 86 % |

### Je Band und Stufe

| Gruppe | n | identisch | überlappend | disjunkt | einer ohne Ziel | identisch+überl. | Fähigkeit gleich |
|---|---|---|---|---|---|---|---|
| B1 hoch | 16 | 4 (25 %) | 11 | 1 | 0 | 94 % | 81 % |
| B1 mittel | 12 | 2 (17 %) | 10 | 0 | 0 | 100 % | 67 % |
| B1 niedrig | 12 | 9 (75 %) | 0 | 0 | 3 | 75 % | 92 % |
| B2 hoch | 16 | 8 (50 %) | 6 | 2 | 0 | 88 % | 81 % |
| B2 mittel | 12 | 6 (50 %) | 6 | 0 | 0 | 100 % | 92 % |
| B2 niedrig | 12 | 10 (83 %) | 0 | 0 | 2 | 83 % | 83 % |
| B3 hoch | 16 | 10 (62 %) | 6 | 0 | 0 | 100 % | 81 % |
| B3 mittel | 12 | 6 (50 %) | 3 | 1 | 2 | 75 % | 92 % |
| B3 niedrig | 12 | 6 (50 %) | 0 | 0 | 6 | 50 % | 83 % |

### Je Quelle der vorhandenen Zuordnung

| Gruppe | n | identisch | überlappend | disjunkt | einer ohne Ziel | identisch+überl. | Fähigkeit gleich |
|---|---|---|---|---|---|---|---|
| fachlich | 103 | 51 (50 %) | 37 | 2 | 13 | 85 % | 84 % |
| randkennung | 17 | 10 (59 %) | 5 | 2 | 0 | 88 % | 76 % |

Hinweis: „randkennung“ kommt nur bei Stufe hoch vor (alle 208 Randkennung-Zuordnungen sind „hoch“); in der Stichprobe 17 Fälle. „fachlich“ umfasst alle übrigen.

### Je Übungsart (Lektionsübung / Zwischenübung)

| Gruppe | n | identisch | überlappend | disjunkt | einer ohne Ziel | identisch+überl. | Fähigkeit gleich |
|---|---|---|---|---|---|---|---|
| lektionsuebung | 79 | 44 (56 %) | 28 | 4 | 3 | 91 % | 84 % |
| zwischen_uebung | 41 | 17 (41 %) | 14 | 0 | 10 | 76 % | 83 % |

### Je vorhandener Fähigkeit

| Gruppe | n | identisch | überlappend | disjunkt | einer ohne Ziel | identisch+überl. | Fähigkeit gleich |
|---|---|---|---|---|---|---|---|
| form_bilden | 15 | 5 (33 %) | 10 | 0 | 0 | 100 % | 73 % |
| form_erkennen | 15 | 4 (27 %) | 10 | 0 | 1 | 93 % | 80 % |
| frei_schreiben_sprechen | 3 | 2 (67 %) | 1 | 0 | 0 | 100 % | 100 % |
| kultur_sachwissen | 4 | 4 (100 %) | 0 | 0 | 0 | 100 % | 100 % |
| methode_lernen | 1 | 0 (0 %) | 0 | 0 | 1 | 0 % | 0 % |
| satz_analysieren | 1 | 0 (0 %) | 1 | 0 | 0 | 100 % | 100 % |
| sonstiges | 1 | 1 (100 %) | 0 | 0 | 0 | 100 % | 100 % |
| sprachvergleich | 4 | 4 (100 %) | 0 | 0 | 0 | 100 % | 100 % |
| textverstaendnis | 8 | 8 (100 %) | 0 | 0 | 0 | 100 % | 100 % |
| uebersetzen_de_lat | 1 | 0 (0 %) | 1 | 0 | 0 | 100 % | 0 % |
| uebersetzen_lat_de | 41 | 15 (37 %) | 18 | 3 | 5 | 80 % | 88 % |
| wortbildung | 4 | 3 (75 %) | 0 | 0 | 1 | 75 % | 100 % |
| wortschatz_abrufen | 22 | 15 (68 %) | 1 | 1 | 5 | 73 % | 73 % |

Bei den Stufen „niedrig“ zählt „identisch“ fast nur beide leer: 25 der 36 sind „beide ohne Ziel“. Aussagekräftiger ist die Zeile „einer ohne Ziel“.

### Für die App relevanter: Vergleich auf Lektions- und Schrittebene

Bei den 82 Übungen, in denen beide Seiten mindestens ein Ziel nennen:

- gleiche Lektionsmenge: 69 (84 %); Lektionen überlappen mindestens in einer Lektion: 81 (99 %).
- gleiche Grammatikschritt-Menge: 47 (57 %); Schritte überlappen: 78 (95 %).
- Auf Zielebene: von 151 vorhandenen Zuordnungen findet sich 117 (77 %) auch bei mir; von meinen 193 Zuordnungen findet sich 117 (61 %) in der vorhandenen. Ich vergebe mehr Ziele je Übung (1.61 gegen 1.26).

## 3. Einordnung der 59 Abweichungen (Schritt 4)

Zusammenfassung: beides vertretbar: 39, Übungsbeschreibung zu dünn: 8, meine falsch: 4, vorhandene Zuordnung falsch: 4, Ziel fehlt im Bestand: 4.

| Stufe | n | vorhandene falsch | meine falsch | beides vertretbar | zu dünn | Ziel fehlt | identisch |
|---|---|---|---|---|---|---|---|
| hoch | 48 | 0 | 3 | 23 | 0 | 0 | 22 |
| mittel | 36 | 2 | 0 | 16 | 3 | 1 | 14 |
| niedrig | 36 | 2 | 1 | 0 | 5 | 3 | 25 |

Vollständige Liste (V = vorhandene Zuordnung, M = meine; Zielkennungen ohne Präfix „Z-B*-“; * = in V ein Ziel, das ich für überzogen halte, z. B. Bildungsziel bei reiner Erkennungsaufgabe):

| # | Übung | Stufe/Quelle | Aufgabe | V | M | Einordnung und Begründung |
|---|---|---|---|---|---|---|
| 1 | U-B1-L13-06 | hoch/randkennung | Verben ins Perfekt setzen und übersetzen | L13-G2F-1, L13-G2F-2 | L13-G1F-2, L13-G1F-3, L13-G2F-1 | **meine falsch**: Randkennung G2 (kons. Perfekt) lag vor; meine zusätzlichen G1-Ziele widersprechen ihr, die vorhandene Zuordnung folgt der Randkennung. |
| 2 | U-B1-L03-07 | hoch/fachlich | Unsinnige Sätze erkennen und durch Korrektur des Kasus sinnvoll machen | L03-G2F-2, L03-G2S-1 * | L03-G2F-1, L03-G2S-1, L03-G2S-2 | **beides vertretbar**: Beide treffen G2S-1; V ergänzt mehrdeutige Endungen (G2F-2, eher gestreckt), ich Akkusativbildung und Wortstellung. |
| 3 | U-B1-L12-05 | hoch/randkennung | Relativpronomina aus Aufgabe 4 mit Bezugswörtern in den Plural setzen | L12-G2F-1, L12-G2F-2 * | L12-G2F-1 | **beides vertretbar**: Beide haben G2F-1 (Plural des Relativpronomens); V zusätzlich mehrdeutiges quae (G2F-2), das die Übung nur am Rand berührt. |
| 4 | U-B1-L24-08 | hoch/fachlich | Aussagen den Sprechern zuordnen; Sätze übersetzen und auf Tempus achten | L24-G2S-1, L24-G2S-2 | L24-G2F-3, L24-G2S-1, L24-G2S-2 | **beides vertretbar**: Beide G2S-1/G2S-2; ich nehme das Übersetzungsziel G2F-3 dazu, nichts davon falsch. |
| 5 | U-B1-L02-05 | hoch/fachlich | Imperative in einer Wortliste finden und übersetzen | L02-G2F-2 | L02-G2F-1, L02-G2F-2 | **beides vertretbar**: V nennt nur Imperativ-übersetzen, ich zusätzlich Imperativbildung; Übung ist reine Erkennen-Aufgabe, V knapper aber richtig. |
| 6 | U-B1-L20-06 | hoch/randkennung | Götter und Menschen: Sätze übersetzen und auf Pronomina achten | L20-G3S-1, L20-G3S-2 | L20-G1S-2, L20-G2S-2 | **meine falsch**: Randkennung G3 verweist auf G3S (Reflexivität im AcI); ich habe nach dem Thema Possessiv/Reflexiv geraten und die Randkennung nicht ausgewertet. |
| 7 | U-B1-L03-05 | hoch/fachlich | Eigenen Lieblingslehrer-Satz mit Akkusativ-Objekt aus Kasten-Wörtern bilden | L03-G2F-1, L03-G2S-1 | L03-G2F-1, L03-G2S-1, L03-G2S-2 | **beides vertretbar**: Gleiche zwei Kernziele; ich nenne zusätzlich Wortstellung (G2S-2). |
| 8 | U-B1-Z119-16 | hoch/fachlich | Mit ire auf Irrfahrt: Bild aus Üb. 10 entsprechende Formen von ire bilden | L21-G1F-2, L21-G2F-2 | L21-G1F-2 | **beides vertretbar**: Beide G1F-2 (ire bilden); V nimmt zusätzlich die Perfektformen von ire, was die Beschreibung offen lässt. |
| 9 | U-B1-L08-05 | hoch/fachlich | Bezeichnungen für Dinge in den Ablativ setzen, damit Rufus im Versteck geholfen wird | L08-G1F-1, L08-G2S-1 * | L08-G1F-1 | **beides vertretbar**: Beide G1F-1; V ergänzt Funktion des Ablativs über die Frage (G2S-1), das die reine Bildeübung kaum trainiert. |
| 10 | U-B1-L24-04 | hoch/fachlich | Subjunktionen in Lücken ordnen und Text übersetzen | L24-G1S-2 | L24-G1S-1, L24-G1S-2 | **beides vertretbar**: Beide G1S-2; ich nehme die Sinnrichtungs-Erkennung G1S-1 dazu, V lässt sie weg. |
| 11 | U-B1-L05-02 | hoch/randkennung | Jedem Dieb passenden Freund im selben Kasus und Numerus zuordnen | L05-G1F-1, L05-W | L05-G1F-1, L05-G1F-2, L05-W | **beides vertretbar**: Beide G1F-1 und W; ich zusätzlich G1F-2 (mehrdeutiges -ēs), das bei Kasus/Numerus-Zuordnung mitgeübt wird. |
| 12 | U-B1-Z87-08 | hoch/fachlich | Mach es 'perfekt': (a) Perfektformen bilden und übersetzen; (b) Perfektbildungsart angeben; (c) | L15-G1F-1, L15-G2F-1, L15-G2F-2 | L15-G1F-1, L15-G1F-2, L15-G2F-2 | **beides vertretbar**: Alle sechs Perfektarten betroffen; V und ich wählen unterschiedliche Teilmengen der gleichen drei Perfektziele. |
| 13 | U-B1-Z35-13 | mittel/fachlich | Infinitive an die Formen von esse angleichen, dann umkehren | L01-G1F-2, L05-G2F-1 | L01-G1F-2, L02-G3F-1, L05-G2F-1 | **Übungsbeschreibung zu dünn**: Beschreibung („Infinitive an Formen von esse angleichen“) lässt offen, welche Ziele gemeint sind; beide teilen G1F-2 und G2F-1 von esse. |
| 14 | U-B1-L08-06 | mittel/fachlich | Text über den Täter übersetzen, Fragen zu den Freunden beantworten | L08-G1F-3, L08-G2S-2 | L08-G1F-3, L08-G1S-1, L08-G2S-2 | **beides vertretbar**: Beide G1F-3/G2S-2; ich nehme G1S-1 (Adverbiale) dazu. |
| 15 | U-B1-L02-07 | mittel/fachlich | Küchenstreit-Text übersetzen, Textveränderung bei anderem Subjekt angeben, Lücke ergänzen | L02-G1F-1, L02-G2F-2 * | L02-G2F-1, L02-G2F-2, L02-G3F-1 | **beides vertretbar**: Beide G2F-2; V nennt Vokativ (G1F-1), ich Imperativbildung und i-Konjugation, Text nicht bekannt. |
| 16 | U-B1-L11-10 | mittel/fachlich | Satzglieder bestimmen und Sätze übersetzen | L11-G1S-1, L11-G1S-2 | L11-G1F-2, L11-G1S-1, L11-G1S-2 | **beides vertretbar**: Beide G1S-1/G1S-2; ich ergänze Kongruenz G1F-2. |
| 17 | U-B1-L11-09 | mittel/fachlich | Aussagen übersetzen und im zweiten Teil jedes Satzes sinngemäß ergänzen | L11-G1F-3, L11-G1S-2 | L10-G1F-1, L11-G1F-2, L11-G1F-3 | **beides vertretbar**: Beide G1F-3; V G1S-2, ich G1F-2 und L10-G1F-1, Text nicht bekannt. |
| 18 | U-B1-Z61-13 | mittel/fachlich | Was ist erlaubt - wer darf was? Sätze bilden und vom Lernpartner übersetzen lassen | L06-G1S-1, L06-W | L06-G1S-1, L08-W | **vorhandene Zuordnung falsch**: licet gehört zum Wortschatz der L8 (woerter.json); V ordnet L06-W zu, das Wort steht dort nicht. |
| 19 | U-B1-L19-02 | mittel/fachlich | Buchstabenschlange in Adjektive zerlegen, Bedeutung angeben | L19-G1F-1 | L19-G1F-1, L19-W | **beides vertretbar**: Beide G1F-1; ich nehme den Wortschatz L19 dazu, V lässt ihn weg. |
| 20 | U-B1-L05-11 | mittel/fachlich | Kleine Szene mit vorgegebenen Wörtern lateinisch spielen | L05-G2F-1, L05-W * | L05-G1F-1, L05-W | **Übungsbeschreibung zu dünn**: Szene mit vorgegebenen Wörtern: außer W lässt sich kein bestimmtes Grammatikziel ableiten; V und ich raten unterschiedlich. |
| 21 | U-B1-L07-08 | mittel/fachlich | Fett gedruckte Formen bestimmen und übersetzen; Wortstellung erklären | L07-G1F-2, L07-G1S-1 | L07-G1F-2, L07-G1S-1, L07-G1S-2 | **beides vertretbar**: Beide G1F-2/G1S-1; ich ergänze Genitiv wiedergeben (G1S-2). |
| 22 | U-B1-Z61-03 | mittel/fachlich | Wer kann was? (a) Sinnvolle Sätze aus Bausteinen bilden und übersetzen; (b) Kasus der Substanti | L06-G1S-1, L06-G2F-1 | L06-G1S-1, L06-G2F-2, L07-G1S-1 | **beides vertretbar**: Beide G1S-1 plus posse-Ziel (V: G2F-1 Formen, ich: G2F-2 können); beides plausibel. |
| 23 | U-B1-L01-07 | niedrig/fachlich | Grammatische Fachbegriffe den deutschen Ausdrücken zuordnen | (kein Ziel) | L01-G1F-1, L01-G2F-1, L01-G3S-1 | **meine falsch**: Fachbegriffe-Zuordnung hat kein einzelnes Grammatikziel; V mit „kein Ziel“ trifft es besser, meine drei Ziele sind erfunden. |
| 24 | U-B1-Z87-12 | niedrig/fachlich | (a) Bedeutung vorgegebener Vokabeln nennen; (b) Wörter den Sinnrichtungen (Zeit, Ort, Grund, Ar | (kein Ziel) | L08-G1S-1 | **Ziel fehlt im Bestand**: Sinnrichtungen von Adverbien/Konjunktionen (Zeit, Ort, Grund) sind erst in L24 Ziel; im Abschnitt L11-15 gibt es dafür kein Ziel, V bleibt zu Recht leer. |
| 25 | U-B1-Z35-11 | niedrig/fachlich | Zu vorgegebenen Wörtern Gegensatzpaare bilden | (kein Ziel) | L01-W, L03-W, L05-W | **Übungsbeschreibung zu dünn**: Antonyme zu Wörtern der Lektionen 1-5, die Lektionen sind nicht erkennbar; „kein Ziel“ (V) und W-Ziele (ich) sind beide nur Näherung. |
| 26 | U-B2-L38-04 | hoch/randkennung | Sätze übersetzen und begründen, warum ut bzw. ne steht | L38-G2S-1, L38-G2S-2 | L38-G1S-1, L38-G1S-2 | **beides vertretbar**: Randkennung G2 (nē nach Fürchten) widerspricht dem Thema (final/konsekutiv, G1); V folgt der Randkennung, ich dem Thema. |
| 27 | U-B2-Z26-30-12 | hoch/fachlich | Zugrunde liegendes PPP nennen, Wort erklären (Relikt, Klausur, Mission) | L30-G1F-1, L30-G1F-2 * | L30-G1F-1 | **beides vertretbar**: Beide G1F-1; V ergänzt PPP bilden (G1F-2), das die Übung nicht verlangt. |
| 28 | U-B2-L43-03 | hoch/fachlich | Pythisches Kauderwelsch: Übersetzungen ins angemessene Deutsch bringen | L43-WHS-1, L43-WHS-2 | L32-G2S-2, L34-G2S-1, L43-WHS-2 | **beides vertretbar**: Beide WHS-2; V zusätzlich WHS-1, ich frühere PC-Ziele (L32/L34), Text nicht bekannt. |
| 29 | U-B2-L47-06 | hoch/fachlich | Caesar am Rubikon: Fragewörter auswählen und Sätze übersetzen | L47-G2S-1, L47-G2S-2 | L47-G1F-3, L47-G1S-2 | **beides vertretbar**: utrum/an/num sind Einleitungswörter indirekter Fragen (V: G2S), quid/quae Interrogativpronomen (ich: G1); beide Lesarten passen, V ist treffender. |
| 30 | U-B2-L31-03 | hoch/randkennung | Text über Baukunst in Poseidonia: Infinitive bestimmen und übersetzen | L31-G1F-1, L31-G1F-3 | L31-G1F-1, L31-G1F-3, L31-G1S-2 | **beides vertretbar**: Beide G1F-1/G1F-3; ich ergänze G1S-2. |
| 31 | U-B2-L27-08 | hoch/fachlich | Sätze mit Passiv und Urheberangabe übersetzen | L27-G1Sb-1, L27-G1Sb-2 | L27-G1F-3, L27-G1Sa-3, L27-G1Sb-2 | **beides vertretbar**: Beide G1Sb-2; V nimmt Urheber erkennen (G1Sb-1), ich Passiv wiedergeben; beides inhaltlich nah. |
| 32 | U-B2-Z45-50-03 | hoch/fachlich | Alexander im Eroberungsrausch: Sätze übersetzen | L45-G1S-2, L48-WH1S-2 | L37-GESCHAFFT-2, L38-G1S-2, L45-G1S-2 | **beides vertretbar**: Beide L45-G1S-2; ut/ne-Sätze, Rest nur Vermutung, Beschreibung dünn. |
| 33 | U-B2-Z26-30-14 | hoch/fachlich | Tarquinius im Exil: Sätze aus Ü3 ins Perfekt setzen | L30-G2F-2, L30-G2F-3 | L30-G1F-2, L30-G2F-2 | **beides vertretbar**: Beide G2F-2 (Perfekt Passiv bilden); V G2F-3, ich G1F-2 (PPP). |
| 34 | U-B2-L46-03 | mittel/fachlich | Formen von ire, iste und weiteren Pronomina sortieren | L41-G1F-1, L46-G1F-1 | L28-G2F-1, L46-G1F-1 | **Übungsbeschreibung zu dünn**: „weitere Pronomina“ nicht benannt: V nimmt idem (L41), ich ille (L28); beide teilen L46-G1F-1. |
| 35 | U-B2-L34-06 | mittel/fachlich | Claudia packt an: Text übersetzen | L34-G1S-2, L34-G2S-1 | L32-G2S-2, L34-G1S-2, L34-G2S-1 | **beides vertretbar**: Beide G1S-2/G2S-1; ich ergänze G2S-2 aus L32. |
| 36 | U-B2-L33-08 | mittel/fachlich | Cicero und das Grab des Archimedes: Text übersetzen | L33-G1S-2, L33-G2S-2 | L32-G2S-2, L33-G1S-2, L33-G2S-2 | **beides vertretbar**: Beide G1S-2/G2S-2; ich zusätzlich PC aus L32. |
| 37 | U-B2-Z45-50-08 | mittel/fachlich | Auf die Plätze! Caesarmörder machen sich bereit: Lücken sinnvoll ergänzen | L49-G2F-2, L49-W | L45-G1S-3, L49-G1F-3, L49-G2F-2 | **beides vertretbar**: Beide G2F-2 (Imperativ von ferre, Komposita); V Wortschatz L49, ich ut-Satz und Übersetzen. |
| 38 | U-B2-L42-06 | mittel/fachlich | Alles falsch! Übersetzung der Dative im Deutschen korrigieren | L42-G1S-2, L42-G2S-2 | L42-G1S-2, L42-G2S-2, L42-G3S-2 | **beides vertretbar**: Beide G1S-2/G2S-2; ich zusätzlich G3S-2. |
| 39 | U-B2-Z26-30-01 | mittel/fachlich | Wer tanzt aus der Reihe? Außenseiter begründen (a-c) | L26-GESCHAFFT-1 | L26-G1F-1, L26-G2F-1, L26-GESCHAFFT-1 | **beides vertretbar**: Beide GESCHAFFT-1 (Wiederholung L26-27); ich zusätzlich zwei Deklinationsziele. |
| 40 | U-B2-Z36-39-12 | niedrig/fachlich | a) Latein drin: fett gedruckte Elemente auf lateinischen Ursprung zurückführen; b) Wörter, die  | (kein Ziel) | L30-G1F-1 | **Ziel fehlt im Bestand**: Fremdwörter/Wortbildung hat im Band 2 kein eigenes Ziel; mein L30-G1F-1 (PPP) ist eine Näherung, V bleibt leer. |
| 41 | U-B2-Z40-42-01 | niedrig/fachlich | Wahrheit statt Mythos: Wörter aus dem Wortfeld Wissen/Erkennen auswählen | (kein Ziel) | L39-W, L40-W, L42-W | **vorhandene Zuordnung falsch**: Wortfeld Wissen/Erkennen besteht aus Lernwörtern (noscere L39, cernere L40, reperire L42); passende Wortschatzziele fehlen in V. |
| 42 | U-B3-Z55-58-08 | hoch/fachlich | Partizip- und Gerundformen unterscheiden und Ausdrücke übersetzen | L53-WHF-1, L55-G1F-1 | L55-G1F-1, L55-G1S-1 | **beides vertretbar**: Beide G1F-1 (Gerund -nd-); V nennt Partizipienüberblick L53, ich Gerundium übersetzen. |
| 43 | U-B3-Z59-63-06 | hoch/fachlich | a) alle Gerund- und Gerundivformen im Text nennen; b) nd-Form bestimmen und übersetzen | L62-GF-1, L62-GS-1, L62-WHS-1 | L62-GF-1, L62-WHF-1, L62-WHS-2 | **beides vertretbar**: Beide GF-1; V GS-1/WHS-1, ich WHF-1/WHS-2, alle aus dem Gerund/Gerundiv-Block. |
| 44 | U-B3-L60-04 | hoch/fachlich | a) bei grünen Verben Deponens oder Semideponens bestimmen und Stammformen nennen; b) Text übers | L60-G1F-1, L60-G1F-3 | L60-G1F-1, L60-G1F-2, L60-G1F-3 | **beides vertretbar**: Beide G1F-1/G1F-3; ich ergänze Stammformen (G1F-2), die die Aufgabe ausdrücklich verlangt, V lässt das aus. |
| 45 | U-B3-L56-05 | hoch/randkennung | Wunschsätze Votivtafel-Bildern zuordnen | L56-G2S-1, L56-G2S-2 | L56-G1S-1, L56-G2S-1, L56-G2S-2 | **meine falsch**: Randkennung G2 (erfüllbare Wünsche) liegt vor; mein zusätzliches G1S-1 (unerfüllbar) widerspricht ihr. |
| 46 | U-B3-Z64-68-08 | hoch/fachlich | Stoische Sätze übersetzen | L66-G2S-1, L66-G2S-2 | L62-WHS-2, L66-G2S-1, L66-G2S-2 | **beides vertretbar**: Beide L66-G2S-1/-2; ich ergänze Gerundium. |
| 47 | U-B3-Z64-68-07 | hoch/fachlich | Aus Liste alle Relativpronomina auswählen und bestimmen | L66-G1F-1, L66-G1F-2 * | L66-G1F-1 | **beides vertretbar**: Beide G1F-1; V nimmt zusätzlich Relativpronomen bilden (G1F-2), das die Aufgabe nicht verlangt. |
| 48 | U-B3-L58-04 | mittel/fachlich | Beschreibungen einer bekannten Kultstätte zuweisen (Orakel Delphi) | L58-G1F-3, L58-G2F-2 | L58-G1F-1, L58-G1F-3 | **beides vertretbar**: Beide G1F-3; V G2F-2, ich G1F-1. |
| 49 | U-B3-L57-07 | mittel/fachlich | a) Orakelsprüche übersetzen; b) Personen zuordnen (Empfänger, Bezug); c) nach Muster Fragen/Ant | L57-G2F-1, L57-G2S-2, L57-W | L57-G2F-1, L57-G2S-1, L57-G2S-2 | **beides vertretbar**: Beide G2F-1/G2S-2; V Wortschatz L57, ich G2S-1. |
| 50 | U-B3-Z51-54-13 | mittel/fachlich | a) Tempora bestimmen; b) Verben aus (a) ergänzen, übersetzen, Sprecher an Anfangsbuchstaben err | L54-G3S-3 | (kein Ziel) | **Ziel fehlt im Bestand**: Gemeint ist die Wiederholung der Konjunktivformen aus Band 2 (L45); V weicht auf L54-G3S-3 aus, ich lasse es leer, im Band 3 gibt es dafür kein Ziel. |
| 51 | U-B3-L68-06 | mittel/fachlich | Lexikoneintrag zu animus/anima übersetzen und Unterschied erläutern | L68-W | (kein Ziel) | **vorhandene Zuordnung falsch**: V nimmt L68-W, aber animus gehört zu Band 1 und anima zu L61, im Wortschatz der L68 stehen beide nicht. |
| 52 | U-B3-L59-04 | mittel/fachlich | Formen übersetzen und bedeutungsgleiche Formen aus Kasten zuordnen | L59-G1F-3, L59-G2F-3 | L59-G1F-1, L59-G1F-3 | **beides vertretbar**: Beide G1F-3; V G2F-3, ich G1F-1. |
| 53 | U-B3-L64-03 | mittel/fachlich | Zu Wörtern je ein bedeutungsähnliches Wort aus dem Wortschatz 63 nennen | L64-W | L63-W | **beides vertretbar**: Aufgabe nennt „Wortschatz 63“ (V: L64-W, ich: L63-W); ideal wären beide. |
| 54 | U-B3-L64-08 | niedrig/fachlich | Zwei lateinische Sprüche mit Lernpartner diskutieren | (kein Ziel) | L64-G1F-3 | **Übungsbeschreibung zu dünn**: „Zwei Sprüche diskutieren“, Sprüche nicht bekannt; V lässt leer, ich nehme fieri. |
| 55 | U-B3-Z55-58-09 | niedrig/fachlich | Mehrdeutige Verben je Satz passend übersetzen | (kein Ziel) | L55-W, L57-W | **vorhandene Zuordnung falsch**: continere (L57) und excedere (L55) sind Lernwörter; die passenden Wortschatzziele fehlen in V, das leer bleibt. |
| 56 | U-B3-Z64-68-13 | niedrig/fachlich | Auffassung Caligulas (oderint dum metuant) übersetzen und erklären | (kein Ziel) | L65-G1F-1, L65-G1F-2 | **Ziel fehlt im Bestand**: dum mit Konjunktiv hat kein Ziel; ich nehme über oderint (Perfektpräsens von odi, L65) zwei Ziele, V bleibt leer. |
| 57 | U-B3-Z64-68-16 | niedrig/fachlich | Lateinischen Spruch übersetzen und erklären | (kein Ziel) | L62-GF-1, L63-G1S-2 | **Übungsbeschreibung zu dünn**: Spruch nicht bekannt; V schließt Ziele aus, ich nehme zwei frühere Gerundiv-Ziele an. |
| 58 | U-B3-Z64-68-10 | niedrig/fachlich | a) Aufforderungen übersetzen; b) je einem Naturphilosophen zuordnen | (kein Ziel) | L57-G1S-1, L57-G1S-2 | **Übungsbeschreibung zu dünn**: „Aufforderungen“ ohne Text; ob Imperativ oder Jussiv, ist offen. |
| 59 | U-B3-Z64-68-01 | niedrig/fachlich | Möglichst viele Begriffe zum Sachfeld Erinnerung finden | (kein Ziel) | L65-W | **Übungsbeschreibung zu dünn**: Freies Sachfeld Erinnerung ohne Wörterliste; nur meminisse (L65) erkennbar. |

### Häufigste Fehlermuster (aus den Abweichungen)

1. **Wenig Differenzierung der Zielzahl**: 463 von 779 Übungen (59 %) haben genau zwei Ziele, nur 53 drei. Die Zuordnung folgt offenbar dem Schema „ein Erkennen/Bilden-Ziel plus ein Übersetzen-Ziel“. Dadurch fehlt oft ein sachlich passendes drittes Ziel (Beispiele: U-B3-L60-04 Stammformen, U-B1-L24-04 Sinnrichtung).
2. **Teilmenge statt Schnittmenge**: In 42 von 120 Fällen überlappen die Mengen nur. In den meisten ist V enger als ich, nicht falsch; V trifft das Hauptziel. Ich vergebe im Mittel mehr Ziele (1.61 gegen 1.26 je Übung).
3. **Gestreckte Zusatzziele**: In 7 Stichprobenfällen (U-B1-L03-07, U-B1-L12-05, U-B1-L08-05, U-B1-L02-07, U-B1-L05-11, U-B2-Z26-30-12, U-B3-Z64-68-07) nennt V ein Zusatzziel, das die Übung nach Beschreibung kaum trainiert (Bildungsziel bei Erkennensübung, Funktionsziel bei reiner Bildeübung).
4. **Wortschatz-Ziele bei Zwischenübungen leer oder falsch**: In vier Fällen (U-B1-Z61-13 licet falsche Lektion, U-B2-Z40-42-01, U-B3-Z55-58-09 leer obwohl Lernwörter, U-B3-L68-06 L68-W unbegründet) ist die Wortschatz-Zuordnung schwach. Ursache: Die Zwischenübung nennt keine Lektion, das Wort muss erst nachgeschlagen werden.
5. **Wiederholungsstoff früherer Bände** (U-B2-Z26-30-10 animus, U-B2-Z36-39-01 nondum/tum/magis, U-B3-Z51-54-13 Konjunktivformen): im Bestand kein Ziel im selben Band, V und ich lassen leer oder weichen aus. Das ist ein Lücke im Zielkatalog, kein Zuordnungsfehler.
6. **Randkennung gut, Thema manchmal im Widerspruch**: Die Randkennung-Zuordnung ist formal konsistent (siehe 4.2). In U-B2-L38-04 widerspricht sie dem Thema; meine eigenen drei „falsch“ bei „hoch“ stammen aus dem Ignorieren der Randkennung, nicht aus Fehlern in V.

### Schätzung des Anteils wirklich falscher Zuordnungen je Sicherheitsstufe

Definitionen: **eng** = nach meiner Einordnung „vorhandene Zuordnung falsch“. **weit** = eng plus Fälle, in denen V ein von mir als überzogen markiertes Zusatzziel enthält (7 Fälle, siehe `*`). Intervall = 95-%-Wilson-Intervall bei einfacher Zufallsstichprobe innerhalb der Stufe (für 0 von 48 zusätzlich exakte Obergrenze 7,4 %).

| Stufe | n | eng | weit |
|---|---|---|---|
| hoch | 48 | 0 von 48: 0 % (0-7 %) | 5 von 48: 10 % (5-22 %) |
| mittel | 36 | 2 von 36: 6 % (2-18 %) | 4 von 36: 11 % (4-25 %) |
| niedrig | 36 | 2 von 36: 6 % (2-18 %) | 2 von 36: 6 % (2-18 %) |
| alle (ungewichtet) | 120 | 4: 3 % (1-8 %) | 11: 9 % (5-16 %) |
| alle 779 (gewichtet) | 779 | 2.4 % | 11.0 % |

Ehrliche Unsicherheit: Bei n=36 bis 48 je Stufe sind die Intervalle breit (rund 4 bis 25 Prozentpunkte). Die Einordnung stammt von einem einzigen Prüfer; mein eigener Fehleranteil liegt bei 4 von 120 (3 %), die Unsicherheit der Bewertung „beides vertretbar“ (39 Fälle) ist darin nicht enthalten. Die Fehlerrate ist eher Untergrenze für „perfekt“, aber Obergrenze für „unbrauchbar“, weil die meisten Abweichungen Mengenunterschiede mit gemeinsamem Hauptziel sind.

## 4. Skriptprüfungen über alle 779 Zuordnungen (Schritt 5)

### 4.1 Ziele aus späteren Lektionen als die Übung

Ergebnis: **0 Fälle** (für Zwischenübungen gilt die höchste im Abschnittstitel genannte Lektion; bei Teilbereichen die Obergrenze nach Übungsnummer). Ziele aus einem **anderen Band** (nicht erlaubt nach Vorgabe, aber fachlich sinnvoll):

- U-B2-L40-05 -> Z-B1-L17-G1S-1: einen AcI an Akkusativ + Infinitiv erkennen (Wiederholungsstoff Band 1 in Band-2-Übung; Zuordnung inhaltlich passend, nur nach Bandregel unzulässig)
- U-B2-L47-04 -> Z-B1-L12-G1S-1: Relativsatz, Bezugswort und Relativpronomen (Wiederholungsstoff Band 1 in Band-2-Übung; Zuordnung inhaltlich passend, nur nach Bandregel unzulässig)

### 4.2 Randkennung-Übungen: Ziele gehören zur Kennung?

Geprüft wurden alle 208 Übungen mit Quelle „randkennung“: Jedes zugeordnete Ziel steht in der Kandidatenliste `ziel_kandidaten` der Übung (aus Symbol und Lektion abgeleitet). **Abweichungen: 0.** Zusätzlich: Keine „fachlich“-Zuordnung hat überhaupt Kandidaten aus Randkennung (also kein Fall, in dem eine vorhandene Randkennung übergangen wurde). Zwölf fachliche Übungen tragen das Symbol „WH“ ohne Schritt-Auflösung; das ist ein Bestand der Übungsdatei, kein Zuordnungsfehler. Grenze dieser Prüfung: Sie vergleicht mit der Auflösung in `uebungen.json`; ob die Auflösung der Randkennung zum Buch stimmt (z. B. G3 in L20 = G3S), habe ich nur in zwei Stichprobenfällen inhaltlich nachvollzogen (U-B1-L20-06 stimmt, U-B2-L38-04 Randkennung G2 passt nicht gut zum Thema).

### 4.3 Verteilung der Zahl der Ziele je Übung

| Ziele | Übungen | Anteil |
|---|---|---|
| 0 | 113 | 15 % |
| 1 | 150 | 19 % |
| 2 | 463 | 59 % |
| 3 | 53 | 7 % |

- Stufe „hoch“: 464 (1 Ziel: 92, 2 Ziele: 326, 3 Ziele: 46); „mittel“: 202 (1: 58, 2: 137, 3: 7); „niedrig“: 113 (alle 0). Es gibt **keine** Übung mit niedrig und Zielen, keine mit hoch/mittel und 0 Zielen.
- Übungen ohne Ziel: Lektionsübungen 36 von 569 (6 %), Zwischenübungen 77 von 210 (37 %).
- Quelle Randkennung: 66 mal 1 Ziel, 125 mal 2, 17 mal 3; fachlich: 113 mal 0, 84 mal 1, 338 mal 2, 36 mal 3. Doppelte Ziele innerhalb einer Übung: keine.

### 4.4 Die 67 Ziele ohne jede Übung

Anzahl: 67 (Band 1: 16, Band 2: 41, Band 3: 10). Arten: erkennen 24, bilden 31, uebersetzen 12; **kein einziges Wortschatzziel** ist ungeübt.

Einschätzung auf Basis der Übungsbeschreibungen (nicht des Buchs). Hauptbefund: Nur 2 der 67 sind durch die Obergrenze 3 verdrängt; für 40 gibt es eine Übung der Lektion, deren Beschreibung das Ziel trägt, die aber nur andere Ziele bekam (meist 2 von 3 möglichen Plätzen belegt). Das Muster „zwei Ziele je Übung“ ist die eigentliche Ursache, nicht die Obergrenze.

**Gruppe A: Obergrenze 3 Ziele hat es verdrängt (2)**

- L01-G3S-1 (erkennen): Subjekt und Prädikat bestimmen — passende Übung: U-B1-L01-03 (hat bereits 3 Ziele; Passung nur mäßig: Beschreibung nennt es nicht ausdrücklich).
- L05-G2S-3 (uebersetzen): est/sunt mit 'es gibt/es findet statt' bzw. 'ist/sind' — passende Übung: U-B1-L05-06 (hat bereits 3 Ziele; Passung nur mäßig: Beschreibung nennt es nicht ausdrücklich).

**Gruppe B: Passende Übung vorhanden, aber nur andere Ziele zugeordnet, Platz war frei (40)**

- L01-G2F-1 (erkennen): Basisteil und Endung eines Substantivs trennen — passende Übung: U-B1-L01-02
- L02-G3F-2 (erkennen): Bindevokal -u- in der 3. P. Pl. — passende Übung: U-B1-L02-08
- L08-G1S-1 (erkennen): Adverbiale (Ablativ, Adverb) im Satz — passende Übung: U-B1-L08-06 / U-B1-L08-07
- L10-G1F-3 (bilden): cum an den Ablativ anhängen (mēcum) — passende Übung: U-B1-L10-03
- L18-G1F-1 (erkennen): Infinitiv Perfekt an -isse erkennen — passende Übung: U-B1-L18-03
- L20-G2F-1 (erkennen): sibi, sē, sēcum als reflexive Formen erkennen — passende Übung: U-B1-L20-04
- L28-G2F-3 (uebersetzen): Je nach Bezug mit jener, jene oder jenes wiedergeben — passende Übung: U-B2-L28-05 / U-B2-L28-06
- L28-G+S-3 (bilden): Eine deutsche reflexive Aussage zum lateinischen Satz formulieren — passende Übung: U-B2-L28-09
- L29-G2F-1 (erkennen): zusammengesetzte Zahlwörter 11–2000 an den Bausteinen -decim, -gintā, -centī/-gentī erkennen — passende Übung: U-B2-L29-06
- L31-G1S-1 (erkennen): Mehrdeutigkeit von Subjekts- und Objektsakkusativ im AcI erkennen und über den Infinitiv Passiv eindeutig mach — passende Übung: U-B2-L31-05
- L33-G1S-3 (bilden): Aus dem PPA einen Relativsatz bilden — passende Übung: U-B2-L33-04
- L34-G1S-3 (bilden): Eine passende deutsche Subjunktion einsetzen — passende Übung: U-B2-L34-03
- L34-G2S-3 (bilden): PC als Beiordnung oder Präpositionalgruppe formulieren — passende Übung: U-B2-L34-05
- L35-GS-3 (bilden): Die passende deutsche Ergänzung formulieren — passende Übung: U-B2-L35-05 / U-B2-L35-07
- L36-G1S-3 (bilden): Einen Bedingungssatz mit Konjunktiv Imperfekt bilden — passende Übung: U-B2-L36-10 / U-B2-L36-03
- L36-G2F-3 (uebersetzen): mit 'hätte/wäre (... worden)' übersetzen — passende Übung: U-B2-L36-07
- L37-G2S-3 (bilden): Den Nebensatz als Begründung oder Sachverhalt anschließen — passende Übung: U-B2-L37-04
- L39-G1S-4 (bilden): Den passenden deutschen Nebensatz bilden — passende Übung: U-B2-L39-03 / U-B2-L39-04
- L39-G2S-3 (bilden): Die passende Wortgruppe oder Nebensatzstruktur wählen — passende Übung: U-B2-L39-05 / U-B2-L39-06
- L40-G1S-1 (erkennen): ipse, ipsa, ipsum als hervorhebendes Demonstrativpronomen erkennen — passende Übung: U-B2-L40-03
- L42-G1S-3 (bilden): Eine solche Person oder Sache im Dativ anschließen — passende Übung: U-B2-L42-03
- L43-WHS-3 (bilden): Eine der drei Satzformen bilden — passende Übung: U-B2-L43-02 / U-B2-L43-04
- L44-G1S-3 (bilden): Partizipialvorgang nominalisieren — passende Übung: U-B2-L44-03
- L44-G2S-3 (bilden): Einen Nebensatz mit sein oder eine Präpositionalgruppe formulieren — passende Übung: U-B2-L44-05
- L45-G2Sa-2 (uebersetzen): Konjunktiv Perfekt im Nebensatz meist mit Indikativ übersetzen; Vorzeitigkeit beachten — passende Übung: U-B2-L45-07
- L45-G2Sa-3 (bilden): Das passende Nebensatztempus auswählen — passende Übung: U-B2-L45-05
- L45-G2F-3 (uebersetzen): Tempus und Modus aus Form und Zusammenhang erschließen — passende Übung: U-B2-L45-05
- L45-G2Sb-1 (erkennen): Zeitverhältnis (gleichzeitig/vorzeitig) des Konjunktivs im Nebensatz aus der Zeitenfolge bestimmen — passende Übung: U-B2-L45-05 / U-B2-L45-07
- L46-G2S-1 (erkennen): Adjektive mit Genitiv (cōnscius, cupidus, īgnārus, memor) erkennen — passende Übung: U-B2-L46-05
- L46-G2S-3 (bilden): Adjektiv und Genitivergänzung verbinden — passende Übung: U-B2-L46-05
- L47-G1S-3 (bilden): Einen Fragesatz mit oder ohne Bezugsnomen bilden — passende Übung: U-B2-L47-07
- L47-G1F-2 (bilden): die Formen des substantivischen Interrogativpronomens (nur Sg.) kennen; adjektivisch wie das Relativpronomen — passende Übung: U-B2-L47-02
- L50-WH2F-2 (bilden): Aus dem Stamm die passende Kasusform bilden — passende Übung: U-B2-L50-03 / U-B2-L50-04
- L50-WH2S-1 (erkennen): Bezugswort und Kongruenz (KNG) eines Adjektivs erkennen — passende Übung: U-B2-L50-04
- L50-WH2S-3 (bilden): Ein Adjektiv aus einer anderen Deklination korrekt angleichen — passende Übung: U-B2-L50-04
- L51-G1F-3 (bilden): Komparativ nach der kons. Deklination (Nom. long-ior/long-ius, Gen. long-iōr-is, Abl. long-iōr-e) und Superlat — passende Übung: U-B3-L51-03
- L54-G1F-2 (bilden): Den Infinitiv Futur Aktiv bilden (PFA + esse), auch futūrum esse/fore. — passende Übung: U-B3-L54-03
- L60-G2S-1 (erkennen): quīdam als Indefinitpronomen erkennen — passende Übung: U-B3-L60-05
- L60-G2F-2 (bilden): quīdam-Formen aus Relativpronomen + -dam bilden, auch mit -n-Ausnahmen — passende Übung: U-B3-L60-05
- L64-G1S-1 (erkennen): fit/factum est + ut-Satz erkennen — passende Übung: U-B3-L64-05 / U-B3-L64-06

**Gruppe C: Wird vermutlich nur im Lesetext/Lektionstext bzw. in der Geschafft!-Zusammenfassung geübt (9)**

- L04-G2F-3 (erkennen): Betonung der Infinitive — Lautlehre bzw. Grammatikbegriff, in keiner Übungsbeschreibung genannt.
- L12-G2F-3 (erkennen): drei Arten des Attributs — Lautlehre bzw. Grammatikbegriff, in keiner Übungsbeschreibung genannt.
- L31-GESCHAFFT-1 (erkennen): Infinitiv-Formen und ihr Zeitverhältnis im AcI zuordnen — Geschafft!-Zusammenfassung, durch die übrigen Übungen der Lektion mitgeübt.
- L32-GESCHAFFT-1 (uebersetzen): PC in sieben Schritten (PC-Bonbon) übersetzen — Geschafft!-Zusammenfassung, durch die übrigen Übungen der Lektion mitgeübt.
- L34-GESCHAFFT-1 (uebersetzen): für jede Sinnrichtung die passende Subjunktion, das passende Adverb und die passende Präposition wählen — Geschafft!-Zusammenfassung, durch die übrigen Übungen der Lektion mitgeübt.
- L37-GESCHAFFT-2 (uebersetzen): Subjunktionen richtig übersetzen — Geschafft!-Zusammenfassung, durch die übrigen Übungen der Lektion mitgeübt.
- L44-GESCHAFFT-2 (uebersetzen): PC und Abl. abs. mit den passenden Übersetzungsmöglichkeiten wiedergeben — Geschafft!-Zusammenfassung, durch die übrigen Übungen der Lektion mitgeübt.
- L63-GESCHAFFT-1 (erkennen): die vier genannten Dativfunktionen erkennen — Geschafft!-Zusammenfassung, durch die übrigen Übungen der Lektion mitgeübt.
- L67-GESCHAFFT-1 (erkennen): die Funktionen des Konjunktivs im Hauptsatz je nach Tempus unterscheiden — Geschafft!-Zusammenfassung, durch die übrigen Übungen der Lektion mitgeübt.

**Gruppe D: Wirklich ungeübt (4)**

- L02-G+S-1 (erkennen): Apposition und Bezugswort — Zusatzstoff (G+), keine Übung der Lektion beschreibt ihn.
- L02-G+S-2 (uebersetzen): Apposition vor das Bezugswort stellen — Zusatzstoff (G+), keine Übung der Lektion beschreibt ihn.
- L08-G+F-1 (bilden): Neutra der kons. Deklination — Zusatzstoff (G+), keine Übung der Lektion beschreibt ihn.
- L08-G+F-2 (erkennen): Nom. = Akk. bei Neutra — Zusatzstoff (G+), keine Übung der Lektion beschreibt ihn.

**Gruppe E: Unklar (12)**

- L05-G2S-1 (erkennen): Prädikatsnomen vs. Apposition — Übung der Lektion existiert (Randkennung/Thema nah), Beschreibung deckt das Ziel nicht eindeutig.
- L08-G1S-2 (erkennen): Satzglieder und Satzgliedteile unterscheiden — Übung der Lektion existiert (Randkennung/Thema nah), Beschreibung deckt das Ziel nicht eindeutig.
- L27-G1Sa-2 (bilden): Eine Person als Urheber mit ā oder ab anschließen — Übung der Lektion existiert (Randkennung/Thema nah), Beschreibung deckt das Ziel nicht eindeutig.
- L38-G2S-3 (bilden): Einen abhängigen Satz mit nē und Konjunktiv anschließen — Übung der Lektion existiert (Randkennung/Thema nah), Beschreibung deckt das Ziel nicht eindeutig.
- L40-G2S-3 (bilden): Die Konstruktion ins Passiv umformen — Übung der Lektion existiert (Randkennung/Thema nah), Beschreibung deckt das Ziel nicht eindeutig.
- L45-G1S-3 (bilden): Konjunktiv Präsens in einem passenden Nebensatz einsetzen — Übung der Lektion existiert (Randkennung/Thema nah), Beschreibung deckt das Ziel nicht eindeutig.
- L45-G1F-3 (uebersetzen): Mehrdeutige Formen im Satz deuten — Übung der Lektion existiert (Randkennung/Thema nah), Beschreibung deckt das Ziel nicht eindeutig.
- L48-WH1S-3 (bilden): Passenden Nebensatzanschluss wählen — Übung der Lektion existiert (Randkennung/Thema nah), Beschreibung deckt das Ziel nicht eindeutig.
- L50-WH2F-3 (uebersetzen): Die Aufgabe des Kasus im Satz wiedergeben — Übung der Lektion existiert (Randkennung/Thema nah), Beschreibung deckt das Ziel nicht eindeutig.
- L57-G2F-2 (erkennen): Erkennen, dass nach sī, nē, nisī, num ali- wegfällt (sī quid). — Übung der Lektion existiert (Randkennung/Thema nah), Beschreibung deckt das Ziel nicht eindeutig.
- L59-G2F-2 (bilden): Die drei Partizipien eines Deponens nennen. — Übung der Lektion existiert (Randkennung/Thema nah), Beschreibung deckt das Ziel nicht eindeutig.
- L62-GF-2 (bilden): Gerundivum in allen Konjugationen bilden und deklinieren — Übung der Lektion existiert (Randkennung/Thema nah), Beschreibung deckt das Ziel nicht eindeutig.

Kontext zu den 67: Von 563 Zielen (ohne Schritte) sind 496 (88 %) mindestens einmal zugeordnet. Für die App bedeutet das: Diese 67 Ziele können aus gelösten Aufgaben derzeit keinen Lernstand erhalten; bei 42 davon (Gruppen A und B) ließe sich das durch eine Ergänzung der Zuordnung beheben.

## 5. Dateien

- `/home/claude/latein/bestand/uebung_ziel_stichprobe.json`: Stichprobe mit beiden Zuordnungen, Einordnung und Kategorien.
- Arbeitsdateien: `/home/claude/skripte/feinarbeit3/` (Skripte s1-s7, `blind.json`, `meine_zuordnung.json`, `vergleich_roh.json`, `einordnung.json`, `alle_pruefung.json`, Kopien in `eingang/`).