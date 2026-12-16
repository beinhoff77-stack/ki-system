"""Ganze Zahlen subtrahieren, Nacharbeit „Abziehen einer negativen Zahl“ (Vorschlag, nichts eingespielt).

Enthält an EINER Stelle
  KARTE      die neuen Wortlaute der Erklärkarte (Etappe `subtrahieren`: einstieg, regel, schritte, fehler, woerter; bild und fehler_bild bleiben),
  ALLE       17 neue Aufgaben: 16 Übungen (8 je Etappe `subtrahieren` und `umkehraufgabe`) und GENAU EINE Ersatz-Testaufgabe (Pool test, Etappe `subtrahieren`)
  NEU        die 16 Übungen,
  ERSATZ_TEST die eine Test-Aufgabe; sie ERSETZT die bisherige Test-Aufgabe der Etappe `subtrahieren` (Abstand −7 und 25), die Zahl der Test-Aufgaben je Etappe bleibt 1
             (Auflage des Prüfers; tools/vtest_pruefen.py bricht bei mehreren Test-Aufgaben je Etappe ab),
  FEHLBILD   je Aufgabe die Fehlbilder (typische falsche Antworten mit Rückmeldungstext),
  anhaengen  hängt NEU an die fertige Themen-Datei an und tauscht die alte Test-Aufgabe gegen ERSATZ_TEST (wie _frisch_2211.py: sonst nichts Bestehendes ändern; zweiter Lauf ändert nichts).

Alle Lösungen und alle Fehlbild-Antworten werden hier aus dem Rechenausdruck `c` berechnet (Ganzzahlen, exakt); nichts ist von Hand eingetragen.
Der Modul rechnet beim Import nach (assert) und bricht bei jedem Widerspruch ab.
Beschreibung, Wortlaute, Auswirkungen: inhalte/plan/ganz-subtrahieren-nacharbeit.md.
"""
import json
from pathlib import Path

THEMEN = Path(__file__).resolve().parent.parent / 'themen'
THEMA = 'zahlen.ganz'

# ---------------------------------------------------------------- Erklärkarte (Etappe subtrahieren)
GERADE = {'typ': 'zahlenstrahl', 'start': -10, 'ende': 10, 'abschnitte': 20, 'beschriftet': 'anfang_ende'}

KARTE = {
    'einstieg': 'Du hast 5 € und gibst 2 € aus: 5 − 2 = 3. Abziehen heißt ⟦subtrahieren⟧. Aber was ergibt 5 − (−2)?',
    'regel': 'Minus eine Zahl heißt: plus die ⟦Gegenzahl⟧. Aus − (−3) wird + 3. Erst umschreiben, dann rechnen: 5 − (−3) = 5 + 3.',
    'schritte': [
        {'text': '3 − 8: Von 3 gehst du 8 Schritte nach links, zu ⟦−5⟧.',
         'bild': {'punkte': [{'wert': 3, 'name': 'Start'}, {'wert': -5, 'name': 'Ziel'}], 'boegen': [{'von': 3, 'bis': -5, 'name': '−8'}]}},
        {'text': 'Beobachte: Wird die abgezogene Zahl um 1 kleiner, wird das Ergebnis um 1 größer.',
         'bild': {'typ': 'tabelle', 'kopf': ['Rechnung', '5 − 2', '5 − 1', '5 − 0', '5 − (−1)', '5 − (−2)'], 'zeilen': [['Ergebnis', '3', '4', '5', '6', '7']]}},
        {'text': 'Also gilt 5 − (−2) = 5 + 2 = ⟦7⟧: Minus minus wird plus.',
         'bild': {**GERADE, 'punkte': [{'wert': 5, 'name': 'Start'}, {'wert': 7, 'name': 'Ziel'}], 'boegen': [{'von': 5, 'bis': 7, 'name': '+2'}]}},
        {'text': 'Nach 3 € Abo-Gebühr bleiben 5 €. Gebühr erlassen: 5 − (−3) = ⟦8 €⟧.',
         'bild': {**GERADE, 'punkte': [{'wert': 5, 'name': 'Start'}, {'wert': 8, 'name': 'Ziel'}], 'boegen': [{'von': 5, 'bis': 8, 'name': '+3'}]}},
        {'text': '−4 − (−6): Erst umschreiben zu −4 + 6, dann rechnen. Ergebnis: ⟦2⟧.',
         'bild': {**GERADE, 'punkte': [{'wert': -4, 'name': 'Start'}, {'wert': 2, 'name': 'Ziel'}], 'boegen': [{'von': -4, 'bis': 2, 'name': '+6'}]}},
    ],
    'fehler': '5 − (−3) = 2 ist falsch: Die Gebühr fällt weg. Du hast 3 € mehr. Aus −18 − (−21) wird −18 + 21 = 3.',
    'woerter': [['subtrahieren', 'minus rechnen, abziehen'], ['5 − (−3)', 'gelesen „fünf minus minus drei“: Die −3 wird abgezogen'],
                ['erlassen', 'Du musst einen Betrag nicht mehr bezahlen.']],
}
KARTE_FELDER = ('einstieg', 'regel', 'schritte', 'fehler', 'woerter')   # Reihenfolge der Felder im Paket
LERNZIEL = 'subtrahieren'

# ---------------------------------------------------------------- Hilfen
FEHLFAELLE = {'nicht_gedreht', 'betraege_addiert', 'vorzeichen_verloren', 'klammer_nicht_beachtet', 'alle_addiert', 'nicht_umgekehrt', 'falsch_umgekehrt',
              'rechnung_stimmt', 'minus_vor_klammer_vergessen', 'vertauscht', 'zahlen_addiert', 'vorzeichen_falsch', 'minus_vergessen', 'betrag_verwechselt'}


def z(n):
    """Zahl im Text: Minus als −."""
    return str(n).replace('-', '−')


def k(n):
    """Zahl in einer Rechnung: negative geklammert."""
    return f'({z(n)})' if n < 0 else z(n)


def ev(c):
    """Exakter Ganzzahl-Rechner für den Ausdruck c (+ − * // und Klammern, abs)."""
    assert set(c) <= set('0123456789+-*()/ abs'), c
    r = eval(c, {'__builtins__': {}}, {'abs': abs})
    assert r == int(r), (c, r)
    return int(r)


def auf(l, t, p, s, y, text, w, **x):
    a = {'l': l, 't': t, 'p': p, 's': s, 'y': y, 'f': {'text': text}}
    if y == 'luecken':
        a['f'].update(schablone=x.pop('schablone'), hinweis=x.pop('hinweis'))
    if 'a' in x:
        a['a'] = x.pop('a')
    a['o'] = x.pop('o')
    if 'c' in x:
        a['c'] = x.pop('c')
    a['w'] = w
    for key in ('h', 'g'):
        if key in x:
            a[key] = x.pop(key)
    assert not x, x
    return a


def zahl(l, t, p, s, text, c, w, h=None, g=None, einheit=None):
    wert = ev(c)
    return auf(l, t, p, s, 'zahl', text, w, o={'wert': wert, **({'einheit': einheit} if einheit else {})}, c=c, **({'h': h} if h else {}), **({'g': g} if g else {}))


def wahl(l, t, p, s, text, optionen, richtig, w, h=None, g=None, pruefung=None):
    """pruefung: Liste gleich lang wie optionen, jeweils (Ausdruck links, Ausdruck rechts) oder None; bei der richtigen Option müssen beide Seiten gleich sein."""
    assert 3 <= len(optionen) <= 4 and len(set(optionen)) == len(optionen) and 0 <= richtig < len(optionen)
    if pruefung:
        stimmt = [i for i, pr in enumerate(pruefung) if pr is not None and ev(pr[0]) == ev(pr[1])]
        assert stimmt == [richtig], (text, stimmt, richtig)
    return auf(l, t, p, s, 'auswahl', text, w, a=list(optionen), o={'index': richtig}, **({'h': h} if h else {}), **({'g': g} if g else {}))


def luecken(l, t, p, s, text, schablone, cs, w, h, g, hinweis='Trage beide Zahlen ein (mit Minus, falls negativ).'):
    return auf(l, t, p, s, 'luecken', text, w, schablone=schablone, hinweis=hinweis, o={'werte': [ev(c) for c in cs]}, c=list(cs), h=h, g=g)


def FB(antwort=None, c=None, fehlfall=None, beschreibung=None, index=None, luecke=None):
    return {k_: v for k_, v in dict(antwort=antwort, c=c, beschreibung=beschreibung, fehlfall=fehlfall, index=index, luecke=luecke).items() if v is not None}


def umschreiben(a, b):
    """Hinweistext für „Vorzeichen nicht gedreht“ bei a − (−b)."""
    return f'Prüfe das zweite Minus: Aus − (−{b}) wird + {b}. Schreibe um in {k(a)} + {b} und rechne dann.'


def betraege(a, b):
    return (f'Kann es sein, dass du die Beträge {abs(a)} und {b} addiert hast? Das gilt nur bei gleichen Vorzeichen. '
            f'Schreibe erst um in {k(a)} + {b}: Die Vorzeichen sind verschieden.')


# ---------------------------------------------------------------- Aufgaben: Etappe subtrahieren
ALLE = []   # alle 17 Aufgaben (Daten für Plan und Fehlbilder)
FEHLBILD = {}    # Frage-Text -> Liste Fehlbilder


def neu(a, fbs):
    frage = a['f']['text']
    assert frage not in FEHLBILD
    o = a['o']
    # Fehlbilder gegen die Lösung prüfen
    if a['y'] == 'zahl':
        seen = {o['wert']}
        for f in fbs:
            assert ev(f['c']) == f['antwort'] and f['antwort'] not in seen and f['fehlfall'] in FEHLFAELLE, (frage, f)
            seen.add(f['antwort'])
    elif a['y'] == 'auswahl':
        seen = {o['index']}
        for f in fbs:
            assert f['index'] not in seen and 0 <= f['index'] < len(a['a']) and f['fehlfall'] in FEHLFAELLE, (frage, f)
            f['antwort'] = a['a'][f['index']]
            seen.add(f['index'])
    elif a['y'] == 'luecken':
        for lz in (1, 2):
            seen = {o['werte'][lz - 1]}
            for f in [f for f in fbs if f['luecke'] == lz]:
                assert ev(f['c']) == f['antwort'] and f['antwort'] not in seen and f['fehlfall'] in FEHLFAELLE, (frage, f)
                seen.add(f['antwort'])
    for f in fbs:
        assert f['beschreibung'].startswith(('Prüfe', 'Kann es sein')), f
    ALLE.append(a)
    FEHLBILD[frage] = fbs


S = 'subtrahieren'
# -- Ersatz-Testaufgabe (genau eine): negativer Start UND negativer Subtrahend, Ergebnis mit Vorzeichenwechsel
neu(zahl(S, S, 'test', 2, 'Berechne (−15) − (−23).', '(-15) - (-23)',
         'Gegenzahl addieren: (−15) − (−23) = (−15) + 23. Verschiedene Vorzeichen: Beträge subtrahieren, 23 − 15 = 8. Der größere Betrag (23) ist positiv, also 8.'),
    [FB(-38, '-15-23', 'nicht_gedreht', umschreiben(-15, 23)), FB(38, '15+23', 'betraege_addiert', betraege(-15, 23)),
     FB(-8, '-(23-15)', 'vorzeichen_falsch', 'Prüfe das Vorzeichen des Ergebnisses: Der größere Betrag 23 gehört zur positiven Zahl +23, nicht zu −15.')])

# -- Übungen Stufe 1
neu(zahl(S, S, 'uebung', 1, 'Berechne (−9) − (−14).', '(-9) - (-14)',
         'Gegenzahl addieren: (−9) − (−14) = (−9) + 14. Verschiedene Vorzeichen: Beträge subtrahieren, 14 − 9 = 5. Der größere Betrag (14) ist positiv, also 5.',
         h='Schreibe zuerst um: Aus − (−14) wird + 14. Dann gelten die Regeln fürs Addieren.', g='direkt'),
    [FB(-23, '-9-14', 'nicht_gedreht', umschreiben(-9, 14)), FB(23, '9+14', 'betraege_addiert', betraege(-9, 14)),
     FB(-5, '-(14-9)', 'vorzeichen_falsch', 'Prüfe das Vorzeichen des Ergebnisses: Der größere Betrag 14 gehört zur positiven Zahl +14, nicht zur negativen.')])
_opt = ['(−25) + 6', '(−25) − 6', '25 + 6', '(−25) + (−6)']
neu(wahl(S, S, 'uebung', 1, 'Welche Rechnung hat dasselbe Ergebnis wie (−25) − (−6)?', _opt, 0,
         'Minus eine negative Zahl heißt: plus die Gegenzahl. Aus (−25) − (−6) wird (−25) + 6 = −19.',
         h='Was wird aus „− (−6)“, wenn du die Subtraktion als Addition schreibst?', g='erkennen',
         pruefung=[('-25 - (-6)', '-25 + 6'), ('-25 - (-6)', '-25 - 6'), ('-25 - (-6)', '25 + 6'), ('-25 - (-6)', '-25 + (-6)')]),
    [FB(index=1, c='-25-6', fehlfall='nicht_gedreht', beschreibung='Prüfe das zweite Minus: Bei − (−6) wird aus den zwei Minuszeichen ein Plus. Hier ist es ein Minus geblieben.'),
     FB(index=2, c='25+6', fehlfall='betraege_addiert', beschreibung='Kann es sein, dass du nur die Beträge 25 und 6 addiert hast? Die −25 bleibt negativ.'),
     FB(index=3, c='-25+(-6)', fehlfall='falsch_umgekehrt', beschreibung='Prüfe die zweite Zahl: Bei − (−6) wird die −6 abgezogen, also kommt + 6 dazu, nicht + (−6).')])

# -- Übungen Stufe 2
neu(zahl(S, S, 'uebung', 2, 'Auf einem Konto stehen −40 €. Die Bank nimmt eine Abbuchung von 25 € zurück. Wie viel Euro zeigt das Konto danach?', '(-40) - (-25)',
         'Die Abbuchung ist −25 €. Sie wird zurückgenommen, also abgezogen: (−40) − (−25) = (−40) + 25 = −15.',
         h='Eine Abbuchung ist eine negative Zahl. Zurücknehmen heißt: diese Zahl abziehen.', g='einkleidung', einheit='€'),
    [FB(-65, '-40-25', 'nicht_gedreht', 'Kann es sein, dass du noch einmal 25 € abgezogen hast? Die Abbuchung wird zurückgenommen, das Konto wird besser, nicht schlechter.'),
     FB(65, '40+25', 'betraege_addiert', 'Prüfe das Vorzeichen: Das Konto steht im Minus und bleibt es, denn die Rückbuchung von 25 € gleicht nicht die ganzen 40 € aus.'),
     FB(15, '40-25', 'minus_vergessen', 'Kann es sein, dass du das Minus des Ergebnisses vergessen hast? Es fehlen weiterhin Euro auf dem Konto.')])
neu(zahl(S, S, 'uebung', 2, 'Berechne (−12) − (−30) − 25.', '(-12) - (-30) - 25',
         'Erst umschreiben: (−12) − (−30) − 25 = (−12) + 30 − 25. Dann von links: (−12) + 30 = 18 und 18 − 25 = −7.',
         h='Schreibe zuerst um: Aus − (−30) wird + 30. Rechne dann von links nach rechts.', g='mehrschritt'),
    [FB(-67, '-12-30-25', 'nicht_gedreht', umschreiben(-12, 30)), FB(7, '25-18', 'vertauscht', 'Kann es sein, dass du 25 − 18 gerechnet hast? Von 18 werden 25 abgezogen, das Ergebnis liegt unter null.')])
neu(luecken(S, S, 'uebung', 2, 'Schreibe die Subtraktion als Addition und rechne. Trage die fehlenden Zahlen in der Reihenfolge der Lücken ein.', '(−32) − (−19) = (−32) + □ = □',
            ['19', '(-32) + 19'], 'Aus − (−19) wird + 19: (−32) − (−19) = (−32) + 19. Verschiedene Vorzeichen: 32 − 19 = 13, der größere Betrag gehört zu −32, also −13.',
            h='Die erste Lücke ist die Gegenzahl von −19.', g='darstellung'),
    [FB(-19, '-19', 'nicht_gedreht', 'Prüfe das zweite Minus: Aus − (−19) wird + 19. Die Gegenzahl von −19 ist 19.', luecke=1),
     FB(-51, '-32-19', 'nicht_gedreht', 'Kann es sein, dass du −32 − 19 gerechnet hast? Aus − (−19) wird + 19: Rechne (−32) + 19.', luecke=2),
     FB(51, '32+19', 'betraege_addiert', 'Kann es sein, dass du die Beträge 32 und 19 addiert hast? Die Vorzeichen von −32 und +19 sind verschieden.', luecke=2),
     FB(13, '32-19', 'minus_vergessen', 'Prüfe das Vorzeichen: Der größere Betrag 32 gehört zur negativen Zahl −32.', luecke=2)])

# -- Übungen Stufe 3
neu(zahl(S, S, 'uebung', 3, 'Berechne 35 − (8 − 19).', '35 - (8 - 19)',
         'Erst die Klammer: 8 − 19 = −11. Dann 35 − (−11) = 35 + 11 = 46.',
         h='Rechne zuerst in der Klammer. Was wird dann aus „35 − (…)“?', g='verknuepfen'),
    [FB(24, '35-11', 'nicht_gedreht', 'Prüfe das Ergebnis der Klammer: 8 − 19 ist negativ. Aus 35 − (−11) wird 35 + 11.'),
     FB(8, '35-8-19', 'klammer_nicht_beachtet', 'Kann es sein, dass du die Klammer weggelassen hast? Das Minus vor der Klammer gilt für die ganze Klammer.')])
neu(zahl(S, S, 'uebung', 3, 'Berechne −(15 + 36) − [−98 − (14 + 126)].', '-(15 + 36) - (-98 - (14 + 126))',
         'Innen zuerst: 15 + 36 = 51 und 14 + 126 = 140. Dann −51 − (−98 − 140) = −51 − (−238) = −51 + 238 = 187.',
         h='Rechne zuerst in den runden Klammern, dann in der eckigen. Das Minus vor einer Klammer gehört zu ihrem Ergebnis.', g='pruefung'),
    [FB(289, '15+36+98+14+126', 'alle_addiert', 'Kann es sein, dass du alle Zahlen addiert hast? Rechne klammerweise von innen nach außen und beachte jedes Minus vor einer Klammer.'),
     FB(-289, '-51-238', 'nicht_gedreht', 'Prüfe das letzte Minus: Vor der eckigen Klammer steht − (−238). Daraus wird + 238.')])
_opt = ['Nichts, 5 stimmt.', 'Aus − (−4) wird + 4, richtig ist 9 + 4 = 13.', 'Die Klammer ergibt −9, es muss −9 − (−4) = −5 heißen.']
neu(wahl(S, S, 'uebung', 3, 'Jemand rechnet −(6 − 15) − (−4) = 9 − 4 = 5. Was ist falsch?', _opt, 1,
         'Die Klammer ist 6 − 15 = −9, mit dem Minus davor wird daraus 9. Dann gilt: 9 − (−4) = 9 + 4 = 13. Der Fehler liegt im letzten Schritt: − (−4) ist + 4.',
         h='Prüfe jeden Schritt einzeln: erst die Klammer, dann das letzte Minus.', g='fehler',
         pruefung=[None, ('-(6-15) - (-4)', '9 + 4'), None]),
    [FB(index=0, c='5', fehlfall='rechnung_stimmt', beschreibung='Prüfe den letzten Schritt: Was wird aus „9 − (−4)“? Rechne die Aufgabe noch einmal selbst.'),
     FB(index=2, c='-5', fehlfall='minus_vor_klammer_vergessen', beschreibung='Prüfe das Minus vor der Klammer: −(6 − 15) ist −(−9) und damit +9, nicht −9.')])

# ---------------------------------------------------------------- Aufgaben: Etappe umkehraufgabe
U = 'umkehraufgabe'
G = 'gleichungen'
neu(zahl(U, G, 'uebung', 1, 'Löse die Gleichung x − (−9) = 4. Wie groß ist x?', '4 - 9',
         'Aus − (−9) wird + 9, also x + 9 = 4. Umkehraufgabe von plus 9 ist minus 9: x = 4 − 9 = −5. Probe: (−5) − (−9) = 4 ✓',
         h='Schreibe zuerst um: Aus − (−9) wird + 9. Dann kehrst du plus mit minus um.', g='direkt'),
    [FB(13, '4+9', 'nicht_umgekehrt', 'Kann es sein, dass du 4 + 9 gerechnet hast? Die Gleichung heißt x + 9 = 4, also wird 9 abgezogen.'),
     FB(-13, '-(4+9)', 'vorzeichen_falsch', 'Prüfe die Probe: Setze dein Ergebnis für x ein und rechne x − (−9) aus.')])
_opt = ['x = 5 + 12', 'x = 5 − 12', 'x = 12 − 5', 'x = −5 − 12']
neu(wahl(U, G, 'uebung', 1, 'Welche Rechnung löst die Gleichung x − (−12) = 5?', _opt, 1,
         'Aus − (−12) wird + 12, also x + 12 = 5. Umkehraufgabe: x = 5 − 12 = −7. Probe: (−7) − (−12) = 5 ✓',
         h='Schreibe die Gleichung zuerst um. Aus − (−12) wird + 12.', g='erkennen',
         pruefung=[('5 + 12 - (-12)', '5'), ('(5 - 12) - (-12)', '5'), ('(12 - 5) - (-12)', '5'), ('(-5 - 12) - (-12)', '5')]),
    [FB(index=0, c='5+12', fehlfall='nicht_umgekehrt', beschreibung='Prüfe die Umkehrung: Aus x + 12 = 5 wird x = 5 − 12, nicht 5 + 12. Probe: Setze x ein.'),
     FB(index=2, c='12-5', fehlfall='vertauscht', beschreibung='Kann es sein, dass du die Zahlen vertauscht hast? Gesucht ist x = 5 − 12.'),
     FB(index=3, c='-5-12', fehlfall='vorzeichen_falsch', beschreibung='Prüfe das Vorzeichen der 5: Die Zahl rechts vom Gleichheitszeichen ist +5.')])
neu(zahl(U, G, 'uebung', 2, 'Auf einem Konto steht nach einer Rückbuchung von 18 € der Kontostand 7 €. Die Bank hat eine Abbuchung von 18 € zurückgenommen. Wie viel Euro standen vorher auf dem Konto?',
         '7 - 18',
         'Zurückgenommen heißt: − (−18) wurde gerechnet. Also x − (−18) = 7, das ist x + 18 = 7. Umkehraufgabe: x = 7 − 18 = −11. Probe: (−11) + 18 = 7 ✓',
         h='Die zurückgenommene Abbuchung ist −18. Aufgabe: x − (−18) = 7.', g='einkleidung', einheit='€'),
    [FB(25, '7+18', 'nicht_umgekehrt', 'Kann es sein, dass du 7 + 18 gerechnet hast? Vorher war weniger auf dem Konto, nicht mehr.'),
     FB(11, '18-7', 'vertauscht', 'Prüfe die Probe: Mit 11 € vorher hätte die Rückbuchung von 18 € das Konto nicht auf 7 € gebracht.')])
neu(zahl(U, G, 'uebung', 2, 'Löse die Gleichung x − (−16) = −7 − 12. Wie groß ist x?', '(-7 - 12) - 16',
         'Rechts: −7 − 12 = −19. Links: x − (−16) = x + 16, also x + 16 = −19. Umkehraufgabe: x = −19 − 16 = −35. Probe: (−35) − (−16) = −19 ✓',
         h='Rechne zuerst die rechte Seite aus. Schreibe dann links um: Aus − (−16) wird + 16.', g='mehrschritt'),
    [FB(-3, '-19+16', 'nicht_umgekehrt', 'Kann es sein, dass du −19 + 16 gerechnet hast? Aus x + 16 = −19 wird x = −19 − 16.'),
     FB(35, '19+16', 'vorzeichen_falsch', 'Prüfe das Vorzeichen: Die rechte Seite ist −19, nicht 19.')])
neu(luecken(U, G, 'uebung', 2, 'Löse durch Umkehren. Trage die fehlenden Zahlen in der Reihenfolge der Lücken ein.', 'x − (−21) = −8 wird zu x = −8 − □ = □',
            ['21', '-8 - 21'], 'Aus − (−21) wird + 21, also x + 21 = −8. Umkehraufgabe: x = −8 − 21 = −29. Probe: (−29) − (−21) = −8 ✓',
            h='Die erste Lücke ist die Zahl, die in x + □ = −8 steht.', g='darstellung'),
    [FB(-21, '-21', 'nicht_gedreht', 'Prüfe das zweite Minus: Aus − (−21) wird + 21. Die Zahl, die abgezogen wird, ist 21.', luecke=1),
     FB(13, '-8+21', 'nicht_umgekehrt', 'Kann es sein, dass du −8 + 21 gerechnet hast? Aus x + 21 = −8 wird x = −8 − 21.', luecke=2),
     FB(29, '8+21', 'vorzeichen_falsch', 'Prüfe das Vorzeichen: Die rechte Seite ist −8, nicht 8.', luecke=2)])
neu(zahl(U, G, 'uebung', 3, 'Von einer Zahl wird −9 abgezogen, danach werden 14 addiert. Das Ergebnis ist −20. Wie heißt die Zahl?', '-20 - 14 - 9',
         'Rückwärts: Erst − 14 (Umkehrung von + 14): −20 − 14 = −34. Dann Umkehrung von − (−9): minus 9. −34 − 9 = −43. Probe: (−43) − (−9) = −34 und −34 + 14 = −20 ✓',
         h='Gehe die Schritte rückwärts. Die Umkehrung von „− (−9)“ ist „− 9“.', g='rueckwaerts'),
    [FB(-25, '-20-14+9', 'falsch_umgekehrt', 'Kann es sein, dass du bei „− (−9)“ plus 9 zurückgerechnet hast? Aus x + 9 wird beim Rückwärtsrechnen − 9.'),
     FB(3, '-20+14+9', 'nicht_umgekehrt', 'Prüfe die Richtung: Rückwärts wird aus plus 14 ein minus 14.')])
_opt = ['Nichts, x = 4 stimmt.', 'Rückwärts wird aus + 6 ein − 6: x = −2 − 6 = −8.', 'Es muss x = 2 − 6 = −4 heißen.']
neu(wahl(U, G, 'uebung', 3, 'Jemand löst x − (−6) = −2 so: x = −2 + 6 = 4. Was ist falsch?', _opt, 1,
         'Aus − (−6) wird + 6, also x + 6 = −2. Die Umkehraufgabe von plus 6 ist minus 6: x = −2 − 6 = −8. Probe: (−8) − (−6) = −2 ✓. Mit x = 4 käme 4 + 6 = 10 heraus.',
         h='Mach die Probe: Setze x = 4 in die Gleichung ein.', g='fehler',
         pruefung=[None, ('(-2 - 6) - (-6)', '-2'), None]),
    [FB(index=0, c='4-(-6)', fehlfall='rechnung_stimmt', beschreibung='Prüfe mit der Probe: Setze x = 4 ein und rechne 4 − (−6) aus. Kommt −2 heraus?'),
     FB(index=2, c='2-6', fehlfall='vorzeichen_falsch', beschreibung='Prüfe das Vorzeichen der 2: Rechts vom Gleichheitszeichen steht −2.')])
neu(zahl(U, G, 'uebung', 3, 'Für welche Zahl a hat die Gleichung x − (−a) = 10 die Lösung x = 3?', '10 - 3',
         'Mit x = 3 gilt 3 − (−a) = 10, also 3 + a = 10. Umkehraufgabe: a = 10 − 3 = 7. Probe: 3 − (−7) = 10 ✓',
         h='Setze x = 3 ein und schreibe um: Aus − (−a) wird + a.', g='parameter'),
    [FB(13, '10+3', 'nicht_umgekehrt', 'Kann es sein, dass du 10 + 3 gerechnet hast? Aus 3 + a = 10 wird a = 10 − 3.'),
     FB(-7, '3-10', 'vertauscht', 'Kann es sein, dass du 3 − 10 gerechnet hast? Gesucht ist die Zahl, die zu 3 addiert 10 ergibt. Probe: Setze a ein.')])

assert len(ALLE) == 17 and len(FEHLBILD) == 17
assert [a['p'] for a in ALLE].count('test') == 1 and [a['p'] for a in ALLE].count('uebung') == 16
assert sum(1 for a in ALLE if a['l'] == 'subtrahieren') == 9 and sum(1 for a in ALLE if a['l'] == 'umkehraufgabe') == 8

# Genau EINE Test-Aufgabe: sie ersetzt die bisherige Test-Aufgabe der Etappe subtrahieren (Auflage des Prüfers). Die Zahl der Test-Aufgaben je Etappe bleibt 1,
# darum läuft tools/vtest_pruefen.py (bricht bei mehreren Test-Aufgaben je Etappe ab) und der Blocktest behält gleich viele Fragen.
ERSATZ_TEST = [a for a in ALLE if a['p'] == 'test'][0]
NEU = [a for a in ALLE if a['p'] != 'test']   # 16 Übungen
ALT_TEST_TEXT = 'Wie groß ist der Abstand zwischen −7 und 25 auf der Zahlengeraden?'   # bisherige Test-Aufgabe der Etappe subtrahieren (Datenbank-Aufgabe 11408)


# ---------------------------------------------------------------- Anhängen an die Themen-Datei
def _schluessel(a):
    return (a['f']['text'], json.dumps(a.get('a'), ensure_ascii=False))


ENTWURF_ENTFERNT = 'Jemand löst x − (−8) = −3 so: x = −3 + 8 = 5. Was ist falsch?'   # früherer Entwurf (zu nah an einer bestehenden Aufgabe), nie eingespielt


def anhaengen_dict(d):
    """Auf dem geladenen Themen-Dict: tauscht die bisherige Test-Aufgabe der Etappe subtrahieren (ALT_TEST_TEXT) an ihrem Platz gegen ERSATZ_TEST und hängt NEU an.
    Alle anderen Aufgaben bleiben unverändert; gibt (angehängt, getauscht) zurück, zweiter Lauf (0, 0)."""
    d['aufgaben'] = [a for a in d['aufgaben'] if a['f']['text'] != ENTWURF_ENTFERNT]
    tests = [i for i, a in enumerate(d['aufgaben']) if a['l'] == LERNZIEL and a['p'] == 'test']
    assert len(tests) == 1, f'{len(tests)} Test-Aufgaben der Etappe {LERNZIEL}, erwartet 1'
    t = d['aufgaben'][tests[0]]
    tausch = 0
    if t['f']['text'] == ALT_TEST_TEXT:
        d['aufgaben'][tests[0]] = json.loads(json.dumps(ERSATZ_TEST))
        tausch = 1
    else:
        assert _schluessel(t) == _schluessel(ERSATZ_TEST), 'Test-Aufgabe weder die alte noch die Ersatz-Aufgabe'
    schl = {_schluessel(a) for a in NEU}
    rest = [a for a in d['aufgaben'] if _schluessel(a) not in schl]
    neu = json.loads(json.dumps(NEU))
    n = 0 if d['aufgaben'] == rest + neu else len(neu)
    d['aufgaben'] = rest + neu       # NEU steht immer geschlossen am Ende (Entwürfe aus früheren Ständen werden ersetzt)
    return n, tausch


def anhaengen(thema=THEMA, pfad=None):
    """Themen-Datei: siehe anhaengen_dict. Zweiter Lauf ändert nichts."""
    assert thema == THEMA
    pfad = pfad or THEMEN / f'{thema}.json'
    roh = pfad.read_text(encoding='utf-8')
    d = json.loads(roh)
    n, tausch = anhaengen_dict(d)
    pfad.write_text(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if roh.endswith('\n') else ''), encoding='utf-8')
    print(f'  GANZ-SUBTRAHIEREN {thema}: {n} neue Aufgaben angehängt, {tausch} Test-Aufgabe getauscht')
    return n
