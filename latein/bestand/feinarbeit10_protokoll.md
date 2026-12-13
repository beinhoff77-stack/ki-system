# Feinarbeit 10 – Protokoll Fassung 8 (13.12.2026)

Auftrag: Fassung 7 (bestand/alt_v7/) + Vorschläge der Feinarbeit 10 (bestand/feinarbeit10_vorschlaege/: regeltexte_b2_neu.json, regelkarten_teilung.json) + Korrekturen des Zweitprüfers ChatGPT (ergebnisse/gpt/1780-1783 Einzelurteile, 1785/1786 Teilkarten, 1787/1788 Druckprüfliste; 1784 gibt es nicht) = Fassung 8. Alles per Skript (python3 -I) in /home/claude/skripte/feinarbeit10/f8/: `texte_f8a.py` (Teilersetzungen der 80 Texte), `texte_f8b.py` (Band 1/3, aus 1785/1786), `texte_f8c.py` (Teilkarten-Spezifikation, regel_offen), `bau_f8.py` (Bau), `mass.py` (Abstandsmaß), `pruefen_f8.py` (Prüfungen), `druckliste_f8.py`, `gen_protokoll_f8.py`; Rohergebnisse `bau_log.json`, `pruefung.json`. Nicht committet.

## 0. Sicherung und Dateien

- Fassung 7 unverändert gesichert in `bestand/alt_v7/` (lernziele.json, lemmata.json, woerter.json; SHA-256 beginnt mit dba1bd2613199746, 5c67e0ef3f66f34f, dfc9829a0f0536d1).
- Fassung 8: `bestand/lernziele.json` (SHA-256 beginnt mit 129112054a2e4d33; gleiches JSON-Format wie Fassung 7: indent 1, ohne ASCII-Escapes). `lemmata.json` und `woerter.json` unverändert (Byte-Vergleich: bestanden).
- Neu: `bestand/druckpruefliste_f8.md` und `.json`; `bestand/feinarbeit10_protokoll.md` (diese Datei); Abschnitt „Feinarbeit 10“ in `korrekturen_offen.md`; Abschnitt „Fassung 8“ oben in `BERICHT.md`.

## A. Regeltexte der 80 Schritte (Band 2 sowie Band 1 Lektion 13)

Vorgehen: Ausgangstext = `regel_neu` aus dem Vorschlag (80 Schritte: Band 2 77, B1 L13 3). Darauf je Schritt die Ersatzsätze/Korrekturen aus 1780-1783 als Teilersetzung (das Skript prüft, dass jede zu ersetzende Stelle genau einmal vorkommt; nicht genannte Satzteile blieben). Bei den 77 Band-2-Schritten stand in `regel_alt` bisher nichts: `regel_alt` = bisheriger Text (Fassung 7 = Vorschlag-`regel_alt`, Skriptprüfung: gleich). Bei den 3 Schritten B1 L13 stand schon ein älterer `regel_alt` (Fassung 6 und früher): er bleibt, der Fassung-7-Text steht jetzt in `regel_alt_f7`; der Abstand ist gegen `regel_alt` gemessen (bei L13: gegen den älteren Text). Felder wie in Fassung 7: `regel_stand` = „F8 eigen, ChatGPT geprüft“, `regel_abstand`, `regel_abstand_wert` (neu gemessen: SequenceMatcher auf kleingeschriebenen Leerraum-Tokens, autojunk=False, ratio×100 gerundet), `regel_offen`, `regel_offen_hinweis` (Stichwort → Begründung).

Besondere Regeln aus dem Auftrag: ōrāvērunt (G-B2-L38-G1S) von ChatGPT 1782 freigegeben (steht jetzt mit Längenzeichen auf dem ersten o, gedeckt durch buchbeispiele[0]); das falsche Zeichen ě (Hatschek U+011B) kommt in den neuen Regeltexten nirgends mehr vor (L27-G2F, L48-WH2F jetzt ĕ U+0115); G-B2-L29-G2F: Buchform „cum duōbus mīlibus mīlitibus“ unverändert, ChatGPTs „mīlitum“ nicht übernommen, nur der mit der Buchform verträgliche Erklärsatz zu 2359 (mīlitēs) und die Zehner-/Endziffernformulierung; Bezeichnung „kons. Konjugation (ī)“ in den Regeltexten durch „konsonantische Konjugation mit kurzem i“ ersetzt (G-B2-L36-G1F, G-B2-L48-WH2F, G-B1-L04-G2F, G-B1-L23-G1F), Formentabellen (Feld formen) und regel_alt unberührt, dort am_druck_pruefen.

Ergebnis: 80 Schritte; Abstand F8: {'eigenstaendig': 50, 'mittel': 30}; Höchstwert 51, Mittel 35.1; kein Schritt ab 55.

| Schritt | ChatGPT | Abstand Vorschlag | Abstand F8 | Klasse | Eingriff | Quelle des Eingriffs | regel_offen |
|---|---|---|---|---|---|---|---|
| G-B1-L13-G1F | ändern | 46 | 24 | eigenstaendig | ersetz | 1780: Endsilbe verwechselt, Betonung präzisiert | am_druck_pruefen |
| G-B1-L13-G1S | ok | 28 | 24 | eigenstaendig | keiner |  |  |
| G-B1-L13-G2F | ändern | 45 | 30 | eigenstaendig | ersetz | 1780: keine abschließende Zweierliste; 1785: Stammformen, colere-Reihe nur einmal | braucht_tabelle_oder_beispiel |
| G-B2-L26-G1F | ändern | 39 | 33 | eigenstaendig | ersetz | 1780: Quantitätswechsel und Ausnahme |  |
| G-B2-L26-G2F | ändern | 47 | 49 | mittel | ersetz | 1780: Neutra und weitere Feminina möglich; Merkteil mit Hinweissatz |  |
| G-B2-L26-GESCHAFFT | ok | 46 | 46 | mittel | keiner |  |  |
| G-B2-L27-G1Sa | ok | 49 | 49 | mittel | keiner |  |  |
| G-B2-L27-G1F | ändern | 43 | 40 | mittel | ersetz | 1780: deutsche Bauform wieder ausdrücklich nennen | am_druck_pruefen |
| G-B2-L27-G1Sb | ok | 24 | 24 | eigenstaendig | keiner |  |  |
| G-B2-L27-G2F | ändern | 28 | 28 | eigenstaendig | ersetz | 1780: ě ist ein Hatschek, Vergleich und Kürzung vor -ntur; deutsche Bauform (1780/1788) | am_druck_pruefen, braucht_tabelle_oder_beispiel |
| G-B2-L27-GESCHAFFT | ändern | 31 | 40 | mittel | ersetz | 1780: Genera missverständlich |  |
| G-B2-L28-G1F | ok | 41 | 41 | mittel | keiner |  |  |
| G-B2-L28-G2F | ok | 43 | 43 | mittel | keiner |  |  |
| G-B2-L28-G2S | ok | 51 | 51 | mittel | keiner |  |  |
| G-B2-L28-G+S | ok | 48 | 48 | mittel | keiner |  |  |
| G-B2-L29-G1S | ändern | 50 | 46 | mittel | ersetz | 1780: kein Übersetzungszwang; vollständige Soldatenübersetzung | am_druck_pruefen |
| G-B2-L29-G2F | ändern | 51 | 47 | mittel | ersetz | 1781: Zehner/Endziffer; Erklärsatz zu 2359 (Genitiv-Satz mit mīlitum nicht übernommen, Buchform mīlitibus bleibt) | am_druck_pruefen, braucht_tabelle_oder_beispiel |
| G-B2-L30-G1F | ändern | 31 | 28 | eigenstaendig | ersetz | 1781: Faustregel und Wortschatzhinweis | braucht_tabelle_oder_beispiel |
| G-B2-L30-G2F | ok | 31 | 31 | eigenstaendig | keiner |  |  |
| G-B2-L30-GESCHAFFT | ok | 35 | 35 | eigenstaendig | keiner |  |  |
| G-B2-L31-G1F | ändern | 33 | 26 | eigenstaendig | ersetz | 1781: deutsche Bauform ergänzen |  |
| G-B2-L31-G1S | ok | 34 | 34 | eigenstaendig | keiner |  |  |
| G-B2-L31-GESCHAFFT | ok | 48 | 48 | mittel | keiner |  |  |
| G-B2-L31-G2F | ändern | 40 | 40 | mittel | ersetz | 1781: keine ausnahmslose -m-Regel |  |
| G-B2-L32-G1S | ändern | 35 | 32 | eigenstaendig | ersetz | 1781: PPP ohne esse nicht immer PC; Zeitregel auf Relativsatz bezogen; 1786: statt "Deshalb" |  |
| G-B2-L32-G2S | ändern | 35 | 20 | eigenstaendig | ersetz | 1781: Philosophus ist Bezugswort; sieben Schritte durch Übungssatz ersetzt; 1786: "hier nachdem" | am_druck_pruefen |
| G-B2-L32-GESCHAFFT | ok | 45 | 45 | mittel | ersetz | 1781 (Urteil ok, Hinweis): KNG als Fall, Zahl und Geschlecht erklären; sieben Schritte nur hier | am_druck_pruefen |
| G-B2-L33-G1F | ändern | 44 | 39 | eigenstaendig | ersetz | 1781: -ns fehlt in der Grundregel |  |
| G-B2-L33-G1S | ok | 39 | 39 | eigenstaendig | keiner |  |  |
| G-B2-L33-G2S | ändern | 24 | 23 | eigenstaendig | ersetz | 1781: Merksatz auf Zeit beschränken |  |
| G-B2-L34-G1S | ändern | 17 | 17 | eigenstaendig | ersetz | 1781: Zeitsprung beseitigen |  |
| G-B2-L34-G2S | ok | 29 | 25 | eigenstaendig | ersetz | 1786: lateinischen Ausgangssatz anzeigen (Buchbeispiel des Schritts); timōre impulsus (aus Formen des Schritts) | braucht_tabelle_oder_beispiel |
| G-B2-L34-GESCHAFFT | ändern | 31 | 34 | eigenstaendig | ersetz | 1781: keine erschöpfende Liste |  |
| G-B2-L35-WHF | ändern | 50 | 48 | mittel | ersetz | 1781: Präsens ohne eigenes Tempuszeichen | braucht_tabelle_oder_beispiel |
| G-B2-L35-GS | ändern | 40 | 35 | eigenstaendig | ersetz | 1782: die Plebejer stehen nicht in odium patrum |  |
| G-B2-L36-G1S | ändern | 46 | 37 | eigenstaendig | ersetz | 1782: würde ist ebenfalls Konjunktiv II |  |
| G-B2-L36-G1F | ändern | 44 | 32 | eigenstaendig | ersetz | 1782: kurzes i, Merkhilfe nur für geübte Verben, Passivform | am_druck_pruefen |
| G-B2-L36-G2S | ändern | 36 | 33 | eigenstaendig | ersetz | 1782: Kontext einschränken |  |
| G-B2-L36-G2F | ok | 46 | 46 | mittel | keiner |  |  |
| G-B2-L37-G1S | ändern | 30 | 18 | eigenstaendig | ersetz | 1782: Eingrenzung richtig, Häufigkeit (oft) wiederherstellen; keine Satzergänzung als Buchbeleg | am_druck_pruefen |
| G-B2-L37-G2S | ok | 39 | 39 | eigenstaendig | keiner |  |  |
| G-B2-L37-GESCHAFFT | ändern | 42 | 41 | mittel | ersetz | 1782: spätere weitere Arten |  |
| G-B2-L38-G1S | ändern | 41 | 39 | eigenstaendig | ersetz | 1782: ōrāvērunt freigegeben (durch buchbeispiele gedeckt), adeō behalten, Satzrest ersetzt; 1786: nē im Finalsatz ausdrücklich nennen | am_druck_pruefen, braucht_tabelle_oder_beispiel, fragment |
| G-B2-L38-GESCHAFFTa | ändern | 30 | 41 | mittel | ersetz | 1782: ut mit Indikativ nicht auf temporal verengen |  |
| G-B2-L38-G2S | ändern | 33 | 28 | eigenstaendig | ersetz | 1782: cavēre übersetzungsabhängig |  |
| G-B2-L38-GESCHAFFTb | ändern | 44 | 31 | eigenstaendig | ersetz | 1782: wie G2S; nē ... quidem |  |
| G-B2-L39-G1S | ändern | 32 | 24 | eigenstaendig | ersetz | 1782: zeitliche Bedeutung bleibt möglich |  |
| G-B2-L39-G2S | ändern | 49 | 47 | mittel | ersetz | 1782: nicht am nächsten Wort festmachen |  |
| G-B2-L40-G1S | ok | 50 | 50 | mittel | keiner |  |  |
| G-B2-L40-G1F | ok | 26 | 26 | eigenstaendig | keiner |  |  |
| G-B2-L40-G2S | ok | 48 | 48 | mittel | keiner |  |  |
| G-B2-L41-G1F | ok | 40 | 40 | mittel | keiner |  |  |
| G-B2-L41-G2S | ändern | 47 | 42 | mittel | ersetz | 1783: Pauschalregel einschränken (domī) |  |
| G-B2-L42-G1S | ändern | 40 | 27 | eigenstaendig | ersetz | 1783: Frage für wen / zu wessen Vorteil |  |
| G-B2-L42-G2S | ok | 48 | 48 | mittel | keiner |  |  |
| G-B2-L42-G3S | ändern | 43 | 34 | eigenstaendig | ersetz | 1783: Verbgebrauch und Objekt trennen |  |
| G-B2-L43-WHF | ändern | 38 | 34 | eigenstaendig | ersetz | 1783: wie L30 |  |
| G-B2-L43-WHS | ändern | 45 | 42 | mittel | ersetz | 1783: Abkürzungen beim Wiedereinstieg auflösen |  |
| G-B2-L43-GS | ändern | 45 | 40 | mittel | ersetz | 1783: auch nominal möglich; Pauschalverbot gestrichen; Vollsätze (Buchbeispiele des Schritts); 1786: Satzgliedtest, PC ausformuliert | am_druck_pruefen |
| G-B2-L44-G1S | ok | 37 | 37 | eigenstaendig | keiner |  |  |
| G-B2-L44-G2S | ändern | 44 | 42 | mittel | ersetz | 1783: esse hat ein Futurpartizip |  |
| G-B2-L44-GESCHAFFT | ok | 39 | 39 | eigenstaendig | keiner |  |  |
| G-B2-L45-G1S | ändern | 28 | 19 | eigenstaendig | ersetz | 1783: Hauptsatzgebrauch möglich | am_druck_pruefen |
| G-B2-L45-G1F | ändern | 35 | 33 | eigenstaendig | ersetz | 1783: Kürzung erklären |  |
| G-B2-L45-G2Sa | ändern | 46 | 15 | eigenstaendig | ersetz | 1783: G2Sa behandelt Perfekt | am_druck_pruefen |
| G-B2-L45-G2F | ändern | 25 | 24 | eigenstaendig | ersetz | 1783: keine generelle Gleichheit der Quantitäten | am_druck_pruefen |
| G-B2-L45-GESCHAFFT | ok | 38 | 38 | eigenstaendig | keiner |  |  |
| G-B2-L45-G2Sb | ändern | 39 | 36 | eigenstaendig | ersetz | 1783: Grundregel, Konflikt mit Irrealis |  |
| G-B2-L46-G1F | ändern | 29 | 12 | eigenstaendig | ersetz | 1783: hic und iste vermischt | am_druck_pruefen |
| G-B2-L46-G2S | ok | 38 | 38 | eigenstaendig | keiner |  |  |
| G-B2-L47-G1S | ok | 26 | 26 | eigenstaendig | keiner |  |  |
| G-B2-L47-G1F | ändern | 31 | 30 | eigenstaendig | ersetz | 1783: Pluralfragen nicht ausschließen |  |
| G-B2-L47-G2S | ok | 42 | 42 | mittel | keiner |  | am_druck_pruefen |
| G-B2-L48-WH1S | ok | 16 | 16 | eigenstaendig | keiner |  |  |
| G-B2-L48-WH2F | ändern | 33 | 31 | eigenstaendig | ersetz | 1783: mit und ohne kurzes i; -re- mit wechselnder Vokallänge; ě durch ĕ ersetzt | am_druck_pruefen |
| G-B2-L49-G1F | ändern | 44 | 37 | eigenstaendig | ersetz | 1783: fer! widerspricht nur |  |
| G-B2-L49-G2F | ok | 42 | 42 | mittel | keiner |  |  |
| G-B2-L50-WH1F | ändern | 30 | 24 | eigenstaendig | ersetz | 1783: bonus kein -er-Beispiel |  |
| G-B2-L50-WH2F | ok | 46 | 46 | mittel | keiner |  |  |
| G-B2-L50-WH2S | ok | 33 | 33 | eigenstaendig | keiner |  |  |

Bemerkungen zu Einzelfällen (Zusammenführungen, Auslegungen):

- G-B1-L13-G1F: ChatGPT-Satz "Im Indikativ Perfekt Aktiv lernst du diese sechs Endungen." in den vorhandenen Endungssatz eingearbeitet (Satzanfang); Betonungssätze wörtlich nach 1780.
- G-B2-L27-G2F: Der ChatGPT-Satz zur deutschen Bauform ist in 1780 sprachlich verstümmelt; Wortlaut nach 1788 ("Präteritum von werden + Partizip II" bzw. "Präsens von werden + Partizip II + werden") gefasst.
- G-B2-L29-G2F: Buchform "cum duōbus mīlibus mīlitibus" unverändert (Auftrag); ChatGPT-Vorschlag "mīlitum" und Kühner-Verweis nicht übernommen; am Druck prüfen (Endung -um/-ibus; 900: nōn-gentēsimus gegen nongentēsimus).
- G-B2-L38-G1S: ōrāvērunt mit Längenzeichen im ersten o (von ChatGPT 1782 freigegeben, gedeckt durch buchbeispiele[0]); Satz zu nē ... parceret ist ein Fragment, bis der Druck vorliegt.
- G-B2-L41-G2S: ChatGPT-Anweisung "Nur streichen, schon domī sprengt die Pauschalregel" so gelesen: nur die Pauschalfassung des Merksatzes ersetzen, nichts weiter streichen.
- G-B1-L13-G1F/G1S/G2F: Abstand gegen den älteren `regel_alt` gemessen (G1F 24, G1S 24, G2F 30); gegen den Fassung-7-Text wären es die Vorschlagswerte 46/28/45 (vor Korrektur).

## B. Offene Fassung-7-Punkte aus 1785/1786 für Band 1 und 3 (Gesamt-Regeltext)

Wo ChatGPT in den Teilkarten Buchverweise („S.212“, „L4 Üb9“, „(Tabelle)“, „L17 Ü5b“ usw.) durch einen konkreten Ersatzsatz ersetzt, Abkürzungen auflöst (PFA, PC, AcI, Abl. abs.) oder Sachfehler korrigiert (B3-L51-G1F „wie alle Adjektive“, L05 Hilfsverb → Bindewort, L24-G1S Nebensatz-Merksatz usw.), ist dieselbe Ersetzung auch im Gesamt-Regeltext des Schritts gemacht (Basis: Fassung-7-Text, Teilersetzung mit Einmaligkeitsprüfung). `regel_alt` blieb (Fassung 6), der Fassung-7-Text steht in `regel_alt_f7`. 14 Schritte (L13 steht unter A): 
| Schritt | Abstand F7 | Abstand F8 | Klasse | Quelle | regel_offen |
|---|---|---|---|---|---|
| G-B1-L01-G2F | 33 | 29 | eigenstaendig | 1785: #1 Nomen/Substantiv, #3 Nom. Sg. ausgeschrieben und "häufig", #4 Übungsverweise durch Aufgabensätze |  |
| G-B1-L04-G2F | 36 | 33 | eigenstaendig | 1785: Vergleich auf Präsens Indikativ Aktiv begrenzt; Üb9-Verweis durch Aufgabensatz; (ī)-Etiketten durch "mit kurzem i" ersetzt | am_druck_pruefen, braucht_tabelle_oder_beispiel |
| G-B1-L05-G2S | 28 | 25 | eigenstaendig | 1785: esse als Bindewort (Kopula); Faustregel nur auf Beispiele bezogen; L2-Verweis durch Aufgabensatz |  |
| G-B1-L15-G2F | 51 | 45 | mittel | 1785: S.212/S.213/Ü8 durch Aufgabensätze; "(Tabelle)" durch Aufzählung der sechs Perfektarten (Beispiele je Art: Tabelle, nicht erfunden) | braucht_tabelle_oder_beispiel |
| G-B1-L17-G1S | 46 | 40 | mittel | 1785: Grafik, "ihn", Ü5b/Ü6a/Ü5a und S.217 durch Sätze ersetzt, "stets" zu "hier" |  |
| G-B1-L19-G1F | 42 | 37 | eigenstaendig | 1785: Ü3/4, L8, L11, S.221 und Übersichtstabelle durch Aufgabensätze ersetzt | braucht_tabelle_oder_beispiel |
| G-B1-L20-G1S | 53 | 46 | mittel | 1785: L10, S.224, L20 Ü3 durch Sätze ersetzt; Zweck mit "oft" abgeschwächt |  |
| G-B1-L22-G1F | 39 | 38 | eigenstaendig | 1785: "siehe Tabelle" und S.229 durch Sätze ersetzt | braucht_tabelle_oder_beispiel |
| G-B1-L23-G1F | 40 | 37 | eigenstaendig | 1785: zwei Verfahren/(1)/(2) entfernt; S.231/232 und S.233 durch Sätze ersetzt; capere mit kurzem i | am_druck_pruefen, braucht_tabelle_oder_beispiel |
| G-B1-L24-G1S | 41 | 37 | eigenstaendig | 1785: Nebensatz-Merksatz, S.235, Ü3, L18-Verweis, T7 ersetzt; Schluss auf die zwei Arten eingeschränkt | braucht_tabelle_oder_beispiel |
| G-B1-L24-G2S | 39 | 32 | eigenstaendig | 1785: "fast stets" abgeschwächt; Tabellenverweis und Kürzel ausgeschrieben | braucht_tabelle_oder_beispiel |
| G-B3-L51-G1F | 27 | 28 | eigenstaendig | 1786: Sachfehler "wie alle Adjektive" korrigiert; "Meist hängst du -issim- an"; Versalien | braucht_tabelle_oder_beispiel |
| G-B3-L53-WHS | 32 | 25 | eigenstaendig | 1786: Punkt-2/Punkt-3-Verweise ersetzt, PFA/PC/Abl. abs. ausgeschrieben, Absichtssätze nach ChatGPT | braucht_tabelle_oder_beispiel |
| G-B3-L68-G2S | 53 | 46 | mittel | 1786: AcI ausgeschrieben, Beispielübersetzung, quibus lēctīs und Vergleichsbezug ergänzt |  |

- G-B1-L17-G1S: "Merkhilfe: ... Gefühlsverben“ (Grafik ...)." : der Punkt vor "Kopf und Herz" ersetzt die Klammer; der ChatGPT-Satz "L17 Ü6a und Nur-Regel -> Wer handelt? ..." ersetzt den Nur-Satz wörtlich.
- G-B3-L51-G1F: ChatGPT schreibt "Adjektive der dritten Deklination"; im Text steht durchgehend "konsonantische Deklination", deshalb diese Bezeichnung beibehalten.
- G-B3-L53-WHS: "PC und Ablativus absolutus auch einzeln erläutern" (1786) nicht umgesetzt: wäre neuer Inhalt.

## C. Teilkarten (Feld `teilkarten`)

Je Schritt eine Liste {nr, titel, text}, bei Tabellenwunsch zusätzlich `darstellung` = „tabelle“ (Text unverändert, keine Tabelle erfunden); Zusatzfelder `teilkarten_stand` = „F8, ChatGPT geprüft“ und (bei 7 Schritten) `teilkarten_hinweis` mit dem, was ChatGPT zusätzlich verlangt und was nicht ohne neuen Inhalt umsetzbar ist. Ausgangspunkt `regelkarten_teilung.json`; darauf automatisch alle Ersetzungen des Gesamttextes (A/B) angewendet, dann die Änderungen aus 1785/1786 (Titel, Verschiebungen, Streichungen von Doppelungen, zusätzliche Karte bei L29-G2F, Wegfall von #4 bei L32-G2S usw.). Der Hinweis „zu_lang_teilen“ ist aus `regel_offen` entfernt (alle 26). Karten sind keine bloßen Ausschnitte mehr: Titel, Zeilenumbrüche (L35-WHF) und einzelne Umstellungen sind redaktionell.

Ergebnis: 26 Schritte, 86 Teilkarten (Vorschlag: 26 Schritte, 84 Karten), 20 Karten mit darstellung = tabelle.

| Schritt | Wörter gesamt | Karten (Wörter) | Tabellenkarten | Hinweis |
|---|---|---|---|---|
| G-B1-L01-G2F | 242 | Nomen, Substantiv und Deklination (70); Der Bauplan eines Substantivs (56); Nominativ Singular: a- und o-Deklination (40); Artikel und Genus (62) | – |  |
| G-B1-L04-G2F | 247 | Konsonantische Konjugation mit kurzem i (66); Der Imperativ (59); Konjugation erkennen, Betonung (75); Verwechslungsfallen und Selbsttest (54) | 3 | Karte 3: Verbtypen einmal tabellarisch; Karte 4 als Selbsttest ohne Wiederholung der Tabelle (1786). |
| G-B1-L05-G2S | 170 | esse als Bindewort (Kopula) (33); esse als Vollverb (62); Attribut oder Prädikatsnomen (74) | – |  |
| G-B1-L13-G2F | 161 | Perfektstamm bei der konsonantischen Konjugation (47); Stammformen lesen (44); esse und posse (70) | 2, 3 |  |
| G-B1-L15-G2F | 184 | Dehnungsperfekt (70); Perfekt ohne Veränderung des Stammes (57); Geschafft: alle Perfektarten (57) | 3 | Karte 3: Übersicht der sechs Perfektarten mit je einem Beispiel als Tabelle darstellen (1785); Beispiele je Art nicht ergänzt. |
| G-B1-L17-G1S | 274 | Was ist ein AcI? (56); Wann steht ein AcI? (60); Übersetzen und unterscheiden (78); Zeitverhältnis: Gleichzeitigkeit (80) | – |  |
| G-B1-L19-G1F | 311 | Drei Gruppen: ein-, zwei- und dreiendig (75); Kongruenz und Endungen (92); Drei typische Endungen (42); Lernform und Überblick (80) | 1 |  |
| G-B1-L20-G1S | 197 | Possessivpronomina im Lateinischen (78); Reflexiv oder nicht? (64); Lateinisch genauer: suus oder eius (55) | – |  |
| G-B1-L22-G1F | 161 | Plusquamperfekt Aktiv (70); -erant und -ērunt im Vergleich (32); Weitere Formen: velle, nōlle, mālle, īre (59) | 3 |  |
| G-B1-L23-G1F | 247 | Futur I der i- und konsonantischen Konjugation (79); Formen von agere und capere (41); esse und posse (42); velle, nōlle, mālle und īre (85) | 2, 3, 4 |  |
| G-B1-L24-G1S | 299 | Beiordnung und Unterordnung (67); Adverbialsatz und Sinnrichtungen (73); dum und postquam: Zeitverhältnis (81); Nebensätze erkennen (78) | 2 | Karte 2: die vier bisherigen Sinnrichtungen (kausal, konditional, konzessiv, temporal) als Tabelle (1785). |
| G-B1-L24-G2S | 166 | Futur II (84); Alle Tempora im Überblick (82) | 2 |  |
| G-B2-L27-G2F | 182 | Imperfekt Passiv (62); Futur I Passiv: a- und e-Konjugation (73); Futur I Passiv: i- und konsonantische Konjugation (47) | 3 |  |
| G-B2-L29-G1S | 164 | Substantiv als Prädikativum (74); Adjektiv als Prädikativum (90) | – |  |
| G-B2-L29-G2F | 197 | 11 bis 19 (69); Zehner von 20 bis 90 (30); Hunderter (51); 1000, 2000 und 2359 (47) | 1, 2 |  |
| G-B2-L30-G1F | 182 | PPP bilden (56); Unregelmäßiges PPP und Stammformen (74); Das PPP als Adjektiv (52) | 3 |  |
| G-B2-L32-G1S | 194 | Das PC als Attribut (51); Vorzeitigkeit und Wortstellung (55); Wörtlich oder als Relativsatz (88) | – |  |
| G-B2-L32-G2S | 146 | PC als Adverbiale (57); Zeit oder Grund? (53); Hat das Partizip ein Bezugswort? (36) | – |  |
| G-B2-L34-G2S | 194 | Beiordnung (100); Präpositionalausdruck (52); Ablativ der Empfindung (42) | 3 | Karte 3: weitere Beispiele als Tabelle (1786); die Formentabelle des Schritts (timōre impulsus, īrā mōtus, amōre incēnsus) liefert sie. |
| G-B2-L35-WHF | 190 | Zeiten aus dem Präsensstamm (86); Zeiten aus dem Perfektstamm (Aktiv) (61); Passiv mit dem Partizip Perfekt Passiv (PPP) (52) | 1, 3 |  |
| G-B2-L36-G2F | 156 | Konjunktiv Plusquamperfekt Aktiv (84); Konjunktiv Plusquamperfekt Passiv (16); Die drei Modi (56) | – |  |
| G-B2-L38-G1S | 179 | Wunsch und Aufforderung mit ut oder nē (85); Absicht mit ut oder nē (38); Folge mit ut oder ut nōn (56) | – | Zusätzlich verlangt 1786 eine Wiederholungstabelle Sinn / positiv / negativ (Wunsch, Final, Konsekutiv); nicht erfunden, App-Aufgabe. Karte 1 bleibt ein Fragment (nē ... parceret), bis der Druck vorliegt. |
| G-B2-L43-GS | 208 | Aufbau des Ablativus absolutus (49); Unterschied zum PC (57); Übersetzen, Sinnrichtung, Zeitverhältnis (52); Zusätze und aktive Übersetzung (50) | – |  |
| G-B3-L51-G1F | 176 | Die drei Steigerungsstufen (36); Komparativ (62); Superlativ (76) | 3 | Karte 3: Vergleichstabelle mit -ior/-ius, -issimus und -rimus (1786); nicht erfunden, App-Aufgabe. |
| G-B3-L53-WHS | 214 | Passivformen mit dem Partizip Perfekt Passiv (PPP) (31); Zeitverhältnisse der Partizipien (33); Attribut und Adverbiale (65); Übersetzungsarten (85) | 1 | Karte 1: Tabelle mit ausgeschriebenen Zeiten und Modi (1785); "PC und Ablativus absolutus auch einzeln erläutern" (1786) nicht umgesetzt (neuer Inhalt). |
| G-B3-L68-G2S | 242 | Verschränkter Relativsatz mit AcI (73); Übersetzungsmöglichkeiten beim AcI (97); Verschränkung mit dem Ablativus absolutus (39); Ablativ des Vergleichs und freier Hauptsatz (62) | – |  |

Änderungen gegenüber dem Vorschlag, die über Satzersetzungen hinausgehen: L01-G2F #4 Endungsmerksatz gestrichen (Doppelung zu #2); L04-G2F #1 neuer Titel, #3 Tabelle, #4 als Selbsttest; L05-G2S neue Titel, „Geschafft!“ entfernt; L13-G2F colere-Reihe nur einmal; L19-G1F #3 Titel „Drei typische Endungen“ und Wiederholungssatz am Ende gestrichen; L22-G1F #2 Titel; L23-G1F #1 Titel; L29-G1S prīmus/ūnus von #1 nach #2 verschoben; L29-G2F vier Karten (#3 Hunderter, #4 „1000, 2000 und 2359“, Zwischenüberschrift „100 bis 999“ nur in der Karte); L32-G2S drei Karten (#4 entfällt, Satz „Übe die Übersetzung jetzt am Beispiel mit Carneades.“ am Ende von #3); L35-WHF #2/#3 Passiv-Einstieg nach #3 verschoben, Perfektendungen und Personalendungen als eigene Zeile abgesetzt; L36-G2F drei Karten (Aktiv / Passiv / drei Modi); L38-G1S neue Titel; L43-GS #4 Titel; L51-G1F Versalien und doppelte Überschrift („Komparativ:“, „Superlativ:“) in den Karten gestrichen; L53-WHS vier Karten (#1 Passivformen, #2 neue Karte „Zeitverhältnisse der Partizipien“, #3, #4); L68-G2S #2 Beispielsatz mit Übersetzung wieder sichtbar.

## D. Druckprüfliste

`druckpruefliste_f8.md` und `.json`: 23 Stellen (Band 1: 5, Band 2: 17, Band 3: 1), nach Band und Seite sortiert, durchnummeriert. Inhalt: alle Stellen aus 1787/1788, die noch offenen Stellen aus `korrekturen_offen.md` Abschnitt „Feinarbeit 9“ (Überschneidungen zusammengelegt, Quelle je Stelle genannt; B1 L21 G2 F steht nur dort) und Band 3 Lektion 63 Seite 126 (Sammelzeile cūrāre/dare/suscipere/trādere mit „(m. Gerundivum im Akk.)“). Je Stelle: Kennung, Band, Seite, Suchanker, was laut Abschrift dort steht, fachlich erwartet, was am Druck festzuhalten ist, Quelle. 1788 trennt L45 G1 S / G2 Sa / G2 F und L32 G2 S / L32 GESCHAFFT; sie stehen deshalb als eigene Einträge.

Die Schritte der Liste tragen in lernziele.json `am_druck_pruefen` in `regel_offen` bzw. (Wörter) den Vermerk aus Fassung 7. Zusätzlich markiert: Schritte, bei denen ChatGPT einen Ersatz ausdrücklich vom Druck abhängig macht (L13-G1F, L29-G2F, L38-G1S „Fragment“).

## E. Prüfungen (Skript pruefen_f8.py)

| Prüfung | Ergebnis |
|---|---|
| Summen unverändert (768 Einträge: 205 Grammatikschritte, 496 Kann-Ziele, 67 Wortschatz-Ziele) | bestanden: {'eintraege': 768, 'schritt': 205, 'kann': 496, 'wortschatz': 67} |
| Kennungsmengen und Reihenfolge identisch zu Fassung 7 | bestanden |
| lemmata.json und woerter.json byte-gleich zu Fassung 7 | bestanden |
| Feld-Diff 7 → 8: nur erlaubte Felder, nur Grammatikschritte | bestanden (Verstöße: 0) |
| Geänderte Einträge = die 94 gebauten Schritte (80 + 14) | bestanden |
| Längenzeichen: Wortstücke mit Längen-/Kürzezeichen aus regel_alt (und regel_alt_f7) stehen im neuen Regeltext | bestanden bis auf die erlaubten Ausnahmen (unten); unerlaubte Abweichungen: 0 |
| Abstand je Schritt neu berechnet = gespeicherter Wert | bestanden |
| Abstand: kein Schritt ab 55 | bestanden (Liste leer) |
| Teilkarten: jede lateinische Form (Wortstück mit Längenzeichen) des Gesamttexts kommt in den Karten vor | bestanden (0 fehlend) |
| Teilkarten: kein Schritt mehr mit „zu_lang_teilen“ | bestanden |
| Neue Regeltexte ohne ě (Hatschek) und ohne „(ī)“-Bezeichnung | bestanden |

Erlaubte Abweichungen bei den Längenzeichen:
- G-B1-L23-G1F: „ī“ – Bezeichnung „(ī)“ durch „mit kurzem i“ ersetzt (deutsche Bezeichnung)
- G-B2-L36-G1F: „ī“ – Bezeichnung „(ī)“ durch „mit kurzem i“ ersetzt (deutsche Bezeichnung)
- G-B2-L38-G1S: „orāvērunt“ – ōrāvērunt freigegeben (1782)
- G-B2-L48-WH2F: „agěris“ – ě (Hatschek) -> ĕ
- G-B2-L48-WH2F: „ī“ – Bezeichnung „(ī)“ durch „mit kurzem i“ ersetzt (deutsche Bezeichnung)

ě-Fundstellen im Bestand (nur melden): G-B2-L48-WH2F (regel_alt, Band 2). In Band 1 und 3 gibt es keine Fundstelle im Regeltext, in regel_alt, regel_alt_f7, formen, buchbeispiele oder text; im neuen Regeltext steht kein ě (Skriptprüfung). G-B2-L48-WH2F: `regel_alt` enthält „agěris“ (nicht geändert, wie beauftragt).

### Abstand (alle 205 Schritte)

Verteilung: eigenstaendig 112, mittel 93; nah (ab 55): 0. Schritte ab 55: keine.
Von den 94 neu gebauten Schritten: Höchstwert 51, Mittel 35.2; die übrigen 111 Schritte (Fassung 7) unverändert, Höchstwert 54.

### Teilkarten über 90 Wörter

G-B1-L19-G1F #2 (92 Wörter), G-B2-L34-G2S #1 (100 Wörter), G-B3-L68-G2S #2 (97 Wörter). Gründe: ChatGPTs eingefügte Aufgaben-/Beispielsätze (L19-G1F #2, L68-G2S #2) bzw. Beispielsatz mit Übersetzung (L34-G2S #1); nicht weiter geteilt, um die von ChatGPT vorgegebene Kartenzahl zu behalten. Alle übrigen Karten haben höchstens 90 Wörter.

### Restverweise (Muster in allen 205 Regeltexten und allen Teilkarten; nicht selbst geändert, außer ChatGPT hat einen Ersatz genannt)

Gezählt in den Regeltexten: Grafik/Bild: 1, Kasten: 1, L<Zahl> G: 13, Randhinweis/-merksatz: 1, S.<Zahl>: 6, T<Zahl>: 4, Tabelle: 17, siehe Tabelle: 3, siehe/unter Formen: 42, Ü<Zahl>: 22, Üb: 3.
Teilkarten: nur 1 Treffer (L23-G1F #1 „Als Bild: ...“ ist ein Falschtreffer, das a-Kamel ist ein Merkbild, kein Verweis). Alle Treffer in den Teilkarten sind damit Verweise der Art „unter Formen“, die absichtlich bleiben (die App zeigt die Formen mit).

Treffer außer „unter/siehe Formen“ und „Tabelle“ (Schritt – Muster – Kontext), alle in Schritten, die nicht zu den 94 gehören oder nicht von ChatGPT 1780-1786 behandelt wurden:

- G-B1-L03-G2S – Ü<Zahl> – „…dung verrät dir den Kasus (L3 Ü7). Statt eines Artikels passt …“
- G-B1-L05-G1F – L<Zahl> G – „…wie bei a- und o-Deklination (L1 G2 F): Ein Basisteil, hier Stam…“
- G-B1-L05-G1F – L<Zahl> G – „…sus liefert der Zusammenhang (L3 G2 F). Merke: Auf -(o)r endende…“
- G-B1-L05-G2F – Üb – „… es-te! „seid!“ im Plural (L5 Üb7b). Zu den „Komposita“: esse i…“
- G-B1-L06-G1S – S.<Zahl> – „…ersetzen, danach das Subjekt (S.193 oben).…“
- G-B1-L06-G1S – Ü<Zahl> – „…mt es auf die Endungen an (L6 Ü4). Zum Übersetzen empfiehlt si…“
- G-B1-L06-G2F – L<Zahl> G – „…ndem man die Formen von esse (L5 G2 F) an pot- anfügt: pot-es – …“
- G-B1-L08-G2S – S.<Zahl> – „…Der zweite Geschafft!-Kasten (S.199) zählt alle sechs Kasus des L…“
- G-B1-L08-G2S – Kasten – „… Wovon? Der zweite Geschafft!-Kasten (S.199) zählt alle sechs Kasu…“
- G-B1-L09-G1S – Üb – „…inter dem Tempel“ (Dativ) (L9 Üb1). Merke: Präposition, Bedeutu…“
- G-B1-L10-G2S – Ü<Zahl> – „…ei mehreren). Drei Fälle (L10 Ü6): ea serva ergibt „diese Skla…“
- G-B1-L11-G1F – Ü<Zahl> – „…eden (gladiātōr-ēs bon-ī; L11 Ü2, Ü3). Bei manchen Adjektiven …“
- G-B1-L11-G1F – Ü<Zahl> – „… (gladiātōr-ēs bon-ī; L11 Ü2, Ü3). Bei manchen Adjektiven schi…“
- G-B1-L11-G1F – Ü<Zahl> – „…iō – „mit großer Freude“ (L11 Ü4c). Merke: Du benutzt die Endun…“
- G-B1-L11-G1S – L<Zahl> G – „…Genau wie ein Substantiv (L5 G2 S Geschafft!) kann ein Adjek…“
- G-B1-L11-G+F – Üb – „…ntivierung des Adjektivs (L11 Üb5).…“
- G-B1-L12-G1F – L<Zahl> G – „…ie ein Substantiv im Ablativ (L8 G1 F, G2 S); mögliche Wiedergab…“
- G-B1-L12-G2F – Ü<Zahl> – „…uae. Achtung, mehrdeutig (L12 Ü7): quae ist Nominativ im Femin…“
- G-B1-L12-G+S – Ü<Zahl> – „…ie“, ea, quae „das, was“ (L12 Ü7).…“
- G-B1-L12-G+S – L<Zahl> G – „… Plural als Substantiv (siehe L11 G+ F): Videō ea. – „Ich sehe di…“
- G-B1-L14-G1F – siehe Tabelle – „… man beide ähnlich wie velle (siehe Tabellen).…“
- G-B1-L14-G2S – Ü<Zahl> – „…, es entsteht ein Verbot (L14 Ü5).…“
- G-B1-L15-G1F – L<Zahl> G – „…ätzlich zum v- und u-Perfekt (L13 G1 F, G2 F) gibt es vier weiter…“
- G-B1-L16-G1S – Ü<Zahl> – „…dem Präteritum übersetzt (L16 Ü7b). Zeitstrahl: Das Imperfekt s…“
- G-B1-L18-G1F – L<Zahl> G – „… (zu den Perfektstämmen siehe L15 G1 F, G2 F; L14 G2 F; L13 G1 F,…“
- G-B1-L18-G1F – L<Zahl> G – „…stämmen siehe L15 G1 F, G2 F; L14 G2 F; L13 G1 F, G2 F): vocāv-is…“
- G-B1-L18-G1F – L<Zahl> G – „…ehe L15 G1 F, G2 F; L14 G2 F; L13 G1 F, G2 F): vocāv-isse, vēn-is…“
- G-B1-L18-G1S – S.<Zahl> – „…Geschafft! (S.219): Du kennst nun zwei Infiniti…“
- G-B1-L18-G1S – Ü<Zahl> – „…nnst nun zwei Infinitive (L18 Ü4). Der Infinitiv Präsens nennt…“
- G-B1-L20-G2S – S.<Zahl> – „…orm von is, ea, id (L10 G2 S; S.225). Merke dir diese Gruppe geme…“
- G-B1-L20-G2S – L<Zahl> G – „…passende Form von is, ea, id (L10 G2 S; S.225). Merke dir diese G…“
- G-B1-L20-G3S – Ü<Zahl> – „… reflexiv ist oder nicht (L20 Ü6, 7). Ist es reflexiv, setzt m…“
- G-B1-L20-G3S – L<Zahl> G – „…Auch im AcI (L17 G1 S) wird unterschieden, ob ei…“
- G-B1-L21-G2F – Ü<Zahl> – „…rativpronomen is, ea, id (L21 Ü3).…“
- G-B1-L22-G1S – Ü<Zahl> – „…es vergangenes Geschehen (L22 Ü3). Beispiel: Aenēās ex urbe Tr…“
- G-B1-L23-G1F – Grafik/Bild – „…- + Endung (-m, -t usw.). Als Bild: Ein einzelnes a-Kamel führt …“
- G-B1-L24-G2F – siehe Tabelle – „…Perfektarten gleich gebildet (siehe Tabelle) und gilt auch für esse, poss…“
- G-B3-L52-G1F – siehe Tabelle – „… Superlativ von der Regel ab (siehe Tabellen). Diese Sonderformen deklini…“
- G-B3-L52-G1F – L<Zahl> G – „…auch freier wiedergeben (vgl. L51 G1 S), z. B. plūrima = „sehr vi…“
- G-B3-L52-G2S – S.<Zahl> – „… dabei ein „als“. Geschafft! (S.140): Die Rubrik fasst die Aufgab…“
- G-B3-L54-G1S – Ü<Zahl> – „…ltnissen im AcI zusammen (L54 Ü3). Merke: Inf. Präs. → Gleichz…“
- G-B3-L54-G3S – Ü<Zahl> – „… Fragesatz kommt das vor (L54 Ü6). Geschafft!: In der Tabelle …“
- G-B3-L55-G2S – Ü<Zahl> – „…ten Gerundium oft besser (L55 Ü5, Ü6).…“
- G-B3-L55-G2S – Ü<Zahl> – „…Gerundium oft besser (L55 Ü5, Ü6).…“
- G-B3-L57-G1S – S.<Zahl> – „… an die 1. P. Pl. Geschafft! (S.150): Eine Übersicht stellt die F…“
- G-B3-L57-G1S – Ü<Zahl> – „…d wird genauso übersetzt (L57 Ü4b). Merke: Adeāmus! – „Lasst un…“
- G-B3-L57-G2F – Ü<Zahl> – „… num kann ali- entfallen (L57 Ü7d). Merke: sī, nē, nisī, num → …“
- G-B3-L57-G2F – T<Zahl> – „…ischen Interrogativpronomens (T3.4), die mit dem Relativpronomen…“
- G-B3-L57-G2F – T<Zahl> – „…vpronomen quis (ali- + -quis; T3.5); diese Formen gibt es nur im…“
- G-B3-L59-G1F – Ü<Zahl> – „…eshalb lernst du sie mit (L59 Ü3b): loquī, loquor, locūtus sum …“
- G-B3-L60-G2F – T<Zahl> – „…m man an das Relativpronomen (T3.4) die Silbe -dam hängt. Ausnah…“
- G-B3-L61-G1S – Ü<Zahl> – „… Adverb („groß“ → „sehr“; L61 Ü5a). Steht der Genitiv oder Abla…“
- G-B3-L66-G1F – T<Zahl> – „…umque an das Relativpronomen (T3.4) tritt, und steht in der Rege…“

Treffer „Tabelle“ (ohne den Satz „… stehen unter Formen“ gesondert gezählt): G-B1-L01-G3Fa; G-B1-L10-G1F; G-B1-L14-G1F; G-B1-L19-G2F; G-B1-L24-G2F; G-B2-L27-G1F; G-B2-L28-G1F; G-B2-L33-G1F; G-B2-L40-G1F; G-B2-L41-G1F; G-B2-L43-WHS; G-B2-L44-GESCHAFFT; G-B2-L45-GESCHAFFT; G-B3-L52-G1F; G-B3-L54-G1S; G-B3-L54-G3S; G-B3-L62-WHS.

## F. ChatGPT-Korrekturen, die nicht (vollständig) umgesetzt wurden

- **1780 G-B2-L27-G1F** – In `formen`: „konsonantische Konjugation mit kurzem i“ statt „kons. Konj. (ī)“. → Formentabellen sollten nicht angefasst werden (Auftrag); am_druck_pruefen. Regeltext enthält die Bezeichnung nicht.
- **1782 G-B2-L36-G1F** – „(ī) auch in Tabellen ersetzen“. → Wie oben; im Regeltext ersetzt, Tabellen (formen) und regel_alt nicht; am_druck_pruefen.
- **1781 G-B2-L29-G2F** – Beispiel „cum duōbus mīlibus mīlitum“, Genitiv-Erklärung, Kühner-Verweis. → Auftrag: Buchform mīlitibus im Regeltext belassen, am_druck_pruefen. Übernommen nur: Erklärsatz zu 2359 (mīlitēs), Endziffer-8/9- und Zehnerformulierung. Die Genitiv-Erklärung („nach substantivischem mīlia der Genitiv“) widerspricht der Buchform und fehlt deshalb.
- **1780 G-B2-L26-G2F** – Merkteil zur konsonantischen Deklination „separat behalten“. → Merkteil steht weiter im selben Regeltext (mit dem Satz „Diese Endungen geben oft einen Hinweis auf das Geschlecht.“); nicht als eigener Schritt/Karte abgetrennt (keine Teilung vorgesehen).
- **1780/1788 G-B2-L27-G2F** – Satz zur deutschen Bauform (in 1780 sprachlich verstümmelt). → Sinngemäß nach 1788 gefasst („Präteritum von werden + Partizip II“, „Präsens von werden + Partizip II + werden“).
- **1780 G-B1-L13-G1F** – Satz „Im Indikativ Perfekt Aktiv lernst du diese sechs Endungen.“ → Stelle unklar (steht vor den Betonungssätzen); in den vorhandenen Endungssatz eingearbeitet („Im Indikativ Perfekt Aktiv setzt du an den Perfektstamm eigene Endungen“), Betonungssätze wörtlich.
- **1783 G-B2-L41-G2S** – „Nur streichen, schon domī sprengt die Pauschalregel.“ → Mehrdeutig; gelesen als: nur die Pauschalfassung des Merksatzes durch ChatGPTs eingeschränkten Satz ersetzen. Bitte gegenlesen.
- **1786 G-B3-L51-G1F** – „Adjektive der dritten Deklination“. → Im Text steht durchgehend „konsonantische Deklination“; Bezeichnung des Textes beibehalten.
- **1786 G-B3-L53-WHS** – „PC und Ablativus absolutus auch einzeln erläutern“. → Wäre neuer Inhalt; nicht erfunden (nur Abkürzungen ausgeschrieben, Passiv- und Zeitverhältnis-Karte getrennt).
- **1780-1786, 16 Schritte** – Tabellen verlangt (siehe Spalte „Tabellenkarten“ in C und `regel_offen` braucht_tabelle_oder_beispiel): L04-G2F, L13-G2F, L15-G2F, L19-G1F, L22-G1F, L23-G1F, L24-G1S, L24-G2S, L27-G2F, L29-G2F, L30-G1F, L34-G2S, L35-WHF, L38-G1S, L51-G1F, L53-WHS. → Wie beauftragt: Text belassen, `darstellung` = „tabelle“ bei der Karte (bzw. Hinweis im Schritt), keine Tabelle erfunden. Besonders: L15-G2F (sechs Perfektarten „je ein Beispiel“: nur die Namen im Text, Beispiele fehlen), L38-G1S (Wiederholungstabelle Sinn/positiv/negativ ist keiner einzelnen Karte zuordenbar → nur `teilkarten_hinweis`), L51-G1F und L53-WHS (Tabellen nicht vorhanden).
- **1782 G-B2-L37-G1S** – „Teilen ja“ (in 1786 optional: „cum mit Indikativ“ / „sobald und die Zeitenfolge“). → L37-G1S gehört nicht zu den 26 Schritten mit Teilkarten; keine Teilung angelegt.
- **1786 G-B2-L38-G1S** – Satz zu „nē … parceret“. → Nur das Fragment nach 1782 eingesetzt (regel_offen „fragment“), bis der Druck vorliegt.
- **1786 G-B2-L34-G2S** – „Lateinischen Ausgangssatz mit anzeigen“; „Weitere Beispiele als Tabelle“. → Ausgangssatz aus buchbeispiele des Schritts eingefügt; weitere Beispiele stehen in der Formentabelle des Schritts (timōre impulsus, īrā mōtus, amōre incēnsus) – dorthin verwiesen („Weitere Beispiele stehen unter Formen“), Karte als Tabellenkarte markiert.
- **1785 G-B1-L24-G1S** – (1786: Aeneas-Beispiel ohne lateinisches Gegenstück.) → Nur Feststellung, kein Auftrag; lateinischer Satz nicht ergänzt.

Nicht gefunden / unklar: keine Stelle konnte im Text nicht gefunden werden (alle 94 Schritte: jede Ersetzung genau einmal vorhanden, Skriptprüfung). Alle 80 ChatGPT-Einzelurteile aus 1780-1783 sind einem Schritt zugeordnet (32 ok, 48 ändern; Zuordnung 80 von 80); alle 26 Schritte aus 1785/1786 haben Teilkarten.

## G. Feld-Diff Fassung 7 → 8

| Datei | geänderte Einträge | Felder (Anzahl Einträge) |
|---|---|---|
| lernziele (nur Grammatikschritte) | 94 | regel 94, regel_abstand 83, regel_abstand_wert 94, regel_alt 77, regel_alt_f7 17, regel_offen 93, regel_offen_hinweis 35, regel_stand 94, teilkarten 26, teilkarten_hinweis 7, teilkarten_stand 26 |
| lemmata, woerter | 0 | byte-gleich |

Erläuterung: `regel_alt` neu bei den 77 Band-2-Schritten (Fassung-7-Text); `regel_alt_f7` bei den 17 Schritten mit schon vorhandenem älterem `regel_alt` (3 × L13, 14 × Band 1/3); `regel_abstand` ändert sich nur, wo die Klasse wechselt; `teilkarten_hinweis` nur bei 7 Schritten.

