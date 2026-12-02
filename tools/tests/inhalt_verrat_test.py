"""Test der Prüfregel „Verrat bei Auswahl-Aufgaben“ (tools/inhalt_pruefen.py: verrat_meldungen, --verrat).

Prüft die vier Regeln einzeln (V-L Länge, V-K Kurzoption, V-E Etikett, V-D fast gleiche falsche Optionen), die Grenzen (1,3 / 35 % / 0,85), die Auswahl
der geprüften Aufgaben (begruenden immer; übrige Verstehens-Arten nur mit --alle-verstehen und Satz-Optionen; Zahl-Optionen nie), dass der Bestand
nur HINWEISE bekommt (pruefe() ohne neue FEHLER) und dass --verrat --streng mit Befund Rückgabe 1 liefert, ohne --streng 0.
Aufruf: python3 -I tools/tests/inhalt_verrat_test.py   (endet mit OK)
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
import inhalt_pruefen as IP  # noqa: E402


def auf(opts, idx=0, g='begruenden'):
    return {'y': 'auswahl', 'g': g, 'a': opts, 'o': {'index': idx}}


def regeln(a, **kw):
    return sorted({m.split()[0] for m in IP.verrat_meldungen(a, **kw)})


def main():
    gut = auf(['Weil beide Seiten gleich groß bleiben, wenn man gleich viel wegnimmt.',
               'Weil die Zahl verschwindet und eine verschwundene Zahl nichts ändert.',
               'Weil man nur links abziehen muss und rechts nicht, das ist erlaubt.',
               'Weil 7 kleiner als 12 ist und man kleinere Zahlen abziehen darf.'])
    assert regeln(gut) == [], IP.verrat_meldungen(gut)
    # V-L: richtige Option zu lang (Grenze 1,3 eingeschlossen erlaubt)
    w = ['a' * 40, 'b' * 40, 'c' * 40]
    assert regeln(auf(['x' * 52] + w)) == []            # 1,30
    assert regeln(auf(['x' * 53] + w)) == ['V-L']        # 1,325
    # V-K: falsche Option unter 35 % der richtigen
    assert regeln(auf(['x' * 100, 'a' * 35, 'b' * 120, 'c' * 120])) == []
    assert regeln(auf(['x' * 100, 'a' * 34, 'b' * 120, 'c' * 120])) == ['V-K']
    # V-E: genau eine Option mit anderem Etikett
    e1 = auf(['Nein: 0,25 · 4 ist genau 1 und nicht weniger.', 'Ja, weil Malnehmen immer größer macht als vorher.',
              'Ja, weil 0,25 kleiner als 1 ist und so wächst.', 'Ja, weil vier Viertel mehr als ein Ganzes sind.'])
    assert 'V-E' in regeln(e1)
    e2 = auf(['Nein: 0,25 · 4 ist genau 1 und nicht weniger.', 'Nein, weil Malnehmen immer kleiner macht hier.',
              'Ja, weil 0,25 kleiner als 1 ist und so wächst.', 'Ja, weil vier Viertel mehr als ein Ganzes sind.'])
    assert 'V-E' not in regeln(e2)                         # 2 : 2 ist erlaubt
    e3 = auf(['Richtig: Die Differenz ist 10, nicht 6.', 'Falsch: Die Summe ist schon 30 und reicht aus.',
              'Falsch: Man muss die Zahlen vertauschen, dann passt es.', 'Falsch: Bei gleicher Summe ist alles egal.'])
    assert 'V-E' in regeln(e3)
    e4 = auf(['Die Basen sind verschieden; man multipliziert sie bei gleichem Exponenten.', 'Ja, weil man die Exponenten addiert und 20 hoch 4 erhält.',
              'Weil die Basen addiert werden müssen und so 9 hoch 2 entsteht.', 'Weil 20 hoch 2 gleich 5 mal 4 mal 2 ist, also 40.'])
    assert 'V-E' in regeln(e4)                             # eine Option mit Etikett, alle anderen ohne
    # V-D: zwei fast gleiche falsche Optionen (Ziffern gleichgesetzt)
    d = auf(['Weil 3 · 4 = 12 ist und 12 durch 6 teilbar ist.', 'Weil 5 + 5 = 10 ist und man das so rechnet.',
             'Weil 7 + 7 = 14 ist und man das so rechnet.', 'Weil die Reihenfolge beim Teilen gar nicht zählt.'])
    assert 'V-D' in regeln(d)
    # Auswahl der Aufgaben
    lang = ['Weil x y z sehr lange Begründung mit vielen Wörtern darin steht hier.', 'a b c d', 'e f g h', 'i j k l']
    assert regeln(auf(lang, g='fehler')) == []
    assert 'V-L' in regeln(auf(lang, g='fehler'), alle_verstehen=True)
    assert regeln(auf(['12', '7', '5', '120'], g='fehler'), alle_verstehen=True) == []     # Zahl-Optionen: keine Satz-Optionen
    assert 'V-L' in regeln(auf(['Es gibt keinen Modalwert.', '5', '1', '13']))            # begruenden: immer geprüft
    assert regeln({'y': 'zahl', 'g': 'begruenden', 'o': {'wert': 3}}) == []
    # Bestand: nur Hinweise
    d_th = json.loads((WURZEL / 'inhalte/themen/bruch.rechnen.json').read_text(encoding='utf-8'))
    f0, w0, i0 = IP.pruefe(WURZEL / 'inhalte/themen/bruch.rechnen.json')
    assert i0['verrat_hinweise'] > 0 and not any('V-' in m for m in f0) and any(' V-' in m for m in w0)
    n_begr = sum(1 for a in d_th['aufgaben'] if a.get('g') == 'begruenden' and a.get('y') == 'auswahl')
    assert i0['verrat_hinweise'] <= n_begr
    # Kommandozeile
    with tempfile.TemporaryDirectory() as t:
        p = Path(t) / 'runde.json'
        p.write_text(json.dumps({'aufgaben': [{'kennung': 'X-1', 'aufgabe': d}, {'kennung': 'X-2', 'aufgabe': gut}]}, ensure_ascii=False), encoding='utf-8')
        r = subprocess.run([sys.executable, '-I', str(WURZEL / 'tools/inhalt_pruefen.py'), '--verrat', str(p)], capture_output=True, text=True)
        assert r.returncode == 0 and '2 Auswahl-Aufgaben geprüft, 1 mit Befund' in r.stdout, r.stdout
        r = subprocess.run([sys.executable, '-I', str(WURZEL / 'tools/inhalt_pruefen.py'), '--verrat', '--streng', str(p)], capture_output=True, text=True)
        assert r.returncode == 1 and 'FEHLER' in r.stdout and 'X-1' in r.stdout, r.stdout
    print('OK')


if __name__ == '__main__':
    main()
