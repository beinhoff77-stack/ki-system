"""Bestands-Berichtigung 5: neue Texte, Optionen, Tipps, Lösungswege, Toleranzen und Fehlbilder (nur Daten; gelesen von bauen.py und nachrechnen.py).

Quelle: inhalte/aufgabenpruefung/lesung/*.json (Lesung an der Kinderansicht, 01.12.2026). Umfang laut Auftrag: kritische Einträge ohne die Term-Feld-Fälle,
die π-Fälle (alle Aufgaben der Themen messen.kreisberechnung und messen.prisma_zylinder rechnerisch geprüft) und Mängel, bei denen nur der Tipp falsch ist.
Alle Vorgänger sind Themen-Aufgaben (inhalte/themen/<thema>.json, aufgaben[index]).

Je Paar:
  q      ('th', thema, index)
  art    'berichtigt' | 'toleranz' | 'tipp'      (nur sperren: Liste SPERREN)
  quelle Schlüssel der Lesung (oder 'π-Prüfung' / 'Geschwister …')
  grund, aenderung   je ein Satz
  text / h / w / a   neue Fassung (fehlt = wie beim Vorgänger); o neue Lösung (nur mit o_grund)
  fb     Fehlbilder: zahl (antwort, beschreibung, rechnung), auswahl (index, beschreibung)
  r      Nachrechnung (Ausdruck, Wert); weg  Wörter, die nicht mehr vorkommen dürfen
  pi     nur π-Fälle: Angaben für nachrechnen.py (Ausdruck mit PI, Stellen, Fehlbild-Ausdrücke)
"""
import json
import math
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent.parent
PI_SATZ = 'Rechne mit der π-Taste oder mit 3,14.'


def _thema(th):
    return json.loads((WURZEL / f'inhalte/themen/{th}.json').read_text(encoding='utf-8'))['aufgaben']


def komma(x, d):
    s = f'{x:.{d}f}'
    ganz, _, rest = s.partition('.')
    g = ganz.lstrip('-')
    if len(g) > 4: g = ' '.join([g[:len(g) % 3]] * bool(len(g) % 3) + [g[i:i + 3] for i in range(len(g) % 3, len(g), 3)])
    return ('−' if x < 0 else '') + g + (',' + rest if rest else '')


def pi_paar(th, idx, ausdruck, fehl, h=None, quelle='', text=None, w_neu=None, art='toleranz', grund=None, aenderung=None):
    """π-Fall: Soll bleibt (exaktes π), Toleranz so, dass auch 3,14 gilt; Satz „Rechne mit der π-Taste oder mit 3,14.“ in den Text;
    zwei Fehlbilder aus typischen Fehlwegen (müssen mit π und mit 3,14 außerhalb der Toleranz liegen)."""
    alt = _thema(th)[idx]
    t = text or alt['f']['text']
    d = 1 if 'eine Nachkommastelle' in t else 0
    assert d == 1 or 'ganze' in t, (th, idx, t)
    f = lambda e, pi: eval(e, {'__builtins__': {}}, {'PI': pi})
    vp, v3 = f(ausdruck, math.pi), f(ausdruck, 3.14)
    soll = alt['o']['wert'] if art == 'toleranz' else (round(vp, d) if d else int(round(vp)))
    assert round(vp, d) == soll, (th, idx, vp, soll)
    step = 10 ** -d
    T = math.ceil(round(max(abs(v3 - soll), abs(round(v3, d) - soll), abs(vp - soll)) / step, 9)) * step
    T = round(T, d)
    o = dict(alt['o']); o['toleranz'] = T if d else int(T); o['wert'] = soll
    r3 = round(v3, d)
    fb = []
    for e, txt in fehl:
        w = round(f(e, math.pi), d)
        fb.append((w if d else int(w), txt, komma(w, d).replace(',', '.').replace(' ', '')))
    w_alt = alt.get('w', '')
    dct = dict(q=('th', th, idx), art=art, quelle=quelle or 'π-Prüfung (rechnerisch)',
               grund=f'Mit π ≈ 3,14 (so lehrt es die Karte) kommt {komma(r3, d)} heraus, die Toleranz {komma(alt["o"].get("toleranz", 0), d)} lässt nur das '
                     f'Ergebnis mit exaktem π ({komma(soll, d)}) gelten; der Text nennt nicht, womit gerechnet wird.',
               aenderung=f'Satz „{PI_SATZ}“ in den Text; Toleranz {komma(T, d)} (exaktes π und 3,14 richtig, Fehlwege bleiben falsch); '
                         f'Lösungsweg nennt das Ergebnis mit 3,14.',
               text=t + ' ' + PI_SATZ, o=o,
               o_grund=f'Toleranz {alt["o"].get("toleranz")} -> {o["toleranz"]}: mit π ≈ 3,14 ergibt sich {komma(r3, d)}; Wert {komma(soll, d)} bleibt.',
               w=(w_neu or w_alt).rstrip() + f' Mit π ≈ 3,14 gerechnet: ≈ {komma(r3, d)}; auch das zählt als richtig.',
               fb=fb, r=[(str(soll), soll)], weg=('π-Taste und runde',) if h else (),
               pi=dict(ausdruck=ausdruck, stellen=d, fehl=[e for e, _ in fehl]))
    if h is not None: dct['h'] = h
    if grund: dct['grund'] = grund
    if aenderung: dct['aenderung'] = aenderung
    if art != 'toleranz': dct['c'] = f'round({ausdruck.replace("PI", "3.141592653589793").replace("**", " ** ").replace("*", " * ").replace(" *  * ", " ** ")}, {d})'
    if art != 'toleranz': dct['o_grund'] = f'Neue Zahlen, neue Lösung {komma(soll, d)}; Toleranz {o["toleranz"]} (π und 3,14).'
    return dct


PAARE = [
    # ============================================================ kritisch: berichtigt
    dict(q=('th', 'funktionen.gebrochen', 123), art='berichtigt', quelle='T:funktionen.gebrochen#123',
         grund='Text fragte nach „Gewinn“ (Soll 161), der Tipp nach „genau 0“; die Etappe achsenpunkte übt die Nullstelle, eine Ungleichung kommt in der '
               'Erklärung nicht vor (Blindlösung: 160 ist eine zweite, naheliegende Antwort).',
         aenderung='Zweite Fassung: Frage nach der Heftzahl, bei der der Gewinn genau 0 ist (Nullstelle, Soll 160); Tipp und Lösungsweg dazu.',
         text='Eine Schülerzeitung mit 24 Seiten macht pro Heft den Gewinn g(x) = 1,5 − 240/x Euro (x verkaufte Hefte). Bei wie vielen verkauften Heften '
              'ist der Gewinn genau 0?',
         o={'wert': 160}, c='240 / 1.5', o_grund='Neue Frage (Nullstelle statt „Gewinn“): Soll 160.',
         h='Wo hat g eine Nullstelle?',
         w='Gegeben: g(x) = 1,5 − 240/x; die Seitenzahl spielt keine Rolle. Gesucht: x mit g(x) = 0. Ansatz: Nullstelle. Rechnung: 1,5 − 240/x = 0 ⇒ '
           '240/x = 1,5 ⇒ x = 240 : 1,5 = 160. Antwort: Bei 160 Heften ist der Gewinn genau 0.',
         fb=[(360, 'mal statt geteilt: 240 · 1,5', '240 * 1.5'),
             (0.00625, 'umgekehrt geteilt: 1,5 : 240', '1.5 / 240'),
             (161, 'die erste Heftzahl mit Gewinn genommen statt der Nullstelle', '161')],
         r=[('1.5 - 240 / 160', 0)], weg=('ab wie vielen',)),
    dict(q=('th', 'gleichungen.einfach', 146), art='berichtigt', quelle='T:gleichungen.einfach#146',
         grund='In ℕ (Thema der Etappe) hat a · x = 7 nicht nur für a = 0 keine Lösung, sondern auch für a = 2, 3, 4, 5, 6, 8, … – die Frage hatte keine eindeutige Antwort.',
         aenderung='Endlicher Zahlenbereich für a (0 bis 7) und Frage nach der Anzahl: „Für wie viele …“; Lösung 6 (0, 2, 3, 4, 5, 6) – neue Lösung.',
         text='Für wie viele der Zahlen a = 0, 1, 2, 3, 4, 5, 6, 7 hat die Gleichung a · x = 7 in ℕ keine Lösung?',
         o={'wert': 6}, c='6', o_grund='Neue Frage mit eindeutiger Antwort (alte: mehrdeutig in ℕ).',
         h='Geht 7 : a ohne Rest auf? Denk auch an a = 0.',
         w='a = 1 (x = 7) und a = 7 (x = 1) gehen. a = 0: 0 · x ist immer 0, nie 7. a = 2 bis 6: 7 : a geht nicht ohne Rest auf. '
           'Keine Lösung also für a = 0, 2, 3, 4, 5, 6: das sind 6 Zahlen.',
         fb=[(1, 'nur a = 0 gesehen, nicht die Zahlen, bei denen 7 : a nicht aufgeht', '1'),
             (5, 'a = 0 vergessen: nur 2, 3, 4, 5, 6 gezählt', '5'),
             (7, 'a = 1 übersehen: 1 · 7 = 7 ist eine Lösung', '7')],
         r=[('7 / 7', 1), ('7 / 1', 7)], weg=('für welche zahl a',)),
    dict(q=('th', 'gleichungen.formeln', 2), art='berichtigt', quelle='T:gleichungen.formeln#2',
         grund='Option „20 : 4 = 5 ist größer als 0,2“ zeigt den Fehler ebenfalls (richtig ist 5) – zwei richtige Optionen. Blindlösung der ersten Fassung: '
               '„Die Einheit cm stimmt nicht“ ist ebenfalls vertretbar (a : A hat die Einheit 1/cm), und die richtige Option war die einzige mit Rechnung.',
         aenderung='Optionen: zwei Rechnungen mit falschem Schluss („…, also passt es“) wie in den Schwesteraufgaben, ein Größenvergleich, die richtige Probe; '
                   'keine Einheiten-Option mehr.',
         a=['0,2 ist kleiner als 4, also ist b falsch', '0,2 · 20 = 4, also passt es', '20 : 4 = 5 ist größer, also passt es', '4 · 0,2 = 0,8 und nicht 20'],
         fb=[(0, 'zwei Zahlen verglichen, statt das Ergebnis in die Formel einzusetzen; b darf kleiner als a sein'),
             (1, 'die Probe mit der falschen Formel gemacht (b · A statt a · b)'),
             (2, 'richtig gerechnet, aber falsch geschlossen: 5 ≠ 0,2, also passt es gerade nicht')],
         r=[('4 * 0.2', '0.8'), ('20 / 4', 5)], weg=('ist größer als 0,2',)),
    dict(q=('th', 'groessen.proportional', 178), art='berichtigt', quelle='T:groessen.proportional#178',
         grund='Soll 8 (die letzte Kanne halb), aber der Text sagt nicht, dass nur ganze Kannen zählen; der Tipp führt auf 7,5, und 7,5 wird als falsch gewertet.',
         aenderung='Satz „Man holt nur ganze Kannen.“ in den Text; Tipp führt erst auf die genaue Zahl, dann auf ganze Kannen.',
         text='Mit 3 gleichen Kannen kann man 4 gleiche Eimer genau füllen. Man holt nur ganze Kannen. Wie viele Kannen braucht man mindestens, um 10 Eimer zu füllen?',
         h='Wie viele Kannen brauchen 10 Eimer genau? Denk dann an die ganzen Kannen.',
         w='1 Eimer braucht 3 : 4 einer Kanne, 10 Eimer brauchen 30 : 4 = 7,5 Kannen. Mit ganzen Kannen braucht man also 8 Kannen (die letzte wird nur halb leer).',
         fb=[(7.5, 'nicht aufgerundet, obwohl man nur ganze Kannen holt', '30 / 4'),
             (7, 'abgerundet: 7 Kannen reichen nur für 9 ganze Eimer', '7'),
             (14, 'Kannen und Eimer vertauscht: 10 · 4 : 3 ≈ 13,3, aufgerundet', '14')],
         r=[('30 / 4', '7.5'), ('7 * 4 / 3', '28/3')], weg=()),
    dict(q=('th', 'messen.kreisberechnung', 196), art='berichtigt', quelle='T:messen.kreisberechnung#196',
         grund='„Welches Stück ist größer?“ ohne Angabe, dass die Torten gleich hoch sind; die Option „ohne Höhe nicht sagen“ war vertretbar.',
         aenderung='Satz „Beide Torten sind gleich hoch.“ in den Text; die Option zur Höhe ist damit ein echter Fehlweg.',
         text='Stück A stammt aus einer Torte mit 26 cm Durchmesser und hat 60°. Stück B stammt aus einer Torte mit 20 cm Durchmesser und hat 90°. '
              'Beide Torten sind gleich hoch. Welches Stück ist größer?',
         w='Gegeben: A: r = 13 cm, 60°. B: r = 10 cm, 90°, beide Torten gleich hoch. Gesucht: größeres Stück. Ansatz: Bei gleicher Höhe reicht der Vergleich '
           'der Flächen α/360° · π · r². Rechnung: A: 1/6 · π · 169 ≈ 88,5 cm². B: 1/4 · π · 100 ≈ 78,5 cm². Antwort: Stück A ist größer.',
         fb=[(0, 'nur die Winkel verglichen, den Radius nicht beachtet'),
             (2, 'übersehen, dass beide Torten gleich hoch sind'),
             (3, 'Winkel und Durchmesser nur grob gegeneinander aufgerechnet, nicht die Flächen')],
         r=[('169 / 6', '169/6'), ('100 / 4', 25)], weg=()),
] + [
    dict(q=('th', 'messen.koerper_darstellung', 56), art='berichtigt', quelle='Geschwister (Test, gleicher Fehler) – zweite Fassung nach der Blindlösung',
         grund='Würfelnetz mit 2 × 2-Block: auch „überlappen …“ stimmte. Blindlösung: Die Etappe „Netze von Prismen“ lehrt zwei Grundflächen plus Streifen; '
               'Würfelnetz-Regeln, 2 × 2-Block und Würfelecke stehen nicht auf der Karte, und das Muster der Optionen war lernbar.',
         aenderung='Neue Test-Aufgabe zur Karte: Netz eines Dreiecksprismas beurteilen (zwei gleiche Grundflächen, Streifen so lang wie der Umfang); '
                   'vier gleich gebaute Optionen mit Begründung, genau eine stimmt.',
         text='Das Netz eines Prismas soll aus zwei Dreiecken mit den Seiten 3 cm, 4 cm und 5 cm und einem Streifen aus drei Rechtecken bestehen. Die Rechtecke '
              'sind 3 cm, 4 cm und 6 cm breit und je 10 cm hoch. Lässt sich daraus das Prisma falten?',
         f_ohne=['grafik'],
         a=['Ja, denn es sind zwei Dreiecke und drei Rechtecke da.', 'Nein, denn die Rechtecke müssten 5 cm hoch sein, nicht 10 cm.',
            'Nein, denn der Streifen ist 13 cm lang, der Umfang 12 cm.', 'Nein, denn ein Prisma hat immer vier Rechtecke im Streifen.'],
         o={'index': 2}, o_grund='Neue Test-Aufgabe zur Karte der Etappe (Prisma statt Würfel); richtige Option auf Platz 2.',
         w='Der Streifen muss genau einmal um die Grundfläche reichen, also so lang sein wie ihr Umfang: 3 + 4 + 5 = 12 cm. Die Rechtecke sind zusammen '
           '3 + 4 + 6 = 13 cm breit; das 6-cm-Rechteck müsste 5 cm breit sein. Darum lässt sich das Prisma nicht falten.',
         fb=[(0, 'nur die Teile gezählt, nicht geprüft, ob der Streifen zur Grundfläche passt'),
             (1, 'die Höhe des Prismas mit einer Dreiecksseite verwechselt; die Rechtecke sind so hoch wie das Prisma'),
             (3, 'an einen Quader gedacht: ein Dreiecksprisma hat drei Rechtecke im Streifen')],
         r=[('3 + 4 + 5', 12), ('3 + 4 + 6', 13)], weg=('würfel',)),
] + [
    dict(q=('th', 'stochastik.grundbegriffe', i), art='berichtigt', quelle='T:stochastik.grundbegriffe#' + str(i),
         grund='Weder Text noch Feld nennen die Form (Dezimalzahl, Prozent, Bruch); 37 % o. Ä. wird als falsch gewertet. Die Schwesteraufgaben sagen „als Dezimalzahl“.',
         aenderung='Satz „Gib sie als Dezimalzahl an.“ in den Text (wie in den Schwesteraufgaben).',
         dezimal=True) for i in (66, 77, 116, 147, 161)
] + [
    # ============================================================ Toleranz
    dict(q=('th', 'groessen.einheiten', 308), art='toleranz', quelle='T:groessen.einheiten#308',
         grund='„etwa eine halbe Stunde“, „etwa pro Minute“, aber Toleranz 1 (82–84): ein Kind mit gerundetem 80 oder 85 bekommt „falsch“.',
         aenderung='Toleranz 5 (78–88); Satz „Gib eine ganze Zahl an.“ (die neue Fassung braucht einen anderen Text, siehe README); der Lösungsweg nennt den Bereich.',
         text='Ein Kind sagt: „Bis zum Kino sind es 2,5 km, das ist ein Fußweg von etwa einer halben Stunde.“ Wie viele Meter geht man dann etwa pro Minute? '
              'Gib eine ganze Zahl an.',
         o={'wert': 83, 'toleranz': 5}, o_grund='Toleranz 1 -> 5 (Angaben sind „etwa“); Wert 83 bleibt.',
         w='2,5 km = 2 500 m in etwa 30 min: 2 500 : 30 ≈ 83 m pro Minute – das passt zu einem zügigen Fußgänger. Weil die Zeit nur „etwa“ stimmt, '
           'zählen Antworten von 78 bis 88.',
         fb=[(8, 'mit 250 m statt 2 500 m gerechnet: 250 : 30 ≈ 8', '8'),
             (42, 'mit 60 statt 30 Minuten gerechnet: 2 500 : 60 ≈ 42', '42'),
             (0.08, 'in km gerechnet: 2,5 : 30 ≈ 0,08', '0.08')],
         r=[('2500 / 30', '250/3')], weg=()),
    pi_paar('messen.kreisberechnung', 8, '2*PI*59', [('PI*59', 'π · r gerechnet statt 2 · π · r'), ('PI*59**2', 'die Fläche π · r² statt des Umfangs berechnet')],
            h='Runde erst am Ende.', quelle='T:messen.kreisberechnung#8'),
    pi_paar('messen.kreisberechnung', 14, '2*PI*70.5', [('PI*70.5', 'π · r gerechnet statt 2 · π · r'), ('PI*70.5**2', 'die Fläche π · r² statt des Umfangs berechnet')],
            quelle='T:messen.kreisberechnung#14'),
    pi_paar('messen.kreisberechnung', 18, '2*PI*74', [('PI*74', 'π · r gerechnet statt 2 · π · r'), ('PI*74**2', 'die Fläche π · r² statt des Umfangs berechnet')],
            quelle='Geschwister von #8'),
] + [pi_paar('messen.kreisberechnung', 33, 'PI*13**2', [('PI*26**2', 'den Durchmesser statt des Radius quadriert: π · d²'),
                                                         ('PI*26', 'den Umfang π · d statt der Fläche berechnet')],
             quelle='T:messen.kreisberechnung#33', art='berichtigt',
             text='Ein Kreis hat den Durchmesser 26 cm. Berechne den Flächeninhalt. Runde auf eine Nachkommastelle.',
             w_neu='r = 26 : 2 = 13 cm. A = π · 13² ≈ 530,9 cm².',
             grund='Mit π ≈ 3,14 außerhalb der Toleranz; dazu (Blindlösung) gleich dem Beispiel der Erklärung (d = 30 cm, 706,9 cm²) – abschreibbar.',
             aenderung='Durchmesser 26 cm statt 30 cm (neue Lösung 530,9 cm²); π-Satz, Toleranz und Fehlbilder neu.')
] + [pi_paar('messen.kreisberechnung', i, f'PI*{d / 2:g}**2', [(f'PI*{d}**2', 'den Durchmesser statt des Radius quadriert: π · d²'),
                                                              (f'PI*{d}', 'den Umfang π · d statt der Fläche berechnet')],
             quelle='Geschwister von #33') for i, d in ((46, 42), (47, 56))
] + [pi_paar('messen.kreisberechnung', i, f'PI*{r}**2', [(f'2*PI*{r}', 'den Umfang 2 · π · r statt der Fläche berechnet'),
                                                         (f'PI*{2 * r}**2', 'mit dem Durchmesser statt dem Radius gerechnet: π · d²')],
             quelle='T:messen.kreisberechnung#45' if i == 45 else 'Geschwister von #33/#45') for i, r in ((34, 12), (41, 17), (45, 12.7), (50, 26), (59, 14))
] + [pi_paar('messen.kreisberechnung', i, f'{a}/360*PI*{r}**2', [(f'PI*{r}**2', 'den Anteil vergessen: die ganze Kreisfläche π · r²'),
                                                                 (f'{a}/360*2*PI*{r}', 'den Anteil vom Umfang statt von der Fläche genommen')],
             quelle='π-Prüfung (rechnerisch)') for i, r, a in ((161, 15, 135), (172, 11, 300), (178, 14, 180))
] + [
    pi_paar('messen.kreisberechnung', 165, '120/360*PI*(55**2-12**2)',
            [('120/360*PI*55**2', 'den kleinen Ausschnitt (12 cm) nicht abgezogen'), ('120/360*PI*(55-12)**2', 'mit 55 − 12 = 43 cm als Radius gerechnet')],
            h='Welcher Ausschnitt wird nicht gewischt?', quelle='T:messen.kreisberechnung#165',
            text='Ein Scheibenwischer dreht sich um 120°. Vom Drehpunkt bis zur Spitze ist er 55 cm lang. Das Wischblatt beginnt erst 12 cm vom Drehpunkt '
                 'entfernt, nur das Wischblatt wischt. Wie groß ist die gewischte Fläche? Runde auf ganze cm².',
            w_neu='Großer Ausschnitt bis zur Spitze: 120/360 · π · 55². Davon der kleine Ausschnitt bis zum Beginn des Wischblatts abziehen: 120/360 · π · 12². '
              'Gewischt: 120/360 · π · (55² − 12²) = 120/360 · π · 2881 ≈ 3017 cm².',
            grund='Mit π ≈ 3,14 außerhalb der Toleranz; Tipp nannte den Kreisring (Folge-Etappe) und den Ansatz; dazu (Blindlösung) zweite Lesart beim Radius '
                  '(55 cm ab der inneren Grenze, also 67 cm).',
            aenderung='Text: Länge vom Drehpunkt bis zur Spitze (55 cm), Wischblatt ab 12 cm – Weg „großer minus kleiner Ausschnitt“ mit dem Stoff der Etappe; '
                      'π-Satz, Toleranz 2; Tipp als Frage ohne Formel.'),
] + [pi_paar('messen.kreisberechnung', i, f'PI*({R}**2-{r}**2)', [(f'PI*({R}-{r})**2', '(R − r)² statt R² − r² gerechnet'),
                                                                  (f'PI*{R}**2', 'den inneren Kreis nicht abgezogen')],
             quelle='T:messen.kreisberechnung#200' if i == 200 else 'Geschwister von #200')
     for i, R, r in ((200, 15, 8), (202, 13, 4), (207, 13, 5), (209, 15, 12), (211, 14, 2))
] + [
    pi_paar('messen.kreisberechnung', 225, '100*64+PI*32**2',
            [('100*64+PI*32**2/2', 'nur einen Halbkreis gezählt'), ('100*64+PI*64**2', 'die Breite 64 m als Radius genommen')], quelle='T:messen.kreisberechnung#225'),
    pi_paar('messen.prisma_zylinder', 181, 'PI*(25-16)*200',
            [('PI*(5-4)**2*200', '(R − r)² statt R² − r² gerechnet'), ('PI*25*200', 'das innere Loch nicht abgezogen')], quelle='T:messen.prisma_zylinder#181'),
] + [
    # ============================================================ nur Tipp (Text minimal umformuliert, siehe README: Erkennung über Frage/Antworten)
    dict(q=('th', 'groessen.proportional', 18), art='tipp', quelle='T:groessen.proportional#18',
         grund='Der Tipp fragt nach Kosten und einem festen Betrag; die Aufgabe handelt von Keksen je Packung.',
         aenderung='Tipp auf Packungen und Kekse bezogen; Text minimal: „Jede Packung“ statt „Eine Packung“.',
         text='Jede Packung enthält 16 Kekse. Ist „Anzahl Packungen → Anzahl Kekse“ proportional, und was gilt für 3 Packungen?',
         h='Frag dich: Wie viele Kekse sind in 0 Packungen? Kommt mit jeder Packung gleich viel dazu?',
         fb=[(0, '16 + 3 gerechnet statt 3 · 16'), (2, 'nicht erkannt, dass jede Packung gleich viele Kekse bringt')],
         r=[('3 * 16', 48)], weg=('was kostet nichts',)),
    dict(q=('th', 'groessen.proportional', 219), art='tipp', quelle='T:groessen.proportional#219',
         grund='Der Tipp „42 aus 30 und 18 zusammensetzen“ führt in die Irre (30 + 18 = 48); der Weg geht über 30 + 12.',
         aenderung='Tipp: „Wie viele Stück mehr sind 30 als 18 – und wie viel kosten sie mehr?“; Text minimal: „Rechne ohne …“.',
         text='Für 18 Stück zahlt man 27 €, für 30 Stück 45 €. Was kosten 42 Stück? Rechne ohne den Preis für 1 Stück.',
         h='Wie viele Stück mehr sind 30 als 18 – und wie viel kosten sie mehr?',
         fb=[(72, 'die Preise für 30 und 18 Stück addiert, obwohl 30 + 18 = 48 ist', '45 + 27'),
             (18, 'nur den Unterschied 45 € − 27 € angegeben', '45 - 27')],
         r=[('45 + (45 - 27)', 63), ('42 * 27 / 18', 63)], weg=('aus 30 und 18',)),
    dict(q=('th', 'gleichungen.formeln', 82), art='tipp', quelle='T:gleichungen.formeln#82',
         grund='Der Tipp „Prüfe mit der Probe: 240 · 7,5 : 100 = ?“ nennt das Ergebnis p = 7,5 und damit die richtige Option.',
         aenderung='Tipp ohne die Zahl 7,5; Text minimal: „Jemand stellt … um“.',
         text='Jemand stellt die Formel W = G · p : 100 nach p um: p = 100 · W : G. Stimmt das, und welches p ergibt sich für W = 18 und G = 240?',
         h='Setze W = 18 und G = 240 in die umgestellte Formel ein. Mach dann die Probe in W = G · p : 100.',
         fb=[(0, 'G und W vertauscht'), (1, 'die 100 in den Nenner gestellt'), (3, 'mal 100 vergessen: 18 : 240 = 0,075')],
         r=[('100 * 18 / 240', '7.5'), ('240 * 7.5 / 100', 18)], weg=('7,5 : 100 = ?',)),
    dict(q=('th', 'stochastik.kombinatorik', 200), art='tipp', quelle='T:stochastik.kombinatorik#200',
         grund='Der Tipp „3 Mannschaften → 3 Spiele, 4 → 6, 5 → 10“ nennt die Antwort (6 Spiele gehören zu 4 Mannschaften).',
         aenderung='Tipp ohne Zahlen; Text minimal: „Insgesamt gibt es 6 Spiele.“',
         text='Bei einem Turnier spielt jede Mannschaft genau einmal gegen jede andere. Insgesamt gibt es 6 Spiele. Wie viele Mannschaften sind es?',
         h='Rechne für kleine Mannschaftszahlen aus, wie viele Spiele es gibt.',
         fb=[(6, 'Spiele und Mannschaften verwechselt', '6'), (3, '6 : 2 gerechnet', '6 / 2'), (12, 'jedes Spiel doppelt gezählt: 4 · 3', '4 * 3')],
         r=[('4 * 3 / 2', 6)], weg=('4 → 6',)),
]

# Nur SPERREN ohne Ersatz
SPERREN = [
    dict(q=('th', 'groessen.proportional', 173), art='sperren', quelle='T:groessen.proportional#173', bb='BB5-42',
         grund='Soll „Man kann auch über eine andere Zwischenmenge rechnen“ widerspricht der Regel der Etappe dreisatz („Erst auf 1 Stück schließen“); '
               'die Zwischenmenge lehrt erst die Etappe „geschickt“. Umschreiben in derselben Etappe ginge nur als Wiedergabe der Regel.'),
]

for _p in PAARE:
    if _p.pop('dezimal', False):
        _alt = _thema(_p['q'][1])[_p['q'][2]]
        _p['text'] = _alt['f']['text'] + ' Gib sie als Dezimalzahl an.'
        _w = _alt['o']['wert']
        _num, _den = {66: (74, 200), 77: (20, 80), 116: (40, 200), 147: (2, 8), 161: (45, 360)}[_p['q'][2]]
        _p['fb'] = [(round(_w * 100, 1) if _w * 100 != int(_w * 100) else int(round(_w * 100)), 'als Prozentzahl statt als Dezimalzahl angegeben',
                     str(round(_w * 100, 1)) if _w * 100 != int(round(_w * 100)) else str(int(round(_w * 100))))]
        if _p['q'][2] == 66:
            _p['fb'].append((0.63, 'die andere Seite genommen: 126 : 200', '126 / 200'))
        else:
            _p['fb'].append((_den // _num if _den % _num == 0 else round(_den / _num, 2), 'umgekehrt geteilt: alle : günstige', f'{_den} / {_num}'))
        _p['r'] = [(f'{_num} / {_den}', str(_w))]
        _p['weg'] = ()

# Arbeitskennungen wie in der ersten Fassung (BB5-01 … BB5-41 nach der Reihenfolge, BB5-42 = #173); BB5-07, -08, -09 (Würfelnetze #57, #62, #63) sind in
# der zweiten Fassung nur-Sperren-Fälle und behalten ihre Nummer.
_NUMMER = [('funktionen.gebrochen', 123), ('gleichungen.einfach', 146), ('gleichungen.formeln', 2), ('groessen.proportional', 178),
           ('messen.kreisberechnung', 196), ('messen.koerper_darstellung', 56), ('messen.koerper_darstellung', 57), ('messen.koerper_darstellung', 62),
           ('messen.koerper_darstellung', 63)]
_nr = {k: f'BB5-{n:02d}' for n, k in enumerate(_NUMMER, 1)}
_n = len(_NUMMER)
for _p in PAARE:
    _k = (_p['q'][1], _p['q'][2])
    if _k not in _nr:
        _n += 1; _nr[_k] = f'BB5-{_n:02d}'
    _p['bb'] = _nr[_k]
assert _n == 41, _n
_GRUND_NETZ = ('Würfelnetz mit 2 × 2-Block; die Etappe „Netze von Prismen“ lehrt nur zwei Grundflächen und einen Streifen – Würfelnetz-Regeln, 2 × 2-Block '
               'und Würfelecke stehen nicht auf der Karte, das Muster der Optionen ist lernbar (Blindlösung). Der Vorrat der Etappe trägt die Sperrung.')
SPERREN = [dict(q=('th', 'messen.koerper_darstellung', i), art='sperren', quelle=f'T:messen.koerper_darstellung#{i} (zweite Fassung: nur sperren)',
                bb=_nr[('messen.koerper_darstellung', i)], grund=_GRUND_NETZ) for i in (57, 62, 63)] + SPERREN

# Dritte Fassung: sechs Vorgänger sind live schon gesperrt (freigegeben = false, Übung, Einheit 29; Auskunft des Projektleiters aus der echten
# Datenbank). Sie entfallen: keine neue Fassung, nichts sperren. Ihre Arbeitskennungen bleiben frei (BB5-22, -26, -27, -31, -32, -34).
_SCHON_GESPERRT = {'BB5-22': 16712, 'BB5-26': 4604, 'BB5-27': 16773, 'BB5-31': 16758, 'BB5-32': 16688, 'BB5-34': 16790}
ENTFALLEN = [dict(bb=_p['bb'], quelle=_p['quelle'], thema=_p['q'][1], index_in_datei=_p['q'][2], kennnummer_live=_SCHON_GESPERRT[_p['bb']],
                  art_vorher=_p['art'], grund='schon gesperrt, entfällt (live freigegeben = false; keine neue Fassung, nichts sperren)')
             for _p in PAARE if _p['bb'] in _SCHON_GESPERRT]
assert len(ENTFALLEN) == 6, [x['bb'] for x in ENTFALLEN]
PAARE = [_p for _p in PAARE if _p['bb'] not in _SCHON_GESPERRT]
