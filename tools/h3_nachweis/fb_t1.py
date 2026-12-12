#!/usr/bin/env python3
"""H3-Lücken Tranche 1: Fehlbilder der Übungen der Etappe aufteilen (Einheit 9). Quelle der Wahrheit: SPEC unten.
SPEC[Platz] = Liste von Fehlbildern: Lücke l (1-basiert, nur luecken), Index i (nur auswahl), Antwort a, Rechnung c (Rechner B, als Text), Handlung h (Rechner A), Text t (Hinweis fürs Kind).
Aufruf: python3 -I tools/h3_nachweis/fb_t1.py   schreibt inhalte/plan/h3-luecken-t1-fehlbilder.json (Format wie luecken58-fehlbilder.json)."""
import json, sys
from pathlib import Path
W = Path(__file__).resolve().parent.parent.parent

def L(l, a, c, h, t): return {'l': l, 'a': a, 'c': c, 'h': h, 't': t}
def I(i, a, c, h, t): return {'i': i, 'a': a, 'c': c, 'h': h, 't': t}
def Z(a, c, h, t): return {'a': a, 'c': c, 'h': h, 't': t}

SWAP = 'Prüfe die Reihenfolge: Die erste Lücke gehört zur ersten Zahl des Verhältnisses, die zweite zur zweiten.'
def EINTEIL(rechnung, was='Ein Anteil'): return f'Kann es sein, dass du nur den Wert eines Teils ({rechnung}) angegeben hast? {was} besteht aus mehreren Teilen.'
def HALB(was, v, wer='die beiden Anteile'): return f'Kann es sein, dass du {was} halbiert hast? Bei {v} sind {wer} nicht gleich groß.'
# Alle Texte sind Prüfaufträge oder Möglichkeiten ("Prüfe …", "Kann es sein, dass …"), nie gesicherte Diagnosen: fehlbild_finden wertet bei Lücken nur die ERSTE falsche Lücke aus,
# ein Einzelwert beweist den Denkfehler also nicht (Gegenprüfung 13.12.).
SPEC = {
    37: [L(1, 40, '110//11*4', 'swap', SWAP),
         L(1, 10, '110//11', 'ein_teil', EINTEIL('110 : 11')),
         L(1, 55, '110//2', 'halb', HALB('110', '7 : 4'))],
    38: [L(1, 114, '228//2', 'halb', HALB('228', '5 : 1'))],
    380: [L(1, 40, '60//3*2', 'swap', SWAP),
          L(1, 30, '60//2', 'halb', HALB('60', '1 : 2'))],
    43: [Z(375, '450//6*5', 'anderer', 'Kann es sein, dass du die Menge Mehl ausgerechnet hast? Gefragt ist der Zucker.'),
         Z(90, '450//5', 'durch_erste', 'Kann es sein, dass du durch 5 geteilt hast? Geteilt wird durch die Summe aller Zahlen des Verhältnisses.'),
         Z(112.5, '450/(5-1)*1', 'diff', 'Kann es sein, dass du die Zahlen des Verhältnisses voneinander abgezogen hast (5 − 1)? Sie werden zusammengezählt.')],
    44: [L(1, 150, '500//10*3', 'swap', SWAP),
         L(1, 50, '500//10', 'ein_teil', EINTEIL('500 : 10')),
         L(1, 250, '500//2', 'halb', HALB('500', '7 : 3'))],
    45: [Z(105, '945//9', 'ein_teil', EINTEIL('945 : 9', 'Der Zucker')),
         Z(525, '945//9*5', 'anderer', 'Kann es sein, dass du die Menge Mehl ausgerechnet hast? Gefragt ist der Zucker.'),
         Z(472.5, '945/2', 'halb', HALB('945', '5 : 4', 'Mehl und Zucker'))],
    46: [L(1, 225, '300//4*3', 'swap', SWAP),
         L(1, 150, '300//2', 'halb', HALB('300', '1 : 3'))],
    47: [Z(105, '150//10*7', 'laenger', 'Kann es sein, dass du das längere Stück ausgerechnet hast? Gefragt ist das kürzere.'),
         Z(15, '150//10', 'ein_teil', EINTEIL('150 : 10', 'Das Stück')),
         Z(75, '150/2', 'halb', 'Kann es sein, dass du das Seil in der Mitte geteilt hast? Bei 3 : 7 sind die Stücke nicht gleich lang.')],
    48: [Z(57, '104.5/11*6', 'laenger', 'Kann es sein, dass du das längere Stück ausgerechnet hast? Gefragt ist das kürzere.'),
         Z(9.5, '104.5/11', 'ein_teil', EINTEIL('104,5 : 11', 'Das Stück')),
         Z(52.25, '104.5/2', 'halb', 'Kann es sein, dass du das Seil in der Mitte geteilt hast? Bei 5 : 6 sind die Stücke nicht gleich lang.')],
    49: [Z(945, '810//6*7', 'groesserer', 'Kann es sein, dass du nur den größeren Anteil berechnet hast? Gefragt sind alle Karten zusammen.'),
         Z(135, '810//6', 'ein_teil', 'Kann es sein, dass du nur einen Anteil oder den Wert eines Teils angegeben hast? Gefragt sind alle Karten zusammen.'),
         Z(810, '810', 'differenz', 'Kann es sein, dass du den Unterschied aus der Aufgabe als Ergebnis übernommen hast? Er ist nur ein Zwischenschritt.')],
    50: [Z(100, '200//2', 'nur_saft', 'Kann es sein, dass du nur die Saftmenge (oder nur den Wert eines Teils) angegeben hast? Gefragt ist das ganze Getränk.')],
    51: [Z(1020, '1190//7*6', 'nur_saft', 'Kann es sein, dass du nur die Saftmenge angegeben hast? Gefragt ist das ganze Getränk, also Wasser und Saft.'),
         Z(1360, '1190+1190//7', 'teil_dazu', 'Kann es sein, dass du zum Wasser nur den Wert eines Teils addiert hast? Der Saft besteht aus mehreren Teilen.')],
    52: [Z(750, '300//2*5', 'groesserer', 'Kann es sein, dass du nur den größeren Anteil berechnet hast? Gefragt sind alle Karten zusammen.'),
         Z(150, '300//2', 'ein_teil', 'Kann es sein, dass du nur einen Anteil oder den Wert eines Teils angegeben hast? Gefragt sind alle Karten zusammen.'),
         Z(300, '300', 'differenz', 'Kann es sein, dass du den Unterschied aus der Aufgabe als Ergebnis übernommen hast? Er ist nur ein Zwischenschritt.')],
    53: [L(1, 80, '240//3', 'gleich_n', 'Kann es sein, dass du 240 gleichmäßig auf drei Personen verteilt hast? Bei 6 : 1 : 5 sind die Anteile verschieden groß.'),
         L(2, 100, '240//12*5', 'tausch23', 'Prüfe die Reihenfolge der Anteile: Die zweite Lücke gehört zur zweiten Zahl des Verhältnisses.')],
    344: [Z(10000, '4000//2*5', 'groesster', 'Kann es sein, dass du den größten Anteil berechnet hast? Gefragt ist das ganze Erbe.'),
          Z(2000, '4000//2', 'ein_teil', EINTEIL('4 000 : 2', 'Das ganze Erbe')),
          Z(40000, '4000*10', 'mal_summe', 'Kann es sein, dass du 4 000 € mit 10 malgenommen hast? Die 4 000 € gehören nur zu 2 der 10 Teile.')],
    345: [Z(40, '64//8*5', 'umfang_ganz', 'Kann es sein, dass du den ganzen Umfang aufgeteilt hast? Länge und Breite zusammen sind nur der halbe Umfang.'),
          Z(12, '64//16*3', 'breite', 'Kann es sein, dass du die Breite berechnet hast? Gefragt ist die Länge.'),
          Z(4, '64//16', 'ein_teil', 'Kann es sein, dass du nur den Wert eines Teils angegeben hast? Die Länge besteht aus mehreren Teilen.')],
    379: [I(0, 'in 4 Teile', '4', 'nur_zweite', 'Kann es sein, dass du nur die zweite Zahl des Verhältnisses genommen hast? Die Zahlen werden zusammengezählt.'),
          I(2, 'in 7 Teile', '7', 'nur_erste', 'Kann es sein, dass du nur die erste Zahl des Verhältnisses genommen hast? Die Zahlen werden zusammengezählt.'),
          I(3, 'in 28 Teile', '7*4', 'mal', 'Kann es sein, dass du die Zahlen des Verhältnisses malgenommen hast (7 · 4)? Sie werden zusammengezählt.')],
    381: [I(1, 'Richtig.', '90//2+90//1', 'summe_zu_gross', 'Rechne nach: Ergeben die beiden Beträge der Rechnung zusammen die 90 €, die verteilt werden?')],
    382: [I(0, 'Das hängt vom Betrag ab.', '0', 'betrag', 'Kann es sein, dass du meinst, der Anteil hänge vom Betrag ab? Ein Verhältnis legt den Bruchteil fest.'),
          I(3, 'Nein, ein Drittel.', '1/3', 'gleich_n_teil', 'Kann es sein, dass du alle drei Anteile für gleich groß hältst? Zähle, wie viele Teile der größte Anteil hat.')],
    383: [Z(40, '120//3', 'teil_als_k', 'Kann es sein, dass du den Wert eines Teils als k genommen hast? k ist eine Zahl im Verhältnis, kein Betrag.'),
          Z(10, '400//40', 'alle_teile', 'Kann es sein, dass du die Zahl aller Teile berechnet hast? k ist nur die zweite Zahl im Verhältnis 3 : k.')],
    384: [Z(40, '240//6', 'kleinster', 'Kann es sein, dass du den Anteil des Kleinsten berechnet hast? Gefragt ist der Spieler mit 10 € Einsatz.'),
          Z(120, '240//6*3', 'groesster', 'Kann es sein, dass du den Anteil des größten Einsatzes (15 €) berechnet hast? Gefragt ist der mit 10 €.'),
          Z(8, '240//30', 'je_euro', 'Kann es sein, dass du berechnet hast, was auf einen Euro Einsatz kommt? Der Spieler hat mehr als einen Euro gezahlt.')],
    385: [L(1, 600, '1800//3', 'anzahl', 'Kann es sein, dass du durch 3 geteilt hast, weil drei Zahlen im Verhältnis stehen? Geteilt wird durch die Summe.'),
          L(2, 400, '1800//9*2', 'kleinster', 'Kann es sein, dass du den kleinsten Anteil berechnet hast? Gefragt ist der größte Anteil.'),
          L(3, 1200, '1800//9*4+1800//9*2', 'summe_statt_diff', 'Kann es sein, dass du die beiden Anteile addiert hast? Gefragt ist, um wie viel Euro der eine größer ist als der andere.')],
}
# bewusst weggelassen (mehrdeutig oder nicht eindeutig herleitbar), Nummer = Platz
WEG = {
    38: 'Anteil 38 in Lücke 1: zugleich "vertauscht" und "ein Teil" (gleiche Antwort bei zwei Denkfehlern)',
    53: 'Lücke 1 = 20: zugleich "ein Teil" und "ersten zwei Anteile vertauscht"',
    380: 'Lücke 1 = 20 ist die richtige Antwort ("ein Teil" gleich Anteil, da Verhältniszahl 1)',
    43: '"ein Teil" (75) ist die richtige Antwort (Verhältniszahl 1)',
    46: '"ein Teil" (75) ist die richtige Antwort (Verhältniszahl 1)',
    384: '"gleich viel" (240 : 3 = 80) ist zufällig die richtige Antwort; Fehler nicht erkennbar',
    381: 'Optionen "45 € und 45 €" und "80 € und 10 €": Entstehung nicht eindeutig (mehrere Wege)',
    382: 'Option "zwei Drittel": gleiche Ursache wie "ein Drittel" (Nenner 3), nicht trennbar',
    383: 'weitere Fehler (z. B. 400 : 120) ergeben keine ganze Zahl',
}


def zeilen():
    """Liste (platz, nr, art, luecke, wert, text) wie in aufgabe_fehlbild (nr je Aufgabe ab 1 in Reihenfolge von SPEC); art/wert nach Antworttyp der Aufgabe."""
    sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
    import h3_luecken_t1 as G, regelbezug_sql as R
    rows, _ = G.daten()
    je = {r['r']: r for r in rows if r['p'] == 'uebung'}
    out, weg_alle = [], {}
    for platz, fbs in SPEC.items():
        row = je[platz]
        e = {'fehlbilder': [{'antwort': f['a'], 'index': f.get('i'), 'luecke': f.get('l'), 'beschreibung': f['t'], 'fehlbild': None} for f in fbs]}
        gut, weg = R.fehlbilder(e, row)
        assert not weg, (platz, dict(weg))
        assert len(gut) == len(fbs), platz
        for g in gut: out.append((platz, g['nr'], g['art'], g['luecke'], g['wert'], g['text']))
    return out


if __name__ == '__main__':
    sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
    import h3_luecken_t1 as G
    rows, _ = G.daten()
    je = {r['r']: r for r in rows if r['p'] == 'uebung'}
    j = {'stand': '2026-12-12', 'auftrag': 'helfer-h3-luecken',
         'hinweis': 'Fehlbilder der Übungen der Etappe aufteilen (Tranche 1). Jeder Eintrag: antwort und Rechnung c, von zwei unabhängigen Rechnern geprüft (tools/h3_nachweis/nw_fehlbilder.py). Quelle: tools/h3_nachweis/fb_t1.py',
         'aufgaben': [{'platz': p, 'frage': je[p]['f']['text'], 'fehlbilder': [dict({'antwort': f['a'], 'c': f['c'], 'beschreibung': f['t'], 'fehlfall': f['h']}, **({'luecke': f['l']} if 'l' in f else {}), **({'index': f['i']} if 'i' in f else {})) for f in fbs]} for p, fbs in sorted(SPEC.items())],
         'weggelassen': {str(k): v for k, v in sorted(WEG.items())}}
    (W / 'inhalte/plan/h3-luecken-t1-fehlbilder.json').write_text(json.dumps(j, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    z = zeilen(); print(len(SPEC), 'Aufgaben,', len(z), 'Fehlbilder')
