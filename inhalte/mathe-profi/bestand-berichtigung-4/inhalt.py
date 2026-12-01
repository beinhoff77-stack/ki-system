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
"""


def z(x):
    """Zahl wie im Bestand: ganze Zahl, Minus als „−“."""
    assert x == int(x), x
    x = int(x)
    return f'−{-x}' if x < 0 else str(x)


def umdrehen(idx, a, b, k, art, plan):
    """Auftragspunkt 1. plan = Liste der vier Optionsarten in der Reihenfolge des Vorgängers (die richtige bleibt auf ihrem Platz):
       K richtig (Ergebnisse, Zeichen umgedreht)        A Ergebnisse richtig, Zeichen NICHT umgedreht
       B mit |k| statt k gerechnet, Zeichen umgedreht    F Zahlen nicht mitgerechnet, nur das Zeichen umgedreht
       L nur die linke Seite gerechnet, Zeichen umgedreht (nur dort, wo B und F zusammenfallen: k = −1)"""
    rech = (lambda x, f: x * f) if art == 'mal' else (lambda x, f: x / f)
    p, q = rech(a, k), rech(b, k)
    pb, qb = rech(a, -k), rech(b, -k)
    opt = {'K': f'{z(p)} > {z(q)}', 'A': f'{z(p)} < {z(q)}', 'B': f'{z(pb)} > {z(qb)}', 'F': f'{z(a)} > {z(b)}', 'L': f'{z(p)} > {z(b)}'}
    zeichen = '·' if art == 'mal' else ':'
    fbtext = {'A': f'richtig gerechnet ({z(a)} {zeichen} ({z(k)}) = {z(p)}, {z(b)} {zeichen} ({z(k)}) = {z(q)}), aber das Zeichen < nicht umgedreht',
              'B': f'{"mit" if art == "mal" else "durch"} {z(-k)} statt {"mit" if art == "mal" else "durch"} ({z(k)}) gerechnet '
                   f'({z(pb)} und {z(qb)}) und das Zeichen trotzdem umgedreht',
              'F': f'die Zahlen {z(a)} und {z(b)} nicht {"malgenommen" if art == "mal" else "geteilt"}, nur das Zeichen umgedreht',
              'L': f'nur die linke Seite {"mit" if art == "mal" else "durch"} ({z(k)}) gerechnet, die {z(b)} rechts nicht, und das Zeichen umgedreht'}
    falsch = [opt[t] for t in plan if t != 'K']
    w = (f'{z(a)} → {z(p)} und {z(b)} → {z(q)}. {z(p)} liegt rechts von {z(q)} auf dem Zahlenstrahl, also {z(p)} > {z(q)}. Das Zeichen hat sich umgedreht. '
         f'Die anderen drei Aussagen sind falsch: {", ".join(falsch[:-1])} und {falsch[-1]}.')
    r = [(f'({a}) * ({k})' if art == 'mal' else f'({a}) / ({k})', p), (f'({b}) * ({k})' if art == 'mal' else f'({b}) / ({k})', q)]
    d = dict(q=('th', 'gleichungen.ungleichungen', idx), gruppe='1', um=(a, b, k, art),
             grund='Zwei Optionen sind wahre Aussagen über Zahlen (Vorgabe 10: genau eine richtige Option).',
             aenderung='Die wahre falsche Option und die Option mit „=“ durch zwei echte Fehlwege ersetzt (Vorzeichen des Faktors vergessen, '
                       'Zahlen nicht mitgerechnet); jede falsche Option ist jetzt eine falsche Aussage. Lösungsweg nennt die drei falschen.',
             a=[opt[t] for t in plan], w=w, r=r, weg=(f'{z(p)} = {z(q)}',),
             fb=[(i, fbtext[t]) for i, t in enumerate(plan) if t != 'K'])
    return d


PAARE = [
    # ===================================================================== 1: gleichungen.ungleichungen, Karte umdrehen (8)
    umdrehen(48, -6, -3, -2, 'mal', 'KBFA'),
    umdrehen(53, 1, 9, -1, 'mal', 'KFAL'),
    umdrehen(61, 2, 5, -5, 'mal', 'KFBA'),            # Pool test (einzige reguläre Test-Aufgabe der Etappe)
    umdrehen(62, 2, 3, -2, 'mal', 'AKFB'),
    umdrehen(64, -8, 0, -4, 'teile', 'KABF'),
    umdrehen(66, 3, 9, -5, 'mal', 'FBKA'),
    umdrehen(69, -12, 3, -3, 'teile', 'BKAF'),
    umdrehen(77, -9, 12, -3, 'teile', 'AFBK'),
    # ===================================================================== 2: funktionen.grundbegriffe [83]
    dict(q=('th', 'funktionen.grundbegriffe', 83), gruppe='2', weg=('mindestens 2 €',),
         grund='Zwei Optionen sind wahr: „mindestens 2 €“ stimmt auch (der Preis ist sogar mindestens 4 €); Vorgabe 10.',
         aenderung='Option 1 durch einen echten Fehlweg ersetzt (Grundpreis und Kilometerpreis zu einem festen Preis 6 € zusammengezählt).',
         a=['Falsch: Der Preis liegt immer zwischen 0 € und 4 €.', 'Falsch: Der Preis ist immer 6 €, weil 4 € + 2 € = 6 € sind.',
            'Falsch: Der Preis ist mindestens 4 €, weil der Grundpreis immer anfällt.', 'Richtig.'],
         fb=[(0, 'den Grundpreis 4 € als höchsten statt als kleinsten Preis genommen'),
             (1, 'Grundpreis und Kilometerpreis zu einem festen Preis zusammengezählt, als ob jede Fahrt genau 1 km lang wäre'),
             (3, 'übersehen, dass der Grundpreis immer anfällt; weniger als 4 € kommt nie heraus')],
         r=[('4 + 2 * 0', 4), ('4 + 2 * 1', 6), ('4 + 2 * 1/2', 5)]),
    # ===================================================================== 3: gleichungen.ungleichungen [311]
    dict(q=('th', 'gleichungen.ungleichungen', 311), gruppe='3', weg=('abrunden', 'nachkommastelle', 'toleranz'),
         grund='32,7 ist exakt, der Text verlangt trotzdem „abrunden“, und die Toleranz 0,1 nimmt auch 32,8 an, obwohl 73 + 10 · 32,8 = 401 kg zu schwer ist.',
         aenderung='Rundungssatz gestrichen, Toleranz gestrichen (Lösung 32,7 kg genau); Lösungsweg führt k ein.',
         text='Ein Aufzug trägt höchstens 400 kg. Eine Person (73 kg) will 10 gleich schwere Kisten mitnehmen. Wie schwer darf eine Kiste höchstens sein?',
         o={'wert': 32.7, 'einheit': 'kg'}, c='(400 - 73) / 10',
         o_grund='Toleranz 0,1 gestrichen: Sie nahm 32,8 kg an, das ist zu schwer (73 + 328 = 401 > 400). Der Wert 32,7 bleibt.',
         w='Eine Kiste wiegt k kg. Gegeben: 73 + 10k ≤ 400. Gesucht: größtes k. Rechnung: 10k ≤ 327, also k ≤ 32,7. '
           'Antwort: Eine Kiste darf höchstens 32,7 kg wiegen.',
         fb=[(32, 'auf ganze kg abgerundet, obwohl ein Gewicht keine Stückzahl ist; 32,7 kg sind erlaubt', '32'),
             (40, 'die Person vergessen: 400 : 10', '400 / 10'),
             (47.3, 'das Gewicht der Person dazugezählt statt abgezogen: (400 + 73) : 10', '(400 + 73) / 10')],
         r=[('73 + 10 * 32.7', 400), ('73 + 10 * 32.8', 401)]),
    # ===================================================================== 4: gleichungen.ungleichungen [184]
    dict(q=('th', 'gleichungen.ungleichungen', 184), gruppe='4', weg=('mitfahren', 'und nacht'),
         grund='„18 € pro Person und Nacht“, aber die Zahl der Nächte fehlt (der Lösungsweg rechnet mit einer Nacht); der Tipp spricht von „mitfahren“.',
         aenderung='„für eine Nacht“ in den Text, Preis „18 € pro Person“; Tipp auf „übernachten“; Lösungsweg führt x ein und rechnet 370 : 18 ≈ 20,6.',
         text='Eine Jugendgruppe übernachtet für eine Nacht: 18 € pro Person, dazu einmal 40 € Endreinigung. Es stehen 410 € zur Verfügung. '
              'Wie viele Personen können höchstens übernachten?',
         h='Kann eine halbe Person übernachten?',
         w='Gegeben: x Personen, 40 + 18x ≤ 410. Gesucht: größte Personenzahl. Ansatz: Umformen und auf ganze Personen abrunden. '
           'Rechnung: 18x ≤ 370, also x ≤ 370 : 18 ≈ 20,6. Antwort: Höchstens 20 Personen.',
         fb=[(21, 'aufgerundet: 370 : 18 ≈ 20,6 → 21; 21 Personen kosten 40 + 378 = 418 €', '21'),
             (22, 'die Endreinigung vergessen: 410 : 18 ≈ 22,8, abgerundet', '410 // 18'),
             (25, 'die Endreinigung dazugezählt statt abgezogen: (410 + 40) : 18', '(410 + 40) / 18')],
         r=[('40 + 18 * 20', 400), ('40 + 18 * 21', 418), ('(410 - 40) // 18', 20)]),
    # ===================================================================== 5: funktionen.grundbegriffe [254]
    dict(q=('th', 'funktionen.grundbegriffe', 254), gruppe='5', weg=('graph', '9 uhr', '450 m', 'danach'),
         grund='„Der Graph … zeigt“ ohne Grafik (R2/Vorgabe 4), zwei Störangaben (9 Uhr, 450 m) und „danach geht es gleichmäßig weiter“ ohne Rate.',
         aenderung='Ohne Graph-Verweis; „ab 2 h gleichmäßig, in jeder Stunde gleich viele km“, so ist die Rate aus den zwei Angaben bestimmt; Störangaben gestrichen.',
         text='Eine Wanderin hat nach 2 h 8 km geschafft und nach 3 h 11 km. Ab 2 h geht sie gleichmäßig weiter, in jeder Stunde gleich viele km. '
              'Wie viele km hat sie nach 5 h geschafft?',
         h='Wie viele km schafft sie in einer Stunde?',
         w='Gegeben: 2 h → 8 km, 3 h → 11 km, ab 2 h gleichmäßig. Gesucht: Weg nach 5 h. Ansatz: km pro Stunde bestimmen, fortsetzen. '
           'Rechnung: 11 − 8 = 3 km pro Stunde; 11 + 2 · 3 = 17. Antwort: Nach 5 h sind es 17 km.',
         fb=[(20, 'mit dem Tempo der ersten 2 Stunden gerechnet: 8 : 2 · 5', '8 / 2 * 5'),
             (14, 'nur eine Stunde weitergerechnet: 11 + 3', '11 + 3'),
             (23, 'von 8 km aus fünf statt drei Stunden weitergerechnet: 8 + 5 · 3', '8 + 5 * 3')],
         r=[('11 - 8', 3), ('8 + 3 * 3', 17), ('11 + 2 * (11 - 8)', 17)]),
    # ===================================================================== 6: zahlen.intervalle [57]
    dict(q=('th', 'zahlen.intervalle', 57), gruppe='6', weg=('an einer grenze', 'falsche richtung'),
         grund='Die richtige Option sagt, die Klammer „an einer Grenze“ sei falsch; bei ]−9; 6[ statt [−9; 6] sind aber beide Klammern falsch.',
         aenderung='Richtige Option: „beide Klammern zeigen nach außen“ (Wörter der Karte); Lösungsweg erklärt beide Grenzen.',
         a=['Falsch: richtig ist [−9; 6[.', 'Falsch: richtig ist ]−9; 6].', 'Falsch: beide Klammern zeigen nach außen, richtig ist [−9; 6].', 'Richtig.'],
         w='−9 ≤ x ≤ 6: Beide Grenzen gehören dazu, also zeigen beide Klammern nach innen: [−9; 6]. Bei ]−9; 6[ zeigen beide nach außen.',
         fb=[(0, 'nur die Klammer bei −9 berichtigt; die Klammer bei 6 zeigt weiter nach außen, obwohl 6 dazugehört'),
             (1, 'nur die Klammer bei 6 berichtigt; die Klammer bei −9 zeigt weiter nach außen, obwohl −9 dazugehört'),
             (3, '≤ wie < gelesen: die Grenzen −9 und 6 ausgeschlossen')],
         r=[('-9', -9), ('6', 6)]),
]
