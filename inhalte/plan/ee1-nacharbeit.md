# EE1-Nacharbeit: sieben Erklärungs-Ergänzungen neu formuliert (nur Textvorschlag)

Stand 14.12.2026. **Nur Vorschlag:** nichts eingespielt, kein Paket, keine Themen-Datei und keine Datenbank angefasst. Grundlage: `erklaerung-ergaenzungen-vorschlag.md/.json` (Nr. 26, 29, 32, 33 dort „zurückgestellt“), `ee1-29-paket.md` (Nr. 12, 20, 30 eingespielt, „spätere Präzisierungen“) und der Karteninhalt der Themen-Dateien `inhalte/themen/<thema>.json` (Stand Zweig `lernen-app`; die 29 eingespielten Ergänzungen stehen dort schon). Der Karteninhalt in der Datenbank wurde **nicht** gelesen (nicht geprüft).

Schreibweise wie bei den übrigen Ergänzungen: Wörterbuch = Paar [Wort, Erklärung], Regel = ein Satz an die Regel angehängt, Schritt = ein Satz in der Schrittfolge. `⟦…⟧` (Lücke zum Ausfüllen) bleibt, wo es schon steht, unverändert.

Alle Zahlen unten sind nachgerechnet (Python, `math`; Winkel mit `radians`).

## Nr. 26 – groessen.indirekt / unterscheiden („Direkt, indirekt oder keins von beiden?“) – Wörterbuch
- **Bisher (zurückgestellt):** „=120/A2“ – eine Formel in der Tabellenkalkulation: Die Zelle rechnet 120 geteilt durch die Zahl, die in Zelle A2 steht
- **Problem:** Grund für die Zurückstellung nicht belegt (der Nutzer fand sie auffällig). Befund aus dem Repo, vermutlich der Grund: (1) Der Wortlaut ist wortgleich Nr. 25 (Etappe „produkt“, Tippgemeinschaft mit 120 €); die Zahl 120 kommt auf der Karte „unterscheiden“ nirgends vor. (2) Die Aufgabe, für die er gedacht war (`T:groessen.indirekt#296`), benutzt `=36/A2`, `=A2*B2` und „nach unten kopiert“. Das erklärt der alte Text nicht: Die zweite Formel und das Kopieren fehlen. (3) Der Text erklärt nur eine Formel, aber nicht, was „A2“ ist.
- **Neu (Wörterbuch):** „=A2*B2“ – eine Formel in der Tabelle: Sie beginnt mit = und rechnet mit Zellen. A2 ist Spalte A, Zeile 2. Die Zelle nimmt die Zahlen aus A2 und B2 mal. Wird die Formel nach unten kopiert, wird aus A2 in der nächsten Zeile A3.
- **Beleg (nachgerechnet):** A2 = 4, B2 = `=36/A2` = 9, C2 = `=A2*B2` = 4 · 9 = 36. Nach unten kopiert: A3 = 6 → B3 = 36 : 6 = 6, C3 = 6 · 6 = 36; A4 = 9 → B4 = 4, C4 = 9 · 4 = 36. Spalte C zeigt überall 36 = konstantes Produkt, also indirekt proportional – das passt zur Karte („Gleiches Produkt: indirekt“) und zur Sollantwort von #296.

## Nr. 29 – funktionen.trig / bogenmass („Gradmaß und Bogenmaß“) – Regel
- **Bisher (zurückgestellt):** „Zurück geht es umgekehrt: Grad = Bogenmaß · 180° : π.“
- **Problem:** Grund nicht belegt (der Nutzer fand sie auffällig). Fachliche Einschätzung: Die Formel ist richtig, aber (1) „umgekehrt“ sagt nicht, was umgekehrt wird, (2) die Kette „· 180° : π“ ohne Beispiel ist für Kinder schwer lesbar, (3) die Karte baut den Gedanken „180° = π“ auf; der Satz nutzt ihn nicht. Es fehlt ein Beispiel, das man im Kopf nachrechnen kann.
- **Neu (Regel, Satz dazu):** Zurück ins Gradmaß: π steht für 180°. Aus π/3 wird 180° : 3 = 60°. Bei einer Dezimalzahl rechnest du Grad = Bogenmaß · 180° : π, zum Beispiel 2 · 180° : π ≈ 114,6°.
- **Beleg (nachgerechnet):** π/3 · 180° : π = 60,0° (genau 60). 3π/2 → 3 · 180° : 2 = 270,0°. 2 · 180° : π = 114,59…° ≈ 114,6°. Gegenprobe zur Karte: 60° ≈ 1,05 → 1,05 · 180° : π = 60,16…° ≈ 60° (Rundung des Bogenmaßes auf 2 Stellen).

## Nr. 32 – trigo.rechtwinklig / seite („Seitenlängen berechnen“) – Schritt
- **Bisher (zurückgestellt):** „Ist die Hypotenuse gesucht, teilst du: c = a : sin α.“
- **Problem:** Grund nicht belegt (der Nutzer fand sie auffällig). Fachliche Einschätzung: (1) Der Satz sagt nicht, dass a die Gegenkathete von α ist. (2) Er steht neben dem Fehlerhinweis der Karte „a = 10 : sin 35° ≈ 17,4 m ist falsch“ und wirkt wie ein Widerspruch: Dort ist die Hypotenuse bekannt und man darf nicht teilen, hier ist sie gesucht und man muss teilen. Das Kind braucht den Grund (welche Seite steht oben im Bruch) und eine Plausibilitätsprobe. (3) Ohne Zahlen bleibt es eine Formel.
- **Neu (Schritt):** Ist dagegen die Hypotenuse gesucht (a = 5,7 m, α = 35°): Aus sin 35° = 5,7 : c folgt c = 5,7 : sin 35° ≈ 5,7 : 0,574 ≈ 9,9 m. Die Hypotenuse ist die längste Seite, also muss mehr als 5,7 m herauskommen.
- **Beleg (nachgerechnet):** sin 35° = 0,5736. 5,7 : 0,5736 = 9,94 ≈ 9,9 m (mit 0,574: 9,93). Probe rückwärts: 10 · sin 35° = 5,74 ≈ 5,7 (das ist das Beispiel der Karte, es passt zusammen). Das Gegenbeispiel der Karte: 10 : sin 35° = 17,43 ≈ 17,4 m (falsch, wenn die Hypotenuse 10 m schon gegeben ist; die Höhe a = 5,7 m wäre sonst kürzer als die Rampe).

## Nr. 33 – zahlen.schranken / produkt („Schranken bei Produkten und Quotienten“) – Regel
- **Bisher (zurückgestellt):** „Kleinster Quotient: untere : obere.“ Die Regel der Karte lautet: „Größtes Produkt: ⟦obere · obere⟧. Größter Quotient: obere : untere.“
- **Problem:** Die Gegenprüfung wandte „ungenau“ ein (Wortlaut des Einwands im Repo nicht belegt; die Zeile in `bestand-berichtigung-6/README.md` nennt nur, dass der kleinste Quotient fehlt). Fachliche Einschätzung, zwei echte Lücken: (1) Nicht gesagt, **wovon** „untere“ und „obere“ gelten: untere Schranke des ersten Werts (Dividend) und obere Schranke des zweiten (Divisor). Wer „untere : obere“ als „untere Schranke beider Zahlen“ liest, rechnet falsch. (2) Die Regel gilt nur für **positive** Zahlen. Gegenbeispiel: a zwischen −2 und −1, b zwischen 1 und 2: die Quotienten a : b sind −2 (−2 : 1), −1 (−2 : 2 und −1 : 1) und −0,5 (−1 : 2); der kleinste ist −2 = untere : untere, nicht untere : obere (das wäre −1). Auf der Karte kommen nur positive Größen vor (Längen, Zeiten), die Einschränkung muss aber dort stehen, wo die Regel steht.
- **Neu (Regel, Satz dazu):** Kleinster Quotient (bei positiven Zahlen): untere Schranke der ersten Zahl : obere Schranke der zweiten. Beispiel: Länge von 7,5 bis 8,5 cm, Breite von 4,5 bis 5,5 cm: 7,5 : 5,5 ≈ 1,36 ist das Kleinste.
- **Beleg (alle vier Kombinationen nachgerechnet):** 7,5 : 5,5 = 1,364 (kleinster); 8,5 : 5,5 = 1,545; 7,5 : 4,5 = 1,667; 8,5 : 4,5 = 1,889 (größter, das ist „obere : untere“ der Karte). Jede Zahl dazwischen (z. B. 8 : 5 = 1,6) liegt zwischen 1,364 und 1,889. Damit ist der fachliche Einwand ausgeräumt: Die Richtung (unten durch oben) ist gesichert, die Zuordnung der Schranken ist benannt, und die Positivitätsbedingung steht dabei. Hinweis, nicht Teil des Vorschlags: Dieselbe Bedingung gilt für „Größter Quotient: obere : untere“ der Karte; sie dort zu ergänzen, wäre eine eigene Entscheidung.

## Nr. 12 – messen.prisma_zylinder / prisma_volumen („Volumen eines Prismas“) – Wörterbuch (eingespielt, präzisieren)
- **Bisher (eingespielt):** „Querschnitt“ – die Fläche, die man sieht, wenn man das Prisma quer durchschneidet; beim geraden Prisma so groß wie die Grundfläche G
- **Problem:** belegt in `ee1-29-paket.md`: „quer durchschneidet“ ist unscharf; gemeint ist der Schnitt parallel zur Grundfläche. Wer „quer“ als „von der Seite“ liest, schneidet längs und bekommt eine andere Fläche.
- **Neu (Wörterbuch, ersetzt den Eintrag „Querschnitt“; „Katheten“ bleibt):** „Querschnitt“ – die Fläche, die entsteht, wenn du das Prisma parallel zur Grundfläche durchschneidest. Beim geraden Prisma ist sie überall so groß wie die Grundfläche G.
- **Beleg (Karte „Schokoladenschachtel“, nachgerechnet):** G = 6 cm · 4 cm : 2 = 12 cm². Schnitt parallel zur Grundfläche in beliebiger Höhe, z. B. 7 cm über dem Boden: wieder ein Dreieck mit 6 cm und 4 cm, also 12 cm² = G. Schnitt von oben nach unten entlang der Dreieckshöhe: Rechteck 4 cm · 20 cm = 80 cm², das ist nicht der Querschnitt. Zweites Beispiel (Aufgabe R:K8-V143): Katheten 6 cm und 5 cm, G = 6 · 5 : 2 = 15 cm², Höhe 8 cm → V = 15 · 8 = 120 cm³.

## Nr. 20 – funktionen.gebrochen / asymptoten („Asymptoten bestimmen“) – Regel (eingespielt, präzisieren)
- **Bisher (eingespielt):** „Asymptoten: ⟦x = −b⟧ und ⟦y = c⟧. Das gilt für f(x) = a/(x + b) + c. Steht im Nenner x − 3, liegt die senkrechte Asymptote bei x = 3.“
- **Problem:** belegt in `ee1-29-paket.md`: Die Regel gilt nur für a ≠ 0. Bei a = 0 ist f(x) = c, nur eine waagrechte Gerade (mit Lücke bei x = −b), keine Hyperbel mit Asymptoten.
- **Neu (Regel, ersetzt die Regel der Karte; die Lücken ⟦ ⟧ bleiben):** Asymptoten: ⟦x = −b⟧ und ⟦y = c⟧. Das gilt für f(x) = a/(x + b) + c mit a ≠ 0, denn bei a = 0 bleibt nur die Gerade y = c übrig. Steht im Nenner x − 3, liegt die senkrechte Asymptote bei x = 3.
- **Beleg (nachgerechnet):** a = 2, b = −3, c = 1: f(x) = 2/(x − 3) + 1. f(103) = 1,02; f(1 003) = 1,002; f(10 003) = 1,0002 → nähert sich y = 1. f(3,001) = 2 001: wächst beim Annähern an x = 3 ohne Grenze. Dagegen a = 0: f(x) = 0/(x + 4) − 3 = −3 für jedes x ≠ −4; der Graph ist nur die Gerade y = −3, keine Hyperbel.

## Nr. 30 – raum.pyramide_kegel_kugel / kugel („Volumen und Oberfläche der Kugel“) – Wörterbuch (eingespielt, präzisieren)
- **Bisher (eingespielt):** „π“ – die Kreiszahl. Rechne mit der π-Taste oder mit 3,14.
- **Problem:** belegt in `ee1-29-paket.md`: 3,14 ist nur ein Näherungswert. Der Satz stellt „π-Taste“ und „3,14“ gleichrangig hin, obwohl die Ergebnisse leicht verschieden sind.
- **Neu (Wörterbuch, ersetzt den Eintrag „π“):** „π“ – die Kreiszahl, etwa 3,14159… Am genauesten rechnest du mit der π-Taste. 3,14 ist nur ein Näherungswert, das Ergebnis weicht ein wenig ab.
- **Beleg (Beispiel der Karte, nachgerechnet):** r = 6 cm. V = ⁴⁄₃ · π · 216 = 904,78 cm³ (π-Taste, Karte: ≈ 904,8). Mit 3,14: ⁴⁄₃ · 3,14 · 216 = 904,32 cm³, Unterschied 0,46 cm³. Oberfläche: 4 · π · 36 = 452,39 cm² gegen 4 · 3,14 · 36 = 452,16 cm². Beide Wege sind zulässig, das Ergebnis weicht aber im Bruchteil ab; deshalb „Näherungswert“.

## Nicht geprüft
- Der Karteninhalt in der echten Datenbank (nur die Themen-Dateien im Repo gelesen; sie entsprechen laut `ee1-29-paket.md` der Datenbank, bei Nr. 26, 29, 32, 33 ohnehin unverändert).
- Ob der Nutzer bei Nr. 26, 29 und 32 genau diesen Anstoß hatte (die Gründe oben sind Einschätzung, nicht Beleg), und der genaue Wortlaut des Einwands zu Nr. 33.
- Länge in der App (Umbruch, Kartenhöhe), Anzeige am Gerät; Vorlagen- und Aufgabenbezug (`T:groessen.indirekt#296` u. a.) nur anhand der Themen-Dateien gelesen.
- Lehrplanbezug (Jahrgangsstufe, Wortwahl LehrplanPLUS Bayern) nur nach fachlichem Wissen, nicht am Lehrplantext.
- Einspielen: Die Nr. 12, 20, 30 stehen schon in der Datenbank; ein Austausch bräuchte ein neues Paket mit eigener md5-Bindung (alter Wortlaut → neuer), nicht das Paket EE1-29.
