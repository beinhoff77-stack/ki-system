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

SWAP = 'Du hast die beiden Anteile vertauscht: Der erste Anteil gehört zur ersten Zahl des Verhältnisses.'
SPEC = {
    37: [L(1, 40, '110//11*4', 'swap', SWAP),
         L(1, 10, '110//11', 'ein_teil', 'Du hast nur den Wert eines Teils (110 : 11) eingetragen. Ein Anteil besteht aus mehreren Teilen.'),
         L(1, 55, '110//2', 'halb', 'Du hast 110 einfach halbiert. Im Verhältnis 7 : 4 bekommen die beiden nicht gleich viel.')],
    38: [L(1, 114, '228//2', 'halb', 'Du hast 228 einfach halbiert. Im Verhältnis 5 : 1 bekommen die beiden nicht gleich viel.')],
    380: [L(1, 40, '60//3*2', 'swap', SWAP),
          L(1, 30, '60//2', 'halb', 'Du hast 60 einfach halbiert. Im Verhältnis 1 : 2 bekommen die beiden nicht gleich viel.')],
    43: [Z(375, '450//6*5', 'anderer', 'Du hast die Menge Mehl ausgerechnet. Gefragt ist aber der Zucker.'),
         Z(90, '450//5', 'durch_erste', 'Du hast durch 5 geteilt. Du musst aber durch die Summe aller Zahlen des Verhältnisses teilen.'),
         Z(112.5, '450/(5-1)*1', 'diff', 'Du hast die Zahlen des Verhältnisses voneinander abgezogen (5 − 1). Du musst sie aber zusammenzählen.')],
    44: [L(1, 150, '500//10*3', 'swap', SWAP),
         L(1, 50, '500//10', 'ein_teil', 'Du hast nur den Wert eines Teils (500 : 10) eingetragen. Ein Anteil besteht aus mehreren Teilen.'),
         L(1, 250, '500//2', 'halb', 'Du hast 500 einfach halbiert. Im Verhältnis 7 : 3 bekommen die beiden nicht gleich viel.')],
    45: [Z(105, '945//9', 'ein_teil', 'Du hast nur den Wert eines Teils (945 : 9) angegeben. Der Zucker besteht aus mehreren Teilen.'),
         Z(525, '945//9*5', 'anderer', 'Du hast die Menge Mehl ausgerechnet. Gefragt ist aber der Zucker.'),
         Z(472.5, '945/2', 'halb', 'Du hast 945 einfach halbiert. Im Verhältnis 5 : 4 sind Mehl und Zucker nicht gleich viel.')],
    46: [L(1, 225, '300//4*3', 'swap', SWAP),
         L(1, 150, '300//2', 'halb', 'Du hast 300 einfach halbiert. Im Verhältnis 1 : 3 bekommen die beiden nicht gleich viel.')],
    47: [Z(105, '150//10*7', 'laenger', 'Du hast das längere Stück ausgerechnet. Gefragt ist das kürzere.'),
         Z(15, '150//10', 'ein_teil', 'Du hast nur den Wert eines Teils (150 : 10) angegeben. Das Stück besteht aus mehreren Teilen.'),
         Z(75, '150/2', 'halb', 'Du hast das Seil in der Mitte geteilt. Im Verhältnis 3 : 7 sind die beiden Stücke nicht gleich lang.')],
    48: [Z(57, '104.5/11*6', 'laenger', 'Du hast das längere Stück ausgerechnet. Gefragt ist das kürzere.'),
         Z(9.5, '104.5/11', 'ein_teil', 'Du hast nur den Wert eines Teils (104,5 : 11) angegeben. Das Stück besteht aus mehreren Teilen.'),
         Z(52.25, '104.5/2', 'halb', 'Du hast das Seil in der Mitte geteilt. Im Verhältnis 5 : 6 sind die beiden Stücke nicht gleich lang.')],
    49: [Z(945, '810//6*7', 'groesserer', 'Du hast nur den größeren Anteil ausgerechnet. Gefragt sind alle Karten zusammen.'),
         Z(135, '810//6', 'ein_teil', 'Du hast nur den Wert eines Teils (810 : 6) angegeben. Gefragt sind alle Karten zusammen.'),
         Z(810, '810', 'differenz', 'Du hast den Unterschied aus der Aufgabe als Ergebnis genommen. Er ist aber nur ein Schritt der Rechnung.')],
    50: [Z(100, '200//2', 'nur_saft', 'Du hast nur die Saftmenge ausgerechnet. Gefragt ist das ganze Getränk, also Wasser und Saft zusammen.')],
    51: [Z(1020, '1190//7*6', 'nur_saft', 'Du hast nur die Saftmenge ausgerechnet. Gefragt ist das ganze Getränk, also Wasser und Saft zusammen.'),
         Z(1360, '1190+1190//7', 'teil_dazu', 'Du hast zum Wasser nur den Wert eines Teils dazugezählt. Der Saft besteht aber aus mehreren Teilen.')],
    52: [Z(750, '300//2*5', 'groesserer', 'Du hast nur den größeren Anteil ausgerechnet. Gefragt sind alle Karten zusammen.'),
         Z(150, '300//2', 'ein_teil', 'Du hast nur den Wert eines Teils (300 : 2) angegeben. Gefragt sind alle Karten zusammen.'),
         Z(300, '300', 'differenz', 'Du hast den Unterschied aus der Aufgabe als Ergebnis genommen. Er ist aber nur ein Schritt der Rechnung.')],
    53: [L(1, 80, '240//3', 'gleich_n', 'Du hast 240 gleichmäßig auf die drei Personen verteilt. Im Verhältnis 6 : 1 : 5 sind die Anteile aber verschieden groß.'),
         L(2, 100, '240//12*5', 'tausch23', 'Du hast den zweiten und den dritten Anteil vertauscht.')],
    344: [Z(10000, '4000//2*5', 'groesster', 'Du hast den größten Anteil ausgerechnet. Gefragt ist das ganze Erbe.'),
          Z(2000, '4000//2', 'ein_teil', 'Du hast nur den Wert eines Teils (4 000 : 2) angegeben. Gefragt ist das ganze Erbe.'),
          Z(40000, '4000*10', 'mal_summe', 'Du hast den kleinsten Anteil (4 000 €) mit 10 malgenommen. Die 4 000 € gehören aber nur zu 2 der 10 Teile.')],
    345: [Z(40, '64//8*5', 'umfang_ganz', 'Du hast den ganzen Umfang aufgeteilt. Länge und Breite zusammen sind aber nur der halbe Umfang.'),
          Z(12, '64//16*3', 'breite', 'Du hast die Breite ausgerechnet. Gefragt ist die Länge.'),
          Z(4, '64//16', 'ein_teil', 'Du hast nur den Wert eines Teils angegeben. Die Länge besteht aus mehreren Teilen.')],
    379: [I(0, 'in 4 Teile', '4', 'nur_zweite', 'Du hast nur die zweite Zahl (4) des Verhältnisses genommen. Die Zahlen müssen zusammengezählt werden.'),
          I(2, 'in 7 Teile', '7', 'nur_erste', 'Du hast nur die erste Zahl (7) des Verhältnisses genommen. Die Zahlen müssen zusammengezählt werden.'),
          I(3, 'in 28 Teile', '7*4', 'mal', 'Du hast die Zahlen des Verhältnisses malgenommen (7 · 4). Sie müssen aber zusammengezählt werden.')],
    381: [I(1, 'Richtig.', '90//2+90//1', 'summe_zu_gross', 'Du hast die Zahlen des Verhältnisses als Teiler benutzt. Zusammen ergibt das mehr als die 90 €, die verteilt werden.')],
    382: [I(0, 'Das hängt vom Betrag ab.', '0', 'betrag', 'Du hast gedacht, der Anteil hänge vom Betrag ab. Ein Verhältnis legt den Bruchteil aber immer fest.'),
          I(3, 'Nein, ein Drittel.', '1/3', 'gleich_n_teil', 'Du hast alle drei Anteile für gleich groß gehalten. Der Größte bekommt aber mehr Teile als die anderen.')],
    383: [Z(40, '120//3', 'teil_als_k', 'Du hast gerechnet, wie viel ein Teil ist, und das als k genommen. k ist aber eine Zahl im Verhältnis.'),
          Z(10, '400//40', 'alle_teile', 'Du hast gerechnet, wie viele Teile es insgesamt gibt. k ist aber nur der Rest ohne die 3 Teile des ersten Anteils.')],
    384: [Z(40, '240//6', 'kleinster', 'Du hast den Anteil des Kleinsten ausgerechnet. Gefragt ist, was der mit 10 € bekommt.'),
          Z(120, '240//6*3', 'groesster', 'Du hast den Anteil des größten Zahlers ausgerechnet. Gefragt ist, was der mit 10 € bekommt.'),
          Z(8, '240//30', 'je_euro', 'Du hast ausgerechnet, wie viel Gewinn auf einen Euro Einsatz kommt. Der Spieler hat aber 10 € gezahlt.')],
    385: [L(1, 600, '1800//3', 'anzahl', 'Du hast durch 3 geteilt, weil drei Zahlen im Verhältnis stehen. Du musst aber durch die Summe der Zahlen teilen.'),
          L(2, 400, '1800//9*2', 'kleinster', 'Du hast den Anteil des Kleinsten ausgerechnet statt den des Größten.'),
          L(3, 1200, '1800//9*4+1800//9*2', 'summe_statt_diff', 'Du hast die beiden Anteile addiert. Gefragt ist aber, wie viel mehr der eine bekommt als der andere.')],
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
