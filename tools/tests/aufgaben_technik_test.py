#!/usr/bin/env python3
"""Tests für tools/aufgaben_technik.py.  Aufruf: python3 -I tools/tests/aufgaben_technik_test.py
  1. Jede Regel an gebauten Aufgaben: trifft den Mangel, trifft die saubere Fassung nicht.
  2. Bekannte Fälle aus dem Bestand: gleichungen.ungleichungen [311] (T3), die acht Aufgaben „zwei wahre Optionen“ der Karte umdrehen (T2),
     die Hinweise „Tippe den Term ein“ bei Term-Vorlagen (funktionen.linear) gelten als in der App unsichtbar.
"""
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
import aufgaben_technik as T  # noqa: E402


def zeile(a, schl='X'):
    return {'schluessel': schl, '_a': a, 'quelle': 'thema', 'datei': '-', 'index': 0, 'thema': 't', 'lernziel': a.get('l', 'l')}


def regeln(a):
    tr, _ = T.pruefe([zeile(a)], mit_bestehenden=False)
    return sorted(t['regel'] for t in tr)


def test_regeln():
    A = lambda opts, i, text='Was stimmt?', **x: {'y': 'auswahl', 'p': 'uebung', 'f': {'text': text}, 'a': opts, 'o': {'index': i}, **x}
    assert regeln(A(['1', '2', '3'], 3)) == ['T1_INDEX']
    assert regeln(A(['1', '2', '3'], 2)) == []
    assert regeln(A(['−3', '-3', '4'], 2)) == ['T1_DOPPELT']
    assert regeln(A(['1 000', '1000', '4'], 2)) == ['T1_DOPPELT']
    assert regeln({'y': 'luecken', 'p': 'uebung', 'f': {'text': 't', 'schablone': 'x = □; y = □'}, 'o': {'werte': [1]}}) == ['T1_LUECKEN']
    assert regeln({'y': 'markierung', 'p': 'uebung', 'f': {'text': 't', 'grafik': {'typ': 'zahlenstrahl', 'abschnitte': 4}}, 'o': {'index': 5}}) == ['T1_INDEX']
    # T2: zwei wahre, keine wahre, Soll falsch, „falsch“-Frage, Rechnungs-Frage nicht entscheidbar
    assert regeln(A(['12 > 6', '−12 < −6', '12 = 6'], 0, 'Es gilt −6 < −3. Multipliziere mit (−2). Was stimmt dann?')) == ['T2_AUSSAGEN']
    assert regeln(A(['12 > 6', '−12 > −6', '12 = 6'], 0, 'Was stimmt dann?')) == []
    assert regeln(A(['12 > 6', '−12 > −6', '12 = 6'], 1, 'Was stimmt dann?')) == ['T2_SOLL']
    assert regeln(A(['12 < 6', '−12 > −6', '12 = 6'], 1, 'Welche Aussage ist wahr?')) == ['T2_AUSSAGEN']
    assert regeln(A(['24 ist durch 6 teilbar', '25 ist durch 6 teilbar', '7 teilt 21', '9 ist eine Primzahl'], 1, 'Welche Aussage ist falsch?')) == ['T2_AUSSAGEN']
    assert regeln(A(['24 ist durch 6 teilbar', '7 teilt 22', '9 ist keine Primzahl'], 1, 'Welche Aussage ist falsch?')) == []
    assert regeln(A(['3 · 4 = 12', '2 · 6 = 12', '1 · 12 = 12'], 0, 'Welche Rechnung ist richtig?')) == []          # Rechnungs-Frage
    assert regeln(A(['1/2 : 1/4 = 2', '3/4 − 1/2 = 1/4', '0,2 · 0,3 = 0,6'], 2, 'In welcher Rechnung steckt ein Fehler?')) == []
    assert regeln(A(['1/2 : 1/4 = 1/8', '3/4 − 1/2 = 1/4', '0,2 · 0,3 = 0,6'], 2, 'In welcher Rechnung steckt ein Fehler?')) == ['T2_AUSSAGEN']
    assert regeln(A(['x < 5', '3 < 5', '4 > 5'], 1, 'Was stimmt?')) == []                       # nicht verstanden -> nicht gemeldet
    assert T.aussage('2³ · 5³ = 10⁶') is False and T.aussage('2³ · 5³ = 10³') is True and T.aussage('1 000 ≥ 999,5') is True
    # T3
    Z = lambda text, tol: {'y': 'zahl', 'p': 'uebung', 'f': {'text': text}, 'o': {'wert': 32.7, **({'toleranz': tol} if tol else {})}}
    assert regeln(Z('Ein Aufzug trägt höchstens 400 kg. Runde ab.', 0.1)) == ['T3_TOLERANZ']
    assert regeln(Z('Ein Aufzug trägt höchstens 400 kg.', None)) == []
    assert regeln(Z('Runde auf eine Nachkommastelle.', 0.1)) == []
    # T4
    G = lambda text, **f: {'y': 'zahl', 'p': 'uebung', 'f': {'text': text, **f}, 'o': {'wert': 1}}
    assert regeln(G('Die Tabelle zeigt die Preise. Was kostet ein Heft?')) == ['T4_VERWEIS']
    assert regeln(G('Die Tabelle zeigt die Preise.', grafik={'typ': 'tabelle'})) == []
    assert regeln(G('Zeichne eine Tabelle mit drei Zeilen. Wie viele Felder hat sie?')) == []
    assert regeln(G('Liegt P(1 | 2) auf dem Graphen von f(x) = 2x?')) == []
    assert regeln(G('Ein Graph zeigt die Temperatur.')) == ['T4_VERWEIS']
    assert regeln(G('Die Abbildung mit M = (1 0; 0 1) bildet P ab.')) == []
    # T5
    L = lambda s, w: {'y': 'luecken', 'p': 'uebung', 'f': {'text': 't', 'schablone': s}, 'o': {'werte': w}}
    assert regeln(L('x = □', [2.5])) == ['T5_GANZZAHL']
    assert regeln(L('□x + □', [2, -1])) == []
    assert regeln(L('□x² + □x + □', [1, 0, -4])) == []
    # App-19: fester Anteil, Einheiten, Klammerformen und „− □“ sind Kästchen (kein Termfeld) – mit dem Soll lösbar, also kein T5_TERM
    assert regeln(L('x² + □x + □', [3, 2])) == []
    assert regeln(L('□ cm bis □ cm', [4, 5])) == []
    assert regeln(L('(x + □)²', [3])) == []
    assert regeln(L('□x − □', [3, 6])) == []
    assert not any(T.ist_term_vorlage(s) for s in ('x² + □x + □', '□ cm bis □ cm', '(x + □)²', '□x − □', '□(x − □)² + □', '□ und □'))
    assert all(T.ist_term_vorlage(s) for s in ('□x + □', '□x² + □x + □', '□b(□a + □)', '□(□x + □)', '□ab'))
    assert regeln({'y': 'text', 'p': 'uebung', 'f': {'text': 't'}, 'o': {'text': 'A B'}}) == ['T5_TEXT']
    assert regeln({'y': 'zahl', 'p': 'uebung', 'f': {'text': 't'}, 'o': {'wert': 0.33333}}) == ['T5_STELLEN']
    # T6 mit Sichtbarkeit
    tr, _ = T.pruefe([zeile({'y': 'zahl', 'p': 'uebung', 'f': {'text': 'Rechne 6 · 7.'}, 'o': {'wert': 42}, 'h': 'Das Ergebnis ist 42.'})], mit_bestehenden=False)
    assert [(t['regel'], t['sichtbar']) for t in tr] == [('T6_TIPP_SOLL', 'nach Knopfdruck')]
    tr, _ = T.pruefe([zeile(L('□x + □', [2, 1]) | {'f': {'text': 'Gib die Gleichung an.', 'schablone': '□x + □', 'hinweis': 'Tippe den Term ein, z. B. 2x + 1.'}})], mit_bestehenden=False)
    assert [(t['regel'], t['sichtbar']) for t in tr] == [('T6_TIPP_SOLL', 'nein (App blendet aus)')]
    assert T.hinweis_sichtbar({'y': 'luecken', 'f': {'schablone': 'x = □; y = □', 'hinweis': 'Je Feld eine Zahl.'}})
    assert not T.hinweis_sichtbar({'y': 'luecken', 'f': {'schablone': 'S(□ | □)', 'hinweis': 'Tippe den ganzen Term ein.'}})
    assert T.hinweis_sichtbar({'y': 'zahl', 'f': {'hinweis': 'In Euro.'}})
    print('Regeln T1–T6 an gebauten Aufgaben: ok')


def test_t7():
    Z = lambda text, wert, tol, c, w='', h=None: {'y': 'zahl', 'p': 'uebung', 'f': {'text': text}, 'o': {'wert': wert, 'toleranz': tol}, 'c': c, 'w': w, **({'h': h} if h else {})}
    t = Z('Radius 59 cm. Umfang? Runde auf eine Nachkommastelle.', 370.7, 0.1, 'round(2 * 3.141592653589793 * 59, 1)', h='Rechne mit der π-Taste.')
    assert regeln(t) == ['T7_PI']
    assert regeln(Z('Rechne mit der π-Taste. Radius 59 cm. Umfang?', 370.7, 0.1, 'round(2 * 3.141592653589793 * 59, 1)')) == ['T7_PI_TASTE']
    assert regeln(Z('Radius 59 cm. Umfang?', 370.7, 0.5, 'round(2 * 3.141592653589793 * 59, 1)')) == []          # Toleranz reicht
    assert regeln(Z('Radius 1 cm. Umfang?', 6.3, 0.1, 'round(2 * 3.141592653589793 * 1, 1)')) == []                # 3,14 ergibt dasselbe
    assert regeln(Z('Bogenmaß 4,9 in Grad?', 280.7, 0.1, 'round(4.9 * 180 / 3.141592653590, 1)')) == ['T7_PI']      # π im Nenner
    assert regeln(Z('Kugel r = 10. Volumen?', 4188.8, 0.1, 'round(942.4777960769379 * 4 / 3 * 100 / 22.5, 1)')) == []  # keine π-Zahl, kein π im Weg
    assert regeln(Z('Zylinder r = 5, h = 12. V?', 942.5, 0.1, 'round(942.477796076938, 1)', 'V = π · 5² · 12 ≈ 942,5')) == ['T7_PI']   # Skalierung
    assert regeln(Z('Fläche 28π, r?', 14, 0, '28 / 2', '2πr = 28π → r = 14')) == []                                   # bloße Zahl: nicht entscheidbar
    assert regeln(Z('Kreis', 100.5, 0.1, 'round(100.53096491487338, 1)', 'A = π² · …')) == []                          # π²: nicht entscheidbar
    print('T7_PI an gebauten Aufgaben: ok')


def test_bestand():
    import aufgaben_register as AR
    z = AR.lade(mit_aufgabe=True)
    tr, zaehl = T.pruefe(z, mit_bestehenden=False)
    t3 = {t['schluessel'] for t in tr if t['regel'] == 'T3_TOLERANZ'}
    assert 'T:gleichungen.ungleichungen#311' in t3, t3
    t2 = {t['schluessel'] for t in tr if t['regel'] == 'T2_AUSSAGEN'}
    for i in (48, 53, 61, 62, 64, 66):
        assert f'T:gleichungen.ungleichungen#{i}' in t2, i
    lin = [x for x in z if x['thema'] == 'funktionen.linear' and x['antwortform'] == 'luecken' and T.ist_term_vorlage(x['schablone'])]
    assert lin and not any(T.hinweis_sichtbar(x['_a']) for x in lin)
    t7 = {t['schluessel'] for t in tr if t['regel'] == 'T7_PI'}
    assert {'T:messen.kreisberechnung#8', 'T:messen.kreisberechnung#14'} <= t7, sorted(t7)[:5]
    print(f'Bestand: T3 trifft [311], T2 trifft die Karte umdrehen ({len(t2)} Treffer), {len(lin)} Term-Vorlagen in funktionen.linear ohne sichtbaren Hinweis')


def test_term_js_abhaengigkeiten():
    """Gegenprüfung 1308/P2: der echte Lese-Code (Term-Block aus lernen.js) läuft mit seinen Abhängigkeiten; Sonderstriche werden gelesen;
    fehlt eine Abhängigkeit in lernen.js, bricht der Lauf mit klarer Meldung ab (kein stiller ReferenceError)."""
    import tempfile
    r = T.term_pruefen([('□x + □', [3, 5]), ('□x + □', [-4, 2])])
    assert [[float(str(v).replace('−', '-')) for v in x['werte']] for x in r] == [[3, 5], [-4, 2]], r
    quelle = (WURZEL / 'lernen.js').read_text(encoding='utf-8')
    for name in ('LERN_STRICHE', 'lernStrichMinus'):
        zeilen = [z for z in quelle.split('\n') if not z.startswith(f'const {name} = ')]
        assert len(zeilen) < len(quelle.split('\n')), name
        with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False, encoding='utf-8') as f: f.write('\n'.join(zeilen))
        try: T.term_pruefen([('□x + □', [3, 5])], quelle=f.name); raise AssertionError('ohne ' + name + ' hätte der Lauf abbrechen müssen')
        except SystemExit as e: assert f'Abhängigkeit des Term-Blocks fehlt in lernen.js: {name}' in str(e), str(e)
        finally: Path(f.name).unlink()
    # künftige neue Abhängigkeit im Block (hier: eine unbekannte Funktion) → Meldung mit Hinweis auf ABH
    neu = quelle.replace('const lernTermNorm = (t) => ', 'const lernTermNorm = (t) => kuenftigNoetig(t) || ', 1)
    with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False, encoding='utf-8') as f: f.write(neu)
    try: T.term_pruefen([('□x + □', [3, 5])], quelle=f.name); raise AssertionError('unbekannte Abhängigkeit hätte abbrechen müssen')
    except SystemExit as e: assert 'kuenftigNoetig' in str(e) and 'ABH' in str(e), str(e)
    finally: Path(f.name).unlink()
    print('Term-Block: Abhängigkeiten aus lernen.js geladen, fehlende melden sich klar')


if __name__ == '__main__':
    test_term_js_abhaengigkeiten()
    test_regeln()
    test_t7()
    test_bestand()
    print('OK')
