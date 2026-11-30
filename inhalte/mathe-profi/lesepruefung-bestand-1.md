# Lesepruefung Bestand 1: sechs Themen vollständig gelesen

Prüf-Helfer, Branch `helfer-bestand-lesen`. Gelesen wurde der Live-Bestand in `inhalte/themen/` (Stand: Branch `lernen-app`, Commit 7114e015). Es wurde keine Aufgabe, keine Erklärung und keine andere Datei geändert; diese Datei und das Hilfsskript daneben sind neu.

## 1. Was gelesen wurde und wie

Je Thema wurde zuerst die Erklärung aller Lernkarten gelesen (Ziel, Merke, je Etappe Regel, Einstieg, Schritte, Fehler, Wörter, Bildtyp). Danach wurde jede Aufgabe gegen die Erklärung ihrer Karte und der früheren Karten desselben Themas gelesen: Text, Antwortoptionen, Schablone, Hinweis im Feld, Lösung, Hinweis (H) und Lösungsweg (W). Maßstab waren die Regeln R1 und R2 aus `inhalte/plan/aufgabentexte-regeln.md` und die Kategorien a bis g des Auftrags.

**Wie Schablonen erkannt wurden.** Der Bestand besteht aus ausgeschriebenen Aufgaben, nicht aus Generatoren. Als Schablone gilt das Gerüst aus Aufgabentext, Antwortoptionen und Schablone, in dem alle Ziffernfolgen durch `#` ersetzt sind (Regex `\d+`). Aufgaben mit gleichem Gerüst unterscheiden sich nur in Zahlen; von ihnen wurde eine gelesen (die erste im Array). Die Spalte „Position“ unten nennt den Array-Index (0-basiert in `aufgaben[]`) und, wo es mehrere gleiche Gerüste gibt, die Zahl betroffener Aufgaben. Die Karte steht in der ersten Spalte (Feld `l`). Wörter, die in Hinweis, Lösungsweg oder Text auffielen (zum Beispiel „Betrag“, „Hochzahl“, „gleichwertig“, „Tabelle“, „Variable“), wurden zusätzlich über alle Aufgaben des Themas gesucht, nicht nur über die gelesenen Vertreter; die Zahlen dieser Wortbefunde zählen alle Aufgaben.

| Thema | Kind, Klasse | Aufgaben | Gerüste (gelesen) | Aufgaben mit Grafik | Karten |
|---|---|---|---|---|---|
| zahlen.rechengesetze | Kind 1, Klasse 5 | 548 | 326 | 0 | 14 |
| zahlen.potenzen_basis | Kind 1, Klasse 5 | 269 | 199 | 0 | 7 |
| zahlen.natuerlich | Kind 1, Klasse 5 | 472 | 318 | 59 | 13 |
| gleichungen.bruch | Kind 2, Klasse 8 | 325 | 264 | 28 | 7 |
| terme.umformen | Kind 2, Klasse 8 | 295 | 192 | 1 | 9 |
| terme.bruchterme | Kind 2, Klasse 8 | 330 | 296 | 0 | 7 |
| Summe | | 2 239 | 1 595 | 88 | 57 |

Grafik-Aufgaben: zahlen.natuerlich 59 (Zahlenstrahl, Stellenwerttafel), gleichungen.bruch 28 (Koordinatensystem), terme.umformen 1 (Tabelle). Bei jeder dieser Aufgaben passt der Typ der Grafik zur Darstellung, die der Text nennt. Ob die gezeichneten Werte zu den Zahlen im Text passen, wurde nicht nachgerechnet.

Bewertung: **echter Mangel** = ein Kind, das nur die Erklärung kennt, kann die Aufgabe so nicht sicher verstehen oder wird vom Text getäuscht. **Grenzfall** = je nach Vorwissen des Kindes oder je nach Auslegung der Regel noch vertretbar; die Entscheidung liegt beim Auftraggeber. Die Kategorie nennt den Buchstaben a bis g des Auftrags.

## 2. Bekannte Fälle (nicht neu bewertet)

- `terme.bruchterme` / multiplizieren: Zug, Drucker, Becken (bekannt, siehe unten). Dieselbe Bauart (x nur im Bruch, nicht benannt) steht in sechs weiteren Aufgaben derselben Karte; das ist ein neuer Befund und steht in Abschnitt 8.
- `zahlen.rechengesetze` „Malgitter“ (S3-V013): im Live-Bestand kein Treffer mehr, also offenbar berichtigt.
- Aus Welle 1: „Hochzahl“ in `zahlen.potenzen_basis` ist im Live-Bestand nicht mehr vorhanden. „gleichwertig“ in `terme.umformen` steht weiter in einer Aufgabe (unten). „Hochzahl“ kommt dafür neu in einem Hinweis von `terme.umformen` vor.

| Karte | Position | Text (Anfang) | Kat. | Bewertung | Anmerkung |
|---|---|---|---|---|---|
| multiplizieren | [273] | Ein Zug fährt 90/x km pro Minute, und zwar 2x Minuten lang.  | a | bekannt | x ist nirgends eingeführt (Zug) |
| multiplizieren | [275] | Ein Drucker druckt 60/x Seiten pro Sekunde, und zwar 5x/2 Se | a, d | bekannt | x nicht eingeführt, dazu Störangabe (Drucker) |
| multiplizieren | [278] | Ein Becken wird erst 2x/3 Minuten lang mit 300/x Litern pro  | a | bekannt | x nicht eingeführt (Becken) |

## 3. zahlen.rechengesetze (Kind 1)

548 Aufgaben, 326 Gerüste gelesen. Hauptbefund: „Betrag“ als Wort für „Zahl ohne Vorzeichen“ steht in Hinweis und Lösungsweg von 37 Aufgaben (und im Text von [262]), die Erklärung kennt nur „Zahlen ohne Vorzeichen“. „Betrag“ im Sinn von Geldbetrag (Rechnungen, Konto) wurde nicht gezählt.

| Karte | Position (Array-Index) | Text (Anfang) | Kat. | Bewertung | Vorschlag |
|---|---|---|---|---|---|
| mal_ganz | [262] | Ergänze die beiden Lücken: □ · □ = −36. Die erste Zahl ist n | b | echter Mangel | Im Aufgabentext „denselben Betrag“ durch „dieselbe Zahl ohne Vorzeichen“ ersetzen (so nennt es die Erklärung). |
| mal_ganz, geteilt_ganz, schriftlich, umkehraufgabe_mal, schriftlich_geteilt | [236] (+ 238, 240, 241, 242, 244, 245, 246, 250, …); 37 Aufgaben | Berechne 2 · (−4). | b, g | echter Mangel | In H und W „Betrag“ durch „Zahl ohne Vorzeichen“ ersetzen oder das Wort in der Erklärung von mal_ganz einführen. |
| umkehraufgabe_mal | [447] | Welche Gleichung passt zu: „Das (−4)-Fache einer Zahl ist 28 | g | echter Mangel | Hinweis lautet „das Fache“ (Zahl fehlt); in „das (−4)-Fache“ ändern oder Hinweis streichen. |
| geteilt_ganz | [288] (+ 313, 308, 312); 5 Aufgaben | Was ergibt (−6) : 0? | g | Grenzfall | Regel „Durch 0 teilt man nicht“ und „0 : n = 0“ in die Erklärung von geteilt_ganz aufnehmen oder die Aufgaben verschieben. |
| mal_ganz | [237] (+ 241, 274); 4 Aufgaben | Ist (−4) · (−8) · (−9) · (−5) positiv oder negativ? Entschei | c, g | Grenzfall | Zählregel für mehr als zwei Faktoren (gerade/ungerade Anzahl negativer Faktoren) steht nur in H/W; als Schritt in die Erklärung aufnehmen. |
| klammern, termaufbau, verteilen | [62] (+ 108, 220); 3 Aufgaben | Stimmt die Aussage? „Sind a, b und c größer als 1, dann ist  | a | Grenzfall | Buchstaben a, b, c erscheinen ohne Einführung; beim ersten Auftreten „a, b, c stehen für beliebige Zahlen“ ergänzen. |
| punkt_strich, verteilen, geteilt_ganz, sach | [24] (+ 219, 302, 537); 5 Aufgaben | Für welche Zahl a gilt 3 · a + 4 · a = 35? | a, g | Grenzfall | x, a, n stehen in H/W bzw. mit nicht erklärtem Zusammenfassen (3 · a + 4 · a = 7 · a); Einführung als Platzhalter ergänzen. |
| punkt_strich | [20] | Welche Rechnung hat das größte Ergebnis? | g | Grenzfall | W nennt die Ergebnisse in anderer Reihenfolge als die Antwortoptionen; Reihenfolge angleichen. |
| ueberschlag | [341] | Für welche größte natürliche Zahl a ergibt der Überschlag vo | d | Grenzfall | Text trägt Überschlag, Teilbedingung und Obergrenze zugleich; in zwei Aufgaben teilen. |

## 4. zahlen.potenzen_basis (Kind 1)

269 Aufgaben, 199 Gerüste gelesen. Keine Grafiken. Das Wort „Hochzahl“ kommt nicht mehr vor.

| Karte | Position (Array-Index) | Text (Anfang) | Kat. | Bewertung | Vorschlag |
|---|---|---|---|---|---|
| negativ | [195] (+ 197, 199, 201, 203, 207, 208, 225, 230, …); 10 Aufgaben | Berechne (−4)³. | b, g | Grenzfall | In W „Betrag“ durch „ohne Vorzeichen“ ersetzen (H sagt es schon so). |
| berechnen, negativ | [41] (+ 45, 61, 67, 221); 5 Aufgaben | Berechne 3 · 2³. | c, g | Grenzfall | „Potenz vor Punkt vor Strich“ steht nur in H/W; als Regel in die Erklärung von berechnen aufnehmen. |
| schreibweise, berechnen | [2] (+ 69); 2 Aufgaben | Schreibe 12 als Potenz mit der Basis 12. | b | Grenzfall | Exponent 0 und 1 (12¹, 2⁰) sind nicht eingeführt; Satz „hoch 1 / hoch 0“ in der Erklärung ergänzen oder Aufgaben als Bonus markieren. |
| quadrat | [103] | Stimmt die Aussage? „Jede Quadratzahl endet auf 0, 1, 4, 5,  | g | Grenzfall | Begründung „Endziffer hängt nur von der Endziffer ab“ geht über die Erklärung hinaus; als Bonus einstufen. |

## 5. zahlen.natuerlich (Kind 1)

472 Aufgaben, 318 Gerüste gelesen, davon 59 mit Grafik (Zahlenstrahl oder Stellenwerttafel, alle passend zum Text).

| Karte | Position (Array-Index) | Text (Anfang) | Kat. | Bewertung | Vorschlag |
|---|---|---|---|---|---|
| stellenwert, zahlwort_zu_ziffern, vergleichen | [23] (+ 48, 62, 63, 200, 213); 8 Aufgaben | Bei einer vierstelligen Zahl ist die Tausenderziffer doppelt | b | Grenzfall | „Quersumme“ kommt im Aufgabentext vor und ist nicht eingeführt; im Einstieg erklären oder Aufgaben auf eine spätere Karte legen (echter Mangel, falls Kind 1 das Wort nicht kennt). |
| stellenwert | [16] (+ 7, 14); 3 Aufgaben | In einer Stellenwerttafel stehen die Ziffern HT 3, ZT 0, T 7 | b | Grenzfall | Abkürzungen HT, ZT, M sind nicht eingeführt; beim ersten Auftreten ausschreiben. |
| stellenwert, strahl_eintragen | [23] (+ 175); 2 Aufgaben | Bei einer vierstelligen Zahl ist die Tausenderziffer doppelt | d | Grenzfall | Fünf Bedingungen in einem Block; auf drei kürzen oder Bedingungen als Liste setzen. |
| stellenwert | [9]; 2 Aufgaben | Die Zahlenkarten 104, 140, 100, 14 werden nebeneinandergeleg | g | Grenzfall | W nennt „alle 24 Reihenfolgen“, das ist kein Lösungsweg; Vergleichsregel (Zahlen als Text aneinanderlegen) formulieren. |
| strahl_eintragen | [166] | Ein Fahrradcomputer zeigt die Strecke von 0 km bis 120 km in | f | Grenzfall | Ein Fahrradcomputer zeigt keinen Zahlenstrahl; Beispiel durch eine Wanderkarte oder einen Maßstab ersetzen. |
| stellenwert | [15] | Ein Kassierer zahlt 3 405 € so aus: möglichst viele 1 000-€- | f | Grenzfall | „1 000-€-Bündel“ gibt es nicht; durch „Hunderter-Scheine“ o. Ä. ersetzen. |
| runden_sinnvoll | [304] (+ 306, 309, 315); 4 Aufgaben | Ist Runden hier sinnvoll: die Entfernung von München nach Be | g | Grenzfall | W lautet „Bei die Entfernung …“ (falsche Fügung); Satzschablone mit eigener Form je Aufgabe ersetzen. Betrifft die ganze Karte runden_sinnvoll. |
| unendlich | [352] | Welche Aussage stimmt? | b | Grenzfall | ℕ steht nur in W; Zeichen in der Erklärung der Karte unendlich einführen oder in W weglassen. |
| dualsystem | [444] | Die Stellentafel zeigt eine Zweierzahl. Welche Zahl ist es? | b | Grenzfall | „Stellentafel“ statt „Stellenwerttafel“ (so heißt es in der Erklärung); Wort angleichen. |
| strahl_ablesen | [112]; 2 Aufgaben | Auf einem Zahlenstrahl mit gleich großen Abschnitten steht a | g | Grenzfall | W lautet „1 Abschnitte“ (Zahl/Mehrzahl); Satz umformulieren. |
| ziffern_zu_zahlwort | [83]; 2 Aufgaben | In der Zeitung steht: „rund 1,7 Millionen Besucher“. Schreib | b | Grenzfall | Schreibweise „1,7 Millionen“ ist in der Erklärung nicht behandelt; Schritt ergänzen. |

## 6. gleichungen.bruch (Kind 2)

325 Aufgaben, 264 Gerüste gelesen, 28 mit Koordinaten-Grafik. Hauptbefund: In 19 Aufgaben (18 Gerüste) steht eine Variable (v, x, t) in einer Gleichung, ohne dass der Text sagt, was sie ist (Regel R1).

| Karte | Position (Array-Index) | Text (Anfang) | Kat. | Bewertung | Vorschlag |
|---|---|---|---|---|---|
| definitionsmenge | [18] | Für eine Fahrzeit gilt 80/(v − 5) = 4. Welche Zahl ist ausge | a | echter Mangel | Im Text „bei v km/h“ ergänzen. |
| definitionsmenge | [25] | Für eine Fahrt gilt 150/(v + 10) = 2. Welche Zahl ist ausges | a | echter Mangel | Im Text „bei v km/h“ ergänzen. |
| definitionsmenge | [26] | Für die Kosten pro Person gilt 360/(x − 2) = 20. Welche Zahl | a | echter Mangel | „x Personen“ im Text nennen. |
| definitionsmenge | [40] | Für eine Busfahrt gilt: Jeder zahlt 480/x Euro. Man löst 480 | a | echter Mangel | „Bei x Mitfahrenden“ im Text ergänzen. |
| definitionsmenge | [41] | Gegen die Strömung braucht ein Boot für 36 km die Zeit 36/(v | a | echter Mangel | „Bei v km/h“ ergänzen. |
| definitionsmenge | [43] | Ein 25-m-Becken wird mit zwei Leitungen gefüllt; die erste a | a, d | echter Mangel | x einführen und die Angaben zum Becken kürzen. |
| definitionsmenge | [44] | Für die Kosten pro Kind gilt (240 + 4x)/x = 10. Jemand sagt: | a | echter Mangel | „Bei x Kindern“ ergänzen. |
| ein_bruch | [92] | Ein Klassenfoto kostet pro Kind 90/x + 2 Euro. Der Fotograf  | a, d | echter Mangel | x einführen („bei x Kindern“) und Text entlasten. |
| ueber_kreuz | [115] (+ 122); 2 Aufgaben | Löse 30/v = 45/(v + 10) (zwei Fahrzeuge, gleiche Zeit). Wie  | a | echter Mangel | „Das erste Fahrzeug fährt mit v km/h“ ergänzen. |
| ueber_kreuz | [141] | Für zwei Boote gilt 24/(v − 2) = 36/(v + 2). Jemand multipli | a | echter Mangel | Geschwindigkeit des ersten Boots als v benennen. |
| scheinloesung | [208] | Für die Kosten pro Person gilt 120/(x − 3) = 10. Löse und gi | a | echter Mangel | „x Personen“ nennen. |
| scheinloesung | [215] | Für eine Fahrt gilt 45/(v − 5) = 3. Löse und gib v an. | a | echter Mangel | „v km/h“ nennen. |
| scheinloesung | [216] | Für den Saftanteil gilt 2/(2 + x) = 2. Was gilt für die Lösu | a, f | echter Mangel | x als Anzahl nennen; der Saftanteil „2“ ist unmöglich, Zahlen ändern. |
| scheinloesung | [230] | Für die Fahrzeit gegen die Strömung gilt 24/(v − 4) = 3. Man | a | echter Mangel | „v km/h“ nennen. |
| scheinloesung | [235] | Für die Fahrzeit gilt 60/(v − 10) = t. Für welches t ist v = | a | echter Mangel | „v km/h“ und t als Fahrzeit nennen. |
| graphisch | [317] | Die Kosten pro Person sind f(x) = 240/x Euro. Am Graphen lie | a, b | echter Mangel | x als Personenzahl nennen; „f(x)“ in der Erklärung einführen oder durch Worte ersetzen. |
| graphisch | [318] | Für eine 180-km-Fahrt gilt t(v) = 180/v. Am Graphen sucht ma | a, b | echter Mangel | v als Geschwindigkeit, „t(v)“ erklären oder durch Worte ersetzen. |
| graphisch | [322] | Für die Fahrzeit gilt t(v) = 120/v. Jemand liest am Graphen  | a, b | echter Mangel | v als Geschwindigkeit nennen, „t(v)“ erklären oder ersetzen. |
| definitionsmenge, scheinloesung, ein_bruch, ueber_kreuz, graphisch | [45] (+ 232, 234, 90, 105, 137, 138, 140, 142, …); 21 Aufgaben | 300 € Hüttenmiete werden geteilt, 4 Betreuer zahlen nichts:  | a | Grenzfall | Die Bedeutung der Variablen ergibt sich nur aus der Frage oder einer Klammer hinter dem Term; im Text vor die Gleichung stellen. In [320] zusätzlich d und f. |
| ein_bruch | [56] | Teilt man 30 durch eine Zahl und subtrahiert 2, erhält man d | d | Grenzfall | Verschachtelte Formulierung; in zwei Sätze teilen. |
| ein_bruch, hauptnenner | [58] (+ 179, 180); 3 Aufgaben | Löse (2x + 1)/(x − 3) = 2. | b | Grenzfall | „L = …“ steht vor der Karte scheinloesung (Lösungsmenge dort erst erklärt); Schreibweise vorher einführen oder weglassen. |
| ein_bruch | [48] (+ 50, 52, 54, 59, 60, 61, 64, 67, …); 12 Aufgaben | Löse 3/x = 3. | g | Grenzfall | W benutzt „Umkehrfrage“, ein Wort der Erklärung fehlt; durch „Rückfrage: Welche Zahl ...?“ ersetzen oder erklären. |
| hauptnenner, scheinloesung, definitionsmenge | [178] (+ 224, 238, 31); 4 Aufgaben | Löse 3/(x − 2) + 1/(x + 2) = 4/(x² − 4). | g | Grenzfall | H nennt binomische Formel / „Klammere aus“, beides gehört nicht zu diesem Thema; Vorwissen als Voraussetzung ausweisen. |
| hauptnenner | [146] | Zwei Pumpen leeren einen Teich. Die erste allein schafft es  | g | Grenzfall | H „pro Minute bzw. Stunde“ lässt offen, welche Einheit gilt; auf eine Einheit festlegen. |
| definitionsmenge | [36] | In einer Wertetabelle zu 5/(x + 4) steht bei x = −4 „Fehler“ | e | Grenzfall | „Wertetabelle“ ohne Grafik; Tabelle als Grafik anhängen oder Werte im Text nennen. |
| verhaeltnis | [274] | Stimmt: „Aus a : b = c : d folgt a : c = b : d“ (alle Zahlen | b | Grenzfall | Antwortoption „gleichwertig“ ist nicht eingeführt; „gleich“ verwenden. |
| graphisch | [288] (+ 317, 318, 322); 4 Aufgaben | Für 120 km braucht man t = 120/v Stunden (v in km/h). Am Gra | e | Grenzfall | „Am Graphen liest man ab“ ohne angehängte Grafik (von 28 Aufgaben der Karte graphisch haben nur diese vier keine); Grafik anhängen oder Text umstellen. |
| graphisch | [313] (+ 314, 315); 3 Aufgaben | Für welche Zahl c hat 2/(x − 1) = c keine Lösung? Entscheide | b, g | Grenzfall | W benutzt „Asymptote“, „Feld“ (für Quadrant) und „Ursprungsgerade“; durch erklärte Wörter ersetzen. |

## 7. terme.umformen (Kind 2)

295 Aufgaben, 192 Gerüste gelesen, eine Grafik (Tabelle, passend). Hauptbefund: 173 der 179 Aufgaben mit Schablone tragen den Hinweis „Tippe den ganzen Term ein“, die Schablone verlangt aber nur Zahlen in Feldern.

| Karte | Position (Array-Index) | Text (Anfang) | Kat. | Bewertung | Vorschlag |
|---|---|---|---|---|---|
| zusammenfassen, produkte, minusklammer, ausmultiplizieren, summe_mal_summe, ausklammern, aequivalenz, binomisch | [0] (+ 1, 2, 3, 4, 5, 7, 8, 9, …); 173 Aufgaben | Fasse zusammen: 3x² − 2x − 5x² − 7 − x | c | echter Mangel | Hinweis anpassen („Trage die Zahlen in die Felder ein“), denn die Schablone nimmt nur Zahlen auf; App-Anzeige nicht geprüft. |
| zusammenfassen | [29] | Welcher Term ist gleichwertig zu 7x − 5x + 8? | b | echter Mangel | „gleichwertig“ durch „äquivalent“ oder „gleich“ ersetzen (schon in Welle 1 gemeldet). |
| zusammenfassen | [11] | Im Term 4ab + 3a² − ab + 2a: Welche beiden Glieder sind glei | b | Grenzfall | H benutzt „Hochzahl“, die Erklärung kennt „Exponent“. |
| minusklammer | [64]; 2 Aufgaben | Löse die Klammer auf: −4(7x + 1) | c | Grenzfall | Aufgabe verlangt das Ausmultiplizieren, das erst die folgende Karte erklärt; Aufgabe verschieben. |
| produkte | [63] | Welches Vorzeichen hat (−a) · (−a)² · (−a)³ für eine positiv | d, g | Grenzfall | Potenzen negativer Basen und dreifaches Produkt in einer Bonusaufgabe; Schritte in der Lösung ausführlicher fassen. |

## 8. terme.bruchterme (Kind 2)

330 Aufgaben, 296 Gerüste gelesen. Keine Grafik im Bestand; die Erklärung nennt als Bilder `koordinaten`, `tabelle` und `bruchstreifen`. Hauptbefund: In vielen Sachaufgaben steht x nur im Bruch, ohne dass der Text sagt, was x ist (R1); dazu 29 Aufgaben der Karte erweitern mit Hinweis „Tippe den ganzen Term ein“ bei einer Schablone mit Feldern.

| Karte | Position (Array-Index) | Text (Anfang) | Kat. | Bewertung | Vorschlag |
|---|---|---|---|---|---|
| erweitern | [142] (+ 143, 144, 145, 146, 147, 148, 149, 150, …); 29 Aufgaben | Erweitere 7/(3x) auf den Nenner 12x². Gib den neuen Zähler e | c | echter Mangel | Hinweis „Tippe den ganzen Term ein“ passt nicht zur Schablone mit Feldern; Hinweis wie bei den übrigen Schablonen („Trage die Zahlen in die Felder ein“). App-Anzeige nicht geprüft. |
| erweitern | [144] (+ 150, 183); 3 Aufgaben | Gib den Hauptnenner von 1/(4x) und 5/(6x²) an. | b | echter Mangel | „Hauptnenner“ bzw. „kleinster gemeinsamer Nenner“ wird erst in der Karte addieren eingeführt; Begriff im Einstieg von erweitern nennen oder Aufgaben in addieren verschieben. |
| erweitern | [160] (+ 167, 168, 179, 180, 181, 183, 184); 8 Aufgaben | Ein Garten wird pro Woche zu 3/(2x) umgegraben. Schreibe den | a, f | echter Mangel | x kommt nur im Bruch vor (etwa „pro Stunde 1/x eines Beckens“); „bei x …“ in den Text aufnehmen und ein vorstellbares Bild wählen. |
| addieren, fehler_finden | [225] (+ 227, 230, 320); 4 Aufgaben | Zwei Pumpen leeren pro Stunde 1/x und 2/x eines Beckens. Wel | a | echter Mangel | Wie bei den Pumpen-Aufgaben x einführen („bei x …“). |
| multiplizieren, fehler_finden | [251] (+ 258, 272, 276, 277, 306); 6 Aufgaben | Käse kostet 18/x Euro pro kg, man kauft x/6 kg. Was kostet d | a, f | echter Mangel | Wie die bekannten Fälle: x einführen und sagen, was x ist; „Preis pro Meter 10/x bei x/2 Metern“ ist nicht vorstellbar, besser Zahlen einsetzen. |
| definitionsmenge | [18] (+ 26, 25); 3 Aufgaben | Gegen die Strömung gilt für die Fahrzeit 24/(v − 6) Stunden. | a | echter Mangel | v bzw. x im Text einführen („bei v km/h“, „bei x Personen“). |
| definitionsmenge | [40] | Ein 2 m tiefer Teich wird mit zwei Pumpen geleert; die zweit | a, d | echter Mangel | x im Text einführen („bei x Stunden“); die Teichtiefe ist eine bewusste Störangabe (H fragt danach), das x fehlt aber. |
| definitionsmenge | [41] | Pro Kind kostet ein Ausflug (240 + 4x)/x Euro. Jemand sagt:  | a | echter Mangel | „Bei x Kindern“ im Text ergänzen. |
| termwert | [90] | Der Durchschnittspreis ist (36 + 2x)/x Euro. Jemand rechnet  | c | echter Mangel | Zwei Optionen nennen 8 € als richtig und sagen „Falsch“; die Option mit „36 : 6 + 2 = 8, aber man muss mit 6 malnehmen“ nennt eine richtige Rechnung falsch. Option umformulieren. |
| definitionsmenge, termwert, kuerzen, addieren, fehler_finden | [38] (+ 63, 70, 71, 87, 89, 111, 212, 226, …); 13 Aufgaben | Ein Radfahrer fährt 30 km gegen den Wind, der ihn um 5 km/h  | a | Grenzfall | x oder v steht nur in der Frage („für x = …“); „bei x Personen“ im Text ergänzen. |
| kuerzen, multiplizieren | [101] (+ 119, 133, 134, 135, 136, 138, 139, 241, …); 11 Aufgaben | Ein Rechteck hat den Flächeninhalt (6x² + 3x) cm² und ist 3x | a | Grenzfall | x als Längenparameter ohne Einführung; „Für eine Zahl x“ ergänzen. |
| kuerzen | [93] (+ 97, 103, 104); 4 Aufgaben | Kürze vollständig: 18x³/(12x⁴) | g | Grenzfall | Kürzen von x³/x⁴ gehört nicht zur Erklärung der Karte kuerzen (erst in multiplizieren). Regel „Potenzen durch Potenzen kürzen“ ergänzen. |
| kuerzen | [96] (+ 108, 109, 110, 116, 123, 132); 7 Aufgaben | Kürze vollständig: (x² − 8x)/(7x) | c | Grenzfall | Die Erklärung sagt „eine gemeinsame Zahl vor die Klammer ziehen“, die Aufgaben verlangen x oder 3x; Wortlaut der Erklärung erweitern. |
| kuerzen, multiplizieren, fehler_finden | [102] (+ 105, 120, 125, 141, 265, 285, 315, 319); 9 Aufgaben | Kürze vollständig: (x² − 49)/(x − 7) | g | Grenzfall | binomische Formeln in H/W gehören zu terme.umformen; Voraussetzung ausweisen. |
| kuerzen, erweitern, addieren | [124] (+ 174, 219); 3 Aufgaben | Kürze vollständig: (x − 4)/(4 − x) | g | Grenzfall | „Minus ausklammern“ ((4 − x) = −(x − 4)) steht nicht in der Erklärung; als Schritt ergänzen. |
| definitionsmenge | [31] (+ 32, 36); 3 Aufgaben | Gib die Definitionsmenge von (x + 2)/(x² − 4x) an. | g | Grenzfall | H/W setzen Ausklammern und Kürzen voraus, bevor die Karte kuerzen kommt; Aufgaben verschieben oder Hinweis streichen. |
| definitionsmenge | [33] | Gib die Definitionsmenge von x/(2x + 1) : (x − 3)/x an. | g | Grenzfall | Teilen durch einen Bruchterm in der Definitionsmenge, bevor multiplizieren dran ist; verschieben. |
| termwert | [47] (+ 53, 75, 79, 81, 83); 8 Aufgaben | Für welches x hat T(x) = 18/(x + 1) den Wert 6? | g | Grenzfall | Umkehrung („für welches x ist der Wert …“) und Multiplizieren mit dem Nenner nicht erklärt; Schritt in termwert ergänzen. |
| fehler_finden, termwert | [293] (+ 89); 2 Aufgaben | Die Umformung (x + 6)/(x + 2) = 6/2 ist falsch. Für welches  | g | Grenzfall | Gleichung bzw. Ungleichung mit Bruchtermen lösen wird nicht erklärt; als Bonus einstufen. |
| termwert | [54] (+ 89); 2 Aufgaben | Welchen Wert kann T(x) = (2x + 1)/x für kein x annehmen? | g | Grenzfall | H „Teile den Bruch auf“ (a + b)/c = a/c + b/c ist nicht erklärt; Regel ergänzen. |
| multiplizieren, addieren, fehler_finden | [267] (+ 268, 205, 213, 228, 325); 6 Aufgaben | Was ist der Kehrwert von (x + 2)/(3x)? | b | Grenzfall | „Kehrwert“ statt „Kehrbruch“ (so heißt es in der Erklärung); Wort angleichen. |
| termwert | [50] | In Zelle A1 steht 4. In B1 steht =(A1+2)/(A1-1)/2. Welchen W | b | Grenzfall | Tabellenkalkulation („Zelle A1“, „=(A1+2)…“) nicht eingeführt; Beispiel ohne Zellnamen formulieren. |
| kuerzen, fehler_finden | [129] (+ 318); 2 Aufgaben | Für T(x) = (2x + 4)/(x + 2) zeigt eine Tabelle: x = 1 → 2, x | e | Grenzfall | „Eine Tabelle zeigt …“ ohne Grafik (Werte stehen im Text); „Tabelle“ streichen oder Grafik anhängen. |
| definitionsmenge, erweitern | [42] (+ 186); 2 Aufgaben | Eine Gruppe teilt 300 € Hüttenmiete; 4 Betreuer zahlen nicht | d | Grenzfall | Mehrere Bedingungen (Hütte, ganzzahlig, Obergrenze bzw. verschachtelte Verneinung); in zwei Aufgaben teilen. |
| termwert | [82] | Für T(x) = (x + 1)/(x − 1): Berechne T(T(3)). | b, d | Grenzfall | T(T(3)) (Verkettung) nicht erklärt; als Bonus kennzeichnen. |
| kuerzen | [133] | Eine Rechnung über (12x + 36) € wird auf 12 Personen verteil | b | Grenzfall | Antwortoption „x + 36/12x“ lässt sich nicht eindeutig lesen; Klammern setzen. |
| fehler_finden | [302] | Warum darf man in (x + 3)/(x + 7) die x nicht kürzen? | g | Grenzfall | W endet mit „aber 3/7 = 3/7“ (Tautologie); „3/7 ≠ 1/2“ schreiben. |
| addieren, multiplizieren, fehler_finden | [231] (+ 280, 326); 3 Aufgaben | Berechne 1/(1 · 2) + 1/(2 · 3) + 1/(3 · 4) + … + 1/(9 · 10). | b | Grenzfall | Bonus-Aufgaben benutzen „Stammbrüche“, „Doppelbruch“ und „über Kreuz“; Wörter erklären. |

## 9. Zusammenfassung

Zahl der betroffenen Aufgaben (jede Aufgabe nur einmal gezählt, auch wenn sie in mehreren Zeilen vorkommt). Die Zählung folgt den Zeilen der Tabellen oben; „gleiches Gerüst“ ist mitgezählt, weil dieselbe Aufgabe mit anderen Zahlen denselben Fehler trägt.

| Thema | Aufgaben | davon echter Mangel | davon Grenzfall |
|---|---|---|---|
| zahlen.rechengesetze | 548 | 39 | 17 |
| zahlen.potenzen_basis | 269 | 0 | 18 |
| zahlen.natuerlich | 472 | 0 | 26 |
| gleichungen.bruch | 325 | 19 | 48 |
| terme.umformen | 295 | 174 | 2 |
| terme.bruchterme | 330 | 53 | 77 |
| Summe | 2 239 | 285 | 188 |

Die echten Mängel in einem Satz je Gruppe:

1. `zahlen.rechengesetze`: „Betrag“ in Hinweis/Lösungsweg von 37 Aufgaben und im Text von [262]; Hinweis „das Fache“ in [447].
2. `gleichungen.bruch`: 19 Aufgaben mit einer Variablen (v, x, t), die der Text nicht benennt (R1); drei davon führen zusätzlich Funktionsschreibweise f(x), t(v) ein.
3. `terme.umformen`: Hinweis „Tippe den ganzen Term ein“ bei 173 Aufgaben, deren Schablone nur Zahlen in Feldern verlangt; „gleichwertig“ in [29].
4. `terme.bruchterme`: gleicher Widerspruch zwischen Hinweis und Schablone bei 29 Aufgaben (erweitern); „Hauptnenner“ vor seiner Einführung in drei Aufgaben (erweitern); x oder v nicht eingeführt in Sachaufgaben der Karten definitionsmenge, erweitern, addieren, multiplizieren (zusammen rund 20 Aufgaben); eine Auswahlaufgabe [90] mit zwei Antworten, die den richtigen Wert 8 € nennen.
5. `zahlen.potenzen_basis` und `zahlen.natuerlich`: nach meiner Lesart nur Grenzfälle (stärkste: „Betrag“ im Lösungsweg von 10 Aufgaben; „Quersumme“ im Text von 8 Aufgaben).

## 10. Was nicht geprüft wurde

- **Darstellung in der App.** Ob Schablonen mit Feldern, Hinweis im Feld, Lücken-Aufgaben und Grafiken so erscheinen, wie die JSON-Dateien sie beschreiben, wurde nicht gesehen. Die beiden Befunde „Hinweis passt nicht zur Schablone“ (terme.umformen, terme.bruchterme/erweitern) gelten deshalb unter Vorbehalt: Wenn die App den Hinweis anders anzeigt oder nicht anzeigt, entfallen sie.
- **Richtigkeit der Lösungen.** Gelesen wurde auf Verständlichkeit und Passung zur Erklärung. Nachgerechnet habe ich nur, wo etwas auffiel (zum Beispiel [20], [90], [294] in terme.bruchterme). Das ersetzt keine Rechenprüfung (dafür gibt es `nachrechnen*.py`).
- **Abgeschnittene Hinweise und Lösungswege.** Beim Lesen waren H auf 130 und W auf 170 Zeichen gekürzt; bei längeren Lösungswegen (unter anderem terme.bruchterme [40], [91], [140], [183], [186], [228], [231], [275], [279], [280]) blieb der Schluss ungelesen.
- **Aufgaben mit gleichem Gerüst.** Gelesen wurde je Gerüst eine Aufgabe. Das Gerüst enthält Text, Optionen und Schablone, nicht H und W. Weicht der Hinweis oder der Lösungsweg einer Schwesteraufgabe ab (zum Beispiel der Satz in [302] gegenüber [311] in terme.bruchterme), kann ich das übersehen haben. Wortbefunde wurden dagegen über alle Aufgaben gesucht.
- **Vorwissen der Kinder.** Verglichen wurde nur mit der Erklärung desselben Themas und seiner früheren Karten. Ob ein Wort (Quersumme, Variable, binomische Formel, Kehrwert) aus anderen Themen, der Grundschule oder dem Lehrplan der Kinder bekannt ist, wurde nicht geprüft. Deshalb sind viele b- und g-Befunde Grenzfälle.
- **Bilder der Erklärung.** Die Schritte mit `[bild]` und die Bildtypen (koordinaten, tabelle, bruchstreifen, zahlenstrahl, stellentafel) wurden nur dem Namen nach mit den Aufgabentexten abgeglichen, nicht als Zeichnung gesehen.
- **Stufen, Einheiten, Antwortformate, Punktzahlen** (Felder `s`, `c`, `g`) sowie die Auswahl der Aufgaben je Karte (Verteilung übung/bonus/test) wurden nicht geprüft.

## 11. Wie verlässlich ist diese Lesung

Ich habe rund 1 600 Gerüste von Hand gelesen, über mehrere Sitzungen und in Textausgaben von je etwa 22 KB. Das ist viel Text und die Aufmerksamkeit lässt nach; ich schätze (nicht gemessen):

- **Kategorien a, c, e** (Variable nicht eingeführt, Widerspruch zur Erklärung, Grafik fehlt): gut prüfbar, weil es dafür Suchmuster gibt (Rate, `pro …`, Variable in Klammer, „Tabelle“, „Graph“). Ich rechne damit, dass ich etwa vier von fünf vorhandenen Fällen gefunden habe; Fälle in Karten mit vielen ähnlichen Gerüsten (gleichungen.bruch, terme.bruchterme) können mir einzeln entgangen sein, denn ich habe die Aufgaben einer Bauart nach dem ersten Treffer eher überflogen.
- **Kategorien b, d, f, g** (Fachwort, Überladung, Unvorstellbares, Hinweis erklärt anderes): hängen davon ab, was ich für bekannt halte. Hier liegt meine Trefferquote eher bei der Hälfte bis zwei Dritteln, und die Einstufung „Grenzfall“ ist oft eine Ermessensfrage.
- **Falsch-positive**: Unter den „echten Mängeln“ halte ich die Wort-Befunde (Betrag, gleichwertig, Hauptnenner) und die Variablen-Befunde für sicher; die Befunde zu Hinweis und Schablone sind sicher im JSON, aber ihre Wirkung in der App ist ungeprüft. [90] ist ein Urteil über zwei Optionen; ein anderer Leser könnte es als Grenzfall einstufen.
- Die Gerüst-Erkennung fasst nur Aufgaben zusammen, die nach Ersetzen aller Ziffernfolgen im Text, in den Optionen und in der Schablone gleich sind. Ein Gerüst kann also nicht zwei verschiedene Aufgabentexte verdecken. Aufgaben, die sich in Wörtern unterscheiden, wurden einzeln gelesen.

## 12. Hilfsskript

`lesepruefung-bestand-1-dump.py` (daneben im Ordner) gibt für ein Thema entweder die Erklärung (`e`) oder die Aufgaben je Gerüst (`t`) als Text aus. Aufruf aus dem Repo-Wurzelordner: `python3 -I inhalte/mathe-profi/lesepruefung-bestand-1-dump.py terme.bruchterme t`. Es liest nur und ändert nichts.
