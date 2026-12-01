# Regelbezug der Lernkarten – Redaktion 1

Stand 01.12.2026, Zweig `regelbezug-offen` (Basis `lernen-app` 84f221c7). Nur Zuordnung Lernkarte → Regel; keine App, keine Aufgaben, keine Datenbank geändert.

## Ergebnis in Zahlen

| | Karten |
|---|---|
| vorher offen | 124 (Klasse 5: 5, Klasse 8: 19, übrige 100) |
| jetzt festgelegt mit Regel (quelle `redaktion`) | 106 |
| jetzt ausdrücklich „keine Regel“ (quelle `redaktion`, `keine_regel: true`) | 18 |
| noch offen | 0 |
| unverändert (Aufgaben 420, Thema 131) | 551 von 675 |

Stichprobe der automatischen Zuordnung: 60 Karten gelesen, 50 passt, 10 fraglich, 0 falsch (unten).

## Mechanismus

Es gab keine Eingabedatei für Festlegungen. Neu: `inhalte/plan/regelbezug-festlegungen.json` im Format `{thema: {lernkarte: {regel, weitere, begruendung}}}`, von Hand gepflegt; `tools/regelbezug_lernkarten.py` übernimmt sie mit `quelle: "redaktion"`.

- `regel: null` heißt ausdrücklich „keine Regel“ (Eintrag dann mit `keine_regel: true`, `weitere` leer); die App zeigt keinen Verweis, wie bei `offen`.
- Pflicht: `begruendung` (ein Satz); `weitere` höchstens zwei verschiedene Kennungen, nicht die Hauptregel; alle Kennungen aus `kennungen.json`; Thema und Lernkarte müssen im Bestand stehen. Sonst bricht das Werkzeug ab.
- Eine Festlegung gilt nur für Karten, die sonst „offen“ wären. Sie überschreibt nie eine Zuordnung aus Aufgaben oder Thema (trifft sie eine Karte, die inzwischen eine Regel hat, wird sie ignoriert und auf stderr gemeldet). So ändert eine spätere rollend-Runde nichts stillschweigend.
- Festgelegte Karten stehen nicht mehr in der Liste `redaktion` der erzeugten Datei.
- Der Kopftext `regeln_fuer_die_zuordnung` nennt die vierte Quelle (einzige Textänderung außerhalb der Karten).
- Test: `python3 -I tools/tests/regelbezug_festlegungen_test.py` (OK). Er prüft: Datei gültig; jede festgelegte Karte richtig übernommen; alle anderen 551 Karten gleich dem Lauf ohne Festlegungen; jede festgelegte Karte war ohne Festlegung offen; keine Überschreibung; zehn Fehlerfälle brechen ab; `--pruefen` auf dem Stand.

Diff der erzeugten Datei gegen `lernen-app`: 124 Karten geändert (alle `offen` → `redaktion`), 551 unverändert, Themen-Kopfdaten (`thema_id`, `klasse_gym_by`), `teile` gleich; die Liste `redaktion` ist leer.

## Festlegungen Klasse 5 und 8 (24 Karten)

Grundlage: Erklärung der Etappe (`inhalte/themen/<thema>.json`), Merksatz und Fehlbilder der Regel (`kennungen.json`), Nachbarkarten desselben Themas, wo vorhanden der Entwurf `ergaenzung/einzelregeln-neu.json` (Idee je neue Regel; „Entwurf, nichts eingespielt“).

| Kl. | Karte | Hauptregel | weitere | Begründung |
|---|---|---|---|---|
| 5 | groessen.einheiten / kommaschreibweise | `id.verhaeltnisse.groesse` | `rr.stellenwert` | Die Ergänzung zum Regel-Universum (N-V01) ordnet die Kommaschreibweise der Idee „Größe“ zu; die Stellen hinter dem Komma sind Stellenwerte. |
| 5 | messen.flaechen / sachaufgaben | `id.flaeche_raum.auslegen` | `id.flaeche_raum.aus_dem_rechteck` | Die Frage „Rand oder Fläche?“ ist der Unterschied Umfang gegen Auslegen und Zählen (Fehlbild der Regel: Umfang statt Fläche); gerechnet wird mit Rechteckformeln. |
| 5 | zahlen.ganz / umkehraufgabe | `rr.gegenrechnung` | `rr.waage`, `rr.plusminus` | Die Karte lehrt rückwärts rechnen (aus + 7 wird − 7); Fehlbild der Regel „□ + 7 = 3, also □ = 10“ ist genau der Fehler der Karte. |
| 5 | zahlen.potenzen_basis / quadrat | `rr.potenz` | – | Quadratzahlen sind „Zahl mal sich selbst“ (hoch 2); Fehler 14² = 28 steht bei den Potenz-Fehlbildern. |
| 5 | zahlen.rechengesetze / termaufbau | `id.algebra.term` | `rr.reihenfolge` | Terme nach der letzten Rechnung benennen; die Wörter-Tafel ordnet Summe/Differenz/Produkt der Regel „Term und Variable“ zu, die letzte Rechnung folgt der Reihenfolge. |
| 8 | funktionen.gebrochen / achsenpunkte | `id.funktionen.zuordnung` | `id.algebra.gleichung_loesen` | f(0) einsetzen (zu x gehört y) und Nullstelle (y = 0) auseinanderhalten; wie bei funktionen.grundbegriffe/nullstellen, die Nullstelle selbst ist eine zu lösende Gleichung. |
| 8 | funktionen.gebrochen / asymptoten | `id.funktionen.gleichung_form` | `id.algebra.erlaubte_zahlen` | Die Asymptoten x = −b und y = c liest man aus der Form a/(x + b) + c ab; die senkrechte ist der verbotene Nenner-Wert. |
| 8 | funktionen.gebrochen / beurteilen | `id.funktionen.gleichung_form` | `id.algebra.erlaubte_zahlen` | Aussagen über die Hyperbel prüft man an Asymptoten und Definitionsmenge, die aus der Gleichungsform folgen; „nie genau 0“ hängt am verbotenen Nenner. |
| 8 | funktionen.gebrochen / definitionsmenge | `id.algebra.erlaubte_zahlen` | `id.funktionen.gleichung_form` | Die Karte lehrt „Nenner gleich 0 setzen und dieses x streichen“, also genau „Durch null teilen geht nie – prüfe das zuerst“. |
| 8 | funktionen.gebrochen / parameter | `id.funktionen.gleichung_form` | – | Wie b und c in der Gleichung den Graphen nach rechts/links und oben/unten verschieben, ist der Kern von „Die Gleichung verrät die Form“. |
| 8 | funktionen.grundbegriffe / funktionswert | `id.funktionen.zuordnung` | `rr.reihenfolge` | x einsetzen und das zugehörige y ausrechnen ist die Zuordnung; der Fehler (2 + 3) · 5 statt 2 · 5 + 3 ist ein Reihenfolge-Fehler. |
| 8 | funktionen.grundbegriffe / punkt_graph | `id.funktionen.zuordnung` | – | Punktprobe heißt: zu x = 4 das y bestimmen und vergleichen; der Fehler x und y vertauscht ist ein Zuordnungs-Fehlbild. |
| 8 | funktionen.linear / ablesen | `id.funktionen.gleichung_form` | `id.funktionen.wachstum` | m und t liest man aus der Form y = m · x + t; m ist zugleich der gleichbleibende Zuwachs je Schritt. |
| 8 | funktionen.linear / graph_ablesen | `id.funktionen.gleichung_form` | `id.funktionen.wachstum` | Zeichnen und Ablesen verbindet Gleichung und Graph (Ergänzung N-U03 ordnet die Idee „Gleichung und Form“ zu); das Steigungsdreieck ist der gleiche Zuwachs je Schritt. |
| 8 | funktionen.linear / schnittpunkte | `id.algebra.gleichung_loesen` | `rr.waage`, `id.funktionen.zuordnung` | Schnittpunkt = die x suchen, für die beide Terme gleich sind, also eine Gleichung lösen; das Umformen dabei ist die Waage. |
| 8 | gleichungen.bruch / scheinloesung | `id.algebra.erlaubte_zahlen` | `id.algebra.gleichung_loesen` | Eine Lösung gilt nur, wenn sie in der Definitionsmenge liegt: „Durch null teilen geht nie – prüfe das zuerst“. |
| 8 | gleichungen.bruch / ueber_kreuz | `rr.waage` | `id.algebra.erlaubte_zahlen` | Über Kreuz multiplizieren heißt beide Seiten mit beiden Nennern malnehmen, also auf beiden Seiten dasselbe tun; verbotene Nenner-Werte vorher bestimmen. |
| 8 | messen.koerper_darstellung / schraegbild | `id.flaeche_raum.haut` | – | Das Schrägbild zeigt den Körper im Raum; die Regel „Haut des Körpers“ nennt Netz und Schrägbild ausdrücklich (Ergänzung N-F08). |
| 8 | messen.kreisberechnung / umfang | `id.flaeche_raum.aus_dem_rechteck` | `id.geometrie.aehnlich` | Wie die übrigen Kreis-Karten des Themas; Fehlbild „Durchmesser statt Radius“ steht dort. Dass u : d für jeden Kreis gleich (π) ist, ist Ähnlichkeit. |
| 8 | messen.prisma_zylinder / prisma_umstellen | `id.flaeche_raum.aus_dem_quader` | `id.flaeche_raum.aus_dem_rechteck` | V = G · h wird nach h umgestellt (Grundfläche mal Höhe); die Trapez-Grundfläche kommt aus dem Rechteck. |
| 8 | messen.prisma_zylinder / verstehen | `id.flaeche_raum.aus_dem_quader` | – | Gleiche Grundfläche und Höhe geben gleiches Volumen (wie die Nachbarkarte cavalieri). |
| 8 | messen.prisma_zylinder / zylinder_volumen | `id.flaeche_raum.aus_dem_quader` | `id.flaeche_raum.aus_dem_rechteck` | V = G · h mit der Kreisfläche als Grundfläche; Rohr = Grundfläche außen minus innen. |
| 8 | stochastik.grundbegriffe / rel_haeufigkeit | `id.daten.anteil` | `id.verhaeltnisse.prozent` | Relative Häufigkeit ist der Anteil an allen Versuchen (wie laplace/begriffe in diesem Thema); die Angabe in Prozent folgt der Prozent-Regel. |
| 8 | terme.bruchterme / termwert | `id.algebra.erlaubte_zahlen` | `id.algebra.term`, `rr.reihenfolge` | Zentral ist: einsetzen und merken, dass der Term bei Nenner 0 nicht definiert ist (Fehler der Karte); Zähler und Nenner werden zuerst getrennt berechnet. |

## Festlegungen übrige 100 Karten (Klassen 6, 7, 9, 10, ohne Klasse)

| Kl. | Karte | Hauptregel | weitere | Begründung |
|---|---|---|---|---|
| 6 | bruch.brueche / anteil_bestimmen | `id.zahlen.schreibweisen` | `rr.kuerzen` | Teil durch Ganzes als Bruch schreiben und kürzen: der Anteil als Bruch (eine der Schreibweisen derselben Zahl). |
| 6 | bruch.brueche / bruchteil_von | `id.zahlen.schreibweisen` | `rr.verhaeltnis` | Ergänzung N-Z15 ordnet „Bruchteil einer Größe“ der Idee Schreibweisen zu; erst durch den Nenner, dann mal Zähler ist auch „erst auf eins, dann auf viele“. |
| 6 | bruch.brueche / ganzes_bestimmen | `id.zahlen.schreibweisen` | `id.verhaeltnisse.wert_fuer_eins` | Ergänzung N-Z16 ordnet „Das Ganze aus dem Teil“ den Schreibweisen zu; rückwärts über „ein Teil“ ist Wert für eins. |
| 6 | bruch.brueche / gemischte_zahlen | `id.zahlen.schreibweisen` | – | Ergänzung N-Z13/N-Z14 ordnen die Umwandlung gemischte Zahl / unechter Bruch den Schreibweisen zu. |
| 6 | bruch.brueche / ggt | `id.zahlen.bausteine` | `rr.kuerzen` | Teiler und ggT gehören zu den Bausteinen (Primzahlen, Teiler, Vielfache); der ggT dient dem Kürzen. |
| 6 | bruch.brueche / gleichwertig | `rr.kuerzen` | `rr.verhaeltnis` | Beide Zahlen mit derselben Zahl malnehmen oder teilen ist Erweitern und Kürzen; das Ergebnis dient der Verhältnisgleichung. |
| 6 | bruch.brueche / kgv | `id.zahlen.bausteine` | `rr.bruchrechnen` | Vielfache und kgV gehören zu den Bausteinen; das kgV liefert den Hauptnenner beim Bruchrechnen. |
| 6 | bruch.brueche / vergleichen | `rr.kuerzen` | `id.zahlen.zahlengerade` | Ungleiche Nenner werden durch Erweitern auf den Hauptnenner gebracht; danach entscheidet der Zähler (links ist kleiner). |
| 6 | bruch.brueche / verhaeltnis_kuerzen | `rr.kuerzen` | `id.verhaeltnisse.groesse` | Beide Zahlen durch dieselbe Zahl teilen ist Kürzen; vorher gleiche Einheiten herstellen (Größe). |
| 6 | bruch.brueche / zahlbereiche | `id.zahlen.zahlengerade` | – | Die Karte lehrt Brüche und negative Brüche am Zahlenstrahl: weiter links ist kleiner. |
| 6 | bruch.dezimal / runden | `rr.stellenwert` | `id.zahlen.buendeln` | Runden heißt auf eine Stelle (Rundungsstelle) schauen; das Regel-Universum führt Runden unter „Bündeln in Zehnern“ (Gesetz Z2, Verweis V-20). |
| 6 | bruch.dezimal / stellenwerte | `rr.stellenwert` | `id.zahlen.buendeln` | Der Platz bestimmt den Wert einer Ziffer, auch hinter dem Komma; zehn Hundertstel sind ein Zehntel (Bündeln). |
| 6 | bruch.dezimal / vergleichen_ordnen | `id.zahlen.zahlengerade` | `rr.stellenwert` | Ergänzung N-Z17 ordnet das Vergleichen der Idee Zahlengerade zu; Endnullen und Stellen kommen aus dem Stellenwert. |
| 6 | bruch.rechnen / dezimal_geteilt | `rr.stellenwert` | `rr.kuerzen` | Das Komma bei beiden Zahlen gleich weit verschieben ist Stellenwert-Verschiebung und zugleich Erweitern mit einer Zehnerpotenz. |
| 6 | bruch.rechnen / dezimal_mal | `rr.stellenwert` | – | Ohne Komma rechnen und die Nachkommastellen zählen, also das Komma um Stellen verschieben: Stellenwert. |
| 7 | abbildungen.kongruenz / punktspiegelung | `id.geometrie.deckungsgleich` | – | Spiegeln an einem Punkt ist eine Deckungsabbildung (Ergänzung N-G11 ordnet sie der Idee „Deckungsgleich“ zu), wie die übrigen Abbildungen des Themas. |
| 7 | bruch.prozent_grundwert / zurueck | `id.verhaeltnisse.prozent` | `rr.gegenrechnung` | Zurück zum Grundwert heißt durch den Prozentfaktor teilen (Ergänzung N-V02 ordnet Prozent zu); Teilen macht das Malnehmen rückgängig. |
| 7 | gleichungen.linear / klammern | `rr.ausmultiplizieren` | `rr.minusklammer`, `rr.waage` | Die Karte lehrt, zuerst die Klammern aufzulösen (jeder Teil wird malgenommen, Minusklammer); danach löst die Waage. Die Aufgaben tendieren zur Waage (5 von 8), die Erklärung zum Ausmultiplizieren. |
| 7 | terme.umformen / gleichungen_binomisch | `rr.ausmultiplizieren` | `id.algebra.gleichung_loesen` | Beide Seiten ausmultiplizieren (binomische Formeln), dann zusammenfassen und lösen; 5 von 8 Aufgaben tragen diese Regel. |
| 9 | abbildungen.aehnlichkeit / schwerpunkt | **keine Regel** | – | Der Schwerpunkt als Mittelwert der Eckpunkt-Koordinaten (und 2 : 1 auf der Seitenhalbierenden) steht in keiner Regel; „Ähnlich“ würde ein Kind hier nicht weiterbringen. Lücke im Universum. |
| 9 | funktionen.potenz / linear | `id.funktionen.zuordnung` | `rr.gegenrechnung` | x und y vertauschen und nach y auflösen; Umkehren heißt rückwärts rechnen. |
| 9 | funktionen.potenz / negativ | `rr.potenz` | `id.funktionen.gleichung_form` | x⁻ⁿ ist der Kehrwert 1/xⁿ; der Fehler „negativer Exponent = negatives Ergebnis“ steht bei den Potenz-Fehlbildern. |
| 9 | funktionen.potenz / parameter | `id.funktionen.zuordnung` | `id.algebra.gleichung_loesen` | Ein Punkt (u / v) gehört zum Graphen: einsetzen und nach a auflösen, wie bei der Punktprobe. |
| 9 | funktionen.potenz / quadratisch | `id.zahlen.hoch_zurueck` | `rr.gegenrechnung` | Umkehrung des Quadrierens ist Wurzelziehen, die Rechenschritte werden rückwärts genommen. |
| 9 | funktionen.potenz / spiegeln | `id.funktionen.zuordnung` | – | Aus P(a / b) wird P′(b / a): x und y werden getauscht, das Spiegeln an y = x ist nur die Zeichnung dazu. |
| 9 | funktionen.potenz / symmetrie | `id.funktionen.gleichung_form` | – | Gerader oder ungerader Exponent in der Gleichung verrät die Symmetrie des Graphen. |
| 9 | funktionen.potenz / umkehrbar | `id.funktionen.zuordnung` | – | Umkehrbar heißt: zu jedem y genau ein x; die Karte baut auf „zu jedem x genau ein y“ auf. |
| 9 | funktionen.potenz / verlauf | `id.funktionen.gleichung_form` | – | Exponent und Vorzeichen von a in der Gleichung bestimmen den Verlauf des Graphen. |
| 9 | funktionen.potenz / werte | `rr.reihenfolge` | `id.funktionen.zuordnung` | Erst potenzieren, dann mal a, negative Zahlen in Klammern: Reihenfolge; das Einsetzen selbst ist Zuordnung. |
| 9 | funktionen.potenz / wurzelfunktion | `id.zahlen.hoch_zurueck` | `id.funktionen.zuordnung` | Wurzel kehrt Quadrieren bzw. hoch drei um (nur für x ≥ 0): „Hoch rechnet hin, die Wurzel rechnet zurück“. |
| 9 | stochastik.verknuepft / additionssatz | `id.daten.anteil` | – | P(A ∪ B) = P(A) + P(B) − P(A ∩ B) rechnet Anteile; Verweis V-18 (Gesetz D16). |
| 9 | stochastik.verknuepft / mengen_verstehen | `id.daten.anteil` | – | Aussagen über Mengen und ihre Größen prüfen; Verweis V-18. |
| 9 | stochastik.verknuepft / schnitt | `id.daten.anteil` | – | Schnittmenge und Überlappung im Venn-Diagramm als Grundlage der Wahrscheinlichkeit (Verweis V-18 ordnet die Karten dem Anteil zu). |
| 9 | stochastik.verknuepft / venn | `id.daten.anteil` | – | Venn-Diagramm zum Zählen von Anteilen; Verweis V-18. |
| 9 | stochastik.verknuepft / verknuepfen | `id.daten.anteil` | – | ∩ und ∪ und P = günstige : mögliche; Verweis V-18. |
| 9 | stochastik.verknuepft / verstehen | `id.daten.anteil` | – | Wahrscheinlichkeiten liegen zwischen 0 und 1, Gegenereignis und Unvereinbarkeit; Verweis V-18. |
| 9 | stochastik.verknuepft / vierfeld | `id.daten.anteil` | – | Vierfeldertafel: Summen von Zeilen und Spalten, Anteile aus Teil und Ganzem; Nachbarkarte tafel_wkeit hat dieselbe Regel. |
| 10 | funktionen.exponential_log / faktor | `id.verhaeltnisse.prozent` | `id.funktionen.wachstum` | Zunahme um p % heißt mit 1 + p/100 malnehmen: genau „Prozent als Faktor“. |
| 10 | funktionen.exponential_log / graph | `id.funktionen.gleichung_form` | `id.funktionen.wachstum` | Aus der Gleichung a · b^x folgt, ob der Graph steigt oder fällt und wo er die y-Achse trifft. |
| 10 | funktionen.exponential_log / linear_oder_exponentiell | `id.funktionen.wachstum` | – | Gleiche Differenzen gegen gleiche Quotienten ist wörtlich die Regel „Plus gleich viel gibt eine Gerade, mal gleich viel eine steile Kurve“. |
| 10 | funktionen.exponential_log / logfunktion | `id.zahlen.hoch_zurueck` | `id.funktionen.zuordnung` | Die Logarithmusfunktion ist die Umkehrung von b^x: „Hoch rechnet hin, … zurück“. |
| 10 | funktionen.exponential_log / modell | `id.funktionen.wachstum` | `rr.potenz` | Ein Wachstumsmodell a · 2^(t/T) aufstellen heißt „mal gleich viel“ wiederholen. |
| 10 | funktionen.exponential_log / punkte | `id.funktionen.gleichung_form` | – | Verschieben und Strecken des Graphen wirkt in der Gleichung (x − 3 heißt nach rechts), wie bei der Parabel. |
| 10 | funktionen.exponential_log / werte | `rr.potenz` | `rr.reihenfolge` | Erst b^x (auch negative Hochzahlen), dann mit a malnehmen; der Fehler (5 · 2)³ ist ein Reihenfolge-Fehler. |
| 10 | gleichungen.exponential / gleiche_basis | `id.zahlen.hoch_zurueck` | `rr.potenz` | Beide Seiten als Potenz derselben Basis schreiben und die Hochzahlen vergleichen; dabei wird mit Potenzen umgegangen. |
| 10 | gleichungen.exponential / logarithmus | `id.zahlen.hoch_zurueck` | – | Der Logarithmus ist die Hochzahl, die aus b die Zahl x macht: b^y = x ⇔ y = log_b(x). |
| 10 | gleichungen.exponential / mit_log_loesen | `id.zahlen.hoch_zurueck` | `rr.waage` | Mit dem Logarithmus nach der Hochzahl auflösen; vorher die Potenz allein stellen (durch 3 teilen, wie bei der Waage). |
| 10 | gleichungen.exponential / potenzregel | `id.zahlen.hoch_zurueck` | `rr.potenz` | log_b(a^r) = r · log_b(a): Logarithmus und Potenz gehören zusammen. |
| 10 | gleichungen.exponential / verstehen | `id.zahlen.hoch_zurueck` | – | Logarithmen gibt es nur von positiven Zahlen, log_b(1) = 0: Aussagen über Hochzahl und Rückfrage. |
| 10 | gleichungen.exponential / wachstum | `id.zahlen.hoch_zurueck` | `id.funktionen.wachstum`, `id.verhaeltnisse.prozent` | Die Zeit t aus a · q^t = Ziel erhält man mit dem Logarithmus; der Faktor q = 1 + p/100 ist Prozent als Faktor. |
| 10 | gleichungen.polynom / ausklammern | `id.algebra.hoeherer_grad` | `rr.nullprodukt`, `rr.ausmultiplizieren` | Fehlt das Zahlglied, klammert man x aus und setzt jeden Faktor 0; nicht durch x teilen, sonst geht eine Lösung verloren. |
| 10 | gleichungen.polynom / nullprodukt | `rr.nullprodukt` | `id.algebra.hoeherer_grad` | Jeden Faktor einzeln gleich 0 setzen ist der Satz vom Nullprodukt. |
| 10 | gleichungen.polynom / substitution | `id.algebra.hoeherer_grad` | `id.zahlen.hoch_zurueck` | Biquadratische Gleichung: z = x² setzen, lösen, dann zurück auf x (Wurzel ziehen, nur z ≥ 0). |
| 10 | gleichungen.polynom / verstehen | `id.algebra.hoeherer_grad` | – | Aussagen über die Lösungszahl bei Grad n; die Regel „Höherer Grad“ gibt den Rahmen. |
| 10 | gleichungen.polynom / vielfachheit | `rr.nullprodukt` | `id.algebra.hoeherer_grad` | Nullstellen aus der Produktform lesen: Faktor (x − a) k-mal heißt k-fache Nullstelle. |
| 10 | raum.schraegbilder / rotation | `id.flaeche_raum.haut` | `id.flaeche_raum.aus_dem_quader` | Rotationskörper (Zylinder, Kegel, Kugel) im Raum sehen wie die übrigen Karten des Themas; Radius und Höhe führen zu Grundfläche mal Höhe. |
| 10 | stochastik.mehrstufig / baum_ergaenzen | `id.daten.stufen` | `rr.gegenrechnung` | Fehlenden Ast aus dem Pfadprodukt durch Teilen finden: Pfade mal, rückwärts rechnen. |
| 10 | stochastik.mehrstufig / gegenereignis | `id.daten.anteil` | `id.daten.stufen` | Mindestens einmal über das Gegenereignis 1 − P(keinmal); wie stochastik.grundbegriffe/gegenereignis und Verweis V-07. |
| 10 | stochastik.mehrstufig / ohne_zuruecklegen | `id.daten.stufen` | – | Ergänzung N-D10 ordnet „Ziehen ohne Zurücklegen“ den Stufen zu: Äste der zweiten Stufe ändern sich. |
| 10 | stochastik.mehrstufig / pfad_add | `id.daten.stufen` | – | Die Pfade eines Ereignisses werden addiert: „Pfade zusammen plus“. |
| 10 | stochastik.mehrstufig / pfad_mult | `id.daten.stufen` | `rr.bruchrechnen` | Entlang eines Pfades wird multipliziert: „Am Pfad entlang mal“. |
| 10 | stochastik.mehrstufig / pi_schaetzen | `id.daten.teil_ganzes` | `id.daten.anteil` | π aus dem Anteil zufälliger Treffer schätzen (Verweis V-08 ordnet Simulation „Vom Teil aufs Ganze“ zu). |
| 10 | stochastik.mehrstufig / simulation | `id.daten.teil_ganzes` | `id.daten.anteil` | Erwartete Trefferzahl n · p und Schwanken der relativen Häufigkeit (Ergänzung N-D11 ordnet „Vom Teil aufs Ganze“ zu). |
| 10 | stochastik.mehrstufig / unabhaengig | `id.daten.stufen` | `id.daten.anteil` | Unabhängig heißt P(A ∩ B) = P(A) · P(B): entlang des Pfades mal. |
| 10 | stochastik.mehrstufig / verstehen | `id.daten.stufen` | `id.daten.anteil` | Aussagen prüfen: entlang des Pfades mal, zwischen Pfaden plus, Ergebnis zwischen 0 und 1. |
| – | funktionen.betrag / betrag | `id.zahlen.zahlengerade` | – | Betrag = Abstand von 0 auf der Zahlengeraden. |
| – | funktionen.betrag / gleichung | `id.zahlen.zahlengerade` | `id.algebra.gleichung_loesen` | /x − d/ = c heißt „Abstand c von d“ auf der Zahlengeraden; gesucht sind alle Zahlen, die das erfüllen. |
| – | funktionen.betrag / graph | `id.funktionen.gleichung_form` | – | Der Knickpunkt S(d / e) und die Öffnungsrichtung werden aus der Gleichung a · /x − d/ + e abgelesen. |
| – | funktionen.betrag / stueckweise | `id.zahlen.zahlengerade` | `rr.minusklammer` | Der Betrag gibt je nach Seite von 0 die Zahl oder ihr Gegenteil; der Fehler ist die nicht ganz negierte Klammer. |
| – | funktionen.betrag / verstehen | `id.zahlen.zahlengerade` | – | Aussagen über Beträge testet man mit negativen Zahlen auf der Zahlengeraden (Betrag als Abstand). |
| – | funktionen.umkehr / exp_log | `id.zahlen.hoch_zurueck` | – | Der Logarithmus ist die Umkehrung von bˣ und fragt „b hoch wie viel?“ (Fehlbild: Wurzel wie geteilt durch 2 gerechnet). |
| – | funktionen.umkehr / linear | `id.funktionen.zuordnung` | `rr.gegenrechnung` | x und y vertauschen und nach y auflösen; rückwärts rechnen. |
| – | funktionen.umkehr / quadratisch | `id.zahlen.hoch_zurueck` | `rr.gegenrechnung` | Umkehrung von Quadrieren ist Wurzelziehen; die Rechenschritte drehen sich um. |
| – | funktionen.umkehr / spiegeln | `id.funktionen.zuordnung` | – | Aus P(a / b) wird P′(b / a): x und y tauschen; wie funktionen.potenz/spiegeln. |
| – | funktionen.umkehr / umkehrbar | `id.funktionen.zuordnung` | – | Wie funktionen.potenz/umkehrbar: umkehrbar heißt, jedes y gehört zu genau einem x. |
| – | funktionen.umkehr / werte | `id.funktionen.zuordnung` | – | Aus f(a) = b folgt f⁻¹(b) = a: die Zuordnung rückwärts lesen. |
| – | sonder.graphentheorie / euler | **keine Regel** | – | Das Regel-Universum hat keine Regel zu Graphen (Knoten, Kanten, Grad, Wege); eine Regel mit anderem Thema würde ins Leere führen. Lücke im Universum. |
| – | sonder.graphentheorie / grundbegriffe | **keine Regel** | – | Das Regel-Universum hat keine Regel zu Graphen (Knoten, Kanten, Grad, Wege); eine Regel mit anderem Thema würde ins Leere führen. Lücke im Universum. |
| – | sonder.graphentheorie / kuerzester | **keine Regel** | – | Das Regel-Universum hat keine Regel zu Graphen (Knoten, Kanten, Grad, Wege); eine Regel mit anderem Thema würde ins Leere führen. Lücke im Universum. |
| – | sonder.graphentheorie / spannbaum | **keine Regel** | – | Das Regel-Universum hat keine Regel zu Graphen (Knoten, Kanten, Grad, Wege); eine Regel mit anderem Thema würde ins Leere führen. Lücke im Universum. |
| – | sonder.graphentheorie / verstehen | **keine Regel** | – | Das Regel-Universum hat keine Regel zu Graphen (Knoten, Kanten, Grad, Wege); eine Regel mit anderem Thema würde ins Leere führen. Lücke im Universum. |
| – | sonder.logik / aussagen | **keine Regel** | – | Das Regel-Universum hat keine Regel zu Aussagenlogik (Aussage, Verneinung, Wahrheitstafel); jede vorhandene Regel passte nicht. Lücke im Universum. |
| – | sonder.logik / folgerung | **keine Regel** | – | Das Regel-Universum hat keine Regel zu Aussagenlogik (Aussage, Verneinung, Wahrheitstafel); jede vorhandene Regel passte nicht. Lücke im Universum. |
| – | sonder.logik / negation | **keine Regel** | – | Das Regel-Universum hat keine Regel zu Aussagenlogik (Aussage, Verneinung, Wahrheitstafel); jede vorhandene Regel passte nicht. Lücke im Universum. |
| – | sonder.logik / tafel | **keine Regel** | – | Das Regel-Universum hat keine Regel zu Aussagenlogik (Aussage, Verneinung, Wahrheitstafel); jede vorhandene Regel passte nicht. Lücke im Universum. |
| – | sonder.logik / verknuepfen | **keine Regel** | – | Das Regel-Universum hat keine Regel zu Aussagenlogik (Aussage, Verneinung, Wahrheitstafel); jede vorhandene Regel passte nicht. Lücke im Universum. |
| – | sonder.optimierung / aufstellen | `id.algebra.gleichung_loesen` | – | Bedingungen als Ungleichungen schreiben (höchstens ≤, mindestens ≥); die Regel behandelt Ungleichungen mit Grenzen. Nur grob passend. |
| – | sonder.optimierung / bereich | `id.algebra.gleichung_loesen` | – | Ein Punkt ist zulässig, wenn er alle Ungleichungen erfüllt: Einsetzen und prüfen, ob die Aussage stimmt (Ungleichungen gehören zu „Gleichung lösen“). |
| – | sonder.optimierung / ecken | `id.algebra.gleichung_loesen` | – | Eckpunkt = Schnitt zweier Randgeraden, ausgerechnet mit einem Gleichungssystem. |
| – | sonder.optimierung / optimum | **keine Regel** | – | Das Optimum an den Ecken finden (Zielfunktion einsetzen und vergleichen) ist eine Arbeitsweise, keine Regel des Universums. |
| – | sonder.optimierung / sach | **keine Regel** | – | Variablen, Bedingungen, Ecken, Vergleich und Antwortsatz sind eine Arbeitsweise (Ansatz, Antwort im Sachzusammenhang), keine Regel des Universums. |
| – | terme.quadratische_extreme / ergaenzen | `rr.ausmultiplizieren` | `rr.potenz` | Zum Binom (x + b : 2)² ergänzen ist die binomische Formel rückwärts; die Aufgaben tendieren zu Potenzen (3 von 5). |
| – | terme.quadratische_extreme / extremwert | `id.funktionen.gleichung_form` | `id.algebra.term` | Aus der Scheitelform (x + d)² + e das Minimum oder Maximum ablesen. |
| – | terme.quadratische_extreme / mit_faktor | `id.funktionen.gleichung_form` | `rr.ausmultiplizieren` | Faktor vor x² ausklammern; sein Vorzeichen entscheidet über Minimum oder Maximum. |
| – | terme.quadratische_extreme / scheitelform | `id.algebra.term` | `id.funktionen.gleichung_form` | Ergänzen und wieder abziehen: ein gleichwertiger Term mit demselben Wert. |
| – | zahlen.schranken / entscheiden | **keine Regel** | – | Entscheiden mit dem ungünstigsten Fall ist eine Arbeitsweise (Abschätzen), keine Regel; die Schranken-Lücke betrifft das ganze Thema. |
| – | zahlen.schranken / grenzen | **keine Regel** | – | Schranken (halbe Rundungseinheit, untere ≤ x < obere) stehen in keiner Regel; „Bündeln“ (Runden) trifft nur den Rand. Lücke im Universum. |
| – | zahlen.schranken / messen | **keine Regel** | – | Messgenauigkeit als ± halbe Einheit steht in keiner Regel. Lücke im Universum. |
| – | zahlen.schranken / produkt | **keine Regel** | – | Rechnen mit Schranken bei Produkten und Quotienten steht in keiner Regel. Lücke im Universum. |
| – | zahlen.schranken / summe | **keine Regel** | – | Rechnen mit Schranken bei Summen und Differenzen steht in keiner Regel. Lücke im Universum. |

## Lücken im Regel-Universum (18 Karten „keine Regel“)

Keine vorhandene Regel passt; ein Verweis würde ins Leere führen. Vorschlag an die Projektleitung, sie als Regelthemen aufzunehmen oder dauerhaft als „ohne Regel“ zu lassen:

- Graphentheorie (`sonder.graphentheorie`, 5 Karten): Knoten, Kanten, Grad, Euler, kürzeste Wege, Spannbaum.
- Aussagenlogik (`sonder.logik`, 5 Karten): Aussage, Verneinung, Und/Oder, Wahrheitstafel, Folgerung.
- Schranken und Messgenauigkeit (`zahlen.schranken`, 5 Karten); `entscheiden` ist zusätzlich eine Arbeitsweise.
- Optimierung: `optimum` und `sach` sind Arbeitsweisen (Zielfunktion an den Ecken vergleichen, Antwortsatz); `bereich`, `aufstellen`, `ecken` habe ich mit `id.algebra.gleichung_loesen` verbunden (Ungleichungen, Gleichungssystem).
- `abbildungen.aehnlichkeit / schwerpunkt`: Schwerpunkt als Mittelwert der Koordinaten steht in keiner Regel.

## Stichprobe der automatischen Zuordnung

Gezogen mit `random.Random(20261201)` aus den Karten der Datei auf `lernen-app` (vor den Festlegungen): 40 aus quelle `thema` (131 Karten, alle in den Klassen 6, 7, 9, 10 oder ohne Klasse; in Klasse 5 und 8 gibt es keine) und 20 aus quelle `aufgaben` der Klassen 5 und 8 (191 Karten). Gelesen: Titel, Merksatz, Fehler der Etappe gegen Merksatz und Fehlbilder der Regel. Maßstab „passt“: ein Kind würde die Regel bei dieser Etappe nachschlagen und fände dort Zutreffendes.

Ergebnis: quelle `thema` 34 passt, 6 fraglich, 0 falsch. quelle `aufgaben` (Klasse 5, 8) 16 passt, 4 fraglich, 0 falsch. Ich trage nichts um.

### quelle thema (40)

| Nr | Karte | Klasse | Hauptregel (automatisch) | Urteil | Anmerkung / Vorschlag |
|---|---|---|---|---|---|
| T1 | funktionen.folgen / geometrisch | – | `id.funktionen.wachstum` | passt |  |
| T2 | funktionen.transformation / kombiniert | – | `id.funktionen.gleichung_form` | passt |  |
| T3 | funktionen.ganzrational / grad | 10 | `id.funktionen.gleichung_form` | passt |  |
| T4 | funktionen.transformation / nach_oben | – | `id.funktionen.gleichung_form` | passt |  |
| T5 | daten.zweidimensional / zusammenhang | – | `id.daten.teil_ganzes` | fraglich | Streudiagramm-Zusammenhang ist Beschreibung von Daten, nicht „Teil aufs Ganze“; besser `id.daten.kennzahl` (eine Zahl/Aussage für viele Daten). |
| T6 | daten.standardabweichung / eigenschaften | – | `id.daten.kennzahl` | passt |  |
| T7 | abbildungen.vektoren / bildpunkt | – | `id.geometrie.deckungsgleich` | passt |  |
| T8 | stochastik.bedingt / verstehen | – | `id.daten.stufen` | fraglich | Bedingung = Gruppe hinter dem Strich, Anteil in der Gruppe; besser `id.daten.anteil` (wie die Nachbarkarten tafel_wkeit/bedingt in stochastik.verknuepft). |
| T9 | trigo.allgemein / flaeche | 9 | `id.geometrie.rechtwinklig` | passt |  |
| T10 | abbildungen.vektoren / addition | – | `id.geometrie.deckungsgleich` | passt |  |
| T11 | finanzen.zinseszins / faktor | – | `id.verhaeltnisse.prozent` | passt |  |
| T12 | daten.normalverteilung / vergleichen | – | `id.daten.kennzahl` | passt |  |
| T13 | funktionen.ganzrational / symmetrie | 10 | `id.funktionen.gleichung_form` | passt |  |
| T14 | stochastik.bedingt / rueckschluss | – | `id.daten.stufen` | passt |  |
| T15 | abbildungen.matrizen / inverse | – | `id.geometrie.deckungsgleich` | fraglich | Inverse Matrix ist Matrixrechnung, nicht Deckungsabbildung; ein Kind fände unter „Deckungsgleich“ nichts. Vorschlag `id.algebra.erlaubte_zahlen` (Determinante ≠ 0) oder keine Regel. |
| T16 | mengen.grundbegriffe / vereinigung | – | `id.daten.anteil` | passt |  |
| T17 | funktionen.scharen / sachaufgabe | – | `id.funktionen.wachstum` | passt |  |
| T18 | mengen.grundbegriffe / verstehen | – | `id.daten.anteil` | passt |  |
| T19 | daten.standardabweichung / deuten | – | `id.daten.kennzahl` | passt |  |
| T20 | gleichungen.potenz / gerade | 9 | `id.algebra.hoeherer_grad` | passt |  |
| T21 | gleichungen.potenz / sachaufgabe | 9 | `id.algebra.hoeherer_grad` | passt |  |
| T22 | abbildungen.vektoren / eigenschaften | – | `id.geometrie.deckungsgleich` | passt |  |
| T23 | zahlen.rationale_exponenten / zusammenfassen | 9 | `id.zahlen.hoch_zurueck` | fraglich | Wörtlicher Fehler der Karte (Hochzahlen malgenommen statt addiert) steht bei `rr.potenz`; Vorschlag `rr.potenz` als Hauptregel, `id.zahlen.hoch_zurueck` weitere. |
| T24 | groessen.verhaeltnisse / proportion | – | `id.verhaeltnisse.wert_fuer_eins` | passt |  |
| T25 | zahlen.rationale_exponenten / nte_wurzel | 9 | `id.zahlen.hoch_zurueck` | passt |  |
| T26 | funktionen.trig / parameter | 10 | `id.funktionen.gleichung_form` | passt |  |
| T27 | gleichungen.lgs3 / parabel | 9 | `id.algebra.gleichung_loesen` | passt |  |
| T28 | funktionen.trig / eigenschaften | 10 | `id.funktionen.gleichung_form` | passt |  |
| T29 | gleichungen.potenz / umformen | 9 | `id.algebra.hoeherer_grad` | fraglich | Karte lehrt „rückwärts rechnen“ (Gegenrechnung); Vorschlag weitere `rr.gegenrechnung`. |
| T30 | funktionen.ganzrational / nullstellen | 10 | `id.funktionen.gleichung_form` | fraglich | Nullstellen aus Produktform / Vielfachheit; Vorschlag `id.algebra.hoeherer_grad` oder `rr.nullprodukt` (wie gleichungen.polynom/vielfachheit). |
| T31 | gleichungen.lgs3 / loesen | 9 | `id.algebra.gleichung_loesen` | passt |  |
| T32 | funktionen.trig / zuordnen | 10 | `id.funktionen.gleichung_form` | passt |  |
| T33 | gleichungen.trig / kosinus | 9 | `id.geometrie.rechtwinklig` | passt |  |
| T34 | finanzen.zinseszins / vergleich | – | `id.verhaeltnisse.prozent` | passt |  |
| T35 | funktionen.reihen / geom | – | `id.funktionen.wachstum` | passt |  |
| T36 | zahlen.rationale_exponenten / umwandeln | 9 | `id.zahlen.hoch_zurueck` | passt |  |
| T37 | gleichungen.lgs3 / sachaufgabe | 9 | `id.algebra.gleichung_loesen` | passt |  |
| T38 | gleichungen.lgs3 / stufenform | 9 | `id.algebra.gleichung_loesen` | passt |  |
| T39 | gleichungen.lgs3 / eliminieren | 9 | `id.algebra.gleichung_loesen` | passt |  |
| T40 | daten.normalverteilung / eigenschaften | – | `id.daten.kennzahl` | passt |  |

### quelle aufgaben, Klasse 5 und 8 (20)

| Nr | Karte | Klasse | Hauptregel (automatisch) | Urteil | Anmerkung / Vorschlag |
|---|---|---|---|---|---|
| A1 | terme.bruchterme / addieren | 8 | `rr.bruchrechnen` | passt |  |
| A2 | messen.flaechen / verstehen | 5 | `id.flaeche_raum.aus_dem_rechteck` | passt |  |
| A3 | zahlen.ganz / ordnen | 5 | `id.zahlen.zahlengerade` | passt |  |
| A4 | messen.prisma_zylinder / sach | 8 | `id.flaeche_raum.aus_dem_quader` | passt |  |
| A5 | funktionen.linear / zwei_punkte | 8 | `rr.verhaeltnis` | fraglich | Steigung als Verhältnis ist vertretbar (7/7), der Regelentwurf N-U04 schlägt `id.funktionen.wachstum` vor; kein Fehler, aber Entscheidung offen. |
| A6 | zahlen.teilbarkeit / teiler | 5 | `id.zahlen.bausteine` | passt |  |
| A7 | zahlen.teilbarkeit / quersumme | 5 | `id.zahlen.bausteine` | passt |  |
| A8 | groessen.einheiten / masse | 5 | `id.verhaeltnisse.groesse` | passt |  |
| A9 | groessen.indirekt / sach | 8 | `rr.verhaeltnis` | passt |  |
| A10 | gleichungen.formeln / zwei_schritte | 8 | `rr.gegenrechnung` | passt |  |
| A11 | messen.kreisberechnung / zusammengesetzt | 8 | `id.flaeche_raum.aus_dem_rechteck` | passt |  |
| A12 | funktionen.linear / proportional | 8 | `rr.verhaeltnis` | fraglich | „Proportional heißt: Wert für eine Einheit bleibt gleich“ ist wörtlich `id.verhaeltnisse.wert_fuer_eins`; Vorschlag dieses als Hauptregel, `rr.verhaeltnis` weitere. |
| A13 | messen.koerper_darstellung / ansichten | 8 | `id.flaeche_raum.haut` | passt |  |
| A14 | zahlen.natuerlich / runden_uebertrag | 5 | `id.zahlen.buendeln` | passt |  |
| A15 | groessen.proportional / aenderung | 5 | `rr.verhaeltnis` | passt |  |
| A16 | gleichungen.formeln / ein_schritt | 8 | `rr.gegenrechnung` | passt |  |
| A17 | groessen.indirekt / unterscheiden | 8 | `id.funktionen.zuordnung` | fraglich | Direkt/indirekt unterscheiden (Quotient/Produkt) ist keine Frage der Zuordnung an sich; Vorschlag `id.verhaeltnisse.wert_fuer_eins` oder `rr.verhaeltnis`. |
| A18 | stochastik.kombinatorik / grenzen | 5 | `id.daten.stufen` | fraglich | Regelentwurf N-D04 ordnet „Reihenfolge egal, Paare zählen“ `id.daten.anteil` zu (günstige durch mögliche); Aufgaben sagen `id.daten.stufen`. Entscheidung offen. |
| A19 | geometrie.winkel / um_punkt | 5 | `id.geometrie.winkel` | passt |  |
| A20 | gleichungen.bruch / graphisch | 8 | `id.algebra.gleichung_loesen` | passt |  |

Zusatzbeobachtung (nicht Teil der Stichprobe, aus dem Vergleich aller 551 automatisch zugeordneten Karten mit dem Entwurf `einzelregeln-neu.json`): 47 Karten tragen eine andere Hauptregel als die Idee, die der Entwurf der neuen Einzelregel gibt, besonders `stochastik.kombinatorik` (Entwurf: `id.daten.anteil`, automatisch: `id.daten.stufen`), `zahlen.natuerlich` und `zahlen.rechengesetze` (Entwurf: `id.zahlen.buendeln`) und `messen.flaechen/kommaschreibweise` (Entwurf: `id.flaeche_raum.auslegen`, automatisch: `rr.stellenwert`). Der Entwurf ist nicht eingespielt; das ist eine Frage der Redaktion, kein Fehler der Zuordnung.

## Offene Fragen

1. `messen.flaechen / kommaschreibweise` (automatisch `rr.stellenwert`) und `groessen.einheiten / kommaschreibweise` (jetzt `id.verhaeltnisse.groesse`, weitere `rr.stellenwert`) sind Zwillingskarten mit verschiedener Hauptregel. Eine einheitliche Linie festlegen?
2. Unsichere Festlegungen (zweite Lesart wäre vertretbar): `funktionen.gebrochen / achsenpunkte` (Zuordnung statt Gleichung lösen), `funktionen.linear / schnittpunkte` (Gleichung lösen statt Waage; die Aufgaben sagen Waage), `gleichungen.linear / klammern` (Ausmultiplizieren statt Waage; die Aufgaben sagen Waage 5 von 8), `terme.bruchterme / termwert` (Erlaubte Zahlen statt Bruchrechnen; die Aufgaben sagen Bruchrechnen), `terme.quadratische_extreme / ergaenzen` (Ausmultiplizieren statt Potenz), `bruch.brueche / bruchteil_von, anteil_bestimmen, ganzes_bestimmen` (Schreibweisen; Alternative Wert für eins), `messen.kreisberechnung / umfang`.
3. `id.algebra.term` hat Klassen [7], die Karte `zahlen.rechengesetze / termaufbau` ist Klasse 5: Die Wörter-Tafel nennt „Term und Variable“ ab Klasse 5, die Kennung führt 7. Prüfen, ob die Klassenangabe der Kennung angepasst wird oder die Karte eine Regel mit passender Klasse bekommt.
4. Sechs fraglich markierte Karten der Stichprobe und vier der Aufgaben-Stichprobe (Tabellen oben) brauchen eine Entscheidung, ob umgetragen wird; das geht nur über eine Änderung der Aufgaben-Regeln, nicht über die Festlegungsdatei (sie überschreibt bewusst nichts).
5. Mehrere Festlegungen stützen sich auf den nicht eingespielten Entwurf der Einzelregeln; ändert sich dort die Idee-Zuordnung, sollten diese Karten neu angesehen werden.

## Nicht erledigt / Hinweis Tests

- `python3 -I tools/tests/regelbezug_sql_test.py` bricht schon auf `lernen-app` (ohne meine Änderung) in `teil1` ab: erwartet die Meldung für Runde „14,15“, das Werkzeug meldet „14,15,50“ (Runde `rollend-formeln`). Nicht angefasst; seine Prüfung von `regelbezug_lernkarten.py --pruefen` (vorher im selben Test) ist grün.
