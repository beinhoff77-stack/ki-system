# Bestands-Berichtigung 7 – Stufe 1 (Vorschlag, Nachrechnung, Lese-Abfragen, Blindlösung; NICHTS eingespielt)

Stand 01.12.2026. `bauen.py` erzeugt `vorschlag.json` und `kennnummern_lesen/01–05.sql` (nur SELECT, je ≤ 4 kB) und prüft: Rahmen der neuen Fassung
(Lernkarte, Teilfähigkeit, Vorrat, Stufe, Typ, Antworttyp) gleich dem Vorgänger, Nachrechnung, Fehlbilder (≠ Lösung, nicht in der Toleranz, Rechnung),
`pruefe_antwort`, neuer Text nicht im Bestand, kein neuer Tipp in test/korrektur/sicherung, Bogenpunkte auf dem Kreis. `pruefen-aufgabentexte`: 0 auffällig.

| Punkt | Kennung | Was | Vorrat |
|---|---|---|---|
| 1 Würfelnetze nur sperren | BB7-S1 … S6 | messen.koerper_darstellung/netz #47 (16543), #51 (16650), #52 (25855), #55 (16598), #74 (25873) Übung; #58 (16656) Korrektur | Übung live 28 → 23 (≥ 6); Korrektur 4 → 3 ohne BB5, 3 → 2 mit BB5 (BB5-07 = 16584); Paket prüft ≥ 2 |
| 2 Verschieben | BB7-V1 | R:R14-V087 (Draht fürs Kantenmodell aus V = 270 cm³) → messen.volumen/**rueckwaerts**, Stufe 3, uebung | koerper_berechnung/quader −1, volumen/rueckwaerts +1 |
| | BB7-V2 | R:K6-V185 (Volumen aus den Netz-Rechtecken) → messen.volumen/**quader**, Stufe 2, uebung | koerper_berechnung/quader −1, volumen/quader +1 |
| 3 Formel in den Text | BB7-01 | T:gleichungen.formeln#155: „Die Dichte ist Masse geteilt durch Volumen: ρ = m : V.“ | |
| | BB7-02/-03 | T:groessen.indirekt#268, #284: Zahnrad-Regel im Text; #268 Tipp neu (nannte die Regel) | |
| | BB7-04 | T:groessen.indirekt#261: Gleichgewicht „Gewicht mal Abstand“ im Text; Tipp neu | |
| | BB7-05/-06/-07 | T:gleichungen.formeln#5, #15, #27: „Es gilt U = R · I.“ | |
| | BB7-08 | T:gleichungen.formeln#23: „Es gilt ρ = m : V.“ | |
| | BB7-09 | T:messen.prisma_zylinder#18: h_D im Text erklärt („D wie Dreieck“), Tipp nur noch „Grundfläche mal Körperhöhe“ | |
| 4 Scheitelform | BB7-10 | T:funktionen.quadratisch#19 (live 13228): Schablone „□(x + □)² + □“, Soll 1, 4, −1; Hinweis „In ein Kästchen darf auch eine negative Zahl.“ | |
| 5 Altfassung mit Vornamen | BB7-11 | live 30971 (Einheit 86, sonder.graphentheorie/verstehen) → Repo-Fassung T:sonder.graphentheorie#163 | |
| 6 Grafik | BB7-12 … 23 | T:messen.kreisberechnung#201, #208, #214 (test), #215–#217, #219–#224: statt ganzem Kreis ein Viertelbogen (18 Strecken über Hilfspunkte „_1“ …, ohne Beschriftung); sonst nichts geändert | |

**Nicht geändert:**
- T:funktionen.ganzrational#64 und #66: Der Hinweis wird in den Lückenfeldern angezeigt (lernen.js zeigt `f.hinweis`, außer „Tippe den Term …“). Bei #64 steht dort „(auch negativ)“, bei #66 „Nullstellen aufsteigend“; die Kästchen fragen die Nullstellen. Beide bleiben.
- T:messen.kreisberechnung#233 (vier ganze Kreise an den Quadratecken statt Viertelkreisen): andere Vorlage, nur gemeldet.

**Punkt 5, kein Name im Repo:** Die Altfassung von 30971 steht nur in der Datenbank und in der Git-Geschichte (vor 2434d843). Das Repo enthält nur den md5 des alten Fragetexts (`16dfbaf9…`, Feld `alt_hash`). Erkannt wird über Kennnummer 30971 + md5(frage->>'text') + Einheit/Vorrat/Lernkarte/Antworttyp/Antworten/Lösung; geändert war nur `f`. Die übrigen fünf Einzelfälle (zahlen.rechengesetze 2, terme.umformen 1, zahlen.natuerlich 1, zahlen.teilbarkeit 1) brauchen die live-ids aus dem Abgleich. Die Themen-Dateien haben keine Geschichte vor 2026-11-23, darum lassen sie sich nicht aus dem Repo bestimmen.

**Lese-Abfragen:** 01–04 suchen die 31 Vorgänger (6 sperren, 2 verschieben, 23 Paare). Je Zeile: treffer, kennnummer, kn_gleich (wo der Projektleiter die id nannte), Einheit, freigegeben, Tipp/Weg gleich, Fehlbilder, Vorrat, in_aufgabe_vtest, Platz. 05 liest den Vorrat (frei, frei Stufe 3, Lernkarten-Regeln) von 28/netz, 52/quader, 95/quader, 95/rueckwaerts, 29/zusammengesetzt sowie je Einheit Status und Plätze (unter/ab 90 000), dazu die Einheit von gleichungen.formeln. Am Nachbau (BB3-Stand plus die Vorgänger, 30971 in Altfassung nur im Speicher) liefern alle 31 Zeilen treffer = 1.

**Stufe 2 (geplant):** Paket wie BB4–BB6/BBT1 mit vier Blöcken:
1. nur sperren (Würfelnetze, Mindestvorrat Übung 6, Korrektur 2)
2. verschieben: alte Runden-Aufgabe in 52 sperren, neue in 95 einfügen; Vorrat beider Etappen gleich bzw. ±1; Lernkarten-Regeln
3. Paare (B3-Paket)
4. bei BB7-11 die Erkennung über md5 statt Frage-JSON

Kennungen: RFO, K8, K9A, K9B, SGT (neu, sonder.graphentheorie), R14/K6 (Verschiebung).
