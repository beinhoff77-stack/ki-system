# Lesepruefung Bestand 2: fünf Themen für Kind 2 (Klasse 8) vollständig gelesen

Prüf-Helfer, Branch `helfer-bestand-lesen-3`. Gelesen wurde der Live-Bestand in `inhalte/themen/` (Stand: Branch `lernen-app`, Commit e2d12377). Es wurde keine Aufgabe, keine Erklärung und keine andere Datei geändert; diese Datei und das Hilfsskript daneben sind neu. Alle Figurennamen aus Aufgaben stehen hier als „[Figur]“.

## 1. Was gelesen wurde und wie

Je Thema wurde zuerst die Erklärung aller Lernkarten gelesen (Ziel, Merke, je Etappe Regel, Einstieg, Schritte, Fehler, Wörter, Bildtyp). Danach wurde jede Vorlage (Gerüst) gegen die Erklärung ihrer Karte und der früheren Karten desselben Themas gelesen: Text, Antwortoptionen, Schablone, Hinweis im Feld, Tipp (H), Lösungsweg (W) und Grafikangabe. Stoff früherer Klassen gilt als bekannt. Maßstab waren die Vorgaben und Regeln in `inhalte/plan/aufgaben-vorgaben.md` und `inhalte/plan/aufgabentexte-regeln.md` und die Kategorien a bis i des Auftrags (a Variable oder Größe nicht eingeführt, b Fachwort oder Darstellung nicht eingeführt, c Widerspruch zur Erklärung, d überladen, e Verweis auf fehlende Grafik oder Tabelle, f unvorstellbare oder doppeldeutige Sachlage, g Tipp oder Lösungsweg nutzt Nicht-Eingeführtes oder erklärt anderes, h Antwortverrat durch Optionen, Schablone oder Tipp, i Lösung fachlich falsch oder nicht eindeutig).

**Wie Vorlagen erkannt wurden.** Als Gerüst gilt Aufgabentext, Antwortoptionen und Schablone, in denen alle Ziffernfolgen durch `#` ersetzt sind. Aufgaben mit gleichem Gerüst unterscheiden sich nur in Zahlen; von ihnen wurde die erste im Array gelesen. Die Spalte „Position“ nennt den Array-Index (0-basiert in `aufgaben[]`) der ersten Aufgabe und, wo mehrere Aufgaben betroffen sind, einige weitere Indizes und die Zahl der Aufgaben. Die Zahlen der Zusammenfassung zählen alle betroffenen Aufgaben, also auch Schwesteraufgaben mit gleichem Gerüst, jede Aufgabe nur einmal. Muster wurden zusätzlich per Suche über alle Aufgaben des Themas gezählt (Hinweis im Feld, Tabelle/Graph ohne Grafik, ℚ, ↦, „maximale“, Störangaben, Form-Vorgabe).

| Thema | Kind, Klasse | Aufgaben | Gerüste (gelesen) | Aufgaben mit Grafik | Karten |
|---|---|---|---|---|---|
| terme.potenzgesetze_ganzzahlig | Kind 2, Klasse 8 | 177 | 173 | 1 | 5 |
| funktionen.grundbegriffe | Kind 2, Klasse 8 | 393 | 347 | 74 | 9 |
| funktionen.linear | Kind 2, Klasse 8 | 445 | 383 | 35 | 11 |
| zahlen.intervalle | Kind 2, Klasse 8 | 185 | 178 | 13 | 4 |
| gleichungen.ungleichungen | Kind 2, Klasse 8 | 317 | 299 | 30 | 7 |
| Summe | | 1 517 | 1 380 | 153 | 36 |

Der Auftrag nannte die Gerüstzahlen als „ca.“; die Zahlen oben sind die tatsächliche Zahl verschiedener Gerüste nach obiger Regel.

Bewertung: **echter Mangel** = ein Kind, das nur die Erklärung kennt, kann die Aufgabe so nicht sicher verstehen, wird vom Text getäuscht oder bekommt eine nicht eindeutige Lösung. **Grenzfall** = je nach Vorwissen oder Auslegung der Regel noch vertretbar; die Entscheidung liegt beim Auftraggeber.

## 2. Bekannte Fälle (nicht neu bewertet)

Die bekannten Fälle (Drucker, Zug, Becken in `terme.bruchterme`) liegen in keinem der fünf Themen. Ähnliche Wörter (Becken in `funktionen.grundbegriffe` [49], [54] und `gleichungen.ungleichungen` [200], [227]; Zug in `gleichungen.ungleichungen` [10]) sind andere Aufgaben; dort stehen die Größe und die Variable im Text oder im Term, sie wurden deshalb nicht als bekannter Fall gezählt.

## 3. terme.potenzgesetze_ganzzahlig (Kind 2)

177 Aufgaben, 173 Gerüste gelesen. Fünf Karten (warum_gilt, gleiche_basis_ganz, exponent_und_potenz, terme_vereinfachen, fehler_ganz). Die Erklärung und alle Aufgaben sind sprachlich nah beieinander; Variable (k, n, c) werden in den Aufgaben benannt. Keine echten Mängel; vier Grenzfälle.

| Karte | Position | Text (Anfang) | Kat. | Bewertung | Vorschlag |
|---|---|---|---|---|---|
| warum_gilt | [7] | Warum ist 2⁰ = 1? Welche Begründung passt zu den Potenzgesetzen? | h | Grenzfall | Der Tipp „Teile eine Potenz durch sich selbst“ beschreibt die richtige Option fast wörtlich; als Leitfrage formulieren („Was passiert mit dem Exponenten beim Teilen gleicher Basen?“). |
| warum_gilt | [15] | Stimmt die Aussage? „Für negative Exponenten gilt aᵐ · aⁿ = aᵐ⁺ⁿ nicht | h | Grenzfall | Die richtige Option ist als einzige mit Zahlenbeispiel ausgearbeitet, und der Tipp „Mach eine Probe“ zeigt auf sie; auch die falschen Optionen mit Zahlen belegen oder den Tipp streichen. |
| fehler_ganz | [160] | Ein Kind sagt: „2⁻¹⁰ ist kleiner als 10⁻³, weil −10 kleiner als −3 ist | f, g | Grenzfall | „Welche Zahl ist wirklich kleiner?“ unterstellt ein falsches Ergebnis, doch das Ergebnis stimmt und nur die Begründung nicht (so sagt es der Lösungsweg); fragen: „Welche Zahl ist kleiner? Gib den Nenner des Bruchs mit Zähler 1 an.“ |
| terme_vereinfachen | [129] | Ein Rechteck hat den Flächeninhalt 12x² und die Länge 4x⁵ (x > 0). Die | a | Grenzfall | „c · xⁿ“ steht ohne Schablone und ohne den Hinweis der Karte („erst c, dann n“); c wird nicht gefragt; umstellen zu „Die Breite hat die Form c · xⁿ. Wie groß ist n?“. |

## 4. funktionen.grundbegriffe (Kind 2)

393 Aufgaben, 347 Gerüste gelesen. Neun Karten. Hauptbefunde: zwei echte Mängel (zwei wahre Optionen in [83]; Graph ohne Grafik, Störangaben und fehlende Rate in [254]). Danach Bild/Tabelle nur im Text, nicht eingeführte Zeichen und Wörter (↦, ℚ, „maximale“, Tabellenkalkulation) und Störangaben.

| Karte | Position | Text (Anfang) | Kat. | Bewertung | Vorschlag |
|---|---|---|---|---|---|
| mengen | [83] | Ein Taxi kostet 4 € Grundpreis und 2 € pro km. Jemand sagt über die We | i | echter Mangel | Zwei Optionen sind inhaltlich wahr („mindestens 2 €“ und „mindestens 4 €“; die Frage lässt nur das engere Urteil gelten); die Option mit „mindestens 2 €“ durch eine eindeutig falsche Aussage ersetzen. |
| graph_lesen | [254] | Der Graph einer Wanderung zeigt: nach 2 h 8 km, nach 3 h 11 km, danach | d, e, f | echter Mangel | „Der Graph … zeigt“ ohne Grafik, zwei Störangaben (9 Uhr, 450 m) und „danach geht es gleichmäßig weiter“ ohne Rate; Grafik anhängen oder die Rate nennen, Störangaben streichen. |
| wertetabelle, graph_lesen | [186] (+ 193, 194, 203, 204, 206, …); 14 Aufgaben | Ein Paket kostet 4,50 € plus 0,80 € pro kg. Welcher Preis steht in der | e | Grenzfall | „in der Tabelle“, „ein Graph zeigt“, „pro Kästchen“ ohne Grafik (die Werte stehen im Satz); Tabelle oder Graph als Grafik anhängen oder das Wort streichen. |
| eindeutig, wertetabelle | [11] (+ 13, 32, 33, 37, 195); 6 Aufgaben | Ein Rennwagen fährt 3 Runden auf einem Rundkurs. Zuordnung A: Zeit sei | b | Grenzfall | Das Zeichen ↦ kommt in der Erklärung nicht vor; in der Karte eindeutig einführen oder „wird zugeordnet“ schreiben. |
| mengen | [45] (+ 47, 48, 49, 51, 52, …); 14 Aufgaben | f(x) = x² + 1 mit D = ℚ. Welche Aussage über die Funktionswerte stimmt | b | Grenzfall | Die Zahlenmenge ℚ und „ℚ \ {…}“ stehen nicht in der Karte mengen (dort nur Mengenklammern); in der Karte erklären oder „alle Zahlen“ schreiben. |
| mengen | [45] (+ 48, 51, 53, 72, 75, …); 9 Aufgaben | Gib die maximale Definitionsmenge von f(x) = 9/(x − 9) an. | b | Grenzfall | „maximale Definitionsmenge“ ist in der Karte nicht erklärt (dort: alles, was man einsetzen darf); ein Satz in der Karte genügt. |
| funktionswert | [94] (+ 379); 2 Aufgaben | In einer Tabellenkalkulation steht in Zelle A1 die Zahl 3 und in A2 di | b | Grenzfall | Zellen („A1“) und Formeln mit „=“ sind nicht erklärt; Beispiel ohne Zellnamen formulieren oder als Bonus kennzeichnen. |
| funktionswert | [99] | Für f(x) = 2x + 1 und g(x) = x − 3: Berechne f(g(5)). | b | Grenzfall | f(g(5)) (Verkettung) ist nicht erklärt; Schritt „erst g(5), dann f davon“ in den Text oder als Bonus kennzeichnen. |
| 8 Karten (eindeutig u. a.) | [39] (+ 82, 163, 208, 296, 339, …); 8 Aufgaben | Ein Parkhaus mit 400 Plätzen verlangt 2 € für die erste Stunde und 1,5 | d | Grenzfall | Störangaben ohne Hinweis im Text; keine Karte sagt, dass nicht jede Angabe gebraucht wird; „Nicht jede Angabe wird gebraucht“ ergänzen oder die Angabe streichen. |
| stelle | [152] | Für welches x gilt f(x) = 0, wenn f(x) = 2? | f | Grenzfall | „f(x) = 0, wenn f(x) = 2“ liest sich widersprüchlich; „Es gilt f(x) = 2 für jedes x. Für welches x ist f(x) = 0?“. |

## 5. funktionen.linear (Kind 2)

445 Aufgaben, 383 Gerüste gelesen. Elf Karten. Hauptbefund: bei 38 Aufgaben passt der Hinweis im Feld („Tippe den Term ein“) nicht zur Schablone „□x + □“; in fünf davon ist das Beispiel im Hinweis die Lösung. Dazu Grenzfälle (Grafik fehlt, Störangaben, mehrteilige Aufgaben).

| Karte | Position | Text (Anfang) | Kat. | Bewertung | Vorschlag |
|---|---|---|---|---|---|
| 5 Karten (ablesen u. a.) | [14] (+ 28, 130, 131, 132, 133, …); 38 Aufgaben | Gib die Gleichung der gezeichneten Geraden an: y = … | c, g | echter Mangel | Hinweis im Feld „Tippe den Term ein, z. B. …“, die Schablone „□x + □“ verlangt aber zwei Zahlen in zwei Lücken; Hinweis ändern in „Trage m und t ein“. |
| aufstellen, lage, bueschel | [141] (+ 142, 143, 253, 421); 5 Aufgaben | Eine Elektrikerin berechnet für 2 Stunden Arbeit 130 € und für 5 Stund | h | echter Mangel | Das Beispiel im Hinweis ist hier zugleich die Lösung (zum Beispiel „50x + 30“ in [141]; in [146] stimmt t = 20 überein); anderes Beispiel wählen. Diese fünf Aufgaben sind in der Zeile davor mitgezählt. |
| graph_ablesen | [309] (+ 318, 322, 323, 324, 325, …); 9 Aufgaben | An einer Geraden ist ein großes Steigungsdreieck gezeichnet: 10 nach r | e | Grenzfall | Ein Graph oder Steigungsdreieck wird „gezeichnet/gezeigt“, die Grafik fehlt (die Werte stehen im Satz); Grafik anhängen oder „Eine Gerade geht durch …“ schreiben. |
| 7 Karten (ablesen u. a.) | [39] (+ 82, 126, 167, 214, 260, …); 7 Aufgaben | Ein Handyvertrag kostet y = 0,09x + 7,99 Euro im Monat (x Minuten). Im | d | Grenzfall | Störangaben ohne Hinweis im Text (Rucksackgewicht, Farbe der Kerzen, Sitzplätze …); „Nicht jede Angabe wird gebraucht“ ergänzen oder die Angabe streichen. |
| einsetzen, wirkung, bueschel | [363] (+ 398, 432); 3 Aufgaben | Gegeben ist die Schar y = (k − 1) · x + 3. a) Gib die Gleichung für k  | d | Grenzfall | Drei Teilfragen a), b), c) mit drei bis vier Lücken in einer Aufgabe; in einzelne Aufgaben teilen. |
| zwei_punkte | [57] | Eine Rampe für Rollstühle darf höchstens 6 % Steigung haben. Sie soll  | b | Grenzfall | Steigung in Prozent (6 %) ist nur in [11] im Text erklärt; Satz „6 % heißt 6 m Höhe auf 100 m Länge“ ergänzen. |
| bueschel | [432] | Gegeben ist das Büschel y = m · (x − 2) + 1. a) Gib das Zentrum Z an.  | b | Grenzfall | „Zentrum Z“ statt „gemeinsamer Punkt Z“ (so heißt es in der Karte); Wort angleichen. |
| bueschel | [420] (+ 428); 2 Aufgaben | Gehört die Parallele zur y-Achse durch Z(2 \| −1) zum Büschel y = m · ( | g | Grenzfall | Eine senkrechte Gerade (keine Funktion y = m · x + t) kommt in der Karte bueschel nicht vor; als Bonus kennzeichnen oder in die Karte aufnehmen. |
| graph_ablesen | [312] | Welche der drei Geraden ist der Graph von y = −0,5x + 2? Begründe mit  | g | Grenzfall | „Begründe mit t und m“ in einer Auswahl-Aufgabe ohne Textfeld; „Wähle die Gerade und die Aussage, die t und m richtig beschreibt“. |

## 6. zahlen.intervalle (Kind 2)

185 Aufgaben, 178 Gerüste gelesen. Vier Karten. Ein echter Mangel ([57], der Satz „an einer Grenze“ stimmt nicht) und fünf Grenzfälle.

| Karte | Position | Text (Anfang) | Kat. | Bewertung | Vorschlag |
|---|---|---|---|---|---|
| schreiben | [57] | Jemand schreibt −9 ≤ x ≤ 6 als ]−9; 6[. Was stimmt? | i, c | echter Mangel | Die richtige Option spricht von der Klammer „an einer Grenze“, doch beide Klammern von ]−9; 6[ sind falsch (in [58] stimmt der Satz); „beide Klammern zeigen in die falsche Richtung“ schreiben. |
| lesen | [34] | Wie viele Zahlen mit genau einer Nachkommastelle (z. B. 1,3) liegen im | f, h | Grenzfall | „genau einer Nachkommastelle“ lässt 1,0 offen (der Lösungsweg klärt es erst nachher), der Tipp „Zähle 1,1; 1,2; …“ gibt den Weg vor; Text „mit einer Ziffer ungleich 0 nach dem Komma“ und Tipp als Frage. |
| enthalten | [98] | Ein Parkhaus lässt Autos von 1,50 m bis 2,10 m Höhe hinein. Wie viele  | b, h | Grenzfall | „Wie viele Zentimeter umfasst dieser Bereich“ (Länge eines Intervalls) kommt in der Karte nicht vor, und der Tipp rechnet 210 − 150 vor; „Wie breit ist der erlaubte Bereich?“ und Tipp ohne Zahlen. |
| beurteilen | [172] | Welche Aussage über JEDES Intervall [a; b] mit a < b ist FALSCH? | a, b | Grenzfall | a und b werden im Text nicht eingeführt, und „genauso lang“ (Länge eines Intervalls) ist unerklärt; „Intervall [a; b] mit Zahlen a < b“ schreiben. |
| beurteilen | [173] | Am Zahlenstrahl ist bei 1 ein leerer Kreis, bei 4 ein ausgefüllter Pun | b, e | Grenzfall | „leerer Kreis“ und „ausgefüllter Punkt“ erklärt erst Hinweis und Lösungsweg, die Karte zeigt sie nur als [bild]; die Wörter in der Karte benennen. |
| beurteilen | [180] | Ein Wanderweg ist mit einer Gehzeit von 3 bis 5 Stunden ausgeschildert | d | Grenzfall | Störangaben (14 km, 4 Rastplätze) ohne Hinweis im Text. |

## 7. gleichungen.ungleichungen (Kind 2)

317 Aufgaben, 299 Gerüste gelesen. Sieben Karten. Echte Mängel: acht Aufgaben mit zwei wahren Optionen, [184] (Nächte fehlen) und [311] (Toleranz/Rundung). Danach viele Grenzfälle; die größten Gruppen sind Tipp und Form-Vorgabe, die die Richtung des Zeichens verraten, sowie Doppelungleichungen, Aufrunden, „L = ℚ/{ }“ und Aufgaben mit fehlender Grafik, die in keiner Karte erklärt sind.

| Karte | Position | Text (Anfang) | Kat. | Bewertung | Vorschlag |
|---|---|---|---|---|---|
| umdrehen | [48] (+ 53, 61, 62, 64, 66, …); 8 Aufgaben | Es gilt −6 < −3. Multipliziere beide Seiten mit (−2). Was stimmt dann? | i | echter Mangel | Neben der richtigen Option ist eine zweite eine wahre Aussage über Zahlen (in [48] „−12 < −6“, in [61] „10 < 25“); die Frage „Was stimmt dann?“ erlaubt beide; die zweite Option durch eine falsche Aussage ersetzen (Vorgabe 10). |
| intervall | [184] | Eine Jugendgruppe übernachtet: 18 € pro Person und Nacht, dazu einmal  | f, g | echter Mangel | „18 € pro Person und Nacht“, aber die Zahl der Nächte fehlt (der Lösungsweg rechnet mit einer Nacht), und der Tipp spricht von „mitfahren“; „für eine Nacht“ ergänzen, Tipp auf „übernachten“ ändern. |
| sachaufgabe | [311] | Ein Aufzug trägt höchstens 400 kg. Eine Person (73 kg) will 10 gleich  | i | echter Mangel | Das Ergebnis 32,7 ist exakt (10k ≤ 327), der Text verlangt trotzdem „Runde auf eine Nachkommastelle (abrunden)“, und die Toleranz 0,1 würde auch 32,8 (zu schwer) annehmen; Rundungssatz und Toleranz streichen. |
| umdrehen | [47] (+ 49, 54, 63, 67, 68, …); 13 Aufgaben | Löse −x + 1 ≤ 0. Die Lösung hat die Form x ≥ □. Gib die Zahl an. | h | Grenzfall | „Die Lösung hat die Form x ≥ □“ verrät in 13 Aufgaben der Karte umdrehen die Richtung des Zeichens, also genau das, was die Karte üben soll; die Form weglassen („Gib die Grenze an“) oder Optionen verwenden. |
| umformen, umdrehen, intervall | [0] (+ 1, 7, 47, 49, 50, …); 16 Aufgaben | Löse die Ungleichung 4x ≤ −4. | h | Grenzfall | Der Tipp („Das Zeichen bleibt gleich“, „drehst du das Zeichen um“) nimmt die Entscheidung der Aufgabe vorweg, und er steht schon vor der ersten Antwort; als Frage stellen („Durch welche Zahl wird geteilt – ist sie negativ?“). |
| grafisch | [272] | Für welche x liegt die Gerade y = x + 1 oberhalb von y = 2x − 2 und zu | h | Grenzfall | Die Schablone „]□; □[“ gibt beide Klammern vor, die Karte intervall will genau diese Entscheidung prüfen; Klammern als eigene Felder lassen. |
| 5 Karten (umformen u. a.) | [5] (+ 34, 35, 103, 133, 140, …); 11 Aufgaben | Löse die Ungleichung 4x + 10 ≤ 4x + 3. | b, g | Grenzfall | „L = ℚ“, „L = { }“ und die Fälle „x fällt weg“ (immer wahr oder nie wahr) stehen in keiner Karte; als Beispiel in die Karte umformen oder klammern aufnehmen. |
| 5 Karten (umformen u. a.) | [11] (+ 45, 86, 141, 146, 150, …); 15 Aufgaben | Löse −12 < 2x − 4 < 2 und gib die Lösungsmenge als Intervall an. | b, g | Grenzfall | Doppelungleichungen („−12 < 2x − 4 < 2“) und „zugleich“ (zwei Bedingungen) kommen in keiner Karte vor, erst der Tipp erklärt sie; einen Schritt in der Karte intervall ergänzen. |
| 4 Karten (umformen u. a.) | [42] (+ 58, 73, 85, 113, 136, …); 13 Aufgaben | Für einen Ausflug fahren 27 Kinder mit Kleinbussen, in jeden Bus passe | g | Grenzfall | Die Karte sachaufgabe erklärt nur „bei höchstens wird abgerundet“; bei „mindestens“, „ab wann“, „erstmals“ braucht man das Aufrunden bzw. die nächste ganze Zahl bei strenger Grenze; einen Satz in der Karte ergänzen. |
| umformen | [10] (+ 18, 25, 26, 39, 40, …); 10 Aufgaben | Ein Zug soll eine 120 km lange Strecke in höchstens 1,5 Stunden schaff | b | Grenzfall | „höchstens“ und „mindestens“ erklären erst die Karten umdrehen und sachaufgabe, sie stehen aber schon in 10 Aufgaben der Karte umformen; die Wörter in der ersten Karte erklären. |
| grafisch, sachaufgabe | [260] (+ 273, 275, 277, 279, 312); 6 Aufgaben | Tarif A kostet y = 0,2x + 4 €, Tarif B y = 0,3x €. Die Graphen schneid | e, g | Grenzfall | „Ein Graph/eine Tabelle zeigt …“ oder „Gezeichnet sind …“ ohne Grafik (die Werte stehen im Text); in [270], [276], [277] verweist der Lösungsweg auf „den Graphen“; Grafik anhängen oder das Wort streichen. |
| grafisch | [270] (+ 276); 2 Aufgaben | Für f(x) = 2x − 6 sagt jemand: „f(x) > 0 gilt für x < 3, denn links vo | g | Grenzfall | Der Lösungsweg verweist auf „den Graphen“, die Aufgabe hat keine Grafik; Verweis streichen. |
| umdrehen, klammern, grafisch | [89] (+ 120, 137, 275, 278); 5 Aufgaben | Eine Kerze ist 24 cm hoch und brennt pro Stunde 1,5 cm ab. Ab wann ist | a | Grenzfall | x erscheint nur in „Die Lösung hat die Form x > □“; im Text „x = Stunden“ (bzw. Kilometer, Minuten) nennen. |
| 5 Karten (umformen u. a.) | [43] (+ 90, 138, 229, 232, 276); 6 Aufgaben | Eine Druckerei verlangt für Flyer 25 € Einrichtungskosten und 0,12 € p | d | Grenzfall | Störangaben (Farbe, Format, Personen, Tischhöhe, Länge …) ohne Hinweis im Text; [232] hat fünf Angaben; „Nicht jede Angabe wird gebraucht“ ergänzen. |
| sachaufgabe | [286] (+ 315); 2 Aufgaben | Für eine Fahrt kostet der Bus 450 €, dazu kommen 18 € Eintritt pro Per | f, b | Grenzfall | Dass der Buspreis auf alle Personen verteilt wird, sagt nur der Tipp bzw. der Lösungsweg; dazu ein Bruchterm mit n im Nenner, den keine Karte behandelt; „Alle teilen die Buskosten gleich“ in den Text und als Bonus kennzeichnen. |
| sachaufgabe | [287] (+ 305); 2 Aufgaben | Für ein Fahrrad (Preis 420 €) hat jemand 90 € gespart und legt jede Wo | f | Grenzfall | „Das Geld reicht mindestens für das Fahrrad“ ist doppeldeutig (mindestens wozu?); „Das Geld soll mindestens 420 € betragen“ schreiben. |
| intervall | [183] | Ein Aufzug darf höchstens 630 kg tragen und fährt nur mit mindestens e | f, a | Grenzfall | Ein „30 kg schwerer Wagen“ im Aufzug und „fährt nur mit mindestens einer Person“ sind schwer vorstellbar, x fehlt im Text; die Sachlage vereinfachen. |
| pruefen | [233] (+ 234); 2 Aufgaben | Für wie viele natürliche Zahlen n ist (n − 4) · (n − 10) kleiner als 0 | g | Grenzfall | Produkt-Ungleichung bzw. Addieren zweier Ungleichungen (so der Tipp) stehen in keiner Karte; als Bonus kennzeichnen oder die Regel in den Tipp schreiben. |
| intervall | [177] (+ 186); 2 Aufgaben | Am Zahlenstrahl ist bei −2 ein ausgefüllter Punkt gezeichnet, von dort | b | Grenzfall | „Länge eines Intervalls“ [186] und „ausgefüllter Punkt, Pfeil“ [177] sind in keiner Karte erklärt; in die Karte intervall aufnehmen. |
| intervall | [182] (+ 183); 2 Aufgaben | Eine Brücke trägt höchstens 7,5 t. Ein Lkw wiegt leer 3 t und lädt Kis | i | Grenzfall | Das Intervall [0; 18] für eine Anzahl ganzer Kisten ist unsauber (ein Intervall enthält auch 2,5, die Karte sagt das selbst); „ganze Zahlen von 0 bis 18“ schreiben. |
| umformen | [38] | Ein Dreieck hat die Seiten 5 cm, 8 cm und x cm (x ganzzahlig). Wie vie | g | Grenzfall | Im Lösungsweg nennt die Klammer „(5 + x > 8 gilt dann ohnehin)“ die schon gelöste Ungleichung; richtig wäre „8 + x > 5“. |

## 8. Zusammenfassung

Zahl der betroffenen Aufgaben (jede Aufgabe nur einmal gezählt, auch wenn sie in mehreren Zeilen vorkommt; „gleiches Gerüst“ ist mitgezählt). Bei Aufgaben, die in einer echten und einer Grenzfall-Zeile stehen, zählt der echte Mangel.

| Thema | Aufgaben | davon echter Mangel | davon Grenzfall |
|---|---|---|---|
| terme.potenzgesetze_ganzzahlig | 177 | 0 | 4 |
| funktionen.grundbegriffe | 393 | 2 | 47 |
| funktionen.linear | 445 | 38 | 23 |
| zahlen.intervalle | 185 | 1 | 5 |
| gleichungen.ungleichungen | 317 | 10 | 92 |
| Summe | 1 517 | 51 | 171 |

Die echten Mängel in einem Satz je Thema:

1. `terme.potenzgesetze_ganzzahlig`: keine; vier Grenzfälle (Tipp nahe an der Lösung, „wirklich kleiner“ in [160]).
2. `funktionen.grundbegriffe`: [83] hat zwei wahre Optionen („mindestens 2 €“ und „mindestens 4 €“); [254] verweist auf einen Graphen ohne Grafik und hat zwei Störangaben.
3. `funktionen.linear`: 38 Aufgaben (Karten aufstellen, ablesen, lage, einsetzen, bueschel) mit Hinweis „Tippe den Term ein“, aber Schablone „□x + □“; in fünf ist das Beispiel im Hinweis die Lösung.
4. `zahlen.intervalle`: [57] nennt „die Klammer an einer Grenze“ als Fehler, obwohl beide Klammern falsch sind.
5. `gleichungen.ungleichungen`: 8 Aufgaben („Was stimmt dann?“, Karte umdrehen) mit zwei wahren Optionen; [184] ohne Zahl der Nächte; [311] mit Toleranz 0,1 bei exaktem Ergebnis.

Die häufigsten Muster (Zahl der Aufgaben, alle Themen, jede Aufgabe je Muster einmal; ein Muster steht für Zeilen mit gleichem Schlagwort):

1. Zeichen, Wort oder Regel nicht eingeführt (a, b, g): 91 Aufgaben.
2. Hinweis, Schablone oder Optionen widersprechen der Erklärung oder erlauben zwei richtige Antworten (c, i): 49 Aufgaben.
3. Bild, Tabelle oder Graph nur im Text oder ohne Grafik (e): 32 Aufgaben.
4. Tipp, Schablone oder Form-Vorgabe verrät die Antwort (h): 27 Aufgaben.
5. Überladung und Störangaben (d): 25 Aufgaben.

Die drei häufigsten Muster sind Nr. 1 bis 3; Nr. 4 und 5 folgen mit Abstand. Zu Nr. 5: Keine Karte sagt, dass eine Aufgabe Angaben enthalten darf, die man nicht braucht.

## 9. Was nicht geprüft wurde

- **Darstellung in der App.** Ob Schablonen mit Feldern, Hinweis im Feld, Lücken-Aufgaben und Grafiken so erscheinen, wie die JSON-Dateien sie beschreiben, wurde nicht gesehen. Der Befund „Hinweis passt nicht zur Schablone“ in `funktionen.linear` (38 Aufgaben) beruht nur auf den Feldern `f.hinweis` und `f.schablone`; wie die App das Feld zeigt, ist ungeprüft.
- **Richtigkeit der Lösungen.** Gelesen wurde auf Verständlichkeit. In `gleichungen.ungleichungen` habe ich Lösung und Optionen beim Lesen von Hand nachgerechnet (nicht maschinell), auch die Schnittpunkte der Graphen-Aufgaben; in den vier anderen Themen nur dort, wo etwas auffiel. Das ersetzt keine Rechenprüfung.
- **Abgeschnittene Hinweise und Lösungswege.** Beim Lesen war H auf 170 und W auf 230 Zeichen gekürzt. Länger als 230 Zeichen ist der Lösungsweg bei 17 Aufgaben (`funktionen.grundbegriffe` 2, `funktionen.linear` 2, `zahlen.intervalle` 5, `gleichungen.ungleichungen` 8); deren Schluss blieb ungelesen. Ein H über 170 Zeichen gibt es nicht.
- **Aufgaben mit gleichem Gerüst.** Gelesen wurde je Gerüst eine Aufgabe (Aufgaben ohne Schwester: alle). Das Gerüst enthält Text, Optionen und Schablone, nicht H, W und Antwort. Weicht ein Tipp oder Lösungsweg einer Schwesteraufgabe ab, bleibt das unbemerkt. Ungelesen in diesem Sinn: 4 Aufgaben in Thema 1, 46 in Thema 2, 62 in Thema 3, 7 in Thema 4, 18 in Thema 5.
- **Hinweis zum Ablauf.** Die Lesung von `funktionen.grundbegriffe`, `funktionen.linear` und `terme.potenzgesetze_ganzzahlig` fand vor einem Kontextwechsel statt. Für diesen Bericht habe ich Text, Hinweis im Feld und die gemeldeten Positionen dieser drei Themen ein zweites Mal gelesen und per Suche über alle Aufgaben gezählt; einzelne Grenzfälle der ersten Lesung, die ich nicht wiederfand, fehlen hier.
- **Vorwissen der Kinder.** Verglichen wurde nur mit der Erklärung desselben Themas und seiner früheren Karten. Ob ein Zeichen (ℚ, ↦), ein Wort (maximale Definitionsmenge) oder die Tabellenkalkulation aus anderen Themen, der Grundschule oder dem Lehrplan bekannt ist, wurde nicht geklärt; deshalb stehen diese Befunde als Grenzfall.
- **Bilder der Erklärung.** Die Schritte mit `[bild]` und die Bildtypen wurden nur dem Namen nach mit den Aufgabentexten abgeglichen, nicht als Zeichnung gesehen. Ob die gezeichneten Werte der Grafik-Aufgaben (74 in `funktionen.grundbegriffe`, 35 in `funktionen.linear`, 13 in `zahlen.intervalle`, 30 in `gleichungen.ungleichungen`, 1 in Thema 1) zum Text passen, wurde nur in `gleichungen.ungleichungen` (Schnittpunkte nachgerechnet) geprüft.
- **Stufen, Einheiten, Antwortformate, Punktzahlen** (Felder `s`, `c`, `g`) und die Verteilung der Aufgaben auf übung/bonus/test/korrektur/sicherung wurden nicht geprüft. Die Reihenfolge der Aufgaben im Lernfluss (ob eine Aufgabe vor ihrer Karte kommt) wurde nur aus der Kartenreihenfolge im Thema abgeleitet.

## 10. Wie verlässlich ist diese Lesung

Ich habe 1 380 Gerüste von Hand gelesen, in Textausgaben von je etwa 20 bis 30 KB und über zwei Sitzungsabschnitte. Das ist viel Text und die Aufmerksamkeit lässt nach; ich schätze (nicht gemessen):

- **Kategorien a, c, e** (Variable nicht eingeführt, Widerspruch, Grafik fehlt): gut prüfbar, weil es Suchmuster gibt (Form-Vorgabe, „Tabelle“, „Graph“, Hinweis/Schablone). Ich rechne damit, dass ich etwa vier von fünf Fällen gefunden habe.
- **Kategorien b, d, f, g, h** (Fachwort, Überladung, Sachlage, Tipp, Antwortverrat): hängen davon ab, was ich für bekannt halte; hier liegt die Trefferquote eher bei der Hälfte bis zwei Dritteln, und „Grenzfall“ ist oft Ermessen. Besonders weich ist die Gruppe „Tipp verrät die Entscheidung“ (16 Aufgaben in Thema 5): fast jeder Tipp erklärt etwas; ich habe nur gezählt, wo er das Zeichen-Umdrehen direkt benennt.
- **Falsch-positive**: Sicher im JSON sind die 38 Hinweis/Schablone-Fälle, die acht Aufgaben mit zwei wahren Optionen in Thema 5 (nachgerechnet mit einem kleinen Skript über die Optionen), [184] und [311]. Bei [57] in `zahlen.intervalle` und [83] in `funktionen.grundbegriffe` ist es ein Urteil über Optionen; ein anderer Leser könnte beide als Grenzfall einstufen.

## 11. Hilfsskript

`lesepruefung-bestand-2-dump.py` (daneben im Ordner) gibt für ein Thema entweder die Erklärung (`e`) oder die Aufgaben je Gerüst (`t`) als Text aus; es kürzt H auf 170 und W auf 230 Zeichen. Aufruf aus dem Repo-Wurzelordner: `python3 -I inhalte/mathe-profi/lesepruefung-bestand-2-dump.py gleichungen.ungleichungen t`. Es liest nur und ändert nichts.
