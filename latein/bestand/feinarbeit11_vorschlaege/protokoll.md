# Feinarbeit 11 – Restverweise in Regeltexten und Teilkarten

Quelle: lernziele.json (Fassung 8), 205 Grammatikschritte, 26 davon mit Teilkarten. Nichts am Bestand geändert; Vorschläge in verweise_ersatz.json.
Skripte: /home/claude/skripte/feinarbeit11/ (scan.py, ersatz.py = Ersetzungstabelle und Ausgabe, pruefen.py = Prüfungen), alle mit `python3 -I`.

## 1. Treffer je Muster und Band (Vorkommen; Band 2: nur Formen-/Tabellen-Verweise)

```
Regeltexte S.<Zahl> {1: 4, 3: 2} gesamt 6
Regeltexte Seite <Zahl> {3: 1} gesamt 1
Regeltexte Ü<Zahl> {1: 14, 3: 8} gesamt 22
Regeltexte Üb {1: 3} gesamt 3
Regeltexte T<Zahl> {3: 4} gesamt 4
Regeltexte Kasten {1: 1} gesamt 1
Regeltexte Tabelle {1: 5, 2: 9, 3: 4} gesamt 18
Regeltexte siehe Tabelle {1: 2, 3: 1} gesamt 3
Regeltexte L<Zahl> G {1: 13, 3: 1} gesamt 14
Regeltexte siehe G<Zahl> {3: 1} gesamt 1
Regeltexte Formen-Verweis {1: 1, 2: 41} gesamt 42
Regeltexte Grafik/Bild {1: 1} gesamt 1
Regeltexte Randhinweis/-merksatz {3: 1} gesamt 1
Regeltexte Buch {1: 1} gesamt 1
Regeltexte Geschafft-Bezug {1: 3, 3: 2} gesamt 5
Teilkarten Formen-Verweis {1: 1, 2: 4} gesamt 5
Teilkarten Grafik/Bild {1: 1} gesamt 1
Teilkarten Randhinweis/-merksatz {3: 1} gesamt 1
```
Abweichung zu Protokoll F10 E: „Tabelle“ 18 statt 17 (Wort „Beispieltabellen“ mitgezählt), „L<Zahl> G“ 14 statt 13 (zusätzlich „siehe L13 und L15, jeweils G1 und G2“ in G-B1-L16-G1F). Neu gefunden, nicht im F10-Protokoll: „Seite 156, siehe G2 F“ (G-B3-L60-G2S), „im Buch“ (G-B1-L21-G2F).
„Geschafft-Bezug“ sind Mitzähler (Geschafft! (S.n), Geschafft!-Kasten), die in S.<Zahl>/Kasten bereits enthalten sind.

## 2. Ergebnis (verweise_ersatz.json: 102 Einträge)

| Art | Anzahl |
|---|---|
| formen_verweis_bleibt („stehen unter Formen“ u. ä.; Formen-Feld gefüllt, Satz stimmt, unverändert) | 38 |
| uebung_gestrichen (Ü/Üb, Verweis gestrichen, Satz trägt sich selbst) | 19 (+4 kombiniert) |
| tabelle_zu_formen (Tabelle -> „siehe Formen“/„Die Formen zeigen …“) | 17 (+1 kombiniert) |
| schrittverweis (L<Zahl> G.., mit verweist_auf) | 11 (+1 kombiniert) |
| tabellenkennung_gestrichen (T3.4, T3.5, ohne verweist_auf) | 4 |
| seite_gestrichen / seite_ersetzt / kasten_ersetzt / randhinweis_ersetzt | 3 / 1 / 1 / 2 |
| falsch_treffer („Als Bild:“ G-B1-L23-G1F, regel und Teilkarte #1) | 2 |

Teilkarten: Ersetzungen nötig nur für G-B3-L51-G1F #3 (Randmerksatz); übrige Teilkartentreffer sind Formen-Verweise (bleiben) oder der Falschtreffer. 13 Einträge haben verweist_auf (nur Kennungen, die im Bestand genau existieren).
Hinweis „Beispiel fehlt“: G-B1-L11-G+F (Regeltext ohne Beispiel, Buchbeispiele nur bonum, bonī, bona ohne Übersetzung) und G-B1-L21-G2F (Buchbeispiele leer).

## 3. Prüfergebnisse (Skript pruefen.py, Ersetzungen auf Kopie angewendet)

- Restmuster (ausser Formen-Verweis und markierte Falsch-Treffer): 0
- Formen-Verweise bleiben: 38 davon ohne gefuelltes Formen-Feld: 0
- Laengenzeichen: Formen aus altem Text die im neuen fehlen: 0 []
- neue lateinische Formen (mit Laengenzeichen) ausserhalb Regeltext/Buchbeispiele/Formen: 0 []
- Neue Wörter (Sichtung): nur deutsche Funktionswörter (Formen, Siehe, Beispiel, Übersicht, geschrieben …) und der Beispielsatz „Quīdam vir sē Chrīstiānum esse cōnfitētur.“ aus den Buchbeispielen von G-B3-L60-G2S (Zeichen für Zeichen).
- 53 Texte (Regeltexte/Teilkarten) würden geändert; Restmuster nach Anwendung: 0 (ausgenommen markierte Falsch-Treffer und die 38 beibehaltenen „unter/siehe Formen“, Formen-Feld jeweils gefüllt).

## 4. Zweifelsfälle

1. „unter Formen“ (38 Sätze, Band 2, vereinzelt Band 1): nicht geändert, wie in F10 beschlossen (App zeigt die Formen mit). Wäre ein Wegfall gewünscht, einfach streichen; Sätze stehen vollständig in der Liste. Neun Sätze mit dem Wort „Tabelle(n)“ wurden zu „Siehe Formen.“ / „Die Formen ordnen …“ vereinheitlicht.
2. Verweise auf Tabellen des Anhangs (T3.4/T3.5: G-B3-L57-G2F, G-B3-L60-G2F, G-B3-L66-G1F): Zuordnung zu einem Schritt nicht eindeutig (vermutlich Relativ-/Interrogativpronomen quī, quae, quod; Kandidaten G-B1-L12-G1F, G-B2-L47-G1F), daher kein verweist_auf. In G-B3-L57-G2F bleibt der Satz inhaltlich ohne T-Angabe verständlich.
3. G-B1-L18-G1F: fünf Zielschritte (L13–L15) in einem Satz; Ersatz „den Perfektstamm kennst du aus den bisherigen Perfektbildungen“ ist eine freie Formulierung.
4. G-B1-L21-G2F „im Buch ohne Längenzeichen gedruckt“ liegt außerhalb der Auftragsmuster; Umformulierung „ohne Längenzeichen geschrieben“ vorgeschlagen, bitte bestätigen.
5. G-B3-L60-G2S: Beispielsatz ohne Übersetzung eingefügt (im Bestand keine vorhanden); ggf. durch Streichen des Verweises ohne Beispiel ersetzen.
6. G-B3-L52-G2S und G-B1-L08-G2S: Wörter „Rubrik“/„Kasten“ durch „Übersicht“/„im Überblick“ ersetzt; „Geschafft!:“ (ohne Seitenzahl) entspricht der sonstigen Schreibweise im Bestand.
7. Die Sätze mit gestrichener Übungsangabe wurden nicht um erfundene Aufgaben ergänzt; wo der Satz ohne den Verweis trägt (alle 19), bleibt er so. „Merke“-Sätze (z. B. G-B1-L03-G2S) haben dort Beispiele im Regeltext.
8. Satzgrenzen im Feld satz_alt/satz_neu sind per Skript gesetzt; zwei Fälle ergeben längere Einheiten (z. B. G-B3-L57-G1S, Satz mit Geschafft!-Teil).
