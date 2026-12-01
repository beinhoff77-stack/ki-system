"""Bestands-Berichtigung 4: die neuen Texte, Hinweise, Lösungswege, Optionen und Fehlbilder (nur Daten; gelesen von bauen.py und nachrechnen.py).

Quelle der Funde: ../lesepruefung-bestand-2-kind2.md (echte Mängel, Klasse 8). Alle Vorgänger sind Themen-Aufgaben (inhalte/themen/<thema>.json).

Je Paar:
  q      ('th', thema, index)  = Themen-Aufgabe inhalte/themen/<thema>.json, aufgaben[index]
  gruppe Nummer des Auftragspunkts (1 umdrehen zwei wahre Optionen, 2 Taxi, 3 Aufzug, 4 Übernachtung, 5 Wanderung, 6 Intervallklammern)
  grund  was am Vorgänger falsch war (ein Satz); aenderung  was geändert ist (ein Satz)
  text / h / w / a   neuer Aufgabentext, Hinweis, Lösungsweg, Optionen (fehlt = wie beim Vorgänger)
  o, c   neue Lösung bzw. neuer Rechenausdruck (nur wo ausdrücklich nötig: BB4-10, Toleranz gestrichen; o_grund begründet es)
  fb     neue Fehlbilder (Themen-Aufgaben hatten keine):
           zahl     (antwort, beschreibung, rechnung)
           auswahl  (index, beschreibung)                      – antwort = Optionstext
  r      Nachrechnung (Ausdruck, Wert): Lösung, Zwischenergebnisse im Text/Lösungsweg und Sachlage
  weg    Wörter, die im neuen Text, Hinweis, Lösungsweg, in Optionen und Fehlbildern NICHT mehr stehen dürfen
  um     nur Auftragspunkt 1: (a, b, faktor, art) der Vorlage „Es gilt a < b. Multipliziere/Teile …“ – nachrechnen.py rechnet daraus jede Option nach
  bb     Arbeitskennung, wo sie nicht der laufenden Nummer folgt (BB4-11 und BB4-12 sind nur-Sperren-Fälle, Liste SPERREN unten)

Zweite Fassung nach der Blindlösung (01.12.): Auftragspunkt 1 neu gebaut, BB4-03 anspruchsvoller, BB4-09/-10/-13 angepasst, BB4-11/-12 nur sperren.
"""


def z(x):
    """Zahl wie im Bestand: ganze Zahl, Minus als „−“."""
    assert x == int(x), x
    x = int(x)
    return f'−{-x}' if x < 0 else str(x)


def umdrehen(idx, a, b, k, art, plan, grund_zusatz='', tipp=False, rel0='<'):
    """Auftragspunkt 1 (zweite/dritte Fassung nach den Blindlösungen). Gefragt ist nach dem ERGEBNIS der Umformung („Welche Ungleichung kommt heraus?“).
    rel0 = Zeichen der Ausgangsungleichung („<“, „>“ oder „≤“; dritte Fassung: in BB4-05 und BB4-08 „>“, damit „das Ergebnis hat immer >“ kein Ratemuster
           ist; vierte Fassung: BB4-03 (Test) „≤“ – die Wortliste der Karte nennt „aus ≤ wird ≥“).
    plan = vier Optionsarten in der Reihenfolge der Optionen (K bleibt auf dem Platz der richtigen Option des Vorgängers):
       K  Ergebnis: beide Seiten gerechnet, Zeichen umgedreht (als Aussage wahr)
       A  beide Seiten richtig gerechnet, Zeichen NICHT umgedreht (als Aussage falsch)
       C  das Minus des Faktors übersehen: mit |k| gerechnet und darum nicht umgedreht (als Aussage immer wahr, entsteht aber nicht)
       D  nur eine Seite gerechnet (die erste wahre von: links/umgedreht, rechts/umgedreht, links/nicht umgedreht, rechts/nicht umgedreht);
          gibt es keine wahre, dann die Ausgangsungleichung unverändert (als Aussage wahr)
       X  Zeichen umgedreht, aber beim Rechnen der LINKEN Seite das Vorzeichen falsch (dritte Fassung)
       Y  Zeichen umgedreht, aber beim Rechnen der RECHTEN Seite das Vorzeichen falsch (dritte Fassung)
    nachrechnen.py prüft: genau eine Option ist das Ergebnis, mindestens eine falsche Option ist als Aussage wahr, und mindestens eine falsche Option
    trägt dasselbe Zeichen wie das Ergebnis."""
    um = {'<': '>', '>': '<', '≤': '≥', '≥': '≤'}[rel0]
    cmp = {'<': lambda x, y: x < y, '>': lambda x, y: x > y, '≤': lambda x, y: x <= y, '≥': lambda x, y: x >= y}
    rech = (lambda x, f: x * f) if art == 'mal' else (lambda x, f: x / f)
    p, q = rech(a, k), rech(b, k)
    pc, qc = rech(a, -k), rech(b, -k)
    zeichen = '·' if art == 'mal' else ':'
    wie = 'mal' if art == 'mal' else 'durch'
    opt = {'K': f'{z(p)} {um} {z(q)}', 'A': f'{z(p)} {rel0} {z(q)}', 'C': f'{z(pc)} {rel0} {z(qc)}',
           'X': f'{z(-p)} {um} {z(q)}', 'Y': f'{z(p)} {um} {z(-q)}'}
    links, rechts = f'{z(a)} {zeichen} ({z(k)}) = {z(p)}', f'{z(b)} {zeichen} ({z(k)}) = {z(q)}'
    kand = [(f'{z(p)} {um} {z(b)}', cmp[um](p, b), f'nur die linke Seite gerechnet ({links}), die {z(b)} rechts nicht, und das Zeichen umgedreht'),
            (f'{z(a)} {um} {z(q)}', cmp[um](a, q), f'nur die rechte Seite gerechnet ({rechts}), die {z(a)} links nicht, und das Zeichen umgedreht'),
            (f'{z(p)} {rel0} {z(b)}', cmp[rel0](p, b), f'nur die linke Seite gerechnet ({links}), die {z(b)} rechts nicht, Zeichen nicht umgedreht'),
            (f'{z(a)} {rel0} {z(q)}', cmp[rel0](a, q), f'nur die rechte Seite gerechnet ({rechts}), die {z(a)} links nicht, Zeichen nicht umgedreht'),
            (f'{z(a)} {rel0} {z(b)}', True, 'nichts gerechnet, die Ausgangsungleichung abgeschrieben')]
    if 'D' in plan:
        d_opt, _, d_fb = next(x for x in kand if x[1] and x[0] not in (opt['K'], opt['A'], opt['C']) and x[0] != f'{z(q)} {rel0} {z(p)}')
        opt['D'] = d_opt
    fbtext = {'A': f'richtig gerechnet ({links}, {rechts}), aber das Zeichen {rel0} nicht umgedreht',
              'C': f'das Minus übersehen: {wie} {z(-k)} statt {wie} ({z(k)}) gerechnet ({z(pc)} und {z(qc)}) und darum das Zeichen nicht umgedreht',
              'X': f'Zeichen umgedreht, aber links das Vorzeichen falsch: {z(a)} {zeichen} ({z(k)}) als {z(-p)} statt {z(p)} gerechnet',
              'Y': f'Zeichen umgedreht, aber rechts das Vorzeichen falsch: {z(b)} {zeichen} ({z(k)}) als {z(-q)} statt {z(q)} gerechnet'}
    if 'D' in plan: fbtext['D'] = d_fb
    tun = f'Multipliziere beide Seiten mit ({z(k)}).' if art == 'mal' else f'Teile beide Seiten durch ({z(k)}).'
    text = f'Es gilt {z(a)} {rel0} {z(b)}. {tun} Welche Ungleichung kommt heraus?'
    regel = 'Mal eine negative Zahl' if art == 'mal' else 'Teilen durch eine negative Zahl'
    w = f'{links} und {rechts}. {regel} dreht das Zeichen um: aus {rel0} wird {um}. Es kommt {z(p)} {um} {z(q)} heraus.'
    r = [(f'({a}) * ({k})' if art == 'mal' else f'({a}) / ({k})', p), (f'({b}) * ({k})' if art == 'mal' else f'({b}) / ({k})', q)]
    assert len(set(opt[t] for t in plan)) == 4, plan
    d = dict(q=('th', 'gleichungen.ungleichungen', idx), gruppe='1', um=(a, b, k, art, rel0),
             grund='Zwei Optionen sind wahre Aussagen über Zahlen (Vorgabe 10); nach der ersten Fassung: ohne die Regel lösbar (nur die richtige war wahr).'
                   + grund_zusatz,
             aenderung='Gefragt ist jetzt nach dem Ergebnis der Umformung („Welche Ungleichung kommt heraus?“). Falsche Optionen: Zeichen nicht umgedreht; '
                       'Minus des Faktors übersehen (als Aussage wahr); nur eine Seite gerechnet, Vorzeichen einer Seite falsch bzw. Ausgangsungleichung.',
             text=text, a=[opt[t] for t in plan], w=w, r=r, weg=(f'{z(p)} = {z(q)}', 'was stimmt'),
             fb=[(i, fbtext[t]) for i, t in enumerate(plan) if t != 'K'])
    if tipp:   # nur wo der Vorgänger einen Tipp hatte (Übung); der alte („vergleiche auf dem Zahlenstrahl“) führte zum bloßen Vergleichen
        d['h'] = ('Rechne beide Seiten aus. Was passiert mit dem Zeichen, wenn du mit einer negativen Zahl malnimmst?' if art == 'mal' else
                  'Rechne beide Seiten aus. Was passiert mit dem Zeichen, wenn du durch eine negative Zahl teilst?')
    return d


PAARE = [
    # ===================================================================== 1: gleichungen.ungleichungen, Karte umdrehen (8)
    umdrehen(48, -6, -3, -2, 'mal', 'KCDA', tipp=True),
    umdrehen(53, 1, 9, -1, 'mal', 'KDAC', tipp=True),
    # Pool test (einzige reguläre Test-Aufgabe der Etappe): nach der Blindlösung die anspruchsvollste der Gruppe – Teilen durch eine negative Zahl,
    # negativer Startwert links, Ergebnis mit gemischten Vorzeichen (vorher: 2 < 5 mal (−5))
    # vierte Fassung: Start mit „≤“ (Karte: „aus ≤ wird ≥“), damit der Test nicht der leichteste der Gruppe ist (Start „<“ wie das Kartenbeispiel). Kein
    # Distraktor „3 > −2“: der folgt aus −12 ≤ 8 ebenfalls und wäre zu nah an einer zweiten richtigen Lesart; stattdessen Vorzeichenfehler mit „≥“.
    umdrehen(61, -12, 8, -4, 'teile', 'KACY', rel0='≤', grund_zusatz=' Als Test-Aufgabe nicht die anspruchsvollste der Etappe (2 < 5 mal (−5)).'),
    umdrehen(62, 2, 3, -2, 'mal', 'AKDC'),
    # dritte Fassung: rechte Seite war 0 und die richtige Option die einzige mit „>“ -> neuer Start mit „>“ (Ergebnis mit „<“), die Lösung ändert sich
    umdrehen(64, 6, -10, -2, 'teile', 'KACX', rel0='>', grund_zusatz=' Dritte Fassung: richtige Option war die einzige mit „>“, rechte Seite 0 machte sie durchsichtig.'),
    umdrehen(66, 3, 9, -5, 'mal', 'DCKA'),
    umdrehen(69, -12, 3, -3, 'teile', 'CKDA'),
    umdrehen(77, 12, -9, -3, 'teile', 'ACYK', tipp=True, rel0='>',
             grund_zusatz=' Dritte Fassung: richtige Option war die einzige mit „>“; jetzt Start mit „>“.'),
    # ===================================================================== 2: funktionen.grundbegriffe [83]
    dict(q=('th', 'funktionen.grundbegriffe', 83), gruppe='2', weg=('mindestens 2 €',),
         grund='Zwei Optionen sind wahr: „mindestens 2 €“ stimmt auch (der Preis ist sogar mindestens 4 €); Vorgabe 10. Nach der ersten Fassung: '
               'die richtige Option war die längste, und der Text sagte nicht, dass der Grundpreis auch bei sehr kurzer Fahrt anfällt.',
         aenderung='Text: „Den Grundpreis zahlt man bei jeder Fahrt, auch bei einer sehr kurzen.“ Vier gleich gebaute, etwa gleich lange Optionen '
                   '(je ein Urteil über den Preis, keine Begründung); „mindestens 2 €“ ersetzt durch „immer genau 6 €“ (4 € + 2 € als fester Preis).',
         text='Ein Taxi kostet 4 € Grundpreis und 2 € pro km. Den Grundpreis zahlt man bei jeder Fahrt, auch bei einer sehr kurzen. '
              'Jemand sagt über die Wertemenge von Strecke → Preis: „Der Preis kann jeden Betrag ab 0 € annehmen.“ Was stimmt?',
         a=['Falsch: Er liegt immer zwischen 0 € und 4 €.', 'Falsch: Er beträgt immer genau 6 €.', 'Falsch: Er beträgt immer mindestens 4 €.',
            'Richtig: Auch 1 € oder 2 € sind möglich.'],
         w='Gegeben: Preis = 4 + 2x bei x km, der Grundpreis fällt bei jeder Fahrt an. Gesucht: richtige Wertemenge. Ansatz: Kleinsten Preis bestimmen. '
           'Rechnung: Bei einer sehr kurzen Fahrt kostet es fast genau 4 €; mit jedem km wird es teurer. Antwort: Der Preis ist mindestens 4 €; '
           'die Aussage ist falsch.',
         fb=[(0, 'den Grundpreis 4 € als höchsten statt als kleinsten Preis genommen'),
             (1, 'Grundpreis und Kilometerpreis zu einem festen Preis 4 € + 2 € = 6 € zusammengezählt, als ob jede Fahrt genau 1 km lang wäre'),
             (3, 'übersehen, dass der Grundpreis immer anfällt; weniger als 4 € kommt nie heraus')],
         r=[('4 + 2 * 0', 4), ('4 + 2 * 1', 6), ('4 + 2 * 1/2', 5)]),
    # ===================================================================== 3: gleichungen.ungleichungen [311]
    dict(q=('th', 'gleichungen.ungleichungen', 311), gruppe='3', weg=('abrunden', 'toleranz'),
         grund='32,7 ist exakt, der Text verlangt trotzdem „abrunden“, und die Toleranz 0,1 nimmt auch 32,8 an, obwohl 73 + 10 · 32,8 = 401 kg zu schwer ist.',
         aenderung='Rundungssatz durch „Gib das Gewicht auf eine Nachkommastelle genau an.“ ersetzt (ohne „abrunden“), Toleranz gestrichen (Lösung 32,7 kg genau); Lösungsweg führt k ein.',
         text='Ein Aufzug trägt höchstens 400 kg. Eine Person (73 kg) will 10 gleich schwere Kisten mitnehmen. Wie schwer darf eine Kiste höchstens sein? '
              'Gib das Gewicht auf eine Nachkommastelle genau an.',
         o={'wert': 32.7, 'einheit': 'kg'}, c='(400 - 73) / 10',
         o_grund='Toleranz 0,1 gestrichen: Sie nahm 32,8 kg an, das ist zu schwer (73 + 328 = 401 > 400). Der Wert 32,7 bleibt.',
         w='Eine Kiste wiegt k kg. Gegeben: 73 + 10k ≤ 400. Gesucht: größtes k. Rechnung: 10k ≤ 327, also k ≤ 32,7. '
           'Antwort: Eine Kiste darf höchstens 32,7 kg wiegen.',
         fb=[(32, 'auf ganze kg abgerundet, obwohl ein Gewicht keine Stückzahl ist; 32,7 kg sind erlaubt', '32'),
             (40, 'die Person vergessen: 400 : 10', '400 / 10'),
             (47.3, 'das Gewicht der Person dazugezählt statt abgezogen: (400 + 73) : 10', '(400 + 73) / 10')],
         r=[('73 + 10 * 32.7', 400), ('73 + 10 * 32.8', 401)]),
    # ===================================================================== 6: zahlen.intervalle [57]
    dict(q=('th', 'zahlen.intervalle', 57), gruppe='6', bb='BB4-13', weg=('an einer grenze', 'falsche richtung'),
         grund='Die richtige Option sagt, die Klammer „an einer Grenze“ sei falsch; bei ]−9; 6[ statt [−9; 6] sind aber beide Klammern falsch. Nach der '
               'ersten Fassung: die richtige Option war die längste und die einzige mit Begründung.',
         aenderung='Vier gleich gebaute Optionen („Falsch: richtig ist …“ bzw. „Richtig: es bleibt …“, je eine Schreibweise, keine Begründung); '
                   'der Lösungsweg erklärt beide Grenzen (beide Klammern zeigen nach außen).',
         a=['Falsch: richtig ist [−9; 6[.', 'Falsch: richtig ist ]−9; 6].', 'Falsch: richtig ist [−9; 6].', 'Richtig: es bleibt ]−9; 6[.'],
         w='−9 ≤ x ≤ 6: Beide Grenzen gehören dazu, also zeigen beide Klammern nach innen: [−9; 6]. Bei ]−9; 6[ zeigen beide nach außen.',
         fb=[(0, 'nur die Klammer bei −9 berichtigt; die Klammer bei 6 zeigt weiter nach außen, obwohl 6 dazugehört'),
             (1, 'nur die Klammer bei 6 berichtigt; die Klammer bei −9 zeigt weiter nach außen, obwohl −9 dazugehört'),
             (3, '≤ wie < gelesen: die Grenzen −9 und 6 ausgeschlossen')],
         r=[('-9', -9), ('6', 6)]),
]

# Nur SPERREN, ohne Ersatz (Entscheidung nach der Blindlösung): die Aufgabe prüft nicht die Fähigkeit ihrer Etappe. Der Vorrat der Etappe trägt das
# (Nachweis in bauen.py aus dem Bestand, im Paket an der Datenbank: Lernkarten-Regeln vorher = nachher).
SPERREN = [
    dict(q=('th', 'gleichungen.ungleichungen', 184), gruppe='4', bb='BB4-11',
         grund='Steht unter der Etappe intervall, verlangt aber kein Intervall, sondern die Sachaufgaben-Fähigkeit (größte ganze Personenzahl); dazu fehlte die '
               'Zahl der Nächte, und der Tipp sprach von „mitfahren“ (Blindlösung, zweite Fassung).'),
    dict(q=('th', 'funktionen.grundbegriffe', 254), gruppe='5', bb='BB4-12',
         grund='Steht unter graph_lesen, hat aber keinen Graphen und prüft gleichmäßiges Weiterrechnen, das die Karten nicht lehren; dazu Störangaben '
               '(Blindlösung, zweite Fassung).'),
]
