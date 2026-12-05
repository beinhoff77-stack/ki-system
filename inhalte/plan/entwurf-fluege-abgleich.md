# Entwurfs-Flüge: Tiefenabgleich gegen freigegebene Flüge (Stand 5.12.2026)

Reine Lese- und Vergleichsarbeit, keine Aufgaben und kein App-Code geändert. Rohdaten: `entwurf-fluege-abgleich.json` (Urteile) und `entwurf-fluege-abgleich-roh.json` (Zählung); Skripte `tools/entwurf_abgleich.py` und `tools/entwurf_abgleich_urteile.py`.

## Zusammenfassung in 10 Zeilen

1. GEZÄHLT: 57 Entwurfs-Etappen in 10 Flügen gegen 87 freigegebene Themen mit Aufgaben (alle Themen-Dateien ausser den zehn). 25 Etappen haben wörtlich gleiche Aufgaben in freigegebenen Flügen, 30 haben gleiche Aufgabenmuster (Zahlen maskiert).
2. URTEIL (nach Lesen der Kandidaten): 24 identisch vorhanden, 18 inhaltlich abgedeckt, 14 teilweise, 1 fehlt. Also 42 von 57 (74 %) sind schon da.
3. WIRKLICH FEHLT nur eine Etappe vollständig: `groessen.verhaeltnisse/aufteilen` (Gesamtmenge im Verhältnis aufteilen). Kein Treffer im ganzen Bestand.
4. TEILWEISE (Rest fehlt): reinquadratisch/gerundet, reinquadratisch/klammer, verhaeltnisse/einheitsrate, transformation/strecken, folgen/explizit, folgen/erkennen, vektoren/eigenschaften, zinseszins/jahr, zinseszins/rueck, umkehr/werte, umkehr/exp_log, scharen/parallelenschar, scharen/sachaufgabe, bedingt/verstehen.
5. DIE 19 „FEHLENDEN“ AUS DEM SCHLÜSSELVERGLEICH: nur 1 fehlt, 8 teilweise, 10 sind inhaltlich da (siehe Abschnitt 1). Der Schlüsselvergleich war nach beiden Seiten falsch: von 38 Schlüssel-Treffern sind 11 Zufall (gleicher Name, anderer Inhalt), und 10 Etappen ohne Treffer sind unter anderem Namen vorhanden.
6. URSACHE: Die freigegebenen Gast-Flüge enthalten viele Etappen der Entwürfe fast oder ganz unverändert (z. B. stochastik.verknuepft = alle Mengen-Etappen; funktionen.reihen = Folgen; funktionen.potenz = Umkehr). Wer die Entwürfe freigibt, doppelt diese Karten.
7. ACHTUNG DB-STAND: 4 Urteile „abgedeckt“ (verhaeltnisse/proportion, vektoren/vektor_bestimmen, addition, punkt_berechnen) stützen sich auf Gast-Etappen, die erst am 2.12.2026 in die Dateien kamen (abbildungen.kongruenz: vektor_koordinaten, verketten, mittelpunkt; groessen.proportional: verhaeltnis). Der DB-Stand vom 22.11. kennt sie nicht; ob sie freigegeben sind, ist NICHT GEPRÜFT.
8. KLASSEN: In `themenliste.json` haben alle zehn `klasse: {}` (in keinem Plan); nur die Dateien tragen Klassen (RS 7/8/9/9/10, IB 1/2/4/4/4, Zusatz 10). Vier Themen widersprechen sich zwischen Datei und Lernbereich-Feld (IB-Jahr). IB-Umrechnung im Projekt: MYP-Jahr n ≈ Klasse n + 5.
9. LEHRPLAN: RS belegt für Vektoren (Kl. 7), reinquadratisch (Kl. 9), Umkehr (Kl. 10), Transformation (Kl. 9/10), Parallelenscharen (Kl. 8). KEIN Beleg in RS und Gym für Folgen, Zinseszins, bedingte Wahrscheinlichkeit, Verhältnisse aufteilen. Die Annahmen Scharen RS 8 (Geradenbüschel, Lösungen vom Parameter) und Zinseszins IB bleiben unbelegt; Umkehr RS 10 ist belegt, IB nur als Extended/Enrichment ohne Jahr.
10. GYM KL. 5 UND 8: Nur wenn Etappen in groessen.proportional (Gym 5) bzw. funktionen.linear (Gym 8) ergänzt werden, trifft es Gymnasiasten dieser Klassen. Empfehlung steht je Thema in Abschnitt 5.

Legende: GESICHERT = im Repo gelesen oder gezählt; ANNAHME = Einschätzung oder Lehrwerk-Zuordnung; NICHT GEPRÜFT = ausdrücklich offen. Jedes Urteil in Abschnitt 2 ist eine Einschätzung nach dem Lesen der Kandidaten; die Zahlen daneben sind gezählt.

## 1. Schlüsselvergleich: Wie gut war er?

- GEZÄHLT: 38 von 57 Etappen haben einen gleichnamigen Etappen-Schlüssel (`lernziel`) in einem freigegebenen Thema; 19 haben keinen. Reproduziert mit `tools/entwurf_abgleich.py` (gleiche Zahlen wie in der Aufgabenstellung).
- URTEIL: Von den 38 Treffern sind 27 echt (gleiche Karte), 11 Zufall: gleichungen.reinquadratisch/schaetzen, groessen.verhaeltnisse/kuerzen, funktionen.transformation/strecken, funktionen.folgen/erkennen, abbildungen.vektoren/bildpunkt, abbildungen.vektoren/addition, funktionen.umkehr/werte, funktionen.scharen/sachaufgabe, stochastik.bedingt/tafel, stochastik.bedingt/formel, stochastik.bedingt/verstehen.
- Die Namen `verstehen`, `sachaufgabe`, `umformen`, `formel`, `tafel` treffen viele Themen, ohne gleich zu sein (z. B. `verstehen` trifft 25 Themen).
- Von den 19 Etappen ohne Schlüssel-Treffer sind 10 inhaltlich abgedeckt (Namen weichen ab): gleichungen.reinquadratisch/grundform (inhaltlich abgedeckt), groessen.verhaeltnisse/proportion (inhaltlich abgedeckt), funktionen.transformation/nach_oben (inhaltlich abgedeckt), funktionen.transformation/nach_rechts (inhaltlich abgedeckt), funktionen.transformation/kombiniert (inhaltlich abgedeckt), abbildungen.vektoren/vektor_bestimmen (inhaltlich abgedeckt), abbildungen.vektoren/punkt_berechnen (inhaltlich abgedeckt), finanzen.zinseszins/vergleich (inhaltlich abgedeckt), stochastik.bedingt/baum (inhaltlich abgedeckt), mengen.grundbegriffe/vereinigung (inhaltlich abgedeckt).

Die 19 aus der Aufgabenstellung, neu eingestuft:

| Etappe | Urteil | wo (Kurz) |
|---|---|---|
| `stochastik.bedingt/baum` | inhaltlich abgedeckt | stochastik.mehrstufig/ohne_zuruecklegen (Gym 10, RS 10, IB 4); /pfad_mult |
| `funktionen.folgen/explizit` | teilweise | funktionen.reihen/arithmetisch (aₙ = a₁ + (n − 1)·d; IB 5); zahlen.rechengesetze/zahlenfolge (Kl. 5) |
| `funktionen.transformation/kombiniert` | inhaltlich abgedeckt | funktionen.quadratisch/scheitel (12 Muster-Treffer), /parameter, /bestimmen |
| `funktionen.transformation/nach_oben` | inhaltlich abgedeckt | funktionen.quadratisch/parameter (42 Aufg.) und /scheitel (Gym 9, RS 9, IB 4) |
| `funktionen.transformation/nach_rechts` | inhaltlich abgedeckt | funktionen.quadratisch/parameter und /scheitel |
| `mengen.grundbegriffe/vereinigung` | inhaltlich abgedeckt | stochastik.verknuepft/verknuepfen (∩ und, ∪ oder), /mengen_verstehen (A ∪ B), /additionssatz |
| `funktionen.scharen/parallelenschar` | teilweise | funktionen.linear/wirkung (parallel zu y = 5x + 2), /lage, /aufstellen (Gerade durch P parallel zu …) |
| `gleichungen.reinquadratisch/gerundet` | teilweise | gleichungen.potenz/naeherung (x³ = 83, x⁴ = 194 mit Taschenrechner gerundet; Gym 9, RS 10); zahlen.reell/heron |
| `gleichungen.reinquadratisch/grundform` | inhaltlich abgedeckt | gleichungen.quadratisch/reinquadratisch (40 Aufg., Gym 9, RS 9, IB 4); gleichungen.potenz/gerade |
| `gleichungen.reinquadratisch/klammer` | teilweise | gleichungen.quadratisch/reinquadratisch (4 Aufgaben (x±p)² = q, nur Stufe 3); gleichungen.potenz/umformen (1); |
| `funktionen.umkehr/exp_log` | teilweise | funktionen.exponential_log/logfunktion (Log als Umkehr von bˣ, 12 Aufg.); gleichungen.exponential/logarithmus |
| `abbildungen.vektoren/punkt_berechnen` | inhaltlich abgedeckt | abbildungen.kongruenz/vektor_koordinaten (4. Ecke Parallelogramm) und /mittelpunkt; abbildungen.determinanten2 |
| `abbildungen.vektoren/vektor_bestimmen` | inhaltlich abgedeckt | abbildungen.kongruenz/vektor_koordinaten (Gym 7, RS 6, IB 3) |
| `groessen.verhaeltnisse/aufteilen` | fehlt | – (nur Randberührung: gleichungen.bruch/verhaeltnis 9 Aufg., bruch.brueche/gleichwertig 7, groessen.proportion |
| `groessen.verhaeltnisse/einheitsrate` | teilweise | groessen.proportional/einheit (38 Aufg.) und /dreisatz; bruch.rechnen/dezimal_geteilt |
| `groessen.verhaeltnisse/proportion` | inhaltlich abgedeckt | groessen.proportional/verhaeltnis (Verhältnisgleichungen), /dreisatz, /sach (Gym 5, RS 6, IB 2) |
| `finanzen.zinseszins/jahr` | teilweise | bruch.prozent_grundwert/formel (Aufg. „Zinsen genau im 6. Jahr“); finanzen.zinsen/begriffe |
| `finanzen.zinseszins/rueck` | teilweise | finanzen.zinsen/kapital und /zinssatz (1 Jahr); gleichungen.potenz/sachaufgabe (Zinssatz aus 2 Jahren, 11 Aufg |
| `finanzen.zinseszins/vergleich` | inhaltlich abgedeckt | gleichungen.exponential/wachstum (14 Aufg.: Verdopplung, Konto A gegen B); funktionen.exponential_log/faktor |

## 2. Ergebnis je Thema und Etappe

Spalten: Urteil | wo (Thema/Etappe, Klassen des Gast-Flugs) | Beleg (Beispielaufgaben sinngemäß, gelesen) | was fehlt | Wortgleiche Aufgaben (gezählt, Treffer inkl. Mehrfachzählung durch gleiche Frage in mehreren Phasen) | Hinweis.

### gleichungen.reinquadratisch (thema_id 12) – 4 inhaltlich abgedeckt, 2 teilweise

| Etappe | Aufg. | Urteil | wo | Beleg | fehlt | wortgleich | Hinweis |
|---|---|---|---|---|---|---|---|
| `schaetzen` Wurzeln einschätzen | 39 | **inhaltlich abgedeckt** | zahlen.wurzeln_basis/abschaetzen (Gym 9, RS 9, IB 1); zahlen.reell/eingrenzen | „Zwischen welchen aufeinanderfolgenden Zahlen liegt √73?“ (Regel: Quadratzahlen links und rechts suchen); Fallzeit-Wurzel „zwischen welchen ganzen Sekunden“. | Ordnen von Wurzeln mit Dezimalzahlen (√50, 7,2, 7) nicht belegt | 0 |  |
| `grundform` x² = a lösen | 41 | **inhaltlich abgedeckt** | gleichungen.quadratisch/reinquadratisch (40 Aufg., Gym 9, RS 9, IB 4); gleichungen.potenz/gerade | „Löse x² − 169 = 0“, „Welche Lösungsmenge hat 2x² + 98 = 0?“, Fehlerbild „x = ±√5 bei 5x² = 5“. 48 Aufgaben des Entwurfs haben dort dasselbe Muster (Zahlen maskiert), 2 sind wörtlich gleich. | nichts Wesentliches | gleichungen.quadratisch/reinquadratisch: 2, gleichungen.potenz/gerade: 1 | Schlüsselvergleich übersieht diese Etappe (anderer Schlüssel „reinquadratisch“) |
| `umformen` Erst nach x² auflösen | 42 | **inhaltlich abgedeckt** | gleichungen.quadratisch/reinquadratisch (58 Muster-Treffer); gleichungen.potenz/umformen | „Löse 5x² − 320 = 0“, „0,5x² = 8“, „3x² = 12“, „3x⁴ + 9 = 57“. | nichts Wesentliches | 0 |  |
| `gerundet` Lösungen runden | 39 | **teilweise** | gleichungen.potenz/naeherung (x³ = 83, x⁴ = 194 mit Taschenrechner gerundet; Gym 9, RS 10); zahlen.reell/heron | „Löse x³ = 83. Runde auf zwei Nachkommastellen.“ | x² = a mit gerundeter Lösung (±) und exakte Schreibweise ±√a als Ziel; keine einzige Aufgabe „x² = a, runden“ in freigegebenen Themen gefunden (Regex-Suche) | 0 |  |
| `klammer` Quadrat einer Klammer: (x − p)² = q | 40 | **teilweise** | gleichungen.quadratisch/reinquadratisch (4 Aufgaben (x±p)² = q, nur Stufe 3); gleichungen.potenz/umformen (1); gleichungen.quadratisch/ergaenzung | „Löse (x + 2)² = 25“; Fehlerbild „x + 9 = 2, also x = −7“. | eigene Karte mit Stufe 1 und 2 für (x − p)² = q und Mischformen 4(x − 7)² − 17 = 19 | 0 |  |
| `sachaufgabe` Sachaufgaben mit x² = a | 38 | **inhaltlich abgedeckt** | zahlen.wurzeln_basis/wurzel_sache; gleichungen.potenz/sachaufgabe; gleichungen.wurzel/sachaufgabe (Fallzeit); gleichungen.quadratisch/sachaufgabe | „Quadratischer Platz 625 m²: Umfang?“, „Würfelkante aus 1 331 dm³“, „Stein fällt 2 s: Höhe?“ | Fallweg s = 5·t² genau in dieser Form nur als t = √(h:5) in gleichungen.wurzel | 0 |  |

### groessen.verhaeltnisse (thema_id 27) – 3 identisch vorhanden, 1 fehlt, 1 inhaltlich abgedeckt, 1 teilweise

| Etappe | Aufg. | Urteil | wo | Beleg | fehlt | wortgleich | Hinweis |
|---|---|---|---|---|---|---|---|
| `kuerzen` Verhältnisse kürzen | 38 | **identisch vorhanden** | bruch.brueche/verhaeltnis_kuerzen (Gym 6, RS 6, IB 1) | Entwurf und Gast zeigen dieselbe Karte (Regel gleich) und dieselben Aufgaben: „Zoo: 27 Erwachsene, 63 Kinder, Verhältnis gekürzt“, „Kürze 105 : 180“. | nichts | bruch.brueche/verhaeltnis_kuerzen: 35 | Schlüssel „kuerzen“ trifft bruch.brueche/kuerzen (Brüche kürzen) – falscher Treffer; der echte liegt unter „verhaeltnis_kuerzen“ |
| `gleichwertig` Gleichwertige Verhältnisse | 39 | **identisch vorhanden** | bruch.brueche/gleichwertig | „Ergänze: 5 : 8 = 45 : □“, Mischung A/B Sirup, Fehlerbild „zu beiden Zahlen 8 addiert“. | nichts | bruch.brueche/gleichwertig: 31 |  |
| `aufteilen` Im Verhältnis aufteilen | 39 | **fehlt** | – (nur Randberührung: gleichungen.bruch/verhaeltnis 9 Aufg., bruch.brueche/gleichwertig 7, groessen.proportional/verhaeltnis 2) | Entwurf: „Teile 110 im Verhältnis 7 : 4 auf“, „500 € Gewinn im Verhältnis 7 : 3“. Freigegeben nur: „Saft und Wasser im Verhältnis 1 : 3, wie viel Wasser für 100 ml Saft“ (ein Teil bekannt, keine Gesamtmenge aufteilen). | das ganze Ziel: Gesamtmenge im Verhältnis aufteilen (Teile zusammenzählen) | 0 | Suche nach „im Verhältnis … aufteilen“ im ganzen Bestand ohne Treffer dieser Art |
| `proportion` Proportionen lösen | 36 | **inhaltlich abgedeckt** | groessen.proportional/verhaeltnis (Verhältnisgleichungen), /dreisatz, /sach (Gym 5, RS 6, IB 2) | „Löse die Verhältnisgleichung 12 : 4 = x : 7“; „Für 6 Portionen 900 g Kartoffeln, wie viel für 10?“ (so auch im Entwurf) | Wechselkurs-Aufgaben und Zahlenpaar-Proportion „2 : 5 = 4 : x“ nur teilweise | 0 | Etappe in der Datei seit 2.12.2026 (nicht im DB-Stand 22.11.); Freigabestatus in der DB nicht geprüft (Etappe „verhaeltnis“); dreisatz/sach waren schon am 22.11. freigegeben |
| `einheitsrate` Einheitsraten und Stückpreise | 38 | **teilweise** | groessen.proportional/einheit (38 Aufg.) und /dreisatz; bruch.rechnen/dezimal_geteilt | „12 Brezen kosten 8,40 €, was kostet 1?“, „Packung A 250 g für 2,00 € / B 400 g für 3,00 €: Cent pro 100 g“. | Raten mit Zeiteinheit (km pro Stunde) und Angebotsvergleich mit drei Angeboten als eigenes Ziel; „pro 100 g“ nur 2–3 Aufgaben | 0 |  |
| `aenderung` Änderungsraten berechnen | 40 | **identisch vorhanden** | groessen.proportional/aenderung (Gym 5, RS 6, IB 2) | Identische Karte; „Kerze 24 cm, nach 3 h noch 18 cm: Änderungsrate in cm pro Stunde“. | nichts | groessen.proportional/aenderung: 31 |  |

### funktionen.transformation (thema_id 40) – 3 inhaltlich abgedeckt, 1 teilweise, 2 identisch vorhanden

| Etappe | Aufg. | Urteil | wo | Beleg | fehlt | wortgleich | Hinweis |
|---|---|---|---|---|---|---|---|
| `nach_oben` Nach oben oder unten verschieben | 37 | **inhaltlich abgedeckt** | funktionen.quadratisch/parameter (42 Aufg.) und /scheitel (Gym 9, RS 9, IB 4) | „Die Normalparabel wird um 2 nach rechts und um 4 nach oben verschoben. Welche Gleichung?“, „Scheitel von y = x² − 8“. | getrennte Einzelkarte nur für e; im Gast in einer Karte zusammengefasst | 0 |  |
| `nach_rechts` Nach links oder rechts verschieben | 38 | **inhaltlich abgedeckt** | funktionen.quadratisch/parameter und /scheitel | „Normalparabel um 4 nach links und 2 nach unten verschoben, Gleichung?“, „Scheitel von −3(x + 3)² − 1“ (Vorzeichenfalle). | getrennte Einzelkarte nur für d | 0 |  |
| `strecken` Strecken, stauchen, nach unten öffnen | 38 | **teilweise** | funktionen.quadratisch/parameter (enger/weiter/nach unten); /bestimmen (a aus Punkt) | „Wie sieht y = −(x − 2)² + 1 im Vergleich zur Normalparabel aus?“, „Welcher Graph ist am schmalsten?“ | a aus Punkt bei y = a·x² (nur über Scheitelform in bestimmen), Streckfaktor 0,25x² berechnen | 0 |  |
| `spiegeln` An den Achsen spiegeln | 36 | **identisch vorhanden** | funktionen.quadratisch/spiegeln (34 von 36 Aufg. wörtlich gleich) | „Spiegle P(5 \| −6) an der y-Achse“, „Parabel an der y-Achse gespiegelt: Scheitel der Bildparabel“. | nichts | funktionen.quadratisch/spiegeln: 34 |  |
| `kombiniert` Mehrere Schritte: y = a(x − d)² + e | 37 | **inhaltlich abgedeckt** | funktionen.quadratisch/scheitel (12 Muster-Treffer), /parameter, /bestimmen | „Gib den Scheitel von y = 3(x + 3)² − 1 an“, „Parabel mit Scheitel S(−5 \| −5) durch P(−2 \| 4): a“. | Mehrschritt-Abbildungsfolge in Worten (spiegeln, stauchen, verschieben) nur teilweise | 0 |  |
| `punkte` Punkte mit abbilden | 36 | **identisch vorhanden** | funktionen.exponential_log/punkte (33 von 36 wörtlich gleich; Gym 10, RS 10, IB 5) | „P(−1 \| −4) liegt auf f. Wohin kommt P auf g(x) = 2·f(x − 1) + 5?“ | nichts | funktionen.exponential_log/punkte: 33 |  |

### funktionen.folgen (thema_id 41) – 2 teilweise, 3 identisch vorhanden

| Etappe | Aufg. | Urteil | wo | Beleg | fehlt | wortgleich | Hinweis |
|---|---|---|---|---|---|---|---|
| `explizit` Folgenglieder berechnen | 37 | **teilweise** | funktionen.reihen/arithmetisch (aₙ = a₁ + (n − 1)·d; IB 5); zahlen.rechengesetze/zahlenfolge (Kl. 5) | „Arithmetische Folge −2; 0; 2; … Berechne a₁₁“; „Ist 52 ein Glied der Folge 4, 10, 16, 22, …?“ | allgemeine explizite Formeln (aₙ = 5n + 9, aₙ = 3n² + 2), Folgenglied aus Formel berechnen, „ab welchem n größer als 100?“ | 0 |  |
| `rekursiv` Rekursiv weiterrechnen | 36 | **identisch vorhanden** | funktionen.reihen/rekursiv (36 von 36 wörtlich gleich; IB 5) | „a₁ = 4, aₙ₊₁ = aₙ − 4. Berechne a₄“; Fibonacci-artige Folge. | nichts | funktionen.reihen/rekursiv: 36 |  |
| `arithmetisch` Arithmetische Folgen | 36 | **identisch vorhanden** | funktionen.reihen/arithmetisch (34 von 36 wörtlich gleich) | „Arithmetische Folge mit a₁ = 15 und a₃ = 23. Berechne d.“ | nichts | funktionen.reihen/arithmetisch: 34 |  |
| `geometrisch` Geometrische Folgen | 35 | **identisch vorhanden** | funktionen.reihen/geometrisch (34 von 35 wörtlich gleich) | „Geometrische Folge 5; 10; 20; 40; … Berechne a₇.“, Wertverlust 25 % pro Jahr. | nichts | funktionen.reihen/geometrisch: 34 |  |
| `erkennen` Folgen erkennen und prüfen | 38 | **teilweise** | funktionen.reihen/arithmetisch und /geometrisch; zahlen.rechengesetze/zahlenfolge (Muster fortsetzen, Regel nennen) | „Setze die Folge fort: 4, 9, 14, 19, …“, „Welche Regel gehört zu 5, 10, 20, 40, 80?“ | Entscheidung „arithmetisch oder geometrisch?“ über Differenz/Quotient als Ziel; Suche nach „arithmetisch oder“ / „Art von Folge“ ohne Treffer | 0 |  |

### abbildungen.vektoren (thema_id 48) – 4 inhaltlich abgedeckt, 1 identisch vorhanden, 1 teilweise

| Etappe | Aufg. | Urteil | wo | Beleg | fehlt | wortgleich | Hinweis |
|---|---|---|---|---|---|---|---|
| `vektor_bestimmen` Einen Vektor aus zwei Punkten | 37 | **inhaltlich abgedeckt** | abbildungen.kongruenz/vektor_koordinaten (Gym 7, RS 6, IB 3) | Regel „Vektor von A nach B: Ende minus Anfang“; „A(2\|1), B(7\|4): wie viele Einheiten nach rechts?“ | Vektor in Abhängigkeit von x (Stufe 3 des Entwurfs) | 0 | Etappe in der Datei seit 2.12.2026 (nicht im DB-Stand 22.11.); Freigabestatus in der DB nicht geprüft |
| `bildpunkt` Punkte verschieben | 42 | **inhaltlich abgedeckt** | abbildungen.kongruenz/verschiebung (26 Aufg., schon 22.11. freigegeben) und /vektor_koordinaten | „Verschiebe P(−7 \| 3) mit v = (1 \| −4)“, „A(3 \| −1) mit (−5 \| 4) verschoben: A′“. | nichts Wesentliches | 0 |  |
| `gegenvektor` Gegenvektor und Rückweg | 40 | **identisch vorhanden** | abbildungen.kongruenz/gegenvektor (30 von 40 wörtlich gleich) | „Gib den Gegenvektor zu v = (−6 \| −9) an“, „Urpunkt aus Bildpunkt und v“. | nichts | abbildungen.kongruenz/gegenvektor: 30 |  |
| `addition` Vektoren addieren | 39 | **inhaltlich abgedeckt** | abbildungen.kongruenz/verketten (Verschiebungen hintereinander) | „Berechne v + w für v = (3 \| −5), w = (−1 \| 2)“; Fehlerbild „(4 + 5 \| −2 + (−1))“. | Schreibweise AB + BC = AC mit Punkten | 0 | Etappe in der Datei seit 2.12.2026 (nicht im DB-Stand 22.11.); Freigabestatus in der DB nicht geprüft |
| `punkt_berechnen` Punkte mit Vektoren berechnen | 39 | **inhaltlich abgedeckt** | abbildungen.kongruenz/vektor_koordinaten (4. Ecke Parallelogramm) und /mittelpunkt; abbildungen.determinanten2/parallelogramm | „ABCD Parallelogramm mit A(1\|1), B(6\|2), C(7\|5): D“, „Mittelpunkt von [AB]“. | nichts Wesentliches | 0 | Etappe in der Datei seit 2.12.2026 (nicht im DB-Stand 22.11.); Freigabestatus in der DB nicht geprüft |
| `eigenschaften` Was bleibt bei der Verschiebung? | 38 | **teilweise** | abbildungen.kongruenz/eigenschaften (allgemein für Kongruenzabbildungen) | „Kongruenzabbildungen erhalten Längen und Winkel“. | Verschiebung speziell mit Vektorrechnung (A′B′ parallel und gleich lang zu AB zeigen) | 0 |  |

### finanzen.zinseszins (thema_id 72) – 2 teilweise, 2 inhaltlich abgedeckt, 1 identisch vorhanden

| Etappe | Aufg. | Urteil | wo | Beleg | fehlt | wortgleich | Hinweis |
|---|---|---|---|---|---|---|---|
| `jahr` Zinsen Jahr für Jahr | 38 | **teilweise** | bruch.prozent_grundwert/formel (Aufg. „Zinsen genau im 6. Jahr“); finanzen.zinsen/begriffe | „10 000 € zu 5 % Zinseszins: Zinsen im 6. Jahr“; „1 200 €: 24 € im 1. Jahr, 24,48 € im 2. Jahr“. | Jahr-für-Jahr-Tabelle als Einstieg („Zinsen werden mitverzinst“) und Vergleich mit einfachen Zinsen | 0 |  |
| `faktor` Der Wachstumsfaktor q | 38 | **inhaltlich abgedeckt** | bruch.prozent_grundwert/faktor; funktionen.exponential_log/faktor (Gym 10, RS 10, IB 5) | „Wertverlust 8 % pro Jahr: Wachstumsfaktor b?“, „Angebot A 4 % pro Jahr, B 2 % pro Halbjahr“. | Faktor über mehrere Jahre mit wechselnden Zinssätzen (Stufe 3 des Entwurfs) | 0 |  |
| `formel` Kapital nach n Jahren | 40 | **identisch vorhanden** | bruch.prozent_grundwert/formel (30 von 40 wörtlich gleich; Gym 7, RS 7, IB 3) | „2 500 € werden 5 Jahre mit 8 % Zinseszins angelegt: Endkapital (auf Cent)“. | nichts | bruch.prozent_grundwert/formel: 30 |  |
| `rueck` Rückwärts rechnen | 38 | **teilweise** | finanzen.zinsen/kapital und /zinssatz (1 Jahr); gleichungen.potenz/sachaufgabe (Zinssatz aus 2 Jahren, 11 Aufg.); bruch.prozent_grundwert/zurueck | „Nach einem Jahr mit 4 % sind 1 040 € da: wie viel eingezahlt?“, „1 000 € → 1 060,90 € in 2 Jahren: Zinssatz?“ | Anfangskapital über mehrere Jahre (K₀ = Kₙ : qⁿ) | 0 |  |
| `vergleich` Angebote vergleichen | 35 | **inhaltlich abgedeckt** | gleichungen.exponential/wachstum (14 Aufg.: Verdopplung, Konto A gegen B); funktionen.exponential_log/faktor | „Konto A 5 000 € bei 2 %, Konto B 4 000 € bei 4 %: nach wie vielen Jahren ist B vorn?“, „Guthaben bei 5 % erstmals verdoppelt“. | nichts Wesentliches (Logarithmus dort erlaubt, im Entwurf nur Probieren) | 0 |  |

### funktionen.umkehr (thema_id 77) – 4 identisch vorhanden, 2 teilweise

| Etappe | Aufg. | Urteil | wo | Beleg | fehlt | wortgleich | Hinweis |
|---|---|---|---|---|---|---|---|
| `umkehrbar` Ist eine Funktion umkehrbar? | 36 | **identisch vorhanden** | funktionen.potenz/umkehrbar (Gym 9, RS 10, IB 4) | Gleiche Karte; „Ist f(x) = −x³ umkehrbar?“, Tabellenfrage. | nichts | funktionen.potenz/umkehrbar: 131 |  |
| `werte` Werte der Umkehrfunktion | 40 | **teilweise** | funktionen.potenz/linear und /quadratisch (f⁻¹(25), f⁻¹(x) bestimmen) | „f(x) = x², x ≥ 0: Berechne f⁻¹(25)“. | Werte der Umkehrfunktion aus Tabelle ablesen; „f(x) = f⁻¹(x)“ nur im Entwurf | 0 |  |
| `linear` Umkehrfunktion einer Geraden | 40 | **identisch vorhanden** | funktionen.potenz/linear (35 von 40 wörtlich gleich) | „Bestimme die Umkehrfunktion von f(x) = 0,5x − 1“. | nichts | funktionen.potenz/linear: 35 |  |
| `quadratisch` Umkehrfunktion einer Parabel | 35 | **identisch vorhanden** | funktionen.potenz/quadratisch (32 von 35 wörtlich gleich) | „f(x) = (x + 2)² − 2, x ≥ −2: f⁻¹(79)“. | nichts | funktionen.potenz/quadratisch: 32 |  |
| `exp_log` Exponential- und Logarithmusfunktion | 38 | **teilweise** | funktionen.exponential_log/logfunktion (Log als Umkehr von bˣ, 12 Aufg.); gleichungen.exponential/logarithmus | „Welche Funktion ist die Umkehrfunktion von f(x) = 2^x + 1?“ (nur 1 Aufgabe); „Berechne log₂(16)“. | Umkehrfunktion von k·aˣ + c bestimmen und f⁻¹(68) berechnen als eigenes Ziel (RS 10 LB4 verlangt die Gleichung der Umkehrfunktion) | 0 |  |
| `spiegeln` Graph der Umkehrfunktion | 38 | **identisch vorhanden** | funktionen.potenz/spiegeln (30 von 38 wörtlich gleich) | „P(7 \| 1) an y = x gespiegelt: Bildpunkt“. | nichts | funktionen.potenz/spiegeln: 30 |  |

### funktionen.scharen (thema_id 78) – 4 identisch vorhanden, 2 teilweise

| Etappe | Aufg. | Urteil | wo | Beleg | fehlt | wortgleich | Hinweis |
|---|---|---|---|---|---|---|---|
| `einsetzen` Einen Parameterwert einsetzen | 39 | **identisch vorhanden** | funktionen.linear/einsetzen (35 von 39 wörtlich gleich; Gym 8, RS 8, IB 3) | „Schar y = k·x + 5, Gleichung für k = 4“. | nichts | funktionen.linear/einsetzen: 35 |  |
| `parallelenschar` Parallele Geraden: y = m · x + t | 37 | **teilweise** | funktionen.linear/wirkung (parallel zu y = 5x + 2), /lage, /aufstellen (Gerade durch P parallel zu …) | „Für welches k ist die Gerade parallel zu y = 5x + 2?“, „Gib die Steigung einer zu y = 4x + 6 parallelen Geraden an“. | Das Schar-Ziel selbst: „Schar y = m·x + t mit festem m, t aus Punkt bestimmen“ (Entwurf: „y = −5x + t durch P(−1 \| −1)“); RS M8 LB6 nennt „Parallelenscharen“ wörtlich | 0 | Der Lehrplan-Abgleich vom 1.12. wertet RS M8 6.5 als „abgedeckt“ nur über diese Entwurfs-Etappe (78.parallelenschar) |
| `bueschel` Geraden durch einen Punkt | 36 | **identisch vorhanden** | funktionen.linear/bueschel (34 von 36 wörtlich gleich) | „Alle Geraden y = m·(x − 2) + 5 gehen durch Z: Gib Z an.“ | nichts | funktionen.linear/bueschel: 34 |  |
| `wirkung` Was bewirkt der Parameter? | 36 | **identisch vorhanden** | funktionen.linear/wirkung (35 von 36 wörtlich gleich) | „Für welches k ist die Gerade y = (k − 3)x + 1 parallel zur x-Achse?“ | nichts | funktionen.linear/wirkung: 35 |  |
| `loesung_parameter` Lösungen, die vom Parameter abhängen | 37 | **identisch vorhanden** | gleichungen.lgs2/loesung_parameter (33 von 37 wörtlich gleich; Gym 8, RS 9, IB 4) | „Für welches k haben die Geraden keinen Schnittpunkt?“ | nichts | gleichungen.lgs2/loesung_parameter: 33 |  |
| `sachaufgabe` Parameter in Sachaufgaben | 39 | **teilweise** | funktionen.linear (aufstellen, deuten, schnittpunkte); gleichungen.formeln; terme.aufstellen/sachsituation (Tarife mit Grundgebühr) | „Handwerker: 30 € Anfahrt und 45 € pro Stunde, K(x)“; „Tarif A 9 € + 3 € je GB, B 14 € + 2 € je GB“. | Sachaufgaben mit Parameter m als Unbekannter („Für 150 kWh 64,50 €: berechne m“) ausdrücklich als Schar-Sprache | 0 |  |

### stochastik.bedingt (thema_id 82) – 3 inhaltlich abgedeckt, 2 identisch vorhanden, 1 teilweise

| Etappe | Aufg. | Urteil | wo | Beleg | fehlt | wortgleich | Hinweis |
|---|---|---|---|---|---|---|---|
| `tafel` P(A \| B) aus der Vierfeldertafel | 36 | **inhaltlich abgedeckt** | stochastik.verknuepft/vierfeld, /tafel_wkeit, /bedingt (Gym 9, RS 9, IB 4) | „Tafel mit 200 Teilnehmenden: Wahrscheinlichkeit für B unter der Bedingung A (P_B(A))“. | nur die IB-Schreibweise P(A \| B); Gast schreibt P_B(A) | 0 |  |
| `formel` Die Formel P(A \| B) | 36 | **inhaltlich abgedeckt** | stochastik.verknuepft/bedingt (P_B(A) = P(A ∩ B) : P(B)) | Regel gleich, nur andere Schreibweise; „Berechne P_B(A) mit dem Baumdiagramm“. | Aufgaben mit P(nicht A \| B) | 0 |  |
| `baum` Ziehen ohne Zurücklegen | 35 | **inhaltlich abgedeckt** | stochastik.mehrstufig/ohne_zuruecklegen (Gym 10, RS 10, IB 4); /pfad_mult | „Urne 8 rote, 7 grüne: zwei Kugeln ohne Zurücklegen, P(rot, rot)“ – gleicher Aufgabentyp wie im Entwurf. | nichts Wesentliches | 0 |  |
| `unabhaengig` Abhängig oder unabhängig? | 36 | **identisch vorhanden** | stochastik.mehrstufig/unabhaengig (alle 36 Fragen wörtlich gleich; 39 Treffer wegen Mehrfachzählung; Gym 10, RS 10, IB 4) | „A und B unabhängig, P(A) = 0,3, P(B) = 0,4: P(A ∩ B)“; Vierfeldertafel-Unabhängigkeit. | nichts | stochastik.mehrstufig/unabhaengig: 39 |  |
| `rueckschluss` Rückschlüsse mit 1000 Fällen | 35 | **identisch vorhanden** | stochastik.verknuepft/rueckschluss (35 von 35 wörtlich gleich) | „Schnelltest erkennt 95 %, irrtümlich 20 %: 1 000 Pflanzen“. | nichts | stochastik.verknuepft/rueckschluss: 35 |  |
| `verstehen` Bedingungen richtig lesen | 36 | **teilweise** | stochastik.verknuepft/bedingt (teilweise) | Nur allgemeine Aufgaben zu P_B(A). | P(A\|B) gegen P(B\|A) verwechseln, Bedingung hinter dem Strich erkennen (Entwurf: „90 % der Hundebesitzer gehen spazieren“); keine Treffer für diese Aufgabentypen | 0 |  |

### mengen.grundbegriffe (thema_id 83) – 4 identisch vorhanden, 1 inhaltlich abgedeckt

| Etappe | Aufg. | Urteil | wo | Beleg | fehlt | wortgleich | Hinweis |
|---|---|---|---|---|---|---|---|
| `elemente` Was gehört zu einer Menge? | 38 | **identisch vorhanden** | stochastik.verknuepft/elemente (36 von 38 wörtlich gleich) | „A = Quadratzahlen bis 12: 3 □ A“. | nichts | stochastik.verknuepft/elemente: 36 |  |
| `schnitt` Die Schnittmenge A ∩ B | 38 | **identisch vorhanden** | stochastik.verknuepft/schnitt (38 von 38 wörtlich gleich) | „A = Vielfache von 6 bis 24, B = Zahlen von 13 bis 24: Elemente von A ∩ B“. | nichts | stochastik.verknuepft/schnitt: 38 |  |
| `vereinigung` Die Vereinigungsmenge A ∪ B | 40 | **inhaltlich abgedeckt** | stochastik.verknuepft/verknuepfen (∩ und, ∪ oder), /mengen_verstehen (A ∪ B), /additionssatz | „A = Vielfache von 4 bis 24, B = gerade Zahlen: Was ist A ∪ B?“, „n(A) = 9, n(B) = 13, n(A ∩ B) = 7: n(A ∪ B)“. | eigene Karte nur für ∪ ohne Wahrscheinlichkeit | 0 |  |
| `venn` Mit Venn-Diagrammen zählen | 40 | **identisch vorhanden** | stochastik.verknuepft/venn (alle Fragen wörtlich gleich; 60 Treffer wegen Mehrfachzählung) | „30 Kinder: 18 Fußball, 15 Schwimmen, 6 keines: wie viele beides?“ | nichts | stochastik.verknuepft/venn: 60 |  |
| `verstehen` Aussagen über Mengen prüfen | 38 | **identisch vorhanden** | stochastik.verknuepft/mengen_verstehen (33 von 38 wörtlich gleich) | „n(A) = 9, n(B) = 13, n(A ∩ B) = 7, Tom rechnet 22: stimmt das?“ | nichts | stochastik.verknuepft/mengen_verstehen: 33 | Schlüssel „verstehen“ trifft 25 Themen (Zufall); der echte Treffer liegt unter „mengen_verstehen“ |

## 3. Klassenstufe und Zuordnung (Teil B)

### IB: Umrechnung MYP-Jahr in Klasse (GESICHERT, aus dem Repo)

- `lernen.js` Zeilen 1275–1283: `kl: (n) => n + 5`; Kommentar „IB einheitlich: MYP-Jahr n ≈ Klasse n + 5, also MYP-Jahr = Klasse − 5 (MYP-Jahr 1–5 entspricht etwa Klasse 6–10)“; unter Klasse 6 „noch kein MYP-Jahr“ (Zeile 1283: `Math.max(0, klasse − 5)`).
- `inhalte/AUFTRAEGE.md` Zeile 1739: „IB: einheitlich MYP-Jahr = Klasse − 5 (seit 0.78.0)“; Zeilen 525 und 1344: „MYP 1 ≈ Klasse 6, MYP 4 ≈ Klasse 9“. `lernen.js` Zeile 6568 zeigt den Hinweis im Lehrer-Bereich.
- Also: MYP 1 = Kl. 6, MYP 2 = Kl. 7, MYP 3 = Kl. 8, MYP 4 = Kl. 9, MYP 5 = Kl. 10. Das ist eine Altersnäherung des Projekts, keine Vorgabe des IB (der Guide legt kein Jahr fest, vorschlag-rsib.md).

### Die zehn Themen

| Thema | `themenliste.json` klasse | Datei `klasse` | Lernbereich-Feld (Liste) | IB als Klasse | Gym-Plan (gym_by) |
|---|---|---|---|---|---|
| `gleichungen.reinquadratisch` | {} (in keinem Plan) | {'rs_by': 9} | rs_by: M9 1 Reelle Zahlen, ib_myp: MYP 4 | MYP 4 ≈ Kl. 9 | keiner (kein gym_by) |
| `groessen.verhaeltnisse` | {} (in keinem Plan) | {'ib_myp': 2} | ib_myp: MYP 2 | MYP 2 ≈ Kl. 7 | keiner (kein gym_by) |
| `funktionen.transformation` | {} (in keinem Plan) | {'rs_by': 9} | rs_by: M9 7 Quadratische Funktionen und quadratische Gleichungen, ib_myp: MYP 5 | MYP 5 ≈ Kl. 10 | keiner (kein gym_by) |
| `funktionen.folgen` | {} (in keinem Plan) | {'ib_myp': 4} | ib_myp: MYP 5 (Widerspruch zur Datei: 4) | MYP 4 ≈ Kl. 9 (Datei) bzw. MYP 5 ≈ Kl. 10 (Lernbereich-Feld, Vorschlag 17.11.) | keiner (kein gym_by) |
| `abbildungen.vektoren` | {} (in keinem Plan) | {'rs_by': 7} | rs_by: M7 2 Parallelverschiebung | kein IB-Jahr | keiner (kein gym_by) |
| `finanzen.zinseszins` | {} (in keinem Plan) | {'zusatz': 10} | ib_myp: MYP 4 | MYP 4 ≈ Kl. 9 (Annahme) | keiner (kein gym_by) |
| `funktionen.umkehr` | {} (in keinem Plan) | {'rs_by': 10, 'ib_myp': 4} | rs_by: M10 3 Potenzen und Potenzfunktionen, ib_myp: MYP 5 | MYP 4 ≈ Kl. 9 (Datei) bzw. MYP 5 ≈ Kl. 10 (Lernbereich-Feld) | keiner (kein gym_by) |
| `funktionen.scharen` | {} (in keinem Plan) | {'rs_by': 8} | rs_by: M8 6 Funktionen | kein IB-Jahr | keiner (kein gym_by) |
| `stochastik.bedingt` | {} (in keinem Plan) | {'ib_myp': 4} | ib_myp: MYP 5 (Widerspruch zur Datei: 4) | MYP 4 ≈ Kl. 9 (Datei) bzw. MYP 5 ≈ Kl. 10 (Lernbereich-Feld, Vorschlag 17.11.) | keiner (kein gym_by) |
| `mengen.grundbegriffe` | {} (in keinem Plan) | {'ib_myp': 1} | ib_myp: MYP 3 (Widerspruch zur Datei: 1) | MYP 1 ≈ Kl. 6 (Datei) bzw. MYP 3 ≈ Kl. 8 (Lernbereich-Feld, Vorschlag 17.11.) | keiner (kein gym_by) |

- GESICHERT: Alle zehn haben in `themenliste.json` `klasse: {}` und `reihenfolge: {}`; keines hat `gym_by`. Die Klassen stehen nur in den Themen-Dateien. Widersprüche Datei gegen Lernbereich-Feld: folgen (4 gegen MYP 5), umkehr (4 gegen MYP 5), bedingt (4 gegen MYP 5), mengen (1 gegen MYP 3). `pruefung/klassen/vorschlag-rsib.md` (17.11., ANNAHME) schlug 4→5 und 1→3 vor; übernommen ist nichts.

### Gast-Flüge, in denen der Inhalt schon steckt (aus `themenliste.json`, GESICHERT)

| Entwurf | Gast-Flug (Klassen laut Liste) |
|---|---|
| `gleichungen.reinquadratisch` | `gleichungen.quadratisch` (Gym 9, RS 9, IB 4); `gleichungen.potenz` (Gym 9, RS 10, IB 4); `zahlen.wurzeln_basis` (Gym 9, RS 9, IB 1); `zahlen.reell` (Gym 9, RS 9, IB 4) |
| `groessen.verhaeltnisse` | `bruch.brueche` (Gym 6, RS 6, IB 1); `groessen.proportional` (Gym 5, RS 6, IB 2) |
| `funktionen.transformation` | `funktionen.quadratisch` (Gym 9, RS 9, IB 4); `funktionen.exponential_log` (Gym 10, RS 10, IB 5) |
| `funktionen.folgen` | `funktionen.reihen` (nur IB 5) |
| `abbildungen.vektoren` | `abbildungen.kongruenz` (Gym 7, RS 6, IB 3); `abbildungen.determinanten2` (nur RS 7) |
| `finanzen.zinseszins` | `bruch.prozent_grundwert` (Gym 7, RS 7, IB 3); `funktionen.exponential_log` (Gym 10, RS 10, IB 5); `gleichungen.exponential` (Gym 10, RS 10, IB 5); `finanzen.zinsen` (Gym 6, RS 7, IB 4) |
| `funktionen.umkehr` | `funktionen.potenz` (Gym 9, RS 10, IB 4); `funktionen.exponential_log` (Gym 10, RS 10, IB 5) |
| `funktionen.scharen` | `funktionen.linear` (Gym 8, RS 8, IB 3); `gleichungen.lgs2` (Gym 8, RS 9, IB 4) |
| `stochastik.bedingt` | `stochastik.verknuepft` (Gym 9, RS 9, IB 4); `stochastik.mehrstufig` (Gym 10, RS 10, IB 4) |
| `mengen.grundbegriffe` | `stochastik.verknuepft` (Gym 9, RS 9, IB 4) |

- Alle genannten Gäste mit `Gym n` stehen im Gymnasium-Plan in dieser Klasse; `funktionen.reihen` und `abbildungen.determinanten2` haben kein gym_by.
- Auffällig (GESICHERT): `abbildungen.kongruenz` steht mit RS 6, Gym 7, IB 3; der Lehrplan belegt Parallelverschiebung/Vektoren erst in RS 7 (Entwurf: RS 7). `stochastik.verknuepft` steht mit Gym 9, RS 9, IB 4, die Mengen-Etappen dort liegen damit für IB in Kl. 9 und nicht in Jahr 1 (Kl. 6) wie in der Datei des Entwurfs.

### Hintergrundfrage: Träfen zusätzliche Etappen in den Gast-Flügen Gymnasiasten der Klassen 5 und 8?

| Zu ergänzende Etappe | möglicher Gast-Flug | Gym | RS | IB | Trifft Gym 5? | Trifft Gym 8? |
|---|---|---|---|---|---|---|
| verhaeltnisse/aufteilen, einheitsrate | `groessen.proportional` | 5 | 6 | 2 | JA | nein |
| verhaeltnisse/aufteilen (Alternative) | `bruch.brueche` | 6 | 6 | 1 | nein (Kl. 6) | nein |
| scharen/parallelenschar, sachaufgabe | `funktionen.linear` | 8 | 8 | 3 | nein | JA |
| reinquadratisch/gerundet, klammer | `gleichungen.quadratisch` | 9 | 9 | 4 | nein | nein |
| transformation/strecken | `funktionen.quadratisch` | 9 | 9 | 4 | nein | nein |
| folgen/explizit, erkennen | `funktionen.reihen` | – | – | 5 | nein | nein |
| umkehr/exp_log, werte | `funktionen.exponential_log` | 10 | 10 | 5 | nein | nein |
| zinseszins/jahr, rueck (optional) | `funktionen.exponential_log` | 10 | 10 | 5 | nein | nein |
| vektoren/eigenschaften (optional) | `abbildungen.kongruenz` | 7 | 6 | 3 | nein | nein |
| bedingt/verstehen (optional) | `stochastik.verknuepft` | 9 | 9 | 4 | nein | nein |

- URTEIL: Nur zwei Ergänzungen berühren die Klassen 5 oder 8 am Gymnasium: Verhältnisse in `groessen.proportional` (Gym 5; im Lehrplan kein Beleg für „aufteilen“, vorschlag-rsib.md: Dreisatz allein RS M5 LB 4, Proportionalität RS 6) und Scharen in `funktionen.linear` (Gym 8; dort sind die Schar-Etappen einsetzen, bueschel, wirkung schon seit dem 22.11. freigegeben). Alle anderen betreffen Kl. 9/10 oder nur IB.

## 4. Steht es im Lehrplan? (Teil C)

Quellenlage: In der Ablage (`inhalte/recherche/lehrplan-2026-12/`, `inhalte/pruefung/klassen/vorschlag-rsib.md`) liegen keine amtlichen Texte im Wortlaut, nur Auswertungen (Zusammenfassungen eines Abrufwerkzeugs, Stand 1.12.). Am 5.12.2026 wurden die RS-Seiten Kl. 8, 9, 10 (Gruppe I) und Gym Kl. 9, 10 erneut abgerufen (Adresse `https://www.lehrplanplus.bayern.de/fachlehrplan/realschule/{8|9|10}/mathematik/wpfg1` bzw. `.../gymnasium/{9|10}/mathematik`); auch diese Antworten sind Zusammenfassungen, kein Originalwortlaut. IB: `https://www.ibo.org/contentassets/93f68f8b322141c9b113fb3e3fe11659/myp/myp-mathematics-guide-jp.pdf` (japanische Fassung des Guides, Ausgabe 2014, rev. 2017, Framework mit Standard/Extended, ohne Jahre). Das Repo stützt sich auf die Ausgabe 2020/21 (Zweige „Numerical and abstract reasoning“ usw.); beide Ausgaben widersprechen sich bei Vektoren und Umkehrfunktionen (siehe unten). NICHT GEPRÜFT: die englische Ausgabe 2020/21 selbst (nicht frei abrufbar gefunden).

### gleichungen.reinquadratisch

- **RS Bayern:** GESICHERT: RS Kl. 9, Lernbereich 1 „Reelle Zahlen“: „quadratische Gleichungen der Form x² = a“ lösen (Web-Abruf 5.12.2026 lehrplanplus.bayern.de/fachlehrplan/realschule/9/mathematik/wpfg1, nur Zusammenfassung des Abrufwerkzeugs; deckt sich mit punkte_rs.tsv RS M9 1.2). Das Wort „reinquadratisch“ steht nicht im Text.
- **Gymnasium Bayern:** Wort „reinquadratisch“ nicht im Gym-9-Text (Web 5.12.); LB 2.1 verlangt quadratische Gleichungen zu lösen (Ausklammern, Lösungsformel). Kein eigener Beleg für x² = a.
- **IB MYP:** ANNAHME (Lehrwerk Haese H4 Kap. 20B, „üblich“; vorschlag-rsib.md 17.11.): Standard, MYP 4. IB-Guide ältere Ausgabe (japanische Fassung 2014/2017, S. 33): quadratische Gleichungen Standard und Extended, ohne Jahr. Das Jahr gibt der IB-Text nicht vor.

### groessen.verhaeltnisse

- **RS Bayern:** KEIN eigener Beleg für Verhältnisse kürzen/aufteilen; RS M6 6.3 Dreisatz und Verhältnisgleichungen, RS M8 5.2 Verhältnisgleichungen, RS M9 2.7 Strecken im Verhältnis teilen (punkte_rs.tsv, gelesen). Verhältnis-Aufteilen von Größen steht dort nicht.
- **Gymnasium Bayern:** KEIN Beleg in punkte_gym.tsv (nur Maßstab M5 4.1/5).
- **IB MYP:** ANNAHME (Lehrwerk Haese H2 Kap. 16, „üblich“; Framework „MYP 1–3“ laut vorschlag-rsib.md): Verhältnisse. Japanische Ausgabe 2014/2017 S. 31: Verhältnisse und Proportionen Standard und Extended, ohne Jahr; „Raten“ nicht als eigener Punkt.

### funktionen.transformation

- **RS Bayern:** GESICHERT: RS Kl. 9 LB 7: Parabeln in Scheitelpunktsform, Bedeutung der Parameter; Verschiebung/Spiegelung werden nicht ausdrücklich genannt (Web 5.12.). RS Kl. 10 LB 2 (Abbildungen): Gleichungen von Graphen bestimmen, die durch Parallelverschiebung, zentrische Streckung oder Achsenspiegelung aus Potenz-, Exponential- und Logarithmusfunktionen entstehen (Web 5.12.).
- **Gymnasium Bayern:** Gym 9 LB 2.1: Wirkung der Parameter d und e auf die Parabel (Web 5.12.); Gym 10 M10 3/5 Parameter bei trig. Funktionen (punkte_gym.tsv).
- **IB MYP:** ANNAHME (Haese H4 Kap. 21C, H5E Kap. 20E): Extended, MYP 5. Japanische Ausgabe 2014/2017 S. 33–34: Verschieben, Spiegeln, Strecken von Funktionen Standard; transformierte Log-/rationale/trig. Funktionen Extended; ohne Jahr.

### funktionen.folgen

- **RS Bayern:** KEIN Beleg: Folgen nicht in RS Kl. 10 LB 2–4 (Web 5.12.), nicht in punkte_rs.tsv.
- **Gymnasium Bayern:** KEIN Beleg: Folgen kommen im Gym-Lehrplan Kl. 9 und 10 nicht vor (Web 5.12.; punkte_gym.tsv).
- **IB MYP:** ANNAHME: japanische Ausgabe 2014/2017: Zahlenfolgen (S. 31, 33) Standard und Extended; arithmetische und geometrische Reihen Extended (S. 34); ohne Jahr. Repo (Ausgabe 2020/21, vorschlag-rsib.md): Stufe in der Zusammenfassung unklar, „Annahme“, Jahr 4 oder 5.

### abbildungen.vektoren

- **RS Bayern:** GESICHERT: RS Kl. 7 (Gruppe I) LB 2: Parallelverschiebung, Gegenvektor, Koordinaten von Vektoren und Punkten, Vektoraddition (punkte_rs.tsv RS M7 2.1–2.4, Abruf 1.12.; vorschlag-rsib.md). RS M8 2.5 Vektoren drehen. Nicht neu abgerufen am 5.12.
- **Gymnasium Bayern:** Vektoren stehen nicht in punkte_gym.tsv (Gym 7: Abbilden im Koordinatensystem, M7 2.1/1 H).
- **IB MYP:** ANNAHME/kein IB im Feld: Repo (Ausgabe 2020/21): Vektoren Enrichment, „nicht im Framework“ (H5E Kap. 27). Japanische Ausgabe 2014/2017 S. 35: Vektoren Extended. Die beiden Ausgaben widersprechen sich. Kein ib_myp in Datei und Themenliste.

### finanzen.zinseszins

- **RS Bayern:** KEIN wörtlicher Beleg. RS Kl. 10 LB 4: exponentielle Wachstums- und Abklingprozesse mit Funktionsgleichungen beschreiben; Zinseszins nur als typisches Beispiel dafür, Querverweis Verbraucherbildung (Web 5.12., Zusammenfassung). RS M7 7.2 Zinsrechnung (einfach).
- **Gymnasium Bayern:** KEIN wörtlicher Beleg: Gym 10 LB 1 Wachstum/Abklingen sinngemäß, Zinseszins nicht genannt (Web 5.12.). Gym M6 3/1 Zinsen (einfach).
- **IB MYP:** UNBELEGT (Annahme bestätigt als Annahme): „compound interest“ steht in der japanischen Ausgabe 2014/2017 nicht im Framework (Abruf 5.12.); Repo: „im Framework nicht ausdrücklich genannt“ (Haese H4 Kap. 11D–E). Geometrische Folgen: Standard/Extended je nach Ausgabe.

### funktionen.umkehr

- **RS Bayern:** GESICHERT: RS Kl. 10 (Gruppe I) LB 3: Potenzfunktionen y = a(x + b)^c + d „einschließlich der Gleichung der Umkehrfunktion“; LB 4: Exponential- und Logarithmusfunktionen „einschließlich der Gleichung der Umkehrfunktion“; LB 2: Achsenspiegelung an Koordinatenachsen und den Winkelhalbierenden des I./III. Quadranten (= y = x) (Web 5.12., Zusammenfassung). Die Annahme „RS 10“ ist damit belegt.
- **Gymnasium Bayern:** Umkehrfunktion kommt im Gym-Lehrplan Kl. 9 und 10 nicht vor (Web 5.12.).
- **IB MYP:** ANNAHME bleibt: Repo (Ausgabe 2020/21): Enrichment, „nicht im Framework“; japanische Ausgabe 2014/2017 S. 33: Umkehr- und verkettete Funktionen Extended. Jahr 4 (Datei) ist nicht belegt; Lehrwerk H5E → Jahr 5.

### funktionen.scharen

- **RS Bayern:** GESICHERT (Teil): RS Kl. 8 LB 6, Punkt 5: Funktionsgleichungen aus zwei Bestimmungsstücken, Steigungen paralleler/orthogonaler Geraden und „Parallelenscharen“ untersuchen (Web 5.12.). Das Wort „Geradenbüschel“ steht nicht im Text; „Parameter“ nur für m und t. NICHT BELEGT: Geradenbüschel, vom Parameter abhängige Lösungen (Annahme der Datei). Parabelscharen: RS Kl. 9 LB 7 mit Trägergraph der Scheitelpunkte (Web 5.12.).
- **Gymnasium Bayern:** KEIN Beleg für Scharen (Gym 8 M8 2/1: Parameter m, t ablesen).
- **IB MYP:** KEIN Beleg (vorschlag-rsib.md: „kein Beleg für IB gefunden“); in der japanischen Ausgabe nicht gezielt geprüft.

### stochastik.bedingt

- **RS Bayern:** KEIN Beleg: RS M8 7.1 nur Baum und Vierfeldertafel darstellen (punkte_rs.tsv).
- **Gymnasium Bayern:** KEIN wörtlicher Beleg: Gym 9 LB 3: Vierfeldertafeln, Mengendiagramme, Additionssatz; „bedingte Wahrscheinlichkeit“ fehlt; Gym 10 LB 2: Baumdiagramme, Pfadregeln (Web 5.12.). Notiz im Repo (postfach/durchsicht-kl9.md): bedingte Wahrscheinlichkeit erst in der Oberstufe – hier nicht neu geprüft.
- **IB MYP:** ANNAHME teils belegt: japanische Ausgabe 2014/2017 S. 37: bedingte Wahrscheinlichkeit Extended; unabhängige Ereignisse Standard und Extended; ohne Jahr. Repo (2020/21): Extended; Lehrwerk H5E Kap. 17H → Jahr 5.

### mengen.grundbegriffe

- **RS Bayern:** KEIN Beleg für Mengenlehre (RS M7 6.3 betrifft Intervall-/Mengenschreibweise bei Ungleichungen).
- **Gymnasium Bayern:** GESICHERT (Teil): Gym Kl. 9 LB 3: Mengendiagramme sowie Schnitt- und Vereinigungsmengen (Web 5.12.; punkte_gym.tsv M9 3/1). Gym 10: Mengen nicht.
- **IB MYP:** ANNAHME: japanische Ausgabe 2014/2017 S. 31, 37: Mengen und Venn-Diagramme Standard und Extended; ohne Jahr. Repo (2020/21): Extended; Lehrwerk Jahr 3 – Widerspruch zu Jahr 1 der Datei.

### Die drei markierten Annahmen

| Annahme | Ergebnis |
|---|---|
| Zinseszins IB („im Framework nicht ausdrücklich genannt, geometrische Folgen Standard“) | BESTÄTIGT als unbelegt: „compound interest“ fehlt im Framework der japanischen Ausgabe 2014/2017. Arithmetische/geometrische Reihen sind dort Extended, Zahlenfolgen Standard und Extended. Zinseszins bleibt Annahme; auch RS und Gym nennen ihn nicht wörtlich. |
| Scharen RS 8 (Parallelenschar, Geradenbüschel, vom Parameter abhängige Lösungen) | TEILWEISE belegt: „Parallelenscharen“ steht wörtlich in RS 8 LB 6. Geradenbüschel und parameterabhängige Lösungen stehen NICHT im Text (Web 5.12.). Parabelscharen mit Trägergraph stehen in RS 9 LB 7. Gym und IB: kein Beleg. |
| Umkehr IB (Jahr 4) | RS 10 belegt (LB 3 und 4, Umkehrfunktion). IB: Extended (Ausgabe 2014/17) bzw. Enrichment (Repo, Ausgabe 2020/21); Jahr 4 nicht belegt, Lehrwerk legt Jahr 5 nahe. |

## 5. Vorschlag je Thema

| Thema | Vorschlag | Begründung |
|---|---|---|
| `gleichungen.reinquadratisch` | nichts nötig, vollständig abgedeckt – höchstens zwei Etappen (gerundet, klammer) in Gast gleichungen.quadratisch (Gym 9, RS 9, IB 4) ergänzen | 4 von 6 Etappen sind in gleichungen.quadratisch/potenz/wurzeln_basis schon enthalten; „gerundet“ und „klammer“ fehlen nur teilweise. Klassen des Gasts (RS 9, IB 4) passen zum Entwurf; trifft Gym 9, nicht Gym 5 oder 8. |
| `groessen.verhaeltnisse` | eigener schlanker Flug mit den fehlenden Etappen (IB MYP 2, nur Etappen aufteilen und einheitsrate) | Nur „aufteilen“ fehlt wirklich, „einheitsrate“ teilweise. Ein Beleg gibt es nur für IB. Eine Ergänzung im Gast groessen.proportional (Gym 5, RS 6, IB 2) träfe Gymnasiasten Kl. 5 ohne Lehrplanbeleg; bruch.brueche (Gym 6) ebenso. Ein eigener Flug nur mit ib_myp trifft weder Gym 5 noch Gym 8. Alternative, wenn kein eigener Flug gewünscht: in groessen.proportional ergänzen und Gym-Treffer in Kauf nehmen. |
| `funktionen.transformation` | Etappen in Gast-Flug funktionen.quadratisch ergänzen (nur strecken); sonst nichts nötig | 3 von 6 Etappen identisch (spiegeln, punkte) oder abgedeckt, 3 komprimiert in funktionen.quadratisch/parameter. Lernbereich passt (RS 9, IB 4). Trifft Gym 9, nicht Gym 5 oder 8. |
| `funktionen.folgen` | Etappen in Gast-Flug funktionen.reihen ergänzen (explizit, erkennen); Folgen-Flug selbst bleibt Entwurf | 3 von 5 Etappen sind wörtlich in funktionen.reihen (nur IB 5). Dort Etappen explizit und erkennen ergänzen: trifft nur IB, kein Gymnasiast Kl. 5 oder 8. Klassenabweichung IB 4 (Entwurf) gegen IB 5 (Gast) klären. |
| `abbildungen.vektoren` | nichts nötig, vollständig abgedeckt (Gast abbildungen.kongruenz), Freigabe der am 2.12. ergänzten Gast-Etappen prüfen | 5 von 6 Etappen stecken im Gast (3 davon erst seit 2.12.). Klassenlage: Gast hat RS 6, Lehrplan RS 7 – Abweichung. Trifft Gym 7, nicht Gym 5 oder 8. |
| `finanzen.zinseszins` | nichts nötig, vollständig abgedeckt (als Kür-/Zusatz-Flug lassen oder ruhen) | 1 identisch, 2 abgedeckt, 2 teilweise; Lehrplanbeleg fehlt in allen drei Schularten, daher kein Handlungsdruck. Falls gewünscht: jahr/rueck in funktionen.exponential_log (Gym 10, RS 10, IB 5) ergänzen – trifft nur Kl. 10. |
| `funktionen.umkehr` | Etappen in Gast-Flug ergänzen: exp_log und werte in funktionen.exponential_log (RS 10) | 4 von 6 Etappen wörtlich in funktionen.potenz; exp_log (RS 10 LB 4 verlangt die Umkehrung) und werte teilweise. Gast exponential_log: Gym 10, RS 10, IB 5 – trifft nur Kl. 10. |
| `funktionen.scharen` | Etappen in Gast-Flug funktionen.linear ergänzen (parallelenschar, danach sachaufgabe) | 4 von 6 Etappen wörtlich in funktionen.linear/lgs2. Die Lehrplanstelle „Parallelenscharen“ (RS 8) ist mit freigegebenen Etappen nur indirekt gedeckt – die Entwurfs-Etappe parallelenschar ist die einzige, die das Wort trägt. Gast funktionen.linear: Gym 8, RS 8, IB 3 – trifft Gymnasiasten Kl. 8 (dort kein Lehrplanbeleg, aber sie sehen die Schar-Etappen heute schon). |
| `stochastik.bedingt` | nichts nötig, vollständig abgedeckt (Etappe verstehen höchstens in stochastik.verknuepft nachziehen, nur IB) | 5 von 6 Etappen abgedeckt oder identisch; verstehen (P(A\|B) gegen P(B\|A)) teilweise. Gym/RS-Lehrplan verlangt das Thema nicht, daher kein Anlass, Gymnasiasten Kl. 9 mehr zuzumuten. |
| `mengen.grundbegriffe` | nichts nötig, vollständig abgedeckt (Gast stochastik.verknuepft) | 5 von 5 Etappen identisch oder abgedeckt. Gast stochastik.verknuepft hat Gym 9, RS 9, IB 4; ein IB-Kind im Jahr 1 (Kl. 6) sähe die Mengenkarten nur, wenn der Flug dort steht – Klassenlage prüfen. |

Zusammen: Ein eigener schlanker Flug (verhaeltnisse mit 2 Etappen), vier Ergänzungen in Gast-Flügen (funktionen.quadratisch, funktionen.reihen, funktionen.exponential_log, funktionen.linear), fünf Entwürfe ohne Nachbesserung (reinquadratisch, optional zwei Etappen; vektoren; zinseszins; bedingt; mengen). Entscheidung liegt beim Nutzer.

## 6. Überraschungen und Grenzen

- Der Lehrplan-Abgleich vom 1.12. (`punkte_rs.tsv`) wertet RS M8 6.5 „Parallelenscharen“, RS M10 2.3 (Graphen verschieben) und RS M10 3.3/4.2 (Umkehrfunktion) als „abgedeckt“ auch durch Entwurfs-Etappen (78, 40, 77). Bleiben die Entwürfe unfreigegeben, sind diese Punkte nur durch die Gast-Etappen gedeckt (Umkehr: ja, funktionen.potenz; Parallelenschar: nur indirekt).
- `fehlt-wirklich.md` Nr. 1 und 3 (Streckenmittelpunkt, Verschiebungen verketten) sind seit 2.12. in `abbildungen.kongruenz` (mittelpunkt, verketten) in der Datei; Freigabestatus NICHT GEPRÜFT.
- Bei freigegebenen Themen weichen Etappen-Schlüssel (`lernziel`) und Aufgaben-Schlüssel (`l` gegen `t`) oft ab (z. B. groessen.proportional: Etappe `einheit` hat Aufgaben unter `l: einheit`, `t: dreisatz`). Der Abgleich nutzt `l` (Etappe).
- NICHT GEPRÜFT: Datenbank (kein Zugriff erlaubt), also ob einzelne Etappen der Gast-Flüge freigegeben sind und ob die Entwürfe in der DB denselben Stand wie die Dateien haben; Gruppe II/III der Realschule; Gym 5–8 und 10-Details über die in der Tabelle genannten Seiten hinaus; IB-Guide 2020/21 im Original; die Klassen der Kinder-Pläne.
- Aufgaben „abgedeckt“ heißt: gleicher Aufgabentyp und gleiche Regel gelesen, nicht jede Aufgabe verglichen. Die Stichproben je Stufe 1–3 wurden gelesen, die Suche nach fehlenden Typen lief als Textsuche über alle 97 Dateien.
