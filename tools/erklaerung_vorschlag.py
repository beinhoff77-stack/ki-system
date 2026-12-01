#!/usr/bin/env python3
"""Vorschlag für Erklärungs-Ergänzungen (Auftrag EE1). Liest nur; ändert KEINE Themen-Datei.

Aufruf:  python3 -I tools/erklaerung_vorschlag.py [--pruefen]
         -> inhalte/plan/erklaerung-ergaenzungen-vorschlag.json und .md (mit --pruefen: nur prüfen, ob beide auf dem Stand sind)

Quellen
  * inhalte/aufgabenpruefung/lesung/*.json: alle Einträge mit Ergebnis grenzfall/mangel und Kategorie a, b, c, d oder j oder einem Vorschlag
    „Erklärung ergänzen“ (Kategorien der Lesung: a Buchstabe/Größe nicht erklärt, b Wort/Zeichen/Einheit nicht erklärt, c Form anders als die Karte,
    d überladen, j Stoff einer späteren Etappe; dazu e, f, g, h, i, k als Nebenbefunde).
  * Erklärungs-Befunde aus bestand-berichtigung-4 (umdrehen: „aus > wird <“) und bestand-berichtigung-6 (README).
Je Etappe (Thema + Lernkarte) EINE Ergänzung (Wörterbucheintrag, ein Satz in Regel/Schritte oder Merke); zweite Fassung: zwei Wörterbucheinträge, wo zwei
Wörter fehlen (Entscheidung Projektleiter); Physikformeln in den Aufgabentext, nicht ins Wörterbuch (Entscheidung Nutzer). Jeder Lesungs-Eintrag der Auswahl steht genau
einmal: erledigt (die Ergänzung behebt den Befund), teilweise (Ergänzung hilft, ein Rest braucht eine Einzelkorrektur) oder einzeln (über die Erklärung
nicht lösbar; Grund). Rangfolge: Themen der Lesung Klasse 5 (Kind 1), dann Klasse 8 (Kind 2), dann übrige Themen; innerhalb nach Zahl der betroffenen
Aufgaben (Vorlagen mit ihren Geschwistern).
„im_bestand“: freigegebene Aufgaben des Registers (tools/aufgaben_register.py) in dieser Etappe, deren Text, Optionen, Tipp oder Einheit (bei mit_weg auch
der Lösungsweg) das Suchmuster enthalten –
so viele Aufgaben stützt die Ergänzung zusätzlich (auch die, die die Lesung als ok führt).
"""
import glob
import json
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
LESUNG = WURZEL / 'inhalte/aufgabenpruefung/lesung'
ZIEL = WURZEL / 'inhalte/plan/erklaerung-ergaenzungen-vorschlag'
STAND = '2026-12-02'
FASSUNG = 2

FE = ['FE', 'Flächeneinheiten: So viele Kästchen-Quadrate (1 mal 1) groß ist die Fläche.']
QUADRANT = ['1. bis 4. Feld', 'die vier Felder (Quadranten) des Koordinatensystems, gegen den Uhrzeigersinn gezählt: 1. rechts oben, 2. links oben, '
                              '3. links unten, 4. rechts unten']
TABELLE = ['=120/A2', 'eine Formel in der Tabellenkalkulation: Die Zelle rechnet 120 geteilt durch die Zahl, die in Zelle A2 steht']
QUERSUMME = ['Quersumme', 'alle Ziffern einer Zahl zusammengezählt: 352 hat die Quersumme 3 + 5 + 2 = 10']

# ort: woerter (neues Paar) | woerter_ersetzen (Paar mit demselben Wort ersetzen) | regel (Satz anhängen) | schritte (Schritt anhängen) | merke (Thema)
# erledigt / teilweise {schluessel: Rest} / einzeln {schluessel: Grund}
VORSCHLAEGE = [
    # ------------------------------------------------------------------ Klasse 5
    dict(thema='groessen.einheiten', etappe='masse', ort='woerter', neu=['mg', 'Milligramm: 1 g = 1 000 mg. So wiegt man sehr Leichtes, etwa eine Tablette.'],
         fehlt='Einheit mg (Milligramm) – die Einheitentafel der Karte endet bei g', such=r'\bmg\b',
         erledigt=['T:groessen.einheiten#90'],
         teilweise={'T:groessen.einheiten#103': 'Ergebnis 4,5 g ist eine Dezimalzahl vor der Etappe Kommaschreibweise: Zahlen so wählen, dass eine ganze Zahl herauskommt'},
         einzeln={'T:groessen.einheiten#94': 'Option 2,08 kg verlangt die Kommaschreibweise (spätere Etappe): Option in diese Etappe verschieben bzw. ersetzen',
                  'T:groessen.einheiten#106': 'Rechnen mit 2,75 kg verlangt die Kommaschreibweise (spätere Etappe): Aufgabe verschieben'}),
    dict(thema='groessen.einheiten', etappe='massstab', ort='woerter', neu=['Grundriss', 'die Zeichnung eines Zimmers oder Hauses von oben, wie ein Bauplan'],
         fehlt='Wort Grundriss', such=r'Grundriss',
         erledigt=['T:groessen.einheiten#262'],
         einzeln={'X:5-oase:b': 'überladen: Koordinaten (−3 | 2) im Text, für die Antwort nicht gebraucht – streichen oder Grafik beilegen'}),
    dict(thema='gleichungen.einfach', etappe='probe', ort='woerter', neu=['a', 'ein Buchstabe wie x: Er steht für eine Zahl, die du erst herausfindest'],
         fehlt='zweiter Buchstabe a neben x (Platzhalter für eine Zahl)', such=r'[+·−] a\b|\ba =',
         erledigt=['T:gleichungen.einfach#94'],
         einzeln={'R:A1-V01': 'überladen: fünf Lücken in einem Block – neu schreiben mit weniger Lücken'}),
    dict(thema='messen.flaechen', etappe='einheiten', ort='woerter', neu=['Ar, Hektar', 'die Namen zu a und ha: 1 a = 100 m², 1 ha = 100 a'],
         fehlt='Wort Ar (die Karte nennt nur das Zeichen a)', such=r'\bAr\b|Hektar',
         erledigt=['R:R5-V137']),
    dict(thema='messen.koerper_berechnung', etappe='oberflaeche', ort='woerter',
         neu=['a, b, c', 'Länge, Breite und Höhe des Quaders. Damit ist O = 2 · a · b + 2 · a · c + 2 · b · c.'],
         fehlt='Buchstaben a, b, c in der Formel des Tipps (die Karte nennt nur a für die Würfelkante)', such=r'2ab|2 · a · b',
         erledigt=['T:messen.koerper_berechnung#38', 'T:messen.koerper_berechnung#42'],
         einzeln={'T:messen.koerper_berechnung#63': 'Tipp verrät Option 0 und spricht vom Volumen (eigenes Thema): Tipp korrigieren'}),
    dict(thema='messen.koerper_berechnung', etappe='zusammengesetzt', ort='regel',
         neu='Wird etwas herausgesägt oder durchgebohrt, fallen außen Flächen weg und innen kommen neue dazu: Zähle beide.',
         fehlt='Herausschneiden/Durchbohren (die Karte zeigt nur Zusammenkleben)', such=r'herausgesägt|gebohrt|herausgeschnitten|Loch',
         erledigt=['R:R14-V096'],
         teilweise={'R:R14-V094': 'Weg jetzt erklärt, die Aufgabe bleibt sehr schwer: in den Vorrat bonus verschieben'},
         einzeln={'R:K6-V194': 'überladen: Weg A, Weg B und „Ebene“ in einem Absatz – kürzen'}),
    dict(thema='stochastik.kombinatorik', etappe='baumdiagramm', ort='woerter',
         neu=['mit Zurücklegen', 'die gezogene Kugel kommt zurück. Ohne Zurücklegen bleibt sie draußen: Beim nächsten Zug ist eine Kugel weniger da.'],
         fehlt='„mit/ohne Zurücklegen“ (nur im Tipp erklärt)', such=r'Zurücklegen',
         erledigt=['T:stochastik.kombinatorik#117', 'T:stochastik.kombinatorik#139']),
    dict(thema='stochastik.kombinatorik', etappe='bedingungen', ort='woerter', neu=QUERSUMME, fehlt='Wort Quersumme', such=r'Quersumme',
         erledigt=['T:stochastik.kombinatorik#177']),
    dict(thema='stochastik.kombinatorik', etappe='systematisch', ort='woerter', neu=QUERSUMME, fehlt='Wort Quersumme', such=r'Quersumme',
         erledigt=['T:stochastik.kombinatorik#24'],
         teilweise={'R:S3-V023': 'zusätzlich überladen (Weg A, Weg B und Frage in einem Block): kürzen'}),
    dict(thema='stochastik.kombinatorik', etappe='grenzen', ort='woerter',
         neu=['Diagonale', 'eine Strecke von einer Ecke zu einer anderen, die nicht direkt daneben liegt'],
         fehlt='Wort Diagonale (nur im Tipp umschrieben)', such=r'Diagonale',
         erledigt=['T:stochastik.kombinatorik#207', 'T:stochastik.kombinatorik#222']),
    # ------------------------------------------------------------------ Klasse 8
    dict(thema='funktionen.gebrochen', etappe='parameter', ort='woerter',
         neu=[QUADRANT, ['punktsymmetrisch', 'nach einer halben Drehung um einen Punkt sieht der Graph gleich aus. Dieser Punkt heißt Symmetriezentrum; '
                                             'hier ist es der Schnittpunkt der Asymptoten.']],
         fehlt='Nummerierung der Felder/Quadranten; Wort punktsymmetrisch/Symmetriezentrum', such=r'\d\. (und \d\. )?(Feld|Quadrant)|punktsymmetrisch|Symmetriezentrum',
         erledigt=['T:funktionen.gebrochen#151', 'T:funktionen.gebrochen#157', 'T:funktionen.gebrochen#159', 'T:funktionen.gebrochen#162']),
    dict(thema='funktionen.gebrochen', etappe='beurteilen', ort='woerter', neu=QUADRANT,
         fehlt='Nummerierung der Felder/Quadranten', such=r'\d\. (und \d\. )?(Feld|Quadrant)',
         erledigt=['T:funktionen.gebrochen#214']),
    dict(thema='funktionen.gebrochen', etappe='asymptoten', ort='regel',
         neu='Steht im Nenner x − 3, liegt die senkrechte Asymptote bei x = 3.',
         fehlt='Form a/(x − b) + c (die Karte zeigt nur x + b)', such=r'/\(x − \d',
         erledigt=['T:funktionen.gebrochen#225'],
         einzeln={'T:funktionen.gebrochen#60': 'verlangt f(x) = 2 zu lösen (Stoff der Etappe Achsenpunkte): verschieben',
                  'T:funktionen.gebrochen#76': 'fragt die Nullstelle (Stoff der Etappe Achsenpunkte): verschieben'}),
    dict(thema='funktionen.gebrochen', etappe='achsenpunkte', ort='woerter', neu=[FE, ['hl', 'Hektoliter: 1 hl = 100 l']],
         fehlt='Einheiten FE (Flächeneinheiten) und hl (Hektoliter)', such=r'\bFE\b|\bhl\b',
         erledigt=['T:funktionen.gebrochen#108', 'T:funktionen.gebrochen#93']),
    dict(thema='gleichungen.formeln', etappe='ein_schritt', ort='woerter',
         neu=['Probe', 'die gefundene Zahl einsetzen und nachrechnen, ob die Formel dann stimmt'],
         fehlt='Wort Probe (erst in Etappe 3 erklärt)', such=r'Probe',
         teilweise={'T:gleichungen.formeln#5': 'Formel U = R · I (Physik) muss im Text stehen',
                    'T:gleichungen.formeln#15': 'Formel U = R · I (Physik) muss im Text stehen',
                    'T:gleichungen.formeln#27': 'Formel U = R · I (Physik) muss im Text stehen',
                    'T:gleichungen.formeln#23': 'Formel ρ = m : V muss im Text stehen'},
         einzeln={'T:gleichungen.formeln#2': 'schon berichtigt (BB5-03)',
                  'T:gleichungen.formeln#7': '1/b als Umstellungsziel geht über die Karte hinaus: in den Vorrat bonus'}),
    dict(thema='gleichungen.formeln', etappe='geometrie', ort='woerter',
         neu=['Trapez', 'ein Viereck mit zwei parallelen Seiten a und c. Fläche: A = (a + c) · h : 2'],
         fehlt='Trapezformel (die Karte nennt nur das Dreieck)', such=r'Trapez',
         erledigt=['T:gleichungen.formeln#170', 'T:gleichungen.formeln#171']),
    dict(thema='gleichungen.lgs2', etappe='grafisch', ort='woerter', neu=FE, fehlt='Einheit FE (Flächeneinheiten)', such=r'\bFE\b',
         erledigt=['T:gleichungen.lgs2#370'],
         einzeln={'T:gleichungen.lgs2#52': 'genaues Rechnen mit Bruch (Stoff von gleichsetzen): verschieben'}),
    dict(thema='groessen.indirekt', etappe='graph', ort='woerter', neu=FE, fehlt='Einheit FE (Flächeneinheiten)', such=r'\bFE\b',
         erledigt=['T:groessen.indirekt#200'],
         einzeln={'T:groessen.indirekt#195': 'kein Graph, Aufrunden auf ganze Reihen: in die Etappe Sachaufgaben verschieben',
                  'R:S3-V060': 'überladen (über 100 Wörter, Zeichenauftrag): neu schreiben'}),
    dict(thema='groessen.indirekt', etappe='produkt', ort='woerter', neu=TABELLE, fehlt='Tabellenkalkulation: Zelle und Formel', such=r'=\d+/A\d|Tabellenkalkulation',
         erledigt=['T:groessen.indirekt#93'],
         einzeln={'T:groessen.indirekt#94': 'braucht b · b = 9 (Wurzel, auf keiner Karte): Zahlen so wählen, dass es ohne Wurzel geht'}),
    dict(thema='groessen.indirekt', etappe='unterscheiden', ort='woerter', neu=TABELLE, fehlt='Tabellenkalkulation: Zelle und Formel', such=r'=\d+/A\d|Tabellenkalkulation',
         erledigt=['T:groessen.indirekt#296'],
         einzeln={'T:groessen.indirekt#245': 'Kehrwert x → 1/y: zu schwer für eine Übung, in den Vorrat bonus'}),
    dict(thema='messen.koerper_darstellung', etappe='netz', ort='woerter',
         neu=['Katheten', 'die beiden Seiten am rechten Winkel; die Seite gegenüber heißt Hypotenuse'],
         fehlt='Wörter Kathete/Hypotenuse (Pythagoras erst Klasse 9)', such=r'Kathete|Hypotenuse',
         erledigt=['T:messen.koerper_darstellung#48']),
    dict(thema='messen.kreisberechnung', etappe='flaeche', ort='woerter', neu=['36π', 'heißt 36 · π. So schreibt man das genaue Ergebnis, ohne π auszurechnen.'],
         fehlt='Schreibweise „36π“ (erst in der Etappe exakt)', such=r'\dπ',
         erledigt=['T:messen.kreisberechnung#60'],
         einzeln={'R:K9B-V071': 'überladen (Weg A und B in einem Block): Weg B kürzen'}),
    dict(thema='messen.kreisberechnung', etappe='sektor', ort='woerter',
         neu=[['Kreissektor', 'ein anderes Wort für Kreisausschnitt'], ['Kreisdiagramm', 'ein Kreis, der in Ausschnitte geteilt ist; jeder Ausschnitt zeigt einen Anteil']],
         fehlt='Wörter Kreissektor (die Karte sagt Kreisausschnitt) und Kreisdiagramm', such=r'Kreissektor|Kreisdiagramm',
         erledigt=['R:K9B-V080', 'R:K9B-V081', 'T:messen.kreisberechnung#189'],
         einzeln={'R:K9B-V079': 'schon ersetzt (B:BB3-60 sagt Kreisausschnitt)',
                  'T:messen.kreisberechnung#165': 'schon berichtigt (BB5-30)'}),
    dict(thema='messen.kreisberechnung', etappe='zusammengesetzt', ort='woerter', neu=['Sehne', 'eine Strecke zwischen zwei Punkten auf dem Kreisrand'],
         fehlt='Wort Sehne', such=r'Sehne',
         teilweise={'T:messen.kreisberechnung#201': 'Bild zeigt einen ganzen Kreis statt des Viertelkreises: Grafik berichtigen'}),
    dict(thema='messen.prisma_zylinder', etappe='prisma_volumen', ort='woerter',
         neu=[['Querschnitt', 'die Fläche, die man sieht, wenn man das Prisma quer durchschneidet; beim geraden Prisma so groß wie die Grundfläche G'],
              ['Katheten', 'die beiden Seiten am rechten Winkel eines Dreiecks']],
         fehlt='Wörter Querschnitt (erst in prisma_umstellen erklärt) und Kathete', such=r'Querschnitt|Kathete',
         erledigt=['T:messen.prisma_zylinder#10', 'T:messen.prisma_zylinder#13', 'T:messen.prisma_zylinder#31', 'R:S3-V058', 'R:K8-V143'],
         teilweise={'T:messen.prisma_zylinder#23': 'zusätzlich überladen: Beine und Gewicht streichen'},
         einzeln={'T:messen.prisma_zylinder#18': 'drittes Zeichen h_D, und der Tipp nennt Option 2 fast wörtlich: Text und Tipp korrigieren'}),
    dict(thema='messen.prisma_zylinder', etappe='cavalieri', ort='woerter', neu=['h_D', 'die Höhe im Dreieck (D wie Dreieck), nicht die Körperhöhe h'],
         fehlt='Zeichen h_D', such=r'h_D',
         erledigt=['T:messen.prisma_zylinder#272']),
    dict(thema='stochastik.grundbegriffe', etappe='begriffe', ort='woerter',
         neu=['ohne Zurücklegen', 'was gezogen ist, bleibt draußen. Beim zweiten Zug ist eins weniger da: aus 7 Kugeln erst 7, dann 6 Möglichkeiten.'],
         fehlt='Ziehen ohne Zurücklegen (nur im Tipp)', such=r'Zurücklegen|zurückgelegt',
         erledigt=['T:stochastik.grundbegriffe#37', 'R:R14-V076'],
         einzeln={'T:stochastik.grundbegriffe#38': 'Reihenfolge egal (Paare halbieren) – Stoff der Kombinatorik: in den Vorrat bonus oder sperren'}),
    # ------------------------------------------------------------------ übrige Themen (nicht in den Lesungen der Kinder-Klassen)
    dict(thema='gleichungen.ungleichungen', etappe='umdrehen', ort='woerter_ersetzen',
         neu=['Zeichen umdrehen', 'aus < wird >, aus > wird <, aus ≤ wird ≥, aus ≥ wird ≤'],
         fehlt='Richtung > → < (die Karte nennt nur „aus < wird >, aus ≤ wird ≥“; BB4)', such=r'[>≥]', quelle='BB4 README (Auftragspunkt 1, dritte Fassung)'),
    dict(thema='raum.pyramide_kegel_kugel', etappe='kegel_mantel', ort='regel', neu='Oberfläche: O = π · r² + π · r · s, also Boden plus Mantel.',
         fehlt='Oberflächenformel des Kegels (steht nur im Merke)', such=r'Oberfläche', quelle='BB6 Blindlösung'),
    dict(thema='funktionen.trig', etappe='bogenmass', ort='regel', neu='Zurück geht es umgekehrt: Grad = Bogenmaß · 180° : π.',
         fehlt='Umrechnung Bogenmaß → Grad (die Karte zeigt nur Grad → Bogenmaß)', such=r'[Ww]ie viel Grad|in Grad|Gradmaß', quelle='BB6 Blindlösung'),
    dict(thema='zahlen.schranken', etappe='produkt', ort='regel', neu='Kleinster Quotient: untere : obere.',
         fehlt='kleinster Quotient (die Karte nennt nur den größten)', such=r'mindestens', quelle='BB6 Blindlösung'),
    dict(thema='trigo.rechtwinklig', etappe='seite', ort='schritte', neu='Ist die Hypotenuse gesucht, teilst du: c = a : sin α.',
         fehlt='Hypotenuse gesucht (die Karte übt nur „Kathete gesucht“)', such=r': (sin|cos)', mit_weg=True, quelle='BB6 Blindlösung'),
    dict(thema='raum.pyramide_kegel_kugel', etappe='kugel', ort='woerter', neu=['π', 'die Kreiszahl. Rechne mit der π-Taste oder mit 3,14.'],
         fehlt='womit gerechnet wird (π-Taste oder 3,14); in den BB6-Aufgaben steht es jetzt im Text', such=r'π', quelle='BB6 README'),
]

NICHT = {   # über die Erklärung nicht lösbar (Lesungs-Einträge der Auswahl ohne passende Ergänzung): Grund
    'R:A1-V06': 'Gerade, Koordinatensystem, Steigung – Stoff einer höheren Klasse: sperren oder ohne Geradenbild neu schreiben',
    'T:groessen.proportional#173': 'schon gesperrt (BB5-42)',
    'T:groessen.proportional#45': 'Zwischenmenge ist Stoff der Etappe „geschickt“; eine Ergänzung nähme sie vorweg: verschieben',
    'T:groessen.proportional#57': 'Zwischenmenge ist Stoff der Etappe „geschickt“: verschieben',
    'R:R14-V136': 'Schluss auf 1 Sekunde ist Stoff der Etappe „einheit“: verschieben',
    'R:R14-V138': 'überladen (sechs Zahlen, zwei unnötig) und dreischrittig: kürzen',
    'R:R14-V140': 'Schluss auf die Einheit mit Zeitumrechnung (Etappe „einheit“): verschieben',
    'R:R14-V087': 'Entscheidung Nutzer: in die Volumen-Etappe (messen.volumen) verschieben – dort neu einfügen, hier sperren; Formel nicht vorziehen',
    'R:K6-V185': 'Entscheidung Nutzer: in die Volumen-Etappe (messen.volumen) verschieben – dort neu einfügen, hier sperren; Formel nicht vorziehen',
    'T:gleichungen.formeln#155': 'Entscheidung Nutzer: Physikformel ρ = m : V in den Aufgabentext (nicht ins Wörterbuch der Mathe-Karte)',
    'T:groessen.indirekt#268': 'Entscheidung Nutzer: Zahnrad-Regel (Zähne · Umdrehungen gleich) in den Aufgabentext',
    'T:groessen.indirekt#284': 'Entscheidung Nutzer: Zahnrad-Regel (Zähne · Umdrehungen gleich) in den Aufgabentext',
    'T:groessen.indirekt#261': 'Entscheidung Nutzer: Hebelgesetz (Gewicht · Abstand gleich) in den Aufgabentext',
    'R:K6-V198': 'Foto ohne Zeilenumbrüche: Zeilen untereinander setzen',
    'T:funktionen.gebrochen#13': 'Gleichung lösen ist Stoff der Etappe Achsenpunkte: verschieben',
    'T:funktionen.gebrochen#39': 'quadratischer Nenner (binomische Formel): in den Vorrat bonus',
    'T:gleichungen.formeln#63': 'x auf beiden Seiten und Ausklammern: in den Vorrat bonus',
    'T:gleichungen.lgs2#85': 'Anzahl der Lösungen ist Stoff der Etappe Lösbarkeit: verschieben',
    'T:gleichungen.lgs2#117': 'Parameter und „keine Lösung“ (Etappe Lösbarkeit): verschieben',
    'T:gleichungen.lgs2#174': 'Zeigerwinkel nur im Tipp, Toleranz lässt 16,3 zu: Angaben in den Text, Toleranz prüfen',
    'T:gleichungen.lgs2#283': 'System aus drei Gleichungen: sperren oder bonus',
    'T:gleichungen.lgs2#36': 'Zählaufgabe über Zahlenpaare: bonus',
    'T:gleichungen.lgs2#260': 'dritte Gleichung mit Parameter: bonus',
    'T:groessen.indirekt#161': 'beide Größen direkt proportional in der Etappe indirekt/Dreisatz: in die Etappe unterscheiden verschieben',
    'T:groessen.indirekt#32': 'zwei richtige Optionen (falsch gewertet): neu schreiben',
    'T:messen.prisma_zylinder#60': 'überladen (Gewicht und Preis als Köder): streichen',
    'R:K9B-V068': 'überladen (Weg A und B): Weg B kürzen',
    'T:stochastik.grundbegriffe#167': 'dreimal würfeln (mehrstufig) ist Stoff von „darstellen“: verschieben',
    'R:K9A-V120': '(5/6)³ auf keiner Karte; in BB5 bewusst nicht aufgenommen: neu schreiben oder sperren',
    'R:K9A-V113': 'Additionssatz und Gegenereignis vor ihrer Etappe: in die Etappe Gegenereignis verschieben',
    'X:8-schulfest:a': 'Legende G/N unerklärt und Farben ohne Bezug: Legende im Text ergänzen',
}
NICHT_BB = [  # Befunde aus BB5/BB6, die keine Erklärung löst
    dict(quelle='BB5 README', etappe='messen.koerper_darstellung/netz', aufgaben='#47, #49, #55, #58, #70; #51, #52, #74',
         grund='Würfelnetz-Aufgaben in der Etappe „Netze von Prismen“: Die Regeln für Würfelnetze passen nicht in einen Satz und gehören nicht zum Lernziel '
               'der Etappe. Entscheidung Nutzer: alle acht sperren (eigene Etappe später); Vorratsnachweis an den Live-Zahlen '
               '(inhalte/plan/erklaerung-ergaenzungen/wuerfelnetze_lesen.sql).'),
    dict(quelle='BB6 Blindlösung', etappe='raum.pyramide_kegel_kugel/kegel_mantel', aufgaben='BB6-59 (#150)',
         grund='r aus dem Umfang (u = 2πr) und Pythagoras: Transfer-Aufgabe; die Kegel-Karte würde mit einem zweiten Satz überladen. Bleibt Stufe-3-Aufgabe.'),
]

KLASSE_ZUSATZ = {'gleichungen.ungleichungen': 8}     # Entscheidung Projektleiter (zweite Fassung): gehört zu Kind 2, obwohl nicht in den Lesungen


# Reihenfolge der Etappen im EE1-Einspiel-Paket (zweite Fassung, md5 einspielen f285b3d9…); bestimmt EE1-01 … EE1-33
RANG_EE1 = [('messen.koerper_berechnung', 'oberflaeche'), ('groessen.einheiten', 'masse'), ('stochastik.kombinatorik', 'baumdiagramm'), ('stochastik.kombinatorik', 'grenzen'), ('messen.koerper_berechnung', 'zusammengesetzt'), ('stochastik.kombinatorik', 'systematisch'), ('gleichungen.einfach', 'probe'), ('groessen.einheiten', 'massstab'), ('messen.flaechen', 'einheiten'), ('stochastik.kombinatorik', 'bedingungen'), ('messen.kreisberechnung', 'zusammengesetzt'), ('messen.prisma_zylinder', 'prisma_volumen'), ('messen.koerper_darstellung', 'netz'), ('funktionen.gebrochen', 'parameter'), ('gleichungen.formeln', 'ein_schritt'), ('messen.kreisberechnung', 'sektor'), ('gleichungen.formeln', 'geometrie'), ('funktionen.gebrochen', 'achsenpunkte'), ('stochastik.grundbegriffe', 'begriffe'), ('funktionen.gebrochen', 'asymptoten'), ('messen.kreisberechnung', 'flaeche'), ('funktionen.gebrochen', 'beurteilen'), ('gleichungen.lgs2', 'grafisch'), ('groessen.indirekt', 'graph'), ('groessen.indirekt', 'produkt'), ('groessen.indirekt', 'unterscheiden'), ('messen.prisma_zylinder', 'cavalieri'), ('gleichungen.ungleichungen', 'umdrehen'), ('funktionen.trig', 'bogenmass'), ('raum.pyramide_kegel_kugel', 'kugel'), ('raum.pyramide_kegel_kugel', 'kegel_mantel'), ('trigo.rechtwinklig', 'seite'), ('zahlen.schranken', 'produkt')]

def lesen(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))


def auswahl():
    """Lesungs-Einträge der Auswahl: {schluessel: (thema, klasse, eintrag)}."""
    out, klassen = {}, {}
    for f in sorted(glob.glob(str(LESUNG / '*.json'))):
        d = lesen(f)
        klassen[d['thema']] = d['klasse']
        for e in d['eintraege']:
            if e['ergebnis'] == 'ok': continue
            if set(e['kategorie']) & set('abcdj') or 'Erklärung ergänzen' in e.get('vorschlag', ''):
                out[e['schluessel']] = (d['thema'], d['klasse'], e)
    return out, klassen


def paare_von(neu):
    """Wörterbuch-Ergänzung: ein Paar [wort, erklärung] oder eine Liste von bis zu zwei Paaren."""
    return [neu] if isinstance(neu[0], str) else list(neu)


def basis(th):
    return th.replace('_teil2', '')


def karte(th, et):
    inh = lesen(WURZEL / f'inhalte/themen/{basis(th)}.json')['inhalt']
    e = next((x for x in inh['etappen'] if (x.get('etappe') or x.get('lernziel')) == et), None)
    return inh, e


def im_bestand(reg, th, et, such, mit_weg=False):
    rx = re.compile(such)
    n = []
    for r in reg:
        if basis(r['thema']) != basis(th) or r['lernziel'] != et or r['freigabe'] != 'ja': continue
        a = r['_a']
        t = ' '.join([str(a.get('f', {}).get('text', '')), ' '.join(map(str, a.get('a') or [])), str(a.get('h') or ''),
                      str((a.get('o') or {}).get('einheit') or ''), str(a.get('w') or '') if mit_weg else ''])
        if rx.search(t): n.append(r['schluessel'])
    return n


def bauen():
    import aufgaben_register as AR
    reg = AR.lade(mit_aufgabe=True)
    sel, klassen = auswahl()
    fehler, gesehen = [], {}
    out = []
    for v in VORSCHLAEGE:
        th, et = v['thema'], v['etappe']
        inh, e = karte(th, et)
        if e is None: fehler.append(f'{th}/{et}: Etappe fehlt'); continue
        alt = json.dumps(inh if v['ort'] == 'merke' else e, ensure_ascii=False)
        if v['ort'] == 'woerter_ersetzen':
            if v['neu'][0] not in [w[0] for w in e.get('woerter') or []]: fehler.append(f'{th}/{et}: zu ersetzendes Wort fehlt')
            pass                                        # Ersatz darf schon dastehen (nach --themen)
        elif v['ort'] == 'woerter':
            for paar in paare_von(v['neu']):           # schon eingetragen (tools/erklaerung_sql.py --themen) ist kein Fehler; ein anderer Eintrag mit dem Wort schon
                if paar[0] in [w[0] for w in e.get('woerter') or []] and paar not in (e.get('woerter') or []):
                    fehler.append(f'{th}/{et}: Wort {paar[0]} steht schon im Wörterbuch')
            if len(paare_von(v['neu'])) > 2: fehler.append(f'{th}/{et}: mehr als zwei Wörterbucheinträge')
        elif alt.count(v['neu']) > 1: fehler.append(f'{th}/{et}: Satz steht mehrfach da')
        ids = {}
        for art in ('erledigt', 'teilweise', 'einzeln'):
            for k in (v.get(art) or []):
                if k in gesehen: fehler.append(f'{k}: doppelt ({gesehen[k]} und {th}/{et})')
                gesehen[k] = f'{th}/{et}'
                if k not in sel: fehler.append(f'{k}: nicht in der Auswahl der Lesung')
                elif (basis(sel[k][0]), sel[k][2]['etappe']) != (basis(th), et): fehler.append(f'{k}: gehört zu {sel[k][0]}/{sel[k][2]["etappe"]}, nicht {th}/{et}')
                ids[k] = art

        def eintrag(k, grund=None):
            t, kl, le = sel[k]
            return {'schluessel': k, 'pool': le['pool'], 'ergebnis': le['ergebnis'], 'kategorie': le['kategorie'], 'geschwister': le['geschwister'],
                    'aufgaben': 1 + len(le['geschwister']), 'beleg': le['beleg'], **({'grund': grund} if grund else {})}
        erl = [eintrag(k) for k in v.get('erledigt') or []]
        teil = [eintrag(k, g) for k, g in (v.get('teilweise') or {}).items()]
        einz = [eintrag(k, g) for k, g in (v.get('einzeln') or {}).items()]
        kl = klassen.get(th) or klassen.get(basis(th)) or KLASSE_ZUSATZ.get(th)
        bestand = im_bestand(reg, th, et, v['such'], v.get('mit_weg', False))
        out.append({'thema': th, 'etappe': et, 'etappe_titel': e.get('titel'), 'klasse_lesung': kl,
                    'rang_gruppe': {5: '1 Kind 1 (Klasse 5)', 8: '2 Kind 2 (Klasse 8)'}.get(kl, '3 übrige Themen'),
                    'quelle': v.get('quelle', 'Lesung'), 'fehlt': v['fehlt'], 'ort': v['ort'], 'neuer_wortlaut': v['neu'],
                    'vorlagen_erledigt': len(erl), 'aufgaben_erledigt': sum(x['aufgaben'] for x in erl),
                    'vorlagen_teilweise': len(teil), 'aufgaben_teilweise': sum(x['aufgaben'] for x in teil),
                    'aufgaben_betroffen': sum(x['aufgaben'] for x in erl + teil),
                    'im_bestand': {'suchmuster': v['such'], 'aufgaben': len(bestand), 'schluessel': bestand},
                    'erledigt': erl, 'teilweise': teil, 'einzeln': einz})
    for k, g in NICHT.items():
        if k in gesehen: fehler.append(f'{k}: in NICHT und bei {gesehen[k]}')
        if k not in sel: fehler.append(f'{k}: NICHT, aber nicht in der Auswahl')
        gesehen[k] = 'NICHT'
    fehlen = sorted(set(sel) - set(gesehen))
    if fehlen: fehler.append(f'Auswahl ohne Zuordnung: {fehlen}')
    out.sort(key=lambda x: (x['rang_gruppe'], -x['aufgaben_betroffen'], -x['im_bestand']['aufgaben'], x['thema'], x['etappe']))
    # Rang (= Nummer EE1-NN im Einspiel-Paket) ist seit dem Paket fest: im_bestand ändert sich mit dem Register (z. B. nach BB6), die Nummern nicht
    # (Gegenprüfung 1314). Etappen außerhalb der festen Liste kämen danach.
    fest = {e: i for i, e in enumerate(RANG_EE1)}
    out.sort(key=lambda x: (fest.get((x['thema'], x['etappe']), len(fest)), x['rang_gruppe']))
    for i, x in enumerate(out, 1): x['rang'] = i
    nicht = [{'schluessel': k, 'thema': sel[k][0], 'etappe': sel[k][2]['etappe'], 'klasse': sel[k][1], 'pool': sel[k][2]['pool'],
              'kategorie': sel[k][2]['kategorie'], 'aufgaben': 1 + len(sel[k][2]['geschwister']), 'grund': g} for k, g in NICHT.items()]
    nicht += [{'schluessel': None, **x} for x in NICHT_BB]
    einzeln_alle = [{**y, 'thema': x['thema'], 'etappe': x['etappe']} for x in out for y in x['einzeln']]
    zahl = {'etappen': len(out), 'auswahl_lesung_vorlagen': len(sel), 'auswahl_lesung_aufgaben': sum(1 + len(s[2]['geschwister']) for s in sel.values()),
            'vorlagen_erledigt': sum(x['vorlagen_erledigt'] for x in out), 'aufgaben_erledigt': sum(x['aufgaben_erledigt'] for x in out),
            'vorlagen_teilweise': sum(x['vorlagen_teilweise'] for x in out), 'aufgaben_teilweise': sum(x['aufgaben_teilweise'] for x in out),
            'vorlagen_einzeln': len(einzeln_alle) + len(NICHT), 'im_bestand_gestuetzt': sum(x['im_bestand']['aufgaben'] for x in out)}
    return {'stand': STAND, 'auftrag': 'EE1', 'fassung': FASSUNG, 'hinweis': 'VORSCHLAG – keine Themen-Datei geändert. Der Nutzer entscheidet je Wortlaut. Erzeugt von tools/erklaerung_vorschlag.py.',
            'zahlen': zahl, 'ergaenzungen': out, 'ueber_erklaerung_nicht_loesbar': nicht, 'einzelkorrekturen_bei_ergaenzten_etappen': einzeln_alle}, fehler


def wortlaut(x):
    n = x['neuer_wortlaut']
    if isinstance(n, list):
        return ' und '.join(f'Wörterbuch: „{p[0]}“ – {p[1]}' for p in paare_von(n)) + (' (ersetzt den Eintrag)' if x['ort'] == 'woerter_ersetzen' else '')
    return {'regel': 'Regel, Satz dazu', 'schritte': 'Schritt dazu', 'merke': 'Merke'}[x['ort']] + f': „{n}“'


def md(d):
    z = d['zahlen']
    L = [f"# Erklärungs-Ergänzungen – Vorschlag (EE1, zweite Fassung, Stand {d['stand']})", "",
         'VORSCHLAG: keine Themen-Datei geändert. Je Etappe eine Ergänzung; der Nutzer entscheidet je Wortlaut. Maschinenlesbar: '
         '`erklaerung-ergaenzungen-vorschlag.json` (erzeugt von `tools/erklaerung_vorschlag.py`). Einspiel-Paket (Datenbank, schule.einheit.inhalt): '
         '`tools/tests/aus/erklaerung_ee1_{probe,einspielen}.sql` aus `tools/erklaerung_sql.py`; danach dieselben Ergänzungen in die Themen-Dateien '
         '(`python3 -I tools/erklaerung_sql.py --themen`).', '',
         f'**Zahlen:** {z["etappen"]} Etappen. Auswahl der Lesung: {z["auswahl_lesung_vorlagen"]} Vorlagen ({z["auswahl_lesung_aufgaben"]} Aufgaben). '
         f'Damit erledigt: {z["vorlagen_erledigt"]} Vorlagen ({z["aufgaben_erledigt"]} Aufgaben); teilweise (Rest einzeln): {z["vorlagen_teilweise"]} '
         f'({z["aufgaben_teilweise"]} Aufgaben); einzeln bzw. über die Erklärung nicht lösbar: {z["vorlagen_einzeln"]} Vorlagen. '
         f'Im Bestand stützen die Ergänzungen zusätzlich {z["im_bestand_gestuetzt"]} freigegebene Aufgaben, die das Wort/Zeichen enthalten.', '',
         '| Rang | Gruppe | Etappe | fehlt | neuer Wortlaut | erledigt (Aufgaben) | teilweise | im Bestand |', '|---|---|---|---|---|---|---|---|']
    for x in d['ergaenzungen']:
        erl = ', '.join(y['schluessel'] for y in x['erledigt']) or '–'
        L.append(f'| {x["rang"]} | {x["rang_gruppe"]} | {x["thema"]} / {x["etappe"]} | {x["fehlt"]} | {wortlaut(x)} | {erl} ({x["aufgaben_erledigt"]}) | '
                 f'{", ".join(y["schluessel"] for y in x["teilweise"]) or "–"} | {x["im_bestand"]["aufgaben"]} |')
    L += ['', '## Über die Erklärung nicht lösbar', '', '| Aufgabe | Etappe | Grund |', '|---|---|---|']
    for y in d['ueber_erklaerung_nicht_loesbar']:
        L.append(f'| {y["schluessel"] or y["aufgaben"]} | {y.get("thema", "") + " / " + y["etappe"] if y["schluessel"] else y["etappe"]} | {y["grund"]} |')
    L += ['', '## Einzelkorrektur trotz Ergänzung (in ergänzten Etappen)', '', '| Aufgabe | Etappe | Grund |', '|---|---|---|']
    for y in d['einzelkorrekturen_bei_ergaenzten_etappen']:
        L.append(f'| {y["schluessel"]} | {y["thema"]} / {y["etappe"]} | {y["grund"]} |')
    for x in d['ergaenzungen']:
        for y in x['teilweise']:
            L.append(f'| {y["schluessel"]} (teilweise) | {x["thema"]} / {x["etappe"]} | {y["grund"]} |')
    return '\n'.join(L) + '\n'


def main():
    d, fehler = bauen()
    if fehler:
        print('\n'.join(fehler)); sys.exit(1)
    j = json.dumps(d, ensure_ascii=False, indent=1) + '\n'
    m = md(d)
    if '--pruefen' in sys.argv:
        ok = Path(str(ZIEL) + '.json').read_text(encoding='utf-8') == j and Path(str(ZIEL) + '.md').read_text(encoding='utf-8') == m
        print('OK' if ok else 'nicht auf dem Stand'); sys.exit(0 if ok else 1)
    Path(str(ZIEL) + '.json').write_text(j, encoding='utf-8')
    Path(str(ZIEL) + '.md').write_text(m, encoding='utf-8')
    print(json.dumps(d['zahlen'], ensure_ascii=False))


if __name__ == '__main__':
    main()
