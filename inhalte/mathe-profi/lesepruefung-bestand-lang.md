# Lesbarkeitsprüfung des Altbestands (lange Aufgabentexte)

Stand 29.11.2026. Quelle: `inhalte/themen/*.json`, Auswahl per `inhalte/mathe-profi/lesepruefung-bestand-lang.py`
(Text ab 200 Zeichen, Zahlenvarianten zusammengefasst). Es wurde nichts an Aufgaben geändert.
Position = Index in der Liste `aufgaben` der Datei (ab 0). Kategorien a–g wie im Auftrag.

## 1. Zahlen

- Geprüfter Bestand: `inhalte/themen/*.json` ohne die sechs Themen, die ein anderer Helfer liest
  (zahlen.rechengesetze, zahlen.potenzen_basis, zahlen.natuerlich, gleichungen.bruch, terme.umformen, terme.bruchterme).
- Aufgaben mit Text ab 200 Zeichen: **362**; nach Zusammenfassen der reinen Zahlenvarianten (Ziffern → #) **288 Vorlagen**
  in 58 Themen. Gelesen wurde je Vorlage eine Aufgabe, dazu die Erklärung der Lernkarte und die Wörter früherer Karten
  desselben Themas.
- Stand: **alle 58 Themen vollständig durchgesehen**, bis zum letzten (zahlen.schranken).
- Ergebnis: **45 Tabellenzeilen**, davon **6 echte Mängel** und **39 Grenzfälle**. Eine Zeile kann mehrere Zahlenvarianten
  oder Geschwister-Aufgaben derselben Vorlage umfassen (die Spalte „Pos“ nennt sie). Die große Mehrheit der 288 Vorlagen
  (also über 240) ist ohne Beanstandung gelesen worden und steht nicht in der Tabelle.

Aufruf des Skripts: `python3 -I inhalte/mathe-profi/lesepruefung-bestand-lang.py --zaehlen` (nur Zahlen) oder `--liste`
(alle Vorlagen mit Text, Optionen, Lösungsweg, Hinweis; optional Themennamen als weitere Argumente).

## 2. Funde je Thema (alphabetisch)

| Thema | Lernkarte | Pos | Textanfang | Kat. | Einstufung | Vorschlag |
|---|---|---|---|---|---|---|
| abbildungen.aehnlichkeit | anwendung | 245, 247 (+2 Varianten je) | Daumensprung: Dein Arm ist 65 cm lang, deine Au… | g, f | echter Mangel | Hinweis „Das Auge ist S“ widerspricht dem Text (Augenabstand soll parallele Strecke sein, Spitze ist der Daumen); Hinweis berichtigen, Situation in zwei Sätzen erklären |
| abbildungen.aehnlichkeit | strahlensatz1 | 157 | Zwei Strahlen mit Scheitel S werden von drei Paralle… | c | echter Mangel | „Abschnitte (von S aus) 2, 3, 5 cm“ ist nach der Erklärung („Abschnitte ab S“ = Abstände von S) als 2/3/5 cm Abstand lesbar, die Lösung rechnet Teilstücke (Summe 10); eindeutig formulieren |
| abbildungen.aehnlichkeit | strahlensatz1 | 160 | Zwei Strahlen mit Scheitel S werden von drei Paralle… | c | Grenzfall | gleiche Mehrdeutigkeit, Ergebnis aber in beiden Lesarten 8,5; „Abstände von S“ schreiben |
| abbildungen.aehnlichkeit | aehnlich | 118 | Papierformate wie DIN A4 sind so gebaut, dass Länge … | b | Grenzfall | √2 kommt in der Erklärung nicht vor (Stoff früherer Klasse, Taschenrechner nötig); Hinweis auf √2 als „etwa 1,41“ ergänzen |
| abbildungen.kongruenz | achsenspiegelung | 26 | Eine Billardkugel liegt bei A(1 \| 3) und soll über die Ban… | g | Grenzfall | Hinweis nennt „Einfallswinkel gleich Ausfallswinkel“, Erklärung nur Spiegeln an Achse; Lösungsweg trägt, Hinweis kann ersetzt werden durch „Spiegle B an der Bande“ |
| abbildungen.kongruenz | eigenschaften | 222 | Zwei Spiegelachsen schneiden sich in S unter 40°. Ein… | g | Grenzfall | Lösungsweg nutzt „zwei Spiegelungen an sich schneidenden Achsen = Drehung um doppelten Winkel“, die Karte lehrt nur parallele Achsen (= Verschiebung); Satz ergänzen |
| abbildungen.vektoren | punkt_berechnen | 195 | A(0 \| 0), B(6 \| 0) und C(2 \| 4) sind drei Ecken eines Par… | d, b | Grenzfall | „Wievielmal so groß“ (Fläche?) unklar, drei mögliche vierte Ecken verlangen mehr als die Karte (nur ABCD in dieser Reihenfolge); „Flächeninhalt“ ergänzen |
| bruch.brueche | kgv | 468 | Drei Läufer starten gemeinsam. Für eine Runde brauc… | g, b | Grenzfall | Karte zeigt kgV nur für zwei Zahlen; hier drei Zahlen und Umrechnung in Runden; Hinweis „kgV auch für drei Zahlen: Reihen aller drei Zahlen aufschreiben“ |
| daten.darstellen | irrefuehrend | 235 | In einem Bild-Diagramm soll ein Wert doppelt so groß… | b, d | Grenzfall | „Bild-Diagramm“ wird weder erklärt noch gezeigt, die Karte behandelt nur abgeschnittene Achsen; Satz „Ein Bild-Diagramm zeigt Werte durch Bildchen“ ergänzen |
| daten.kennwerte | mittel_tabelle | 102 | An einer Schule zahlen 55 % der Kinder 8 € Kopierge… | g | Grenzfall | Hinweis sagt „wieder mit 100 Kindern“, vorher ist davon nirgends die Rede; „wieder“ streichen |
| daten.stichproben | fehlerquellen | 150 | Um ehrliche Antworten zu bekommen, würfelt jeder Be… | d, g | Grenzfall | Verfahren und Rechnung mit Teilanteilen (5/6 · p + 1/6) werden von der Karte nicht vorbereitet; Stufe 3 mit mehreren Schritten, Grenze zur Überforderung |
| daten.stichproben | hochrechnen | 76 | In einem See werden 60 Fische markiert. Beim zweite… | d, g | Grenzfall | Gesucht ist die Grundgesamtheit (Karte: Anteil mal Grundgesamtheit); drei Fänge hintereinander, Zwischenschritt „die 44 werden nun auch markiert“ ist nötig; Hinweis „Anteil markierter Fische im dritten Fang gilt für alle Fische“ |
| daten.stichproben | repraesentativ | 112 | Bei einer Umfrage sind von 100 befragten Erwachsene… | g | Grenzfall | Hinweis „Gewichte die Gruppen“: „gewichten“ ist nicht eingeführt; „Rechne, als wären es 3 Erwachsene und 1 Jugendlicher“ |
| daten.zweidimensional | ablesen | 34 | Messwerte (x: Lernzeit in h, y: Punkte): (1 \| 45), (2 \| 5… | f, d | Grenzfall | „Wie viele Punkte liegen über y = 60?“ benutzt „Punkte“ doppelt (Testpunkte und Punkte im Diagramm), in c) fehlt das Subjekt („haben mehr als 2 h gelernt“ – wer?); „Kinder“ und „Datenpunkte“ ergänzen |
| daten.zweidimensional | gerade | 94 | Die Ausgleichsgerade y = 8x + 25 schätzt die Testpun… | g | Grenzfall | Hinweis verlangt eine Ungleichung, die das Thema nicht einführt; „Probiere ganze Stundenzahlen aus“ als Weg anbieten |
| funktionen.grundbegriffe | graph_lesen | 255 | Zwei Graphen zeigen die Kosten zweier Handytarife. D… | e | Grenzfall | Text beginnt wie ein Verweis auf ein Bild („zeigen“), beschreibt die Graphen dann aber vollständig in Worten; „Zwei Graphen“ durch „Zwei Tarife werden als Graphen gezeichnet“ ersetzen oder Grafik beilegen |
| funktionen.grundbegriffe | nullstellen | 296 | Ein Gefrierschrank mit 200 l Inhalt steht in einem 2… | d | Grenzfall | Zwei überflüssige Angaben (200 l, 21 °C) auf einem sonst knappen Text; nur tragbar, wenn der Aufgabentyp Köder erlaubt |
| funktionen.trig | bogenmass | 25 | Auf einer Kreisbahn mit Radius 40 m läuft A einen Vi… | b | Grenzfall | „Mittelpunktswinkel“ wird in der Karte nicht eingeführt (dort: „Bogenlänge am Einheitskreis, zum Winkel gehörig“); „Winkel am Mittelpunkt“ schreiben |
| geometrie.konstruktion | gleichschenklig | 24 | Gleichschenklige Dreiecke sollen nur ganzzahlige Wi… | d | Grenzfall | „Winkelkombinationen“ unklar (Spitzenwinkel und Basiswinkel zusammen?), reine Abzählaufgabe ohne Bild; „Wie viele verschiedene Spitzenwinkel sind möglich?“ |
| geometrie.konstruktion | konstruierbar | 67 | Ein Dreieck hat den Umfang 20 cm, alle Seiten sind… | g | Grenzfall | Hinweis nennt „Dreiecksungleichung“, die Karte sagt „je zwei Seiten zusammen länger als die dritte“; Wort angleichen |
| geometrie.konstruktion | satz_kehrsatz | 134 | Auf Karten steht vorn eine Zahl und hinten eine Far… | d | Grenzfall | Vier-Karten-Aufgabe: „Vor dir liegen 4, 7, rot, blau“ sagt nicht, dass nur je eine Seite sichtbar ist; die Karte lehrt nur den Kehrsatz, nicht dieses Prüfen; Satz „Du siehst von jeder Karte nur die Oberseite“ ergänzen |
| geometrie.kreis | beweis | 75, 77, 90, 92, 100, 76, 83 | Beweis des Thalessatzes: (1) MA = MB = MC. (2) Die Dre… | a, e | Grenzfall | M, A, B, C, α, β, γ werden im Text nicht eingeführt, keine Grafik; ein Kind, das die Karte kennt, kann es ergänzen, aber die Aufgabe ist allein nicht lesbar; „M ist die Mitte von [AB], C liegt auf dem Kreis um M, α und β sind die Winkel bei A und B“ und die Figur beilegen |
| geometrie.kreis | beweis | 74, 79, 82 | Begründung der Tangentenkonstruktion von P aus: (1)… | b, g | Grenzfall | Tangentenkonstruktion und die Umkehrung „senkrecht auf dem Radius ⇒ Tangente“ stehen nicht in der Karte (dort nur: Tangente steht senkrecht auf dem Berührradius); Umkehrung in die Erklärung aufnehmen |
| geometrie.kreis | beweis | 93 | Beweis, dass ∠BMC = 2 · ∠BAC ist ([AB] Durchmesser,… | a, b | echter Mangel | α kommt in den Kärtchen vor, wird aber nirgends erklärt; die Aussage (Mittelpunktswinkel doppelt so groß wie Umfangswinkel) wird in der Karte nicht behandelt, keine Figur; „α = ∠BAC“ ergänzen, Figur beilegen |
| geometrie.kreis | tangente | 204 | Von P aus werden Tangenten an einen Kreis gelegt, B… | d, e, g | Grenzfall | Sechs Angaben (P, B, B′, T, X, Y) ohne Figur kaum vorstellbar; der Lösungsweg braucht „Tangentenabschnitte von einem Punkt sind gleich lang“, die Karte sagt nur, dass es zwei Tangenten gibt; Figur beilegen, Satz in Hinweis nennen |
| geometrie.winkelsaetze | beweisen | 260 | Beweis der Winkelsumme. Bringe die Kärtchen in die r… | a, e | Grenzfall | Dreieck ABC, α, β, γ und die Parallele p sind im Text nirgends eingeführt, keine Grafik (gleiches Muster wie Thales-Beweise in geometrie.kreis); „Im Dreieck ABC sind α, β, γ die Winkel bei A, B, C“ und Figur ergänzen |
| gleichungen.linear | klammern | 203 | (historisches Altersrätsel) „… ein Sechstel seines Lebens Kind, ein Zw…“ | d, g | Grenzfall | Altersrätsel mit fünf Angaben und Gleichung mit Bruchtermen (Hauptnenner 84); die Karte lehrt nur ganzzahlige Klammergleichungen; Stufe 3, bräuchte einen Hinweis „x/6 bedeutet ein Sechstel von x“ |
| gleichungen.ungleichungen | grafisch | 278 | Ein Läufer startet mit 10 km/h. Ein Radfahrer start… | a | echter Mangel | „Die Lösung hat die Form x < □“: x wird im Text nirgends eingeführt (Zeit seit dem Start des Läufers, in Stunden?), die Einheit der Lücke ist offen; „x ist die Zeit in Stunden seit dem Start des Läufers“ ergänzen |
| gleichungen.wurzel | sachaufgabe | 225 | Ein Stein wird aus einer Höhe fallen gelassen und s… | a | Grenzfall | t und h in der Formel „t = √(h : 5)“ werden im Text nicht benannt (die Karte tut es); „t = Fallzeit in s, h = Fallhöhe in m“ ergänzen |
| groessen.indirekt | graph | 197 | P liegt auf dem Graphen von f(x) = 12/x (x > 0). P, … | b | Grenzfall | „Lotfußpunkte“ ist ein nicht eingeführtes Fachwort (Bild liegt bei); „die Punkte auf den Achsen direkt unter und neben P“ |
| messen.koerper_darstellung | schraegbild | 142 | Ein Pool ist 8 m lang, 4 m breit und 1,5 m tief und… | a, b | echter Mangel | „(q = 1/2, ω = 45°)“: q und ω werden weder im Text noch in der Karte eingeführt (die Karte sagt nur „unter 45° und halb so lang“); dazu Maßstab 1 : 100 und ein Köder (48 000 l); „unter 45° und halb so lang“ schreiben |
| messen.kreisberechnung | zusammengesetzt | 242 | In einem Quadrat mit 2 cm Seitenlänge werden um zwe… | e, f | Grenzfall | Überlappung zweier Viertelkreise ist ohne Skizze kaum vorstellbar; Skizze beilegen |
| raum.pyramide_kegel_kugel | kegel_mantel | 166 | Eine Ameise läuft auf dem Mantel eines Kegels (s = … | g | Grenzfall | Lösungsweg benutzt sin 60°, die Karte bleibt bei Mantel, Sektor und Pythagoras; Hinweis „gleichschenkliges Dreieck mit 120° an der Spitze, halbieren“ oder Winkel 30°/60°/90° erklären |
| sonder.optimierung | sach | 156, 179 | Eine Bäckerei stellt x Kuchen und y Torten her. Ecken… | a | Grenzfall | „Bisher gilt G = 7x + 5y“: G wird nicht als Gewinn benannt (die anderen Aufgaben der Karte tun es); „Gewinn G“ schreiben |
| stochastik.bedingt | rueckschluss | 174 | 20 % der E-Mails sind Spam. Ein Filter markiert 80 … | g | Grenzfall | Hinweis enthält einen Sprachfehler („davon wirklich Spamen“); korrigieren zu „davon wirklich Spam“ (ähnlich #148: „ohne Befund“ für „kein Spam“ im Lösungsweg) |
| stochastik.mehrstufig | pi_schaetzen | 250, 252, 270 (+Varianten) | Der Viertelkreis (Radius 1) wird in 2 gleich breite S… | e, a | Grenzfall | „Höhe am linken/rechten Rand“ setzt eine Lage des Viertelkreises voraus (Mittelpunkt im Ursprung, Bogen oben), die nur das Bild der Karte zeigt, nicht der Text; Lage in einem Satz nennen oder Skizze beilegen |
| stochastik.mehrstufig | pfad_mult | 40 | Drei Personen werfen gleichzeitig je eine Münze. Wer… | g | Grenzfall | Lösungsweg beginnt mit dem verdrehten Satz „Niemand scheidet nur aus, wenn alle dasselbe werfen“; umformulieren („Niemand scheidet aus, wenn alle dasselbe werfen“) |
| stochastik.verknuepft | verknuepfen | 29 | Untersucht werden Fahrgäste eines Zuges. A: „hat einen… | d | echter Mangel | „nicht: hat einen Sitzplatz reserviert, aber: fährt in der 1. Klasse“ lässt sich als „nicht (A und B)“ oder als „nicht A und B“ lesen (Doppelpunkte statt Klammern); die richtige Antwort Ā ∩ B setzt die zweite Lesart voraus; eindeutig formulieren („nicht reserviert, aber 1. Klasse“) |
| stochastik.verknuepft | verknuepfen | 26 | Untersucht werden Fahrgäste eines Zuges. A: „hat einen… | d, b | Grenzfall | gleiches „aber nicht:“-Muster; die Lösung benutzt den Querstrich als „nicht“, den die Karte im Regelsatz nicht zeigt |
| stochastik.verknuepft | bedingt | 164, 166, 168, 171, 186, 189 | Die Tafel zeigt 200 Teilnehmende einer Umfrage. A: „l… | c, g | Grenzfall | Die Karte rechnet die Bedingung als Spalte B, die Aufgaben als Zeile A („Die Bedingung steht unten: hier A. Teile durch die Zeilensumme A“); „steht unten“ meint den Index, wird aber nicht gesagt; Wortlaut der Karte und der Aufgaben angleichen |
| terme.aufstellen | sachsituation | 193 | Ein Taxi kostet 4 € Grundpreis und 2 € je Kilometer… | d | Grenzfall | Sechs Bedingungen in zwei Sätzen („halb-halb“, „die gemeinsamen Kilometer auch“, „die letzten 4 km zahlt der, der länger fährt“); mit Aufzählung in Teilschritten (Grundpreis / gemeinsame Strecke / letzte Strecke) lesbarer, außerdem wird kein Term gefordert |
| terme.quadratische_extreme | optimierung | 192 | Ein rechteckiges Gehege wird an eine Stallwand gebau… | a | Grenzfall | „A(x)“ und „A maximal“: A wird im Text nicht als Flächeninhalt eingeführt (die Karte tut es); „Flächeninhalt A(x)“ schreiben |
| trigo.rechtwinklig | seiten | 17 | Ein Zylinder hat 3 cm Radius und 8 cm Höhe. M ist d… | e, f | Grenzfall | Dreieck QMR im Zylinder nur in Worten, ohne Skizze schwer vorstellbar (Figur liegt nicht bei); Skizze beilegen |
| stochastik.bedingt / stochastik.verknuepft | rueckschluss | 148 (bedingt), 396 (verknuepft), je x2 | 10 % der E-Mails sind Spam. Ein Filter markiert 80 % d… | g | Grenzfall | Antwortoptionen und Lösungsweg sprechen von „E-Mails ohne Befund“ und „Das Gerät arbeitet schlecht“, der Text von Spam und Filter (Reste einer Geräte-Vorlage); Wörter angleichen |
| zahlen.ganz | ordnen | 112 | Fünf verschiedene ganze Zahlen werden der Größe nach… | d | Grenzfall | Fünf Bedingungen in einem Block („kleinste −9, mittlere −2, größte 4, Summe −8, zweitkleinste so klein wie möglich“) für eine Karte, die nur „weiter links = kleiner“ lehrt; Stufe 3, evtl. Tabelle mit fünf Plätzen beilegen |

## 3. Muster, die sich wiederholen

1. **Beweis-Aufgaben ohne Figur und ohne eingeführte Bezeichnungen** (geometrie.kreis/beweis, geometrie.winkelsaetze/beweisen):
   Punkte und Winkel (M, A, B, C, α, β, γ, p) kommen im Text nicht vor, nur in der Erklärung samt Bild. Größte Gruppe
   (14 Aufgaben aus 4 Vorlagenfamilien), als Grenzfall eingestuft, weil ein Kind mit frischer Erklärung es ergänzen kann.
2. **Köder und Reste anderer Vorlagen**: überflüssige Angaben (Preis, Gewicht, Inhalt) sind in mehreren Aufgaben
   absichtlich; unproblematisch, solange der Text sonst kurz ist. Problematisch sind Reste, die den Text unlesbar machen
   (stochastik: „ohne Befund“/„Gerät“ bei E-Mails, Hinweis „Spamen“).
3. **Variable oder Größe nur in Schablone/Lösungsweg** (gleichungen.ungleichungen/grafisch „x < □“; sonder.optimierung G;
   terme.quadratische_extreme A(x); gleichungen.wurzel t, h): der Text benennt sie nicht.
4. **Nicht eingeführte Symbole aus der Fachsprache** (messen.koerper_darstellung „q = 1/2, ω = 45°“; groessen.indirekt
   „Lotfußpunkte“; geometrie.kreis „Mittelpunktswinkel“ in funktionen.trig).
5. **Mehrdeutige Formulierung** (stochastik.verknuepft „nicht: …, aber: …“; abbildungen.aehnlichkeit „Abschnitte (von S aus)“).
6. R1 (Rate mit nicht eingeführter Variablen) trat im geprüften Teil **nicht** auf; R2 (benannte Darstellung ohne Bild)
   zweimal als Grenzfall („Bild-Diagramm“ in daten.darstellen; der Text „Zwei Graphen zeigen…“ in funktionen.grundbegriffe).

## 4. Nicht geprüft

- Die sechs ausgeklammerten Themen (liest ein anderer Helfer).
- Aufgaben mit Text unter 200 Zeichen (der weitaus größere Teil des Bestands).
- Aufgaben mit Grafik: Die Grafik selbst (Inhalt, Beschriftung) wurde nicht angesehen, nur ob ein Text auf eine
  Darstellung verweist und ob eine `grafik` beiliegt. Ob die beiliegende Grafik zum Text passt, wurde nicht
  nachgeprüft (Ausnahme: Tabellen- und Säulenangaben, die ich im Text gegenrechnen konnte).
- Innerhalb einer Vorlage wurde nur **eine** Zahlenvariante gelesen. Varianten mit anderer Zahlenlage (z. B. Rundung,
  Einheiten) können andere Probleme haben.
- Rechenkorrektheit wurde nur dort mitgeprüft, wo sie zum Lesen nötig war (rund 60 Lösungen im Kopf nachgerechnet,
  dabei kein Rechenfehler gefunden); eine vollständige Rechenprüfung war nicht Auftrag.
- Die Erklärungen früherer Etappen wurden nur über ihre Wörterlisten (Begriffe) herangezogen, nicht im Wortlaut gelesen;
  Widersprüche zu früheren Etappen (Kat. c) können mir deshalb entgangen sein.
- Zusatzfelder der Erklärung (`fehler`, `fehler_bild`, Bildinhalte) wurden nicht gelesen.

## 5. Einschätzung der Zuverlässigkeit

- **Hohe Zuverlässigkeit** bei den sechs echten Mängeln: Jeder wurde am Text, an den Antwortoptionen, am Lösungsweg und
  an der Erklärung gegengelesen.
- **Mittel** bei den Grenzfällen: Ob ein Wort „Stoff früherer Klassen“ ist (Kat. b) und ob ein Kind eine fehlende
  Bezeichnung ergänzt (Kat. a bei Beweis-Aufgaben), hängt vom tatsächlichen Kind ab; ich habe im Zweifel Grenzfall
  vergeben. Kat. d („zu viele Bedingungen“) ist Ermessenssache.
- **Lücken**: Es ist wahrscheinlich, dass bei Vorlagen mit vielen Zahlenvarianten (z. B. stochastik.verknuepft/tafel_wkeit,
  sonder.optimierung/sach, daten.stichproben/repraesentativ) eine Variante ein Problem hat, das die gelesene nicht hat
  (z. B. bei Aufgaben, bei denen die Zahlen eine Sonderlage erzeugen). Das Skript kann diese Varianten mit `--liste`
  vollständig ausgeben, wenn jemand gezielt nachsehen will.
- Die dreizehn Rechnungen im Kopf sind keine Rechenprüfung. Ich habe keine Aufgabe geändert.
