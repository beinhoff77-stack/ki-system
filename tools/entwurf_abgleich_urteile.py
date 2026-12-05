#!/usr/bin/env python3
"""Urteile (von Hand nach Lesen der Kandidaten) + Rohdaten -> Ergebnis-JSON und -Markdown.
Aufruf: python3 -I tools/entwurf_abgleich_urteile.py inhalte
Nur lesend ausser den beiden Ergebnisdateien in inhalte/plan/."""
import json, os, sys, collections
ROOT = sys.argv[1] if len(sys.argv) > 1 else 'inhalte'
roh = json.load(open(os.path.join(ROOT, 'plan', 'entwurf-fluege-abgleich-roh.json'), encoding='utf-8'))
R = {(x['thema'], x['etappe']): x for x in roh['etappen']}

I, A, T, F = 'identisch vorhanden', 'inhaltlich abgedeckt', 'teilweise', 'fehlt'
NEU = 'Etappe in der Datei seit 2.12.2026 (nicht im DB-Stand 22.11.); Freigabestatus in der DB nicht geprüft'

# (urteil, wo, beleg, fehlt, echte Schluesseltreffer, Hinweis)
U = {
('gleichungen.reinquadratisch','schaetzen'): (A,'zahlen.wurzeln_basis/abschaetzen (Gym 9, RS 9, IB 1); zahlen.reell/eingrenzen','„Zwischen welchen aufeinanderfolgenden Zahlen liegt √73?“ (Regel: Quadratzahlen links und rechts suchen); Fallzeit-Wurzel „zwischen welchen ganzen Sekunden“.','Ordnen von Wurzeln mit Dezimalzahlen (√50, 7,2, 7) nicht belegt',[],''),
('gleichungen.reinquadratisch','grundform'): (A,'gleichungen.quadratisch/reinquadratisch (40 Aufg., Gym 9, RS 9, IB 4); gleichungen.potenz/gerade','„Löse x² − 169 = 0“, „Welche Lösungsmenge hat 2x² + 98 = 0?“, Fehlerbild „x = ±√5 bei 5x² = 5“. 48 Aufgaben des Entwurfs haben dort dasselbe Muster (Zahlen maskiert), 2 sind wörtlich gleich.','nichts Wesentliches',[],'Schlüsselvergleich übersieht diese Etappe (anderer Schlüssel „reinquadratisch“)'),
('gleichungen.reinquadratisch','umformen'): (A,'gleichungen.quadratisch/reinquadratisch (58 Muster-Treffer); gleichungen.potenz/umformen','„Löse 5x² − 320 = 0“, „0,5x² = 8“, „3x² = 12“, „3x⁴ + 9 = 57“.','nichts Wesentliches',['gleichungen.potenz'],''),
('gleichungen.reinquadratisch','gerundet'): (T,'gleichungen.potenz/naeherung (x³ = 83, x⁴ = 194 mit Taschenrechner gerundet; Gym 9, RS 10); zahlen.reell/heron','„Löse x³ = 83. Runde auf zwei Nachkommastellen.“','x² = a mit gerundeter Lösung (±) und exakte Schreibweise ±√a als Ziel; keine einzige Aufgabe „x² = a, runden“ in freigegebenen Themen gefunden (Regex-Suche)',[],''),
('gleichungen.reinquadratisch','klammer'): (T,'gleichungen.quadratisch/reinquadratisch (4 Aufgaben (x±p)² = q, nur Stufe 3); gleichungen.potenz/umformen (1); gleichungen.quadratisch/ergaenzung','„Löse (x + 2)² = 25“; Fehlerbild „x + 9 = 2, also x = −7“.','eigene Karte mit Stufe 1 und 2 für (x − p)² = q und Mischformen 4(x − 7)² − 17 = 19',[],''),
('gleichungen.reinquadratisch','sachaufgabe'): (A,'zahlen.wurzeln_basis/wurzel_sache; gleichungen.potenz/sachaufgabe; gleichungen.wurzel/sachaufgabe (Fallzeit); gleichungen.quadratisch/sachaufgabe','„Quadratischer Platz 625 m²: Umfang?“, „Würfelkante aus 1 331 dm³“, „Stein fällt 2 s: Höhe?“','Fallweg s = 5·t² genau in dieser Form nur als t = √(h:5) in gleichungen.wurzel',['gleichungen.potenz','gleichungen.quadratisch','gleichungen.wurzel'],''),
('groessen.verhaeltnisse','kuerzen'): (I,'bruch.brueche/verhaeltnis_kuerzen (Gym 6, RS 6, IB 1)','Entwurf und Gast zeigen dieselbe Karte (Regel gleich) und dieselben Aufgaben: „Zoo: 27 Erwachsene, 63 Kinder, Verhältnis gekürzt“, „Kürze 105 : 180“.','nichts',[],'Schlüssel „kuerzen“ trifft bruch.brueche/kuerzen (Brüche kürzen) – falscher Treffer; der echte liegt unter „verhaeltnis_kuerzen“'),
('groessen.verhaeltnisse','gleichwertig'): (I,'bruch.brueche/gleichwertig','„Ergänze: 5 : 8 = 45 : □“, Mischung A/B Sirup, Fehlerbild „zu beiden Zahlen 8 addiert“.','nichts',['bruch.brueche'],''),
('groessen.verhaeltnisse','aufteilen'): (F,'– (nur Randberührung: gleichungen.bruch/verhaeltnis 9 Aufg., bruch.brueche/gleichwertig 7, groessen.proportional/verhaeltnis 2)','Entwurf: „Teile 110 im Verhältnis 7 : 4 auf“, „500 € Gewinn im Verhältnis 7 : 3“. Freigegeben nur: „Saft und Wasser im Verhältnis 1 : 3, wie viel Wasser für 100 ml Saft“ (ein Teil bekannt, keine Gesamtmenge aufteilen).','das ganze Ziel: Gesamtmenge im Verhältnis aufteilen (Teile zusammenzählen)',[],'Suche nach „im Verhältnis … aufteilen“ im ganzen Bestand ohne Treffer dieser Art'),
('groessen.verhaeltnisse','proportion'): (A,'groessen.proportional/verhaeltnis (Verhältnisgleichungen), /dreisatz, /sach (Gym 5, RS 6, IB 2)','„Löse die Verhältnisgleichung 12 : 4 = x : 7“; „Für 6 Portionen 900 g Kartoffeln, wie viel für 10?“ (so auch im Entwurf)','Wechselkurs-Aufgaben und Zahlenpaar-Proportion „2 : 5 = 4 : x“ nur teilweise',[],NEU+' (Etappe „verhaeltnis“); dreisatz/sach waren schon am 22.11. freigegeben'),
('groessen.verhaeltnisse','einheitsrate'): (T,'groessen.proportional/einheit (38 Aufg.) und /dreisatz; bruch.rechnen/dezimal_geteilt','„12 Brezen kosten 8,40 €, was kostet 1?“, „Packung A 250 g für 2,00 € / B 400 g für 3,00 €: Cent pro 100 g“.','Raten mit Zeiteinheit (km pro Stunde) und Angebotsvergleich mit drei Angeboten als eigenes Ziel; „pro 100 g“ nur 2–3 Aufgaben',[],''),
('groessen.verhaeltnisse','aenderung'): (I,'groessen.proportional/aenderung (Gym 5, RS 6, IB 2)','Identische Karte; „Kerze 24 cm, nach 3 h noch 18 cm: Änderungsrate in cm pro Stunde“.','nichts',['groessen.proportional'],''),
('funktionen.transformation','nach_oben'): (A,'funktionen.quadratisch/parameter (42 Aufg.) und /scheitel (Gym 9, RS 9, IB 4)','„Die Normalparabel wird um 2 nach rechts und um 4 nach oben verschoben. Welche Gleichung?“, „Scheitel von y = x² − 8“.','getrennte Einzelkarte nur für e; im Gast in einer Karte zusammengefasst',[],''),
('funktionen.transformation','nach_rechts'): (A,'funktionen.quadratisch/parameter und /scheitel','„Normalparabel um 4 nach links und 2 nach unten verschoben, Gleichung?“, „Scheitel von −3(x + 3)² − 1“ (Vorzeichenfalle).','getrennte Einzelkarte nur für d',[],''),
('funktionen.transformation','strecken'): (T,'funktionen.quadratisch/parameter (enger/weiter/nach unten); /bestimmen (a aus Punkt)','„Wie sieht y = −(x − 2)² + 1 im Vergleich zur Normalparabel aus?“, „Welcher Graph ist am schmalsten?“','a aus Punkt bei y = a·x² (nur über Scheitelform in bestimmen), Streckfaktor 0,25x² berechnen',[],''),
('funktionen.transformation','spiegeln'): (I,'funktionen.quadratisch/spiegeln (34 von 36 Aufg. wörtlich gleich)','„Spiegle P(5 | −6) an der y-Achse“, „Parabel an der y-Achse gespiegelt: Scheitel der Bildparabel“.','nichts',['funktionen.quadratisch'],''),
('funktionen.transformation','kombiniert'): (A,'funktionen.quadratisch/scheitel (12 Muster-Treffer), /parameter, /bestimmen','„Gib den Scheitel von y = 3(x + 3)² − 1 an“, „Parabel mit Scheitel S(−5 | −5) durch P(−2 | 4): a“.','Mehrschritt-Abbildungsfolge in Worten (spiegeln, stauchen, verschieben) nur teilweise',[],''),
('funktionen.transformation','punkte'): (I,'funktionen.exponential_log/punkte (33 von 36 wörtlich gleich; Gym 10, RS 10, IB 5)','„P(−1 | −4) liegt auf f. Wohin kommt P auf g(x) = 2·f(x − 1) + 5?“','nichts',['funktionen.exponential_log'],''),
('funktionen.folgen','explizit'): (T,'funktionen.reihen/arithmetisch (aₙ = a₁ + (n − 1)·d; IB 5); zahlen.rechengesetze/zahlenfolge (Kl. 5)','„Arithmetische Folge −2; 0; 2; … Berechne a₁₁“; „Ist 52 ein Glied der Folge 4, 10, 16, 22, …?“','allgemeine explizite Formeln (aₙ = 5n + 9, aₙ = 3n² + 2), Folgenglied aus Formel berechnen, „ab welchem n größer als 100?“',[],''),
('funktionen.folgen','rekursiv'): (I,'funktionen.reihen/rekursiv (36 von 36 wörtlich gleich; IB 5)','„a₁ = 4, aₙ₊₁ = aₙ − 4. Berechne a₄“; Fibonacci-artige Folge.','nichts',['funktionen.reihen'],''),
('funktionen.folgen','arithmetisch'): (I,'funktionen.reihen/arithmetisch (34 von 36 wörtlich gleich)','„Arithmetische Folge mit a₁ = 15 und a₃ = 23. Berechne d.“','nichts',['funktionen.reihen'],''),
('funktionen.folgen','geometrisch'): (I,'funktionen.reihen/geometrisch (34 von 35 wörtlich gleich)','„Geometrische Folge 5; 10; 20; 40; … Berechne a₇.“, Wertverlust 25 % pro Jahr.','nichts',['funktionen.reihen'],''),
('funktionen.folgen','erkennen'): (T,'funktionen.reihen/arithmetisch und /geometrisch; zahlen.rechengesetze/zahlenfolge (Muster fortsetzen, Regel nennen)','„Setze die Folge fort: 4, 9, 14, 19, …“, „Welche Regel gehört zu 5, 10, 20, 40, 80?“','Entscheidung „arithmetisch oder geometrisch?“ über Differenz/Quotient als Ziel; Suche nach „arithmetisch oder“ / „Art von Folge“ ohne Treffer',[],''),
('abbildungen.vektoren','vektor_bestimmen'): (A,'abbildungen.kongruenz/vektor_koordinaten (Gym 7, RS 6, IB 3)','Regel „Vektor von A nach B: Ende minus Anfang“; „A(2|1), B(7|4): wie viele Einheiten nach rechts?“','Vektor in Abhängigkeit von x (Stufe 3 des Entwurfs)',[],NEU),
('abbildungen.vektoren','bildpunkt'): (A,'abbildungen.kongruenz/verschiebung (26 Aufg., schon 22.11. freigegeben) und /vektor_koordinaten','„Verschiebe P(−7 | 3) mit v = (1 | −4)“, „A(3 | −1) mit (−5 | 4) verschoben: A′“.','nichts Wesentliches',[],''),
('abbildungen.vektoren','gegenvektor'): (I,'abbildungen.kongruenz/gegenvektor (30 von 40 wörtlich gleich)','„Gib den Gegenvektor zu v = (−6 | −9) an“, „Urpunkt aus Bildpunkt und v“.','nichts',['abbildungen.kongruenz'],''),
('abbildungen.vektoren','addition'): (A,'abbildungen.kongruenz/verketten (Verschiebungen hintereinander)','„Berechne v + w für v = (3 | −5), w = (−1 | 2)“; Fehlerbild „(4 + 5 | −2 + (−1))“.','Schreibweise AB + BC = AC mit Punkten',[],NEU),
('abbildungen.vektoren','punkt_berechnen'): (A,'abbildungen.kongruenz/vektor_koordinaten (4. Ecke Parallelogramm) und /mittelpunkt; abbildungen.determinanten2/parallelogramm','„ABCD Parallelogramm mit A(1|1), B(6|2), C(7|5): D“, „Mittelpunkt von [AB]“.','nichts Wesentliches',[],NEU),
('abbildungen.vektoren','eigenschaften'): (T,'abbildungen.kongruenz/eigenschaften (allgemein für Kongruenzabbildungen)','„Kongruenzabbildungen erhalten Längen und Winkel“.','Verschiebung speziell mit Vektorrechnung (A′B′ parallel und gleich lang zu AB zeigen)',['abbildungen.kongruenz'],''),
('finanzen.zinseszins','jahr'): (T,'bruch.prozent_grundwert/formel (Aufg. „Zinsen genau im 6. Jahr“); finanzen.zinsen/begriffe','„10 000 € zu 5 % Zinseszins: Zinsen im 6. Jahr“; „1 200 €: 24 € im 1. Jahr, 24,48 € im 2. Jahr“.','Jahr-für-Jahr-Tabelle als Einstieg („Zinsen werden mitverzinst“) und Vergleich mit einfachen Zinsen',[],''),
('finanzen.zinseszins','faktor'): (A,'bruch.prozent_grundwert/faktor; funktionen.exponential_log/faktor (Gym 10, RS 10, IB 5)','„Wertverlust 8 % pro Jahr: Wachstumsfaktor b?“, „Angebot A 4 % pro Jahr, B 2 % pro Halbjahr“.','Faktor über mehrere Jahre mit wechselnden Zinssätzen (Stufe 3 des Entwurfs)',['bruch.prozent_grundwert','funktionen.exponential_log'],''),
('finanzen.zinseszins','formel'): (I,'bruch.prozent_grundwert/formel (30 von 40 wörtlich gleich; Gym 7, RS 7, IB 3)','„2 500 € werden 5 Jahre mit 8 % Zinseszins angelegt: Endkapital (auf Cent)“.','nichts',['bruch.prozent_grundwert'],''),
('finanzen.zinseszins','rueck'): (T,'finanzen.zinsen/kapital und /zinssatz (1 Jahr); gleichungen.potenz/sachaufgabe (Zinssatz aus 2 Jahren, 11 Aufg.); bruch.prozent_grundwert/zurueck','„Nach einem Jahr mit 4 % sind 1 040 € da: wie viel eingezahlt?“, „1 000 € → 1 060,90 € in 2 Jahren: Zinssatz?“','Anfangskapital über mehrere Jahre (K₀ = Kₙ : qⁿ)',[],''),
('finanzen.zinseszins','vergleich'): (A,'gleichungen.exponential/wachstum (14 Aufg.: Verdopplung, Konto A gegen B); funktionen.exponential_log/faktor','„Konto A 5 000 € bei 2 %, Konto B 4 000 € bei 4 %: nach wie vielen Jahren ist B vorn?“, „Guthaben bei 5 % erstmals verdoppelt“.','nichts Wesentliches (Logarithmus dort erlaubt, im Entwurf nur Probieren)',[],''),
('funktionen.umkehr','umkehrbar'): (I,'funktionen.potenz/umkehrbar (Gym 9, RS 10, IB 4)','Gleiche Karte; „Ist f(x) = −x³ umkehrbar?“, Tabellenfrage.','nichts',['funktionen.potenz'],''),
('funktionen.umkehr','werte'): (T,'funktionen.potenz/linear und /quadratisch (f⁻¹(25), f⁻¹(x) bestimmen)','„f(x) = x², x ≥ 0: Berechne f⁻¹(25)“.','Werte der Umkehrfunktion aus Tabelle ablesen; „f(x) = f⁻¹(x)“ nur im Entwurf',[],''),
('funktionen.umkehr','linear'): (I,'funktionen.potenz/linear (35 von 40 wörtlich gleich)','„Bestimme die Umkehrfunktion von f(x) = 0,5x − 1“.','nichts',['funktionen.potenz'],''),
('funktionen.umkehr','quadratisch'): (I,'funktionen.potenz/quadratisch (32 von 35 wörtlich gleich)','„f(x) = (x + 2)² − 2, x ≥ −2: f⁻¹(79)“.','nichts',['funktionen.potenz'],''),
('funktionen.umkehr','exp_log'): (T,'funktionen.exponential_log/logfunktion (Log als Umkehr von bˣ, 12 Aufg.); gleichungen.exponential/logarithmus','„Welche Funktion ist die Umkehrfunktion von f(x) = 2^x + 1?“ (nur 1 Aufgabe); „Berechne log₂(16)“.','Umkehrfunktion von k·aˣ + c bestimmen und f⁻¹(68) berechnen als eigenes Ziel (RS 10 LB4 verlangt die Gleichung der Umkehrfunktion)',[],''),
('funktionen.umkehr','spiegeln'): (I,'funktionen.potenz/spiegeln (30 von 38 wörtlich gleich)','„P(7 | 1) an y = x gespiegelt: Bildpunkt“.','nichts',['funktionen.potenz'],''),
('funktionen.scharen','einsetzen'): (I,'funktionen.linear/einsetzen (35 von 39 wörtlich gleich; Gym 8, RS 8, IB 3)','„Schar y = k·x + 5, Gleichung für k = 4“.','nichts',['funktionen.linear'],''),
('funktionen.scharen','parallelenschar'): (T,'funktionen.linear/wirkung (parallel zu y = 5x + 2), /lage, /aufstellen (Gerade durch P parallel zu …)','„Für welches k ist die Gerade parallel zu y = 5x + 2?“, „Gib die Steigung einer zu y = 4x + 6 parallelen Geraden an“.','Das Schar-Ziel selbst: „Schar y = m·x + t mit festem m, t aus Punkt bestimmen“ (Entwurf: „y = −5x + t durch P(−1 | −1)“); RS M8 LB6 nennt „Parallelenscharen“ wörtlich',[],'Der Lehrplan-Abgleich vom 1.12. wertet RS M8 6.5 als „abgedeckt“ nur über diese Entwurfs-Etappe (78.parallelenschar)'),
('funktionen.scharen','bueschel'): (I,'funktionen.linear/bueschel (34 von 36 wörtlich gleich)','„Alle Geraden y = m·(x − 2) + 5 gehen durch Z: Gib Z an.“','nichts',['funktionen.linear'],''),
('funktionen.scharen','wirkung'): (I,'funktionen.linear/wirkung (35 von 36 wörtlich gleich)','„Für welches k ist die Gerade y = (k − 3)x + 1 parallel zur x-Achse?“','nichts',['funktionen.linear'],''),
('funktionen.scharen','loesung_parameter'): (I,'gleichungen.lgs2/loesung_parameter (33 von 37 wörtlich gleich; Gym 8, RS 9, IB 4)','„Für welches k haben die Geraden keinen Schnittpunkt?“','nichts',['gleichungen.lgs2'],''),
('funktionen.scharen','sachaufgabe'): (T,'funktionen.linear (aufstellen, deuten, schnittpunkte); gleichungen.formeln; terme.aufstellen/sachsituation (Tarife mit Grundgebühr)','„Handwerker: 30 € Anfahrt und 45 € pro Stunde, K(x)“; „Tarif A 9 € + 3 € je GB, B 14 € + 2 € je GB“.','Sachaufgaben mit Parameter m als Unbekannter („Für 150 kWh 64,50 €: berechne m“) ausdrücklich als Schar-Sprache',[],''),
('stochastik.bedingt','tafel'): (A,'stochastik.verknuepft/vierfeld, /tafel_wkeit, /bedingt (Gym 9, RS 9, IB 4)','„Tafel mit 200 Teilnehmenden: Wahrscheinlichkeit für B unter der Bedingung A (P_B(A))“.','nur die IB-Schreibweise P(A | B); Gast schreibt P_B(A)',[],''),
('stochastik.bedingt','formel'): (A,'stochastik.verknuepft/bedingt (P_B(A) = P(A ∩ B) : P(B))','Regel gleich, nur andere Schreibweise; „Berechne P_B(A) mit dem Baumdiagramm“.','Aufgaben mit P(nicht A | B)',[],''),
('stochastik.bedingt','baum'): (A,'stochastik.mehrstufig/ohne_zuruecklegen (Gym 10, RS 10, IB 4); /pfad_mult','„Urne 8 rote, 7 grüne: zwei Kugeln ohne Zurücklegen, P(rot, rot)“ – gleicher Aufgabentyp wie im Entwurf.','nichts Wesentliches',[],''),
('stochastik.bedingt','unabhaengig'): (I,'stochastik.mehrstufig/unabhaengig (alle 36 Fragen wörtlich gleich; 39 Treffer wegen Mehrfachzählung; Gym 10, RS 10, IB 4)','„A und B unabhängig, P(A) = 0,3, P(B) = 0,4: P(A ∩ B)“; Vierfeldertafel-Unabhängigkeit.','nichts',['stochastik.mehrstufig'],''),
('stochastik.bedingt','rueckschluss'): (I,'stochastik.verknuepft/rueckschluss (35 von 35 wörtlich gleich)','„Schnelltest erkennt 95 %, irrtümlich 20 %: 1 000 Pflanzen“.','nichts',['stochastik.verknuepft'],''),
('stochastik.bedingt','verstehen'): (T,'stochastik.verknuepft/bedingt (teilweise)','Nur allgemeine Aufgaben zu P_B(A).','P(A|B) gegen P(B|A) verwechseln, Bedingung hinter dem Strich erkennen (Entwurf: „90 % der Hundebesitzer gehen spazieren“); keine Treffer für diese Aufgabentypen',[],''),
('mengen.grundbegriffe','elemente'): (I,'stochastik.verknuepft/elemente (36 von 38 wörtlich gleich)','„A = Quadratzahlen bis 12: 3 □ A“.','nichts',['stochastik.verknuepft'],''),
('mengen.grundbegriffe','schnitt'): (I,'stochastik.verknuepft/schnitt (38 von 38 wörtlich gleich)','„A = Vielfache von 6 bis 24, B = Zahlen von 13 bis 24: Elemente von A ∩ B“.','nichts',['stochastik.verknuepft'],''),
('mengen.grundbegriffe','vereinigung'): (A,'stochastik.verknuepft/verknuepfen (∩ und, ∪ oder), /mengen_verstehen (A ∪ B), /additionssatz','„A = Vielfache von 4 bis 24, B = gerade Zahlen: Was ist A ∪ B?“, „n(A) = 9, n(B) = 13, n(A ∩ B) = 7: n(A ∪ B)“.','eigene Karte nur für ∪ ohne Wahrscheinlichkeit',[],''),
('mengen.grundbegriffe','venn'): (I,'stochastik.verknuepft/venn (alle Fragen wörtlich gleich; 60 Treffer wegen Mehrfachzählung)','„30 Kinder: 18 Fußball, 15 Schwimmen, 6 keines: wie viele beides?“','nichts',['stochastik.verknuepft'],''),
('mengen.grundbegriffe','verstehen'): (I,'stochastik.verknuepft/mengen_verstehen (33 von 38 wörtlich gleich)','„n(A) = 9, n(B) = 13, n(A ∩ B) = 7, Tom rechnet 22: stimmt das?“','nichts',['stochastik.verknuepft'],'Schlüssel „verstehen“ trifft 25 Themen (Zufall); der echte Treffer liegt unter „mengen_verstehen“'),
}
assert len(U) == 57 and set(U) == set(R), (len(U), set(R) ^ set(U))

# Themen: Klasse je Schulart, Lehrplanbelege, Vorschlag
T10 = collections.OrderedDict()
def th(s, **k): T10[s] = k
th('gleichungen.reinquadratisch', id=12, liste_klasse={}, datei_klasse={'rs_by':9}, lernbereich={'rs_by':'M9 1 Reelle Zahlen','ib_myp':'MYP 4'}, ib_kl9_aequiv='MYP 4 ≈ Kl. 9',
  gast=[('gleichungen.quadratisch','Gym 9, RS 9, IB 4'),('gleichungen.potenz','Gym 9, RS 10, IB 4'),('zahlen.wurzeln_basis','Gym 9, RS 9, IB 1'),('zahlen.reell','Gym 9, RS 9, IB 4')],
  rs='GESICHERT: RS Kl. 9, Lernbereich 1 „Reelle Zahlen“: „quadratische Gleichungen der Form x² = a“ lösen (Web-Abruf 5.12.2026 lehrplanplus.bayern.de/fachlehrplan/realschule/9/mathematik/wpfg1, nur Zusammenfassung des Abrufwerkzeugs; deckt sich mit punkte_rs.tsv RS M9 1.2). Das Wort „reinquadratisch“ steht nicht im Text.',
  gym='Wort „reinquadratisch“ nicht im Gym-9-Text (Web 5.12.); LB 2.1 verlangt quadratische Gleichungen zu lösen (Ausklammern, Lösungsformel). Kein eigener Beleg für x² = a.',
  ib='ANNAHME (Lehrwerk Haese H4 Kap. 20B, „üblich“; vorschlag-rsib.md 17.11.): Standard, MYP 4. IB-Guide ältere Ausgabe (japanische Fassung 2014/2017, S. 33): quadratische Gleichungen Standard und Extended, ohne Jahr. Das Jahr gibt der IB-Text nicht vor.',
  vorschlag='nichts nötig, vollständig abgedeckt – höchstens zwei Etappen (gerundet, klammer) in Gast gleichungen.quadratisch (Gym 9, RS 9, IB 4) ergänzen',
  grund='4 von 6 Etappen sind in gleichungen.quadratisch/potenz/wurzeln_basis schon enthalten; „gerundet“ und „klammer“ fehlen nur teilweise. Klassen des Gasts (RS 9, IB 4) passen zum Entwurf; trifft Gym 9, nicht Gym 5 oder 8.')
th('groessen.verhaeltnisse', id=27, liste_klasse={}, datei_klasse={'ib_myp':2}, lernbereich={'ib_myp':'MYP 2'}, ib_kl9_aequiv='MYP 2 ≈ Kl. 7',
  gast=[('bruch.brueche','Gym 6, RS 6, IB 1'),('groessen.proportional','Gym 5, RS 6, IB 2')],
  rs='KEIN eigener Beleg für Verhältnisse kürzen/aufteilen; RS M6 6.3 Dreisatz und Verhältnisgleichungen, RS M8 5.2 Verhältnisgleichungen, RS M9 2.7 Strecken im Verhältnis teilen (punkte_rs.tsv, gelesen). Verhältnis-Aufteilen von Größen steht dort nicht.',
  gym='KEIN Beleg in punkte_gym.tsv (nur Maßstab M5 4.1/5).',
  ib='ANNAHME (Lehrwerk Haese H2 Kap. 16, „üblich“; Framework „MYP 1–3“ laut vorschlag-rsib.md): Verhältnisse. Japanische Ausgabe 2014/2017 S. 31: Verhältnisse und Proportionen Standard und Extended, ohne Jahr; „Raten“ nicht als eigener Punkt.',
  vorschlag='eigener schlanker Flug mit den fehlenden Etappen (IB MYP 2, nur Etappen aufteilen und einheitsrate)',
  grund='Nur „aufteilen“ fehlt wirklich, „einheitsrate“ teilweise. Ein Beleg gibt es nur für IB. Eine Ergänzung im Gast groessen.proportional (Gym 5, RS 6, IB 2) träfe Gymnasiasten Kl. 5 ohne Lehrplanbeleg; bruch.brueche (Gym 6) ebenso. Ein eigener Flug nur mit ib_myp trifft weder Gym 5 noch Gym 8. Alternative, wenn kein eigener Flug gewünscht: in groessen.proportional ergänzen und Gym-Treffer in Kauf nehmen.')
th('funktionen.transformation', id=40, liste_klasse={}, datei_klasse={'rs_by':9}, lernbereich={'rs_by':'M9 7 Quadratische Funktionen und quadratische Gleichungen','ib_myp':'MYP 5'}, ib_kl9_aequiv='MYP 5 ≈ Kl. 10',
  gast=[('funktionen.quadratisch','Gym 9, RS 9, IB 4'),('funktionen.exponential_log','Gym 10, RS 10, IB 5')],
  rs='GESICHERT: RS Kl. 9 LB 7: Parabeln in Scheitelpunktsform, Bedeutung der Parameter; Verschiebung/Spiegelung werden nicht ausdrücklich genannt (Web 5.12.). RS Kl. 10 LB 2 (Abbildungen): Gleichungen von Graphen bestimmen, die durch Parallelverschiebung, zentrische Streckung oder Achsenspiegelung aus Potenz-, Exponential- und Logarithmusfunktionen entstehen (Web 5.12.).',
  gym='Gym 9 LB 2.1: Wirkung der Parameter d und e auf die Parabel (Web 5.12.); Gym 10 M10 3/5 Parameter bei trig. Funktionen (punkte_gym.tsv).',
  ib='ANNAHME (Haese H4 Kap. 21C, H5E Kap. 20E): Extended, MYP 5. Japanische Ausgabe 2014/2017 S. 33–34: Verschieben, Spiegeln, Strecken von Funktionen Standard; transformierte Log-/rationale/trig. Funktionen Extended; ohne Jahr.',
  vorschlag='Etappen in Gast-Flug funktionen.quadratisch ergänzen (nur strecken); sonst nichts nötig',
  grund='3 von 6 Etappen identisch (spiegeln, punkte) oder abgedeckt, 3 komprimiert in funktionen.quadratisch/parameter. Lernbereich passt (RS 9, IB 4). Trifft Gym 9, nicht Gym 5 oder 8.')
th('funktionen.folgen', id=41, liste_klasse={}, datei_klasse={'ib_myp':4}, lernbereich={'ib_myp':'MYP 5 (Widerspruch zur Datei: 4)'}, ib_kl9_aequiv='MYP 4 ≈ Kl. 9 (Datei) bzw. MYP 5 ≈ Kl. 10 (Lernbereich-Feld, Vorschlag 17.11.)',
  gast=[('funktionen.reihen','nur IB 5')],
  rs='KEIN Beleg: Folgen nicht in RS Kl. 10 LB 2–4 (Web 5.12.), nicht in punkte_rs.tsv.',
  gym='KEIN Beleg: Folgen kommen im Gym-Lehrplan Kl. 9 und 10 nicht vor (Web 5.12.; punkte_gym.tsv).',
  ib='ANNAHME: japanische Ausgabe 2014/2017: Zahlenfolgen (S. 31, 33) Standard und Extended; arithmetische und geometrische Reihen Extended (S. 34); ohne Jahr. Repo (Ausgabe 2020/21, vorschlag-rsib.md): Stufe in der Zusammenfassung unklar, „Annahme“, Jahr 4 oder 5.',
  vorschlag='Etappen in Gast-Flug funktionen.reihen ergänzen (explizit, erkennen); Folgen-Flug selbst bleibt Entwurf',
  grund='3 von 5 Etappen sind wörtlich in funktionen.reihen (nur IB 5). Dort Etappen explizit und erkennen ergänzen: trifft nur IB, kein Gymnasiast Kl. 5 oder 8. Klassenabweichung IB 4 (Entwurf) gegen IB 5 (Gast) klären.')
th('abbildungen.vektoren', id=48, liste_klasse={}, datei_klasse={'rs_by':7}, lernbereich={'rs_by':'M7 2 Parallelverschiebung'}, ib_kl9_aequiv='kein IB-Jahr',
  gast=[('abbildungen.kongruenz','Gym 7, RS 6, IB 3'),('abbildungen.determinanten2','nur RS 7')],
  rs='GESICHERT: RS Kl. 7 (Gruppe I) LB 2: Parallelverschiebung, Gegenvektor, Koordinaten von Vektoren und Punkten, Vektoraddition (punkte_rs.tsv RS M7 2.1–2.4, Abruf 1.12.; vorschlag-rsib.md). RS M8 2.5 Vektoren drehen. Nicht neu abgerufen am 5.12.',
  gym='Vektoren stehen nicht in punkte_gym.tsv (Gym 7: Abbilden im Koordinatensystem, M7 2.1/1 H).',
  ib='ANNAHME/kein IB im Feld: Repo (Ausgabe 2020/21): Vektoren Enrichment, „nicht im Framework“ (H5E Kap. 27). Japanische Ausgabe 2014/2017 S. 35: Vektoren Extended. Die beiden Ausgaben widersprechen sich. Kein ib_myp in Datei und Themenliste.',
  vorschlag='nichts nötig, vollständig abgedeckt (Gast abbildungen.kongruenz), Freigabe der am 2.12. ergänzten Gast-Etappen prüfen',
  grund='5 von 6 Etappen stecken im Gast (3 davon erst seit 2.12.). Klassenlage: Gast hat RS 6, Lehrplan RS 7 – Abweichung. Trifft Gym 7, nicht Gym 5 oder 8.')
th('finanzen.zinseszins', id=72, liste_klasse={}, datei_klasse={'zusatz':10}, lernbereich={'ib_myp':'MYP 4'}, ib_kl9_aequiv='MYP 4 ≈ Kl. 9 (Annahme)',
  gast=[('bruch.prozent_grundwert','Gym 7, RS 7, IB 3'),('funktionen.exponential_log','Gym 10, RS 10, IB 5'),('gleichungen.exponential','Gym 10, RS 10, IB 5'),('finanzen.zinsen','Gym 6, RS 7, IB 4')],
  rs='KEIN wörtlicher Beleg. RS Kl. 10 LB 4: exponentielle Wachstums- und Abklingprozesse mit Funktionsgleichungen beschreiben; Zinseszins nur als typisches Beispiel dafür, Querverweis Verbraucherbildung (Web 5.12., Zusammenfassung). RS M7 7.2 Zinsrechnung (einfach).',
  gym='KEIN wörtlicher Beleg: Gym 10 LB 1 Wachstum/Abklingen sinngemäß, Zinseszins nicht genannt (Web 5.12.). Gym M6 3/1 Zinsen (einfach).',
  ib='UNBELEGT (Annahme bestätigt als Annahme): „compound interest“ steht in der japanischen Ausgabe 2014/2017 nicht im Framework (Abruf 5.12.); Repo: „im Framework nicht ausdrücklich genannt“ (Haese H4 Kap. 11D–E). Geometrische Folgen: Standard/Extended je nach Ausgabe.',
  vorschlag='nichts nötig, vollständig abgedeckt (als Kür-/Zusatz-Flug lassen oder ruhen)',
  grund='1 identisch, 2 abgedeckt, 2 teilweise; Lehrplanbeleg fehlt in allen drei Schularten, daher kein Handlungsdruck. Falls gewünscht: jahr/rueck in funktionen.exponential_log (Gym 10, RS 10, IB 5) ergänzen – trifft nur Kl. 10.')
th('funktionen.umkehr', id=77, liste_klasse={}, datei_klasse={'rs_by':10,'ib_myp':4}, lernbereich={'rs_by':'M10 3 Potenzen und Potenzfunktionen','ib_myp':'MYP 5'}, ib_kl9_aequiv='MYP 4 ≈ Kl. 9 (Datei) bzw. MYP 5 ≈ Kl. 10 (Lernbereich-Feld)',
  gast=[('funktionen.potenz','Gym 9, RS 10, IB 4'),('funktionen.exponential_log','Gym 10, RS 10, IB 5')],
  rs='GESICHERT: RS Kl. 10 (Gruppe I) LB 3: Potenzfunktionen y = a(x + b)^c + d „einschließlich der Gleichung der Umkehrfunktion“; LB 4: Exponential- und Logarithmusfunktionen „einschließlich der Gleichung der Umkehrfunktion“; LB 2: Achsenspiegelung an Koordinatenachsen und den Winkelhalbierenden des I./III. Quadranten (= y = x) (Web 5.12., Zusammenfassung). Die Annahme „RS 10“ ist damit belegt.',
  gym='Umkehrfunktion kommt im Gym-Lehrplan Kl. 9 und 10 nicht vor (Web 5.12.).',
  ib='ANNAHME bleibt: Repo (Ausgabe 2020/21): Enrichment, „nicht im Framework“; japanische Ausgabe 2014/2017 S. 33: Umkehr- und verkettete Funktionen Extended. Jahr 4 (Datei) ist nicht belegt; Lehrwerk H5E → Jahr 5.',
  vorschlag='Etappen in Gast-Flug ergänzen: exp_log und werte in funktionen.exponential_log (RS 10)',
  grund='4 von 6 Etappen wörtlich in funktionen.potenz; exp_log (RS 10 LB 4 verlangt die Umkehrung) und werte teilweise. Gast exponential_log: Gym 10, RS 10, IB 5 – trifft nur Kl. 10.')
th('funktionen.scharen', id=78, liste_klasse={}, datei_klasse={'rs_by':8}, lernbereich={'rs_by':'M8 6 Funktionen'}, ib_kl9_aequiv='kein IB-Jahr',
  gast=[('funktionen.linear','Gym 8, RS 8, IB 3'),('gleichungen.lgs2','Gym 8, RS 9, IB 4')],
  rs='GESICHERT (Teil): RS Kl. 8 LB 6, Punkt 5: Funktionsgleichungen aus zwei Bestimmungsstücken, Steigungen paralleler/orthogonaler Geraden und „Parallelenscharen“ untersuchen (Web 5.12.). Das Wort „Geradenbüschel“ steht nicht im Text; „Parameter“ nur für m und t. NICHT BELEGT: Geradenbüschel, vom Parameter abhängige Lösungen (Annahme der Datei). Parabelscharen: RS Kl. 9 LB 7 mit Trägergraph der Scheitelpunkte (Web 5.12.).',
  gym='KEIN Beleg für Scharen (Gym 8 M8 2/1: Parameter m, t ablesen).',
  ib='KEIN Beleg (vorschlag-rsib.md: „kein Beleg für IB gefunden“); in der japanischen Ausgabe nicht gezielt geprüft.',
  vorschlag='Etappen in Gast-Flug funktionen.linear ergänzen (parallelenschar, danach sachaufgabe)',
  grund='4 von 6 Etappen wörtlich in funktionen.linear/lgs2. Die Lehrplanstelle „Parallelenscharen“ (RS 8) ist mit freigegebenen Etappen nur indirekt gedeckt – die Entwurfs-Etappe parallelenschar ist die einzige, die das Wort trägt. Gast funktionen.linear: Gym 8, RS 8, IB 3 – trifft Gymnasiasten Kl. 8 (dort kein Lehrplanbeleg, aber sie sehen die Schar-Etappen heute schon).')
th('stochastik.bedingt', id=82, liste_klasse={}, datei_klasse={'ib_myp':4}, lernbereich={'ib_myp':'MYP 5 (Widerspruch zur Datei: 4)'}, ib_kl9_aequiv='MYP 4 ≈ Kl. 9 (Datei) bzw. MYP 5 ≈ Kl. 10 (Lernbereich-Feld, Vorschlag 17.11.)',
  gast=[('stochastik.verknuepft','Gym 9, RS 9, IB 4'),('stochastik.mehrstufig','Gym 10, RS 10, IB 4')],
  rs='KEIN Beleg: RS M8 7.1 nur Baum und Vierfeldertafel darstellen (punkte_rs.tsv).',
  gym='KEIN wörtlicher Beleg: Gym 9 LB 3: Vierfeldertafeln, Mengendiagramme, Additionssatz; „bedingte Wahrscheinlichkeit“ fehlt; Gym 10 LB 2: Baumdiagramme, Pfadregeln (Web 5.12.). Notiz im Repo (postfach/durchsicht-kl9.md): bedingte Wahrscheinlichkeit erst in der Oberstufe – hier nicht neu geprüft.',
  ib='ANNAHME teils belegt: japanische Ausgabe 2014/2017 S. 37: bedingte Wahrscheinlichkeit Extended; unabhängige Ereignisse Standard und Extended; ohne Jahr. Repo (2020/21): Extended; Lehrwerk H5E Kap. 17H → Jahr 5.',
  vorschlag='nichts nötig, vollständig abgedeckt (Etappe verstehen höchstens in stochastik.verknuepft nachziehen, nur IB)',
  grund='5 von 6 Etappen abgedeckt oder identisch; verstehen (P(A|B) gegen P(B|A)) teilweise. Gym/RS-Lehrplan verlangt das Thema nicht, daher kein Anlass, Gymnasiasten Kl. 9 mehr zuzumuten.')
th('mengen.grundbegriffe', id=83, liste_klasse={}, datei_klasse={'ib_myp':1}, lernbereich={'ib_myp':'MYP 3 (Widerspruch zur Datei: 1)'}, ib_kl9_aequiv='MYP 1 ≈ Kl. 6 (Datei) bzw. MYP 3 ≈ Kl. 8 (Lernbereich-Feld, Vorschlag 17.11.)',
  gast=[('stochastik.verknuepft','Gym 9, RS 9, IB 4')],
  rs='KEIN Beleg für Mengenlehre (RS M7 6.3 betrifft Intervall-/Mengenschreibweise bei Ungleichungen).',
  gym='GESICHERT (Teil): Gym Kl. 9 LB 3: Mengendiagramme sowie Schnitt- und Vereinigungsmengen (Web 5.12.; punkte_gym.tsv M9 3/1). Gym 10: Mengen nicht.',
  ib='ANNAHME: japanische Ausgabe 2014/2017 S. 31, 37: Mengen und Venn-Diagramme Standard und Extended; ohne Jahr. Repo (2020/21): Extended; Lehrwerk Jahr 3 – Widerspruch zu Jahr 1 der Datei.',
  vorschlag='nichts nötig, vollständig abgedeckt (Gast stochastik.verknuepft)',
  grund='5 von 5 Etappen identisch oder abgedeckt. Gast stochastik.verknuepft hat Gym 9, RS 9, IB 4; ein IB-Kind im Jahr 1 (Kl. 6) sähe die Mengenkarten nur, wenn der Flug dort steht – Klassenlage prüfen.')

OUT = {'stand':'2026-12-05','hinweis':'gesichert = gelesen/gezählt; Urteil = Einschätzung nach Lesen der Kandidaten; annahme/nicht geprüft getrennt ausgewiesen','etappen':[],'themen':{}}
cnt = collections.Counter(); cnt_t = collections.defaultdict(collections.Counter)
for (s, l), (u, wo, beleg, fehlt, echt, hint) in U.items():
    r = R[(s, l)]
    nex = sum(h['n'] for h in r['exakt_gleiche_fragen'])
    OUT['etappen'].append({'thema':s,'etappe':l,'titel':r['titel'],'n_aufgaben':r['n_aufgaben'],'urteil':u,'wo':wo,'beleg':beleg,'fehlt':fehlt,
        'wortgleiche_fragen_gesamt':nex,'wortgleich_nach_etappe':[[h['thema'],h['etappe'],h['n']] for h in r['exakt_gleiche_fragen']],
        'schluessel_treffer':r['schluessel_in_frei'],'schluessel_treffer_echt':echt,'hinweis':hint})
    cnt[u] += 1; cnt_t[s][u] += 1
for s, k in T10.items():
    OUT['themen'][s] = dict(k, urteile=dict(cnt_t[s]))
    OUT['themen'][s]['gast'] = [list(g) for g in k['gast']]
OUT['zaehlung'] = dict(cnt)
# Schluesselvergleich-Bewertung
mit_key = [e for e in OUT['etappen'] if e['schluessel_treffer']]
echt_key = [e for e in mit_key if e['schluessel_treffer_echt']]
ohne_key_aber_da = [e for e in OUT['etappen'] if not e['schluessel_treffer'] and e['urteil'] in (I, A)]
OUT['schluesselvergleich'] = {'mit_schluessel_treffer':len(mit_key),'davon_echt_inhaltlich_gleich':len(echt_key),'nur_zufall':len(mit_key)-len(echt_key),
  'ohne_schluessel_treffer_aber_inhaltlich_vorhanden':len(ohne_key_aber_da),
  'zufallstreffer':[f"{e['thema']}/{e['etappe']}" for e in mit_key if not e['schluessel_treffer_echt']],
  'ohne_treffer_aber_vorhanden':[f"{e['thema']}/{e['etappe']} ({e['urteil']})" for e in ohne_key_aber_da]}
json.dump(OUT, open(os.path.join(ROOT,'plan','entwurf-fluege-abgleich.json'),'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print(dict(cnt)); print(json.dumps(OUT['schluesselvergleich'],ensure_ascii=False)[:1500])
for s in T10: print(s, dict(cnt_t[s]))


# ---------------- Markdown ----------------
def esc(t): return str(t).replace('|','\\|').replace('\n',' ')
L = []
a = L.append
sv = OUT['schluesselvergleich']
a('# Entwurfs-Flüge: Tiefenabgleich gegen freigegebene Flüge (Stand 5.12.2026)')
a('')
a('Reine Lese- und Vergleichsarbeit, keine Aufgaben und kein App-Code geändert. Rohdaten: `entwurf-fluege-abgleich.json` (Urteile) und `entwurf-fluege-abgleich-roh.json` (Zählung); Skripte `tools/entwurf_abgleich.py` und `tools/entwurf_abgleich_urteile.py`.')
a('')
a('## Zusammenfassung in 10 Zeilen')
a('')
a(f"1. GEZÄHLT: 57 Entwurfs-Etappen in 10 Flügen gegen 87 freigegebene Themen mit Aufgaben (alle Themen-Dateien ausser den zehn). 25 Etappen haben wörtlich gleiche Aufgaben in freigegebenen Flügen, 30 haben gleiche Aufgabenmuster (Zahlen maskiert).")
a(f"2. URTEIL (nach Lesen der Kandidaten): {cnt[I]} identisch vorhanden, {cnt[A]} inhaltlich abgedeckt, {cnt[T]} teilweise, {cnt[F]} fehlt. Also {cnt[I]+cnt[A]} von 57 (74 %) sind schon da.")
a('3. WIRKLICH FEHLT nur eine Etappe vollständig: `groessen.verhaeltnisse/aufteilen` (Gesamtmenge im Verhältnis aufteilen). Kein Treffer im ganzen Bestand.')
a('4. TEILWEISE (Rest fehlt): reinquadratisch/gerundet, reinquadratisch/klammer, verhaeltnisse/einheitsrate, transformation/strecken, folgen/explizit, folgen/erkennen, vektoren/eigenschaften, zinseszins/jahr, zinseszins/rueck, umkehr/werte, umkehr/exp_log, scharen/parallelenschar, scharen/sachaufgabe, bedingt/verstehen.')
a(f"5. DIE 19 „FEHLENDEN“ AUS DEM SCHLÜSSELVERGLEICH: nur 1 fehlt, 8 teilweise, 10 sind inhaltlich da (siehe Abschnitt 1). Der Schlüsselvergleich war nach beiden Seiten falsch: von 38 Schlüssel-Treffern sind {sv['nur_zufall']} Zufall (gleicher Name, anderer Inhalt), und {sv['ohne_schluessel_treffer_aber_inhaltlich_vorhanden']} Etappen ohne Treffer sind unter anderem Namen vorhanden.")
a('6. URSACHE: Die freigegebenen Gast-Flüge enthalten viele Etappen der Entwürfe fast oder ganz unverändert (z. B. stochastik.verknuepft = alle Mengen-Etappen; funktionen.reihen = Folgen; funktionen.potenz = Umkehr). Wer die Entwürfe freigibt, doppelt diese Karten.')
a('7. ACHTUNG DB-STAND: 4 Urteile „abgedeckt“ (verhaeltnisse/proportion, vektoren/vektor_bestimmen, addition, punkt_berechnen) stützen sich auf Gast-Etappen, die erst am 2.12.2026 in die Dateien kamen (abbildungen.kongruenz: vektor_koordinaten, verketten, mittelpunkt; groessen.proportional: verhaeltnis). Der DB-Stand vom 22.11. kennt sie nicht; ob sie freigegeben sind, ist NICHT GEPRÜFT.')
a('8. KLASSEN: In `themenliste.json` haben alle zehn `klasse: {}` (in keinem Plan); nur die Dateien tragen Klassen (RS 7/8/9/9/10, IB 1/2/4/4/4, Zusatz 10). Vier Themen widersprechen sich zwischen Datei und Lernbereich-Feld (IB-Jahr). IB-Umrechnung im Projekt: MYP-Jahr n ≈ Klasse n + 5.')
a('9. LEHRPLAN: RS belegt für Vektoren (Kl. 7), reinquadratisch (Kl. 9), Umkehr (Kl. 10), Transformation (Kl. 9/10), Parallelenscharen (Kl. 8). KEIN Beleg in RS und Gym für Folgen, Zinseszins, bedingte Wahrscheinlichkeit, Verhältnisse aufteilen. Die Annahmen Scharen RS 8 (Geradenbüschel, Lösungen vom Parameter) und Zinseszins IB bleiben unbelegt; Umkehr RS 10 ist belegt, IB nur als Extended/Enrichment ohne Jahr.')
a('10. GYM KL. 5 UND 8: Nur wenn Etappen in groessen.proportional (Gym 5) bzw. funktionen.linear (Gym 8) ergänzt werden, trifft es Gymnasiasten dieser Klassen. Empfehlung steht je Thema in Abschnitt 5.')
a('')
a('Legende: GESICHERT = im Repo gelesen oder gezählt; ANNAHME = Einschätzung oder Lehrwerk-Zuordnung; NICHT GEPRÜFT = ausdrücklich offen. Jedes Urteil in Abschnitt 2 ist eine Einschätzung nach dem Lesen der Kandidaten; die Zahlen daneben sind gezählt.')
a('')
a('## 1. Schlüsselvergleich: Wie gut war er?')
a('')
a(f"- GEZÄHLT: 38 von 57 Etappen haben einen gleichnamigen Etappen-Schlüssel (`lernziel`) in einem freigegebenen Thema; 19 haben keinen. Reproduziert mit `tools/entwurf_abgleich.py` (gleiche Zahlen wie in der Aufgabenstellung).")
a(f"- URTEIL: Von den 38 Treffern sind {sv['davon_echt_inhaltlich_gleich']} echt (gleiche Karte), {sv['nur_zufall']} Zufall: " + ', '.join(sv['zufallstreffer']) + '.')
a('- Die Namen `verstehen`, `sachaufgabe`, `umformen`, `formel`, `tafel` treffen viele Themen, ohne gleich zu sein (z. B. `verstehen` trifft 25 Themen).')
a(f"- Von den 19 Etappen ohne Schlüssel-Treffer sind {len([e for e in OUT['etappen'] if not e['schluessel_treffer'] and e['urteil'] in (I,A)])} inhaltlich abgedeckt (Namen weichen ab): " + ', '.join(sv['ohne_treffer_aber_vorhanden']) + '.')
a('')
a('Die 19 aus der Aufgabenstellung, neu eingestuft:')
a('')
a('| Etappe | Urteil | wo (Kurz) |')
a('|---|---|---|')
for k in ['stochastik.bedingt/baum','funktionen.folgen/explizit','funktionen.transformation/kombiniert','funktionen.transformation/nach_oben','funktionen.transformation/nach_rechts','mengen.grundbegriffe/vereinigung','funktionen.scharen/parallelenschar','gleichungen.reinquadratisch/gerundet','gleichungen.reinquadratisch/grundform','gleichungen.reinquadratisch/klammer','funktionen.umkehr/exp_log','abbildungen.vektoren/punkt_berechnen','abbildungen.vektoren/vektor_bestimmen','groessen.verhaeltnisse/aufteilen','groessen.verhaeltnisse/einheitsrate','groessen.verhaeltnisse/proportion','finanzen.zinseszins/jahr','finanzen.zinseszins/rueck','finanzen.zinseszins/vergleich']:
    e = [x for x in OUT['etappen'] if f"{x['thema']}/{x['etappe']}" == k][0]
    a(f"| `{k}` | {e['urteil']} | {esc(e['wo'][:110])} |")
a('')
a('## 2. Ergebnis je Thema und Etappe')
a('')
a('Spalten: Urteil | wo (Thema/Etappe, Klassen des Gast-Flugs) | Beleg (Beispielaufgaben sinngemäß, gelesen) | was fehlt | Wortgleiche Aufgaben (gezählt, Treffer inkl. Mehrfachzählung durch gleiche Frage in mehreren Phasen) | Hinweis.')
for s, k in T10.items():
    c = cnt_t[s]
    a('')
    a(f"### {s} (thema_id {k['id']}) – {', '.join(f'{v} {u}' for u,v in c.items())}")
    a('')
    a('| Etappe | Aufg. | Urteil | wo | Beleg | fehlt | wortgleich | Hinweis |')
    a('|---|---|---|---|---|---|---|---|')
    for e in [x for x in OUT['etappen'] if x['thema']==s]:
        wg = ', '.join(f"{t}/{l}: {n}" for t,l,n in e['wortgleich_nach_etappe']) or '0'
        a(f"| `{e['etappe']}` {esc(e['titel'])} | {e['n_aufgaben']} | **{e['urteil']}** | {esc(e['wo'])} | {esc(e['beleg'])} | {esc(e['fehlt'])} | {esc(wg)} | {esc(e['hinweis'])} |")
a('')
a('## 3. Klassenstufe und Zuordnung (Teil B)')
a('')
a('### IB: Umrechnung MYP-Jahr in Klasse (GESICHERT, aus dem Repo)')
a('')
a('- `lernen.js` Zeilen 1275–1283: `kl: (n) => n + 5`; Kommentar „IB einheitlich: MYP-Jahr n ≈ Klasse n + 5, also MYP-Jahr = Klasse − 5 (MYP-Jahr 1–5 entspricht etwa Klasse 6–10)“; unter Klasse 6 „noch kein MYP-Jahr“ (Zeile 1283: `Math.max(0, klasse − 5)`).')
a('- `inhalte/AUFTRAEGE.md` Zeile 1739: „IB: einheitlich MYP-Jahr = Klasse − 5 (seit 0.78.0)“; Zeilen 525 und 1344: „MYP 1 ≈ Klasse 6, MYP 4 ≈ Klasse 9“. `lernen.js` Zeile 6568 zeigt den Hinweis im Lehrer-Bereich.')
a('- Also: MYP 1 = Kl. 6, MYP 2 = Kl. 7, MYP 3 = Kl. 8, MYP 4 = Kl. 9, MYP 5 = Kl. 10. Das ist eine Altersnäherung des Projekts, keine Vorgabe des IB (der Guide legt kein Jahr fest, vorschlag-rsib.md).')
a('')
a('### Die zehn Themen')
a('')
a('| Thema | `themenliste.json` klasse | Datei `klasse` | Lernbereich-Feld (Liste) | IB als Klasse | Gym-Plan (gym_by) |')
a('|---|---|---|---|---|---|')
for s, k in T10.items():
    a(f"| `{s}` | {k['liste_klasse'] or '{} (in keinem Plan)'} | {k['datei_klasse']} | {esc(', '.join(f'{x}: {y}' for x,y in k['lernbereich'].items()))} | {k['ib_kl9_aequiv']} | keiner (kein gym_by) |")
a('')
a('- GESICHERT: Alle zehn haben in `themenliste.json` `klasse: {}` und `reihenfolge: {}`; keines hat `gym_by`. Die Klassen stehen nur in den Themen-Dateien. Widersprüche Datei gegen Lernbereich-Feld: folgen (4 gegen MYP 5), umkehr (4 gegen MYP 5), bedingt (4 gegen MYP 5), mengen (1 gegen MYP 3). `pruefung/klassen/vorschlag-rsib.md` (17.11., ANNAHME) schlug 4→5 und 1→3 vor; übernommen ist nichts.')
a('')
a('### Gast-Flüge, in denen der Inhalt schon steckt (aus `themenliste.json`, GESICHERT)')
a('')
a('| Entwurf | Gast-Flug (Klassen laut Liste) |')
a('|---|---|')
for s, k in T10.items():
    a(f"| `{s}` | " + '; '.join(f"`{g}` ({kl})" for g,kl in k['gast']) + ' |')
a('')
a('- Alle genannten Gäste mit `Gym n` stehen im Gymnasium-Plan in dieser Klasse; `funktionen.reihen` und `abbildungen.determinanten2` haben kein gym_by.')
a('- Auffällig (GESICHERT): `abbildungen.kongruenz` steht mit RS 6, Gym 7, IB 3; der Lehrplan belegt Parallelverschiebung/Vektoren erst in RS 7 (Entwurf: RS 7). `stochastik.verknuepft` steht mit Gym 9, RS 9, IB 4, die Mengen-Etappen dort liegen damit für IB in Kl. 9 und nicht in Jahr 1 (Kl. 6) wie in der Datei des Entwurfs.')
a('')
a('### Hintergrundfrage: Träfen zusätzliche Etappen in den Gast-Flügen Gymnasiasten der Klassen 5 und 8?')
a('')
a('| Zu ergänzende Etappe | möglicher Gast-Flug | Gym | RS | IB | Trifft Gym 5? | Trifft Gym 8? |')
a('|---|---|---|---|---|---|---|')
for etap, g, gy, rs, ib, g5, g8 in [
 ('verhaeltnisse/aufteilen, einheitsrate','groessen.proportional','5','6','2','JA','nein'),
 ('verhaeltnisse/aufteilen (Alternative)','bruch.brueche','6','6','1','nein (Kl. 6)','nein'),
 ('scharen/parallelenschar, sachaufgabe','funktionen.linear','8','8','3','nein','JA'),
 ('reinquadratisch/gerundet, klammer','gleichungen.quadratisch','9','9','4','nein','nein'),
 ('transformation/strecken','funktionen.quadratisch','9','9','4','nein','nein'),
 ('folgen/explizit, erkennen','funktionen.reihen','–','–','5','nein','nein'),
 ('umkehr/exp_log, werte','funktionen.exponential_log','10','10','5','nein','nein'),
 ('zinseszins/jahr, rueck (optional)','funktionen.exponential_log','10','10','5','nein','nein'),
 ('vektoren/eigenschaften (optional)','abbildungen.kongruenz','7','6','3','nein','nein'),
 ('bedingt/verstehen (optional)','stochastik.verknuepft','9','9','4','nein','nein')]:
    a(f"| {etap} | `{g}` | {gy} | {rs} | {ib} | {g5} | {g8} |")
a('')
a('- URTEIL: Nur zwei Ergänzungen berühren die Klassen 5 oder 8 am Gymnasium: Verhältnisse in `groessen.proportional` (Gym 5; im Lehrplan kein Beleg für „aufteilen“, vorschlag-rsib.md: Dreisatz allein RS M5 LB 4, Proportionalität RS 6) und Scharen in `funktionen.linear` (Gym 8; dort sind die Schar-Etappen einsetzen, bueschel, wirkung schon seit dem 22.11. freigegeben). Alle anderen betreffen Kl. 9/10 oder nur IB.')
a('')
a('## 4. Steht es im Lehrplan? (Teil C)')
a('')
a('Quellenlage: In der Ablage (`inhalte/recherche/lehrplan-2026-12/`, `inhalte/pruefung/klassen/vorschlag-rsib.md`) liegen keine amtlichen Texte im Wortlaut, nur Auswertungen (Zusammenfassungen eines Abrufwerkzeugs, Stand 1.12.). Am 5.12.2026 wurden die RS-Seiten Kl. 8, 9, 10 (Gruppe I) und Gym Kl. 9, 10 erneut abgerufen (Adresse `https://www.lehrplanplus.bayern.de/fachlehrplan/realschule/{8|9|10}/mathematik/wpfg1` bzw. `.../gymnasium/{9|10}/mathematik`); auch diese Antworten sind Zusammenfassungen, kein Originalwortlaut. IB: `https://www.ibo.org/contentassets/93f68f8b322141c9b113fb3e3fe11659/myp/myp-mathematics-guide-jp.pdf` (japanische Fassung des Guides, Ausgabe 2014, rev. 2017, Framework mit Standard/Extended, ohne Jahre). Das Repo stützt sich auf die Ausgabe 2020/21 (Zweige „Numerical and abstract reasoning“ usw.); beide Ausgaben widersprechen sich bei Vektoren und Umkehrfunktionen (siehe unten). NICHT GEPRÜFT: die englische Ausgabe 2020/21 selbst (nicht frei abrufbar gefunden).')
a('')
for s, k in T10.items():
    a(f"### {s}")
    a('')
    a(f"- **RS Bayern:** {k['rs']}")
    a(f"- **Gymnasium Bayern:** {k['gym']}")
    a(f"- **IB MYP:** {k['ib']}")
    a('')
a('### Die drei markierten Annahmen')
a('')
a('| Annahme | Ergebnis |')
a('|---|---|')
a('| Zinseszins IB („im Framework nicht ausdrücklich genannt, geometrische Folgen Standard“) | BESTÄTIGT als unbelegt: „compound interest“ fehlt im Framework der japanischen Ausgabe 2014/2017. Arithmetische/geometrische Reihen sind dort Extended, Zahlenfolgen Standard und Extended. Zinseszins bleibt Annahme; auch RS und Gym nennen ihn nicht wörtlich. |')
a('| Scharen RS 8 (Parallelenschar, Geradenbüschel, vom Parameter abhängige Lösungen) | TEILWEISE belegt: „Parallelenscharen“ steht wörtlich in RS 8 LB 6. Geradenbüschel und parameterabhängige Lösungen stehen NICHT im Text (Web 5.12.). Parabelscharen mit Trägergraph stehen in RS 9 LB 7. Gym und IB: kein Beleg. |')
a('| Umkehr IB (Jahr 4) | RS 10 belegt (LB 3 und 4, Umkehrfunktion). IB: Extended (Ausgabe 2014/17) bzw. Enrichment (Repo, Ausgabe 2020/21); Jahr 4 nicht belegt, Lehrwerk legt Jahr 5 nahe. |')
a('')
a('## 5. Vorschlag je Thema')
a('')
a('| Thema | Vorschlag | Begründung |')
a('|---|---|---|')
for s, k in T10.items():
    a(f"| `{s}` | {k['vorschlag']} | {esc(k['grund'])} |")
a('')
a('Zusammen: Ein eigener schlanker Flug (verhaeltnisse mit 2 Etappen), vier Ergänzungen in Gast-Flügen (funktionen.quadratisch, funktionen.reihen, funktionen.exponential_log, funktionen.linear), fünf Entwürfe ohne Nachbesserung (reinquadratisch, optional zwei Etappen; vektoren; zinseszins; bedingt; mengen). Entscheidung liegt beim Nutzer.')
a('')
a('## 6. Überraschungen und Grenzen')
a('')
a('- Der Lehrplan-Abgleich vom 1.12. (`punkte_rs.tsv`) wertet RS M8 6.5 „Parallelenscharen“, RS M10 2.3 (Graphen verschieben) und RS M10 3.3/4.2 (Umkehrfunktion) als „abgedeckt“ auch durch Entwurfs-Etappen (78, 40, 77). Bleiben die Entwürfe unfreigegeben, sind diese Punkte nur durch die Gast-Etappen gedeckt (Umkehr: ja, funktionen.potenz; Parallelenschar: nur indirekt).')
a('- `fehlt-wirklich.md` Nr. 1 und 3 (Streckenmittelpunkt, Verschiebungen verketten) sind seit 2.12. in `abbildungen.kongruenz` (mittelpunkt, verketten) in der Datei; Freigabestatus NICHT GEPRÜFT.')
a('- Bei freigegebenen Themen weichen Etappen-Schlüssel (`lernziel`) und Aufgaben-Schlüssel (`l` gegen `t`) oft ab (z. B. groessen.proportional: Etappe `einheit` hat Aufgaben unter `l: einheit`, `t: dreisatz`). Der Abgleich nutzt `l` (Etappe).')
a('- NICHT GEPRÜFT: Datenbank (kein Zugriff erlaubt), also ob einzelne Etappen der Gast-Flüge freigegeben sind und ob die Entwürfe in der DB denselben Stand wie die Dateien haben; Gruppe II/III der Realschule; Gym 5–8 und 10-Details über die in der Tabelle genannten Seiten hinaus; IB-Guide 2020/21 im Original; die Klassen der Kinder-Pläne.')
a('- Aufgaben „abgedeckt“ heißt: gleicher Aufgabentyp und gleiche Regel gelesen, nicht jede Aufgabe verglichen. Die Stichproben je Stufe 1–3 wurden gelesen, die Suche nach fehlenden Typen lief als Textsuche über alle 97 Dateien.')
open(os.path.join(ROOT,'plan','entwurf-fluege-abgleich.md'),'w',encoding='utf-8').write('\n'.join(L)+'\n')
print('md', len(L))
